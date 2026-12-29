"""Replay all 1,792 one-sided fixed-horizon decisions in the main energy table.
Use the archived PCG64 keys, visit each simulated sign vector independently in
increasing quartet order and include the observed statistic in its own upper tail.
No calls to the original randomization implementation.
"""
from pathlib import Path
import numpy as np,pandas as pd
from numba import njit
A=Path('analysis')
here=Path(__file__).resolve().parent
@njit(fastmath=False,cache=False)
def upper_tail(c,keys):
    obs=0.
    for k in range(len(c)):obs+=c[k]
    upper=1
    for j in range(keys.shape[0]):
        q=0.
        for w in range(keys.shape[1]):
            b=keys[j,w]
            for m in range(32):
                inc=c[w*32+m]
                if b & 1:q+=inc
                else:q-=inc
                b=b>>1
        if q>=obs:upper+=1
    return upper
assert upper_tail(np.zeros(32),np.zeros((1999,1),dtype=np.uint32))==2000
for exact in (99,100,101):
    keys=np.zeros((1999,1),dtype=np.uint32)
    keys[:exact-1]=2**32-1
    assert upper_tail(np.ones(32),keys)==exact
    assert (upper_tail(np.ones(32),keys)/2000<=.05)==(exact<=100)
records=[]
with np.load(A/'api/paths.npz') as f:
    paths=f['c2_h0_L4096']
for label,pattern,state,seed,target in [
 ('compiled','components/case_{}_2.npz','state',31122873,515),
 ('OpenJij','openjij/cell_{}_2.npz','0state',31122913,346),
 ('public','api/g{}_c2.npz','met',31122933,327)]:
    for i in range(8):
        with np.load(A/pattern.format(i)) as z:
            v=z[state]
            a,b,c,d=v[:,:,:4].astype(np.float64).transpose(2,0,1)
            C=(a-b)*(c-d)/2
            if label=='compiled':counts,hits=z['mc'],z['decisions'][:,-1,1]
            elif label=='OpenJij':counts,hits=z['0mc'][:,-1],z['0decisions'][:,-1,-1,1]
            else:
                u=paths[paths[:,0]==i]
                assert np.array_equal(u[:,1],np.arange(64))
                counts,hits=u[:,16],u[:,15]
            assert C.shape==(len(counts),4096)
            for j,values in enumerate(C):
                key=[seed,i,2,j]+([] if label=='compiled' else [0,4096])
                gen=np.random.Generator(np.random.PCG64(key))
                words=gen.integers(0,2**32,(1999,128),dtype=np.uint32)
                k=upper_tail(np.ascontiguousarray(values),words)
                assert k==counts[j] and int(k<=100)==hits[j],(label,i,j,k,counts[j],hits[j])
                records.append([label,i,j,int(k),int(k<=100)])
    subset=[r for r in records if r[0]==label]
    assert sum(x[-1]for x in subset)==target
    print(label,len(subset),target,'count of 100',sum(x[-2]==100 for x in subset),flush=True)
df=pd.DataFrame(records,columns=['sample','graph','stream','inclusive_count','reject'])
df.to_csv(here/'fixed_replay.csv',index=False)
assert len(df)==1792

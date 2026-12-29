"""Paired stratified stream bootstrap. This is an exploratory sensitivity calculation.
Within each of the four settings, use the same direction O minus D for packages
and D minus O for the local per-visit program, as in Supplementary Section S10.6.
"""
from pathlib import Path
import numpy as np,pandas as pd
A=Path('analysis')
out=Path(__file__).resolve().parent
M=20000
data=pd.read_csv(out/'contrasts.csv')
rows=[]
for id,(name,pattern,key) in enumerate([
        ('local','cursors/condition_2.npz','state'),
        ('compiled','components/case_{}_2.npz','state'),
        ('OpenJij','openjij/cell_{}_2.npz','0state'),
        ('public','api/g{}_c2.npz','met')]):
    boot=np.zeros(M)
    truth=0.
    for i in range(8):
        rng=np.random.Generator(np.random.PCG64([20261229,44,id,i]))
        with np.load(A/pattern.format(i)) as f:
            s=f[key][i,:,0,:,:] if id==0 else f[key]
        a,b,c,d,L=s[:,:,:5].astype(float).transpose(2,0,1)
        # For each stream, sum all quartets before any resampling or division.
        num=((a-b)*(c-d)-4*L).sum(axis=1)*(-2 if id==0 else 2)
        den=((a-b)**2+(c-d)**2).sum(axis=1)
        n=len(num)
        truth+=100/8*num.sum()/den.sum()
        for start in range(0,M,500):
            idx=rng.integers(0,n,(500,n))
            B=den[idx].sum(axis=1)
            assert np.all(B>0)
            boot[start:start+500]+=100/8*num[idx].sum(axis=1)/B
    r=data.iloc[2+id]
    assert abs(truth-r.pp)<1e-10
    lo,hi=np.quantile(boot,[.025/4,1-.025/4],method='linear')
    rows.append([name,n,M,truth,boot.mean(),boot.std(ddof=1),lo,hi])
t=pd.DataFrame(rows,columns='sample n B pp boot_mean boot_se lo hi'.split())
print(t.to_string(index=False))
t.to_csv(out/'bootstrap.csv',index=False)
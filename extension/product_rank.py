"""Exact energy-product ranks for the two Product rows in Tables S27 and S28."""
import csv, sys
from bisect import bisect_right
from math import log
from pathlib import Path
import numpy as np

def ranks(dx,dy):
    values = [int(a)*int(b) for a,b in zip(dx,dy)]
    past=[]
    score=np.zeros(len(values))
    for j,p in enumerate(values):
        rank=bisect_right(past,abs(p))
        past.insert(rank,abs(p))
        score[j]=((p>0)-(p<0))*(rank+1)/(j+1)
    return score, past[-1], len(past)-bisect_right(past,2**63-1)

def decisions(v):
    f=0.
    denom=1.
    pay=np.empty_like(v)
    for i,score in enumerate(v):
        pay[i]=score*f
        step=score/(1+pay[i])
        denom+=step*step
        f=max(0.,min(.5,f+2*step/((2-log(3))*denom)))
    capital=np.cumsum(np.log1p(np.stack([.90*v,pay])),axis=1)
    ans=[]
    for n in [128,512,4096]:
        if n>len(v):continue
        h=capital[:,:n]>=log(20)
        ans.append([[int(np.argmax(x))+1 if x.any() else n,int(x.any())]for x in h])
    return np.array(ans)

def run(out):
    if not __debug__:raise ValueError('Assertions required')
    rows=[];largest=over=total=cells=0
    for c in range(4):
        z=np.load(Path(__file__).resolve().parent/'products'/f'condition{c}.npz',allow_pickle=False)
        X=z['differences']
        expected=z['cost_hit']
        assert X.shape==(8,64,(4096 if c in (0,2) else 512),2)
        for i,j in np.ndindex(8,64):
            v,m,k=ranks(*X[i,j].T)
            largest=max(largest,m);over+=k;total+=len(v)
            q=decisions(v)
            np.testing.assert_array_equal(q,expected[i,j])
            cells+=len(q)*2
        for n,T in enumerate([128,512,4096][:expected.shape[2]]):
            for method in range(2):
                q=expected[:,:,n,method]
                rows.append([c,T,['Product','Product online'][method],int(q[:,:,1].sum()),q[:,:,0].mean()])
    print('products',total,'max absolute unhalved product',largest,'exceeding signed int64 magnitude',over,'matched alarm and cost pairs',cells)
    with Path(out).open('w',newline='')as f:
        w=csv.writer(f);w.writerow('condition K rule hits mean_cost'.split());w.writerows(rows)
if __name__=='__main__':run(sys.argv[1])

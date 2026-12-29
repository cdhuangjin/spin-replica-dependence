"""Retrospective sensitivity of the reported ratios, including paired differences.
Run with a new output directory. No change to the original 35 decisions.
"""
import numpy as np
from scipy.stats import t
import pandas as pd
from pathlib import Path
import sys
root=Path(__file__).resolve().parent
def estimates(a,w,far):
    n=w.sum(axis=1)
    y=a[:,:,4]*100
    v=a[:,:,0]
    if far:
        y=np.hstack([y,100*a[:,:,5]])
        v=np.hstack([v,v])
    d=w@v
    r=(w@y)/d
    var=(w@(y*y)-2*r*(w@(v*y))+r*r*(w@(v*v)))*n[:,None]/((n[:,None]-1)*d*d)
    # Covariance of the two ratio estimators under the same resampling counts.
    cov=(w@(y[:,1]*y[:,2])-r[:,1]*(w@(v[:,1]*y[:,2]))-r[:,2]*(w@(y[:,1]*v[:,2]))+
         r[:,1]*r[:,2]*(w@(v[:,1]*v[:,2])))*n/((n-1)*d[:,1]*d[:,2])
    diffvar=var[:,1]+var[:,2]-2*cov
    assert (d>0).all() and (var>0).all() and (diffvar>0).all()
    return np.insert(r,3,r[:,2]-r[:,1],axis=1),np.sqrt(np.insert(var,3,diffvar,axis=1))
def run(dest):
    dest.mkdir(exist_ok=True,parents=True)
    x=np.load(root/'fresh.npz')['z'].mean(2)
    ref=pd.read_csv(root/'reference/locality.csv')
    rows=[];deletions=[]
    alpha=.025/35
    for i,(name,group) in enumerate(ref.groupby('graph',sort=False)):
        a=x[i]
        z,se=estimates(a,np.ones((1,96)),i==2)
        np.testing.assert_allclose(z[0],group.est,atol=1e-11)
        np.testing.assert_allclose(se[0],group.se,atol=1e-11)
        m,h=estimates(a,1.-np.eye(96),i==2)
        low=m-t.isf(alpha,94)*h
        high=m+t.isf(alpha,94)*h
        rng=np.random.default_rng([30122601,i])
        pivots=[]
        for batch in range(50):
            w=rng.multinomial(96,np.full(96,1./96),size=4000).astype(float)
            b,s=estimates(a,w,i==2)
            pivots.append((b-z)/s)
        pivots=np.vstack(pivots)
        assert pivots.shape==(200000,len(group))
        q1,q2=np.quantile(pivots,[alpha,1-alpha],axis=0)
        for j,u in enumerate(group.itertuples()):
            verdict=int(u.lo>0)-int(u.hi<0)
            v=(low[:,j]>0).astype(int)-(high[:,j]<0).astype(int)
            rows.append([name,u.method,u.est,u.lo,u.hi,u.est-q2[j]*u.se,u.est-q1[j]*u.se,
                         low[:,j].min(),low[:,j].max(),high[:,j].min(),high[:,j].max(),sum(v!=verdict)])
            for k in range(96):
                deletions.append([name,u.method,k,m[k,j],h[k,j],low[k,j],high[k,j]])
    f=pd.DataFrame(rows,columns='graph method estimate primary_lo primary_hi boot_lo boot_hi min_lo max_lo min_hi max_hi changed'.split())
    f.to_csv(dest/'ratio_check.csv',index=False)
    pd.DataFrame(deletions,columns='graph method excluded ratio se lo hi'.split()).to_csv(dest/'ratio_deletions.csv',index=False)
    print((f[['primary_lo','boot_lo']]>0).sum(),(f.boot_hi<0).sum())
    print(f.loc[(f.changed>0)|((f.primary_lo>0)!=(f.boot_lo>0))].round(4).to_string(index=False))
if __name__=='__main__':
    run(Path(sys.argv[1]))

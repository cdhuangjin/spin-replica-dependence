"""Read retained signed contrasts. Exact rank factors and an uncensored variance check."""
from pathlib import Path
from bisect import bisect_right
import json, math
import numpy as np
import pandas as pd
A=Path('analysis')
D=Path(__file__).resolve().parent
def rank_stop(seq):
    """Exact rational comparison, inclusive ranks and threshold, no logs."""
    pool=[]
    num=den=1
    for j,x in enumerate(seq,1):
        x=int(x)
        k=bisect_right(pool,abs(x))
        pool.insert(k,abs(x))
        num*=10*j+9*((x>0)-(x<0))*(k+1)
        den*=10*j
        if num>=20*den:
            return 1,j
    return 0,len(seq)
def paired():
    graphs=json.loads((A/'annealing/spec.json').read_text())['graphs']
    with np.load(A/'annealing/observations.npz') as f:
        y=f['obs'][:,3,:,:,:,:]
        masks=f['shares'][:,3]
    assert y.shape==(4,128,4,128,9) and np.issubdtype(y.dtype,np.integer)
    tab=pd.read_csv(A/'annealing/paths.csv').query("mode=='share20'").set_index(['i','rep','engine'])
    assert len(tab)==4*128*4 and tab.index.is_unique
    rows=[]
    for i,g in enumerate(graphs):
        hits=np.zeros((4,2,128),int)
        for j in range(128):
            for h,name in enumerate(['set','flip','ocean_gibbs','ocean_metropolis']):
                t=tab.loc[i,j,name]
                assert g['name']==t.model and masks[i,j]==t.pairs_shared
                for r,col in enumerate(['site','bond']):
                    hit,cost=rank_stop(y[i,j,h,:,2*r])
                    assert (int(t[col+'_hit']),int(t[col+'_cost']))==(hit,cost)
                    hits[h,r,j]=hit
        a,b=hits[0,0],hits[1,0]
        diff=a-b
        cells=[int(((a==x)&(b==z)).sum()) for x,z in [(1,1),(1,0),(0,1),(0,0)]]
        rows.append([g['name'],*cells,int(a.sum()),int(b.sum()),int(hits[1,1].sum()),diff.mean(),diff.var(ddof=1)])
    frame=pd.DataFrame(rows,columns='model both assignment_only flip_only neither assignment_site flip_site flip_edge delta variance'.split())
    assert ((frame.iloc[:,1:5].sum(axis=1))==128).all()
    frame.to_csv(D/'gibbs_pairs.csv',index=False)
    out={'hits':[int(x) for x in frame.iloc[:,1:8].sum()], 'difference_pp':100*frame.delta.mean(),
         'mcse_pp':100*math.sqrt(frame.variance.sum()/128)/4,'exact_rank_paths':4096}
    return out
def precision():
    # Different experiment, 256 streams per system. Keep the injected order here.
    rows=[]
    for i in range(4):
        with np.load(A/'variance'/f'system{i}.npz') as z:
            E=z['energy'][2,:,1,:,:].astype(float)
            S=z['stats'][2,:,1,:,:]
        assert E.shape==(256,128,4)
        a,b,c,d=E.transpose(2,0,1)
        y=((a-b)*(c-d)/2).mean(1)
        v=(((a-b)**2+(c-d)**2)/4).mean(1)
        r=y.sum()/v.sum()
        influence=(y-r*v)/v.mean()
        counts=[sum(rank_stop(t)[0]for t in S[:,:,k])for k in (0,1)]
        rows.append([i,r,influence.var(ddof=1)/len(y),*counts])
    f=pd.DataFrame(rows,columns='graph r var site edge'.split())
    q=pd.read_csv(A/'variance/summary.csv').query("mode=='paired20' and engine=='flip' and quantity=='energy'").iloc[0]
    se=math.sqrt(f['var'].sum())/4
    assert abs(f.r.mean()-q.rho)<1e-12 and abs(se-q.se)<1e-12
    f.to_csv(D/'gibbs_precision.csv',index=False)
    return {'relative_increase_pct':100*f.r.mean(),'mcse_pp':100*se,'site':int(f.site.sum()),'edge':int(f.edge.sum()),'n':1024}
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Run with assertions enabled.')
    report={'first':paired(),'separate':precision()}
    print(report)
    (D/'paired.json').write_text(json.dumps(report,indent=2),encoding='utf8')

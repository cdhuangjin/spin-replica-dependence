"""Check regenerated terminal quartets against archived fits and stream-level results."""
from pathlib import Path
import numpy as np,json,sys,argparse,hashlib,math,csv
from legacy_generate import A,reg,key,items,evaluation,training,panels,test_subset
from replay import signed_p
C=json.loads((A/'coefficients.json').read_text())
def design(obs,n):
    x,b,y=obs.astype(float).T
    t=np.abs(x)/(2*n)
    return np.column_stack([np.ones(len(t)),t,b/n,y/n,b*y/n**2,t*t,t*(b+y)/n]),np.sign(x)
def archived_fit(tag,name,arm):
    if tag in [30122401,30122502]:return C['initial'][name]
    if tag in [30122521,30122600]:return C['expanded'][name]
    if tag in [30122501,30122624]:return C['cuda'][name]
    if tag in [30122711,30122801]:return C['extension'][name]['fit']
    if tag==30122701:return C['fresh'][name][arm]
    if tag==30122625 and arm=='centered_shuffle':return C['post'][name]
    t=C['training'][name]
    if tag==30122623:return t['size_curve'][arm]
    if tag==30122622:return t['feature_ablation'][arm]
    if arm=='full_refit':return t['feature_ablation']['full']
    return t[arm]
def verify_train(t,i,obs):
    info=reg[i]
    n=info['model']
    X,y=design(obs,info['sites'])
    def perm():
        rng=np.random.Generator(np.random.PCG64(np.random.SeedSequence([t,[2,6,8,4].index(i),99])))
        return rng.permutation(y)
    if t in [30122400,30122520,30122500]:
        tests=[(C[{30122400:'initial',30122520:'expanded',30122500:'cuda'}[t]][n],y)]
    elif t==30122710:tests=[(C['extension'][n]['fit'],y)]
    elif t==30122700:
        f=C['fresh'][n]
        tests=[(f['full_refit'],y),(f['centered_shuffle'],perm()-y.mean())]
    else:
        f=C['training'][n]
        if t==30122610:
            tests=[(d,y) for d in f['feature_ablation'].values()]+[(f['shuffled'],perm()),(C['post'][n],perm()-y.mean())]
        elif t==30122612:tests=[(f['null_trained'],y)]
        else:tests=[(f['size_curve'][str(len(y))],y)]
    for f,y0 in tests:
        f0=X[:,f.get('indices',range(7))]
        m=f0.mean(0)
        s=f0.std(0);s[s<1e-8]=1.
        a=(f0-m)/s
        a[:,0]=1.
        side=np.eye(a.shape[1])[1:]*np.sqrt(10.)
        coef=np.linalg.lstsq(np.vstack([a,side]),np.r_[y0,np.zeros(len(side))],rcond=None)[0]
        for est,field in [(m,'mu'),(s,'sd'),(coef,'beta')]:
            np.testing.assert_allclose(est,f[field],rtol=1e-9,atol=1e-11,err_msg=str((t,i,field)))
    return len(tests)
def evaluate(obs,x):
    t,i,mode,r,j=key(x)
    F,y=design(obs,reg[i]['sites'])
    fit=archived_fit(t,x['model'],x['arm'])
    z=(F[:,fit.get('indices',range(7))]-fit['mu'])/fit['sd']
    z[:,0]=1.
    theta=np.clip(z@fit['beta'],-.9,.9)
    a=np.cumprod(1+y*theta)
    # Rank-free mixture with exponential moving mean over strictly positive magnitudes.
    scale=None
    w=np.ones(128)
    for l,v in enumerate(abs(obs[:,0])):
        if v==0:continue
        if scale is not None:
            w[l]=min(v/scale,1)
            scale+=(v-scale)*.05
        else:scale=float(v)
    b=np.array([.1,.2,.35,.5,.70])[:,None]
    u=np.cumprod(1+b*y,axis=1).mean(axis=0)
    m=np.cumprod(1+b*y*w,axis=1).mean(axis=0)
    mix=(u+m)/2
    hybrid=(a+mix*10)/11
    def tau(z):
        return int(np.flatnonzero(np.r_[z>=20,True])[0]+1)
    def cost(z):return min(128,tau(z))
    fields=dict(hit=tau(a)<=128,cost=cost(a),mixture_hit=tau(mix)<=128,mixture_cost=cost(mix),
                hybrid_cost=cost(hybrid),mag_cost=cost(m),unw_cost=cost(u),signed_test_hit=signed_p(obs[:,0].astype(float))[0])
    if x['hit10']!='':fields.update(hit10=a.max()>=10,hit01=a.max()>=100)
    for col,v in fields.items():
        assert int(v)==int(x[col]),(key(x),x['arm'],col,v,x[col])
    for col,v in [('peak',a.max()),('mix_peak',mix.max()),('mean_abs',np.abs(theta).mean())]:
        assert math.isclose(v,float(x[col]),abs_tol=5.01e-7,rel_tol=1e-9),(key(x),x['arm'],col,v,x[col])
    return len(fields)
def check(store,subset=False):
    sets=test_subset() if subset else {**training(),**evaluation()}
    nfits=nsamples=0
    for k in sets:
        if k[2]!=0:continue
        nfits+=verify_train(k[0],k[1],store(k))
        nsamples+=len(store(k))
    if not subset:
        for n,i in enumerate([2,6,8,4,10,11,12,13]):
            nfits+=verify_train(30122700 if n<4 else 30122710,i,store((0,i,0,0,0)))
            nsamples+=384
    checks=rows=0
    db=[]
    for x in items():
        k=key(x)
        if k not in sets:
            assert subset
            continue
        db.append(k)
        checks+=evaluate(store(k),x)
        rows+=1
    result=dict(streams=len(set(db)),arm_rows=rows,archived_fits=nfits,training_quartets=nsamples,
                discrete_comparisons=checks,continuous_comparisons=3*rows,
                agreement=True,uniform_heat_bath='CPU replay of CUDA formula')
    print(json.dumps(result,indent=2))
    return result
def label(k):return '_'.join(map(str,k))
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--folder',type=Path,help='Independent stream regeneration directory')
    parser.add_argument('--controls',type=Path,help='Prospective matched input folder, for its eight training arrays only')
    parser.add_argument('--pilot',action='store_true')
    parser.add_argument('--out',type=Path)
    a=parser.parse_args()
    if a.folder:
        def fetch(k):
            if k[0]==0:
                n=[2,6,8,4,10,11,12,13].index(k[1])
                return np.load(a.controls/('training_%d.npy'%n),allow_pickle=False)
            return np.load(a.folder/(label(k)+'.npy'),allow_pickle=False)
        result=check(fetch,a.pilot)
        if not a.pilot:
            keys=sorted({**evaluation(),**training()})+[(0,i,0,0,0) for i in [2,6,8,4,10,11,12,13]]
            arrays={label(k):fetch(k) for k in keys}
            p=A/'regenerated.npz'
            if p.exists():
                with np.load(p,allow_pickle=False) as old:
                    assert set(old)==set(arrays)
                    for k,v in arrays.items():np.testing.assert_array_equal(old[k],v)
            else:np.savez_compressed(p,**arrays)
    else:
        with np.load(A/'regenerated.npz',allow_pickle=False) as z:
            store={k:z[k] for k in z}
        result=check(lambda k:store[label(k)])
    if a.out:a.out.write_text(json.dumps(result,indent=2),encoding='utf8')
if __name__=='__main__':main()

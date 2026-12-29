"""Independent reconstruction from integer summaries. Requires no simulator files.
Computes all 15 per-stream decisions and both main comparisons, then checks
the original decisions. The earlier archive is checked separately by archive.py.
"""
import argparse,math,json,hashlib
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.special import expit
from scipy.stats import t as student,binom
A=Path(__file__).resolve().parent
N=64
K=128
I=['ridge','intercept','const90','mix','mag','const70','ridge70','adaptive','link','link02','intercept_nt','rank','odd','logistic','fixed']
def xy(obs,n):
    c=obs.reshape(-1,3)
    d=c[:,0].astype(np.float64)
    u,v=c[:,1:].astype(float).T/n
    x=np.abs(d)*(.5/n)
    f=np.stack([x,u,v,u*v,x*x,x*(u+v)],axis=1)
    return f,np.sign(d)
def ridge(tr,y,test):
    # Eliminate the intercept analytically, then use augmented least squares.
    m=tr.mean(0)
    sd=tr.std(0)
    sd[sd<1e-8]=1
    X=(tr-m)/sd
    pad=math.sqrt(10)*np.eye(X.shape[1])
    beta=np.linalg.lstsq(np.vstack((X,pad)),np.r_[y-y.mean(),np.zeros(len(m))],rcond=None)[0]
    return np.clip(y.mean()+(test-m)/sd@beta,-.9,.9)
def predict(tr,y,test):
    mask=y!=0
    x=tr[mask].astype(float)
    mu,sd=x.mean(),x.std()
    if sd<1e-8:sd=1.
    z=np.column_stack([np.ones(len(x)),(x-mu)/sd])
    B=np.array([0.,0.])
    pen=np.diag([0.,10.])
    for j in range(80):
        p=expit(z@B)
        g=(z.T@(p-(y[mask]>0)))+pen@B
        H=((z.T*(p*(1-p)))@z)+pen
        delta=np.linalg.solve(H,g)
        B-=delta
        if np.linalg.norm(delta)<1e-12:break
    assert np.linalg.norm(g)<1e-7
    return np.clip(np.tanh((B[0]+B[1]*(test-mu)/sd)/2),0,.9)
def signed_p(x):
    # Independent probability recursion with a conservative roundoff diagnostic.
    v=int(x.sum())
    w=np.abs(x[x!=0].astype(np.int64))
    if v<=0:return False,.45
    if v*v>=6*(w@w):return True,.05-np.exp(-3.)
    gcd=np.gcd.reduce(w)
    limit=int((w.sum()-v)//(2*gcd))
    p=np.zeros(limit+1,dtype=float)
    p[0]=1
    for a in w//gcd:
        if a<=limit:p[a:]+=p[:-a]
        p*=.5
    x=float(p.sum())
    assert abs(x-.05)>1e-11
    return x<.05,abs(x-.05)
def logcapital(s,b):
    return np.cumsum(np.log1p(s*b),axis=-1)
def meanlog(path):
    return np.logaddexp.reduce(np.stack(path),axis=0)-np.log(len(path))
def evaluate(train,arr,n):
    T=arr.reshape(-1,K,3)[:,:,0].astype(np.float64)
    x,y=xy(train,n)
    f,s=xy(arr,n)
    sig=s.reshape(T.shape)
    full=ridge(x,y,f).reshape(T.shape)
    mag=ridge(x[:,[0,4]],y,f[:,[0,4]]).reshape(T.shape)
    lg=predict(np.abs(train[:,0]),y,np.abs(T))
    m=np.abs(T)
    # Current magnitudes are admissible. Scale and sign estimates use prior data only.
    a=np.zeros(len(T))
    ratio=np.ones_like(T)
    signed=np.zeros_like(T)
    ranked=np.zeros_like(T)
    odd=np.zeros_like(T)
    for j in range(K):
        cur=m[:,j]
        nz=cur>0
        if j:
            q=np.percentile(m[:,:j],[10,90],axis=1)
            scale=q[1]-q[0]
            ratio[:,j]=np.minimum(1,np.divide(cur,a,out=np.ones_like(cur),where=a>0))
            signed[:,j]=np.maximum(0,np.minimum(.90,sig[:,:j].sum(1)/(1+(m[:,:j]>0).sum(1))))
            odd[:,j]=.90*np.tanh(np.divide(cur,scale,out=np.full_like(cur,np.inf),where=scale>0))
        else:odd[:,0]=.9
        ranked[:,j]=.9*(m[:,:j+1]<=cur[:,None]).mean(1)
        a=np.where(nz,np.where(a>0,a+.05*(cur-a),cur),a)
    mixture=meanlog([logcapital(sig,b*h) for h in (1.,ratio) for b in [.1,.2,.35,.5,.7]])
    links=[logcapital(sig,np.minimum(.9,np.tanh(.5*m*np.log((1+r)/(1-r))))) for r in [.02,.05,.20]]
    logpaths=dict(mix=mixture,link=meanlog(links),link02=links[0])
    for k,b in dict(ridge=full,mag=mag,ridge70=full.clip(-.7,.7),adaptive=signed,intercept=np.clip(y.mean(),-.90,.9),
                intercept_nt=np.clip(y[y!=0].mean(),-.9,.9),rank=ranked,odd=odd,logistic=lg,const90=.9,const70=.7).items():
        logpaths[k]=logcapital(sig,b)
    result={};min_gap=np.inf
    for k,x in logpaths.items():
        assert np.isfinite(x).all()
        min_gap=min(min_gap,np.abs(x-math.log(20.)).min())
        hit=x>=math.log(20.)
        result[k+'_hit']=hit.any(1).astype(int)
        result[k+'_cost']=np.where(hit.any(1),hit.argmax(1)+1,K)
    fixed,gaps=zip(*(signed_p(t) for t in T))
    result['fixed_hit']=np.asarray(fixed,int)
    result['fixed_cost']=np.full(len(T),K)
    return pd.DataFrame(result),float(min_gap),float(min(gaps))
def primary(x,control,seed=31122823):
    q=x[x.condition==6]
    d=(q[control+'_cost']-q.ridge_cost).to_numpy().reshape(8,N)
    h=float((q.ridge_hit-q[control+'_hit']).mean())
    v=np.sum((d-d.mean(axis=1)[:,None])**2,axis=1)/(N*(N-1)*64)
    df=v.sum()**2/np.sum(v*v/(N-1)) if v.sum() else None
    se=float(math.sqrt(v.sum()))
    avg=float(d.mean())
    ci=list(map(float,student.interval(.975,df,loc=avg,scale=se))) if df else None
    rng=np.random.Generator(np.random.PCG64(seed))
    B=np.zeros(20000)
    for g in d:
        for start in range(0,20000,500):
            pos=rng.integers(N,size=(500,N))
            B[start:start+500]+=g[pos].sum(1)/(N*8)
    return dict(saving=avg,hit_delta=h,se=se,df=df,ci975=ci,per_graph=d.mean(1).tolist(),
        bootstrap975=np.quantile(B,[.0125,.9875]).tolist(),wins=int(np.count_nonzero(d>0)),
        ties=int(np.count_nonzero(d==0)),losses=int(np.count_nonzero(d<0)),
        passed=bool(ci and ci[0]>1 and h>=-.02))
def main():
    ps=argparse.ArgumentParser()
    ps.add_argument('--out',type=Path,default=A/'recomputed')
    target=ps.parse_args().out
    target.mkdir(exist_ok=True,parents=True)
    files=json.loads((A/'graph_registry.json').read_text(encoding='utf8'))
    obs=np.load(A/'observations.npz',allow_pickle=False)
    U,V=obs['training'],obs['evaluation']
    assert U.shape==(8,384,3) and V.shape==(8,8,64,128,3)
    out=[];dist=[];tail=[]
    for i,m in enumerate(files):
        assert hashlib.sha256(U[i].astype('<i4').tobytes()).hexdigest()==m['train_sha256']
        n=m['sites']
        assert (np.abs(V[i,...,0])<=2*n).all() and not (V[i,...,0]%2).any()
        assert V[i,...,1:].min()>=0 and V[i,...,1:].max()<=n
        a,b,c=evaluate(U[i],V[i],n)
        a['i']=i;a['condition']=np.repeat(np.arange(8),N);a['rep']=np.tile(np.arange(N),8)
        out.append(a);dist.append(b);tail.append(c)
    x=pd.concat(out,ignore_index=True)
    cols=['i','condition','rep']
    old=pd.read_csv(A/'reported.csv').sort_values(cols).reset_index(drop=True)
    assert old.shape[0]==4096 and len(x)==4096
    for k in x:
        np.testing.assert_array_equal(old[k].values,x[k].values,err_msg='mismatch in '+k)
    original=json.loads((A/'frozen_stats.json').read_text())
    now={b:primary(x,b) for b in ['intercept','const90']}
    for b in now:
        for k,v in now[b].items():
            if v is None:assert original['primary'][b][k] is None
            else:np.testing.assert_allclose(v,original['primary'][b][k],rtol=1e-11,atol=1e-12)
    for c,m in enumerate(['std_null','within_shared_null','antithetic_null']):
        count=int(x[x.condition==c].ridge_hit.sum())
        tailprob=sum(math.comb(512,j)*(.05**j)*(.95**(512-j)) for j in range(count,220))
        assert abs(tailprob-original['symmetric_reference_screen'][m]['p'])<1e-10
    sm=[]
    for i in [-1]+list(range(8)):
        for c in range(8):
            part=x[x.condition==c]
            if i>=0:part=part[part.i==i]
            for b in I:
                co=part[b+'_cost']
                h=part[b+'_hit']
                pair=co-part.ridge_cost
                pairs=pair.to_numpy().reshape(-1,N)
                mcse=np.sqrt(np.sum(pairs.var(axis=1,ddof=1)/N))/len(pairs)
                sm.append([i,c,b,len(co),h.sum(),co.mean(),co.median(),co.quantile(.9),(co==5).sum(),
                    (co<=32).sum(),(co<=64).sum(),pair.mean(),mcse,(pair>0).sum(),(pair==0).sum(),(pair<0).sum()])
    df=pd.DataFrame(sm,columns='i condition arm n hits mean median q90 floor by32 by64 saving se wins ties losses'.split())
    df.to_csv(target/'summary.csv',index=False)
    x.to_csv(target/'paths.csv',index=False)
    result=dict(streams=len(x),arms=len(I),costs_and_decisions=len(I)*len(x),exact_matches=True,
         min_log_distance=float(min(dist)),min_fixed_tail_margin_lower_bound=float(min(tail)),primary=now)
    (target/'verification.json').write_text(json.dumps(result,indent=2),encoding='utf8')
    print(json.dumps(result,indent=2))
if __name__=='__main__':main()

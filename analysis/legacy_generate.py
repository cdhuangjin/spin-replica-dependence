"""Independent archived CPU and uniform heat-bath replay, with CPU emulation of CUDA formula.
The archived terminal summaries alone suffice for analysis via legacy_replay.py.
Use source graphs and this program only when checking simulation end to end.
"""
from pathlib import Path
import argparse,hashlib,json,os,sys,time,math,csv
from concurrent.futures import ThreadPoolExecutor,as_completed
from functools import lru_cache
import numpy as np
from numba import njit
from generate import read_edges,digest
ROOT=Path(__file__).resolve().parent
A=ROOT/'archive'
reg=json.loads((A/'registry.json').read_text())
names=[x['model'] for x in reg]
mode_index={'std_null':1,'within_shared_null':2,'antithetic_null':3,'aligned_alt':4,'label_swap_null':5}
panels={
 30122401:list(range(6)),30122521:list(range(10)),30122501:[0,1,2,3,4,6,7,8,9],30122502:list(range(5)),
 30122600:[2,6,8,4,5],30122624:list(range(5)),30122711:list(range(10,14)),30122801:list(range(10,14))}
for tag in (30122621,30122622,30122623,30122625,30122701):panels[tag]=[2,6,8,4]
def items():
    with (A/'paths.csv').open() as f:return list(csv.DictReader(f))
def key(x):return (int(x['tag']),names.index(x['model']),mode_index[x['mode']],int(round(100*float(x['rate']))),int(x['rep']))
def evaluation():
    items0=sorted(set(map(key,items())))
    assert len(items0)==1712
    jobs={}
    for tag,i,mode,r,j in items0:
        ri={1:1,2:2,5:3,10:4,20:(4 if tag<30122600 else 5)}[r]
        seed=[tag,panels[tag].index(i),mode,ri]+([j] if tag>=30122600 else [])
        jobs[(tag,i,mode,r,j)]=[(seed,128,mode,r/100.,tag in [30122501,30122502])]
    return jobs
def training():
    jobs={}
    for tag,linked in [(30122400,30122401),(30122500,30122501),(30122520,30122521),
                       (30122610,30122621),(30122612,30122621),(30122630,30122621),(30122631,30122621),(30122632,30122621)]:
        for ix,i in enumerate(panels[linked]):
            size={30122630:64,30122631:128}.get(tag,384)
            parts=[]
            for t,r in enumerate((20,5,2)):
                count=size//3+int(t<size%3)
                seed=[tag,ix,4,((4 if tag<30122600 else 5),3,2)[t]]+([0] if tag>=30122600 else [])
                parts.append((seed,count,4,r/100.,tag==30122500))
            if tag==30122612:parts=[([tag,ix,1,5,0],384,1,.20,False)]
            jobs[(tag,i,0,0,0)]=parts
    return jobs
def prepare(root,i):
    inf=reg[i]
    n=inf['sites']
    b=inf['b']
    h=np.zeros((n,2))
    if i==3:
        edges=[]
        for j in range(n):
            a,d=divmod(j,30)
            edges.extend([(j,a*30+(d+1)%30,1),(j,((a+1)%30)*30+d,1)])
    else:
        f=root/inf['file']
        if not f.is_file():f=root/f.name
        assert digest(f.read_bytes())==inf['archived_input_sha256'],f
        if i==5:
            import h5py
            with h5py.File(f,'r') as q:
                mod=q['instances']['11']['model/form']
                h0=mod['linear']
                h1=mod['quadratic']
                u=h1['i'][:].astype(int)-1
                v=h1['j'][:].astype(int)-1
                w=np.rint(h1['v'][:].astype(np.int64)/4194304).astype(int)
                a=np.zeros(n)
                a[h0['i'][:].astype(int)-1]=np.rint(h0['v'][:].astype(np.int64)/4194304)
                h[:,0]=np.rint(a*.5+.25*np.bincount(np.r_[u,v],weights=np.r_[w,w],minlength=n))
                h[:,1]=-h[:,0]
                edges=list(zip(u,v,w))
        else:edges=read_edges(f,inf)
    assert digest(np.asarray(edges,dtype='<i8').tobytes())==inf['ordered_edges_sha'],i
    assert np.array_equal(h,np.zeros_like(h)) if i!=5 else np.abs(h).max()==5666
    if digest(h.astype('<f8').tobytes())!=inf['U_sha']:
        # A stored all-zero field can have a negative sign bit on floating zero.
        z=h.copy();z[z==0]=0.
        assert digest(z.astype('<f8').tobytes())==inf['U_sha'],(i,'field')
    adj=[[] for j in range(n)]
    for u,v,w in edges:
        adj[u].append((v,float(w)*b))
        adj[v].append((u,float(w)*b))
    col=[-1]*n
    for j,target in enumerate(adj):
        done={col[u] for u,_ in target}
        c=0
        while c in done:c+=1
        col[j]=c
    order=np.argsort(col,kind='stable')
    ptr=np.cumsum([0]+list(map(len,adj)),dtype=np.int64)
    nb=np.asarray([j for seq in adj for j,w in seq],np.int64)
    val=np.asarray([w for seq in adj for j,w in seq],float)
    return order,ptr,nb,val,-inf['beta']*h,b
@njit(nogil=True)
def backward(z,order,ptr,nb,val,field,b):
    x=np.full(len(order),-1,np.int8)
    for g in z:
        for i in order:
            a=c=field[i,0]+g[i,0]
            d=e=field[i,1]+g[i,1]
            for k in range(ptr[i],ptr[i+1]):
                s=x[nb[k]]
                t=val[k]
                if s==0:
                    a+=t;c+=t
                elif s==1:
                    d+=t;e+=t
                elif t<0:
                    a+=t;d+=t
                else:
                    c+=t;e+=t
            x[i]=0 if a>e else (1 if d>c else -1)
    return x
@njit(nogil=True)
def update(x,z,order,ptr,nb,val,field,b):
    for i in order:
        a=field[i,0]+z[i,0]
        c=field[i,1]+z[i,1]
        for k in range(ptr[i],ptr[i+1]):
            if x[nb[k]]==1:c+=val[k]
            else:a+=val[k]
        x[i]=int(c>a)
@njit(nogil=True)
def uniform(x,z,order,ptr,nb,val,field,b):
    for i in order:
        delta=0
        for k in range(ptr[i],ptr[i+1]):
            delta+=2*int(x[nb[k]])-1
        x[i]=int(z[i]<1/(1+math.exp(-b*delta)))
def draw(m,g,mode,r,use_uniform):
    n=len(m[0])
    def start():
        tape=g.gumbel(size=(4,n,2))
        while True:
            x=backward(tape,*m)
            if x.min()>=0:return x
            if len(tape)>=512:raise RuntimeError('Unresolved start')
            tape=np.concatenate([g.gumbel(size=tape.shape),tape])
    if mode==3:
        if use_uniform:
            x,y=start(),start()
            X=([1-x,x] if g.random()<.5 else [x,1-x])+([1-y,y] if g.random()<.5 else [y,1-y])
        else:
            X=[]
            for _ in range(2):
                x=start()
                X.extend([x,1-x] if g.random()<.5 else [1-x,x])
    else:
        X=[start() for _ in range(4)]
        z=g.random((4,n)) if use_uniform else g.gumbel(size=(4,n,2))
        if mode==2:
            for l in (0,2):
                sel=np.flatnonzero(g.random(n)<.20)
                side=g.integers(0,2,size=n)[sel]
                z[l+1-side,sel]=z[l+side,sel]
        elif mode in (4,5):
            a,c=np.nonzero(g.random((2,n))<r)
            z[a+2,c]=z[a,c]
        for u in range(4):
            (uniform if use_uniform else update)(X[u],z[u],*m)
        if mode==5:X[2],X[3]=X[3],X[2]
    a,c,e,f=X
    return 2*int(((a-c)*(e-f)).sum()),int((a==c).sum()),int((e==f).sum())
def create(m,job):
    out=[]
    for seed,count,mode,r,dev in job:
        rng=np.random.Generator(np.random.PCG64(np.random.SeedSequence(seed)))
        out.extend(draw(m,rng,mode,r,dev) for _ in range(count))
    return np.asarray(out,dtype='<i4')
def test_subset():
    jobs=evaluation()
    sample={}
    for i in range(14):
        opt=[k for k in jobs if k[1]==i and k[2]==4 and k[3]==2]
        k=opt[0]
        sample[k]=jobs[k]
    for k in [(30122501,0,3,20,0),(30122501,4,2,20,0),(30122502,3,4,20,0),(30122600,5,1,20,0),
              (30122621,2,4,5,0),(30122624,2,5,20,0),(30122801,13,4,2,5)]:sample[k]=jobs[k]
    for k in [(30122400,2,0,0,0),(30122500,3,0,0,0),(30122610,2,0,0,0),(30122631,2,0,0,0)]:
        sample[k]=training()[k]
    return sample
def run():
    parser=argparse.ArgumentParser()
    parser.add_argument('root',type=Path)
    parser.add_argument('dest',type=Path)
    parser.add_argument('--workers',type=int,default=4)
    parser.add_argument('--mode',choices=['pilot','all','part1','part2','graphs'],default='pilot')
    parser.add_argument('--part',type=int,default=8,help='Split index for scheduling disjoint sets of graphs')
    o=parser.parse_args()
    start=time.monotonic()
    jobs={**training(),**evaluation()}
    if o.mode=='pilot':jobs=test_subset()
    if o.mode=='part1':jobs={k:v for k,v in jobs.items() if k[1]<o.part}
    if o.mode=='part2':jobs={k:v for k,v in jobs.items() if k[1]>=o.part}
    assert len({tuple(y[0]) for j in jobs.values() for y in j})==sum(len(v) for v in jobs.values())
    models={i:prepare(o.root,i) for i in sorted({k[1] for k in jobs})}
    print('Verified source, ordered edges, fields of',len(models),'systems in',round(time.monotonic()-start,2),flush=True)
    if o.mode=='graphs':return
    o.dest.mkdir(exist_ok=True,parents=True)
    def task(k):
        p=o.dest/('_'.join(map(str,k))+'.npy')
        if p.is_file():
            z=np.load(p,allow_pickle=False)
            assert z.shape==(sum(j[1] for j in jobs[k]),3) and z.dtype==np.int32
            return 0
        z=create(models[k[1]],jobs[k])
        with (p.with_suffix('.tmp')).open('xb') as h:np.save(h,z,allow_pickle=False)
        p.with_suffix('.tmp').rename(p)
        return 1
    print('Jobs',len(jobs),'workers',o.workers,flush=True)
    newly=0
    with ThreadPoolExecutor(max_workers=o.workers) as pool:
        queue=[pool.submit(task,k) for k in jobs]
        for idx,f in enumerate(as_completed(queue),1):
            newly+=f.result()
            if idx%40==0 or idx==len(queue):print(idx,'/',len(jobs),'new',newly,'seconds',round(time.monotonic()-start,2),flush=True)
if __name__=='__main__':run()

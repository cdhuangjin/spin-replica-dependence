"""Independent CPU replay for the eight matched graphs.
Expected inputs are listed in graph_registry.json. No archive is extracted to disk.
"""
from pathlib import Path
import argparse, ast, hashlib, gzip, tarfile, json
import numpy as np
from numba import njit
A=Path(__file__).resolve().parent
REG=json.loads((A/'graph_registry.json').read_text())
MODE=[1,2,3,5,4,4,4,4]
RATE=[5,5,5,5,5,3,2,1]
R=[.20,.20,.20,.20,.20,.05,.02,.01]
def digest(b):return hashlib.sha256(b).hexdigest()
def read_edges(p,meta):
    if meta['member']:
        with tarfile.open(p) as z:
            e=ast.literal_eval(z.extractfile(meta['member']).read().decode())
    elif p.name.endswith('.txt.gz'):
        with gzip.open(p,'rt') as f:e=[tuple(map(int,row.split()[:2])) for row in f if row.strip() and row[0]!='#']
    else:
        with tarfile.open(p) as z:
            key=next(v for v in z.getmembers() if v.name.endswith('.mtx') and '_coord' not in v.name)
            lines=[x for x in z.extractfile(key).read().decode('latin1').splitlines() if x.strip() and not x.startswith('%')]
            e=[tuple(map(int,row.split()[:2])) for row in lines[1:]]
    G={}
    for u,v in e:
        if u!=v:
            G.setdefault(u,set()).add(v)
            G.setdefault(v,set()).add(u)
    if meta['member']:verts=set(G)
    else:
        seen=set()
        verts=set()
        for root in G:
            if root in seen:continue
            Q=[root]
            cc={root}
            while Q:
                for j in G[Q.pop()]:
                    if j not in cc:
                        Q.append(j)
                        cc.add(j)
            seen.update(cc)
            if len(cc)>len(verts):verts=cc
    remap={j:k for k,j in enumerate(sorted(verts))}
    edges=sorted((remap[i],remap[j],1) for i in verts for j in G[i] if i<j and j in verts)
    assert digest(np.asarray(edges,dtype='<i8').tobytes())==meta['ordered_edges_sha']
    return edges
def prepare(root,i):
    info=REG[i]
    path=root/info['file']
    if not path.is_file():path=root/path.name
    assert digest(path.read_bytes())==info['archived_input_sha256'],path
    e=read_edges(path,info)
    n=info['sites']
    nbr=[[] for _ in range(n)]
    for u,v,_ in e:nbr[u].append(v);nbr[v].append(u)
    colors=np.full(n,-1)
    for j,ids in enumerate(nbr):
        used=set(colors[ids])
        colors[j]=next(c for c in range(len(used)+1) if c not in used)
    order=np.argsort(colors,kind='stable')
    ptr=np.cumsum([0]+list(map(len,nbr)),dtype=np.int64)
    idx=np.array([j for a in nbr for j in a],dtype=np.int64)
    return order,ptr,idx,info['b']
@njit(nogil=True)
def bounds(tape,order,ptr,idx,b):
    # -1 denotes an unresolved spin, 0 and 1 denote the two possible states.
    x=np.full(len(order),-1,np.int8)
    for g in tape:
        for i in order:
            lo0=hi0=g[i,0]
            lo1=hi1=g[i,1]
            for k in range(ptr[i],ptr[i+1]):
                y=x[idx[k]]
                if y==0:lo0+=b
                if y==1:lo1+=b
                if y!=1:hi0+=b
                if y!=0:hi1+=b
            x[i]=0 if lo0>hi1 else (1 if lo1>hi0 else -1)
    return x
@njit(nogil=True)
def sweep(x,g,order,ptr,idx,b):
    for i in order:
        v0=g[i,0]
        v1=g[i,1]
        for k in range(ptr[i],ptr[i+1]):
            if x[idx[k]]==0:v0+=b
            else:v1+=b
        x[i]=int(v1>v0)
def start(rng,model):
    n=len(model[0])
    u=rng.gumbel(size=(4,n,2))
    while True:
        x=bounds(u,*model)
        if x.min()>=0:return x
        if len(u)==512:raise RuntimeError('Unresolved bounding chain')
        u=np.concatenate((rng.gumbel(size=u.shape),u))
def draw(rng,model,c):
    n=len(model[0])
    if c==2:
        X=[]
        for _ in range(2):
            x=start(rng,model)
            X.extend([x,1-x] if rng.random()<.5 else [1-x,x])
    else:
        X=[start(rng,model) for _ in range(4)]
        g=rng.gumbel(size=(4,n,2))
        if c==1:
            for k in [0,2]:
                ids=np.flatnonzero(rng.random(n)<.2)
                a=rng.integers(0,2,size=n)[ids]
                g[k+1-a,ids]=g[k+a,ids]
        if c>=3:
            u,v=np.nonzero(rng.random((2,n))<R[c])
            g[u+2,v]=g[u,v]
        for k in range(4):sweep(X[k],g[k],*model)
        if c==3:X[2],X[3]=X[3],X[2]
    x,y,u,v=X
    return (2*int(((x-y)*(u-v)).sum()),n-np.count_nonzero(x-y),n-np.count_nonzero(u-v))
def stream(model,i,c,j,training=False):
    if training:
        assert c in [4,5,6] and j==0
        seed=[30122700 if i<4 else 30122710,i%4,4,RATE[c],0]
    else:seed=[31122822,i,MODE[c],RATE[c],j]
    rng=np.random.Generator(np.random.PCG64(np.random.SeedSequence(seed)))
    return np.asarray([draw(rng,model,c) for _ in range(128)],dtype='<i4')
def main():
    p=argparse.ArgumentParser()
    p.add_argument('root',type=Path,help='Graph archive root or a flat directory containing the eight source files.')
    p.add_argument('--mode',choices=['graphs','training','spot','all'],default='graphs')
    p.add_argument('--indices',default='0,1,2,3,4,5,6,7')
    p.add_argument('--pack',type=Path,default=A/'observations.npz')
    a=p.parse_args()
    if a.mode in ['spot','all']:target=np.load(a.pack,allow_pickle=False)['evaluation']
    for i in map(int,a.indices.split(',')):
        m=prepare(a.root,i)
        print(REG[i]['model'],'source, ordered edges and graph verified',flush=True)
        if a.mode in ['training','all']:
            tr=np.vstack([stream(m,i,c,0,True) for c in [4,5,6]])
            assert digest(tr.tobytes())==REG[i]['train_sha256']
            print('Training summaries identical',i,flush=True)
        if a.mode in ['spot','all']:
            jobs=[(c,j) for c in range(8) for j in range(64)] if a.mode=='all' else [(i,(i*13+3)%64)]
            for c,j in jobs:np.testing.assert_array_equal(target[i,c,j],stream(m,i,c,j))
            print('Evaluation blocks verified',128*len(jobs),flush=True)
if __name__=='__main__':main()

"""Regenerate paired local Gibbs evaluation inputs and verify all nine summaries.
Requires the original sources listed in audit/sources.csv and dimod 0.12.24.
"""
from pathlib import Path
import sys,json,csv,argparse,hashlib
import numpy as np
import dimod
from numba import njit
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'samplers/public'))
import objectives
def adjacency(g):
    n,u,v,w,beta=g
    model=dimod.BinaryQuadraticModel.from_ising(*objectives.ising(g))
    h,(x,y,c),off=model.to_numpy_vectors(variable_order=list(range(n)))
    assert off==0 and not h.any()
    a=[[] for _ in range(n)]
    for i,j,b in zip(x,y,c):
        a[i].append((j,b));a[j].append((i,b))
    return (np.cumsum([0]+[len(l) for l in a]),np.array([i for l in a for i,b in l]),
            np.array([b for l in a for i,b in l]),np.asarray(beta))
@njit
def simulate(start,tape,ptr,idx,c,beta,u,v,w):
    n=start.shape[1]
    result=np.zeros((2,9),np.int64)
    for method in range(2):
        x=start.copy()
        for lane in range(4):
            for step in range(8):
                for i in range(n):
                    field=0.
                    for k in range(ptr[i],ptr[i+1]):
                        field+=c[k]*x[lane,idx[k]]
                    if method==0:
                        x[lane,i]=1 if tape[lane,step,i]<1/(1+np.exp(2*beta[step]*field)) else -1
                    elif tape[lane,step,i]<1/(1+np.exp(-2*beta[step]*x[lane,i]*field)):
                        x[lane,i]*=-1
        edge=x[:,u]*x[:,v]
        E=np.zeros(4,np.int64)
        for lane in range(4):
            z=0.
            for k in range(len(w)):z+=edge[lane,k]*w[k]
            E[lane]=int(round(z*1.e8))
        q=result[method]
        for i in (0,1):
            q[5+i]=(x[2*i]==x[2*i+1]).sum()
            q[7+i]=(edge[2*i]==edge[2*i+1]).sum()
            for j in (2,3):
                s=1 if j==i+2 else -1
                b=(x[i]==x[j]).sum()
                dot=2*b-n
                q[0]+=s*b;q[1]+=s*dot*dot;q[2]+=s*(edge[i]==edge[j]).sum()
                q[3]+=s*abs(dot);q[4]-=s*abs(E[i]-E[j])
    return result
def run(o):
    folder=root/'analysis/annealing'
    spec=json.loads((folder/'spec.json').read_text())
    z=np.load(folder/'observations.npz');obs=z['obs'];s=z['shares']
    out=[]
    for i in range(4):
        if o.one and i:break
        g=objectives.graph(i,o.data);n,u,v,w,beta=g
        assert hashlib.sha256(np.column_stack((u,v,w)).astype('<f8').tobytes()).hexdigest()==spec['graphs'][i]['matrix_sha']
        adj=adjacency(g)
        np.testing.assert_array_equal(beta,spec['graphs'][i]['beta'])
        for c,p in enumerate([0,.2,.05,.2,1.]):
            if o.one and c!=3:continue
            for j in range(1 if o.one else 128):
                rng=np.random.Generator(np.random.PCG64([31122831,i,c,j]))
                mask=rng.random((128,2))<p
                seeds=rng.integers(1,2**63-1,size=(128,4),dtype=np.int64)
                assert mask.sum()==s[i,c,j]
                digest=hashlib.sha256(mask.astype('u1').tobytes())
                digest.update(seeds.astype('<i8').tobytes())
                for k in range(128):
                    x=rng.integers(0,2,(4,n),dtype=np.int8)*2-1
                    U=rng.random((4,8,n))
                    for l in range(2):
                        if mask[k,l]:
                            a,b=(2*l,2*l+1) if c==1 else (l,l+2)
                            U[b]=U[a]
                    digest.update(x.tobytes());digest.update(U.astype('<f8',copy=False).tobytes())
                    pair=simulate(x,U,*adj,u,v,w)
                    if not np.array_equal(pair,obs[i,c,j,:2,k]):
                        raise ValueError((i,c,j,k,pair,obs[i,c,j,:2,k]))
                out.append([i,c,j,int(mask.sum()),digest.hexdigest()])
            print(i,c,len(out),out[-1][-1] if o.one else 'verified',flush=True)
    with o.out.open('w',newline='')as f:
        writer=csv.writer(f);writer.writerow(['graph','condition','stream','shared','input_sha256']);writer.writerows(out)
    print(len(out),'streams,',len(out)*128*2*9,'integer observations verified')
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--data',type=Path,required=True);ap.add_argument('--out',type=Path,required=True)
    ap.add_argument('--one',action='store_true')
    run(ap.parse_args())

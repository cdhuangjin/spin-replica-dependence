"""Fresh streams. Run with the original data root and a NEW output folder."""
import numpy as np, hashlib, argparse,sys,os
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
from numba import njit
from scipy.sparse import csr_matrix
from functools import lru_cache
def structure(t):
 n,u,v,w,beta=t
 a=csr_matrix((np.r_[w,w],(np.r_[u,v],np.r_[v,u])),shape=(n,n))
 return a.indptr,a.indices,a.data,np.asarray(beta)
def neighbours(t,r):
 n,u,v,w,beta=t
 ends=[set() for _ in range(n)]
 for j,(x,y) in enumerate(zip(u,v)):ends[x].add(j);ends[y].add(j)
 adj=[ends[x]|ends[y] for x,y in zip(u,v)]
 ptr=[0];ids=[]
 for j in range(len(u)):
  seen={j};front={j}
  for _ in range(r):
   front=set().union(*(adj[k] for k in front))-seen
   seen.update(front)
  ids.extend(sorted(seen));ptr.append(len(ids))
 return np.array(ptr),np.array(ids)
@njit(cache=True)
def local(x,noise,ptr,cols,weights,beta,step):
 n=x.shape[1];pos=np.zeros(4,np.int64)
 for sweep in range(8):
  for i in range(n):
   z=sweep*n+i
   for b in range(4):
    if z%step==0:pos[b]=z
    field=0.
    for j in range(ptr[i],ptr[i+1]):field+=weights[j]*x[b,cols[j]]
    delta=-2*x[b,i]*field
    if delta<=0:x[b,i]*=-1
    else:
     if noise[b,pos[b]]<np.exp(-beta[sweep]*delta):x[b,i]*=-1
     pos[b]+=1
 return x
@njit(cache=True)
def score(states,u,v,w,ptr,ids):
 n=states.shape[1];node=np.zeros((2,n));x=np.empty(len(u));y=np.empty(len(u))
 dx=dy=d=0.
 for j in range(len(u)):
  a=u[j];b=v[j]
  x[j]=w[j]*(states[0,a]*states[0,b]-states[1,a]*states[1,b])
  y[j]=w[j]*(states[2,a]*states[2,b]-states[3,a]*states[3,b])
  dx+=x[j];dy+=y[j];d+=x[j]*y[j]/2
  for k in (a,b):
   node[0,k]+=x[j];node[1,k]+=y[j]
 c=dx*dy/2;adj=(node[0]*node[1]).sum()/2-2*d
 tail=0.
 if len(ids):
  tail=c
  for j in range(len(u)):
   near=0.
   for k in range(ptr[j],ptr[j+1]):near+=y[ids[k]]
   tail-=x[j]*near/2
 return (dx*dx+dy*dy)/4,c,d,adj,c-d-adj,tail
@lru_cache(None)
def setup(g,data):
 import objectives as ob
 import dimod
 t=ob.graph(g,Path(data));n,u,v,w,beta=t
 b=dimod.BinaryQuadraticModel.from_ising(*ob.ising(t))
 h,(i,j,a),offset=b.to_numpy_vectors(variable_order=list(range(n)))
 assert offset==0 and not h.any()
 args=(1,h.tolist(),i.tolist(),j.tolist(),a.tolist(),1,beta)
 near=neighbours(t,4) if g==2 else (np.zeros(1,dtype=np.int64),np.zeros(0,dtype=np.int64))
 return t,args,structure(t),near
def batch(job):
 g,lo,data,out=job
 from dwave.samplers.sa.sampler import simulated_annealing
 t,args,struct,near=setup(g,data);n,u,v,w,_=t
 p=Path(out)/f'g{g}_{lo:02}.npz'
 if p.exists():return
 block=[];dig=[]
 for stream in range(lo,lo+8):
  rng=np.random.default_rng([29122681,g,stream])
  z=np.empty((256,3,6));h=hashlib.sha256()
  for k in range(256):
   x=2*rng.integers(0,2,(4,n),dtype=np.int8)-1
   m=rng.random(2)<.2
   keys=rng.integers(1,2**53,size=4)
   noise=rng.random((4,8*n))
   for j in range(2):
    if m[j]:keys[j+2]=keys[j];noise[j+2]=noise[j]
   h.update(x.tobytes());h.update(keys.tobytes());h.update(m.tobytes())
   states=np.empty_like(x)
   for j in range(4):
    y,e=simulated_annealing(*args,int(keys[j]),x[j:j+1].copy(),False,'Metropolis',None)
    states[j]=y[0]
    if k==0:assert abs(e[0]-(y[0,u]*y[0,v])@w)<1e-7
   z[k,0]=score(states,u,v,w,*near)
   for l,step in enumerate((1,n*8),1):
    states=local(x.copy(),noise,*struct,step)
    z[k,l]=score(states,u,v,w,*near)
  assert np.isfinite(z).all()
  block.append(z);dig.append(h.hexdigest())
 with p.with_suffix('.tmp').open('wb') as f:np.savez_compressed(f,z=block,dig=dig)
 p.with_suffix('.tmp').rename(p)
 return p.name
def test():
 rng=np.random.default_rng(2334)
 for n in (4,7,14):
  u,v=np.triu_indices(n,1);take=rng.random(len(u))<.36
  u,v=u[take],v[take];w=rng.normal(size=len(u))
  t=(n,u,v,w,np.ones(8));near=neighbours(t,4)
  e=np.array([[len({int(i),int(j),int(k),int(l)})<4 for i,j in zip(u,v)]for k,l in zip(u,v)],float)
  for _ in range(15):
   z=rng.choice([-1,1],(4,n)).astype('int8')
   a,b,c,d=z[:,u]*z[:,v]*w
   M=np.outer(a-b,c-d)/2
   r=score(z,u,v,w,*near)
   np.testing.assert_allclose(r[1:],[M.sum(),np.trace(M),(M*e).sum()-np.trace(M),(M*(1-e)).sum(),M[np.linalg.matrix_power(e,4)==0].sum()],atol=1e-10)
   for step in (1,8*n):
    tape=rng.random((4,8*n))
    assert np.array_equal(local(z.copy(),tape,*structure(t),step),-local(-z,tape,*structure(t),step))
 print('toy scores and inversions verified',flush=True)
if __name__=='__main__':
 a=argparse.ArgumentParser()
 a.add_argument('--data');a.add_argument('--repo',default=str(Path(__file__).resolve().parents[1]))
 a.add_argument('--out',type=Path);a.add_argument('--jobs',type=int,default=6)
 o=a.parse_args();test()
 if o.out:
  sys.path.insert(0,str(Path(o.repo)/'samplers/public'))
  o.out.mkdir(exist_ok=True,parents=True)
  jobs=[(g,i,o.data,o.out)for g in (2,0,1,3,4,5,6,7) for i in range(0,96,8)]
  with ProcessPoolExecutor(o.jobs)as pool:
   for f in pool.map(batch,jobs):print(f,flush=True)
  vals=[];digests=[]
  for g in range(8):
   data=[np.load(o.out/f'g{g}_{i:02}.npz')for i in range(0,96,8)]
   vals.append(np.concatenate([d['z']for d in data]));digests.append(np.concatenate([d['dig']for d in data]))
  np.savez_compressed(o.out/'fresh.npz',z=vals,input_ids=digests)


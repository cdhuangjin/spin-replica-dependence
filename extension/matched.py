"""Common-sign endpoint comparisons. Optional author archive conversion via --archive."""
from pathlib import Path
import numpy as np,sys,zipfile,argparse,hashlib,csv,io
from numba import njit,prange,set_num_threads
here=Path(__file__).resolve().parent
meta=[('compiled','components/case_{}_{}.npz','state',31122873,515),('OpenJij','openjij/cell_{}_{}.npz','0state',31122913,346),('public','api/g{}_c{}.npz','met',31122933,327)]
def get(z,key):
 x=z[key].astype(float)
 a,b,c,d,D=x[:,:,:5].transpose(2,0,1)
 return (a-b)*(c-d)/2,D,((a-b)**2+(c-d)**2)/4
@njit(parallel=True)
def count(x,words):
 out=np.ones((len(x),3),np.int64)
 for i in prange(len(x)):
  a=b=c=0.
  for j in range(x.shape[2]):
   a+=x[i,0,j];b+=x[i,1,j];c+=x[i,2,j]
  for r in range(1999):
   f=g=h=0.
   for k in range(words.shape[2]):
    t=words[i,r,k]
    for j in range(32):
     m=32*k+j
     if t&1:
      f+=x[i,0,m];g+=x[i,1,m];h+=x[i,2,m]
     else:
      f-=x[i,0,m];g-=x[i,1,m];h-=x[i,2,m]
     t=t>>1
   out[i,0]+=f>=a;out[i,1]+=g>=b;out[i,2]+=h>=c
 return out
def run(o):
 set_num_threads(o.jobs)
 o.out.mkdir(parents=True,exist_ok=True)
 if o.archive:
  arc=zipfile.ZipFile(o.archive)
  (o.out/'controls').mkdir(exist_ok=True)
 table=[]
 for label,path,key,seed,target in meta:
  for c,L in [(2,4096),(0,4096),(0,512),(1,512),(2,512)]:
   stack=[]
   for i in range(8):
    f='analysis/'+path.format(i,c)
    if o.archive:
     raw=arc.read(f)
     if c==2:assert raw==(o.repo/f).read_bytes()
     C,D,V=get(np.load(io.BytesIO(raw)),key)
     if c!=2 and (L==4096 or c==1):
      np.savez_compressed(o.out/'controls'/f'{label}_{i}_{c}.npz',C=C,D=D)
    elif c==2:C,D,V=get(np.load(o.repo/f),key)
    else:
     z=np.load(here/'controls'/f'{label}_{i}_{c}.npz');C,D=z['C'],z['D']
    assert C.shape[1]>=L and np.isfinite(C+D).all()
    x=np.ascontiguousarray(np.stack([C[:,:L],D[:,:L],(C-D)[:,:L]],axis=1))
    words=np.stack([np.random.default_rng([seed,i,c,j]+([] if label=='compiled' and L==4096 else [0,L])).integers(0,2**32,(1999,L//32),dtype=np.uint32) for j in range(len(x))])
    stack.append(count(x,words))
   q=np.stack(stack);z=(q<=100).astype(int)
   if c==2 and L==4096:assert int(z[:,:,0].sum())==target
   np.savez_compressed(o.out/f'{label}_{c}_{L}.npz',counts=q)
   row=[label,c,L,z.shape[1]*8,*z.sum((0,1))]
   for k in (1,2):
    d=z[:,:,0]-z[:,:,k]
    row.extend([int((d==1).sum()),int((d==-1).sum()),d.mean()*100,np.sqrt(d.var(1,ddof=1).mean()/d.size)*100])
   print(row[:7],flush=True);table.append(row)
 with (o.out/'matched.csv').open('w',newline='')as f:
  w=csv.writer(f);w.writerow('engine condition K n C D O C_only_D D_only_C diff_CD se_CD C_only_O O_only_C diff_CO se_CO'.split());w.writerows(table)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,default=here.parent);p.add_argument('--archive',type=Path);p.add_argument('--out',type=Path,required=True);p.add_argument('--jobs',type=int,default=6)
 run(p.parse_args())

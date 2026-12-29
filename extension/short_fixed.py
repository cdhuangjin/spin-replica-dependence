"""Post hoc public Ocean controls. At 128, reuse the Metropolis signs for both kernels."""
import numpy as np,sys,csv,zipfile,io
from pathlib import Path
from matched import count,get,set_num_threads
r=Path(__file__).resolve().parent
out=Path(sys.argv[1]);out.mkdir(exist_ok=True,parents=True)
archive=zipfile.ZipFile(sys.argv[2]) if len(sys.argv)==3 else None
set_num_threads(4)
paths=np.load(r.parent/'analysis/api/paths.npz')
new=[];inputs={};result={}
for c in range(4):
 counts=[]
 for i in range(8):
  p=Path('analysis/api')/f'g{i}_c{c}.npz'
  if archive is not None:
   content=archive.read(p.as_posix())
   if c==2:assert content==(r.parent/p).read_bytes()
   f=np.load(io.BytesIO(content))
  elif c==2:f=np.load(r.parent/p)
  else:f=None
  words=[np.stack([np.random.default_rng([31122933,i,c,j,h,128]).integers(0,2**32,(1999,4),dtype=np.uint32)for j in range(64)]) for h in range(2)]
  engines=[]
  for h,k in enumerate(('met','gibbs')):
   name=f'c{c}_g{i}_{k}'
   if f is None:
    with np.load(r/'short_controls.npz')as z:C,D=z[name]
   else:
    C,D,_=get(f,k);C=C[:,:128];D=D[:,:128]
   if c!=2:inputs[name]=np.stack((C,D))
   x=np.ascontiguousarray(np.stack([C,D,C-D],axis=1))
   common=count(x,words[0])
   original=common if h==0 else count(x,words[h])
   old=paths[f'c{c}_h{h}_L128']
   q=old[old[:,0]==i]
   assert np.array_equal(q[:,1],np.arange(64))
   np.testing.assert_array_equal(original[:,0],q[:,16])
   engines.append(common)
  counts.append(engines)
 if archive is not None and c==3:np.savez_compressed(out/'short_controls.npz',**inputs)
 z=np.asarray(counts);result[str(c)]=z
 hits=(z<=100).astype(int)
 d=hits[:,:,:,1]-hits[:,:,:,0]
 a=d[:,1]-d[:,0]
 row=[c,*hits.sum((0,2)).ravel(),100*a.mean(),100*np.sqrt(a.var(1,ddof=1).mean()/a.size)]
 print([float(x) for x in row]);new.append(row)
np.savez_compressed(out/'short_counts.npz',**result)
with (out/'short_fixed.csv').open('w',newline='')as f:
 w=csv.writer(f);w.writerow('condition MC MD MO GC GD GO difference_pp mcse_pp'.split());w.writerows(new)

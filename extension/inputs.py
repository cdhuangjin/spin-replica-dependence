"""Optional input checks with the original eight graphs. No sampler required."""
from pathlib import Path
import sys,numpy as np,hashlib,pandas as pd
from geometry import objectives
r=Path(__file__).resolve().parent
f=np.load(r/'fresh.npz');keys=[];rows=[]
for i in range(8):
 n,u,v,w,beta=objectives.graph(i,Path(sys.argv[1]))
 M=len(u);deg=np.bincount(np.r_[u,v]);near=int(deg@(deg-1))
 for j in range(96):
  rng=np.random.default_rng([29122681,i,j]);h=hashlib.sha256()
  for k in range(256):
   x=2*rng.integers(0,2,(4,n),dtype=np.int8)-1
   m=rng.random(2)<.2
   b=rng.integers(1,2**53,size=4)
   keys.append(b.copy());rng.random((4,8*n))
   for l in range(2):
    if m[l]:b[l+2]=b[l]
   h.update(x.tobytes());h.update(b.tobytes());h.update(m.tobytes())
  assert h.hexdigest()==f['input_ids'][i,j]
 rows.append([i,M,near,M*(M-1)-near,100*(1-near/(M*(M-1)))])
x=np.stack(keys).ravel()
print('base keys',len(x),'distinct',len(np.unique(x)))
d=pd.DataFrame(rows,columns='system edges adjacent disjoint percent'.split())
print(d.to_string(index=False))
d.to_csv(sys.argv[2],index=False)

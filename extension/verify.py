"""Compare replay outputs, including optionally the fully regenerated trajectories."""
import argparse,numpy as np,pandas as pd
from pathlib import Path
r=Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument('areas',type=Path,nargs='+')
o=p.parse_args();seen=set()
for d in o.areas:
 for f in d.iterdir():
  ref=r/'reference'/f.name
  if f.name=='fresh.npz':ref=r/f.name
  if not ref.exists():continue
  if f.suffix=='.npz':
   a=np.load(f);b=np.load(ref)
   assert sorted(a.files)==sorted(b.files)
   for k in a.files:np.testing.assert_array_equal(a[k],b[k])
  else:pd.testing.assert_frame_equal(pd.read_csv(f),pd.read_csv(ref),rtol=1e-10,atol=1e-11)
  seen.add(f.name)
assert all(f.name in seen for f in (r/'reference').iterdir())
print('Reference tables and path counts match.',len(seen),'files. Fresh trajectories checked:', 'fresh.npz'in seen)

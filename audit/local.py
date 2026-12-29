"""Local and package decompositions. No fitting or simulation. Units are complete streams."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import t
import json,hashlib
A=Path('analysis/cursors')
out=Path(__file__).resolve().parent
spec=json.loads((A/'spec.json').read_text())
p=A/'condition_2.npz'
assert hashlib.sha256(p.read_bytes()).hexdigest()==spec['files'][p.name]
with np.load(p)as data:
    u,v,w,x,D,edge,site=data['state'].astype(float).transpose(4,0,1,2,3)
assert D.shape==(8,96,5,128)
np.testing.assert_array_equal(D[2:],edge[2:])
# Each element of the first two axes is the same stream across block lengths.
V=(((u-v)**2+(w-x)**2)/4).mean(axis=-1)
C=((u-v)*(w-x)/2).mean(axis=-1)
D=D.mean(axis=-1)
O=C-D
def ratio(y,h):
    norm=V[:,:,h].mean(axis=1,keepdims=True)
    assert (norm>0).all()
    point=y[:,:,h].mean(axis=1,keepdims=True)/norm
    return point[:,0],(y[:,:,h]-point*V[:,:,h])/norm
def contrast(name,a,b,k):
    x=a[0]-b[0]
    q=a[1]-b[1]
    np.testing.assert_allclose(q.mean(axis=1),0,atol=1e-13)
    u=q.var(axis=1,ddof=1)/(8*8*96)
    se=u.sum()**.5
    df=95*u.sum()**2/(u@u)
    width=t.ppf(1-.025/k,df)*se
    r=x.mean()
    return [name,r*100,se*100,df,k,(r-width)*100,(r+width)*100]
records=[contrast('D visit minus D run',ratio(D,0),ratio(D,4),2),
         contrast('O run minus O visit',ratio(O,4),ratio(O,0),2),
         contrast('D minus O visit',ratio(D,0),ratio(O,0),4)]
for row,key in zip(records[:2],['diagonal','cross']):
    r=spec['report']['primary'][key]
    np.testing.assert_allclose([row[1],row[2],row[5],row[6]],[100*r[k] for k in ['delta','se','lower','upper']],atol=1e-10)
d=ratio(D,0)[0]*100;o=ratio(O,0)[0]*100
g=pd.DataFrame(dict(system=[x['name']for x in spec['spec']['models']],D=d,O=o,difference=d-o))
g.to_csv(out/'local_systems.csv',index=False)
assert abs(g.difference.mean()-records[-1][1])<1e-12
# Simultaneous sensitivity envelope with the other three retrospective contrasts.
# Retain each contrast's original direction.
for z in pd.read_csv(out/'overlap.csv').itertuples():
    w=t.ppf(1-.025/4,z.df)*z.SE
    records.append([z.panel+' O minus D',z.OD_pp,z.SE,z.df,4,z.OD_pp-w,z.OD_pp+w])
f=pd.DataFrame(records,columns=['contrast','pp','SE_pp','df','comparisons','lo','hi'])
f.to_csv(out/'contrasts.csv',index=False)
print(g.to_string(index=False),g.D.mean(),g.O.mean())
print(f.to_string(index=False))

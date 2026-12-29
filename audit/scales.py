"""Exploratory fixed-prefix summaries. Run from parent study root."""
from pathlib import Path
import numpy as np
import pandas as pd
out=Path(__file__).parent
rows=[]
for h,label in enumerate(['met','gibbs']):
 for i in range(8):
  path=Path(f'analysis/api/g{i}_c2.npz')
  a,b,c,d,D=np.load(path)[label][:,:128,:5].astype(float).transpose(2,0,1)
  C=(a-b)*(c-d)/2; V=((a-b)**2+(c-d)**2)/4
  for key,z in [('C',C),('D',D)]:
   rms=np.sqrt(np.mean(z*z))
   assert rms>0
   rows.append([label,i,key,z.mean(),rms,100*z.mean()/V.mean(),z.mean()/rms])
r=pd.DataFrame(rows,columns='engine i key mean rms contribution normalized'.split())
r.to_csv(out/'scales.csv',index=False)
base=pd.read_csv('analysis/api/summary.csv').query('condition==2 and K==128')
for (e,k),g in r.groupby(['engine','key']):
 u=base[(base.engine==int(e=='gibbs'))&(base.rule==k)].iloc[0]
 assert abs(g.contribution.mean()-100*u.rho)<1e-10
 print(e,k,u.hits,g.contribution.mean(),g.normalized.mean(),g.normalized.min(),g.normalized.max())

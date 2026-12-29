from pathlib import Path
import pandas as pd,numpy as np
d=Path(__file__).resolve().parent
t=pd.read_csv(d/'by_graph.csv')
names=pd.read_csv(d/'graphs.csv').name
for panel,path in [('compiled','components'),('OpenJij','openjij'),('public','api')]:
 if path=='api':
  raw=pd.read_csv('analysis/api/models.csv').query('condition==2 and engine==0 and K==4096')
  a=raw.pivot(index='model',columns='rule',values='rho').loc[names]
 else:
  raw=pd.read_csv('analysis/'+path+'/ratios.csv').query('c==2 and i>=0')
  if path=='openjij':raw=raw.query('engine==0')
  a=raw.pivot(index='i',columns='component',values='rho')
 obs=t.loc[t.panel==panel,'OD_pp'].values
 err=max(abs(obs-100*(a.O-a.D).values))
 print(panel,err)
 assert err<1.e-10 and len(obs)==8

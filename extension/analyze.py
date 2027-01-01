"""Recalculate both locality families, without a graph download."""
from matched import meta,here,get
import pandas as pd,numpy as np,argparse
from scipy.stats import t
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,default=here.parent);p.add_argument('--out',type=Path,required=True);o=p.parse_args()
o.out.mkdir(parents=True,exist_ok=True)
names='Z8 Glass678 G11 Anaheim ACTIVSg500 RTE1888 Berlin-Tiergarten Winnipeg'.split()
def ratio(y,v):
 assert v.mean()>0
 z=100*y.mean()/v.mean()
 return z,(100*y-z*v)/v.mean()
def result(label,z,a,k):
 s=a.std(ddof=1)/np.sqrt(len(a));h=t.ppf(1-.025/k,len(a)-1)*s
 return [*label,z,s,z-h,z+h]
def save(name,rows,cols):
 df=pd.DataFrame(rows,columns=cols.split())
 df.to_csv(o.out/(name+'.csv'),index=False)
 return df
f=np.load(here/'fresh.npz')
assert f['z'].shape==(8,96,256,3,6) and len(np.unique(f['input_ids']))==768
assert np.isfinite(f['z']).all()
np.testing.assert_allclose(f['z'][...,2:5].sum(-1),f['z'][...,1],atol=1e-9)
rows=[];parts=[]
for g,q in enumerate(f['z'].mean(2)):
 w=np.random.default_rng([29122682,g]).multinomial(96,np.ones(96)/96,size=20000)
 def estimate(m,k=4):
  y=q[:,m,k];v=q[:,m,0]
  return (*ratio(y,v),100*(w@y)/(w@v))
 r=[estimate(m)for m in range(3)]
 r.append(tuple(a-b for a,b in zip(r[2],r[1])))
 if g==2:r.extend(estimate(m,5)for m in range(3))
 for lab,(z,a,b) in zip('Ocean visit run run-visit Ocean4 visit4 run4'.split(),r):
  rows.append(result([names[g],lab],z,a,35)+[b.std(ddof=1),*np.quantile(b,[.025,.975])])
 for m in range(3):parts.append([names[g],m,*[estimate(m,k)[0]for k in range(1,5)]])
assert len(rows)==35
fresh=save('locality',rows,'graph method est se lo hi bootse p025 p975')
save('parts',parts,'graph method C D A F')
print(fresh.iloc[:,:6].round(3).to_string(index=False))
geo=pd.read_csv(here/'geometry.csv');rows=[];diag=[]
for label,path,key,seed,target in meta:
 ds=[]
 for i in range(8):
  C,D,V=[x.mean(1)for x in get(np.load(o.repo/'analysis'/path.format(i,2)),key)]
  z,a=ratio(D,V);ds.append((z,a.var(ddof=1)/len(a)))
  for k in (1,2,4):
   d=geo.loc[i,'d'+str(k)]
   rows.append(result([label,names[i],k,d],*ratio(C-(1+d)*D,V),72))
 diag.append([label,np.mean(ds,0)[0],np.sqrt(np.sum(ds,0)[1])/8])
old=save('bounds',rows,'engine graph radius d est se lo hi')
assert len(old)==72
print(old[old.lo>0].round(3).to_string(index=False))
print(save('diagonal',diag,'engine D se'))
f=np.load(o.repo/'analysis/cursors/condition_2.npz')
both,same=f['index'].sum(1).transpose(2,0,1)
z=f['dec'][...,1].sum(1)
print(z.sum(0),100*same.sum(0)/both.sum(0),100*(same/both).mean(0))
# The generating program records the edge rank first, then the site rank.
# Read the documented column directly, independently of observed alarm rates.
k=0
assert list(z[:,:,k].sum(0))==[700,198,61,32,30]
save('alignment',[[names[i],j,both[i,j],same[i,j],100*same[i,j]/both[i,j],z[i,j,k]]for i in range(8)for j in range(5)],'graph setting joint same pct hits')

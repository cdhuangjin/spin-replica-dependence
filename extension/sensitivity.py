"""Post hoc checks. Fixed at analysis time, separate from the original two families."""
from pathlib import Path
import numpy as np,pandas as pd,sys,itertools
from scipy.stats import t
from fractions import Fraction as F
r=Path(__file__).resolve().parent
dest=Path(sys.argv[1]);dest.mkdir(exist_ok=True,parents=True)
def exact(order,skip):
 def terminal(bits,start):
  e=list(start);j=0
  for k,i in enumerate(order):
   if e[i]==1:e[i]=-1
   else:e[i]=bits[j if skip else k];j+=1
  return e
 a=[]
 for b in itertools.product([-1,1],repeat=4):
  data=[terminal(b,z)for z in itertools.product([-1,1],repeat=2)]
  a.append([F(sum(c),4)for c in zip(*data)])
 m=[sum(c)/16 for c in zip(*a)]
 assert m==[F(-1,4)]*2
 return sum((x-m[0])*(y-m[1])for x,y in a)/16
for order,v in [([0,0,1,1],F(1,32)),([0,1,0,1],F(9,64))]:
 assert exact(order,False)==0 and exact(order,True)==v
 print('two bonds',order,v)
def calc(y,v,w):
 R=(w@y)/(w@v)
 S=np.sqrt((w@(y*y)-2*R*(w@(y*v))+R**2*(w@(v*v)))*w.sum(1)/(w.sum(1)-1))/(w@v)
 return R,S
df=pd.read_csv(r/'reference/locality.csv')
geo=pd.read_csv(r/'geometry.csv')
z=np.load(r/'fresh.npz')['z'].mean(2)
U=np.ones((1,96))
I=np.ones((96,96))-np.eye(96)
q=t.ppf(1-.025/35,95)
parts=[];out=[]
for i,(g,s) in enumerate(df.groupby('graph',sort=False)):
 a=z[i]
 W=np.random.default_rng([29122683,i]).multinomial(96,np.ones(96)/96,size=20000).astype('float64')
 for m in range(3):
  x=[g,m]
  for j in [1,2,3,4]:
   e,se=calc(100*a[:,m,j],a[:,m,0],U)
   x.extend([e.item(),se.item()])
  parts.append(x)
 for j,b in enumerate(s.itertuples()):
  if j==3:
   y=100*(a[:,2,4]-a[:,1,4]);v=(a[:,2,0]+a[:,1,0])/2
  else:
   m=j if j<3 else j-4
   y=100*a[:,m,4 if j<3 else 5];v=a[:,m,0]
  # The numerator determines the sign. Under a common positive denominator
  # this applies to local differences too. Studentize the mean numerator.
  y=y/v.mean()
  e,se=calc(y,np.ones(96),U);d,h=calc(y,np.ones(96),I);B,S=calc(y,np.ones(96),W)
  assert (S>0).all()
  l,u=np.quantile((B-e)/S,[.025/35,1-.025/35])
  loo=d-t.ppf(1-.025/35,94)*h
  out.append([g,b.method,b.lo,float((e-q*se)[0]),float((e-u*se)[0]),float((e-l*se)[0]),loo.min(),loo.max()])
parts=pd.DataFrame(parts,columns='graph engine C Cse D Dse A Ase F Fse'.split())
parts.to_csv(dest/'joint.csv',index=False)
o=pd.DataFrame(out,columns='graph test primary_lower numerator_lower student_lower student_upper loo_min_lower loo_max_lower'.split())
o.to_csv(dest/'tails.csv',index=False)
print('positive lower', (o.iloc[:,[2,3,4,6,7]]>0).sum())
print(o.loc[(o.iloc[:,[2,3,4,6,7]]>0).nunique(1)>1].round(3).to_string(index=False))
a=np.load(r.parent/'analysis/cursors/condition_2.npz')['state']
x,y,z,w=a[...,:4].transpose(4,0,1,2,3)
C=((x-y)*(z-w)/2).mean(-1);V=(((x-y)**2+(z-w)**2)/4).mean(-1)
R=C.mean(1)/V.mean(1);H=100*(C-V*R[:,None])/V.mean(1)[:,None]
d=100*(R[:,0]-R[:,-1]);v=(H[:,:,0]-H[:,:,-1]).var(1,ddof=1)/96
se=np.sqrt(v.sum())/8;df=95*v.sum()**2/(v@v)
print('total',100*R.mean(0),d.mean(),se,df,d.mean()+np.array([-1,1])*t.ppf(.975,df)*se)
pd.DataFrame(dict(visit=100*R[:,0],run=100*R[:,-1],diff=d,variance=v)).to_csv(dest/'total.csv',index=False)


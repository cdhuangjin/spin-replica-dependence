from pathlib import Path
import pandas as pd, numpy as np
from scipy.stats import t
import json
A=Path('analysis');out=Path(__file__).resolve().parent
def welch(y,tests):
 m,n=y.shape;v=y.var(1,ddof=1)/(m*m*n);se=v.sum()**.5
 df=v.sum()**2/(v@v/(n-1))
 w=t.ppf(1-.025/tests,df)*se
 return [y.mean(),se,df,y.mean()-w,y.mean()+w]
res=[]
def record(k,y,h,fam):
 res.append([k,*y.shape,*welch(y,fam),h.mean(),y.mean(1).min(),y.mean(1).max()])
u=pd.read_csv(A/'recomputed/paths.csv').query('condition==6').sort_values(['i','rep'])
assert not u.duplicated(['i','rep']).any() and len(u)==512
for k in ['intercept','const90','link02']:
 record(k,(u[k+'_cost']-u.ridge_cost).to_numpy().reshape(8,64),(u.ridge_hit-u[k+'_hit']).to_numpy(),2 if k!='link02'else 1)
z=np.load(A/'transfer/holdout/decisions.npz')
f=z['trained2'].astype(float)[:,0,:,2];b=z['fixed2'].astype(float)[:,:,2]
for j,x in [('mean',f[:,3]),('magnitude',f[:,1]),('copy',b[:,3])]:
 record('additional_'+j,x[...,0]-f[:,0,:,0],f[:,0,:,1]-x[...,1],3)
w=np.load(A/'training_rates/decisions.npz')['fitted'].astype(float)
assert w.shape==(30,8,2,3,3,64,2)
assert ((w[...,0]>0)&(w[...,0]<=128)&((w[...,1]==1)|((w[...,1]==0)&(w[...,0]==128)))).all()
for k,v in [('binary',w[:16]),('potts',w[16:])]:
 for j in [1,2]:
  delta=(v[:,:,0,0,j]-v[:,:,1,0,j]).mean(axis=1)
  record(k+str(j),delta[...,0],-delta[...,1],4)
r=pd.DataFrame(res,columns='contrast models n_per_model saving SE df lower upper detection_gain min max'.split())
print(r.iloc[:,[0,3,6,7,8]].round(5).to_string(index=False));r.to_csv(out/'effects.csv',index=False)
def alarm(z):
 rms=np.zeros_like(z);rms[:,1:]=np.sqrt(np.cumsum(z[:,:-1]**2,1)/np.arange(1,z.shape[1]))
 u=np.divide(z,rms,out=np.zeros_like(z),where=rms>0)
 logs=[np.log1p(np.tanh(u*a).clip(-.9,.9)).cumsum(1)for a in [.025,.05,.1,.2]]
 h=np.logaddexp.reduce(logs)>=np.log(80)
 return h.any(1),np.where(h.any(1),h.argmax(1)+1,h.shape[1])

rows=[];details=[];miss=[];levels=[]
for panel,pattern,key,target in [
 ('compiled','components/case_{}_2.npz','state',[306,41,300,38]),
 ('OpenJij','openjij/cell_{}_2.npz','0state',[198,30,197,28]),
 ('public','api/g{}_c2.npz','met',[198,21,193,20])]:
 scores=[];ct=[]
 for i in range(8):
  s=np.load(A/pattern.format(i))[key].astype(float)
  u,v,w,x,D,T=s.transpose(2,0,1)[:6]
  C=(u-v)*(w-x)/2;O=C-D;V=((u-v)**2+(w-x)**2)/4
  (a,c),(b,_),(o,l),(h,_)=[alarm(z) for z in (C,D,O,T)]
  miss.append([panel,i,int((~b).sum()),int((a&o&~b).sum()),int((a&~o&~b).sum()),int((~a&o&~b).sum()),int((~a&~o&~b).sum())])
  levels.append([panel,i,*[100*q.mean()/V.mean() for q in (C,D,O)]])
  y=(O-D).mean(1);den=V.mean(1);theta=y.mean()/den.mean()
  scores.append(theta+(y-theta*den)/den.mean())
  ct.append([len(a),a.sum(),b.sum(),o.sum(),h.sum(),(a&o).sum(),(a&~o).sum(),(~a&o).sum(),(~a&~o).sum(),c.sum(),l.sum()])
  details.append([panel,i,*ct[-1],100*theta])
 r=np.sum(ct,0);print(panel,r,r[-2:]/r[0],welch(np.array(scores)*100,3))
 assert list(r[1:5])==target
 rows.append([panel,*r,*welch(np.array(scores)*100,3)])
names='N C D O T both C_only O_only neither C_cost_sum O_cost_sum'.split()
pd.DataFrame(rows,columns=['panel']+names+'OD_pp SE df lo hi'.split()).to_csv(out/'overlap.csv',index=False)
pd.DataFrame(details,columns=['panel','graph']+names+['OD_pp']).to_csv(out/'by_graph.csv',index=False)

m=pd.DataFrame(miss,columns='sample graph D_miss both C_only O_only neither'.split())
assert (m.iloc[:,3:].sum(axis=1)==m.D_miss).all()
m.to_csv(out/'conditional.csv',index=False)
print(m.drop(columns='graph').groupby('sample',sort=False).sum())

levels=pd.DataFrame(levels,columns=['panel','graph','C_pp','D_pp','O_pp'])
levels.to_csv(out/'levels.csv',index=False)
print(levels.groupby('panel').mean())

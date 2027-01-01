"""Plot the archived estimates and simultaneous bounds without refitting."""
from pathlib import Path
import numpy as np, pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import argparse
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("directory", type=Path, help="Output of paper_checks.py")
out = parser.parse_args().directory
if any((out / ("spatial." + ext)).exists() for ext in ("pdf", "svg", "png")):
    raise FileExistsError("Found an existing plot. Use a new output directory.")
df=pd.read_csv(out/'spatial.csv')
assert len(df)==35
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':8.1,'svg.fonttype':'none','pdf.fonttype':42,'axes.spines.top':False,'axes.spines.left':False,'axes.spines.right':False,'axes.spines.bottom':False,'axes.unicode_minus':True})
fig,axs=plt.subplots(1,2,figsize=(6.25,3.93),gridspec_kw={'width_ratios':[1.12,1]})
fig.subplots_adjust(left=.192,right=.975,bottom=.147,top=.825,wspace=.14)
graphs=list(df.graph.drop_duplicates());assert len(graphs)==8
ink='#172f41';blue='#12669A';orange='#BD530E';green='#007967'
colors=[blue,orange,ink,green]
leg=[]
for i,ax in enumerate(axs):
 ax.set_ylim(8.64,-.56);ax.set_xlim(-2.9,9.1)
 ax.set_xticks([-2,0,2,4,6,8]);ax.tick_params(axis='both',length=0,labelsize=7.6,colors=ink,pad=3)
 ax.set_yticks(range(9),graphs+['G11, d > 4'] if i==0 else ['']*9)
 ax.set_title(['A   Disjoint edge pairs','B   Paired difference'][i],color=ink,fontweight='bold',loc='left',pad=19,fontsize=9)
 for k in range(0,8,2):ax.axhspan(k-.49,k+.49,color='#F0F4F6',lw=0)
 for v in ax.get_xticks():ax.axvline(v,color='#8A9EAC' if v==0 else '#DFE6EA',lw=.84 if v==0 else .42)
 ax.axhline(7.51,color='#8295a1',lw=.55)
 for m,method in enumerate(['Ocean','visit','run','run-visit']):
  if (m==3)!=bool(i):continue
  sub=df[df.method.isin([method,method+'4'])]
  yy=np.array([graphs.index(r.graph) if not r.method.endswith('4') else 8 for r in sub.itertuples()])+([-.271,0,.271,0][m])
  assert sub.lo.min()>-2.9 and sub.hi.max()<9.1
  obj=ax.errorbar(sub.est,yy,xerr=[sub.est-sub.lo,sub.hi-sub.est],fmt=['o','s','^','D'][m],ms=3.65 if m!=3 else 4.1,mew=.86,mfc='white' if m==1 else colors[m],color=colors[m],lw=1.02,capsize=1.48,zorder=3,label=['Ocean','Visit','Run','Run minus Visit'][m])
  leg.append(obj)
 ax.legend(handles=leg[:3] if not i else leg[3:],frameon=False,ncol=3 if not i else 1,bbox_to_anchor=(-.025,1.066),loc='upper left',borderaxespad=0,handlelength=1.15,handletextpad=.38,columnspacing=.84,fontsize=7.45)
axs[1].text(2.95,8,'Outside the planned family',ha='center',va='center',color='#4D6170',size=6.95,bbox=dict(facecolor='white',edgecolor='none',pad=1.5))
fig.text(.575,.026,'Contribution to the relative variance increase (percentage points)',color=ink,ha='center',size=8.1)
for ext in ['pdf','svg','png']:fig.savefig(out/('spatial.'+ext),dpi=240 if ext=='png' else 300)

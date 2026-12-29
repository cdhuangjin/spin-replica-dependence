import sys,csv
from pathlib import Path
repo=Path(__file__).resolve().parents[1] if __name__!="__main__" or len(sys.argv)<3 else Path(sys.argv[2])
sys.path.insert(0,str(repo/'samplers/public'));import objectives
def radius(t):
 n,u,v,*_=t
 assert all(u!=v) and len(set(zip(map(min,u,v),map(max,u,v))))==len(u)
 inc=[0]*n;adj=[set()for _ in range(n)]
 for j,(a,b)in enumerate(zip(u,v)):
  inc[a]|=1<<j;inc[b]|=1<<j;adj[a].add(b);adj[b].add(a)
 out=[]
 for k in range(1,5):
  if k!=3:out.append(max((inc[a]|inc[b]).bit_count()-1 for a,b in zip(u,v)))
  def spread(i):
   b=inc[i]
   for j in adj[i]:b|=inc[j]
   return b
  inc=list(map(spread,range(n)))
 return out
if __name__=='__main__':
 w=csv.writer(sys.stdout,lineterminator='\n');w.writerow(['g','n','m','d1','d2','d4'])
 for i in range(8):
  t=objectives.graph(i,Path(sys.argv[1]));w.writerow([i,t[0],len(t[1]),*radius(t)])

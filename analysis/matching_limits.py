"""Exact one-edge joint law, finite sums for a matching, and limiting sign-test powers.
The design c=1/2 and p=1/5 is illustrative. No fitted model or simulation is used.
"""
from itertools import product
from collections import Counter
from fractions import Fraction as F
from math import sqrt
from pathlib import Path
import csv,json
A=Path(__file__).resolve().parent
def law(c,shared):
    # Two independent starts on a single edge. Integrate the two visits in the two lanes.
    n=2*c.denominator
    def terminal(start,tape):
        x=list(start)
        for i,u in enumerate(tape):
            if F(2*u+1,2*n)<(1-c*x[0]*x[1])/2:x[i]*=-1
        return tuple(x)
    ts=list(product(range(n),repeat=2))
    states=list(product((-1,1),repeat=2))
    counts=Counter()
    for a in ts:
        for b in [a] if shared else ts:
            for x,y in product(states,repeat=2):counts[(terminal(x,a),terminal(y,b))]+=1
    return counts
def dist(c,flags):
    B=Counter();P=Counter()
    for ((x,u),w),((y,v),r) in product(law(c,flags[0]).items(),law(c,flags[1]).items()):
        g=lambda x:x[0]*x[1]
        q=lambda x,y:(x[0]*y[0]+x[1]*y[1])//2
        B[(g(x)-g(y))*(g(u)-g(v))//2]+=w*r
        P[q(x,u),q(y,v),q(x,v),q(y,u)]+=w*r
    assert sum(B.values())==sum(P.values())
    den=sum(P.values())
    d=2*(1+c*c);gamma=2*abs(c)*(1-abs(c))
    assert sum(k*v for k,v in B.items())==den*sum(flags)*gamma/2
    for i in range(4):
        assert sum(q[i]*v for q,v in P.items())==0
        for j in range(4):
            val=F(sum(q[i]*q[j]*4*v for q,v in P.items()),den)
            assert val==((d+2*gamma if i<2 and flags[i] else d)if i==j else 0)
    return B,P,den
def conv(a,b):
    t=Counter()
    for (u,v,w,x),z in a.items():
        for (s,k,l,m),y in b.items():t[u+s,v+k,w+l,x+m]+=z*y
    return t
def outcome(A,D,f):
    assert sum(A.values())==D
    plus=minus=0
    for x,v in A.items():
        a=f(x)
        if a>0:plus+=v
        if a<0:minus+=v
    return F(plus-minus,D),F(D-plus-minus,D)
def tail(prob,theta,K=128,b=20):
    # Exact rational crossing classifications and a probability recursion.
    p=[1.]
    for i in range(1,K+1):
        q=[0.]*(i+1)
        for k,u in enumerate(p):
            q[k]+=(1-prob)*u;q[k+1]+=prob*u
        p=[0 if (1+theta)**k*(1-theta)**(i-k)>=b else v for k,v in enumerate(q)]
    return 1-sum(p)
def main(out):
    # Independent algebra check for all four mask patterns and both signs of the edge mean.
    for c in [F(-1,2),F(0),F(1,2),F(1,3)]:
        for flags in product((0,1),repeat=2):dist(c,flags)
    c=F(1,2);p=F(1,5);limit=8
    tab=[[0]*4 for m in range(limit)]
    for k in range(3):
        mass=(2 if k==1 else 1)*p**k*(1-p)**(2-k)
        B,P,n=dist(c,(int(k>0),int(k>1)))
        a=Counter({0:1});q=Counter({(0,0,0,0):1})
        for m in range(1,limit+1):
            y=Counter()
            for v,x in a.items():
                for h,w in B.items():y[v+h]+=w*x
            a=y
            q=conv(q,P)
            assert len(q)<=(2*m+1)**4
            stat=(*outcome(a,n**m,lambda i:i),*outcome(q,n**m,lambda s:s[0]**2+s[1]**2-s[2]**2-s[3]**2))
            for j,v in enumerate(stat):tab[m-1][j]+=mass*v
    with (out/'matching_finite.csv').open('w',newline='',encoding='utf8') as f:
        w=csv.writer(f);w.writerow(['m','sign_edge','ties_edge','sign_all','ties_all','exact_edge','exact_all'])
        for m,row in enumerate(tab,1):w.writerow([m,*map(float,row),row[0],row[2]])
    assert tab[0][0]==tab[0][2] and tab[0][1]==tab[0][3]
    gamma=2*abs(c)*(1-abs(c));d=2*(1+c*c)
    sb=float(1-(1-p)**2);sa=1-(1-float(p)+float(p)/sqrt(1+float(gamma/d)))**2
    upper=dict(edge=sb,all_pairs=sa)
    hit={str(t):{k:tail((s+1)/2,t) for k,s in upper.items()}for t in (F(9,10),F(7,20))}
    js=dict(c=float(c),p=float(p),edge_count_max=limit,mask_checks=16,limits=upper,crossing=hit)
    (out/'matching_limits.json').write_text(json.dumps(js,indent=2)+'\n',encoding='utf8')
    print(js)
if __name__=='__main__':main(A)

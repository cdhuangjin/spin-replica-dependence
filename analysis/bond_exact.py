"""Exact finite checks for the blind sign, one-bond response and all-pair dilution.
Only Python's integer arithmetic and rational fractions determine the equalities.
"""
from itertools import product,combinations
from fractions import Fraction as F
from collections import defaultdict
import json
from pathlib import Path
A=Path(__file__).resolve().parent
def one(c):
    # Uniform quadrature is exact for the rational thresholds considered here.
    den=2*c.denominator
    Y=defaultdict(lambda:F(0))
    conditional=[]
    for u in product(range(den),repeat=2):
        vals=[]
        for x in product([-1,1],repeat=2):
            y=list(x)
            for i in (0,1):
                if F(2*u[i]+1,2*den)<(1-c*y[0]*y[1])/2:y[i]*=-1
            vals.append(tuple(y))
            Y[tuple(y)]+=F(1,4*den**2)
        assert vals==[(-x,-y) for x,y in vals[::-1]]
        conditional.append(sum(F(x*y,4) for x,y in vals))
    assert sum(conditional)/den**2==c
    assert sum((a-c)**2 for a in conditional)/den**2==2*abs(c)*(1-abs(c))
    return Y,len(conditional)*4
def squared_trace(dist,m):
    edges=list(combinations(range(2*m),2))
    tot=F(0)
    mean=[F(0)]*len(edges)
    raw=[[F(0)]*len(edges) for _ in edges]
    for val in product(dist,repeat=m):
        w=F(1);x=[]
        for z in val:w*=dist[z];x+=z
        for h,(i,j) in enumerate(edges):
            y=w*x[i]*x[j]
            mean[h]+=y
            for k,(a,b) in enumerate(edges):raw[h][k]+=y*x[a]*x[b]
        tot+=w
    assert tot==1
    trace=lambda ids:sum((raw[h][k]-mean[h]*mean[k])**2 for h in ids for k in ids)
    return trace([i for i,(u,v) in enumerate(edges) if u//2==v//2]),trace(range(len(edges)))
def main():
    n=0;scales=0
    for c in (F(0),F(1,2),F(-1,2),F(1,3),F(-1,3),F(9,10),F(-9,10)):
        dist,z=one(c);n+=z
        for m in range(1,5):
            v1,v2=squared_trace(dist,m)
            assert v1==m*(1-c*c)**2 and v2==v1+2*m*(m-1)*(1+c*c)**2
            scales+=1
    vals=[tuple(x) for x in product((-1,1),repeat=4)]
    tr=lambda x,y:sum(a*b for a,b in zip(x,y))
    phi=lambda x:tuple(a*b for a,b in combinations(x,2))
    def T(x,z,y,v,fun):return fun(x,y)+fun(z,v)-fun(z,y)-fun(x,v)
    sq=lambda x,y:tr(x,y)**2
    features={x:phi(x)for x in vals}
    P=lambda x,y:sum(a==b for a,b in zip(features[x],features[y]))
    for xs in product(vals,repeat=4):assert T(*xs,sq)==4*T(*xs,P)
    check=dict(tape_start_inputs=n,squared_trace_cases=scales,identity_quartets=len(vals)**4)
    print(check)
    return check
if __name__=='__main__':
    out=main()
    (A/'bond_exact.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')

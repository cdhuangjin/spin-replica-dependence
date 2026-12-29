"""Exact finite example. Two independent derivations of the orientation distribution.
This map is a Boolean function of the initial state and a random input, not a Gibbs kernel.
"""
import json
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
from collections import defaultdict
A=Path(__file__).resolve().parent
bits=(-1,1)
states=list(product(bits,repeat=3))
def d(b):
    x,y,z=b
    return Q(x*(1+9*y*z),10)
mu={s:(1+d(s))/8 for s in states}
assert min(mu.values())>=0 and sum(mu.values())==1
def law(copy):
    ans=defaultdict(Q)
    for b,g,h,v in product(states,states,bits,bits):
        x=(b[0]*h,*b[1:])
        y=(g[0]*(h if copy else v),*g[1:])
        ans[x,y]+=mu[b]*mu[g]/4
    for x,y in product(states,repeat=2):
        assert ans[x,y]==(1+int(copy)*d(x)*d(y))/64
    return ans
def overlap(x,y):
    return sum(a==b for a,b in zip(x,y))
def conv(R,S):
    prob=defaultdict(Q)
    for (x,y),pxy in R.items():
        for (u,v),puv in S.items():
            t=overlap(x,y)+overlap(u,v)-overlap(x,v)-overlap(u,y)
            prob[t]+=pxy*puv
    return prob
def fmt(q):
    return [str(v) for v in q]
def verify():
    p0,p1=law(False),law(True)
    b00,b10,b01,b11=[conv(x,y) for x,y in product((p0,p1),repeat=2)]
    coeff={t:[b00[t],b10[t]+b01[t]-2*b00[t],b11[t]-b10[t]-b01[t]+b00[t]] for t in sorted(b00)}
    def av(fn):
        return [sum(fn(t)*v[i] for t,v in coeff.items()) for i in range(3)]
    assert av(lambda t:1)==[1,0,0]
    mean=av(lambda t:t)
    sign=av(lambda t:(t>0)-(t<0))
    pos=av(lambda t:t>0)
    bias={t:[a-b for a,b in zip(coeff[t],coeff[-t])] for t in coeff if t>0}
    assert mean==[0,Q(1,100),0] and sign==[0,Q(-7,800),0]
    assert pos==[Q(65,256),Q(-7,1600),Q(4163,320000)]
    assert set(coeff)==set(range(-6,7,2))
    direct={t:0 for t in [2,4,6]}
    for a,b,c,d0 in product(states,repeat=4):
        t=sum((k-l)*(m-n) for k,l,m,n in zip(a,b,c,d0))//2
        if t>0:direct[t]+=int(10*(d(a)-d(b)))*int(10*(d(c)-d(d0)))
    assert list(direct.values())==[-6592,384,2624]
    assert all(Q(direct[j],409600)==bias[j][1] for j in direct)
    return dict(quartets=8**4,powers=[0,1,2],probabilities={t:fmt(v) for t,v in coeff.items()},
        positive_minus_negative_mass={t:fmt(v) for t,v in bias.items()},
        E_T=fmt(mean),E_S=fmt(sign),Pr_positive=fmt(pos))
if __name__=='__main__':
    s=json.dumps(verify(),indent=2)
    print(s)
    (A/'orientation_boundary.json').write_text(s,encoding='utf8')

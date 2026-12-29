"""Independent finite checks of the probability identities in derivations.tex."""
from itertools import product
from fractions import Fraction as F
from collections import defaultdict
from math import ceil,log,tanh,atanh,comb
import json
from pathlib import Path
def sign(x):return int(x>0)-int(x<0)
def eq(x,y):return sum(a==b for a,b in zip(x,y))
def odds(q,n,r):
    ys=list(product(range(q), repeat=n))
    def pair(a,b):return ((1+(q-1)*r)/q**2)**eq(a,b)*((1-r)/q**2)**(n-eq(a,b))
    rows=defaultdict(lambda:[F(0),F(0),F(0)])
    for a,b,c,d in product(ys,repeat=4):
        t=eq(a,c)+eq(b,d)-eq(a,d)-eq(b,c)
        u=(tuple(sorted([a,b])),tuple(sorted([c,d])),abs(t))
        rows[u][sign(t)+1]+=pair(a,c)*pair(b,d)
    assert sum(sum(v) for v in rows.values())==1
    diff=0.
    for k,(neg,tie,pos) in rows.items():
        mag=k[2]
        if not mag: assert not pos and not neg and tie>0
        else:assert not tie and pos/neg==((1+(q-1)*r)/(1-r))**mag
        expected=float((pos-neg)/(pos+neg+tie))
        guess=tanh(.5*mag*log(float((1+(q-1)*r)/(1-r))))
        diff=max(diff,abs(expected-guess))
        if q==2:assert abs(tanh(mag*atanh(float(r)))-expected)<1e-14
    return dict(q=q,n=n,r=str(r),ordered=q**(4*n),orbits=len(rows),float_error=diff)
def mart():
    # Fair signs and a tie. Both a signed historical stake and 0.9 are tested.
    rows=[]
    for kind in ['fixed90','varying']:
        counts=[F(0)]*13
        total=0
        for signs in product([-1,1],repeat=11):
            z=signs[:3]+(0,)+signs[3:]
            v=F(1)
            counts[0]+=v
            hit=False
            for j,s in enumerate(z):
                if kind=='fixed90':b=F(9,10)
                else:b=(F(9,10) if abs(sum(z[:j]))<5 else F(7,10))*(1 if sum(z[:j])>=0 else -1)
                v*=1+b*s
                counts[j+1]+=v
                hit|= v>=20
            total+=hit
        assert all(v==2**11 for v in counts)
        assert 0<20*total<=2**11
        rows.append(dict(kind=kind,paths=2**11,steps=12,hits=total,prob=total/2**11,exact_mean_all_steps=True))
    return rows
def growth():
    e=0.
    for u in [0.,.03,.5,1.]:
        for p in [0.,.001,.25,.5,.9,1.]:
            def g(t):return u*(p*log(1+t)+(1-p)*log(1-t))
            best=max(-.9,min(.9,2*p-1))
            assert max(g(i/100.) for i in range(-90,91)) <=g(best)+1e-15
    for z in [(.0,.1,.7,1.),(.15,.65,.1,.88),(.9,.9,.9,.9)]:
        H=(.51,.75,.71,.89)
        p=sum(z)/len(z)
        def loglik(a,b):return a*log(b)+(1-a)*log(1-b)
        def d(a,b):return (loglik(a,a) if 0<a<1 else 0.)-loglik(a,b)
        x=sum(loglik(a,b)-loglik(a,.65) for a,b in zip(z,H))/len(z)
        y=sum(d(a,p)-d(a,b) for a,b in zip(z,H))/len(z)+d(p,.65)
        e=max(e,abs(x-y))
    assert e<2e-15
    return e
def mixture():
    s=[F(k,100) for k in (10,20,35,50,70)]
    w=[sum((1+t)**i for t in s)/5 for i in range(9)]
    assert w[7]<20<=w[8]
    assert F(19,10)**4<20<=F(19,10)**5
    assert F(17,10)**5<20<=F(17,10)**6
    assert F(19,10)**3 < 10 <= F(19,10)**4
    return [float(w[7]),float(w[8])]
if __name__=='__main__':
    out=dict(martingale=mart(),mixture=mixture(),growth_error=growth(),odds=[odds(q,n,r) for q,n in [(2,1),(2,2),(2,3),(3,1),(3,2)] for r in [F(0),F(1,50),F(1,5),F(4,5)]])
    print('ordered quartets',sum(i['ordered'] for i in out['odds']),'orbits',sum(i['orbits'] for i in out['odds']),'max error',max(i['float_error'] for i in out['odds']))
    print(out['martingale'],out['growth_error'],out['mixture'])
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2),encoding='utf8')

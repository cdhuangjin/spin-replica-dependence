"""Exact example for draw alignment. Direct enumeration on four visits to both spins."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import json
def final(state,bits,steps):
    x=list(state)
    for t in range(4):
        if t%steps==0:k=t
        if x[0]==x[1]:x[t%2]*=-1
        else:
            if bits[k]:x[t%2]*=-1
            k+=1
    return x[0]*x[1]
def run():
    xx=list(product([-1,1],repeat=2))
    tapes=list(product([0,1],repeat=4))
    parts=[]
    for m in range(1,5):
        Z=[[final(a,s,m)for a in xx]for s in tapes]
        mu=[F(sum(z),len(z))for z in Z]
        avg=sum(mu)/16
        yy=sum((q-avg)**2 for q in mu)/16
        pairs=sum((a-avg)*(b-avg) for row in Z for a in row for b in row)/(16*16)
        assert pairs==yy and avg==F(-5,16)
        assert [F(z,256)for z in (215,87,151,55)][m-1]==yy
        parts.append(dict(block=m,means={str(x):mu.count(x) for x in [-1,0,1]},mean=str(avg),variance=str(yy),cross_product=str(pairs)))
    print(parts)
    (Path(__file__).resolve().parent/'cursors'/'finite.json').write_text(json.dumps(parts,indent=2)+'\n',encoding='utf-8')
if __name__=='__main__':run()

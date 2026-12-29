"""Exact disconnected-bond example. Only the Python standard library is required."""
from fractions import Fraction as F
from itertools import product
import csv
import sys
from pathlib import Path

def evolve(order, tape, initial, reserve):
    spins = list(initial)
    cursor = 0
    for visit, edge in enumerate(order):
        if spins[edge] == 1:
            spins[edge] = -1
        else:
            spins[edge] = tape[visit if reserve else cursor]
            cursor += 1
    return tuple(spins)

def g(u,v):
    return F(-(1-u)*(1-v),4)

def check(order, reserve):
    initial = list(product((-1,1), repeat=2))
    counts = dict.fromkeys(initial,0)
    means = []
    for tape in product((-1,1),repeat=4):
        outcomes = [evolve(order,tape,x,reserve) for x in initial]
        for state in outcomes:
            counts[state] += 1
        m = [F(sum(z),4) for z in zip(*outcomes)]
        if order==(0,0,1,1) and not reserve:
            a,b,c,d=tape
            w=F(1-a,4)
            assert m==[g(a,b),(1-w)*g(b,c)+w*g(c,d)]
        means.append(m)
    first=sum(x for x,y in means)/16
    second=sum(y for x,y in means)/16
    same_tape=sum(x*y for x,y in means)/16
    cross=same_tape-first*second
    assert first==second==F(-1,4)
    assert counts=={(-1,-1):25,(-1,1):15,(1,-1):15,(1,1):9}
    assert cross==(0 if reserve else F(1,32) if order==(0,0,1,1) else F(9,64))
    return [''.join(str(k+1)for k in order), 'visit' if reserve else 'run', *counts.values(),first,second,same_tape,cross,2*cross]

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    with Path(sys.argv[1]).open('w',newline='')as f:
        w=csv.writer(f)
        w.writerow('order allocation negative_negative negative_positive positive_negative positive_positive mean1 mean2 mean_product cross_covariance ordered_sum'.split())
        for visits in ((0,0,1,1),(0,1,0,1)):
            for reserve in (True,False):
                w.writerow(check(visits,reserve))

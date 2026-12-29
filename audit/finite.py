"""Run the kit's analytical examples on scratch copies. Check the two identities used
in the newly adjacent results from a separate finite joint law and Fig. 1 source.
"""
import subprocess,sys,json,shutil,hashlib,tempfile,itertools
from pathlib import Path
from fractions import Fraction as F
import numpy as np
root=Path('analysis')
out=Path(__file__).resolve().parent
files={'theory_checks':'theory_checks','orientation_boundary':'orientation_boundary','bond_exact':'bond_exact',
       'cursor_exact':'cursors/finite','matching_limits':'matching_limits'}
summary={}
with tempfile.TemporaryDirectory() as tmp:
    w=Path(tmp)
    (w/'cursors').mkdir()
    for name,archive in files.items():
        program=w/(name+'.py')
        shutil.copyfile(root/program.name,program)
        proc=subprocess.run([sys.executable,'-B',str(program)],capture_output=True,text=True,encoding='utf8')
        if proc.returncode:raise RuntimeError(proc.stderr)
        summary[name]=json.loads((w/(archive+'.json')).read_text())
        assert summary[name]==json.loads((root/(archive+'.json')).read_text())
        if name=='matching_limits':
            assert (root/'matching_finite.csv').read_text()==(w/'matching_finite.csv').read_text()
        print(name,'independent execution matched')
# Fig. 1: counts from categorical data and thresholds from rational factors.
demo=json.loads((out.parent/'source/figures/quartet_values.json').read_text())
X=np.array(demo['binary_rows'])
hits=(X[:2,None,:]==X[None,2:,:]).sum(axis=2)
assert hits.tolist()==demo['matches']
assert hits.trace()-np.fliplr(hits).trace()==demo['T']==10
first=[]
for n,slopes in enumerate([[90],[70],[10,20,35,50,70]]):
    path=[sum((1+F(k,100))**j for k in slopes)/len(slopes) for j in range(9)]
    np.testing.assert_allclose(np.array(path,float),demo['limits'][n],atol=1e-12,rtol=0)
    first.append(next(j for j,z in enumerate(path) if z>=20))
assert first==[5,6,8]
summary['figure_one']={'matches':hits.tolist(),'first_crossings':first}
# Correlated 3-spin marginal with all 8 states supported. Sum over all 8^4
# independent quartets. A and W have both non-unit and signed weights.
states=list(itertools.product((-1,1),repeat=3))
B=np.array([[a*b,b*c,a*c] for a,b,c in states],dtype=np.int64)
weights=np.array([1,3,2,5,8,4,6,7])
L=int(weights.sum())
J=np.array([-2,3,1])
W=np.diag(J**2)
# Covariance numerator in units of 1/L^2.
G=L*(B.T@np.diag(weights)@B)-np.outer(weights@B,weights@B)
D=0;C=0;v=0;dc=0
for i,j,k,l in itertools.product(range(8),repeat=4):
    a,b=B[i]-B[j],B[k]-B[l]
    c=int((J@a)*(J@b))//2
    d=int(a@W@b)//2
    o=sum(int(J[u]*J[t]*a[u]*b[t]) for u in range(3)for t in range(3)if u!=t)//2
    assert c==d+o
    m=int(weights[i]*weights[j]*weights[k]*weights[l])
    C+=m*c*c;D+=m*d*d;v+=m*c;dc+=m*d
assert v==dc==0 and C==int(J@G@J)**2 and D==int(np.trace(W@G@W@G))
summary['independent_scale']={'quartets':8**4,'meanC':v,'meanD':dc,'varianceC':str(F(C,L**4)),'varianceD':str(F(D,L**4))}
# Conditioning on a fixed tape: complementing the X bank pairs all sites.
# The unordered terminal banks themselves need not be invariant.
from collections import defaultdict
totals=defaultdict(int)
for X0,X1,Y0,Y1 in itertools.product(states,repeat=4):
    x0,x1,y0,y1=(np.array(q) for q in [X0,X1,Y0,Y1])
    t=int((x0-x1)@(y0-y1))//2
    totals[(abs(t),int(x0@x1),int(y0@y1))]+=int(np.sign(t))
assert not any(totals.values())
summary['site_sign_check']={'quartets':8**4,'strata':len(totals),'largest_signed_imbalance':0}
(out/'finite.json').write_text(json.dumps(summary,indent=2),encoding='utf8')
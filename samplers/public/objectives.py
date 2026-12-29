"""Reconstruct the eight test objectives from the published files and check every ordered edge.
No states, energies or labels from any published simulation enter the tests.
"""
from pathlib import Path
from functools import lru_cache
from collections import defaultdict
import json,hashlib,io,pickletools,struct,tarfile,zipfile,re,math
import numpy as np
ROOT=Path(__file__).resolve().parent
SPEC=json.loads((ROOT/'OBJECTIVES.json').read_text(encoding='utf8'))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
# Reused literal numeric reader from this study's earlier graph import, only for the hashed coupling member.
def values(z,n,kind):
    f=io.BytesIO(z.read(n+'.npy'))
    assert np.lib.format.read_magic(f)==(1,0)
    shape,_,dt=np.lib.format.read_array_header_1_0(f);assert dt.hasobject and shape==()
    # read just the literal keys/scalars in the validated archive; never unpickle
    keys=[];vals=[];memo={};entered=False;code=None;prev=None
    for op,val,pos in pickletools.genops(f.read()):
        t=op.name
        if t=='MEMOIZE':memo[len(memo)]=prev
        if t=='EMPTY_DICT':entered=True;continue
        if entered:
            if t in ('BININT1','BININT2','BININT') and val>=0 and code is None:keys.append(val)
            if t=='SHORT_BINUNICODE' and val in ('i1','f8'):code=val
            if t=='BINFLOAT':vals.append(val)
            if t=='BUILD':code=None
            if t in ('SHORT_BINBYTES','BINGET','LONG_BINGET'):
                data=val if t=='SHORT_BINBYTES' else memo.get(val)
                if isinstance(data,bytes) and len(data)==(8 if kind==2 else 1):
                    vals.append(struct.unpack('<d' if kind==2 else 'b',data)[0])
        prev=val
    assert len(keys)==len(vals)*kind,(len(keys),kind,len(vals))
    return np.array(keys).reshape(-1,kind),np.array(vals)

def simple(lines):
    adj=defaultdict(set)
    for a,b in lines:
        if a==b: continue
        adj[a].add(b);adj[b].add(a)
    nodes=set(adj);cc=[]
    while nodes:
        s=nodes.pop();stack=[s];c={s}
        while stack:
            v=stack.pop();new=adj[v]&nodes;nodes-=new;stack.extend(new);c.update(new)
        cc.append(c)
    loc={x:i for i,x in enumerate(sorted(max(cc,key=len)))}
    pairs=sorted((loc[a],loc[b])for a in loc for b in adj[a] if a<b)
    return np.asarray(pairs,dtype=int),np.ones(len(pairs))
@lru_cache(None)
def graph(i,data):
    d=SPEC[i];p=Path(data)/d['file']
    if not p.is_file():p=Path(data)/p.name
    if sha(p)!=d['source_sha']:raise ValueError('Source file does not match the registered input '+str(p))
    if i==0:
        with tarfile.open(p) as t:
            z=np.loadtxt(t.extractfile('couplings/484-z8.txt'))
        ab,w=z[:,:2].astype(int)-1,z[:,2]
    elif i==1:
        with zipfile.ZipFile(p)as z:
            with zipfile.ZipFile(io.BytesIO(z.read('SpinGlassData/N_678_realization_1/J.npz')))as t:
                ab,w=values(t,'J',2)
        ab=np.searchsorted(np.unique(ab),ab)
    elif i==2:
        z=np.loadtxt(p,skiprows=1)
        ab,w=z[:,:2].astype(int)-1,z[:,2]
    elif i in (4,5):
        s=p.read_text(encoding='utf8')
        branch=re.search(r'mpc\.branch\s*=\s*\[([^\]]*)\]',s).group(1)
        rows=[x.partition('%')[0].strip().rstrip(';').split() for x in branch.splitlines()]
        ab,w=simple((int(line[0]),int(line[1]))for line in rows if line and int(line[10])==1)
    else:
        lines=p.read_text(encoding='utf8').splitlines()
        ab,w=simple(tuple(map(int,v.split()[:2]))for v in lines if re.match(r'^\s*\d+\s+\d+',v))
    u,v=ab.T
    assert hashlib.sha256(np.column_stack((u,v,w)).astype('<f8').tobytes()).hexdigest()==d['matrix_sha']
    n=d['n']
    assert len(u)==d['edges'] and np.array_equal(np.unique(ab),np.arange(n))
    assert len({tuple(sorted(t))for t in ab})==len(ab) and all(u!=v)
    bound=np.bincount(ab.ravel(),weights=np.repeat(abs(w),2)).max()
    np.testing.assert_allclose(bound,d['load'],rtol=1e-14,atol=0)
    np.testing.assert_allclose(np.geomspace(.1,2.,8)/bound,d['beta'],rtol=1e-14,atol=0)
    return n,u,v,w.astype(float),d['beta']
def ising(t):
    n,u,v,w,_=t
    return {k:0. for k in range(n)},{(int(a),int(b)):float(j) for a,b,j in zip(u,v,w)}
def measure(t,y):
    n,u,v,w,_=t
    assert y.shape==(4,n) and np.isin(y,(-1,1)).all()
    B=(y[:,u]*y[:,v]).astype(float)
    e=B@w
    dx,dy=B[0]-B[1],B[2]-B[3]
    d=((dx*w)@(dy*w))/2
    edge=dx@dy/2
    site=np.sum((y[0]-y[1])*(y[2]-y[3]),dtype=np.int64)/2
    return np.r_[e,d,edge,site]
def masks(r,k,c,size=53):
    m=r.random((k,2))<[0.,.20,.20,1.][c]
    seeds=r.integers(1,2**size,size=(k,4),dtype={31:np.int64,32:np.uint32,53:np.int64}[size])
    actual=seeds.copy()
    if c==1:
        actual[:,[1,3]]=np.where(m,seeds[:,[0,2]],seeds[:,[1,3]])
    else:
        actual[:,2:]=np.where(m,seeds[:,:2],seeds[:,2:])
    return actual,m,seeds
if __name__=='__main__':
    import sys
    for j in range(8):
        x=graph(j,Path(sys.argv[1]));print(j,x[0],len(x[1]))

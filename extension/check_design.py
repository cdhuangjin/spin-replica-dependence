"""Compare archived evaluation masks with PCG64 and reconstructed digests.
Run from the repo root, with assertions enabled. No graph or sampler required.
"""
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import argparse,csv,hashlib,json
import numpy as np
here=Path(__file__).resolve().parent
folder=here.parent/'analysis/annealing'
def block(job):
    i,c,full=job
    n=json.loads((folder/'spec.json').read_text())['graphs'][i]['n']
    with np.load(here/'design_inputs.npz') as ar:
        masks=ar['mask'][i,c]
        digests=ar['base_sha256'][i,c]
    with (here/'gibbs_inputs.csv').open(newline='') as f:
        expected={(int(a['graph']),int(a['condition']),int(a['stream'])):a for a in csv.DictReader(f)}
    p=[0,.2,.05,.2,1][c]
    for j in range(128):
        ref=expected[i,c,j]
        rng=np.random.Generator(np.random.PCG64([31122831,i,c,j]))
        mask=rng.random((128,2))<p
        keys=rng.integers(1,2**63-1,(128,4),dtype=np.int64).astype('<i8').tobytes()
        np.testing.assert_array_equal(mask,masks[j])
        assert int(ref['shared'])==int(mask.sum())
        assert hashlib.sha256(keys).hexdigest()==digests[j]
        if full or (i,c,j)==(0,3,0):
            h=hashlib.sha256(mask.astype('u1').tobytes()+keys)
            for pair in mask:
                x=rng.integers(0,2,(4,n),dtype=np.int8)*2-1
                t=rng.random((4,8,n))
                if c==1:
                    if pair[0]:t[1]=t[0]
                    if pair[1]:t[3]=t[2]
                else:
                    if pair[0]:t[2]=t[0]
                    if pair[1]:t[3]=t[1]
                h.update(x.tobytes());h.update(t.astype('<f8',copy=False).tobytes())
            assert h.hexdigest()==ref['input_sha256']
    return [i,c,p,int(masks.sum()),int((masks.any(1)&(~masks).any(1)).sum()),int((masks[:,:,0]&masks[:,:,1]).sum())]
if __name__=='__main__':
    if not __debug__:raise ValueError('Assertions required')
    p=argparse.ArgumentParser()
    p.add_argument('--full',action='store_true')
    p.add_argument('--jobs',type=int,default=4)
    p.add_argument('--out',type=Path,required=True)
    o=p.parse_args()
    jobs=[(i,c,o.full) for i,c in np.ndindex(4,5)]
    if o.full:
        with ProcessPoolExecutor(o.jobs) as pool:rows=list(pool.map(block,jobs))
    else:rows=list(map(block,jobs))
    with o.out.open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['graph','condition','p','marked_pairs','varying_pair_streams','both_marked_quartets']);w.writerows(rows)
    print('Verified 655360 indicators, 2560 base key hashes and',2560 if o.full else 1,'post-copy input digests.')

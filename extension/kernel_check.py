"""Check all 30 rows of Table S25. Supply a provider root to verify edge overlaps."""
import csv
import sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
NAMES = ['flip', 'fixed', 'skip', 'field', 'Ocean Gibbs', 'Ocean Metropolis']


def check_indices(data, provider):
    for i in range(4):
        n, m = data[f'size{i}']
        rng = np.random.default_rng([31122860, i])
        ix = rng.choice(m, size=m//4, replace=False)
        perms = np.stack([rng.permutation(n) for _ in range(4)])
        np.testing.assert_array_equal(ix, data[f'subset{i}'])
        np.testing.assert_array_equal(perms, data[f'perm{i}'])
        if provider:
            sys.path.insert(0, str(HERE.parent/'samplers/public'))
            from objectives import graph
            count, u, v, _, _ = graph(i, Path(provider))
            assert count == n and len(u) == m
            original = {tuple(sorted(e)) for e in zip(u, v)}
            retained = [sum(tuple(sorted(e)) in original for e in zip(h[u], h[v])) for h in perms]
            np.testing.assert_array_equal(retained, data[f'overlap{i}'])
            print('verified overlaps', i, retained)


def replay(x):
    # 512 streams, 128 successive quartets, eight signed contrasts.
    a = abs(x)
    r = np.empty_like(x)
    for j in range(x.shape[1]):
        r[:, j] = (a[:, :j+1] <= a[:, j:j+1]).sum(1)
    pay = .9*(r/np.arange(1, 129)[None, :, None])*np.sign(x)
    w = np.cumprod(1+pay, axis=1)
    capital = np.concatenate([w, w[:, :, 4:8].mean(2, keepdims=True),
                              w[:, :, :2].mean(2, keepdims=True)], axis=2)
    crosses = capital >= 20
    hit = crosses.any(1)
    return np.stack([np.where(hit, crosses.argmax(1)+1, 128), hit], axis=-1)


def main(out, provider=None):
    if not __debug__:
        raise RuntimeError('Assertions required')
    with np.load(HERE/'kernels.npz') as data:
        check_indices(data, provider)
        mask, reads = data['mask'], data['reads']
        signed, expected = data['signed'], data['cost_hit']
    totals = (reads*mask[..., None]).sum((0, 2, 3, 4))
    assert tuple(totals[3]) == (30437543, 529859)
    print('joint and same-position reads by condition', totals)
    with Path(out).open('x', newline='') as f:
        w = csv.writer(f)
        w.writerow('kernel condition site edge square quarter P1 P2 P3 P4 avg both'.split())
        for k in (0, 3, 1, 2, 4, 5):
            for c in range(5):
                result = replay(signed[:, c, :, k].reshape(512, 128, 8))
                np.testing.assert_array_equal(result, expected[:, c, :, k].reshape(512, 10, 2))
                w.writerow([NAMES[k], c, *result[:, :, 1].sum(0)])


if __name__ == '__main__':
    main(*sys.argv[1:])

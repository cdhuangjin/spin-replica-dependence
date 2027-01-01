"""Enumerate a Gibbs bond and verify the empirical inputs for the two sharing designs."""
from fractions import Fraction as Q
from itertools import product
import json
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def bond():
    # c=1/2. Each of the four midpoint uniforms represents probability 1/4.
    # The only thresholds are 1/4 and 3/4.
    def evolve(z, tape):
        for k in tape:
            if 2*k+1 < 4-2*z:
                z = -z
        return z

    tapes = list(product(range(4), repeat=2))
    starts = [-1, 1]
    pairs = {}
    for mask in product([0, 1], repeat=2):
        xy = []
        for x, y, u, w in product(starts, starts, tapes, tapes):
            v = [u[i] if mask[i] else w[i] for i in range(2)]
            xy.append((evolve(x, u), evolve(y, v)))
        assert len(xy) == 1024
        assert all(sum(r[i] for r in xy) == 512 for i in range(2))
        pairs[mask] = Q(sum(x*y for x, y in xy), len(xy)) - Q(1, 4)
    p = Q(1, 5)
    whole = (1-p)*pairs[0, 0] + p*pairs[1, 1]
    site = sum(p**sum(m) * (1-p)**(2-sum(m)) * v for m, v in pairs.items())
    interaction = pairs[1, 1] - pairs[1, 0] - pairs[0, 1]
    assert pairs[0, 0] == 0 and interaction == Q(1, 8)
    assert whole-site == p*(1-p)*interaction
    answer = [whole/Q(3, 4), site/Q(3, 4)]
    assert answer == [Q(2, 15), Q(8, 75)]
    return {"mask_covariance": {"".join(map(str, k)): str(v) for k, v in pairs.items()},
            "relative_variance_increase_whole_site": list(map(str, answer))}


def masks():
    with np.load(ROOT / "extension/design_inputs.npz") as archive:
        reference = archive["mask"][:, 3]
    counts = []
    for g, j in product(range(4), range(128)):
        rng = np.random.Generator(np.random.PCG64([31122831, g, 3, j]))
        mask = rng.random((128, 2)) < .20
        np.testing.assert_array_equal(mask, reference[g, j])
        counts.extend(mask.sum(axis=0).tolist())
    assert (len(counts), sum(counts), min(counts), max(counts)) == (1024, 26180, 12, 40)
    return {"selected": sum(counts), "positions": len(counts)*128, "range": [min(counts), max(counts)]}


def precision():
    estimates, influences = [], []
    for g in range(4):
        with np.load(ROOT / "analysis/variance" / f"system{g}.npz") as archive:
            e = archive["energy"][2, :, :2].astype(float)
        assert e.shape == (256, 2, 128, 4)
        x, y = e[..., 0]-e[..., 1], e[..., 2]-e[..., 3]
        c = (x*y/2).mean(axis=2)
        v = ((x*x+y*y)/4).mean(axis=2)
        rho = c.mean(axis=0)/v.mean(axis=0)
        estimates.append(rho)
        influences.append((c-rho*v)/v.mean(axis=0))
    mean = np.mean(estimates, axis=0)*100
    se = np.sqrt(np.var(influences, axis=1, ddof=1).sum(axis=0)/256)*25
    np.testing.assert_allclose(mean, [19.841251848284203, 4.2121552093329555])
    np.testing.assert_allclose(se, [.2892610464757995, .27462332971470273])
    return {"assignment_flip_percent": mean.tolist(), "mcse_points": se.tolist()}


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    print(json.dumps(dict(bond=bond(), masks=masks(), precision=precision()), indent=2))

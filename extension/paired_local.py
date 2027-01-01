"""Descriptive paired differences for Sections S8.4 and S9.1."""
from pathlib import Path
import numpy as np
from schedule_check import rank_stop

DATA = Path(__file__).resolve().parents[1]/'analysis'


def se(x):
    return 25*np.sqrt(x.var(axis=1, ddof=1).sum()/x.shape[1])


def alarms():
    with np.load(DATA/'annealing/observations.npz') as archive:
        obs = archive['obs'][:, 3, :, 1]
    site, bond = [np.array([[rank_stop(row)[1] for row in g] for g in obs[..., j]])
                  for j in (0, 2)]
    counts = np.bincount((2*bond+site).ravel(), minlength=4)
    diff = bond-site
    print('neither, site only, bond only, both', counts, 'difference and SE in points',
          100*diff.mean(), se(diff))
    np.testing.assert_array_equal(counts, [74, 3, 418, 17])


def precision():
    influences, estimates, mismatch = [], [], []
    for i in range(4):
        with np.load(DATA/'variance'/f'system{i}.npz') as archive:
            e = archive['energy'][2:4, :, :2].astype(float)
        x, y = e[..., 0]-e[..., 1], e[..., 2]-e[..., 3]
        mismatch.append(np.count_nonzero(x[1, :, 0] != y[1, :, 0]))
        c = (x*y/2).mean(-1)
        v = ((x*x+y*y)/4).mean(-1)
        rho = c.mean(1)/v.mean(1)
        estimates.append(rho)
        q = (c[0]-rho[0]*v[0])/v[0].mean(0)
        influences.append(q[:, 0]-q[:, 1])
    mean = np.mean(estimates, axis=0)
    print('assignment minus flip at 20%, points and SE',
          100*(mean[0, 0]-mean[0, 1]), se(np.asarray(influences)))
    print('full sharing correlations', mean[1], 'assignment residual counts', mismatch)
    np.testing.assert_array_equal(mismatch, [1, 0, 57, 0])


if __name__ == '__main__':
    alarms()
    precision()

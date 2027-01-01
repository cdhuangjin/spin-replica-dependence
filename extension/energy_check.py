"""Recompute Tables S27 and S28 from aligned integer contrasts and differences."""
from bisect import bisect_right
import csv
from math import log
from pathlib import Path
import sys

import numpy as np
from scipy.stats import binom, t

HERE = Path(__file__).resolve().parent
RULES = ('sites', 'edges', 'distance', 'online distance', 'product',
         'online product', 'sign', 'bounded', 'mixture', 'fixed t', 'fixed signs')


def rank(values):
    past = []
    scores = []
    for j, x in enumerate(values, 1):
        r = bisect_right(past, abs(x))
        past.insert(r, abs(x))
        scores.append(((x > 0)-(x < 0))*(r+1)/j)
    return np.asarray(scores)


def online(scores):
    stake, scale = 0., 1.
    for x in scores:
        yield stake*x
        g = x/(1+stake*x)
        scale += g*g
        stake = np.clip(stake+2*g/((2-log(3))*scale), 0., .5)


def replay(signed, distance, differences):
    # Multiplication must take place in an arbitrary-precision integer type.
    products = [int(x)*int(y) for x, y in differences]
    c = np.asarray(products, float)/2
    v = (differences.astype(float)**2).sum(1)/4
    ratio = np.divide(c, v, out=np.zeros_like(c), where=v > 0)
    history = np.r_[0., np.cumsum(v)[:-1]]/np.maximum(1, np.arange(len(v)))
    w = np.divide(c, history, out=np.zeros_like(c), where=history > 0)
    arms = [.9*rank(values.tolist()) for values in signed.T]
    for series in (distance.tolist(), products):
        r = rank(series)
        arms.extend([.9*r, np.fromiter(online(r), float)])
    arms.extend([.1*np.sign(c), .2*ratio])
    arms.extend(np.clip(np.tanh(a*w/(1-a*a)), -.9, .9)
                for a in (.025, .05, .10, .20))
    wealth = np.log1p(arms).cumsum(1)
    mixed = np.logaddexp.reduce(wealth[8:], axis=0)-log(4)
    crosses = np.vstack([wealth[:8], mixed]) >= log(20)
    rows = []
    for k in (128, 512, 4096):
        if k > len(c):
            break
        events = crosses[:, :k]
        hits = events.any(1)
        costs = np.where(hits, 1+events.argmax(1), k)
        y = c[:k]
        fixed = y.mean() > t.ppf(.95, k-1)*y.std(ddof=1)/np.sqrt(k)
        signs = binom.sf(np.sum(y > 0)-1, np.count_nonzero(y), .5) <= .05
        rows.append(np.column_stack((np.r_[costs, k, k], np.r_[hits, fixed, signs])))
    return np.stack(rows)


def main(out):
    if not __debug__:
        raise RuntimeError("Assertions required")
    with Path(out).open('x', newline='') as f:
        writer = csv.writer(f)
        writer.writerow('condition K rule hits mean_cost'.split())
        for condition in range(4):
            with np.load(HERE/f'energy{condition}.npz') as data:
                signed, distance, expected = (data[k] for k in ('signed', 'distance', 'cost_hit'))
            with np.load(HERE/'products'/f'condition{condition}.npz') as data:
                xy = data['differences']
                np.testing.assert_array_equal(expected[..., 4:6, :], data['cost_hit'])
            assert xy.shape == signed.shape == distance.shape+(2,)
            assert xy.shape[:2] == (8, 64)
            for g, s in np.ndindex(8, 64):
                actual = replay(signed[g, s], distance[g, s], xy[g, s])
                np.testing.assert_array_equal(actual, expected[g, s])
            for i, horizon in enumerate((128, 512, 4096)[:expected.shape[2]]):
                for j, name in enumerate(RULES):
                    costs, hits = expected[:, :, i, j].reshape(-1, 2).T
                    writer.writerow([condition, horizon, name, hits.sum(), costs.mean()])
            print('verified condition', condition, flush=True)
        for j in [1, 3]:
            base, mix = expected[:, :, 1, j], expected[:, :, 1, 8]
            gain = base[..., 0]-mix[..., 0]
            delta = mix[..., 1]-base[..., 1]
            print(RULES[j], 'mixture only, comparator only, mean saving, paired MCSE',
                  (delta == 1).sum(), (delta == -1).sum(), gain.mean(),
                  np.sqrt(gain.var(axis=1, ddof=1).sum()/64)/8)


if __name__ == '__main__':
    main(sys.argv[1])

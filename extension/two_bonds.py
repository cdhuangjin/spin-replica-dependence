"""Exact paired-start enumeration and a two-replica draw-index trace (S12.4)."""
from fractions import Fraction as Q
from itertools import product

SIGNS = (-1, 1)
STARTS = tuple(product(SIGNS, repeat=2))


def walk(start, tape, order, block):
    state = list(start)
    trace = []
    for t, b in enumerate(order):
        if t % block == 0:
            cursor = t
        # For a positive coupling the energy increment is -2 times the product.
        delta = -2*state[b]
        read = None
        if delta <= 0:
            state[b] *= -1
        else:
            read = cursor
            if tape[cursor] == 1:
                state[b] *= -1
            cursor += 1
        trace.append((delta, read))
    return tuple(state), trace


def moments(order, block):
    # Two independent starts with replacement, a single common tape.
    n = marginal = square = same = cross = total = 0
    for tape in product(SIGNS, repeat=4):
        endpoints = [walk(s, tape, order, block)[0] for s in STARTS]
        for x, y in product(endpoints, repeat=2):
            marginal += sum(x)
            square += sum(x)**2
            same += x[0]*y[0] + x[1]*y[1]
            cross += x[0]*y[1] + x[1]*y[0]
            total += sum(x)*sum(y)
            n += 1
    mean = Q(marginal, n)
    variance = Q(square, n)-mean**2
    diagonal, off = Q(same, n)-Q(1, 8), Q(cross, n)-Q(1, 8)
    covariance = Q(total, n)-mean**2
    assert n == 256 and mean == Q(-1, 2) and variance == Q(15, 8)
    assert diagonal + off == covariance
    return variance, diagonal, off, covariance, covariance/variance


def example():
    x, y = (1, -1), (-1, -1)
    args = ((-1, -1, 1, -1), (0, 0, 1, 1), 2)
    _, a = walk(x, *args)
    _, b = walk(y, *args)
    assert [r for _, r in a] == [None, 0, 2, None]
    assert [r for _, r in b] == [0, 1, 2, None]
    both = [(u, v) for (_, u), (_, v) in zip(a, b) if u is not None and v is not None]
    assert len(both) == 2 and sum(u == v for u, v in both) == 1
    return a, b


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run without optimization")
    print("Trace (energy change, zero-based index or None)", example())
    print("order, block size, variance, same, ordered cross, covariance, relative increase")
    for order in ((0, 0, 1, 1), (0, 1, 0, 1)):
        for block in (1, 4):
            row = moments(order, block)
            assert row[-1] == (Q(11, 15) if block == 1 else
                               Q(13, 60) if order[1] == 0 else Q(23, 60))
            print("".join(str(b+1) for b in order), block, *row)

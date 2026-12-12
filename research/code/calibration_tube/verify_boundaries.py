"""Check event ties and exact rational witnesses for the coverage and DD gates."""

from fractions import Fraction as Q
from itertools import product

import numpy as np

from tube import TubeScan


def verify_events():
    a = np.array([[1, 0], [-2, 0], [0, 1], [0, -1], [1, 2], [-1, 2], [1, 2], [0, 0]], dtype=float)
    for r_limit in [None, 0.3]:
        index = TubeScan(a, np.zeros(2), np.array([1., 0.]), block=2, r_limit=r_limit)
        for t, e in product([-0.6, -0.5, -0.25, 0, 0.25, 0.5, 0.6], [-1, -0.3, 0, 0.3, 1]):
            y = np.array([t, e])
            g, h = index.evaluate(y)
            raw = 1 + a @ y
            np.testing.assert_allclose(g, a.T @ np.clip(raw, 0.5, 2) / len(a), atol=2e-15)
            inner = a[(raw > 0.5) & (raw < 2)]
            closed = a[(raw >= 0.5) & (raw <= 2)]
            assert np.linalg.eigvalsh(h-inner.T @ inner/len(a)).min() >= -2e-15
            assert np.linalg.eigvalsh(closed.T @ closed/len(a)-h).min() >= -2e-15
        assert 0 < index.fallbacks < index.calls


def clip(x, lo, hi):
    return min(hi, max(lo, x))


def verify_exact_examples():
    first = 2 * Q(3, 5)**2 / 30 + Q(1, 50)
    second = 2 * Q(4, 5)**2 / 30
    assert 30 * min(first, second) == Q(32, 25) > Q(31, 25)
    for s in [Q(-1, 4), Q(0), Q(1, 4)]:
        assert clip(Q(6, 5) + Q(4, 5)*s, -2, 1) == 1
        assert clip(Q(6, 5) - Q(4, 5)*s, -2, 1) == 1
        assert 2 * Q(3, 5) + Q(1, 50) * 2 == Q(31, 25)

    # At equality the root in the box may extend to a full exterior ray.
    assert clip(Q(3), -1, 1) - 1 == 0
    assert Q(1)**2 == Q(1, 2)**2 * (Q(3)-1)**2
    assert clip(Q(0), -1, 1) - 1 < 0

    epsilon = Q(1, 100)
    scalar_ratio2 = 1 / ((1+epsilon)**2 + epsilon**2)
    assert scalar_ratio2 > Q(49, 50) > Q(1, 5)
    for a in [Q(1, 2), Q(1)]:
        assert a*a / ((1+a)**2+1) <= Q(1, 5)


if __name__ == "__main__":
    verify_events()
    verify_exact_examples()
    print("70 tube queries and exact rational boundary examples passed.")

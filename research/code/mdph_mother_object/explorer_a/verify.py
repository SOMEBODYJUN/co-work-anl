"""Deterministic rational checks for the coupled-projection report."""
from fractions import Fraction as Q
from itertools import product
from math import gcd

s = Q(1, 2)
v, u, zero = (Q(1), Q(0)), (Q(0), Q(1)), (Q(0), Q(0))
W = ((Q(1), s), (s, Q(1)))
Winv = ((Q(4, 3), Q(-2, 3)), (Q(-2, 3), Q(4, 3)))


def combine(a, x, b, y):
    return tuple(a * p + b * q for p, q in zip(x, y, strict=True))


def apply(A, X):
    return tuple(combine(a, X[0], b, X[1]) for a, b in A)


def diff(x, y):
    return combine(1, x, -1, y)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def energy(R):
    a, b = R
    return dot(a, a) + dot(a, b) + dot(b, b)


def anchor(p, family):
    return p + (v if family == 0 else p)


def value(X, p, q, family):
    return energy(tuple(diff(x + zero, anchor(y, family))
                        for x, y in zip(X, (p, q), strict=True)))


def c(x):
    return (Q(1, 4) + Q(7, 4) * x[0], 1 - x[0] / 2)


def check_pair():
    ell = (2, 7)
    X = (v, u)
    F = tuple(c(x) for x in X)  # d_S(x)=1 at both visible unit vectors
    assert apply(W, apply(Winv, X)) == X
    assert all(dot(ell, c(x)) == Q(15, 2) for x in (*X, zero))
    Y = tuple(map(diff, X, apply(Winv, F)))
    assert Y == ((Q(-3, 2), Q(0)), v)
    assert sum(dot(ell, diff(y, x)) for x, y in zip(X, Y, strict=True)) == -10
    equal_opposite = (v, diff(zero, v))
    assert value(equal_opposite, *equal_opposite, 0) == 3
    assert value(equal_opposite, *equal_opposite, 1) == 1
    assert value(X, *X, 0) == 3
    assert value(Y, diff(zero, v), v, 1) == Q(5, 4)
    old_sum = combine(1, X[0], 1, X[1])
    start_lower_1 = 1 + dot(old_sum, old_sum) / 4
    end_lower_0 = 3 + (Q(3, 2) - 1) ** 2 / 2
    assert start_lower_1 == Q(3, 2) and end_lower_0 == Q(25, 8)
    print("opposite pair: E0=3 E1=1")
    print("forward step: E0=3 to >=25/8; E1>=3/2 to <=5/4")
    # A finite grid only gives upper bounds. No numerical optimum is assumed.
    grid = [(-Q(1), Q(0))]
    for a in range(1, 7):
        for b in range(-6, 7):
            if gcd(a, b) == 1:
                grid.append((Q(a*a-b*b, a*a+b*b), Q(2*a*b, a*a+b*b)))
    assert all(dot(p, p) == 1 for p in grid)
    minima = [min(value(T, p, q, i) for p, q in product(grid, repeat=2))
              for i in range(2) for T in (X, Y)]
    assert minima[0] == 3 and minima[1] >= end_lower_0
    assert minima[2] >= start_lower_1 and minima[3] <= Q(5, 4)
    print("grid size", len(grid), "minima E0(X), E0(Y), E1(X), E1(Y):",
          *(str(q) for q in minima))


def check_projection_iteration():
    gamma = Q(4, 5)
    delta = max(abs(1 - gamma / a) for a in (1 - s, 1 + s))
    assert delta == Q(3, 5)
    R = ((Q(1, 8),), (Q(-1, 8),))
    Rnew = tuple(combine(1, a, -gamma, b)
                 for a, b in zip(R, apply(Winv, R), strict=True))
    assert Rnew == tuple(tuple(-delta * t for t in row) for row in R)
    assert energy(Rnew) == delta**2 * energy(R)
    print("projection gamma=4/5 sharp Euclidean distance factor", delta)


def check_affine_lift():
    # f(t,z)=1+t^2/2, M=diag(1,0). The lifted support first touches at t.
    grid = [Q(i, 3) for i in range(-9, 10)]
    for t, y in product(grid, repeat=2):
        f = 1 + t*t/2
        p = t - t/2
        height_sq = f - t*t/4
        upper = (y - p)**2 + height_sq
        assert upper == f + t*(y-t) + (y-t)**2
        assert upper - (1 + y*y/2) == (t-y)**2 / 2
    print("singular affine lift:", len(grid)**2, "support identities")


if __name__ == "__main__":
    check_pair()
    check_projection_iteration()
    check_affine_lift()

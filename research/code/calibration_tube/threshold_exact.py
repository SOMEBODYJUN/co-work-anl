"""Rational certificate for the exact strong-monotonicity radius of the Covertype tube.

OPENBLAS_NUM_THREADS=1 python threshold_exact.py covtype.data.gz > threshold_exact.json

Listed row numbers are zero-based. The input is the exact dyadic matrix produced
by the common binary64 preprocessing. No optimization solver runs in this proof.
"""
import argparse
from fractions import Fraction as F
import hashlib
import json
import math

import numpy as np

from calibration_common import COVTYPE_SHA256, calibration_path, load_model

CORE = (1462, 65627, 532909, 547925, 229035, 559069, 212055, 473840,
        475829, 426699, 33606, 441816, 252671)
LEFT = 339518
SUPPORT = (338842, 340853, 344072)
LIMIT = F(135, 1000)
CURVATURE = F(3, 40)


def require(flag, label):
    if not flag:
        raise ArithmeticError(label)


def vec(x):
    return [F(float(xj)) for xj in x]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def solve(M, rhs):
    """Gauss-Jordan over rationals for the four-dimensional certificate."""
    n = len(M)
    W = [list(row) + [b] for row, b in zip(M, rhs, strict=True)]
    for j in range(n):
        idx = next(i for i in range(j, n) if W[i][j] != 0)
        W[j], W[idx] = W[idx], W[j]
        pivot = W[j][j]
        W[j] = [x / pivot for x in W[j]]
        for i in range(n):
            if i != j:
                W[i] = [x - W[i][j] * y for x, y in zip(W[i], W[j])]
    result = [row[-1] for row in W]
    require(all(dot(row, result) == b for row, b in zip(M, rhs)), 'bad linear system')
    return result


def check_gram(rows):
    """Positive definite Gram minus 3/40 I via exact Schur complements."""
    p = len(rows)
    M = [[sum(row[i] * row[j] for row in rows) - CURVATURE * (i == j)
          for j in range(p)] for i in range(p)]
    for k in range(p):
        require(M[k][k] > 0, ('bad curvature pivot', k))
        for i in range(k + 1, p):
            factor = M[i][k] / M[k][k]
            for j in range(k + 1, p):
                M[i][j] -= factor * M[k][j]


def check_bounds(a, u, v, left, right, check_lower):
    """For every t in [left,right], every e of norm <= LIMIT, test strict hinges."""
    for t in (left, right):
        q = dot(a, u) + t * dot(a, v)
        for margin in ([1 - q, q + F(1, 2)] if check_lower else [1 - q]):
            require(margin > 0 and margin**2 > LIMIT**2 * dot(a, a), 'score bound')


def all_fourth(A, fourth, y):
    """All 36,968 scores checked by clearing the exact dyadic denominators of A."""
    den = math.lcm(*(z.denominator for z in y))
    num = [int(z * den) for z in y]
    scale = 2**96
    tight = []
    least_slack = None
    for i in fourth:
        s = (den * scale) // 2
        for x, w in zip(A[i], num, strict=True):
            p, q = float(x).as_integer_ratio()
            require(scale % q == 0, 'dyadic denominator')
            s += p * (scale // q) * w
        require(s <= 0, ('fourth score above lower hinge', i))
        if s == 0:
            tight.append(int(i))
        elif least_slack is None or -s < least_slack:
            least_slack = -s
    require(tuple(tight) == SUPPORT, ('wrong tight rows', tight))
    return F(least_slack, den * scale)


def certify(A, anchor, direction):
    n, p = A.shape
    require((n, p) == (581012, 14), 'matrix shape')
    require(np.all(A[:, 0] == 1.) and np.all((A[:, -3:] == 0.) | (A[:, -3:] == 1.)), 'features')
    sums = A[:, -3:].sum(axis=1)
    require(bool(np.all(sums <= 1.)), 'wilderness indicators')
    fourth = np.flatnonzero(sums == 0.)
    require(len(fourth) == 36968 and np.all(sums[list(CORE)] == 1.) and
            np.all(sums[[LEFT, *SUPPORT]] == 0.), 'wilderness membership')
    u, v = vec(anchor), vec(direction)
    core = [vec(A[i]) for i in CORE]
    c = [vec(A[i]) for i in SUPPORT]
    left = vec(A[LEFT])
    for a in core:
        check_bounds(a, u, v, F(-1, 4), F(1, 4), True)
    check_bounds(left, u, v, F(-1, 4), F(-1, 10), True)
    for a in c:
        check_bounds(a, u, v, F(-1, 10), F(1, 4), False)
    for a in [left, *c]:
        check_gram(core + [a])

    r = [dot(row, v) for row in c]
    require(any(r), 'direction vanishes on all witnesses')
    M = [[dot(row, col) for col in c] + [-r[i]] for i, row in enumerate(c)] + [r + [F(0)]]
    rhs = [F(1, 2) + dot(row, u) for row in c] + [F(0)]
    solution = solve(M, rhs)
    lam, t = solution[:-1], solution[-1]
    require(all(x > 0 for x in lam) and F(-1, 10) < t < F(1, 4), 'dual sign or t')
    e = [-dot(lam, col) for col in zip(*c)]
    e2 = dot(e, e)
    require(dot(e, v) == 0 and 0 < e2 < LIMIT**2, 'lateral direction')
    y = [ui + t * vi + ei for ui, vi, ei in zip(u, v, e)]
    slack = all_fourth(A, fourth, y)
    digits = 15
    k = math.isqrt((e2.numerator * 10**(2 * digits)) // e2.denominator)
    require(F(k, 10**digits)**2 < e2 < F(k + 1, 10**digits)**2, 'radius bracket')
    return dict(source_sha256=COVTYPE_SHA256, matrix_sha256=hashlib.sha256(A.tobytes()).hexdigest(),
                common_rows=list(CORE), left_row=LEFT, support_rows=list(SUPPORT),
                support_multipliers=[str(x) for x in lam], t_exact=str(t), t_approx=float(t),
                radius_squared_exact=str(e2), radius_strict_lower=f'0.{k:015d}',
                radius_strict_upper=f'0.{k+1:015d}', mu=str(CURVATURE/n),
                fourth_row_count=len(fourth), min_other_slack_approx=float(slack))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('archive')
    args = parser.parse_args()
    A = load_model(args.archive)
    u, v, _, _ = calibration_path(A, count=1)
    print(json.dumps(certify(A, u, v), indent=2))

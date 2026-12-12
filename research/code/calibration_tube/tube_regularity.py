"""Reproducible integer certificate on the binary64 Covertype matrix.

OPENBLAS_NUM_THREADS=1 python tube_regularity.py covtype.data.gz > tube_regularity.json
The proof uses integer inequalities, not floating point eigenvalues. It certifies
the input after preprocessing, not the idealized population moments or timings.
"""
import argparse
from fractions import Fraction
import hashlib
import json
import math

import numpy as np

from calibration_common import COVTYPE_SHA256, calibration_path, load_model

D = 2**17
KDEN = 100000
WITNESS = (-22, 28, 29, -22, -8, -19, 23, 22, 34, 3, 15, 0, 0, 0)


def require(test, detail):
    if not test:
        raise ArithmeticError(detail)


def fixed_point(x):
    require(bool(np.isfinite(x).all()) and np.max(np.abs(x)) < 16, 'range')
    # Binary powers of two introduce no rounding at this scale.
    return np.rint(x * D).astype(np.int64)


def spd_bareiss(G, n, k):
    """Sylvester criterion via integer leading minors of KDEN^2 G - n D^2 k^2 I."""
    p = G.shape[0]
    M = [[int(G[i, j]) * KDEN**2 - (n * D**2 * k**2 if i == j else 0)
          for j in range(p)] for i in range(p)]
    previous = 1
    for i in range(p):
        pivot = M[i][i]
        require(pivot > 0, ('nonpositive minor', i + 1, pivot))
        for j in range(i + 1, p):
            for l in range(i + 1, p):
                M[j][l], rem = divmod(pivot * M[j][l] - M[j][i] * M[i][l], previous)
                require(rem == 0, 'nonexact Bareiss division')
        previous = pivot
    return p


def certify(A, anchor, v):
    n, p = A.shape
    require((n, p) == (581012, 14), 'unexpected matrix shape')
    require(n * (16 * D)**2 < 2**63, 'unsafe Gram accumulation')
    require(bool(np.all(A[:, 0] == 1.)) and bool(np.all((A[:, -3:] == 0) | (A[:, -3:] == 1))),
            'intercept or wilderness values')
    count = A[:, -3:].sum(axis=1)
    require(bool(np.all(count <= 1)), 'not a partition')
    Q, U, V = map(fixed_point, [A, anchor, v])
    q2 = np.einsum('ij,ij->i', Q, Q)
    require(int(q2.max()) <= (14 * D)**2, 'matrix norm bound')
    require(int(U @ U) <= 2*D**2 and int(V @ V) <= 2*D**2, 'vector norm bound')
    require(int(V @ V)*100 >= D**2*99, 'direction norm too small')
    # np.sqrt is merely a proposal, accepted only after integer verification.
    qceil = np.sqrt(q2).astype(np.int64) + 1
    require(bool(np.all((qceil > 0) & (qceil <= 15*D) & (qceil**2 >= q2))), 'bad upper bound')
    qu, qv = Q @ U, Q @ V
    cases = []
    for m, k in ((0, 2400), (1, 2380), (15, 1850), (16, 1800), (20, 1700),
                 (50, 840), (100, 190), (150, None)):
        # |t|<=1/4, ||e||<=m/1000. Multiply both inequalities by 4000 D^2.
        spread = 1000*np.abs(qv) + 4*m*D*(qceil + 2) + 4000*40*D
        free = (4000*qu - spread > -2000*D**2) & (4000*qu + spread < 4000*D**2)
        S = Q[free]
        row = {'radius_milli': m, 'common_free': len(S), 'wilderness4': int(np.sum(count[free] == 0))}
        if k is not None:
            G = S.T @ S
            checks = spd_bareiss(G, n, k)
            margin = Fraction(k, KDEN) - Fraction(2, D)
            require(margin > 0, 'no singular-value margin')
            row.update(positive_minors=checks, k=k, mu_fraction=str(margin**2),
                       mu_approx=float(margin**2))
        cases.append(row)

    # y = anchor + WITNESS/500. The wilderness-4 rows all lie strictly
    # below the lower hinge, even after moving by +/-0.001 times h.
    d = np.array(WITNESS, dtype=np.int64)
    require(int(d @ d) < 74**2, 'witness too long')
    absent = count == 0
    top = int(np.max(500*qu[absent] + D*(Q[absent] @ d) + 500*34*D))
    upper = Fraction(top, 500*D**2)
    require(upper + Fraction(1, 1000) < -Fraction(1, 2), 'clamp not certified')
    return {'source_sha256': COVTYPE_SHA256, 'matrix_sha256': hashlib.sha256(A.tobytes()).hexdigest(),
            'anchor': anchor.tolist(), 'direction': v.tolist(), 'D': D, 'k_denominator': KDEN,
            'cases': cases,
            'counterexample': {'d_numerator': list(WITNESS), 'd_denominator': 500,
                               'd_squared_numerator': int(d @ d), 'wilderness4': int(absent.sum()),
                               'max_score_upper_fraction': str(upper),
                               'max_score_upper_approx': float(upper),
                               'h': [1] + [0]*10 + [-1]*3, 's_range': ['-1/1000', '1/1000']}}


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('archive')
    args = parser.parse_args()
    A = load_model(args.archive)
    u, v, _, _ = calibration_path(A, count=1)
    print(json.dumps(certify(A, u, v), indent=2, allow_nan=False))

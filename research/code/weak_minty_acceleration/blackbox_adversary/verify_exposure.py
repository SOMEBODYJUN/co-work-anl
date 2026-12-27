"""Exact boundary checks for the repeated-block exposure argument.

Run with Python 3.12 and SymPy 1.14. No random samples or floating point.
The finite projection average tests the trace identity, not Haar sampling.
"""
from itertools import combinations
from math import comb

from sympy import GramSchmidt, Matrix, Rational as Q, eye, zeros


def constants():
    sigma = Q(1, 1024)
    # -log(1-u)/u is increasing. Square the bound for |B|^(-n).
    assert (1 - Q(18, 64)) ** -3 < Q(17, 10) ** 2
    assert sigma + Q(9, 100) < Q(1, 10)
    mass = Q(17, 10) / (Q(81, 100) * Q(9, 100))
    assert mass < 24
    unweighted, weighted = 24 * Q(16, 9), 2 * 24
    c_min = sigma - (sigma / 2) ** 2 * unweighted
    az_sq = sigma**2 / (1 - sigma**2) + (sigma / 2) ** 2 * weighted
    assert 1 + (sigma / 2) ** 2 * unweighted < Q(101, 100) ** 2
    assert az_sq < Q(1, 275) ** 2 and az_sq < 4**2 * c_min**2 and c_min > 0
    assert 1 / (1 - sigma**2) + 4 * weighted < 14**2
    assert sigma**-2 + 36 * unweighted < 1100**2
    assert 4 + Q(5, 2) * Q(8, 3) * 14 < 98
    slack = 1 - 2 * Q(98, 275) - Q(98, 275) ** 2
    assert slack > 0
    assert Q(101, 100) + Q(1024, 2300) < Q(3, 2)
    assert 1 + Q(9, 256) < Q(25, 24) ** 2
    assert 1 - Q(1100, 2300) > Q(25, 48)
    assert Q(8 * 14, 1792) == Q(1, 16)
    expected = Q(15, 16) / (2300 * Q(101, 100)) ** 2
    assert expected > Q(1, 2400) ** 2
    print(f"mass <= {mass} < 24, slack >= {slack}, scaled expectation >= {expected}")
    # Blindly forcing the inactive block to equal Ax at small positive x.
    x = Q(1, 1000)
    defect = sigma * x * (x - 1) + (sigma * x) ** 2
    assert defect < 0  # even allowing tau = 1
    print(f"naive scalar deadzone WMVI defect at x=1/1000, tau=1: {defect}")


def projector(d, basis):
    """The vectors in basis are nonzero and pairwise orthogonal."""
    return sum((a * a.T / a.dot(a) for a in basis), zeros(d))


def complement(d, vectors):
    orth = Matrix.hstack(*vectors).T.nullspace() if vectors else eye(d).columnspace()
    return GramSchmidt(orth)


def trace_checks():
    # C may be trivial, contain e, or contain a small component of e.
    d = 7
    e, u, v, w, x, *_ = eye(d).columnspace()
    c = 10_000 * e + (5_000**2 - 1) * u
    count = 0
    for C in [[], [e], [c], [c, v + w], [c, v + w, x]]:
        pc = projector(d, C)
        for restricted in range(3):  # dim E_t = 0, 1, 2
            # The restricted rows are perpendicular to C and e.
            first = complement(d, C + [e])[:restricted]
            p1 = projector(d, first)
            assert p1 * e == zeros(d, 1) and pc * p1 == zeros(d)
            free_basis = complement(d, C + first)
            k = 2 - restricted
            # Average over all k-element subsets of a fixed orthogonal basis.
            # This finite law has the required projector first moment.
            mean = zeros(d)
            for rows in combinations(free_basis, k):
                mean += projector(d, rows)
                count += 1
            mean /= comb(len(free_basis), k)
            expected = Q(k, d - len(C) - restricted)
            assert mean == expected * (eye(d) - pc - p1)
            assert e.dot(mean * e) == expected * (1 - e.dot(pc * e))
    print(f"trace identity: 15 cases, {count} coordinate subspaces")


def block_checks():
    # One nonnormal two-dimensional toy block, D not a scalar multiple of I.
    # x is stored as a matrix with copy-space vectors as rows.
    A = Matrix([[1, -2], [2, 2]]) / 8
    D = eye(2) - A.T * A
    z, q = Matrix([1, 0]), Matrix([1, Q(-1, 2)])
    c0 = z.dot(A * z)
    b = A.T * z / c0
    assert q.dot(A * z) == 0 and q.dot(z) == 1
    assert D.det() > 0 and D[0, 0] > 0 and D[0, 1] != 0
    e, u, *_ = eye(7).columnspace()
    C = 10_000 * e + (5_000**2 - 1) * u
    radius = 5_000**2 + 1
    assert C.dot(C) == radius**2
    pc = projector(7, [C])
    assert e.dot(pc * e) < Q(1, 1792) ** 2
    Qsq = q.dot(D.inv() * q)
    Z = z * e.T
    count = 0
    for sign in (-1, 1):
        for amp in (Q(1, 10**150), Q(1, radius), Q(2, radius), 10**150):
            X = sign * amp * Matrix([3, 1]) * C.T
            v = X.T * b
            r = amp * radius
            assert v.dot(v) == r**2 and (r <= 1 or r >= 2)
            pv = v if r <= 1 else Q(3, 2) * v / r
            for h in (0, Q(1, 2), 1):
                w = (1 - h) * e + h * pv
                Y = X - z * w.T
                G = A * Y
                cross = (G.T * (X - Z)).trace() - (G.T * Y).trace()
                assert cross == c0 * (w - e).dot(v - w) >= 0
                if h == 1:
                    assert G * pc == G
                else:
                    assert q.T * G * (eye(7) - pc) == zeros(1, 7)
                count += 1
            # Add an arbitrary vector in E_1 tensor e before testing the
            # normalized gate. The unknown component is not orthogonal to C.
            for multiplier in (-10**150, 0, 10**150):
                T = X + multiplier * A * Z
                gate_sq = q.dot(T * e) ** 2 / (1 + (T.T * D * T).trace() / 64)
                assert gate_sq <= 64 * Qsq * e.dot(pc * e) < Q(1, 16) ** 2
    print(f"rational toy block: {count} WMVI identities and 24 gate bounds, scales 10^(-150)..10^150")


if __name__ == "__main__":
    constants()
    trace_checks()
    block_checks()

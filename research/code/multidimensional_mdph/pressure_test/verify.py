#!/usr/bin/env python3
"""Exact algebra for the signed two-lag example and the two-anchor endpoint test."""
import sys
import sympy as sp


def polar_square(v):
    return v * v.T


def check_signed():
    r, b, x = sp.Rational, sp.sqrt(7), sp.Symbol("x", real=True)
    star, threshold = (3 - b) / 4, (1 + 2 * b) / 9
    z = sp.Symbol("z")
    inertia = z / 2 - z**2 / 4
    assert sp.expand(4 * (1 - inertia) - (z**2 - 2 * z + 4)) == 0
    assert set(sp.solve(1 - inertia, z)) == {1 + sp.I * sp.sqrt(3), 1 - sp.I * sp.sqrt(3)}
    assert all(sp.Abs(root) == 2 for root in sp.solve(1 - inertia, z))

    def mod2(poly):
        return sp.expand(poly * poly.subs(z, 1 / z))

    substitutions = {x: (z + 1 / z) / 2}
    numerator = 9 - 12 * x
    denominator = 13 - 20 * x + 16 * x**2
    assert sp.expand(numerator.subs(substitutions) - 16 * (
        mod2(inertia) + r(3, 4) * mod2(z) - r(1, 4) * mod2(z + z**2))) == 0
    assert sp.expand(denominator.subs(substitutions) - 16 * mod2(1 - inertia)) == 0
    assert -1 < star < 1
    assert sp.expand(threshold * denominator - numerator - 16 * threshold * (x - star)**2) == 0
    factor = 1 - 2 * star * z + z**2
    assert sp.expand((threshold * denominator - numerator).subs(substitutions)
                     - 4 * threshold * mod2(factor)) == 0

    # w is the new velocity.  The old velocities are u and v.
    w, u, v = (sp.eye(3)[:, i] for i in range(3))
    correction = u / 2 - v / 4
    Q = (threshold * polar_square(w - correction) - polar_square(correction)
         - r(3, 4) * polar_square(u) + polar_square(u + v) / 4)
    C = sp.expand(Q - threshold * polar_square(w - 2 * star * u + v) / 4)
    P = sp.Matrix([[2 + 4*b, -5 - b], [-5 - b, -4 + b]]) / 24
    new, old = sp.eye(3)[:2, :], sp.eye(3)[1:, :]
    assert sp.simplify(C - new.T * P * new + old.T * P * old) == sp.zeros(3)
    assert sp.simplify(P.det()) < 0

    # Coordinates (x_j - s, u, v).  The full energy, unlike P, is nonnegative.
    current, previous, before = w, w - u, w - u - v
    c = r(3, 4)
    center = (current - previous / 2 + before / 4) / c
    base = polar_square(current) - polar_square(previous) / 2 + polar_square(before) / 4
    residual = sp.simplify(base + old.T * P * old - c * polar_square(center))
    V = sp.Matrix([[4*b - 6, 3 - b], [3 - b, b]]) / 24
    assert sp.simplify(residual - old.T * V * old) == sp.zeros(3)
    assert V[0, 0] > 0 and sp.simplify(V.det()) == r(1, 48)
    print("T =", threshold, "| maximizing cos =", star)
    print("FR and telescoping identities exact | det(P) < 0 | centered det = 1/48")


def check_anchors():
    delta = sp.Symbol("delta", real=True, nonnegative=True)
    points = [sp.Matrix([i, 0]) for i in (0, 1)]
    anchors = [sp.Matrix([-sp.S.Half, sp.sqrt(3)/2]),
               sp.Matrix([sp.S.Half, sp.sqrt(delta + sp.Rational(3, 4))])]
    table = sp.Matrix(2, 2, lambda i, j: (points[i] - anchors[j]).dot(points[i] - anchors[j]))
    slopes = sp.Matrix(2, 2, lambda i, j: 2 * (points[i] - anchors[j])[0])
    assert table == sp.Matrix([[1, 1 + delta], [3, 1 + delta]])
    assert slopes == sp.Matrix([[1, -1], [3, 1]])
    print("Two-node slope = 1 | chosen anchors [0,2] | all anchors (0,2)")


if __name__ == "__main__":
    print("Python", sys.version.split()[0], "SymPy", sp.__version__)
    check_signed()
    check_anchors()

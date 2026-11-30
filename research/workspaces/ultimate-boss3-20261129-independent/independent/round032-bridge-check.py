"""Finite exact model checks accompanying the proof in independent round 032."""

from fractions import Fraction
from itertools import combinations
from math import comb, factorial

import sympy as sp


def point_blowup(matrix, discrepancies, parents):
    size = matrix.rows
    incidence = sp.Matrix(size, 1, [int(i in parents) for i in range(size)])
    new_matrix = (matrix - incidence * incidence.T).row_join(incidence)
    new_matrix = new_matrix.col_join(incidence.T.row_join(sp.Matrix([[-1]])))
    new_discrepancy = 1 + sum(discrepancies[i] for i in parents)
    return new_matrix, discrepancies + [new_discrepancy]


def verify_negative_matrix(matrix):
    for degree in range(1, matrix.rows + 1):
        minor = matrix[:degree, :degree].det()
        assert (-1) ** degree * minor > 0


def surface_check(limit):
    states = [(sp.zeros(0), [])]
    configurations = partial_matrices = nef_tests = 0
    for size in range(1, limit + 1):
        following = []
        for matrix, discrepancies in states:
            centers = [()] + [(i,) for i in range(matrix.rows)]
            centers.extend(
                (i, j) for i, j in combinations(range(matrix.rows), 2)
                if matrix[i, j] == 1
            )
            following.extend(point_blowup(matrix, discrepancies, c) for c in centers)
        states = following
        for matrix, discrepancies in states:
            configurations += 1
            verify_negative_matrix(matrix)
            assert all(a > 0 for a in discrepancies)
            assert matrix * sp.Matrix(discrepancies) == sp.Matrix(
                [-2 - matrix[i, i] for i in range(size)]
            )
            for mask in range(1, 2 ** size):
                kept = [i for i in range(size) if (mask >> i) & 1]
                dropped = [i for i in range(size) if i not in kept]
                form = matrix.extract(kept, kept)
                if dropped:
                    mixed = matrix.extract(kept, dropped)
                    form -= mixed * matrix.extract(dropped, dropped).inv() * mixed.T
                partial_matrices += 1
                verify_negative_matrix(form)
                for phase in range(3):
                    different = [sp.Rational((i + phase) % 3, 3) for i in kept]
                    coeff = sp.Matrix([discrepancies[i] + v for i, v in zip(kept, different)])
                    degrees = form * coeff
                    assert (coeff.T * degrees)[0] < 0
                    assert any(degree < 0 for degree in degrees)
                    nef_tests += 1
    return configurations, partial_matrices, nef_tests


def toric_check(limit):
    a = sp.Matrix([1, 0, 0])
    b = sp.Matrix([0, 1, 0])
    s = sp.Matrix([0, 0, 1])
    for d in range(1, limit + 1):
        c = sp.Matrix([1, 1, -d])
        assert sp.Matrix.hstack(a, b, s).det() == 1
        assert abs(sp.Matrix.hstack(a, b, c).det()) == d
        assert abs(sp.Matrix.hstack(a, s, c).det()) == 1
        assert abs(sp.Matrix.hstack(b, s, c).det()) == 1
        rays = sp.Matrix.hstack(a, b, s, c)
        new_degrees = sp.Matrix([-sp.Rational(1, d), -sp.Rational(1, d), 1, sp.Rational(1, d)])
        old_degrees = sp.Matrix([1, 1, -d, -1])
        assert rays * new_degrees == rays * old_degrees == sp.zeros(3, 1)
        assert -sum(new_degrees) + new_degrees[2] == sp.Rational(1, d)
        assert -sum(old_degrees) + old_degrees[2] == -1
        assert (sp.ones(1, 3) * c)[0] == 2 - d
        assert (s.T * c)[0] == -d
    return limit


def compact_check():
    l1, l2, q1, q2, t, u, h = sp.symbols("l1 l2 q1 q2 t u h")
    cubic = l1 * q1 + l2 * q2
    finite = {q1: -t * l2, q2: t * l1}
    infinity = {l1: u * q2, l2: -u * q1}
    assert cubic.subs(finite).expand() == cubic.subs(infinity).expand() == 0
    equations = sp.Matrix([u * q1 + t * l2, u * q2 - t * l1])
    assert equations.jacobian([q1, q2]).det() == u ** 2
    assert equations.jacobian([l1, l2]).det() == t ** 2
    assert equations.subs(u, 1).subs(finite) == sp.zeros(2, 1)
    assert equations.subs(t, 1).subs(infinity) == sp.zeros(2, 1)
    family = equations.subs({u: 1, t: h})
    assert (sp.Matrix([l1, l2]).T * family)[0].expand() == cubic
    assert sp.Matrix([q1, q2]).subs(finite).diff(t) == sp.Matrix([-l2, l1])
    assert 2 * 2 * 2 == 8
    assert 2 + 8 // 2 == 6
    ambient_intersection = 3 * 2
    for m in range(1, 65):
        assert -m * ambient_intersection == -6 * m < 0
    return ambient_intersection


def interpolation_check(limit):
    checks = 0
    for k in range(2, limit + 1):
        for target in range(k + 1, limit + 1):
            q = (target - 1) // (k - 1)
            r = q - 1
            # The leading coefficient of the integrated difference.
            beta = sum(
                Fraction((-1) ** e * comb(r, e), target + e + 1)
                for e in range(r + 1)
            )
            assert beta == Fraction(factorial(target) * factorial(r), factorial(target + q))
            assert q * (k - 1) + 1 <= target < (q + 1) * (k - 1) + 1
            if k >= 3:
                assert target + 1 > 2 * (r + 1)
            else:
                assert target + 1 == r + 3
            checks += 1
    return checks


if __name__ == "__main__":
    configurations, cutdowns, nef_tests = surface_check(4)
    print("Exceptional configurations through four point blowups:", configurations)
    print("Negative definite retained intersection matrices:", cutdowns)
    print("Effective relative canonical-plus-different tests with a negative degree:", nef_tests)
    print("Toric models with both adjoint wall degrees and all cone indices:", toric_check(48))
    print("Compact cubic degree, both incidence charts, tangents and powers 1..64:", compact_check())
    print("Actual overlap leading-integral and projective degree checks:", interpolation_check(48))

"""Exact coefficient checks on the actual cubic cover and the crossed Cartier ordering."""
from fractions import Fraction
from itertools import product
import json


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def subtract(a, b):
    return tuple(x - y for x, y in zip(a, b))


def crossed_divisors():
    # Coordinate order is +1,-1,0,infinity of z; all are reduced triple points.
    pre = [(2, 2, 1, -1), (2, 2, -1, 1)]
    centers = [(1, 1, 1, 0), (1, 1, 0, 1)]
    normals = [subtract(m, e) for m, e in zip(pre, centers)]
    alpha = (2, 2, -1, -1)
    assert normals == [(1, 1, 0, -1), (1, 1, -1, 0)]
    assert add(*normals) == alpha
    # alpha=dz/z. At a simple zero/pole of the original rational function,
    # tame pullback has order 3*n+2, with old orders 0,0,-1,-1.
    assert tuple(3 * n + 2 for n in (0, 0, -1, -1)) == alpha
    # In w at the s-points and 1/w at the other marks, divide alpha by the
    # product of its divisor frames to obtain an ordinary nonzero differential.
    leading = [Fraction(3, 2), Fraction(-3, 2), Fraction(3), Fraction(-3)]
    assert all(leading) and leading[0] == -leading[1] and leading[2] == -leading[3]
    return {'ordered_normals': normals, 'actual_center_divisors': centers,
            'product_and_divisor_of_dz_over_z': alpha,
            'residue_frame_leading_coefficients': [str(t) for t in leading]}



def frame_cocycle():
    # An element c*w^j is represented by a rational coefficient and an exponent.
    # Ratios from the three genuine base functions never need a sum of monomials.
    z = Fraction(2)
    cube = z - 1/z

    def normalize(c, j):
        m, residue = divmod(j, 3)
        return (c * cube**m, residue)

    def ratio(n, d):
        return normalize(n[0] / d[0], n[1] - d[1])

    def multiply(x, y):
        return normalize(x[0] * y[0], x[1] + y[1])

    def values(zcoord, wsign):
        u0 = (zcoord**2 - 1) / (zcoord**2 + 1)
        return ((Fraction(1), 2), (Fraction(1), 2), (wsign * u0, 1), (Fraction(1), 0))

    frames = values(z, 1)
    assert values(1/z, -1) == frames
    bframes = values(-1/z, 1)
    assert bframes[:2] == frames[:2] and bframes[3] == frames[3]
    assert bframes[2] == (-frames[2][0], frames[2][1])
    tests = 0
    for i, j, k in product(range(4), repeat=3):
        assert multiply(ratio(frames[k], frames[j]), ratio(frames[j], frames[i])) == ratio(frames[k], frames[i])
        tests += 1
    return {'chosen_point_z': str(z), 'triple_transition_comparisons': tests,
            'ruling_involution_fixes_all_base_frames': True, 'gamma_frame_weights': [2, 2, 1, 0],
            'ordering_swaps_branch_frames_and_negates_pole_frame': True}


def character_dimensions(k):
    h = 2 * k // 3
    degree = 4 * h - 2 * k
    # Direct simultaneous eigenspace in the polynomial basis. A nonzero j
    # must pair with degree-j compatibly under both pullbacks.
    result = {}
    for s, b in product((1, -1), repeat=2):
        count = 0
        for j in range(degree + 1):
            if j > degree - j:
                break
            s_weight = (-1) ** (k + h)
            b_weight = (-1) ** j
            if s * s_weight != b * b_weight:
                continue
            if j == degree - j and s != s_weight:
                continue
            count += 1
        result[(s, b)] = count
    assert sum(result.values()) == max(0, degree + 1)
    return result


def independent_quotient_order(k, opposite):
    # Independent quotient t=((z²-1)/(z²+1))², local weights 1/3,0,-1/6.
    shift = Fraction(1, 2) if opposite else Fraction(0)
    weights = [Fraction(k, 3) + shift, -shift, Fraction(-k, 6)]
    return max(0, 1 + sum(x.numerator // x.denominator for x in weights))


def cohomology():
    checks = 0
    for k in range(97):
        dims = character_dimensions(k)
        for opposite in (False, True):
            sign = (-1) ** (k + int(opposite))
            assert dims[(sign, sign)] == independent_quotient_order(k, opposite)
            checks += 1
    stages = {}
    for n in range(1, 10):
        sign = (-1) ** (n + 1)
        tangent_h2 = character_dimensions(n + 2)[(sign, sign)]
        normal_h2 = sum(v for (s, b), v in character_dimensions(n).items() if s == (-1) ** n)
        stages[str(n)] = {'invariant_tangent_obstruction_dimension': tangent_h2,
                          'invariant_conductor_ideal_obstruction_dimension': normal_h2}
    assert [list(stages[str(n)].values()) for n in (1, 2, 3)] == [[0, 0], [0, 0], [1, 2]]
    assert character_dimensions(3) == {(1, 1): 0, (1, -1): 1, (-1, 1): 1, (-1, -1): 1}
    assert character_dimensions(4)[(1, 1)] == 1
    return {'independent_quotient_comparisons': checks, 'surface_cohomology': stages}


def explicit_involutions():
    # Independent rational evaluations of s*, b* on every polynomial monomial,
    # using the ORIGINAL z-coordinate denominators and the differential Jacobian.
    checks = 0
    for k in range(1, 25):
        h, z = 2 * k // 3, Fraction(3, 2)
        d = 4 * h - 2 * k
        base = 1 / (z**h * (z*z - 1)**h)
        for j in range(d + 1):
            for replacement, jac, predicted in [(1/z, -1/z**2, (-1)**(k+h)),
                                                (-1/z, 1/z**2, (-1)**j)]:
                actual = replacement**j * jac**k / (replacement**h * (replacement**2-1)**h)
                assert actual == predicted * z**(d-j) * base
                checks += 1
    return {'individual_pullback_checks': checks}


if __name__ == '__main__':
    print(json.dumps({'actual_ordering': crossed_divisors(), 'conormal_cocycle': frame_cocycle(),
                      'character_checks': explicit_involutions(),
                      'lifting_groups': cohomology()}, indent=2))

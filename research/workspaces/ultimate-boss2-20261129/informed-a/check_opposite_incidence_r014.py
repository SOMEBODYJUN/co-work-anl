"""Exact sixfold intersection forms, wall generators and all oriented chart moves."""
from collections import defaultdict
from functools import cache
from itertools import permutations
from math import factorial, gcd

import sympy as sp


SLOTS = tuple(range(6))
TWISTS = {0, 1}
BASIS = tuple(tuple(int(i == j) for i in range(6)) for j in range(6))
TOP_MASK = 31


def angular_sum(base_degree):
    return (1, 1, 1, 1, 1, base_degree)


@cache
def pairing_degree(visible_twists, rows, divisors):
    # Smooth ambient dimension eight. Integrate by H_j^2 = B*H_j in
    # a twisted slot, H_j^2 = 0 in an ordinary slot, B^4 = 0.
    terms = {(0, 0): 1}
    for divisor in tuple(angular_sum(i) for i in rows) + divisors:
        result = defaultdict(int)
        for (mask, base), count in terms.items():
            if base < 3:
                result[mask, base + 1] += count * divisor[-1]
            for slot, weight in enumerate(divisor[:-1]):
                bit = 1 << slot
                if not mask & bit:
                    result[mask | bit, base] += count * weight
                elif slot < visible_twists and base < 3:
                    result[mask, base + 1] += count * weight
        terms = {exponent: value for exponent, value in result.items() if value}
    return terms.get((TOP_MASK, 3), 0)


def degree(visible_twists, rows, factors):
    return pairing_degree(visible_twists, rows, tuple(sorted(factors)))


def compute_weights():
    ample = angular_sum(25)
    target = sp.Matrix([degree(0, (0, 0), (axis,) + (ample,) * 5) for axis in BASIS])
    assert len(set(target[:-1])) == 1
    amplitude = gcd(int(target[0]), int(target[-1]))
    ordinary = target / amplitude
    opposite = ordinary.copy()
    opposite[-1] += sp.Rational(1, 100)
    for visible, rows in [(1, (1, 2)), (2, (1, 1))]:
        pairing = sp.Matrix([
            [degree(visible, rows, (a, b) + (ample,) * 4) for b in BASIS]
            for a in BASIS
        ])
        for weights in ([ordinary, opposite] if visible == 2 else [ordinary]):
            final = pairing.inv() * weights
            assert pairing * final == weights and min(final) > 0
            print("Visible twists", visible, "base weight", weights[-1],
                  "positive mixed last factor", tuple(final))
    print("Old angular/base degrees", ordinary[0], ordinary[-1],
          "and opposite base correction", opposite[-1] - ordinary[-1])
    return tuple(ordinary), tuple(opposite)


def kernel(omitted, changed, vector):
    angular, base = vector
    x = angular[changed]
    angular_out = {k: a + x for k, a in angular.items() if k != changed}
    angular_out[omitted] = -x
    base_out = base + (1 + len(TWISTS.intersection((omitted, changed)))) * x
    return angular_out, base_out


def coordinates(omitted, plus):
    visible = tuple(k for k in SLOTS if k != omitted)
    for k in visible:
        yield {j: int(j == k) for j in visible}, 0
    if plus:
        yield {j: int(j in TWISTS) for j in visible}, -1
    else:
        yield {j: 0 for j in visible}, 1


def old_basis(omitted):
    return tuple(coordinates(omitted, False))


def height(vector, weights):
    angular, base = vector
    return sum(angular.values()) * weights[0] + base * weights[-1]


def test_walls(old, plus):
    ordinary_edges = opposite_edges = base_edges = 0
    for i, j in permutations(SLOTS, 2):
        for weights in ([old, plus] if i not in TWISTS and j not in TWISTS else [old]):
            new = weights == plus
            increasing_basis = tuple(coordinates(j, new))
            for divisor in coordinates(i, new):
                transported = kernel(i, j, divisor)
                x = divisor[0][j]
                assert kernel(j, i, transported) == divisor
                if x == 0:
                    assert transported in increasing_basis
                factor = 2 * weights[0] + (1 + len(TWISTS.intersection((i, j)))) * weights[-1]
                assert height(transported, weights) - height(divisor, weights) == x * factor
            if new:
                opposite_edges += 1
            else:
                ordinary_edges += 1
    for i in set(SLOTS) - TWISTS:
        for v in old_basis(i):
            assert height(v, plus) - height(v, old) == (plus[-1] - old[-1]) * v[1]
        # Intersection numbers, in Picard coordinates, of each of the six
        # geometrically constructed curve types with the six opposite generators.
        generators = tuple(coordinates(i, True))
        curves = [lambda v: -v[1],
                  lambda v: v[0][0] + v[1], lambda v: v[0][1] + v[1]]
        for slot in sorted(set(SLOTS) - TWISTS - {i}):
            curves.append(lambda v, s=slot: v[0][s])
        intersection = sp.Matrix([[test(g) for g in generators] for test in curves])
        assert sorted(tuple(row) for row in intersection.tolist()) == sorted(BASIS)
        base_edges += 2
    print("Oriented angular edges", ordinary_edges, "opposite-to-opposite", opposite_edges,
          "and base-wall reversals", base_edges)
    assert (ordinary_edges, opposite_edges, base_edges) == (30, 12, 8)
    print("All four opposite nef bases have the six geometrically tested dual rays.")
    print("General four Segre hyperplanes on (P1)^4 meet in", factorial(4), "points.")
    print("Named models", 6 + 4, "faces per chamber", 2**6,
          "upper bound per unmarked target count", 10 * 2**6)


if __name__ == "__main__":
    test_walls(*compute_weights())

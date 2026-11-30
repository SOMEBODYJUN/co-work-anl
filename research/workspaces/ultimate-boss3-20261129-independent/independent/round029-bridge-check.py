"""Exact finite tests for the collision of pencil directions and its applications."""

from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from math import comb


def add(*terms):
    result = defaultdict(int)
    for term in terms:
        for key, value in term.items():
            result[key] += value
    return {key: value for key, value in result.items() if value}


def scale(term, scalar):
    return {key: scalar * value for key, value in term.items() if scalar * value}


def multiply(left, right):
    result = defaultdict(int)
    for (a, b), u in left.items():
        for (c, d), v in right.items():
            result[a + c, b + d] += u * v
    return {key: value for key, value in result.items() if value}


def power(term, degree):
    result = {(0, 0): 1}
    for _ in range(degree):
        result = multiply(result, term)
    return result


def rank(columns):
    pivots = {}
    for column in columns:
        vector = column
        while vector:
            pivot = min(vector)
            value = vector[pivot]
            if pivot in pivots:
                vector = add(vector, scale(pivots[pivot], -value))
            else:
                pivots[pivot] = scale(vector, Fraction(1, value))
                break
    return len(pivots)


def quotient_length(curve, x_cutoff, generators):
    degree = max(y for x, y in curve)
    assert curve[0, degree] == 1
    tail = {key: -v for key, v in curve.items() if key != (0, degree)}
    assert all(y < degree for x, y in tail)

    @lru_cache(maxsize=None)
    def normal_monomial(x, y):
        if x >= x_cutoff:
            return {}
        if y < degree:
            return {(x, y): 1}
        return add(*(scale(normal_monomial(x + a, y - degree + b), value)
                     for (a, b), value in tail.items()))

    def column(generator, i, j):
        return add(*(scale(normal_monomial(x + i, y + j), coefficient)
                     for (x, y), coefficient in generator.items()))

    columns = (column(generator, i, j) for generator in generators
               for i in range(x_cutoff) for j in range(degree))
    return x_cutoff * degree - rank(columns)


def check_collision():
    node = {(0, 2): 1, (2, 0): -1}
    cusp = {(0, 2): 1, (3, 0): -1}
    tangent = {(0, 1): 1, (2, 0): -1}
    curves = [node, cusp, multiply(node, tangent), power(node, 2),
              power(cusp, 2), power(tangent, 3)]
    total = strict = loses_with_one = ribbon_strict = equal = 0
    for index, curve in enumerate(curves):
        degree = max(y for x, y in curve)
        for a, f in ((2, {(0, 1): 1}), (2, {(0, 2): 1, (1, 1): 1}),
                     (3, {(0, 2): 1, (2, 1): -1})):
            g = {(a, 0): 1}
            e = a * degree
            for k in (4, 8):
                cutoff = a * k
                for s in (1, 2, 3):
                    initial = [multiply(power(g, k - j), power(f, j))
                               for j in range(s + 1)]
                    cut = [multiply(power(g, s - j), power(f, j))
                           for j in range(s + 1)]
                    special = quotient_length(curve, cutoff, initial)
                    trace = quotient_length(curve, a * s, cut)
                    assert special == (k - s) * e + trace
                    actual = []
                    for lam in (-2, 1, 3):
                        pencil = [power(add(g, scale(f, i * lam)), k)
                                  for i in range(s + 1)]
                        actual.append(quotient_length(curve, cutoff, pencil))
                    assert min(actual) <= special
                    total += 1
                    strict += min(actual) < special
                    equal += min(actual) == special
                    ribbon_strict += (index in (3, 4) and min(actual) < special)
                    loses_with_one += k * e > special
    assert min(strict, equal, ribbon_strict, loses_with_one) > 0
    print(f"Cartier traces over Q: {total} direct quotient comparisons, "
          f"{strict} strict and {equal} equal, including {ribbon_strict} strict "
          f"on double curves; one direction exceeds the confluence bound "
          f"in {loses_with_one} cases.")


def check_graphs():
    # The inverse of w=t+L*t^2 has coefficients a_j*L^(j-1).
    inv = [0, 1]
    for j in range(2, 13):
        inv.append(-sum(inv[i] * inv[j - i] for i in range(1, j)))
    assert inv[12] == -58786
    cases = sharp = silent_top = 0
    for r in (1, 2, 4):
        for d, s in ((2, 2), (7, 7), (33, 30), (55, 50), (11, 8)):
            f = {(10 * r, 0): 1}
            g = {(0, d): 1}
            for j in range(2, 12):
                assert 10 * r - (j - 1) * r >= 0
            full = {(-r, d - 11 * s): inv[12]}
            for mu in (-2, 0, 3):
                direction = add(g, scale(f, mu))
                ranks = []
                for k in (8, 9):
                    projected = {key: v for key, v in
                                 multiply(full, power(direction, k)).items()
                                 if max(key) < 0}
                    expected_y = (k + 1) * d - 11 * s
                    expected = {(-r, expected_y): inv[12]} if expected_y < 0 else {}
                    assert projected == expected
                    ranks.append(r * max(0, -expected_y))
                assert 9 * ranks[0] <= 2 * (10 * r * d - r * s)
                sharp += 9 * ranks[0] == 2 * (10 * r * d - r * s)
                silent_top += ranks[1] == 0 < ranks[0]
                cases += 1
    print(f"Source reversion at twelve: {cases} full local shears, {sharp} sharp "
          f"cubic bounds and {silent_top} zero ninth/nonzero eighth projections.")


def check_ribbon_tests():
    # On y^2-x^2=c, c^2 is monic of degree four. For the single x^-1
    # coefficient the residue uses C[y]/(y^4) and the y^3 functional.
    # Degree <2 representatives lift both coefficient layers.
    def functional(v_degree, h_degree, layer):
        return int(v_degree + h_degree + 2 * layer == 3)

    rows = []
    for v_degree in (0, 2):
        rows.append(tuple(functional(v_degree, h, j)
                          for j in (0, 1) for h in (0, 1)))
    assert rows == [(0, 0, 0, 1), (0, 1, 0, 0)]
    print("Ribbon residue: 1/x and c/x give independent tests on the two "
          "layers of the doubled node.")


def check_budgets():
    checks = 0
    for r in range(1, 401):
        a, b = r // 2, r - r // 2
        raw = comb(a + 1, 2) + comb(b + 1, 2)
        for gap in (2, 3):
            d = r + gap
            assert 4 * raw < d * d
            for t in range(1, (d + 1) // 2 + 1):
                floor = t * (d - t)
                if t > a + 1:
                    assert floor > raw
                else:
                    coefficient = r - 2 * t + 2
                    lhs = floor - (coefficient * t + t * (t - 1))
                    assert lhs == t * (d - r - 1) > 0
                checks += 1
    assert 7 * Fraction(3, 2) + 1 + Fraction(4, 9) == Fraction(215, 18) < 12
    assert 6 * 3 + 3 + Fraction(2, 3) == Fraction(65, 3) < 22
    assert 7 * Fraction(17, 6) + 3 + Fraction(3, 5) == Fraction(703, 30) < 24
    print(f"Serre and cut thresholds: {checks} exact parity/degree records "
          "through r=400; order-twelve strict bounds 215/18 and 65/3.")


if __name__ == "__main__":
    check_collision()
    check_graphs()
    check_ribbon_tests()
    check_budgets()

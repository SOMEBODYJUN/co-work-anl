"""Exact checks for the elliptic fiber-square product of independent dispatch 003."""

from fractions import Fraction
from itertools import combinations, product
from math import gcd
from functools import reduce


def determinant(matrix):
    if not matrix:
        return 1
    return sum(
        (-1) ** j * entry * determinant([row[:j] + row[j + 1:] for row in matrix[1:]])
        for j, entry in enumerate(matrix[0])
    )


def dot(first, second):
    return sum(a * b for a, b in zip(first, second))


def extreme_rays(inequalities):
    rays = set()
    for rows in combinations(inequalities, 3):
        kernel = tuple(
            (-1) ** j * determinant([row[:j] + row[j + 1:] for row in rows])
            for j in range(4)
        )
        divisor = reduce(gcd, (abs(c) for c in kernel))
        if not divisor:
            continue
        for sign in (1, -1):
            candidate = tuple(sign * c // divisor for c in kernel)
            if all(dot(row, candidate) >= 0 for row in inequalities):
                rays.add(candidate)
    return sorted(rays)


def fold(degree, slope):
    if degree == 0:
        assert slope == 0
        return 0, 0
    residue = slope % degree
    return degree, min(residue, degree - residue)


def canon(point):
    first, second = fold(*point[:2]), fold(*point[2:])
    # A tie on the degree can have two representatives in the closed cone.
    # Sorting the full pairs additionally picks one for this finite orbit test.
    return sum(sorted([first, second], reverse=True), ())


def action(point, sign1, step1, sign2, step2, swap):
    a, b, c, d = point
    left, right = (a, sign1 * b + step1 * a), (c, sign2 * d + step2 * c)
    return right + left if swap else left + right


def run():
    inequalities = [
        (1, 0, -1, 0),
        (0, 0, 1, 0),
        (0, 1, 0, 0),
        (1, -2, 0, 0),
        (0, 0, 0, 1),
        (0, 0, 1, -2),
    ]
    rays = extreme_rays(inequalities)
    assert rays == [(1, 0, 0, 0), (1, 0, 1, 0), (2, 0, 2, 1),
                    (2, 1, 0, 0), (2, 1, 2, 0), (2, 1, 2, 1)]
    print("primitive extreme rays:", rays)
    factors = [(0, 0)] + [
        (degree, Fraction(n, 3)) for degree in (1, 2, 3) for n in range(-5, 6)
    ]
    points = [left + right for left, right in product(factors, repeat=2)]
    parameters = list(product((-1, 1), (-1, 0, 1), (-1, 1), (-1, 0, 1), (False, True)))
    for point in points:
        rep = canon(point)
        assert all(dot(h, rep) >= 0 for h in inequalities)
        for data in parameters:
            assert canon(action(point, *data)) == rep
    print("exact orbit normalizations:", len(points), "points x", len(parameters), "actions")
    interior = (3, Fraction(2, 3), 2, Fraction(1, 3))
    assert all(dot(h, interior) > 0 for h in inequalities)
    interior_actions = list(product((-1, 1), range(-4, 5), (-1, 1), range(-4, 5), (False, True)))
    for data in interior_actions:
        inside = all(dot(h, action(interior, *data)) >= 0 for h in inequalities)
        assert inside == (data == (1, 0, 1, 0, False))
    cusp = (1, Fraction(1, 3), 0, 0)
    for step in (-10**12, -1, 0, 1, 10**12):
        assert action(cusp, 1, 0, 1, step, False) == cusp
    print("nonidentity intersections in interior sample: 0 of", len(interior_actions) - 1)
    print("period-zero boundary fixed for second steps:", [-10**12, -1, 0, 1, 10**12])
    # Descending coefficients in the chart t=1. Divide the degree-12
    # discriminant factor by its derivative using exact arithmetic.
    polynomial = [4] + [0] * 11 + [27]
    derivative = [coefficient * (12 - i) for i, coefficient in enumerate(polynomial[:-1])]
    multiplier = Fraction(polynomial[0], derivative[0])
    remainder = [a - multiplier * b for a, b in zip(polynomial, derivative + [0])]
    assert remainder == [0] * 12 + [27]
    assert polynomial[0] == 4
    print(f"discriminant: 12 simple finite roots; derivative remainder {remainder[-1]}; "
          f"infinity value {polynomial[0]}")


if __name__ == "__main__":
    run()

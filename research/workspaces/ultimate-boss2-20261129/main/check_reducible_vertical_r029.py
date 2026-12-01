"""Exact boundary and multiplicity checks for the vertical lemma of Main R029.

These finite checks supplement, and do not replace, the all-fibre proof.
"""

from itertools import combinations
from math import lcm
from random import Random

import sympy as sp


def cycle(n):
    if n == 2:
        return sp.Matrix([[2, -2], [-2, 2]]), sp.ones(2, 1)
    matrix = 2 * sp.eye(n)
    for i in range(n):
        matrix[i, (i + 1) % n] = -1
        matrix[(i + 1) % n, i] = -1
    return matrix, sp.ones(n, 1)


def additive_d4():
    matrix = 2 * sp.eye(5)
    for i in range(1, 5):
        matrix[0, i] = matrix[i, 0] = -1
    return matrix, sp.Matrix([2, 1, 1, 1, 1])


def setup(matrix, multiplicities):
    n = len(multiplicities)
    assert matrix * multiplicities == sp.zeros(n, 1)
    assert matrix.rank() == n - 1
    regions = []
    common_denominator = 1
    for size in range(n):
        for support in combinations(range(n), size):
            if not support:
                regions.append((support, sp.zeros(0, 0)))
                continue
            block = matrix.extract(support, support)
            assert block.is_positive_definite
            inverse = block.inv()
            assert all(x >= 0 for x in inverse)
            common_denominator = lcm(common_denominator, int(block.det()))
            regions.append((support, inverse))
    return regions, common_denominator


def solve(matrix, multiplicities, regions, degrees):
    n = len(degrees)
    assert (multiplicities.T * degrees)[0] >= 0
    answers = set()
    for support, inverse in regions:
        fixed = sp.zeros(n, 1)
        if support:
            block = -inverse * degrees.extract(support, [0])
            for i, value in zip(support, block):
                fixed[i] = value
        remaining = degrees + matrix * fixed
        if any(x < 0 for x in fixed) or any(x < 0 for x in remaining):
            continue
        assert all(fixed[i] * remaining[i] == 0 for i in range(n))
        assert min(fixed[i] / multiplicities[i] for i in range(n)) == 0
        answers.add(tuple(fixed))
    assert len(answers) == 1, (degrees, answers)
    return sp.Matrix(answers.pop())


def main():
    rng = Random(29012026)
    count = 0
    for label, data in [(f"I{n}", cycle(n)) for n in (2, 3, 4, 5)] + [("I0star", additive_d4())]:
        matrix, multiplicities = data
        n = len(multiplicities)
        regions, denominator = setup(matrix, multiplicities)
        zero_degree = 0
        for index in range(80):
            # An actual horizontal remainder has nonnegative component degrees;
            # V is a proposed effective vertical representative.
            vertical = sp.Matrix([rng.randrange(9) for _ in range(n)])
            horizontal = sp.zeros(n, 1) if index % 4 == 0 else sp.Matrix([rng.randrange(4) for _ in range(n)])
            degrees = horizontal - matrix * vertical
            fixed = solve(matrix, multiplicities, regions, degrees)
            assert all(0 <= fixed[i] <= vertical[i] for i in range(n))
            assert all((denominator * x).q == 1 for x in fixed)
            remaining = degrees + matrix * fixed
            assert (multiplicities.T * remaining)[0] == (multiplicities.T * horizontal)[0]
            if horizontal == sp.zeros(n, 1):
                zero_degree += 1
                assert remaining == sp.zeros(n, 1)
                shift = min(vertical[i] / multiplicities[i] for i in range(n))
                assert fixed == vertical - shift * multiplicities
            # Check minimality against additional feasible vertical solutions.
            for shift in (1, 3):
                feasible = vertical + shift * multiplicities
                assert degrees + matrix * feasible == horizontal
                assert all(fixed[i] <= feasible[i] for i in range(n))
            count += 1
        print(f"{label}: {len(regions)} proper active sets, denominator divisor {denominator}, 80 exact cases including {zero_degree} degree-zero cases.")

    matrix, multiplicities = cycle(2)
    regions, _ = setup(matrix, multiplicities)
    assert solve(matrix, multiplicities, regions, sp.Matrix([-3, 5])) == sp.Matrix([sp.Rational(3, 2), 0])
    print(f"{count} vertical instances verified with exact rationals; I2 half-integral fixed part retained.")


if __name__ == "__main__":
    main()

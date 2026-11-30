"""Recheck the quartic stress by a field multiplication determinant and polarization."""

from fractions import Fraction as Q
from itertools import combinations
from math import factorial


def determinant(matrix):
    if len(matrix) == 1:
        return matrix[0][0]
    return sum(
        (-1) ** column * entry * determinant(
            [row[:column] + row[column + 1:] for row in matrix[1:]]
        )
        for column, entry in enumerate(matrix[0])
    )


def norm(v):
    a, b, c, d = v
    # Columns of multiplication by v on 1, sqrt(2), sqrt(3), sqrt(6).
    return determinant([
        [a, 2*b, 3*c, 6*d],
        [b, a, 3*d, 3*c],
        [c, 2*d, a, 2*b],
        [d, c, b, a],
    ])


def mixed(*inputs):
    total = Q(0)
    for n in range(5):
        for chosen in combinations(inputs, n):
            v = [sum((u[j] for u in chosen), Q(0)) for j in range(4)]
            total += (-1) ** (4 - n) * norm(v)
    return total / factorial(4)


basis = [tuple(Q(i == j) for j in range(4)) for i in range(4)]
h = basis[0]
e = (Q(1, 4), Q(1, 10), Q(1, 12), Q(-1, 16))
degrees = [mixed(e, h, h, h), mixed(e, e, h, h), norm(e)]
assert degrees == [Q(1, 4), Q(1183, 28800), Q(-1082111, 92160000)]
matrix = [[mixed(e, h, u, v) for v in basis] for u in basis]
minors = [determinant([row[:k] for row in matrix[:k]]) for k in range(1, 5)]
assert minors == [Q(1, 4), Q(-83, 1800), Q(1277, 172800), Q(-465311, 207360000)]
pivots = [a / b for a, b in zip(minors, [Q(1), *minors[:-1]])]
assert [p > 0 for p in pivots] == [True, False, False, False]
ranges = [(Q(7, 5), Q(3, 2)), (Q(17, 10), Q(9, 5)), (Q(12, 5), Q(5, 2))]
for radicand, (lo, hi) in zip([2, 3, 6], ranges):
    assert lo * lo < radicand < hi * hi
for a, b in [(1, 1), (1, -1), (-1, 1), (-1, -1)]:
    intervals = [
        sorted([sign * coef * lo, sign * coef * hi])
        for sign, coef, (lo, hi) in zip([a, b, a*b], e[1:], ranges)
    ]
    lo = e[0] + sum(t[0] for t in intervals)
    hi = e[0] + sum(t[1] for t in intervals)
    assert hi < 0 if (a, b) == (-1, -1) else lo > Q(3, 8)
    print(f"embedding ({a:+},{b:+}) lies strictly in ({lo},{hi})")
print("mixed degrees and norm:", ", ".join(map(str, degrees)))
for row in matrix:
    print("prime Hodge row:", ", ".join(map(str, row)))
print("leading minors:", ", ".join(map(str, minors)))
print("LDL pivots:", ", ".join(map(str, pivots)))
print("Bounded field algebra only; no effective cycle is constructed.")

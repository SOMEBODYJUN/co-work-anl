"""Exact vertex enumeration on all deep E8 slices of the three-row comparison."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd


def roots():
    values = []
    for i, j in combinations(range(8), 2):
        for a, b in product((-2, 2), repeat=2):
            r = [0] * 8
            r[i], r[j] = a, b
            values.append(tuple(r))
    values.extend(signs for signs in product((-1, 1), repeat=8) if sum(signs) % 4 == 0)
    return values  # Euclidean roots with coordinates doubled


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def echelon(rows, variables, augmented=False):
    """Fraction-free exact row reduction. Row gcd divisions preserve solutions."""
    rows = [list(row) for row in rows]
    pivots = []
    for j in range(variables):
        i = len(pivots)
        k = next((k for k in range(i, len(rows)) if rows[k][j]), None)
        if k is None:
            continue
        rows[i], rows[k] = rows[k], rows[i]
        pivot = rows[i][j]
        for l in range(i + 1, len(rows)):
            if not rows[l][j]:
                continue
            mul = rows[l][j]
            r = [pivot * s - mul * t for s, t in zip(rows[l], rows[i])]
            divisor = gcd(*r)
            rows[l] = [v // divisor for v in r] if divisor else r
        pivots.append(j)
    if not augmented:
        return len(pivots)
    if len(pivots) != variables:
        return None
    x = [F(0)] * variables
    for i in reversed(range(variables)):
        x[i] = F(rows[i][-1] - dot(rows[i][i + 1:variables], x[i + 1:]), rows[i][i])
    return tuple(x)


def chamber(norm):
    doubled_roots = roots()
    if norm == 1:
        doubled_d = (2, 0, 0, 0, 0, 0, 0, 0)
        blocks = ((1, False), (7, True))
    else:
        assert norm == 2
        doubled_d = (1,) * 8
        blocks = ((8, False),)
        # An odd coordinate sign identifies the odd half-integral coset type
        # with d=(1/2,...,1/2); it changes the parity of the half roots.
        doubled_roots = [(-r[0], *r[1:]) for r in doubled_roots]

    def bound(r):
        num = dot(r, doubled_d)
        assert num % 2 == 0
        return 2 + min(0, num // 2)

    inequalities = set()
    for r in doubled_roots:
        normal, start = [], 0
        for count, signed in blocks:
            v = r[start:start + count]
            start += count
            if signed:
                part = sorted(map(abs, v), reverse=True)
                if sum(z < 0 for z in v) % 2:
                    part[-1] *= -1
            else:
                part = sorted(v, reverse=True)
            normal.extend(part)
        inequalities.add((*normal, bound(r)))
    start = 0
    for count, signed in blocks:
        for i in range(start, start + count - 1):
            n = [0] * 8
            n[i], n[i + 1] = -1, 1
            inequalities.add((*n, 0))
        if signed:
            n = [0] * 8
            n[start + count - 2:start + count] = [-1, -1]
            inequalities.add((*n, 0))
        start += count
    inequalities = sorted(inequalities)

    vertices = set()
    for active in combinations(inequalities, 8):
        v = echelon(active, 8, augmented=True)
        if v is not None and all(dot(row[:8], v) <= row[8] for row in inequalities):
            vertices.add(v)
    types = Counter()
    full = 0
    for v in vertices:
        incident = [r for r in doubled_roots if dot(r, v) == bound(r)]
        if echelon(incident, 8) != 8:
            continue
        full += 1
        shifted = tuple(z - F(d, 2) for z, d in zip(v, doubled_d))
        types[tuple(sorted((dot(v, v), dot(shifted, shifted))))] += 1
    return len(inequalities), len(vertices), full, types


case_a = (F(2, 9), F(8, 9))
case_b = (F(5, 9), F(8, 9))
case_c = (F(1, 2), F(1))
case_d = (F(1), F(1))
case_e = (F(0), F(1))
for norm in (1, 2):
    walls, wedge, full, histogram = chamber(norm)
    expected = {case_a: 2, case_b: 2, case_c: 2, case_d: 1}
    if norm == 1:
        expected[case_e] = 2
    assert histogram == expected
    print(f"|d|^2={norm}: {walls} wedge inequalities, {wedge} wedge vertices, {full} actual vertex representatives.")
    print("  " + ", ".join(f"({a},{b}) x {count}" for (a, b), count in sorted(histogram.items())))

for case, expected in [(case_a, F(1, 12)), (case_b, 0), (case_e, 0),
                       (case_c, F(-1, 16)), (case_d, F(-1, 4))]:
    i, j = (1 - q / 2 for q in case)
    h = F(1, 2) + i - j
    assert 2 * i - 1 - h**2 == expected
print("The three Hodge-certified types give 1/12, 0, 0. The two slab types give -1/16 and -1/4.")

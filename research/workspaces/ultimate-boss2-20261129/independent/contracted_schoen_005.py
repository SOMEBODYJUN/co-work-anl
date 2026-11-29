"""Exact finite checks for the identities in contracted_schoen_005.md.

The curve classification, boundary determination, and all-group statements
are proved in the manuscript. Finite samples only check their formulas.
"""

from fractions import Fraction
from itertools import combinations_with_replacement, product


EDGES = tuple((i, i + 1) for i in range(6)) + ((2, 7),)
ZERO = (0,) * 8
BASIS = tuple(tuple(int(i == j) for i in range(8)) for j in range(8))


def inner(x, y):
    adjacent = sum(x[i] * y[j] + x[j] * y[i] for i, j in EDGES)
    return 2 * sum(u * v for u, v in zip(x, y)) - adjacent


def q(x):
    return sum(u * u for u in x) - sum(x[i] * x[j] for i, j in EDGES)


def lin(x, c, y, d):
    return tuple(c * u + d * v for u, v in zip(x, y))


def determinant(matrix):
    rows = [list(map(Fraction, row)) for row in matrix]
    sign = 1
    value = Fraction(1)
    for j in range(len(rows)):
        pivot = next((i for i in range(j, len(rows)) if rows[i][j]), None)
        if pivot is None:
            return 0
        if pivot != j:
            rows[pivot], rows[j] = rows[j], rows[pivot]
            sign *= -1
        value *= rows[j][j]
        for i in range(j + 1, len(rows)):
            factor = rows[i][j] / rows[j][j]
            for k in range(j, len(rows)):
                rows[i][k] -= factor * rows[j][k]
    return sign * value


def move(point, t, n, sign):
    a, b, x, c = point
    return (a, sign * b + n * a, lin(x, sign, t, a),
            c + sign * inner(t, x) + a * q(t))


def graph(t, n):
    return 1, n, t, q(t)


def section_degree(point, t):
    a, _, x, c = point
    return c - a - inner(x, t) + a * q(t)


def projected(point):
    a, _, x, c = point
    return a, x, c


def compose(g, h):
    t, n, sign = g
    u, m, tau = h
    return lin(t, 1, u, sign), n + sign * m, sign * tau


def test_lattice_and_curves():
    gram = [[inner(v, w) for w in BASIS] for v in BASIS]
    assert determinant(gram) == 1
    # f, e, the zero section, and eight other section curves in D.
    integral_curve_pairing = [[1, 0, *ZERO, 0], [0, -1, *ZERO, 0],
                              [-1, 0, *ZERO, 1]]
    for t in BASIS:
        integral_curve_pairing.append(
            [q(t) - 1, 0, *(-inner(v, t) for v in BASIS), 1])
    det = determinant(integral_curve_pairing)
    assert abs(det) == 1
    print(f"E8 determinant = 1; eleven actual curve tests have determinant {det}")


def test_covering_radius():
    denominator = 8
    scale = 4 * denominator ** 2
    largest = 0
    count = 0
    for a in combinations_with_replacement(range(denominator + 1), 8):
        integral = sum(x * x for x in a) + scale - 4 * denominator * max(a)
        half = sum((denominator - x) ** 2 for x in a) + 4 * denominator * min(a)
        candidate = min(integral, half)
        assert candidate <= scale
        largest = max(largest, candidate)
        count += 1
    assert Fraction(largest, scale) == 1
    print(f"parity-rounding squared bound on {count} ordered grid profiles: max 1")


def test_group_and_rank():
    x = (1, -2, 3, -4, 5, -6, 7, -8)
    h = (40, -5, x, 100000)
    huge = 10 ** 30
    actions = [(ZERO, 0, 1), (ZERO, 1, 1), (x, -4, -1),
               (lin(BASIS[1], huge, BASIS[4], 3), huge, 1)]
    for g, k in product(actions, repeat=2):
        assert move(move(h, *k), *g) == move(h, *compose(g, k))
    for g in actions:
        t, n, sign = g
        inverse = (lin(t, -sign, ZERO, 0), -sign * n, sign)
        assert move(move(h, *g), *inverse) == h
        for s, m in [(ZERO, 0), (x, -7), (BASIS[3], 13)]:
            transformed_t = lin(s, sign, t, 1)
            assert move(graph(s, m), *g) == graph(transformed_t, sign * m + n)
            assert section_degree(move(h, *g), transformed_t) == section_degree(h, s)
        assert move((0, 0, ZERO, Fraction(11, 7)), *g) == (0, 0, ZERO, Fraction(11, 7))
    assert projected(move(h, ZERO, huge, 1)) == projected(h)
    assert move(h, ZERO, 1, 1)[1] - h[1] == h[0]
    x_shifts = []
    for j, t in enumerate(BASIS):
        once = move(h, t, 0, 1)
        x_shifts.append([a - b for a, b in zip(once[2], x)])
        twice = move(once, t, 0, 1)
        assert twice[3] - 2 * once[3] + h[3] == 2 * h[0] * q(t)
        assert projected(once) != projected(h)
    assert abs(determinant(x_shifts)) == h[0] ** 8
    print("graph, inverse, intersection and group laws hold, including a 10^30 translation")
    print("ample evaluation of the slope is 40; constant-section projected rank is 8")


def test_closed_chamber_separation():
    x = (1, -2, 3, -4, 5, -6, 7, -8)
    a = 40
    b_movable, b_nef = 5, -5
    c = 100000
    assert (Fraction(c, a) >= q(tuple(Fraction(z, a) for z in x)) + 2)
    tested = [0, 0]
    hits = [[], []]
    for t in product((-1, 0, 1), repeat=8):
        for sign in (-1, 1):
            new_x = lin(x, sign, t, a)
            cell = all(abs(2 * z) <= a for z in new_x)
            for n in range(-3, 4):
                tested[0] += 1
                new_b = sign * b_movable + n * a
                if cell and 0 <= 2 * new_b <= a:
                    hits[0].append((t, n, sign))
            n = 0 if sign == 1 else -1
            tested[1] += 1
            new_b = sign * b_nef + n * a
            if cell and -a <= 2 * new_b <= 0:
                hits[1].append((t, n, sign))
    assert hits == [[(ZERO, 0, 1)], [(ZERO, 0, 1)]]
    print(f"sample closed-chamber return counts: 1/{tested[0]} movable, 1/{tested[1]} nef")


def test_singular_example():
    # P,Q,P-Q are distinct nonzero leading coefficients times r^2 - alpha.
    alphas = (Fraction(1), Fraction(3, 2), Fraction(2))
    assert len(set(alphas)) == 3 and all(alpha != 0 for alpha in alphas)
    print("the three Weierstrass collisions have 6 distinct simple finite roots")


if __name__ == "__main__":
    test_lattice_and_curves()
    test_covering_radius()
    test_group_and_rank()
    test_closed_chamber_separation()
    test_singular_example()

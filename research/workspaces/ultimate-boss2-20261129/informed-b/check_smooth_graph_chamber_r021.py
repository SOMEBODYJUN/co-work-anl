"""Exact checks of the chamber arithmetic, chart identities and marked pattern count."""

from dataclasses import dataclass
from itertools import combinations, product
from math import factorial
from random import Random

from sympy import Matrix, expand, symbols


N = 8
A = tuple(range(N))
H = 0
OTHERS = A[1:]


@dataclass(frozen=True)
class Divisor:
    c: int
    a: tuple
    b: tuple


def divisor(c=0, a=(0, 0, 0), exceptions=()):
    rows = [[0] * N for _ in range(3)]
    for slot, label, coefficient in exceptions:
        rows[slot][label] -= coefficient
    return Divisor(c, tuple(a), tuple(tuple(row) for row in rows))


def linear_sum(terms):
    c = 0
    a = [0, 0, 0]
    b = [[0] * N for _ in range(3)]
    for coefficient, entry in terms:
        c += coefficient * entry.c
        for i in range(3):
            a[i] += coefficient * entry.a[i]
            for j in A:
                b[i][j] += coefficient * entry.b[i][j]
    return Divisor(c, tuple(a), tuple(tuple(row) for row in b))


def shift(d, shifts):
    """Move multiples of the three copies of B to the common B."""
    return Divisor(
        d.c + sum(shifts),
        tuple(a - 2 * z for a, z in zip(d.a, shifts)),
        tuple(tuple(v - z for v in row) for row, z in zip(d.b, shifts)),
    )


def canonical(d):
    return shift(d, [row[0] for row in d.b])


P = divisor(a=(1, 0, 0), exceptions=[(0, H, -1)])
H2 = divisor(a=(0, 1, 0))
H3 = divisor(a=(0, 0, 1))
R = divisor(c=-1, a=(0, 2, 2))


def subset_generator(slot, labels):
    hyperplanes = [(0, 2, 2), (0, 0, 2), (0, 2, 0)]
    return divisor(a=hyperplanes[slot], exceptions=[(slot, label, 1) for label in labels])


def facets(d):
    c = d.c
    a1, a2, a3 = d.a
    b1, b2, b3 = d.b
    degrees = {("t",): 2 * b1[H] - a1}
    degrees.update({("u", j, k): b1[H] - a1 - c - b2[j] - b3[k] for j, k in product(A, repeat=2)})
    degrees.update({("d", l): a1 - b1[H] - b1[l] for l in OTHERS})
    degrees.update({("e2", l, k): a2 + 2 * (c + b1[l] + b3[k]) for l, k in product(OTHERS, A)})
    degrees.update({("e3", l, j): a3 + 2 * (c + b1[l] + b2[j]) for l, j in product(OTHERS, A)})
    return degrees


def old_nef(d):
    a1, a2, a3 = d.a
    b1, b2, b3 = d.b
    return (
        all(a1 + 2 * (d.c + b2[j] + b3[k]) <= 0 for j, k in product(A, repeat=2))
        and all(a1 - 2 * b1[l] >= 0 for l in A)
        and all(a2 + 2 * (d.c + b1[l] + b3[k]) >= 0 for l, k in product(A, repeat=2))
        and all(a3 + 2 * (d.c + b1[l] + b2[j]) >= 0 for l, j in product(A, repeat=2))
    )


def normalized(t, w, depths, x, y, s2, s3):
    assert depths[H] == min(x) == min(y) == 0
    wall = Divisor(
        -w,
        (0, 2 * (w + max(depths) + max(y)) + s2, 2 * (w + max(depths) + max(x)) + s3),
        tuple(tuple(-v for v in row) for row in (depths, x, y)),
    )
    return linear_sum([(1, wall), (t, P)])


def decompose(d):
    t = facets(d)[("t",)]
    wall = linear_sum([(1, d), (-t, P)])
    wall = shift(wall, (wall.b[0][H], max(wall.b[1]), max(wall.b[2])))
    assert wall.a[0] == wall.b[0][H] == 0
    depths, x, y = [[-b for b in row] for row in wall.b]
    w = -wall.c
    s2 = wall.a[1] - 2 * (w + max(depths) + max(y))
    s3 = wall.a[2] - 2 * (w + max(depths) + max(x))
    terms = [(t, P), (w, R), (s2, H2), (s3, H3)]
    for slot, heights in enumerate((depths, x, y)):
        last = 0
        for height in sorted(set(heights) - {0}):
            labels = [i for i in A if heights[i] >= height]
            terms.append((height - last, subset_generator(slot, labels)))
            last = height
    assert all(k >= 0 for k, _ in terms)
    assert canonical(d) == canonical(linear_sum(terms))


def check_chamber():
    generators = [P, H2, H3, R]
    for slot in range(3):
        labels = OTHERS if slot == 0 else A
        for size in range(1, 8):
            generators.extend(subset_generator(slot, subset) for subset in combinations(labels, size))
    assert len(generators) == len(set(map(canonical, generators))) == 639
    for g in generators:
        assert min(facets(g).values()) >= 0
        decompose(g)

    keys = list(facets(P))
    assert len(keys) == 184
    for key in keys:
        t, w, s2, s3 = 1, 2, 2, 2
        depths = [0] + [1] * 7
        x, y = [0] * 8, [0] * 8
        if key[0] == "t":
            t = 0
        elif key[0] == "u":
            _, j, k = key
            w = 0
            x = [int(i != j) for i in A]
            y = [int(i != k) for i in A]
        elif key[0] == "d":
            depths[key[1]] = 0
        elif key[0] == "e2":
            _, l, k = key
            depths[l], y[k], s2 = 3, 1, 0
        else:
            _, l, j = key
            depths[l], x[j], s3 = 3, 1, 0
        point = normalized(t, w, depths, x, y, s2, s3)
        tests = facets(point)
        assert [name for name, val in tests.items() if val <= 0] == [key] and tests[key] == 0
        decompose(point)
    rng = Random(21064)
    probes = generators[:]
    for _ in range(256):
        sums = linear_sum((rng.randrange(4), rng.choice(generators)) for _ in range(9))
        probes.append(shift(sums, [rng.randrange(-10, 11) for _ in range(3)]))
        probes.append(Divisor(rng.randrange(-5, 6), tuple(rng.randrange(-9, 10) for _ in range(3)),
                              tuple(tuple(rng.randrange(-5, 6) for _ in A) for _ in range(3))))
    for point in probes:
        f = facets(point)
        t = f[("t",)]
        residual = linear_sum([(1, point), (-t, P)])
        assert residual.a[0] == 2 * residual.b[0][H]
        assert (min(f.values()) >= 0) == (t >= 0 and old_nef(residual))
        assert facets(canonical(point)) == f
        if min(f.values()) >= 0:
            decompose(point)

    basis = [divisor(c=1)]
    basis.extend(divisor(a=tuple(int(i == j) for i in range(3))) for j in range(3))
    basis.extend(divisor(exceptions=[(i, j, 1)]) for i in range(3) for j in OTHERS)
    degrees_by_basis = [facets(d) for d in basis]
    matrix = Matrix([[column[key] for column in degrees_by_basis] for key in keys])
    urows = [i for i, key in enumerate(keys) if key[0] == "u"]
    assert matrix.rank() == 25 and matrix[urows, :].rank() == 15
    print(f"639 distinct explicit generators; 184 single-facet witnesses; marked rank 25 and simultaneous rank 15.")
    print(f"{len(probes)} ambient tests of the wall projection and signed presentation invariance, with exact nonnegative recomposition.")


def check_charts():
    alpha, beta, ratio, eta, a, x, y, c = symbols("alpha beta ratio eta a x y c", nonzero=True)
    c0, c1, c2, c3, c4, c5, c6, c7, c8 = symbols("c0:9")
    g = (c + c0 * x + c1 * y + c2 * x * y,
         c3 * x + c4 * y + c5 * x * x, c6 * x + c7 * y + c8 * y * y)
    direction = (1, x, y)
    U = Matrix([g[i] - g[0] * direction[i] for i in (1, 2)])
    first_row = Matrix([alpha * direction[i] + beta * g[i] for i in range(3)])
    K = Matrix([first_row[i] - first_row[0] * direction[i] for i in (1, 2)])
    assert (K - beta * U).applyfunc(expand) == Matrix.zeros(2, 1)
    assert expand(Matrix.hstack(U, K).det()) == 0
    x0 = a * eta - g[0]
    ordinary = Matrix([x0 * direction[i] + g[i] for i in (1, 2)])
    assert (ordinary - (a * eta * Matrix([x, y]) + U)).applyfunc(expand) == Matrix.zeros(2, 1)
    assert expand((alpha / beta + g[0]) - first_row[0] / beta) == 0
    z = symbols("z")
    original_jacobian = Matrix([z * v + q for v, q in zip(direction, g)]).jacobian([z, x, y])
    at_point = {z: -c, x: 0, y: 0}
    assert expand(original_jacobian.subs(at_point).det() - U.jacobian([x, y]).subs(at_point).det()) == 0
    rows = Matrix([[alpha, beta], [ratio * alpha, ratio * beta]])
    assert expand(rows.det()) == 0
    assert expand((1 / ratio) * (ratio * eta) - eta) == 0
    print("Both node determinants, inverse projective chart relation, octad Jacobian and ordinary surface blowup transition verified symbolically.")


def split_count(rows, cols):
    def stirling(n, k):
        values = [1] + [0] * k
        for _ in range(n):
            values = [0] + [values[i - 1] + i * values[i] for i in range(1, k + 1)]
        return values[k]
    return sum(factorial(k)**2 * stirling(rows + 1, k + 1) * stirling(cols + 1, k + 1)
               for k in range(min(rows, cols) + 1))


def check_sign_count():
    counts = []
    for rows, cols in ((2, 2), (2, 3), (3, 3), (3, 4)):
        realized = 0
        for masks in product(range(1 << cols), repeat=rows):
            ordered = sorted(masks, key=int.bit_count)
            realized += int(all(left & right == left for left, right in zip(ordered, ordered[1:])))
        assert realized == split_count(rows, cols)
        counts.append(realized)
    count = split_count(8, 8)
    assert count == 276054834902
    print(f"Exhaustive nested-pattern checks for 2x2, 2x3, 3x3, 3x4: {counts}; ordered-partition count at 8x8: {count:,}.")


if __name__ == "__main__":
    check_chamber()
    check_charts()
    check_sign_count()

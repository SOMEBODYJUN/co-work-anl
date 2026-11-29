"""Exact finite checks for the four-factor elliptic product, with no geometry assumed."""

from fractions import Fraction
from itertools import permutations, product
from math import gcd


IDENTITY = ((1, 0), (0, 1))
SWAP = ((0, 1), (1, 0))
ZERO = ((0, 0), (0, 0))


def matrices(radius):
    for entries in product(range(-radius, radius + 1), repeat=4):
        yield (entries[:2], entries[2:])


def determinant(matrix):
    size = len(matrix)
    total = 0
    for perm in permutations(range(size)):
        inversions = sum(perm[i] > perm[j] for i in range(size) for j in range(i + 1, size))
        term = (-1) ** inversions
        for i, j in enumerate(perm):
            term *= matrix[i][j]
        total += term
    return total


def transpose(matrix):
    return tuple(zip(*matrix))


def multiply(left, right):
    columns = transpose(right)
    return tuple(tuple(sum(i * j for i, j in zip(row, col)) for col in columns) for row in left)


def representative(w, mixed, form):
    return (
        (0, w, *mixed[0]),
        (w, 0, *mixed[1]),
        (mixed[0][0], mixed[1][0], *form[0]),
        (mixed[0][1], mixed[1][1], *form[1]),
    )


def transform(full, base, translation, linear):
    operator = (
        (*base[0], 0, 0),
        (*base[1], 0, 0),
        (*translation[0], *linear[0]),
        (*translation[1], *linear[1]),
    )
    image = multiply(transpose(operator), multiply(full, operator))
    # A's two diagonal entries are precisely the ignored coordinates.
    return representative(image[0][1], (image[0][2:], image[1][2:]), (image[2][2:], image[3][2:]))


def row_in_cell(row, a, b, c):
    x, y = row
    return abs(2 * x) <= a and abs(2 * y) <= c and abs(2 * (y - x)) <= a + c - 2 * b


def in_domain(full, unordered):
    a, b, c = full[2][2], full[2][3], full[3][3]
    if not 0 <= 2 * b <= a <= c:
        return False
    rows = (full[0][2:], full[1][2:])
    if not all(row_in_cell(row, a, b, c) for row in rows):
        return False
    p, q = rows[0][0], rows[1][0]
    choices = (p + 2 * q, -p - 2 * q)
    if unordered:
        choices += (q + 2 * p, -q - 2 * p)
    return p + 2 * q == min(choices)


def check_local_charts():
    total = 0
    for size in (2, 3, 4):
        for order in permutations(range(size)):
            vertex = [0] * size
            simplex = [(1, *vertex)]
            for index in order:
                vertex[index] = 1
                simplex.append((1, *vertex))
            assert abs(determinant(simplex)) == 1
            total += 1
    print(f"Unimodular cube simplices in dimensions 2, 3 and 4: {total}")


def check_cell_inequalities():
    tests = 0
    directions = tuple(product(range(-4, 5), repeat=2))
    for a in (0, 2, 4, 6):
        for b in range(a // 2 + 1):
            for c in (a, a + 3):
                for x, y in product(range(-5, 6), repeat=2):
                    long_test = all(
                        abs(2 * (x * i + y * j)) <= a * i * i + 2 * b * i * j + c * j * j
                        for i, j in directions
                    )
                    assert row_in_cell((x, y), a, b, c) == long_test
                    tests += 1
    print(f"Three row inequalities versus all {len(directions)} short lattice vectors: {tests} rows")


def check_domain_separation(linears):
    interior = representative(7, ((1, -2), (-4, 3)), ((12, 2), (2, 18)))
    total = 0
    for base in (IDENTITY, SWAP):
        for linear in linears:
            for translation in matrices(1):
                transformed = transform(interior, base, translation, linear)
                identity = base == IDENTITY and linear == IDENTITY and translation == ZERO
                assert in_domain(transformed, unordered=True) == identity
                if base == IDENTITY:
                    assert in_domain(transformed, unordered=False) == identity
                total += 1
    print(f"Original-base transforms of a strict interior point: {total}, domain hits: 1")


def check_boundary(linears):
    rank_one_tests = 0
    for p, q in product(range(-2, 3), repeat=2):
        if gcd(p, q) != 1:
            continue
        slope = (p, q)
        form = tuple(tuple(i * j for j in slope) for i in slope)
        mixed = tuple(tuple(t * j for j in slope) for t in (Fraction(7, 3), Fraction(-2, 5)))
        point = representative(Fraction(-9, 4), mixed, form)
        reduced = None
        for linear in linears:
            candidate = transform(point, IDENTITY, ZERO, linear)
            if candidate[2][2] == candidate[2][3] == 0:
                reduced = candidate
                break
        assert reduced is not None
        assert reduced[0][2] == reduced[1][2] == 0 and reduced[3][3] == 1
        offsets = tuple(-((row[3] + Fraction(1, 2)) // 1) for row in reduced[:2])
        translation = ((0, 0), offsets)
        folded = transform(reduced, IDENTITY, translation, IDENTITY)
        assert in_domain(folded, unordered=True)  # the cusp's first column is zero
        rank_one_tests += 1
    face = representative(Fraction(9, 7), ((Fraction(1, 3),) * 2, (Fraction(-5, 8),) * 2), ((1, 1), (1, 1)))
    huge = 10**30
    stabilizers = 0
    for i, j in product((-huge, -1, 0, 1, huge), repeat=2):
        assert transform(face, IDENTITY, ((i, j), (-i, -j)), IDENTITY) == face
        stabilizers += 1
    print(f"Primitive rational rank-one slopes reduced with complete mixed rows: {rank_one_tests}")
    print(f"Full eight-coordinate (1,1)-face stabilizers tested: {stabilizers}, maximum entry 10^30")


if __name__ == "__main__":
    linears = tuple(matrix for matrix in matrices(2) if abs(determinant(matrix)) == 1)
    check_local_charts()
    check_cell_inequalities()
    check_domain_separation(linears)
    check_boundary(linears)

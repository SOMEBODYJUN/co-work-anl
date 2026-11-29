"""Exact arithmetic for the elliptic banana fibration, actual round 015.

The finite enumerations check the named geometric lattice and the base nef cone.
The proof of the global-field identification and the all-real chart is in round015.md.
"""

from fractions import Fraction
from functools import reduce
from hashlib import sha256
from itertools import combinations
from json import dumps
from math import comb, gcd, isqrt
from pathlib import Path


def unit(size, position):
    return tuple(int(i == position) for i in range(size))


def add(*vectors):
    return tuple(sum(terms) for terms in zip(*vectors))


def scale(coefficient, vector):
    return tuple(coefficient * entry for entry in vector)


def dot(left, right):
    return sum(a * b for a, b in zip(left, right))


def determinant(rows):
    """Bareiss elimination with an integral exact-division assertion."""
    size = len(rows)
    if size == 0:
        return 1
    matrix = [list(row) for row in rows]
    sign, previous = 1, 1
    for column in range(size - 1):
        pivot_row = next((r for r in range(column, size) if matrix[r][column]), None)
        if pivot_row is None:
            return 0
        if pivot_row != column:
            matrix[pivot_row], matrix[column] = matrix[column], matrix[pivot_row]
            sign = -sign
        pivot = matrix[column][column]
        for r in range(column + 1, size):
            for c in range(column + 1, size):
                numerator = pivot * matrix[r][c] - matrix[r][column] * matrix[column][c]
                quotient, remainder = divmod(numerator, previous)
                assert remainder == 0
                matrix[r][c] = quotient
            matrix[r][column] = 0
        previous = pivot
    return sign * matrix[-1][-1]


def submatrix(matrix, rows, columns):
    return [[matrix[i][j] for j in columns] for i in rows]


def digest(value):
    return sha256(dumps(value, separators=(",", ":")).encode()).hexdigest()


H = unit(10, 0)
E = [None] + [unit(10, i) for i in range(1, 10)]
F = add(scale(3, H), *(scale(-1, v) for v in E[1:]))
A = add(*E[1:4])
RULING = add(H, scale(-1, E[4]))
S = [None] + [add(RULING, scale(-1, v)) for v in E[1:]]
CONIC = add(scale(2, H), *(scale(-1, v) for v in E[5:]))


def intersection(left, right):
    return left[0] * right[0] - dot(left[1:], right[1:])


def third_root(first, second):
    initial = add(A, scale(-1, first), scale(-1, second))
    correction, remainder = divmod(-1 - intersection(initial, initial), 2)
    assert remainder == 0
    point = add(initial, scale(correction, F))
    assert intersection(point, point) == -1 and intersection(point, F) == 1
    return point


def geometry():
    assert intersection(RULING, RULING) == 0 and intersection(F, RULING) == 2
    assert intersection(CONIC, CONIC) == -1 and intersection(F, CONIC) == 1
    for i in range(1, 4):
        assert intersection(S[i], S[i]) == -1 and intersection(S[i], F) == 1
        assert third_root(E[i], S[i]) == CONIC
        assert intersection(CONIC, E[i]) == 0
        assert intersection(S[i], RULING) == 0
        for j in range(1, 4):
            assert intersection(S[i], E[j]) == int(i == j)
            assert intersection(S[i], S[j]) == -int(i == j)
    old_degree_line = add(scale(2, A), scale(2, F), scale(-1, RULING))
    assert old_degree_line == add(F, A, CONIC)
    assert old_degree_line == (5, 0, 0, 0, -1, -2, -2, -2, -2, -2)
    assert intersection(old_degree_line, E[4]) == 1
    assert all(intersection(old_degree_line, E[j]) == 2 for j in range(5, 10))
    assert intersection(old_degree_line, CONIC) == 0
    return old_degree_line


def k3_gram():
    # Basis (pi*H, pi*E1,...,pi*E8, old fibre e, diagonal section d).
    matrix = [[0] * 11 for _ in range(11)]
    for i in range(9):
        old = unit(10, i)
        matrix[i][i] = 2 * intersection(old, old)
        matrix[i][9] = matrix[9][i] = intersection(old, F)
        matrix[i][10] = matrix[10][i] = intersection(old, RULING)
    matrix[9][10] = matrix[10][9] = 1
    matrix[10][10] = -2
    return matrix


def pairing(matrix, left, right):
    return dot(left, [dot(row, right) for row in matrix])


def ldl(matrix):
    """Use G=L diag(D) L^t with L lower unitriangular."""
    n = len(matrix)
    lower = [[Fraction(int(i == j)) for j in range(n)] for i in range(n)]
    diagonal = []
    for j in range(n):
        val = matrix[j][j] - sum(lower[j][s] ** 2 * diagonal[s] for s in range(j))
        assert val > 0
        diagonal.append(Fraction(val))
        for i in range(j + 1, n):
            val = matrix[i][j] - sum(
                lower[i][s] * lower[j][s] * diagonal[s] for s in range(j)
            )
            lower[i][j] = val / diagonal[j]
    return lower, diagonal


def norm_two(matrix):
    lower, diagonal = ldl(matrix)
    size = len(matrix)
    vector = [0] * size
    result = []

    def visit(i, budget):
        if i < 0:
            if budget == 0:
                result.append(tuple(vector))
            return
        shift = sum((lower[j][i] * vector[j] for j in range(i + 1, size)), Fraction())
        denominator = shift.denominator
        square_bound = budget * denominator**2 / diagonal[i]
        radius = isqrt(square_bound.numerator // square_bound.denominator)
        low = -((radius + shift.numerator) // denominator)
        high = (radius - shift.numerator) // denominator
        for value in range(low, high + 1):
            vector[i] = value
            visit(i - 1, budget - diagonal[i] * (value + shift) ** 2)

    visit(size - 1, Fraction(2))
    return sorted(result)


def frame_certificate():
    matrix = k3_gram()
    basis = [unit(11, i) for i in range(11)]
    fibre = add(*basis[1:4], scale(2, basis[9]), scale(-1, basis[10]))
    origin = basis[4]

    def pair(left, right):
        return pairing(matrix, left, right)

    assert (pair(fibre, fibre), pair(fibre, origin), pair(origin, origin)) == (0, 1, -2)
    assert pair(fibre, basis[9]) == 2

    def project(vector):
        degree = pair(vector, fibre)
        return add(vector, scale(-degree, origin), scale(-pair(vector, origin) - 2 * degree, fibre))

    selected = (0, 1, 2, 3, 5, 6, 7, 8, 9)
    frame = [project(basis[i]) for i in selected]
    assert all(pair(x, fibre) == pair(x, origin) == 0 for x in frame)
    frame_gram = [[-pair(x, y) for y in frame] for x in frame]
    assert determinant(frame_gram) == 512 and abs(determinant(matrix)) == 512
    roots = norm_two(frame_gram)
    representatives = [unit(9, i) for i in (1, 2, 3)] + [(1, -1, -1, -1, 0, 0, 0, 0, -2)]
    assert roots == sorted(scale(sign, v) for v in representatives for sign in (-1, 1))
    assert all(pairing(frame_gram, x, y) == 2 * int(x == y)
               for x in representatives for y in representatives)
    assert abs(determinant(submatrix(representatives, range(4), range(4)))) == 1
    conic_on_k3 = add(scale(-1, basis[0]), *basis[1:5], scale(2, basis[9]))
    fourth_root = add(*(scale(n, vec) for n, vec in zip(representatives[-1], frame)))
    assert project(conic_on_k3) == scale(-1, fourth_root)
    return {
        "gram": frame_gram,
        "determinant": determinant(frame_gram),
        "root_count": len(roots),
        "norm_two_vectors": roots,
        "primitive_A1_count": len(representatives),
        "free_Mordell_Weil_rank": len(frame) - len(representatives),
    }


def absolute(first, second, diagonal=0):
    # Eliminate the last exceptional on factor two by the single fibre relation.
    if second[-1]:
        shift = second[-1]
        first = add(first, scale(-shift, F))
        second = add(second, scale(shift, F))
    assert second[-1] == 0
    return tuple(first) + tuple(second[:-1]) + (diagonal,)


def section_curve_row(first, second):
    return (
        tuple(intersection(first, unit(10, i)) for i in range(10))
        + tuple(intersection(second, unit(10, i)) for i in range(9))
        + (intersection(first, second),)
    )


def relative_certificate():
    rows = []
    for j in range(5, 10):
        for second in (E[j], S[j]):
            assert all(intersection(second, curve) == 0 for curve in (*E[1:4], *S[1:4]))
            for chosen in (*E[1:4], CONIC):
                for first in (chosen, third_root(chosen, second)):
                    rows.append(section_curve_row(first, second))
    basis_rows = (0, 1, 2, 4, 6, 8, 9, 16, 17, 32, 33, 48, 49, 64, 65)
    basis_columns = (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 15, 16, 17, 18)
    det = determinant(submatrix(rows, basis_rows, basis_columns))
    zero = (0,) * 10
    pullbacks = [absolute(add(A, F), A, -1), absolute(zero, RULING)]
    pullbacks.extend(absolute(zero, E[i]) for i in range(1, 4))
    assert len(rows) == 80 and len(set(rows)) == 80
    assert det == -2
    assert all(dot(row, base) == 0 for row in rows for base in pullbacks)
    assert abs(determinant(submatrix(pullbacks, range(5), (19, 10, 11, 12, 13)))) == 1
    return {
        "rows": len(rows), "rows_sha256": digest(rows),
        "chosen_rows": basis_rows, "chosen_columns": basis_columns,
        "minor_determinant": det, "base_pullback_rank": len(pullbacks),
        "relative_dimension": len(basis_columns),
    }


def base_certificate():
    inequalities = []
    for i in range(2, 5):
        direction = unit(5, i)
        inequalities += [direction, add(unit(5, 0), scale(-1, direction)),
                         add(unit(5, 1), scale(-1, direction))]
    inequalities.append((1, 1, -1, -1, -1))
    rays = set()
    for active in combinations(inequalities, 4):
        normal = tuple((-1)**c * determinant([row[:c] + row[c + 1:] for row in active])
                       for c in range(5))
        common = reduce(gcd, normal)
        if common == 0:
            continue
        primitive = tuple(value // common for value in normal)
        for sign in (-1, 1):
            ray = scale(sign, primitive)
            if all(dot(row, ray) >= 0 for row in inequalities):
                rays.add(ray)
    expected = {unit(5, 0), unit(5, 1), (2, 1, 1, 1, 1), (1, 2, 1, 1, 1)}
    for k in (1, 2):
        for subset in combinations(range(3), k):
            expected.add((1, 1, *(int(i in subset) for i in range(3))))
    assert rays == expected
    result = []
    for ray in sorted(rays):
        a, b, *c = ray
        square = 2 * a * b - dot(c, c)
        p, mixed, q = 2 * a, a, 2 * a + 2 * b - sum(c)
        if (p, mixed, q) == (4, 2, 3):
            # columns (0,1), (1,-1) and a sign change
            reduced = (q, abs(mixed - q), p + q - 2 * mixed)
        else:
            reduced = (p, mixed, q)
        assert reduced[0] <= reduced[2] and 2 * reduced[1] <= reduced[0]
        assert reduced[0] * reduced[2] - reduced[1]**2 == p * q - mixed**2
        result.append({"base_class": ray, "base_square": square,
                       "old_matrix": (p, mixed, q), "old_reduced": reduced})
    assert sorted(v["base_square"] for v in result) == [0] * 5 + [1] * 5
    return result


def input_bindings():
    line = Path(__file__).resolve().parent
    repo = line.parents[3]
    studio = repo / "research/runs/ultimate-boss3-20261129-independent/studio"
    artifact = "BOSS3-BANANA-TRIPLE-K3-PENCILS-AND-ASYMMETRIC-DIAGONAL-POWERS-R14"
    expected = {
        line / "dispatch-round015.md": "28684d92b4168e58a55544c45400cfdb8067dbf02025365d7b29e4d9146aa043",
        line / "round014.md": "35132b84fd19db6023dad596615bc308e77ad926f6f26cfe61b2e78900660aba",
        line / "round014_verify.py": "9a4c4303a3c74515cb10db046b6e9722e58aa274904ce70a5e498bfafb623b60",
        line / "round014_certificate.json": "4e50c97a7a8a85a810df3bb164f88c287a2ef9d3f4c4471002a06b312f64b457",
        line / "round014_manifest.json": "ad14cc77261f8f249782625402f9582926bcacfd3de8e1530309e0cc6deeabb8",
        studio / "artifacts" / artifact / "93debddad650c19a9ec08f77918d7dbd9d891f9e6ecf25a44533a8008428cddb.json":
            "089378572198b5ddd320cb5e5ef38c2a3f6f28b9b528d32c88bdb5aa3d21e364",
        studio / "freezes" / artifact / "500eee0d45ec9c0bc94f8761632e393d0600d79c8829da56e1220070484ae884.json":
            "733fad7f53b8bdb9031a40f7186c2f1a3ccaf69d04dc73dc4b06e84b448aa0f5",
        repo / "archives/morrison-kawamata-cone/state/banana_ruling_actions_and_boundary_covers_boss3.md":
            "55849c75d43f7d2056303ded396447b1886b6efbb2c16e589600d59711fd90e1",
    }
    for path, required in expected.items():
        assert sha256(path.read_bytes()).hexdigest() == required, path
    prefix = (line / "journal.md").read_bytes()[:51559]
    assert len(prefix) == 51559
    assert sha256(prefix).hexdigest() == "3569bb1674565e1ad0b0fe67202d53dfc0cad3301df27c5cd4884f06a69d3192"


def main():
    input_bindings()
    dimensions = []
    for n in range(15):
        # On the affine chart at the assigned point, bidegree (n,n) monomials
        # have exponents in [0,n]^2 and vanish to order i+j.
        number = sum(1 for i in range(n + 1) for j in range(n + 1) if i + j >= n)
        assert number == comb(n + 2, 2)
        dimensions.append(number)
    output = {
        "generic_degree_first_factor": geometry(),
        "frame": frame_certificate(),
        "relative": relative_certificate(),
        "base_extreme_rays": base_certificate(),
        "net_hilbert_0_through_14": dimensions,
    }
    print(dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

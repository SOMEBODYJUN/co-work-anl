"""Exact marked intersections and a numerical wall involution for independent R014."""
from collections import Counter
from contextlib import redirect_stdout
from fractions import Fraction
from hashlib import sha256
from io import StringIO
from itertools import combinations, combinations_with_replacement, permutations
from pathlib import Path
from runpy import run_path


def previous(filename, expected_digest):
    path = Path(__file__).with_name(filename)
    assert sha256(path.read_bytes()).hexdigest() == expected_digest
    with redirect_stdout(StringIO()):
        return run_path(str(path))


def determinant(rows):
    """Fraction-free elimination with exact signed pivoting."""
    a = [row[:] for row in rows]
    sign = previous_pivot = 1
    for col in range(len(a) - 1):
        pivot_row = next((i for i in range(col, len(a)) if a[i][col]), None)
        if pivot_row is None:
            return 0
        if pivot_row != col:
            a[pivot_row], a[col] = a[col], a[pivot_row]
            sign *= -1
        pivot = a[col][col]
        for i in range(col + 1, len(a)):
            for j in range(col + 1, len(a)):
                value = a[i][j] * pivot - a[i][col] * a[col][j]
                assert value % previous_pivot == 0
                a[i][j] = value // previous_pivot
        previous_pivot = pivot
    return sign * a[-1][-1]


def linear_map(source, target):
    """Solve source @ matrix = target exactly in the full integral lattice basis."""
    n = len(source)
    a = [list(map(Fraction, row + image)) for row, image in zip(source, target)]
    for j in range(n):
        pivot = next(i for i in range(j, n) if a[i][j])
        a[j], a[pivot] = a[pivot], a[j]
        scalar = a[j][j]
        a[j] = [value / scalar for value in a[j]]
        for i in range(n):
            if i != j and a[i][j]:
                scalar = a[i][j]
                a[i] = [u - scalar * v for u, v in zip(a[i], a[j])]
    matrix = [row[n:] for row in a]
    assert all(v.denominator == 1 for row in matrix for v in row)
    return [list(map(int, row)) for row in matrix]


def times(row, matrix):
    return [sum(c * m for c, m in zip(row, column)) for column in zip(*matrix)]


def zero_blocks(gram, size):
    """Enumerate pairwise orthogonal distinct vertices, in increasing index order."""
    all_bits = (1 << len(gram)) - 1
    neighbors = [sum(1 << j for j, value in enumerate(row) if value == 0)
                 for row in gram]
    result = set()

    def extend(available, chosen, needed):
        if needed == 0:
            result.add(chosen)
            return
        while available.bit_count() >= needed:
            first = available & -available
            available ^= first
            j = first.bit_length() - 1
            extend(available & neighbors[j], chosen | first, needed - 1)

    extend(all_bits, 0, size)
    return result


def check_marked_cubics(levels, old, symmetry):
    """All cubics involving a mark are determined near the known supports."""
    fiber_index = len(levels)

    def degrees(section):
        entries = []
        for slot, t in levels:
            difference = old["sub"](t, section[slot])
            entries.append(old["dot"](difference, difference) // 8 - 1)
        return entries + [1]

    first = [degrees(s) for s in old["negative"]]
    second = [degrees(s) for s in old["null"]]
    plus, opposite = {}, {}
    for key in combinations_with_replacement(range(28), 3):
        marks = [levels[i] for i in key if i != fiber_index]
        colors = {i for i, _ in marks}
        if len(marks) != 3:
            initial = int(len(marks) == 2 and len(colors) == 2)
        elif len(colors) == 3:
            a, b, c = [s for _, s in marks]
            residue = old["sub"](c, old["add"](a, b))
            initial = old["dot"](residue, residue) // 8 - 1
        else:
            initial = -int(len(colors) == 2 and len(set(key)) == 2)
        i, j, k = key
        value = initial - sum(row[i] * row[j] * row[k] for row in first)
        next_value = value - sum(row[i] * row[j] * row[k] for row in second)
        for ordering in set(permutations(key)):
            plus[ordering], opposite[ordering] = value, next_value

    def reflected_pair(i, j):
        value = 4 * sum(opposite[k, i, j] for k in range(27))
        assert value % 3 == 0
        return value // 3 - opposite[fiber_index, i, j]

    for i, j, k in combinations_with_replacement(range(27), 3):
        assert plus[i, j, k] == opposite[symmetry[i], symmetry[j], symmetry[k]]
    for i, j in combinations_with_replacement(range(27), 2):
        assert plus[i, j, fiber_index] == reflected_pair(symmetry[i], symmetry[j])
    for i in range(27):
        t = symmetry[i]
        value = 4 * sum(reflected_pair(t, k) for k in range(27))
        assert value % 3 == 0
        assert plus[i, fiber_index, fiber_index] == value // 3 - reflected_pair(t, fiber_index)
    print("The same involution matches every triple intersection with at least one marked surface across the 81 opposite flops.")


def main():
    old = previous("shallow_flop_checks_008.py",
                   "cde14ec3a49df55eb224e2891ef4a15ff46de4bdcafebc694b6aab51b841fe4d")
    lattice = previous("absolute_banana_checks_006.py",
                       "6da05bd60161aecece6b5d538e961cb6eec6821f494930ebe474649388240465")
    simplices = [sorted(s) for s in old["tt"]]
    levels = [(slot, v) for slot, group in enumerate(simplices) for v in group]
    gram = [[0] * 27 for _ in levels]
    for i in range(27):
        gram[i][i] = -12
    for i, j in combinations(range(27), 2):
        u, a = levels[i]
        v, b = levels[j]
        if u == v:
            continue
        w = 3 - u - v
        slots = [None] * 3
        slots[u], slots[v] = a, b
        slots[w] = (old["add"](a, b) if w == 2
                    else old["sub"](slots[2], slots[1 - w]))
        degree = old["plane_degree"](old["hh"][w], slots[w])
        assert degree.denominator == 1
        gram[i][j] = gram[j][i] = 3 * max(0, int(degree) - 1)

    assert all(Counter(row) == {-12: 1, 0: 18, 3: 6, 6: 2} for row in gram)
    basis_gram = [row[:19] for row in gram[:19]]
    gram_with_fiber = [row + [12] for row in basis_gram] + [[12] * 19 + [54]]
    det_kernel = determinant(basis_gram)
    det_full = determinant(gram_with_fiber)
    assert det_kernel == 15179941387074281472
    assert det_full == -2459150504706033598464
    print("Marked Gram row multiplicities at -12, 0, 3, 6 are 1, 18, 6, 2.")
    print("Determinants on 19 levels and on those levels plus F are", det_kernel, det_full)
    assert 9 * 54 - 12 * 324 + 4 * 486 == -1458
    assert 3 * 54 - 2 * 324 == -486
    assert Fraction(2 * 486, -1458) == Fraction(-2, 3)

    def masks(block):
        return tuple((block >> (9 * j)) & 511 for j in range(3))

    all_bits = (1 << 27) - 1
    blocks = zero_blocks(gram, 9)
    partitions = []
    for a, b in combinations(sorted(blocks), 2):
        if a & b:
            continue
        c = all_bits ^ (a | b)
        if c in blocks and b < c:
            partitions.append(tuple(sorted(masks(v) for v in (a, b, c))))
    pure = tuple(sorted([(511, 0, 0), (0, 511, 0), (0, 0, 511)]))
    mixed = ((98, 22, 261), (145, 104, 26), (268, 385, 224))
    assert len(blocks) == 6 and set(partitions) == {pure, mixed}
    print("The 6 pairwise-orthogonal nine-blocks give 2 unordered partitions.")
    print("Mixed block masks in lexicographically sorted doubled E8 coordinates are", mixed)

    # Coordinates are the three triangle coefficients, two slots paired with
    # a unimodular simple-root basis of E8, and the absolute constant.
    roots = lattice["BASIS"]
    pairing = lattice["pairing"]
    assert determinant([[pairing(r, t) for t in roots] for r in roots]) == 1
    vectors = []
    for i, label in levels:
        slot = [pairing(r, label) for r in roots]
        vectors.append([int(k == i) for k in range(3)]
                       + (slot if i != 1 else [0] * 8)
                       + (slot if i != 0 else [0] * 8)
                       + [pairing(label, label) // 2 - 1])
    fiber = [0] * 19 + [1]
    total = [sum(column) for column in zip(*vectors)]
    assert all(v % 3 == 0 for v in total)
    other = [4 * v // 3 - f for v, f in zip(total, fiber)]
    assert any((x - y) % 3 for x, y in zip(other[3:19], fiber[3:19]))
    assert other[0] + other[1] + 2 * other[2] == 48
    for block in blocks:
        subtotal = [sum(vectors[i][j] for i in range(27) if block >> i & 1)
                    for j in range(20)]
        assert all((x + f) % 3 == 0 for x, f in zip(subtotal, fiber)) == (masks(block) in pure)
        assert all((x + h) % 3 == 0 for x, h in zip(subtotal, other)) == (masks(block) in mixed)
    print("Divisibility of block + F selects the pure partition. Divisibility of block + (4P/3-F) selects the mixed partition.")

    involution = (0, 19, 15, 14, 4, 21, 22, 7, 12, 9, 23, 24, 8, 25,
                  3, 2, 16, 17, 18, 1, 20, 5, 6, 10, 11, 13, 26)
    assert all(involution[involution[i]] == i for i in range(27))
    assert all(gram[involution[i]][involution[j]] == gram[i][j]
               for i in range(27) for j in range(27))
    source_basis = vectors[:19] + [fiber]
    target_basis = [vectors[involution[i]] for i in range(19)] + [other]
    assert abs(determinant(source_basis)) == 9
    matrix = linear_map(source_basis, target_basis)
    assert all(times(row, matrix) == vectors[involution[i]] for i, row in enumerate(vectors))
    assert times(fiber, matrix) == other and times(other, matrix) == fiber
    assert all(times(row, matrix) == [int(k == i) for k in range(20)]
               for i, row in enumerate(matrix))
    print("An integral involution exchanges F and 4P/3-F, preserves the marked Gram form, and exchanges the two partitions.")
    check_marked_cubics(levels, old, involution)

    # Cubes and c_2 degrees on the smooth first model, followed by the 81 known flops.
    cube = Fraction(4, 3) ** 3 * 486 - 3 * Fraction(4, 3) ** 2 * 324 + 4 * 54 + 18
    c2 = 4 * 72 - 36
    assert (cube, c2) == (-342, 252)
    assert (-18 - (cube + 81), 36 - (c2 - 2 * 81)) == (243, -54)
    print("Beyond 81 known ordinary flops the reflected lift requires cube change +243 and c2-degree change -54.")
    print("The full group gives b_triangle = 0 and b_star in {0,48}. Geometric realization of the lattice involution remains open.")


if __name__ == "__main__":
    main()

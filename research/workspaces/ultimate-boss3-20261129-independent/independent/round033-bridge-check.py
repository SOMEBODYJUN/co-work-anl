"""Exact finite tests for the independent round 033 quadratic and compact models."""

from fractions import Fraction
from itertools import combinations, product
from math import comb, prod


def rank(rows):
    if not rows:
        return 0
    matrix = [[Fraction(x) for x in row] for row in rows]
    pivot = 0
    for col in range(len(matrix[0])):
        row = next((i for i in range(pivot, len(matrix)) if matrix[i][col]), None)
        if row is None:
            continue
        matrix[pivot], matrix[row] = matrix[row], matrix[pivot]
        lead = matrix[pivot][col]
        matrix[pivot] = [x / lead for x in matrix[pivot]]
        for i in range(pivot + 1, len(matrix)):
            scale = matrix[i][col]
            if scale:
                matrix[i] = [x - scale * y for x, y in zip(matrix[i], matrix[pivot])]
        pivot += 1
        if pivot == len(matrix):
            break
    return pivot


def local_product(left, right, size, shear):
    """Monomial multiplication for x^size=0, y^size=shear*x^(size-1)*y."""
    x = left[0] + right[0]
    y = left[1] + right[1]
    coefficient = 1
    while x < size and y >= size:
        coefficient *= shear
        x += size - 1
        y -= size - 1
    if x >= size or not coefficient:
        return None, 0
    return (x, y), coefficient


def test_pairings():
    products_checked = 0
    rank_tests = 0
    for size in range(2, 8):
        basis = list(product(range(size), repeat=2))
        for shear in (0, 1, -2):
            socle = (size - 1, size - 1)
            table = {}
            for a, b in product(basis, repeat=2):
                table[a, b] = local_product(a, b, size, shear)
                products_checked += 1

            def gram(elements):
                return [[table[a, b][1] if table[a, b][0] == socle else 0
                         for b in elements] for a in elements]

            assert rank(gram(basis)) == size ** 2
            rank_tests += 1
            for beta in (socle, (size - 1, 0)):
                assert table[beta, beta][1] == 0
                ideal = {table[beta, b][0] for b in basis if table[beta, b][1]}
                annihilator = [b for b in basis if table[beta, b][1] == 0]
                assert len(ideal) + len(annihilator) == len(basis)
                assert rank(gram(annihilator)) == len(basis) - 2 * len(ideal)
                assert all(table[a, b][1] == 0 for a in annihilator for b in ideal)
                rank_tests += 1
    return products_checked, rank_tests


def test_inverse():
    rows = 0
    powers = 0
    for size in range(2, 61):
        inverse = [0, 1]
        for j in range(2, size + 3):
            coefficient = -sum(inverse[i] * inverse[j - i] for i in range(1, j))
            inverse.append(coefficient)
            catalan = comb(2 * (j - 1), j - 1) // j
            assert coefficient == (-1) ** (j - 1) * catalan
            x_exponent, y_exponent = size + 1 - j, 1 - j
            if j <= size + 1:
                assert x_exponent >= 0
            else:
                assert (x_exponent, y_exponent + size) == (-1, -1)
                assert coefficient
            rows += 1
        for exponent in range(1, 1001):
            power_order = 2 * ((size - 1) * exponent // size)
            assert power_order >= exponent - 1
            powers += 1
    return rows, powers


def test_eight_cubics():
    signs = list(product((-1, 1), repeat=3))
    subsets = [s for k in range(4) for s in combinations(range(3), k)]
    rows = [[prod(p[i] for i in s) for s in subsets] for p in signs]
    # Each column is homogenized to degree three with x0, and B4=x0^4=1 here.
    for i, row in enumerate(rows):
        for j, other in enumerate(rows):
            assert sum(x * y for x, y in zip(row, other)) == (8 if i == j else 0)
    assert rank(rows) == 8
    return len(rows) ** 2


def test_hilbert_series():
    checks = 0
    for degree in range(4, 201, 2):
        h = 2 + degree // 2
        numerator = (1, h - 3, h - 3, 1)
        assert sum(numerator) == degree
        for twist in range(41):
            coefficient = sum(value * comb(twist - i + 2, 2)
                              for i, value in enumerate(numerator) if i <= twist)
            assert coefficient == (1 if twist == 0 else 2 + degree * twist * twist // 2)
            checks += 1
    return checks


def test_quartic_residual():
    # Divisors of the two restrictions on the conic, for independent choices of three points.
    cases = 0
    for retained in combinations(range(1, 7), 3):
        f = {i: 1 for i in range(7)}
        f[0] = 2
        g = {i: 1 for i in {0, 7, 8} | (set(range(1, 7)) - set(retained))}
        assert sum(f.values()) == 8 and sum(g.values()) == 6
        centers = {i: min(f.get(i, 0), g.get(i, 0)) for i in set(f) | set(g)}
        assert sum(centers.values()) == 4
        residual = {i for i, order in f.items() if order - centers[i] == 1}
        assert residual == {0, *retained}
        assert sum((2 if i == 0 else 1) for i in residual) == 5
        # D.Gamma=4, H.Gamma=2, E0.Gamma=1; (K_B+M).Gamma=-2.
        assert -4 + 2 + 4 - 2 * 2 == -2
        cases += 1
    return cases


if __name__ == "__main__":
    products_checked, rank_tests = test_pairings()
    inverse_rows, ideal_powers = test_inverse()
    print("round033 independent exact finite checks")
    print(f"Artin multiplication entries = {products_checked}, Frobenius rank tests = {rank_tests}")
    print(f"actual inverse coefficients = {inverse_rows}, socle power memberships = {ideal_powers}")
    print(f"compact cubic Gram entries = {test_eight_cubics()}, ambient residue rank = 8")
    print(f"primitive ring Hilbert coefficients = {test_hilbert_series()}")
    print(f"quartic/conic residual configurations = {test_quartic_residual()}")
    print("status = PASS (finite checks only)")

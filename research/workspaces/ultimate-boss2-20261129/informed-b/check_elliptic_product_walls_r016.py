"""Finite arithmetic checks of labelled divisor inequalities in the three-net example."""

from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product


def row_rank(rows):
    """Perform exact Gaussian elimination, keeping one normalized row per pivot."""
    basis = {}
    for row in rows:
        residual = list(map(Fraction, row))
        for column, previous in sorted(basis.items()):
            coefficient = residual[column]
            if coefficient:
                residual = [x - coefficient * y for x, y in zip(residual, previous)]
        pivot = next((i for i, coefficient in enumerate(residual) if coefficient), None)
        if pivot is not None:
            unit = residual[pivot]
            basis[pivot] = [x / unit for x in residual]
    return len(basis)


def check_factor_identity():
    comparisons = 0
    for ascending in combinations_with_replacement(range(5), 8):
        heights = tuple(reversed(ascending))
        extended = heights + (0,)
        for surplus in (0, 1, 4):
            degree = sum(heights[:2]) + surplus
            hyperplane_coefficient = surplus
            projection_coefficient = heights[0] - heights[1]
            reconstruction = [hyperplane_coefficient + projection_coefficient]
            reconstruction.extend([projection_coefficient] + [0] * 7)
            for size in range(2, 9):
                coefficient = extended[size - 1] - extended[size]
                reconstruction[0] += 2 * coefficient
                for point in range(1, size + 1):
                    reconstruction[point] += coefficient
            assert reconstruction == [degree, *heights]
            comparisons += 1
    return comparisons


def check_fivefold():
    # Coordinates are c followed by (a,b_1,...,b_8) on each of three factors.
    labels = range(8)
    triples = list(product(labels, repeat=3))
    vertical = []
    for start in (1, 10, 19):
        for j, k in combinations(labels, 2):
            row = [0] * 28
            row[start] = 1
            row[start + 1 + j] = -1
            row[start + 1 + k] = -1
            vertical.append(row)

    horizontal = []
    for target in triples:
        row = [0] * 28
        row[0] = 1
        for block, j in enumerate(target):
            row[2 + 9 * block + j] = 1
        horizontal.append(row)

    assert len(set(map(tuple, horizontal))) == 512
    for chosen in triples:
        marking = [0]
        for j in chosen:
            marking.append(3)
            marking.extend(int(k != j) for k in labels)
        for row in vertical:
            assert sum(a * b for a, b in zip(row, marking)) > 0
        for target, row in zip(triples, horizontal):
            degree = sum(a * b for a, b in zip(row, marking))
            assert degree == sum(x != y for x, y in zip(chosen, target))
            assert (degree == 0) == (chosen == target)

    relative_rank = row_rank(vertical)
    absolute_rank = row_rank(vertical + horizontal)
    assert (relative_rank, absolute_rank) == (24, 25)
    return len(vertical), len(horizontal), relative_rank, absolute_rank


if __name__ == "__main__":
    print(f"Ordered one-factor decompositions checked: {check_factor_identity()}")
    vertical, horizontal, relative_rank, absolute_rank = check_fivefold()
    print(f"Fivefold vertical functionals: {vertical}; horizontal functionals: {horizontal}")
    print(f"Relative / absolute ranks of the degree rows: {relative_rank} / {absolute_rank}")
    print(f"Labelled section-polarization comparisons: {horizontal * horizontal}")

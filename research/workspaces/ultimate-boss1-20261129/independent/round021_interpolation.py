"""Exact plane interpolation checks for the quintic del Pezzo calculations in round021."""

from fractions import Fraction
from math import comb

FRAME = [(0, 0), (1, 0), (0, 1), (1, 1)]


def matrix_rank(rows):
    basis = {}
    for row in rows:
        vector = [Fraction(value) for value in row]
        for pivot, old in sorted(basis.items()):
            multiple = vector[pivot]
            if multiple:
                vector = [a - multiple * b for a, b in zip(vector, old)]
        pivot = next((i for i, value in enumerate(vector) if value), None)
        if pivot is not None:
            divisor = vector[pivot]
            basis[pivot] = [value / divisor for value in vector]
    return len(basis)


def dimension(degree, points, multiplicities):
    if degree < 0:
        return 0
    monomials = [(i, j) for i in range(degree + 1) for j in range(degree + 1 - i)]
    rows = []
    for (x, y), multiplicity in zip(points, multiplicities):
        for a in range(multiplicity):
            for b in range(multiplicity - a):
                rows.append([
                    comb(i, a) * comb(j, b) * x ** (i - a) * y ** (j - b)
                    if i >= a and j >= b else 0
                    for i, j in monomials
                ])
    return len(monomials) - matrix_rank(rows)


def filtration(m, conic):
    dims = []
    for j in range(3 * m + 2):
        if conic:
            degree = 3 * m - j
            mult = [max(m - j, 0), m, m, m]
        else:
            degree = 3 * m
            mult = [m + j, m, m, m]
        dims.append(dimension(degree, FRAME, mult))
    return dims[:dims.index(0) + 1]


def length_cap(curve, residue_degree, volume_weight):
    # For two blowups, extra weight floor(j/d) per original vanishing order j.
    extra = 0
    if residue_degree:
        extra = sum(sum(curve[m][residue_degree::residue_degree]) for m in (1, 2))
    return sum(sum(curve[m][1:]) for m in (1, 2)) + volume_weight * curve[1][0] + extra


if __name__ == "__main__":
    line = {m: filtration(m, False) for m in (1, 2)}
    conic = {m: filtration(m, True) for m in (1, 2)}
    assert line == {1: [6, 4, 1, 0], 2: [16, 13, 9, 4, 1, 0]}
    assert conic == {1: [6, 3, 0], 2: [16, 11, 6, 1, 0]}
    points = [(2, 3), (2, 0), (Fraction(1, 2), Fraction(1, 2))]
    triples = [dimension(3, FRAME + [p], [1, 1, 1, 1, 3]) for p in points]
    assert triples == [0, 1, 2]
    print("H and 2H, successive line vanishings:", line)
    print("H and 2H, successive conic vanishings:", conic)
    print("Triple-point cubic dimensions:", triples)
    print("Ordinary point determinant lengths:", [11 + h for h in triples])
    for name, curve in [("line", line), ("conic", conic)]:
        caps = [length_cap(curve, d, a) for d, a in [(0, 2), (1, 3), (2, 3)]]
        print(name, "quadratic caps (one blowup; two rational; two degree >=2):", caps)
    assert length_cap(line, 0, 2) == 44
    assert length_cap(line, 2, 3) == 61
    assert length_cap(conic, 1, 3) == 60
    assert 44 * 2 - 25 == 63

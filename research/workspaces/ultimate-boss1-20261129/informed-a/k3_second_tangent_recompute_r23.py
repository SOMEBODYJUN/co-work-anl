"""Exact independent coefficient matrices for the frozen rational V5 example.

This uses all 28 ambient quadratic monomials, including the five hull relations
and the moving cubic equation, and computes matrix ranks with SymPy DomainMatrix.
The domain dimensions after quotient are seven and 22. No residue is sampled.
"""
from itertools import combinations_with_replacement

from sympy import SparseMatrix, ZZ
from sympy.polys.rings import ring


R, y, v, u, t = ring("y,v,u,t", ZZ)
d = 1 + 4*y


def coefficient(poly, axis, power):
    terms = {}
    for monomial, value in poly.items():
        if monomial[axis] == power:
            reduced = list(monomial)
            reduced[axis] = 0
            terms[tuple(reduced)] = value
    return R.from_dict(terms)


def coordinates():
    z = t**2 * d * v
    w = -t - t**2 * v + 3*t**4 * d * v**2 + t**3*u
    fourth = 4*y*w - 3*z**2
    fifth = 3*y*fourth - 2*z*w
    sixth = 9*z*fourth - 8*w**2
    assert z + w + fourth + t*d == t**3*d*u
    assert y*sixth - 3*z*fifth + 2*w*fourth == 0
    assert z*sixth - 4*w*fifth + 3*fourth**2 == 0
    extra = z*(2*w-fourth+3*fifth+z) + sixth*(w+2*fourth+fifth+sixth)
    quadratic_remainder = t*sixth*z + t**2*z**2 + t**3*(8*z + extra)
    assert all(exponents[3] >= 6 for exponents in quadratic_remainder)
    residue = -coefficient(quadratic_remainder, 3, 6)
    next_residue = -coefficient(quadratic_remainder, 3, 7)
    assert coefficient(residue, 1, 2) == d**2*(36*y-1) + 16*d
    assert all(exponents[2] == 0 for exponents in residue)
    assert all(exponents[2] <= 1 for exponents in next_residue)
    return [R.one, y, z, w, fourth, fifth, sixth], residue + t*next_residue


def residue_jet(poly, square, cutoff):
    # d^2 is one common denominator, independent of the column and the t order.
    answer = R.zero
    for (a, b, c, j), coefficient_value in poly.items():
        if j >= cutoff:
            continue
        term = coefficient_value * y**a * v**b * t**j
        if c < 2:
            answer += term * u**c * d**2
        else:
            assert c == 2 and j >= 6
            answer += term * square
    return {key: value for key, value in answer.items() if key[3] < cutoff}


def shifted_matrix_rank(jets, depth):
    entries, rows = {}, {}
    n = len(jets)
    for shift in range(depth):
        for j, jet in enumerate(jets):
            for (a, b, c, ts), coeff in jet.items():
                if ts + shift >= depth:
                    continue
                key = (a, b, c, ts+shift)
                row = rows.setdefault(key, len(rows))
                entries[row, shift*n+j] = int(coeff)
    return SparseMatrix(len(rows), depth*n, entries).to_DM().rank()


def run():
    x, square = coordinates()
    sizes = [(7, 4, x), (22, 8, [i*j for i, j in combinations_with_replacement(x, 2)])]
    expected = [[2, 5, 10, 17], [3, 7, 15, 26, 42, 61, 83, 105]]
    for (rank, cutoff, generators), target in zip(sizes, expected):
        jets = [residue_jet(f, square, cutoff) for f in generators]
        ranks = [shifted_matrix_rank(jets, i) for i in range(1, cutoff+1)]
        assert ranks == target
        dims = [rank - (hi - lo) for hi, lo in zip(ranks, [0]+ranks[:-1])]
        print(f"{len(generators)} generators; rank {rank}; ranks {ranks}; levels {dims}; length {sum(dims)}")


if __name__ == "__main__":
    run()

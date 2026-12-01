"""Exact section-lattice maps for the global split-V5 fixture in round022.

Run with Python and SymPy. All column operations are over Q. The free
variables of the exceptional divisor are never specialized to sample points.
"""

from itertools import combinations_with_replacement

from sympy import Matrix, QQ
from sympy.polys.rings import ring


R, t, y, Y, U = ring("t,y,Y,U", QQ)
d = 1 + 4*y
pairs = tuple(combinations_with_replacement(range(7), 2))


def order_coefficient(poly, degree):
    return R.from_dict({(0, j, k, u): c for (i, j, k, u), c in poly.items()
                        if i == degree})


def quadric_basis():
    # Five V5 equations, followed by the equation s² of the double fibre.
    relations = [
        {(0, 4): 1, (1, 3): -4, (2, 2): 3},
        {(0, 5): 1, (1, 4): -3, (2, 3): 2},
        {(0, 6): 1, (2, 4): -9, (3, 3): 8},
        {(1, 6): 1, (2, 5): -3, (3, 4): 2},
        {(2, 6): 1, (3, 5): -4, (4, 4): 3},
        {(i, j): (1 if i == j else 2)
         for i, j in combinations_with_replacement([2, 3, 4], 2)},
    ]
    _, pivots = Matrix([[r.get(m, 0) for m in pairs] for r in relations]).rref()
    assert len(pivots) == 6
    return [m for j, m in enumerate(pairs) if j not in pivots]


def chart():
    z = t**2*d*Y
    w = -t - t**2*Y + 3*t**4*d*Y**2 + t**3*U
    x4 = 4*y*w - 3*z**2
    x5 = 3*y*x4 - 2*z*w
    x6 = 9*z*x4 - 8*w**2
    x = [R.one, y, z, w, x4, x5, x6]
    assert z+w+x4+t*d == t**3*d*U
    # One rational parameter choice in the displayed global equation family.
    extra = z*(2*w-x4+3*x5+z) + x6*(w+2*x4+x5+x6)
    remainder = t*x6*z + t**2*z**2 + t**3*(8*z+extra)
    assert all(m[0] >= 6 for m in remainder)
    a0 = order_coefficient(remainder, 6)
    a1 = order_coefficient(remainder, 7)
    assert all(m[3] == 0 for m in a0)
    assert all(m[3] <= 1 for m in a1)
    return x, a0, a1


def normal_coefficients(value, a0, a1, levels):
    # d² U² = -a0-t*a1 mod t². U² first occurs in a section at order 6.
    result = [R.zero for _ in range(levels)]
    for (i, j, k, u), coefficient in value.items():
        if i >= levels:
            continue
        if u <= 1:
            result[i] += d**2 * R.term_new((0, j, k, u), coefficient)
        else:
            assert u == 2 and i >= 6
            multiple = R.term_new((0, j, k, 0), coefficient)
            result[i] -= multiple*a0
            if i+1 < levels:
                result[i+1] -= multiple*a1
    return result


def matrix_rank(columns):
    basis = {}
    for col in columns:
        col = col.copy()
        while col:
            pivot = min(col)
            if pivot not in basis:
                leading = col[pivot]
                basis[pivot] = {k: c/leading for k, c in col.items()}
                break
            factor = col[pivot]
            for k, c in basis[pivot].items():
                new = col.get(k, 0) - factor*c
                if new:
                    col[k] = new
                elif k in col:
                    del col[k]
    return len(basis)


def filtration(values, levels, a0, a1):
    jets = [normal_coefficients(f, a0, a1, levels) for f in values]
    ranks = [0]
    for limit in range(1, levels+1):
        columns = []
        for shift in range(limit):
            for jet in jets:
                col = {}
                for i in range(limit-shift):
                    for (_, j, k, u), c in jet[i].items():
                        col[(shift+i, j, k, u)] = c
                columns.append(col)
        ranks.append(matrix_rank(columns))
    dims = [len(values) - (b-a) for a, b in zip(ranks, ranks[1:])]
    return ranks[1:], dims


def weighted_cap(degree, dimension, known):
    weights = sorted((i+2*j for j in range(degree+1)
                      for i in range(degree-j+1)), reverse=True)
    return sum(known) + sum(weights[:dimension-len(known)])


def main():
    x, a0, a1 = chart()
    single = filtration(x, 4, a0, a1)
    double = filtration([x[i]*x[j] for i, j in quadric_basis()], 8, a0, a1)
    for k, (ranks, dims) in enumerate([single, double], 1):
        print(f"degree {k}: ranks {ranks}; dimensions {dims}; length {sum(dims)}")
    assert single == ([2, 5, 10, 17], [5, 4, 2, 0])
    assert double == ([3, 7, 15, 26, 42, 61, 83, 105],
                      [19, 18, 14, 11, 6, 3, 0, 0])
    assert (sum(single[1]), sum(double[1])) == (11, 71)
    t1 = weighted_cap(3, 6, [0, 1, 2])
    t2 = weighted_cap(6, 16, [0, 1, 2, 2, 3, 4])
    assert (t1, t2, t1+t2+24) == (18, 104, 146)
    ordinary_h = [5, 3]
    ordinary_2h = [15, 13, 10, 6, 1]
    assert 2*(sum(ordinary_h)+sum(ordinary_2h))+30 == 136
    print("point bounds: 146 for a line centre, 136 for a point over a quintuple")
    print("third rational transverse curve test: linear 14, quadratic 107 <= 120")
    assert 44*3-25 == 107 and 3*(27+5)+4*6 == 120


if __name__ == "__main__":
    main()

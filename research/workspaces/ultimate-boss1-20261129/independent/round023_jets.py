"""Exact third-stage V5 section maps and surface tests for independent round 023.

Run with Python and SymPy in the same folder as the frozen round022_lifts.py.
Every row of a section matrix records coefficients in free indeterminates.
"""

from itertools import combinations_with_replacement, product
from math import comb
from sympy import Matrix, Poly, sympify, symbols
from round021_interpolation import FRAME, dimension
from round022_lifts import R, t, y, Y, U, d, quadric_basis, matrix_rank, order_coefficient


def coeff_u(poly, power):
    return R.from_dict({(i, j, k, 0): c for (i, j, k, a), c in poly.items()
                        if a == power})


def ambient_chart():
    z = t**3*d*Y
    w = -t-t**3*Y+3*t**6*d*Y**2+t**4*U
    x4 = 4*y*w-3*z**2
    x5 = 3*y*x4-2*z*w
    x6 = 9*z*x4-8*w**2
    x = [R.one, y, z, w, x4, x5, x6]
    s = z+w+x4
    assert s+t*d == t**4*d*U
    return x, s


def cubic(x, s):
    z, w, x6 = x[2], x[3], x[6]
    return ((s+t*d)**2+t*x6*z+t**2*z**2+t**3*(8*z+x6*z)
            +t**2*x6*(x6-8*t*w))


def quadratic_reduction(equation, terms):
    assert all(m[0] >= 8 for m in equation)
    co = [order_coefficient(equation, 8+i) for i in range(terms)]
    assert all(m[3] <= 2 for part in co for m in part)
    a = [coeff_u(part, 2) for part in co]
    assert a[0] == d**2 and not coeff_u(co[0], 1)
    # If U² = sum r_i t^i, compute denom*r_i, whose coefficients are
    # polynomials of degree <= 1 in U. Divisions here are exact in Q[y,Y,U].
    denom = a[0]**terms
    red = []
    for i, part in enumerate(co):
        low = part-a[i]*U**2
        numerator = -denom*low
        for j in range(1, i+1):
            numerator -= a[j]*red[i-j]
        red.append(numerator.exquo(a[0]))
    return denom, red, coeff_u(co[0], 0)


def complete_maps(values, levels, denom, red):
    jets = []
    for value in values:
        jet = [R.zero for _ in range(levels)]
        for i in range(levels):
            term = order_coefficient(value, i)
            assert all(m[3] <= 2 for m in term)
            multiplier = coeff_u(term, 2)
            jet[i] += denom*(term-multiplier*U**2)
            if multiplier:
                assert i >= 8 and i+len(red) >= levels
                for j in range(levels-i):
                    jet[i+j] += multiplier*red[j]
        jets.append(jet)
    ranks = [0]
    for cut in range(1, levels+1):
        columns = []
        for shift in range(cut):
            for jet in jets:
                col = {(shift+i, j, k, u): c
                       for i in range(cut-shift)
                       for (_, j, k, u), c in jet[i].items()}
                columns.append(col)
        ranks.append(matrix_rank(columns))
    dims = [len(values)-b+a for a, b in zip(ranks, ranks[1:])]
    return ranks[1:], dims, sum(dims)


def fixed_jet_repair(x):
    omitted = {(0,4),(0,5),(0,6),(1,6),(2,6)}
    space = [ij for ij in combinations_with_replacement(range(7), 2) if ij not in omitted]
    models = [(k,i,j) for k in (1,2,3) for i,j in space]
    cols = [{m: int(v) for m,v in (t**k*x[i]*x[j]).items() if m[0] < 8}
            for k,i,j in models]
    keys = sorted(set(m for col in cols for m in col))
    mat = Matrix([[col.get(m, 0) for col in cols] for m in keys])
    ker = mat.nullspace()
    # At e_5, x_1, x_4, x_6 give the three projective tangent parameters.
    bad = {(1,5),(4,5),(5,5),(5,6)}
    assert all(vec[i] == 0 for vec in ker for i,(_,f,g) in enumerate(models)
               if (f,g) in bad)
    assert len(models) == 69 and len(ker) == 15
    return len(models)-len(ker), len(ker)


def point_tests():
    # r = first multiplicity, m,n are the next two strict multiplicities.
    flags = [(r,m,n,d1,d2) for r,m,n,d1,d2 in product(range(1,10), repeat=5)
             if r <= 4 and r+m <= 6 and r+m+n == 9
             and d1*m <= r and d2*n <= m]
    assert flags == [(3,3,3,1,1)]
    # Conics through the curvilinear cluster y=c*x²+O(x³) in an affine plane.
    a, c, h = symbols('a c h')
    cols = [1, a, c*a**2, a**2, c*a**3, c**2*a**4]
    mat = Matrix([[sympify(p).expand().coeff(a,i) for p in cols] for i in range(3)])
    assert mat.rank() == 3
    for entry in [c*a**2+h*a**3-c*a**2, a*(c*a**2+h*a**3),
                  (c*a**2+h*a**3)**2]:
        assert all(entry.expand().coeff(a,j) == 0 for j in range(3))
    # A nonzero curvature can be scaled to one. Impose all 18 weighted
    # surface jets, then apply the inverse quadratic map to each actual
    # sextic in the kernel. Its image is the full ten-dimensional cubic space.
    u, v = symbols('u v')
    monomials = [(i,j) for i in range(7) for j in range(7-i)]
    sexjets = [Poly(a**i*(h+a**2)**j, a, h) for i,j in monomials]
    keys = sorted({key for f in sexjets for key in f.monoms()
                   if key[0]+3*key[1] < 9})
    constraints = Matrix([[f.coeff_monomial(key) for f in sexjets] for key in keys])
    kernel = constraints.nullspace()
    image = [Poly(sum(coeff*u**i*(v+u**2)**(6-i-j)
                      for coeff,(i,j) in zip(col, monomials)), u, v) for col in kernel]
    rows = sorted({key for f in image for key in f.monoms()})
    assert len(keys) == constraints.rank() == 18 and len(kernel) == 10
    assert max(sum(key) for key in rows) == 3
    assert Matrix([[f.coeff_monomial(key) for f in image] for key in rows]).rank() == 10
    ordinary = []
    for p in [(2,3), (2,0)]:
        entries = []
        for k in (1,2):
            dims = [dimension(3*k, FRAME+[p], [k]*4+[j]) for j in range(3*k+2)]
            gr = [a-b for a,b in zip(dims, dims[1:])]
            cap = sum(3*j*n-comb(n,2) for j,n in enumerate(gr))
            entries.append((dims, cap))
        ordinary.append(entries)
    assert [[m[1] for m in pair] for pair in ordinary] == [[20,115],[25,133]]
    assert [36+sum(m[1] for m in pair) for pair in ordinary] == [171,194]
    assert 44*5-25 == 195 and 44*3-25 == 107
    flag6 = [(r,s,m,d1) for r,s,m,d1 in product(range(1,5), repeat=4)
             if s <= r and d1*m <= s and r+s+m == 11]
    flag7 = [(r,s,m,n) for r,s,m,n in product(range(1,5), repeat=4)
             if r >= s >= m >= n and r+s+m <= 10 and r+s+m+n == 13]
    assert flag6 == [(4,4,3,1)] and flag7 == [(4,3,3,3)]
    return flags, ordinary, flag6, flag7


def main():
    x, s = ambient_chart()
    denom, red, constant = quadratic_reduction(cubic(x, s), 4)
    print('order-eight constant in the scaled equation:', constant)
    linear = complete_maps(x, 6, denom, red)
    quadratic = complete_maps([x[i]*x[j] for i,j in quadric_basis()],
                              12, denom, red)
    for k, row in enumerate([linear, quadratic], 1):
        print(f'degree {k} ranks, dimensions, length:', row)
    assert coeff_u(constant, 0) == constant
    assert constant.exquo(Y).evaluate(Y, 0) != 0
    assert linear == ([2,5,8,13,20,27], [5,4,4,2,0,0], 15)
    assert quadratic == ([3,7,12,20,31,44,60,79,100,122,144,166],
                         [19,18,17,14,11,9,6,3,1,0,0,0], 98)
    print('rank and kernel dimension for all fixed-jet cubic repairs:', fixed_jet_repair(x))
    print('point flag, surface dimensions and caps, discrepancy 6 and 7 flags:', point_tests())


if __name__ == '__main__':
    main()

"""Exact coefficient spaces, two section lattices and volume checks for round 028.

Run with python -B. All linear algebra is over Q. The two late t-cuts use
the unchanged sparse elimination in the pinned, own-line round026 checker.
"""

from itertools import combinations_with_replacement
from math import comb

import sympy as sp

from round026_coupled import P, U, all_matrix_rows, slice_t, split_u, t, trunc, v, w


def hyperplanes(a, x, y):
    f = 4*a*y - 3*x**2
    return [1, a, x, y, f, 3*a*f - 2*x*y, 9*x*f - 8*y**2]


# Five omitted columns can each be eliminated with a nonzero scalar pivot
# in the original, homogeneous hull equations, in this order.
OMITTED = {(2, 2), (2, 3), (2, 4), (3, 4), (2, 6)}
PAIRS = [pair for pair in combinations_with_replacement(range(7), 2)
         if pair not in OMITTED]
EVEN = [(0, 0), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6), (3, 3),
        (2, 5), (3, 5), (4, 4), (3, 6), (4, 5), (4, 6), (5, 5),
        (5, 6), (6, 6)]
ODD = [(0, 1), (1, 2), (1, 3), (1, 4), (1, 5), (1, 6)]
assert set(EVEN+ODD+[(1, 1)]) == set(PAIRS)


def coefficient_spaces():
    a, x, y, z = sp.symbols('a x y z')
    coords = hyperplanes(a, x, y)
    quadrics = [sp.Poly(coords[i]*coords[j], a, x, y) for i, j in PAIRS]
    monomials = sorted(set(m for q in quadrics for m, _ in q.terms()))
    jet_matrix = sp.Matrix([[q.coeff_monomial(m) for q in quadrics]
                            for m in monomials])
    assert jet_matrix.rank() == 23
    systems = []
    restrictions = []
    for j in range(1, 4):
        degree = 5-j
        low = jet_matrix[[i for i, m in enumerate(monomials) if sum(m) < degree], :]
        kernel = low.nullspace()
        assert len(kernel) == (6, 13, 19)[j-1]
        for vector in kernel:
            expression = sum(c*q.as_expr() for c, q in zip(vector, quadrics))
            q = sp.Poly(expression, a, x, y)
            def layer(n, y_degree):
                return sp.Poly(sum(c*(-1)**i*z**h for (i, h, k), c in q.terms()
                                   if i+h+k == n and k == y_degree), z)
            restrictions.append((layer(degree, 0), layer(degree, 1),
                                 layer(degree+1, 0)))
            systems.append((j, vector))
    def matrix(blocks):
        return sp.Matrix([[parts[block].nth(h) for parts in restrictions]
                          for block, h in blocks])
    first = [(0, h) for h in range(5)]
    linear_y = [(1, h) for h in range(4)]
    second = [(2, h) for h in range(6)]
    assert [matrix(rows).rank() for rows in
            (first, first+linear_y, first+linear_y+second)] == [5, 9, 13]
    assert matrix(first+linear_y+[(2, h) for h in (2, 3, 4)]).rank() == 12
    assert matrix([(2, 0), (2, 1)]) == sp.zeros(2, 38)
    return systems


def cubic_chart(beta, systems, cutoff=11, z0=0, normal4=0):
    # All global G_j have the shared normal arc a=-t+t^5 U and two free residues.
    x = [P.one]+hyperplanes(-t+normal4*t**4+t**5*U, z0*t+t**2*v, beta*t**2+t**3*w)[1:]
    products = [x[i]*x[j] for i, j in PAIRS]
    base = x[6]**2+t*(x[1]+t)**2
    columns = []
    for j, vector in systems:
        entries = [(index, P.domain.convert(c)) for index, c in enumerate(vector) if c]
        columns.append(t**j * sum((c*products[index] for index, c in entries), P.zero))
    rows = sorted(set().union(*(trunc(f, cutoff).keys() for f in columns+[base])))
    matrix = sp.Matrix([[f.get(m, 0) for f in columns] for m in rows])
    rhs = sp.Matrix([-base.get(m, 0) for m in rows])
    return x, base, columns, matrix, rhs


def translation_certificate(systems):
    a, x, y, beta, d = sp.symbols('a x y beta d')
    raw = hyperplanes(a, x, y)
    products = [sp.Poly(raw[i]*raw[j], a, x, y) for i, j in PAIRS]
    # A row is (power of t, power of the free T, power of the free W).
    functional = {(5, 0, 0): 6*d, (8, 0, 0): 3, (8, 1, 0): 12,
                  (9, 0, 1): -2*beta, (9, 1, 1): -6*beta,
                  (9, 3, 0): -8*beta, (10, 0, 2): beta**2,
                  (10, 3, 1): 8*beta**2}
    def evaluate(q, base_power):
        result = 0
        for (i, h, k), c in q.terms():
            for (order, Tpower, Wpower), multiplier in functional.items():
                if h != Tpower or Wpower > k:
                    continue
                margin = order-(base_power+i+2*h+2*k+Wpower)
                if margin < 0 or margin % 3 or margin//3 > i:
                    continue
                p = margin//3
                result += (multiplier*c*comb(i, p)*(-1)**(i-p)*d**p
                           * comb(k, Wpower)*beta**(k-Wpower))
        return sp.expand(result)
    values = {j: [evaluate(q, j) for q in products] for j in (1, 2, 3)}
    for j, vector in systems:
        assert sp.expand(sum(c*v for c, v in zip(vector, values[j]))) == 0
    # t(a+t)^2 = d^2 t^9 on this even slice; the functional omits that row.
    assert evaluate(sp.Poly(raw[6]**2, a, x, y), 0) == 64*beta**4
    _, _, _, matrix, rhs = cubic_chart(0, systems)
    assert rhs == sp.zeros(matrix.rows, 1) and matrix.rank() == 17
    print('translated-point certificate gives 64 beta^4 for every d; upright kernel dimension 21')


def first_lattices():
    orders = {0:0, 1:5, 2:2, 3:3, 4:4, 5:5, 6:6}
    linear = tuple(sorted(orders.values()))
    quadratic = tuple(sorted(orders[i]+orders[j]-int((i,j)==(6,6))
                             for i,j in EVEN+ODD))
    assert sum(linear) == 25 and sum(quadratic) == 159
    T, W, D = sp.symbols('T W D')
    init = [1,D,T,W,-3*T**2,-2*T*W,-8*W**2-27*T**3]
    polys = [sp.Poly(init[i]*init[j], T,W,D) for i,j in EVEN+ODD]
    monoms = sorted(set().union(*(p.monoms() for p in polys)))
    assert sp.Matrix([[p.coeff_monomial(m) for p in polys] for m in monoms]).rank()==22
    return linear, quadratic


def matrices_and_example():
    x = [P.one]+hyperplanes(-t+t**5*U, t**2*v, t**3*w)[1:]
    a, X, Y, f, h, s = x[1:]
    # A single nonzero global normal displacement, also used for every product.
    equation = s**2+t*(a+t+t*f)**2+t*f*s+t**2*f*h+t**3*X*s
    limit = 12
    start = 10  # first appearance of U^2 in an original section (a+t)^2
    leading = slice_t(equation,11)
    p4,p5,p6 = -4*w-3*v**2, 12*w+9*v**2-2*v*w, -36*v*w-27*v**3-8*w**2
    assert leading == (U+p4)**2+p4*p6+p4*p5+v*p6
    assert (-(p4*p6+p4*p5+v*p6)).degree(w) == 3
    # Normalize Q/t^11 as a polynomial in U up to the final section cut.
    layers = [slice_t(equation,11+j) for j in range(limit-start)]
    assert split_u(layers[0], 2) == P.one and any(layers[1:])
    reductions = []
    for i, layer in enumerate(layers):
        assert all(m[3] <= 2 for m in layer)
        row = -(layer-split_u(layer,2)*U**2)
        for j in range(1,i+1):
            row -= split_u(layers[j],2)*reductions[i-j]
        reductions.append(row)
    assert reductions[1] and min(m[0] for m in equation) == 11
    linear, quadratic = first_lattices()
    products = [x[i]*x[j] for i,j in PAIRS if (i,j)!=(6,6)]
    assert all_matrix_rows(x, 7, start, reductions) == (linear, 25)
    assert all_matrix_rows(products, limit, start, reductions) == (quadratic, 159)
    print('actual full 7/22 orders and sums:', linear,25,quadratic,159)
    print('primitive shifted cubic: leading normal shift P4; nonzero higher reduction; cubic nonsquare')


def competing_checks():
    # The proof gives the inequalities for all k and l. This finite enumeration
    # independently checks the standard-monomial bounds including both endpoints.
    small = [(i,a,b) for i in range(7) for a in range(7) for b in range(4)
             if i+a+2*b <= 6 and i+b >= 2]
    for k in range(1,51):
        for l in range(1,k+1):
            assert max(i+k*a+(k+l)*b for i,a,b in small) <= 4*k+2*l
            if l>=2:
                assert max(i+k*a+(k+l-1)*b+a//2 for i,a,b in small) <= 4*k+2*l
    def volume(A,m,r,e):
        return sp.Rational(e*(2*A+m-r),2)-1
    assert [volume(A,1,r,2) for A,r in [(1,0),(2,2),(3,4)]] == [2,2,2]
    assert [volume(4,1,r,e) for r,e in [(7,1),(8,2)]] == [0,0]
    assert volume(3,2,4,1) == 1
    print('closed competitor (1,1,2), all low terms through k=50; generic and ancestor volumes 2,2,2')


def swapped_normal():
    # A distinct primitive cubic in the same singular hyperplane.
    x = [P.one]+hyperplanes(t*v,-t+t**3*U,t**2*w)[1:]
    a,X,Y,f,h,s = x[1:]
    eq = s**2+t*(X+t)**2+9*t*f*s+t*s**2
    assert min(m[0] for m in eq) == 7
    assert slice_t(eq,7) == U**2-216*w**2+729
    assert sp.discriminant(216*sp.Symbol('W')**2-729,sp.Symbol('W')) != 0
    selected = [P.one,a,Y,X+t,f+3*t**2,h+9*t**2*a-2*t*Y,s+9*t*f]
    weights = tuple(min(m[0] for m in q) for q in selected)
    assert weights == (0,1,2,3,3,4,4)
    initial = [slice_t(q,order) for q,order in zip(selected,weights)]
    powers = sorted(set().union(*(q.keys() for q in initial)))
    assert sp.Matrix([[q.get(m,0) for m in powers] for q in initial]).rank()==7
    print('swapped-normal primitive cubic: generic E nonsquare 216 W^2-729; linear length',sum(weights))


if __name__ == '__main__':
    families = coefficient_spaces()
    print('complete jet kernels 6, 13, 19; successive restriction ranks 5, 9, 12, 13')
    translation_certificate(families)
    matrices_and_example()
    competing_checks()
    swapped_normal()

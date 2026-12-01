"""Exact calculations for the swapped-normal cubic on the split V5.

Run with python -B. The polynomial ring and elementary-divisor elimination
are reused from the completed independent round 026. All coefficients are
rational. No sampled matrix is used to classify the coefficient family.
"""

from itertools import combinations_with_replacement

import sympy as sp

from round026_coupled import P, U, all_matrix_rows, slice_t, split_u, t, trunc, v, w


def hyperplanes(a, x, y):
    f = 4*a*y - 3*x**2
    return [P.one, a, x, y, f, 3*a*f-2*x*y, 9*x*f-8*y**2]


def tag(i, j):
    return f'{i}{j}'


ALL = [tag(i, j) for i, j in combinations_with_replacement(range(7), 2)]
OLD = [ij for ij in ALL if ij not in ('22', '23', '24', '34', '26')]
B4 = '44 45 46 55 56 66'.split()
B3 = B4 + '14 15 16 25 k 35 36'.split()
B2 = [ij for ij in OLD if ij not in ('00', '01', '02', '03')]
TAGS = [(j, ij) for j, system in enumerate((B4, B3, B2), 1) for ij in system]


def products(x):
    result = {ij: x[int(ij[0])]*x[int(ij[1])] for ij in ALL}
    result['k'] = result['33']+result['06']/8
    return result


def matrix(polys, keys=None):
    if keys is None:
        keys = sorted(set().union(*(q.keys() for q in polys)))
    return sp.Matrix([[f.get(m, 0) for f in polys] for m in keys])


def combine(coefficients, polys):
    return sum((P.domain.convert(c)*f for c, f in zip(coefficients, polys) if c), P.zero)


def systems():
    # v,w,U stand here only for the three affine hull variables a,x,y.
    x = hyperplanes(v, w, U)
    prods = products(x)
    all_columns = [prods[key] for key in OLD]
    assert matrix(all_columns).rank() == 23
    for d, basis in ((4, B4), (3, B3), (2, B2)):
        cut = sorted(set(m for f in all_columns for m in f if sum(m) < d))
        assert 23-matrix(all_columns, cut).rank() == len(basis)
        actual = [prods[key] for key in basis]
        assert all(min(map(sum, f.keys())) >= d for f in actual)
        assert matrix(actual).rank() == len(basis)
    return [prods[key] for _, key in TAGS]


def critical_maps(polys):
    # The rows give -P, -C, the variable part of -B, and E_2,N at N=Y=0.
    def restriction(q, deg, y_power, deriv=False):
        return sum((c*(-1)**(x-int(deriv))*(x if deriv else 1)*v**a
                    for (_, a, x, y), c in q.items()
                    if a+x+y == deg and y == y_power and (not deriv or x)), P.zero)

    blocks = []
    for dg, y, derivative in [(0, 0, False), (0, 1, False), (1, 0, False),
                               (0, 0, True)]:
        images = [restriction(q, 5-j+dg, y, derivative)
                  for (j, _), q in zip(TAGS, polys)]
        assert all(f.degree(v) <= 2 for f in images)
        blocks.append(matrix(images, [(0, a, 0, 0) for a in range(3)]))
    mat = sp.Matrix.vstack(*blocks)
    assert [mat[:i, :].rank() for i in (3, 6, 9, 12)] == [3, 6, 9, 10]
    kernel = mat[:9, :].nullspace()
    assert len(kernel) == 29
    assert mat[10:12, :]*sp.Matrix.hstack(*kernel) == sp.zeros(2, 29)
    return mat[:9, :], kernel


def small_chart(mat, kernel):
    x = hyperplanes(t*v, -t+t**3*U, t**2*w)
    prods = products(x)
    cols = [t**j*prods[key] for j, key in TAGS]
    base = x[6]**2+t*(x[2]+t)**2
    keys = sorted(set(m for q in cols+[base] for m in q if m[0] < 7))
    cuts = matrix(cols, keys)
    assert cuts.rank() == 9 and sp.Matrix.vstack(cuts, mat).rank() == 9
    q0 = base+9*t*prods['46']
    assert not trunc(q0, 7) and slice_t(q0, 7) == U**2-216*w**2
    layers = [slice_t(q, 7) for q in cols]
    images = [combine(coeffs, layers) for coeffs in kernel]
    allowed = [(0, a, b, 0) for a in range(3) for b in range(3)]+[(0, 0, 0, 1)]
    assert set().union(*(im.keys() for im in images)) == set(allowed)
    leading_map = matrix(images, allowed)
    pivots = (0, 1, 2, 3, 9, 10, 11, 12, 15, 16)
    assert leading_map[:, pivots].det() == -396718580736
    # Translation by arbitrary constants preserves the entire (2,2) system.
    # The sole translated monomial of ordinary degree at least four is A^2 W^2.
    assert [(a, b) for a in range(3) for b in range(3) if a+b >= 4] == [(2, 2)]
    print('complete kernels 6,13,19; three cumulative ranks 3,6,9; '
          '29-dimensional affine locus, full rank 10 on U and bidegree (2,2)')


def series_test():
    # Independent formal stationary-value check through b_7, with nonzero
    # quadratic and cubic corrections. The text proves the formula to all
    # required orders for arbitrary polynomial coefficients.
    import sympy.polys.rings as rings
    R, T = rings.ring('T', sp.QQ)
    cut = 9

    def chop(q):
        return R.from_dict({m: c for m, c in q.items() if m[0] < cut})

    def inv(q):
        r = R.one
        for _ in range(cut):
            r = chop(1+(1-q)*r)
        return r

    p = T**2-3*T**3+5*T**4
    c = 1-2*T**2+T**3-3*T**4
    d = 6*T**2-4*T**3
    g = T+7*T**2-5*T**3+2*T**5-T**6
    e = 3*T**2
    N = R.zero
    for _ in range(cut):
        N = chop(-(p+2*(c-1)*N+3*d*N**2+4*e*N**3)/2)
    value = chop(g+p*N+c*N**2+d*N**3+e*N**4)
    assert value == chop(g-p**2*inv(c)/4-d*p**3*inv(c)**3/8)
    assert chop(d*p**3)


def line_conic():
    x = hyperplanes(v, t*(U-1), t*w)
    prods = products(x)
    cols = [t**j*prods[key] for j, key in TAGS]
    base = x[6]**2+t*(x[2]+t)**2
    assert slice_t(base, 3) == U**2
    assert not any(trunc(col, 3) for col in cols+[base])
    leading = [slice_t(col, 3) for col in cols]
    nonzero = {key: poly for key, poly in zip(TAGS, leading) if poly}
    assert nonzero == {
        (1, '44'): 16*v**2*w**2, (1, '45'): 48*v**3*w**2,
        (1, '55'): 144*v**4*w**2, (2, '14'): 4*v**2*w,
        (2, '15'): 12*v**3*w, (3, '11'): v**2}
    quartic = (0, 0, 4, 0)
    assert slice_t(base, 4).get(quartic) == 64
    assert all(not any(m[0] == 0 and m[2] >= 4 and m[3] == 0
                       for m in slice_t(col, 4)) for col in cols)
    print('original singular-line transverse conic: 6 independent parameters; '
          'double-line correction has fixed leading Y^4 coefficient 64')


def check_basis(even, odd, missing):
    # A minor modulo t is enough here because the transformed hyperplanes
    # specialize to the original ones and all five quadrics have unit pivots.
    selected = list(even)+list(odd)+['22']
    assert len(selected) == len(set(selected)) == 23
    assert set(ALL)-set(selected) == set(missing)
    prods = products(hyperplanes(v, w, U))
    assert matrix([prods[key] for key in selected]).rank() == 23


def uniform_products():
    w_small = [0, 1, 3, 2, 3, 4, 4]
    small_even = '00 01 03 04 05 06 11 15 16 44 36 45 46 55 56 66'.split()
    small_odd = '02 12 23 24 25 26'.split()
    check_basis(small_even, small_odd, '13 14 33 34 35'.split())
    inits = [P.one, v, U, w, 4*v*w, 12*v**2*w, -8*w**2]
    p = products(inits)
    assert matrix([p[key] for key in small_even+small_odd]).rank() == 22
    w_large = [0, 0, 1, 1, 1, 1, 2]
    by_weight = ['00 01 11', '02 12 03 04 05 15',
                 '23 24 25 33 34 44 45 55', '26 36 46 56', '66']
    big_order = ' '.join(by_weight).split()
    check_basis(big_order, [], '06 13 14 16 35'.split())

    def orders(weights, keys):
        return tuple(sorted(weights[int(i)]+weights[int(j)]-int(i+j == '66')
                            for i, j in keys))

    small = tuple(sorted(w_small)), orders(w_small, small_even+small_odd)
    big = tuple(sorted(w_large)), orders(w_large, big_order)
    assert [sum(row) for row in small] == [17, 107]
    assert [sum(row) for row in big] == [6, 37]
    return small, big


def shifted_down(q, degree):
    assert all(m[0] >= degree for m in q)
    return P.from_dict({(i-degree, a, b, n): c for (i, a, b, n), c in q.items()})


def reduce_section(f, eq, cut):
    """Integral Weierstrass division in the common original equation at every t-layer."""
    out = trunc(f, cut)
    initial = slice_t(eq, 0)
    assert split_u(initial, 2) == P.one and initial.degree(U) == 2
    for i in range(cut):
        layer = slice_t(out, i)
        while layer and layer.degree(U) >= 2:
            k = layer.degree(U)
            out -= trunc(t**i*split_u(layer, k)*U**(k-2)*eq, cut)
            layer = slice_t(out, i)
    assert not out or out.degree(U) < 2
    return out


def actual_matrices(small, expected):
    if small:
        x = hyperplanes(t*v, -t+t**3*U, t**2*w)
    else:
        x = hyperplanes(v, t*(U-1), t*w)
    _, a, X, Y, f, h, s = x
    J = f**2+2*h**2+s**2
    if small:
        eq = s**2+t*(X+t+t*f)**2+9*t*f*s+t*s**2+t**3*(a*h+J)
        power, cuts = 7, (5, 9)
        assert slice_t(eq, power) == (U-3)**2-216*w**2+738+2*v*w-9*v**2
        # The quadratic in W has two geometric roots over Q(v)^alg.
        assert (2*v)**2-4*(-216)*(738-9*v**2) != P.zero
    else:
        eq = s**2+t*(X+t)**2+t**2*a*f+t**3*(a*h+J)
        power, cuts = 3, (3, 4)
        assert slice_t(eq, power) == U**2+4*v**2*w
    eq = shifted_down(eq, power)
    columns = products(x)
    sections = [x, [columns[key] for key in OLD if key != '66']]
    output = []
    for cols, cut, required in zip(sections, cuts, expected):
        reduced = [reduce_section(f, eq, cut) for f in cols]
        orders, total = all_matrix_rows(reduced, cut, cut, [])
        assert orders == required
        output.append((orders, total))
    assert slice_t(eq, 1) and any(reduce_section(f, eq, cuts[1]) != trunc(f, cuts[1])
                                  for f in sections[1])
    print(('point exceptional line' if small else 'original singular line'),
          'actual complete 7/22 elementary orders:', output)


def mixed_normal_attempt():
    # First concrete flag after changing the normal from x to x+a.
    x = hyperplanes(-t-t**2*v+t**5*U, t**2*v, t**3*w)
    _, a, X, Y, f, h, s = x
    eq = s**2+t*(X+a+t+t*f)**2+t*f*s+t**2*f*h+t**3*X*s
    eq = shifted_down(eq, 11)
    F = -4*w-3*v**2
    H = -3*F-2*v*w
    S = 9*v*F-8*w**2
    assert slice_t(eq, 0) == (U+F)**2+F*S+F*H+v*S
    assert (F*S+F*H+v*S).degree(w) == 3
    columns = products(x)
    output = []
    for cols, cut in ((x, 7), ([columns[key] for key in OLD if key != '66'], 12)):
        reduced = [reduce_section(f, eq, cut) for f in cols]
        output.append(all_matrix_rows(reduced, cut, cut, []))
    assert [pack[1] for pack in output] == [25, 159]
    print('mixed x+a normal, concrete closed flag with nonzero critical displacement:', output)


def main():
    polys = systems()
    mat, kernel = critical_maps(polys)
    small_chart(mat, kernel)
    series_test()
    line_conic()
    small, big = uniform_products()
    actual_matrices(True, small)
    actual_matrices(False, big)
    mixed_normal_attempt()


if __name__ == '__main__':
    main()

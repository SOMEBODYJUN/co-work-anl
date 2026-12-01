"""Exact products and complete coupled V5 section maps for independent round 026.

Run with Python 3 and SymPy. The global cubic used for the matrix check has
singular generic fibre. The exclusions are the uniform inequalities in the text.
"""

from collections import Counter
from itertools import combinations, combinations_with_replacement
from sympy import Matrix, QQ, gcd, hessian, symbols
from sympy.polys.rings import ring


def anchors(m):
    counts = ((2, 3, 1), (1,)) if m == 1 else ((3, 4, 5, 3, 1), (2, 3, 1))
    return [(a, b, o) for o, layer in enumerate(counts)
            for b, size in enumerate(layer) for a in range(size)]


def weight(k, key):
    a, b, o = key
    return k*a + (2*k+1)*b + (3*k+2)*o


def multiplication_check(k):
    linear = set(anchors(1))
    quadratic = set(anchors(2))
    limit = max(weight(k, p) for p in linear)
    for a in range(limit//k+1):
        for b in range(limit//(2*k+1)+1):
            for o in range(2):
                p = a, b, o
                if p not in linear and weight(k, p) < limit:
                    assert b == o == 0 and a >= 2
                    assert (a+1, 0, 0) not in quadratic
                    assert weight(k, p)-limit + (3*k+2)-k >= 0
    caps = [sorted(weight(k, p) for p in anchors(m)) for m in (1, 2)]
    assert sum(caps[0]) == 17*k+7 and sum(caps[1]) == 108*k+44
    return caps


def product_orders(points):
    sums = {}
    for (a, n, e), (b, m, f) in combinations_with_replacement(points, 2):
        key = a+b, n+m
        sums[key] = min(sums.get(key, e+f), e+f)
    return sorted(sums.values())


def low_linear_possibilities(k):
    """Enumerate every possible residue pivot and its cost at length 14k+7."""
    target = 14*k+7
    largest = 3*k+3  # the first six smallest costs sum 11k+4
    pool = []
    for a in range(largest//k+1):
        for b in range(largest//(2*k+1)+1):
            for o in range(2):
                cost = weight(k, (a, b, o)) + int(b == o == 0 and a > 1)
                if cost <= largest:
                    pool.append((a, 2*b+3*o, cost))
    full = []
    for seven in combinations(pool, 7):
        slack = target-sum(p[2] for p in seven)
        if slack not in (0, 1):
            continue
        assert (0, 0, 0) in seven and (1, 0, k) in seven
        delays = [None] if not slack else [i for i, p in enumerate(seven)
                                             if p[:2] not in ((0, 0), (1, 0))]
        for delayed in delays:
            pts = [(a, n, c+int(i == delayed)) for i, (a, n, c) in enumerate(seven)]
            ordered = product_orders(pts)
            full.append((tuple(sorted(pts)), tuple(ordered)))
    return full


def pencil_check():
    # The four ratios of hyperplanes divided by E give the (1,1) quadric.
    y, z, u = symbols('y z u')
    A, B, C, J = X = symbols('A B C J')
    d = 1+4*y
    h = (-z+3*z**2)/d
    f4 = 4*y*h-3*z**2
    f5 = 3*y*f4-2*z*h
    f6 = 9*z*f4-8*h**2
    coords = [(-h*d**2/z).cancel(), ((z+h)*d**2/(4*z)).cancel(),
              (-f5*d**2/(12*z)).cancel(), (f6*d**2/z).cancel()]
    frame = dict(zip(X, coords))
    quad = -12*A*C + A*J/4 + 12*B**2 + B*J
    r = B*C + C**2 + A*J + J**2
    assert quad.subs(frame).expand() == 0
    assert (r.subs(frame).subs(z, 0)-y**3*(1+y)*d**2).expand() == 0
    disc = (16*hessian(quad+u*r, X).det()).expand()
    assert disc == 16*u**4-760*u**3+u**2-110544*u+2304
    assert gcd(disc, disc.diff(u)) == 1
    assert hessian(r, X).det() != 0
    assert all((144*y**2+36*y+8).subs(y, i) != 0 for i in (0, -1))
    return disc


def competing_checks():
    # All low monomials are enumerated; the proof gives the symbolic bounds.
    for k in range(2, 31):
        for i in range(9):
            for a in range(9):
                for b in range(3):
                    if i+b >= 2 and i+a+3*b <= 8:
                        order = i+k*a+(2*k+1)*b
                        assert order == k*(i+a+3*b)-(k-1)*(i+b)
                        assert order <= 6*k+2
        for l in range(1, k+1):
            for i in range(7):
                for b in range(4):
                    for m in range(4):
                        for parity in range(2):
                            low = i+2*b+2*m+parity
                            if low > 6 or i+b < 2:
                                continue
                            regular = i+k*(2*m+parity)+(k+l)*b
                            assert regular <= 4*k+2*l
                            if l >= 2:
                                mixed = i+(k+l-1)*b+(2*k+1)*m+k*parity
                                by_b = (4*k+4, 4*k+l+1, 4*k+2*l-1, 3*(k+l-1))
                                assert mixed <= by_b[b] <= 4*k+2*l
    x, y = symbols('x y')
    nodal = (1+x**2)*y**2+x**2*y-x**2
    assert nodal.subs(y, x).factor() == x**3*(x+1)
    assert (x**4+4*x**2*(1+x**2)).factor() == x**2*(5*x**2+4)
    k = 12
    d = 2*k+2
    l1 = 8*k+4+d
    expected = 44*(1+l1//7)-25
    capacity = 45*k+21+8*k+4+6*d
    assert (l1, expected, capacity) == (126, 811, 817)
    print('competitors verified on all low monomials for k=2,...,30; nodal residual', nodal)
    print('separate cuspidal doubled-anticanonical target', k, d, 2*d-1, l1, expected, capacity)


P, t, v, w, U = ring('t,v,w,U', QQ)


def trunc(f, cut):
    return P.from_dict({m: c for m, c in f.items() if m[0] < cut})


def slice_t(f, e):
    return P.from_dict({(0, a, b, o): c for (i, a, b, o), c in f.items() if i == e})


def split_u(f, o):
    return P.from_dict({(i, a, b, 0): c for (i, a, b, j), c in f.items() if j == o})


def global_fixture(k):
    """All columns share exactly these seven global V5 sections and this cubic."""
    q, d = 2*k+1, 3*k+2
    cut = 4*q+1
    # Sufficient for both the sections and all needed coefficients of Q/t^(2d).
    inv = P.one
    y, z = t**k*v, t**q*w
    for j in range(1, (cut-1)//k+1):
        inv += (-4*y)**j
    h = trunc((t**d*U-z+3*z**2)*inv, cut)
    f4 = trunc(4*y*h-3*z**2, cut)
    f5 = trunc(3*y*f4-2*z*h, cut)
    f6 = trunc(9*z*f4-8*h**2, cut)
    x = [P.one, y, z, h, f4, f5, f6]
    s = trunc(z+h+f4, cut)
    assert s == t**d*U
    A, B, C, J = -h, (z+h)/4, -f5/12, f6
    r = trunc(B*C+C**2+A*J+J**2, cut)
    equation = trunc(s**2+t*r+t**2*C**2+t**3*B**2, cut)
    assert min(m[0] for m in equation) == 2*d
    # Weierstrass reduction of U^2 to an affine-linear series. Terms with
    # three U factors start too late in both the equation and every section.
    layers = [slice_t(equation, e) for e in range(2*d, cut)]
    assert all(m[3] <= 2 for f in layers for m in f)
    assert split_u(layers[0], 2) == P.one and not split_u(layers[0], 1)
    leading = -split_u(layers[0], 0)
    assert split_u(leading, 0) == leading and leading.degree(w) == 3
    reduction = []
    for i, layer in enumerate(layers):
        term = -(layer-split_u(layer, 2)*U**2)
        for j in range(1, i+1):
            term -= split_u(layers[j], 2)*reduction[i-j]
        reduction.append(term)
    return x, cut, 2*d, reduction


def quadratic_pairs():
    pairs = list(combinations_with_replacement(range(7), 2))
    relations = [{(0,4):1, (1,3):-4, (2,2):3}, {(0,5):1, (1,4):-3, (2,3):2},
                 {(0,6):1, (2,4):-9, (3,3):8}, {(1,6):1, (2,5):-3, (3,4):2},
                 {(2,6):1, (3,5):-4, (4,4):3},
                 {(a,b): 1 if a == b else 2 for a,b in combinations_with_replacement((2,3,4),2)}]
    pivots = Matrix([[r.get(p, 0) for p in pairs] for r in relations]).rref()[1]
    assert len(pivots) == 6
    return [p for i, p in enumerate(pairs) if i not in pivots]


def all_matrix_rows(sections, cut, start, reduction):
    echelon = {}
    for section in sections:
        section = trunc(section, cut)
        assert all(m[3] <= 2 for m in section)
        reduced = section - split_u(section, 2)*U**2
        for (e, a, b, _), coeff in split_u(section, 2).items():
            assert e >= start
            for j in range(cut-e):
                reduced += coeff*t**(e+j)*v**a*w**b*reduction[j]
        for shift in range(cut):
            col = {(i+shift, a, b, o): c for (i, a, b, o), c in reduced.items()
                   if i+shift < cut}
            while col:
                lead = min(col)
                coefficient = col[lead]
                if lead not in echelon:
                    echelon[lead] = {m: c/coefficient for m, c in col.items()}
                    break
                for m, c in echelon[lead].items():
                    new = col.get(m, 0)-coefficient*c
                    if new:
                        col[m] = new
                    else:
                        col.pop(m, None)
    graded = Counter(i for i, _, _, _ in echelon)
    dims = [len(sections)-graded[i] for i in range(cut)]
    assert dims[-1] == 0 and all(a >= b for a, b in zip(dims, dims[1:]))
    exps = tuple(sorted(sum(d > j for d in dims) for j in range(len(sections))))
    return exps, sum(dims)


def main():
    print('residual curve quadric pencil discriminant:', pencil_check())
    competing_checks()
    for k in (1, 2, 3, 4, 5, 6):
        caps = multiplication_check(k)
        print('anchor determinants', k, [sum(c) for c in caps])
        if k >= 2:
            full = low_linear_possibilities(k)
            odd = sorted(sum(costs) for pts, costs in full if any(n == 3 for a, n, e in pts))
            missing = [pts for pts, _ in full if all(n != 3 for a, n, e in pts)]
            assert len(odd) == 5 and len(missing) == (2 if k == 2 else 0)
            assert all(len(costs)==22 for pts, costs in full if any(n==3 for _, n, _ in pts))
            assert odd == [91*k+c for c in (41, 44, 45, 45, 47)]
            print('low-length product totals', k, odd, 'even-only flags', len(missing),
                  'required', 88*k+63)
    for k in (1, 2):
        x, cut, start, red = global_fixture(k)
        columns = [trunc(x[a]*x[b], cut) for a, b in quadratic_pairs()]
        results = [all_matrix_rows(x, 2*(2*k+1)+1, start, red),
                   all_matrix_rows(columns, cut, start, red)]
        print('global cubic', k, 'leading U^2', red[0], 'complete elementary orders', results,
              'higher normal relation nonzero', any(r for r in red[1:]))
        assert len(results[0][0]) == 7 and len(results[1][0]) == 22
        caps = multiplication_check(k)
        assert all(result == (tuple(cap), sum(cap)) for result, cap in zip(results, caps))
        assert any(r for r in red[1:])
        assert red[0] == (8*w**3-v**3*w**2 if k == 1 else 8*w**3)
        assert sum(multiplication_check(k)[1])-results[1][1] >= 17*k+7-results[0][1]


if __name__ == '__main__':
    main()

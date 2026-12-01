"""Exact original jets, quadratic lift flags and exceptional continuation for I38."""

import sympy as sp

from round037_cusp import (
    B2, B3, J, K, P, R, Z, at, cut, exterior, layer, old, products, rat,
    smooth_fibre, subst_z, t, z,
)


def original_coordinates(c):
    cols, M = exterior(c)
    b, a, x, y, u, h, s = cols
    W = h + s
    w = y + 9*u/4 + c*s
    A = a - 12*y - 2*c*u - 24*c*W
    D = x + 4*y + 4*c*W
    L = x + 4*c*h
    return cols, M, W, w, A, D, L


def original_coefficients(poly, columns, tags):
    products_map = products(columns)
    # This uses the entire original systems as polynomials on the dense s=1 graph.
    support = sorted(set(poly.keys()).union(*(products_map[k].keys() for k in tags)))
    matrix = sp.Matrix([[products_map[k].get(m, 0) for k in tags] for m in support])
    result, parameters = matrix.gauss_jordan_solve(sp.Matrix([poly.get(m, 0) for m in support]))
    assert not parameters.rows
    coeffs = [rat.convert(x) for x in result]
    assert sum((v*products_map[k] for v, k in zip(coeffs, tags)), R.zero) == poly
    return coeffs


def stationary(c, gamma, g2, g3, uarc, warc, cap):
    cols, M = exterior(c)
    normal = Z - gamma*t
    moving = at(M, uarc, warc, normal) + t*at(cols[0], uarc, warc, normal)
    equation = cut(Z**2 + t*moving**2 + t**2*(at(g2, uarc, warc, normal)-gamma**2)
                   + t**3*at(g3, uarc, warc, normal), cap)
    derivative = equation.diff(Z)
    remainder = derivative - 2*Z
    critical = P.zero
    for _ in range(cap):
        critical = cut(-subst_z(remainder, critical, cap)/2, cap)
    assert not subst_z(derivative, critical, cap)
    value = subst_z(equation, critical, cap)
    return [layer(value, i) for i in range(cap)], critical


def coefficient_image():
    cols, _, W, w, _, _, _ = original_coordinates(old)
    systems = products(cols)
    parameters = [cols[6], cols[4], w, W]
    # Constants, affine partials and every genuine spatial quadratic occur in G3.
    for i, first in enumerate(parameters):
        for second in parameters[i:]:
            original_coefficients(first*second, cols, B2)
    modes = [(0,0,0), (1,0,0), (0,1,0), (0,0,1), (2,0,0), (1,1,0), (3,0,0), (2,1,0)]
    columns = ['44', '45', '55', '56', '14', '15', '25', 'k']
    assert len(B3) == 13 and len(B2) == 19 and set(columns) <= set(B3)
    assert sp.Matrix([[systems[k].get(p,0) for k in columns] for p in modes]).det() == 54
    for key in B3:
        restricted = [m for m in systems[key] if m[2] == 0]
        assert all(sum(m) <= 3 and m[1] <= 1 for m in restricted)
    # A direct, all-r perturbation keeps P fixed and changes the normal slope.
    tt, rr, zz = sp.symbols('t r Z')
    w0 = zz-tt
    perturb = tt**2*w0**2 + tt**3*(w0+rr*w0**2)
    path = {zz: rr*tt**2}
    value = sp.expand(perturb.subs(path))
    derivative = sp.expand(perturb.diff(zz).subs(path))
    assert value.coeff(tt,6) == -rr**2 and all(value.coeff(tt,k)==0 for k in range(6))
    assert derivative.coeff(tt,3) == -1 and all(derivative.coeff(tt,k)==0 for k in range(3))
    print('determinant 54; full degree-two interpolation; all-r next-value perturbation')


def unequal_flags():
    tt, j, k, nu, mu, alpha, beta, rvv = sp.symbols('t j k nu mu alpha beta rvv')
    x, y = tt*j, tt*nu+tt**2*k
    central = 64*y**4+alpha*x**3+beta*x**2*y-3888*x*y**2+256*mu*y**3
    # Other residual monomials involving k twice carry at least one extra t,
    # except for this displayed second derivative.
    value = sp.Poly(tt**5*central+tt**6*rvv*y**2/2,tt,k)
    assert sp.expand(value.coeff_monomial(tt**10*k**2)+3888*j-768*mu*nu-rvv/2) == 0
    print('original unequal moving flags, exact nonsquare leading K coefficient at weight ten')
    # One actual linear interpolation attains the last algebraic row, but has
    # a relative singular point on the b=s=0 boundary at every parameter.
    cols, M = exterior(old)
    b = cols[0]
    basis = products(cols)
    inputs = [[(0,z*z),(1,2*z+M*M),(2,2*b*M),(3,b*b)]]
    inputs += [[(2,basis[q])] for q in B3]+[[(3,basis[q])] for q in B2]

    def restrictions(terms, i, j, cap, derivative):
        return cut(sum((t**n*at(q.diff(z) if derivative else q,t**i*J,t**j*K,-t)
                        for n,q in terms),P.zero),cap)

    rows = [[restrictions(q,*test) for test in ((1,1,6,False),(1,1,3,True),
                                                   (2,3,10,False),(2,3,5,True))]
            for q in inputs]
    rows[0][0] -= t**5*(64*K**4-3888*J*K**2)
    supports = [sorted(set().union(*(row[i].keys() for row in rows))) for i in range(4)]
    full = sp.Matrix([[row[i].get(m,0) for i in range(4) for m in supports[i]]
                      for row in rows]).T
    matrix, target = full[:,1:], -full[:,0]
    assert matrix.to_DM().rank() == matrix.row_join(target).to_DM().rank() == 30
    solution = next(iter(sp.linsolve((matrix,target))))
    singular = [B3.index('15')]+[len(B3)+B2.index(q) for q in ('11','12','15')]
    assert all(solution[i] == 0 for i in singular)
    print('rank-30 actual unequal-flag interpolation has the persistent boundary singularity')



def triple_members():
    c = old
    cols, _, W, _, A, D, L = original_coordinates(c)
    u, s = cols[4], cols[6]
    common = -59049*u**2
    data = [
        (s**2+W**2, W*s+common+A*L, 6, -P.one/4, 13),
        (s**2, common+A*L, 7, -rat(729,2)*J+162*K, 17),
        (s**2, common+A*D, 8,
         -3888*J*K**2-rat(31377280473,64)*J**2-rat(729,2)*J+162*K, 13),
    ]
    for g2, g3, d, expected, prime in data:
        coefficients = [original_coefficients(q,cols,keys) for q,keys in ((g2,B3),(g3,B2))]
        main, _ = stationary(c,1,g2,g3,t*J,t*K,7)
        assert not any(main[:5]) and main[5] == 64*K**4-3888*J*K**2
        values, _ = stationary(c,1,g2,g3,t**2*J,t**2*K,d+1)
        assert not any(values[:d]) and values[d] == expected
        assert smooth_fibre(c,coefficients,prime=prime,first=2)
    print('orders 6, 7, 8 and their true coefficients; smooth projective t=1 fibres modulo 13,17,13')


def moving_parameters():
    c, gamma, U, V, N = sp.symbols('c gamma U V N')
    y = V-9*U/4-c
    h = N-1
    x = 4*h*y-3*U**2
    b = 9*U*x-8*y**2
    m = b+27*x/2+(54-16*c)*y-36*c*U+8*c**2*h
    B = (b-gamma*m.diff(N)).subs(N,0).expand()
    q = {U:0,V:0}
    assert sp.expand(B.subs(q)-(54*gamma*c-8*(1+gamma)*c**2)) == 0
    assert sp.expand(B.diff(U).subs(q)-gamma*(36*c+sp.Rational(243,2))) == 0
    assert sp.expand(B.diff(V).subs(q)-(16*c-54*gamma)) == 0
    print('symbolic moving-normal family and its exceptional parameters')


def exceptional_member():
    c, gamma, mu = -old, -rat(1,3), -rat(9,4)
    cols, _, W, w, A, D, _ = original_coordinates(c)
    u, s = cols[4], cols[6]
    H = w+rat(27,4)*W
    theta = -rat(531441,8)
    g2 = gamma**2*s**2+theta*W**2
    g3 = (648*w**2+8748*w*W+rat(59049,4)*W**2+gamma*theta*W*s
          -729*A*u-rat(8019,2)*D*u-rat(6561,2)*D*W+486*D*H
          -54*A**2-702*A*D-rat(9207,4)*D**2)
    coefficients = [original_coefficients(q,cols,keys) for q,keys in ((g2,B3),(g3,B2))]
    assert smooth_fibre(c,coefficients,prime=13,first=-sp.Rational(2,3))

    def axis(poly):
        return poly.evaluate(K,mu)

    def at_one(poly):
        return sum(poly.values(), rat.zero)

    def jet(q, order):
        return layer(at(q,t*J,t*K,-gamma*t),order)

    def one_jets(q, count):
        out = []
        for _ in range(count):
            out.append(at_one(q))
            q = q.diff(1)
        return out

    cubics = [A*u,A*W,D*u,D*W]
    interpolation = sp.Matrix([[axis(jet(q,3)).get((0,i,0),0) for q in cubics] for i in range(4)])
    assert interpolation.det() == 81
    d2 = sp.Matrix([one_jets(axis(jet(q,3).diff(K)),2) for q in (A*H,D*H)]).T
    d3 = sp.Matrix([one_jets(axis(jet(q,4)),3) for q in (A*A,A*D,D*D)]).T
    assert d2.det() == -81 and d3.det() == -1062882
    values, _ = stationary(c,gamma,g2,g3,t*J,t*K,9)
    assert not any(values[:5]) and values[5] == 64*(K-mu)**4
    assert not axis(values[6]) and not axis(values[6].diff(K))
    j = next(v for v in axis(values[7]).ring.gens if str(v)=='J')
    assert axis(values[7]) == 243*(j-1)**3*(j+2)*(3*j**2-2)
    assert [at_one(axis(q)) for q in (values[6].diff(K).diff(K)/2,
                                       values[7].diff(K),values[8])] == [
                                          648,-3402,-rat(111962841705,256)]
    assert rat(3402)**2+4*648*rat(111962841705,256) != 0
    # Directly verify the final moving chart through the original parameter.
    final, _ = stationary(c,gamma,g2,g3,t+t**2*J,mu*t+t**2*K,9)
    assert not any(final[:8]) and final[8] == 648*K**2-3402*K-rat(111962841705,256)
    print('exceptional fourth power, entire zero cubic and zero K slope; genuine triple residual;')
    print('both simple second velocities and projective smoothness modulo 13')


if __name__ == '__main__':
    coefficient_image()
    unequal_flags()
    triple_members()
    moving_parameters()
    exceptional_member()

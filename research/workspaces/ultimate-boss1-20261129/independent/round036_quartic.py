"""Exact original polynomial checks for independent dispatch 036. Use python -B."""

import sympy as sp

from round029_swapped import TAGS, products, systems

t, A, U, V, X, Y = sp.symbols('t A U V X Y')
u, v, z, w = sp.symbols('u v z w')
one = sp.Integer(1)
r = sp.Rational
C = {str(j)+key: sp.Symbol('c'+str(j)+key) for j, key in TAGS}


def hull(a, x, y):
    f = 4*a*y-3*x**2
    return [one, a, x, y, f, 3*a*f-2*x*y, 9*x*f-8*y**2]


def exterior():
    h = z-1
    x = 4*h*v-3*u**2
    a = 3*h*x-2*u*v
    return [9*u*x-8*v**2, a, x, v, u, h, one]


def part(q, n):
    return sp.Poly(q, t).nth(n)


def same(q, target):
    assert sp.expand(q-target) == 0


def point_family():
    hp = hull(-t+t**3*A, t**2*U, t**2*V)
    b, a, x, y, f, h, s = hp
    cols = products(hp)
    fixed = sp.Poly((s+h)**2+t*(a+h+t)**2, t)
    rows = {str(j)+key: sp.Poly(t**j*cols[key], t) for j, key in TAGS}
    sub = dict(C)
    sub.update({'311': 0, '312': 0, '313': 0, '214': 0, '215': 0, '304': 0,
                '305': -9*C['2k']/4, '314': 27*C['2k']/4,
                '333': -16*C['144']-8*C['216']+8*C['306']})
    assert len(set(C.values()).intersection(set(sub.values()))) == 29

    def layer(n, coeffs=sub):
        return sp.expand(fixed.nth(n)+sum(coeffs[k]*q.nth(n) for k, q in rows.items()))

    assert all(not layer(i) for i in range(7))
    same(layer(7), A**2)
    g8, g9 = layer(8), layer(9)
    p = 4*V*(6-U)
    q = 18*U**2+9*C['2k']*U*V/2-32*C['144']*V**2-8*C['216']*V**2
    same(g8-g8.subs(A, 0), p*A)
    same(g9-g9.subs(A, 0), q*A)
    phi = -t*p/2-t**2*q/2
    model = A**2+t*g8+t**2*g9
    assert sp.Poly(model.diff(A).subs(A, phi), t).nth(0) == 0
    assert sp.Poly(model.diff(A).subs(A, phi), t).nth(1) == 0
    assert sp.Poly(model.diff(A).subs(A, phi), t).nth(2) == 0
    F = g8.subs(A, 0)
    R = sp.expand(p**2/4-g9.subs(A, 0))
    assert sp.degree(R.subs({V: X, U: Y-4*X}), X) <= 4
    K = -27*C['2k']/8
    L = 24*C['144']-2*C['225']
    M = 8*C['145']-2*C['235']-48
    N = 32*C['146']-8*C['236']-192
    E = 36*(C['216']-C['306'])+12*C['225']+2*C['315']
    F2 = 144-48*C['145']+12*C['235']+16*C['244']+8*C['316']
    G = -12*C['315']
    raw = [K, L, M, N, E, F2, G]
    indep = [C[k] for k in ('2k', '144', '145', '146', '216', '244', '315')]
    assert sp.Matrix(raw).jacobian(indep).det() != 0
    aa, bb, cc, dd = K, L-12*K, M-8*L+48*K, N-4*M+16*L-64*K
    ee, ff, gg = E, F2-4*E, G
    target = 4*X**2*Y**2+aa*Y**3+bb*X*Y**2+cc*X**2*Y+dd*X**3
    target += ee*X*Y+ff*X**2+gg*X
    same(F.subs({V: X, U: Y-4*X}), target)
    vertical = {C['2k']: 0, C['225']: 12*C['144'], C['315']: 0,
                C['306']: C['216']+4*C['144']}
    same(R.subs(V, 0).subs(vertical), -9*C['144']*U**4)
    # Horizontal double line: its test selects original coefficients and the
    # exact residue is a polynomial of degree at most four in X.
    eta = sp.Symbol('eta')
    assert sp.degree(R.subs({V: X, U: eta-4*X}), X) <= 4
    # All 38 restored columns before imposing the extra equations.
    independent = dict(C)
    independent['311'] = 0
    g6 = (4*C['214']-4*C['304']-C['313'])*V-C['312']*U
    same(layer(6, independent), g6)
    independent.update({'312': 0, '313': 4*(C['214']-C['304'])})
    d = 16*C['144']+8*C['216']-8*C['306']+C['333']
    e = -9*C['2k']/2-2*C['305']+2*C['215']
    g = 12*C['305']+4*C['314']-12*C['215']
    same(layer(7, independent), A**2+3*(C['214']-C['304'])*U**2+V*(d*V+e*U+g))
    full = dict(sub)
    full.update({'304': C['304'], '214': C['304'], '215': C['215'],
                 '305': C['215']-9*C['2k']/4})
    same(layer(8, full)-g8, -4*C['304']*A*V)
    total_extra = t**2*(a+t)*(C['304']*f+C['215']*h)
    same(sum((full[k]-sub[k])*q.as_expr() for k, q in rows.items()), total_extra)
    print('38 original columns, 29 and 31 deep coefficients, full-rank seven quartic parameters,')
    print('two true stationary layers, exact vertical/horizontal tests and restored full equation')


def quartic_loci():
    aa, bb, cc, dd, ee, ff, gg, eta = sp.symbols('a b c d e f g eta')
    B, C1, D = 4*X**2+bb*X, cc*X**2+ee*X, dd*X**3+ff*X**2+gg*X
    F = aa*Y**3+B*Y**2+C1*Y+D
    same(F.subs({aa: 0, bb: 0, ee: 0, gg: 0}), X**2*(4*Y**2+cc*Y+dd*X+ff))
    special = {dd: 0, cc: -8*eta, ff: 4*eta**2, ee: -2*bb*eta, gg: bb*eta**2}
    same(F.subs(special).subs(aa, 0), (Y-eta)**2*(4*X**2+bb*X))
    same(F.subs(special).subs(eta, 0), Y**2*(4*X**2+bb*X+aa*Y))
    d = sp.discriminant(F, Y)
    same(d, B**2*C1**2-4*aa*C1**3-4*B**3*D-27*aa**2*D**2+18*aa*B*C1*D)
    a0, h1, h2 = sp.symbols('a0 h1 h2')
    test = sp.Poly(a0*(Y-h1)**2*(Y-h2), Y)
    a0, b0, c0, d0 = test.all_coeffs()
    same(9*a0*d0-b0*c0, 2*h1*(b0**2-3*a0*c0))
    print('exact common-line tests, cubic discriminant and simple double-root recovery')


def exterior_and_successor():
    b, a, x, y, f, h, s = exterior()
    hp = [b, a, x, y, f, h, s]
    cols = products(hp)
    H = sum(C[str(j)+key]*cols[key] for j, key in TAGS if j == 1)
    g = H.subs(z, 0)
    P = ((a+h)**2+H).subs(z, 0)
    same(P, ((12-2*u)*v+9*u**2-1)**2+g)
    d = sp.Symbol('d')
    Gder = g.diff(u).subs(u, 6)
    Pexc = sp.expand(P.subs(u, 6+d)-323**2-g.subs(u, 6))
    F = sp.cancel(Pexc/d)
    same(F.subs(d, 0), 646*(108-2*v)+Gder)
    same(F.diff(v).subs(d, 0), -1292)
    vstar = 54+Gder/1292
    same(F.subs({d: 0, v: vstar}), 0)
    b0 = -r(729, 8)
    lam = r(27, 2)
    cusp = b+lam*x-r(243, 2)*f+r(729, 8)*h
    same(cusp.subs({v: w-(9*u+lam)/4, z: 0}), -8*w**2-27*u**3)
    centre = {u: 0, v: -r(27, 8), z: 0}
    assert b.subs(centre) == b0 and cusp.diff(z).subs(centre) == b0
    alpha, beta, az, bu = sp.symbols('alpha beta az bu')
    NN = sp.Symbol('N')
    # Through weight four at the original (1,2,3) cusp base chart, the normal
    # root starts in t^2. Higher normal terms first contribute in weight five.
    test = NN**2+t*(b0*NN+t*b0)**2+t**2*(alpha+bu*t**2*U+az*NN)+t**3*beta
    phi = -t**2*(2*b0**2+az)/2
    T = sp.Poly(test.subs(NN, phi), t)
    same(T.nth(2), alpha)
    same(T.nth(3), b0**2+beta)
    same(T.nth(4), bu*U-(2*b0**2+az)**2/4)
    c3z, c3w, c3u, c2w, c2uu = sp.symbols('c3z c3w c3u c2w c2uu')
    model = NN**2+t*(b0*NN)**2+t**3*c3z*NN
    model += t**5*(c2w*V+c3u*U)+t**6*(c2uu*U**2/2+c3w*V)
    critical = -t**3*c3z/2
    T = sp.Poly(model.subs(NN, critical), t)
    same(T.nth(5), c2w*V+c3u*U)
    same(T.nth(6), c2uu*U**2/2+c3w*V-c3z**2/4)
    gs = a*h+f*f+2*h*h-(b0*b0+r(81, 2)+2)*s*s
    P3 = (b*b+gs).subs({z: 0, v: w-(9*u+lam)/4})
    same(P3.diff(u).subs({u: 0, w: 0}), r(81, 4))
    same(P3.diff(w).subs({u: 0, w: 0}), -r(19707, 2))
    Lw = y*s+9*f*s/4+27*s*s/8
    deep = gs-81*f*s/4+19707*Lw/2+251*(h+s)*s/2
    h3 = (b*b+deep).subs(v, w-(9*u+lam)/4)
    assert all(h3.diff(var).subs({u: 0, w: 0, z: 0}) == 0 for var in (u, w, z))
    assert h3.subs({u: 0, w: 0, z: 0}) == 0
    same(h3.diff(u, u).subs({u: 0, w: 0, z: 0})/2, -r(59149, 8))
    # The claimed independent affine jet conditions for the successor. The
    # linear jet matrices are computed with all 13+19 original columns.
    def jets(poly, ops):
        q = poly.subs(v, w-(9*u+lam)/4)
        return [q.diff(*ds).subs({u: 0, w: 0, z: 0}) if ds else
                q.subs({u: 0, w: 0, z: 0}) for ds in ops]
    m2 = sp.Matrix([jets(cols[key], [(), (u,), (z,), (w,), (u, u)])
                    for j, key in TAGS if j == 2]).T
    m3 = sp.Matrix([jets(cols[key], [(), (u,), (w,), (z,)])
                    for j, key in TAGS if j == 3]).T
    assert m2.shape == (5, 13) and m3.shape == (4, 19)
    assert m2.rank() == 5 and m3.rank() == 4
    # After the deep conditions both coefficients have zero first spatial jet
    # at q. This verifies directly why the resulting example is singular for
    # every fibre; the text proves the same for all 23 coefficients.
    H2 = 2*b*cusp-r(531441, 32)*(h+s)*s
    exact = z*z+t*cusp**2+t**2*H2+t**3*(b*b+deep)
    assert all(exact.diff(var).subs(centre) == 0 for var in (u,v,z))
    assert exact.subs(centre) == 0
    assert all(sp.degree(cols[key].subs(z, 0), v) <= 1 for j, key in TAGS if j == 2)
    A0, B0 = sp.symbols('A0 B0')
    H2off = H2.subs({z:0, v:w-(9*u+lam)/4})
    H3off = ((b*b+gs-81*f*s/4).subs({z:0, v:w-(9*u+lam)/4}))
    raw = (t**2*H2off+t**3*H3off).subs({u:A0*t, w:B0*t})
    expected = -16*b0*B0**2-r(19707, 2)*B0
    same(part(raw, 4), expected)
    print('exterior exceptional node; cusp weighted t^2..t^6 and first moving offset; jet ranks 5,4; fixed singularity')


def original_offsets():
    from sympy.polys.rings import ring

    P, T, J, K, N = ring('t,J,K,N', sp.QQ)
    def cut(q, order):
        return P.from_dict({m: c for m, c in q.items() if m[0] < order})
    def subst(q, value, order):
        if not q:
            return P.zero
        acc = P.zero
        for j in reversed(range(q.degree(N)+1)):
            coeff = P.from_dict({m[:3]+(0,): c for m, c in q.items() if m[3] == j})
            acc = cut(acc*value+coeff, order)
        return acc
    def leading(U0, V0, coeffs, order=6):
        a, x, y = -T+T**3*N, T**2*U0, T**2*V0
        f = 4*a*y-3*x*x
        h, s = 3*a*f-2*x*y, 9*x*f-8*y*y
        cols = products([P.one, a, x, y, f, h, s])
        q = cut((h+s)**2+T*(a+h+T)**2, order+7)
        for (j, key), c in coeffs.items():
            q += cut(T**j*c*cols[key], order+7)
        strict = P.from_dict({(m[0]-7,)+m[1:]: c for m,c in q.items()})
        assert min(m[0] for m in strict) == 0
        phi = P.zero
        rem = strict.diff(N)-2*N
        for j in range(order):
            phi = -subst(rem, phi, order)/2
        assert not subst(strict.diff(N), phi, order)
        delta = -subst(strict, phi, order)
        n = min(m[0] for m in delta)
        return n, P.from_dict({(0,)+m[1:]: c for m,c in delta.items() if m[0] == n})

    double = {(1, '44'): 1, (2, '25'): 12, (3, '06'): 4, (3, '33'): 16}
    assert leading(J-4*T*K, T*K, double) == (2,-9*J**4)
    n, cc = leading(J-4*T*K, T*K, {})
    assert n == 3 and cc.diff(K).diff(K) == -8*(J-6)**2
    n, cc = leading(6+T*(J-4*K), T*K, {})
    assert n == 3 and cc == -P(104976)
    # Simple component over a transcendental Y on a smooth-generic input.
    n, cc = leading(J-4*T*K, T*K, {(3, '15'): 1})
    assert n == 2 and cc.diff(K) == 12-2*J
    print('four independent Hensel computations on actual original offsets, including repeated lines')


def smooth_examples():
    # One actual fibre per presentation. Properness, plus smoothness on these
    # charts in the exhibited prime characteristics, passes this to Qbar.
    a, x, y, I, J = sp.symbols('a x y I J')

    def equation(which, b, a, x, y, f, h, s):
        W = s+h
        if which == 'quartic':
            M = a+h
            g2 = 0
            g3 = a*h+f*f+2*h*h+s*s
        else:
            M = b+r(27, 2)*x-r(243, 2)*f+r(729, 8)*h
            g2 = -r(531441, 32)*W*s
            # g3(cusp)=-b(cusp)^2; ah(cusp)=81/2, h^2(cusp)=s^2(cusp)=1.
            g3 = a*h+f*f+2*h*h-(r(531441, 64)+r(81, 2)+2)*s*s
            if which == 'sixth-cusp':
                g3 -= 81*f*s/4
        return W**2+(M+b)**2+g2+g3

    def clear(poly, *variables):
        return sp.Poly(poly, *variables).clear_denoms(convert=True)[1].as_expr()

    for mode, prime in [('quartic', 13), ('cusp', 13), ('sixth-cusp', 13)]:
        hp = hull(a, x, y)
        for chart in (hp, hp[::-1]):
            poly = sp.expand(equation(mode, *chart))
            eq = [poly]+[poly.diff(vv) for vv in (a, x, y)]
            eq = [clear(q, a, x, y) for q in eq]
            assert list(sp.groebner(eq, a, x, y, modulus=prime,
                                    order='grevlex', method='f5b')) == [1], (mode, prime)
        x0 = I**3/2
        y0 = 3*I**2/4
        b0 = 3*J*I-2*x0*y0
        q0 = equation(mode, b0, J, x0, y0, I, one, 0)
        eq = [clear(b, I, J) for b in (b0, q0, q0.diff(I), q0.diff(J))]
        assert list(sp.groebner(eq, I, J, modulus=prime, order='grevlex')) == [1]
        hpar = sp.Symbol('hpar')
        # The projective complement P_infty is either outside the section
        # or has a nonzero derivative in its genuine local coordinate h.
        at = equation(mode, 0, one, 0, 0, 0, hpar, 0)
        assert at.subs(hpar, 0) or at.diff(hpar).subs(hpar, 0)
        print(mode, 'smooth at t=1: three unit Jacobian ideals and point check modulo', prime)


if __name__ == '__main__':
    systems()
    point_family()
    quartic_loci()
    exterior_and_successor()
    original_offsets()
    smooth_examples()

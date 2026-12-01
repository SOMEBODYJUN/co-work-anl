"""Exact original cusp and moving-offset checks for independent dispatch 037."""

import sympy as sp
from sympy.polys.rings import ring

from round029_swapped import B2, B3, products

R, u, w, z = ring('u,w,z', sp.QQ)
P, t, J, K, Z = ring('t,J,K,Z', sp.QQ)
rat = sp.QQ
old = rat(27, 8)


def exterior(c):
    y = w-9*u/4-c
    h = z-1
    x = 4*h*y-3*u**2
    a = 3*h*x-2*u*y
    b = 9*u*x-8*y**2
    columns = [b, a, x, y, u, h, R.one]
    moving = b+27*x/2+(54-16*c)*y-36*c*u+8*c*c*h
    return columns, moving


def cut(poly, n):
    return P.from_dict({m: a for m, a in poly.items() if m[0] < n})


def at(poly, U, V, normal):
    result = P.zero
    for (i, j, k), a in poly.items():
        result += a*(U**i if i else P.one)*(V**j if j else P.one)*(normal**k if k else P.one)
    return result


def subst_z(poly, normal, cap):
    if not poly:
        return P.zero
    ans = P.zero
    for k in reversed(range(poly.degree(Z)+1)):
        coeff = P.from_dict({m[:3]+(0,): a for m, a in poly.items() if m[3] == k})
        ans = cut(ans*normal+coeff, cap)
    return ans


def inverse(poly, cap):
    assert cut(poly, 1) == 1
    ans = P.one
    for i in range(1, cap):
        ans = cut(1+(1-poly)*ans, cap)
    return ans


def layer(poly, i):
    return P.from_dict({(0,)+m[1:]: a for m, a in poly.items() if m[0] == i})


def coefficient_z(poly, k):
    return P.from_dict({m[:3]+(0,): a for m, a in poly.items() if m[3] == k})


def actual_chart(c, coeffs, lam, mu, nu, cap=14):
    cols, moving = exterior(c)
    b = cols[0]
    cols = products(cols)
    g2, g3 = [sum((a*cols[k] for a, k in zip(v, keys)), R.zero)
              for v, keys in zip(coeffs, (B3, B2))]
    U, V = lam*t+t**2*J, mu*t+nu*t**2+t**3*K
    M = at(moving, U, V, Z)
    H2, H3 = 2*b*moving+g2, b*b+g3
    Q = cut(Z**2+t*M**2+t**2*at(H2, U, V, Z)+t**3*at(H3, U, V, Z), cap)
    critical = P.zero
    rest = Q.diff(Z)-2*Z
    for i in range(cap):
        critical = cut(-subst_z(rest, critical, cap)/2, cap)
    assert not subst_z(Q.diff(Z), critical, cap)
    raw, normal, unit, cubic = [coefficient_z(Q, i) for i in range(4)]
    inv = inverse(unit, cap)
    assert not cut(normal, 3) and not cut(cubic, 2)
    root0 = cut(-normal*inv/2, cap)
    discriminant = cut(raw+normal*root0/2+cubic*cut(cut(root0**2, cap)*root0, cap), cap)
    assert discriminant == subst_z(Q, critical, cap)
    return [layer(discriminant, i) for i in range(cap)], critical


def sharp_equations():
    # Impose all six original constraints first, then require a stationary
    # gradient at the chosen moving arc up to the indicated truncated orders.
    cols, M = exterior(old)
    b = cols[0]
    basis = products(cols)
    basis2, basis3 = [[basis[k] for k in keys] for keys in (B3, B2)]
    raw = [(2*b*M, b*b)]+[(q, R.zero) for q in basis2]+[(R.zero, q) for q in basis3]

    def jets(x, y):
        return ([x.get(m, 0) for m in ((0,0,0),(1,0,0),(0,1,0),(0,0,1))]+
                [y.get(m, 0) for m in ((0,0,0),(1,0,0))])

    rows = []
    U, V = t+t**2*J, t**3*K
    for i, (a, b3) in enumerate(raw):
        q = cut(t**2*at(a, U, V, P.zero)+t**3*at(b3, U, V, P.zero), 8)
        if i == 0:
            q += cut(t*at(M, U, V, P.zero)**2, 8)
        dz = at(a.diff(z), U, V, P.zero)*t**2+at(b3.diff(z), U, V, P.zero)*t**3
        if i == 0:
            dz += 2*t*at(M, U, V, P.zero)*at(M.diff(z), U, V, P.zero)
        rows.append((jets(a,b3), q, dz.get((3,0,0,0),0), b3.get((0,0,1),0)))
    monoms = sorted(set().union(*(q.keys() for _,q,_,_ in rows)))
    equations = sp.Matrix([jet+[q.get(m,0) for m in monoms]+[dz, nz]
                           for jet,q,dz,nz in rows]).T
    rhs = -equations[:,0]
    rhs[-1] += 1
    matrix = equations[:,1:]
    sol = sp.linsolve((matrix,rhs))
    assert sol != sp.EmptySet
    values = list(next(iter(sol)))
    return values, matrix.rank()


def smooth_fibre(c, coeffs, prime=13, fibre=1, first=0):
    """All geometric points, using the two polynomial graphs and their boundary."""
    a, x, y, I, B = sp.symbols('a x y I B')
    def reduce_number(value):
        numerator, denominator = sp.Rational(value).as_numer_denom()
        return int(numerator)*pow(int(denominator), -1, prime) % prime
    def eq(points):
        b, a0, x0, y0, f0, h0, s0 = points
        W = h0+s0
        M = b+sp.Rational(27,2)*x0+(54-16*c)*y0-36*c*f0+8*c*c*h0
        basis = products(points)
        g2, g3 = [sum(reduce_number(v)*basis[k] for v,k in zip(row, keys) if v)
                  for row,keys in zip(coeffs,(B3,B2))]
        q = W**2+fibre*((M+fibre*b)**2+first*W*s0)+fibre**2*g2+fibre**3*g3
        return sp.Poly(q, *sorted(q.free_symbols, key=str), domain=sp.QQ)
    def modular_expr(q):
        return sp.Poly.from_dict({k:reduce_number(v) for k,v in q.terms()},
                                 q.gens, modulus=prime).as_expr()
    def unit_ideal(q, variables, extra=()):
        e = modular_expr(q)
        ideal = list(extra)+[e]+[e.diff(v) for v in variables]
        return list(sp.groebner(ideal,*variables,modulus=prime,order='grevlex',method='f5b')) == [1]
    f = 4*a*y-3*x**2
    points = [sp.Integer(1),a,x,y,f,3*a*f-2*x*y,9*x*f-8*y**2]
    for chart in (points,points[::-1]):
        if not unit_ideal(eq(chart), (a,x,y)):
            return False
    x0, y0 = I**3/2,3*I**2/4
    b0 = 3*B*I-2*x0*y0
    if not unit_ideal(eq([b0,B,x0,y0,I,sp.Integer(1),sp.Integer(0)]),
                      (I,B),[modular_expr(sp.Poly(b0,I,B,domain=sp.QQ))]):
        return False
    # At the remaining point b=s=h=0, use the true a=1 parameters b,x,h.
    # Along b=x=0 the other variables f,y,s vanish, also for h variable.
    eqp = modular_expr(eq([0,1,0,0,0,I,0]))
    return bool(eqp.subs(I,0)%prime or eqp.diff(I).subs(I,0)%prime)


def given(entries, keys):
    return [rat.convert(entries.get(k,0)) for k in keys]


def general_columns():
    # All thirteen restricted columns are tested, before any specialization of
    # the pencil coefficients. The identities in c are checked symbolically.
    U, V, N, c = sp.symbols('U V N c')
    Y = V-9*U/4-c
    h = N-1
    x = 4*h*Y-3*U**2
    a = 3*h*x-2*U*Y
    b = 9*U*x-8*Y**2
    cols = products([b,a,x,Y,U,h,sp.Integer(1)])
    M = b+27*x/2+(54-16*c)*Y-36*c*U+8*c**2*h
    assert sp.expand(M.subs(N,0)+8*V**2+27*U**3) == 0
    b0 = -8*c*c+16*c*V+sp.Rational(81,2)*U**2-8*V**2-27*U**3
    assert sp.expand(b.subs(N,0)-b0) == 0
    deriv = (36*U+54)*(V-9*U/4-c)+8*c*c
    assert sp.expand(M.diff(N)-deriv) == 0
    assert sp.expand((2*b*M).subs(N,0).diff(V,V).subs({U:0,V:0})/2-128*c*c) == 0
    for key in B3:
        q = sp.Poly(cols[key].subs(N,0),U,V)
        assert q.degree(V) <= 1 and q.total_degree() <= 3
    for val in (0,sp.Rational(27,8)):
        def jet(q, positions):
            poly = sp.Poly(q.subs(c,val),U,V,N)
            return [poly.coeff_monomial(m) for m in positions]
        m2 = sp.Matrix([jet(cols[k],(1,U,V,N)) for k in B3])
        m3 = sp.Matrix([jet(cols[k],(1,U,V,N)) for k in B2])
        assert m2.rank() == m3.rank() == 4 and m3[:,:2].rank() == 2
    print('symbolic cusp translation and fixed 128*c^2; all 13 + 19 columns and both jet ranks')


def velocity_and_sharp():
    # The two simple roots of the same original smooth-generic example. The
    # tuned nu is obtained from its actual raw order-five coefficient.
    g2 = given({'56':-rat(531441,32),'66':-rat(531441,32)},B3)
    g3 = given({'15':1,'44':1,'55':2,'66':-rat(531441,64)-rat(81,2)-2,
                '46':-rat(81,4)},B2)
    mu1 = rat(19707,2916)
    for lam, mu in ((rat(2),rat(0)),(rat(1),mu1)):
        layers, _ = actual_chart(old,(g2,g3),lam,mu,rat(0),cap=9)
        slope = 2916*mu-rat(19707,2)
        assert not layers[4] and layers[5] == P(layers[5].get((0,0,0,0),0))
        nu = -layers[5].get((0,0,0,0),0)/slope
        layers, _ = actual_chart(old,(g2,g3),lam,mu,nu,cap=9)
        assert not any(layers[:6]) and layers[6].diff(K) == slope
    print('both distinct first velocities, order five and the tuned linear-K order six')

    base, rank = sharp_equations()
    assert rank == 16
    params = set().union(*(v.free_symbols for v in base))
    vals = [rat.convert(v.subs({x:0 for x in params})) for v in base]
    g2 = given({'44':-rat(43597845,64),'45':rat(132210679,32),'46':rat(132210679,32),
                '55':-rat(99025173,8),'56':-rat(99025173,8),'14':rat(1614735,16),
                '15':rat(4896693,16),'25':rat(14690079,16),'k':rat(1620567,4)},B3)
    g3 = given({'04':-rat(8397,4),'05':-rat(83554367,2916),'06':-rat(133746049,5832),
                '11':rat(5697,2),'12':rat(56889,4),'13':rat(52677,2),'15':rat(6561,16)},B2)
    assert vals == g2+g3
    layers, critical = actual_chart(old,(g2,g3),1,0,0)
    assert not any(layers[:8]) and not cut(critical,4)
    F = (-J**2/4-rat(1614735,8)*J*K+rat(204196545,128)*J+1458*K**2+
         rat(186381,2)*K-rat(41734345685024385,16384))
    assert layers[8] == F
    discriminant = F.diff(K)**2-4*1458*F
    assert discriminant and not discriminant.diff(K)
    assert smooth_fibre(old,(g2,g3))
    print('sharp nonsquare d=8, rank 16 original equations, exact graph through t^13;',
          'projective t=1 fibre smooth modulo 13')


def adjacent():
    # In a fourth-power chart, a nonzero triple root of this actual residual
    # polynomial is impossible; the identities below include the double case.
    U, D, g, l = sp.symbols('U D g l')
    T = D*U**3-(g+l*U)**2/4
    assert sp.factor(sp.discriminant(T,U)) == -D*g**3*(27*D*g+l**3)/16
    special = T.subs(D,-l**3/(27*g))
    assert sp.factor(special+(3*g+l*U)**2*(3*g+4*l*U)/(108*g)) == 0
    g2 = given({'45':-1,'46':-1},B3)
    g3 = given({'11':1,'12':6,'13':12,'04':-3,'56':1,'66':1},B2)
    layers, _ = actual_chart(rat(0),(g2,g3),1,0,0)
    assert not any(layers[:7]) and layers[7] == rat(405,2)
    assert smooth_fibre(rat(0),(g2,g3))
    print('adjacent fourth power, double residual root, primitive smooth t=1 example modulo 13')

    # An exact changed first-order coefficient. Z=0 is the new moving
    # hyperplane after translating the original z by -t.
    cols, M = exterior(old)
    b, a, x, y, f, h, s0 = cols
    atzero = lambda q: at(q,t*J,t*K,-t)
    Mshift = atzero(M)+t*atzero(b)
    assert layer(Mshift,2) == -8*K**2+243*J
    L = x+4*old*h
    A = a-12*y-2*old*f-24*old*(h+s0)
    assert not any(sum(m) < 2 for m in A)
    aux = A*L-59049*f**2
    assert layer(t*Mshift**2+t**3*atzero(aux),5) == 64*K**4-3888*J*K**2
    g2 = given({'55':1,'56':2,'66':2},B3)
    g3 = given({'12':1,'15':4*old,'14':-18,'05':6,'35':-144*old,
                '06':-2*old/9,'33':-16*old/9,'45':-8*old**2,
                '25':-24*old,'55':-96*old**2,'44':72*old-59049,
                '56':1-96*old**2,'66':1},B2)
    prods = products(cols)
    assert sum((v*prods[k] for v,k in zip(g3,B2)),R.zero) == (h+s0)*s0+aux
    assert smooth_fibre(old,(g2,g3),first=2)
    print('changed first system, actual triple point and fixed cubic term;',
          'projective fibre smooth modulo 13')


if __name__ == '__main__':
    general_columns()
    velocity_and_sharp()
    adjacent()

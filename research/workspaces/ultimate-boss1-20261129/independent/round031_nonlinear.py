"""Exact arithmetic for the nonlinear V5 normal and the transverse boundary.

The five coefficients of the hyperplane with X1 coefficient one remain
indeterminates in the 38-column obstruction and the rank minor. Truncation
takes place in the displayed t-adic quotient, before extracting its rows.
Run with python -B from the repository root.
"""

import sympy as sp
from sympy.polys.rings import ring

from round026_coupled import P, U, all_matrix_rows, slice_t, split_u, t, trunc, v, w
from round029_swapped import OLD, TAGS, hyperplanes, matrix, products, reduce_section, shifted_down, systems


R, T, W, beta, drift, lam, eta, gam, mu, kap, root = ring(
    'T,W,b,d,L,E,g,h,s,U', sp.QQ)
PIVOTS = (0, 1, 6, 12, 13, 14, 15, 16, 17, 22, 23, 24, 25, 26, 27, 28, 29)
PIVOT_ROWS = ((5,0,0), (6,1,0), (7,0,1), (7,2,0), (8,0,1), (8,1,1),
              (8,3,0), (9,0,1), (9,0,2), (9,1,1), (9,2,1), (9,4,0),
              (10,0,2), (10,1,1), (10,1,2), (10,2,1), (10,3,1))


def term(cut, order, coefficient):
    return tuple(R(coefficient) if i == order else R.zero for i in range(cut))


def add(*series):
    return tuple(map(sum, zip(*series)))


def scale(coefficient, series):
    return tuple(coefficient*q for q in series)


def product(left, right):
    out = [R.zero]*len(left)
    for i, a in enumerate(left):
        if a:
            for j, b in enumerate(right[:len(left)-i]):
                if b:
                    out[i+j] += a*b
    return tuple(out)


def shift(order, series):
    return (R.zero,)*order + series[:len(series)-order]


def on_flag(cut, position, offset):
    x = term(cut, 2, T)
    y = add(term(cut, 2, position), term(cut, 3, W))
    normal = add(term(cut, 4, offset), term(cut, 5, root))
    xx, xy, yy = product(x,x), product(x,y), product(y,y)
    cubic = product(xx, x)
    # The unique integral root of 12 mu y a^2 + (1+linear) a = rhs.
    linear = add(scale(4*gam,y), scale(-9*mu,xx), scale(36*kap,xy))
    rhs = add(normal, term(cut,1,-1), scale(-lam,x), scale(-eta,y),
              scale(3*gam,xx), scale(2*mu,xy), scale(27*kap,cubic), scale(8*kap,yy))
    a = rhs
    for _ in range((cut+1)//2):
        a = add(rhs, scale(-1, product(linear,a)), scale(-12*mu,product(y,product(a,a))))
    assert not any(add(a, product(linear,a), scale(12*mu,product(y,product(a,a))), scale(-1,rhs)))
    f = add(scale(4,product(a,y)), scale(-3,xx))
    h = add(scale(3,product(a,f)), scale(-2,xy))
    s = add(scale(9,product(x,f)), scale(-8,yy))
    assert not any(add(a, scale(lam,x), scale(eta,y), scale(gam,f), scale(mu,h),
                       scale(kap,s), term(cut,1,1), scale(-1,normal)))
    return [term(cut,0,1),a,x,y,f,h,s], normal


def original_columns(coords):
    cols = []
    for degree, tag in TAGS:
        if tag == 'k':
            q = add(product(coords[3],coords[3]), scale(sp.Rational(1,8),coords[6]))
        else:
            q = product(coords[int(tag[0])],coords[int(tag[1])])
        cols.append(shift(degree,q))
    return cols


def entry(series, key):
    n, i, j = key
    return R.from_dict({(0,0)+m[2:]: c for m,c in series[n].items()
                        if m[:2] == (i,j) and not m[-1]})


def first_plane(polys):
    S, Z, Y, N = ring('Z,Y,N', sp.QQ)
    for projection in ('x','a'):
        # Tangential Z=x/t or Z=a/t; N is the ACTUAL (a+x+f+t)/t.
        A, X = (N-1-Z,Z) if projection == 'x' else (Z,N-1-Z)
        update = 3*X**2-4*A*Y
        layers = [[], []]
        for (j,_), q in zip(TAGS,polys):
            def paint(degree):
                return sum((c*A**i*X**k*Y**l for (_,i,k,l),c in q.items()
                            if i+k+l == degree), S.zero)
            leading = paint(5-j)
            second = paint(6-j)+update*leading.diff(N)
            layers[0].append(leading)
            layers[1].append(second)
            axis = S.from_dict({m:c for m,c in second.items() if m[1:] == (0,0)})
            assert axis.degree(Z) <= 5
            assert not axis % ((Z if projection == 'x' else 1+Z)**2)
        mat = sp.Matrix([[q.get((i,j,0),0) for q in series]
                         for series,j,n in ((layers[0],0,5),(layers[0],1,4),(layers[1],0,6))
                         for i in range(n)])
        if projection == 'x':
            assert [mat[:i,:].rank() for i in (5,9,14,15)] == [5,9,12,13]
            derivative = sp.Matrix([[q.get((0,1,1),0) for q in layers[0]]])
            derivative[0,TAGS.index((3,'04'))] += 4
            assert sp.Matrix.vstack(mat[:9,:],derivative).rank() == 9
    print('two actual first-plane inverses; position x/t=0, a/t=-1 and d=2 b c_(3,04)')


def translated_rows():
    coords, normal = on_flag(11,beta,drift)
    cs = original_columns(coords)
    base = add(product(coords[6],coords[6]), shift(1,product(normal,normal)))
    dual = {(5,0,0):6*drift, (8,0,0):3, (8,1,0):12, (9,0,1):-2*beta,
            (9,1,1):-6*beta, (9,3,0):-8*beta, (10,0,2):beta**2,
            (10,3,1):8*beta**2, (8,0,1):-6*lam*beta, (9,0,2):12*lam*beta**2}

    def apply(q):
        return sum((factor*entry(q,key) for key,factor in dual.items()),R.zero)

    assert all(not apply(q) for q in cs)
    assert apply(base) == 64*beta**4
    # These three original rows change in the requested rational inverse.
    l,e,g,h,s,b = sp.symbols('L E g h s b')
    pinned = {l:1,e:0,h:0,s:0}
    for tag, delta in (((2,'14'),-32),((3,'04'),16)):
        q = cs[TAGS.index(tag)]
        for key, coeff in zip(((8,0,0),(9,0,1),(10,0,2)),(b**2,2*b,1)):
            expr = entry(q,key).as_expr().subs(pinned)
            assert sp.expand(expr.subs(g,1)-expr.subs(g,0)) == delta*coeff
    print('38 changed columns over Q[b,d,L,E,g,h,s]; ten-row value 64 b^4')


def kernel_and_graph():
    coords, normal = on_flag(13,0,0)
    cols = original_columns(coords)
    keys = sorted({(i,*m[:2]) for col in cols for i,q in enumerate(col[:11])
                   for m in q if not m[-1]})
    mat = sp.Matrix([[entry(q,k).as_expr() for q in cols] for k in keys])
    minor = mat.extract([keys.index(k) for k in PIVOT_ROWS],PIVOTS)
    assert minor.det(method='domain-ge') == -8707129344
    symbols = sp.symbols('L E g h s')
    reduced, pivots = mat.subs(dict(zip(symbols,(1,0,1,0,0)))).rref()
    assert pivots == PIVOTS
    expected = {(2,'44'):{(3,'04'):-1,(3,'06'):3}, (2,'14'):{(3,'04'):-1},
                (2,'15'):{(3,'05'):-1}, (2,'16'):{(3,'06'):-1}, (2,'25'):{(3,'05'):-1},
                (2,'k'):{(3,'04'):-sp.Rational(8,9)}, (2,'35'):{(3,'06'):-4}}
    for i,j in enumerate(pivots):
        assert {TAGS[k]:reduced[i,k] for k in range(38) if k!=j and reduced[i,k]} == expected.get(TAGS[j],{})
    _,_,_,y,f,h,s = coords
    groups = [(1,[(f,s),(h,h),(h,s),(s,s)]),
              (2,[(f,h),(f,s),(h,h),(h,s),(s,s),(y,s),(normal,f),(normal,h),(normal,s)]),
              (3,[(y,h),(y,s),(f,f),(f,h),(f,s),(h,h),(h,s),(s,s)])]
    space = [shift(j,product(a,b)) for j, pairs in groups for a,b in pairs]
    assert len(space) == 21 and all(not any(q[:11]) for q in space)
    F = -4*W-3*T**2
    H = -3*F-2*T*W
    S = 9*T*F-8*W**2
    assert {i:q[11] for i,q in enumerate(space) if q[11]} == {
        0:F*S, 1:H**2, 4:F*H, 9:W*S, 10:root*F, 13:W*H, 15:F**2}
    leading = [q[11] for q in space if q[11]]
    keys = sorted(set().union(*(q.keys() for q in leading)))
    assert sp.Matrix([[q.get(m,0) for q in leading] for m in keys]).rank() == 7
    base = add(product(s,s),shift(1,product(normal,normal)))
    assert not any(base[:11]) and base[11] == root**2 and not base[12].diff(root)
    assert {i:q[12].diff(root) for i,q in enumerate(space) if q[12].diff(root)} == {
        10:-4*lam*T*W, 11:H}
    print('constant 17-row minor -8707129344; dimension 21; seven independent leading rows')


def strata_and_centres():
    T,W,A,B,C,D,p,g = sp.symbols('T W A B C D p g')
    F = -4*W-3*T**2
    H = -3*F-2*T*W
    S = 9*T*F-8*W**2
    bq = A*F**2+B*F*T*W+C*T**2*W**2+D*W*H
    general = bq+p*F*S+g*W*S
    assert sp.Poly(general.subs(W,0),T).nth(5) == 81*p
    assert sp.Poly(general,W).nth(3) == 32*p-8*g
    assert sp.expand(sp.discriminant(bq,W)-T**4*(81*D**2+18*D*(4*A-3*B)*T+9*(B**2-4*A*C)*T**2)) == 0
    z,u,vv,L,E,G,Hh,K,Aa,Bb,Cc = sp.symbols('z u v L E G H K a b c')
    x=(2*vv*z+3*u**3)/(6-u*z)
    y=(x*z+3*u**2)/4
    x0=3*vv*u-2*x*y
    eqs=(x0*u-4*vv*y+3*x*x,x0-3*vv*u+2*x*y,x0*z-9*x*u+8*y*y,
         vv*z-3*x+2*y*u,x*z-4*y+3*u*u)
    assert all(sp.cancel(q)==0 for q in eqs)
    q1=(vv+L*x+E*y+G*u+Hh+K*z)**2+Aa*u**2+Bb*u+Cc
    assert sp.diff(q1.subs(z,0),vv,2)==2
    for i in range(7):
        for a in range(7):
            for b in range(4):
                if i+a+2*b<=6 and i+b>=2:
                    assert a+b<=4 and a+2*b<=6
                    assert i+a+2*b-6<=0
                    assert i-b+a//2+2*(a+2*b-6)<=0
    print('residual square/zero discriminant; entire original plane; two flag inequalities')


def substitute_u(q, value, cut):
    out, power = P.zero, P.one
    for k in range(q.degree(U)+1):
        out += trunc(split_u(q,k)*power,cut)
        power = trunc(power*value,cut)
    return out


def original_matrices(curved):
    cut = 24
    x,y,normal = t**2*v,t**3*w,t**5*U
    mu0,kap0 = (1,-2) if curved else (0,0)
    linear = 4*y-9*mu0*x**2+36*kap0*x*y
    rhs = normal-t-x+3*x**2+2*mu0*x*y+27*kap0*x**3+8*kap0*y**2
    a = rhs
    for _ in range(8):
        a = trunc(rhs-linear*a-12*mu0*y*a**2,cut)
    f = trunc(4*a*y-3*x**2,cut)
    h = trunc(3*a*f-2*x*y,cut)
    s = trunc(9*x*f-8*y**2,cut)
    J = 1+linear+24*mu0*y*a
    assert not trunc(J*a.diff(U)-t**5,cut)
    assert not trunc(a+x+f+mu0*h+kap0*s+t-normal,cut)
    if not curved:
        assert not trunc((1+4*y)*a+t+x-3*x**2-normal,cut)
        assert slice_t(a+t+x,4)==4*w+3*v**2 and slice_t(a+t+x,5)==U+4*v*w
    coords=[P.one,a,x,y,f,h,s]
    q=s*s+t*(normal+t*f)**2+t*f*s+t**2*f*h+t**3*x*s
    fa,ha,sa = 4*y,24*a*y-9*x**2,36*x*y
    qa=2*s*sa+2*t*(normal+t*f)*(J+t*fa)+t*(fa*s+f*sa)+t**2*(fa*h+f*ha)+t**3*x*sa
    if curved:
        q+=t**2*normal*h+t**3*s*s
        qa+=t**2*(J*h+normal*ha)+2*t**3*s*sa
    eq = shifted_down(trunc(q,cut),11)
    assert not trunc(t**6*J*eq.diff(U)-qa,cut-5)
    F,H=-4*w-3*v*v,12*w+9*v*v-2*v*w
    S=9*v*F-8*w*w
    assert slice_t(eq,0)==(U+F)**2+F*S+F*H+v*S
    assert (F*S+F*H+v*S).degree(w)==3
    der=eq.diff(U)
    nu=P.zero
    for _ in range(7):
        nu=trunc(-substitute_u(der-2*U,nu,6)/2,6)
    assert not substitute_u(der,nu,6)
    if not curved:
        assert slice_t(nu,3)==4*F*w
    even='00 02 03 04 05 06 33 25 35 44 36 45 46 55 56 66'.split()
    odd='01 12 13 14 15 16'.split()
    initial=products([P.one,U,v,w,-3*v*v,-2*v*w,-8*w*w-27*v**3])
    assert matrix([initial[k] for k in even+odd]).rank()==22
    ordinary=hyperplanes(v,w,U)
    ordinary[1]+=ordinary[2]+ordinary[4]+mu0*ordinary[5]+kap0*ordinary[6]
    quad=products(ordinary)
    assert matrix([quad[k] for k in even+odd+['11']]).rank()==23
    wt=(0,5,2,3,4,5,6)
    orders=(tuple(sorted(wt)),tuple(sorted(wt[int(k[0])]+wt[int(k[1])]-int(k=='66') for k in even+odd)))
    original=products(coords)
    for sections, stop, expected in ((coords,7,orders[0]),([original[k] for k in OLD if k!='66'],12,orders[1])):
        divided=[reduce_section(q,eq,stop) for q in sections]
        assert all_matrix_rows(divided,stop,stop,[])==(expected,sum(expected))
    print('rational' if not curved else 'quadratic implicit','common critical graph and 7/22 sums',tuple(map(sum,orders)))


def transverse_boundary():
    A,X,Y=v,w,U
    coords=hyperplanes(A,t*X,t*Y)
    _,a,x,y,f,h,s=coords
    q=s*s+t*(y+t)**2+t**2*a*f+t**3*(a*h+f*f+2*h*h+s*s)
    eq=shifted_down(q,3)
    assert slice_t(eq,0)==(1+Y)**2+4*A**2*Y
    expected=((0,0,1,1,1,1,2),(0,0,0,1,1,1,1,1,1,2,2,2,2,2,2,2,3,3,3,3,3,3))
    quad=products(coords)
    for sections, orders in ((coords,expected[0]),([quad[k] for k in OLD if k!='66'],expected[1])):
        divided=[reduce_section(z,eq,7) for z in sections]
        assert all_matrix_rows(divided,7,7,[])==(orders,sum(orders))
    # For M=y+g f+h0 h+k s and ANY original coefficients, the repeated root
    # specializes at A=0 to Y=-1. All 38 fourth-order perturbation columns
    # vanish there. The central square contributes 64 at all three parameters.
    Q0=hyperplanes(P.zero,t*X,-t)
    oq=products(Q0)
    assert all(not slice_t(t**j*oq[k],4) for j,k in TAGS)
    G,Hh,K=sp.symbols('g h k')
    tt,xx=sp.symbols('t x')
    actual=[z.as_expr().subs({sp.Symbol('t'):tt,sp.Symbol('w'):xx}) for z in Q0]
    n=actual[3]+G*actual[4]+Hh*actual[5]+K*actual[6]+tt
    assert sp.expand(actual[6]**2+tt*n**2).coeff(tt,4)==64
    aa,ww=sp.symbols('a W')
    disc=sp.discriminant((1+ww)**2+4*aa**2*ww,ww)
    assert sp.factor(disc)==16*aa**2*(aa**2+1)
    print('boundary M=y: independent 7/22 orders',expected,'sums',(6,38),'; doubled boundary coefficient 64')


def shifted_singular_point():
    # G3=(a+1)h+J(f,h,s) gives a smooth general diagnostic. Tangent coordinates
    # are x=t Z, y=t Y, a=-1+t A with N=(1+a+x+f+t)/t the actual normal.
    Z,Y,N=v,w,U
    A=trunc((N-1-Z+4*Y+3*t*Z**2)*sum(((-4*t*Y)**i for i in range(7)),P.zero),7)
    hp=hyperplanes(-1+t*A,t*Z,t*Y)
    _,a,x,y,f,h,s=hp
    D=1+a+x+f+t
    assert not trunc(D-t*N,7)
    q=s*s+t*D**2+t**3*((a+1)*h+f*f+2*h*h+s*s)
    assert slice_t(q,3)==N*N
    assert slice_t(q,4)==Y**2*(36*Z+8*Y)**2
    u,z=sp.symbols('u z')
    affine=(1+3*u)*z+u**3/2+u-3*u**5/4
    assert affine.subs(u,-sp.Rational(1,3))==-sp.Rational(113,324)
    assert sp.diff(affine**2,z,2)==2*(3*u+1)**2
    print('next shifted point: two distinct tangent lines; exterior collapsed line value -113/324')


if __name__=='__main__':
    first_plane(systems())
    translated_rows()
    kernel_and_graph()
    strata_and_centres()
    original_matrices(False)
    original_matrices(True)
    transverse_boundary()
    shifted_singular_point()

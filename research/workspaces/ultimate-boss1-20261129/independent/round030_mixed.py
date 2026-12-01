"""Exact mixed-normal computations, with arbitrary two tangential coefficients.

Run with python -B. All identities, including the translated-point obstruction
and the determinant in the two coefficients, use rational polynomial arithmetic.
The final section matrices use the unchanged global sections and their one
actual equation.
"""

import sympy as sp
from sympy.polys.rings import ring

from round026_coupled import P, U, all_matrix_rows, slice_t, t, trunc, v, w
from round029_swapped import OLD, TAGS, hyperplanes, matrix, products, reduce_section, shifted_down, systems


def coordinates(a, x, y):
    f = 4*a*y-3*x**2
    return [a.ring.one, a, x, y, f, 3*a*f-2*x*y, 9*x*f-8*y**2]


def original_columns(coords, time):
    quad = products(coords)
    return [time**j*quad[key] for j, key in TAGS]


def order_space(coords, time, normal):
    _, a, x, y, f, h, s = coords
    return ([time*q for q in (f*s, h*h, h*s, s*s)]
            + [time**2*q for q in (f*h, f*s, h*h, h*s, s*s, y*s)]
            + [time**2*normal*q for q in (f, h, s)]
            + [time**3*q for q in (y*h, y*s, f*f, f*h, f*s, h*h, h*s, s*s)])


def first_exceptional(polys):
    R,Z,Y,N=ring('Z,Y,N',sp.QQ)
    def paint(q, degree, first, second):
        return sum((c*first**i*second**h*Y**k for (_,i,h,k),c in q.items()
                    if i+h+k == degree),R.zero)
    first = [paint(q,5-j,N-1-Z,Z) for (j,_),q in zip(TAGS,polys)]
    second = [paint(q,6-j,N-1-Z,Z) for (j,_),q in zip(TAGS,polys)]
    M=sp.Matrix([[q.get((i,k,0),0) for q in group] for group,k,degree
                 in ((first,0,5),(first,1,4),(second,0,6)) for i in range(degree)])
    assert [M[:i,:].rank() for i in (5,9,14,15)] == [5,9,12,13]
    assert M[9:11,:] == sp.zeros(2,38)
    # In the original A=a/t projection, take the transverse x/t=N-1-A.
    # On Y=N=0 the complete variable second coefficient is divisible by
    # (1+A)^2 and has degree at most five.
    for (j,_),q in zip(TAGS,polys):
        g=paint(q,6-j,Z,N-1-Z)
        axis=R.from_dict({m:c for m,c in g.items() if m[1:]==(0,0)})
        assert not axis % (1+Z)**2 and axis.degree(Z)<=5
    # d = -beta/2 times this row, once P=C=0.
    derivative=sp.Matrix([[q.get((0,1,1),0) for q in first]])
    corrected=derivative.copy()
    corrected[0,TAGS.index((3,'04'))] += 4
    assert sp.Matrix.vstack(M[:9,:],corrected).rank()==9
    print('first two critical restrictions, cumulative ranks 5,9,12,13; d=2 beta c_(3,04)')


def closed_restrictions():
    R, time, T, W, beta, drift, lam, eta, root = ring('t,T,W,b,d,L,E,U', sp.QQ)
    x = time**2*T
    y = beta*time**2+time**3*W
    a = -time-lam*x-eta*y+drift*time**4+time**5*root
    coords = coordinates(a, x, y)
    normal = a+lam*x+eta*y+time
    base = coords[6]**2+time*normal**2
    cols = original_columns(coords, time)

    # Exact left functional on the constant-in-U rows. The order-four normal
    # offset is a free indeterminate here, so the identity also holds at its
    # unique critical value.
    functional = {(5, 0, 0): 6*drift, (8, 0, 0): 3, (8, 1, 0): 12,
                  (9, 0, 1): -2*beta, (9, 1, 1): -6*beta, (9, 3, 0): -8*beta,
                  (10, 0, 2): beta**2, (10, 3, 1): 8*beta**2,
                  (8, 0, 1): -6*lam*beta, (9, 0, 2): 12*lam*beta**2}

    def apply_functional(q):
        out = R.zero
        for (n, h, k, b, d, l, e, o), c in q.items():
            if not o and (n, h, k) in functional:
                out += c*beta**b*drift**d*lam**l*eta**e*functional[n, h, k]
        return out

    assert all(not apply_functional(q) for q in cols)
    assert apply_functional(base) == 64*beta**4

    # beta=d=0. Keep L,E symbolic, including L=0.
    def upright(q):
        return R.from_dict({m: c for m, c in q.items() if m[3] == m[4] == 0})

    cols = [upright(q) for q in cols]
    assert all(m[0] >= 11 for m in upright(base))
    keys = sorted({(n, h, k, o) for col in cols for n, h, k, b, d, l, e, o in col if n < 11})
    L, E = sp.symbols('L E')

    def entry(q, key):
        return sum(sp.Rational(c.numerator, c.denominator)*L**l*E**e
                   for (n, h, k, b, d, l, e, o), c in q.items() if (n, h, k, o) == key)

    cuts = sp.Matrix([[entry(col, key) for col in cols] for key in keys])
    pivots = (0, 1, 6, 12, 13, 14, 15, 16, 17, 22, 23, 24, 25, 26, 27, 28, 29)
    pivot_keys = [(5,0,0,0),(6,1,0,0),(7,0,1,0),(7,2,0,0),(8,0,1,0),
                  (8,1,1,0),(8,3,0,0),(9,0,1,0),(9,0,2,0),(9,1,1,0),
                  (9,2,1,0),(9,4,0,0),(10,0,2,0),(10,1,1,0),
                  (10,1,2,0),(10,2,1,0),(10,3,1,0)]
    minor = cuts.extract([keys.index(key) for key in pivot_keys], pivots)
    assert minor.det(method='domain-ge') == -8707129344
    expected = {(2,'44'): {(3,'06'):3}, (2,'14'):{(3,'04'):-1},
                (2,'15'):{(3,'05'):-1}, (2,'16'):{(3,'06'):-1},
                (2,'25'):{(3,'05'):-1}, (2,'k'):{(3,'04'):-sp.Rational(8,9)},
                (2,'35'):{(3,'06'):-4}}
    reduced, found = cuts.subs({L:1, E:0}).rref()
    assert found == pivots
    for i, j in enumerate(found):
        other = {TAGS[h]: reduced[i,h] for h in range(38) if h != j and reduced[i,h]}
        assert other == expected.get(TAGS[j], {})

    upright_cols = [upright(q) for q in order_space(coords, time, normal)]
    assert len(upright_cols) == 21 and all(all(m[0] >= 11 for m in q) for q in upright_cols)
    F, H = -4*W-3*T**2, 12*W+9*T**2-2*T*W
    S = 9*T*F-8*W**2
    def layer(q, i):
        return R.from_dict({(0,)+m[1:]: c for m, c in q.items() if m[0] == i})
    actual = [layer(q, 11) for q in upright_cols]
    assert layer(upright(base), 11) == root**2
    assert {i:q for i,q in enumerate(actual) if q} == {
        0:F*S, 1:H**2, 4:F*H, 9:W*S, 10:root*F, 13:W*H, 15:F**2}
    leading = [q for q in actual if q]
    monoms = sorted(set().union(*(q.keys() for q in leading)))
    assert sp.Matrix([[q.get(m, 0) for q in leading] for m in monoms]).rank() == 7
    # True normal derivative through the first positive layer.
    assert layer(upright(base), 12).diff(root) == 0
    assert {i:q for i,col in enumerate(upright_cols) if (q:=layer(col,12).diff(root))} == {
        10:-4*lam*T*W, 11:H}
    print('translated identity 64*b^4 over Q[b,d,L,E]; constant rank minor', minor.det(method='domain-ge'))
    print('17 independent constraints, 21-dimensional kernel, 7-dimensional leading coefficient image')


def residual_classification():
    T,W,A,B,C,D,p,q = sp.symbols('T W A B C D p q')
    F = -4*W-3*T**2
    H = -3*F-2*T*W
    S = 9*T*F-8*W**2
    # Sign of p,q is immaterial here: both range over the constants.
    expr = p*F*S+q*W*S + A*F**2+B*F*T*W+C*T**2*W**2+D*W*H
    assert sp.Poly(expr.subs(W,0),T).nth(5) == 81*p
    assert sp.Poly(expr,W).nth(3) == 32*p-8*q
    simple = expr.subs({p:0,q:0})
    delta = sp.discriminant(simple,W).expand()
    assert sp.expand(delta-T**4*(81*D**2+18*D*(4*A-3*B)*T+9*(B**2-4*A*C)*T**2)) == 0
    print('all square and zero residual strata by polynomial identities')


def other_centres():
    z,u,a,L,E,A,B,C=sp.symbols('z u a L E A B C')
    x=(2*a*z+3*u**3)/(6-u*z)
    y=(x*z+3*u**2)/4
    x0=3*a*u-2*x*y
    relations=(x0*u-4*a*y+3*x**2, x0-3*a*u+2*x*y, x0*z-9*x*u+8*y**2,
               a*z-3*x+2*y*u,x*z-4*y+3*u**2)
    assert all(sp.cancel(g) == 0 for g in relations)
    q=(a+L*x+E*y)**2+A*u**2+B*u+C
    assert sp.diff(q.subs(z,0),a,2) == 2
    # All k >= l >= 1 (respectively >= 2), by the two rays k-l,l-lmin.
    for i in range(7):
        for a0 in range(7):
            for b in range(4):
                if i+a0+2*b>6 or i+b<2:
                    continue
                assert a0+b-4 <= 0 and a0+2*b-6 <= 0
                assert i+(a0+2*b-6) <= 0
                assert i-b+a0//2+2*(a0+2*b-6) <= 0
    print('global smooth central plane and second derivative 2; competitor bounds over both full integer cones')


def complete_lattices():
    even='00 02 03 04 05 06 33 25 35 44 36 45 46 55 56 66'.split()
    odd='01 12 13 14 15 16'.split()
    ins=products([P.one,U,v,w,-3*v*v,-2*v*w,-8*w*w-27*v**3])
    assert matrix([ins[key] for key in even+odd]).rank() == 22
    # The text gives the five triangular hull pivots for all lambda and eta.
    x=hyperplanes(v,w,U)
    for l,e in ((1,0),(1,1),(0,-3)):
        selected=x[:]
        selected[1]=x[1]+l*x[2]+e*x[3]
        hull=products(selected)
        assert matrix([hull[key] for key in even+odd+['11']]).rank() == 23
    weights=(0,5,2,3,4,5,6)
    expected=[tuple(sorted(weights)),tuple(sorted(weights[int(key[0])]+weights[int(key[1])]
                                             -int(key=='66') for key in even+odd))]
    assert list(map(sum,expected)) == [25,159]
    for eta,curved in ((0,False),(1,False),(0,True)):
        x,y=t**2*v,t**3*w
        if curved:
            # Solve a+x+f+t=t^5 U in the original coordinates; the inverse
            # through degree 24 is enough for divisions through t^(11+12).
            inv=sum(((-4*y)**j for j in range(9)),P.zero)
            a=trunc((-t-x+3*x*x+t**5*U)*inv,25)
        else:
            a=-t-x-eta*y+t**5*U
        coords=hyperplanes(a,x,y)
        f,h,s=coords[4:]
        normal=a+x+eta*y+t+(f if curved else 0)
        assert trunc(normal,24) == t**5*U
        eq=s*s+t*(normal+t*f)**2+t*f*s+t**2*f*h+t**3*x*s
        if eta:
            # Exercise a second genuine normal coefficient and a distinct
            # higher layer without changing the nonsquare leading radicand.
            eq+=t**2*normal*h+t**3*s*s
        norm=shifted_down(trunc(eq,24),11)
        F=-4*w-3*v**2; H=-3*F-2*v*w; S=9*v*F-8*w*w
        assert slice_t(norm,0)==(U+F)**2+F*S+F*H+v*S
        assert (F*S+F*H+v*S).degree(w)==3 and slice_t(norm,1)
        if curved:
            old=(a+x+t)
            assert slice_t(old,4)==-F and slice_t(old,5)==U+4*v*w
        cols=products(coords)
        for sections,cut,orders in ((coords,7,expected[0]),
                                    ([cols[k] for k in OLD if k!='66'],12,expected[1])):
            reduced=[reduce_section(q,norm,cut) for q in sections]
            assert all_matrix_rows(reduced,cut,cut,[])==(orders,sum(orders))
        print('actual complete 7/22 lengths',eta,curved,tuple(map(sum,expected)))
    print('elementary orders',expected)


def main():
    polys=systems()
    assert len(polys) == len(TAGS) == 38
    first_exceptional(polys)
    closed_restrictions()
    residual_classification()
    other_centres()
    complete_lattices()


if __name__ == '__main__':
    main()

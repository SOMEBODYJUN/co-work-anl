"""Exact original-line section lattices. Run with Python 3 and SymPy.

The relation minors and first residual coefficients are identities on entire
coefficient spaces. The last checks additionally reduce both complete original
maps on specific pencils over Q(A,X), using a common residue denominator.
"""

import sympy as sp
from sympy.polys.rings import ring

from round026_coupled import P, all_matrix_rows
from round029_swapped import ALL, OLD, TAGS, products, systems


FIXED = {(1, '44'), (1, '45'), (1, '55'), (2, '14'), (2, '15'), (3, '11')}
FREE = [tag for tag in TAGS if tag not in FIXED]
WEIGHTS = (0, 0, 1, 1, 1, 2, 2)
RECIP = '00 01 11 03 33 04 44 02 12 23 24 45 35 22 25 55 36 46 16 26 56 66'.split()
MIXED = ['06' if k == '16' else k for k in RECIP]
AFFINE = '00 01 11 03 14 33 44 23 02 12 24 45 35 22 25 55 36 06 46 26 56 66'.split()
HROOT = '00 01 11 04 03 34 33 02 12 24 23 35 45 22 25 55 36 46 16 26 56 66'.split()
LINEAR = tuple(sorted(WEIGHTS))
QUADRATIC = (0,)*3 + (1,)*4 + (2,)*7 + (3,)*6 + (4,)*2


def hull(hp):
    b, a, x, y, f, h, s = hp
    return [b*f-4*a*y+3*x*x, b*h-3*a*f+2*x*y, b*s-9*x*f+8*y*y,
            a*s-3*x*h+2*y*f, x*s-4*y*h+3*f*f]


def leading_columns():
    # All 32 true-coordinate corrections at t^4. Using the actual X5 and X6
    # expressions also tests the first subleading pieces on fixed columns.
    A, X, F, t = sp.symbols('A X F t')
    y = t*(F+3*t*X**2)/(4*A)
    h = 3*A*t*F-2*t*X*y
    s = 9*t**2*X*F-8*y*y
    B = [1, A, t*X, y, t*F, h, s]
    fields = products(B)
    sigma = 9*X*F-F**2/(2*A**2)
    expected = {
        (1,'46'): F*sigma, (1,'56'): 3*A*F*sigma,
        (2,'44'): F**2, (2,'45'): 3*A*F**2, (2,'55'): 9*A**2*F**2,
        (2,'16'): A*sigma, (2,'25'): 3*A*X*F, (2,'k'): 9*X*F/8,
        (2,'35'): 3*F**2/4, (3,'04'): F, (3,'05'): 3*A*F,
        (3,'12'): A*X, (3,'13'): F/4, (3,'14'): A*F, (3,'15'): 3*A**2*F}
    for j, k in FREE:
        poly = sp.Poly(t**j*fields[k], t)
        assert all(poly.nth(i) == 0 for i in range(4))
        assert sp.cancel(poly.nth(4)-expected.get((j,k), 0)) == 0
    assert sp.cancel(sp.Poly(s*s, t).nth(4)-sigma**2) == 0
    assert sp.cancel(sp.Poly(sigma**2, X).nth(2)-81*F**2) == 0
    assert all(sp.Poly(g, X).degree() <= 1 for g in expected.values())
    print('original free columns:', len(FREE), 'of which t^4 is nonzero:', len(expected))


def residual_poles():
    A, u, v, X = sp.symbols('A u v X')
    Y, Z = 1/A, 1/(1+v*A)
    r = -(1-u*A)*Z/2
    alpha, beta = u/(2*v), -(u+v)/(2*v)
    assert sp.cancel(r-alpha-beta*Z) == 0
    assert sp.cancel(Y*Z-Y+v*Z) == 0
    # This common-denominator coefficient rank is over C, not C(A).
    def rank(polys):
        den = sp.Poly(1, A)
        for g in polys:
            den = den.lcm(sp.Poly(sp.denom(sp.cancel(g)), A))
        cols = [sp.Poly(sp.cancel(g*den.as_expr()), A) for g in polys]
        return sp.Matrix([[p.nth(i) for p in cols] for i in range(1+max(p.degree() for p in cols))]).rank()
    for ui, vi in [(0,1),(0,3),(2,1),(1,1),(-2,3)]:
        sub = {u: ui, v: vi}
        z = Z.subs(sub)
        c = (r*r/(1+u*A)).subs(sub)
        basis = [1, z, z*z, Y*c, z*c]
        if ui:
            basis.append(c)
        assert rank(basis) == len(basis)
    assert rank([1,A,A**2,Y,Y**2,1/(1+A),1/(1+A)**2]) == 7
    g = Y**2*Z**2/36
    assert sp.limit(A*A*g,A,0) == sp.Rational(1,36)
    assert sp.expand((Y*X+Y**4/108)**2).coeff(X,2) == Y**2
    next_root=(A-1)/(6*A)
    assert sp.cancel(6*A*(1+A)*next_root+1-A*A) == 0
    next_correction=-3*A*81*next_root**2/(6*A*(1+A))
    assert sp.cancel(next_correction+9*(A-1)**2/(8*A**2*(1+A))) == 0
    print('reciprocal and mixed leading poles, coincident roots, X5 and its next linear flag')


def determinant_tables():
    b, a, x, z, k, l, w = B = sp.symbols('b0:7')
    t, u, v = sp.symbols('t u v', nonzero=True)
    alpha, beta = u/(2*v), -(u+v)/(2*v)
    reciprocal_inverse = [b,a,x, -(z+2*beta*v*k)/8, beta*k+alpha*t*b,
                          3/v*(w-beta*k+beta*t*b+u*t*a/2), 9*beta*l+9*alpha*t*x]
    affine_inverse = [b,a/u,x,u*(t*b-z)/8,w+t*(a-b)/2,3*(k-t*a)/(2*u),
                      9*(l-t*x-u*u*t*t*b/36+u*u*t*z/18)/2]
    h_inverse = [b,a,x,-z/24,-k/6,-9*w/8-t*b/2,-3*l/2]
    for kind, selected, hp in [('reciprocal',RECIP,[p.subs(u,0) for p in reciprocal_inverse]),
                               ('mixed',MIXED,reciprocal_inverse),('affine',AFFINE,affine_inverse),
                               ('X5',HROOT,h_inverse)]:
        missing = [key for key in ALL if key not in selected]
        assert len(missing) == 6
        def row(q):
            poly = sp.Poly(q,B)
            return [poly.coeff_monomial(B[int(key[0])]*B[int(key[1])]) for key in missing]
        mat = sp.Matrix([row(q) for q in hull(hp)])
        cof = [sp.factor((-1)**(5+i)*mat[:,[j for j in range(6) if j!=i]].det())
               for i in range(6)]
        def det(q):
            return sp.factor(sum(g*h for g,h in zip(cof,row(q))))
        zero, aa, _, _, f, h, s = hp
        if kind == 'X5':
            q = s*s+2*t*t*zero*h+t**3*zero**2
        else:
            uu, vv = (0,v) if kind=='reciprocal' else (u,0) if kind=='affine' else (u,v)
            q = (s*s+2*t*t*(zero+(uu+vv)*aa)*f+sp.Rational(2,3)*uu*vv*t*t*aa*h
                 +t**3*(zero**2-uu**2*aa**2))
        result = sp.factor(det(q)/t**2)
        expected = {'reciprocal':729/(32*v), 'mixed':-729*u*(u+v)**4/(32*v**5),
                    'affine':-729/(32*u**2), 'X5':-sp.Rational(9,256)}
        assert sp.cancel(result-expected[kind]) == 0
        signed = {
            'reciprocal': [0,729/(64*v),-729/(32*v),-729/(32*v**2),0,0],
            'mixed': [0,0,0,0,-729*(u+v)**4/(64*v**5),0],
            'affine': [-729/(32*u**2),0,0,0,-729/(64*u**2),729*t/(32*u**2)],
            'X5': [0,sp.Rational(1,64),0,sp.Rational(9,256),0,0]}
        assert all(sp.cancel(a-b)==0 for a,b in zip(cof,signed[kind]))
        allcols = products(hp)
        for j, key in FREE:
            assert sp.rem(det(t**j*allcols[key]), t**3, t) == 0
        mkey = {'reciprocal':'14','mixed':'16','affine':'04','X5':'14'}[kind]
        assert cof[missing.index(mkey)] != 0 and not cof[missing.index(mkey)].has(t)
        orders = [WEIGHTS[int(i)]+WEIGHTS[int(j)] for i,j in selected]
        assert sum(orders) == 46
        orders[selected.index('55')] -= 2
        assert tuple(sorted(orders)) == QUADRATIC
        print(kind,'omitted',missing,'cofactor',cof,'fixed determinant/t^2',result)


def direct_original(name, u, v, dense=False):
    # No evaluation of A at a number. Q, the Hensel root, both original
    # systems and their coefficient field are shared throughout this test.
    field = sp.QQ.frac_field('A')
    R, t, X, F = ring('t,X,F',field)
    A = field.gens[0]
    a, b = R(A), R.one
    x, f = t*X, t*F
    y = t*(F+3*t*X**2)/(4*A)
    h, s = 3*a*f-2*x*y, 9*x*f-8*y*y
    hp = [b,a,x,y,f,h,s]
    cols = products(hp)
    if name=='X5':
        q = s*s+2*t*t*h+t**3
        initial, slope = -1/(6*A), 6*A
    else:
        q = s*s+2*t*t*(1+(u+v)*a)*f+sp.QQ(2,3)*u*v*t*t*a*h+t**3*(1-u*u*a*a)
        slope = 2*(1+u*A)*(1+v*A)
        initial = -(1-u*A)/(2*(1+v*A))
    q += t**3*((a+1)*h+f*f+2*h*h+s*s)
    if dense:
        for i,(j,key) in enumerate(FREE):
            q += (1+i%5)*(-1)**(i%3)*t**j*cols[key]
    eq = R.from_dict({(i-3,j,k):c for (i,j,k),c in q.items()})
    assert min(m[0] for m in q)==3
    def layer(p,n):
        return R.from_dict({(0,j,k):c for (i,j,k),c in p.items() if i==n})
    def sub(p,root,cut):
        ans = R.zero
        for e in range(p.degree(F),-1,-1):
            coefficient = R.from_dict({(i,j,0):c for (i,j,k),c in p.items() if k==e})
            ans = R.from_dict({m:c for m,c in (ans*root+coefficient).items() if m[0]<cut})
        return ans
    cut = 5
    root = R(initial)
    assert layer(eq,0) == R(slope)*(F-root)
    for j in range(1,cut-1):
        root -= t**j*layer(sub(eq,root,j+1),j)/slope
    assert not sub(eq,root,cut-1)
    sections = hp+[cols[k] for k in OLD if k!='66']
    reduced = [sub(p,root,cut) for p in sections]
    denominator = field.field.ring.one
    for p in reduced:
        for coefficient in p.values():
            denominator = denominator.lcm(coefficient.denom)
    cleared = []
    for p in reduced:
        matrix = {}
        for (i,j,k),c in p.items():
            assert k==0
            numerator = c.numer*denominator.exquo(c.denom)
            for (a_power,),d in numerator.items():
                matrix[(i,a_power,j,0)] = d
        cleared.append(P.from_dict(matrix))
    results = [all_matrix_rows(col,cut,cut,[]) for col in (cleared[:7],cleared[7:])]
    assert results == [(LINEAR,7),(QUADRATIC,44)]
    print(name, 'u,v',u,v, 'dense',dense,'common denominator degree',denominator.degree(),results, flush=True)


if __name__=='__main__':
    systems()
    leading_columns()
    residual_poles()
    determinant_tables()
    for label, u0, v0, dense in [('assigned',0,1,False), ('assigned dense',0,1,True),
                                ('mixed',2,1,False),('collision',1,1,False),
                                ('affine',2,0,False),('X5',0,0,False)]:
        direct_original(label,u0,v0,dense)

"""Exact residue, relation and original-lattice checks for independent round 034.

Run with python -B. All symbolic coefficient identities use the original hull.
The direct Hensel checks use one common denominator for the seven and 22
sections and perform elimination over Q, keeping all shifts of the original t.
"""

import sympy as sp
from sympy.polys.rings import ring

from round026_coupled import P, all_matrix_rows
from round029_swapped import ALL, B2, B3, OLD, TAGS, products, systems
from round033_mobius import FREE, HROOT, LINEAR, QUADRATIC, WEIGHTS, hull, leading_columns


NONZERO_ROOT = ['06' if key == '16' else key for key in HROOT]


def line_certificates():
    B = sp.symbols('b0:7')
    b, a, x, z, k, l, w = B
    d, v, t, Y, X = sp.symbols('d v t Y X', nonzero=True)
    r = (v-Y)/d
    sigma = 9*r*X-r*r*Y**2/2
    G = (v-Y)**2*Y**2/(18*d)
    S = Y*X+G
    C = -243*Y*(Y-v)**2/(d**3*(Y+v))
    assert sp.cancel(-d*sigma/9+v*X-S) == 0
    assert sp.cancel(-243*r**2/(d*(1+v/Y))-C) == 0
    assert sp.factor(sp.cancel((Y+v)*C).subs(Y,-v)) == 972*v**3/d**3
    assert sp.cancel(C.subs(v,0)/Y**2) == -243/d**3
    assert sp.Poly(Y*G,Y).degree() == 5

    hp = [b,a,x,(v*k-z)/(4*d),(v*t*b-k)/d,
          w+3*t*(v*a-b)/d,-9*(l-v*t*x)/d]
    for nonzero, selected in [(True,NONZERO_ROOT),(False,HROOT)]:
        current = hp if nonzero else [p.subs(v,0) for p in hp]
        beta = v if nonzero else 0
        _, _, _, _, f, h, s = current
        fixed = s*s+t*t*(2*b*h+(d-6)*a*f+d*beta*a*h/3)+t**3*(b*b-beta**2*a*a)
        missing = [key for key in ALL if key not in selected]
        monomials = [B[int(i)]*B[int(j)] for i,j in missing]
        def row(q):
            poly = sp.Poly(q,B)
            return [poly.coeff_monomial(m) for m in monomials]
        matrix = sp.Matrix([row(q) for q in hull(current)])
        cofactors = [sp.factor((-1)**(5+i)*matrix[:,[j for j in range(6) if j!=i]].det())
                     for i in range(6)]
        def relation(q):
            return sp.factor(sum(c*r for c,r in zip(cofactors,row(q))))
        if nonzero:
            expected = [0,0,0,0,-729/d**6,0]
            expected_det = -243*v/d**5
            omitted = '16'
        else:
            expected = [0,729/d**6,0,-243/d**5,0,0]
            expected_det = 243/d**5
            omitted = '14'
        assert cofactors == expected
        assert cofactors[missing.index(omitted)] != 0
        assert sp.cancel(relation(fixed)/t**2-expected_det) == 0
        source = products(current)
        assert all(sp.rem(relation(t**j*source[key]),t**3,t)==0 for j,key in FREE)
        weights = [WEIGHTS[int(i)]+WEIGHTS[int(j)] for i,j in selected]
        assert sum(weights)==46 and weights[selected.index('55')]==4
        weights[selected.index('55')] = 2
        assert tuple(sorted(weights))==QUADRATIC
        print('v!=0' if nonzero else 'v=0',missing,cofactors,'fixed det/t^2 =',expected_det)


def on_central_surface():
    u, v, z = sp.symbols('u v z')
    alpha,beta,gamma,c14,c15 = sp.symbols('alpha beta gamma c14 c15')
    x = (2*v*z+3*u**3)/(6-u*z)
    y = (x*z+3*u**2)/4
    h = sp.Integer(1)
    b = 3*v*u-2*x*y
    hp = [b,v,x,y,u,h,z]
    assert all(sp.cancel(q)==0 for q in hull(hp))
    at = [a.subs(z,0) for a in hp]
    fields = products(at)
    def rank(polys):
        vectors = [sp.Poly(p,u,v) for p in polys]
        powers = sorted(set().union(*(p.monoms() for p in vectors)))
        mat = sp.Matrix([[p.coeff_monomial(m) for p in vectors] for m in powers])
        return mat.rank(), mat.rref()[1]
    assert rank(at[:6])[0]==6
    rank2, selected = rank([fields[key] for key in OLD if key!='66'])
    assert rank2 == 16
    assert rank([at[int(i)]*at[int(j)] for i,j in ALL])[0] == 16
    assert rank([fields[key] for j,key in FREE if j==2])[0] == 5
    for j,key in FREE:
        if j==2:
            value = fields[key]
            assert not value.has(v) and sp.degree(value,u)<=4
    fixed_linear = 2*at[0]*(alpha*u+beta)+c14*v*u+c15*v
    D = 6*alpha*u**2+(6*beta+c14)*u+c15
    assert sp.cancel(fixed_linear-D*v+sp.Rational(3,2)*u**5*(alpha*u+beta))==0
    assert sp.cancel(fixed_linear.subs({alpha:0,c14:-6*beta,c15:0})
                     +sp.Rational(3,2)*beta*u**5)==0
    # On the X6 canceled row L_0 is linear in u. Only b^2+c311*a^2
    # contributes a quadratic v term to the third critical coefficient.
    original = products(hp)
    assert all(sp.degree(original[key].diff(z).subs(z,0),v)<=1 for key in B3 if key not in ('14','15'))
    assert sp.degree((2*gamma*b*z).diff(z).subs(z,0),v)<=1
    assert all(sp.degree(fields[key],v)<=1 for key in B2 if key!='11')
    assert sp.Poly(at[0]**2,v).nth(2)==9*u**2
    print('central surface ranks (6,16); free t^2 residual rank 5; third v^2 coefficient 9*u^2+c311')
    print('original indices of sixteen independent restrictions:', [key for i,key in enumerate(k for k in OLD if k!='66') if i in selected])


def direct_central(d,e,dense=False):
    """Two t-layers on the nonsplit central prime of the same X5 equation."""
    t,u,v,Z,z=sp.symbols('t u v Z z')
    x=(2*v*z+3*u**3)/(6-u*z)
    y=(x*z+3*u**2)/4
    hp=[3*v*u-2*x*y,v,x,y,u,sp.Integer(1),z]
    cols=products(hp)
    # These are precisely the coefficients of Q(t,tZ)/t^2 in degree zero.
    initial=Z**2+(2*hp[0]+(d-6)*v*u+sp.Rational(e,3)*v).subs(z,0)
    if dense:
        for i,(j,key) in enumerate(FREE):
            coeff=(-1)**(i%3)*(1+i%5)
            if j==1:
                initial+=coeff*cols[key].diff(z).subs(z,0)*Z
            elif j==2:
                initial+=coeff*cols[key].subs(z,0)
    discr=sp.expand(sp.discriminant(initial,Z))
    if d or e:
        assert sp.degree(discr,v)==1
    else:
        assert not discr.has(v) and sp.Poly(discr,u).LC()==6 and sp.degree(discr,u)==5
    sections=hp+[cols[key] for key in OLD if key!='66']
    matrix=[]
    for section in sections:
        shifted=section.subs(z,0)+t*Z*section.diff(z).subs(z,0)
        # Higher Z-Hensel corrections occur only from order two onward.
        poly=sp.Poly(shifted,t,u,v,Z,domain=sp.QQ)
        matrix.append(P.from_dict(dict(poly.terms())))
    orders=[all_matrix_rows(block,2,2,[]) for block in (matrix[:7],matrix[7:])]
    assert orders==[((0,)*6+(1,),1),((0,)*16+(1,)*6,6)]
    print('central original 7+22',d,e,'dense',dense,orders,flush=True)


def direct_original(d_int,v_int,dense=False):
    """Full 7+22 columns in the original coordinate order, including Hensel corrections."""
    field = sp.QQ.frac_field('A')
    R, t, X, F = ring('t,X,F',field)
    A = field.gens[0]
    d, v = field(d_int), field(v_int)
    b, a = R.one,R(A)
    x, f = t*X,t*F
    y = t*(F+3*t*X**2)/(4*A)
    h, s = 3*a*f-2*x*y,9*x*f-8*y*y
    hp = [b,a,x,y,f,h,s]
    source = products(hp)
    q = (s*s+t*t*(2*h+(d-6)*a*f+d*v*a*h/3)
         +t**3*(1-v*v*a*a+(a+1)*h+f*f+2*h*h+s*s))
    if dense:
        for i,(j,key) in enumerate(FREE):
            q += (-1)**(i%3)*(1+i%5)*t**j*source[key]
    assert min(m[0] for m in q)==3
    eq = R.from_dict({(i-3,j,k):c for (i,j,k),c in q.items()})
    root = R((v-1/A)/d)
    slope=d*A*(1+v*A)
    def layer(p,n):
        return R.from_dict({(0,j,k):c for (i,j,k),c in p.items() if i==n})
    def substitute(p,approx,cut):
        answer = R.zero
        for e in range(p.degree(F),-1,-1):
            coeff = R.from_dict({(i,j,0):c for (i,j,k),c in p.items() if k==e})
            answer = R.from_dict({m:c for m,c in (answer*approx+coeff).items() if m[0]<cut})
        return answer
    cut=5
    assert layer(eq,0)==R(slope)*(F-root)
    for n in range(1,cut-1):
        root -= t**n*layer(substitute(eq,root,n+1),n)/slope
    assert not substitute(eq,root,cut-1)
    sections = hp+[source[key] for key in OLD if key!='66']
    maps = [substitute(p,root,cut) for p in sections]
    denominator=field.field.ring.one
    for p in maps:
        for c in p.values():
            denominator=denominator.lcm(c.denom)
    cleared=[]
    for p in maps:
        matrix={}
        for (i,j,k),c in p.items():
            assert k==0
            common_numerator=c.numer*denominator.exquo(c.denom)
            for (a_power,),entry in common_numerator.items():
                matrix[(i,a_power,j,0)]=entry
        cleared.append(P.from_dict(matrix))
    orders = [all_matrix_rows(matrix,cut,cut,[]) for matrix in (cleared[:7],cleared[7:])]
    assert orders == [(LINEAR,7),(QUADRATIC,44)]
    print('original 7+22',d_int,v_int,'dense',dense,'denominator degree',denominator.degree(),orders,flush=True)


def smooth_assigned_example():
    # The singular locus of this projective rational fibre specializes properly.
    # The three ideal checks are over the algebraic closure of F_7 via [1].
    A,x,y,u,v=sp.symbols('A x y u v')
    f=4*A*y-3*x*x
    h=3*A*f-2*x*y
    z=9*x*f-8*y*y
    def quad(b,a,f,h,s):
        return 2*s*s+3*(b+a)*h+b*b-a*a+f*f+2*h*h
    for chart in ((1,A,f,h,z),(z,h,x,A,1)):
        q=sp.expand(quad(*chart))
        ideal=[q]+[q.diff(w) for w in (A,x,y)]
        assert list(sp.groebner(ideal,A,x,y,modulus=7,order='grevlex',method='f5b'))==[1]
    b0=3*v*u-3*u**5/4
    q0=quad(b0,v,u,1,0)
    ideal=[sp.Poly(p,u,v,domain=sp.QQ).clear_denoms(convert=True)[1].as_expr()
           for p in (b0,q0,q0.diff(u),q0.diff(v))]
    assert list(sp.groebner(ideal,u,v,modulus=7,order='grevlex'))==[1]
    assert quad(0,1,0,0,0)==-1
    print('assigned rational fibre t=1: three unit Jacobian ideals modulo 7; last point misses the quadric',flush=True)


def next_hyperplane():
    a,x,y = sp.symbols('a x y')
    h = 3*a*(4*a*y-3*x**2)-2*x*y
    s = 9*x*(4*a*y-3*x**2)-8*y*y
    W = s+h
    assert sp.hessian(W,(x,y)).subs({a:0,x:0,y:0}).det()==-4
    xjet,yjet = sp.Integer(0),sp.Integer(0)
    linear = sp.Matrix([[0,-2],[-2,-16]])
    for n in range(1,5):
        derivative = sp.Matrix([sp.expand(W.diff(z).subs({x:xjet,y:yjet})).coeff(a,n) for z in (x,y)])
        dx,dy = -linear.inv()*derivative
        xjet += dx*a**n
        yjet += dy*a**n
    assert sp.expand(xjet).coeff(a,2)==6 and sp.expand(yjet).coeff(a,3)==-54
    assert sp.series(W.subs({x:xjet,y:yjet}),a,0,6).removeO()==-324*a**5
    print('next central hyperplane s+h: transverse Hessian -4, critical value -324*a^5+O(a^6)')
    t,B,X,H=sp.symbols('t B X H')
    b,x,h=t*B,t*X,t**2*H
    # Exact inverse f=(2*b*h+3*x^3)/(6-b*x), truncated beyond t^5.
    f=t**3*(2*B*H+3*X**3)*(sp.Rational(1,6)+t**2*B*X/36)
    y=(b*f+3*x*x)/4
    s=3*x*h-2*y*f
    source=products([b,sp.Integer(1),x,y,f,h,s])
    fixed=(s+h)**2+t*(h+t*b)**2
    def coeff(q,n):
        return sp.expand(q).coeff(t,n)
    assert coeff(fixed,4)==H**2 and coeff(fixed.subs(H,0),5)==B**2
    layers=[{}, {}, {}]
    for j,key in TAGS:
        for slot,(power,original) in enumerate([(3,source[key]),(4,source[key]),(5,source[key].subs(H,0))]):
            value=coeff(original,power-j)
            if value:
                layers[slot][(j,key)]=value
    assert layers==[{(3,'11'):1},{(2,'15'):H,(3,'12'):X},
                    {(2,'14'):X**3/2,(3,'13'):3*X**2/4}]
    print('next original infinity chart: all 38 t^3,t^4 and critical t^5 layers',layers)



if __name__ == '__main__':
    systems()
    leading_columns()
    line_certificates()
    on_central_surface()
    next_hyperplane()
    smooth_assigned_example()
    for d,e,dense in [(6,6,False),(6,6,True),(0,0,True)]:
        direct_central(d,e,dense)
    for d_value,v_value,dense in [(6,1,False),(6,1,True),(-3,2,False),(5,0,True)]:
        direct_original(d_value,v_value,dense)

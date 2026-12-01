"""Exact original equations, derivatives, coefficient spaces and paired DVR maps.

Run from the repository root with Python and SymPy. P is Q[t,v,w,U].
A negative exponent is used only for a residue-field unit explicitly inverted
in a selected chart. No roots are split over an algebraic closure of a residue
field in the original-prime or volume tests.
"""

from collections import Counter

import sympy as sp
from sympy.polys.rings import ring

from round026_coupled import P, U, all_matrix_rows, slice_t, split_u, t, trunc, v, w
from round029_swapped import OLD, TAGS, combine, hyperplanes, matrix, products
from round029_swapped import reduce_section, shifted_down, systems


def inverse_unit(unit, cut):
    value = P.one
    for _ in range(cut):
        value = trunc(1+(1-unit)*value, cut)
    return value


def substitute_root(poly, root, cut):
    result = P.zero
    for exponent in range(poly.degree(U), -1, -1):
        result = trunc(result*root+split_u(poly, exponent), cut)
    return result


def simple_root(equation, initial, inverse_derivative, cut):
    root = initial
    for i in range(1, cut):
        coefficient = slice_t(substitute_root(equation, root, i+1), i)
        root -= t**i*coefficient*inverse_derivative
    assert not substitute_root(equation, root, cut)
    return root


def original_chart(base, x, y, normal, cut):
    jac = 1+4*y
    a = trunc((normal-1-base-x+3*x*x)*inverse_unit(jac, cut), cut)
    hp = [trunc(z, cut) for z in hyperplanes(a, x, y)]
    assert not trunc(jac*a.diff(U)-normal.diff(U), cut)
    assert not trunc(1+a+x+hp[4]+base-normal, cut)
    return hp


def diagnostic(hp, base, normal):
    _, a, _, _, f, h, s = hp
    return s*s+base*normal**2+base**3*((a+1)*h+f*f+2*h*h+s*s)


def sections(hp):
    prods = products(hp)
    return hp, [prods[k] for k in OLD if k != '66']


def paired_maps(section_lists, reduce, cut, multiplicity=1):
    if multiplicity == 1:
        return [all_matrix_rows([reduce(z) for z in columns], cut, cut, [])
                for columns in section_lists]
    # Source scalars are series in the ORIGINAL base, with shifts of size m.
    # Coefficients within every residue layer are eliminated over Q, or C after
    # scalar extension. A common sign on each shifted column has no effect.
    answer = []
    for columns in section_lists:
        echelon = {}
        for column in columns:
            polynomial = reduce(column)
            for shift in range(0, cut, multiplicity):
                col = {(i+shift, a, b, u): c for (i, a, b, u), c in polynomial.items()
                       if i+shift < cut}
                while col:
                    key = min(col)
                    coefficient = col[key]
                    if key not in echelon:
                        echelon[key] = {k: c/coefficient for k, c in col.items()}
                        break
                    for k, c in echelon[key].items():
                        updated = col.get(k, 0)-coefficient*c
                        if updated:
                            col[k] = updated
                        else:
                            col.pop(k, None)
        graded = Counter(k[0]//multiplicity for k in echelon)
        defects = [len(columns)-graded[i] for i in range(cut//multiplicity)]
        assert defects[-1] == 0 and all(a >= b for a, b in zip(defects, defects[1:]))
        orders = tuple(sorted(sum(d > j for d in defects) for j in range(len(columns))))
        answer.append((orders, sum(orders)))
    return answer


def display(name, answer, expected):
    assert tuple(row[1] for row in answer) == expected
    print(name, answer)


def kernels_and_stationary():
    systems()
    cut = 10
    hp = original_chart(t, t*v, t*w, t*U, cut)
    _, a, x, y, f, h, s = hp
    fields = products(hp)
    cols = [t**j*fields[k] for j, k in TAGS]
    assert all(not trunc(z, 3) for z in cols)
    initial = [slice_t(z, 3) for z in cols]
    assert {key: z for key, z in zip(TAGS, initial) if z} == {
        (1,'44'): 16*w*w, (1,'45'): -48*w*w, (1,'55'): 144*w*w,
        (2,'14'): 4*w, (2,'15'): -12*w, (3,'11'): P.one}
    first = [slice_t(z, 4) for z in cols]
    assert all(all(sum(m[1:]) <= 3 for m in z) for z in first)
    leading_map = matrix(initial)
    assert leading_map.rank() == 3
    lower = [combine(k, [split_u(z,0) for z in first]) for k in leading_map.nullspace()]
    support = sorted(set().union(*(p.keys() for p in lower)))
    assert set(support) == {(0, 0, 1, 0),(0, 0, 2, 0),(0, 0, 3, 0),
                            (0, 1, 0, 0),(0, 1, 1, 0),(0, 1, 2, 0)}
    assert matrix(lower, support).rank() == 6
    sigma = -w*(36*v+8*w)
    assert slice_t(s, 2) == sigma
    # Every derivative here is formed in the unchanged affine hull, before
    # evaluating in the true chart. Test all 38 columns and the fixed equation.
    standard = products(hyperplanes(v,w,U))
    def eval_affine(poly, stop):
        return trunc(sum((c*a**i*x**j*y**k for (_,i,j,k),c in poly.items()),P.zero),stop)
    jac = 1+4*y
    for (j, key), col in zip(TAGS, cols):
        assert not trunc(jac*col.diff(U)-t**(j+1)*eval_affine(standard[key].diff(v),7), 8)
    q = diagnostic(hp,t,t*U)+t*f*f+t**2*a*f
    eq = shifted_down(trunc(q,cut),3)
    fa,ha,sa = 4*y,24*a*y-9*x*x,36*x*y
    qa = (2*s*sa+2*t*t*U*jac+t**3*(h+(a+1)*ha+2*f*fa+4*h*ha+2*s*sa)
          +2*t*f*fa+t**2*(f+a*fa))
    assert not trunc(t**2*jac*eq.diff(U)-qa,7)
    phi=P.zero
    for _ in range(6):
        phi=-substitute_root(eq.diff(U)-2*U,phi,6)/2
    assert not substitute_root(eq.diff(U),phi,6)
    assert slice_t(phi,1) == 16*w*w+4*w
    print('all original kernels; first ranks 3 and 6; 38 chain-rule tests; stationary drift',slice_t(phi,1))


def plane_and_quadrics():
    u, z, a = sp.symbols('u z a')
    x=(2*a*z+3*u**3)/(6-u*z)
    y=(x*z+3*u**2)/4
    x0=3*a*u-2*x*y
    hull=(x0*u-4*a*y+3*x**2,x0-3*a*u+2*x*y,x0*z-9*x*u+8*y**2,
          a*z-3*x+2*y*u,x*z-4*y+3*u*u)
    assert all(sp.cancel(f)==0 for f in hull)
    on_plane=sp.expand((x0+a+x+u).subs(z,0))
    assert sp.expand(on_plane-((1+3*u)*a+u**3/2+u-3*u**5/4))==0
    assert on_plane.subs(u,-sp.Rational(1,3))==-sp.Rational(113,324)
    A,B,C,D,E,F,K,Y=sp.symbols('A B C D E F K Y')
    rad=1296*K*K*Y*Y+K*(A+B*Y+C*Y**2)+Y*(D+E*Y+F*Y**2)
    disc=sp.discriminant(rad,K)
    assert sp.factor(disc.subs({A:0,B:0,D:0,F:0,E:C*C/5184}))==0
    assert sp.expand(rad.subs({A:0,B:0,D:0,F:0,E:C*C/5184})-Y*Y*(36*K+C/72)**2)==0
    cut=8
    hp=original_chart(t,t*v,t*w,t*U,cut)
    _,a,x,y,f,h,s=hp
    g=sp.Rational(113,27)
    b=[P.one, x+2*y/9, y, t*U+g*y]
    ff,hh=f+4*y+4*t*y,h+3*f-12*t*y
    ky=-s/36
    b += [-(ff+hh/3)/3+2*ky/9, ky, -hh/12+5*ky/6]
    K1,Y1,L1=v+2*w/9,w,U+g*w
    weights=[0,1,1,1,2,2,2]
    assert [slice_t(q,i) for q,i in zip(b,weights)]==[P.one,K1,Y1,L1,K1**2,K1*Y1,Y1*L1]
    keys='00 01 02 03 11 12 13 22 23 33 14 24 34 25 35 26 36 44 45 46 55 56 66'.split()
    original=hyperplanes(v,w,U)
    _,a,x,y,f,h,s=original
    h0=h+3*f
    ky=-s/36
    global_b=[P.one,x+2*y/9,y,1+a+x+f+g*y,-(f+4*y+h0/3)/3+2*ky/9,ky,-h0/12+5*ky/6]
    assert matrix([products(global_b)[k] for k in keys]).rank()==23
    print('exterior chart, collapsed value, quartic square criterion, actual full 23-product basis')


def first_plane_sections():
    cut=7
    hp=original_chart(t,t*v,t*w,t*U,cut+3)
    _,a,_,_,f,_,_=hp
    source=sections(hp)
    base=diagnostic(hp,t,t*U)
    g=sp.Rational(113,27)
    for name, addition, expected in (
            ('nonsquare linear H',t**2*a*f,(9,57)),
            ('nonsquare conic',t*f*f+t**3*a*a,(9,57)),
            ('nonsquare resonance',-t*g*g*f*f/16+t**3*a*a,(9,58))):
        eq=shifted_down(trunc(base+addition,cut+3),3)
        display(name,paired_maps(source,lambda p: reduce_section(p,eq,cut),cut),expected)
    inv_y=P.from_dict({(0,0,-1,0):P.domain.one})
    for name, addition, rad, inv_rad, expected in (
            ('split constant',-t**3*a*a,P.one,P.one,(10,65)),
            ('split meeting on Y=0',-t*f*f/16,w,inv_y,(10,68))):
        eq=shifted_down(trunc(base+addition,cut+3),3)
        for sign in (1,-1):
            root=simple_root(eq,sign*rad,sign*inv_rad/2,cut)
            display(name+' '+str(sign),paired_maps(source,lambda p: substitute_root(p,root,cut),cut),expected)


def tangent_sections():
    for name,base,x,y,D,level,m,cut in (
            ('second tangent',t,t*(-2*v/9+t*w),t*v,t**2*U,5,1,8),
            ('first tangent',t**2,t**2*v,t**4*w,t**5*U,12,2,14)):
        hp=original_chart(base,x,y,D,cut+level)
        eq=shifted_down(trunc(diagnostic(hp,base,D),cut+level),level)
        init=slice_t(eq,0)
        required=(U**2+sp.Rational(1064,3)*v*v-12*v if m==1 else
                  U**2+(4*w+3*v*v)*(81*v*v*(4*w+3*v*v)-3*(1+v)))
        assert init==required
        display(name,paired_maps(sections(hp),lambda p: reduce_section(p,eq,cut),cut,m),(13,84))
    # On the generic doubled initial plane this choice of uniformizer is in the
    # completed original prime. Its other sign induces the same original prime.
    cut=10
    base=-t**2
    hp=original_chart(base,base*(v-2*w/9),base*w,base*t*U,cut+8)
    eq=shifted_down(trunc(-diagnostic(hp,base,base*t*U),cut+8),8)
    assert slice_t(eq,0)==U*U-1296*v*v*w*w
    inv=P.from_dict({(0,-1,-1,0):P.domain.one})/72
    root=simple_root(eq,36*v*w,inv,cut)
    display('doubled first plane',paired_maps(sections(hp),lambda p: substitute_root(p,root,cut),cut,2),(9,57))


def boundary_sections(linear_numerator):
    # The unramified root on the original line is unique and rational.
    # All t-slices use rational functions of A, then ONE common residue
    # denominator is cleared for the entire pair of matrices.
    field=sp.QQ.frac_field('A')
    ring0,t0,X,V=ring('t,X,V',field)
    A=field.gens[0]
    a=ring0(A)
    x=t0*X
    y=t0*V/A
    f=4*a*y-3*x*x
    h=3*a*f-2*x*y
    s=9*x*f-8*y*y
    hp=[ring0.one,a,x,y,f,h,s]
    factor=1+a if linear_numerator else ring0.one
    independent=1-a*a if linear_numerator else ring0.one
    q=s*s+2*t0*t0*factor*f+t0**3*(independent+(a+1)*h+f*f+2*h*h+s*s)
    eq=ring0.from_dict({(i-3,j,k):c for (i,j,k),c in q.items()})
    def layer(poly,i):
        return ring0.from_dict({(0,j,k):c for (p,j,k),c in poly.items() if p==i})
    def sub(poly,root,cut):
        ans=ring0.zero
        for exp in range(poly.degree(V),-1,-1):
            coefficient=ring0.from_dict({(i,j,0):c for (i,j,k),c in poly.items() if k==exp})
            ans=ring0.from_dict({m:c for m,c in (ans*root+coefficient).items() if m[0]<cut})
        return ans
    cut=5
    root=ring0((A-1)/8) if linear_numerator else -ring0.one/8
    assert layer(eq,0)==8*factor*V+independent
    for i in range(1,cut):
        root-=t0**i*layer(sub(eq,root,i+1),i)/(8*factor)
    assert not sub(eq,root,cut)
    full=hp+[hp[int(k[0])]*hp[int(k[1])] for k in OLD if k!='66']
    coeffs=[sub(q,root,cut) for q in full]
    denominator=field.field.ring.one
    for q in coeffs:
        for c in q.values():
            denominator=denominator.lcm(c.denom)
    lifted=[]
    for q in coeffs:
        col={}
        for (i,j,k),c in q.items():
            num=c.numer*denominator.exquo(c.denom)
            for (p,),value in num.items():
                col[i,p,j,k]=value
        lifted.append(P.from_dict(col))
    answer=paired_maps((lifted[:7],lifted[7:]),lambda q:q,cut)
    display('X4 single root '+str(linear_numerator),answer,(7,44) if linear_numerator else (8,50))


def infinity_and_boundary_layers():
    B,x,h=sp.symbols('B x h')
    f=(2*B*h+3*x**3)/(6-B*x)
    y=(B*f+3*x*x)/4
    s=3*x*h-2*y*f
    eqs=(B*f-4*y+3*x*x,B*h-3*f+2*x*y,B*s-9*x*f+8*y*y,
         s-3*x*h+2*y*f,x*s-4*y*h+3*f*f)
    assert all(sp.cancel(z)==0 for z in eqs)
    # The Laurent unit at the generic original line is A=v. The new normal
    # is F=f/t=U itself, so the correction of degree two in X=w is intrinsic.
    ia=P.from_dict({(0,-1,0,0):P.domain.one})
    hp=hyperplanes(v,t*w,t*(U+3*t*w*w)*ia/4)
    assert hp[4]==t*U
    pp=products(hp)
    for j,k in TAGS:
        next_term=slice_t(t**j*pp[k],4)
        assert all(m[2] <= 1 for m in next_term)
    sq=hp[6]**2+t*(hp[4]+t)**2
    assert sp.expand(slice_t(sq,4).as_expr()).coeff(sp.Symbol('w'),2)==81*sp.Symbol('U')**2
    # Both finite short flags in the diagnostic are tested, including their
    # origin intercept. On them the critical derivative correction is later.
    for X,Y,order,expected in ((t*v,t+t*t*w,2,12*P.one),
                               (t*v,t*t*w,3,12*w),
                               (t*w-2*t*v/9,t*v,2,12*v)):
        hp=original_chart(t,t*X,t*Y,t*U,12)
        eq=shifted_down(trunc(diagnostic(hp,t,t*U),12),3)
        phi=P.zero
        for _ in range(7):
            phi=-substitute_root(eq.diff(U)-2*U,phi,7)/2
        b=shifted_down(-substitute_root(eq,phi,7),1)
        assert not trunc(b,order) and slice_t(b,order)==expected
    print('infinity chart, all 38 boundary fourth layers, both short tangent flags')


def boundary_uniform_index():
    bt=sp.symbols('t')
    B=sp.symbols('b0:7')
    b0,a,x,b3,b4,b5,b6=B
    y=(bt*b0-b3)/8
    h=3*(b4-bt*a)/2
    f=b6+bt*(a-b0)/2
    s=9*(b5-bt*x-bt**2*b0/36+bt*b3/18)/2
    hp=[b0,a,x,y,f,h,s]
    omitted='04 05 13 15 16 34'.split()
    def row(q):
        poly=sp.Poly(q,B)
        return [poly.coeff_monomial(B[int(k[0])]*B[int(k[1])]) for k in omitted]
    hull=[b0*f-4*a*y+3*x*x,b0*h-3*a*f+2*x*y,b0*s-9*x*f+8*y*y,
          a*s-3*x*h+2*y*f,x*s-4*y*h+3*f*f]
    mat=sp.Matrix([row(q) for q in hull])
    cof=sp.Matrix([(-1)**(5+i)*mat[:,[j for j in range(6) if j!=i]].det() for i in range(6)])
    unit=-sp.Rational(729,32)
    assert cof==unit*sp.Matrix([1,0,0,0,sp.Rational(1,2),-bt])
    def determinant(q):
        return sp.expand((sp.Matrix(row(q)).T*cof)[0])
    base=s*s+2*bt**2*(b0+a)*f+bt**3*(b0*b0-a*a)
    assert determinant(base)==unit*bt**2
    fixed={(1,'44'),(1,'45'),(1,'55'),(2,'14'),(2,'15'),(3,'11')}
    for j,k in TAGS:
        if (j,k) not in fixed:
            product=y*y+b0*s/8 if k=='k' else hp[int(k[0])]*hp[int(k[1])]
            assert sp.rem(determinant(bt**j*product),bt**3,bt)==0
    selected='00 01 11 03 14 33 44 23 02 12 24 45 35 22 25 55 36 06 46 26 56 66'.split()
    assert len(set(selected))==22
    weights=(0,0,1,1,1,2,2)
    assert sum(weights[int(k[0])]+weights[int(k[1])] for k in selected)==46
    A=sp.symbols('A')
    C=(A-1)**2/(A+1)
    leading=[1,A,A**2,C/A,C,A**2*C]
    basis=[sp.Poly(sp.cancel(p*A*(A+1)),A) for p in leading]
    assert sp.Matrix([[p.nth(i) for p in basis] for i in range(6)]).rank()==6
    print('32-parameter original line, weights 46, exact quotient index 2, original pair (7,44)')


if __name__=='__main__':
    kernels_and_stationary()
    plane_and_quadrics()
    first_plane_sections()
    tangent_sections()
    infinity_and_boundary_layers()
    boundary_uniform_index()
    boundary_sections(False)
    boundary_sections(True)

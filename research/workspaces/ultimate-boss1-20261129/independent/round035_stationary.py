"""Exact original-column checks for independent round 035. Run with python -B."""

from collections import Counter

import sympy as sp

from round029_swapped import ALL, OLD, TAGS, products, systems


OMIT = {(3, '11'), (3, '12'), (3, '13'), (2, '14'), (2, '15')}
FREE = [tag for tag in TAGS if tag not in OMIT]
ONE = sp.Integer(1)
t, B, X, H = sp.symbols('t B X H')
u, v, z = sp.symbols('u v z')


def first_layers():
    # The geometric series is the exact inverse through the largest layer
    # requested here. Every original column is retained independently.
    b, x, h = t*B, t*X, t**2*H
    f = t**3*(2*B*H+3*X**3)*(ONE/6+t**2*B*X/36)
    y = (b*f+3*x**2)/4
    s = 3*x*h-2*y*f
    cols = products([b, ONE, x, y, f, h, s])
    source = {'fixed': (s+h)**2+t*(h+t*b)**2}
    source.update({str(j)+key: t**j*cols[key] for j, key in FREE})
    as_poly = {key: sp.Poly(q,t,H) for key,q in source.items()}

    def layer(n, power):
        return {key: q.coeff_monomial(t**n*H**power) for key,q in as_poly.items()
                if q.coeff_monomial(t**n*H**power)}

    assert layer(4,2) == {'fixed':1}
    assert layer(5,0) == {'fixed':B**2}
    assert layer(5,1) == {'fixed':2*B,'216':3*X,'225':X,'315':1}
    assert layer(5,2) == {'fixed':6*X+1,'155':1}
    assert layer(6,0) == {'2k':9*X**4/16,'314':X**3/2}
    assert layer(6,1) == {'145':X**3/2,'2k':3*B*X/8,'235':3*X**2/4,
                          '305':B,'314':B/3,'316':3*X,'325':X}
    assert layer(7,0) == {'144':X**6/4,'216':-3*X**5/4,'304':B*X**3/2,'333':9*X**4/16}
    assert len(FREE)==33 and len(TAGS)==38
    A,L,P,M,R=sp.symbols('A L P M R')
    phase = -t*L/2+t**2*(A*L-M)/2
    model = H**2+t*(B**2+L*H+A*H**2)+t**2*(P+M*H)+t**3*R
    assert sp.series(model.diff(H).subs(H,phase),t,0,3).removeO().expand()==0
    target = -B**2+t*(L**2/4-P)+t**2*(-R+M*L/2-A*L**2/4)
    assert sp.series(-model.subs(H,phase)/t-target,t,0,3).removeO().expand()==0

    # At B=0 the inverse is exact, the critical polynomial is quadratic.
    hp = [0, ONE, t*X, 3*t**2*X**2/4, t**3*X**3/2, t**2*H,
          3*t**3*X*H-3*t**5*X**5/4]
    cols = products(hp)
    fixed = sp.cancel(((hp[5]+hp[6])**2+t*hp[5]**2)/t**4)
    on_axis = [fixed]+[sp.cancel(t**j*cols[key]/t**4) for j,key in FREE]
    polys = [sp.Poly(q,H) for q in on_axis]
    assert max(q.degree() for q in polys)==2
    bounds=[max(sp.degree(q.nth(i),t) for q in polys) for i in (2,1,0)]
    assert bounds==[5,7,9]
    # The third residual on the three successive cancelled axis layers.
    indexed=dict(zip(FREE,polys[1:]))
    def axis_table(n,j):
        return {str(a)+key:sp.expand(poly.nth(j)).coeff(t,n) for (a,key),poly in indexed.items()
                if sp.expand(poly.nth(j)).coeff(t,n)}
    assert axis_table(4,0)=={'244':X**6/4,'316':-3*X**5/4}
    assert axis_table(2,1)=={'145':X**3/2,'235':3*X**2/4,'316':3*X,'325':X}
    A0,p0,c0 = [sp.Poly(fixed,H).nth(i) for i in (2,1,0)]
    assert sp.factor((p0**2-4*A0*c0)/(4*t)+9*t**6*X**10/16)==0
    print('33 independent columns; true critical layers through t^2; exact axis degrees',bounds,flush=True)


def exact_offsets():
    """Independently solve the full normal derivative after original offsets."""
    from sympy.polys.rings import ring

    R,T,U,Y,N=ring('t,X,Y,H',sp.QQ)
    def chop(q,cut):
        return R.from_dict({m:c for m,c in q.items() if m[0]<cut})
    def layer(q,i):
        return R.from_dict({(0,)+m[1:]:c for m,c in q.items() if m[0]==i})
    def subst(q,approx,cut):
        result=R.zero
        for j in reversed(range(q.degree(N)+1)):
            coeff=R.from_dict({m[:3]+(0,):c for m,c in q.items() if m[3]==j})
            result=chop(result*approx+coeff,cut)
        return result
    def leading(offset,coeffs,cut):
        b,x,h=T*offset,T*U,T**2*N
        inv=R.zero
        for j in range(cut+4):
            inv=chop((1+b*x*inv)/6,cut+4)
        f=chop((2*b*h+3*x**3)*inv,cut+4)
        y=chop((b*f+3*x*x)/4,cut+4)
        s=chop(3*x*h-2*y*f,cut+4)
        cols=products([b,R.one,x,y,f,h,s])
        q=chop((s+h)**2+T*(h+T*b)**2,cut+4)
        for (j,key),c in coeffs.items():
            q+=chop(c*T**j*cols[key],cut+4)
        assert min(m[0] for m in q)>=4
        S=R.from_dict({(m[0]-4,)+m[1:]:c for m,c in q.items()})
        residual=S.diff(N)-2*N
        phi=R.zero
        for j in range(cut):
            phi=-subst(residual,phi,cut)/2 if residual else R.zero
        assert not subst(S.diff(N),phi,cut)
        # -S(phi) is t times the text's D.
        delta=-subst(S,phi,cut)
        n=min(m[0] for m in delta)
        return n,layer(delta,n)
    generic={(3,'15'):1}
    assert leading(Y,generic,4)==(1,-Y**2)
    assert leading(T*Y,generic,4)==(2,R.one/4)
    assert leading(T*Y,{**generic,(2,'k'):1},4)==(2,R.one/4-9*U**4/16)
    branch={(1,'44'):-4}
    assert leading(T*Y,branch,5)==(3,U**6-Y**2)
    for sign in (1,-1):
        n,c=leading(sign*T*U**3+T**2*Y,branch,6)
        assert n==4 and c.diff(Y)==-2*sign*U**3
    assert leading(T**3*Y,{},9)==(7,-(Y+3*U**5/4)**2)
    assert leading(-3*T**3*U**5/4+T**4*Y,{},11)==(9,-(Y-9*U**6/4)**2)
    print('eight original finite offsets, critical leading orders and residue polynomials',flush=True)


def restored_line():
    A,a0,F=sp.symbols('A a0 F',nonzero=True)
    # Compute before specialization; terms beyond t^2 in y do not affect Q_4.
    a=a0+t*A
    x,f=t*X,t**2*F
    y=t**2*(F+3*X**2)/(4*a0)
    h,s=3*a*f-2*x*y,9*x*f-8*y*y
    hp=[ONE,a,x,y,f,h,s]
    p=products(hp)
    def coeff(q,n):
        return sp.Poly(q,t).nth(n)
    fixed=(s+h)**2+t*(h+t)**2
    assert sp.expand(coeff(fixed,4)-9*a0**2*F**2-6*a0*F)==0
    nonzero={str(j)+key:coeff(t**j*p[key],4) for j,key in TAGS
             if coeff(t**j*p[key],4)}
    assert nonzero=={'214':a0*F,'215':3*a0**2*F,'311':2*a0*A,'312':a0*X}
    print('all 38 restored columns at each finite simple line offset',flush=True)


def reversed_chart():
    h=z-1
    x=4*h*v-3*u**2
    a=3*h*x-2*u*v
    return [9*u*x-8*v**2, a, x, v, u, h, ONE]


def exterior():
    hp=reversed_chart()
    p=products(hp)
    b,a,x,y,f,h,s=hp
    C={str(j)+key:sp.Symbol('c'+str(j)+key) for j,key in TAGS}
    def coeff(j,key):
        return C[str(j)+key]
    def qj(j):
        return sum(coeff(j,key)*p[key] for jj,key in FREE if j==jj)
    P1=(h*h+qj(1)).subs(z,0)
    assert sp.expand(P1-(coeff(1,'44')*u**2+(coeff(1,'46')-coeff(1,'45'))*u+
                         1+coeff(1,'55')-coeff(1,'56')+coeff(1,'66')))==0
    R=(2*b*h+qj(2)).subs(z,0)
    E0=12*coeff(2,'16')+4*coeff(2,'25')-coeff(2,'35')+coeff(2,'36')
    E1=72-2*coeff(2,'16')-9*coeff(2,'k')/2
    F=(54-27*coeff(2,'k')/8)*u**3+(9*coeff(2,'16')+3*coeff(2,'25')+coeff(2,'44'))*u**2
    F+=(coeff(2,'46')-coeff(2,'45'))*u+coeff(2,'55')-coeff(2,'56')+coeff(2,'66')
    assert sp.expand(R-16*v**2-(E0+E1*u)*v-F)==0
    # Also verify the largest degree needed when the five positions are restored.
    Rall=R+coeff(2,'14')*(a*f).subs(z,0)+coeff(2,'15')*(a*h).subs(z,0)
    assert sp.degree(Rall,v)==2 and sp.degree(sp.expand(Rall).coeff(v),u)==2
    lambda0,lambda1,m,n,k = sp.symbols('lambda0 lambda1 m n k')
    eta=lambda0+lambda1*u
    Delta=eta**2-4*R
    epsilon=8*sp.I*v-(E0+E1*u)/(4*sp.I)
    assert sp.degree(sp.expand(Delta-epsilon**2),v)<=0
    assert sp.Poly(Delta-epsilon**2,u,v).coeff_monomial(u**3)==-216+27*coeff(2,'k')/2
    for offset,dd in [(m*u+n,3),(k*u**2+m*u+n,4)]:
        sections=[sp.expand(w.subs({z:0,v:offset})) for w in hp]
        b0,a0,*_=sections
        assert sp.degree(b0,u)==dd
        assert sp.degree(b0**2,u)==2*dd
        if dd==3:
            assert sp.Poly(b0**2,u).LC()==729
        else:
            assert sp.Poly(b0**2,u).LC()==64*k**4
        g3=[sp.expand(p[key].subs({z:0,v:offset})) for j,key in TAGS if j==3]
        assert max(sp.degree(w,u) for w in g3)<=2*dd-2
        assert max(sp.degree(w,u) for w in sections)<=dd
    assert sp.expand(2*b*h+16*p['k']-2*b*(h+s)-16*y*y)==0
    print('affine central quadratic, square locus, pole curve and all 19 cubic-column bounds',flush=True)


def shifted_orders(series):
    """Constant-field sparse elimination, with every original base shift."""
    cut=len(series[0])
    echelon={}
    for layers in series:
        for shift in range(cut):
            col={(i+shift,)+mon:c for i,layer in enumerate(layers[:cut-shift])
                 for mon,c in layer.items() if c}
            while col:
                lead=min(col)
                coeff=col[lead]
                if lead not in echelon:
                    echelon[lead]={mon:c/coeff for mon,c in col.items()}
                    break
                for mon,c in echelon[lead].items():
                    new=col.get(mon,0)-coeff*c
                    if new:
                        col[mon]=new
                    else:
                        col.pop(mon,None)
    occupied=Counter(mon[0] for mon in echelon)
    missing=[len(series)-occupied[i] for i in range(cut)]
    assert missing[-1]==0
    assert all(a>=b for a,b in zip(missing,missing[1:]))
    return tuple(sum(d>j for d in missing) for j in reversed(range(len(series))))


def direct_sections(split, sign=1):
    hp=reversed_chart()
    b,a,x,y,f,h,s=hp
    G3=(a+b)*h+f*f+2*h*h+s*s
    p=products(hp)
    cols=hp+[p[key] for key in OLD if key!='66']
    assert len(cols)==29
    J=sp.Symbol('J')
    if split:
        # Q/t^2 after z=tZ is Z^2+16v^2+t F(tZ,Z).
        r=sign*4*sp.I*v
        F=2*b*J+b*b+G3
        F0=F.subs({z:0,J:r})
        r2=sp.cancel(-F0/(2*r))
        r3=sp.cancel(-(r2**2+F.diff(J).subs({z:0,J:r})*r2+
                       r*F.diff(z).subs({z:0,J:r}))/(2*r))
        common=v**3
    else:
        # At z=tZ the initial equation is J^2-2*b(0); discriminant 8*b(0).
        assert sp.discriminant(8*b.subs(z,0),v).expand()!=0
        r,r2,r3,common=J,0,0,1
    maps=[]
    for col in cols:
        poly=sp.Poly(col,z)
        c0,c1,c2,c3=[poly.nth(i) for i in range(4)]
        layers=[c0,c1*r]
        if split:
            layers.extend([c1*r2+c2*r**2,c1*r3+2*c2*r*r2+c3*r**3])
        maps.append([sp.Poly(sp.cancel(common*layer),u,v,J,domain=sp.QQ_I).rep.to_dict()
                     for layer in layers])
    got=[shifted_orders(maps[:7]),shifted_orders(maps[7:])]
    want=[(0,)*6+(2,),(0,)*16+(2,)*5+(3,)] if split else [(0,)*6+(1,),(0,)*16+(1,)*6]
    assert got==want
    print('complete original 7+22',('split '+str(sign)) if split else 'nonsplit',
          got,tuple(map(sum,got)),flush=True)


def smooth_examples():
    a,x,y,U,V=sp.symbols('a x y U V')
    f=4*a*y-3*x*x
    h=3*a*f-2*x*y
    s=9*x*f-8*y*y
    def quad(kind,b,a,x,y,f,h,s):
        W=h+s
        G3=(a+b)*h+f*f+2*h*h+s*s
        if kind=='fixed':
            return W**2+(h+b)**2+G3
        if kind=='nonsplit':
            return W**2+2*b*h+b*b+G3
        return W**2+2*b*W+16*y*y+b*b+G3
    for kind,prime in [('fixed',7),('nonsplit',7),('split',11)]:
        for chart in ([1,a,x,y,f,h,s],[s,h,f,y,x,a,1]):
            poly=sp.expand(quad(kind,*chart))
            eq=[poly]+[poly.diff(w) for w in (a,x,y)]
            assert list(sp.groebner(eq,a,x,y,modulus=prime,order='grevlex',method='f5b'))==[1]
        x0=U**3/2
        y0=3*U**2/4
        b0=3*V*U-2*x0*y0
        q0=quad(kind,b0,V,x0,y0,U,1,0)
        ideal=[sp.Poly(w,U,V).clear_denoms(convert=True)[1].as_expr()
               for w in (b0,q0,q0.diff(U),q0.diff(V))]
        assert list(sp.groebner(ideal,U,V,modulus=prime,order='grevlex'))==[1]
        hparam=sp.Symbol('hparam')
        assert quad(kind,0,1,0,0,0,hparam,0).diff(hparam).subs(hparam,0)==1
        print('three unit Jacobian ideals and remaining smooth point:',kind,prime,flush=True)


def next_tangent_pencil():
    A,U,V=sp.symbols('A U V')
    a,x,y=-t+t**3*A,t**2*U,t**2*V
    f=4*a*y-3*x**2
    h=3*a*f-2*x*y
    s=9*x*f-8*y**2
    cols=products([ONE,a,x,y,f,h,s])
    def low(q,n):
        return sp.Poly(q,t).nth(n)
    assert sp.expand(low(s+h,4)-V*(12-2*U-8*V))==0
    fixed=(s+h)**2+t*(a+h+t)**2
    assert low(fixed,7)==A**2
    maps={n:{str(j)+key:low(t**j*cols[key],n) for j,key in FREE
             if low(t**j*cols[key],n)} for n in [6,7]}
    assert maps[6]=={'304':-4*V}
    ex={'144':16*V**2,'216':8*V**2,'2k':-9*U*V/2,'305':12*V-2*U*V,
        '306':-8*V**2,'314':4*V,'333':V**2}
    assert {k:w for k,w in maps[7].items() if k!='304'}==ex
    assert sp.Poly(low(fixed.subs(A,0),8),U,V).coeff_monomial(U**2*V**2)==4
    assert all(sp.Poly(low(t**j*cols[key].subs(A,0),8),U,V).total_degree()<=3 for j,key in FREE)
    print('changed M=h+a at p: original t^6 and t^7 columns, fixed t^8 quartic',flush=True)


if __name__=='__main__':
    systems()
    first_layers()
    exact_offsets()
    restored_line()
    exterior()
    for mode,sign in [(False,1),(True,1),(True,-1)]:
        direct_sections(mode,sign)
    smooth_examples()
    next_tangent_pencil()

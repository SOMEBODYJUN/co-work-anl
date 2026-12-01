"""Independent all-parameter reconstruction for I30.

Only Root's own earlier hull basis and formal equation-division code is reused.
All translation and kernel assertions are polynomial identities, not sampling.
The geometric valuation and full-stratum arguments are in the bearing report.
"""
import json
import sympy as s
import k3_singular_hyperplane_root_checks_r28 as R
import k3_swapped_normal_root_checks_r29 as D

a,x,y,t,T,W,U=R.a,R.x,R.y,R.t,R.T,R.W,R.U
lam,eta,beta,drift=s.symbols('lambda eta beta drift')


def full_translation_functional(systems):
    xx=t**2*T;yy=beta*t**2+t**3*W
    chart={a:-t-lam*xx-eta*yy+drift*t**4,x:xx,y:yy}
    weights={(5,0,0):6*drift,(8,0,0):3,(8,1,0):12,
             (9,0,1):-2*beta,(9,1,1):-6*beta,(9,3,0):-8*beta,
             (10,0,2):beta**2,(10,3,1):8*beta**2,
             (8,0,1):-6*lam*beta,(9,0,2):12*lam*beta**2}
    def functional(q):
        poly=s.Poly(s.expand(q.subs(chart,simultaneous=True)),t,T,W)
        return s.expand(sum(c*poly.coeff_monomial(m) for m,c in weights.items()))
    assert all(functional(t**j*q)==0 for j,q in systems)
    z=R.hyperplanes[6]
    assert functional(z**2+t*(a+lam*x+eta*y+t)**2)==64*beta**4
    return {'all_parameters':'lambda, eta, beta, drift',
            'annihilated_columns':len(systems),'number_of_rows':len(weights),
            'fixed_value':'64 beta^4'}


def generators():
    f,h,z=R.hyperplanes[4:];normal=a+lam*x+eta*y+t
    return ([t*q for q in (f*z,h*h,h*z,z*z)]
            +[t**2*q for q in (f*h,f*z,h*h,h*z,z*z,y*z)]
            +[t**2*normal*q for q in (f,h,z)]
            +[t**3*q for q in (y*h,y*z,f*f,f*h,f*z,h*h,h*z,z*z)])


def constant_minor(matrix, rank):
    at_zero=matrix.subs({lam:0,eta:0})
    columns=at_zero.rref()[1];assert len(columns)==rank
    rows=at_zero[:,columns].T.rref()[1];assert len(rows)==rank
    value=s.expand(matrix.extract(rows,columns).det(method='domain-ge'))
    assert value!=0 and not value.free_symbols
    return {'rows':list(rows),'columns':list(columns),'determinant':str(value)}


def all_kernel_and_moving_point(systems):
    chart={a:-t-lam*t**2*T-eta*t**3*W+t**5*U,x:t**2*T,y:t**3*W}
    columns=[R.truncate(t**j*q.subs(chart,simultaneous=True),11) for j,q in systems]
    constraints,_=R.coefficient_matrix(columns,(t,T,W,U))
    lower=constant_minor(constraints,17)
    gen=generators();assert len(gen)==21
    assert all(R.truncate(q.subs(chart,simultaneous=True),11)==0 for q in gen)
    gmat,_=R.coefficient_matrix(gen,(t,a,x,y))
    independent=constant_minor(gmat,21)
    # All generators are in the original complete homogeneous kernel spaces.
    original=[t**j*q for j,q in systems]
    full,keys=R.coefficient_matrix(original+gen,(t,a,x,y))
    base=full[:,:38]
    assert base.rank()==38
    sol,_=base.gauss_jordan_solve(full[:,38:])
    assert base*sol==full[:,38:]
    point={a:-t,x:0,y:0}
    for q in gen+[R.hyperplanes[6]**2+t*(a+lam*x+eta*y+t)**2]:
        for variable in (None,a,x,y):
            assert s.expand((s.diff(q,variable) if variable is not None else q).subs(point))==0
    layers=[s.Poly(s.expand(q.subs(chart,simultaneous=True)),t).nth(11) for q in gen]
    image,monomials=R.coefficient_matrix(layers,(T,W,U))
    assert image.rank()==7
    return {'constant_rank17_minor':lower,'complete_kernel_dimension':21,
            'constant_generator_independence_minor':independent,
            'all_generators_in_complete_original_space':True,
            'leading_parameter_rank':7,
            'entire_family_value_and_three_fibre_derivatives_vanish':True}


def plane_and_square_locus():
    zz,uu,vv=s.symbols('z u v')
    xx=(2*vv*zz+3*uu**3)/(6-uu*zz);yy=(xx*zz+3*uu**2)/4
    x0=3*vv*uu-2*xx*yy
    relations=[x0*uu-4*vv*yy+3*xx**2,x0-3*vv*uu+2*xx*yy,
               x0*zz-9*xx*uu+8*yy**2,vv*zz-3*xx+2*yy*uu,
               xx*zz-4*yy+3*uu**2]
    assert all(s.cancel(q)==0 for q in relations)
    c0,c1,c2=s.symbols('c0 c1 c2')
    plane=(vv+lam*xx.subs(zz,0)+eta*yy.subs(zz,0))**2+c2*uu**2+c1*uu+c0
    assert s.diff(plane,vv,2)==2
    alpha,p,q,r,g,j,k=s.symbols('alpha p q r g j k')
    f=-4*W-3*T**2;h=-3*f-2*T*W;z=9*T*f-8*W**2
    psi=(alpha**2/4-k)*f**2-p*f*z-q*h**2-r*f*h-g*W*z-j*W*h
    assert s.Poly(psi.subs(W,0),T).nth(5)==-81*p
    assert s.Poly(psi.subs(p,0),W).nth(3)==8*g
    discr=s.Poly(s.discriminant(psi.subs({p:0,g:0}),W),T)
    assert discr.nth(4)==81*j**2
    assert s.expand(discr.nth(6)-36*(r**2+q*alpha**2-4*q*k))==0
    assert s.expand(psi.subs({p:0,g:0,j:0,q:0,r:0,k:alpha**2/4}))==0
    # All-rank face costs: the signs of both unbounded integer directions
    # and their base values establish the whole cone, not a finite k cutoff.
    terms=[(i,aa,bb) for i in range(7) for aa in range(7) for bb in range(4)
           if i+aa+2*bb<=6 and i+bb>=2]
    for i,aa,bb in terms:
        assert aa+bb-4<=0 and aa+2*bb-6<=0
        assert i+aa+2*bb-6<=0
        assert i-bb+aa//2+2*(aa+2*bb-6)<=0
    return {'homogeneous_hull_equations_checked':5,'global_plane_second_derivative':2,
            'square_locus':'p=g=j=0 and r^2=4(k-alpha^2/4)q',
            'zero_sublocus':'p=g=j=q=r=0 and k=alpha^2/4',
            'comparator_monomials':len(terms),'both_unbounded_integer_cones_checked_by_rays':True}


def unchanged_matrices():
    results=[]
    f,h,z=R.hyperplanes[4:]
    for ll,ee,curved in [(1,0,False),(-2,3,False),(1,0,True)]:
        xx=t**2*T;yy=t**3*W
        if curved:
            aa=R.truncate((-t-xx+3*xx**2+t**5*U)*sum((-4*yy)**j for j in range(9)),25)
        else:
            aa=-t-ll*xx-ee*yy+t**5*U
        chart={a:aa,x:xx,y:yy}
        normal=a+ll*x+ee*y+t+(f if curved else 0)
        actual_normal=s.expand(normal.subs(chart,simultaneous=True))
        assert R.truncate(actual_normal,24)==t**5*U
        equation=z**2+t*(normal+t*f)**2+t*f*z+t**2*f*h+t**3*x*z
        if ee:
            equation+=t**2*normal*h+t**3*z**2
        changed=s.Poly(R.truncate(equation.subs(chart,simultaneous=True),24),t)
        assert min(m[0] for m in changed.monoms())==11
        normalized=s.expand(changed.as_expr()/t**11)
        one=[p.subs(chart,simultaneous=True) for p in R.hyperplanes]
        two=[p.subs(chart,simultaneous=True) for pair,p in zip(R.quad_pairs,R.quadrics) if pair!=(6,6)]
        o1=D.elementary_orders(one,normalized,7);o2=D.elementary_orders(two,normalized,12)
        assert (sum(o1),sum(o2))==(25,159)
        if curved:
            old=s.Poly(s.expand(aa+xx+t),t)
            assert old.nth(4)==4*W+3*T**2 and old.nth(5)==U+4*T*W
        results.append({'lambda':ll,'eta':ee,'nonlinear_global_normal':curved,
                        'linear_orders':o1,'quadratic_orders':o2,'lengths':[25,159]})
    return results


def main():
    systems,dimensions=R.make_systems()
    print(json.dumps({'complete_global_kernel_dimensions':dimensions,
                      'all_parameter_translation':full_translation_functional(systems),
                      'full_kernel_and_moving_singularity':all_kernel_and_moving_point(systems),
                      'global_geometry_and_full_square_locus':plane_and_square_locus(),
                      'six_actual_section_matrices':unchanged_matrices(),
                      'scope':'Exact algebra; the written proof supplies the original valuation and universal geometric implications.'},indent=2))


if __name__=='__main__':
    main()

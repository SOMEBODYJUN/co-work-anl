"""Independent exact review calculations for the five-parameter nonlinear normal.

Reuse only Main's previously derived global basis and DVR elimination. Newton
inversion takes place in a truncated polynomial series ring over all parameters;
the original 38 columns are reconstructed from their actual affine polynomials.
The full geometric review states the domains and what these calculations prove.
"""
import json
import sympy as sp
from sympy.polys.rings import ring
import k3_singular_hyperplane_root_checks_r28 as H
import k3_swapped_normal_root_checks_r29 as D

R,T,W,U,B,C,L,E,G,M,K=ring('T,W,U,beta,drift,lambda,eta,gamma,mu,kappa',sp.QQ)
a,x,y,t=H.a,H.x,H.y,H.t


def atom(cut, degree, coefficient):
    return tuple(R(coefficient) if i==degree else R.zero for i in range(cut))


def add(*values):
    return tuple(map(sum,zip(*values)))


def scale(c,value):
    return tuple(c*v for v in value)


def mul(left,right):
    out=[R.zero]*len(left)
    for i,p in enumerate(left):
        if p:
            for j,q in enumerate(right[:len(left)-i]):
                if q:out[i+j]+=p*q
    return tuple(out)


def power(q,n):
    ans=atom(len(q),0,1)
    for _ in range(n):ans=mul(ans,q)
    return ans


def shift(q,n):
    return (R.zero,)*n+q[:len(q)-n]


def inv_unit(q):
    assert q[0]==1
    out=[R.one]
    for n in range(1,len(q)):
        out.append(-sum((q[i]*out[n-i] for i in range(1,n+1)),R.zero))
    assert mul(q,tuple(out))==atom(len(q),0,1)
    return tuple(out)


def chart(cut, translated):
    xx=atom(cut,2,T)
    yy=add(atom(cut,3,W),atom(cut,2,B if translated else 0))
    nn=add(atom(cut,5,U),atom(cut,4,C if translated else 0))
    xx2=mul(xx,xx);xy=mul(xx,yy);yy2=mul(yy,yy)
    linear=add(scale(4*G,yy),scale(-9*M,xx2),scale(36*K,xy))
    rhs=add(nn,atom(cut,1,-1),scale(-L,xx),scale(-E,yy),
            scale(3*G,xx2),scale(2*M,xy),scale(27*K,mul(xx2,xx)),scale(8*K,yy2))
    aa=rhs
    for _ in range(4):
        defect=add(aa,mul(linear,aa),scale(12*M,mul(yy,mul(aa,aa))),scale(-1,rhs))
        jac=add(atom(cut,0,1),linear,scale(24*M,mul(yy,aa)))
        aa=add(aa,scale(-1,mul(defect,inv_unit(jac))))
    assert not any(add(aa,mul(linear,aa),scale(12*M,mul(yy,mul(aa,aa))),scale(-1,rhs)))
    ff=add(scale(4,mul(aa,yy)),scale(-3,xx2))
    hh=add(scale(3,mul(aa,ff)),scale(-2,xy))
    ss=add(scale(9,mul(xx,ff)),scale(-8,yy2))
    assert add(aa,scale(L,xx),scale(E,yy),scale(G,ff),scale(M,hh),scale(K,ss),atom(cut,1,1))==nn
    return [atom(cut,0,1),aa,xx,yy,ff,hh,ss],nn


def substitute(poly,coordinates):
    cut=len(coordinates[0]); result=atom(cut,0,0)
    powers={(j,n):power(coordinates[j],n) for j in (1,2,3) for n in range(7)}
    for (i,j,k),coefficient in sp.Poly(poly,a,x,y).terms():
        result=add(result,scale(R(coefficient),mul(mul(powers[1,i],powers[2,j]),powers[3,k])))
    return result


def at(series,degree,ii,jj):
    return R.from_dict({(0,0,0)+mon[3:]:value for mon,value in series[degree].items()
                        if mon[:3]==(ii,jj,0)})


def universal_rows(systems):
    hp,nn=chart(11,True)
    cols=[shift(substitute(p,hp),n) for n,p in systems]
    functional={(5,0,0):6*C,(8,0,0):3,(8,1,0):12,(9,0,1):-2*B,
                (9,1,1):-6*B,(9,3,0):-8*B,(10,0,2):B**2,(10,3,1):8*B**2,
                (8,0,1):-6*L*B,(9,0,2):12*L*B**2}
    def apply(q):return sum((c*at(q,*key) for key,c in functional.items()),R.zero)
    assert all(apply(q)==0 for q in cols)
    assert apply(add(mul(hp[6],hp[6]),shift(mul(nn,nn),1)))==64*B**4
    return {'all_parameters':'beta, drift, lambda, eta, gamma, mu, kappa',
            'original_kernel_columns':len(cols),'annihilating_rows':10,'base_value':'64 beta^4',
            'inverse_method':'exact truncated Newton, residual checked identically'}


def universal_kernel(systems):
    hp,nn=chart(13,False)
    cols=[shift(substitute(p,hp),n) for n,p in systems]
    keys=sorted({(n,mon[0],mon[1]) for q in cols for n,z in enumerate(q[:11])
                 for mon in z if mon[2]==0})
    mat=sp.Matrix([[at(q,*key).as_expr() for q in cols] for key in keys])
    symbols=sp.symbols('lambda eta gamma mu kappa')
    special=mat.subs(dict.fromkeys(symbols,0))
    piv=special.rref()[1];assert len(piv)==17
    rows=special[:,piv].T.rref()[1]
    determinant=sp.expand(mat.extract(rows,piv).det(method='domain-ge'))
    assert determinant!=0 and not determinant.free_symbols
    ff,hh,ss=H.hyperplanes[4:]
    la,et,ga,mu,ka=symbols
    normal=a+la*x+et*y+ga*ff+mu*hh+ka*ss+t
    gen=([t*q for q in (ff*ss,hh**2,hh*ss,ss**2)]
         +[t**2*q for q in (ff*hh,ff*ss,hh**2,hh*ss,ss**2,y*ss)]
         +[t**2*normal*q for q in (ff,hh,ss)]
         +[t**3*q for q in (y*hh,y*ss,ff**2,ff*hh,ff*ss,hh**2,hh*ss,ss**2)])
    original=[t**n*q for n,q in systems]
    allmat,_=H.coefficient_matrix(original+gen,(t,a,x,y))
    base=allmat[:,:38]
    coefficients,_=base.gauss_jordan_solve(allmat[:,38:])
    assert base*coefficients==allmat[:,38:]
    assert mat*coefficients==sp.zeros(mat.rows,21)
    # Fixed original product pivots prove independence without specialization.
    gm=allmat[:,38:];g0=gm.subs(dict.fromkeys(symbols,0))
    grow=g0.T.rref()[1];assert len(grow)==21
    gdet=sp.expand(gm.extract(grow,range(21)).det(method='domain-ge'))
    assert gdet!=0 and not gdet.free_symbols
    point={a:-t,x:0,y:0}
    for q in gen+[ss**2+t*normal**2]:
        for v in (None,a,x,y):assert sp.expand((sp.diff(q,v) if v is not None else q).subs(point))==0
    return {'minor_determinant':str(determinant),'minor_rows':[keys[r] for r in rows],
            'minor_columns':list(piv),'generator_independence_determinant':str(gdet),
            'complete_dimension':21,'all_generators_in_original_space':True,
            'all_fibre_derivatives_at_original_moving_point_zero':True}


def concrete_series(parameters,cut):
    la,et,ga,mu,ka=parameters
    xx,yy,nn=atom(cut,2,T),atom(cut,3,W),atom(cut,5,U)
    xx2,xy,yy2=mul(xx,xx),mul(xx,yy),mul(yy,yy)
    linear=add(scale(4*ga,yy),scale(-9*mu,xx2),scale(36*ka,xy))
    rhs=add(nn,atom(cut,1,-1),scale(-la,xx),scale(-et,yy),scale(3*ga,xx2),
            scale(2*mu,xy),scale(27*ka,mul(xx2,xx)),scale(8*ka,yy2))
    aa=rhs
    for _ in range(5):
        defect=add(aa,mul(linear,aa),scale(12*mu,mul(yy,mul(aa,aa))),scale(-1,rhs))
        if not any(defect):break
        jac=add(atom(cut,0,1),linear,scale(24*mu,mul(yy,aa)))
        aa=add(aa,scale(-1,mul(defect,inv_unit(jac))))
    assert not any(add(aa,mul(linear,aa),scale(12*mu,mul(yy,mul(aa,aa))),scale(-1,rhs)))
    ff=add(scale(4,mul(aa,yy)),scale(-3,xx2))
    hh=add(scale(3,mul(aa,ff)),scale(-2,xy));ss=add(scale(9,mul(xx,ff)),scale(-8,yy2))
    jac=add(atom(cut,0,1),linear,scale(24*mu,mul(yy,aa)))
    assert mul(jac,tuple(z.diff(U) for z in aa))==atom(cut,5,1)
    assert add(aa,scale(la,xx),scale(et,yy),scale(ga,ff),scale(mu,hh),scale(ka,ss),atom(cut,1,1))==nn
    return [atom(cut,0,1),aa,xx,yy,ff,hh,ss],nn


def expression(series):
    return sum((q.as_expr()*t**i for i,q in enumerate(series)),sp.Integer(0))


def actual_matrices():
    results=[];tt,ww,uu=H.T,H.W,H.U
    for parameters in ((1,0,1,1,-2),(-2,3,2,-1,1)):
        hp,nn=concrete_series(parameters,24);_,_,xx,_,f,h,s=hp
        curved=add(nn,shift(f,1))
        equation=add(mul(s,s),shift(mul(curved,curved),1),shift(mul(f,s),1),
                     shift(mul(f,h),2),shift(mul(xx,s),3),shift(mul(nn,h),2),shift(mul(s,s),3))
        assert not any(equation[:11])
        normalized=expression(equation[11:])
        one=[expression(q) for q in hp]
        two=[expression(mul(hp[i],hp[j])) for i,j in H.quad_pairs if (i,j)!=(6,6)]
        o1=D.elementary_orders(one,normalized,7);o2=D.elementary_orders(two,normalized,12)
        assert (sum(o1),sum(o2))==(25,159)
        results.append({'parameters':parameters,'linear_orders':o1,'quadratic_orders':o2,'lengths':[25,159]})
    # Separate M=X3 boundary: the equation and residual quadratic are different.
    hp=H.coordinates(tt,t*ww,t*uu);_,aa,xx,yy,f,h,s=hp
    normalized=sp.expand((s*s+t*(yy+t)**2+t**2*aa*f+t**3*(aa*h+f*f+2*h*h+s*s))/t**3)
    two=[sp.expand(hp[i]*hp[j]) for i,j in H.quad_pairs if (i,j)!=(6,6)]
    o1=D.elementary_orders(hp,normalized,7);o2=D.elementary_orders(two,normalized,7)
    assert (sum(o1),sum(o2))==(6,38)
    results.append({'normal':'X3','linear_orders':o1,'quadratic_orders':o2,'lengths':[6,38]})
    return results


def main():
    systems,dims=H.make_systems()
    rows=universal_rows(systems)
    print(json.dumps({'phase':'all_parameter_translation_complete'}),flush=True)
    kernel=universal_kernel(systems)
    print(json.dumps({'phase':'all_parameter_kernel_complete'}),flush=True)
    matrices=actual_matrices()
    print(json.dumps({'kernel_dimensions':dims,'all_parameter_translation':rows,
                      'all_parameter_kernel':kernel,
                      'six_original_section_matrices':matrices,
                      'scope':'Exact algebra supplement; geometric exhaustion, splitting and original-field implications are checked in the written review.'},indent=2))


if __name__=='__main__':main()

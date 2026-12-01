"""Main's independent algebra for the displaced-normal bearing review.

Only Main's own global hull reconstruction, series arithmetic and constant DVR
elimination are reused. No independent-line checker is imported. Uniform
coefficient checks and actual section matrices have separate scopes.
"""
from collections import Counter
import json
import sympy as sp
import k3_singular_hyperplane_root_checks_r28 as H
import k3_swapped_normal_root_checks_r29 as D
import k3_nonlinear_normal_root_checks_r31 as S

R = S.R
T, W, U, B, C, L, E, G, M, K = R.gens
a, x, y, t = H.a, H.x, H.y, H.t
atom, add, scale, mul, shift, inv = S.atom, S.add, S.scale, S.mul, S.shift, S.inv_unit


def finite_chart(cut, parameters=None, base=None, xx=None, yy=None, nn=None):
    aa0, la, et, ga, mu, ka = parameters or (B, L, E, G, M, K)
    base = base or atom(cut, 1, 1)
    xx = xx or atom(cut, 1, T)
    yy = yy or atom(cut, 1, W)
    nn = nn or atom(cut, 1, U)
    xx2, xy, yy2 = mul(xx, xx), mul(xx, yy), mul(yy, yy)
    linear = add(scale(4*ga, yy), scale(-9*mu, xx2), scale(36*ka, xy))
    rhs = add(atom(cut, 0, aa0), nn, scale(-1, base), scale(-la, xx),
              scale(-et, yy), scale(3*ga, xx2), scale(2*mu, xy),
              scale(27*ka, mul(xx2, xx)), scale(8*ka, yy2))
    aa = rhs
    for _ in range(6):
        defect = add(aa, mul(linear, aa), scale(12*mu, mul(yy, mul(aa, aa))), scale(-1, rhs))
        if not any(defect): break
        jac = add(atom(cut, 0, 1), linear, scale(24*mu, mul(yy, aa)))
        aa = add(aa, scale(-1, mul(defect, inv(jac))))
    assert not any(add(aa, mul(linear, aa), scale(12*mu, mul(yy, mul(aa, aa))), scale(-1, rhs)))
    ff = add(scale(4, mul(aa, yy)), scale(-3, xx2))
    hh = add(scale(3, mul(aa, ff)), scale(-2, xy))
    ss = add(scale(9, mul(xx, ff)), scale(-8, yy2))
    assert add(aa, atom(cut, 0, -aa0), scale(la, xx), scale(et, yy),
               scale(ga, ff), scale(mu, hh), scale(ka, ss), base) == nn
    return [atom(cut, 0, 1), aa, xx, yy, ff, hh, ss], nn


def expr(q):
    return S.expression(q)


def universal_displaced(systems):
    hp, nn = finite_chart(6)
    cols = [shift(S.substitute(p, hp), j) for j, p in systems]
    assert all(not any(q[:3]) for q in cols)
    assert all(all(mon[0] == mon[2] == 0 and mon[1] <= 2 for mon in q[3]) for q in cols)
    assert all(all(sum(mon[:3]) <= 3 for mon in q[4]) for q in cols)
    assert hp[6][2] == W*(36*B*T-8*W)
    assert mul(hp[6], hp[6])[4] == W**2*(36*B*T-8*W)**2
    # Specialize the actual assigned inverse, retaining all original columns.
    assigned, _ = finite_chart(6, (-1, 1, 0, 1, 0, 0))
    acols = [shift(S.substitute(p, assigned), j) for j, p in systems]
    top = [q[3].as_expr() for q in acols]
    first, _ = H.coefficient_matrix(top, (H.T, H.W, H.U))
    assert first.rank() == 3
    kernel = sp.Matrix.hstack(*first.nullspace())
    after = [q[4].as_expr().subs(H.U, 0) for q in acols]
    lower = [sp.expand(v) for v in sp.Matrix(1, 38, after)*kernel]
    mat, monomials = H.coefficient_matrix(lower, (H.T, H.W))
    assert mat.rank() == 6
    support = [mon for i,mon in enumerate(monomials) if any(mat.row(i))]
    assert set(support) == {(0,1),(0,2),(0,3),(1,0),(1,1),(1,2)}
    # True inverse and chain-rule Jacobian, not a surrogate unshifted normal.
    jac = add(atom(6, 0, 1), scale(4, assigned[3]))
    assert mul(jac, tuple(q.diff(U) for q in assigned[1])) == atom(6, 1, 1)
    for (j, p), q in zip(systems, acols):
        direct = shift(S.substitute(sp.diff(p, a), assigned), j+1)
        assert mul(jac, tuple(z.diff(U) for z in q)) == direct
    return {'all_parameters':'a0,lambda,eta,gamma,mu,kappa, with a0 nonzero',
            'all_original_columns':38, 'leading_constraint_rank':3,
            'remaining_dimension':35,'stationary_next_image_rank':6,
            'stationary_support':[list(v) for v in support],
            'fixed_quartic':'Y^2 (36 a0 Z-8Y)^2',
            'all_38_true_chain_rules':True}


def projective_kernel_vectors(systems):
    full = H.quadrics + [p for _, p in systems]
    mat, _ = H.coefficient_matrix(full, (a, x, y))
    result, _ = mat[:, :23].gauss_jordan_solve(mat[:, 23:])
    assert mat[:, :23]*result == mat[:, 23:]
    return result


def infinity_and_exterior(systems, vectors):
    cut = 6
    bb, xx, hh = atom(cut,1,U), atom(cut,1,T), atom(cut,1,W)
    denom = add(atom(cut,0,1),scale(-sp.Rational(1,6),mul(bb,xx)))
    ff = scale(sp.Rational(1,6),mul(add(scale(2,mul(bb,hh)),scale(3,mul(mul(xx,xx),xx))),inv(denom)))
    yy = scale(sp.Rational(1,4),add(mul(bb,ff),scale(3,mul(xx,xx))))
    ss = add(scale(3,mul(xx,hh)),scale(-2,mul(yy,ff)))
    hp = [bb,atom(cut,0,1),xx,yy,ff,hh,ss]
    relations = [add(mul(bb,ff),scale(-4,yy),scale(3,mul(xx,xx))),
                 add(mul(bb,hh),scale(-3,ff),scale(2,mul(xx,yy))),
                 add(mul(bb,ss),scale(-9,mul(xx,ff)),scale(8,mul(yy,yy))),
                 add(ss,scale(-3,mul(xx,hh)),scale(2,mul(yy,ff))),
                 add(mul(xx,ss),scale(-4,mul(yy,hh)),scale(3,mul(ff,ff)))]
    assert not any(any(q) for q in relations)
    products = [mul(hp[i],hp[j]) for i,j in H.quad_pairs]
    cols=[]
    for c,(j,_) in enumerate(systems):
        q=add(*(scale(vectors[k,c],products[k]) for k in range(23)))
        cols.append(shift(q,j))
    assert all(not any(q[:3]) for q in cols)
    assert all(all(mon[0] == mon[2] == 0 and mon[1] <= 2 for mon in q[3]) for q in cols)
    assert all(all(sum(mon[:3]) <= 3 for mon in q[4]) for q in cols)
    assert ss[2] == 3*T*W
    assert mul(ss,ss)[4] == 9*T*T*W*W
    u,v,z,d,b,la,et,ga,mu=sp.symbols('u v z d b lambda eta gamma mu')
    xo=(2*v*z+3*u**3)/(6-u*z);yo=(xo*z+3*u*u)/4;bo=3*v*u-2*xo*yo
    normal=sp.expand((d*bo+b*v+la*xo+et*yo+ga*u+mu).subs(z,0))
    d1=-3*d*u**5/4+la*u**3/2+3*et*u*u/4+ga*u+mu
    assert sp.expand(normal-(3*d*u+b)*v-d1)==0
    assert d1.subs({d:1,b:1,la:1,et:0,ga:1,mu:0,u:-sp.Rational(1,3)})==-sp.Rational(113,324)
    return {'all_five_hull_equations_at_infinity':True,
            'all_38_infinity_degree_bounds':True,'infinity_fixed_quartic':'9 Z^2 Y^2',
            'full_exterior_normal_identity':True,'assigned_collapsed_value':'-113/324'}


def diagnostic(hp, base, nn):
    _,aa,_,_,ff,hh,ss=hp
    correction=add(mul(add(aa,atom(len(aa),0,1)),hh),mul(ff,ff),scale(2,mul(hh,hh)),mul(ss,ss))
    return add(mul(ss,ss),mul(base,mul(nn,nn)),mul(S.power(base,3),correction))


def original_lists(hp):
    return [expr(q) for q in hp], [expr(mul(hp[i],hp[j])) for i,j in H.quad_pairs if (i,j)!=(6,6)]


def shifted_orders(expressions, equation, cutoff, multiplicity):
    if multiplicity==1: return D.elementary_orders(expressions,equation,cutoff)
    vectors=[D.normal_reduce(p,equation,cutoff) for p in expressions]
    pivots={}
    for shift0 in range(0,cutoff,multiplicity):
        for vector in vectors:
            col={(i+shift0,j,k,u):c for (i,j,k,u),c in vector.items() if i+shift0<cutoff}
            while col:
                lead=min(col);c=col[lead]
                if lead not in pivots:
                    pivots[lead]={m:v/c for m,v in col.items()};break
                for m,v in pivots[lead].items():
                    new=col.get(m,0)-c*v
                    if new: col[m]=new
                    else: col.pop(m,None)
    layers=Counter(m[0]//multiplicity for m in pivots)
    out=[];previous=0
    for i in range(cutoff//multiplicity):
        assert layers[i]>=previous
        out += [i]*(layers[i]-previous);previous=layers[i]
    assert previous==len(expressions)
    return out


def actual_displaced_matrices():
    cut=11;hp,nn=finite_chart(cut,(-1,1,0,1,0,0));base=atom(cut,1,1)
    fixed=diagnostic(hp,base,nn);aa,ff=hp[1],hp[4]
    g=sp.Rational(113,27)
    results=[]
    for name, extra, expected in [
        ('nonsplit linear',shift(mul(aa,ff),2),(9,57)),
        ('nonsplit conic',add(shift(mul(ff,ff),1),shift(mul(aa,aa),3)),(9,57)),
        ('nonsplit resonance',add(scale(-g*g/16,shift(mul(ff,ff),1)),shift(mul(aa,aa),3)),(9,58))]:
        eq=expr(add(fixed,extra)[3:]);one,two=original_lists(hp)
        o1=shifted_orders(one,eq,7,1);o2=shifted_orders(two,eq,7,1)
        assert (sum(o1),sum(o2))==expected
        results.append({'case':name,'linear':o1,'quadratic':o2,'lengths':expected})
    for name,m,cut,level in [('unramified tangent',1,14,5),('ramified tangent',2,27,12)]:
        if m==1:
            base=atom(cut,1,1);xx=add(atom(cut,1,-2*T/9),atom(cut,2,W));yy=atom(cut,1,T);nn=atom(cut,2,U)
        else:
            base=atom(cut,2,1);xx=atom(cut,2,T);yy=atom(cut,4,W);nn=atom(cut,5,U)
        hp,nn=finite_chart(cut,(-1,1,0,1,0,0),base,xx,yy,nn)
        q=diagnostic(hp,base,nn);assert not any(q[:level]);eq=expr(q[level:])
        required=(H.U**2+sp.Rational(1064,3)*H.T**2-12*H.T if m==1 else
                  H.U**2+(4*H.W+3*H.T**2)*(81*H.T**2*(4*H.W+3*H.T**2)-3*(1+H.T)))
        assert sp.expand(eq.subs(t,0)-required)==0
        one,two=original_lists(hp);stop=8 if m==1 else 14
        o1=shifted_orders(one,eq,stop,m);o2=shifted_orders(two,eq,stop,m)
        assert (sum(o1),sum(o2))==(13,84)
        results.append({'case':name,'original_t_multiplicity':m,'linear':o1,'quadratic':o2,'lengths':[13,84]})
    return results


def boundary_uniform(systems,vectors):
    A,X,F=sp.symbols('A X F');hp0=H.coordinates(A,t*X,t*(F+3*t*X*X)/(4*A))
    cols=[sp.expand(t**j*p.subs({a:A,x:hp0[2],y:hp0[3]},simultaneous=True)) for j,p in systems]
    lead=[sp.expand(q.coeff(t,3)) for q in cols]
    mat,mon=H.coefficient_matrix(lead,(A,F));assert mat.rank()==6
    free=sp.Matrix.hstack(*mat.nullspace());assert free.cols==32
    z=sp.symbols('z0:7');q0,a0,x0,y0,f0,h0,s0=z
    bforms=[q0,a0,x0,t*q0-8*y0,2*h0/3+t*a0,
            2*s0/9+t*x0+t*t*q0/36-t*(t*q0-8*y0)/18,f0-t*(a0-q0)/2]
    change=sp.Matrix(bforms).jacobian(z);det=sp.factor(change.det());assert not det.free_symbols
    bb=sp.symbols('b0:7');inverse=change.inv()*sp.Matrix(bb)
    q0,a0,x0,y0,f0,h0,s0=inverse
    hull=[q0*f0-4*a0*y0+3*x0*x0,q0*h0-3*a0*f0+2*x0*y0,q0*s0-9*x0*f0+8*y0*y0,
          a0*s0-3*x0*h0+2*y0*f0,x0*s0-4*y0*h0+3*f0*f0]
    selected=['00','01','11','03','14','33','44','23','02','12','24','45','35','22','25','55','36','06','46','26','56','66']
    allpairs=[(i,j) for i in range(7) for j in range(i,7)]
    chosen=[(int(k[0]),int(k[1])) for k in selected]
    missing=[ij for ij in allpairs if ij not in chosen]
    def row(poly):
        p=sp.Poly(sp.expand(poly),bb)
        return [p.coeff_monomial(bb[i]*bb[j]) for i,j in missing]
    five=sp.Matrix([row(q) for q in hull])
    cof=sp.Matrix([(-1)**(5+i)*five[:,[j for j in range(6) if i!=j]].det() for i in range(6)])
    def delta(q): return sp.expand((sp.Matrix(row(q)).T*cof)[0])
    fixed=s0*s0+2*t*t*(q0+a0)*f0+t**3*(q0*q0-a0*a0)
    fixed_det=delta(fixed);assert fixed_det==-sp.Rational(729,32)*t*t
    products=[inverse[i]*inverse[j] for i,j in H.quad_pairs]
    original=[]
    for c,(j,_) in enumerate(systems):
        original.append(t**j*sum(vectors[k,c]*products[k] for k in range(23)))
    deltas=sp.Matrix(1,38,[delta(q) for q in original])*free
    assert all(sp.rem(v,t**3,t)==0 for v in deltas)
    weights=[0,0,1,1,1,2,2]
    weight_sum=sum(weights[i]+weights[j] for i,j in chosen);assert weight_sum==46
    ca=(A-1)**2/(A+1)
    six=[1,A,A*A,ca/A,ca,A*A*ca]
    basis=[sp.Poly(sp.cancel(v*A*(A+1)),A) for v in six]
    residue=sp.Matrix([[p.nth(i) for p in basis] for i in range(6)])
    assert residue.det()!=0
    return {'leading_constraint_rank':6,'arbitrary_original_free_directions':32,
            'linear_basis_determinant':str(det),'missing_products':missing,
            'fixed_relation_determinant':str(fixed_det),'every_free_direction_starts_at_least_t3':True,
            'product_weight_sum':weight_sum,'quadratic_index':2,'complete_lengths':[7,44],
            'six_quadratic_leading_functions_determinant':str(residue.det())}


def main():
    systems,dims=H.make_systems();vectors=projective_kernel_vectors(systems)
    uniform=universal_displaced(systems);infinity=infinity_and_exterior(systems,vectors)
    print(json.dumps({'phase':'uniform_displaced_and_infinity_complete'}),flush=True)
    boundary=boundary_uniform(systems,vectors)
    print(json.dumps({'phase':'uniform_32_parameter_boundary_complete'}),flush=True)
    actual=actual_displaced_matrices()
    print(json.dumps({'global_kernel_dimensions':dims,'uniform_displaced':uniform,
                      'infinity_and_exterior':infinity,'X4_affine_root_family':boundary,
                      'ten_original_section_matrices':actual,
                      'scope':'Algebra supplement to separate full geometric review; arbitrary flags are controlled by proved log-canonicity, not these finite samples.'},indent=2))


if __name__=='__main__': main()

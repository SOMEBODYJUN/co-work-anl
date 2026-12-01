"""Independent uniform algebra for Main's full I33 bearing.

Reconstruct all 38 original jet directions from Main's 28-product hull, rather
than importing the author checker. The nullspace, first true graph correction,
four relation determinants and pole ranks are symbolic in their parameters.
"""
import json
from itertools import combinations_with_replacement
import sympy as s
import k3_singular_hyperplane_root_checks_r28 as H
import k3_displaced_normal_root_checks_r32 as M

A, X, F, u, v = s.symbols('A X F u v')
t = H.t
z = s.symbols('z0:7')
b, a, x, y, f, h, ss = z
weights = [0, 0, 1, 1, 1, 2, 2]
all_pairs = list(combinations_with_replacement(range(7), 2))

def coeff(q, n): return s.Poly(s.expand(q), t).nth(n)
def hull(hp):
    b, a, x, y, f, h, ss = hp
    return [b*f-4*a*y+3*x*x, b*h-3*a*f+2*x*y,
            b*ss-9*x*f+8*y*y, a*ss-3*x*h+2*y*f, x*ss-4*y*h+3*f*f]

def rational_rank(polys, variable):
    den = s.Poly(1, variable)
    for q in polys:
        den = den.lcm(s.Poly(s.denom(s.cancel(q)), variable))
    ps = [s.Poly(s.cancel(q*den.as_expr()), variable) for q in polys]
    mat = s.Matrix([[p.nth(i) for p in ps] for i in range(1+max(p.degree() for p in ps))])
    assert mat.rows == mat.cols, (mat.shape, polys)
    det = s.factor(mat.det())
    assert det != 0
    return str(det)

def pole_order(q):
    q = s.cancel(q)
    if not q: return -100
    num, den = map(lambda p: s.Poly(p, A), s.fraction(q))
    return min(m[0] for m in den.monoms()) - min(m[0] for m in num.monoms())

def setup():
    systems, dims = H.make_systems()
    vectors = M.projective_kernel_vectors(systems)
    yy = t*(F+3*t*X*X)/(4*A)
    hp = [s.Integer(1), A, t*X, yy, t*F,
          3*A*t*F-2*t*X*yy, 9*t*t*X*F-8*yy*yy]
    assert all(s.cancel(q) == 0 for q in hull(hp))
    qcols = [s.expand(t**j*p.subs({H.a:A, H.x:t*X, H.y:yy}, simultaneous=True)) for j,p in systems]
    lead = [coeff(q,3) for q in qcols]
    mat, mon = H.coefficient_matrix(lead, (A,F))
    assert mat.rank() == 6
    free = s.Matrix.hstack(*mat.nullspace())
    assert free.cols == 32
    q4 = list(s.Matrix(1,38,[coeff(q,4) for q in qcols])*free)
    assert all(s.Poly(q,X).degree() <= 1 for q in q4)
    assert s.cancel(coeff(hp[6]**2,4) - (9*X*F-F**2/(2*A*A))**2) == 0
    return systems, dims, vectors, hp, free, q4

def definitions():
    reciprocal = ['00','01','11','03','33','04','44','02','12','23','24','45','35','22','25','55','36','46','16','26','56','66']
    mixed = ['06' if p == '16' else p for p in reciprocal]
    affine = '00 01 11 03 14 33 44 23 02 12 24 45 35 22 25 55 36 06 46 26 56 66'.split()
    x5 = '00 01 11 04 03 34 33 02 12 24 23 35 45 22 25 55 36 46 16 26 56 66'.split()
    alpha, beta = u/(2*v), -(u+v)/(2*v)
    m4 = (f-alpha*t*b)/beta
    af3 = t*b-8*y/u
    forms = {
      'reciprocal': [b,a,x,-8*y-2*v*f,-2*f,-2*ss/9,f+v*h/3+t*b/2],
      'mixed': [b,a,x,-8*y-2*beta*v*m4,m4,ss/(9*beta)-alpha*t*x/beta,f+v*h/3+t*(b-u*a)/2],
      'affine': [b,u*a,x,af3,2*u*h/3+t*u*a,2*ss/9+t*x+u*u*t*t*b/36-u*u*t*af3/18,f-t*(u*a-b)/2],
      'X5': [b,a,x,-24*y,-6*f,-2*ss/3,-8*(h+t*b/2)/9]}
    q = ss*ss+2*t*t*(b+(u+v)*a)*f+2*u*v*t*t*a*h/3+t**3*(b*b-u*u*a*a)
    return [
      ('reciprocal',forms['reciprocal'],reciprocal,q.subs(u,0),-1/(2*(1+v*A)),2*(1+v*A),729/(32*v),'14'),
      ('mixed',forms['mixed'],mixed,q,-(1-u*A)/(2*(1+v*A)),2*(1+u*A)*(1+v*A),-729*u*(u+v)**4/(32*v**5),'16'),
      ('affine',forms['affine'],affine,q.subs(v,0),(u*A-1)/2,2*(1+u*A),-729/(32*u*u),'04'),
      ('X5',forms['X5'],x5,ss*ss+2*t*t*b*h+t**3*b*b,-1/(6*A),6*A,-s.Rational(9,256),'14')]

def uniform_family(item, systems, vectors, hp, free, q4):
    name, forms, selected, fixed, root, slope, required, omitted_unit = item
    change = s.Matrix(forms).jacobian(z)
    change_det = s.factor(change.det())
    assert change_det != 0 and not change_det.has(t)
    B = s.symbols('B0:7')
    inverse = change.inv()*s.Matrix(B)
    missing = [p for p in all_pairs if ''.join(map(str,p)) not in selected]
    assert len(missing) == 6
    def row(q):
        p = s.Poly(s.expand(q),B)
        return [p.coeff_monomial(B[i]*B[j]) for i,j in missing]
    rel = s.Matrix([row(q) for q in hull(inverse)])
    cofactor = s.Matrix([s.factor((-1)**(5+i)*rel[:,[j for j in range(6) if j != i]].det()) for i in range(6)])
    def delta(q): return s.factor((s.Matrix(row(q)).T*cofactor)[0])
    original_sub = dict(zip(z,inverse))
    det = delta(fixed.subs(original_sub,simultaneous=True))
    assert s.cancel(det-required*t*t) == 0
    products = [inverse[i]*inverse[j] for i,j in H.quad_pairs]
    corrections = [t**j*sum(vectors[k,c]*products[k] for k in range(23)) for c,(j,_) in enumerate(systems)]
    free_dets = s.Matrix(1,38,[delta(q) for q in corrections])*free
    assert all(s.rem(s.cancel(q),t**3,t) == 0 for q in free_dets)
    chosen = [(int(k[0]),int(k[1])) for k in selected]
    assert sum(weights[i]+weights[j] for i,j in chosen) == 46
    unit = cofactor[missing.index((int(omitted_unit[0]),int(omitted_unit[1])))]
    assert unit != 0 and not unit.has(t)
    # Reconstruct the actual first Hensel correction in the true hull chart.
    fixed_graph = s.expand(fixed.subs(dict(zip(z,hp)),simultaneous=True))
    assert s.cancel(coeff(fixed_graph,3)-slope*(F-root)) == 0
    f1 = s.cancel(-coeff(fixed_graph,4).subs(F,root)/slope)
    q = s.symbols('first_graph_correction')
    changed = [s.expand(g.subs(dict(zip(z,hp)),simultaneous=True).subs(F,root+t*q)) for g in forms]
    residues = [s.cancel(coeff(g,w)) for g,w in zip(changed,weights)]
    assert all(all(s.cancel(coeff(g,i)) == 0 for i in range(w)) for g,w in zip(changed,weights))
    graph_multiplier = s.diff(residues[6],q)
    V = s.cancel(residues[6].subs(q,f1))
    extra = [s.cancel(-graph_multiplier*c.subs(F,root)/slope) for c in q4]
    assert all(s.Poly(e,X).degree() <= 1 for e in extra)
    if name in ('reciprocal','mixed'):
        Y, Z = 1/A, 1/(1+v*A)
        assert all(s.cancel(g-hh) == 0 for g,hh in zip(residues[:5],[1,A,X,Y,Z]))
        if name == 'reciprocal':
            G = Y*Y*Z*Z/36; S = Z*X+G
            remainder = s.cancel(V+s.Rational(81,8)*S*S)
            assert s.Poly(remainder,X).degree() <= 1
            linear = [s.Poly(remainder,X).nth(1)] + [s.Poly(e,X).nth(1) for e in extra]
            maxpole = max(pole_order(e) for e in linear)
            assert maxpole <= 1
        else:
            beta = -(u+v)/(2*v);G = -root*root*Y*Y/(18*beta);S = Z*X+G
            assert s.cancel(s.Poly(V,X).nth(2)+81*root*root/(2*(1+u*A))) == 0
            maxpole = None
        assert s.cancel(residues[5]-S) == 0
    elif name == 'affine':
        T = u*A
        assert all(s.cancel(g-hh)==0 for g,hh in zip(residues[:6],[1,T,X,1/T,T*T,T*X-u*u/(36*T*T)]))
        assert s.cancel(s.Poly(V,X).nth(2)+81*(T-1)**2/(8*(1+T))) == 0
        maxpole = None
    else:
        Y = 1/A;S = Y*X+Y**4/108
        assert all(s.cancel(g-hh)==0 for g,hh in zip(residues[:6],[1,A,X,Y*Y,Y,S]))
        remainder = s.cancel(V-S*S)
        assert s.Poly(remainder,X).degree() <= 1
        linear = [s.Poly(remainder,X).nth(1)] + [s.Poly(e,X).nth(1) for e in extra]
        maxpole = max(pole_order(e) for e in linear)
        assert maxpole <= 2
    return {'case':name,'unit_change_determinant':str(change_det),
            'missing_products':[''.join(map(str,p)) for p in missing],
            'five_relation_signed_cofactors':[str(s.factor(c)) for c in cofactor],
            'fixed_determinant_over_t2':str(s.factor(det/t**2)),
            'all_32_nullspace_perturbations_divisible_by_t3':True,
            'true_first_graph_correction_verified':True,
            'all_32_extra_V_terms_have_X_degree_at_most_one':True,
            'maximum_pole_of_residual_linear_term_at_A0':maxpole,
            'selected_weight_sum':46,'relation_index':2,'complete_lengths':[7,44]}

def all_pole_ranks():
    Y,Z=1/A,1/(1+v*A)
    C=-(s.Rational(81,8))*(1-u*A)**2/((1+u*A)*(1+v*A)**2)
    T=s.symbols('T')
    ac=-s.Rational(81,8)*(T-1)**2/(1+T)
    return {'reciprocal_pure7':rational_rank([1,A,A*A,Y,Y*Y,Z,Z*Z],A),
            'reciprocal_linear5':rational_rank([1,A,Y,Z,Z*Z],A),
            'reciprocal_quadratic5':rational_rank([1,Z,Z*Z,Y*Z*Z,Z**3],A),
            'mixed_quadratic6_all_parameters':rational_rank([1,Z,Z*Z,Y*C,Z*C,C],A),
            'mixed_collision_quadratic6':rational_rank([s.cancel(q.subs(u,v)) if hasattr(q,'subs') else q for q in [1,Z,Z*Z,Y*C,Z*C,C]],A),
            'affine_quadratic6':rational_rank([1,T,T*T,ac/T,ac,T*T*ac],T),
            'reciprocal_extra_linear_double_pole_coefficient':'-9/32',
            'X5_extra_linear_fourth_pole_coefficient':'1/108',
            'scope':'Determinants of complete constant-coefficient matrices, symbolic in u and v. Pole arguments in the bearing report handle arbitrary lower coefficients, not numeric samples.'}

def main():
    systems,dims,vectors,hp,free,q4 = setup()
    print(json.dumps({'phase':'original_hull_and_32_free_directions_reconstructed'}),flush=True)
    families=[]
    for item in definitions():
        families.append(uniform_family(item,systems,vectors,hp,free,q4))
        print(json.dumps({'phase':item[0]+'_uniform_complete'}),flush=True)
    print(json.dumps({'kernel_dimensions':dims,'leading_rank':6,'free_dimension':32,
                      'families':families,'symbolic_pole_rank_determinants':all_pole_ranks(),
                      'scope':'Independent uniform algebra supplement; full original valuation/root classification, saturation and geometric pencil proof are in the separate bearing report.'},indent=2))

if __name__=='__main__':main()

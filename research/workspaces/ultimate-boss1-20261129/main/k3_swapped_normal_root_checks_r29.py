"""Root's independent I29 algebra; no independent-line checker is imported.

Reuse only Root's earlier reconstruction of all 28 products and full jet
kernels. Reduce the entire unchanged equation, including higher normal powers.
Finite arithmetic supplements the separate geometric bearing report.
"""
from collections import Counter
from fractions import Fraction
import json
import sympy as s
import k3_singular_hyperplane_root_checks_r28 as R

a, x, y, t, T, W, U = R.a, R.x, R.y, R.t, R.T, R.W, R.U


def sparse(expression, cutoff):
    return {m: Fraction(int(c.p), int(c.q))
            for m, c in s.Poly(s.expand(expression), t,T,W,U).terms()
            if m[0] < cutoff and c}


def normal_reduce(expression, equation, cutoff):
    """Triangular formal division: time first, then descending normal degree."""
    relation = sparse(equation, cutoff)
    assert relation.pop((0,0,0,2)) == 1
    assert all(m[0] or m[3] < 2 for m in relation)
    data = sparse(expression, cutoff)
    while True:
        candidates = [m for m in data if m[3] >= 2]
        if not candidates:
            return data
        i,j,k,degree = min(candidates, key=lambda m:(m[0],-m[3],m[1],m[2]))
        c = data.pop((i,j,k,degree))
        for (di,dj,dk,dd), value in relation.items():
            if i+di >= cutoff:
                continue
            key = (i+di,j+dj,k+dk,degree-2+dd)
            new = data.get(key,0) - c*value
            if new:
                data[key] = new
            else:
                data.pop(key,None)


def elementary_orders(expressions, equation, cutoff):
    vectors = [normal_reduce(p,equation,cutoff) for p in expressions]
    pivots = {}
    for shift in range(cutoff):
        for vector in vectors:
            column = {(i+shift,j,k,u):c for (i,j,k,u),c in vector.items()
                      if i+shift < cutoff}
            while column:
                lead = min(column)
                coefficient = column[lead]
                if lead not in pivots:
                    pivots[lead] = {m:c/coefficient for m,c in column.items()}
                    break
                for m,value in pivots[lead].items():
                    new = column.get(m,0) - coefficient*value
                    if new:
                        column[m] = new
                    else:
                        column.pop(m,None)
    layers = Counter(m[0] for m in pivots)
    orders, previous = [],0
    for i in range(cutoff):
        assert layers[i] >= previous
        orders.extend([i]*(layers[i]-previous))
        previous = layers[i]
    assert previous == len(expressions) == len(orders)
    assert sum(orders) == cutoff*len(expressions)-len(pivots)
    return orders


def full_affine_family(systems):
    chart = {a:t*T,x:-t+t**3*U,y:t**2*W}
    columns = [s.expand(t**j*q.subs(chart,simultaneous=True)) for j,q in systems]
    f,h,z = R.hyperplanes[4:]
    base = (z**2+t*(x+t)**2).subs(chart,simultaneous=True).expand()
    matrix,monomials = R.coefficient_matrix(
        [R.truncate(q,7) for q in columns]+[R.truncate(base,7)], (t,T,W,U))
    constraints,target = matrix[:,:-1],-matrix[:,-1]
    assert constraints.rank() == 9
    solution,parameters = constraints.gauss_jordan_solve(target)
    particular = solution.subs({parameter:0 for parameter in parameters})
    kernel = constraints.nullspace()
    assert len(kernel) == 29
    rows,ranks = [],[]
    for tp,wp in ((5,0),(6,1),(6,0)):
        rows += [i for i,m in enumerate(monomials) if m[0]==tp and m[2]==wp]
        ranks.append(constraints[rows,:].rank())
    assert ranks == [3,6,9]
    layer = lambda q:s.Poly(q,t).nth(7)
    mapped = [layer(sum(c*q for c,q in zip(vector,columns))) for vector in kernel]
    image,keys = R.coefficient_matrix(mapped,(T,W,U))
    expected = {(j,k,0) for j in range(3) for k in range(3)}|{(0,0,1)}
    assert set(keys)==expected and image.rank()==10
    minor = image[:,image.rref()[1]].det()
    assert minor != 0
    affine = s.expand(base+sum(c*q for c,q in zip(particular,columns)))
    assert R.truncate(affine,7)==0
    leading = s.Poly(layer(affine),U)
    assert leading.degree()==2 and leading.nth(2)==1
    return {'complete_jet_dimensions':[6,13,19],'cumulative_ranks':ranks,
            'affine_dimension':29,'leading_image_rank':10,
            'leading_image_monomials':keys,'independent_minor':str(minor)}


def global_line_family(systems):
    chart = {a:T,x:t*(U-1),y:t*W}
    f,h,z = R.hyperplanes[4:]
    columns = [s.expand(t**j*q.subs(chart,simultaneous=True)) for j,q in systems]
    base = s.expand((z**2+t*(x+t)**2).subs(chart,simultaneous=True))
    assert not R.truncate(base,3)
    assert all(not R.truncate(q,3) for q in columns)
    image,keys = R.coefficient_matrix([s.Poly(q,t).nth(3) for q in columns],(T,W,U))
    active_keys={m for i,m in enumerate(keys) if any(image[i,:])}
    assert active_keys=={(2,2,0),(3,2,0),(4,2,0),(2,1,0),(3,1,0),(2,0,0)}
    assert image.rank()==6 and s.Poly(base,t).nth(3)==U**2
    for q in columns:
        assert all(m[1]<4 or m[2] for m in s.Poly(s.Poly(q,t).nth(4),T,W,U).monoms())
    assert s.Poly(s.Poly(base,t).nth(4),T,W,U).coeff_monomial((0,4,0))==64
    return {'arbitrary_conic_parameter_rank':6,'fixed_quartic_coefficient':64,
            'whole_global_family_checked':len(systems)}


def actual_matrices():
    f,h,z = R.hyperplanes[4:]
    j0 = f**2+2*h**2+z**2
    cases = [
        ('generic_point_exceptional_line',z**2+t*(x+t+t*f)**2+9*t*f*z+t*z**2+t**3*(a*h+j0),
         {a:t*T,x:-t+t**3*U,y:t**2*W},7,5,9,(17,107)),
        ('original_singular_line',z**2+t*(x+t)**2+t**2*a*f+t**3*(a*h+j0),
         {a:T,x:t*(U-1),y:t*W},3,3,5,(6,37)),
        ('mixed_normal_diagnostic',z**2+t*(x+a+t+t*f)**2+t*f*z+t**2*f*h+t**3*x*z,
         {a:-t-t**2*T+t**5*U,x:t**2*T,y:t**3*W},11,7,12,(25,159))]
    result=[]
    for name,q,chart,power,cut1,cut2,wanted in cases:
        actual=s.Poly(s.expand(q.subs(chart,simultaneous=True)),t)
        assert min(m[0] for m in actual.monoms())==power
        equation=s.expand(actual.as_expr()/t**power)
        leading=s.Poly(actual.nth(power),U)
        assert leading.degree()==2 and leading.nth(2)==1
        one=[p.subs(chart,simultaneous=True) for p in R.hyperplanes]
        two=[p.subs(chart,simultaneous=True) for pair,p in zip(R.quad_pairs,R.quadrics) if pair!=(6,6)]
        o1=elementary_orders(one,equation,cut1)
        o2=elementary_orders(two,equation,cut2)
        assert (sum(o1),sum(o2))==wanted,(name,o1,o2)
        result.append({'presentation':name,'equation_order':power,
                       'linear_orders':o1,'linear_length':sum(o1),
                       'quadratic_orders':o2,'quadratic_length':sum(o2),
                       'entire_unchanged_equation_used':True})
    return result


def main():
    systems,_=R.make_systems()
    print(json.dumps({'complete_affine_coefficient_family':full_affine_family(systems),
                      'original_singular_line_all_parameters':global_line_family(systems),
                      'six_actual_matrices':actual_matrices(),
                      'independently_chosen_quadric_pairs':R.quad_pairs,
                      'scope':'Exact algebra; all flags and smoothness require the written proof.'},indent=2))


if __name__=='__main__':
    main()

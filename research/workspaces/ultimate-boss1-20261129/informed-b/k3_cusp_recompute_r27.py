"""Different-author calculation in rational polynomial rings. Imports no author code."""
import json
from collections import Counter
from itertools import combinations_with_replacement

from sympy import Matrix, Rational, discriminant, symbols
from sympy.polys.rings import ring
from sympy.polys.domains import QQ


R, t, T, W, N = ring("t,T,W,N", QQ)


def below(f, cap):
    return R.from_dict({mon: val for mon, val in f.items() if mon[0] < cap})


def at_time(f, order):
    return R.from_dict({(0, *mon[1:]): val for mon, val in f.items() if mon[0] == order})


def at_normal(f, degree):
    return R.from_dict({(*mon[:3], 0): val for mon, val in f.items() if mon[3] == degree})


def vtime(f):
    return min(mon[0] for mon in f)


def product_complement():
    # Reverse the ordering to choose a different complement to the same six relations.
    pairs = list(reversed(list(combinations_with_replacement(range(7), 2))))
    eqs = [
        {(0,4):1,(1,3):-4,(2,2):3}, {(0,5):1,(1,4):-3,(2,3):2},
        {(0,6):1,(2,4):-9,(3,3):8}, {(1,6):1,(2,5):-3,(3,4):2},
        {(2,6):1,(3,5):-4,(4,4):3}, {(1,1):1,(1,5):2,(5,5):1},
    ]
    omitted = Matrix([[eq.get(pair, 0) for pair in pairs] for eq in eqs]).rref()[1]
    assert len(omitted) == 6
    return [p for i,p in enumerate(pairs) if i not in omitted]


def inverses(k, cap):
    d = 2*k+2
    x, y, s = t**k*T, t**(k+1)*W, t**d*N
    # Newton solve (1-9x²)a+12ya² = s+2xy, with unit divisor.
    a = R.zero
    for _ in range(8):
        error = below((1-9*x*x)*a+12*y*a*a-s-2*x*y, cap)
        if not error:
            break
        correction = below(9*x*x-24*y*a, cap)
        summand = error
        while summand:
            a = below(a-summand, cap)
            summand = below(summand*correction, cap)
    assert not below((1-9*x*x)*a+12*y*a*a-s-2*x*y,cap)
    a4 = below(4*a*y-3*x*x, cap)
    j = below(s-a,cap)
    assert j == below(3*a*a4-2*x*y, cap)
    b = below(9*x*a4-8*y*y, cap)
    q = below(s*s+t*(b+s)**2+t*t*((b+s)*a4+j*j)+t**3*a4*j, cap)
    assert vtime(q) == 2*d
    # Build the correction with a direct truncated inverse of the coefficient of N².
    low = R.from_dict({(i-2*d,p,z,n): val for (i,p,z,n), val in q.items()})
    assert all(term[3] <= 2 for term in low)
    leading = at_normal(low,2)
    assert at_time(leading,0) == R.one
    size = cap-2*d
    rhs = -(at_normal(low,0)+at_normal(low,1)*N)
    correction = R.zero
    layer = rhs
    while layer:
        correction = below(correction+layer,size)
        layer = below(layer*(1-leading),size)
    assert not below(leading*correction-rhs, size)
    assert at_time(correction,0) == (3*T*T*N-28*T*T*W*W-6*T**3*W
                                     -(81*T**5 if k == 2 else 0))
    return [R.one,a,x,y,a4,j,b], correction


def normal_form(f, rule, cap, d):
    f = below(f, cap)
    assert all(mon[3] <= 2 for mon in f)
    coeff = at_normal(f, 2)
    assert not coeff or vtime(coeff) >= 2*d
    return below(f-coeff*N*N+coeff*rule,cap)


def integral_basis(columns, cap):
    # At the first time of a vector, its coefficients over Q in T,W,N are its residue.
    # A correction by a *global* earlier column times a nonnegative t power is unimodular.
    # Order of the original basis is deliberately reversed as a separate check.
    pending = [below(column, cap) for column in reversed(columns)]
    pivots = []
    correction_counts = Counter()
    while pending:
        assert all(pending), "cut insufficient for an independent generator"
        j = min(range(len(pending)), key=lambda index: vtime(pending[index]))
        vector = pending.pop(j)
        val = vtime(vector)
        for old_val, pivot, old in pivots:
            assert old_val <= val
            scalar = vector.get((val,*pivot),0)
            if scalar:
                shift = val-old_val
                vector = below(vector-scalar*t**shift*old, cap)
                correction_counts["positive" if shift else "constant"] += 1
        assert vector, "zero at stopping cut"
        if vtime(vector) > val:
            pending.append(vector)
            continue
        residue_pivot = max(mon[1:] for mon in vector if mon[0] == val)
        normalized = vector * (QQ.one/vector[(val,*residue_pivot)])
        pivots.append((val,residue_pivot,normalized))
    orders = [v for v,_,_ in pivots]
    return {"orders": orders, "length": sum(orders),
            "surviving_dimensions_through_the_first_zero":
                [sum(order>=i for order in orders) for i in range(1,max(orders)+2)],
            "nonzero_basis_corrections": dict(correction_counts)}


def matrices(k):
    cap = {2:13,12:61}[k]
    d = 2*k+2
    global_sections, rule = inverses(k, cap)
    def clean(f):
        return normal_form(f,rule,cap,d)
    first = integral_basis([clean(f) for f in global_sections],d+1)
    complement = product_complement()
    second = integral_basis([clean(global_sections[i]*global_sections[j]) for i,j in complement],cap)
    assert (first["length"],second["length"]) == ({2:(26,166),12:(126,816)}[k])
    return {"k": k, "linear": first, "quadratic": second,
            "nonzero_normal_relation_times_beyond_initial":
                sorted({m[0] for m in rule if m[0]>0})}


def generic_singularities():
    a,x,y,t0=symbols("a x y t")
    a4=4*a*y-3*x*x
    j=3*a*a4-2*x*y
    b=9*x*a4-8*y*y
    s=a+j
    cusp=s*s+t0*(b+s)**2+t0**2*((b+s)*a4+j*j)+t0**3*a4*j
    bare=b*b+t0*(a+t0)**2
    perturb=bare+t0*a4*b+t0**2*a4*j+t0**3*x*b
    for eq,point in ((cusp,{a:0,x:0,y:0}), (bare,{a:-t0,x:0,y:0}),
                     (perturb,{a:-t0,x:0,y:0})):
        assert all(entry.subs(point)==0 for entry in [eq,eq.diff(a),eq.diff(x),eq.diff(y)])
    T0,W0 = symbols("T W")
    first = Rational(9,4)*T0**2-28*W0**2-6*T0*W0
    assert discriminant(first,W0).expand() == 288*T0**2
    assert discriminant(first-81*T0**3,W0).expand() == 288*T0**2-9072*T0**3
    return {"equation_8_fixed_point": ["0","0","0"],
            "equation_9_bare_and_perturbed_moving_point": ["-t","0","0"],
            "equations_and_all_three_spatial_derivatives_zero_over_Q(t)": True}


if __name__ == "__main__":
    print(json.dumps({"global_cubic": [matrices(2),matrices(12)],
                      "diagnostic_generic_singularities": generic_singularities()},indent=2))

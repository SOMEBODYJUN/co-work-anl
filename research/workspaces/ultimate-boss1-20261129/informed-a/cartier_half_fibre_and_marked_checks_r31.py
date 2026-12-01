"""Exact fibre orders, involution characters and the marked reflection example."""
from fractions import Fraction
from itertools import product
import json
import sympy as sp


def half_fibres():
    rows = []
    for m in (1, 2, 3, 5, 7, 12):
        orders = []
        for sign in (1, -1):
            odd_power = int(sign == -1)
            # t^k dt times the Hodge frame has theta sign (-1)^(k+1) sign.
            assert (-1)**(odd_power+1) * sign == -1
            order = m*odd_power + m-1
            slope = Fraction(order, 2*m)
            if sign < 0:
                assert 1-slope == Fraction(1, 2*m)
                for primitive in ((1,), (2,1,1), (2,3,4,3,2,1)):
                    assert tuple(2*m*t*(1-slope) for t in primitive) == primitive
            orders.append({'hodge_sign':sign,'primitive_fibre_order':order,'whole_fibre_slope':str(slope)})
        rows.append({'multiplicity':m,'residues':orders})
    return rows


def elliptic_base_control():
    points = set(product(range(4), repeat=2))
    tau = (2,0)
    s = lambda x: tuple(-v%4 for v in x)
    b = lambda x: tuple((a+c)%4 for a,c in zip(x,tau))
    r = lambda x: s(b(x))
    orbit = lambda x: frozenset((x,s(x),b(x),r(x)))
    fixed = [{p for p in points if action(p)==p} for action in (s,b,r)]
    assert not fixed[0]&fixed[2]
    counts = [len(z) for z in fixed]
    values = [len({orbit(x) for x in z}) for z in fixed]
    assert counts==[4,0,4] and values==[2,0,2]
    traces=[]
    for branch,g_base in ((2,1),(4,0),(4,2),(6,1),(8,3)):
        genus=2*g_base-1+branch//2
        cohom=(1,g_base,genus-g_base,0)
        chi=sum((-1)**k*z for k,z in enumerate(cohom))
        assert 2*chi == branch
        traces.append({'branch':branch,'g_B':g_base,'g_C':genus,'V_invariants':cohom,
                       'required_cover_euler':2*chi,'ruled_cover_euler':0})
    return {'fixed_s_b_r':counts,'fixed_orbits_s_b_r':values,'global_trace_controls':traces}


def pole_bound(k, inertia, multiplicity):
    return (k*(inertia*multiplicity-1))//(inertia*multiplicity)


def normalized_vertical(divisor, multiplicities):
    full,*coefficients = divisor
    normalized=[]
    for coefficient,m in zip(coefficients,multiplicities):
        quotient,remainder=divmod(coefficient,m)
        full+=quotient
        normalized.append(remainder)
    return [full,*normalized]


def marked_control():
    z,w=sp.symbols('z w')
    branch_function=(z**2-1)/(z**2+1)
    for inv in (1/z, -1/z):
        assert sp.cancel(branch_function.subs(z,inv)+branch_function)==0
    eigens=[]
    for k,coefficient in ((2,1/(w*(w**2-1))),(3,1/(w*(w**2-1)**2))):
        pull=coefficient.subs(w,1/w)*sp.diff(1/w,w)**k
        assert sp.cancel(pull/coefficient)==-1
        bounds=[pole_bound(k,e,m) for e,m in ((2,1),(2,1),(1,3),(1,3))]
        assert 1-2*k+sum(bounds)==1
        eigens.append({'degree':k,'rotation_quotient_pole_bounds':bounds,
                       'dimension':1,'each_reflection':-1,'required_sign':(-1)**k})
    mult=[3,6,6]
    canonical=[-2,2,5,5]
    epsilon=[-1,0,3,3]
    spectral_norm=[0,4,0,0]
    required=normalized_vertical([a+b for a,b in zip(canonical,epsilon)],mult)
    defect=normalized_vertical([a-b for a,b in zip(spectral_norm,required)],mult)
    assert normalized_vertical([2*a for a in epsilon],mult)==[0,0,0,0]
    assert required==[-1,2,2,2] and defect==[-1,2,4,4]
    degree=Fraction(defect[0])+sum(Fraction(c,m) for c,m in zip(defect[1:],mult))
    assert degree==1
    return {'genus_of_cubic_cover':1+(-6+4*2)//2,'deck_canonical_characters':eigens,
            'relative_singular_fibre_multiplicities':mult,'canonical_plus_sign':required,
            'normalized_spectral_norm_defect':defect,'rational_base_degree':str(degree),
            'actual_sections_of_defect':max(0,1+defect[0])}


if __name__=='__main__':
    print(json.dumps({'residue_orders':half_fibres(),'elliptic_equality':elliptic_base_control(),
                      'next_three_value_control':marked_control()},indent=2))

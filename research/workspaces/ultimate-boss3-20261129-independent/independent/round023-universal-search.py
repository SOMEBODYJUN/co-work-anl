"""Finite ordinary-order search with universal regular input coefficients.

With no order cap the proof in round023.md guarantees termination for k >= 3.
The unrestricted numeric stopping order has not been computed. The --self-test
uses two flat specializations and an unrestricted small finite stage.
"""
import argparse
from collections import defaultdict
from functools import lru_cache
from math import factorial
from pathlib import Path
import runpy

import sympy as sp

central = runpy.run_path(str(Path(__file__).with_name("round021-node-check.py")))
reduce_xy = central["reduce_xy"]
basis = central["EXPONENTS"]
weights = (0, 3, 2, 4, 6)
mu, mu_inverse = sp.symbols("mu mu_inverse")


@lru_cache(None)
def base_product(left, right):
    return reduce_xy(basis[left][0]+basis[right][0], basis[left][1]+basis[right][1])


def normalized_weight(key, degree):
    t,e,a,b = key
    return 12*t+weights[e]+5*a+6*b-degree


def multiply(left, left_degree, right, right_degree, cap, budget):
    result = defaultdict(int)
    for (i,e,a,b), c in left.items():
        for (j,h,d,g), v in right.items():
            if i+j>cap:
                continue
            order = 12*(i+j)+weights[e]+weights[h]+5*(a+d)+6*(b+g)
            if order-left_degree-right_degree > budget:
                continue
            for z, extra_f, extra_g, scalar in base_product(e,h):
                result[i+j,z,a+d+extra_f,b+g+extra_g] += c*v*scalar
    return {key:value for key,total in result.items() if (value:=sp.expand(total))!=0}


def input_layer(name, i, degree, budget):
    bound = degree+budget-12*i
    result = {}
    for e,w in enumerate(weights):
        for a in range((bound-w)//5+1):
            for b in range((bound-w-5*a)//6+1):
                result[i,e,a,b] = sp.Symbol(f"{name}_{i}_{e}_{a}_{b}")
    return result


def derivative_data(name, degree, cap, budget, flat):
    shift = (1,0) if name=="F" else (0,1)
    sf,sg = shift
    data = {(0,0,sf,sg):sp.Integer(1)}
    if not flat:
        for i in range(1,cap+1):
            data.update(input_layer(name,i,degree,budget))
    perturb = {(i,e,a-sf,b-sg):-value for (i,e,a,b),value in data.items() if i}
    power = {(0,0,0,0):sp.Integer(1)}
    inv = {}
    while power:
        for (i,e,a,b), value in power.items():
            key=(i,e,a-sf,b-sg)
            inv[key]=inv.get(key,0)+value
        power=multiply(power,0,perturb,0,cap,budget)
    return data, inv


def finite_system(k, actual_order, flat=False):
    """Return mixed equations (ordinary order, free-basis location, polynomial)."""
    r, cap = k-1, actual_order-1
    budget = 12*cap-16
    gap = 12*r-5
    equations = []
    if cap<2*r or budget<2*gap:
        return equations
    f, inv_f = derivative_data("F",5,cap-2*r,budget-2*gap,flat)
    _, inv_g = derivative_data("G",6,cap-2*r,budget-2*gap,flat)
    scalar = sp.Integer(1) if flat else mu
    h = {(r,4,0,0):scalar, (r,0,0,1):-scalar}
    for j in range(r+1,cap+1):
        total = defaultdict(int)
        power_h, power_g = h, {(0,0,0,0):sp.Integer(1)}
        for ell in range(2,j//r+1):
            power_h=multiply(power_h,11*(ell-1),h,11,j,budget)
            power_g=multiply(power_g,-6*(ell-2),inv_g,-6,j,budget-2*gap)
            term=multiply(power_h,11*ell,power_g,-6*(ell-1),j,budget)
            raw_degree=11*ell-6*(ell-1)
            term=multiply(term,raw_degree,inv_f,-5,j,budget)
            raw_degree-=5
            for p in range(ell,1,-1):
                term={key:(p+key[0])*c for key,c in term.items()}
                term=multiply(term,raw_degree,inv_f,-5,j,budget)
                raw_degree-=5
            assert raw_degree+5==11
            term=multiply(term,raw_degree,f,5,j,budget)
            for key,c in term.items():
                if key[0]==j:
                    total[key]+=c/sp.Integer(factorial(ell))
        for key,val in total.items():
            val=sp.expand(val)
            if val==0:
                continue
            _,e,a,b=key
            if a<0 and b<0:
                equations.append((j+1,(e,a,b),val))
            elif a>=0 and b<0 and j<=cap-r and normalized_weight(key,11)<=budget-gap:
                h[key]=-val
        if not flat and j<=cap-r:
            for key,c in input_layer("Q",j,11,budget-gap).items():
                h[key]=c
    return equations


def search(k, maximum):
    order=k
    while maximum is None or order<=maximum:
        rows=finite_system(k,order)
        equations=[mu*mu_inverse-1]+[c for _,_,c in rows]
        symbols=sorted(set().union(*(c.free_symbols for c in equations)),key=str)
        ideal=sp.groebner(equations,*symbols,order="grevlex",domain=sp.QQ)
        unit=ideal.reduce(sp.Integer(1))[1]==0
        print(f"order {order}: {len(rows)} mixed equations, {len(symbols)} active variables, unit={unit}",
              flush=True)
        if unit:
            print("unrestricted upper exclusion index",max(order,4*(k-1)+1))
            return
        order+=1
    print("cap reached; no unrestricted upper index certified in this run")


def self_test():
    for r,expected in ((3,-969),(4,-2530)):
        rows=finite_system(r+1,5*r+1,flat=True)
        assert all(order==5*r+1 for order,_,_ in rows)
        assert dict((key,v) for _,key,v in rows)[1,-1,-2]==expected
        print("flat finite system",r+1,"through",5*r+1,rows)
    rows=finite_system(3,6)
    first_g,first_q=sp.symbols("G_1_0_0_0 Q_3_0_0_0")
    expected=7*mu*(first_g*mu/2+first_q)
    assert len(rows)==1 and rows[0][:2]==(6,(4,-1,-1))
    assert sp.expand(rows[0][2]-expected)==0
    print("unrestricted k=3 through 6:",rows)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("k",type=int,nargs="?")
    parser.add_argument("--max-order",type=int)
    parser.add_argument("--self-test",action="store_true")
    options=parser.parse_args()
    if options.self_test:
        self_test()
    elif options.k is None or options.k<3:
        parser.error("supply a first degree k >= 3 or --self-test")
    else:
        search(options.k,options.max_order)

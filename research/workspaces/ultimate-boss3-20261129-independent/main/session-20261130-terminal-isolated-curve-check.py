"""Exact finite checks accompanying an all-dimensional algebraic construction.

No bounded sample proves the family; the manuscript supplies the symbolic
formulas and the actual quotient and deformation arguments.
"""
from fractions import Fraction
from itertools import combinations_with_replacement, combinations
from collections import Counter
import json


def det(x,y):
    return x[0]*y[1]-x[1]*y[0]


def charts(weights,theta):
    out=[]
    for i,j in combinations(range(len(weights)),2):
        d=det(weights[i],weights[j])
        if d and Fraction(det(theta,weights[j]),d)>0 and Fraction(det(weights[i],theta),d)>0:
            out.append((i,j,abs(d)))
    return out


rows=[]
for a in range(2,33):
    w=[(1,0),(1,1),(1,a)]+[(0,-1)]*(a+1)
    plus=charts(w,(2,1)); minus=charts(w,(1,-1))
    expected_plus={(0,1,1),(0,2,a)}|{(j,i,1) for j in (1,2) for i in range(3,a+4)}
    expected_minus={(j,i,1) for j in (0,1,2) for i in range(3,a+4)}
    assert set(plus)==expected_plus and set(minus)==expected_minus
    assert tuple(map(sum,zip(*w)))==(3,0)
    ages=[Fraction(j,a)+(a+1)*Fraction(a-j,a) for j in range(1,a)]
    assert ages==[a+1-j for j in range(1,a)] and min(ages)==2
    assert (1-(a+1))%a==0
    rows.append({'n':a+2,'positive_charts':len(plus),'negative_charts':len(minus),'quotient_index':a,'minimum_age':2,'H_power':sum(a**j for j in range(a+1))})

# At the fourfold quotient, all quartic monomials are products of two
# quadratic invariant generators, with 55 inputs and 35 distinct images.
quads=list(combinations_with_replacement(range(4),2))
quartic_images=Counter(tuple(sorted(quads[i]+quads[j])) for i,j in combinations_with_replacement(range(10),2))
assert len(quads)==10 and sum(quartic_images.values())==55 and len(quartic_images)==35
assert sum(v-1 for v in quartic_images.values())==20
print(json.dumps({'status':'exact-finite-checks-pass-not-mathematical-review','sample_dimensions':[4,34],'dimensions_checked':len(rows),'fourfold':rows[0],'fourfold_minimal_quadratic_relations':20,'fourfold_codimension':6,'all_dimension_proof':'manuscript symbolic formulas, not finite enumeration'},indent=2))

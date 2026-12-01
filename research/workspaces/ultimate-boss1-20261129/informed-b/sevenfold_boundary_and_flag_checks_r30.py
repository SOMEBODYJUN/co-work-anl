"""Independent finite flag calculation and exact Q(sqrt(2)) tests of the ternary atlas."""

from collections import Counter
from functools import cmp_to_key
from itertools import combinations, product
import json
import random

from ternary_domain_certificate_r30 import E, EDGES, check, combination, det, dot


def apply_binary(matrix, v):
    total = 0
    for i, col in enumerate(matrix):
        if v & (1 << i):
            total ^= col
    return total


def flags():
    vectors = range(8)
    group = [m for m in product(range(1,8), repeat=3)
             if {apply_binary(m,x) for x in vectors} == set(vectors)]
    stabilizer = [m for m in group if m[0] == 1]
    subspaces = set()
    for size in range(4):
        for basis in combinations(range(1,8), size):
            subspaces.add(frozenset(apply_binary(basis,x) for x in range(1 << size)))
    observations = Counter()
    face_groups = Counter()
    for subspace in subspaces:
        d = (len(subspace)-1).bit_length()
        over_base = [m for m in stabilizer if
                     all((apply_binary(m,x)^x) in subspace for x in vectors)]
        kernel_image = {tuple(apply_binary(m,x) for x in sorted(subspace)) for m in over_base}
        lower = [space for space in subspaces if space <= subspace]
        orbits = {min(tuple(sorted(apply_binary(m,x) for x in space)) for m in over_base)
                  for space in lower}
        vertical = 1 in subspace
        expected = 2*d if vertical else d+1
        assert len(orbits) == expected
        if d == 2:
            assert len(kernel_image) == (2 if vertical else 6)
        observations[d,vertical,len(kernel_image),len(orbits)] += 1
        if d == 1:
            preserving = [m for m in stabilizer
                          if all(apply_binary(m,x) in subspace for x in subspace)]
            representatives = {x: min(x^y for y in subspace) for x in vectors}
            quotient_image = {tuple(representatives[apply_binary(m,x)] for x in vectors)
                              for m in preserving}
            assert len(quotient_image) == (6 if vertical else 2)
            face_groups[vertical,len(quotient_image)] += 1
    assert len(subspaces) == 16 and len(group) == 168 and len(stabilizer) == 24
    return {"ambient_GL3_mod_two": len(group), "actual_point_stabilizer": len(stabilizer),
            "vertical_subspace_flags": [
                {"dimension":d,"contains_tau":v,"kernel_image_order_mod_two":g,
                 "regular_types_per_F":t,"number_of_subspaces":k}
                for (d,v,g,t),k in sorted(observations.items())],
            "rank_two_quotient_faces": [
                {"radical_contains_tau":v,"quotient_action_order_mod_two":g,"number_of_radicals":k}
                for (v,g),k in sorted(face_groups.items())]}


def add(p, q):
    return (p[0]+q[0],p[1]+q[1])


def negate(p):
    return (-p[0],-p[1])


def sign(p):
    # p is represented exactly as a+b sqrt(2).
    a,b = p
    if a == 0:
        return (b>0)-(b<0)
    if b == 0 or (a>0)==(b>0):
        return (a>0)-(a<0)
    difference = a*a-2*b*b
    return ((difference>0)-(difference<0)) * ((a>0)-(a<0))


def compare(p,q):
    return sign(add(p,negate(q)))


def transpose(m):
    return tuple(zip(*m))


def inverse_cols(m):
    # Columns of the inverse are the coordinates of standard vectors in this basis.
    a,b,c=m
    denominator=det(*m)
    assert abs(denominator)==1
    return tuple(tuple(x//denominator for x in (det(e,b,c),det(a,e,c),det(a,b,e))) for e in E)


def qw(weights,cost):
    return (sum(w[0]*a for w,a in zip(weights,cost)),sum(w[1]*a for w,a in zip(weights,cost)))


def boundary():
    data=check(True)
    lists={tuple(row["first_row_mod_two"]):row["candidates"] for row in data["seven_cosets"]}
    rng=random.Random(70419)
    counts=Counter()
    most=0
    for index in range(160):
        matrix=list(E)
        for _ in range(9):
            i,j=rng.sample(range(3),2)
            multiple=rng.choice((-3,-2,-1,1,2,3))
            matrix[i]=tuple(x+multiple*y for x,y in zip(matrix[i],matrix[j]))
        assert abs(det(*matrix))==1
        a,b=matrix[:2]
        if index%4==0:
            b=(0,0,0)
        def inner(x,y):
            return (dot(a,x)*dot(a,y),dot(b,x)*dot(b,y))
        v=[(-1,-1,-1),*E]
        steps=0
        while True:
            pair=next(((i,j) for i,j in combinations(range(4),2) if sign(inner(v[i],v[j]))>0),None)
            if pair is None:
                break
            i,j=pair
            old=v.copy()
            for k in range(4):
                if k==i:
                    v[k]=tuple(-x for x in old[i])
                elif k!=j:
                    v[k]=tuple(x+y for x,y in zip(old[k],old[i]))
            before=tuple(sum(inner(x,x)[s] for x in old) for s in range(2))
            after=tuple(sum(inner(x,x)[s] for x in v) for s in range(2))
            decrease=tuple(2*z for z in inner(old[i],old[j]))
            assert add(after,decrease)==before and sign(decrease)>0
            steps+=1
        most=max(steps,most)
        assert all(abs(det(*cols))==1 for cols in combinations(v,3))
        weights=[negate(inner(v[0],v[i])) for i in (1,2,3)]
        weights.extend(negate(inner(v[i],v[j])) for i,j in ((1,2),(1,3),(2,3)))
        assert all(sign(z)>=0 for z in weights)
        for i,j in product(range(3),repeat=2):
            assert qw(weights,[l[i]*l[j] for l in EDGES])==inner(v[i+1],v[j+1])
        T=transpose(inverse_cols(v[1:]))
        parity=tuple(col[0]%2 for col in T)
        candidates=lists[parity]
        values=[qw(weights,item["six_costs"]) for item in candidates]
        selected=min(range(len(values)),key=cmp_to_key(lambda i,j:compare(values[i],values[j])))
        S=candidates[selected]["columns"]
        h=transpose(tuple(combination(S,col) for col in inverse_cols(T)))
        assert abs(det(*h))==1 and tuple(x%2 for x in h[0])==(1,0,0)
        assert all(compare(values[selected],p)<=0 for p in values)
        counts[(1 if b==(0,0,0) else 2, not(a[0]%2 or b[0]%2))]+=1
    assert len(counts)==4
    return {"coefficients":"exact integers a+b sqrt(2)", "sample_forms":sum(counts.values()),
            "largest_number_of_strict_superbase_moves":most, "tests_by_type":[
                {"rank":r,"translation_zero_in_quotient":z,"forms":n}
                for (r,z),n in sorted(counts.items())],
            "scope":"finite diagnostics; the paper proves all forms on each rational quotient"}


if __name__=="__main__":
    print(json.dumps({"finite_flags":flags(),"boundary_reduction":boundary()},indent=2))

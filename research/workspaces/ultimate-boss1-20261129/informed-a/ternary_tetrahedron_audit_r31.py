"""Audit Selling costs through labelled lattice tetrahedra and complementary slices.

No authors' data, matrices or other programs are inputs. A bounded seed constructs
witnesses; a separate exhaustive, unbounded test is necessary to accept the seed.
"""
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, permutations, product
from math import comb, gcd, isqrt
import json


EDGES = ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))
ZERO = (0, 0, 0)
INF = float('inf')


def minus(x, y):
    return tuple(a-b for a, b in zip(x, y))


def plus(x, y):
    return tuple(a+b for a, b in zip(x, y))


def norm(v):
    x, y, z = v
    return x*(20*x+y+2*z) + y*(x+23*y+3*z) + z*(2*x+3*y+26*z)


def cross(x, y):
    return tuple(x[(i+1)%3]*y[(i+2)%3]-x[(i+2)%3]*y[(i+1)%3] for i in range(3))


def primitive_span(vs):
    if not vs:
        return True
    if len(vs) == 1:
        return gcd(*vs[0]) == 1
    minors = cross(vs[0], vs[1])
    if len(vs) == 2:
        return gcd(*minors) == 1
    return abs(sum(x*y for x,y in zip(minors, vs[2]))) == 1


@lru_cache(None)
def steps(cap, parity):
    radius = isqrt(cap//17)
    return tuple(v for v in product(range(-radius, radius+1), repeat=3)
                 if v[0]%2 == parity and gcd(*v)==1 and norm(v)<=cap)


def below(x, y):
    return all(a<=b for a,b in zip(x,y))


def seed(colours, cap=200):
    palette = [steps(cap, c) for c in colours[1:]]
    costs = set()
    for x,y,z in product(*palette):
        if not primitive_span((x,y,z)):
            continue
        vertices = (ZERO, x, y, z)
        lengths = tuple(norm(minus(vertices[i], vertices[j])) for i,j in EDGES)
        if max(lengths) <= cap:
            costs.add(lengths)
    antichain = []
    for row in sorted(costs, key=lambda a: (sum(a),a)):
        if not any(below(other,row) for other in antichain):
            antichain.append(row)
    return tuple(sorted(antichain))


@lru_cache(None)
def maximal_complement(dimension, rows):
    """Sweep the first-coordinate thresholds; only the top of each slab matters."""
    if not rows:
        return ((INF,)*dimension,)
    if dimension == 0:
        return ()
    thresholds = sorted({row[0] for row in rows})
    maximal = []
    for cap in reversed([val-1 for val in thresholds]+[INF]):
        tails = tuple(sorted({row[1:] for row in rows if row[0]<=cap}))
        for tail in maximal_complement(dimension-1,tails):
            choice = (cap,)+tail
            if not any(below(choice,previous) for previous in maximal):
                maximal.append(choice)
    return tuple(maximal)


def test_unbounded_box(caps, colours):
    """Anchor each connected bounded-edge component, then place all its vertices."""
    finite = [(k,i,j) for k,(i,j) in enumerate(EDGES) if caps[k]!=INF]
    todo = {0,1,2,3}
    order = []
    while todo:
        present = set(range(4))-todo
        touching = [(caps[k], k, i if i in present else j, j if i in present else i)
                    for k,i,j in finite if (i in present)!=(j in present)]
        if touching:
            cap,k,anchor,new = min(touching)
            order.append((new,anchor,cap))
        else:
            new = min(todo)
            order.append((new,None,None))
        todo.remove(new)
    rank = sum(a is not None for _,a,_ in order)

    def place(index, positions, independent):
        if index == len(order):
            return True
        new, anchor, cap = order[index]
        if anchor is None:
            return place(index+1, positions | {new:ZERO}, independent)
        for vector in steps(cap, colours[new]^colours[anchor]):
            extended = independent + (vector,)
            if not primitive_span(extended):
                continue
            candidate = plus(positions[anchor],vector)
            pos = positions | {new:candidate}
            if any(i in pos and j in pos and norm(minus(pos[i],pos[j]))>caps[k]
                   for k,i,j in finite):
                continue
            if place(index+1,pos,extended):
                return True
        return False

    assert not place(0,{},()), (caps,colours)
    return rank


def cost_audit():
    abstract = {}
    for representative in ((0,1,0,0),(0,1,1,0)):
        minima = seed(representative)
        boxes = maximal_complement(6,minima)
        ranks = Counter(test_unbounded_box(box,representative) for box in boxes)
        for permutation in permutations(range(4)):
            colours = tuple(representative[i]^representative[permutation[0]] for i in permutation)
            relabel = [EDGES.index(tuple(sorted((permutation[i],permutation[j])))) for i,j in EDGES]
            rows = tuple(sorted(tuple(row[k] for k in relabel) for row in minima))
            maximum = tuple(sorted(tuple(box[k] for k in relabel) for box in boxes))
            previous = abstract.setdefault(colours[1:],(rows,maximum,dict(sorted(ranks.items()))))
            assert previous == (rows,maximum,dict(sorted(ranks.items())))
    assert len(abstract)==7
    result = []
    for row,(costs,boxes,ranks) in sorted(abstract.items()):
        assert set(maximal_complement(6,costs))==set(boxes)
        result.append({'row':row,'costs':len(costs),'boxes':len(boxes),'forest_ranks':ranks,
                       'max_cost':max(max(c) for c in costs),
                       'cost_sha256':sha256(json.dumps(costs,separators=(',',':')).encode()).hexdigest()})
    assert (sum(v['costs'] for v in result),sum(v['boxes'] for v in result))==(336,824)
    return result


def act(columns,mask):
    ans = 0
    for j, column in enumerate(columns):
        if mask & (1<<j):
            ans ^= column
    return ans


def flags():
    spaces = {frozenset((0,))}
    for vec in range(1,8):
        spaces |= {frozenset(space | {x^vec for x in space}) for space in spaces}
    # Actual point stabilizer, generated by all second/third column completions.
    matrices = [(1,x,y) for x in range(2,8) for y in range(2,8) if y not in (x,x^1)]
    assert len(spaces)==16 and len(matrices)==24
    counts = Counter()
    for space in spaces:
        def quotient(z):
            return min(z^x for x in space)
        preserving = [m for m in matrices if {act(m,x) for x in space}==space]
        fixing = [m for m in preserving if all(quotient(act(m,x))==quotient(x) for x in range(8))]
        kernels = {tuple(act(m,x) for x in sorted(space)) for m in fixing}
        faces = {tuple(quotient(act(m,x)) for x in range(8)) for m in preserving}
        lower = [v for v in spaces if v<=space]
        orbits = {min(tuple(sorted(act(m,x) for x in v)) for m in fixing) for v in lower}
        d = len(space).bit_length()-1
        counts[(d,1 in space,len(kernels),len(faces),len(orbits))]+=1
        assert len(orbits)==(2*d if 1 in space else d+1)
    return [{'d':d,'vertical':v,'kernel_group_mod_two':k,'face_group_mod_two':f,
             'regular_types':t,'multiplicity':m} for (d,v,k,f,t),m in sorted(counts.items())]


def actual_twisted_sections():
    answer = []
    for m in range(1,7):
        pos,neg=comb(m+3,3),comb(m+1,3)
        dims = [12*m*m*pos,6*m*m*(pos+neg)]
        answer.append({'power':m,'vertical_horizontal':dims,
                       'order_three_kernel_twist':dims if m%3==0 else [0,0]})
    assert answer[2]['order_three_kernel_twist']==[2160,1296]
    return answer


if __name__=='__main__':
    print(json.dumps({'costs_and_unbounded_exclusions':cost_audit(), 'flags':flags(),
                      'rank_two_quotient_section_algebras':actual_twisted_sections()},indent=2))

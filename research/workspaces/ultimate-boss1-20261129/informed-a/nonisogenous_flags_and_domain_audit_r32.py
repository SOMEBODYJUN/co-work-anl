"""Independent binary flags, period gluings and sharp binary-domain arithmetic."""
from collections import Counter
from itertools import product
import json
from math import gcd


def all_spaces(dimension):
    """Generate each subspace by repeated joins, without enumerating matrices."""
    zero = frozenset({0})
    spaces = {zero}
    pending = [zero]
    while pending:
        subspace = pending.pop()
        for vector in range(1, 1 << dimension):
            if vector in subspace:
                continue
            larger = subspace | frozenset(vector ^ old for old in subspace)
            if larger not in spaces:
                spaces.add(larger)
                pending.append(larger)
    return sorted(spaces, key=lambda s: (len(s), sorted(s)))


def rank(space):
    return len(space).bit_length() - 1


def flags():
    spaces = all_spaces(4)
    below = {kernel: [line for line in spaces if line <= kernel] for kernel in spaces}
    distribution = Counter()
    tested = 0
    proper_two_direction = 0
    for first, second in product(range(16), repeat=2):
        if first == second == 0:
            continue
        values = (0, first, second, first ^ second)
        image = frozenset(values)
        for kernel in spaces:
            fixed = kernel & image
            d, k = rank(kernel), rank(fixed)
            seen = set()
            for sub in below[kernel]:
                labelled = tuple(w for w, x in enumerate(values) if x in sub)
                index = (rank(sub), fixed & sub)
                assert set(values[w] for w in labelled) == index[1]
                seen.add((rank(sub), labelled))
            expected_count = (d - k + 1) * (1, 2, 5)[k]
            assert len(seen) == expected_count
            distribution[d, k, len(seen)] += 1
            tested += len(below[kernel])
            proper_two_direction += int(0 < d < 4 and rank(image) == 2 and k == 1)
    # Orbits by elementary generators of the pointwise parabolic, independent of labels.
    orbits = {}
    for d in range(5):
        for k in range(min(2, d) + 1):
            fixed = frozenset(range(1 << k))
            unseen = set(all_spaces(d))
            representatives = []
            while unseen:
                first = next(iter(unseen))
                queue = [first]
                unseen.remove(first)
                orbit = {first}
                while queue:
                    L = queue.pop()
                    for j in range(k, d):
                        for i in range(d):
                            if i == j:
                                continue
                            moved = frozenset(x ^ ((1 << i) if x & (1 << j) else 0) for x in L)
                            if moved in unseen:
                                unseen.remove(moved)
                                orbit.add(moved)
                                queue.append(moved)
                assert len({(rank(L), L & fixed) for L in orbit}) == 1
                representatives.append((rank(first), first & fixed))
            assert len(set(representatives)) == len(representatives) == (d-k+1)*(1, 2, 5)[k]
            orbits[f'{d},{k}'] = len(representatives)
    return {'ambient_dimension_four_subspaces':len(spaces), 'all_nonzero_actual_tensors':255,
            'all_tensor_structure_pairs':len(spaces)*255, 'nested_flags':tested,
            'rank_two_tensors_with_proper_kernel_meeting_in_one_direction':proper_two_direction,
            'actual_label_counts_by_d_k_count':{','.join(map(str,key)):v for key,v in sorted(distribution.items())},
            'direct_elementary_generator_orbits':orbits}


def binary():
    # Enumerate actual changes of integral basis with determinant of absolute value one.
    # Verify short-vector ties and strong separation for many *different* closed/interior forms.
    checked = Counter()
    for fixed in (False, True):
        def inside(a,b,c,strict):
            return min(b,a-2*b,c-(b if fixed else a)) >= int(strict)
        matrices = [(x,y,z,t) for x,y,z,t in product(range(-3,4), repeat=4)
                    if abs(x*t-y*z)==1 and (not fixed or (x%2,y%2)==(1,0))]
        eligible = {(x,y) for x,y,_,_ in matrices}
        for a,b,c in product(range(8),range(5),range(8)):
            if not inside(a,b,c,False):
                continue
            Q = lambda x,y: a*x*x+2*b*x*y+c*y*y
            assert min(Q(x,y) for x,y in eligible) == a
            checked['closed_shortest_tests'] += 1
            if inside(a,b,c,True):
                images = [(x,y,z,t) for x,y,z,t in matrices if inside(Q(x,y),a*x*z+b*(x*t+y*z)+c*y*t,Q(z,t),False)]
                assert set(images)=={(1,0,0,1),(-1,0,0,-1)}
                checked['interior_form_matrix_tests'] += len(matrices)
        cusp_matrices = [(x,y,z,t) for x,y,z,t in product(range(-8,9), repeat=4)
                        if abs(x*t-y*z)==1 and (not fixed or (x%2,y%2)==(1,0))]
        for p,q in product(range(-4,5),repeat=2):
            if gcd(p,q)!=1:
                continue
            assert any(inside((p*x+q*y)**2,(p*x+q*y)*(p*z+q*t),(p*z+q*t)**2,False) for x,y,z,t in cusp_matrices)
            checked['rank_one_kernel_tests'] += 1
    return dict(checked)


def periods():
    # Integral four-period columns modulo the single common extra half-period.
    # Count actual subgroup intersections, including all three labelled lines in E[2].
    result=Counter()
    for r,s in product(range(3),range(2)):
        mask=(1 << (2*r))-1
        for first,second in product(range(1 << (2*r)),range(1 << (2*s))):
            z=first | (second << (2*r))
            B1={min(x,x^z) for x in range(mask+1)}
            B2={min(x<<(2*r),(x<<(2*r))^z) for x in range(1<<(2*s))}
            assert len(B1 & B2)==1+int(bool(first and second))
            if first and second:
                assert min(first,first^z) in B1 & B2
            result[len(B1 & B2)]+=1
    return {str(k):v for k,v in sorted(result.items())}


if __name__ == '__main__':
    print(json.dumps({'flags':flags(),'both_binary_domains':binary(),'diagonal_intersection_orders':periods()},indent=2))

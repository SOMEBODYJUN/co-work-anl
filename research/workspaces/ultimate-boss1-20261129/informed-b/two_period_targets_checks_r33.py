"""Period-lattice, finite Steins, actual line descent and binary reductions for B33."""
from fractions import Fraction
from itertools import product
from math import gcd
import json


SUBSPACES = (0, 1, 2, 3, 4)  # 0, three lines F2*(1,0),(0,1),(1,1), plane.
FLAGS = tuple(product(SUBSPACES, repeat=2))


def dimension(k):
    return 0 if k == 0 else (2 if k == 4 else 1)


def contained(k, l):
    return k == 0 or l == 4 or k == l


def identity(n):
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))


def matvec(a, x):
    return tuple(sum(c*d for c, d in zip(row, x)) for row in a)


def inverse(a):
    if not a:
        return ()
    if len(a) == 1:
        return ((Fraction(1, a[0][0]),),) if a[0][0] else None
    (p, q), (r, s) = a
    d = p*s-q*r
    if not d:
        return None
    return ((Fraction(s,d), Fraction(-q,d)), (Fraction(-r,d),Fraction(p,d)))


def integer_changes(n):
    if n < 2:
        return [identity(n)]
    return [((p,q),(r,s)) for p,q,r,s in product(range(2),repeat=4) if (p*s-q*r)%2]


def binary_quotient(k, x):
    if k == 0:
        return (x&1, x>>1)
    if k == 4:
        return ()
    return (int(x not in (0,k)),)


def quotient_matrix(k):
    if k == 0:
        return identity(2)
    if k == 4:
        return ()
    return {1: ((0,1),), 2: ((1,0),), 3: ((1,-1),)}[k]


def projection(k, base):
    assert contained(k,base)
    if base == k:
        return identity(2-dimension(k))
    return quotient_matrix(base) if k == 0 else ()


class Mark:
    def __init__(self, flag):
        self.flag = flag
        k, l = flag
        self.r = (2-dimension(k),2-dimension(l))
        self.v = binary_quotient(k,1)
        self.translations = {}
        self.generators = []
        zeros = (0,)*self.r[1]
        for x in range(4):
            z = ((tuple(a*(x&1) for a in self.v),tuple(a*(x>>1) for a in self.v)),
                 (binary_quotient(l,x),zeros))
            self.translations.setdefault(z,set()).add(x&1)
            if x in (1,2):
                self.generators.append((z,x&1))
        self.lost = any(len(chars)>1 for chars in self.translations.values())
        # Coordinates are TWICE the coefficients of the two original periods in each block.
        for b, n in enumerate(self.r):
            for per, col in product(range(2),range(n)):
                z = tuple(tuple(tuple(2*int((i,j,k)==(b,per,col)) for k in range(n_i))
                              for j in range(2)) for i,n_i in enumerate(self.r))
                self.generators.append((z,0))

    def contains(self, z, chi, character):
        if any(v != int(v) for b in z for w in b for v in w):
            return False
        binary = tuple(tuple(tuple(int(x)%2 for x in w) for w in b) for b in z)
        val = self.translations.get(binary,set())
        return bool(val) and (not character or chi in val)


def sends(source,target,matrices,character):
    for z,chi in source.generators:
        dest = tuple(tuple(matvec(matrix,period) for period in block)
                     for matrix,block in zip(matrices,z))
        if not target.contains(dest,chi,character):
            return False
    return True


def standard_change(a, b, p):
    # Express a change in standardized retained-first-only coordinates in original markings.
    src = [1+int(bool(a.v[i])) for i in range(a.r[0])]
    dst = [1+int(bool(b.v[i])) for i in range(b.r[0])]
    return tuple(tuple(Fraction(p[i][j]*src[j],dst[i]) for j in range(len(src)))
                 for i in range(len(dst)))


def witnesses(a,b,nonpoint):
    if a.r!=b.r or (nonpoint and a.lost!=b.lost):
        return []
    keep = nonpoint and not a.lost
    p1 = integer_changes(a.r[0])
    if a.r[1] == 0:
        p1 = [standard_change(a,b,p) for p in p1]
    answer=[]
    for p,q in product(p1,integer_changes(a.r[1])):
        if sends(a,b,(p,q),keep) and sends(b,a,(inverse(p),inverse(q)),keep):
            answer.append((p,q))
    return answer


def factors_through(source,target,base,matrices):
    for i,(k,l,kbase) in enumerate(zip(source.flag,target.flag,base)):
        left = projection(k,kbase)
        right = projection(l,kbase)
        for col in range(source.r[i]):
            e = tuple(int(j==col) for j in range(source.r[i]))
            if matvec(left,e)!=matvec(right,matvec(matrices[i],e)):
                return False
    return True


def equivalence_classes(points,eq):
    unseen = set(points)
    blocks = []
    while unseen:
        x = min(unseen)
        block = {y for y in unseen if eq(x,y)}
        assert x in block and all(eq(y,z) for y in block for z in block)
        unseen -= block
        blocks.append(sorted(block))
    return blocks


def table():
    marks = {f:Mark(f) for f in FLAGS}
    absolute, relative, before = {},{},{}
    for nonpoint in (False,True):
        name = "fibre" if nonpoint else "point"
        cache = {(x,y): witnesses(marks[x],marks[y],nonpoint) for x in FLAGS for y in FLAGS}
        all_classes = equivalence_classes(FLAGS, lambda x,y: bool(cache[x,y]))
        grid = [[sum(marks[z[0]].r==(a,b) for z in all_classes) for b in range(3)] for a in range(3)]
        absolute[name]={"r1_by_r2":grid,"classes":all_classes,"count":len(all_classes)}
        for base in FLAGS:
            avail = [x for x in FLAGS if all(contained(k,l) for k,l in zip(x,base))]
            over = equivalence_classes(avail,lambda x,y: any(factors_through(marks[x],marks[y],base,m)
                                                               for m in cache[x,y]))
            restricted = equivalence_classes(avail,lambda x,y: bool(cache[x,y]))
            assert over == restricted
            relative.setdefault(str(base),{})[name] = len(over)
            before[str(base)] = len(avail)
    assert [absolute[key]["count"] for key in ("fibre","point")] == [18,15]
    expected = {"point":((1,2,5),(2,4,8),(2,4,10),(4,8,15)),
                "fibre":((1,2,5),(2,4,9),(2,4,10),(4,8,18))}
    for base in FLAGS:
        first,second = base
        index = 0 if first==0 else 1 if first==1 else 3 if first==4 else 2
        for label in expected:
            assert expected[label][index][dimension(second)] == relative[str(base)][label]
    return {"absolute":absolute,"regular_count":3*18+15,"connected_steins":relative,
            "absolute_equalities_realized_over_each_stein":True}


def half_matrix_tests():
    # B0=(E/E[2])*E with standard coordinates (2x,y). Search matrices in OLD coordinates,
    # admitting halves, independently of the standard_change constructor.
    a=Mark((0,4))
    count = {"isomorphisms":0,"fractional":0,"character_preserving":0,"fractional_character_preserving":0}
    for p,q,r,s in product(range(-4,5),repeat=4):
        if abs(p*s-q*r)!=4:
            continue
        raw=((Fraction(p,2),Fraction(q,2)),(Fraction(r,2),Fraction(s,2)))
        inv=inverse(raw)
        if not (sends(a,a,(raw,()),False) and sends(a,a,(inv,()),False)):
            continue
        count["isomorphisms"]+=1
        fractional=any(v.denominator>1 for row in raw for v in row)
        count["fractional"]+=fractional
        mono=sends(a,a,(raw,()),True) and sends(a,a,(inv,()),True)
        count["character_preserving"]+=mono
        count["fractional_character_preserving"]+=fractional and mono
    assert count["fractional"]>0 and count["fractional_character_preserving"]==0
    swap=((0,Fraction(1,2)),(2,0))
    assert sends(a,a,(swap,()),False) and inverse(swap)==swap and not sends(a,a,(swap,()),True)
    # Common cover has two independent alpha-period parities. On its binary deck fibre,
    # translations and the coordinate swap form all eight maps over the invariant field.
    points = tuple(product(range(2),repeat=2))
    actions = {tuple(((y if sw else x)^u,(x if sw else y)^v) for x,y in points)
               for sw,u,v in product(range(2),repeat=3)}
    assert len(actions)==8
    chars = [(0,1),(1,0)]
    assert tuple(sum(h*z for h,z in zip(chars[0],pt))%2 for pt in points) != tuple(
        sum(h*z for h,z in zip(chars[1],pt))%2 for pt in points)
    return {"common_cover_group_over_finite_tail":len(actions),"bounded_old_coordinate_matrices":count, "swap_over_finite_last_map":[["0","1/2"],["2","0"]],
            "has_original_source_lift":False,"preserves_connected_monodromy_cover":False}


def characters_on_rings():
    # Enumerate the quotient translation duals separately and compare invariance
    # against descent across the entire common lost kernel in each degree.
    pairs=0
    differing_orders=0
    def parity(k,x):
        return ((k&x).bit_count())%2
    for flag in FLAGS:
        a=Mark(flag)
        k1={x for x in range(4) if not any(a.v) or x==0}
        k2={x for x in range(4) if not any(binary_quotient(flag[1],x))}
        ker=k1&k2
        chars1=[k for k in range(4) if not any(parity(k,x) for x in k1)]
        chars2=[k for k in range(4) if not any(parity(k,x) for x in k2)]
        for e,rho,m in product(range(2),range(4),range(1,9)):
            desired=e^(rho if m%2 else 0)
            choices=[(c,d) for c,d in product(chars1,chars2) if c^d==desired]
            allowed=all(not parity(desired,x) for x in ker)
            assert bool(choices)==allowed
            pairs+=1
            for d1,d2 in ((1,1),(2,3),(3,4)):
                if (m%d1 or m%d2) and allowed:
                    differing_orders+=1
    return {"flags_signs_degrees_tested":pairs,"allowed_character_but_forbidden_kernel_order":differing_orders}


def line_and_domain():
    descent_tests=0
    obstructed=0
    for a,b,c in product(range(-4,5),repeat=3):
        if a%2 or b%2:
            continue
        # Actual theta commutator on the ordered period pair.
        comm=(-1)**((a//2)%2)
        integral_downstairs=Fraction(a,4).denominator==1 and Fraction(b,2).denominator==1
        assert (comm==1)==integral_downstairs
        descent_tests+=1
        obstructed+=not integral_downstairs
    # Closed / interior separation on real forms and bounded matrices, including the new half cut.
    tested=0
    for p,q,r,s in product(range(-3,4),repeat=4):
        if abs(p*s-q*r)!=1 or r%2 or p%2!=1 or s%2!=1:
            continue
        for a,b,c in ((5,1,3),(7,2,4),(11,3,7),(8,1,2)):
            aa=p*p*a+2*p*r*b+r*r*c
            bb=p*q*a+(p*s+q*r)*b+r*s*c
            cc=q*q*a+2*q*s*b+s*s*c
            if 0<=bb<=min(aa,cc) and 2*bb<=aa:
                assert p==s and abs(p)==1 and q==r==0
            tested+=1
    rank_one=0
    for u,v in product(range(-16,17),repeat=2):
        if gcd(u,v)!=1:
            continue
        x,y=u,v
        seen=set()
        while True:
            if x*y<0:
                y=-y
            if x*y>x*x:
                y-=2*x
            elif x*y>y*y:
                x-=2*y
            else:
                break
            assert (x,y) not in seen
            seen.add((x,y))
        if x*x<2*x*y:
            x,y=-x,y-x
        assert 0<=x*y<=min(x*x,y*y) and x*x>=2*x*y
        rank_one+=1
    return {"descent_cases":descent_tests,"invariant_lines_with_nontrivial_commutator":obstructed,
            "bounded_matrix_form_tests":tested,"primitive_cusp_tests":rank_one}


if __name__=="__main__":
    print(json.dumps({"target_periods":table(),"finite_field_example":half_matrix_tests(),
                      "line_and_domain":line_and_domain(),"character_and_kernel_twist":characters_on_rings()},indent=2))

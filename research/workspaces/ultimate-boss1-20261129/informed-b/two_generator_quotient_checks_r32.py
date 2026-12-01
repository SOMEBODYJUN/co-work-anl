"""Enumerate projected deck translations, characters, over-base isomorphisms and binary domains."""
from functools import lru_cache
from itertools import product
from math import gcd
import json

D = range(4)
ZERO, FULL = frozenset([0]), frozenset(D)
SPACES = [ZERO, *(frozenset((0,i)) for i in (1,2,3)), FULL]
IDENTITY = tuple(D)
B = frozenset((0,2))
CHI = lambda x: x & 1


@lru_cache(None)
def linear(n):
    if n==0: return [(0,)]
    if n==1: return [(0,1)]
    return [(0,x,y,x^y) for x,y in product(D,repeat=2) if x and y and x!=y]


def proj(k):
    if len(k)==1: return tuple(D)
    if len(k)==4: return (0,0,0,0)
    return tuple(int(x not in k) for x in D)


def dim(k):
    return len(k).bit_length()-1


HCHI = [h for h in linear(2) if all(CHI(h[x])==CHI(x) for x in D)]


def data(flag,fibre):
    q,r=map(proj,flag)
    trans={(q[x],r[x]) for x in D}
    killed=bool(fibre and any(CHI(x) for x in flag[0]&flag[1]))
    char={} if not fibre or killed else {(q[x],r[x]):CHI(x) for x in D}
    return trans,killed,char


def picture_isom(left,right,base,fibre,allowed):
    """Search all independent quotient basis changes before examining any common deck lift."""
    if list(map(len,left))!=list(map(len,right)): return False
    t1,dead1,c1=data(left,fibre)
    t2,dead2,c2=data(right,fibre)
    if dead1!=dead2: return False
    ql,qr,q0=([proj(k) for k in pair] for pair in (left,right,base))
    def possible(i):
        h=linear(2-dim(left[i]))
        return [(p,tuple(next(q0[i][x] for x in D if qr[i][x]==p[ql[i][j]]) for j in D)) for p in h]
    for (u,bu),(v,bv) in product(possible(0),possible(1)):
        # q0 factors through qr and ql. Equality supplies the fixed-base condition.
        if not any(bu==tuple(q0[0][h[x]] for x in D) and
                   bv==tuple(q0[1][h[x]] for x in D) for h in allowed): continue
        if {(u[x],v[y]) for x,y in t1}!=t2: continue
        if not c1 or all(c1[x,y]==c2[u[x],v[y]] for x,y in t1):
            return True
    return False


def class_count(base,fibre,allowed):
    flags=[(x,y) for x in SPACES for y in SPACES if x<=base[0] and y<=base[1]]
    reps=[]
    for flag in flags:
        if not any(picture_isom(flag,other,base,fibre,allowed) for other in reps):
            reps.append(flag)
    return len(reps)


def group_tables():
    types={}
    checked_pairs=0
    for base in product(SPACES,repeat=2):
        d=sorted(map(dim,base))
        for fibre in (False,True):
            count=class_count(base,fibre,[IDENTITY])
            if d[1]<2: expected=(d[0]+1)*(d[1]+1)
            elif d==[2,2]: expected=17 if fibre else 10
            elif d==[1,2]:
                line=next(k for k in base if len(k)==2)
                expected=8 if (not fibre or line==B) else 10
            else: expected=5
            assert count==expected,(base,fibre,count,expected)
            key=(str(d), "line=ker" if d==[1,2] and B in base else "other",str(fibre))
            types[key]=count
            checked_pairs+=1
    extra={}
    transpositions=[p for p in linear(2) if sum(p[x]==x for x in (1,2,3))==1]
    subgroups={"identity":[IDENTITY], "three_cycle":[p for p in linear(2)
                if p==IDENTITY or all(p[x]!=x for x in (1,2,3))], "symmetric":linear(2)}
    for t in transpositions:
        fixed=next(x for x in (1,2,3) if t[x]==x)
        subgroups[f"reflection_fixing_{fixed}"]=[IDENTITY,t]
    for group_name,group in subgroups.items():
        for f in (False,True):
            c=class_count((FULL,ZERO),f,group)
            admissible=[p for p in group if not f or p in HCHI]
            orbit_count=len({frozenset(p[x] for p in admissible) for x in (1,2,3)})
            assert c==2+orbit_count
            extra[f"{group_name} / nonpoint={f}"]=c
    # Count the actual loss/survival strata before quotienting the 25 pairs.
    strata={}
    for flag in product(SPACES,repeat=2):
        t,k,c=data(flag,True)
        key=f"translation_rank_{len(t).bit_length()-1}_fibre_quotiented_{k}"
        strata[key]=strata.get(key,0)+1
    return dict(fixed_base_flag_rows=checked_pairs,absolute_nonpoint_per_row=17,
                absolute_point=10,absolute_regular=3*17+10,absolute_weak=3,
                fixed_stein_counts={" / ".join(k):v for k,v in sorted(types.items())},
                finite_tail_binary_images=extra,translation_strata_before_unmarking=strata)


def character_checks():
    # A quotient-character pair occurs on a tensor. Count its restrictions
    # directly, and then independently use annihilators of the lost translations.
    tested=0
    def parity(v):
        return v.bit_count()%2
    for flag in product(SPACES,repeat=2):
        K=flag[0]&flag[1]
        p1,p2=(proj(k) for k in flag)
        d1,d2=(2-dim(k) for k in flag)
        for rho,degree,fourfold_sign in product(D,range(1,5),(0,1)):
            hits=0
            for c1,c2 in product(range(2**d1),range(2**d2)):
                if all((parity(c1&p1[x])+parity(c2&p2[x])+fourfold_sign*CHI(x)
                        -degree*parity(rho&x))%2==0 for x in D):
                    hits+=1
            compatible=all((degree*parity(rho&x)-fourfold_sign*CHI(x))%2==0 for x in K)
            assert hits==(2**(d1+d2-2+dim(K)) if compatible else 0)
            tested+=1
    return tested


def act(Q,P):
    a,b,c=Q
    p,q,r,s=P
    return a*p*p+2*b*p*r+c*r*r, a*p*q+b*(p*s+q*r)+c*r*s,a*q*q+2*b*q*s+c*s*s


def domain_checks():
    pts=[(a,b,c) for a in range(1,9) for c in range(1,9) for b in range(1,min(a,c))]
    mats=[p for p in product(range(-4,5),repeat=4) if abs(p[0]*p[3]-p[1]*p[2])==1
          and p[0]%2==p[3]%2==1 and p[1]%2==p[2]%2==0]
    hits=0
    for Q,P in product(pts,mats):
        a,b,c=act(Q,P)
        if 0<=b<=min(a,c):
            assert P in [(1,0,0,1),(-1,0,0,-1)]
            hits+=1
    R=(1,0,-1,-1)
    assert all(act(act(Q,R),R)==Q for Q in pts)
    cusps=0
    for x,y in product(range(-9,10),repeat=2):
        if gcd(x,y)!=1: continue
        a,b,c=x*x,x*y,y*y
        while not (0<=b<=min(a,c)):
            if b<0: b=-b
            elif b>a: a,b,c=act((a,b,c),(1,-2,0,1))
            else: a,b,c=act((a,b,c),(1,0,-2,1))
        assert a*c==b*b
        cusps+=1
    return dict(interior_matrices_and_forms=len(pts)*len(mats),central_hits=hits,
                integral_rank_one_cusps=cusps,triangle_shear_test_forms=len(pts))


if __name__=="__main__":
    print(json.dumps(dict(flags=group_tables(),domains=domain_checks(),graded_character_tests=character_checks()),indent=2))

"""Exact affine-orbit count and moving-on-surface certificates at two mixed vertices."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import ceil, floor
import sys
sys.dont_write_bytecode = True
from shallow_slice_checks_009 import clip, dot, exact_rank, original_normals


def canonical(centers):
    _, second, third = centers
    representations = (second, tuple(-entry for entry in third))
    return min(tuple(sorted((entry + F(shift, 3)) % 1 for entry in vector))
               for vector in representations for shift in range(3))


def shallow_slices():
    """Reuse the R009 wedge clipping and retain the actual center coordinates."""
    roots = original_normals()
    first = (F(-8, 9),) + (F(1, 9),) * 8
    result = {}
    for residue in (2, 5, 8):
        entries = [i for i in range(-18, 19) if i % 9 == residue]
        for direction in combinations_with_replacement(entries, 9):
            if sum(direction) or dot(direction, direction) > 324:
                continue
            blocks = [[i for i, value in enumerate(direction) if value == level]
                      for level in sorted(set(direction))]
            wedge = []
            for block in blocks:
                for i, j in zip(block, block[1:]):
                    row = [0] * 9
                    row[i], row[j] = 1, -1
                    wedge.append((tuple(row), 0))
            rows = [(tuple(9*a for a in root), 9 + min(0, dot(root, direction)))
                    for root in roots]
            symmetric = [(row, bound) for row, bound in rows
                         if all([row[i] for i in block] == sorted(row[i] for i in block)
                                for block in blocks)]
            vertices = {tuple(16 if i == j else -2 for i in range(9)) + (1,):
                        511 ^ (1 << j) for j in range(9)}
            for i, (row, bound) in enumerate(wedge + sorted(symmetric, key=lambda pair: pair[1])):
                vertices = clip(vertices, row, bound, 1 << (i + 9))
            for vertex in vertices:
                active = [row for row, bound in rows if dot(row, vertex) == bound * vertex[-1]]
                if exact_rank(active) < 8:
                    continue
                second = tuple(F(entry, vertex[-1]) for entry in vertex[:-1])
                third = plus(first, second)
                translated = tuple(a - F(b, 9) for a, b in zip(second, direction))
                radii = (F(8, 9), dot(second, second), dot(translated, translated))
                ranks = (8, exact_rank([r for r in roots if dot(r, second) == 1]),
                         exact_rank([r for r in roots if dot(r, translated) == 1]))
                if max(ranks[1:]) >= 8:
                    continue
                centers = first, second, third
                result.setdefault(canonical(centers), (centers, radii, ranks))
    return list(result.values())


def lattice_nearest(y):
    candidates=[]
    for c in range(3):
        entries=[[F(i,3) for i in range(ceil(3*a)-3,floor(3*a)+4) if i%3==c] for a in y]
        for t in product(*entries):
            if not sum(t):
                gap=sum((a-b)**2 for a,b in zip(t,y))
                if gap<=1:
                    candidates.append((gap,t))
    radius=min(v for v,t in candidates)
    return radius,sorted(t for v,t in candidates if v==radius)


def rank(matrix):
    basis={}
    for vector in matrix:
        row=list(map(F,vector))
        for i,v in sorted(basis.items()):
            a=row[i]
            if a:
                row=[b-a*c for b,c in zip(row,v)]
        if any(row):
            i=next(i for i,x in enumerate(row) if x)
            basis[i]=[x/row[i] for x in row]
    return len(basis)


def normal_rows(levels):
    joint=[]
    ranks=[]
    for i, group in enumerate(levels):
        base=group[0]
        diffs=[tuple(a-b for a,b in zip(z,base)) for z in group[1:]]
        ranks.append(rank(diffs))
        for v in diffs:
            joint.append(((0,)*9 if i==1 else v)+((0,)*9 if i==0 else v))
    return tuple(ranks),rank(joint)


def vec(n,den):
    return tuple(F(a,den) for a in n)


def plus(a,b):
    return tuple(x+y for x,y in zip(a,b))


def minus(a,b):
    return tuple(x-y for x,y in zip(a,b))


def inputs():
    p=vec((-32,)+(4,)*8,36)
    a=vec((-25,)+(2,)*7+(11,),36)
    b=vec((-31,-4)+(5,)*7,36)
    c=vec((-26,10)+(1,)*6+(10,),36)
    return (p,a,plus(p,a)),(b,c,plus(b,c))


A=(-18,0,0,0,0,0,0,18,0)
B=(-18,0,0,0,0,0,0,0,18)
C=(-30,-12,6,6,6,6,6,6,6)
D=(-30,6,-12,6,6,6,6,6,6)
E=(-18,18,0,0,0,0,0,0,0)
U=(-12,-3,-3,-3,6,6,6,-3,6)
V=(-10,2,2,2,2,2,2,-10,8)
W=(-15,-6,3,3,3,3,3,3,3)
Z=(-14,4,-2,-2,4,4,4,-2,4)
T=(-15,3,-6,3,3,3,3,3,3)


def geometric_certificate(x,ds,terms):
    signatures=list(zip(*(tuple(t%1 for t in y) for y in x[:2])))
    blocks=[[i for i,s in enumerate(signatures) if s==n] for n in sorted(set(signatures))]
    total=[F(0)]*(3+2*(len(blocks)-1))
    assert sum(z[0] for z in terms)==1
    for weight,i,t0,y0 in terms:
        t,y=vec(t0,18),vec(y0,18)
        assert not sum(t) and all((3*v).denominator==1 and (v-t[0]).denominator==1 for v in t)
        rh,free_nearest=lattice_nearest(y)
        assert rh in (F(8,9),F(1))
        assert rank([minus(v,free_nearest[0]) for v in free_nearest[1:]]) == 8
        j=1 if i==0 else 0
        k=3-i-j
        z=[None]*3
        z[i],z[j]=t,y
        z[k]=plus(z[0],z[1]) if k==2 else minus(z[2],z[1-k])
        err=[minus(a,b) for a,b in zip(z,x)]
        constants=[(dot(a,a)+ds[m]-(2 if i==m else rh))/2 for m,a in enumerate(err)]
        moments=[sum(err[m][k] for k in b) for m in (0,1) for b in blocks[:-1]]
        total=[a+weight*b for a,b in zip(total,constants+moments)]
        print('  weight',weight,'fixed',i+1,'free radius squared',rh,
              'constant errors',*(str(z) for z in constants),
              'block sums',*(str(z) for z in moments))
    assert not any(total)
    print('  All three constant errors and all',2*(len(blocks)-1),'independent first block sums vanish.')


def main():
    types=shallow_slices()
    assert len(types)==8
    assert len({tuple(sorted(zip(d[1:],r[1:]))) for _,d,r in types})==8
    print('The single-shallow negative-margin slice has exactly eight residue multiset orbits.')
    shallow,no_hole=inputs()
    cases=[
        (shallow,(F(8,9),F(43,72),F(7,8)),(8,1,7),
         [(F(5,24),0,A,U),(F(1,8),0,A,V),(F(9,16),2,C,W),(F(5,48),2,B,W)]),
        (no_hole,(F(8,9),F(49,72),F(7,8)),(7,2,7),
         [(F(1,6),0,A,Z),(F(1,6),1,E,W),(F(5,36),2,C,W),(F(1,3),2,D,T),(F(7,36),2,B,W)])]
    assert any(canonical(x)==canonical(shallow) and d==cases[0][1] for x,d,_ in types)
    closest=[]
    for x,expected,expected_ranks,terms in cases:
        ds,levels=zip(*(lattice_nearest(z) for z in x))
        assert ds==expected and normal_rows(levels)==(expected_ranks,16)
        print('Vertex',*(str(z) for z in ds),'nearest ranks',*expected_ranks,'joint rank 16')
        geometric_certificate(x,ds,terms)
        closest.append(levels)
    shared=[sorted(set(a)&set(b)) for a,b in zip(*closest)]
    assert normal_rows(shared)==((7,1,7),15)
    print('The endpoint cells share a rank-15 nearest-label system, giving the common edge.')


if __name__=='__main__':
    main()

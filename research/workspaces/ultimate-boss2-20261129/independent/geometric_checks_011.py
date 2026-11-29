"""Replay four facet decompositions, abelian-fiber incidences, and central thresholds."""
import sys
sys.dont_write_bytecode = True

from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from itertools import combinations
from geometric_slice_checks_010 import (
    canonical, dot, lattice_nearest, minus, normal_rows, plus, rank, shallow_slices, vec,
)
with redirect_stdout(StringIO()):
    from shallow_flop_checks_008 import negative, null, tt


T = (-18, 0, 0, 0, 0, 0, 0, 0, 18)
T4 = (-18, 0, 0, 0, 0, 18, 0, 0, 0)
U = (-15, 3, 3, 3, 3, 3, 3, 3, -6)
V = (-6, -6, -6, -6, 3, 3, 3, 3, 12)
ROWS = [
    (6, (-2,-2,-2,-1,1,1,1,2,2), T,
     (-6,-6,-6,3,3,3,3,12,-6), (-15,3,3,3,3,3,3,-6,3),
     (-6,-6,-6,-6,3,3,3,12,3), (F(2,3),F(8,9)), (8,1,7)),
    (9, (-3,-3,-3,-2,2,2,2,2,3), T,
     (-6,-6,-6,0,6,6,6,6,-6), U, V, (F(56,81),F(74,81)), (8,1,7)),
    (18, (-8,-5,-5,-5,4,4,4,4,7), T,
     (-12,-3,-3,-3,6,6,6,6,-3), U, V, (F(7,9),F(8,9)), (8,3,7)),
    (9, (-6,-1,-1,-1,-1,1,3,3,3), T4,
     (-12,0,0,0,0,-6,6,6,6), (-15,3,3,3,3,-6,3,3,3),
     (-12,-3,-3,-3,-3,6,6,6,6), (F(68,81),F(68,81)), (8,4,4)),
]


def joint(c, d):
    return c, d, plus(c,d)


def sphere(y):
    radius, nearest = lattice_nearest(y)
    return radius, rank([minus(v,nearest[0]) for v in nearest[1:]])


def certificates():
    shallow = vec((-8,)+(1,)*8,9)
    types = shallow_slices()
    assert len(types) == 8
    for den,xx,tt0,yy,uu,vv,rhos,ranks in ROWS:
        x = joint(shallow,vec(xx,den))
        t,y,u,v = [vec(w,18) for w in (tt0,yy,uu,vv)]
        ds,nearest = zip(*(lattice_nearest(z) for z in x))
        assert ds == (F(8,9),)+rhos and normal_rows(nearest)==(ranks,16)
        assert t in nearest[0]
        assert any(canonical(xs)==canonical(x) and rs==ranks and rr==ds
                   for xs,rr,rs in types)
        w = joint(t,y)
        z = joint(u,v)
        ry,rf = sphere(y)
        assert ry in (F(8,9),1) and rf==8
        zb = tuple(sphere(h) for h in z)
        assert zb[0] == zb[1] == (1,8)
        assert zb[2] in ((1,8),(F(1,2),1))
        b1 = (2,ry,ry)
        b2 = [p for p,_ in zb]
        signatures = list(zip(*(tuple(t%1 for t in h) for h in x[:2])))
        blocks = [[i for i,s in enumerate(signatures) if s==k] for k in sorted(set(signatures))]
        errors = []
        for locations,offsets in ((w,b1),(z,b2)):
            e = [minus(a,b) for a,b in zip(locations,x)]
            constants = [(dot(v,v)+r-b)/2 for v,r,b in zip(e,ds,offsets)]
            moments = [sum(e[m][k] for k in block) for m in (0,1) for block in blocks[:-1]]
            errors.append(constants+moments)
        assert all(c+2*e==0 for c,e in zip(*errors))
        print('radii',*(str(t) for t in ds),'ranks',*ranks,'joint 16;',
              'surface radius squared',str(ry),'two-deep third',str(zb[2][0]),
              'constant and block equations',len(errors[0]))
        print('  Level constant errors',*(str(v) for v in errors[0][:3]),
              'and slab constant errors',*(str(v) for v in errors[1][:3]))


def face():
    from shallow_slice_checks_009 import original_normals
    p = vec((-8,)+(1,)*8,9)
    a,b,c = [vec(row[1],row[0]) for row in ROWS[:3]]
    directions = minus(b,a),minus(c,a)
    assert rank(directions)==2
    groups = [tuple(lattice_nearest(z)[1] for z in joint(p,y)) for y in (a,b,c)]
    shared = [sorted(set.intersection(*(set(v[i]) for v in groups))) for i in range(3)]
    assert [len(v) for v in shared]==[9,2,6] and normal_rows(shared)==((8,1,5),14)
    for old,new in zip(groups,groups[1:]):
        pair = [sorted(set(h)&set(k)) for h,k in zip(old,new)]
        assert normal_rows(pair)[1]==15
    cuts=set()
    for i in (1,2):
        for root in original_normals():
            u,v=[dot(root,h) for h in directions]
            bound=1-dot(root,minus(joint(p,a)[i],shared[i][0]))
            if u or v:
                cuts.add((u,v,bound))
            else:
                assert bound>=0
    vertices=set()
    for (u,v,w),(U,V,W) in combinations(cuts,2):
        det=u*V-v*U
        if not det:
            continue
        r,s=(w*V-v*W)/det,(u*W-w*U)/det
        if all(h*r+k*s<=bnd for h,k,bnd in cuts):
            vertices.add((r,s))
    assert vertices=={(0,0),(1,0),(0,1),(-3,2)}
    fourth=tuple(o-3*h+2*k for o,h,k in zip(a,*directions))
    assert fourth==vec((-5,-2,-2,-2,1,1,1,4,4),9)
    assert [sphere(t) for t in joint(p,fourth)]==[(F(8,9),8)]*3
    assert any((h-minus(fourth,p)[0]).denominator!=1 for h in minus(fourth,p))
    print('Rank-14 common face has exactly four vertices A, B, C and (-3,2), an independent shallow triple.')


def central():
    assert len(negative)==18 and len(null)==81 and not (negative & null)
    labels=[(i,t) for i,group in enumerate(tt) for t in group]
    assert len(labels)==27
    for i,t in labels:
        assert sum(s[i]==t for s in negative)==2
        assert sum(s[i]==t for s in null)==6
    for i,curves in ((3,negative),(2,null)):
        assert all(sum(s[m] in a for m,a in enumerate(tt))==i for s in curves)
    assert 27*18-18*9-81*4==0 and 18-2*3-6*2==0
    print('99-point fiber: 18 triples, 81 pairs; every level contains 2 triples and 6 pairs.')
    # Both sides after uniform optimization are polynomials/rational functions
    # of z. Clearing denominators has degree at most six.
    for k in range(8):
        z=F(k,8)
        u=6*z/(6-z)
        lhs=(324-(54+81*u)*z)**2
        rhs=2*(324-81*u*u)*(162-54*z-36*z*z)
        assert lhs==rhs
    low=lambda s:81-162*s+27*s*s+12*s**3
    assert low(F(5671,10000))>0>low(F(5672,10000))
    assert 30**3*low(F(17,30))==1446
    for k in range(4):
        s=F(k,3)
        assert (486-648*s+54*s*s-1944*(15*s-12)**2
                == -54*(8099*s*s-12948*s+5175))
    assert 6474**2-8099*5175==9*39
    upper=lambda s:8099*s*s-12948*s+5175
    assert upper(F(4,5))<0 and upper(F(8016,10000))<0<upper(F(8017,10000))
    assert upper(F(21,26))>0
    print('Global lower cubic root in (0.5671,0.5672); 30P-17F lower leading coefficient 1446.')
    print('Very-general movable upper root in (0.8016,0.8017); 162 curves, 12 points per hyperplane unit.')


if __name__=='__main__':
    certificates()
    face()
    central()

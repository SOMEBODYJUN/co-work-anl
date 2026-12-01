"""Read the frozen toric complexes independently of their construction algorithm."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
import json
from math import gcd, prod
from pathlib import Path

from sympy import Matrix


HERE = Path(__file__).resolve().parent
DATA = HERE.parent/"records"/"anticanonical_pencil_brieskorn_r26_author_replay.json"


def det(a,b,c):
    return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def check_fan(case, poly):
    rays=case["toric_rays_in_index_order"]
    cones=case["unimodular_maximal_cones"]
    assert all(min(v)>=0 and gcd(*v)==1 for v in rays)
    areas, edge_sides = Fraction(0), defaultdict(list)
    minima=[{i for i,p in enumerate(poly) if dot(p,v)==min(dot(m,v) for m in poly)} for v in rays]
    for ids in cones:
        tri=[rays[i] for i in ids]
        assert abs(det(*tri))==1
        assert set.intersection(*(minima[i] for i in ids))
        areas+=Fraction(1,prod(sum(r) for r in tri))
        for i,j in combinations(ids,2):
            k,=set(ids)-{i,j}
            edge_sides[i,j].append(det(rays[i],rays[j],rays[k]))
    assert areas==1
    boundary=0
    for (i,j), sides in edge_sides.items():
        if len(sides)==2:
            assert sum(sides)==0
        else:
            assert len(sides)==1 and any(x==y==0 for x,y in zip(rays[i],rays[j]))
            boundary+=1
    assert boundary==3
    # Entire interior marked fan lies in the closed octant, has no folded
    # common edge and normalized volume exactly one. Its source is a disc.
    assert len(rays)-len(edge_sides)+len(cones)==1
    central=[(tuple(v),min(dot(p,v) for p in poly),sum(v)-1) for v,I in zip(rays,minima) if min(v)>0 and len(I)>=2]
    return len(cones), sorted(central)


def geometry():
    from_data=json.loads(DATA.read_bytes())
    for obj in from_data["toric_models"]:
        a,b,c=obj["powers"]
        poly=[(a,0,0),(0,b,0),(0,0,c)]
        cones,central=check_fan(obj,poly)
        w=tuple(obj["weight"])
        wmin=min(dot(p,w) for p in poly)
        strict=sum(w)-1-wmin
        assert strict==-2
        arms=[]
        for i in range(3):
            j,k=sorted({0,1,2}-{i})
            order=gcd(w[j],w[k])
            if order>1:
                arms.extend([order]*gcd(obj["powers"][j],obj["powers"][k]))
        q=Matrix.diag(-1,*[-r for r in arms])
        for i in range(len(arms)):
            q[0,i+1]=q[i+1,0]=1
        assert list(q*Matrix([-2]+[-1]*len(arms)))==[-1]+[r-2 for r in arms]
        assert q.det()==({7:1,8:3}[c]) and all(n-m==-1 for v,m,n in central if v!=w)
        print(f"(2,3,{c})",cones,"regular charts, central/arms",strict,arms,"det",q.det(),"lct",Fraction(sum(w),wmin))
    poly=[(2,0,0),(0,3,0),(0,0,7),(1,1,1)]
    cones,rows=check_fan(from_data["cusp"],poly)
    arms=sorted([v for v,m,n in rows],reverse=True)
    assert len(arms)==3 and abs(det(*arms))==1 and all(n-m==-1 for v,m,n in rows)
    q=Matrix([[-1,1,1],[1,-2,1],[1,1,-6]])
    assert list(q*Matrix([11,7,3]))==[-1,0,0] and list(q*Matrix([-1,-1,-1]))==[-1,0,4]
    triangle_boundary=Matrix([[-1,1,0],[0,-1,1],[1,0,-1]])
    tree_boundary=Matrix([[-1,1,0,0],[-1,0,1,0],[-1,0,0,1]])
    assert triangle_boundary.rows-triangle_boundary.rank()==1 and tree_boundary.rows-tree_boundary.rank()==0
    print("xyz cusp",cones,"regular charts, determinant",q.det(),"cycle H1 = 1; Brieskorn tree H1 = 0")
    # Optional numerical exclusion outside the source's singular-centre reduction.
    assert ((-2)**2)%2**3==4
    print("smooth plane with normal O(-2): Z^3=4 is not divisible by 8")


if __name__ == "__main__":
    geometry()

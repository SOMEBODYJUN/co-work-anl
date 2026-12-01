"""The two plane conic pencils on R016 and all projectivities of their split values."""
from fractions import Fraction
from itertools import permutations
from math import gcd
from functools import reduce


ROOTS = tuple(map(Fraction, ('-1/4','-2','1/2','-4/3','2','-1/2','3','-4/5','5/4')))


def primitive(row):
    row = tuple(row)
    div = reduce(gcd, row)
    assert div
    if next(t for t in row if t) < 0:
        div = -div
    return tuple(t // div for t in row)


def cross(a,b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def plane_points():
    # [v^2:v:v^3+1] with v=a/b, cleared by b^3.
    return [primitive((t.numerator**2*t.denominator,t.numerator*t.denominator**2,
                       t.numerator**3+t.denominator**3)) for t in ROOTS]


def reduce_pencil(j):
    points=plane_points()
    d=6
    mult=[2]*9
    mult[0]=mult[1]=1
    mult[2]=mult[j]=3
    mult[4]=0
    history=[]
    while d>1:
        i,k,l=sorted(range(9),key=lambda n:(-mult[n],n))[:3]
        rows=[cross(points[k],points[l]),cross(points[l],points[i]),cross(points[i],points[k])]
        assert dot(rows[0],points[i])
        new=[]
        for n,p in enumerate(points):
            if n in (i,k,l):
                new.append(tuple(int(n==h) for h in (i,k,l)))
            else:
                x,y,z=[dot(row,p) for row in rows]
                assert x and y and z
                new.append(primitive((y*z,x*z,x*y)))
        drop=mult[i]+mult[k]+mult[l]-d
        assert drop>0
        d-=drop
        for h in (i,k,l):
            mult[h]-=drop
        points=new
        assert len(set(points))==9 and min(mult)>=0
        history.append(((i,k,l),d))
    assert mult.count(1)==1 and mult.count(0)==8
    center=mult.index(1)
    p=points[center]
    q=next(i for i,b in enumerate(p) if b)
    vals=[primitive(p[q]*a[h]-p[h]*a[q] for h in range(3) if h!=q)
          for i,a in enumerate(points) if i!=center]
    assert len(set(vals))==8
    return history,center,vals


def wedge(a,b):
    return a[0]*b[1]-a[1]*b[0]


def coordinate(a,b,c,x):
    # Frame a,b,c is sent to infinity, zero, one.
    return primitive((wedge(x,b)*wedge(c,a),wedge(x,a)*wedge(c,b)))


def automorphisms(vals):
    fixed=set(coordinate(*vals[:3],x) for x in vals)
    return [frame for frame in permutations(range(8),3)
            if {coordinate(*(vals[i] for i in frame),x) for x in vals}==fixed]


if __name__=='__main__':
    for j in (3,5):
        history,center,vals=reduce_pencil(j)
        proj=automorphisms(vals)
        assert proj==[(0,1,2)]
        print('j',j,'Cremona centers and new degrees',history,'final center',center)
        print('split parameters in the remaining label order',vals)
        print('ordered frames',8*7*6,'admissible frame images',proj)

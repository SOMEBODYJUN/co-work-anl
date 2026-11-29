"""Ordered roots of a plane cubic pencil, evaluated exactly over a prime field."""
from fractions import Fraction
from itertools import combinations_with_replacement
from math import prod
from random import Random
import numpy as np
import sympy as sp

P = 1009
MON = [(i, j, 3-i-j) for i in range(4) for j in range(4-i)]
ROOTS = [Fraction(x) for x in ("-1/4","-2","1/2","-4/3","2","-1/2","3","-4/5","5/4")]

def mod(q):
    q = Fraction(q)
    return q.numerator * pow(q.denominator, -1, P) % P

def pencil():
    t = sp.symbols('t')
    target = sp.Poly(prod(t-sp.Rational(x.numerator, x.denominator) for x in ROOTS), t)
    columns = [sp.Poly(t**(2*i+j)*(1+t**3)**k, t) for i, j, k in MON]
    # The displayed nodal cubic generates the relation. Set its X^3 coefficient to zero.
    ids = [h for h, mon in enumerate(MON) if mon != (3,0,0)]
    M = sp.Matrix([[columns[h].nth(d) for h in ids] for d in range(10)])
    y = sp.Matrix([target.nth(d) for d in range(10)])
    v, params = M.gauss_jordan_solve(y)
    assert not params.rows
    g = [sp.Integer(0)] * len(MON)
    for h, val in zip(ids, v):
        g[h] = val
    assert sp.Poly(sum(c.as_expr()*q for c,q in zip(columns,g)),t) == target
    return g

G = pencil()
GF = list(map(mod, G))
R = list(map(mod, ROOTS))

def binary(u,v,coeff):
    from math import comb
    c = [0]*4
    for (i,j,k), val in zip(MON,coeff):
        for e in range(k+1):
            c[3-i-e] += val*comb(k,e)*(-u)**e*(-v)**(k-e)
    return [x % P for x in c]

def univar(c, s):
    a,b,d,e = c
    return ((a*s+b)*s*s+d*s+e) % P

def rooted_row(u,v,z,c,qr):
    """w=1 dual chart, b=F0+zG, all ordered roots in X/Y coordinates."""
    a,b,d,e = c
    assert a % P and all(univar(c,s)==0 for s in qr)
    poly6 = [pow(u,i,P)*pow(v,j,P)%P for i in range(7) for j in range(7-i)]
    poly4 = [pow(u,i,P)*pow(v,j,P)%P for i in range(5) for j in range(5-i)]
    top4 = [pow(u,i,P)*pow(v,4-i,P)%P for i in range(5)]
    row = poly6 + [z*m%P for m in poly6]
    for s in qr[:2]:
        k,l = (b+3*a*s)%P, (2*d+3*b*s+3*a*s*s)%P
        row.extend(k*m%P for m in poly4)
        row.extend(l*m%P for m in poly4)
        row.extend((k*v-l*u)*m%P for m in top4)
    assert len(row)==126
    return row

def marked_rows(rng):
    rows = []
    for h,r in enumerate(R):
        for _ in range(48):
            u = rng.randrange(P)
            v = (-(r**3+u*r*r+1)*pow(r,-1,P))%P
            old = [1,u,v,1]
            g = binary(u,v,GF)
            s = rng.randrange(P)
            denom = univar(g,s)
            if not denom: continue
            z = -univar(old,s)*pow(denom,-1,P)%P
            c = [(o+z*k)%P for o,k in zip(old,g)]
            if not c[0]: continue
            t = (-c[1]*pow(c[0],-1,P)-r-s)%P
            if len({r,s,t})<3: continue
            roots = [s,t]
            roots.insert(h//3,r)
            rows.append(rooted_row(u,v,z,c,roots))
    return rows

def echelon(A):
    A = np.asarray(A, dtype=np.int64).copy() % P
    row = 0
    piv = []
    for j in range(A.shape[1]):
        nz = np.flatnonzero(A[row:,j])
        if not len(nz): continue
        i = row+int(nz[0])
        A[[i,row]] = A[[row,i]]
        A[row,j:] = A[row,j:]*pow(int(A[row,j]),-1,P)%P
        coeff=A[:,j:j+1].copy()
        coeff[row]=0
        A[:,j:] = (A[:,j:]-coeff*A[row,j:])%P
        piv.append(j)
        row+=1
        if row==A.shape[0]: break
    return A,piv

def kernel(rows):
    M,piv=echelon(rows)
    free=[j for j in range(M.shape[1]) if j not in piv]
    ker=np.zeros((M.shape[1],len(free)),dtype=np.int64)
    ker[free]=np.eye(len(free),dtype=np.int64)
    ker[piv]=-M[:len(piv),free] % P
    return ker,len(piv)

def nodal_rows(rng, count):
    rows=[]
    while len(rows)<count:
        r,s=rng.sample(range(1,P),2)
        t= -pow(r*s%P,-1,P)%P
        if len({r,s,t})<3:continue
        u,v=-(r+s+t)%P,(r*s+r*t+s*t)%P
        rows.append(rooted_row(u,v,0,[1,u,v,1],(r,s,t)))
    return rows

def all_rows(rng,count):
    rows=[]
    square={x*x%P:x for x in range(P)}
    while len(rows)<count:
        u,v,r=(rng.randrange(P) for _ in range(3))
        old=[1,u,v,1]
        g=binary(u,v,GF)
        if not univar(g,r):continue
        z=-univar(old,r)*pow(univar(g,r),-1,P)%P
        a,b,d,e=c=[(o+z*k)%P for o,k in zip(old,g)]
        if not a:continue
        b2=(b+a*r)%P
        c2=(d+b2*r)%P
        discr=(b2*b2-4*a*c2)%P
        if not discr or discr not in square:continue
        den=pow(2*a,-1,P)
        rs=((-b2+square[discr])*den%P,(-b2-square[discr])*den%P)
        if r in rs:continue
        rows.append(rooted_row(u,v,z,c,(r,*rs)))
    return rows

def powers(samples, degree):
    cols=[]
    for inds in combinations_with_replacement(range(samples.shape[1]),degree):
        col=np.ones(samples.shape[0],dtype=np.int64)
        for i in inds: col=col*samples[:,i]%P
        cols.append(col)
    return np.column_stack(cols)

def check_member():
    from itertools import combinations
    assert len(set(ROOTS))==9 and prod(ROOTS)==-1
    assert all(prod(triple)!=-1 for triple in combinations(ROOTS,3))
    X,Y,Z,t=sp.symbols("X Y Z t")
    # Origin [4:2:9] is the r=2 basepoint. New Z is its projection coordinate.
    x,y,z=X+4*Z,Y+2*Z,9*Z
    f=x**3+y**3-x*y*z+t*sum(c*x**i*y**j*z**k for (i,j,k),c in zip(MON,GF))
    F=sp.Poly(f,X,Y,Z,t,modulus=P)
    zco=[0]*4
    for (i,j,k,n),q in F.terms():zco[k]+=int(q)*X**i*Y**j*t**n
    assert not zco[3]
    residual=sp.Poly(zco[1]**2-4*zco[0]*zco[2],X,Y)
    a,b,c,d,e=[residual.coeff_monomial(X**i*Y**(4-i)) for i in (4,3,2,1,0)]
    poly=lambda z:sp.Poly(z,t,modulus=P)
    a,b,c,d,e=map(poly,(a,b,c,d,e))
    I=12*a*e-3*b*d+c*c
    J=72*a*c*e+9*b*c*d-27*a*d*d-27*b*b*e-2*c**3
    disc=4*I**3-J**2
    assert disc.degree()==12 and disc.gcd(disc.diff()).degree()==0 and disc.eval(1)!=0
    print("Twelve nodal parameters; normalized discriminant coefficients modulo",P,
          [int(q)%P for q in disc.monic().all_coeffs()],flush=True)
    assert I.degree()==4 and J.degree()==6
    critical=2*I*J.diff()-3*I.diff()*J
    assert critical.degree()==8 and critical.gcd(critical.diff()).degree()==0
    assert critical.gcd(I*J*disc).degree()==0
    critical=critical.monic()
    # Interpolate the degree-eight resultant in the target coordinate.
    values=[int(critical.resultant(i*disc-4*I**3))%P for i in range(9)]
    matrix=[[pow(i,j,P) for j in range(9)]+[values[i]] for i in range(9)]
    red,idx=echelon(matrix)
    assert idx==list(range(9))
    image=sp.Poly.from_list(list(map(int,red[:,9][::-1])),t,modulus=P)
    assert image.degree()==8 and image.gcd(image.diff()).degree()==0
    print("Eight individually distinguished simple critical points of the j-map; target resultant coefficients",
          [int(q)%P for q in image.monic().all_coeffs()],flush=True)


def test():
    check_member()
    rng=Random(161611)
    K,rank=kernel(marked_rows(rng))
    print("Marked restrictions:",rank,"kernel", K.shape[1],flush=True)
    assert rank==117
    samples=np.asarray(nodal_rows(rng,460),dtype=np.int64)@K%P
    for i in (1,2,3,4):
        _,piv=echelon(powers(samples,i))
        assert len(piv)==(9,36,99,214)[i-1]
        print("Nodal fiber degree",i,"rank",len(piv),flush=True)
    general=np.asarray(all_rows(rng,300),dtype=np.int64)@K%P
    for i in (1,2,3,4):
        _,piv=echelon(powers(general,i))
        assert len(piv)==(9,36,99,216)[i-1]
        print("Threefold degree",i,"rank",len(piv),flush=True)

if __name__=='__main__':test()

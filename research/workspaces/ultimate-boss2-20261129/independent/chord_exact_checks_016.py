"""Characteristic-zero polynomial identities for the plane chord calculation."""
from fractions import Fraction as Q
from functools import reduce
from itertools import combinations_with_replacement
from math import comb, gcd, lcm, prod
from pathlib import Path
import json
import sys

import numpy as np
import sympy as sp
from sympy.polys.matrices import DomainMatrix
import chord_quartic_checks_016 as old

P=old.P

def primitive(row):
    l=reduce(lcm,(int(z.denominator) for z in row),1)
    v=[int(z*l) for z in row]
    g=reduce(gcd,v,0)
    return [z//(g or 1) for z in v]

def binary(u,v,g):
    c=[0]*4
    for (i,j,k),val in zip(old.MON,g):
        for e in range(k+1):
            c[3-i-e]+=val*comb(k,e)*(-u)**e*(-v)**(k-e)
    return c

def vector_eval(u,v,k,l):
    short=[u**i*v**j for i in range(5) for j in range(5-i)]
    return [k*m for m in short]+[l*m for m in short]+[(k*v-l*u)*u**i*v**(4-i) for i in range(5)]

def exact_rows():
    g=[Q(int(q.p),int(q.q)) for q in old.G]
    rows=[]
    for h,r in enumerate(old.ROOTS):
        i=h//3
        for u in map(Q,range(-4,5)):
            v=-(r**3+u*r*r+1)/r
            zero=[0]*28
            root=vector_eval(u,v,1,-r)
            signs=[(0,1),(1,0),(1,-1)][i]
            rows.append(primitive(zero*2+[signs[0]*a for a in root]+[signs[1]*a for a in root]))
            for z,c in enumerate(([1,u,v,1],binary(u,v,g))):
                a,b,d,_=c
                k,l=b+3*a*r,2*d+3*b*r+3*a*r*r
                root=vector_eval(u,v,k,l)
                polys=[2*u**n*v**j for n in range(7) for j in range(7-n)]
                row=list((polys+zero) if z==0 else (zero+polys))
                for h2 in range(2):
                    row+=[(2 if i==h2 else -1)*m for m in root]
                rows.append(primitive(row))
    return rows

def line_basis():
    rows=exact_rows()
    fmt=np.array([[x%P for x in row] for row in rows],dtype=np.int64)
    _,idx=old.echelon(fmt.T)
    assert len(idx)==117
    print("117 independent rational gluing equations",flush=True)
    D=DomainMatrix.from_list([rows[i] for i in idx],sp.ZZ).to_sparse()
    null=D.nullspace().to_Matrix().tolist()
    K=[primitive(row) for row in null]
    # Normalize each vector to primitive integral coefficients.
    print("Primitive basis, maximum coefficient bits:",max(abs(z).bit_length() for v in K for z in v),flush=True)
    for row in K:
        assert not any(sum(x*y for x,y in zip(e,row)) for e in rows)
    return K


def Laurent_basis(K):
    from sympy.polys.rings import ring
    # Clear a common monomial in the nine sections, then cancel their common divisor.
    T,r,s=ring("r,s",sp.ZZ)
    den=r*s
    u=1-r*r*s-r*s*s
    v=r*r*s*s-r-s
    entries=[u**i*v**j*den**(6-i-j) for i in range(7) for j in range(7-i)]+[T.zero]*28
    for x in (r,s):
        k=u+3*x*den
        l=2*v+3*u*x+3*x*x*den
        short=[u**i*v**j*den**(5-i-j) for i in range(5) for j in range(5-i)]
        entries.extend(k*m for m in short)
        entries.extend(l*m for m in short)
        entries.extend((k*v-l*u)*u**i*v**(4-i) for i in range(5))
    pols=[sum((z*e for e,z in zip(entries,row)),T.zero) for row in K]
    div=reduce(lambda a,b:a.gcd(b),pols)
    pols=[v.exquo(div) for v in pols]
    print("Nine restricted functions, support sizes:",list(map(len,pols)),flush=True)
    return pols

def coeff_matrix(K):
    from random import Random
    rng=Random(11619)
    samples=(np.array(old.all_rows(rng,300),dtype=np.int64) @ np.array([[z%P for z in row] for row in K],dtype=np.int64).T)%P
    _,cols=old.echelon(old.powers(samples,4))
    assert len(cols)==216
    mon=list(combinations_with_replacement(range(9),4))
    pols=Laurent_basis(K)
    quads={(a,b):pols[a]*pols[b] for a,b in combinations_with_replacement(range(9),2)}
    full=[]
    for j in cols:
        a,b,c,d=mon[j]
        full.append(quads[a,b]*quads[c,d])
    supp=sorted(set().union(*(set(v) for v in full)))
    M=[[int(col.get(m,0)) for col in full] for m in supp]
    print("Restricted coefficient matrix:",len(M),"x",len(M[0]),"max entry bits",max(abs(v).bit_length() for row in M for v in row),flush=True)
    return M,cols

def ratrec(z,m):
    # Symmetric Euclidean rational reconstruction (zero is represented by 0/1).
    from math import isqrt
    bound=isqrt(m//2)
    a,b=m,z%m
    x,y=0,1
    while b>bound:
        q=a//b
        a,b=b,a-q*b
        x,y=y,x-q*y
    if y==0 or abs(y)>bound or gcd(b,y)!=1:return None
    if y<0:b,y=-b,-y
    return (b,y)

def certify_rank(M):
    prime=1000003
    arr=np.array([[v%prime for v in row] for row in M],dtype=np.int64)
    # Old echelon uses a tiny independent prime, only to pick the row/column minor.
    oldarr=np.array([[v%P for v in row] for row in M],dtype=np.int64)
    _,cols=old.echelon(oldarr)
    _,rows=old.echelon(oldarr[:,cols].T)
    assert len(rows)==len(cols)==214
    free=[j for j in range(216) if j not in cols]
    base=[[M[i][j] for j in cols] for i in rows]
    rhs=[[M[i][j] for j in free] for i in rows]
    inv=np.concatenate((arr[rows][:,cols],np.eye(len(cols),dtype=np.int64)),axis=1)%prime
    for j in range(len(cols)):
        n=j+int(np.flatnonzero(inv[j:,j])[0])
        inv[[j,n]]=inv[[n,j]]
        inv[j]=inv[j]*pow(int(inv[j,j]),-1,prime)%prime
        coeff=inv[:,j:j+1].copy()
        coeff[j]=0
        inv=(inv-coeff*inv[j])%prime
    assert np.array_equal(inv[:,:214],np.eye(214,dtype=np.int64))
    inv=inv[:,214:]
    B=np.array(base,dtype=object); residual=np.array(rhs,dtype=object)
    sol=np.zeros((214,2),dtype=object)
    mod=1
    for it in range(1,1201):
        digit=inv@np.asarray(residual%prime,dtype=np.int64)%prime
        sol+=mod*digit.astype(object)
        rem=residual-B@digit.astype(object)
        assert not np.any(rem%prime)
        residual=rem//prime
        mod*=prime
        if it%10:continue
        relations=[]
        for h in range(2):
            rec=[ratrec(z,mod) for z in sol[:,h]]
            if any(v is None for v in rec):break
            d=reduce(lcm,(q for _,q in rec),1)
            v=[0]*216
            for j,(num,den) in zip(cols,rec):
                v[j]=num*(d//den)
            v[free[h]]=-d
            v=primitive(v)
            if any(sum(a*b for a,b in zip(row,v)) for row in M):break
            relations.append(v)
        if len(relations)==2:
            print("Two independent rational quartic relations verified on every coefficient at lift",it,"; bits", [max(abs(z).bit_length() for z in v) for v in relations],flush=True)
            return relations
        if it%100==0:print("Lifting precision",it,flush=True)
    raise AssertionError("insufficient reconstruction precision")


def smooth_fiber_norm_test(K):
    from itertools import permutations
    from random import Random
    mat=np.array([[z%P for z in row] for row in K],dtype=np.int64).T
    rng=Random(11619)
    samples=np.asarray(old.all_rows(rng,300),dtype=np.int64) @ mat % P
    _,cols=old.echelon(old.powers(samples,4))
    assert len(cols)==216
    sample0=np.asarray(old.nodal_rows(rng,440),dtype=np.int64) @mat % P
    rel,rk=old.kernel(old.powers(sample0,4)[:,cols])
    assert (rk,rel.shape)==(214,(216,2))
    # The two reductions lift as a basis by the proved exact rank and unit pivot minor.
    points=[]
    allX=np.arange(P,dtype=np.int64)
    for u in range(P):
        v=(2*u+7)%P
        f=[(a+b)%P for a,b in zip([1,u,v,1],old.binary(u,v,old.GF))]
        a,b,c,d=f
        if not a:continue
        den=prod((u*r*r+v*r+r**3+1)%P for r in old.R)%P
        if not den:continue
        roots=np.flatnonzero((((a*allX+b)*allX+c)*allX+d)%P==0)
        if len(roots)!=3:continue
        vals=np.array([old.rooted_row(u,v,1,f,qr) for qr in permutations(map(int,roots))],dtype=np.int64) @mat%P
        vals=old.powers(vals,4)[:,cols]@rel%P
        norms=[prod(int(x) for x in vals[:,h])*pow(den,-8,P)%P for h in range(2)]
        points.append((u,*norms))
        if len(points)==78:break
    assert len(points)==78
    vand=np.array([[pow(u,i,P) for i in range(73)]+[v,w] for u,v,w in points],dtype=np.int64)
    red,idx=old.echelon(vand)
    assert idx==list(range(73))
    T=sp.symbols('T')
    pair=[sp.Poly.from_list([int(a) for a in red[:73,i][::-1]],T,modulus=P) for i in (73,74)]
    print("Smooth-fiber residual norms on v=2u+7; degrees",[v.degree() for v in pair],"gcd",pair[0].gcd(pair[1]).degree(),flush=True)
    assert max(v.degree() for v in pair)==72 and pair[0].gcd(pair[1]).degree()==0

def main():
    K=line_basis()
    assert len(K)==9
    M,cols=coeff_matrix(K)
    rel=certify_rank(M)
    monomials=list(combinations_with_replacement(range(9),4))
    certificate={
        "coefficient_order":"A0(28), A1(28), V1(35), V2(35) as in rooted_row",
        "sections":K,
        "quartic_monomials":[list(monomials[i]) for i in cols],
        "relations":rel,
    }
    path=Path(__file__).with_name("chord_pencil_certificate_016.json")
    if sys.argv[1:]==["--write-certificate"]:
        assert not path.exists()
        path.write_text(json.dumps(certificate,indent=None,separators=(",",":"))+"\n")
    else:
        assert not sys.argv[1:]
        assert json.loads(path.read_text())==certificate
    smooth_fiber_norm_test(K)

if __name__=='__main__':
    main()

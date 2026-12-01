"""Exact, row-by-row certificate search for the peak height inequalities on the two old stars."""
from collections import Counter
from fractions import Fraction
from math import lcm
from pathlib import Path
import hashlib
import json
import sys
import numpy as np
from descent_neighbors_027 import CENTERS, ORTHO, candidates, nearby
from transverse_group_024 import height

HERE=Path(__file__).resolve().parent
OUT=HERE/'peak_certificates_027.json'
G=np.array(height,dtype=np.int64)
F=np.eye(20,dtype=np.int64)[:,-1]


def marks(z3):
    out=[]
    z=np.array(z3,dtype=np.int64)
    for a,b in ((1,0),(0,1),(1,1)):
        center=a*z[:,0]+b*z[:,1]
        for raw in nearby(tuple(map(int,-center%3))):
            diff=np.array(raw,dtype=np.int64)
            if diff@G@diff!=8: continue
            t=(center+diff)//3
            assert np.array_equal(3*t,center+diff)
            out.append((a*a,a*b,b*b,*map(int,a*t),*map(int,b*t),int(t@G@t)//2-1))
    assert len(out)==27
    return out


def columns(a,b):
    hs=[]
    for star in (a,b):
        p=np.sum(star,axis=0)
        assert np.all(p%3==0)
        hs.append(4*(p//3)-F)
    cols=np.array(sorted(set(a+b)),dtype=np.int64).T
    return hs[0],hs[1],np.column_stack((cols,F))


def solve(ha,hb,cols):
    from scipy.optimize import linprog
    rhs=ha+hb-2*F
    sol=linprog(np.zeros(cols.shape[1]),A_eq=cols,b_eq=rhs,bounds=(0,None),method='highs')
    if not sol.success: return None
    coeff=[Fraction(float(x)).limit_denominator(100000) for x in sol.x]
    den=lcm(*(k.denominator for k in coeff))
    cert=[den,den,[[j,int(den*x)] for j,x in enumerate(coeff) if x]]
    check(cert,ha,hb,cols)
    return cert


def check(cert,ha,hb,cols):
    a,b,co=cert
    assert int(a)==a==b>0 and all(int(n)==n>0 for _,n in co)
    assert all(0<=j<cols.shape[1] for j,_ in co) and len(set(j for j,_ in co))==len(co)
    # Arbitrary precision integer arithmetic even though the matrices here are small.
    lhs=a*ha.astype(object)+b*hb.astype(object)-(a+b)*F.astype(object)
    rhs=sum((n*cols[:,j].astype(object) for j,n in co),np.zeros(20,dtype=object))
    assert np.array_equal(lhs,rhs)


def run(build):
    found=[] if build else json.loads(OUT.read_bytes())
    counts=Counter();fail=Counter();size=0;maxcoef=0
    for i,base in enumerate(CENTERS):
        first=marks(base)
        for t,ix,w,ds in candidates(i):
            if ds==0:
                assert t==i and tuple(ORTHO[ix])==(1,0,0,1)
                continue
            second=marks(base+w)
            ha,hb,cols=columns(first,second)
            key=[i,t,ix,list(map(int,w))]
            if build:
                cert=solve(ha,hb,cols)
                found.append([key,cert]);
            else:
                saved,cert=found[size];assert key==saved
            if cert is None:
                fail[(i,t,ds)]+=1
            else:
                check(cert,ha,hb,cols)
                counts[(i,t,ds)]+=1
                maxcoef=max(maxcoef,max((n for _,n in cert[2]),default=0))
            size+=1
    assert size==len(found)==576
    if build: OUT.write_text(json.dumps(found,separators=(',',':'))+'\n')
    print('Exact nonnegative effective-class certificates',sum(counts.values()),'of',size,'maximum coefficient',maxcoef)
    print('Validated counts by (base,other,nine times squared separation)',sorted(counts.items()))
    print('Unresolved by the tested support',sorted(fail.items()))
    print('Certificate bytes and SHA256',len(OUT.read_bytes()),hashlib.sha256(OUT.read_bytes()).hexdigest())


if __name__=='__main__':
    run(sys.argv[1:]==['--build'])

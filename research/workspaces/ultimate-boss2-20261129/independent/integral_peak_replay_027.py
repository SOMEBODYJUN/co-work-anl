"""Second, independent exhaustive integer verifier of the 576 peak relations (no LP or LDL)."""
from collections import Counter
from functools import cache
from itertools import product
import json
from pathlib import Path
import numpy as np
import sympy as sp
from transverse_group_024 import F,I,Z,changed_matrices,height,mixed,unpack

HERE=Path(__file__).resolve().parent
TARGET=HERE/'peak_certificates_027.json'
CENTERS=(np.array([[2,2],[-1,0],[-1,0],[-1,0],[0,-1],[0,-1],[0,0],[0,0]],dtype=np.int64),
         np.array([[1,-2],[-1,1],[-1,1],[-1,1],[-2,-1],[1,2],[0,0],[0,0]],dtype=np.int64))
C=np.array([[2,1],[1,2]],dtype=np.int64)
GR=np.array(height,dtype=np.int64)
FIB=(0,)*19+(1,)


def norm(x):
    return int((3*x[0]+sum(x[1:]))**2-x[0]**2+sum(y*y for y in x[1:]))


@cache
def representatives(r):
    # The coordinate-wise Cauchy bounds follow from diagonal (8,2,...,2) of G^-1.
    tails=np.array(list(product(*(range(-5+(5+a)%3,6,3) for a in r[1:]))),dtype=np.int64)
    tail_sum=tails.sum(axis=1);tail_square=(tails*tails).sum(axis=1)
    out=[]
    for a in range(-11+(11+r[0])%3,12,3):
        sq=(3*a+tail_sum)**2-a*a+tail_square
        out.extend((a,*map(int,b)) for b in tails[sq<=16])
    return out


def rotations():
    mat=[(a,b) for a,b in product((-1,0,1),repeat=2) if a*a+a*b+b*b==1]
    return [np.array(z,dtype=np.int64).reshape(2,2) for z in sorted((a,c,b,d)
            for a,b in mat for c,d in mat if 2*a*c+a*d+b*c+2*b*d==1)]


@cache
def pencils(flat):
    z=np.array(flat,dtype=np.int64).reshape(8,2)
    out=[]
    for v in ((1,0),(0,1),(1,1)):
        w0=z@v
        for raw in representatives(tuple(map(int,-w0%3))):
            if norm(raw)!=8:continue
            t=(w0+raw)//3
            out.append((v[0]**2,v[0]*v[1],v[1]**2,*map(int,v[0]*t),*map(int,v[1]*t),norm(t)//2-1))
    assert len(out)==len(set(out))==27
    # Calculate H from the centered section polynomial (independent of how the stars were summed).
    q=12*C; lam=z@q//3
    top=(int(q[0,0]),int(q[0,1]),int(q[1,1]))
    numerator=int(np.trace(z.T@GR@z@q))
    assert numerator%18==0 and np.array_equal(3*lam,z@q)
    h=(*top,*map(int,lam[:,0]),*map(int,lam[:,1]),numerator//18-21)
    assert all(3*(x+f)==4*sum(g[i] for g in out) for i,(x,f) in enumerate(zip(h,FIB)))
    return h,out


def run():
    u,v=changed_matrices()
    for i,g in enumerate((u,v)):
        f=g*F;q,lam,d=unpack(f)
        assert np.array_equal(CENTERS[i],np.array(3*lam*q.inv(),dtype=np.int64))
        assert tuple(map(int,f))==pencils(tuple(map(int,CENTERS[i].ravel())))[0]
    m=sp.Matrix([4*(d-mixed(l,Z)+mixed(Z,Z*q)/2+q.trace()/2) for q,l,d in
                 (unpack(I[:,j]) for j in range(20))]).T
    assert [int((m*k*F)[0]) for k in (I,u,v)]==[4,304,256]
    records=json.loads(TARGET.read_bytes());lookup={(i,t,k,tuple(w)):rel for (i,t,k,w),rel in records}
    assert len(lookup)==len(records)==576 and len(rotations())==12
    count=Counter();scales=[];supports=[]
    for i,z in enumerate(CENTERS):
        ha,marks=pencils(tuple(map(int,z.ravel())))
        for t,q in enumerate(CENTERS):
            for ix,M in enumerate(rotations()):
                a,b,c,d=map(int,M.ravel());det=a*d-b*c
                inverse_t=det*np.array([[d,-c],[-b,a]],dtype=np.int64)
                assert np.array_equal(M.T@inverse_t,np.eye(2,dtype=np.int64))
                raw=q@inverse_t-z
                for one,two in product(*(representatives(tuple(map(int,col%3))) for col in raw.T)):
                    n=norm(one)+norm(two)+norm(tuple(x+y for x,y in zip(one,two)))
                    if n>24:continue
                    dw=np.column_stack((one,two));key=(i,t,ix,tuple(map(int,dw.ravel())))
                    count[i,n]+=1
                    if n==0:
                        assert i==t and tuple(M.ravel())==(1,0,0,1)
                        continue
                    a,b,coeff=lookup.pop(key)
                    assert isinstance(a,int) and a==b and a>0
                    hb,other=pencils(tuple(map(int,(z+dw).ravel())))
                    cols=sorted(set(marks+other))+[FIB]
                    assert len(set(j for j,_ in coeff))==len(coeff) and all(0<=j<len(cols) and isinstance(num,int) and num>0 for j,num in coeff)
                    for row in range(20):
                        assert a*(ha[row]+hb[row]-2*FIB[row])==sum(num*cols[j][row] for j,num in coeff)
                    scales.append(a);supports.append(len(coeff))
    assert not lookup and len(scales)==576
    print('Independent E8 coordinate-box replay; squared center counts for each end',sorted(count.items()))
    print('All 576 symmetric exact 20-coordinate identities, scales',min(scales),max(scales),'support counts',min(supports),max(supports))
    print('Centered H(z) equals the independent 27-prime sum on every encountered star; root and the two unshifted neighbors have degrees 4, 304, 256.')


if __name__=='__main__':run()

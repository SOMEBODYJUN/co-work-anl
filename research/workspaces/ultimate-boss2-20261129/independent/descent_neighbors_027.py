"""Enumerate neighboring changed-pencil centers that could both fail to raise transverse degree."""
from functools import cache
from itertools import product
from collections import Counter
import sympy as sp
from transverse_group_024 import F, changed_matrices, height, mixed, unpack

C=sp.Matrix([[2,1],[1,2]])
LD,DD=height.LDLdecomposition(hermitian=False)
LDI=height.inv()
U,V=changed_matrices()
CENTERS=[]
for g in (U,V):
    q,l,d=unpack(g*F)
    center=l*q.inv()
    assert q==12*C and d-mixed(l,center)/2==-21 and all(v.is_Integer for v in 3*center)
    CENTERS.append(3*center)
ORTHO=[]
for a in product(range(-1,2),repeat=4):
    M=sp.Matrix(2,2,a)
    if M.T*C*M==C: ORTHO.append(M)
assert len(ORTHO)==12


@cache
def nearby(residue):
    # Complete integral vectors x congruent to residue mod 3 with height <=16.
    out=[]
    limits=[int(sp.integer_nthroot(16*v,2)[0]) for v in LDI.diagonal()]
    vals=[0]*8
    def visit(i,energy):
        if i<0:
            out.append(tuple(vals));return
        shift=sum(LD[j,i]*vals[j] for j in range(i+1,8))
        for x in range(-limits[i]+(residue[i]+limits[i])%3,limits[i]+1,3):
            val=energy+DD[i,i]*(x+shift)**2
            if val<=16:
                vals[i]=x;visit(i-1,val)
    visit(7,0)
    return out


def candidates(which):
    base=CENTERS[which]
    for t,other in enumerate(CENTERS):
        for ix,M in enumerate(ORTHO):
            raw=other*M.inv().T-base
            cols=[nearby(tuple(int(v%3) for v in raw[:,s])) for s in (0,1)]
            for a,b in product(*cols):
                w=sp.Matrix.hstack(sp.Matrix(a),sp.Matrix(b))
                dist=mixed(w,w*C)
                if dist<=24:
                    yield t,ix,w,int(dist)


if __name__=='__main__':
    for t in range(2):
        ab=list(candidates(t))
        print(t,len(ab),sorted(Counter((a,d) for a,_,_,d in ab).items()))

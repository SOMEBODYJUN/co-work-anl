"""Verify the nonstationary certificate using outward-rounded intervals.
The JSON model interprets stored quaternions as exact binary floats, normalized
mathematically to unit quaternions. No calibration or scene images are read.
"""
import hashlib
import math
import json
import sys
from pathlib import Path
from time import perf_counter
from fractions import Fraction
from mpmath import iv
iv.dps=40

def as_iv(x):
    f=Fraction(x)
    return iv.mpf(f.numerator)/iv.mpf(f.denominator)

def rot(q):
    x,y,z,w=[as_iv(a) for a in q]
    d=x*x+y*y+z*z+w*w
    return iv.matrix([[1-2*(y*y+z*z)/d,2*(x*y-z*w)/d,2*(x*z+y*w)/d],
                      [2*(x*y+z*w)/d,1-2*(x*x+z*z)/d,2*(y*z-x*w)/d],
                      [2*(x*z-y*w)/d,2*(y*z+x*w)/d,1-2*(x*x+y*y)/d]])

def inv(A):
    n=len(A)
    work=[[Fraction(a) for a in row]+[Fraction(i==j) for j in range(n)] for i,row in enumerate(A)]
    for i in range(n):
        d=work[i][i]
        if not d:raise ValueError('expected connected retained graph')
        work[i]=[a/d for a in work[i]]
        for j in range(n):
            if i!=j:
                c=work[j][i]
                if c:work[j]=[a-c*b for a,b in zip(work[j],work[i])]
    return [row[n:] for row in work]

def verify(payload):
    t0=perf_counter()
    E=payload['edges']
    R=[rot(q) for q in payload['R_xyzw']]
    Z=[rot(q) for q in payload['Z_xyzw']]
    n=len(R)
    if n<2 or len(E)!=len(Z) or any(not (0<=i<j<n) for i,j in E):
        raise ValueError('expected ordered nonself edges')
    L=[[0 for _ in range(n)] for _ in range(n)]
    D=iv.matrix(n,3)
    Q=[];Hs=[]
    for (i,j),z in zip(E,Z):
        L[i][i]+=1;L[j][j]+=1;L[i][j]-=1;L[j][i]-=1
        q=R[i]*z*R[j].T
        h=(q-q.T)/2
        Q.append(q);Hs.append(h)
        for k,(a,b) in enumerate([(2,1),(0,2),(1,0)]):
            D[i,k]+=h[a,b]
            D[j,k]-=h[a,b]
    M=iv.matrix([[as_iv(x) for x in row] for row in inv([r[1:] for r in L[1:]])])
    U=M*D[1:,:]
    U=iv.matrix([[0,0,0]]+[list(U[i,:]) for i in range(n-1)])
    S=iv.matrix(3*n)
    c2=iv.mpf(0);delta=as_iv(payload['delta'])
    if not delta.a>0:raise ValueError('positive delta required')
    for (i,j),q,h in zip(E,Q,Hs):
        x,y,z=[U[i,k]-U[j,k] for k in range(3)]
        C=iv.matrix([[0,-z,y],[z,0,-x],[-y,x,0]])
        c2+=2*(x*x+y*y+z*z)
        support=q-h
        bij=q-C-delta*iv.eye(3)
        for a in range(3):
            for b in range(3):
                diag=support[a,b]-(delta if a==b else 0)
                S[3*i+a,3*i+b]+=diag
                S[3*j+a,3*j+b]+=diag
                S[3*i+a,3*j+b]-=bij[a,b]
                S[3*j+b,3*i+a]-=bij[a,b]
    S=S[3:,3:]
    k=S.rows
    T=iv.matrix(k)
    minlo=1e300
    for i in range(k):
        for j in range(i):
            r=S[i,j]-sum(T[i,l]*T[j,l] for l in range(j))
            T[i,j]=r/T[j,j]
        d=S[i,i]-sum(T[i,l]*T[i,l] for l in range(i))
        if not d.a>0:
            return dict(proved=False,ms=1000*(perf_counter()-t0),failed_pivot=i)
        minlo=min(minlo,math.nextafter(float(d.a),-math.inf))
        T[i,i]=iv.sqrt(d)
    U=c2/(2*delta)
    # Use repr interval for a reproducible rounded-up endpoint.
    endpoint=U.b
    g=math.nextafter(float(endpoint),math.inf)
    radius=math.nextafter(float(iv.sqrt(8*U/delta).b),math.inf)
    return dict(proved=True,upper_gap=g,edge_radius_upper=radius,min_cholesky_pivot_lower=minlo,
                ms=1000*(perf_counter()-t0),gap_interval=str(U))

if __name__=='__main__':
    for f in sys.argv[1:]:
        b=Path(f).read_bytes()
        print(json.dumps(dict(payload=Path(f).name,sha256=hashlib.sha256(b).hexdigest(),**verify(json.loads(b)))))

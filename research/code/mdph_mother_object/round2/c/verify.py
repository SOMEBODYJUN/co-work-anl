"""Reproduce C1--C3. Analytic proofs are in the adjacent round2 report.
Run with Python 3.12 and mpmath 1.3.0. No random numbers, no external data.
"""
from itertools import combinations
from fractions import Fraction
from mpmath import mp

mp.dps = 100
TOL = mp.mpf("1e-68")
I, J, L, Z = mp.eye(2), mp.matrix([[0,-1],[1,0]]), mp.matrix([[0,1],[1,0]]), mp.diag([1,-1])
def kron(A,B):
    M=mp.matrix(A.rows*B.rows,A.cols*B.cols)
    for i in range(M.rows):
        for j in range(M.cols):
            M[i,j]=A[i//B.rows,j//B.cols]*B[i%B.rows,j%B.cols]
    return M
words=[(J,I,I),(L,J,I),(L,L,J),(L,Z,J),(Z,I,J),(Z,J,L),(Z,J,Z)]
K=[kron(a,kron(b,c)) for a,b,c in words]
for d in (8,16):
    K=[kron(Z,M) for M in K]+[kron(J,mp.eye(d))]
# Use signed permutations to check the Clifford identities exactly.
def perm(M):
    P=[]
    for i in range(32):
        nonzero=[(j,int(M[i,j])) for j in range(32) if M[i,j]]
        assert len(nonzero)==1 and abs(nonzero[0][1])==1
        P.append(nonzero[0])
    return P
P=[perm(M) for M in K]
def mul(A,B):
    return [(B[j][0],s*B[j][1]) for j,s in A]
def neg(A):
    return [(i,-s) for i,s in A]
for i in range(9):
    assert mul(P[i],P[i])==[(j,-1) for j in range(32)]
    for j in range(i):
        assert mul(P[i],P[j])==neg(mul(P[j],P[i]))
def right(z,i):
    out=mp.zeros(2,32)
    for j,(k,s) in enumerate(P[i]):
        out[0,k]=s*z[0,j]
        out[1,k]=s*z[1,j]
    return out
p=mp.zeros(2,32)
p[0,0]=p[1,1]=1
U=mp.zeros(2,32)
U[0,4]=1
V0=right(right(U,0),1)
assert abs(V0[0,6])==1
cdir=[(1,0),(-mp.mpf(1)/2,mp.sqrt(3)/2),(-mp.mpf(1)/2,-mp.sqrt(3)/2)]
short=[u*U+v*V0 for u,v in cdir]
E=[mp.diag([1,0]),mp.diag([0,1]),L/mp.sqrt(2)]
long=[sign*2*e*p for e in E for sign in (1,-1)]
D=short+long
# Nonzero shift known only to the oracle and to the evaluation, not to the algorithms.
shift=mp.matrix([[mp.mpf((5*j+2*i)%11-5)/19 for j in range(32)] for i in range(2)])
def dot(x,y):
    return mp.fdot(x,y)
def mark(q):
    return q*q.T-I
def residual(x,bad=False,translated=True):
    q=x-shift if translated else x
    G=mark(q)
    r=mp.norm(G)
    assert r<=mp.mpf("0.5")
    g=[G[0,0],G[1,1],mp.sqrt(2)*G[0,1]]
    if not r:
        return mp.zeros(2,32)
    if bad:
        scale=mp.sqrt(2)*r if translated else r
        u,v=q[0,4]/scale,q[0,6]*V0[0,6]/scale
        a=[0,0,1]
        for a0,a1 in cdir:
            distance=mp.hypot(u-a0,v-a1)
            if distance<=mp.mpf(1)/8:
                a=[a0,a1,0]
            elif distance<mp.mpf(1)/4:
                theta=4*mp.pi*(mp.mpf(1)/4-distance)
                a=[a0*mp.sin(theta),a1*mp.sin(theta),mp.cos(theta)]
    else:
        a=[mp.sin(abs(q[0,4])),0,mp.cos(abs(q[0,4]))]
    h=mp.zeros(2,32)
    for i in range(3):
        for j in range(3):
            if a[i]*g[j]:
                h+=a[i]*g[j]*right(q,i+3*j)
    assert abs(mp.norm(h)-r*mp.norm(q))<TOL
    for t in (-4,1,mp.mpf(7)/11):
        assert mp.norm((q+t*h)*(q+t*h).T-(1+(r*t)**2)*(q*q.T))<TOL
    return h
def blend(vals,weights):
    return sum((v*w for v,w in zip(vals,weights)),mp.zeros(2,32))
def gram(vals):
    return mp.matrix([[dot(v,w) for w in vals] for v in vals])
def minimize(H,cost):
    # For a proposed support I, Q=H_I^T H_I. Stationarity gives
    # a proportional to Q^(-1)(lambda*1-c), with squared dual norm 1/16.
    # Verify all inactive inequalities and the original objective independently.
    n=len(H)
    Q=gram(H)
    for m in range(1,n+1):
        for sub in combinations(range(n),m):
            G=mp.matrix([[Q[i,j] for j in sub] for i in sub])
            try:
                M=G**-1
            except ZeroDivisionError:
                continue
            o=mp.ones(m,1)
            c=mp.matrix([cost[i] for i in sub])
            A=dot(o,M*o)
            B=dot(o,M*c)
            C=dot(c,M*c)-mp.mpf(1)/16
            if A<=0 or B*B<A*C:
                continue
            lam=(B+mp.sqrt(B*B-A*C))/A
            a=M*(lam*o-c)
            if min(a)<=0:
                continue
            a/=sum(a)
            weights=[mp.mpf(0)]*n
            for j,t in zip(sub,a):
                weights[j]=t
            h=blend(H,weights)
            if not mp.norm(h):
                continue
            grad=[cost[i]+dot(H[i],h)/(4*mp.norm(h)) for i in range(n)]
            val=mp.fdot(cost,weights)+mp.norm(h)/4
            if min(grad)>val-TOL and max(abs(grad[j]-val) for j in sub)<TOL:
                assert abs(sum(weights)-1)<TOL
                return weights,val,sub
    raise AssertionError("No KKT point with tested tolerance")
def run(eps,translated=True):
    x=mp.diag([1+eps,1])*p
    if translated:
        x+=shift
    h=residual(x,False,translated)
    s=mp.norm(h) if translated else mp.norm(h)/mp.norm(x)
    Zs=[x+s*d for d in D]
    H=[residual(z,False,translated) for z in Zs]
    cost=[dot(z-x,z-x) for z in Zs]
    w,val,sub=minimize(H,cost)
    b=blend(Zs,w)
    out=mp.norm(residual(b,False,translated))
    assert val<=mp.mpf('14.5')*s*s
    assert out<=123*s*s
    # Check the dual support at the actual barycentre and all queries.
    b0=b-shift if translated else b
    G=mark(b0)
    unit=G/mp.norm(G)
    wb=residual(b,False,translated)/(mp.norm(G)*dot(b0,b0)*8)
    ub=unit*b0/8
    assert mp.norm(wb)<=mp.mpf('0.25')
    for z,hi in zip(Zs,H):
        assert dot(z-b,z-b)+2*dot(ub,b-z)+dot(wb,hi)>=mp.norm(G)/16-TOL
    # Bad graph. Equal weights attain the global lower bound min(cost);
    # rank two of second rows gives uniqueness among the first three queries.
    Hb=[residual(z,True,translated) for z in Zs]
    wbad=[mp.mpf(1)/3]*3+[0]*6
    assert mp.norm(blend(Zs,wbad)-x)<TOL and mp.norm(blend(Hb,wbad))<TOL
    assert abs(mp.fdot(cost,wbad)-min(cost))<TOL and min(cost[3:])>2*min(cost)
    assert mp.det(gram([z[1,:] for z in Hb[:2]]))>0
    for i,j in combinations(range(9),2):
        for t in (mp.mpf(1)/5,mp.mpf(1)/2,mp.mpf(4)/5):
            pair=t*Zs[i]+(1-t)*Zs[j]
            var=t*(1-t)*dot(Zs[i]-Zs[j],Zs[i]-Zs[j])
            Gp=mark(pair-shift if translated else pair)
            assert mp.norm(Gp)<=16*(var+mp.norm(t*Hb[i]+(1-t)*Hb[j])/4)+TOL
    # The finite-difference baseline reuses only the six long queries.
    M=[(H[3+2*j]-H[4+2*j])/(2*s) for j in range(3)]
    v=mp.lu_solve(gram(M),mp.matrix([-dot(h,d) for d in M]))
    step=blend(long[::2],v)
    s7=mp.norm(residual(x+step,False,translated))
    assert s7<=72*s*s
    print("unknown_shift" if translated else "base", "eps",mp.nstr(eps,4),
          "support",sub,"min_C/scale^2",mp.nstr(val/s**2,13),
          "new_residual/scale^2",mp.nstr(out/s**2,13),
          "fd_residual/scale^2",mp.nstr(s7/s**2,13),"bad_stalls",True)
if __name__=="__main__":
    for shifted in (False,True):
        for eps in (mp.mpf('1e-4'),mp.mpf('1e-8')):
            run(eps,shifted)
    assert 71**2*3<123**2 and 41**2*3<72**2
    assert 20+73*Fraction(28,100)+4*Fraction(174,100)*Fraction(28,100)**2<41

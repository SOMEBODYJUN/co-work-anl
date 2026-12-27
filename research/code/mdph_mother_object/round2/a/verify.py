"""Finite checks of the contact/probe formulas, with fixed seeds and exact checks."""
from fractions import Fraction as Q
from itertools import product
import json
import math
import random
import mpmath as mp
import numpy as np

SEED = 6122702
mp.mp.dps = 155
eps = mp.mpf('1e-74')
def dot(a, b):
    return sum(x*y for x, y in zip(a,b))
def minus(a,b):
    return tuple(x-y for x,y in zip(a,b))
def step(a,t,b):
    return tuple(x+t*y for x,y in zip(a,b))
def norm2(a):
    return dot(a,a)
def norm(a):
    return mp.sqrt(norm2(a))
def fmt(x):
    return mp.nstr(x, 12)

def exact_chains():
    pts = [(Q(65,64), Q(0)), (Q(-1), Q(0)), (Q(0), Q(1)+Q(1,64)),
           (Q(3,5),Q(4,5)), (Q(4,5),Q(3,5))]
    def d2(z):
        return min(norm2(minus(p,z)) for p in pts)
    k = 32
    total = Q(0)
    for J in product(range(k), repeat=2):
        y = (Q(0),Q(0))
        estimates = []
        widths = []
        b = Q(1,8)
        for j,v in zip(J,[(Q(1),Q(0)),(Q(0),Q(1))]):
            h = b / (2**j)
            p = step(y,h,v)
            c = (h*h+d2(y)-d2(p))/(2*h)
            c2 = (4*h*h+d2(y)-d2(step(y,2*h,v)))/(4*h)
            assert c2 >= c
            widths.append(2*(c2-c)+Q(3,k))
            estimates.append(c)
            y = p
            b /= k*(2**k)
        anchors = [p for p in pts if norm2(minus(y,p)) == d2(y)]
        for p in anchors:
            assert all(abs(a-c) <= w for a,c,w in zip(p, estimates, widths))
        total += max(sum(abs(a-c) for a,c in zip(p,estimates)) for p in anchors)
    assert total / (k*k) <= Q(18,k)
    return {'K': k, 'exhaustive': k*k, 'mean_L1_max':str(total/(k*k))}

def signed_areas():
    # For a CCW cyclic planar polygon, l_e*d_e = det(s_i,s_j).
    out = []
    for ts in [[-4,-2,-1,0,1,2,4],[0,Q(1,8),Q(1,3),Q(1,2)],
               [0,Q(1,1000),Q(1,999),Q(1,998)], [-1,0,1]]:
        pts = [((1-Q(t)**2)/(1+Q(t)**2),2*Q(t)/(1+Q(t)**2)) for t in ts]
        terms = []
        for a,b in zip(pts, pts[1:]+pts[:1]):
            w=a[0]*b[1]-a[1]*b[0]
            terms.append((w,(1+dot(a,b))/2))
        for p in range(13):
            for c in [0, Q(1,4), Q(9,10)]:
                assert sum(w*(c+(1-c)*d)**p for w,d in terms)>0
        out.append([len(pts),sum(w<0 for w,d in terms)])
    return out

def orthogonal(mark):
    axes=[]
    for row in mark:
        a=tuple(map(int,row))
        for b in axes:
            a=step(a,-dot(a,b),b)
        size=norm(a)
        assert size > eps
        axes.append(tuple(t/size for t in a))
    return axes

def random_probes():
    # Discretized Gaussian marks approximate Haar rotations. The theorem does not
    # rely on this approximation. Oracle distances and updates use 155 digits.
    n, count, K, ell = 4, 1500, 128, 3
    rng=np.random.default_rng(SEED)
    marks=np.rint(rng.normal(size=(count,n,n))*1e12).astype(np.int64)
    js=rng.integers(K,size=count)
    o=mp.mpf(0)
    p0=(o+1,o,o,o)
    pts=[p0,(-1,o,o,o),(o,o+1,o,o), (o,o,o+1+mp.mpf('1e-12'),o)]
    out={}
    for name,S in [('one',[p0]),('switch',pts)]:
        def d2(z):
            return min(norm2(minus(p,z)) for p in S)
        sums=np.zeros((2,n))
        worst=mp.mpf(0)
        for mark,J in zip(marks,js):
            U=orthogonal(mark)
            u=U[0]
            tau=mp.mpf(2)**(-ell-3-int(J))
            h=tau/(n*K)
            y=tuple(tau*t for t in u)
            dy=d2(y)
            alpha=(tau*tau+1-dy)/(2*tau)
            estimate=tuple(alpha*t for t in u)
            p=min(S,key=lambda p:norm2(minus(y,p)))
            assert alpha <= dot(p,u)+eps
            for i in range(n):
                if i:
                    v=U[i]
                    q=step(y,h,v)
                    ci=(h*h+dy-d2(q))/(2*h)
                    assert ci >= dot(p,v)-eps
                    estimate=step(estimate,ci,v)
                if len(S)==1:
                    proj=1-sum(dot(p,U[j])**2 for j in range(i+1))
                    assert abs(d2(estimate)-proj)<eps
                e=mp.sqrt(d2(estimate))
                sums[:,i] += [float(e),float(e*e)]
            worst=max(worst,e)
        out[name]={'mean':(sums[0]/count).round(9).tolist(),
                   'mean_sq':(sums[1]/count).round(9).tolist(),
                   'max_last':fmt(worst)}
    out['limits']=[round(math.gamma((n-m+1)/2)*math.gamma(n/2)/
                         (math.gamma((n-m)/2)*math.gamma((n+1)/2)),9)
                   for m in range(1,n)]+[0]
    out['parameters']=[n,count,K,ell]
    return out

def calibrated():
    rand=random.Random(SEED)
    def uniform():
        return mp.mpf(rand.getrandbits(80))/2**80
    n,N=2,192
    C=mp.mpf(9)
    def normal(t):
        return mp.cos(t),mp.sin(t)
    def data(label,q):
        a,b=q
        if label=='V':
            active=[]
            for sign in (-1,1):
                t=max(0,(sign*a+b)/2)
                active.append((sign*t,t))
            p=min(active,key=lambda p:norm2(minus(q,p)))
            d=norm(minus(q,p))
            measured=d*(1+d)
        else:
            J=1 if label=='sphere' else -1
            measured=abs(a*a+J*b*b-1)/(2*max(norm(q),mp.mpf('.5')))
            if J==1:
                p=(a/norm(q),b/norm(q))
            else:
                assert 0<a<mp.mpf('1.5')
                t=b
                for _ in range(8):
                    u=mp.sqrt(1+t*t)
                    t-=(2*t-a*t/u-b)/(2-a/u**3)
                p=(mp.sqrt(1+t*t),t)
                assert abs(2*t-a*t/p[0]-b)<eps
            d=norm(minus(q,p))
        assert abs(measured**2-d**2)<=C*d**3+eps
        return measured,d,p
    out={}
    r=mp.mpf('1e-8')
    for label in ['sphere','hyperbola','V']:
        if label=='sphere':
            x=(mp.mpf('.6')*(1+r),mp.mpf('.8')*(1+r))
        elif label=='hyperbola':
            x=step((mp.mpf('1.25'),mp.mpf('.75')),r/mp.sqrt(34),(5,-3))
        else:
            x=(0,r*mp.sqrt(2))
        s,d,_=data(label,x)
        assert abs(d-r)<eps
        tau=s/8
        h=3*n**(-mp.mpf(1)/4)*mp.sqrt(4*C*s)*tau
        D=18*n**(mp.mpf(3)/4)*mp.sqrt(C)
        assert 8*D*mp.sqrt(s)<=mp.mpf('.5')
        err=[]
        accepted=0
        for _ in range(N):
            y=step(x,tau*mp.sqrt(uniform()),normal(2*mp.pi*uniform()))
            _,dy,p=data(label,y)
            theta=2*mp.pi*uniform()
            z=x
            exact=x
            gap=mp.mpf(0)
            for i in range(3):
                v=normal(theta+2*mp.pi*i/3)
                q=step(y,h,v)
                sq,dq,_=data(label,q)
                A=(norm2(minus(q,x))-dq*dq)/2
                Ah=(norm2(minus(q,x))-sq*sq)/2
                Ay=(norm2(minus(y,x))-dy*dy)/2
                slack=A-Ay-h*dot(minus(p,x),v)
                assert slack>=-eps
                gap+=slack
                z=step(z,2*Ah/(3*h),v)
                exact=step(exact,2*A/(3*h),v)
            assert norm(minus(exact,p))<=2*gap/(3*h)+eps
            assert norm(minus(z,exact))<=9*mp.sqrt(2)*r*r*(4*C*s)/(8*h)+eps
            sz,dz,_=data(label,z)
            err.append(norm(minus(z,p)))
            accepted+=int(norm(minus(z,x))<=3*s and sz<=8*D*s*mp.sqrt(s))
        out[label]={'accepted':accepted,'tested':N,'avg_error_over_r':fmt(sum(err)/(N*r)),
                    'theory_over_r':fmt(D*mp.sqrt(s))}
    return out

if __name__=='__main__':
    print(json.dumps({'seed':SEED,'precision':mp.mp.dps,
                      'A2':exact_chains(),'A5':signed_areas(),
                      'A4':calibrated(),'A6':random_probes()},indent=2))

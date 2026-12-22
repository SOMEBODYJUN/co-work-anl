"""Exact finite checks for the orbit certificate. Python 3.10+, no packages.
Complex vectors are real/imaginary pairs. 3xn matrices are column triples.
Only the caller can guarantee the RC, group images and tangent basis.
"""
from fractions import Fraction as Q
from itertools import product
from math import isqrt


def dot(x, y):
    return sum((u*v for u,v in zip(x,y,strict=True)), Q(0))


def mul(a, x):
    return tuple(a*u for u in x)


def sub(x, y):
    return tuple(u-v for u,v in zip(x,y,strict=True))


def norm2(x):
    return dot(x,x)


def normal_projector(directions):
    basis = []
    def proj(v):
        for u in basis:
            v = sub(v, mul(dot(u,v)/norm2(u),u))
        return v
    for u in directions:
        w = proj(u)
        if norm2(w):
            basis.append(w)
    return proj


def rc_score(x, f, z, a, b, tangent, terms):
    """Return A,D with one-sided upper bound A+sqrt(D) on d(z)^2-d(x)^2.
    terms is a list of (probability, transposed group action on z).
    """
    assert a > 0 and b >= 0 and 4*a*b <= 1
    assert all(w >= 0 and norm2(v) == norm2(z) for w,v in terms)
    assert sum(w for w,v in terms) == 1
    proj = normal_projector(tangent)
    h = x
    for w,v in terms:
        h = sub(h,mul(w,v))
    c0 = mul(Q(1)/(2*a),f)
    c = proj(c0)
    r2 = (1-4*a*b)*norm2(c0)-norm2(sub(c0,c))
    if r2 < 0:
        raise ValueError("RC inconsistent with orbit normal space")
    return norm2(z)-norm2(x)+2*dot(h,sub(x,c)), 4*r2*norm2(proj(h))


def certifies(score, margin=0):
    A,D = score
    return A+margin < 0 and (A+margin)**2 > D


def exact(score):
    A,D = score
    t = Q(isqrt(D.numerator),isqrt(D.denominator))
    assert t*t == D
    return A+t


def tangent3(v):
    triples = list(zip(v[::3],v[1::3],v[2::3],strict=True))
    return [tuple(t for a,b,c in triples for t in fn(a,b,c)) for fn in
            (lambda a,b,c: (0,-c,b), lambda a,b,c: (c,0,-a),
             lambda a,b,c: (-b,a,0))]


def test_robust():
    a,b = Q(5,8),Q(48,125)
    x,z = (1,0,0,0),(0,0,Q(1,2),0)
    Jx = (0,1,0,0)
    X = (1,0,0,0,1,0,0,0,1)+(0,)*9
    Z = (0,)*9+mul(Q(1,2),X[:9])
    signs = [(i,j,i*j) for i,j in product((-1,1),repeat=2)]
    diag = [tuple(d[h%3]*u for h,u in enumerate(Z)) for d in signs]
    for name,u,v,basis,images in [
        ("U(1)",x,z,[Jx],[z,mul(-1,z)]), ("SO(3)",X,Z,tangent3(X),diag)
    ]:
        L = norm2(u)
        ts = [(Q(1,len(images)),w) for w in images]
        score = rc_score(u,u,v,a,b,basis,ts)
        assert exact(score) == -Q(3,100)*L and certifies(score)
        for w in images:
            A,D = rc_score(u,u,v,a,b,basis,[(1,w)])
            assert A == -Q(7,20)*L and D == Q(16,125)*L*L and D > A*A
        e = mul(Q(16,25),u)
        p = sub(u,e)
        assert dot(u,e) == a*norm2(e)+b*L
        assert all(dot(w,p) == 0 for w in images)
        assert norm2(sub(v,p))-norm2(e) == exact(score)
        print(name,"mixed worst/L =",exact(score)/L,
              "pure A/L =",A/L,"D/L^2 =",D/L**2)
        f = mul(Q(1,4),u)
        for alpha in (Q(5,4),Q(32,25),Q(3,2),Q(2),Q(3)):
            y = sub(u,mul(alpha,f))
            score = rc_score(u,f,y,a,b,basis,[(1,y)])
            assert exact(score) == alpha*(alpha-Q(32,25))*norm2(f)
            assert certifies(score) == (alpha < Q(32,25))
    print("aligned threshold = 32/25")


def test_radius():
    # e in [1/5,1/4]. Rotate z to 4/5 on the real axis.
    x,s = (1,0),(Q(13,75),Q(16,75))
    z = sub(x,mul(3,s))
    r,t = z
    rotated = ((3*r-4*t)/5,(4*r+3*t)/5)
    assert rotated == (Q(4,5),0)
    frozen = 9*norm2(s)-6*Q(13,375)
    gap = 2*dot(sub(rotated,z),x)*(1-Q(1,4))
    true_max = (rotated[0]-Q(4,5))**2-Q(1,5)**2
    assert frozen == Q(59,125) and gap == Q(12,25)
    assert true_max == -Q(1,25) < frozen-gap == -Q(1,125)
    print("alpha=3 frozen =",frozen,"corrected =",frozen-gap,"worst =",true_max)


def test_contact():
    # W projects onto span(-1,1,0).
    d = (-1,1,0)
    def W(v):
        return mul(dot(v,d)/2,d)
    p = (1,0,0)
    for mu in (Q(1,2),Q(1),Q(3,2),Q(2)):
        for n in (10,100,10000):
            w = mul(Q(1,n),d)
            r = sub(p,mul(-1,w))
            F = sub(w,(-mu*w[1],0,0))
            assert W(sub(r,p)) == w and norm2(F)>0
            assert (mu*r[0]-r[1])**2 > (1+mu**2)*norm2(w)
            assert mu*r[0] > r[1]
            assert dot(w,W(F)) == (1-mu/2)*norm2(w)
            assert (norm2(W(F)) == 0) == (mu == 2)
    print("mu=2 ghost root, F^2 =",norm2(F),"projected F^2 =",norm2(W(F)))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O. Assertions must be enabled.")
    test_robust()
    test_radius()
    test_contact()
    print("PASS")

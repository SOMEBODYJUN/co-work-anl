#!/usr/bin/env python3
"""Exact algebra and regression checks for M1.md. Run with Python 3 + SymPy."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
import sympy as S

def require(ok, context):
    if not ok:
        raise AssertionError(context)

def symbolic():
    a, s, l, u, h, k, d, t, r, c, b, B, m, q = S.symbols('a s l u h k d t r c b B m q')
    sigma=(1-a*s)/s**2
    W2=(u**2+2-a**2)/(1+2*sigma)
    delta=(c+r**2)/(r*(1+c))
    g=S.sqrt(1-delta**2)
    mu=(c*delta-r)/g
    P=(1-b)/r
    D=B-r*b
    C=P-r*D
    v,th,sg=S.symbols('v th sg')
    phi=lambda x:u**2+2*b*x+a*a*x*x
    rad=phi(v)-(b+a*a*v)**2
    eq={
        'short-area': (th-v+b+a*a*v)**2+rad-phi(th)-(1-a*a)*(th-v)**2,
        'short-rad': S.diff(rad,v)-2*(1-a*a)*(b+a*a*v),
        'short-feasible': ((1+2*sg)*(u*u+2*u+a*a)-(u*u+2-a*a))/2 - (sg*u*u+(1+2*sg)*u+sg*a*a-(1-a*a)),
        'short-cap': h*h+2*h+a*a+2-a*a-(1+2*(1+h)/h**2)*h**2,
        'short-boundary': (1-a*a)**2+2-a*a-((1-a*a)**2+2*(1-a*a)+a*a),
        'vertex': q + m*(-m/(2*a**2)) + a**2*(-m/(2*a**2))**2 - (q-m**2/(4*a**2)),
        'signed': (t**2-a*d*t-sigma*d*d)-(t-d/s)*(t+d*(1/s-a)),
        'branches': (1+2*sigma)*(W2-s**2) - u**2+(s-a)**2,
        'chord+': (1+2*sigma)*((u+a)**2-W2)-2*(a*(u+a)+sigma*(u+a)**2-1),
        'chord-': (1+2*sigma)*(W2-(u-a)**2)-2*(1+a*(u-a)-sigma*(u-a)**2),
        'ceiling': W2.subs(u,a+s/(1-a*s))-(s/(1-a*s))**2,
        'threshold': (1-a*l)/l**2-(2-a*a)/(2*l*l)-a*(a-2*l)/(2*l*l),
        'affine slope': W2-u*u+a*a-2+2*sigma*W2,
        'cone slope': 2*a*s-2+2*sigma*s*s,
        'slab': (a/s-1)*d-(a-s-l)-l*d/s-(a-s-l)*(d/s-1),
        'orbit0': b+r*P-1,
        'orbit1': -D-r*b+B,
        'orbit2': -P+r*D+C,
        'obstruction': (1-r*r)*((1-r*r)*s*s-2*a*s+1)-(1-a*a)-((a-s+s*r*r)**2-r*r),
        'obstruction2': (1-r*r)*((a-s)**2-r*r*s*s)-(1-a*a)*r*r-((a-s+s*r*r)**2-r*r),
        'wedge_tangent': mu*delta+c*g-r*mu,
        'wedge_normal': c*delta-mu*g-r,
        'wedge_cap': (delta-r/(1+c))*c-r/(1+c)-g*mu,
    }
    for name, value in eq.items():
        require(S.factor(value)==0, (name,value))
    print(f'PASS  SymPy {S.__version__}  symbolic identities={len(eq)}')

def parameter_grid():
    stats=Counter()
    grid=list(product([F(j,6) for j in range(1,7)], [F(j,12) for j in range(1,61)], [F(j,12) for j in range(1,85)]))
    # Add the saturation and threshold boundaries without a floating point root.
    for a in [F(1),F(4,5),F(3,5),F(1,3)]:
        for s in [a/2,a/3,a,a+F(1,10)]:
            if a*s<1:
                h=s/(1-a*s)
                for L in [s,abs(a-s),a+h,a+h+1]:
                    if L>0:
                        grid.append((a,s,L))
    for a,s,L in grid:
        if a*s>1:
            continue
        sigma=(1-a*s)/(s*s)
        W=lambda w:(w*w+2-a*a)/(1+2*sigma)
        if s>L+a:
            stats['empty']+=1
            continue
        ceiling=(1+a*(1/s-a))**2
        bound=min((L/s)**2,L*L/W(L),ceiling)
        u=L if sigma==0 else min(L,a+s/(1-a*s))
        threshold=max((1-a*L)/L**2,(2-a*a)/(2*L**2))
        require((bound<1)==(sigma<threshold) and (bound==1)==(sigma==threshold),(a,s,L,'threshold'))
        if bound==1:
            stats['critical']+=1
        if s<a and L<a-s:
            c=L/(1-s/a)
            require(0<c<a and (L/s)**2==bound,(a,s,L,'cone'))
            stats['strict-root']+=1
        else:
            b=(W(u)-u*u-a*a)/(2*a)
            require(abs(b)<=u and u*u/W(u)==bound,(a,s,L,'affine'))
            if u<L:
                stats['ceiling']+=1
            elif L==abs(s-a):
                stats['tie']+=1
            else:
                stats['energy']+=1
    require(all(stats[key]>0 for key in ('empty','critical','strict-root','ceiling','tie','energy')),stats)
    print('PASS  rational parameter grid (critical is a subset) ',dict(stats))

def short_profiles():
    stats=Counter()
    for a in [F(j,8) for j in range(1,9)]:
        kappa=1-a*a
        for h in [None,F(1,8),F(1,4),F(1,2),F(1),F(2),F(3),F(4),F(8)]:
            sigma=(1+h)/(h*h) if h else F(0)
            for L in [F(j,64) for j in range(1,257)]:
                P=sigma*L*L+(1+2*sigma)*L+sigma*a*a-kappa
                W2L=(L*L+2-a*a)/(1+2*sigma)
                require((P>=0)==(W2L<=L*L+2*L+a*a),'short feasibility')
                if not sigma:
                    require((P>=0)==(L>=kappa),'zero slope short feasibility')
                if P<0:
                    stats['empty']+=1
                    continue
                threshold=max((1-a*L)/L**2,(2-a*a)/(2*L**2))
                if L<a and a*(a-L)+sigma*(a-L)**2>1:
                    stats['root']+=1
                    require((a*L+sigma*L*L<1)==(sigma<threshold),'short root threshold')
                    continue
                u2=min(L*L,h*h+2*h+a*a) if h else L*L
                z2=(u2+2-a*a)/(1+2*sigma)
                b=(z2-u2-a*a)/2
                require(b+a*a==1-sigma*z2,'short exact slope')
                require((u2<z2)==(sigma<threshold) and (u2==z2)==(sigma==threshold),'short threshold')
                if u2<L*L:
                    require(z2==h*h,'short cap intersection')
                    stats['cap subset']+=1
                if b>=0:
                    lo=u2-b*b
                    key='G0'
                elif b<=-a*a:
                    lo=z2-(b+a*a)**2
                    key='G1'
                else:
                    lo=u2-b*b/(a*a)
                    key='Gmid'
                stats[key]+=1
                require(lo>=0,(a,L,sigma,key,lo))
                if not sigma and L==kappa:
                    require(b==kappa and lo==0 and z2==kappa**2+2-a*a,'short y-boundary')
                    stats['sigma=0 boundary subset']+=1
    require(stats['sigma=0 boundary subset']==7 and all(stats[x]>0 for x in ('empty','root','G0','G1','Gmid','cap subset')),stats)
    print('PASS  short-segment rational grid inputs=18432, ',dict(stats))

def slab():
    count=0
    for a,s,L in [(F(1),F(2,5),F(1,5)),(F(4,5),F(1,4),F(1,4)),(F(3,5),F(1,4),F(1,6)),(F(1),F(1,2),F(1,2)),(F(1),F(1,5),F(1,3))]:
        sig=(1-a*s)/(s*s)
        proj=lambda n: max(L,min(a-s,n))
        dist=lambda n: abs(n-proj(n))
        def transit(n):
            d=dist(n)
            eps=int(n>proj(n))-int(n<proj(n))
            h=min(a*d/s,d+a-s)
            return n-eps*h, eps*h, h/a
        for n in [F(j,30) for j in range(-90,91)]+[L-s,a,L,a-s]:
            phi,change,t=transit(n)
            d=dist(n)
            if not t:
                require(n==phi and not d,'zero')
                continue
            z=d/t
            require(dist(phi)<=L*t and z>=s and a*z+sig*z*z>=1,(a,s,L,n))
            require((d!=s or dist(phi)==L) and change**2==a*a*t*t,'edge')
            pts=[F(j,8) for j in range(-20,21)]+[(L-phi)/change,(a-s-phi)/change]
            deriv=[]
            for th in sorted(set(pts)):
                v=phi+th*change
                deriv.append(2*(v-proj(v))*change/t**2-2*a*a*th)
            require(all(p>=q for p,q in zip(deriv,deriv[1:])),'slab kink')
            count+=1
        if s==L:
            phi,ch,_=transit(F(0))
            ret,ch2,_=transit(phi)
            require(phi==a and ret==0 and ch+ch2==0,'period-2')
    print(f'PASS  slab nonzero edges={count}, signed joins, both critical cycles')

def orthant():
    b,l,B=F(9,20),F(9,25),F(2,3)
    r=l/b
    P=(1-b)/r
    D=B-l
    C=P-r*D
    N=B*B+C*C
    require(C==F(2653,6000) and N<1 and B>l/(1-b) and b+l<1,'constants')
    # Work with normal coordinates divided by a, with a^2=kappa=1/2.
    def plus(x):
        return max(F(0),x)
    def norm2(x):
        return sum(t*t for t in x)
    def transit(z):
        n=[plus(v) for v in z]
        m=[plus(-v) for v in z]
        t2=norm2(n)/(b*b)
        xi=[plus(2*w-sum(n)) for w in n]
        dl=[min((B*xi[i-1]+C*xi[i-2])/b,m[i]/b,m[i]+l*xi[i-1]/b) for i in range(3)]
        y=[z[i]-n[i]/b+dl[i] for i in range(3)]
        e=[z[i]-y[i] for i in range(3)]
        g2=(t2-norm2(dl))/2
        require(g2>=0 and norm2(e)/2+g2==t2,'length')
        require(norm2([plus(v) for v in y])<=l*l*t2,'error bound')
        require(norm2(dl)<=N*t2 and all(b*dl[i]<=m[i] for i in range(3)), 'whole-line curvature')
        require(sum(n[i]*e[i] for i in range(3))==b*t2, 'slope')
        return y,g2,t2
    count=0
    for z in product([F(j,7) for j in range(-7,8)],repeat=3):
        transit(z)
        count+=1
    z=[b,-D,-P]
    for k in range(120):
        y,g2,t2=transit(z)
        target=[r**(k+1)*[b,-D,-P][(i-k-1)%3] for i in range(3)]
        require(y==target and g2==(1-N)*t2/2 and t2==r**(2*k),('cycle',k))
        z=y
    print(f'PASS  orthant N={N}, grid inputs={count}, exact equality steps=120')

def misc():
    # Q'_+(0) with right step 1/n in the infinite Hilbert example.
    for k in range(1,121):
        t=F(1,k)
        h=min([2*t]+[F(1,j*j)-2*t/j for j in range(1,121)])
        require(h==-t*t and h/t==-t,'escaping nearest points')
    # Orthogonal rotation is monotone, pairing under nontrivial M is negative.
    R=S.Matrix([[0,-1],[1,0]])
    M=S.Matrix([[1,-S.Rational(1,2)],[-S.Rational(1,2),1]])
    y=S.Matrix([1,0])
    require(R.T+R==S.zeros(2) and M.det()>0 and (R*y).dot(M*y)==-S.Rational(1,2),'pairing')
    # A rational wedge: c=3, r=2, verify contacts and clipping on two faces.
    c=F(3)
    r=F(2)
    delta=(c+r*r)/(r*(1+c))
    l=r/(1+c)
    for k in range(101):
        gm=F(k,10)
        h=min(c,(l+gm)/(delta-l))
        require(max(0,delta*h-gm)<=l*(1+h),'wedge')
    # For nonconvex geometric points verify the right neighbor loses.
    a,s,r=F(4,5),F(1,3),F(3,4)
    X=[a*r**k/(1-r) for k in range(61)]
    E=[x-s*r**k for k,x in enumerate(X)]+[F(0)]
    for k,x in enumerate(X):
        ds=sorted(abs(x-p) for p in E)
        require(ds[0]==s*r**k<ds[1],('nonconvex',k))
    print('PASS  Hilbert truncations=120, metric pairing, wedge tests=101, nonconvex anchors=61')

if __name__=='__main__':
    symbolic()
    parameter_grid()
    short_profiles()
    slab()
    orthant()
    misc()

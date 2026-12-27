"""Deterministic exact checks for B1, B2 and the independent reading of A."""
import sys
import sympy as s

Q = s.Rational
V = s.Matrix
I = s.eye


def squared(v):
    return s.simplify(v.dot(v))


def verify_cut():
    p, b, n = s.symbols("p b n", real=True)
    a = (1+n)*p-n*b
    baseline = n*(p+b-2*p*b)
    terms = [(1-a, a, 2*(1+n)*p*(1-p)),
             (1-a, -a, 2*n*b*(1-p)),
             (a-1, a, 2*n*p*(1-b))]
    for l, r, cost in terms:
        assert s.expand(baseline+p*l+(1-p)*r-cost) == 0
    # W1 of a signed measure of net zero on the real line, via cumulative flux.
    def real_cost(coeff, points):
        mass = list(zip(points, coeff))
        mass.append((sum(x*w for x, w in mass), -1))
        balance = cost = 0
        last = min(x for x, _ in mass)
        for x, w in sorted(mass):
            cost += abs(balance)*(x-last)
            last, balance = x, balance+w
        assert balance == 0
        return cost
    for N in (0, Q(1, 8), Q(1, 3), Q(1, 2), 1, 2, 10):
        N = Q(N)
        assert real_cost([1+N, -N], [0, 1]) == 2*N
        assert real_cost([(1+N)/2, -N, (1+N)/2], [0, Q(1, 2), 1]) == (1+N)/2
    print("B8: 3 symbolic cut identities, 14 line transport costs")


def verify_caa():
    k, C, rho, alpha = 3, Q(5, 2), Q(3, 4), Q(2, 125)
    B = max(i*rho**(i-1) for i in range(1, k+1))
    S = sum(rho**j for j in range(k))
    h = max((C+1)/4, C-1)
    assert (B, S, h) == (Q(27,16), Q(37,16), Q(3,2))
    u = s.symbols("u", real=True)
    p = (7*u**3-3*u)/4
    assert p.subs(u, 1) == 1 and s.Add(*map(abs, s.Poly(p, u).all_coeffs())) == C
    positive_stationary = [x for x in s.solve(s.diff(p,u),u) if 0<x<rho]
    best = max(abs(p.subs(u,t)) for t in [0,rho]+positive_stationary)
    assert s.simplify(best-1/(2*s.sqrt(7))) == 0
    new, old = best+alpha*(C*B+h*S), 1/s.chebyshevt(3,2/rho-1)+3*C*k*alpha
    assert new < rho**4 < rho**3 < old
    assert s.simplify(new-best) == Q(123,1000)
    print("B7: new <=",new,"<",rho**4,"<",rho**3,"<",old,"<= old")
    # Output lower-bound family. Inequalities on a are analytic in the report.
    a = s.symbols("alpha", real=True)
    x0, x1 = 1, (1+a)/2
    x2 = x1/2+a*(x1-Q(1,2))
    r0, r1 = x0-x1, x1-x2
    t = s.factor(r1/r0)
    assert s.expand(t-Q(1,2)-a) == 0
    assert ((1+t)/(1-t)).subs(a,Q(1,10)) == 4
    xe = s.factor((x1-t*x0)/(1-t))
    assert s.factor(xe+a/(1-2*a)) == 0
    assert s.factor(-xe/(2*r0)-a/((1-2*a)*(1-a))) == 0
    print("B7: exact lower family residual ratio =",s.factor(-xe/(2*r0)))


def quaternion_left(q):
    a,b,c,d = q
    return V([[a,-b,-c,-d],[b,a,-d,c],[c,d,a,-b],[d,-c,b,a]])


def verify_quaternion():
    w = I(4)
    one, i, j, k = [w[:,n] for n in range(4)]
    J = quaternion_left(i)
    L = w+J
    assert J.T == -J and J.T*J == w and L.T*L == 2*w
    c = V([0,2,-2,1])
    assert sum(c) == 1 and sum(map(abs,c)) == 5
    assert sum((c[t]*L**t for t in range(4)),s.zeros(4)) == s.zeros(4)
    assert sum(abs(c[t])*3*2**(t-1) for t in (1,2,3)) == 30
    assert 30+5*(3*2**3-2) == 140 and 31+21*3 == 94
    root2 = s.sqrt(2)
    a = (i,(j+k)/root2,(root2*i-j+k)/2)
    z = one
    for idx, target in enumerate([i, j, k]):
        assert squared(a[idx]) == 1 and a[idx].dot(i+k)>0
        Psi = (quaternion_left(a[idx])*z).applyfunc(s.simplify)
        assert Psi == root2**idx*target
        assert Psi.dot(z) == 0 and squared(Psi) == squared(z)
        z = z+Psi
        assert z[0] == 1
    print("B11: annihilator, 140 and 94; rotating bad case ends at",list(z))
    d = V([1,0,256,0])/257
    assert sum(d) == 1
    assert sum((d[t]*(J/16)**t for t in range(4)),s.zeros(4)) == s.zeros(4)
    v = one
    for idx, target in enumerate([i,j,k]):
        a = i*s.cos(s.pi*v[1]/2)+k*s.sin(s.pi*v[1]/2)
        v = quaternion_left(a)*v
        assert v == target
    print("Assumption 1.1 pair: lower bound squared =",1/s.Integer(sum(16**(2*i) for i in range(4))))


def verify_order():
    M, N = s.diag(1,0),V([[0,1],[1,0]])
    A, B = N*M, M*N
    assert A**2 == B**2 == s.zeros(2)
    assert B*A == M and N**2 == I(2)
    x, center = V([40,2])/401,V([0,1])
    assert squared(x-center) == 1 and N*x != x
    for y in (x,N*x):
        assert min(squared(y),squared(y-V([1,1]))) == Q(4,401)
    print("B1: cycle distance squared = 4/401")


def cross_a():
    # A7 rank-one M has a non-coordinate nullspace; all x,g identities symbolic.
    x1,x2,y1,y2,c,f,t = s.symbols('x1 x2 y1 y2 c f t',real=True)
    x,y = V([x1,x2]),V([y1,y2])
    A = V([[2,-1]])
    M = A.T*A
    g = 2*t*A.T
    pseudo = M/25
    height = f+c-(g.T*pseudo*g)[0]/4
    point = A*x-A*pseudo*g/2
    gap = (A*y-point).dot(A*y-point)+height-(f+c+g.dot(y-x)+(y-x).dot(M*(y-x)))
    assert s.expand(gap) == 0 and M*pseudo*g == g
    # A5--A6: check update, hidden costs, selected endpoint anchors.
    B = V([[1,Q(1,2)],[Q(1,2),1]])
    X = I(2)
    F = V([[2,Q(1,4)],[Q(1,2),1]])
    Y = X-F*B.inv()
    assert Y == V([[-Q(3,2),1],[0,0]])
    assert (V([[2,7]])*F) == V([[Q(15,2),Q(15,2)]])
    v = X[:,0]
    def energy(U):
        return s.trace(U*B*U.T)
    assert energy(V.hstack(v,v)) == 3
    P = V.hstack(-v,v)
    assert energy(Y-P)+energy(P) == Q(5,4)
    # Endpoint for A9.
    assert (I(2)-Q(4,5)*B.inv())*V([1,-1]) == -Q(3,5)*V([1,-1])
    print("A7 rank-one lift; A5, A6 and A9 endpoints verified")


if __name__ == '__main__':
    print("Python",sys.version.split()[0],"SymPy",s.__version__)
    verify_cut()
    verify_caa()
    verify_quaternion()
    verify_order()
    cross_a()

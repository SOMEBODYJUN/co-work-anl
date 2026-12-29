"""Reproduce finite checks for ../../topics/bregman_mdph/calculus.md. No files or random inputs."""
from platform import python_version

import mpmath as mp
import sympy as sp

mp.mp.dps = 100
R = mp.mpf
errors = {}
tests = {}


def check(group, lhs, rhs=0):
    error = abs(lhs - rhs)
    assert mp.isfinite(error) and error < R("1e-75"), (group, lhs, rhs, error)
    errors[group] = max(errors.get(group, 0), error)
    tests[group] = tests.get(group, 0) + 1


def symbolic():
    u, b, w, k, g, a, q, s, v = sp.symbols("u b w k g a q s v")
    sigma = b**2 - w*b
    assert sp.expand(1 + 2*sigma*u - b*b*(2*u-w*w*u*u) - (1-w*b*u)**2) == 0
    d = 1-k
    upper = d*g+(1+2*s)*q-(d+k*a)-(2*s*q-k*a)*(1-u)
    assert sp.expand(upper-(1+2*s*u)*q+k*a*u+d*(1-g)) == 0
    z, y, t, h_z, h_y, p, x, h_x = sp.symbols("z y t h_z h_y p x h_x")
    left = (h_z-h_x-(p+t*v)*(z-x))-(h_y-h_x-(p+t*v)*(y-x))
    assert sp.expand(left-(h_z-h_y-p*(z-y)+t*v*(y-z))) == 0
    pz = sp.symbols("pz")
    right = (h_x-h_z-pz*(y+t*v-z))-(h_x-h_y-p*t*v)
    assert sp.expand(right-(h_y-h_z-pz*(y-z)+t*(p-pz)*v)) == 0
    print("symbolic: affine B, affine R, tangent, quadratic root = 0")


def reverse_and_geometry():
    h = lambda z: mp.exp(z[0])+z[1]**2/2
    grad = lambda z: (mp.exp(z[0]), z[1])
    div = lambda x, z: h(x)-h(z)-sum(a*(b-c) for a,b,c in zip(grad(z),x,z))
    o = (R(0), R(0))
    for n in (5, 6, 20, 100, 230):
        z = (-R(n), 1/mp.sqrt(n))
        delta = R(1)/(2*n)-(n+1)*mp.exp(-n)
        assert delta > 0
        check("escaping", div(o,z), 1+delta)
        for t in map(R, ["-0.5", "0", "0.5"]):
            x = (R(0), t)
            val = div(x,z)-div(x,o)
            check("escaping", val, 1+delta-t/mp.sqrt(n))
            assert val >= min(R(1),1-t*mp.sqrt(2))
    q = lambda t: 4*mp.log(4/(2*mp.cosh(t)))-4+2*mp.cosh(t)
    check("nonconvex-Q", mp.diff(q, R(0), 2), -2)
    # On a circle under the Euclidean kernel the tangent factor depends on radius.
    phi = lambda t: (mp.sqrt(4+t*t)-1)**2/2-t*t/2
    for t in map(R, ["-1.5","-0.25","0","0.7","1.5"]):
        check("manifold", -mp.diff(phi,t,2), 4/(4+t*t)**R("1.5"))
        p = (2/mp.sqrt(4+t*t), t/mp.sqrt(4+t*t))
        gap = ((2-p[0])**2+p[1]**2-1)/2
        check("manifold", phi(t)-t*mp.diff(phi,t)-phi(0), gap)
        check("manifold", gap, ((p[0]-1)**2+p[1]**2)/2-(p[0]-1))


def scalar_kernels():
    c = mp.e-2
    yield "quadratic", lambda t:t*t, lambda t:2*t, lambda p:p/2
    yield "exponential", lambda t:(mp.exp(t)-1-t)/c, lambda t:(mp.exp(t)-1)/c, lambda p:mp.log(1+c*p)
    h = mp.log(2)-R("0.5")
    yield "Burg-ray", lambda t:(-mp.log(1-t/2)-t/2)/h, lambda t:t/(2*h*(2-t)), lambda p:4*h*p/(1+2*h*p)
    # g'=t+2t^3, strictly increasing on all of R.
    yield "quartic-ray", lambda t:(t*t+t**4)/2, lambda t:t+2*t**3, lambda p: mp.findroot(lambda t:t+2*t**3-p, (0,1))


def sharpness(name, g, gp, inv):
    gc = lambda p: p*inv(p)-g(inv(p))
    a = gp(R(1))
    check(name, g(R(1)), 1)
    check(name, gp(R(0)), 0)
    rows = []
    for k in map(R, ["0","0.28","0.77"]):
        d = 1-k
        c = d+k*a
        D = lambda p:d*(1+gc(p)-p)
        critical_L2 = d*gc(R(1))
        for kind in ("energy", "tie", "root", "critical-E", "critical-R", "beyond"):
            # Choose contact slope analytically. Q itself is evaluated from a
            # dual Bregman divergence, including the interval projection.
            p = {"energy":R("0.7"), "tie":R("0.7"), "root":(1+a)/2,
                 "critical-E":R(1), "critical-R":(1+a)/2, "beyond":gp(R("1.15"))}[kind]
            C = R("0.36") if kind in ("energy","critical-E") else R(0)
            q1 = D(p)+C
            sigma = (k*a+d*p)/(2*q1)
            p0 = p
            if kind == "root":
                p0 = R("0.5")*min(1,p)
                while d*gc(p0) >= q1:
                    p0 /= 2
            if kind == "critical-R":
                p0 = mp.findroot(lambda x:d*gc(x)-q1, (R(0), p))
            L2 = C+d*gc(p0)
            sstar = inv(p)
            A = (1+2*sigma)*q1-c
            U = lambda t:d*g(t)+A-(2*sigma*q1-k*a)*t
            Phi = lambda u:(k*a*u+d*(1-g(1-u)))/(1+2*sigma*u)

            def Q(t):
                pp = min(p, max(p0, gp(t)))
                # D_g(t, (g')^{-1}(pp)) = D_{g*}(pp,g'(t))
                z = inv(pp)
                return C+d*(g(t)-g(z)-gp(z)*(t-z))

            check(name, Q(R(0)), L2)
            check(name, Q(R(1)), q1)
            check(name, mp.diff(lambda t:Q(t)-g(t), R(1)), -2*sigma*q1)
            check(name, U(sstar), C)
            check(name, U(R(0)), A)
            for s in map(R, ["-2","-0.4","0","0.35","0.9","1","1.2"]):
                check(name, U(s), (1+2*sigma*(1-s))*q1-k*a*(1-s)-d*(1-g(s)))
                assert -R("1e-75") <= Q(s) <= U(s)+R("1e-75")
            if kind in ("tie","root","critical-R"):
                check(name, Phi(1-sstar), q1)
                check(name, mp.diff(Phi, 1-sstar), 0)
            if kind in ("energy","critical-E","tie"):
                check(name, (L2+c)/(1+2*sigma),q1)
            elif kind == "root":
                assert (L2+c)/(1+2*sigma) < q1
            if kind.startswith("critical"):
                check(name,L2,q1)
                if kind == "critical-E":
                    assert L2 >= critical_L2
                    check(name,sigma,c/(2*L2))
                else:
                    assert L2 < critical_L2
                    check(name,D(p),L2)
            if kind == "beyond":
                assert L2 > q1
                m = max(D(p), (k*a+d*p)/(2*sigma))
                check(name,min(L2/m,1+d*(p-1)/m),Q(R(0))/Q(R(1)))
            if name == "quadratic":
                b = (mp.sqrt(d)+mp.sqrt(d+4*sigma))/2
                check(name, Phi(1/(mp.sqrt(d)*b)), 1/b**2)
                if kind == "critical-R":
                    check(name,sigma,(1-mp.sqrt(L2*d))/L2)
                if kind != "beyond":
                    check(name,L2/q1,min(L2*b*b,L2*(1+2*sigma)/(L2+c)))
            if k == R("0.28"):
                rows.append(kind+"="+mp.nstr(L2/q1, 10))
    print(name, "kappa=.28, E(y)/E(x)", " ".join(rows))


def full_graph_model():
    phi = lambda r:r*r/2+(1-mp.cos(r))/4
    dp = lambda r:r+mp.sin(r)/4
    dd = lambda r:1+mp.cos(r)/4
    dual_div = lambda u,w:phi(u)-phi(w)-dp(w)*(u-w)
    for xw, xz in ((R("1.8"), R("-1.4")), (R("-9"), R("3.7")), (R(0), R("0.2"))):
        r = xz/2
        yw = xw-2*r
        G = lambda t:dual_div(yw+t*2*r,yw)+dual_div((1+t)*r,r)
        Q = lambda t:dual_div((1+t)*r, R(0))
        B = lambda t:Q(t)-G(t)
        for t in map(R, ["-3","-1","0","1","1.5"]):
            check("model", -mp.diff(B,t,2), 4*r*r*dd(yw+2*t*r))
            check("model", B(t)-t*mp.diff(B,t)-B(R(0)), dual_div(yw, yw+2*t*r))
            assert -mp.diff(B,t,2)/mp.diff(G,t,2) >= R(12)/17
        assert mp.diff(B,R(1)) <= -7*r*r/4
        for alpha in map(R, ["1","2.5","3","4","4.1"]):
            zplus, wplus = xz-alpha*r, xw-alpha*2*r
            check("model", wplus-2*zplus,xw-2*xz)
            check("model", Q(1-alpha),phi(zplus))
            if alpha < 4:
                assert phi(zplus) < phi(xz)
            elif alpha == 4:
                check("model", phi(zplus),phi(xz))
            else:
                assert phi(zplus)>phi(xz)


if __name__ == "__main__":
    print("Python",python_version(),"mpmath",mp.__version__,"sympy",sp.__version__,"dps",mp.mp.dps)
    symbolic()
    reverse_and_geometry()
    for kernel in scalar_kernels():
        sharpness(*kernel)
    full_graph_model()
    for key in sorted(tests):
        print(key,"checks",tests[key],"max_abs",mp.nstr(errors[key],8))
    print("total",sum(tests.values()),"max_abs",mp.nstr(max(errors.values()),10))

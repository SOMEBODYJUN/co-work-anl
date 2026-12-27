"""Deterministic checks of B2, B4, the PPA identity and the actual ADMM outputs."""
from fractions import Fraction as F
from decimal import Decimal as D, getcontext

getcontext().prec = 90


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def sub(x, y):
    return tuple(a - b for a, b in zip(x, y))


def mul(t, x):
    return tuple(t * a for a in x)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def simplex(n):
    # Physical n-space in its exact regular-simplex Gram coordinates.
    u = [tuple(F(i == j) for i in range(n + 1)) for j in range(n + 1)]
    def inner(x, y):
        return ((n + 1) * dot(x, y) - sum(x) * sum(y)) / n

    def dist2(x, y):
        v = sub(x, y)
        return inner(v, v)
    return u, inner, dist2


def geometry(n, noisy):
    u, inner, dist2 = simplex(n)
    a2 = 1 - F(1, n*n)
    h = F(1, 4*n)
    shift = h if noisy else F(0)
    H = h + shift
    r2 = 1 - 2*H/n + H**2
    eta = 2*h*shift*(n+1)/n/r2
    L2 = 1/(1-eta)
    assert H < F(1, n) and r2 - a2*H**2 == (1-H/n)**2
    x = [mul(h, p) for p in u]
    for i in range(n+1):
        # Test all support points of the sharp minimax lower bound.
        cloud = [sub(mul(-shift, u[i]), p) for j, p in enumerate(u) if j != i]
        z = mul(F(1, n)-shift, u[i])
        mean = tuple(sum(coords)/n for coords in zip(*cloud))
        assert dist2(z, mean) == 0
        for p in cloud:
            assert dist2(p, z) == a2
            assert dist2(p, x[i]) == r2
            assert min(dist2(p, q) for q in x) == r2/L2
            assert all(inner(add(p, mul(shift, u[i])), sub(u[i], e)) >= 0 for e in u)
        # At threshold r=a, h=1/n the tangent directions give radius r.
        xx = [mul(F(1, n), e) for e in u]
        cap = [sub(sub(xx[i], p), mul(F(1, n), u[i])) for j, p in enumerate(u) if j != i]
        assert dist2(tuple(sum(coords)/n for coords in zip(*cap)), xx[i]) == 0
        for p in cap:
            assert dist2(p, xx[i]) == min(dist2(p, q) for q in xx) == a2
    assert L2*a2/r2 < 1
    return r2, L2, L2*a2/r2


def all_chords(n):
    # A full dimensional, irregular simplex. Test signs before normalizing b_i.
    x = [tuple(F(i == j) * (i+1) for j in range(1, n+1)) for i in range(n+1)]
    gradients = [tuple(F((i == j) - (i == 0), j+1) for j in range(1, n+1))
                 for i in range(n+1)]
    outputs = [tuple(sum(v)/(n+1) for v in zip(*x))]
    for a in range(n+1):
        for b in range(a):
            for t in (F(-7, 5), F(-1, 17), F(1, 3), F(1), F(11, 7), F(8)):
                outputs.append(add(mul(t, x[a]), mul(1-t, x[b])))
    for z in outputs:
        beta = [F(j == 0)+dot(g, z) for j, g in enumerate(gradients)]
        assert sum(beta) == 1
        for i, q in enumerate(x):
            j = next(j for j, value in enumerate(beta) if j != i and value >= 0)
            inward = gradients[j]
            assert dot(inward, sub(z, q)) >= 0
            assert all(dot(inward, sub(p, q)) >= 0 for p in x)
    return len(outputs)


def ppa(N):
    s = F(1, N-1)
    a = [(1-(k-1)*s)*(1+s)**(k-1) for k in range(N+1)]
    b = [k*(1+s)**(k-1) for k in range(N+1)]
    c = [2*s*v for v in b[:-1]]+[F(0)]
    assert a[0] == 1 and a[N] == 0 and b[0] == 0
    assert 1/b[N] == s/(1+s)**N
    for k in range(N):
        # Match the coefficients of X^2, U^2, W^2, XU, XW, UW in (B11).
        left = (a[k]-a[k+1], a[k]+b[k]+c[k]-b[k+1], b[k],
                2*a[k]+c[k]-c[k+1], c[k], 2*b[k]+c[k])
        nu = 2*(1+s)**k * (1-(k+1)*s if k+1 < N else 1)
        assert nu >= 0
        assert left == (s*s*b[k], 0, b[k], nu, 2*s*b[k], 2*(1+s)*b[k])


def admm(m):
    # V=horizontal line. U=span(m,1). Select x0 so the last gap is vertical.
    N = m*m+1
    x = (-F(m), F(1))
    for _ in range(N-1):
        x = (x[0]+x[1]/m, x[1]-x[0]/m)
    v, d = (x[0], F(0)), (F(0), x[1])
    direction = (F(m), F(1))
    for _ in range(N):
        u = mul(dot(direction, sub(v, d))/N, direction)
        vnew = (u[0]+d[0], F(0))
        dnew = add(d, sub(u, vnew))
        assert dnew[0] == 0 and dot(sub(sub(v, d), u), direction) == 0
        step = sub(v, u)
        gap = sub(u, vnew)
        change = sub(v, vnew)
        assert dot(gap, gap)+dot(change, change) == dot(step, step)
        v, d = vnew, dnew
    assert change == (0, 0) and step == (0, 1)
    ratio = dot(gap, gap)/dot(x, x)
    assert ratio == F((N-1)**(N-1), N**N)
    return N, ratio


def trajectory(model):
    # A direct graph call returns the scalar below times a fixed unit vector.
    zero, one = D(0), D(1)
    if model == "corner":
        mu, L, rho = one, one, D("0.1")
        x = (zero, D("1e-7"))

        def oracle(w):
            a, b = w
            return (abs(b-abs(a))/D(2).sqrt() if b >= -abs(a) else dot(w, w).sqrt())
    else:
        mu = D("1.999")
        L = D("2.005")/mu
        rho = ((1-L**(-2))/3).sqrt()
        x = (D("1.0000001"), D("3e-8"))

        def oracle(w):
            a, b = w
            return abs(a*a + (b*b if model == "circle" else -b*b)-one)

    eta = one-L**(-2)
    shift = eta/(3*rho)
    H = rho+shift
    a2 = D("0.75")
    t = H/2+(one-a2*H*H).sqrt()
    Q = a2.sqrt()*t*L
    assert Q < 1
    u0 = (D("0.6"), D("0.8"))
    other = mul(D(3).sqrt()/2, (-u0[1], u0[0]))
    u = (u0, add(mul(D("-0.5"), u0), other), sub(mul(D("-0.5"), u0), other))
    vals = [oracle(x)]
    if model != "corner":
        B = rho+t/2-shift
        assert dot(sub(x, (one, zero)), sub(x, (one, zero))).sqrt() + (
            B/(1-Q)+2*rho)*vals[0]/mu < D("0.001")
    for _ in range(12):
        r = vals[-1]/mu
        center = sub(x, mul(rho*r, u0))
        probes = [x]+[add(center, mul(rho*r, p)) for p in u[1:]]
        chosen = min(range(3), key=lambda j: oracle(probes[j]))
        x = add(center, mul((t/2-shift)*r, u[chosen]))
        vals.append(oracle(x))
        assert vals[-1] <= Q*vals[-2]+D("1e-77")
    return [format(w, ".12g") for w in (Q, vals[1]/vals[0], vals[-1]/vals[0])]


if __name__ == "__main__":
    for n in (2, 3, 4, 6, 9):
        for noisy in (False, True):
            print("simplex", n, "B4" if noisy else "B2",
                  "r², L², Q²:", " ".join(map(str, geometry(n, noisy))))
    print("B5 positions tested:", sum(all_chords(n) for n in (2, 3, 4, 6, 9)))
    for N in range(2, 101):
        ppa(N)
    print("PPA potential all coefficients match, N=2..100")
    for m in (1, 2, 3, 4, 5):
        print("ADMM N, last squared true KKT ratio:", *admm(m))
    for name in ("circle", "hyperbola", "corner"):
        print(name, "Q, first and 12th residual / initial:", *trajectory(name))

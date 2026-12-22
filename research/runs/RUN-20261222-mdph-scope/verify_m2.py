#!/usr/bin/env python3
"""Deterministic independent checks of M2.md. Requires Python 3 and SymPy."""
import math
import random
from fractions import Fraction as Rat
import sympy as sp


def require(condition, *context):
    if not condition:
        raise AssertionError(context)


def near(actual, expected, rel=2e-10, tol=2e-13):
    require(abs(actual - expected) <= tol + rel * abs(expected), actual, expected)


def dot(x, y):
    return (x.conjugate() * y).real


def symbolic():
    a, b, h, r, t, L, k, sigma, g, T = sp.symbols(
        "a b h r t L k sigma g T", positive=True)
    x, y, u = sp.symbols("x y u", real=True)
    tests = []

    def zero(expr):
        out = sp.factor(sp.simplify(expr))
        require(out == 0, expr, out)
        tests.append(expr)

    zero((1-a*L)/L**2 - (2-a**2)/(2*L**2) - a*(a-2*L)/(2*L**2))
    root = (a + sp.sqrt(a*a + 4*sigma))/2
    zero(root**2 - a*root - sigma)
    zero(h*h-a*h*r-sigma*r*r - (h-root*r)*(h+(root-a)*r))
    zero((b**2-a*b).subs(b, 1/L) - (1-a*L)/L**2)
    zero((1+2*sigma)*L**2/(L**2+1) - 1 + (1-2*sigma*L**2)/(1+L**2))
    zero((1+2*sigma)-1/(1+L)**2 - (1+2*sigma)*L**2/(L**2+1)
         - ((1+2*sigma)/(1+L**2)-1/(1+L)**2))
    zero(((2/L-1)**2-1)/4 - (1-L)/L**2)
    zero((1-L)/L**2*t**2 + t-1 - (t-L)*((1-L)*t+L)/L**2)
    zero((x+y/10)*(-y/10)+y**2/4+(x*x+y*y)/100-(x-5*y)**2/100)
    zero((r-u)**2+r*(r-u)*u/r - r*(r-u))
    delta = (h*h-sigma*r*r)/(a*h*r)
    normal_sq = (r-a*h*delta)**2 + a*a*h*h*(1-delta**2)
    zero(normal_sq - ((1+2*sigma)*r*r-(2-a*a)*h*h))
    zero(r*a*h*delta-h*h+sigma*r*r)
    zero((1-g)**2 - (1-2*g) - g*g)
    converted = 2*T/(1+2*T+sp.sqrt(1+4*T))
    zero(converted/(1-converted)**2 - T)
    f = (t*t+a*t)/(1+2*a*t+t*t)
    zero(sp.diff(f, t)-(a*t*t+2*t+a)/(1+2*a*t+t*t)**2)
    zero(f.subs(t, 1/L) - (1+a*L)/(1+2*a*L+L**2))
    zero(((1-2*g)+(1+(1-2*g)*k)/L**2-1).subs(g, (1+k)/(2*(L**2+k))))
    print("symbolic identities:", len(tests), "passed (SymPy", sp.__version__ + ")")


def exact_comparisons():
    # All tests here use exact rational arithmetic.
    same_ball = Rat(999, 1000)**2 * (Rat(101, 10)**2+Rat(1, 4))/101
    require(same_ball > 1)
    require(Rat(1, 100) < Rat(1, 8))  # L=5/sqrt(26)<1.
    x = Rat(3)
    remote = [x]
    for _ in range(5):
        x = Rat(3) if abs(x) <= Rat(1, 4) else x/2
        remote.append(x)
    require(remote == [3, Rat(3, 2), Rat(3, 4), Rat(3, 8), Rat(3, 16), 3])
    print("same-ball ||Jx||^2 / delta^2:", str(same_ball), "=", float(same_ball))
    print("remote branch:", " -> ".join(str(x) for x in remote))

    for L in [Rat(1, 9), Rat(1, 4), Rat(49, 100)]:
        tau = (1-L)/L**2
        points = {Rat(0): Rat(0)}
        D, S = {Rat(0)}, {Rat(0)}
        blocks = []
        for n in range(1, 10):
            h = Rat(1, 2**n)
            x, y = 10*h, 11*h
            p, q = x+L*h, y-L*h
            points.update({x-h: y, x: y, p: p, q: q, y: x, y+h: x})
            D.update([x, p, q, y])
            S.update([p, q])
            blocks.append((x, y, h))
        max_tau = Rat(0)
        for i in points:
            for j in points:
                if i == j:
                    continue
                dy = points[i]-points[j]
                required = -dy*(i-j-dy)/(i-j)**2
                require(required <= tau)
                max_tau = max(max_tau, required)
        require(max_tau == tau)
        require(all(points[points[i]] == i for i in D))
        for i in D:
            dist = min(abs(points[i]-z) for z in S)
            require(dist == L*abs(i-points[i]))
        # Exceptional flips must work for every zero in each interval.
        # Check endpoints and centers on nine different scales in both directions.
        zeros = S | {(x+y)/2 for x, y, h in blocks}
        target = []
        for left, right, h in blocks:
            for i, j in [(left, right), (right, left)]:
                for p in zeros:
                    val = -((i-j)*(j-p))/(i-p)**2
                    require(val <= tau)
                    target.append(val)
        require(max(target) == tau)
        print("critical shrinking cycles, L =", L, "minimal tau =", tau)
    tau = (1-Rat(2, 7))/Rat(2, 7)**2
    require(8 < tau == Rat(35, 4) < 12)
    require(Rat(1, 4)/Rat(2, 7) == Rat(7, 8))
    for L in (0.5, 0.6, 1, 3, 4.5):
        angle = 2*math.asin(1/(2*L))
        j = complex(math.cos(angle), math.sin(angle))
        near(abs(j), 1)
        near(abs(1-j), 1/L)
        near(-dot(j, 1-j), 1/(2*L*L))


def feasible_domains():
    # Construct actual chords and slabs with the claimed profile data.
    rng = random.Random(73211)
    counts = [0, 0]
    for i in range(900):
        k = rng.random()*0.95
        a = math.sqrt(1-k)
        r, u = rng.uniform(0.1, 3), rng.uniform(0.1, 3)
        chord = (i % 2 == 0)
        ah = (rng.uniform(abs(r-u), r+u) if chord
              else rng.uniform(r+u+0.01, r+u+4))
        h = ah/a
        sigma = max(0, (u*u+(1+k)*h*h-r*r)/(2*r*r), (h*h-ah*r)/(r*r))
        b = (a+math.sqrt(a*a+4*sigma))/2
        require(h <= b*r+1e-10)
        near(math.sqrt(k*h*h+ah*ah), h)
        if chord:
            x_n = complex(r)
            y_re = (r*r+u*u-ah*ah)/(2*r)
            y_n = complex(y_re, math.sqrt(max(0, u*u-y_re*y_re)))
            near(abs(x_n-y_n), ah)
            near(abs(y_n), u)
            inner = dot(x_n-y_n, y_n)-k*h*h
            near(2*inner, r*r-u*u-(1+k)*h*h)
            counts[0] += 1
        else:
            width = ah-r-u
            x_n, y_n = -r, width+u
            inner = (x_n-y_n)*y_n-k*h*h
            near(y_n-width, u)
            near(inner, ah*r-h*h)
            counts[1] += 1
        require(inner >= -sigma*r*r-1e-10)
        # Nonlinear gauge is chosen so psi(u)=h, a binding edge.
        p = rng.uniform(1.05, 3.5)
        A0 = h/u**p
        near(A0*u**p, h)
    print("feasibility witnesses, affine =", counts[0], "slab =", counts[1])


def positive_curvature_comparison():
    L, a = Rat(19, 65), Rat(3, 5)
    d = Rat(689, 80)
    tau = (689+math.sqrt(689**2+208**2))/160
    t0, tk = (1-L)/L**2, (1-a*L)/L**2
    require(L < a/2 and t0 == Rat(2990, 361) < d < tau < 9 < tk == Rat(3484, 361))
    require(9*(9-d) > Rat(13, 10)**2)
    near(tau*(tau-d), 1.3**2)
    k = 1-a*a
    rate = L*min((a+math.sqrt(a*a+4*tau))/2, math.sqrt((1+2*tau)/(1+k+L*L)))
    require(0.95 < rate < 1)
    for u in [-9, -1, 0, 0.1, 1.3/tau, 4]:
        z = complex(u, 1)
        j = complex(u+13/5, -19/20)
        near(abs(z-j), 13/4)
        near(-dot(j, z-j), 13/5*u+float(d))
        near(abs(j.imag)/abs(z-j), float(L))
        near(((z-j).real/abs(z-j))**2, float(k))
        require(-dot(j, z-j) <= tau*abs(z)**2+1e-13)
        if u == 1.3/tau:
            near(-dot(j, z-j)/abs(z)**2, tau)
    print("same graph, positive curvature: T0=%.10g, tau=%.10g, Tk=%.10g, rho=%.10g"
          % (t0, tau, tk, rate))


def gamma_witnesses():
    for k in (0., 0.25, 0.75, 0.99):
        a = math.sqrt(1-k)
        for L in (0.1, 0.25, 0.9999, 1., 1.4, 4.):
            h = 1/L
            tx = 0.
            ty = math.sqrt(k)*h
            if L >= 1:
                angle = 2*math.asin(a*h/2)
                nx = complex(1.)
                ny = complex(math.cos(angle), math.sin(angle))
                expected = (1+k)/(2*(L*L+k))
                near(abs(ny), 1)
            else:
                nx, ny = complex(1), complex(1+a*h)
                expected = (1+a*L)/(1+2*a*L+L*L)
                near(min(abs(ny), abs(ny-(2+a*h))), 1)
            near(math.hypot(abs(nx-ny), ty), h)
            actual = -(dot(nx-ny, ny)+(tx-ty)*ty)/(abs(ny)**2+ty*ty)
            near(actual, expected)
    print("nearest-anchor gamma boundary, L=1/4, kappa=3/4:",
          *(f"{v:.12g}" for v in (14/29, 28/(29+math.sqrt(57)), 6/7)))


def solve_energy_sq(rhs, c, p):
    # Solve B+c*B**p=rhs for B>=0. Closed formula avoids cancellation.
    if p == 2:
        return 2*rhs/(1+math.sqrt(1+4*c*rhs))
    lo, hi = 0., rhs
    for _ in range(53):
        mid = (lo+hi)/2
        if mid+c*mid**p > rhs:
            hi = mid
        else:
            lo = mid
    return (lo+hi)/2


def nonlinear_orbit(p, k, mode, steps):
    # A0=1. Track the normal and the two distinct tangential choices of 2.20.
    a, c = math.sqrt(1-k), 1+k
    z, w = complex(0.15), 0j
    linear_drift = 0.
    last_r = abs(z)
    e1 = Rat(1, 2)
    for i in range(steps):
        r = abs(z)
        theta = {"strict": float(e1), "critical": 1., "slow": 1-r,
                 "zero": 0.}[mode]
        sigma = 0.5*theta*c*r**(2*p-2)
        u = math.sqrt(solve_energy_sq(r*r+2*sigma*r*r, c, p))
        h = u**p
        delta = (h*h-sigma*r*r)/(a*h*r)
        require(abs(delta) <= 1)
        d_n = a*h*complex(delta, math.sqrt(1-delta*delta))*z/r
        new_z, new_w = z-d_n, w-math.sqrt(k)/a*d_n
        actual_h = math.hypot(abs(new_z-z), abs(new_w-w))
        near(actual_h, h)
        near(abs(new_z), u)
        near(dot(z-new_z, new_z)-abs(w-new_w)**2, -sigma*r*r)
        near(abs(new_w-w)**2, k*actual_h*actual_h)
        near(new_w-math.sqrt(k)/a*new_z, -math.sqrt(k)/a*0.15)
        linear_drift += math.sqrt(k)*actual_h
        if mode != "critical":
            require(abs(new_z) < last_r)
        last_r = abs(new_z)
        z, w = new_z, new_w
    if mode == "critical":
        near(last_r, 0.15)
        print(f"{mode} p={p:g} kappa={k:g} N={steps} r_N={last_r:.10g}")
        return
    m = p+0.5 if mode == "slow" else p
    effective = 0.5 if mode == "strict" else 1.
    asymptotic = ((m-1)*c*effective*steps)**(-1/(2*(m-1)))
    ratio = last_r/asymptotic
    require(abs(ratio-1) < 0.035, p, k, mode, steps, ratio)
    print(f"{mode} p={p:g} kappa={k:g} N={steps} r_N={last_r:.10g}"
          f" asymptotic_ratio={ratio:.8g} drift={linear_drift:.8g}")


def integral_check():
    # In (2.14) use psi(t)=t^p. Check finite partial sums for both integral regimes.
    for p in (1.5, 2., 3.):
        r0 = r = .3
        drift = 0.
        n = 4096
        for i in range(n):
            lo, hi = 0., r
            for _ in range(53):
                u = (lo+hi)/2
                if u**(2*p) < r*(r-u):
                    lo = u
                else:
                    hi = u
            u = (lo+hi)/2
            h = u**p
            tang = h*math.sqrt(u/r)
            near(h*h, r*(r-u))
            near(tang*tang, u*(r-u))
            integ = (math.log(r/u) if p == 2
                     else (r**(2-p)-u**(2-p))/(2-p))
            require(integ <= h+1e-12)
            require(0 <= h-tang <= r-u+1e-14)
            drift += tang
            r = u
        print(f"integral p={p:g} N={n} r_N={r:.9g} tangential_drift={drift:.9g}")


def variable_step_check():
    for p in (1.25, 1.5, 2., 4.):
        for r0 in (0.2, 1., 3.):
            beta = r0*r0
            d = min((p-1)*2**(-p), (1-2**(1-p))*r0**(-2*(p-1)/p))
            inv = beta**(1-p)
            for i in range(100):
                c = 10.0**((i*7 % 15)-6)
                beta = solve_energy_sq(beta, c, p)
                inv += d*min(c, c**((p-1)/p))
                require(beta**(1-p)+1e-10 >= inv)
    print("variable-step cases:", 4*3*100, "passed")


def main():
    symbolic()
    exact_comparisons()
    feasible_domains()
    positive_curvature_comparison()
    gamma_witnesses()
    variable_step_check()
    integral_check()
    nonlinear_orbit(1.5, 0.25, "strict", 25000)
    nonlinear_orbit(2., 0., "zero", 25000)
    nonlinear_orbit(2., .5, "strict", 25000)
    nonlinear_orbit(2., .5, "critical", 2048)
    nonlinear_orbit(2., .5, "slow", 25000)
    nonlinear_orbit(2.5, .75, "strict", 25000)
    print("M2 PASS")


if __name__ == "__main__":
    main()

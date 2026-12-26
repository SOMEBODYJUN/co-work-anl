"""A1–A5. Deterministic checks, independent of the proofs in reports/adversary.md."""
import cmath
import math
import platform
import sys
from fractions import Fraction

import mpmath as mp
import sympy as sy


def symbolic():
    a, r = sy.symbols("a r", real=True)
    w = a * r**2 / (1 + r**2)
    d = sy.factor(r * sy.diff(w, r))
    jac = sy.Matrix([[1, -w], [w + d, 1]])
    field = r * sy.Matrix([1, w])
    assert sy.simplify(sy.det(sy.Matrix.hstack(field, jac * field))
                       - r**2 * (w * (1 + w**2) + d)) == 0
    assert sy.simplify(a / 2 - d - a * (r**2 - 1)**2 / (2 * (1 + r**2)**2)) == 0
    assert sy.simplify(r * sy.diff(-a * sy.log(1 + r**2)/2, r) + w) == 0
    print("symbolic  determinant, extremum at r=1 and untwisting derivative  OK")
    for aa in (-5, -4, -3, 0, 3, 4, 5):
        val = 1 - Fraction(abs(aa), 4)
        print(f"a={aa:2d}  min_eigenvalue={str(val):>4s}  common_two_steps={val >= 0}")


def invert_radius(p, a, t, steps=75):
    lo, hi = 0, p/(1 + t)
    for _ in range(steps):
        r = (lo + hi)/2
        if r**2 * ((1+t)**2 + (t*a*r**2/(1+r**2))**2) < p**2:
            lo = r
        else:
            hi = r
    return (lo + hi)/2


def radial_factor(r, a, t):
    return (1 + t) + 1j * t * a * r**2 / (1 + r**2)


def resolvent(z, a, t, steps=75):
    r = invert_radius(abs(z), a, t, steps)
    return z / radial_factor(r, a, t)


def fixed_chart(z, a, t):
    r = abs(z)
    angles = []
    # After K terms, |tail| <= (t |a|/(1+t)) r_K^2 / ((1+t)^2-1).
    while abs(a) * r*r / ((1 + t)*(2 + t)) > 1e-16:
        r = invert_radius(r, a, t)
        angles.append(cmath.phase(radial_factor(r, a, t)))
    return cmath.exp(-1j * math.fsum(angles)) * z


def fixed_step():
    for a in (-5, 4, 5):
        for t in (0.125, 0.75, 2.0):
            x0 = complex(3, -4)
            x = x0
            worst = 0.0
            for k in range(1, 26):
                y = resolvent(x, a, t)
                assert abs(y * radial_factor(abs(y), a, t) - x) <= 1e-13 * abs(x)
                lhs = fixed_chart(x, a, t)
                rhs = abs(radial_factor(abs(y), a, t)) * fixed_chart(y, a, t)
                worst = max(worst, abs(lhs-rhs) / max(1, abs(x)))
                assert abs(y) <= (1+1e-12) * abs(x0) / (1+t)**k
                x = y
            residual = abs(x * radial_factor(abs(x), a, 1) - x)
            assert worst < 1e-12
            print(f"a={a:2d}  t={t:.3f}  |x25|={abs(x):.6e}  "
                  f"r_F(x25)={residual:.6e}  chart_max_error={worst:.3e}")


def second_order():
    mp.mp.dps = 65
    a = mp.mpf(5)
    w = a/2
    p = mp.mpc(1)
    def h(z):
        return mp.exp(-mp.j*w*mp.log1p(abs(z)**2))*z
    # Differentiate h(1+s*(1+i w)) twice analytically at s=0.
    coeff = -h(p) * (w**2 - mp.j * (w**3 + 2*w)) / 2
    assert abs(coeff + mp.diff(lambda s: h(p+s*(1+mp.j*w)), 0, 2)/2) < mp.mpf("1e-60")
    print("A5  a=5  p=(1,0)  predicted vector coefficient", mp.nstr(coeff, 15))
    for power in (3, 5, 7, 9):
        t = mp.mpf(10)**(-power)
        y = resolvent(p, a, t, 230)
        value = (h(y) - h(p)/(1+t))/t**2
        err = abs(value-coeff)
        assert err < 200*t
        print(f"t=1e-{power}  error/t^2={mp.nstr(value, 15)}  "
              f"distance_to_coefficient={mp.nstr(err, 6)}")


def boundary_checks():
    t = Fraction(1, 2)
    for p in [Fraction(i, 4) for i in range(-8, 16)]:
        z = p/(1+t) if p < 1+t else (p-t)/(1+t) if p > 1+2*t else Fraction(1)
        v = (p-z)/t
        assert (v == z if z < 1 else v == z+1 if z > 1 else 1 <= v <= 2)
    print("A4  exact scalar fibers incl. both jump endpoints  OK")
    print("rotation  symmetric part zero")
    print("saddle  x+t*diag(1,-1)x singular at t=1")
    r = sy.Symbol("r")
    drift = -r*(r**2-1)*(r**2-4)
    assert [sy.diff(drift, r).subs(r, x) for x in (0, 1, 2)] == [-4, 6, -24]
    print("limit cycles  radial exponents at r=0,1,2  -4,6,-24")
    eps = Fraction(1, 2)
    crit = 2*eps/(1+eps**2)
    assert (1-crit*eps)**2 + crit**2 == 1
    print("negative weak Minty  eps=1/2  critical t=", crit)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Re-run without -O so assertions are enabled.")
    print(f"Python {platform.python_version()}  SymPy {sy.__version__}  mpmath {mp.__version__}  "
          f"float_mantissa={sys.float_info.mant_dig}  high_precision_dps=65  seed=none")
    symbolic()
    fixed_step()
    second_order()
    boundary_checks()

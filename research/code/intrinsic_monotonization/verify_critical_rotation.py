"""Exact radial equations for F(y)=-y+Jy at lambda=1, benchmarked in binary64.

Run with Python 3.10+ and no dependencies. Uses no random numbers.
The origin is fixed, start radius is one. Hyp is curvature -1 in normal
coordinates. Twist is the pullback of the Euclidean metric by
(r, theta) -> (r, theta - log(1+r*r)/2). For each input radius, an
inverse rotation recovers the point once its radius is known. This script
tests radii, not uniqueness or universality of the proved bounds.
"""

from math import asinh, cosh, hypot, isclose, sinh, sqrt
from platform import python_version


def hyperbolic_input(output_radius):
    """Return input radius D by formula (6), avoiding cosh(D)-1 cancellation."""
    t = output_radius
    if t == 0.0:
        return 0.0
    segment = hypot(t, sinh(t))
    half_square = sinh((segment - t) / 2.0) ** 2
    half_square += (1.0 - t / segment) * sinh(t) * sinh(segment) / 2.0
    return 2.0 * asinh(sqrt(half_square))


def hyperboloid_check(t):
    """Direct hyperboloid exp_y(w) spatial norm converted to radial distance.

    y=(cosh t,sinh t,0), w=-t*(sinh t,cosh t,0)+(0,0,sinh t).
    """
    if t == 0.0:
        return 0.0
    segment = hypot(t, sinh(t))
    scale = sinh(segment) / segment
    x1 = cosh(segment) * sinh(t) - scale * t * cosh(t)
    x2 = scale * sinh(t)
    return asinh(hypot(x1, x2))


def twist_input(output_radius):
    square = output_radius**2
    return output_radius * (1.0 + square / (1.0 + square))


def inverse_radius(input_radius, endpoint_radius):
    lower, upper = 0.0, input_radius
    for _ in range(60):
        mid = (lower + upper) / 2
        if endpoint_radius(mid) > input_radius:
            upper = mid
        else:
            lower = mid
    return (lower + upper) / 2


def main():
    print(f"Python {python_version()}, binary64, lambda=kappa=1, x0=(1,0)")
    print("     k    ordinary          hyp        twist    sqrt(k)*hyp  sqrt(k)*twist")
    hyp = twist = 1.0
    worst = 0.0
    for k in range(1, 4097):
        hyp_next = inverse_radius(hyp, hyperbolic_input)
        twist_next = inverse_radius(twist, twist_input)
        assert 0.0 < hyp_next < hyp and 0.0 < twist_next < twist
        worst = max(worst, abs(hyperboloid_check(hyp_next) - hyp),
                    abs(twist_input(twist_next) - twist))
        hyp, twist = hyp_next, twist_next
        if k in (1, 4, 16, 64, 256, 1024, 4096):
            print(f"{k:6d}  {1.0:10.7f}  {hyp:11.8f}  {twist:11.8f}  "
                  f"{sqrt(k)*hyp:13.8f}  {sqrt(k)*twist:13.8f}")
    print(f"predicted limits {sqrt(1.5):.8f}, {sqrt(0.5):.8f}")
    print(f"max absolute error of radial equations {worst:.3g}")
    assert worst < 5.0e-14
    assert isclose(sqrt(k)*hyp, sqrt(1.5), rel_tol=0.005)
    assert isclose(sqrt(k)*twist, sqrt(0.5), rel_tol=0.005)


if __name__ == "__main__":
    main()

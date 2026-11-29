"""Exact actual-overlap coefficients for the quartic and the even-order family."""

from math import comb, factorial

import sympy as sp


z, w, r, A, B, c = sp.symbols("z w r A B c")
ZERO = sp.Integer(0)
ONE = sp.Integer(1)


def multiply(left, right, order):
    return [sp.expand(sum(left[i] * right[j - i] for i in range(j + 1)))
            for j in range(order + 1)]


def inverse_linear(constant, linear, order):
    return [(-linear)**i / constant**(i + 1) for i in range(order + 1)]


def nonlinear_difference(h, order):
    """Coefficient of U^order in (H_f-H_g)/t, U=t^r and w=1."""
    inverse_f = inverse_linear(z**2, A, order)
    inverse_g = inverse_linear(ONE, B, order)
    numerator = [h.get(i, ZERO) for i in range(order + 1)]
    positive_power = numerator
    inverse_g_power = [ONE] + [ZERO] * order
    f = [z**2, A] + [ZERO] * (order - 1)
    difference = ZERO
    for ell in range(2, order + 1):
        positive_power = multiply(positive_power, numerator, order)
        inverse_g_power = multiply(inverse_g_power, inverse_g, order)
        term = multiply(multiply(positive_power, inverse_g_power, order),
                        inverse_f, order)
        for step in range(ell - 1):
            # (d/dt)(t^m U^j) = (m+r*j)t^(m-1) U^j.
            derivative = [(ell - step + r * j) * term[j]
                          for j in range(order + 1)]
            term = multiply(inverse_f, derivative, order)
        difference += multiply(f, term, order)[order] / factorial(ell)
    return sp.expand(difference)


def identical(left, right):
    assert sp.cancel(left - right) == 0, (left, right)


def stationary_table():
    h = {1: z, 2: c}
    identical(nonlinear_difference(h, 2), r + 1)
    third = nonlinear_difference(h, 3)
    third_expected = (3*r + 2)/2 * (-A/z**2 + (r + 2*c + 1)/z - B)
    identical(third, third_expected)
    h[2] = -(r + 1)/2
    h[3] = (3*r + 2)*B/2
    fourth = nonlinear_difference(h, 4)
    first = -A*(2*r + 1)*(4*r + 3)/3
    middle = (2*r + 1)*(12*A*B - 5*r**2 - 8*r - 3)/12
    last = B*(2*r + 1)*(4*r + 3)/3
    expected = ((2*r + 1)*A**2/z**4 + first/z**3 + middle/z**2
                + last/z + (2*r + 1)*B**2)
    identical(fourth, expected)
    quartic = [sp.factor(v.subs(r, 3)) for v in (first, middle, last)]
    for lhs, rhs in zip(quartic, (-35*A, 7*(A*B - 6), 35*B)):
        identical(lhs, rhs)
    identical(5*r**2 + 8*r + 3, (r+1)*(5*r+3))
    print("stationary, n=3 forbidden:", sp.factor(third.coeff(z, -1)))
    print("stationary, n=4 forbidden:", first, middle, last)
    print("quartic, order 13:", *quartic)
    return h, fourth


def composition_reverse(h, r_value, a_value, b_value, order=4):
    """Independently solve a(s)-H_g(s)/G(s)=a(t) by direct composition."""
    u = sp.Symbol("u")
    f = sp.Integer(a_value)
    g = sp.Integer(b_value)
    # Use z=2 at w=1 for this independent numeric comparison.
    first = sp.Integer(4)
    h = {j: sp.sympify(v).subs({z: 2, r: r_value, A: f, B: g})
         for j, v in h.items()}

    def trunc(expr, n):
        polynomial = sp.Poly(expr, u)
        return sum(polynomial.nth(i)*u**i for i in range(n + 1))

    def power(v, exponent, n):
        result = ONE
        for _ in range(exponent):
            result = trunc(result*v, n)
        return result

    def reverse_x(v, n):
        a = first*v + f*u*power(v, r_value + 1, n)/(r_value + 1)
        hg = sum(vj*u**j*power(v, 1 + r_value*j, n)
                 for j, vj in h.items() if j <= n)
        g_tail = trunc(g*u*power(v, r_value, n), n)
        inverse = sum((-1)**j*power(g_tail, j, n) for j in range(n + 1))
        return trunc(a - hg*inverse, n)

    v = ONE
    for n in range(1, order + 1):
        target = first + f*u/(r_value + 1)
        defect = (reverse_x(v, n) - target).expand().coeff(u, n)
        v -= defect*u**n/first
    assert trunc(reverse_x(v, order) - first - f*u/(r_value + 1), order) == 0
    y_difference = v - 1 + g*u*(power(v, r_value + 1, order)-1)/(r_value+1)
    return trunc((first + f*u)*y_difference, order).coeff(u, order)


def direct_checks(h, fourth):
    for rr, aa, bb in ((3, 2, -1), (3, -1, 3), (5, 2, 4), (9, -2, 3)):
        lhs = composition_reverse(h, rr, aa, bb)
        rhs = fourth.subs({r: rr, A: aa, B: bb, z: 2})
        identical(lhs, rhs)
    print("reverse defining equation checked by direct composition for four cases")


def flat_example():
    # Invert t=s(1-u+(r+1)u^2/2), u=s^r, via scalar Lagrange inversion.
    u = sp.Symbol("u")
    c0 = (r + 1)/2
    coefficients = []
    for n in range(1, 5):
        exponent = -(1 + n*r)
        series = sum(sp.prod(exponent - i for i in range(j))/factorial(j)
                     * (-u + c0*u**2)**j for j in range(n + 1))
        coefficient = sp.expand(series).coeff(u, n)/(1+n*r)
        coefficients.append(sp.factor(coefficient))
    for lhs, rhs in zip(coefficients, (1, c0, 0, -(2*r+1)*(r+1)*(5*r+3)/12)):
        identical(lhs, rhs)
    print("flat inverse, n=1..4:", *coefficients)


def moving_pole():
    Z, W = sp.symbols("Z W")
    L, L1, L2, v, v1, u, u1 = sp.symbols("L L1 L2 v v1 u u1")

    def derivative(expr):
        return sp.expand(v*sp.diff(expr, Z) + u*sp.diff(expr, W)
                         + L1*sp.diff(expr, L) + L2*sp.diff(expr, L1)
                         + v1*sp.diff(expr, v) + u1*sp.diff(expr, u))

    h = L*Z*W
    f, g = Z**2, W**2
    identical(derivative(h**2 / (f*g))/2, L*L1)
    third = derivative(derivative(h**3/(g**2*f))/f)/6
    fourth_order_poles = []
    for term in sp.Add.make_args(third.expand()):
        powers = term.as_powers_dict()
        i, j = powers.get(Z, 0), powers.get(W, 0)
        if i < 0 and j < 0 and i + j == -4:
            fourth_order_poles.append(term)
    identical(sum(fourth_order_poles),
              L**3*(-v**2/(Z**3*W) + u**2/(Z*W**3))/3)
    print("moving-center double poles:", sp.factor(sum(fourth_order_poles)))


def odd_moment_layers():
    Z, W, H, C, E = sp.symbols("Z W H C E")
    f1, g1, f2, g2 = sp.symbols("f1 g1 f2 g2")
    L = sp.Symbol("L")
    # Omit the common leading lambda^delta.  Use genuine inverse polynomials.
    h = [L*Z*W, C, E]
    invf = [Z**-2, -f1/Z**4, f1**2/Z**6 - f2/Z**4]
    invg = [W**-2, -g1/W**4, g1**2/W**6 - g2/W**4]
    squared = multiply(multiply(multiply(h, h, 2), invf, 2), invg, 2)
    cubed = multiply(multiply(squared, h, 2), invg, 2)
    identical(squared[1], 2*L*C/(Z*W) - L**2*(f1/Z**2 + g1/W**2))
    identical(cubed[1], 3*L**2*C/W**2 - L**3*f1/(Z*W)
              - 2*L**3*Z*g1/W**3)
    rhs = ((C**2 + 2*H*E)/(Z**2*W**2)
           - 2*H*C/(Z**2*W**2)*(f1/Z**2 + g1/W**2)
           + L**2*(f1**2/Z**4 + g1**2/W**4 + f1*g1/(Z**2*W**2)
                   - f2/Z**2 - g2/W**2))
    identical(squared[2], rhs.subs(H, L*Z*W))
    print("odd moving center: square/cube moment layers and quadratic correction verified")


def odd_finite_bound():
    d = sp.Symbol("d", integer=True, positive=True)
    fiber_degree = 3*(d-1)
    weight = d*fiber_degree
    count = (fiber_degree+1)*(fiber_degree+2)*(d*fiber_degree+3)/6
    identical(count-(weight+1)*(weight+2)/2, d*(d-1))
    d = 5
    fiber_degree = 3*(d-1)
    weight = d*fiber_degree
    monomials = sum((i+1)*(weight-d*i+1) for i in range(fiber_degree+1))
    sections = comb(weight+2, 2)
    contact = 2*fiber_degree**2+2
    equation_degree = fiber_degree*(contact+1)
    affine_variables = 2*(d+1)
    original_order = ((d-1)//2)*weight*(equation_degree**affine_variables+1)
    assert (weight, fiber_degree, monomials, sections) == (60, 12, 1911, 1891)
    assert (contact, equation_degree, affine_variables) == (290, 3492, 12)
    assert original_order == 394522763409335274022887000979223540473528440
    print("quintic quotient: weight 60, 1911 > 1891, contact 290, degree 3492")
    print("quintic original order:", original_order)


def finite_indices():
    s = sp.symbols("s", positive=True, integer=True)
    k = 2*s + 2
    balanced_r = k - 1
    identical(5*k + 10*s - 4, 10*k - 14)
    identical(3*k + 2*s - 2, 4*k - 4)
    identical(4*balanced_r + 1, 4*k - 3)
    assert all(5*(n-1) < 4*n for n in range(1, 5))
    print("quartic finite orders: translated 12; stationary 13; unrestricted 26")


if __name__ == "__main__":
    stationary_h, stationary_fourth = stationary_table()
    direct_checks(stationary_h, stationary_fourth)
    flat_example()
    moving_pole()
    odd_moment_layers()
    finite_indices()
    odd_finite_bound()

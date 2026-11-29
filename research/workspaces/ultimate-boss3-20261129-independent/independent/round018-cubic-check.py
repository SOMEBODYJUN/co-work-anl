"""Exact finite checks for the two curved charts and the degree bounds in round 018."""

from fractions import Fraction

import sympy as sp


z, w, T = sp.symbols("z w T")
f, g = z**2, w**2


def forbidden(expression):
    """Project a Laurent polynomial to the two-negative Cech monomials."""
    terms = sp.Add.make_args(sp.expand(expression))
    return sp.Add(*(term for term in terms
                    if term.as_powers_dict().get(z, 0) < 0
                    and term.as_powers_dict().get(w, 0) < 0))


def multiply(left, right, order):
    product = [sp.Integer(0)] * (order + 1)
    for j, coefficient in enumerate(left):
        if coefficient:
            for k, other in enumerate(right[:order + 1 - j]):
                if other:
                    product[j + k] += coefficient * other
    return [sp.expand(value) for value in product]


def compose(outer, inner, order):
    result = [sp.Integer(0)] * (order + 1)
    for coefficient in reversed(outer[:order + 1]):
        result = multiply(result, inner, order)
        result[0] += coefficient
    return result


def reverse_pair(alpha, gamma, order=8):
    """Solve a(s)-H_g(s)/G(s)=a(t), then compute F(t)(c(s)-c(t))."""
    f0, g0 = f, g
    alpha, gamma = sp.Integer(alpha), sp.Integer(gamma)
    a = [0, f0, alpha / 2] + [0] * (order - 2)
    c = [0, g0, gamma / 2] + [0] * (order - 2)
    hg = [sp.Integer(0)] * (order + 1)
    hg[3], hg[5], hg[6] = z*w, -sp.Rational(3, 2), 7*gamma/(2*g0)
    reciprocal_g = [(-gamma)**j / g0**(j+1) for j in range(order + 1)]
    correction = multiply(hg, reciprocal_g, order)
    rhs = [sp.expand(base - term) for base, term in zip(a, correction)]
    s = [sp.Integer(0)] * (order + 1)
    s[1] = 1
    for j in range(2, order + 1):
        s[j] = sp.expand((a[j] - compose(rhs, s, j)[j]) / f0)
    assert all(sp.expand(v - v0) == 0 for v, v0 in zip(compose(rhs, s, order), a))
    difference = [sp.expand(v - v0) for v, v0 in zip(compose(c, s, order), c)]
    hf = multiply([f0, alpha], difference, order)
    assert s[2] == 0 and s[3] == 1 / (z*w)
    assert hf[3] == hg[3] == z*w
    return hf, hg


def check_moments():
    alpha, gamma, mu, kappa = sp.symbols("alpha gamma mu kappa")
    common = mu*z*w + kappa*T
    inv_f = sum((-alpha)**j * T**j / f**(j+1) for j in range(3))
    inv_g = sum((-gamma)**j * T**j / g**(j+1) for j in range(3))
    square = sp.expand(common**2 * inv_f * inv_g)
    assert sp.expand(forbidden(square.coeff(T, 1)) - 2*mu*kappa/(z*w)) == 0
    assert forbidden(square.subs(kappa, 0).coeff(T, 2)) == alpha*gamma*mu**2/(z**2*w**2)
    cube = sp.expand((mu*z*w)**3 * inv_f / g**2)
    assert forbidden(cube.coeff(T, 1)) == -alpha*mu**3/(z*w)


def check_curved_examples():
    both, _ = reverse_pair(1, 1)
    assert all(not sp.denom(sp.cancel(coefficient)).has(w) for coefficient in both[:7])
    assert forbidden(both[7]) == 4/(z**2*w**2)

    one, _ = reverse_pair(1, 0)
    assert all(not sp.denom(sp.cancel(coefficient)).has(w) for coefficient in one[:8])
    assert forbidden(one[8]) != 0

    scalar = [0, 1, 0, 1, 0, sp.Rational(3, 2), 0, 0, 0, 0]
    inverse = [0, 1] + [0] * 8
    for j in range(2, 10):
        inverse[j] = -compose(scalar, inverse, j)[j]
    assert all(coefficient == 0 for coefficient in inverse[6:9])
    assert inverse[9] == -sp.Rational(65, 4)
    assert compose(inverse, scalar, 9) == [0, 1] + [0] * 8
    print("both nonzero, order 7:", forbidden(both[7]))
    print("one nonzero, order 8 for the specified seventh:", forbidden(one[8]))
    print("flat example, ninth scalar inverse coefficient:", inverse[9])


def check_degree_bound():
    def weighted(d):
        return sum((i+1)*(d-3*i+1) for i in range(d//3+1))

    def section_bound(d):
        return (d+1)*(d+2)//2

    assert all(weighted(d) <= section_bound(d) for d in range(18))
    assert (weighted(18), section_bound(18)) == (196, 190)
    max_fiber_degree = 18//3
    separation = 2*max_fiber_degree**2
    contact = separation + 2
    max_equation_degree = max_fiber_degree*(contact + 1)
    exponent = max_equation_degree**8
    universal_order = 18*(exponent + 1)
    assert Fraction(universal_order + 1, 18) > exponent + 1
    assert (separation, contact, max_equation_degree) == (72, 74, 450)
    assert universal_order == 30267225703125000000018
    print("weight 18:", weighted(18), ">", section_bound(18))
    print("Noether exponent upper bound:", exponent)
    print("uniform actual order upper bound:", universal_order)


def check_moving_conics():
    u, v, c, a, b, mu = sp.symbols("u v c a b mu")
    first = z**2 + 2*u*z + u**2
    second = w**2 + 2*v*w + v**2
    charge = mu*(z+u)*(w+v)
    assert sp.expand(charge**5 - mu**4*charge*first**2*second**2) == 0

    translated_power = sp.Poly((c + a*z + b*w + mu*z*w)**5, z, w)
    assert translated_power.coeff_monomial(1) == c**5
    assert translated_power.coeff_monomial(z**5).subs(c, 0) == a**5
    assert translated_power.coeff_monomial(w**5).subs(c, 0) == b**5
    assert all(5*(length-1) < 4*length for length in range(1, 5))
    assert 5*4+6 == 26
    print("higher moving-conic test: translated charge passes; k=4 bound 26")


if __name__ == "__main__":
    check_moments()
    check_curved_examples()
    check_degree_bound()
    check_moving_conics()

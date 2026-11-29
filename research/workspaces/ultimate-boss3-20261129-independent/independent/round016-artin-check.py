"""Exact coefficient certificate for a quadratic charge on (z^2,w^3).

A Laurent coefficient is a polynomial in EVERY relevant common regular jet.
A weight truncation deletes only terms that cannot contribute to the targets.
Requires SymPy. Run directly with python.
"""
from collections import Counter, defaultdict
from math import factorial
import sympy as sp


def partitions(total, largest):
    if total == 0:
        yield ()
    for part in range(1, min(total, largest) + 1):
        for rest in partitions(total - part, part):
            yield (part,) + rest


def inverse_scalar(order, terms):
    count = len(terms)
    denominator = order * factorial(order - 1)
    for repetitions in Counter(terms).values():
        denominator *= factorial(repetitions)
    return -(-1)**count * sp.Rational(factorial(order + count - 1), denominator)


def floor_weight(order):
    return 18 - 6 * order


def multiply(left, right, cutoff):
    product = defaultdict(int)
    for (a, b), coefficient in left.items():
        for (i, j), other in right.items():
            if 3*(a+i) + 2*(b+j) <= cutoff:
                product[a+i, b+j] += coefficient * other
    return product


def regular(prefix, lower, upper, substitutions):
    result = {}
    for i in range(upper // 3 + 1):
        for j in range((upper - 3*i) // 2 + 1):
            if 3*i + 2*j >= lower:
                name = f'{prefix}{i}{j}'
                value = substitutions.get(name, sp.Symbol(name))
                if value:
                    result[i, j] = value
    return result


def compute(gap, through, **values):
    values['b12'] = 1
    charts = {2: regular('b', 6, 6+gap, values)}
    forbidden = {}
    for order in range(3, through+1):
        mismatch = defaultdict(int)
        for parts in partitions(order-1, order-2):
            term = {(0, 0): inverse_scalar(order, parts)}
            weight = 0
            for part in parts:
                weight += floor_weight(part+1)
                term = multiply(term, charts[part+1], weight+gap)
            power = 1-len(parts)
            for (i, j), v in term.items():
                mismatch[i+2*power, j+3*power] += v
        common_name = 'c' if order == 3 else f'k{order}_'
        f_chart = regular(common_name, 0, floor_weight(order)+gap, values)
        for (i, j), v in mismatch.items():
            if i < 0 and j < 0:
                forbidden[order, i, j] = sp.expand(v)
            elif i < 0:
                f_chart[i, j] = -sp.expand(v)
        charts[order] = f_chart
    return forbidden


def equal(left, right):
    assert sp.expand(left - right) == 0


def check():
    alpha, gamma, c0 = sp.symbols('b20 b03 c00')
    low = compute(2, 5)
    equal(low[4,-1,-1], 5*(2*alpha*gamma-c0))
    equal(low[5,-2,-2].subs(c0,2*alpha*gamma), 12*alpha*gamma)

    c, w4 = sp.symbols('c01 b04')
    left = compute(3, 6, b20=1, b03=0, c00=0)
    equal(left[5,-1,-3], -2*(12*w4-6*c+13))
    equal(left[6,-1,-6], 56*(4*w4-2*c+5))
    equal(left[5,-1,-3]/(-2) - 3*left[6,-1,-6]/56, -2)

    pure_leading = compute(5, 6, b20=0, b03=0, c00=0)
    equal(pure_leading[5,-2,-1], 16-9*c-3*c*c)
    equal(pure_leading[6,-3,-2], -7*(c*c-13*c+14))
    assert sp.resultant(3*c*c+9*c-16, c*c-13*c+14, c) == -572

    right = compute(6, 6, b20=0, b03=1, c00=0)
    b, d, k, u, v = sp.symbols('b21 b30 c10 u v')
    equations = [right[5,-2,-1], right[5,-1,-2],
                 right[6,-4,-1]/(-7), right[6,-3,-2]/(-7)]
    forms = [12*b-3*u*u-9*u-12*v+16, 12*b*u-26*b+12*d-6*u*v+21*v,
             -4*b+u*u+11*u+4*v-10,
             -4*b*u+10*b-4*d+u*u+2*u*v-13*u-11*v+14]
    for left_form, right_form in zip(equations, forms):
        equal(left_form.subs({c: u+2*b, k: v+2*d}), right_form)
    equal(forms[0]+3*forms[2], 24*u-14)
    equal(forms[1]+3*forms[3]+forms[2], 4*u*u-28*u-8*v+32)
    sol = {b: sp.Rational(253,192), c: sp.Rational(103,32),
           d: -sp.Rational(3517,3456), k: sp.Rational(161,1728)}
    for eq in equations:
        equal(eq.subs(sol), 0)
    equal(right[6,-2,-3].subs(sol), sp.Rational(6321,1024))

    # Check each reversion polynomial independently by ordinary composition
    # in both orders, including a deliberate mismatch in exactly the last jet.
    t = sp.Symbol('t')
    for order in range(3, 7):
        coefficients = [sp.Integer((i+1)*(-1)**i) for i in range(order+1)]
        inverse = [sp.Integer(0), sp.Integer(1)]
        for j in range(2, order+1):
            diff = sum(inverse_scalar(j, ps) *
                       sp.prod(coefficients[h+1] for h in ps)
                       for ps in partitions(j-1, j-2))
            inverse.append(-coefficients[j] - diff)
        inverse[order] += 11
        forward = t + sum(coefficients[j]*t**j for j in range(2,order+1))
        backward = sum(inverse[j]*t**j for j in range(1,order+1))
        def compose_truncated(outer, inner):
            answer = sp.Poly(0,t)
            modulus = sp.Poly(t**(order+1),t)
            for value in sp.Poly(outer,t).all_coeffs():
                answer = (answer*sp.Poly(inner,t)+value).rem(modulus)
            return answer.as_expr()
        for lhs, rhs in [(forward,backward), (backward,forward)]:
            equal(compose_truncated(lhs,rhs), t+11*t**order)
    print('Fourth, fifth and sixth Laurent coefficients verified for all branches.')
    print('Exceptional normalized branch, sixth coefficient = 6321/1024.')
    print('Two chart compositions agree to the first mismatch through degree six.')


if __name__ == '__main__':
    check()

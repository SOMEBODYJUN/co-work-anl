"""Check the concrete computations used in CA07's recovery notes."""
from fractions import Fraction
from itertools import product

import sympy as sp

T, x, y, t, c = sp.symbols('T x y t c')
parametrization = {x: t**2, y: t**3}
assert (y**2 - x**3).subs(parametrization) == 0
assert (y**2 - x**2).subs(parametrization) == t**6 - t**4
print('Cusp substitution: 0 for x^3; t^6 - t^4 for x^2.')

D = sp.Matrix([[c, 1], [1, 1]])
characteristic = (T * sp.eye(2) - D).det().expand()
assert (characteristic - (T**2 - (c + 1) * T + c - 1)).expand() == 0
assert characteristic.subs(c, 0) == T**2 - T - 1
print('Characteristic polynomial:', characteristic, '; at c=0:', characteristic.subs(c, 0))

assert sp.rem(x**3, x**2, x) == 0
assert sp.degree(x**3 - x**3 * x**2, x) == 5
print('Dividing x^3 by x^2 gives remainder 0; using x^3 as quotient gives degree 5.')

sample_size = 0
for degree in range(1, 7):
    for coefficients in product(range(-1, 2), repeat=degree):
        value = Fraction(1, 2)**degree + sum(
            Fraction(a) * Fraction(1, 2)**k for k, a in enumerate(coefficients)
        )
        scaled = value * 2**degree
        assert scaled.denominator == 1 and scaled.numerator % 2 == 1
        sample_size += 1
print(f'Parity sample: {sample_size} monic integer polynomials tested at 1/2.')

C = sp.Matrix([[T - 1, 2], [3, T + 2]])
difference = C.adjugate() * C - C.det() * sp.eye(2)
assert difference.applyfunc(sp.expand) == sp.zeros(2)
print('Adjugate identity checked for a concrete polynomial matrix.')

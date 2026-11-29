"""Exact coefficient checks accompanying the independent round 020 manuscript."""

from math import factorial
import sympy as s


Z, W, T = s.symbols("Z W T", nonzero=True)
f, g, u, v, A, B, E = s.symbols("f g u v A B E")
V, U, L = s.symbols("V U L")
X, Y, eta = s.symbols("X Y eta")


def coefficient(expr, z_power, w_power):
    return s.expand(expr).coeff(Z, z_power).coeff(W, w_power)


def inverse_coeffs(terms, precision):
    """Reciprocal of a scalar series with constant one."""
    result = [s.Integer(1)]
    for i in range(1, precision + 1):
        result.append(-sum(terms[j] * result[i - j] for j in range(1, i + 1)))
    return result


def product(left, right, precision):
    return [
        sum(left[j] * right[i - j] for j in range(i + 1))
        for i in range(precision + 1)
    ]


def series_power(terms, exponent, precision):
    if exponent < 0:
        terms = inverse_coeffs(terms, precision)
        exponent = -exponent
    result = [s.Integer(1)] + [s.Integer(0)] * precision
    for _ in range(exponent):
        result = product(result, terms, precision)
    return result


def moment_rows():
    normalized_f = [1, f * W / Z**2, A / Z**2]
    normalized_g = [1, g * Z / W**2, B / W**2]
    normalized_p = [1, u / W + v / Z, E / (Z * W)]
    expected = {
        (5, 1): f**2,
        (5, 4): g**2,
        (3, 1): -A - 3 * f * u + 3 * v**2,
        (5, 2): -2 * A - 10 * f * u + 10 * v**2,
        (3, 2): -B - 3 * g * v + 3 * u**2,
        (5, 3): -2 * B - 10 * g * v + 10 * u**2,
        (2, 1): 2 * E + f * g + 2 * u * v,
    }
    for (q, a), answer in expected.items():
        row = product(series_power(normalized_p, q, 2),
                      series_power(normalized_f, -a, 2), 2)
        row = product(row, series_power(normalized_g, a - q, 2), 2)
        residue = coefficient(Z**(q - 2*a) * W**(2*a - q) * row[2], -1, -1)
        assert s.expand(residue - answer) == 0
        print(f"moment ({q},{a}): {residue}")
    axis = {f: 0, g: 0}
    assert s.expand((expected[5, 2] - 2 * expected[3, 1]).subs(axis)) == 4*v**2
    assert s.expand((expected[5, 3] - 2 * expected[3, 2]).subs(axis)) == 4*u**2


def check_shears():
    for q in (2, 3, 5):
        multiplier = sum(X**(q-2-j) * (-eta*Y)**j for j in range(q-1))
        assert s.expand((X + eta*Y)*multiplier + (-eta*Y)**(q-1) - X**(q-1)) == 0
    print("sheared denominator determinant identities: q=2,3,5")


def signed_quadratic():
    a1, a2, a3, b1, b2, b3, c1, c2, c3 = s.symbols("a1 a2 a3 b1 b2 b3 c1 c2 c3")
    pos = [1, c1, c2, c3]
    actual = product(series_power(pos, 2, 3), inverse_coeffs([1, a1, a2, a3], 3), 3)
    actual = product(actual, inverse_coeffs([1, b1, b2, b3], 3), 3)
    d2 = a1**2 + a1*b1 + b1**2 - a2 - b2
    d3 = (2*a1*a2 + 2*b1*b2 + a1*b2 + a2*b1 - a3 - b3
          - a1**3 - a1**2*b1 - a1*b1**2 - b1**3)
    explicit = [
        1,
        2*c1 - a1 - b1,
        2*c2 + c1**2 - 2*c1*(a1 + b1) + d2,
        2*c3 + 2*c1*c2 - (2*c2 + c1**2)*(a1+b1) + 2*c1*d2 + d3,
    ]
    assert all(s.expand(x-y) == 0 for x, y in zip(actual, explicit))
    # On the degree -3 transverse face, third-order regular numerators have
    # loss at most two. Only the following first/second-order terms can attain it.
    top = explicit[3].subs({
        a1: f*W/Z**2, b1: g*Z/W**2, c1: u/W+v/Z,
        a2: A/Z**2, b2: B/W**2, c2: E/(Z*W), a3: 0, b3: 0, c3: 0,
    })
    k21 = -2*A*u + B*f + 2*E*v + 2*f*g*v - f*u**2
    k12 = A*g - 2*B*v + 2*E*u + 2*f*g*u - g*v**2
    assert s.expand(coefficient(top, -2, -1)-k21) == 0
    assert s.expand(coefficient(top, -1, -2)-k12) == 0
    # Independent extraction after taking the actual transverse derivative.
    derivative = (V*s.diff(top, Z) + U*s.diff(top, W))/2
    targets = [(-3, -1, -V*k21), (-2, -2, -(U*k21 + V*k12)/2),
               (-1, -3, -U*k12)]
    for ez, ew, target in targets:
        assert s.expand(coefficient(derivative, ez, ew)-target) == 0
    assert k21.xreplace({A: B, B: A, f: g, g: f, u: v, v: u}) == k12
    print("complete quadratic inverse: scaling terms 0,1,2,3 verified")
    print(f"quadratic raw transverse (-2,-1): {k21}")
    print(f"quadratic raw transverse (-1,-2): {k12}")


def cubic_and_balance():
    def transverse(expr):
        return V*s.diff(expr, Z) + U*s.diff(expr, W)

    cubic = transverse(transverse(L**3 * Z/W) / Z**2) / factorial(3)
    target = L**3 * (-V**2/(Z**3*W) + U**2/(Z*W**3)) / 3
    assert s.cancel(cubic - target) == 0
    assert s.cancel(target.xreplace({Z: W, W: Z, V: U, U: V, L: -L})-target) == 0
    print("stationarity residues: -L^3*V^2/3, 0, L^3*U^2/3 (both orientations)")
    r = 5
    old_A, old_B = s.symbols("alpha beta")
    terms = [
        -s.Rational((2*r+1)*(4*r+3), 3)*old_A,
        s.Rational(2*r+1, 12)*(12*old_A*old_B-5*r*r-8*r-3),
        s.Rational((2*r+1)*(4*r+3), 3)*old_B,
    ]
    assert terms[1].subs({old_A: 0, old_B: 0}) == -154
    print("k=6 stationary degree 21: " + ", ".join(str(term) for term in terms))
    assert [5*6 + 5*twice_h - 4 for twice_h in range(1, 5)] == [31, 36, 41, 46]
    print("k=6 primary actual indices: 31,36,41,46; slope-one mixed T-powers: 34 and 18")


if __name__ == "__main__":
    check_shears()
    moment_rows()
    signed_quadratic()
    cubic_and_balance()

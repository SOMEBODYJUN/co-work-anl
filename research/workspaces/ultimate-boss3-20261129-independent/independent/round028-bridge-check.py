"""Exact finite replays for the integral lattice and the actual local charts.

The universal length estimate and the global degree contradiction are proved
in round028.md. Only the Python standard library is used here.
"""

from collections import defaultdict
from fractions import Fraction
from math import comb, factorial


def clean(polynomial):
    return {key: value for key, value in polynomial.items() if value}


def term(x=0, y=0, coefficient=1):
    return {(x, y): coefficient} if coefficient else {}


def add(*polynomials):
    result = defaultdict(int)
    for polynomial in polynomials:
        for key, value in polynomial.items():
            result[key] += value
    return clean(result)


def scale(polynomial, factor):
    return clean({key: value * factor for key, value in polynomial.items()})


def mul(left, right):
    result = defaultdict(int)
    for (x, y), a in left.items():
        for (u, v), b in right.items():
            result[x + u, y + v] += a * b
    return clean(result)


def powers(polynomial, degree):
    result = [term()]
    for _ in range(degree):
        result.append(mul(result[-1], polynomial))
    return result


def cech(polynomial):
    return {key: value for key, value in polynomial.items()
            if key[0] < 0 and key[1] < 0}


def rank(columns):
    basis = {}
    for column in columns:
        vector = {k: Fraction(v) for k, v in column.items()}
        while vector:
            pivot = min(vector)
            coefficient = vector[pivot]
            if pivot not in basis:
                basis[pivot] = scale(vector, 1 / coefficient)
                break
            vector = add(vector, scale(basis[pivot], -coefficient))
    return len(basis)


def reduce_at(polynomial, modulus, width, cutoff):
    # modulus is monic in y of degree width. Work modulo x**cutoff.
    tail = {k: -v for k, v in modulus.items() if k != (0, width)}
    assert modulus[0, width] == 1 and all(y < width for _, y in tail)
    current = clean({k: v for k, v in polynomial.items() if k[0] < cutoff})
    for j in range(max((y for _, y in current), default=0), width - 1, -1):
        for x, y in [k for k in current if k[1] == j]:
            coefficient = current.pop((x, y))
            for (a, b), value in tail.items():
                if x + a < cutoff:
                    k = (x + a, y - width + b)
                    current[k] = current.get(k, 0) + coefficient * value
    return clean(current)


def both(first, second):
    return {(block, x, y): v for block, part in enumerate((first, second))
            for (x, y), v in part.items()}


def check_lattice_index(m, d, g, b):
    # Direct images in B/f**2 + D/f**2. Integral solutions of
    # 2*b*u-f*vbar=0 modulo f**3 project onto exactly the image of L:
    # an error divisible by f**3 can be removed by changing v by f**2.
    # An integral pair in f**2 times both components already lies in M0:
    # subtract a multiple of f*S1, then use fD intersect gD=fgD.
    f = term(d, 0)
    g2 = mul(g, g)
    phi_all, phi_high, initial, charge = [], [], [], []
    for block, width in ((0, m), (1, 2 * m)):
        for x in range(3 * d):
            for y in range(width):
                a = term(x, y)
                column = reduce_at(mul(a, scale(b, 2) if block == 0
                                       else scale(f, -1)), g, m, 3 * d)
                phi_all.append(column)
                if x >= 2 * d:
                    phi_high.append(column)
                if block == 0 and x < d:
                    charge.append(reduce_at(mul(a, b), g, m, d))
                if block == 1 and x < 2 * d:
                    first = reduce_at(mul(a, f), g, m, 2 * d)
                    second = reduce_at(mul(a, scale(b, 2)), g2, 2 * m, 2 * d)
                    companion = reduce_at(mul(a, mul(g, f)), g2, 2 * m, 2 * d)
                    initial.extend((both(first, second), both({}, companion)))
    n = m * d
    image_l = 6 * n - rank(phi_all) + rank(phi_high)
    actual = image_l - rank(initial)
    assert actual == 2 * (n - rank(charge))
    return actual


def check_indices():
    count = 0
    indices = []
    for m, d in ((2, 3), (3, 2), (3, 4), (4, 3)):
        for tail in ({}, add(term(3, 0), term(1, 1, -1))):
            g = add(term(0, m), tail)
            for b in ({}, add(term(1, 0), term(0, 1)),
                      add(term(2, 1), term(1, 2, -1), term(0, m - 1)),
                      add(term(d, 0), g), term(d - 1, m - 1)):
                indices.append(check_lattice_index(m, d, g, b))
                count += 1
    print(f"Integral lattice: {count} direct finite-quotient indices over Q "
          f"equal 2(N-tau), with observed colengths {min(indices)}..{max(indices)}.")


def universal_inverse():
    # Invert w=t+lambda*t**2+gamma*t**3 over Z[lambda,gamma]
    # by coefficient comparison in the original coordinate change.
    inv, squares = [{}, term()], [{}, {}]
    for n in range(2, 12):
        square = add(*(mul(inv[j], inv[n - j]) for j in range(1, n)))
        squares.append(square)
        cube = add(*(mul(inv[j], squares[n - j]) for j in range(1, n)))
        inv.append(scale(add(mul(term(1, 0), square),
                             mul(term(0, 1), cube)), -1))
    assert inv[3] == {(2, 0): 2, (0, 1): -1}
    assert inv[11][10, 0] == 16796 and inv[11][8, 1] == -75582
    return inv


def evaluate(sequence, linear, cubic):
    linear_powers = powers(linear, 10)
    cubic_powers = powers(cubic, 5)
    return [add(*(scale(mul(linear_powers[a], cubic_powers[b]), value)
                  for (a, b), value in coefficient.items()))
            for coefficient in sequence]


def check_decorated(sequence):
    rows = cubic_controls = shift_controls = 0
    for r, d, regular, normal in ((1, 2, 2, -1), (2, 3, -1, 2),
                                  (2, 9, 3, 1), (3, 4, -2, -2)):
        # On D(x): U=f*t, V=g*t+a*t**2+c*t**3.
        f, g = term(9 * r), term(0, d)
        regular_part = scale(add(term(), term(1)), regular)
        normal_part = scale(mul(g, add(term(-r), term(1))), normal)
        a = add(term(-r), regular_part, normal_part)
        c = add(term(-2 * r, 0, -2), term(-r, 1))
        z = scale(a, -1)
        no_normal = scale(add(term(-r), regular_part), -1)
        b, c3 = mul(f, z), scale(mul(f, c), -1)
        reverted = evaluate(sequence, mul(a, term(0, -d)), mul(c, term(0, -d)))
        for j in range(1, 11):
            assert all(x >= 0 for x, y in mul(f, reverted[j]))
        c3g = mul(mul(f, g), reverted[3])
        f2 = add(mul(g, c3), scale(mul(f, mul(z, z)), 2))
        assert f2 == mul(g, c3g)
        assert all(min(x, y) >= 0 for x, y in f2)
        power = powers(z, 10)
        wrong_power = powers(no_normal, 10)
        previous = scale(b, 2)
        for i in range(2, 11):
            full_row = add(scale(mul(f, power[i]), 2),
                           scale(mul(mul(g, c3), power[i - 2]), i - 1))
            shifted = add(mul(z, previous), mul(mul(g, c3), power[i - 2]))
            assert full_row == shifted
            previous = full_row
            if i < 3:
                continue
            scalar = Fraction(factorial(2 * i - 1),
                              (i - 1) * factorial(i + 1) * factorial(i - 2))
            predicted = cech(scale(mul(term(0, -2 * d), full_row), scalar))
            measured = cech(mul(term(9 * r, (i - 2) * d), reverted[i + 1]))
            assert predicted == measured
            rows += 1
            if i == 10:
                wrong_cubic = cech(scale(mul(term(9 * r, -2 * d), power[i]),
                                         2 * scalar))
                wrong_shift = add(scale(mul(f, wrong_power[i]), 2),
                                  scale(mul(mul(g, c3), wrong_power[i - 2]), i - 1))
                assert wrong_cubic != measured
                assert cech(scale(mul(term(0, -2 * d), wrong_shift), scalar)) != measured
                cubic_controls += 1
                shift_controls += 1
    print(f"Actual cubic graphs: {rows} projected rows from direct source reversion; "
          f"{cubic_controls} omitted cubics and {shift_controls} omitted normal "
          "representative shifts change the eleventh answer.")


def check_sharp(sequence):
    cases = zeros = 0
    for r in (1, 2, 3, 7):
        for d in (2, 3, 9, 10, 20, 9 * r + 1):
            for s in {d, (9 * d) // 10}:
                if 10 * s <= d:
                    continue
                f, g = term(9 * r), term(0, d)
                coefficients = evaluate(sequence, term(-r, -s), {})
                for j in range(1, 11):
                    assert all(x >= 0 for x, y in mul(f, coefficients[j]))
                e = 10 * s - d
                actual = cech(mul(mul(f, g), coefficients[11]))
                assert actual == term(-r, -e, 16796)
                for mu in (-2, 0, 3):
                    h = add(g, scale(f, mu))
                    p = powers(h, 8)
                    for j in (7, 8):
                        projected = cech(mul(p[j], actual))
                        target = term(-r, j * d - e, 16796) if e > j * d else {}
                        assert projected == target
                    rho = r * max(0, e - 7 * d)
                    if s == d:
                        assert 4 * rho == 9 * r * d - r * s
                    if d % 10 == 0 and 10 * s == 9 * d:
                        assert not cech(mul(p[8], actual)) and rho == r * d
                cases += 1
                if 8 * d < 10 * s <= 9 * d:
                    zeros += 1
    print(f"Complete local graphs: {cases} exact replays, including {zeros} "
          "zero-top/nonzero-seventh cases; the s=d cases attain 4*rho=N-tau.")


if __name__ == "__main__":
    check_indices()
    source_inverse = universal_inverse()
    check_decorated(source_inverse)
    check_sharp(source_inverse)

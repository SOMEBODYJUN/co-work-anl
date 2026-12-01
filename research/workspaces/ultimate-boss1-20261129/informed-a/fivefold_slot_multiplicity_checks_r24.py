"""Exact finite checks for the fivefold-slot and fourfold common-axis manuscript."""
from fractions import Fraction
from itertools import combinations_with_replacement, product
from math import comb, factorial, prod


def projective_bundle_coefficients():
    epsilon = Fraction(1, 256)
    table = []
    for i, j in product(range(4), repeat=2):
        power = 1 + i + j
        coefficient = comb(9, power) * comb(9 - power, 4 - i)
        multinomial = factorial(9) // (factorial(power) * factorial(4-i) * factorial(4-j))
        assert coefficient == multinomial
        table.append(coefficient)
    assert table[0] == 630 and sum(table) == 13470
    slot = [comb(5, k) for k in range(1, 5)]
    assert slot == [5, 10, 10, 5] and 2 * sum(slot) == 60
    threshold = Fraction(2 * 20**9, 315) / epsilon**8
    q = threshold.numerator // threshold.denominator + 1
    assert Fraction(315, 2) * (q - 1) * epsilon**8 <= 20**9
    assert Fraction(315, 2) * q * epsilon**8 > 20**9
    assert 4 * sum(table) == 53880
    assert 16 * 60 * epsilon**4 == Fraction(15, 67108864) < 1
    assert 60 * epsilon**4 == Fraction(15, 1073741824)
    print("ninefold coefficients first/sum:", table[0], sum(table))
    print("fivefold coefficients:", *slot, "first admissible q:", q)
    print("weak line factor:", 960 * epsilon**4, "signed-axis bound:", 60 * epsilon**4)


def incidence_dimensions():
    chains = 0
    min_equalities = 10
    for chain in combinations_with_replacement(range(1, 9), 10):
        equalities = sum(a == b for a, b in zip(chain, chain[1:]))
        assert equalities >= 2
        min_equalities = min(min_equalities, equalities)
        chains += 1
    assert chains == comb(17, 10) and min_equalities == 2

    # dim V <= dim(image in X^2)+1 <= rank_1+rank_2+1.
    profiles = surviving = double_finite = full_slot = 0
    for d, rank_1, rank_2 in product(range(1, 9), range(5), range(5)):
        h1, h2 = d - rank_1, d - rank_2
        if min(h1, h2) < 0 or max(h1, h2) > 5 or d > rank_1 + rank_2 + 1:
            continue
        profiles += 1
        ranks, fibres = (rank_1, rank_2), (h1, h2)
        if 5 in fibres:
            i = fibres.index(5)
            assert ranks[1-i] == 4 and fibres[1-i] == ranks[i] + 1
            assert 1 <= fibres[1-i] <= 4
            full_slot += 1
            continue
        if max(fibres) == 0:
            assert rank_1 == rank_2 == d <= 4
            double_finite += int(d == 4)
            continue
        # For each proper positive slot fibre, projection along its P^1 is
        # either generically finite or saturated. The latter never survives.
        positive = [h for h in fibres if h]
        for vertical in product((0, 1), repeat=len(positive)):
            base_dims = [h-r for h, r in zip(positive, vertical)]
            assert all(0 <= w <= 4 for w in base_dims)
            if all(r == 0 and w == 4 for r, w in zip(vertical, base_dims)):
                assert all(h == 4 for h in positive)
                surviving += 1
    assert double_finite == 1 and surviving > 0 and full_slot > 0
    print("dimension chains:", chains, "least equal adjacent pairs:", min_equalities)
    print("incidence rank profiles:", profiles, "full-slot profiles:", full_slot,
          "possible common-axis profiles:", surviving, "double-finite residual:", double_finite)


def monomial_parameter_differentiation():
    # Translate the entire basis of the coefficient-free homogeneous leading
    # layer of a moving kernel in two smooth coordinates. Derivatives are at
    # fixed ambient z, so in the translated variables they are -d/du_i.
    checked = 0
    for k in range(4, 9):
        for j in range(11, 20):
            for extra_degree in range(2):
                degree = k * (j + 1) + extra_degree
                for i in range(degree + 1):
                    for total in range(k + 1):
                        for r in range(total + 1):
                            t = total - r
                            if r <= i and t <= degree-i:
                                assert (i-r) + (degree-i-t) >= k*j
                                checked += 1
    print("surviving derivatives in translated jet layers:", checked)


def translated_derivative(power, order, graph_value):
    # Evaluate d^order/db^order (b-G)^power at b=G by expanding at fixed G.
    return sum(comb(power, m) * (-graph_value)**(power-m)
               * factorial(m) // factorial(m-order) * graph_value**(m-order)
               for m in range(order, power+1))


def ordinary_power_and_multiplicity():
    tests = 0
    for k in range(4, 9):
        H = k + 1
        for z1, z2 in ((1, 2), (2, -3), (-4, 3)):
            G1, G2 = z1*z1 + 2*z2, z1*z2 - z1
            for i in range(H+1):
                for total in range(H+1):
                    for r in range(total+1):
                        t = total-r
                        result = translated_derivative(i, r, G1) * translated_derivative(H-i, t, G2)
                        expected = factorial(i) * factorial(H-i) if (r, t) == (i, H-i) else 0
                        assert result == expected
                        tests += 1
    # Exact Hilbert--Samuel polynomial for m^H in a regular local ring.
    # c-th forward difference at n equals the multiplicity; (u_i^H) has
    # H^c standard monomials. Verify the independent expressions up to c=8.
    samples = 0
    for H, c, n in product(range(5, 10), range(1, 9), range(1, 5)):
        multiplicity = sum((-1)**(c-j)*comb(c, j)*comb(H*(n+j)+c-1, c) for j in range(c+1))
        standard_monomial_count = prod(H for _ in range(c))
        assert multiplicity == standard_monomial_count == H**c
        samples += 1
    print("ordinary-power transverse Taylor tests:", tests,
          "Hilbert--Samuel multiplicities:", samples)


def saturated_and_late_scaling():
    values = []
    for w in range(1, 4):
        c = Fraction((4-w) * (2**(w+1)-1), w)
        values.append(c)
        for q, a_multiplier, ratio in product((1, 7, 19), (1, 2, 23),
                                               (Fraction(0), Fraction(1, 3), Fraction(1))):
            a = a_multiplier * q
            # A=1, N=ratio/a tests both endpoints of the exact polynomial
            # in qN/A. Its coefficient of the constant term equals w+1.
            N = ratio/a
            volume = sum(comb(w+1, j)*q**j*N**(j-1) for j in range(1, w+2))
            ky_factor = sum(comb(w, j)*q**j*N**(j-1) for j in range(1, w+1))
            assert (w+1)*q <= volume <= (2**(w+1)-1)*q
            assert ky_factor >= w*q
            assert Fraction(4-w)*volume / ky_factor <= c
    assert values == [9, 7, 5]
    for nu in (1, 2, 3):
        exponent = 3 - nu - Fraction(3*(4-nu), 4)
        assert exponent == -Fraction(nu, 4) < 0
    assert 4+3 < 2*4
    print("saturated canonical coefficients:", *values,
          "late mixed exponents:", *(str(-Fraction(nu, 4)) for nu in (1, 2, 3)))


if __name__ == "__main__":
    projective_bundle_coefficients()
    incidence_dimensions()
    monomial_parameter_differentiation()
    ordinary_power_and_multiplicity()
    saturated_and_late_scaling()

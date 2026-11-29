"""Exact checks for the smooth complete intersection in independent round 007."""

from fractions import Fraction


def cup(x, y):
    return 2 * x**3 + 21 * x**2 * y + 27 * x * y**2 + 5 * y**3


def chern(x, y):
    return 44 * x + 50 * y


def chart(t, sign):
    return cup(t, t + sign)


def check_outer_root(sign, left_numerator, right_numerator, p, q, expected):
    low = Fraction(left_numerator, 10**6)
    high = Fraction(right_numerator, 10**6)
    assert chart(low, sign) < 0 < chart(high, sign)

    # B = u.h^2 and B^2 - 55A = 130 for A = u^2.h.
    min_b = 55 * low + 30 * sign
    max_b = 55 * high + 30 * sign
    min_a = (min_b**2 - 130) / 55
    max_a = (max_b**2 - 130) / 55
    assert 19 < min_b <= max_b < 21
    assert min_a > 4
    assert 94 * low + 50 * sign > 6 * max_a

    margin = Fraction(1, 10000)
    assert margin < min_a / (4 * max_b)
    assert 67**2 > 65 * (67 + 2)
    for d in range(1, 67):
        left_floor = (d * low).__floor__()
        right_floor = (d * high).__floor__()
        assert left_floor == right_floor
        fractional_lower_bound = d * low - left_floor
        assert fractional_lower_bound > d * margin

    assert 0 < q * low - p <= q * high - p < 1
    assert high - Fraction(p, q) < margin
    x, y = p, p + sign * q
    volume = cup(x, y)
    c2 = chern(x, y)
    numerator = 2 * volume + c2
    assert (x, y, volume, c2) == expected
    assert numerator > 0 and numerator % 12 == 0
    print(f"v={sign:+d}H2, q={q}, p={p}, D=({x},{y}), "
          f"D^3={volume}, c2.D={c2}, chi={numerator // 12}")


def main():
    # On the ambient product the fundamental class is (H1+H2)^3(H1+2H2).
    coefficients = [1]
    for h2_coefficient in (1, 1, 1, 2):
        updated = [0] * (len(coefficients) + 1)
        for j, coefficient in enumerate(coefficients):
            updated[j] += coefficient
            updated[j + 1] += h2_coefficient * coefficient
        coefficients = updated
    assert coefficients == [1, 5, 9, 7, 2]
    assert (coefficients[4], coefficients[3], coefficients[2], coefficients[1]) == (2, 7, 9, 5)
    assert chern(1, 0) == 5 * 7 + 9 and chern(0, 1) == 5 * 9 + 5
    assert cup(1, 1) == 55
    for numerator in (-5, -1, 1, 5):
        for denominator in (1, 2):
            assert cup(numerator, denominator) != 0

    check_outer_root(1, -182381, -182380, -29, 159, (-29, 130, -548, 5224))
    check_outer_root(-1, 900365, 900366, 253, 281, (253, -28, -2994, 9732))
    low, high = Fraction(-554, 1000), Fraction(-553, 1000)
    assert chart(low, 1) > 0 > chart(high, 1)
    for endpoint in (low, high):
        assert (55 * endpoint + 30)**2 < 130
    print("Middle projective root has u^2.h < 0 in both orientations.")


if __name__ == "__main__":
    main()

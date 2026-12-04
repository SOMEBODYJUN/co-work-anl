from decimal import Decimal, localcontext
from fractions import Fraction


def check_stochastic_rules():
    normal_probability = Fraction(4, 5)
    ordinary_distance = Fraction(4, 5)
    expanded_distance = Fraction(6, 5)
    expected_step = normal_probability * ordinary_distance + (1 - normal_probability) * expanded_distance
    expected_error = (1 - normal_probability) / 2
    assert expected_error <= Fraction(15, 76) * expected_step
    assert Fraction(5, 12) > Fraction(15, 76)
    assert expanded_distance > 1
    mean_square_factor = Fraction(4, 5) ** 2 * (1 + Fraction(1, 2) ** 2)
    assert mean_square_factor == Fraction(4, 5)

    with localcontext() as context:
        context.prec = 80
        for exponent in (1, 3, 6):
            radius = Decimal(10) ** -exponent
            noise = radius * radius.sqrt() / 2
            target = radius**2 + noise**2
            lower, upper = Decimal(0), radius
            for _ in range(200):
                mid = (lower + upper) / 2
                if mid**2 + mid**3 < target:
                    lower = mid
                else:
                    upper = mid
            assert lower > 0 and upper < radius
            relative_error = noise / (lower * lower.sqrt())
            assert Decimal("0.5") < relative_error < Decimal("0.85")
            print(f"holder_radius={radius} error_over_step={relative_error:.8g}")


def check_exact_reconstruction():
    truncated = Fraction(1)
    for step in range(1, 26):
        truncated /= 1 + Fraction(1, 4**step)
    width = truncated / (3 * 4**25)
    assert 0 < width < Fraction(22, 10**17)
    assert truncated.denominator.bit_length() == 651

    dimension = 20
    solution = [Fraction(1, 16**power) for power in range(dimension, 0, -1)]
    assert all(value > 0 for value in solution)
    assert all(16 * left == right for left, right in zip(solution, solution[1:]))
    assert 16 * solution[-1] == 1
    height = 2**81
    assert 16**2 * 257**19 < height**2
    assert Fraction(1, 2**87) < Fraction(1, 2 * height * 17)
    assert Fraction(1, 2**164) < Fraction(1, 2 * height**2)
    print(f"limit_interval_width={float(width):.12g} denominator_bits={truncated.denominator.bit_length()}")
    print("lp_active_identification_bits=87 lp_coordinate_reconstruction_bits=164")


if __name__ == "__main__":
    check_stochastic_rules()
    check_exact_reconstruction()

"""Reproduce finite checks for the quotient, perturbation and fiber examples."""

from decimal import Decimal, getcontext
from fractions import Fraction
from json import dumps

getcontext().prec = 85


def check_energy_shell():
    """One thin shell with both g and the gap perturbed."""
    t = Decimal("1e-12")
    g_factor = Decimal("1.5")
    gap_factor = Decimal("0.5")

    def energy(radius):
        return radius**2 + g_factor**2 * radius**3

    gap = gap_factor * t**3 * t.sqrt() * (1 - t.ln())**2
    right = energy(t)
    left = right - 2 * gap
    low, high = Decimal(0), t
    for _ in range(260):
        mid = (low + high) / 2
        if energy(mid) < left:
            low = mid
        else:
            high = mid
    output = (low + high) / 2
    step = g_factor * output * output.sqrt()

    def reference_tail(energy_value):
        return 1 / (1 - energy_value.sqrt().ln())

    reference_payment = reference_tail(right) - reference_tail(left)
    tail_ratio = step / reference_payment
    assert abs(tail_ratio - g_factor / gap_factor) < Decimal("1e-10")
    return str(round(tail_ratio, 22))


def check_perturbation_geometry():
    epsilon = Fraction(19, 20)
    assert Fraction(169, 200) < Fraction(400, 441)
    cosine = (1 - Fraction(1, 1000) ** 2) / (1 + Fraction(1, 1000) ** 2)
    sine = -Fraction(2, 1000) / (1 + Fraction(1, 1000) ** 2)
    real = epsilon * sine
    imag = 2 - epsilon * cosine
    assert real**2 + (imag - 2) ** 2 == epsilon**2

    def decimal(value):
        return Decimal(value.numerator) / Decimal(value.denominator)

    radius = decimal(real**2 + imag**2).sqrt()
    step = decimal((real - 1) ** 2 + imag**2).sqrt()
    assert step / (radius - 1) > 29
    return str(round(step / (radius - 1), 10))


def check_three_branches():
    initial_radius = Decimal("0.1")
    radius = initial_radius
    shear = Decimal(0)
    for _ in range(4096):
        output = radius
        for _ in range(9):
            output -= (output + output**3 - radius) / (1 + 3 * output**2)
        assert abs(output + output**3 - radius) < Decimal("1e-80")
        for branch in (-1, 0, 1):
            anchor = (1 - branch**2) * output**4
            assert anchor >= 0
        shear += output**2
        radius = output
    radial_statistic = 2 * 4096 * radius**2
    assert Decimal("0.98") < radial_statistic < 1
    assert shear > initial_radius
    return {
        "2k_times_distance_squared": str(round(radial_statistic, 12)),
        "finite_prefix_tangential_displacement": str(round(shear, 12)),
    }


if __name__ == "__main__":
    print(dumps({
        "one_shell_tail_ratio_target_3": check_energy_shell(),
        "one_admissible_tail_coefficient_exceeds_29": check_perturbation_geometry(),
        "three_branch_orbit": check_three_branches(),
    }, indent=2))

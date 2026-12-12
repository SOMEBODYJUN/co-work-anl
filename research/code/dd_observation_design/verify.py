"""Reproduce finite checks for randomized updates and Richardson graph reuse."""

from decimal import Decimal, localcontext
from fractions import Fraction


def check_one_record():
    radius = Fraction(1)
    offset = Fraction(1, 2)
    remainder = 1 - offset
    rate = radius**2 / (radius**2 + remainder**2)
    far_probability = offset * rate
    assert radius >= (1 - offset**2) / (2 * offset)
    assert rate == Fraction(4, 5)
    assert far_probability == Fraction(2, 5)
    assert (1 - rate) * radius**2 == rate * remainder**2
    print(f"One record: optimal risk {rate}, far-point probability {far_probability}")


def check_scalar_defect():
    with localcontext() as context:
        context.prec = 70
        tolerance = Decimal("1e-65")
        intercept = Decimal(7).sqrt() - 2
        error = Decimal(1) / 4
        assert error < intercept < 1
        assert abs(intercept**2 + 4 * intercept - 3) < tolerance
        rate = 1 / (1 + (intercept - error)**2)
        mix_fraction = error / intercept
        anchor_slope = 1 + intercept / 2
        far_probability = rate * mix_fraction
        anchor_probability = rate * (1 - mix_fraction) / anchor_slope
        assert min(far_probability, anchor_probability, 1 - far_probability - anchor_probability) > 0
        assert abs(intercept * far_probability - error * rate) < tolerance
        assert abs(anchor_slope * anchor_probability + far_probability - rate) < tolerance
        print(f"Quadratic defect: optimal risk {rate:.7f}, varying weights all positive")


def check_simplex():
    with localcontext() as context:
        context.prec = 70
        tolerance = Decimal("1e-65")
        for size in (2, 3, 8, 32, 128):
            deficit = 1 - Decimal(1) / size
            shift = deficit / 2
            vertex_radius = (deficit + (deficit**2 + 4 * deficit).sqrt()) / 2
            step = vertex_radius - shift
            cross_inner = -Decimal(1) / (size - 1)
            cross_dist_sq = vertex_radius**2 + shift**2 - 2 * vertex_radius * shift * cross_inner
            trap_gap = cross_dist_sq - step**2 - 1
            assert abs(step**2 - (shift**2 + deficit)) <= tolerance
            assert abs(trap_gap - (vertex_radius - 1)) <= tolerance
            assert abs(1 + shift**2 + 2 * shift * cross_inner - step**2) <= tolerance
            assert abs((1 + shift)**2 - (step**2 + 1)) <= tolerance
            assert abs(step**2 + Decimal(1) / size - (shift**2 + 1)) <= tolerance
            assert vertex_radius >= 1
            assert 2 * vertex_radius**2 * (1 - cross_inner) >= 4 - tolerance
            print(f"Simplex: k={size}, optimal risk 1/{size}, deterministic risk 1")


def check_ambient_ball():
    axial = Fraction(24, 25)
    transverse = Fraction(7, 25)
    assert axial**2 + transverse**2 == 1
    assert 3 - 3 * axial - transverse / 2 == -Fraction(1, 50)
    assert 3 - (2 + Fraction(7, 6)) * axial == -Fraction(1, 25)
    assert Fraction(29, 36) + 1 - 2 * axial < -Fraction(1, 50)
    assert Fraction(1, 2) - Fraction(1, 50) / 4 == Fraction(99, 200)
    print("Unit displacement: span risk 1/2, ambient risk at most 99/200")


def check_richardson(condition):
    target = Fraction(19, 20)
    initial = Fraction(2, condition)
    even_shrink = 1 - Fraction(4, condition + 3)
    odd_shrink = 1 - Fraction(6, condition + 3)

    def record(index):
        ordinate = initial * (even_shrink * odd_shrink) ** (index // 2)
        if index % 2:
            ordinate *= -even_shrink
        graph_ordinate = (condition - index % 2) * ordinate
        return ordinate, graph_ordinate, -(ordinate + graph_ordinate)

    y0, v0, error0 = record(0)
    y1, v1, error1 = record(1)
    error_mean = abs(error0 + error1) / 2
    gap = abs(y0 - y1)
    radius_sq = 1 + v1**2
    energy = (2 + v0**2 + v1**2 - error0**2 - error1**2) / 2
    positive_part = energy + radius_sq + gap**2 / 2 - radius_sq / target**2
    radical_factor = gap + 2 * error_mean / target
    assert positive_part > 0
    assert positive_part**2 > radius_sq * radical_factor**2
    assert (1 + abs(y1) + 2 * error_mean)**2 < 4 * energy

    witness_ratios = []
    for index in range(condition // 64 + 1):
        ordinate, graph_ordinate, _ = record(index)
        assert Fraction(9, 5) < abs(graph_ordinate) <= 2
        graph_norm_sq = 1 + graph_ordinate**2
        displacement_sq = 1 + ordinate**2
        alignment = 1 - ordinate * graph_ordinate
        transverse_sq = displacement_sq - alignment**2 / graph_norm_sq
        witness_sq = graph_norm_sq * (1 - Fraction(1, condition**2)) - transverse_sq
        axial_sq = (alignment + graph_norm_sq / condition)**2 / graph_norm_sq
        assert witness_sq > 3
        assert axial_sq < Fraction(51, 100)**2
        assert witness_sq > target**2 * (witness_sq + axial_sq)
        witness_ratios.append(witness_sq / (witness_sq + axial_sq))

    _, graph_ordinate, error = record(condition)
    assert 9 * error**2 < 1 + graph_ordinate**2
    margin = float(positive_part) - float(radius_sq)**0.5 * float(radical_factor)
    print(
        f"Richardson: M={condition}, records checked={len(witness_ratios)}, "
        f"single-record risk ≥{float(min(witness_ratios)):.7f}, pair margin={margin:.7f}"
    )


if __name__ == "__main__":
    check_one_record()
    check_scalar_defect()
    check_simplex()
    check_ambient_ball()
    for condition in (256, 512, 1024, 2048, 4096):
        check_richardson(condition)

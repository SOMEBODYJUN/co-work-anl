"""Finite exact checks for examples in the DD-object-space note."""

from fractions import Fraction as F
from json import dumps


def index_path_checks():
    results = []
    for squared_radius in (F(9, 16), F(1), F(5, 4)):
        real = squared_radius - 1
        assert squared_radius - real**2 > 0
        squared_step = 1 + squared_radius - 2 * real
        assert squared_radius <= squared_step
        assert squared_radius - real == 1
        results.append(str(squared_radius))
    # The separate real type 1/2 attains L=1 with zero defect.
    assert F(1, 2) / (1 - F(1, 2)) == 1
    return results


def distance(left, right):
    def excess(first, second):
        return max(min(max(abs(x - y) for x, y in zip(p, q)) for q in second)
                   for p in first)

    return max(excess(left, right), excess(right, left))


def cost_projection_check():
    base = {(F(1, 3), F(1)), (F(3, 4), F(1, 4))}
    target = {F(1, 2), F(4, 5)}
    projected = {(z,) for z, _ in base}
    radius = distance(projected, {(w,) for w in target})
    lift = {(w, max(c, abs(1 - w))) for z, c in base for w in target
            if abs(z - w) <= radius}
    assert {w for w, _ in lift} == target
    assert distance(base, lift) == radius
    return str(radius)


def block_check():
    multipliers = (F(-3, 4), F(-2, 3))
    radius, total = F(1), F(0)
    for z in multipliers:
        total += abs(1 - z) * radius
        radius *= abs(z)
    assert multipliers[0] * multipliers[1] == radius == F(1, 2)
    assert total / (1 - radius) == 6
    return {"endpoint": str(radius), "block_cost": str(total), "repeated_cost": "6"}


if __name__ == "__main__":
    print(dumps({
        "squared_radii_on_one_L1_sigma1_fiber": index_path_checks(),
        "exact_cost_projection_distance": cost_projection_check(),
        "two_step_block": block_check(),
    }, indent=2))

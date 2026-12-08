"""Verify the finite-scale nonlinear multivalued DD2 separation."""

from math import sqrt


def sigma_dd2(r, z):
    if 1 - r <= z <= 1 + r:
        return (r * r + z * z - 1) / 2
    if z > 1 + r:
        return z * (z - 1)
    if r >= 0.5 and z < 1 - r:
        return r * (r - 1)
    raise ValueError("outside the DD2 branch used here")


r_target = 0.8
z_a, sigma_a = 0.9, 0.2
z_b, sigma_b = 0.3, 0.0
z_base, sigma_base = 0.8, 0.0

joint = max(
    sigma_a - sigma_dd2(r_target, z_a),
    sigma_b - sigma_dd2(r_target, z_b),
    sigma_base - sigma_dd2(r_target, z_base),
)
separate = max(sigma_a, sigma_b, sigma_base) - sigma_dd2(
    r_target, max(z_a, z_b, z_base)
)

a_a = sqrt(59) / 10
z_a_check = sqrt(((-0.2 / a_a) ** 2) + (0.9**2 - (-0.2 / a_a) ** 2))
a_b = sqrt(91) / 10

assert abs(z_a_check - z_a) < 1e-12
assert joint > 0
assert separate < 0
assert abs((joint - separate) - 0.16) < 1e-12
assert 4 * a_a > z_a
assert 4 * a_b > z_b

print({
    "target_ratio": r_target,
    "joint_obstruction": joint,
    "separate_obstruction": separate,
    "exchange_gap": joint - separate,
    "L_A": a_a / z_a,
    "L_B": a_b / z_b,
})

"""Exact alternating-scale witness for the joint DD obstacle.

The witness is deliberately a scale-level construction.  It verifies the
scalar geometry of C435 on each displayed edge and the limsup comparison.
It does not claim that an arbitrary continuous operator realizes the whole
oscillating family without an additional graph-gluing argument.
"""

from fractions import Fraction


R = Fraction(3, 4)
Z_LOW = Fraction(1, 4)
Z_HIGH = Fraction(17, 10)
SIGMA_LOW = Fraction(1, 2)


def sigma_dd(r, z):
    """The DD2 compensation function on the relevant r >= 1/2 branches."""
    if z < 1 - r:
        return r * (r - 1)
    if z <= 1 + r:
        return (r * r + z * z - 1) / 2
    return z * (z - 1)


SIGMA_HIGH = sigma_dd(R, Z_HIGH)


def gamma(t, z):
    """C435's exact largest admissible anchor lower bound, with t factored out."""
    # a = R t and u = z t.  Gamma_t(a,u) = t^2 times this expression.
    a = R
    return min(
        a * (1 - a),
        Fraction(1, 4) - max(z - Fraction(1, 2), 0) ** 2,
        (1 - a * a - z * z) / 2,
    )


def edge_is_geometrically_admissible(z, sigma):
    """Check Phi(t)=-sigma*t^2 against the exact C435 bound."""
    return -sigma <= gamma(1, z)


assert SIGMA_HIGH == Fraction(981, 800)
assert gamma(Z_LOW, SIGMA_LOW) == Fraction(3, 16)
assert gamma(Z_HIGH, SIGMA_HIGH) == -SIGMA_HIGH
assert edge_is_geometrically_admissible(Z_LOW, SIGMA_LOW)
assert edge_is_geometrically_admissible(Z_HIGH, SIGMA_HIGH)

joint_low = SIGMA_LOW - sigma_dd(R, Z_LOW)
joint_high = SIGMA_HIGH - sigma_dd(R, Z_HIGH)
joint_limsup_lower_bound = max(joint_low, joint_high)
separate = SIGMA_HIGH - sigma_dd(R, Z_HIGH)
gap_lower_bound = joint_limsup_lower_bound - separate

assert sigma_dd(R, Z_LOW) == Fraction(-3, 16)
assert joint_low == Fraction(11, 16)
assert joint_high == 0
assert separate == 0
assert gap_lower_bound == Fraction(11, 16)

print(
    {
        "r": str(R),
        "low_edge": {"z": str(Z_LOW), "sigma": str(SIGMA_LOW)},
        "high_edge": {"z": str(Z_HIGH), "sigma": str(SIGMA_HIGH)},
        "Sigma_low": str(sigma_dd(R, Z_LOW)),
        "Sigma_high": str(sigma_dd(R, Z_HIGH)),
        "joint_limsup_lower_bound": str(joint_limsup_lower_bound),
        "separate_gate": str(separate),
        "gap_lower_bound": str(gap_lower_bound),
    }
)

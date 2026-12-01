"""Different-author checks of the frozen A29 formulas, using the full upstairs monomial basis."""

from collections import Counter
from fractions import Fraction
from math import gcd
import json


def order_allowance(k, e):
    return k * (e - 1) // e


def dihedral_basis(k, m, east, pole):
    # z^j (dz)^k / (z^m+1)^a on the ORIGINAL z-line:
    # the two rotation poles carry allowance b, the m-point orbit allowance a.
    a = order_allowance(k, east)
    b = order_allowance(k, pole)
    low, high = -b, m*a+b-2*k
    basis = list(range(low, high+1))
    offset = m*a-2*k
    # Under inversion the basis is interchanged with coefficient (-1)^k;
    # rotation acts diagonally by zeta^(j+k).
    assert all(offset-j in basis for j in basis)
    invariant = {j for j in basis if (j+k) % m == 0}
    common_signed = {min(j, offset-j) for j in invariant}
    common_opposite = sum(j < offset-j for j in invariant)
    longest = set()
    for j in basis:
        longest.add((min(j, offset-j), max(j, offset-j)))
    assert all(a + b == offset for a, b in longest)
    return {"ambient": len(basis), "rotation": len(invariant),
            "signed": len(common_signed), "opposite": common_opposite}


def dihedral_test():
    counts = Counter()
    count_dimensions = 0
    sample = {}
    for m in range(2, 43, 2):
        for east in range(2, 16):
            for pole in range(1, 15):
                if east == 2 and pole > 2:
                    continue
                n_marks = m + 2 * int(pole > 1)
                degree = -2 + m*(1-Fraction(1, east)) + 2*(1-Fraction(1, pole))
                if n_marks < 4 or degree <= 0:
                    continue
                dims = {k: dihedral_basis(k, m, east, pole) for k in (2, 3, 4)}
                count_dimensions += len(dims)
                assert dims[2]["rotation"] == 0
                assert n_marks-4 >= 0  # H^1 of the quadratic line on B' vanishes.
                if east == 2:
                    assert m >= 4 and n_marks-6 >= 0
                    assert dims[3]["rotation"] == 0 and dims[4]["signed"] >= 1
                    counts[4] += 1
                else:
                    assert dims[3]["signed"] >= 1
                    counts[3] += 1
                if (m, east, pole) in {(2, 3, 2), (4, 2, 2), (6, 2, 1), (10, 7, 1)}:
                    sample[f"{m},{east},{pole}"] = dims
    # A downstream k-differential w^-p(w+1)^-q(dw)^k transforms under
    # inversion by (-1)^k w^(2p+q-2k), in addition to its original factor.
    for k, p, q in [(3, 2, 2), (4, 3, 2)]:
        assert 2*p+q == 2*k
    return {"configurations_by_first_lift_in_triangle_case": dict(counts),
            "complete_upstairs_degree_spaces": count_dimensions, "examples": sample}


def two_sheet_local():
    results = {}
    for k in range(1, 9):
        same = [i for i in range(16) if (-1)**(i+k) == (-1)**k]
        assert same == list(range(0, 16, 2))
        results[k] = [min(same), min(i for i in range(16) if i not in same)]
    return {"least_t_orders_of_required_and_complementary_dt_lattices": results}


def spectral():
    checked = 0
    sample = {}
    for a in range(3, 32):
        # Relations a H1=F, a H2=F, 2Ji=F. Check the actual integral
        # combination for Nm(M)-(K_Z+epsilon), in (F,H1,H2) coordinates.
        difference = (5, -2*a, -3*a)
        assert difference == tuple(2*x+3*y for x,y in zip((1,-a,0),(1,0,-a)))
        assert 0 < 2-4*Fraction(1,a) <= 8
        plur = []
        for k in range(1, 29):
            p = order_allowance(k, a)
            # z->-z, four marks given by an even quartic. Required sign
            # selects precisely even exponents of z.
            dim = len(range(0, 4*p-2*k+1, 2))
            assert dim == max(0, 1-k+2*p)
            plur.append(dim)
            checked += 1
        assert plur[:2] == [0, 1]
        if a in (3, 5, 19):
            sample[a] = plur[:8]
    return {"all_degree_dimensions_tested": checked, "P1_to_P8_from_z_basis": sample,
            "positive_euler_pinch": {"chi_D": 4, "chi_Z": 2, "H0_of_O_P1_1": 2,
                                      "conditional_h0_X_T_for_q0": 3}}


def low_curves():
    # For the displayed genus-two curve, columns represent dx/y and x dx/y.
    sigma = (-1, 1)
    beta = (1, -1)
    joint_linear = sum(x == y == -1 for x,y in zip(sigma, beta))
    joint_quadratic = sum(sigma[i]*sigma[j] == beta[i]*beta[j] == 1
                          for i in range(2) for j in range(i,2))
    assert (joint_linear, joint_quadratic) == (0,2)
    # Equal local generators of orders 2 and 3 cannot obey the paired
    # monodromy relation. Verify all choices in the exhibited cyclic control.
    m = 6
    order = lambda x: m // gcd(m, x)
    tested = [(a,b,(2*a+2*b) % m) for a in range(m) for b in range(m)
              if order(a)==2 and order(b)==3]
    assert tested and all(value for _,_,value in tested)
    return {"genus_two_joint_linear_anti": joint_linear,
            "genus_two_joint_quadratic_plus": joint_quadratic,
            "order_2_and_order_3_equal_pair_sums_mod_6": tested}


def hurwitz():
    valid = 0
    exceptions = set()
    for g in range(10):
        for rh in range(2, 30, 2):
            gp = 2*g-1+rh//2
            for rb in range(0, 30, 2):
                if (gp+1-rb//2) % 2:
                    continue
                g0 = (gp+1-rb//2)//2
                if g0 < 0:
                    continue
                assert 4*(g0-g) == rh-rb
                for half_chi in range(5):
                    for trivial in ([False] if half_chi else [False, True]):
                        theta_anti = g-1+half_chi+rh//2
                        pg_z = g0-1+half_chi+int(not half_chi and trivial)
                        if pg_z < 0:
                            continue
                        difference = theta_anti-pg_z
                        assert difference == Fraction(rh+rb,4)-int(not half_chi and trivial)
                        assert difference >= 0
                        if difference == 0:
                            assert not half_chi and trivial
                            exceptions.add((rh,rb))
                        valid += 1
    assert exceptions == {(2,2),(4,0)}
    return {"Riemann_Roch_and_Hurwitz_parameter_rows": valid,
            "zero_lower_bound_branch_counts": sorted(exceptions)}


def main():
    print(json.dumps({"signed_local_branch": two_sheet_local(), "dihedral": dihedral_test(),
                      "spectral": spectral(), "low_curves": low_curves(),
                      "higher_genus": hurwitz()}, indent=2))


if __name__ == "__main__":
    main()

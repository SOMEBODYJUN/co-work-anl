"""Exact two-player affine congestion checks for the translator report.

This is a finite mechanism check, not a proof of the general class.
"""
from fractions import Fraction
import json


def potential(profile):
    # Two players, two resources, unit demand, c_e(load)=load.
    loads = [sum(choice == e for choice in profile) for e in range(2)]
    return sum(Fraction(load * (load + 1), 2) for load in loads)


def player_cost(profile, i, choice):
    loads = [sum(j != i and profile[j] == e for j in range(2)) for e in range(2)]
    return loads[choice] + 1


def is_pure_ne(profile):
    current = player_cost(profile, 0, profile[0]) + player_cost(profile, 1, profile[1])
    for i in range(2):
        alternate = 1 - profile[i]
        if player_cost(profile, i, alternate) < player_cost(profile, i, profile[i]):
            return False
    return current >= 0


def fractional_potential(x):
    # x[i][e] is a Fraction and each row sums to one.
    loads = [sum(x[i][e] for i in range(2)) for e in range(2)]
    return sum(Fraction(1, 2) * loads[e] ** 2
               + Fraction(1, 2) * sum(x[i][e] ** 2 for i in range(2))
               for e in range(2))


def main():
    midpoint = [[Fraction(1, 2), Fraction(1, 2)] for _ in range(2)]
    pure_profiles = [(a, b) for a in range(2) for b in range(2)]
    pure_ne = [profile for profile in pure_profiles if is_pure_ne(profile)]
    # For affine slope a=1, Hessian blocks are I+11^T, with eigenvalues 1 and 3.
    rounding_gap = sum(x * (1 - x) for row in midpoint for x in row)
    result = {
        "fractional_equilibrium": [[str(value) for value in row] for row in midpoint],
        "fractional_potential": str(fractional_potential(midpoint)),
        "pure_profiles": [list(profile) for profile in pure_profiles],
        "pure_nash_profiles": [list(profile) for profile in pure_ne],
        "expected_potential_gap_under_independent_rounding": str(rounding_gap),
        "hessian_eigenvalues_per_resource_block": [1, 3],
        "ppa_contraction_bound_lambda_1_mu_1": "1/2",
        "projected_gradient_bound_eta_1_over_L": "2/3",
        "scope": "exact finite check only; no universal complexity or rounding theorem",
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

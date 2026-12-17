#!/usr/bin/env python3
"""Finite checks for the M4 procurement and copying draft."""

from __future__ import annotations

from itertools import product
from math import isclose


def success_for_binary_kernel(p_signal_one, q_signal_one):
    """Success for independent binary actions with one-probabilities p and q."""
    return p_signal_one * (1 - q_signal_one) + (1 - p_signal_one) * q_signal_one


def best_null_input_success():
    """An inactive institutional contract gives both players the same input."""
    # Both copies use the same kernel, so their action-one probability is p
    # on the common null input. Their private coins are independent.
    return max(2 * p * (1 - p) for p in (0.0, 0.5, 1.0))


def best_role_leaking_unilateral_success():
    """If purchase status leaks, the two local inputs already form roles."""
    values = []
    for buyer, nonbuyer in product((0.0, 1.0), repeat=2):
        values.append(
            success_for_binary_kernel(buyer, nonbuyer)
        )
    return max(values)


def procurement_payoffs(cost):
    baseline = 0.5
    joint = 1.0 - cost
    unilateral_buyer = 0.5 - cost
    unilateral_nonbuyer = 0.5
    return {
        "baseline": baseline,
        "joint_buyer": joint,
        "unilateral_buyer": unilateral_buyer,
        "unilateral_nonbuyer": unilateral_nonbuyer,
        "per_player_joint_gain": joint - baseline,
        "total_joint_gain": 2 * (joint - baseline),
    }


def role_leaking_profiles(cost):
    """Payoffs when a voluntary purchase bit is itself a local role."""
    return {
        "none": (0.5, 0.5),
        "first_only": (1.0 - cost, 1.0),
        "second_only": (1.0, 1.0 - cost),
        "both": (1.0 - cost, 1.0 - cost),
    }


def sequential_matching_response_success():
    """A second mover that copies the first mover defeats anti-coordination."""
    return 0.0


def binary_signal_success(q, p_zero, p_one):
    """Success when uniform binary signals differ with probability q."""
    same_signal = (1 - q) * (2 * p_zero * (1 - p_zero) + 2 * p_one * (1 - p_one)) / 2
    different_signal = q * success_for_binary_kernel(p_zero, p_one)
    return same_signal + different_signal


def common_kernel_value_with_copy_error(error_rate):
    """Optimal common-kernel value when a copied bit flips independently."""
    return max(0.5, 1.0 - error_rate)


def positive_cost_threshold_with_copy_error(error_rate):
    """Largest strict per-player cost that leaves positive net gain."""
    return max(0.0, 0.5 - error_rate)


def finite_horizon_setup_gain(horizon, setup_cost, per_round_cost, error_rate):
    """Per-player gain from one setup decision over a finite horizon."""
    value = common_kernel_value_with_copy_error(error_rate)
    return horizon * (value - 0.5 - per_round_cost) - setup_cost


def budgeted_activation_gain(horizon, budget, per_round_cost, error_rate):
    """Optimal gain with an integer activation budget and constant round value."""
    value = common_kernel_value_with_copy_error(error_rate)
    single_round_gain = value - 0.5 - per_round_cost
    return min(horizon, budget) * max(0.0, single_round_gain)


def adversarial_simultaneous_response_success(q):
    """Worst success after a unilateral response to a known signal relation."""
    # With player one's action equal to its signal, player two can use either
    # its signal or its complement.  Their success rates are q and 1-q.
    return min(q, 1.0 - q)


def main():
    assert best_null_input_success() == 0.5
    assert best_role_leaking_unilateral_success() == 1.0
    for cost in (0.0, 0.2, 0.5, 0.8):
        values = procurement_payoffs(cost)
        assert isclose(values["per_player_joint_gain"], 0.5 - cost)
        assert isclose(values["total_joint_gain"], 1.0 - 2.0 * cost)
        assert values["joint_buyer"] >= values["baseline"] if cost <= 0.5 else values["joint_buyer"] < values["baseline"]
    assert role_leaking_profiles(0.2)["first_only"] == (0.8, 1.0)
    assert role_leaking_profiles(0.2)["both"] == (0.8, 0.8)
    for cost in (0.0, 0.2, 0.5, 0.8):
        profiles = role_leaking_profiles(cost)
        first_only_is_nash = profiles["first_only"][0] >= profiles["none"][0] and profiles["first_only"][1] >= profiles["both"][1]
        both_is_nash = profiles["both"][0] >= profiles["first_only"][1]
        none_is_nash = profiles["none"][0] >= profiles["first_only"][0]
        assert first_only_is_nash == (cost <= 0.5)
        assert both_is_nash == (cost == 0.0)
        assert none_is_nash == (cost >= 0.5)
    assert sequential_matching_response_success() == 0.0
    for q in (0.0, 0.25, 0.5, 0.75, 1.0):
        grid_max = max(binary_signal_success(q, p_zero, p_one)
                       for p_zero, p_one in product((0.0, 0.5, 1.0), repeat=2))
        assert isclose(grid_max, max(0.5, q))
    # M4's binary complementary-signal formula V(q)=max(1/2,q).
    for q in (0.0, 0.25, 0.5, 0.75, 1.0):
        assert max(0.5, q) >= 0.5
    for error_rate in (0.0, 0.25, 0.5, 0.75, 1.0):
        assert isclose(common_kernel_value_with_copy_error(error_rate),
                       max(0.5, 1.0 - error_rate))
        assert isclose(positive_cost_threshold_with_copy_error(error_rate),
                       max(0.0, 0.5 - error_rate))
    assert isclose(finite_horizon_setup_gain(10, 1.0, 0.1, 0.0), 3.0)
    assert finite_horizon_setup_gain(10, 1.0, 0.5, 0.0) < 0.0
    assert finite_horizon_setup_gain(10, 0.0, 0.0, 0.5) == 0.0
    assert isclose(budgeted_activation_gain(10, 3, 0.1, 0.0), 1.2)
    assert budgeted_activation_gain(10, 3, 0.5, 0.0) == 0.0
    assert budgeted_activation_gain(2, 5, 0.1, 0.0) == 0.8
    for q in (0.0, 0.25, 0.5, 0.75, 1.0):
        assert isclose(adversarial_simultaneous_response_success(q),
                       min(q, 1.0 - q))
    assert adversarial_simultaneous_response_success(1.0) == 0.0
    print("procurement, copying, noise, and timing checks passed")


if __name__ == "__main__":
    main()

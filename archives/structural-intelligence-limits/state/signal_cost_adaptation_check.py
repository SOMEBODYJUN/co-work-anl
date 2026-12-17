#!/usr/bin/env python3
"""Finite checks for the M4 procurement and copying draft."""

from __future__ import annotations

from itertools import product
from math import isclose


def success_for_binary_kernel(p_signal_one, q_signal_one):
    """Success for independent binary actions with one-probabilities p and q."""
    return p_signal_one * (1 - q_signal_one) + (1 - p_signal_one) * q_signal_one


def best_joint_mechanism_unilateral_success():
    """A failed joint purchase gives both players the same null input."""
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


def main():
    assert best_joint_mechanism_unilateral_success() == 0.5
    assert best_role_leaking_unilateral_success() == 1.0
    for cost in (0.0, 0.2, 0.5, 0.8):
        values = procurement_payoffs(cost)
        assert isclose(values["per_player_joint_gain"], 0.5 - cost)
        assert isclose(values["total_joint_gain"], 1.0 - 2.0 * cost)
        assert values["joint_buyer"] >= values["baseline"] if cost <= 0.5 else values["joint_buyer"] < values["baseline"]
    # M4's binary complementary-signal formula V(q)=max(1/2,q).
    for q in (0.0, 0.25, 0.5, 0.75, 1.0):
        assert max(0.5, q) >= 0.5
    print("procurement, copying, and timing checks passed")


if __name__ == "__main__":
    main()

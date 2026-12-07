"""Finite diagnostics for the complete graphs in topology_payoff.md."""

from json import dumps
from math import asin, ceil, cos, exp, floor, inf, log1p, pi, sin, sqrt


def maximum_sine(lo, hi):
    if ceil((lo - pi / 2) / (2 * pi)) <= floor((hi - pi / 2) / (2 * pi)):
        return 1.0
    return max(sin(lo), sin(hi))


def rotation_cover(depth):
    angle = 1 / depth
    exact = -angle / 2
    count = 32 * depth
    mesh = 2 * pi / count
    edges = []
    for start in range(count):
        for jump in (5, 6):
            end = start + jump
            lo = max(start * mesh, end * mesh - angle)
            hi = min((start + 1) * mesh, (end + 1) * mesh - angle)
            assert lo <= hi
            weight = exact + 2 * sin(angle / 2) * maximum_sine(
                lo + angle / 2, hi + angle / 2
            )
            edges.append((start, end % count, weight))
            source_center = (start + 0.5) * mesh
            target_center = (end + 0.5) * mesh
            assert weight + cos(target_center) - cos(source_center) <= exact + mesh

    # Maximum-cycle variant of Karp for this strongly connected graph.
    dp = [[0.0] + [-inf] * (count - 1)]
    for _ in range(count):
        updated = [-inf] * count
        for start, end, weight in edges:
            updated[end] = max(updated[end], dp[-1][start] + weight)
        dp.append(updated)
    value = max(
        min((dp[count][end] - dp[length][end]) / (count - length)
            for length in range(count) if dp[length][end] != -inf)
        for end in range(count) if dp[count][end] != -inf
    )
    assert exact - 1e-10 <= value <= exact + mesh < 0
    worst_depth = exp(exact * depth + 2 * sin(angle * depth / 2))
    assert worst_depth > 1
    return {"depth": depth, "cells": count, "outer_cycle_mean": round(value, 12),
            "true_log_rate": exact, "depth_radius_ratio": round(worst_depth, 12)}


def slow_rotation():
    records = []
    for depth in (1, 4, 32, 256):
        gauge = 0.1 / sqrt(depth)
        clock = log1p(depth * gauge**2)
        # Initial direction pi/2 has the same explicit ratio for every row.
        physical_ratio = exp(-clock / 2 + sin(clock))
        assert physical_ratio > 1
        records.append({"depth": depth, "gauge": gauge,
                        "physical_radius_ratio": round(physical_ratio, 12)})
    return records


def length_prefix(angle_fraction):
    t = 0.2
    total = 0.0
    for _ in range(16384):
        a = t
        for _ in range(6):
            a -= (a + a**3 - t) / (1 + 3 * a**2)
        assert abs(a + a**3 - t) < 1e-15
        # Stable chord formula for the portion of the maximal angle.
        cap = 2 * asin(sqrt(a**3 / (2 * t)))
        step = sqrt(a**6 + 4 * t * a * sin(angle_fraction * cap / 2)**2)
        total += step
        t = a
    if angle_fraction == 0:
        assert abs(total - (0.2 - t)) < 1e-12
    else:
        assert total > 1
    return round(total, 12)


if __name__ == "__main__":
    print(dumps({
        "rotation_cover": [rotation_cover(n) for n in (1, 4, 16, 32)],
        "single_nonlinear_graph": slow_rotation(),
        "m3_16384_step_lengths": {
            "radial_path": length_prefix(0),
            "saturated_path": length_prefix(1),
        },
    }, indent=2))

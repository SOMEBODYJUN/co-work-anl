"""Check signed lattices in separate z- and quotient coordinates, and local divisor costs."""
from fractions import Fraction as Q
from itertools import product
from math import ceil, floor, gcd
import json


def quotient_coefficients(k, ms, mb, mr, opposite):
    half = Q(1, 2) if opposite else 0
    return (floor(Q(k * (ms - 1), 2 * ms) + half),
            floor(Q(k * (mb - 1), 2 * mb) - half),
            -ceil(Q(k, 2 * mr)))


def direct_signed(k, ms, mb, mr, sign):
    a, b, l = (k * (m - 1) // m for m in (ms, mb, mr))
    top = 2 * (a + b + l - k)
    result = 0
    for j in range(top + 1):
        if (j - k - l) % 2 or j > top - j:
            continue
        if j < top - j or (-1) ** a == sign:
            result += 1
    return result


def signed_spaces():
    families = ((3, 6, 1), (5, 10, 1), (3, 3, 3), (3, 1, 3), (3, 3, 1), (7, 7, 1))
    comparisons = 0
    low = {}
    for family in families:
        first = []
        for k in range(97):
            dims = []
            for sign in (1, -1):
                degree = sum(quotient_coefficients(k, *family, opposite=sign == -1))
                a = direct_signed(k, *family, sign)
                assert a == max(0, 1 + degree)
                dims.append(a)
                comparisons += 1
            if k <= 8:
                first.append(dims)
        low[str(family)] = first
    return {"z_polynomial_vs_quotient_lattices": comparisons, "degrees_zero_through_eight_R_G": low}


def local_weight(weight, shift):
    period = weight.denominator
    residues = [(k, floor(k * weight) - floor((k - 1) * weight + shift))
                for k in range(period)]
    bound = max(value for _, value in residues)
    extremal = [k for k, value in residues if value == bound]
    extra = any((k * weight).denominator != 1 for k in extremal)
    return {"scalar_minimum_order": bound, "symbol_minimum_order": bound + int(extra),
            "extremal_residues": extremal}


def derivation():
    weights = [Q(1, 3), Q(5, 12), Q(-1, 2)]
    results = {}
    for tag, shifts in (("ring", [0, 0, 0]), ("conductor", [Q(1, 2), Q(-1, 2), 0])):
        rows = [local_weight(d, e) for d, e in zip(weights, shifts)]
        assert sum(x["symbol_minimum_order"] for x in rows) > 2
        assert sum(x["scalar_minimum_order"] for x in rows) > 0
        results[tag] = rows
    return results


def geometry():
    # Reduced Z-coefficients in the order (A,B+,B-); a general fibre is stored separately.
    horizontal = (1, 1, -5)
    norm_correction = (1, 4, -2)
    claimed = tuple(x + y for x, y in zip(horizontal, norm_correction))
    assert claimed == (2, 5, -7)
    assert (claimed[0], claimed[1], claimed[2] + 12) == (2, 5, 5)
    mixed = {}
    for m in range(3, 24, 2):
        n = 2 * m
        assert gcd(m - 2, n) == 1
        genus = 1 + (-2 * n + 2 * (n - 2) + 2 * (n - 1)) // 2
        assert genus == 2 * m - 2
        k = Q(2 * m - 3, m)
        if m == 3:
            assert k > Q(2, m)
        else:
            assert k > Q(4, m)
        mixed[str(m)] = [str(k), str(Q(4, m)), m - 1]
    # Six triples: list possible s-coefficients of a vertical M once the
    # obligatory r-orbit has exhausted the entire discriminant degree.
    possible = [(x,y) for x,y in product(range(3), repeat=2)
                if (2*x-4)%3==0 and (2*y-4)%3==0]
    assert possible == [(2,2)] and all((x+y)%3 != 2 for x,y in possible)
    return {"horizontal_character_divisor": horizontal, "exact_norm": claimed,
            "mixed_orbifold_degree_four_ramification_genus_of_quotient": mixed,
            "six_triples_remaining_s_residues": possible}


if __name__ == "__main__":
    print(json.dumps({"signed_spaces": signed_spaces(), "local_derivations": derivation(),
                      "geometric_divisors": geometry()}, indent=2))

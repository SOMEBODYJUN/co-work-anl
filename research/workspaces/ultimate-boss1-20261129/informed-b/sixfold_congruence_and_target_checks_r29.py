"""Exact arithmetic supplements to the diagonal sixfold proof, informed-b 029."""

import json
from itertools import product
from math import gcd, isqrt


def pairing(form, left, right):
    a, b, d = form
    x, y = left
    z, w = right
    return a * x * z + b * (x * w + y * z) + d * y * w


def pullback(form, first, second):
    return (pairing(form, first, first), pairing(form, first, second),
            pairing(form, second, second))


def chamber_coordinates(form):
    a, b, d = form
    return a - 2 * b, d - b, b


def degree_two_coefficients(evaluate):
    """Recover the coefficients of 1, r, c, r^2, r*c, c^2 exactly."""
    constant = evaluate(0, 0)
    r_plus, r_minus = evaluate(1, 0), evaluate(-1, 0)
    c_plus, c_minus = evaluate(0, 1), evaluate(0, -1)
    linear_r = (r_plus - r_minus) // 2
    linear_c = (c_plus - c_minus) // 2
    square_r = (r_plus + r_minus) // 2 - constant
    square_c = (c_plus + c_minus) // 2 - constant
    mixed = evaluate(1, 1) - r_plus - c_plus + constant
    return [constant, linear_r, linear_c, square_r, mixed, square_c]


def certify_shortest_identity():
    result = []
    for form in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
        a, b, d = form
        left = degree_two_coefficients(
            lambda r, c: pairing(form, (r, c), (r, c)) - a)
        right = degree_two_coefficients(
            lambda r, c: (a - 2 * b) * (r*r - 1) + (d - b) * c*c
            + b * ((r+c)**2 + r*r - 2))
        assert left == right
        result.append(left)
    assert result == [[-1, 0, 0, 1, 0, 0],
                      [0, 0, 0, 0, 2, 0],
                      [0, 0, 0, 0, 0, 1]]
    return result


def bezout(a, b):
    old_r, new_r = abs(a), abs(b)
    old_s, new_s, old_t, new_t = 1, 0, 0, 1
    while new_r:
        quotient = old_r // new_r
        old_r, new_r = new_r, old_r - quotient * new_r
        old_s, new_s = new_s, old_s - quotient * new_s
        old_t, new_t = new_t, old_t - quotient * new_t
    assert old_r == 1
    return old_s if a >= 0 else -old_s, old_t if b >= 0 else -old_t


def reduce_with_first(form, first):
    r, c = first
    assert r % 2 == 1 and c % 2 == 0 and gcd(r, c) == 1
    h, k = bezout(r, c)
    second = (-k, h)
    alpha, beta, _ = pullback(form, first, second)
    if alpha:
        shift = -((2 * beta + alpha) // (2 * alpha))
        second = (second[0] + shift*r, second[1] + shift*c)
        if pairing(form, first, second) < 0:
            second = (-second[0], -second[1])
    assert abs(r * second[1] - c * second[0]) == 1
    reduced = pullback(form, first, second)
    assert min(chamber_coordinates(reduced)) >= 0
    return reduced


def bounded_positive_reduction():
    count = 0
    for a, b, d in product(range(1, 9), range(-8, 9), range(1, 9)):
        determinant = a*d - b*b
        if determinant <= 0:
            continue
        # lambda_min >= det/trace, and e1 already has value a.
        bound = isqrt(a * (a+d) // determinant)
        eligible = ((r, c) for r, c in product(range(-bound, bound+1), repeat=2)
                    if r % 2 == 1 and c % 2 == 0 and gcd(r, c) == 1)
        form = (a, b, d)
        first = min(eligible, key=lambda w: (pairing(form, w, w), w))
        reduce_with_first(form, first)
        count += 1
    return count


def bounded_cusp_reduction():
    counts = {"even_a": 0, "odd_a": 0}
    for a, b in product(range(-12, 13), repeat=2):
        if gcd(a, b) != 1:
            continue
        if a % 2 == 0:
            first, expected, parity = (b, -a), (0, 0, 1), "even_a"
        else:
            r, c = bezout(a, b)
            shift = c % 2
            first = (r + shift*b, c - shift*a)
            expected, parity = (1, 0, 0), "odd_a"
        reduced = reduce_with_first((a*a, a*b, b*b), first)
        assert reduced == expected
        counts[parity] += 1
    return counts


def check_interior_translates():
    matrices = [(r, s, c, v) for r, s, c, v in product(range(-6, 7), repeat=4)
                if r % 2 == 1 and c % 2 == 0 and abs(r*v-s*c) == 1]
    central = {(1, 0, 0, 1), (-1, 0, 0, -1)}
    forms = [(x+2*z, z, y+z) for x, y, z in product(range(1, 5), repeat=3)]
    for form in forms:
        hits = set()
        for r, s, c, v in matrices:
            changed = pullback(form, (r, c), (s, v))
            if min(chamber_coordinates(changed)) >= 0:
                hits.add((r, s, c, v))
        assert hits == central
    return {"strictly_interior_forms": len(forms), "allowed_matrices": len(matrices),
            "closed_chamber_hits_per_form": len(central)}


def mod_two_orbits():
    full = [matrix for matrix in product(range(2), repeat=4)
            if (matrix[0]*matrix[3] - matrix[1]*matrix[2]) % 2]
    stabilizer = [(r,s,c,v) for r,s,c,v in full if (r,c) == (1,0)]
    orbits = {tuple(sorted({((a*r+b*c) % 2, (a*s+b*v) % 2)
                            for r,s,c,v in stabilizer}))
              for a,b in [(0,1),(1,0),(1,1)]}
    assert orbits == {((0, 1),), ((1, 0), (1, 1))}
    return {"group_size": len(full), "stabilizer_size": len(stabilizer),
            "row_orbits": sorted(orbits)}


def all_base_counts():
    curves = {"U": set(), "V": {"conic"}, "W": {"wall"},
              "point": {"conic", "wall", "other"}}
    counts = {}
    for base, contracted in curves.items():
        regular = [f for f, fibre_tests in curves.items() if fibre_tests <= contracted]
        weak = ["U", "U+", "W"] if "wall" in contracted else ["U"]
        counts[base] = {"regular_first_factors": regular, "weak_first_factors": weak,
                        "regular_counts_for_kernel_dimensions_0_1_2":
                        [len(regular)*n for n in (1, 2, 4)]}
    assert counts["point"]["regular_counts_for_kernel_dimensions_0_1_2"][-1] == 16
    assert counts["W"]["regular_counts_for_kernel_dimensions_0_1_2"][1] == 4
    assert len(counts["W"]["weak_first_factors"]) == 3
    return counts


def main():
    rays = ((1,0,0), (0,0,1), (2,1,1))
    inverse_check = [chamber_coordinates(ray) for ray in rays]
    assert inverse_check == [(1,0,0),(0,1,0),(0,0,1)]
    result = {
        "facet_coordinates_on_the_three_rays": inverse_check,
        "shortest_identity_coefficients_in_alpha_beta_gamma": certify_shortest_identity(),
        "mod_two": mod_two_orbits(),
        "positive_integral_forms_reduced_in_the_stated_box": bounded_positive_reduction(),
        "primitive_rows_with_coordinates_at_most_12_reduced": bounded_cusp_reduction(),
        "bounded_strong_separation": check_interior_translates(),
        "target_counts_from_geometric_factorization_relations": all_base_counts(),
        "scope": "Exact coefficient identities and finite tests; the manuscript proves exhaustion."
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

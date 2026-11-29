"""Finite arithmetic checks for A016. All projective-variety assertions are proved in the manuscript."""

from functools import cache
from itertools import permutations, product
from math import lcm


def subset_sums(weights, angular):
    return tuple(
        sum(a * x for j, (a, x) in enumerate(zip(weights, angular)) if mask & (1 << j))
        for mask in range(1 << len(weights))
    )


def region_representatives(weights):
    size = len(weights)
    full = (1 << size) - 1
    representatives = {}
    for angular in product(range(1, 4), repeat=size):
        sums = subset_sums(weights, angular)
        top = min(sums[full ^ (1 << j)] for j in range(size))
        # t is a half integer. Record which subset sums are strictly below t.
        for twice_t in range(-1, 2 * top, 2):
            small = tuple(2 * value < twice_t for value in sums)
            representatives.setdefault(small, (angular, twice_t))
    if size == 3:
        # Rationally rescale coordinates to realize each possible singleton pattern.
        scale = lcm(*weights)
        for effective_weights in product((3, 8), repeat=3):
            angular = tuple(scale * y // a for y, a in zip(effective_weights, weights))
            twice_t = 8 * scale
            sums = subset_sums(weights, angular)
            assert all(2 * value != twice_t for value in sums)
            small = tuple(2 * value < twice_t for value in sums)
            representatives.setdefault(small, (angular, twice_t))
        assert len(representatives) == 9
    return representatives


def supports_and_edges(weights, below):
    size = len(weights)
    supports = []
    for flags in product(range(3), repeat=size):
        # 0 means only u, 1 means only v, 2 means both.
        forced = sum(1 << j for j, f in enumerate(flags) if f == 1)
        possible = sum(1 << j for j, f in enumerate(flags) if f)
        if below[forced] and not below[possible]:
            supports.append((forced, possible))
    edges = []
    for mask, larger in supports:
        diff = mask ^ larger
        if diff.bit_count() == 1:
            k = diff.bit_length() - 1
            edges.append((mask, weights[k]))
    return supports, edges


@cache
def attainable(weights, angular, forced, possible, scale):
    # Independent bounded integer-knapsack enumeration at z=0.
    shifts = {0}
    for j, a in enumerate(weights):
        bit = 1 << j
        cap = scale * angular[j]
        if forced & bit:
            shifts = {n + a * cap for n in shifts}
        elif possible & bit:
            shifts = {n + a * k for n in shifts for k in range(cap + 1)}
    return shifts


def check_regions(weights):
    reps = region_representatives(weights)
    model_pairs = 0
    support_tests = 0
    obstructed = 0
    index_multiple = lcm(*weights)
    for below in reps:
        supports, edges = supports_and_edges(weights, below)
        for angular in product(range(3), repeat=len(weights)):
            sums = subset_sums(weights, angular)
            floor = max((n for flag, n in zip(below, sums) if flag), default=-1)
            ceiling = min(n for flag, n in zip(below, sums) if not flag)
            for t in range(floor, ceiling + 1):
                model_pairs += 1
                cartier = all((t - sums[mask]) % a == 0 for mask, a in edges)
                generated = True
                for forced, possible in supports:
                    generated &= t in attainable(weights, angular, forced, possible, 1)
                    assert index_multiple * t in attainable(
                        weights, angular, forced, possible, index_multiple
                    )
                    support_tests += 1
                assert generated == cartier
                obstructed += not cartier
    assert obstructed > 0
    print(
        f"weights={weights}, sampled chambers={len(reps)}, closed integral class/chamber pairs="
        f"{model_pairs}, z=0 support tests={support_tests}, non-Cartier classes among pairs={obstructed}."
    )
    # On the entire first chamber the only crossed edges start at the empty set.
    first = next(small for small in reps if sum(small) == 1 and small[0])
    _, edges = supports_and_edges(weights, first)
    assert sorted(edges) == sorted((0, a) for a in weights)
    assert all(all(t % a == 0 for _, a in edges) == (t % index_multiple == 0)
               for t in range(2 * index_multiple + 1))
    attainable.cache_clear()


def change(weights, base_degree, old_slot, new_slot, angular, t):
    coefficient = angular[new_slot]
    updated = {k: v + coefficient for k, v in angular.items() if k != new_slot}
    updated[old_slot] = -coefficient
    updated_t = t - (base_degree + weights[old_slot] + weights[new_slot]) * coefficient
    return updated, updated_t


def check_markings():
    count = 0
    triangles = 0
    for given_weights in ((1, 2, 3), (2, 4, 6), (2, 3, 1, 1), (2, 3, 5, 7, 11)):
        m = len(given_weights) + 5
        weights = given_weights + (0,) * (m + 1 - len(given_weights))
        for b in (1, 2, 5):
            for i, j in permutations(range(m + 1), 2):
                for q in range(3):
                    x = {k: (k - q) * (-1) ** k for k in range(m + 1) if k != i}
                    t = -3 + q
                    new_x, new_t = change(weights, b, i, j, x, t)
                    assert sum(new_x.values()) - sum(x.values()) == (m - 3) * x[j]
                    assert change(weights, b, j, i, new_x, new_t) == (x, t)
                    count += 1
            for i in range(m + 1):
                slots = [k for k in range(m + 1) if k != i]
                a, aa, c, cc = slots[:4]
                for initial in (a, c):
                    x = {k: int(k == initial) for k in slots}
                    t = 0
                    path = [i, c, cc, i, a, aa, i]
                    for source, target in zip(path, path[1:]):
                        x, t = change(weights, b, source, target, x, t)
                    assert (x[a] + x[aa], x[c] + x[cc]) == (
                        (-1, 4) if initial == a else (-4, 15)
                    )
                    triangles += 1
    print(f"Kernel forward-inverse and height identities on {count} integral cases; "
          f"two-triangle columns on {triangles} cases give trace 14, determinant 1.")


def check_nilpotent():
    # On z=0 and U_1=1 use an invariant factor with weights
    # +r for the unit, +(r+1) for U, and -1 for V.
    def has_wall_factor(r, i, j):
        return any(r * e + (r + 1) * f == g
                   for e in range(j // r + 1)
                   for f in range(i + 1)
                   for g in range(1, j + 1))

    for r in range(2, 41):
        assert lcm(r, r + 1, 1, 1) == r * (r + 1)
        assert (r + 1 - 1) % r == 0
        assert not has_wall_factor(r, r - 1, r - 1)
        assert has_wall_factor(r, r, r)
        sums = subset_sums((r, r + 1, 1, 1), (1, 1, 3*r + 1, 5*r + 1))
        assert [mask for mask, t in enumerate(sums) if t == 2*r + 1] == [3]
        assert 2*r + 1 < min(sums[15 ^ (1 << j)] for j in range(4))
    print("Weights (r,r+1,1,1) for 2<=r<=40: unique internal wall 2r+1, "
          "(UV)^(r-1) survives the monomial ideal, (UV)^r vanishes; first index r(r+1).")


if __name__ == "__main__":
    for sample in ((1, 2, 3), (2, 4, 6), (2, 3, 1, 1)):
        check_regions(sample)
    check_markings()
    check_nilpotent()

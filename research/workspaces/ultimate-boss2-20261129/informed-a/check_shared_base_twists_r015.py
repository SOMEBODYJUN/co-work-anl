"""Exact finite checks for the three-twist examples in the A015 manuscript."""

from itertools import combinations, product


def subsets(indices):
    return tuple(
        selection
        for size in range(len(indices) + 1)
        for selection in combinations(indices, size)
    )


def subset_weight(weights, selection):
    return sum(weights[j] for j in selection)


def signs(weights, height, selections):
    return tuple(subset_weight(weights, selection) - height for selection in selections)


def possible_b_exponents(coordinates, weights):
    """Enumerate sums of b-exponents of nonzero angular monomials."""
    sums = {0}
    for coordinate, weight in zip(coordinates, weights):
        if coordinate == "a":
            choices = (0,)
        elif coordinate == "b":
            choices = (weight,)
        else:
            choices = range(weight + 1)
        sums = {old + added for old in sums for added in choices}
    return sums


def admits_monomial(exponents, height, has_base_coordinate):
    if has_base_coordinate:
        return any(total >= height for total in exponents)
    return height in exponents


def witness_list(twist_count):
    indices = tuple(range(twist_count))
    yield (1,) * twist_count, -1
    selections = subsets(indices) if twist_count == 3 else ((),)
    for below in selections:
        yield tuple(3 if index in below else 8 for index in indices), 4


def check_chambers(twist_count):
    indices = tuple(range(twist_count))
    selections = subsets(indices)
    strata = tuple(product(("a", "b", "ab"), repeat=twist_count))
    chambers = []
    for weights, height in witness_list(twist_count):
        side = signs(weights, height, selections)
        assert all(side)
        assert all(subset_weight(weights, tuple(k for k in indices if k != j)) > height
                   for j in indices)
        stable = []
        for coordinates in strata:
            sums = possible_b_exponents(coordinates, weights)
            for base in (False, True):
                if admits_monomial(sums, height, base):
                    stable.append((coordinates, base))
        chambers.append((side, tuple(stable)))
    assert len({tuple(v > 0 for v in side) for side, _ in chambers}) == len(chambers)

    tested = 0
    for weights in product(range(5), repeat=twist_count):
        exponents = {coords: possible_b_exponents(coords, weights) for coords in strata}
        for height in range(-3, sum(weights) + 4):
            inequalities = signs(weights, height, selections)
            for side, stable in chambers:
                in_closure = all(a * b >= 0 for a, b in zip(side, inequalities))
                generated = all(admits_monomial(exponents[coords], height, base)
                                for coords, base in stable)
                assert in_closure == generated, (weights, height, side)
                tested += 1
    return len(chambers), tested


def check_degrees():
    tested = 0
    for twist_count in range(3, 9):
        slot_bound = twist_count + 5
        slots = tuple(range(slot_bound + 1))
        for omitted, changed in product(slots, repeat=2):
            if omitted == changed:
                continue
            visible = tuple(j for j in slots if j != omitted)
            x = {j: ((3 * j + omitted) % 13) - 6 for j in visible}
            source_y = 2 * changed - 5
            base_degree = 1 + int(omitted < twist_count) + int(changed < twist_count)
            changed_x = {j: v + x[changed] for j, v in x.items() if j != changed}
            changed_x[omitted] = -x[changed]
            changed_y = source_y + base_degree * x[changed]
            assert sum(changed_x.values()) - sum(x.values()) == (slot_bound - 3) * x[changed]
            returned = {j: v + changed_x[omitted] for j, v in changed_x.items() if j != omitted}
            returned[changed] = -changed_x[omitted]
            assert returned == x and changed_y + base_degree * changed_x[omitted] == source_y
            assert sum(j >= twist_count for j in slots if j not in (omitted, changed)) >= 4
            tested += 1
    return tested


if __name__ == "__main__":
    for twist_count in (2, 3):
        chambers, tests = check_chambers(twist_count)
        print(f"{twist_count} visible twists: {chambers} chambers; "
              f"{tests} integral character / chamber generation checks")
    print(f"{check_degrees()} oriented old kernel changes checked for p=3,...,8 at m=p+5")
    print("First ordinary omission at p=3: P^2 and P^2; "
          "all model entries for m=8: 6*9+3*2=60")

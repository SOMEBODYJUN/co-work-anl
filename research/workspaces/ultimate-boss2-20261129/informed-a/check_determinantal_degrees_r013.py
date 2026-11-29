"""Exact Chow-ring check of the binary sevenfold and the synchronized degree."""
from collections import defaultdict
from functools import lru_cache

import sympy as sp


ANGULAR_SLOTS = 5
TOP_MASK = (1 << ANGULAR_SLOTS) - 1
DIMENSION = 7
BASIS = tuple(tuple(int(i == j) for i in range(6)) for j in range(6))


def linear(base):
    """The sum of the five visible hyperplanes plus base times the base line."""
    return (1, 1, 1, 1, 1, base)


def multiply_class(polynomial, divisor, twisted_visible):
    result = defaultdict(int)
    for (mask, base_power), coefficient in polynomial.items():
        if base_power < 4:
            result[mask, base_power + 1] += coefficient * divisor[-1]
        for slot in range(ANGULAR_SLOTS):
            if not divisor[slot]:
                continue
            bit = 1 << slot
            if not mask & bit:
                result[mask | bit, base_power] += coefficient * divisor[slot]
            elif slot == twisted_visible and base_power < 4:
                # In the visible ruled line bundle, H^2 = z H.
                result[mask, base_power + 1] += coefficient * divisor[slot]
    return {exponent: value for exponent, value in result.items() if value}


@lru_cache(maxsize=None)
def intersection(template, factors):
    if template == "product":
        rows, twisted = (linear(0), linear(0)), None
    elif template == "twist omitted":
        rows, twisted = (linear(2), linear(3)), None
    elif template == "twist visible":
        rows, twisted = (linear(2), linear(2)), 0
    else:
        raise ValueError(template)
    assert len(factors) == DIMENSION
    polynomial = {(0, 0): 1}
    for divisor in rows + factors:
        polynomial = multiply_class(polynomial, divisor, twisted)
    return polynomial.get((TOP_MASK, 4), 0)


def degree(template, factors):
    return intersection(template, tuple(sorted(factors)))


def check_synchronized_degree():
    polarization = linear(25)
    target = sp.Matrix([
        degree("product", (axis,) + (polarization,) * 6) for axis in BASIS
    ])
    assert len(set(target[:5])) == 1
    print("Product target (each angular degree, base degree):", target[0], target[-1])
    for template in ("twist omitted", "twist visible"):
        pairing = sp.Matrix([
            [degree(template, (a, b) + (polarization,) * 5) for b in BASIS]
            for a in BASIS
        ])
        last_factor = pairing.inv() * target
        assert all(x > 0 for x in last_factor)
        assert pairing * last_factor == target
        print(template, "last rational ample factor", tuple(last_factor))

    # These are the exact changes on total-space divisor coordinates, with
    # twists L = 2z and c_0 = z; signed samples check also the reverse marking.
    angular_degree, base_degree = target[0], target[-1]
    for omitted in range(6):
        for changed in range(6):
            if omitted == changed:
                continue
            x = {slot: 3 - 2 * slot for slot in range(6) if slot != omitted}
            y = -7
            coeff = x[changed]
            twist = 2 + int(0 in (omitted, changed))
            after = {slot: val + coeff for slot, val in x.items() if slot != changed}
            after[omitted] = -coeff
            after_base = y + coeff * twist
            difference = (sum(after.values()) - sum(x.values())) * angular_degree
            difference += (after_base - y) * base_degree
            assert difference == coeff * (2 * angular_degree + twist * base_degree)
            restored = {slot: val + after[omitted] for slot, val in after.items()
                        if slot != omitted}
            restored[changed] = -after[omitted]
            assert restored == x and after_base + after[omitted] * twist == y
    print("All 30 oriented kernel changes recover the degree formula and inverse.")
    loop = sp.Matrix([[-1, -4], [4, 15]])
    assert loop.det() == 1 and loop.trace() == 14
    print("Two actual disjoint triangles on pair sums:", loop.charpoly().as_expr())


if __name__ == "__main__":
    check_synchronized_degree()

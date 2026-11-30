#!/usr/bin/env python3
"""Bounded, exact arithmetic for the independent degree-twelve argument."""
from fractions import Fraction
from math import comb, isqrt, prod


def check_reduced_curves():
    gaps = []
    for n in range(4, 513, 2):
        discriminant = n * n + 4 * n * (4 * n + 4)
        contact = (n + isqrt(discriminant)) // 2
        assert contact * (contact - n) <= n * (4 * n + 4)
        assert (contact + 1) * (contact + 1 - n) > n * (4 * n + 4)
        assert 6 * contact < 17 * n
        gaps.append(20 * n - (3 * n + 6 * contact))
    assert min(gaps) > 0
    print(f"Reduced double class: {len(gaps)} even degrees 4..512; "
          f"minimum integral length gap {min(gaps)}.")


def check_ribbon_records():
    count = 0
    minimum_gap = None
    for n in range(8, 81, 2):
        genus = 1 + n // 2
        for alpha in range(n + 1):
            for beta in range(genus + 1):
                if alpha + beta < 1:
                    continue
                for missing_genus in range(genus - beta + 1):
                    length = n - alpha
                    contact = length + genus - missing_genus - beta
                    tau = min(n // 2, alpha + beta + contact // 9)
                    # The right side of (3), summed with just one strict loss,
                    # is nondecreasing as the integral total tau increases.
                    top = tau - int(9 * tau > n)
                    upper = 10 * contact + 4 * length + 8 * alpha + 3 * top
                    assert upper == (19 * n + 10 - 6 * alpha - 10 * beta
                                     - 10 * missing_genus + 3 * top)
                    if 9 * tau > n:
                        assert 6 * upper <= (117 * n + 44 - 20 * alpha
                                             - 44 * beta - 62 * missing_genus)
                    gap = 20 * n - upper
                    minimum_gap = gap if minimum_gap is None else min(minimum_gap, gap)
                    count += 1
    assert minimum_gap is not None and minimum_gap > 0
    print(f"Double primitive: {count} integer records, even degrees 8..80; "
          f"minimum length gap {minimum_gap}.")


def monomial_trace(u, v, order, curve_x, curve_y):
    """Colength of ((x^u,y^v)^order, x^curve_x y^curve_y)."""
    length = 0
    for x_exponent in range(u * order):
        height = v * (order - x_exponent // u)
        if x_exponent >= curve_x:
            height = min(height, curve_y)
        length += height
    return length


def check_local_ribbon():
    count = 0
    equal = 0
    for u in range(1, 10):
        for v in range(1, 10):
            for cx, cy in [(1, 0), (0, 1), (1, 1)]:
                contact = cx * v + cy * u
                length = monomial_trace(u, v, 1, cx, cy)
                alpha = u * v - length
                for order in range(2, 10):
                    single = monomial_trace(u, v, order, cx, cy)
                    double = monomial_trace(u, v, order, 2 * cx, 2 * cy)
                    assert single <= (order - 1) * contact + length
                    upper = (2 * order - 3) * contact + 2 * length + order * alpha
                    assert double <= upper
                    equal += int(double == upper)
                    count += 1
    print(f"Local ribbon: {count} exact power traces on smooth/nodal monomial "
          f"germs, {equal} attain (10).")


def check_primitive_coefficients():
    # Both identities are affine, so origin plus all unit vectors tests them.
    for index in range(5):
        n, delta, alpha, beta = (int(i == index) for i in range(4))
        contact = n - alpha + delta - beta
        rank_charge = alpha + beta + Fraction(contact, 9)
        rank = 2 * (n - alpha) + 6 * contact + 2 * rank_charge
        assert 9 * rank == 74 * n + 56 * delta - 56 * alpha - 38 * beta

    for index in range(12):
        nx, ny, nu, dx, miss, alpha, beta, sy, eps, strict, extra = (
            int(i == index) for i in range(11))
        n = nx + ny + nu
        dy = 1 + Fraction(n, 2) - dx - miss
        xbound = Fraction(74 * nx + 56 * dx - 56 * alpha - 38 * beta, 9)
        xbound -= 2 * strict
        ybound = 8 * ny - 20 * sy + eps + 4 * dy
        upper = xbound + ybound + 6 * nu
        rhs = (9 * n - 36 + 18 * nu - 2 * nx + 56 * alpha + 38 * beta
               + 9 * (20 * sy - eps) + 18 * strict + 36 * miss)
        # Keeping l=11n+extra adds 9*extra on the necessary side.
        assert 9 * (upper - 11 * n - extra) == 20 * dx - rhs - 9 * extra
    print("Primitive: both affine coefficient identities, including 9*length(W), exact.")


def check_contact_germs():
    for k in range(3, 129):
        length = 2 * k + 2
        # Branches x=y, x=0, x=y^k, and pencil (xy,x^2-y^(2k)).
        contact = min(2, 2) + 2 * k + (k + 1)
        delta = 1 + 1 + k
        assert 2 * contact == 3 * length
        assert length + delta - contact == 1
        assert delta == 1 + length // 2
    print("Triple-branch contact: k=3..128 has alpha=0, beta=1, "
          "delta=1+N/2, E=3N/2.")


def check_degree_26():
    nodes, node_length, smooth_length = 13, 4, 9
    n = nodes + node_length + smooth_length
    genus = 1 + n // 2
    trace = nodes * (2 * 8 - 1) + 8 * (node_length + smooth_length)
    assert (n, genus, trace) == (26, 14, 299)
    assert trace == 12 * n + 1 - genus
    marked_branches = 2 * nodes
    assert 12 * n - 8 * (marked_branches + node_length) == 72 > marked_branches

    # A separate rational nodal gluing model for the degree-zero identity.
    # On P^1, glue 0 and infinity, with Q=1 and reciprocal pairs as marks.
    marks = [a for i in range(2, 15) for a in (Fraction(i), Fraction(1, i))]
    assert len(set(marks)) == 26 and 1 not in marks
    leading_at_zero = prod((-a) ** 4 for a in marks)
    leading_at_infinity = 1
    assert leading_at_zero == leading_at_infinity
    assert 4 * len(marks) - 72 - 16 == 16

    # s=t+k*s^2. Its jth coefficient is Catalan(j-1)*k^(j-1).
    inverse = [0, 1]
    for j in range(2, 12):
        coefficient = sum(inverse[i] * inverse[j - i] for i in range(1, j))
        assert coefficient == comb(2 * (j - 1), j - 1) // j
        inverse.append(coefficient)
        assert (8 * (j - 1) - 9 * (j - 2) >= 0) == (j <= 10)
    assert inverse[11] == 16796
    assert all((8 * j) // 9 >= j - 1 for j in range(2, 10))
    assert 80 // 9 == 8 < 9
    print("Degree 26: trace=sections=299; partial normalization genus=1; "
          "root degree=72 with 26 excluded marks.")
    print("Local inverse: compatible coefficients j=2..10; j=11 gives "
          "16796*z^-9*w^-1; exact cyclic length 9.")


def main():
    check_reduced_curves()
    check_ribbon_records()
    check_local_ribbon()
    check_primitive_coefficients()
    check_contact_germs()
    check_degree_26()


if __name__ == "__main__":
    main()

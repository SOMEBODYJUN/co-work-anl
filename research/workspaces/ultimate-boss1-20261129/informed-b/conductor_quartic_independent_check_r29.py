"""Independent shifted-basis polynomial-identity and signed-divisor checks for A28."""

from fractions import Fraction
from itertools import permutations
import json


def floors(orders, k):
    return [k * (m - 1) // m for m in orders]


def dimension(orders, k):
    return max(0, 1 - 2*k + sum(floors(orders, k)))


def product_factor(orders, k, h):
    """Numerator correction in z=x+1 for poles at x=0,1,infinity."""
    a, b, _ = [w - u - v for w, u, v in zip(
        floors(orders, k+h), floors(orders, k), floors(orders, h))]
    coeffs = [1]
    for root in [1]*a + [2]*b:
        next_coeffs = [0] * (len(coeffs) + 1)
        for t, c in enumerate(coeffs):
            next_coeffs[t] -= root*c
            next_coeffs[t+1] += c
        coeffs = next_coeffs
    return coeffs


def evaluation(coeffs, z):
    return sum(c * z**i for i, c in enumerate(coeffs))


def cancel(row, pivots):
    for pivot, vector in sorted(pivots.items()):
        coefficient = row[pivot]
        if coefficient:
            for index in range(pivot, len(row)):
                row[index] -= coefficient * vector[index]
    return row


def independent_rank_test(orders, cap):
    # Unknown d_k(z^i) as a polynomial in the shifted basis of R_{k-1}.
    keys = [(k,i,j) for k in range(2,cap+1,2)
            for i in range(dimension(orders,k))
            for j in range(dimension(orders,k-1))]
    column = {key: index for index, key in enumerate(keys)}
    assert dimension(orders,3) == dimension(orders,4) == 1
    pivots = {}
    for total in range(4, cap+1, 2):
        for k in range(2, total//2+1, 2):
            h = total-k
            for i in range(dimension(orders,k)):
                for j in range(dimension(orders,h)):
                    if k == h and j < i:
                        continue
                    # A relation in R_(total-1) is equivalent to evaluations
                    # at dim(R_(total-1)) distinct points away from all poles.
                    for z in range(3, 3+dimension(orders,total-1)):
                        row = [Fraction(0)]*len(keys)
                        for shift, weight in enumerate(product_factor(orders,k,h)):
                            for out in range(dimension(orders,total-1)):
                                row[column[total,i+j+shift,out]] += weight * z**out
                        for old, mon, other, power in [(k,i,h,j), (h,j,k,i)]:
                            corr = evaluation(product_factor(orders,old-1,other),z)
                            for out in range(dimension(orders,old-1)):
                                row[column[old,mon,out]] -= corr * z**(out+power)
                        cancel(row,pivots)
                        pivot = next((t for t,value in enumerate(row) if value), None)
                        if pivot is not None:
                            pivots[pivot] = [value / row[pivot] for value in row]
    unit = [Fraction(0)]*len(keys)
    unit[column[4,0,0]] = Fraction(1)
    return {"cap": cap, "unknowns": len(keys), "rank": len(pivots),
            "nullity": len(keys)-len(pivots),
            "quartic_functional_in_row_span": not any(cancel(unit,pivots))}


def main():
    results = {}
    for signature, caps in [((3,4,12),(12,14)), ((3,6,6),(12,)), ((3,5,15),(12,14))]:
        rows = {}
        # Exchange infinity with a finite point; the same quartic conclusion
        # must hold even though the product numerator corrections change.
        for order in sorted(set(permutations(signature))):
            rows[str(order)] = [independent_rank_test(order,cap) for cap in caps]
        table = rows[str(signature)]
        assert all(replay == table for replay in rows.values())
        assert table[-1]["quartic_functional_in_row_span"]
        if len(caps) > 1:
            assert not table[0]["quartic_functional_in_row_span"]
        results[str(signature)] = {"order_permutations": len(rows), "exact": table}

    # Vertical divisor coordinates are (F,F_A,F_B,F_C).
    for u in range(3,102,2):
        relations = [(-1,2*u,0,0),(-1,0,2*u,0),(-1,0,0,2)]
        for combination, expected in [((-2,-2,1),(3,-4*u,-4*u,2)),
                                      ((1,1,0),(-2,2*u,2*u,0))]:
            actual = tuple(sum(w*col for w,col in zip(combination,entries))
                           for entries in zip(*relations))
            assert actual == expected
        assert [dimension((2,2*u,2*u),k) for k in range(1,5)] == [0,0,0,1]
    print(json.dumps({"triangle_reconstructions":results,
                      "signed_norm_relation_coefficients":[-2,-2,1],
                      "twice_sign_relation_coefficients":[1,1,0],
                      "odd_pinch_parameters_checked":50},indent=2))


if __name__ == "__main__":
    main()

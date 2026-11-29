"""Replay the scalar truncation in equations (9) and (10) of round020.md.

The variable is a transverse Cartier parameter. Every entry is exact over Q.
This checks a formal fraction identity, not the geometry of a Hodge module.
"""

from fractions import Fraction
from itertools import product


def multiply(left, right):
    size = len(left)
    return [
        sum(left[index] * right[degree - index] for index in range(degree + 1))
        for degree in range(size)
    ]


def inverse(series):
    result = [1 / series[0]]
    for degree in range(1, len(series)):
        previous = sum(
            series[index] * result[degree - index]
            for index in range(1, degree + 1)
        )
        result.append(-previous / series[0])
    return result


def raw_graph_change(order, adjunction, eta, poles, errors):
    one = [Fraction(1)] + [Fraction(0)] * order
    frame_ratio = one.copy()
    frame_ratio[order] = eta
    inverse_frame = inverse(frame_ratio)
    result = one
    for _ in range(adjunction + order):
        result = multiply(result, inverse_frame)
    for pole, error in zip(poles, errors):
        denominator = [pole] + [Fraction(0)] * order
        denominator[order] = -error
        result = multiply(result, [pole * term for term in inverse(denominator)])
    result[0] -= 1
    return result


def main():
    tests = 0
    cancellations = 0
    for coordinates, order, adjunction in product(range(1, 5), range(1, 7), (1, 2, 5)):
        poles = [Fraction((-1) ** i * (i + 2), i + 1) for i in range(coordinates)]
        for signs in product((-1, 0, 1), repeat=coordinates):
            errors = [
                sign * Fraction(i + 4, i + 3) for i, sign in enumerate(signs)
            ]
            tangent = sum((e / pole for e, pole in zip(errors, poles)), Fraction())
            # The final value forces exact cancellation of both nonzero terms
            # whenever the target-derivative sum is nonzero.
            for eta in (Fraction(0), Fraction(-2, 3), tangent / (adjunction + order)):
                result = raw_graph_change(order, adjunction, eta, poles, errors)
                expected = [Fraction(0)] * order + [tangent - (adjunction + order) * eta]
                if result != expected:
                    raise ValueError((coordinates, order, adjunction, poles, errors, eta))
                tests += 1
                if eta and not expected[-1]:
                    cancellations += 1
    print(f"passed {tests} exact fraction identities; {cancellations} nonzero cancellations")


if __name__ == "__main__":
    main()

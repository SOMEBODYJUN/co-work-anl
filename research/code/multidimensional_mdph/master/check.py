"""Exact 2-by-2 checks for M5. Python >=3.10. No randomness or dependencies."""
from fractions import Fraction as F

ONE, ZERO = F(1), F(0)
I = ((ONE, ZERO), (ZERO, ONE))
C = ((F(2), ONE), (ONE, ONE))
epsilon, alpha = F(1, 300), F(13, 10)


def add(A, B, weight=ONE):
    return tuple(tuple(a + weight*b for a, b in zip(x, y)) for x, y in zip(A, B))


def product(A, B):
    return tuple(tuple(sum(x*y for x, y in zip(row, col)) for col in zip(*B))
                 for row in A)


def determinant(A):
    (a, b), (c, d) = A
    return a*d-b*c


def inverse(A):
    (a, b), (c, d) = A
    det = determinant(A)
    return ((d/det, -b/det), (-c/det, a/det))


def positive_definite(A):
    assert A[0][1] == A[1][0]
    return A[0][0] > ZERO and determinant(A) > ZERO


def certificate(sign):
    b = F(sign, 4)
    T = ((F(1, 2), b), (b, F(1, 2)))
    K = inverse(add(inverse(T), I, epsilon))
    M = add(I, K, -ONE)
    assert positive_definite(T) and positive_definite(add(I, T, -ONE))
    assert positive_definite(add(T, K, -ONE)) and positive_definite(K)
    # Congruence with C^1/2 gives I-alpha*A_infinity.
    test = add(inverse(C), M, -alpha)
    if sign == 1:
        linearization = product(C, add(I, T, -ONE))
        assert linearization == ((F(3, 4), ZERO), (F(1, 4), F(1, 4)))
        assert alpha**2 * sum(r[0]**2 for r in linearization) > ONE
        assert positive_definite(add(inverse(C), M, -F(25, 19)))
        assert positive_definite(test)
    else:
        assert determinant(test) < ZERO
        assert alpha-ONE == F(3, 10)
        assert alpha*(alpha-ONE) == F(39, 100)
    print(f'sign={sign:+d}, K11={K[0][0]}, K12={K[0][1]}, det(C^-1-alpha*M)={determinant(test)}')
    return K


if __name__ == '__main__':
    plus, minus = certificate(1), certificate(-1)
    R = ((ONE, ZERO), (ZERO, -ONE))
    assert minus == product(R, product(plus, R))

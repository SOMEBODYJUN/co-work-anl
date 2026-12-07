"""Finite checks for the first DD decoupling-gap model."""

from math import log, sqrt


def c483_bound(L, sigma):
    b = (1 + sqrt(1 + 4 * sigma)) / 2
    return min(L * b, L * sqrt((1 + 2 * sigma) / (1 + L * L)))


L = 1.0
sigma = 3.0 / 4.0
kappa = 1.0 / 2.0
K = c483_bound(L, sigma)
gap = log(K / kappa)

assert K > 1.0
assert gap > 0.0
assert abs(log(kappa) - (log(K) - gap)) < 1e-12

print({
    "L": L,
    "sigma": sigma,
    "K": K,
    "kappa": kappa,
    "log_gap": gap,
    "actual_exponent": log(kappa),
    "recovered_exponent": log(K) - gap,
})

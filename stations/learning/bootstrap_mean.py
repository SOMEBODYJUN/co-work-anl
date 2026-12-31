"""A four-observation experiment following Efron's empirical resampling idea."""
from itertools import product
from math import sqrt
from random import Random
from statistics import fmean, pstdev, stdev

sample = (2, 3, 6, 9)
size = len(sample)
expected = pstdev(sample) / sqrt(size)
distribution = [fmean(row) for row in product(sample, repeat=size)]
exact = pstdev(distribution)
rng = Random(741)
simulated = stdev(fmean(rng.choices(sample, k=size)) for _ in range(50_000))
print(f'n={size}  resamples={len(distribution)}  mean={fmean(sample):.3f}')
print(f'analytic={expected:.6f}  exact={exact:.6f}  Monte Carlo={simulated:.6f}')
print(f'ordinary sample SE={stdev(sample) / sqrt(size):.6f}')
assert abs(exact - expected) < 1e-12
assert abs(simulated - expected) < 0.03

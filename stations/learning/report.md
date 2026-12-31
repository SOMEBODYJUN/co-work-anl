# A four-observation bootstrap experiment

**Question.** How much does the resampled mean vary when the empirical distribution is held fixed?

For the synthetic observations 2, 3, 6 and 9, the empirical mean is 5. Sampling independently with replacement produces $4^4=256$ equally probable ordered samples of size four.

![Distribution of the resampled mean. The dashed line marks the observed mean.](vault/抽样分布.png)

| Estimate | Standard error |
|:--|--:|
| Exact enumeration | 1.369306 |
| Monte Carlo, 50,000 draws with seed 741 | 1.368747 |
| Conventional sample standard deviation divided by two | 1.581139 |

## Why the numbers differ

The first two computations estimate the same conditional quantity. The third uses a variance estimate with denominator $n-1$ in place of $n$. The ratio between the first and third estimates is $\sqrt{\frac{n-1}{n}}$. More simulation reduces Monte Carlo error while leaving this distinction intact.

**Scope.** This example tests a resampling calculation. It cannot establish that the four observations represent an unknown population or that serial dependence is absent.

## Reference

Efron, B. (1979). Bootstrap methods: Another look at the jackknife. *The Annals of Statistics, 7*(1), 1–26. [doi.org/10.1214/aos/1176344552](https://doi.org/10.1214/aos/1176344552).

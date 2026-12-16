"""Single-period teaching model, not a strategy, market estimate or semantic judge.

Independent repetitions of V=100±1, informed probability p, otherwise a fair
buy/sell liquidity order. Competitive risk-neutral quotes use p_hat. Traders
always trade one unit; no fees, inventory dynamics or market impact. Compare
analytical E[dealer PnL]=p_hat-p with Monte Carlo, holding data generation fixed.
Based on the information-based mechanism in Glosten & Milgrom (1985).
"""
import json
import math
import random


def experiment(p, p_hat, n=100000, seed=20261215):
    if not (0 <= p < 1 and 0 < p_hat < 1):
        raise ValueError('Use 0 <= p < 1 and 0 < p_hat < 1.')
    rng = random.Random(seed)
    total = total_square = 0.0
    for _ in range(n):
        value = 100 + rng.choice((-1, 1))
        informed = rng.random() < p
        direction = (1 if value > 100 else -1) if informed else rng.choice((-1, 1))
        price = 100 + direction * p_hat
        dealer_pnl = direction * (price - value)
        total += dealer_pnl
        total_square += dealer_pnl * dealer_pnl
    average = total / n
    se = math.sqrt(max(0, (total_square - n * average * average) / (n - 1)) / n)
    return dict(p=p, p_hat=p_hat, bid=100-p_hat, ask=100+p_hat,
                spread=2*p_hat, analytical_dealer_mean=p_hat-p,
                simulated_dealer_mean=average, monte_carlo_standard_error=se,
                informed_gross_pnl_per_informed_order=1-p_hat,
                repetitions=n, seed=seed)


if __name__ == '__main__':
    print(json.dumps({'scope':'Independent single-period teaching simulations; not empirical market evidence.',
                      'results':[experiment(p, h) for p, h in ((.2,.2),(.8,.8),(.8,.2))]}, indent=2))

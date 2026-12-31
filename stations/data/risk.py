"""Small synthetic Qlib exercise. No data provider, account, broker or network."""
from math import isclose
import pandas as pd
from qlib.contrib.evaluate import risk_analysis

prices = pd.Series(
    [100, 101, 103, 102, 105, 104, 104, 106, 103, 104, 108, 105, 107, 104, 110, 111, 106, 108],
    index=pd.bdate_range("2026-02-02", periods=18), dtype=float)
# Signal from close t. Rebalance at close t+1 and measure t+1 to t+2 on row t+2.
signal = (prices > prices.rolling(3).mean()).astype(float)
position = signal.shift(2, fill_value=0)
cost = position.diff().abs().fillna(0) * 0.001
net = position * prices.pct_change().fillna(0) - cost
# Fixed split. No parameter fitting on the held-out dates.
test = net.iloc[8:]
summary = risk_analysis(test, N=252, freq=None, mode="product")
wealth = (1 + test).cumprod()
assert isclose(float(summary.loc["max_drawdown", "risk"]), float((wealth / wealth.cummax() - 1).min()))
assert position.iloc[8] == signal.iloc[6]
print("Synthetic, held-out days", len(test))
print("Cost sum", round(float(cost.iloc[8:].sum()), 5))
print("End value", round(float(wealth.iloc[-1]), 6))
print("Qlib drawdown", round(float(summary.loc["max_drawdown", "risk"]), 6))

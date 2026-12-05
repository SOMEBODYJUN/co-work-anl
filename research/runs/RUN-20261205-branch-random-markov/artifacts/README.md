# 分支化随机与 Markov 原型

`branch_markov_contraction.py` 用精确分数检查一个有限分支类的统一收缩接口。

```sh
python3 research/runs/RUN-20261205-branch-random-markov/artifacts/branch_markov_contraction.py
```

两条分支的 (V=d(x,S)^2) 因子分别为 (1/4) 和 (4)，条件概率分别为 (9/10) 和 (1/10)。加权因子为 (5/8<1)，最坏分支因子为 (4>1)。这说明在共同原图、可测分支核和条件矩预算成立时，平均分支证书可以保留收缩，而逐分支最坏值会完全失效。

程序只给出 `candidate-observation`。论文级结果仍需证明分支核的可测性、共同零集、留域、真实 DD 残差和无限分支的可积性。

## 原子拥堵博弈原型

`atomic_congestion_probe.py` 用 `Fraction` 检查同质仿射可分流子类与不可分流舍入边界。

```sh
python3 research/runs/RUN-20261205-branch-random-markov/artifacts/atomic_congestion_probe.py
```

该原型显示连续可分流势的强凸参数可以给出 PPA 收缩界，独立舍入却可能得到没有纯 Nash 的状态。它只承担子类接口和失败边界，不承担一般整数博弈判定。

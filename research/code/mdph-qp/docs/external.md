# 四个原生 QP 求解器的对照方法

`benchmarks.external.make` 直接调用 OSQP、Clarabel、SCS、HiGHS 的 Python 绑定。每次按名称导入一个求解器。测试使用的版本分别为 `osqp==1.1.3`、`clarabel==0.11.1`、`scs==3.4.0` 和 `highspy==1.16.1`。

## 同一个问题，同一套原始单位

输入为完整对称的半正定 CSC 矩阵 `P`、CSC 矩阵 `A` 和一维向量。四个接口都求解

$$
\min_x \tfrac12 x^\top P x + q^\top x, \qquad l\le Ax\le u.
$$

允许 `l[i] = -inf` 或 `u[i] = inf`。两端都无界时该行不限制解，有限且相等时是等式。变量本身自由，变量上下界也作为 `A` 中的行传入。返回的乘子按原行序排列，满足驻点条件 $Px+q+A^\top y=0$。上界乘子为正，下界乘子为负，等式乘子符号不限。

- OSQP、Clarabel 和 SCS 取 `P` 上三角，HiGHS 取下三角，各自保留完整对角线。只提供半个 Hessian 会让这些求解器拿到不同的问题。
- Clarabel 和 SCS 先放等式，再放所有非等式有限上界，最后放取负后的非等式有限下界。双侧行在非负锥中占两行，恢复原乘子时取 $y_i=z_i^{上}-z_i^{下}$。自由行的乘子置零。若没有有限边界，SCS 增加恒成立的 $0\le1$ 来满足接口的行数要求。
- HiGHS 的行对偶采用相反符号，读取时用 `-row_dual`。OSQP 直接读取 `y`。

## 运行和更新

在仓库根目录运行以下示例。将 `"osqp"` 替换成 `"clarabel"`、`"scs"` 或 `"highs"` 即可切换求解器。

```python
import numpy as np
from scipy import sparse
from benchmarks.external import make

P = sparse.csc_matrix([[2., 1.], [1., 2.]])
A = sparse.csc_matrix([[1., 1.], [1., 0.]])
a = make("osqp", P, [-3., 0.], A, [1., -np.inf], [1., 0.8], 1e-6, 10000)
first = a.solve()
a.update([-2., 0.], [1.2, -np.inf], [1.2, 0.9])
second = a.solve()
print(first, second, a.reuse)
```

每次更新提供完整的 `q, l, u`，固定 `P, A`。首次建模计入 setup，后续更新应计入滚动耗时。更改矩阵需重新调用 `make`。属性 `reuse` 在初次创建时给出可用的更新方式，以后反映最近一次更新。复用求解器对象并不保证复用每次迭代的数值分解。

| 求解器 | 传入的容差与迭代上限 | 滚动更新 |
| --- | --- | --- |
| [OSQP](https://osqp.org/docs/interfaces/python.html) | `eps_abs`、`eps_rel` 和 `max_iter` | `update(q,l,u)`，启用 `warm_starting` |
| [Clarabel](https://clarabel.org/stable/user_guide_data_updating/) | `tol_feas`、`tol_gap_abs`、`tol_gap_rel` 和 `max_iter` | 关闭预处理和弦分解以支持 `update(q,b)`，未传入上次迭代点 |
| [SCS](https://www.cvxgrp.org/scs/api/python.html) | `eps_abs`、`eps_rel` 和 `max_iters` | `update(c,b)`，使用 `warm_start=True` |
| [HiGHS](https://ergo-code.github.io/HiGHS/stable/interfaces/python/example-py/) | 原始与对偶可行性容差和 `qp_iteration_limit` | `changeColsCost` 与 `changeRowsBounds`，支持时启用 [qp_allow_hot_start](https://ergo-code.github.io/HiGHS/stable/options/definitions/) |

Clarabel 与 SCS 在任意行改变等式身份或有限边界方向时都重建模型，届时 `reuse` 以 `rebuild` 开头。两次锥维度相同也可能需要重建。Clarabel 和 HiGHS 显式设单线程，SCS 使用安装包默认的线性求解器。复现实验时，应在导入数值库前设置 `OMP_NUM_THREADS=1`、`MKL_NUM_THREADS=1`、`OPENBLAS_NUM_THREADS=1`。

## 如何读结果

`solve()` 返回原生 `status`、迭代数 `iterations` 和独立保存的候选向量 `x, y`。原生接口报告低精度解时保留状态和向量。不可行、无界及其他没有原生解的状态返回两个 `None`，避免将证书当成解。导入错误和原生接口调用错误会抛出异常。

相同的 `tol` 数值对应各算法不同的停止准则。即使原生状态为 `Solved`，仍可能在原始单位下违反统一的驻点或自然映射阈值。比较时应保留原生状态并另列 `mdph_qp.checks.check` 的验收结果。各家迭代定义也不同，迭代次数仅用于分析各自的行为。

运行 `python -m pytest -q tests/test_external.py` 可验证混合边界下的已知 KKT 点、同结构更新、行类型变化、不可行状态和非法输入。未安装的求解器会标为跳过。

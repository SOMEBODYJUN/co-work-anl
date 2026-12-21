# 通过 CVXPY 调用 MDPH

适配器面向 CVXPY 1.10 的[自定义求解器接口](https://www.cvxpy.org/tutorial/solvers/index.html#custom-solvers)，实测版本为 `cvxpy==1.10.0`。在项目环境安装 CVXPY 后，从仓库根目录运行以下代码。仅使用原生 `mdph_qp.Solver` 时无需安装 CVXPY。

```python
import cvxpy as cp
from mdph_qp.cvxpy_adapter import MDPH

x = cp.Variable(2)
budget = cp.Parameter(value=1.0)
constraints = [x >= 0, x[0] <= 0.8, cp.sum(x) == budget]
problem = cp.Problem(cp.Minimize(cp.sum_squares(x) - 3*x[0] + 6), constraints)
solver = MDPH()
for amount in (1.0, 1.1):
    budget.value = amount
    value = problem.solve(solver=solver, warm_start=True, eps_abs=1e-7, eps_rel=1e-7)
    print(value, x.value, [c.dual_value for c in constraints])
    print(problem.solver_stats.extra_stats.info.reused)
```

第一次的解约为 `[0.8, 0.2]`，含常数 6 的目标值约为 4.28。三个约束的乘子依次为 `[0, 0]`、`1.8`、`-0.4`。第二次的解约为 `[0.8, 0.3]`，目标值约为 4.33。

## 数据和状态

- 支持 CVXPY 能规范化为连续凸二次目标、线性等式和线性不等式的问题。适配器依赖 CVXPY 对凸性的判断，默认将 `assume_psd=True` 传给原生求解器。整数变量、二阶锥和半正定锥约束不在支持范围内。
- CVXPY 把变量边界化为普通约束。适配器先堆叠等式 $Ax=b$，再加入 $Fx\le g$，后者下界设为负无穷。反向转换时按规范化约束的 ID 和长度分配乘子，再由 CVXPY 恢复到用户约束。目标偏移在反向转换时加回一次。
- 用同一问题和同一求解器实例反复调用时，只有 `warm_start=True`、上次已求解、矩阵及选项不变才复用原生对象。此时调用 `update(q=q, l=l, u=u)` 保留分解与迭代状态。设置 `warm_start=False` 可强制重建。
- 仅当原生状态为 `solved` 且残差检查通过时返回 `optimal`。迭代上限、数值错误、近似不可行射线等状态经 `solver_error` 触发 `cvxpy.error.SolverError`，避免把未验证的结果用于下游计算。若原生迭代已返回，可在 `problem.solver_stats.extra_stats.info.status` 查看原因。调用异常时不要沿用先前求解留下的变量值。

运行 `python -m pytest -q tests/test_cvxpy.py` 验证目标偏移、对偶映射、缓存失效、无约束问题和失败路径。

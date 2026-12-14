# SciPy 1.17.0 的连续可行域计算

使用原版 scipy.optimize.linprog 的 HiGHS 方法。给最小值传单位向量，给最大值传其负向量。以权重的负值将综合总分下限表达成 (A_{ub}xle b_{ub})，分数区间、固定值和单项线走箱约束。原实现能区分不可行与其他求解失败。入库结果另按正权重条件直接核验总分上界，复旦整数格则作离散枚举，与连续域用途分别保留。

本环境 SciPy 1.17.0、NumPy 2.3.5 和 Python 3.12.16。实际下载 v1.17.0 标签所指提交 `8c75ae75176236f233824e9a0483c26a69e6dfec` 下的以下三件，前两件与已装发行版逐字节一致。上游采用 BSD-3-Clause。不修改原实现。 [标签发布](https://github.com/scipy/scipy/releases/tag/v1.17.0) · [固定版 API](https://docs.scipy.org/doc/scipy-1.17.0/reference/generated/scipy.optimize.linprog.html)

| 固定上游文件 | SHA-256 |
| --- | --- |
| [scipy/optimize/_linprog.py](https://raw.githubusercontent.com/scipy/scipy/v1.17.0/scipy/optimize/_linprog.py) | 4c697d93d22887e8601d882d9dd37904d714e2fa9fa599bcc2144ad9fe1e8504 |
| [scipy/optimize/tests/test_linprog.py](https://raw.githubusercontent.com/scipy/scipy/v1.17.0/scipy/optimize/tests/test_linprog.py) | 5ea05fe4754b428983ea50a0ebbfd120c39377d60bb1b2ac926b5205c6e800dd |
| [LICENSE.txt](https://raw.githubusercontent.com/scipy/scipy/v1.17.0/LICENSE.txt) | 221e59f5e910fd7f94e44f0dac77436a11338c285c6346232e4a850a50da0e94 |

原版文档的 17 条 doctest 全部运行通过。对应例题给出最优值 −22，并演示约束边际、变量范围与上界变动。环境未预装 pytest，本批运行的是官方文档例程。

```sh
python - <<'PY'
import doctest
from scipy.optimize import linprog
example = doctest.DocTestParser().get_doctest(linprog.__doc__, {}, 'scipy.optimize.linprog', None, None)
runner = doctest.DocTestRunner(optionflags=doctest.NORMALIZE_WHITESPACE)
runner.run(example)
result = runner.summarize(verbose=True)
raise SystemExit(bool(result.failed))
PY
```

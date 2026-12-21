# 可选的 C++20 证书与步长更新

`core/profile.cpp` 用 pybind11 实现一次 `cert` 更新，供对照 Python 行为和研究内存开销。它尚未接到 `Solver.solve`，属于参考实现。现有整机测时不包含该模块，无法据此推断生产性能。

## 构建与验证

在 Linux 或 macOS 上准备支持 C++20 的编译器、Python 开发头文件和与当前解释器匹配的 pybind11。项目的常规 Python 依赖仍然需要安装。在 `mdph-qp` 根目录执行

```bash
python -m pip install pybind11 pytest
python tools/build_profile.py
python -m pytest -q tests/test_native.py
```

构建默认调用 `c++`，可用环境变量 `CXX` 切换编译器。扩展文件 `_mdph_native*.so` 写入项目根目录，仅供当前平台和 Python ABI 使用。切换解释器后重新构建。未构建时可选测试会跳过，主程序保持原有行为。

## 调用约定

```python
from _mdph_native import cert_step

w_next, energy, eta, alpha = cert_step(
    w, r, sqrt_m, ah, lo, hi, weights, prev=1.6, cap=3.2
)
```

令 $n>0$ 为原变量数，$m$ 为约束数。所有数组须为一维、按双精度对齐、原生字节序、C 连续的 NumPy `float64` 数组。支持只读输入，不做隐式复制或类型转换。

| 输入 | 长度 | 含义 |
| --- | ---: | --- |
| `w`、`r` | $n+m$ | 当前状态以及已由线性求解、投影得到的残差 |
| `sqrt_m` | $n+m$ | 度量矩阵对角元素的正平方根，对应 `solver.sqrtM` |
| `ah` | $m$ | 当前缩放坐标中的 $Ah$ |
| `lo`、`hi` | $m$ | 同一坐标中的上下界，可用负无穷下界与正无穷上界 |
| `weights` | $m$ | 非负的证书权重，对应 `solver.W` |
| `prev`、`cap` | 标量 | 上一轮步长和步长上限，各在 $[1.6,3.8]$ 内 |

调用方须保证证书成立，例如 $A^T W A\preceq P$，其中 $W=\operatorname{diag}(\mathrm{weights})$。该函数不接收 $P$ 和 $A$，因此只能检查形状、数据类型、数值范围与有限性，无法验证矩阵不等式。

计算过程与 `Schedule(policy="cert", ...)` 一致。设 $d=Ah-\operatorname{clip}(Ah,l,u)$，则

$$
E=\lVert\sqrt M r\rVert_2^2,\qquad
\eta_W=\begin{cases}d^T Wd/E & E>0,\\ 0 & E=0,\end{cases}
$$
$$
\alpha=\min(\mathrm{cap},1.6+\eta_W,\mathrm{prev}+0.20),\qquad
w_{\mathrm{next}}=w-\alpha r.
$$

返回顺序为新状态、$E$、$\eta_W$、$\alpha$。下一次调用将返回的步长作为 `prev` 传入。输入错误会抛出 `TypeError` 或 `ValueError`，能量、证书或新状态溢出时抛出 `OverflowError`。

## 内存与并发

原生部分先计算能量，再逐行计算投影距离与加权和，最后更新状态。它只分配新状态向量，不创建加权残差、投影或逐项乘积的临时数组。累加使用补偿求和，浮点结果可能与 NumPy 的点积有末位差异。构建时关闭快速浮点重排。

数组检查和返回对象创建在持有 GIL 时进行，数值循环释放 GIL。未使用全局可变状态。多个线程可共享只读输入，调用期间不得修改、释放或调整底层缓冲区。测试覆盖 NumPy 对照、步长封顶、零能量、无界约束、并发读取和非法输入。线性求解、停止检查、试探步和回滚仍由 Python 主流程处理。

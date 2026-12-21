# 组合因子模型的线性系统

当约束只有逐资产上下界和少数预算、行业或风格暴露时，`mdph_qp.factor.FactorSystem` 可以利用因子结构求解每轮迭代中的线性系统。资产数为 $n$，因子数为 $k$，额外暴露行数为 $b$。实现不生成 $n\times n$ 的风险矩阵、单位矩阵或正规矩阵。

## 接口与约束顺序

```python
import numpy as np
from mdph_qp.factor import FactorSystem

d = np.array([0.04, 0.03, 0.06])
F = np.array([[1., 0.], [0.5, 0.5], [0., 1.]])
Sigma = np.array([[0.02, 0.02], [0.02, 0.02]])  # 秩为 1
B = np.ones((1, 3))                             # 预算行
rho = np.array([0.1, 0.1, 0.1, 1.0])
system = FactorSystem(d, F, Sigma, B, rho, sigma=1e-6)
rhs = np.array([0.2, 0.1, 0.3])
x = system.solve(rhs)                           # H x = rhs
risk_gradient = system.matvec(x)                 # P x
```

矩阵和罚参数的顺序固定为

$$
P = \operatorname{diag}(d)+F\Sigma F^\top,\quad
A = \begin{bmatrix} I_n \\ B \end{bmatrix},\quad
\rho=\begin{bmatrix}\rho_x \\ \rho_B\end{bmatrix},\quad
H=P+\sigma I + A^\top\operatorname{diag}(\rho)A.
$$

| 参数 | 形状 | 要求 |
| --- | --- | --- |
| `d` | `(n,)` | 非负特质方差，$n>0$ |
| `F` | `(n,k)` | 资产在行，因子在列 |
| `Sigma` | `(k,k)` | 对称半正定，允许奇异 |
| `B` | `(b,n)` | 稠密暴露矩阵，无额外暴露可传 `None` |
| `rho` | `(n+b,)` | 前 $n$ 项对应持仓边界，最后 $b$ 项按 $B$ 行排列 |
| `sigma` | 标量 | 非负近端正则系数 |

所有数据须为有限实数，内部使用双精度。`rho` 各项必须非负，且每个 $d_i+\sigma+\rho_{x,i}>0$。这是线性系统的可用条件，采用除以罚参数的外层算法还需相应罚参数严格为正。无因子时传入形状为 `(n, 0)` 和 `(0, 0)` 的空数组。两个方法均接受向量 `(n,)` 及多个按列排列的右端项 `(n,p)`，返回相同形状。

以约束 $Ax=z$、未缩放乘子 $y$ 的近端 ADMM 为例，令 $M=\operatorname{diag}(\rho)$。对目标 $\tfrac12 x^\top P x+q^\top x$，原变量更新所需的右端项为

$$
v=\sigma x^t-q+A^\top(Mz^t-y^t).
$$

调用 `system.solve(v)` 得到本轮原变量子问题的解。若变量与约束分别做了对角缩放，使边界行变为 $\operatorname{diag}(s)$，构造系统时需将边界罚参数替换为 $s^2\odot\rho_x$，并传入同一坐标系中的风险参数和暴露。右端项仍按实际缩放后的 $A$ 和原罚参数计算。

## 为什么可以复用一个小矩阵

对 $\Sigma$ 作对称特征分解，取正特征值构造 $R=V_+\Lambda_+^{1/2}$。负特征值超过舍入误差范围就拒绝输入，阈值为 $16 k\epsilon\max_i |\lambda_i|$，其中 $\epsilon$ 为双精度机器精度。较小的负值截为零。检查对称性时采用相同系数乘以矩阵最大元素绝对值。这样无需对 $\Sigma$ 求逆，也无需为奇异因子增加虚构的风险。即使 $H$ 的罚项足以掩盖负曲率，输入的负特质方差或显著负因子特征值仍会触发错误。

令

$$
T=\operatorname{diag}(d+\sigma\mathbf{1}+\rho_x),\quad
L=FR,\quad U=[L,\ B^\top\operatorname{diag}(\sqrt{\rho_B})].
$$

于是 $H=T+UU^\top$。构造 $W=T^{-1/2}U$，仅对 $C=I+W^\top W$ 做 Cholesky 分解。即便多行暴露线性相关，$C$ 仍严格正定。每次收到右端项 $v$ 时按 Woodbury 恒等式计算

$$
y=T^{-1}v,\qquad Cz=U^\top y,\qquad
x=T^{-1}(v-Uz).
$$

求目标函数梯度时，单独使用 $Px=d\odot x+L(L^\top x)$，避免把外层罚项误计入目标。若极小的对角项和很大的暴露同时出现，最后的减法可能损失有效位数。应从原始输入重算 $Hx-v$，检查单位、行尺度和对角正则，再决定是否改用通用分解。

记 $r$ 为实际保留的正特征值个数，$m=r+b$。初始化时间为 $O(k^3+n(1+k)+nkr+nm^2+m^3)$，每个右端项耗时 $O(n+nm+m^2)$。长期保存的数组包括 $d$、$T^{-1}$ 的对角、$U$ 和 $C$ 的分解，共 $8(2n+nm+m^2)$ 字节。初始化还需要 $W$ 等临时空间，`system.nbytes` 不包含原始输入、临时数组、Python 对象或 BLAS 工作区。若 $b$ 或 $k$ 与 $n$ 同阶，应重新评估这种方法的成本。

只更新线性收益、上下界或右端项时，分解可以跨轮次复用。实例保留构造时的数值，原地改写输入数组不会刷新缓存。更新风险模型、暴露、正则或自适应罚参数时须重建实例。若仅改变罚参数，可在未来版本中把 $L$ 单独缓存，避免重复计算协方差平方根和 $FR$。

## 如何扩展到多空、换手和一般约束

`FactorSystem` 面向 $[I;B]$ 结构。对于带辅助变量的模型，可以按以下方式分解。

- **多空与换手。** 对资产 $i$ 按 $(w_i,a_i,g_i)$ 排列持仓、换手和杠杆辅助量。用 $\pm(w_i-w_i^{\mathrm{old}})\le a_i$、$\pm w_i\le g_i$ 表示局部约束。原持仓仅影响边界。总换手 $\sum_i a_i\le\tau$ 和总杠杆 $\sum_i g_i\le G$ 各占一行全局约束。把局部约束和正则并入 $T$，得到每只资产一个 $3\times3$ 正定块，可逐块分解并应用 $T^{-1}$。把 $L$ 仅嵌入持仓行，将全局约束追加到 $U$。显式因子变量若由等式 $z=F^\top w$ 定义，可在建模阶段先消去 $z$。这样做会改变迭代系统，不能直接拿两种形式的单步结果相互替代。
- **一般稀疏约束。** 将稀疏部分 $A_s$ 放进 $T=\operatorname{diag}(d)+\sigma I+A_s^\top\operatorname{diag}(\rho_s)A_s$，全局稠密行继续进入 $U$。若 $T$ 正定且分解填充可控，可用稀疏 Cholesky 计算 $Y=T^{-1}U$，再分解 $I+U^\top Y$。每个右端项先求 $y=T^{-1}v$，再返回 $y-Y(I+U^\top Y)^{-1}U^\top y$。存储额外依赖稀疏分解的填充及 $Y$。若形成正规矩阵会明显增密或恶化条件数，可采用增广 KKT 稀疏分解。

## 带辅助变量的稀疏求解路径

`mdph_qp.bordered.BorderedSystem(P,A,rho,sigma)` 保留所有原变量及约束，直接求解 $H x=v$。这里 $P$ 应为完整的对称半正定矩阵，$\sigma>0$。使用求解器入口时，可按下面的方式运行有因子等式、换手及杠杆辅助变量的模型。

```python
from benchmarks.portfolio import build
from mdph_qp import Solver

p = build(n=500, k=7, seed=42)
solver = Solver().setup(p.P, p.q, p.A, p.l, p.u,
                        backend="bordered", assume_psd=True, policy="fixed")
solution = solver.solve()
print(solution.info.status, solution.info.obj_val)
```

该例的 $P$ 由非负对角、半正定因子协方差与零块组成，因而可声明 `assume_psd=True`。对来源未知的矩阵，必须先验证凸性。基矩阵正定不足以证明原目标凸。

1. 合并结构重复项、删除显式零值，忽略零罚参数行。每行至多两个非零元的约束归入 $S$，其余归入 $G$。此规则只依赖非零结构，不依赖变量顺序、行业标签或文件名。
2. 构造稀疏基矩阵 $T=P+\sigma I+S^\top\operatorname{diag}(\rho_S)S$。正负成对的换手和杠杆约束在权重相同时会抵消交叉项。孤立的对角元素直接取倒数，其余耦合子矩阵交给 SuperLU。即使权重不同或有局部交叉项，也不会丢弃这些项。
3. 令 $U=G^\top\operatorname{diag}(\sqrt{\rho_G})$，缓存 $Y=T^{-1}U$ 和 $C=I+U^\top Y$ 的 Cholesky 分解。利用 $T$ 的对称性，每轮只需一次基矩阵回代，再计算 $T^{-1}v-YC^{-1}Y^\top v$。改变线性项或边界可复用分解，改变矩阵和罚参数则需重新构建。

设 $N$ 为扩展后的变量数，$h$ 为全局行数，$j$ 为耦合变量数。主要稠密缓存为 $8(Nh+h^2)$ 字节。构造前按 $8\max(2Nh+2h^2,Nh+2jh)$ 估算稠密工作空间。超过 512 MiB 或 $h>512$ 时，当前实现会报错，可改用 `backend="qdldl"`。这些上限针对显式低秩数组，无法约束稀疏 LU 填充、输入矩阵与系统库的峰值内存。`nbytes` 是包含稀疏分解的近似缓存量。即便通过空间检查，若全局行很多，基矩阵的图很稠密，或正规矩阵严重病态，也应与增广系统求解作比较。

## 可复现实测

在 `mdph-qp` 目录运行以下命令。

```bash
python -m pytest -q tests/test_factor.py tests/test_bordered.py
python benchmarks/factor_kernel.py
```

脚本在加载 NumPy 和 SciPy 前将 BLAS 及 OpenMP 线程数设为 1。固定 32 个因子和 8 行归一化暴露，包括预算、4 个分组和 3 个风格。每档用种子 $20260626+n$ 生成合成数据。预热后独立构造 5 次，再复用一次分解求解 21 个不同右端项。计时包含类内部检查，排除数据生成和校验。下表摘自 [原始记录](../results/factor_kernel.json)，残差取全部右端项中最大的 $\lVert Hx-v\rVert_2/\lVert v\rVert_2$，其中 $Hx$ 按原始 $F,\Sigma,B$ 独立计算。

| 资产数 | 分解中位耗时 (ms) | 单次求解中位耗时 (ms) | 最大相对残差 | 缓存 (MiB) |
| ---: | ---: | ---: | ---: | ---: |
| 500 | 0.696 | 0.018 | 2.67e-15 | 0.17 |
| 1,000 | 0.410 | 0.024 | 4.88e-15 | 0.33 |
| 2,000 | 0.758 | 0.038 | 8.08e-15 | 0.65 |
| 5,000 | 2.306 | 0.077 | 1.52e-14 | 1.61 |
| 10,000 | 4.586 | 0.138 | 2.50e-14 | 3.22 |
| 20,000 | 5.585 | 0.262 | 3.64e-14 | 6.42 |
| 50,000 | 18.541 | 1.474 | 9.95e-14 | 16.03 |

上表仅测量 `FactorSystem` 的分解与回代，不涵盖带辅助变量的 `BorderedSystem`。完整 QP 的耗时还取决于外层迭代次数、约束投影、罚参数更新与终止检查。线性系统相对残差无法代替 QP 的原始可行性、对偶可行性和互补性检查。

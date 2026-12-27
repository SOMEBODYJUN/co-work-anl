# Weak Minty 加速极限与 oracle 相图

<a id="weak-minty-complexity"></a>

给定全域 \(L\)-Lipschitz \(F:\mathbb R^d\to\mathbb R^d\)，存在算法未知的零点 \(x_*\)，\(\|x_0-x_*\|\le R\)，满足
\[
 \langle F(x),x-x_*\rangle\ge\rho\|F(x)\|^2\quad(\forall x),
 \qquad \rho\le0,\quad\tau=-\rho L.
\]
目标量为真平方残差，绝不与范数或固定点残差混用。默认每次精确 \(F\) 求值计一次查询；维数可随预算增长。完整近端 oracle 另计步长平方和，不能折算成一个点查询。

| 数学结论 | 精确范围 | 完整证明 |
| --- | --- | --- |
| C541：显式两段相图 | 自适应线性跨度算法，允许任意额外跨度输出。固定 \(0\le\tau<1\) 的 minimax 平方残差为 \(\Theta_\tau(L^2R^2/N)\)，\(\tau\ge1\) 为精确平台 \(L^2R^2\)。非加速下界在 \(\tau=0\)、更强的正系数锚定不等式下仍成立；可平滑且保唯一零点。 | [explicit_phase.md](explicit_phase.md#wm-span-phase) |
| C542：精确预解两资源界 | 在 \(\tau<1\) 时，至多 \(N\) 次混合点/完整预解调用、\(\sum\lambda_i^2\le B\)，最坏最佳平方残差为 \(\Theta_\tau(R^2/(B+N/L^2))\)。下界对任意点确定性查询及输出成立，困难族所有预解全域唯一。固定上限步长仍为 \(1/N\)；无界步长可单次达任意精度。 | [resolvent_budget.md](resolvent_budget.md#wm-resolvent-budget) |

显式上界用单调用 OGDA+ 记忆递推，其修正势含上一残差的负项，但在合法状态上可精确配方为非负，得到 \(27L^2R^2/[4(1-\tau)^2N]\) 的充分界。不是一个新的加速算法，OGDA+、全参数基本上界与一般松弛 PPA 已有先例。

[精确下界实例与符号复算](../../code/weak_minty_acceleration/README.md)包含 \(N=2,3,4,5\) 全域实现、取等轨道和四条潜能恒等式。它们不是有限图 SDP 外推，普遍量词由解析证明承担。

**仍未解决。** \(N\) 与 \(1-\tau\) 联合变化的精确最坏常数/过渡曲线、任意点随机算法的本库自足证明、驱动加速的最弱额外几何及固定维数结论未闭合。对固定实例的 \(o(1/N)\) 不等于全类统一改进。含约束或一般多值包含不自动继承本页结论。

**先例。** [前沿核对](../../LITERATURE.md#lit-weak-minty-complexity)区分全点对共单调 FEG、单锚 WMVI 上界、实际 oracle 与公开但未重跑内核的 Lean 下界声明。当前不能确认整组结果的外部首次性。

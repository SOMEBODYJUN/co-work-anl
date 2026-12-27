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
| C543-v2：光滑任意点黑盒联合阶 | 一切确定性和可测随机精确点值算法，无查询范数或跨度限制，含任意额外输出。固定 C∞ 唯一零点实例上期望最小平方残差≥L²R²/[2400²(1+64δN)]；维数 O((N+1)³) 可统一于δ。 | [blackbox_joint.md](blackbox_joint.md#wm-blackbox-joint) |
| C543：临界参数与查询数的联合阶 | 同一全域 Lipschitz、确定性跨度 oracle，允许额外未查输出，常数统一于 N 与 δ=1−τ。minimax 为 Θ(L²R²/[1+δN])，过渡预算 δ⁻¹，长预算必要幂次 p=1。 | [joint_regime.md](joint_regime.md#wm-joint-minimax) |
| C542：精确预解两资源界 | 在 \(\tau<1\) 时，至多 \(N\) 次混合点/完整预解调用、\(\sum\lambda_i^2\le B\)，最坏最佳平方残差为 \(\Theta_\tau(R^2/(B+N/L^2))\)。下界对任意点确定性查询及输出成立，困难族所有预解全域唯一。固定上限步长仍为 \(1/N\)；无界步长可单次达任意精度。 | [resolvent_budget.md](resolvent_budget.md#wm-resolvent-budget) |

C541 的单调用 OGDA+ 证明保留为已锁论文骨架。其 \(\delta^{-2}/N\) 常数依赖并非全算法最优；LongTails 的公开点值 Halpern 分块算法给 \(\delta^{-1}/N\)，C543-v1 的全域门控块下界与之匹配；[v2](blackbox_joint.md#wm-blackbox-joint)通过光滑向量门、谱副本和条件Haar揭示升级至全部点值黑盒。上界算法和固定参数的非加速阶已有先例；论文保留的两项数学主张为联合参数的匹配下界及完整预解的自适应预算结算，详见 [先例精确对比](prior_comparison.md#wm-prior-comparison)。

[精确下界实例与符号复算](../../code/weak_minty_acceleration/README.md)包含 \(N=2,3,4,5\) 全域实现、取等轨道和四条潜能恒等式。它们不是有限图 SDP 外推，普遍量词由解析证明承担。

**仍未解决。** 精确最坏乘法常数与有限预算过渡曲线、联合下界的固定维数版本、驱动加速的最弱额外几何仍开放。C543-v2 已完成光滑类及任意点随机扩展，不包括返回导数的oracle；C542 的随机完整预解预算仍未由本轮解决。含约束或一般多值包含不自动继承本页结论。

**先例。** [逐项比较表](prior_comparison.md#wm-prior-comparison)已读取 LongTails 固定源码、编译 LT1–LT4 的 58 个递归本地模块并检查十项公理依赖。普通 Minty/星余强制下界、全参数记忆法和大步近似的二次成本阶均有覆盖或直接推论；GMRES 也直接覆盖移位平台机制。两份锁定骨架正文保留，旧先例核验状态由该新证据更新。没有将有限检索写成全球首创证明。

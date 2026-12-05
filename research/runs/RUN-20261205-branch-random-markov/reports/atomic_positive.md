# 原子拥堵博弈的正面 PPA 子类与整数边界

## 状态

candidate。本报告提供一个可逐项复核的强凸子类和一个精确两玩家边界例。它不修改 CLAIMS.md 或 research/graph.json，也不把连续流均衡宣称为不可分流纯 Nash。

## 1. 两种连续包络

### 不可分流原子博弈的混合包络

玩家 \(i\) 有有限纯策略集 \(S_i\)，资源负载为

\[
L_e(a)=\sum_i A_{i,a_i,e},
\]

Rosenthal 势为

\[
\Phi_R(a)=\sum_e\sum_{k=1}^{L_e(a)}c_e(k).
\]

在混合单纯形 \(y_i\in\Delta(S_i)\) 上令

\[
G(y)=\mathbb E_{a\sim\prod_i y_i}[\Phi_R(a)].
\]

玩家 \(i\) 的方向导数是期望成本差，因此

\[
0\in\nabla G(y)+N_{\prod_i\Delta(S_i)}(y)
\]

是混合 Nash 的 KKT 形式。可是 \(G\) 多线性而一般非凸，\(\nabla G+N_\Delta\) 不必单调，PPA 的单值 resolvent、全局覆盖和收缩不能自动导入。

### 同质仿射原子可分流博弈

每个玩家在资源上分配单位流量 \(x_i\in\Delta(E)\)，负载 \(L_e(x)=\sum_i x_{i,e}\)。取

\[
c_e(L)=a_eL+b_e,\qquad a_e>0,
\]

并令玩家成本

\[
C_i(x)=\sum_e x_{i,e}c_e(L_e(x)).
\]

这是原子可分流模型，和不可分流的混合策略有不同语义。其精确势为

\[
\Psi(x)=\sum_e\left[\frac{a_e}{2}L_e(x)^2
+\frac{a_e}{2}\sum_i x_{i,e}^2+b_eL_e(x)\right].
\]

因为

\[
\partial_{x_{i,e}}\Psi=a_eL_e+a_ex_{i,e}+b_e
=\partial_{x_{i,e}}C_i,
\]

Nash 条件是 \(0\in\nabla\Psi(x)+N_X(x)\)，\(X=\prod_i\Delta(E)\)。每个资源的 Hessian 块是

\[
a_e(I+\mathbf1\mathbf1^\top),
\]

其特征值为 \(a_e\) 和 \((n+1)a_e\)。因此可以取

\[
\mu=\min_e a_e,\qquad L=\max_e(n+1)a_e.
\]

在玩家特定成本或非仿射成本下，共同势和强伪单调性都要重新验证。

## 2. PPA 和连续基线

PPA 子问题为

\[
x^{k+1}=\arg\min_{x\in X}
\left\{\Psi(x)+\frac{1}{2\lambda}\|x-x^k\|^2\right\},
\]

即

\[
0\in\nabla\Psi(x^{k+1})+\lambda^{-1}(x^{k+1}-x^k)+N_X(x^{k+1}).
\]

强凸性给出唯一流均衡 \(x^*\) 和

\[
\|x^{k+1}-x^*\|
\le(1+\lambda\mu)^{-1}\|x^k-x^*\|.
\]

若内层只求得近似输出，应同时记录真实图值 \(w\)、输入误差 \(E\) 和步长 \(s=\lambda\|w\|\)。基本残差证书为

\[
d(x,X^*)\le\|w\|/\mu.
\]

把此证书连接到 DD1/DD2 的剩余位移、留域和停止门，是下一步 candidate 接口。仅检查求解器自身的算法残差不能替代真图残差。

投影梯度基线在 \(\eta=1/L\) 时有 \(1-\mu/L\) 的收缩界。PPA 的 \(1/(1+\lambda\mu)\) 可通过增大 \(\lambda\) 改善外层收缩，但每步需要解强凸二次子问题，不能据此宣称端到端时间优势。LP/simplex 只对线性化约束或聚合流量给顶点，未编码玩家的 \(a_ex_{i,e}\) 边际项。主动集 QP、内点法和投影梯度应作为数值基线。

## 3. 整数化和明确失败边界

对单位需求，独立按 \(x^*_{i,e}\) 舍入到整数资源。对上述仿射势，精确的势差为

\[
\mathbb E[\Psi(\hat x)]-\Psi(x^*)
=\sum_ea_e\sum_i x^*_{i,e}(1-x^*_{i,e}),
\]

故它至多为 \(a_{\max}n(1-1/|E|)\)。这只是势函数近似界。整数纯 Nash 仍须逐玩家检查所有离散偏离，除非另有顶点性或正的偏离间隔。

两玩家两资源、\(c_e(L)=L\) 给出精确边界：连续可分流均衡为

\[
x_1=x_2=(1/2,1/2),\qquad \Psi(x)=3/2.
\]

不可分流纯 Nash 只有 \((A,B)\) 和 \((B,A)\)。独立舍入连续解时，撞到同一资源的概率是 \(1/2\)，\((A,A)\) 和 \((B,B)\) 都不是 Nash。该例的每资源 Hessian 特征值是 \(1,3\)，所以 \(\mu=1,L=3\)，\(\lambda=1\) 的 PPA 界为 \(1/2\)，投影梯度 \(\eta=1/L\) 的界为 \(2/3\)，舍入期望势差为 \(1\)。

因此，连续 PPA 可以稳定求出原子可分流均衡，却不能指认不可分流整数均衡。混合单纯形上的内部平衡也不能仅凭小连续残差推出顶点均衡。

## 4. 与整数规划的比较

一般不可分流拥堵博弈的纯 Nash 是离散 Rosenthal 势的局部极小。一般情形求纯 Nash 是 PLS-complete，而对称网络特例可由最小费用流多项式求解。参见 Fabrikant–Papadimitriou–Talwar 的原始论文：https://www.microsoft.com/en-us/research/wp-content/uploads/2004/01/pub10-pure.pdf 。因此 PPA 的准确角色是：

1. 在同质仿射原子可分流类中，替代显式最佳响应循环，提供唯一连续均衡和隐式响应证书。
2. 在不可分流问题中，作为连续包络的预处理、下界、候选排序和舍入后偏离检查器。
3. 在已有原图和 DD 误差界的程序中，提供内层停止、剩余位移和留域认证。

它不能在混合势非凸、连续解远离顶点、偏离间隔为零、玩家特定成本无共同势或近端完整纤维未认证时直接承担整数判定。

## 5. 最小复核和下一步

运行：

    python3 research/runs/RUN-20261205-branch-random-markov/artifacts/atomic_congestion_probe.py

脚本使用 Fraction 输出两玩家反例、Rosenthal 纯均衡、势函数差、Hessian 特征值以及 PPA/投影梯度的理论收缩界。它明确标注为有限检查，不声称一般复杂度或一般舍入定理。

下一步先在同质仿射可分流类上实现真实 PPA 内层，并接入 DD1 的 \(E,s\) 计算。对照投影梯度、主动集 QP 和内点法，记录总时间、线性求解次数、真图证书拒绝率、VI 残差和负载误差。随后再测试整数舍入，报告纯均衡命中率、最大偏离和回退率。若内层成本抵消了外层收缩，只保留“稳定性和认证优势”。

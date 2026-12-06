# DD 到 Markov 核收缩的候选桥

## 精确条件

令 \(H\) 为有限维 Hilbert 空间，\(K(x,\mathrm dy)\) 为 Markov 核。假设存在可测提升核，输出同时带有 \(w\in F(y)\)、真图残差

\[
E(x,y,w)=\|x-y-\lambda w\|.
\]

记 \(\widehat K\) 为精确分支输出核，记 \(K\) 为实际近似求根器的输出核。对每个输入对 \(x,x'\)，要求存在一个可测耦合核，其边缘分别为 \(\widehat K(x,\cdot)\) 和 \(\widehat K(x',\cdot)\)。在同一耦合下定义精确输出 \(\widehat y,\widehat y'\)。假设存在 \(c\ge0\) 使

\[
\left(\mathbb E\|\widehat y-\widehat y'\|^2\right)^{1/2}
\le c\|x-x'\|.
\tag{B1}
\]

近似求根器输出 \(y,y'\) 必须和上述精确输出放在同一个联合耦合空间。假设存在 \(q\ge0\) 使

\[
\|y-\widehat y\|\le qE,
\qquad
\|y'-\widehat y'\|\le qE'.
\tag{B2}
\]

最后假设同一耦合下的条件二阶残差满足

\[
\left(\mathbb E(E^2+E'^2)\right)^{1/2}
\le \varepsilon\|x-x'\|.
\tag{B3}
\]

则由 Minkowski 不等式，

\[
\begin{aligned}
W_2(K(x,\cdot),K(x',\cdot))
&\le \left(\mathbb E\|y-y'\|^2\right)^{1/2}\\
&\le (c+q\sqrt2\,\varepsilon)\|x-x'\|.
\end{aligned}
\tag{B4}
\]

因此只要

\[
c+q\sqrt2\,\varepsilon<1,
\tag{B5}
\]

这个近似 Markov 核在 (W_2) 中是收缩的。若 (P_2(H)) 完备且核保持有限二阶矩，则存在唯一不变律，并满足几何 (W_2) 收敛。

## 证明

取 B1 所用的共同分支耦合，并把近似输出 (y,y') 放在同一个耦合空间。三角不等式给出

\[
\|y-y'\|
\le \|\widehat y-\widehat y'\|+qE+qE'.
\]

对平方可积随机变量取 (L^2) 范数，并使用 Minkowski，

\[
\|y-y'\|_{L^2}
\le \|\widehat y-\widehat y'\|_{L^2}
 +q\|E+E'\|_{L^2}.
\]

又有

\[
\|E+E'\|_{L^2}\le \sqrt2\,(\mathbb E(E^2+E'^2))^{1/2}.
\]

代入 B1 和 B3 得 B4。因为 (W_2) 是所有耦合的下确界，任意一个构造出的耦合都给出 B4。B5 下，Markov 算子在 \(P_2(H)\) 上是严格收缩。Banach 不动点定理给唯一不变律和几何收敛。证毕。

## DD 如何进入 B2 和 B3

B2 需要一个局部真实误差界。它可以来自 DD 的真残差 EB、强单调性、图块逆 Lipschitz 界或明确的分支选择证书。单有算法残差不能推出 B2。B2 的量词是同一联合耦合中的几乎处处样本。

B3 是对同一分支耦合的二阶误差预算。它是成对输入的相对条件，不能由分别按 \(d(x,S)\) 和 \(d(x',S)\) 给出的单点 DD 预算自动推出。它可以由 pairwise residual Lipschitz 条件、受限输入对或新的耦合误差定理得到。逐分支残差零集和完整 law-step 仍需分开记录。

<a id="markov-paired-residual-review"></a>
## 后续质量复核：成对残差预算的退化与修订

若 \(\mathbb E(E^2+E'^2)\) 使用同一实际求根器的固定提升边缘，则原 (B3) 对每个输入对成立会强制所有输入的 \(E=0\) 几乎处处。取 \(x'=x\) 即得。即使只允许异点，在无孤立点的工作域，令 \(x'\to x\) 且用 \(\mathbb E E^2\le\varepsilon^2\|x-x'\|^2\)，结论相同。因此原推导和有限对数值复算成立，但全空间版本不能给非零求根误差的预算。这里的 \(E=\|x-y-\lambda w\|\) 是带真图见证 \(w\in F(y)\) 的方程残差，与 DD 输出真残差 \(r_F(y)=d(0,F(y))\) 不同。输出到特定精确分支的逆稳定性也须另证。

允许非零误差的一个全空间版本是保留 B1 和正确的四个边缘，在同一耦合下设 \(e=y-\widehat y,\ e'=y'-\widehat y'\)，以
\[
\|e-e'\|_{L^2}\le\eta\|x-x'\|
\tag{B3'}
\]
替代 B2–B3。在给定的可测耦合下，直接从 \(y-y'=(\widehat y-\widehat y')+(e-e')\) 得 \(W_2(K(x,\cdot),K(x',\cdot))\le(c+\eta)\|x-x'\|\)。成对核可测且保持有限二阶矩时，\(c+\eta<1\) 给原文的不变律和律收敛。最小校准为实线上 \(\lambda=1,F(y)=y\)，精确输出 \(\widehat y=x/2\)，近似输出 \(y=x/2+b\)（\(b\ne0\)）。方程残差恒为 \(2|b|\)，但 \(e=e'=b\)，所以 B3' 取 \(\eta=0\)，近似核仍以 \(1/2\) 收缩，其固定点为 \(2b\)。这是已有耦合收缩的扰动接口。从 DD 的真实分支图推出 B3' 仍是开放义务。

## 若 B3 不能成立

若只能得到

\[
\left(\mathbb E(E^2+E'^2)\right)^{1/2}\le \eta(x,x'),
\]

则同一证明给出加性桥

\[
W_2(K(x,\cdot),K(x',\cdot))
\le c\|x-x'\|+q\sqrt2\,\eta(x,x').
\]

当 \(\eta\) 是统一常数时，这给出收缩球或邻域稳定性，不能推出全局严格 Markov 收缩。这个版本与单点 DD 预算相容，优先于强行假设 B3。

## 这个桥的确切价值

B4 说明 DD 不直接产生 Markov 核耦合。DD 只有在已有共同分支耦合和残差到输出误差界时，才可以支付一部分收缩余量。新增信息是一个可计算的误差预算

\[
\varepsilon < \frac{1-c}{q\sqrt2},
\]

它把内层近似求根精度和 law-space 收缩余量放进同一合同。

## 目前状态

这是一个候选桥。它的证明是条件性的，尚未证明任意集合值近端关系都满足 B2，也尚未证明 DD 的现有条件门自动给出 B3。若后续只能在已有强收缩模型中使用，它将作为接口定理和停止准则，而不是新的 Markov 收缩理论。

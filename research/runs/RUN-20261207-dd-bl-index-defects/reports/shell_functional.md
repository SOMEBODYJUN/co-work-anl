# 功能型壳层路线

## 目标

把 Brezis--Lieb 的“主体加逃逸余量”方法接到 DD 的尺度壳，而不是把一般 Brezis--Lieb 引理重新命名。

## 可直接闭合的壳层接口

令 (G(t)=t^2+g(t)^2)、
\(epsilon(t)=g(t)^2/2-D(t)\)，并用能量坐标 (v=G(t))。一条最坏轨道的相邻壳为

\[
I_j=[v_{j+1},v_j],
\qquad
v_j-v_{j+1}=2\epsilon(G^{-1}(v_j)).
\]

定义两种连续壳成本

\[
T_j^\ast=\int_{I_j}\frac{dv}{2\epsilon(G^{-1}v)},
\qquad
W_j^\ast=\int_{I_j}\frac{g(G^{-1}v)}{2\epsilon(G^{-1}v)}\,dv.
\]

离散成本分别是一步和真实步帽 (g(G^{-1}(v_{j+1})))。于是可以定义可计算的壳层解耦余量

\[
q_j=1-T_j^\ast,
\qquad
r_j=g(G^{-1}(v_{j+1}))-W_j^\ast.
\]

它们衡量“把一整个 DD 壳替换成连续极限密度”时丢掉的量。现有 IQ7 只给相对上下界，没有把这些余量作为独立对象登记。

## 一个可证明的统一可积性门

设 (E(v)=2\epsilon(G^{-1}v))、(H(v)=g(G^{-1}v))。在每个壳上假设 (E,H>0)，并定义

\[
\eta_j=\frac{\operatorname{osc}_{I_j}E}{\inf_{I_j}E},
\qquad
\zeta_j=\frac{\operatorname{osc}_{I_j}H}{\inf_{I_j}H}.
\]

若沿趋零壳层满足

\[
\eta_j\to0,
\qquad
\zeta_j\to0,
\qquad
\sum_j\eta_j\frac{|I_j|}{\inf_{I_j}E}<\infty
\]

并且

\[
\sum_j\left(
\zeta_j+\eta_j\right)\frac{|I_j|\inf_{I_j}H}{\inf_{I_j}E}<\infty,
\]

则

\[
\sum_j |q_j|<\infty,
\qquad
\sum_j |r_j|<\infty.
\]

若分母只满足统一可积性而不满足逐壳一致振荡，则可用 Brezis--Lieb 的增长分解对截断壳成本证明归一化余量趋零。这里的统一可积性必须施加在 (1/E) 和 (H/E) 的壳密度上，而不是只施加在 (g) 或 (epsilon) 各自的点态上。

## 对 DD 长度和计步的意义

若 (sum_j q_j) 和 (sum_j r_j) 有限，离散计步与壳积分的差是有限常数，实际长度与壳积分的差也是有限常数。若参考积分发散，则相对余量趋零仍能保留计步或长度的首项。这样得到的是“极限主体加可控壳余量”的 DD 版本，能够区分

- 只知道 (g) 和 (epsilon) 的独立上极限
- 知道同一壳内 (g,epsilon) 如何配对
- 还知道真实轨道是否集中在少数坏壳

## 不能直接宣称的部分

一般 (J(g,epsilon)=g/\epsilon) 不是对 ((g,epsilon)) 的加性泛函，不能无条件写成标准 Brezis--Lieb 分解。需要先固定能量坐标、截断到正分母盒，或明确给出增长分解和统一可积性。只有逐点收敛没有壳密度的统一可积性时，集中坏壳会保留非零余量。

本路线当前是 candidate。它的下一项是把上述壳层余量接到一个完整非线性原图族，并证明余量的有限性改善已有 IQ3--IQ4 的计步或长度首项。

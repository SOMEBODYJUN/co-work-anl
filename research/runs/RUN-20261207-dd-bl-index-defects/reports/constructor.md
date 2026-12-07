# 构造席报告

## 1. 文献方法的可迁移部分

Brezis--Lieb 的 Lp 结论是。原文是 H. Brezis 与 E. Lieb，*A relation between pointwise convergence of functions and convergence of functionals*，Proceedings of the American Mathematical Society 88 (1983), 486--490，DOI 10.1090/S0002-9939-1983-0699419-3。

Brezis--Lieb 的 Lp 结论是

\[
\|f_n\|_p^p-\|f_n-f\|_p^p\longrightarrow\|f\|_p^p.
\]

一般形式控制

\[
\int\left|j(f_n)-j(f_n-f)-j(f)\right|\,d\mu\longrightarrow0.
\]

证明的关键是先写成核心与逃逸量，再用增长分解、点态收敛和统一可积性控制余量。缺少统一可积性时，集中在越来越小集合上的逃逸量会破坏解耦。

## 2. DD 的联合上极限余量

在同一尺度 t 的所有真实边上形成集合

\[
\mathcal C_t\ni(r',z,\sigma),
\qquad r'=a/t,\quad z=\lambda r_F(y)/t,
\quad \sigma=[-\Phi(t)]_+/t^2.
\]

固定目标比例 r，定义联合障碍

\[
G_r(t)=\sup_{(r',z,\sigma)\in\mathcal C_t}
       \left[\sigma-\Sigma(r,z)\right].
\tag{BL-DD1}
\]

在 DD2 的共同前件下，

\[
\limsup_{t\downarrow0}G_r(t)\le0
\]

是零端联合补偿门。上确界必须保留同一条边上的 z 与 sigma 配对。

分别取

\[
z^+=\limsup_{t\downarrow0}\sup_{\mathcal C_t}z,
\qquad
\sigma^+=\limsup_{t\downarrow0}\sup_{\mathcal C_t}\sigma
\]

形成独立上包络

\[
G_r^{\rm sep}=\sigma^+-\Sigma(r,z^+).
\]

当 \(\mathcal C_t\) 相对紧且 \(\Sigma(r,\cdot)\) 在相关支上连续非减时，

\[
\Delta_r:=\limsup_{t\downarrow0}G_r(t)-G_r^{\rm sep}\ge0.
\tag{BL-gap}
\]

证明取逼近 sigma+ 的真实边列，再取 z 的收敛子列。该子列的 z 不超过独立上极限，故其联合障碍不小于矩形外包络的障碍。

Delta_r 大于零表示高缺陷和高残差没有出现在同一条边上。于是独立上极限可能错误地通过 DD 门。只有在极值边同时逼近两个坐标极值等配对条件下，才可得到 Delta_r 等于零。

## 3. 逐边解耦缺口与平均收敛率

对合法轨道令

\[
\kappa_j=t_{j+1}/t_j,
\qquad
K_j=K(L_j,\sigma_j),
\qquad
\delta_j=\log(K_j/\kappa_j)\ge0.
\]

只要 K_j 是同边有效的比例上界，就有精确恒等式

\[
\frac1n\log\frac{t_n}{t_0}
=\frac1n\sum_{j<n}\log K_j
-\frac1n\sum_{j<n}\delta_j.
\tag{BL-rate}
\]

因此若

\[
\limsup_n\frac1n\sum_{j<n}\log K_j\le \beta_K,
\qquad
\liminf_n\frac1n\sum_{j<n}\delta_j\ge \delta,
\]

则实际距离指数满足

\[
\limsup_n\frac1n\log(t_n/t_0)\le \beta_K-\delta.
\]

当 beta_K 大于等于零而 delta 大于 beta_K 时，这个后验缺口仍能认证收敛。它保留了同一条边上的正则和单调数据，信息量高于分别取 L+ 与 sigma+ 后套入一个矩形界。

## 4. 严格分离模型

取 lambda 等于 ell 等于 1、S 等于 {0}，

\[
F(u,v)=(u,-3v),
\qquad
J(x_1,x_2)=(x_1/2,-x_2/2).
\]

这个完整单值原图的最佳正则常数为 L 等于 1，最佳统一缺陷为 sigma 等于 3/4，而每条边的真实距离比为 kappa 等于 1/2。C483 的逐边自由上界为

\[
K(1,3/4)=\min\left\{\frac32,\sqrt{\frac54}\right\}
=\sqrt{\frac54}>1.
\]

单独的正则和单调指数因此无法认证收缩，实际轨道却以 1/2 几何收缩。逐边缺口为

\[
\delta=\log\left(\frac{\sqrt{5/4}}{1/2}\right)>0,
\]

代入 (BL-rate) 后准确恢复

\[
\log(t_n/t_0)/n=\log(1/2).
\]

这个模型说明分别取两个指数再取上极限会丢掉同边耦合。它也说明新量必须使用实际边或联合原图，不能只把两个指数换一种记号。

## 5. 功能型候选

在尺度壳或方向测度 nu_n 上，可尝试对 profile z_n 等于 z 加 r_n 使用

\[
\mathcal R_n=
\int\left|J(z_n)-J(r_n)-J(z)\right|\,d\nu_n.
\]

若 J 满足 Brezis--Lieb 型增长分解，r_n 趋于零几乎处处，且相关增长函数统一可积，则 R_n 趋于零。对 DD 最容易先处理的是二次余量 J(g,D) 等于 g^2/2 减 D。对 J 等于 K 的 p 次方还需要在选定紧盒上验证增长条件。当前这部分仍是候选推广，不把一般功能型解耦写成已完成定理。

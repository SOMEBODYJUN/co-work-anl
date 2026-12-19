# 统一本质 (H/q) 几何的 SIAM 应用链

本文是 `research/ppa` 的独立应用报告，不修改主稿。目标是把 [C529 近端步距离剖面](research/topics/common_structure/ppa_distance_profile.md) 编译成两个可复核的优化模型。每条路线都固定原算子、完整近端关系、解集和量词，然后从原模型直接核验 (H)-profile，最后给出收敛率、物理步长预算和数值检查。报告只把已经逐式证明的模型特化写成应用结论，不宣称公开文献优先性。

## 1. 统一的可复用接口

令 (X) 为有限维 Hilbert 空间，(F:X\rightrightarrows X) 满足 (S=\operatorname{zer}F\neq\varnothing)，步长 (\lambda>0)，并令

\[
J_{\lambda F}=(I+\lambda F)^{-1},qquad x^+=J_{\lambda F}x.
\]

取完整图边 ((y,v)\in\operatorname{gph}F)，其中 (x=y+\lambda v)，并令

\[
t=d(x,S),qquad a=d(y,S),qquad s=\lambda\lVert v\rVert,
\]

\[
q_{y,v}(\tau)=\frac{d(y+\tau v,S)^2}{\lVert v\rVert^2},qquad
H_{y,v}(\tau)=q_{y,v}(\tau)-\tau^2.
\]

以下是本报告使用的 profile 证书。给定 (0\le\kappa<1)、(L>0)、(\sigma\ge0)，若所有受检图边满足

\[
H+\kappa\tau^2 \text{在 }[0,\lambda]\text{ 上凹},qquad
H(0)\le\lambda^2L^2,qquad
H'_-(\lambda)\ge-\frac{2\sigma}{\lambda}q(\lambda),
\]

则 [C529 定理 1](research/topics/common_structure/ppa_distance_profile.md#ppa-profile-sharp-threshold) 给出

\[
\frac{a}{t}\le \rho(\kappa,L,\sigma),\tag{1}
\]

其中

\[
\rho(\kappa,L,\sigma)=\min\left{
L\frac{A+\sqrt{A^2+4\sigma}}2,
L\sqrt{\frac{1+2\sigma}{1+\kappa+L^2}}
\right},qquad A=\sqrt{1-\kappa}.\tag{2}
\]

当 (\rho<1) 且完整近端对所有输入存在时，所有选择都满足

\[
d(x^{k+1},S)\le \rho\,d(x^k,S),qquad
k\ge \frac{\log(d(x^0,S)/\varepsilon)}{-\log\rho}\tag{3}
\]

即可达到距离精度 (\varepsilon)。若还能逐步验证一个非负势 (W) 使

\[
s_k+W(d(x^{k+1},S))\le W(d(x^k,S)),\tag{4}
\]

则 [JP3 联合证书](research/canonical/unified_ppa_joint_certificates.md#ujc-theorem) 给出物理长度和尾界。本文两个模型都直接给出 (s_k)，因此不需要把独立的最坏距离和最坏步长重新拼接。

### 实施时的四项检查

1. **算子和解集**。证明 (S=\operatorname{zer}F)，并区分原算子与为了表示 DR 映射而定义的有效算子。
2. **完整覆盖**。证明 (J_{\lambda F}) 对所有 (x) 非空。单值线性模型直接检查 (I+\lambda A) 可逆，子空间 DR 通过正交投影给全域覆盖。
3. **profile 条件**。对每个完整图边计算 (q(\tau)) 和 (H(\tau))，不能只用一条数值轨道。
4. **复杂度和实验**。分别记录 (d_{k+1}/d_k)、(s_k/d_k)、profile 斜率和预测常数。浮点实验只作回归测试，不能代替解析覆盖证明。

## 2. 路线 A：纯旋转单调 VI 与退化双线性鞍点

### 2.1 模型、解集和 PPA

取 (X=\mathbb R^2)，

\[
R=\begin{pmatrix}0&-1\\1&0\end{pmatrix},qquad
F(z)=\omega Rz,qquad \omega>0.\tag{A1}
\]

在全空间上的变分不等式是寻找 (z^\star) 使

\[
\langle F(z^\star),z-z^\star\rangle\ge0\quad(\forall z\in\mathbb R^2).
\]

由于可选方向任意，这等价于 (F(z^\star)=0)，所以

\[
S=\operatorname{zer}F=\{0\}.\tag{A2}
\]

该算子连续、全域定义、最大单调，并且

\[
\langle Fz-Fw,z-w\rangle=0.\tag{A3}
\]

因此它没有正的强单调模。它也正是退化双线性鞍点的 saddle operator。取 (L(u,v)=-\omega uv)，则

\[
F(u,v)=(\partial_uL,-\partial_vL)=(-\omega v,\omega u).
\]

PPA 是

\[
(I+\lambda\omega R)y=x,qquad x^+=y.\tag{A4}
\]

因为

\[
\det(I+\lambda\omega R)=1+\lambda^2\omega^2>0,
\]

所以完整近端在整个 (\mathbb R^2) 上单值，且

\[
J_{\lambda F}=(I+\lambda\omega R)^{-1}
=\frac{I-\lambda\omega R}{1+\lambda^2\omega^2}.\tag{A5}
\]

### 2.2 逐边核验 (H)-profile

任取非零图边 ((y,v))，有 (v=\omega Ry)，从而

\[
\langle y,v\rangle=0,qquad
\lVert v\rVert=\omega\lVert y\rVert.\tag{A6}
\]

因 (S={0})，所有 (\tau\in\mathbb R) 都满足

\[
q_{y,v}(\tau)
=\frac{\lVert y+\tau v\rVert^2}{\lVert v\rVert^2}
=\frac1{\omega^2}+\tau^2,qquad
H_{y,v}(\tau)=\frac1{\omega^2}.\tag{A7}
\]

因此可以在整条实轴上取

\[
\kappa=0,qquad \sigma=0,qquad L=\frac1{\lambda\omega}.\tag{A8}
\]

三个 profile 条件都是等式或常值条件

\[
H(0)=\lambda^2L^2,qquad H'_-(\lambda)=0,qquad H+0\cdot\tau^2\text{ 为常数}.
\]

同时

\[
Q=q_{y,v}(\lambda)=\frac1{\omega^2}+\lambda^2,qquad
\frac{a}{t}=\sqrt{\frac{H(0)}Q}
=\frac1{\sqrt{1+\lambda^2\omega^2}}.\tag{A9}
\]

把 (A8) 代入 (2)，能量支直接给出同一个常数

\[
\rho_A=\frac{L}{\sqrt{1+L^2}}
=\frac1{\sqrt{1+\lambda^2\omega^2}}<1.\tag{A10}
\]

这里 profile 不是对某个轨道的事后拟合。由于任意 (y) 都产生同一个恒等式 (A7)，它对完整图的所有边同时成立。

### 2.3 收敛、长度和复杂度

由 (A5) 或 (A10)，有精确距离率

\[
d(x^{k+1},S)=\rho_A\,d(x^k,S),qquad
\rho_A=(1+\lambda^2\omega^2)^{-1/2}.\tag{A11}
\]

因此达到 (d(x^k,S)\le\varepsilon) 所需的迭代次数满足

\[
k\ge
\frac{\log(d(x^0,S)/\varepsilon)}{\tfrac12\log(1+\lambda^2\omega^2)}.\tag{A12}
\]

物理步长也能精确计算

\[
s_k=\lVert x^k-x^{k+1}\rVert
=\lambda\lVert v^{k+1}\rVert
=\lambda\omega\rho_A\,d(x^k,S).\tag{A13}
\]

于是全轨道长度和尾长满足

\[
\sum_{k=0}^{\infty}s_k
=\frac{\lambda\omega\rho_A}{1-\rho_A}\,d(x^0,S),qquad
\sum_{j=k}^{\infty}s_j
=\frac{\lambda\omega\rho_A}{1-\rho_A}\,d(x^k,S).\tag{A14}
\]

### 2.4 相对已有结果的新增内容与边界

标准最大单调 PPA 理论对 (A1) 只使用单调性，给出 Fejér 型不增和平方步长可和。由于强单调模为零，它不从原算子的一般假设推出严格线性率。这里新增的是一个可复用的模型级编译规则

\[
\text{skew block }F=\omega R
\Longrightarrow
(H,\kappa,L,\sigma)=\left(\omega^{-2},0,(\lambda\omega)^{-1},0\right)
\Longrightarrow
\rho_A=(1+\lambda^2\omega^2)^{-1/2}.
\]

该结论没有宣称优于所有针对特定线性系统的谱分析。它展示了 (H)-profile 如何在零强单调度下识别旋转带来的正交增益，并同时输出物理长度预算。若加入扰动 (e_k) 使实际步满足

\[
d(x^{k+1},S)\le\rho_A d(x^k,S)+e_k,\tag{A15}
\]

则直接有

\[
d(x^k,S)\le\rho_A^k d(x^0,S)
+\sum_{j=0}^{k-1}\rho_A^{k-1-j}e_j.\tag{A16}
\]

(A16) 是误差递推，不把它冒充新的非精确 PPA 定理。若需要把误差接入完整近端关系，应再按 [unified PPA inexact interfaces](research/canonical/unified_ppa_inexact_interfaces.md) 核验误差的图量词。

## 3. 路线 B：两子空间可行性的 Douglas–Rachford / ADMM

### 3.1 真实优化模型与 DR 映射

设 (U,V\subset\mathbb R^2) 是过原点的直线，夹角为

\[
0<\theta<\frac\pi2.
\]

考虑分裂的凸可行问题

\[
\min_{u,v}\ \delta_U(u)+\delta_V(v)
\quad\text{s.t. }u-v=0,\tag{B1}
\]

其中 (\delta_C) 是集合 (C) 的指标函数。其解集是 (U\cap V=\{0\})。这是两块指标函数的标准 ADMM 问题，也等价于求解

\[
0\in N_U(z)+N_V(z).\tag{B2}
\]

令 (P_U,P_V) 为正交投影，(R_U=2P_U-I)、(R_V=2P_V-I) 为反射。Douglas–Rachford 迭代为

\[
z^{k+1}=Tz^k,qquad
T=I-P_U+P_VR_U
=\frac12(I+R_VR_U).\tag{B3}
\]

因为 (R_VR_U) 是转角 (2\theta) 的正交旋转，所以

\[
T=\cos\theta R_\theta,qquad
\lVert Tz\rVert=\cos\theta\lVert z\rVert.\tag{B4}
\]

每一步只需两次投影，覆盖是全域的。对应的 scaled ADMM 实现可以写成

\[
\begin{aligned}
u^{k+1}&=P_U(v^k-w^k),\\
v^{k+1}&=P_V(u^{k+1}+w^k),\\
w^{k+1}&=w^k+u^{k+1}-v^{k+1}.
\end{aligned}\tag{B5}
\]

标准对偶化把 (B5) 的对偶状态变为 (B3) 的 DR 状态。下面的 (H/q) 证书针对这个完整 DR 状态，原始残差可以由 (B5) 同步记录。

### 3.2 把 DR 映射编译成 PPA 并核验 profile

由于 (0<\cos\theta<1)，(T) 可逆且处处定义。定义有效单调算子

\[
F_\theta=T^{-1}-I.\tag{B6}
\]

则 (T=J_{F_\theta})，即 DR 一步正是步长 (\lambda=1) 的 PPA。由

\[
T^{-1}=\sec\theta,R_{-\theta}
\]

可得

\[
F_\theta=\tan\theta
\begin{pmatrix}0&1\\-1&0\end{pmatrix}.\tag{B7}
\]

它是全域连续的斜对称算子，因而最大单调。其零集仍为

\[
S=\operatorname{zer}F_\theta=\operatorname{Fix}T=\{0\}.\tag{B8}
\]

对任意图边 (v=F_\theta y)，有

\[
\langle y,v\rangle=0,qquad
\lVert v\rVert=\tan\theta\lVert y\rVert.\tag{B9}
\]

因此

\[
q_{y,v}(\tau)=\cot^2\theta+\tau^2,qquad
H_{y,v}(\tau)=\cot^2\theta.\tag{B10}
\]

profile 参数为

\[
\kappa=0,qquad \sigma=0,qquad L=\cot\theta.\tag{B11}
\]

代入 (2) 的能量支，得到

\[
\rho_B=\frac{L}{\sqrt{1+L^2}}
=\frac{\cot\theta}{\csc\theta}
=\cos\theta.\tag{B12}
\]

这与 DR 的直接矩阵计算 (B4) 完全一致。profile 条件对每个 (y) 同时成立，且不依赖选择哪一条非零轨道。零点 (y=0) 时 PPA 输出仍为零，单独满足完整零输入政策。

### 3.3 收敛、长度和角度复杂度

距离率和迭代复杂度为

\[
d(z^{k},S)=(\cos\theta)^k d(z^0,S),qquad
k\ge\frac{\log(d(z^0,S)/\varepsilon)}{-\log(\cos\theta)}.\tag{B13}
\]

DR 物理步长有精确表达

\[
\lVert z^{k+1}-z^k\rVert
=\lVert(T-I)z^k\rVert
=\sin\theta\,d(z^k,S).\tag{B14}
\]

因此

\[
\sum_{k=0}^{\infty}\lVert z^{k+1}-z^k\rVert
=\frac{\sin\theta}{1-\cos\theta}d(z^0,S)
=\cot\frac{\theta}{2}\,d(z^0,S).\tag{B15}
\]

当 (\theta) 很小时，(B13) 量化子空间几何导致的慢收敛。当 (\theta) 接近 (\pi/2) 时，DR 一步接近终止，但有效算子 (B7) 的系数变大。这个 trade-off 可直接在 profile 参数 (L=\cot\theta) 中读取。

### 3.4 相对已有结果的新增内容与边界

子空间 DR 的 (\cos\theta) 线性率本身是经典的，本报告不把它作为新收敛定理。新增的是一条可迁移的证书链

\[
(U,V,\theta)
\Longrightarrow
T=\tfrac12(I+R_VR_U)
\Longrightarrow
F_\theta=T^{-1}-I
\Longrightarrow
(H,\kappa,L,\sigma)=(\cot^2\theta,0,\cot\theta,0)
\Longrightarrow
\rho_B=\cos\theta.
\]

这条链把原始投影几何、有效 PPA 图和物理长度放在同一个量词下。它还给出了一个可用于近似投影的诊断模板。若每步的 DR 状态误差可认证为 (\eta_k)，并且

\[
\lVert z^{k+1}-Tz^k\rVert\le\eta_k,
\]

则

\[
d(z^{k+1},S)\le\cos\theta\,d(z^k,S)+\eta_k,\tag{B16}
\]

从而可用与 (A16) 相同的卷积界。要把 (B16) 写回 ADMM 的原始和对偶残差，必须另外证明 scaled 变量到 DR 状态的线性变换及其误差范数，这里不把它省略为“等价所以自动成立”。

## 4. 两条路线的比较与可复用主线

| 项目 | 路线 A，旋转 VI / 退化鞍点 | 路线 B，DR / ADMM 子空间可行性 |
|---|---|---|
| 原始模型 | 全空间单调 VI，等价纯双线性 saddle | 两指标函数共识问题，等价子空间可行性 |
| 解析算子 | (F=\omega R) | (A=N_U,B=N_V)，有效 (F_\theta=T^{-1}-I) |
| 解集 | (S=\{0\}) | (S=U\cap V=\{0\}=\operatorname{Fix}T) |
| 完整近端 | (I+\lambda\omega R) 可逆 | 投影全域，且 (T) 在 (0<\theta<\pi/2) 时可逆 |
| profile | (H=\omega^{-2})，((\kappa,L,\sigma)=(0,(\lambda\omega)^{-1},0)) | (H=\cot^2\theta)，((\kappa,L,\sigma)=(0,\cot\theta,0)) |
| 精确距离率 | ((1+\lambda^2\omega^2)^{-1/2}) | (\cos\theta) |
| 物理长度 | (\lambda\omega\rho_A d_0/(1-\rho_A)) | (\cot(\theta/2)d_0) |
| 现有一般定理的缺口 | 单调模为零时没有线性率 | DR 率已有，但没有统一的 (H/q) 与长度证书 |
| 本报告的新增 | 模型级 profile 编译和零强单调线性率 | 投影角度到有效 PPA profile 的编译和长度预算 |

最强的共同主线是保留完整图边，再用一个标量 profile 读出距离、步长和尾长。两条模型都满足以下可执行流程。

1. 由模型得到 (F)、(S) 和完整覆盖证明。
2. 对任意图边计算 (q_{y,v}(\tau))，而不是从采样轨道估计。
3. 检查 (H+\kappa\tau^2) 的凹性、(H(0)) 的上界以及末端左导数门。
4. 先用 (2) 得到距离收缩，再用精确步长关系或 (4) 得到物理长度。
5. 在实验中只验证解析预测和实现正确性，不用有限样本替代完整量词。

## 5. 可运行数值实验

下面脚本只依赖 NumPy。它同时复核路线 A 的 PPA 和路线 B 的 DR，打印 profile 常数、最大距离比和总步长。把代码保存为 `application_routes_experiment.py` 后运行 `python application_routes_experiment.py` 即可。

```python
import numpy as np


def route_a(omega=3.0, lam=0.4, n=20):
    R = np.array([[0.0, -1.0], [1.0, 0.0]])
    J = np.linalg.inv(np.eye(2) + lam * omega * R)
    x = np.array([1.0, -0.7])
    rho = 1.0 / np.sqrt(1.0 + (lam * omega) ** 2)
    ratios, h_errors, steps = [], [], []
    for _ in range(n):
        y = J @ x
        v = omega * (R @ y)
        t = np.linalg.norm(x)
        ratios.append(np.linalg.norm(y) / t)
        taus = np.linspace(0.0, lam, 11)
        H = []
        for tau in taus:
            H.append(np.linalg.norm(y + tau * v) ** 2 / np.linalg.norm(v) ** 2 - tau ** 2)
        h_errors.append(max(abs(np.asarray(H) - omega ** (-2))))
        steps.append(np.linalg.norm(x - y))
        x = y
    print("A predicted rho", rho)
    print("A max distance ratio", max(ratios))
    print("A max H error", max(h_errors))
    print("A measured length", sum(steps))
    print("A predicted length", lam * omega * rho / (1 - rho) * np.linalg.norm([1.0, -0.7]))


def route_b(theta=np.deg2rad(35.0), n=20):
    e1 = np.array([1.0, 0.0])
    e2 = np.array([np.cos(theta), np.sin(theta)])
    PU = np.outer(e1, e1)
    PV = np.outer(e2, e2)
    RU, RV = 2.0 * PU - np.eye(2), 2.0 * PV - np.eye(2)
    T = 0.5 * (np.eye(2) + RV @ RU)
    rho = np.cos(theta)
    x = np.array([0.8, -1.1])
    ratios, h_errors, steps = [], [], []
    for _ in range(n):
        y = T @ x
        Ftheta = np.linalg.inv(T) - np.eye(2)
        v = Ftheta @ y
        t = np.linalg.norm(x)
        ratios.append(np.linalg.norm(y) / t)
        taus = np.linspace(0.0, 1.0, 11)
        H = []
        for tau in taus:
            H.append(np.linalg.norm(y + tau * v) ** 2 / np.linalg.norm(v) ** 2 - tau ** 2)
        h_errors.append(max(abs(np.asarray(H) - (1.0 / np.tan(theta)) ** 2)))
        steps.append(np.linalg.norm(x - y))
        x = y
    print("B predicted rho", rho)
    print("B max distance ratio", max(ratios))
    print("B max H error", max(h_errors))
    print("B measured length", sum(steps))
    print("B predicted length", np.cos(theta) * 0 + np.sin(theta) / (1 - np.cos(theta)) * np.linalg.norm([0.8, -1.1]))


if __name__ == "__main__":
    route_a()
    route_b()
```

脚本中的 `H` 误差应接近机器精度，距离比应分别接近 (A10) 和 (B12)。如果把矩阵或投影改为近似实现，`H` 误差和递推残差会同时暴露，之后再按 (A15) 或 (B16) 加入经过认证的误差预算。

## 6. 结论与取舍

就可复用性而言，路线 A 是最短而最强的数学主线。它只需一个全域斜对称块，profile 为常数，所有量都能达到等式，并明确展示了标准单调 PPA 结论未覆盖的线性率。路线 B 提供真实分裂算法接口，把子空间角度、DR 反射、ADMM 投影调用和有效 PPA 图接到同一证书。它的收敛率本身是经典的，价值在于统一的逐边核验、物理长度预算和向近似投影的可扩展接口。

这两条路线共同支持一个谨慎的 SIAM 叙事。可以主张“给出可计算的 (H/q) 应用证书并在两个完整模型上达到精确常数”。不能主张“由单调性或 DR 一般性自动得到 profile 条件”，也不能把数值样本、某一条图值或 ADMM 的变量变换省略为完整覆盖证明。

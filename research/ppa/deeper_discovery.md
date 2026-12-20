# 超越一步界的发现：三角退化 VI 的锚 surplus、隐式偏置与 last iterate

## 状态与主张范围

这份记录给出一个可以独立验算的“下一层”结果。对象是有限维三角退化 VI，而不是把一步 profile 定理误写成一般非单调 PPA 定理。结论同时覆盖三个此前分开的现象。

1. `H/q` 的 concavity surplus 在这个模型中恰好等于沿零集方向的真实位移平方。
2. 该 surplus 可以累积成一个明确的隐式偏置。轨道收敛到零集中的某一点，通常不是初值的正交投影。
3. 这个 last-iterate 结论不使用 Fejér 单调性、KL 不等式或预先给定的 Lyapunov 函数。它来自正常坐标的几何收缩和 surplus 的可求和性。

这是一个模型定理和证明路线，尚未声称为整篇稿件的最终主定理。所有量词、完整 resolvent coverage 和零集均在下文固定。

---

## 1. 精确模型

令

\[
 U=\mathbb R^p,\qquad V=\mathbb R^q,\qquad X=U\times V,
\]

取任意矩阵 (B\in\mathbb R^{p\times q})，参数 (mu>0)、(\beta\ge0)，以及 (K\in\mathbb R^{q\times q}) 满足

\[
 K^{\mathsf T}=-K.
\]

定义

\[
 G(z)=(\mu I+K)z+\beta\|z\|^2z,
 \qquad
 F(u,z)=(Bz,G(z)).
 \tag{M}
\]

把 (F) 看作全空间上的单值 VI 映射。它是三角的，因为切向坐标 (u) 只被 (z) 驱动，而 (G) 不读取 (u)。零集为

\[
 S=\operatorname{zer}F=U\times\{0\}.
 \tag{S}
\]

确实，

\[
 \langle G(z),z\rangle
 =\mu\|z\|^2+\beta\|z\|^4,
\]

所以 (G(z)=0) 只可能有 (z=0)，而 (Bz=0) 自动成立。注意这里没有假设 (F) 在 (X) 上单调。由于第一分量 (Bz) 与 (Delta u) 的交叉项，(F) 可以是非单调的，这正是一个适合测试 profile 后端的退化 VI。

固定任意步长 (lambda>0)，完整近端关系和它的原图值写成

\[
 J_\lambda(x)=\{y:x-y\in\lambda F(y)\},
 \qquad v_y=F(y).
 \tag{J}
\]

“完整”表示每个 (x\in X) 的全部 (y\in J_\lambda(x)) 都被量化。下面证明该纤维其实是单点，因此可以把 (J_\lambda) 视为全域映射，但证明先不把单值性当作假设。

若 (K) 在 (V) 上有统一下界

\[
 \|Kz\|\ge \gamma\|z\|\qquad(z\in V)
 \tag{K-gamma}
\]

则允许 (gamma=0)。在二维旋转例中 (K=\gamma R)，(R^{\mathsf T}=-R)、(R^2=-I)，此时 (K-gamma) 取等。

---

## 2. 主定理

### 定理 A（完整 coverage、surplus 身份和 last-iterate 偏置）

对模型 (M)，任意 (lambda>0)，成立以下全称结论。

**(A1) 完整 resolvent 是全域单值。** 对每个 (x=(u,z)\in X)，存在唯一

\[
 y=(\widehat u,\widehat z)\in J_\lambda(x).
\]

它由

\[
 \widehat u=u-\lambda B\widehat z,
 \qquad
 z=\widehat z+\lambda G(\widehat z)
 \tag{A1}
\]

唯一决定。

**(A2) 正常坐标收缩。** 若 (K-gamma) 成立，令

\[
 \Delta_\lambda=\sqrt{(1+\lambda\mu)^2+\lambda^2\gamma^2},
 \qquad
 \rho_\lambda=\Delta_\lambda^{-1}<1.
 \tag{A2}
\]

则对每个近端输出

\[
 \|\widehat z\|\le\rho_\lambda\|z\|.
 \tag{A2'}
\]

当 (\beta>0) 时，只要 (widehat z\ne0)，不等式在正的径向项处严格加强。若 (K=\gamma R) 且 (\beta=0)，线性项达到等号。

**(A3) `H/q` profile 的曲率和锚 surplus 是精确的。** 对任意非零图边 (y=(\widehat u,\widehat z))、(v=F(y))，令

\[
 q_y(\tau)=\frac{d_S(y+\tau v)^2}{\|v\|^2},
 \qquad H_y(\tau)=q_y(\tau)-\tau^2.
 \]

则

\[
 q_y(\tau)
 =\frac{\|\widehat z+\tau G(\widehat z)\|^2}
 {\|B\widehat z\|^2+\|G(\widehat z)\|^2},
 \tag{A3-q}
\]

以及

\[
 H_y(\tau)
 =\frac{\|\widehat z\|^2
       +2\tau\langle\widehat z,G(\widehat z)\rangle
       -\tau^2\|B\widehat z\|^2}
 {\|B\widehat z\|^2+\|G(\widehat z)\|^2}.
 \tag{A3-H}
\]

因此 (H_y) 是二次函数，且

\[
 -\frac12H_y''(\tau)
 =\frac{\|B\widehat z\|^2}{\|v\|^2}.
 \tag{A3-curv}
\]

把一步输入写成 (x=y+\lambda v)，其 concavity surplus

\[
 D_y=H_y(\lambda)-\lambda H'_{y,-}(\lambda)-H_y(0)
\]

满足精确恒等式

\[
 \boxed{\quad
 \|v\|^2D_y=\lambda^2\|B\widehat z\|^2
       =\|P_Sx-P_Sy\|^2.
 \quad}
 \tag{A3-surplus}
\]

所以该 surplus 不是被丢掉的误差项。它正是一次近端步在零集方向产生的锚位移能量。

**(A4) 任意完整轨道的 last iterate 和显式偏置。** 从任意 (x^0=(u^0,z^0)) 出发，以完整近端关系迭代

\[
 x^{k+1}\in J_\lambda(x^k).
 \tag{A4-iter}
\]

由于 (A1) 的单值性，这是唯一轨道。它满足

\[
 \|z^k\|\le\rho_\lambda^k\|z^0\|,
 \tag{A4-normal}
\]

\[
 u^k=u^0-\lambda B\sum_{j=1}^k z^j,
 \qquad
 u^\infty:=u^0-\lambda B\sum_{j=1}^{\infty}z^j,
 \tag{A4-bias}
\]

并且

\[
 x^k\longrightarrow x^\infty=(u^\infty,0)\in S.
 \tag{A4-limit}
\]

尾部有统一显式界

\[
 \|x^\infty-x^k\|
 \le
 \left(\rho_\lambda^k
       +\frac{\lambda\|B\|\rho_\lambda^{k+1}}
                    {1-\rho_\lambda}\right)\|z^0\|.
 \tag{A4-tail}
\]

实际物理轨道有限长，且

\[
 \sum_{k=0}^{\infty}\|x^{k+1}-x^k\|
 \le
 \frac{1+\rho_\lambda+\lambda\|B\|\rho_\lambda}
      {1-\rho_\lambda}\,\|z^0\|.
 \tag{A4-length}
\]

在此同时，

\[
 \sum_{k=0}^{\infty}\|P_Sx^{k+1}-P_Sx^k\|^2
 =\lambda^2\sum_{k=0}^{\infty}\|Bz^{k+1}\|^2
 \le\lambda^2\|B\|^2\sum_{k=0}^{\infty}\|z^{k+1}\|^2<\infty,
 \tag{A4-surplus-sum}
\]

而 (A4-bias) 给出更强的绝对可和性。故 (D_{y_k}) 所表示的锚 surplus 是隐式偏置的可计算预算。

### 线性 corollary（偏置与步长无关）

当 (\beta=0) 且 (C:=\mu I+K) 时，令 (M=I+\lambda C)。有

\[
 z^k=M^{-k}z^0,
 \qquad
 u^\infty=u^0-BC^{-1}z^0.
 \tag{L}
\]

特别地，若 (Bz^0\ne0)，则

\[
 x^\infty\ne P_Sx^0=(u^0,0).
 \tag{L-bias}
\]

偏置点却与 (lambda) 无关。这是一个清晰的隐式选择律，而不是一个仅存在性的收敛陈述。

---

## 3. 证明路线

### 步骤 1：完整 coverage 和单值性

给定 (x=(u,z))，方程 (x=y+lambda F(y)) 等价于 (A1)。只需解

\[
 \Psi_\lambda(w):=w+\lambda G(w)=z.
 \]

对任意 (w_1,w_2)，

\[
 \begin{aligned}
 \langle \Psi_\lambda(w_1)-\Psi_\lambda(w_2),w_1-w_2\rangle
 &=\|w_1-w_2\|^2
   +\lambda\langle G(w_1)-G(w_2),w_1-w_2\rangle \\
 &\ge (1+\lambda\mu)\|w_1-w_2\|^2.
 \end{aligned}
 \]

这里 (K) 的贡献为零，(\beta\|w\|^2w) 的梯度是单调的。有限维强单调且 coercive 的连续映射是全射，并由上式单射。因此 (widehat z) 存在且唯一，随后 (widehat u=u-lambda Bwidehat z) 唯一。这个步骤承担完整 fiber coverage，不能由 profile 单步式替代。

### 步骤 2：正常坐标的 skew-aware 收缩

设 (r=\|\widehat z\|)。由于 (K^{\mathsf T}=-K)，

\[
 z=[1+\lambda(\mu+\beta r^2)]\widehat z+\lambda K\widehat z,
\]

其中径向向量和 (K\widehat z) 正交。于是

\[
 \|z\|^2
 =[1+\lambda(\mu+\beta r^2)]^2r^2
   +\lambda^2\|K\widehat z\|^2
 \ge\big((1+\lambda\mu)^2+\lambda^2\gamma^2\big)r^2.
 \]

得到 (A2')。这一步保留了 skew 块，因而比仅用 (mu)-强单调的 (1/(1+lambdamu)) 估计更强。

### 步骤 3：直接计算 `H/q` 和 surplus

由于 (S=U\times\{0\})，

\[
 d_S(u,z)=\|z\|,
 \qquad P_S(u,z)=(u,0).
 ]

图边方向 (v=(B\widehat z,G(\widehat z))) 的法向部分是 (G(\widehat z))，所以直接展开

\[
 d_S(y+\tau v)^2=\|\widehat z+\tau G(\widehat z)\|^2.
 ]

减掉 (\tau^2)，得到 (A3-H)，再用 (H''=-2\|B\widehat z\|^2/\|v\|^2) 得

\[
 D_y=-\int_0^\lambda \tau H_y''(\tau)\,d\tau
     =\lambda^2\frac{\|B\widehat z\|^2}{\|v\|^2}.
 ]

同时 (P_Sx-P_Sy=(u,0)-(\widehat u,0)=\lambda(B\widehat z,0))，从而得到 (A3-surplus)。这给出一个结构性分类：在本模型中 profile 曲率全部来自 (Bz) 的切向驱动，正常坐标的 (K) 和 (\beta) 只改变 (q) 的法向部分。

### 步骤 4：迭代、偏置和有限长度

把 (A1) 用在 (x^k) 上即得

\[
 u^{k+1}=u^k-\lambda Bz^{k+1},
 \qquad \|z^{k+1}\|\le\rho_\lambda\|z^k\|.
 ]

几何级数立刻给出 (A4-normal)、(A4-bias) 和 (A4-tail)。实际步长满足

\[
 \|x^{k+1}-x^k\|
 \le \lambda\|B\|\|z^{k+1}\|
      +\|z^{k+1}-z^k\|
 \le \big(\lambda\|B\|\rho_\lambda+(1+\rho_\lambda)\big)
      \rho_\lambda^k\|z^0\|.
 ]

求和得到 (A4-length)。注意这里没有使用

\[
 \|x^{k+1}-s\|\le\|x^k-s\| \quad(s\in S),
 \]

因为该不等式一般为假，也没有调用任何 KL 斜率函数。

### 步骤 5：线性偏置恒等式

若 (\beta=0)，则 (z^{k+1}=M^{-1}z^k)，故 (z^k=M^{-k}z^0)。由 (M-I=\lambda C)，

\[
 \lambda\sum_{j=1}^{\infty}M^{-j}
 =\lambda M^{-1}(I-M^{-1})^{-1}
 =\lambda(M-I)^{-1}=C^{-1}.
 ]

代入 (A4-bias) 得 (L)。

---

## 4. 非 Fejér 的明确见证

取最简单的标量参数

\[
 p=q=1,qquad B=1,qquad K=0,qquad \mu=1,qquad \beta=0,qquad \lambda=1.
\]

于是

\[
 F(u,z)=(z,z),
 \quad S=\mathbb R\times\{0\},
 \quad T(u,z)=\left(u-\frac z2,\frac z2\right).
\]

从 (x^0=(0,1)) 出发，(x^1=(-1/2,1/2))。取零集中的点 (s=(1,0))，则

\[
 \|x^0-s\|^2=2,
 \qquad
 \|x^1-s\|^2=\left(\frac32\right)^2+\left(\frac12\right)^2=\frac52.
\]

因此轨道对 (S) 不是 Fejér 单调的，尽管

\[
 d_S(x^k)=2^{-k}d_S(x^0)
 \quad\text{且}\quad
 x^k\to\left(-1,0\right)\in S.
\]

该收敛也没有使用 KL。这里 (f(u,z)=z^2/2) 虽然可以事后提供一个平凡目标，但定理证明完全不需要它。其真正的选择信息来自 (A3-surplus) 和三角递推。

---

## 5. 读作“隐式偏置”的理由

初值的正交投影是 (P_Sx^0=(u^0,0))。但每个近端边的锚发生位移

\[
 P_Sx^k-P_Sx^{k+1}=\lambda Bz^{k+1}.
\]

因此极限点相对于正交投影的偏差恰好是

\[
 u^\infty-u^0=-\lambda B\sum_{j\ge1}z^j.
 \tag{Bias}
\]

在 (\beta=0) 时，(L) 把它化成 ( -BC^{-1}z^0)，不含步长。这个偏差由 profile 中的 (D_y) 逐步支付：每一步的平方支付为

\[
 \|P_Sx^k-P_Sx^{k+1}|^2=\|F(x^{k+1})\|^2D_{x^{k+1}}.
\]

一般 profile 定理只得到这些支付的逐步恒等式，不能自动保证其一阶总和有限。三角 VI 的额外正常收缩正好把它提升为

\[
 \sum_k\|P_Sx^{k+1}-P_Sx^k\|<\infty,
\]

从而产生一个可计算的 last-iterate selection law。这是超越单步 sharp bound 的实际增量。

---

## 6. 结构分类与可推广边界

### 6.1 曲率分类

对本模型的每条边，

\[
 q''(\tau)=2\frac{\|G(\widehat z)\|^2}{\|F(\widehat z)\|^2},
 \qquad
 -H''(\tau)=2\frac{\|B\widehat z\|^2}{\|F(\widehat z)\|^2}.
\]

两者之和恒为 (2)。因此 profile 的曲率分成正交的两块。

* (q''/2) 是法向恢复占比，由 (mu,K,\beta) 决定。
* (-H''/2) 是切向锚漂移占比，由 (B) 决定。
* (D_y=\lambda^2(-H''/2)) 是在步长 (lambda) 上累计的切向占比。

这个分类比只保留 (H(0))、(H'(\lambda)) 和 (H(\lambda)) 更细，因为它识别了 surplus 的来源，而不是只把它当作非负余项。

### 6.2 非线性项的作用

(\beta>0) 不改变零集，也不破坏完整 coverage。它只增大径向系数 (1+\lambda(\mu+\beta r^2))，所以正常坐标实际收缩至少为 (A2')，远离零点时更快。偏置公式 (A4-bias) 仍成立，但不再一般地与 (lambda) 无关。标量 (K=0) 情况下还可从递推得到

\[
 \lambda\mu\sum_{j\ge1}z^j
 +\lambda\beta\sum_{j\ge1}(z^j)^3=z^0,
\]

故当 (B,z^0>0) 时，非线性偏置的大小严格小于线性值 (Bz^0/\mu)。这提供了一个可验证的“正则化减小隐式偏置”结论，但需要在标量正锥上单独声明符号。

### 6.3 为什么不能升级成一般 profile 轨道定理

若只保留每一步的 (A3-surplus)，只能得到锚位移平方和的控制。平方可和不蕴含一阶可和。C522/C523 中的临界 profile 可以有距离收敛而物理长度无限，甚至在一般闭集上出现逃逸。因此本定理的 last-iterate 结论依赖三角模型的完整 coverage、正常坐标收缩和可显式求和的切向递推。它不能回流成任意闭集、任意多值 (F) 的结论。

---

## 7. 审计清单和后续路线

1. 先对 (A1) 做有限维强单调/coercive 的完整证明，保留 (J_\lambda(x)=\{T_\lambda x\}) 的身份。
2. 对 (A3-q)–(A3-surplus) 做逐项符号核验，特别是 (D_y) 的归一化必须乘回 (|v|^2)。
3. 用 (p=q=1) 的见证检查非 Fejér 数值，并把 (u^\infty-u^0) 与线性几何级数对照。
4. 若要进入正文，可把 A 定理作为“degenerate VI last-iterate compiler”应用，和当前二维旋转 VI 的 (S=\{0\}) 例并列。当前稿中的 profile theorem 仍只承担单步界。
5. 不能把这里的三角 (F) 称为标准双线性 saddle operator。若要声称 saddle，需要额外处理反向块 (-B^{\mathsf T}u)，其零集和锚 surplus 会改变，必须另做完整 fiber 证明。

---

## 8. 非平凡零集上的直接 `H/q` 收益

下面的标量实例把“曲率只是一种记账”这个疑问变成了一个可核验的严格收缩比较。它是定理 A 的 (p=q=1)、(B=\gamma)、(K=0)、(\beta=0) 特例，但单独写出可直接接到当前 SIOPT 主稿的 profile theorem。

取

\[
 F(u,n)=(\gamma n,\mu n),
 \qquad \mu,\gamma>0,
 \qquad S=\mathbb R\times\{0\}.
 \tag{NVI}
\]

对任意 (x=(u,n))，完整 resolvent 是

\[
 T_\lambda(u,n)
 =\left(u-\frac{\lambda\gamma}{1+\lambda\mu}n,
         \frac{n}{1+\lambda\mu}\right).
 \tag{NVI-T}
\]

因此真实距离收缩率为

\[
 \rho_{\rm exact}=\frac1{1+\lambda\mu}.
 \tag{NVI-rho}
\]

对每条非驻定边 (y=(\widehat u,\widehat n))、(v=F(y))，令 (M=\mu^2+\gamma^2)。则

\[
 q(\tau)=\frac{(1+\mu\tau)^2}{M},
 \qquad
 H(\tau)=\frac{1+2\mu\tau-\gamma^2\tau^2}{M},
 \tag{NVI-profile}
\]

从而

\[
 H''(\tau)=-2\frac{\gamma^2}{M},
 \qquad
 \kappa_*:=\frac{\gamma^2}{M}>0,
 \qquad
 H+\kappa_*\tau^2=\frac{1+2\mu\tau}{M}.
 \tag{NVI-kappa}
\]

这里 (H) 非 affine，且 (kappa_*) 由原始算子的一对可观测块 ((\gamma,\mu)) 直接编译出来。它不是预先注入的自由预算。

### 一个完全数值化的同 oracle 比较

在

\[
 (\mu,\gamma,\lambda)=(1,1,1)
 \tag{NVI-unit}
\]

处，(M=2)、(kappa_*=1/2)，真残差误差界为

\[
 d_S(y)=\frac1{\sqrt2}\,r_F(y),
 \qquad L=\frac1{\sqrt2}.
 \]

而 (H'_-(1)=0)，故最小 slope budget 为 (sigma=0)。把这个同一个完整图边代入 sharp two-branch theorem，

\[
 b_{0,1/2}=\sqrt{1-\kappa_*}=\frac1{\sqrt2},
 \qquad
 e_{L,1/2}(0)
 =\frac{1/\sqrt2}{\sqrt{1+1/2+1/2}}=\frac12.
 \]

两支都给出

\[
 \frac{d_S(T_1x)}{d_S(x)}\le\frac12,
 \tag{NVI-profile-rate}
\]

且由 (NVI-T) 取等。若完全丢弃 profile 曲率而强行使用同一 (L) 的 (kappa=0) 标量 energy branch，只能得到

\[
 \frac{d_S(T_1x)}{d_S(x)}
 \le \frac{L}{\sqrt{1+L^2}}
 =\frac1{\sqrt3}
 >\frac12.
 \tag{NVI-scalar-rate}
\]

这不是把 quarter-turn 的矩阵逆范数与弱证书比较，而是同一个非平凡零集、同一完整 graph query、同一 residual endpoint 数据下，额外返回 active profile curvature (kappa_*=1/2) 所带来的严格改善。对任意 (d_0>\varepsilon>0)，相应的认证调用次数满足

\[
 N_{\rm prof}
 =\left\lceil\frac{\log(d_0/\varepsilon)}{\log 2}\right\rceil,
 \qquad
 N_{\rm scalar}
 =\left\lceil\frac{\log(d_0/\varepsilon)}{\tfrac12\log 3}\right\rceil,
 \]

故 (N_{\rm prof}<N_{\rm scalar}) 在所有不落在天花板相等的比值上成立。这个比较只针对声明的 scalar endpoint certificate，不能外推为优于所有保留算子矩阵的分析。

在单位参数点，单步 surplus 也能直接读出。取输入法向量 (n=1)，则 (widehat n=1/2)，

\[
 H(0)=\frac12,quad H(1)=1,quad H'(1)=0,quad D=\frac12,quad
 \|v\|^2=\frac12,
\]

故 (|v|^2D=1/4)，正好等于

\[
 \|P_Sx-P_ST_1x|^2=\left|0-\left(-\frac12\right)\right|^2=\frac14.
\]

这给出一个 (S\ne\{0\})、(H) 非 affine、曲率 surplus 真实支付切向 last-iterate 偏置的完整端到端见证。

---

## 9. Surplus 作为严格的一步改进，而非只作解释

下面是一个直接从 secant 恒等式推出的附加命题。它不宣称所有 profile 都有正的 (delta)，只说明一旦原始模型能认证这个下界，(D) 就会严格改善原先丢弃 surplus 的 energy branch。

### 命题 B（surplus-paid energy branch）

在闭凸 (S) 上，设 (J_\lambda(x)\ne\varnothing) 对每个输入 (x\in U) 成立。以下条件须对每个 (x\in U) 和每个**非驻定** (y\in J_\lambda(x)) 同时成立，其中 (v=(x-y)/\lambda\)、(t=d_S(x)>0)，并令 (Q=q_y(\lambda)=t^2/\|v\|^2)。若 (t=0)，需另行假设完整近端纤维驻定，即 (J_\lambda(x)=\{x\})，该情形的距离比定义为零。在这些量词下，每个完整图边满足

\[
 d_S(y)\le \ell\|v\|,
 \qquad
 m=H'_{-}(\lambda)\ge-\frac{2\sigma Q}{\lambda},
 \qquad
 D\ge\delta Q,
 \tag{B-data}
\]

其中 (Q=H_y(\lambda)+\lambda^2=t^2/\|v\|^2)，(sigma\ge0)、(delta\ge0)。令 (L=\ell/\lambda)，并假设 profile 类非空。若 (1+2\sigma-\delta\ge0)，则每条这样的边满足

\[
 \boxed{
 \frac{d_S(y)}{d_S(x)}
 \le
 L\sqrt{\frac{1+2\sigma-\delta}{1+L^2}}.
 }
 \tag{B-bound}
\]

当 (delta>0) 时，该上界严格小于不记录 (D) 的同一 energy estimate

\[
 L\sqrt{\frac{1+2\sigma}{1+L^2}}.
 \tag{B-baseline}
\]

若同时有 (H+\kappa\tau^2) 凹，则还可以取它与现有 energy branch 的最小值：

\[
 \frac{d_S(y)}{d_S(x)}
 \le
 Lmin\left{
 \sqrt{\frac{1+2\sigma-\delta}{1+L^2}},
 \sqrt{\frac{1+2\sigma}{1+\kappa+L^2}}
 \right\}.
 \tag{B-combined}
\]

这里的 (delta) 是同一图边的真实 surplus 比率，不是另加一个抽象误差常数。原始模型若给出

\[
 D_y/Q_y
 =\frac{\|P_Sx-P_Sy\|^2}{d_S(x)^2}
 \ge\delta,
 \tag{B-compile}
\]

就可以直接调用 (B-bound)。

**证明。** 由精确分解

\[
 t^2-a^2=s^2+\lambda\|v\|^2m+\|v\|^2D,
 \qquad a=d_S(y),quad s=\lambda\|v\|,
 \]

和 (B-data)，有

\[
 t^2-a^2
 \ge s^2-2\sigma t^2+\delta t^2.
\]

所以 (a^2+s^2\le(1+2\sigma-delta)t^2)。残差界 (a\le Ls) 给出

\[
 a^2+s^2\ge a^2(1+L^{-2}),
 \]

合并即得 (B-bound)。若 (delta>0)，根号中的分子严格下降。第二项由原强凹 profile 的 energy branch 直接给出，取最小即得 (B-combined)。证毕。

### 单位退化 VI 中的 sharpness

对第8节的单位例 (F(u,n)=(n,n))、(lambda=1)，每条非驻定边都有

\[
 \frac{D}{Q}
 =\frac{\lambda^2\gamma^2}{(1+\lambda\mu)^2}
 =\frac14,
 \qquad L=\frac1{\sqrt2},qquad \sigma=0.
\]

因此 (B-bound) 给出

\[
 L\sqrt{\frac{1-1/4}{1+1/2}}=\frac12.
\]

由显式 resolvent (NVI-T)，实际比率恒为 (1/2)，故该 surplus-paid branch 在这个完整模型族上取等。若只保留 (L) 而把 (D) 丢掉，得到的同一分支是 (1/\sqrt3)。这说明在至少一个 (S\ne\{0\}) 的全域 VI 上，anchor surplus 不是叙事性余项，而是一个可认证且达到真实比率的严格改进项。

在不使用 (\kappa) 的标量 energy 分支上，(B-bound) 还把严格下降预算从

\[
 \sigma<\frac{1}{2L^2}
 \quad\text{提升为}\quad
 \sigma<\frac{1}{2L^2}+\frac{\delta}{2}.
 \tag{B-threshold}
\]

这只是 surplus branch 的阈值；若同时保留 root branch 或 (\kappa)-energy branch，整体阈值仍需取所有有效分支的最小上界。

### 一条算子级的 affine sharpness family

命题 B 的 sharpness 不必停留在一个数值点。归一化 (lambda=1)，取 (L>0)、(c\in(0,1))，令

\[
 \theta=1-c^2,
 \qquad \theta\ge Lc,
 \qquad
 \mu=\frac cL,
 \qquad
 \gamma=\frac{\sqrt\theta}{L},
 \]

并定义同一个全域线性 VI

\[
 F(u,n)=(\gamma n,\mu n),
 \qquad S=\mathbb R\times\{0\}.
 \tag{B-sharp-op}
\]

Here (I+F) is triangular with diagonal entries (1) and (1+mu>0), so the complete (\lambda=1) resolvent is globally single-valued and covered. The full graph residual identity is (d_S(u,n)=L\|F(u,n)\|).

取图输出 (y=(0,L))。此时

\[
 v=F(y)=(\sqrt\theta,c),
 \quad \|v\|=1,
 \quad x=y+v,
 \quad d_S(y)=L,
 \quad d_S(x)=L+c,
 \]

而全图真残差界恰为 (d_S(w)\le L\|F(w)\|)。沿该边

\[
 q(\tau)=(L+c\tau)^2,
 \qquad
 H(\tau)=L^2+2Lc\tau-\theta\tau^2,
 \]

因此

\[
 Q=(L+c)^2,
 \quad D=\theta,
 \quad m=2Lc-2\theta,
 \quad
 \delta=\frac{\theta}{(L+c)^2},
 \quad
 \sigma=\frac{\theta-Lc}{(L+c)^2},
 \quad
 \kappa=\theta.
 \]

所有 B-data 等号同时成立。特别地，

\[
 \frac{d_S(y)}{d_S(x)}=\frac{L}{L+c}
 =L\sqrt{\frac{1+2\sigma-\delta}{1+L^2}}
 =L\sqrt{\frac{1+2\sigma}{1+\kappa+L^2}}.
 \]

故 surplus branch 和 curvature-aware energy branch 在这条自然的全域线性 VI 族上同时 sharp。条件 (\theta\ge Lc) 正好保证 (sigma\ge0)。单位点 (L=c=1/\sqrt2) 回到 (F(u,n)=(n,n))、(delta=1/4) 和比率 (1/2)。


### 同一个正曲率 \(\kappa\) 下的严格提升见证

上面的 affine VI 族在 surplus branch 与 curvature-aware branch 同时取等，因而不能单独证明 surplus 严格优于已经保留 \(\kappa\) 的两分支界。下面的二维锥形 profile 消除这个疑问。令 \(\lambda=1\)，取水平线

\[
 y+\tau v=(\tau,0),\qquad y=(0,0),\quad v=(1,0),
\]

以及顶点为 \((T,0)\)、生成向量为

\[
 r_L=(-\sqrt7/4,3/4),\qquad r_R=(\sqrt3/2,1/2),\qquad T=1/5.
\]

令 \(S=(T,0)+\operatorname{cone}\{r_L,r_R\}\)。正交投影分别落在左、右射线上，所以完整距离 profile 为

\[
 q(\tau)=
 \begin{cases}
 \frac9{16}(\tau-\frac15)^2,&\tau<\frac15,\\
 \frac14(\tau-\frac15)^2,&\tau>\frac15.
 \end{cases}
 \tag{B-cone-profile}
\]

因而 \(H=q-\tau^2\) 凹，且 \(H+\frac7{16}\tau^2\) 仍凹。取 \(\kappa=7/16\)、\(L=\sqrt{H(0)}=3/20\)，则

\[
 Q=q(1)=\frac4{25},\quad m=H'_-(1)=-\frac85,
 \quad \sigma=5,
\]

\[
 D=H(1)-m-H(0)=\frac{59}{80},
 \qquad \delta=D/Q=\frac{295}{64}.
\]

所有 B-data 都取等号，且

\[
 1+2\sigma-\delta=\frac{409}{64},\qquad
 1+L^2=\frac{409}{400},\qquad
 S_\delta=\frac38=\frac{d_S(y)}{d_S(x)}.
\]

同一 \(\kappa\) 下，原两分支分别给出

\[
 e_{L,\kappa}^2=\frac{99}{584}>\frac9{64}=S_\delta^2,
 \qquad
 Lb_{\sigma,\kappa}=\frac{3(3+\sqrt{329})}{160}>\frac38.
\]

所以 surplus-paid branch 严格小于 curvature-aware energy branch 和 switching-anchor branch，且这不是相对于人为丢弃 \(\kappa\) 的弱基线的改进。这个锥形构造证明命题 B 在 profile 层面具有真正的新信息。若要把严格提升写成算子级全域结论，仍需额外构造一个对所有 proximal edges 统一满足该 \(\delta\) 的算子。现有 affine VI 已经提供全域 sharpness，但它在两条 energy 分支上同时取等。

### 一般化的锥形 sharpness compiler（energy branch）

上面的数值见证可以参数化。归一化 \(\lambda=1\)，给定 \(L,\sigma,\delta\) 并令

\[
 C=1+2\sigma-\delta>0,
 \qquad Q=\frac{1+L^2}{C},
 \qquad r=\frac{Q}{1-\sigma Q},
 \qquad T=1-r.
\]

若

\[
 0\le\sigma Q<1,\qquad r<1,\qquad L\le T,
 \qquad p:=\frac{1-\sigma Q}{\sqrt Q}\le1,
\]

则令 \(c=L/T\)，并取顶点 \((T,0)\) 与射线方向

\[
 (-\sqrt{1-c^2},c),\qquad (\sqrt{1-p^2},p).
\]

所得锥的水平线 profile 满足

\[
 q(0)=L^2,quad q(1)=Q,quad H'_-(1)=-2\sigma Q,quad
 D=\delta Q.
\]

如果再取任意

\[
 0\le\kappa\le1-\max\{c^2,p^2\},
\]

则 \(H+\kappa\tau^2\) 凹，故这是同一 \((L,\sigma,\kappa,\delta)\) profile 类中的真实闭凸实现，并且

\[
 \frac{d_S(y)}{d_S(x)}
 =\frac{L}{\sqrt Q}
 =L\sqrt{\frac{1+2\sigma-\delta}{1+L^2}}.
\]

因此在上述显式可行域内，surplus-paid energy branch 不是仅有上界，而是 profile-level sharp。若同时满足

\[
 \delta>\frac{(1+2\sigma)\kappa}{1+\kappa+L^2},
 \qquad
 L\sqrt{\frac{1+2\sigma-\delta}{1+L^2}}
 <L b_{\sigma,\kappa},
\]

同一 profile 严格优于 curvature-aware energy branch 与 switching-anchor branch。前一个条件控制两条 energy 分支，后一个条件排除 root branch 抢先。\(L=3/20,\sigma=5,\delta=295/64\) 的锥形例正属于该可行域。

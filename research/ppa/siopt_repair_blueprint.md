# SIOPT 收缩重构蓝图

## 0. 结论先行

当前稿的可承重核心只有两层。

1. 对一个已经给定、满足完整量词的 proximal graph pair，距离剖面给出精确 secant 恒等式、两个互补补偿支和一个可实现的锐阈值。
2. 对一个明确的全域非线性旋转 VI 类，可以从原始模型数据直接编译出完整近端覆盖、完整真残差界和一个保留 skew 正交项的严格收缩优势。

这两层可以形成一篇条件明确的 SIOPT 理论稿。不能再把单步后端写成一般非单调 PPA 收敛理论，也不能用两个合成应用和数值表替代上游编译与同 oracle 比较。

建议暂定标题为：

> **Sharp distance-profile certificates for a complete class of nonmonotone proximal steps**

中文内部简称是“完整非线性旋转 VI 上的距离剖面证书”。标题、摘要、引言和结论都必须重复以下范围边界。主定理是单步定理。coverage 只对第 5 节明确的 raw compiler 或非线性旋转 VI 直接求解器成立。轨道结论只在单独写出的迭代合同下成立。本文不主张首次研究非单调 PPA、Hölder 误差界、last-iterate、有限长度、ADMM 或 Douglas--Rachford。

---

## 1. 逐节取舍清单

### 1.1 保留并升为主线

| 当前内容 | 处理 | 原因 |
| --- | --- | --- |
| `q_{y,v}`、`H_{y,v}` 的下包络表示 | 保留，重写量词 | 这是几何对象，不依赖预设轨道 |
| secant--concavity decomposition | 保留为 Proposition 1 | 是完全精确的恒等式，不是泛泛的 Fejér 后端 |
| 强凹剖面的两支界 | 保留为唯一主定理 | 两支的极值问题和闭凸实现可以承重 |
| 分段阈值 `T_kappa(L)` | 保留为主定理 corollary | 这是可审计的 sharp statement |
| affine subspace 与 planar cone 取等 | 保留，但补维数和非空条件 | 不能把实现空间任意性藏在“attained”里 |
| nonlinear rotation VI application | 保留为唯一正面应用 | 有自然原始模型、全域 coverage 和可量化同 oracle 优势 |

### 1.2 移到附录或只留一句

| 当前内容 | 处理 | 原因 |
| --- | --- | --- |
| convex-set phase transition | 收为 Proposition 2，放在主定理后 | 是 `q` 凸性的直接后果，不能作为独立贡献 |
| projection finite length theorem | 删除通用版本，改为一段 scope note | 前件已直接包含 contraction、drift 和可积性，证明是望远镜，不构成新机制 |
| critical Chambolle--Pock | 删除正面 theorem，保留为反例或附录 | 当前稿没有把 reduced relation 到完整原始算法的每个量词编译成独立定理 |
| numerical verification table | 只保留复现脚本和一个参数表 | 数值不能替代全称证明或严格优势 |

### 1.3 从正文删除

1. **Hölder application 整节删除。** 它是带状线性解集上的直接残差计算，没有提供 profile theorem 的新原始编译，也会把稿件带向“多应用大一统”的不可承重叙事。
2. **“two applications are developed in full” 删除。** 正文只保留一个有完整 coverage 证书的非线性旋转 VI 应用。
3. **“point convergence theorem” 的一般版本删除。** 不再声称任意 closed convex zero set 由 profile 自行产生点收敛。
4. **“sharp constants are smallest global residual and angle constants” 降级。** 除非给出同一模型类的显式逼近序列和全部量词，否则只写“valid class constants”。
5. **“the profile gives a common geometric property linking residual regularity and signed anchor monotonicity” 改成单步读数。** 不能暗示从原始算子自动得到 profile。
6. **任意暗示 profile 自动给 global solvability、full Minty coverage、physical lifting 的句子删除。** 这些必须由上游编译定理或独立假设承担。

---

## 2. 重构后的逻辑骨架

推荐正文顺序如下。

1. **Introduction.** 只提出单步问题、主定理和非线性旋转 VI 编译器，正面写出与已有 PPA、cohypomonotone、metric-subregular、KL/Fejér 理论的边界。
2. **Complete proximal graph and distance profile.** 先定义完整 `J_lambda(x)`，再定义 `q,H`。规定所有结论对每个 `y in J_lambda(x)` 成立。
3. **Exact identity and sharp profile theorem.** 给出 Proposition 1、Theorem 1 和 Corollary 1。根式支只在闭凸几何或全轴强凹前件下使用。
4. **Upstream compiler and strict application.** 先以相对线性多值类逐项推出 coverage、zero-set identity、true residual、完整边 profile 和 stay gate，再用非线性旋转 VI 给出同 oracle 严格收缩优势。
5. **Strict same-oracle comparison.** 用同一个 `F`、同一个 `lambda`、同一个 graph query，比较 strong-monotonicity scalar 和 skew-aware certificates。必须给出一个严格参数点。
6. **Boundary counterexample.** 给出一个完整覆盖的标量非单调 map，说明临界 profile 只保证距离退化控制，不能自动推出物理有限长度。另给一句 `F=-I/lambda` 说明抽象 profile 不提供 coverage。
7. **Limitations and relation to prior work.** 明确不含一般 coverage、变核、曲管、拓扑、ADMM/DR 和自动 stopping rule。
8. **Appendix.** 放 cone equality construction、非线性旋转 VI 的径向 coverage 细节和确定性脚本说明。

---

## 3. 必须新增的定义和量词

### 3.1 完整近端关系

在 `Distance profiles` 首段加入下面的定义。它把 reviewer blocker B1、B3 的量词直接写进对象。

```latex
For a fixed single-valued or set-valued operator $F$ and $\lambda>0$, set
\[
 J_\lambda(x):=\{y\in\mathcal H:x-y\in\lambda F(y)\}.
\]
A statement below is called a complete one-step statement on $U$ if
$J_\lambda(x)\neq\varnothing$ for every $x\in U$ and every
$y\in J_\lambda(x)$ satisfies the displayed estimates. We never replace
this full-fiber quantifier by the existence of one favorable output.
```

对多值 `F`，所有残差必须分开写为
`r_F(y)=inf_{v in F(y)} ||v||`，所选步的 `||v||` 和输出关系的允许图值不能混用。当前主稿只保留单值非线性旋转 VI 应用，因此主定理可先写 graph pair 版本，应用段再写 `F` 单值导致 full fiber 等价于“每个根”。

### 3.2 有限维闭凸前件

凡出现 `P_S`、活动锚、投影漂移和 cone equality，统一使用

```latex
Throughout the sharpness and anchor statements, $\mathcal H=\mathbb R^d$
with finite $d$ and $S\subset\mathbb R^d$ nonempty, closed, and convex.
For a general closed $S$ we use only the lower-envelope definition of $H$
and do not invoke a nearest point.
```

若希望保留全轴强凹的非凸闭集版本，必须把它单独标记为“profile-only theorem”并删除所有 `P_S` 读数。投稿版更稳的做法是主定理直接限制为 finite-dimensional closed convex `S`。

---

## 4. 可直接替换的主定理段落

下面段落可作为 `sec:sharp` 的新核心。它删除了“由 profile 自动产生算法”的暗示，并把根式支的几何范围闭合。

### 4.1 定义和精确恒等式

```latex
\begin{definition}[Complete distance profile]
Let $S\subset\mathbb R^d$ be nonempty, closed, and convex. For a graph
pair $(y,v)$ with $v\neq0$ and $x=y+\lambda v$, define
\[
 q(\tau):=\frac{d_S(y+\tau v)^2}{\|v\|^2},\qquad
 H(\tau):=q(\tau)-\tau^2,
 \qquad a:=d_S(y),\quad t:=d_S(x),\quad s:=\lambda\|v\|.
\]
The profile is complete on a set of inputs $U$ when the same constants in
the assumptions below hold for every $x\in U$ and every $y\in J_\lambda(x)$.
\end{definition}
```

```latex
\begin{proposition}[Exact secant decomposition]
Let $m=H'_{-}(\lambda)$, $\bar m=(H(\lambda)-H(0))/\lambda$ and
$D=H(\lambda)-\lambda m-H(0)$. Then
\[
 t^2-a^2=\|v\|^2\lambda(\lambda+\bar m)
 =s^2+\lambda\|v\|^2m+\|v\|^2D,
 \qquad D\ge0.
\]
If $p_x\in P_S(x)$ is an active nearest anchor, then
\[
 \|v\|^2D=\|y-p_x\|^2-a^2.
\]
If $p_y=P_S(y)$, then
$\|v\|^2D\ge\|p_x-p_y\|^2$.
Every displayed conclusion is pointwise in the complete proximal fiber.
\end{proposition}
```

证明要明确使用 finite-dimensional closed convex `S` 才能把 infimum 改成 active nearest anchor。对一般 closed `S` 只保留前两行的凹剖面恒等式。

### 4.2 两支锐界

```latex
\begin{assumption}[Sharp profile class]
Fix $\lambda>0$, $L>0$, $\sigma\ge0$ and $0\le\kappa<1$.
For a complete graph pair assume $Q:=q(\lambda)>0$,
$H(0)\le\lambda^2L^2$, and
\[
 H+\kappa\tau^2\text{ is concave on }\mathbb R,
 \qquad H'_{-}(\lambda)\ge-\frac{2\sigma Q}{\lambda}.
\]
For a local version on $[0,\lambda]$, assume in addition that $S$ is closed
and convex, and invoke the root branch only after proving the distance
function $d_S$ is convex along the line.
\end{assumption}
```

```latex
\begin{theorem}[Sharp two-branch compensation]
Under Assumption ... and whenever the right hand side is at most one,
\[
 \frac{a}{t}\le
 \min\left\{
 L\frac{\sqrt{1-\kappa}+\sqrt{1-\kappa+4\sigma}}{2},
 L\sqrt{\frac{1+2\sigma}{1+\kappa+L^2}}
 \right\}.
\]
The energy branch uses only the endpoint inequality obtained at $\tau=0$.
The root branch uses nonnegativity of $q$ together with the global support
parabola, or the closed-convex distance-function argument in the local
version. The assertion is one-step and contains no coverage or orbit claim.
```

证明中加入以下两句，避免审计中指出的隐藏量词。

```latex
The theorem is asserted only for a nonempty profile class. Sharpness allows
the ambient dimension to be chosen, with dimension at least three for the
affine-subspace equality construction and dimension two for the cone
construction. It does not assert that every fixed ambient space realizes
every parameter tuple.
```

### 4.3 阈值 corollary

```latex
\begin{corollary}[Uniform strict-decrease threshold]
For a nonempty sharp profile class define $T_\kappa(L)$ as the largest
$\sigma$ for which every admissible profile has $a<t$. Then
\[
 T_\kappa(L)=
 \begin{cases}
 (1-L\sqrt{1-\kappa})/L^2,&0<L<\frac12\sqrt{1-\kappa},\\[1mm]
 (1+\kappa)/(2L^2),&L\ge\frac12\sqrt{1-\kappa}.
 \end{cases}
\]
At equality the sharp constructions give $a=t>0$. This is a uniform
one-step statement. It does not say that a particular orbit at a larger
budget fails to converge.
\end{corollary}
```

`Q=0` 的边界必须写清。全轴强凹时得到 `m=-2 lambda`，闭凸局部版本只得到 `m<=-2 lambda`，两者都与 `m>=0` 的零缺陷前件不相容。不要写成无条件的等号结论。

---

## 5. 必须新增的上游编译定理

上游应分成两个层次。先保留一个真正从原始数据编译 coverage、true EB、完整 profile 和 stay gate 的相对线性多值 compiler。再把非线性旋转 VI 作为该 compiler 的自然局部实例和严格同 oracle 应用。这样不会把 profile 后端误写成 coverage theorem，也不会让 strict-gain application 承担多值 coverage 的全部工作。

### 5.1 原始相对线性多值 compiler

令 `X=R^n`，`F(y)=Dy+E(y)`，其中每个 `E(y)` 是非空紧凸集且上半连续，并满足
\[
 E(y)\subseteq\varepsilon\|y\|\mathbb B.
\]
给定步长 `lambda`，定义
\[
 \alpha=\sigma_{\min}(I+\lambda D)-\lambda\varepsilon,
 \quad
 \delta=\sigma_{\min}(D)-\varepsilon,
 \quad
 M=\|D\|+\varepsilon.
\]
保留可审计门
\[
 \delta>0,\qquad \alpha>1.
\]

主稿必须新增下面的 compiler theorem。它把 coverage、true residual、profile 和轨道后端的依赖关系分开。

```latex
\begin{theorem}[Complete raw compiler]
Under the preceding assumptions, $J_\lambda(x)=(I+\lambda F)^{-1}(x)$
is nonempty and compact for every $x\in\mathbb R^n$, and
$\operatorname{zer}F=\{0\}$. For every $y\in J_\lambda(x)$ and every
$w\in F(y)$ used by the proximal equation,
\[
 \|w\|\ge\delta\|y\|,
 \qquad
 \|y\|\le\alpha^{-1}\|x\|,
 \qquad
 \|x-y\|\le\beta_0\|x\|,
\]
where $\beta_0=\min\{1+\alpha^{-1},\lambda M\alpha^{-1}\}$.
Consequently every complete selection satisfies
\[
 \|x^{k+1}\|\le\alpha^{-1}\|x^k\|,
 \qquad
 \sum_{k\ge0}\|x^{k+1}-x^k\|
 \le\frac{\beta_0}{1-\alpha^{-1}}\|x^0\|.
\]
For nonstationary outputs the exact zero-target distance profile is affine,
and the residual error bound is the true full-fiber bound
\[
 d(y,\operatorname{zer}F)\le\delta^{-1}r_F(y),
 \qquad r_F(y)=\inf_{w\in F(y)}\|w\|.
\]
\end{theorem}
```

证明中新增 Kakutani 段落，而不是只写“Brouwer supplies existence”。令 `V=I+lambda D`，在半径
\[
 R_x=\frac{\|V^{-1}\|\|x\|}{1-\lambda\varepsilon\|V^{-1}\|}
\]
的球上取
\[
 \Phi_x(y)=V^{-1}(x-\lambda E(y)).
\]
上半连续紧凸值和 `Phi_x(B_R) subseteq B_R` 给出不动点。对任意根再用
\[
 \|x\|\ge(\sigma_{\min}(V)-\lambda\varepsilon)\|y\|=\alpha\|y\|
\]
得到全部输出的根界和 compact fiber。对所有 `w in F(y)` 使用
\[
 \|w\|\ge(\sigma_{\min}(D)-\varepsilon)\|y\|=\delta\|y\|
\]
得到 true residual，而不是选中支残差。

这条 theorem 是上游编译接口，不是本文的 strict-gain application。它只在列出的原始数据类上提供完整 coverage。若把 `E` 设为空或只给一个观察到的 graph branch，不能沿用该 theorem。

为实际接入主定理，还要把共同 slope budget 写出来。对每个非驻定完整输出
\[
 H_{y,w}(\tau)=\frac{\|y\|^2}{\|w\|^2}
       +2\tau\frac{\langle y,w\rangle}{\|w\|^2},
 \qquad H_{y,w}(0)\le\delta^{-2},
 \qquad H'_{y,w,-}(\lambda)\ge-2\delta^{-1}.
\]
又由 `||x|| >= alpha ||y||`、`||w|| <= M ||y||` 得
\[
 Q_{y,w}=\frac{\|x\|^2}{\|w\|^2}\ge(\alpha/M)^2=:Q_*.
\]
因此 raw data 直接给出
\[
 H'_{y,w,-}(\lambda)\ge-\frac{2\sigma Q_{y,w}}\lambda,
 \qquad
 \sigma=\frac{\lambda M^2}{\delta\alpha^2}.
\]
这正是 sharp profile theorem 的全 fiber slope budget。驻定输出 `w=0` 由 `delta>0` 强制 `y=0`，单独按零 profile 处理，不能用 `0/0` 代入上述式子。

### 5.2 原始模型和全域覆盖

在 `X=R^2` 取
\[
 R=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
 \alpha(z)=\mu+\beta\|z\|^2,\qquad
 F(z)=\alpha(z)z+\gamma Rz,
\]
其中 `mu,beta,gamma>0`。这是 quartic radial regularization 加上 bilinear rotation block 的全域非线性 VI。零集为 `S={0}`，而且 `F` 是 `mu`-strongly monotone，因为
\[
 \langle F(z)-F(w),z-w\rangle
 \ge \mu\|z-w\|^2.
\]

```latex
\begin{proposition}[Complete nonlinear-rotation compiler]
Let $F(z)=(\mu+\beta\|z\|^2)z+\gamma Rz$ on $\mathbb R^2$,
where $\mu,\beta,\gamma>0$. Then $F$ is $\mu$-strongly monotone,
$\operatorname{zer}F=\{0\}$, and for every $\lambda>0$ the resolvent
$J_\lambda=(I+\lambda F)^{-1}$ is single-valued and defined on all of
$\mathbb R^2$.
For $r=\|y\|$ and $g=\mu+\beta r^2$, every complete graph edge satisfies
\[
 x=\bigl((1+\lambda g)I+\lambda\gamma R\bigr)y,
 \qquad
 \|x\|=r\sqrt{(1+\lambda g)^2+(\lambda\gamma)^2}.
\]
The map $r\mapsto r\sqrt{(1+\lambda(\mu+\beta r^2))^2+(\lambda\gamma)^2}$
is strictly increasing from $0$ to $+\infty$.
\end{proposition}
```

这同时给出完整 coverage 和实际可复现的近端求解器。对任意 `x`，先解唯一标量方程
\[
 r\sqrt{(1+\lambda(\mu+\beta r^2))^2+(\lambda\gamma)^2}=\|x\|,
\]
再使用
\[
 J_\lambda x=
 \frac{(1+\lambda g)I-\lambda\gamma R}
 {(1+\lambda g)^2+(\lambda\gamma)^2}x.
\]
这不是把管外关系设为空，也不依赖事后选择某个 graph branch。

证明段落应显式写出
\[
 \frac{\mathrm d}{\mathrm dr}\left[r\sqrt{(1+\lambda(\mu+\beta r^2))^2+(\lambda\gamma)^2}\right]
 =\Phi(r)+r\Phi'(r)>0,
 \qquad
 \Phi'(r)=\frac{2\lambda\beta r(1+\lambda(\mu+\beta r^2))}{\Phi(r)}\ge0.
\]
这一步同时证明径向 coverage 的唯一性和复现脚本的二分单调性，不能只写“显然可逆”。

若要把它逐项接到 5.1 的 raw compiler，在半径 `Rbar` 的工作球上取
\[
 D=\mu I+\gamma R,\qquad \varepsilon=\beta\bar R^2,
\]
从而
\[
 \delta=\sqrt{\mu^2+\gamma^2}-\beta\bar R^2,qquad
 \alpha=\sqrt{(1+\lambda\mu)^2+(\lambda\gamma)^2}
          -\lambda\beta\bar R^2.
\]
只要 `delta>0`、`alpha>1`，raw compiler 给出所有根的 true EB、工作球内 coverage 和 stay gate `||x|| <= alpha Rbar`。在这个 VI 中，径向方程又额外给出全域唯一 coverage，所以正文应明确区分两件事。局部 raw compiler 是从原始数据自动生成的通用接口，全域径向公式是该自然模型的 stronger direct certificate。

### 5.2 从原始模型逐边编译到 profile

对每个非驻定完整 graph edge，`v=F(y)=gy+gamma Ry`，于是
\[
 q_{y,v}(\tau)=\frac{\|y+\tau v\|^2}{\|v\|^2}
 =\tau^2+\frac{1+2g\tau}{g^2+\gamma^2},
 \qquad
 H_{y,v}(\tau)=\frac{1+2g\tau}{g^2+\gamma^2}.
\]
因此所有完整 graph edges 都有 affine `H`，profile curvature 为 `kappa_profile=0`，并且
\[
 0<H(0)\le(\mu^2+\gamma^2)^{-1},
 \qquad H'_{y,v}=\frac{2g}{g^2+\gamma^2}>0.
\]
真残差不能被选中图值替代。这里 `F` 单值，所以
\[
 r_F(y)=\inf_{w\in F(y)}\|w\|=\|F(y)|
 =\sqrt{g^2+\gamma^2}\,\|y\|,
 \qquad
 d(y,S)\le\gamma^{-1}r_F(y).
\]
这些式子对所有 `y in R^2` 成立，因而满足完整 output、完整 zero set 和评价窗量词。

---

## 6. 严格同 oracle 基线比较

主稿的严格优势应采用非线性旋转 VI 的同图比较。固定同一个 `F`、同一个 `lambda`、同一个完整 graph oracle 和同一个目标 `S={0}`。唯一改变的是证书保留的信息。

### 6.1 Profile certificate

对 `g=mu+beta||y||^2`，完整边的精确径向公式给出
\[
 \frac{\|y\|}{\|x\|}
 =\frac1{\sqrt{(1+\lambda g)^2+(\lambda\gamma)^2}}
 \le \rho_H,
 \qquad
 \rho_H:=\frac1{\sqrt{(1+\lambda\mu)^2+(\lambda\gamma)^2}}<1.
\]
当 `y to 0` 时 `g to mu`，所以 `rho_H` 是这一模型类的 sharp supremum。它是由同一完整 graph edge 的 affine profile 和 skew 正交项直接编译出来的全域收缩因子。

### 6.2 强单调标量基线

若只保留 `mu`-strong monotonicity，标准 resolvent estimate 是
\[
 \rho_{\mathrm{sc}}=\frac1{1+\lambda\mu}.
\]
因为 `gamma>0`，有严格不等式
\[
 \rho_H=\rho_{\mathrm{sc}}
 \frac{1+\lambda\mu}
 {\sqrt{(1+\lambda\mu)^2+(\lambda\gamma)^2}}
 <\rho_{\mathrm{sc}}.
\]
两者使用完全相同的图 oracle、根和步长。不能把这个结论夸成优于利用显式矩阵分解的所有模型专用谱估计。严格差异只相对于显示的强单调 scalar certificate 和不增 Fejér certificate。

### 6.3 固定参数和可复现严格差异

正文放入
\[
 (\mu,\beta,\gamma,\lambda)=(1,1,3,1/2).
\]
此时
\[
 \rho_{\mathrm{sc}}=2/3,
 \qquad
 \rho_H=1/\sqrt{4.5}=0.4714045208\ldots.
\]
令 `||x^0||=2`、`epsilon=10^{-8}`。未取整的迭代上界由
\[
 N(\rho)=\log(\|x^0\|/\epsilon)/(-\log\rho)
\]
给出 `N_sc≈47.0`、`N_H≈25.0`，向上取整为 `48` 和 `26`。半径方程的二分脚本应报告实际 `26` 步，且观察到的最大比率小于 `rho_H` 并逼近它。脚本只是复现资产，严格优势由上面的全称公式证明。

这一区分满足 B5 的同对象要求。它不是把不同算法、不同 zero set 或不同 oracle 放在两边，也不是把线性退化例当成非线性应用。`beta>0` 必须保留。

---

## 7. 反例必须保留，但要服务于范围边界

### 7.1 抽象 profile 不提供 coverage

在 limitation 段加入简短反例
\[
 F(y)=-y/\lambda.
\]
此时 `I+lambda F=0`。非零输入没有 proximal root，零输入有整空间的 root。它说明任何只给 `H`、`L`、`sigma` 的 one-step theorem 都不能推出 coverage。第 5 节的 raw Kakutani compiler 和非线性旋转 VI 的显式径向方程正是为排除这一漏洞而新增的。不要把这个反例写成对主定理的反驳，因为主定理本来就是 conditional one-step theorem。

### 7.2 profile 下降不推出物理有限长度

删除当前 CP 正面定理，加入一个更短且完全可证的标量边界例。令 `lambda=1`、`c>0`，
\[
 F(y)=-2y-cy|y|,
 \qquad S=\{0\}.
\]
则
\[
 x=y+F(y)=-y-cy|y|
\]
是全实轴上的双射，因而 proximal map 对每个输入都有唯一根。若 `t_k=|x_k|`，迭代满足
\[
 t_{k+1}+ct_{k+1}^2=t_k,
 \qquad
 t_k\sim\frac1{ck}.
\]
所以 `x_k` 符号交替，且
\[
 |x_{k+1}-x_k|=t_{k+1}+t_k\sim\frac2{ck},
 \qquad
 \sum_k|x_{k+1}-x_k|=\infty,
\]
但 `x_k to 0`。

对该例，`S={0}` 使 `H` affine，`L=1/2`，而在原点极限处缺陷预算达到 `sigma=2`，正好是 `kappa=0,L=1/2` 的统一阈值。这个例子准确说明三件事。profile identity 不等于 finite physical length，临界阈值不等于发散，点收敛需要额外的递推或 lifting argument。它比当前 CP theorem 更适合作为 scope counterexample，因为没有隐藏的 splitting reduction 或未验证的原变量覆盖。

### 7.3 可选的分支反例

`F(y)={y,y^3}` 可以只在附录作为“独立最坏分支包络会过度保守”的已有内部反例。它不应出现在摘要、主贡献或应用标题中，因为它不能证明原始模型的统一编译器优势。

---

## 8. 可直接替换的摘要

```latex
\begin{abstract}
We study one-step proximal geometry for a complete class of nonmonotone
resolvent pairs. For a graph pair $x=y+\lambda v$ and a nonempty closed
convex target set $S$, we encode the squared distance along the affine line
by $q(\tau)=\operatorname{dist}(y+\tau v,S)^2/\|v\|^2$ and
$H(\tau)=q(\tau)-\tau^2$. An exact secant decomposition separates the
residual intercept, the signed active-anchor slope, and the nonnegative
anchor-switching surplus. Under a strong-concavity condition on $H$, we
solve the resulting one-dimensional extremal problem and obtain a sharp
two-branch bound for $\operatorname{dist}(y,S)/\operatorname{dist}(x,S)$.
The two branches and the piecewise strict-decrease threshold are attained by
finite-dimensional closed-convex distance profiles, with the ambient
 dimension stated explicitly.

The profile theorem is a conditional one-step result. It does not provide
proximal coverage or an orbit theorem by itself. We therefore prove a
separate upstream compiler for a nonlinear rotation VI with a quartic radial
regularizer. The compiler establishes full resolvent coverage by a monotone
radial equation, identifies the complete zero set, and supplies a true
residual bound for every proximal root. On one fixed parameter instance, the
resulting skew-aware contraction factor is strictly smaller than the standard
strong-monotonicity scalar factor using the same graph oracle.
A scalar complete-coverage example shows that distance convergence at the
critical profile threshold need not imply finite physical path length.
The paper is deliberately limited to these one-step and compiled results. It
does not claim a general nonmonotone PPA theory, a universal finite-length
principle, or an ADMM/Douglas--Rachford theorem.
\end{abstract}
```

摘要里删掉以下词语或句式。`common geometric language for residual regularity`、`two applications are developed in full`、`critical splitting converges in original variables`、`sharp constants are smallest global constants`、`global proximal relation`。它们要么超出当前证明，要么会触发 reviewer 对既有文献的优先权质疑。

---

## 9. 可直接替换的引言核心段落

### 9.1 背景和边界

```latex
Classical proximal point theory is built on maximal monotonicity and has
been extended to cohypomonotone, hypomonotone, metric-subregular,
submonotone, and inexact settings. KL and quasi-Fejér frameworks provide
separate routes to finite length and point convergence, while recent work
also treats nonconvex splitting and Bregman last-iterate guarantees. We do
not seek to replace these theories. Our question is narrower. Given a
complete proximal graph and one actual step $x=y+\lambda v$, can the
residual, signed anchor geometry, and anchor-switching energy be retained in
one sharp scalar calculation?
```

### 9.2 主对象和真实差异

```latex
The answer is a distance profile along the actual graph direction. The
profile theorem is a one-step geometric statement with explicit full-fiber
quantifiers. Its novelty claim is limited to the solved two-branch extremal
problem and its closed-convex equality constructions. A profile bound is not
used as a substitute for resolvent coverage, a true residual error bound, or
a physical lifting estimate.
```

### 9.3 上游编译和严格优势

```latex
To make the certificate algorithmically meaningful, we compile it from one
natural source class. For a nonlinear rotation VI with a quartic radial
regularizer, a monotone radial equation gives coverage for every input and
the unique proximal root. The same model supplies the true residual and an
affine profile on every graph edge. Keeping the skew block in the proximal
matrix yields a strictly smaller certified contraction factor than the
standard strong-monotonicity scalar estimate on an explicit parameter
instance. The comparison uses the same operator, oracle, root quantifier,
and target contraction ratio.
```

### 9.4 贡献列表

```latex
Our contributions are fourfold. First, we derive an exact secant--concavity
identity for complete graph pairs. Second, we solve the associated
strongly-concave profile extremal problem and prove a sharp two-branch bound
and piecewise threshold on finite-dimensional closed-convex distance
profiles. Third, we give a coverage-preserving compiler for a
nonlinear rotation VI class and prove a strict same-oracle
contraction-factor improvement over the strong-monotonicity scalar
certificate.
Fourth, we give explicit boundary examples showing why the profile theorem
alone cannot supply coverage or finite physical length. All orbit and
lifting conclusions outside the compiled VI class are intentionally left
open.
```

### 9.5 相关工作中的安全措辞

```latex
The comparison is with the displayed hypotheses and oracle, not with the
entire proximal-point literature. Existing monotone, cohypomonotone,
submonotone, metric-subregular, KL, and nonconvex splitting results already
cover broad convergence mechanisms. Our claim concerns the sharp scalar
compensation and the coverage-preserving skew compiler under the assumptions
stated here. We do not claim first generality for nonmonotone PPA, Hölder
regularity, finite length, last-iterate convergence, ADMM, or
Douglas--Rachford splitting.
```

---

## 10. 反例、局限和必须写进结论的内容

结论段应使用下面的结构，而不是再次扩大范围。

1. 距离剖面把 intercept、active slope 和 surplus 放进同一个精确恒等式。
2. 强凹前件在明确的闭凸实现类中给出 sharp two-branch threshold。
3. 非线性旋转 VI compiler 负责 coverage 和 true residual，skew block 产生同 oracle 的严格收缩改进。
4. 抽象 profile 不负责 coverage，临界 profile 不负责 physical finite length。
5. 变核、一般曲管、非凸零集、自动 stopping rule、ADMM/DR 和拓扑后果均不在本文范围。

必须删除当前结论中“future work should connect profile conditions to verifiable structural assumptions for broader splitting models”之前任何可能被读成已经完成 coverage 的句子。可以保留这一方向，但要写成真正未完成的工作。

---

## 11. 投稿前的数学验收清单

### A. 主定理

- [ ] `lambda>0`, `v != 0`, `Q>0`, `S` 的有限维闭凸条件在 theorem statement 中出现。
- [ ] 所有 bounds 明确对每个完整 proximal output 成立。
- [ ] 根式支没有把一般 closed set 的局部凹性误写成充分条件。
- [ ] equality construction 写明二维或三维环境和 profile class 非空。
- [ ] `Q=0` 的全轴和局部凸边界分开写。

### B. 上游 compiler

- [ ] `F(z)=(\mu+\beta\|z\|^2)z+\gamma Rz` 的原始数据和所有参数约束写全。
- [ ] 径向方程严格单调并给出每个输入的 coverage，不能只说 Brouwer。
- [ ] `zer F=S={0}` 由完整 residual lower bound 推出。
- [ ] true residual、selected graph value 和 affine profile slope 的符号分开。
- [ ] 用径向方程证明 resolvent 唯一，并报告完整 graph edge。

### C. 严格比较

- [ ] strong-monotonicity scalar 和 skew-aware 两个证书使用同一个图 oracle。
- [ ] 两个收缩因子和适用区间都给出。
- [ ] `(mu,beta,gamma,lambda)=(1,1,3,1/2)` 的数值或精确式逐项复算。
- [ ] “strict improvement” 只对这个原始类和这个参数点表述。
- [ ] 没有把常数比某个显示条件小写成比整个 PPA 文献更优。

### D. 反例和范围

- [ ] `F=-I/lambda` 说明 profile 不推出 coverage。
- [ ] `F(y)=-2y-cy|y|` 说明 point convergence 不推出 finite physical length。
- [ ] CP 和 Hölder 不再作为正面主定理。
- [ ] limitations 段明确不含 moving SPD、curved tube、topology、ADMM/DR。

### E. 文献边界

- [ ] 引言承认 Rockafellar、Combettes--Pennanen、Iusem--Pennanen--Svaiter、Li--Mordukhovich、Luke--Tam、Attouch--Bolte--Svaiter、Evens 等已有机制。
- [ ] 不使用“首次一般非单调 PPA”“首次有限长度”“首次 last-iterate”“首次 ADMM/DR”。
- [ ] 阴性优先权只写“在检索范围内未定位”，不写全球首创。

---

## 12. 最小可执行重构顺序

1. 先按第 1 节删除 CP、Hölder 和通用 projection theorem，不动数学核心。
2. 按第 3、4 节重写完整 graph pair 定义和主定理前件。
3. 按第 5 节把 nonlinear rotation VI theorem 改成基于显式径向方程的 complete compiler，并补 true residual 与 zero-set 量词。
4. 按第 6 节加入三种同 oracle 步长公式和严格参数表。
5. 按第 7 节加入两个边界反例。
6. 用第 8、9 节替换摘要、引言和贡献表述。
7. 最后才做英文行文、符号和版式润色。没有完成 A--D 数学验收前，任何形式润色都不算修复。

这份蓝图只指导主稿重构，不修改 `main.tex` 本身。

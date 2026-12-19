# SIOPT 收缩重构蓝图

## 0. 结论先行

当前稿的可承重核心只有两层。

1. 对一个已经给定、满足完整量词的 proximal graph pair，距离剖面给出精确 secant 恒等式、两个互补补偿支和一个可实现的锐阈值。
2. 对一个明确的非凸--非凹线性耦合鞍点类，可以从原始模型数据直接编译出完整近端覆盖、完整真残差界和一个保留 skew coupling 的严格步长优势。

这两层可以形成一篇条件明确的 SIOPT 理论稿。不能再把单步后端写成一般非单调 PPA 收敛理论，也不能用两个合成应用和数值表替代上游编译与同 oracle 比较。

建议暂定标题为：

> **Sharp distance-profile certificates for a complete class of nonmonotone proximal steps**

中文内部简称是“完整鞍点类上的距离剖面证书”。标题、摘要、引言和结论都必须重复以下范围边界。主定理是单步定理。全局 coverage 只对鞍点编译器成立。轨道结论只在单独写出的迭代合同下成立。本文不主张首次研究非单调 PPA、Hölder 误差界、last-iterate、有限长度、ADMM 或 Douglas--Rachford。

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
| saddle application | 保留为唯一正面应用 | 有自然原始模型、全域 coverage 和可量化同 oracle 优势 |

### 1.2 移到附录或只留一句

| 当前内容 | 处理 | 原因 |
| --- | --- | --- |
| convex-set phase transition | 收为 Proposition 2，放在主定理后 | 是 `q` 凸性的直接后果，不能作为独立贡献 |
| projection finite length theorem | 删除通用版本，改为一段 scope note | 前件已直接包含 contraction、drift 和可积性，证明是望远镜，不构成新机制 |
| critical Chambolle--Pock | 删除正面 theorem，保留为反例或附录 | 当前稿没有把 reduced relation 到完整原始算法的每个量词编译成独立定理 |
| numerical verification table | 只保留复现脚本和一个参数表 | 数值不能替代全称证明或严格优势 |

### 1.3 从正文删除

1. **Hölder application 整节删除。** 它是带状线性解集上的直接残差计算，没有提供 profile theorem 的新原始编译，也会把稿件带向“多应用大一统”的不可承重叙事。
2. **“two applications are developed in full” 删除。** 正文只保留一个有完整 coverage 证书的鞍点应用。
3. **“point convergence theorem” 的一般版本删除。** 不再声称任意 closed convex zero set 由 profile 自行产生点收敛。
4. **“sharp constants are smallest global residual and angle constants” 降级。** 除非给出同一模型类的显式逼近序列和全部量词，否则只写“valid class constants”。
5. **“the profile gives a common geometric property linking residual regularity and signed anchor monotonicity” 改成单步读数。** 不能暗示从原始算子自动得到 profile。
6. **任意暗示 profile 自动给 global solvability、full Minty coverage、physical lifting 的句子删除。** 这些必须由上游编译定理或独立假设承担。

---

## 2. 重构后的逻辑骨架

推荐正文顺序如下。

1. **Introduction.** 只提出单步问题、主定理和鞍点编译器，正面写出与已有 PPA、cohypomonotone、metric-subregular、KL/Fejér 理论的边界。
2. **Complete proximal graph and distance profile.** 先定义完整 `J_lambda(x)`，再定义 `q,H`。规定所有结论对每个 `y in J_lambda(x)` 成立。
3. **Exact identity and sharp profile theorem.** 给出 Proposition 1、Theorem 1 和 Corollary 1。根式支只在闭凸几何或全轴强凹前件下使用。
4. **Upstream compiler for skew-coupled saddle operators.** 只选一类原始数据，逐项推出 coverage、zero-set identity、true residual、angle bound 和 radius bound。
5. **Strict same-oracle comparison.** 用同一个 `F`、同一个 `lambda`、同一个 graph query，比较 residual-only、angle-only 和 skew-coupled certificates。必须给出一个严格参数点。
6. **Boundary counterexample.** 给出一个完整覆盖的标量非单调 map，说明临界 profile 只保证距离退化控制，不能自动推出物理有限长度。另给一句 `F=-I/lambda` 说明抽象 profile 不提供 coverage。
7. **Limitations and relation to prior work.** 明确不含一般 coverage、变核、曲管、拓扑、ADMM/DR 和自动 stopping rule。
8. **Appendix.** 放 cone equality construction、鞍点 degree argument 的细节和确定性脚本说明。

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
`r_F(y)=inf_{v in F(y)} ||v||`，所选步的 `||v||` 和输出关系的允许图值不能混用。当前主稿只保留单值鞍点应用，因此主定理可先写 graph pair 版本，应用段再写 `F` 单值导致 full fiber 等价于“每个根”。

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

主稿现在只有一个直接的 radius estimate。SIOPT 版本必须把它升级为从原始鞍点数据到完整 profile 前件的逐项编译，而不是在应用段落里说“profile interpretation is immediate”。推荐只保留下面这个类。

### 5.1 原始模型

令 `B` 为方阵，`sigma_min(B)>=beta>0`，并令
\[
 K=\begin{pmatrix}0&-B^\mathsf T\\ B&0\end{pmatrix},
 \qquad A=\alpha I+K,
 \qquad D=\sqrt{\alpha^2+\beta^2}.
\]
令
\[
 E(u,v)=(\nabla\phi_1(u),\nabla\phi_2(v)),
 \qquad F(w)=Aw+E(w),
\]
其中 `phi_i` 满足
\[
 \phi_i(0)=0,\qquad \phi_i(z)\ge0,
 \qquad \|\nabla\phi_i(z)\|\le a\|z\|,
 \qquad 0<\alpha<a<D.
\]
为避免“可选根”问题，应用 theorem 必须写成单值 `F` 的完整 resolvent fiber。若需要唯一根，再把假设增强为
\[
 \|\nabla\phi_i(z)-\nabla\phi_i(z')\|\le a\|z-z'\|.
\]
不应在未加这个差分条件时声称 `J_lambda` 唯一。

### 5.2 可直接放入正文的 theorem

```latex
\begin{theorem}[Complete saddle compiler]
Let $F$ be the operator above and put $P=D^2-a^2>0$.
For every $\lambda>0$ the map $G_\lambda=I+\lambda F$ is onto, and
$\operatorname{zer}F=\{0\}$. Every root $y\in J_\lambda(x)$ satisfies
\[
 \|F(y)\|\ge(D-a)\|y\|,
 \qquad
 \|x\|\ge R(\lambda)\|y\|,
\]
where
\[
 R(\lambda)=\sqrt{(1+\alpha\lambda)^2+\beta^2\lambda^2}-a\lambda.
\]
Consequently, for every target ratio $0<r<1$, the complete fiber obeys
$\|y\|\le r\|x\|$ whenever
\[
 \lambda\ge\lambda_{\rm joint}(r):=
 \frac{a/r-\alpha+
 \sqrt{(a/r-\alpha)^2+P(r^{-2}-1)}}{P}.
\]
```

### 5.3 证明中必须新增的 coverage 段落

```latex
For $w\neq0$, $\|Aw\|^2=\alpha^2\|w\|^2+\|Kw\|^2
\ge D^2\|w\|^2$, hence $\|F(w)\|\ge(D-a)\|w\|$.
Thus $\operatorname{zer}F=\{0\}$ and $G_\lambda$ is coercive.
For $t\in[0,1]$ set
$G_{\lambda,t}(w)=(I+\lambda A)w+t\lambda E(w)$.
Since
\[
 \|G_{\lambda,t}(w)\|
 \ge\left(\sqrt{(1+\alpha\lambda)^2+\beta^2\lambda^2}
       -t\lambda a\right)\|w\|>0
\]
for $w\neq0$, the homotopy has no zero on a sufficiently large sphere.
Its Brouwer degree equals that of the invertible linear map $I+\lambda A$,
which is nonzero. Therefore $G_\lambda$ is onto. This proves coverage for
every input and every root, before any contraction or branch selection.
```

这段比当前“Brouwer supplies existence”强得多，因为它说明 degree homotopy、coercive lower bound 和每个输入的覆盖。需要在附录中给出“足够大球半径可统一选取”的一句说明。

### 5.4 编译到 profile 参数

主稿必须逐项列出
\[
 S=\{0\},\qquad L=(D-a)^{-1},\qquad
 q_{y,v}(\tau)=\frac{\|y+\tau v\|^2}{\|v\|^2},
\]
因此 `H` 对 `tau` 是 affine，profile curvature 参数是 `kappa_profile=0`。这点必须明说。鞍点应用承载的是完整 coverage 和严格 skew comparison，不承载 `kappa_profile>0` 的 sharp geometry。

由 skew decomposition 给出
\[
 \langle F(w),w\rangle\ge-\theta\|F(w)\|\|w\|,
 \qquad
 \theta=\frac{a\beta-\alpha\sqrt P}{D^2}.
\]
应用段落不要写“smallest angle constant”，除非补出相应逼近构造。只写这是对该类有效的显式常数。

---

## 6. 严格同 oracle 基线比较

这是从“一个漂亮的 radius inequality”升级为 SIOPT 级应用的关键。三种证书必须在同一个 `F`、同一个图查询 `(y,F(y))`、同一个目标比率 `r` 下比较。它们不能使用不同 oracle 或不同输出支。

令 `L=(D-a)^{-1}`，`theta` 如上，且 `0<r<1`。正文加入以下三行定义。

### 6.1 三个可审计步长

**Residual-only baseline.** 仅使用
`||F(y)|| >= ||y||/L` 和反三角不等式。对 `lambda>=L`，
\[
 \|x\|\ge(\lambda/L-1)\|y\|,
 \qquad
 \lambda_{\rm res}(r)=L(1+r^{-1}).
\]

**Angle-only baseline.** 使用
`<F(y),y> >= -theta ||F(y)|| ||y||` 和同一个 residual lower bound。若 `lambda/L >= theta`，函数 `u mapsto 1-2 theta lambda u+lambda^2u^2` 在 `u>=1/L` 上递增，故
\[
 \|x\|^2\ge
 \left(1-\frac{2\theta\lambda}{L}+\frac{\lambda^2}{L^2}\right)\|y\|^2.
\]
因此
\[
 \lambda_{\rm ang}(r)=
 L\left(\theta+\sqrt{\theta^2+r^{-2}-1}\right).
\]
正文需同时检查 `lambda_ang(r)/L >= theta`，不能省略这个区间条件。

**Joint skew certificate.** 使用完整矩阵 `(I+lambda A)` 与 `E` 的分解，得到
\[
 \lambda_{\rm joint}(r)=
 \frac{a/r-\alpha+
 \sqrt{(a/r-\alpha)^2+P(r^{-2}-1)}}{P}.
\]

### 6.2 必须放入的严格参数点

固定
\[
 (\alpha,a,\beta,r)=(1,5,7,1/2).
\]
此时
\[
 D=5\sqrt2,\quad P=25,\quad
 L=\frac{1+\sqrt2}{5},\quad \theta=\frac35,
\]
并且
\[
 \lambda_{\rm joint}=\frac{9+2\sqrt{39}}{25}
       \approx0.859600,
\]
\[
 \lambda_{\rm ang}=L\left(\frac35+\sqrt{\frac{84}{25}}\right)
       \approx1.174771,
 \qquad
 \lambda_{\rm res}=3L\approx1.448528.
\]
因此
\[
 \lambda_{\rm joint}<\lambda_{\rm ang}<\lambda_{\rm res}.
\]
这是真正的严格差异，因为三种证书对同一个完整 `F` 和同一个目标比例给出不同的可证步长。不要把这写成普遍优于所有 PPA 的结论，只写成该原始类和该参数点上的 theorem-level strict improvement over the two displayed baselines。

### 6.3 还需要的 attainability 说明

最稳的写法是只声明“class-uniform certificate”，不要声称 `lambda_joint` 在所有非线性扰动上都可达到。若要保留 sharpness，给出一列 `phi_i` 的逼近族
\[
 \phi_i^{(\omega)}(z)=a\omega^{-1}
 \left(1-\cos(\omega\|z\|^2/2)\right)
\]
并说明它只用于说明残差和角度常数的逼近，不用于 coverage 的必要性或全局最优性。所有根的结论仍来自上游 theorem，而不是由一个选中的振荡序列代替全纤维量词。

---

## 7. 反例必须保留，但要服务于范围边界

### 7.1 抽象 profile 不提供 coverage

在 limitation 段加入简短反例
\[
 F(y)=-y/\lambda.
\]
此时 `I+lambda F=0`。非零输入没有 proximal root，零输入有整空间的 root。它说明任何只给 `H`、`L`、`sigma` 的 one-step theorem 都不能推出 coverage。鞍点 compiler 的 degree proof 正是为排除这一漏洞而新增的。不要把这个反例写成对主定理的反驳，因为主定理本来就是 conditional one-step theorem。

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
separate upstream compiler for a nonconvex--nonconcave skew-coupled saddle
operator. The compiler establishes full resolvent coverage by a degree
homotopy, identifies the complete zero set, and supplies a true residual
bound for every proximal root. On one fixed parameter instance, the resulting
skew-aware step certificate is strictly less conservative than both a
residual-only and an angle-only certificate using the same graph oracle.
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
natural source class. For a strongly regularized bilinear saddle operator
with a bounded nonconvex perturbation, a degree homotopy gives coverage for
every input and every proximal root. The same model supplies the residual
and angle data used by standard scalar certificates. Keeping the skew block
in the proximal matrix yields a strictly smaller certified step on an
explicit parameter instance. The comparison uses the same operator, oracle,
root quantifier, and target contraction ratio.
```

### 9.4 贡献列表

```latex
Our contributions are fourfold. First, we derive an exact secant--concavity
identity for complete graph pairs. Second, we solve the associated
strongly-concave profile extremal problem and prove a sharp two-branch bound
and piecewise threshold on finite-dimensional closed-convex distance
profiles. Third, we give a coverage-preserving compiler for a
skew-coupled nonconvex--nonconcave saddle class and prove a strict same-oracle
step-size improvement over residual-only and angle-only certificates.
Fourth, we give explicit boundary examples showing why the profile theorem
alone cannot supply coverage or finite physical length. All orbit and
lifting conclusions outside the compiled saddle class are intentionally left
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
3. 鞍点 compiler 负责 coverage 和 true residual，skew block 产生同 oracle 的严格步长改进。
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

- [ ] `F(y)=Dy+E(y)` 的原始数据和所有参数约束写全。
- [ ] degree homotopy 给出每个输入的 coverage，不能只说 Brouwer。
- [ ] `zer F=S={0}` 由完整 residual lower bound 推出。
- [ ] true residual、selected graph value 和 angle constant 的符号分开。
- [ ] 未加差分 Lipschitz 时不声称 resolvent 唯一。

### C. 严格比较

- [ ] residual-only、angle-only、joint 三个证书使用同一个图 oracle。
- [ ] 三个步长公式和适用区间都给出。
- [ ] `(alpha,a,beta,r)=(1,5,7,1/2)` 的数值或精确式逐项复算。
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
3. 按第 5 节把 saddle theorem 改成 degree-based complete compiler，并补 true residual 与 zero-set 量词。
4. 按第 6 节加入三种同 oracle 步长公式和严格参数表。
5. 按第 7 节加入两个边界反例。
6. 用第 8、9 节替换摘要、引言和贡献表述。
7. 最后才做英文行文、符号和版式润色。没有完成 A--D 数学验收前，任何形式润色都不算修复。

这份蓝图只指导主稿重构，不修改 `main.tex` 本身。

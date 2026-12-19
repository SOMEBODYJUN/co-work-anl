# 上游编译定理：相对线性多值算子的完整 PPA 证书

> 目的：关闭 B1 与 B3。本文只处理一个固定、全域（另给局部留域版本）的原始类，不把 coverage、真实误差界、profile 或收缩率当作前件。主稿 `research/manuscripts/siopt_distance_profile/main.tex` 不作修改。本报告中的 `J` 始终是原始完整关系的普通 resolvent，不是剪切后的允许子关系。

## 1. 原始对象和可计算常数

令 $X=\mathbb R^n$，$\lambda>0$，$D\in\mathbb R^{n\times n}$。设
\[
 F(y)=Dy+\mathcal E(y),
\qquad y\in X,
\tag{C1}
\]
其中每个 $\mathcal E(y)$ 是非空紧凸集，且 $\mathcal E$ 上半连续。给定 $\varepsilon\ge0$，假设
\[
 \mathcal E(y)\subseteq \varepsilon\,\|y\|\,\mathbb B
 \quad\text{for every }y.
\tag{C2}
\]
这里 $\mathbb B$ 是单位闭球，故 $\mathcal E(0)=\{0\}$。定义
\[
 \alpha:=\sigma_{\min}(I+\lambda D)-\lambda\varepsilon,
 \qquad
 \delta:=\sigma_{\min}(D)-\varepsilon,
 \qquad
 M:=\|D\|+\varepsilon.
\tag{C3}
\]
本报告的全域编译门是
\[
 \delta>0,\qquad \alpha>1.
\tag{C4}
\]
所有三个常数都从 $(D,\varepsilon,\lambda)$ 直接计算。特别地，(C4) 不是 coverage 或收缩的重述。

对任意 $x$，完整普通近端纤维记为
\[
 J_\lambda(x):=(I+\lambda F)^{-1}(x)
 =\{y:x-y\in\lambda F(y)\}.
\tag{C5}
\]
若 $y\in J_\lambda(x)$，取任意实际的 $e\in\mathcal E(y)$ 使
\[
 w=Dy+e=(x-y)/\lambda.
\tag{C6}
\]
所有结论都对每一个这样的 $(y,e,w)$ 同时成立。

## 2. 上游编译定理

### 定理 C（完整 coverage、true EB、H-profile、收缩和留域）

在 (C1)--(C4) 下，以下结论由原始数据逐项推出。

1. **完整 coverage。** 对每个 $x\in X$，$J_\lambda(x)$ 是非空紧集。零集是
   \[
   \operatorname{zer}F=\{0\}.
   \tag{C7}
   \]
   当 $x=0$ 时，完整纤维恰为 $J_\lambda(0)=\{0\}$。

2. **全部输出的 true residual EB。** 对每个 $y$ 以及每个 $w\in F(y)$，
   \[
   \|w\|\ge\delta\|y\|.
   \tag{C8}
   \]
   因而真实残差（对完整纤维取 infimum）满足
   \[
   r_F(y):=\inf_{w\in F(y)}\|w\|\ge\delta\|y\|,
   \qquad
   \operatorname{dist}(y,\operatorname{zer}F)\le\delta^{-1}r_F(y).
   \tag{C9}
   \]
   这一步没有用算法选中的一支来代替 $r_F$。

3. **全部输出的一步联合 profile。** 对 $t=\|x\|$、$s=\lambda\|w\|$，每个 $y\in J_\lambda(x)$ 满足
   \[
   \|y\|\le h(t,s):=\min\left\{\frac{t}{\alpha},\frac{s}{\lambda\delta}\right\}.
   \tag{C10}
   \]
   令
   \[
   \kappa:=\alpha^{-1}<1,
   \qquad
   \beta:=\min\{1+\kappa,\lambda M\kappa\}.
   \tag{C11}
   \]
   则 $s\le\beta t$，并且所有输出的统一距离 profile 为
   \[
   \|y\|\le H_{\rm out}(t):=
   \sup_{0\le s\le\beta t}h(t,s)
   =\min\left\{\kappa t,\frac{\beta t}{\lambda\delta}\right\}.
   \tag{C12}
   \]

To match the manuscript's $v$-profile notation, take $v=\operatorname{Id}$,
$K_v(t):=\beta t$, and $h_{\rm phys}(t,s):=s$.  Then every complete
output satisfies the physical-transfer inequality
$\|y-x\|\le h_{\rm phys}(t,\|v(y)-v(x)\|)$, and the compiled
backend profile is
\[ H_v(t):=h_{\rm phys}(t,K_v(t))=\beta t,
   \qquad \Theta_v(t)=\frac{\beta t}{1-\kappa}. \tag{C12a} \]
This is generated from the raw constants, rather than postulated for an
observed orbit.  This direct-transfer certificate does not assume the
abstract reflection condition G2.  The raw resolvent equation supplies the
step bound itself.

4. **原稿意义下的逐输出 $H$ profile。** 若 $w\ne0$，定义
   \[
   q_{y,w}(\tau)=\frac{\|y+\tau w\|^2}{\|w\|^2},
   \qquad H_{y,w}(\tau)=q_{y,w}(\tau)-\tau^2.
   \tag{C13}
   \]
   If $w=0$, then (C6), (C8), and $\delta>0$ force $y=0$; assign this stationary output the zero profile by convention.  For $w\ne0$, since the zero set is $\{0\}$, (C13) is the exact distance profile, not an outer envelope.  Formulas (C14)--(C18) apply to every nonstationary complete output.  For the stationary output, the zero-profile convention makes the corresponding bounds trivial.  For every nonstationary complete output
   \[
   H_{y,w}(\tau)=\frac{\|y\|^2}{\|w\|^2}
   +2\tau\frac{\langle y,w\rangle}{\|w\|^2}
   \quad\text{(affine in $\tau$)},
   \tag{C14}
   \]
   所以 $H_{y,w}$ 本身凹，曲率参数可取 $0$。此外
   \[
   H_{y,w}(0)\le\delta^{-2},\qquad
   H'_{y,w,-}(\lambda)\ge-2\delta^{-1}.
   \tag{C15}
   \]
   令
   \[
   Q_{y,w}:=H_{y,w}(\lambda)+\lambda^2
   =\frac{\|x\|^2}{\|w\|^2}.
   \tag{C16}
   \]
   由 $\|x\|\ge\alpha\|y\|$ 和 $\|w\|\le M\|y\|$，有
   \[
   Q_{y,w}\ge Q_*:=\left(\frac\alpha M\right)^2.
   \tag{C17}
   \]
   对每个非驻定完整输出（$w\ne0$），下列完全由模型数据给出的共同 slope budget 成立：
   \[
   H'_{y,w,-}(\lambda)
   \ge-\frac{2\sigma Q_{y,w}}\lambda,
   \qquad
   \sigma:=\frac{\lambda\delta^{-1}}{Q_*}
   =\frac{\lambda M^2}{\delta\alpha^2}.
   \tag{C18}
   \]

5. **收缩率、全轨道和留域。** 任取完整选择
   \[
   x^{k+1}\in J_\lambda(x^k),
   \tag{C19}
   \]
   则
   \[
   \|x^{k+1}\|\le\kappa\|x^k\|,
   \qquad
   \|x^{k+1}-x^k\|\le\beta\|x^k\|.
   \tag{C20}
   \]
   对任意 $R>0$，$\overline B_R$ 在完整 resolvent 下留域，且
   \[
   \|x^k\|\le\kappa^k\|x^0\|,
   \quad
   \sum_{k\ge0}\|x^{k+1}-x^k\|
   \le\frac{\beta}{1-\kappa}\|x^0\|.
   \tag{C21}
   \]
   These conclusions hold for every complete output at every step.  More
   generally, if $U$ is open, $0\in U$, and
   $\beta\|x^0\|/(1-\kappa)<\operatorname{dist}(x^0,X\setminus U)$,
   then every finite prefix remains in $U$.

### 证明

**(a) coverage。** 写 $V=I+\lambda D$。由 (C3)--(C4)，$V$ 可逆，并令
\[
 c:=\lambda\varepsilon\|V^{-1}\|
 \le\frac{\lambda\varepsilon}{\sigma_{\min}(V)}<1.
\tag{C22}
\]
固定 $x$，取
\[
 R_x:=\frac{\|V^{-1}\|\,\|x\|}{1-c}.
\tag{C23}
\]
在闭球 $B_x=\overline B_{R_x}(0)$ 上考虑
\[
 \Phi_x(y):=V^{-1}\bigl(x-\lambda\mathcal E(y)\bigr).
\tag{C24}
\]
它有非空紧凸值且上半连续。若 $y\in B_x$、$e\in\mathcal E(y)$，则
\[
 \|V^{-1}(x-\lambda e)\|
 \le\|V^{-1}\|\|x\|+cR_x=R_x,
\tag{C25}
\]
故 $\Phi_x(B_x)\subseteq B_x$。有限维 Kakutani 不动点定理给出 $y\in\Phi_x(y)$。该不动点等价于 $x=y+\lambda(Dy+e)$，即 $y\in J_\lambda(x)$。

所有根都位于 $B_x$ 内的更锐球。事实上，对任意根，
\[
 \|x\|=\|Vy+\lambda e\|
 \ge(\sigma_{\min}(V)-\lambda\varepsilon)\|y\|=\alpha\|y\|,
\tag{C26}
\]
所以 $\|y\|\le\|x\|/\alpha$。闭性使 $J_\lambda(x)$ 闭，(C24) 的不动点集又在有界集内，故其是紧的。若 $x=0$，(C26) 给 $y=0$，而 $e\in\mathcal E(0)=\{0\}$，故 $J_\lambda(0)=\{0\}$。同理 $0\in F(y)$ 只可能 $y=0$，得到 (C7)。

**(b) true EB。** 对任意 $e\in\mathcal E(y)$，
\[
 \|Dy+e\|\ge\|Dy\|-\|e\|
 \ge(\sigma_{\min}(D)-\varepsilon)\|y\|=\delta\|y\|.
\tag{C27}
\]
取 $w$ 的 infimum 即得 (C8)--(C9)。

**(c) distance and physical-step profile。** (C26) 给 $\|y\|\le t/\alpha$。由 (C27) 对当前 $w$ 有 $\|y\|\le\|w\|/\delta=s/(\lambda\delta)$，合并即 (C10)。又
\[
 s=\lambda\|w\|\le\lambda M\|y\|
 \le\lambda M\kappa t,
 \tag{C28}
\]
而 $s=\|x-y\|\le t+\|y\|\le(1+\kappa)t$。故 (C11), (C12)。

**(d) exact H profile and slope.** 对驻定输出 $w=0$，按第 4 项的约定使用零 profile，以下比值与 slope budget 无需定义。对每个非驻定输出，展开 (C13) 即得 (C14)。由 (C27)，
\[
 H(0)=\frac{\|y\|^2}{\|w\|^2}\le\delta^{-2}.
\tag{C29}
\]
并且
\[
 H'(\tau)=2\frac{\langle y,w\rangle}{\|w\|^2},
\quad
 H'(\lambda)\ge-2\frac{\|y\|}{\|w\|}
 \ge-2\delta^{-1},
\tag{C30}
\]
This is the exact slope estimate needed below. From $t\ge\alpha\|y\|$ and $\|w\|\le M\|y\|$ obtain (C17). Since $Q\ge Q_*$,
\[
 \frac{\sigma Q}{\lambda}
 \ge\frac{\sigma Q_*}{\lambda}=\delta^{-1},
\tag{C31}
\]
which proves (C18).

**(e) contraction, full selections and length.** Apply (C26) at every step. Iteration gives the first part of (C20) and the geometric bound in (C21). The second part follows from (C28) or the triangle estimate, and summing the geometric series gives the length bound. Since $\kappa<1$, $\overline B_R$ maps into $\overline B_R$ and each next input remains in the same global model domain. If the open-set budget in the theorem holds, each finite prefix has displacement below $\operatorname{dist}(x^0,X\setminus U)$ and therefore remains in $U$.  No selected branch is needed in any step.

## 3. Local model and explicit stay-in-domain condition

The global assumptions above can be restricted to a model ball $\overline B_{\bar R}$. Suppose (C1)--(C2) hold only for $\|y\|\le\bar R$, with the same upper semicontinuity and compact-convex fibers there. For every input satisfying
\[
 \|x\|\le \alpha\bar R,
\tag{C32}
\]
Kakutani is applied on $\overline B_{\bar R}$ because (C25) with $R_x=\bar R$ is valid exactly when
\[
 \|V^{-1}\|\|x\|+\lambda\varepsilon\|V^{-1}\|\bar R\le\bar R
\iff \|x\|\le(\sigma_{\min}(V)-\lambda\varepsilon)\bar R=\alpha\bar R.
\tag{C33}
\]
The sharper root estimate (C26) then holds for every root, and for any starting $\|x^0\|\le R_{\rm in}\le\alpha\bar R$, (C20) keeps all subsequent inputs in $\overline B_{R_{\rm in}}$ while every output remains in $\overline B_{\bar R}$. Thus (C32) is an explicit stay-domain gate compiled from the raw model data. If $\alpha>1$, one may choose any $R_{\rm in}\le\alpha\bar R$ and obtains strict geometric contraction inside the same certified window.

## 4. Same-object comparisons

### 4.1 Classical monotone PPA

The usual global PPA theorem assumes maximal monotonicity. The present class includes matrices with a negative symmetric direction, so maximal monotonicity is not silently available. For example, $D=\operatorname{diag}(-1,0.01)$ is not monotone. The coverage and contraction above come from the raw singular-value gates (C3)--(C4), not from a monotonicity substitute. When $\operatorname{sym}D\succeq0$ and $\varepsilon=0$, the standard monotone PPA is recovered as a special case, but the theorem remains a separate compiler because it also handles nonmonotone $D$.

### 4.2 Weak-Minty with the same true residual window

For any fixed operator, a scalar weak-Minty certificate is a number $\rho$ such that
\[
 \langle y,w\rangle\ge-\rho\|w\|^2
 \quad((y,w)\in\operatorname{gph}F).
\tag{C34}
\]
Combining (C34), the same true EB $\|w\|\ge\delta\|y\|$, and the exact PPA identity gives, whenever $\lambda>2\rho$,
\[
 \|y\|\le\kappa_{\rm WM}\|x\|,
 \qquad
 \kappa_{\rm WM}:=
 \left[1+\delta^2(\lambda^2-2\lambda\rho)\right]^{-1/2}.
\tag{C35}
\]
This is a direct same-object baseline. It uses the identical graph, norm, step size, and true residual constant, and does not infer coverage. Coverage must still be supplied separately for a weak-Minty argument.

For the natural singleton instance
\[
 \varepsilon=0,\qquad D=\operatorname{diag}(-1,0.01),\qquad\lambda=3,
\tag{C36}
\]
we have
\[
 \alpha=\sigma_{\min}(I+3D)=1.03,
\quad \delta=0.01,
\quad \kappa=100/103\approx0.970874.
\tag{C37}
\]
The exact weak-Minty constant of this same graph is $\rho=1$, since
\[
 \sup_{z\ne0}\frac{(-\langle z,Dz\rangle)_+}{\|Dz\|^2}=1.
\tag{C38}
\]
Thus (C35) only yields
\[
 \kappa_{\rm WM}=(1+3\cdot10^{-4})^{-1/2}\approx0.999850,
\tag{C39}
\]
while the upstream compiler gives $100/103$. The strict gain is a directional matrix gain retained by $\sigma_{\min}(I+\lambda D)$ and lost when weak-Minty is combined with the scalar residual EB. The comparison is at the same $F$, $\lambda$, oracle and norm. For this singleton linear class, if a weak-Minty proof retained the full matrix quadratic form rather than the scalar $(\rho,\delta)$ pair, it can recover the same threshold. The present claim is only the strict gain over the standard scalar weak-Minty certificate, not a claim that every matrix proof is weaker.

A conventional residual-plus-step PPA estimate is even less informative on (C36): the true EB constant is $\delta^{-1}=100$, while the universal physical-step bound is at least $s\le\|x\|+\|y\|$ and the usual scalar combination cannot certify a contraction from these numbers. The compiled rate remains $100/103$ because it uses the raw coupled relation $x=(I+3D)y$.

## 5. Boundary counterexamples and exact scope

1. **Coverage cannot be dropped.** Let $D=-I/\lambda$ and $\mathcal E\equiv\{0\}$. Then $I+\lambda D=0$. For $x\ne0$, $J_\lambda(x)=\varnothing$; for $x=0$, $J_\lambda(0)=\mathbb R^n$. Thus a profile or residual estimate alone cannot replace the gate $\alpha>0$.

2. **Strict contraction requires $\alpha>1$.** Let $D=-2I/\lambda$, $\mathcal E\equiv\{0\}$. Then $\alpha=1$ and $J_\lambda=-I$. Every nonzero orbit alternates forever with constant distance. If $0<\alpha<1$ in the scalar $D=-aI$ family, the resolvent expands by $1/\alpha$.

3. **True EB requires $\delta>0$.** Let $D=0$ and $\mathcal E\equiv\{0\}$. Then $F(y)=\{0\}$ for every $y$, $r_F(y)=0$ while the zero set is all of $X$. Any assertion of (C9) with a positive constant, or of a target $S=\{0\}$, is false.

4. **Compact-convex upper semicontinuity is a coverage hypothesis on the raw data.** The Kakutani step uses precisely these properties to make $\Phi_x$ a self-map with a fixed point. If they are replaced by an arbitrary nonclosed or discontinuous selection, (C24) need not have a fixed point. The theorem does not infer coverage from graph maximality, a local profile, or a selected branch.

5. **Relative bounds must cover every output.** Replacing (C2) by a bound on one selected $e(y)$ leaves other complete fiber values uncontrolled. Then (C8), (C10), and (C18) are not true residual or all-output statements. This is why $e$ is quantified over all $e\in\mathcal E(y)$ throughout.

6. **Local-domain warning.** If (C2) is certified only in $\overline B_{\bar R}$, applying the global formula outside (C32) is invalid. The local gate (C32)--(C33) is part of the theorem and is the required stay-domain check.

## 6. Paper-ready theorem and corollary

The following compact form can be moved into a paper after notation is adapted.

> **Theorem (raw compiler for a relative linear multifunction).** Let $F(y)=Dy+\mathcal E(y)$ on $\mathbb R^n$, where $\mathcal E$ is upper semicontinuous with nonempty compact convex values and $\mathcal E(y)\subseteq\varepsilon\|y\|\mathbb B$. Fix $\lambda>0$, and suppose
> \[
> \sigma_{\min}(I+\lambda D)-\lambda\varepsilon>1,
> \qquad
> \sigma_{\min}(D)-\varepsilon>0.
> \]
> Then the complete resolvent $J_\lambda=(I+\lambda F)^{-1}$ is nonempty compact-valued on all of $\mathbb R^n$, $\operatorname{zer}F=\{0\}$, and all $y\in J_\lambda(x)$ satisfy
> \[
> \|y\|\le\kappa\|x\|,\qquad
> r_F(y)\ge\delta\|y\|,\qquad
> \|x-y\|\le\beta\|x\|,
> \]
> with $\kappa=1/[\sigma_{\min}(I+\lambda D)-\lambda\varepsilon]$, $\delta=\sigma_{\min}(D)-\varepsilon$, and $\beta=\min\{1+\kappa,\lambda(\|D\|+\varepsilon)\kappa\}$. For every full output, (C13)--(C18) give an exact affine $H$ profile and a common slope budget. Consequently every complete selection converges geometrically to zero and has total physical length at most $\beta\|x^0\|/(1-\kappa)$. If the model is certified only on $\overline B_{\bar R}$, the same statements hold for all starts $\|x^0\|\le R_{\rm in}\le[\sigma_{\min}(I+\lambda D)-\lambda\varepsilon]\bar R$.

> **Corollary (strict scalar weak-Minty improvement).** For $D=\operatorname{diag}(-1,0.01)$, $\varepsilon=0$, $\lambda=3$, the theorem gives $\kappa=100/103$. The same graph has exact scalar weak-Minty constant $\rho=1$ and true residual constant $\delta=0.01$, for which the scalar weak-Minty rate is $(1+3\cdot10^{-4})^{-1/2}$. Thus the raw compiler is strictly sharper on the same operator, step, norm and graph oracle. No claim is made against a weak-Minty proof that retains the full matrix quadratic form.

## 7. Relation to the abstract H backend

The abstract distance-profile theorem may still be used after this compiler, but its logical direction is now explicit. The raw assumptions (C1)--(C4) imply complete coverage, (C8)--(C12), and the exact profile identities (C13)--(C18). The profile theorem then acts only as a downstream one-step or geometric backend. Conversely, an arbitrary post-hoc $h$ satisfying output inequalities cannot establish (C1)--(C4), coverage, or the true residual in (C9). In particular, this report does not claim that Kirszbraun completion, graph maximality, or a profile alone preserves zero sets or full fibers.

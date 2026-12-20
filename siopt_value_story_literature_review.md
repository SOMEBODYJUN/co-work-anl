# SIOPT 价值故事与新颖性边界复核

**对象**：`research/manuscripts/siopt_distance_profile_v2/main.tex`（标题为 *Sharp Distance-Profile Certificates for Complete Proximal Steps*）。

**审查问题**：当前稿件能否安全地把 `D` 敏感的严格率、非 Fejér 的 last-iterate 现象和三角形 VI 的选择律写成 SIOPT 级核心主张。

## 结论先行

当前稿件有一条可以站住的窄价值线：

> 对一个完整的 proximal graph pair，距离剖面给出一个零损失的 secant 分解；在强凹剖面预算下，这个一维性能估计问题有可实现的两支包络和分段阈值。对一个明确的偏斜耦合类，另行证明完整覆盖，再用同一算子、步长、零集和完整 graph oracle 比较两个显示的标量证书。

这条线可以支撑 SIOPT 级稿件，前提是把主张限定为“sharp one-step distance-profile certificate + coverage-preserving compiler + exact witnesses”。当前材料还不足以支持以下更宽的表述：

* `D` 敏感率在所有固定 `\delta` 子类上均已证明最优；
* 发现了普适的 non-Fejér last-iterate 理论或普适的 implicit-bias 机制；
* 首次给出非单调 PPA、非单调 VI 的 last-iterate 率，或 ADMM/DR 理论；
* 该三角形选择律在已有算法文献中是首个解选择机制。

最安全的主线是把 `D` 结果称为 **conditional certified surplus gain**，把三角形例子称为 **explicit initialization-dependent selection law induced by triangular skew coupling**。若坚持标题或摘要中的 “sharp D-sensitive rate” 和 “implicit-bias mechanism”，需要再补一个固定 `\delta` 子类的 sharpness 定理和一个明确定义、带文献区分的 implicit-bias 段落。

## 逐项裁决矩阵

| 主张 | 当前证据 | 新颖性状态 | 建议措辞 |
| --- | --- | --- | --- |
| exact secant--concavity decomposition | `Proposition secant` 给出等式和 `D\ge0`，并把 `D` 解释为锚变动能量 | 可以作为核心数学对象。不要把“投影 Pythagorean 结构”写成首次发现 | “an exact decomposition for each complete graph pair, with a nonnegative anchor-switching surplus” |
| strong-concave profile 的两支包络和阈值 | `Theorem sharp` 给出 affine-subspace/cone 实现，并明确 complete-fiber 量词 | 这是稿件最强的独立贡献。需保留 profile class、finite dimension、one-step 的限定 | “sharp over the stated finite-dimensional closed-convex profile class” |
| `D\ge\delta Q` 的严格率改进 | `Proposition surplus-gain` 代数正确，且 `F(u,n)=(n,n)` 给出 `D/Q=1/4` 的精确实例 | 目前是条件性严格改进，不是固定 `\delta` 子类上的 sharp theorem。原 sharpness 构形没有证明满足任意给定 `\delta` | “a certified strict improvement whenever a positive surplus margin is available; exact on the displayed witness” |
| skew-aware same-oracle comparison | 非线性 skew VI 上的 `\rho_H<\rho_sc` 是同一 `F,\lambda,S` 的精确代数比较 | 可以保留，但范围仅为两个显示证书和一个参数实例。没有 minimax 或 oracle-complexity 下界 | “strictly smaller than the two displayed scalar certificates on this explicit class” |
| non-Fejér example | `(0,1)\mapsto(-1/2,1/2)` 对固定解 `(1,0)` 的距离增大，而到 `S` 的距离减半 | 反例成立。术语必须说明是“相对于整个解集的 Fejér 性失败”，否则会被理解为距离解集也不降 | “not Fejér with respect to the whole solution set, although `dist(\cdot,S)` contracts” |
| last-iterate | 三角形族证明整个迭代序列收敛到一个点 | 只是描述性结论。SIOPT 已有专门的 last-iterate 率文献，不能作为独立新颖性标签 | “the full iterate sequence converges” 或 “an explicit iterate limit” |
| implicit bias | 选择律 `u^\infty=u^0-BC^{-1}z^0` 是精确的、与 `\lambda` 无关（线性情形） | “implicit bias” 在 Bregman PPA、mirror descent 和 Halpern 选择律文献中已有不同含义。当前稿件没有定义比较对象 | 首选 “initialization-dependent selection law”。若保留 implicit bias，必须给定义、引用和与 Bregman/ Halpern 的差异 |
| nonisolated zero set | `S=U\times\{0\}`，曲率和锚漂移均显式可算 | 可以作为几何见证，不应暗示一般非孤立解集都有同样选择律 | “a nonisolated-zero-set witness” |
| infinite physical path length | 标量边界例子给出 `t_k\sim 1/(ck)` 和调和发散 | 可以保留为边界例子。不要和 last-iterate 或 Fejér 术语绑定为一般结论 | “critical distance convergence does not by itself imply finite physical length” |

## `D` 敏感严格率的审稿判断

### 代数层面

在稿件的符号下，分解

\[
t^2-a^2=s^2+\lambda\|v\|^2m+\|v\|^2D,
\qquad m\ge -2\sigma Q/\lambda,
\qquad D\ge\delta Q
\]

确实推出

\[
a^2+s^2\le (1+2\sigma-\delta)t^2,
\qquad
\sqrt{H(0)/Q}
\le L\sqrt{\frac{1+2\sigma-\delta}{1+L^2}}.
\]

因此 `Proposition surplus-gain` 作为**条件性严格改进**是可靠的。应补充一个显式的可行域说明，例如 `0\le\delta\le1+2\sigma`，以及“只在满足 `D\ge\delta Q` 的完整 proximal edges 上使用”。当右端平方根为零时还应说明这意味着 `a=0`，避免把“bound”误读为负数情形。

### sharpness 层面

当前稿件的 sharpness 只针对 `Theorem sharp` 的 profile class 和参数 `(L,\sigma,\kappa)`。它没有证明：

1. 对每个可行的 `\delta`，存在满足 `D/Q\ge\delta` 的 profile；
2. 在加上该约束后，新的 `D` 敏感常数仍是最坏值；
3. affine-subspace 或 cone equality construction 能同时满足给定 `\delta`。

需要把比较基线写清楚。当前命题的严格不等式是相对于丢弃 `D` 且取 `\kappa=0` 的标量 energy branch。若比较同一 `\kappa` 下主定理已有的 curvature-aware branch，则需要

\[
\delta>\frac{(1+2\sigma)\kappa}{1+\kappa+L^2}
\]

才有严格改进；未满足该条件时，surplus-paid branch 可能与 `e_{L,\kappa}(\sigma)` 相等。稿件中的 `F(u,n)=(n,n)` witness 恰好满足 `L^2=1/2`, `\sigma=0`, `\kappa=1/2`, `\delta=1/4`，两支都给出 `1/2`。因此这个 witness 证明了相对于 uncurved scalar certificate 的真实收益，但没有证明 surplus 超越同一 `H` profile 已经提供的 curvature-aware energy branch。

所以摘要、标题、贡献列表中不要写 “sharp D-sensitive rate” 或 “optimal use of the surplus”。可以写：

> A positive lower margin on the exact surplus yields an explicitly quantified strict improvement of the energy branch. The improvement is attained by the displayed nonisolated witness; sharpness over every fixed-surplus subclass is left outside the claim.

如果作者希望使用“sharp D-sensitive”，最低限度需要增加一个 `\delta`-constrained profile theorem，给出可行 `\delta` 区间、实现构形和等号条件。最好把新定理写成“sharp conditional rate under `D/Q\ge\delta`”，而不是仅在一个 witness 上报告精确值。

### 术语和既有几何

`D` 与投影锚的平方位移以及闭凸投影的 Pythagorean/Fejér 几何相连。Bauschke--Borwein 的投影综述和 Bauschke--Combettes 的单调算子专著足以说明这类几何背景已有基础。新意应放在“把该 surplus 嵌入 complete graph pair 的一维 sharp performance estimate，并与 residual slope 共同产生两支证书”，不要写成首次发现投影耗散项。

## triangular VI、non-Fejér 和 implicit bias 的边界

### 反例应怎样写

当前句子：

> “This gives a non-Fejér last-iterate and implicit-bias mechanism whose proof uses the normal profile contraction and the exact surplus identity.”

这句话有三个审稿风险。`non-Fejér` 没有指出目标是固定解还是整个解集，`last-iterate` 把一个描述性事实写成了方法类别，`implicit-bias mechanism` 暗示了与 ML/镜像法文献相同的概念。

建议直接替换为：

> “Thus the orbit is not Fejér with respect to the whole solution set: for the fixed solution `z^\star=(1,0)`, `\|x^1-z^\star\|^2>\|x^0-z^\star\|^2`, even though `\operatorname{dist}(x^k,S)` contracts geometrically. In the linear case the triangular coupling also gives the explicit initialization-dependent limit `u^\infty=u^0-BC^{-1}z^0`, which need not equal the metric projection coordinate. This is a solvable witness for the surplus identity, not a general solution-selection theorem.”

如果确实要保留 “implicit bias”，建议改成：

> “We use ‘implicit bias’ only in the descriptive sense of a deterministic initialization-dependent limit selection. This should be distinguished from Bregman algorithmic regularization and from Halpern anchoring, which select solutions by different mechanisms.”

这一定义必须配套 Li--Ju--Fang--Zhao 的 Bregman PPA 文章和 Diakonikolas 的 Halpern 迭代文章。否则审稿人会把该词当作未定义的 ML 借词。

### 选择律是否足以成为主贡献

`u^\infty=u^0-BC^{-1}z^0` 的推导是线性三角递推求和。它很有用，因为它把“到解集的距离收缩”和“解集内的切向选择”清楚分离，也显示所选极限一般不是 `P_Sx^0`。但目前没有以下内容：

* 对更广的非线性 `\beta>0` 情形给出闭式选择律；
* 与已有解选择/隐式正则化机制的定理级比较；
* 对选择点的最优性、稳定性或独立于步长的普适性作出证明。

因此应把它作为“exact witness / diagnostic example”放在 profile contribution 后面，而不是把它列为新的 PPA 机制。

## 需要补入或至少在相关工作中讨论的文献

下面文献已经足以阻止宽泛的新颖性句子。若主稿在摘要、引言或讨论中使用相应术语，应在 `references.bib` 中加入正式条目。

| 文献 | 直接相关事实 | 建议用法 |
| --- | --- | --- |
| Rockafellar, *Monotone Operators and the Proximal Point Algorithm*, SIAM J. Control Optim. 14 (1976), DOI [`10.1137/0314056`](https://doi.org/10.1137/0314056) | 最大单调 PPA 基线 | 已引用，保留 |
| Combettes--Pennanen, *Proximal Methods for Cohypomonotone Operators*, SIAM J. Control Optim. 43 (2004), DOI [`10.1137/S0363012903427336`](https://doi.org/10.1137/S0363012903427336) | cohypomonotone PPA | 已引用，保留 |
| Iusem--Pennanen--Svaiter, *Inexact Variants of the Proximal Point Algorithm without Monotonicity*, SIAM J. Optim. 13 (2003), DOI [`10.1137/S1052623401399587`](https://doi.org/10.1137/S1052623401399587) | 非单调、hypomonotone、相对误差和线性率 | 当前 `main.tex` 未引用。若引言保留 “nonmonotone PPA behaves differently”，应补入 |
| Combettes, *Quasi-Fejérian Analysis of Some Optimization Algorithms*, Studies in Computational Mathematics 8 (2001), DOI [`10.1016/S1570-579X(01)80010-0`](https://doi.org/10.1016/S1570-579X(01)80010-0) | Fejér/quasi-Fejér 术语和量词 | 当前 `main.tex` 未引用。用于界定 “non-Fejér” |
| Combettes--Pesquet, *Stochastic Quasi-Fejér Block-Coordinate Fixed Point Iterations with Random Sweeping*, SIAM J. Optim. 25 (2015), DOI [`10.1137/140971233`](https://doi.org/10.1137/140971233) | quasi-Fejér 在分裂算法中的成熟用法 | 当前 `main.tex` 未引用。用于避免把 Fejér 语言写成首创 |
| Azizian--Iutzeler--Malick--Mertikopoulos, *The Rate of Convergence of Bregman Proximal Methods*, SIAM J. Optim. 34 (2024), DOI [`10.1137/23M1580218`](https://doi.org/10.1137/23M1580218) | 非单调 VI 的 Bregman proximal last-iterate 率 | 当前 `main.tex` 未引用。用于限制 “last-iterate” 新颖性 |
| Zamani--Glineur, *Exact Convergence Rate of the Last Iterate in Subgradient Methods*, SIAM J. Optim. 35 (2025), DOI [`10.1137/24M1717762`](https://doi.org/10.1137/24M1717762) | last-iterate 精确率已有 SIOPT 先例 | 用于限制术语范围 |
| Li--Ju--Fang--Zhao, *Implicit Regularization of Bregman Proximal Point Algorithm and Mirror Descent on Separable Data*, arXiv:[2108.06808](https://arxiv.org/abs/2108.06808) | Bregman PPA 的 algorithmic regularization/implicit regularization | 若保留 “implicit bias” 必引，并说明机制不同 |
| Diakonikolas, *Halpern Iteration for Near-Optimal and Parameter-Free Monotone Inclusion and Strong Solutions to Variational Inequalities*, COLT 2020, [PMLR page](https://proceedings.mlr.press/v125/diakonikolas20a.html) | 通过 Halpern anchoring 获得强解/选择性质 | 若讨论非孤立零集中的选择机制，作为相邻而非同类结果 |
| Bauschke--Borwein, *On Projection Algorithms for Solving Convex Feasibility Problems*, SIAM Review 38 (1996), 367--426, [PDF](https://carmamaths.org/jon/Preprints/Papers/Published-InPress/Douglas%20Ratchford/PAPERS/siam96.pdf) | 闭凸投影、Fejér 和 Pythagorean 几何背景 | 支撑 `D` 的几何背景，避免声称投影 surplus 首次出现 |

已有稿件中的 Luke--Tam 2025、Evens 2025、Li--Mordukhovich 2012、Attouch--Bolte--Svaiter 2013 仍应保留。它们不能替代上表对 Fejér、last-iterate 和 implicit regularization 的补充。

## 建议替换的句子

### Abstract

当前摘要的 `“A nonisolated-zero-set witness shows that profile curvature can improve the certificate strictly over the corresponding scalar energy bound.”` 可以保留。

若加入 `D` 命题，建议改为：

> “A positive lower margin on the exact surplus gives a certified strict improvement of the energy branch, attained by an explicit nonisolated-zero-set witness.”

不要写 “sharp D-sensitive improvement”，除非补上固定 `\delta` 子类的 sharpness。

### Introduction contributions

当前第 3 项：

> “We give a degree-based coverage-preserving compiler ... and prove a strict same-oracle step-size improvement over residual-only and angle-only certificates.”

建议改成：

> “For one skew-coupled saddle class, we give a degree-based coverage-preserving compiler and compare the resulting exact certificate with the displayed residual-only and angle-only certificates on the same operator, step size, zero set, and complete graph oracle.”

这样明确这是比较两个证书，而非对所有模型分析的优势定理。

当前 triangular 段末句建议替换为上文的“not Fejér ... explicit initialization-dependent limit”版本。

### Conclusion

当前结论最后一句 `“A separate nonisolated-zero-set witness makes the curvature term itself active and sharp.”` 容易被读为 `D` 约束下的 sharpness。建议改成：

> “A separate nonisolated-zero-set witness makes the curvature term active and attains the displayed surplus-paid factor. Sharpness is asserted only for the profile theorem’s stated class, not for every fixed-surplus subclass.”

## SIOPT 级别的必要条件清单

### 目前已经具备

1. `Theorem sharp` 有明确的对象、量词、有限维闭凸实现和两类 equality construction。
2. 完整 proximal coverage 与 profile theorem 被分成不同结果，避免从几何剖面自动推出算法轨道结论。
3. 同一 operator/oracle 的 rate comparison 明确列出，且讨论中承认不是所有 model-specific analysis 的优越性。
4. 边界例子主动限制了 finite-length 和 coverage 结论。

### 还应补足

1. 把 `Proposition surplus-gain` 的参数域、`D\ge\delta Q` 量词和负根式排除写得完全显式。
2. 将“surplus-paid factor exact on witness”和“fixed-`\delta` subclass sharp”分开，不能在摘要或结论中混写。
3. 用一段 related work 明确 nonmonotone PPA、quasi-Fejér、last-iterate VI 和 Bregman implicit regularization 的先例。
4. 将 “non-Fejér last-iterate and implicit-bias mechanism” 改为“non-Fejér with respect to the whole solution set + explicit selection law”。
5. 如果坚持“implicit bias”，给出定义并说明这不是 Bregman PPA 的 algorithmic regularization 结论，也不是 Halpern 的 closest-solution 选择结论。
6. 不使用 “first”, “universal”, “general nonmonotone PPA”, “optimal surplus use” 等全局词，除非补充一项真正覆盖相应范围的定理或最坏情形下界。

## 可放入引言的保守段落

> Classical proximal-point analyses cover maximal monotonicity and have been extended to cohypomonotone and hypomonotone operators, metric-subregular settings, and nonmonotone splitting models. Quasi-Fejér techniques and recent last-iterate analyses for Bregman proximal methods provide additional convergence templates, while Bregman proximal and Halpern methods illustrate distinct solution-selection or regularization effects. We study a narrower geometric interface. For each complete proximal graph pair, an exact distance-profile decomposition separates the residual intercept, the active-anchor slope, and a nonnegative surplus. Under a strong-concavity profile condition, the induced one-dimensional extremal problem has a sharp two-branch bound and a piecewise threshold on the stated finite-dimensional closed-convex class. A positive lower margin on the surplus yields a certified strict improvement of the energy branch. A separate compiler verifies complete coverage for one skew-coupled saddle class, and an explicit triangular witness exhibits a non-Fejér step relative to the whole solution set together with an initialization-dependent limit-selection law. These are one-step and class-specific statements; they do not constitute a general nonmonotone PPA, last-iterate, implicit-bias, or ADMM/Douglas--Rachford theory.

## 外部检索记录

本轮核对的正式页面包括 SIAM 的 Iusem--Pennanen--Svaiter 2003、Combettes--Pesquet 2015、Azizian 等 2024 页面，Elsevier 的 Combettes 2001 页面，PMLR 的 Diakonikolas 2020 页面，SIAM Review 的 Bauschke--Borwein 1996 PDF，以及 arXiv:2108.06808。阴性检索只能支持“在本次核对范围内未定位到同一固定-`\delta` sharp theorem”，不能证明全球不存在等价换参结果。


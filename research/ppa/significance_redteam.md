# SIOPT significance red-team

## 审查前提和总裁决

本文假设 `siopt_distance_profile_v2/main.tex` 中已显示的公式、覆盖证明、锐性构造和数值均正确。下面的否定意见针对投稿意义、技术贡献和优化影响，不是对公式正确性的反驳。

**当前建议是以意义不足拒稿，除非补交下文的算子级和算法级数学结果。** v2 可以支持以下较窄的结论。

1. 给定一个完整 proximal graph pair，在强凹一维剖面假设下，两个距离比界是正确而且在剖面类内锐的。
2. 一个显式的 skew-coupled saddle 类有全域 resolvent coverage。
3. 一个二维径向 VI 的精确 resolvent 范数小于两个刻意标量化的证书。

这些结论尚未形成一项优化理论贡献。主要原因是剖面定理没有从可用的原始算子数据产生其参数，唯一的正面应用又退化到 (S=\{0\}) 的 affine profile。于是论文的两条线是并列的正确结果，而不是一个能够改善算法的统一机制。

## 1. 五种评价必须分开

| 评价维度 | 当前判断 | 依据 |
| --- | --- | --- |
| 正确性 | 通过，带有已写明的前件 | 完整纤维、coverage、零集身份和锐性域已单独声明 |
| 技术新颖性 | 中低，尚未达到 SIOPT 的阻止线 | (H=q-\tau^2) 的凹性自动成立，主界是一个一维极值计算 |
| 概念新颖性 | 有候选，但未被证明 | 尚未说明 (H) 比残差、锚斜率和投影漂移的联合记录多出可用信息 |
| 应用重要性 | 低 | 应用的零集是单点，解析 resolvent 已知，比较基线故意舍弃 skew 矩阵 |
| 可迁移性 | 低 | 没有非平凡零集的端到端应用，也没有 inexact、预条件、复杂度或 oracle 成本定理 |

正确性通过不能自动推出技术贡献。剖面类内的 sharpness 也不能自动推出优化上的 worst-case lower bound。

## 2. 拒稿级阻断一  
## H-profile 目前仍可被视为一维重命名

核心定义直接给出

\[
 H(\tau)=q(\tau)-\tau^2
 =\inf_{p\in S}
 \frac{\|y-p\|^2+2\tau\langle v,y-p\rangle}{\|v\|^2}.
\]

因此 (H) 是平方距离沿一条直线去掉已知二次项后的仿射下包络。它的全轴凹性不是对算子施加的新结构，而是任意闭集的定义性事实。随后出现的

\[
t^2-a^2=s^2+\lambda\|v\|^2m+\|v\|^2D
\]

只是 (q=H+\tau^2) 在两个端点的代数展开。(D) 是支撑线余量，也可以直接写成最近锚之间的平方距离或 (f_S^*) 的 Bregman 差。若不再给出一个由原始 (F)、(S) 和可调用 oracle 计算出的 (m,D,\kappa)，把三项放进同一个符号不会改变可证信息。

当前主定理的输入已经包含

\[
H(0)\le \lambda^2L^2,
\qquad
H'_-(\lambda)\ge -2\sigma Q/\lambda,
\qquad
H+\kappa\tau^2\text{ concave}.
\]

所以它解决的是“给定三个剖面预算后如何优化一个标量界”。它没有解决“实际优化模型怎样给出这三个预算”。仿射子空间和二射线锥的取等只说明这个抽象标量问题没有松弛，并没有说明任何需要优化的算子会落在极值剖面附近。

**审稿结论。** 在没有算子级编译器和不可由旧标量证书复原的 oracle 信息之前，H-profile 更像是一个精确的记账记号，而不是优化方法。

## 3. 拒稿级阻断二  
## H 定理没有驱动 v2 的正面应用

编译器和非线性 VI 都取 (S=\{0\})。对非线性 VI 的每条非零图边，正文已经给出

\[
q(\tau)=\tau^2+\frac{1+2g\tau}{g^2+\gamma^2},
\qquad
H(\tau)=\frac{1+2g\tau}{g^2+\gamma^2}.
\]

这里 (H) 是 affine。没有 anchor switching，(D=0)，也没有 (kappa>0) 所描述的曲率收益。其收缩率

\[
\rho_H=\frac{1}{\sqrt{(1+\lambda\mu)^2+(\lambda\gamma)^2}}
\]

直接来自

\[
\|((1+\lambda g)I+\lambda\gamma R)y\|^2
 =((1+\lambda g)^2+\lambda^2\gamma^2)\|y\|^2.
\]

删除 H-profile 定理，保留这条谱恒等式，正文的 VI 收缩率和迭代次数完全不变。saddle compiler 也同样如此。它的严格步长来自

\[
\|((1+\alpha\lambda)I+\lambda K)w\|
\ge
\sqrt{(1+\alpha\lambda)^2+\beta^2\lambda^2}\,\|w\|,
\]

而不是来自两支剖面极值。该应用因此没有证明 H-profile 是产生改进的原因。

**必须关闭的接口。** 至少要有一个 (S\neq\{0\}) 且 (H) 非 affine 的完整应用，实际从模型数据给出 (kappa) 和 (D) 的预算，再由主定理产生一个去掉 H 后无法得到的收缩率或步长。

## 4. 拒稿级阻断三  
## strict same-oracle 比较的基线过弱

当前比较固定了同一个 (F)、同一个 (lambda) 和同一个 graph oracle，这是优点。问题在于残差-only 和 angle-only 基线先验地丢弃了已知的 skew 矩阵。对一个显式 quarter-turn，任何熟悉线性代数的分析都会保留该块并得到同一个 resolvent 逆范数。因此

\[
\lambda_{\rm joint}<\lambda_{\rm ang}<\lambda_{\rm res}
\]

只证明联合矩阵证书优于两个标量化证书，不能证明优于已有的 skew-aware、预条件或矩阵度量 PPA 分析。正文虽已谨慎地没有宣称“优于所有模型专用证明”，但这也意味着该比较本身不足以承担论文的主要应用贡献。

需要一个信息论意义的下界。若 oracle 只返回残差范数、一个有符号角度和端点距离，必须构造两个具有相同 transcript 的模型，使任意这种标量方法都不能低于某个因子，而 profile oracle 能从 (D) 或 (kappa) 区分它们。没有这样的不可达性结果，strict comparison 仍可能只是选择了一个较弱的 baseline。

还有一个直接的退化检验。取 \(\beta=0\)，则 \(F=(\mu I+\gamma R)z\)，而
\[
A_\lambda=((1+\lambda\mu)I+\lambda\gamma R),\qquad
A_\lambda^{\mathsf T}A_\lambda=((1+\lambda\mu)^2+(\lambda\gamma)^2)I.
\]
所以 \(\rho_H=\|A_\lambda^{-1}\|\) 是一个两行线性代数计算，完全不需要 H-profile。\(\beta>0\) 时最坏常数在 \(\|y\|\downarrow0\) 处退化到同一个线性模型。若要保留该应用，应推广到非径向强凸项并控制 skew 与 Hessian 的交叉项，或证明 \(\beta\) 在一个实例族上带来严格的全局复杂度收益。

此外，较小的 \(\lambda_{\rm joint}\) 本身不是优化收益。PPA 的收缩率可能随步长增大而改善，内层线性求解成本也可能随步长变化。必须比较达到同一误差所需的总 operator calls 或线性求解成本，而不能把“允许更小步长”直接称为加速。

## 5. 拒稿级阻断四  
## 优化影响尚未出现

当前稿没有以下任何一项。

- 可执行的步长选择器，能在运行前或每步从模型数据计算 (L,\sigma,\kappa)。
- 对 inexact resolvent、梯度误差或有限精度的稳定性界。
- 以 operator evaluations、线性求解或 prox calls 计数的复杂度定理。
- 适用于一族实例的最坏情形迭代改进，而非一个解析可解的二维例子。
- 非平凡零集、预条件度量、非线性多值图或实际 saddle/VI 数据的端到端复现。

“关键距离收敛但物理路径无限”是一个范围边界，不构成正面的算法收益。全域 coverage 的 degree 证明也主要是正确性门。对强线性主部加小的径向扰动证明满射，尚未展示一个优化任务因此变得更快、更稳定或更可计算。

## 6. 真正可能扭转判断的数学交付

下列交付按阻断强度排序。只改摘要措辞或增加数值表不能替代它们。

### 6.1 非平凡零集的 profile 编译器和严格复杂度收益

给出一个完整定理，至少包含以下显式模型

\[
S=\mathbb R\times\{0\},
\qquad
F(u,n)=(\gamma n,\mu n),
\qquad \mu,\gamma>0.
\]

其零集不是单点，且对每个 (x) 近端方程有唯一根

\[
n=\frac{x_n}{1+\lambda\mu},
\qquad
u=x_u-\lambda\gamma n.
\]

对每个非驻定图边，取 (M=\mu^2+\gamma^2)，则

\[
q(\tau)=\frac{(1+\mu\tau)^2}{M},
\qquad
H''(\tau)=-2\frac{\gamma^2}{M},
\qquad
\kappa=\frac{\gamma^2}{M}>0.
\]

这给出一个真正使用 H 曲率的非 affine profile。取 ((\mu,\gamma,\lambda)=(1,1,1)) 时，实际距离收缩率是 (1/2)。用同一 residual endpoint 数据但强行取 (kappa=0) 的标量能量证书只有

\[
\frac{L}{\sqrt{1+L^2}}=\frac1{\sqrt3},
\qquad L=\frac1{\sqrt2},
\]

而加入 profile 曲率后两支都给 (1/2)。每次迭代只需同样的线性图查询。随后必须给出

\[
N_{\rm profile}(\varepsilon)
\le
\frac{\log(\|x^0\|/\varepsilon)}{-\log(1/2)}
\]

并和 (1/\sqrt3) 的标量复杂度作同 oracle 比较。这项结果会直接证明 H-profile 对非平凡零集产生了论文主张的优化收益，而不是只在 (S=\{0\}) 上重做谱计算。

更一般地，应对 polyhedral (S) 给出可计算的 profile compiler。若线段依次经过面 (F_j)，令 (T_j=\operatorname{lin}(F_j-F_j))，则应证明

\[
\kappa_{S}(y,v;\lambda)
 =\min_j\frac{\|P_{T_j}v\|^2}{\|v\|^2}
\]

使 (H+\kappa_S\tau^2) 在整段上凹，且面切换只产生向下的导数跳跃。这样 (kappa) 才成为 active-face oracle 可以计算的量，而不是主定理中的隐藏预算。

### 6.2 算子级 skew 扩展，而不是二维 quarter-turn 特例

把应用扩展到任意维度的 skew (K^{\mathsf T}=-K)，并给出可检查的结构条件，例如径向强凸主部

\[
F(z)=g(\|z\|)z+Kz,
\qquad g(r)\ge\mu>0,
\qquad \sigma_{\min}(K)\ge\beta.
\]

需要证明全域 coverage、全部 roots 的真残差界和

\[
\|J_{\lambda F}x\|
\le
\frac{\|x\|}{\sqrt{(1+\lambda\mu)^2+\lambda^2\beta^2}}.
\]

证明必须允许非 quarter-turn 的多个 skew 频段，并说明该常数在这个模型类中 sharp。若加入预条件 (M\succ0)，应给出相应 (M)-范数版本和矩阵向量求解成本。这样 skew 结果才从“把一个已知 (2\times2) 逆矩阵算出来”升级为可迁移的算子定理。

### 6.3 标量 oracle 的 minimax lower bound

定义一个明确的 oracle transcript，例如

\[
\mathcal T(y,v)=
\bigl(d_S(y),\|v\|,\langle v,y-p_y\rangle,d_S(y+\lambda v)\bigr),
\]

并证明只使用 (mathcal T) 的任意证书，在所定义模型类上不能统一达到 profile 的 (kappa)-dependent bound。做法应是构造一对模型，它们给出相同的标量 transcript，却分别实现 affine-subspace branch 和 cone branch。profile oracle 额外返回的量可以是 active-face curvature、anchor-switch surplus 或完整 (H) 的一个可计算采样。这个下界会把“我们选择了弱 baseline”的质疑变成一个可验证的信息分离定理。

### 6.4 多步组合和可执行收敛定理

若每一步都能从同一个 oracle 产生 (\rho_k<1)，应证明完整量词下的组合定理

\[
d_S(x^{k+1})\le\rho_k d_S(x^k),
\qquad
 d_S(x^N)\le\left(\prod_{k=0}^{N-1}\rho_k\right)d_S(x^0).
\]

再给出 (L_k,\sigma_k,\kappa_k) 的在线估计误差如何扰动产品界。需要明确每步使用全部 resolvent roots，或在单值编译器中证明唯一性。只有这样，profile 才从一条漂亮的单步后端变成可运行的动态证书。若估计依赖未知的 (d_S(x^k)) 或事后最近锚，必须承认它不是算法规则。

### 6.5 端到端的非合成应用

至少选择一个不是解析二维玩具的 saddle 或 VI。报告原始数据、内层线性求解或 prox 成本、误差容许量和与最佳矩阵基线的同 oracle transcript。应展示 profile compiler 在一个实例族上减少总 operator calls 或线性求解次数。单个参数点的 (\rho_H<\rho_{\rm sc}) 不足以证明这一点。

## 7. 不能接受的“修复”

以下改动只能改善表述，不能关闭意义阻断。

1. 把标题中的 “nonmonotone PPA” 改成更窄的标题。
2. 再添加一个 affine profile 或再给一个 quarter-turn 数值。
3. 把 residual-only、angle-only 基线换成更松的常数。
4. 只增加 H 的几何解释，却不从 (F) 编译 (\kappa,\sigma,L)。
5. 将有限维 profile-class sharpness 表述成算法的 worst-case lower bound。
6. 用物理路径发散的反例代替多步收敛或复杂度结果。

## 8. 最终编辑建议

如果无法完成 6.1 至少一项和 6.3 或 6.4 其中一项，应把稿件定位为“proximal graph distance profiles 的几何引理”，删除 SIOPT 优化贡献叙事，并承认 skew 应用是独立的谱计算。若完成非平凡零集编译、标量 oracle lower bound 和一个可执行多步复杂度界，论文才有理由从“正确但增量”升级为“优化上可识别的新证书”。


## Post-audit update

The profile-level same-curvature blocker in §6 is now closed by the convex-cone witness in the SIOpt v2 manuscript. With \(L=3/20\), \(\kappa=7/16\), \(\sigma=5\), and \(\delta=295/64\), the surplus branch is \(3/8\), strictly below both the curvature-aware energy branch and the switching-anchor branch at the same positive \(\kappa\). This closes the profile-level information-gain objection. It does not establish a uniform operator-wide lower bound \(D\ge\delta Q\) for an entire fixed-surplus class, nor an end-to-end oracle-complexity theorem. Those remain explicit scope limits in the manuscript.

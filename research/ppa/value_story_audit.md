# SIOpt v2 价值故事审计

**审计对象**：`research/manuscripts/siopt_distance_profile_v2/main.tex` 以及原始 PPA 研究、`reviewer_blockers.md`、`siopt_repair_baseline.md` 和 `siopt_repair_blueprint.md`。

**审计范围**：只判断发现性、数学价值和现实意义。本文不作排版、覆盖证明或投稿格式审查。

## 总判断

当前 v2 已形成一个可发表的窄核心，并且新增的 surplus-paid 命题和非孤立零集见证使 anchor surplus 具备了条件性的机制地位。它仍没有足够证据支持“发现了一个对广泛 PPA 类普适的新机制”这一更强叙事。最稳妥的定位是：

> **把一次完整 proximal secant 的最坏距离变化写成一个可实现的一维性能估计问题，并解出闭凸距离剖面的精确两支包络和相变阈值。**

这个故事的数学价值来自四件事的组合：逐边的精确剖面恒等式、实际闭凸集合上的锐性实现、由可验证 surplus 下界触发的严格 rate gain、以及将 skew 信息保留在同一图查询中的定量比较。它仍主要是一个 sharp certificate / performance-estimation 结果，尚未成为新的算法框架或普适的算子理论。

原始 PPA 研究已经包含独立几何证书、真实残差复合、能量分支、有限长度接口和若干锐边界。`research/topics/common_structure/ppa_distance_profile.md` 也已经登记了同一 `H=q-\tau^2` 恒等式和两支阈值候选。因此，v2 的增量现在包括完整剖面对象、严格 surplus-paid rate、非孤立零集上的曲率见证和 skew-coupled VI 的同对象比较。这些新增结果已明显降低“精确重写”的风险，但算子级 sharpness 与信息模型上的最优性仍未解决。

## 四个核心问题

| 问题 | 当前判断 | 价值等级 | 需要怎样表述 |
| --- | --- | --- | --- |
| `H`-profile 是否足够新 | **部分新颖，独立定义不足以承重**。`q=d_S(y+\tau v)^2/\|v\|^2` 与 `H=q-\tau^2` 是自然的 secant 归一化。它把截距、支撑斜率和曲率放到一条函数上，确有统一读法。可是 `d_S^2` 的凸性、投影的 Bregman/Pythagorean 恒等式和原始 RLEB 的两支估计已经提供了大部分代数素材。 | 中等 | 说“sharp distance-profile performance estimation”，不要说“发现了一个普适的新 PPA 原理”。新颖性应落在锐的可实现极值定理和原始模型编译上。 |
| anchor-switching surplus 是否是新机制 | **已有条件性的机制证明，但不是普适机制**。`D=H(\lambda)-\lambda H'_-(\lambda)-H(0)` 的确等于 `\|y-p_x\|^2-d_S(y)^2`，并下界投影锚移动量。当前 v2 新增 `D\ge\delta Q` 时的 surplus-paid rate，且在 `S=\mathbb R\times\{0\}`、`F(u,n)=(n,n)` 上以 `\delta=1/4` 达到严格因子 `1/2`，而丢弃 `D` 只有 `1/\sqrt3`。因此 `D` 已从解释项升级为在可认证下界下的收缩贡献。限制是 `\delta` 仍是额外的原始模型假设，尚未证明对广泛算子类自动出现。 | 中等到较高 | 可以称为“surplus-paid rate mechanism”或“conditional anchor-motion mechanism”。不要写成所有 PPA 实例都自动获得的普适机制。 |
| sharp threshold 是否改变理解 | **有清楚的几何解释，改变了最坏一步的分类，尚未改变算法理解**。阈值把 affine-subspace energy extremizer 与 cone/root extremizer 分开，并给出 `L=A/2` 的支切换。它说明单一标量估计不是 profile 类上的最坏界。`\kappa=0` 时它回到原始两支 RLEB/能量门，主要的新意在带切向曲率参数的统一相变图。 | 中等到较高 | 把它称为“uniform one-step phase transition”。不要把它写成某条轨道的必要收敛条件，也不要暗示它已经给出全局复杂度定律。 |
| strict same-oracle rate 是否重要 | **对证书信息量有意义，对算法本身的意义有限**。`\rho_H<\rho_{sc}` 保留了 skew 正交项，且比较固定了同一个 `F,\lambda,S` 和图。可是非线性旋转 VI 的速率也可由直接矩阵范数恒等式得到，增益来自 skew 结构本身，不能归因于抽象 H 定理单独创造。26 对 48 是两个证明保证的迭代数，不是两个不同算法实际运行次数。 | 中等 | 说“same-oracle certificate improvement”或“information-preserving rate certificate”。若要主张现实收益，必须加入 oracle 成本、步长选择或内层求解成本的结果。 |

## 1. H-profile 的真实数学增量

### 已经成立的价值

对完整图边 `x=y+\lambda v`，定义

\[
q(\tau)=\frac{d_S(y+\tau v)^2}{\|v\|^2},\qquad H(\tau)=q(\tau)-\tau^2.
\]

`H` 是一族仿射函数的下包络。`H(0)` 是残差截距，`H'_-(\lambda)` 是输出端的有符号支撑斜率，`D` 是从支撑线到端点的凹性余量。精确恒等式

\[
t^2-a^2=s^2+\lambda\|v\|^2m+\|v\|^2D
\]

把这三项放在同一条 secant 上。这个表达有两项实质好处。

1. 它把“残差正则性”和“锚定几何”变成同一个对象的不同读数，便于做最坏情况优化。
2. 它能区分支撑斜率导致的损失和锚移动导致的非负补偿，而普通三角不等式会把两者混在一起。

### 当前不足

`H` 的定义和恒等式本身属于低成本的自然构造。原始 PPA 已经有 `R01` 的平行四边形能量式、直接步长界和残差复合。当前 v2 已在受控的三角退化族上把原始算子数据编译为正曲率和 `D/Q`，但仍没有证明以下更强的事实：

- 对广泛自然算子类自动得到比已有证书更强的 `H` 曲率或斜率预算。
- 由 `H` 计算出一个已有后端无法获得的可执行步长或停止规则。
- 在相同信息预算下，`H` 的最坏包络严格优于最强的 scalar、weak-Minty 或 metric-subregular 证书。

因此，H-profile 的发现性应放在“精确的几何坐标、可实现极值解和一个已编译的非孤立零集机制”上，而不是放在符号本身。

## 2. anchor-switching surplus 的判断

### 作为恒等式的价值

闭凸 `S` 上，`D` 满足

\[
\|v\|^2D=\|y-p_x\|^2-d_S(y)^2
\ge \|p_x-p_y\|^2.
\]

这确实记录了 proximal secant 两端最近锚的移动。它比只保留 `D\ge0` 更有解释力，尤其适合研究切向漂移和非孤立零集。对锥形 sharpness 见证，锚切换也是 root branch 达到等号的几何图像。

### 新增结果改变了判断

当前 sharp theorem 的主两支包络仍可由支撑抛物线、`q\ge0`、截距界和斜率预算得到。新增命题进一步假设并利用

\[
D\ge \delta\,Q,
\qquad \|v\|^2D\ge\delta\|p_x-p_y\|^2,
\quad\text{或任何同类的严格正下界}.
\]

因此，`D` 现在确实能造成严格改进，但改进的适用范围由 `D\ge\delta Q` 的可认证性决定。非孤立零集见证和三角退化族表明该条件可以由原始算子几何编译出来，而非纯粹抽象假设。把“anchor switching surplus”写成条件性机制是有依据的，写成所有非单调 PPA 的自动收缩机制仍会超过现有证明承重能力。

## 3. sharp threshold 的价值

定理给出

\[
T_\kappa(L)=
\begin{cases}
(1-L\sqrt{1-\kappa})/L^2,&L<\frac12\sqrt{1-\kappa},\\
(1+\kappa)/(2L^2),&L\ge\frac12\sqrt{1-\kappa}.
\end{cases}
\]

其有价值的解释是：最坏 profile 有两个不同的极值模式。一个是 affine-subspace 上的能量平衡，另一个是平面锥上的根式支和锚切换。`L=A/2` 是两种模式交换控制权的点。这个相变图比单一的 Cauchy 或三角不等式门更能说明为什么不同证明会得到不同阈值。

其现实意义仍然是“认证意义”。它能告诉研究者在给定 `L,\kappa` 的 profile 类上，哪一个一步收缩证书必然失效。它还不能告诉研究者某个具体非单调 PPA 在阈值外发散，因为稿件明确只有一步结果。要把它升级为优化理论中的重要阈值，需要将 profile extremizer 接成一个固定原始算子和可重复的完整轨道，或者证明一个自然算子类的 minimax 下界。

## 4. strict same-oracle rate 的价值

非线性旋转 VI

\[
F(z)=(\mu+\beta\|z\|^2)z+\gamma Rz
\]

给出

\[
\rho_H=\frac1{\sqrt{(1+\lambda\mu)^2+(\lambda\gamma)^2}}
<\frac1{1+\lambda\mu}=\rho_{sc}.
\]

这个比较有三个优点。

1. 算子、步长、零集和图查询全部固定，避免了换模型制造假优势。
2. skew 项对内积单调性没有贡献，却对范数 resolvent 速率有贡献，展示了只保留强单调常数会损失方向信息。
3. 速率常数在 `\|y\|\downarrow0` 时 sharp，数值迭代数差距也可复算。

但它的贡献应准确命名为“证书改进”。对于这个径向模型，直接展开矩阵范数即可得到同样的 `\rho_H`。标准标量基线只使用 `\mu`，本来就丢弃了已知的 skew 结构。因而当前结果没有显示 H-profile 比一个保留完整矩阵的模型专用分析更强，也没有显示实际 proximal 内层求解次数下降。这个例子适合作为 profile 信息保真的展示和回归测试，单独不足以支撑算法性主张。

## 5. 可吸引优化研究者的核心故事

建议把全文核心故事压缩为以下四步。

1. **问题**。标准 PPA 证书把 residual intercept、anchor slope 和 tangential movement 分别估计，导致 worst-case bound 过松，而且无法判断哪一种几何在临界处主导。
2. **对象**。对一条完整 proximal secant 引入 `H`，得到无损的 secant decomposition。`D` 明确量化最近锚移动带来的 surplus，并在 `D\ge\delta Q` 时转化为严格 rate gain。
3. **答案**。在闭凸距离 profile 类上解出一个 sharp one-step performance-estimation problem。最坏情况有 energy branch 和 switching/root branch 两种极值，并在 `L=A/2` 发生相变。affine subspace 与 cone 构造证明这个包络不是代数松弛造成的。
4. **验证**。在全域 nonlinear skew VI 和非孤立零集三角族上，原始模型数据可编译成完整 profile。保留 skew 或 anchor-motion 信息后得到严格优于 scalar strong-monotonicity certificate 的收缩率，并给出零集中的隐式选择律。该应用说明 profile 是可承载方向信息的证书语言，未声称它替代所有模型专用分析。

这个故事能够吸引优化研究者的前提是把文章定位为“proximal performance estimation 与 sharp geometry”，并明确其输出是可审计的一步证书和证书比较。把它包装成统一非单调 PPA、自动覆盖或普适收敛机制，会削弱可信度。

## 6. 必须新增的数学结果

### 硬性结果 A：让 anchor surplus 产生严格改进（当前 v2 已部分完成）

若保留“anchor-switching mechanism”作为核心词，必须证明一个带严格 surplus 的定理。当前 v2 已给出一个可行版本：给定共同 profile 类和一个可验证的

\[
D\ge\delta Q \quad(\delta>0)
\]

或等价的锚移动下界，surplus-paid 命题推导严格小于未记录 `D` 的 energy branch 的距离比，且非孤立零集 witness 达到该界。该结果说明 `\delta=0` 退化为旧 energy branch，`\delta>0` 给出严格间隙。仍建议把 `\delta` 的编译条件和适用算子类写成主定理，而不是只作为附录式附加命题。

### 硬性结果 B：把 sharpness 从剖面提升到原始算子类（surplus 分支已有候选）

当前研究资产 `deeper_discovery.md` 已给出一族全域线性 VI
`F(u,n)=(\gamma n,\mu n)`、`S=\mathbb R\times\{0\}`，在参数归一化后使
surplus-paid branch 与 curvature-aware energy branch 同时取等。这个族把
`D\ge\delta Q`、真残差界、曲率和距离比全部放在同一固定算子上，已经是
surplus 分支的算子级 sharpness 候选。要把它计入主稿价值，仍需将命题从研究
资产回流到 v2 主文，并明确它 sharp 的是 surplus branch，而非整个
`T_\kappa(L)` 阈值。

完整的算子级结论仍需要以下至少一项：

- 对 affine-subspace 和 cone extremizer 都构造固定 `F,S,\lambda`，使同一完整 resolvent 可重复实现两支等号边，得到完整算子类上的 minimax sharpness。
- 或证明在一个明确的自然类上，`T_\kappa(L)` 是只使用所声明局部信息的最佳统一一步门，并给出任意大于阈值的反例族。

仅有某条 profile 直线上的可实现 `q` 还不能回答优化研究者关心的完整算子级最坏问题。

### 硬性结果 C：把同 oracle 优势升级为信息模型定理

需要明确 oracle 看到什么。建议固定“每步一次完整 `F(y)` 图查询，加上已知 `\mu,\gamma`”的信息模型，证明：

- 标量强单调证书在该信息模型下的最坏因子至少为 `\rho_{sc}`。
- 使用 skew-aware profile 后的最坏因子恰为 `\rho_H`。
- 二者差距在一族非线性旋转 VI 上同时达到。

这样严格优势就不再是挑选一个较弱基线，而是一个 minimax information-preserving result。若无法证明信息最优性，应把“strict same-oracle rate”降为“strict improvement over the displayed scalar certificate”。

### 建议结果 D：给出实际可执行收益

至少证明一个与实际算法相关的量，例如：在相同内层 resolvent 精度下，profile 证书允许的外层停止步数严格降低，或在固定目标精度下给出总图查询预算的严格下降。要计入获取 `F(y)`、求解 proximal 子问题、估计 `\mu,\gamma` 和误差容忍的成本。只有外层证书迭代数变化时，才可以把现实意义写成算法收益。

### 建议结果 E：增加一个非径向自然模型（当前三角族已迈出一步）

当前稿已加入带非孤立零集的三角族，并给出法向收缩、锚位移 surplus 和隐式选择律。这显著改善了非径向价值。若要进一步提升影响力，仍应增加一个非交换或受约束的 saddle/VI 类，其中 H-profile 编译保留方向信息，而直接强单调/矩阵范数基线确实无法达到同一常数。该模型应给出解析定理，而不是只给数值实验。

### 一个可直接检验的硬性 witness

最小的非平凡零集测试可以取

\[
S=\mathbb R\times\{0\},\qquad F(u,n)=(\gamma n,\mu n),
\qquad \mu,\gamma>0.
\]

此时 `S=zer F`，近端方程的法向分量为
`n^+=n/(1+\lambda\mu)`。对任意非驻定图边，若
`M=\mu^2+\gamma^2`，则

\[
q(\tau)=\frac{(1+\mu\tau)^2}{M},\qquad
H''(\tau)=-\frac{2\gamma^2}{M},
\qquad \kappa=\frac{\gamma^2}{M}.
\]

在 `\mu=\gamma=\lambda=1` 时，实际距离因子是 `1/2`，而同一
`H(0)=1/2` 和 `L=1/\sqrt2` 下强行丢掉曲率的 `\kappa=0` 能量证书只有
`1/\sqrt3`。把这个 family 作为完整定理写出，才能直接证明 `\kappa`
在非单点零集上产生了 H-profile 独有的严格收益。它也会把当前只在
`S=\{0\}` 上呈现的 skew 证书，连接到真正的 anchor/profile 几何。

### 当前主稿已经吸收的三角退化路线

当前主稿已吸收三角退化 VI。它把
`S=\mathbb R^p\times\{0\}`、切向驱动 `Bz` 和正常 skew block 放在同一
完整算子中，给出

\[
\|v\|^2D=\lambda^2\|Bz\|^2
=\|P_Sx-P_Sy\|^2.
\]

该结果同时给出正常坐标的几何收缩、锚位移的可和预算和 last-iterate 的
隐式偏置。其标量特例 `F(u,n)=(\gamma n,\mu n)` 在
`\mu=\gamma=\lambda=1` 时产生 `\kappa=1/2`、profile rate `1/2`，而
丢弃曲率的同一 residual endpoint certificate 只有 `1/\sqrt3`。这正是
把 `D` 从解释项提升为条件机制的方向。需要注意，三角族仍是一个高度受控的
模型，尚不能自动推广为一般算子类的机制。

## 7. 现实意义的准确边界

对实际优化研究者，当前最可信的用途有两类。第一类是把一个具体 proximal step 的方向信息保留下来，避免用强单调标量把 skew 或切向分量全部丢弃。第二类是诊断非孤立解集上的隐式选择。若锚 surplus 能像三角退化 VI 中那样累积成可计算的切向预算，它能解释算法最终选择哪个零点，以及为什么距离到解集的收缩不等于对初始投影点的收敛。

这两类用途都属于证书和解释层。当前 v2 尚未给出内层 prox 求解、梯度访问、误差容忍和总 oracle 次数的端到端定理，因此不能把 `\\rho_H<\\rho_{sc}` 写成生产算法加速。现实意义要靠一个可计算 profile compiler、一个非平凡零集应用和一个多步成本界来兑现。

## 8. 最终出版价值裁决

### 现在可以承诺的结论

- 有一个清晰且可复核的 sharp one-step distance-profile theorem。
- 有一个有解释力的 anchor-motion surplus identity。
- 有一个带 `\kappa` 的两模式相变图，能区分 energy 与 switching/root extremizers。
- 有一个完整 nonlinear skew VI 上的同对象证书改进。

### 当前不能承诺的结论

- H-profile 已经是新的普适 PPA 机制。
- anchor switching 对所有非单调 PPA 自动导致新的收敛能力。
- `T_\kappa(L)` 是实际算法收敛的必要阈值。
- 26 对 48 代表实际算法运行成本的改进。

### 建议裁决

若按现稿范围投稿，价值判断应为 **有清晰窄核心、条件机制已成立，但仍需收紧算子级与信息级主张**。标题和主叙事应定位为 sharp proximal performance estimation with surplus-paid gains。硬性结果 A 已由当前 v2 部分完成，下一步最重要的是把已有 surplus 分支 sharpness 家族回流到主文，并完成 C。若要升级为完整的 profile 结论，还需给出自然算子类的 operator-level minimax sharpness 或固定信息模型下的 scalar-vs-profile minimax gap。若不补这些结果，应明确把 anchor switching 限定为可编译条件下的机制，把 same-oracle rate 限定为证书改进，而不是普适算法加速。


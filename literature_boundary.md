# PPA 研究的文献边界与新颖性措辞

本文件服务于 `research/ppa` 的引言、相关工作和投稿前查新。它把仓库中已经核对的数学身份与在线查到的外部文献分开。外部检索覆盖 SIAM Journal on Optimization、SIAM Journal on Control and Optimization、Mathematics of Operations Research、变分不等式、非单调近端、KL/Fejér、last-iterate 以及 ADMM/Douglas--Rachford。阴性检索只能说明本次没有定位到同一明文定理，不能证明全球不存在等价换参结果。

## 一句话裁决

当前最安全的结论是：已有工作分别覆盖经典单调 PPA、cohypomonotone 或 hypomonotone PPA、误差界驱动的距离率、almost averaged 或 submonotone 的局部线性收敛、KL 有限长度、非凸 ADMM/DR 收敛以及非单调 VI 的 last-iterate 率。本文可以主张在**明确的完整核图、完整输出覆盖、真残差误差界、残差评价窗和物理提升接口同时成立**时，建立一个保留直接分支、残差能量分支和锚耗散分支的统一标量证书，并给出非线性模的轨道预算。本文不能把这一组合写成“首次研究非单调 PPA”“首次给出一般模”“首次得到有限长度”“首次得到 last-iterate 收敛”或“首次处理 ADMM/DR”。

## 本项目需要被比较的精确对象

当前 GPPA 稿件的核心对象是

\[
v(x_k)-v(x_{k+1})\in\lambda F(x_{k+1}),\qquad
A(z)=\bigcup_{v(x)=z}F(x),\qquad Z=\operatorname{zer}A,
\]

以及完整核图上的反射模

\[
\|\Delta v-\lambda\Delta f\|
 \le \omega(\|\Delta v+\lambda\Delta f\|).
\]

在真残差误差界 `d(z,Z) <= psi(r_A(z))` 和覆盖条件下，稿件定义

\[
B(t)=\frac{t+\omega(t)}2,\qquad
C(t)=\frac{t^2+\omega(t)^2}2,
\]

并以直接、能量和锚耗散分支产生 `tau`，再用

\[
H_\tau(r)=\sum_{j\ge0} B(\tau^{\circ j}(r))
\]

控制留域、有限长度和核空间极限。物理点的收敛和物理长度还需要独立的反演模或选中纤维模。因而比较时必须同时记录以下量词。

1. 图是完整图，还是预先选择的子关系。
2. 近端输出是否对每个输入存在，是否要求所有输出都满足证书。
3. 残差是完整真残差 `inf ||f||`，还是所选图值的范数。
4. 误差界和零锚是输入锚、输出锚，还是固定零点。
5. 结论是核坐标收敛、原变量点收敛、距离率、总步长，还是仅函数值收敛。
6. 结论是全局、局部、固定窗口或最终进入邻域后的结论。

## 必须引用的一手文献

| 文献 | 已核对的事实 | 对本文主张的边界 |
| --- | --- | --- |
| Rockafellar, *Monotone Operators and the Proximal Point Algorithm*, SIAM J. Control Optim. 14 (1976), 877--898, DOI [10.1137/0314056](https://doi.org/10.1137/0314056) | 经典最大单调 PPA，允许近端子问题误差，给出弱收敛与参数驱动的线性或超线性结论。 | 任何“PPA 收敛框架首次建立”都不成立。本文应说明自己处于非单调、完整图和函数型模的扩展位置。 |
| Combettes--Pennanen, *Proximal Methods for Cohypomonotone Operators*, SIAM J. Control Optim. 43 (2004), 731--742, DOI [10.1137/S0363012903427336](https://doi.org/10.1137/S0363012903427336) | 对 cohypomonotone 算子研究非精确、松弛 PPA、公共零点和弱收敛。 | 不能把“允许非单调”写成本文首次特征。 |
| Iusem--Pennanen--Svaiter, *Inexact Variants of the Proximal Point Algorithm without Monotonicity*, SIAM J. Optim. 13 (2003), 1080--1097, DOI [10.1137/S1052623401399587](https://doi.org/10.1137/S1052623401399587) | 研究 hypomonotone 类中的非精确 PPA，允许常数相对误差，并在逆算子局部 Lipschitz 时保留线性收敛。 | 本文的残差窗、误差管和完整输出接口须与该类逐项比较，不能把误差容忍或非单调 PPA 当新机制。 |
| Burachik--Dutta, *Inexact Proximal Point Methods for Variational Inequality Problems*, SIAM J. Optim. 20 (2010), 2653--2678, DOI [10.1137/080733437](https://doi.org/10.1137/080733437) | 对单调 VI 给相对误差近端方法，覆盖一般正则函数和 Bregman 距离。 | 该文不等同本文的非单调完整图理论，但已经说明 VI、Bregman 和非精确近端的组合有成熟先例。 |
| Li--Mordukhovich, *Hölder Metric Subregularity with Applications to Proximal Point Method*, SIAM J. Optim. 22 (2012), 1655--1684, DOI [10.1137/120864660](https://doi.org/10.1137/120864660) | 研究 `q`-metric subregularity，给出显式分数误差界并用于最大单调 PPA 的定量收敛。 | “一般幂次或 Hölder 误差界首次进入 PPA”不能声称。本文可强调非线性模、完整真残差与轨道长度的组合范围。 |
| Hesse--Luke, *Nonconvex Notions of Regularity and Convergence of Fundamental Algorithms for Feasibility Problems*, SIAM J. Optim. 23 (2013), DOI [10.1137/120902653](https://doi.org/10.1137/120902653) | 用局部 subfirm nonexpansiveness 和集合正则性得到非凸 AP/DR 的局部线性收敛。 | Fejér、firmness、集合正则和 DR 的局部收敛不能作为本文独有背景。 |
| Combettes--Pesquet, *Stochastic Quasi-Fejér Block-Coordinate Fixed Point Iterations with Random Sweeping*, SIAM J. Optim. 25 (2015), 1221--1248, DOI [10.1137/140971233](https://doi.org/10.1137/140971233) | 以随机 quasi-Fejér 单调性分析带误差的块坐标固定点和分裂算法，包括随机 DR/前向后向。 | “以 Fejér 势统一分裂迭代”已有先例。本文的 `H_tau` 是特定完整 PPA 几何预算，不能改写成一般 Fejér 理论的首创。 |
| Luke--Thao--Tam, *Quantitative Convergence Analysis of Iterated Expansive, Set-Valued Mappings*, Math. Oper. Res. 43 (2018), 1143--1176, DOI [10.1287/moor.2017.0898](https://doi.org/10.1287/moor.2017.0898) | 以 expansive set-valued 映射、强 calmness 和 metric subregularity 得到非凸循环投影、前向后向和 DR 的定量局部线性收敛。 | 几何误差界加映射正则性的总体机制已有。本文要明确自己的 full-fiber coverage、真残差和物理 lifting 是额外接口，而不是宣称总体机制首次出现。 |
| Themelis--Patrinos, *Douglas--Rachford Splitting and ADMM for Nonconvex Optimization: Tight Convergence Results*, SIAM J. Optim. 30 (2020), 149--181, DOI [10.1137/18M1163993](https://doi.org/10.1137/18M1163993) | 用 Douglas--Rachford envelope 统一非凸 ADMM、DRS、PRS，扩大步长和松弛范围，并在给定松弛区间给紧界。 | 本文不应声称首次覆盖 ADMM/DR，也不能把普通 GPPA 定理直接写成 ADMM 复杂度或分裂算法定理。 |
| Luke--Tam, *Generalized Monotonicity and the Proximal Point Algorithm*, Math. Oper. Res. (online 2025), DOI [10.1287/moor.2025.0863](https://doi.org/10.1287/moor.2025.0863) | 以 submonotonicity 和 metric subregularity 得到局部 PPA 线性收敛，并讨论 almost firmly nonexpansive 接口。 | 这是与 DD1 最接近的近期 PPA 基线。本文不得把“一方弱化、另一方误差界补偿”的总体思想称为首创。 |
| Azizian--Iutzeler--Malick--Mertikopoulos, *The Rate of Convergence of Bregman Proximal Methods: Local Geometry Versus Regularity Versus Sharpness*, SIAM J. Optim. 34 (2024), 2440--2471, DOI [10.1137/23M1580218](https://doi.org/10.1137/23M1580218) | 研究约束、非单调 VI 的 Bregman proximal、mirror-prox 和 optimistic 变体，给 last-iterate 率与 Legendre 指数之间的尖锐区分。 | “非单调 VI 的 last-iterate 收敛首次被研究”不能声称。本文若声称原变量点收敛或物理长度，应说明它与 Bregman last-iterate 结论的对象不同。 |
| Zamani--Glineur, *Exact Convergence Rate of the Last Iterate in Subgradient Methods*, SIAM J. Optim. 35 (2025), 2182--2201, DOI [10.1137/24M1717762](https://doi.org/10.1137/24M1717762) | 给凸非光滑次梯度法 last-iterate 的紧最坏率与步长选择结果。 | last-iterate 术语和精确率已有近期 SIOPT 先例。不能用“最后迭代点”作为本文新颖性的单独依据。 |
| Attouch--Bolte--Svaiter, *Convergence of Descent Methods for Semi-Algebraic and Tame Problems*, Math. Programming 137 (2013), 91--129 | KL、充分下降、相对误差和聚点条件给有限长度与临界点收敛。 | 本文可以强调自己在非势函数完整多值图下使用几何残差预算，但不能声称有限长度或 KL 机制本身首次出现。 |
| Wang--Liu--So, *Linear Convergence of a Proximal Alternating Minimization Method with Extrapolation for \(\ell_1\)-Norm PCA*, SIAM J. Optim. 33 (2023), 684--712, DOI [10.1137/21M1434507](https://doi.org/10.1137/21M1434507) | 由 KL 指数 `1/2` 得到非凸近端交替法的线性收敛。 | KL 指数到线性率的桥已经是标准做法，不能直接包装成本文贡献。 |
| Boţ--Dao--Li, *Inertial Proximal Block Coordinate Method for a Class of Nonsmooth Sum-of-Ratios Optimization Problems*, SIAM J. Optim. 33 (2023), 361--393, DOI [10.1137/22M1472000](https://doi.org/10.1137/22M1472000) | 在 KL 条件下给非光滑非凸近端块坐标法全局收敛和线性率实例。 | 近端、非凸、KL 和块坐标的组合已有先例。 |
| Evens--Pas--Latafat--Patrinos, *Convergence of the Preconditioned Proximal Point Method and Douglas--Rachford Splitting in the Absence of Monotonicity*, [arXiv:2305.03605](https://arxiv.org/abs/2305.03605) | 在 oblique weak Minty 条件下分析预条件 PPA 和 DRS，给出非单调分裂收敛条件。 | weak Minty、预条件和 DRS 的非单调路线已有。若本文比较分裂或 VI，必须逐项写明算法和 oracle 不同。 |
| Le--Mordukhovich--Théra, *Convergence and Stability Analysis of a Generalized Proximal Point Algorithm and Its Inexact Version*, [arXiv:2608.01584](https://arxiv.org/abs/2608.01584) | 该稿提出 adaptive strong monotonicity，并分析 GPPA 和不衰减误差版本。仓库内部已将其作为固定 GPPA 二次理论来源核对。 | 本文的 `v` 核、完整纤维关系和一般 `omega/psi` 证书应写成与该理论的精确包含或接口，不要泛称“首个 GPPA”。 |
| Pethick--Mavrothalassitis--Cevher, *Efficient Interpolation between Extragradient and Proximal Methods for Weak MVIs*, ICLR 2025, [paper](https://proceedings.iclr.cc/paper_files/paper/2025/file/7f44f98e5e70dea605d0c5baca231c58-Paper-Conference.pdf) | 对 Lipschitz weak-Minty VI 给误差修正的近端方法，涉及自动内层精度和复杂度。 | 不能把自动误差选择、弱 Minty 或有限内层分析写成本项目首次结果。 |

## DD1 分段锐门的安全比较

仓库已有的 DD1 几何写法使用最近输入锚 `p`、输入距离 `a`、步长 `s`、输出距离 `t`，并得到两项上界

\[
\frac ta\le\min\left\{
\frac{\rho(1+\sqrt{1+4\sigma})}{2},
\rho\sqrt{\frac{1+2\sigma}{1+\rho^2}}
\right\}.
\]

在该最近锚允许关系类中，严格下降的门是

\[
\sigma<T(\rho),\qquad
T(\rho)=
\begin{cases}
(1-\rho)/\rho^2,&0<\rho\le1/2,\\
1/(2\rho^2),&\rho\ge1/2.
\end{cases}
\]

外部对照必须写清下列事实。

| 来源 | 已有内容 | 与完整 DD1 的差异 |
| --- | --- | --- |
| Otero--Iusem, *Regularity results for semimonotone operators*, DOI [10.1590/S1807-03022011000100002](https://doi.org/10.1590/S1807-03022011000100002) | 半单调二次式和根式步长因子。 | 根式因子已有。DD1 的最近输入锚量词和完整分段门须另写。 |
| Luke--Thao--Tam 2018 | almost averaged / metric subregularity 的补偿框架。 | 机制已有，不能把“弱化加正则补偿”称首次。 |
| Luke--Tam 2025 | 普通 PPA 中 submonotonicity 加 metric subregularity 的局部线性收敛。 | 与 DD1 具有近邻结构，但定理量词、局部化、残差对象和门值需要逐项核对。 |
| Alcantara, [arXiv:2611.20523v1](https://arxiv.org/html/2611.20523v1) | Proposition 3.4 的步长估计和 Remark 3.5 的普通 PPA 平方因子 \(\rho\sqrt{(1+2\sigma)/(1+\rho^2)}\)，并有 \(2\sigma\rho^2<1\) 的显式门。 | 第二分支逐式已有。第一分支可由同文步长估计和输出误差界重建。尚未定位完整分段锐门和本文最近锚边界构形的明文先例。 |
| 仓库 C285 / DD1 prior-art 文件 | 同一最近锚允许关系类的三项精确因子、分段门和边界见证已在内部推导。 | 这是内部数学资产，不是外部优先权证据。 |

因此引言可以写：

> 既有半单调、almost averaged 和 metric-subregular PPA 理论已提供本结果所用的根式步长估计、残差补偿思想及局部线性收敛基线。本文在明确的最近输入锚和允许关系量词下，把这些估计保留为两个互补分支，并给出完整分段锐门及其边界构形。该“完整分段锐门”是本文的定理陈述，不应写成已经完成全球首创认证。

若只讨论外部优先性，应改成更保守的句子：

> 在本次检索到的来源中，尚未找到同时明文陈述该最近锚量词、完整分段门和边界实现的单篇文献。该阴性结果不排除等价换参、未检索到的论文、书籍或学位论文。

## 面向 SIOPT 引言的最安全主张

下面句子可直接改写后放入引言。每句都把新颖性限定在可核验的对象和接口上。

### 可安全使用

1. “我们研究固定核 `v` 下的完整多值图 GPPA，并在同一框架中保留核坐标距离、真残差、近端步长和物理点位移四种量。”
2. “在完整图覆盖、真残差误差界和残差评价窗均已认证时，我们建立由反射模 `omega` 生成的直接分支、残差能量分支和锚耗散分支，并取其最小标量证书。”
3. “在 `v=Id` 的特化中，定理恢复固定核的普通 PPA 证书，并与 adaptive-strong-monotonicity GPPA 在匹配假设下相容。”
4. “非线性 `omega` 通过 `H_tau` 进入留域和总步长预算。物理点收敛和物理有限长度则由独立的反演或选中纤维模保证。”
5. “本文与已有 KL 证明的区别是，主定理的有限长度由完整图几何和残差函数迭代预算直接得到，未把 KL 性质自动赋予任意多值图。”
6. “与 ADMM/DR 文献的关系是对照和可迁移接口。本文主定理本身是 GPPA 图关系定理，不是 ADMM 或 DR 的复杂度定理。”
7. “本文报告的是在所列来源和变量换参范围内尚未定位的组合性差异，而不是全球优先权证明。”

### 需要加限定才可使用

| 可能句子 | 必须补上的限定 |
| --- | --- |
| “比现有 GPPA 更一般” | 只能说“在固定核、完整图、同一覆盖和残差接口下，增加了非线性模或物理提升分支”。不能覆盖变核、任意图块、所有误差模型。 |
| “严格扩展了 LMT” | 给出逐项假设映射和至少一个满足新条件而不满足 LMT 前件的完整图例。否则写“在匹配特化中包含”或“提供不同的证书表述”。 |
| “给出任意阶收敛” | 说明是指定的核/物理共轭族中的 Q-`nu` 轨道，不是任意 GPPA 的统一阶数。 |
| “获得点收敛” | 指明是核坐标还是原变量，是否需要反演模、闭零集和完整覆盖。距离趋零、点列收敛和总长度有限不能互换。 |
| “对非单调 VI 有效” | 指明是同一近端图、弱 Minty 结构还是 Bregman VI。不同算法的 last-iterate 结果不能直接迁移。 |

## 不应声称的内容

以下断言在当前材料下不安全。

1. “首次提出非单调近端点算法”或“首次研究弱单调/半单调 PPA”。2003、2004、2018、2025 的文献已经直接覆盖这些主题。
2. “首次给出一般误差界、Hölder 误差界、非幂模或有限长度证明”。Li--Mordukhovich、KL 体系和已有非单调 PPA 文献已经覆盖这些关键词或相应机制。
3. “首次得到 last-iterate 收敛”或“首次对非单调 VI 给 last-iterate 率”。SIOPT 2024 的 Bregman proximal VI 论文和 SIOPT 2025 的次梯度 last-iterate 论文足以否定这种宽泛表述。
4. “首次统一 ADMM、DR 和 PPA”，或“本文理论直接给出 ADMM/DR 的全局收敛和复杂度”。Themelis--Patrinos 2020、Evens 等 2023 已有相应统一或非单调分析。
5. “仅凭 Fejér 下降就得到原变量点收敛”。Fejér 或 quasi-Fejér 通常给距离、弱收敛或聚点信息，完整多值图的点极限还需总步长、闭图、覆盖和零集条件。
6. “KL 自动适用于任意完整多值 `F`”。KL 需要目标函数、下降、相对误差和聚点条件，不能由图反射模自动推出。
7. “核空间距离率自动推出物理变量距离率”。非单射核可能使 `r_A <= r_F` 严格，必须提供反演模或选中纤维界。
8. “完整图结论自动适用于允许子关系”或反过来。每个方向都需要覆盖、选值和真残差量词的独立证明。
9. “本次未搜到即证明首创”。优先权应写成“在检索范围内未定位”，并保留未读全文、变量换参、非英语文献、书籍和学位论文的义务。
10. “数值实例证明理论全球优势”。当前实例只可验证所列模型和参数，不能推出所有图类、所有步长或总计算量的严格优势。

## 投稿前必须补齐的核验

1. 为每个外部定理保存具体版本、页码、假设和结论量词。尤其是 LMT 2026 预印本和 Luke--Tam 2025 刊本不能混用版本页码。
2. 对 `v=Id`、线性 `omega`、线性 `psi` 逐式给出与 LMT、Luke--Tam、Alcantara 的变量映射，并区分直接分支和能量分支。
3. 对“严格扩展”提供一个完整图例，确保新例不是删支、换算法或只在所选子关系上成立。
4. 将 `r_A`、`r_F`、所选图值范数和物理残差写成四个不同符号，避免把一个误差界移到另一个对象。
5. 为 ADMM/DR 只保留接口或对照表，除非另有完整算法等价、参数映射和残差复杂度证明。
6. 在摘要和引言加入范围声明，明确结论不是全球首创认证，所有外部优先权仍以逐定理复核为准。

## 可复用的引言段落

> 经典近端点理论建立在最大单调性之上，并已扩展到 cohypomonotone、hypomonotone、metric-subregular 和非精确设置。近期工作进一步处理 submonotone PPA、非凸 Douglas--Rachford/ADMM、KL 驱动的有限长度以及非单调变分不等式中的 Bregman last-iterate 率。本文关注一个不同的接口问题。对固定核 `v` 的完整多值图，我们同时保留反射图模、完整真残差、近端覆盖和物理提升，并由直接、能量和锚耗散分支构造一个函数型标量证书。该证书在普通 PPA 和固定 GPPA 特化下恢复相应基线，在非线性模和物理位移受控时给出留域、有限长度及点收敛的条件性结论。我们把这些结果表述为明确假设下的组合定理，不把它们宣称为非单调 PPA、KL、last-iterate 或 ADMM/DR 的首次一般理论。

## 证据链接

本文件中的主要外部事实来自 SIAM 或 INFORMS 官方页面、开放预印本和正式会议页面。仓库内的逐项对照仍见 `research/LITERATURE.md`、`research/novelty/DD1_PRIOR_ART_2026-11-20.md`、`research/audit/PPA_NEXT_STAGE_2026-11-17.md` 以及 `research/canonical/generalized_ppa_modulus.md`。内部 Claim 的 `derived-checked` 状态不等于外部首创性已认证。

## v2 SIOPT 价值故事复核（2026-??）

当前 `siopt_distance_profile_v2/main.tex` 的安全主张边界、`D\ge\delta Q` 与同 `\kappa` 分支的比较条件、以及 triangular VI 的 non-Fejér/selection-law 逐句建议，见 [`siopt_value_story_literature_review.md`](siopt_value_story_literature_review.md)。核心裁决如下。

* `Theorem sharp` 可作为有限维闭凸 distance-profile 类上的 sharp one-step performance-estimation 结果。
* `Proposition surplus-gain` 只保证相对丢弃 `D` 且取 `\kappa=0` 的 uncurved scalar branch 的条件性严格改进。相对于同一 `e_{L,\kappa}`，需要 `\delta>(1+2\sigma)\kappa/(1+\kappa+L^2)`，而当前 `F(u,n)=(n,n)` witness 两支恰好同为 `1/2`。
* triangular 族应称“相对于整个解集不 Fejér 的显式见证”和“由三角偏斜耦合诱导的 initialization-dependent selection law”。除非定义并引用 Bregman PPA/镜像法隐式正则化文献，否则不要把它写成普适 implicit-bias mechanism。
* 不应声称首次提出非单调 PPA、首次 last-iterate、首次 implicit bias 或 ADMM/DR 理论。Iusem--Pennanen--Svaiter (2003)、Combettes (2001/2015)、Azizian 等 (2024)、Zamani--Glineur (2025) 已覆盖相关宽泛关键词。

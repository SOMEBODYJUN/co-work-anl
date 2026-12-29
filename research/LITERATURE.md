# 一手文献事实与本项目的定理导入

## Bregman MDPH 的定向一手核对（2026-12-29）

[完整逐量词比较](topics/bregman_mdph/ppa.md)与[分裂/博弈版本核对](topics/bregman_mdph/splitting_games.md)是本轮导入位置。以下source事实与本库独立推导分开，不由有限检索认证全球首创。

| 一手版本和位置 | 已核的源事实 | 本库推导边界 |
| --- | --- | --- |
| [Lee–Kim2105.15042v3](https://arxiv.org/html/2105.15042v3)，Ass.2–4、Lem4.2、Thm4.3/4.4 | 全局强凸光滑核、极大弱单调原图；弱门严格ρL<1；强显示率(1+2μ/L)^−k | C552独立保留步量得平方率及有限步修正，不以κ归因 |
| [Laude–Patrinos2312.09834v4](https://arxiv.org/pdf/2312.09834v4)，(2.1)、Def3.6/3.7、Cor3.10、Thm4.19/Cor4.20 | 位移型anisotropic PPA及对偶U；Thm4.19单列未要求零点，证明取了零点 | C553以闭图移位和Cesàro消除额外零点前提，等高β控制更大非增门；原变量全序列多解收敛未证明 |
| [Lazarsfeld等2610.18560v1](https://arxiv.org/html/2610.18560v1)，Ass.1–5、Thm4.1/4.5、附录H–J | 加权等式解、可达集、相对Legendre、正则性及实例依赖末次线性率 | C554仅扩大充分步长并保同选点/率形式，不比较原未知指数；原几何κ0 |
| [TP1709.05747v4](https://arxiv.org/pdf/1709.05747v4)及[2020作者全文](https://www.researchgate.net/publication/338491995_Douglas--Rachford_Splitting_and_ADMM_for_Nonconvex_Optimization_Tight_Convergence_Results)，Ass.I/II、Thm4.1/4.3、5.5/5.6 | 欧氏DRS包络及原问题ADMM像桥；两版本有显示常数差异 | C557独立展开S4校常数；期刊页面正文未取得，不把作者版逐行视作期刊排印版 |
| [Wang–Xu–Xu1410.8625v3](https://arxiv.org/pdf/1410.8625v3)，(5)–(7)、Ass1/2、ThmIII.4/III.8 | Bregman块近端项，二次增广罚保留；有界序列前提与次解析性 | 未导入为一般非单调算子收敛，未声称改进其有限长度 |
| [Tan–Guo JNVA2025](https://jnva.biemdas.com/issues/JNVA2025-2-2.pdf)，(1.4)/(1.5)、AssA、Thm3.1/3.2 | 真非二次罚项及梯度型对偶增量；局部核光滑常数和额外收敛条件 | 首页LI TAN与运行页眉TIAN不一致，以首页为准；本轮未采用KL路线 |
| [Ma–Xiao–Zhao2509.08739v1](https://arxiv.org/pdf/2509.08739v1)，(3.1)/(3.5)、Thm3.1、AppB | 对偶反射型BDRS与特定凸对偶ADMM；单纯形有界次梯度情形 | C557重证S6显式4G²/σ最佳目标界；无静态Γ下界不称严格加速 |
| [Ma2026-09-28](https://optimization-online.org/wp-content/uploads/2026/09/BDRS-counterexample.pdf)，Thm3.2/5.1 | 正矩阵缩放与输运的显式六周期反例 | 仅导入为外推警示；并未在本轮复跑其大矩阵，不用作本库独立证明前提 |
| [Laude–Ochs–Cremers1907.04306v3](https://arxiv.org/pdf/1907.04306)，§3；[Bauschke等综述](https://cmps-people.ok.ubc.ca/bauschke/Research/c13.pdf)，Lem1.2.1 | 左/右Bregman距离、共轭孪生、相对prox-regularity已有一手先例 | 不把B/R基本表示或孪生本身包装为首次发现 |


顶刊路线图的[定理对比表](comparisons/DD_TOP_TIER_THEOREM_COMPARISON.md#track-4-1) 逐项定位 Luke–Tam、Evens 等两篇论文、Alcantara v2 与 Brito–Lara–Yuan 的定理，并给出严格松弛下的无限长轨道以及同参数临界 CP 的比较证明。

<a id="lit-dd-retraction-priority"></a>
## 连续极限回缩的直接先例与 DD 正文筛选

本项为 2026-11-21 的定向查新，不是系统综述。检索了 proximal point / retraction / zero set / neighborhood retract / uniform convergence of iterates，以及极限选择的 Hölder、对数模和半代数关键词；使用两种网页搜索和 arXiv 全文发现入口。以下只对实际读到的一手位置登记事实，阴性搜索没有优先权证明效力。

| 一手来源及实读位置 | Paper Fact | 对本项目的准确影响 |
| --- | --- | --- |
| K. Goebel, M. Koter, *A Remark on Nonexpansive Mappings*, Canadian Mathematical Bulletin 24(1) (1981), 113–115；[原文 PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/0EF8BD360B430BB0C3F10FA8796B5A13/S0008439500062639a.pdf/remark_on_nonexpansive_mappings.pdf)，三页全文，特别 pp.114–115 | 对闭凸 Banach 子集上的 rotative 非扩张 T，引入 \(F_\alpha=(I-\alpha T)^{-1}(1-\alpha)I\)，推导步差收缩 \(\|F_\alpha x-F_\alpha^2x\|\le q_\alpha\|x-F_\alpha x\|\)、\(q_\alpha<1\)，并在 p.115 明确写 \(Rx=\lim_nF_\alpha^nx\) 为到 Fix T 的非扩张回缩。 | “几何步差可和→极限映射→固定点回缩”有直接旧例；不是一个尚无人联系的机制。原文 rotative 和非扩张前件没有被替换成 DD 的最近锚条件。 |
| A. Wiśnicki, *Hölder Continuous Retractions and Amenable Semigroups of Uniformly Lipschitzian Mappings in Hilbert Spaces*, TMNA 43(1) (2014), 89–96；[正式 PDF](https://www.tmna.ncu.pl/static/published/2014/v43n1-06.pdf)，Lemma 2.1，印页91及 Theorem 2.2，pp.92–94 | 引理在完备有界度量空间、单步 k-Lipschitz 自映射 L、全初值共同几何增量下给 Hölder 极限，证明显式平衡 \(k^nd(x,y)+2c\gamma^n/(1-\gamma)\)。Theorem 2.2 在其 amenability 与 \(k<\sqrt2\) 等前件下构造共同固定集的 Hölder 回缩。引理本身被作者称作 well-known result 的变体。 | 仓库 [ST-LIPSCHITZ](canonical/selection_truncation_prior_tools.md#st-lipschitz) 已在此前核过这个先例，因此不能声称此前完全没有回缩方向文献记录。本轮重新读正式原页。其 Lipschitz 前件不覆盖本轮 C462 的半阶切向映射。 |
| J. Górnicki, *Structure of the Fixed-Point Set of Mappings with Lipschitzian Iterates*, TMNA 36 (2010), 381–393；[正式 PDF](https://www.tmna.ncu.pl/static/published/2010/v36n2-07.pdf)，摘要、§1、Corollary 5.5，印页392 | 本文直接研究 Lipschitz 迭代条件下固定集的回缩结构；5.5 在有界闭凸 Lp 域、1<p≤2 及所述 Cesàro Lipschitz 平方门下给固定点及回缩。 | 固定点集的回缩结构是成熟问题。该文并未在本轮被证明等价于非单调完整 PPA 的 DD 紧零簇 ENR 定理。其所引 Bruck 原文未在本轮全文核验。 |
| W. Takahashi, *Proximal point algorithms and four types of nonlinear retractions*, *Banach and Function Spaces II* (2008), 157–190；[作者 CV](https://rcnao.kmu.edu.tw/images/Staff_CV/wataru-CVWeb.pdf)，条目235；[Aoyama–Kohsaka 2010](https://link.springer.com/article/10.1155/2010/512751)，参考文献29 | 题名、作者、卷年和页码得到作者资料与正式论文书目交叉确认。 | 这是 PPA 与回缩的直接专题线索；本轮没有取得并逐定理读该章，不能仅凭题名断言它已经证明本稿的全部非单调局部拓扑后果。 |

**本库重构的 PPA 桥，非原文逐字陈述。** 在 Goebel–Koter 的全空间特例，置 \(A=I-T\)、\(\lambda=\alpha/(1-\alpha)\)。方程 \(y=(1-\alpha)x+\alpha Ty\) 恰等价于 \(x-y=\lambda A(y)\)，故 \(F_\alpha=J_{\lambda A}\)、\(\operatorname{zer}A=\operatorname{Fix}T\)。Hilbert 情形下 A 单调且连续。这给真实 PPA 的旧例，但不把原论文的步差收缩误称为本仓库逐字相同的 A+B 假设。

**当前裁决。** 连续单步映射加共同消失的物理尾界，令极限成为连续回缩，是通用机制；不能独立包装为首次发现 PPA 零集回缩。RLEB / DD 下可主张的具体增量，须限定到原算子类别、完整纤维、统一局部窗和拓扑后果，并逐项比较。此次未定位与本稿所有这些条件完全相同的公开定理；这不是证明其不存在。流形优化中预设的 tangent-bundle retraction 和 proximity-space homotopy 不是本题的轨道极限映射。

<a id="lit-dd-structural-selection"></a>
### 曾提出的正文候选：质量比较，不按旧稿题材优先

作者最新修正：旧 RLEB 是质量参照，不是选题模板。撤回下表此前的优先排序，保留证明和比较信息；其余研究方向继续参与比较，不限几何/拓扑，也不预定三个章节。下表不是作者批准的大纲，不给任何 Claim 追加公开新颖性。筛过总账标题与研究地图，再对表列正文逐项读证明；没有把全部条目声称为本轮全文审查。

| 读者问题与叙事 | 已有数学资产 | 本轮选择及边界 |
| --- | --- | --- |
| DD 保证很快收敛以后，最终选中的零点是否同样稳定？ | C116、C138–C141 的共同尾与匹配坏选择；[C462](topics/dd2/limit_selection_stability.md#dd1-limit-selection-stability) 新增二维连续单值原 F、完整 DD1、真实 Q-二次点率及无任何正阶 Hölder 的直接模型 | 可比较的独立结构候选：从定性回缩推进到定量解选择。旧 Lipschitz 引理不覆盖半阶单步，但更广文献先行性仍开放。 |
| 解集形状怎样改变单调性–正则性补偿？ | [C426–C427](topics/dd2/target_geometry.md)：自由凸性不改善准确一步域，仿射正交性增加准确代价，有同参数完整线性锐例 | 可比较的几何候选，直接承接 DD；固定目标、逐边最优和共同轨道分别保量词。 |
| 一步最坏补偿怎样决定真正的最坏总路程？ | [C444](topics/dd2/dd1_recovery.md#dd1-critical-finite-termination) 临界最优常数、每尺度取等而两步终止；[C457](topics/dd2/angular_length_obstruction.md#dd2-angular-length-obstruction) 的距离投影障碍；新同步的 [C458–C461](topics/dd2/tail_envelopes.md#dd2-zero-defect-optimal-tail) 给零缺陷原模统一类的准确总尾，连续非减模由同一完整旋转达到，一般原模有完整图有限前缀逼近 | 可作有正反两面的动力学结构节：先核最坏边能否实际续接，再在明示原数据类求准确全尾。线性零缺陷校准为 (sqrt(1+L²)+L)t，是真实总路程的最优值；不是点误差，也不扩为任意 signed 数据。一般原则和该简单特例不自动有新颖性，具体原模最优定理仍须查新。 |
| 局部吸引零簇可否原样延拓为全局算子而不增加零点？ | [C233–C235](canonical/zero_preserving_completion.md)：连通管外、允许新 Hölder 常数时 Euler 完成门；RP² 及全局吸引的不同障碍 | 是比“存在回缩”更深入的拓扑候选，但依赖经典 Hopf / 度数机制，不能未比较即作新主贡献。C234 的完整局部模型也给 DD1：Z10–Z12 中线性真界常数可取 \(\ell=\lambda\rho^2/(1-\rho^2)\)，最近锚内积非负。保原常数完成另有独立义务。 |

误差容忍 C455 仍是可保留的计算后果，不因本表而撤销其正文资格；正文篇幅应在更广候选的同标准比较后决定。连续回缩本身降为经典工具/有条件结构推论，原稿及既有任务书在本轮未被擅自重排。

<a id="lit-alcantara-dd"></a>
## Alcantara Table 1、普通 RLEB 与 DD1/DD2

| 比较对象 | 核对结果 |
| --- | --- |
| [Alcantara v1](https://arxiv.org/html/2611.20523v1) Table 1、Definition 2.1(ii)、Proposition 4.2 | 相对半单调对受检图点量化，锚为指定子集 \(S^\star\) 的每个零点。PPPA 中可只检验值域受限图 \(A_{\mathcal R}\)，\(V\) 可为矩阵模，具体收敛定理有额外正性、松弛与恢复门。退化闭值域 \(P\) 有约化前向表示。 |
| 同文 Proposition 3.4 (11)–(14)、Remark 3.5 | 普通 PPA 记输入缺陷 \(\sigma\)、输出线性 EB 与步长之比 \(\rho\)。Remark 3.5 明写收缩因子 \(\rho\sqrt{(1+2\sigma)/(1+\rho^2)}\)，并要求 \(2\sigma\rho^2<1\)。Proposition 3.4 的步长估计在相同参数下为 \(\|x-y\|\le (1+\sqrt{1+4\sigma})d(x,S)/2\)，配合同文使用的输出 EB 即得 DD1 第一上界。正文比较的是可比的一步参数，并保留各定理的原量词。 |
| 同文 Theorems 4.10–4.12、Corollary 4.13 | 投影、原空间 shadow 与松弛后的原空间迭代各有自己的条件。4.13 中约化步长由几何距离级数控制，故约化轨道有限长。具有原空间 R 线性率的分支也由三角不等式得到原空间有限长。 |
| [Luke–Tam 正式版](https://doi.org/10.1287/moor.2025.0863) Theorem 2、Assumption 2 | 原文陈述的是局部普通 PPA 允许序列本身的 R 线性收敛。Alcantara Table 1 的投影／完整收敛栏不宜解读为 Luke–Tam 没有原迭代点率。原文同球覆盖另见本库 [C340](../CLAIMS.md#c340) 的数学审查。 |
| [Li–Mordukhovich 2012](https://web.maths.unsw.edu.au/~gyli/papers/lm-subreg12final.pdf) §7、Theorem 7.3(i) | 极大单调 PPA 对 Hölder 次正则的固定步长距离率已经成立。平方耗散与距离率经二倍块 Cauchy–Schwarz 推得 \(q>1/2\) 时有限长度，见[逐式推导](novelty/2026_10_09/gppa_source_priority_followup.md)。 |

**项目内的对齐。** 普通 RLEB 与 Alcantara 在线性、解锚定的普通 PPA 上重叠。写 \(v=(x-y)/\lambda\)，当 \(z\) 固定且用 \(\|x-z\|\) 计输入距离时，二次式 \(\lambda\langle v,y-z\rangle\ge-\sigma\|x-z\|^2\) 等价于

\[
\langle v,y-z\rangle\ge -\frac{\theta}{\lambda}\|y-z\|^2-\theta\lambda\|v\|^2,\qquad
\theta=\frac{\sigma}{1+2\sigma}.
\]

RLEB 对允许步只需一个最近输入锚，Alcantara 的矩阵 \(V\) 及退化 PPPA 理论有自己的更一般结构。RLEB 的 GPPA 推广也有独立核及物理提升假设。二次式的等价保留各自原量词与覆盖条件。

**严格比较。** [DD1 的分段门](novelty/DD1_PRIOR_ART_2026-11-20.md) 比 Remark 3.5 明写的能量门多出 \(0<\rho<1/2,\ 1/(2\rho^2)\le\sigma<(1-\rho)/\rho^2\)。这一区间的证明来自保留步长界，必要性属于 C285 的最近锚允许关系类。若另有更强的误差界或更强的图量词，应重新做同假设比较。[DD2 的幂次结果](canonical/dd2_power_defect_finite_length.md#dd2-power-defect) 给出另一个有限长度机制，其非单调实例在普通 PPA 的输入和输出均无线性次正则，实际距离亦无 R 线性率。这个实例分离的是线性收敛分支。公开优先性及退化 PPPA 的物理有限长度仍待核。


<a id="lit-gradient-feedback"></a>
## 梯度反馈插值与置零稳定性

- Azagra–Mudarra，[arXiv:1603.00241v3](https://arxiv.org/pdf/1603.00241v3#page=3)，Theorem 1.3、Proposition 2.1。任意 Hilbert 子集上的函数值与梯度数据满足凸光滑两点不等式时，可作凸 \(C^{1,1}\) 扩张。[Le Gruyer](https://doi.org/10.1007/s00039-009-0027-1) 给出一般最优一阶扩张。C361 消去目标集外一点的自由函数值，计算保 \(S\) 的归零代价。
- Dontchev–Gfrerer–Kruger–Outrata，[arXiv:1807.02198v2](https://arxiv.org/pdf/1807.02198v2)，§2、Theorem 3.2。扰动半径衡量加向量扰动后丧失度量次正则性，使用扰动后的逆纤维。C361 的对象是固定 \(S\) 外的新零点聚集，扰动必须为在 \(S\) 平坦的势的梯度。两个半径定义的失败事件不同。确切公开优先性未穷尽。
- Azagra–Mudarra，[一般凹模的一阶 Whitney 扩张](https://blogs.mat.ucm.es/dazagrar/wp-content/uploads/sites/85/2024/06/C1omega200526.pdf)，Definition 1.4、Theorem 1.5。对 Hilbert 空间任意非空子集，给定完整函数值与梯度，在 \((mg^{1,\omega})\) 条件下得梯度模预算的 \(6\) 倍上界。Azagra–Le Gruyer–Mudarra，[凸版本](https://carlosmu.folk.ntnu.no/FormulaeForC11Extension.pdf)，Definition 4.7、Proposition 4.10、Theorem 4.11，给出凸势的对偶代价与 \(8\) 倍上界。C362 另对函数值未知、梯度可从原图纤维选取的问题用闭链消元，再用原近端输出的尺度分离构造整条路径所需的势。这些推导的公开先行性待核定。

<a id="lit-feedback-linear-recovery"></a>
## 共同势在线性类中的内积恢复

Gillis–Sharma，[*On computing the distance to stability for matrices using linear dissipative Hamiltonian systems*](https://arxiv.org/abs/1611.00595)，作者公开的 Automatica 85 (2017) 稿 §2、Lemmas 2–3。谱在闭左半平面且虚轴半单的矩阵，恰有 \((J-R)Q\) 表示，其中 \(J\) 反对称、\(R\succeq0,Q\succ0\)。对本项目取 \(-A\)，对应某个等价内积下 \(A\) 单调。C370 的新核对对象是未知平坦势的全部分数原弦支付是否恰好刻画这一层，正文已给独立推导。经典矩阵表示不作原创主张。

<a id="lit-rleb-discrete-damping"></a>
## 旋转的隐式阻尼及欧氏功的可积性

- Ernst Hairer 与 Martin Hairer，[作者稿 *Numerical Methods for Ordinary Differential Equations*](https://www.hairer.org/papers/gni.pdf)，§3.2，图 3.1–3.2。原文展示隐式 Euler 对 Hamilton 系统、特别是谐振子的向内螺旋。这是 [C360](../CLAIMS.md#c360) 的离散旋转阻尼的经典先例。该出处未给 C360 中同时保留原非线性反射与完整真残差时的连续场自由度。
- Hansjörg Geiges，[作者稿 *Contact Geometry*](https://www.mi.uni-koeln.de/~geiges/contact05.pdf)，§2 开头及 Definition 2.1。原文写出一形式的 Frobenius 条件及接触形式定义。C360 的阻碍直接由 \(\alpha\wedge d\alpha\ne0\) 和精确形式闭合证明，因此不借用一般 Frobenius 充分性。

<a id="lit-novelty-development"></a>
## 理论发展复核：同算法正面恢复

2026-10-13 实读版本及逐项映射见 [C272–C274 审查](novelty/2026_10_13/README.md)。本接口补强下一接口：全 C1 的共同能量桥已关闭，不能再只写 C2/另有原目标 KL 时可用。未取得的早期原文仍只作追索线索。

<a id="lit-power-ppa-growth"></a>

| 固定一手版本 / 定位 | 实读事实 | 同对象映射；本库推导与限制 |
| --- | --- | --- |
| Oikonomidis–Bodard–Laude–Patrinos，[2312.12205v3](https://arxiv.org/html/2312.12205v3)，2025-10-01，DOI [10.48550/arXiv.2312.12205](https://doi.org/10.48550/arXiv.2312.12205)，§3.3 Thm3.6及证明 | proper-lsc 凸目标；精确 Algorithm1，平均参数1/误差0；非空紧极小集；全近邻域增长 `ψ−ψ*≥μd^ν`，`ν>1`；来源 prox 幂参数 `p>ν−1` 给上阶 `p/(ν−1)`。§3 独立于 ALM 强对偶 | [C272 NG14–16](canonical/normal_growth_flat_kernel.md#ngf-classical-full)整个 SPD 二次子类，精确普通 PPA，来源 `p=1,ν=1+1/m` 给物理 m 阶；[C274 (29)–(34)](canonical/mixed_power_kernel_structural.md#mixed-power-reduction)非零对偶层整个 SPD 子类，`p=1,ν=q*` 给 q−1 上阶。凸性/coercivity/完整输出/物理保阶分别核；不自行给精确系数，不导入一般非凸 C272 |
| Attouch–Bolte–Svaiter，[作者稿 MPA.pdf](https://bolte.perso.math.cnrs.fr/MPA.pdf)，2010-12-15/2011-07-21修订，36页；H1–H3、Thm2.9/2.12 | proper-lsc 能量；H1 二次充分下降、H2 输出限制次梯度步界、H3 聚点及值连续；聚点 KL 给有限长度及点收敛。不是只处理能量 argmin 子问题 | [C272 NG13](canonical/normal_growth_flat_kernel.md#ngf-classical-full)全 C1/全部驻点根用 `E=||u||²`，明确 a/b、KL1/2与非循环 H3；NG12 原目标合同也通过。C273 的 uniform H1 障碍与每轨道 eventual 合同分开。2010旧作者稿为另一个版本，不混用页码 |
| BBC 2003，[作者全文](https://pcombet.math.ncsu.edu/sicon2.pdf)，DOI [10.1137/S0363012902407120](https://doi.org/10.1137/S0363012902407120)，Cor3.25、Example4.6、Prop4.13、Thm4.14/Conditions4.3–4.4 | Legendre 核的凸 Bregman 完整近端、B-class 三点下降及有界聚点一致性收敛，无统一二次强凸核要求 | C273/C274 各自全输入点收敛逐项通过。原生 Gram 用固定解 Bregman coercivity/quartic一致性；混合幂核用 `D_h(0,x)=(p−1)h(x)`/紧集严格凸一致性。不是把核距离可和直接当物理长度；后者另由规范短预算证明 |
| Laude–Patrinos，[2312.09834v4](https://arxiv.org/abs/2312.09834v4)，2025-12-29，DOI [10.48550/arXiv.2312.09834](https://doi.org/10.48550/arXiv.2312.09834)，§2、Remark4.7、Prop4.8/Cor4.10 | 核坐标和各向异性 PPA；极大单调假设下算子增长幂与 prox 幂配对速率；Prop4.8明确归属 Luque1986 Thm3.1 特例 | 常数 SPD C272 有普通单调对偶算子、高阶集合距离 EB，亦可导入。一般非凸状态依赖变换算子未核单调，不外推。Luque原文尚未读取，不把这项归属写作原文已验收 |
| Hager–Zhang，[2007作者刊本](https://www.math.lsu.edu/~hozhang/papers/prox2.pdf)，DOI [10.1137/060666627](https://doi.org/10.1137/060666627)，Thm4.4/Eq4.30及C1/C2验收 | 局部 QG、局部凸解集、C2且 Hessian Lipschitz、自适应标量二次系数及能量/驻点误差双验收，给非孤立解集的快收敛 | 用作发展基线；算法不同，不伪称该文覆盖固定退化核/一般 C1 C272 |
| Ahookhosh–Iusem–Kabgani–Lara，[2505.20484v2](https://arxiv.org/html/2505.20484v2)，2026-07-29，DOI [10.48550/arXiv.2505.20484](https://doi.org/10.48550/arXiv.2505.20484)，HTML Thm34(d)=PDF Thm4.9(d) | uniform quasiconvex/coercive、中心距离幂 argmin 更新的增长配对速率 | 成熟机制参照；不是原点 Bregman 算法，有限输出不同已用代码反算；不能以阶相同偷换完整迭代 |
| Carlen–Lieb，[hep-th/9209053v1](https://arxiv.org/pdf/hep-th/9209053)，1992-09-15/刊本1993，Appendix Thm6/(A.5)；Ricard，[1407.8334v3](https://arxiv.org/html/1407.8334v3)，2014-11-05，主定理，DOI10.1007/s00013-014-0710-9 | Schatten 梯度/非交换 Mazur map 的幂模，包括秩亏处的通用1/3逆 | C273 通用立方逆不是新颖项；未自动给部分观测复合映射在固定解点的最优2/3。Ricard出版社端未取到，数学读取版本是 v3 |
| Gunasekar–Lee–Soudry–Srebro，[ICML2018一手正文](https://proceedings.mlr.press/v80/gunasekar18a/gunasekar18a.pdf)，Thm1 | 可实现线性观测、强凸势、显式镜像算法条件于收敛的 Bregman 投影选择 | 不直接套退化隐式算法；当前 C273/C274 的投影由对偶守恒与 KKT 自足重构。已知选择概念不应另算新机制 |
| Avrachenkov–Ejov–Filar，[2006正式全文](https://www.impan.pl/shop/en/publication/transaction/download/product/86491)，DOI [10.4064/bc71-0-2](https://doi.org/10.4064/bc71-0-2)，§2 Eq4–6 | 其他四次程序的驻点 Puiseux 展开有1/3和2/3；Newton平衡为已知方法 | 不同模型不能否定 C273 精确结论的优先；但不能把 `D³∼t²` 当新分数幂机制 |

以上源定理是 paper fact；对偶/能量桥是本库推导；“贡献权重较低”等为[综合审稿判断](../发表成果整理/本轮重构/理论发展与真实新颖性核查_2026-10-13.md)。三者不能互相偷换。没有穷尽优先权认证。

<a id="lit-structural-verification"></a>
## LIT-STRUCTURAL-VERIFICATION · 原始模型验证与精确经典重叠

本接口服务 C272–C274；只登记实际读取的指定原文段和逐对象判断，不判公开首创。

| 固定一手版本 / DOI / 实读定位 | Paper fact | 本轮对象映射与限域 |
| --- | --- | --- |
| Bauschke–Borwein–Combettes 2003，DOI [10.1137/S0363012902407120](https://doi.org/10.1137/S0363012902407120)，[作者版](https://pcombet.math.ncsu.edu/sicon2.pdf)，Prop3.22、Cor3.25，PDF索引12–14；Thm4.14索引22 | bounded-below lsc convex目标、reflexive空间、Legendre核及域相交给Bregmanprox的singlevalued/B-class；收敛仍核有界性和指定cluster条件 | C274及C273均属convexBregman，不能因无Lipschitzinverse或无强凸核称框架失效。C272一般非凸完整驻点关系不与其convexprox对象等同；仍需承认直接/ABS正面 |
| Rebjock–Boumal [2303.00096v2](https://arxiv.org/html/2303.00096v2)，DOI [10.48550/arXiv.2303.00096](https://doi.org/10.48550/arXiv.2303.00096)，Prop2.8、Cor2.11/2.17 | C2下局部Morse–Bott、EB、QG、PL的准确等价与常数损失；MB给PL | C272的C2子类完整S为affine且normalHessian≥mu，EB/KL几何不是本轮创新；这些定理不自行供应平坦核全驻点root定位与物理m阶 |
| Attouch–Bolte–Svaiter [2010作者报告](https://optimization-online.org/wp-content/uploads/2010/12/2864.pdf)，印页8 H1–H3、印页12 Thm2.9；与本页既有[接口](#lit-smooth-kl-obstruction)同版 | proper-lsc、H1/H2/H3和cluster处KL给收敛有限长度 | C272另有适用KL时，原始root定位加局部二次目标上界可供应H1，locLip核/驻点方程给H2。C273统一邻域H1失败，却每条轨道eventual常数成立；不能把两种量词混成整个ABS失效 |
| Azizian–Iutzeler–Malick–Mertikopoulos [2211.08043v3](https://arxiv.org/pdf/2211.08043v3)，DOI [10.48550/arXiv.2211.08043](https://doi.org/10.48550/arXiv.2211.08043)，§2.2 PDF索引3、Thm1索引8 | Bregmanregularizer在compactsets有positive局部强凸模；Thm1还核Assumptions1–3及步长门 | C272的flatnormal核不满足该正模，且零集非孤立；仅这个指定定理不能直接用。不声称整篇BPM研究或其它理论不处理kernelrate |
| Ahookhosh–Themelis–Patrinos [1905.11904作者版](https://arxiv.org/pdf/1905.11904)，DOI [10.48550/arXiv.1905.11904](https://doi.org/10.48550/arXiv.1905.11904)，实读Thm5.12 PDF索引22 | Bella超线性结果另需AssumptionsI/II、hC2且HessianPD等；算法含方向/line-search | C272/C274退化核失败指定PD前件，算法也不同；不能写全框架排除。此URL版本未冻结v号，不导入其整条定理，只记录显示的前件 |
| Kakutani 1941，DOI [10.1215/S0012-7094-41-00838-4](https://doi.org/10.1215/S0012-7094-41-00838-4)，[原文副本](https://www.math.ucdavis.edu/~deloera/TEACHING/READINGSEMINAR/PAPERS/kakutanioriginal.pdf)，Thm1与p458 Corollary | compactconvex Euclidean域上usc非空闭凸值对应有fixedpoint | 反馈候选在correctionvariables/productdomain调用，逐项核值凸性；不把非线性resolvent作用后的stateonly值自动当凸。该候选不注册为本轮主Claim |

前三条对象的收敛和新定量结论均由规范正文独立证明，不依赖这张比较表补承重步骤。较大范围的优先检索和原生应用文献映射仍未完成。

<a id="lit-novelty-2026"></a>
## 团队首创性查证的补充先行接口

本表只登记本次团队实际读取的一手陈述及其范围；[综合判断](novelty/2026_10_09/README.md)与[各分工阅读回执](novelty/2026_10_09/README.md#nov-evidence)区分 paper fact、独立推导、未读全文和优先性义务。不是整篇外部论文的验收。

| 一级来源与实读定位 | 可使用事实及必要门 |
| --- | --- |
| [Lauster–Luke 2021](https://link.springer.com/article/10.1186/s13663-021-00698-0)，D13/D15、T16、L17及证明 | 非目标函数的gauge固定点收敛已有；证明中的可和步界直接蕴含有限长度，不能因未另立length theorem忽略 |
| [Luke–Tam 2025正式版](https://doi.org/10.1287/moor.2025.0863)，P3、L1/L2、T2；[LTT v2](https://arxiv.org/html/1605.05725v2)，D2.3/P2.4/T2.18 | 线性反射到almost-firm/submonotone及完整原图真残差到步EB的接口已存在。v2 ε<1与整邻管AA门独立；[C218](canonical/gppa_almost_averaged_bridge.md)给精确代换和非calm障碍 |
| [Le–Mordukhovich–Théra 2606.01536v2](https://arxiv.org/html/2606.01536v2)，2026-09-08，§3 T3完整陈述/证明 | 普通极大单调、Id核、原点R-continuity下持续Tikhonov误差管δ(1+1/(λε))+ρ(εa)。本次未取得v1定理，不倒推同式至June；[C220](canonical/gppa_regularized_inverse_branch.md)是明确逆核组合 |
| [Le 2311.13096v1](https://arxiv.org/pdf/2311.13096)，T1、Eq12–17 | 普通极大单调Tikhonov零点范数及真实固定原值上的ρ(εa)偏移；不自动覆盖任意非单射warped核 |
| [Fraser 1905.07563v1](https://arxiv.org/pdf/1905.07563)，T2.3/§3 | 射线r exp(i/r)锐半阶已有；其curve→interval inverse与平面反向twist不同，不自动给完整GPPA编码/离散共振 |
| [Chrontsios-Garitsis–Vellis 2502.18788v3](https://arxiv.org/html/2502.18788v3)，T1.1/P2.1/T3.1 | 连续arc的s-variation及整圈半径求和条件；连续弧无限长不授予指定离散采样无限长 |
| [Levy–Rice 1983](https://dml.cz/bitstream/handle/10338.dmlcz/106224/CommentatMathUnivCarol_024-1983-2_6.pdf)，L4 p258、T3 p260、Cor2 p261；[Ajiev 2014 II](https://emj.enu.kz/index.php/main/article/download/569/371/908)，L10.1 p29 | Hölder/uniformly continuous映射的Lipschitz一致逼近已有；幂模网特化加Cayley直接推出同一个原输入/输出有限误差强单调影子，常数较粗 |
| [Ciosmak 2402.14699v2](https://arxiv.org/pdf/2402.14699v2)，T1.2 pp2–3/T1.3 pp4–5；[2607.17672v1](https://arxiv.org/pdf/2607.17672)，T1.1 pp2–3 | barycentric参照门下保距扩张；2026必要性补全。合格零参照退回Kirszbraun，加指定lift直接给C03 cross，不可用raw Hölder参照失败声称排全部导入 |
| [Goebel 2016](https://www.cs.ubbcluj.ro/journal/studia-mathematica/journal/article/view/159/pdf)，Claim1 pp431–432 | 闭有界凸Q中的任意非空闭K有(1+η)-Lipschitz自映射、Fix恰K；投影后预算(1+η)^γD^(1−γ)，覆盖C04严格余量。精确边界不能由一致极限自动推出 |

Wang–Li–Ng 2023 DOI [10.1137/22M152147X](https://epubs.siam.org/doi/10.1137/22M152147X)、Zaslavski2010 DOI [10.1137/090766930](https://epubs.siam.org/doi/10.1137/090766930)仅取得官方摘要；这里只登记线索和获取边界，不作具体定理导入。核心LM2012/LMZ2024、KL/variation的详细实读条件见分报告。所有全球首创判断仍开放。

本页只把已经读到原文的**确切语句**与本项目的解释分开记录。文献事实不证明项目稿件中的其他前提，也不判定新颖性。后续新增文献时给版本、页码、原定理假设和逐项对象映射。

<a id="lit-august-gppa-nfb"></a>
## LIT-AUGUST-GPPA-NFB · 固定v1逐结果比较

| 一手版本及实读位置 | Paper fact | 本库推导与明确限域 |
| --- | --- | --- |
| Le–Mordukhovich–Théra，[2608.01584v1](https://arxiv.org/abs/2608.01584v1)，首发2026-08-03；Def1/3/4/5/6、T1 p6、T2 pp7–8、Lemma3 pp8–9、T4 pp9–11 | T2允许非线性非单射kernel、完整all-pairs adaptive强门与warped coverage，给核率；逆像R-Lipschitz另给集合距离率。T4换到F+εv、均匀不消失误差δ=ε²，给原零集的双极限邻近界 | [逐篇报告](comparisons/2026_08_gppa_nfb/gppa_review.md) 重构T2及T4小技术门修补；C199保同原图普通选择并输送物理率，C200为ASM完整图障碍，C204另加强到无正则性配对单调；C205–C207保零集子关系可导入指定cap/超线性/log原尾。完整图障碍不能当收敛不可导入；任意lift和一般统一涵盖仍未核。 |
| Pesquet–Roldán，[2608.22687v1](https://arxiv.org/abs/2608.22687v1)，首发2026-08-24；§3 p6–17、§4 p17–29、§5 p29–31相关定义、定理及证明 | Assumption3.1含全域cocoercive前向、solution-anchored comonotone、固定正定metric、满域单值warped inverse、总图闭与kernel/步长门。T3.10(i)弱收敛，(ii)正μ锚给唯一物理解及范数R-linear；T4.10为标准product归约 | [逐篇报告](comparisons/2026_08_gppa_nfb/nfb_review.md) 明列每个门；C201任意同空间拆分的必要原图二次锚，C203标准full-graph lift压缩，C202真实非单调算法重合。有限维weak=strong；物理几何点尾自动有限长。 |

[版本、附件、基线与哈希](comparisons/2026_08_gppa_nfb/BASELINE.md) 和 [综合定位](comparisons/2026_08_gppa_nfb/COMPARISON.md#positioning) 将paper fact、本库推导、有限计算及新颖性分开。任意kernel/拆分量词靠正文证明，不靠有限PASS。两篇收敛框架未给本库结构线同身份定理，不据此认证C03/C04/C18/C19/C20全球首创。

<a id="lit-refresh-2026-10-08"></a>
## LIT-REFRESH-2026-10-08 · 近期非单调近端、误差界与扩张比较

[定向刷新与逐项适用门](literature_refresh_2026_10_08.md#lr-scope) 固定 2026-10-08 截止、8–10 月主窗口及 7 月补查。核 GPPA v1 的 Theorems 2/4、NFB v1 的 Assumption 3.1 / Theorem 3.10、Spingarn 2025 v1 的局部 PPPA 接口及 2026-08-27 刊本日期、10/06 KKT v1 的指定推论、Ciosmak 7 月扩张的核心定理；9 月纤维稿仅核陈述，ORL HVP-EB 仅核出版社摘要 / 预览。

本库直接给 [C197 核坐标与物理点收敛边界](literature_refresh_2026_10_08.md#lr-gppa-physical)、[C198 Hölder参照与保距扩张门边界](literature_refresh_2026_10_08.md#lr-holder-reference)，另定位 GPPA v1 Example 1 的负内积。C193 只用于同一原图完整邻域的固定二次锚接口比较。新增外部比较义务，不升级外部全篇证明或项目新颖性；没有由此关闭总体规模、复合秩亏或全库来源覆盖门。

<a id="lit-selection-interfaces"></a>
## LIT-SELECTION-INTERFACES · 本轮固定版本与逐陈述定位

核验日期为 2026-10-05。完整对象边界和直接证书在
[选择文献接口](canonical/selection_literature_boundaries.md)；历史“已读全文”是独立的访问报告。

| 代号 | 实读的一手版本、编号与印页 | 当前准入边界 |
| --- | --- | --- |
| LTTQ | Luke–Thao–Tam, *Quantitative convergence analysis of iterated expansive, set-valued mappings*：[arXiv1605.05725v2](https://arxiv.org/abs/1605.05725v2)，实读PDF40页；2.15 pp.11–12、2.18 pp.14–15、2.19 pp.15–16；[正式PDF](https://pubsonline.informs.org/doi/epdf/10.1287/moor.2017.0898)，MOR43(4)(2018)1143–1176，分别2.1 pp.1152–1153、2.2 p.1155、2.3 p.1156 | 指定三条逐陈述跨号已核；固定锚和环域量词不替代全对 Hölder。非整篇逐字等同 |
| LTTP | Luke–Thao–Tam, *Implicit Error Bounds for Picard Iterations on Hilbert Spaces*：[Springer书目](https://link.springer.com/article/10.1007/s10013-018-0279-x)，VJM46(2018)243–258；[Nguyen H. Thao作者上传全文](https://www.researchgate.net/publication/323317906_Implicit_Error_Bounds_for_Picard_Iterations_on_Hilbert_Spaces)，2018-02-22公开上传、同DOI；Th1在线321–334、Th2 394–415、Remark1 455–522、Th4 902–917、Prop3 1188–1197行 | 作者 typeset全文已读；提取稿无正式印页，保留issue页码/版本对应门。Th4无非扩张前提，仅EB；一般φ率不升级独立证明 |
| LMZ | Li–Mordukhovich–Zhu, *Generalized Metric Subregularity with Applications to High-Order Regularized Newton Methods*：[v1](https://arxiv.org/abs/2406.13207v1)，实读33页PDF首页v1；BA p.7、4.3 pp.8–9、4.4 p.10、4.5/4.6 p.11；[正式DOI](https://pubsonline.informs.org/doi/10.1287/moor.2024.0570)于2026-04-07上线、Articles in Advance | v1指定内容门已闭，刊本编号/条件对应未闭。4.4确为实际点误差；4.6惩罚系数与标准步长互为倒数 |

**LMZ 版本核对（2026-11-17）。** INFORMS 正式页面确认作者、题名、DOI、接收日 2026-03-02 和在线发表日 2026-04-07，并给出正式摘要、关键词及 PDF 入口：[正式页面](https://pubsonline.informs.org/doi/abs/10.1287/moor.2024.0570)。当前环境对 PDF 入口返回摘要/访问 HTML，未取得可逐页读取的刊本全文；因此不把 v1 的定理编号或公式未经核对地归给刊本。可逐条重构的精确数学版本是 arXiv:2406.13207v1（33 页、首页标注 2024-06-19）：Definition 3.1 p.4；Theorem 4.3 pp.8–9；Theorem 4.4 p.10；Theorem 5.1 pp.12–13。正式版与预印本的**已知差异**目前只包括版本身份和页码/出版状态；公式级、假设级差异保持未定，不作推断。项目中的 C309/C311 只把 v1 作为已读来源，把正式版作为元数据与摘要事实。
| LP22 | Lee–Pham, *Openness, Hölder Metric Regularity, and Hölder Continuity Properties of Semialgebraic Set-Valued Maps*：[v2](https://arxiv.org/abs/2004.02188v2)，实读23页PDF首页v2；Def2.1 pp.5–6、Lem2.2 p.7、Th3.1 pp.12–14、Cor3.1 p.14、Prop3.1 pp.14–15；[正式DOI](https://epubs.siam.org/doi/10.1137/20M1331901)，SIOPT32(1)(2022)56–74 | 刊本书目已核，刊本逐条对应未闭。闭半代数图紧集EB不要求有限纤维；多值continuity按原文开逆像定义 |
| B93 | W.-J. Beyn, *On smoothness and invariance properties of the Gauss–Newton method*，NFAO14(5–6)(1993)503–514：[原刊扫描](https://scispace.com/pdf/on-smoothness-and-invariance-properties-of-the-gauss-newton-1ufiov541u.pdf)，[机构入口](https://pub.uni-bielefeld.de/download/1784250/2314357/OCT3780.pdf)当前防机器人；Th2.1/(2.1) p.505、Th2.2 p.507、Th3.1 pp.507–509 | 原刊数学接口已读；\(F\in C^k,G\in C^{k-1}\)只给极限\(C^{k-1}\)。共同尾须局部收小，不能授全流形常数 |
| P16 | P. Pasteczka, *Iterated quasi-arithmetic mean-type mappings*：[arXiv1412.2997v1](https://arxiv.org/abs/1412.2997v1)，实读13页；函数类p.3、Th1–2 p.4、Th3 p.5、§3.2 pp.6–7、Lem4.3–4.4 p.11；登记的刊本为Colloq.Math.144(2)(2016)215–228，DOI10.4064/cm6479-2-2016 | 指定v1内容已核；精确Th2/Th3分母式被C158独立解析证书阻断，安全共同双指数尾由SL3直接证明重建；刊本Th3.3精确式同受解析阻断，详见下方补核 |
| CHH | Chen–He–Huang, *Retractions by Alternating Projections*：[明确v2全文](https://arxiv.org/html/2605.17384v2)，PDF63页；Ass1 p.5、Ass2 p.14、Ass3 pp.20–21、Prop2 pp.19–20、Lem4.9 p.27、Th2 p.28、Th3 p.33 | 安全接口为紧局部切束域上的C1/C2；高p全C^{p−1}不能从指定证明补足，二阶回缩不是点误差Q2 |
| KR | Kvalheim–Revzen, *Reverse-engineering invariant manifolds with asymptotic phase*：[v1](https://arxiv.org/abs/1608.08442v1)，实读29页官方PDF；Prop1 pp.4–5/AppendixF p.25、§3.2.2 p.6、Prop6 pp.8–9、Prop8 pp.10–11、Th2 p.11/AppendixG p.28 | 相位对象及预设光滑相位已核；k1/k3支配阈值与L身份仍有具体未闭门，不能当成已证数值预算 |

arXiv未带版本PDF只在实际首页和登记页同时锁定版本后使用。
LMZ/LP22官方全文入口当前返回摘要/访问选项；不把摘要当成刊本定理。
上述有限陈述比较不认证“全球没有同类先例”。

**P16 刊本补核。** [IM PAN官方14页全文](https://www.impan.pl/shop/publication/transaction/download/product/91474)
为上述DOI，印刷215–228，线上2016-03-16。函数类p.218；
v1 Th1→刊本Th3.2、Th2→Th3.3均p.219，Lem4.3/4.4在p.224/p.225，
AGM→§5 pp.226–227。正式Th3.3保留同一分母精确式，C158的非恒定合法输入证书仍适用。
正式证明p.226更换代换链，不能沿用v1的特定证明批评；v1 Th3表示应用仍按v1引用。

<a id="lit-cox-1984"></a>
## LIT-COX-1984 · 正实数AGM积分接口

David A. Cox, *The Arithmetic-Geometric Mean of Gauss*，L’Enseignement Mathématique30(1984)275–330，
DOI10.5169/seals-53831。[官方§1分章PDF](https://www.e-periodica.ch/cntmng?bot=1&pid=ens-001%3A1984%3A30%3A%3A89)
由官方验证页公开的crawler链接取得，9数字化页（元数据页加原刊276–283）；
Th1.1 p.278及证明已读，条件 \(a\ge b>0\)、正平方根。
同一正实数AGM的椭圆积分身份已核；闭象限/零轴与坏模仍由C146–C148自证，
不把原定理外推至 \(b=0\)，不声称全56页逐命题审结。

<a id="lit-phase-candidates"></a>
## LIT-PHASE-CANDIDATES · 周期相位入口与当前访问范围

Chicone–Liu, *Asymptotic phase revisited*，JDE204(1)(2004)227–246，
DOI10.1016/j.jde.2004.03.011。[Missouri作者目录](https://math.missouri.edu/people/emeritus/chicone)
列Revised12/23/03；[作者公开上传原作](https://www.academia.edu/8166140/Asymptotic_phase_revisited)
为2003-12-23、22页手稿，定义p.2、Th2.5 p.5、Th2.8 p.10、Th3.1 p.14、
Ex1 p.18、Prop3.6 p.19已读。对象是随周期轨道运动的相位，不是静止点极限。
刊本逐号对应仍未闭；Th2.8声明C2却使用三阶大O Taylor余项的证明步骤，
须刊本或独立证明另闭，不判定理错误。

Battelli–Palmer, *Smoothness of Asymptotic Phase Revisited*：
[作者机构条目](https://iris.univpm.it/handle/11566/64420)列ANS11(4)(2011)837–851，
摘要指hyperbolic periodic solution稳定流形上的相位，文件栏明确无关联文件。
正式/作者全文及定理号、精确正则条件未取得；只授书目/摘要身份，不从摘要补定理。
这两个入口不能机械移成SS静态选择映射，更不构成全球阴性优先权证明。

<a id="lit-bwy-2012"></a>
## LIT-BWY-2012 · 三种图例的来源及版本编号

**Paper fact / 本次原文核验。** H. H. Bauschke, X. Wang, L. Yao,
*Rectangularity and paramonotonicity of maximally monotone operators*，
[arXiv:1201.4220v1](https://arxiv.org/abs/1201.4220v1)，
[v1 PDF](https://arxiv.org/pdf/1201.4220v1)。核对的是该 v1；
[作者站 074.pdf](https://bauschke.ca/publications) 所链接的 22 页稿有不同编号：

| v1 的精确位置 | 已核内容 | 作者站稿的对应编号 |
| --- | --- | --- |
| p.9，Proposition 3.4 / Example 3.5 | 平面斜旋转加单位球法锥：极大单调、rectangular、非 paramonotone | Proposition 3.6 / Example 3.7 |
| p.14，Proposition 5.1 | 连续、线性、单调 \(A:X\to X^*\) 的 rectangularity 等价于存在正 cocoercivity 系数；实 Hilbert 情形另有等价项 | Proposition 5.2 |
| pp.15–16，Example 5.3 | \(L^2[0,1]\) 的 Volterra 及其伴随均非 rectangular、非 paramonotone | Example 5.4 |
| pp.16–17，Proposition 5.4 / Example 5.5 | \(\ell^2\) 上对角 \(1/n\) 与成对斜旋转的**和**：严格且极大单调、paramonotone、非 rectangular | Example 5.7 |

Prop5.4 的一般构造另要求反身空间、连续线性单调 A/B、A paramonotone 且值域稠密真、B 双射且 skew；本项目不把这些前提删除。

**项目身份。** 分别对应 GX-058、GX-060/061、GX-059；这些例卡的结论已有
直接规范证明。Proposition 5.1 不是非线性、多值或受限图的无条件接口。
此核验关闭列出的原文归属和编号，不认证例卡后来增加的锐 RL、残差或路径结果，
也不判定本项目新颖性。不能把作者站稿编号直接拼到 v1 引用上。
最后一行作者稿的跨号只核 Example 5.7，不宣称一般 Proposition 5.4 的作者稿对应号已核。

<a id="lit-voisei-2024"></a>
## LIT-VOISEI-2024 · 旋转的有限循环阶

**Paper fact。** M. D. Voisei, *General monotonicity*，
[arXiv:2411.04212v2](https://arxiv.org/abs/2411.04212v2)，
[v2 PDF](https://arxiv.org/pdf/2411.04212v2)，当前入口已核为 2024-11-18 的 v2。
印刷页 31，Example 43 (Rotation)：全域平面旋转 \(R_\theta\)，
\(-\pi\le\theta\le\pi\)，对每个整数 \(n\ge2\)，
\(n\)-monotone（并为该类极大）当且仅当 \(|\theta|\le\pi/n\)；
全循环单调当且仅当 \(\theta=0\)。v1 的同号例不是同一定位，须带版本引用。

**项目身份。** [C123](topics/examples/planar_rotation_family.md#pr-cyclic)
在规范页以循环二次型独立证明相同阈值。此文献事实不认证该页的完整 Minty
奇点、RL 常数、MR 或任何总体类大小结论。

<a id="lit-lei-he-2020"></a>
## LIT-LEI-HE-2020 · VI 伪单调与拟单调的严格前件

**Paper fact。** Ming Lei, Yiran He,
*A hybrid projection-proximal point algorithm for solving nonmonotone variational inequality problems*，
[作者提交的 Optimization Online PDF](https://optimization-online.org/wp-content/uploads/2020/02/7602.pdf)，
印刷页 3，Definitions 2.2–2.3：有限维单值 \(F\) 在 \(C\) 上，对所有
\(x,y\in C\)，pseudo 的符号前件为非负，quasi 的前件为严格正，
后件均为 \(\langle F(y),y-x\rangle\ge0\)。同页给
\(F(x)=x^2,C=[-1,1]\) 的 quasi 非 pseudo 例。

**项目身份。** [PD-GEOMETRY](canonical/parameter_dictionary.md#pd-geometry)
冻结所用的 VI 类型；GX-064 的正值函数和 GX-065 的平方例须用各自直接证明。
这里没有导入该文算法收敛定理，也不把 VI 条件换成弱序列或多值版本。

<a id="lit-lt-2025"></a>
## LIT-LT-2025 · 非负 LT violation 的准确对象

**Paper fact。** D. Russell Luke, Matthew K. Tam,
*Generalized Monotonicity and the Proximal Point Algorithm*，
[出版社完整正文](https://pubsonline.informs.org/doi/10.1287/moor.2025.0863)，
§3 Definition 2 / (10)：在 \(U\times W\) 的全部图点对上，\(\tau\ge0\)
且 \(\langle\Delta u,\Delta v\rangle\ge-\tau\|\Delta u+\Delta v\|^2\)。
文献的这一显示式步长为 1；固定 \(\lambda\) 的项目式用于关系 \(\lambda F\)，
不是不声明变换就移动步长。

**项目推导。** [PD-TIED](canonical/parameter_dictionary.md#pd-tied) 的平方恒等式
在同一图给 \(L^2=1+4\tau\) 的参数转换；若锐反射模小于 1，最小**非负**
violation 为 0。这个直接代数结论与文献 Proposition 4 自带的
\(\tau<1/2\) 范围分别记录，不把该命题的原范围偷偷放宽。
§3 和参考文献 [38] 本身只给 Spingarn 的二手定位；本次另取得
[1980完整作者稿及1981作者报告](canonical/spingarn_author_definitions.md#sp-versions)，
已核一阶定义与极大性对象。两正式刊本正文仍受访问门阻挡，不能混称相同版本。

本次进一步核正式版 Proposition1 p.3、Proposition4 p.5、Example2 p.8、
Lemma2 pp.9–10、Assumption2 p.10、Theorem2 pp.10–11。
指定印刷事实及有效导入的四项边界在
[SL-LT](canonical/selection_literature_boundaries.md#sl-lt)；其中收敛定理的导入仍有具体待证门，
不因正文可读就授予完整算法认证。

**独立反证（C340，2026-11-18）。** 正式 p.10 的 Theorem 2 使用同一个欧氏球同时作全部初值域与可选根域。[完整线性图反例](topics/common_structure/lt_ball_localization_obstruction.md#lt-ball-counterexample)逐项满足 Assumption 2、\(\tau=1/16\)、\(K=2/\sqrt5\)、\(\lambda=1\) 及严格参数门，却使每个球内都有唯一根离球的初值。这是项目内对原印刷局部化子结论的反证；原图结构事实不变，实际轨道仍收敛，公开勘误状态未核。

<a id="lit-hoffman-1952"></a>
## LIT-HOFFMAN-1952 · 固定线性系统的一致右端误差界

**Paper fact.** A. J. Hoffman, “On Approximate Solutions of Systems of Linear Inequalities,” *Journal of Research of the National Bureau of Standards* **49** (1952), 263–265, [NIST 原文](https://nvlpubs.nist.gov/nistpubs/jres/049/4/V49.N04.A05.pdf), DOI [10.6028/jres.049.027](https://doi.org/10.6028/jres.049.027)。印刷页 263，§2 主定理：对**有解**的有限线性不等式系统与允许的正齐次距离量尺，存在误差界常数，使到可行集的距离受违反量控制。证明在页 263–264 通过有限活动行子集取常数；因此固定左端矩阵时可在所有**有解的**右端间选取同一常数。等式可写成两侧不等式，在有限维用所需的 \(\ell^1\) 范数。

**Project mapping / scope.** [FS-HOFFMAN](topics/random_markov/finite_state_certificate.md#fs-hoffman) 的零面系统只在 \(Z_k\ne\varnothing\) 时调用；空零面以紧性和正成本下界替代。[FS-REGULARITY](topics/random_markov/finite_state_certificate.md#fs-regularity) 对每个目标边缘 \(b'\) 的最优计划集 \(\mathsf S(b')\) 非空，且所有系统的左端矩阵相同，右端 \((b',w(b'))\) 变动。该文不证明有限状态模型的最优耦合表示、锐常数、分片仿射结构或跨模型统一模，这些是项目内另行推导。

<a id="lit-alm-2021"></a>
## LIT-ALM-2021 · Hilbert 间同常数 Lipschitz 扩张

**Paper fact.** D. Azagra, E. Le Gruyer, C. Mudarra, “Kirszbraun’s Theorem via an Explicit Formula,” *Canadian Mathematical Bulletin* **64** (2021), 142–153, [出版社正式 PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/15797B44C630B0E2A4BB12547759929D/S0008439520000314a.pdf/kirszbrauns_theorem_via_an_explicit_formula.pdf), DOI [10.4153/S0008439520000314](https://doi.org/10.4153/S0008439520000314)。印刷页 144 **Theorem 1.2**：任意两个 Hilbert 空间 `X,Y`、任意子集 `E⊂X`、Lipschitz `G:E→Y`，可扩张为 `X→Y` 且保持 Lipschitz 常数。论文给出一个显式公式；本项目只导入存在与同常数性质，不使用该公式的额外正则性。历史稿其他位置若按预印本的编号引 “Theorem 2”，不可直接当正式出版版 Theorem 2；此处以正式页码与 Theorem 1.2 为准。

**Project mapping (2026-10-01).** [HE-EXTENSION](canonical/holder_extension.md#he-extension) 先用 (HE2)–(HE4) 独立将 `H` 的 `γ` 雪花等距嵌入一个 Hilbert `E_γ`，再令源子集为 `J(D)⊂E_γ`、目标为原 Hilbert `H`、Lipschitz 常数为 `L`。因此 [H01](holder_structure.md#h01) 中同一 `λ,L,γ` 的 graph-maximal 完成可用这条**准确引文 + 独立嵌入**调用。此文不证明随机分支、局部图块 coverage、其他 topology/degree 引用或文献先行性。

<a id="lit-grn-2002"></a>
## LIT-GRN-2002 · Górniewicz–Rozpłoch-Nowakowska 的 morphism Lefschetz 定理

**Paper fact.** L. Górniewicz and D. Rozpłoch-Nowakowska, “The Lefschetz Fixed Point Theory for Morphisms in Topological Vector Spaces,” *Topological Methods in Nonlinear Analysis* **20** (2002), 315–333, [期刊原版 PDF](https://www.tmna.ncu.pl/static/files/v20n2-07.pdf), DOI [10.12775/TMNA.2002.039](https://doi.org/10.12775/TMNA.2002.039). 该文印刷页 327 的 Theorem 6.2：若 \(X\) 是 Klee-admissible 拓扑向量空间 \(E\) 中某个开集的 retract，且 \(\varphi\in M(X,X)\) 属于 \(CAC(X)\)，则其 Lefschetz 数有定义；若数不为零，\(\varphi\) 有固定点。印刷页 315–318 的 Definitions 1.1、2.1–2.3 及印刷 p.319 的 Theorem 2.4 把 morphism 表示为 \(X\xleftarrow{p}\Gamma\xrightarrow{q}X\)：\(p\) 是 perfect surjection 且每个纤维在**有理 Čech homology with compact carriers** 下 acyclic，\(q\) 连续。印刷页 320–322 的 Definition 2.6、3.1 与紧类包含关系 \(K(X)\subset CAC(X)\) 表明紧 morphism 足以满足 Theorem 6.2 的动力条件。此定理本身不要求 morphism 的输出纤维 acyclic。

**Vietoris–Begle 精确接口（2026-10-05）。** 同文 p.316 Theorem 1.2 明确保证 Definition 1.1 的 Vietoris 映射在带紧载体的有理 Čech 同调上诱导同构。紧纤维的上同调假设经原引 [15] Górniewicz 1976 I.§1 Theorem (1.1)（p.8）的自然对偶及 I.§3（p.12）的紧载体识别转为该同调条件；是同调等于上同调代数对偶的方向，不把无限维空间与双对偶识别。原始 PDF、页码及 C05-v2 每项图条件见[完整导入卡](audit/VIETORIS_IMPORT.md)。

**Interpretation / C05-v1 import check (2026-10-01).** 对 [9/25 候选稿 §8, Theorem 8.1](../history/sources/次单调论文研究/最新成果/2026_09_25_siopt_combined_candidate.pdf)，取 \(X=A\subset\mathbb R^n\)，\(\Gamma=\{(p,y):p\in A,y\in T(p)\}\)，\(p=\pi(p,y)\)，\(q=e_h(p,y)=y+\lambda h(y)\)。逐项门如下：

| 引文前提 | 稿件中对应的**额外假设或推导** |
| --- | --- |
| \(E\) Klee-admissible，\(X\) 为开集 retract | \(E=\mathbb R^n\)；\(A\) 是紧有限多面体，故是 Euclidean neighborhood retract。 |
| \(p\) Vietoris，\(q\) 连续 | \(A\) 紧、\(T\) 在邻域 usc、非空紧值，给紧图与 perfect surjection；\(T(p)\) 的有理 Čech acyclicity 给纤维条件。\(h\) 连续给 \(e_h\) 连续。注意原稿用 Čech **cohomology** 描述 acyclicity，需采用其对紧度量纤维的有理 homology 等价。 |
| \(q(\Gamma)\subset A\)，紧 morphism \(\subset CAC(A)\) | 原稿 (8.4) 的完整 shell/collar 和 (8.7) 保证每个 \(y\in T(p)\) 离 \(A^c\) 至少 \(m-\alpha\)；\(\sup_A\|h\|<(m-\alpha)/\lambda\) 故 \(e_h(\Gamma)\subset\operatorname{int}A\)。紧 \(\Gamma\) 的连续像紧，按原文 \(K(A)\subset CAC(A)\)。 |
| 非零 Lefschetz 数 | 原稿要求 \(b^*:H^j(B;\mathbb Q)\to H^j(A;\mathbb Q)\) 全阶满射，并用 \([p,y]\subset B\) 得 \(e^*=\pi^*\)；\(e_{th}\) 全在 \(A\) 中，同伦不改诱导映射。有限多面体上的有理同调与上同调维数有限，因此 \(\Lambda=\chi(A)\ne0\)。 |

**审查结论与边界。** 原引文确实适用于上述**紧 span**，不需要另证明非线性像 \(e_h(T(p))\) acyclic。这里关闭的是“[6, Theorem 6.2] 是否有 CAC/图/回缩适用门”这一个导入问题。原稿整条 C05-v1 仍是候选：有限观测不能证明整窗 (8.1)–(8.2)、\(T\) 的存在、usc 与 acyclicity，也没有逐行 referee 其余数值包络或核外部先行性。若换成非紧 \(A\)、放弃全部纤维 acyclicity、或只凭有限样本声称整窗条件，就不再是同一导入。稿件的 Čech cohomology/homology 等价是单独的标准拓扑事实，本次只在紧度量纤维范围使用，没有把它扩张到任意空间。 同一导入门在保留整窗与拓扑假设、仅改 q>0 的 [C05-v2](canonical/local_range_without_supercriticality.md#lr-theorem) 中亦适用；这项新版本不是该论文或 9/25 原稿的陈述。


<a id="lit-common-tail"></a>
## LIT-COMMON-TAIL · Lipschitz 前缀加共同尾的一手先例

**Paper facts。** Wiśnicki 的 [arXiv:1204.6464v2](https://arxiv.org/abs/1204.6464v2) 预印本 Lemma 1（PDF pp.2–3），对应 [正式 TMNA 43 (2014) 原文](https://www.tmna.ncu.pl/static/published/2014/v43n1-06.pdf) 印刷 p.91 Lemma 2.1：完备有界度量空间、k-Lipschitz 自映射、全初值共同几何增量，给 Hölder 极限；证明使用有限前缀加两条共同尾。[Pérez García–Fetter 2010 正式 PDF](https://journals.umcs.pl/a/article/download/3985/2887) 印刷 pp.38–40 Lemma 2.1，特别(c)，对连续T和p-Lipschitz辅助u、ST5全部点约束给uⁿ的极限回缩；p>1的幂指数是log(1/A)/(log p+log(1/A))，要求有限直径。

**项目接口。** [C149 的 ST1–6](canonical/selection_truncation_prior_tools.md#st-lipschitz) 独立写出量词、指数和辅助对象；本页无界版是本项目证明，非原引理删条件。已核引理未陈述指定 Hölder 单步的两种非幂包络；一般先行性及转引 BL00 Proposition 1.10 的原页仍未核。

<a id="lit-brent-1976"></a>
## LIT-BRENT-1976 · AGM 与椭圆积分的精确接口

**Paper fact。** Richard P. Brent, *Fast Multiple-Precision Evaluation of Elementary Functions*，Journal of the ACM 23 (1976), 242–251，[作者站原文](https://maths-people.anu.edu.au/~brent/pd/rpb034.pdf)，[DOI](https://doi.org/10.1145/321941.321944)。印刷 pp.245–246，(4.16)–(4.18)：a₀=1、b₀=cosφ>0的算术–几何平均递推极限为π/[2F(φ)]，其中F是原页第一类椭圆积分。

**项目接口。** [AGM13–14](topics/examples/arithmetic_geometric_mean.md#agm-selection) 取cosφ=ε并逐步估计积分得π/[2log(1/ε)]；积分渐近是项目推导。非任意 Hölder、非半代数及严格兼容障碍由递推自足证明；该积分系数是补充。Cox指定Th1.1原页已核，见[LIT-COX-1984](#lit-cox-1984)。

<a id="lit-bmw-2019"></a>
## LIT-BMW-2019 · 逆图编码的自然输入域

**Paper fact。** Bauschke–Moursi–Wang, *Generalized monotone operators and their averaged resolvents*，[arXiv:1902.09827v1](https://arxiv.org/abs/1902.09827v1)，[v1 PDF](https://arxiv.org/pdf/1902.09827v1)，2019-02-26，Fact 2.1，印刷 pp.3–4：非空D⊂H、单值T:D→H，A=T⁻¹−I给J_A=T，故自然输入域恰D。

**项目接口。** C146直接证明该关系身份。AGM的D输入在其本页记P，输出域记D，引用时重绑定；Fact2.1附带单调/firm等价条件不自动授给AGM。

<a id="lit-c11-m1-fixed"></a>
## C11/M1的固定比较范围

[逐来源范围](audit/C11_M1_SOURCE_SCOPES.md#cm-scope)及[16张一手卡](canonical/c11_m1_literature_interfaces.md)
给出版本、位置和必要门。原句宽paper-facts按专表收紧；不把旧“已查”标签当本次访问证明。
以下事实不授予新项目Claim或全球先行性结论。

| 固定文献组 | 本次核到的接口 | 保留门 |
| --- | --- | --- |
| BAP v1、WX v1、LPQ v4、LDZ v2、WANG v1、MA v1、LP 2024 | 分别核实际二阶目标、可识别流形EB、特殊二阶目标的假定EB/近端Newton、弱凸同level转换、uniformized level-set三条件、可行域增长及特殊目标KL+growth EB | \(\Theta_2\)、argmin、level set、特殊 \(X^*\) 不自动同一；ordinary \(\partial\) 真残差与prox residual不自动同一；完整原生数据验证及刊本/精确公式另核 |
| LW官方2026-02-11 | GE和resolvent residual的setup及假定Hölder EB | 各弱Jacobian速率定理的全部门尚未读完 |
| BLL正式2022、KLAN作者2019-04-28、FM指定PDF、LTT v2、DJL v1 | 分别核有限composition的共同Fix门、gauge迭代可和门、Fejér+modulus及额外gap终止门、连续paracontraction有限family、LTT有限violation/patch定理、DJL具体reflector patch与 \(\theta\) 迭代条件 | 原生M1/投影/RAAR的完整选择、实际前缀和目标身份另证；部分具体应用全文门仍未闭 |
| GAO、DTT v1、TT | 官方元数据/摘要主题，访问程度逐卡记录 | 定义、定理量词/方向、gauge、共同尾及精确非覆盖均deferred；不凭摘要写正文阴性 |

<a id="lit-selection-primary"></a>
## LIT-SELECTION-PRIMARY · LP22 / LMZ / P16 指定接口

[一手逐条卡](canonical/selection_primary_interfaces.md) 给准确版本与页码。LP22 arXiv2004.02188v2 Lemma2.2 为非零一元半代数函数的有理幂主项；正系数与正指数需应用中另有正性及趋零。Prop3.1/Th3.1/Cor3.1 是有限维闭半代数关系的存在性正则接口，不给指定图数值常数或严格兼容，也不证明无穷迭代极限半代数；SIAM书目已核，刊本文字/数学跨号未穷尽。

LMZ arXiv2406.13207v1 4.3 的有限长框架与 4.4 的实际点率分开。Example4.6 原初值1、目标 |t|^(3/2)+λ_L(t−t_k)²/2，其项目步长 h=1/λ_L；全实初值唯一完整近端到0及恒定选择由本库直接证明，不能归作原例量词。正式版差异仍未闭。

P16 v1 Theorems1–2对应正式版Theorems3.2–3.3；指定负起步公式在小非零直径有[解析反例 F44](../FAILED_ROUTES.md#f44)，原读取状态与数学验收分开。[C160](canonical/selection_quasi_arithmetic_boundary.md#qa-uniform-tail) 用非负N独立修复共同尾，并独立证明同域两初值Lipschitz界。v1 Theorem3的φ段不归给无对应段的刊本；既不授予任意粗糙M，也不关闭全篇版本差异及全球优先权。
<a id="lit-mt-category"></a>
## LIT-MT-CATEGORY · 类别转移的准确导入

Julien Melleray / Todor Tsankov，*Generic representations of abelian groups and extreme amenability*，[作者PDF](https://math.univ-lyon1.fr/~melleray/ext-amenability.pdf)，Appendix A、印刷p.25（PDF第25页）；2026-10-06核原页及证明。Proposition A.3给连续Polish映射的非空开像非第一纲判据；Theorem A.5还要求比较集合Baire可测，给母空间余稀与余稀参数下的纤维余稀等价。准确量词和项目逐项适用门见[规范接口](canonical/operator_space_construction_frontier.md#ocf-category-import)。

**边界**：外部定理不认证特定尾/反射模观测的保纲性。此核验不证明来源当年的访问行为，不等同于另一Melleray Theorem2.9版本核验，也不产生项目新颖性结论。

<a id="lit-oai-catalog-2026"></a>
## LIT-OAI-CATALOG-2026 · 外部目录与 PPA 的六个候选接口

**来源与实读范围。** 目录 *OpenAI Research Catalog*，2026-10-06，41页、372组结果、722稿件；本次扫描全目录并目读pp.35–36，另从公开仓库取得下面六份原稿及其TeX。固定外部仓库版本为 [`adc7f1241b42e322a6451854ab7e4b4c146bf78a`](https://github.com/openai/math/tree/adc7f1241b42e322a6451854ab7e4b4c146bf78a)，核验日期2026-10-07 UTC。目录与原稿分开：条目编号不是定理编号。

**证据层与后续接收范围。** 初筛基线为 `ac68013`，六项陈述定位由 `2a5030e` 固定。2026-10-07后续已完整读332的构建TeX，并在[C181](canonical/l1_markov_extension.md#lm-proof)独立重构其实数平稳链主结论；C182再与下方Mendel–Naor一手接口合取。其余五稿仍仅是 `source-report` / 待核工具；332的复数推论、Lean实际覆盖及全部稿件未升级。选定证明的接收不改变C02/C03/C04/C11/C179/C180身份，也不代表外部全部结果或全球先行性验收。

### 332 · ℓ¹ 的 metric Markov cotype 与目标扩张

- **Paper fact / exact identity**：[2026-10-05原稿](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Metric-Markov-Cotype-Two-of-l1-October-5-2026/l1-markov-cotype.pdf)，9页。Definition1.1/Theorem1.2 p.1声称：对每个有限可逆随机矩阵A、其可逆概率向量π、整数t≥1及每组xᵢ∈ℓ¹，存在yᵢ∈ℓ¹，使
  \[
  \sum_i\pi_i\|x_i-y_i\|_1^2+t\sum_{i,j}\pi_i a_{ij}\|y_i-y_j\|_1^2
  \le3024\sum_{i,j}\pi_i\left(\frac1t\sum_{s=1}^t A^s\right)_{ij}\|x_i-x_j\|_1^2.
  \]
  Corollary6.2 p.9声称：存在统一K<∞，对每个实Hilbert H、子集D⊂H和Lipschitz f:D→ℓ¹，存在扩张f̂:H→ℓ¹，Lip(f̂)≤K Lip(f)。p.2/§6明确区分允许自由选择yᵢ的metric条件和指定线性平均的更强条件。
- **Proof receipt / exact version**：完整读取同一固定提交下[build/main.tex](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Metric-Markov-Cotype-Two-of-l1-October-5-2026/build/main.tex)，648行，SHA256 `656a6f35bf6543ecf0cf2dbc38a83a7a05427592123a5eb817be24250e2e6953`。C181完整重构二元编码、四次余量108、停止鞅及几何/Cesàro比较28；仅用平稳πA=π，非可逆范围原Remark5.1已有。C182的Hilbert Hölder扩张、任意度量源γ≤1/2扩张、显式概率回缩及ℓ¹预算放宽完成均在[规范正文](canonical/l1_markov_extension.md)逐项证明；非原稿新颖性主张。
- **Boundaries**：常数为KL，不能证明原(λ,L,γ)图极大必满域。原平滑点不保证在数据子空间；概率值域可由本库显式2-Lipschitz回缩保持但另损常数，固定边缘/不变律不随之保持。metric Markov cotype不是同步OT残差Ψ、条件残差或law-step误差界。复数与形式化覆盖仍未核。

### 328 · 反身Banach中的不动点与非扩张回缩

- **Paper fact / exact identity**：[2026-09-24原稿](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Fixed-Points-of-Nonexpansive-Maps-in-Reflexive-Banach-Spaces-September-24-2026/paper.pdf)，19页。Theorem1.1 p.1声称：每个实反身Banach X、非空范数闭有界凸C⊂X、原范数下每个非扩张自映射T:C→C有不动点。Corollary1.2同页声称：任意两两交换的此类映射族有非空共同固定集，并存在C到该集的非扩张回缩；证明明确另导入Bruck定理。已读pp.1–3的陈述、推论及证明路线，未审其全部关键引理。
- **Interpretation**：与[C11的一致极限回缩](canonical/general_modulus_dynamics.md)有对象接点，可作为Banach推广的候选工具。Hilbert非扩张固定点存在已有经典接口，本稿的扩大范围是任意给定范数的反身Banach。
- **Boundary / independent check**：存在一个回缩不说明它等于lim Tⁿ，也不给真实残差EB、轨道有限长或RLEB兼容。T=−I在实Hilbert闭单位球上非扩张且FixT={0}，非零轨道为二周期；对应完整关系F=−2I/λ的J_{λF}=−I。这直接阻断“固定点存在⇒完整PPA点收敛”的替换。一般Hölder–RL图的T=(I+C)/2也未必非扩张；闭凸不变域另证。优先核原稿adaptive-anchor/tree/switching承重引理及Bruck适用门。

### 098 · doubling不能认证有限维双Lipschitz表示

- **Paper fact / exact identity**：[2026-09-25原稿](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/A-doubling-Hilbert-subset-with-no-finite-dimensional-bi-Lipschitz-embedding-September-25-2026/main.pdf)，13页。Theorem1 p.2声称存在ℓ²子集S，doubling常数≤76800，对每个有限目标维数和每个有限失真均无Euclidean双Lipschitz嵌入。§7 Corollary6 pp.10–12另声称：存在统一Λ，每个无限维实Banach B中都有一个紧Λ-doubling K_B，对全部有限维实赋范目标均无任何有限失真的双Lipschitz嵌入。已读pp.1–2及§7，不视为完整基础障碍证明验收。
- **Interpretation / scope**：可用于攻击把有限覆盖复杂度当作有限维坐标认证的路线，与[C04有限维必要性](canonical/finite_fiber_classification.md#ff-object)、[C20实际参数覆盖](canonical/finite_data_proxy.md)相关。doubling不是紧性，更不是有限维假设的替代。
- **Obligations**：先审原稿§2–5的核心构造与导数障碍。即使命题可靠，也不否定有限样本近似、允许失真随尺度变化的表示、雪花表示或特定RL图的额外结构；不自动给C04无限维纤维反例。

### 329 · 对偶化不保证统一覆盖熵常数

- **Paper fact / exact identity**：[2026-09-24原稿](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Counterexamples-to-the-duality-conjecture-for-metric-entropy-September-24-2026/main.pdf)，15页。Theorem1.1 p.1声称：对每个a,b≥1，存在维数n及原点对称凸体K⊂ℝⁿ，令L=[−1,1]ⁿ，有log N(K,L)>b log N(L° ,a⁻¹K°)。N为任意平移的覆盖数，凸体紧且内部非空，°为线性极体。已读pp.1–2及定理身份，未验收构造证明。
- **Interpretation / scope**：若以后以覆盖熵比较正反表示或认证类的复杂度，这是“维数统一常数不能凭对偶直觉给出”的待核障碍。它不是[RLEB–LT总体类别比较](canonical/operator_space_construction_frontier.md)的答案：极体不同于F⁻¹，覆盖数不同于Baire纲、孔隙性或prevalence，母空间和图编码仍另证。原稿还明确不声称固定维数反例。

### 327 / 324 · Banach几何与换表示的次级接口

- **327 paper fact**：[2026-09-23原稿](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Nontrivial-Markov-Type-Forces-Superreflexivity-September-23-2026/paper.pdf)，14页，Theorem1.1 p.1声称每个对至少一个p>1有Markov type p的实Banach空间均superreflexive，即可等价一致凸重赋范。Markov type量化全部有限平稳可逆链、全部链状态到空间的映射及全部整数时刻。已读pp.1–2；完整证明未审。**Interpretation**：是Banach随机几何的候选约束，不能由一个指定核的收缩或同步Ψ误差界得到该空间性质；等价范数也不保持本库的原常数或Hilbert平行四边形恒等式。
- **324 paper fact**：[2026-09-24原稿](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Lipschitz-Equivalent-Separable-Banach-Spaces-Need-Not-Be-Linearly-Isomorphic-September-24-2026/paper.pdf)，23页，Theorem1.1 p.1声称存在全局双Lipschitz等价而不线性同构的可分实Banach X,Y。已读pp.1–2的身份，未审完整构造。**Interpretation**：与[完整图共轭义务](canonical/operator_space_construction_frontier.md#ocf-specification)相邻，但具体共轭保EB、零集、尾界和单调性须独立认证；本结果不证明任意某个共轭破坏这些性质，也不替代保纲桥。

**当前决策。** 332已接成C181/C182的具体工具；328的非扩张前提不能由一般Hölder图补出，[C183](canonical/infinite_fiber_boundary.md#if-counterexample)甚至给单点零集但空纤维，另由Hilbert自足证明C184得到额外非扩张下的弱紧补救，未调用328的一般Banach定理。098/329在实际表示/量尺路线被采用时再审，327/324仍次级。筛查与接入范围没有直接关闭自然完整母空间中的总体比较，也没有替代C02-v2全部局部门；不证明全球无先例或722稿件均已审完。

<a id="lit-mn-extension"></a>
## LIT-MN-EXTENSION · metric Markov cotype到全域扩张

**Primary paper fact。** Manor Mendel and Assaf Naor, *Spectral calculus and Lipschitz extension for barycentric metric spaces*, 以下固定作者公开原稿版本；已读作者[53页公开原稿](https://web.math.princeton.edu/~naor/homepage%20files/cat0-extension.pdf) Theorem1.11（PDF p.8）、Corollary1.13（PDF p.10）及p.11的snowflake说明，核验2026-10-07。Theorem1.11对p,Γ≥1、Markov type p源、metric Markov cotype p且W_p-barycentric常数Γ目标，给任意子集映射到任意有限输入集的扩张，Lip≤cΓM_pN_p。Corollary1.13在目标为对偶Banach时给全源扩张e(X,Y)≤cM_pN_p，c为统一绝对常数。p.11同时明确α-snowflake具有常数1的Markov type p，范围1<p≤1/α。

**Exact import / all gates。** 常数平方归一化及重心量词见[LM-MN-DEFINITIONS](canonical/l1_markov_extension.md#lm-mn-definitions)。C182取p=2、Y=ℓ¹(ℝ)=c₀*；均值重心由Jensen及任意耦合给W₂常数1，C181给N₂≤12√21。Hilbert源M₂=1；其0<γ<1雪花由HE-SNOWFLAKE等距嵌入Hilbert，γ=1直接用Hilbert。任意度量源在γ≤1/2用路径三角及2γ≤1独立给M₂≤1。子集任意、目标为完整ℓ¹而非任意闭子空间、弱星紧性所需对偶身份明确，故满足Corollary1.13的全部条件。此处使用存在统一K而非估计最优K。

**Boundary。** 该文Theorem1.14给某个ℓ¹闭线性子空间缺少所有metric Markov cotype，是关于子空间自身的目标性质；C181中自由平滑点可离开子空间，不与之矛盾。本接口不提供概率值域、EB、守恒边缘或同常数Cayley完成；这些须分别证明，C182仅提供明确损失常数的部分。

<a id="lit-gppa-modulus-fusion"></a>
## 固定 GPPA v1 的一般模融合：外文事实与本库推导分开

一手固定来源是 Le–Mordukhovich–Théra, *Convergence and Stability Analysis of a Generalized Proximal Point Algorithm and Its Inexact Version*, arXiv:2608.01584v1（2026-08-03）；[归档原稿](comparisons/2026_08_gppa_nfb/sources/gppa_2608.01584v1.pdf)、[指纹](comparisons/2026_08_gppa_nfb/sources/manifest.json)和[2026-10-09 重新取得](comparisons/2026_08_gppa_nfb/source_refresh_2026_10_09.json)固定字节身份。

| 来源精确事实 | 本库的条件推导 / 完成范围 |
| --- | --- |
| GPPA=(v+λF)⁻¹v；配对单调/ASM 约束 Δf 与 Δv，v 自身不必须单调或双射 | C208 完整并集 A；非单射残差只有不等式，coverage 限真实 Q |
| T2(a) 在完整 ASM、非空零集与 Q coverage 下给核线性结论；平方范数是能量 | C209 的一般 RL+真EB能量覆盖全部 λε>0；保锚耗散另有初等 (1+λε)⁻¹ 因子，非独立先行性发现 |
| T2(b) 另用 F⁻¹ 的局部 R-Lipschitz 得物理零集距离率 | C210 独立反演/纤维门区分物理点、长度与回缩；源非单射问题不自动有物理点极限 |
| T4 含持续物理输出误差及 F+εv 正则化 | C213 只吸收实际误差模型与向前核模，证明固定认证关系的非线性误差管；不声称整体 T4 包含 |

C211/C212 给固定完整关系/核的严格新增实例和精确物理阶，C214 给融合后的复合 Dini 锐门。[本轮独立审查](audit/GPPA_MODULUS_RECEPTION_2026_10_09.md)核明上述精确对象和比较；已有 C205–C207 删支导入仍成立，不能升级为收敛绝对不可导入。Bùi–Combettes 2020 warped proximal、Hölder metric-subregularity 等已有一般非线性文献必须列入全球先行性核对；这里只承认相关来源存在，不导入未逐定理核验的结论，也不认证统一新理论的全球新颖性。

<a id="lit-gppa-priority"></a>
## LIT-GPPA-PRIORITY：定向先行审查与新增T4桥

[实际位置、阅读层与获取限制](audit/GPPA_PRIORITY_AUDIT_2026_10_09.md#gpa-scope)逐项记录2012 Hölder-PPA、LTT一般gauge、2019 warped resolvents、2024 LMZ §4标量尾和/留域和2026 GPPA T2/T4；另有Le–Théra2024本轮只取到摘要，不能算读取其定理。没有检索命中完整相同陈述不证明全球第一。

本库推导：[C216](canonical/gppa_regularized_stability.md#grs-tube)已吸收源2608.01584v1 T4正则化物理误差距离输出及双极限；新残差预算bε=Lε/λ²+Lε²/λ+εa，源印预算Bε=4Lε/λ²+3Lε²/λ+εa。更紧预算、相同前件可推导性与新颖性分开；没有承诺全部文献/全部表示整体优越。


<a id="lit-priority-followup"></a>
## LIT-PRIORITY-FOLLOWUP：双方逐版本核查与经典导入

[四路当前裁决](novelty/2026_10_09/PRIORITY_FOLLOWUP.md)和[独立接收](audit/PRIORITY_FOLLOWUP_RECEPTION_2026_10_09.md)补核94cbbbd之后的实际阅读范围。GPPA：Rockafellar1976 (1.13)–(1.15)、2025 pair-v1、2606.01536六月v1/九月v2 T3逐项；完整union/强极大扩张桥是本次推导，不冒称旧文逐字发表。NFB：MBG2021v1、RV2024v1 Algorithm2.2、Evens2023/2024 PPPA/CP、2023 mismatch-v1明确更新/几何/点率先行；相同更新不否定不同前提的新收敛定理。源URL、版本hash、读页与未读门在四分报告。

C221实际接入2018 primary Caristi陈述及ABS2010作者稿H1–H3/T2.9，只对显示合同授予结论；LM2012 (7.7)/T7.3的dyadic推论关闭q>1/2长度机制的首创隔离。C222核Goebel2016 Claim1、Barroso-v3和正式TeX，平方距离/方差余量是本次独立推导；数学可导性与旧公开同式表述分开。Wang全文、OPT2023、RV刊本、若干老扩张/固定集正文未取得，不以访问失败认证新颖。


<a id="lit-public-rfi-necessity"></a>
## 公开问题：随机律定量收敛的误差界必要性

核查 2026-10-09。一手源：Luke–Schultze–Grubmüller，[正式2026刊本](https://link.springer.com/article/10.1007/s10107-025-02319-9) §3.2 (39) 后；Luke，[2024在线/2025卷刊本](https://link.springer.com/article/10.1007/s10107-024-02124-w) §6。实际读 Assumption3/(10)/(15)–(18)/(39)，以及旧刊 (46)、Theorem9、§6：作者提出原 Markov 运输残差的 metric-subregularity 必要性，后者明确讨论非 paracontraction；已有必要性定理有额外前提。

**Interpretation 与本库接口**见[选题卡](topics/random_markov/public_necessity_target.md#pnt-exact)：不变律目标 EB、exact-zero 下任意一般 gauge、源公式兼容 gauge 三者不同。C144 到不变目标失败而到自身零集线性 EB 成立；C14 紧性给任意一般 gauge；C143 否定正幂和指定参数兼容性。没有宣布整个作者问题已解或此前未有人回答。假零可能性已有2023源说明，发表先行必须单独核。

确定性备用公开任务：Luke–Tam，[2025 MOR刊本](https://pubsonline.informs.org/doi/10.1287/moor.2025.0863) §5 提出 ℓ1−ℓ3/2 稀疏恢复替换；实际读取该节。它是 future research task，非形式猜想；本库的完整普通 PPA 目标是另行提出的精确版本，详见选题卡。


<a id="lit-rfi-expectation-2026"></a>
## LIT-RFI-EXPECTATION-2026 · C223 使用的原残差与期望不等式范围

**Paper Fact，实际读取于 2026-10-09。** Luke–Schultze–Grubmüller，[正式刊本 DOI 10.1007/s10107-025-02319-9](https://link.springer.com/article/10.1007/s10107-025-02319-9)，Assumption 3、式 (15)–(17)：状态 G 紧、有限连续自映射与独立新指标；(15) 外层全部不变律，内层输入 W₂ 最优计划，共同指标；(16) ε∈[0,1)、α∈(0,1)、τ=(1−α)/α，全部 x∈G 与全部不变支撑点 y。§3.1 (27) 给全部基点的更强期望 almost-firm 定义；此处不要求各个分支单独满足同一参数。

**本库推导与使用边界。** [C223 FP7–FP8](topics/random_markov/fixed_point_free_no_power.md#fpf-source) 在全部 G×G 验证 α=1/2、ε=45/64；原残差及 exact-zero 独立证明。源 3(c)/(10)/(17) 另外假设兼容 gauge，不是本例的前件，不用于反推正幂界。本文不据一次读源认证原作者非形式化公开问题的全部解释或全球首创。


<a id="lit-sparse-automatic-threshold"></a>
## LIT-SPARSE-AUTOMATIC-THRESHOLD · 模型族先行、自动阈值待核

核查2026-10-09；模型先行与本库C224–C226数学推导严格分开。

1. **Paper Fact，全文实读**：Yingnan Wang, *New Improved Penalty Methods for Sparse Reconstruction Based on Difference of Two Norms*, [Optimization Online作者报告（2015上传）](https://optimization-online.org/wp-content/uploads/2015/03/4849.pdf)，封面注明2013首稿、2014二次修订。式(5)含l1−epsilon lr、r>1、epsilon∈(0,1]；§III式(14)含其least-squares penalty族；Algorithm 3.2取0<epsilon<1，Theorem3.3证明下降、boundedness与cluster stationarity。模型族早已存在；不能把该epsilon<1算法结论无条件改成epsilon=1的全部原图PPA定理。
2. **Paper Fact，正式摘要与公开Appendix proofs实读，主体全文门未闭**：Wang–Zhang (2017), [DOI10.1007/s00034-017-0532-7](https://link.springer.com/article/10.1007/s00034-017-0532-7)研究l1−lp模型；公开摘要的RIP/recovery与neurodynamic结论不认证主文没有同自动Hessian定理。已读Theorem1证明(27)–(32)的RIP uniqueness、Lemma3证明(40)–(48)的正平滑参数Hessian boundedness及神经ODE存在/唯一/驻点累积证明；不等于unsmoothed active-PD，更不认证未读主文无同定理。不得以检索不到取代全文核验。
3. **Paper Fact，全文实读**：Lou–Yan, *Fast L1-L2 Minimization via a Proximal Operator*, [作者arXiv全文v4](https://arxiv.org/html/1609.09530v4)，给l1−l2 prox及FBS/ADMM分析，是必须比较的邻近先行，p=2不能自动换成p=3/2。
4. **Paper Fact，仅正式摘要和机构记录实读**：Huo–Chen–Ge–Ng, *L1−beta Lq Minimization for Signal and Image Recovery*, SIAM J. Imaging Sci.16(4)1886–1928 (2023), [DOI10.1137/22M1525363](https://epubs.siam.org/doi/10.1137/22M1525363)；[机构正式记录](https://scholars.hkbu.edu.hk/en/publications/lsub1sub-%CE%B2lsubqsub-minimization-for-signal-and-image-recovery/)明确beta∈[0,1],q≥1（排(1,1)）、convex-hull decomposition及RIP recovery/error分析。**主体全文未取得，是精确自动阈值优先性核验首要缺口**；不宣称该文没有C224，也不导入摘要未展示的定理。
5. **已读公开动机**：Luke–Tam, [Generalized Monotonicity and the Proximal Point Algorithm, MOR2025 DOI10.1287/moor.2025.0863](https://pubsonline.informs.org/doi/10.1287/moor.2025.0863) §5提出把负l2替为负l3/2作为future study；只是动机，不意味着该模型或C224为已认证新颖，也不表示作者已提出本库精确锐阈值命题。

**本库 Interpretation**：C224的候选主贡献是无需RIP/泛性/预设SOSC而全部非零局部极小点自动active-PD的锐3/2阈值；strict comp适用1<p<2、support独立适用全部有限p>1，均不具有此阈值，C225给上侧严格极小退化。C226的完整fiber认证是应用后果，经典强单调/KL等工具可能给同样局部率，不宣称RLEB不可替代。指定p=7/4的matching trueEB1/3与真实fullPPA慢尾已由C227闭合；模型名、普通条件线性率、二维四次退化的预期指数不作为独立首创。


**新增准确先行位置与范围分离。** [主体/部分正文审查](audit/SPARSE_PRIORITY_AUDIT_2026_10_09.md)已取得Yin–Lou–He–Xin正式2015 PDF：Theorem2.3 pp.A542–A543是constrained support independence，Theorem2.4与Corollary2.1(a) p.A543是least-squares support independence及support cardinality；Theorem4.1是simulated annealing，不能误引为support theorem。原文p=2先行得到明确承认，当前all-p extension另用c=Aᵀb和无零列补径向退化门。实读版本与hash见[literature manifest](literature/sparse_regularity/manifest.json)。Huo2023主体与Wang2017主文仍未取得，阈值首创不宣称已证。

**2026-10-10 精确增补。** [引用链续核](audit/SPARSE_PRIORITY_AUDIT_2026_10_09.md#primary-citation-chain-follow-up)分别记录Yin–Esser–Xin CAM13-21、Zhou–Yu arXiv2010.03402v1、Lou–Osher–Xin CAM15-08和Tran–Webster arXiv1710.07348v2的实际已读章节及定理条件；全局恢复、局部稀疏、DCA驻点不默换成自动active-PD。Wang–Zhang2017主体与Huo2023主体仍未取得；Zhao等2018差范数神经网络正文是附加引用链线索，不能从2020残差lp的同名近邻替代。C225-v2将数学存在量词扩为全部有限p>3/2，未扩大已核优先范围。

**2026-10-10 发表优先续核，Paper Fact。** [Zhao–He–Ma–Wang, arXiv2604.23184v2](https://arxiv.org/pdf/2604.23184v2)，27 May 2026，完整18页正文与全部证明已由独立读者核验；协调读者核pp.1–12、16–18。采用PDF编号：Theorem3.1 pp.5–6是closed convex约束、非零点、p>1、0<q≤1下分式与差范数的**一阶驻点等价**，alpha=q||x*||1/||x*||p；alpha=1并未排除。Theorem4.1及Lemmas4.2–4.3是RIP恢复；Algorithm5.1与Theorems6.1–6.2是log-ratio proximal MM下降/驻点；Theorem6.4 p.12的线性率以KL指数theta≤1/2为条件，并未自动推出该指数或active-PD。该完整版本未给目标sharp3/2定理。**本库推导**：可行驻点的分式与差范数二阶式另差q(1−q)a*r*^(−q−2)(r'[d])²，完整推导见[续核正文](audit/SPARSE_PRIORITY_AUDIT_2026_10_09.md#renewed-priority-check)；一阶等价不充当least-squares自动曲率证明。

**同名模型排查，范围准确保留。** Qu等，Applied Sciences16(1)403，实际online **2025-12-30**，[DOI10.3390/app16010403](https://www.mdpi.com/2076-3417/16/1/403)完整21页PDF取得，实读pp.1–11、19–21；式(7) p.6是min||v||1 s.t. ||Av−b||p^p≤epsilon，p用于残差，Theorems1–2是KKT/平滑神经动力，不是负lp正则。Xiu–Kong–Li–Qi，[DOI10.1007/s10589-017-9977-7](https://link.springer.com/article/10.1007/s10589-017-9977-7)，只读正式摘要及索引模型摘录；0<p<1的正惩罚与当前模型不匹配，未据摘要认证整文无同结果。新增PDF的版本、hash及实际阅读范围见manifest。

**剩余原文门与裁决。** Wang2017全部公开Appendix再次核验，Theorem2中的B=||Ax−b||²/2是满足dot B=−2B/epsilon的约束可行性辅助，不是罚式least-squares局部结构；主文结果目录仍未取得。Huo2023机构/博士文献路径无公开主体，CAEP文献系统明确仅内网，未访问该系统。Zhao2018相关差范数主体仍缺，[PubMed原始记录](https://pubmed.ncbi.nlm.nih.gov/29306802/)准确online日期为2017-12-20。这些获取失败不证明定理缺席；当前只签发[有范围的证据裁决](audit/SPARSE_PRIORITY_AUDIT_2026_10_09.md#renewed-priority-check)，**不认证首次发表**，不将内部证明接收或Git作者时间戳当作发表优先凭证。

**最终实读续核与经典工具对照。** [Bian–Chen2014完整作者PDF](https://www.polyu.edu.hk/ama/staff/xjchen/Bian_Chen2014IEEE.pdf)，Eq1 p545、A1/A2 p547、Theorems1–3 p548及Corollary1 p549是一般约束平滑神经ODE存在/可行/Clarke驻点；独立读者实读上述主体与对应Appendix段，未逐行认证全篇数值估计。本库显式约束四次例证明这些泛用前提不自动给active-PD。[Nigam–Yadav2023完整机构PDF](https://d-nb.info/1287357776/34)，Eq13 p5、Theorems6.1/6.4 pp6/10、Corollaries6.3/6.6 pp10/15是block/spectral constrained RIP recovery；独立读完整主体/6个结果及引用，未见该实读主体的目标自动3/2定理。[ABS 15Dec2010完整作者report](https://optimization-online.org/wp-content/uploads/2010/12/2864.pdf)协调读者实读H1–H3 p8、T2.9及证明p12、T4.2及证明p21；C227真实完整globalprox满足H1/H2/H3，C230自足证sharp KL3/4及标准O(k^-2)/O(k^-1/2)阶，不宣称经典KL不能处理。逐条strictcomp/activePD/阈值比较、获取边界与投稿候选定位见[最终有范围裁决](audit/SPARSE_PRIORITY_AUDIT_2026_10_09.md#final-submission-source-check)。Wang2017/Huo2023主体仍未取得，全球首次认证未签发。


<a id="lit-bg-index"></a>
## LIT-BG-INDEX · compact ENR 固定点指数接口

- **Paper fact / actual reading**：Benjamin–Gottlieb, *Fixed Point Indices and Manifolds with Collars*, [作者PDF](https://www.math.purdue.edu/~gottlieb/Bibliography/62.pdf)，本轮实际打开全文并核PDF p.3–4 §2.1；(2.1.1) localization，(2.1.2) additivity，(2.1.4) compact ENR normalization I(f)=L(f)，(2.1.6) commutativity。正文允许compact manifolds with boundary。不要求光滑闭管已经给定有限多面体表示。
- **Import / exact mapping**：[C231](canonical/topological_completion_balance.md#tcb-balance)的光滑闭管与大闭球为compact ENR；管包含诱导同调同构、近端映射固定零簇，球只有H0，分别计算Lefschetz数。环境空间的局部/总指数用commutativity与localization显式换空间，随后additivity给缺额。
- **Scope / distinction**：这些是经典指数性质，不作为新颖性主张。该文原件确认Dold1965的书目；本轮没有取得并逐行审读Dold1965原论文，不写成已读原文。一般野紧集、无限维与非单射GPPA不自动取得此接口。


<a id="lit-hopf-completion"></a>
## LIT-HOPF-COMPLETION · 球值边界映射的次数零延拓

- **Paper fact / actual reading**：A. Freire, [Notes on Manifolds作者PDF](https://web.math.utk.edu/~afreire/teaching/m562s26/notes_on_manifolds.pdf)，印页74 Extension Theorem及75–76证明：X=∂W，W紧连通定向、X诱导边界定向，f:X→S^k smooth(or continuous)，degf0则可延拓。X不必连通。主代理读取原文，独立拓扑代理还核页面截图。Tammo tom Dieck, [Differential Manifolds作者PDF](https://www.uni-math.gwdg.de/tammo/GT03.pdf)，§2.10(2.10.1)，印页74–75：同一连通W接口，cofibration和同伦明确处理连续边界值。
- **Import / exact mapping**：C233的W为大球扣闭投影管内部，n维紧连通定向带边界流形；边界目标S^(n−1)。内次数为C231局部指数χ且定向反转，外次数1，总1−χ0。连续延拓之后的Holder提升由规范正文独立证明，不从Hopf定理自动读取。
- **Boundary / scope**：不连通W仅总次数0不足；须逐分量核。Freire短版Hopf_degree_theorem.pdf的定理显示行未写connected，但证明配对零点依赖该条件，故正式导入使用长版明确条件。不提供任何Holder常数控制，也不授予全域吸引或发表新颖性。

**C236续核（2026-10-11）**：主代理重新打开tom Dieck §2.10(2.10.1)及Freire长版Extension Theorem，逐项核每个挖球后的V_j紧/连通/定向、边界可多分量、诱导总次数δ_j−Σ局部指数=0及连续边界原值保持。经典Hopf只完成无零连续方向；任意整数的单点SC6模型、Hölder提升与锐数量是规范正文单独证明。Benjamin–Gottlieb作者PDF §2.1的localization/additivity/normalization也续核。没有追加对整本文献或发表优先的认证。

<a id="lit-rp2-homology"></a>
## LIT-RP2-HOMOLOGY · 非可缩与闭流形的模二顶同调

- **Paper fact / actual reading**：Hatcher [Algebraic Topology作者PDF](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf)，Example2.42印页144、Example2.4印页106–107给RP²的cellular chain/H1=Z2；Theorem3.26印页236及前页说明everymanifold Z2-orientable，闭连通正维流形顶维模二同调非零。
- **Import / exact mapping**：C234显式矩阵嵌入商RP²，因此χ1且不可缩；C235回缩自足强迫可缩，正维闭流形以顶同调排除，零维以连通性排除多个点。这里只核指定原文接口，不以经典事实授予本完成合同的发表优先。


<a id="lit-gs-1982"></a>
## LIT-GS-1982 · 无迹对称矩阵共轭作用的固定平面

**Paper fact / 实读定位**：M. Golubitsky and D. Schaeffer, *Bifurcations with O(3) Symmetry Including Applications to the Bénard Problem*, Communications on Pure and Applied Mathematics 35 (1982), 81–111。[作者PDF](https://www.asc.ohio-state.edu/golubitsky.4/reprintweb-0.5/output/papers/O3_benard.pdf)，印页84 Lemma1.3（PDF页索引3）：O3共轭等变映射保持无迹对角二维平面；证明用固定对角矩阵的符号翻转，并由对称矩阵可对角化说明全映射由对角限制决定。本库只导入／重构固定子空间不变性，不导入其分岔定理。

**本库推导与限制**：C239在指定RP²整管和全尺度次线性预算合同下，限制平面内的三局部指数与无穷远次数产生−2缺额。这是新的同合同推导记录，不是对经典不变机制的首创认证。Goebel2016 Claim1 pp431–432已实现任意闭固定集并全部迭代点收敛（极限映射可能不连续）；未保存指定严格局部吸引管，因此不反驳C235。不能从C235宣称任意全域点收敛映射的固定集都可缩。


<a id="lit-current-rleb-2026-10-11"></a>
## LIT-CURRENT-RLEB · 当前稿逐版本接口核查（2026-10-11）

**本轮叙事与核接口续核**：一手读取的精确范围及版本分别记录在[叙事与文献建议](../发表成果整理/本轮重构/叙事与文献建议.md)、[行文冷读](../发表成果整理/本轮重构/行文独立审读与Skill调用.md)及[GPPA审查](../发表成果整理/本轮重构/GPPA推广审查.md)。新增 Combettes–Pennanen 2004 [作者原文](https://pcombet.math.ncsu.edu/sicon3.pdf) Definitions2.1–2.2、Lemma2.4、Theorem3.1：非精确松弛负余单调近端方向，未导入其整套收敛定理。Mordukhovich–Ouyang v1 Example3.2 明列平方根高阶次正则例，C242不把q2本身当新颖性。Luke–Tam 的距离与步界 Lemmas1–2 位于§4；当前稿把自足接口提前，不声称照搬其原有章节顺序。

GPPA候选拓展实际核 Le–Mordukhovich–Théra [arXiv:2608.01584v1](https://arxiv.org/abs/2608.01584v1) 的非单射核/影子接口与 Yang等 [arXiv:2610.05742v1](https://arxiv.org/abs/2610.05742v1) 的半正定、非精确及Halpern方向，精确读页及限制见GPPA报告；本稿C243仍仅是独立的固定SPD坐标推论，不借这些摘要或一般核文献自动扩大范围。引言提供与本问题相关的文献梳理，不宣称穷尽该方向。

- **Luke–Tam正式版实际读取**：[Generalized Monotonicity and the Proximal Point Algorithm](https://pubsonline.informs.org/doi/10.1287/moor.2025.0863)，DOI10.1287/moor.2025.0863，Articles in Advance，2025-11-21，13页。Assumption2(d)(ii)为局部截断图Minty覆盖；正文Remark2.8与[TRS-FULLGRAPH](canonical/true_residual_selection_rleb.md#trs-fullgraph) 显式映射 Fbar(u)=F(u)∩(W_LT/λ)、U_R⊂U'_LT⊂(I+λFbar)(U_LT)。正式版Theorem2的收缩系数与本稿同一步能量系数在共同假设下比较，不将其中一个前提当成完整定理的包含。此前其他DOI/预印本记录保留为历史版本，不能混用编号。
- **Hamilton实际读取**：[Maddison等arXiv:1809.05042v1](https://arxiv.org/abs/1809.05042v1)，§3.1式33–35、Proposition3.2、AssumptionsA/B。当前Γ99、非孤立零线、非零初始动量与其阻尼/唯一最小点/p0/小步长前提逐项区分，且本例B.1能量交叉控制失败。[C241文献映射](canonical/rank_deficient_hamilton_rleb.md#hrl-comparison) 不宣称所有Hamilton理论失效。
- **LMZ实际读取**：[Li–Mordukhovich–Zhu arXiv:2406.13207v1](https://arxiv.org/abs/2406.13207v1)，2024-06-19，Theorems4.3–4.4持续误差与固定核接口。DOI10.1287/moor.2024.0570的2026期刊元数据可核，但本轮未读其正式全文；正文用独立2024键，未将v1编号归给期刊版。
- **经典端点实际读取**：[Leventhal arXiv:0902.4200](https://arxiv.org/abs/0902.4200)，Theorem3.1：极大单调、次正则性、局部系数barγ²/(λ²+barγ²)。[Mordukhovich–Ouyang arXiv:1507.04825v1](https://arxiv.org/abs/1507.04825v1)，引言和Definition3.1支持q>1高阶次正则性；LM2012仅保留一般Hölder背景，本轮未独立读其全文。[Evens等arXiv:2305.03605v2](https://arxiv.org/abs/2305.03605v2)，2024-05-06，Definitions2.1/4.1支持固定V与半单调约定；与2025刊本的逐字身份未认证。
- **边界**：上述指定来源和命题均实际阅读，证明核查报告在[最终核心审查](../发表成果整理/最终核心独立审查.md)。未做穷尽先行检索、同行审稿或目标期刊接收判断；不可用部分旧证书不适用冒充理论整体优越性。


<a id="lit-physical-gppa"></a>
## LIT-PHYSICAL-GPPA · 本轮父理论及后部数学包装的一手接口

**Paper fact / 实读范围。** Bauschke–Borwein–Combettes2003 [作者原文](https://pcombet.math.ncsu.edu/sicon2.pdf)，Def3.7/3.16、Prop3.22：D-resolvent与Bregman最小化最优性；Bùi–Combettes2020 [作者原文](https://pcombet.math.ncsu.edu/jmaa5.pdf)，Def1.1/Examples3.1/3.4：核化关系的定义与Bregman背景。本文不直接导入其全部收敛定理，C251覆盖和速率独立证明。

Luke–Tam正式版2025 DOI10.1287/moor.2025.0863 Def2、Assumption2(d)(ii)、Theorem2、Cor1及§5在本轮再次读；其后部把结果转成熟悉推论与特定应用问题。C253的K/√(K²+λ²)由 [Leventhal0902.4200v1 Theorem3.1](https://arxiv.org/pdf/0902.4200) pp6–7重新核定，不照抄Luke正式Remark3式31的λ分子印式。Evens2305.03605v2 Def4.1只供应同受检点对的半单调参数约定。Benjamin–Gottlieb62.pdf §2.1.1/.2/.4/.6对应本轮C254局部化/可加/ENR归一化/交换，Hatcher3.26仅在回缩蕴含连通后用于闭流形顶同调。

**本库推导。** C249/C250物理父理论的同锚/真实输出/物理位移与标量门、C251精确率、C252自然优化实现、C253显式能量、C254准确RLEB接口为当前内部研究/编排；已审证明不等于这些特殊公式首次出现。C208–C210旧核chart身份证明保持，不用新物理对象混同r_A与r_F。穷尽先行性、指定期刊和非线性核指数保存尚未认证。

<a id="lit-application-circle"></a>
## LIT-APPLICATION-CIRCLE · 完整圆幅值算法的逐合同比较

**Paper fact / 实际重读范围。** Luke–Tam [正式13页PDF](https://pubsonline.informs.org/doi/pdf/10.1287/moor.2025.0863)，MOR Articles in Advance 2025-11-21，Definition2/Proposition3印页4、Assumption2(d)(i)/Theorem2及式29印页10：完整图点对maximal submonotonicity与零锚必要不等式分开。Assumption1(c)/Proposition1的点态firm接口不应误称为Assumption2完整前件。Evens–Pas–Latafat–Patrinos [2305.03605v2完整PDF](https://arxiv.org/pdf/2305.03605v2)，2024-05-06，Definition2.1印页5（PDF零起索引4）：固定对称矩阵V的oblique weak-Minty。协调读者重开上述全文并核对应定义；不混用期刊版编号。

**Paper fact / 算法区别。** Maddison–Paulin–Teh–O'Donoghue–Doucet [1809.05042v1](https://arxiv.org/pdf/1809.05042v1)，式33、Proposition3.2印页16是凸全隐式合同；§3.4 Lemma3.5印页21对应第一显式方案36，E.3同在印页21给σ–动能匹配。协调读者与独立比较者实际读取上述段。Viorel–Alecsa–Pința [作者机构全文](https://ictp.acad.ro/wp-content/uploads/2026/01/2021-Viorel-Alecsa-Pinta-Discrete-cont-dyn-systems-Asymptotic-analysis-of-a-structure-preserving.pdf)，DCDS41(7),2021,3319–3341；DOI10.3934/dcds.2020407。式14–15与Theorem4.1印页3326–3327是C²强制势能、二次动能、Strang–AVF更新，点收敛条款给孤立平衡点。协调读者重开全文，核上述公式及定理；存在非凸隐式文献不能替代同算法映射。

**Paper fact / 直接长度合同。** Attouch–Bolte–Svaiter [2010作者报告](https://optimization-online.org/wp-content/uploads/2010/12/2864.pdf)，H1–H3印页8、Theorem2.9印页12，实际核原能量的正系数欧氏二次步下降要求。Bolte–Sabach–Teboulle–Vaisbourd [1706.06461](https://arxiv.org/abs/1706.06461)，2018发表版的§4.2 AssumptionD(i)/Theorem4.1强凸核前提；Mukkamala–Fadili–Ochs [JGO83(2022)原文](https://link.springer.com/article/10.1007/s10898-021-01114-y)，Assumption6/Theorem17的每个内部紧凸集正强凸核前提。协调与独立读者实际核指定段，不凭全文可获取宣称逐行读全篇。

**本库推导 / 比较范围。** C256圆弦反例否定LT任意有限τ的必要式29；固定矩阵weak-Minty在每个圆零锚失败，完整中心远锚也另有反例；势能t^(3/2)与动能t³否定所列E.3；直接机械能H1商趋零。C255核退化否定指定强凸门，但经典firm零锚加同一逆核给正面长度证明，应撤回强优势推荐。C256新全分支曲率界也可组织成能量收缩；这不是已核发表定理导入，也不排除任意其他KL、Lyapunov、改坐标或保真子关系。完整公式与范围见[应用筛选](../发表成果整理/应用优势导向的候选筛选.md#old-contracts)。

<a id="lit-orthogonal-feedback"></a>
## 强度测量与反馈原型：背景不等于同一算法

- **Primary / paper fact**：R. Z. Wang等，*Phase retrieval via gain-based photonic XY-Hamiltonian optimization*，Communications Physics9,85，2026-02-03，[官方全文](https://www.nature.com/articles/s42005-026-02525-7)，DOI10.1038/s42005-026-02525-7。协调者读取Methods的CDP→XY映射及式(12)–(13)：复振子的一阶gain-feedback演化和幅值调节；这支持相位恢复与反馈系统的实际研究背景。
- **Interpretation / limit**：该文没有提供本库C260的Frobenius3/2幂loss、3/2动能、正交反馈cone或完整隐式全部根算法。C260是本次明确的稳健反馈设计原型，不能称对该公开光学系统的逐项分析，也不能借其数值性能作本例数据证据。

<a id="lit-zero-geometry-retraction-prior"></a>
## LIT-ZERO-GEOMETRY-RETRACTION-PRIOR · 零点几何的新颖性续核

2026-10-13 主代理与 Astra 独立重开下列期刊原文；只记录实际读取的陈述和证明机制，不由有限检索认证全球首创。原论文和规范 Claim 的身份、状态均未改变。

- **Paper fact**：Víctor Pérez García–Helga Fetter Nathansky, *Fixed points of periodic mappings in Hilbert spaces*, Ann. Univ. Mariae Curie-Skłodowska Sect. A **64**(2) (2010), 37–48，DOI `10.2478/v10062-010-0013-y`，[期刊原文 PDF](https://journals.umcs.pl/a/article/download/3985/2887)。Lemma 2.1，印页 38–40：完备度量空间上连续 T，辅助 u 满足固定点缺陷的几何收缩和位移受缺陷控制；u 另连续时，辅助迭代的极限为到 Fix T 的回缩。证明在缺陷有界的开集上核一致收敛。迭代的是 u，不能将其与文中周期映射 T 或本库 PPA 的 T 默认为同一对象。
- **Paper fact**：Andrzej Wiśnicki, *Hölder continuous retractions and amenable semigroups of uniformly Lipschitzian mappings in Hilbert spaces*, Topol. Methods Nonlinear Anal. **43**(1) (2014), 89–96，[期刊原文 PDF](https://www.tmna.ncu.pl/static/published/2014/v43n1-06.pdf)。Lemma 2.1，印页 91：完备有界度量空间、k-Lipschitz 自映射，以及对全部初值共同的几何增量界，推出 Hölder 连续极限；其后用于构造共同固定集回缩。作者明确称该引理为已有结果的变体。所读 PDF 未列 DOI，本轮不补猜。
- **Paper fact / 重读**：Goebel 2016 [期刊原文](https://www.cs.ubbcluj.ro/journal/studia-mathematica/journal/article/view/159/pdf)，Claim 1，印页 431–432，已给任意非空闭指定固定集和全部轨道收敛的近非扩张映射。原公式使轨道沿一条线段单调前进，因此每条轨道也有有限总长；原文另明确指出极限可不连续。逐轨道有限长度不等于一致消失的物理长度尾界。
- **Paper fact / 重读**：Luke–Tam 2025 [正式正文](https://pubsonline.informs.org/doi/10.1287/moor.2025.0863)，Theorem 1 已研究 maximal submonotone 关系的正向及逆向局部纤维：弱凸函数的下水平集表示及相对闭性。Theorem 2 是指定局部门下的近端局部线性收敛。不能把既有 PPA 文献概括为只有收敛、从不讨论零纤维结构。

**Interpretation / 本库定位**：一致连续迭代极限给回缩、ENR 的局部可缩性和经典指数补偿均不是新拓扑原理。C11/C02 的意义在于从同一完整物理算法的原始证书推出开吸引域和共同长度尾，而不是把这些结论直接假定。C04/C222 的可保留差别是精确最小预算 `D^(1−γ)` 的达到性、闭边界及完整原算子；Goebel 构造加投影的直接通用界只有 `(1+ε)^γ D^(1−γ)`，这不证明其任一特殊实例必然无法达到端点。C236 的可保留问题是保整管动力的锐完成代价，允许新有限常数；Euler/Hopf 本身是经典工具。任意 T0 的保管完成不自动保持完整真残差 EB，法向平均模型的远端纤维桥另核。详见[几何报告 §12](../发表成果整理/本轮重构/RLEB零集几何分类研究.md)。

<a id="lit-smooth-kl-obstruction"></a>
## C¹共同二次下降合同的确切旧接口

- **Primary / paper fact**：Attouch–Bolte–Svaiter，2010-12-15作者报告，[一手PDF](https://optimization-online.org/wp-content/uploads/2010/12/2864.pdf)，§2.3，PDF页索引7/印页8列H1–H3；Theorem2.9在索引11/印页12给KL下收敛和有限长度。H1固定正系数平方步长下降，H2输出处存在由步长线性控制的limiting subgradient；原文允许proper lsc非光滑函数。协调者本轮重新读取这些原式与结论。
- **本库推导 / scope**：[C261-v1](canonical/smooth_kl_full_relation_obstruction.md#sko-theorem)排任意共同C¹单状态H1/H2，[v2](canonical/smooth_kl_full_relation_obstruction.md#sko-h1-only)进一步排H1自身。C¹时subgradient唯一为梯度；这是本轮实际完整圆弦的反证，非原论文已报告本模型。它不排整个nonsmooth ABS版本、记忆/扩展状态或非二次下降。


<a id="lit-stratified-chain-rule"></a>
## 强次梯度链式法则：非光滑共同合同的导入边界

- **Primary / paper fact**：Davis–Drusvyatskiy–Kakade–Lee，*Stochastic subgradient method converges on tame functions*，[作者32页PDF](https://sites.math.washington.edu/~ddrusv/stoc_subgrad_semi.pdf)。协调者与两位独立读者实际核Definition5.1（PDF物理第14页）、Theorem5.8及完整证明（第17–18页），并核前文∂符号为Clarke。定理对局部Lipschitz Whitney C¹图分层函数沿任意AC曲线给同一零测集外对全部Clarke次梯度的导数公式；Lemma5.4另给subdifferentially regular类。该链式结果是既有事实，作者亦明确§5材料非新。不认证此作者PDF与某一arXiv版本逐字相同。
- **Primary / containment fact**：Bolte–Daniilidis–Lewis–Shiota，*Clarke Subgradients of Stratifiable Functions*，SIAM J. Optim.18(2),556–572(2007)，DOI10.1137/060670080，[作者正式PDF](https://people.orie.cornell.edu/aslewis/publications/07-clarke.pdf)。独立读者实核印页559式(7)的limiting⊂Clarke、印页561 Proposition4式(9)/(10)切向投影及印页564 Lemma8可定义分层；协调者核DDKL引入的同一投影接口。
- **本库推导 / exact map**：[C261-v3](canonical/smooth_kl_full_relation_obstruction.md#sko-nonsmooth)使用包含关系与全部值链式法则来控制H2提供的一个limiting值；未断言整个Clarke集合范数小，不需可测选择。作者全空间定理与局部O间的显式compact cutoff见正文；aux前驱无需处于cutoff恒1区。新的不可能结论是完整圆弦/动量积分反证，不是上述论文已研究本F。
- **Limits / counterevidence**：有限局部Lipschitz可定义及Whitney分层能量覆盖；任意lsc、非locLip或仅名为tame无结构者不自动覆盖。真实距离能量满足H1但不H2；wild dense-plateau locLip可H1/H2却非KL，说明链式性质不可删。记忆、非二次下降、共享新几何的机械能正面仍保留。


**后续比较边界。** [C262](canonical/artificial_kl_energy_bridge.md#akb-theorem)非可定义人工KL能量给同一完整反馈H1/H2/H3及ABS导入；这是本轮正面构造，依赖C260新距离/真EB，并非ABS原文已分析该模型。它将C261的排除范围严格限定到CR/可定义类，不能写成整个ABS或全部locLip KL。

<a id="lit-rp2-boundary-homotopy"></a>
## RP² 边界同伦路线核查的精确来源

Joshua Bosshardt, [The Hopf Degree Theorem](https://www.math.uchicago.edu/~may/VIGRE/VIGRE2011/REUPapers/Bosshardt.pdf), 2011-08-26，Theorem4.16，印页19/PDF第19页（零基pageno18）：compact、connected、oriented、closed n-manifold到S^n的smooth maps以degree分类smooth homotopy。本轮已读取该定理及其上下文；它只解释次数匹配的定性意义，不提供同伦常数。C264的实际RP²公式用自足旋转正交恒等式，不承重导入其定量结论；不能据此认证新公式公开首次发表。
<a id="lit-complete-model-selection"></a>
## 自然应用筛选的一手正面门

**Paper fact（直接读取）**：Scutari–Facchinei–Pang–Palomar，*Real and Complex Monotone Communication Games*，IEEE TIT60(7),4197–4231(2014)，[正式35页作者PDF](https://palomar.home.ece.ust.hk/papers/2014/ScutariFacchineiPangPalomar_TIT14_monotoneMIMO.pdf)，Example9印页4204，Algorithm1/Theorem10印页4205，Proposition42印页4223–4224。原定理对P_Υ游戏给满足A1–A3的原最佳响应收敛；Proposition42给weightedblock收缩。协调者实际打开上述段，不导入一般非P_Υ算法。

**本轮推导/精确映射**：原Example9的同步BR为(将−4x₂投影至区间0至10,x₁/8)，weightedmax权(4√2,1)的收缩1/√2，实际全Q三步到0；Υ非空principal minors1,1,.5。它是显式BR不是PPA。完整T=Ax+N_Q的真残差与所选图值、实际步长不同，不能偷换。此正面淘汰该候选，不作所有非势游戏已被覆盖的宣告。

**Paper fact（直接复核）**：[ABS2010-12-15作者稿](https://optimization-online.org/wp-content/uploads/2010/12/2864.pdf) §2.3印页8 H1/H2/H3与Theorem2.9印页12：proper-lsc、selected limiting次梯度、cluster点处KL，不要求可定义或locLip。C266的dense积分和任意闭集射线为本仓库新推导；旧论文没有据此先验认证任何本轮应用。

<a id="lit-gram-degenerate"></a>
## Gram核背景与指定强凸核合同

**Paper fact（直接读取）**：Dragomir–d’Aspremont–Bolte，*Quartic First-Order Methods for Low-Rank Minimization*，[2021-01-18作者稿](https://arxiv.org/pdf/1901.10791)，17页PDF，§2.3.2 Eq.(10)的Gram核含正二次项σ>0和Gram四次项，Eq.(12)给相应Hessian。只将四次项用作原生矩阵几何背景；C270的σ=0纯Gram核及欠定线性回归是另行固定的对象，不说原文已经实施本完整算法。

**Paper fact（直接读取）**：Bolte–Sabach–Teboulle–Vaisbourd，*First Order Methods beyond Convexity and Lipschitz Gradient Continuity with Applications to Quadratic Inverse Problems*，[arXiv1706.06461v1](https://arxiv.org/pdf/1706.06461)，PDF头20Jun2017、正文21Jun2017；§4.2 AssumptionD(i)物理第10页要求σ-strongly convex h，Theorem4.1物理第11页和Eq.(4.7)使用它。其Eq.(3.4)为完整Bregman近端梯度步。

**本轮映射/限制**：取该文f为C270的.5||a||²、g0、h纯Gram，Eq.(3.4)即C270完整算法；g0允许任意L>0，可取λL=.5。完整子问题supercoercive、所有函数适当连续、dom全空间、grad在有界集Lip、f-KL及实际轨道有界均可核。唯独正强凸核在每个S点有零Hessian方向而失败，故该指定Theorem4.1不能直接套。C270仍有独立经典全域有限长度及原f局部ABS正面；不能宣称整个Bregman/ABS排除。增加σ项改变真实不变量和readout，不能当同算法的形式重述。


<a id="lit-inexact-precision"></a>
## 非精确 PPA：真实图精度设计与旧理论正面恢复

服务 C275/C276；数学证明和公开优先分别判定。具体读取和访问边界见[一手审查](novelty/2026_10_13_inexact/primary_review.md)、[旧误差合同](novelty/2026_10_13_inexact/rockafellar_hpe_review.md)和[独立价值审查](novelty/2026_10_13_inexact/final_value_review.md)。

| 指定一手版本与定位 | 已读适用条件与准确映射 |
| --- | --- |
| Rockafellar 1976，DOI [10.1137/0314056](https://doi.org/10.1137/0314056)，[作者扫描](https://sites.math.washington.edu/~rtr/papers/rtr066-MonoOpProxPoint.pdf)，Prop3 p882、Thm2 pp885–886、Remark2 p887 | 最大单调完整 resolvent 非扩张，原图方程缺陷可上界精确输出误差；输出绝对/相对误差及逆纤维 Lipschitz 假设分开。C275 单调子类有同轨道正面，不把到非唯一 S 的 EB 等同其全逆纤维界。 |
| Combettes–Pennanen 2004，DOI [10.1137/S0363012903427336](https://doi.org/10.1137/S0363012903427336)，[作者版 sicon3.pdf](https://pcombet.math.ncsu.edu/sicon3.pdf)，12页，Alg1.1/Def2.2/Lem2.4/Thm3.1及证明 | 局部最大逆亚单调、指定球内输出、gamma−rho 正余量、放松比在[epsilon,2−epsilon]、初值近和足够小可和内外误差给存在及弱收敛；明确 resolvent 变换正面恢复同一未经校正的图缺陷算法。源定理不等于任意模的 C275；C276 不满足其有限常数，自然循环博弈却通过经典入口。 |
| Iusem–Pennanen–Svaiter 刊本2003，DOI [10.1137/S1052623401399587](https://doi.org/10.1137/S1052623401399587)；实读[作者稿](https://w3.impa.br/~benar/docs/iusem/sv-ius-penn.pdf)日期2006-12-24、23页，Algorithms1/2及相应收敛节 | 非单调、逆亚单调与常数相对误差已有先行；变换/校正算法与未经校正算法分开。作者稿中特定 Algorithm2 的超线性陈述反算只针对该读取版本，不自行归给2003未读刊本。本页不导入其有异议速率。 |
| Solodov–Svaiter 1999，DOI [10.1023/A:1008777829180](https://doi.org/10.1023/A:1008777829180)，[作者稿](https://pages.cs.wisc.edu/~solodov/solsva99Teps.pdf)，Def2.1/Alg3.1 pp329/331–332 | 最大单调 epsilon 扩大图、相对残差平方预算与校正步共同组成 HPE；不能把 C275 的真实图值/无校正外观等同此完整合同，也不能只因外观不同排除可表示的轨道。 |
| Buscaglia–Lotito–Parente–Solodov，DOI [10.1137/24M1713132](https://doi.org/10.1137/24M1713132)，[作者稿](https://pages.cs.wisc.edu/~solodov/blps24VMprox.pdf)，实际日期2025-08-08，25页，Alg4.1/Thm4.3–4.4、Thm5.1/(5.1)–(5.4) | 最大单调与一致受控度量；Thm5.1 将满足可和相对输出误差的每条充分晚近端轨道精确表示为非对称度量算法。已核 C275 单调子类在相应几何残差/比值可和时的正面；任意 PD 或非单射核提升仍未认证，不由变度量标题泛化。编号属于作者稿。 |
| Wang–Li–Ng 2023，SIOPT33(3):1996–2020，DOI [10.1137/22M152147X](https://doi.org/10.1137/22M152147X)，[官方摘要](https://epubs.siam.org/doi/abs/10.1137/22M152147X) | 只取得正式摘要：Hilbert 最大单调、Hölder 次正则下 Rockafellar-type 非精确 PPA 的局部/全局强收敛和率。全文访问返回摘要，未核定理编号、误差准则、全部速率或长度；不凭摘要判包含关系。Hölder EB 不蕴含加强单调性，两前件独立。 |

本库解析结果：[C275 真实图停止余量](topics/inexact_ppa/real_graph_stopping.md#igs-theorem)、[C276 完整锐精度边界](topics/inexact_ppa/sharp_precision_frontier.md#isp-frontier)。前者证明为短小增益/事后证书，后者明确有限帽、幂次、临界和全部政策。C276 精确算法的 Hölder 共轭及自然循环博弈的经典正面必须保留；旧特定前件失败不证明所有经典方法失败。残差幂 forcing 已有 Newton 类先行；上述精确公式未匹配只是负检索证据，国际首创仍开放。


<a id="lit-submonotonicity-routes"></a>
## 同名次单调与一般模：精确旧类、方向信息和算法合同

[综合比较](../发表成果整理/本轮重构/不同次单调与一般模路线_比较研究_2026-10-14.md)与[逐路读取表](novelty/2026_10_14_submonotonicity/README.md)固定同原F、lambda、物理目标、真实残差和完整输出，区分点收敛/有限长度/率。

| 一手版本及实读定位 | 可用事实与不可省前件 |
| --- | --- |
| Gárciga Otero–Iusem，[2010-05-17作者稿](https://webdoc.sub.gwdg.de/ebook/serien/e/IMPA_A/672.pdf)，10页，Def2 p2/Prop5 p5/Thm2与Cor2/Thm3；2011刊本 DOI10.1590/S1807-03022011000100002仅书目定位 | 全图系数−eta/2乘原变量及图值平方和，eta∈(0,1)，maximal另定义。与LT对同scaled图的tau经eta=2tau/(1+2tau)一一换参；tau0补monotone。同点对类不等于同局部极大性/完整算法定理。根与独立Astra均重开Def2/Prop5。 |
| Luke–Tam，[2025正式13页PDF](https://pubsonline.informs.org/doi/pdf/10.1287/moor.2025.0863)，DOI10.1287/moor.2025.0863，Def2/Prop3–4、Assumption2/Thm2 | tau≥0的二次input缺陷，与同图反射Lipschitz代数等价；P4另tau<1/2，T2另coverage、自映射/真linearEB与tau(1+K/lambda)^2<1/2。Assumption2(d)(ii)同句含coverage和兼容，不能当作两个互不相关对象。 |
| Evens–Pas–Latafat–Patrinos，[2305.03605v2](https://arxiv.org/pdf/2305.03605v2)，2024-05-06，Def2.1/AssumptionI、Thm2.4/2.13、Def4.1/Prop4.12及§4.1；刊本 DOI10.1007/s10107-024-02182-0仅元数据 | 全对/指定锚(mu,rho)-semimonotonicity与oblique weakMinty分开；osc、full preconditioned range、谱门和松弛参数共同给PPPA结论。Thm2.4满秩时可给真正多值原序列收敛；Thm2.13另连续单值resolvent，不向多值例偷授其linear-rate。 |
| Evens–Latafat–Patrinos，[2312.06540v1](https://arxiv.org/pdf/2312.06540v1)，2023-12-11，Def1.2/Prop4.3/§4–5；JOTA刊本 DOI10.1007/s10957-025-02680-x仅元数据 | 对称、可不定的矩阵半单调与演算已有。非交换配方需保留DQ^-1D交叉项；矩阵奇异核可使物理方向不可见。上述额外原文由半单调分工实读，非根代理逐篇全文重审。 |
| Daniilidis–Georgiev，[DG_ac作者全文](https://www.arisdaniilidis.at/DG_ac.pdf)，DOI10.1016/j.jmaa.2003.11.004，式1/Thm2/Cor3/Defs7,10,11/Thm12–13 | 原变量一阶epsilon||dx||缺陷；局部Lipschitz函数近似凸↔Clarke次微分submonotone，有限维lower-C1；循环版为势函数结构。不能把一次缺陷写成平方、把有势函数当完整PPA稳定。根/独立反审重开关键式与Thm2，详细循环由order实读。 |
| Rolewicz1999，DOI10.4064/sm-133-1-29-37，[出版社扫描](https://www.impan.pl/shop/en/publication/transaction/download/product/111120)，pp29–31式1–7/Prop1；Daniilidis–Malick2005 DOI10.68381/jca12022，[刊本](https://journalofconvexanalysis.com/articles/jca12022/jca12022.pdf?v=2)，Defs2.1/2.2/2.4、Thm3.1–3.2 | 一般alpha(·)原变量模与lower-C1,alpha已明确出现。由primal分工下载并目读；公共reader失败不被写成全文缺失。仅借一般模定义和结构接口，不认定所有general-D理论已有或本库首创。 |
| Combettes–Pennanen，[sicon3作者稿](https://pcombet.math.ncsu.edu/sicon3.pdf)，DOI10.1137/S0363012903427336，Def2.2/Lem2.4/Thm3.1/4.3；BMW，[1902.09827v1](https://arxiv.org/pdf/1902.09827v1)，Def2.3/Lem2.7/Thm2.16/Prop3.13(v)；刊本 DOI10.1007/s10107-020-01500-6元数据 | 逆图shift、单值/coverage/averaged参数和自然NLP入口已有；CP球内选择不等于完整远端fiber排除；BMW原文v1的个别文字不调用。完整精度及版本限制见inverse报告。 |

旧[Spingarn作者定义](canonical/spingarn_author_definitions.md#sp-first-order)仍按1980稿/1981报告身份调用；1982正式mapping全文未取得。Banach2007 DOI10.1016/j.jmaa.2006.07.076、Ngai–Penot2007与Langenberg2010未读全文时不导入其定理。

**本轮推导与价值边界。** 2010同类换参降低“LT新类再由我们一般化”的叙事权重，不否定LT收敛定理。diag同算法和GU3完整多值例证明标量反射/EB包络可严格损失方向关联；逆高阶余量例只点收敛且长度∞，不能全面替代物理长度合同。一般D若仅保两范数与独立残差界仍可虚构输出组合。GU候选、来源事实和外部首创保持分开；没有新Claim或主稿升级。


<a id="lit-unified-ppa"></a>
## 联合次单调 PPA：经典输入与本批推导的边界

本批 [C277–C284](topics/unified_ppa/README.md) 的有限前缀、望远镜、Fejér、负型核、Kirszbraun、degree、Kakutani 与 LMI/S-procedure 分开标注；不以统一语言宣称发明这些机制。公开优先性仍未穷尽，模型级常数或独立证明也不自动产生首创权。

| 一手固定版本 / 定位 | 实际使用的事实和条件 | 本批映射与限制 |
| --- | --- | --- |
| Azagra–Le Gruyer–Mudarra，Kirszbraun's theorem via an explicit formula，[1810.10288v3](https://arxiv.org/pdf/1810.10288v3)，2020-04-21，Thm2 PDF p.3；DOI [10.48550/arXiv.1810.10288](https://doi.org/10.48550/arXiv.1810.10288) | 任意两个实Hilbert空间、任意源子集的Lipschitz映射可保持原常数扩张；不保任意额外像/zero/势约束 | coverage分工实读固定PDF及证明，root核官方版本元数据；本库 [HE](canonical/holder_extension.md#he-extension) 已有同条件导入。C280先自证正测度差核并建立Hilbert商嵌入，矩阵版允许H奇异；不是把该经典扩张认作新机制。root本次在线PDF读取得到工具错误，不倒写为root全文取证 |
| Evens–Latafat–Patrinos，[2312.06540v1](https://arxiv.org/pdf/2312.06540v1)，2023-12-11，Def1.2、Prop4.2/4.3、Cor4.6、Def4.7、Prop4.8及§4 | 已有对称可不定矩阵(M,R)半单调，线性算子的LMI、逆/乘积/和及拉回规则；需要各自矩阵range门 | raw分工逐项实读，root重开v1及新版确认编号不同。C279保存signed非线性余项及同锚分解；C280的Q>0/H>=0同参数完成为本批独立推导，不据未搜到等式宣布公开first |
| Evens–Pas–Latafat–Patrinos，[2305.03605v2](https://arxiv.org/pdf/2305.03605v2)，2024-05-06，Def2.1、AssumptionI、Thm2.4/Cor2.5、Thm2.13 | 固定PSD预条件、oblique weak Minty、完整resolvent coverage及参数门；物理点输出另有单值连续桥，subregularity分支已有 | C277的普通有限维零锚能量及参数字典保持源优势，不冒称包含全部PPPA、shadow或weak convergence范围。C284任意旋转一致SPD反例不反驳来源固定预条件结论；变量核新目标须跨步约束 |
| Luke–Tam 正式稿，[DOI原文](https://pubsonline.informs.org/doi/pdf/10.1287/moor.2025.0863)，Def2/Prop4/Assumption2/Thm2；Otero–Iusem2010作者稿接口见[上一轮固定比较](#lit-submonotonicity-routes) | tied二次损失与反射Lip的精确关系已有；包含coverage、指定同窗及兼容门 | C277保原始二次条件作为入口；非线性RL只是另一入口，不能仅凭名称把矩阵/逆图优势抹成一个L常数。OI同类早期源与LT思想使用分开评价 |

本批曲管 reach 的空球估计、两步终止的跨步信息障碍、极大整数层预算反例、变化SPD的明确发散和各模型sharp误差门均给自足解析证明；没有用搜索摘要代替包含关系。正测度门不可删：函数非负不推出条件负定。自然应用、全域曲零远根屏障、有限状态合成与一般奇异核oracle仍是开放目标。

<a id="lit-c287-v2"></a>
## C287-v2：紧非 Dini 绕行的相邻一手文献与范围

**Paper fact（直接读取）**：Absil–Mahony–Andrews, *Convergence of the Iterates of Descent Methods for Analytic Cost Functions*, SIAM Journal on Optimization 16(2), 531–547 (2005), DOI [10.1137/040605266](https://doi.org/10.1137/040605266)。官方摘要说明其对象是解析代价函数下满足自然下降条件的数值下降算法，并以 Łojasiewicz 机制推出单一极限点；关键词明确包含 Mexican hat。它不是固定完整 PPA，也不提供本库的反射 RL、真实残差或精确法向距离收缩。

**Paper fact（直接读取）**：Daniilidis–Drusvyatskiy, *Sweeping by a tame process*, [arXiv:1412.8581](https://arxiv.org/abs/1412.8581)，后发表于 Annales de l'Institut Fourier 67 (2017)。摘要结论是半代数或更一般可定义 sweeping 过程的有界轨道具有有限长度；对象是连续时间 sweeping，不是本库通过同胚反演得到的离散完整 PPA。

**Interpretation / comparison**：上述文献分别提供解析下降的单点收敛背景与可定义连续时间有限长度背景；它们不覆盖 C287-v2 的离散完整 PPA、局部同尺度全对 RL、紧圆聚点集和非 Dini 角预算的合取。有限检索未找到同时具备这些对象的直接先行，但该结果不等于全球优先认证。C287-v2 的自然单调/次微分实现仍是开放义务。

<a id="lit-hj-fne-2026-11-15"></a>
## LIT-HJ-FNE-2026-11-15 · C303/C306 直接先行接口

| 一手来源与定位 | Paper fact | 本库映射与限域 |
| --- | --- | --- |
| Horsin–Jendoubi, *Non-genericity of initial data with punctual \\(\\omega\\)-limit set*, Archiv der Mathematik 114 (2020), DOI [10.1007/s00013-019-01377-8](https://doi.org/10.1007/s00013-019-01377-8)，Remark 3；构造式 (5)–(8)；边界符号见 §2.2 | Remark 3 明确：一阶圆形例可沿二阶系统得到二维初始子流形，但开相空间非收敛盆域仍被作者称为 open；构造使用 \\(\\gamma_1,\\gamma_2\\)、\\(f=e^{-\\vartheta^2}\\phi(1-\\Pi)\\) 及足够大角度的边界内向符号。 | C303 只把这一精确 open problem 转为候选并重构 bootstrap；[HJ 管估计引理](topics/path_dynamics/hj_tube_estimates_v1.md)补出导数/边界/Hessian 门。原文事实不等于 C303 已证明，也不提供 PPA/GPPA 离散桥；\(\\Pi\\) 的整个闭管尾部分离须独立核对。 |
| HJ cutoff source gate（同一 HJ 来源，构造式 (8) 前后） | 原文明确列出 \(\theta_{\rm supp}\in(0,2\pi)\)、support 连通、包含 \(\gamma_1(0),\gamma_2(0)\) 为内点，并要求 \(\theta>\theta_{\rm supp}\) 时两条边界曲线不在 support；显式梯度式的负径向项还要求按 \(Y=-\nabla f\) 解释边界符号。 | [C303 cutoff 构造门](canonical/../c303_hj_cutoff_construction.md)与[HJ source audit](audit/C303_HJ_SOURCE_AUDIT_2026-11-15.md)给出窄正轴 dumbbell 与 \(X/Y\) 身份审查；Π 正则/值域、HJ \(\beta\) 身份、闭 lift/injectivity 仍为 source-conditional obligations。 |
| C303 priority audit（generic inertial PPA 与 Horsin–Jendoubi 离散二阶工作） | generic inertial PPA/resolvent 模式和隐式二阶梯度收敛方案已有一手先例；这些工作不含 C303 的 HJ shrinking tube、EP1–EP8、共同开集 \(\omega=S^1\) 非收敛桥。 | [C303 priority audit](audit/C303_PRIORITY_AUDIT_2026-11-15.md) 将新颖性中心限制为完整 HJ 离散开盆定理；EP/W 局部引理的优先性保持 provisional。 |
| Bërdëllima–Lauster–Luke, *\\(\\alpha\\)-Firmly nonexpansive operators on metric spaces*, JFPA 24:14 (2022), DOI [10.1007/s11784-021-00919-4](https://doi.org/10.1007/s11784-021-00919-4)，Prop. 4(ii), Thm. 27, Thm. 30 | 在 \(p\\)-uniformly convex 空间中，点态 firmly nonexpansive 的固定点不等式给出步长耗散；Thm. 27 给无率收敛，Thm. 30 在 gauge metric subregularity 下给定量收敛。 | C306/F102 的候选把额外 \(d(Jx,S)\\le qd(x,S)\) 直接与 Hilbert Fejér 恒等式组合，得到几何级数有限长；因此曲管几何不是新的收敛机制。短弦障碍还在对象层面排除正维紧无边界固定流形；不能把该文的定理无条件外推到多值或离域分支。 |

<a id="lit-lmz-gmsr-2026"></a>
## Li–Mordukhovich–Zhu 2026：广义 metric subregularity 与 KL 框架

**Paper fact（正式 metadata/abstract 已核；定理级以 arXiv:2406.13207v1 为准，正式版未知）：** Guoyin Li, Boris Mordukhovich, Jiangxing Zhu, *Generalized Metric Subregularity with Applications to High-Order Regularized Newton Methods*, Mathematics of Operations Research, DOI [10.1287/moor.2024.0570](https://doi.org/10.1287/moor.2024.0570)。出版社记录显示 online 2026-04-07；arXiv 为 [2406.13207v1](https://arxiv.org/abs/2406.13207v1)，提交日期 2024-06-19。预印本 v1 全文逐式核读了 Definition 3.1、Theorem 4.3–4.4、Theorem 5.1–5.2；出版社 PDF 在本环境只能取得摘要页，因此正式版与 v1 的逐页差异保持未核。

**规范抽取（以下定理编号均归属于 arXiv v1）：** Definition 3.1 用 admissible 函数 \(\psi\) 取代线性误差界；Theorem 4.3 用 asymptotically shrinking 的 \(\tau\) 和能量差递推给抽象有限长度；Theorem 5.1 在 (H1') 充分下降、H2 相对误差、H3、bounded level set、accumulation point、KL 以及 \(\phi,\beta\) increasing 和 \(\phi^{-1}(\beta(s)t)/(\mu_1s+\mu_2t)\) 的混合条件下导出有限长度；Theorem 5.2 还需要其 \(\xi\) 的 increasing/\(\xi(t)/t\to0\) 条件及 eventual surrogate-to-step 桥才能给出相应速率。该段被迁移到 [三目标报告](topics/next_stage_2026/target2_kl_finite_length.md)，不把摘要升级为证明，也不把一般非单调 PPA 自动写成次微分算法。

<a id="lit-two-step-ppa"></a>
## C319/C320 的可和性替代证明实验

- **Paper fact**：[Rockafellar 1976 原稿](https://www.ceremade.dauphine.fr/~carlier/Rockafellar1976.pdf)，准则 (A)、Theorem 1。绝对可和量是非精确近端输出的求解误差容差，并非原算法步长。对照 [Solodov–Svaiter 1999](https://pages.cs.wisc.edu/~solodov/solsva99Teps.pdf) Algorithm 3.1、Lemma 4.1、Corollary 4.2 与 Theorem 3.1：固定相对误差及校正更新给所有零点的平方距离下降和辅助步平方可和，再得弱收敛。
- **Paper fact**：[Combettes 2001](https://pcombet.math.ncsu.edu/ipa.pdf)，Theorem 3.11、Remark 7.5。准 Fejér 性与聚点判别推出点收敛；投影次梯度实例可用平方可和但不可和的步幅序列。 [LMZ v1](https://arxiv.org/html/2406.13207v1#S5) Theorem 5.1 的 (5.3) 改用解奇异化函数差，结论是有限长度。
- **本库推导**：[C319/C320](canonical/ppa_two_step_and_directional_residual.md#td-literature) 区分三类不同量。原普通 PPA 无 Solodov–Svaiter 的校正和全零点单调图，直接转接失败。对平方步长和发散的 C319 子类，标准正平方耗散不可能，因而以跨步符号相消和两步净位移势代替。该机制未作全球先行裁决。

<a id="lit-compensated-anchor"></a>
### C341/C342 的承重导入与先行边界

- **Paper fact**：[Rockafellar 1976 作者稿](https://sites.math.washington.edu/~rtr/papers/rtr066-MonoOpProxPoint.pdf)，印页 878 的 (1.5) 及紧邻说明：极大单调关系的正步长预解式全域且单值。[备用原文扫描](https://www.ceremade.dauphine.fr/~carlier/Rockafellar1976.pdf)。C341 只导入这条 Minty 覆盖事实，在有限维、非空完整零集、固定 \(\lambda>0\) 下自行证明真残差识别和点收敛；没有要求原 \(F\) 处处有值。
- **Paper fact / scope**：Combettes 2001，Theorem 3.11（作者稿 pp.12–13）给准 Fejér 序列的聚点与强收敛判别。这是共同证明后端的既有来源。C341 没有先证其一般补偿 \(h\) 产生 Definition 1.1 所需可和非负误差序列，因此不把该定理当作可直接代入的黑箱；本页链接的规范正文给独立的能量单调与聚点证明。
- **本库数学 / 先行性未判**：[补偿锚距条件](topics/common_structure/compensated_anchor_convergence.md) 的两条原预算导入、仿射切向预算和旋转族双门由原图直接推导。它们与 C277 的长度及全锚 Fejér 两条合同、C329 的宽 Gate-AT 均逐式比较，但这不等于对所有准 Fejér、Lyapunov 或其他公开理论的排除，也不是公开优先权认证。LT 导入必须另保留 [C340](topics/common_structure/lt_ball_localization_obstruction.md#lt-ball-counterexample) 的同球局部化反例。

<a id="lit-c320-prior"></a>
## C320/C321 与现有方向误差界的比较

- **最接近的原文**：Kruger, *Nonlinear Metric Subregularity*, §4.1 (22)–(23) 及 §4.4 Theorem 4.1，[全文](https://arxiv.org/pdf/1502.06159)；Valkonen, *Preconditioned Proximal Point Methods and Notions of Partial Subregularity*, Definition 4.2、Lemma 4.4、Example 4.6，[作者稿](https://tuomov.iki.fi/mathematics/subreg.pdf)。前者为原图值指定非径向函数并用斜率/余导数给判据。后者用加权平方距离定义部分次正则并证明 PPA 类算法的收敛。
- **边界**：[全文审查与定理稿](audit/C320_MANUSCRIPT_AND_PRIOR_ART_2026-11-18.md#m-prior-art) 另核方向次正则、相对误差界、各向异性/退化预条件和多步 Lyapunov。C321 同时给出原图生成的非径向尺度与支持方向检验，并严格分离完整固定线性观察，不能以此声称排除上述所有一般化理论或裁定首创。

<a id="lit-c322-native"></a>
## C322/C323 原算子路线

- **原模型及机制**：[Cucker–Smale，Emergent Behavior in Flocks](https://people.mpi-inf.mpg.de/~mehlhorn/SeminarEvolvability/CuckerSmale.pdf)，式 (4) 的原离散模型及式 (5) 的连续系统须分别比较。[Ha–Liu](https://sites.math.duke.edu/~jliu/pdf/Ha_Liu_CMS_2009.pdf) §3 以速度与通信权重原函数构造连续时间 Lyapunov。C322 的本库推导用右端点移位处理全隐式、证全根覆盖与衰减，并验证同图的标量球分离和选根分歧。[规范证明](canonical/ppa_native_alignment_and_transverse_test.md#native-alignment)
- **相关路线**：[Zeng](https://arxiv.org/pdf/2101.09180) 的非孤立 Newton 说明横向导数在根求解中的作用，更新为秩截断 Newton。[Goebel](https://webpages.math.luc.edu/~rgoebel1/publications/journals/Goebel13submission.pdf) 分开逐点吸引和一般集合吸引。[Evens 等](https://arxiv.org/pdf/2305.03605) Definition 2.1 使用固定锚斜弱 Minty；[C322](canonical/ppa_native_alignment_and_transverse_test.md#native-strict) 的本库测试排除此固定锚原图合同。公开优先性未核。

<a id="lit-monotonicity-regularity-bridge"></a>
## 单调性与正则性共同结构的一手入口

**LMZ 的直接转接。** [arXiv:2406.13207v1](https://arxiv.org/html/2406.13207v1) 的 Propositions 6.2–6.3 与 Corollary 6.5 首先用 KL 得到到 \([f\le f(\bar x)]\) 的距离界，借 weak separation 与所给局部极小/strict-saddle 条件识别近窗目标，再代入梯度残差。其 Definition 3.1 采用**距离端**的规范 \(\psi(d)\le C r\)；当 KL 指数为 \(0<\theta<1\) 时，Corollary 6.5 的 \(\psi(t)=t^{\theta/(1-\theta)}\) 等价于证明最后一行的**残差端**规范 \(d\le C' r^{(1-\theta)/\theta}\)，也就是本项目常用的方向。\(f(t)=t^4\) 的 \(\theta=3/4\)、\(r=4|t|^3\) 给出精确验算，距离端幂是 \(3\)，残差端幂是 \(1/3\)。两种写法相容。[v1 PDF，第 17–18 页](https://arxiv.org/pdf/2406.13207v1#page=17)。[MOR 出版页](https://doi.org/10.1287/moor.2024.0570)。Lemma 3.6 与 Theorem 3.7 另给凸外层、光滑满秩内层下的增长与次正则转接。Theorems 4.3–4.4 和 5.1 是各有前提的收敛分支。特别是 5.1 的结论仍为原空间有限长度。

| 一手材料与定位 | 可调用的内容及比对范围 |
| --- | --- |
| Bolte–Daniilidis–Ley–Mazet, *Characterizations of Łojasiewicz Inequalities*, Corollary 4 与 Remark 5。[AMS 正文](https://www.ams.org/journals/tran/2010-362-06/S0002-9947-09-05048-X/S0002-9947-09-05048-X.pdf) | 在完整度量空间及给定正水平带，解奇异化后的上图值映射的度量正则、子水平映射的 Lipschitz 性及斜率正下界等价。此映射的输出是能量水平，原始 \(\partial f\) 的输出是向量。 |
| Kruger–Luke–Thao, *About Subtransversality of Collections of Sets*, Propositions 1 与 3。[作者全文](https://arxiv.org/pdf/1611.04787) | 图与定值平面 \(\operatorname{gph}F,\ X\times\{\bar v\}\) 的相交次横截性刻画度量次正则，真度量正则对应横截性。原文 Proposition 3 使用最大积范数和局部点态量词。 |
| Ryu–Hannah–Yin, *Scaled Relative Graphs*, §3 式 (1) 与 §4。[作者全文](https://arxiv.org/pdf/1902.09788) | 同一复数图弦的实部读出符号、模长读出比率，平移和反演对应算子变换。这是全对、共轭对称的表示。以最近零点和法向投影限制图弦、或再做上半平面凸化，要另证目标和充分条件。 |
| Evens–Pas–Latafat–Patrinos, *Convergence of the Preconditioned Proximal Point Method and Douglas–Rachford Splitting in the Absence of Monotonicity*, Definitions 2.1 与 4.1，Theorem 2.4。[作者全文](https://arxiv.org/pdf/2305.03605) | 同一配对下界可带原变量和图值两个平方项。Definition 4.1 已有固定图点相对和全对版本，二次扇区式先去重。Theorem 2.4 还需斜弱 Minty 的参数与预解式条件。 |
| Mordukhovich–Phat, *Variational Convexity of Functions and Variational Sufficiency in Optimization*, Theorems 4.3–4.5。[作者全文](https://arxiv.org/pdf/2208.14399) | 变分凸性联系局部次微分单调性及 Moreau 包络的凸性；强版本须保留相应模及函数值过滤的图局部化。对一般 \(F\) 宜用作潜势图基准。 |
| Li–Meng–Yang, *Kurdyka–Łojasiewicz inequality and error bounds of D-Gap functions for nonsmooth and nonmonotone variational inequality problems*, §4 Theorem 4.1 与 §5。[正式全文](https://d-nb.info/1387710478/34) | 局部 Lipschitz 单值变分不等式的 D-gap 在给定方向性条件下给 KL 及误差界。算法用 D-gap 下降和 Armijo 线搜索。证明针对该间隙及其迭代。 |

**进一步的去重门。** [*Error bounds, PL condition, and quadratic growth for weakly convex functions*, Theorem 3.1](https://arxiv.org/pdf/2312.16775#page=8) 在 proper closed 弱凸函数和全局极小值集的合同下已给 EB 与 PL 的等价，以及增长系数超过弱凸系数时的受限割线等价。凸或弱凸的 \(q=1\) 常识结论不作为本轮新增。 [Pan–Liu](https://arxiv.org/abs/1812.00558) 以明确的临界值及近端正则条件比较 KL \(1/2\) 与次正则。支持亏损的幂阈值是另一项需要比较的定量主张。

**角度先行性。** [Quan–Evens–Sepulchre–Patrinos，正式全文](https://ftp.esat.kuleuven.be/pub/sista/ida/reports/24-153.pdf) 用 SRG 互证半单调和角度有界的算子类，且给出多值原器件例。[Quan–Bodard–Oikonomidis–Patrinos](https://arxiv.org/abs/2511.20209) 将 SRG 扩展到算子对的相对增量和非线性预解式。它们都属必须比较的近邻。此处上半平面的零锚法向凸包及与 C320 的对比属于本库试证，未作发表原创判断。


<a id="lit-c351-two-point"></a>
## C351 跨位置相容的最近先行与增量

- **Paper fact**：[Luke–Thao–Tam 2018 正式 PDF](https://pubsonline.informs.org/doi/pdf/10.1287/moor.2017.0898)，Theorems 2.1–2.2、Definition 2.5：almost averaged 方向违反量和 \(T-\mathrm{Id}\) 的 gauge metric regularity 已共同决定收缩。该通用思想不是本轮新意。[Luke–Tam 2025 正式全文](https://pubsonline.informs.org/doi/10.1287/moor.2025.0863)，Definition 2、Proposition 3、Assumption 2：原关系的二次次单调与线性真残差正则另有明确参数条件。C351 不引用其同球续接句，保留 C340 的对象边界。
- **此前本库推导**：[C315](canonical/rleb_residual_filtered_angle.md#rfa-strict) 已有给定 \(\omega\) 时的 \(q\le\kappa\inf\{t:(t+\omega(t))/2\ge\lambda r_F(y)\}\)。C351 的标尺取 \(\omega=W\) 后与它完全重合，不将这个下逆或下降再次称新。
- **本次精确增量 / 公开优先未定**：[C351 结构命题](topics/common_structure/two_point_scale_compatibility.md#two-point-characterization) 消去两套任意原模，反向重建同时极小的 \(W,Q\)，得到全部原边与完整纤维的跨位置必要充分相容；同一非线性参考尺度的两个恢复不能退化为只检验实际自身边。最小包络和下确界运算是证明工具，不单独主张新的序理论。以上限定支持结构原创的可能性，不构成穷尽公开文献的首创认证。


<a id="lit-discovery-distortion"></a>
## 方向发现的新素材：增量畸变、点态余导数与非关联图

这些材料用于提取本库尚未掌握的正向推导；不以其现成算法定理替代本项目原理论，不宣称已经形成 M 或严格扩张。

### 增量角度与非线性逆模

**Paper fact。** Kovalev–Maldonado–Wu, *Doubling measures, monotonicity, and quasiconformality*, Math. Z. 257 (2007), 525–545，DOI 10.1007/s00209-007-0132-5，[作者全文](https://www.math.ksu.edu/~dmaldona/papers/mathz.pdf)，Definition 1.2、Theorem 1.3。对 n≥2、凸域上的非恒定 δ-monotone 映射，条件
\[
\langle f(x)-f(y),x-y\rangle\ge\delta\|f(x)-f(y)\|\|x-y\|,\qquad 0<\delta\le1,
\]
推出在满足 2B 包含于该域的闭球 B 上的 η-quasisymmetry，η 仅依赖 δ。原文把该定理归于 Kovalev 的前作 Theorem 6；本次实际核读的是上述 2007 正文的完整陈述，不把该文冒充首创来源。

Kovalev–Onninen, *Variation of quasiconformal mappings on lines*, Studia Math. 195(3) (2009), 257–274，DOI 10.4064/sm195-3-5，[正式全文](https://www.impan.pl/shop/publication/transaction/download/product/89492)，Definition 1.3、Definition 2.3。正文列径向幂伸缩为 δ-monotone 的标准例；拟对称用三点相对距离的模定义。正向启发是通过增量几何控制逆畸变，而非先独立输入一个距离—残差界。

**范围及研究判断。** δ>0 比通常单调性强；全域非平凡拟对称映射为单值且单射，其零点至多一个。绝对残差模还需整体尺度校准，不能由无量纲角度决定幅度。本次没有取得一般多值、非孤立零集或原 RLEB 的转接，亦未把现成结论命名为新共同结构。与 C371 显式增益族的跨位置桥仅是可选问题，不指定为首攻，见[发现安排](topics/common_structure/ASSESSMENT.md#discovery-reset)。

### 点态余导数正定与方向／逆稳定的共同关系

**Paper fact。** T. T. A. Nghia, D. T. Pham, T. T. T. Tran, *On the Positive Definiteness of Limiting Coderivative for Set-Valued Mappings*, Set-Valued Var. Anal. 29 (2021), 283–300，DOI 10.1007/s11228-020-00547-z，[NSF 全文](https://par.nsf.gov/servlets/purl/10311240)。已实际核读 Theorem 3.6、Corollary 3.9、Example 3.5。对参考图点附近闭图且局部 hypomonotone 的 T，固定 κ>0，点态条件
\[
\langle z,w\rangle\ge\kappa\|w\|^2\quad
(z\in D^*T(\bar x\mid\bar v)(w))
\]
等价于：对每个 ε>0，可缩小图邻域，使其中全部图点对满足
\[
\langle v_1-v_2,u_1-u_2\rangle
\ge\kappa\|u_1-u_2\|^2-\varepsilon\|v_1-v_2\|^2,
\]
并有相应右端邻域覆盖。Corollary 3.9 给强度量正则，局部逆的最优 Lipschitz 模至多 1/κ。Example 3.5 表明这不必恢复局部单调性；其参考右端为 (0,1)，不是零点，不能不平移就套用零点 PPA。

**范围。** 该文的局部 hypomonotonicity 不可省略。κ>0 的全对关系使局部零点唯一，不能直接涵盖一般非孤立目标。这里记录的是同一局部对象给方向及逆稳定的已知正向桥，不宣称它优于本库现有 RLEB。新的非二次、退化或可多值延拓目前仅为研究问题。

### Bipotential 作为原模型入口

**Paper fact。** Buliga–de Saxcé–Vallée, *Non Maximal Cyclically Monotone Graphs and Construction of a Bipotential for the Coulomb's Dry Friction Law*, J. Convex Anal. 17(1) (2010), 81–94，[正式全文](https://journalofconvexanalysis.com/articles/jca17007/jca17007.pdf)，§5 给 Coulomb 摩擦的显式非分离 bipotential。de Saxcé, *Modelling contact with isotropic and anisotropic friction by the bipotential approach*, DCDS-S 9(2) (2016), 409–425，[出版社页](https://www.aimsciences.org/article/doi/10.3934/dcdss.2016004)，说明该方法面向非关联多值本构图，并由双势等号集表示原图。

**范围。** 共同双势表示不等于单调、真残差正则或原 PPA 收敛。若继续，必须在明确的有限维物理平衡算子上量化非分离交叉项，不能只交存在表示或换成另一个预测校正算法。目前只列为备用原模型来源。

<a id="lit-compensation-trials"></a>
## 强弱补偿的技术迁移：联合几何、原弦余项与供给尺度

完整的 25 项入口、核读深度和 10 项实际代入见[技术试验页](topics/common_structure/compensation_trials.md)。下面只登记承载本轮核心联系的原文位置，不把工具的已知性当作否决理由。

- **联合增益与相位，Paper fact。** Liang–Zhao–Qiu, *Feedback Stability Under Mixed Gain and Phase Uncertainty*, [arXiv:2404.05609v1](https://arxiv.org/html/2404.05609v1)，§II-A、§III-A 使用 Davis–Wielandt shell 保留同一向量上的方向和幅度信息。其 LTI 鲁棒稳定性定理未导入原多值 PPA；本页试验一直接重构实联合集合和原步净收益，说明独立取最坏可能丢失关联。
- **Carlier 余项，Paper fact。** Bauschke–Singh–Wang, *On Carlier's inequality*, [arXiv:2206.14872v1](https://arxiv.org/pdf/2206.14872)，式 (6)、§2、Theorem 4.5、Corollary 7.4。该文给 Fenchel–Young gap 的近端残差平方下界、原/逆参数交换及循环单调强化。本库 C376 给带指定原/逆 Bregman 差的精确代数分解。Corollary 7.4 的递推固定 x、更新对偶锚，不是本项目原 PPA；可和性不能直接照搬。一般非单调全图 gap 对负线性图可无穷，有限尺度亏损仍待构造。
- **畸变到残差的直接转接。** 上一节已有的 δ 单调来源此次按 [Kovalev–Maldonado–Wu arXiv v2](https://arxiv.org/pdf/math/0611110) Definition 1.2 / Theorem 1.3 再核：凸域、n≥2、非恒定、0<δ≤1、2B⊂Ω；η 只依赖 δ。C375 在认证闭球内以一个实际非零参考值校准出 m/η(R/t)，另给产品型非孤立零集提升。一般多值或任意零集尚未导入。arXiv v2 引前作 Theorem 4，刊本引用编号不同，不混淆版本。
- **交叉能量，Paper fact 与迁移分开。** Dolbeault–Mouhot–Schmeiser, [arXiv:1005.1495v1](https://arxiv.org/pdf/1005.1495)，§1.3、H1–H4、Theorem 2 用修正能量联系微观耗散与宏观控制。本次原 PPA 的 2×2 矩阵恒等式另行证明，不将连续动力学原文直接用作离散定理。
- **供给重标度，Paper fact。** Sontag–Teel, *Changing Supply Functions in Input/State Stable Systems*, [作者版本](https://sontaglab.org/FTPDIR/tn950112.pdf)，1995，Theorems 1–2 / §II，以 W=ρ∘V 改变连续系统供给对，自由度有零附近与无穷远阶限制。本库另证离散凸重标度的有限接口。Nešić–Teel 2001 的离散版本本轮仅定位元数据/摘要，未导入正文定理。
- **一般模加权合成，Paper fact。** Dashkovskiy–Rüffer–Wirth, [arXiv:0901.1842v2](https://arxiv.org/html/0901.1842v2)，§5 Definition 8 / Theorems 9–10 由指定小增益假设构造 Ω-path 及最大加权储能。试验九另证两观测的一般模离散接口，并核对原 RLEB 已有的小增益组合；后者不作为本轮新发现。
- **测试方向与正则，Paper fact 与初试。** Ciarlet–Jamelot, [arXiv:2410.14444v1](https://arxiv.org/pdf/2410.14444)，§2 Definition 1 / Theorem 1 回顾 T-coercivity 与线性变分适定性的关系。本次全纤维测试到真残差的 Cauchy–Schwarz 推导自足；T 与原 PPA 的兼容仍缺。未取到的更早论文不能被称为已精读。

**解释及状态。** 这些已知技术提供不同的可迁移动作，不是完整 M 已存在的文献证明。本次新增的是在本项目原对象上的明确初试、所得公式和断点；不认证全球新颖性。来源访问失败不否定数学方法。


## 强弱补偿的第二批技术接口

[28张技术卡及核读深度](topics/common_structure/compensation_methods_2.md)同时保存具体原步代入和12项初试。以下为主要文献事实，不把作者原算法换成本项目原PPA。

- **非线性函数插值，Paper fact。** Chill–Sharma–Srivastava, arXiv:2206.13400v1，[原文](https://arxiv.org/pdf/2206.13400)，Example3.3、§3.1、Theorem4.1(a)及证明。K的一端是原多值纤维的最小范数，另一端是空间距离；m-accretive/type-ω范围内与resolvent位移双侧比较。C377的Hilbert常数、一般全对RL和EB下剖面另行证明。
- **强逆正则与扰动余量，Paper fact。** Dontchev–Rockafellar, *Regularity and Conditioning in the Variational Analysis of Solution Mappings*，2003-08-29修订，[作者稿](https://sites.math.washington.edu/~rtr/papers/rtr191-RegularityConditioning.pdf)，§4 Definition4.1、Theorems4.2–4.3。强正则对应局部单值Lipschitz逆，小扰动使其模按倒数余量变化。C378只用该逆结构，原步Banach构造另证；次正则不自动具有相同稳定半径。
- **局部凸化保持相关图块，Paper fact。** Drusvyatskiy–Lewis 2013，[作者稿](https://people.orie.cornell.edu/aslewis/publications/13-tilt.pdf)，Theorem3.3及Examples3.4–3.5。局部极小、次微分连续和相应prox-regular条件承重；不能将任意原图凸化后假称完整纤维不变。Rockafellar 2019 [variational convexity](https://sites.math.washington.edu/~rtr/papers/rtr251-LocalMono.pdf) Definition2/Theorem1及Khanh等 arXiv:2208.14399v2的Moreau包络刻画为同一家族补充。
- **激发单调性，Paper fact。** Rockafellar 2019，[作者稿](https://sites.math.washington.edu/~rtr/papers/rtr252-Decoupling.pdf)，Definition1、(1.10)–(1.11)、Theorem2。原算法经过partial inverse、localization和rescaling；本项目仅迁移定向支付思想，并用Schur补重构有限维阈值。
- **Sharpness支付负曲率，Paper fact。** Davis–Drusvyatskiy–MacPhee–Paquette arXiv:1803.02461v1，[原文](https://arxiv.org/pdf/1803.02461)，Assumption A/Lemma2.1。原文为弱凸sharp函数的subgradient方法；C380的完整原近端捕获另证，不借用原文算法结论。
- **自收缩曲线，Paper fact及受限导入。** Daniilidis–David–Durand-Cartagena–Lemenant，[作者存档](https://arxiv.org/pdf/1211.3227)，Theorem3.3、Proposition4.16。有界自收缩曲线在有限维有限长；本页先以非空argmin证明凸原PPA折线有界，再导入曲线定理。不导入旧PDF Theorem4.17的宽泛陈述，不推广至任意极大单调原图。
- **其余接口的证据门。** 弱/超Poincaré、一般插值、弱观测、非线性Nash、非线性图稠密性、有限步Lyapunov、集值储能等的具体一手位置见报告表。Robinson一致定向、Matrosov和Plastock积分逆本轮只到摘要层，不作定理导入；Laila–Nešić离散IOSS稿的部分公式编码不清，也未逐式引用。


- **逆关系三种稳定性。** [Dontchev–Rockafellar](https://sites.math.washington.edu/~rtr/papers/rtr191-RegularityConditioning.pdf) Theorems 2.2、3.2、4.2 分别给度量正则与逆 Aubin、次正则与逆 calmness、强度量正则与局部单值 Lipschitz 逆的刻画。[Aragón Artacho–Mordukhovich](https://rua.ua.es/dspace/bitstream/10045/29037/1/2011_Aragon_Mordukhovich_JGlobalOptim.pdf) §4、(4.1)–(4.2) 区分强正则与强次正则，并研究逆图局部化。C382 的角度门及原近端证明为本库推导。


## 平面几何与两锚

[来源与转接表](topics/common_structure/euclidean_two_anchor_geometry.md)核对 Euclid I.24、II.12–13、III.31、III.35–36 及中点、反演和支撑圆路线。C383–C386 的原 PPA 命题有自足证明。Federer §4.8 是正向投影延伸与 reach 的背景，不用于从唯一投影推出反向空球。

## DD1 的原文先例与量词比较

详细变量对应、原文位置及检索边界见 [DD1 公开先例核查](novelty/DD1_PRIOR_ART_2026-11-20.md)。

- **Paper fact。** Otero–Iusem [2010 预印本](https://webdoc.sub.gwdg.de/ebook/serien/e/IMPA_A/672.pdf)，Definition 2、Theorem 3、Corollary 3、Remark 3（pp.8–9）给全点对半单调下的 resolvent 根式 Lipschitz 常数。取 \(r=2\sigma/(1+2\sigma)\) 恢复 DD1 第一步长根式是本库换参，不是原文陈述 DD1。
- **Paper fact。** Luke–Thao–Tam [MOR 2018](https://pubsonline.informs.org/doi/pdf/10.1287/moor.2017.0898) Theorem 2.1、Lauster–Luke [2021](https://link.springer.com/article/10.1186/s13663-021-00698-0) Corollary 19 后讨论，已有非扩张性缺陷由误差界补偿的机制。Luke–Tam [2025](https://pubsonline.informs.org/doi/pdf/10.1287/moor.2025.0863) 式(30) 是相同平方下降前提，Assumption 2(d)(ii)/Theorem 2 用较保守参数门；不据因子比较宣称完整局部定理互相涵盖。
- **Paper fact。** Alcantara, [arXiv:2611.20523v1](https://arxiv.org/html/2611.20523v1)，官方记录 2026-11-16 提交；Proposition 3.4 证明式(11) 后及脚注 1 给 \(m_\varepsilon(\beta)\)，Remark 3.5（p.11）明写普通 PPA 平方因子 \((1+2\nu)h^2/(1+h^2)\) 及 \(2\nu h^2<1\)。换 \(h=\rho,\nu=\sigma\) 即 DD1 第二分支；第一分支可由其单步估计重建是本库推论。完整分段锐门与最近零锚类的边界实现未在本次实读来源定位，首创性未决。

<a id="lit-dd2-extension"></a>
## DD2 函数反演、松弛和分裂的逐项来源

| 原文及位置 | 可直接导入的对象 | DD2 的独立数学义务 |
| --- | --- | --- |
| [Lauster–Luke 2021](https://doi.org/10.1186/s13663-021-00698-0)，式 (18)–(19)、Theorem 16(b)、Lemma 17、Corollary 19 | 指定比较迭代并反求输入位移误差界。可和比较迭代用于点收敛和步长预算，作者也明确讨论补偿。 | C400 是输出真误差界固定后反求最近锚缺陷的两个精确分支。C401 使用同一实际步平方耗散和可积势。不能单列「一般比较函数、可和迭代或补偿思想」作为首创。 |
| [Alcantara v1](https://arxiv.org/html/2611.20523v1)，Propositions 3.1、3.4 | 全锚方向松弛、Fejér、平方和、加权向量平均与最佳残差。线性输入和剪切输出误差界给不同比率。 | C402 直接给净余量逼近零的函数长度门及尖锐极限。C403 保留两端误差界和最近锚几何，包括过松弛额外输出锚约束。加权平均向量和平均点的真残差是不同结论。 |
| [Drusvyatskiy–Lewis 2018](https://doi.org/10.1287/moor.2017.0889)，[作者原文 Theorem 3.4，(3.8)–(3.9)](https://people.orie.cornell.edu/aslewis/publications/18-error.pdf) | 有限维闭凸目标的同一子水平集内，原次微分真残差界与近端位移误差界等价。位移除以步长 \(t\) 后，正向常数从 \(L\) 到 \(L+t\)，反向可保留 \(\widehat L\)。论文结合二次增长和近端梯度给出可验证的线性收敛条件。 | 两端误差界之间的联系与算法用途已有实质研究。 |
| [Luke–Tam，§4 Lemma 1](https://doi.org/10.1287/moor.2025.0863) | 在文中解集、工作域及预解式输出位置前件下，原算子度量次正则推近端位移映射的度量次正则，常数为 \(1+
ho/\lambda\)。 | 一步包含式配三角不等式的输出到输入传递属于已有结果。 |
| [Alcantara v1，Proposition 3.4、Remark 3.5 和 Lemma 4.14](https://arxiv.org/html/2611.20523v1) | 输入与剪切输出的线性误差界分别作局部线性收敛前件。证明结尾给输出到输入的传递，并指出直接用输出界能给更紧的收缩因子。Lemma 4.14 还研究值域受限原算子向输入和剪切输出的两条传递。 | 对两个位置、常数和速率的比较已有详细基线。C423 的独立发现限于非减逐边模型的精确最小值恒等式和连续非单调输入模的指定尺度完整图增益。 |
| 同文 Propositions 4.1–4.2、4.5、Lemma 4.8、Theorems 4.10–4.12、Lemma 4.14、Corollary 4.15 | 约化恒等式、零值识别、有界影子与一点恢复。Lemma 4.14 给在恢复与范围受限图假设下的线性误差界传递。 | C404 从全投影纤维取真残差，通过近极小图值的 lift 局部化传一般模，并给原空间路径长度的尖锐反例。投影目标闭性与原空间唯一纤维分别核验。 |
| 同文 Theorem 5.1、§6，及 [Evens–Latafat–Patrinos](https://arxiv.org/abs/2312.06540) | 临界 CP／DR 的全图一点恢复。Evens 等通过分量构造斜弱 Minty 模，Alcantara §6 提出保留非零 \(U\) 的分量计算。 | C405 的完成平方公式、实际 DD2 分量条件及两个慢收敛例各有核对范围。最优位置／图值模及变步长非分离模型仍待查。 |
| [Li–Mordukhovich 2012](https://web.maths.unsw.edu.au/~gyli/papers/lm-subreg12final.pdf)，Theorem 7.3(i)；[Wang–Li–Ng 2023](https://doi.org/10.1137/22M152147X) 摘要 | 固定步极大单调 Hölder PPA 的距离率，以及极大单调非精确 Hölder PPA 的定量结果。 | C401、C406 的比较重点为负缺陷的实际吸收、同一图上的真实路径长度与误差边界。2023 年稿的精确误差类与长度需读全文。 |
| [P0 逐式先行性审查](audit/DD2_P0_PRIOR_ART_2026-11-21.md)（固定基线 `d6ecad7`） | 实读 Lauster–Luke 2021 式 (18)–(19)、Theorem 16(b)、Lemma 17、Corollary 19，Alcantara Proposition 3.4/Remark 3.5，及 Li–Mordukhovich 2012 Theorems 7.2–7.3。 | 逐项记录输入/输出残差、全锚/最近锚、固定/函数缺陷和有限长度量词。报告只给“本次实读版本未定位等价定理”的边界，不作全球首创认证。 |

<a id="lit-dd2-selection-evidence"></a>
## DD2 正文选材的一手依据与已知边界

下表只登记原文提出或已证的事项，以及本仓库作出的具体对照。任何未核穷的优先性均保留。

<a id="lit-dd2-alternative-length"></a>
### 不依赖 DD2 指定距离势的两条已知机制

- **Paper Fact：有限维自收缩。** Daniilidis–David–Durand-Cartagena–Lemenant，[arXiv:1211.3227v1](https://arxiv.org/pdf/1211.3227)，2012-11-14唯一存档版；式(2.2)、Definition2.1（印页5）按总变差定义长度和归一化平均宽度，Definition2.5（印页6）允许不连续的区间参数曲线；Theorem3.3、式(3.5)（印页9）给长度至多维数常数乘轨迹闭凸包的平均宽度。其证明式(3.6)使用未来凸包宽度差。**本库转接**：[C463](topics/common_structure/compensation_methods_2.md#self-contracted-tail-boundary)独立证凸原近端的阶梯曲线自收缩、全锚有界及尾界 \(2C_nt_k\)。原文 Proposition4.16（印页22）为折线对照，不作必需前提；不导入旧 Theorem4.17 的更宽收敛措辞。本库 \(\ell^2\) 完整凸二次反例独立证明不能删有限维，不认定其优先权。
- **Paper Fact：KL 的完整前件。** Attouch–Bolte–Svaiter，[作者稿](https://bolte.perso.math.cnrs.fr/MPA.pdf)，2010-12-15、2011-07-21修订；Definition2.4（PDF第7页）、§2.3 H1–H3（PDF第8页）、Theorem2.9（PDF第12页，均从1计）给二次充分下降、输出 limiting 子梯度相对误差及函数值相容聚点，加该点 KL 后的有限长和临界点收敛。不要求 f 在其域连续，也不要求在该定理前先有整个轨道有界。**本库转接**：[C464](canonical/ppa_nonlinear_gauge_and_coupled_obstruction.md#exact-prox-kl-value-bridge)用固定步全局极小化直接证明H1/H2，前驱比较聚点证明H3，再自足锁住KL邻域求和；不将非凸驻点 resolvent 代替全局极小解关系，不将自身近端固定点等同全局极小点。

<a id="lit-dd2-design-baselines"></a>
### 方向、参数和精度设计的新增比较入口（2026-11-21）

本表服务[五组设计任务](manuscripts/dd2/DD2_outline_and_pro_handoff.md#dd2-design-task-packages)。本轮核实了下列问题确有一手研究依据，未完成拟得新定理的全先行性排查。论文事实、研究解释和未来验收分开。

| 来源与本轮实读位置 | Paper Fact | 对新任务的解释及仍需核查 |
| --- | --- | --- |
| Tuomo Valkonen, *Preconditioned Proximal Point Methods and Notions of Partial Subregularity*, JCA 28 (2021), 251–278；[期刊页摘要](https://journalofconvexanalysis.com/articles/jca28017/)；[作者稿](https://tuomov.iki.fi/mathematics/subreg.pdf)，标注 revised 2020-02-28，实核摘要、§1、§3–§4 的入口，特别 Definition 4.2 附近；旧 C320 文献记录另定位 Lemma 4.4、Example 4.6。 | 提出部分强次单调和部分度量次正则，研究两者关系，并用于原始—对偶算法的线性收敛。 | 部分／方向正则本身已有先例。G 包须逐定义匹配 DD 的最近输入锚、函数型缺陷和完整真残差，交严格同对象收益；不能仅凭论文主题接近断言新 G 定理已被覆盖，也不能声称方向分解首次提出。 |
| Thomas Pethick, Ioannis Mavrothalassitis, Volkan Cevher, *Efficient Interpolation between Extragradient and Proximal Methods for Weak MVIs*, ICLR 2025；[正式摘要](https://proceedings.iclr.cc/paper_files/paper/2025/hash/7f44f98e5e70dea605d0c5baca231c58-Abstract-Conference.html)、[正式 PDF](https://proceedings.iclr.cc/paper_files/paper/2025/file/7f44f98e5e70dea605d0c5baca231c58-Paper-Conference.pdf)，实核摘要、§1、表1及 §7 入口。 | 对 Lipschitz 弱 Minty 类给误差修正的非精确近端方法，自动选择近端精度，研究完整所述参数范围的复杂度及额外条件下的线性收敛。 | 允许误差、参数和精度选择已有直接先例。E/L 包必须逐式核该方法与 DD 实际更新是否一致、误差 oracle 和复杂度计数是否相同。本轮没有把摘要里的参数范围当成原始无修正 PPA 的通用保证，也未认证新的 DD 结论超越其主定理。 |
| Meng Lu, Zheng Qu, *An adaptive proximal point algorithm framework and application to large-scale optimization*, [arXiv:2008.08784v2](https://arxiv.org/abs/2008.08784v2)，2021-02-25；[全文入口](https://arxiv.org/html/2008.08784v2)，本轮实核摘要与版本信息。 | 在误差界条件下研究 PPA 及非精确扩展，提出按可实施条件更新近端正则化参数的 AGPPA，并分析线性收敛及优化复杂度。 | L 包的新意不能是“也能自适应”。拟得非单调函数补偿规则须另核其精确定理和全部前件；本轮没有完成该全文的定理级对照，不能直接作严格分离结论。 |

下面原选材表中的 Alcantara、Evens 以及复合半单调框架继续是 C/A 包基线。用户提供的新方案与检索摘要都是选题线索，不替代原文定理及其适用条件。

| 一手来源 | 论文事实与当前 DD 对照 |
| --- | --- |
| [Luke–Tam，刊本 §1、定理 2、式 (28)–(30)、§5](https://pubsonline.informs.org/doi/10.1287/moor.2025.0863) | 主定理结合局部次单调性与度量次正则性，给足够条件。DD 的比较对象是最近锚和输出真残差的精确反向补偿，见 C285、C430 和分支先行性审计。§5 明确提出以 \(-\|x\|_{3/2}\) 替换稀疏最小二乘中的 \(-\|x\|_2\)。C224–C227 的相关优化结果已有独立稿件，DD 本篇仍需交出独立的同模型轨道结论。 |
| [Alcantara v1，命题 3.4、注 3.5、例 4.7、引理 4.8 与 4.14](https://arxiv.org/html/2611.20523v1) | 输入和剪切输出次正则性是独立可用的备选前件。输出界局部推出输入界，直接使用输出界的收缩因子可以更小。例 4.7 与引理 4.8 研究投影解识别及核逃逸。引理 4.14 给原算子与 Lipschitz 恢复向约化正则性传递的充分条件。C423 的非单调输入模严格联合增益尚限指定尺度，作为附录对照。 |
| [Evens–Latafat–Patrinos，刊本例 5.4、§6，页 29–30](https://ftp.esat.kuleuven.be/pub/stadius/ida/reports/25-126.pdf#page=29) | 例 5.4 中直接分析所得图值模为 \((I/2)\oplus(I/2)\)，仅组合分量半单调证书得到 \((I/4)\oplus(I/4)\)。作者明确指出丢失线性、对称和分量的特殊代数恒等式。§6 问次微分结构能否给出更强的 CP 结果，另列不定预条件问题。[Banert–Upadhyaya–Giselsson 主定理](https://link.springer.com/article/10.1007/s11590-025-02250-0) 已给凸 CP 在 \(\theta=1\) 时 \(\tau\sigma\|L\|^2<4/3\) 的锐步长门。 |
| [Alcantara v1，定理 5.1、§6](https://arxiv.org/html/2611.20523v1#S6) | §6 明确提出保留并使用位置模 \(U\)。定理 5.1 在全图半单调和谱余量下证明一点 Lipschitz 恢复。C405 (S10) 给保留的充分方向。实际非分离 CP 的最优模和匹配收益仍待查。C433 是不同的定量问题，显示没有 Lipschitz 恢复时，同一完整约化图丢失何种原图误差模以及弧长。 |
| [Attouch–Bolte，定理 1 及后续讨论](https://bolte.perso.math.cnrs.fr/prox-loja.pdf)；[Daniilidis–David–Durand-Cartagena–Lemenant，命题 4.16 与定理 4.17](https://www.arisdaniilidis.at/SCC.pdf) | 前者在 Łojasiewicz 前件下给非凸近端有限长，明确把有限长视作对已有结果的强化。后者用自收缩性覆盖有界有限维凸近端轨道。C424 在一般非单调允许图上固定真误差模与缺陷主阶，研究剩余预算的长度充要性，不能将发散侧转授给凸优化。 |
| [Wang–Li–Hu–Li–Li，定理 4.1 证明 (4.1)–(4.5)](https://arxiv.org/pdf/2308.08735)；[Khanh–Mordukhovich–Phat–Tran，v2 定理 3.12](https://arxiv.org/pdf/2307.15596v2) | 前者有幂次次微分误差界向 Moreau 包络误差界的传递，同一 \(t\le s+\psi(s/\lambda)\) 在其幂次设定下已出现。后者以包络 KL 为假定研究弱凸 inexact PPA。C432 对任意全局极小近端选择直接由真误差模计算弧长势及留域界，再与 C424 的抽象发散端和驻留时间对照。[Liao–Ding–Zheng，定理 3.1、4.2、4.3](https://arxiv.org/html/2312.16775v3) 已研究弱凸正则条件关系及凸／弱凸 PPA 的线性结论。 |
| [Li–Pong，定理 1 的 (14)、定理 2 与注 2(i)](https://arxiv.org/pdf/1409.8444v5)；[Themelis–Patrinos，v4 定理 4.1–4.4](https://arxiv.org/html/1709.05747v4#S4) | Li–Pong 在所述小步长与 KL／半代数条件下给三个 DR 实际序列的有限长。Themelis–Patrinos 在单位松弛及第一项的负曲率模、梯度 Lipschitz 模均为 1 时的充分下降门要求 \(\gamma<1/2\)。C433 的两组见证都在 \(\gamma=1\) 的临界非 Lipschitz 近端区间，两个分量全局极小解仍唯一。此为本轮实读的对照范围。 |
| [Gribonval–Nikolova，非凸罚函数的近端刻画](https://doi.org/10.1007/s10851-020-00951-y)；[Taylor–Hendrickx–Glineur，定理 3.3、3.10、4.1](https://www.di.ens.fr/~ataylor/share/16m108104x.pdf) | 前者把非凸罚函数的一值近端选择刻画为某凸势的次梯度选择。后者给凸及光滑非凸函数的有限数据插值条件，并给凸 PPA 在指定步长和初始半径下的精确最坏函数值差。第 4 章要比较相同 DD 数据下真实完整窗的最坏距离下降。实现有限个取等边之后，完整真误差界、全部合法输出与零集身份仍有独立义务。 |
| [Alcantara–Dao–Takeda，v1 §1.1.2、§3–4](https://arxiv.org/html/2608.16609v1)；[Gorbunov–Taylor–Horváth–Gidel，ICML 2023](https://proceedings.mlr.press/v202/gorbunov23a.html) | 前者给半单调仿射约束复合包含的通用求解框架，含多算子线性耦合的建模范围。后者在负共单调及若干锚定前件中给 PPA、外梯度和乐观梯度的复杂度与取紧见证。已有广类算法及锐率应作为 Q20–Q22 和其他分裂候选的基线。DD 的应用任务须定量解释实际同一步的曲率、真正则性与耦合，而普通收敛转写只作支撑。 |


<a id="lit-dd1-robust-value"></a>
## DD1 停止精度的本轮价值复核

以下是 2026-11-21 实读原文后的范围记录，不是系统综述或优先权认证；本库 C455 的推导与文献事实分开。

| 原始版本与准确位置 | Paper Fact | 对本轮结论的限制 |
| --- | --- | --- |
| Solodov–Svaiter 1999，[作者 PDF](https://pages.cs.wisc.edu/~solodov/solsva99Teps.pdf)，Algorithm 3.1，印刷 pp.331–332；其后旋转例 pp.332–334 | 最大单调扩大图、相对平方残差预算及校正更新 \(x^+=x-cv\) 共同组成算法；同一容差若换为纯更新 \(x^+=y\)，可在四分之一转算子上发散。 | 真实图残差停止已有先例；纯更新与该算法的合同有差别，但差别不能当作新颖性证明。 |
| Buscaglia–Lotito–Parente–Solodov，[2025-08-08 作者稿](https://pages.cs.wisc.edu/~solodov/blps24VMprox.pdf)，§5，式 (5.1)–(5.4)、Theorem 5.1，PDF pp.17–18 | 对极大单调固定算子、受控 SPD 度量及可和相对输出误差 (5.2)，充分晚的每个此类序列可由其非对称 Algorithm 4.1 表示。 | 不能仅凭“无校正”排除所有混合/变度量表示；该定理也不直接给任意非单调最近锚或常系数纯更新结论。 |
| Pethick–Mavrothalassitis–Cevher，ICLR 2025，[正式会议 PDF](https://proceedings.iclr.cc/paper_files/paper/2025/file/7f44f98e5e70dea605d0c5baca231c58-Paper-Conference.pdf)，§6.2 Theorem 6.1 及 Appendix D.1；§7 Assumption 7.1/Theorem 7.3 | 作者在弱 Minty、Lipschitz 与分裂条件下给自动内层精度、内层次数分析及误差界下的线性收敛；更新包含误差校正。 | 精度自动选择、有限内层和误差界本身均不是本轮新贡献。尚未证明 C455 与此完整算法类的严格包含或成本优势。 |

**本库推导与 Interpretation。** C455 的 DD1 联合余量有独立证明，但 UI4–UI6 已提供其消元形式；C283 直接恢复其零缺陷线性公式和具体非单调模型的全部精度/参数区。对 C275 的较粗分离预算及 C406/I13 的部分严格系数改进不等于世界范围理论优势；真残差、最近/全锚、真实图/扩大图及实际更新都需保留。Wang–Li–Ng 2023 的全文逐条件比较未在本轮补齐，不能作排除判断。

<a id="lit-dd-operator-calculus"></a>
## DD1/DD2 · 从算子信息到函数型补偿与近端参数选择

2026-11-21 定向查新。对象固定为普通欧氏近端关系和 [DD2.1–DD2.5](topics/dd2/core.md#dd2-main-theorem)。输入尺度 \(t=d(x,S)\)，锚取 \(p\in P_S(x)\)，\(x-y=\lambda v\) 对应实际允许步。需要的锚定下界是 \(\langle x-y,y-p\rangle\ge\Phi_\lambda(t)\)。误差界在输出 \(y\) 评价，残差是 \(r_F(y)=\inf_{w\in F(y)}\|w\|\)。轨道结论还需覆盖、停留及相应长度条件。文献的符号只在下表中使用。

### 已定位的先行结果

| 一手来源及位置 | Paper fact | 与本问题的对应及边界 |
| --- | --- | --- |
| [Khanh–Lara, arXiv:2611.15151v1](https://arxiv.org/html/2611.15151v1#S3)，Definition 6、Propositions 11–13、Theorem 16、Corollary 17 | 固定锚 \(p\) 上的下界 \(\langle v,y-p\rangle\ge(\gamma/2)\|y-p\|^2\)，取 \(\gamma\ge0\)，对所有 \(y,v\) 成立。非负加权和在同一锚按权重相加，仿射拉回按最小谱值传递。开域、锚处值非空和弱半连续性（weak hemicontinuity）再加 \(\gamma>0\)，给唯一零点及全域真残差界 \(\|y-p\|\le 2r_T(y)/\gamma\)。 | 固定同锚的分量计算与线性真残差已有同一篇先例；即便各分量在锚处各自未取零，求和的内积规则仍成立。对 DD，固定锚是单点目标时的最近锚，正内积增长按输出尺度给出，可取零缺陷证书。一般的有符号输入尺度和非单点目标仍需核算。 |
| [Brito–Lara–Yuan, arXiv:2611.23997](https://arxiv.org/pdf/2611.23997)，Corollary 3.12、Remark 3.13、Theorem 5.5、Corollary 5.6，正文 pp. 13、26–27 | 对有鞍点的指定双线性耦合极小极大模型，在对角部分具有固定鞍点径向下界及 Condition (M) 时，对任意 \(c>0\) 有原近端点；正模另给精确步点收缩和全局误差界。有限维推论由两个部分函数的星拟凸模得到对应径向模。固定零锚负二次型下，在 (Z1)–(Z4) 任一拓扑值域框架内，统一覆盖区间 \(0<c<1/\gamma\) 为锐；作者也给出在该区间内发散的例子。 | 已有“分量数据 → 同锚内积增长与残差 → 原近端覆盖与收敛”的实际非单调模型。其锚由给定鞍点决定，正模为二次增长。相同模型、数据与保证应直接引用。 |
| [Ngai–Tron–Théra, *Metric Regularity of the Sum of Multifunctions and Applications*](https://arxiv.org/pdf/1304.7892)，Definition 3.1、Theorem 3.3，正文 pp. 14、17；[Durea–Strugariu 作者稿](https://optimization-online.org/wp-content/uploads/2015/01/4758.pdf)，Theorem 4.4，正文 p. 18 | 前者在完备度量定义域、Banach 值域、闭图、第一项度量正则模 \(\tau\)、第二项 Aubin 模 \(\ell\)、\(\tau\ell<1\) 下，提升映射有正则模 \((\tau^{-1}-\ell)^{-1}\)。若指定分解处另满足局部 sum-stability，该估计对完整和映射成立。后者用同类定量条件直接界定重合点距离，局部右端使用截断的两分量值集，条件全局化才移除截断。 | 取目标值为 0，前者可直接提供整体零集的线性 \(\psi\)，且保留完整和的真残差。局部 sum-stability 所要求的，是近参考点的小总图值能由参考分解附近的一对图值实现。局部截断残差一般较大，不能直接填入 DD 的完整真残差位置。 |
| [Kruger, *Nonlinear Metric Subregularity*, arXiv:1502.06159v2](https://arxiv.org/pdf/1502.06159v2)，§5.1 式 (46)、Theorem 5.1、Corollary 5.1、Example 5.1 | 式 (46) 对完整残差给 \(\tau d(y,F^{-1}(0))\le g(d(0,F(y)))\) 的局部形式；定量斜率判据使用单调且有规定可微性的模，例 5.1 给反余弦模。 | 在适用窗、完整零集及量词匹配时可引用 \(\psi=g/\tau\)；非幂 \(\psi\) 和一般模斜率判据已有。文中输入是整体图及其斜率，使用分量信息还需有可核的传递。 |
| [Mordukhovich–Ouyang, *Higher-Order Metric Subregularity and Its Applications*](https://optimization-online.org/wp-content/uploads/2014/07/4440.pdf)，Theorem 4.1；[Zheng–Ng, SIAM J. Optim. 2021](https://doi.org/10.1137/19M1309171)；[Ouyang–Zhang–Zhu, Applicable Analysis 2025](https://doi.org/10.1080/00036811.2025.2505614) | 前者的扰动定理覆盖强 \(q\) 次正则、\(q\ge1\) 和符合小量条件的单值扰动。后两篇刊方摘要分别给普通次正则的扰动稳定性条件和非光滑连续单值加项的模估计。普通次正则对任意小的 Lipschitz 或 calm 加项不具有统一的稳定性。 | 强次正则支使用相对指定点的估计。后两份此次只据刊方摘要登记，与 DD 的逐定理覆盖需取得全文再定，尤其是 2025 年直接研究加法扰动的论文。 |
| [Rolewicz 1999，式 (3)、Proposition 1](https://doi.org/10.4064/sm-133-1-29-37)；[Duda–Zajíček 2009，Theorem R、Corollary 4.5](https://journalofconvexanalysis.com/articles/jca16013/jca16013.pdf) | 一般的两图点距离余项已有先例。后者在开凸域上由半凸模 \(\omega\) 得到 Clarke 次梯度的支撑余项 \(a(t)=t\omega(t)\)。 | 可作为从函数原始数据估算缺陷的已有工具。原距离是两图点的状态间距；DD 的尺度却是近端输入到指定集的距离，必须保留原边和输入最近锚，另核相应的位置估计。 |
| [Evens–Pas–Latafat–Patrinos, arXiv:2305.03605](https://arxiv.org/pdf/2305.03605)，Proposition 4.7 及其证明；[Evens–Latafat–Patrinos, *Chambolle–Pock*](https://optimization-online.org/wp-content/uploads/2023/12/CP-Minty.pdf)，Proposition 4.8；[Quan–Bodard–Oikonomidis–Patrinos, arXiv:2511.20209](https://arxiv.org/pdf/2511.20209)，Definition II.1、Propositions II.1–II.2 | 前两份沿同一参考位置保持分量图值的分解，标量或矩阵二次项在对应适用条件下以平行和消元。后者的两算子 SRG 在同一对输入上比较输出增量，在弦条件下给求和包含。 | 可借鉴先保存共同图值分解、再消元的步骤，以及对消元所丢方向信息的控制。二次平行和、一般的图增量联合表示和弦条件下的求和规则已有。缩放相对图记录增量比例与角度，直接作为 DD 真残差证书仍缺绝对尺度与全纤维信息。 |
| [Wang–Wang, *Calculus Rules of the Generalized Concave Kurdyka–Łojasiewicz Property*](https://arxiv.org/pdf/2110.03795)，Theorem 3.3，式 (7)、(9)；[Drusvyatskiy–Lewis, *Error Bounds, Quadratic Growth, and Linear Convergence of Proximal Methods*](https://people.orie.cornell.edu/aslewis/publications/18-error.pdf)，Theorems 3.3、4.2、Corollary 4.3 | 前者由邻域内对所有分量次梯度的统一防抵消条件 \(\|\sum_i u_i\|\ge\alpha\sum_i\|u_i\|\)，得到和函数的真残差下界和一般凹 KL 运算。后者对凸复合 \(f(Ax)+g(x)\)，以对偶解平移分量、配合适用的集合线性正则或多面性条件，从分量二次增长传递到整体增长和次梯度误差界。 | 前者的残差比较可借用，KL 模本身控制的是函数值差。后者给整体目标对齐的现成方法及线性残差基线，适用对象为相应凸复合子类。两篇共同说明只把防抵消和解集对齐分别列作定性条件，尚不足以构成此章的数学贡献。 |
| [Liao–Ding–Zheng, arXiv:2312.16775](https://arxiv.org/pdf/2312.16775)，Theorems 3.1、4.3、Table 1；[Alcantara–Dao–Takeda, arXiv:2608.16609](https://arxiv.org/pdf/2608.16609)，Lemmas 4.4–4.5、Remark 4.6 | 前者由弱凸目标在同一子水平窗上的足够强二次增长给受限割线不等式和次梯度真残差界，再给精确近端的线性结论。后者明确把受检 resolvent 的满域单值 Lipschitz 区间与收敛条件相交，给 Algorithm 3 的参数范围。 | 同一原始数据同时产生两种约束、及同时检查近端可解与收敛，都已有先例。前者的割线锚是输出点最近极小点，后者参数属于指定仿射约束分裂。新比较须保持 DD 的输入最近锚、真残差、普通近端及指定下降目标。 |

[Luke–Tam 刊本](https://doi.org/10.1287/moor.2025.0863) Proposition 3、Proposition 4、Theorem 2 和式 (27)–(30) 是普通 PPA 的已有线性补偿基线。其逐图条件和线性真残差进入收敛证明，局部原根覆盖另列；本库 [C340](../CLAIMS.md#c340) 另记印刷定理同球留域的量词缺口。它适合作为条件匹配比较，不能靠其名义上的同球结论替代实际留域核验。近期 [Alcantara 的原稿](https://arxiv.org/html/2611.20523v1) Proposition 3.4、Remark 3.5 和 Lemma 4.14 保留[既有逐式比较](#lit-dd-structural-selection)。

[Dontchev–Gfrerer–Kruger–Outrata, arXiv:1807.02198](https://arxiv.org/pdf/1807.02198) Example 1.2 用 \(F=0\) 加局部 Lipschitz 模为零的 \(h(x)=x^2\) 说明普通线性次正则可在任意小的这类扰动下丢失。Theorem 3.2 的扰动半径借助方向图数据，给今后选择可检验交互条件的另一基线。[Huang–Li 2014](https://doi.org/10.1007/s11228-013-0271-2) 的刊方摘要另确认已研究两个凸多值映射之差的误差界；通过第二项值域反号与求和问题相联。全文条件尚未逐项比对。

### 仓库去重与待判问题

- [C35–C37 的复合路线](canonical/composite_subregularity.md#cs-eb)已经从凸外层的一般非减误差模、内层满行秩和 \(C^{1,1}\) 预算传递完整真残差；再加乘子上界给弱凸缺陷和指定局部近端。非幂示例已存在。照搬同一传递不形成新章的独立贡献。
- [C279 的原图运算](canonical/unified_ppa_raw_calculus.md) §3 已设整体零锚的真实分量分解、同一提升变量、和／积／逆／拉回规则；仿射目标用 LMI 认证实际一步，另在 \(F(y)=Dy+E(y)\) 子类从相对扰动预算给全输入近端与线性真残差。它已指出无核方向控制时拉回不传递真残差。一般非仿射最近锚和一般有符号缺陷的计算仍缺。 [C277–C278](../CLAIMS.md#c277) 已经展示距离／步长的分离取最坏值和径向状态两种压缩会丢失长度信息；它们没有给出本章从分量信息生成 DD 证书的完整运算规则。
- [DD2 的精确共同关系](topics/dd2/joint_relation.md#dd2-joint-exact-cost) 从已给的证书进入单边几何；固定图与整窗覆盖另有量词。比较联合运算的收益时，应以同一原始数据支持的个别证书以及仓库已有联合估计为基线。若两项仍分别压成同一对标量包络，再代入同一个 \(\Sigma\)，公式的输入里已无保存的额外关联。具体收益要体现在可证的尺度、下降目标或参数集合上。

当前开放问题是，能否在一个可独立检验的原始算子类上，控制**同一整体零锚上的分量分解**及**整体图小残差的抵消**，从而获得原 DD 的一般 \(\psi_F\) 与 \(\Phi_\lambda\)，并将保证转给实际可解的 \(\lambda\)。可先以加法扰动作为比较对象，再判断需要推广哪一步。在固定数据、同一个 \(F,S\)、认证窗、原近端关系与目标 \(\varphi\) 下，需要展示已有局部求和、固定锚二次规则与仓库 C35/C279 不能给出的距离下降或实质参数范围，且原始前件能在未给完整零集及投影公式时核验。若给的是指定子目标，局部到完整零集的误差界须另核目标一致。已覆盖子类直接引用。此次是问题固定和文献边界，尚无等价于全任务的已核文献，也没有完成优先权证明。

<a id="lit-dd3-bly"></a>
## DD3 的一手存在性背景

[Brito–Lara–Yuan, *Beyond Monotone Operators*, arXiv:2611.23997v1](https://arxiv.org/abs/2611.23997) 于 2026-11-18 提交，PDF 稿面日期为 11-19。Theorem 3.1 在实 Hilbert 空间，对一个零点 \(p\) 的全局径向非负条件配合 Z1–Z4 任一拓扑值域框架给所有正参数的满射。式 (5) 先控制同伦不动点。Theorems 2.5–2.7 分别列 Michael、Schaefer、多值 Leray–Schauder；Z4 使用有限维投影与 Definition 2.3 的 Condition (M)。该定义的网 \(x_\alpha,u_\alpha\) **均弱收敛**，并另有内积极限上界。Remark 3.7 给有限维的下半连续非空闭凸值或上半连续非空紧凸值两种入口。Corollary 3.12、Remark 3.13 给固定径向负二次缺陷的统一满射参数范围和有根仍发散的例子。

[C477](topics/dd2/global_proximal_solvability.md#dd3-global-coverage) 自有推导以最近输入锚和参数区间缺陷帽取得同伦有界性，再使用上述拓扑工具。与既有满射或度数文献的全面先行性尚未判定。

<a id="lit-dd-parameter-luke-tam"></a>
## DD 选参与 Luke–Tam 的固定缩放表述

[Luke–Tam 刊本](https://pubsonline.informs.org/doi/pdf/10.1287/moor.2025.0863) 的 Assumption 2、Theorem 2 固定 \(\lambda>0\)，在缩放图 \(\lambda F\) 上使用最大次单调性、局部覆盖和显式兼容门。Definition 2 量化局部图块的所有点对。(29) 在同一图窗给最近零锚的平方和估计。固定缩放的表述允许在已知 \(\tau_\lambda\) 后反推参数，不能据此说原方法做不到选参。

[本库比较](topics/dd2/parameter_selection.md#dd-parameter-small-step-examples) 在同一线性旋转图上核算了原显式门及 (29) 的能量信息，另给任意 \(\lambda\) 下局部全对条件失败而原步仍可解并收敛的连续标量例。结论限指定图条件与证书；无公开先行性裁决。

<a id="lit-dd-degree-scope"></a>
## DD 的相对次数与可解性分离

- **标准拓扑输入。** [Freire, Notes on Manifolds, §15](https://web.math.utk.edu/~afreire/teaching/m562s26/notes_on_manifolds.pdf#page=74) 给球面次数分类与零次数延拓。[Begle 1950, §3](https://www.maths.ed.ac.uk/~v1ranick/papers/begle1.pdf) 给闭满射紧无环纤维的上同调映射；本库对应的系数、紧性和相对长正合列见 [C493](topics/dd2/degree_and_coverage.md#dd-zero-slice-coverage)。
- **数学比较。** [Evens–Pas–Latafat–Patrinos, arXiv:2305.03605v2](https://arxiv.org/abs/2305.03605) 研究 oblique weak Minty 下的 relaxed PPPA。平方耗散和通常的次数工具均已有。这里独立核的是同一最优 DD1 数据兼容全部原图次数、稳健覆盖的严格分类，以及含相对定向类的近端见证图零尺度同伦。[C478(a)](topics/dd2/global_proximal_solvability.md#dd3-fixed-step-obstruction) 的原反例未通过严格 DD 下降门，[C492](topics/dd2/degree_and_coverage.md#dd-degree-coverage) 通过。未完成一切先例的系统检索。

<a id="lit-dd-direction-dual-radius"></a>
## 方向闭测度、连续叠加与原近端误差半径

- **先行对偶。** [Tobasco–Goluskin–Doering, arXiv:1705.07096, 式 (17b–d), (21)–(25)](https://arxiv.org/pdf/1705.07096) 以连续流的弱平衡测度及辅助函数给长期平均强对偶。[Nakamura–Yamashita–Nishitani, 2003](https://doi.org/10.9746/sicetr1965.39.365) 研究齐次微分包含的光滑齐次 Lyapunov 函数。两种工具先于本研究。对偶本身不作为新增点。
- **承重一手输入。** [Ambrosio–Trevisan, Lecture notes, Theorem 7.4](https://cvgmt.sns.it/media/doc/paper/2703/Toulouse_notes.pdf#page=18) 的欧氏叠加要求 Borel 向量场、窄连续概率解与有限一阶速度积分。[C494](topics/dd2/sharp_residual_radius.md#dd-exact-robustness-radius) 中方向边缘是常值，嵌入场切向且有界，故满足假设。回采样到同一完整原算子的真残差用到 Hausdorff 内侧靠近及纤维凸性。
- **既有近端误差基线。** [Iusem–Pennanen–Svaiter 2003](https://doi.org/10.1137/S1052623401399587) 给常数相对误差下的混合近端方法及局部收敛。此处比较的量是固定原近端关系、全部接受边和实际失败上侧的准确误差预算，以及 [C495](topics/dd2/critical_angular_compensation.md#dd-critical-transport) 的离散 Hessian 补偿。尚未完成系统性的外部优先权检索。

<a id="lit-dd-dynamical-universality"></a>
## 紧动力的实现、收缩线性化与可计算到达

- **已知实现背景。** [Cardona–Miranda–Peralta-Salas, arXiv:2104.04356, Theorem 1.3 及 §6](https://arxiv.org/pdf/2104.04356) 已有球面上的解析通用动力，证明直接从多项式向量场和可检到达窗出发。 [Cardona–Miranda–Peralta-Salas–Presas, arXiv:1911.01963, Proposition 4.4 及其后](https://arxiv.org/pdf/1911.01963) 通过紧悬挂把通用离散模型接入连续流。这些都不作为 DD 路线自身的先行权。 [C498](topics/dd2/global_dynamical_expressivity.md#dd-global-dynamics) 另证全局强单调、精确近端几何率和完整标量联合像下的归一表达。
- **线性化基线。** [JDE 2024, DOI 10.1016/j.jde.2024.08.063](https://doi.org/10.1016/j.jde.2024.08.063) 的摘要报告平面收缩的模可积条件和临界反例。本库给标量导数 Dini 子类的自足证明，外部一般谱条件不由本文复述。
- **可达性基线。** [Blondel–Bournez–Koiran–Tsitsiklis 2001](https://doi.org/10.1006/jcss.2000.1737) 已证明饱和线性及连续分段仿射系统中若干全局属性不可判定。 [C500](topics/dd2/convex_proximal_reachability.md#dd-native-convex-undecidable) 固定一个光滑强凸近端目标及半空间，并已知每条轨道的几何尾；它改变的是所问的轨道事件。外部优先权仍未全面核查。

<a id="lit-dd-finite-observations"></a>
## 有限图观测下的精确 DD 误差判据

- [Solodov–Svaiter 1999，§2–3](https://pages.cs.wisc.edu/~solodov/solsva99Teps.pdf) 的 HPE 用极大单调图或放大图，检查相对误差并以实际方向作半空间修正。可沿用保留误差方向这一算法思想。C501–C503 的最近输入锚度量数据不产生 HPE 的全根半空间，认证对象是指定更新和物理距离。
- [Taylor–Hendrickx–Glineur 2017，§2–3](https://www.di.ens.fr/~ataylor/share/16m108104x.pdf) 在复合凸优化中使用函数类的有限插值和性能估计，有限约束精确化的思路已有先例。C501 处理的是未知任意闭集的距离观测以及图值见证。额外一维提升保证同一闭集同时实现相应平方距离。
- [Luke–Tam，Assumption 2 和 Theorem 2](https://pubsonline.informs.org/doi/pdf/10.1287/moor.2025.0863) 在固定缩放图上要求次单调性、误差界与局部覆盖。[Evens–Latafat–Patrinos，Prop. A.1](https://link.springer.com/article/10.1007/s10589-026-00812-1) 给部分逆和矩阵半单调/余单调的结构转移。当前结果未用这些全图条件提供 \(R,D\) 或近端存在性。
- Alcantara 的退化预条件近端研究使用交接附件中的 arXiv:2611.20523v1 阅读副本。其近端映射及松弛条件应作为变度量应用的基线。当前证书针对固定物理度量和已知真图观测，外推到任意退化度量仍需单独证明。未检索到与 C501–C503 完全同合同的先例，优先权仍待系统核对。

<a id="lit-dd-observation-design"></a>
## 有限信息下的随机选点

- [Sion 1958，§3](https://msp.org/pjm/1958/8-1/pjm-v8-n1-p14-p.pdf) 给一般凸紧极小极大原理。[Mastin–Jaillet–Chin 2015，式 (6)–(8)](https://www.mit.edu/~jaillet/general/rand_mmr_final.pdf) 在离散组合后悔中对同一概率分布取最坏情景，情景对手看不到实际抽样。本库使用同样的量词顺序，几何对象是固定近端观测的闭零集平方距离。[C504–C506](topics/dd2/randomized_observation_updates.md) 的证明还需共同标签根、方向同侧实现和支撑数下界。
- [Foucart–Liao, arXiv:2111.02601，§1 式 (2)](https://arxiv.org/pdf/2111.02601) 从固定线性测量恢复单个目标，以可行信息纤维的最坏范数误差及 Chebyshev 中心为基线。本库的损失由实际未知目标集上的最近根决定，不同抽样点可以向不同根降距。
- [Ryu–Taylor–Bergeling–Giselsson, arXiv:1812.00146，Propositions 1–2](https://arxiv.org/pdf/1812.00146) 分别给强单调和余强单调的有限插值。[C507](topics/dd2/observation_query_complexity.md) 的显式旋转同时验证两种条件、真残差及完整覆盖，结论限固定内循环轨迹的逐记录认证。最接近的公开结果仍待系统性的同合同先行性核对。

<a id="lit-calibration-directional-reuse"></a>
## 盒校准、矩阵区间与方向索引

- [Deville–Särndal，Calibration Estimators in Survey Sampling，JASA 1992，§3](https://doi.org/10.1080/01621459.1992.10475217) 与 [R survey 的 grake.R](https://github.com/cran/survey/blob/master/R/grake.R) 给有界线性校准及自由行 Gram 矩阵的 Newton 实现。这些是 C509 的模型和基线。
- [Novoselnik–Spudić–Baotić，arXiv:1804.01377，式 (11)、(31)–(38)、算法 2–3、命题 2](https://arxiv.org/pdf/1804.01377) 已处理同型正对角盒 QP、分界超平面与聚合，作者对固定等式维数给单题线性复杂度。C509 的实测问题是固定参考线多查询的索引摊销。另见 [qpOASES，式 (9)–(12)](https://publications.syscop.de/Ferreau2014.pdf) 的参数同伦和工作集切换。
- [Bousselmi–Hendrickx–Glineur，arXiv:2302.08781，Theorem 3.3](https://arxiv.org/pdf/2302.08781) 取单列、谱窗 \([0,1]\)，给 \(0\preceq C\preceq I,Cs=z\) 的内积充要条件，对应 C510 的白化矩阵像。C510 另给有界裁剪图内精确覆盖和无根／外根实现。
- [Moré–Sorensen，Computing a Trust Region Step，1983，§2](https://doi.org/10.1137/0904038) 的信赖域最优性条件和最高特征空间补足对应 C511 的球极值计算。降距量词与裁剪图实现使用 C510 自身证明。
- [检索记录](runs/RUN-20261212-calibration-tube/reports/lookup.md) 另列范围查询文献、已有 DD 查询下界的适用范围和未验证的性能对照。


<a id="lit-dd-deterministic-memory"></a>
## 临界最近锚、残差记忆与查询复杂度

- **直接更新先例。** [Themelis–Patrinos, SuperMann, arXiv:1609.06955v3](https://arxiv.org/pdf/1609.06955)，印页 5 Algorithm 1 步 2、3(b)、式 (4)、(6)，Theorems IV.1/IV.3，印页 6 式 (9) 后的 KM 保护步。原文要求单值 averaged T，R=I−T，有非空固定点集。残差降到 c₀η 时重置 η 并接受盲步；否则可取对每个固定点满足平方 Fejér 下降的保护步。位移帽为 D||Rx||。给残差平方可和及弱收敛，有限维及度量次正则再给 R 线性。取盲步 Tx、保护中点、c₀=2/√5、停用 educated 分支后，与 C516 在相同 (x,η=U) 状态下递推相同；本轮初始化直接全步，原初始化不同，轨道不必一致。更新形式及“添一标量势”的思想不作首创主张。
- **固定锚及非精确基线。** [Pethick–Mavrothalassitis–Cevher, ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/file/7f44f98e5e70dea605d0c5baca231c58-Paper-Conference.pdf)，Assumption 3.1(iii) 式 (3)、式 (8)、Remark 4.1、Theorem 5.3；固定非空零点子集上的全图弱 Minty 条件不同于逐边存在最近锚。显式算法另需 Lipschitz 前向与极大单调后向结构。其前向调用复杂度不能直接与 C517 的精确预解式调用数比较；本轮不宣称去掉该文的内层计算。
- **本轮数学增量及范围。** [C516](topics/dd2/deterministic_memory.md)在仅最近锚和完整真残差下维护未知模上界，不使用全固定点 Fejér 或投影凸性；[C517](topics/dd2/oracle_complexity.md)的任意模 Iσ+log 项及相应固定图/有限预算下界由正文独立构造。单位圆范围例非凸，下界的切向平移也不满足同原图的全固定点保护门。这些是所列定理的直接适用边界，不排除改图、改度量、消元及其他方法。
- **扩展查新记录。** [迁移席报告](runs/RUN-20261212-dd-deterministic-memory/reports/translator.md)另核 HPE、带存量的 VM-HPE、Luke–Thao–Tam 的局部 almost averaged、Luke–Tam 和有保护的 Anderson。报告里的同图固定比例强化与可定义模分支保留候选，未作为新规范结果依赖。未穷尽外部优先权，也尚无自然优化族的实际耗时优势。


<a id="lit-dd-matrix-point"></a>
## LIT-DD-MATRIX-POINT · 无纯虚模态的矩阵检验先例

**Paper fact。** F. Achleitner, A. Arnold, V. Mehrmann, *Hypocoercivity and hypocontractivity concepts for linear dynamical systems*, Electronic Journal of Linear Algebra 39 (2023), 33–61。[期刊原文](https://journals.uwyo.edu/index.php/ela/article/download/7531/6103/14859)，印刷 p.36 Proposition 6、Lemma 7、Remark 8 已读。半正定 Hermitian 部下，纯虚谱可由其核中的特征向量判别；Remark 8 (B2″)/(B3′) 给对应 Gram 正定和特征向量条件，作者明确部分等价为经典控制论事实。

**本项目映射。** 对 C519 的 B=A|ran A，零核和值域正交分解均不变，B_H=(A+Aᵀ)|ran A/2⪰0；(B2″) 的正定性等价于共同核为零，经 Cayley–Hamilton 取 d−1 阶，即去零核后的 rank O_A=rank A。矩阵检验本身不是新增工具。原非线性完整 PPA 的根、h_k∼const/k、交换乘积和实际无限长度由 [C519 正文](topics/dd2/matrix_point_convergence.md#dd2-matrix-rank-point-convergence)独立证明，不直接套用固定步的线性系统结论。其余论文未逐命题审结，公开优先未穷尽。

<a id="lit-dd-local-distance-excess"></a>
## LIT-DD-LOCAL-DISTANCE-EXCESS · 从准 Fejér 到逐边局部检验

**已读一手文本。** [Combettes–Vũ, Variable Metric Quasi-Fejér Monotonicity](https://pcombet.math.ncsu.edu/nonan3.pdf#page=4)，Definition 3.1(i)/(ii)、Proposition 3.4，给可依目标点的可和误差及平稳版本；后者在原文的有界强正定度量、标度次可加等条件下，以目标距离趋零判定强收敛。不能将准 Fejér 或距离归零桥作为本项目首创。

[Kohlenbach–Pinto, Fejér monotone sequences revisited](https://www2.mathematik.tu-darmstadt.de/~kohlenbach/fejer-revisited.pdf)，作者版 2024-11-04，Definition 2.3、Theorems 2.5/3.4，给局部相对化 Fejér 及有正则模的定量收敛。该假设控制任意未来下标；本项目 [C520](topics/dd2/local_distance_excess.md) 从固定倍数比较球中的每条原图边推出尾部控制。基础局部 Fejér 思想有明确先例。论文最终刊物页面列 J. Convex Analysis 33 (2026), 75–90；本次逐行数学比对采用作者版，不假定两个版本每行一致。

**本次范围。** C520 自证有限前缀刷新估计、完整旧 DD1 与 DD2 主要长度前提的逐版映射和三维原图严格见证。圆例到固定非极限解点的距离和平方距离均有不可和正增量，排除所列固定欧氏全目标准 Fejér 的直接使用；不排除变度量、改目标子集、lift 或其它证明。最接近先例的完整优先比较及自然模型的廉价证书演算仍开放。

<a id="lit-metric-original-resolvents"></a>
## LIT-METRIC-ORIGINAL-RESOLVENTS · 几何单调化与原预解的共同坐标

**已读一手结果的映射。** [本轮逐项核验](runs/RUN-20261226-metric-geometry-direction/reports/cross_prior_art.md)记录所读版本、页码、条件和内部去重。

- [Kvalheim–Revzen，arXiv:1911.11996v4](https://arxiv.org/pdf/1911.11996v4)，定义 1–2（p.6）、命题 2（p.11），对双曲吸引不动点的整个吸引域给出满足谱展宽与非共振条件的全局光滑线性化。本轮平面族的每个固定预解及完备连续流均直接满足这些条件。单步光滑共轭和平坦度量存在本身已有一般先例。
- [Sipoş，arXiv:2006.02167v3](https://arxiv.org/pdf/2006.02167v3)，定理 3.3（pp.4–5），联系预解恒等式、非扩张和联合牢固非扩张。共同目标带有跨步相容约束，不能只看各步分别可行。
- [McLachlan 等，arXiv:1409.1019v2](https://arxiv.org/pdf/1409.1019v2)，定义 2.1–2.3、定理 2.4（pp.4–6），以及 [McLachlan–Stern，arXiv:2111.10042v2](https://arxiv.org/pdf/2111.10042v2)，定义 2.4、§2.2（pp.3–5），已研究数值积分的仿射及非线性等变性。该方向和相关概念本身不能声称首次提出。[Stern–Viviani，arXiv:2411.12634v2](https://arxiv.org/pdf/2411.12634v2)，定义 2.7、定理 2.9（pp.7–8），另刻画二次可投影的 Runge–Kutta 格式。
- 加权函数方程的不动点唯一性、二阶回缩的零加速度判据及适用的退化方程先例，连同不适用的条件均列于核验报告。通用证明工具不作为本轮原创对象。

**有界新颖性判断。** [本轮规范结果](topics/metric_geometry/README.md)固定一个原始场，反求同一未知坐标与同一未知极大单调目标在两个原步长上的兼容性，并对平面族给出二阶近似障碍。上述已核定理没有直接给出这些反向断言。此判断支持可行方向筛选，世界首创性仍开放，尤其需继续反查受限 Jensen 方程、同时共轭及单方向退化方程的唯一性文献。


<a id="lit-intrinsic-monotonization"></a>
## 内禀单调化、收缩度量和真实黎曼 PPA

- Németh，*Monotone vector fields*，[原文](https://publi.math.unideb.hu/paper/519/download/)，定理 3.5、3.7–3.8：李导数半正定、扩张流与测地单调性的联系已有系统理论。Simpson-Porco–Bullo，[2014 年原文](https://www.control.utoronto.ca/~jwsimpson/papers/2012za/)，定义 2.1、定理 2.3、命题 4.1，明确联系内禀收缩与单调场；本主题取其动力场 X=−F。
- da Cruz Neto–Ferreira–Lucambio Pérez–Németh，[2003-07-25 稿](https://optimization-online.org/wp-content/uploads/2003/08/709.pdf)，§4.1 Problem 4.4 已在全平面用完备 K=−1 度量单调化欧氏非单调场；§4.4 另有非平坦 SPD 流形例。§5.2 式 (20)–(21)、引理 3、定理 2 给出单调场的实际黎曼 PPA 良定性与收敛，其 λ 参数与本文步长互为倒数。故“先前只有一维平坦玩具例”不成立。
- Giesl–Hafstein–Mehrabinezhad，[arXiv:1909.10334v1](https://arxiv.org/pdf/1909.10334)，定理 2.8 和式 (2.3) 给出所引逆收缩度量定理：指数稳定平衡的吸引域上有正定矩阵方程解。规范正文逐项说明该原陈述与指定强单调率、完备性、指定常截面曲率的区别。Giesl 2015 期刊页在本轮只核摘要，未把其未取得的正文作为推导依据。
- Li–López–Martín-Márquez–Wang，[DOI 10.1007/s11228-010-0169-1](https://doi.org/10.1007/s11228-010-0169-1)，定理 4(i)–(ii) 涉及给定单调场与牢固非扩张预解及全域/极大性；一般 Hadamard 上的单调近端机制已有先例。C535 另考察固定步长逐步全部输出严格降距，不以此宣称一般逆单调理论首创。
- Chicone–Liu，*Asymptotic phase revisited*，[JDE DOI](https://doi.org/10.1016/j.jde.2004.03.011)，作者 2003-12-23 稿 Remark 3.4、第 17 页已有有限阶回归时间导数消失与渐近相位的判据；Guillamon–Huguet，[2009 原文](https://web.mat.upc.edu/gemma.huguet/papers/GuillamonHuguet09.pdf)，第 1008 页明确转述。C534 独立证明与全方向光滑单调度量、双侧符号及完备曲度量存在性的等价；该组合的外部优先性仍未确定。

C533–C536 的数学支持与新颖性分开。[规范正文](topics/intrinsic_monotonization/README.md)有完整解析证明、准确域、反例、算法后果和复核范围；当前查新不能证明全球首次性，也没有所有平坦方法失败的结论。

### 本轮收窄：原始例、收缩矩阵与局部常数

- [Lohmiller–Slotine，1998 原稿](https://www.mit.edu/~nsl/preprints/contraction.pdf)，§§3.4–3.5 Definition 2、Theorem 2、式 (10)–(12)：取 f=−F、时不变 M=g，矩阵半收缩条件正是 −2S_g(F)≼0。逆向构造以欧氏变分的统一指数估计为前提，允许时间依赖度量。不能把该微分对象本身或一般收缩理论列为新理论。[逐项范围](runs/RUN-20261226-intrinsic-monotonization/reports/translator.md#contraction-and-flat-prior)核对 C533 与原定理的不同量词。
- [2006 JGO 期刊原文](https://files.cercomp.ufg.br/weby/up/328/o/ConvMonTrans_2006.pdf?1332018765=)，§3.2 式 (12)–(13)、Theorem 1、Proposition 3，及 pp.65–66 Problem 4.4，有完整 Hadamard PPA、等距变换与真正负曲率单调化。原场零线法向谱 e⁻ˣ 随位置变，故变化法向谱的曲几何容许性也不能单列为首次发现。
- [2005 JGO 作者原文](https://files.cercomp.ufg.br/weby/up/328/o/SingMonExtraGrad_2005.pdf?1332019309=)，pp.142–143 Example 6.1 的 Y=(p₂sinh p₁,1−cosh p₁) 在普通欧氏上半平面满足 sym DY=diag(p₂cosh p₁,0)≽0。本文直接计算与原文“非单调”的文字相反；所印 1/p₂ 度量也与其双曲 Christoffel 所需 1/p₂² 不同。拉回普通欧氏上半平面得到同一早期场的不完备平坦单调度量。[原式、坐标与完备性计算](topics/intrinsic_monotonization/flat_curved_boundary.md#jgo-original-examples)单列，不能据该文字扩大曲几何结论。
- [Haase–Kunstmann–Vogt，arXiv:1603.08862v2](https://arxiv.org/pdf/1603.08862)，pp.2–3 Lemma 2 (2.2)，引用 Liskevich–Perelmuter (1995) Lemma 2.2。取复幂指数 p=2m+2，经典精确扇形给出 m²b²≤(2m+1)a²；√3 不是本项目新常数。[Cima–Gasull–Mañosa，2015 年 3 月稿](https://upcommons.upc.edu/server/api/core/bitstreams/90e886cd-c02a-4f47-801e-dd1b44bf0501/content)，p.15 式 (16) 已在等时流使用 Bochner 平均。C540 仅保留任意未知度量的流首项上界与非对称临界可达性这一完整组合，优先性未确认。
- [Yakovenko，AIF 43 (1993)](https://aif.centre-mersenne.org/item/10.5802/aif.1360.pdf)，§6 pp.901–902 已列高重数回归/时间正规形的推广及证明提纲。C534 的有限阶正例在此正规形中只需短的应变计算，也得到平坦控制；不可将回归时间低阶系数或曲度量裸存在单列为原创。[准确条件及直接推导](runs/RUN-20261226-intrinsic-monotonization/reports/translator.md#periodic-normal-form-prior)保留原文仅为末节证明提纲的限制。
- [C539](topics/intrinsic_monotonization/curvature_budget.md#zero-line-curvature)的积分条件亦可由经典第二变分指标型比较 I(x)≥I(qx)，再取 x=φ/√(1−q²) 得出。第二变分法本身无优先性主张。需独立比对的是点态 Riccati 约束、实际近端的显式步长势、完备零线排除与锐性组合；本轮有界查新没有确认外部首次性。

[C537–C540](topics/intrinsic_monotonization/README.md)的解析证明和独立重构已保存。它们不解决任意光滑场的全局充要分类，也不产生所有平坦算法失败或黑箱复杂度结论。


<a id="lit-weak-minty-complexity"></a>
## Weak Minty 残差复杂度、全点对加速和精确预解

共同约定为本文 ρ≤0、t=−ρ、τ=tL、目标为平方真残差、点查询按实际 F 求值计数。不能把范数 O(1/k) 记成平方残差 O(1/k)，也不能把 rPPA 特定更新下界推广为全部一阶算法下界。

| 一手原文与定位 | 已有数学内容及本轮映射 |
| --- | --- |
| Lee–Kim，NeurIPS 2021，[arXiv:2106.02326v3](https://arxiv.org/pdf/2106.02326)，Theorem 4.1(3) | 全局两两 ρ-共单调，ρ>−1/(2L)，FEG 末次平方残差≤4R²/[(1/L+2ρ)²k²]。条件量化到每对点，不是只量化到某一零锚。 |
| Diakonikolas 等，AISTATS 2021，[原文](https://proceedings.mlr.press/v130/diakonikolas21a/diakonikolas21a.pdf)，Assumption 1、Theorem 3.2 | 原正参数是本页 2t，EG+ 的范围 τ<1/8，均值/最佳平方残差界 8L²R²/[(1−8τ)(k+1)]。迭代与调用数还需计算每轮两次求值。 |
| Böhm，TMLR，[arXiv:2201.12247v3](https://arxiv.org/pdf/2201.12247)，Assumption 1、Theorem A.1 (11)，pp.1、16 | 参数以 −ρ_B/2 定义，ρ_B=2t。OGDA+ 方法已有先例。把其 a_B=a/L、γ=s/a、λγ=1+τ/a 代入，可覆盖 C541 正势的基本全 τ<1 参数。初始化不同。式 (12) 的 λ 因子与算法不一致，独立代数改正后再推 (13)；不能据排印式省掉证明。其主文 Thm3.1 显示的更窄范围不等于附录全部范围。 |
| CEG+，[arXiv:2302.09831](https://arxiv.org/pdf/2302.09831)，Corollary 3.2 (3.3)、Theorem 3.4 | 前者取 γ=1/L、δ=−t、α=(1−2τ)/2，τ<1/2 下最佳平方残差≤4L²R²/[(1−2τ)²(m+1)]。后者是指定 EG+ 更新的界，不是所有自适应跨度算法的下界。 |
| Pethick–Mavrothalassitis–Cevher，ICLR 2025，[期刊会议原文](https://proceedings.iclr.cc/paper_files/paper/2025/file/7f44f98e5e70dea605d0c5baca231c58-Paper-Conference.pdf)，Table 1 脚注、Theorem 6.1、Corollary 6.3 | 全 τ<1 上 O(1/ε) 的实际 F 求值，其中 ε 是平方 tangent residual 容差；A=0 时为本文真残差。允许每个外步常数个、依 τ 的内部求值。§8 下界是 rPPA 的特定松弛更新，不能直接导入一般 minimax 门槛。C541 另有自足一调用记忆势证明。 |
| Tran-Dinh–Nguyen-Trung，[arXiv:2501.04585v2](https://arxiv.org/html/2501.04585v2)，§2.1(a)、Theorem 4.1(i)(35) | 主要加速结论使用全点对 co-hypomonotonicity，所报 O(1/k) 是残差范数，平方即 O(1/k²)。其 p.7 所列 open question 是向 past-extragradient 等方法扩展，不能用作一般 WMVI 下界尚未建立的证明。 |

**固定先例已完成核验。** [精确对比表](topics/weak_minty_complexity/prior_comparison.md#wm-prior-comparison)列出 LongTails LT1–LT4、十一篇相邻原文及 GMRES 经典先例的假设、输出、维数、oracle 和步长。固定源码为 2026-12-25 提交 6dca8930d0e0a61bbcc6306d0057fef1ea514d0a，首次提交日期分别追溯至11月17日、21日、25日、26日。LT1–LT4 的58个递归仓内模块实际以指定 Lean 4.35.0-rc2 和固定 Mathlib 编译，十项公理依赖只列标准三项；没有声称整个项目或译文推论形式化。详细命令、输出、源码 SHA 和限制均在 [取证记录](runs/RUN-20261226-weak-minty-acceleration/artifacts/longtails-v2.json)。原“未取得核心、未跑内核”的状态已由本次证据更新。

LT1/LT2 已有普通 Minty、正星余强制、唯一零点变体和随机任意点下界。LT3 已有全 τ<1 的负残差记忆势；LT4 点值分支进一步给 O(L²R²/[(1−τ)N])。C541 的移位精确平台由 Duintjer Tebbens–Meurant–Sadok–Strakoš (2014) 命题10的 GMRES 完全停滞构造及谱换算直接得到，(12) 大步近似成本的二次阶也为点查询先例的推论。这些不再列作独立原创结论。

本轮 [C543](topics/weak_minty_complexity/joint_regime.md#wm-joint-minimax)补出与LT4匹配的全域门控块下界；[C542](topics/weak_minty_complexity/resolvent_budget.md#wm-resolvent-budget)另需完整预解的三角单值满定义、按历史选饱和阈值、历史重放和平方预算结算。已核集合未给这两套完整定理。多项式/最大模/凸分离、球面遮蔽或一次大步各自均有先例，外部全球首次性未认证。

补充的相邻基线：[Gorbunov–Loizou–Gidel，AISTATS 2022](https://proceedings.mlr.press/v151/gorbunov22a/gorbunov22a.pdf)，Definition 2.1、Theorem 2.1 已定义单锚 star-cocoercivity 并给 GD 的最佳/随机平方残差 O(1/K)。C541 困难链满足该已有条件；条件命名、GD 上界和锚定比两点条件弱均不作新颖性主张。


**CDHS 与完整黑盒升级。** Carmon–Duchi–Hinder–Sidford (2020) 定义4、引理4–5和§5.2给标量稳健零链、条件旋转及软投影处理无界查询。近期矩阵下界也有重复谱与增强Krylov模拟；这些方法思想不单列为本库原创。[原文定位与边界](runs/RUN-20261226-weak-minty-acceleration/reports/translator.md#wm-blackbox-smoothing-v3)已按一手PDF核对。[C543-v2](topics/weak_minty_complexity/blackbox_joint.md#wm-blackbox-joint)不直接套用这些定理：另核同一WMVI系数下的全域光滑、Lipschitz余量和非线性张量空间闭合，给精确F点值随机oracle的参数统一下界。论文未要求高阶导数统一界，未升级到局部全导数oracle。


<a id="lit-multidimensional-mdph"></a>
## 多维距离轮廓：经典骨架与本轮参数范围

[Asplund函数及投影关系](https://link.springer.com/article/10.1007/s00208-022-02546-x)的凸性、仿射下包络、Jensen和有限LP对偶属于已有骨架。多方向H凹性不是本轮新定理。C544另写清距离／所选锚在余维窗口中的精确可实现性、有限势差LP和无斜率凸序边界；其全球首次性未认证。

| 一手版本与位置 | 实际比较 |
| --- | --- |
| [Pethick等，ICLR2022，Cor3.2式(3.3)](https://openreview.net/pdf/2b1d67d765bf24cb72760db6f0bcaff4cefc8032.pdf)；[Böhm，TMLR2023，Algorithm1/Thm3.1](https://openreview.net/pdf?id=Gp0pHyUyrb) | C546的共同二维式恢复无约束EG+和OGDA+的对应基本参数；修正负项势另覆盖单锚全τ<1范围。未声称所有已有最优常数均统一恢复。 |
| [Maulén–Fierro–Peypouquet，2210.03791v4，HypA/B、Thm4、(29)](https://arxiv.org/pdf/2210.03791v4) | 常参数零曲率惯性门a>β(1+β)/(1−β)²相同；映射为θ=1/(1+a)，只在严格正a侧使用。新球面例以当前旧点最近锚和满矩阵比较，不冒充全固定点准非扩张。 |
| [Alacaoglu–Kim–Wright，2402.05071v3，(1.3)–(1.4)、§2–3](https://arxiv.org/pdf/2402.05071v3) | Halpern加速的两点条件不等于单锚弱Minty。C546仅在新增两点前提下给末次平方N⁻²，否则只给已证单锚N⁻¹。 |
| [Davis–Yin，cam15-13，Algorithm1](https://ww3.math.ucla.edu/camreport/cam15-13.pdf) | C547等参支是原算法，三个松弛量为实际分块扩展。原单调／余强单调前提在明确非凸分裂下失效。 |
| [Dao–Pham–Tung，2405.08485v2，Assump3.4、(5)、Thm3.8](https://arxiv.org/pdf/2405.08485) | 同一prox顺序、η=θ=1的充分多项式门在γ=1失败；不是所有可能重写或所有局部方法的排除。 |
| [Alcantara–Lee–Takeda，2025-03-21，Remark3.6(3.37)、Prop3.15、Thm3.18](https://optimization-online.org/wp-content/uploads/2024/06/splitting.pdf) | 同顺序所需全局步长α<1/(Lf+Lh)≤1/2不覆盖本例α=1；本库为全环局部结论，量词不同，不声称全球严格包含。 |

本轮真正分离的是同一算法／实际Gram／真实最近锚数据下的固定信息证书，以及明确原始非凸DY模型的多参数局部窗。任意方向1D、直接法向线性化、变度量EG及经典局部稳定性均未被排除；相关矩阵和按实现积分本身不单列原创。原始映射、证明和复核定位见 [Paper #3正文](topics/multidimensional_mdph/README.md)及 [RUN报告](runs/RUN-20261227-multidimensional-mdph/BOARD.md)。

<a id="lit-multidimensional-extension"></a>
## 多维MDPH：有限记忆、四参数与证明压缩的先例边界

[C548原文逐式映射](topics/multidimensional_mdph/finite_memory.md#sources)和[C550模型对照](topics/multidimensional_mdph/four_block_admm.md#admm-four)记录各源版本及假设；以下为结论定位，不是全球优先认证。

| 一手来源 | 已有内容与本轮精确比较 |
| --- | --- |
| Taylor–Hendrickx–Glineur 1512.07516v4，Prop2.6、Def2.11、Thm3.3(7)；Bousselmi等2302.08781v3，Thm3.1、4.8；Lessard等1408.3595v7，Thm4(3.11) | 有限凸插值、Gram/PEP与多IQC组合已有。M2的线性凸插值约束可直接变量替换；额外距离工作是固定余维一真紧集／择锚实现。不能把自动LP/SDP本身认作新方法。 |
| Böhm 2201.12247v3，AppendixA.1 TheoremA.1(11)与(9)–(16) | C548保全部参数，已用Lipschitz支付及一平方恢复原均方界，省重复交叉估计；原参数区间非新。原WM锚在合法参数下的零点性由压缩方程补证。 |
| Chan–Ma–Yang，Optimization Online4533，Alg10、Thm3.3(3.11)；Maulén等2210.03791v4，(17)–(18)、(29) | 原生单惯性PDHG与准非扩张惯性门已有。常历史同修正尺度下，本轮的最优平方和常数给出更小显式最佳迭代上界；临界点与非负多滞后另证。未重做全部变参数定理。 |
| Iyiola–Shehu 2207.09668v1，(16)–(17)、Alg1/4、Thm3.2/3.4；Evens等2312.06540v3，Thm2.1、Lemma3.2 | 二滞后近端与PDHG、非单调预条件桥已有。C549的有符号频率门与同一递推参数例另证，不把白化本身认作创新，也不把单锚闭图最佳迭代下界移入原生PDHG。 |
| Alacaoglu–Kim–Wright 2402.05071v3，Lemma2.5、(A.3)–(A.10) | 同误差假设、同精确预解残差，C548恒等式合并交叉项并保留更小有限步扣减。原FBF实现、误差日程和总调用成本不由此替代。 |
| Boyd等§3.4.2–3.4.3；Themelis–Patrinos 1709.05747v4 Thm4.1/4.3/4.4；Simões2112.03790v1 ThmIII.3 | 标量／矩阵松弛及非凸DRS–ADMM连接已有。C550两原prox不改罚项；指定模型全局端点≤1/2、局部<3/2、四参数盒7/25和同三重过程边际分离另证。非扩张固定集凸性与矩阵变化条件不满足，未排除全部局部谱法。 |

Dong等MiKM（2019）与Combettes–Glaudin仿射轨道近例的完整参数比较未完成。当前不能宣称所有多步或所有固定点先例均不覆盖本轮结果。方法正确性、可压缩性、指定同假设定量改进与全球首次性分别登记。

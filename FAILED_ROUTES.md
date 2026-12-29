# Failed Routes / Obstructions

## Bregman MDPH 的本轮失败断言（2026-12-29）

完整反例见[微积分](research/topics/bregman_mdph/calculus.md)、[博弈/分裂](research/topics/bregman_mdph/splitting_games.md)及[三核](research/topics/bregman_mdph/models.md)。原直线左剖面在Shannon/Burg单点已严格凸；Burg对偶射线并非整轴，超松弛可出域；闭S不足以保证右投影紧取到或用活动锚求导。单点B/R必仿射，非单点调和WMEQ集在匹配几何的所有实际弦仍仿射。球面纯法向无正曲率。一般Bregman平方根不满足三角不等式，Q沿对偶线即使S凸也未必凸。所有这些断言各保留具体数值/解析证据。

原TP包络下降不能替换成到DRS固定点集或全局极小集的逐步距离下降；非凸倾斜四次例两者均增距。anisotropic位移核、标准BPP核差、块正则BADMM、非二次罚项与对偶反射BDRS不是同一更新。解图真残差、所选图值、可行性残差和KKT残差不互换。未有静态下界的换锚余项只保留为精确公式，不叫新的统一加速条件。

## MDPH 母体的原定义保真仍不足以保证算法价值

- **共同锚 Gram 标量化。** 对任意权矩阵，关于同一解锚的二次标量化只剩一个加权中心距离、一个支撑函数或最远点问题；更大矩阵没有自动增量。[第二轮 A §1](research/runs/RUN-20261227-mdph-mother-object/round2/reports/a.md)给完整配方。该反驳针对标量化，不排除保留同时接触约束。
- **所有逆像剖面编码原图。** 零层原样保留整条MDPH仍不够；十调用的未知平移弯曲模型算法可以直接消元，统一系数由464降至123；同条件七调用中心差分为72。不能把定义写进证明当作必要性。[第二轮 C §5](research/runs/RUN-20261227-mdph-mother-object/round2/reports/c.md)。
- **删掉测距校准条件。** 原图只有双侧误差界不保证探针把范数当距离后仍收缩。对 \(F(q)=2d_S(q)e_1\) 的单点解例，误用精确校准随机算法可使极限距比为3。多值图的首个选值范数也不能换成初始真残差，已有无平局反例。[A §6](research/runs/RUN-20261227-mdph-mother-object/round2/reports/a.md)与[C §9](research/runs/RUN-20261227-mdph-mother-object/round2/reports/c.md)。这些失败不否定带明确静态校准的正向定理。

## 统一次单调 PPA 的已定位边界

- 同一步先分别取最坏距离和最坏步长，会错误重配不同分支；C278的完整 F={y,y³} 排所有独立尾和门，联合势精确给总长。进一步，完整两步终止半代数图排所有仅距离长度势；须保跨步原生状态，不能再把 distance-only 完备性列为开放。[自足反例](research/canonical/unified_ppa_joint_certificates.md#ujc-distance-state)。
- 良好一般 RL 包络、碰撞安全、闭凸 zero 与真 EB，再加固定原预算图极大性，仍不供完整输入。C281 的近线性预算极大图只覆盖整数层。不能把最大化某个更小预算类偷换成较宽 Lipschitz 类的极大性。[完整缺口](research/canonical/unified_ppa_coverage.md#uc-maximal-hole)。
- 矩阵完成的 Q 正定而 H 有负方向，仍可能同类极大但只覆盖直线；H半正定是承重门。非线性差核积分必须为正测度；非负函数本身不保证负型。[精确子类](research/canonical/unified_ppa_raw_calculus.md#urc-matrix)。
- 曲管 normal/tangent 估计在 gamma<1/2 不可仅用 R端点控制负幂；未补偿圆还实际丢掉内侧 coverage。缩输入管不排全空间原图远根。第一定理已修为 gamma≥1/2，固定步长精确补偿是另一个图。[临界攻击](research/canonical/unified_ppa_curved_geometry.md#ucg-critical)。
- 强单调、全覆盖、零吸收、一致 SPD 谱界甚至零内层误差，都不保任意变化度量 PPA。C284的完整线性图每固定度量稳定，随当前方向转动却 gain²=1300/961 指数发散；新目标必须有跨步结构。[反例](research/canonical/unified_ppa_inexact_interfaces.md#uic-moving-spd)。
- 非单射核的非解物理输入可以只有零见证种子，强制零吸收的相对规则不保证任意逼近内层有限终止。精确种子存在与可实施 oracle 分开。上述失败不排带明确原图 lifting、非零见证或零证书分支的修正版。

这些卡片保存**失败的精确目标和机制**。9/21 v0.9 的历史 SOURCE-MISSING 不能原封不动当作当前状态：I-001 历史包 100/101 项已展开、I-002/I-003–005/I-059 已恢复，I-075 专题包以展开内容恢复；I-097–099 与 I-102 仍未在盘点文件名中发现。I-005 是审计任务书，不是审计报告。未重构原证明的 N05/N10 仍标“来源包报告”；详情见 [来源谱系](research/SOURCES.md) 与 [no-go ledger](history/sources/提纯总账_2026-09-21_v0.9/03_NO_GO_LEDGER.md)。一种量尺在一个空间失败，不是整个比较问题不可能。

## F01 · 以单个 cusp / 仿射漂移层代替总体覆盖

- **尝试及机制**：构造严格 RLEB、所有正步长排除 LT 的算子，或在预置超吸引／尖点的比较层内证明 LT 第一纲；希望推广到自然完整原图母空间。
- **失败点**：特殊层可以是 Baire 且在自身余稀，却在母空间第一纲或位置未知；固定证书指数、局部缩域和精确同尾的量词并未自动保留。属于**总体推广逻辑缺口**，不是受限构造被反例否定。
- **排除范围与 salvage**：排除“一个例子/层内 residual 就完成总体大小”的论证。受限变形、任意步长排除仍是可复用测试；今后只有证明母空间位置和精确接口时才重启。[9/20 STATUS S6](history/sources/次单调论文研究/分类集研究/RLEB_LT_operator_space_research_asset_v1/RLEB_LT_operator_space_research_asset_v1/STATUS.md)，[9/21 N07](history/sources/提纯总账_2026-09-21_v0.9/03_NO_GO_LEDGER.md)。

## F02 · 局部 resolvent 数据冒充完整原算子

- **尝试及机制**：只看 \(T|_U\) 的轨道和反射模，或以选中的 proximal step 残差代替 \(r_F(u)=\inf_{v\in F(u)}\|v\|\)，再在原对象上使用误差界／类别结论。
- **失败点**：域外完整图点仍可改变逆纤维和最小残差；proper/quotient 的 T-only 观测也不自动 category-preserving。**信息损失和缺少提升定理**，不是“全域 T 不决定 F”。
- **salvage / 重启条件**：固定步长的全域完整 \(T\) 可由 \(F(u)=\{(p-u)/\lambda:p\in\operatorname{dom}T,\ u\in T(p)\}\) 反演。可从一开始采用完整紧源 \(F_{T,K}\)，或证明局部图卡的保真及类别保持条件。[9/20 07_final_handoff §2, §5](history/sources/次单调论文研究/分类集研究/RLEB_LT_operator_space_research_asset_v1/RLEB_LT_operator_space_research_asset_v1/01_CANONICAL_HANDOFF/mathematician_handoff/07_final_handoff.md)。

## F03 · 旧解选择稿把 \(J_{\mathcal G}\) 无条件升级为 \(J_{\lambda F}\)

- **尝试及机制**：用局部图块 \(\mathcal G\) 的收敛证明直接声称完整算子 resolvent 同样单值并具有全部模界。
- **致命反例**：\(F(u)=\{u,-u\}\)，\(\mathcal G=\{(u,u)\}\) 时 \(J_{\mathcal G}(x)=x/2\)，但 \(J_F(0)=\mathbb R\)。原量词版本错误。
- **salvage / 修补版本**：一般定理只陈述局部 \(T=J_{\mathcal G}\)，或另证共同轨道区域的完整纤维一致性；具体两个显式构造单独验证了完整 resolvent，故不受该一般接口漏洞牵连。[9/21 verified core §4](history/sources/提纯总账_2026-09-21_v0.9/02_VERIFIED_CORE.md) 与 [修订关闭包](history/sources/次单调论文研究/分类集研究/RLEB_LT_operator_space_research_asset_v1/RLEB_LT_operator_space_research_asset_v1/06_RELATED_MANUSCRIPT_ASSETS/solution_selection_revised_v1_delivery.zip)。

## F04 · 普通完整图／\(C^0\) Baire 作为最终量尺

- **尝试及机制**：在中立无参数的宽图空间或普通一致收敛动力空间直接比较“多少对象”有 LT / RLEB 证书。
- **来源包报告的失败点**：局部完整连续 resolvent 类本身第一纲；粗糙近恒等扰动把全部正 Hölder 类一起判小。测到野生连续动力与正则动力的差，而不是两套认证的相对能力。
- **salvage / 重启条件**：将这些来源报告作为新母空间的待恢复反塌缩测试；当前不能作已证反定理调用；若要另用 Baire，应给非退化分母及结构上有理由的拓扑，并追齐原证明的精确图卡。[9/21 N05](history/sources/提纯总账_2026-09-21_v0.9/03_NO_GO_LEDGER.md)；部分原审计文件本次未附。

## F05 · 原动力度量的“差集非 σ-upper-porous”目标

- **尝试及机制**：对 \((X_D,d_{\rm dyn})\) 的 \(\mathcal R_D\setminus(\mathcal L_D\cup\mathcal M_D)\) 证明绝对孔隙意义下不小。
- **来源包报告的反定理**：\(\mathcal R_D\subseteq\mathcal H_+\in\sigma\mathcal P^-\subseteq\sigma\mathcal P^+\)，差集作为子集也被判小；整个原目标在该环境中被否定。机制是正 Hölder 层可制造统一微观孔洞。
- **salvage / 重启条件**：保留所报告的负结论和量尺诊断；同一 \(X_D,d_{\rm dyn}\) 上的原目标与报告冲突，须先恢复精确定义与证明，或明确反驳该报告；摘要本身不是已证禁止门。若新度量／等价关系改变，须先解释其自然性并核验相应孔隙传递条件。原精确定义、常数和证明需从历史 PRO 包恢复。[9/21 N10](history/sources/提纯总账_2026-09-21_v0.9/03_NO_GO_LEDGER.md)。

## F06 · 其他量尺／结构捷径

| 路线 | 具体停点 | 保留的东西与重新尝试条件 |
| --- | --- | --- |
| 轨道小集理想 \(\mathcal J_{\rm orb}^B\) | 来源包报告 LT、RLEB 和差集同时小；比第一纲细仍无鉴别力 | 用作候选大小不变量的反塌缩测试，N08 |
| 可数紧包络 | LT 的闭无限维 Banach 球“大”来自远端无关自由度 | 新尺度须对该自由度稳定，N09 |
| 局部 germ 直接商 | 非Hausdorff排除Polish，但不自动排除Baire；[C177](research/canonical/topological_repair_obstructions.md#tr-germ)给多点平凡拓扑且仍Baire的精确商 | 分别核分离性和Baire性；不能借该例认证历史完整图/全时间空间，N06 |
| fixed-\(E\) Foran 修复 | 闭性不保证线性正则相交；[C178](research/canonical/topological_repair_obstructions.md#tr-intersection)给轴/抛物线反例，[C166](research/canonical/operator_profile_tools.md#op-nonattainment)给闭纤维残差不达 | 历史orbit-code/Poisson预算仍为来源报告，先恢复精确对象与原证明，再核 \(\forall U\exists V\)，N11–N12 |
| 为锥、Markov、RL 强设一个母定理 | 锥 MSCQ 缺同目标和反射接口，Markov \(\Psi\) 非 ordinary RL residual | 可统一叙事，数学定理保持独立，N04 |

表中 N 编号均指 [9/21 原 no-go ledger](history/sources/提纯总账_2026-09-21_v0.9/03_NO_GO_LEDGER.md)。网络、工具、审稿模型或编译失败均不在这里当数学反证。

<a id="f07"></a>
## F07 · “Polish”被当作给定度量完备

- **原尝试**：9/19 扩展稿 extensions_moduli_structure.tex 的随机推论仅写 \((\mathsf X,d_{\mathsf X})\) Polish；在期望距离收缩和 Dini 步长包络下证明几乎处处有限长度，然后用“completeness”推出空间内极限。
- **错误位置与性质**：Polish 若取拓扑可完备的标准含义，不保证**所指定** \(d_{\mathsf X}\) 完备。取 \(\mathsf X=(0,2)\) 通常距离，\(S=\{2^{-n}:n\ge1\}\)，确定性 \(X_k=2^{-(k+2)}+4^{-(k+2)}\)。令 \(D_k=4^{-(k+2)}\)，\(\omega(t)=4\sqrt t\)，\(\kappa=1/4,R=1/16\)；有 \(D_{k+1}=D_k/4\) 和 \(s_k\le[D_k+\omega(D_k)]/2\)，却 \(X_k\to0\notin\mathsf X\)。这是否定原**措辞的一个解释**的真实反例，不否定期望和 Dini 的求和计算。
- **salvage / 修补**：明示给定度量完备（可用 complete separable metric space），则稿内 Tonelli、有限长度、Cauchy 与闭 \(S\) 的证明链成立；不需另加 \(\omega\) 凹性。确定性 complete-metric transfer 本就明确完备，不受影响。[holder_structure H06](research/holder_structure.md)。

## F08 · 全局纤维实现误读为局部收敛认证

- **诱人的错误推论**：9/23 的 graph-maximal 全局 RL 可实现每个直径受限非空紧零集，于是把任意这类 \(K\) 当作也满足 9/19 局部收敛/极限回缩条件。
- **精确障碍**：9/19 的连续极限回缩需同图块全对模、局部 coverage、输出 EB、兼容、Dini 与不变开域；合取成立则 \(S\cap U\) 为 Euclidean neighborhood retract、局部可缩。Cantor 型紧集在其非孤立点不局部可缩，因此其全局实现不能在那些点同时满足这套附加条件。
- **salvage**：全局纤维分类与局部回缩结果都保留；这条跨稿条件限制可用来攻击某个给定实现的 EB/coverage，而不是宣称结构定理互相矛盾。[结构模块 H03/H05](research/holder_structure.md)。

## F09 · 将逐分支或物理步长当作混合律的真实残差

- **尝试及机制**：对随机近端核用 \(\sum_i p_iW_2(\mu,(T_i)_\#\mu)^2\) 或 \(\mathbb E\|X-T_\xi X\|^2\) 测量到不变律的距离，试图把它们直接代入混合核的 law-step EB。
- **精确失败点**：有限个有定点的 firmly nonexpansive 分支，其逐支推前残差零集仅是共同定点集支持的律。标量不一致双近端 \(T_\pm x=ax\pm(1-a)\)、\(0<a<1\) 有唯一混合不变律 \(\pi_a\)，两分支无共同定点；在平稳状态真实 law-step 为零，却有 \(\mathbb E|X-T_\xi X|^2=2(1-a)^2/(1+a)>0\)。这是**残差对象错误**，不否定混合核自身的线性 EB。
- **可回收成果与重启条件**：逐支残差精确检测共同固定点支持律；混合律用相同守恒边缘的 \(\mathcal R_\nu(\mu)=\mathsf W_\nu(\mu,\mu P)\)，其双边 EB 见 [RP-EB](research/canonical/random_proximal.md#rp-eb)。若要改用同步 OT 缺陷或普通 \(W_2\)，先独立证明零集和完整同对象桥；不得因为数值趋势相近而换残差。

<a id="f10"></a>
## F10 · 从算法收缩或单调性直接倒推原图误差界

- **原尝试**：由完整 \(J_{\lambda F}\) 严格收缩猜 \(F\) 强单调；或由 \(F\) 严格单调、cocoercive 且每条 PPA 轨道收敛猜存在趋零 gauge 的统一局部真残差 EB。
- **失败机制**：[EX01 旋转](research/canonical/example_atlas.md#ex01) 对任意 \(\lambda\omega>0\) 的完整 J 收缩因子 \((1+(\lambda\omega)^2)^{-1/2}<1\)，而单调内积恒为零。[EX02 无限维正紧对角](research/canonical/example_atlas.md#ex02) 对 \(x=te_n\) 有固定距离 \(t\) 而真残差 \(t/n\to0\)；每个固定有限迭代次数 \(k\) 的算子范数 \(\|J_\lambda^k\|_{\mathrm{op}}=1\)，尽管每个固定非零初值的轨道强收敛到 0。两例分别阻断不同的无条件逆推；后者依赖无限维尾方向。
- **可回收成果与重启条件**：旋转例仍有精确线性真 EB 和 PPA 速率；对角例仍逐点强收敛。新增定理需说明使谱隙、闭值域或原图几何联结起来的额外条件，并在相同空间和量词下证明；有限维截断不能作为对角例的反证。

## F11 · 同一图任意换步而保留全对 Hölder–RL

- **原尝试**：已知固定 \(\lambda\) 的全图 \(\gamma<1\) RL，直接宣称所有 \(\eta>0\) 仍有同类全对证书。
- **失败点**：用旧 Cayley \(C(s)=\operatorname{sgn}(s)|s|^\gamma\) 反生成同一完整图。新输入映射 \(Q=\alpha I+\beta C\) 在 \(\eta>\lambda\) 时折叠两旧输入，故新 Cayley 连单值都不是；在 \(0<\eta<\lambda\) 时虽可成为全局 Lipschitz，新反射无穷远线性增长，所有全局次线性 Hölder 指数仍失败。[PD-STEP](research/canonical/parameter_dictionary.md#pd-step)。
- **可回收成果与重启条件**：确切换步坐标、\(Q\) 单射判据与 \(\alpha-|\beta|L>0\) 时的 Lipschitz 充分界成立。任何新换步推广先核同图、自然域与目标 coverage；取逆或缩放值域是改变关系的另一操作。

<a id="f12"></a>
## F12 · 多步路径的逐词量词与非平凡周期

- **尝试与机制**：9/09 札记 §4 从每个合法词的幂指数 A_w>1 直接说有共同收缩半径；§3.4 将非平凡相位周期写作整轨道有限长度定理的推论。前者交换了“对每个词存在半径”与“存在半径对每个词”；后者忽略周期内不消失的位移。
- **精确反例**：无限一阶词取 C_j=1、A_j=1+1/j。各词在近零尺度都比线性小，但对任意固定 0<t<1，sup_j t^{A_j}=t，无法取统一 κ<1。T(x)=1−x 满足 T²=I，非中点的相位序列恒为两点周期；任何管控实际块内位移的 G(0)>0 使 Σ_qG(0) 发散。
- **salvage / 重新尝试条件**：[C31–C33](research/canonical/path_atlas.md) 将 universal-selection 前缀覆盖、统一位移预算和终点收缩合取；有限词集或 inf A_w>1 且 sup C_w<∞ 恢复统一幂结论；仅知块迭代收敛时用单独的相位连续性命题。历史 M1 捕获常数须从原生图重新核算，不能继承本修订的状态。旧来源见该模块 PA-SOURCE。

<a id="f13"></a>
## F13 · 不保秩地传递外层线性误差界

- **尝试与断点**：把 φ 的残差 EB 和 c(x̄)∈argmin φ 当作足以给 φ∘c 的同阶真实残差界，漏掉 Dcᵀ 对外层次梯度的统一下界与到目标的定量修复。
- **反例**：c(x)=x²，φ(z)=z²/2，x̄=0。外层 d(z,{0})=||∂φ(z)||；复合 F(x)=2x³，S={0}，不存在邻域常数 K 使 |x|≤K|2x³|。这证伪同阶线性传递，不证伪一切非线性 gauge。
- **salvage / 重启**：[C35 满秩版本](research/canonical/composite_subregularity.md#cs-eb) 用 σ>0 同时保证修复及真实残差；秩亏研究需原生乘子不抵消和临界方向条件，不能把待证的残差增长当前提。

<a id="f14"></a>
## F14 · M1 两步捕获被误当成缺乏一步距离收缩

- **原尝试与关键机制**：旧多步札记 §5 的显式 \(T\) 在端点附近两步进入线段零集，分别提取的反射指数 \(1/3\) 和输出 EB 指数 \(1\) 的乘积小于 1；因而曾用它支持“必须越过已有一步轨道定理”的扩大判断。
- **具体断点**：两个各自最坏的标量模没有保持同一状态的 \(s=a-3b\)。对**这个单值映射**，在 \(B_{1/(96\sqrt {10})}((2/3,0))\) 上实际已有锐一步距离因子 \(3/\sqrt {10}<1\)，[C39](research/topics/path_dynamics/m1_capture.md#m1-sharp) 给逐项证明。此前两步捕获结论本身仍成立；错误在于从标量证书失败推断一步几何失败或推出对现有轨道定理的严格分离。
- **可回收内容与重启门**：[C38](research/topics/path_dynamics/m1_capture.md#m1-capture) 保留显式两步捕获，联合活动关系比独立标量包络更强；它仍是研究原生路径证书的动机。要声称真正多值算法的每条选择或已有理论的严格排除，先恢复原始 `Sign` 图、证明输出与分支同一性，并逐项核旧定理前提。历史 9/09 多步札记与随后旗舰升级札记 §2 是此修订的版本谱系。

<a id="f15"></a>
## F15 · 从局部最小和驻点残差直接转到二阶目标

- **尝试与缺口**：只凭基点为局部极小，便把到驻点集 \(\Gamma\) 的残差论证用于更小的二阶目标 \(\Theta_2\)，遗漏附近其他驻点是否仍为目标。属于**目标集合不一致**，并非外层 gauge 的数值精度问题。
- **精确反例**：[C41](research/topics/composite_regular/oscillating_target.md#ot-maxima) 的 \(C^\infty\) 正函数在零点严格全局最小，却有 \(x_k\to0\) 的严格局部极大点。它们真残差为零，到完整 \(\Theta_2\) 距离为正；任意 \(\Psi(0)=0\) 的全邻域目标正确 EB 失败。驻点弱分离也恰好失效，因为 \(f(x_k)>f(0)\)。
- **salvage 与重启条件**：[C34](research/canonical/composite_subregularity.md#cs-transfer) 保留局部最小、弱分离与目标夹逼的正向距离一致性。若要在弱分离以外工作，需另证某种排除坏驻点的原生目标一致条件；不能把目标 \(\Theta_2\) 改成 \(\Gamma\) 后仍称解决原命题。

<a id="f16"></a>
## F16 · 把完整图全对 RL 和真 EB 当成输入覆盖

- **尝试与机制**：由完整图上的全对反射模、非空闭零集和实际图输出的真实残差 EB，断言零点附近所有输入存在 proximal 步，从而启动局部 PPA。
- **致命缺口**：[C47 / GX-074](research/topics/path_dynamics/discrete_coverage.md#dc-gap) 取紧图 \(K\times\{0\}\)，\(K=\{0\}\cup\{1/n\}\)。整个自然域 K 上每个 \(0<\gamma\le1\) 有全对 \(\mathrm{RL}(\lambda,\gamma,1)\)，在所有有限残差输出上 \(d(u,S)=r_F(u)=0\)，但任意零邻域有输入不在 K，完整 resolvent 的纤维为空。图闭性和全图量词都不能修复缺失的输入。
- **完整定义域补强**：[TRS-COVERAGE-GAP](research/canonical/true_residual_selection_rleb.md#trs-coverage-gap) 给闭图且 domF=R 的全对 Hölder/全域三次真 EB 反例，qγ>1 仍缺零邻域覆盖；近端自然域只有两个半线与零点。
- **可回收成果与重启门**：图上的全对模和输出 EB 各自保留；要得到每个邻近输入的轨道，另证 \(V_0\subset\operatorname{ran}(I+\lambda F)\)，还需同一分支的输出留域、兼容及总长度预算。若目标从 \(S=K\) 改为 \(\{0\}\)，旧 EB 不再成立，这属于不同命题。此路线与 F02 的“局部图不保完整纤维”是两种独立的信息门。

<a id="f17"></a>
## F17 · 两个分离的最坏指数不能相乘为锐轨道阶

- **尝试与断点**：已知某些输入达到锚漂移指数 \(\theta\)，另一些图点达到残差 EB 指数 q，就断言指定映射的实际输出有锐 \(\theta q\) 阶。两个存在量词可指不同序列，且不保证选中步与锚距离同阶或这些序列都是合法近端输入。
- **可回收结论**：[C49](research/canonical/nonisolated_alignment.md#na-compose) 在整个共同输入家族的真 EB、小步门和统一锚模下给 upper \(\theta q\)；[C50](research/canonical/nonisolated_alignment.md#na-sharp) 再要求**同一**序列上 \(a_n/r_n^\theta\)、\(t_n/a_n\)、\(s_n/t_n^q\) 的三个正有限极限，才给相应的正归一化因子。旧 §9.1 也明确区分二者。没有同序列见证时保持上阶，不写“最优”。

<a id="f18"></a>
## F18 · 将移动输出锚的反射界改为固定锚或集合收缩

- **尝试与断点**：从 \(d(y,S)=o(\|w\|)\) 及 \(\widehat x\) 关于**输出附近选取的** \(p=p(y,w)\) 近似反射，推断任一固定 \(p_0\in S\) 的反射缺陷小，或推断 \(d(\widehat x,S)<d(x,S)\)。
- **反例与回收**：[MA-LIMIT](research/canonical/moving_anchor_reflection.md#ma-limit) 取线性零集 S 与在每个零点均含 0、\((1/n,1/n)\) 的关系。真残差与输出距离都为零，移动锚取 \(p=y\) 有零缺陷；固定 \(p_0=0\) 的相对缺陷却趋 2，集合距离反射前后相等。C51/C52 的点态界仍成立。
- **重启条件**：要谈固定锚，另控 \(\|p(y,w)-p_0\|\) 相对输入尺度；要谈集合距离收缩，另证最近点漂移、兼容和留域等针对**同一算法**的条件。只改锚的名称不是证明。

<a id="f19"></a>
## F19 · 将指定分支的锚定模升级为全对 RL

- **尝试与断点**：只控制每个输入相对其近似最近零点的 Cayley 偏移，并有真残差 EB 与收缩，于是想对任意两个输入断言同参数的全对 RL。锚定比较没有控制两个非零输入之间的振荡。
- **完整反例**：[C55](research/canonical/named_branch_local.md#nb-oscillation) 的完整关系由 \(T(x)=x[3/10+(1/10)\sin(x^{-2})]\) 反演。对零点锚有 \(\gamma=1,L=3/5\)，所有输出满足 \(|y|\le(2/3)r_F(y)\)，而 Cayley 导数沿 \(x_n=(2\pi n)^{-1/2}\) 无界，故任何零邻域的全对线性 RL 均失败。
- **回收与重启门**：[C53/C54](research/canonical/named_branch_local.md) 直接用 anchored 条件证明指定分支的有限长度及幂次上阶，无需全对升级。若目标是完整图上任意两点的模或所有完整 resolvent 分支，另证跨输入比较与完整纤维条件；本例不否定可能的较弱 Hölder 指数。

<a id="f20"></a>
## F20 · 全对图块与覆盖不足以生产完整零集的锚

- **尝试与断点**：由图块全对 RL、指定输入 coverage 直接推 C53 的锚定条件，忽略图块所含零图点 \(S_G\) 对完整零集 \(S\) 的距离是否保真。全对不等式只能拿同一个图块里的 \((p,0)\) 来比较。
- **反例**：[C57](research/canonical/all_pairs_verifier.md#av-gap) 的完整 \(F(y)=\{0,y\}\)、图块 \(G=\{(y,y)\}\) 满足 \(L=0\) 全对 RL 且满输入覆盖，但 \(S=\mathbb R,S_G=\{0\}\)。所有非零输入到 \(S\) 距离零而指定 \(T(x)=x/2\) 不固定，输出真 EB 仍成立；完整 J 同时含 \(x\) 和 \(x/2\)。
- **回收及重启条件**：[C56](research/canonical/all_pairs_verifier.md#av-bridge) 在 active set 上另加 \(d(x,S_G)=d(x,S)\)，便能以近似 infimum 构造锚，无须投影取到；之后真 EB、兼容、留域和完整排他各自另证。这里的反例不宣称该保距离条件是任何算法收敛的普遍必要条件。

<a id="f21"></a>
## F21 · 一般 gauge 的残差窗口被当作无窗口邻域界

- **尝试及断点**：窗口假设只检查 \(r_F(u)<\delta\) 的点；若直接把它用于邻域内全部有限残差，就必须控制阈值以上的 \(d(u,S)\) 与 \(\psi(r_F(u))\)。正幂有 \(\psi(\delta)>0\)，但允许的非减 gauge 可在残差 \(1\) 仍为零。
- **闭图反例**：[RW-FLAT](research/canonical/residual_window_bridge.md#rw-flat) 的完整闭图取 \(F(0)=\{0,1\}\)、\(F(u)=\{1\}\) 对 \(u\ne0\)，\(S=\{0\}\)、\(\psi(t)=\max\{t-2,0\}\)、\(\delta=1/2\)。窗口内只见零点；任意零邻域的非零点却有 \(r_F=1\)、\(\psi(r_F)=0<d(u,S)\)。这是量词及 gauge 阈值的漏洞，不否定窗口版原陈述。
- **可回收结果与重启门**：[C59](research/canonical/residual_window_bridge.md#rw-positive) 给出 \(\psi(\delta)>0\) 时缩至 \(B(\bar u,\psi(\delta))\) 的充分桥。若 gauge 只在 \([0,\eta)\) 定义，桥的无窗口结论只针对 \(r_F<\eta\)；改为全部残差须另定义全域 gauge。反例不满足额外全对 RL，因此不能被拿去否定加 RL 的特殊定理。

<a id="f22"></a>
## F22 · 闭的全局近端图与有限长轨道自动给不变极限或 law-step EB

- **尝试与断点**：把全局多值近端图的闭性当作任意指定选择核的弱连续性，遂由有限长物理轨道推极限律不变；再把真实 law-step 的精确零集自动升级为零点附近一致消失 gauge EB。图的闭性只管允许的**集合**，不管在 tie 点跳变的选择概率；exact-zero 只管残差恰零，不管趋零序列的紧性或逆连续性。
- **完整反例**：[C63](research/topics/random_markov/proximal_selection_seam.md#ps-example) 的固定二维 group-\(\ell_0\) 目标有闭完整全局 prox 图；fair tie 核沿 \(a_kv\downarrow v\) 有有限长度而 \(K(v)=\tfrac12\delta_0+\tfrac12\delta_v\)。唯一平稳律是 \(\delta_0\)，但每个完整 \(W_2\) 邻域可装入 \(\mu_k\) 使 \(\mathcal R(\mu_k)\to0\)、\(d(\mu_k,\delta_0)\to\sqrt{2\epsilon}>0\)。
- **回收与重启门**：[C62](research/topics/random_markov/proximal_selection_seam.md#ps-absorption) 的同一目标全局 prox 平稳吸收律仍成立，真 law-step 的零集仍是平稳律。要救极限不变性须核具体核在**该极限**的闭/连续传递；要救 EB 须限制真正排除上述质量稀释序列的律空间或加入定量逆界。改用随机换目标、同步 OT 残差或完整次梯度 resolvent 是新对象，不沿用本反例的真值。

<a id="f23"></a>
## F23 · 从同名 M1 显式外层映射认证历史原生 Sign 方程

- **尝试与断点**：历史多步 §5 给出 \(T(p,q)=(p-f(p-3q),0)\) 并称来自一个真正多值 Sign 广义方程，企图据此把显式 T 的两步捕获、锐一步界或真实残差赋给**历史原生循环算法的全部路径**。旧稿没有写出原生方程的完整图、每个相位与全部允许选择；另有同名 M1/SO-06 是不同的两分支 Minty benchmark，不能拼作来源。
- **诚实回收**：[C64 新构造](research/topics/path_dynamics/m1_sign_lift.md#sl-graph) 反向定义一个闭的完整多值 \(F_{\rm lift}\)，其全域单位步长 resolvent 恰为这个 T，并直接算零集及真残差。这只证明**存在一个** Sign 图实现；完整 J 若在全域预先等于 T，其图可反演唯一，但历史模型未证明是该完整 J，也可能是多相位组合。
- **重启条件**：恢复历史原生方程的完整定义、自然域、全部图值和每步相位/选择；逐输入检验它们与 T 的路径对应。缺任何一项则 C38/C39 只授给显式 T 或已经明确新定义的 \(F_{\rm lift}\)，不能写“原生多值桥已闭”。

<a id="f24"></a>
## F24 · 将两次最坏矩包络当作同耦合复合的锐界

- **尝试与断点**：对同一联合变量逐点已有 \(S\le CD^\gamma,D_+\le KS^q\)，却先各自对**所有**概率律取最坏 \(L^p\) 包络，再把两个标量函数复合，误以为其锐性可以在同一个分布上同时取到。
- **定量见证**：[C69](research/topics/random_markov/scalar_moment_envelope.md#sme-power) 在 \(0<\gamma<1,q>1,\gamma q=1,0\le D\le R\) 上：同一变量先复合再取矩是 \(KC^qt\)，分开取各自锐包络是 \(KC^qR^{1-\gamma}t^\gamma\)，比值 \((R/t)^{1-\gamma}\) 随 \(t\downarrow0\) 发散。两个“锐”极值可由不同概率律实现，不能拼成同一耦合的锐性。
- **回收与重启门**：若有同一合法耦合上的两条逐点证书和 \(D\le R\) 的实际硬支持，可先复合再积分；仅有 \(\|D\|_p\) 小无法调用局部 gauge。原生 Markov 更新仍需核目标边缘与可测耦合，抽象包络不代替这项存在性。

<a id="f25"></a>
## F25 · 全纤维线性收敛被逆推为完整图全对 RL

- **原尝试与断点**：从闭完整图、满 Minty 输入域、原算子和完整最小步的线性真 EB，以及**每条**近端选择路径的统一线性收敛，猜存在同一完整图块上任意两点的零消失反射模。轨道只控制实际输入与其可选输出相对零集的径向行为，没有排除同一输入的跨支碰撞。
- **精确反例**：[GX-075 新对象卡 C72–C75](research/topics/examples/diagonal_spike_relation.md#ds-rl) 的对角图并原点离散竖支具有上述全部性质，但两个趋零图点的 Minty 输入均为 \(\lambda/n\)、Cayley 输出不同，任何 \(\omega(0)=0\) 的全对 RL 即刻失败。零锚最优线性模 1 同时成立。
- **保留与重启**：该例的完整每选择有限长度、真残差和二参数区仍可独立调用。要恢复全对条件，另核同输入唯一性及跨输入的统一反射模；不能从动力收敛或选中锚定条件反推它。更换完整图或只取一支属于新命题。

<a id="f26"></a>
## F26 · 将最近逆点的线性模或半阶 MR 移植给其它正则轴

- **尝试与断点**：GX-076 的 \(d(0,\Theta^{-1}(y))=|y|\) 仅看最近逆点，不能断言全部逆点线性 calm，更不能断言以任意附近输入和目标为量词的线性 MR。相反 \(\Theta^{-1}(y)\) 对小正 \(y\) 含 \((0,\sqrt y)\)；\((0,t),y=0\) 给距离 \(|t|\)、残差 \(t^2\)，线性固定目标和两变量 MR 均失败。
- **保留及精确门**：[C76/C77](research/topics/examples/hemiregular_piecewise_parabola.md) 的最近逆点 HREG 线性锐模 1 与两变量半阶锐模 1 分别成立；负目标纤维端点不取到但距离可对闭包求。此映射 \(\mathbb R^2\to\mathbb R\) 没有本项目同空间 Cayley/RL 身份；原点连续也不提供参考点附近的局部闭图。若改用闭图版本或同空间嵌入，必须重建对象和量词。

<a id="f27"></a>
## F27 · 原算子零系数误差界移植给近端步残差

- **尝试与断点**：在完整 \(F=\partial|x|\) 上，非零点真原算子残差恒为 1，因输入邻域可缩，固定零目标线性 EB 的最优**局部系数下确界**为 0。若因此对 \(J_{\lambda F}\) 的 fixed-point 步残差声称系数 0，则改变了残差对象。
- **精确见证与回收**：[C78/C79](research/topics/examples/absolute_value_subgradient.md) 对每个 \(\lambda>0\) 给完整 \(J(p)=\operatorname{sgn}(p)(|p|-\lambda)_+\)；\(|p|<\lambda\) 时 \(d(p,\operatorname{Fix}J)=|p-J(p)|=|p|\)，步 EB 的锐局部系数是 1。原算子逆像局部钉住与一步终止依然同时成立，但两种常数不能相互替换。若 gauge 只定义在残差小于 1 的窗口，原算子窗口只剩零点，须另列真空范围。

<a id="f28"></a>
## F28 · 受限图的一步证书被授给完整母图或无限轨道

- **尝试与断点**：GX-032 先给 \(F_\infty(x)=-\sqrt x\) 的半直线母图，再在 \(U=[0,1/16]\) 截取 \(\Gamma\)。若把短支逆图公式称为母图完整 resolvent，便漏掉母图从输入 0 到输出 1 的远支；若由受限 \(L=3\)、真二次 EB 和一步 \(O(p^2)\) 猜无限二次收敛，便漏掉下一输入是否仍在受限自然域。
- **精确反证**：[C85/C86](research/topics/examples/restricted_root_graph.md#sr-escape) 在受限 \(F_U\) 中给 \(D_U=[-3/16,0]\)、每个非零输入的输出 \(J(p)>0\notin D_U\)，没有非零合法第二步。[C87](research/topics/examples/restricted_root_graph.md#sr-parent) 对真正完整的 \(F_\infty\) 给 \(J(0)=\{0,1\}\)，同输入不同反射输出使零消失全对模失败；非零完整路径向 \(+\infty\)。
- **可回收与重启门**：受限图三项锐成对常数、真二次输出 EB 和锐一步比值都独立成立。任何轨道定理须逐步证明指定输入域不变和完整纤维排他；任何母图断言须重新对全部远支检验。扩大原关系是改变对象，不是为受限证书补一个推理步骤。

<a id="f29"></a>
## F29 · 大零集上的真空固定目标 EB 被当作扰动目标正则性

- **尝试与断点**：只因完整关系 \(F=N_B\) 在参考零点的固定目标 MSR 系数下确界为 0、全域反射非扩张，便推原关系有任意正指数两变量 MR/HREG 或 inverse Aubin。固定目标在 \(\operatorname{dom}F=B=S\) 上两边均零，域外残差为无穷，完全没有测量非零目标的逆像跳变；全邻域的 \(0\cdot\infty\) 还需约定，故只称系数**下确界** 0。
- **精确反例**：[BN-REGULARITY](research/topics/examples/ball_normal_cone.md#bn-regularity) 对每个边界 \(e\in\partial B\) 取 \(y=-te\to0\)：\(F^{-1}(y)=\{-e\}\)，\(d(e,F^{-1}(y))=2\)，而 \(\|y\|=d(y,F(e))=t\)。内部参考点的非零目标逆点也立即跳到球面。因而每个参考零点的两变量及固定输入正指数界失败；逆 Aubin 取 \(e\in F^{-1}(0)\) 同样失败。
- **回收与重启门**：完整法锥的全图二参数区和锐 \(L=1\) 反射非扩张仍成立；固定目标系数下确界 0 仍是诚实但真空的陈述。要得到有内容的 EB，先说明非孤立零集、域外残差、目标扰动和输入 coverage 的同一规范；改零集或引入其它残差须另立命题。

<a id="f30"></a>
## F30 · 锐全局逆像界被误读为 rectangularity 或反射严格收缩

- **尝试与断点**：把完整、极大且严格单调的全域线性图的全局 MR 常数 1，当作正 cocoercivity、rectangularity 或同一步长全对反射 \(L<1\) 的证书。逆像界控制 \(\|F^{-1}\|\)，等价地控制 \(F\) 的下奇异值；它不管 \(\langle h,Fh\rangle/\|Fh\|^2\) 在高维尾部趋零。
- **完整见证**：[C102/C103](research/topics/examples/skew_compact_diagonal.md#scd-inverse) 的 \(F=D+B\) 有 \(\|F^{-1}\|=1\)、所有目标完整单值逆像、全域近端严格收缩，但高块使正 cocoercivity 模为零、反射锐 \(L=1\)。对 \(x=0,v=(1/n)_n\in\operatorname{ran}F\)，有限支撑 \(z^{(N)}\) 又直接给 rectangular 条件的配对下确界 \(-\tfrac14\sum_{n\le N}1/n\to-\infty\)，无需导入旧稿所用外部等价命题。
- **回收与重启门**：全局真逆像界、每条近端几何收敛和极大单调各自成立。要得正 cocoercivity 或反射严格模，须另证同一完整图的内积下界相对 \(\|Fh\|^2\) 或相应 Cayley 严格界；有限块上的正系数不可无条件统一至 \(\ell^2\)。

<a id="f31"></a>
## F31 · 逐向量严格下降被当作统一近端收缩

- **尝试与断点**：在完整 Volterra 图上，由 \(\|J_\lambda p\|<\|p\|\) 对每个非零 \(p\) 断言存在一个共同 \(c<1\)，或由每个轨道强趋零断言有限时间的一致收敛率。逐点的严格不等式并无单位球紧性，高频方向可任意接近不动方向。
- **精确见证**：[C105](research/topics/examples/volterra_integration.md#vo-prox) 对每个固定整数 \(k\ge1\) 给 \(\|J_\lambda^k\|_{\rm op}=1\)，而由能量、稠密值域另证 \(J_\lambda^kp\to0\) 对每个固定 \(p\) 强成立。同一高频序列分别否定真算子残差和近端步残差的任何统一消失 gauge EB；两种残差不能互换。
- **可回收与重启门**：极大单调、全域完整近端、全对反射锐 \(L=1\) 和逐轨道强收敛均保留。要给统一速率或误差界，须增加可独立验证的频率一致性、闭值域/逆界或更强的共同模；有限维截断的常数不自动统一到 \(L^2\)。

<a id="f32"></a>
## F32 · 把负三次图块的单值近端称作完整近端

- **尝试与断点**：在 \(3\lambda M^2<1\) 的负三次短图块得到全对线性 RL 和单值 \(T_M\)，便断言完整全域关系 \(F(x)=-x^3\) 的 \(J_{\lambda F}\) 也单值、全对，或据一步图块界推出无限路径。完整零输入同时有 \(0,\pm\lambda^{-1/2}\) 三个输出；图块非零合法路径又有限步离开其自然输入域。
- **回收与重启门**：[C106/C107](research/topics/examples/negative_cubic_branch.md#nc-object) 的图块锐常数、固定零目标真 \(1/3\) EB 与完整逆像两目标 \(1/3\) 模各自成立，后两者和正三次 EX03 有符号对应。要研究完整算法的全部选择，须保留远支并逐步验证完整纤维；要延长指定短分支，需新不变域证明，不能仅把图块扩大名称。

<a id="f33"></a>
## F33 · 零系数真残差或严格近端模被当作非零无限路径

- **尝试与具体断点**：GX-055 极点图在所有固定目标正幂上有局部 EB 系数下确界 0；当 \(\lambda>2\varepsilon^2\)，完整 J 在**自身自然域**还有锐 Lipschitz 模小于 1。若据此声称非零初值存在无限 PPA 路径，便漏掉输出仍可作下一输入的留域条件。此步长的自然域除 0 外只含负输入，而全部非零近端输出为正，第一步后立即无合法续步。\(\lambda<\varepsilon^2\) 虽有零输入球，却在 0 有完整双输出，所有极点支路径也有限步离域。
- **可回收与重启门**：[C108/C109](research/topics/examples/isolated_pole_relation.md#ip-minty) 的全步长锐全对模、完整 J Lipschitz 模、残差逃逸及路径分类分别成立。固定目标零系数是缩窗下确界，不是字面零常数；图闭与零点图孤立也不产生非零小残差输出。若要收敛定理，先在**同一完整 J 或已命名分支**上证明输入 coverage、自映射留域及兼容，不能只比较一阶模。

<a id="f34"></a>
## F34 · 旋转族的循环阶被误说成不能由其强模还原

- **原断言与范围**：Z07 GX-063 第 902–905 行将 GX-062 与 GX-063 的循环阶差异，解释为“不能还原到标量强单调模”。它们的完整逆像模确实都等于 1，但强单调系数分别为 \(1/2\) 与 \(1/\sqrt2\)，并不相同。
- **断点与修补**：在**这个**全域平面旋转族中 \(\mu=\cos\theta\)，而 [C123](research/topics/examples/planar_rotation_family.md#pr-cyclic) 的完整 Fourier 证明给 \(n\)-循环单调恰当且仅当 \(\mu\ge\cos(\pi/n)\)。因此族内的循环阶可以从该标量还原；可保留的比较只涉及同逆像条件数而不同循环阶。
- **边界**：这不证明一般算子只凭强单调系数就能识别循环阶。若在更广的图类重新提出“不可还原”，必须给同强模而循环性质不同的两个完整对象，并固定该模的精确定义。

<a id="f35"></a>
## F35 · 把 QP 输出 gap 直接加到反演总误差

- **尝试与断点**：旧 [Q03 摘要](research/range_finite_data.md#q-eval) 先用 \(e\) 表示候选参数 \(q\) 处 \(\|\widehat N(q)-N_m(q)\|\)，随后把同一个 \(e\) 直接加进 \(\|x-\widehat x\|\) 的三项界。前者仅是代理函数一次求值的误差；后者要求 \(\|\widehat x-A_m^{-1}(\widetilde v)\|\le e_x\)。漏掉候选点的固定点残差及 \(1/(1-\sigma)\) 放大。
- **精确反向检验**：即使 \(N_m(q)\) 完全精确、\(e_N=0\)，也可任意选择远离 \(A_m^{-1}(\widetilde v)\) 的候选 \(q\)，使 \(\widehat x=q-\lambda\widetilde v\) 很远；只由 gap 无法约束它。若 \(\lambda=1,F=I,C=0\)，单个零样本可取 \(N_m=0\)，\(v=\widetilde v=0\)，取 \(q> K_0\) 就使旧读法 \(\|0-q\|\le K_0+0+0\) 失败，其中 \(K_0=a/\sqrt{1-\sigma^2}\)。
- **可回收与重启门**：S23 原稿 `prop:evaluation` 与 `cor:totalerror` 分别给正确的两种误差门，并未被此反例否定。取 \(\widehat x=q-\lambda\widetilde v\)，先认证 \(e_N\)，再用 \(e_x=(\|q-2\lambda\widetilde v-\widehat N(q)\|+e_N)/(1-\sigma)\)；最后在完整逆纤维的共同 coverage 与观测噪声门下调用 [C20/Q03](research/range_finite_data.md#q-total)。这里修的是规范层缩写的类型错位，不是声称原稿定理错误。

<a id="f36"></a>
## F36 · 局部 RL 被用于测试尺度外的有限数据点对

- **尝试与断点**：旧 [C20-v1](CLAIMS.md#c20-v1) 允许局部 RL，只要求未知 Cayley 参数到样本的距离不超过 \(\delta\)，便在 Q02 中用 \(\|c-c_i\|\le L\delta^\gamma\)。但局部 \(\mathrm{RL}(\lambda,\gamma,L;R_0)\) 只对**同一认证图上、参数对距不超过 \(R_0\)** 的图点对成立；覆盖半径 \(\delta\) 本身不是这项证书。
- **完整反例**：在 \(\mathbb R\) 取 \(\lambda=1,\gamma=1/2,L=1,R_0=1\)，完整图恰为 \(\{(0,0),(51,-49)\}\)。两点的 Cayley 参数为 \(p=0,2\)，反射参数为 \(c=0,100\)，故局部 RL 对所有被测试的同点对成立，而跨点对在尺度外。只采样 \((0,0)\)，取 \(\sigma=1/2\)，则 \(M_\sigma=\sup_{t\ge0}(t-t^2/4)=1\)、\(a^2=1/2\)；单样本 QP 给 \(N_m=0,A_m=I\)。未知点参数被 \(\delta=2\) 覆盖，旧公式给 \(K_2<5\)，实际 \(\lambda|v-A_m(x)|=|-49-51|=100\)。全部样本兼容条件都真，失败仅来自越过局部成对尺度。
- **可回收与重启门**：[C20-v2/Q02](research/range_finite_data.md#q-cover) 保留原稿全图全尺度情形，并允许严格声明的局部版：样本与未知点属于同一 RL 图，每个使用的参数点对在证书尺度内（\(\delta\le R_0\) 是充分门）；要对完整逆纤维结论，须逐个覆盖**所有完整纤维图点**且它们属于该图。此反例不反驳 S23 的全尺度证明，也不把局部证书自动扩成全图性质。

<a id="f37"></a>
## F37 · 有限纤维的正选择条件被用于全部近端纤维

- **尝试与断点**：固定目标全局近端的主吸收等价只涉及指定核的吸收集 \(A_K=\{x:K(x,\{x\})=1\}\)。旧 [C62-v1](CLAIMS.md#c62-v1) 只要求**有限多值**纤维的各成员获正概率，却对所有输入断言 \(A_K=\{x:P_\lambda f(x)=\{x\}\}\)；无穷纤维允许核恒选输入本身。
- **完整反例**：在 \(\mathbb R\) 令 \(\lambda=1\)，\(f(y)=-y^2/2\) 对 \(|y|\le1\)，其余为 \(+\infty\)。目标函数在 \([-1,1]\) 上是 \(-xy+x^2/2\)，故 \(P_1f(0)=[-1,1]\)，对非零 \(x\in[-1,1]\) 则 \(P_1f(x)=\{\operatorname{sign}x\}\)。取 \(K(0)=\delta_0\)，其余输入选唯一解；所有有限纤维都满足正选择，而 \(0\in A_K\) 且 \(P_1f(0)\ne\{0\}\)。
- **回收与重启门**：[C62-v2](CLAIMS.md#c62-v2) 的 \(\pi K=\pi\iff\pi(A_K)=1\) 仍由同一目标的严格下降证明；纤维等式需对**每个**输入要求完整纤维有限并逐成员正概率，或另给每个纤维足以排除额外最小解的全支撑条件。二维 fair-tie 模型的纤维确为有限集，其后续结论不受影响。

<a id="f38"></a>
## F38 · 锚包络的指数与趋零步长被隐含调用

- **同一完整证人**：在 \(H=\mathbb R,\lambda=1,S=\{0,1\}\) 上取 \(x_n=1/n\)（\(n\ge8\)），\(D=U=\{x_n:n\ge8\}\)，指定 \(Jx_n=y=5/4\)。令完整关系在这些相关点上为 \(F(0)=F(1)=\{0\}\)、\(F(5/4)=\{x_n-5/4:n\ge8\}\)，其它纤维为空。于是 \(w_n=x_n-5/4\in F(y)\)，\(r_F(y)=9/8\)，\(r_n=d(x_n,S)=x_n\)，\(P_S(y)=\{1\}\)，\(a_n=1-x_n\)，\(t_n=5/4-x_n\)，\(s_n=d(y,S)=1/4\)。取 \(\psi(t)=t^2/4\) 定义于 \([0,3)\)，则 \(s_n=1/4\le\psi(9/8)=81/256\)、\(\psi(t_n)\le t_n/2\)，且 \(\psi(t)=o(t)\)。全部指定步均在此真 EB 和小步窗口内。
- **C49-v1 的断点**：对 \(r_0=1/8,K=1/8,\theta=-1\)，包络 \(\mathcal A(r)\le1\le K/r\)（\(0<r\le r_0\) 且家族非空）；端点 \(2Kr_0^{-1}=2<\eta_\psi=3\)。旧推论却对所有更小 r 写 \(\psi(2K/r)\)，当 \(r\le1/12\) 时其输入 \(\ge3\) 已越出 gauge 定义域。\(\mathcal A(r)\le Kr^\theta\) 只排除 \(\theta>1\)，不自动给 \(\theta>0\)。
- **C50-v1 的断点**：同一模型取 \(\theta=0,q=2\)，则 \(a_n/r_n^0\to A=1\)，\(t_n/a_n\to B=5/4\)，\(s_n/t_n^2\to C=4/25\)，三项比值均为正，\(r_n\to0\)，C49 的实际小步与 \(\psi=o(t)\) 也成立，但 \(t_n\to5/4\ne0\)，所以 \(B\ne1/\lambda\)。比值乘积 \(CB^qA^q=1/4\) 仍正确。
- **回收与重启门**：[C49-v2](CLAIMS.md#c49-v2) 对包络推论另取 \(K>0,\theta>0\)，端点门便控制所有更小半径；逐点 NA-3 无需此幂假设。[C50-v2](CLAIMS.md#c50-v2) 的乘积仍为代数恒等式，只有在 \(t_n\to0\) 时由 NA-4 和 \(\psi=o(t)\) 进一步推出 \(B=1/\lambda\)。

<a id="f39"></a>
## F39 · 增长步长的上界被当作速率下界

- **旧断言**：9/01 算法记录把 \(q\)-次正则 PPA 的 \(\lambda_k=O(k^s)\) 用于依赖 \(s\) 的加速率；特别 \(q=1/2,s=2\) 的历史第 (iii) 式预言 \(d_k=O(k^{-3/2})\)。这里审查的是**该量词版本**，不判断外部论文的勘误状态。
- **完整反例**：在 \(\mathbb R\) 取全域 \(F(x)=x|x|\)，它连续单调，故极大单调；\(S=\{0\}\)，\(r_F(x)=|x|^2\)，所以固定零目标有精确 \(d(x,S)=r_F(x)^{1/2}\)。取 \(\lambda_k=1\)，它属于 \(O(k^2)\)；任意正初值的完整 PPA 递推为 \(x_k=x_{k+1}+x_{k+1}^2\)。序列趋零且 \(1/x_{k+1}-1/x_k=1/(1+x_{k+1})\to1\)，从而 \(x_k\sim1/k\)，并非 \(O(k^{-3/2})\)。
- **回收范围**：现行 [C02](CLAIMS.md) 和 [C53](research/canonical/named_branch_local.md#nb-local) 使用已固定的步长和明确兼容，不调用此旧增长命题。把旧 \(O\) 改为 \(\Omega\) 或 \(\Theta\) 后仍须独立重审原定理的其他前提与速率，不能凭本反例宣布修正版成立。

<a id="f40"></a>
## F40 · 任意度量空间的 \(q>1\) MR 被说成必退化

- **旧断言与范围**：9/01 正则性记录把“two-variable \(q>1\) MR 只可能局部常值型”写进任意度量空间设置；从赋范空间线段细分得到的直觉不能无条件移植到任意输出度量。
- **全域反例**：任取 \(q>1\)，令 \(X=(\mathbb R,|\cdot|)\)，\(Y=(\mathbb R,|\cdot|^{1/q})\)，\(F:X\to Y\) 为恒等映射。雪花指数 \(1/q\in(0,1)\) 给合法度量，且对所有 \(x,y\) 有 \(d_X(x,F^{-1}(y))=|x-y|=d_Y(y,F(x))^q\)。这是非局部常值、系数 1 的全域 two-variable \(q\)-MR。
- **回收范围**：现行 [D04](research/foundations.md#d04) 的固定零目标真残差 EB 不是此处的 two-variable MR。若重提赋范/长度空间退化命题，须另立 inverse localization、值域与路径几何的精确假设及证明；本例只反驳旧任意度量版本。

<a id="f41"></a>
## F41 · 紧源新图直接充当极大单调子类成员

- **尝试与关键机制**：用 C132 的紧源 \(K\)、连续 \(U:K\to K\) 和新定义完整 \(F_{U,K}\) 保真记录轨道与真实逆纤维，然后把这张图直接当成三类比较中**极大单调子类的一员**，或把母空间完全限定为这样的紧图而仍要求极大单调子类非空。
- **断点**：这张图是紧的。非零 Hilbert 空间中，任何非空紧图或本身不单调，或可在有界图外加一个仍与全图单调的点；[C142](research/operator_space.md#os-compact-barrier) 给出不依赖 Minty 定理的统一加点证明。因此紧源图本身不能极大单调。它的完整近端自然输入域仅为 \(K\)，不能靠换一个“母空间”名称获得环境满输入覆盖。
- **保留与重启门**：C132 的紧逆纤维极小值和真 EB 对这张**新图**仍成立。若希望嵌入非紧或极大单调关系，需显式给出延拓、同一空间的类谓词与拓扑，并重审完整纤维、最小残差及证书；简单加图点可能改变它们。共同母空间仍可同时容纳紧图和非紧的极大单调图；本障碍不证明不存在任何可用的自然完整母空间，也不解决总体规模比较。


<a id="f42"></a>
## F42 · AGM 的共同快尾与线性真 EB 被拼成严格兼容

- **同一完整对象**：[C146](research/topics/examples/arithmetic_geometric_mean.md#agm-object) 的F=G⁻¹−I，完整近端输入域P，工作窗W_R=[0,R]²。闭半代数完整图、唯一近端、半阶全对反射、线性真EB及共同几何点尾均直接成立。
- **断点**：[C148 / AGM18–20](research/topics/examples/arithmetic_geometric_mean.md#agm-compatibility) 用同窗输入(c,δ),(c,0)迫使ω(δ)≥√(cδ)，轴上实际输出又迫使非减EB gauge ψ(h)≥h/√2；兼容比值至少√c/(2√2√δ)而发散。换安全常数无法产生κ<1。
- **保留与重启门**：[C147](research/topics/examples/arithmetic_geometric_mean.md#agm-selection) 的共同几何尾和坏极限选择保持成立，正初值Q二次却不跨坏轴统一。若改变量、提升、完整关系或工作窗，须重新核全纤维、真残差和同窗全部点对；本条不排除这些新对象，也不否定其它收敛证明。

<a id="f43"></a>
## F43 · 仅凭超线性 gauge 就不重标度地跨 Minty 坐标

- **被否定的接口**：同一 graph germ 的 |y−p|≤ψ(‖w‖)、ψ=o(id)，就推出某个有限 C 的 |y−p|≤Cψ(‖y+λw−p‖)。
- **完整见证**：[C159](research/canonical/gauge_dilation_boundary.md#gd-theorem) 固定 λ=1；完整紧图上真实残差 EB 取等，但 xₙ=tₙ−tₙ² 处 ψ(xₙ)=tₙ⁴，|J_Fxₙ|/ψ(xₙ)=tₙ⁻²→∞，任意缩小 germ 仍失败。
- **重启门**：保留正确的 ψ((2/λ)‖x−p‖)，或另证所需固定 dilation 控制。正点连续 gauge、邻域输入 coverage、原生 PPA 等额外要求须另核；本例不认证它们。

<a id="f44"></a>
## F44 · P16 的负起步索引公式被原样移植为共同尾

- **指定旧接口**：arXiv1412.2997v1 Theorems1–2及正式版 Theorems3.2–3.3 的打印 n₀=ceil log₂[(e^(Kd)−1)/(e^ℓ−1)] 没有夹到非负；小非零直径下 n₀→−∞。读取原页只认证打印事实，不认证该公式在全部初值上成立。
- **解析反例**：[QA-FIRST-ROUND](research/canonical/selection_quasi_arithmetic_boundary.md#qa-first-round) 取合规 f±(t)=e^(±t)、K=1、初值(d/2,−d/2)。实际 d₁=2log cosh(d/2)∼d²/4，原合法 n=1 的尾却是 o(d²)；优化式在任何固定超过其极限起步阈值的整数 n 同样与 dₙ∼4^(1−2ⁿ)d^(2ⁿ) 矛盾。只否定指定打印公式的小直径量词，不否定作者全部结果或宣称正式勘误。
- **已闭修补**：[C160](research/canonical/selection_quasi_arithmetic_boundary.md#qa-uniform-tail) 先固定共同K,D及ℓ<1/α，使用 N=max(0,ceil(...))；另独立证明共同超几何尾与同域Lipschitz选择界，处理首步和退化情形。固定正AGM窗的结论不移到坏轴，编码成完整PPA仍须另验。
<a id="f45"></a>
## F45 · 全部图值界被无条件换成同 gauge 真残差界

- **尝试/断点**：对完整图每个v∈F(u)都有d(u,S)≤ψ(‖v‖)，直接把范数换成r_F(u)=inf‖v‖。一般非减且原点连续的ψ在正点可右跳，Hilbert闭纤维也可不取到inf。
- **完整反例**：[C166 OP3–5](research/canonical/operator_profile_tools.md#op-nonattainment)固定强闭ℓ²图、完整S={0}、r(e0)=1不达及ψ(t)=0(t≤1),1(t>1)。全部图值界成立、真EB失败。
- **salvage/重启门**：总可得ψ(r+)，逐输出取到或该残差处右连续足够恢复同ψ；有限定义域的上端点另核。紧源C132已经有极小值取得，未被反例否定；不同的窗口桥C59身份保持。

<a id="f46"></a>
## F46 · 宽母空间的第一纲不能自动传到算法或共同尾子层

[C179](research/canonical/attouch_wets_fixed_input_thinness.md#aw-boundary)在有限维宽AW空间证明固定λ、固定输入的可解类第一纲；限制到已经要求该输入可解的算法层后，该事件成为整个子层。不可数实步长的并也不能由可数并法推出第一纲。

[C180](research/canonical/uniform_holder_thinness.md#uht-boundary)在精确FixS的一致映射空间证明全部正Hölder并类第一纲；但K=[−1,1]、S={0}、e_n=0(n≥1)的共同尾层只含T=0，Hölder类在它内就是全空间。重启须证明同一实际子层中的扰动保持，或给确切范畴转移；两个不同母空间的薄性不构成总体RLEB–LT–极大单调比较。

<a id="f47"></a>
## F47 · 满Minty输入与非空零集被当成无限维正反满纤维

- **指定失败接口**：将有限维C04的必要性只凭全图全尺度Hölder–RL、固定参数图极大、闭图和非空零集推广到无限维Hilbert；满近端输入并不是I±C分别满射。
- **完整反例**：[C183 / IF3–6](research/canonical/infinite_fiber_boundary.md#if-counterexample)对每组λ,L>0、0<γ<1给同预算ℓ²完整图、全部输入单值J、精确单点零集，但F(ae₁)=∅与F⁻¹(ae₁/λ)=∅。非扩张前提实际失败：两个指定输入的输出距离比为√2。
- **保留与重启门**：有限维C04与任意HilbertC03仍成立。增加同一C原范数下非扩张，C184可在任意Hilbert恢复全部纤维非空闭凸弱紧；球投影仍反驳无限维范数紧性。换图、等价范数或外部328的未验收Banach定理不能默补原对象门；轨道EB/兼容和总体比较另证。

<a id="f48"></a>
## F48 · 允许所选值的 EB 被误当成完整真残差 EB

- **尝试及断点**：从允许转移的 d(y,S)≤ψ(||v||)，仅加完整残差取到或 ψ 连续就替换为 ψ(r_F(y))。允许集合可能漏掉完整纤维的更小图值；C166 的全图值前件没有得到。
- **同对象反例**：[C185 边界](research/canonical/allowed_transition_local.md#at-boundaries)取 ℝ、λ=1、F(y)={y,3y}、S={0}，只允许 y=x/4,v=3x/4。ω(t)=t/2、ψ(s)=s/3、κ=1/4 给全域 coverage、逐步锚界、所选 EB、有限长和严格留域，但取到的完整 r_F(y)=|y| 在全部非零输出都使真 EB 失败。
- **可保留及重启门**：C185 的全部允许轨道结论仍成立。反向桥须控制全部完整纤维，或明给允许范数极小值／满足界的近极小允许序列并核 gauge 右连续。F45 的不达/右跳障碍处理全图值界，是另一个不能省略的门；两者不能互相替代。

<a id="f49"></a>
## F49 · GPPA 的核收敛 / 集合距离收敛被提升为物理点收敛

- **尝试与断点**：仅从 adaptive strong monotonicity、核输入 coverage 与 F⁻¹ 的 R-Lipschitz 性，读出原变量点收敛和有限长度。非单射核未控制纤维方向。
- **完整反例**：[C197](research/literature_refresh_2026_10_08.md#lr-gppa-physical) 的同一完整 F=v=(x₁,0)、η=ε=1 允许 x_k=(2⁻ᵏ,(−1)ᵏ)；全部假设成立，距离为2⁻ᵏ但每步范数≥2且有两个聚点。这不是 GPPA Theorem2 原结论的错误。
- **保留 / 重启门**：保留核坐标及到零集距离的结论；物理点或长度结论须再核核反演控制、纤维选择或原轨道步界。不能由 RLEB 的另一完整模型替外部 GPPA 添门。
- **本轮已核的正面门**：[C199](CLAIMS.md#c199) 在同一非单调完整自然子类构造合法核和一步不变量，直接输送物理点率及有限长度；因此此失败路线只限制无物理桥的推断，不排除全部GPPA重合。

<a id="f50"></a>
## F50 · 一般 Hölder 反射被直接作为保距 Kirszbraun 扩张参照

- **尝试与断点**：认为 C03 的 Hölder–RL 数据自动满足 Ciosmak 2026 保距扩张的参照条件。该条件 k=1 已要求参照1-Lipschitz。
- **完整反例**：[C198](research/literature_refresh_2026_10_08.md#lr-holder-reference) 是全 R²、同一完整 F 的全尺度 γ=1/2,L=λ=1 证书，但 C 在0与(1/100,0)上的输出距为1/10，参照门失败。
- **保留 / 重启门**：C03 的跨点影子构造保留；另选合格参照或增加结构条件后仍可尝试导入。输入门不同不证明全球先行性不存在，2024/2026相关结论须逐定理比较。[后续结构攻击](research/novelty/2026_10_09/structure_prior_art.md)已闭一条实际替代：Ciosmak2024取v≡0、K=Y退回Kirszbraun，在(p,τe_p)提升上直接给精确cross。原参照反例只排raw C，不能再用它隔离C03为新扩张原理。

<a id="f51"></a>
## F51 · 非 calm 或固定二次锚失败被当成任意 GPPA 核排除

- **尝试与断点**：仅核v=Id失败，或调用C193的SN17失败，就宣布所有非线性/非单射adaptive核都不能覆盖同一普通轨道。ASM约束的是〈Δf,Δv〉而非〈Δx,Δf〉；固定二次原坐标界不是任意kernel的必要条件。
- **完整反例**：[C199](CLAIMS.md#c199) 的F(t,y)={(-2y^(2/3),7y+n):n∈N_R+(y)}保留全部边界法锥，原图非单调、普通近端非calm且固定二次锚失败，但显式v=(-y_+^(2/3)/5,3y_+/10)、h=3/10满足全部T2门。一步不变量又把核率变成同一普通选择的物理点率与有限长度。
- **保留 / 重启门**：[C200](CLAIMS.md#c200) 通过完整双支all-pairs、核折叠和二阶分割才获得任意ASM核同轨道排除。保留另一支、正法向连通区间及同一物理更新是承重门；本ASM证明的无正则性配对单调缺口已由[C204](CLAIMS.md#c204)另闭；一般自然类全部数据及任意lift仍待核。尤其[C205–C207](CLAIMS.md#c205)已构造保零集子关系覆盖指定原尾，不能由完整图障碍推出收敛不可借GPPA证明。

<a id="f52"></a>
## F52 · NFB 的 weak 字样、强锚项或非零前向项被误作总区别

- **尝试与断点**：说NFB只弱收敛、只处理强单调图，或C≠0/有memory便不可能是普通PPA。有限维weak=strong；Theorem3.10(ii)已有物理R-linear，且ρ可负。算法同一必须检完整更新而非按项的名称猜测。
- **完整反例**：[C202](CLAIMS.md#c202) 的F=−Id、λ=3以μ=1/10,ρ=−11/10满足源强锚门并逐步完全相同；纯旋转以μ=1/4,ρ=−1/4也有正下降系数1/3。NFB专篇另有F=2Id,C=Id/2的metric吸收和F=Id,C=Id/10的memory补偿，完整普通PPA均精确相同。
- **保留 / 重启门**：同图全部纤维、初始化、memory不变量及全部source几何/步长门逐项核。只测试C=0不能证明全部拆分失败；[C201](CLAIMS.md#c201) 才给任意合格同空间拆分的原总图必要二次锚，[C203](CLAIMS.md#c203) 另核指定标准full-graph lift。不把此排除扩大成任意算法或任意lift无效。

<a id="f53"></a>
## F53 · 已有物理范数几何尾的有限长度被另作创新

- **尝试与断点**：只因外部作者未单列finite-length定理，就把同一已覆盖轨道的有限长度当独立新结论。
- **直接推导**：若||x_k−x*||≤Mq^k、0<q<1，则从k起的长度≤M(1+q)q^k/(1−q)。因此GPPA已能回代物理率的子类及NFB 3.10(ii)/4.10(ii)的物理点R-linear都直接蕴含有限长度，见[综合比较](research/comparisons/2026_08_gppa_nfb/COMPARISON.md#nfb-overlap)。
- **保留 / 重启门**：核坐标率/集合距离率没有这条物理点前件，C197反例仍有效。一般模Dini可给非几何点尾及可和步长；C10的1<a≤2点尾本身未必可和。创新和适用性须落在精确假设、完整原图、同一算法、Dini边界或解选择输出，并另核全球先行性。

<a id="f54"></a>
## F54 · 完整原图的框架障碍被提升为原轨道收敛不可导入

- **尝试与断点**：C200/C204排除同完整双支F的配对核，便断言其普通轨道的收敛无法由GPPA合法证明。完整图身份与证明可导入性是不同量词；原普通轨道可能始终只使用一支。
- **明确反向构造**：[C205](CLAIMS.md#c205)仅删cap负支，保原整零片和所有非负法向输入的完整普通J；简单v=(-2√y₊,0,y₊)、h1满足全图1-ASM、全warped coverage及逆像R-Lipschitz。η₀≤0原轨道有预先不变量和精确物理桥，T2确给同一原轨道的点率与有限长。负初值只需保留一个原负支前缀。
- **量词延伸及边界**：[C206/C207](research/comparisons/2026_08_gppa_nfb/sol61_branch_restriction.md)再给截断超线性正支的T2尾导入、a>1对数正支的T1加额外可和尾桥。它们改变完整图，未覆盖所有切向初值/全部算法，也不自动给精确尾阶或锐选择模；但足以否定对应无条件不可导入论断。保留同完整图障碍，承认这些具体导入；一般统一RL+真EB涵盖及全球先行性另核。

<a id="f55"></a>
## F55 · 只保留直接兼容便声称包含源全部 ASM 实例

- **尝试及断点**：把 ψ(B(t)/λ)<t 作为唯一新条件，便声称统一涵盖 GPPA T2。源 ASM 可有任意小 λε；直接分支漏掉合法源数据。
- **同对象反例**：F=εId、v=Id，a=λε>0，精确反射 ω=|1−a|t/(1+a)，真 EB ψ=s/ε。在 a=1/4 时直接因子 B(t)/(λ εt)=16/5>1，实际 GPPA 因子却为4/5。若用 ω=t，直接测试更需 a>1。
- **保留及修补**：[C209](CLAIMS.md#c209)保留 d₊²+s²≤C(d) 的残差平方，V=(1+a²)t² 给全部 a>0 严格能量收缩；源锚耗散另恢复 (1+a)⁻¹ 锐线性因子。[完整源映射](research/comparisons/2026_08_gppa_nfb/gppa_nonlinear_kernel_theorem.md#ngk-source-inclusion)和[Fraction反算](research/code/gppa_modulus/README.md)。此修补不自动包含源 T4 正则化。

<a id="f56"></a>
## F56 · 核 Dini 被无条件输送为逆 Hölder 物理有限长度

- **尝试及断点**：核 ∑sₖ<∞ 加连续逆核，便宣告 ∑||xₖ₊₁−xₖ||<∞；端点反演仅给物理 Cauchy。相邻逆模的和需要单独检查。
- **完整反例**：[C214](CLAIMS.md#c214)将完整 log 双支以 g(z)=exp(ic/|z|)z 拉回，核有限长、真实物理零距离与残差成立，物理点和连续回缩均存在，1<a<2 却有物理步∼c(a−1)/k。a=2 固定 c=π/(log4)² 仍发散；a>2 有限长。
- **保留及重启门**：[C210](CLAIMS.md#c210)的全端点逆模给点收敛；物理长度的充分包络门是 η∘B Dini 或实际变换步界可和，不称任意松模对个别轨道的必要条件。若只给允许相邻转移模，则点 Cauchy 也须可和步证书。强单调核的 Lipschitz 逆自动输送核长度，但 coverage/满射仍另核。

<a id="f57"></a>
## F57 · 固定图严格性被升级为任意改写后的不可导入性

- **尝试/机制**：以C204/C211的完整双支配对核障碍，或任意超二次物理Q阶，证明全部保零集改图与所有坐标表示都比源框架更大。
- **具体断点**：C205–C207已给保持零集和原尾的删支导入；[C215](research/canonical/gppa_reformulation_boundary.md#grb-linearization)又用预先有限E尾和与h=1/log(1/y)，把二维完整SF的全部正盆地近端共轭成J_K=(I,u/ν)，并核全部ASM/coverage/逆像门。原Q-ν与新Q-linear可以是同一盆地动态的不同坐标。
- **失败性质与排除范围**：已有见证的“任何允许改写均不导入”命题被反例否定；这不是新旧改写饱和类相等的证明，也不反驳尚未找到的存在性分离。C204/C211原完整图命题保留。
- **Salvage/重启门**：先冻结原物理输出、允许变换正则性、完整纤维、全初值及升维回代合同，再研究[C217](CLAIMS.md#c217)。H非Lipschitz，若要求双Lipschitz此反例不穿门；同变量同λ的全空间完整resolvent相等则强制原完整图相等。

<a id="f58"></a>
## F58 · 没有检索命中被升级为全球先行性证明

- **尝试/断点**：一次关键词检索未见同名定理，就排除所有较早同一或等价命题。有限索引、同义词、引用链和未公开工作都使该全称推断缺少证据。
- **已核反向信息**：[有界审查](research/audit/GPPA_PRIORITY_AUDIT_2026_10_09.md#gpa-scope)确认一般误差界、warped近端、标量可和留域与抽象有限长度已有一级文献接口；不据此宣布本库完整定理已被覆盖，也不宣称网络获取失败构成数学排除。
- **Salvage/重启门**：保留有明确位置与范围的Paper Fact，逐Claim比较完整前件和目标输出。C216更紧源印预算由同前件抵消推导，数学正确性、改进价值和全球新颖性分开。新颖性继续为C217的开放义务，不以长期资产中的“审查通过”标题代替先行性审核。

<a id="f59"></a>
## F59 · 改善一个印刷预算被推成所有先行分支中的最佳误差管

- **尝试/断点**：C216降低August源T4印刷残差预算，便称持续误差机制首创或所有重合类中最紧。输出/残差分支与固定正则化零点的物理分支不同，不能只比一条印式。
- **同对象实证**：已读2606.01536v2 §3 T3早给Id核物理管。完整F(x)=x−2、λ=1、ε=1/10、δ=1/100、ρ=t时C216给0.32，先行给0.31，该对象锐管221/1100。解析精确恒误差轨道见[稳定性审查](research/novelty/2026_10_09/stability_review.md)。
- **保留/重启门**：保留C216无逆核时的完整残差管；追加逆核门可用[C220](CLAIMS.md#c220)并在两窗均合法时取min。法锥单步取等不授予卷积稳态与原残差同时取等；全类渐近锐性仍未证。

<a id="f60"></a>
## F60 · 将已校准的临界螺旋发散加强到全部 twist 参数

- **尝试/断点**：从C214的a=2、c=π/(log4)²无限长，省去c校准，宣称全部非零c均无限长。这个加强没有考虑相邻角增量趋整圈时的离散共振。
- **精确反例与完整分类**：[C219](research/canonical/gppa_spiral_resonance.md#gsr-statement)保持同一完整GPPA对象，c=2π/(log4)²给共振平方可和步；一般有限长iff c(log4)²∈2πZ。原C214已校准版本没有被反驳。
- **保留/重启门**：连续螺旋弧长度、统一逆模包络与实际离散步分别判断。共振实际尾可和即使统一半阶复合Dini发散，后者只能作为充分包络，不能宣布每轨道必要。

<a id="f61"></a>
## F61 · 任意逼近最小预算被升级为达到最小预算且固定集不变

- **尝试/断点**：Goebel先行实现K为(1+η)-Lipschitz固定集，投影后Hölder预算(1+η)^γD^(1−γ)，便令η→0自动得到C04边界的精确最小预算。极限固定点集可以增加。
- **完整边界示例**：Q=[0,1]、Tη(x)=(1−η)x、0<η<1，各FixTη={0}，一致极限Id的固定集是整Q。这个例只击中“固定集自动保持”的推论，不证明不存在其它精确构造。
- **保留/重启门**：Goebel直接覆盖D<R的严格余量；D=R的达到性必须用[C04固定集正文](research/canonical/finite_fiber_classification.md#ff-object)或另一条独立完整证明。本轮宽泛存在首创已被先行限制，精确预算候选仍须追溯旧构造。

- **后续独立实现**：[C222](research/canonical/sharp_holder_lipschitz_realization.md#shlr-mix)已用平方距离混合与方差余量直接达到最小预算，包括边界；它不使用本失败的极限推论。数学达到性已闭，旧发表优先继续按实读文献核验。

<a id="f62"></a>
## F62 · 实际非 calm 或未给目标函数被当成所有旧下降理论的排除

- **尝试/断点**：C218排除有限almost-averaged整邻管，于是宣称C209或其SF例不能由任何旧Lyapunov/KL理论处理。不同抽象框架的前件没有这条蕴含。
- **完整反向桥**：[C221 TL1–11](research/canonical/gppa_tail_lyapunov_bridge.md#gtl-potential)由前验标量有限尾构造连续Caristi势；能量分支也进入。TL12–20保完整双支、原坐标和全部signed collar，γ≥ν/(2ν−1)的实际非calm SF合法满足ABS H1–H3+KL。
- **保留/重启门**：γ严格低于该阈值时TL21–24只排全部正collar固定H1/H2的C¹目标；不排lsc、换metric、其它抽象定理。首创候选必须比较完整RL/全union真EB的编译、物理政策与定量输出，不能以无目标或noncalm标签隔离。

<a id="f63"></a>
## F63 · 极大单调扩张被假定保持原零目标和真残差 EB

- **尝试/断点**：把C212局部pair单调图块扩成极大单调M，直接沿用原Z与原gauge调用旧Hölder次正则定理。图包含不保真实残差，也不保零点。
- **完整反例**：原图{(0,0),(1,1)}单调，原Z={0}，输出1有d(1,Z)=r_A(1)=1。取h(x)=0.5(x−1)_+²+(x−1)_+，M=∂h为极大单调且包含原图；M(1)=[0,1]，r_M(1)=0，zerM=(-∞,1]。任何零消失gauge的同原Z-EB在1失败。
- **保留/重启门**：[先行桥报告](research/novelty/2026_10_09/noncalm_coverage_followup.md)给2012源合法范围的dyadic有限长推论；同原目标的能量与scalar-rate推导不需上述错误转移。全局coverage/局部留域仍独立核。GPPA ASM扩张的唯一核零点与原selected物理残差桥另有精确证明，不能由本反例否定。


<a id="f64"></a>
## F64 · 用独立刷新直接去掉 C143 的共同固定点

- **尝试 / 关键机制**：将完整 C143 的核与公平刷新 bit 作乘积，企图同时保留原正幂失败、统一律率并去掉共同固定点。
- **具体断点 / fatal objection**：原基空间有多个不同 T-固定点 x₁,x₂。取 μ=(δ_(x₁,0)+δ_(x₂,1))/2、π=δ_x₁⊗β。保持 bit、第一坐标送到 x₁ 的计划达到第一边缘投影下界，故是给定完整边缘的输入 W₂ 最优计划；两基位移标签都为零，bit 也相同，原同步残差为零。但刷新后两坐标独立，μ 非不变。失败属于 exact-zero 前件被破坏，不是正幂必要性被证明，也不是原 OT 约束被删除。
- **排除范围 / salvage**：仅排该未修补乘积路线；核的快率与无共同固定点仍成立。多个基固定点的标签碰撞与守恒坐标相关性可复用为假零诊断。
- **已闭修补 / 重启门**：[C223](research/topics/random_markov/fixed_point_free_no_power.md#fpf-theorem) 删除全部中点，留下唯一基固定点 0，使完整位移标签单射，再刷新；正文自足证明精确零集、全部初律相对几何率及同一不变锚点全部正幂失败。它是新对象，不修改 C143/C144 的身份或继承 C143 的中点运输/一步收缩结论。


<a id="f65"></a>
## F65 · 把support边界等号或极小点自动结构当作驻点全局结论

- **尝试 / 致命门**：对非零局部极小点假定inactive阈值等号能产生稳定退化，或由1<p≤3/2局部极小点自动PD声称全部驻点非退化、任意初始化PPA到极小点。
- **真实反驳**：[C224证明](research/topics/sparse_recovery/automatic_regularity.md#sr-object)阈值等号时激活坐标使DeltaPhi=0.5||A_j||²t²−eta[(R^p+t^p)^(1/p)−R]<0；所以等号不能出现在非零局部极小点。另一方面[同模型明确驻点反例](research/topics/sparse_recovery/automatic_regularity.md#sr-uniform-steps)给正定Gram、p=3/2、H=diag(0,alpha)且非零三阶项的非极小驻点。
- **范围分离的新边界**：3/2仅是自动active-PD阈值。C228给strict comp的1<p<2，且Q=diag(1,2)、c=(1,1)、xbar=(1,0)对每个有限p>=2都是唯一global min，却有inactive阈值等号；[精确分解](research/topics/sparse_recovery/automatic_regularity.md#sr-wide-ranges)排除将strict comp也冠以3/2阈值。C225-v2的退化strictmin族覆盖全部有限p>3/2，不自动扩大C226步长/窗口或C227真实轨道量词。
- **salvage / 边界**：量词固定为非零局部极小点；算法保证固定经认证球内初值。零列给平坦极小ray的精确反例，原点需另算。没有证明非极小驻点的吸引basin，也没有证明全局或几乎处处收敛到极小点。


<a id="f66"></a>
## F66 · 将径向极小化曲线当作真实PPA不变曲线

- **尝试 / 关键机制**：在p=7/4二维退化严格极小例中，先径向消元获得h_*(t)=−3t²/32+O(t⁴)，再假定PPA每步落在此曲线，以 reduced 四次目标直接推真实轨道。
- **精确断点**：曲线上varphi_h=0使真实prox输入/输出的h相等，但t输入=t输出+(lambda/2)varphi_t>t输出>0；h_*'(t)<0使两端不能同时在曲线上。负t对称。inverse-prox输入临界h差为−39lambda R t⁴/4096+O(t⁶)，明确非零。见[非不变证书](research/topics/sparse_recovery/sharp_instance_dynamics.md#sd-critical-not-invariant)。失败是算法对象被换成标量消元迭代，并非慢尾本身错误。
- **Honest salvage / 已闭修补**：临界曲线仍给1/3指数的反向见证与 reduced 四次系数；C227真实二维方程先留域，再从不预设有界的w_k=h_k/t_k²得到affine渐近收缩，证明w_k→−3/32，随后才推真实k^(−1/2)尾及常数。径向轴单列，不扩张到全部上侧模型或任意初始化。

## F67：把四阶上侧族的matching1/3推广到全部上侧模型

- **错误候选**：从C225四次族和C227指定实例推所有p>3/2非零严格局部极小点都有真残差matching1/3。
- **完整反例**：[C229](research/topics/sparse_recovery/sextic_boundary.md#sx-proof)固定p3、invertibleA，取alpha=alpha0，消去径向变量后Phi差为Rt⁶/3+O(t⁸)，g=−2t²−2t⁴+O(t⁶)。全二维matching EB1/5成立，沿g的残差为sqrt(2)R|t|⁵(1+o(1))，任何q>1/5都失败，包括1/3。
- **范围修补**：原alpha>alpha0四次族与指定p7/4的1/3及真实PPA结论不变；C229不新增完整PPA声称。此外C230显示经典KL3/4确适用于指定四阶例，不能将完整fiber/精确轨道的额外核验包装为KL不可处理。


<a id="f68"></a>
## F68 · 同常数Holder完成自动保完整零集和原吸引动力

- **错误路线 / 机制**：由C04任意允许紧纤维的实现与HE-EXT同常数完成，假定可同时保留一个指定紧光滑零簇的整个完整近端吸引管且不增加零点。
- **精确断点**：[C231](research/canonical/topological_completion_balance.md#tcb-balance)给局部指数χ(M)，全域次线性总指数1。χ(M)≠1时额外零簇不可避免；吸引圆与吸引二球面是明确见证，显示实例恰加一个原点补偿。失败是完整零集/动力的兼容性，不是同常数延拓不存在或纤维实现错误。
- **Honest salvage / 重启条件**：允许额外零点并定位指数缺额；或冻结χ=1及精确常数后研究真正的充分性。普通回缩不能代替同调等价，野紧集推广另立义务。

<a id="f69"></a>
## F69 · Lefschetz forcing存在证书自动授予coincidence Picard求解收敛

- **错误路线**：在C05-v2 collar内，以Q_h(p)=T(p)+λh(T(p))迭代求解原F(x)包含h(x)，把存在证书直接当算法收敛证书。
- **解析反例**：λ1、F(x)=Mx、M>0、T(p)=p/(M+1)。对任意足够小δ>0，令h(y)为−(M+2)y在|y|≤δ上的连续截断，全部幅度≤(M+2)δ。forcing预算任意小仍可通过；但在|p|≤(M+1)δ内Q_h(p)=−p，非零初值严格二周期，而原包含在x0有解。取M10^4可使用现有C05-v2已验证collar，只需δ小于其forcing余量。
- **Honest salvage**：存在性保留；实际求解还需forcing正则/政策或独立认证求根器。usc/acyclic不自动提供可计算连续选择。有限网格/degree算法已有成熟先行，不能重新包装为新算法。


<a id="f70"></a>
## F70 · 无新增零点的全局完成自动带来全域近端收敛

- **尝试 / 机制**：在χ1情形由Hopf无零延拓得到完整零集不变，再把局部严格吸引自动升级为全部初值趋近该零集。
- **具体断点 / 反例身份**：[C234](research/canonical/zero_preserving_completion.md#zpc-rp2)的不可缩RP²具有χ1、保整个三次法向动力的全尺度Holder完成和完整真EB；但若任何这样的完成全域距离趋零，[C235](research/canonical/zero_preserving_completion.md#zpc-global)从ΠT^N构造球到RP²的回缩，矛盾H1(Z)=Z/2。每次次线性保零完成都被迫留下管外有界非收敛轨道和无固定点的紧不变极限集。
- **Honest salvage / 重启条件**：保零集完成的存在结论仍成立；要研究全域算法收敛，须另核全局动力合同。光滑无边界零簇在该严格管合同下只能单点；有边界/一般ENR和不同吸引合同是新问题。不能把非收敛极限集自动升级成周期或混沌。

<a id="f71"></a>
## F71 · 将指数缺额的绝对值当作一般新增零点个数

- **错误加强 / 依赖机制**：从C231的额外零簇总指数1−χ(M)，推断每个保整管完成至少增加|1−χ(M)|个不同零点。该推论隐含每个孤立零点指数只能为±1。
- **具体断点 / 反例**：[C236 SC6](research/canonical/sharp_completion_cost.md#scc-sharp)的A_k(re^(it),w)=(re^(ikt),w)只有一个零点，指数却可为任意非零整数k。连通管外的双柄曲面在R4有χ=−2；同一整管数据可恰新增一个指数3的孤立零点，故“至少三个一般零点”错误。构造允许有限新常数，不能用于否定一个另设原常数的量词。
- **Honest salvage / 锐修补**：要求全部新增点非退化时，每点指数±1，最少数量确为|1−χ|；不连通管外逐分量为Σ|δ_j|。一般孤立点的锐数量是#{j:δ_j≠0}。不把高指数模型称为非退化点、吸引子或一般全局算法的解；经典degree机制不授予发表优先。


<a id="f72"></a>
## F72 · 用普通有限点避零不可行搜索证伪原预算完成

- **尝试 / 断点**：在给定紧整管外，寻找一个被同L约束强迫 C(x)=x 的点，或寻找有限S无法同时逐点避零，便判定原预算保零失败。
- **排除证明**：[C238](research/canonical/completion_budget_gate.md#cbg-lens)给每个管外插值纤维正半径内球，归纳给任意有限S严格兼容且逐点避零的同预算全域延拓。普通有限点门永远不能承担这种反例。χ不兼容时全域仍必有新增零点，它们无需落在预先给定有限S。
- **保留 / 重启门**：[C240](research/canonical/completion_budget_gate.md#cbg-certificate)要求真实覆盖和大于h+Lhγ的统一位移余量，严格不同于逐点非零。多点约束、全域拓扑或健壮预算缺口仍可研究；连续的逐点可行中心也未自动满足新点之间的同L约束。

<a id="f73"></a>
## F73 · 单个对称矩阵偏置的协变谱公式被期待保零完成RP²

- **尝试 / 断点**：对原RP²整管加一个generic固定实对称矩阵B，在同时正交共轭协变的模板中调参，期望消除全部新增固定点。
- **明确障碍**：[C239](research/canonical/completion_budget_gate.md#cbg-symmetry)中B稳定子包含共轭符号群；其二维固定平面保留三个+1原固定点，而次线性总次数仅1，必须在管外补−2的平面次数。增大任意有限预算不能消除此障碍。
- **保留 / 重启门**：只能排上述模板；不排任意单参数公式，更未证明至少两个bias。SO3有向向量或两个非交换矩阵可避开此必要对称门，但充分性、预算、避零和管外动力另证。

<a id="f74"></a>
## F74 · 非Lipschitz原梯度或挑选内支冒充完整非Lipschitz近端

- **尝试与具体断点**：凸幂F(u)=sgn(u)√|u|的原梯度非Lipschitz，完整J却全域1-Lipschitz；改负号后完整J(0)出现±1的远端输出，零锚失败。仅取小内支偷换完整PPA，且该支在零附近Lipschitz。孤立目标与q>1、趋零锚步进一步强制零点calm：真EB和小量吸收给||T(w)−s||≤K2^q||w−s||^q。
- **排除范围与salvage**：[C246比较](发表成果整理/非Lipschitz近端例独立比较.md#example-comparison)保留凸幂为自然优化EB对照；C248是优化来源的真非Lipschitzprox，但奇点在±16而非零点，极限选择恒0。没有证明所有非凸优化都不能承担该角色；若寻自然非平凡优化零点非calm，须检查非孤立零集和所有完整输出。

<a id="f75"></a>
## F75 · 全对临界证书失效被误写为动力失效，或SPD固定点身份被误写为全选择吸收

- **尝试与断点**：有符号自由粒子c h(p)、Γp跨符号常数被漏掉√2，导致Γ1的全对直接兼容被误认为严格。实际最小临界比2/(1+Γ)，Γ1等于1；最近锚比1/(1+Γ)，实际Γ>0仍收敛。缩窗不能改变全对首项，但可改用已证明的锚定合同。
- **同对象SPD反例**：[C247](research/canonical/free_particle_rleb.md#fp-metric)固定原F=(-h(p),15p)、λ1，M=[[1,-1/2],[-1/2,1]]仍满输入覆盖且Fix=S，却从零输入有0及±(128/3969,4/3969)。取恒动量p1/900、每步位置增量1/30是完整合法发散轨道。失败是全部输出收敛本身，并非工具或仅常数未优化。
- **保留与重启门**：固定SPD必须先定义原算法、求全部根和真双残差；正交叉项实际Lipschitz化，正对角核实际收敛但全对直接阈值仍独立。任意变化M_k没有从这些固定核结果自动取得统一距离与长度合同。

<a id="f76"></a>
## F76 · 只凭模型自然和指定旧门失败推荐应用优势

- **具体断点**：凸集合距离Hamilton及相对速度误差版有独立经典能量有限长度证明；匹配幂动能镜像Hamilton有变换后能量路径；自由粒子V=0只承担机制。原梯度非Lip、某个经典定理不满足或算法率变化均不足以说明其收敛超出旧分析能力。
- **保留**：[应用筛选](发表成果整理/应用优势导向的候选筛选.md#candidate-axes)分开自然程度、有效性、示例作用和创新性。C246的完整闭式机制保留；C256强推荐已由C259短经典正面撤回；当前C260/C261的指定理论比较与非独占边界必须同时列出。

<a id="f77"></a>
## F77 · 退化Bregman核门失败被误写成旧线性机制不能分析

- **明确正面反证**：[C255](research/canonical/perspective_bregman_gppa.md#pbg-comparison)核内完整A=(pt,0)在窗内满足每个零锚的经典firm代数，直接给d₊≤d/√5、s≤d。核几何率加同一1/3逆核提升已经给物理有限长度；经典三点Fejér另给全部合法物理初值点收敛。
- **修正范围**：两篇具体Bregman有限长度定理的强凸核前件确实失败，物理原目标H1也失败；这些反例不能掩盖上述正面路径。LT Assumption1(c)点态零锚不是Assumption2(d)(i)全图前件。C255的锐prox1/2、极限两点1/3仍有效，撤回的是理论优势推荐。

<a id="f78"></a>
## F78 · 以极小输出或只有圆的零集替代完整幅值Hamilton

- **反例机制**：[C256 ACH11](research/canonical/amplitude_circle_hamilton.md#ach-three)的一个输入恰有三个完整输出，其中y₀不是辅助目标局部极小点。中心Clarke纤维另强制实际中心零点，不能删掉它后声称完整原S。全域coverage不自动意味着零输入吸收、全域留圆管或全域收敛。
- **修补**：取完整S，指定环域U，并解析排除全部中心/远输出，曲率界对每个完整驻点成立，再同窗认证真残差、最近锚和预算。其优势是完整选择量词；新全分支几何界另可支持能量证明，不能写成所有能量方法不可能。

<a id="f79"></a>
## F79 · 正阻尼圆管证书被扩成完整S吸收或全空间收敛

- **完整反例**：[C257](research/canonical/amplitude_circle_damping_threshold.md#damp-center)每个正Γ的中心零输入有整圈非零输出；Γ≥−2有精确全局二周期，Γ99也如此。Γ≤0连圆零输入都不吸收，因此没有任何Γ使完整S每个零输入都吸收。全域coverage与Fix身份不供应完整零纤维唯一性。
- **锐修补及未闭**：正Γ恰有统一小圆管全部输出证书，缩管距离因子锐1/(1+Γ)，此门已闭。充分显式R_Γ=O(Γ²)与Γ↓0中心出现上界Γ/√5+O(Γ²)间存在半径间隙；最大有限管不能从锐渐近系数直接取得。任意SPD/变核仍须另核。

<a id="f80"></a>
## F80 · 已推荐圆例被更短经典机械能正面接管

- **明确反审**：[C259](research/canonical/amplitude_classical_energy.md#eca-fixed99)不用ACH5，标量凸性与范数Bregman差给原C256同R10⁻⁴、全部驻点E₊≤.01E和有限长度；每个正Γ也有完整局部经典能量路径。保守tomography/矩阵缺陷的凸外函数差、flat-shell GPPA的标准ABS、四次game的同算法Bregman坐标桥另见[正面反审](发表成果整理/候选正面反审明细.md)。
- **修正**：撤回“经典方法不能分析”的强推荐，保留原数学、真实多支/锐参数与C261具体C¹二次下降障碍。不能把一个既有定理门失败当成所有经典证明不存在。

<a id="f81"></a>
## F81 · 非保守反馈或无SPD势场被误写成没有共同能量

- **真实边界**：[C260](research/canonical/orthogonal_feedback_rleb.md#ofr-comparison)固定η5无任意固定SPD位置势場，原机械能连续可局部增、全局隐式也有精确增能一步；该一步在认证管外。OF6–12新的全反馈几何仍可给共同E₊<.324E，任意切换全部根都有正面长度。
- **允许比较**：[C261-v2](research/canonical/smooth_kl_full_relation_obstruction.md#sko-h1-only)才排任意共同C¹单状态二次下降H1。它不排非光滑/记忆/非二次能量。自然cone是设计假设，真实公开系统逐项映射仍未完成。


<a id="f82"></a>
## F82 · 把可定义共同能量障碍扩大为整个非光滑KL理论排除

- **严格反审**：[C261-v3](research/canonical/smooth_kl_full_relation_obstruction.md#sko-nonsmooth)仅排具有强链式法则的locLip共同H1/H2，明确包括可定义类。[C262](research/canonical/artificial_kl_energy_bridge.md#akb-theorem)却有真实non-tame KL能量：dense微区间导数√d，limiting最小范数√d、H1α.9/H2β√1.1/H3全闭，同一完整算法可导入ABS。
- **修正**：禁止整个ABS、全部locLip KL或所有旧理论不可分析的叙事；人工能量依赖本轮完整距离/真EB，不能假称旧文现成处理模型。非光滑E=dS还表明H1-only的C¹障碍不能直接扩类。

<a id="f83"></a>
## F83 · union存在、局部系数或梯度正交被偷换成指定政策存在/完整吸收/被动性

- **实际断点**：union coverage只靠e0，原本不能背书每个指定非零K的根；e⊥g不蕴含e⊥h(p)，近圆正功率反例排被动力等同；局部距离系数√26/A<1却不能排零输入的远输出。
- **解析修补及范围**：[C260-v2 OF25–26](research/canonical/orthogonal_feedback_rleb.md#ofr-prescribed-modes)另给固定/连续有界模式Brouwer coverage，模式真残差≥原union真inf；不授任意不连续state-law。[C263](research/canonical/orthogonal_feedback_critical_gate.md#ofc-threshold)的完整远门A>26m真实必要，临界±5恰两额外根。设计型反Hermitian gradient mixer可采纳，现成被动/机械/光学算法等同不采纳，任意变化GPPA核需重证。

<a id="f84"></a>
## F84 · 次数匹配后直接归一化边界直线插值，并将方向成本当作 Hölder gap

- **尝试 / 关键机制**：在RP²内边界将法向g与锚点平移e0做归一化凸插值，期望以短collar接通次数相等的球值数据。
- **具体断点**：[EC23](research/canonical/rp2_explicit_completion.md#rec-failure)完整分类反向集合为q垂直q0、nu=(m0−m)/sqrt2的一条RP¹；直线插值在中点精确为零。缩小collar或有限随机点未遇零不能修复。
- **Honest salvage**：[C264](research/canonical/rp2_explicit_completion.md#rec-construction)加入同时垂直法向与锚点弦的旋转交换子，实际物理raw余量1/4，得到实际保零完成。指定宽1/8且两端迹为g/e0的方向成本至少8pi；它是该方案的下界，不是L*>L0。
- **重启门 / 可复用信息**：按EC24联合优化幅度与方向的真实位移差商；C265已给精确原L0，后续严格gap须针对全部同预算完成，不能只排这个collar。

<a id="f85"></a>
## F85 · 从普通global-min prox寻找解点非calm主例

- **普遍阻断**：[C267 OP2/3](research/canonical/optimization_proximal_limits.md#opl-argmin)对所有proper-lsc有global minimum的目标、全部argmin输出给step≤d和fixed-min点态calm常数2；非孤立S或非凸目标不逃出。
- **准确范围与重启门**：不排所有输入对nonLip，不排退化Bregman、额外动量输入或无统一正下界metric。必须区分S_min与完整critical零集。step≤d不等于firm，OP4给smooth反例。C268自然非单射核是合法逃出，却一步求解，不能作为强困难应用。

<a id="f86"></a>
## F86 · 用普通幂RLEB几何排除整个KL–ABS理论

- **一般正面反证**：[C266-v2](research/canonical/generic_power_kl_bridge.md#gpk-contract)对有限维任意非空闭S、同一完整前向关系的distance contraction、power step及正确trueEB-to-physicalstep桥构造共同人工KL能量，H1/H2/H3全闭；qγ≥1的准确充分范围公开。
- **修正**：只能比较具体先验合同/自然强链式共同能量及任务认证成本。人工能量依赖已经取得的新几何，不是旧论文原先解决应用；GPPA不能将kernelstep等同physicalstep，qγ<1/无λ下界/无限维都不由此判无桥。自然距离幂子区另有普通KL正面。

<a id="f87"></a>
## F87 · 向量化、Gram耦合或退化镜像被误写为经典方法空白

- **同算法正面**：[C269](research/canonical/vector_fenchel_classical.md#vfc-contraction)把正常误差重组为SPD之和，给所有λ/初值/驻点根全域有限长度；原f二次H1失败也不阻止该短证明。[C270](research/canonical/gram_regression_gppa.md#grg-classical)的守恒核列+firm恒等式+全域1/3逆模同样给全λ全初值完整正面，原二次目标局部ABS也通过。
- **保留与边界**：C270的原生矩阵kernel和实际未观测列读出有定量应用价值，指定旧强凸核合同确失效；fixed-zero仍calm、prox锐3/7未闭，不能包装强优势或原Hamilton替代。现成非势game的weightednormBR正面及follower-load的modifiedenergy另见[本轮筛选](发表成果整理/应用优势筛选_结构边界.md)。自然模型和某个旧门失败不足以宣称整个旧理论不能分析。

<a id="f88"></a>
## F88 · 跨轴模式的零动量伪根与强应用升格

- **真实断点**：[C271 AC2](research/canonical/affine_crosstalk_rleb.md#acr-fiber)的真实scalarΦ不能乘以√P后保留为全fiber身份；P0时乘后式可自动成立却遗漏a_n=g|g|，会虚构根和coverage。修为未除/未乘的h0连续方程，每fixedsignedgain全域唯一。δg与β|g|union相同，固定模式和跨符号不变量却不同。
- **经典正面与范围**：仿射rail的所有模式/完整根已由AC10原机械能给全域有限长度，强优势推荐不成立。共同C¹平方H1及强链式locLip H1/H2确失败，但来源是自由切向惯性；该例是已有正交反馈的仿射目标特例，不能另造强创新或设备叙事。零吸收失败只否定零合同，若要判所有Γ≤0不收敛，须AC12后的真实free/normal二周期；渐近coef1也不是有限窗自动有效。
- **度量攻击**：固定M正定、coverage和Fix=S仍可有完整zero3及真实漂移；不能只从选中零支或核固定点身份宣称物理all-output收敛。

<a id="f89"></a>
## F89 · 局部法向增长偷换为完整驻点排远，或法向正曲率偷换为核非扩张

- **完整零输入反例**：[C272](research/canonical/normal_growth_flat_kernel.md#ngf-boundaries)的f=u²/2−u⁴/2在|u|≤1/2满足local法向mu.5与零切向，却完整flatkernel m3/lambda1 zeroinput有0/±1三输出；localselected证书不能代替fullfiber。
- **同锚反射反例**：f=(2+sinz)u²/2全域normalpositive仍有合法反算输出给inner=2r^(m+1)−lambda r⁴/4<0（m>3或m3/lambda>8）；omegaId不成立。C272保留三角反射模及全域原始条件，自动证书不依赖该错误门。
- **重启条件**：局部模型另给全root无远根条件；anisotropic核另核与normaloperator的配对几何，不从两个SPD因子推出乘积positive。

<a id="f90"></a>
## F90 · 解点统一H1障碍被偷换为每轨道ABS障碍，或不同零数据对象被混用

- **真实区别**：[C273](research/canonical/native_gram_structural.md#native-gram-exponent)保留未平移native核与非zero原始数据，解点pointwise指数恰2/3；零数据C270的normal/tangent估计不能原样套，C273也不关闭C270的3/7上界。
- **量词反证**：C273在[c,0]的原f全邻域统一欧氏平方H1失败；每单轨道却[有eventual H1/H2](research/canonical/native_gram_structural.md#native-gram-eventual)，sliceclassic另给所有lambda/初值finite length。因此不能将uniformneighborhood失败写成整个ABS/经典PPA不能分析。
- **分层反证**：[C274](research/canonical/mixed_power_kernel_structural.md#mixed-power-rate)非zero切向sharp q−1与p2中心ordinarylinear属于同核不同层，不能把q−1泛化整个S。

<a id="f91"></a>
## F91 · 将完整驻点、核耦合或同数字速率直接计为新收敛原理

- **同算法正面恢复**：[C272 NG13–16](research/canonical/normal_growth_flat_kernel.md#ngf-classical-full)全C1全部驻点有共同平方距离KL能量，整个SPD子类精确普通PPA；[C273 NG29–33](research/canonical/native_gram_structural.md#native-gram-dual-ppa)全输入算法是普通对偶PPA，极限是Bregman投影；[C274 (29)–(34)](research/canonical/mixed_power_kernel_structural.md#mixed-power-reduction)耦合可部分对偶消元，整个SPD非零层旧增长理论给q−1上阶。非极小子问题根不自动破坏原目标或替代能量的ABS合同。
- **必须区分**：增长阶配对已有，不同算法阶相同却未必等价；已有PPA精确恢复不等于旧论文已经写出全部原坐标常数。经典通用1/3逆和Puiseux分数幂不自动给C273的同模型锐composite2/3，但未查到精确式也不证明重大首创。
- **保留与重启**：原始全根认证、锐复合几何和具体物理预算可以保留；需一般可迁移结构定理或自然任务的实际认证优势，不能用新术语/退化核/向量化代替。[发展审查](research/novelty/2026_10_13/README.md)下调贡献权重，不反驳C272–C274-v1数学身份。


## F92 · 非 Lipschitz 几何中照搬固定相对误差，或只用零吸收代替收敛

- **准确失败对象**：[C276 完整模型](research/topics/inexact_ppa/sharp_precision_frontier.md#isp-frontier) 的全部真实图政策，而非任选近端分支。反射指数 gamma<1，最佳真 EB 幂 p=1/gamma；任意固定正系数的欧氏相对缺陷/步长容差都会接受任意近 S 的恒距切向漂移。单条合法发散政策已否定“所有通过准则的输出均收敛”。
- **三条边界分开**：q<p 任意小帽失败；q=p 有严格系数；q>p 可縮帽。q≥p 时有限帽的精确收敛门 eta H_q(T)<1−b，零吸收仅需 eta H_q(T)<1；中间区域零点不逃逸仍有发散轨道。无帽则任意正幂/系数允许远端逃逸。
- **可行替代与限制**：[C275 停止余量](research/topics/inexact_ppa/real_graph_stopping.md#igs-theorem) 使用可计算的 Q(u)−E 与真实 EB 上界；共同图作用域、精确种子覆盖、帽与留域均须先核。幂次仅在明定模型有锐必要性，不能把 q≥p 推为一般 gamma p>1 的最小精度；其几何尺度为 q≥1/gamma。
- **经典正面**：模型精确轨道有 [Hölder 共轭](research/topics/inexact_ppa/sharp_precision_frontier.md#isp-object) 及直接短证明。旧指定常数失败不排除所有经典方法，也不能包装成自然难题被首次解决。

## F93 · 把 Hölder 次正则性当加强单调性，或把非单调非精确本身当新颖性

- **两个独立前件**：F=−Id 有精确线性真 EB 却反单调；F(x)=x³ 单调但无局部线性 EB。Hölder EB 描述距离与真实残差，不给图点内积条件；[Wang–Li–Ng 2023](research/LITERATURE.md#lit-inexact-precision) 的最大单调性是另一个明定前件，不由 Hölder 次正则推出。
- **已读先行正面**：Combettes–Pennanen 2004 与 Iusem–Pennanen–Svaiter 作者稿已有非单调非精确/相对误差；BLPS 2025 作者稿还给部分相同最终轨道的非对称度量表示。循环博弈的 [完整自然验证](research/candidates/inexact_cyclic_game_benchmark.md) 可被逆亚单调/直接收缩恢复，撤回独占优势。
- **保留贡献与读取边界**：真实图可计算停止证书及完整锐精度边界可保留为技术结果；国际精确优先、自然认证成本优势、真实内层复杂度仍开放。WLN 官方摘要只核目标/基本前件，未取得全文不得断言其误差规则、定理覆盖或遗漏。


## F94 · 把 LT 当独立于旧半单调的全新二次类，或按概念名字排优劣

- **精确旧类**：[Otero–Iusem2010作者稿](research/LITERATURE.md#lit-submonotonicity-routes)的−eta/2双平方缺陷与LT对同scaled图的−tau||a+b||²经eta=2tau/(1+2tau)一一换参；tau0另monotone。同点对类不否定局部极大性/coverage/算法定理的独立贡献，也不能跨图窗直接合并。
- **其他“submonotone”**：DG的一阶epsilon||dx||缺陷、Spingarn各版本strict hypo及全类极大性、cyclic的势积分与矩阵semimonotonicity控制不同信息。一般原变量模已有Rolewicz1999先行；“更广”不自动给完整PPA、零吸收或有限长度。
- **临界假排除**：任何图都可满足足够负的半单调参数，不能说非Lip例“不满足任何(mu,rho)”。可用排除必须含固定步长的非退化门、相同锚和源定理全部前件。
- **重启门**：围绕原模型可认证结构、同算法真实参数/精度收益和完整物理政策建立主张；不以线性换一般模的名称独占创新。

## F95 · 将反射与真实EB分别取最坏标量包络，误当无损或普遍最省

- **同算法反算**：F=diag(−1,1/100)、lambda3、完整S0；J=diag(−1/2,100/103)，最优L2、K100，直接门50、标量能量平方25000/10009均失败；cohypo锐rho1的同原PPA通过lambda>2rho及逆步耗散。模型为驻点resolvent，不能称globalargminprox。
- **任意一般模仍可失真**：[GU3](research/novelty/2026_10_14_submonotonicity/gauge_unification_review.md)的完整两支图全政策有限长；漂移支迫omega(t)≥2t^gamma，直支迫rho(q),g(q)≤q，q=t^gamma否定固定v=Id/同S的C250任意合法scalar组合。该候选只是已有SC14–SC15方向机制的短诊断，不升级新主贡献。
- **双范数也不自动修复**：D(||a||,||b||)+独立同锚/残差界仍可能把真实漂移三元组配上不可能的输出距离；必须保留法向/分支相关性。零距离收缩还可能伴完整零纤维漂移，物理零步与可和性门不可删。
- **准确salvage**：C249/C250为有效模块化充分条件；方向/矩阵、逆耗散、原函数条件可作其他认证入口。上述只比较明定原图/核/目标/步长，不排任意表示或整个RLEB理论。

<a id="f96"></a>
## F96 · 把线性能量阈值及旋转达等外推到全部参数

- **具体失效**：英文投稿对全部线性参数宣称旋转族能实现根式因子，并把根式阈值等号用作普遍必要性。旋转要求 \(\beta^2=\eta^2(1-\eta^2/4)\ge0\) 才能实现边界。若 \(\eta>2\)，在 \(L=\sqrt{1+2\eta^2}\) 已有半和兼容 \((1+L)/(2\eta)<1\)，全部允许选择仍收敛。
- **保留和重启门**：[C285-v1](CLAIMS.md#c285)补充按参数分段的完整锐门，高参数以非孤立零集的闭图二周期见证。旧 C253 保留其原充分结论。连续单值、全对和任意指定目标等受限类仍需分别核必要性；固定一维的自由闭目标范围现由 C445 独立关闭。
- **一维范围的明确修补**：[C445](CLAIMS.md#c445)在当前 \(L=\ell/\lambda\) 记号下从一维最近锚重新分类全部输出位置，得到准确 \(m^{(1)}\) 及三段 \(T_1\)，每段还有同一完整图的任意小真实二周期。二维能量三角在一维不可任意实现，原二维门对 \(L>1/2\) 确会过严；这属于维数附加约束，不是再给原自由二维门加一项。完整纤维和全选择不变窗已单独证明；一维又附凸性仍可改变门。
- **严格门与固定图的另一个边界**：[D1S1–D1S11](research/topics/dd2/dd1_recovery.md#dd1-strict-critical-gate)分别给临界非严格保证、完整旋转/闭图二周期及固定图越界成功。两条各自准确的单项常数也可能在不同方向达到，例如 \(\lambda=\ell=1,F=\operatorname{diag}(1,-3)\) 的最佳缺陷系数 \(3/4>T(1)\) 仍有真实因子 \(1/2\)。类门的失败不能等同于该固定图失败；重启受限类时需保同边的联合信息。

<a id="f97"></a>
## F97 · 从物理 GPPA 指数直接推出原值域覆盖

\(\lambda=1\)、\(v(x)=(x_1,0)\)、\(F_-(y)=(y_1,y_2^2)\) 给全域完整单值 \(T(x)=(x_1/2,0)\)，满足 C249 且物理指数 \(+1\)，原值域第二分量恒非负。改用 \(F_+(y)=y\) 得同完整 \(T\) 与输出残差证书，却覆盖全空间。核差在竖轴上为零。按 [C286-v1](CLAIMS.md#c286) 另核核差边界同伦与避零，可获得原值域余量。

<a id="f98"></a>
## F98 · 用有界轨道和几何距离率代替 Dini 长度条件

对任意给定非 Dini 凹模，[C287-v1](CLAIMS.md#c287) 在完整单值连续普通 PPA 上同时认证闭不变环带、几何距离收缩、实际输出真余量和直接兼容；全部管内非驻定轨道累角发散且聚点集是整圆。[C287-v2](CLAIMS.md#c287-v2) 进一步把同一个给定模提升为局部同尺度全对 RL 上界，但 RLEB 半和兼容仍使用显式较小内部模 \(\widehat\omega\le\omega\)，不能偷换成同一模全前件。若另有多项式有界可定义的允许图、零集、工作域及统一趋零步界，可从实际步长包络恢复可和性。任意 o-minimal 可定义性单独不够。

<a id="f98"></a>
## F98 · Lipschitz 影子迂回的位移界损失一个对数

对归一化 Hölder 映射先取斜率 \(k>1\) 的 Lipschitz 影子，再对影子用 Goebel 极小位移界，会同时支付 \(O(\sqrt{1-\gamma}\, k^{-\gamma/(1-\gamma)})\) 的逼近误差和 \(O(k-1)\) 的位移。该两项估计优化所得为 \(O((1-\gamma)\log(1/(1-\gamma)))\)。它是正确的中间上界。改用同一 Hölder 位移包络的精确同次缩放后，[C293–C294](research/canonical/holder_minimal_displacement.md)达到线性阶。因此用这条迂回路线寻找临界对数必要性的任务已关闭。影子估计仍可用于固定斜率逼近，并非近端结果的失败。

<a id="f99"></a>
## F99 · 无定量附加条件的梯度拓扑严格预算差

固定三维嵌入 \(K\)，猜测链接或旋度约束迫使最佳 Hölder–RL 常数严格超过 \(\operatorname{diam}(K)^{1-\gamma}\)。对 properly critical \(K\)，[C296](research/canonical/gradient_holder_budget.md#ghb-infimum) 通过保留 \(K\) 的平滑弱势和凸投影极限实现任意严格增量，从而否定此猜测。阈值未达到与下确界严格偏大是两个不同命题。后续若要求固定真实误差界、固定 Hessian 模或指定势垒高度，应建立新合同。

<a id="f100"></a>
## F100 · 同一环境维数中任意无内点紧连通集均为近端聚点集

连通和无内点不足。平面上圆加直径的补分量各缺至少一个边界部分。任何连续目标的有界全局精确 PPA，若非定常，则每条轨道线段的目标值严格高于其极限值，故轨道只在同一个补分量内且聚点集恰为该分量的完整边界。[C297](research/canonical/exact_proximal_limit_sets.md#epl-characterization) 证明这一门也充分。任意紧连通集仍可经一维提升实现。连续梯度流拓扑需归于 Fokin；当前增量是精确离散全局子问题及严格 RL 预算。

<a id="f101"></a>
## F101 · 直接导入 Bessaga 的同一 Lipschitz 膜完成固定 Banach 凸集

把 Bessaga 1994 Proposition 2.2 (i)–(iii) 逐字合用会遇到内在不一致：原文定义的任意两坐标膜在非零单坐标处没有局部紧性，证明写出的相邻三角膜除公共顶点外有局部紧性，二者不可能是同一个双 Lipschitz 类型。另有在有界膜上宣称任意正位移下界的文字异常。已核扫描原页。[C301](research/canonical/holder_minimal_displacement.md#hmd-fixed) 用凸投影或球径向截断完成可独立证明的两类。任意固定 Banach 凸集若取得小像的正最小位移 Lipschitz 自映射，可用同一标量平均步骤继续。

<a id="f102"></a>
## F102 · Firm 非扩张 + 法向距离收缩的曲固定流形候选

- **尝试了什么**：在紧 (C^2) 无边界流形 (S) 的管状邻域中，假设单值 (J) firmly nonexpansive、(Jp=p)（(p\in S)）且 (d(Jx,S)\le qd(x,S)), (q<1)，希望从曲率／切向投影估计推出轨道有限长和曲面上的新收敛机制。
- **具体断点**：FNE 与固定点立即给 Hilbert 空间恒等式
  [
  \|Jx-p\|^2+\|x-Jx\|^2\le d(x,S)^2.
  ]
  因而 (t_{k+1}\le qt_k) 时每步不超过 (t_k)，总长至多 (t_0/(1-q))；全部 (C^2) 管几何都不承重。更强的局部短弦攻击表明，管内 FNE 加固定集与法向收缩会把每条足够短的 (S) 弦固定下来，迫使第二基本形式为零；正维紧无边界曲固定流形因此在对象层面不可能。
- **独立审查与先行**：三席分别重构了 Fejér 恒等式、短弦/曲率障碍和凸集 salvage。Bërdëllima–Lauster–Luke (JFPA 24 (2022), Prop. 4(ii), Thm. 27/30) 已覆盖相同的 pointwise FNE 固定点 Fejér/收敛机制；显式 (q)-收缩只给初等几何级数推论。见 [FNE 反证审查](research/fne_falsification.md) 与 [独立短弦审查](research/audit/FNE_TUBULAR_INDEPENDENT_REVIEW_2026-11-15.md)。
- **淘汰范围与可回收结果**：淘汰“曲固定流形 + FNE + 已假设线性法向收缩”作为主要贡献。保留两个可复用 scope lemma：任意闭固定集上的 FNE+几何距离收缩给有限长；闭凸固定集上投影漂移满足 (|P_S(Jx)-P_Sx|\le(\sqrt q+q)d(x,S))。只有在从自然 PPA/GPPA 条件**推导**收缩、改用 almost-firm/曲率误差，或离开 Hilbert FNE 机制时才值得重启。

<a id="f103"></a>
## F103 · 传统次单调性与度量次正则性被误用来推出输出相对步长界

- **Attempt and break**：一条辅助路线尝试从传统次单调性与 metric subregularity 自动得到 \(d(y,S)\le\kappa d(x,S)\) 和 \(\|x-y\|\le B\,d(y,S)\)，再把两者解释成一个更弱的结构性质。前一条可以由某些 RLEB/EB 兼容门给出，后一条需要选中图值相对输出距离的上界；MSR 的方向是 \(d(y,S)\le K r_F(y)\)，并不提供 \(r_F(y)\le C d(y,S)\)。
- **Fatal counterexample**：\(F(y)=\operatorname{sgn}(y)|y|^\alpha\)、\(0<\alpha<1\)，是最大单调梯度且满足 \(d(y,\{0\})\le r_F(y)\)。精确 PPA \(x=y+\lambda F(y)\) 在小尺度有 \(d(y,S)/d(x,S)\to0\)，但 \(\|x-y\|/d(y,S)=\lambda y^{\alpha-1}\to\infty\)。因此原始 \(\text{传统条件}\Rightarrow\mathcal P\Rightarrow(A)+(B)\) 逻辑链被否定。
- **Salvage**：保留 C310 的反例作为辅助障碍；C312 已给出完整 full-graph/full-resolvent 满足 (A)+(B) 但脱离传统次单调性的严格扩张例。可研究的修正版 \(\mathcal P_{\rm TC}\) 另加共同最近锚、正扇区和 selected-fiber calmness；其直接代数确实推出 (A)+(B)，但旧前件不自动蕴含它。完整 MSR 同时脱离受 full-graph A⇒MSR 的量词障碍限制。证明与独立反例见 [C310/C310-v1](research/canonical/ppa_nonlinear_gauge_and_coupled_obstruction.md#c310-nogo) 与 [修正版](research/canonical/ppa_nonlinear_gauge_and_coupled_obstruction.md#ptc)。
- **Restart gate**：任何声称“弱于传统假设”的新性质必须明确是否含 selected residual 上界或 anchor persistence，并给出不满足传统 MSR/单调性但满足候选性质的原生算子；不能把 (A)+(B) 重新命名为 \(\mathcal P\)。

<a id="f104"></a>
## F104 · 从 full-graph RL 自动推出 KL/Lyapunov 下降桥

- **尝试与断点**：希望仅由完整图 RL 或 Cayley 反射模构造能量 \(E\)，得到 H11 正步长耗散和真实相对误差，从而绕过 MSR/B。
- **致命反例**：在 \(\mathbb R^2\) 取 90 度旋转 \(Q\)，\(F(u)=Q^\top u-u\)、\(\lambda=1\)。完整 resolvent 为 \(J_F=Q\)，完整图满足全局 \(\mathrm{RL}(1,1,\sqrt5)\)，但非零轨道是四周期。任何 \(E(Jx)+a\phi(\|Jx-x\|)\le E(x)\)（\(a>0,\phi(t)>0\)）在四周期求和都会矛盾。
- **可回收结论**：RL alone 不供应 Lyapunov/H11/H2；若同时已有 (A) 距离收缩和 (B) 输出相对步长界，则几何级数已经直接给有限长度，KL 不是必要机制。B 单独不足，A+B 才闭合旧证明。
- **重启条件**：必须寻找严格介于旧 RL+GMSR 与纯 RL 之间的自然性质，推出 A+B 或独立的能量望远镜条件；不能把条件式 transfer corollary 写成一般 RL 定理。

<a id="f105"></a>
## F105 · 将裸 GMSR 当作整窗相容的旧正则性

若 GMSR 允许任意非减模且只断言 \(d(y,S)\le\psi(r_F(y))\)，LMSR 已是其特例，故不存在同时满足 LMSR 与否定这类 GMSR 的见证。完整近端 \(F(y)=y^3\) 给出反向反例，即便保留最近零锚 RL，任意模 EB 也不推出 LMSR。严格弱化可针对旧 PPA 同尺度的真实残差 EB **及整窗兼容**，[C315](CLAIMS.md#c315) 给出精确蕴含与严格见证。C310 另表明要求从旧主定理继承原始输出相对 (B) 会失败。C315 的长度沿用 C09；C10 排除直接删除 Dini。

<a id="f106"></a>
## F106 · 从 A+B 直接升级完整残差或删除统一可和条件

选中的近端图值满足线性下界时，只能对纳入检验的图值取下确界。对 \(F(y)=\{y,y^3\}\) 只允许 \(y=x/2\)，A+B 成立，但遗漏的较小图值使线性真残差界失败。恢复该界可证明完整输入窗或短图值覆盖，精确余量见 [C318](research/canonical/ppa_ab_necessary_bounds.md#ab-residual)。

即使完整近端、距离严格几何衰减且每一步趋零，A+B 仍允许无限长度。固定可行的非 Dini 模可在全域单值完整近端上逐步饱和步长包络，因而删除 Dini 后的全类有限长度结论失败。单条轨道可用更紧的实际步长控制，或利用目标几何等结构。[锐预算与反例](research/canonical/ppa_ab_necessary_bounds.md#ab-length)

<a id="f107"></a>
## F107 · 窄 bump 的全对模障碍不能当作最近零锚模障碍

旧 C317 的严格例用两个相邻非零输入跨越窄 bump。这只强制完整图上的全对 RL 模非 Dini。原正式 P2 只量化实际步和其最近输入零锚。对窄 bump 本身，锚定反射至多 \(2|h(t)|+|2\phi(t)-t|=O(t^\alpha)\)，存在 Dini 锚定模，且功率真残差与之兼容。故旧严格例失败。可回收的全对障碍保留在 [原页](research/candidates/rleb_telescoping_strict_candidate.md)，修复采用切向高度本身非 Dini、法向实际收缩足够快的完整图，见 [C317-v2](research/canonical/ppa_two_step_and_directional_residual.md#td-common-contract)。

<a id="f108"></a>
## F108 · 单步标量信息不足以识别跨步相消

从最近零锚 RL、真残差 GMSR 与旧参数兼容移除 Dini 后，即使保留所有单步距离、步长、真残差与锚定反射范数，也无法统一判断点收敛。完整交替图和完整同向图这些标量完全相同，前者点收敛但平方步长和发散，后者点发散。任何控制正倍数一步平方耗散的有下界能量都无法覆盖前者；可用的附加信息是可拼接图值的方向和。[共同条件与证明](research/canonical/ppa_two_step_and_directional_residual.md#td-common-contract)

<a id="f109"></a>
## F109 · 用更精确的标量残差范数或固定零锚二次项替代原动力学

C322 的原 Cucker–Smale 场有两个合法输出，真残差范数相同，但一个由距离 \(t\) 的输入生成，另一个的输出距离严格超过 \(t\)。即使用覆盖实际图值的最紧原欧氏球，也无法给统一严格收缩。固定零锚的全图斜弱 Minty 在同一原场也失败，因为位置搬运给一阶于速度的负项，固定残差二次型只能给二阶量。可以保留位置图值的方向或直接用位置输运与速度耗散的原预算。[逐式失败机制](research/canonical/ppa_native_alignment_and_transverse_test.md#native-strict)

<a id="f110"></a>
## F110 · 只保留间隙的零残差切片和图上零值无法识别近端吸引

移位 Fitzpatrick 间隙能把弱单调与次正则写成同一原图对象的两种性质。若只保留图上零值及整个零残差切片，则丢掉近端耗散所需的方向信息。固定同一步长和非孤立零集的两个全域唯一、非势近端具有完全相同的零残差切片，却分别在一条法向上严格收缩和严格扩张。可回收的是两截面的正则转接。要推进 PPA，须利用双变量图间隙、全对方向或原生输运中确实改变近端弦的那项信息。[确切反例](research/canonical/graph_gap_monotonicity_regularity.md#gap-obstruction)

<a id="f111"></a>
## F111 · 将 C329 二次移位泛化为任意固定输出位移惩罚仍不接原 RL

原平方根三角 PPA 同时满足全对非线性 RL、最近零锚 RL、整窗真误差界兼容和完整覆盖。在其原零点要求 Fitzpatrick 型惩罚间隙为零，就已经迫使固定输出位移惩罚吃掉小实际弦的统一正二次下界。径向惩罚下同弦见证甚至变成负值。失败发生在从同一弦推得正则性增长的见证步骤，无关全局延拓。允许同一见证依赖输入差与反射差，得到可回收的定量桥，但标量宽度又会改变正则最佳幂。[反例与回收](research/topics/common_structure/nonlinear_rl_bridge.md#rl-shift-obstruction)

<a id="f112"></a>
## F112 · 把 LT 的距离收缩直接用于同一个欧氏球的自覆盖

G3 导入审查尝试沿用 Luke–Tam 正式 Theorem 2 的同球存在表述。完整线性图 \(F(a,b)=(-b/2,b)\)、\(\lambda=1\) 满足全部 Assumption 2，包含 \(\tau=1/16\) 的极大次单调、真误差界和严格参数门，但每个球内都有唯一根离开该球的初值。[C340](research/topics/common_structure/lt_ball_localization_obstruction.md#lt-ball-counterexample) 给有理数见证和全部前提验证。失败机制为零集切向输运；它不破坏实际轨道的点收敛，只破坏同半径球及同球极限的量词。可回收原图能量估计及距离率。重启时须独立区分较小初值域和较大工作域，并逐有限前缀证明留域，不能将改域后的结论冒充原印刷句。

<a id="f113"></a>
## F113 · 用每点非零残差替代有界输出窗的真正则识别

审查 C341 时，尝试删除其序列条件 \(r_F(y_j)\to0\Rightarrow d(y_j,S)\to0\)，仅保留每个非解输出的真残差为正。取 \(X=\mathbb R,\lambda=1,F(0)=\{0\}\)，\(F(y)=\{y-1\}\) 对 \(y>1\)，其余纤维为空；完整零集是 \(S=\{0\}\)。在 \(D=(1,2]\) 上完整根唯一且为 \(y=(x+1)/2\)。零补偿满足全部弦支付与可续覆盖，每个输出的残差均正；从 2 的原轨道却为 \(1+2^{-k}\to1\notin S\)。缺口就在真实输出图于 \((1,0)\) 处不闭，正残差没有有界窗上的统一分离。失败否定的是这个弱化前件，不否定 C341，也不说明认证域必须闭。可回收的机制是：补偿锚距本身只给有界性与步长趋零；目标识别仍须用真实残差的序列正则性，或另证能提供它的闭图及目标条件。[完整反例](research/topics/common_structure/compensated_anchor_convergence.md#ca-attacks)

<a id="f114"></a>
## F114 · 加权反射球的同纤维刚性尚未成为承重结构

从整条 Minty 射线的距离平方凹包络出发，加权平方给出 [C345](research/topics/common_structure/fiber_reflection_rigidity.md#fiber-rigidity)：在最优权重 \(a=\omega(t)/(t+\omega(t))\) 上，完整真残差下界压缩某个剪切点到最近输入零锚的余量，两个同纤维真实图值共享这一压缩。这是成立的显式关系。当前尝试的断点在其下游：一旦丢去剪切位置项，正好回到旧 \(\lambda r_F(y)\le(t+\omega(t))/2\)，随后仍靠旧整窗相容推出下降；两值方向差没有承担推导。因此它是阶段性关系，不能宣布找到共同结构。此处未否定关系本身，也未证明任何同纤维方法不可能；重启须让保留的方向或锚差信息决定原弦相容、耗散或可续性。固定图值凸化还会改变原算子和完整残差，不能作为无条件补救。

<a id="f115"></a>
## F115 · 任意周期的回返误差界仍来自既有补偿耗散

尝试以单处输入扰动的原 PPA 有限循环为共同结构：扰动趋零时，整条循环到同一个零锚的最大距离统一趋零，且模不依赖周期。独立重构得到 [C346](research/topics/common_structure/return_gap_and_loop_reduction.md#loop-reduction)：连续补偿锚距已经给出这个性质；原 RLEB 在原窗内平滑 Dini 步界后即可导入，但其参数兼容和一步下降仍先由旧半和界完成。因此这是旧证书的另一个后果，尚未恢复单调/次单调或提供新的共同下降机制。固定输出的回返缺口与完整真残差之间仍保留有价值的双侧转接，见同文 (8)–(10)；其下界使用全锚平方耗散，原最近输入零锚的一般反射模只给仍含 \(d(y,S)\) 的较弱式。失败是结构恢复与承重推导缺口，不是否定有限循环估计。若以后能由回返条件和独立几何假设恢复方向，且一般非线性 RL 不再通过旧下降后置导入，才值得重启该主线。


<a id="f116"></a>
## F116 · 从允许图的原 RLEB 推出完整纤维的额外方向限制

倾斜完整残差或低范数图值最小功看似能把单调的方向与正则的大小放在同一剖面中，但导入原允许 RLEB 时必须经过 [C347 的最大补全](research/topics/common_structure/residual_preserving_fiber_completion.md)。保留所有允许根、完整真残差、原误差模及全部兼容参数，仍可把每个实际输出纤维补成避开原残差开球的全部向量。于是低范数完整纤维的最小功可以等于 \(-L\|a\|\)，全部倾斜残差也同时退到 \((r_0-\|w\|)_+\)。因此任何高于这些值的无条件完整纤维方向下界都不能由原 (P1)–(P4) 得到。失败是从允许图到完整纤维的量词扩张，不是正则性或原 PPA 失效。若另有完整截断覆盖、全图方向前件或其他独立限制，应作为新合同重新验证；改为只测允许方向则避开该反驳，但仍须证明完整残差与所选方向的非冗余联系。


<a id="f117"></a>
## F117 · 固定原收缩强度仍未使倾斜纤维关系承担 RLEB 下降

[C348](research/topics/common_structure/tilted_fiber_equivalences.md#tilted-fiber-equivalences) 的同一条件在独立假设下分别恢复零锚单调和完整真线性误差界，并等价于两个不同右端的真实纤维距离比较。第一版允许自由缩小参数时，旧 \(q\le\kappa t,s\le H(t)\) 已能独立于完整真残差给出条件，因此不能据其裸存在性宣称共同机制。固定原 \(\kappa\) 的后续版本关闭了这一粗归约，但原 RLEB 的已有下逆关系仍给 \(q/\kappa\le a=L(\lambda r_F(y))\le u=L(s)\le t\)，直接推出 \(t^2\ge\kappa^{-2}q^2+(u^2-a^2)\)。候选只用系数 \((1-\theta)(1-\kappa^2)/2<1\) 的同一余项，因而完整倾斜距离仍可被绕开。失败是一般非线性导入中恢复关系未承重，不是两等价或收敛推论错误。可回收两个真实距离的定量桥；重启须让此桥在原允许图、完整残差和一般模的同一推导里产生旧下逆不能预先给出的关系。


<a id="f118"></a>
## F118 · 两项匹配的两种恢复仍共用一个旧扩张水平

[C349](research/topics/common_structure/matching_certificate_reduction.md#matching-reduction) 的两条同参数等价为真，原一般 RLEB 和多值切向上界也有完整证明。但在原 RLEB 行及两条恢复的整类中，恒有 \(h\le b\)。将候选替换为更强的 \(M\wedge(h\le b)\)，删掉全部新反射越界图值，三类测试的真假与原收敛保证完全不变。两恢复进一步都化为 \(t\ge4q\)，即 \(\sigma_{\min}(I+\lambda F)\ge4\)：固定图值幅度把这一旧水平读成单调，固定方向余弦把它读成真误差界。SRG 平移及圆/射线截面已提供其几何操作。新完整纤维下端/切向上端关系确在扩展区承重，但该区域不被原一般行及两恢复使用。失败是新增机制与所需主链分离，不是排序定理或两等价错误；不能只以两等价、额外覆盖或两分支共享长度证明宣布完成。


<a id="f119"></a>
## F119 · 跨边方向费用已接到完整残差，却仍可由点收敛证明舍去

[C350](research/topics/common_structure/incoming_residual_reflection.md#incoming-loss) 将最优加权反射恒等精确接到前、后两个完整残差：原弦使用值与下一完整残差的平方差、剪切点到最近输入零锚的偏差，同时由前一残差预算支付。这比只报告后继残差不增有独立定量内容，且无需允许图包含近极小图值。但在投稿原严格相容下，残差迭代 \(r_{k+1}\le(H\circ\psi)(r_k)/\lambda\) 与原 Dini 预算已经只用该条件的范数后果给点收敛。新增方向项可从这一纯点收敛证明中删去；两个等号标定本身也不足以证明独立新结构。失败在尚未证明结构恢复关系的额外内容承担所需主链，不在精确恒等、完整纤维量词或原初值恢复。重启可以针对这一已证跨边关系的非形式性进一步研究；不得把原数据本来另有旧收敛证明这一事实单独当成任何新结构都不可能的理由。

<a id="f120"></a>
## F120 · 把原锚点 RL 与误差界的重新组织当成统一结构

C351 尝试消去原 RLEB 中两套模的存在量词，把它写成跨位置反射—残差相容。其恢复定理在 A 中固定残差与距离的精确等式，在 B 中固定反射幅度的精确等式，分别读出另一侧的不等式。完整条件与存在一组相容的原 RLEB 模等价，原 PPA 收敛继续使用距离收缩和可和预算。旧验收据两个恢复和原一般模导入宣布任务完成。

作者明确判定这类研究为本次任务失败。原因是主要贡献仍在原锚点 RL 加误差界的理论内部：整理、消元、匹配尺度和局部等价没有解释一般单调性与正则性为什么是同一结构的表现。固定一侧的精确幅度后恢复另一侧，也不能据此宣称找到了所求本质。这里撤回任务完成和结构发现成功的裁决，数学命题仍按各自证明范围保存。

今后从同一套原前提出发，换锚、换模、换量词、加包络或跨位置配对，再以两种精确匹配的恢复和收敛后果交付，均按此失败处理。取包络、广义逆等工具本身仍可使用，决定成败的是它们所证明的主要关系。接续工作应从各自独立定义的单调、次单调和正则性寻找共同结构，再用它容纳原 RLEB。仅补更多例子、锐界或等价命题不能重启这条路线。[现行任务](research/topics/common_structure/GPT_PRO_PROMPT.md)

<a id="f121"></a>
## F121 · 以非零局部度或连续选根作为一般 RLEB 的承重条件

尝试由近端剪切的局部非零度或连续选根提供原根的无限续接。失败在从原 RLEB 导入该条件。[C354](CLAIMS.md#c354) 在同一套尖锐非线性反射和完整残差模下保留全空间覆盖，却让近端输入映射的局部度取遍整数。从零线任一点附近连续选根会给角映射一个连续右逆，在度为零或绝对值大于一时不可能。构造中的任意原根选择仍可点收敛。若再研究拓扑机制，须允许无定向、非连续的原根覆盖，或把所需的拓扑前提限制在额外定义的组合上。

<a id="f122"></a>
## F122 · 从精确的一步剪切长度推导统一的跨步法向动力学

考虑从同一组真正非线性 RLEB 模、完整纤维真残差和每条原弦的全部实剪切长度，导出归一化连续原步的方向约束。[C355](CLAIMS.md#c355) 保持全部这些数据、原根覆盖及原步点收敛，却在任意小的正半径上实现任意闭图非空值球面两步关系。跨步方向的自由度来自交替使用两个正交的法向块。原空间收敛与归一化方向收敛可以分离。若要用跨步方向证明共同结构，须由另外的原图信息或明确限定的恢复类提供所需联系。

<a id="f123"></a>
## F123 · 将原步长的根覆盖沿仿射剪切参数延拓

尝试从原图的参数族 \(I+\eta F\) 取含指定 \(\lambda\) 的参数区间，用连续变形识别原根和正则性。[C356](CLAIMS.md#c356) 保持原非线性 RLEB 和全根覆盖，但 \(\lambda\) 在同一原算子的完整覆盖谱中孤立。同一构造也失去弱于全域满射的零邻域覆盖。失败点在于原步的可解性可以与邻近步长的可解性完全分离；若使用参数族作为纯观测，可以在不要求区间根覆盖的条件下重新检验。

<a id="f124"></a>
## F124 · 用保目标距离的完整原动力共轭恢复两类欧氏性质

以固定步长原 PPA 的完整共轭类替代原欧氏图几何。失败在两个精确恢复。[C357](CLAIMS.md#c357) 的解析共轭保范数、固定零点且一阶切于恒等，并保持完整残差和全部剪切长度，但改变两点单调性；另一组原非线性 RLEB 保目标距离共轭保持全部轨道的距离记录和共同参数，却改变真误差界的最佳幂。重启至少要让候选或其附加条件区分被共轭改变的跨点方向和原弦度量。双 Lipschitz 共轭仍保指定幂正则性，不应从第二个反例排除。


<a id="f125"></a>
## F125 · 让一般原 RLEB 保证正的欧氏输入误差搬运代价

尝试以欧氏总输入误差度量沿目标集移动的隔离性，并让原 RLEB 保留这项隔离。[C358](CLAIMS.md#c358) 在非空零管内保留完整唯一原根和尖锐非线性原模，却允许用总欧氏扰动任意小的有限路径在两个指定零点之间移动。可和误差甚至能反复搬运而破坏点收敛。其原因是一次阶 \(h\) 的法向输入扰动在后续精确步骤中累计产生阶 \(h^\gamma\) 的切向增量。原一般模仍给可和尾尺度的扰动稳定性，幂例正好分离该尺度与欧氏尺度。重启可以用带方向和尺度的扰动探针，仍须证明两个独立恢复。这里的振荡只否定受扰轨道的相应保证。


<a id="f126"></a>
## F126 · 凸化图值与全部原路径仍漏掉完整真残差

尝试用支撑函数、Fitzpatrick 型上确界或原路径的线性统计恢复完整真误差界。[C359](CLAIMS.md#c359) 保持逐点完整纤维的闭凸包，并保持每个原初值、任意有限步数和无限步的原路径闭凸包。新增的切向内点不改变任一支持量，却提高了真残差的消失阶，使可取的误差界幂严格变小。两图满足同一真正非线性原 RLEB 并覆盖所有原根。若条件与侧条件均只读取相同的凸化数据，恢复在指定幂上失败。可以继续研究带凸值侧条件或使用非线性图值观测的路线，其原一般 RLEB 导入需另证。

<a id="f127"></a>
## F127 · 用原连续流的趋稳或梯度表示作为原 PPA 的必经机制

考虑先从原向量场提取连续变分结构，再以其平衡趋稳解释原近端收敛。[C360](CLAIMS.md#c360) 在同一尖锐非线性反射轮廓、完整真残差、原法向离散递推和全域唯一原根下实现不同的原连续系统。一个系统在每个零点的任意邻域内含整条非平凡周期，另一个沿零平面无界。完整原 PPA 仍点收敛。失败的具体步骤是从近端输入法向范数的离散扩张推到原场的径向工作严格为正，实际径向工作为零，而离散扩张来自原旋转图值的平方项。原场的局部欧氏积分因子也被圆柱上的功一形式排除。更一般的紧流因子构造显示，禁止规定连续回返的假设须单独验明其适用类。真实离散 Lyapunov 函数与直接在原图弦上利用旋转阻尼的路线仍可研究。[证明](research/topics/common_structure/rleb_discrete_damping_and_flow_obstruction.md#rleb-discrete-damping)

<a id="f128"></a>
## F128 · 把全点平坦梯度抵消作为一般共同条件

C361 的 \(M_L\) 要求同一个有限 Lipschitz 梯度在 \(S\) 上为零，并抵消 \(D\) 中选取的原图值。这直接给 \(r_F(y)\le\|v_y\|\le Ld(y,S)\)。原 C242 在每条非驻定趋零轨道上却有 \(r_F/d\to\infty\)，因此即使反馈依赖初值也不能覆盖整条轨道。在单值开集上，该抵消条件还迫使 \(F=-\nabla h\)，纯旋转在此范围不可实现。原旋转检验选的 \(h=0\) 仅满足反馈修正图弱单调，并未满足全点抵消。

此外，C361 原式 (9) 在一般闭零集上被切向剪切 \(F(a,b)=(b,0)\) 否定，最近输出零锚的平方距离下界不能替代输入到整个零集的距离下界。单点目标或 \(1-2\lambda(\beta+L)\ge0\) 下有明确修正版。这些估计只使用反馈修正给出的普通弱单调后果，尚未利用全点插值兼容。失败限定于当前抵消定义和所述一般零集一步公式，不排除反馈可实现关系作为更广的研究对象。[必要限制、反证和修正证明](research/topics/common_structure/gradient_feedback_interpolation.md#feedback-review)

<a id="f129"></a>
## F129 · 用同一严格共轭代价导入全部原 RLEB

C363 将真实原弦的 \(-\Phi^*(L\|x-y\|)\) 与一般模插值边放进同一闭链。当完整真残差与预算满足 \(\lambda Lc>1\)，证明会强制原步长有几何上界。完整 Dini 原 RLEB 允许唯一原轨道的真实位移为 \(k^{-2}\) 级，[C364](CLAIMS.md#c364) 在同图上同时核对精确反射与完整真误差界。这个障碍与另选反馈模无关，也不能换根逃开。直接去掉严格参数也失败，临界原轨道甚至可在有界环带无限绕行。[C367](CLAIMS.md#c367) 进一步保留 Dini 和全域凸接触及唯一原根，临界仍发散。[C368](CLAIMS.md#c368) 给出固定模在临界及更低参数时的精确积分门。可回收 C363 的非 Dini 子类及真原步证明。后续代价需要容许原 RLEB 中可和而非几何的真实位移。 [详细证明](research/topics/common_structure/gradient_feedback_proximal_cycles.md#feedback-original-limits)

<a id="f130"></a>
## F130 · 把凸梯度闭链直接作为原 PPA 的全局极小化选根

若以同一凸势在相邻原输出处加载相应原输入，凸闭链要求相邻原弦内积非负。即便任意标量能量加固定欧氏二次项作全局极小化，交换两个竞争点也给同一限制。[C365](CLAIMS.md#c365) 的完整唯一根图每个非解初值前两弦内积严格为负，同时满足尖锐幂次的原 Dini RLEB，不能换根或放宽梯度模修补。只要求平坦势沿原弦下降也不能保留二次成本，因为原 C242 的步长平方已经超出任何平坦 \(C^1\) 势的尺度。可回收非二次共轭代价用于认证原步，见 C363。 [详细证明](research/topics/common_structure/gradient_feedback_proximal_cycles.md#feedback-original-variational-obstruction)


<a id="f131"></a>
## F131 · 把共同下降势的存在直接当成两个原性质的恢复

C366 的几何部分在逐点任意缩小原值后保持不变，真实残差可随之任意变小，因而完整误差界仍须另给。即使二次模和完整线性正则均成立，变量旋转族也可在零点任意邻域失去全部有限弱单调常数。[C369](CLAIMS.md#c369) 说明这两个缺口分别来自图值尺度自由与跨位置比较不足。C370 给出线性类的精确恢复，所得是某个等价内积下单调；正规性才使它与原欧氏单调一致。C371 在完整图增益归一化下恢复同势增长与误差界。二者是限定恢复，尚无一般原 RLEB 导入。另，要求全部分数弦时会排除大步长可稳定的 \(-aI\)，单靠改模不能修复。[正文](research/topics/common_structure/gradient_feedback_recovery.md#feedback-recovery)

<a id="f132"></a>
## F132 · 强弱补偿首轮初试的三个具体断点

[技术初试正文](research/topics/common_structure/compensation_trials.md)保留所得公式及重试条件，不把以下断点扩成方法禁令。

- **测试变换直接当原步稳定。** T=−I、F=−I 的变换方向严格正，并由完整纤维推出线性误差界，但 λ=1/2 的原 PPA 是 xᵏ⁺¹=2xᵏ。失败在变换测试与原端点储能尚无兼容；并非方向到误差界的推导错误。C373 的实际端点为可用重试接口。
- **未惩罚全图 gap 直接认证非单调原步。** F(y)=−by、b>0 时，Γ_F(x,0)=sup_z(−bxz+bz²)=∞，即使 λb>2 原步收敛。失败在全图上确界不有限；C376 的凸原/逆三项分解仍成立。可重试有限尺度或带可控接触亏损的量。
- **相邻全对 RL 只读残差上包络。** 实际跨步关系给 λ‖2vₖ₊₁−vₖ‖≤ω(λ‖vₖ‖)。对 L>0、0<γ<1 的 ω(s)=Lsᵞ，读出的半和上包络在零附近大于当前值，不能独自证明衰减。失败只在这一标量化，不否定保留交叉内积的动态乘子。仅有锚式 RL 时还不能调用该相邻全对关系；完整残差不能冒充选中 vₖ。


第二批的[定向凸化试验](research/topics/common_structure/compensation_methods_2.md#schur-compensation)补核同一类原步断点：F(z,w)=(z,−w)加eP_(N⊥)在e≥1时可单调化，原λ=1/2步仍在w方向乘2发散。激发单调性的变换不保原PPA，后续必须用实际端点支付凸化代价。另，C377的全对RL包络比较在仅零锚RL时缺少比较任意试验图点的一行；这是当前未闭导入义务，未判整个插值方向失败。非孤立强EB仍剪切漂移的诊断继承F128，不重复制造新反例Claim。


<a id="f133"></a>
## F133 · 平面图默认保留全部六边或正 reach 自动给反向空球

[平面圆与两锚几何](research/topics/common_structure/euclidean_two_anchor_geometry.md) §C383 的三维正交反例使五条指定边的平面还原无法同时保持第六条边。C384 的实心圆盘具有全域唯一投影，外部最近向量反向延伸的空球却不可能存在。平面逐步最优值、指定目标的几何属性、以及跨步可实现性须分别核对。

<a id="f134"></a>
## F134 · 用整段径向区间替换两锚会加入虚拟点

尝试把两锚与输出圆替成同一射线上的半径区间 \([t,t+D]\)，再要求整段与扩张圆盘分离。[C389](research/topics/common_structure/planar_segment_separation.md#planar-segment-limit) 的 \(x=(1,0),y=0,p_1=(9/5,0),p_2=(-1/10,0)\) 是两个正确最近锚的平面构形，真实距离从 \(4/5\) 降至 \(1/10\)，但替代线段包含 \(x\)，其最短距离为零。任何严格递增长度尺度 \(H\) 都无法满足分离条件。

全部投影图加这条边反演给完整闭原图、全输入根覆盖和同一零集，完整误差界常数 \(1/10\)、线性反射常数 \(7/2\)，原半和相容率可取 \(1/4\)。因此失败发生在真实可行构形被放大成整段的位置，原 RLEB 合同自身成立。保留资产是 C389 的有效充分收敛定理、二维垂足表达及非线性原例。若保留两圆的实际可行弧或改用可验证的选根子关系，可重新尝试导入。该反例只排除全部原允许边导入，未排除存在性选根版本。

<a id="f135"></a>
## F135 · 平方距离下降与任意幂型正则不足以排除切向漂移

[C391](research/topics/common_structure/two_circle_power_invariant.md#radical-axis-ppa) 的二维连续原图有唯一全域近端根。对每个 \(p\ge2\)，平方距离下降恰为步长平方，完整残差与零集距离的 \(p\) 次幂同阶。法向距离以 \(v_k=v_{k+1}+v_{k+1}^{2p-1}/2\) 下降，切向位移 \(v_{k+1}^p\) 仍不可和并同向积累至无界。失败位置是从平方可和转到实际位移可和。\(p<2\) 的可积条件在同一类上给正面有限长度，也可以另行使用控制切向抵消的信息。

<a id="f136"></a>
## F136 · 最近零锚的方向亏损为零仍可切向漂移

[C393](research/topics/common_structure/angle_residual_exponent_balance.md#planar-two-fixed-zero-convergence) 把 F135 反例的竖直分量加倍，令真实输入最近锚与选中图值的方向内积恰为零。此时坏角度满足任意正幂衰减，仍有同向且不可和的切向累积。这个例子排除了仅靠加强最近锚方向幂和平方下降来推出一般非孤立集的点收敛，保留了 C392 的锐平方下降与 C393 的两种点收敛条件。

<a id="f137"></a>
## F137 · DD1 竞赛题严格下降遗漏正距离假设

- **原声明与断点**：当前竞赛稿对非空闭集、最近点和两项不等式直接断言在严格参数门下 \(YP_2<XP_1\)，未排 \(X\in S\)。取 \(S=\{0\},X=Y=P_1=P_2=0\)，两前提在全部 \(\sigma\ge0,\rho>0\) 下成立，但结论为 \(0<0\)。这是旧题面全量词版本的反例。
- **可回收内容与修补义务**：正距离版本须显式加入 \(XP_1>0\) 或 \(X\notin S\)，再保留既有分段锐门与边界构形；算子收缩不等式 \(d(y,S)\le\kappa d(x,S)\) 本身不受影响。报告本次问题并不静默改写旧题面。另须区分两项有效上界与 C285 三项全参数精确因子；见 [DD1 先例核查 §6](research/novelty/DD1_PRIOR_ART_2026-11-20.md#dd1-scope)。

<a id="f138"></a>
## F138 · 一般 A 严格下降与线性误差界不足以控制点或弧长

- **精确断点**：即使在 \(d(x^{k+1},S)\le A(d(x^k,S))\)、\(A<t\)、最近锚缺陷和线性真误差界之外已另证距离趋零，仍不保证步长的可和性或零集切向运动受控。一般非单调 \(A<t\) 单独也不能保证距离趋零，其门另见 F147。
- **完整反例**：[C400 的两个反例](research/topics/dd2/core.md#dd2-trajectory) 分别给出实际达到反向能量预算却无限长的平面旋转，以及闭仿射零线旁的三维连续完整单值近端。后者 \(D(t)/t^2<T(1)\) 且真线性误差界取等，法向距离趋零，切坐标按调和级数趋于无穷。
- **有界失败也成立**：[C447-B](research/topics/dd2/core.md#dd2-bounded-linear-trajectory)把切向位置取为 \(v_0+\sin\log t_k-\sin\log t_0\)，其中 \(t_k=(t_0^{-2}+k)^{-1/2}\)，完整图仍连续单值、线性真误差界取等、\(\rho_k=s_k=t_{k+1}\to0\)。点列有界而强聚点为零线上的非退化闭区间；仅加有界和渐近正则不能修复。
- **可回收条件**：在 C400 已证 \(s\le b_Lt\) 的合同内，可和的非减比较迭代给有限长度，或用 C401/C419 的同一步积分势；另加全锚可和误差及距离趋零也能直接给强 Cauchy。固定单点目标加距离趋零，或已证唯一强聚点加范数预紧，有自己的定位机制，见 [S04.03](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-point-convergence-acceptance)。仅要求始终在受检距离窗内仍允许切向逃逸或有界往复。
- **真实目标的外推边界**：[C432](research/canonical/optimization_proximal_limits.md#opl-gauge-length) 证明，在以全局极小集为目标的真实全局极小近端类，Moreau 能量单独支付每步平方位移。它排除保留 \(q>1/2\) 真误差界的 C424 发散轨道，也限制 \(w=o(t^{2m})\) 时抽象最坏链在一个距离壳内的持续时间。原算子结论的反例量词保留。

- **速率侧的同类误推**：[S04.08 的 NR1–NR2](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-nonlinear-rate-acceptance)核同一 \(A=t/(1+t)\)、匹配 \(\Phi\) 与 \(\psi(r)=r\) 同时容纳调和旋转和 \(F=I\) 的几何轨道。失败发生在把类级的目标比例当成固定图的实际速率；多项式 \(O\) 上界也不排除几何率。保留原曲线认证，另以实际递推、根率或下界判慢；加入这类实际信息时才可证明实际轨道非 R 线性。

<a id="f139"></a>
## F139 · 最近锚的松弛能量不能直接给全锚 Fejér 或最后残差率

最近锚下只得到更新到目标集的距离估计。投影到两点集会增加到另一固定锚的距离。即使有界、所有聚点属于闭零集，也可用完整连续算子在非孤立零集旁绕圈。正的逐步松弛间隙若衰减过快，也可使距离停在正值。由平方和推得的是最优前缀残差及平均估计。最后一步可能有任意稀疏尖峰。准确假设及反例见[松弛边界](research/topics/dd2/relaxation.md#dd2-adaptive-examples)。

[C447-A 的原算子补证](research/topics/dd2/relaxation.md#dd2-bounded-circular-ppa)取 \(F(u,v)=(f(v+v^3)-f(v),v^3)\)、\(f(v)=c(\cos\log|v|,\sin\log|v|)\)。差分连续延零，完整近端为同胚，\(\Phi=0\)、全域半阶真误差界、平方步可和及 \(s_k=\rho_k\to0\) 都成立，强聚点却是半径 \(c>0\) 的整圆。\(c<1\) 还可用严格正锚下界；原前件依然只在最近输入锚上，不能升级到每个固定锚。半阶长度积分发散说明本例未通过长度定理的前件，所得失败机制不反驳已核全锚或长度结论。

<a id="f140"></a>
## F140 · 约化目标闭性、局部真误差界与一点恢复各有独立障碍

即使原图连续且完整影子唯一，原零集的投影仍可非闭。原窗内的误差界可以因远核 lift 降低约化真残差而失效。有界恢复加闭图只给正确零纤维上的聚点，一般仍需唯一性。锚定 Lipschitz 恢复可以给强点收敛，同时核方向的相邻差仍不可和。可回收的三项条件分别是目标闭性或投影识别，近解 lift 及候选窗，对连续两次影子的二点估计或可和点界。[完整证明和反例](research/topics/dd2/pppa_recovery.md#dd2-pppa-recovery)

<a id="f141"></a>
## F141 · CP／DR 的覆盖、复合误差界与点锚恢复各自不足

完整分量预解式与复合真误差界可以和 \(13/5\) 的实际 DR 放大因子共存，因此仍需实际步耗散。即便 Theorem 5.1 的全图点锚恢复、真 Hölder 界和约化有限长度都成立，完整影子的相邻位移仍可能按 \(1/k\) 发散。临界例的 \(\theta=2/3\) 与全锚桥的严格门衔接。[实际分裂边界](research/topics/dd2/splitting.md#dd2-splitting-anchored-threshold)

<a id="f142"></a>
## F142 · 普通欧氏可和误差和线性相对误差门不足以稳定 DD2 长度

受扰真图输入的完整幂次非单调 PPA 可在任意小零管内发生搬运，即使 \(\sum\|e_k\|<\infty\) 及 \(\|e_k\|/s_k\to0\) 也可能无点极限。孤立零点例可点收敛而无限长。可回收的充分条件是误差被长度势支付、可认证的真图相对残差门或指定衰减的累计误差尾。[受扰实例与严格阈值](research/topics/dd2/inexact.md#dd2-inexact-absolute)

<a id="f143"></a>
## F143 · 低 \(L\) 闭凸链的法锥符号缺口

- **尝试**：把低 \(L<1/2\) 步长支的固定图锚链从一维闭零集推广到任意闭凸零集，试图用相邻点的法锥正交性排除可和链。
- **断点**：对一般闭凸集，外法向 \(x-p\in N_S(p)\) 与同一或不同锚处的其他外法向的内积可以为负。即使限制到尖的相对法锥，任取相对内部方向也没有所需统一正性。例如在由 \((1,0),(-1,1)\) 生成的锥中，内方向 \((1,1/2)\) 与生成元 \((-1,1)\) 的内积为 \(-1/2\)。
- **可回收结果**：一维离散锚链、局部孤立零集的无限长度例和仿射零集的单步障碍见 [C411](CLAIMS.md#c411)。[C413](CLAIMS.md#c413) 使用相对法锥单位截面凸包的最小范数点选择统一正向，解决了有限维闭凸集上的收敛锚和可和链障碍。锚不收敛的链仍待分类。

<a id="f144"></a>
## F144 · 把正缺陷的正部 D 公式当作精确包络

- **尝试**：对有符号锚定条件 `<x-y,y-p> >= Phi(t)` 统一设置 D=[-Phi]_+，并继续使用旧的 B=(t+sqrt(t²+4D))/2 和能量 t²+2D-s²。
- **失败点**：平方展开实际给 E=t²-2Phi，三角约束给 s²-t s+Phi<=0。Phi>0 时下根不再是 0，正部替换丢掉正角度造成的步长和能量约束。t=1、Phi=1/4、eta(s)=s 时真实可行步长只有 s=1/2、最大输出 a=1/2，而正部公式返回 1/sqrt(2)。这是候选“任意符号 Phi 的精确最优性”的严格反例，不是否定 Phi<=0 的旧定理。
- **可回收成果**：修订定理 T1s/C414 保留 E_Phi、I_Phi 和输出可行集；不连续 gauge 用 sup，连续 gauge 才能写 max。固定算子、凸目标和轨道级必要性另行审查。
- **独立遗漏**：原两项候选式即使在负缺陷区也可能漏掉输出三角截断。取 \(t=1,\Phi=-2,\eta(s)=4s\)，不截断给 \(4\sqrt{5/17}>2\)，实际最大为 \(2\)。见 [§2 修订](research/audit/FINAL_PROTOCOL_S1_S3_2026-11-21.md)。

<a id="f145"></a>
## F145 · 以同锚三角不等式误判一般闭集幂次分区

- **S06.10 的固定分支假设不该藏进一般函数定理**：旧WT分支证明只按纯幂的最终活动区推进，直接转授任意D/ψ缺一环；[GT8](research/topics/dd2/functional_power_recovery.md#general-monotone-defect-exact-tail)的单调D=t²[4/9+sin log(1/t)/9]、ψ=ρ/4、原φ=t/2，在每个小窗及同一真实轨道都无限换支。它不反驳准确W。可回收并已重构的修复是同时保两帽，证明H*=min{B²−t²+µ²,2D}非减，再配对两条µ递推支付真实步；无需分支稳定性。C472只取连续非减D/严格可逆ψ，未处理任意signed或非单调原域；在坏窗谈最大值仍须保外帽B，原φ不能改成算出的µ。

- **S06.09 的图值和取等层不能省略**：[FX1–FX2](research/topics/dd2/power_rates.md#power-complete-fibers)穷尽投影底图在S的全部原纤维、正链输出唯一值和其余空值；只写一条选定边不证明真ρ，但此完整核验确实排除了额外短前像。反过来F在初链点为空也不排除完整J覆盖，原方程评价F(y)。复读旧低L严格步帽时澄清“能量等号”：由s=t+b,D=sb确有锚距b的能量等号，换成真实集合距a则余量b²−a²>0；锚Cauchy/步帽等号也成立。输入锚到输出距b不能换成输出真距a。回收的L1–L6构形及C469各支达到性保留，无须改命题身份；固定凸S/单点/连续单值等更强达到性须重新证明。

- **S06.08 的最优速度不能只看指数或一步因子**：[C469–C471](research/topics/dd2/power_rates.md)固定原纯幂数据后，从同图逐步实现和准确W尾比较得到全部时刻最坏距离/点/长度界。只凭几何一步取等，或每步换图，原先不能证明实际轨道锐性；本次相邻候选锚平方距比较、完整投影底图和全部真纤维关闭这条缺口。把几何R底数直接当点Q比仍错误：强幂好临界τ<1/2的最佳点limsup比为τ/(1−2τ)，共同点Q门τ<1/3；τ≥1/2无有限共同系数，但不是已给单图无穷比。q1的完整连续周期剪切有无限次点误差上升，尽管保DD1目标与有限长。正确回收是距离、点与实际尾分别用各自Q/R合同；q>1非临界点Q来自真实步递推及e/s→1，不能由距离Q直接换名。低半阶W∞只由真实链证明失败，不由积分形式发散反判固定图；更紧额外φ、指定凸S与连续单值子类仍须重核最优性。

- **S06.07 的必要性不能删量词或目标结构**：[C468/SN1–SN10](research/canonical/dd2_power_defect_finite_length.md#dd2-power-necessary-subclasses)固定同一R⁴、仿射零集及连续单值/完整近端同胚类后，pq>2是“∀有限M>0可分别缩窗认证预设下降”的准确门；有限长再需q>1/2。若删∀M而改为固定M，WR1的临界严格好侧已经给共同保证；CK8另给实际校准的临界固定好图，径向精确模和D1S11也说明统一类必要性不能反判固定图。新[C467](CLAIMS.md#c467)排除“只有多值或空纤维才有强幂失败”，但单点q>1在任意p>0下可用真正s≤t+a和B_D→0得到全选择有限长，所以C467的反向不能搬到固定单点目标。断点分别是交换量词、丢掉同边方向信息和误用单点三角。重试应先固定结构类、原目标、系数先后顺序、完整纤维与位置窗；本项不另认定仿射类线性最佳系数或未来最优率。

- **S06.06 的纯幂门不能替代原函数**：[WR1–WR10](research/canonical/dd2_power_defect_finite_length.md#dd2-power-condition-weakening)把pq>2放宽到准确临界常数，并保M=0任何p；pq<2,M>0的反向现在另有[C466/AF1–AF7](research/canonical/dd2_power_defect_finite_length.md#dd2-affine-subcritical-cycle)的闭仿射零线、处处非空完整F、全选择小窗有界不收敛，另有实际二周期，不需要非凸S或空原值。它不满足严格φ，不可反称完整DD2失败。反过来只用D/t^(2/q)的极限还会丢失可积余量：C424的目标先行子类可有D/t^(2m)→1/2仍全类有限长，也有相同主阶的实际无限长。断点分别是把严格幂门当唯一充分路线、把函数压成临界常数，以及把统一类反向变成固定图反判。重试须保目标、可比余量、准确原纤维和局部预算；并非任意w都可套C424。

- **S06.05 的常数与目标端点不能混用**：[CK1–CK10](research/canonical/dd2_power_defect_finite_length.md#dd2-critical-power-constants)固定p=2/q后，单纯降距的锐系数是c²/2、T(K/λ)、c²，依q<1、=1、>1分别使用；低半阶仍无统一有限长度门。q>1取M=c²不是准确尺度预算等号，忽略−ct^(1+1/q)会错误判不增。若真正预设φγ=t−γt^(2/q−1)，小窗门为M+γ<c²/2；预设q>1的κt则M<c²κ^(2/q)，两者的极限系数等号都在每个小正尺度失败。线性Σ_L的固定目标预算等号却有效。失败来自丢掉下一阶或把“存在某条下降曲线”改成“指定曲线已保证”；实际完整旋转与单向添边分别给反证。单向目标坏图可全轨两步终止，所以它不反驳点收敛；持续二周期/旋转另核。每M精确缺陷与给定K最佳也不能互相代替，窗外全域同胚不意味着局部幂模全域有效。C430原一般signed/原域身份不变。

- **尝试**：在输出条件 a<=h s 下使用 s<=t+a，推出 q>1 任意缺陷都局部几何收缩，或在 q=1、h<1/2 时宣称任意闭集都有纯输出门。
- **失败点**：DD2 允许输入、输出最近锚不同，一般不能写 \(s\le t+a\)。只保留平方能量的后续证明又遗漏 \(s(s-t)\le D\)。对于 \(q>1\)，当 \(u=\lambda K^{-1/q}t^{1/q}>2t\) 时，后一个约束决定阻止 \(a\ge t\) 的临界缺陷 \(u(u-t)\)；仅用能量会误留出一半的最佳常数作为未决区间。
- **可回收成果**：[C415](CLAIMS.md#c415) 保留横向格点链的不下降轨道。[C416](CLAIMS.md#c416) 用共线两锚及完整图二周期关闭 \(q>1\) 的临界常数和 \(M=0\) 问题。\(q=1\) 回到 C285/C400 两段门，\(q\le1/2\) 的完整图无限长度例仍独立有效。指定闭凸目标、连续单值近端等受限类需分别研究；其中固定闭仿射零线的次临界及q>1临界坏侧已有新[C466](CLAIMS.md#c466)的完整反向，但不转授其他指定目标或唯一连续近端。

**凸性不能自动修复同锚误用。** [C426](CLAIMS.md#c426) 用凸线段和固定射线实现全部自由三标量，仍允许 \(s>t+a\)。把原有限两锚构形直接填成线段可能破坏输出最近点，但把第二锚改放到输出朝输入锚的一侧就能保持同一标量。故“凸四点多限制”不足以推出“自由凸单边最优值下降”。[C427](CLAIMS.md#c427) 识别真正产生改进的仿射法切正交条件，其额外平方代价为 \(2t(s-t-a)_+\)。共同轨道与指定目标的障碍继续独立研究。

- **S06.01 的幂指数机制不能跨域代入**：[PM1–PM12](research/canonical/dd2_power_defect_finite_length.md#dd2-power-regime-mechanisms)把非降边的\(u=ct^{1/q}\)与所有边的χΣ下界分开；χΣ∼t不代表q>1的实步为t阶，原C399凹势幂外推到q>1还会小于任何趋S轨道必有的初距总长。正缺陷临界好侧存在同一完整图的真实线性链，排除“q>1全好侧都超线性”；预设κ先经共同幂预算认证，图级实比r不能改称自由统一目标。不能由q≠1的零端常数直接代替q=1的线性门，归一临界常数须用各自c(q)。原target反演的w≥t护栏不能省，φ=0尤其会揭穿无护栏max简写。失败分别来自下界与实际量、定理指数域、图级与数据级、两个极限的混用；不改动原C399/C416身份或声称新的最优率。

<a id="f146"></a>
## F146 · 非单调残差模的上包络被当成原模及完整整窗的精确反演

- **尝试与断点**：由 \(r_F(y)\le s/\lambda\) 直接代入原 \(\psi(s/\lambda)\) 缺少点对次序；改取前缀上确界虽安全，却可能加入未达到的边界值。\(t=1,\Phi=1/4\)、\(\psi(r)=r\) 对 \(r<1/2\) 而 \(\psi(1/2)=0\) 时，几何强制 \(a=s=1/2\)，原模无合法残差，上确界闭合却允许它。
- **第二个量词障碍**：即使保留真残差变量得到单边精确域，正 \(\Phi\) 仍限制实现该残差所需的其他前像。\(\Phi=3t^2/16\)、\(\psi=r/3\) 但 \(\psi(1/100)=1/2\) 在 \(\lambda=R=1\) 时使单边可达 \(1/2\)，完整全窗最优却为 \(1/4\)。这不是空类，\(F=3I\) 达到后者。
- **回收与重启条件**：[C417](CLAIMS.md#c417) 用原残差联合域与超水平端点给精确单边判定；非正 \(\Phi\) 可用正交辅助前像保留完整覆盖。一般正下界的整窗反演必须另核所有附加入边。[完整证明](research/canonical/dd2_function_hypotheses.md#fh-positive-fibers)。

**后续裁决：不能笼统声称前缀化总会增大自由单边的最优值。** 在原联合域非空时，C421 的残差圆弧支配每个前缀几何点，故 [C422](CLAIMS.md#c422) 证明两者的上确界完全相同；原模的缺失取等值仍可能被前缀补成假最大点。真正改动完整图全部输出的误差界时，正下界尖峰例的最优值则从 \(1/4\) 增到 \(1/2\)。失败位置是混淆数值上确界、逐边可行性、取等与整窗前件，重新尝试必须先指定其中哪一个对象。

**广义逆的后续边界。** [C429](CLAIMS.md#c429) 证明精确前缀也不损失原残差两条标量约束的最小位移下确界，但可补入未达到的首端。闭／开跳跃原模在同一个逆数值下给实际最优值 1 与 0，故精确反演要记录端点归属；直接把非单调原模放进物理位移逆，还会把真实 \(s=1/2\) 的边误判为必须 \(s\ge1\)。一般已核直接模的广义逆本来就非减，不必先以单调化替换它。

<a id="f147"></a>
## F147 · 将严格下降、闭图或固定图包络视为统一标量趋零判据

- **断点**：不连续 \(A<t\) 允许右邻近正距离上的目标值仍高于该距离。完整闭图和全域覆盖不排除沿零集切向逃逸；三维构造同时保持 C400 逐尺度预算及真线性误差界，却有实际 \(t_k\downarrow1\)。
- **反向误用**：全部标量递推趋零的必要条件也不是固定图的必要条件。另一闭图的精确逐尺度包络违反右侧条件，但其所有真实轨道至多使用一次特殊边，此后几何收敛并有限长。半径投影丢掉可续接信息。
- **回收与重启条件**：[C418](CLAIMS.md#c418) 给标量类的准确右侧判据及非减主曲线的额外左侧条件。若改用实际图紧性，须核合法对强收敛子列、允许图闭与限点仍在工作窗。[两个完整反例](research/canonical/dd2_function_hypotheses.md#fh-positive-limit)。[S04.01 复核](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-strict-distance-acceptance)明确正极限例的完整输出残差与实际步长同时趋 1，位置窗为整个空间；因此该证据也阻止仅凭严格距离下降提升为渐近正则或真残差趋零。

**有界边界补证（C446）。** [BC1–BC5](research/topics/dd2/scalar_iteration.md#dd2-bounded-closure-boundaries)用同一个一维完整闭图给两种严格下降设置。A 只删两条允许极限边；B 保完整近端而将两条极限边的输入移出认证开窗。两者都覆盖且全部选择留域，并有有界实际轨道 \((-1)^k(1+2^{-k})\)、距离趋 1。A 缺允许图闭性；B 虽图闭，但轨道闭包不在认证窗。这是两种具体删项失败机制，不是闭性或紧性对每个成功固定图的必要性。

**证书的闭包不能替代图的闭性。** [C428](CLAIMS.md#c428) 在有理／无理尺度取 \(\Phi=\pm t^2/8\)，用连续底图加一条无理尺度的孤立边保持完整图闭和真实残差，同时让该边仅满足负下界。将 \(\Phi\) 自动换成邻尺度的上极限会错误排除这条合法边。极限传递必须有实际边列逼近被讨论的边；仅有闭图不产生该逼近。反过来，这个在每个正尺度不规则的证书仍有共同收缩余量和有限长度，所以不能将不连续性本身判为失败机制。

<a id="f148"></a>
## F148 · 把长度积分视为固定图必要条件或删去耗散的严格余量

- **S06.10 的单一证书不能冒作整个分类**：[CB1–CB2](research/topics/dd2/functional_power_recovery.md#functional-power-certificate-boundaries)算清默认χ吸收在q1漏掉部分M<T(L)，q>1漏掉2/q≤p<2及p2大系数；q1,L1,p2,M1/4的完整类有µ=(√3/2)t和有限W，却有2D/χ²=2。即使用准确µ，粗ΣB(µ^j)在次线性只于q>2/3可和，故遗漏1/2<q≤2/3。失败属于证书不足，不是图类失败；C419额外已证位移下界、C420零缺陷固定模必要性、原F1–F3仍各按原合同。C472联合两约束及完整图反向修复本明示单调可逆类；任意原域或固定结构类须另核。

- **S06.04 的“更强”必须固定比较对象**：[SF1–SF9](research/canonical/dd2_power_defect_finite_length.md#dd2-subhalf-strong-failures)与[C465/BC1–BC15](research/topics/dd2/relaxation.md#dd2-subhalf-bounded-circle)给任意精确q<1/2的无界剪切和有界整圆聚点。错误路线一是用半阶图的松低幂证书冒称精确低幂；新图以真实残差零端指数排除所有更高幂。错误路线二是把定性点失败说成低于半阶才有，旧m=2剪切及C447-A已反驳；可保留的新比较是半阶Φ0全类前缀至多O(logN)，低幂两图为正幂。错误路线三是以有界、闭凸零集、平方步可和推点收敛；圆图同时满足而不收敛。全锚/有限目标/一维非负锚/有限维真凸prox各有额外机制，不能据自由类反例一并否定。真实弦长需正弦绝对值，最高幂不等于K最优；两图用全空间U，距窗不变不转授小位置窗。原F3和可和比较尾失败，故不反驳完整DD1或DD2长度定理。

- **S06.03 的半阶反例不能混淆合同层**：[HE1–HE9](research/canonical/dd2_power_defect_finite_length.md#dd2-half-order-complete-example)已从原算子完整反解，所有输入和输出量词成立，调和下界直接证长发散；“只是选支或遗漏远根”不是此例的缺口。但原F3的4/t不积、统一κ不存在，所以不能说它反驳完整F1–F3或完整DD1。锚积为0仍有显式全对负内积，不把它转授凸次梯度类；同图的更低幂松界也不能冒作精确低幂机制。所排除的是端点无条件有限长，不是原定理。
- **S06.02 的半阶范围校准**：[PL1–PL15](research/canonical/dd2_power_defect_finite_length.md#dd2-power-length-threshold)将“q>1/2 是有限长门”限制为纯幂、原零缺陷、含二维及全覆盖的统一类；各负幂好门还保自己的局部预算。只算积分发散不足以反判固定图，完整全参数旋转才证明统一必要；同精确模径向图仍有准确有限尾。放宽原下界到−Mt^p后，须重新认证φ_D，不能把固定图的φ₀取等当作较松数据认证。实线任意闭S的非负同锚积迫s=t−a，故该必要性不能降到一维；这份证明中的原幂界只承担距离归零及S极限识别，不排除其他识别机制。失败来自对象类、目标认证或维数量词改变，原C420/C456身份不变。
- **两个失败方向**：\(F=I\) 配较松 \(\psi(r)=\sqrt r\) 的积分发散但实际长度有限；\(\eta=s,D=7t^2/50\) 连统一 \(\delta\) 门也失败，却有同数据统一几何下降。反过来，\(\eta=s^{2/3},2D=\chi^2\) 的完整连续单值算子使积分有限、真实步逐尺度严格下降，而总长度无限。
- **距离势也非固定图必要形式**：[C444](research/topics/dd2/dd1_recovery.md#dd1-critical-finite-termination)的全选择轨道至多两步终止，但真实特殊边 \(a=t,s>0\) 使任何单一距离势差 \(C[V(t)-V(a)]\) 都为零。有限总长不能反推出这种只看距离的逐边证书；可考虑图状态或多步信息，但不能把未证明的候选写成已有结果。
- **可回收成果**：[C419](CLAIMS.md#c419) 保留正非减位移下界、严格耗散和可积性作为充分机制；[C420](CLAIMS.md#c420) 在固定连续非减误差界、零缺陷的统一算子类中证明同一积分充要。固定算子、正锚下界或额外下降目标的必要性不得从该类移植。[边界证明](research/canonical/dd2_function_hypotheses.md#fh-length-boundaries)。 [S04.04](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-finite-length-acceptance)汇总各充分路线、完整反例和统一类量词；C400 的尾和必要侧明确使用恰好匹配的预算，不转授更小给定预算。


- **丢弃对数修正也会丢失证书**：[C451](research/topics/dd2/nonpower_rates.md#dd2-log-half-order)在 \(\beta>1\) 时有真实有限长度，其中剪切的点误差只有对数级，但任何 \(q>1/2\) 的局部 Hölder 真误差界均失败。该共同原模（旋转取等）的积分有限；仅保留较松的常数倍半阶幂界会使新积分发散。失败是丢掉了原模零端的可积修正，不是该实际轨道不收敛，也不代表任何连续非减包络必然损失；应保原模或核所选包络的实际零端尺度。

- **严格降距与实际统一预算仍不强迫距离势**：[C278 的 JP41–46/JP46a](research/canonical/unified_ppa_joint_certificates.md#ujc-distance-state)是闭完整、全覆盖、精确单点零集且每条实际路径两步终止的 E0 图；实际总长至多 $3t$，精确距离—步长投影却可虚假重复水平输入角色，成本发散。失败不只是 C444 的等距步，而是丢掉了决定续接的原生位置状态。重新尝试可保状态，或另证每条尺度路径可在同一物理图逐边提升，不能用实际路径总长直接代替标量路径总长。
- **只有实值势差，没有下界，不是长度证书**：[S05.01 的 PT.e8](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-potential-existence-acceptance)在 C400 的原调和旋转上取 $\Theta(t)=\log t$（正尺度）、$\Theta(0)=0$，原受检窗内每条实际边有 $s\le\Theta(t)-\Theta(a)$，总长却无限；势沿路径趋 $-\infty$。断点是望远镜末值没有统一下界。保有限非负势或该起点的全部可达标量尺度上的共同有限下界后，[JP18 的有限路径判据](research/canonical/unified_ppa_joint_certificates.md#ujc-distance-potential-existence)才准确刻画这种证书的存在。

- **丢掉正锚信息后不能反判原数据**：[S05.02](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-raw-potential-construction)在 $\Phi=t^2/4$ 时从原根直接得 $a=s=t/2$ 和 $\Theta=t,C=1$。较松的 $\psi=\sqrt r$ 使默认原模积分发散，正残差常值模甚至使默认 $b_\psi=0$，但同一原正下界的全部可行边仍有上述势。失败的是该松下界证书，不是原问题无解或 C419 的所有可能有效下界都无效。C400 同一 $\Phi,\psi,\varphi$ 下旋转与 $F=I$ 的对照还说明，数据级共同构造失败不能转成每个固定图无势；原函数是共同证书，不一定是每图最强描述。

- **S05.04 的精确量词校准**：[NI1–NI5](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-integral-necessity-acceptance)区分给定候选、固定图、统一原数据类及附加结构。即使在同一 \(\Phi=0,\psi(r)=r,\lambda=1,R\le1\) 类，选较弱 \(b=t^2/2\) 也会人为造成积分发散，准确 \(\chi=t/2\) 仍支付全类。C420 必要性见证保二维单点目标，不能笼统否定固定目标子类；一维固定单点由 \(s=t-a\) 统一有限长则确实排除了该见证。另证更强 \(\varphi=t/2\) 或保留 \(\Phi=t^2/4\) 也可恢复全类长度。反过来，\(\psi(r)=r,\Phi=-7t^2/50\) 的统一类含 F=I，使任何全类有效 b 都至多 t/2；用这份固定缺陷的统一严格吸收无法靠换 b 补救，却仍有原几何长度界。C424 的充要性另属指定可比余量函数类，不能以主阶相同或一次固定图成功替代。

- **S05.05 的规则化断点**：将任意有限支付势改为非减上包络或连续主函数，会改变同一步差值，不能只凭函数点态支配保留支付。[C452](research/topics/dd2/potential_regularity.md#dd2-potential-regularization-obstruction)有原数据认证的严格 DD2 目标、完整闭图和全选择两步终止，最小势甚至在零连续且至多2t，但全部支付势都不可能非减或在内点1有有限右极限。非减性人工连接本不能续接的长步，造成无穷成本；零端连续不能替代整个窗的规则性。重启的正面合同是 C419 的正非减分母与有限积分：PR4a–PR4b 明确构造凹且正窗 C¹ 的替代势，并重新核位置预算，不反推一般图都可如此处理。

- **S05.06 的强制包络断点**：旧审计“振荡模先取连续非减上包络”不是原 DD2 所需步骤。[NG1–NG5](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-nonpower-gauge-acceptance)用原下确界直接处理非单调 ψ，未取到仍可支付；C428 则保 signed 振荡，在默认积分吸收等界失败时由统一比例与步帽给有限长度。放宽 ψ 必须重核原目标及积分；C451 的全域 max{原 ψ, C√ρ} 会丢掉原对数证书。最小原前缀在规定自由单边范围可保持数值上确界，端点与整窗类另核；派生 Θ 的安全凹化又是不同操作。失败来自混同三个包络对象及其量词，不排除有实际条件支撑的保守包络用途。


- **S05.07 的假弱化与真删项**：正非减分母下直接可积会自动生成原 F3 的非增可积上包络；共同普通逆窗中 P 与和函数逆积分也同敛散。[FI1–FI2](research/topics/dd2/original_f_conditions.md#dd2-original-integrability-equivalence)反驳“删掉上包络就严格放宽可积性”的解释。真正可删的是 F2：C453 保原 F1，三分支改用 P 与 q 的混合差。沿用原 P 而盲删 F2 会失去同一步支付；完整连续剪切的真实步为 √t 量级，P 差仅 t^(3/2)，所有前件和零/覆盖均有证据。原 F2 仍保留为历史原式，不倒写为作者已经提出的版本。
- **S05.07 的一般原模必要性与平方积分陷阱**：[C454](research/topics/dd2/irregular_zero_defect_length.md#dd2-irregular-zero-defect-length)把原域积分发散变为同一闭完整图的真实无限长链，补上了跨尺度实现与桥输出真残差的义务；原目标需保坏见证。原 ψ 只在可数残差点取半阶值时，Lebesgue 平方积分可为零，原 bψ 积分却发散且真轨道无限长，故连续非减分支的平方积分换元不可外推。该必要性还进入保严格吸收的固定非正下界类；正锚、更强筛选、固定好图和一维等结构另核。C424 放宽的是统一 δ 而不是已可积的基准函数；C278/C452 的线性原模积分并未发散，不能挪作这类积分反例。
- **S05.08 的精确模仍不足以恢复积分必要性**：[C456](research/topics/dd2/finite_length_countermodels.md#dd2-sharp-gauge-finite-length-pair)的全域连续凸径向近端有原模逐点取等，且实际步恰为 χΣ；因此任何正可测有效实际步下界的同类积分都发散，仍有精确总长 t₀。失败不能仅归因于 ψ 选松，而在于积分模板没有利用同射线的线性距离耗散。共享原数据的完整旋转确实无限长；固定好图与全数据类的必要性继续分开。
- **S05.08 的精确静态极值仍不能替代真实续接状态**：[C457](research/topics/dd2/angular_length_obstruction.md#dd2-angular-length-obstruction)每尺度同时取到最小锚0与最大输出 φ，原真误差模逐点最小，最小实际步也准确；其精确距离投影含不可和伪链，却不能沿同一实际轨道保持最坏角度。真实角度势支付所有路径，无有限下有界距离势。可回收的是角状态预算和尺度投影的续接障碍；无下界实值势仍存在，不能借 C278 改成更强否定。C453 只排除指定 P 与和函数逆积分差，不能扩成所有可积主函数势都失败；C452 仍有不规则有限势，不能改作势不存在例。
- **S05.09 的上确界量词不能交换**：[C459](research/topics/dd2/tail_quantifier_obstructions.md#dd2-tail-quantifier-obstructions)以三个分别定义的闭完整图证明：全部轨道有限步终止不保证同一起点统一预算；逐状态有限不保证同尺度有限；逐尺度有限不保证零邻域有界。断点是把每条路径、每个状态自己的有限常数换成同一个常数。全覆盖、紧值或有限分支、原严格目标与零驻定仍可成立；应直接核实际前缀上确界，不从这些拓扑条件推预算。
- **S05.09 的最坏一步与最坏全尾须另证**：[C458](research/topics/dd2/tail_envelopes.md#dd2-zero-defect-optimal-tail)在零缺陷连续非减原模类用平方降幅前缀比较证明准确旋转尾，补上原先不能默认的跨步最优性。结论针对全部尾长；N=1 时直接投影步可大于贪心首步，所以它不证明各个有限步数的前缀最优。可积窗内原积分至多四倍与严格逆首项2各保条件；C460 的加法 Lt 界必须保恰匹配预算才有反向见证。
- **S05.09 的连续上确界不等于改造原 ψ 或补齐原端点**：[C461](research/topics/dd2/raw_tail_envelope.md#dd2-raw-gauge-optimal-tail)的 m 是由原残差域的实际值推出的连续平方上确界；一般 ψ 仍可不连续、非单调、不可测。正端点未取到时，只用 θm 的有限链和完整辅助前像逼近。原行池与闭池的最优尾同值，不代表所有闭池边原本可行，也不证明有限最优轨道达到。零前缀不消失的情况不在此结论中。

- **S05.10 的替代机制不等于同数据任意加强**：[AM1–AM6](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-alternative-mechanisms-acceptance)修正旧粗略判断：C458 在同零缺陷数据类确能把指定积分常数4改为 \(1+\sqrt2\)，但其准确旋转及 C461 完整逼近又阻止继续降低已证最优尾。有限前缀上确界无限不自动产生单条无限轨道，后者须用 C420/C454。固定图的角度/位置信息和凸未来点信息可突破距离模板，却不能将其结论转授丢掉这些信息后的全类。统一实际有限预算必有 TV1 状态势；这不表示一定有距离势。
- **S05.10 的文献机制有实质边界**：[C463](research/topics/common_structure/compensation_methods_2.md#self-contracted-tail-boundary)的有限维凸尾界不能删除维数：完整 \(\ell^2\) 正对角二次近端强趋零，但互不交叠时间块的长度有调和下界。该例没有零端整窗误差模，不挪作 C419 的反例。[C464](research/canonical/ppa_nonlinear_gauge_and_coupled_obstruction.md#exact-prox-kl-value-bridge)对精确全局极小解可由前驱比较自动补H3；一般驻点选择缺这一比较，四次多项式坏边已破H1，同函数完整驻点二周期又给有KL聚点而无限长的真实失败，不能只由H1不适用推有限长结论为假。自身近端固定点也可为原函数严格局部极大。重新使用这些路线时须保有限维/凸未来结构，或同一KL能量及全局比较，并另核指定目标识别；不能只写“KL/Fejér自动更强”。

- **S05.F1 的吸收不能丢掉窗口前件**：[FA1–FA9](research/topics/dd2/original_f_conditions.md#dd2-original-f1-absorption)核原普通逆预算D≤q²/4；全边净余量1/2先需要由原残差证s≥q，q≤t/2是这里的明确充分窗口。没有它，低输出边虽严格降距，却不能借高输出阈值。C453完整剪切给真实(t²−a²)/s²→0，故失败不是只因预算D选松。来源固定为历史指纹记录和现存Git转录；未找回原附件字节不构成数学反证，也不许可冒称逐字鉴定。重新采用时保原逆分支/目标/零输入/覆盖，或明确改用已证混合势。

- **S05.F2 的逆模条件不能偷换成两个逆点态渐近**：[FB1–FB8](research/topics/dd2/original_f_conditions.md#dd2-original-f2-role)核原b_inv=o(id)是提供缩窗的充分条件；实际q≤t/2只需对应原分支ψ(r)≥λr。线性完整近端已使原F2失败但有限长，C456旋转则满足F1/F2仍无限长。纯函数插值w=o(id)却在任意小t_n令χΣ(t_n)/b_inv(t_n)=1/2，断点是不能在变化很快的逆函数内删除自变量扰动；需要另外证明扰动稳定性才可重试点态渐近。C458的积分首项不依赖这一步。保F1删F2的C453另换混合势及位置预算，不是抹去旧证明前件。

- **S05.F3 的主函数不是原g，也不是每个尾段的同倍势**：[FC1–FC5、FI1–FI3a](research/topics/dd2/original_f_conditions.md#dd2-original-f3-role)显示普通逆的非减分母已使直接可积等价原F3，不能把删上包络称严格弱化。振荡逆模允许g反复增减且无零点有限上界；最小主函数的两倍和显式h的四倍均属整窗，固定h或固定最小主函数的小尾与P之比可无界。删分母保序后，连续尖峰甚至保q=o(t)，也使g可积而任何非增主函数不可积。断点分别是混用原函数与支配函数、将整窗常数逐尾使用、丢掉原普通逆自动带来的保序；重试须核相应假设或明确重选主函数，不外推为真实图长度反例。

- **S05.TELESCOPE 的循环留域与条件偷换**：[FT1–FT15](research/topics/dd2/original_f_conditions.md#dd2-original-telescope)先从s<q反证才把实际ρ锁进原分支，不预假定全部残差在逆域；先证a<t再评价P(a)，先估含首出边的有限前缀再调用覆盖。只在已假设无限合法路径上求和会漏掉可续性；以有限长直接识别S会漏掉距离和目标条件。零点交换图保正尺度F1–F3仍可无限走，保F2/F3的临界旋转在删吸收后无限长，Q窄条和开区F=I分开首出位置与边界限点。反向也不能把原充分条件说成必要：原严格支付可使预算等号安全，全窗锚覆盖可强制相对闭性；沿途覆盖不能冒充这种限点覆盖。共同线性q帽或换混合势均须使用各自系数和初值预算，不能从固定整窗上包络常数偷出逐尾预算。

<a id="f149"></a>
## F149 · 把紧集上确界公式误作任意函数的有限计算证书

- **尝试与断点**：将 C414 的紧优化或 C417 的准确联合域直接称作任意原 \(\psi\) 可数值认证的精确包络，未指定函数表示、查询信息或误差。连续性保证适当紧集上的取到，并不给点值程序一个共同的采样精度。
- **严格反例**：\(t=\lambda=1,\Phi=0\) 时，对 \(\psi\equiv0\) 的有限查询可以被避开，在 \((1/4,1/2)\) 的未查询小区间加高度 1 的连续峰，使准确最优值从 0 提高到至少 \(\sqrt3/2\)。同样数据由全域覆盖、精确零集的完整闭图实现。已知 \(2\)-Lipschitz 模也不能一般有限判精确等号：在 \(\min(2r,1/2)\) 的未采样平台加任意小峰，会把 \(M_R=1/2\) 改为 \(M_R>1/2\)，查询答案不变。
- **回收与重启条件**：[C421](CLAIMS.md#c421) 给原真残差的一维消元式。有效连续模、认证求值及已核非空时，有指定误差的网格夹逼；非减原模另有不要求连续的右端网格证书。精确等号需相应结构或取等证明。未知函数取值或评价域信息属于计算输入缺失，不具有数学真值含义。[完整证明](research/canonical/dd2_function_hypotheses.md#fh-envelope-computation)。

- **S05.03 的零端版本**：即使原 \(\psi\) 连续严格增并给共同有效模 \(\max\{h,\sqrt h\}\)，也不能靠有限点值统一裁决候选长度积分敛散。固定 \(\lambda=R=1,\Phi=0\)，在 \(\psi_0(r)=r\) 的全部有限正查询以下选 \(\epsilon\)，改为 \(\psi_\epsilon(r)=\max\{r,\sqrt{\epsilon r}\}\)。查询记录不变，但准确 \(b_0=t/2\) 给积分 2，而小尺度 \(b_\epsilon\le t^2/\epsilon\) 使积分发散。两数据均有完整 \(F=I\) 非空模型及共同已认证下降目标；固定该图的长度仍有限。[IC1–IC6](research/canonical/dd2_function_hypotheses.md#fh-integral-computation)证明有限查询断点，并给认证紧段值加有效零端尾界的重启合同。此处否定的是指定信息模型下的普适有限判定，未声称所有符号表达式的理论不可判定。

<a id="f150"></a>
## F150 · 把双残差的共同位移直接写成逐尺度协同

- **断点**：在 C403 的非减误差模自由几何中，对目标高度分别取两个单侧可行步长。较大的那个仍满足共同几何限制，并同时满足两端向上封闭的限制。联合界等于两个各自精确界的较小者。
- **可回收成果**：仍可在不同尺度使用更紧的一端，过松弛输出最近锚也能改善三角估计。[C423](CLAIMS.md#c423) 通过完整输出纤维排除连续非单调输入模的低残差孤立允许值，在指定尺度获得严格增益。相同模另有任意小尺度达到输出单用因子，故跨尺度统一增益须再证明。

<a id="f151"></a>
## F151 · 只读取缺陷的临界主阶或只读取约化迭代来判断路径长度

- **临界主阶的断点**：固定同一 Hölder 真误差模和同一缺陷主阶 \(D(t)\sim t^{2m}/2\)，完整单值普通近端的实际路径仍可有限长或无限长。[C424](CLAIMS.md#c424) 给两者之间的次阶余量精确关系，不能把统一正余量条件外推到趋零余量。
- **约化读出的断点**：固定完整 DR 约化映射、约化真残差与轨道时，分量图的旋转分配仍能改变原变量相邻差。[C425](CLAIMS.md#c425) 给这个自由度的精确长度成本。当前旋转族中，循环单调性排除两分量同时来自真实全局极小近端，检验优化应用须换结构。

<a id="f152"></a>
## F152 · 将逐尺度非空和补偿成功提升为同一完整窗兼容

- **被排除的推断**：逐一求解 C417 的原残差域，每个尺度都非空并满足 C430 的目标门，就认为这些构形必能共同来自一个全部边受检的完整 PPA 算子。断点不是单边几何或上确界公式，而是完整真残差的其他图值会产生同一窗内的新前像，其锚条件也必须成立。
- **严格反例**：[C431](CLAIMS.md#c431) 取 \(\lambda=R=1,S=\{0\}\)，\(\Phi=t^2/4\) 于 \([1/4,1]\)、低尺度为零，原 \(\psi\) 只在 \(1/8\) 取 \(1/2\)。每尺度非空且全部单边满足连续目标 \(A=\frac{\sqrt3}{2}t\)。完整窗的单位输入却迫使一个真残差为 \(1/8\) 的输出，其近极小前像给实际位移小于 \(1/6\)，同时正下界重根强制该位移大于 \(1/6\)。该矛盾无需图闭或残差达到。
- **可回收信息与重启范围**：原单边判据保留充要性；C426 的整个非正窗可用投影及法向前像完成。C431 同一组正下界数据也可由一个固定闭图 F 配合全窗非空覆盖的允许子关系实现，说明限制受检图确实改变兼容性。要回到完整整窗，须另证全部相关前像的锚条件，或改变下界、原误差界或评价窗；不能以增加独立尺度搜索次数补足。见 [RC19–RC22](research/topics/dd2/reverse_compensation.md#dd2-compensation-compatibility-obstruction)。

<a id="f153"></a>
## F153 · 交换逐尺度算子、同一图及同一轨道的取等量词

- **被排除的推断与两道断点**：从每个尺度可另造完整闭图达到最优值，不能直接得到一个图在所有尺度都最优；从同一图每尺度都有取等输入，也不能直接把这些输入输出串成轨道。
- **实际反例**：[C434](CLAIMS.md#c434) 固定单点目标、有限维和 C428 的密集正负下界。各尺度都有闭图取等，但同图无理尺度的近优边在正有理尺度形成紧极限，闭图会违反该尺度较低的输出界。另在固定凸射线上，\(J=P_S\cup\{(-tu,tu):t\ge0\}\)、\(u=(\sqrt3/2,1/2)\) 同图每尺度都达到 \(a=t/2\)，真残差 \(2t\)；输出却离开特殊输入射线，下一步只能投影，所有轨道最多两条非驻定边。
- **可回收方法与重启范围**：统一饱和先核闭图在有界测试边上的极限约束；动态饱和再核输出是否能续接取等输入、全部竞争锚及完整纤维。C400 的连续高参数旋转和 C411 的已核离散非凸锚链分别有正面证明。放宽闭性、改变目标紧性或使用其他路径结构时须重证，不能仅由原反例不再适用就断言可实现。见 [RC25–RC28](research/topics/dd2/reverse_compensation.md#dd2-sharpness-quantifier-separation)。
- **二次齐次数据的正面范围**：[C443](CLAIMS.md#c443)由 C400 最大值与 C426 的固定射线代表构造同一个完整闭图，在每个正尺度达到任意给定 \((L,\sigma)\) 的最坏一步值。图空间射线的闭性与全部前像有直接证明；这不是任意轮廓的结论，也没有自动给共同饱和轨道。一般非负轮廓的 [D1O6–D1O11 拼接](research/topics/dd2/dd1_recovery.md#dd1-local-sharp-gluing)仅保证趋零尺度序列，单向拼接图的轨道反而至多两步进入零集。[C444](CLAIMS.md#c444)进一步在每个 \(L>0\) 的精确临界上，使同一射线图每尺度达到 \(a=t\)，误差界与缺陷的最小常数也同边取等，但全轨道仍至多两步终止；断点确在特殊输出不能续接为特殊输入，不能归因于证书常数选松。

<a id="f154"></a>
## F154 · 从紧标量包络或闭算子图直接推断原对象最大值达到

- **尝试及断点**：将上半连续模下的紧标量最大点移给精确零集闭纤维类，或将固定图闭当作其实际边集紧。前者会把 \(\rho=0<a\) 的被删极限点重新放回；后者遗漏输入沿零集逃逸及无限维有界集不预紧。它们是有实际反例的错误推断，不是计算或审查工具失败。
- **严格证据**：[C437 的 AT5](research/canonical/dd2_function_hypotheses.md#fh-attainment-closed-fiber) 用同一连续原模，在允许额外零点及精确零集非闭纤维时均达到 2，精确零集闭纤维类却只能逼近 2；主边的步长为 1，不能将原因简化成零位移。[AT6–AT7](research/canonical/dd2_function_hypotheses.md#fh-attainment-fixed-graph) 分别给同一个全域连续单值图沿无界目标逼近自己的 \(t/2\)，及 Hilbert 范数闭图在单点输入集逼近 \(1/\sqrt2\)，均无最大输出。
- **可回收信息与重启条件**：按对象类先求自己的非空域和上确界；自由单边类可用原非严格超水平集命中闭残差前缀精确判定达到。默认 R 的紧前缀加上半连续模足够；精确零集闭纤维的正最优高度还须正残差命中，\(\psi(0)=0\) 可消除该特定端点障碍。固定有限维图可由实际输入层紧且受检边集相对闭保证达到；Hilbert 中沿用这一紧性证明还需范数预紧或边集紧。这些固定图条件是充分条件，不能以近优序列、闭性或不断增加样点自动补齐。

- **同值仍不保持达到（S02.F09）**：[EQ3](research/topics/dd2/reverse_compensation.md#dd2-attainment-certificate)取 \(t=\lambda=1,\Phi(t)=3/16\)，原模在 \(r<1/2\) 为 \(r\)、在 \(r=3/4\) 为 \(1/2\)、其余零。原正部式 max 在 \(3/4\) 达到 \(1/2\)，准确原域却只能由 \(r\uparrow1/2\) 逼近同一个值；原数值最大行 \((a,\rho)=(1/2,3/4)\) 被有符号能量排除，单独残差 \(3/4\) 仍可配高度 \(1/4\)。正文还以正下界完整闭覆盖图族证明同数据完整类也只有该未达上确界，每个固定图各自达到较小值。因此即使已证两上确界相等，也不能把一个域的最大点移给另一个域。恢复方法是原弱层命中准确闭前缀，或直接核同一完整图的实际取等边；数值等值不是见证映射。

<a id="f155"></a>
## F155 · 把逐点严格或临界闭前缀的值误作共同下降余量

- **尝试与断点**：从每个候选行或每条真实边都有 \(a<t\)，推断其上确界也严格小于 \(t\)；或只检查 \(\psi\) 在临界闭前缀 \(\lambda\rho\le\sqrt{2D_+}\) 上有余量，漏掉右侧原模的逼近。前者交换逐点与共同余量量词，后者漏掉能量帽趋向 \(t\) 时另一帽的右侧行为。两者均有真实完整图反例。
- **严格证据**：[C438 的 SC6](research/canonical/dd2_function_hypotheses.md#fh-strict-edge-versus-margin)给同一全域连续单值 \(F(u,z)=(0,z/(1+u^2))\)，完整覆盖、精确零集及闭纤维，所有窗内正距离边严格下降，却在每个尺度都有未达上确界 \(t\)。SC7 的 \(\Phi(\tau)=-\tau^2/8,\psi=\mathbf1_{(1/2,\infty)}\) 在测试尺度的临界闭前缀恒零，由各残差值分别对应的完整闭图，仍能从右逼出 \(a\uparrow1=t\)，算子可随残差值变化。漏掉原残差域或 \(B_+\) 截断则会把不可评价／不可达的点误用。
- **回收及重启条件**：保留原域和根截断，使用 C438 的临界右前缀上确界极限；其值严格低于 \(t\) 才与原两项式的严格共同余量等价。准确 \(M_R\) 的正下界分支另由输出根自动严格。紧原前缀与相对上半连续可把右极限还原成闭前缀最大值，但跨尺度统一 \(\kappa\) 仍须独立核 \(\sup M_R(t)/t<1\)。单靠增加有限样点、每点单独严格或图闭不能补足该余量。

<a id="f156"></a>
## F156 · 用一般非单调包络的趋零复合代替实际距离递推

- **尝试与断点**：从 \(t_{n+1}\le A(t_n)\) 和 \(A^{\circ n}(t)\to0\) 直接归纳 \(t_n\le A^{\circ n}(t_0)\)。承重步骤要比较 \(A(t_n)\) 与 \(A(A^{\circ n}(t_0))\)，一般非单调函数不保这个次序；甚至把 \(A\) 换成准确且达到的固定图最优包络也不能补上。
- **严格完整图反例**：[C439 的 IT6–IT13](research/topics/dd2/scalar_iteration.md#dd2-same-envelope-different-trajectories)给同一 \(\Phi,\psi,S,\lambda,U,R\) 下两个完整闭覆盖图，全部真残差等于输出距离。两图每个输入处的 \((a,s,\rho)\) 集及每尺度最大值 \(A\) 都相同，原公式字面 max 也等于它；纯复合以 \(3/4\) 几何速度一致趋零。好图的反射影子无法续上下一特殊边，全部窗内轨道趋零；坏图的同几何链却有距离趋 1 的真实轨道。第二步已经有实际距离大于 1、\(A^{\circ2}(t_0)<1\)。差距来自空间续接，非数值、未达端点或不完整残差。
- **回收与重启范围**：非减 \(A\) 可合法进行复合归纳；一般 \(A\) 可直接用 C418 的一步右侧门保证全部不等式路径趋零，或按实际固定图另证轨道性质。纯复合自身的完整条件是 C439 的依点有限退出，步数不能一般统一。只掌握单步距离数据、图闭和覆盖不足以恢复被误用的比较；若限制目标紧性、空间或算子单值正则性，须重新核续接或紧性，不能从当前反例不属于该子类就断言其结论。

<a id="f157"></a>
## F157 · 对下降曲线直接非减化或连续化而保留全部结论

- **尝试与断点**：由每点 \(b(t)<t\) 断言其前缀上确界仍严格下降，或由原曲线纯复合趋零断言最小非减上界也趋零，再把右邻域允许的平台换成连续严格主曲线。三步各缺不同条件：左前缀上确界可以逼近输入，右侧比较可以卡在正门槛，平台等号则妨碍右连续严格上界。
- **严格反例**：[C440 的 MM8–MM10](research/topics/dd2/scalar_iteration.md#dd2-majorant-obstructions)给每条标量路径趋零但 \(Q_b(1)=1\) 的左侧例，以及非减目标所控制的全部路径趋零但 \(Q_b^+(1)=1\) 的平台例。两例均有完整闭图、精确零集、全域覆盖与逐尺度达到的真实包络，全部完整输出真残差是 \(a=s\)。C439 的原曲线纯复合一致趋零，最小非减上界的复合却趋 1，进一步分开精确复合和右侧门。固定图实际续接仍可排除这些抽象坏路径。
- **回收与重启条件**：先固定需要支配的是 \(A\)、计算上界还是实际包络，再核 C440 的前缀严格、一步右侧门；需要连续或严格递增且迭代趋零时，再核 \(Q_b^+\) 的严格缺口并用 MM7 构造。若预设目标 \(A\) 必须保持，额外核 \(Q_b\le A\)；不能把更大的主曲线称作已经达到的原目标。MM4 保持最坏一步比例，不会凭非减化创造 DD1 的共同 \(\kappa<1\)。这些障碍是已证条件缺失，非采样不足、工具失败或未证明的算法猜测。

<a id="f158"></a>
## F158 · 用正尺度缺陷上确界默认控制零输入

- **尝试及断点**：从 \(\sup_{0<t\le R}[-\Phi(t)]_+/t^2<T(L)\) 选择统一 \(\sigma\)，随后把 \(\Phi(t)\ge-\sigma t^2\) 不加说明用到 \(t=0\)。教师稿第七节的逐字前件没有 \(\Phi(0)\ge0\) 或实际零输入驻定，正尺度兼容不能控制这个被排除的点。
- **完整反例**：[C442 的 D1Z2–D1Z4](research/topics/dd2/dd1_recovery.md#dd1-zero-obstruction)给一个固定闭图：\(J(x)=\{0\}\ (x\ne0),J(0)=[0,1]\)，\(\lambda=\ell=1,S=\{0\},\Phi(0)=-1,\Phi(t>0)=0\)。全域覆盖、完整真残差和每条边的锚条件成立，\(\sigma_R=0\)；每个零点邻域却都有从正距离初值开始、始终留域的 \(\epsilon\leftrightarrow0\) 二周期。在仍包含零点的开输入／输出位置邻域及正残差帽内，缩小窗口仍不能排除这些小周期。失败属于原含零结论的前件缺失，不是有限维锐性、计算或工具问题。
- **可回收信息与重启条件**：正尺度的兼容、一般有符号根界及 E0 的逐边嵌入仍成立。受检零边 \(x\in S\Rightarrow y=x\) 恰是将输入比例步长界延到零处的条件；\(\Phi(0)\ge0\) 是充分证书，有零覆盖时等于零。已有 \(a\le A(0)=0\) 只保持距离，不能排除沿 \(S\) 移动；\(\psi(0)=0\) 也不能控制零输入跳向正残差。只论始终正距离的轨道、另设命中零点停机，或补明确零驻定，都是有独立身份的修订。原二次 \(\Phi=-\sigma t^2\)、C400 及反射归零版本本已满足这一门，不被错误降级。


<a id="f159"></a>
## F159 · 用函数零点值替代跨尺度的零端条件

- **尝试与具体断点**：由 \(t_k\to0\) 和 \(\Phi(0)=0\) 直接断言负缺陷 \(D(t_k)\to0\)，或由 \(s_k\to0\)、\(\psi(0)=0\) 直接断言 \(\psi(r_F(x^{k+1}))\to0\)。第一步混同函数在零点的值与正尺度趋零的极限；第二步在未有原评价域零端小性时擅自传递函数极限。已有零边驻定、图闭和完整近端覆盖都不补出这些函数合同。
- **完整失败证据**：[C448-A](research/topics/dd2/asymptotic_regularity.md#dd2-distance-zero-without-regularity)用投影加链 \(x_k=(k,2^{-k})\)，保完整闭图、精确零集、零驻定、线性真误差界及全选择 \(a\le t/2\)，但真实 \(s_k=\rho_k\to1\)。[C448-B](research/topics/dd2/asymptotic_regularity.md#dd2-regularity-without-distance-zero)用另一条调和逃逸链，保 \(\Phi=0,\psi(0)=0\)、全选择正则和平方步可和，仍有 \(t_k\downarrow1\) 的实际无限长路径；原 \(\psi\) 在正残差处恒为 2。
- **排除范围与可回收内容**：两例均为固定普通 PPA 的实际完整边，不以数列或加权抽象反例代替原算子。坏链无界，不排除范数预紧及正确闭性/目标识别的加强结论；也不反驳原 DD1 的配套预算。可用同锚能量的统一平方耗散、沿路径可和负缺陷、距离极限加负缺陷趋零，或原模相对评价域的零端小性修复相应方向。仅穿孔零端估计还须核无穷零输入边；原两零点互换例说明距离吸收与实际驻定不同。见 [S04.05](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-asymptotic-regularity-acceptance)。

<a id="f160"></a>
## F160 · 把完整残差、所选图值和不同评价点的残差互换

- **尝试及具体断点**：从 \(r_F(y)\le\|v\|\) 逆推小真残差控制算法选中的 \(v\)；或在变参数/松弛中省掉 \(\lambda_k,\alpha_k\) 的除数，再把影子 \(y^k\) 的残差改评在更新点 \(x^{k+1}\)。前者逆用了单向下确界不等式，后两步改变了原图向量或原评价点，均非工具或精度问题。
- **完整证据**：[C449 的 RT1–RT5](research/topics/dd2/asymptotic_regularity.md#dd2-true-residual-without-selected-regularity)保 C448-A 的实际长步链，加入全域垂向对半边。完整图闭、精确零集、处处非空、零驻定及全部选择的几何距离/残差趋零同时成立，而实际链步趋 1。[S04.06 的 RZ3–RZ4](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-residual-zero-acceptance)从既有绝对值次梯度完整图算出：缩小近端参数可使有限长轨道趋零而真残差恒为 1；固定参数松弛可使影子真残差为零而更新点真残差恒为 1。另用 \(F=I\) 的可和小松弛说明实际步趋零仍可能影子残差趋正数。
- **排除范围、回收及重启条件**：固定普通 PPA 保 \(s_k\to0\iff\|v_k\|\to0\Rightarrow\rho_k\to0\)。要逆推选中值，另给相对近极小选择或实际输出单值纤维；若由实际步沿所选值上界传递，变参数可证 \(s_k/\lambda_k\to0\)，松弛可证 \(h_k/(\alpha_k\lambda_k)\to0\)，再在实际影子评价；这是充分证书，不是真残差趋零的必要条件。退化 PPPA 的完整约化残差另含跨 lift 的下确界；实际 \(q_k\to0\) 可由 \(Cq_k\in A(y^k)\) 给原影子残差，但跨纤维下确界不能代替该实际值。这里没有否定额外结构下的更强等价；C449 的普通固定参数逆箭反例不被转授单值或优化来源子类，另两个参数/评价点例保留其各自合同。

<a id="f161"></a>
## F161 · 从小残差或投影零点直接认定指定目标

- **尝试与断点**：由小完整残差加零值图闭得到 \(\operatorname{zer}F\) 后，默认它等于指定 \(S\)；或把母图闭、沿路留域、各纤维闭分别替代允许极限边、极限仍受检、跨点零值闭性。在退化情形还可能把 \(C^*S^*\) 的投影识别当成实际物理点属于 \(S^*\)。每一步都缺自己的集合或量词条件。
- **完整有限长证据**：[C450 的 ID1–ID7](research/topics/dd2/target_identification.md#dd2-target-identification-boundaries)在同一闭母图上分别删允许恒等极限边或排除限点位置；保 \(\Phi=0,\psi(0)=0\)、全窗覆盖、全部选择留域与有限长，但实际链强趋 \(\operatorname{zer}F\setminus S\)。改图 C 让每个纤维闭、极限纤维非空、精确零集等于 \(S\)，仍因零值跨点图不闭而收敛到非零点。三者的真残差均沿链趋零，不能用更多有限数值检查补回缺失前件。
- **拓扑和投影边界**：[S04.07](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-target-identification-acceptance)把 Hilbert 的弱序列闭与范数闭分开；球面基向量和强连续范数算子只作为拓扑/图序列证据，不冒充有限维 PPA 轨道。C404 的闭物理零集投影可不闭；其双影子完整图还允许投影进入指定集而物理点进入另一零 lift。
- **回收和重启条件**：闭 \(S\) 加距离趋零直接识别强极限；借相应强/弱零值图闭先识别整个零集时，可再用候选范围的零点包含识别指定目标；原同目标误差证书若直接给距离归零，则不需图闭。若 \(\psi(0)=0\) 且极限恒等边仍在原受检允许关系内，可直接应用 E0，无需穿孔零端连续。物理指定目标另核相关零纤维包含或物理距离证书。必要性只在明示的全部点列拓扑/图识别量词内成立，不扩大到每个成功固定图。


<a id="f162"></a>
## F162 · 从较粗停止界失效直接宣称 DD 有独占算法优势

- **尝试与断点**：用完整 DD1 同时保留能量和步帽，确实得到比 C275 分离预算、C406 的 I13 某些系数更宽的真实图停止规则；若据此宣称新非精确 PPA 原理、世界范围优势或已减少总 oracle 成本，就越过了证据。UI4–UI6 已给同类消元接口，C283 已含零缺陷线性平方根预算及 C455 的全部具体线性模型。
- **正面与反面证据分别保留**：[C455](CLAIMS.md#c455) 的 \(\delta_\kappa\) 有严格证明、两支完整闭图的一步锐性和十步内层成本；因此不是只有提案。但该模型的每个参数及停止系数均可由 C283 恢复。一般零缺陷收紧最多 25%，对已有 Hölder 临界指数及首项系数没有增量。较大的单步容限本身不比较达到同一外部精度的总求值数。
- **另一条过度否定同样错误**：DD1 最近输入锚不等于 C275 的全部零锚；一般有符号 \(\Phi\) 的准确反射根也未必非减。不能因一个反射恒等式就声称现有 C275 已按相同前件解决全部 DD。HPE 的校正步与纯输出更新也要按具体算法比较；外观差异既不等于完全相同，也不排除其他度量表示。
- **排除范围与 honest salvage**：本轮保留明确的 DD1 精度接口、完整一步锐值及内层成本校准，拒绝“由弱证书失败便排除整个经典理论”的推断。一般消失余量的新锐容错、同一实际模型上的完整接受关系和总成本严格改进仍开放；改变目标函数、图类或内层 oracle 后必须重新做同对象比较，不能自动沿用此例的价值判断。


<a id="f163"></a>
## F163 · 未核先例便将连续极限回缩作为独立新机制

- **尝试与断点**：从完整 DD1 的统一 A+B 和连续单值完整近端得到共同尾，再取连续极限回缩，就直接认为这足以形成新的零集结构贡献。结论可以正确，但这个机制的首创判断缺少比较。
- **实际先例**：Goebel–Koter 1981 pp.114–115 已用几何步差和极限映射构造固定集的非扩张回缩，其全空间隐式映射可精确写成 J_{λ(I−T)}；Wiśnicki 2014 Lemma 2.1 在完备有界度量空间、单步 Lipschitz 和共同几何增量下给 Hölder 极限，且本库 ST-LIPSCHITZ 早已记录。原文与适用范围见[定向核验](research/LITERATURE.md#lit-dd-retraction-priority)。因此不能再说回缩方向此前完全没有文献记录。
- **排除范围**：排除的是“通用尾界→回缩是未有研究的新机制”的选稿理由，不是反驳 DD/RLEB 数学，也没有证明本稿非单调完整 PPA 的全部紧零簇 ENR / Euler 后果已被旧文同前件覆盖。题名含 retraction 不足以判全定理等价，阴性搜索也不认证新颖性。
- **可回收进展**：回缩可作为有引用的结构推论；更有具体信息的正文问题是极限选择的准确稳定性、目标几何对 DD 界的影响和最坏边的实际续接。本轮 C462 保完整 DD1、全部轨道真实 Q-二次，却无任何正阶两点 Hölder 极限选择，给出直接的定量深化。不能把这说成替 DD1 补点收敛缺口。

<a id="f164"></a>
## F164 · 用技术版本清单代替 DD2 的分段主陈述

- **尝试与具体断点**：把原真残差可行域、Q 联合关系、三门并集和多个充分长度版本都放在开头，读者看不到作者的“先指定下降，再用分段函数反求补偿”。这些证明材料可以成立，但不能替代一般 DD2 主定理，更不能把线性误差界或某个积分充分版说成完整一般版本。
- **等价恢复与证据**：[C430 的分段推导](research/topics/dd2/reverse_compensation.md#dd2-compensation-piecewise)把原三门逐式化为同一个 \(\Sigma(r,z)\)，保一般有符号 \(\Phi\)、原 \(\psi\)、预设 \(\varphi\) 及唯一严格首端例外；线性代入原样恢复 \(\Sigma_L\)。[主陈述](research/topics/dd2/core.md#dd2-main-theorem)先给此式、A+B 及附条件的轨道结论，技术清单移至文末。分段等价有代数证明，并有 8,875 组精确有理数比较复算。
- **保留范围与再使用规则**：本次是等价呈现与证明组织修订，未产生新的补偿 Claim 或公开新颖性。原 F1–F3、原残差域、正下界整窗障碍、自由类必要性及各长度条件都保留；以后引用主定理先展示分段函数，不能再拿这些支撑材料遮蔽它或悄悄缩窄函数范围。

<a id="f165"></a>
## F165 · 用固定参数下的全局锚与残差证书代替全程覆盖

- **尝试及断点**：固定 \(c\) 的锚和真残差不等式只量化已有的图边。通过同伦延拓时，原参数实为 \(\mu=\tau c\)，而已有边不为缺失的输入生成输出。
- **反例**：[C478(a)](research/topics/dd2/global_proximal_solvability.md#dd3-fixed-step-obstruction) 在连续单值图、完整零集和全局两证书下只覆盖半条实轴。其负半轴分支不满足 DD2 的严格下降，排除范围限于两条证书本身。 [F123](#f123) 另记录同一原图已可解而覆盖步长孤立的不同障碍。
- **可回收机制**：[C477](research/topics/dd2/global_proximal_solvability.md#dd3-global-coverage) 用整个区间的统一缺陷帽得到先验有界性，再调用适用的拓扑定理。其它足以证固定 \(c\) 覆盖的条件仍可独立使用。

<a id="f166"></a>
## F166 · 把存在正步长或负缺陷趋零读成任意小步长可收敛

- **尝试与断点**：让 \(\lambda\downarrow0\) 消去 DD1 或 DD2 中的近端参数。小步会同时减弱真残差提供的有利量；DD1 的线性残差窗中允许的负缺陷为 \(\lambda^2/(2\ell^2)\)，其本身趋零。
- **完整证据**：[C481](research/topics/dd2/parameter_selection.md#dd-parameter-small-step-examples) 的旋转与负径向叠加在所有参数下满域且给任意小步长真实扩张。另一个纯旋转例在所有逐步参数均严格收缩时仍能无限长。
- **可用替代**：[C479](research/topics/dd2/parameter_selection.md#dd-parameter-inversion) 对分段式反解，再同可解与留域条件取共同参数。某些 DD2 严格幂次下每个固定正步长可分别缩窗，参数值和可用窗口的量词仍须明确。

<a id="f167"></a>
## F167 · 严格增且无界不足以在所有下降目标处使用普通逆

- **断点**：把一般 DD2 的 \(\inf\{\rho:\psi(\rho)>c\}\) 直接写成 \(\psi^{-1}(c)\)，却只列连续、严格增与无界。若 \(c<\psi(0)\)，普通逆没有定义，而原严格超水平的下确界仍为零。
- **完整检验**：取 \(F=I,S=\{0\},\lambda=1,R=1,\psi(\rho)=1+\rho,\varphi(t)=3t/4,\Phi(t)=3t^2/16\)。所有近端步为 \(y=x/2\)，两条 DD 假设成立；\(r=3/4,z=0\) 的第三支恰满足分段门，但 \(\psi^{-1}(3t/4)\) 对 \(0<t\le1\) 未定义。
- **修正与保留**：全域连续严格增且无界的专门写法补 \(\psi(0)=0\)，或仅在目标属于其像时使用普通逆。一般原模及严格超水平定义保持，不给一般 DD2 增加零值或单调性假设。此处修的是解释性专门公式，不是主分段定理失效。

<a id="f168"></a>
## F168 · 用单一指数等价类判定 DD 实际尾长

完整原近端可在同一初值与同一径向历史下有三种不同的点行为；不同数据也能有完全相同的锐降距包络，却一边有实际无限尾、一边有共同有限尾。固定通常的一致范数后，连严格 DD2 证书的芽商也只有平凡拓扑。见 [C484](research/topics/dd2/index_quotient.md#dd-index-quotient-obstructions)。DD1 的同一锐比例类不能统一长度系数，[C483](research/topics/dd2/index_quotient.md#dd1-paired-index) 给在原自由完整类的准确系数。临界 DD2 若只取原模、缺陷主项的相对等价，[WR9–WR10](research/canonical/dd2_power_defect_finite_length.md#dd2-power-condition-weakening) 的对数例已经分离长度。可回收的路线是保留联合净余量及实际步支付，证书的商和物理原算子扰动各按自己的度量建立桥。

<a id="f169"></a>
## F169 · 将比例包的精确乘法转授任意原图复合

[完整角依赖模型](research/topics/dd2/dd_object_space.md#dd-object-phases)的两支在每两步使半径乘 \(1/4\)，而同一比例包的齐次代表可每步乘 \(2\)。两个原图的两步比例包也不同。闭比例包忘掉了下一步所处方向，只能在齐次饱和代表上把复合精确变成集合乘法；保半径的连续包仍需独立的径向可选择性。希望获得一般原图的精确复合，需要保留可拼接状态或同一宏步标签。

<a id="f170"></a>
## F170 · 用固定有限步的原范数下降或共同径向历史穷尽 DD 轨道

[C490](research/topics/dd2/topology_payoff.md#dd-angular-drift) 给一个固定完整连续单值算子，对任意固定范数、任意正整数步数和任意零邻域均有真实块扩张，然而方向积分认证共同有限长和原幂率。[C491](research/topics/dd2/topology_payoff.md#dd-length-phase-classification) 在共同真实残差、最佳有符号锚及径向律下，通过同一完整多值图实现稠密相反的长度相位。前者可恢复方向漂移势，后者须保留角步支付。这些例各按自己的完整原图和工作窗。

<a id="f171"></a>
## F171 · 固定参数的严格 DD1 收缩即蕴含近端覆盖

[C492](research/topics/dd2/degree_and_coverage.md#dd-degree-coverage) 在同一准确最优 \(L,\sigma\) 和任意强实际收缩下实现了所有次数。零次数类可缺像，也有满射者，且后者在保持共同 DD1 数据的紧开小扰动下会失去近端覆盖。[C493](research/topics/dd2/degree_and_coverage.md#dd-zero-slice-coverage) 用原图相对定向类及同伦零尺度防穿越恢复覆盖，弱 Minty 的 \(\eta C=1\) 处也会失败。

<a id="f172"></a>
## F172 · 从旧分段门或单一固定范数读取全部稳健半径

[C494](research/topics/dd2/sharp_residual_radius.md#dd-exact-robustness-radius) 给严格开类：原始欧氏距离有真正扩张边，保方向的闭测度仍能认证一整类原图的全部小窗轨道及准确误差半径。失去严格余量时，不能只从首项判断临界门的动力。[C495](research/topics/dd2/critical_angular_compensation.md#dd-critical-transport) 给二阶耗散与向量抵消的不同后果。

<a id="f173"></a>
## F173 · 把光滑目标的临界校正距离直接推广到高维超曲面

[C497](research/topics/dd2/smooth_target_geometry.md#dd-critical-curvature-gauge) 的逐边光滑法向势依赖曲率对切向方向没有散布。在非脐点，活跃异侧边的最坏二阶漂移至少为正的倍数乘主曲率差，阻断该势类的一般推广。带真实方向接续的多步判据仍开放。

<a id="f174"></a>
## F174 · 用全部参数的精确标量 DD 数据推断归一动力

[C498](research/topics/dd2/global_dynamical_expressivity.md#dd-global-scalar-profile-indistinguishability) 在有限维固定环境、共同强单调、固定设计步长精确距比与全部参数的准确联合标量数据下，保留任意紧流。原空间几何有限长度真实成立。单点收敛定理无法判断归一后的方向复现。解析/有限光滑的差异需明确选择所观察对象；[C499](research/topics/dd2/global_dynamical_expressivity.md#dd-gradient-radial-rigidity) 给凸梯度的全输入精确径向刚性。

<a id="f175"></a>
## F175 · 已知全空间 DD1 线性率即可判定会否越过一条边界

[C500](research/topics/dd2/convex_proximal_reachability.md#dd-native-convex-undecidable) 在固定可计算 \(C^\infty\) 全局强凸问题上，仅改变有理初值，固定开半空间的原精确到达即停机问题。其边界过极限点，信号可以任意小。已知几何尾严格排得掉离零点有正余量的迟到事件。

<a id="f176"></a>
## F176 · 用单根角度或误差范数代替实际输入的最近性

固定非单调完整图、同一真实图值和同一误差范数，两个方向可分别满足和违反同一距离比例。多根时实际输入最近点还可落在输出半径球外，把虚拟输入的缺陷锚直接当成实际输入最近点会误判。可保留的办法是同时用所有根与两个距离球的外部关系。单记录、零缺陷时，允许优化尺度的基线可追回重心方向门。真正的多记录分离须保留不同观测共享同一个目标集。[反例与修复](research/topics/dd2/directional_observations.md#dd-vector-distance-gate)。

<a id="f177"></a>
## F177 · 任意闭目标上的随机近端更新不能统一取均值

[C505](research/topics/dd2/randomized_observation_updates.md#dd-random-observation-simplex) 中任取一个确定点，包括任何随机策略的重心，都有一张相容完整图使其不降距。随机挑选同一批点则对所有图保证均方比 \(1/k\)。每个目标已知凸时可以用 Jensen 去随机化，改变的是相容类。

<a id="f178"></a>
## F178 · 环境位移球与观测包截面一般不同值

[C506](research/topics/dd2/randomized_observation_updates.md#dd-random-observation-ambient-ball) 在单位位移门给包内最优 \(1/2\)，环境两点策略至多 \(99/200\)。硬位移门改变了镜像下界。在任意余维可用锐乘性界量化这项损失。

<a id="f179"></a>
## F179 · 固定轨迹的认证次数不能作为任意内层查询下界

[C507](research/topics/dd2/observation_query_complexity.md#dd-observation-query-complexity) 的单记录下界需隐藏旧记录、真实热启动及强化模型。给初值和第一步后的状态即可还原旧向量。换用指定步长可在两次查询得到精确近端点，强锚界在第一条即可认证。该信息差不能直接解释不同求解器间的速度。

<a id="f180"></a>
## F180 · 小横向位移、内根覆盖及去方向的谱窗

[C509](research/topics/calibration/directional_reuse.md#calibration-line-index) 的多个临界事件可重合，任意小的横向位移仍可能改动全部行。输出全权重还需遍历输出本身。仅凭结构无法推出端到端加速。

[C510](research/topics/calibration/directional_reuse.md#calibration-secant-ellipsoid) 的严格覆盖门可与整段对偶根共存，闭覆盖在边界可出现外根射线。[C511](research/topics/calibration/directional_reuse.md#calibration-dd-matrix-gate) 的所有根包络不能只靠闭覆盖。用标量谱窗代替联合割线矩阵，可把同一误差向量的最坏距比从 \(1/\sqrt5\) 放宽到趋于 1。

<a id="f181"></a>
## F181 · 在连续残差模下总取一个固定的松弛比例

[阶梯模反例](research/runs/RUN-20261212-dd-critical-projection/reports/adversary.md)给一个连续单值完整图，具有仿射零集、线性量级的真残差模和有限的 \(\int_0^R r/b(r)\,dr\)。对每个固定 \(0<\alpha<1\)，可取有界初值使松弛轨道每次重复消耗同一陡阶的残差势差，导致无穷全长及切向振荡。光滑模下的确定中点证明不能删除控制残差急变的假设。全步自身的失败由 [C513](CLAIMS.md#c513) 的临界例给出；[C514](CLAIMS.md#c514) 的随机更新以实际全步支付模差。


<a id="f182"></a>
## F182 · 从无历史单步势界推出确定算法整体失败

[C515](research/topics/dd2/optimal_random_relaxation.md)的零系数只限制同一查询上、不带历史的固定 G 势下降。[F181](#f181)也只反驳固定欠松弛比例。二者都不排除以可观察历史存量支付当前步。[C516](research/topics/dd2/deterministic_memory.md)给无需额外查询或未知模数值的确定反证，使用的是 E=d²+U²/2；首步 G 可能完全没有下降。不能把该结果包装成残差保护更新的形式首创，SuperMann 已有直接算法先例。反向的量词也不能混用：C517 的任意位置确定查询固定图可依赖确定规则，先固定随机种子后建图并不产生随机算法的同一模型最坏期望下界。


<a id="f183"></a>
## F183 · 逐尺度严格和多项式性单独保证无限长 PPA 点收敛

[C518](research/topics/dd2/polyhedral_point_convergence.md#dd1-polyhedral-vanishing-margin) 的 α=2 完整图给逐尺度 σ(t)<T、原线性真残差和严格 DD2 曲线，仍可有界不点收敛；≤T 更有一维二周期。[C519](research/topics/dd2/matrix_point_convergence.md#dd2-matrix-rank-point-convergence) 的 m=3、A=R 是多项式、零缺陷、仿射零面、全域唯一完整近端和不变柱窗，残差幂指数 1/3，仍持续绕圈。故只删长度门、只把统一严格改为逐尺度严格，或只加多项式/半代数性，都不是一般答案。有限多面体目标加幂余量 α<2、指定族的有限矩阵秩条件分别是已证的结构答案；不能把它们的范围省略。上述反例不反驳原严格 DD1。

<a id="f184"></a>
## F184 · 给任意闭解集仅重画原 DD1 单步标量曲线

[C523](research/topics/dd2/one_step_point_convergence.md#dd1-one-step-indistinguishability) 在同一闭 S 上给逐输入同标量的两张完整闭图。一图全部点收敛且有实际无限长轨道，并通过论文的两步门，另一图存在逃逸选择。任意 L,D 下由原两支许可的非可和下降距离列都有逃逸实现，故仅改两标量控制量的关系无法在该类同时给点收敛与无限实际长度。闭凸类见 [C522](research/topics/dd2/one_step_point_convergence.md#dd1-one-step-convex)。

<a id="f185"></a>
## F185 · 从多值完整输出共轭断言给定坐标仿射

目标一 RUN 的 T1-v1 曾尝试由单零点、光滑双 Lipschitz 坐标及全部正步长的完整输出共轭推出该坐标仿射。此精确版本被反例否定：取完整关系 F=A=N_{\{0\}}，所有预解均恒等于零；任意固定零点的非仿射光滑双 Lipschitz 坐标，例如 h(x)=x+sin(x₁)e₁/2，都满足完整输出共轭。输出的整个集合相等不能自动固定每个图值在不同步长下的对应。该反例否定给定坐标的刚性，没有否定仿射见证本身的存在。

[原断言和修订版 T2](research/runs/RUN-20261226-metric-geometry-direction/reports/translator.md)、[构造席独立核验](research/runs/RUN-20261226-metric-geometry-direction/reports/cross_constructor.md)及[反驳席范围审查](research/runs/RUN-20261226-metric-geometry-direction/reports/cross_adversary.md)保留精确合同。T2 增加逐图值条件后是新的研究对象，暂留 RUN，不把修补版偷换为原多值断言。主线规范 C530–C532 限定全域单值原场。

<a id="f186"></a>
## F186 · 从不可单调化推出所有近端法失败，或从曲例推出曲率必要

[C535](research/topics/intrinsic_monotonization/riemannian_ppa.md#critical-rotation) 对同一场 F=−I+J、同一步长 λ=1，给出任意光滑度量都不能单调化，却在双曲度量下有全域唯一、从任意初值收敛的实际黎曼 PPA。普通欧氏步为四周期。另一个保持原 F 的完备平坦扭转度量也恢复收敛。因此任意度量单调化的障碍只限制相应的单调机制；单个欧氏步失败不等于所有平坦方法失败，曲度量成功也不证明曲率不可替代。

<a id="f187"></a>
## F187 · 用全局渐近稳定和虚轴半单谱判定一般单调化

[C536](research/topics/intrinsic_monotonization/degenerate_rotation.md#degenerate-rotation) 的 F=|x|²x+(1+b|x|²)Jx 对每个 b 都有 −F 的全局渐近稳定零点，DF(0)=J 均为半单纯虚谱，但任何原点邻域的任意光滑度量单调化恰需 |b|≤√3。线性必要谱条件和全域吸引不足以处理非双曲情形；这不反驳 C533 的正强单调率或双曲零点结论。

<a id="f188"></a>
## F188 · 用全部零点 Taylor 数据与全局渐近稳定判定一般光滑单调化

[C540 的无限阶对照](research/topics/intrinsic_monotonization/focus_flow_invariant.md#focus-first-jet)给 F_j=Jx+e^{-1/s}x+j e^{-1/(2s)}Jx，s=|x|²，j=0,1，指数项零点取零。两场全域 Lipschitz、双向完备、负流全局渐近稳定，原场与每个固定时间流在零点的全部 Taylor 数据相同。j=0 有完备平坦及负曲率单调度量；j=1 在任何零点邻域均无光滑单调度量。旋转平均后的应变首项有严格负特征值。因此仅由全部 Taylor 数据、稳定性和无周期轨道无法完成光滑类分类。此结论不否定包含完整函数芽信息的可能不变量。

<a id="f189"></a>
## F189 · 将有限阶旋转障碍通过理解为曲率必要

[C536 的全域平坦构造](research/topics/intrinsic_monotonization/degenerate_rotation.md#complete-flat-rotation)对同一完整旋转类给出：局部任意度量障碍通过时，也有全域完备平坦度量。曲率不可替代须另证；[C537–C538](research/topics/intrinsic_monotonization/flat_curved_boundary.md)在同一 R²/R³ 上排除所有完备平坦度量，[C539](research/topics/intrinsic_monotonization/curvature_budget.md#zero-line-curvature)还强迫零线某点负曲率。完备性不可删，且单调化/非扩张障碍不意味着算法不收敛。


<a id="f190"></a>
## F190 · 从更强零锚不等式推全类加速，或用有限图 SDP 代替全域 oracle

[C541](research/topics/weak_minty_complexity/explicit_phase.md#wm-span-hard-chain)的唯一零点困难链甚至满足 <F(x),x−x*>≥||F(x)||²/L，却给全部自适应跨度输出 Ω(1/N) 平方残差。故增强到此正锚常数仍不能替代两点几何。有限图上的 Lipschitz/锚条件不自动给全域同时插值；本轮用直接全局算子实现下界，小 N 网格不承担渐近推断。固定算法的 SDP 最坏界也不是全部算法的 minimax 下界。

<a id="f191"></a>
## F191 · 把任意大精确预解当成等成本点查询，或遗漏势中的历史差项

[C542](research/topics/weak_minty_complexity/resolvent_budget.md#wm-budget-rate)表明精确预解无界步长单次即可达任意残差精度，而以 F 查询近似该端点已需 Ω((λL)²)；不固定步长资源时，单说 PPA 的 1/N 与 1/N² 相变不成立。一般 Lipschitz WMVI 在临界点外还可能漏掉完整预解输入，不能默许 oracle 处处存在。

C541 记忆势早期非负性曾使用 z_k=y_{k−1}+(a−s)g_{k−1}，漏去 −a(g_{k−1}−g_{k−2})。一维 G(y)=y 即反驳该恒等式。正式证明已改为当前合法状态的精确平方分解，不再调用被否定的历史式；四条符号恒等式已复算。

<a id="f192"></a>
## F192 · 把单块临界停滞与普通零链相乘，或误认 δ⁻² 为信息论代价

正交移位/上 Hessenberg 单块可以把常残差区延至 N≈δ⁻¹，但 (1−δ/2)^N 与旧 1/N 下界只能取最大值，不能直接相乘。仅把每块首行换成门也会使后块出现 −Aε+τε² 的负 WMVI 余量；重复足够多块即破坏全域锚条件。[明确反例](research/runs/RUN-20261226-weak-minty-acceleration/reports/adversary.md#wm-joint-lower-v2)已给全链论证。[C543](research/topics/weak_minty_complexity/joint_regime.md#wm-joint-minimax)改用正规块的 D=I−AᵀA 余量支付门宽变化，并由对称截断保留逐块非负 WMVI。公开点值上界 δ⁻¹/N 还表明 C541 的 δ⁻² 只属于该充分证书，不是全算法 minimax 下界。

<a id="f193"></a>
## F193 · 从正交不变性直接推出任意点随机下界，或删除精确小泄漏

单纯旋转C543-v1不足：无界查询可放大隐藏投影，未激活块仍返回非零线性信息；精确oracle下任意算法可重标度或不连续利用该信息。把原截断强制为s=−1还产生−ε(1−ε)c+τε²||Az||²<0的逐块WMVI余量，足够多相同块可破坏全域锚条件。[独立反例及条件揭示](research/runs/RUN-20261226-weak-minty-acceleration/reports/adversary.md#wm-blackbox-adversary-v3)已给完整断点。[C543-v2](research/topics/weak_minty_complexity/blackbox_joint.md#wm-blackbox-joint)保留副本等变映射的全部值，每次新增逆像的整行空间均纳入揭示，再以归一化门精确关闭后继信息；不以小范数误差冒充相同历史，也不让实例依赖算法实际种子。

<a id="f194"></a>
## F194 · 反用单纯形Jensen、硬设满维正曲率，或宣称胜过全部一维信息

[C544](research/topics/multidimensional_mdph/simplex_master.md#simplex-master)的Jensen在重心给距离下界，非上界；S={−1,1}即排除反向。外推必须用非负重心反解顶点，或使用单侧支持／平衡流量。[C545](research/topics/multidimensional_mdph/curvature_obstructions.md#curvature-obstructions)又表明满维开放窗上K必须杀掉全部活动法向；普通弯曲曲线／曲面没有公共平移方向时K=0。不能把2D圆周或3D球面上的满秩K≻0作为算例。最后，任意方向最优标量信息可逐弦支配统一矩阵；本轮严格分离针对固定物理轴、同列对角或一个共同秩一证书。EG+双曲面例亦可由已知变度量理论覆盖，不登记为世界新算法门。惯性当前旧点最近锚条件不能替换成预测输入锚或原固定零锚WMVI。

<a id="f195"></a>
## F195 · 用三个坐标的行为代替四参数联合行为，或把原始可达省成形式更新

[C550](research/topics/multidimensional_mdph/four_block_admm.md#admm-four)在同一非凸ADMM上给出：δ=.30时每个λ_i固定为1的三维中央截面均可收缩，完整四维参数盒却失败；两种冻结符号律的任意三个固定坐标全过程同分布，仍可分别逐路径局部收敛与正概率有限步离管。这不是所有任意三维线性投影都相同，也不是逐步重新抽符号的同一概率结论。裸奇偶边际构造本身经典，算法分离由原近端、图约化及有限前缀证明承担。

同一模型也排除把四维正定K外推到整个解集：共线输入会使四维列空间含径向，统一PSD证书只能为零；正定矩阵仅在非共线开角域。等参ℓ=.5还有非零点一步落入原点驻点，故全局驻点收敛不能写成全局极小点收敛。C548/C549的图条件亦不由形式递推自动获得；单个固定零锚不能直接替代最近锚，C549中心锚位置是ξ而非x。

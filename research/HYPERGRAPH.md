# 数学关系超边图

本图从 [graph.json](graph.json) 生成；运行 python3 research/build_graph.py 同时生成本页和 [交互 HTML](map.html)。每条边的输入是**合取**；范围、版本及证据状态不可省。节点链接进入重构的数学模块，原始证据见 [SOURCES.md](SOURCES.md)。

关系 conditional 带有额外前提，open 是目标而非证明，limits 是反例或边界；necessary 和 sufficient 分别对应纤维分类的两个方向；sharpness 只给声明范围内的下界见证。

## 定义

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E01 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D02 · 全对 RL 与指定尺度](foundations.md#d02) | equivalence → [D03 · Cayley 表示](foundations.md#d03) | 同图块、同 λ、同输入对尺度；**代数可复核** |
| E101 | [PD-CAYLEY · Cayley 与成对能量等价式](canonical/parameter_dictionary.md#pd-cayley) | conditional → [CG-CLOSURE · 闭图当且仅当 Minty 自然域闭](canonical/closed_graph_minty_domain.md#cg-closure) | 同一非空 G⊂H×H，H 完备，固定 λ>0；每对输入差<R 的图点满足 ω(0)=0 且 ω(t)→0 的全对模。剪切图的闭包是延拓 Cayley 的 pullback；G 闭 iff M_+(G) 闭。；**C58 近对角线模与闭包独立证明；正尺度跳跃模不自动延续原常数** |
| E102 | [CG-CLOSURE · 闭图当且仅当 Minty 自然域闭](canonical/closed_graph_minty_domain.md#cg-closure) | conditional → [CG-COVERAGE · 闭图与稠密输入域合取给满覆盖](canonical/closed_graph_minty_domain.md#cg-closure) | 同一图块另证 G 闭且 D=M_+(G) 在整个 H 稠密，才由 D 闭推出 D=H。单独闭图无 coverage；图块结论不排除完整图其他输出。；**C58 直接推论；边界取闭 G=[0,1]×{0}，见 F16** |
| E103 | [PD-RESIDUAL · 真残差与选中值的方向](canonical/parameter_dictionary.md#pd-residual) ∧ [RW-OBJECT · 真残差窗口与可评价邻域量词](canonical/residual_window_bridge.md#rw-object) | conditional → [RW-POSITIVE · 正阈值一般 gauge 的缩邻域桥](canonical/residual_window_bridge.md#rw-positive) | 同一完整 F 和 S=F^-1(0)∋ubar；有限非减 ψ:[0,η) 且窗口 EB 对全部 r_F(u)<δ 成立；另需 0<δ<η 与 ψ(δ)>0。V=U∩B(ubar,ψ(δ)) 上对所有 r_F(u)<η 得同一 EB；定义域外不得擅用 ψ。；**C59 正阈值直接证明；正幂是特例，条件只充分** |

## 收敛

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E02 | [D02 · 全对 RL 与指定尺度](foundations.md#d02) ∧ [COV · 图块 coverage 与最近零点图](rleb_ppa.md#cov) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) | implies → [R01 · 一步能量、步长、输出界](rleb_ppa.md#r01) | 实际输出、最近解点均在图块；真残差 EB；**C02-v2 单值图块一步式已在 R01 自足重构；原稿其余范围 candidate** |
| E03 | [R01 · 一步能量、步长、输出界](rleb_ppa.md#r01) ∧ [CMP · 统一兼容 κ<1](rleb_ppa.md#cmp) ∧ [LOC · 留域预算与闭零集](rleb_ppa.md#loc) | implies → [R02 · 局部 PPA 有限长度](rleb_ppa.md#r02) | 局部 J_{𝒢} 轨道；完整 J_{λF} 另需 FULL；**C02-v2 单值图块归纳已在 R02 自足重构；完整 J_{λF} 另证** |
| E04 | [R01 · 一步能量、步长、输出界](rleb_ppa.md#r01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) ∧ [LOC · 留域预算与闭零集](rleb_ppa.md#loc) | implies → [R03 · 能量证书与临界阈值](rleb_ppa.md#r03) | 保留R01全部前件，初值x⁰∈U_R且d₀≤R；ψ连续严格增、R≤ψ(t̄)、q_E<1、能量分支留域预算；**S19 稿内证明** |
| E05 | [R04 · signed-Schur 跨支验证](rleb_ppa.md#r04) ∧ [SG-POWER · 幂次预算、同修正坐标匹配和双边锐性](canonical/signed_schur_growth.md#ss-power) ∧ [COV · 图块 coverage 与最近零点图](rleb_ppa.md#cov) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) ∧ [CMP · 统一兼容 κ<1](rleb_ppa.md#cmp) ∧ [LOC · 留域预算与闭零集](rleb_ppa.md#loc) | conditional → [R02 · 局部 PPA 有限长度](rleb_ppa.md#r02) | 同一 λ、同一有限维图块和初始轨道领圈：R04 的 signed-Schur 表示须另有幂次预算/输入直径以给 R01 所用的全对 γ,L；再合取最近零点图锚与 coverage、全部实际输出的真 EB、对每个小 t 的 κ<1 兼容、闭 S 与长度留域。完整 J_λF 另须该轨道区域全纤维排他；Schur 几何单独不推出 R02。；**C117/C118-v2 的条件验证器，空白接收补齐 COV 与幂次门** |
| E06 | [COV · 图块 coverage 与最近零点图](rleb_ppa.md#cov) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) ∧ [GM-RL · 同图块一般模的全对条件](canonical/general_modulus_dynamics.md#gm-data) ∧ [GM-CMP · 一般模同尺度兼容与真残差域](canonical/general_modulus_dynamics.md#gm-one-step) ∧ [GM-LOC · Dini 连续长度预算与严格留域](canonical/general_modulus_dynamics.md#gm-dini-length) ∧ [DIN · Dini 与全部几何采样等价](canonical/general_modulus_dynamics.md#gm-dini-length) | conditional → [R05 · C09 一般模同图块有限长度](canonical/general_modulus_dynamics.md#gm-dini-theorem) | C09：同一有限维F/S/图块/U/λ/R；闭非空子零集、每输入最近零锚/coverage、尺度R全部点对ω、每实际输出真残差EB及gauge域、全部小t直接κ兼容、Dini和初值严格ℓω预算，共同给唯一图块轨道留域有限长；不授予完整J。；**derived-checked / GM1–18 完整规范证明与独立空白接收** |
| E25 | [R01 · 一步能量、步长、输出界](rleb_ppa.md#r01) ∧ [GROW · 真实残差幂增长](rleb_ppa.md#grow) | conditional → [CMP · 统一兼容 κ<1](rleb_ppa.md#cmp) | a<γ 自动小尺度；a=γ 要 λm>L/2；a>γ 此标量测试失败；**S19 residual growth** |
| E26 | [R01 · 一步能量、步长、输出界](rleb_ppa.md#r01) ∧ [GROW · 真实残差幂增长](rleb_ppa.md#grow) | conditional → [R03 · 能量证书与临界阈值](rleb_ppa.md#r03) | a=γ 的能量阈值 λm>L/√2，另一充分证书；**S19 能量分支** |
| E27 | [SCHUR · 反向 Schur 定向与全纤维排他](rleb_ppa.md#schur) | conditional → [R04 · signed-Schur 跨支验证](rleb_ppa.md#r04) | 历史摘要：同一切向输入球的反演、两侧相反凸增长及统一导数界只认证所表示图；完整纤维还需 U 上 (SS-13)，精确合取见 E184/E185。此边本身不供 R02 的最近零锚和幂次 RL。；**S19 条件验证器；C117-v2 将表示图与完整图分版本拆开** |
| E184 | [SG-OBJECT · 双支接缝及闭参数域上的图包含](canonical/signed_schur_growth.md#ss-object) ∧ [SG-TANGENT · 同一 Q 的强单调切向反演与导数界](canonical/signed_schur_growth.md#ss-object) ∧ [SG-SIGN · 凸严格增长且两侧相反定向](canonical/signed_schur_growth.md#ss-object) | conditional → [SG-GROWTH · 切向球内覆盖、无碰撞与全对模](canonical/signed_schur_growth.md#ss-growth) | 有限维 n≥2、同一 λ>0；参数化在 Q 邻域 C¹ 但图包含只要求 Q；同一 Q 上公共接缝、强单调切向、Schur 导数界、两侧相反凸严格增长及 0<r<μR−HT 全部合取，得 U 的输入覆盖，以及切向输入 B_r 内任意所表示图点对的无碰撞与 ω(d) 反射模（表示图点可在 U 外）。向完整 J_λF 的纤维转移则仅限 U，切向球外的表示图点对没有此证书。；**C117-v2 从 S19 主定理独立修订证明，敌对审查通过；原文邻域图包含歧义保留** |
| E185 | [SG-GROWTH · 切向球内覆盖、无碰撞与全对模](canonical/signed_schur_growth.md#ss-growth) ∧ [SG-FIBER · 领圈 U 上完整图与表示图同纤维](canonical/signed_schur_growth.md#ss-growth) | conditional → [R04 · signed-Schur 跨支验证](rleb_ppa.md#r04) | 只在开输入领圈 U 内用 G∩X⁻¹(U)=G_rep∩X⁻¹(U) 识别所需图块 J_G；完整 J_λF 还须取 G=gph F 核全部纤维。若要接 R02，另证同一零集的真实输出 EB、最近零点图锚、严格兼容与留域；本边不直接推出轨道收敛。；**C117-v2 SS-13 完整纤维排他门；S19 R04 的范围修正** |
| E186 | [SG-GROWTH · 切向球内覆盖、无碰撞与全对模](canonical/signed_schur_growth.md#ss-growth) ∧ [SG-POWER · 幂次预算、同修正坐标匹配和双边锐性](canonical/signed_schur_growth.md#ss-power) ∧ [SG-MODEL · 原生平方根完整二值图 (SS-33)](canonical/signed_schur_growth.md#ss-square-root) ∧ [SG-FIBER · 领圈 U 上完整图与表示图同纤维](canonical/signed_schur_growth.md#ss-growth) | conditional → [SG-SQRT · 平方根完整原生图及独立真残差](canonical/signed_schur_growth.md#ss-square-root) | 此边只针对指定完整平方根原生图 (SS-33)：在 U 逐个反演 ±4y 排尽完整纤维，h±=4t²，另核同修正输入的输出匹配。得到输入直径 D 上半阶有效常数与收缩领圈的最大指数 1/2、渐近锐系数 2；真残差 y≤r_F²/4 由两图值最小化独立证明。一般幂次证书不推出该特定原生图。；**C118/C119-v2 S19 幂次、matched-jet、平方根各自重构和逆向核验** |

## 反例

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E07 | [LOG · C10 完整对数图的精确 Dini 门](canonical/general_modulus_dynamics.md#gm-log-object) | limits → [R05 · C09 一般模同图块有限长度](canonical/general_modulus_dynamics.md#gm-dini-theorem) | C10：同一个每a>0完整对数双支图与λ=1完整prox；a≤1且非零法向初值时距集合仍每步1/4，但切向发散；a>1恰有限长。这里只限制删Dini的推理，不反驳C09合取定理或任意非Dini模。；**derived-checked / GM26–39 全图与全部参数/正负初值证明** |
| E28 | [COLLIDE · 逐支正则但跨支碰撞](rleb_ppa.md#collide) | limits → [R04 · signed-Schur 跨支验证](rleb_ppa.md#r04) | 逐支正则不能替代跨支定向；**S19 collision 反例** |
| E30 | [STOCH · 期望距离收缩与路径 Dini 步长](holder_structure.md#stoch) ∧ [POLISH-GAP · 拓扑 Polish 不保指定度量完备](holder_structure.md#polish-gap) | refutes → [STOCH-LIMIT-V0 · C12-v0 仅拓扑 Polish 的空间内极限断言](holder_structure.md#stoch-limit-v0) | 仅反驳 C12-v0 把拓扑 Polish 当作给定度量完备的空间内极限断言；X=(0,2) 通常距离，有限长度而极限在空间外。C12-v1 的完备度量假设未受反驳。；**本轮显式反例** |
| E32 | [F03 · 图块外额外输出反例](solution_selection.md#f03) | refutes → [FULL-AUTO-V0 · 旧 A1–A4 自动推出完整 resolvent 一致（错误）](solution_selection.md#f03) | F(u)={u,-u} 的同一完整关系与指定图块满足局部 A1–A4，但 J_G(0) 单值、J_F(0) 全实线；仅反驳旧版「A1–A4 自动授予完整纤维一致」的无条件升级，不反驳 FULL 作为另证的充分门。；**显式反例** |
| E39 | [C-NONAMEN · nice 非 amenable 边界例](cone_markov.md#c-nonamen) | limits → [C-UNIV · 顶点系统普遍 MSCQ](cone_markov.md#c-univ) | 来源的 proper nice 非 amenable 锥与一个冻结 CRSC 线性系统据报失 MSCQ，显示 nice 单独不能保证所有系统 MSCQ；这限制普遍命题缺全锥 amenability 的旧读法，不反驳 E38 附完整前件的候选结论。反例原证明仍按来源报告范围。；**source-report；非 amenable 反例/构造路径未在规范层独立重算** |
| E40 | [M-FALSE · C144 原 OT 快率假零](topics/random_markov/compact_residual_boundaries.md#crb-false-zero-object) | refutes → [FAST-EB · 快混合必有原 Ψ exact-zero](cone_markov.md#fast-eb) | C144：固定正方形、公平投影及原输入 OT 最优计划；每律一步平稳，但同一相关见证在每个 π̄ 邻域 Ψ=0、距全部不变律=t>0；最近和实际极限锚各有最优零残差计划，不是 C71 放松 OT。；**C144-v1 完整规范对象与所有目标距离的独立证明；derived-checked** |
| E41 | [M-NOPOWER · C143 exact-zero 快率无正幂 EB](topics/random_markov/compact_residual_boundaries.md#crb-object) | refutes → [POWER-EB · exact-zero + 快率必有正幂 EB](cone_markov.md#power-eb) | C143：固定 B5–B6 一个紧可数系统与原 Ψ；全域最优运输分解、attained exact-zero、严格一般 gauge、全部初值全部时间的统一几何尾及律空间长度；同序列趋 δ₀ 并对每个 q>0、K≥0、r>0 否定局部正幂 EB，不反驳有限状态 C15。；**C143-v1 B13–B28 完整独立重构及有理证书；derived-checked** |
| E52 | [Q-ORACLE · 无界域有限确定性总查询](range_finite_data.md#q-oracle) | implies → [Q-NOGLOBAL · 有限 transcript 无全空间认证](range_finite_data.md#q-noglobal) | 两张全局 Hölder 图在有限自适应查询上同 transcript、远端分离；**S23 不可区分反例** |
| E187 | [SG-GROWTH · 切向球内覆盖、无碰撞与全对模](canonical/signed_schur_growth.md#ss-growth) | limits → [SG-FIBER · 领圈 U 上完整图与表示图同纤维](canonical/signed_schur_growth.md#ss-growth) | (SS-42) 缺负支相反定向会同输入双图点碰撞；(SS-43) 若删凸性则同支预算失效；(SS-45) 给满足表示图全部导数界却另添完整纤维的点。三种失败机制不同，不能由局部分支规则自动授予全纤维排他。；**C117-v2 的反例范围；源 S19 collision 与新全纤维加点检查** |
| E195 | [FP-OBJECT · 同一目标的全局 prox 与指定选择核](topics/random_markov/proximal_selection_seam.md#ps-objects) | refutes → [FP-FIBER-V0 · C62-v1 有限纤维正选择被误授全部纤维（错误）](../CLAIMS.md#c62-v1) | C62-v1 只对有限多值纤维的成员要求正概率，却对所有输入断言 A_K={x:Pλf(x)={x}}；f(y)=-y²/2 于 [-1,1]、域外 +∞，P₁f(0)=[-1,1] 且 K(0)=δ₀。主平稳律吸收等价不受影响；修补纤维等式须每个完整纤维有限且逐成员正概率。；**F37 逐输入完整纤维反例；旧复合 C62-v1 refuted、C62-v2 条件修补** |
| E196 | [NA-OBJECT · 非孤立零集的输入与输出最近点家族](canonical/nonisolated_alignment.md#na-object) | refutes → [NA-COMPOSE-V1 · C49-v1 未限制指数的包络求值（错误）](../CLAIMS.md#c49-v1) | F38 的完整实线关系和指定 J：θ=-1 的 A(r)≤(1/8)r^-1 且端点 gauge 门成立，但更小 r 的 ψ(2K/r) 越出 [0,3)；只反驳 C49-v1 包络范围，不反驳逐点 NA-3 或 C49-v2 正指数版本。；**F38 显式定义域反例** |
| E197 | [NA-OBJECT · 非孤立零集的输入与输出最近点家族](canonical/nonisolated_alignment.md#na-object) | refutes → [NA-SHARP-V1 · C50-v1 固定小步强制 B=1/λ（错误）](../CLAIMS.md#c50-v1) | F38 同一对象的 θ=0 序列满足同序列三正比值、固定小步与 ψ=o(t)，但 t_n→5/4，B=5/4≠1/λ；只反驳 C50-v1 的 B 断言，乘积公式保留，C50-v2 显式要求 t_n→0。；**F38 同序列归一化反例** |

## 结构

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E08 | [H01 · 全局 RL 与固定参数 maximal](holder_structure.md#h01) ∧ [LIFT · 二次 excess 与全 Hilbert 正交提升](canonical/global_shadow.md#gsh-lift) | implies → [H02 · C03 同一强单调正反影子](canonical/global_shadow.md#gsh-shadow) | C03：非空完整图在任意实 Hilbert（允许非可分）满足全对全尺度固定 λ,L,γ；任意指标集正交提升+准确 Hilbert Lipschitz 扩张+双 Banach 给同一个正反影子，显式常数、任意维统一锐性；指定锚另有因子1。；**derived-checked / GSH-1–22 完整规范重构和独立逐式接收** |
| E09 | [H01 · 全局 RL 与固定参数 maximal](holder_structure.md#h01) ∧ [PROPER · 有限维全纤维非空与 properness](canonical/finite_fiber_classification.md#ff-coercivity) | necessary → [H03 · C04 有限维完整纤维分类](canonical/finite_fiber_classification.md#ff-classification) | C04 必要性：固定参数 graph-maximal、n≥1有限维；Cayley满域、明示Brouwer闭球全目标、proper给全部非空紧双向纤维，再用全对同输入/同输出直径比较；不输出degree数值。；**derived-checked / FF1–12 必要性** |
| E10 | [FIX · 任意紧集同常数完整 fixed-set](canonical/finite_fiber_classification.md#ff-fixedset) ∧ [D03 · Cayley 表示](foundations.md#d03) | sufficient → [H03 · C04 有限维完整纤维分类](canonical/finite_fiber_classification.md#ff-classification) | C04 充分性：每个有限维非空紧K、diamK≤R（正向门R/λ），FF13–25凸包余量、正bump和正权一致级数完整实现fixedset；全域Cayley±重建给各自某个同参数图极大关系及整个纤维。；**derived-checked / FF13–27 同常数实现与全部双向纤维** |

## 交叉限制

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E11 | [R05 · C09 一般模同图块有限长度](canonical/general_modulus_dynamics.md#gm-dini-theorem) ∧ [GM-RL · 同图块一般模的全对条件](canonical/general_modulus_dynamics.md#gm-data) | implies → [RET · C11 连续极限回缩与局部同伦](canonical/general_modulus_dynamics.md#gm-retraction) | C11：C09同一全部前件；连续ℓω精确剩余预算使O={d<R,ℓω(d)<dist(Uc)}开放前向不变，整个O统一尾≤ℓω(κ^kR)，同图块全对连续给连续极限回缩至S∩U；小邻域W→V在V内同伦，不声称W自身可缩。；**derived-checked / GM19–25 完整证明；不需额外完整纤维或完整零集** |
| E12 | [H03 · C04 有限维完整纤维分类](canonical/finite_fiber_classification.md#ff-classification) ∧ [RET · C11 连续极限回缩与局部同伦](canonical/general_modulus_dynamics.md#gm-retraction) | limits → [OB-TOPO · 非局部可缩零集的合取收敛障碍](canonical/general_modulus_dynamics.md#gm-local-contractibility) | C04任意紧零集实现不附C09/C11条件；C11在同一局部合取上强制GM24的局部同伦量词。因此非局部可缩零集附近这些附加条件不能全部成立；不是H03与RET矛盾。；**derived-checked / FF26–27 与 GM19–25 的条件边界** |
| E21 | [C-MSCQ · 原锥残差 MSCQ](cone_markov.md#c-mscq) ∧ [D01 · 完整图、真残差与图剪切](foundations.md#d01) | conditional → [D04 · 真实 EB 与 gauge](foundations.md#d04) | 需额外 d(G(x),C)≤χ(r_F(x)) 与同一零集；**尚未建立的一般桥** |
| E24 | [M-COND · 二进制守恒边缘、Wν 与条件残差 R](topics/random_markov/conditional_refresh.md#cr-binary-object) ∧ [M-PSI · 同步 OT 残差 Ψ](cone_markov.md#m-psi) | limits → [OB-RES · 条件残差不可代入同步 OT 能量](cone_markov.md#ob-res) | 条件残差不能直接替换同步 OT 残差；需同一耦合和回耦损失控制；**显式两 bit 障碍** |
| E44 | [M-MOMENT · C126 全有限支撑律的精确矩门](topics/random_markov/moment_recoupling.md#mr-moment) | limits → [MOMENT-LIFT-GAP · 小质量矩提升须满足 pq≤r](topics/random_markov/moment_recoupling.md#mr-moment-gap) | C126：同一非负有限 e,c 有共同零点及正 excursion；全部有限支撑律的同 K 矩界需要逐点界与 pq≤r。Markov law-space 必要性另需 R^d 核与 Wp 母空间、所有目标律 I⊂Pp(S)、π∈I 平稳及残差零值、a∈R^d 的正输出距离，并在含稀释律的整个 Wp 邻域对 d(μP,I) 断言；相对 Pp(S) 邻域还须 a∈S。不否定任意残差。；**derived-checked / MR1 及小质量更新证明** |
| E87 | [DC-GAP · 全对 RL 加真 EB 不给输入覆盖](topics/path_dynamics/discrete_coverage.md#dc-gap) | limits → [COV · 图块 coverage 与最近零点图](rleb_ppa.md#cov) | GX-074 反驳 D02∧D04→零点输入球 coverage 的无条件跳跃；COV 在局部 PPA 中仍须独立假设，不能改变目标 S=K。；**本轮紧图反例；非对已有 coverage 定理的反驳** |
| E94 | [MA-LIMIT · 固定锚与集合收缩的反例边界](canonical/moving_anchor_reflection.md#ma-limit) | limits → [MA-REFLECT · 移动零点锚的渐近反射比](canonical/moving_anchor_reflection.md#ma-reflect) | S=R×{0}、y=(1,0)、w_n=(1/n,1/n)、p_n=y；移动锚缺陷零，但固定 p0=0 相对缺陷→2，且两侧到 S 距离相等。不可升级为固定锚或集合收缩。；**本轮完整图值与距离直接计算** |
| E97 | [NB-OSC · 振荡分支的锚定/全对分离](canonical/named_branch_local.md#nb-oscillation) | refutes → [OB-NB-ALL · 锚定收缩必有全对线性 RL（错误）](canonical/named_branch_local.md#nb-oscillation) | 完整 R 上 λ=1、T(x)=x[3/10+sin(x^-2)/10]；锚 γ=1,L=3/5、真 EB 2/3、实际距离至多 2/5，却无任意零邻域全对线性 RL；只阻断锚定→同指数全对升级。；**新构造，全部原像残差下界与 Cayley 导数独立计算** |
| E100 | [AV-GAP · 完整多值零集未被图块零锚覆盖](canonical/all_pairs_verifier.md#av-gap) | refutes → [OB-AV-ANCHOR · 全对图块加 coverage 自动给完整零集锚（错误）](canonical/all_pairs_verifier.md#av-gap) | 完整 F(y)={0,y}、图块 G={(y,y)} 在 R 上全对 L=0 且满 coverage；S=R,S_G={0}，非零输入 d(x,S)=0 而 Tx=x/2。缺的是零锚保距离，完整排他也独立失败。；**新反例，全部完整纤维与两种零集直接核算** |
| E104 | [RW-FLAT · 闭图扁平 gauge 的窗口反例](canonical/residual_window_bridge.md#rw-flat) | refutes → [OB-RW-NEIGH · 一般窗口 EB 自动成为邻域 EB（错误）](canonical/residual_window_bridge.md#rw-flat) | 完整闭图 F(0)={0,1},F(u)={1} (u≠0)，S={0}、ψ(t)=max(t−2,0)、δ=1/2；窗口只检验零点，但任意邻域有 r_F=1 且 ψ(1)=0<\|u\|。不附加全对 RL。；**C59 边界反例，完整图与全部纤维直接计算** |
| E107 | [DR-TAN · GX-069 切触 DR 的半阶真残差](topics/examples/dr_tangency_transversality.md#dr-tangent) | refutes → [OB-DR-STRICT · 半阶 EB 自动给统一一步严格距离收缩（错误）](topics/examples/dr_tangency_transversality.md#dr-tangent) | z_s=(s,−s²)→0 时 d(Tz_s,S)=d(z_s,S)>0；虽有全邻域半阶 EB，任何统一 ρ<1 的一步距离比均失败。；**C60 精确取等序列** |
| E121 | [SME-POWER · 幂次最坏矩与同变量复合](topics/random_markov/scalar_moment_envelope.md#sme-power) | limits → [OB-AGGREGATE · 分开矩聚合的临界失相关障碍](../FAILED_ROUTES.md#f24) | 0<γ<1、q>1、γq=1、0<t<R：分开最坏包络与先复合的最坏上界比 (R/t)^(1−γ)；各自锐的极值分布未必相同。并非证明任何物理随机轨道发散。；**F24 的定量失相关见证** |
| E122 | [SME-OBJECT · 硬支持下所有概率律的矩提升对象](topics/random_markov/scalar_moment_envelope.md#sme-object) | conditional → [SME-SUPPORT · 小矩距离不提供逐点支撑](topics/random_markov/scalar_moment_envelope.md#sme-support) | 对全部 0≤D≤R 且 \|\|D\|\|p≤ε 的变量，线性矩界 iff 整个 [0,R] 的逐点线性界；稀薄 R 幅度可落在任意小矩球内。局部 gauge 需另加真实支撑或尾部门。；**C69 稀薄二点律的必要性** |
| E133 | [DS-EB · 真 EB 与目标邻域残差分离](topics/examples/diagonal_spike_relation.md#ds-eb) ∧ [DS-PPA · 完整近端全选择有限长度收敛](topics/examples/diagonal_spike_relation.md#ds-ppa) ∧ [DS-RL · 锐零锚与全对跨支碰撞](topics/examples/diagonal_spike_relation.md#ds-rl) | limits → [OB-DYN-RL · 动力收敛不逆推全对 RL](../FAILED_ROUTES.md#f25) | 同一个闭完整图既有原算子及完整步的锐线性真 EB、全输入覆盖和每条近端选择统一线性有限长，又无任意全对零消失模；收敛不逆推 RL。；**F25 由 C72–C74 的同对象证书** |
| E141 | [ABS-OP · 原算子残差跳跃与逆像钉住](topics/examples/absolute_value_subgradient.md#av-operator) ∧ [ABS-PROX · 完整软阈值近端的锐步 EB](topics/examples/absolute_value_subgradient.md#av-prox) | limits → [OB-RES-STEP · 原算子与步残差系数不可互授](../FAILED_ROUTES.md#f27) | 同一完整图的原算子残差局部系数下确界 0，近端步残差局部锐系数 1；不同残差不可互授。；**F27/C78–C79** |
| E145 | [SIN-PHASE · 临界全对三分之一阶及步长三相](topics/examples/positive_sine_phase.md#sin-phase) ∧ [SIN-TARGET · 非零目标 3 的锐半阶 EB](topics/examples/positive_sine_phase.md#sin-target) | limits → [OB-SIN-PPA · 无零点阻断局部模与 PPA 拼接](topics/examples/positive_sine_phase.md#sin-boundary) | C81 临界 RL 在奇 π 的图输出 2；C82 误差界是非零目标 3；完整 F 零集为空，每条固定步长完整近端选择路径向 −∞。不同目标与图点的模不能相乘为零集 PPA 速率。；**同对象但不同局部目标的量词边界及新动力推导** |
| E148 | [BS-PHASE · 左端点 Minty 折叠的锐全对相变](topics/examples/bounded_square_minty.md#bs-phase) ∧ [BS-ZERO · 零点半阶真残差与两侧合法路径](topics/examples/bounded_square_minty.md#bs-zero) | limits → [OB-BS-WINDOW · 全图端点指数不得接作零点局部收敛](topics/examples/bounded_square_minty.md#bs-zero) | C83 全图半阶锐性见证在 x=−1，C84 零目标半阶锐性见证在 x=0；两不等式仍可在零点小窗同时成立。其 qγ=1/4 粗上界不满足收缩兼容，负输入路径又有限次离开自然域；不可据此得统一零点收敛。；**C83/C84 同对象同窗可行，但锐性位置、兼容和留域分离** |
| E152 | [SR-GEOMETRY · 短图的锐 LT 与全对 RL 常数](topics/examples/restricted_root_graph.md#sr-geometry) ∧ [SR-ESCAPE · 受限图真二次 EB 与无第二步](topics/examples/restricted_root_graph.md#sr-escape) ∧ [SR-PARENT · 完整母图远支、碰撞与路径发散](topics/examples/restricted_root_graph.md#sr-parent) | limits → [OB-SR-IDENTITY · 受限图证书不能转授母图或无限轨道](../FAILED_ROUTES.md#f28) | 受限图的全对 RL 与真实二次 EB 只给一步，不能删除输入不变性；母图添远支后不再满足其全对 RL。受限与母图的完整 resolvent、轨道量词是不同命题。；**F28/C85–C87 对象身份与续步反例** |

## 局部拓扑

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E13 | [FSC-COLLAR · 有限包络与整窗条件给内域余量](canonical/finite_sample_collar.md#fsc-collar) ∧ [WINDOW · 整窗 usc、acyclic 与上同调条件](holder_structure.md#window) | conditional → [H07 · 原关系局部值域候选 C05-v1](holder_structure.md#h07) | 指定 T 整窗非空紧 usc、Čech-Q-acyclic，有限多面体 A⊂int B、χ(A)≠0、上同调满射和 rational Lefschetz；FSC-COLLAR 只闭合度量内域余量，不能单独给 coincidence；T 可为子关系；**candidate / S25 候选；一手 Lefschetz 引文适用门已核，整窗 T 假设独立** |

## 解选择

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E14 | [TAIL · 共同轨道与统一尾界](solution_selection.md#tail) ∧ [SEL-HOLDER · 同一 T 在共同迭代域的局部 Hölder 单步](canonical/solution_selection_rates.md#ss-transfer) | conditional → [S01 · 极限解选择的对数模](solution_selection.md#s01) | C08 抽象版本：同一 T 的所有相关轨道位于 V，T 在 V 上对输入距离 ≤R 有统一 Hölder 模；同一初值类有统一几何或超几何尾。若从 D02 的图 RL 导入单步模，须另证 T=J_G 在共同迭代域并核同一成对尺度；D02 单独不是此输入。；**C08-v1 derived-checked；规范独立证明 SS-TRANSFER，外部先行性未核** |
| E15 | [R02 · 局部 PPA 有限长度](rleb_ppa.md#r02) ∧ [TAIL · 共同轨道与统一尾界](solution_selection.md#tail) | implies → [S02 · RLEB 极限选择版本](solution_selection.md#s02) | 仅局部 J_{𝒢}；若要完整 J_{λF} 加 FULL；**修订版** |
| E16 | [R02 · 局部 PPA 有限长度](rleb_ppa.md#r02) ∧ [FULL · 局部与完整 resolvent 一致](solution_selection.md#full) ∧ [TAIL · 共同轨道与统一尾界](solution_selection.md#tail) | conditional → [S02 · RLEB 极限选择版本](solution_selection.md#s02) | 完整 resolvent 的共同轨道区域一致性；**修订版** |
| E31 | [GC-TAIL · 同一 collar 共同几何尾与两点上界 C137](canonical/selection_geometric_cap.md#gc-tail) ∧ [SEL-EX · 同一完整几何 cap 图的配对初值与首次切换](canonical/selection_geometric_sharpness.md#gs-sharp) | conditional → [SEL-SHARP · 几何尾极限模的匹配对数–对数下界 C138](canonical/selection_geometric_sharpness.md#gs-sharp) | C138：固定 C137 的同一完整单值 T 和固定 0<r₀<1 的 x₀=(0,0,r₀)、xε=(0,ε,r₀)；GS-3 首次切换、GS-4 两侧门及 GS-6 精确饱和尾给 \|\|Π(xε)−Π(x₀)\|\|=Θ(loglog(1/ε)/log(1/ε))，匹配 C137/SS-T2 的 β=1 上界。若称在同一 RLEB 固定证书内，再取 0<r₀≤R<R_*；不借用二次模型 C116 的坏选择，也不声称归一化极限存在。；**derived-checked；C138 同一配对的首次切换独立证明与快速逆向审查** |
| E180 | [TAIL · 共同轨道与统一尾界](solution_selection.md#tail) ∧ [SS-LOCAL · 共同区域上有尺度门的局部 Hölder 单步](canonical/solution_selection_rates.md#ss-transfer) | conditional → [SS-TRANSFER · 局部尺度闭合与统一尾的两种极限模](canonical/solution_selection_rates.md#ss-transfer) | 同一单值 T，初值集合全部轨道留在共同 V；V 上输入对距离至多 R 的局部 γ-Hölder、0<γ<1；全部初值和全部 k 共用 Mσ^k 或 M exp(-c₀ν^k) 点尾。有限前缀必须逐步闭合局部尺度；分别给对数–对数和指数根对数上界。完整 J_{λF} 导入另核局部图块与完整纤维一致性。；**C08-v1 抽象部分从 SS1 定理 1 独立证明，非完整 proximal 的无条件结论** |
| E181 | [SSQ-OBJECT · 完整二值半代数算子和全域单值近端](canonical/solution_selection_rates.md#ss-quadratic-object) ∧ [SSQ-CERT · 全对 RL、真残差与同一固定 collar 收敛](canonical/solution_selection_rates.md#ss-quadratic-certificate) ∧ [SSQ-SWITCH · 固定初始法向的切换时刻与双边下界](canonical/solution_selection_rates.md#ss-quadratic-selection) | conditional → [SSQ-SELECT · 逐轨道 Q 二次与根对数坏选择](canonical/solution_selection_rates.md#ss-quadratic-selection) | 同一 λ=1、完整 ℝ³ 二值半代数 F；全输入的完整 J_F=T 由两支全纤维反演，固定 R₀<1、D>0、同一个 R>0 完成 all-pairs RL、实际输出真 EB、κ≤1/2 与留域；每条非驻定收敛轨道（0<\|r₀\|<1）的 Q 二次比值 1 或 1/√2，与全部 collar 共用超几何点尾分别成立。驻定轨道的 0/0 不定义此比值。比较 x₀,xε 用固定 0<r₀≤R；极限差有双边 exp(-C√log(1/ε))，排除正阶两点 Hölder。；**C115/C116-v1 SS1 定理 4 完整重构及独立敌对审查；SS1 定理 2/3 不在此边** |
| E182 | [SSQ-SELECT · 逐轨道 Q 二次与根对数坏选择](canonical/solution_selection_rates.md#ss-quadratic-selection) ∧ [SSQ-OBJECT · 完整二值半代数算子和全域单值近端](canonical/solution_selection_rates.md#ss-quadratic-object) | conditional → [SSQ-NONSEMI · 极限选择非局部半代数](canonical/solution_selection_rates.md#ss-quadratic-nonsemialgebraic) | 同一固定正 r₀ 的初值直线切片，半代数有限步 T^k 与极限映射 Π 分开；若 Π 图在原点邻域半代数，则一项非零多项式沿切片恒为零，强迫选择差 O(ε^(1/m))，与根对数双边下界矛盾。只对这一模型的局部半代数性断言。；**C116-v1 SS1 §5.1 的独立多项式证明；外部新颖性未核** |
| E183 | [SSQ-OBJECT · 完整二值半代数算子和全域单值近端](canonical/solution_selection_rates.md#ss-quadratic-object) | conditional → [SSQ-CERT · 全对 RL、真残差与同一固定 collar 收敛](canonical/solution_selection_rates.md#ss-quadratic-certificate) | 固定完整 F 的全部输入纤维反演给全域单值 J_F；另逐项验 0≤y≤R₀² 图块全部点对的 D-局部半阶 RL、全部实际输出的真全纤维 EB、零锚及一个先固定的 R≤R₀/2 上 κ≤1/2 与留域。不是仅由对象定义自动得证，也不授予所有半径。；**C115-v1 SS1 定理 4 的完整量词证书独立证明** |
| E204 | [R01 · 一步能量、步长、输出界](rleb_ppa.md#r01) ∧ [R02 · 局部 PPA 有限长度](rleb_ppa.md#r02) ∧ [SS-TRANSFER · 局部尺度闭合与统一尾的两种极限模](canonical/solution_selection_rates.md#ss-transfer) | conditional → [SSB-BALL · RLEB 同球图块共同尾与极限模 C136](canonical/solution_selection_rates.md#ss-rleb-ball) | C136：同一有限维 R01/R02 图块的全部 coverage、零锚、全对 RL、实际输出真 EB、gauge 范围、κ<1 和留域预算；另选 bar x∈S∩U、Bρ(bar x)⊂U、0<ε≤R 且 ε+ℒ(ε)<ρ。共同 W 中所有图块轨道有 Mκ^{γk} 点尾，同球极限应用 SS-T2；附加实际距离超几何递推才用 SS-T3。；**derived-checked；SS-B1–B5 条件合成，来源 SS1 Corollary 1** |
| E205 | [SSB-BALL · RLEB 同球图块共同尾与极限模 C136](canonical/solution_selection_rates.md#ss-rleb-ball) ∧ [FULL · 局部与完整 resolvent 一致](solution_selection.md#full) | conditional → [SSB-COMPLETE · 同一共同轨道窗的完整 PPA 转移 C136](canonical/solution_selection_rates.md#ss-rleb-ball) | C136 的整窗充分门：若同一个 W=U_R∩闭球上的每个输入 u 有完整 J_{λF}(u)={J_G(u)}，图块全部轨道、共同尾和选择模成为完整 PPA 结果；只核初始 Bε 不够。仅在全部球初值的实际可达输入上逐纤维一致也足够。整窗等式不由图块 RL、闭图或单值图块自动推出，也不声称逻辑必要。；**derived-checked；F(y)={y,-y} 闭完整图的 J_F(0)=R 阻断漏门** |
| E206 | [GC-OBJECT · 完整二支 cap 图与全域唯一近端 C137](canonical/selection_geometric_cap.md#gc-object) | conditional → [GC-CERT · 跨支全对半阶、真 EB 与固定兼容半径 C137](canonical/selection_geometric_cap.md#gc-certificates) | C137：同一完整 F 的全部近端纤维反演、正负图支比较与完整最小残差；任意输入对尺度 R>0 给 L_R 的 RL 与系数 1/4 真 EB，另取 0<R<[2(4−2√2)/5]^2 及足够大的 gauge 域才有 κ_R<1。渐近常数不宣称每个有限 R 最优。；**derived-checked；GC-1–6 全图重算** |
| E221 | [GC-OBJECT · 完整二支 cap 图与全域唯一近端 C137](canonical/selection_geometric_cap.md#gc-object) | conditional → [GC-MOD · 完整 cap 图有限输入对尺度的全对模与单步 Hölder](canonical/selection_geometric_cap.md#gc-certificates) | C137：同一完整二支 cap 图，任意固定 R>0、所有完整图点对应的输入对 δ≤R；GC-3 给反射 C=2T−I 的 L_R√δ 全对模，由 T=(I+C)/2 得 GC-3a 的 H_R√δ 单步模，H_R=(√R+L_R)/2。这不调用 GC-4 真 EB、GC-5 严格兼容或有限 gauge 域。；**derived-checked；GC-3/3a 同图全对估计** |
| E207 | [GC-OBJECT · 完整二支 cap 图与全域唯一近端 C137](canonical/selection_geometric_cap.md#gc-object) ∧ [GC-MOD · 完整 cap 图有限输入对尺度的全对模与单步 Hölder](canonical/selection_geometric_cap.md#gc-certificates) ∧ [SS-TRANSFER · 局部尺度闭合与统一尾的两种极限模](canonical/solution_selection_rates.md#ss-transfer) | conditional → [GC-TAIL · 同一 collar 共同几何尾与两点上界 C137](canonical/selection_geometric_cap.md#gc-tail) | C137：同一完整单值 T，GC-MOD 的 GC-3a 在任意固定 R>0 的输入对尺度提供 SS-T1 的 H_R,R,γ=1/2；GC-2 显式迭代对全部 \|r₀\|≤R 给共同 M·2^{-k} 点尾，故 SS-T2 给 β=1 的两点上界。GC-CERT 的真 EB、严格兼容和 gauge 半径另授同图 RLEB 证书，不是此尾界的前提；同图配对下界另见 E31/C138。；**derived-checked；GC-3/3a、GC-7–8 与 SS-TRANSFER** |
| E208 | [PF-OBJECT · 任意 γ,q 的完整二支族与全域近端 C139](canonical/selection_parameter_family.md#pf-object) | conditional → [PF-CERT · 同一参数族的全对 RL、真 EB 与固定严格半径](canonical/selection_parameter_family.md#pf-certificates) | C139：固定 0<γ,q<1、A,B>0，完整两支 F 在所有输入单值反演；任意 R>0 的全对 γ-RL 和真实最小残差 EB 独立成立。严格兼容另合取 B/A<sqrt(q^{-2γ}−1)、固定 R 的 PF-6 门与 gauge 评价域，κ_R<1；不能从任意 R 的证书自动推出严格率。；**derived-checked；PF-1–6 逐式重算与快速逆向审查** |
| E209 | [PF-OBJECT · 任意 γ,q 的完整二支族与全域近端 C139](canonical/selection_parameter_family.md#pf-object) ∧ [PF-MOD · 任意指数族在输入对尺度 R 的全对 γ 模 PF-3](canonical/selection_parameter_family.md#pf-certificates) ∧ [SS-TRANSFER · 局部尺度闭合与统一尾的两种极限模](canonical/solution_selection_rates.md#ss-transfer) | conditional → [PF-TAIL · 参数族的共同几何尾与 β 上界](canonical/selection_parameter_family.md#pf-sharp) | C139：同一个完整 T，固定 \|r₀\|≤R 的共同切向 q^{γk} 点尾及实际法向 q^k；SS-T2 给 β=γ log(1/q)/log(1/γ) 两点上界。本边仅调用 PF-3 的全对模和显式 T 的共同尾，不要求 PF-6 的严格兼容门；κ_R 是保守证书率，不能替换实际 q。；**derived-checked；PF-7–8 与 SS-TRANSFER** |
| E210 | [PF-OBJECT · 任意 γ,q 的完整二支族与全域近端 C139](canonical/selection_parameter_family.md#pf-object) ∧ [PF-PAIR · 固定 r₀ 的同图正切向配对与首次切换](canonical/selection_parameter_family.md#pf-sharp) ∧ [PF-TAIL · 参数族的共同几何尾与 β 上界](canonical/selection_parameter_family.md#pf-sharp) | conditional → [PF-SHARP · 同一参数族极限选择的匹配 β 阶 C139](canonical/selection_parameter_family.md#pf-sharp) | C139：同图固定 0<r₀<1 与 x₀=(0,0,r₀),xε=(0,ε,r₀)；首次切换的两侧 tγ^N=Θ(N) 与切换后的精确饱和尾给 Θ[(loglog(1/ε)/log(1/ε))^β]。在同一严格 RLEB 证书内另取 r₀≤R 满足 PF-6；不宣称归一化极限或 κ_R=q 的更窄类锐性。；**derived-checked；PF-9–12 与独立逆向审查** |
| E211 | [PF-OBJECT · 任意 γ,q 的完整二支族与全域近端 C139](canonical/selection_parameter_family.md#pf-object) | conditional → [GC-OBJECT · 完整二支 cap 图与全域唯一近端 C137](canonical/selection_geometric_cap.md#gc-object) | 仅在 γ=1/2、q=1/4、A=B=1 的参数特化下，PF-1 的完整图与 C137 GC-1 逐图值相同，完整 T 亦相同；一般参数族不能无条件改称 C137 的固定半径与常数。；**derived-checked；PF-1/GC-1 代入核算** |
| E212 | [PF-OBJECT · 任意 γ,q 的完整二支族与全域近端 C139](canonical/selection_parameter_family.md#pf-object) | conditional → [PF-MOD · 任意指数族在输入对尺度 R 的全对 γ 模 PF-3](canonical/selection_parameter_family.md#pf-certificates) | C139：固定 0<γ,q<1、A,B>0，完整 T 的非线性部分在每个输入对距 δ≤R 有 2sqrt(A²+B²)δ^γ 界；线性部分 (z,p,2q\|r\|−r) 以 1+2q 为 Lipschitz 上界，得 PF-3。此边只授全对模，不需 PF-6 的严格兼容。；**derived-checked；PF-3 完整图点对核算** |
| E213 | [TC-TRI · 全切向域三角动力学的衰减敏感度条件 C140](canonical/selection_tangential_condition.md#tc-triangle) | conditional → [TC-HOLDER · 有限长度与全域混合 Lipschitz/Hölder 极限模 C140](canonical/selection_tangential_condition.md#tc-proof) | C140：全切向 R^m×[0,R]、0<q<1、Cr^η 的同法向切向 Lipschitz 与 H\|r−s\|^γ 的统一法向 Hölder；乘积界和几何尾给 TC-5 混合模。γ<1 时普通 γ-Hölder 仅在有界点对尺度 D，不能声称无界全域纯 Hölder。子域须另证全部比较轨道留域。；**derived-checked；TC-1–5 与独立快速逆向审查** |
| E214 | [PF-OBJECT · 任意 γ,q 的完整二支族与全域近端 C139](canonical/selection_parameter_family.md#pf-object) | limits → [TC-GAP · 几何 cap 尖点族不满足衰减切向 Lipschitz 门](canonical/selection_tangential_condition.md#tc-boundary) | C139 的非负法向不变半域在任意固定 r>0 取 p=ε 与 p=0，切向增量差除以 ε 等于 B ε^{γ−1}→∞；所以不满足 C140 的同法向 Cr^η 切向 Lipschitz 充分门。C137 为其特例；不能从此推出 C140 条件必要。；**derived-checked；TC 边界逐点反算** |
| E215 | [SF-OBJECT · 超线性完整二支关系及全输入唯一近端 C141](canonical/selection_superlinear_family.md#sf-object) | conditional → [SF-CERT · 固定 collar 全对 RL、真 EB 与严格兼容 C141](canonical/selection_superlinear_family.md#sf-certificates) | C141：固定 0<γ<1、ν>1、A,B>0，输出图块 0≤y≤R₀^ν、0<R₀<1、输入对距 δ≤D、0<D<∞ 的全对 γ 模；全图真最小残差给 ν/γ EB。另取预先固定的充分小 R≤R₀、全域 gauge、U=R³、完整纤维与零锚同图，SF-5 才给 κ_R<1 的严格局部证书；不把此局部模授予全图。；**derived-checked；SF-1–5 规范证明与空白独立重建，外部先行性未核** |
| E216 | [SF-OBJECT · 超线性完整二支关系及全输入唯一近端 C141](canonical/selection_superlinear_family.md#sf-object) ∧ [SF-MOD · 超线性族输出 collar 的有限尺度全对 γ 模](canonical/selection_superlinear_family.md#sf-certificates) ∧ [SS-TRANSFER · 局部尺度闭合与统一尾的两种极限模](canonical/solution_selection_rates.md#ss-transfer) | conditional → [SF-TAIL · 共同超几何尾、逐轨道 Q-ν 与选择模上界 C141](canonical/selection_superlinear_family.md#sf-tail) | C141：同一个完整 T，对全部 \|r₀\|≤R₀<1 与所有 k 的实际超几何共同点尾；SF-3 的同 collar 全对 γ 模（仅 0<D<∞）和 SS-TRANSFER 只给 α=logν/log(ν/γ) 的两点上界。逐轨道 Q-ν 比值由 SF-7 单独算出，不从共同尾推出，也不要求先有 SF-5 严格证书。；**derived-checked；SF-6–7 共同尾与逐轨道比值独立重建** |
| E217 | [SF-OBJECT · 超线性完整二支关系及全输入唯一近端 C141](canonical/selection_superlinear_family.md#sf-object) ∧ [SF-PAIR · 同一完整图固定法向初值配对](canonical/selection_superlinear_family.md#sf-sharp) ∧ [SF-TAIL · 共同超几何尾、逐轨道 Q-ν 与选择模上界 C141](canonical/selection_superlinear_family.md#sf-tail) | conditional → [SF-SHARP · 超线性族的匹配根对数指数下界 C141](canonical/selection_superlinear_family.md#sf-sharp) | C141：固定 0<r₀<1，x₀=(0,0,r₀)、xε=(0,ε,r₀)，首次切换 γ^N log(1/ε)=Θ(ν^N)；overshoot p_N 与饱和尾分开给 e^{-C t^α}≤极限差≤e^{-c t^α}。同一严格 RLEB 证书另需预选 r₀≤R、SF-5；只匹配指数，不称前常数最优。；**derived-checked；SF-8–12 首次切换及 overshoot 双侧独立重建** |
| E218 | [SF-OBJECT · 超线性完整二支关系及全输入唯一近端 C141](canonical/selection_superlinear_family.md#sf-object) | conditional → [SSQ-OBJECT · 完整二值半代数算子和全域单值近端](canonical/solution_selection_rates.md#ss-quadratic-object) | 仅当 (γ,ν,A,B)=(1/2,2,1,1) 时，SF-1 与 C115 的完整图及其全部输入纤维相同；不能把此特例的半代数性或具体 Q-二次比值赋给其它实指数参数。；**derived-checked；SF-1 与 SS-Q1 全纤维同参数核算** |
| E219 | [SF-OBJECT · 超线性完整二支关系及全输入唯一近端 C141](canonical/selection_superlinear_family.md#sf-object) | conditional → [SF-MOD · 超线性族输出 collar 的有限尺度全对 γ 模](canonical/selection_superlinear_family.md#sf-certificates) | C141 的同一完整关系在输出 0≤y≤R₀^ν、0<R₀<1 的图块上，对所有输入点对距离 δ≤D、0<D<∞，由 SF-3 得局部全对 γ 模；此结论不以 SF-4 真 EB 或 SF-5 严格兼容为前件，也不声称全图同常数。；**derived-checked；SF-3 直接两坐标 Hölder 与法向 Lipschitz 估计经空白独立重建** |
| E224 | [AGM-OBJECT · 完整 AGM 逆图与输入/输出域](topics/examples/arithmetic_geometric_mean.md#agm-object) | implies → [AGM-FIBER · 全部纤维、零集及锐线性真EB C146](topics/examples/arithmetic_geometric_mean.md#agm-graph) | C146 同一欧氏完整F=G⁻¹−I、λ=1：全部非空原纤维至多二值，完整J输入恰P=[0,∞)²且唯一为G；全部D输出用完整inf残差给锐1/√2线性EB。域外空不扩为满R²。；**derived-checked；限定于规范正文的直接证明，不认证历史命名或先行性** |
| E225 | [AGM-FIBER · 全部纤维、零集及锐线性真EB C146](topics/examples/arithmetic_geometric_mean.md#agm-graph) | implies → [AGM-SELECT · 共同几何尾与坏轴极限选择 C147](topics/examples/arithmetic_geometric_mean.md#agm-selection) | C147 同一G在每个固定W_R位置窗：全部初值及时间共同几何点尾，单步半阶；轴处极限差Θ(1/log(1/ε))且非任意正幂/非半代数。正初值Q二次常数依赖b₀，不跨轴统一。；**derived-checked；限定于规范正文的直接证明，不认证历史命名或先行性** |
| E226 | [AGM-FIBER · 全部纤维、零集及锐线性真EB C146](topics/examples/arithmetic_geometric_mean.md#agm-graph) ∧ [AGM-SELECT · 共同几何尾与坏轴极限选择 C147](topics/examples/arithmetic_geometric_mean.md#agm-selection) | limits → [AGM-NOCMP · 同一完整编码的严格兼容障碍 C148](topics/examples/arithmetic_geometric_mean.md#agm-compatibility) | C148 固定同一完整编码及含轴W_R：全对反射模下界与实际轴输出真EB、非减gauge合取强制兼容比值发散；几何尾和线性EB不能提供κ<1。只排除此对象此窗，不排除新提升关系。；**derived-checked；限定于规范正文的直接证明，不认证历史命名或先行性** |
| E227 | [ST-ASSUMPTIONS · 完备域全点 Lipschitz 与共同几何增量](canonical/selection_truncation_prior_tools.md#st-lipschitz) | conditional → [ST-LIMIT · Hölder 回缩及不同辅助迭代器 C149](canonical/selection_truncation_prior_tools.md#st-auxiliary) | C149 ST1全部点全部时间共同几何增量与全域k-Lipschitz、完备性合取给θ幂回缩；辅助版本另要求有界X、连续T、p-Lipschitz u及ST5全部点两不等式。只沿uⁿ，不能换成Tⁿ。；**derived-checked；限定于规范正文的直接证明，不认证历史命名或先行性** |
| E237 | [SL-ANCHOR · 锚averaged及线性EB却无全对单步模 C157](canonical/selection_literature_boundaries.md#sl-witnesses) | limits → [SEL-HOLDER · 同一 T 在共同迭代域的局部 Hölder 单步](canonical/solution_selection_rates.md#ss-transfer) | C157实线完整T在零点锚averaged且步残差EB，但任意0邻域无正阶全对单步Hölder；锚条件不供应SS-T1。不反驳具全对前提的SS-TRANSFER。；**derived-checked；完整自映射见证，未编码PPA** |
| E238 | [SL-DISCONT · 一步驻定和共同零尾却不连续选择 C157](canonical/selection_literature_boundaries.md#sl-witnesses) | limits → [SS-TRANSFER · 局部尺度闭合与统一尾的两种极限模](canonical/solution_selection_rates.md#ss-transfer) | C157实平面T在U留域，集合距离一步归零、残差EB与第一步后共同零点尾，极限Π仍不连续；点尾/集合距离单独不足，缺全对输入模。不是SS-TRANSFER全部前件下的反例。；**derived-checked；完整自映射见证，未认证同图RL/严格兼容** |
| E239 | [QP-COUNTER · 合法算术/指数均值的解析阻断 C158](canonical/selection_literature_boundaries.md#sl-p16) | refutes → [QP-PRINTED · P16分母e^{KD}−1精确上界（受阻）](canonical/selection_literature_boundaries.md#sl-p16) | C158固定合法f1=t,f2=exp t、K=1，固定N且d↓0时实际直径为正幂d^{2^N}，所印精确式为exp(−c/d)，比值发散。仅阻断该精确全量词式，不否定安全共同尾或不变表示。；**derived-checked；v1/正式Th3.3印刷公式身份primary-checked；不将v1 Th3应用与刊本混号** |
| E240 | [QP-COMMON · 固定K/直径的安全共同双指数点尾 C158](canonical/selection_literature_boundaries.md#sl-p16) | implies → [TAIL · 共同轨道与统一尾界](solution_selection.md#tail) | C158同一正整数k≥1的拟算术均值积Q，全部生成元属同一S_K、初始直径≤R<∞；指数半减与平方直径递推给全初值共同实际点尾Aexp(−c2^n)，常数依赖冻结K/R/k。位置可无界；不提供全对单步模或完整PPA身份。；**derived-checked；SL3由函数类直接证明；外部精确印刷公式身份另为primary-checked** |
| E242 | [QA-OBJECT · 正则拟算术均值固定函数类和凸域 C160](canonical/selection_quasi_arithmetic_boundary.md#qa-object) | implies → [QA-TAIL · 非负起步共同超几何尾 C160](canonical/selection_quasi_arithmetic_boundary.md#qa-uniform-tail) | C160 / F44 同一完整均值T，固定I,k,K>0、全部生成元函数类与D>0凸域；先定ℓ<1/α和非负N，全部初值全部n的共同超几何点尾。实际点Q二次对全部n≥N仅授上界4αK，零直径/零K分开处理。；**derived-checked；QA1–13直接证明，原版本事实primary-checked；先行性另核** |
| E243 | [QA-OBJECT · 正则拟算术均值固定函数类和凸域 C160](canonical/selection_quasi_arithmetic_boundary.md#qa-object) | implies → [QA-SELECTION · 同域两初值Lipschitz极限回缩 C160](canonical/selection_quasi_arithmetic_boundary.md#qa-selection) | C160 / F44 同一凸初值域X_D、固定K,D，全部有限迭代导数乘积包含首步j=0；全部初值对极限∞范数Lipschitz系数exp[2(e^(KD)−1)]。不是P16原定理，也不授完整PPA/RL/EB认证。；**derived-checked；QA1–13直接证明，原版本事实primary-checked；先行性另核** |
| E244 | [QA-OBJECT · 正则拟算术均值固定函数类和凸域 C160](canonical/selection_quasi_arithmetic_boundary.md#qa-object) | limits → [QA-PRINT-BOUNDARY · P16指定负索引打印尾反例 F44](canonical/selection_quasi_arithmetic_boundary.md#qa-first-round) | C160 / F44 合规f±=exp(±t)、K=1，任意小非零初始直径d；实际d1∼d²/4而指定打印负n0尾o(d²)。仅指定P16公式量词失败，修复N和共同尾另见E242；不否定全部论文结论。；**derived-checked；QA1–13直接证明，原版本事实primary-checked；先行性另核** |

## 算子空间

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E17 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [LT · Luke–Tam 公共 all-pairs 证书](operator_space.md#lt) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) ∧ [COV · 图块 coverage 与最近零点图](rleb_ppa.md#cov) | conditional → [OS-E · RLEB 能量证书](operator_space.md#os-e) | 同 S、同 coverage/留域；公共 all-pairs LT 归一化；**derived-checked；C16匹配公共all-pairs接口的规范代数转换；不涵盖完整LT框架或总体规模比较** |
| E18 | [PHI · 紧 T-only 图卡的 proper Φ](canonical/compact_t_observation.md#ct-proper) | limits → [SIZE · 中立母空间中的规模比较](operator_space.md#size) | proper/quotient 不推出保纲；局部观测不恢复完整 F；**反例支持的缺口** |
| E19 | [LT · Luke–Tam 公共 all-pairs 证书](operator_space.md#lt) ∧ [OS-E · RLEB 能量证书](operator_space.md#os-e) ∧ [PHI · 紧 T-only 图卡的 proper Φ](canonical/compact_t_observation.md#ct-proper) | open → [SIZE · 中立母空间中的规模比较](operator_space.md#size) | 需中立完整对象、鉴别性量尺、保纲与反塌缩；**开放目标** |
| E33 | [PHI · 紧 T-only 图卡的 proper Φ](canonical/compact_t_observation.md#ct-proper) | limits → [CAT-GAP · proper/quotient 不保纲](operator_space.md#cat-gap) | proper 闭满射 x↦max(x,0) 的无处稠密集合逆像有内点；**S20 反例** |
| E34 | [PHI · 紧 T-only 图卡的 proper Φ](canonical/compact_t_observation.md#ct-proper) | limits → [LOCAL-LOSS · 局部观测不控制完整原图](operator_space.md#local-loss) | T_N 在 K 上同观测，域外 r=2 附近无一致紧性；**S20 反例** |
| E35 | [NO-GO · 旧 Baire/孔隙共同塌缩报告](operator_space.md#no-go) | limits → [SIZE · 中立母空间中的规模比较](operator_space.md#size) | N05/N08/N10 量尺共同塌缩；原孔隙审计未恢复；**S21 历史报告** |
| E198 | [OST-INPUT · 非空紧 K 的连续 T/U 与统一有限长度塔 (OS1)](operator_space.md#os-tower-proof) | conditional → [OST-RETRACTION · 同固定集、一致尾与连续回缩 C131](operator_space.md#os-tower-proof) | C131：同一非空紧度量 K、连续 T/U、每轨有限长度且 L_j=sup_K V_j→0（由此 V_j 连续）；全部 x,j 的两条 (OS1) 合取，推出 Fix U=Fix T、全尾 ≤V_n≤L_n 与连续一致极限回缩。不提供 U 族丰富性或保纲性。；**derived-checked；OS-TOWER 自足证明** |
| E199 | [OSF-INPUT · 紧源连续 U 的逐输入输出步界及新完整关系](operator_space.md#os-fiber-eb) | conditional → [OSF-TRUE-EB · 全逆纤维真残差 EB C132](operator_space.md#os-fiber-eb) | C132：同一实赋范 E 的非空紧 K、连续 U:K→K、非空 S=Fix U、λ>0、非降 ψ，以及每个 x∈K 的输出步界；新定义 F_{U,K} 的全部逆纤维紧，u∈U(K) 的真实残差取最小值，J 自然域 K；原 ψ 未必是 D04 gauge，(OS6) 给 φ(0)=0 且原点连续的内生上界。不转授给既有带域外输入或额外纤维的关系；C131 可提供此 U 的非空 S 但不是本边必要前提。；**derived-checked；OS-FIBER-EB 自足证明** |
| E200 | [OSS-INPUT · 紧源连续 T 与已给定连续轨道后继 U](operator_space.md#os-successor-proof) | conditional → [OSS-TAIL · 共同 Cauchy 尾与同固定集 C133](operator_space.md#os-successor-proof) | C133：同一非空紧度量 K、连续 T 且实际共同 Cauchy 尾 e_n→0；已给定连续 U 对每个 x 落在 T 的正时刻轨道闭包。闭尾集归纳给 U^n x∈A_n(x)、所有 m≥n 的距离≤e_n、同固定集和连续一致极限；U=T 是平凡选择，不证明额外选择丰富性、长度尾、真 EB 或总体类别比较。；**derived-checked；OS-SUCCESSOR 自足条件证明** |
| E201 | [OSI-INPUT · 紧度量空间上的满射 1-Lipschitz 自映射](operator_space.md#os-isometry-proof) | conditional → [OSI-RIGID · 全点对等距刚性 C134](operator_space.md#os-isometry-proof) | C134：非空紧度量 K 上同域满射且全点对 1-Lipschitz 的 h；Arzelà–Ascoli 近单位迭代加满射给每个点对严格等距。仅限制这类全局共轭；不限制轨道点对变换，不推出任何认证类规模。；**derived-checked；OS-ISOMETRY 自足证明** |
| E202 | [OSS-INPUT · 紧源连续 T 与已给定连续轨道后继 U](operator_space.md#os-successor-proof) ∧ [OSS-TAIL · 共同 Cauchy 尾与同固定集 C133](operator_space.md#os-successor-proof) | conditional → [OSS-SAME-LIMIT · 后继选择与原 T 同一极限回缩 C133-v2](operator_space.md#os-successor-proof) | C133-v2：保持 E200 的同一非空紧 K、连续 T/U、e_n→0 与每个 x 的正时刻轨道闭包选择；由于 U^n x 与 Π_Tx 均属 A_n(x)，全部 x,n 有 d(U^n x,Π_Tx)≤e_n，故 Π_U=Π_T。新增极限身份，不产生非平凡选择、长度尾或完整原关系的 EB。；**derived-checked；空白逆向发现并独立重算 OS8，和来源 C133-v1 分版** |
| E203 | [OSB-INPUT · 分别认证的乘积闭预算关系与紧实步长区间](operator_space.md#os-spectrum-proof) | conditional → [OSB-USC · 允许空谱的上半连续与条件 Fσ 谓词 C135](operator_space.md#os-spectrum-proof) | C135：对 LT、direct、energy 分别给 X×[1/j,j] 的乘积闭预算关系，闭性与紧参数给紧或空纤维、允许空值的上半连续及闭投影。仅在这些块恰好穷尽各自实际认证时，其存在谓词为 Fσ；未证明任何一类的原生闭块或总体规模比较。；**derived-checked；OS9 抽象拓扑证明，原生实例化开放** |
| E220 | [OSG-COMPACT · 非零 Hilbert 空间中的非空紧完整图](operator_space.md#os-compact-barrier) | limits → [OSG-NONMAX · 紧图不能极大单调 C142](operator_space.md#os-compact-barrier) | C142：任意非零实 Hilbert H 的非空紧图 G，若单调，可取坐标界 a,b、单位 e、u=(a+1)e、v=te 且 t>(2a+1)b，得到对 G 全部图点的严格正单调加点；若不单调本已不是极大单调。C132 的新定义 F_{U,K} 是紧图的特例，不需其 S、EB 或 gauge 前提。延拓到非紧图属于不同完整对象，须重审真残差与近端纤维。；**derived-checked；OS6a 显式加点与空白独立逆向核验；F41 只排除直接充当极大单调子类成员** |
| E245 | [SC-SPACE · 给定σ紧度量空间及同一紧覆盖 C128](canonical/sigma_compact_baire.md#sc-object) | equivalence → [SC-BAIRE · 紧层相对内点并稠密当且仅当Baire C128](canonical/sigma_compact_baire.md#sc-proof) | C128 给定同一度量Z及确实穷尽Z的可数紧覆盖K_n；Z为Baire当且仅当各Int_Z K_n之并稠密。仅拓扑诊断，不给任何原生完整算子空间、保纲观测或总体规模比较。；**derived-checked；SC1–2双向证明，原生空间认证另核** |
| E257 | [OP-PROFILE-OBJECT · 完整F/V/S与非减ψ的图值剖面](canonical/operator_profile_tools.md#op-profile) ∧ [OP-ALL-VALUES · 同ψ的全部图值界](canonical/operator_profile_tools.md#op-profile) ∧ [OP-INF-GATE · 有限残差取到或ψ在该值右连续](canonical/operator_profile_tools.md#op-profile) | conditional → [OP-TRUE-EB · 同ψ完整真残差EB C166](canonical/operator_profile_tools.md#op-profile) | C166完整F/输出窗V/非空闭S，ψ全域有限非减；每个有限残差取到或在该值右连续。gauge有限上端点另核。不认证coverage/RL/留域。；**derived-checked；自足条件证明/一手接口，适用与先行性分别判定** |
| E258 | [OP-PROFILE-OBJECT · 完整F/V/S与非减ψ的图值剖面](canonical/operator_profile_tools.md#op-profile) ∧ [OP-TRUE-EB · 同ψ完整真残差EB C166](canonical/operator_profile_tools.md#op-profile) | implies → [OP-ALL-VALUES · 同ψ的全部图值界](canonical/operator_profile_tools.md#op-profile) | C166同一完整F及同V/S/ψ；有限真残差≤每个图值范数与非减性，只向逐图值界。；**derived-checked；自足条件证明/一手接口，适用与先行性分别判定** |
| E259 | [OP-INF-GAP · 完整强闭ℓ²图的inf正点跳跃反例](canonical/operator_profile_tools.md#op-nonattainment) | refutes → [OP-CLOSED-ENOUGH · 闭图与原点连续ψ足以转同ψ真EB（错误）](canonical/operator_profile_tools.md#op-nonattainment) | C166完整ℓ²强闭图，S={0}，r(e0)=1不达；ψ(t)=0(t≤1),1(t>1)原点连续，全部图值界真而同ψ真EB假。只否定无取到/右连续门的版本。；**derived-checked；自足条件证明/一手接口，适用与先行性分别判定** |
| E260 | [OP-FINITE-FEASIBLE · 同一紧对象块/闭约束/全部有限交可行](canonical/operator_profile_tools.md#op-compactness) | conditional → [OP-COMPACT-SOLUTION · 全部约束的共同对象 C167](canonical/operator_profile_tools.md#op-compactness) | C167同一个非空紧拓扑实际对象块，固定C_i在块中闭，每个前N项交非空；不构造有限可行或原生完整图，严格余量须预先内建闭条件。；**derived-checked；自足条件证明/一手接口，适用与先行性分别判定** |
| E261 | [OP-EXCESS · 固定一致映射空间评价点余量a>0](canonical/operator_profile_tools.md#op-hole) | implies → [OP-HOLE · 相对球a/2稳定越界 C168](canonical/operator_profile_tools.md#op-hole) | C168固定紧度量K/S、同𝔛⊂C(K,K)一致度量、M≥0和评价点x*余量a>0；仅相对a/2球避开必要条件层。全中心/全小尺度孔隙构造另证。；**derived-checked；自足条件证明/一手接口，适用与先行性分别判定** |
| E262 | [OP-POWER-DATA · 同λ双侧实际M/B正幂剖面](canonical/operator_profile_tools.md#op-power) | conditional → [OP-POWER-GATE · γp严格两侧与端点系数 C172](canonical/operator_profile_tools.md#op-power) | C172λ>0,0<γ≤1,p>0，同一实际剖面全部小t/r双侧正幂界；B((t+M(t))/(2λ))的γp>1充分、<1不可能、=1保系数。不是实际轨道阶或单侧指数必要性。；**derived-checked；自足条件证明/一手接口，适用与先行性分别判定** |
| E263 | [OCF-ROUTES · 自然完整母空间八项开放构造义务](canonical/operator_space_construction_frontier.md#ocf-specification) ∧ [MT-CATEGORY · 已核Polish连续保纲的纤维类别转移](canonical/operator_space_construction_frontier.md#ocf-category-import) | open → [SIZE · 中立母空间中的规模比较](operator_space.md#size) | 先在同一自然完整原关系空间冻结𝔛/量尺/三类谓词；对实际内生映射核Polish/连续/保纲及Baire可测后才调用纤维转移。外部工具不认证特定Φ保纲或总体比较。；**open** |
| E274 | [NG-GERM-DATA · 固定0的连续自映射一致空间及germ商](canonical/topological_repair_obstructions.md#tr-germ-object) | implies → [NG-GERM-TOPOLOGY · C177商非Polish而仍Baire](canonical/topological_repair_obstructions.md#tr-germ) | C177明确一致拓扑X及near-0 germ等价；每类稠密且至少两类，商为平凡拓扑，非T0故非Polish但仍Baire。不替代历史其它商空间。；**derived-checked；自足证明及独立Astra复算，外部先行性另核** |
| E275 | [NG-INTERSECTION-DATA · 闭轴/抛物线及共同原点](canonical/topological_repair_obstructions.md#tr-closed-object) | implies → [NG-INTERSECTION-BARRIER · C178任意局部窗无有限线性相交界](canonical/topological_repair_obstructions.md#tr-intersection) | C178每个r>0和有限κ≥0均有z=(t,0)破线性相交界；sum或max均失败。仅否定闭性单独足够，不认证历史fixed-E/Foran递归。；**derived-checked；自足证明及独立Astra复算，外部先行性另核** |
| E276 | [AW-OBJECT · 有限维非空闭图AW距离函数空间](canonical/attouch_wets_fixed_input_thinness.md#aw-object) | implies → [AW-HIT · C179固定输入可解类Fσ第一纲](canonical/attouch_wets_fixed_input_thinness.md#aw-proof) | C179 d≥1有限维、全部非空闭输入/输出关系图及AW1；固定p0，bounded output compact slices闭；有限网扰动完全避输入纤维。未认证算法子空间相对第一纲。；**derived-checked；自足恢复证明及独立复算，历史动态/孔隙报告另核** |
| E277 | [AW-OBJECT · 有限维非空闭图AW距离函数空间](canonical/attouch_wets_fixed_input_thinness.md#aw-object) ∧ [AW-FIXS · 精确固定集S与p0∉S的相对AW空间](canonical/attouch_wets_fixed_input_thinness.md#aw-object) | conditional → [AW-REL-HIT · C179精确S空间中的固定输入薄性](canonical/attouch_wets_fixed_input_thinness.md#aw-proof) | C179固定非空闭真S，图与对角线交恰ΔS，p0∉S；保留完整无界ΔS锚并扰有限网，精确固定集相对AW第一纲。p0∈S时结论失效。；**derived-checked；自足恢复证明及独立复算，历史动态/孔隙报告另核** |
| E278 | [AW-OBJECT · 有限维非空闭图AW距离函数空间](canonical/attouch_wets_fixed_input_thinness.md#aw-object) ∧ [AW-HIT · C179固定输入可解类Fσ第一纲](canonical/attouch_wets_fixed_input_thinness.md#aw-proof) ∧ [AW-SHEAR · 固定λ完整Lλ输入/输出剪切AW同胚](canonical/attouch_wets_fixed_input_thinness.md#aw-shear) | conditional → [AW-ORIG-HIT · C179完整原图固定λ,p0一步可解薄性](canonical/attouch_wets_fixed_input_thinness.md#aw-shear) | C179同λ>0固定，Lλ(u,v)=(u+λv,u)是完整AW hyperspace同胚；原关系非空闭完整图，固定proximal输入p0，不是原输出纤维。不可数步长存在不能用可数并推。；**derived-checked；自足恢复证明及独立复算，历史动态/孔隙报告另核** |
| E279 | [AW-REL-HIT · C179精确S空间中的固定输入薄性](canonical/attouch_wets_fixed_input_thinness.md#aw-proof) ∧ [AW-SHEAR · 固定λ完整Lλ输入/输出剪切AW同胚](canonical/attouch_wets_fixed_input_thinness.md#aw-shear) | conditional → [AW-REL-ORIG-HIT · C179精确zerF=S的原图相对薄性](canonical/attouch_wets_fixed_input_thinness.md#aw-shear) | C179同S/λ/p0，剪切保持S×{0}↔ΔS及全部原图/近端纤维；精确zerF=S相对空间，p0∉S。不改变为已良定算法子层。；**derived-checked；自足恢复证明及独立复算，历史动态/孔隙报告另核** |
| E280 | [UHT-OBJECT · 满维紧凸K/精确FixS一致映射空间](canonical/uniform_holder_thinness.md#uht-object) | implies → [UHT-THIN · C180全部正Hölder并类第一纲/补集稠密](canonical/uniform_holder_thinness.md#uht-countable) | C180有限维满维紧凸K、非空闭真S且int(K\S)非空，同𝔛={连续T:FixT=S}一致拓扑；完备兼容度量证Baire，固定α/M块闭无处稠密、可数耗尽全部正Hölder。未保持收敛或全时间尾。；**derived-checked；自足恢复证明及独立复算，历史动态/孔隙报告另核** |
| E281 | [UHT-OBJECT · 满维紧凸K/精确FixS一致映射空间](canonical/uniform_holder_thinness.md#uht-object) ∧ [UHT-TAIL · K=[−1,1],S={0},一步终止单点尾层](canonical/uniform_holder_thinness.md#uht-boundary) | conditional → [UHT-NO-TRANSFER · C180宽空间薄性不自动传共同尾子层](canonical/uniform_holder_thinness.md#uht-boundary) | C180同K=[−1,1]/S={0}在宽一致空间H+第一纲，但指定e_n=0(n≥1)实际共同尾层只含T=0，H+在子层为全体；只阻断自动相对转移，不判全部收敛层。；**derived-checked；自足恢复证明及独立复算，历史动态/孔隙报告另核** |
| E282 | [UHT-OBJECT · 满维紧凸K/精确FixS一致映射空间](canonical/uniform_holder_thinness.md#uht-object) ∧ [UHT-THIN · C180全部正Hölder并类第一纲/补集稠密](canonical/uniform_holder_thinness.md#uht-countable) ∧ [UHT-RL-DATA · 同T/K全对近距反射γ模的明定类](canonical/uniform_holder_thinness.md#uht-interfaces) | conditional → [UHT-CERT-THIN · C180两个明定不等式类包含于H+而薄](canonical/uniform_holder_thinness.md#uht-interfaces) | C180同T/K/范数，0<γ≤1,L有限,R>0，全部近距输入对反射模；近对三角、远对diamK给明确全域Hölder常数。该明定类第一纲，原生RLEB身份另核。；**derived-checked；自足恢复证明及独立复算，历史动态/孔隙报告另核** |
| E283 | [UHT-OBJECT · 满维紧凸K/精确FixS一致映射空间](canonical/uniform_holder_thinness.md#uht-object) ∧ [UHT-THIN · C180全部正Hölder并类第一纲/补集稠密](canonical/uniform_holder_thinness.md#uht-countable) ∧ [UHT-ENERGY-DATA · 同T/K全对非负τ平方能量界的明定类](canonical/uniform_holder_thinness.md#uht-interfaces) | conditional → [UHT-CERT-THIN · C180两个明定不等式类包含于H+而薄](canonical/uniform_holder_thinness.md#uht-interfaces) | C180同T/K/范数，全对显示平方界且τ≥0,ε≥0；丢非负项给Lip√(1+ε)。该明定类第一纲，原生LT身份另核；两个不同母空间不产生总体比较。；**derived-checked；自足恢复证明及独立复算，历史动态/孔隙报告另核** |
| E300 | [RH-OBJECT · 矩形底边一步回缩与正Hölder并类](canonical/relative_holder_thinness.md#rht-object) | conditional → [RH-PERTURB · 低指数尖点保持同一H+回缩与共同尾](canonical/relative_holder_thinness.md#rht-perturbation) | 对每个固定H_{α,M}内点与每个ε>0，取0<β<α；扰动输出仍在S、底边恒等、全域β-Hölder、同一一步尾。；**derived-checked；准确矩形一步层独立完整证明与空白复算** |
| E301 | [RH-OBJECT · 矩形底边一步回缩与正Hölder并类](canonical/relative_holder_thinness.md#rht-object) ∧ [RH-PERTURB · 低指数尖点保持同一H+回缩与共同尾](canonical/relative_holder_thinness.md#rht-perturbation) | implies → [RH-SELF-MEAGER · C186正Hölder类在自身拓扑第一纲](canonical/relative_holder_thinness.md#rht-countable) | 全部α>0/M有限块相对闭；直径修正给1/m,n可数耗尽；范畴环境是H+自身，不能由C180宽层代替。；**derived-checked；准确矩形一步层独立完整证明与空白复算** |
| E302 | [RH-OBJECT · 矩形底边一步回缩与正Hölder并类](canonical/relative_holder_thinness.md#rht-object) | implies → [RH-GRAPH · 同一步紧完整源图与真实残差0](canonical/relative_holder_thinness.md#rht-graph) | 每个T、固定λ新定义全部K输入完整关系；J在K={T}、域外空；不是延拓一个未给原生F。；**derived-checked；准确矩形一步层独立完整证明与空白复算** |
| E303 | [RH-SINGLETON · 单点投影P的自身Baire边界](canonical/relative_holder_thinness.md#rht-boundary) | refutes → [RH-INTRINSIC-FALSE · 每个H+子集都自第一纲的错误推论](canonical/relative_holder_thinness.md#rht-boundary) | 单点{P}在自身拓扑为Baire；每个子集在环境H+第一纲不能改写成每个子集自第一纲。；**derived-checked；准确矩形一步层独立完整证明与空白复算** |

## 锥

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E20 | [C-RANK · 冻结秩夹逼](cone_markov.md#c-rank) ∧ [C-FACE · 面稳定与共同流形](cone_markov.md#c-face) ∧ [C-NORMAL · 共同法向/切向修正](cone_markov.md#c-normal) ∧ [C-AMEN · 参考面 amenability](cone_markov.md#c-amen) | conditional → [C-MSCQ · 原锥残差 MSCQ](cone_markov.md#c-mscq) | C13 单系统候选：同一个 proper nice 锥、冻结 CRSC、面稳定、法向/切向修正和该参考面 amenability 同时成立；不能只从秩与面稳定取得 MSCQ。退化分支与外部闭像接口仍须独立重构。；**candidate；原锥证明包路线及内部审计，不是规范层完整验收** |
| E36 | [C-RANK · 冻结秩夹逼](cone_markov.md#c-rank) | conditional → [C-FACE · 面稳定与共同流形](cone_markov.md#c-face) | nice、闭像及常秩核投影给面稳定；**candidate；C13 原锥证明包路线，完整步骤与退化分支尚待独立重构** |
| E37 | [C-FACE · 面稳定与共同流形](cone_markov.md#c-face) ∧ [C-NORMAL · 共同法向/切向修正](cone_markov.md#c-normal) ∧ [C-AMEN · 参考面 amenability](cone_markov.md#c-amen) | implies → [C-MSCQ · 原锥残差 MSCQ](cone_markov.md#c-mscq) | 法向流形修正与参考面切向误差界联合；**candidate；C13 原锥证明包路线，完整步骤与退化分支尚待独立重构** |
| E38 | [C-GLOBAL-AMEN · 固定 proper nice 锥的所有面 amenability](cone_markov.md#c-global-amen) ∧ [C-VERTEX-CRSC · 逐个顶点系统的冻结 CRSC 与闭像常秩](cone_markov.md#c-vertex-crsc) | conditional → [C-UNIV · 顶点系统普遍 MSCQ](cone_markov.md#c-univ) | C13 普遍版本：固定 proper nice 锥 C 的每个面 amenable；对每个在顶点满足冻结 CRSC（含闭像与邻域常秩）的 C¹ 系统，分别调用其参考面条件 MSCQ，故所有这类系统均 MSCQ。单系统的 C-AMEN 与 C-RANK 不足以推出全锥普遍量词；逆向的面嵌入证明仍按候选来源范围。；**C13 candidate；来源锥证明包及内部审计，未独立验收全部退化分支** |

## Markov

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E22 | [M-PSI · 同步 OT 残差 Ψ](cone_markov.md#m-psi) | conditional → [M-EXACT · exact-zero 与一般 gauge](topics/random_markov/compact_residual_boundaries.md#crb-general-gauge) | C14 原量词：非空紧 G，任意概率噪声域的联合可测自映射；同一个满概率噪声集内每个 Tξ 全 G 连续。CG1–CG7 独立证明核/cR 连续、不变律紧、全部不变目标及对应输入最优计划联合闭、取得/lsc；exact-zero iff 全律严格一般 gauge，不授予幂次或速率兼容。；**C14 同身份 CG1–CG7 完整独立重构；derived-checked** |
| E23 | [FS-OBJECT · 固定有限状态同步 OT 的完整耦合与不变律](topics/random_markov/finite_state_certificate.md#fs-object) | conditional → [M-FIN · 固定有限状态精确零集与锐顶点 EB](topics/random_markov/finite_state_certificate.md#fs-theorem) | 固定互异有限状态、同噪声位移 R、C-最优运输、所有不变律；每个对偶 tight-edge 分支的零成本顶点行边缘不变 iff 精确零集 iff 全律空间线性 W2/Ψ 界；锐常数为顶点比最大值。；**C15-v1 同版本完整独立证明；不推出动力收敛** |
| E42 | [M-COND · 二进制守恒边缘、Wν 与条件残差 R](topics/random_markov/conditional_refresh.md#cr-binary-object) ∧ [M-BINARY · 二进制刷新 a*>0 门](topics/random_markov/conditional_refresh.md#cr-binary-theorem) | equivalence → [COND-EB · 二进制 Wν/R 锐 EB 与速率](topics/random_markov/conditional_refresh.md#cr-binary-theorem) | C129-v1：固定同一守恒边缘 ν，有限 bit 条件刷新与 Wν/R；a*>0 等价统一线性 EB 和到目标的严格距离率，各锐常数只在此对象及全部律上成立，不是原同步 Ψ；**C129-v1 derived-checked，规范证明与空白逆向核验；来源 CM-M Theorem 6** |
| E43 | [G-COND · Gaussian Gibbs、W₂,Q 与条件残差 R_Q](topics/random_markov/conditional_refresh.md#cr-gaussian-object) ∧ [M-GAUSS · Gaussian ζ>0 谱门](topics/random_markov/conditional_refresh.md#cr-gaussian-object) | conditional → [G-COND-EB · Gaussian W₂,Q/R_Q 锐 EB](topics/random_markov/conditional_refresh.md#cr-gaussian-theorem) | C130-v1：同一个 Gaussian Gibbs 核，Q≻0、固定 p_i>0、有限二阶矩律；W₂,Q/R_Q 的锐 EB 系数 ζ^-1/2，到目标收缩因子 √(1−ζ) 只称有效，不是二进制 Wν/R 或同步 Ψ；**C130-v1 derived-checked，规范证明与空白逆向核验；来源 CM-M Theorem 8** |
| E45 | [M-RECOUP · C127 同一近极小 OT 对的回耦损失控制](topics/random_markov/moment_recoupling.md#mr-recoupling) ∧ [M-PSI · 同步 OT 残差 Ψ](cone_markov.md#m-psi) ∧ [M-CONTRACTION · 同一律类 d(μP)≤c₀d(μ), c₀<1](topics/random_markov/moment_recoupling.md#mr-recoupling) | conditional → [M-LINEAR-EB · C127 原同步 Ψ 的条件线性 EB](topics/random_markov/moment_recoupling.md#mr-recoupling) | C127：同一紧状态随机表示、不变律集与指定律类；对每个 μ 的输入 W₂ 最优同噪声对趋近同一个 Ψ inf，回耦损失 Δ≤χD² 且共同 c₀<1；才得 d≤(1+√χ)Ψ/(1−c₀)，非 exact-zero ⇔ gauge 的一般命题。；**derived-checked / MR2–MR3 同耦合证明；原生模型认证开放** |
| E222 | [M-COND · 二进制守恒边缘、Wν 与条件残差 R](topics/random_markov/conditional_refresh.md#cr-binary-object) ∧ [BIT-ONE · 固定守恒边缘的非均匀单 bit 核](topics/random_markov/one_bit_envelope.md#bit-object) | implies → [BIT-MOD · 全律最小非降模与原子强对偶](topics/random_markov/one_bit_envelope.md#bit-modulus) | C145：同一守恒边缘 ν 的 m=1 条件核，全部可测 Bernoulli 初律，0<a≤1、0<b<1；全部幅度 h≤M 可实现，有限测度分位与原子填充给 t≥0 的最小非降包络及对偶 inf。t=0 的 inf 未必有限乘子取得；饱和包络不是严格增 gauge，不是原 Ψ。；**derived-checked；BIT1–8 独立重构和逐式复核，最终空白范围另记** |
| E223 | [BIT-ONE · 固定守恒边缘的非均匀单 bit 核](topics/random_markov/one_bit_envelope.md#bit-object) | implies → [BIT-FLOW · 全初律绝对尾与精确律空间长度](topics/random_markov/one_bit_envelope.md#bit-length) | C145 同一单 bit 核与保持 u 的 Wν：全部初律、全部 k≥0 的实际 law-step 平方恰为 R_k²=E_k²−E_{k+1}²，精确律长度级数允许∞；最远端点初律同时取到每个时间最大绝对尾，尾趋0不授予相对几何率或样本路径有限长度。；**derived-checked；BIT9–15 独立推导，不转授多 bit、Gaussian 或原 Ψ** |
| E268 | [CF-GIBBS-DATA · 严格正概率β/有效pi/相关矩阵ρ(C)<1](topics/random_markov/conditional_refresh_interfaces.md#cfi-gibbs-object) | implies → [CF-GIBBS-EB · C173任意正权重条件Hamming EB](topics/random_markov/conditional_refresh_interfaces.md#cfi-gibbs-proof) | C173同一严格正概率β、有效实际Gibbs核、ρ(C)<1；全部律μ、任意w>0，有限条件TV r、加权Hamming成本与D_cond,w。K_w只为有效上界，不是原Ψ。；**derived-checked；自足证明及独立Astra复算，外部先行性另核** |
| E269 | [CF-GIBBS-DATA · 严格正概率β/有效pi/相关矩阵ρ(C)<1](topics/random_markov/conditional_refresh_interfaces.md#cfi-gibbs-object) ∧ [CF-GIBBS-WEIGHT · 指定wᵀ=1ᵀ(I-B)^-1及同一核](topics/random_markov/conditional_refresh_interfaces.md#cfi-gibbs-proof) | conditional → [CF-GIBBS-CONTRACT · C173指定加权两律收缩与唯一β](topics/random_markov/conditional_refresh_interfaces.md#cfi-gibbs-proof) | C173两律收缩只在构造的同w成立，θ∈[0,1)；β唯一不变。纤维应用另需共同常数/可测性。不把任意w的EB冒称任意w收缩。；**derived-checked；自足证明及独立Astra复算，外部先行性另核** |
| E270 | [CF-COMPACT-DATA · 固定ν的可数连续bit刷新完整对象](topics/random_markov/conditional_refresh_interfaces.md#cfi-compact-object) ∧ [BIT-ONE · 固定守恒边缘的非均匀单 bit 核](topics/random_markov/one_bit_envelope.md#bit-object) ∧ [BIT-MOD · 全律最小非降模与原子强对偶](topics/random_markov/one_bit_envelope.md#bit-modulus) ∧ [BIT-FLOW · 全初律绝对尾与精确律空间长度](topics/random_markov/one_bit_envelope.md#bit-length) | conditional → [CF-COMPACT-NOPOWER · C174固定ν全律尾却无任何正幂EB](topics/random_markov/conditional_refresh_interfaces.md#cfi-compact-object) | C174固定ν(2^-n)=2^-n、ν(0)=0与a_n=2^(-n²-4n-4)；调用同bit条件接口C145，全固定边缘律绝对尾趋零但每个目标球无任何正幂EB；不认证原Ψ或全K唯一不变。；**derived-checked；自足证明及独立Astra复算，外部先行性另核** |
| E271 | [CF-COMPACT-DATA · 固定ν的可数连续bit刷新完整对象](topics/random_markov/conditional_refresh_interfaces.md#cfi-compact-object) | implies → [CF-COMPACT-ENERGY · C174全部点对锐期望违约129/4096](topics/random_markov/conditional_refresh_interfaces.md#cfi-compact-energy) | C174全部K点对、同一个随机映射、输出和位移差同耦合，α=1/2约定的最小ε=129/4096。不是条件D_cond的律能量递推。；**derived-checked；自足证明及独立Astra复算，外部先行性另核** |
| E272 | [CF-TYPED-DATA · 二bit能量/固定ν拓扑/原Ψ假零三个见证](topics/random_markov/conditional_refresh_interfaces.md#cfi-boundary-object) | implies → [CF-TYPED-BARRIERS · C175条件残差/同步能量/联合拓扑分离](topics/random_markov/conditional_refresh_interfaces.md#cfi-topology) | C175三个对象分别冻结：二bitD_cond不能替入同步律能量；固定Leb ν的普通W2趋零不推Wν趋零；C144两原子原Ψ=0而D_cond>0。全部保持各自目标/边缘身份，不否定条件EB。；**derived-checked；自足证明及独立Astra复算，外部先行性另核** |
| E273 | [CF-REAL-DATA · 有限实坐标P2乘积目标及实际刷新核](topics/random_markov/conditional_refresh_interfaces.md#cfi-real-product) | implies → [CF-REAL-TOOLS · C176 / CF15 可测分位数、条件误差界与实际核收缩](topics/random_markov/conditional_refresh_interfaces.md#cfi-real-product) | C176-v1 / CF15有限m实坐标及P2目标/初律、pi>0和总概率≤1；分位数可测/层积分最优/条件混合保持同β_i边缘，实际共享刷新核收缩。只给有效常数，不是一般纤维结论。；**derived-checked；自足证明及独立Astra复算，外部先行性另核** |
| E284 | [LM-OBJECT · 实ℓ¹有限平稳链全量词](canonical/l1_markov_extension.md#lm-object) | conditional → [LM-SMOOTH · C181自由平滑的3024平方界](canonical/l1_markov_extension.md#lm-proof) | C181全部n,t≥1、随机A、平稳π及实ℓ¹数据；存在自由y_i，3024平方界；不要求可逆，不是指定算法输出。；**derived-checked；规范自足证明及列明导入门；独立接收范围按实际记录，不认证未读外部证明或历史行为** |

## 随机

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E29 | [STOCH · 期望距离收缩与路径 Dini 步长](holder_structure.md#stoch) ∧ [METRIC · 所指定度量完备](holder_structure.md#metric) | implies → [STOCH-LIMIT · C12-v1 给定度量完备的随机极限在闭 S 内](holder_structure.md#stoch-limit) | 给定度量完备、闭 S、不变域；期望收缩与 Dini；**9/19 修补版本** |

## 值域

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E46 | [H01 · 全局 RL 与固定参数 maximal](holder_structure.md#h01) ∧ [RHO · 最大根 ρ 与 h(r) 标量定位](canonical/full_fiber_coverage.md#fc-root) ∧ [PROPER · 有限维全纤维非空与 properness](canonical/finite_fiber_classification.md#ff-coercivity) | conditional → [W01 · C18 全纤维锐值域球](canonical/full_fiber_coverage.md#fc-global) | C18：n≥1、固定同参数全尺度graph-maximal，明确全目标完整纤维非空前件；任意锚、r>R、v严格在输出球内，FC2–7定位整个纤维。；**derived-checked / FC1–8 完整重构和独立接收** |
| E47 | [W01 · C18 全纤维锐值域球](canonical/full_fiber_coverage.md#fc-global) ∧ [REL-MAX · 同参数相对 graph-maximal 窗口](canonical/full_fiber_coverage.md#fc-object) ∧ [HE-EXT · 同常数 Hölder 扩张与固定参数图完成](canonical/holder_extension.md#he-extension) | conditional → [W02 · C18 固定窗完整纤维覆盖](canonical/full_fiber_coverage.md#fc-window) | C18固定窗：任意U/W、G同窗相对图极大，全尺度同参数completion；锚∈G、B(x0,r)⊂U、B(v0,s)⊂W、r>R、s>0。显示目标球内G的整个非空逆纤维等于completion完整纤维；不认定窗外身份。；**derived-checked / FC9–10 完整窗口证明** |
| E48 | [RHO · 最大根 ρ 与 h(r) 标量定位](canonical/full_fiber_coverage.md#fc-root) | limits → [W01 · C18 全纤维锐值域球](canonical/full_fiber_coverage.md#fc-global) | C18统一锐性：同参数一维C(p)=L(p_+)^γ，正目标唯一逆点；r≤R无正中心输出球，r>R时输出h(r)/λ唯一逆点x=r不属开球，故统一半径不能增大。；**derived-checked / FC11–12 同对象严格门与开球锐性** |

## 有限数据

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E49 | [QSAMPLE · 样本交叉兼容](canonical/finite_data_proxy.md#fd-object) ∧ [FD-LIFT · 有限 QP 的抬升插值与样本交叉界](canonical/finite_data_proxy.md#fd-cross) | implies → [QP · 严格凸 QP 与全局 N_m](canonical/finite_data_proxy.md#fd-qp) | 固定有限样本、λ>0、0<σ<1、a²=Mσ/2>0、全部样本对兼容；同一严格凸 QP 的有限抬升与变分不等式给全局 N_m/A_m，不依赖 C03 的无限图扩张或 C04。；**C19 derived-checked / FD-1–12 独立完整重建** |
| E50 | [QP · 严格凸 QP 与全局 N_m](canonical/finite_data_proxy.md#fd-qp) ∧ [Q-COVER · Cayley 参数 δ-覆盖](range_finite_data.md#q-cover) ∧ [D02 · 全对 RL 与指定尺度](foundations.md#d02) | conditional → [Q-BOUND · 正反纤维配对 Kδ 界](canonical/finite_data_proxy.md#fd-cover) | C20-v2：先继承 C19 的全部样本对兼容；样本与未知点属同一 RL 图，每个使用点对被 δ-覆盖且在测试尺度内（局部 δ≤R₀ 是充分门）。完整非空纤维须全部图点属该图并逐个覆盖；局部近对 RL 不自动认证远样本对兼容。；**C20-v2 derived-checked / FD-13–16；无尺度 v1 仍由 F36 反驳** |
| E51 | [Q-BOUND · 正反纤维配对 Kδ 界](canonical/finite_data_proxy.md#fd-cover) ∧ [Q-EVAL · 独立近端反演证书与误差分型](canonical/finite_data_proxy.md#fd-eval) | conditional → [Q-TOTAL · 覆盖、观测与反演三项总误差](canonical/finite_data_proxy.md#fd-total) | 真输出 v 的完整非空纤维逐图点 Cayley 参数覆盖、观测噪声 η、独立反演证书 e_x≥\|\|xhat−A_m^{-1}(vtilde)\|\|。若从单次 QP 求值生成 e_x，须合并 e_N 与候选参数固定点残差除以 1−σ；也可另给独立 e_x。噪声目标 vtilde 无需属原值域。；**C20-v2 derived-checked / FD-17–18；浮点误差须另认证** |
| E53 | [DEADBAND · deadband 精确逆跳跃与稳定代理](range_finite_data.md#deadband) | refutes → [Q-ADVANTAGE · 影子代理普遍优于定制正则化](range_finite_data.md#q-advantage) | 稳定代理不必是精确逆；恒等代理已有同半径，不能宣称普遍优越；**S23 显式实例** |

## 随机近端

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E54 | [RP-OBJECT · 有限维不一致二次近端与守恒边缘](canonical/random_proximal.md#rp-object) | implies → [RP-GAP · 活跃空间严格均方谱隙](canonical/random_proximal.md#rp-gap) | 有限维 H、有限正权重、H_i 半正定、b_i 在像中、V=共同核正交补非零；谱间隙只在 V 上。；**本轮独立推导；未核外部优先权** |
| E55 | [RP-OBJECT · 有限维不一致二次近端与守恒边缘](canonical/random_proximal.md#rp-object) ∧ [RP-GAP · 活跃空间严格均方谱隙](canonical/random_proximal.md#rp-gap) | implies → [RP-CONTRACTION · 条件 Wasserstein 收缩与不变律分类](canonical/random_proximal.md#rp-contraction) | 同一独立新索引同步耦合；固定守恒边缘 ν 与有限二阶矩；不变律分类是所有联合 P2 律。；**本轮独立推导；未核外部优先权** |
| E56 | [RP-CONTRACTION · 条件 Wasserstein 收缩与不变律分类](canonical/random_proximal.md#rp-contraction) ∧ [RP-OBJECT · 有限维不一致二次近端与守恒边缘](canonical/random_proximal.md#rp-object) | implies → [RP-EB · 真实条件 law-step 线性误差界](canonical/random_proximal.md#rp-eb) | 同一固定 ν、条件运输距离、整个混合核的真实 law-step 残差；双边常数 1±c、有限长度；不能换普通物理步长。；**本轮独立推导；未核外部优先权** |
| E57 | [RP-BRANCH · 分支残差零集是共同固定点](canonical/random_proximal.md#rp-branch) ∧ [RP-CONTRACTION · 条件 Wasserstein 收缩与不变律分类](canonical/random_proximal.md#rp-contraction) | limits → [OB-RP-BRANCH · 逐分支残差不识别混合不变律](canonical/random_proximal.md#rp-branch-gap) | 同一 RP-OBJECT 的不一致子模型中共同不动点为空；RP-BRANCH 使逐支推前残差在全部 P2 律上严格正，RP-CONTRACTION 仍给混合不变律。故分支残差不识别混合 law-step 零集；不同于二 bit 条件残差的 OB-RES。；**本轮独立推导；未核外部优先权** |
| E58 | [RP-SCALAR · 标量尖锐性与正物理步长](canonical/random_proximal.md#rp-scalar) | sharpness → [RP-EB · 真实条件 law-step 线性误差界](canonical/random_proximal.md#rp-eb) | 在双分支标量子族，c=a 且一般 EB 上界系数 1/(1-c) 与相对收缩 c^k 同时取等；不声称每个固定矩阵模型最优。；**本轮独立推导；未核外部优先权** |
| E108 | [FP-OBJECT · 同一目标的全局 prox 与指定选择核](topics/random_markov/proximal_selection_seam.md#ps-objects) | conditional → [FP-ABSORB · 固定目标平稳律的吸收支持](topics/random_markov/proximal_selection_seam.md#ps-absorption) | 同一个 proper Borel f 的全局 proximal 最小解、每个域内输入有非空解且 K 只选该集合；对每个支撑于 dom f 的概率律 π，πK=π iff π(A_K)=1。无需 ∫\|f\|，不适用于完整非凸次梯度 resolvent 或随机换目标。；**C62-v2 主吸收等价 derived-checked；C62-v1 的附带纤维等式另由 E195 反驳** |
| E109 | [FP-SEAM · 非乘积 prox 的闭图与核接缝](topics/random_markov/proximal_selection_seam.md#ps-example) ∧ [FP-ABSORB · 固定目标平稳律的吸收支持](topics/random_markov/proximal_selection_seam.md#ps-absorption) | conditional → [FP-NOEB · 完整 W2 邻域的 law-step gauge 障碍](topics/random_markov/proximal_selection_seam.md#ps-no-eb) | 固定二维非乘积 group-ℓ0、λ=1 与 fair tie 核；唯一不变律 δ0，μk=(1−ε)δ0+εδakv 在任意给定完整 W2 邻域中可取固定 ε>0，真实 law-step→0 而到不变律距离→√(2ε)>0。非 Feller 接缝与闭 prox 图并存。；**C63 全图、全部平稳点与显式最优运输重算；V10 仅有限代数** |
| E304 | [NP-OBJECT · 全局prox、物理/支持/运输选择合同](canonical/global_proximal_selection.md#npr-objects) | conditional → [NP-PHYSICAL · 同物理联合律零参考强制吸收](canonical/global_proximal_selection.md#npr-physical) | 实际条件核、零L2参考及a.s.消失反射；近似版固定同一物理联合律并有实际L2趋零界，点态幂转L2仅γ≤1；m步仅得K^m=δx。；**derived-checked；直接完整证明、父级与独立空白复算** |
| E305 | [NP-OBJECT · 全局prox、物理/支持/运输选择合同](canonical/global_proximal_selection.md#npr-objects) | conditional → [NP-ANCHORED · 全局极小点的1/2/3锚界](canonical/global_proximal_selection.md#npr-common-minimizer) | p为当前proper目标全局极小点，输出为完整全局近端最小解；全部λ、输入与选择，最近锚另需存在；不输出Fejer或全对模。；**derived-checked；直接完整证明、父级与独立空白复算** |
| E306 | [NP-OBJECT · 全局prox、物理/支持/运输选择合同](canonical/global_proximal_selection.md#npr-objects) | conditional → [NP-AE · 有限维完整prox几乎处处单值](canonical/global_proximal_selection.md#npr-ae-singleton) | n有限、f proper lsc、h*= (λf+\|\|·\|\|²/2)*在开U有限且每输入prox非空；a.e.单值，政策同律另需实际条件输入由U支撑且绝对连续。；**derived-checked；直接完整证明、父级与独立空白复算** |
| E307 | [FP-SEAM · 非乘积 prox 的闭图与核接缝](topics/random_markov/proximal_selection_seam.md#ps-example) | conditional → [NP-NOISE · 指定二维密度卷积政策无关且强Feller](canonical/global_proximal_selection.md#npr-convolution) | 同一C63二维完整prox、Borel支持政策与L1概率密度；直接证明椭圆tie集零测及密度平移L1连续，只给改变输入的新核强Feller/政策无关。；**derived-checked；直接完整证明、父级与独立空白复算** |
| E308 | [NP-OBJECT · 全局prox、物理/支持/运输选择合同](canonical/global_proximal_selection.md#npr-objects) ∧ [FP-ABSORB · 固定目标平稳律的吸收支持](topics/random_markov/proximal_selection_seam.md#ps-absorption) | conditional → [NP-SUPPORT · 坐标稀疏二次全部支撑及平稳分类](canonical/global_proximal_selection.md#npr-finite-support) | 有限维坐标ℓ0、H正定、κ/λ>0；全部支撑含空集，实际证明每个完整纤维非空有限及每成员正概率；吸收须每个其他支撑严格败分。；**derived-checked；直接完整证明、父级与独立空白复算** |

## 例库

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E59 | [EX-ROT · 纯旋转完整图与 resolvent](canonical/example_atlas.md#ex01) | refutes → [OB-STRONG · J 严格收缩必推出 F 强单调（错误）](canonical/example_atlas.md#ex01) | 全图 R²、每个 ω,λ>0，完整 J 的 Lip 严格小于 1，而 F 的单调内积恒为 0；无附加条件的逆推论错误。；**本轮独立推导；仅此例/族** |
| E60 | [EX-DIAG · 正紧对角无限维尾方向](canonical/example_atlas.md#ex02) | refutes → [OB-GAUGE · 严格单调+cocoercive 必有趋零 gauge EB（错误）](canonical/example_atlas.md#ex02) | H=ℓ² 的同一个 F；对每个趋零 ψ，不存在任意局部统一 C,δ；有限维截断不继承反例。；**本轮独立推导；仅此例/族** |
| E61 | [EX-CUBIC · 三次映射与完整 J](canonical/example_atlas.md#ex03) | implies → [EX-MODULI · 固定/移动目标与算法残差三种精确模](canonical/example_atlas.md#ex03) | F=x³ 的固定目标 q=1/3 模 1、两变量模 2^(2/3)、Gλ=I−JλF 局部模下确界 λ^(−1/3)；对象及取到性不同。；**本轮独立推导；仅此例/族** |
| E105 | [DR-OBJECT · DR 算法残差及两种集合几何](topics/examples/dr_tangency_transversality.md#dr-objects) | conditional → [DR-TAN · GX-069 切触 DR 的半阶真残差](topics/examples/dr_tangency_transversality.md#dr-tangent) | C=横轴、D=抛物线、G=I-T，投影管 U={b>−1/2}；对全部零附近输入的真算法残差给最优半阶模 1，不把法锥和 N_C+N_D 当 G。；**C60 完整投影参数与取等序列重算** |
| E106 | [DR-OBJECT · DR 算法残差及两种集合几何](topics/examples/dr_tangency_transversality.md#dr-objects) | conditional → [DR-TRANS · GX-070 横截 DR 的精确线性模](topics/examples/dr_tangency_transversality.md#dr-transverse) | 改为夹角 θ∈(0,π/2) 的两条横截线、同一 DR 公式；G=I−cosθ Qθ，全域 MR/MSR 精确模 1/sinθ，实际 T 轨道因子 cosθ；是另一对象。；**C61 反射与奇异值恒等式重算** |
| E115 | [IS-OBJECT · 身份与平方并图的完整关系](topics/examples/identity_square_branch_union.md#is-object) | conditional → [IS-OP · 原算子真残差锐半阶](topics/examples/identity_square_branch_union.md#is-operator-eb) | F(x)={x,x²} 完整图，S={0}；0<\|x\|<1 时真 r_F=x²，最优半阶模 1；最近逆点量词不能替代全部局部逆像。；**C66 完整纤维计算** |
| E116 | [IS-OBJECT · 身份与平方并图的完整关系](topics/examples/identity_square_branch_union.md#is-object) | conditional → [IS-STEP · 指定分支与完整最小步残差分离](topics/examples/identity_square_branch_union.md#is-resolvent) | 固定 λ>0，完整 J 包括身份根、近平方根与远平方根；指定 J₁ 线性步模 (1+λ)/λ，完整 inf 步模 1/√λ 的局部半阶；远根不得删。；**C67 完整方程和三根渐近** |
| E117 | [IS-OBJECT · 身份与平方并图的完整关系](topics/examples/identity_square_branch_union.md#is-object) | conditional → [IS-RL · 同输入跨支碰撞](topics/examples/identity_square_branch_union.md#is-collision) | 任意固定 λ>0、任意零邻域内两支图点可有相同 Minty 输入而不同 Cayley 输出；故包含两支的局部完整图无任意正指数全对 RL。；**C68 同输入碰撞** |
| E129 | [DS-OBJECT · 闭完整对角加离散竖支关系](topics/examples/diagonal_spike_relation.md#ds-object) | conditional → [DS-EB · 真 EB 与目标邻域残差分离](topics/examples/diagonal_spike_relation.md#ds-eb) | 完整 F(0)={0}∪{1/n}、F(x)={x}；r_F=\|x\| 真线性 EB，但右端 d(y,F(0)) 的中心逆误差无任何零消失 gauge。；**C72 完整逆纤维与同一目标序列** |
| E130 | [DS-OBJECT · 闭完整对角加离散竖支关系](topics/examples/diagonal_spike_relation.md#ds-object) | conditional → [DS-PPA · 完整近端全选择有限长度收敛](topics/examples/diagonal_spike_relation.md#ds-ppa) | 每个 λ>0、每个 p 和完整 J 的每条合法路径，步残差 (λ/(1+λ))\|p\|，最坏因子 1/(1+λ)，总长 \|p0\|。；**C73 全部纤维和望远镜证明** |
| E131 | [DS-OBJECT · 闭完整对角加离散竖支关系](topics/examples/diagonal_spike_relation.md#ds-object) | conditional → [DS-RL · 锐零锚与全对跨支碰撞](topics/examples/diagonal_spike_relation.md#ds-rl) | 固定任意 λ>0，零锚全完整图锐 L=1；两趋零图点同 Minty 输入而不同反射输出，任意 ω(0)=0 全对模失败。；**C74 同输入碰撞** |
| E132 | [DS-OBJECT · 闭完整对角加离散竖支关系](topics/examples/diagonal_spike_relation.md#ds-object) | conditional → [DS-QUAD · 完整图精确二参数区](topics/examples/diagonal_spike_relation.md#ds-quadratic) | 局部及全域同一全对二参数 ab≥μa²+ρb² 的精确区 μ<0,ρ<0,μρ≥1/4；跨支差实现所有斜率。；**C75 二次式端点核验** |
| E136 | [HP-OBJECT · 异维数分段抛物映射及完整图](topics/examples/hemiregular_piecewise_parabola.md#hp-object) | conditional → [HP-FIXED · 锐半阶固定目标与线性最近逆点](topics/examples/hemiregular_piecewise_parabola.md#hp-fixed) | Θ:R²→R，零目标完整残差 \|a\|+b²；固定目标最高半阶模 1，最近逆点线性模 1，全部逆点只半阶。；**C76 独立全纤维与取等** |
| E137 | [HP-OBJECT · 异维数分段抛物映射及完整图](topics/examples/hemiregular_piecewise_parabola.md#hp-object) | conditional → [HP-MR · 共同窗口锐半阶两变量 MR](topics/examples/hemiregular_piecewise_parabola.md#hp-mr) | 全部 \|a\|,\|b\|,\|y\|≤1/4，负目标开放端点以闭包求距离，d((a,b),Θ⁻¹(y))≤\|Θ(a,b)−y\|^{1/2} 且锐。；**C77 全情形直接证明** |
| E138 | [HP-OBJECT · 异维数分段抛物映射及完整图](topics/examples/hemiregular_piecewise_parabola.md#hp-object) | limits → [HP-GRAPH · 原点连续但任意参考产品邻域非闭图](topics/examples/hemiregular_piecewise_parabola.md#hp-graph) | 原点连续不产生整个参考产品邻域内的闭图；异维数映射没有同空间 PPA/Cayley/RL 坐标。；**GX-076 负侧接缝极限** |
| E139 | [ABS-OBJECT · 绝对值次梯度完整图](topics/examples/absolute_value_subgradient.md#av-object) | conditional → [ABS-OP · 原算子残差跳跃与逆像钉住](topics/examples/absolute_value_subgradient.md#av-operator) | 完整 ∂\|x\|，x≠0 真残差恒 1，\|y\|<1 完整逆像 {0}；固定零目标及两变量 MR 局部线性系数下确界 0。；**C78 全纤维计算** |
| E140 | [ABS-OBJECT · 绝对值次梯度完整图](topics/examples/absolute_value_subgradient.md#av-object) | conditional → [ABS-PROX · 完整软阈值近端的锐步 EB](topics/examples/absolute_value_subgradient.md#av-prox) | 固定任意 λ>0，完整软阈值 J；\|p\|<λ 步残差 \|p−Jp\|=\|p\|，fixed-point EB 锐系数 1；全图线性 RL 常数 1。；**C79 完整近端与反射** |
| E143 | [SIN-OBJECT · 正值正弦完整图与 Minty 坐标](topics/examples/positive_sine_phase.md#sin-object) | conditional → [SIN-PHASE · 临界全对三分之一阶及步长三相](topics/examples/positive_sine_phase.md#sin-phase) | 完整 F=2+sin x；固定 λ<1 全图线性锐常数，λ=1 奇 π 参数窗全对最高 1/3 阶和缩窗下确界，λ>1 同输入碰撞；无界全图次线性另受周期平移阻断。；**C81 割线、全对积分界与碰撞重算** |
| E144 | [SIN-OBJECT · 正值正弦完整图与 Minty 坐标](topics/examples/positive_sine_phase.md#sin-object) | conditional → [SIN-TARGET · 非零目标 3 的锐半阶 EB](topics/examples/positive_sine_phase.md#sin-target) | 同一完整映射，但目标为3、参考输入π/2；固定目标最高局部幂1/2，缩窗可行系数下确界√2，不称固定正窗取到该系数；双侧扰动目标y>3为空逆像，不能扩成两变量MR。；**C82 完整逆纤维与余弦渐近重算** |
| E146 | [BS-OBJECT · 有界平方完整图与自然 Minty 域](topics/examples/bounded_square_minty.md#bs-object) | conditional → [BS-PHASE · 左端点 Minty 折叠的锐全对相变](topics/examples/bounded_square_minty.md#bs-phase) | 同一完整有界图 F(x)=x², \|x\|≤1；固定 λ<1/2 全图线性锐模；λ=1/2 左端点全对最高 1/2 阶、锐常数 2√2；λ>1/2 内折叠同输入碰撞。只在自然输入域谈完整 J。；**C83-v1 割线和完整端点约束重算** |
| E147 | [BS-OBJECT · 有界平方完整图与自然 Minty 域](topics/examples/bounded_square_minty.md#bs-object) | conditional → [BS-ZERO · 零点半阶真残差与两侧合法路径](topics/examples/bounded_square_minty.md#bs-zero) | 同一图 S={0}, r_F(x)=x² 给零点固定目标半阶 EB 锐模 1；λ=1/2 时正输入路径 k p_k→2，负输入有限次离开 D=[−1/2,3/2]。；**C84-v1 全纤维与迭代重算** |
| E149 | [SR-OBJECT · 负平方根的受限图与母图身份](topics/examples/restricted_root_graph.md#sr-object) | conditional → [SR-GEOMETRY · 短图的锐 LT 与全对 RL 常数](topics/examples/restricted_root_graph.md#sr-geometry) | 严格固定受限图 Γ={(t²,−t):0≤t≤1/4} 和 λ=1；全部图点对的锐 LT τ=2、线性 RL L=3、cohypomonotone ρ=1/2；零点右窗无有限 hypomonotone 系数。；**C85-v1 全点对参数化重算** |
| E150 | [SR-OBJECT · 负平方根的受限图与母图身份](topics/examples/restricted_root_graph.md#sr-object) | conditional → [SR-ESCAPE · 受限图真二次 EB 与无第二步](topics/examples/restricted_root_graph.md#sr-escape) | 同一完整受限 F_U 的自然输入域 D=[−3/16,0]；真输出残差 r_F(x)=√x 给 q=2 的固定零目标锐系数 1，但每个非零合法输入的唯一输出为正，故不在 D。；**C86-v1 全纤维与自然域核算** |
| E151 | [SR-OBJECT · 负平方根的受限图与母图身份](topics/examples/restricted_root_graph.md#sr-object) | conditional → [SR-PARENT · 完整母图远支、碰撞与路径发散](topics/examples/restricted_root_graph.md#sr-parent) | 改为另一个半直线完整母关系F∞(x)={−√x}当x≥0、否则为空，固定λ=1时须重新求全部根：J(0)={0,1}同输入碰撞排除零消失全对RL；非零路径第一步后为正且趋+∞。；**C87-v1 新对象完整根和动力重算** |
| E157 | [IS-OBJECT · 身份与平方并图的完整关系](topics/examples/identity_square_branch_union.md#is-object) | conditional → [IS-MR · 完整并图共同窗口两变量半阶 MR](topics/examples/identity_square_branch_union.md#is-mr) | 固定完整 F(x)={x,x²}；任意 0<δ≤1/3、全部 \|x\|,\|y\|<δ，完整逆像距离 ≤ 完整输出残差的平方根，系数 1 取等且对称系数 1 窗最大半径 1/3；逆 Hölder–Aubin 须对 z∈F⁻¹(u)∩窗全称。最近逆点线性律与近端步残差不替代此量词。；**C92-v1 旧 CCA-M14 独立重算，最大窗口为新增推导** |
| E158 | [BN-OBJECT · 完整闭球法锥及零集](topics/examples/ball_normal_cone.md#bn-object) | conditional → [BN-GEO · 法锥全图参数区与锐非扩张反射](topics/examples/ball_normal_cone.md#bn-geometry) | m≥1、完整 N_B、全部 λ>0 与全部图点对；J=P_B、R=2P_B−I；二参数区 μ≤0、ρ≤0，反射全域线性 RL 锐 1；无界全对 γ<1 失败。；**C93-v1 完整法锥及投影代数重算** |
| E159 | [BN-OBJECT · 完整闭球法锥及零集](topics/examples/ball_normal_cone.md#bn-object) | conditional → [BN-REG · 真空 MSR 与逆像扰动不稳定](topics/examples/ball_normal_cone.md#bn-regularity) | 每个参考 (x̄,0), x̄∈B，固定零目标 S=B 且域外残差 +∞：每个正 MSR 系数可用、下确界 0；反向扰动目标 y=−t e 于边界或 y=t e 于内部使全部正指数 MR/HREG 及 inverse Aubin 失败。κ=0 的全邻域式不预设 0·∞。；**C94-v1 固定目标真空与两变量不稳定分离** |
| E160 | [IS-OBJECT · 身份与平方并图的完整关系](topics/examples/identity_square_branch_union.md#is-object) ∧ [NT-OBJECT · 同图全对非 tied 二参数条件与 Minty 坐标](canonical/non_tied_cayley.md#nt-object) | conditional → [IS-SEMI · 并图二参数全对区域与正 A 门冲突](topics/examples/identity_square_branch_union.md#is-semimono) | 完整 F(x)={x,x²} 或双支共同原点窗的所有图点对；跨支割线斜率实现每个实 t，故 Σ={μ<0,ρ<0,μρ≥1/4}。任意 λ>0 对有效参数均有 A=1+λμ+ρ/λ≤0 与 Δ≤0；C89/C91 的 A>0,Δ≥0 联合门在同图不可调用，不是对其定理的反例。；**C95-v1 来源 GX-068 精确区域独立重算及 C89 条件对照** |
| E161 | [BNI-OBJECT · 有界负恒等完整关系与自然域](topics/examples/bounded_negative_identity.md#bni-object) | conditional → [BNI-MINTY · 步长一折叠与全对锐模](topics/examples/bounded_negative_identity.md#bni-minty) | 固定有界完整 F(x)={−x} (\|x\|≤1)、每个 λ>0、全图全部图点对；λ≠1 时线性和次线性锐 RL 常数由直径 2 给出；λ=1 时自然域 {0} 的完整纤维多值，任意零消失全对模失败。真残差 EB 不给输入覆盖。；**C96-v1 全图剪切和端点取等重算** |
| E162 | [BNI-OBJECT · 有界负恒等完整关系与自然域](topics/examples/bounded_negative_identity.md#bni-object) ∧ [BNI-MINTY · 步长一折叠与全对锐模](topics/examples/bounded_negative_identity.md#bni-minty) | conditional → [BNI-PATH · 所有合法路径的步长相变](topics/examples/bounded_negative_identity.md#bni-path) | 同一完整图、同一固定 λ 与全部合法初值；逐步核 p_k∈D_λ：λ<2 非零路径有限步越域（λ=1 仅零路径无限合法），λ=2 二周期，λ>2 所有路径锐线性收敛而反射模 >1。不跨步长转授。；**C97-v1 完整纤维和闭式迭代重算** |
| E163 | [SB-OBJECT · 完整斜旋转加圆盘法锥](topics/examples/skew_ball_inverse.md#sb-object) | conditional → [SB-INVERSE · 完整逆像的全域锐半阶 MR](topics/examples/skew_ball_inverse.md#sb-inverse) | 完整 F=K+N_B、二维单位盘、全部目标与全部图点；全图三类图点对给 d²≤2e，故对 0<q≤1/2 逆映射与 x∈B 的两变量 MR 全域锐系数 2^(1−q)；q>1/2 于非零边界参考失败。不声称反射 RL。；**C98-v1 完整法向射线、逆像与取等重算** |
| E164 | [SB-OBJECT · 完整斜旋转加圆盘法锥](topics/examples/skew_ball_inverse.md#sb-object) ∧ [SB-INVERSE · 完整逆像的全域锐半阶 MR](topics/examples/skew_ball_inverse.md#sb-inverse) | conditional → [SB-BOUNDARY · 非零边界目标的局部锐半阶](topics/examples/skew_ball_inverse.md#sb-boundary) | 同一图的每个单位 x̄、非零 ȳ=Kx̄；完整固定目标纤维和近边界法向射线共同取等，固定目标 MSR、两变量 MR 与逆映射局部半阶下确界 √2；原点零目标的局部线性正则是不同参考。；**C99-v1 同一取等序列与全部纤维验证** |
| E165 | [BNS-OBJECT · 有界负平方完整图与自然域](topics/examples/bounded_negative_square.md#bns-object) | conditional → [BNS-MINTY · 全图 RL 的步长相变与锐半阶](topics/examples/bounded_negative_square.md#bns-minty) | 同一完整 F(x)={−x²} on [0,1/2]；固定 λ>0，全图全部图点对。λ<1 线性 RL 锐 (1+λ)/(1−λ)，λ=1 全图最大指数 1/2、锐 L=2 和次临界 (NS5)，λ>1 同输入跨点碰撞。自然域 Dλ 以完整 gλ 图计算，不声称满输入覆盖。；**C100-v1 从 GX-053 全部点对独立重算** |
| E166 | [BNS-OBJECT · 有界负平方完整图与自然域](topics/examples/bounded_negative_square.md#bns-object) ∧ [BNS-MINTY · 全图 RL 的步长相变与锐半阶](topics/examples/bounded_negative_square.md#bns-minty) | conditional → [BNS-ZERO · 真零残差与每个正侧路径越域](topics/examples/bounded_negative_square.md#bns-zero) | 同一完整图、S={0}、输出 x∈[0,1/2] 的真全纤维残差 x²；固定 λ=1、每个 p0∈D1=[0,1/4] 和所有逐步合法路径：零路径恒零，正输入唯一分支严格增加并有限步越自然域。全图半阶和零残差半阶不提供收缩兼容及留域。；**C101-v1 真残差与完整 J 的合法路径独立重算** |
| E167 | [SCD-OBJECT · 完整 ℓ² 斜等距加紧对角](topics/examples/skew_compact_diagonal.md#scd-object) | conditional → [SCD-INVERSE · 锐全局逆像与非 rectangular 见证](topics/examples/skew_compact_diagonal.md#scd-inverse) | 同一完整实 ℓ² 图 F=D+B，全域全部目标与输入；逐块奇异值 {1,1+ab} 给锐全局 MR 1；x=0,v=(1/n)∈ran F 与有限支撑 z^(N) 谐和发散直接否定 rectangularity。强单调/cocoercivity 零模与全域双射同时成立。；**C102-v1 从 GX-059 重算并移除外部 BWY 等价依赖** |
| E168 | [SCD-OBJECT · 完整 ℓ² 斜等距加紧对角](topics/examples/skew_compact_diagonal.md#scd-object) ∧ [SCD-INVERSE · 锐全局逆像与非 rectangular 见证](topics/examples/skew_compact_diagonal.md#scd-inverse) | conditional → [SCD-PROX · 严格近端收缩与锐非严格反射](topics/examples/skew_compact_diagonal.md#scd-prox) | 同一完整图、每个固定 λ>0 与每个整数 m≥0；全部输入的 J 全域，能量和高块序列给 \|\|J^m\|\|=(1+λ²)^(−m/2)；同参数全图反射锐 L=1。近端严格收缩不授予反射严格模，亦不改原算子残差坐标。；**C103-v1 完整块逆和高块极限独立重算** |
| E169 | [VO-OBJECT · 完整 Volterra 积分图](topics/examples/volterra_integration.md#vo-object) | conditional → [VO-GRAPH · 非 rectangular 与无消失 gauge 真 EB](topics/examples/volterra_integration.md#vo-graph) | 同一完整实 L² Volterra 图；全部图点与目标，固定零集 {0}；零均值方向给单调非严格、非 paramonotone 与非 rectangular 直接见证；任意右极限零 gauge、任意小球与残差窗，高频单位向量否定统一真残差 EB。不是近端步残差。；**C104-v1 GX-060 独立重算** |
| E170 | [VO-OBJECT · 完整 Volterra 积分图](topics/examples/volterra_integration.md#vo-object) ∧ [VO-GRAPH · 非 rectangular 与无消失 gauge 真 EB](topics/examples/volterra_integration.md#vo-graph) | conditional → [VO-PROX · 全域近端逐点强收敛但有限幂范数 1](topics/examples/volterra_integration.md#vo-prox) | 同一完整图、每个固定 λ>0；全域 J 单值，全图全对线性 RL 锐 L=1；对每个整数 k≥1 范数 \|\|J^k\|\|=1，但对每个固定 p 强收敛。步残差无统一消失 gauge EB 另以高频输入证明，不从真残差失败直接转授。；**C105-v1 能量、稠密值域与高频方向直接证明** |
| E171 | [NC-OBJECT · 负三次完整图与三根 Minty 输入](topics/examples/negative_cubic_branch.md#nc-object) | conditional → [NC-BRANCH · 图块锐全对反射与完整图碰撞](topics/examples/negative_cubic_branch.md#nc-branch) | 同一全域 F(x)=−x³；固定 λ>0，完整 J(0) 三根否定任何全图零消失 RL；仅在指定 G_M、M>0、3λM²<1，全部图块点对有锐 L=(1+3λM²)/(1−3λM²)，自然域只 D_M。局部图块绝不认证完整 J 排他。；**C106-v1 从 GX-054 完整根与割线重算** |
| E172 | [NC-OBJECT · 负三次完整图与三根 Minty 输入](topics/examples/negative_cubic_branch.md#nc-object) ∧ [NC-BRANCH · 图块锐全对反射与完整图碰撞](topics/examples/negative_cubic_branch.md#nc-branch) | conditional → [NC-REGULARITY · 固定/两目标模与受限路径越域](topics/examples/negative_cubic_branch.md#nc-regularity) | 同一完整原图真残差与全部目标的完整逆像给固定零目标锐 1/3 系数 1、两目标锐 1/3 系数 2^(2/3)；另固定上述 G_M 与每个非零逐步合法输入，指定 T_M 路径有限步越 D_M。路径结论不涉及完整多值 J 的全部选择。；**C107-v1 立方差与留域反证，模与 EX03 符号对应** |
| E173 | [IP-OBJECT · 孤立零图点与极点支完整关系](topics/examples/isolated_pole_relation.md#ip-object) | conditional → [IP-MINTY · 全步长完整近端纤维与锐 RL](topics/examples/isolated_pole_relation.md#ip-minty) | 同一完整 F(0)={0}, F(x)={−1/x} (0<x≤ε)，0<ε<1；对每个固定 λ>0 的全部图点对及完整 J 纤维。λ≤ε² 的 J(0) 两支排除零消失全对模；λ>ε² 的全图锐线性 L=(λ+ε²)/(λ−ε²)，但自然域不含零输入球，亦无全图次线性模。；**C108-v1 从 GX-055 完整图和所有步长独立重算** |
| E174 | [IP-OBJECT · 孤立零图点与极点支完整关系](topics/examples/isolated_pole_relation.md#ip-object) ∧ [IP-MINTY · 全步长完整近端纤维与锐 RL](topics/examples/isolated_pole_relation.md#ip-minty) | conditional → [IP-RESIDUAL · 残差逃逸、空目标纤维与无非零无限路径](topics/examples/isolated_pole_relation.md#ip-residual) | 同一完整图和 S={0}；每个 q>0 的全域有限残差比 x^(q+1) 与局部零系数下确界；小非零目标逆像为空。对每个固定 λ>0、每条逐步合法的完整 J 路径，仅恒零可无限延续；λ>2ε² 的 J 严格 Lipschitz 仍非自然域自映射。；**C109-v1 真残差、完整逆纤维与逐步留域直接证明** |
| E175 | [RS-OBJECT · 有理无理符号阶梯完整图](topics/examples/rational_irrational_staircase.md#gx056-object) | conditional → [RS-FIBERS · 算术完整纤维与锐全对 RL 门槛](topics/examples/rational_irrational_staircase.md#gx056-fibers) | 同一完整有理/无理双水平图、0<δ<1/2、每个固定 λ>0、全部图点对及全部 J 纤维；λ>δ 当且仅当全图线性 RL，锐 L=(λ+δ)/(λ−δ)。λ≤δ 零消失模失败；亚临界 λ 的有理/无理性质决定精确碰撞与单值断裂，任何情形零输入均无球覆盖。；**C110-v1 GX-056 锐界、完整纤维和算术端点独立重算** |
| E176 | [RS-OBJECT · 有理无理符号阶梯完整图](topics/examples/rational_irrational_staircase.md#gx056-object) ∧ [RS-FIBERS · 算术完整纤维与锐全对 RL 门槛](topics/examples/rational_irrational_staircase.md#gx056-fibers) | conditional → [RS-RESIDUAL · 真残差、最小步界与路径有限终止](topics/examples/rational_irrational_staircase.md#gx056-residual) | 同一完整图 S={0}；每个 q>0 和固定 0<η≤δ 输入窗 \|x\|<η 的真全纤维 EB 最小系数恰为η>0，只有η↓0的缩窗下确界为0。另对每个固定λ>0全部自然域最小步残差有锐系数1+δ/λ；每条非零合法完整J路径有限步终止。近零输入无coverage，不能互授残差/步/路径结论。；**C111-v1 完整逆像、最小步纤维及有限路径独立重算** |
| E177 | [BNS-MINTY · 全图 RL 的步长相变与锐半阶](topics/examples/bounded_negative_square.md#bns-minty) ∧ [RS-FIBERS · 算术完整纤维与锐全对 RL 门槛](topics/examples/rational_irrational_staircase.md#gx056-fibers) ∧ [GX57-OBJECT · 负平方与阶梯的完整乘积](topics/examples/product_splice.md#gx057-object) | conditional → [GX57-PHASE · 完整乘积全图 RL 步长相变](topics/examples/product_splice.md#gx057-rl-phase) | 固定完整 Euclidean 直积 A×B 与同一步长全部图点对；δ<λ<1 的全图线性锐 L 是两坐标锐值最大，λ≤δ 与 λ>1 分别由阶梯近碰撞与第一坐标真碰撞否定零消失模，λ=1 的最大全图指数仅 1/2。完整 J=J_A×J_B；输入窗或图窗是不同范围。；**C113-v1 两完整分量全对量词及乘积几何重算** |
| E178 | [GX57-OBJECT · 负平方与阶梯的完整乘积](topics/examples/product_splice.md#gx057-object) ∧ [GX57-PHASE · 完整乘积全图 RL 步长相变](topics/examples/product_splice.md#gx057-rl-phase) | sharpness → [GX57-SHARP · 全乘积与图/输入窗口的锐半阶模分离](topics/examples/product_splice.md#gx057-sharp-product-half) | 同一完整乘积固定 λ=1；全部图点对的半阶锐系数由 (P15) 单变量最大式给出且严格 >2；临界点同时限制第二输出的图邻域锐系数 2，只限制输入的任何固定非零第二窗则锐系数 >2，缩窗下确界 2。不得从分量锐系数逐项取最大替完整半阶模。；**C114-v1 跨坐标平方和、类型分解与端点导数证明** |
| E179 | [GX57-OBJECT · 负平方与阶梯的完整乘积](topics/examples/product_splice.md#gx057-object) ∧ [BNS-ZERO · 真零残差与每个正侧路径越域](topics/examples/bounded_negative_square.md#bns-zero) ∧ [RS-RESIDUAL · 真残差、最小步界与路径有限终止](topics/examples/rational_irrational_staircase.md#gx056-residual) | conditional → [GX57-ZERO · 乘积真半阶残差与仅恒零无限路径](topics/examples/product_splice.md#gx057-zero-eb) | 同一完整乘积与零集 {(0,0)}；所有有限真残差点上锐半阶 EB 系数 1，任意正第一目标/非零小第二目标缺逆像。每个固定 λ>0 的逐步合法完整 J 路径若初值非零必有限步终止，唯一无限路径恒零；残差界与图窗半阶不提供留域。；**C112-v1 完整乘积残差和两个坐标的合法步预算证明** |
| E188 | [VO-OBJECT · 完整 Volterra 积分图](topics/examples/volterra_integration.md#vo-object) ∧ [VAD-OBJECT · 伴随 Volterra 完整图与时间反射](topics/examples/adjoint_volterra.md#av-object) | conditional → [VAD-GRAPH · 右端点逆像与消失 gauge 障碍](topics/examples/adjoint_volterra.md#av-graph) | 同一实 L² 完整图，以 U f(t)=f(1−t) 酉共轭 V*=UVU；GX-061 的 y(1)=0 逆像、直接图几何和任意消失 gauge 真残差由完整纤维、高频方向逐项核。GX-060/061 是方向观察，不是两个独立等距不变量例型；未核的目录标签/外部归属不随共轭自动结案。；**C120-v1 Z07 GX-061 与 CCA-M10 独立对照** |
| E189 | [VAD-OBJECT · 伴随 Volterra 完整图与时间反射](topics/examples/adjoint_volterra.md#av-object) ∧ [VAD-GRAPH · 右端点逆像与消失 gauge 障碍](topics/examples/adjoint_volterra.md#av-graph) ∧ [VO-PROX · 全域近端逐点强收敛但有限幂范数 1](topics/examples/volterra_integration.md#vo-prox) | conditional → [VAD-PROX · 酉共轭近端的点态强收敛](topics/examples/adjoint_volterra.md#av-prox) | 固定同一 λ>0、完整 J_{λV*}=U J_{λV}U 与所有图点对；近端核公式直接反演，酉共轭传递每个固定输入的强收敛和每个有限幂范数 1。输入步残差另以 ae_n 高频序列否定统一消失 gauge EB；不能与原算子真残差或单位球统一收敛混用。；**C121-v1 完整近端与 C105 的同参数酉共轭** |
| E190 | [PROT-OBJECT · 平面旋转完整参数族与输入对距](topics/examples/planar_rotation_family.md#pr-object) | conditional → [PROT-CAYLEY · 唯一 Minty 奇点与锐全对模](topics/examples/planar_rotation_family.md#pr-cayley) | 同一实 R² 完整 Qθ，全 θ∈[−π,π] 与 λ>0；若 Δ>0 则全域完整 J、R 和输入对距 R 的锐 L*=√(N/Δ)R^(1−γ)，无界次线性只有 θ=0,λ=1 的零反射例外。若 Δ=0 则 Q=−I,λ=1 的 J(0)=R²，所有零消失模失败。两个参数分支不能合成单值公式。；**C122-v1 Z07 Rot-3–5 完整矩阵及纤维重算** |
| E191 | [PROT-OBJECT · 平面旋转完整参数族与输入对距](topics/examples/planar_rotation_family.md#pr-object) | conditional → [PROT-CYCLIC · Fourier 模的循环阶门](topics/examples/planar_rotation_family.md#pr-cyclic) | 固定同一完整 Qθ 与整数 n≥2；所有 n-循环以离散 Fourier 模逐个对角化，首尾模给 \|θ\|≤π/n 的必要充分门；该范围的全域图极大单调，故也极大 n-循环单调。外部 Voisei 例号不承重。；**C123-v1 Z07 Rot-1–2 自包含重算** |
| E192 | [PROT-CAYLEY · 唯一 Minty 奇点与锐全对模](topics/examples/planar_rotation_family.md#pr-cayley) ∧ [PROT-CYCLIC · Fourier 模的循环阶门](topics/examples/planar_rotation_family.md#pr-cyclic) | conditional → [PROT-TWO-ANGLES · 两取样角的可保留比较](topics/examples/planar_rotation_family.md#pr-two-angles) | 只对 θ=π/3 和 π/4 的同族完整图及每个固定 λ>0：分别代入 c=1/2,1/√2；同一逆像条件数 1 而循环阶 3/4，强单调模不同。来源 GX-063 所称循环阶不由强模决定，在这个族内被 μ=c 与 n-循环门反驳；不得外推到所有算子。；**C123-v1 两角算式核验与来源解释修订** |
| E193 | [SB-OBJECT · 完整斜旋转加圆盘法锥](topics/examples/skew_ball_inverse.md#sb-object) | conditional → [SB-GEOMETRY · 完整图的矩形性与非参数单调边界](topics/examples/skew_ball_inverse.md#sb-geometry) | 同一完整二维 F=K+N_B 的全部图点：法向参数给单调及零正强模/余强制系数；rectangular 只对 ξ∈dom F=B、η∈ran F，内点交叉点证明非 paramonotone。此边不宣称极大性；已列BWY归属/版本编号见LIT-BWY-2012；不承担本页直接证明，优先权未审。；**C124-v1 全图点对、紧盘下界与交叉反例独立重算** |
| E194 | [SB-OBJECT · 完整斜旋转加圆盘法锥](topics/examples/skew_ball_inverse.md#sb-object) ∧ [SB-GEOMETRY · 完整图的矩形性与非参数单调边界](topics/examples/skew_ball_inverse.md#sb-geometry) | conditional → [SB-PROX · 完整近端和锐全图反射模](topics/examples/skew_ball_inverse.md#sb-prox) | 同一完整 F、任意 λ>0、每个输入的全部法向纤维；(SB8) 内外阈值闭式给满域单值 J 和极大单调，(SB6) 给 R 非扩张、不同内点取等 L=1。全域输入无界且 Jp∈B，故无有限 γ<1 全图常数；C98/C99 的逆像 MR 不从此边获得。；**C125-v1 完整反演、极大性与全对锐模独立重算** |
| E228 | [BNS-OBJECT · 有界负平方完整图与自然域](topics/examples/bounded_negative_square.md#bns-object) | implies → [BNS-GEOMETRY · 负平方锐缺陷和明定1-hypo扩图 C150](topics/examples/bounded_negative_square.md#bns-geometry) | C150 同一完整−x²/[0,1/2]：hypo锐1、无有限cohypo、打印一阶商趋0，NS8明定1-hypo真扩图；0<λ<1的τ锐λ/(1−λ)²、λ≥1失败。不认证Spingarn命名。；**derived-checked；限定于规范正文的直接证明，不认证历史命名或先行性** |
| E229 | [BNS-OBJECT · 有界负平方完整图与自然域](topics/examples/bounded_negative_square.md#bns-object) | implies → [BNS-ENDPOINT · 非零端点固定窗与缩窗锐模 C150](topics/examples/bounded_negative_square.md#bns-endpoint) | C150 固定非零目标−1/4：输入窗η的MSR/SMSR锐1/(1−η)，缩窗下确界1；双侧目标因域外空纤维使任意正幂MR/SMR失败。不可换成零目标。；**derived-checked；限定于规范正文的直接证明，不认证历史命名或先行性** |
| E230 | [NC-OBJECT · 负三次完整图与三根 Minty 输入](topics/examples/negative_cubic_branch.md#nc-object) | implies → [NC-GEOMETRY · 负三次图块缺陷及完整满输入 C151](topics/examples/negative_cubic_branch.md#nc-geometry) | C151 完整负三次全部三次方程实根给满R自然输入；全图缺陷及LT失败，图块hypo锐3M²、3λM²<1时τ锐3λM²/(1−3λM²)²。图块单值不消除完整零输入三根。；**derived-checked；限定于规范正文的直接证明，不认证历史命名或先行性** |
| E231 | [NC-OBJECT · 负三次完整图与三根 Minty 输入](topics/examples/negative_cubic_branch.md#nc-object) | implies → [NC-NONZERO · 非零目标完整逆的SMR锐缩窗模 C151](topics/examples/negative_cubic_branch.md#nc-nonzero) | C151 固定x₀≠0，目标窗避零时完整立方根逆单值，Kη=1/[3(\|y₀\|−η)^(2/3)]锐，缩窗SMR模1/(3x₀²)；零目标另按C107。；**derived-checked；限定于规范正文的直接证明，不认证历史命名或先行性** |
| E232 | [SB-OBJECT · 完整斜旋转加圆盘法锥](topics/examples/skew_ball_inverse.md#sb-object) | implies → [SB-ZERO · 原算子真零残差与四种锐线性模 C152](topics/examples/skew_ball_inverse.md#sb-zero) | C152 同一K+N_B：盘上完整真残差恰‖x‖，零目标全域及原点四局部锐线性模均1；signed/非负τ均0。原点目标与C99边界非零目标分开。；**derived-checked；限定于规范正文的直接证明，不认证历史命名或先行性** |
| E233 | [SCD-OBJECT · 完整 ℓ² 斜等距加紧对角](topics/examples/skew_compact_diagonal.md#scd-object) | limits → [SCD-UPSTREAM · D的非闭值域/矩形性与有限截断 C153](topics/examples/gx059_065_property_completion.md#gxp-diagonal) | C153 明定D的稠密真非闭range、锐cocoercivity1及rectangular；D+B原属性不转给D。前K块截断强模1/(2K)、逆模1并rectangular，不能提供维数统一正强模或保留无限维非矩形病态。；**derived-checked；限定于规范正文的直接证明，不认证历史命名或先行性** |
| E234 | [SCD-OBJECT · 完整 ℓ² 斜等距加紧对角](topics/examples/skew_compact_diagonal.md#scd-object) ∧ [VO-OBJECT · 完整 Volterra 积分图](topics/examples/volterra_integration.md#vo-object) ∧ [VAD-OBJECT · 伴随 Volterra 完整图与时间反射](topics/examples/adjoint_volterra.md#av-object) ∧ [PROT-OBJECT · 平面旋转完整参数族与输入对距](topics/examples/planar_rotation_family.md#pr-object) | implies → [GX-NONNEG · GX059–063非负缺陷与signed τ C154](topics/examples/gx059_065_property_completion.md#gxp-nonnegative-defects) | C154 各图各自绑定：D+B/V/V* signed及非负τ锐0；旋转hypo非负缺陷max(0,−cosθ)，两正cos取样角signed τ<0而非负τ=0。不是同形字母之间换对象。；**derived-checked；限定于规范正文的直接证明，不认证历史命名或先行性** |
| E235 | [SIN-OBJECT · 正值正弦完整图与 Minty 坐标](topics/examples/positive_sine_phase.md#sin-object) | implies → [SIN-COMPLETION · 正弦完整逆纤维、VI及局部SMR C155](topics/examples/gx059_065_property_completion.md#gxp-sine-inverse) | C155 同一F=2+sinx全域VI pseudo/quasi、全部周期逆纤维；hypo锐1、无有限cohypo、subcritical τ锐式；cos x̄≠0时完整局部SMR缩窗模1/\|cos x̄\|。零集仍空，不给PPA零点结论。；**derived-checked；限定于规范正文的直接证明，不认证历史命名或先行性** |
| E236 | [BS-OBJECT · 有界平方完整图与自然 Minty 域](topics/examples/bounded_square_minty.md#bs-object) | implies → [BS-COMPLETION · 平方VI分离和亚临界完整近端 C156](topics/examples/gx059_065_property_completion.md#gxp-square-inverse) | C156 同一有界平方：quasi非pseudo、完整原纤维，hypo锐2、cohypo失败；0<λ<1/2完整自然输入域和唯一加号根分支（输出可负）及锐τ。SMR模1/(2\|x̄\|)只在非零内点，端点双侧coverage不授。；**derived-checked；限定于规范正文的直接证明，不认证历史命名或先行性** |

## 参数字典

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E62 | [D02 · 全对 RL 与指定尺度](foundations.md#d02) ∧ [PD-QUANTIFIERS · 全对/锚定、图块/全图、尺度/coverage](canonical/parameter_dictionary.md#pd-quantifiers) | equivalence → [PD-CAYLEY · Cayley 与成对能量等价式](canonical/parameter_dictionary.md#pd-cayley) | 同一图块、同一步长、每对指定图点；RL 与 C 在自然域的连续模及两条能量式精确等价，coverage 独立。；**本轮代数/反例独立重算；文献命名另核** |
| E63 | [PD-CAYLEY · Cayley 与成对能量等价式](canonical/parameter_dictionary.md#pd-cayley) ∧ [PD-QUANTIFIERS · 全对/锚定、图块/全图、尺度/coverage](canonical/parameter_dictionary.md#pd-quantifiers) | conditional → [PD-TIED · γ=1 tied 参数曲线含 L=0](canonical/parameter_dictionary.md#pd-tied) | γ=1，固定同一 λ、全部相同配对；θ∈(−1/2,1/2]，L=0 对应 θ=1/2；一般独立双参数不在此边结论。；**本轮代数/反例独立重算；文献命名另核** |
| E64 | [PD-CAYLEY · Cayley 与成对能量等价式](canonical/parameter_dictionary.md#pd-cayley) | conditional → [PD-STEP · 同图换步的单射与 coverage 门](canonical/parameter_dictionary.md#pd-step) | 同一图 Γ，η>0；新自然域 Q(D)，Cη 良定 iff Q 单射；Lipschitz 上界另要求旧 C 的 L 与 α−\|β\|L>0，coverage 另核。；**本轮代数/反例独立重算；文献命名另核** |
| E65 | [PD-SCALE · 有界降指数与无界反例](canonical/parameter_dictionary.md#pd-scale) | limits → [OB-SCALE · 无界域不能自由换 Hölder 指数](canonical/parameter_dictionary.md#pd-scale) | 同一有界 D 可高指数降低指数；C(s)=s 和 sign(s)\|s\|^γ 在无界 D 分别阻断反向/全局通用改指数。；**本轮代数/反例独立重算；文献命名另核** |
| E66 | [PD-RESIDUAL · 真残差与选中值的方向](canonical/parameter_dictionary.md#pd-residual) | limits → [OB-SELECTED · 选中步残差不能倒推真 EB](canonical/parameter_dictionary.md#pd-residual) | r_F(u)≤‖v‖；非减 gauge 下真 EB→选中值界还要求 ‖v‖ 落在 gauge 定义域（D04 为 ≤bar t），否则选中端无定义。F(u)={u,u²} 反驳选中值界→真 EB 的无条件逆推。；**本轮代数/反例独立重算；文献命名另核** |
| E67 | [PD-REGULARITY · MR/MSR 与 strong 的量词方向](canonical/parameter_dictionary.md#pd-regularity) | refutes → [OB-MR-MSR · MR 与 strong MSR 无条件互推（错误）](canonical/parameter_dictionary.md#pd-regularity) | MR 固定目标给 MSR；F(x)=\|x\| 和 F(x,y)=x 在原点分别反驳 strong MSR→MR 与 MR→strong MSR。；**本轮代数/反例独立重算；文献命名另核** |

## 路径图集

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E68 | [PA-DEF · 合法词与路径前缀](canonical/path_atlas.md#pa-def) ∧ [PA-COVER · 实际前缀延拓及留域覆盖](canonical/path_atlas.md#pa-whole) ∧ [PA-BUDGET · 统一终点与可求和位移](canonical/path_atlas.md#pa-whole) | implies → [PA-WHOLE · 每条实际轨道有限长收敛](canonical/path_atlas.md#pa-whole) | R^n、闭 S、开 V；每条合法选择；统一 Θ≤κt、H(t)<∞，初值 H(d0)<距边界。；**本轮重写证明；未核新颖性** |
| E69 | [PA-BLOCK · 块 RL 和实际输出 EB](canonical/path_atlas.md#pa-block) ∧ [PA-COVER · 实际前缀延拓及留域覆盖](canonical/path_atlas.md#pa-whole) ∧ [PA-BUDGET · 统一终点与可求和位移](canonical/path_atlas.md#pa-whole) | conditional → [PA-WHOLE · 每条实际轨道有限长收敛](canonical/path_atlas.md#pa-whole) | 同一个合法块的最近零点比较与实际输出 EB 给终点 ρ；另要 ρ≤κt、中间前缀界、延拓及位移预算。；**本轮代数与整轨道证明** |
| E70 | [PA-POWER · 合法词幂及统一量词](canonical/path_atlas.md#pa-power) ∧ [PA-DEF · 合法词与路径前缀](canonical/path_atlas.md#pa-def) | conditional → [PA-CONTRACT · 统一幂词终点收缩](canonical/path_atlas.md#pa-power) | 只获得统一终点收缩：有限词集全 A>1，或无限词集 inf A>1、sup C<∞；中间覆盖与位移求和仍需另证。；**本轮量词反例；未断言完整预算** |
| E71 | [PA-CYCLES · 独立的相位极限命题](canonical/path_atlas.md#pa-cycles) | limits → [PA-WHOLE · 每条实际轨道有限长收敛](canonical/path_atlas.md#pa-whole) | 非平凡周期有不消失块内位移，不满足 PA-WHOLE 的 H<∞；相位极限需独立连续性命题，Fix T^m 不等于 Fix T。；**本轮 T(x)=1−x 反例** |
| E77 | [M1-OBJECT · 显式 M1 映射、线段零集与端点球](topics/path_dynamics/m1_capture.md#m1-object) | conditional → [M1-CAPTURE · 每个球内初值两步捕获](topics/path_dynamics/m1_capture.md#m1-capture) | 仅给定单值 T，R=1/(96√10)，Z=[−2/3,2/3]×{0}；对 B_R((2/3,0)) 的每个初值两步进入 Z；不涵盖原生多值 Sign 方程的所有选择。；**本轮由显式映射独立重算；原生图桥未核** |
| E78 | [M1-OBJECT · 显式 M1 映射、线段零集与端点球](topics/path_dynamics/m1_capture.md#m1-object) | conditional → [M1-SHARP · 锐一步距离因子 3/√10](topics/path_dynamics/m1_capture.md#m1-sharp) | 同一 T、Z、R；全体球内初值的一步距离上界 3/√10，沿 z_t=(2/3+3t,t) 取等；不推出全对 RL 或真残差 EB。；**本轮代数与锐性序列独立重算** |
| E81 | [PS-OBJECT · 幂次剪切完整图与指定步长](topics/path_dynamics/power_shear.md#ps-object) | conditional → [PS-RATE · 法向 γq 精确可达与切向预算](topics/path_dynamics/power_shear.md#ps-rate) | λ=1、0<γ<1、q>1/γ、α=γq；完整 F=J^−1−I 的真 EB，单条轨道法向速率 r_+=r^α；反射全对 γ 只在有界输入窗口，留域另需切向余量。；**本轮反演、残差渐近与轨道预算独立重算；非普适速率** |
| E82 | [OS-OBJECT · 振荡剪切完整图与局部孤立零点](topics/path_dynamics/oscillatory_shear.md#os-object) | conditional → [OS-SCALING · 双边 q 阶与最大全对 γ 指数](topics/path_dynamics/oscillatory_shear.md#os-scaling) | λ=1、q>1、0<γ<1、β=q/γ−1；全域双边 J 范数，局部真残差 q-EB 与局部轨道 q 阶；反射最大全对 γ 只在有界窗口；归一化 Q 因子未证。；**本轮双边界、两尺度 Hölder 和相位锐性独立重算** |
| E83 | [DE-OBJECT · 指定 Minty 域振荡反射图](topics/path_dynamics/domain_escape.md#de-object) | conditional → [DE-ESCAPE · 真残差线性而非零轨道有限逃逸](topics/path_dynamics/domain_escape.md#de-escape) | 0<α<1、β>0、0<δ<1、λ=1、输入域 D=[−δ,δ]；每个非零初值半径严格增且有限步出 D，真残差局部线性；锚定 α 和全对 α/(β+1) 不给不变域。；**本轮两尺度、有限逃逸及全原像残差一致性独立重算** |
| E86 | [DC-OBJECT · GX-074 紧离散图与零集](topics/path_dynamics/discrete_coverage.md#dc-object) | conditional → [DC-GAP · 全对 RL 加真 EB 不给输入覆盖](topics/path_dynamics/discrete_coverage.md#dc-gap) | H=R、K={0}∪{1/n}、gph F=K×{0}、S=K；每个 0<γ≤1 的完整图全对 RL(λ,γ,1) 及图输出真 EB 同时成立，自然输入域仍只有 K。；**本轮完整纤维和量词直接计算** |
| E251 | [PA-ENDPOINT-DATA · 固定边界规则的全部合法块末点关系](canonical/path_atlas.md#pa-lift) | implies → [PA-LIFT · 完整新关系的J/零集与AP-RL等价 C163](canonical/path_atlas.md#pa-lift) | C163固定相位/记忆、Λ>0、全部合法末点B_m；新定义完整F_{m,Λ}给J=B_m及zerF=FixB_m，输入片全部图点对AP-RL等价。至多一末点另需coverage才有映射；不认证原生身份/内部唯一。；**derived-checked；自足证明及独立Astra逐式复读，先行性另核** |
| E252 | [PA-CAPTURE-DATA · 全部首块前缀覆盖、严格长度预算及末点在S](canonical/path_atlas.md#pa-capture) | implies → [PA-CAPTURE · 每条合法路径至多m步进入S C164](canonical/path_atlas.md#pa-capture) | C164同一x0、S,V,m；全部合法首块前缀的D<η、实际覆盖及允许转移可延拓；L0<距边界、所有末点在S。给首块留域及≤m步进入，不给进入后的coverage/驻定。；**derived-checked；自足证明及独立Astra逐式复读，先行性另核** |
| E253 | [PA-CAPTURE · 每条合法路径至多m步进入S C164](canonical/path_atlas.md#pa-capture) ∧ [PA-STATIONARY-DATA · 每个可达目标状态/相位都有一步且仅自身为后继](canonical/path_atlas.md#pa-capture) | conditional → [PA-STATIONARY · 进入后恒定、首块总长及点极限 C164](canonical/path_atlas.md#pa-capture) | C164沿同一允许状态/相位的全部后继；驻定门需每个实际可达目标点有一步且只能后继自身，非仅吸收。轨道以后恒定、极限在S∩V、总长≤L0。；**derived-checked；自足证明及独立Astra逐式复读，先行性另核** |

## 复合次正则

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E72 | [CS-OBJECT · 复合真残差与目标集合](canonical/composite_subregularity.md#cs-object) | conditional → [CS-TRANSFER · 弱分离下目标集合一致](canonical/composite_subregularity.md#cs-transfer) | 有限连续 f、局部最小、驻点弱分离、S⊆Γ 且包含所有局部极小点；x∈B_{R/4}。；**本轮独立重算** |
| E73 | [CS-OBJECT · 复合真残差与目标集合](canonical/composite_subregularity.md#cs-object) | conditional → [CS-EB · 满行秩复合 gauge EB](canonical/composite_subregularity.md#cs-eb) | c∈C^{1,1}、Dc 满行秩且 βR<σ0、φ 有限凸、c(x̄)∈C、外层真实 EB；目标 S=c^{-1}(C)；x∈B_r。；**本轮修复、链式、残差三门重算** |
| E74 | [CS-EB · 满行秩复合 gauge EB](canonical/composite_subregularity.md#cs-eb) ∧ [CS-OBJECT · 复合真残差与目标集合](canonical/composite_subregularity.md#cs-object) | conditional → [CS-PROX · 局部 RL、coverage、轨道预算](canonical/composite_subregularity.md#cs-prox) | 另需全部外层次梯度界 M、λβM<1；仅局部输出。轨道再需 Ψ_F(bd)≤κd、最近零点同图块和初值留域预算。；**本轮完整局部证明；不升为完整 J_{λF}** |
| E75 | [CS-MODEL · 曲面幂和非幂锐例](canonical/composite_subregularity.md#cs-model) | refutes → [CS-POWER-GENERAL · 所有满秩复合都有超线性幂 EB 的过强命题](canonical/composite_subregularity.md#cs-model) | 同一个满秩曲面 c=t−(s_+)²，η=u log(e/u) 有非幂趋零 gauge，却对任意固定 q>1 无 q 次幂 EB；只否定普遍幂次升级。；**本轮直接计算** |
| E76 | [CS-RANK-EX · 秩亏同阶传递反例](canonical/composite_subregularity.md#cs-objections) | limits → [CS-OPEN-RANK · 秩亏原生 verifier 开放目标](canonical/composite_subregularity.md#cs-objections) | c=x²、φ=z²/2 保留外层线性 EB，却不保复合线性 EB；秩亏开放目标必须加入真实残差乘子桥。；**本轮显式反例** |
| E79 | [CI-OBJECT · 曲面尖点外层与真多值次梯度](topics/composite_regular/cusp_identification.md#ci-object) ∧ [CS-PROX · 局部 RL、coverage、轨道预算](canonical/composite_subregularity.md#cs-prox) | conditional → [CI-IDENTIFY · 局部近端一步识别非孤立零集](topics/composite_regular/cusp_identification.md#ci-identify) | 曲面 c=t−(s_+)²、ν>0、η 连续严格增无界；0<R<1/2、M=ν+η(R+R²)、h=2M、λh<1，x∈B_{r/2} 且 d(x,S)<λν(1−λh)，r=R(1−2R)/4；仅唯一球内近端输出。；**本轮从真残差间隙和局部步长界独立重算** |
| E80 | [OT-MAXIMA · 驻点极大序列及二阶目标障碍](topics/composite_regular/oscillating_target.md#ot-maxima) | refutes → [OB-TARGET · 局部最小自动保证二阶目标 EB 的错误猜测](topics/composite_regular/oscillating_target.md#ot-scope) | C∞ 非负 f 在 0 严格全局最小，却有 x_k→0 的 f′=0、f″<0；仅否定不加目标一致/弱分离时到完整 Θ₂ 的全邻域 Ψ(0)=0 EB。；**本轮区间变号和目标距离独立证明** |
| E248 | [CS-LSC-DATA · proper lsc有限值基点、局部下界、弱分离和目标夹层](canonical/composite_subregularity.md#cs-transfer-lsc) | implies → [CS-LSC-DISTANCE · 三个全局目标距离的同窗转移 C161](canonical/composite_subregularity.md#cs-transfer-lsc) | C161 proper lsc、有限f(x̄)、球内局部最小及Γ弱分离、local-min⊂S⊂Γ；0<R<min(α,ς)、x∈B_R/4。仅三个全局距离相等，不提供链式/coverage/轨道。；**derived-checked；自足证明及独立Astra逐式复读，先行性另核** |
| E249 | [CS-CLARKE-WITNESS · C1,1强极小/极大与实际二阶次导数 C162](canonical/composite_subregularity.md#cs-clarke) | refutes → [CS-ALL-CLARKE-PSD · 实际Θ₂等同全部Clarke Hessian PSD（错误）](canonical/composite_subregularity.md#cs-clarke) | C162 g=x²(11/10+sin log\|x\|)在0强极小且实际d²非负；Clarke Hessian区间含负数。只否定全部PSD等同实际Θ₂。；**derived-checked；自足证明及独立Astra逐式复读，先行性另核** |
| E250 | [CS-CLARKE-WITNESS · C1,1强极小/极大与实际二阶次导数 C162](canonical/composite_subregularity.md#cs-clarke) | refutes → [CS-SOME-CLARKE-PSD · 实际Θ₂等同存在Clarke Hessian PSD（错误）](canonical/composite_subregularity.md#cs-clarke) | C162 −g在0严格极大，实际d²在每个非零方向为负，但Clarke区间含正数。只否定存在PSD等同实际Θ₂。；**derived-checked；自足证明及独立Astra逐式复读，先行性另核** |
| E254 | [CS-EB · 满行秩复合 gauge EB](canonical/composite_subregularity.md#cs-eb) ∧ [CS-TARGET-DATA · 闭T⊂Γ且同球内T=S](canonical/composite_subregularity.md#cs-local-target) | conditional → [CS-TARGET-EQUALITY · 局部完整零集替换保持同窗真EB C165](canonical/composite_subregularity.md#cs-local-target) | C165保留CS-EB全部同一数据；闭T⊂Γ且T∩B_R=S∩B_R。B_R/4全局距离相等、r≤R/4，故B_r的同一gauge/常数真EB可换目标。不是必要条件。；**derived-checked；自足证明及独立Astra逐式复读，先行性另核** |
| E255 | [CS-TARGET-EQUALITY · 局部完整零集替换保持同窗真EB C165](canonical/composite_subregularity.md#cs-local-target) ∧ [CS-PROX · 局部 RL、coverage、轨道预算](canonical/composite_subregularity.md#cs-prox) | conditional → [CS-TARGET-PROX · 替换目标的同图零锚与局部轨道 C165](canonical/composite_subregularity.md#cs-local-target) | C165继续保持CS-PROX全部条件；x∈B_r/2、最近T点p满足\|\|p−x̄\|\|<r且0∈F(p)，同图零锚和严格轨道预算保持。仅局部近端，不排除完整J的球外纤维。；**derived-checked；自足证明及独立Astra逐式复读，先行性另核** |
| E256 | [CS-MODEL · 曲面幂和非幂锐例](canonical/composite_subregularity.md#cs-model) ∧ [CS-PROX · 局部 RL、coverage、轨道预算](canonical/composite_subregularity.md#cs-prox) | conditional → [CS-LOG-RATE · 认证非驻定局部轨道的真实点超线性及无高阶Q C37](canonical/composite_subregularity.md#cs-model-q) | C37同一非幂η(u)=u log(e/u)模型、固定λ>0，保留全部CS-PROX乘子/步长/兼容/严格初值预算；每条非驻定局部轨道到S收敛，d_{k+1}∼d_k/[λA∞log(1/d_k)]，A∞=1+4(s∞)_+²，实际点误差e_{k+1}/e_k→0且对每个p>1有e_{k+1}/e_k^p→∞。不含驻定零比值或球外完整分支。；**derived-checked；CS-Q1–4直接证明，经最后隔离Astra的反馈修补复核** |

## 孤立零点

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E84 | [IZ-GERM · 孤立零点图 germ 的 B/J/R 平坦性](canonical/isolated_zero_flatness.md#iz-germ) ∧ [IZ-FIBERS · 真实 EB 到实际图值的方向](canonical/isolated_zero_flatness.md#iz-fibers) | conditional → [IZ-PPA · 指定分支超线性上阶](canonical/isolated_zero_flatness.md#iz-ppa) | 同一孤立 p、q>1、λ>0；IZ-FIBERS 仅用真 EB→实际图值方向，不需反向的 residual-complete；另需指定 T 在输入邻域全域选择、实际输出真 q-EB、步残差 <η、ρη^(q−1)≤λ/2 和闭球留域；只给上阶。；**本轮逐图点及球不变证明** |
| E85 | [IZ-PPA · 指定分支超线性上阶](canonical/isolated_zero_flatness.md#iz-ppa) | conditional → [IZ-FACTOR · 正 Q 因子的归一化门](canonical/isolated_zero_flatness.md#iz-factor) | 同一非终止轨道；另需 \|\|x^(k+1)−p\|\|/\|\|w_k\|\|^q→μ∈(0,∞)；结论 Q 因子 μ/λ^q；上阶不自动给极限。；**本轮三角双边界重算** |

## 非孤立对齐

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E88 | [NA-OBJECT · 非孤立零集的输入与输出最近点家族](canonical/nonisolated_alignment.md#na-object) | conditional → [NA-DRIFT · 输出锚与最近点漂移包络](canonical/nonisolated_alignment.md#na-drift) | 指定同一 J、S，整个 0<d(x,S)≤r0 家族的 P_S(x) 与 P_S(Jx) 非空；集合间 infimum 可不取到；逐点 r≤a≤r+δ≤3a。；**本轮近似点对三角证明** |
| E89 | [NA-DRIFT · 输出锚与最近点漂移包络](canonical/nonisolated_alignment.md#na-drift) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) | conditional → [NA-COMPOSE · C49-v2 真 EB 和正指数锚模的条件合成](canonical/nonisolated_alignment.md#na-compose) | C49-v2：同一指定步、全家族实际输出的真 EB、ψ=o(id) 非减、全部 attained t 上 ψ(t)≤λt/2、gauge 参数在定义域；逐点 NA-3 无幂假设，包络另需 K>0、θ>0、A(r)≤Kr^θ 及端点域门。C49-v1 漏 θ>0 时右端可能未定义（F38）。只给上指数。；**C49-v2 derived-checked；F38 反驳旧包络范围** |
| E90 | [D04 · 真实 EB 与 gauge](foundations.md#d04) | conditional → [NA-APPROX · 无最近点时的正容差近似锚](canonical/nonisolated_alignment.md#na-approx) | 不需 proximinality；对同一实际输出的 t>0 取 e(t)>0，ψ(t)+e(t)≤κλt、κ<1 和 a_e/((1−κ)λ)<ηψ；只替换最近点存在性，不给输入 coverage。；**本轮近似锚 infimum 证明** |
| E91 | [NA-DRIFT · 输出锚与最近点漂移包络](canonical/nonisolated_alignment.md#na-drift) ∧ [NA-COMPOSE · C49-v2 真 EB 和正指数锚模的条件合成](canonical/nonisolated_alignment.md#na-compose) | conditional → [NA-SHARP · C50-v2 同序列 θq 饱和与趋零步长门](canonical/nonisolated_alignment.md#na-sharp) | C50-v2：同一 x_n 的 a_n/r_n^θ→A>0、t_n/a_n→B>0、s_n/t_n^q→C>0 才有归一化极限 CB^qA^q；只有另外 t_n→0 与 C49-v2 的 ψ=o(t) 才强制 B=1/λ。θ>0 和正比值会给 t_n→0；θ=0 的旧固定小步读法已由 F38 反驳。；**C50-v2 derived-checked；旧 B 门反例见 F38** |

## 移动锚

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E92 | [MA-OBJECT · 图点真 EB 与逐点输出近锚](canonical/moving_anchor_reflection.md#ma-object) | conditional → [MA-REFLECT · 移动零点锚的渐近反射比](canonical/moving_anchor_reflection.md#ma-reflect) | 同一 (y,w)∈gph F、t=\|\|w\|\|>0、真 EB ψ=o(id)、p 为输出近锚且 e=o(id)、δ=(ψ(t)+e(t))/(λt)<1；双边反射比及缺陷界仅关于这个 p。；**本轮三角双边界独立重算** |
| E93 | [MA-OBJECT · 图点真 EB 与逐点输出近锚](canonical/moving_anchor_reflection.md#ma-object) ∧ [MA-REFLECT · 移动零点锚的渐近反射比](canonical/moving_anchor_reflection.md#ma-reflect) | conditional → [MA-POWER · 幂型近锚反射缺陷常数](canonical/moving_anchor_reflection.md#ma-power) | 同一逐点 p；另需 q>1、真 ρt^q EB、近锚误差 ct^q 及 (ρ+c)t^(q−1)/λ≤1/2；充分缺陷系数 2^(q+1)(ρ+c)/λ^q。；**本轮逐点幂界；常数未证最优** |

## 指定分支

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E95 | [NB-OBJECT · 指定分支、近似锚与实际输出真 EB](canonical/named_branch_local.md#nb-object) | conditional → [NB-LOCAL · Hilbert 指定轨道有限长度与局部闭零集](canonical/named_branch_local.md#nb-local) | 实 Hilbert；同一 T 在开球 U 覆盖，A 对所有 d(x,S)≤δ（含 d=0）给近似最近零点锚，E 对每个实际 Tx 给真残差窗口 EB；另需 limsup Φ(t)/t<1 与初值严格留域预算。只得指定轨道、U 内闭 S，不得升级完整 J_{λF} 任意选择。；**§4 重算逐步界、Hilbert 完备性与零距离输入** |
| E96 | [NB-LOCAL · Hilbert 指定轨道有限长度与局部闭零集](canonical/named_branch_local.md#nb-local) | conditional → [NB-POWER · 幂次充分门与退化端点](canonical/named_branch_local.md#nb-power) | 同一 B/A/E、ψ(t)=ρt^q 且窗口门保持；γ<1,L>0 使用 p=γq；γ=1 使用 q；L=0 使用 q，不受 γ 影响。p>1 或临界系数<1 是充分门，另需留域；只给 upper order。；**§5 重新分解三类端点，未声称必要或正 Q 因子** |
| E98 | [AV-OBJECT · 全对图块、输入覆盖与零锚保距离](canonical/all_pairs_verifier.md#av-object) | conditional → [AV-BRIDGE · 全对验证器给指定锚与双输入模](canonical/all_pairs_verifier.md#av-bridge) | 实 Hilbert、同一 G⊂gph F 的所有图点对 RL(λ,γ,L)、U⊂M_+(G)，且 active set A 每个 x 有 d(x,S_G)=d(x,S)<∞；由图块单射与近似零锚得指定分支 A 及 U 上反射模。；**旧 §3.1 逐图点重算；EB 与轨道尚未提供** |
| E99 | [AV-BRIDGE · 全对验证器给指定锚与双输入模](canonical/all_pairs_verifier.md#av-bridge) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) | conditional → [NB-LOCAL · Hilbert 指定轨道有限长度与局部闭零集](canonical/named_branch_local.md#nb-local) | 取 U 开球、A=Aδ 含零距离输入；另对每个实际 Tx 核真残差窗口 E、同一 ψ 的 h(δ)<η 与 limsup Φ/r<1，并给每个初值严格留域。只得指定轨道；完整 J_{λF} 任意选择须另证排他。；**C56 的 B/A 接口加 C53 独立 E/兼容/留域；不把定义 D04 当成已验输出 EB** |

## 路径动力学

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E110 | [SL-INCLUSION · 新 Sign 包含与全纤维图](topics/path_dynamics/m1_sign_lift.md#sl-inclusion) | implies → [SL-RESOLVENT · 新完整图的 J 等于 M1 显式 T](topics/path_dynamics/m1_sign_lift.md#sl-graph) | 新定义 F_lift(u,0) 的全部 (h,q) 由 u+h−3q∈(2/3)Sign(h)+(2/3)h³ 给出，轴外为空；λ=1，Sign(0)=[−1,1]。对每个 z∈R² 唯一 h=f(p−3q)，完整 J_Flift(z)={Tz}，自然 Minty 域全平面；绝不认证历史原生循环方程。；**C64 全分支与端点独立反演** |
| E111 | [SL-INCLUSION · 新 Sign 包含与全纤维图](topics/path_dynamics/m1_sign_lift.md#sl-inclusion) | conditional → [SL-RESIDUAL · 新图端点的锐线性真残差](topics/path_dynamics/m1_sign_lift.md#sl-zero-residual) | 同一新图的全部残差纤维在端点给 r_F(c+δ,0)=δ/3、d((c+δ,0),zer F)=δ (0<δ<1)；线性 EB 常数 3 锐利，和 C38/C39 的动力证明逻辑独立。；**C64 按 h 正/零/负分支求 infimum** |
| E112 | [SL-RESOLVENT · 新完整图的 J 等于 M1 显式 T](topics/path_dynamics/m1_sign_lift.md#sl-graph) ∧ [M1-CAPTURE · 每个球内初值两步捕获](topics/path_dynamics/m1_capture.md#m1-capture) ∧ [M1-SHARP · 锐一步距离因子 3/√10](topics/path_dynamics/m1_capture.md#m1-sharp) | conditional → [SL-DYNAMICS · 新图完整 resolvent 的显式捕获与锐一步界](topics/path_dynamics/m1_sign_lift.md#sl-status) | 仅对新 F_lift 的完整 resolvent J=T，C38 两步捕获与 C39 一步锐因子各自已对这个显式映射证明，合取后可用于这个新完整 J；本边不把历史原生循环算法认作 F_lift。；**调用关系，非新证明** |
| E118 | [SL-RESOLVENT · 新完整图的 J 等于 M1 显式 T](topics/path_dynamics/m1_sign_lift.md#sl-graph) | conditional → [SL-RL · 新 Sign 完整图的端点局部最大全对指数](topics/path_dynamics/m1_sign_lift.md#sl-rl) | 仅新 F_lift、λ=1、U=Bρ((2/3,0)) 且 ρ<min(1/2,c/(2√10))；每对完整图点的 Minty 输入在 U 时有 γ=1/3 常数 Lρ；端点正向序列排除 γ>1/3。不能认证旧循环图或无界全域。；**C65 立方根界与端点锐性** |

## Hilbert 扩张

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E113 | [HE-SNOW · Hilbert γ 雪花的条件负定核](canonical/holder_extension.md#he-snowflake) ∧ [LIT-ALM · Hilbert 间同常数 Kirszbraun 正式 Theorem 1.2](LITERATURE.md#lit-alm-2021) | conditional → [HE-EXT · 同常数 Hölder 扩张与固定参数图完成](canonical/holder_extension.md#he-extension) | 任意非空 D⊂H、0<γ<1、同一 L≥0 的全对 Hölder 映射；雪花等距入 Hilbert 后以正式 Theorem 1.2 同常数扩张，回拉到 H；不保持额外像集或单调性。；**H01 的扩张步骤重新证明及一手前提核对** |
| E114 | [D02 · 全对 RL 与指定尺度](foundations.md#d02) ∧ [D03 · Cayley 表示](foundations.md#d03) ∧ [HE-EXT · 同常数 Hölder 扩张与固定参数图完成](canonical/holder_extension.md#he-extension) | conditional → [H01 · 全局 RL 与固定参数 maximal](holder_structure.md#h01) | 只针对完整非空全图、固定 λ,L,γ 的 RL 类；同参数 graph-maximal iff Minty 输入域 H。图块局部模不获全域扩张；不是 maximal monotone。；**H01 中 maximal 子命题，不升级结构稿其他候选** |

## 随机矩

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E119 | [SME-OBJECT · 硬支持下所有概率律的矩提升对象](topics/random_markov/scalar_moment_envelope.md#sme-object) | conditional → [SME-ENV · 连续 gauge 的最小凹上包络](topics/random_markov/scalar_moment_envelope.md#sme-envelope) | 1≤p<∞、R>0、连续非减 φ(0)=0、对所有概率律且实际 D≤R；最坏矩 p 次方等于 (cav g)(t^p)，g(z)=φ(z^(1/p))^p，至多二点幅度取等。；**C69 紧均值集与凹包络证明** |
| E120 | [SME-ENV · 连续 gauge 的最小凹上包络](topics/random_markov/scalar_moment_envelope.md#sme-envelope) | conditional → [SME-POWER · 幂次最坏矩与同变量复合](topics/random_markov/scalar_moment_envelope.md#sme-power) | 幂 φ(u)=Au^α 特化：α≤1 为 At^α，α≥1 为 AR^(α−1)t；同一个 D 上逐点 S≤CD^γ、D+≤KS^q 先复合再取矩，必须同一合法耦合及支撑。；**C69 幂次与同变量复合** |

## 局部值域的分析层

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E123 | [SAMPLE · 有限 proximal 样本与包络](holder_structure.md#sample) | conditional → [FSC-ENV · 经验证样本的全空间距离双包络](canonical/finite_sample_collar.md#fsc-envelope) | 非空有限样本每对实际输出分别独立验证步界和输出零距界；φ严格增；对整个 R^n 得 g_E≤d(·,S)≤u_E，不证明整窗 T；**C70-v1a 独立重算 (8.3)** |
| E124 | [FSC-ENV · 经验证样本的全空间距离双包络](canonical/finite_sample_collar.md#fsc-envelope) ∧ [FSC-FULL · 指定 T 的整窗每个输出满足步界与误差界](canonical/finite_sample_collar.md#fsc-object) | conditional → [FSC-COLLAR · 有限包络与整窗条件给内域余量](canonical/finite_sample_collar.md#fsc-collar) | 另加 A⊂int B 紧、sup_A u_E≤u、inf_{B\int A}g_E≥m>0、φ(u)<d(A,B^c)、α=cφ(u)^q<m；所有 p∈A 和 y∈T(p) 留在 int A 且 d(y,A^c)≥m−α；**C70-v1b 独立重算 (8.4)→(8.7)；未证拓扑 coincidence** |

## 有限状态 Markov

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E125 | [LC-OBJECT · 四状态惰性循环与同步 OT 残差](topics/random_markov/lazy_cycle_ot.md#lc-object) | conditional → [LC-OT · 同核 OT 残差精确零集与锐常数](topics/random_markov/lazy_cycle_ot.md#lc-sharp) | 固定 G=(0,1,3,4)、0<p<1、Id/T 独立切换，唯一 π=(1/4)^4；对所有 μ∈Δ4，在各自固定边缘的 C-最优计划上取同步 R 最小，精确零集 {π}，全律空间锐 W2/Ψ=√(13/p)。；**C71 同一最优计划的矩阵符号证明及取等律；优先权未审** |
| E126 | [LC-OBJECT · 四状态惰性循环与同步 OT 残差](topics/random_markov/lazy_cycle_ot.md#lc-object) | limits → [LC-RELAX · 去最优运输约束后的假零点](topics/random_markov/lazy_cycle_ot.md#lc-relax) | 同一核和 μ+=(1/2,1/4,0,1/4)；允许非 C-最优耦合时残差为零，但原 Ψ²=p/2；残差对象变化不能继承精确零集。；**C71 的精确四边耦合反例** |
| E134 | [FS-OBJECT · 固定有限状态同步 OT 的完整耦合与不变律](topics/random_markov/finite_state_certificate.md#fs-object) | conditional → [FS-CELLS · 有限 tight-edge 多面体精确覆盖](topics/random_markov/finite_state_certificate.md#fs-cells) | 有限互异 G、固定 P,C,R；对偶归一化后的全部 tight-edge 计划、列边缘遍历所有不变律，恰为 C-最优合法计划的有限并。；**C15 有限 LP 对偶及互补松弛重算** |
| E135 | [FS-OBJECT · 固定有限状态同步 OT 的完整耦合与不变律](topics/random_markov/finite_state_certificate.md#fs-object) ∧ [M-FIN · 固定有限状态精确零集与锐顶点 EB](topics/random_markov/finite_state_certificate.md#fs-theorem) | limits → [FS-BOUNDARY · 两点翻转的 EB 与动力分离](topics/random_markov/finite_state_certificate.md#fs-boundary) | 两点交换核精确 E=Ψ²/4、K*=1/2，非平稳律周期翻转；精确零集和锐线性 EB 不推出律动力收敛。；**C15 同对象动力边界** |
| E142 | [FS-OBJECT · 固定有限状态同步 OT 的完整耦合与不变律](topics/random_markov/finite_state_certificate.md#fs-object) ∧ [FS-CELLS · 有限 tight-edge 多面体精确覆盖](topics/random_markov/finite_state_certificate.md#fs-cells) | conditional → [FS-REGULARITY · 固定有限状态 Φ=Ψ² 连续分片仿射](topics/random_markov/finite_state_certificate.md#fs-regularity) | 固定有限互异状态和同噪声 R；C-最优计划集对所有边缘非空、固定系数 Hoffman 界和运输成本 Lipschitz 给 Φ=Ψ² 全域 Lipschitz；有限 LP 分支加连续性给分片仿射。不需 exact-zero 判据，系数不跨系统统一。；**C80-v1 重算；LIT-HOFFMAN-1952 一手适用门** |
| E153 | [LC-OBJECT · 四状态惰性循环与同步 OT 残差](topics/random_markov/lazy_cycle_ot.md#lc-object) ∧ [LCR-REP · 同核逐状态独立开关的同步成本](topics/random_markov/lazy_cycle_representations.md#lcr-object) ∧ [LC-OT · 同核 OT 残差精确零集与锐常数](topics/random_markov/lazy_cycle_ot.md#lc-sharp) | conditional → [LCR-SHARP · 表示相关的锐同步 OT 误差界](topics/random_markov/lazy_cycle_representations.md#lcr-sharp) | 固定 G=(0,1,3,4)、0<p<1 与同一 P_p、π、C；同一次随机映射的四个状态开关独立，i=j 同噪声；对每个 μ 只在 Opt_C(μ,π) 内取同步成本最小。由 C71 的 C≤13A 与新无交叉界 7C≤13B 合取得 Ψ_ind 精确零集和全律空间锐平方系数 13/[p(7−6p)]。改变表示会改变 R，不能从核身份迁移 C71 常数。；**C88-v1 完整成本、逐边抵消和取等计划重算** |
| E264 | [FS-POLY-DATA · 有限互异状态/C/R及非空紧凸多面体J](topics/random_markov/finite_state_completion.md#fsc-object) | implies → [FS-POLY-CERT · C169零顶点/原OT精确零/锐有理平方证书](topics/random_markov/finite_state_completion.md#fsc-polyhedral) | C169固定N/C/R/J，J非空紧凸多面体；外层全部J及内层实际两边缘C最优计划。tight-edge全分支及全部顶点精确覆盖；平方B*有理需数据有理。不是动力或复杂度定理。；**derived-checked；自足证明及独立Astra复算，外部先行性另核** |
| E265 | [FS-SUPPORT-DATA · 完整三状态T=(0,1,0)及全部平稳目标](topics/random_markov/finite_state_completion.md#fsc-support) | implies → [FS-SUPPORT-ID · C170 Φ=4c/E=c/碰撞不阻断支撑识别](topics/random_markov/finite_state_completion.md#fsc-support) | C170完整三状态及同映射同步R，全部律μ=(a,b,c)及完整I；最近目标不同于实际极限，状态碰撞不阻断此例识别。三状态最小仅针对明确碰撞条件。；**derived-checked；自足证明及独立Astra复算，外部先行性另核** |
| E266 | [FS-LAZY-DATA · 同C71四循环p∈(0,1)及Fourier/TV比较](topics/random_markov/finite_state_completion.md#fsc-lazy-rate) | implies → [FS-LAZY-RATE · C171全初律相对W2几何率](topics/random_markov/finite_state_completion.md#fsc-lazy-rate) | C171同C71完整四循环、独立新噪声和0<p<1；全部初律/全部k，常数4·2^(1/4)、因子γ_p^(k/2)。不只从线性EB推出，不含p=1。；**derived-checked；自足证明及独立Astra复算，外部先行性另核** |
| E267 | [FS-LAZY-DATA · 同C71四循环p∈(0,1)及Fourier/TV比较](topics/random_markov/finite_state_completion.md#fsc-lazy-rate) ∧ [FS-SCALAR-DATA · 六对完整参数及唯一最优邻接质量族](topics/random_markov/finite_state_completion.md#fsc-compatibility) | conditional → [FS-SCALAR-BARRIER · C171指定可逆gauge标量式不可兼容](topics/random_markov/finite_state_completion.md#fsc-compatibility) | C171同模型，τ>0、全状态pointwise参数最小ε=p(15+25τ)；π邻域可逆严格递增ρ需ρ(r)≥2r/√p，指定θ式要求ρ(r)<r/(5√p)，故不兼容。只阻断该标量公式，真实率与EB仍成立。；**derived-checked；自足证明及独立Astra复算，外部先行性另核** |

## 局部值域的拓扑链

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E127 | [FSC-COLLAR · 有限包络与整窗条件给内域余量](canonical/finite_sample_collar.md#fsc-collar) ∧ [LR-OBJECT · C05-v2 整窗条件与 q>0](canonical/local_range_without_supercriticality.md#lr-object) | conditional → [LR-RANGE · C05-v2 去超临界幂的条件值域](canonical/local_range_without_supercriticality.md#lr-theorem) | C05-v2：保留 C05-v1 同一 F,S,A,B,T,E 的其余整窗与拓扑条件，仅将 qγ>1 改为 q>0；独立核定 collar 后紧 Vietoris span、上同调满射、χ(A)≠0 和 Lefschetz 给 h-coincidence。去 qγ>1 是 C05-v2 新版本；样本不核整窗。；**derived-checked conditional theorem；原生模型与优先性未审** |
| E128 | [LR-OBJECT · C05-v2 整窗条件与 q>0](canonical/local_range_without_supercriticality.md#lr-object) | conditional → [LR-FEAS · qγ=1/2 的整窗 collar 可行实例](canonical/local_range_without_supercriticality.md#lr-feasible) | n=1、F(x)=10⁴x、γ=1/2、q=1、1401 个有理格点；A,B 区间全部整窗与 collar 精确成立，说明 qγ>1 对该条件结论不必要。；**精确有理数不等式与单值拓扑条件** |

## 非 tied 二参数

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E154 | [NT-OBJECT · 同图全对非 tied 二参数条件与 Minty 坐标](canonical/non_tied_cayley.md#nt-object) ∧ [PD-CAYLEY · Cayley 与成对能量等价式](canonical/parameter_dictionary.md#pd-cayley) | conditional → [NT-BALL · 平移 Cayley 球、普适锐模与步长门](canonical/non_tied_cayley.md#nt-quadratic) | 固定 λ>0、μ,ρ、同一图任意两点；无符号限制先得 NT3。另加 A=1+λμ+ρ/λ>0、Δ=1−4μρ≥0，才配方为平移 Cayley 球和单值；全类锐 C/J 模各由满 Minty 域线性图达到。Δ>0 的 NT9 是类统一步长开门，A≤0 有同输入碰撞。；**C89-v1 代数、锐取等与退化面重算** |
| E155 | [NT-OBJECT · 同图全对非 tied 二参数条件与 Minty 坐标](canonical/non_tied_cayley.md#nt-object) | conditional → [NT-TRANSFORM · 二参数图到单调图的双射](canonical/non_tied_cayley.md#nt-transform) | 固定同图全对二参数且 Δ=1−4μρ>0；(x,v)↦(w,z) 是整个 H×H 双射，二参数条件 iff 变换图单调，包含极大性随双射保留；不需 NT9，但 Δ=0 不可除以 t。；**C90-v1 恒等式与全图包含双射重算** |
| E156 | [NT-BALL · 平移 Cayley 球、普适锐模与步长门](canonical/non_tied_cayley.md#nt-quadratic) ∧ [HE-EXT · 同常数 Hölder 扩张与固定参数图完成](canonical/holder_extension.md#he-extension) | conditional → [NT-MAXIMAL · 同参数图极大 iff 满 Minty 域](canonical/non_tied_cayley.md#nt-maximal) | 实 Hilbert、非空完整图、同一 λ,μ,ρ 与任意两图点条件；A>0、Δ≥0 时先将平移 Cayley 映射在同常数下扩张，再逆剪切得保持同参数的全域图。全域反向由同输入唯一性；仅图包含极大 iff D=H，不给原母关系其它纤维、零点或动力。；**C91-v1 已核 Hilbert 扩张导入与同参数证明** |

## 基础接口

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E241 | [GD-OBJECT · 完整阶梯gauge与紧标量图 C159](canonical/gauge_dilation_boundary.md#gd-object) | limits → [GD-BOUNDARY · 同gauge跨Minty失败与重标度界 C159](canonical/gauge_dilation_boundary.md#gd-theorem) | C159 固定λ=1、完整紧标量图、真实残差EB取等；每个零点graph germ不满足任意有限C的不重标度同gauge界，而全自然域仍有ψ(2\|x\|)界。离散自然域无邻域coverage，正点不连续ψ不反驳额外连续版本。；**derived-checked；GD-1–7直接证明，不认证原生全输入PPA或先行性** |
| E246 | [STEP-GROWTH-WITNESS · 常步长完整单调平方图的实际1/k尾](../FAILED_ROUTES.md#f39) | refutes → [OB-GROWTH-O-RATE · 仅λ_k=O(k²)就有半阶EB的k^(-3/2)尾（错误）](../FAILED_ROUTES.md#f39) | F39同一完整F(x)=x\|x\|、S={0}、真半阶EB、λ_k=1∈O(k²)；全部正初值x_k∼1/k，反驳仅上增长界推出k^(-3/2)的指定旧量词。不判定外部勘误；Ω/Θ新版本须另审。；**derived-checked；完整递推与倒数增量解析反例，外部版本状态另核** |
| E247 | [SNOWFLAKE-MR-WITNESS · 雪花输出度量上的非恒定全域q>1 MR](../FAILED_ROUTES.md#f40) | refutes → [OB-METRIC-Q-DEGENERACY · 任意度量空间的q>1 MR必局部常值（错误）](../FAILED_ROUTES.md#f40) | F40对每个q>1取X=(R,通常度量)、Y=(R,\|·\|^(1/q))及恒等映射；全部x,y满足d_X(x,F⁻¹y)=d_Y(y,Fx)^q且非局部常值。只反驳任意度量版本；不判断赋范/长度空间或额外inverse localization版本。；**derived-checked；合法雪花度量和全域恒等式直接证明** |

## 全局结构

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E285 | [LM-SMOOTH · C181自由平滑的3024平方界](canonical/l1_markov_extension.md#lm-proof) ∧ [LM-MN-GATES · Markov type/cotype/重心/对偶目标全部扩张门](canonical/l1_markov_extension.md#lm-extension) ∧ [LM-HILBERT-MT · Hilbert与其雪花的M2=1源门](canonical/l1_markov_extension.md#lm-extension) | conditional → [LM-HILBERT-EXT · C182 Hilbert源0<γ≤1的KL扩张](canonical/l1_markov_extension.md#lm-extension) | C182实Hilbert源0<γ≤1；γ=1直接M2=1，γ<1借HE-SNOW等距嵌入；ℓ¹对偶、均值与同一cotype门合取，统一KL。；**derived-checked；规范自足证明及列明导入门；独立接收范围按实际记录，不认证未读外部证明或历史行为** |
| E286 | [LM-EXT · C182两种源范围的KL-Hölder扩张](canonical/l1_markov_extension.md#lm-extension) ∧ [LM-RETRACT · 概率单纯形显式2-Lipschitz回缩](canonical/l1_markov_extension.md#lm-simplex) | conditional → [LM-PROB · C182概率值域全域扩张与2KL](canonical/l1_markov_extension.md#lm-simplex) | C182原数据属于同一有限或可数概率单纯形；复合同一2-Lipschitz恒等回缩，统一2KL/TV同因子；不保固定边缘或不变律。；**derived-checked；规范自足证明及列明导入门；独立接收范围按实际记录，不认证未读外部证明或历史行为** |
| E287 | [LM-EXT · C182两种源范围的KL-Hölder扩张](canonical/l1_markov_extension.md#lm-extension) ∧ [LM-RL-DATA · ℓ¹完整全局RL关系与半阶指数](canonical/l1_markov_extension.md#lm-cayley) | conditional → [LM-COMPLETE · C182新预算KL的ℓ¹满输入完成](canonical/l1_markov_extension.md#lm-cayley) | C182完整ℓ¹⇉ℓ¹关系、λ,L>0、0<γ≤1/2、全图全尺度；扩Ĉ后拉回包含原图并满输入单值，图极大预算KL，非原预算L。；**derived-checked；规范自足证明及列明导入门；独立接收范围按实际记录，不认证未读外部证明或历史行为** |
| E288 | [IF-OBJECT · 全域Hilbert Hölder-Cayley完整关系](canonical/infinite_fiber_boundary.md#if-object) ∧ [IF-SHIFT · 每组参数的平移径向右移构造](canonical/infinite_fiber_boundary.md#if-counterexample) | conditional → [IF-EMPTY · C183单点完整零集但空正反纤维](canonical/infinite_fiber_boundary.md#if-counterexample) | C183每组λ,L>0、0<γ<1，在ℓ²给闭完整图、固定参数极大、全输入单值J、精确单点zer；F(ae1)与F^-1(ae1/λ)均空。；**derived-checked；规范自足证明及列明导入门；独立接收范围按实际记录，不认证未读外部证明或历史行为** |
| E289 | [IF-EMPTY · C183单点完整零集但空正反纤维](canonical/infinite_fiber_boundary.md#if-counterexample) | refutes → [IF-UNRESTRICTED · 被否定的无条件无限维满纤维推广](canonical/infinite_fiber_boundary.md#if-boundaries) | 仅反驳无附加非扩张的无限维满正反纤维推广，即使非空单点零集；不反驳有限维C04或C03。；**derived-checked；规范自足证明及列明导入门；独立接收范围按实际记录，不认证未读外部证明或历史行为** |
| E290 | [IF-OBJECT · 全域Hilbert Hölder-Cayley完整关系](canonical/infinite_fiber_boundary.md#if-object) ∧ [IF-NONEXP-DATA · 同C原Hilbert范数下额外非扩张](canonical/infinite_fiber_boundary.md#if-nonexpansive) | conditional → [IF-ONTO · C184的I±C同时满射](canonical/infinite_fiber_boundary.md#if-nonexpansive) | C184任意实Hilbert且同C原范数下非扩张；次线性增长给不变球，压缩正则化/弱极限给I±C对每个目标满射。；**derived-checked；规范自足证明及列明导入门；独立接收范围按实际记录，不认证未读外部证明或历史行为** |
| E291 | [IF-OBJECT · 全域Hilbert Hölder-Cayley完整关系](canonical/infinite_fiber_boundary.md#if-object) ∧ [IF-NONEXP-DATA · 同C原Hilbert范数下额外非扩张](canonical/infinite_fiber_boundary.md#if-nonexpansive) ∧ [IF-ONTO · C184的I±C同时满射](canonical/infinite_fiber_boundary.md#if-nonexpansive) | conditional → [IF-WEAK-FIBERS · C184全部纤维非空闭凸弱紧与直径](canonical/infinite_fiber_boundary.md#if-nonexpansive) | C184同一完整F_C的每个正/逆纤维非空闭凸有界弱紧，直径R/λ与R；非扩张不得由一般Hölder推出。；**derived-checked；规范自足证明及列明导入门；独立接收范围按实际记录，不认证未读外部证明或历史行为** |
| E292 | [IF-OBJECT · 全域Hilbert Hölder-Cayley完整关系](canonical/infinite_fiber_boundary.md#if-object) ∧ [IF-BALL · 同预算非扩张球投影完整图](canonical/infinite_fiber_boundary.md#if-not-compact) | conditional → [IF-NONCOMPACT · C184无限维零纤维非范数紧](canonical/infinite_fiber_boundary.md#if-not-compact) | C184无限维ℓ²球投影、a按同L/γ匹配、非扩张；完整零逆纤维为正半径闭球，ae_n阻断范数紧。；**derived-checked；规范自足证明及列明导入门；独立接收范围按实际记录，不认证未读外部证明或历史行为** |
| E293 | [IF-NONCOMPACT · C184无限维零纤维非范数紧](canonical/infinite_fiber_boundary.md#if-not-compact) | refutes → [IF-NORM-COMPACT · 被否定的非扩张无限维范数紧推广](canonical/infinite_fiber_boundary.md#if-not-compact) | 只反驳额外非扩张仍可自动推出无限维范数紧，不反驳C184弱紧或有限维C04。；**derived-checked；规范自足证明及列明导入门；独立接收范围按实际记录，不认证未读外部证明或历史行为** |
| E298 | [LM-SMOOTH · C181自由平滑的3024平方界](canonical/l1_markov_extension.md#lm-proof) ∧ [LM-MN-GATES · Markov type/cotype/重心/对偶目标全部扩张门](canonical/l1_markov_extension.md#lm-extension) ∧ [LM-METRIC-MT · 任意度量γ≤1/2直接路径M2≤1源门](canonical/l1_markov_extension.md#lm-extension) | conditional → [LM-METRIC-EXT · C182任意度量源γ≤1/2的KL扩张](canonical/l1_markov_extension.md#lm-extension) | 任意度量源0<γ≤1/2，路径次可加直接给M2≤1，不调用Hilbert雪花；同ℓ¹对偶与均值门，统一KL。；**derived-checked；规范正文独立重构及限定范围空白复核** |
| E299 | [LM-HILBERT-EXT · C182 Hilbert源0<γ≤1的KL扩张](canonical/l1_markov_extension.md#lm-extension) ∧ [LM-METRIC-EXT · C182任意度量源γ≤1/2的KL扩张](canonical/l1_markov_extension.md#lm-extension) | implies → [LM-EXT · C182两种源范围的KL-Hölder扩张](canonical/l1_markov_extension.md#lm-extension) | 两种分别证明的源范围汇总为C182扩张部分；没有把两源身份拼成一个额外模型。；**derived-checked；规范正文独立重构及限定范围空白复核** |

## 允许转移

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E294 | [AT-OBJECT · 同一允许转移全部选择、锚与所选EB](canonical/allowed_transition_local.md#at-object) | implies → [AT-STEP · 允许转移一步B界](canonical/allowed_transition_local.md#at-theorem) | AT1/2全部允许选择，闭子目标最近锚；所选图值EB，不是完整inf。；**derived-checked；规范正文独立重构及限定范围空白复核** |
| E295 | [AT-OBJECT · 同一允许转移全部选择、锚与所选EB](canonical/allowed_transition_local.md#at-object) ∧ [AT-STEP · 允许转移一步B界](canonical/allowed_transition_local.md#at-theorem) ∧ [AT-CONTRACTION · 同一允许家族统一距离收缩](canonical/allowed_transition_local.md#at-theorem) ∧ [AT-BUDGET · 可和H与严格初值留域](canonical/allowed_transition_local.md#at-theorem) | conditional → [AT-FINITE · C185全部允许轨道有限长度](canonical/allowed_transition_local.md#at-theorem) | Euclidean，全部同一输入/转移窗，0<κ<1，H(d0)有限且严格小于边界距；极限依选择改变。；**derived-checked；规范正文独立重构及限定范围空白复核** |
| E296 | [AT-OBJECT · 同一允许转移全部选择、锚与所选EB](canonical/allowed_transition_local.md#at-object) | conditional → [AT-POWER · 实际幂半径与距离Q/点R率](canonical/allowed_transition_local.md#at-power) | 另取0<γ<1、L,K,q>0、ω=Lt^γ、ψ=Ks^q；β(r)<1仅认证d≤r，实际轨道再合取d0≤r、κ和预算。；**derived-checked；规范正文独立重构及限定范围空白复核** |
| E297 | [AT-COUNTEREXAMPLE · F48完整二支图满足全部允许接口却无真EB](canonical/allowed_transition_local.md#at-boundaries) | refutes → [AT-TRUE-FALSE · 所选值EB加取到/连续即真EB的错误桥](canonical/allowed_transition_local.md#at-boundaries) | 同一F(y)={y,3y}、λ=1；允许y=x/4；ψ连续且完整残差取到仍不能替换所选值EB。；**derived-checked；规范正文独立重构及限定范围空白复核** |

## 自然类完整证书

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E309 | [SN-OBJECT · 支撑函数与完整法锥的共同数据](canonical/support_normal_natural_class.md#sn-object) | implies → [SN-SUPPORT-COMPARE · 全部支撑面参数prox及反射比较](canonical/support_normal_natural_class.md#sn-elementary) | 全部s≥0含s=0、全部切向p与支撑面；投影构造精确全局prox，固定s反射非扩张，跨s界λR_D\|s−s′\|。；**derived-checked；完整直接证明、父级与独立空白复算** |
| E310 | [SN-OBJECT · 支撑函数与完整法锥的共同数据](canonical/support_normal_natural_class.md#sn-object) ∧ [SN-SUPPORT-COMPARE · 全部支撑面参数prox及反射比较](canonical/support_normal_natural_class.md#sn-elementary) | implies → [SN-A-FIBERS · 三角原图全输入唯一完整纤维](canonical/support_normal_natural_class.md#sn-triangular) | 三角完整F_A，C闭凸含0、symM≥aI，法向投影收缩在每个输入存在唯一；SN7给完整集合纤维={T_A}，不是所选支。；**derived-checked；完整直接证明、父级与独立空白复算** |
| E311 | [SN-A-FIBERS · 三角原图全输入唯一完整纤维](canonical/support_normal_natural_class.md#sn-triangular) ∧ [SN-SUPPORT-COMPARE · 全部支撑面参数prox及反射比较](canonical/support_normal_natural_class.md#sn-elementary) | implies → [SN-A-RL · 三角全图同δ的全对RL](canonical/support_normal_natural_class.md#sn-triangular) | 同λ/α的全部完整图点对，Minty输入对距≤δ，Lδ=δ^(1−α)+2λbR_Dk^α；不称无界全尺度次线性模。；**derived-checked；完整直接证明、父级与独立空白复算** |
| E312 | [SN-OBJECT · 支撑函数与完整法锥的共同数据](canonical/support_normal_natural_class.md#sn-object) | conditional → [SN-A-EB · 三角完整真残差高阶EB](canonical/support_normal_natural_class.md#sn-triangular) | 固定同一F_A、f∉D；每个切向图值下界bd_D\|\|y\|\|^α后才取完整inf；域外空纤维按∞处理。；**derived-checked；完整直接证明、父级与独立空白复算** |
| E313 | [SN-A-RL · 三角全图同δ的全对RL](canonical/support_normal_natural_class.md#sn-triangular) ∧ [SN-A-EB · 三角完整真残差高阶EB](canonical/support_normal_natural_class.md#sn-triangular) | conditional → [SN-MATCH · 同δ/r严格兼容半径](canonical/support_normal_natural_class.md#sn-compatible) | R_Dk^α<d_D；先选δ使Lδ<2λbd_D，再选0<r≤δ满足r^(1−α)+Lδ<2λbd_D；κ_r为SN10实际合成系数。；**derived-checked；完整直接证明、父级与独立空白复算** |
| E314 | [SN-A-FIBERS · 三角原图全输入唯一完整纤维](canonical/support_normal_natural_class.md#sn-triangular) ∧ [SN-A-RL · 三角全图同δ的全对RL](canonical/support_normal_natural_class.md#sn-triangular) ∧ [SN-A-EB · 三角完整真残差高阶EB](canonical/support_normal_natural_class.md#sn-triangular) ∧ [SN-MATCH · 同δ/r严格兼容半径](canonical/support_normal_natural_class.md#sn-compatible) | implies → [SN-A-LOCAL · 三角原图的完整局部RLEB实例](canonical/support_normal_natural_class.md#sn-compatible) | 同一完整F_A、最近零锚属于图、全域coverage、全域gauge与V=E；只在d0≤r窗调用C185，保持全部完整输出。；**derived-checked；完整直接证明、父级与独立空白复算** |
| E315 | [SN-A-FIBERS · 三角原图全输入唯一完整纤维](canonical/support_normal_natural_class.md#sn-triangular) ∧ [SN-SUPPORT-COMPARE · 全部支撑面参数prox及反射比较](canonical/support_normal_natural_class.md#sn-elementary) | implies → [SN-DIRECT-TAIL · 三角全初值独立有限长度尾](canonical/support_normal_natural_class.md#sn-direct) | 同图法向k收缩与切向增量λbR_D\|\|y+\|\|^α；全部初值SN12尾及有限长，不合取SN-MATCH；点R因子不作点Q因子。；**derived-checked；完整直接证明、父级与独立空白复算** |
| E316 | [SN-B-OBJECT · 反馈原图与全局a(t)数据](canonical/support_normal_natural_class.md#sn-feedback) ∧ [SN-SUPPORT-COMPARE · 全部支撑面参数prox及反射比较](canonical/support_normal_natural_class.md#sn-elementary) | implies → [SN-B-EXISTS · 反馈全输入非空紧完整纤维](canonical/support_normal_natural_class.md#sn-feedback) | 全局ℓ-Lipschitz a≥a0>0；ξ≤0唯一(p,0)，ξ>0连续h在[0,kξ]跨ξ给全部根非空紧。；**derived-checked；完整直接证明、父级与独立空白复算** |
| E317 | [SN-B-OBJECT · 反馈原图与全局a(t)数据](canonical/support_normal_natural_class.md#sn-feedback) ∧ [SN-B-EXISTS · 反馈全输入非空紧完整纤维](canonical/support_normal_natural_class.md#sn-feedback) ∧ [SN-SUPPORT-COMPARE · 全部支撑面参数prox及反射比较](canonical/support_normal_natural_class.md#sn-elementary) | conditional → [SN-B-UNIQUE-RL · 小载荷条带完整唯一及全对RL](canonical/support_normal_natural_class.md#sn-feedback) | 固定Q>0且θ=αλ²bR_Dℓk^(α+1)Q^α<1；仅E_Q={ξ+≤Q}全部完整纤维唯一；图块G_Q同δ的SN15，条带外不声称单值。；**derived-checked；完整直接证明、父级与独立空白复算** |
| E318 | [SN-B-OBJECT · 反馈原图与全局a(t)数据](canonical/support_normal_natural_class.md#sn-feedback) | conditional → [SN-B-EB · 反馈完整真残差高阶EB](canonical/support_normal_natural_class.md#sn-feedback) | 固定同一F_B、f∉D、半直线法向；每个完整图值的切向gap下界独立给同ψ真EB，不从RL推导。；**derived-checked；完整直接证明、父级与独立空白复算** |
| E319 | [SN-B-EXISTS · 反馈全输入非空紧完整纤维](canonical/support_normal_natural_class.md#sn-feedback) ∧ [SN-SUPPORT-COMPARE · 全部支撑面参数prox及反射比较](canonical/support_normal_natural_class.md#sn-elementary) | implies → [SN-B-ALL-TAIL · 反馈全域全部选择有限长](canonical/support_normal_natural_class.md#sn-feedback) | 每个完整合法输出满足0≤y+≤k(y)+；全初值、全部选择SN12有限尾，不要求θ<1或严格聚合匹配。；**derived-checked；完整直接证明、父级与独立空白复算** |
| E320 | [SN-B-MULTI · 反馈同输入三个完整输出见证](canonical/support_normal_natural_class.md#sn-feedback) | refutes → [SN-B-GLOBAL-UNIQUE-FALSE · 反馈由小条带自动全域单值的错误扩大](canonical/support_normal_natural_class.md#sn-feedback) | 固定m=1,D=[−1,1],f=2,b=λ=1,α=1/2,a的分段8-Lipschitz数据；输入(0,9)至少三个完整输出，不反驳已带θ<1的小条带。；**derived-checked；完整直接证明、父级与独立空白复算** |
| E321 | [SN-OBJECT · 支撑函数与完整法锥的共同数据](canonical/support_normal_natural_class.md#sn-object) | conditional → [SN-ANCHOR-FAIL · 非退化α最优指数及固定二次锚失败](canonical/support_normal_natural_class.md#sn-failures) | 同一三角F_A另须C≠{0}；每个解锚与固定有限矩阵V，实际趋零完整图点否定SN17，完整近端给α最佳指数。；**derived-checked；完整直接证明、父级与独立空白复算** |
| E322 | [SN-DEGENERATE · C={0}的完整投影及τ=0证书](canonical/support_normal_natural_class.md#sn-failures) | refutes → [SN-UNQUALIFIED-FAIL-FALSE · 删除非零C门仍排除锚证书的错误概括](canonical/support_normal_natural_class.md#sn-failures) | 合法A数据C={0}时T(p,ξ)=(p,0)、反射等距、SN17用V=τI=0成立；只反驳漏门摘要，不否定C193非退化版本。；**derived-checked；完整直接证明、父级与独立空白复算** |
| E323 | [SN-B-OBJECT · 反馈原图与全局a(t)数据](canonical/support_normal_natural_class.md#sn-feedback) | conditional → [SN-ANCHOR-FAIL · 非退化α最优指数及固定二次锚失败](canonical/support_normal_natural_class.md#sn-failures) | 同一反馈F_B半直线法向；逐解小条带唯一已证，完整近端α最佳及每个固定有限矩阵V的SN17失败；不把两种原图拼为同一合取。；**derived-checked；完整直接证明、父级与独立空白复算** |

## 次问题与完整对象边界

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E324 | [SP-QDATA · C194完整退化预条件数据](canonical/secondary_problem_interfaces.md#sp-preconditioned) | implies → [SP-QFIBER · C194压缩完整纤维及实际覆盖](canonical/secondary_problem_interfaces.md#sp-preconditioned) | 实Hilbert；C有界线性满射，Q=C*C，A任意完整关系；步长1；等式保留空及多值，不认证核方向收敛；**derived-checked；规范自足推导与独立空白增量接收，外部优先性未核** |
| E325 | [SP-ATT-DATA · C195凸目标/半正定Q/线性项](canonical/secondary_problem_interfaces.md#sp-attainment) | implies → [SP-ATT · C195值域等价于实际取到](canonical/secondary_problem_interfaces.md#sp-attainment) | proper lsc凸f、bounded self-adjoint Q⪰0；实际取得最小值与a∈ran(∂f+Q)双向；不是值域闭包；**derived-checked；规范自足推导与独立空白增量接收，外部优先性未核** |
| E326 | [SP-PERT-DATA · C196同维完整扰动族q>1](canonical/secondary_problem_interfaces.md#sp-perturbation) | implies → [SP-PERT-FAIL · C196零扰动残差仍失高阶EB](canonical/secondary_problem_interfaces.md#sp-perturbation) | q>1；同一S=R×0、完整F0+h与F0+{0,h}；rH2=0但真残差\|t\|使高阶EB比值发散；不认证PPA发散；**derived-checked；规范自足推导与独立空白增量接收，外部优先性未核** |

## 8月外部框架比较

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E327 | [AUG-GPPA-DATA · C199完整自然子类及显式核/不变量](comparisons/2026_08_gppa_nfb/COMPARISON.md#gppa-overlap) | implies → [AUG-GPPA-OVERLAP · C199同原图普通选择的GPPA物理重合](comparisons/2026_08_gppa_nfb/COMPARISON.md#gppa-overlap) | 同一完整F(t,y)={(-c y^α,ay+n):n∈N_R+(y)}，全部a,c,λ,h>0及0<α<1；显式核v=(h/λ)(-K y_+^α,y_+)；含边界法锥与coverage。普通轨道不变量给物理率/有限长；warped纤维更大，不称完整算法相等。严格RLEB另取明列小R。；**derived-checked；固定v1相关原式、专篇与独立攻击交叉核验；全球先行性未核** |
| E328 | [GC-OBJECT · 完整二支 cap 图与全域唯一近端 C137](canonical/selection_geometric_cap.md#gc-object) | conditional → [AUG-GPPA-EXCLUDE · C200完整双支普通轨道无ASM核保持](comparisons/2026_08_gppa_nfb/COMPARISON.md#gppa-barrier) | C137完整cap、λ=1、初值(0,-1,1/64)，R=1/16严格RLEB已核；对任意h,ε>0及任何完整ε-ASM核，完整跨支迫正常核恒定，不能保持该普通轨道，允许另选支亦矛盾；此C200-v1只为ASM证明；mere配对单调加强另见C204。不排删支或任意lift，C205正支导入已成立。；**derived-checked；固定v1相关原式、专篇与独立攻击交叉核验；全球先行性未核** |
| E329 | [SF-OBJECT · 超线性完整二支关系及全输入唯一近端 C141](canonical/selection_superlinear_family.md#sf-object) | conditional → [AUG-GPPA-EXCLUDE · C200完整双支普通轨道无ASM核保持](comparisons/2026_08_gppa_nfb/COMPARISON.md#gppa-barrier) | C141固定参数及完整双支保持；p0≤0、0<r0<1的指定普通轨道；正法向紧区间剖面局部Lipschitz、间隙>0，任意完整ASM核正常恒定，非零正常更新矛盾。只针对此原图/轨道，不由cap数据推出另一图。 C204另加强配对单调；C206/C207子关系导入不被此同完整图障碍排除。；**derived-checked；固定v1相关原式、专篇与独立攻击交叉核验；全球先行性未核** |
| E330 | [LOG · C10 完整对数图的精确 Dini 门](canonical/general_modulus_dynamics.md#gm-log-object) | conditional → [AUG-GPPA-EXCLUDE · C200完整双支普通轨道无ASM核保持](comparisons/2026_08_gppa_nfb/COMPARISON.md#gppa-barrier) | C10全部a>0的完整对数双支及非驻定正法向普通轨道；正轴光滑与双支间隙8y触发同一正常核恒定证明；a>1才为Dini有限長实例，a≤1不赋C09正面结论。 C204另加强配对单调；C206/C207子关系导入不被此同完整图障碍排除。；**derived-checked；固定v1相关原式、专篇与独立攻击交叉核验；全球先行性未核** |
| E331 | [AUG-NFB-DATA · C201同空间完整拆分及固定NFB锚前件](comparisons/2026_08_gppa_nfb/COMPARISON.md#nfb-necessary) | implies → [AUG-NFB-ANCHOR · C201任意合格拆分强迫原图二次锚](comparisons/2026_08_gppa_nfb/COMPARISON.md#nfb-necessary) | 完整F=A+C；S固定有界自伴强单调，β>0，ρ>−β，C全局β-cocoercive，A在每个解图锚ρS^-1-comonotone；对每个完整(x,f)及零锚z，经平方配方得〈x−z,f〉≥βρ/(β+ρ)\|\|f\|\|²_S^-1；与M/算法门无关。；**derived-checked；固定v1相关原式、专篇与独立攻击交叉核验；全球先行性未核** |
| E332 | [SN-ANCHOR-FAIL · 非退化α最优指数及固定二次锚失败](canonical/support_normal_natural_class.md#sn-failures) ∧ [AUG-NFB-ANCHOR · C201任意合格拆分强迫原图二次锚](comparisons/2026_08_gppa_nfb/COMPARISON.md#nfb-necessary) | implies → [AUG-NFB-EXCLUDE · C201完整失败图无合格同空间拆分](comparisons/2026_08_gppa_nfb/COMPARISON.md#nfb-necessary) | C193非退化自然类每个固定有限V局部失败；任一候选完整同空间NFB拆分都生成某固定V，故全部排除。C191法向集合={0}退化门不能删除；不排任意lift。；**derived-checked；固定v1相关原式、专篇与独立攻击交叉核验；全球先行性未核** |
| E333 | [GC-OBJECT · 完整二支 cap 图与全域唯一近端 C137](canonical/selection_geometric_cap.md#gc-object) ∧ [AUG-NFB-ANCHOR · C201任意合格拆分强迫原图二次锚](comparisons/2026_08_gppa_nfb/COMPARISON.md#nfb-necessary) | conditional → [AUG-NFB-EXCLUDE · C201完整失败图无合格同空间拆分](comparisons/2026_08_gppa_nfb/COMPARISON.md#nfb-necessary) | C137任意零锚取法向ε、第一切向位移ε^δ，0<δ<1/2，合法正支负配对阶1/2+δ小于残差平方阶1；显式局部序列排除每个固定V，因此无任意合格同空间完整拆分。；**derived-checked；固定v1相关原式、专篇与独立攻击交叉核验；全球先行性未核** |
| E334 | [SF-OBJECT · 超线性完整二支关系及全输入唯一近端 C141](canonical/selection_superlinear_family.md#sf-object) ∧ [AUG-NFB-ANCHOR · C201任意合格拆分强迫原图二次锚](comparisons/2026_08_gppa_nfb/COMPARISON.md#nfb-necessary) | conditional → [AUG-NFB-EXCLUDE · C201完整失败图无合格同空间拆分](comparisons/2026_08_gppa_nfb/COMPARISON.md#nfb-necessary) | C141同一固定参数完整原图，任意零锚、法向ε、第一切向位移ε^δ，0<δ<γ/ν，第二坐标不移；负配对阶γ/ν+δ小于残差平方阶2γ/ν，正常正项阶1+1/ν更大，故每个固定V失败。；**derived-checked；固定v1相关原式、专篇与独立攻击交叉核验；全球先行性未核** |
| E335 | [LOG · C10 完整对数图的精确 Dini 门](canonical/general_modulus_dynamics.md#gm-log-object) ∧ [AUG-NFB-ANCHOR · C201任意合格拆分强迫原图二次锚](comparisons/2026_08_gppa_nfb/COMPARISON.md#nfb-necessary) | conditional → [AUG-NFB-EXCLUDE · C201完整失败图无合格同空间拆分](comparisons/2026_08_gppa_nfb/COMPARISON.md#nfb-necessary) | C10每个a>0完整原图，h=ℓ_a(4y)，切向位移√h，合法正支给(-h^(3/2)+3y²)/(h²+9y²)→−∞；每个固定V局部失败，故任意合格同空间拆分排除，不反驳source theorem。；**derived-checked；固定v1相关原式、专篇与独立攻击交叉核验；全球先行性未核** |
| E336 | [AUG-NFB-OVERLAP-DATA · C202负恒等/旋转完整图及合法参数](comparisons/2026_08_gppa_nfb/COMPARISON.md#nfb-overlap) | implies → [AUG-NFB-OVERLAP · C202非单调普通PPA与NFB真实重合](comparisons/2026_08_gppa_nfb/COMPARISON.md#nfb-overlap) | C202负恒等F=−Id、普通λ3与明列ρ−11/10,μ1/10,β100,NFBτ3,θ1,u0=0等全部门；Algorithm3.7完整逐步相等且source下降788/2967>0。本库C02严格兼容成立。纯旋转另有source下降1/3，但本库直接兼容等1，只标C24覆盖。；**derived-checked；固定v1相关原式、专篇与独立攻击交叉核验；全球先行性未核** |
| E337 | [AUG-NFB-LIFT-DATA · C203完整标准lift及product NFB全部前件](comparisons/2026_08_gppa_nfb/COMPARISON.md#nfb-lift) ∧ [AUG-NFB-ANCHOR · C201任意合格拆分强迫原图二次锚](comparisons/2026_08_gppa_nfb/COMPARISON.md#nfb-necessary) | implies → [AUG-NFB-LIFT-ANCHOR · C203固定product二次锚压缩回原图](comparisons/2026_08_gppa_nfb/COMPARISON.md#nfb-lift) | 同一product K满足NFB v1 Assumption3.1，特别product前向β-cocoercive、β>0、ρ>−β、全部product解锚comonotone及固定有界自伴强单调度量；标准完整F=A+C+D+L*BL、product关系((A+C+D)z+L*v,B^-1v−Lz)，全部原图值lift成(f,0)，零锚也lift；应用同一product空间C201才可压缩得原固定二次锚。源全图量词不要求辅助变量近锚；局部新定理另核近锚保真門。；**derived-checked；固定v1相关原式、专篇与独立攻击交叉核验；全球先行性未核** |
| E338 | [SN-ANCHOR-FAIL · 非退化α最优指数及固定二次锚失败](canonical/support_normal_natural_class.md#sn-failures) ∧ [AUG-NFB-LIFT-ANCHOR · C203固定product二次锚压缩回原图](comparisons/2026_08_gppa_nfb/COMPARISON.md#nfb-lift) | implies → [AUG-NFB-LIFT-EXCLUDE · C203完整失败图无合格标准lift](comparisons/2026_08_gppa_nfb/COMPARISON.md#nfb-lift) | C193非退化同一完整自然原图与标准full-graph lift合同；局部每固定矩阵锚失败对压缩矩阵矛盾。只排此标准表示，不排任意改变输出/配对的lift。；**derived-checked；固定v1相关原式、专篇与独立攻击交叉核验；全球先行性未核** |
| E339 | [GC-OBJECT · 完整二支 cap 图与全域唯一近端 C137](canonical/selection_geometric_cap.md#gc-object) ∧ [AUG-NFB-LIFT-ANCHOR · C203固定product二次锚压缩回原图](comparisons/2026_08_gppa_nfb/COMPARISON.md#nfb-lift) | conditional → [AUG-NFB-LIFT-EXCLUDE · C203完整失败图无合格标准lift](comparisons/2026_08_gppa_nfb/COMPARISON.md#nfb-lift) | C137全部零锚合法局部序列的负配对阶与残差平方阶矛盾；保持全部原图值及product零锚的标准lift必须产生固定原二次锚，故不存在合格表示；任意其它lift仍开放。；**derived-checked；固定v1相关原式、专篇与独立攻击交叉核验；全球先行性未核** |
| E340 | [SF-OBJECT · 超线性完整二支关系及全输入唯一近端 C141](canonical/selection_superlinear_family.md#sf-object) ∧ [AUG-NFB-LIFT-ANCHOR · C203固定product二次锚压缩回原图](comparisons/2026_08_gppa_nfb/COMPARISON.md#nfb-lift) | conditional → [AUG-NFB-LIFT-EXCLUDE · C203完整失败图无合格标准lift](comparisons/2026_08_gppa_nfb/COMPARISON.md#nfb-lift) | C141指定完整图合法局部序列γ/ν+δ<2γ/ν的阶矛盾；保持全部原图值及product零锚的标准lift必须产生固定原二次锚，故不存在合格表示；任意其它lift仍开放。；**derived-checked；固定v1相关原式、专篇与独立攻击交叉核验；全球先行性未核** |
| E341 | [LOG · C10 完整对数图的精确 Dini 门](canonical/general_modulus_dynamics.md#gm-log-object) ∧ [AUG-NFB-LIFT-ANCHOR · C203固定product二次锚压缩回原图](comparisons/2026_08_gppa_nfb/COMPARISON.md#nfb-lift) | conditional → [AUG-NFB-LIFT-EXCLUDE · C203完整失败图无合格标准lift](comparisons/2026_08_gppa_nfb/COMPARISON.md#nfb-lift) | C10每个a>0完整图的h=ℓ_a(4y)负商发散；保持全部原图值及product零锚的标准lift必须产生固定原二次锚，故不存在合格表示；任意其它lift仍开放。；**derived-checked；固定v1相关原式、专篇与独立攻击交叉核验；全球先行性未核** |
| E342 | [GC-OBJECT · 完整二支 cap 图与全域唯一近端 C137](canonical/selection_geometric_cap.md#gc-object) ∧ [AUG-GPPA-PM-DATA · C204标量递增剖面及连续异号双支](comparisons/2026_08_gppa_nfb/pair_monotone_barrier.md#pm-profile) | conditional → [AUG-GPPA-PM-EXCLUDE · C204无核正则性完整图同轨道障碍](comparisons/2026_08_gppa_nfb/pair_monotone_barrier.md#pm-proof) | 同C137完整双支、η≤0,y>0标量φ=√y；全pair仅〈Δf,Δv〉≥0、不加任何核正则性。正常核恒定，与初值(0,-1,1/64)普通非驻定更新矛盾，任意正逐步h_k及重新选支亦不可能。只排同完整F；C205保零集删支导入不被排除。；**derived-checked；完整证明及独立6.1-sol接收，有限检查仅作算术佐证；全球先行性未核** |
| E343 | [SF-OBJECT · 超线性完整二支关系及全输入唯一近端 C141](canonical/selection_superlinear_family.md#sf-object) ∧ [AUG-GPPA-PM-DATA · C204标量递增剖面及连续异号双支](comparisons/2026_08_gppa_nfb/pair_monotone_barrier.md#pm-profile) | conditional → [AUG-GPPA-PM-EXCLUDE · C204无核正则性完整图同轨道障碍](comparisons/2026_08_gppa_nfb/pair_monotone_barrier.md#pm-proof) | 同C141全部参数，η≤0,0<y<1，φ=y^(γ/ν)递增且正轴局部Lipschitz，a±=±y^(1/ν)-y连续异号。跨支加权迫核第一分量非增，网格×总变差迫正常核恒定，不能保持p0≤0,0<r0<1指定正尾。C206删支/截窗导入不被排除。；**derived-checked；完整证明及独立6.1-sol接收，有限检查仅作算术佐证；全球先行性未核** |
| E344 | [LOG · C10 完整对数图的精确 Dini 门](canonical/general_modulus_dynamics.md#gm-log-object) ∧ [AUG-GPPA-PM-DATA · C204标量递增剖面及连续异号双支](comparisons/2026_08_gppa_nfb/pair_monotone_barrier.md#pm-profile) | conditional → [AUG-GPPA-PM-EXCLUDE · C204无核正则性完整图同轨道障碍](comparisons/2026_08_gppa_nfb/pair_monotone_barrier.md#pm-proof) | 同C10每a>0、φ=ℓ_a(4y)严格递增局部Lipschitz、正常3y/-5y异号，完整图配对单调正常核恒定；非驻定正尾不能保持。a>1正面轨道仍有C207正支T1及额外物理桥导入；a≤1不称收敛实例。；**derived-checked；完整证明及独立6.1-sol接收，有限检查仅作算术佐证；全球先行性未核** |
| E345 | [GC-OBJECT · 完整二支 cap 图与全域唯一近端 C137](canonical/selection_geometric_cap.md#gc-object) | implies → [AUG-GPPA-CAP-POS · C205保零集cap完整正支及显式ASM核](comparisons/2026_08_gppa_nfb/sol61_branch_restriction.md#br-cap) | C205仅删原负支保全部切向图，零片不变，全部r≥0完整普通J与原图同；r<0完整普通J空。v=(-2√y+,0,y+),h1，全pair1-ASM、全输入warped coverage及完整逆像R-Lipschitz1/3。；**derived-checked；完整证明及独立6.1-sol接收，有限检查仅作算术佐证；全球先行性未核** |
| E346 | [AUG-GPPA-CAP-POS · C205保零集cap完整正支及显式ASM核](comparisons/2026_08_gppa_nfb/sol61_branch_restriction.md#br-cap) | conditional → [AUG-GPPA-CAP-IMPORT · C205指定cap原轨道由正支T2导入](comparisons/2026_08_gppa_nfb/sol61_branch_restriction.md#br-cap) | 原普通初值η0≤0,r0≥0，I=ξ0+2√r0预先固定，v(xk)=xk-(I,η0,0)，每原步为F+ GPPA选择；源T2(a)全部门满足，给物理R-linear及有限长。r0<0原首步后导入正尾。η0>0不由此桥覆盖；原精确1/2率不由源1/√3上界自动给出。；**derived-checked；完整证明及独立6.1-sol接收，有限检查仅作算术佐证；全球先行性未核** |
| E347 | [SF-OBJECT · 超线性完整二支关系及全输入唯一近端 C141](canonical/selection_superlinear_family.md#sf-object) | conditional → [AUG-GPPA-SF-POS · C206完整截断正支及clip尾和ASM核](comparisons/2026_08_gppa_nfb/sol61_branch_restriction.md#br-superlinear) | C206全部0<γ<1,ν>1,A,B>0；固定0<R<min(1,ν^(-1/(ν-1)))。保0≤y≤R^ν完整正支，E=Σy^(γν^j),v=(-hAE(clip_[0,R]y),0,hclipy),h>0；K_R有限、m_R>0给全pair ASM，完整逆像R-Lipschitz及所有warped输入覆盖，零片不变。；**derived-checked；完整证明及独立6.1-sol接收，有限检查仅作算术佐证；全球先行性未核** |
| E348 | [AUG-GPPA-SF-POS · C206完整截断正支及clip尾和ASM核](comparisons/2026_08_gppa_nfb/sol61_branch_restriction.md#br-superlinear) | conditional → [AUG-GPPA-SF-IMPORT · C206指定超线性原尾的T2物理导入](comparisons/2026_08_gppa_nfb/sol61_branch_restriction.md#br-superlinear) | 原普通初值η0≤0,0<r0≤R，不变量I=ξ0+AE(r0)、E(r)-E(r^ν)=r^γ给精确物理桥h(xk-x*)；源T2给同原尾的几何上界/有限长。所有η0≤0,0<\|r0\|<1有限前缀后进入窗。非全原图表示，η0>0及精确超线性尾/选择锐模不由此导入。；**derived-checked；完整证明及独立6.1-sol接收，有限检查仅作算术佐证；全球先行性未核** |
| E349 | [LOG · C10 完整对数图的精确 Dini 门](canonical/general_modulus_dynamics.md#gm-log-object) | conditional → [AUG-GPPA-LOG-POS · C207可和对数正支及配对单调尾和核](comparisons/2026_08_gppa_nfb/sol61_branch_restriction.md#br-log) | C207仅a>1，完整正支(-ℓ_a(4y),3y),y≥0，原零线不变。E_a=Σℓ_a(4^-j y)积分尾界有限且0连续，v=(-E_a(y+),y+),h1；全pair单调、全部warped coverage及完整逆像R-Lipschitz1/3。该核无正ASM常数，a≤1级数发散。；**derived-checked；完整证明及独立6.1-sol接收，有限检查仅作算术佐证；全球先行性未核** |
| E350 | [AUG-GPPA-LOG-POS · C207可和对数正支及配对单调尾和核](comparisons/2026_08_gppa_nfb/sol61_branch_restriction.md#br-log) | conditional → [AUG-GPPA-LOG-IMPORT · C207对数原尾的T1加物理长度桥](comparisons/2026_08_gppa_nfb/sol61_branch_restriction.md#br-log) | 原正初值r0>0，预先I=t0+E_a(r0)及尾恒等给v=x-x*；源T1(c)仅给零集距离趋零，E_a在0连续另给物理点收敛，正切向尾和/正常望远镜另给长度≤E_a(r0)+r0。负初值保有限原首步后导入。有限长不是源T1单独输出，不宣称一般Dini theorem已被原文发表。；**derived-checked；完整证明及独立6.1-sol接收，有限检查仅作算术佐证；全球先行性未核** |

## 一般模广义 PPA

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E351 | [GP-OBJECT · C208完整核并集/纤维/真残差对象](canonical/generalized_ppa_modulus.md#gpm-objects) ∧ [GP-DATA · 同图coverage/零锚/反射窗/核真EB门](comparisons/2026_08_gppa_nfb/gppa_nonlinear_kernel_theorem.md#ngk-data) | conditional → [GP-ONE · C209一步三分支能量与合法逆截断](canonical/generalized_ppa_modulus.md#gpm-theorem) | C208完整核对象合取同图coverage、全零锚、输入对≤R反射模、实际完整核真EB及B(R)/λ≤t̄；近极小锚给d+²+s²≤C(d),V(d+)≤C(d)，可选耗散给W(d+)≤d²。先证d+≤M才截断逆。；**derived-checked；完整证明与本轮独立受检，有限计算仅佐证；全球先行性未核** |
| E352 | [GP-ONE · C209一步三分支能量与合法逆截断](canonical/generalized_ppa_modulus.md#gpm-theorem) ∧ [GP-SUM · 严格衰减/可和包络/初值留域门](comparisons/2026_08_gppa_nfb/gppa_nonlinear_kernel_theorem.md#ngk-length) | conditional → [GP-CONV · C209全部核轨道留域/有限长/点极限](canonical/generalized_ppa_modulus.md#gpm-theorem) | 全窗τ<t,Hτ(d0)=ΣB(τ^j d0)<∞，初值d0<R，严格长度预算小于初值到U外距离。先由有限前缀证明留域再调用coverage；全部块核输出唯一，物理纤维可能多值。；**derived-checked；完整证明与本轮独立受检，有限计算仅佐证；全球先行性未核** |
| E353 | [GP-ONE · C209一步三分支能量与合法逆截断](canonical/generalized_ppa_modulus.md#gpm-theorem) ∧ [GP-DINI · 几何距离/Dini及严格初值预算](canonical/generalized_ppa_modulus.md#gpm-theorem) | conditional → [GP-SUM · 严格衰减/可和包络/初值留域门](comparisons/2026_08_gppa_nfb/gppa_nonlinear_kernel_theorem.md#ngk-length) | τ≤κt与ω Dini给几何包络可和；另核严格初值预算。Dini只与ω几何采样等价，不称更快τ包络的必要条件。；**derived-checked；完整证明与本轮独立受检，有限计算仅佐证；全球先行性未核** |
| E354 | [GP-ONE · C209一步三分支能量与合法逆截断](canonical/generalized_ppa_modulus.md#gpm-theorem) ∧ [GP-ENERGY · C≤qV/R≤M及独立严格能量预算](canonical/generalized_ppa_modulus.md#gpm-theorem) | conditional → [GP-CONV · C209全部核轨道留域/有限长/点极限](canonical/generalized_ppa_modulus.md#gpm-theorem) | R≤M,C≤qV,q<1，sqrt(qV(d0))/(1-sqrtq)为独立严格留域预算。V(dk)几何下降使实际步可和，不强制松B∘τ的可和性或Dini。；**derived-checked；完整证明与本轮独立受检，有限计算仅佐证；全球先行性未核** |
| E355 | [GP-OBJECT · C208完整核并集/纤维/真残差对象](canonical/generalized_ppa_modulus.md#gpm-objects) ∧ [GP-ASM-DATA · 源完整ASM/非空零集/Q coverage](comparisons/2026_08_gppa_nfb/gppa_nonlinear_kernel_theorem.md#ngk-source-inclusion) | implies → [GP-SOURCE · C209全部正ASM源T2核实例包含](canonical/generalized_ppa_modulus.md#gpm-inclusion) | 源v1 T2(a)全部门迫Z=v(zerF)闭单点，ω=t,ψ=s/ε,V=(1+λ²ε²)t²；每个λε>0能量收缩。源锚另给(1+λε)^-1；局部逆R门仅在选中残差入其球后输送物理集合距离，未供物理点。；**derived-checked；完整证明与本轮独立受检，有限计算仅佐证；全球先行性未核** |
| E356 | [GP-CONV · C209全部核轨道留域/有限长/点极限](canonical/generalized_ppa_modulus.md#gpm-theorem) ∧ [GP-LIFT-DATA · 全端点反演/零身份/输出领圈门](canonical/generalized_ppa_modulus.md#gpm-physical) | conditional → [GP-PHYSICAL · C210物理端点/零极限条件提升](canonical/generalized_ppa_modulus.md#gpm-physical) | 输出领圈全端点η(0+)=0控制物理Cauchy；零身份另需闭目标+真物理EB/闭图零极限或homeomorphic拉回。只有相邻允许转移界时，不独自供端点结论。；**derived-checked；完整证明与本轮独立受检，有限计算仅佐证；全球先行性未核** |
| E357 | [GP-CONV · C209全部核轨道留域/有限长/点极限](canonical/generalized_ppa_modulus.md#gpm-theorem) ∧ [GP-LIFT-DATA · 全端点反演/零身份/输出领圈门](canonical/generalized_ppa_modulus.md#gpm-physical) ∧ [GP-COMP-DINI · 逆模复合步可和与物理预算](canonical/generalized_ppa_modulus.md#gpm-physical) | conditional → [GP-PHYS-LENGTH · C210物理有限长/回缩额外门](canonical/generalized_ppa_modulus.md#gpm-physical) | Ση(B(τ^j r))有限给物理长度；几何距离时复合Dini充分，非任意松模对个别轨道必要。严格物理预算先留域；回缩另需核连续/唯一物理输出/共同尾。homeomorphic端点拉回可只用核Dini。；**derived-checked；完整证明与本轮独立受检，有限计算仅佐证；全球先行性未核** |
| E358 | [GC-OBJECT · 完整二支 cap 图与全域唯一近端 C137](canonical/selection_geometric_cap.md#gc-object) ∧ [SF-OBJECT · 超线性完整二支关系及全输入唯一近端 C141](canonical/selection_superlinear_family.md#sf-object) ∧ [LOG · C10 完整对数图的精确 Dini 门](canonical/general_modulus_dynamics.md#gm-log-object) ∧ [GP-V-DATA · 非线性双射核共轭完整图值](canonical/generalized_ppa_modulus.md#gpm-strict) | conditional → [GP-STRICT · C211非线性强单调核完整双支证书](canonical/generalized_ppa_modulus.md#gpm-strict) | 完整F^V=G∘V不改图值，J^V=V^-1J_GV，完整真残差保留；指定非线性双Lipschitz核σ+强单调。各族小窗RL/真EB/兼容完整保留，跨支量词不删。；**derived-checked；完整证明与本轮独立受检，有限计算仅佐证；全球先行性未核** |
| E359 | [GP-STRICT · C211非线性强单调核完整双支证书](canonical/generalized_ppa_modulus.md#gpm-strict) ∧ [AUG-GPPA-PM-DATA · C204标量递增剖面及连续异号双支](comparisons/2026_08_gppa_nfb/pair_monotone_barrier.md#pm-profile) | conditional → [GP-EXCLUDE · C211任意源配对核同完整算法障碍](canonical/generalized_ppa_modulus.md#gpm-strict) | 同完整双支、连通正法向片、公共递增局部Lipschitz剖面，任意无正则性源配对单调核正常分量恒定；指定非驻定GPPA正常图值非零，与任意正步长更新矛盾。不排常量核存在或删支改图。；**derived-checked；完整证明与本轮独立受检，有限计算仅佐证；全球先行性未核** |
| E360 | [GP-STRICT · C211非线性强单调核完整双支证书](canonical/generalized_ppa_modulus.md#gpm-strict) ∧ [SF-OBJECT · 超线性完整二支关系及全输入唯一近端 C141](canonical/selection_superlinear_family.md#sf-object) | conditional → [GP-QORDER · C211任意指定真实物理Q-ν族](canonical/generalized_ppa_modulus.md#gpm-strict) | 全部ν>1,0<γ<1,A,B>0；指定η0≤0,0<r0<1且认证尾窗，正常rnext=r^ν，物理误差e~Ar^γ，e_next/e^ν→A^(1-ν)。可选ν>2，非全部模型普适精确阶。；**derived-checked；完整证明与本轮独立受检，有限计算仅佐证；全球先行性未核** |
| E361 | [GP-ONE · C209一步三分支能量与合法逆截断](canonical/generalized_ppa_modulus.md#gpm-theorem) ∧ [GP-SHELL-DATA · 配对单调/弱EB/合法壳层预算](comparisons/2026_08_gppa_nfb/gppa_nonlinear_kernel_theorem.md#ngk-shell) | conditional → [GP-SHELL · C212弱EB壳层长度及固定T2严格例](comparisons/2026_08_gppa_nfb/gppa_nonlinear_kernel_theorem.md#ngk-shell) | 配对单调或全部所用锚对单调，0<d0≤M，Σ[rj+rj²/(λg(rj/2))]有限且严格留域。壳内平方望远镜、每壳一次越壳步；ψ=Ks^q,q>1/2充分。d0=0单独吸收；固定T2严格例不排T1或改核。；**derived-checked；完整证明与本轮独立受检，有限计算仅佐证；全球先行性未核** |
| E362 | [GP-OBJECT · C208完整核并集/纤维/真残差对象](canonical/generalized_ppa_modulus.md#gpm-objects) ∧ [GP-INEXACT-DATA · 完整T/核收缩/误差后Q/全窗预算](canonical/gppa_inexact_modulus.md#gi-data) | conditional → [GP-INEXACT · C213误差卷积/核管/物理模管](canonical/gppa_inexact_modulus.md#gi-tube) | 完整单值核T在Q_R覆盖且距离θ收缩/步B；实际znext=Tz+e∈Q与Dk≤R合取。给卷积和持续管；物理误差用实际向前τ，全域逆ρ与同域预算才给物理管；点/长度另需可和，不含源T4全部正则化。；**derived-checked；完整证明与本轮独立受检，有限计算仅佐证；全球先行性未核** |
| E363 | [LOG · C10 完整对数图的精确 Dini 门](canonical/general_modulus_dynamics.md#gm-log-object) ∧ [GP-SPIRAL-DATA · 完整log双支/半阶逆twist/边界校准](comparisons/2026_08_gppa_nfb/gppa_physical_transfer.md#gp-spiral) | conditional → [GP-SPIRAL · C214核长度/物理长度锐门及回缩](comparisons/2026_08_gppa_nfb/gppa_physical_transfer.md#gp-spiral) | a>1完整ℝ³ log双支、homeomorphic twist及半阶两点逆模，λ1全部warped coverage。指定ρ尾轨道核有限长且物理点收敛；1<a<2步~c(a-1)/k,a2取c=π/(log4)²发散，a>2长度有限，完整映射有连续回缩。；**derived-checked；完整证明与本轮独立受检，有限计算仅佐证；全球先行性未核** |
| E364 | [GP-EXCLUDE · C211任意源配对核同完整算法障碍](canonical/generalized_ppa_modulus.md#gpm-strict) ∧ [AUG-GPPA-CAP-IMPORT · C205指定cap原轨道由正支T2导入](comparisons/2026_08_gppa_nfb/sol61_branch_restriction.md#br-cap) ∧ [AUG-GPPA-SF-IMPORT · C206指定超线性原尾的T2物理导入](comparisons/2026_08_gppa_nfb/sol61_branch_restriction.md#br-superlinear) ∧ [AUG-GPPA-LOG-IMPORT · C207对数原尾的T1加物理长度桥](comparisons/2026_08_gppa_nfb/sol61_branch_restriction.md#br-log) | limits → [GP-STRICT-SCOPE · 严格完整图比较保留删支导入边界](canonical/generalized_ppa_modulus.md#gpm-assets) | C211同完整图指定广义轨道表示障碍保留；C205–207保零集删支导入经homeomorphic拉回仍能证明对应轨道收敛。不能升级整篇源绝对优越、任意改写无法证明或全球新颖性。；**derived-checked；完整证明与本轮独立受检，有限计算仅佐证；全球先行性未核** |

## GPPA改写与正则化补充

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E365 | [GP-REWRITE-CONTRACT · 改写族/物理输出/盆地与完整图合同](canonical/gppa_reformulation_boundary.md#grb-contract) ∧ [GP-LINEARIZE-DATA · 二维完整SF/正盆地/预先尾和与坐标](canonical/gppa_reformulation_boundary.md#grb-linearization) | conditional → [GP-LINEARIZE · C215全部正盆地T共轭为线性单调PPA](canonical/gppa_reformulation_boundary.md#grb-linearization) | 任意ν>1、0<γ<1、A>0、0<ρ<1，二维完整双支SF的全部正盆地输入/完整T，经H=(ξ+AE,h)共轭J_K=(I,u/ν)；K,w全图ASM/coverage/逆像门另核，负输入仅原有限首步后导入。；**derived-checked；本轮主代理完整重构/反算及有限佐证；无新增团队审查，先行性未核** |
| E366 | [GP-LINEARIZE · C215全部正盆地T共轭为线性单调PPA](canonical/gppa_reformulation_boundary.md#grb-linearization) | limits → [GP-ORDER-BOUNDARY · C215真实Q阶不在任意homeomorphism下不变](canonical/gppa_reformulation_boundary.md#grb-orders) | 原物理Q-ν与改写坐标Q-linear可为同一盆地动态；H非Lipschitz，不把边界转授给双Lipschitz或全部负输入/图值保真合同。；**derived-checked；本轮主代理完整重构/反算及有限佐证；无新增团队审查，先行性未核** |
| E367 | [GP-REG-DATA · 原pair/全域L核/两零集/真实误差/原RC域](canonical/gppa_regularized_stability.md#grs-data) | conditional → [GP-REG-CANCEL · C216正则化核卷积与原图残差抵消](canonical/gppa_regularized_stability.md#grs-proof) | 固定ε,λ>0、δ≥0；每条合法正则化物理误差轨道，原完整pair-monotonicity与核L-Lipschitz给q卷积，原值在hat x，抵消给\|\|f\|\|≤D/λ+εa；零锚核唯一且\|\|cε\|\|≤a。；**derived-checked；本轮主代理完整重构/反算及有限佐证；无新增团队审查，先行性未核** |
| E368 | [GP-REG-DATA · 原pair/全域L核/两零集/真实误差/原RC域](canonical/gppa_regularized_stability.md#grs-data) ∧ [GP-REG-CANCEL · C216正则化核卷积与原图残差抵消](canonical/gppa_regularized_stability.md#grs-proof) | conditional → [GP-REG-TUBE · C216合法残差域/jump-gauge距离管](canonical/gppa_regularized_stability.md#grs-tube) | b=Lδ(1+λε)/(λ²ε)+εa<原RC半径σ；非减ρ只保证原点右连续，故limsup原零距离≤δ+ρ(b+)。不授予物理点/长度或任意初值coverage。；**derived-checked；本轮主代理完整重构/反算及有限佐证；无新增团队审查，先行性未核** |
| E369 | [GP-REG-DATA · 原pair/全域L核/两零集/真实误差/原RC域](canonical/gppa_regularized_stability.md#grs-data) ∧ [GP-REG-TUBE · C216合法残差域/jump-gauge距离管](canonical/gppa_regularized_stability.md#grs-tube) | conditional → [GP-REG-T4 · C216源T4距离双极限包含与更紧预算](canonical/gppa_regularized_stability.md#grs-tube) | δ=ε²、每个小ε有合法轨道族，bε→0。L>0有bε<Bε的严格残差裕度，恢复源印ρ(Bε)且可用中间预算；L=0真实原值−εc直接处理。原双极限0，不改为ε_k逐步变化。；**derived-checked；本轮主代理完整重构/反算及有限佐证；无新增团队审查，先行性未核** |
| E370 | [GP-STRICT · C211非线性强单调核完整双支证书](canonical/generalized_ppa_modulus.md#gpm-strict) ∧ [GP-EXCLUDE · C211任意源配对核同完整算法障碍](canonical/generalized_ppa_modulus.md#gpm-strict) ∧ [GP-LINEARIZE · C215全部正盆地T共轭为线性单调PPA](canonical/gppa_reformulation_boundary.md#grb-linearization) ∧ [GP-REWRITE-CONTRACT · 改写族/物理输出/盆地与完整图合同](canonical/gppa_reformulation_boundary.md#grb-contract) | open → [GP-REWRITE-OPEN · C217保真改写饱和类存在性分离开放](canonical/gppa_reformulation_boundary.md#grb-verdict) | 固定核/原完整图严格性不能下传任意改写饱和类；现有见证可导入不证明全部类相等。先冻结允许族与目标物理输出，再证包含及存在非导入实例。；**open；条件族或先行性未闭** |
| E371 | [GP-CONV · C209全部核轨道留域/有限长/点极限](canonical/generalized_ppa_modulus.md#gpm-theorem) ∧ [GP-PRIORITY-READ · 团队实读一级先行与已闭具体桥](novelty/2026_10_09/PRIORITY_FOLLOWUP.md#pf-evidence) | open → [GP-PRIORITY-OPEN · C217精确Claim优先性及未读源义务](novelty/2026_10_09/README.md#nov-obligations) | 一般gauge、warped核、标量尾和留域均有一级先行接口；有限搜索未命中不能证明全球不存在同一/等价结果。逐Claim完整前件与输出比较仍未闭。；**open；条件族或先行性未闭** |
| E372 | [GP-REG-T4 · C216源T4距离双极限包含与更紧预算](canonical/gppa_regularized_stability.md#grs-tube) ∧ [GP-ORDER-BOUNDARY · C215真实Q阶不在任意homeomorphism下不变](canonical/gppa_reformulation_boundary.md#grb-orders) ∧ [GP-PRIORITY-READ · 团队实读一级先行与已闭具体桥](novelty/2026_10_09/PRIORITY_FOLLOWUP.md#pf-evidence) | limits → [GP-STRICT-SCOPE · 严格完整图比较保留删支导入边界](canonical/generalized_ppa_modulus.md#gpm-assets) | C216正面源T4包含和更紧残差预算不等于全球新颖或全篇/任意表示严格支配；C215限制现有见证的改写非导入性，C209/C211原固定对象身份保留。；**derived-checked；本轮主代理完整重构/反算及有限佐证；无新增团队审查，先行性未核** |

## GPPA首创性查证与精确边界

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E373 | [GP-OBJECT · C208完整核并集/纤维/真残差对象](canonical/generalized_ppa_modulus.md#gpm-objects) ∧ [GP-DATA · 同图coverage/零锚/反射窗/核真EB门](comparisons/2026_08_gppa_nfb/gppa_nonlinear_kernel_theorem.md#ngk-data) | conditional → [GP-EB-STEP · C218完整真残差到输入步EB](canonical/gppa_almost_averaged_bridge.md#gab-residual) | 同一图块输出真EB及s/λ合法窗，d(z,Z)≤s+ψ(s/λ)；导入相对FixT∩Λ步EB另须目标保距离，不把延长gauge当域外EB。；**derived-checked；正文及独立敌对重构，全球优先性未核** |
| E374 | [GP-DATA · 同图coverage/零锚/反射窗/核真EB门](comparisons/2026_08_gppa_nfb/gppa_nonlinear_kernel_theorem.md#ngk-data) | conditional → [GP-AA-LINEAR · C218线性反射与AA/submonotone接口](canonical/gppa_almost_averaged_bridge.md#gab-linear) | 仅在线性反射ω(t)=Lt的所用点对，α=1/2、ε=max(0,(L²−1)/2)；所引LTT-v2定义ε<1故L<√3，更大L只保代数界而不授予该源定理。；**derived-checked；正文及独立敌对重构，全球优先性未核** |
| E375 | [GP-NONCALM-DATA · 完整SF正常输入序列及双Lipschitz合法域](canonical/gppa_almost_averaged_bridge.md#gab-obstruction) | conditional → [GP-AA-OBSTRUCTION · C218正常序列上的AA非calm障碍](canonical/gppa_almost_averaged_bridge.md#gab-obstruction) | ν>1、0<γ<1、A0>0；域包含正正常z_r→p，原T零锚比≥A0r^(γ−1)；双Lipschitz在这些输入/输出/锚上合法时保(m/M)下界。薄域Λ=S不在否定范围。；**derived-checked；正文及独立敌对重构，全球优先性未核** |
| E376 | [GP-OBJECT · C208完整核并集/纤维/真残差对象](canonical/generalized_ppa_modulus.md#gpm-objects) ∧ [GP-RESONANCE-DATA · 临界完整log轨道/任意c/对数段初值](canonical/gppa_spiral_resonance.md#gsr-statement) | conditional → [GP-RESONANCE · C219临界整圈共振iff物理有限长](canonical/gppa_spiral_resonance.md#gsr-proof) | 保持a=2完整双支及指定负射线核尾，0<y0≤e^−2、任意固定c∈R；物理长度有限iff c(log4)²∈2πZ，非共振调和、共振径向平方主步及SR15余尾。c=0恒等核；不量化任意物理初值。；**derived-checked；正文及独立敌对重构，全球优先性未核** |
| E377 | [GP-REG-DATA · 原pair/全域L核/两零集/真实误差/原RC域](canonical/gppa_regularized_stability.md#grs-data) ∧ [GP-REG-INVERSE-DATA · 实际hat零锚逆核门及独立εa窗](canonical/gppa_regularized_inverse_branch.md#gri-data) | conditional → [GP-REG-INVERSE · C220真实hat逆核管及合法min分支](canonical/gppa_regularized_inverse_branch.md#gri-proof) | 每条已存在合法轨道，hat与固定sε全点对逆门m及εa<σ给δ+Lδ/(mλε)+ρ(εa)；actual-only门只给RI6。无正点连续，存在/coverage独立，不授予非单射核。；**derived-checked；正文及独立敌对重构，全球优先性未核** |
| E378 | [GP-REG-INVERSE · C220真实hat逆核管及合法min分支](canonical/gppa_regularized_inverse_branch.md#gri-proof) ∧ [GP-REG-TUBE · C216合法残差域/jump-gauge距离管](canonical/gppa_regularized_stability.md#grs-tube) | limits → [GP-STRICT-SCOPE · 严格完整图比较保留删支导入边界](canonical/generalized_ppa_modulus.md#gpm-assets) | 同对象且两残差窗均合法时取min，逆核分支Id角为已读较早T3；C216降低August印式不等于全类/逐对象最佳或首创。；**derived-checked；正文及独立敌对重构，全球优先性未核** |
| E379 | [GP-AA-OBSTRUCTION · C218正常序列上的AA非calm障碍](canonical/gppa_almost_averaged_bridge.md#gab-obstruction) ∧ [GP-RESONANCE · C219临界整圈共振iff物理有限长](canonical/gppa_spiral_resonance.md#gsr-proof) ∧ [GP-PRIORITY-READ · 团队实读一级先行与已闭具体桥](novelty/2026_10_09/PRIORITY_FOLLOWUP.md#pf-evidence) | open → [GP-PRIORITY-OPEN · C217精确Claim优先性及未读源义务](novelty/2026_10_09/README.md#nov-obligations) | AA直接门与完整共振保留；C221已补标量势/显式KL导入，C222已补精确预算Lip充分实现。仍须核完整编译/锐配对/离散共振的公开先行与未读正文；现代可导性不是旧文已发表同式结论。；**open；精确先行/导入义务未闭** |

## 首创性接续与完整条件接口

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E380 | [GP-TAIL-DATA · 全部允许输出/共同b、τ/闭目标/局部coverage](canonical/gppa_tail_lyapunov_bridge.md#gtl-data) ∧ [GP-TAIL-SUM · 前验初值标量尾有限及严格留域预算](canonical/gppa_tail_lyapunov_bridge.md#gtl-data) | conditional → [GP-TAIL-LYAPUNOV · C221连续尾势/全部轨道留域和原目标尾](canonical/gppa_tail_lyapunov_bridge.md#gtl-potential) | 同一b/τ、E/Q/U/Z与初始r；初始scalar尾统一支配[0,r]给连续势，K严格预算先开coverage再保所有输出留域；原闭Z恢复核极限，不假定Q完备。；**derived-checked；TL1–24/SHLR1–21和全纤维归约独立重构，发表优先另核** |
| E381 | [GP-DATA · 同图coverage/零锚/反射窗/核真EB门](comparisons/2026_08_gppa_nfb/gppa_nonlinear_kernel_theorem.md#ngk-data) ∧ [GP-ENERGY · C≤qV/R≤M及独立严格能量预算](canonical/generalized_ppa_modulus.md#gpm-theorem) | conditional → [GP-TAIL-SUM · 前验初值标量尾有限及严格留域预算](canonical/gppa_tail_lyapunov_bridge.md#gtl-data) | 仅绑定同一C209 τ与b=B；R≤M、Cω≤qV、q<1使inverse cap不触发，B²≤Cω给标量尾≤√(qV(r))/(1−√q)，同严格能量预算给留域门；不从actual长度反推。；**derived-checked；TL1–24/SHLR1–21和全纤维归约独立重构，发表优先另核** |
| E382 | [GP-TAIL-LYAPUNOV · C221连续尾势/全部轨道留域和原目标尾](canonical/gppa_tail_lyapunov_bridge.md#gtl-potential) ∧ [GP-DATA · 同图coverage/零锚/反射窗/核真EB门](comparisons/2026_08_gppa_nfb/gppa_nonlinear_kernel_theorem.md#ngk-data) | conditional → [GP-CARISTI-CLOSURE · C221 all-pairs唯一连续核的完整域闭包接口](canonical/gppa_tail_lyapunov_bridge.md#gtl-caristi) | 同原核T和不变K；只用all-pairs RL的唯一小距离连续模延拓到clK，Caristi完整域门可接。延拓不认证Q外GPPA coverage；anchor-only不能接此边。；**derived-checked；TL1–24/SHLR1–21和全纤维归约独立重构，发表优先另核** |
| E383 | [GP-SF-KL-DATA · 完整双支SF/γ≥ν/(2ν−1)/全signed collar](canonical/gppa_tail_lyapunov_bridge.md#gtl-sf-kl) | conditional → [GP-SF-KL · C221同原坐标完整SF的合法ABS/KL导入](canonical/gppa_tail_lyapunov_bridge.md#gtl-sf-kl) | 保完整双支、原Euclidean坐标、全部ξ与signed normal collar，γ≥ν/(2ν−1)、β∈[1+γ/ν,2γ]含等号；显示f/H1/H2、独立H3有界性与KL全门合法后调用ABS。；**derived-checked；TL1–24/SHLR1–21和全纤维归约独立重构，发表优先另核** |
| E384 | [GP-SF-C1-DATA · 完整SF低γ/全部ξ/正collar固定H1H2](canonical/gppa_tail_lyapunov_bridge.md#gtl-sf-c1-obstruction) | conditional → [GP-SF-C1-NOGO · C221低sector的全C¹目标严格障碍](canonical/gppa_tail_lyapunov_bridge.md#gtl-sf-c1-obstruction) | γ<ν/(2ν−1)；所有正输入/全部ξ使输出梯度受限，connected零线常值+正常积分与显式轨道/H1矛盾。只排C¹固定H1/H2，非lsc或其它metric/坐标/有界切向域。；**derived-checked；TL1–24/SHLR1–21和全纤维归约独立重构，发表优先另核** |
| E385 | [SHLR-DATA · Hilbert紧K及同λ/γ/η/平方距离混合](canonical/sharp_holder_lipschitz_realization.md#shlr-object) | sufficient → [SHLR-LIP-REALIZATION · C222精确最小Hölder预算/全域单值Lip实现](canonical/sharp_holder_lipschitz_realization.md#shlr-object) | 非空compactK⊂任意实Hilbert，同λ>0、0<γ,η<1；平方距离/方差余量精确达到D^(1−γ)含边界，G全域反演给单值LipF及+(Id−P_Q)/λ逼近，D0单列。RL graph-max非maximal-monotone，不给无限维必要性。；**derived-checked；TL1–24/SHLR1–21和全纤维归约独立重构，发表优先另核** |
| E386 | [GP-SF-KL · C221同原坐标完整SF的合法ABS/KL导入](canonical/gppa_tail_lyapunov_bridge.md#gtl-sf-kl) ∧ [GP-AA-OBSTRUCTION · C218正常序列上的AA非calm障碍](canonical/gppa_almost_averaged_bridge.md#gab-obstruction) | limits → [GP-STRICT-SCOPE · 严格完整图比较保留删支导入边界](canonical/generalized_ppa_modulus.md#gpm-assets) | 取相同完整SF且共同γ上sector；实际noncalm排AA与合法ABS并存。完整图表示障碍不能成为所有旧目标/下降理论非导入性的证据。；**derived-checked；TL1–24/SHLR1–21和全纤维归约独立重构，发表优先另核** |
| E387 | [GP-TAIL-LYAPUNOV · C221连续尾势/全部轨道留域和原目标尾](canonical/gppa_tail_lyapunov_bridge.md#gtl-potential) ∧ [SHLR-LIP-REALIZATION · C222精确最小Hölder预算/全域单值Lip实现](canonical/sharp_holder_lipschitz_realization.md#shlr-object) ∧ [GP-PRIORITY-READ · 团队实读一级先行与已闭具体桥](novelty/2026_10_09/PRIORITY_FOLLOWUP.md#pf-evidence) | open → [GP-PRIORITY-OPEN · C217精确Claim优先性及未读源义务](novelty/2026_10_09/README.md#nov-obligations) | 已闭势桥与精确构造收窄候选，不证明旧文已发表同式结果；完整编译/配对预算/离散共振和公开优先仍逐版本核验，访问失败不认证全球第一。；**open；精确发表优先未闭** |
| E388 | [GP-EXT-EB-WITNESS · F63合法极大扩张改变原目标/真残差](../FAILED_ROUTES.md#f63) | refutes → [GP-EXT-EB-ASSERT · 错误：任意极大扩张自动保原Z真EB](../FAILED_ROUTES.md#f63) | F63原图{(0,0),(1,1)}及Z{0}的EB，被包含它的M=∂h在1新增零值破坏；只反驳自动转移，不否定保selected原F残差的GPPA经典桥。；**derived-checked；TL1–24/SHLR1–21和全纤维归约独立重构，发表优先另核** |
| E389 | [GP-ASM-DATA · 源完整ASM/非空零集/Q coverage](comparisons/2026_08_gppa_nfb/gppa_nonlinear_kernel_theorem.md#ngk-source-inclusion) | conditional → [GP-SOURCE-CLASSIC · 全纤维ASM核轨道精确导入经典强单调PPA](novelty/2026_10_09/gppa_source_priority_followup.md#source-classic) | 同完整union A、全图ε-ASM、非空原零集与Q coverage；A−εId作极大扩张再加εId，J_M\|Q=J_A保每条核轨道，经典q=(1+λε)^−1。物理距离另回原selected F值，不假定v可逆/扩张后物理EB。；**derived-checked；TL1–24/SHLR1–21和全纤维归约独立重构，发表优先另核** |

## 随机律必要性边界

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E390 | [FPF-DATA · 三点紧可数块与独立二状态刷新](topics/random_markov/fixed_point_free_no_power.md#fpf-theorem) | implies → [FPF-NOPOWER · C223无共同固定点/exact-zero/统一相对几何尾仍无正幂](topics/random_markov/fixed_point_free_no_power.md#fpf-theorem) | 固定FP2–FP6完整四映射，删除C143中点后位移标签单射；α=1/2,ε=45/64在全部状态对成立，原输入OT残差exact-zero，C=√2L²(1+L²),r=√(7/8)对全部初律和k≥0成立；同一barπ全部q/K/a违界。；**C223-v1 FP1–FP21自足证明，两路独立接收及有限有理复算；derived-checked** |
| E391 | [FPF-NOPOWER · C223无共同固定点/exact-zero/统一相对几何尾仍无正幂](topics/random_markov/fixed_point_free_no_power.md#fpf-theorem) | refutes → [FPF-POWER-NECESSITY · 错误：无共同固定点加精确零集与统一几何尾必有局部正幂EB](topics/random_markov/fixed_point_free_no_power.md#fpf-no-power) | 无共同固定点且原同步输入最优残差零集恰为全部不变律；统一相对R-linear law convergence不能推出每个不变律附近某个正幂EB。仅反驳此精确版本，不反驳一般gauge，不加入源3(c)兼容EB。；**C223-v1同一锚点见证序列；derived-checked** |

## 稀疏恢复自动结构

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E392 | [SPARSE-DATA · 真实least-squares l1−lp、A无零列及非零局部极小](topics/sparse_recovery/automatic_regularity.md#sr-object) | implies → [SPARSE-AUTO · C224 automatic strict comp/active PD，1<p≤3/2](topics/sparse_recovery/automatic_regularity.md#sr-object) | 1<p≤3/2；每个非零局部min，无RIP/泛性；strict inactive、active Hessian PD、support列独立；c=Aᵀb和无零列为真前件。；**C224自足Pearson+端点六阶证明，derived-checked；优先未核** |
| E393 | [SPARSE-AUTO · C224 automatic strict comp/active PD，1<p≤3/2](topics/sparse_recovery/automatic_regularity.md#sr-object) | implies → [SPARSE-CERT · C226显式正窗口与共同正步长区间](topics/sparse_recovery/automatic_regularity.md#sr-full-resolvent) | 固定数据/极小点；欧氏球rho由显示L_H、active最小坐标及inactive gap保守预算计算；共同lambda_min>0与lambda_max M<rho/2，r<min(rho/4,lambda_min delta/2)。；**C226 explicit预算独立受检，derived-checked** |

## 稀疏恢复完整近端

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E394 | [SPARSE-DATA · 真实least-squares l1−lp、A无零列及非零局部极小](topics/sparse_recovery/automatic_regularity.md#sr-object) ∧ [SPARSE-CERT · C226显式正窗口与共同正步长区间](topics/sparse_recovery/automatic_regularity.md#sr-full-resolvent) | conditional → [SPARSE-FULL-PPA · 完整J coverage/排他/identification/变步局部线性率](topics/sparse_recovery/automatic_regularity.md#sr-uniform-steps) | 完整limiting subdiff包含原点；globally bounded penalty subgradient先拉所有输出入窗，再排全部inactive输出，active单调唯一；prox独立存在补coverage，任意共同区间步长及B_r初值。；**C226全部量词受检，derived-checked** |

## 稀疏恢复锐阈值

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E395 | [SPARSE-SHARP-DATA · 3/2<p<2的二维Gram族及径向消元K>0](topics/sparse_recovery/automatic_regularity.md#sr-sharpness) | implies → [SPARSE-SHARP · C225-v1: 3/2<p<2的退化严格极小及q>1/3排除](topics/sparse_recovery/automatic_regularity.md#sr-sharpness) | 每个3/2<p<2有可逆二维A、显示alpha/beta/c，径向消元K>0，全空间strictmin且singular activeH；隔离stationarity后排任何q>1/3。指定p7/4 matching1/3与真实慢尾另由C227闭合，不将其量词扩到此全族。；**C225构造和混合消元独立受检，derived-checked** |
| E400 | [SPARSE-SHARP-ALL-DATA · C225-v2全部有限p>3/2二维正Gram族及alpha>alpha0](topics/sparse_recovery/automatic_regularity.md#sr-sharpness-all-p) | implies → [SPARSE-SHARP-ALL · C225-v2全部有限p>3/2退化strictmin/孤立驻点/q>1/3排除](topics/sparse_recovery/automatic_regularity.md#sr-sharpness-all-p) | 对每个实数3/2<p<infinity，正支撑解析性和同一径向IFT给strict fullspace min，activeH谱{alpha,0}；alpha0=3R(p−1)/(2(2p−3)(p+1))，alpha>alpha0。隔离stationarity后排q>1/3。只扩大C225-v1存在量词；不扩大C226常数或C227实际动力学，不含p=infinity。；**C225-v2两组独立重建、边界攻击及精确有限复算，derived-checked；发表优先未核** |

## 稀疏恢复范围分离

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E396 | [SPARSE-DATA · 真实least-squares l1−lp、A无零列及非零局部极小](topics/sparse_recovery/automatic_regularity.md#sr-object) | implies → [SPARSE-WIDE · C228 strict comp1<p<2与support rank全部有限p>1](topics/sparse_recovery/automatic_regularity.md#sr-wide-ranges) | 每个非零局部min；strict comp仅1<p<2；support rank全部有限p>1。只需二阶PSD和least-squares径向排除，不用active-PD。；**C228-v1独立重构，derived-checked；2015 p2 support有先行** |

## 稀疏恢复完整退化动力学

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E397 | [SPARSE-QUARTIC-DATA · 指定p7/4真实least-squares与B/U窗口](topics/sparse_recovery/sharp_instance_dynamics.md#sd-theorem) | implies → [SPARSE-QUARTIC-EB · C227强真EB锐1/3与全零集局部距离](topics/sparse_recovery/sharp_instance_dynamics.md#sd-star-eb) | 完整limiting F；全B的Cauchy证书及star≥R(h²+t⁴)/64给强EB常数(512/R)^(1/3)；临界曲线反向见证排q>1/3；U到全zerF距离等于到xbar。；**C227-v1两路独立接收，derived-checked** |
| E398 | [SPARSE-QUARTIC-DATA · 指定p7/4真实least-squares与B/U窗口](topics/sparse_recovery/sharp_instance_dynamics.md#sd-theorem) ∧ [SPARSE-QUARTIC-EB · C227强真EB锐1/3与全零集局部距离](topics/sparse_recovery/sharp_instance_dynamics.md#sd-star-eb) | conditional → [SPARSE-QUARTIC-PROX · C227完整J=globalprox、lambda≤1/128及闭球留域](topics/sparse_recovery/sharp_instance_dynamics.md#sd-complete-prox) | 全部0<lambda≤1/128及闭球U输入。全域subgradient bound排全部远输出；local prox Hessian正定给唯一；globalprox独立存在补coverage与等式；star恒等式留同U。；**C227-v1全纤维与留域已核，derived-checked** |
| E399 | [SPARSE-QUARTIC-PROX · C227完整J=globalprox、lambda≤1/128及闭球留域](topics/sparse_recovery/sharp_instance_dynamics.md#sd-complete-prox) ∧ [SPARSE-QUARTIC-EB · C227强真EB锐1/3与全零集局部距离](topics/sparse_recovery/sharp_instance_dynamics.md#sd-star-eb) | conditional → [SPARSE-QUARTIC-TAIL · C227真实非轴k^−1/2精确常数、径向轴几何](topics/sparse_recovery/sharp_instance_dynamics.md#sd-actual-tail) | 固定0<lambda≤1/128，任意U初值；真实二维方程h/t²非循环跟随→非轴sqrt(k)\|\|xk−xbar\|\|→16/sqrt(13lambdaR)；t0=0精确几何。无曲线不变假设，不扩大到全部上侧模型/变量步。；**C227-v1实际轨道解析证明及两路审查，derived-checked** |

## 稀疏恢复上侧指数范围

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E401 | [SPARSE-SEXTIC-DATA · 固定p3 equality Gram族、全域原Phi/F](topics/sparse_recovery/sextic_boundary.md#sx-data) | implies → [SPARSE-SEXTIC-EB · C229六次strictmin/孤立驻点/锐strong真EB1/5](topics/sparse_recovery/sextic_boundary.md#sx-proof) | 只固定p3、eta1、Q=R/8[[5,-3],[-3,5]]及真实least-squares兼容c；alpha=alpha0。radial IFT给g=-2t²-2t⁴+O(t⁶)和正Rt⁶/3；全二维真EB1/5，任意q>1/5失败，缩球后距离全zerF相等。局部存在常数，无完整PPA声明。；**C229-v1两组独立重构与转录接收，derived-checked** |

## 稀疏恢复经典KL对照

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E402 | [SPARSE-QUARTIC-DATA · 指定p7/4真实least-squares与B/U窗口](topics/sparse_recovery/sharp_instance_dynamics.md#sd-theorem) ∧ [SPARSE-QUARTIC-PROX · C227完整J=globalprox、lambda≤1/128及闭球留域](topics/sparse_recovery/sharp_instance_dynamics.md#sd-complete-prox) | conditional → [SPARSE-QUARTIC-KL · C230锐KL3/4及经典能量/点距阶上界](topics/sparse_recovery/sharp_instance_dynamics.md#sd-kl) | 固定C227原模型：radial analytic splitting→局部微分同胚，缩小邻域N给锐KL3/4；N常数不覆盖整个B。任意固定0<lambda≤1/128、U初值的完整globalprox已留域并收敛，最终进入N，真实下降+barrier给e=O(k^-2)、point=O(k^-1/2)。仅阶上界，不推出精确非轴常数或轴慢尾。；**C230-v1自足normal form/实际下降/标量比较独立受检，derived-checked** |

## 完成的拓扑代价与切向新机制

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E403 | [TCB-DATA · 光滑整管吸引与Holder完成合同](canonical/topological_completion_balance.md#tcb-contract) | implies → [TCB-BAL · C231 全局总指数与局部Euler缺额](canonical/topological_completion_balance.md#tcb-balance) | 全部TC1–TC3；经典compact ENR指数与显式换空间；局部χ(M)，总1，管外缺额1−χ；不以普通回缩导出同调等价。；**derived-checked** |
| E404 | [TCB-SPHERE · 完整球面吸引与原点补偿实例](canonical/topological_completion_balance.md#tcb-sphere) | sharpness → [TCB-BAL · C231 全局总指数与局部Euler缺额](canonical/topological_completion_balance.md#tcb-balance) | 仅显示球面族：完整单值全域F，球面管q3真EB，恰一孤立原点补偿；不声称Holder常数最优或任意拓扑只需一个点。；**derived-checked** |
| E405 | [TCB-BAL · C231 全局总指数与局部Euler缺额](canonical/topological_completion_balance.md#tcb-balance) | open → [TCB-GAP · 非单点原常数保零完成与定量最小预算仍开放](canonical/topological_completion_balance.md#tcb-frontier) | C231本身仅给χ1必要；C233已闭连通W的有限新常数分支，原L精确保零/最小预算仍开放，不将新常数存在当同常数。；**open** |
| E406 | [TA-OBJECT · 完整普通PPA的切向有向面积模型](canonical/tangential_area_seed.md#ta-object) | conditional → [TA-AREA · C232 切向面积点长度分类候选](canonical/tangential_area_seed.md#ta-area) | 固定p>0、实ω、非零正负r0与所有切向初值；显示Abel余项给拟分类，尚缺未参与构造的独立接收；旧严格兼容不在前件。；**candidate** |
| E407 | [TA-AREA · C232 切向面积点长度分类候选](canonical/tangential_area_seed.md#ta-area) | open → [TA-GAP · 原生算子交换子与余项判据](canonical/tangential_area_seed.md#ta-frontier) | 从原生完整算子有限周期展开认证首个交换子和可控余项，需额外留域/扰动合同；编码例不授一般框架。；**open** |
| E408 | [TCB-DATA · 光滑整管吸引与Holder完成合同](canonical/topological_completion_balance.md#tcb-contract) ∧ [TCB-BAL · C231 全局总指数与局部Euler缺额](canonical/topological_completion_balance.md#tcb-balance) | conditional → [TCB-SUFF · C233 连通管外有限新常数的Euler充分性](canonical/zero_preserving_completion.md#zpc-sufficiency) | 同一整管、n≥2、W连通且χ1；Hopf度零延拓及Holder collar提升，存在某个有限新Lhat，Chat可紧支撑，不保原L。；**derived-checked** |
| E409 | [TCB-SUFF · C233 连通管外有限新常数的Euler充分性](canonical/zero_preserving_completion.md#zpc-sufficiency) | conditional → [TCB-RP2 · C234 RP²保整管/保零集与锐三次完整真EB](canonical/zero_preserving_completion.md#zpc-rp2) | 仅Sym_0(3)的Veronese RP²、ρ1/8、三次法向T；谱投影与所有域外前像下界另证，完整真EBq3匹配锐；不赋全域EB。；**derived-checked** |
| E410 | [TCB-DATA · 光滑整管吸引与Holder完成合同](canonical/topological_completion_balance.md#tcb-contract) | conditional → [TCB-GLOBAL · C235 全域距离趋近经真回缩强迫可缩](canonical/zero_preserving_completion.md#zpc-global) | 另加全域连续T保整个T0且全部x距离趋零；紧球有限进入给ΠT^N真回缩，M可缩；不需点收敛、Lip或单射。；**derived-checked** |
| E411 | [TCB-RP2 · C234 RP²保整管/保零集与锐三次完整真EB](canonical/zero_preserving_completion.md#zpc-rp2) ∧ [TCB-GLOBAL · C235 全域距离趋近经真回缩强迫可缩](canonical/zero_preserving_completion.md#zpc-global) | implies → [TCB-OUTER · RP²保零完成被迫留下无固定点管外紧不变动力](canonical/zero_preserving_completion.md#zpc-global) | RP²不可缩；任一保零有限次线性全域完成使全部轨道有界，却不可全部入管；ω极限紧不变且无固定点，与闭管正距离，不推周期。；**derived-checked** |
| E412 | [TCB-SUFF · C233 连通管外有限新常数的Euler充分性](canonical/zero_preserving_completion.md#zpc-sufficiency) | limits → [TCB-GAP · 非单点原常数保零完成与定量最小预算仍开放](canonical/topological_completion_balance.md#tcb-frontier) | C233关闭连通管外/新常数存在；C236另闭逐分量拓扑及锐新增数量，C237另闭单点原预算；非单点原L、最小定量预算与计算余量仍未闭。；**derived-checked** |
| E413 | [TCB-DATA · 光滑整管吸引与Holder完成合同](canonical/topological_completion_balance.md#tcb-contract) | conditional → [SCC-DATA · 整管固定数据与管外逐分量次数缺额](canonical/sharp_completion_cost.md#scc-data) | 增加n≥2；不要求管外连通。足够大球扣管逐分量按诱导边界定向给δ_j，总和1−χ(M)，外球增大不改缺额。；**derived-checked** |
| E414 | [SCC-DATA · 整管固定数据与管外逐分量次数缺额](canonical/sharp_completion_cost.md#scc-data) | implies → [SCC-COST · C236 一般及非退化新增零点的可达到锐数量](canonical/sharp_completion_cost.md#scc-sharp) | 保同一整个C0、γ和完整J，允许有限新常数：最少一般新增点为非零δ_j分量数，非退化最少Σ\|δ_j\|；指定点位置可达到，Chat紧支撑。不能当原常数预算定理。；**derived-checked** |
| E415 | [SCC-COST · C236 一般及非退化新增零点的可达到锐数量](canonical/sharp_completion_cost.md#scc-sharp) | conditional → [TCB-SUFF · C233 连通管外有限新常数的Euler充分性](canonical/zero_preserving_completion.md#zpc-sufficiency) | 另取W连通、χ1，则δ唯一为0，无新增零点的有限新常数完成存在；这是C233充分性的更广构造，不赋全域收敛。；**derived-checked** |
| E416 | [TCB-DATA · 光滑整管吸引与Holder完成合同](canonical/topological_completion_balance.md#tcb-contract) | conditional → [SCC-SINGLETON · C237 单点球管精确最小常数及全域径向收敛](canonical/sharp_completion_cost.md#scc-singleton) | 只取M={m}及闭球N：Chat=C0∘P_N，半范数双向等式使L*=L0并达到，径向q=max(θ,1/2)全域点收敛。正文另独立推广任意实Hilbert；不将非凸管当闭凸球。；**derived-checked** |
| E417 | [SCC-COST · C236 一般及非退化新增零点的可达到锐数量](canonical/sharp_completion_cost.md#scc-sharp) | limits → [TCB-GAP · 非单点原常数保零完成与定量最小预算仍开放](canonical/topological_completion_balance.md#tcb-frontier) | 关闭不连通管外逐分量拓扑判别和锐补偿数量；允许新常数不关闭非单点原常数/最优预算/可计算余量。；**derived-checked** |
| E418 | [SCC-SINGLETON · C237 单点球管精确最小常数及全域径向收敛](canonical/sharp_completion_cost.md#scc-singleton) | limits → [TCB-GAP · 非单点原常数保零完成与定量最小预算仍开放](canonical/topological_completion_balance.md#tcb-frontier) | 原常数分支在单点严格球管已闭，包括零半范数；非单点χ1、RP²同一整管的最小预算与达到性继续开放。；**derived-checked** |
| E419 | [HE-SNOW · Hilbert γ 雪花的条件负定核](canonical/holder_extension.md#he-snowflake) ∧ [HE-EXT · 同常数 Hölder 扩张与固定参数图完成](canonical/holder_extension.md#he-extension) | conditional → [CBG-LENS · C238 严格雪花插值纤维内球与有限点严格兼容](canonical/completion_budget_gate.md#cbg-lens) | 任意Hilbert紧锚、0<γ<1、L>0及全点对预算；雪花凸包严格间隙给插值内球，有限点可严格赋值且避零；不授全域无零。；**derived-checked** |
| E420 | [TCB-RP2 · C234 RP²保整管/保零集与锐三次完整真EB](canonical/zero_preserving_completion.md#zpc-rp2) | conditional → [CBG-SYM · C239 RP²符号对称与单矩阵协变模板障碍](canonical/completion_budget_gate.md#cbg-symmetry) | 同一RP²整个ρ1/8三次管，若完成K符号共轭等变，则二维固定平面三局部+1与总次数1迫使外部E内−2。排单实对称矩阵协变模板，不排SO3有向向量，不声称H指数−2。；**derived-checked** |
| E421 | [TCB-DATA · 光滑整管吸引与Holder完成合同](canonical/topological_completion_balance.md#tcb-contract) ∧ [HE-EXT · 同常数 Hölder 扩张与固定参数图完成](canonical/holder_extension.md#he-extension) ∧ [CBG-LENS · C238 严格雪花插值纤维内球与有限点严格兼容](canonical/completion_budget_gate.md#cbg-lens) | conditional → [CBG-CERT · C240 给定预算保零完成的健壮有限证书等价](canonical/completion_budget_gate.md#cbg-certificate) | 有限维n≥2，L>0且原整个C0半范数≤L；固定m/R/s及真实紧域覆盖，保零完成iff同L点对与h+Lhγ位移门；C238凸混严格化支持2Lδγ缓冲的有限原锚证书。；**derived-checked** |
| E422 | [CBG-LENS · C238 严格雪花插值纤维内球与有限点严格兼容](canonical/completion_budget_gate.md#cbg-lens) | limits → [TCB-GAP · 非单点原常数保零完成与定量最小预算仍开放](canonical/topological_completion_balance.md#tcb-frontier) | 排除普通有限管外点集强迫零点的反例路线；新点对兼容及统一位移余量仍是全域预算门，不证明非单点同预算充分性。；**derived-checked** |
| E423 | [CBG-SYM · C239 RP²符号对称与单矩阵协变模板障碍](canonical/completion_budget_gate.md#cbg-symmetry) | limits → [TCB-GAP · 非单点原常数保零完成与定量最小预算仍开放](canonical/topological_completion_balance.md#tcb-frontier) | RP²显式完成须避免K等变及单矩阵同时共轭协变模板；对称破缺仅必要门，不关闭原预算。；**derived-checked** |
| E424 | [CBG-CERT · C240 给定预算保零完成的健壮有限证书等价](canonical/completion_budget_gate.md#cbg-certificate) | limits → [TCB-GAP · 非单点原常数保零完成与定量最小预算仍开放](canonical/topological_completion_balance.md#tcb-frontier) | 将给定预算保零存在性化为真实覆盖与健壮有限证书；L*=L0、端点达到与严格gap仍分开开放，覆盖/求值/非凸求解算法尚未实现。；**derived-checked** |

## 局部 RLEB–PPA

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E425 | [TRS-DATA · C02-v3 同一允许关系的真残差与最近零锚合取](canonical/true_residual_selection_rleb.md#trs-object) | conditional → [TRS-FINITE · C02-v3 全部允许选择有限长度与局部收敛](canonical/true_residual_selection_rleb.md#trs-theorem) | 同一F/S/λ/允许关系；全部U_R coverage、每输出最近锚、完整真EB评价窗、全部尺度严格兼容，再加每个初值的严格长度预算；有限前缀先保留域再续步。；**derived-checked** |
| E426 | [TRS-GAP · 完整定义域和高阶真EB仍缺近端输入覆盖](canonical/true_residual_selection_rleb.md#trs-coverage-gap) | limits → [TRS-DATA · C02-v3 同一允许关系的真残差与最近零锚合取](canonical/true_residual_selection_rleb.md#trs-object) | 全定义域闭图、完整全对半Hölder与三次真EB不供应TRS-DATA中的输入coverage；本反例不满足覆盖前件，故不反驳定理。；**derived-checked** |
| E427 | [HRL-OBJECT · C241 秩亏Hamilton完整输入管对象](canonical/rank_deficient_hamilton_rleb.md#hrl-object) | implies → [HRL-CERT · C241 全域J与同管全对RL真EB及完整收敛](canonical/rank_deficient_hamilton_rleb.md#hrl-proof) | 固定λ1/阻尼99/R10^-6的完整输入图像；凸最小化供应全域唯一J，有限差分核全部点对，真残差窗与κ1/4逐点兼容，U=X严格预算自动。；**derived-checked** |
| E428 | [HRL-OBJECT · C241 秩亏Hamilton完整输入管对象](canonical/rank_deficient_hamilton_rleb.md#hrl-object) | implies → [HRL-SHARP · C241 锐几何指数与精确自由轴轨道的区别](canonical/rank_deficient_hamilton_rleb.md#hrl-sharpness) | 同一输入管两条显式图序列分别排除RL指数>1/2与真EB幂>2；自由轴完整轨道另给距离1/100和尾1/10，不能将两种最优指数相乘为所有轨道锐率。；**derived-checked** |
| E429 | [HRL-CERT · C241 全域J与同管全对RL真EB及完整收敛](canonical/rank_deficient_hamilton_rleb.md#hrl-proof) | implies → [TRS-DATA · C02-v3 同一允许关系的真残差与最近零锚合取](canonical/true_residual_selection_rleb.md#trs-object) | C241完整J在同一U_R含所有合法输出、所有最近零锚，参数L1/2/γ1/2/ψ3t²/κ1/4/bart1满足TRS合取；实际输出与完整真残差对象相同。；**derived-checked** |
| E430 | [TRI-OBJECT · C242 完整三角近端系统与真残差](canonical/triangular_rleb.md#tri-object) | implies → [TRI-CERT · C242 同窗锚定证书与完整覆盖](canonical/triangular_rleb.md#tri-certificate) | C242固定λ1完整F、U全空间、R1/16、锚定L√2、γ1/2、ψt²、κ3/4；同一完整输入/输出、真残差窗与覆盖解析核验。；**derived-checked** |
| E431 | [TRI-CERT · C242 同窗锚定证书与完整覆盖](canonical/triangular_rleb.md#tri-certificate) | implies → [TRS-DATA · C02-v3 同一允许关系的真残差与最近零锚合取](canonical/true_residual_selection_rleb.md#trs-object) | C242证书逐前件实例化C02-v3同一完整关系及S；全对较大常数不替代锚定L，非紧零线不供全尺度拓扑条件。；**derived-checked** |
| E432 | [TRI-OBJECT · C242 完整三角近端系统与真残差](canonical/triangular_rleb.md#tri-object) | implies → [TRI-SHARP · C242 零线锐指数与全部显式轨道](canonical/triangular_rleb.md#tri-sharp) | 零线任一点邻域排除γ>1/2与EB幂>2；完整显式递推另证所有初值极限、总长上界、非驻定点尾渐近1/√2与法向1/2。；**derived-checked** |

## 广义近端算法

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E433 | [TRS-FINITE · C02-v3 全部允许选择有限长度与局部收敛](canonical/true_residual_selection_rleb.md#trs-theorem) ∧ [SPD-DATA · C243 固定正定核及全部M前件](canonical/rleb_kernel_topology_interfaces.md#rkt-spd) | conditional → [SPD-CONV · C243 完整Q桥与M有限长度及物理点结论](canonical/rleb_kernel_topology_interfaces.md#rkt-spd) | C243在G(z)=Q⁻¹F(Q⁻¹z)的Euclidean坐标中实例化C02-v3全部前件：M内积、反射范数、真双残差、覆盖、同窗兼容和严格预算重新认证；Q映全部允许输出并回代，不由原Id证书自动推出。；**derived-checked** |

## 全局完成与拓扑

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E434 | [TRS-DATA · C02-v3 同一允许关系的真残差与最近零锚合取](canonical/true_residual_selection_rleb.md#trs-object) ∧ [RLEB-EULER-DATA · C244 全域完整T与紧光滑完整零集](canonical/rleb_kernel_topology_interfaces.md#rkt-euler) | conditional → [TCB-DATA · 光滑整管吸引与Holder完成合同](canonical/topological_completion_balance.md#tcb-contract) | C244要求同一完整T、完整紧C²无边界S、全域单值及全尺度γ*<1有限反射界；C02-v3同S局部B1–B4通过一步估计给整个小投影管严格距离收缩，实例化C231合同。；**derived-checked** |
| E435 | [TCB-BAL · C231 全局总指数与局部Euler缺额](canonical/topological_completion_balance.md#tcb-balance) ∧ [RLEB-EULER-DATA · C244 全域完整T与紧光滑完整零集](canonical/rleb_kernel_topology_interfaces.md#rkt-euler) | conditional → [RLEB-EULER · C244 局部RLEB供给整管与Euler必要性](canonical/rleb_kernel_topology_interfaces.md#rkt-euler) | 由前边得到严格整管；C231局部指数χ(S)和全局总指数1，且无管外完整零点，故χ(S)=1。固定SPD只有全部新核条件重核并Q转换后适用。；**derived-checked** |
| E436 | [TCB-GLOBAL · C235 全域距离趋近经真回缩强迫可缩](canonical/zero_preserving_completion.md#zpc-global) ∧ [RLEB-EULER · C244 局部RLEB供给整管与Euler必要性](canonical/rleb_kernel_topology_interfaces.md#rkt-euler) | conditional → [RLEB-SINGLE · C244 额外全初值吸引强迫单点](canonical/rleb_kernel_topology_interfaces.md#rkt-euler) | C244另加对每个全空间初值到同一S距离趋零；已有前向不变投影管和T\|S=Id使有限覆盖给共同入管时刻，ΠT^m为真回缩，闭流形顶同调排除正维。；**derived-checked** |
| E437 | [TCB-DATA · 光滑整管吸引与Holder完成合同](canonical/topological_completion_balance.md#tcb-contract) | conditional → [LOB-BRIDGE · C245 给定方向延拓后的 Lipschitz–Hölder 预算桥](canonical/lipschitz_obstruction_budget.md#lob-object) | 固定连通管外、整管 C0/D0 Lipschitz 和边界方向；若给定单位方向 Lipschitz 延拓 Ke、正幅度 Ka/A 与几何拼接常数 GW，则分片完成保整管保零并有显式 γ-Hölder 上界；不提供 Ke/GW 的最优或可计算值。；**derived-checked** |
| E438 | [LOB-BRIDGE · C245 给定方向延拓后的 Lipschitz–Hölder 预算桥](canonical/lipschitz_obstruction_budget.md#lob-object) | limits → [TCB-GAP · 非单点原常数保零完成与定量最小预算仍开放](canonical/topological_completion_balance.md#tcb-frontier) | 预算桥把拓扑方向延拓量化为有限上界，但不关闭 RP² 原预算 L*=L0、端点达到或严格gap；这些仍需真实方向/覆盖证书。；**derived-checked** |
| E467 | [LOB-BRIDGE · C245 给定方向延拓后的 Lipschitz–Hölder 预算桥](canonical/lipschitz_obstruction_budget.md#lob-object) | conditional → [SSC-BRIDGE · C258 有限单纯形球值方向证书](canonical/simplicial_sphere_budget_certificate.md#ssc-object) | 给定边界保持双 Lipschitz 参数化、顶层仿射三角剖分、球值顶点、公共半球余量、重心梯度与内在路径常数；归一化重心插值给 Ke≤CΦ GT QT/ηT，并要求精确边界迹或显式 collar。；**derived-checked** |
| E468 | [SSC-BRIDGE · C258 有限单纯形球值方向证书](canonical/simplicial_sphere_budget_certificate.md#ssc-object) | limits → [TCB-GAP · 非单点原常数保零完成与定量最小预算仍开放](canonical/topological_completion_balance.md#tcb-frontier) | C258 只把 Ke 降为有限证书接口；RP² 实际参数化、剖分、半球余量和 collar 尚未给出，故不关闭 L*=L0 或端点达到。；**derived-checked** |

## 完整近端示例与核边界

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E439 | [FPR-OBJECT · C246 幂次动能自由粒子的完整对象](canonical/free_particle_rleb.md#fp-object) | implies → [FPR-CERT · C246 同一全对锚定常数与真残差整窗](canonical/free_particle_rleb.md#fp-certificate) | 固定λ1、R1/16、γ1/2、L1、真实psi=t²及κ1/2；完整输入/所有输出、全图Minty近对尺度、同一最近零锚、评价窗和整窗兼容逐项解析核验。；**derived-checked** |
| E440 | [FPR-OBJECT · C246 幂次动能自由粒子的完整对象](canonical/free_particle_rleb.md#fp-object) | implies → [FPR-ORBIT · C246 全部闭式轨道、极限及锐指数](canonical/free_particle_rleb.md#fp-orbit) | 独立代入完整闭式T并几何求和给全空间初值轨道、有限长度、极限和锐1/2/EB2；全域范围来自此直接推导，不从局部定理扩张。；**derived-checked** |
| E441 | [FPR-OBJECT · C246 幂次动能自由粒子的完整对象](canonical/free_particle_rleb.md#fp-object) | conditional → [FPR-METRIC · C247 固定SPD全部根与实际发散](canonical/free_particle_rleb.md#fp-metric) | 另固定任意SPD M及同一原F算法M(w−y)=F(y)，求全部二次根；正/零交叉项唯一收敛，负交叉项保覆盖和Fix=S但存在完整发散轨道；不含变化核。；**derived-checked** |
| E442 | [HRL-OBJECT · C241 秩亏Hamilton完整输入管对象](canonical/rank_deficient_hamilton_rleb.md#hrl-object) ∧ [TRS-FINITE · C02-v3 全部允许选择有限长度与局部收敛](canonical/true_residual_selection_rleb.md#trs-theorem) | conditional → [HRL-ANCHOR · C241-v2 同一原Hamilton的短锚定新窗](canonical/free_particle_rleb.md#fp-hamilton-salvage) | 同一C241原完整F另取R10^−3、锚定L1/4、psi3t²、κ1/16；P≤d²+d/100独立供应所有最近锚输出与真实EB，同窗及留域合取后给尾；不是新窗全对L1/4。；**derived-checked** |
| E443 | [OPT-WEAK-DATA · C248 临界弱凸box优化的完整对象](../发表成果整理/非Lipschitz近端例独立比较.md#engineered-optimization) | implies → [OPT-WEAK-CERT · C248 离零非Lipschitzprox的完整证书](../发表成果整理/非Lipschitz近端例独立比较.md#engineered-optimization) | 完整弱凸F=∂G−I的所有内点/端点/远输入由饱和逆式覆盖，R16、γ1/3、q4及统一常数兼容；真残差上界16而非端点15，非Lipschitz只在±16。；**derived-checked** |
| E444 | [FPR-CERT · C246 同一全对锚定常数与真残差整窗](canonical/free_particle_rleb.md#fp-certificate) ∧ [TRS-FINITE · C02-v3 全部允许选择有限长度与局部收敛](canonical/true_residual_selection_rleb.md#trs-theorem) | conditional → [FPR-ORBIT · C246 全部闭式轨道、极限及锐指数](canonical/free_particle_rleb.md#fp-orbit) | 仅认证管内完整PPA的主定理有限长、距离和尾上界；节点全空间精确公式与锐率仍另依赖前一条直接代数证明，不由这条局部边授予。；**derived-checked** |

## 物理 RLEB–GPPA 父理论

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E445 | [PRG-COMMON · C249 固定核同一物理对象与全部G1–G4](canonical/physical_rleb_gppa.md#prg-object) ∧ [PRG-DIRECT · C249 ψ(K(t)/λ)≤κt的整窗直接兼容](canonical/physical_rleb_gppa.md#prg-object) ∧ [PRG-BUDGET · C249 可和物理包络与严格初值预算](canonical/physical_rleb_gppa.md#prg-object) | implies → [PRG-CONV · C249 全部选择的物理有限长度与点收敛](canonical/physical_rleb_gppa.md#prg-object) | C249同一F/v/S/U和同窗κ/K/H；G1–G4全部允许输出、G5直接兼容、ΣHκ可和及严格物理预算合取，先逐输出残差窗再有限前缀留域。；**derived-checked** |
| E446 | [PRG-COMMON · C249 固定核同一物理对象与全部G1–G4](canonical/physical_rleb_gppa.md#prg-object) ∧ [PRG-ENERGY · C250 同锚下界、真残差下界与输出域标量能量门](canonical/physical_rleb_gppa.md#prg-energy) ∧ [PRG-BUDGET · C249 可和物理包络与严格初值预算](canonical/physical_rleb_gppa.md#prg-object) | conditional → [PRG-CONV · C249 全部选择的物理有限长度与点收敛](canonical/physical_rleb_gppa.md#prg-object) | C250在相同对象上替换直接门：同一G2锚的ρ下界、完整rF的g下界，q先限于[0,ψ(bart)]，整窗能量implication⇒q≤κt；长度预算保持。；**derived-checked** |
| E447 | [PRG-CONV · C249 全部选择的物理有限长度与点收敛](canonical/physical_rleb_gppa.md#prg-object) | conditional → [TRS-FINITE · C02-v3 全部允许选择有限长度与局部收敛](canonical/true_residual_selection_rleb.md#trs-theorem) | 仅令v=Id,a(t)=t,ω(t)=Lt^γ,h(t,s)=s时G1–G5与C02-v3B1–B4逐项相同，Θ两项级数；准确原预算/全部输出，没有额外假设。；**derived-checked** |
| E448 | [PRG-BREGMAN · C251 二次目标四次核完整物理对象及证书](canonical/physical_rleb_gppa.md#prg-bregman) | implies → [PRG-CUBIC · C251 任意初值总长与实际三次率](canonical/physical_rleb_gppa.md#prg-bregman) | C251完整方程t³=u³+λu对每个λ>0唯一，合法输出同号单调，望远镜总长\|t0\|与e+/e³=1/(λ+u²)给全初值结论；不由局部定理越域。；**derived-checked** |
| E449 | [PRG-BREGMAN · C251 二次目标四次核完整物理对象及证书](canonical/physical_rleb_gppa.md#prg-bregman) | sufficient → [PRG-COMMON · C249 固定核同一物理对象与全部G1–G4](canonical/physical_rleb_gppa.md#prg-object) | C251物理F=(t,0),v=(t³,s),S=zero-line，全部完整输出a=r³,ωId,ψId,合法边h=q^(1/3)，R²<λ,bart≥R³/λ，U全空间。；**derived-checked** |
| E450 | [PRG-BREGMAN · C251 二次目标四次核完整物理对象及证书](canonical/physical_rleb_gppa.md#prg-bregman) | sufficient → [PRG-DIRECT · C249 ψ(K(t)/λ)≤κt的整窗直接兼容](canonical/physical_rleb_gppa.md#prg-object) | 同一C251认证对象和R²<λ令κ=R²/λ，ψ(K(r)/λ)=r³/λ≤κr全部0<r≤R。；**derived-checked** |
| E451 | [PRG-BREGMAN · C251 二次目标四次核完整物理对象及证书](canonical/physical_rleb_gppa.md#prg-bregman) | sufficient → [PRG-BUDGET · C249 可和物理包络与严格初值预算](canonical/physical_rleb_gppa.md#prg-object) | 同一C251小窗κ中H=r、Θ=r/(1−κ)，全空间物理U补集距离∞使所有认证初值满足严格预算。；**derived-checked** |
| E452 | [PRG-LINEAR · C253 普通PPA线性真EB与完整能量条件](canonical/physical_rleb_gppa.md#prg-linear-energy) | implies → [PRG-LINEAR-CONV · C253 能量收缩及任意正单调步长](canonical/physical_rleb_gppa.md#prg-linear-energy) | C253的B1–B3,γ1,ψ=Kq、window、ρE<1和严格LE预算合取；用d+²+s²≤(1+L²)d²/2,d+≤Ks/λ；L1加极大单调覆盖/局部真EB恢复全部λ>0。；**derived-checked** |
| E453 | [PRG-COMMON · C249 固定核同一物理对象与全部G1–G4](canonical/physical_rleb_gppa.md#prg-object) ∧ [PRG-ENERGY · C250 同锚下界、真残差下界与输出域标量能量门](canonical/physical_rleb_gppa.md#prg-energy) ∧ [PRG-LINEAR · C253 普通PPA线性真EB与完整能量条件](canonical/physical_rleb_gppa.md#prg-linear-energy) | conditional → [PRG-LINEAR-CONV · C253 能量收缩及任意正单调步长](canonical/physical_rleb_gppa.md#prg-linear-energy) | C253是C250物理能量的Id实例：a=t,ωLt,h=s,ρq=q,gq=q/K，输出域相同，κ=ρE；相同LE严格预算由PRG-LINEAR给定。；**derived-checked** |
| E454 | [PRG-INDEX-DATA · C254 同一完整T与局部流形M的整管RLEB](canonical/rleb_kernel_topology_interfaces.md#rkt-local-index) | implies → [PRG-INDEX · C254 局部χ(M)及管外1−χ(M)指数](canonical/rleb_kernel_topology_interfaces.md#rkt-local-index) | C254完整T全域γ*<1反射界及同局部M的C02一步条件给整投影管收缩，T\|MId⇒同调恒等，经ENR交换得χ(M)，大球总指数1经可加得管外1−χ。；**derived-checked** |
| E455 | [PRG-INDEX · C254 局部χ(M)及管外1−χ(M)指数](canonical/rleb_kernel_topology_interfaces.md#rkt-local-index) ∧ [RLEB-EULER-DATA · C244 全域完整T与紧光滑完整零集](canonical/rleb_kernel_topology_interfaces.md#rkt-euler) | conditional → [RLEB-EULER · C244 局部RLEB供给整管与Euler必要性](canonical/rleb_kernel_topology_interfaces.md#rkt-euler) | 仅M是完整zerF且全部同一全局/局部数据时管外无零点⇒χ(M)=1，恢复C244-v1而不改变其全量词。；**derived-checked** |
| E456 | [PRG-CIRCLE · C252 C¹弱凸目标的完整近端圆与补偿点](canonical/physical_rleb_gppa.md#prg-circle) | sufficient → [PRG-INDEX-DATA · C254 同一完整T与局部流形M的整管RLEB](canonical/rleb_kernel_topology_interfaces.md#rkt-local-index) | C252明定弱凸目标F=∇f、λ1，完整T唯一，全尺度反射常数2、圆M小管R1/4且L0/ψId/κ1/2，全输入完整覆盖，原点位于管外。；**derived-checked** |

## 应用优势与完整多分支

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E457 | [PBG-OBJECT · C255完整退化perspective优化及核桥](canonical/perspective_bregman_gppa.md#pbg-object) ∧ [TRS-FINITE · C02-v3 全部允许选择有限长度与局部收敛](canonical/true_residual_selection_rleb.md#trs-theorem) | conditional → [PBG-PHYSICAL · C255物理长度、极限及锐prox1/2](canonical/perspective_bregman_gppa.md#pbg-sharp) | 核U、R1/128、λ4、γ1、L1、psi2s及κ1/2前件完整核验；严格预算2\|p0\|<1/16−\|q0\|与同窗逆核Holder合取，给物理长度/尾。1/2锐两点另来自PBG14–16自足证明。；**derived-checked** |
| E458 | [PBG-OBJECT · C255完整退化perspective优化及核桥](canonical/perspective_bregman_gppa.md#pbg-object) | implies → [PBG-OLD-ROUTE · C255经典零锚正面路线撤回强优势](canonical/perspective_bregman_gppa.md#pbg-comparison) | 同一完整核在认证窗内每个零锚firm代数给d+≤d/√5；接已证逆核，已有经典方法正面长度路径。不是LT全图Assumption2自动导入，不作强优势推荐。；**derived-checked** |
| E459 | [ACH-OBJECT · C256非凸幅值完整Clarke对象及全部纤维](canonical/amplitude_circle_hamilton.md#ach-object) | implies → [ACH-CERT · C256全分支曲率与同常数圆管](canonical/amplitude_circle_hamilton.md#ach-certificate) | 固定99阻尼、λ1、完整近端全部驻点及中心纤维；先全域coverage与远输出排除，再曲率P≤1024d²/169+8d/325，统一R10^−4、γ1/2、L2/5、真实psi3t²、κ1/4、整窗与严格预算。；**derived-checked** |
| E460 | [ACH-CERT · C256全分支曲率与同常数圆管](canonical/amplitude_circle_hamilton.md#ach-certificate) ∧ [TRS-FINITE · C02-v3 全部允许选择有限长度与局部收敛](canonical/true_residual_selection_rleb.md#trs-theorem) | conditional → [ACH-FINITE · C256全部选择有限长、锐指数与三输出](canonical/amplitude_circle_hamilton.md#ach-three) | 允许关系取完整J，每个U_R初值严格预算自动满足；给全部选择有限长/留域/圆极限。恰三输出穷尽与锐γ1/2、q2另由同一对象的显式构造，局部边不授予全域收敛。；**derived-checked** |
| E461 | [ACH-OBJECT · C256非凸幅值完整Clarke对象及全部纤维](canonical/amplitude_circle_hamilton.md#ach-object) ∧ [ACH-CERT · C256全分支曲率与同常数圆管](canonical/amplitude_circle_hamilton.md#ach-certificate) | implies → [ACH-COMPARISON · C256具体旧合同断点与能量替代](canonical/amplitude_circle_hamilton.md#ach-energy) | 同窗圆弦直接否定LT有限次单调必要式、固定矩阵weakMinty及原能量H1；同时新全分支曲率可重组能量收缩。不排任意KL/保真改写/所有旧理论，不认证公开优先。；**derived-checked** |
| E462 | [DAMP-OBJECT · C257全实阻尼族的完整对象与coverage](canonical/amplitude_circle_damping_threshold.md#damp-object) | conditional → [DAMP-CERT · C257每个正阻尼的显式同组证书](canonical/amplitude_circle_damping_threshold.md#damp-tuple) | Γ>0、A=1+Γ；全局半阶h先统一定位所有完整输出，保留两种δ界及曲率高阶项；D7/D11/D20完全显式半径和同组常数核coverage、真实EB分母、最近锚、整窗及严格预算。；**derived-checked** |
| E463 | [DAMP-CERT · C257每个正阻尼的显式同组证书](canonical/amplitude_circle_damping_threshold.md#damp-tuple) ∧ [TRS-FINITE · C02-v3 全部允许选择有限长度与局部收敛](canonical/true_residual_selection_rleb.md#trs-theorem) | conditional → [DAMP-FINITE · C257任意正阻尼全部选择圆管有限长度](canonical/amplitude_circle_damping_threshold.md#damp-tuple) | 同一Euclidean λ1完整J、U_R全部初值均满足预算；所有分支无限延拓、留管、有限长趋圆。允许任意κ∈(1/A,1)改参并重算同一半径配方，不授予固定半径锐达到。；**derived-checked** |
| E464 | [DAMP-OBJECT · C257全实阻尼族的完整对象与coverage](canonical/amplitude_circle_damping_threshold.md#damp-object) | conditional → [DAMP-SHARP · C257锐一步因子与临界配对1/(1+Γ)](canonical/amplitude_circle_damping_threshold.md#damp-sharp-distance) | 固定每个Γ>0，D7–18全输出界给缩管最坏距离商1/A、最优EB系数1和半阶锚2/√A，圆弦同组反向见证给锐性；D24真三输出仍持续，不由全对RL或唯一选择证明。；**derived-checked** |
| E465 | [DAMP-OBJECT · C257全实阻尼族的完整对象与coverage](canonical/amplitude_circle_damping_threshold.md#damp-object) | implies → [DAMP-BOUNDARY · C257圆零吸收锐门与完整中心周期](canonical/amplitude_circle_damping_threshold.md#damp-center) | 圆零输入完整吸收iffΓ>0；每个正Γ中心有整圈非零零输入输出，Γ≥−2有精确二周期，小负Γ有旋转轨道。1<A≤4中心出现Rcenter限制同一annulus全部输出留域，非最大全域盆域。；**derived-checked** |
| E466 | [PBG-OBJECT · C255完整退化perspective优化及核桥](canonical/perspective_bregman_gppa.md#pbg-object) ∧ [PRG-CONV · C249 全部选择的物理有限长度与点收敛](canonical/physical_rleb_gppa.md#prg-object) | conditional → [PBG-PHYSICAL-PARENT · C255同物理最近锚的直接父定理接口](canonical/perspective_bregman_gppa.md#pbg-physical-parent) | 物理U=R×(.75,1.25)、R10^−9、lambda4、a2r、omegaId、h3q^1/3、真实psiId、kappa1/2；完整输入及全部输出先验在逆模W，同物理最近锚保留−p0²/2第二分量。初值\|t0−1\|≤1/8给Theta(R)<39/2000<1/8严格留域。不恢复已撤回的优势推荐。；**derived-checked** |
| E469 | [ACH-OBJECT · C256非凸幅值完整Clarke对象及全部纤维](canonical/amplitude_circle_hamilton.md#ach-object) | implies → [ECA-ENERGY · C259完整经典机械能正面与推荐降格](canonical/amplitude_classical_energy.md#eca-fixed99) | C259同完整F/S/lambda1、Gamma99与原R1e-4；先原范数排全部远根，再scalarconvex/Bregman差得Eplus≤.01E与每个驻点选择有限长度，不借ACH5。；**derived-checked** |
| E470 | [DAMP-OBJECT · C257全实阻尼族的完整对象与coverage](canonical/amplitude_circle_damping_threshold.md#damp-object) | conditional → [ECA-ENERGY · C259完整经典机械能正面与推荐降格](canonical/amplitude_classical_energy.md#eca-fixed99) | C259仅每个Gamma>0：完整圆零吸收、全输出有界/closed graph与紧圆给统一定位，正cGamma动能差吸收在共同小energy窗给所有选择有限长度；不优化半径/率。；**derived-checked** |
| E471 | [OFR-OBJECT · C260完整正交反馈原图及真实测量目标](canonical/orthogonal_feedback_rleb.md#ofr-object) | implies → [OFR-ALL-FIBER · C260全域coverage、完整纤维与真inf](canonical/orthogonal_feedback_rleb.md#ofr-fibers) | C260 OF4完整正交球真残差投影、OF5全空间双向纤维；允许e0强制子问题只供应coverage，全部其他根/反馈保留。；**derived-checked** |
| E472 | [OFR-ALL-FIBER · C260全域coverage、完整纤维与真inf](canonical/orthogonal_feedback_rleb.md#ofr-fibers) | implies → [OFR-CERT · C260全部反馈的同组显式圆管证书](canonical/orthogonal_feedback_rleb.md#ofr-certificate) | 同一归一u,n≥2,反馈norm5,阻尼10,lambd1；全域rankone cubic bound与allK inverse/tangent-normal定位先认证全部输出，再同R1e-12,L1.5,psi1.1t²,kappa.75核同最近锚、真inf、整窗/strictbudget。；**derived-checked** |
| E473 | [OFR-CERT · C260全部反馈的同组显式圆管证书](canonical/orthogonal_feedback_rleb.md#ofr-certificate) ∧ [TRS-FINITE · C02-v3 全部允许选择有限长度与局部收敛](canonical/true_residual_selection_rleb.md#trs-theorem) | conditional → [OFR-CONV · C260每个完整政策有限长度与留域](canonical/orthogonal_feedback_rleb.md#ofr-certificate) | C260完整允许J，全U_R初值strictbudget自动成立；C02-v3/物理C249准确Id特例供应全部任意切换反馈/全部根无限续、留域、有限长趋phase。不供应全S吸收或全域收敛。；**derived-checked** |
| E474 | [OFR-OBJECT · C260完整正交反馈原图及真实测量目标](canonical/orthogonal_feedback_rleb.md#ofr-object) ∧ [OFR-CERT · C260全部反馈的同组显式圆管证书](canonical/orthogonal_feedback_rleb.md#ofr-certificate) | implies → [OFR-SHARP · C260锐距离与临界配对sqrt26/11](canonical/orthogonal_feedback_rleb.md#ofr-sharp) | OF18逆定义合法族与OF10-12全输出上界匹配sqrt26/11；锐锚2sqrt(sqrt26/11)、trueEB2渐近系数1及点态prox/锚指数1/2。未认证Hausdorff两点指数/最大全域盆。；**derived-checked** |
| E475 | [OFR-OBJECT · C260完整正交反馈原图及真实测量目标](canonical/orthogonal_feedback_rleb.md#ofr-object) ∧ [OFR-CERT · C260全部反馈的同组显式圆管证书](canonical/orthogonal_feedback_rleb.md#ofr-certificate) | sufficient → [SKO-H1H2 · C261-v1任意共同C1单状态H1/H2障碍](canonical/smooth_kl_full_relation_obstruction.md#sko-theorem) | C261-v1仅用phase上F(c,p)=(-h(p),10p)、共同R1e-12窗，auxpre/circlechord认证后任意共同C1 H1/H2不可能。不是nonsmooth/记忆或单轨道能量排除。；**derived-checked** |
| E476 | [OFR-OBJECT · C260完整正交反馈原图及真实测量目标](canonical/orthogonal_feedback_rleb.md#ofr-object) ∧ [OFR-CERT · C260全部反馈的同组显式圆管证书](canonical/orthogonal_feedback_rleb.md#ofr-certificate) | sufficient → [SKO-H1ONLY · C261-v2任意共同C1二次下降H1障碍](canonical/smooth_kl_full_relation_obstruction.md#sko-h1-only) | C261-v2双向完整phasechord先迫E\|M常数，再纯momentum积分给两个相反Gamma投影极限；任何共同C1平方下降H1本身不可能。保持原Euclidean算法，不改kernel。；**derived-checked** |
| E477 | [SKO-H1ONLY · C261-v2任意共同C1二次下降H1障碍](canonical/smooth_kl_full_relation_obstruction.md#sko-h1-only) | implies → [SKO-H1H2 · C261-v1任意共同C1单状态H1/H2障碍](canonical/smooth_kl_full_relation_obstruction.md#sko-theorem) | 同对象、Gamma/R/O及全部输出量词下，v2排H1本身必排H1/H2合取；明确强化版本，不回写v1证据范围。；**derived-checked** |
| E478 | [ACH-OBJECT · C256非凸幅值完整Clarke对象及全部纤维](canonical/amplitude_circle_hamilton.md#ach-object) ∧ [ECA-ENERGY · C259完整经典机械能正面与推荐降格](canonical/amplitude_classical_energy.md#eca-fixed99) | limits → [ACH-COMPARISON · C256具体旧合同断点与能量替代](canonical/amplitude_circle_hamilton.md#ach-energy) | C259已给独立更短经典正面，撤回C256全经典不可解强推荐；LT/weakMinty具体断点和C261共同C1H1严格障碍保留，Truth身份不变。；**derived-checked** |
| E479 | [OFR-OBJECT · C260完整正交反馈原图及真实测量目标](canonical/orthogonal_feedback_rleb.md#ofr-object) ∧ [OFR-LARGE-WINDOW · C260-v2正交work完整R1e-4及指定模式覆盖](canonical/orthogonal_feedback_rleb.md#ofr-large-window) | sufficient → [SKO-TAME-H1H2 · C261-v3强链式/可定义非光滑H1/H2障碍](canonical/smooth_kl_full_relation_obstruction.md#sko-nonsmooth) | C261-v3保留完整phase前驱与同C260-v2 R1e-4窗；有限locLip E强limiting链式法则使selected H2控动量导数，零步使phase能量常数，完整chord排H1/H2。可定义/Whitney类由既有Clarke chain rule及显式O-cutoff导入。非光滑H1-alone、任意lsc/记忆/非二次能量不被排。；**derived-checked** |
| E480 | [OFR-LARGE-WINDOW · C260-v2正交work完整R1e-4及指定模式覆盖](canonical/orthogonal_feedback_rleb.md#ofr-large-window) | implies → [OFR-WILD-KL · C262人工非可定义KL能量正面ABS桥](canonical/artificial_kl_energy_bridge.md#akb-theorem) | 同完整F/S和C260-v2 R1e-4；new distance contraction/step平方及真EB构造dense sqrt-level E=phi(dS)，selectedlimiting norm sqrt d、H1 alpha.9/H2、KL1/2和连续H3闭合，原ABS可导入。只正面比较边界，不称自然能量或paper现成模型。；**derived-checked** |
| E481 | [OFR-WILD-KL · C262人工非可定义KL能量正面ABS桥](canonical/artificial_kl_energy_bridge.md#akb-theorem) | limits → [SKO-TAME-H1H2 · C261-v3强链式/可定义非光滑H1/H2障碍](canonical/smooth_kl_full_relation_obstruction.md#sko-nonsmooth) | C262 non-tame KL E确满足共同ABS，但强链式失败所以不反C261-v3；严格禁止将CR/definable障碍扩大为整个ABS或全部locLip KL能量不可能。；**derived-checked** |
| E482 | [OFR-OBJECT · C260完整正交反馈原图及真实测量目标](canonical/orthogonal_feedback_rleb.md#ofr-object) ∧ [OFR-ALL-FIBER · C260全域coverage、完整纤维与真inf](canonical/orthogonal_feedback_rleb.md#ofr-fibers) | implies → [OFR-LARGE-WINDOW · C260-v2正交work完整R1e-4及指定模式覆盖](canonical/orthogonal_feedback_rleb.md#ofr-large-window) | OF20-26先全域排远根，再orthwork与allK phase投影三bootstrap给P≤.5d；同L1.5/psi1.1/kappa.75的完整共同R提高1e-4。固定或连续指定mode另Brouwer覆盖，不授任意不连续state-law。；**derived-checked** |
| E483 | [OFR-LARGE-WINDOW · C260-v2正交work完整R1e-4及指定模式覆盖](canonical/orthogonal_feedback_rleb.md#ofr-large-window) ∧ [TRS-FINITE · C02-v3 全部允许选择有限长度与局部收敛](canonical/true_residual_selection_rleb.md#trs-theorem) | conditional → [OFR-CONV · C260每个完整政策有限长度与留域](canonical/orthogonal_feedback_rleb.md#ofr-certificate) | C260-v2同S/完整原F真实残差和全部输出，以C02-v3或C249 Id恢复；整窗.6270275<.75，Theta<.0602<.4999，所有模式/所有根有限长度留U_R趋phase。；**derived-checked** |
| E484 | [OFR-OBJECT · C260完整正交反馈原图及真实测量目标](canonical/orthogonal_feedback_rleb.md#ofr-object) | conditional → [OFR-CRITICAL-ZERO · C263完整远纤维锐零吸收门及临界三根](canonical/orthogonal_feedback_critical_gate.md#ofc-threshold) | 同rankone g/h，family全部realA、tau≥0、lambda1；orth与全域cubic给exactphase零吸收A>m(1+tau²)，critical取等穷尽±tau根。A>0 coverage另证；不推出所有参数有限长度或metric变核保持。；**derived-checked** |

## 拓扑完成与预算

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E485 | [TCB-RP2 · C234 RP²保整管/保零集与锐三次完整真EB](canonical/zero_preserving_completion.md#zpc-rp2) ∧ [REC-GLUE · 有限闭覆盖全对欧氏Lipschitz精确粘接](canonical/rp2_explicit_completion.md#rec-gluing) | implies → [REC-EXPLICIT · C264 RP²旋转交换子显式保零完成与有限预算](canonical/rp2_explicit_completion.md#rec-construction) | 固定rho1/8整个RP²三次管；EC3/7–10有向轴旋转纠正、正幅度及全部接缝，保完整J/zerF；半阶上界3025/32，不授原预算或全域吸引。；**derived-checked** |
| E486 | [TCB-RP2 · C234 RP²保整管/保零集与锐三次完整真EB](canonical/zero_preserving_completion.md#zpc-rp2) | conditional → [REC-EXACT-BUDGET · C265 RP²三次整管精确Hölder原预算及达等点对](canonical/rp2_explicit_completion.md#rec-exact-budget) | 同M三次管族0<rho≤1/8、0<gamma≤1；法向弦/径向平方及固定B单调证明精确半范数，正交基点向内端点真实达到。；**derived-checked** |
| E487 | [REC-GLUE · 有限闭覆盖全对欧氏Lipschitz精确粘接](canonical/rp2_explicit_completion.md#rec-gluing) | conditional → [LOB-BRIDGE · C245 给定方向延拓后的 Lipschitz–Hölder 预算桥](canonical/lipschitz_obstruction_budget.md#lob-object) | C245已有各块欧氏全对Lipschitz而非仅内在路径界，有限闭覆盖一致迹可取G_W=1；不删除C258的G_T。；**derived-checked** |
| E488 | [REC-EXPLICIT · C264 RP²旋转交换子显式保零完成与有限预算](canonical/rp2_explicit_completion.md#rec-construction) ∧ [REC-EXACT-BUDGET · C265 RP²三次整管精确Hölder原预算及达等点对](canonical/rp2_explicit_completion.md#rec-exact-budget) | limits → [TCB-GAP · 非单点原常数保零完成与定量最小预算仍开放](canonical/topological_completion_balance.md#tcb-frontier) | 原RP²半阶数据得到精确L0和完成上界94.53125，但不能决定L*=L0、严格gap或端点达到；方向8pi成本也不授Hölder gap。；**derived-checked** |

## 自然应用筛选与比较边界

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E489 | [GPK-CONTRACT · C266完整幂几何、真残差物理桥与前向窗](canonical/generic_power_kl_bridge.md#gpk-contract) | conditional → [GPK-SUBGRAD · C266任意闭集射线与limiting最小范数](canonical/generic_power_kl_bridge.md#gpk-subgradient) | PK2/PK5–10固定同S/R和人工积分函数；有限维任意闭集最近射线，不要求正reach或唯一最近点。；**derived-checked** |
| E490 | [GPK-CONTRACT · C266完整幂几何、真残差物理桥与前向窗](canonical/generic_power_kl_bridge.md#gpk-contract) ∧ [GPK-SUBGRAD · C266任意闭集射线与limiting最小范数](canonical/generic_power_kl_bridge.md#gpk-subgradient) | implies → [GPK-ABS · C266后验共同KL–ABS桥](canonical/generic_power_kl_bridge.md#gpk-abs) | 同完整非空前向J、物理步界、trueEB-to-physicalstep、qγ≥1全部合取，构造共同H1/H2/KL并由几何供应H3；是后验桥，不说旧论文先验认证应用。；**derived-checked** |
| E491 | [GPK-CONTRACT · C266完整幂几何、真残差物理桥与前向窗](canonical/generic_power_kl_bridge.md#gpk-contract) | conditional → [GPK-NATURAL · C266自然距离幂的充分子区](canonical/generic_power_kl_bridge.md#gpk-distance-power) | 另2γ≥1+1/q，d^(1+1/q)直接供应ABS；给定结构可定义须同时定义此实幂，不判门外无其他能量。；**derived-checked** |
| E492 | [D04 · 真实 EB 与 gauge](foundations.md#d04) | conditional → [OPL-ARGMIN · C267普通global-min完整prox解点calm](canonical/optimization_proximal_limits.md#opl-argmin) | 另固定proper-lsc f有finite全局最小和完整global argmin Euclidean prox；比较真实S_min给all-output fixed-min calm，不涵盖全部stationary根。；**derived-checked** |
| E493 | [OPL-ZERO · C267退化Bregman完整零纤维门](canonical/optimization_proximal_limits.md#opl-bregman-zero) | limits → [PRG-COMMON · C249 固定核同一物理对象与全部G1–G4](canonical/physical_rleb_gppa.md#prg-object) | 完整GPPA G2/G3在p∈S∩U强制其完整S核纤维singleton；只有S⊂U才推全S injective，允许子关系另限输出。此门只是必要不是充分。；**derived-checked** |
| E494 | [FY-NULL-MODEL · C268完整Fenchel一致性与非单射核](canonical/optimization_proximal_limits.md#opl-fenchel) | implies → [FY-NULL-CERT · C268同锚真EB与物理纤维修正](canonical/optimization_proximal_limits.md#opl-fenchel-certificate) | FY1–6 fullR²、S三次图、λ2；任意物理nearest同锚、真实EBId、a/ωId、h=3d^(1/3)，跨符号根和远完整纤维闭式穷尽。；**derived-checked** |
| E495 | [FY-NULL-CERT · C268同锚真EB与物理纤维修正](canonical/optimization_proximal_limits.md#opl-fenchel-certificate) ∧ [PRG-CONV · C249 全部选择的物理有限长度与点收敛](canonical/physical_rleb_gppa.md#prg-object) | conditional → [FY-NULL-CONV · C268全物理纤维有限长度与一步闭式极限](canonical/optimization_proximal_limits.md#opl-fenchel-certificate) | C249以Uall/Rbar t1/κ.5导入完整finite长度；更强全空间一步结论由FY2直接证明，不由局部定理扩张。；**derived-checked** |
| E497 | [VFC-OBJECT · C269向量FY全部驻点关系](canonical/vector_fenchel_classical.md#vfc-object) | implies → [VFC-NORMAL · C269正常误差SPD之和收缩](canonical/vector_fenchel_classical.md#vfc-contraction) | 完整根最大原则后A≤3M²I及穿0可积D≥3/(5M²)I；N=(I+λA^-1+λD)q，q不是trueF残差。；**derived-checked** |
| E498 | [VFC-OBJECT · C269向量FY全部驻点关系](canonical/vector_fenchel_classical.md#vfc-object) ∧ [VFC-NORMAL · C269正常误差SPD之和收缩](canonical/vector_fenchel_classical.md#vfc-contraction) | implies → [VFC-LENGTH · C269全空间全部政策有限长度](canonical/vector_fenchel_classical.md#vfc-length) | 同算法全λ>0/全初值/全部stationary根；1/3与1/5全域逆模将正常误差几何尾提升为物理finite长度，全S完整吸收。；**derived-checked** |
| E500 | [GRG-OBJECT · C270耦合Gram矩阵回归完整算法](canonical/gram_regression_gppa.md#grg-object) | implies → [GRG-CERT · C270完整物理最近锚显式共同证书](canonical/gram_regression_gppa.md#grg-certificate) | 纯Gram两列模型全部三次根唯一；λ10/U\|\|b\|\|<2/R1e-6，physicalnearest[0b] firm、a5t/ωψId/κ.5和全域inverse1/3供应C249前件；strictbudget单独限制初值。；**derived-checked** |
| E501 | [GRG-CERT · C270完整物理最近锚显式共同证书](canonical/gram_regression_gppa.md#grg-certificate) ∧ [PRG-CONV · C249 全部选择的物理有限长度与点收敛](canonical/physical_rleb_gppa.md#prg-object) | conditional → [GRG-LIMIT · C270未观测列显式极限与锐1/3读出](canonical/gram_regression_gppa.md#grg-limit) | 同完整F/S和strictbudget，特别d0≤R,\|\|b0\|\|≤1；C249物理极限加守恒k得到显式读出。不声称allU_R无预算自动留域。；**derived-checked** |
| E502 | [GRG-OBJECT · C270耦合Gram矩阵回归完整算法](canonical/gram_regression_gppa.md#grg-object) | implies → [GRG-CLASSICAL · C270同算法全域经典firm/逆模正面](canonical/gram_regression_gppa.md#grg-classical) | 全λ/全初值，核第二列恒定，首列firm给有界M/几何ρ，Graminverse全域1/3给完整physical有限长度；原f局部ABS也正面。；**derived-checked** |
| E503 | [GRG-CLASSICAL · C270同算法全域经典firm/逆模正面](canonical/gram_regression_gppa.md#grg-classical) | implies → [GRG-LIMIT · C270未观测列显式极限与锐1/3读出](canonical/gram_regression_gppa.md#grg-limit) | 全域原算法极限由核同胚和k守恒显式确定，bounded输入读出1/3锐；共同ρ依初始有界集。；**derived-checked** |
| E504 | [GRG-OBJECT · C270耦合Gram矩阵回归完整算法](canonical/gram_regression_gppa.md#grg-object) | implies → [GRG-EXPONENT · C270真实prox非Lip及[1/3,3/7]指数范围](canonical/gram_regression_gppa.md#grg-prox-exponent) | 真实唯一prox在bounded集有1/3上界；共线t7 balanced族排所有指数>3/7，3/7上界仍开放；fixed-zero calm与两点非Lip分开。；**derived-checked** |
| E505 | [ACR-OBJECT · C271仿射rail完整跨轴不确定场](canonical/affine_crosstalk_rleb.md#acr-object) | implies → [ACR-FIBER · C271真实scalar逆与各模式完整coverage](canonical/affine_crosstalk_rleb.md#acr-fiber) | AC2未乘分母Φ含P0；signedδ固定模式全域唯一，union参数完整多值；连续state-law另原p场Brouwer覆盖，不授不连续law。；**derived-checked** |
| E506 | [ACR-OBJECT · C271仿射rail完整跨轴不确定场](canonical/affine_crosstalk_rleb.md#acr-object) | implies → [ACR-TRUE · C271原union真inf与平方EB](canonical/affine_crosstalk_rleb.md#acr-residual) | 原F全gain区间投影给AC4真正inf；P+(g+10pn)^2≤rho²供应AC5，不把单mode残差等同union。；**derived-checked** |
| E507 | [ACR-FIBER · C271真实scalar逆与各模式完整coverage](canonical/affine_crosstalk_rleb.md#acr-fiber) ∧ [ACR-TRUE · C271原union真inf与平方EB](canonical/affine_crosstalk_rleb.md#acr-residual) | conditional → [ACR-CERT · C271最近零锚及完整共同窗](canonical/affine_crosstalk_rleb.md#acr-certificate) | 主Γ10/λ1，Uall/R1e-4/L1/γ.5/ψ1.6rho²/bar.006/κ.5，同physicalnearest和全图输入block认证。RL仅零锚对，不偷授全对。；**derived-checked** |
| E508 | [ACR-CERT · C271最近零锚及完整共同窗](canonical/affine_crosstalk_rleb.md#acr-certificate) ∧ [TRS-FINITE · C02-v3 全部允许选择有限长度与局部收敛](canonical/true_residual_selection_rleb.md#trs-theorem) | implies → [ACR-CONV · C271全部原政策有限长度](canonical/affine_crosstalk_rleb.md#acr-certificate) | C02-v3准确Id主条件，K(R).00505、compat.40804、Uall预算∞；全部input管与每输出/模式有限前缀留域及finite length。；**derived-checked** |
| E509 | [ACR-OBJECT · C271仿射rail完整跨轴不确定场](canonical/affine_crosstalk_rleb.md#acr-object) | implies → [ACR-CLASSIC · C271更强全域自然机械能正面](canonical/affine_crosstalk_rleb.md#acr-classical) | 同完整field/原机械E，AC10不借AC6/7直接全域Δ≥B^1.5/9+5P^1.5/6，所有finite初值所有gain切换E→0→eventual.81geom→全physicalfinite length；不是强经典不可解应用。；**derived-checked** |
| E510 | [ACR-CERT · C271最近零锚及完整共同窗](canonical/affine_crosstalk_rleb.md#acr-certificate) | implies → [ACR-SHARP · C271锐系数与政策精确终点](canonical/affine_crosstalk_rleb.md#acr-sharp) | 同fullunion，pn=O(d^1.5)与signedgain sharp族给sqrt2/11/最小渐近L；EB2 coeflim1/freefullclosed族；静止初值fixedδ精确terminal，不说wholepolicy极限集合。；**derived-checked** |
| E511 | [ACR-OBJECT · C271仿射rail完整跨轴不确定场](canonical/affine_crosstalk_rleb.md#acr-object) | conditional → [ACR-ENERGY-BARRIER · C271共同C1/strongCR平方能量合同障碍](canonical/affine_crosstalk_rleb.md#acr-energy-contract) | O⊃U_R的共同单状态、统一physical-squareH1：C1已不可能；finite locLip另全部limiting strongCR与selectedH2亦不可能。自由切向支触发，AC10非quadratic/C266人工KL仍正面。；**derived-checked** |
| E512 | [ACR-OBJECT · C271仿射rail完整跨轴不确定场](canonical/affine_crosstalk_rleb.md#acr-object) | conditional → [ACR-METRIC · C271固定SPD完整zero3与真实漂移](canonical/affine_crosstalk_rleb.md#acr-metric) | 另固定原F但算法J^M，指定freeSPD块M；每mode覆盖/FixS仍有完整zero恰3与pt1/400真实漂移，不默认任意正定/时变核保持物理结论。；**derived-checked** |
| E513 | [ACR-OBJECT · C271仿射rail完整跨轴不确定场](canonical/affine_crosstalk_rleb.md#acr-object) | conditional → [ACR-CRITICAL · C271全参数零纤维与实际负参数反例](canonical/affine_crosstalk_rleb.md#acr-critical) | 仅该section重绑定familyΓ∈R；A>0零吸收、A0无全输入coverage、A<0完整far curves；Γ≤0 actualfree/normalcycle反证，不判每positiveΓ充分或从局部factor推iff。；**derived-checked** |

## 原始模型到完整物理GPPA结构证书

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E514 | [NGF-OBJECT · C272全域法向增长/平坦核完整对象](canonical/normal_growth_flat_kernel.md#ngf-object) | implies → [NGF-FIBERS · C272全部驻点覆盖/compact定位/zero吸收](canonical/normal_growth_flat_kernel.md#ngf-coverage) | C272全球NG1；coercive仅供应一root，全部root另由NG4解析定位/compact/zero，不替换为min分支。；**derived-checked** |
| E515 | [NGF-OBJECT · C272全域法向增长/平坦核完整对象](canonical/normal_growth_flat_kernel.md#ngf-object) ∧ [NGF-FIBERS · C272全部驻点覆盖/compact定位/zero吸收](canonical/normal_growth_flat_kernel.md#ngf-coverage) | sufficient → [NGF-CERT · C272原始参数到完整物理共同证书](canonical/normal_growth_flat_kernel.md#ngf-certificate) | 同C272完整对象，任意κ<1、NG8正R和bar≥K(R)/lambda；同physicalnearest、truegradEB、h由allroot界、Uall共同G1–G5。；**derived-checked** |
| E516 | [NGF-OBJECT · C272全域法向增长/平坦核完整对象](canonical/normal_growth_flat_kernel.md#ngf-object) ∧ [NGF-FIBERS · C272全部驻点覆盖/compact定位/zero吸收](canonical/normal_growth_flat_kernel.md#ngf-coverage) ∧ [NGF-CERT · C272原始参数到完整物理共同证书](canonical/normal_growth_flat_kernel.md#ngf-certificate) ∧ [PRG-CONV · C249 全部选择的物理有限长度与点收敛](canonical/physical_rleb_gppa.md#prg-object) | conditional → [NGF-GLOBAL · C272全初值全分支物理finite length](canonical/normal_growth_flat_kernel.md#ngf-rate) | C249仅直接给NG8小管结论；C272完整全域root标量phi另给全部初值有限前缀进入，同对象coverage/finiteprefix/可和tail共同推出global。；**derived-checked** |
| E517 | [NGF-GLOBAL · C272全初值全分支物理finite length](canonical/normal_growth_flat_kernel.md#ngf-rate) | conditional → [NGF-RATE · C272近limit C2的锐双边物理m阶](canonical/normal_growth_flat_kernel.md#ngf-rate) | 额外f C2近实际zero limit且u0≠0；Ainfty≥mu，NG10物理tail和NG11实际outputTaylor给two-sidedm阶，scalaronlyexactconstant。；**derived-checked** |
| E518 | [NGF-BOUNDARY · C272局部远根和omegaId的明确反例](canonical/normal_growth_flat_kernel.md#ngf-boundaries) | limits → [NGF-CERT · C272原始参数到完整物理共同证书](canonical/normal_growth_flat_kernel.md#ngf-certificate) | 另局部NG1版本zeroinput有±1farroot，不能由local条件获得此全球completecertificate；同globalclass也不能无条件换omegaId。不反驳已保全域前件/三角模的C272。；**derived-checked** |
| E519 | [FNGR-OBJECT · C273非零原始数据/nativeGram完整对象](canonical/native_gram_structural.md#native-gram-object) | sufficient → [FNGR-CERT · C273同physicalnearest/trueEB/strictbudget证书](canonical/native_gram_structural.md#native-gram-certificate) | 同C273 completeunique，U\|\|b\|\|<B,R<\|\|c\|\|，NG7 qlambda≤κ与NG15 strictbudget；samephysicalnearest上下delta、trueEB等号、prelocalizationcomparator。；**derived-checked** |
| E520 | [FNGR-OBJECT · C273非零原始数据/nativeGram完整对象](canonical/native_gram_structural.md#native-gram-object) | implies → [FNGR-EXPONENT · C273解点全input锐2/3与noncalm](canonical/native_gram_structural.md#native-gram-exponent) | 每c≠0/每lambda>0/每p[c0]；allinputpointwise2/3上界加orthogonal t族matching，不授twoinputsharp或轨道阶。；**derived-checked** |
| E521 | [FNGR-EXPONENT · C273解点全input锐2/3与noncalm](canonical/native_gram_structural.md#native-gram-exponent) | conditional → [FNGR-H1 · C273统一解点邻域原f H1障碍](canonical/native_gram_structural.md#native-gram-h1) | 同nativeGram NG20族：objective decrease~t²，physicalstep²~t^(4/3)，故uniformfullneighborhood原f平方H1无正系数。；**derived-checked** |
| E522 | [FNGR-OBJECT · C273非零原始数据/nativeGram完整对象](canonical/native_gram_structural.md#native-gram-object) | implies → [FNGR-GLOBAL · C273全lambda/初值经典slice有限长度](canonical/native_gram_structural.md#native-gram-classical) | 同算法全部固定lambda>0/allinput；守恒k定义unique slicezero、globalbound/secantcocoercivity/1/3inverse给finitephysicaltail。；**derived-checked** |
| E523 | [FNGR-GLOBAL · C273全lambda/初值经典slice有限长度](canonical/native_gram_structural.md#native-gram-classical) | implies → [FNGR-EVENTUAL · C273每orbit eventual原f ABS正面](canonical/native_gram_structural.md#native-gram-eventual) | 每条轨道最终进入其limit邻域；b*≠0用HbbPD/IFT，b*0必k0/b0零且invariantnormalspace；各自原f H1/H2/KL成立，常数不uniform覆盖[c0]fullneighborhood。；**derived-checked** |
| E525 | [MPK-OBJECT · C274混合幂核/集合值强凸normal对象](canonical/mixed_power_kernel_structural.md#mixed-power-object) | sufficient → [MPK-CERT · C274同锚/真inf/物理strip预算自动证书](canonical/mixed_power_kernel_structural.md#mixed-power-certificate) | 同C274 1<p<q,q>2/gstrongconvex；条带\|\|z\|\|>b，R与κ按17、bar按18、strictbudget23，完整sameanchor/trueinf及pre-retentionlifting。；**derived-checked** |
| E526 | [MPK-OBJECT · C274混合幂核/集合值强凸normal对象](canonical/mixed_power_kernel_structural.md#mixed-power-object) | implies → [MPK-GLOBAL · C274全input finite length与explicitlimit](canonical/mixed_power_kernel_structural.md#mixed-power-global) | 同完整convex GPPA allinput/alllambda；tangentk invariant、n monotone、normalwork及finiteprefix telescoping给explicitlimit和globalphysicallength。；**derived-checked** |
| E527 | [MPK-GLOBAL · C274全input finite length与explicitlimit](canonical/mixed_power_kernel_structural.md#mixed-power-global) | conditional → [MPK-RATE · C274非zero切向sharp q−1/centerlinear分层](canonical/mixed_power_kernel_structural.md#mixed-power-rate) | 额外g C2近0/u0≠0/initialtangent非0给fullpoint/tail sharpq−1；SPDquadraticactive最低eigenvalue givesexactcoefficient；p2/tangent0实际linear限制全S统一阶。；**derived-checked** |

## 理论发展与同算法经典恢复

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E528 | [NGF-OBJECT · C272全域法向增长/平坦核完整对象](canonical/normal_growth_flat_kernel.md#ngf-object) ∧ [NGF-FIBERS · C272全部驻点覆盖/compact定位/zero吸收](canonical/normal_growth_flat_kernel.md#ngf-coverage) | sufficient → [NGF-ABS · C272全C1/全部驻点根共同平方距离KL合同](canonical/normal_growth_flat_kernel.md#ngf-classical-full) | 同C272全C1/全部驻点根，NG8小管；E=\|\|u\|\|²明确H1/H2/KL，法向几何及切向二次界先给boundedcluster/H3，不预设完整点收敛。；**derived-checked** |
| E529 | [NGF-FIBERS · C272全部驻点覆盖/compact定位/zero吸收](canonical/normal_growth_flat_kernel.md#ngf-coverage) ∧ [NGF-ABS · C272全C1/全部驻点根共同平方距离KL合同](canonical/normal_growth_flat_kernel.md#ngf-classical-full) | conditional → [NGF-GLOBAL · C272全初值全分支物理finite length](canonical/normal_growth_flat_kernel.md#ngf-rate) | 同全域原始C272；NG4标量phi另给任意初值有限前缀入管，ABS合同仅用于尾部；完整根及切向界均保留。；**derived-checked** |
| E530 | [NGF-OBJECT · C272全域法向增长/平坦核完整对象](canonical/normal_growth_flat_kernel.md#ngf-object) ∧ [LIT-POWER-GROWTH · 2312.12205v3 Thm3.6已核完整增长合同](LITERATURE.md#lit-power-ppa-growth) | conditional → [NGF-PPA · C272整个SPD子类普通PPA/旧增长物理m上阶](canonical/normal_growth_flat_kernel.md#ngf-classical-full) | 另固定f=<Au,u>/2、A常SPD；eta=A^-1/2 B_m(u)精确完整双向普通PPA，目标凸/coercive/紧zero/增长nu1+1/m、来源prox p1全核；物理逆保m上阶，不自动给锐首项。；**derived-checked** |
| E531 | [FNGR-OBJECT · C273非零原始数据/nativeGram完整对象](canonical/native_gram_structural.md#native-gram-object) | implies → [FNGR-DUAL · C273全输入普通对偶PPA/完整Bregman投影](canonical/native_gram_structural.md#native-gram-dual-ppa) | 同C273所有输入/每固定lambda>0；h*完整SVD逆、每守恒k切片普通欧氏PPA双向等价，不选子fiber；极限投影KKT恰NG26。；**derived-checked** |
| E532 | [FNGR-DUAL · C273全输入普通对偶PPA/完整Bregman投影](canonical/native_gram_structural.md#native-gram-dual-ppa) ∧ [FNGR-OBJECT · C273非零原始数据/nativeGram完整对象](canonical/native_gram_structural.md#native-gram-object) | sufficient → [FNGR-GLOBAL · C273全lambda/初值经典slice有限长度](canonical/native_gram_structural.md#native-gram-classical) | 整个dualball物理逆有界，PSD Hessian secant给1/L强单调；ordinaryPPA rho与全域1/3逆提升给物理finite length，全lambda/allinput。；**derived-checked** |
| E533 | [MPK-OBJECT · C274混合幂核/集合值强凸normal对象](canonical/mixed_power_kernel_structural.md#mixed-power-object) | implies → [MPK-REDUCED · C274完整部分对偶BregmanPPA/投影](canonical/mixed_power_kernel_structural.md#mixed-power-reduction) | 同C274一般proper-lsc强凸g；固定dual ell消元与唯一z_ell重构保全输入/全部输出，初值可不在dom g；极限是S上完整Bregman投影。；**derived-checked** |
| E534 | [MPK-REDUCED · C274完整部分对偶BregmanPPA/投影](canonical/mixed_power_kernel_structural.md#mixed-power-reduction) ∧ [LIT-POWER-GROWTH · 2312.12205v3 Thm3.6已核完整增长合同](LITERATURE.md#lit-power-ppa-growth) | conditional → [MPK-PPA · C274整个SPD子类普通PPA/非零层旧增长上阶](canonical/mixed_power_kernel_structural.md#mixed-power-reduction) | 另g=<Au,u>/2常SPD；eta=A^-1/2 gradphi精确欧氏PPA。ell非零growthnuq*和來源prox p1 givesq−1上阶，物理双边幂桥/切向O(r^q)全核；ell0另p>2上阶/p2linear/p<2该超线性门失败。；**derived-checked** |

## 非精确PPA完整精度设计

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E535 | [IGS-OBJECT · C275原算子/完整真残差/明定接受图块](topics/inexact_ppa/real_graph_stopping.md#igs-object) ∧ [IGS-GEOMETRY · C275共同图几何/精确种子/真EB/逆尺度窗口](topics/inexact_ppa/real_graph_stopping.md#igs-assumptions) ∧ [IGS-STOP · C275真实图缺陷的联合可计算停止预算](topics/inexact_ppa/real_graph_stopping.md#igs-object) | sufficient → [IGS-CERTIFICATE · C275全部接受输出的距离上下证书与零吸收](topics/inexact_ppa/real_graph_stopping.md#igs-theorem) | 同C275固定F/lambda/完整S/G；全部IG4图对/锚、种子coverage、全部候选输出真EB及IG5同窗合取。每个接受图值给IG9、kappa收缩、zero仅自身；不选最小残差或单支。；**derived-checked** |
| E536 | [IGS-CERTIFICATE · C275全部接受输出的距离上下证书与零吸收](topics/inexact_ppa/real_graph_stopping.md#igs-theorem) ∧ [IGS-GEOMETRY · C275共同图几何/精确种子/真EB/逆尺度窗口](topics/inexact_ppa/real_graph_stopping.md#igs-assumptions) ∧ [IGS-STOP · C275真实图缺陷的联合可计算停止预算](topics/inexact_ppa/real_graph_stopping.md#igs-object) | conditional → [IGS-LENGTH · C275可和步长/严格预算下全部政策留域与物理极限](topics/inexact_ppa/real_graph_stopping.md#igs-theorem) | 另IG6的Theta(R)有限、初值在U_R且Theta(d0)<dist(x0,X∖U)。IG6的H按theta共同窗定义，有限前缀先证留域才再用coverage；所有政策物理finite length、尾界及S∩U极限。；**derived-checked** |
| E537 | [ISP-OBJECT · C276临界Hölder完整算子/唯一J/全S/最佳真EB](topics/inexact_ppa/sharp_precision_frontier.md#isp-object) | conditional → [ISP-FIBERS · C276残差帽与纯幂缺陷下全部区间接受纤维](topics/inexact_ppa/sharp_precision_frontier.md#isp-frontier) | 同C276临界p=1/gamma模型，eta≥0/q>0/T>0；只接受全部真实图E≤eta u^q、u≤W(T)。IF26双向参数化整个区间并，包括零/两符号/边界；输入条带\|r\|≤T有精确种子。；**derived-checked** |
| E538 | [ISP-OBJECT · C276临界Hölder完整算子/唯一J/全S/最佳真EB](topics/inexact_ppa/sharp_precision_frontier.md#isp-object) ∧ [ISP-FIBERS · C276残差帽与纯幂缺陷下全部区间接受纤维](topics/inexact_ppa/sharp_precision_frontier.md#isp-frontier) | conditional → [ISP-FRONTIER · C276有限帽所有政策收敛的锐系数门](topics/inexact_ppa/sharp_precision_frontier.md#isp-frontier) | 另q≥p。所有d0≤T/每完整接受政策finite length且趋S，当且仅当eta H_q(T)<1−b；等号和越界由t=T/e2=−(1−b)T恒距切向发散否定。必要性不是仅zero吸收失败。；**derived-checked** |
| E539 | [ISP-OBJECT · C276临界Hölder完整算子/唯一J/全S/最佳真EB](topics/inexact_ppa/sharp_precision_frontier.md#isp-object) ∧ [ISP-FIBERS · C276残差帽与纯幂缺陷下全部区间接受纤维](topics/inexact_ppa/sharp_precision_frontier.md#isp-frontier) | conditional → [ISP-POWER · C276内层误差幂次的严格三分界](topics/inexact_ppa/sharp_precision_frontier.md#isp-power) | 同模型：q<p任意正eta/小帽近zero逃逸；q=p临界eta*=(1−b)/a^p严格、等号失败；q>p每有限eta可缩帽。不是一般gamma p>1里q≥p的普遍必要性。；**derived-checked** |
| E540 | [ISP-OBJECT · C276临界Hölder完整算子/唯一J/全S/最佳真EB](topics/inexact_ppa/sharp_precision_frontier.md#isp-object) ∧ [ISP-FIBERS · C276残差帽与纯幂缺陷下全部区间接受纤维](topics/inexact_ppa/sharp_precision_frontier.md#isp-frontier) | conditional → [ISP-REMOTE · C276零吸收较弱/跨符号输出/无帽发散政策](topics/inexact_ppa/sharp_precision_frontier.md#isp-remote) | q≥p时zero吸收iff eta H_q(T)<1，严格弱于收敛门；eta H>1显式跨符号输出。另去帽的完整纯幂关系，对每q>0/eta>0均有从S开始的合法发散轨道；不推广为所有算法的帽必要性。；**derived-checked** |
| E541 | [ISP-OBJECT · C276临界Hölder完整算子/唯一J/全S/最佳真EB](topics/inexact_ppa/sharp_precision_frontier.md#isp-object) | implies → [ISP-CLASSICAL · C276有限旧常数失败与精确Hölder共轭正面](topics/inexact_ppa/sharp_precision_frontier.md#isp-classical-boundary) | 明定F所有有限local hypo/cohypo/zeroanchored weakMinty常数失败；同时IF27精确轨道由Hölder homeomorphism共轭普通线性单调PPA。仅排特定前件，不排任意lift，也不默认H保原物理内层误差政策。；**derived-checked** |

## 联合次单调PPA

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E542 | [UJC-RAW · 完整原图与同锚有限联合证书](canonical/unified_ppa_joint_certificates.md#ujc-object) ∧ [UJC-COV · 完整输入coverage独立门](canonical/unified_ppa_joint_certificates.md#ujc-object) ∧ [UJC-STATE · 有限原生状态、共同tau与状态长度势](canonical/unified_ppa_joint_certificates.md#ujc-state-theorem) ∧ [UJC-RET · 严格物理初值留域预算](canonical/unified_ppa_joint_certificates.md#ujc-theorem) | conditional → [UJC-LENGTH · C277全部政策留域及物理有限长度](canonical/unified_ppa_joint_certificates.md#ujc-state-theorem) | C277-v1有限维/fullzero/普通完整J；所有实际转移同锚代入、先闭真残差窗、保状态转移。共同连续非减tau<t，Wi有限非负且Wi0=0，全Eij长度不等式及strictbudget合取；不自动供raw认证/coverage/GPPA lifting。；**derived-checked** |
| E543 | [UJC-LOSS1 · C278所有独立一步尾包络发散](canonical/unified_ppa_joint_certificates.md#ujc-one-step-loss) | limits → [UJC-STATE · 有限原生状态、共同tau与状态长度势](canonical/unified_ppa_joint_certificates.md#ujc-state-theorem) | C278第一完整对象F={y,y³}：排所有独立距离/步长最坏尾和门，联合W=t通过；不是反驳C277的充分性或旧壳层机制。；**derived-checked** |
| E544 | [UJC-LOSS2 · C278两步到零却无径向联合长度势](canonical/unified_ppa_joint_certificates.md#ujc-distance-state) | refutes → [UJC-RADIAL-GOAL · 已否定：距离状态证书的普遍完备性](canonical/unified_ppa_joint_certificates.md#ujc-distance-state) | C278第二完整closed semialgebraic对象，fullinput T²0且统一长度≤3\|\|x\|\|；精确径向一步关系仍无任何有限W。否定distance-only完备，非否定有限原生状态版。；**derived-checked** |
| E545 | [URC-RAW · C279仿射同锚raw LMI与signed余项](canonical/unified_ppa_raw_calculus.md#urc-lmi) | conditional → [URC-BOUNDS · 全部完整根的距离与物理步界](canonical/unified_ppa_raw_calculus.md#urc-lmi) | C279原始z∈L、Qi+signedRi条件和Ri≤eta_i同块全root成立；非负乘子及限制L上的PSD给全部输出上界。充分S-procedure，不能据不可行断原图不收敛。；**derived-checked** |
| E546 | [URC-ROBUST · 全域usc紧凸相对非线性扰动](canonical/unified_ppa_raw_calculus.md#urc-uncertainty) | conditional → [URC-ROBUST-OUT · C279独立coverage及全根有限长度](canonical/unified_ppa_raw_calculus.md#urc-uncertainty) | C279全域Ecal usc/nonempty compact convex且\|\|e\|\|≤epsilon\|\|y\|\|；sigma_min(I+lambdaD)>lambda epsilon独立Kakutani coverage；另epsilon<sigma_minD、分母>1给fullS0/trueEB/allpolicyfinite length。；**derived-checked** |
| E547 | [UCOV-MATRIX · 非交换矩阵Q正定H半正定预算](canonical/unified_ppa_raw_calculus.md#urc-matrix) | implies → [UCOV-PROFILE · 仿射中心与正测度Hilbert混合核预算](canonical/unified_ppa_coverage.md#uc-hilbert-profile) | C280精确完成平方：Q0=Q^.5,A=−Q^-1D,P=H^.5,phi(s)=s；Q>0,H>=0，允许singularH，不交换M/R。不改变原lambda或物理PPA。；**derived-checked** |
| E548 | [UCOV-PROFILE · 仿射中心与正测度Hilbert混合核预算](canonical/unified_ppa_coverage.md#uc-hilbert-profile) | conditional → [UCOV-FULL · C280同预算扩张与满Minty域](canonical/unified_ppa_coverage.md#uc-hilbert-profile) | C280每个非空fullpair profile图经正测度差核Hilbert嵌入及Kirszbraun有同A/Q0/Pj/phi/lambda满输入扩张；不保附加指定zero/EB/restoring条件。；**derived-checked** |
| E549 | [UCOV-PROFILE · 仿射中心与正测度Hilbert混合核预算](canonical/unified_ppa_coverage.md#uc-hilbert-profile) ∧ [UCOV-MAXIMAL · 原固定profile类全图极大性](canonical/unified_ppa_coverage.md#uc-hilbert-profile) | implies → [UCOV-FULL · C280同预算扩张与满Minty域](canonical/unified_ppa_coverage.md#uc-hilbert-profile) | C280固定该完整预算类图极大iff全Minty输入；同输入budget0保证Jsingle。graph-maximal不能换成更小带附加条件类的极大性。；**derived-checked** |
| E550 | [UCOV-PROFILE · 仿射中心与正测度Hilbert混合核预算](canonical/unified_ppa_coverage.md#uc-hilbert-profile) ∧ [UCOV-MAXIMAL · 原固定profile类全图极大性](canonical/unified_ppa_coverage.md#uc-hilbert-profile) | conditional → [UCOV-FIBERS · C280次线性与I±A门下完整正逆纤维/degree](canonical/unified_ppa_coverage.md#uc-full-fibers) | C280另有限维、每phi_j(s)=o(s)、I±Ainvertible；完整C连续、仿射部加sublinear remainder proper/degree，全部原正逆纤维非空紧。无全空间吸引结论。；**derived-checked** |
| E551 | [UCOV-HOLE · C281近线性联合预算极大整数层图](canonical/unified_ppa_coverage.md#uc-maximal-hole) | refutes → [UCOV-GENERAL-GOAL · 已否定：任意良好一般预算极大则满输入](canonical/unified_ppa_coverage.md#uc-maximal-hole) | C281固定D连续非负collision-safe、finite nearlinear envelope<=sqrt2t、闭凸fullS与trueEB，图已sameD-maximal但Minty域Z×R^(n−1)；不反驳C280或concave/subadditive等额外类。；**derived-checked** |
| E552 | [UCURVE-DATA · reach曲管原始法切方向与连续模式](canonical/unified_ppa_curved_geometry.md#ucg-tube) | conditional → [UCURVE-OUT · C282完整曲管覆盖、全部根与有限长度](canonical/unified_ppa_curved_geometry.md#ucg-tube) | C282完整闭R管F、管外空；gamma>=.5、UC5全同窗参数、reachnormalcontract、每图值法切界及一continuous mode。空球下界和wholehomotopy boundary避零给coverage/allroots/zeroabsorb/finite length，非未经排远全域原F。；**derived-checked** |
| E553 | [UCURVE-CRITICAL · 半阶系数与低阶内侧coverage攻击](canonical/unified_ppa_curved_geometry.md#ucg-critical) | limits → [UCURVE-DATA · reach曲管原始法切方向与连续模式](canonical/unified_ppa_curved_geometry.md#ucg-tube) | C282 circle临界gamma=.5需m>lambdaC²/(2rho)，等号实际扩张；未补偿gamma<.5小管innercoverage失败。固定lambda精确补偿是另图，不否定一切低阶曲模型。；**derived-checked** |
| E554 | [UCOH-DATA · 真图cohypo/真实EB/帽与精确种子](canonical/unified_ppa_inexact_interfaces.md#uic-cohypo) | conditional → [UCOH-STOP · C283全接受输出可计算停止与类级锐门](canonical/unified_ppa_inexact_interfaces.md#uic-cohypo) | C283lambda>2rho,c>0、全候选真EB、R<=sqrtcWbar、sigma严格门及完整种子coverage；accepted E<=sigmaW/Wcap全部保。strictphysicalbudget给finite length，innerfinite另nonzerowitness/strictcap。；**derived-checked** |
| E555 | [UPROJ-DATA · F=Id完整奇异投影核相对误差关系](canonical/unified_ppa_inexact_interfaces.md#uic-projections) | conditional → [UPROJ-FIX · C284固定投影sigma<1物理有限长度](canonical/unified_ppa_inexact_interfaces.md#uic-projections) | C284固定orthogonalP/FId：全部0<=sigma<1物理finite length，全域种子、fullS/trueEB。非零ker在sigma1允许zero逃逸；不是任意v。；**derived-checked** |
| E556 | [UPROJ-DATA · F=Id完整奇异投影核相对误差关系](canonical/unified_ppa_inexact_interfaces.md#uic-projections) | conditional → [UPROJ-MOVE · C284任意移动投影锐物理门](canonical/unified_ppa_inexact_interfaces.md#uic-moving) | C284任意history-dependentPk，sharp一stepLsigma；sigma<sqrt[2lambda/(1+2lambda)]给allpolicyfinite length，n>=2含rank1全类等号恒范数旋转。；**derived-checked** |
| E557 | [UPROJ-SPD-FAIL · C284强单调精确步+统一SPD仍发散](canonical/unified_ppa_inexact_interfaces.md#uic-moving-spd) | refutes → [UPROJ-GENERAL-GOAL · 已否定：任意移动一致SPD的普遍安全性](canonical/unified_ppa_inexact_interfaces.md#uic-moving-spd) | C284same physical R² F=I+3K90/lambda.1，metric Mk=.1I+.9Pspan{xk}谱固定{1,.1}、e0/fullinputunique/zeroabsorbing；实际gain²1300/961>1，eachfixedmetric谱半径²10/31<1。新正面需跨步结构。；**derived-checked** |

## 局部RLEB-PPA

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E558 | [RSL-DATA · C285 最近零锚与同窗真线性误差界](canonical/rleb_sharp_linear_frontier.md#rsl-envelope) | implies → [RSL-FACTOR · C285 非空参数与精确统一一步因子](canonical/rleb_sharp_linear_frontier.md#rsl-factor) | C285 同一实际步、真残差窗与最近锚。三支达到使用一维或二维完整闭图。；**derived-checked** |
| E559 | [RSL-FACTOR · C285 非空参数与精确统一一步因子](canonical/rleb_sharp_linear_frontier.md#rsl-factor) ∧ [RSL-DATA · C285 最近零锚与同窗真线性误差界](canonical/rleb_sharp_linear_frontier.md#rsl-envelope) | conditional → [RSL-THRESHOLD · C285 类级分段锐局部收敛门](canonical/rleb_sharp_linear_frontier.md#rsl-threshold) | 严格因子小于1，另用覆盖和严格长度预算推出全部允许选择留域与点收敛。；**derived-checked** |
| E560 | [RSL-PERIOD · C285 临界完整关系的非收敛见证](canonical/rleb_sharp_linear_frontier.md#rsl-threshold) | limits → [RSL-THRESHOLD · C285 类级分段锐局部收敛门](canonical/rleb_sharp_linear_frontier.md#rsl-threshold) | 低参数旋转、高参数完整闭图非孤立二周期排除等号。无连续单值、全对或固定一维一般必要性。；**derived-checked** |

## 局部RLEB与零集拓扑

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E561 | [GPI-DATA · C286 完整连续物理 GPPA 与紧簇距离收缩](canonical/gppa_physical_local_index.md#gpi-index) | implies → [GPI-INDEX · C286 紧簇物理指数为 Čech Euler 数](canonical/gppa_physical_local_index.md#gpi-index) | 严格距离收缩、全管完整连续单值给不变紧多面体及 Čech 稳定像。；**derived-checked** |
| E562 | [GPI-INDEX · C286 紧簇物理指数为 Čech Euler 数](canonical/gppa_physical_local_index.md#gpi-index) ∧ [GPI-BOUNDARY · C286 同一实际边界的核差同伦条件](canonical/gppa_physical_local_index.md#gpi-forcing) | conditional → [GPI-FORCING · C286 原值域球与连续扰动余量](canonical/gppa_physical_local_index.md#gpi-forcing) | 非零指标且核差连续、边界非零且方向同伦。；**derived-checked** |
| E563 | [GPI-LOSS · C286 正物理指数却无原值域球的退化核](canonical/gppa_physical_local_index.md#gpi-obstruction) | limits → [GPI-FORCING · C286 原值域球与连续扰动余量](canonical/gppa_physical_local_index.md#gpi-forcing) | 同完整 T 和单调退化核的正物理指数不能单独保证值域球。；**derived-checked** |
| E564 | [RDG-NONDINI · C287 给定非 Dini 凹模的完整闭环反例](canonical/rleb_dini_geometry.md#rdg-winding) | limits → [TRS-FINITE · C02-v3 全部允许选择有限长度与局部收敛](canonical/true_residual_selection_rleb.md#trs-theorem) | 几何距离收缩及紧不变域无法代替 Dini；完整连续单值模型有整圆聚点集。；**derived-checked** |
| E565 | [RDG-TAME-DATA · C287 多项式有界可定义原图与统一零步包络](canonical/rleb_dini_geometry.md#rdg-tame) | conditional → [RDG-TAME-LENGTH · C287 自动幂步界、全政策有限长度和点收敛](canonical/rleb_dini_geometry.md#rdg-tame) | 仍须严格距离收缩和全窗覆盖；非不变域用初始严格几何和预算。；**derived-checked** |
| E566 | [RSL-DATA · C285 最近零锚与同窗真线性误差界](canonical/rleb_sharp_linear_frontier.md#rsl-envelope) ∧ [RNG-GEOMETRY · C288 仿射或紧 C² 目标的切法几何](canonical/rleb_nearest_anchor_geometry.md#rng-affine) | conditional → [RNG-AFFINE · C288 仿射目标精确因子与临界剪切](canonical/rleb_nearest_anchor_geometry.md#rng-affine) | 仿射精确分解加同窗真 EB；临界高段的完整线性剪切。；**derived-checked** |
| E567 | [RSL-DATA · C285 最近零锚与同窗真线性误差界](canonical/rleb_sharp_linear_frontier.md#rsl-envelope) ∧ [RNG-GEOMETRY · C288 仿射或紧 C² 目标的切法几何](canonical/rleb_nearest_anchor_geometry.md#rng-affine) | conditional → [RNG-COMPACT · C288 紧流形统一严格小窗门与临界例](canonical/rleb_nearest_anchor_geometry.md#rng-manifold) | 紧 C² 无边界同一二阶图包络，严格门缩窗；类级紧目标临界见证另构造。；**derived-checked** |
| E568 | [RNG-CONTINUOUS · C288 紧正维临界的连续单值完整近端](canonical/rleb_nearest_anchor_geometry.md#rng-continuous) | limits → [RNG-COMPACT · C288 紧流形统一严格小窗门与临界例](canonical/rleb_nearest_anchor_geometry.md#rng-manifold) | 临界紧 C∞ 目标正维，完整 J 连续单值，原 F 为闭图关系；按完整前像验证原残差。；**derived-checked** |
| E569 | [GPI-ANALYTIC · C289 解析非单射单调核的环境次数为零](canonical/gppa_physical_local_index.md#gpi-kernel-rank) | limits → [GPI-FORCING · C286 原值域球与连续扰动余量](canonical/gppa_physical_local_index.md#gpi-forcing) | 全域解析单调核非单射使核差像位于超平面，不能用非零环境次数认证。；**derived-checked** |
| E570 | [GPI-SMOOTH · C289 光滑非单射凸核与双阱的次数二](canonical/gppa_physical_local_index.md#gpi-kernel-rank) | limits → [GPI-ANALYTIC · C289 解析非单射单调核的环境次数为零](canonical/gppa_physical_local_index.md#gpi-kernel-rank) | 光滑非解析松弛允许局部非单射且核差环境次数为二。；**derived-checked** |
| E571 | [RDG-FULLPAIR · C287-v2 同模局部全对 RL 紧圆反例](canonical/rleb_dini_geometry.md#rdg-fullpair-v2) | limits → [TRS-FINITE · C02-v3 全部允许选择有限长度与局部收敛](canonical/true_residual_selection_rleb.md#trs-theorem) | 同一给定非 Dini 模给出局部同尺度全对 RL 上界，但 RLEB 半和兼容使用较小内部模；紧圆轨道仍无限长且聚点集为整圆。；**derived-checked** |
| E577 | [EPL-CHORD · C297 保持最小集的反向弦插值](canonical/exact_proximal_limit_sets.md#epl-chord) | conditional → [EPL-CLASS · C297 精确近端聚点集同维刻画](canonical/exact_proximal_limit_sets.md#epl-characterization) | Fokin 的同维曲线输入及真实强凸近端子问题；必要性由整段避聚点另证。；**derived-checked** |
| E578 | [EPL-CHORD · C297 保持最小集的反向弦插值](canonical/exact_proximal_limit_sets.md#epl-chord) ∧ [GHB-INFIMUM · C296 固定嵌入的直径预算下确界](canonical/gradient_holder_budget.md#ghb-infimum) | conditional → [EPL-BUDGET · C298 固定全局 Hölder 预算的近端轨道归约](canonical/exact_proximal_limit_sets.md#epl-budget) | 保精确弦的凸包围与距离外尾，严格大于直径预算。；**derived-checked** |
| E579 | [EPL-CLASS · C297 精确近端聚点集同维刻画](canonical/exact_proximal_limit_sets.md#epl-characterization) | conditional → [EPL-GD · C299 标准梯度下降聚点集刻画](canonical/exact_proximal_limit_sets.md#epl-gradient-descent) | 全局 Lipschitz 的 Moreau 梯度还原同一轨道，标准步长的必要性另证。；**derived-checked** |
| E581 | [QPD-WEIGHT · C302 非准解析的导数封闭内部权重](canonical/quasianalytic_proximal_dichotomy.md#qpd-weight) ∧ [EPL-CHORD · C297 保持最小集的反向弦插值](canonical/exact_proximal_limit_sets.md#epl-chord) | conditional → [QPD-REALIZE · C302 同一权重类的精确轨道实现](canonical/quasianalytic_proximal_dichotomy.md#qpd-realization) | 非准解析强对数凸总权重，解析精细逼近、局部全阶幅度与 Beurling 零延拓。；**derived-checked** |
| E582 | [QPD-REALIZE · C302 同一权重类的精确轨道实现](canonical/quasianalytic_proximal_dichotomy.md#qpd-realization) ∧ [EPL-CLASS · C297 精确近端聚点集同维刻画](canonical/exact_proximal_limit_sets.md#epl-characterization) | conditional → [QPD-DIVISION · C302 精确近端的准解析动力学分界](canonical/quasianalytic_proximal_dichotomy.md#qpd-dichotomy) | 准解析侧另用 RSW 与 KL；非平凡聚点集要求维数至少二。；**derived-checked** |

## 全局 Hölder–RL 结构

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E572 | [D03 · Cayley 表示](foundations.md#d03) ∧ [QCA-VARIANCE · C290 异质跨点容差的方差充要条件](canonical/quadratic_cross_approximation.md#qca-criterion) | conditional → [QCA-SHADOW · C291 有限维正反影子的最优 Jung 因子](canonical/quadratic_cross_approximation.md#qca-shadow) | 固定有限维、全对全尺度同参数 RL，C03 的同一收缩反演和正则单纯形达到。；**derived-checked** |
| E573 | [QCA-VARIANCE · C290 异质跨点容差的方差充要条件](canonical/quadratic_cross_approximation.md#qca-criterion) | conditional → [QCA-BUDGET · C292 有限全查询预算的精确复杂性](canonical/quadratic_cross_approximation.md#qca-complexity) | 有限有理数据、维数可变，Motzkin–Straus 与有理图嵌入；同站点预算另议。；**derived-checked** |
| E574 | [D03 · Cayley 表示](foundations.md#d03) ∧ [HMD-SELF · C293 Banach Hölder 位移的线性阶](canonical/holder_minimal_displacement.md#hmd-characteristic) | conditional → [HMD-RANGE · C294 满 Minty 输入原关系的最坏缺口](canonical/holder_minimal_displacement.md#hmd-range) | 实 Hilbert 凸投影，完整全域 Cayley 数据及自然尺度 R；位移是原值域和原定义域距离。；**derived-checked** |
| E575 | [D03 · Cayley 表示](foundations.md#d03) ∧ [GHB-TOPOLOGY · C295 三维 proper 临界集与梯度 RL](canonical/gradient_holder_budget.md#ghb-topology) | conditional → [GHB-INFIMUM · C296 固定嵌入的直径预算下确界](canonical/gradient_holder_budget.md#ghb-infimum) | 三维光滑 proper 临界集、固定步长与指数，保整个嵌入的凸邻域与投影极限。；**derived-checked** |
| E576 | [GHB-ENDPOINT · C296 光滑梯度端点的正反见证](canonical/gradient_holder_budget.md#ghb-endpoint) | limits → [GHB-INFIMUM · C296 固定嵌入的直径预算下确界](canonical/gradient_holder_budget.md#ghb-infimum) | 闭合预算可能达到或不达到；不反驳统一下确界。；**derived-checked** |
| E580 | [HMD-SELF · C293 Banach Hölder 位移的线性阶](canonical/holder_minimal_displacement.md#hmd-characteristic) | conditional → [HMD-FIXED · C301 固定 Hilbert 凸集与 Banach 单位球](canonical/holder_minimal_displacement.md#hmd-fixed) | 上界用空间包络；固定集下界另需 Lin–Sternfeld 与凸投影或径向截断。；**derived-checked** |

## PPA 非线性收缩

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E583 | [R01 · 一步能量、步长、输出界](rleb_ppa.md#r01) | conditional → [NG-PPA · C309 一般函数迭代 PPA 有限长度](canonical/ppa_nonlinear_gauge_and_coupled_obstruction.md#c309-theorem) | 若允许转移已独立验证 NG6 的距离模 Phi 与 B-加权尾 NG7–NG8，则 C309 给有限长度；R01 只提供现有一步证书，不能单独生产任意 Phi。；**derived-checked** |
| E716 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) ∧ [COV · 图块 coverage 与最近零点图](rleb_ppa.md#cov) | conditional → [PPA-HOLDER-DEFECT-FINITE-LENGTH · C399 输入距离幂次缺陷与 Hölder 真误差界的有限长度门](canonical/dd2_power_defect_finite_length.md#dd2-power-defect) | 有限维普通 PPA 的同一允许图，最近输入零锚的幂次缺陷与 Hölder 真误差界满足 C399 的相容门。实际步长平方吸收缺陷，再由同一步幂势控制有限前缀、尾长与点率。；**derived-checked** |

## PPA 耦合条件障碍

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E585 | [R01 · 一步能量、步长、输出界](rleb_ppa.md#r01) | limits → [TC-NOGO · C310 传统次单调性/MSR 不推出输出相对步长界](canonical/ppa_nonlinear_gauge_and_coupled_obstruction.md#c310-nogo) | 最大单调 F(y)=sgn(y)\|y\|^alpha 的旧条件不自动推出 (B)；这是辅助障碍，不是对 C312 严格扩张目标的否定。；**derived-checked** |
| E586 | [TC-CAND · 锚定扇区—相对平静性候选](canonical/ppa_nonlinear_gauge_and_coupled_obstruction.md#ptc) | conditional → [NG-PPA · C309 一般函数迭代 PPA 有限长度](canonical/ppa_nonlinear_gauge_and_coupled_obstruction.md#c309-theorem) | 若 TC1–TC3 的 (A)+(B) 在同一允许关系上成立，并将输出相对步长改写为输入模，则可调用 C309；自然算子类验证仍 open。；**candidate** |

## PPA 耦合条件严格扩张

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E587 | [C312-SG · C312 full-graph A+B 非传统次单调严格扩张](canonical/ppa_nonlinear_gauge_and_coupled_obstruction.md#c312-fullgraph) | conditional → [NG-PPA · C309 一般函数迭代 PPA 有限长度](canonical/ppa_nonlinear_gauge_and_coupled_obstruction.md#c309-theorem) | 完整单值 resolvent 的 A+B 直接给几何长度；full-graph 量词下仍保留线性 MSR，严格扩张是脱离传统次单调性。；**derived-checked** |

## 普通 PPA 整窗正则性弱化

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E588 | [GM-RL · 同图块一般模的全对条件](canonical/general_modulus_dynamics.md#gm-data) ∧ [GM-CMP · 一般模同尺度兼容与真残差域](canonical/general_modulus_dynamics.md#gm-one-step) | conditional → [RFA-K · C315 真线性次正则与条件性角度](canonical/rleb_residual_filtered_angle.md#rfa-theorem) | 在同一覆盖与最近零锚的普通 PPA 中，旧真残差 EB 和整窗兼容推出整个新包且保留收缩因子。；**derived-checked** |
| E589 | [RFA-K · C315 真线性次正则与条件性角度](canonical/rleb_residual_filtered_angle.md#rfa-theorem) ∧ [GM-RL · 同图块一般模的全对条件](canonical/general_modulus_dynamics.md#gm-data) ∧ [DIN · Dini 与全部几何采样等价](canonical/general_modulus_dynamics.md#gm-dini-length) ∧ [GM-LOC · Dini 连续长度预算与严格留域](canonical/general_modulus_dynamics.md#gm-dini-length) | conditional → [NG-PPA · C309 一般函数迭代 PPA 有限长度](canonical/ppa_nonlinear_gauge_and_coupled_obstruction.md#c309-theorem) | 同一近端关系覆盖全部允许输入，含最近零锚。新包给固定因子 η，既有 Dini 预算与严格留域给物理有限长度。；**derived-checked** |
| E590 | [RFA-STRICT · C315 完整图严格扩张](canonical/rleb_residual_filtered_angle.md#rfa-strict) | refutes → [GM-CMP · 一般模同尺度兼容与真残差域](canonical/general_modulus_dynamics.md#gm-one-step) | 完整 Hölder 例满足整个新包，但任何有效共同 RL 模和任何原点缩窗都不能恢复旧整窗兼容。；**derived-checked** |
| E591 | [RFA-BARE · F105 裸 GMSR 与整窗兼容的区别](canonical/rleb_residual_filtered_angle.md#rfa-boundary) | limits → [RFA-K · C315 真线性次正则与条件性角度](canonical/rleb_residual_filtered_angle.md#rfa-theorem) | 若允许任意误差界模且没有兼容要求，裸 GMSR 不推出 LMSR；反向不可能构造带 LMSR 而无任意模 EB 的例子。；**derived-checked** |
| E592 | [RFA-K · C315 真线性次正则与条件性角度](canonical/rleb_residual_filtered_angle.md#rfa-theorem) ∧ [GM-RL · 同图块一般模的全对条件](canonical/general_modulus_dynamics.md#gm-data) ∧ [DIN · Dini 与全部几何采样等价](canonical/general_modulus_dynamics.md#gm-dini-length) ∧ [GM-LOC · Dini 连续长度预算与严格留域](canonical/general_modulus_dynamics.md#gm-dini-length) | conditional → [UJC-LENGTH · C277全部政策留域及物理有限长度](canonical/unified_ppa_joint_certificates.md#ujc-state-theorem) | 完整普通 PPA 的 C315 证明是 C277 的双标签证书特例：残差标尺或最近零锚耗散，且共用 Dini 势。C315 的完整严格例也可由 C277 仿射目标法向证书直接认证。；**derived-checked** |

## 普通 PPA 的 A/B 必要性

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E593 | [AB-A · C318 输入窗上的距离收缩 A](canonical/ppa_ab_necessary_bounds.md#ab-scope) ∧ [AB-B · C318 一般模输入距步长界 B](canonical/ppa_ab_necessary_bounds.md#ab-scope) | implies → [AB-GEO · C318 A+B 的锐标量一步域与覆盖边界](canonical/ppa_ab_necessary_bounds.md#ab-geometry) | 同一允许步的精确标量域。只有覆盖的输入尺度才强制 H(t)≥(1−κ)t。整体整管可行的反向由完整关系实现。；**derived-checked** |
| E594 | [AB-A · C318 输入窗上的距离收缩 A](canonical/ppa_ab_necessary_bounds.md#ab-scope) | conditional → [AB-MS · C318 选中图值与完整真残差的锐界](canonical/ppa_ab_necessary_bounds.md#ab-residual) | 逐受检步强制对所选值的线性界；整输入管上完整反向纤维的短图值被覆盖时，对 d(y)≤κR 得到同常数真残差界。；**derived-checked** |
| E595 | [AB-A · C318 输入窗上的距离收缩 A](canonical/ppa_ab_necessary_bounds.md#ab-scope) ∧ [AB-B · C318 一般模输入距步长界 B](canonical/ppa_ab_necessary_bounds.md#ab-scope) | conditional → [AB-SHARP · C318 完整三角近端达到一般模尾长预算](canonical/ppa_ab_necessary_bounds.md#ab-length) | 固定 κ 和一般非减模，若所有正尺度可行，存在同一完整单值双射近端饱和每步及每尾；Dini 恰是全类统一有限长度门。；**derived-checked** |
| E596 | [AB-SHARP · C318 完整三角近端达到一般模尾长预算](canonical/ppa_ab_necessary_bounds.md#ab-length) | conditional → [AB-CLUSTER · C318 非 Dini 时紧零集的距离收缩与有界不收敛](canonical/ppa_ab_necessary_bounds.md#ab-clusters) | 沿用同一个切向步幅，非 Dini 时在紧单位圆的局部整环上实现全圆聚点集。原算子由完整预解图反推。；**derived-checked** |
| E597 | [AB-A · C318 输入窗上的距离收缩 A](canonical/ppa_ab_necessary_bounds.md#ab-scope) ∧ [AB-B · C318 一般模输入距步长界 B](canonical/ppa_ab_necessary_bounds.md#ab-scope) | conditional → [AB-OUT · C318 恢复统一输出相对步长界的精确判据](canonical/ppa_ab_necessary_bounds.md#ab-output) | 固定可行距离窗，统一输出相对步长界当且仅当 sup H(t)/t<1；径向完整图提供失败或锐常数。；**derived-checked** |

## 普通 PPA 的两步净位移与方向残差

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E598 | [TD-OLD · 旧普通 RLEB 的同窗结构与 Dini 基线](canonical/ppa_two_step_and_directional_residual.md#td-combined) | implies → [TD-PAIR · C319 两步净位移势](canonical/ppa_two_step_and_directional_residual.md#td-cancellation) | 保留同一锚定模与全部允许步。旧 Θ_H 给两步势，初值预算相同。；**derived-checked** |
| E599 | [AB-A · C318 输入窗上的距离收缩 A](canonical/ppa_ab_necessary_bounds.md#ab-scope) ∧ [AB-B · C318 一般模输入距步长界 B](canonical/ppa_ab_necessary_bounds.md#ab-scope) ∧ [TD-PAIR · C319 两步净位移势](canonical/ppa_two_step_and_directional_residual.md#td-cancellation) | conditional → [TD-CONV · C319 两步尾与普通 PPA 点收敛](canonical/ppa_two_step_and_directional_residual.md#td-cancellation) | 覆盖和严格留域预算给全部轨道的奇偶弦长预算、共同极限和原点误差。；**derived-checked** |
| E600 | [TD-OLD · 旧普通 RLEB 的同窗结构与 Dini 基线](canonical/ppa_two_step_and_directional_residual.md#td-combined) | implies → [TD-DIRECTION · C320 方向保真的图值包络](canonical/ppa_two_step_and_directional_residual.md#td-directional) | 同一旧径向球供方向包络；此蕴含即使只保留结构部分也成立。；**derived-checked** |
| E601 | [TD-DIRECTION · C320 方向保真的图值包络](canonical/ppa_two_step_and_directional_residual.md#td-directional) | implies → [AB-GEO · C318 A+B 的锐标量一步域与覆盖边界](canonical/ppa_ab_necessary_bounds.md#ab-geometry) | 保留同窗 P1、P2、P3，经原图值包络得 A+B 和一步域。；**derived-checked** |
| E602 | [TD-DIRECTION · C320 方向保真的图值包络](canonical/ppa_two_step_and_directional_residual.md#td-directional) ∧ [TD-PAIR · C319 两步净位移势](canonical/ppa_two_step_and_directional_residual.md#td-cancellation) | implies → [TD-M · C319/C320 合取中间条件](canonical/ppa_two_step_and_directional_residual.md#td-combined) | 两个条件同时满足。对同一 Dini 基线两个结构蕴含严格，亦容许非 Dini 时的点收敛。；**derived-checked** |
| E603 | [TD-COMMON · 同一个单步结构下的三类轨道](canonical/ppa_two_step_and_directional_residual.md#td-common-contract) | limits → [TD-PAIR · C319 两步净位移势](canonical/ppa_two_step_and_directional_residual.md#td-cancellation) | 相同 A+B、锚定 RL、真残差和兼容的交替图与同向图给不同结论；单步标量无法推出两步势。；**derived-checked** |
| E604 | [TD-COMMON · 同一个单步结构下的三类轨道](canonical/ppa_two_step_and_directional_residual.md#td-common-contract) | conditional → [TD-FAST · C317-v2 非 Dini 下的真实一步有限长度](canonical/ppa_two_step_and_directional_residual.md#td-common-contract) | 快速实际法向收缩使一步势支付全部位移；对严格增的任意非 Dini 高度可另构造可和采样。；**derived-checked** |

## 原图值凸包与先行误差界比较

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E605 | [TD-DIRECTION · C320 方向保真的图值包络](canonical/ppa_two_step_and_directional_residual.md#td-directional) | equivalence → [TD-SUPPORT · C321 可达图值凸包的支持方向判据](audit/C320_MANUSCRIPT_AND_PRIOR_ART_2026-11-18.md#m-support) | 在同一 P2 下以最小对称闭凸包检验，对每个坏输出的每个完整图值均要求存在严格支持分离方向。；**derived-checked** |
| E606 | [TD-DIRECTION · C320 方向保真的图值包络](canonical/ppa_two_step_and_directional_residual.md#td-directional) | equivalence → [TD-GAUGE · C321 最小图值集合的非径向残差等价](audit/C320_MANUSCRIPT_AND_PRIOR_ART_2026-11-18.md#m-gauge) | 对每个输出的完整纤维取进入尺度下确界，不要求达到；不自动满足已知 g-次正则判据的附加假设。；**derived-checked** |
| E607 | [TD-PROJECTION · C321 完整图值包络超出固定线性观察](audit/C320_MANUSCRIPT_AND_PRIOR_ART_2026-11-18.md#m-beyond-projection) | limits → [TD-DIRECTION · C320 方向保真的图值包络](canonical/ppa_two_step_and_directional_residual.md#td-directional) | 原普通 PPA 的完整局部预解式保持，窗外支令每个固定线性观察的全纤维误差界或兼容失败而可达图值集合条件成立。；**derived-checked** |

## 原对齐算子及光滑横向检验

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E608 | [NAT-ALIGN · C322 全隐式原对齐场的全根存在与耗散](canonical/ppa_native_alignment_and_transverse_test.md#native-alignment) | conditional → [NAT-KERNEL · C322 全初值收敛的锐通信核边界](canonical/ppa_native_alignment_and_transverse_test.md#native-sharp) | 固定步长和任意允许根：正的非增通信核在无穷远不可积，当且仅当所有初值的完整轨道有限长收敛。；**derived-checked** |
| E609 | [NAT-ALIGN · C322 全隐式原对齐场的全根存在与耗散](canonical/ppa_native_alignment_and_transverse_test.md#native-alignment) | conditional → [TD-DIRECTION · C320 方向保真的图值包络](canonical/ppa_two_step_and_directional_residual.md#td-directional) | 任一有界输入位置直径及速度窗。对原完整图，位置图值分量正好读出输出速度。；**derived-checked** |
| E610 | [NAT-BALL · C322 原对齐场击破最紧残差球](canonical/ppa_native_alignment_and_transverse_test.md#native-strict) | refutes → [TD-OLD · 旧普通 RLEB 的同窗结构与 Dini 基线](canonical/ppa_two_step_and_directional_residual.md#td-combined) | 同一个原 Cucker–Smale 场、固定步长和局部完整窗。即使原欧氏球缩到恰覆盖实际图值，标量逆像认证也失败。；**derived-checked** |
| E611 | [NAT-TRANSVERSE · C323 光滑零流形的横向最小奇异值门](canonical/ppa_native_alignment_and_transverse_test.md#native-transverse) | conditional → [TD-DIRECTION · C320 方向保真的图值包络](canonical/ppa_two_step_and_directional_residual.md#td-directional) | 光滑原算子与零流形上的局部全部根，横向最小奇异值严格大于 1。未截断完整纤维须另核远根。；**derived-checked** |
| E612 | [NAT-TRANSVERSE · C323 光滑零流形的横向最小奇异值门](canonical/ppa_native_alignment_and_transverse_test.md#native-transverse) | sharpness → [NAT-SCALE · C323 三层锐因子与两次标量化损失](canonical/ppa_native_alignment_and_transverse_test.md#native-hierarchy) | 在同一局部全部根范围中，三种方法的充分收缩因子有明确的锐下确界。；**derived-checked** |

## 普通 PPA 的单调性与正则性共同结构

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E613 | [MOTHER-GAP · 移位的原图 Fitzpatrick 间隙](canonical/graph_gap_monotonicity_regularity.md#gap-two-slices) | equivalence → [MOTHER-GAPSIGN · C324 图上零值等价于弱单调](canonical/graph_gap_monotonicity_regularity.md#gap-two-slices) | 同一有限维完整图块。对每个 a≥0，图上间隙恒零当且仅当全对弱单调系数 a/2；a=0 为单调。；**derived-checked** |
| E614 | [MOTHER-GAP · 移位的原图 Fitzpatrick 间隙](canonical/graph_gap_monotonicity_regularity.md#gap-two-slices) ∧ [MOTHER-GAPSIGN · C324 图上零值等价于弱单调](canonical/graph_gap_monotonicity_regularity.md#gap-two-slices) | conditional → [MOTHER-GAPREG · C324 同一间隙的度量正则增长](canonical/graph_gap_monotonicity_regularity.md#gap-varying-target) | 以较小系数 β 认证图上符号且 2β<a<2/λ。统一切片增长推出同窗度量正则不等式；反向需同域误差界、非空目标纤维及位于 D 的扰动近端见证。；**derived-checked** |
| E615 | [MOTHER-GAPFAIL · F110 相同零残差切片的相反近端动力学](canonical/graph_gap_monotonicity_regularity.md#gap-obstruction) | limits → [MOTHER-GAPREG · C324 同一间隙的度量正则增长](canonical/graph_gap_monotonicity_regularity.md#gap-varying-target) | 相同的零截面增长及共同二次弱单调不足以判定非势原 PPA 的吸引；不否定增长与正则的同窗转换。；**derived-checked** |
| E616 | [MOTHER-SUPPORT · 小图值控制函数支撑的曲率亏损](topics/common_structure/energy.md#support-kl-gmsr) | implies → [MOTHER-SUPMON · C325 小图值次单调与共同最低水平](topics/common_structure/energy.md#support-sharp) | 适用于完整 limiting 次微分的小值图，每对交换给两点亏损；α>0 时零值支持给共同局部最低水平。；**derived-checked** |
| E617 | [MOTHER-SUPPORT · 小图值控制函数支撑的曲率亏损](topics/common_structure/energy.md#support-kl-gmsr) ∧ [MOTHER-SUPEB · 真残差对距离的指定幂误差界](topics/common_structure/energy.md#support-sharp) | conditional → [MOTHER-SUPKL · C325 理想 KL 指数及精确阈值](topics/common_structure/energy.md#support-sharp) | 亏损 γ\|\|v\|\|^α，真误差界 d^q≤Kr。α≥max(0,1−1/q) 得理想 q/(q+1)；低于阈值的最佳幂与反例见 C325。；**derived-checked** |
| E618 | [MOTHER-SUPPORT · 小图值控制函数支撑的曲率亏损](topics/common_structure/energy.md#support-kl-gmsr) ∧ [MOTHER-SUPKL · C325 理想 KL 指数及精确阈值](topics/common_structure/energy.md#support-sharp) | conditional → [MOTHER-SUPEB · 真残差对距离的指定幂误差界](topics/common_structure/energy.md#support-sharp) | 精确使用理想 q/(q+1) 的 KL；在同一结构下任意 α>0，先移到子水平距离，再缩窗到完整真残差。；**derived-checked** |
| E619 | [MOTHER-MOVING · C326 活动零锚图弦判别局部线性次正则](topics/common_structure/geometry.md#bridge-moving) | conditional → [AB-MS · C318 选中图值与完整真残差的锐界](canonical/ppa_ab_necessary_bounds.md#ab-residual) | 有限维同一完整闭图，原点各尺度的活动锚归一化弦无水平单位方向，当且仅当真残差线性次正则。非光滑图芽不含远端根信息。；**derived-checked** |
| E620 | [MOTHER-CURVED · C327 曲复合完整 PPA 与方向残差严格分离](topics/common_structure/energy.md#support-curved-c320) | refutes → [TD-DIRECTION · C320 方向保真的图值包络](canonical/ppa_two_step_and_directional_residual.md#td-directional) | 同一弯曲且非光滑原算子、步长 1/2、任意小窗。原 PPA 有限长，C320 对所有 κ<1 的对称图值排除失败；只反驳该应用的认证。；**derived-checked** |
| E621 | [MOTHER-ANGLE · 上半平面零锚法向角度凸包](topics/common_structure/angle.md#bridge-angle) | conditional → [AB-A · C318 输入窗上的距离收缩 A](canonical/ppa_ab_necessary_bounds.md#ab-scope) | 平仿射零集在所有原根上有统一法向角分离，并独立处理零输出和覆盖。曲目标另用共同管的定量曲率误差。；**derived-checked** |
| E622 | [MOTHER-ANGLE · 上半平面零锚法向角度凸包](topics/common_structure/angle.md#bridge-angle) | limits → [TD-DIRECTION · C320 方向保真的图值包络](canonical/ppa_two_step_and_directional_residual.md#td-directional) | 角度证书和 C320 互不蕴含。具体双旋转例的逆像在 6t/5，对任何 κ<1 失败，反向例使用满足旧 RLEB 的实双支。；**derived-checked** |
| E623 | [MOTHER-SUPMON · C325 小图值次单调与共同最低水平](topics/common_structure/energy.md#support-sharp) ∧ [MOTHER-GAPREG · C324 同一间隙的度量正则增长](canonical/graph_gap_monotonicity_regularity.md#gap-varying-target) ∧ [MOTHER-MOVING · C326 活动零锚图弦判别局部线性次正则](topics/common_structure/geometry.md#bridge-moving) ∧ [MOTHER-GAPFAIL · F110 相同零残差切片的相反近端动力学](canonical/graph_gap_monotonicity_regularity.md#gap-obstruction) | open → [MOTHER-OPEN · 单调性与正则性的统一结构仍开放，C351任务验收撤回](topics/common_structure/README.md#mother-question) | 在同一非势、一般允许多值的原图中证明有独立信息的跨支关系，并保真 PPA 方向及所有原根；这些已证子类没有合取出一般 M。；**open** |
| E624 | [MOTHER-SUPMON · C325 小图值次单调与共同最低水平](topics/common_structure/energy.md#support-sharp) ∧ [MOTHER-CRITICAL · C328 候选：非势全对曲率的近端临界分界](topics/common_structure/critical_graph.md#critical-graph) | open → [MOTHER-OPEN · 单调性与正则性的统一结构仍开放，C351任务验收撤回](topics/common_structure/README.md#mother-question) | 用图值曲率连接原图与原近端；旋转平台候选排除无小常数的临界类。剩余 q=2、α=1 且严格平方下降的点收敛，以及一般母结构。；**open** |
| E625 | [MOTHER-FITZ · C329 全图二次移位 Fitzpatrick 母面桥](topics/common_structure/mother_fitzpatrick_bridge.md#mother) | conditional → [AB-A · C318 输入窗上的距离收缩 A](canonical/ppa_ab_necessary_bounds.md#ab-scope) | 完整图块弱单调、真残差线性次正则、FullCov、锚留域、lambda beta<1/2、lambda>2 beta K^2 时，同一近端弦给 A。；**derived-checked** |
| E626 | [MOTHER-FITZ · C329 全图二次移位 Fitzpatrick 母面桥](topics/common_structure/mother_fitzpatrick_bridge.md#mother) | conditional → [AB-B · C318 一般模输入距步长界 B](canonical/ppa_ab_necessary_bounds.md#ab-scope) | 同一参数窗的平方恒等式给输入距离步界，并与几何收缩合成有限长度和点收敛；输出相对步界不随之得到。；**derived-checked** |
| E627 | [MOTHER-FITZ · C329 全图二次移位 Fitzpatrick 母面桥](topics/common_structure/mother_fitzpatrick_bridge.md#mother) | conditional → [MOTHER-GAPREG · C324 同一间隙的度量正则增长](canonical/graph_gap_monotonicity_regularity.md#gap-varying-target) | 母面零锚截面在根覆盖下给 C324 正则增长桥的同一常数版本，并向 F=B(y)T(Cy) 传递完整零集、残差和 CB(y) 定向功。；**derived-checked** |
| E628 | [MOTHER-FITZ · C329 全图二次移位 Fitzpatrick 母面桥](topics/common_structure/mother_fitzpatrick_bridge.md#mother) ∧ [MOTHER-GAPFAIL · F110 相同零残差切片的相反近端动力学](canonical/graph_gap_monotonicity_regularity.md#gap-obstruction) | limits → [MOTHER-OPEN · 单调性与正则性的统一结构仍开放，C351任务验收撤回](topics/common_structure/README.md#mother-question) | 全双变量母面桥闭合一个窄的非势子类，但相同零截面仍不足以得到一般原图动力学；一般观察核、临界 q=2 alpha=1 和外部先行性仍开放。；**derived-checked** |
| E629 | [MOTHER-CRITICAL · C328 候选：非势全对曲率的近端临界分界](topics/common_structure/critical_graph.md#critical-graph) ∧ [MOTHER-REACH · C330 临界 q=2 alpha=1 的 reach 子类点收敛](topics/common_structure/critical_q2_reach.md#critical-q2-reach) | limits → [MOTHER-OPEN · 单调性与正则性的统一结构仍开放，C351任务验收撤回](topics/common_structure/README.md#mother-question) | 正 reach 子类在严格平方下降下点收敛，但一般闭非孤立零集仍缺切向投影估计；该子类不证明物理有限长度。；**derived-checked** |
| E630 | [MOTHER-FITZ · C329 全图二次移位 Fitzpatrick 母面桥](topics/common_structure/mother_fitzpatrick_bridge.md#mother) | conditional → [MOTHER-Q2AMP · q=2 间隙振幅截面](topics/common_structure/q2_gap_amplitude.md#q2-gap-amplitude) | 同一零锚间隙取平方根后，二次增长与 d²≤K_EB r_F 在图值帽和完整 PPA 覆盖下双向传递；临界 value-weighted 曲率仍需额外方向/锚门。；**derived-checked** |
| E631 | [MOTHER-FITZ · C329 全图二次移位 Fitzpatrick 母面桥](topics/common_structure/mother_fitzpatrick_bridge.md#mother) | conditional → [MOTHER-MONOTONE · C332 beta=0 单调边界的任意闭零集点收敛](topics/common_structure/mother_fitzpatrick_bridge.md#mother) | value-weighted 曲率为零时，完整单调 PPA 的 firm Fejer 恒等式给任意闭零集的点收敛和平方步和；q=2 EB 只作残差接口。；**derived-checked** |
| E632 | [MOTHER-RL-SHIFT · C333 固定输出位移惩罚的同弦障碍](topics/common_structure/nonlinear_rl_bridge.md#rl-shift-obstruction) | limits → [MOTHER-FITZ · C329 全图二次移位 Fitzpatrick 母面桥](topics/common_structure/mother_fitzpatrick_bridge.md#mother) | 原平方根 RLEB 例。固定输出位移惩罚在原零点平坦即排除由同一近端弦提供统一正二次下界。；**derived-checked** |
| E633 | [MOTHER-RL-TUBE · C334 原非线性反射模的真残差转接](topics/common_structure/nonlinear_rl_bridge.md#rl-tube) | conditional → [MOTHER-RL-EB · C334 图宽度增长到真误差界](topics/common_structure/nonlinear_rl_bridge.md#rl-tube) | 同一全对一般模、真纤维近极小图值覆盖及根见证。反向用原 EB 和 H 复合。变化右端时所有估计在同一窗口统一量化。；**derived-checked** |
| E634 | [MOTHER-RL-LOSS · C335 原 RLEB 中图宽度的锐幂损失](topics/common_structure/nonlinear_rl_bridge.md#rl-tube-sharp) | limits → [MOTHER-RL-TUBE · C334 原非线性反射模的真残差转接](topics/common_structure/nonlinear_rl_bridge.md#rl-tube) | 同一完整 Hölder–RLEB 算子旧兼容成立，标量宽度的最优幂由真残差的 1/γ 变为 γ。；**derived-checked** |
| E635 | [MOTHER-RL-TUBE · C334 原非线性反射模的真残差转接](topics/common_structure/nonlinear_rl_bridge.md#rl-tube) ∧ [MOTHER-RL-LOSS · C335 原 RLEB 中图宽度的锐幂损失](topics/common_structure/nonlinear_rl_bridge.md#rl-tube-sharp) | open → [MOTHER-OPEN · 单调性与正则性的统一结构仍开放，C351任务验收撤回](topics/common_structure/README.md#mother-question) | 保留共同图值扰动的方向，以及不强化到全对单值的最近零锚原 RLEB 转接，仍无一般完成。；**open** |
| E636 | [MOTHER-RL-TUBE · C334 原非线性反射模的真残差转接](topics/common_structure/nonlinear_rl_bridge.md#rl-tube) | conditional → [MOTHER-RL-VEC · C336 同原 Hölder 模的向量真残差判据](topics/common_structure/nonlinear_rl_bridge.md#rl-directional-completions) | 改为同一个向量在两个坐标作相反扰动；用全尺度同一 Hölder 扩张精确实现每个可加入图点。；**derived-checked** |
| E637 | [MOTHER-RL-ANCHOR · C337 最近零锚多值图的小余量加入障碍](topics/common_structure/nonlinear_rl_bridge.md#rl-anchor-independence) | limits → [MOTHER-RL-VEC · C336 同原 Hölder 模的向量真残差判据](topics/common_structure/nonlinear_rl_bridge.md#rl-directional-completions) | 最近零锚不含跨输入比较，ω(t)>t 处可加入任意小的非零图值，不存在全类正的真残差下界。；**derived-checked** |
| E638 | [MOTHER-RL-FINITE · C338 有限数据不能强制 Hölder 近端收缩](topics/common_structure/nonlinear_rl_bridge.md#rl-finite-obstruction) | limits → [MOTHER-RL-VEC · C336 同原 Hölder 模的向量真残差判据](topics/common_structure/nonlinear_rl_bridge.md#rl-directional-completions) | 任意固定有限原 Hölder 数据存在保持同模的完全延拓，任意小输入尺度破坏 A，并排除 q>1 的真残差幂。；**derived-checked** |
| E639 | [MOTHER-RL-SET · C339 多值 Hausdorff 反射的长支障碍](topics/common_structure/nonlinear_rl_bridge.md#rl-multivalued-observation) | conditional → [MOTHER-RL-EB · C334 图宽度增长到真误差界](topics/common_structure/nonlinear_rl_bridge.md#rl-tube) | 同一 ω 的 Hausdorff 反射版用完整紧纤维转接真残差。逆向只使用最短支、全部输出结论须单独审查。；**derived-checked** |
| E640 | [MOTHER-RL-VEC · C336 同原 Hölder 模的向量真残差判据](topics/common_structure/nonlinear_rl_bridge.md#rl-directional-completions) ∧ [MOTHER-RL-ANCHOR · C337 最近零锚多值图的小余量加入障碍](topics/common_structure/nonlinear_rl_bridge.md#rl-anchor-independence) ∧ [MOTHER-RL-SET · C339 多值 Hausdorff 反射的长支障碍](topics/common_structure/nonlinear_rl_bridge.md#rl-multivalued-observation) | open → [MOTHER-OPEN · 单调性与正则性的统一结构仍开放，C351任务验收撤回](topics/common_structure/README.md#mother-question) | 保持真正一般非线性模和最近锚完整多值量词，须同时排除未许可小值和漏检长支。；**open** |
| E641 | [NAT-ALIGN · C322 全隐式原对齐场的全根存在与耗散](canonical/ppa_native_alignment_and_transverse_test.md#native-alignment) ∧ [TD-CONV · C319 两步尾与普通 PPA 点收敛](canonical/ppa_two_step_and_directional_residual.md#td-cancellation) ∧ [MOTHER-RL-TUBE · C334 原非线性反射模的真残差转接](topics/common_structure/nonlinear_rl_bridge.md#rl-tube) | open → [W-PPA-EXISTS · C341–C342：共同 M 的原 RLEB 与极大单调最低覆盖](audit/COMMON_STRUCTURE_M_ACCEPTANCE_2026-11-18.md#m-acceptance) | 同一原算法。指定的单调结构、正则性和各自的参数窗须分别导入一个可复用证书。最低量词是对认证初值存在可无限拼接的收敛原轨道；这些见证只作研究入口。；**open** |
| E642 | [LT-BALL-OBSTRUCTION · C340 全部 LT 前提下的唯一根离球反例](topics/common_structure/lt_ball_localization_obstruction.md#lt-ball-counterexample) | refutes → [LT-BALL-PRINTED · LT Theorem 2 印刷的同球根覆盖（已反驳）](topics/common_structure/lt_ball_localization_obstruction.md#lt-ball-counterexample) | 固定完整 F(a,b)=(-b/2,b)、lambda=1、S=实轴；全部 Assumption 2 和原严格参数门成立，但任意同半径欧氏球均有唯一根离球。只反驳该局部化量词；实际轨道全局收敛，不反驳 LT 图结构或改域后的收敛。；**derived-checked** |
| E643 | [CA-RLEB · C341 投稿一般非线性 RLEB 原预算完整导入](topics/common_structure/compensated_anchor_convergence.md#ca-rleb) | sufficient → [CA-OBJECT · C341 静态补偿锚距条件 M003-v2](topics/common_structure/compensated_anchor_convergence.md#ca-definition) | 同一投稿 P1–P4、完整真残差、原 ω/λ/F/S 与原严格 Θ 初值预算；静态域以 Θ 留域，h=2Θ 只支付锚距，全部原允许根保留。；**derived-checked** |
| E644 | [CA-MONOTONE · C341 有限维极大单调的全部正固定步长导入](topics/common_structure/compensated_anchor_convergence.md#ca-monotone) | sufficient → [CA-OBJECT · C341 静态补偿锚距条件 M003-v2](topics/common_structure/compensated_anchor_convergence.md#ca-definition) | 有限维极大单调 F、S 为完整非空零集、每个固定 λ>0；Minty 给完整根，闭图给有界窗真正则，D=X,h=0。退化全零图只提供驻点，不充当非平凡见证。；**derived-checked** |
| E645 | [CA-OBJECT · C341 静态补偿锚距条件 M003-v2](topics/common_structure/compensated_anchor_convergence.md#ca-definition) | implies → [CA-DYNAMICS · C341 可无限续接与原点列收敛、平方步长可和](topics/common_structure/compensated_anchor_convergence.md#ca-definition) | 保留静态覆盖、不变原根子关系、h(0+)=h(0)=0 及完整残差的有界输出识别；每条所选轨道无限续接并点收敛，未选完整根不在结论内。；**derived-checked** |
| E646 | [CA-OBJECT · C341 静态补偿锚距条件 M003-v2](topics/common_structure/compensated_anchor_convergence.md#ca-definition) | conditional → [CA-AFFINE · C341 仿射零集的切向绝对输运预算](topics/common_structure/compensated_anchor_convergence.md#ca-affine) | 另外限定 S=p0+V 为正维仿射空间；无穷零锚提取 L≥\|\|P_V(y−x)\|\|，从而切向绝对总长≤h(d(z))。不对一般闭 S 自动调用。；**derived-checked** |
| E647 | [CA-SHARP · C342 旋转漂移族的实际收敛与证书双门](topics/common_structure/compensated_anchor_convergence.md#ca-sharp) | sharpness → [CA-OBJECT · C341 静态补偿锚距条件 M003-v2](topics/common_structure/compensated_anchor_convergence.md#ca-definition) | 固定原旋转漂移图、λ=1、c>0、θ=π/√2、完整零轴；非解初值可认证 iff β>α 且 α<2，实际点收敛仅需 β>α。遗漏区不等于发散。；**derived-checked** |
| E648 | [CA-RLEB · C341 投稿一般非线性 RLEB 原预算完整导入](topics/common_structure/compensated_anchor_convergence.md#ca-rleb) ∧ [CA-MONOTONE · C341 有限维极大单调的全部正固定步长导入](topics/common_structure/compensated_anchor_convergence.md#ca-monotone) ∧ [CA-DYNAMICS · C341 可无限续接与原点列收敛、平方步长可和](topics/common_structure/compensated_anchor_convergence.md#ca-definition) ∧ [CA-SHARP · C342 旋转漂移族的实际收敛与证书双门](topics/common_structure/compensated_anchor_convergence.md#ca-sharp) | implies → [W-PPA-EXISTS · C341–C342：共同 M 的原 RLEB 与极大单调最低覆盖](audit/COMMON_STRUCTURE_M_ACCEPTANCE_2026-11-18.md#m-acceptance) | 按原 G1–G7 最低两行验收：同模原 RLEB 与不同参数机制的极大单调基准、共同原轨道证明、同图严格增量均齐备；不扩称尚未导入的组合或公开先行性。；**derived-checked** |
| E649 | [CA-OBJECT · C341 静态补偿锚距条件 M003-v2](topics/common_structure/compensated_anchor_convergence.md#ca-definition) | open → [MOTHER-OPEN · 单调性与正则性的统一结构仍开放，C351任务验收撤回](topics/common_structure/README.md#mother-question) | C341 的两条导入共用收敛证书；一般共同结构仍开放，共同收敛后端不足以完成任务。后续按现行提示词寻找两类性质的独立共同内容。；**open** |
| E650 | [CA-RESIDUAL-OBSTRUCTION · F113 点态非零残差不能替代有界窗识别](topics/common_structure/compensated_anchor_convergence.md#ca-attacks) | limits → [CA-OBJECT · C341 静态补偿锚距条件 M003-v2](topics/common_structure/compensated_anchor_convergence.md#ca-definition) | 原根不变覆盖和零补偿支付加每点正残差仍不能保证目标收敛；D=(1,2] 上唯一根 (x+1)/2 趋1而目标为0。必须保留有界序列真正则识别或独立替代。；**derived-checked** |
| E651 | [CA-LIFT-CANDIDATE · C343 候选：增维真残差锚距及仿射积分门](topics/common_structure/lifted_residual_distance.md#lrd-definition) ∧ [CA-FINITE-CANDIDATE · C344 候选：有限零锚分点与原图功预算](topics/common_structure/finite_anchor_convergence.md#finite-anchor-candidate) | open → [MOTHER-OPEN · 单调性与正则性的统一结构仍开放，C351任务验收撤回](topics/common_structure/README.md#mother-question) | 两份不同静态候选有完整试证，但各自独立 G1–G7 未闭；不可因它们的作者审过 C341 就提升自身，也不可默认为与 M003-v2 等价。；**open** |
| E652 | [FR-DATA · C345 同一完整残差与逐图值最近输入零锚](topics/common_structure/fiber_reflection_rigidity.md#fiber-rigidity) | implies → [FR-RIGIDITY · C345 反射模与真残差共同限制纤维方向及零锚差](topics/common_structure/fiber_reflection_rigidity.md#fiber-two-values) | 同一输出y的每条受检真实图值各有其最近输入零锚；完整r_F(y)的共同下界控制最优加权反射球的余量及两锚差，不凸化原纤维。；**derived-checked** |
| E653 | [FR-RIGIDITY · C345 反射模与真残差共同限制纤维方向及零锚差](topics/common_structure/fiber_reflection_rigidity.md#fiber-two-values) | open → [MOTHER-OPEN · 单调性与正则性的统一结构仍开放，C351任务验收撤回](topics/common_structure/README.md#mother-question) | 跨图值方向约束尚未承担原PPA参数相容或下降；只丢去位置项即回到旧半和界，不是本次M完成。；**open** |
| E654 | [RG-OBJECT · C346 原允许图的固定输出回返缺口](topics/common_structure/return_gap_and_loop_reduction.md#return-residual) | conditional → [RG-RESIDUAL · C346 全锚平方耗散下回返缺口与完整残差转接](topics/common_structure/return_gap_and_loop_reduction.md#return-residual) | 每条允许原边对所有零锚有固定正系数平方耗散，得到完整残差的回返下界；反向上界另需完整纤维近极小值可作允许原边。；**derived-checked** |
| E655 | [CA-OBJECT · C341 静态补偿锚距条件 M003-v2](topics/common_structure/compensated_anchor_convergence.md#ca-definition) | conditional → [RG-LOOP-REDUCTION · C346 连续补偿耗散推出周期无关同锚误差界](topics/common_structure/return_gap_and_loop_reduction.md#loop-reduction) | 补偿h在全部受检距离闭窗连续，末输出完整残差有统一零识别；对任意周期、所有实际允许边和留在工作窗的单接缝扰动，得到同一零锚的统一误差模。平方耗散可取任意固定正系数。；**derived-checked** |
| E656 | [RG-LOOP-REDUCTION · C346 连续补偿耗散推出周期无关同锚误差界](topics/common_structure/return_gap_and_loop_reduction.md#loop-reduction) | limits → [MOTHER-OPEN · 单调性与正则性的统一结构仍开放，C351任务验收撤回](topics/common_structure/README.md#mother-question) | 该循环条件在原一般RLEB行可由既有下降之后的连续补偿推出；此导入不能充当新的共同参数相容及方向恢复证明。；**derived-checked** |
| E657 | [RG-RESIDUAL · C346 全锚平方耗散下回返缺口与完整残差转接](topics/common_structure/return_gap_and_loop_reduction.md#return-residual) | open → [MOTHER-OPEN · 单调性与正则性的统一结构仍开放，C351任务验收撤回](topics/common_structure/README.md#mother-question) | 全锚平方耗散下正则转接已闭；原最近输入锚的一般非线性反射前件与回返条件的方向反向等价仍未证明。；**open** |
| E658 | [FC-COMPLETION · C347 固定全部原RLEB数据的保残差最大补全](topics/common_structure/residual_preserving_fiber_completion.md#residual-preserving-completion) | implies → [FC-DIRECTION · C347 完整低范数功与倾斜残差的同时下包络](topics/common_structure/residual_preserving_fiber_completion.md#completion-direction) | 在每个实际输出处把完整纤维补为范数至少原真残差的所有向量，同时实现低范数功−L\|\|a\|\|及倾斜距离(r0−\|\|w\|\|)+；原允许弦、完整零集及全部P1–P4仍保持。；**derived-checked** |
| E659 | [FC-DIRECTION · C347 完整低范数功与倾斜残差的同时下包络](topics/common_structure/residual_preserving_fiber_completion.md#completion-direction) | limits → [MOTHER-OPEN · 单调性与正则性的统一结构仍开放，C351任务验收撤回](topics/common_structure/README.md#mother-question) | 不能从当前原允许RLEB无条件导入更强的完整纤维方向下界；只测允许图方向并用完整原点残差的结构不被此反驳，另加完整根或短值覆盖须显式验证。；**derived-checked** |
| E660 | [TF-OBJECT · C348 原允许纤维与完整残差的倾斜条件](topics/common_structure/tilted_fiber_equivalences.md#tilted-fiber-definition) | conditional → [TF-EQUIVALENCES · C348 双右端真距离的零锚单调和真正则恢复](topics/common_structure/tilted_fiber_equivalences.md#tilted-fiber-equivalences) | 仿射目标、法向完整纤维及χ=id；加真LMSR与同纤维法向投影单值恢复零锚单调，改加非负功和近最小零功恢复同一真LMSR。线性单值整图时才自动恢复通常全对单调。；**derived-checked** |
| E661 | [TF-OBJECT · C348 原允许纤维与完整残差的倾斜条件](topics/common_structure/tilted_fiber_equivalences.md#tilted-fiber-definition) | conditional → [TF-CONVERGENCE · C348 倾斜条件的原PPA有限长度充分性](topics/common_structure/tilted_fiber_equivalences.md#tilted-fiber-convergence) | 原允许根非空覆盖、χ逆步界的几何可和性及严格初值留域预算；非解认证域非空另核。全部允许原轨道有限长点收敛，不改F与原步。；**derived-checked** |
| E662 | [TF-OBJECT · C348 原允许纤维与完整残差的倾斜条件](topics/common_structure/tilted_fiber_equivalences.md#tilted-fiber-definition) | conditional → [TF-REDUCTION · F117 固定原κ的倾斜导入仍被旧下逆支配](topics/common_structure/tilted_fiber_equivalences.md#tilted-fiber-reduction) | 原RLEB按给定κ标定m,χ时，已有q/κ≤a≤u≤t直接给系数1的完整残差超额下降，强于倾斜条件的系数(1−θ)c²；双右端恢复关系未承担该行推导。；**derived-checked** |
| E663 | [TF-REDUCTION · F117 固定原κ的倾斜导入仍被旧下逆支配](topics/common_structure/tilted_fiber_equivalences.md#tilted-fiber-reduction) | limits → [MOTHER-OPEN · 单调性与正则性的统一结构仍开放，C351任务验收撤回](topics/common_structure/README.md#mother-question) | 数学两等价与原PPA充分性已核，但固定原强度也未关闭共同生成机制；不得据此把目标M标为完成。；**derived-checked** |
| E664 | [MT-OBJECT · C349 原弦的两项尺度匹配条件](topics/common_structure/matching_certificate_reduction.md#matching-definition) | conditional → [MT-FIBER · C349 完整纤维阈值、切向上界与两个恢复](topics/common_structure/matching_certificate_reduction.md#matching-tangent) | 在正文原允许图与完整残差量词下排序给纤维阈值；仿射法切分解给上端精确式，同一固定参数的线性相似图A/B分别恢复全图单调与真EB。纯模预算、原根覆盖和严格初值预算另给有限长度。；**derived-checked** |
| E665 | [MT-OBJECT · C349 原弦的两项尺度匹配条件](topics/common_structure/matching_certificate_reduction.md#matching-definition) | conditional → [MT-REDUCTION · F118 匹配恢复归于旧扩张水平且越界机制可删](topics/common_structure/matching_certificate_reduction.md#matching-reduction) | 原RLEB全类及两恢复类A/B的整图均有h≤b，删去所有反射越界图值不改其真假；两线性恢复都消元为原I+λF最小增益至少4。；**derived-checked** |
| E666 | [MT-REDUCTION · F118 匹配恢复归于旧扩张水平且越界机制可删](topics/common_structure/matching_certificate_reduction.md#matching-reduction) | limits → [MOTHER-OPEN · 单调性与正则性的统一结构仍开放，C351任务验收撤回](topics/common_structure/README.md#mother-question) | 多值越界关系在扩展区可支付位移，但不参与三个要求链；不能仅由两个精确切片与共享长度势判共同机制完成。；**derived-checked** |
| E667 | [IR-OBJECT · C350 当前完整残差约束下一原弦的反射](topics/common_structure/incoming_residual_reflection.md#incoming-definition) ∧ [FR-RIGIDITY · C345 反射模与真残差共同限制纤维方向及零锚差](topics/common_structure/fiber_reflection_rigidity.md#fiber-two-values) | conditional → [IR-LOSS · C350 前后完整残差支付原弦非最小性与锚偏差](topics/common_structure/incoming_residual_reflection.md#incoming-loss) | 正文实际原弦和完整前后纤维下，加权平方给精确损失分解；h≤λr时三项非负。标量迭代可和、输入覆盖与严格留域预算另给原轨道有限长度，原RLEB保全部原初值。；**derived-checked** |
| E668 | [IR-LOSS · C350 前后完整残差支付原弦非最小性与锚偏差](topics/common_structure/incoming_residual_reflection.md#incoming-loss) | limits → [IR-BOUNDARY · F119 原严格相容的点收敛可舍去方向费用](topics/common_structure/incoming_residual_reflection.md#incoming-boundary) | 原严格小增益下径向后果已足以给点收敛；新增角度费用和等号标定本身未证明目标结构完成，不否定精确跨边定量内容。；**derived-checked** |
| E669 | [IR-BOUNDARY · F119 原严格相容的点收敛可舍去方向费用](topics/common_structure/incoming_residual_reflection.md#incoming-boundary) | limits → [MOTHER-OPEN · 单调性与正则性的统一结构仍开放，C351任务验收撤回](topics/common_structure/README.md#mother-question) | 继续检验方向与真正则的非形式转接；不能把跨边记账或两个恢复切片单独升级为共同结构新意。；**derived-checked** |
| E670 | [CS-CROSS · C351 原允许边与完整输出纤维的跨位置相容](topics/common_structure/two_point_scale_compatibility.md#two-point-definition) | equivalence → [CS-MOD-EXISTENCE · C351 两个任意原模存在性的规范充要判据](topics/common_structure/two_point_scale_compatibility.md#two-point-characterization) | 固定覆盖、同一原图、S、λ、U、R、κ和真帽；加最小H的帽及Dini可和后，等价存在原(P2)–(P4)的一组非减零连续模。反向构造W和Q，不要求正点连续或inf达到。；**derived-checked** |
| E671 | [CS-CROSS · C351 原允许边与完整输出纤维的跨位置相容](topics/common_structure/two_point_scale_compatibility.md#two-point-definition) | conditional → [CS-RECOVERIES · C351 同一非线性尺度下恢复方向与真正则](topics/common_structure/two_point_scale_compatibility.md#two-point-recoveries) | 正文全尺度、适当仿射S和同一连续非线性参考ω0；完整残差幅度标定A恢复最近输入锚RL，反射球面几何B恢复完整真EB。通常两点单调另需完整线性单点子类。；**derived-checked** |
| E672 | [CS-RECOVERIES · C351 同一非线性尺度下恢复方向与真正则](topics/common_structure/two_point_scale_compatibility.md#two-point-recoveries) | necessary → [CS-NONLOCAL · C351 跨位置项不能由自身边与零基点替代](topics/common_structure/two_point_scale_compatibility.md#two-point-necessity) | 同一ω0=t+t^γ的两个完整原图使全部自身边及零基点通过，却分别违反所恢复方向和真EB；删除独立真实位置破坏两项恢复。两条轨道实际收敛，不登记为发散。；**derived-checked** |
| E673 | [CS-CROSS · C351 原允许边与完整输出纤维的跨位置相容](topics/common_structure/two_point_scale_compatibility.md#two-point-definition) | conditional → [CS-PPA · C351 原一般模及完整残差共同生成可续有限长轨道](topics/common_structure/two_point_scale_compatibility.md#two-point-characterization) | 同一原锚三角式给2ρ_z−a_e≤t_e；M在当前边给距离收缩，最小H给步长。输入覆盖、Dini及严格预算使每个非空认证域内初值的全部允许轨道可续、有限长、点收敛；原全部预算保留。；**derived-checked** |
| E674 | [RR-TRANSFER · C352 有符号反射余量与完整残差阈值](topics/common_structure/reflection_residual_transfer_candidate.md#transfer-fiber) | open → [RR-REVIEW-OPEN · C352 单独路线的结构新意最终验收待完成](topics/common_structure/reflection_residual_transfer_candidate.md#transfer-boundary) | 逐式关系与续接证明保存；旧增益归约只适用于主球面子类，不覆盖近切版本。不得因另一个C351已接收而连带提升此路线。；**open** |
| E675 | [SS-OBSTRUCTION · C353 一点全剪切长度不能无条件恢复全对单调](topics/common_structure/radial_shear_obstruction.md#shear-obstruction) | limits → [CS-RECOVERIES · C351 同一非线性尺度下恢复方向与真正则](topics/common_structure/two_point_scale_compatibility.md#two-point-recoveries) | 全对单调的恢复须保留C351给出的独立线性等条件，不能从一般一点反射/残差长度和全步长剪切数据无条件推全对单调。；**derived-checked** |
| E676 | [CS-MOD-EXISTENCE · C351 两个任意原模存在性的规范充要判据](topics/common_structure/two_point_scale_compatibility.md#two-point-characterization) ∧ [CS-RECOVERIES · C351 同一非线性尺度下恢复方向与真正则](topics/common_structure/two_point_scale_compatibility.md#two-point-recoveries) ∧ [CS-NONLOCAL · C351 跨位置项不能由自身边与零基点替代](topics/common_structure/two_point_scale_compatibility.md#two-point-necessity) ∧ [CS-PPA · C351 原一般模及完整残差共同生成可续有限长轨道](topics/common_structure/two_point_scale_compatibility.md#two-point-characterization) | limits → [MOTHER-OPEN · 单调性与正则性的统一结构仍开放，C351任务验收撤回](topics/common_structure/README.md#mother-question) | C351 的模存在性刻画和两个精确幅度匹配恢复保留数学身份；作者按 F120 撤回统一结构任务完成裁决。原锚点 RL 加误差界的重写、消元及局部修补不得作为后续任务成功。一般共同结构仍开放。；**derived-checked** |
| E677 | [RLEB-DEGREE-OBSTRUCTION · C354 原 RLEB 可有任意局部度且无连续原根选择](topics/common_structure/rleb_degree_and_selection_obstruction.md#rleb-degree) | limits → [MOTHER-OPEN · 单调性与正则性的统一结构仍开放，C351任务验收撤回](topics/common_structure/README.md#mother-question) | 要求从原一般非线性 RLEB 导入的共同结构，不得以非零近端输入局部度、一个固定局部度或局部连续选根为必要前提。；**derived-checked** |
| E678 | [RLEB-TWO-STEP-DIRECTION · C355 同一完整残差与全剪切长度下的任意两步法向关系](topics/common_structure/rleb_arbitrary_two_step_directions.md#arbitrary-two-step-directions) | limits → [MOTHER-OPEN · 单调性与正则性的统一结构仍开放，C351任务验收撤回](topics/common_structure/README.md#mother-question) | 同一完整真残差、全剪切长度及原非线性相容参数允许任意闭球面两步关系，限制从这些标量数据推出跨步法向约束。；**derived-checked** |
| E679 | [RLEB-ISOLATED-COVERAGE-STEP · C356 原 RLEB 步长可在完整近端覆盖谱中孤立](topics/common_structure/isolated_proximal_coverage_step.md#isolated-coverage-step) | limits → [MOTHER-OPEN · 单调性与正则性的统一结构仍开放，C351任务验收撤回](topics/common_structure/README.md#mother-question) | 同一连续单值原图可在孤立步长满足完整原 RLEB，一般导入不能要求附近步长都有局部近端根覆盖。；**derived-checked** |
| E681 | [PPA-INPUT-NOISE-TRANSPORT · C358 原近端输入误差沿零集的精确搬运代价](topics/common_structure/proximal_input_noise_transport.md#input-noise-transport) | limits → [MOTHER-OPEN · 单调性与正则性的统一结构仍开放，C351任务验收撤回](topics/common_structure/README.md#mother-question) | 尖锐非线性原 RLEB 与两个零点之间零欧氏输入扰动搬运代价并存。可和误差收敛所需尺度可依赖非线性模，限制把正欧氏扰动代价作为普遍前提。；**derived-checked** |

## 普通 PPA 的单调性与正则性的共同结构

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E680 | [PPA-DISTANCE-CONJUGACY · C357 保目标距离的原近端共轭不能恢复两类欧氏性质](topics/common_structure/ppa_conjugacy_obstruction.md#ppa-conjugacy) | limits → [MOTHER-OPEN · 单调性与正则性的统一结构仍开放，C351任务验收撤回](topics/common_structure/README.md#mother-question) | 切于恒等的保范数解析共轭不保持两点单调。保目标距离共轭及共同原非线性 RLEB 合同不保持指定幂的完整真残差误差界。候选和附加条件须辨认相应丢失的欧氏方向或度量。；**derived-checked** |
| E682 | [PPA-CONVEX-PATH-OBSTRUCTION · C359 凸化原近端路径的真误差界盲区](topics/common_structure/convexified_proximal_paths_obstruction.md#convexified-proximal-paths) | limits → [MOTHER-OPEN · 单调性与正则性的统一结构仍开放，C351任务验收撤回](topics/common_structure/README.md#mother-question) | 完整凸化纤维以及逐原初值的全部有限和无限原路径的闭凸包相同，也可有不同完整真残差最优误差界幂；两原图共享真正非线性 RLEB 和完整覆盖。；**derived-checked** |
| E683 | [RLEB-DISCRETE-FLOW-OBSTRUCTION · C360 同一尖锐原 RLEB 下的原连续流分离](topics/common_structure/rleb_discrete_damping_and_flow_obstruction.md#rleb-discrete-damping) | limits → [MOTHER-OPEN · 单调性与正则性的统一结构仍开放，C351任务验收撤回](topics/common_structure/README.md#mother-question) | 真正非线性的原 RLEB 与全域唯一收敛的原近端允许原连续周期、切向无界漂移或给定紧流因子；不得将原连续趋稳或正定度量梯度表示作为普遍导入。；**derived-checked** |
| E684 | [GRADIENT-FEEDBACK-INTERPOLATION · C361 保目标集的梯度反馈插值与置零代价](topics/common_structure/gradient_feedback_interpolation.md#feedback-interpolation) | open → [MOTHER-OPEN · 单调性与正则性的统一结构仍开放，C351任务验收撤回](topics/common_structure/README.md#mother-question) | 两点弱单调刻画和固定目标置零代价保留范围。全点平坦梯度抵消强制 r_F<=Ld，不能纳入 C242 的非驻定趋零轨道；原 PPA (9) 的一般闭零集版本已反证，修正版限单点目标或额外参数条件。两个反馈测试与同一 M_L 的统一恢复及原近端驱动仍开放，见正文 feedback-review 和 F128。；**candidate** |
| E685 | [GRADIENT-FEEDBACK-GENERAL-MODULUS · C362 一般模梯度反馈的闭链判据](topics/common_structure/gradient_feedback_general_modulus.md#feedback-modulus-cycles) | open → [MOTHER-OPEN · 单调性与正则性的统一结构仍开放，C351任务验收撤回](topics/common_structure/README.md#mother-question) | 平坦与凸反馈消去未知函数值共用闭链原理。给定几何尺度衰减的路径时可实现受扰动的精确 PPA，并估计完整真残差的固定目标扰动半径；由原图生成可收敛原近端轨道及两类性质的统一恢复仍开放。；**candidate** |
| E686 | [GRADIENT-FEEDBACK-GENERAL-MODULUS · C362 一般模梯度反馈的闭链判据](topics/common_structure/gradient_feedback_general_modulus.md#feedback-modulus-cycles) | conditional → [FEEDBACK-PROXIMAL-CLOSED-CHAINS · C363 原近端混合闭链收敛](topics/common_structure/gradient_feedback_proximal_cycles.md#feedback-original-steps) | 合用一般模插值边和原近端弦的共轭成本边。须有可续接的标出原弧、完整真残差下界、无负混合闭链及严格参数。推出原轨道有限长度，不要求预设距离收缩或 Dini。；**derived-checked** |
| E687 | [FEEDBACK-PROXIMAL-LIMITS · C364 共轭闭链参数端点与慢位移障碍](topics/common_structure/gradient_feedback_proximal_cycles.md#feedback-original-limits) | limits → [MOTHER-OPEN · 单调性与正则性的统一结构仍开放，C351任务验收撤回](topics/common_structure/README.md#mother-question) | 临界允许有界绕行；严格参数强制原步长几何上界，故排除完整 Dini RLEB 中的 k^-2 位移。限制整类导入，与另选反馈模无关。；**derived-checked** |
| E688 | [FEEDBACK-VARIATIONAL-OBSTRUCTION · C365 原 RLEB 排除相邻原步的共同势极小化](topics/common_structure/gradient_feedback_proximal_cycles.md#feedback-original-variational-obstruction) | limits → [MOTHER-OPEN · 单调性与正则性的统一结构仍开放，C351任务验收撤回](topics/common_structure/README.md#mother-question) | 原 RLEB 幂次可锐且每个原根唯一，但任两相邻原弦严格负内积。排除同一凸加载和精确普通全局极小化选根。；**derived-checked** |
| E689 | [GRADIENT-FEEDBACK-GENERAL-MODULUS · C362 一般模梯度反馈的闭链判据](topics/common_structure/gradient_feedback_general_modulus.md#feedback-modulus-cycles) ∧ [FEEDBACK-PROXIMAL-CLOSED-CHAINS · C363 原近端混合闭链收敛](topics/common_structure/gradient_feedback_proximal_cycles.md#feedback-original-steps) | conditional → [FEEDBACK-FRACTIONAL-PROXIMAL-ROOT · C366 分数弦闭链产生原近端根](topics/common_structure/gradient_feedback_proximal_cycles.md#feedback-original-root-existence) | 原图逐点有非空紧凸局部有界闭图子纤维，全部分数弦加入闭链且无负圈。借投影不动点排除球面根并得到原覆盖，随后在完整真残差和严格参数下点收敛。；**derived-checked** |
| E690 | [FEEDBACK-CRITICAL-DINI · C367 全域凸闭链与 Dini 下的临界发散](topics/common_structure/gradient_feedback_proximal_cycles.md#feedback-critical-dini) | limits → [FEEDBACK-FRACTIONAL-PROXIMAL-ROOT · C366 分数弦闭链产生原近端根](topics/common_structure/gradient_feedback_proximal_cycles.md#feedback-original-root-existence) | Dini、全域凸接触和完整残差匹配全部保留，临界等号 λLc=1 时原根仍唯一存在，但所有非解轨道切向无界。限制收敛部分，根存在不受影响。；**derived-checked** |
| E691 | [FEEDBACK-PROXIMAL-CLOSED-CHAINS · C363 原近端混合闭链收敛](topics/common_structure/gradient_feedback_proximal_cycles.md#feedback-original-steps) | conditional → [FEEDBACK-CRITICAL-INTEGRAL · C368 固定反馈模的精确积分阈值](topics/common_structure/gradient_feedback_proximal_cycles.md#feedback-critical-integral) | 保持混合闭链和完整真残差，固定模及参数乘积不超过一。文中积分有限确保原轨道有限长，发散时同模有完整连续唯一根的认证反例。；**derived-checked** |
| E692 | [FEEDBACK-RECOVERY-QUANTIFIERS · C369 反馈恢复的缩速及跨点缺口](topics/common_structure/gradient_feedback_recovery.md#feedback-recovery) | limits → [MOTHER-OPEN · 单调性与正则性的统一结构仍开放，C351任务验收撤回](topics/common_structure/README.md#mother-question) | 几何分数弦在逐点缩速下保持原势和预算；完整二次候选仍可任一零邻域失去全部有限弱单调常数。幅度与跨位置比较分别缺失。；**derived-checked** |
| E693 | [FEEDBACK-FRACTIONAL-PROXIMAL-ROOT · C366 分数弦闭链产生原近端根](topics/common_structure/gradient_feedback_proximal_cycles.md#feedback-original-root-existence) | conditional → [FEEDBACK-LINEAR-RECOVERY · C370 未知平坦势精确恢复内积单调](topics/common_structure/gradient_feedback_recovery.md#feedback-linear-recovery) | 原图限为任意实方阵、反馈模线性时，未知势存在恰刻画某个等价内积下单调；再加正规性，精确恢复原欧氏单调。；**derived-checked** |
| E694 | [FEEDBACK-GROWTH-RECOVERY · C371 有界可逆增益下的同势正则恢复](topics/common_structure/gradient_feedback_recovery.md#feedback-growth-recovery) | open → [MOTHER-OPEN · 单调性与正则性的统一结构仍开放，C351任务验收撤回](topics/common_structure/README.md#mother-question) | 完整原图与同一凸势梯度之间有统一可逆增益时，一般模势增长与完整误差界等价。尚未获得一般原 RLEB 的这种表示或同一个 M 的完整两个恢复。；**open** |
| E695 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) | conditional → [PPA-ENDPOINT-STEIN · C373 原步端点的 Stein 储能迁移](topics/common_structure/compensation_trials.md#endpoint-storage) | 完整单值实方阵原图、S={0}、固定正步长且I+lambda A可逆。全初值原PPA趋零、平移谱模长大于一及正定端点储能等价。不是一般非线性RL导入。；**derived-checked** |
| E696 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) | conditional → [PPA-TRUNCATED-COMPENSATION · C374 一般模完整残差下截断支付](topics/common_structure/compensation_trials.md#truncated-compensation) | 每条指定允许原边存在输入最近锚给方向亏损-a(t)\|\|v\|\|，且同输出完整r_F>=chi(t)>0时，原距离平方支付Delta=[lambda chi-a]_+^2-a^2。非孤立点收敛和一般RL导入尚缺。；**derived-checked** |
| E697 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) | conditional → [PPA-DISTORTION-RESIDUAL · C375 拟对称校准与产品零集](topics/common_structure/compensation_trials.md#distortion-residual) | 单值图在含零闭球为eta拟对称单射，实际参考幅度m给rho(t)=m/eta(R/t)。delta单调外部导入另限凸域、n>=2、非恒定、2B在域内；全域连续版本有原PPA收敛和产品零集提升。；**derived-checked** |
| E698 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) | conditional → [PPA-CARLIER-STEP-GAP · C376 原逆差与实际近端弦](topics/common_structure/compensation_trials.md#carlier-original-step) | 有限维proper下半连续凸f，f(x)和f*(u)有限，y=prox_lambda f(x+lambda u)，v=u+(x-y)/lambda时，Fenchel gap精确分成两个指定次梯度Bregman差及原步平方/lambda。只在此凸子类。；**derived-checked** |
| E699 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) | conditional → [PPA-RESIDUAL-K-ENVELOPE · C377 完整残差 K 包络与方向比较](topics/common_structure/compensation_methods_2.md#k-functional) | 非空原图的完整残差K包络；全对一般RL加固定步完整覆盖给非线性位移比较，全域EB给一般模下剖面；全尺度和全值平移的比较仅在完整覆盖对象类恢复极大单调，不是零锚RL的一般导入。；**derived-checked** |
| E700 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) | conditional → [PPA-INVERSE-REGULAR-ENDPOINT · C378 局部强逆正则的原 PPA 端点](topics/common_structure/compensation_methods_2.md#inverse-endpoint) | 局部原逆关系单值Lipschitz常数kappa且lambda>2kappa时，小闭球中每个初值有可续接原轨道，收缩因子kappa/(lambda-kappa)。只含孤立局部零点和局部原根。；**derived-checked** |
| E701 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) | conditional → [PPA-CONE-VARIATION · C379 有符号变差支付完整轨道长度](topics/common_structure/compensation_methods_2.md#cone-variation) | 完整乘积图F(a,b)={(h,g(b))}，g连续同号且所有h被L\|g\|控制时，任意正步长、所有合法原根轨道有限长；允许非孤立目标和无Hölder误差界，但未涵盖一般弯曲零集。；**derived-checked** |
| E702 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) | conditional → [PPA-SHARP-WEAK-CONVEX-CAPTURE · C380 弱凸增长给完整残差与原步捕获](topics/common_structure/compensation_methods_2.md#sharp-capture) | 全局proper lsc弱凸势、有限最小值、lambda*rho<1时，全纤维支撑给一般增长残差下界；线性sharpness在显式局部半径内使原近端一步到最小点集。仅势算子子类。；**derived-checked** |
| E703 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) | conditional → [PPA-TWO-ANCHOR-ANGLE · C381 双最近零锚的角度与误差界锐门](topics/common_structure/two_anchor_angle_inverse.md#two-anchor-angle) | 每条允许原边有输入最近锚余弦下界及同输出完整线性真误差界时，保留换锚差给两段严格门和长度预算。等号有完整单值原图见证。局部根覆盖需另给。；**derived-checked** |
| E704 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) | conditional → [PPA-INVERSE-ANGLE-BRANCH · C382 原逆分支角度条件给覆盖和收敛](topics/common_structure/two_anchor_angle_inverse.md#inverse-angle-branch) | 闭残差球上连续原逆分支或闭图有界紧凸值逆子图，固定零锚且原端点严格径向扩张时，同一条件用于原根覆盖和局部点收敛。可有非孤立零集，不反推完整残差下界。；**derived-checked** |
| E705 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) | conditional → [EUCLIDEAN-ANCHOR-ARC · C383 两圆弧的精确锚距及标边补偿](topics/common_structure/euclidean_two_anchor_geometry.md#admissible-anchor-arc) | 对于任意至少二维的内积空间和两个最近锚，固定原步三角形与输出距离时，锚距的完整几何区间由两圆弧端点给出，平面取到。加锚距上界给锐一步距离下降式。；**derived-checked** |
| E706 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) | conditional → [PPA-REVERSE-SUPPORT-CIRCLE · C384 反向空球与原 RL 的有限尺度锐界](topics/common_structure/euclidean_two_anchor_geometry.md#reverse-support-ball) | 同一输入最近锚满足反向空球条件时，给定输入距离、输出距离及原步长的换锚余量最小值精确求出。代入原一般反射模和完整误差界给一步门，均匀严格线性门加覆盖和留域给点收敛。；**derived-checked** |
| E707 | [D04 · 真实 EB 与 gauge](foundations.md#d04) | conditional → [EUCLIDEAN-FORWARD-ANCHOR-BALLS · C385 双正向空球的锚移锐界](topics/common_structure/euclidean_two_anchor_geometry.md#forward-balls-anchor) | 两个最近锚分别允许固定半径正向空球，两个距离均小于球半径时，原步长随锚距的两段锐下界在平面可达。；**derived-checked** |
| E708 | [PPA-TWO-ANCHOR-ANGLE · C381 双最近零锚的角度与误差界锐门](topics/common_structure/two_anchor_angle_inverse.md#two-anchor-angle) | conditional → [PPA-AFFINE-HYPERPLANE-ANGLE · C386 余维一仿射目标的角度与误差界锐门](topics/common_structure/euclidean_two_anchor_geometry.md#hyperplane-angle) | 锚角和同输出完整线性误差界作用在余维一仿射目标时，lambda/K>alpha/sqrt(1-alpha^2) 给统一长度支付。平面线性剪切达到边界。；**derived-checked** |
| E709 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) | conditional → [PPA-PLANAR-TWO-ANCHOR-FEASIBILITY · C387 两锚图的平面输出距离充要定理](topics/common_structure/planar_two_anchor_feasibility.md#planar-two-anchor-feasibility) | 固定平面原步长与输入距离，同时给同一锚的方向、一般反射、输出误差圆及锚距上限。取遍闭目标时，输出距离的整个区间与两个同时达到的最小值由线段构造认证。固定原图仅得必要限制。；**derived-checked** |
| E710 | [EUCLIDEAN-TWO-CIRCLES-COMMON-MINIMUM · C388 两圆外侧点对的同时最短定理](topics/common_structure/two_circles_common_minimum.md#two-circles-common-minimum) | conditional → [PPA-PLANAR-TWO-ANCHOR-FEASIBILITY · C387 两锚图的平面输出距离充要定理](topics/common_structure/planar_two_anchor_feasibility.md#planar-two-anchor-feasibility) | 对于两个正半径和固定输出距离，把角度下界取为 arccos(alpha)，把射线上观察点取为 2y-x。两圆的同一个最优点对给 C387 中固定输出距离下两种最小值的纯几何实现。；**derived-checked** |
| E711 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) | conditional → [PLANAR-SEGMENT-SEPARATION-PPA · C389 二维线段分离候选与原 PPA 有限长度](topics/common_structure/planar_segment_separation.md#planar-segment-m) | 二维原闭图 F、非空完整零集、开域逐输入原根覆盖；若同一径向线段满足 M_H，则严格初值长度预算下原轨道可续接、留域且有限长度收敛。静态子关系版本只保证该选择。一般原 RLEB 的全部允许边导入由 F134 排除。；**derived-checked** |
| E712 | [EUCLIDEAN-TWO-CIRCLE-POWER-INVARIANT · C390 两圆的有向投影与切线不变量](topics/common_structure/two_circle_power_invariant.md#two-circle-power-invariant) ∧ [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) | conditional → [PPA-RADICAL-AXIS-FINITE-LENGTH · C391 根轴余量、完整残差积分与有限长度](topics/common_structure/two_circle_power_invariant.md#radical-axis-ppa) | 二维原根子关系全输入覆盖、完整零集闭，根轴到中点的有向余量至少为统一正倍数的步长且完整真残差下界满足正文积分条件。原轨道有限长且点收敛。幂指数 2 在该类上为临界。；**derived-checked** |
| E713 | [EUCLIDEAN-TWO-CIRCLE-POWER-INVARIANT · C390 两圆的有向投影与切线不变量](topics/common_structure/two_circle_power_invariant.md#two-circle-power-invariant) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) | conditional → [PPA-ANGLE-RESIDUAL-EXPONENT-BALANCE · C392 最近锚角度与完整残差的锐指数制衡](topics/common_structure/angle_residual_exponent_balance.md#angle-residual-exponent-balance) | 距离侧完整残差幂 p>1 与最近锚方向亏损幂 beta 给归一化圆幂的锐门。临界 beta=p-1，严格常数侧 2A<lambda*c；统一小窗得到平方下降。；**derived-checked** |
| E714 | [PPA-ANGLE-RESIDUAL-EXPONENT-BALANCE · C392 最近锚角度与完整残差的锐指数制衡](topics/common_structure/angle_residual_exponent_balance.md#angle-residual-exponent-balance) ∧ [D01 · 完整图、真残差与图剪切](foundations.md#d01) | conditional → [PLANAR-PPA-TWO-FIXED-ZERO-CONVERGENCE · C393 平方和与两固定零点的二维点收敛](topics/common_structure/angle_residual_exponent_balance.md#planar-two-fixed-zero-convergence) | 严格指数侧及原根子关系覆盖、输出在评估窗给平方步长可和和到零集距离趋零。有限零集或两个固定零点的平方方向条件给二维点收敛。；**derived-checked** |
| E715 | [EUCLIDEAN-ORTHOGONAL-PROJECTION-FOUR-POINT · C396 同一目标直线上的四点投影不变量](topics/common_structure/orthogonal_projection_four_point_invariant.md#orthogonal-projection-invariant) | conditional → [PPA-AFFINE-PROJECTION-GRAM-COMPENSATION · C398 角度加权的仿射投影平衡与维数无关的 τ–L 收缩门](topics/common_structure/affine_projection_gram_compensation.md#affine-projection-gram-compensation) | 将 C396 的共同法向恒等式推广为仿射目标上的角度加权 Gram 平衡，并把同一 Aτ+B_L 后端收缩门写成任意有限维欧氏空间的维数无关结论；完整图量词、coverage、留域和闭目标条件保留。；**derived-checked** |

## DD2 反向补偿与轨道

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E717 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) ∧ [R01 · 一步能量、步长、输出界](rleb_ppa.md#r01) | conditional → [DD2-REVERSE-A · C400 指定一般 A 的反向缺陷与几何尖锐性](topics/dd2/core.md#dd2-reverse) | 同一最近输入零锚、非负缺陷及输出线性误差界，利用精确几何可行域反演目标比率的缺陷预算。；**derived-checked** |
| E718 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) ∧ [COV · 图块 coverage 与最近零点图](rleb_ppa.md#cov) | conditional → [DD2-GAUGE-LENGTH · C401 一般函数误差界的积分长度势](topics/dd2/core.md#dd2-general-gauge) | 连续非减输出误差界，缺陷可由位移下界平方严格吸收，积分长度势给有限前缀及尾长。；**derived-checked** |
| E724 | [DD2-REVERSE-A · C400 指定一般 A 的反向缺陷与几何尖锐性](topics/dd2/core.md#dd2-reverse) | conditional → [DD2-LOW-L-CONVEX-ANCHOR · C413 有限维闭凸目标的严格步长支收敛锚障碍](topics/dd2/lowL_dynamic_sharpness.md#dd2-low-l-convex) | 有限维闭凸目标上连续逐步达到严格低 L 步长支，等号几何与相对法锥的统一支撑方向排除收敛锚链和可和轨道。；**derived-checked** |
| E725 | [DD2-REVERSE-A · C400 指定一般 A 的反向缺陷与几何尖锐性](topics/dd2/core.md#dd2-reverse) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) | conditional → [DD2-SUPERLINEAR-POWER · C416 超线性输出幂的锐缺陷门与完整图二周期](canonical/dd2_power_defect_finite_length.md#dd2-superlinear-power) | q 大于 1 的输出真残差幂模配合同一最近锚的最大步长约束；一般闭目标完整图的临界缺陷和任意小初值二周期。；**derived-checked** |
| E739 | [DD2-RAW-ENVELOPE-COMPUTATION · C421 原真残差一维包络与有限精度合同](canonical/dd2_function_hypotheses.md#fh-envelope-explicit) ∧ [DD2-RAW-GENERALIZED-INVERSE · C429 原残差位移下界的前缀广义逆与正则性](canonical/dd2_function_hypotheses.md#fh-generalized-step-inverse) | conditional → [DD2-REVERSE-RAW-COMPENSATION · C430 原真残差与有符号锚界的双向精确补偿](topics/dd2/reverse_compensation.md#dd2-compensation-contract) | 给定目标、任意非负原psi及有符号Phi，在自由单边非空域以危险前缀帽或三门并集精确反演；非正全窗、U=H且无附加输出位置限制的自由子零集完整闭图类在正尺度保持统一必要性，零尺度、正下界完整窗及同图动态另核。；**derived-checked** |

## DD2 松弛与退化约化

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E719 | [DD2-GAUGE-LENGTH · C401 一般函数误差界的积分长度势](topics/dd2/core.md#dd2-general-gauge) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) | conditional → [DD2-ADAPTIVE · C402 方向自适应松弛的耗散与长度](topics/dd2/relaxation.md#dd2-adaptive-length) | 把同一步耗散换成方向相关的松弛净余量。可积上包络与累积松弛负责长度和目标识别。；**derived-checked** |
| E720 | [DD2-REVERSE-A · C400 指定一般 A 的反向缺陷与几何尖锐性](topics/dd2/core.md#dd2-reverse) ∧ [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) | conditional → [DD2-DUAL-EB · C403 前向与图剪切输出的联合锐包络](topics/dd2/dual_eb.md#dd2-dual-envelope) | 固定同一图边的输入与剪切输出误差界，保留第三距离与输出锚以优化松弛的更新。；**derived-checked** |
| E721 | [DD2-GAUGE-LENGTH · C401 一般函数误差界的积分长度势](topics/dd2/core.md#dd2-general-gauge) ∧ [DD2-DUAL-EB · C403 前向与图剪切输出的联合锐包络](topics/dd2/dual_eb.md#dd2-dual-envelope) | conditional → [DD2-PPPA · C404 退化 PPPA 真残差传递与恢复](topics/dd2/pppa_recovery.md#dd2-pppa-gauges) | 闭值域的退化约化，原 P-最近锚、近解 lift 和闭目标，物理点率与长度各需对应恢复条件。；**derived-checked** |

## DD2 实际算法与扰动

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E722 | [DD2-PPPA · C404 退化 PPPA 真残差传递与恢复](topics/dd2/pppa_recovery.md#dd2-pppa-gauges) ∧ [DD2-GAUGE-LENGTH · C401 一般函数误差界的积分长度势](topics/dd2/core.md#dd2-general-gauge) | conditional → [DD2-CP-DR · C405 CP／DR 分量传递与物理长度边界](topics/dd2/splitting.md#dd2-splitting-component) | 固定松弛的分量残差检验、近端覆盖和二点恢复给实际分裂轨道长度。仅全锚一点恢复时另有锐幂门。；**derived-checked** |
| E723 | [DD2-GAUGE-LENGTH · C401 一般函数误差界的积分长度势](topics/dd2/core.md#dd2-general-gauge) ∧ [D01 · 完整图、真残差与图剪切](foundations.md#d01) | conditional → [DD2-INEXACT · C406 有真图见证的 DD2 扰动稳定性](topics/dd2/inexact.md#dd2-inexact-absolute) | 用同一允许真图上的受扰输入识别残差，绝对势预算或严格相对耗散给真实步长望远镜。；**derived-checked** |

## DD2 函数条件与量词边界

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E726 | [DD2-SIGNED-ENVELOPE · C414 一般有符号锚下界的精确两锚包络](canonical/dd2_general_phi_exact.md) | conditional → [DD2-RAW-GAUGE-FEASIBILITY · C417 非单调真残差可行域与完整前像障碍](canonical/dd2_function_hypotheses.md#fh-raw-residual) | 保留原真残差变量和零输出约束，非正下界由辅助前像实现完整覆盖；正下界只授予单边精确性。；**derived-checked** |
| E727 | [DD2-REVERSE-A · C400 指定一般 A 的反向缺陷与几何尖锐性](topics/dd2/core.md#dd2-reverse) | conditional → [DD2-SCALAR-RIGHT-BARRIER · C418 全部标量下降递推趋零的精确右侧条件](canonical/dd2_function_hypotheses.md#fh-distance) | 在所有标量转移上以正距离右侧条件准确判趋零；固定实际图可有额外跨步限制，不能逆向转移必要性。；**derived-checked** |
| E728 | [DD2-GAUGE-LENGTH · C401 一般函数误差界的积分长度势](topics/dd2/core.md#dd2-general-gauge) | conditional → [DD2-RAW-GAUGE-LENGTH · C419 任意原真残差模的积分长度充分门](canonical/dd2_function_hypotheses.md#fh-general-length) | 把连续非减模的普通逆改成原真残差的正非减位移下界，保留严格耗散、可积势及有限前缀留域。；**derived-checked** |
| E729 | [DD2-GAUGE-LENGTH · C401 一般函数误差界的积分长度势](topics/dd2/core.md#dd2-general-gauge) | conditional → [DD2-ZERO-DEFECT-INTEGRAL · C420 零缺陷统一算子类的固定模积分充要性](canonical/dd2_function_hypotheses.md#fh-zero-defect-sharp) | 固定连续非减误差界且零缺陷：同一步积分给充分性，完整二维旋转及全部水平集前像给统一类必要性。；**derived-checked** |
| E730 | [DD2-RAW-GAUGE-FEASIBILITY · C417 非单调真残差可行域与完整前像障碍](canonical/dd2_function_hypotheses.md#fh-raw-residual) | conditional → [DD2-RAW-ENVELOPE-COMPUTATION · C421 原真残差一维包络与有限精度合同](canonical/dd2_function_hypotheses.md#fh-envelope-explicit) | 自由单边原残差联合域的等价一维消元；已核非空、有效常数与原模认证求值下，用有效连续模或非减右端比较获得有限精度。无表示信息与精确等号另有查询障碍。；**derived-checked** |
| E731 | [DD2-RAW-ENVELOPE-COMPUTATION · C421 原真残差一维包络与有限精度合同](canonical/dd2_function_hypotheses.md#fh-envelope-explicit) ∧ [DD2-RAW-GAUGE-FEASIBILITY · C417 非单调真残差可行域与完整前像障碍](canonical/dd2_function_hypotheses.md#fh-raw-residual) | conditional → [DD2-ENVELOPE-SCOPE-EQUIVALENCE · C422 非空单边包络等值与完整窗严格差距](canonical/dd2_function_hypotheses.md#fh-envelope-optimality) | 准确原域非空时，前缀几何与残差坐标的上确界等于自由单边最优值；取等及完整窗前件不等价。正下界下前缀误差界可将完整窗最优值从四分之一提高到二分之一。；**derived-checked** |
| E737 | [DD2-SIGNED-ENVELOPE · C414 一般有符号锚下界的精确两锚包络](canonical/dd2_general_phi_exact.md) ∧ [DD2-RAW-GAUGE-FEASIBILITY · C417 非单调真残差可行域与完整前像障碍](canonical/dd2_function_hypotheses.md#fh-raw-residual) | conditional → [DD2-SIGNED-LINEAR-CALIBRATION · C428 不规则有符号下界的线性真残差精确标尺](canonical/dd2_function_hypotheses.md#fh-signed-linear-calibration) | λ=1、psi(r)=r、Phi(0)=0 且 Phi(t)≤t²/4；完整闭图和全域覆盖在固定单点目标逐尺度实现 sqrt(t²/2-Phi(t))。允许原下界变号和不规则，不移除一般原模的完整前像障碍或动态条件。；**derived-checked** |
| E738 | [DD2-RAW-GAUGE-LENGTH · C419 任意原真残差模的积分长度充分门](canonical/dd2_function_hypotheses.md#fh-general-length) | conditional → [DD2-RAW-GENERALIZED-INVERSE · C429 原残差位移下界的前缀广义逆与正则性](canonical/dd2_function_hypotheses.md#fh-generalized-step-inverse) | 固定非负原模及含零残差域：两条标量约束的最小位移下确界等于精确前缀广义逆，且非减、1-Lipschitz。端点可行性、额外步窗、完整几何和长度必要性不随等值转移。；**derived-checked** |

## DD2 双残差与图结构

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E732 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) | conditional → [DD2-DUAL-TRUE-FIBER · C423 双残差逐边因子与完整图联合增益](topics/dd2/dual_eb.md#dd2-dual-true-fiber) | 非减逐边模给精确单端包络的最小值；零缺陷单点完整纤维的输出约束排除非单调输入模允许的孤立值，三种完整图类有指定小尺度的严格分离。；**derived-checked** |

## DD2 补偿的动态与原变量边界

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E733 | [DD2-GAUGE-LENGTH · C401 一般函数误差界的积分长度势](topics/dd2/core.md#dd2-general-gauge) | conditional → [DD2-VANISHING-BUDGET · C424 次阶缺陷余量的长度充要门](canonical/dd2_power_defect_finite_length.md#dd2-vanishing-budget) | 固定 Hölder 真正则模、可比正余量与递增等号半径下的精确积分门，完整旋转实现发散侧。；**derived-checked** |
| E734 | [DD2-CP-DR · C405 CP／DR 分量传递与物理长度边界](topics/dd2/splitting.md#dd2-splitting-component) | conditional → [DD2-SAME-REDUCTION-PHASE · C425 同一 DR 约化下角变差与实际长度](topics/dd2/splitting.md#dd2-same-reduction-phase) | 固定完整约化映射和真残差，按反射角的不同分配精确控制原变量的实际长度。；**derived-checked** |
| E742 | [OPL-ARGMIN · C267普通global-min完整prox解点calm](canonical/optimization_proximal_limits.md#opl-argmin) ∧ [DD2-RAW-GAUGE-LENGTH · C419 任意原真残差模的积分长度充分门](canonical/dd2_function_hypotheses.md#fh-general-length) | conditional → [DD2-REAL-PROX-GAUGE-LENGTH · C432 全局极小近端的真误差模长度势](canonical/optimization_proximal_limits.md#opl-gauge-length) | 有限维、固定步、以全局极小集为目标的真实 argmin 近端。连续非减真输出模的同一积分可积给所有选择的留域和长度，Moreau 能量另给驻留与跨步必要限制。；**derived-checked** |
| E743 | [DD2-REAL-PROX-GAUGE-LENGTH · C432 全局极小近端的真误差模长度势](canonical/optimization_proximal_limits.md#opl-gauge-length) | limits → [DD2-VANISHING-BUDGET · C424 次阶缺陷余量的长度充要门](canonical/dd2_power_defect_finite_length.md#dd2-vanishing-budget) | C424 的 q>1/2 发散轨道不能在相同输出真误差界下由以全局极小集为目标的真实 argmin 近端实现。抽象算子原量词保持。；**derived-checked** |
| E744 | [DD2-CP-DR · C405 CP／DR 分量传递与物理长度边界](topics/dd2/splitting.md#dd2-splitting-component) | conditional → [DD2-REAL-DR-SHADOW-LENGTH · C433 同一真实 DR 约化下的完整原图正则性与弧长](topics/dd2/splitting.md#dd2-dr-objective-shadow) | L=I 标量临界步长。用单调反射的真实目标反演保持同一完整约化，按原图模的积分定出原始–对偶路径长度。独立于 C425 的旋转见证。；**derived-checked** |

## DD2 目标几何与量词

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E735 | [DD2-SIGNED-ENVELOPE · C414 一般有符号锚下界的精确两锚包络](canonical/dd2_general_phi_exact.md) ∧ [DD2-RAW-GAUGE-FEASIBILITY · C417 非单调真残差可行域与完整前像障碍](canonical/dd2_function_hypotheses.md#fh-raw-residual) | conditional → [DD2-CONVEX-SCALAR-REALIZATION · C426 闭凸线段与固定射线的单边标量实现](topics/dd2/target_geometry.md#dd2-convex-scalar-realization) | 正尺度、维数至少二：凸线段及固定射线逐边实现全部自由四点标量；法向辅助前像保真残差，非正整窗、U=H 且无附加输出位置限制时保完整闭图覆盖。精确零集、闭纤维、正下界和共同轨道分别保留量词。；**derived-checked** |
| E736 | [DD2-SIGNED-ENVELOPE · C414 一般有符号锚下界的精确两锚包络](canonical/dd2_general_phi_exact.md) ∧ [DD2-CONVEX-SCALAR-REALIZATION · C426 闭凸线段与固定射线的单边标量实现](topics/dd2/target_geometry.md#dd2-convex-scalar-realization) | conditional → [DD2-AFFINE-EXACT-GEOMETRY · C427 自由仿射准确几何与完整线性锐例](topics/dd2/target_geometry.md#dd2-affine-exact-geometry) | 自由仿射目标的法切正交分解给精确越锚附加平方代价，单点和直线实现两支；λ=1、Phi(t)=-2t²、psi(r)=r/4 的锐因子由全域连续单值线性算子达到，不转授任意固定余维或一般动态锐性。；**derived-checked** |

## DD2 反向补偿与完整图边界

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E740 | [DD2-SIGNED-ENVELOPE · C414 一般有符号锚下界的精确两锚包络](canonical/dd2_general_phi_exact.md) ∧ [DD2-RAW-GAUGE-FEASIBILITY · C417 非单调真残差可行域与完整前像障碍](canonical/dd2_function_hypotheses.md#fh-raw-residual) | conditional → [DD2-FULL-WINDOW-COMPATIBILITY-OBSTRUCTION · C431 逐尺度达标与完整整窗兼容的严格分离](topics/dd2/reverse_compensation.md#dd2-compensation-compatibility-obstruction) | 固定二维单点目标及同一Phi/psi/A，每个尺度真实单边非空且统一严格达标；重根窗的近极小完整前像矛盾排除全部完整边同时认证，而同一闭图的覆盖允许选择可实现。；**derived-checked** |
| E741 | [DD2-FULL-WINDOW-COMPATIBILITY-OBSTRUCTION · C431 逐尺度达标与完整整窗兼容的严格分离](topics/dd2/reverse_compensation.md#dd2-compensation-compatibility-obstruction) | limits → [DD2-REVERSE-RAW-COMPENSATION · C430 原真残差与有符号锚界的双向精确补偿](topics/dd2/reverse_compensation.md#dd2-compensation-contract) | 不反驳自由单边充要式或完整图充分方向；逐尺度非空与目标帽同时成立仍不能保证存在一个满足同数据前件的完整整窗算子。非正全窗完成及允许子关系分别保留。；**derived-checked** |

## DD2 尖锐性与完整图量词

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E745 | [DD2-SIGNED-LINEAR-CALIBRATION · C428 不规则有符号下界的线性真残差精确标尺](canonical/dd2_function_hypotheses.md#fh-signed-linear-calibration) ∧ [DD2-CONVEX-SCALAR-REALIZATION · C426 闭凸线段与固定射线的单边标量实现](topics/dd2/target_geometry.md#dd2-convex-scalar-realization) | conditional → [DD2-SHARPNESS-QUANTIFIER-SEPARATION · C434 单尺度、同图全尺度与轨道取等的严格分层](topics/dd2/reverse_compensation.md#dd2-sharpness-quantifier-separation) | 密集下界的固定有限维单点闭图不能全尺度饱和；固定射线在lambda=1、Phi=-2t²、psi=r/4下有完整闭图全尺度取等且所有轨道至多两条非驻定边，任意该射线的同数据锐边均不能连续。；**derived-checked** |
| E746 | [DD2-SHARPNESS-QUANTIFIER-SEPARATION · C434 单尺度、同图全尺度与轨道取等的严格分层](topics/dd2/reverse_compensation.md#dd2-sharpness-quantifier-separation) | limits → [DD2-REVERSE-RAW-COMPENSATION · C430 原真残差与有符号锚界的双向精确补偿](topics/dd2/reverse_compensation.md#dd2-compensation-contract) | 逐尺度反演的最优性不自动给共同闭图全尺度锐化或实际轨道逐步饱和；不反驳 C400 连续高参数旋转、C411 已核非凸链等独立动态正面。；**derived-checked** |

## DD2 一般函数的共同关系

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E747 | [DD2-SIGNED-ENVELOPE · C414 一般有符号锚下界的精确两锚包络](canonical/dd2_general_phi_exact.md) ∧ [DD2-RAW-GAUGE-FEASIBILITY · C417 非单调真残差可行域与完整前像障碍](canonical/dd2_function_hypotheses.md#fh-raw-residual) | conditional → [DD2-EXACT-JOINT-RELATION · C435 输出距离与真残差的精确联合代价](topics/dd2/joint_relation.md#dd2-joint-exact-cost) | 自由单边、有限维至少二维：三项代价给固定输出与真残差的充要存在性、最大锚积和全部物理位移区间；默认子零集，精确零集闭纤维另加零残差过滤。；**derived-checked** |

## DD2 完整窗的额外必要条件

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E748 | [DD2-EXACT-JOINT-RELATION · C435 输出距离与真残差的精确联合代价](topics/dd2/joint_relation.md#dd2-joint-exact-cost) ∧ [DD2-RAW-GAUGE-FEASIBILITY · C417 非单调真残差可行域与完整前像障碍](canonical/dd2_function_hypotheses.md#fh-raw-residual) | conditional → [DD2-COMPLETE-FIBER-FILTER · C436 完整前像的真残差右闭包过滤](topics/dd2/joint_relation.md#dd2-complete-fiber-filter) | U=H、全部窗内完整边受检且包含零尺度，每个非空纤维的真实残差须从允许入边长度集合右侧逼近；合取原误差界给统一上界，并有完整类非空的严格改进，不宣称一般兼容充分。；**derived-checked** |

## DD2 最大值与对象紧性

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E749 | [DD2-EXACT-JOINT-RELATION · C435 输出距离与真残差的精确联合代价](topics/dd2/joint_relation.md#dd2-joint-exact-cost) ∧ [DD2-RAW-GAUGE-FEASIBILITY · C417 非单调真残差可行域与完整前像障碍](canonical/dd2_function_hypotheses.md#fh-raw-residual) | conditional → [DD2-MAXIMUM-ATTAINMENT · C437 原超水平最大值判据与固定闭图紧性边界](canonical/dd2_function_hypotheses.md#fh-attainment-exact) | 自由单边按非严格原超水平层命中几何前缀判最大值；精确零集闭纤维另滤零残差。固定有限维图的紧输入层加相对闭边集给独立达到保证，非紧目标及Hilbert有实际反例。；**derived-checked** |

## DD2 严格下降与共同余量

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E750 | [DD2-RAW-ENVELOPE-COMPUTATION · C421 原真残差一维包络与有限精度合同](canonical/dd2_function_hypotheses.md#fh-envelope-explicit) ∧ [DD2-ENVELOPE-SCOPE-EQUIVALENCE · C422 非空单边包络等值与完整窗严格差距](canonical/dd2_function_hypotheses.md#fh-envelope-optimality) ∧ [DD2-EXACT-JOINT-RELATION · C435 输出距离与真残差的精确联合代价](topics/dd2/joint_relation.md#dd2-joint-exact-cost) | conditional → [DD2-STRICT-DECREASE-PREFIX · C438 临界残差右前缀与严格下降共同余量](canonical/dd2_function_hypotheses.md#fh-strict-decrease) | 正尺度、含零原残差域及有限原模：临界右前缀共同余量等价原两项上确界严格小于 t；准确非空自由 R 在非正下界同判，正下界由输出根自动严格。逐边严格、固定图和跨尺度统一比例保留各自量词，完整窗必要性限已证非正范围。；**derived-checked** |

## DD2 曲线复合与完整轨道

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E751 | [DD2-SCALAR-RIGHT-BARRIER · C418 全部标量下降递推趋零的精确右侧条件](canonical/dd2_function_hypotheses.md#fh-distance) ∧ [DD2-ENVELOPE-SCOPE-EQUIVALENCE · C422 非空单边包络等值与完整窗严格差距](canonical/dd2_function_hypotheses.md#fh-envelope-optimality) | conditional → [DD2-COMPOSITION-TRAJECTORY-SEPARATION · C439 精确复合、受控递推与同单步数据的真实轨道分离](topics/dd2/scalar_iteration.md#dd2-composition-exit) | 在下降自映射合同内，依点有限退出精确判纯复合；非减时可直接归纳全部受控路径，一般非单调时不保证该比较。三维非紧仿射目标的两个完整闭覆盖图同单输入距离数据和同已达准确包络，纯复合一致趋零而实际轨道结论不同；不外推连续单值子类。；**derived-checked** |

## DD2 非减主曲线与目标保持

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E752 | [DD2-SCALAR-RIGHT-BARRIER · C418 全部标量下降递推趋零的精确右侧条件](canonical/dd2_function_hypotheses.md#fh-distance) ∧ [DD2-COMPOSITION-TRAJECTORY-SEPARATION · C439 精确复合、受控递推与同单步数据的真实轨道分离](topics/dd2/scalar_iteration.md#dd2-composition-exit) | conditional → [DD2-MONOTONE-MAJORANT · C440 非减下降主曲线、全窗一致性及连续构造](topics/dd2/scalar_iteration.md#dd2-monotone-majorant) | 有限闭窗自映射：前缀上确界严格与一步右侧门等价存在非减趋零主曲线，也等价全部标量受控路径全窗一致趋零。连续或严格递增趋零主曲线另由右连续上界严格判定。预设目标需另核前缀不超过目标；固定图实际路径必要性不外推。左右障碍有三维仿射目标完整闭图实现。；**derived-checked** |

## DD2 原式反演与准确目标

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E753 | [DD2-ENVELOPE-SCOPE-EQUIVALENCE · C422 非空单边包络等值与完整窗严格差距](canonical/dd2_function_hypotheses.md#fh-envelope-optimality) ∧ [DD2-REVERSE-RAW-COMPENSATION · C430 原真残差与有符号锚界的双向精确补偿](topics/dd2/reverse_compensation.md#dd2-compensation-contract) | conditional → [DD2-ORIGINAL-ENVELOPE-INVERSE · C441 原两项式的数值逆与非正下降目标恢复](topics/dd2/reverse_compensation.md#dd2-original-envelope-inverse) | 含零原残差域、有限非负原模：两项式目标反演由危险层首端及归属给两道预算。非正下界且c<B+时与准确自由R目标逆等价，包含c<t；非正全域完整统一类有坏尺度见证。正下界、固定图及精确零集闭纤维另保限制，不反推一般整窗存在或动态。；**derived-checked** |

## DD1 在 DD2 中的恢复范围

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E754 | [DD2-REVERSE-A · C400 指定一般 A 的反向缺陷与几何尖锐性](topics/dd2/core.md#dd2-reverse) ∧ [DD2-RAW-GAUGE-FEASIBILITY · C417 非单调真残差可行域与完整前像障碍](canonical/dd2_function_hypotheses.md#fh-raw-residual) | conditional → [DD1-ZERO-SCALE-RECOVERY · C442 DD1 原前件嵌入、零输入缺口及精确修订](topics/dd2/dd1_recovery.md#dd1-zero-obstruction) | 同一允许边、某最近输入锚和完整线性真残差：DD1 一般有符号原前件进入 E0，正尺度兼容另保；将比例步长界延至受检零边恰需该边驻定。原正尺度上确界不能推出此门，任意小二周期有完整闭图、精确零集与全域覆盖。二次校准自带零条件，F 耗散及 L-tail 自动位置预算另核，不否定正尺度或原有效 C400/C285。；**derived-checked** |

## DD2 尖锐性与实现量词

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E755 | [DD2-REVERSE-A · C400 指定一般 A 的反向缺陷与几何尖锐性](topics/dd2/core.md#dd2-reverse) ∧ [DD2-CONVEX-SCALAR-REALIZATION · C426 闭凸线段与固定射线的单边标量实现](topics/dd2/target_geometry.md#dd2-convex-scalar-realization) | conditional → [DD2-HOMOGENEOUS-SAME-GRAPH · C443 固定二次数据的同一射线完整图全尺度达到](topics/dd2/dd1_recovery.md#dd1-homogeneous-fixed-ray-attainment) | 固定 n≥2、λ,ℓ>0、σ≥0 及二次 Φ(t)=−σt²、线性 ψ=ℓr：在预先固定射线 S*=R+e1 上把归一化最大构形作正比例图射线，与完整投影图合并；一个闭图 F 精确以 S* 为零集、完整近端全域覆盖，且每个正尺度有边达到 C400 三项包络取小所得的最优输出距离 m_L(σ)t。完整纤维逐一核验；不声称任意非齐次轮廓、任意固定目标或共同饱和轨道。；**derived-checked** |

## DD2 临界一步与实际轨道

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E756 | [DD2-HOMOGENEOUS-SAME-GRAPH · C443 固定二次数据的同一射线完整图全尺度达到](topics/dd2/dd1_recovery.md#dd1-homogeneous-fixed-ray-attainment) | conditional → [DD2-CRITICAL-FINITE-TERMINATION · C444 同边临界最优常数与全轨道两步终止并存](topics/dd2/dd1_recovery.md#dd1-critical-finite-termination) | 固定 n≥2、λ,ℓ>0，在 C443 的显式射线图取 σ=T(ℓ/λ)、a*=1、s*=λ/ℓ。所有完整边满足精确二次/线性证书，每个正尺度的同一边使两项最小常数同时取等，但特殊正输出不可能续接为特殊正输入，所以从任意初值的所有完整选择轨道至多两条非驻定边进入 S*，准确总长上界为 (1+λ/ℓ)d(x0,S*)。显式距离窗保全部选择局部不变；不推出所有临界图终止，也不声称与坏例相同的零集或逐输入数据。；**derived-checked** |

## DD2 维数限制与完整临界轨道

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E757 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) | conditional → [DD2-ONE-DIMENSIONAL-SHARP · C445 一维自由闭目标的准确一步值与三段临界门](topics/dd2/dd1_recovery.md#dd1-one-dimensional-exact) | 另固定 H=R、λ,ℓ>0、σ≥0、L=ℓ/λ、逐边某最近输入锚的二次下界 −σt²及完整真残差线性界。由一维最近锚重新分类输出位置，令 b=(1+√(1+4σ))/2，得到 m1=max{L/(1+L),min(Lb,b−1),min(L(b−1),b)}，不借二维取等。投影加边给每尺度完整闭图达到；m1<1 的准确 T1 在 L≤1/2、1/2≤L≤1、L≥1 为三段。临界双向块的固定图拼接保任意小全选择不变窗及真实二周期。自由闭目标不默认凸；固定图必要性、所有选择失败及额外受限类不在结论内。 原一步类无预设位置/数值帽，受检零处也用同一二次下界；局部反例给一列缩向零的显式全选择不变窗，不宣称任意指定窗均不变。；**derived-checked** |

## DD2 实际轨道与认证窗口

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E758 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) | conditional → [DD2-BOUNDED-CLOSURE-BOUNDARIES · C446 有界严格下降轨道的允许闭性与窗边界分离](topics/dd2/scalar_iteration.md#dd2-bounded-closure-boundaries) | 固定 H=ℝ、λ=1、S={0}、距离窗半径2、Phi(t)=-2t²、全域psi(r)=r。g(t)=t²于[0,1]且g(t)=(1+t)/2于t>1，完整J={0,反号g}反演为同一个闭图F，F(0)为全体实数、正输出唯一前像，全部母边满足原锚与完整真残差界。A在U=H仅删两条允许极限边；B保全域完整J但认证U=ℝ去掉正负1。两版覆盖、零驻定、全部选择不变、受检正距离严格，却均有有界合法链x_k=(-1)^k(1+2^(-k))、距离趋1。A缺允许图闭性，B缺认证窗内限输入。仅反驳一般充分定理的删项，不改C418标量必要性，不声称所有选择或连续单值近端均失败。；**derived-checked** |

## DD2 距离与点收敛的分离

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E759 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) | conditional → [DD2-BOUNDED-POINT-NONCONVERGENCE · C447 有界最近锚 PPA 的半阶与线性非收敛见证](topics/dd2/relaxation.md#dd2-bounded-circular-ppa) | 两个分别构造的三维普通 PPA 完整图，固定 λ=1、U=H。A 对任意 0<c≤1 取 S=ℝ²×{0}、F(u,v)=(f(v+v³)−f(v),v³)，f(v)=c(cos log\|v\|,sin log\|v\|)，差分零处延0；全域半阶真误差界 psi(r)=2√(r/c)、Phi=0或有效下界(1−c²)(g逆(t))^4，其中g(w)=w+w³于非负轴且c<1时正尺度下界严格正。B 对任意0<R≤1/2取S={0}×ℝ、a=t/√(1+t²)、h=sin log a−sin log t及cosθ=(t²+h²)/(2ta)，定义J的法向旋转和切向平移、窗外按比率齐次延拓，完整F=J逆−I；全域psi(r)=r，窗内Phi=−(a²+h²/2−t²/2)。两图均连续单值、完整近端同胚、精确零集及零驻定、各自受检距离窗内全部选择不变。A 的每个 v0>0（固定受检窗时 v0≤R）、B 的每个 0<t0≤R 的实际唯一轨道有界，距离与步长及完整真残差均趋零，强聚点分别为目标平面中的整圆和目标零线中的非退化区间，所以不点收敛。A另有平方步和有限、总长无限；B不声称平方步和有限。两分支不是同数据比较，不反驳额外全锚、单调或优化来源定理。；**derived-checked** |

## DD2 实际步与距离的零端合同

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E760 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) | conditional → [DD2-ASYMPTOTIC-ENDPOINT-SEPARATION · C448 距离趋零与渐近正则的两个零端缺口](topics/dd2/asymptotic_regularity.md#dd2-asymptotic-endpoint-separation) | 采用 E0 的一般原误差界而不附加 D04 的原点连续 gauge 条件；两个不同的 H=ℝ²、λ=1、U=H、精确 S=ℝ×{0} 完整普通 PPA：J=P_S 加正高度逃逸链 x_k→x_{k+1}，F=J逆−I。全部 J 非空、两图闭、零输入驻定，S 上 F={0}×ℝ且真残差0，正链输出唯一前像给真残差等于实际步，其余纤维为空且非输出。A 取 x_k=(k,2^(−k))、R=1、Phi(0)=0及正尺度Phi=−1、全域psi(r)=r；全窗全部边 a≤t/2，所有轨道距离几何趋零，但链步长趋1。B 取 t_k=1+1/(k+1)、u_0=0及u_{k+1}−u_k=1/[2(k+1)]、R=2、Phi=0、psi(0)=0及psi(r>0)=2；全部受检正边严格、全部轨道渐近正则，但整条链距离趋1、横坐标发散、平方步和≤3而总长∞。各自全选择距离窗不变，目标直接由固定图认证而非自由反推预算，不称所有选择失败，不声称有界轨道或连续单值/优化子类反例。；**derived-checked** |

## DD2 完整真残差与所选图值

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E761 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) | conditional → [DD2-TRUE-RESIDUAL-SEPARATION · C449 完整真残差几何趋零而所选步不趋零](topics/dd2/asymptotic_regularity.md#dd2-true-residual-without-selected-regularity) | 固定 H=ℝ²、λ=1、U=H、R=1、S=ℝ×{0}，z_k=(k,2^(−k))，完整 J(u,v)={(u,0),(u,v/2)} 加 z_k→z_{k+1}，F=J逆−I且允许全部完整边。J/F闭且处处非空，精确零集、零驻定；全域真rho(u,v)=\|v\|，链正输出纤维含短(0,v)及长(−1,v)。原psi(r)=r、Phi(0)=0及正尺度Phi=−1使整个U_R的E0成立，全部完整边a≤t/2，且对半边每尺度达到；全部窗内初值和全部轨道距离及真残差几何趋零，但沿同一链实际所选值的范数与实际步均趋1。保C448-A全部边而不改其身份；目标由固定图认证，不是自由反向预算。只给存在无界坏链，不声称单值或单调/优化子类反例。；**derived-checked** |

## DD2 指定目标的极限识别

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E762 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) | conditional → [DD2-TARGET-LIMIT-SEPARATION · C450 有限长极限的指定目标与零值闭性缺口](topics/dd2/target_identification.md#dd2-target-identification-boundaries) | H=ℝ、λ=1、S={0}、R=2、b_k=1+2^(−k)，原Phi=0、psi(0)=0及psi(r>0)=2，原域[0,∞)、Vpsi=H，不附D04原点连续。A/B共同完整J=P_{0}+链b_k→b_{k+1}+极限自环(1,1)，F=J逆−I闭，完整近端全域覆盖，Z={0,1}。A取U=H只删允许自环、不改F；B取完整允许J及U=ℝ\{1}。各自全部窗内边满足E0、正距离严格下降、零驻定、全选择覆盖/留域；所有轨道有限长度≤\|x0\|且强收敛0或1，实际步/真残差趋0，但指定整链趋1∈Z\S且总长1。C另改母J为P0+同链+窗外3→1、U=H且允许完整J；所有纤维闭、F(1)={2}、Z=S，窗口边及全选择长度均不变，但整链极限1非零点，母图不具零值闭性。三者分别攻击极限边允许性、限点受检性和跨点零值闭性；不声称距离趋零或共同连续目标，也不否定闭S+距离趋零的识别。；**derived-checked** |

## DD2 非幂次原模与实际轨道

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E763 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [DD2-ZERO-DEFECT-INTEGRAL · C420 零缺陷统一算子类的固定模积分充要性](canonical/dd2_function_hypotheses.md#fh-zero-defect-sharp) | conditional → [DD2-LOG-HALF-ORDER · C451 对数强化半阶真残差的非幂点率与长度边界](topics/dd2/nonpower_rates.md#dd2-log-half-order) | 每个β>0、B>max{β,1}取R=e^(-B)、λ=1、U=Vψ=H=ℝ²、Dψ=[0,∞)。g(a)=a(log(1/a))^β于0<a≤R、g(0)=0、外侧冻RB^β；w=ag连续严格增满射，ψ=w逆，Phi=0，预设φ=(a→sqrt(a²+w(a)²))逆。原E0能量与完整真残差认证a≤φ(t)。旋转F=g(\|\|y\|\|)Rπ/2 y的精确S={0}、rho=s=w(a)，目标取等；剪切F(u,v)=(-w(a),sgn(v)w(a)²/a)、a=\|v\|>0且零线置0，精确S=ℝ×{0}、rho=s=w(a)sqrt(1+g(a)²)，目标在每个正尺度严格。两图连续单值、完整近端全域唯一同胚、零驻定、窗内全部选择不变，最近输入锚积0；旋转与剪切的S不相同。任意正初始距离≤R（剪切任意横坐标）有t_k~2^β/sqrt(σ) k^(-1/2)(log k)^(-β)、s_k~2^β/σ [k(log k)^β]逆，σ分别1、2。两图正初始距离轨道有限长iffβ>1，尾~(2^β/(σ(β−1)))·(log k)^(1−β)；旋转点误差=t始终趋0，剪切β>1点误差等价尾量且无任何正幂点率，β≤1切向逃逸。每个q>1/2有ψ(ρ)/ρ^q→∞，且两构造图都无该指数的局部Hölder真误差界；χ~t²(log(1/t))^β、势有限iffβ>1。固定该ψ的C420零缺陷、U=H、全距离窗覆盖、含二维自由闭目标统一类中全部轨道有限长iffβ>1；非减目标复合给共同距离上界，β>1势给对数级点误差/尾长上界。不作固定图或更强正Phi必要性，不认定新颖性或非绝对可和点收敛主问题已闭。；**derived-checked** |

## DD2 距离势的正则性边界

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E764 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) | conditional → [DD2-POTENTIAL-REGULARITY · C452 有最小有限距离势却无非减或内点连续替代](topics/dd2/potential_regularity.md#dd2-potential-regularization-obstruction) | C452-v1 固定H=R²,λ=1,R=5/4,U=H,闭离散S={(0,10n)}；epsilon_n=2^(-n-3),t_n=1+epsilon_n,a_n=1+3epsilon_n/4，完整J=P_S加指定x_n→y_n，F=J逆-I。原ψ=id,Φ特殊尺度=t_n²/2-a_n²其余0，预设φ特殊尺度=a_n其余t/sqrt2，由原E0认证正尺度全部同数据边严格下降。完整F闭、近端全域非空、zerF=S、特殊正输出唯一前像rho=s=a_n，零驻定及窗不变。固定图全部轨道至多两非静步、长≤2t0；最小C=1非负支付Θ*在t_n取2a_n其余t，t≤Θ*≤2t。对任何有限正C，无处处有限非减或在1有有限右极限的支付势，因交错区间成本和发散/两端趋1成本趋1；故排内点连续、可微、有限凹及[1,t1]BV替代。只属该固定完整图精确边池，不授整个原数据类共同势，不授凸目标或连续单值近端；R缩至≤1障碍消失，不认定新颖。；**derived-checked** |

## DD2 原F条件的实质删项

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E765 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) | conditional → [DD2-ORIGINAL-F1-LENGTH · C453 保留原F1并删除F2的混合长度势](topics/dd2/original_f_conditions.md#dd2-original-f1-without-f2) | C453-v1 固定Hilbert H,闭非空S⊂zerF,λ,R>0,开U及同一允许关系在U_R全选择非空覆盖；每边保原E0同一最近输入锚、完整真rho∈Dψ和a≤ψ(rho)。[0,r*]⊂Dψ上原ψ连续严格增归零，R/2≤ψ(r*)，其余原域不要求单调。q(t)=λψ逆(t/2),P=∫₀ᵗu/q(u),P(R)<∞；[0,R]上D≥0,Phi≥−D,D0=0，正尺度原F1 D≤q²/4不变。无需原F2。W=(16√3/3)P+(3+2√3)q支付每条边s≤W(t)−W(a)，正尺度a<t、零驻定；起点W(t0)<dist(x0,Uc)保全部选择续接留域、有限长和S∩U点极限，尾≤W(tk)→0。先原rho阈值证明a<t，再评价q(a)避免逆域循环。原目标仍另认证，FI18只给安全曲线。ψ=r²,Phi=−t/8,R=1/8的完整连续F(u,v)=(−√\|v\|,7v)、唯一J给F1/F3而非F2、实际尾~√t/(√8−1)，原P单独不能支付且任何有效b均不能恢复同D的C419严格吸收。F3非增包络和直接P、共同普通逆窗的和函数逆积分同敛散，删F2不称积分严格弱化；不称常数最优或公开新颖。；**derived-checked** |

## DD2 原非单调模的长度必要性

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E766 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [DD2-RAW-GAUGE-LENGTH · C419 任意原真残差模的积分长度充分门](canonical/dd2_function_hypotheses.md#fh-general-length) ∧ [DD2-RAW-GENERALIZED-INVERSE · C429 原残差位移下界的前缀广义逆与正则性](canonical/dd2_function_hypotheses.md#fh-generalized-step-inverse) | conditional → [DD2-IRREGULAR-ZERO-DEFECT · C454 任意原误差模零缺陷完整类长度充要门](topics/dd2/irregular_zero_defect_length.md#dd2-irregular-zero-defect-length) | C454-v1 固定λ,R>0、含零原域Dψ、任意有限非负原ψ（无需可测/单调/连续），准确bψ=inf原rho max(λrho,t−ψrho)>0于(0,R]，Ib=∫₀ᴿt/bψ。Phi=0,U=Vψ=H的全部E0对象、同一目标和允许关系、完整真残差及全距离窗覆盖，空间含R²且不另删二维完整闭图精确S0全J对象；Ib有限iff每对象任意t0≤R全部允许轨道有限长。充分侧2Ib；必要侧同一二维闭完整图用dyadic好壳原域近极小rho、有限垂直旋转步、径向桥和首点辅助前像保完整纤维，加P0覆盖，特殊边只积于(0,0)、exactzero0、零驻定。真实壳链点→0而长度≥Σ好壳7u²/[64b(2u)]发散；同图任意小壳首点坏选择，投影支仍可终止，不授每初值或每选择失败。A_b=√(t²−b²)为连续非减安全界非声称最优，预设φ≥A_b保坏见证；强筛选另核。固定Phi≤0、Phi0=0且2[-Phi]+≤(1−δ)b²的同一严格吸收类亦充要。原ψ仅在4^-j取√rho其余0的稀疏例，原平方积分为0却Ib∞，不能外推连续分支公式。F可空值J多选；不授正Phi、固定好图、一维单点、连续唯一近端、最小化结构或b退化零情形，不认定新颖。；**derived-checked** |

## 完整 DD1 的非精确计算

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E767 | [RSL-DATA · C285 最近零锚与同窗真线性误差界](canonical/rleb_sharp_linear_frontier.md#rsl-envelope) ∧ [DD2-EXACT-JOINT-RELATION · C435 输出距离与真残差的精确联合代价](topics/dd2/joint_relation.md#dd2-joint-exact-cost) | conditional → [DD1-ROBUST-MARGIN · C455 DD1可观察停止余量、一步锐值与十步内层校准](topics/dd2/inexact.md#dd1-observable-margin) | C455-v1：有限维、同一F/lambda/闭S、全输入受检允许关系覆盖，所有边完整真界a<=ell rF及某最近输入锚积>=-sigma t²（含零）；L=ell/lambda,c=1+2sigma,b=(1+sqrt(1+4sigma))/2,h=max(1/b,sqrt((1+L²)/c)),m=L/h<kappa<1。真图输入误差E<=delta s,delta=h-L/kappa给全部接受输出a<=kappa d(x)、步<=b(1+delta)/(1-bdelta)d(x)，全部轨道绝对可和/点收敛；局部另有独立绝对帽与严格有限前缀。二维自由闭目标完整图类一步系数准确，非轨道必要性。具体非单调线性模型Richardson内层十次更新/十一次F评价；变lambda公式与一般零缺陷至多25%预算比较有明确前件。通用消元已见UI4-6，线性零缺陷与模型由C283覆盖；不认证新颖、自然应用或总成本优势。；**derived-checked** |

## DD2 固定图候选积分的非必要性

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E768 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) | conditional → [DD2-SHARP-GAUGE-FINITE-PAIR · C456 精确原幂模有限与无限长度连续双图](topics/dd2/finite_length_countermodels.md#dd2-sharp-gauge-finite-length-pair) | C456-v1 每实m≥2,R>0,H=R²,S0,λ1,U=VψH,Dψ全非负,ψ(rho)=rho^(1/m),Phi0,预设φ=(a↦sqrt(a²+a^(2m)))逆。Q=R_{π/2}，完整连续单值F_rad=\|y\|^(m−1)y和F_rot=\|y\|^(m−1)Qy均全域唯一同胚近端、exactzero0、零驻定与所有距离窗不变，完整rho=s=a^m，所有rho实现且原ψ逐点最小。共同E0独立认证目标，旋转取等径向严格更小；最紧实际锚分别a^(m+1)和0，不混称。两图全部初点点趋0；径向总长t0、尾tk且W=t支付，是凸f=\|y\|^(m+1)/(m+1)的唯一全局最小化近端；旋转每正初点同一真实轨道无限长。χΣ=bψ~t^m，其积分及原F3发散但F1/F2、δ1成立。径向实际s(t)=χΣ，所以任何正可测有效实际步下界的∫t/b亦无限；不排除所有距离势。不反驳C420/C454统一类必要性，不称首次精确模有限长或公开新颖。；**derived-checked** |

## DD2 真实角状态与距离投影不可续接

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E769 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [DD2-SHARP-GAUGE-FINITE-PAIR · C456 精确原幂模有限与无限长度连续双图](topics/dd2/finite_length_countermodels.md#dd2-sharp-gauge-finite-length-pair) | conditional → [DD2-ANGULAR-LENGTH-OBSTRUCTION · C457 连续角度图有限长度与下有界距离势障碍](topics/dd2/angular_length_obstruction.md#dd2-angular-length-obstruction) | C457-v1 每实m≥2,R>0,H=C=R²,S0,λ1,U=VψH,Dψ全非负,ψrho=rho^(1/m),Phi0,预设φ=(a↦sqrt(a²+a^(2m)))逆。βθ=π(1−cosθ)/4，正输入te^(iθ)以唯一a解t²=a²+2a^(m+1)cosβ+a^(2m)，α=arg(1+a^(m−1)e^(iβ))，Jx=ae^(i(θ−α)),J0=0；角导数界证明全域同胚，完整F=J逆−I连续单值、exactzero0、完整rho=s=a^m、原ψ逐点最小、零驻定及距离窗不变。每正t最小锚0和最大输出φ同边且仅输入角π实现，最小s=χΣ在角0实现；目标另由E0认证。真实主角[0,2π)非增不跨接缝，V=t(1+θ),V0=0支付每边，所有真实尾≤(1+θk)tk≤(1+2π)tk→0，点趋零。任何正可测有效步下界积分发散；精确距离投影含φ旋转无限成本伪链，故无有限非负或正窗有共同有限下界的有限实值距离支付势。伪链不能实际续接：最大目标强制角π而输出角已下降。无下界实值W_R(t)=2∫R^t u/χΣ(u),W_R0=0确实支付但零端−∞，不把C278更强全实值否定移用。不否定同数据统一类必要性，不称最小化、最优常数或公开新颖。；**derived-checked** |

## DD2 最佳尾与同图达到

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E770 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [DD2-ZERO-DEFECT-INTEGRAL · C420 零缺陷统一算子类的固定模积分充要性](canonical/dd2_function_hypotheses.md#fh-zero-defect-sharp) | conditional → [DD2-ZERO-DEFECT-OPTIMAL-TAIL · C458 零缺陷连续原模的准确旋转尾与最佳首项](topics/dd2/tail_envelopes.md#dd2-zero-defect-optimal-tail) | C458-v1 λ,R>0,全域原ψ有限连续非减ψ0=0,η(s)=ψ(s/λ),b0=(sqrt(s²+η²))逆,A0=η∘b0,χ=(id+η)逆；预设φ:[0,R]→[0,R]先核A0≤φ。Phi0,U=VψH的全部有限维E0对象、闭非空子零集、原完整rho、全R窗允许覆盖，类含二维闭完整精确S0全J。L*(t)=Σb0(A0^k(t))准确等于真实全类最坏尾和自由尺度池最小非负支付，同一个C420完整旋转每尺度/方向达到，平台用最小完整前像rho。贪心平方降幅G非增，任意路径Δ同总额且前缀和≥G，正部和+根号积分证明全尾最优；不称N步前缀最优。Iχ/2≤L*≤2Iχ，可积窗证书至多4倍不称4最优，尾截断误差≤2Iχ(A0^N t)。线性ψ=ell rho给(√(1+L²)+L)t准确值。严格增满射w=λψ逆,w=o(t),Iw有限则L*~2Iw~2Iχ，Stieltjes无需AC/正则变化/点态χ~w。一般U保覆盖和严格L*位置预算。非零Phi、更强目标或不含见证的子类不授准确性，不认定新颖。；**derived-checked** |

## DD2 尾预算量词反例

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E771 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) | conditional → [DD2-TAIL-QUANTIFIER-OBSTRUCTIONS · C459 全轨终止与三层统一尾预算分离](topics/dd2/tail_quantifier_obstructions.md#dd2-tail-quantifier-obstructions) | C459-v1 三个分别定义的H=R²=复平面,λ1,S0,R1,U=VψH,ψ√rho,Dψ全域,Phi0,预设φ=(sqrt(a²+a⁴))逆模型。辅助旋转Tz=(a/\|z\|)exp(-i arctan a)z有s=a²、锚积0且无限长，每链截最小N使成本≥n；有限正终半径a_n决定互不交链窗。完整J=P0加根边/有限链，F=J逆−I闭、全域近端覆盖、exactzero0、零驻定，真纤维每正输出仅唯一前像。A共根e1,r1=1/4,rnext=a_n/4：每真实路径有限终止但V(e1)=∞。B互异单位根exp(i/n)、同半径递归：每状态V有限但B_F(1)=∞。C根Rne1,R1=1,rn=Rn/4,Rnext=a_n/4：每精确尺度B_F(t)有限却B_F(Rn)≥n且Rn→0。各图三结论不混为一图；根锚非负、真EB及原目标由E0核，极限边均在P0。原Iχ发散故不否定积分充分性；F可空多值，不授连续单值或凸结构。J局部有界不称F局部有界。；**derived-checked** |

## DD2 线性模匹配目标尾常数

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E772 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [DD2-REVERSE-A · C400 指定一般 A 的反向缺陷与几何尖锐性](topics/dd2/core.md#dd2-reverse) | conditional → [DD2-MATCHED-TARGET-TAIL · C460 匹配反向预算的加法近最佳尾与慢收缩首项](topics/dd2/tail_envelopes.md#dd2-matched-target-optimal-tail) | C460-v1 λ,ell,R>0,L=ell/λ≥1/2,r0=L/√(1+L²)，预设A连续非减归零且r0t≤A(t)<t。原ψ=ell rho全域,Phi=−D，D=[(1+L^-2)A²−t²]/2恰匹配，D0=0。U=VψH的完整E0自由类含C400二维匹配旋转，全R允许覆盖。HA=ΣA^j,ZA=L^-1Σj≥1 A^j，真实全类最佳尾ZA≤Bmatch≤ZA+Lt，扩展实值；上界来自s≤A/L+L(t−a)，下界同图完整旋转真实步a/L。HA(R)有限时ZA+Lt支付每边且零消失，局部另用严格位置预算和覆盖。若HA(R)<∞且A/t→1则ZA/t→∞，Bmatch~ZA；NP伸缩指数L1首项2tlog(1/t)，调和目标∞。平台A仍核全部完整前像残差，F可多值J连续单值。更小D仅继承上界，不保原见证/首项；L<1/2分支、非单调A和任意signed数据不外推，不称Lt最优或新颖。；**derived-checked** |

## DD2 非单调原模的最佳尾

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E773 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [DD2-ZERO-DEFECT-OPTIMAL-TAIL · C458 零缺陷连续原模的准确旋转尾与最佳首项](topics/dd2/tail_envelopes.md#dd2-zero-defect-optimal-tail) ∧ [DD2-IRREGULAR-ZERO-DEFECT · C454 任意原误差模零缺陷完整类长度充要门](topics/dd2/irregular_zero_defect_length.md#dd2-irregular-zero-defect-length) | conditional → [DD2-RAW-GAUGE-OPTIMAL-TAIL · C461 一般原残差域的准确最佳尾上确界与闭图逼近](topics/dd2/raw_tail_envelope.md#dd2-raw-gauge-optimal-tail) | C461-v1 λ,R>0,0∈Dψ,任意有限非负原ψ且含零前缀sup→0，无需可测/连续/非减。m(q)=sup原rho min(ψrho²,(q−λ²rho²)+),p(t)=√m(t²)，预设φ先核p≤φ。Phi0,U=VψH的全部有限维E0类、原真rho、闭非空子零集、全R允许覆盖，包含二维闭完整exactS0全J。m和q−m非减,m连续1Lip,m(q)<q正q；q0=t²,qnext=m(q)，Tψ(t)=Σ√(qk−qnext)精确等于真实全类长度sup、原真残差尺度池值及闭尺度池值，池同值不等于端点可行。正部和给上界；θm有限链选同一原rho>0，P0+二维锚0主链+每正输出径向辅助前像保真rho；输入可撞但输出半径全异，辅助窗内同样认证φ，有限闭完整图全覆盖exactzero0。先θ↑1固定N逼近，再N→∞，不声称有限最优值同图达到。bψ正，Tψ非减，C454给Tψ(R)有限iff∫t/bψ有限，可积时≤2I；认证p≤φ保其坏见证。一般U用严格前缀预算；原前缀不消失、signedPhi、更强目标、连续单值子类必要性和黑箱算法不在范围。 承接C458的是ZT4–ZT5只用平方降幅序的比较，不导入连续非减原ψ假设。；**derived-checked** |

## 完整DD1之后的解选择稳定性

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E774 | [RSL-DATA · C285 最近零锚与同窗真线性误差界](canonical/rleb_sharp_linear_frontier.md#rsl-envelope) | conditional → [DD1-LIMIT-SELECTION-STABILITY · C462 完整DD1二次点率与非Hölder极限选择](topics/dd2/limit_selection_stability.md#dd1-limit-selection-stability) | C462-v1：H=R²,λ1,S=R×0,B=R=1/4,T(p,r)=(p+B min(sqrt(p+),\|r\|),r\|r\|/(1+\|r\|)),完整F=T逆−I全域连续单值非单调且exactzeroS。全部\|r\|≤R输入有唯一完整输出、rho=s、a≤rho/4、最近锚积≥−t²/16、零驻定与整带不变；L1/4,sigma1/16,DD1因子3/sqrt136<1。共同尾≤sqrt17 tk/3≤sqrt17 R^(2^k)/3，P连续回缩；每个非零法向轨道真实点误差Q2，p初值≤0比值1，p>0比值4/sqrt17。固定同r0=1/8、切向微扰epsilon的极限差在常数乘exp(−C sqrt(log1/epsilon))与exp(−c sqrt(log1/epsilon))之间，故非零初值处任意正阶两点Holder失败。r0可任意近零但固定后比较；不否定零点calmness或DD1收敛。原线性EB常数和统一sigma最小均核；未称最优根对数常数、独立代理复核或公开新颖性。；**derived-checked** |

## DD2 距离势之外的凸几何

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E775 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) | conditional → [DD2-CONVEX-GEOMETRIC-TAIL · C463 凸原近端无误差界几何尾与Hilbert维数障碍](topics/common_structure/compensation_methods_2.md#self-contracted-tail-boundary) | C463-v1：有限n、proper lsc凸f、S=完整非空argmin、λ固定、全域完整F=∂f及全部近端。未来点内积给阶梯自收缩，全锚给有界；已核arXiv1211.3227v1 Thm3.3与(2.2)/Defs2.1,2.5给Lk≤CnW(Kk)≤2Cntk，点趋S，未假定ψ/KL/距离积分。ℓ²正对角二次、λ1、初坐标1/j的完整唯一prox强趋0，但不交时间块每块长度≥1/(2ej)，故不能去有限维；该反例无零端整窗EB。不扩到一般单调图/非凸驻点/指定子目标。凸包宽度仍是几何支付，无新颖性认定。；**derived-checked** |

## DD2 距离势之外的全局极小化KL

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E776 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) | conditional → [DD2-EXACT-PROX-KL · C464 精确全局近端自动H3与KL真实有限长度](canonical/ppa_nonlinear_gauge_and_coupled_obstruction.md#exact-prox-kl-value-bridge) | C464-v1：R^n,proper lsc全局下有界f,λ固定,x0∈domf，所有全局prox极小解选择；每轨有一个标准limiting KL聚点z，则长度有限且点趋z∈Tλ(z),0∈Fréchet∂f(z)。全局最小化给H1、实际方向Fréchet/H2；平方和+前驱比较z给自动H3，任意强聚点的自身prox固定无需KL。凹KL递推含首出球步并锁域后望远镜，尾≤s前一步+2ϑ能级。无先验全轨有界/域连续/误差界要求，仍以该轨存在KL聚点为适用前件。多值全局prox不等于全部驻点J；四次多项式坏边破H1，±1/√2驻点二周期有非临界KL聚点而长度∞，0固定可为严格局部最大，指定闭S另识别。不改C311，不宣称新颖。；**derived-checked** |

## DD2 低于半阶的完整点失败

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E777 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) | conditional → [DD2-SUBHALF-BOUNDED-CIRCLE · C465 精确低幂全域完整近端的有界圆聚点及幂次前缀](topics/dd2/relaxation.md#dd2-subhalf-bounded-circle) | C465-v1：任意0<q<1/2,K,λ,R>0及0<r°≤1，m=1/q,ν=2m−2,K*=2r°^(−1/m),d=(K/(K*λ^q))^(1/(1−q))。H=R²×R,S=R²×0,U=Vψ=H,Φ0,ψ=Kρ^q全域；g(v)=v+sgn(v)\|v\|^(2m−1),θ(a)=a^(2−m)/(m−2),f(v)=r°(cosθ(\|v\|),sinθ(\|v\|))于v≠0,b=f∘g−f非零处,b0=0,F(y)=dF*(y/d)/λ,F*(u,v)=(b(v),g(v)−v)。差分积分夹逼给连续完整原图、全域同胚J、exactzeroS、完整ρ=s/λ及原全域真界，最高局部幂准确q，K不称最优。c=λK^(−1/q),φ=T_c⁻¹预先数据认证，实际后继更小；任意R全距离窗不变，所有正初距/正负高度轨道有界、准确聚点为平面整圆，t~d(νk)^−1/ν,s~dr°(νk)^−m/ν,平方和≤t0²,前缀~dr°(νN)^((m−2)/ν)/(m−2)。零面驻定；全锚实际失败，非单调且不属凸全局近端子类。r°<1正锚仍o(t²)，不是固定正二次。C447仅提供差分结构先例，新相位和精确q自足核；半阶已可能整圆，不称定性首次。SF8半阶Φ0全类O(logN)比较独立，不移到负预算或预签全部最优率；U=H不授任意小位置窗，无新颖性认定。；**derived-checked** |

## DD2 纯幂削弱的闭仿射反向

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E778 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) | conditional → [DD2-AFFINE-BOUNDED-CYCLE · C466 闭仿射零线与处处非空原图的完整有界周期族](canonical/dd2_power_defect_finite_length.md#dd2-affine-subcritical-cycle) | C466-v1：q,K,λ>0，H=R²,S={0}×R,c=λK^(−1/q),u(r)=c\|r\|^(1/q)。完整J(r,v)向v≤0加u、向v≥0减u，v=0保双支；全部原F(r,w)为(0,−u/λ)当w≤u、(0,+u/λ)当w≥−u，条件片并覆盖全部输出。两图闭且处处非空，F每纤维≤2值，exactzeroS，r=0驻定。每边a=t=\|r\|,s=u,完整rho=u/λ,Kρ^q=a，唯一输入锚(0,v)内积−u²；全域Phi*=−c²t^(2/q)和psi精确，K最小且q最高局部幂。任意M>0,0<p<2/q取c²R^(2/q−p)≤M，全部受检边通过原Phi=−Mt^p；p=2/q,M≥c²也通过，q>1覆盖其临界坏侧而不替代q≤1较小锐常数。盒\|r\|<T,\|v\|<V且V>u(T)全输出不变，T≤R，V=2u(T)给任意小同图位置窗；每正距所有轨道有界、恒正距/步/残差、不收敛且无限长，±u/2实际2周期，零输入另驻定，不声称所有路径最终同周期。违反每个严格phi，故只反驳弱数据认证A，不反驳满足Sigma的DD2。多值非单调，不授唯一连续近端或凸全局最小化；C415/C416旧身份不变，无新颖性判断。；**derived-checked** |

## DD2 强幂连续完整反向

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E779 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) | conditional → [DD2-CONTINUOUS-AFFINE-INVOLUTION · C467 连续单值仿射零集的完整近端对合与任意小二周期](canonical/dd2_power_defect_finite_length.md#dd2-affine-continuous-involution) | C467-v1：d≥1整数,q>1,K,λ>0,m=1/q,c=λK^(−1/q)，H=R^d×R^d,S=R^d×0。h(t)=sqrt((c²t^(2m)−4t²)_+)，f(v)=h(\|\|v\|\|)v/\|\|v\|\|且f(0)=0，T=(u+f(v),−v)，F=(f(v),−2v)/λ。奇连续f给I+λF=T=T^−1，全域连续单值原F、完整近端同胚、精确零集S与零驻定。全边a=t,s²=max(c²t^(2m),4t²)，真rho=s/λ，ψ全域有效；小窗ct^(m−1)>2时取等、K最小/q最高、锚积−c²t^(2m)+2t²。0<p<2/q,M>0取c²R^(2/q−p)≤M；p=2/q,M≥c²也过指定Φ=−Mt^p。每正初距exact2cycle，距/步/ρ恒正，有界不收敛L∞；u+f(v)/2和\|\|v\|\|守恒给同图任意小开位置窗且全部F值趋零。不是自由逐尺度次项锐性，不授q1最优常数/单调凸类/任意严格φ；坏图否定弱预算认证A而不否定DD2。；**derived-checked** |

## DD2 明确结构类的必要指数

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E780 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) ∧ [PPA-HOLDER-DEFECT-FINITE-LENGTH · C399 输入距离幂次缺陷与 Hölder 真误差界的有限长度门](canonical/dd2_power_defect_finite_length.md#dd2-power-defect) ∧ [DD2-REVERSE-A · C400 指定一般 A 的反向缺陷与几何尖锐性](topics/dd2/core.md#dd2-reverse) ∧ [DD2-GAUGE-LENGTH · C401 一般函数误差界的积分长度势](topics/dd2/core.md#dd2-general-gauge) ∧ [DD2-REVERSE-RAW-COMPENSATION · C430 原真残差与有符号锚界的双向精确补偿](topics/dd2/reverse_compensation.md#dd2-compensation-contract) ∧ [DD2-CONTINUOUS-AFFINE-INVOLUTION · C467 连续单值仿射零集的完整近端对合与任意小二周期](canonical/dd2_power_defect_finite_length.md#dd2-affine-continuous-involution) | conditional → [DD2-POWER-STRUCTURED-NECESSITY · C468 固定连续仿射类的全系数必要指数与单点边界](canonical/dd2_power_defect_finite_length.md#dd2-power-necessary-subclasses) | C468-v1：固定p,q,K,λ>0、H=R²×R²和S=R²×0，类C为全域连续单值F、exactzeroS及I+λF同胚；完整J，U=H，原ρ域[0,∞)。每M>0,R>0要求全t≤R边锚≥−Mt^p且a≤Kρ^q；SN2保子类非空。先∃φ*（在M之前选择且与M无关），它在[0,R*]连续非减、φ*(0)=0且正尺度严格下降；再∀M>0∀R>0∃0<r≤min{R,R*}(依参数不依F)∀认证F给全部小窗A，当且仅当pq>2。同∀M∀R∃r∀F量词下全轨finiteL、距0和点S，当且仅当pq>2且q>1/2。反向只需一个认证R0和同图任意小失败；低q法向旋转/q1定旋或线性shift-flip/强q C467(d2)均同C，半阶PL7保精确真模且pq>2时仍保原认证φ*。C401仅承担充分积分；半阶反向由本规范PL7–PL11完整旋转与实际级数独立证明，不由积分发散直接反判。固定M仍WR1临界好侧/M0，M0长度门q>1/2而p退出；不声称当前仿射类q1最优系数。另有限维单点S子类允许多值J：q>1任p>0,M≥0，根帽→0与s≤t+a给s≤2t,a≤2^q(K/λ^q)t^q，指定κ后尾≤2t/(1−κ)，局部严预算保首出边；q1,L<1/2单点尾≤t/(1−2L)。必要性不授固定图/紧φ/更强signed/一维或径向结构，无最优率或新颖性判断。；**derived-checked** |

## DD2 纯幂精确动态达到

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E781 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) | conditional → [DD2-POWER-GREEDY-REALIZATION · C469 原纯幂最坏距离包络的完整同图逐步取等](topics/dd2/power_rates.md#power-greedy-realization) | C469-v1：固定p,q,K,λ>0,M≥0，Φ=−Mt^p,ψ=Kρ^q全域，c=λK^(−1/q),m=1/q,h=K/λ^q；OR2好门M0或p>2/q或临界M<c²/2(q<1)、T(K/λ)(q1)、c²(q>1)。E0同一存在最近输入锚和完整ρ；小窗MD=min{G_m⁻¹(t²+2D),hB_D^q}连续严格增且0<MD<t。所有受检边a≤MD。∀t0∈(0,R]∃H2自由闭S的完整闭F、全域非空J及同一轨道，所有k同时t_k=MD^k(t0),s=c t_next^m,真EB和原缺陷取等。能量锚P=s−D/s,Y=sqrt(t²−P²)，根锚P=t,Y0；相邻锚平方距交点在步区间给全部最近性。J=P_S加同向全链，F=(J⁻¹−I)/λ，exactzeroS、零驻定、全距窗不变，正输出唯一前像。总步长可和时e=L，总步长发散时点无界但距0；不交换成∃F∀连续t0。原类认证φ必支配MD；不授更紧额外φ/固定S/连续单值类，F允许非输出空值。OR/BR自足核好门与活动支，未用文献新颖性判断。 S06.09的FX1–2将S上全部投影原值写为2λ<v,z−y>≤\|\|z−y\|\|²的交，正链输出唯值、其他空；逐值反代穷尽全部根。F在初链输入空不妨碍J覆盖，非终止正步轨道恰链后缀；为同一身份的显式支持，不增加结构类量词。；**derived-checked** |

## DD2 纯幂最优尾与实际速率

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E782 | [DD2-POWER-GREEDY-REALIZATION · C469 原纯幂最坏距离包络的完整同图逐步取等](topics/dd2/power_rates.md#power-greedy-realization) | conditional → [DD2-POWER-EXACT-TAIL-RATES · C470 原纯幂完整类的准确全尾与最佳三种速率](topics/dd2/power_rates.md#power-exact-tail) | C470-v1：同C469固定原数据好门，足够小固定活动支窗。W(t)=Σc[MD^(j+1)(t)]^m，正t有限iffq>1/2；有限时连续非减零消失。能量支的有限前缀虚拟补零、D非减、等总平方和及正部和积分给L_prefix≤W，虚拟跳零不是原边；根支用s≤B直接比较。开U保全输入覆盖及拟出界边原真模，x0∈U_R,W(t0)<d(x0,Uc)先排首出再续接得点S∩U。全空间每t0所有k准确共同距MD^k、有限侧点/尾W(MD^k)，C469同图全时取等；低半阶保距离率，匹配尾W∞真实实现，无共同点收敛保证。q<1距指数1/(2m−2)、有限侧点/尾(2−m)/(2m−2)，RT1–2给准确常数；q1准确R底数κ*且距/尾Q比κ*，W~κ*t/[L(1−κ*)]；q>1非临界β,b*按BR4、Q阶ω=qβ，距系数h b*^q、点/尾b*h^β，W~b*t^β；强幂正好临界τ=sqrtM/c，距R底数τ^q、点/尾τ、W~sqrtM t^m/(1−τ)，尾Qτ。真实步尾等价与可和乘积支撑Q和端点R；不把R替换点Q。C458仅是零缺陷比较先例，此页重证负纯幂版本，不改其身份；不授任意signed/更紧φ/指定结构类或S12复杂度，无新颖性声明。；**derived-checked** |

## DD2 点误差Q与R的锐边界

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E783 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) ∧ [DD2-POWER-EXACT-TAIL-RATES · C470 原纯幂完整类的准确全尾与最佳三种速率](topics/dd2/power_rates.md#power-exact-tail) | conditional → [DD2-POWER-POINT-Q-BOUNDARY · C471 强幂好临界的点Q锐门与线性模R/Q分离](topics/dd2/power_rates.md#power-point-q-boundaries) | C471-v1：A固定q>1,p2/q,0<M<c²,Kλ>0,τ=sqrtM/c、C470原自由完整类及认证φ。τ<1/2时最佳共同limsup e_next/e=τ/(1−2τ)，τ≥1/2无有限共同系数；全类点Q线性iffτ<1/3，全部τ仍保R底数τ。完整变号链任0<g<1/2且g≤τ，t_j=g^(qj)t0,s_j=gc t_j^m,p_j=x_j+ε_jt_j，δs0>3t0保全部最近性；J=P_S加链闭完整，真ρ=s/λ，EB等号和锚≥−Mt^(2m)，零驻定/全距窗。稀疏n_l=l²+l负号其余+给limsup g/(1−2g)；τ≥1/2以不同g图逼近，不称单图无穷比。B固定λ1,K4,q1,M0,p任意，S=R×0,T(u,v)=(u+δ(\|v\|)\|v\|,.8v)，δ(.8^k)按模3为.4,−.4,−.4并线性插值；完整T同胚、F=T⁻¹−I连续单值，真EB与非负锚全边，原φ=.99t由4/sqrt17认证。全轨finiteL/R点率，在相位0真实点平方误差增加(27/305)t²，故非Q线性；只反驳线性参数一概升级，不是q1全部参数分类。A不转授连续单值或固定凸目标，公开新颖性未核。；**derived-checked** |

## DD2 一般函数准确混支全尾及幂次恢复

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E784 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) | conditional → [DD2-GENERAL-MONOTONE-EXACT-TAIL · C472 单调缺陷与可逆原模的准确混支全尾](topics/dd2/functional_power_recovery.md#general-monotone-defect-exact-tail) | C472-v1：λR>0，有限维E0、闭非空S⊆zerF，每允许边某同一最近输入锚和完整真ρ；原Φ=−D，D[0,R]连续非减非负D0=0，原ψ[0,∞)连续严格增无界ψ0=0。先给φ0=0、φ<t，并认证µ=min{(a²+g(a)²)⁻¹(t²+2D),ψ(B/λ)}≤φ，g=λψ⁻¹、B=(t+sqrt(t²+4D))/2。ℓ=g∘µ，W=Σℓ(µ^j)在全部正尺度同为有限或∞；有限时连续非减零端0，全部实际边s+W(a)≤W(t)、零驻定，允许任意混支。局部U_R逐点覆盖及全边原数据含首出输出，W(t0)<dist(x0,Uc)给全部轨道留域、距离≤µ^k、点≤实际尾≤W(tk)。反向U=Vψ=H、含二维自由闭精确零集完整闭F/J全域覆盖，每t0一个固定完整投影加链图全部k同达t/步/锚/真EB；有限W同达点/尾，W∞点轴向无界而距离趋0，故统一类finiteL iffW(R)<∞且W最小共同非负距离支付。P用P(t)≥s+P(a)扩展实义，无∞−∞；F非输出可空。自足GT的H*=min{B²−t²+µ²,2D}单调配对证明不依C470或固定分支，GT8同轨无限换支。纯幂仅代标量BR即恢复门与准确尾率；点Q另C471。必要性不授固定图/指定S/连续单值/更紧额外φ/非单调Dψ；更强Φ只继承正向；公开新颖性未核。；**derived-checked** |

## DD2 单点次临界的准确下降及同图最坏尾

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E785 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) | conditional → [DD2-SINGLETON-SUBCRITICAL-EXACT-TAIL · C473 固定单点次临界的准确下降与最小真实尾](topics/dd2/singleton_subcritical.md#singleton-subcritical-exact) | C473-v1：有限维H维数≥1、固定S={z*}⊆zerF，λ,K,M,p,q>0、p<2/q，原Φ=−Mt^p含0及全域原ψ=Kρ^q、完整真ρ。q>1或q1且L=K/λ<1/2。任给原认证R₀>0存在统一R≤R₀独立于F/轨道：c=λK^(−1/q),m=1/q,h=K/λ^q，µsp为ca^m−a=t的小逆(q>1)或L t/(1−L)(q1)，Psp=t+2Σµsp^j。所有边a≤µsp、s≤t+a、s+Psp(a)≤Psp(t)，正尺度µsp<t，零驻定；B_D→0先排远逆。原预设φ0=0、正尺度0≤φ<t在此类统一认证iffµsp≤φ，不把φ另作未声明筛图假设。开U，U_R逐点非空覆盖、全部允许边原输出含首出边，严格Psp(t0)<dist(x0,Uc)给全选择留域、finiteL、点趋z*，点误差恰t，Psp最小共同实际尾/非负支付而非最佳点界。反向U=Vψ=H：一个全域连续单值F和完整同胚J，exactzeroS，原R₀全部输入数据保持，所有t0≤R/方向/全部k同时达µsp及Psp。三段反号径向T以小逆、慢桥、比例段延拓，F=(T⁻¹−I)/λ完整；全域真EB、负预算到原R₀。q>1 µsp~ht^q且严格大于ht^q，Psp=t+2ht^q+o(t^q)，目标C_A t^q iff C_A>h，距/点/实际尾最佳Q阶q系数h；q1 Psp=t/(1−2L)、准确共同逐步Q因子L/(1−L)，目标κt允许该等号。自足SP1–SP11只用定义，C468/C427为先例不作隐含输入。M0不含；更强signedΦ只继承正向，其他S/q及额外输出/更紧φ筛图不转授反向，pM可松，公开新颖性未核。；**derived-checked** |

## DD2 凹幂长度常数及局部位置端点

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E786 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) | conditional → [DD2-POWER-TAIL-EQUALITY-BUDGET · C399-v2 显式凹幂真实尾与位置预算等号](canonical/dd2_power_defect_finite_length.md#dd2-power-tail-acceptance) | C399-v2：有限维H、闭非空S⊆zerF、开U、λ,K>0、M≥0,p>0,1/2<q<1，R₀>0，U_(R₀)全输入允许𝒥覆盖、每边含首出输出的完整真ρ与某同一最近输入锚，原Φ≥−Mt^p含0、原幂ψ=Kρ^q全域。M0或p>2/q或p=2/q且2M<c²，c=λK^(−1/q)。m=1/q,α=2−m,ν=2m−2，选b∈(0,c),δ∈(0,1],0<R≤R₀独立于F/轨道，使(b/c)^q+bR^(m−1)≤1、2Mt^(p−2m)≤(1−δ)b²。C=2/(αδb),P=Ct^α,γ₀=δb²/2,η=δb³t^(3m−2)/4。正尺度实际边s≥bt^m、δs²≤t²−a²、a≤t−γ₀t^(1+ν)、s+P(a)+η(t)≤P(t)，零驻定。预先给φγ的0<γ<c²/2−M*（M*=M于正M临界，其余好支0）后选γ≤γ₀及小窗认证；其他原目标不改名。x⁰∈U_R且P(t0)≤dist(x0,Uc)给全部允许轨道留U_R、极限在S∩U，实际尾≤P(tk)、点≤尾、距离多项式率；含首边有限前缀先留域再覆盖，正初距共同余量η(t0)>0，不先假定无限合法轨。零初值/触零另处理；完整全选择仅当𝒥=J。TL1–TL3自足，不改C399-v1严格预算；FT12为内部机制先例。该≤不授任意势或其他同形C，J≡0在P=t或R^(1−α)t^α时等号首出界。C为明确充分常数，最佳首项/指数另C470，q范围外及坏缺陷另完整反例，不认定公开新颖性。；**derived-checked** |

## DD2 相对DD1的完整实际模型严格扩张

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E787 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) ∧ [DD2-REVERSE-A · C400 指定一般 A 的反向缺陷与几何尖锐性](topics/dd2/core.md#dd2-reverse) ∧ [DD2-REVERSE-RAW-COMPENSATION · C430 原真残差与有符号锚界的双向精确补偿](topics/dd2/reverse_compensation.md#dd2-compensation-contract) ∧ [DD1-ZERO-SCALE-RECOVERY · C442 DD1 原前件嵌入、零输入缺口及精确修订](topics/dd2/dd1_recovery.md#dd1-zero-obstruction) ∧ [DD2-POWER-TAIL-EQUALITY-BUDGET · C399-v2 显式凹幂真实尾与位置预算等号](canonical/dd2_power_defect_finite_length.md#dd2-power-tail-acceptance) | conditional → [DD2-DD1-STRICT-OPERATOR-SEPARATION · C474 完整算子的DD2有限长与DD1统一收缩分离](topics/dd2/operator_separation.md#dd2-dd1-strict-operator-separation) | C474-v1：任意q∈(1/2,1),K>0，m=1/q,H=R²,S0，固定F=K^(−1/q)\|y\|^(m−1)Qy且F0=0。每个有限固定λ>0，c=λK^(−1/q),ν=2m−2,α=2−m，取正R且c²R^ν≤1，U=VψH，原Φ0/ψ=Kρ^q全域、先给φλ=t/(1+c²t^ν/4)。DS4穷尽全域完整唯一近端，F/J连续闭、exactzero0、真ρ=s/λ和EB等号、同锚0、全部距窗/中心球不变。计算µ解a²+c²a^(2m)=t²，正尺度µ<原φ（零均0）、能量支Σ>0；F1–F3同窗过。全部实际初值尾≤2(1+c²R'^ν)^(m/2)t_k^α/(αc)对每R'≥t0，故finiteL/点0；认证φ窗R不外推成任意R'。每固定λ每κ<1及任意小零输入/输出邻域、距窗/正残差帽均有真实a>κt，且任何有限线性真模失败；完整单值使覆盖选择不能绕开。每正轨t_k~[(νc²/2)k]^−1/ν、ratio与根率1，故距/点非Q/R线性。DD1映射同合同保真ρ/零/覆盖/位置及正尺度signedΦ；σ_R<T(L)保证可选共同κ而非任意外给φ，原Φ(0)<0的驻定情形进入主式另列Φ_main(0)=0证书，E0/R/G保原零值；得到严格逆失败，不授其他旧理论包含。校准旧λK1 q3/4 F₋=−a y+a^(1/3)Qy：H₋全域严增排所有根，R₋2^-14、Φ₋−t³、ψ₋ρ^.75、预设G⁻¹(t²+2t³)Σ取等；实际EB正边严格、K1最小共同而非逐点取等，C399-v2 bδ.5 C12给小窗尾，a/t→1排DD1。主族同F所有λ成立，但换λ需重选φ/窗；负锚只λ1且预算小窗。DS自足，PL7图型为先例，C456 m≥2身份不改；不声称公开新颖性或预验后项。；**derived-checked** |

## DD2与指定旧普通RLEB的实际比较

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E788 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D02 · 全对 RL 与指定尺度](foundations.md#d02) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) ∧ [DD2-DD1-STRICT-OPERATOR-SEPARATION · C474 完整算子的DD2有限长与DD1统一收缩分离](topics/dd2/operator_separation.md#dd2-dd1-strict-operator-separation) ∧ [GP-ONE · C209一步三分支能量与合法逆截断](canonical/generalized_ppa_modulus.md#gpm-theorem) ∧ [GP-CONV · C209全部核轨道留域/有限长/点极限](canonical/generalized_ppa_modulus.md#gpm-theorem) ∧ [GP-SHELL · C212弱EB壳层长度及固定T2严格例](comparisons/2026_08_gppa_nfb/gppa_nonlinear_kernel_theorem.md#ngk-shell) | conditional → [DD2-OLD-RLEB-SEPARATION · C475 旧普通RLEB统一门的完整模型分离及旧壳层边界](topics/dd2/operator_separation.md#dd2-old-rleb-separation) | C475-v1：C474同一H2/S0完整连续单值F=K^(−1/q)\|y\|^(m−1)Qy，q∈(.5,1),m1/q，每个有限固定λ>0。任意共同开零输入/输出窗、正距离/真残差/图值帽及逐点覆盖块/允许支，完整唯一根强制所有小输出球，任意旧Ψ≥Kρ^q于全小残差段。全域Cayley C¹导数DOD⁻¹、D=diag(1,sqrt(m))给最佳全域全对RL系数sqrt(m)，不是局部最小模；零锚反射=t迫Ω≥t，裸全对/EB/Dini/coverage/域都可过。任意直接商≥Kλ^(−q)t^(q−1)→∞；可逆Ψ⁻¹≤K^(−1/q)t^m使A/V≥1/(1+c²t^(2m−2))→1。故原普通P1–P4、C02-v2/v3、C09以及S19一般可逆uniform energy和当前线性能量不能认证，未反驳这些条件定理。DD2原先给φ=t/(1+c²t^ν/4)、原Σ、F1–F3及全实际finiteL同C474；q2/3,Kλ1且0<t0≤1具体尾≤4·2^(.75)sqrt(t_k)，t_k~2/k，零初值另驻定。RS7另保同Id C209：q≤2/3任意有效τ≥µ使ΣBτ^j∞，q>2/3精确Ψ/全对Ωsqrt(m)t/a_diss0使τµ并可和；GP-ONE/CONV仅用于此已核后续证书映射。C212全所用零锚单调版处理全主族，Lsh=2t0+2^m t0^(2−m)/(c(1−2^(m−2)))，原同图/Id/域/真残差均核；GP-SHELL用于此正面边界。不要把指定旧统一合同扩成全部历史方法或新颖性/全类包含，C474身份不改。；**derived-checked** |

## DD2非单调模型与固定单调近端路线的边界

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E789 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) ∧ [DD2-DD1-STRICT-OPERATOR-SEPARATION · C474 完整算子的DD2有限长与DD1统一收缩分离](topics/dd2/operator_separation.md#dd2-dd1-strict-operator-separation) | conditional → [DD2-LOCAL-SPD-EXPANSION · C476 有限长DD2近端的每个固定SPD局部扩张](topics/dd2/operator_separation.md#dd2-nonmonotone-complete-operators) | C476-v1：C474主F₀=K^(−1/q)\|y\|^(m−1)Qy,q∈(.5,1),m1/q,K>0，同一F每有限固定λ>0；负F₋=−\|y\|y+\|y\|^(1/3)Qy仅λ1、原R₋2^-14。全部原纤维/全域完整唯一根、exactzero0、零驻定/覆盖、原预设φ/Σ/F1–F3及真实finiteL/点0保C474，欧氏证书不迁移W。每固定SPD W、每共同开零输入/输出窗及正距离/真残差/两类图值帽，存在两条实际原边位于原认证窗而J在W范数严格两点膨胀。取w₁≤w₂的e₁,e₂=Qe₁，输出r e₁,(r/2)e₂；主dot=βr^(m+1)(w₁2^-m−w₂/2)<0，完整平方gap=-cA_Wr^(m+1)+c²B_Wr^(2m)；负dot=(w₁2^(−4/3)−w₂/2)r^(7/3)−(w₁+w₂/8)r³且正平方O_W(r^(8/3))，负首项确保任意小r，欧氏r≤2^-15显保R₋。任意γ>0的单调A固定W预条件若仅含两边即迫A图含(y_i,(λ/γ)WF(y_i))，负积矛盾；故同原J不能在小全输入窗为单调/极大单调/凸prox，亦非W非扩张或常规θ平均。量词∀W∀窗∃点对，非一个点对全W；不排稀疏政策/逐步变度量/非线性共轭/换算法。F=−2I,J=−I说明不可从非单调直接猜NE失败。GP-SHELL仅为对照边界而非本命题的合取依赖，保主零锚族C212已有finiteL正面，负锚另有局部weakMinty比→0和δ7/8，未据此自动导外部定理；不授公开新颖性或改C474/C475。；**derived-checked** |

## 函数型 DD 和同伦覆盖

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E790 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [DD3-UNIFORM-ANCHOR · 参数区间的全图最近输入锚下界](topics/dd2/global_proximal_solvability.md#dd3-global-coverage) ∧ [DD3-FINITE-TOPOLOGY · 有限维非空凸值与半连续性](topics/dd2/global_proximal_solvability.md#dd3-global-coverage) | conditional → [DD3-GLOBAL-COVERAGE · C477 有限维函数型 DD 全局近端可解](topics/dd2/global_proximal_solvability.md#dd3-global-coverage) | C477-v1：有限维 R^n，S 非空闭且 S⊂zer F，固定 c>0；全部 (y,u) 及 0<μ≤c 的最近输入锚条件，负部在每个共同有界距离窗统一有限。F 全域非空值，下半连续闭凸值或上半连续紧凸值。平移同伦先由 DD2 步帽控制位移，再由 Schaefer 或多值 Leray–Schauder 得 ran(I+cF)=R^n。指定截断图、轨道留域及收敛须另核。；**derived-checked** |

## DD2 分段式反解步长

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E791 | [DD2-REVERSE-RAW-COMPENSATION · C430 原真残差与有符号锚界的双向精确补偿](topics/dd2/reverse_compensation.md#dd2-compensation-contract) | conditional → [DD-PARAMETER-INVERSE · C479 DD 补偿的步长反演](topics/dd2/parameter_selection.md#dd-parameter-inversion) | C479-v1：D≥0 和原残差模在候选参数中共同有效，0<A(t)<t；解原Σ的中支和高支，并保危险残差首端开闭，得到逐尺度证书。共同参数还需与原可解和窗交集，固定图实际收敛不由此反向刻画。；**derived-checked** |

## 原角度与线性误差界的共同选参

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E792 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) ∧ [PPA-TWO-ANCHOR-ANGLE · C381 双最近零锚的角度与误差界锐门](topics/common_structure/two_anchor_angle_inverse.md#two-anchor-angle) ∧ [DD-PARAMETER-INVERSE · C479 DD 补偿的步长反演](topics/dd2/parameter_selection.md#dd-parameter-inversion) | conditional → [DD-PARAMETER-RAW-ANGLE · C480 原算子角度与变步长有限长](topics/dd2/parameter_selection.md#dd-parameter-raw-angle) | C480-v1：连续单值有限维，指定零点闭球上原图角度 μ<1 对所有相关锚成立且真线性误差界有效。球面同伦给所有正λ的球内根，两种支付给指定目标比例的共同可行半直线。严格位置预算下全部允许变步轨道有限长并趋S。范围为局部允许根。；**derived-checked** |

## DD2 临界补偿与准确物理尾

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E793 | [DD2-GENERAL-MONOTONE-EXACT-TAIL · C472 单调缺陷与可逆原模的准确混支全尾](topics/dd2/functional_power_recovery.md#general-monotone-defect-exact-tail) | conditional → [DD2-COMPENSATION-QUOTIENT · C482 DD2 联合余量商与物理计步、尾长](topics/dd2/index_quotient.md#dd2-compensation-quotient) | C482-v1：原最近输入锚、完整真残差、D非负连续非减、原严格可逆ψ。固定1<m<2、ν>2m，g与正余量ε分别可比t^m、t^ν log(e/t)^β。能量坐标与壳总变差给真计步、有限实际最坏尾首项和任意两证书之间的锐乘法界。允许有符号余量的加性商给临界半径A。反向属自由闭目标完整图；局部正向另核覆盖和位置。；**derived-checked** |

## DD1 同边指数的真实扰动分离

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E794 | [RSL-FACTOR · C285 非空参数与精确统一一步因子](canonical/rleb_sharp_linear_frontier.md#rsl-factor) ∧ [DD2-GENERAL-MONOTONE-EXACT-TAIL · C472 单调缺陷与可逆原模的准确混支全尾](topics/dd2/functional_power_recovery.md#general-monotone-defect-exact-tail) | conditional → [DD1-PAIRED-INDEX · C483 DD1 同边指数与原算子扰动球](topics/dd2/index_quotient.md#dd1-paired-index) | C483-v1：常数DD1严格侧同准确距离比例的共同最坏长度系数可无界。连续平面单位步扰动球 F=(-I+2Q)y+e(y) 的实际锐半径1；一个完整图的独立最佳指数不能认证，严格配对可认证。原相对算子距离不等同证书对数距离。；**derived-checked** |

## 准确径向包络丢失长度支付

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E795 | [DD2-GENERAL-MONOTONE-EXACT-TAIL · C472 单调缺陷与可逆原模的准确混支全尾](topics/dd2/functional_power_recovery.md#general-monotone-defect-exact-tail) | conditional → [DD-INDEX-QUOTIENT-OBSTRUCTIONS · C484 严格芽商及径向包络障碍](topics/dd2/index_quotient.md#dd-index-quotient-obstructions) | C484-v1 中的同包络例：固定共同 μ=(a→a+a^(5/2))⁻¹，两份严格可逆模和非减缺陷数据有严格原认证、共同最坏径向迭代；一份由完整图实现无限实际尾，另一份在自由闭目标全类给有限尾。该边只载同包络例，另两个障碍有直接证明。；**derived-checked** |

## 平面完整 DD 图的对象商

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E796 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) | conditional → [DD-OBJECT-SPACE · C485 DD 原图商、真指数和预算拓扑](topics/dd2/dd_object_space.md#dd-object-space) | C485-v1：固定 λ、单点目标、全域闭图完整近端、零驻定及比例有界，按归一化共轭紧比例包取商。Hausdorff 商拓扑、完整原图截面和全域真指数；有限预算域的洞在明确曲线上出现。；**derived-checked** |

## DD 比例包的全体空间分层

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E797 | [DD-OBJECT-SPACE · C485 DD 原图商、真指数和预算拓扑](topics/dd2/dd_object_space.md#dd-object-space) | conditional → [DD-OBJECT-PHASES · C486 比例包拓扑锥与收敛和长度层](topics/dd2/dd_object_space.md#dd-object-phases) | C486-v1：测地锥、准确临界距离、同指数纤维中的 Hilbert 立方与跨相路径、凸化及实际长度。齐次代表精确复合；任意原图等包不能保证同轨道。；**derived-checked** |

## 实际路长的末端度量商

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E798 | [DD-OBJECT-SPACE · C485 DD 原图商、真指数和预算拓扑](topics/dd2/dd_object_space.md#dd-object-space) | conditional → [DD-COST-SPACE · C487 累计路长包的开度量商](topics/dd2/dd_object_space.md#dd-cost-space) | C487-v1：复乘子及归一累计原长度，按同标签实现全部宏步紧包。投影保乘法且把同半径球送到同半径球，独立重选标签可能扩大实际包。；**derived-checked** |

## 非齐次 DD 的尺度结构

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E799 | [DD-COST-SPACE · C487 累计路长包的开度量商](topics/dd2/dd_object_space.md#dd-cost-space) | conditional → [DD-SCALE-SPACE · C488 非齐次尺度包与临界纤维](topics/dd2/dd_object_space.md#dd-scale-space) | C488-v1：有界尺度窗一致 Hausdorff，按实际更新半径组合为连续乘法。缩放到零尺度是同态强变形收缩。固定恒等切包的单位盘子空间，趋零性质余稠同时失败稠密。；**derived-checked** |

## 方向状态恢复完整近端边的接续

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E800 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) | conditional → [DD-DIRECTION-CYCLE-RATE · C489 真方向图的精确长程率及有限证书](topics/dd2/topology_payoff.md#dd-compact-direction) | C489-v1：球面方向图紧且前向全覆盖，正倍率有共同界。实际路径的准确指数等于平衡边测度及连续方向势的最优值，保守有限格上界趋于真值。非负值给实际全前缀见证，负值给全原轨道点零及有限长。非齐次只转充分侧并核小窗覆盖。；**derived-checked** |

## 第一非零阶角漂移的真实长度支付

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E801 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) | conditional → [DD-CRITICAL-ANGULAR-DRIFT · C490 临界方向积分、原尾与多项式率](topics/dd2/topology_payoff.md#dd-angular-drift) | C490-v1：实际允许边的对数径向及转角按t^p归一到闭漂移图，转角速度上下有共同正界；漂移速度比的圆周平均严格负给同一C1方向势、真原长度和阶1/p。一个完整单值图击穿任意固定步数和任意固定范数的严格下降认证。；**derived-checked** |

## 固定完整 DD2 数据的拓扑相位实现

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E802 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) | conditional → [DD-FIXED-DATA-LENGTH-PHASE · C491 同完整 DD 数据的长度典型性及相位](topics/dd2/topology_payoff.md#dd-length-phase-classification) | C491-v1：平面多值完整原图，同径向t=a+a^m、完整真残差a^m/λ、最佳有符号锚零；m≥3 的图空间中真实无限长的全初距存在性余稠，全部有限长稠密第一纲。任意Gδ的相位可精确兑现，统一固定径向的长度门m<3。；**derived-checked** |

## 固定最优收敛数据与近端覆盖分离

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E803 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [DD2-REVERSE-A · C400 指定一般 A 的反向缺陷与几何尖锐性](topics/dd2/core.md#dd2-reverse) | limits → [DD-DEGREE-ROBUST-COVERAGE · C492 同最优 DD1 数据的次数分类与稳健满射](topics/dd2/degree_and_coverage.md#dd-degree-coverage) | C492-v1：单点连续原输入图，统一范数扩大 m≥3。两准确最优 DD1 常数和实际同一距比兼容全部整数次数；紧开稳健满射恰为非零次。；**derived-checked** |

## 原图相对类和零尺度防穿越推出覆盖

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E804 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) | conditional → [DD-ZERO-SLICE-RELATIVE-COVERAGE · C493 相对次数及 DD 零尺度可解判据](topics/dd2/degree_and_coverage.md#dd-zero-slice-coverage) | C493-v1：紧见证原图的边界与目标相对定向类拉回非零；全中间参数边界避开目标，最终边界避开输入窗。目标可为任意紧零集子集；仅输出球或管中原根存在。；**derived-checked** |

## 完整原纤维的方向余量与准确真误差半径

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E805 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) | conditional → [DD-SHARP-RESIDUAL-RADIUS · C494 真残差的准确稳健半径及方向对偶](topics/dd2/sharp_residual_radius.md#dd-exact-robustness-radius) | C494-v1：m>1，有限维单点，归一化完整紧凸输出纤维一致 Hausdorff 收敛。闭测度与同一原图固定步采样给误差半径严格两侧，半径内所有局部分支有限长。全域齐次版本另认证 DD3 完整覆盖。；**derived-checked** |

## 一阶方向零层的真实二阶补偿

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E806 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [DD-ZERO-SLICE-RELATIVE-COVERAGE · C493 相对次数及 DD 零尺度可解判据](topics/dd2/degree_and_coverage.md#dd-zero-slice-coverage) | conditional → [DD-CRITICAL-TRANSPORT · C495 临界二阶方向补偿及原路径半阶门](topics/dd2/critical_angular_compensation.md#dd-critical-transport) | C495-v1：一致两阶标签，已有一阶非负势，闭零层测度的下一阶与离散 Hessian 代价严格正。饱和及实际步长下界时得到物理长度准确分界 q<1。；**derived-checked** |

## 最优真误差预算等号的二阶驱动

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E807 | [DD-SHARP-RESIDUAL-RADIUS · C494 真残差的准确稳健半径及方向对偶](topics/dd2/sharp_residual_radius.md#dd-exact-robustness-radius) ∧ [DD-CRITICAL-TRANSPORT · C495 临界二阶方向补偿及原路径半阶门](topics/dd2/critical_angular_compensation.md#dd-critical-transport) | conditional → [DD-CRITICAL-RESIDUAL-ENDPOINT · C495 最优真误差半径的临界等号](topics/dd2/critical_angular_compensation.md#dd-residual-endpoint) | C495-v1 端点特化：局部完全齐次且最优 C² 方向势达到，临界切向 Hessian 正且无图值消去给等号下真实收敛，图值完全消去给非零驻定。；**derived-checked** |

## 原 DD1 的切向化与维数依赖

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E808 | [DD2-AFFINE-EXACT-GEOMETRY · C427 自由仿射准确几何与完整线性锐例](topics/dd2/target_geometry.md#dd2-affine-exact-geometry) ∧ [DD2-REVERSE-A · C400 指定一般 A 的反向缺陷与几何尖锐性](topics/dd2/core.md#dd2-reverse) | conditional → [DD-SMOOTH-TANGENT-THRESHOLD · C496 光滑目标切向余维与尖锐 DD1 门](topics/dd2/smooth_target_geometry.md#dd-smooth-tangent-threshold) | C496-v1：正维无边界嵌入 C¹ 目标芽，比较完整真线性误差界与锚缺陷。余维决定严格阈值，超过门在每个固定目标芽有完整坏轨道。；**derived-checked** |

## 余维一临界曲率补偿及路径限制

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E809 | [DD-SMOOTH-TANGENT-THRESHOLD · C496 光滑目标切向余维与尖锐 DD1 门](topics/dd2/smooth_target_geometry.md#dd-smooth-tangent-threshold) | conditional → [DD-CRITICAL-CURVATURE-GAUGE · C497 临界曲率距离的最优性及真实轨道](topics/dd2/smooth_target_geometry.md#dd-critical-curvature-gauge) | C497-v1：紧 C³ 平面曲线、L<1/2、DD1 切向临界等号。新法向距离三阶系数最优且给到集幂率。达到的真实轨道可无限长且不点收敛。；**derived-checked** |

## 强单调全域覆盖与方向表达

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E810 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) | conditional → [DD-GLOBAL-NORMALIZED-DYNAMICS · C498 全局强单调近端的归一动力表达](topics/dd2/global_dynamical_expressivity.md#dd-global-dynamics) | C498-v1：紧流嵌入球面，原完整强单调 C¹ 真图和精确 q 径向几何尾；任意非 Dini 模允许原方向复现，Dini 标量导数阻止。；**derived-checked** |

## 全部参数的稳定标量数据不能辨别归一动力

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E811 | [DD-GLOBAL-NORMALIZED-DYNAMICS · C498 全局强单调近端的归一动力表达](topics/dd2/global_dynamical_expressivity.md#dd-global-dynamics) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) | conditional → [DD-EXACT-SCALAR-INDISTINGUISHABILITY · C498 全部参数精确标量数据的表达障碍](topics/dd2/global_dynamical_expressivity.md#dd-global-scalar-profile-indistinguishability) | C498-v1：两互离球帽分别承载固定校准和任意紧流。保持联合真残差、步长、带符号锚及径向尺度像，量词覆盖所有正参数。；**derived-checked** |

## 凸梯度与全域精确径向律

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E812 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) | conditional → [DD-GRADIENT-RADIAL-RIGIDITY · C499 真正凸近端的精确径向刚性](topics/dd2/global_dynamical_expressivity.md#dd-gradient-radial-rigidity) | C499-v1：J 是局部 Lipschitz 凸梯度，J(0)=0，正输入半径有连续正像范数。沿连续梯度流与径向积分双向取等，得到逐射线刚性。；**derived-checked** |

## 几何真尾无法判定精确边界到达

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E813 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [DD2-REVERSE-A · C400 指定一般 A 的反向缺陷与几何尖锐性](topics/dd2/core.md#dd2-reverse) | limits → [DD-CONVEX-REACHABILITY-UNDECIDABLE · C500 固定强凸近端的不可判定到达](topics/dd2/convex_proximal_reachability.md#dd-native-convex-undecidable) | C500-v1：固定三维有效 C∞ 强凸目标，精确 DD1 和全覆盖。仅有理初值变化，半空间穿越恰为停机；边界经过唯一极限。；**derived-checked** |

## DD 的方向误差及共同最近根

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E814 | [DD-FINITE-TRUE-OBSERVATIONS · 固定尺度真实图观测与共同闭零集](topics/dd2/directional_observations.md#dd-observation-conic) | equivalence → [DD-OBSERVATION-CONE · C501 共同最近根插值](topics/dd2/directional_observations.md#dd-observation-conic) | C501-v1：给定有限真图对、同一 λ 及最近输入锚。仿射秩小于维数时精确插值平方距离；二次 D 可用 SOCP；非单调真模保留严格右端。；**derived-checked** |
| E815 | [DD-FINITE-TRUE-OBSERVATIONS · 固定尺度真实图观测与共同闭零集](topics/dd2/directional_observations.md#dd-observation-conic) | equivalence → [DD-VECTOR-ERROR-GATE · C502 单记录方向误差的精确门](topics/dd2/directional_observations.md#dd-vector-distance-gate) | C502-v1：一条记录、候选为原输出、维数至少二，D 连续非负非减及有限半径。球帽、标量权重和全类降距等价。；**derived-checked** |
| E816 | [DD-FINITE-TRUE-OBSERVATIONS · 固定尺度真实图观测与共同闭零集](topics/dd2/directional_observations.md#dd-observation-conic) | sufficient → [DD-OBSERVATION-BARYCENTER · C503 重心下降及原位移预算](topics/dd2/directional_observations.md#dd-observation-barycentric) | C503-v1：同一闭集及连续非负非减 D；额外给重心权重和目标比例条件。持续覆盖、同窗及物理位移守卫下给线性点收敛及有限长。；**derived-checked** |

## 由有限近端观测选择更新

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E817 | [DD-OBSERVATION-CONE · C501 共同最近根插值](topics/dd2/directional_observations.md#dd-observation-conic) | equivalence → [DD-OBSERVATION-RANDOM-MINIMAX · 有限近端观测的随机均方极限](topics/dd2/randomized_observation_updates.md#dd-random-observation-value) | C504-v1：非空相容类、正余维、平方尺度缺陷连续凹。包内闭凸更新域或有限候选表，给精确最坏条件均方超额及有限最优混合。；**derived-checked** |
| E818 | [DD-FINITE-TRUE-OBSERVATIONS · 固定尺度真实图观测与共同闭零集](topics/dd2/directional_observations.md#dd-observation-conic) | sharpness → [DD-OBSERVATION-RANDOM-SUPPORT · 随机下一点的支撑数及确定障碍](topics/dd2/randomized_observation_updates.md#dd-random-observation-simplex) | C505-v1：零缺陷、线性真残差模及显式单纯形观测，至多 s 点的最优均方比为 1/min(s,k)，确定比为 1。；**derived-checked** |
| E819 | [DD-OBSERVATION-RANDOM-MINIMAX · 有限近端观测的随机均方极限](topics/dd2/randomized_observation_updates.md#dd-random-observation-value) | conditional → [DD-OBSERVATION-AMBIENT-BALL · 环境位移球与观测包截面](topics/dd2/randomized_observation_updates.md#dd-random-observation-ambient-ball) | C506-v1：给输入中心的共同硬位移半径，环境球因子至少为包内因子的 1-a_d²/4 倍；每个余维渐近达到。；**derived-checked** |
| E820 | [DD-OBSERVATION-BARYCENTER · C503 重心下降及原位移预算](topics/dd2/directional_observations.md#dd-observation-barycentric) | conditional → [DD-OBSERVATION-QUERY-GAP · 固定内循环的双记录查询分离](topics/dd2/observation_query_complexity.md#dd-observation-query-complexity) | C507-v1：在给定三维 Richardson 轨迹及当前记录信息合同下，双记录两次通过，单记录首次通过需 Θ(M) 次，包含任意条件随机输出。；**derived-checked** |
| E821 | [DD-FINITE-TRUE-OBSERVATIONS · 固定尺度真实图观测与共同闭零集](topics/dd2/directional_observations.md#dd-observation-conic) | sharpness → [DD-OBSERVATION-RANDOM-SCALAR · 单条记录的最优随机因子与三点下界](topics/dd2/single_observation_randomized.md#dd-single-random-scalar) | C508-v1：一条记录，R 有限正、有正交补、平方尺度缺陷连续非负凹。随机因子由一个标量根得到，特定开参数区间三点均必要。；**derived-checked** |

## 盒校准的联合方向信息

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E822 | [CALIBRATION-CLIPPED-GRAPH · 盒校准的原单值对偶图](topics/calibration/directional_reuse.md) | conditional → [CALIBRATION-REFERENCE-INDEX · C509 方向事件复用](topics/calibration/directional_reuse.md#calibration-line-index) | C509-v1：正对角权、固定盒与参考线。带符号事件前缀与全部横向候选恢复完整图值。；**derived-checked** |
| E823 | [CALIBRATION-CLIPPED-GRAPH · 盒校准的原单值对偶图](topics/calibration/directional_reuse.md) | conditional → [CALIBRATION-SECANT-ELLIPSOID · C510 联合割线矩阵的根包络和覆盖](topics/calibration/directional_reuse.md#calibration-secant-ellipsoid) | C510-v1：紧凸偏移集内的正定割线矩阵序界。根像椭球的闭包含保存在，严格内含保全根。含原点时在压缩校准类内反向成立。；**derived-checked** |
| E824 | [CALIBRATION-SECANT-ELLIPSOID · C510 联合割线矩阵的根包络和覆盖](topics/calibration/directional_reuse.md#calibration-secant-ellipsoid) | conditional → [CALIBRATION-DD-MATRIX-GATE · C511 联合割线信息下的 DD 降距门](topics/calibration/directional_reuse.md#calibration-dd-matrix-gate) | C511-v1：全根已覆盖、固定度量、给定真图值和真实误差向量。严格球覆盖数据类内的降距球包含必要且充分。；**derived-checked** |
| E825 | [CALIBRATION-CLIPPED-GRAPH · 盒校准的原单值对偶图](topics/calibration/directional_reuse.md) | conditional → [COVERTYPE-TUBE-REGULARITY · C512 Covertype 对偶正则性临界半径](topics/calibration/covertype_regularity.md#covertype-dual-regularity) | C512-v1：给定哈希的 581012×14 Covertype 实数化输入，严格自由行秩证和全第四区的有理饱和见证。；**derived-checked** |

## 闭凸目标的临界补偿

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E826 | [DD2-CONVEX-SCALAR-REALIZATION · C426 闭凸线段与固定射线的单边标量实现](topics/dd2/target_geometry.md#dd2-convex-scalar-realization) ∧ [DD2-GENERAL-MONOTONE-EXACT-TAIL · C472 单调缺陷与可逆原模的准确混支全尾](topics/dd2/functional_power_recovery.md#general-monotone-defect-exact-tail) | conditional → [DD2-CONVEX-PROJECTION-THRESHOLDS · C513 闭凸目标的投影尾和两个轨道阈值](topics/dd2/convex_target_integral_thresholds.md#dd2-convex-projection-threshold) | C513-v1：闭凸目标，相同最近输入锚与完整真残差，连续非减 D、可逆原模 g≤2t、严格净余量及实际覆盖。给两个统一收敛级数与精确投影递推，反向可用连续单值全域同胚。；**derived-checked** |
| E827 | [DD2-CONVEX-SCALAR-REALIZATION · C426 闭凸线段与固定射线的单边标量实现](topics/dd2/target_geometry.md#dd2-convex-scalar-realization) | conditional → [DD2-CRITICAL-PROXIMAL-RELAXATION · C514 临界缺陷下的单查询近端松弛](topics/dd2/critical_proximal_relaxation.md#critical-relaxation) | C514-v1：临界最近锚原图、真残差连续非减模、完整距离窗覆盖。先取真图输出再混合全步与中点；给基准积分与零缺陷必要侧。确定中点另要求控制平方残差模变化。；**derived-checked** |
| E828 | [DD2-CRITICAL-PROXIMAL-RELAXATION · C514 临界缺陷下的单查询近端松弛](topics/dd2/critical_proximal_relaxation.md#critical-relaxation) | conditional → [DD2-OPTIMAL-RANDOM-RELAXATION · C515 单查询标量松弛的最优势降](topics/dd2/optimal_random_relaxation.md#optimal-random-relaxation) | C515-v1：同一临界真图查询，闭凸但未暴露的目标，标量松弛 α∈[0,1]。最大化归一平方步势降，精确系数 3/16；固定最优分布唯一，上界允许规则看见同边真残差。；**derived-checked** |

## 临界 DD 的确定记忆

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E829 | [DD2-MEMORY-CLOSED-TARGET-CONTRACT · 一般闭目标的临界最近锚与完整真残差合同](topics/dd2/deterministic_memory.md#dd-memory-contract) | conditional → [DD2-DETERMINISTIC-MEMORY · C516 一个标量记忆确定支付临界 DD](topics/dd2/deterministic_memory.md#dd-deterministic-memory) | C516-v1：有限维任意非空闭目标，连续非减正模，逐边存在最近锚与完整真残差，距离管允许覆盖及输出留模域。一步查询、一个标量；J积分有限给实际有限长，模下侧线性给记忆势几何率。；**derived-checked** |

## 临界 DD 的精度查询复杂度

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E830 | [DD2-MEMORY-CLOSED-TARGET-CONTRACT · 一般闭目标的临界最近锚与完整真残差合同](topics/dd2/deterministic_memory.md#dd-memory-contract) ∧ [DD2-DETERMINISTIC-MEMORY · C516 一个标量记忆确定支付临界 DD](topics/dd2/deterministic_memory.md#dd-deterministic-memory) | conditional → [DD2-GAUGE-ORACLE-COMPLEXITY · C517 一般模的匹配近端证书复杂度](topics/dd2/oracle_complexity.md#dd-memory-complexity) | C517-v1：固定精度、初距和步长，以首次可观察位移≤σ计费，最坏调用量Θ(1+Iσ+log正部)。三维完整连续单值图逐路径限制随机直线更新；任意位置确定查询取随预算增长维数及完整闭图。不授任意位置随机或内层耗时下界。；**derived-checked** |

## 原 PPA 的结构点收敛

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E831 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) ∧ [LOC · 留域预算与闭零集](rleb_ppa.md#loc) | conditional → [DD1-POLYHEDRAL-POINT · C518 多面体并集的逐尺度余量与无限长点收敛](topics/dd2/polyhedral_point_convergence.md#dd1-polyhedral-vanishing-margin) | C518-v1：有限维、固定 λ/ℓ，有限个闭凸多面体的并集 S；原线性真EB、每边存在输入最近锚、零输入驻定、逐点允许覆盖，D(t)/t²≤T(L)−ct^α，c>0、0≤α<2。显式位置预算给局部续接与留域；不声称任意闭目标或实际有限长。；**derived-checked** |
| E832 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) | conditional → [DD2-MATRIX-POINT · C519 零缺陷幂模的有限矩阵秩与无限长点收敛](topics/dd2/matrix_point_convergence.md#dd2-matrix-rank-point-convergence) | C519-v1：仅限正文原算子族，λ=1,m≥2,M>0,A+Aᵀ半正定,c≥M²\|\|A\|\|²，\|\|u\|\|<M、\|\|v\|\|≤1。完整唯一近端和留域由原模型证明，原DD2 Φ0及幂真模成立；全初值点收敛等价谱/秩判据，每条正法距轨道实际无限长。；**derived-checked** |

## 原 PPA 的无限长度点收敛

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E833 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) ∧ [LOC · 留域预算与闭零集](rleb_ppa.md#loc) | conditional → [DD-LOCAL-EXCESS-CONVERGENCE · C520 任意闭目标的局部距离增量与严格弱化](topics/dd2/local_distance_excess.md#dd-local-excess-convergence) | C520-v1：有限维任意非空闭S、固定λ、逐点允许原近端。已认证a≤Q(t)<t，Q连续非减；显式有限非减W零处右连续，局部每个z∈S且\|\|x−z\|\|≤2t的距离增量≤W(t)−W(a)。覆盖和补集距离损耗保原局部预算。旧DD1和DD2长度前提自动蕴含，新三维圆周例全部点收敛但实际及任意有界步数分块长度无限。不认证原标量锐界被削弱、公开优先或廉价自然模型认证。；**derived-checked** |

## 原 PPA 的两步次单调指数

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E834 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) ∧ [DD1-ZERO-SCALE-RECOVERY · C442 DD1 原前件嵌入、零输入缺口及精确修订](topics/dd2/dd1_recovery.md#dd1-zero-obstruction) | conditional → [DD1-TWO-EDGE-INDEX · C521 两步次单调指数与 DD1 两段补偿](topics/dd2/two_edge_index.md#dd1-two-edge-index) | C521-v1：有限维任意闭S，固定λ,ℓ,η，原允许关系、线性真残差。每个受检相邻两步段共用一个输入最近锚的加权方向内积下界，零尺度驻定，σ_η(t)+ct^α≤T(L)，0≤α<2。所有合法留域轨道点收敛并允许无限实际长度。旧DD1同一合法路径范围可选η纳入，非线性反演及局部自动续接未获。；**derived-checked** |

## 原 PPA 的一步点收敛

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E835 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) | conditional → [DD1-ONE-STEP-CONVEX · C522 闭凸目标的全局一步 DD1](topics/dd2/one_step_point_convergence.md#dd1-one-step-convex) | C522-v1：有限维闭凸S、固定λ,ℓ、完整近端全域覆盖、原真残差和最近锚。正环带余量严格。L≥1/2 加平方根积分给点收敛与投影有限长，原长可无限。L<1/2 无需积分，实际有限长且 R 线性。；**derived-checked** |
| E836 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) | limits → [DD1-ONE-STEP-SCALAR-OBSTRUCTION · C523 原 DD1 单步标量的长程障碍](topics/dd2/one_step_point_convergence.md#dd1-one-step-indistinguishability) | C523-v1：原L,D及可选目标Q允许的非可和下降距离列具有平面闭图逃逸实现。同一闭S同一输入上匹配单步标量的一对完整图分别全选点收敛和存在不收敛选择，收敛图通过论文两步门。限制标量控制。；**derived-checked** |
| E841 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) | limits → [DD1-SINGLE-VALUED-CRITICAL · C528 连续单值预解式的两个临界余量端点](topics/dd2/single_valued_critical_resolvent.md#dd1-single-valued-critical) | C528-v1：每个 λ>0 和 0<L<1/2 的紧凸 Hilbert 例。全域连续单值预解式满足全图真残差和原锚定缺陷。最紧区间余量线性阶时范数收敛可伴随无限长与非 R 线性，二次阶时有界降距轨道可无弱极限。；**candidate** |

## 固定度量 DD1

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E837 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) ∧ [DD1-ONE-STEP-CONVEX · C522 闭凸目标的全局一步 DD1](topics/dd2/one_step_point_convergence.md#dd1-one-step-convex) | conditional → [DD1-FIXED-METRIC-POINT-CONVERGENCE · C524 固定度量 DD1 与退化约化](topics/dd2/top_tier_track2.md#track-2-1) | C524-v1：固定强正定度量下的双范数共轭保持 DD1 两支，闭凸一步与一般闭集无锚两步结论成立。半正定闭值域经精确图约化，加全纤维真残差与约化目标条件后传到像空间，原变量需另证恢复。；**derived-checked** |

## 临界非单调 Chambolle–Pock 的原变量点收敛

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E838 | [DD1-FIXED-METRIC-POINT-CONVERGENCE · C524 固定度量 DD1 与退化约化](topics/dd2/top_tier_track2.md#track-2-1) | conditional → [DD1-CRITICAL-CHAMBOLLE-POCK · C525 临界非单调 Chambolle–Pock 的原变量点收敛](topics/dd2/top_tier_track2_split.md#track-2-2) | 固定临界半正定度量与单位松弛，原子问题是实际全局近端极小化。文献分离仅指同一参数下的原定理门槛。模型解决的是强凸复合原问题及原始–对偶零点系统。；**derived-checked** |

## 非凸非凹鞍点的精确全图步长与角度增益

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E839 | [DD-PARAMETER-RAW-ANGLE · C480 原算子角度与变步长有限长](topics/dd2/parameter_selection.md#dd-parameter-raw-angle) | conditional → [DD1-SADDLE-EXACT-ANGLE-STEPS · C526 非凸非凹鞍点的精确全图步长与角度增益](topics/dd2/top_tier_track3_angles.md#track-3-1) | 固定目标距离比，原始隐式近端步，允许逐步变参数和任取完整根。与固定缺陷判据的比较在同一图、同一线性残差常数下成立，不涉及其他求解方法的时间优势。；**derived-checked** |

## 退化饱和回归的精确 Hölder 正则与 DD2 长度

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E840 | [DD2-RAW-GAUGE-LENGTH · C419 任意原真残差模的积分长度充分门](canonical/dd2_function_hypotheses.md#fh-general-length) | conditional → [DD2-SATURATING-REGRESSION-HOLDER · C527 退化饱和回归的精确 Hölder 正则与 DD2 长度](topics/dd2/top_tier_track3_holder.md#track-3-2) | 假设一致数据，原变量欧氏度量，固定步长下的全域唯一近端。零缺陷下的比较分离不排除保留正锚或 KL 的独立收敛证明。；**derived-checked** |

## 统一本质 1：距离剖面与曲率补偿

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E842 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [D04 · 真实 EB 与 gauge](foundations.md#d04) | conditional → [PPA-DISTANCE-PROFILE · C529 近端步的距离剖面与曲率补偿](topics/common_structure/ppa_distance_profile.md#ppa-profile-sharp-threshold) | C529-v1：同一近端边上的真线性误差界、斜率缺陷预算和移位凹性推出曲率依赖的两段降距率。一般闭集用全轴条件，闭凸目标用步长段条件即可。闭凸剖面证明几何锐性，不对全轨道作锐性断言。；**derived-checked** |

## 原近端算法的共同几何与跨步相容性

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E843 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) | conditional → [METRIC-TWO-STEP-RIGIDITY · C530 同一单调目标的双步长仿射刚性](topics/metric_geometry/README.md#metric-two-step-rigidity) | C530-v1：有限维全域连续单值 F，F(0)=0、DF(0)=cI、c>0 且全域强 Minty 正下界。任意两个不同正步长的完整预解若由同一全局光滑坐标共轭到同一个极大单调目标，则坐标仿射；可行性等价于某常正定内积下单调。目标及物理步长固定。；**derived-checked** |
| E844 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [METRIC-TWO-STEP-RIGIDITY · C530 同一单调目标的双步长仿射刚性](topics/metric_geometry/README.md#metric-two-step-rigidity) | conditional → [METRIC-SHARP-SEPARATION · C531 几何与单步、双步共同表示的精确分离](topics/metric_geometry/README.md#metric-sharp-separation) | C531-v1：显式平面族 F_a=x+a‖x‖²/(1+‖x‖²)Rx 的全部实参数。几何强单调化、单个固定步长共轭和全域原 PPA 收敛均成立；共同坐标与共同极大单调目标兼容任意两个步长恰当且仅当 \|a\|≤4。逐步唯一性及乘积界由正文另证，单步存在本身有一般先例。；**derived-checked** |
| E845 | [D01 · 完整图、真残差与图剪切](foundations.md#d01) ∧ [METRIC-SHARP-SEPARATION · C531 几何与单步、双步共同表示的精确分离](topics/metric_geometry/README.md#metric-sharp-separation) | conditional → [METRIC-SECOND-ORDER-OBSTRUCTION · C532 固定坐标与固定目标的二阶近似障碍](topics/metric_geometry/README.md#metric-second-order-obstruction) | C532-v1：对 C531 同一平面族，固定全局 C² 坐标与固定极大单调目标在同一趋零正序列上对每个输入的预解误差为 o(t²)，恰当且仅当 \|a\|≤4。全参数下显式 h₀,G=I 有定量 O(t²/(1+t)²)‖p‖ 上界。未限制步长依赖目标或一般曲率解释。；**derived-checked** |

## 内禀黎曼单调化与真实近端几何

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E846 | [D-INTRINSIC-MONOTONIZATION · 同一切向场的 Levi-Civita 单调性](topics/intrinsic_monotonization/README.md#intrinsic-monotonization-definition) | conditional → [INTRINSIC-COMPLETE-CURVATURE · C533 完备强单调化与指定常负曲率](topics/intrinsic_monotonization/complete_curved_metrics.md#complete-negative-curvature) | C533-v1：连通开域 U⊂Rⁿ，n≥2，光滑原场，c,κ>0。完备 c-强单调度量存在 iff −F 全局渐近稳定且 DF(p) 谱实部≥c、边界谱半单；可同时指定整张双曲空间的常负曲率 −κ²。不要求全域欧氏一致可比。；**derived-checked** |
| E847 | [D-INTRINSIC-MONOTONIZATION · 同一切向场的 Levi-Civita 单调性](topics/intrinsic_monotonization/README.md#intrinsic-monotonization-definition) | conditional → [INTRINSIC-PERIODIC-CRITERION · C534 有限阶周期轨道的单调化判据](topics/intrinsic_monotonization/periodic_orbits.md#periodic-monotonization) | C534-v1：平面非静止周期轨道，+F 的光滑回归芽 P=z+czᵐ+O(zᵐ⁺¹)，c≠0、m≥1，回归时间 τ(0)=T。双侧环带单调度量存在 iff m 奇、c>0、τ−T=O(zᵐ)，可完备并某处负曲率。恒等芽恰需等时，非恒等无限阶芽不在此判别内。；**derived-checked** |
| E848 | [D-INTRINSIC-PPA · 指数近端方程、完整输出与真残差](topics/intrinsic_monotonization/riemannian_ppa.md#intrinsic-proximal-definition) | conditional → [INTRINSIC-PPA-SPECTRUM · C535 真正黎曼 PPA 的固定步长谱判据](topics/intrinsic_monotonization/riemannian_ppa.md#fixed-step-spectrum) | C535-v1：F=Ax，n≥2，固定 λ>0。局部任意光滑几何中全部非零输出严格降距 iff A 可逆且 I+λA 谱模≥1、边界谱半单。充分性取完备、一致欧氏可比、处处负曲率度量，全域非空紧纤维，任意选支收敛。不推出一般矩阵单值或曲率不可替代。；**derived-checked** |
| E849 | [D-INTRINSIC-MONOTONIZATION · 同一切向场的 Levi-Civita 单调性](topics/intrinsic_monotonization/README.md#intrinsic-monotonization-definition) | conditional → [INTRINSIC-DEGENERATE-ROTATION · C536 非双曲旋转场的有限阶障碍](topics/intrinsic_monotonization/degenerate_rotation.md#degenerate-rotation) | C536-v1：平面 F=sᵐa(s)x+B(s)Jx，s=\|x\|²，m≥1，a,B 光滑且 a>0。原点局部任意单调度量 iff B=B(0)+sᵐb，m²b(0)²≤(2m+1)a(0)²；同条件可取全域完备指定常负曲率，亦有完备平坦度量。没有一般非旋转对称或无限阶分类。；**derived-checked** |
| E850 | [D-INTRINSIC-MONOTONIZATION · 同一切向场的 Levi-Civita 单调性](topics/intrinsic_monotonization/README.md#intrinsic-monotonization-definition) | conditional → [INTRINSIC-FLAT-CURVED · C537 标量法向纤维的完备平坦/曲几何边界](topics/intrinsic_monotonization/flat_curved_boundary.md#vertical-flat-boundary) | C537-v1：Rᵈ×R 光滑标量法向场，零超平面、正法向谱、双向流完备。全部可用完备常负曲率度量；完备平坦可行 iff 法向谱恒定。不排除不完备平坦几何。；**derived-checked** |
| E851 | [D-INTRINSIC-MONOTONIZATION · 同一切向场的 Levi-Civita 单调性](topics/intrinsic_monotonization/README.md#intrinsic-monotonization-definition) | conditional → [INTRINSIC-ROTATION-FLAT-OBSTRUCTION · C538 唯一零点旋转场的整周期平坦障碍](topics/intrinsic_monotonization/flat_curved_boundary.md#single-zero-rotation-separation) | C538-v1：明确全局 Lipschitz 三维唯一零点旋转族，在完备 H³ 度量下单调，任何完备平坦度量不可单调化。整周期固定平面的法向乘子变化给出障碍，不推出所有平坦算法失败。；**derived-checked** |
| E852 | [D-INTRINSIC-MONOTONIZATION · 同一切向场的 Levi-Civita 单调性](topics/intrinsic_monotonization/README.md#intrinsic-monotonization-definition) | conditional → [INTRINSIC-CURVATURE-BUDGET · C539 零线横向谱的连续/固定步长锐曲率预算](topics/intrinsic_monotonization/curvature_budget.md#zero-line-curvature) | C539-v1：完备曲面、闭嵌入零线、正法向谱 a，邻域单调必要 ∫[K+¼((log a)′)²]φ²≤∫\|φ′\|²；固定 λ 实际近端逆邻域非扩张的必要势为 ((log a)′/(2+λa))²。系数锐，一般充分性未建立。；**derived-checked** |
| E853 | [D-INTRINSIC-MONOTONIZATION · 同一切向场的 Levi-Civita 单调性](topics/intrinsic_monotonization/README.md#intrinsic-monotonization-definition) | conditional → [INTRINSIC-FOCUS-FLOW-INVARIANT · C540 非对称平面焦点的流首项锐界](topics/intrinsic_monotonization/focus_flow_invariant.md#focus-first-jet) | C540-v1：DF(p) 谱 ±iω，固定线性周期的流首个非零项 H_d，d=2m+1，H_d/T=\|x\|_Q^{2m}(ax+bJx)。局部任意度量最优渐近应变 Λ=(m+1)a−m√(a²+b²)，可单调化 iff Λ≥0，指定常非正曲率同样可达。有限阶、局部，不是全局分类。；**derived-checked** |

## Weak Minty 加速极限与 oracle 相图

| 边 | 联合输入 | 关系 → 输出 | 精确范围与证据 |
| --- | --- | --- | --- |
| E854 | [D-WMVI-ORACLE · WMVI、平方残差与显式/完整预解资源](topics/weak_minty_complexity/README.md#weak-minty-complexity) | conditional → [WMVI-SPAN-PHASE · C541 显式跨度查询的两段 minimax 相图](topics/weak_minty_complexity/explicit_phase.md#wm-span-phase) | C541-v1：全域 L-Lipschitz、WMVI 锚初距≤R，τ=−ρL≥0。N 次精确 F 查询，自适应确定性线性跨度、额外跨度输出，维数随预算增加。固定 τ<1 平方残差 minimax Θτ(L²R²/N)，τ≥1 精确平台 L²R²。全局链、光滑上确界及已修复记忆势证明；未给临界联合最优常数或任意点随机模型。；**derived-checked** |
| E855 | [D-WMVI-ORACLE · WMVI、平方残差与显式/完整预解资源](topics/weak_minty_complexity/README.md#weak-minty-complexity) | conditional → [WMVI-RESOLVENT-BUDGET · C542 完整预解步长预算与实现代价](topics/weak_minty_complexity/resolvent_budget.md#wm-resolvent-budget) | C542-v1：τ<1，确定性混合精确点/完整预解查询≤N，∑λ²≤B，最佳平方残差 minimax Θτ(R²/(B+N/L²))。球面困难族的全部预解全域唯一，任意点确定性下界维数≥2(N+h)，跨度只需N+h。大步近似需Ω((λL)²)点查询。覆盖、固定/增长步长与额外输出分别量化；未给随机或固定维结论。；**derived-checked** |
| E856 | [D-WMVI-ORACLE · WMVI、平方残差与显式/完整预解资源](topics/weak_minty_complexity/README.md#weak-minty-complexity) ∧ [WMVI-SPAN-PHASE · C541 显式跨度查询的两段 minimax 相图](topics/weak_minty_complexity/explicit_phase.md#wm-span-phase) | conditional → [WMVI-JOINT-MINIMAX · C543 Weak Minty 临界参数联合 minimax 阶](topics/weak_minty_complexity/joint_regime.md#wm-joint-minimax) | C543-v1：全域L-Lipschitz、未知WMVI零锚初距≤R，δ=1−τ∈(0,1]。N次精确点查询，自适应确定性跨度及额外输出，维数可增长。统一平方残差minimax Θ(L²R²/(1+δN))；下界1/[2500²(1+64δN)]，公开点值Halpern上界min{1,18761/(δN)}。仅阶最优，无锐常数、光滑或固定维数/任意点随机推广。；**derived-checked** |
| E857 | [D-WMVI-ORACLE · WMVI、平方残差与显式/完整预解资源](topics/weak_minty_complexity/README.md#weak-minty-complexity) ∧ [WMVI-JOINT-MINIMAX · C543 Weak Minty 临界参数联合 minimax 阶](topics/weak_minty_complexity/joint_regime.md#wm-joint-minimax) | conditional → [WMVI-BLACKBOX-JOINT · C543-v2 光滑任意点黑盒联合 minimax 阶](topics/weak_minty_complexity/blackbox_joint.md#wm-blackbox-joint) | C543-v2：重用v1的圆弧有限矩引理并以谱副本、光滑向量门和条件Haar揭示证明更强量词。全域C∞且L-Lipschitz，δ∈(0,1]，N次任意点精确F查询和额外输出。固定唯一零点实例与实际种子独立，E最小平方残差≥L²R²/[2400²(1+64δN)]；维数O((N+1)³)。结合公开上界闭合完整随机黑盒统一阶，无查询范数限制。不是固定维数或随机完整预解定理。；**derived-checked** |

## 不蕴含关系

- 局部单值 J_G 不推出完整 J_F 单值；见 [解选择反例](solution_selection.md)。
- 固定紧源 Φ proper 不推出保纲，也不恢复域外原图；见 [算子空间](operator_space.md)。
- 任意紧零集可在全局 RL 实现，不保证局部 EB、Dini、coverage 与回缩；见 [结构与拓扑](holder_structure.md)。
- 有限样本不验证指定 T 在整窗的 usc/acyclicity；见 [局部值域](holder_structure.md)。
- 锥 MSCQ、条件 Markov 残差与确定性 RLEB 属于不同对象；见 [额外桥](cone_markov.md)。

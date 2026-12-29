# PPA 当前研究状态

## 当前唯一首要主线：对偶测地线 Bregman MDPH（2026-12-29）

[当前主题](research/topics/bregman_mdph/README.md)与[综合裁决](research/runs/RUN-20261229-bregman-mdph/DECISION.md)保存C551–C557：合法B/R微积分、静态曲率、精确非欧双支；LK同量词常数、LP等高比阈值；HG零曲率障碍及乐观/外梯度更宽充分步长；非调和四人熵博弈、Burg/径向四次原生α=3模型；凸BDRS显式最佳目标界与非凸分裂距离反例。三席独立推导后交叉复核，六份90/100位程序已保存，内部已核范围不认证外部新颖性。

**下一义务。** 一般非凸Bregman DRS/ADMM的原生同域嵌入、原变量恢复及严格改进仍开放；HG原WMEQ目标/权重上的κ>0收益已被否定。双支一步类锐性不保证固定原图整轨锐性；给定模型可直接消元，不冒充排除所有已有理论。待在更自然的不可消元模型上建立实际成本收益并核全球先行性。此前自由母体探索暂停，以下保留历史断点。

## 保留断点：1D MDPH 的高维母体对象（2026-12-27）

作者已明确切换到[开放探索任务](research/runs/RUN-20261227-mdph-mother-object/SPEC.md)。三席 gpt-6.3-astra/max 独立提出 3–5 个不同对象，先构造最危险反例，再证明静态充分条件和具体算法收益。主代理协调，不预设对象。五条铁律必须全部过关；“有希望”与“已幸存”分开，允许零幸存。

**第二轮已形成可核结果。** [作者最新修正](research/runs/RUN-20261227-mdph-mother-object/round2/SPEC.md)要求同一S、y、v、度量及归一化下的整个H由母体自然投影/限制直接得到，不靠单原子、改目标、加高度或元组编码恢复。[当前数学正文](research/runs/RUN-20261227-mdph-mother-object/round2/DECISION.md)保留最近点接触关系为一个研究候选，另两候选淘汰；尚无全部五门通过者。A5–A7随机预算、B1–B5确定性与近似校准结果已交叉重构，三份程序主席复跑。接触表示已有直接先例，单点下界与随机差分机制也不作创新主张。

**已有障碍。** C545 的 M3 给满维开窗全部常数 PSD 曲率，球面等无公共平移方向时只有零矩阵；M4 给所有最优实际弦 1D 信息对共同 K 的逐项支配。这不是提高切片维数能解决的缺口。只有证明简短、重新命名 Asplund/PEP/IQC/Bregman 或给事后轨迹余项，均不满足新任务。

**旧资产范围。** [C544–C550](research/topics/multidimensional_mdph/README.md)已做有限正/负记忆、原生 PDHG、四坐标松弛 ADMM；[唯一当前稿](research/manuscripts/multidimensional_mdph/main_zh.md)和[复核包](research/manuscripts/multidimensional_mdph/GEMINI_HANDOFF.md)保留，不声称已经通过新任务五门。受限固定轴/共同秩证书分离仍有效，但不等于超越全部 1D 或最强既有算法理论。Paper #2、内禀几何和停掉的双步长共轭不启动。

**前轮结果保留。** [四候选及完整证明](research/runs/RUN-20261227-mdph-mother-object/DECISION.md)五门零幸存。固定联合投影距离可仿射提升回1D；有序法丛的逐映射稳定不能推出任意切换；有符号运输的弯曲加速例可直接消元；共同解约束在尖角排除自身关键静态条件。保留同条件CAA显示误差系数改进、锐折线费用和固定PolyakBundle截断/维数指数底，不把它们自动认证为母体或全球首次。

**下一实质缺口。** 第二轮已给非唯一投影、球面、双曲面及尖角上的同成本多点分离和完整随机查询预算；但正向收益须精确或近似范数校准，并允许原空间任意探针。不能删除该条件后宣称一般WMVI/EG+/OGDA+/惯性PPA加速。需在一般静态原图条件、原生多点算法和原oracle上取得不可消元增量，继续补齐全部经典最优界的逐式恢复。多值残差收缩分母保留首个选值范数；精确随机最优值是理想实数下确界。研究结果仍在RUN，不修改旧稿或自动新增规范Claim。

## 保留的三个基础研究目标（2026-12-26）

[权威目标与原始任务文本](research/ppa-studio/FOUNDATIONAL_GOALS.md)是当前研究启动入口。

| 目标 | 状态 | 下一次研究动作 |
| --- | --- | --- |
| 非单调性的度量本质与障碍 | `open`，阶段成果保留 | 直接构造和排除真正非零曲率度量；先检验二维/三维旋转、鞍点、Hopf、Van der Pol，发展内在单调化与黎曼 PPA 的准确结论 |
| Post-Minty 充要刻画与非单调对偶 | `open` | 开始独立 RUN，固定收敛类与表示对象的原题量词，核对已有充要结果 |
| Weak Minty 加速、下界与多步结构 | `open`，作者当前集中任务 | [新 RUN](research/runs/RUN-20261226-weak-minty-acceleration/SPEC.md)：核对全局 Lipschitz WMVI 的线性跨度残差下界、ρL 阈值、显式多步上界和实际预解 oracle 对照 |

三项并列最高优先级，分别记录进展和未闭义务。入库阶段已完成目标保存与研究入口接续，数学问题均保持开放。作者本轮转向目标三，由三个全新 6.3 Astra Max 席位研究显式上界、oracle 下界与隐式 PPA，主代理负责统筹。目标一已有成果保留，当前进展沿 Weak Minty RUN 续接。作者提供的文献空白和开放性判断登记为待核验依据。后续 RUN 按现有研究协议独立探索、反驳、核验与保存。

前阶段 MDPH、成像、DD2 和论文升级记录继续作为已有证据。当前普通研究由上述三个目标调度。

**作者最新修正。** A1/A2/A5、TP4、四维共振及相关欧氏预解共轭路线已停止。其数学记录保留，但此前“可行主线”的价值裁决已被作者撤回，后续不从该分支恢复。改变几何应允许近端几何一并改变。

**当前问题。** 对原始向量场直接寻找非零曲率 g，使 Levi-Civita 协变导数的 g-对称部半正定。明确空间、域、完备性和度量可比性；纳入非标量与旋转结构。三席分别研究曲度量存在性、任意度量下的内在障碍、黎曼 PPA 与最接近先例。先做用户指定的具体二维/三维场，再决定能否形成非平凡类定理。不得把非单调化障碍偷换为所有算法的失败。

**内禀研究的当前成果。** [C533–C540 的规范正文](research/topics/intrinsic_monotonization/README.md)给出完备指定负曲率的存在性、非双曲与周期障碍、真实黎曼 PPA，以及本轮新增的四项结果：[完备平坦/曲几何的整类充要边界和唯一零点三维分离](research/topics/intrinsic_monotonization/flat_curved_boundary.md)、[横向谱变化的连续/固定步长锐曲率预算](research/topics/intrinsic_monotonization/curvature_budget.md)、[一般非对称焦点的流首项与局部任意度量充要条件](research/topics/intrinsic_monotonization/focus_flow_invariant.md)。解析证明完成独立重构，具体符号复算已运行。有限阶旋转类还能全局平坦化，已补全这一能力对照。

**文献边界。** Lohmiller–Slotine 的矩阵收缩条件、2003 年真正负曲率单调化与黎曼 PPA、复幂扇形常数和 Bochner 平均已有一手先例。2005 年上半平面例子的普通欧氏单调性已直接重算，不能沿用原文相反的断言。新增组合的外部优先性仍开放；不沿用“完全空白”的原判断。

**下一义务。** 任意光滑场的全局半正定分类、非恒等无限阶回归芽、多值图及有限查询度量设计仍开放。全部 Taylor 数据亦不足以判定一般光滑单调化；已给同全部 Taylor 数据、同全域稳定性而结论相反的双向完备场。曲率预算目前是一般必要条件，未证明其普遍充分性。实际 PPA 的非扩张障碍不等于所有算法失败，所有平坦方法失败或 oracle 优势均未建立。RUN 的强单调全局平坦推广和其它未复核候选不进入规范结论。

**当前 Weak Minty 断点。** 作者锁定联合下界与预解预算两大论文支柱。新增 [C543-v2](research/topics/weak_minty_complexity/blackbox_joint.md#wm-blackbox-joint)已把v1联合阶升级至一切确定性和可测随机精确点值黑盒：任意查询范数、任意输出，光滑唯一零点固定实例上以≥15/16概率同时限制全部已查点及输出，期望最小平方残差>L²R²/[2400²(1+64δN)]。构造的维数O((N+1)³)与δ统一。结合公开点值上界，光滑与Lipschitz类均为Θ(L²R²/(1+δN))。证明采用重复谱副本和归一化光滑向量门，精确揭示全部非零回答，不是直接忽略随机旋转下的小泄漏。常数由2500²顺手压至2400²但非锐。

**继续边界。** 固定维数、统一高阶导数常数、导数oracle及最弱额外加速几何仍开放。C542 保留确定性自适应完整预解平方预算模型，未由点值随机升级推出随机预解下界；其τ隐常数也未联合优化。本轮完成黑盒升级和证明，尚未启动LaTeX全文成稿。
**先例精确边界。** [比较表](research/topics/weak_minty_complexity/prior_comparison.md#wm-prior-comparison)与固定源码取证已完成。LongTails 的普通 Minty/星余强制下界、全参数记忆势及更强点值上界已重构；LT1–LT4 的58个本地模块实际编译，十项公理依赖仅标准逻辑公理。GMRES 完全停滞直接覆盖旧移位平台，(12) 二次近似成本阶亦为旧点查询下界的推论。候选独立增量集中为 C543 的联合匹配下界与 C542 的自适应完整预解预算结算；有限检索不提供全球首次认证。目标一及停掉的共轭分支本轮未继续。

## 前阶段原协议验收记录


**§9 已完成逐项核验。** [约化表示的定义域与图量词](research/audit/FINAL_PROTOCOL_S9_S17_2026-11-21.md#dd2-reduced-domain-audit)连接闭值域分解、物理 lift、完整残差、局部覆盖和定理接口。[原文版本和公式位置](research/audit/FINAL_PROTOCOL_S9_S17_2026-11-21.md#dd2-alcantara-source-acceptance)固定 Alcantara v1；二次模已逐式恢复，原物理影子的恢复条件进入下一节验收。

**§8 已完成逐项核验。** [八条实际反例及有效边界](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-eight-boundaries-acceptance)给出严格降距、Hölder 误差界、Fejér 量词、影子恢复、误差界传递、固定图必要性、有限长速率和松弛的反例。原固定角旋转的实际步长及原负锚幂次图的精确轨道分别复算。

**§7 已完成逐项核验。** [关键实例总验收](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-key-examples-acceptance)覆盖 Hölder 误差界、非孤立与非凸零集、多值预解式、精确非线性锚预算及结构化回归。常数包络与原函数证书的严格分离保留同一模型合同，明确其余旧证明的适用边界。

**统一本质 1。** [C529](research/topics/common_structure/ppa_distance_profile.md) 用沿原图方向的一维距离剖面表示真残差、最近锚缺陷与换锚盈余。已核曲率版两段降距门、闭凸距离剖面取等、区间曲率适用域和剪切例。开篇候选为割线恒等式与两段锐利补偿。可由原模型统一核验的结构性 M、完整算子类上的最坏轨道和外部优先性仍需各自论证。

**Task A 待作者验收。** [C528-v1](research/topics/dd2/single_valued_critical_resolvent.md#dd1-single-valued-critical) 用处处单值的连续预解式复现两种端点。线性余量时原轨道范数收敛、总路长发散且无 R 线性速率。二次余量时有界原轨道到零集的距离趋零，却无弱极限。该构造的真残差估计对完整原像取下确界。前阶段队列停在 [Task A](research/TOP_TIER_ROADMAP.md#task-a) 的作者验收。[5.1 已取消并归档](research/TOP_TIER_ROADMAP.md#track-5-1)。[紧凸盒反例与三层临界余量判据](research/topics/dd2/hilbert_critical_margin.md) 是本阶段基准。

**顶刊路线图 4.1。** [定理对比表](research/comparisons/DD_TOP_TIER_THEOREM_COMPARISON.md#track-4-1) 核对各文献的锚定条件、误差界、实际长度、零集、分裂算法及变参数范围。三次旋转例验证已有严格松弛结果可以覆盖有负缺陷的无限长轨道。DD 的临界 CP 例在同一分解和单位参数下证明原始、对偶变量点收敛，并达到对照定理严格余量的边界。[路线图](research/TOP_TIER_ROADMAP.md)

**一步与两步的分界。** [C522–C523](research/topics/dd2/one_step_point_convergence.md) 保留 DD1 原两段。闭凸目标的一步原锚给点收敛，高 L 支支付最近点移动，低 L 支凭临界方向配方与相对内球得有限长和 R 线性。任意闭目标上，由原两支许可的非可和下降距离列具有逃逸实现。同目标同输入的匹配例排除只读原单步标量且覆盖论文两步定理全部实例的充分条件。与论文两步门相比有同等覆盖而且易核验的单步向量条件仍开放。

**作者当前校正：回到 DD 的跷跷板。** 研究目标仍是从原真残差正则性、方向缺陷、输入/输出最近点的共同几何中发展允许无限实际长度的点收敛机制。仅证明旧假设蕴含另一个收敛充分条件，不能代替这个目标。[C520](research/topics/dd2/local_distance_excess.md) 的数学状态保持，但作者不接受其为主线成果：附近全解点的距离增量条件独立承担了收敛，而未深化原补偿关系。它退出入口主推荐，不进入作者论文。C518/C519 的结构范围也保持，不称一般严格弱化。

**相邻两步的分段补偿。** [C521](research/topics/dd2/two_edge_index.md) 固定原正则指数 L，重算由同一输入锚评估的两步次单调指数。原两支给 σ_η(t)+ct^α≤T(L)、0≤α<2，从中推出原 PPA 点收敛，允许实际总路长无限。旧 DD1 合法路径通过选择足够小的固定权重纳入，无需假设 S 的几何。已经给 α=2 的完整反例。一般 ψ 的分段曲线、固定下降参数的锐性和局部自动续接还待解决。[研究断点](research/runs/RUN-20261213-dd-two-edge-index/DECISION.md)。


**当前原创探索尺度。** 长期任务是把 DD 的方向缺陷、真残差正则性、最近点及近端覆盖发展为实质新定理或算法。开放问题包括从自然模型在线取得联合信息、用这些信息改变误差容许量或更新方式，以及找到能检验机制的困难问题族。可替换研究路线。优先追求严格的理论分离、可靠性范围、复杂度量级或可复核的求解成本变化，并由先例或反例独立判明增量。

**临界 DD 的确定算法与查询复杂度。** [C516](research/topics/dd2/deterministic_memory.md)用一个观测位移存量维护未知 b(d) 的上界，确定地在全步与中点间切换。每步一次查询，允许任意闭非凸目标与逐边选取最近锚，记忆势统一下降；积分有限时有实际有限长。[C517](research/topics/dd2/oracle_complexity.md)给任意连续非减模的首次残差证书复杂度 Θ(1+Iσ+log⁺(b(t₀)/σ))。三维连续单值完整图给任意实数松弛及随机路径下界；任意点确定查询下界取随预算增长的维数和完整闭图。[C513–C515](research/runs/RUN-20261212-dd-critical-projection/DECISION.md)的原结论保持，[F182](FAILED_ROUTES.md#f182)区分无历史单步与带记忆全算法。按残差分类保护步已有 SuperMann 等先例，本轮增量是最近锚合同的保证、非凸范围及匹配复杂度。

**该机制下一道实质门。** 算法执行不需要数值 b，但从原始模型证明锚缺陷、完整真残差及近端覆盖仍有成本。优先找无需已知解集投影、不能直接消元的自然退化或非单调模型，建立可实施近端 oracle 及同精度总计算量；本轮单位圆和下界图只验证理论范围。任意点随机查询下界、确定任意点下界的全域连续单值 F 强化分别保留开放/候选，不用有限预算重放冒充随机下界。[本轮断点](research/runs/RUN-20261212-dd-deterministic-memory/DECISION.md)。

**探索 RUN 的 DD 方向补偿。** [C501–C503](research/topics/dd2/directional_observations.md) 给单向量精确门、共同闭目标插值与重心条件。[C504–C506](research/topics/dd2/randomized_observation_updates.md) 求观测后选点的精确均方极限，给任意支撑数下界和环境位移球的锐比较。[C507](research/topics/dd2/observation_query_complexity.md) 给固定三维内循环轨迹的认证查询分离。[C508](research/topics/dd2/single_observation_randomized.md) 对单记录消去锥规划，并给三支撑点必要区间。下一步在真实内层轨迹比较记录复用、缩步、消元和求解器原生停止，计入取证和回退成本。仿射强单调记录子集的另一条边界留在 [RUN 迁移报告](research/runs/RUN-20261211-observation-design/reports/translator.md)。

**DD 与全局表达、可判定性。** [C498–C499](research/topics/dd2/global_dynamical_expressivity.md) 给全部参数的完整精确标量联合像下的任意紧归一动力、Dini 门与凸梯度径向刚性。[C500](research/topics/dd2/convex_proximal_reachability.md) 给固定可计算强凸近端、有理初值、真实几何尾下的精确边界到达不可判定。解析/多项式表示及正裕量可达性另有自己的量词。

**原图方向余量与目标几何。** [C494](research/topics/dd2/sharp_residual_radius.md) 已核有限维完整紧凸归一纤维的精确真误差半径及原轨道逃逸逆向。[C495](research/topics/dd2/critical_angular_compensation.md) 给一阶零层的二阶校正和原长度半阶门；最优势不达到及高阶再退化开放。[C496–C497](research/topics/dd2/smooth_target_geometry.md) 给固定目标芽的余维阈值、临界曲率距离、原范数的固定步数边界和无限长可达。高维非脐的逐边法向势失败，方向拼接补偿仍开放。见 [独立裁决](research/runs/RUN-20261206-dd-structural-theory/DECISION.md)。

**从原图拆解 DD 的三项信息。** [C492–C493](research/topics/dd2/degree_and_coverage.md) 已核相同最优 DD1 数据下的全部拓扑次数、稳健覆盖的充分必要侧及 DD3 的零尺度边界同伦。一般闭图何时可从局部模型识别相对定向类，以及非零缺陷下如何证明有限远根范围，仍开放。

**盒校准的专门结果。** [C509–C511](research/topics/calibration/directional_reuse.md) 给方向事件复用、裁剪图的准确根覆盖条件和联合降距门。[C512](research/topics/calibration/covertype_regularity.md) 区分固定公开输入上的管内强单调与全域对偶唯一。[CPU 对照](research/runs/RUN-20261212-calibration-tube/DECISION.md) 的计时收益限于部分构造工作负载。参考方向学习是该应用的开放问题。

**当前作者修订：恢复 DD2 的分段主陈述。** [核心正文](research/topics/dd2/core.md#dd2-main-theorem)已按“指定 \(\varphi\) → 一般 \(\psi\) 的分段补偿 \(\Sigma(r,z)\) → A+B → 附条件的完整轨道结论”重写。原 \(\Sigma_L\) 两支、DD1 临界门与一般有符号 \(\Phi\) 均在开头直接可见；G/R/L、原残差联合域和各长度版本移至文末技术补充。C430 的数学身份保持，新增的是[与原三门逐式等价的分段证明](research/topics/dd2/reverse_compensation.md#dd2-compensation-piecewise)，不是新贡献登记。原 F1–F3 及其协议进度不变。选题工作继续服从下述作者边界。

**拓扑能否推出旧判据之外的结论。** [C489–C491](research/topics/dd2/topology_payoff.md) 已核方向图的真实最坏对数率及有限格证书，临界角漂移的积分支付及任意固定范数块扩张的同图见证，固定原真数据的 Baire 分类与任意 \(G_\delta\) 坏相位实现。下一义务是零均值和角速度变号的真实接续，须继续保全图覆盖及完整纤维。[工作室审查](research/runs/RUN-20261207-dd-topology-payoff/DECISION.md) 列最强旧基线与先行对照。

**作者修正：把 DD 数据打包成对象。** [C485–C488](research/topics/dd2/dd_object_space.md) 已构造完整原图的比例商、路长度量商和保尺度的拓扑幺半群。同指数纤维有高维结构并能穿越实际收敛分界；固定恒等切包后，距零保证在尺度空间是稠密 \(G_\delta\) 而失败仍稠密。下一义务是增加真实可拼接状态，让含方向依赖的原图复合在对象层也准确。见 [工作室收束](research/runs/RUN-20261206-dd-object-space/DECISION.md)。

**指数与拓扑探索。** [C482–C484](research/topics/dd2/index_quotient.md) 已复核能量支临界余量的商距离、原物理计步和实际尾首项，DD1 同边配对的完整图严格分离，以及同准确径向包络却相反的长度分类。后续义务是步帽支及变分支如何定义保支付的共同坐标，以及何种可验证的原算子图扰动能控制联合净余量。只属于探索 RUN 的结果，本次未改作者大纲和原验收进度。上一 Markov 桥的 B3 全输入对退化已[订正](research/runs/RUN-20261206-dd-markov-bridge/BRIDGE.md)，一般成对分支误差由原图推出仍开放。

**当前中文成文。** [DD 唯一源稿](发表成果整理/DD/main.tex) 已按作者纠正改为中文并精简为 15 页（含参考文献），章序不变。删去 DD1 的一般锐性构造与临界轨道、DD2 的单步精确实现与无 F2 另版势、DD3 的固定步长不满射附例及选参章附加渐近推论；保留原专题数学资产。正文仍有双向 DD1、三段 DD2、扩张及无限长度例、比较级数到 F1–F3 的长度叙事、存在引理/DD3、固定与变参数选取。完成数学交叉复核和中文冷读，补明普通逆的全域条件、比较函数的具体选择及引言有限指数条件。未新增或提升数学 Claim。编译方法、受检范围与后续边界见[写作入口](发表成果整理/DD/README.md)。题目由作者最后确定，通用可观察逐次选优仍非已证结论。

**成文中发现的普通逆限定。** 一般 DD2 仍使用原严格超水平的下确界，不要求原模单调。将其写成全域普通逆时，须补 \(\psi(0)=0\)（或明确目标属于逆的像）。该专门写法已在 core 和 reverse_compensation 修正；C430 的一般分段命题身份未变。反例与适用边界见 [F167](FAILED_ROUTES.md#f167)。

**选参材料已恢复。** [参数反演、共同区间与真实模型](research/topics/dd2/parameter_selection.md)核作者附件中的两支公式，另保留非单调原模的严格首端。由 \(\lambda\) 无关的原角度和线性误差界给可认证步长半直线及同窗任取变步长的轨道。小步极限的一般推断有反例。开放范围是可观察的逐次选优、一般函数算子数据上共同覆盖及完整文献比较。

**DD3 的有限维存在性材料已核。** [C477/C478](research/topics/dd2/global_proximal_solvability.md#dd3-global-coverage)给由函数型锚缺陷到同伦先验界和原近端关系满射的准确证明、固定参数反例及二维非二次分离。同一 \(\Phi\) 的步长函数和 RLEB 表示可直接复用。投稿前的主要核验是匹配 DD1/DD2 的实际允许窗及假设，并限制二维例和文献比较的主张。一般 Hilbert 投影分支另存为远期问题。

**算子运算法则与选参 · 作者指定的查新问题。** 在一般 \(\Phi,\psi\) 和原三段 \(\Sigma\) 的合同下，考察哪类分量、扰动或复合数据可验证地生成原 DD 证书，以及保留分量耦合能否扩大可认证的下降或参数区域。先对照已有结果，覆盖的子类直接引用。[文献及本库去重](research/LITERATURE.md#lit-dd-operator-calculus)固定了强固定锚、线性和映射、一般模斜率和近端可解区间的先行范围。当前缺口是同一输入最近锚、整体真残差、近端覆盖及相对已知规则的严格收益能否在同一原始算子类中同时确认。未登记新 Claim。

**最新作者修正与选稿边界。** RLEB 第四章是质量参照，不是 DD 论文的题材模板。撤回此前助手对选择稳定性、目标几何和路径尾的优先排序；数学资产 C426–C427、C444/C457、C458–C462 和[回缩查新](research/LITERATURE.md#lit-dd-retraction-priority)不删除、不降真值，也不自动占据正文。重新比较的范围不预限几何、章节数或现成成果：包括优化来源与一般图的机制差异、组合规律、算法设计与可验证性、原问题模型，以及其他真正由补偿关系打开的问题。当前没有作者批准的新三块方案；不得把本段候选范围当新选定大纲。原协议验收与各 Claim 的状态保持独立。

**上一阶段任务与已验证判断。** 作者此前要求验证 DD 对鲁棒停止/参数工作的实质贡献。[C455](research/topics/dd2/inexact.md#dd1-observable-margin)已证明完整 DD1 的联合几何可给 \(E\le\delta_\kappa s\) 的可观察规则；全接受输出保 A+B、绝对可和和点收敛，自由闭目标完整图类一步系数准确，固定非单调模型有十次内层更新/十一次图评价及 \(11N\) 总上界。两位独立重构和完整正文复核已完成；有限复算使用 Decimal80 与精确 Fraction，不替代普遍证明。

**价值与未闭义务。** 该精度门严格改善 C275 分离预算及 C406/I13 的部分充分系数，但 UI4–UI6 已给消元机制，零缺陷线性及具体模型/参数族由 C283 直接恢复。一般零缺陷预算至多放宽 25%，不改已有 Hölder 锐幂及首项常数。故未认证新收敛原理、世界范围优势、自然应用或相对总成本收益，[F162](FAILED_ROUTES.md#f162)记录断点。[17 项设计包](research/manuscripts/dd2/DD2_outline_and_pro_handoff.md#dd2-design-task-packages)仍保留；E01–E03 仅获明确子类进展，不整体勾选，原 280 项进度不变。最有信息价值的下一步是：固定同一原图和内层 oracle，证明对最强适用基线的严格精度/成本分离，或关闭一般消失净余量的函数型容错边界；不能再把完整 DD1 的收敛当待补问题。

**术语校正（2026-11-21）。** 完整 DD1 不是只给零点集距离：在 \(\sigma_R<T(\ell/\lambda)\)、线性真残差、零输入驻定、实际步存在和留域前件下，它同时给 DD1-A 的统一距离收缩和 DD1-B 的线性步长界，因而 \(\sum_k\|x^{k+1}-x^k\|<\infty\) 并收敛到某个 \(S\) 中的点。此前把 DD1 误换成较弱的 DD2-D 单步合同，才引入了不属于完整 DD1 的“切向漂移”讨论。C447 和仿射零线例只能说明删去 DD1 兼容/步长门后的弱化扩展，不反驳 DD1。鲁棒步界现按作者说明理解为：由 DD1 余量计算近端内层误差允许值和停止准则。完整校正见 [DD 点与零集澄清](research/audit/DD2_POINT_VS_ZERO_SET_CLARIFICATION_2026-11-21.md)。

**原协议长期主任务。** 把 [DD1–DD2 全量验收清单](research/audit/DD2_ACCEPTANCE_CHECKLIST.md)逐项完成，从第一项未勾恢复。已签收§1–§6及S07.01–S07.03，共84/280项；下一项为S07.04。每项证据和独立复核就绪后单独提交、推送并确认远端。进度以清单实际勾选为准。

**DD1 恢复的当前门。** [恢复正文](research/topics/dd2/dd1_recovery.md)已核原前件、零输入修订、统一估计、完整四点锐值及临界门。D1O1–D1O12 现把逐尺度极值提升到完整闭图局部类，给全部纤维、显式拼接和不变窗；C443 独立给固定二次数据在同一射线图的每尺度达到。共同因子、给定目标、同图尺度序列及实际轨道分别验。S03.09 已按参数、维数、完整零集及不变窗核临界真实旋转／二周期；C444 另给每尺度临界、两项最小常数同边取等而全部轨道两步终止的固定射线图。S03.10 已核第三项仅在非下降区活动、原二维自由类投影已准确；C445 独立给一维自由闭目标的准确最大值、三段临界门及同图任意小二周期。S03.GATE 已将 C400 反推及 C285 反射换参接回原严格门，核正尺度／零尺度、原路径估计及全部局部预算；D1K6–D1K8 对每个坏侧参数给实际最小缺陷恰为该值的完整失败图。S03.SCOPES 已用 D1Q1–D1Q3 分别验收自由四点和完整局部 PPA：每个可行标量对的完整实现、正输出与零输出的不同纤维、归一化步长最大值、同图尺度序列及真实轨道均有逐项合同。原自由类与一维新版本保持分开。

**已核证据地图。** [一般有符号几何](research/canonical/dd2_general_phi_exact.md)保存 C414 的同一四点实现；[函数条件正文](research/canonical/dd2_function_hypotheses.md)保存 C417–C422、C428–C429、C437–C438，分别处理原真残差、准确包络、计算合同、函数与广义逆条件、最大值及严格共同余量。[目标几何](research/topics/dd2/target_geometry.md)保存 C426–C427 的凸目标、固定射线与仿射代价；[反向补偿](research/topics/dd2/reverse_compensation.md)保存 C430–C431、C434 的原模预算、非空端点、完整窗兼容障碍和取等量词；[联合关系](research/topics/dd2/joint_relation.md)保存 C435 的精确单边代价及 C436 的完整前像必要门。各 Claim 的原有定义、条件与范围以正文及 CLAIMS 为准。

**当前动力学边界。** [S04.01](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-strict-distance-acceptance)已按 C438 分开每边严格、逐尺度共同余量和统一比例，保原残差域、正下界、非空性及零输入合同。C418 的完整闭图给逐尺度严格却距离趋 1、实际步长与真残差趋 1 的轨道，故严格性本身不提升为收敛或长度。[S04.02](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-distance-zero-acceptance)已核距离趋零的准确标量右侧条件、实际强边聚点及净耗散路线；C446 独立用同一个一维完整闭图的有界轨道，分别暴露允许图闭性和限输入仍在认证窗的缺口。[S04.03](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-point-convergence-acceptance)已核实际步尾、全锚可和误差与定位三类充分机制；C447-A 的半阶零缺陷圆聚点与 C447-B 的线性真界区间聚点均为连续完整原图，排除仅加有界和渐近正则的点收敛推断。两分支不是同数据比较，平方步可和仅属于 A。[S04.04](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-finite-length-acceptance)已核同一步势、C401/C419 积分与 C400 比较尾和；C420 的必要性仅属固定连续非减模、零缺陷统一类。C444 的有限终止图含等距正步，故固定图有限长甚至不必拥有覆盖全部边的单一距离势。[S04.05](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-asymptotic-regularity-acceptance)已核平方耗散、路径累计亏损、有限距离极限及加权证书的实际步结论，分开松弛方向与实际更新。[C448](research/topics/dd2/asymptotic_regularity.md)用两个完整闭图分别给距离几何趋零但步长趋 1，以及全部轨道渐近正则却存在距离趋 1 的轨道；函数零值不能替代穿孔零端条件，预紧闭性桥保留额外假设。[S04.06](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-residual-zero-acceptance)已核固定参数下实际步到完整真残差的传递、原模零端的标量门与变参数/松弛评价点。[C449](research/topics/dd2/asymptotic_regularity.md#dd2-true-residual-without-selected-regularity)保 C448-A 的长步链并加入短前像，全部轨道真残差几何趋零而该链步仍趋 1。[S04.07](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-target-identification-acceptance)已分开闭目标距离、零值图闭与受检恒等边的识别。[C450](research/topics/dd2/target_identification.md#dd2-target-identification-boundaries)给所有轨道有限长仍可能趋于目标外零点或非零点的三个精确删项；弱拓扑和物理指定 lift 保各自前件。[S04.08](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-nonlinear-rate-acceptance)已用完整实际轨道而非多项式上界核无 R 线性：C400 的匹配旋转点收敛而无限长，同数据 \(F=I\) 却几何收敛；C399 的完整剪切与负缺陷非单调例有限长且非 R 线性。各目标由对应原 DD 数据认证，固定图法向后继另算。[S04.09](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-variable-ratio-rate-acceptance)已给 C399 的显式计步界与原位置预算，[PR4–PR7](research/canonical/dd2_power_defect_finite_length.md#dd2-sublinear-power-rates)核实际剪切的距离、点误差和尾长渐近常数；统一类指数不可提高不转授固定图或更强正下界。一般比较与积分计步只在自己的保序、自映射和留域合同下使用。[S04.10](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-nonpower-rate-acceptance)已核 C400 的平方对数计步与 [C451](research/topics/dd2/nonpower_rates.md#dd2-log-half-order) 的对数强化半阶原模。C451 的完整旋转/剪切给真实常数与 \(\beta=1\) 长度失效；\(\beta>1\) 剪切有限长却无任何正幂点率。相应统一距离/点/尾界来自原目标复合及原势；必要性仅属 C420 的零缺陷统一类，两种指定零集不混。[S04.IMPLICATIONS](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-dynamics-implications-acceptance)已核十二条非对角箭头：仅实际有限长度无条件推出范数点收敛，指定目标识别仍另核；四个完整图见证覆盖其余箭头与正向合取边界。原模零端、全锚误差、实际步帽、同一步势及严格定位预算各保自己的充分量词。[C439](research/topics/dd2/scalar_iteration.md)给纯复合趋零的有限退出判据，并用两个完整闭图证明：相同单步数据和处处达到的准确包络，连同其一致趋零的复合，仍不决定全部实际轨道是否趋零。[C440](research/topics/dd2/scalar_iteration.md#dd2-monotone-majorant)已给非减主曲线、全窗标量一致性及连续构造的准确条件。必要性不能转授任意固定图，预设目标 \(A\) 也不能被放宽后的主曲线替换。C419–C420 的长度证书及其必要性继续保留各自范围。

**S05.10 的替代机制已验收。** [替代机制](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-alternative-mechanisms-acceptance)已固定三层势和同数据/加结构的比较：C458/C461的精确尾不能被换证明降低，固定角状态能突破距离支付；C463给无误差界的有限维凸近端尾界与Hilbert维数反例；C464在有限维、固定λ和域内初点的全局极小化近端上自动证H3，对具有一个凹型KL聚点的轨道自足完成邻域锁定和有限长度。三席已逐源冷读实际证明、身份、图边及地图；两卡登记为derived-checked。同数据最优不能降低、文献机制的额外前件和指定目标识别均保原量词。

**S05.F1 原式吸收已验收。** [精确来源和吸收](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-f1-source-and-absorption)固定可恢复Git转录的原F1，普通逆、半尺度和λ位置未变；原509行附件字节未重新取得的界限明记。FA1–FA9以实际原残差证明q≤t/2窗中的统一半平方余量，并用C453剪切严格反驳F1本身自动有任何统一正余量。原D预算与实际最小缺陷、signed下界、原目标和零驻定分开；三席已读实际八处正文与登记并签收；原F2另有独立验收条目。

**S05.F2 原逆模作用已验收。** [原逆模作用](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-f2-inverse-role-acceptance)把b_inv=o(id)、ψ(r)/r→∞和q=o(id)逐域互换，并分离只需非严格线性比较的实际缩窗条件。原组合先取步下界后吸收，不把小o误作有限长或强正则。FB6–FB7的严格增连续插值说明两个逆的小o等价不保证点态渐近；C453/C456及线性完整近端保各自作用边界。三席已独立重构并实际冷读七处正文与登记，无未关闭实质异议；F3与原望远镜分别由独立专项核验。

**S05.F3 原主函数条件已验收。** [原被积函数与主函数](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-f3-majorant-acceptance)核同一全窗非增可积上界，不要求原g非增或主函数零点有限。FI1的最小主函数有准确两倍整窗积分比较，原q连续时直接给正窗C¹凹势；FI2只在共同逆域核零端等价，不用F2。FC3–FC5给振荡、固定窗尾与删q保序的纯函数边界，C456保固定图的长度区分。三席已独立重构并逐源冷读七处正文与登记，无未关闭实质异议；原望远镜另经独立专项核验。

**S05.TELESCOPE 原组合已验收。** [原组合独立重构](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-original-telescope-acceptance)已从原真残差逐边推出P/G支付，有限前缀含首出边再调用覆盖，分别证明距离趋零、强点收敛和限点位置。原严格支付使预算等号也足够；全窗锚覆盖的相对闭性替代和K帽新常数均有独立证明。FT5各实际模型精确保留其他前件，不把原P不支付升级为所有势失败。三席已逐源复读实际七处终稿与所有边界，无未关闭实质异议；S06未预签。

**幂次机制与长度范围。** S06.01–S06.02 已核：[PM1–PM12](research/canonical/dd2_power_defect_finite_length.md#dd2-power-regime-mechanisms)以同一坏边尺度分清能量、线性DD1和最近锚上帽三支，保预设目标、signed范围、零例外和实际点率；q>1好临界完整链可只有线性。[PL1–PL15](research/canonical/dd2_power_defect_finite_length.md#dd2-power-length-threshold)核纯幂零缺陷统一类的严格半阶门、同精确模旋转/径向对照、负幂预算重新认证φ_D，以及实线任意闭S的准确支付s=t−a。三席已逐源复核这两项；后续常数、最优率与更强失败不预签。

**已核 S06.03。** [半阶完整合同](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-half-order-complete-acceptance)将原F(y)=‖y‖Qy完整反解为唯一近端，HE1–HE9逐项核真纤维/零点/覆盖/所有输出，有限步调和界独立证明每个正初值点趋零而无限长。原F3和比较尾未通过，非负锚并非全对单调；不改变C399/C456身份。八处实际正文与四栏已获三席独立终稿复核，无未关闭实质异议；低幂更强失败另见下项专项。

**已核 S06.04。** [低幂更强失败](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-subhalf-strong-failures-acceptance)已获三席独立重构和十处实际正文/地图/身份终稿复核。SF1–SF9核无界剪切及精确前缀误差，C465核任意q<1/2,K,λ的全域有界圆族、最高局部幂和全部正初距。两图距离/残差/实际步趋零、平方步可和，仍分别无界或有界不收敛；真实长度正幂增长超出半阶Φ0全类O(logN)。不将半阶已存在的点失败误判为新阈值，不外推负预算、固定小位置窗或全锚/真凸近端。本项已签，临界常数另见下项专项。

**已核 S06.05。** [临界常数](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-critical-power-constants-acceptance)已获三席独立三支推导和CK1–CK10及八处实际正文/登记的终稿复核。任意K/λ的降距门与预设曲线的更细常数分开；固定φγ要求M+γ<c²/2，q>1固定κ要求M<c²κ^(2/q)，两种等号均不允许。完整连续旋转、原DD1真实坏图、强幂二周期及指定目标单向反例各保全纤维/全部输出/不变窗；下一项S06.06，其余未预签。

**已核 S06.06。** [幂条件弱化](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-power-condition-weakening-acceptance)已完成纯幂参数、可比函数余量和固定图范围的独立推导；WR1–WR10及新C466/AF1–AF7和九处实际正文/登记已获三席终稿复核。新反向保闭仿射S、全域有值F、完整真界、所有选择小盒不变及有界不收敛；它不通过严格A。C424接口先给φ再算D，允许无共同主阶余量但另核积分、可比性和同窗完整图。下一项S06.07及后续未预签。

**已核 S06.07。** [必要指数子类](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-power-necessary-subclasses-acceptance)已独立重构共同R⁴/仿射S/连续单值完整同胚类：∀M>0再各缩窗的准确距离门pq>2，有限长门另需q>1/2；目标在M之前先选。C467/CI1–CI8给完整连续对合和任意小不变位置窗的二周期，C468/SN1–SN10保固定M临界例外与单点强幂正向。实际证明、身份、图和答卷九处已获三席终核；已签74/280，下一项S06.08及后续未预签。

**已核 S06.08。** [最优率模块](research/topics/dd2/power_rates.md)固定纯幂自由完整类，以C469同图逐步实现、C470准确W全尾、C471点Q边界给全部参数好侧的精确距离/点/尾包络及最佳渐近常数。三席已独立重构并逐读九处实际正文/身份/图边/四栏，所有关键量词及补丁终核通过；C469–C471为derived-checked。已签75/280；下一项S06.09需独立验收达到算子，未预签。

**已核 S06.09。** 三个新席先独立重构后逐读十处实际证据：[FX1–FX2](research/topics/dd2/power_rates.md#power-complete-fibers)穷尽全部原纤维与近端根，将每初距一个完整图、同轨全部k的距离/点/尾达到性落实到全部参数好侧。原目标、完整真残差、全选择/存在轨道、局部预算及额外结构类边界核准；旧低L锚距/集合距能量歧义已消除且原身份不变。已签76/280，下一项S06.10未预签。

**已核 S06.10。** [一般函数恢复正文](research/topics/dd2/functional_power_recovery.md)已独立重构混支同一步支付和完整取等图，C472固定连续非减D及可逆原ψ；同一W恢复纯幂分类，原φ与计算µ严格分开。PC/CB还核默认χ积分、C419/C420及原F1–F3的范围。三席独立重构并逐读十一处实际终稿、身份、E784、地图和四栏通过，无未关闭实质异议；C472为derived-checked，已签77/280，下一项S06.ABOVE未预签。

**已核 S06.ABOVE。** [AB逐区合同](research/canonical/dd2_power_defect_finite_length.md#dd2-power-supercritical-classification)按pq>2逐q给目标认证、小窗、距离、点和有限长度。低半阶完整连续反例、强幂β尾与Q阶、M0和signedΦ边界均已写入；新三席先自检/独立重构，再逐读六处实际证明、原证据、C470支持和四栏通过，无未关闭实质异议。已签78/280，下一项S06.CRITICAL未预签。

**已核 S06.CRITICAL。** [CT逐区验收](research/canonical/dd2_power_defect_finite_length.md#dd2-power-critical-classification)保pq=2三系数、严格侧准确W与率、原目标端点和每个坏M的完整持续轨道。强幂名义等号与逐尺度门、M0切支、C467结构反向及C471点Q门分开。新三席先自检和独立重构，再逐读六处实际CT/原证明/身份及四栏通过，无未关闭实质异议；已签79/280，下一项BELOW未预签。

**已核 S06.BELOW。** [BL分类](research/canonical/dd2_power_defect_finite_length.md#dd2-power-subcritical-classification)明确正M三个q的完整持续失败、不可删外帽和跨输入小性；M0、较强原数据、具体径向及固定单点各保正面。AF/SN全部根/真ρ/同图不变窗与所有轨道/一条周期量词已写。新C473给固定单点准确下降、最小实际尾及全小初距同图取等，慢桥保原R₀全部数据；三席已独立重构并逐读八处实际正文、身份/E785/地图/四栏及最后限定，全部核准且无未关闭实质异议。C473为derived-checked，已签80/280，下一项S06.TAIL未预签。

**已核 S06.TAIL。** [TL正文](research/canonical/dd2_power_defect_finite_length.md#dd2-power-tail-acceptance)重推原凹幂实际支付及全部边界，C399-v2单列可核常数/首步共同余量/位置预算等号，不改v1。三新席已四自检及独立重构，逐读七处实际正文、身份/E786、地图和四栏及最后原域补行通过，无未关闭实质异议。C399-v2为derived-checked，S06.TAIL已签收。

**已核 S07.01。** [DS正文](research/topics/dd2/operator_separation.md#dd2-dd1-strict-operator-separation)已独立重构完整主族的DD2预设目标/Σ/finiteL与任意λ下DD1实际失败；C474-v1保全部真纤维/原根和零位置量词。旧负锚例全域排根及真模严格/最小共同系数已校正。新三席已逐读八处实际正文、身份/E787、地图和四栏及全部最后补行，无未关闭实质异议。C474-v1为derived-checked，S07.01已签收。

**已核 S07.02。** [RS正文](research/topics/dd2/operator_separation.md#dd2-old-rleb-separation)固定旧普通P1–P4/C09、S19一般统一能量及当前线性能量，C475-v1以全小输出真模下界和准确锚反射排所列旧普通统一合同的全部证书；全对sqrt(m)与C209/C212正反范围已独立重构。新三席已逐读八处实际合版、C475/E788与四栏及最后来源/原域补行，无未关闭实质异议。C475-v1为derived-checked；该项的单独提交已持久化。

**已核 S07.03。** [NM正文](research/topics/dd2/operator_separation.md#dd2-nonmonotone-complete-operators)固定C474两完整图及原步长/欧氏DD2；C476-v1新增每固定SPD下的任意小两点扩张与同J单调预条件表示排除。三新席已独立重构原全根/φ/Σ/原F/尾、加权负对与正平方项，并逐读八处实际C476/E789、四栏及最后补行；无未关闭实质异议，C476-v1为derived-checked。已签84/280，下一项S07.04，后项未签。

**当前势存在条件。** [S05.01](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-potential-existence-acceptance)已将 JP18 的有限路径判据抽成 [PE1–PE4](research/canonical/unified_ppa_joint_certificates.md#ujc-distance-potential-existence)：同一尺度边集每个起点的全部有限路径成本有共同有限上界，恰等价有限非负同一步势存在；零归一、外包络与统一类量词分别核。C401/C419、原 F1–F3 和比较尾给可验证充分证书；C278 的原 E0 桥证明严格降距、全选择两步终止及真实统一预算仍不强迫距离势，C400 的无下界对数势解释为何单有实值势差不够。没有改变 C277/C278 的原模型或另造同义 Claim。[S05.02](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-raw-potential-construction)已核原域积分、有符号比较和 C435 最大实际成本的联合构造；IP1–IP2 直接算非单调原模下界，JB1–JB4 的最小性按支付函数归一。正锚信息、原目标与完整窗量词未被放宽；同数据 C400 旋转和恒等算子排除由数据级失败反判所有固定图。[S05.03](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-computable-integral-acceptance)已核等价二进级数、认证紧段与零端尾界、普通逆平方积分恒等式；共享有效连续模仍不赋予有限点值普适敛散裁决。数学可积性、数值误差、原全窗吸收及实际轨道前件各自核验。[S05.04](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-integral-necessity-acceptance)已核 C419 的充分性、C420 零缺陷类与 C424 可比余量类的充要性；保原预设目标、平台完整真残差、真实坏轨道及局部预算。固定图、弱候选、正锚信息、更强目标和一维单点的必要性边界分别核实。[S05.05](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-potential-regularity-acceptance)已核势差所需下界、积分的实际正则性与可选凹 C¹ 构造；[C452](research/topics/dd2/potential_regularity.md#dd2-potential-regularization-obstruction)登记同一完整图的最小有限势及无法非减/内点连续规则化的边界。真实轨道统一两步终止，固定图势与全数据类、零端与内点、原势与替代势分别保范围。[S05.06](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-nonpower-gauge-acceptance)已核原域直接路线、C451 的全窗对数尾证书、C424 的修正余量和 C428 的 signed 振荡；非单调原 ψ 可不经过连续非减包络。原目标、积分吸收与可计算合同各保前件，松包络丢失证书与原真实轨道分开。[S05.07](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-integrability-weakening-acceptance)已核两项新证据：原 F3 与直接/和函数逆积分的零端等价；[C453](research/topics/dd2/original_f_conditions.md#dd2-original-f1-without-f2)保 F1 删除 F2 的混合势和完整剪切；[C454](research/topics/dd2/irregular_zero_defect_length.md#dd2-irregular-zero-defect-length)把一般原域 bψ 的必要性核到同一个闭完整壳图。零/严格吸收非正类与正锚、更强目标或限制结构分开。两新身份经三席实际终稿复核升为 derived-checked。[S05.08](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-finite-length-candidate-failures) 已完成五层候选失败的验收：C456 的精确原幂模凸径向图仍使所有正可测有效步下界积分发散；C457 的连续完整角度图全部真实路径有限长，却无共同下有界距离势。两新身份与地图均经三席实际终稿复核，登记为 derived-checked。

**S05.09 最佳尾验收。** [C458–C461 的实际证明](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-optimal-tail-acceptance)已由三席独立重构：零缺陷原模的准确最坏全尾、原非单调残差域的上确界逼近、可积候选的近最佳与首项、恰匹配预算的加法 Lt 界分别保合同。C459 的三个闭完整终止图分开逐轨、逐状态、逐尺度和零端统一预算。三份正文、四张身份卡、E770–E773、地图和清单均已三席实际终稿签核；四身份升为 derived-checked。S05.10 已验收不依赖指定距离势的其他机制，原公式按各专项独立核验。

**反向与仍未升级的范围。** [C441](research/topics/dd2/reverse_compensation.md#dd2-original-envelope-inverse)已核原两项式的精确数值逆，以及非正下界、真正下降目标中与准确自由逆的等价。正下界完整窗兼容不能由逐尺度非空推出，C436 的前像过滤仍只是必要门；固定图和精确零集还需各自范围。自由单边、同图全尺度和共同轨道的量词不互换。后续完整协议验收仍未完成，不能以现有局部结果宣称全部算法、动态最优或公开新颖性已经解决。

**取等证据。** [C435/C437 的同一构形证书](research/topics/dd2/reverse_compensation.md#dd2-attainment-certificate)已把弱层命中、物理步长与完整纤维核到同一边。原 max 达到且与准确类上确界同值仍不够：同数据正下界完整图族只逼近 \(1/2\)，每个固定图的最大值较小。预算边界、输出取等、同图全尺度和共同轨道继续分别判断。

作者已澄清 DD1 和 DD2 都采用一般有符号锚函数 \(\Phi\)。DD2 先把 A 改为指定的下降曲线 \(\varphi\)，再反推 \(\Phi\) 和一般输出真残差误差界 \(\psi\) 的补偿。固定线性误差界是 C400 的证明特例。新会话先读 [GPT Pro 开工提示词](research/audit/DD2_PRO_START_HERE.md) 并做四个自检，再继续清单。

阶段提交 `cd028d5` 建立了 [协议主索引](research/audit/FINAL_PROTOCOL_MASTER_2026-11-21.md) 和三份分节审计。后续复核发现原 F1–F3 被替换、DD1 完整图锐性被额外连续单值要求掩盖、\(q>1\) 临界常数可以补证。仍未达到原协议最终交付门。当前证据按以下范围使用。

- §1–§3：一般符号 Phi 的精确根区间、正部公式反例、DD1 两段门及算子层 sharpness 边界；C414 的正式证明在 `research/canonical/dd2_general_phi_exact.md`。
- §4–§8：原 [F1–F3](research/audit/FINAL_PROTOCOL_S4_S8_2026-11-21.md#dd2-original-f1-f3) 由 C401 恢复；[C416](CLAIMS.md#c416) 给出 \(q>1\) 的锐常数与一个完整图的任意小二周期；[C399 的剪切见证](research/canonical/dd2_power_defect_finite_length.md#dd2-sublinear-power-rates) 核实 \(0<q<1\) 的距离率及 \(q>1/2\) 的尾长、点误差指数。
- §9–§17：PPPA reduction、shadow recovery、双残差、算法、分裂、文献、原创性和独立审查。

周会选稿中独立核出 [C423](CLAIMS.md#c423)：非减模的共同位移几何按两条精确单侧包络取小，完整纤维配连续非单调输入模可严格联合改善指定尺度。待查连续单值和优化来源子类，以及统一局部或真实轨道的收益。

正文按每项获得强答案后的数学增量排定。[五章已备与待证 22 项交付表](research/manuscripts/dd2/DD2_outline_and_pro_handoff.md#dd2-paper-required-inventory)专供文章认领，不代替正式 280 项验收。[第 5 章优先认领](research/manuscripts/dd2/DD2_outline_and_pro_handoff.md#dd2-cp-main-task)把 Q20–Q22 合成真实非分离临界 CP 的分量补偿、同模型轨道与 \(U=0\) 严格比较任务，以 C405 为起点，[C433](CLAIMS.md#c433) 作临界 DR 恢复对照。第 3 章加回作者原问：[DD 自身认证下降而不靠步长绝对可和仍证明点收敛](research/manuscripts/dd2/DD2_outline_and_pro_handoff.md#dd2-nonabsolute-main-task)；现有 C319 两步相消例的 A 是额外由法向结构得出，DD 标量包络不足以认证，故新桥未闭。第 3 章另在 [C424](CLAIMS.md#c424) 的临界余量截面上求更一般的长度及尾量判据；第 4 章使用 [C432](CLAIMS.md#c432) 的 Moreau 能量与完整前像基线，求真实优化的一步替代锐界。具名旧普通RLEB直接/统一能量合同的同模型分离已由[C475](CLAIMS.md#c475)核准；文章对更广机制的范围仍须保C209/C212已存正面，不据此声称全部历史类包含；A+B 若指实际 A、B 结果合取，不得声称 DD 成立而它不成立。双残差现有结果用于附录，在自然完整类证明严格联合增益或实质冗余仍可进入结构比较。[逐项裁决](research/manuscripts/dd2/DD2_outline_and_pro_handoff.md#dd2-editorial-280)保留全部题号及理由。

尚未闭合的研究包括任意非规则 gauge 在完整整窗的最优相容与动态尾势（C417 已精确处理单边，C420 已关闭连续非减模的零缺陷统一类）、同对象量词下的文献与严格包含/不可比较证据，以及 fiber 与算法问题。指定闭凸目标或连续单值近端的 \(q>1\) 临界锐性单列。按清单顺序使用或补齐证据。

最新验证：`python3 research/validate_assets.py`、`python3 research/code/dd2/verify_outline.py` 和 `python3 research/build_graph.py` 均通过。

# 当前研究状态

依照[作者原版 DD1–DD2 最终数学验收协议](research/topics/dd2/DD2_FINAL_ACCEPTANCE_PROTOCOL.md)，完成 §1–§17、第八部分 28 问、第九部分交付物及最终六问。[逐节历史审计](research/audit/DD2_FINAL_ACCEPTANCE.md)给出既有证据和缺口。前次结果逐项复核后可按实际证明范围复用。

**DD2 主定理。** [C400–C401](research/topics/dd2/core.md) 已完成目标下降曲线的反向缺陷预算、平面可实现性、距离与长度分界和一般误差界的积分势。全域完整线性误差界例可达到指定曲线却无限长，闭仿射目标例还可沿切向逃逸。[C411](CLAIMS.md#c411) 已闭合低 \(L<1/2\) 步长支在同一闭零集和固定完整图上的逐步实现，给出局部孤立的无限长度例。[C413](CLAIMS.md#c413) 用相对法锥的统一正向排除有限维一般闭凸集上的收敛锚链与可和链。闭凸集上锚不收敛的链仍开放。

**P2 扩张。** [C408](CLAIMS.md#c408) 已闭合近极小完整图值 lift 推出完整真残差界的精确存在量词，并给出只选一支的 (G(y)=\{y,y^3\}) 反例。原始—对偶块的完成平方和 Schur 补 LMI 已写成可逐实例核验的矩阵门。更弱核控制、任意坏值选择和非分离非线性分裂仍是开放义务。

**P0/P3 验收。** [C410](CLAIMS.md#c410) 的先行性攻击已逐式重构 Lauster–Luke 2021、Alcantara v1 与 Li–Mordukhovich 2012 的可和比较、全锚半单调和 Hölder PPA 结果；论文措辞必须承认这些重合，DD2 的差别限于最近锚/允许子关系、函数缺陷和反向几何达到性。[C412](CLAIMS.md#c412) 闭合一般势的 Δ\(_\Theta\)+\(\eta\) 扰动预算、二点物理恢复和固定图分布式前向—后向证书。变图、异步、一般非单调网络及更弱核控制仍开放。

**DD2 松弛与约化。** [C402](CLAIMS.md#c402) 闭合方向自适应净耗散及 Hölder 近上限松弛的长度阈值。[C407](CLAIMS.md#c407) 进一步把方向商、缺陷吸收和松弛选择分成三个可审计量，给出同时临界常数、最近锚／全锚／零聚点的独立量词及等号保半径见证。[C403](CLAIMS.md#c403) 闭合双误差界的局部双向传递、线性联合全图锐性和一般精确几何。额外过松弛根式来自输出锚。[C404](CLAIMS.md#c404) 已有退化 PPPA 全纤维真误差界、有限维可验证恢复、原到约化的证明与逆向障碍。最近锚的存在、投影目标闭性和跨输入相邻影子控制须保留。一般非线性全图最坏轨道和更弱核控制仍有独立义务。

**DD2 应用和成文。** [C405](CLAIMS.md#c405) 闭合固定松弛的具体临界 CP／DR 子类、非零 \(U\) 分量充分式、物理慢速及长度锐边，其他分裂已有受限固定步证书。非分离耦合、一般自适应分裂与分布式图仍开放。[C406](CLAIMS.md#c406) 闭合真图受扰输入的绝对势、相对残差和保率条件，并给欧氏可和失败的完整例。一般扩大算子内层和带噪变松弛恢复未闭。[稿件结构和 Pro 任务书](research/manuscripts/dd2/DD2_outline_and_pro_handoff.md)固定成文顺序和送审前的先行性义务。

**DD2 幂次有限长度。** [C399](research/canonical/dd2_power_defect_finite_length.md#dd2-power-defect) 已闭合普通 PPA 的同一步幂势与有限前缀留域。输入缺陷 \(Mt^p\) 可由实际步长平方吸收，临界 \(p=2/q\) 的严格常数为 \(2M<\lambda^2K^{-2/q}\)。半阶端点的显式旋转说明距离收敛可伴随无限长度。[与 Alcantara 的比较](research/LITERATURE.md#lit-alcantara-dd) 固定的是普通 PPA 线性分支及退化算法的恢复条件。后续义务是对非负锚定的 C212 及现有弱 Minty／Hölder 理论做同窗比较，并核退化 PPPA 下原假设的传递与物理长度恢复。一般函数包络单独给一步距离上界，长度条件仍需核验。

**DD1 的公开新颖性前沿。** [六路检索与原文比对](research/novelty/DD1_PRIOR_ART_2026-11-20.md) 确认 Alcantara arXiv:2611.20523v1（2026-11-16 提交）Remark 3.5 已明确给 DD1 第二收缩因子；其 Proposition 3.4 证明包含第一项所用步长估计。旧半单调文献也已有该根式常数。尚未定位完整分段锐门与临界构形的直接外部先例，但不能据此认证首创。下一步应核最近零锚量词、原文局部窗口和 \(\rho<1/2\) 扩展区的完整定理差异，并补未核全文。C285 已有等价三项因子与本类反例，不重复登记新数学 Claim。

**DD1 的表述义务。** 当前竞赛稿严格下降遗漏 \(XP_1>0\)，零距离反例见 [F137](FAILED_ROUTES.md#f137)；后续修订须显式固定版本。两项估计是有效上界，全参数精确因子须包含 C285 的第三项；Hilbert 扩展须保最近点存在。上述问题不推翻正距离几何分段锐门，也不改变 C285 的既有数学状态。

## 单调性与正则性的共同结构

[C396](research/topics/common_structure/orthogonal_projection_four_point_invariant.md)纠正本轮验收条件。只用一般单调性、正则性和收敛不等式时，四个指定边长有连续自由度，不能推出非平凡等式。增加同一仿射目标直线上的同侧正交投影后，换锚量与前后高度差给两次勾股分解，消去 P1P2 得到 XP1²+YP1²−XY²=2XP1·YP2，即只含四条指定边的恒量 1。等价地，单调性三角余量 a²−s²−b² 与 PPA 高度下降减锚移补偿余量 2(at−b²) 精确相等。该候选尚未完成原一般多值 PPA 的共同结构恢复。

[C397](CLAIMS.md#c397) 完成非线性 \(\omega\)--\(\psi\) 的函数级补偿接口。令 \(B=(t+\omega(t))/2\)、\(\Phi=\psi(B/\lambda)\)，只需 \(\Phi\) 的迭代趋零和 \(\Theta(t)=\sum_jB(\Phi^{\circ j}(t))\) 尾势可和，即可替换固定 \(\kappa\) 完成全部允许轨道的留域、有限长度和点收敛。点态余量 \(\tau_{\rm eff}=1-\Phi/t\) 允许趋零，幂型门 \(\tau_{\rm eff}\gtrsim t^q\)、\(B\lesssim t^\alpha\)、\(\alpha>q\) 给可验证充分条件。若保留固定 \(A:d(y,S)\le\kappa d(x,S)\) 并让完整图值反推为近端输入，则 \(r_F(y)\ge(1-\kappa)d(y,S)/(\kappa\lambda)\)，所以 A 的完整图量词强制线性真残差次正则。选定图值界、GMSR、metric regularity 与完整残差下界的区别见[正文](research/topics/common_structure/nonlinear_modulus_compensation.md)。

[C398](CLAIMS.md#c398) 完成当前图示的高维修正。仿射目标上的四点长度恒等式一般变为 a²+b²−s²=2at cosθ，只有余维一同侧或共同法向时才是常数 1；只用四条长度可保留 Gram 缺陷。另一方面，Aτ+BL 的 τ–L 收缩门只用三角不等式和范数，在任意有限维仍成立。BL 对完整图值时已内含线性 GMSR，故当前真正开放的是非线性 Bψ 的函数级 profile 能否与一般多值原图的共同结构恢复相接。

**教师交付整理（2026-11-20）。** [DD1 Obsidian 讨论稿](research/manuscripts/dd1_2026_11_20/DD1_2026-11-20_教师讨论稿.md) 已入库为 `discussion-draft/source-report`。本轮只整理上传稿的 MathJax/Obsidian 语法和图示：新图将 S 画成任意闭集合，明确 P1、P2 是两个最近点而非同一直线上的垂足。没有新增规范 Claim；DD1 的充分条件、纯四点几何尖锐性、算子层必要性缺口和后续开放问题按原稿身份保留。

**当前作者纠正。** 已有数学结构可以作为本领域的 M；工具、恒等式或技术已知不是否决理由。依实际描述、两侧恢复与原 PPA 作用判断，公开来源和新颖性另外记录。本轮按强弱补偿机制开展广泛技术筛选并即时初试，保留有信息的成功、失败和明确断点。

[C395](research/topics/common_structure/folded_projection_quadrilateral.md)完成图示四层来源的一套纯平面构造。方向和半径两条边界给单幅定长比，固定直线的同侧投影保证锚一致，折返使平方可和但普通长度发散的链趋于同一点。它的局部恒量适用于等号子族，较宽的不等式子类保留收敛论证。

[C394](research/topics/common_structure/diameter_chord_quadrilateral.md)给出固定直径与固定弦交点下的纯平面四边形族。弦平方与两条高的乘积成定比，三等分作图取精确常数 \(1/2\)，两条高的比值仍随构形变化。反复同一几何作图时四点趋于直径端点。给定此定比，反向可找出同一固定交点。

[C392–C393](research/topics/common_structure/angle_residual_exponent_balance.md)完成了最近锚角度幂与完整残差幂的锐制衡，以及无需有限长度的二维原 PPA 点收敛。两个固定零点的距离极限最多留下两个候选聚点，步长趋零排除来回切换。近锚方向亏损为零仍可在非孤立零线旁漂移，限制见 [F136](FAILED_ROUTES.md#f136)。当前开放义务是从可检验原图条件得到两固定锚的控制、推进选根覆盖，以及证明两类性质的同一结构等价恢复。

[C390–C391](research/topics/common_structure/two_circle_power_invariant.md)用交叉切线平方和有向投影构成固定两圆下的不变量，并以根轴到中点的有向距离给出沿原 PPA 的精确平方距离增减。统一步长平方余量与完整误差模积分可积给有限长度，距离侧幂指数 \(2\) 是此类条件的锐边界。还缺从原一般图数据导出足够根轴余量或选根的条件，以及同一结构的两侧独立恢复。

[C389](research/topics/common_structure/planar_segment_separation.md)已将候选 \(M_H\) 接到二维原 PPA 的原根续接、留域和有限长度收敛。候选用同一径向线段和扩张圆盘表达角度、输出距离与锚移，允许非线性 \(H\)，并实际导入 C242。当前断点是径向线段包含额外虚拟点，[F134](FAILED_ROUTES.md#f134) 已否定原一般 RLEB 全部允许边自动满足此性质。下一项有信息的义务是保留两圆的真实可行弧以修复该损失，或证明每个原实例能选出满足条件的根。单调性与正则性的两个独立等价恢复均未证明，完整共同结构仍开放。

[C388 · 两圆与一条射线](research/topics/common_structure/two_circles_common_minimum.md)闭合了固定两圆半径、任意角度下界时的纯平面共同极值问题。若无合格公共点，第一次相交的边界射线构形给出最短锚边，并对射线 \(xy\) 上全部观察点同时给出最小距离。保留了尺规存在判据及全部等号构形。

[C387 · 两锚图的平面充要定理](research/topics/common_structure/planar_two_anchor_feasibility.md)闭合了可变目标平面类的一步问题：固定输入距离与步长，求同时满足同锚方向及一般反射、输出误差半径和锚距上限的所有输出距离。每个可行值由一个线段构形实现，最小锚距与最小反射距离共同取到。用于固定原图时，图级两侧恢复、原根覆盖与同图跨步锐性另有待证。

[平面圆与两锚几何](research/topics/common_structure/euclidean_two_anchor_geometry.md)把原近端三角形、误差界圆与输入最近距离圆画在同一张图。C383 给精确锚距区间和直接标锚边的下降式，C384 用反向空球加强原一般反射模，C385 给双空球的锚移锐界，C386 给余维一仿射目标的原 PPA 锐门。经典几何移植与维数限制见正文。 原一般 RL 在不同零集上何时能自动给锚边上界或空球条件，仍待原图信息。

**两锚图与逆分支。** [两锚角度与逆分支](research/topics/common_structure/two_anchor_angle_inverse.md)按作者几何图区分原步三角形与误差界圆。C381 保留输出换锚的平方余量，得到完整真误差界与最近锚方向余弦的两段锐门和长度预算。C382 以同一逆支角度式构造原根并证点收敛，允许非孤立、多值及一般逆模。原一般 RL 的导入仍开放。下一步核如何从原锚式一般反射模提取可用的逆子图，并同时控制完整纤维和换锚余量。

**补充技术与端点。** [第二批报告](research/topics/common_structure/compensation_methods_2.md)保留28张技术卡和12项初试，亲缘与经典端点已去重说明。C377的K包络使用完整真残差，已接全对一般RL比较及一般模距离下剖面；仅零锚RL的局部转接仍缺。C378给强逆Lipschitz端点的局部原根构造；一般非孤立类没有仅靠标量EB常数定义的相反端点。C379以有符号变差容纳无Hölder EB的有限长乘积锥，C380在弱凸势子类由增长支付负曲率。下一轮可按报告六组义务充分深试；不指定唯一首攻，不把线性、孤立或势子类替代完整目标。

**强弱补偿初试。** [技术工作页](research/topics/common_structure/compensation_trials.md)筛 25 个入口并展开 10 项实际推导，证据深度逐项标明。C374 给一般模截断支付及 p>q>1 的弱残差尺度；C375 将拟对称校准转为一般真残差模，并显式提升到产品型非孤立目标；C376 将原/逆 Bregman 差及原弦置于同一恒等式；C373 是实际端点的经典 Stein 迁移。继续可分别攻：同图联合可达域、带零纤维的相对畸变、有限尺度 Carlier 接触亏损、原全对 RL 的跨步乘子。没有唯一首攻。T-coercivity 的原步兼容、纯残差动态包络、供给重标度均已定位首个断点；不据此禁用整个方法。

**当前唯一启动指令**是[给 GPT Pro 的研究提示词](research/topics/common_structure/GPT_PRO_M_RESEARCH_PROMPT.md)。它从本库已掌握的成果继续研究，不以通用 PPA 外搜或重读 Luke–Tam 作为默认发现入口。外搜用于具体工具缺口、跨领域联系或候选先行性；再次找到旧背景不算新进展。数学目标、资料使用和交付写法分开说明。旧提示词只作历史记录。

**方法不预定。** 上一轮把增量角度／拟对称指定为“唯一首攻”的选择撤回；相关文献事实不撤回，也没有证据判定该路线已优于其他候选。势、闭链、图间隙、增量角度及余导数均为可选工具。可以先取得受限类里的新关系，但原多值图、一般非线性 RL、完整真残差、同一 M 的两个等价恢复及原 PPA 存在性收敛始终是最终要求。详见[发现与筛选安排](research/topics/common_structure/ASSESSMENT.md#discovery-reset)。

首要研究义务是从两类性质各自的定义提取原图的几何含义，再找出在原近端步中连接这两类变化的关系。已有 PPA 收敛定理在候选形成后承担覆盖检验。对每个纳入的定理，逐项证明原假设与相应参数如何推出同一关系，并写清原根、留域和初值范围。以下记录保留其数学适用范围，供审查候选的断点。[现行任务](research/topics/common_structure/GPT_PRO_M_RESEARCH_PROMPT.md)

验收时分别定位同一几何关系在两个恢复证明及原 PPA 证明中用到的步骤。若去掉这条关系，仍能把两个旧条件各自产生的估计原样接成同一主证明，则该论证只支持共用收敛证书。更宽的参数或覆盖范围也只按各自证明登记。Luke–Tam 型结果与原 RLEB 用于后续检验适用范围。


[C369–C371](CLAIMS.md#c369) 把恢复缺口定位到图值尺度及跨位置比较。线性类的未知势存在精确等价于某个内积下单调，正规矩阵时等价原欧氏单调；增益归一化给同势增长与一般模完整误差界的双向恢复。[证明](research/topics/common_structure/gradient_feedback_recovery.md#feedback-recovery)。还未取得一般原图上连接这两个恢复的同一条件。全部分数弦又排除了原大步长稳定的负线性图，普遍导入需保留实际步长。

[C372](CLAIMS.md#c372) 将当前恢复边界固定为可审计的障碍：缩速保持固定目标单点反馈而破坏真残差下界，二次势在线性类只恢复等价内积单调；一般模只改变共轭代价，不修复跨位置盲区。

[C363–C365](CLAIMS.md#c363) 已把 [C362 的闭链插值](research/topics/common_structure/gradient_feedback_proximal_cycles.md#feedback-original-steps) 接到原 PPA。一次验证整个可续接原弧集，在完整残差与共轭代价匹配且参数严格时，得真实位移按固定块长几何衰减，无需 Dini。该强速率排除完整原 Dini RLEB 的慢位移图。即使将参数降低并更换反馈模，[精确积分门](CLAIMS.md#c368) 也不能导入这张图。[边界](research/topics/common_structure/gradient_feedback_proximal_cycles.md#feedback-original-limits)。[C366](CLAIMS.md#c366) 用分数弦闭链进一步从原图子纤维推出原根存在。后续共同条件须同时保留跨图点比较、完整纤维的幅度和实际原步长，并允许可和而非几何的位移。

[C362](CLAIMS.md#c362) 将 Lipschitz 反馈扩到凹模。两类扩张都可先用闭合链检验并消去自由函数值。已得到给定整条扰动近端路径的最小模预算估计及固定目标局部扰动半径，原 C242 单轨道可精确半阶插值。下一项义务是从原图生成可延拓原根，并在证明中调用凸碰撞与目标置零实际共用的几何信息。给定路径实现不提供这一步。

[C361 反馈插值](research/topics/common_structure/gradient_feedback_interpolation.md#feedback-interpolation)保留强凸反馈的两点弱单调刻画及固定目标置零代价。[复核](research/topics/common_structure/gradient_feedback_interpolation.md#feedback-review)显示，当前全点抵消 \(M_L\) 强制 \(r_F\le Ld\)，不能覆盖原 C242 的非驻定轨道；单值开集还要求原场具有势。两个反馈测试尚未成为同一 \(M_L\) 的恢复。原 PPA (9) 的一般闭零集版本已撤回，只保留单点目标或额外参数条件下的版本。下一项义务是从反馈可实现关系推出两类反馈反应的共同联系，并让该联系作用于原近端弦。

[C360](CLAIMS.md#c360) 分离原连续场的动力学与原离散近端认证。保留精确非线性反射、完整真残差、同法向原递推和全域唯一原根，仍可在任意零邻域实现原连续周期、沿零平面无界漂移，或在提高维数后实现任意给定的紧流因子。再尝试变分解释时，须逐步使用原离散图弦，不得无条件导入原连续流趋稳或正定度量梯度表示。[F127](FAILED_ROUTES.md#f127)

[C359](CLAIMS.md#c359) 分离凸化后的原图和真残差。即使逐初值补齐所有有限及无限原路径的闭凸包，仍无法决定完整真误差界幂。凡候选和侧条件仅使用这些凸化数据，都需补充原纤维信息。[F126](FAILED_ROUTES.md#f126)

[C358](CLAIMS.md#c358) 给出原近端输入扰动的切向搬运阈值。一般原 RLEB 在相应非线性尾预算下给出扰动收敛。即使真正非线性的最优模和唯一完整原根都成立，欧氏可和输入扰动仍能在两个零点间反复搬运。该障碍限定需要正的欧氏切向扰动代价的候选。[F125](FAILED_ROUTES.md#f125)

[C357](CLAIMS.md#c357) 证明固定步长原 PPA 的整个共轭类，即便记录精确目标距离和共同 RLEB 参数，仍不能决定普通单调性或指定幂真次正则性。单调反例甚至保留解析共轭、零点恒等微分、全部剪切长度及完整残差。[F124](FAILED_ROUTES.md#f124) 定位被遗漏的欧氏信息。

[C355](CLAIMS.md#c355) 进一步固定完整真残差和每条弦的全部剪切长度，仍可任意选择两步的归一化法向关系。当前首个开放环节是找到同一几何关系的两个独立恢复，使其保留所需跨点信息，同时允许原 RLEB 的这类方向自由度。[证明](research/topics/common_structure/rleb_arbitrary_two_step_directions.md#arbitrary-two-step-directions) · [F122](FAILED_ROUTES.md#f122)

[C356](CLAIMS.md#c356) 给出同一原图的覆盖谱 \((0,\lambda/(1+a))\cup\{\lambda\}\)。原一般 RLEB 可在孤立步长上成立。参数剪切仍可作观测工具，普遍导入不能假定 \(\lambda\) 附近可延拓原根覆盖。[F123](FAILED_ROUTES.md#f123)

[C354](CLAIMS.md#c354) 关闭一个拓扑导入路线：全部原根覆盖、尖锐非线性反射/完整真残差模及原轨道点收敛，可与零局部度及无局部连续选根并存。当前首要义务仍是找跨点的独立共同关系，证明两个恢复和原步驱动；若使用拓扑，需说明如何绕开 [F121](FAILED_ROUTES.md#f121) 的导入断点。

**统一结构 \(M\) 尚未找到。C351 的任务验收撤回，判失败。** 作者明确排除从原锚点 RL 加误差界出发，重写相容、消去模、调整量词或固定一侧精确幅度来恢复另一侧的研究。后续 Pro 必须寻找能够独立解释单调性与正则性的共同结构，原 RLEB 只在最终适用范围中纳入。[现行任务](research/topics/common_structure/GPT_PRO_M_RESEARCH_PROMPT.md) · [F120 失败原因](FAILED_ROUTES.md#f120)

**此前的共用收敛证书。** [C341 的补偿锚距条件 M003-v2](research/topics/common_structure/compensated_anchor_convergence.md#ca-definition) 把投稿原最近输入零锚 RLEB 与有限维极大单调 PPA 导入同一静态证书。共同引理给原轨道无限续接、原空间点收敛与平方步长可和。[第 004 轮记录](research/audit/COMMON_STRUCTURE_M_ACCEPTANCE_2026-11-18.md)保存两条导入的精确范围。

[C342](research/topics/common_structure/compensated_anchor_convergence.md#ca-sharp) 给同一旋转—漂移原场的两条锐边界：实际点收敛 iff \(\beta>\alpha\)，本证书可认证 iff \(\beta>\alpha,\alpha<2\)。在 \(1\le\alpha<2,\beta>\alpha\) 中，物理绝对长度和任意固定分组长度均发散，近零没有统一距离收缩；C277 的全锚 Fejér 后端与 C329 的宽 Gate-AT 也分别被排除。对正维仿射零集，M 的同一弦量直接控制切向绝对总长度，这既解释漂移门，也限制其能力。实际收敛但不可认证的区域不能登记为发散。

**已证数学与任务裁决。** C351 的模存在性刻画和限定恢复按原证明保存。作者判定其主要贡献仍是原 RLEB 的内部整理，不能交付为共同结构，也不能通过增加例子、锐界或更多等价命题把本路线重新判为成功。[数学重写稿](发表成果整理/本轮重构/C351_结构与条件_重写.md)

[C345 的同纤维反射刚性](research/topics/common_structure/fiber_reflection_rigidity.md) 已核对：同一个完整真残差下界同时限制不同真实图值的剪切位置和最近输入零锚差，保留原一般模及非达到的下确界。该关系尚未承担相容或下降；丢去位置项只恢复旧半和界，[F114](FAILED_ROUTES.md#f114) 记录这一断点。这条路线没有完成统一结构任务。

[C346 的回返—残差转接](research/topics/common_structure/return_gap_and_loop_reduction.md#return-residual) 已核对：全锚平方耗散使任意有限回返缺口控制完整真残差；覆盖完整纤维近极小值时，二者可双向转移线性误差界。任意周期的共同零锚误差界则由连续补偿耗散推出，原一般 RLEB 仍先用旧兼容建立下降，[F115](FAILED_ROUTES.md#f115) 固定此去重断点。这条路线的反向恢复承重缺口保持；形式上的两条切片仍不能连带获得 C351 的接收。

[C347 的保残差最大补全](research/topics/common_structure/residual_preserving_fiber_completion.md) 固定所有原允许根、完整残差、误差模和兼容参数后，仍允许把实际输出纤维填满原残差开球以外的全部方向。因此一般原 RLEB 不能无条件推出完整纤维额外方向或非平凡倾斜距离下界；[F116](FAILED_ROUTES.md#f116) 指出这一量词障碍。只测允许方向同时使用完整残差的候选不受此直接反驳，但必须证明两种信息的非冗余转接。[C348 倾斜纤维两等价](research/topics/common_structure/tilted_fiber_equivalences.md) 的数学链已核，但原 RLEB 的已有下逆关系直接给出更强下降，固定原收缩强度仍未使倾斜距离承重；[F117](FAILED_ROUTES.md#f117) 保存精确归约。[C349 两项尺度匹配](research/topics/common_structure/matching_certificate_reduction.md) 的同参数两等价与多值纤维阈值已核；但三个必需测试都可删除其反射越界机制，两恢复均为同一旧原近端扩张水平的截面，[F118](FAILED_ROUTES.md#f118) 固定这个主链分离。[C350 跨边完整残差损失](research/topics/common_structure/incoming_residual_reflection.md) 已核优化反射偏差与前后完整残差的精确分解，原全部初值也被保留；但严格相容下新增方向费用可被点收敛证明舍去，[F119](FAILED_ROUTES.md#f119) 保留这一限制。[C352 的同一步有符号平移](research/topics/common_structure/reflection_residual_transfer_candidate.md) 保留完整纤维门槛和若干恢复的真实推导，其自身结构终审尚未完成。[C353](research/topics/common_structure/radial_shear_obstruction.md) 固定一点剪切不能无条件恢复两点单调的独立障碍。

仿射切向相消、一般 KL 和变化右端正则性可作为扩展检验。[C343 增维真残差锚距](research/topics/common_structure/lifted_residual_distance.md) 与 [C344 有限零锚](research/topics/common_structure/finite_anchor_convergence.md) 保存两个不同方向的候选推导，自身独立 G7 尚未完成。公开先行性另待与准 Fejér/势函数理论精确比较。

**G3 的 LT 边界保持。** [C340](research/topics/common_structure/lt_ball_localization_obstruction.md#lt-ball-counterexample) 的完整二维线性图满足全部 LT 结构前提及严格参数门，却否定正式 Theorem 2 的同球根覆盖；实际轨道仍全局收敛。完整 LT 的修订导入须独立区分较小初值域与较大工作域并证明续接，不得直接沿用印刷同球句。本次以经典极大单调行完成 G3，没有宣布所有 LT 或其他组合已导入。

[C333–C339](research/topics/common_structure/nonlinear_rl_bridge.md) 的固定惩罚、原模延拓、小图值和长支边界仍保持原身份。C341 不从锚模单独推出真残差正则性；其 [C322 选根检验](research/topics/common_structure/compensated_anchor_convergence.md#ca-attacks) 在原两粒子物理范数下给小根及不变锥，保留存在性和全选量词的区别。

在常数二次弱单调子类，[C329 二次移位 Fitzpatrick 面](CLAIMS.md#c329)：图截面
\(\mathfrak M_F^{2\beta}|_{\Gamma_D}=0\) 精确等价于完整图块的 \(\beta\)-弱单调，
零锚截面在完整近端覆盖下给真残差正则；同一近端弦在锚输运
\(\|y-p\|\le Ld(y,S)\) 和 \(\lambda>2\beta L^2K^2\) 下给输入版 \(A+B\)、
有限长度和点收敛。其 \(F=B(y)T(Cy)\) 子类传递完整零集、真残差并保留
\(CB(y)\) 的定向功；一般 \(B\) 只有上下界时不能自动传递原空间单调性或位移。
[C331](CLAIMS.md#c331) 取同一零锚间隙的平方根，精确连接
\(d^2\lesssim r_F\) 的 \(q=2\) 正则截面。[C332](CLAIMS.md#c332) 记录
\(\beta=0\) 的 firm Fejér 边界：任意闭非孤立零集的完整单调 PPA 轨道点收敛，
步长平方可和。[C330](CLAIMS.md#c330) 在 \(C^{1,1}\) 零流形、统一正 reach、
严格平方下降和图值帽下把临界 \(q=2,\alpha=1\) 推到点收敛；一般闭非孤立
零集仍缺统一切向投影估计，物理有限长度也未由该 reach 子类推出。有限图锚
输运反例和 C314 四周期说明，\(\lambda>2\beta K^2\) 或标量零截面单独不足。
这条下游分支的剩余义务是 value-weighted 曲率在一般闭 \(S\) 上的点收敛，以及一般
观察核的全根覆盖和方向传递；不能把现有窄桥升级为一般母结构。


## 原算子应用与统一条件的范围

[C322](research/canonical/ppa_native_alignment_and_transverse_test.md#native-alignment) 在标准 Cucker–Smale 原场证明固定步长全隐式 PPA 的全根有限长度，给出全初值保证的精确通信核积分边界。三粒子临界核严格排除旧标量兼容、同条件下的最紧实际残差球及 Luke–Tam 的参数门；相同初值的选根分歧也可在短程核上精确实现。机制是原位置输运与速度耗散的同一预算。[C323](research/canonical/ppa_native_alignment_and_transverse_test.md#native-transverse) 在光滑局部全部根上将 A/C320 化为横向 Minty 线性化的最小奇异值大于 1，并给出三层锐因子。它同时表明光滑层的 C320 没有独立于横向稳定性的更强动力学内容。

C341 现已完成投稿全部原非线性 RLEB 与独立极大单调基准的共同充分条件；C342 用同一原图的两个锐门和严格分离说明其增量。后续扩展仍须验证跨步相消、内生耗散或非光滑横向结构的实际转接，不能把当前已证两行外推成所有组合。实际应用是已发表的动力学模型及其全隐式离散分析，未认证实测工况或外部先行性。

## 普通 PPA 的 A/B 必要性

[C318](research/canonical/ppa_ab_necessary_bounds.md) 固定 (A) 统一距离收缩、(B) 输入距离步界。A 强制选中图值的线性误差界，完整输入窗内可提升为真残差界，整管的最优保证半径为 \(\kappa R\)。B 控制零点吸收和近零步长。合用两者时，完整三角近端使给定一般模的 \(\Theta_H\) 对每一条尾逐项饱和，Dini 成为该类统一有限长度的充要条件。个别轨道、单点零集及带单调性的子类有不同边界。输出相对步长界的锐判据与紧零集不收敛见同页。

## 证明实验：方向误差界与跨步相消

[C319](research/canonical/ppa_two_step_and_directional_residual.md#td-cancellation) 保留原近端更新，用统一的两步净位移势替代一阶位移范数求和，给出留域、点收敛及点误差尾。完整图可满足这一条件却有平方步长和发散。若 Dini 已固定，A+B 本身推出此两步势，因而严格结构比较须另用 C320。[C320](research/canonical/ppa_two_step_and_directional_residual.md#td-directional) 用中心对称凸的图值集合保留方向，保留最近零锚与真残差。它严格介于旧整窗兼容和 A+B，即使固定 Dini。两者的合取在新简单非 Dini 子类上依然能证点收敛。本方向条件与 Luke–Tam 前提不可比；寻找同时弱化两套定理的共同条件仍开放。

[C317-v2](research/canonical/ppa_two_step_and_directional_residual.md#td-common-contract) 给出同一旧单步结构下的三类轨道。实际法向超线性压缩可给有限长度，交替切向位移可只给点收敛，同向漂移可发散。后两例的步长、真残差和锚定反射范数一样。原窄 bump 的失效范围与可回收结论见 [F107](FAILED_ROUTES.md#f107)。下一步是从非三角的原算子结构导出两步位移的相消量，或找到同时接收 Luke–Tam 基线的方向误差界。该阶段未建立外部先行性。

## C320 定理稿与先行边界

[可读定理与文献定位](research/audit/C320_MANUSCRIPT_AND_PRIOR_ART_2026-11-18.md) 在同一窗口明确比较保留方向的条件、旧标量条件和 A+B。最近的公开先例是 Kruger 的图值侧一般残差和 Valkonen 的部分次正则。C321 既把本条件写成非径向误差界，又给出严格超出全纤维固定线性观察的证明。下一义务是从一个非反演构造的原问题验证支持方向，并与 Valkonen 等人的更广条件逐项比较。

## 普通 PPA 整窗假设的比较与 C277 去重

[C315](CLAIMS.md#c315) 在最近零锚 RL 与同一 Dini 基线下闭合了整个新正则性包。线性次正则性加条件性角度估计推出统一距离收缩及留域、有限长度。旧的真残差 EB 与整窗兼容同时推出这两个新前件，且保留原收缩因子和初始预算。完整 Hölder 反例以两个法向分支分别控制 RL 模与最坏残差，证明反向失败。有限长度来自 C09 的原 Dini 机制；C10 排除直接去掉这一机制。下一义务是为固定核 GPPA 确定同一物理零锚下可验证的角度条件，或独立建立真正的 KL 耗散来取代 Dini。任意模的裸 GMSR 比较见 [F105](FAILED_ROUTES.md#f105)。 [与 C277 和 Luke–Tam 的比较](research/canonical/rleb_residual_filtered_angle.md#rfa-comparison) 说明，C315 区分了旧论文的整窗假设，但证明及严格例均可由已有联合证书处理，因此只作为具体证书保留。

## 2026-11-17 PPA 三方向启动结果

本轮恢复并核对了普通 PPA/GPPA 主链、G1–G4、C02-v3/C09 的真残差与 Dini 条件，以及 2026-11-12 投稿源。新增 [C309](CLAIMS.md#c309)：在允许转移上把固定 \(\kappa\) 替换为一般非减 \(\Phi\)，其正确有限长度门是 \(\sum_j B(\Phi^{\circ j}(t))<\infty\)，而不是单独的 \(\Phi^{\circ j}(t)\to0\)。新增 [C311](CLAIMS.md#c311)：按 Li–Mordukhovich–Zhu arXiv v1 Theorem 5.1 逐步重构 exact subgradient PPA 的 KL 有限长度证明；它去掉传统 metric subregularity 的一个证明接口，但保留 KL、下降、相对误差和 Lyapunov 结构。三席独立复核见 [RL–KL 目标二审查](research/audit/RL_KL_THREE_AGENT_REVIEW_2026-11-18.md)：exact subgradient PPA 与条件式 transfer corollary 已闭；[C314](CLAIMS.md#c314) 的 full-graph 四周期例子已否证 `RL alone => Lyapunov/H11`，普通 PPA 已有 C315 的整窗弱化，一般 GPPA 与 KL 代替 Dini 仍开放；新增 [C313](CLAIMS.md#c313) 作为已闭合但仍依赖线性 MSR 的非次梯度基准类。新增 [C310](CLAIMS.md#c310)：最大单调且满足线性 MSR 的 \(F(y)=\operatorname{sgn}(y)|y|^\alpha\)（\(0<\alpha<1\)）仍不满足目标三的输出相对步长界 (B)，所以“传统次单调性+MSR \(\Rightarrow\mathcal P\Rightarrow(A)+(B)\)”原链已 refuted；这只否定该旧推导，不否定当前严格弱化目标。本轮原任务见 [GPT Pro 任务书](research/audit/RESEARCH_TASK_PROMPT_2026-11-18.md)：在 RL 基础下，以由 A 强制的 LMSR 为固定条件，寻找新条件 \(\mathcal K\)，使整体正则性包 \(\mathrm{LMSR}+\mathcal K\) 严格弱于 GMSR，并在 RL 下推出 A+B 或 KL 望远镜替代。PTD/TC 仍是候选的可推广结构，需独立验证锚持久性、正扇区和选中图值 calmness。

本轮报告见 [PPA 下一阶段启动报告](research/audit/PPA_NEXT_STAGE_2026-11-17.md)，证明与反例见 [非线性 gauge/KL/耦合障碍正文](research/canonical/ppa_nonlinear_gauge_and_coupled_obstruction.md)。LMZ 正式版的 DOI、作者和 2026-04-07 在线元数据已核；正式 PDF 当前只能取得摘要/访问 HTML，公式级刊本差异未定，不能将 v1 定理编号自动归给刊本。

## 2026-11-15 新增候选队列

本轮独立探索与去重详见 [idea frontier index](research/audit/IDEA_FRONTIER_2026-11-15.md)。当前主队列是 [C307 准解析—有界变步 PPA sharp 分界](research/candidates/quasianalytic_variable_step_schedule.md)：正向变步下降/相对误差已由独立复核确认，非准解析侧的 schedule-specific 两步周期 Whitney/Beurling 构造与统一 Hessian margin仍未闭。第二主线是 C308 周期 SPD 变度量 PPA 的 Floquet 临界中心流形；已有精确六周期根式例和非零三阶系数，但一般周期 cocycle 定理、finite-order/flat remainder 条件及与 C284 的增量边界仍需验证。多值 GPPA 指数—值域桥、Gibbs JSR 等价、网络 Perron 三分界、Bernstein completion 和 \(L^p\) Jung 影子已在该索引中记录为淘汰或重复，不应再次无意识重开。

独立量词审查见 [C303 transient review](research/audit/C303_TRANSIENT_QUANTIFIER_REVIEW_2026-11-15.md)。双侧 lower-angle 与同一首个 drop 阈值的瞬态修补已写入 `c303_transient_angular_error.md`；[HJ cutoff 构造门](research/c303_hj_cutoff_construction.md)和[共同停止域合并](research/c303_common_stopping_domain.md)给出 source-conditional 的紧连通外环支撑与最小指标首接触框架，但共同停止域、HJ 源约定与常数统一仍未闭合。[近临界 schedule 候选](research/c303_sharp_schedule_bootstrap.md)把条件性充分门推进到 \(1/2<\alpha<1\)，并记录 \(\alpha=1/2\) 在现有 \(O(h_k)\) 首接触余项下的对数障碍；新增 [W→共同停止域接口审查](research/audit/C303_W_SCHEDULE_COMMON_DOMAIN_REVIEW_2026-11-15.md) 和独立比率复核，仍依赖同一双侧角度、统一有限前缀时间界与 source gates。

**本轮研究前沿与淘汰记录（2026-11-15）。** [C303](CLAIMS.md#c303) 将 HJ Remark 3 留下的二阶阻尼系统相空间开集问题写成严格的首次离开 bootstrap；三席已独立重构动力学并未发现新的致命缺口，[HJ 管估计引理](research/topics/path_dynamics/hj_tube_estimates_v1.md)补出局部常数。当前仍须逐字核 cutoff/F 的原始身份、完成外部优先性审计（见 [C303 priority audit](research/audit/C303_PRIORITY_AUDIT_2026-11-15.md)）并闭合变量步惯性 PPA 桥的统一 \(\tau\)-余项与初始开集量词；[全局导数/coverage 引理](research/c303_global_bounds.md)在 source-conditional 的全局 C∞ cutoff 延拓下已单独闭合小步长全域 resolvent 门，[normal-error 递推](research/c303_normal_error_recursion.md)和 [公共尾管审计](research/c303_tau_common_tail_v5.md)已把统一递推、首接触与 \alpha>2/3 schedule 写成条件性引理；[exact endpoint identity](research/c303_exact_endpoint_barrier.md)进一步把 CS5/TE2 改写为 EP1–EP8，但平面 face 反例保留 (q_k) 项义务；outer-strip 已有 cutoff-free 条件门，有限前缀共同开集已有条件性构造（research/c303_finite_prefix_margin.md），并已独立核查固定 \(1/2<\alpha<1\) 下的 \(T_{\rm tr}\le T_*\) 扩展（research/audit/C303_FINITE_PREFIX_W_EXTENSION_REVIEW_2026-11-15.md），transient normal error 的可和角度尾见 research/c303_transient_angular_error.md，首接触几何常数与 HJ 源身份仍须逐项核对，因此裁决仍为继续验证。[C304](CLAIMS.md#c304) 记录 C270 纯 Gram GPPA 近端的候选精确 \(3/7\) 两点 Hölder 指数；共线 \(t^7\) sharpness 已闭，横向 rank-stratum 上界未闭。[C305](CLAIMS.md#c305) 给 C287 固定 radial-twist 子类的单调反绕行门；它是结构障碍，不是一般单调 PPA 定理。新增 [C306](CLAIMS.md#c306) 的 FNE 管状固定流形候选已由三席独立审查淘汰：FNE 固定点不等式直接给有限长度，曲流形版本还触发短弦/零第二基本形式障碍；其可回收 scope lemma 与重启条件记录于 [F102](FAILED_ROUTES.md#f102)。因此 C303–C305 仍不得升级为主要贡献，直到各自关键义务关闭。

**当前发表主链（2026-10-14）。** [RLEB–PPA 主稿](发表成果整理/RLEB/README.md) 按作者决定改为一般模普通 PPA 主定理，并直接证明；幂次显式推论保留 C02-v3。[C249/C250](research/canonical/physical_rleb_gppa.md#prg-object) 的固定核物理理论在主文中作为推广推论，保留闭物理 S、同一物理最近锚、完整 r_F 和实际相邻物理提升，允许受控非单射核；与 C208–C210 核 chart 的 Z/r_A 对象分开。规范 Claim 身份保持，新稿不宣称整体包含源 T2 或全部旧非几何分支。C251 提供自然 Bregman 模型，C252/C253/C254使后两节有独立可用结论；Euler 直接承接普通 PPA 与已核 SPD 共轭。中文源码现已按[论文大纲](发表成果整理/论文写作大纲_逐节展开_2026-10-12.md)成文，含独立定理1/2/3、三类单调性比较、连续回缩与指数几何及技术附录；正文和附录共享源码。下一门仍为应用认证、一般核物理指数桥与精确发表先行性。

本页只记录**现在**可执行的研究前沿与阻塞。精确陈述和状态见 [Claim 总账](CLAIMS.md)，公式及证明见各主题正文，合取边见 [逻辑契约](research/LOGIC_CONTRACTS.md) 和 [超边图](research/HYPERGRAPH.md)。来源谱系和语义覆盖任务在 [审计区](research/audit/SEMANTIC_INVENTORY_PLAN.md)；不要求先阅读 `history/sources/` 才能理解已重写的命题。若某条仍标 `source-report` 或 `candidate`，不得把来源目录当作缺失的规范证明自动补齐。

<a id="active-frontier"></a>
## 活跃前沿与完成门

**共同结构的首要义务。** 找同一个 \(M\)，在有独立含义的两种条件下分别恢复单调性和正则性，并用这条联系推出原 PPA 收敛。原锚点 RL 加误差界的重新组织及精确幅度匹配已按 F120 排除。[现行完成标准](research/topics/common_structure/GPT_PRO_M_RESEARCH_PROMPT.md)

**准解析分界已闭。** [C302](research/canonical/quasianalytic_proximal_dichotomy.md)把 C297–C299 精确实现提升到所有强对数凸非准解析总权重的 Beurling 类。余下动力学门是共同开初值域、任意有界步长与耗散惯性系统。权重类边界和外部优先也独立保留。

**最小位移的精确和固定集合结果。** [C300–C301](research/canonical/holder_minimal_displacement.md#hmd-c0)给标准 c0 精确位移并闭固定 Hilbert 凸集与任意 Banach 单位球的线性阶。下一门是 Hilbert 归一化首项系数与一般固定 Banach 凸集的独立小像构造。[F101](FAILED_ROUTES.md#f101)记 Bessaga 印刷膜障碍。

**精确非收敛动力学。** [C297–C299](research/canonical/exact_proximal_limit_sets.md)关闭欧氏精确 PPA 与标准梯度下降的同维聚点集刻画及严格 Hölder 预算。当前主问题是将精确反向弦、保最小集和尾拼接提升到近解析非准解析类，及预设额外误差界时还有哪些拓扑约束。Fokin 既有连续时间刻画不算本轮新增。

**全局 RL 的外部联系。** [C290–C292](research/canonical/quadratic_cross_approximation.md)已闭跨点平方误差的充要方差判据、每个固定维数的同底点最优双向因子和全查询有限预算的复杂性。[C293–C294](research/canonical/holder_minimal_displacement.md)另闭无限维最小位移的线性阶，剩余门为首项系数和 Kirk 1998 全文；[C295–C296](research/canonical/gradient_holder_budget.md)闭三维光滑梯度的严格直径预算，拓扑本身不迫使下确界增量。后续核端点分类与固定动力学条件的预算。[实际交接与独立裁决](research/audit/ORIGINAL_DISCOVERY_CHECKPOINT.md)给目前外部先行与研究标准。固定维数同时误差因子已完成，conditioning 锐性仍开放。

[C288](research/canonical/rleb_nearest_anchor_geometry.md)已闭仿射及紧光滑目标的类级锐门。高参数临界已由完整连续单值近端和紧正维光滑目标实现。剩余问题为原 F 单值、严格曲率以及固定窗最优因子。

[紧零簇的非 Dini 绕行与多项式有界可定义有限长度](research/canonical/rleb_dini_geometry.md)（C287-v1）已完成证明与边界；本轮 C287-v2 又闭合了同一给定非 Dini \(\omega\) 的局部同尺度全对 RL 上界，并明确用较小内部模 \(\widehat\omega\) 承担 RLEB 兼容，避免把两种模偷换。下一步不再重复同模差分：应核更自然的单调/次微分或原生驻点近端模型、全局尺度延拓，以及是否能让同一模同时承担半和兼容。

[固定核 GPPA 的物理局部指数与原值域条件桥](research/canonical/gppa_physical_local_index.md)（C286-v1）已完成证明与边界。下一步核完整 usc acyclic 多值 GPPA 的相应指数，以及可独立验证核差边界门的非平凡原生模型。

**最近零锚线性 PPA。** [C285-v1](research/canonical/rleb_sharp_linear_frontier.md#rsl-threshold)已闭同一真残差窗下的精确一步因子及全部允许选择局部收敛的分段锐门。高参数 \(\lambda/K>2\) 的闭图二周期依赖非孤立零集，旋转支仅在低参数门达等。[F96](FAILED_ROUTES.md#f96)记录英文稿的外推失效。下一步核同对象的先行性及高参数连续单值／结构化子类的临界构造。

**联合原图与有限状态。** [C277–C284](research/topics/unified_ppa/README.md)已关闭有限原生状态后端、raw LMI/非线性全根子类、非交换矩阵/混合 Hilbert 核同预算完成、曲管 reach 半阶门与固定/移动投影物理误差。C278证明独立一步尾包络与精确仅距离状态都有严格信息障碍；C281否定一般良好预算极大性自动覆盖；C284否定强单调＋一致 SPD 谱界＋精确步自动允许任意变化核。不要将这些已反驳宽版本继续交接。下一门按[三个精确提示词](发表成果整理/本轮重构/6pro_统一次单调PPA_研究交接.md)：保零端点的有限原生状态自动生成/完备性、自然全域曲零原图的全部远根准入、带跨步结构的非线性非单射核物理停止。覆盖、真残差评价窗、零吸收与物理长度仍分项；本轮未改主稿，不认证自然应用优势或公开先行性。

**当前首创性查证**：[四路接续裁决](research/novelty/2026_10_09/PRIORITY_FOLLOWUP.md)已核双方具体先行：GPPA核ASM→经典强单调PPA、六月v1持续误差骨架；NFB的2021记忆/2024松弛更新及2023锚几何。新增[C221](CLAIMS.md#c221)从前验标量尾给Caristi势并判完整SF的直接C¹/KL扇区，[C222](CLAIMS.md#c222)独立恢复精确预算的全域单值Lip实现。LM2012耗散+距离率已导出q>1/2有限长度；实际非calm不能排所有旧目标框架。固定核扩展与[C219](CLAIMS.md#c219)共振判据保留；精确编译/锐配对/离散共振的公开优先尚未认证。下一步按[当前义务](research/novelty/2026_10_09/PRIORITY_FOLLOWUP.md#pf-obligations)核真正剩余原文与定理，不重复宽泛首创标签。

| 方向 | 已可直接调用的规范内容 | 精确未闭义务 / 完成门 |
| --- | --- | --- |
| **全局完成的拓扑代价与切向输运新前沿** | [C231指数守恒](research/canonical/topological_completion_balance.md#tcb-balance)：完整光滑管吸引指数χ(M)，全尺度次线性总指数1，缺额强迫新增零点；完整球面族补偿例、真EB和代码已独立核。另有[C232有向面积候选](research/canonical/tangential_area_seed.md#ta-area)，从绝对长度转向二阶切向漂移 | [C233–C237](research/canonical/sharp_completion_cost.md)的Euler充分性、逐分量锐代价与单点原预算基准已闭；C236/C237现有独立接收。[C238–C240](research/canonical/completion_budget_gate.md)另闭严格插值内球、RP²单矩阵协变模板障碍及给定预算保零的健壮有限网证书等价。[C245预算桥](research/canonical/lipschitz_obstruction_budget.md#lob-object)把方向与幅度变成预算；本轮[C264/C265](research/canonical/rp2_explicit_completion.md)直接实现RP²方向场和全域保零完成，认证上界3025/32，且精确原预算L0=(sqrt2+63/256)/sqrt(sqrt2−1/4)。有限闭覆盖的欧氏拼接可取G_W1；无需先剖分整个五维外域。**当前主门**：固定C234的整个RP²管、ρ1/8、γ1/2，先证任意ε>0的L0+ε证书（L*=L0）或同数据严格gap，再分别攻L0达到。真实覆盖、全C0预算和可靠求值属于证书前提；普通有限点避零搜索已排除。结构支线只保留SO3有向向量/双矩阵候选，不能顺手要求全域吸引；一般ENR延后。[争论与转向门](research/audit/COMPLETION_BUDGET_REVIEW_2026_10_11.md#cbr-route)。面积线仍须先独立接收Abel分类与原生交换子/余项。 |
| **稀疏恢复的锐自动结构与完整动力学** | [C224–C226](research/topics/sparse_recovery/automatic_regularity.md)：自动active-PD的锐3/2阈值、[C225-v2](research/topics/sparse_recovery/automatic_regularity.md#sr-sharpness-all-p)全部有限p>3/2退化严格极小族与显式完整J/变步线性窗口；[C228](research/topics/sparse_recovery/automatic_regularity.md#sr-wide-ranges)分开strict comp的1<p<2与support独立的全部p>1；[C227](research/topics/sparse_recovery/sharp_instance_dynamics.md)闭合指定p=7/4的锐1/3真EB、完整prox留域、真实非轴慢尾及精确常数；[C229](research/topics/sparse_recovery/sextic_boundary.md)给上侧六阶例锐1/5，[C230](research/topics/sparse_recovery/sharp_instance_dynamics.md#sd-kl)自足证指定例sharp KL3/4与经典阶界 | 数学证明与独立接收已闭，见[集中论文](research/manuscripts/sparse_regularity/sharp_sparse_regularity.tex)。模型/support先行已明确；[更新优先裁决](research/audit/SPARSE_PRIORITY_AUDIT_2026_10_09.md#renewed-priority-check)核2026分式全文的一阶等价/条件KL并排除同名残差模型，未发现已读范围内精确阈值先例；Wang–Zhang2017主体、Huo等2023全文及相关Zhao2018主体仍缺，**首次发表未认证**。取得合法全文后逐定理核等价表述与引用原文；不以Git时间戳或搜索失败授予优先，不将局部结果扩大成全初始化或上侧统一指数。 |
| **公开问题：随机律误差界必要性** | [Q-PUB-RFI-v1 选题卡](research/topics/random_markov/public_necessity_target.md#pnt-exact)：C14 紧性一般 gauge、C144 一步不变而到 I 的 EB 失败、C143 几何律收敛而无正幂/固定公式兼容 gauge；源条件与非 paracontraction 见证已接合 | [C223 三点块与二状态刷新](research/topics/random_markov/fixed_point_free_no_power.md#fpf-theorem) 已关闭无共同固定点、原 Ψ exact-zero、全部初律相对几何率仍不推出任何局部正幂 EB 的精确版本；同一锚点全部 q/K/a 量词成立。作者段落完整解释与发表先行仍独立待核；A/B/C 是本库解释，不将此结果提升为全部必要性问题已解。详见[下一步](research/topics/random_markov/public_necessity_target.md#pnt-next)。 |
| **总体规模比较** | [D01–D04](research/foundations.md)、[固定紧 T-only 观测的证明](research/canonical/compact_t_observation.md#ct-proper)、[σ-紧 Baire 诊断](research/canonical/sigma_compact_baire.md#sc-proof)、[紧源塔、纤维、后继选择及等距 C131–C134](research/operator_space.md#os-tower-proof)、[紧预算步长谱条件引理 C135](research/operator_space.md#os-spectrum-proof)；[C166–C168/C172工具](research/canonical/operator_profile_tools.md)和[八项实际构造前沿](research/canonical/operator_space_construction_frontier.md)；局部观测丢完整图、proper 不保纲 | 冻结自然、参数中立的完整原算子母空间 \(\mathfrak X\)，计数对象 \(F\) 或 \((F,\lambda)\)、RLEB/LT/极大单调的同域成员谓词与非退化大小不变量 \(\mathfrak I\)；在此同一空间证明或反驳总体比较。C128 只在**已经构造同一空间的紧覆盖**后测试 Baire 性；C135 尚须分别核 LT/direct/energy 预算关系的乘积闭性与证书穷尽。C131–C135 不给非平凡选择丰富性、保纲或原关系的域外纤维。[C142](research/operator_space.md#os-compact-barrier) 已证明紧源新图在非零 Hilbert 空间不可能极大单调，故它不能充当极大单调子类成员；全由紧图构成的母空间会使该子类为空，但更大的共同母空间可以同时容纳两类图。延拓时须重核全部纤维。当前**没有**总体定理。[C186](research/canonical/relative_holder_thinness.md#rht-object)补矩形一步Hölder回缩自身第一纲并保持同一尾；原生RLEB认证等价仍独立未闭。[C179/C180](research/canonical/attouch_wets_fixed_input_thinness.md#aw-boundary)现补有限维AW固定输入与一致映射Hölder的受限薄性；不能下传到任意算法/共同尾子层。原动态/轨道理想/孔隙报告仍缺原空间/原证明，不升级为本库结果。[C177/C178](research/canonical/topological_repair_obstructions.md)只补明确商拓扑及闭性修补障碍：非Hausdorff不自动排除Baire。 |
| **局部 RLEB–PPA 与当前论文** | [C02-v3真残差定理](research/canonical/true_residual_selection_rleb.md#trs-theorem)身份不变；[C242三角完整近端例](research/canonical/triangular_rleb.md#tri-object)给短证书、锐指数与全部显式轨道；[C243/C244正定核与Euler接口](research/canonical/rleb_kernel_topology_interfaces.md)逐对象转移。[当前论文](发表成果整理/RLEB/README.md)先给距离—长度接口，主稿改用三角例、固定SPD、Euler后果和精简理论比较；C241 Hamilton及Schur保留在独立补充稿 | 主稿数学链独立接受、三类Skill冷调用、编译与视觉检查分别登记；外部新颖性、期刊格式及其他自然优化例仍另核。一般非线性/退化GPPA须C208–C210物理提升，不能从SPD或影子收敛自动取得全部点/长度结论。最近零锚、真残差窗、整窗兼容、留域与完整纤维不能相互替代；总体规模比较仍开放。 |
| **固定核一般模GPPA及首创性** | [C208–C220](research/canonical/generalized_ppa_modulus.md)保留固定核扩展、物理桥、改写边界及共振；[C221](research/canonical/gppa_tail_lyapunov_bridge.md)给先验势/全SF直接C¹分界；[C222](research/canonical/sharp_holder_lipschitz_realization.md)给Hilbert紧K精确预算Lip实现；[四路先行复核](research/novelty/2026_10_09/PRIORITY_FOLLOWUP.md) | 经典核收缩、一般gauge、q>1/2长度、持续误差与宽泛固定集存在不作主首创。完整RL/union-EB编译、物理政策、锐配对/精确预算/共振的发表优先继续核；Wang、OPT2023及RV刊本等全文门保留。C217保真族和全类最佳误差管未闭。C222只给充分实现，不授予无限维纤维必要性。 |
| **全局结构与有限纤维** | [同常数扩张](research/canonical/holder_extension.md)、[C03 完整全局影子](research/canonical/global_shadow.md#gsh-object)、[C04 完整双向纤维分类](research/canonical/finite_fiber_classification.md#ff-object)、[C18 全局及固定窗覆盖](research/canonical/full_fiber_coverage.md#fc-object)、[C19/C20-v2 有限 QP](research/canonical/finite_data_proxy.md#fd-object) | 上述限定身份现均有完整独立规范证明并为 `derived-checked`。C03 不需图极大/有限维，C04 必要性及 C18 全纤维非空须有限维；[C183/C184](research/canonical/infinite_fiber_boundary.md)现给单点零集空纤维反例，以及额外非扩张的任意Hilbert弱紧补救；Brouwer 是明确基础接口，不宣称原 degree 数值已核。尚需对应用对象认证实际完整纤维覆盖、网的取得与数值误差；固定维数同底点影子最优因子由 C291 关闭；最优 Kδ 与其他维数复杂度问题仍开放。C20-v1 的局部越尺度已被 [F36](FAILED_ROUTES.md#f36) 反驳；v2 须全部样本对独立兼容，并且每个未知图点与所选覆盖样本的比较对在 RL 尺度内，完整纤维逐点被同一图覆盖。e_N 只认证该次 QP 输出；反演另需独立 e_x，或由固定点残差生成它。 |
| **局部值域** | [C70 样本包络/整窗余量](research/canonical/finite_sample_collar.md) 与 [C05-v2 条件拓扑证明](research/canonical/local_range_without_supercriticality.md)；[一手引文适用门](research/LITERATURE.md#lit-grn-2002) 已核 | 给一个目标原生模型逐输出认证**同一个**指定 \(T\) 的近端包含、两项整窗估计、非空紧 usc/acyclic 值、同一 collar 与上同调门。有限样本不认证这些全称条件。PDF 原稿 C05-v1 的 \(q\gamma>1\) 候选身份不被只需 \(q>0\) 的 v2 悄悄替换。 |
| **锥、Markov 与随机近端旁支** | [锥/Markov 对象与条件](research/cone_markov.md)、[二进制/Gaussian 条件刷新 C129/C130](research/topics/random_markov/conditional_refresh.md)、[有限状态顶点证书](research/topics/random_markov/finite_state_certificate.md)及[C169–C171完整补全](research/topics/random_markov/finite_state_completion.md)、[C126/C127 矩与回耦](research/topics/random_markov/moment_recoupling.md)、[随机近端](research/canonical/random_proximal.md)、[C187–C190全局prox补全](research/canonical/global_proximal_selection.md#npr-objects)、[C143/C144 完整边界](research/topics/random_markov/compact_residual_boundaries.md#crb-object)、[C145 单 bit 最小非降模与精确律长度](research/topics/random_markov/one_bit_envelope.md#bit-object)、[C173–C175条件接口与三种边界](research/topics/random_markov/conditional_refresh_interfaces.md) | 锥 MSCQ 接 PPA 真残差需同一零集及锥残差桥；二进制 \(\mathsf W_\nu/\mathcal R\)、Gaussian \(W_{2,Q}/\mathcal R_Q\)、同步 \(\Psi\) 与真实 law-step 属不同对象。C129/C130 的条件证明已独立重构，不认证二者到一般原生同步 \(\Psi\) 的桥。原生回耦的**同一输入最优近极小对**、目标边缘和损失界尚未对一般多值算法认证。C145 的单 bit 条件能量、绝对尾与指定子空间谱身份不能移植为原 Ψ 的结论；锥 C13 的候选步骤与退化分支继续明示。外部先行性及未重写的旧推论独立待核。 |
| **来源语义覆盖** | [当前生成快照](research/audit/CURRENT_COVERAGE.md)由范围登记和实际去向总表生成；[GX053–065](research/audit/GX053_065_COVERAGE.md#gx-scope)、[SS1](research/audit/SS1_FULL_COVERAGE.md#ss1-full)、[最终foundations](research/audit/FOUNDATIONS_FINAL_COVERAGE.md#ff-scope)、[signed-Schur](research/audit/SIGNED_SCHUR_FULL_COVERAGE.md#ssg-full-scope)、[多步路径](research/audit/PATH_FULL_COVERAGE.md#path-full)、[复合札记](research/audit/COMPOSITE_FULL_COVERAGE.md#composite-full)及[F11路线](research/audit/OPERATOR_IDEAS_FULL_COVERAGE.md)、[有限状态](research/audit/FINITE_STATE_FULL_COVERAGE.md)、[条件修复](research/audit/CONDITIONAL_REPAIR_FULL_COVERAGE.md)、[NO-GO](research/audit/NO_GO_LEDGER_FULL_COVERAGE.md)以及[value audit](research/audit/VALUE_AUDIT_FULL_COVERAGE.md)、[obstruction audit](research/audit/UNIFORM_HOLDER_FULL_COVERAGE.md)、[允许转移核心链](research/audit/CORE_TRANSITIONS_FULL_COVERAGE.md)、[stage synthesis](research/audit/RELATIVE_HOLDER_COVERAGE_2026_10_07.md)以及[非乘积全局近端](research/audit/NONPRODUCT_FULL_COVERAGE_2026_10_07.md)、[支撑函数/法锥自然类](research/audit/NATURAL_CLASS_COVERAGE_2026_10_07.md)共十六个内容组已完整枚举；stage synthesis现含B2相对证明及全部剩余单元 | 251物理文件和178 ZIP成员仍是429出现位置、346字节组。其余330字节组尚未全部逐断言枚举；已登记内容的具体deferred、缺原证明/原生身份、外部版本和历史执行证据继续按单元处理。全库语义分母和逐项数学验收未完成，不能用记录数除以文件/字节组/图节点报清洗率。 |
| **局部图证书、多步及复合接口** | [C117–C119-v2](research/canonical/signed_schur_growth.md#ss-interface)给指定表示图的覆盖/排他/一般模及附加幂增长门；[C163/C164](research/canonical/path_atlas.md#pa-lift)重建完整块末点编码、有限进入与驻定条件；[C161/C162/C165](research/canonical/composite_subregularity.md#cs-transfer-lsc)补proper-lsc目标转移、实际二阶/Clarke区别和同局部零集替换 | signed-Schur源稿图包含范围的歧义、有限图册的实际链/全部纤维/定量预算仍未闭，来源v1不当作缺失规范v1。新定义的块关系不能认证历史M1原生方程。复合秩亏扩展及原生乘子验证需要新的同对象数学；已证距离转移不替代链式/coverage/留域。 |

## 条件链的使用顺序

1. **确定对象与残差。** 写完整图还是图块、\(S\subset F^{-1}(0)\) 还是完整零集、输入对距还是输入球、\(r_F\) 还是选中步或概率耦合。跨主题字母按 [符号契约](research/NOTATION_CONTRACT.md) 重新绑定。
2. **在同一窗口合取前提。** 例如从全对 RL 到 PPA 必须另证 coverage、零锚、实际输出真 EB、兼容与留域；从 Markov 收缩到原同步 \(\Psi\) 的线性 EB，须另证近极小 OT 对上的回耦损失。[条件契约](research/LOGIC_CONTRACTS.md) 不容许把不同对象的证书拼接。
3. **按证据层调用。** `derived-checked` 只在正文注明的推导和审查范围可继续使用；`candidate` 与 `source-report` 是待审入口，不是规范层已闭证明。单个 fatal objection 阻止升级。[失败路线](FAILED_ROUTES.md) 给明确反例和重启门。

已修正的版本边界：C49-v1 的负指数包络可把 gauge 求值推出定义域，C50-v1 的固定小步不足以强制渐近系数；改用 [C49-v2/C50-v2](research/canonical/nonisolated_alignment.md) 的正指数与趋零步长门。固定目标随机近端的 C62-v1 只核有限纤维却断言全部纤维身份，[F37](FAILED_ROUTES.md#f37) 已反驳；[C62-v2](CLAIMS.md#c62-v2) 保留吸收主定理并对附带纤维等式加完整量词。C12 的反例边现在只指向 v0，不能用于否定给定度量完备的 v1。

<a id="next-actions"></a>
## 下一轮具体行动

先完成 [DD1–DD2 全量验收清单](research/audit/DD2_ACCEPTANCE_CHECKLIST.md)的第一项未勾任务，按单项提交和推送规则顺次推进。下列专题在清单最终签收后接续。

**共同结构的下一次接续。** 先读[现行任务](research/topics/common_structure/GPT_PRO_M_RESEARCH_PROMPT.md)和 [F120](FAILED_ROUTES.md#f120)。先找几何关系，再做既有收敛定理的逐条导入。导入原 RLEB 时保留一般非线性反射模、完整纤维真残差和原步。

**既有次单调路线的比较。** [六路研究与独立反审](research/novelty/2026_10_14_submonotonicity/README.md)核实：LT二次点对类与Otero–Iusem2010作者稿精确换参，不等于其局部/收敛定理重复；非tied、矩阵、逆耗散与原函数结构有独立价值。同F/同lambda的diag例与GU3诊断证明，任意合法标量反射/EB压缩仍可丢方向关联，仅升为双范数D也未必修复。C249/C250本已零锚允许多值，不是全对LT的简单非线性别名。新GU1/GU3为报告级candidate。[综合报告](发表成果整理/本轮重构/不同次单调与一般模路线_比较研究_2026-10-14.md)与[复算](research/code/submonotonicity_routes/README.md)记录这个比较专题的具体结果。

**非精确 PPA 的精度设计已闭，强应用优势未闭。** [C275](research/topics/inexact_ppa/real_graph_stopping.md#igs-theorem)给不用未知零集距离的真实图停止余量、精确种子覆盖和所有接受输出的有限物理长度；[C276](research/topics/inexact_ppa/sharp_precision_frontier.md#isp-frontier)给临界 Hölder 完整关系的锐有限帽/幂次/系数三分界及合法发散政策，零吸收门和收敛门分开。[团队反审](research/audit/INEXACT_PPA_REVIEW_2026_10_13.md)通过两项内部数学身份；充分证明很短、诊断例有直接动态与 Hölder 共轭，自然循环博弈又被旧逆亚单调恢复，不能算重大新原理或困难自然应用独占。下一门是实际内层算法和复杂度、近似图成员误差、自然认证成本优势，以及 WLN 全文/精确公开优先。较广非单射 GPPA 与 HPE/分裂只为候选，不默认迁移。本轮不改主稿/摘要；[成果与严格评判](发表成果整理/本轮重构/非精确PPA迁移_成果与独立评判_2026-10-13.md)。

**结构性验证有效，新颖性权重已复核下调。** [C272](research/canonical/normal_growth_flat_kernel.md#ngf-object)全域原始条件到完整驻点共同证书仍成立，但[全C1共同KL能量/整个SPD普通PPA桥](research/canonical/normal_growth_flat_kernel.md#ngf-classical-full)已核，有限长度与该子类m上阶不能另算新机制。[C273](research/canonical/native_gram_structural.md#native-gram-object)非零原生Gram的完整证书/锐点态2/3仍成立；[完整普通对偶PPA和投影](research/canonical/native_gram_structural.md#native-gram-dual-ppa)恢复全λ全初值物理长度，最明确的待认证贡献仅是同模型锐复合几何及uniform证书边界。[C274](research/canonical/mixed_power_kernel_structural.md#mixed-power-reduction)全类BBC点收敛、部分对偶消元/投影及整个SPD子类旧增长q−1上阶已核；长度/谱系数为定量扩展。三项v1数学状态保持，精确公开优先仍未穷尽。[发展报告](发表成果整理/本轮重构/理论发展与真实新颖性核查_2026-10-13.md)、[一手接口](research/LITERATURE.md#lit-novelty-development)、[接收](research/audit/NOVELTY_DEVELOPMENT_REVIEW_2026_10_13.md)与[反算](research/code/novelty_development/README.md)保存证据。下一门是一般观测秩/混合核首项到锐物理指数的可迁移定理，或自然非凸模型的原始局部完整排远入口；两者尚未证明。不能凭三项补强升级期刊或强独占优势；主稿/摘要/编号未改。

**最新简化候选。** [C271](research/canonical/affine_crosstalk_rleb.md#acr-object)将任务简化为直线调节/未知跨轴gain，完整纤维、原真inf、同窗R10⁻⁴、模式/连续律coverage和sharp常数成立，保留解点noncalm与政策依赖终点。但原机械能独立给所有初值/全部policy全域finite length，仍不能强推荐；它只是正交反馈仿射特例，可用作短设计基准。固定SPD的完整zero3和真实漂移再度说明换度量不可默认。负参数free/normal二周期将Γ≤0真实全域失败和zero吸收失败分开，不判每positiveΓ充分。继续按任务新增结论筛选，勿把该简化模型包装成第二种新机制。

**当前应用选例。** [最新结构筛选](发表成果整理/应用优势筛选_结构边界.md)仍未找到同时满足现成任务、比原例短、完整非Lip与已认证强优势的主例。当前可采用设计应用仍为[C260-v2](research/canonical/orthogonal_feedback_rleb.md#ofr-large-window)：未知有界反Hermitian梯度混合、任意切换全部隐式根、R10⁻⁴共同真inf/同锚证书及指定模式coverage；[C261-v3](research/canonical/smooth_kl_full_relation_obstruction.md#sko-nonsmooth)只排共同可定义/强链式locLip的H1/H2。[C263](research/canonical/orthogonal_feedback_critical_gate.md#ofc-threshold)远门不变。现成设备/参数预算/公开优先及主证明更短未认证，主稿不替换。C241解点noncalm/尾界和C246机制作用保留。

本轮[C266-v1/v2](research/canonical/generic_power_kl_bridge.md#gpk-contract)把C262人工KL桥推广到任意闭S及正确物理转接的qγ≥1完整幂几何；禁止整个ABS排除，但它是新几何后的后验桥，不证明旧论文已先验处理任务。[C267](research/canonical/optimization_proximal_limits.md#opl-argmin)普遍阻断普通global-min prox的解点noncalm搜索；[C268](research/canonical/optimization_proximal_limits.md#opl-fenchel)自然非单射核逃出却一步完成，只作G3纤维修正结构例。[C269](research/canonical/vector_fenchel_classical.md#vfc-contraction)对非平凡向量候选给全λ/全root短经典正面，强推荐淘汰。[C270](research/canonical/gram_regression_gppa.md#grg-object)可作自然耦合Gram优化定量例：完整物理窗、显式未观测列极限、锐两点1/3读出；指定强凸核合同失败，但全域经典及原f-ABS正面并列，fixed-zero仍calm。一步prox最佳指数仅已证[1/3,3/7]，3/7上界开放。

**下一应用门**：先固定真实任务、原算法与要新增的结论，再核旧定理的全部合同及同算法经典正面。停止普通global-min解点noncalm、非势/向量/退化镜像即优势和整个KL排除的无效诉求。非zero数据原生Gram的完整证书/解点指数已由C273关闭；C270本身的精确一步两点3/7上界仍开放。可继续攻局部原始条件的完整排远门、真实不确定政策的认证成本与上述精确锐几何先行性，不提前升级强独占优势。任意变化核须重新定义coverage、Fix、完整零纤维和physicaltrueEB，不从固定核结果自动获得。

同一候选的[C257参数族](research/canonical/amplitude_circle_damping_threshold.md#damp-tuple)已闭每个Γ>0的完全显式共同半径/真残差/最近锚/整窗/预算、锐最坏距离1/(1+Γ)及任意κ∈(1/(1+Γ),1)证书；Γ≤0必要门由精确圆零输入的额外完整输出给出，正Γ仍有中心零纤维和全局二周期。Γ↓0的充分半径O(Γ²)与中心出现上界O(Γ)间隙尚未优化，是当前参数前沿；不再把真实阻尼门列为未闭，也不把最大有限窗或全域盆域列为已闭。 接续C259已给每个正Γ的经典局部能量路径，参数数学与显式半径价值保留，不再承担全经典不可解叙事。

**完成预算主线的下一动作。** 固定[C264/C265](research/canonical/rp2_explicit_completion.md#rec-frontier)的原RP²整管，现有实际完成及精确原标尺1.5351441898897367≤L*≤94.53125。先审计幅度加权位移D=ae的全对Hölder差商与同预算相容性，再调collar宽度、旋转权重或幅度，并接[C240](research/canonical/completion_budget_gate.md#cbg-certificate)的可靠覆盖证书。方向单独8pi的短collar成本不是Hölder gap；大的已认证上界不能决定L*=L0。下确界、严格gap与端点达到继续分开。一般有限剖分C258保留，不再当本RP²显式构造的必要前置门；单矩阵共轭模板和普通有限forced-zero仍停止。

**外部收敛比较的当前完成门。** [8月GPPA/NFB比较](research/comparisons/2026_08_gppa_nfb/COMPARISON.md#verdict-table)已复核固定v1：C199/C202是真实非单调重合，物理几何尾自动有限长。C204把C200完整标量双支障碍加强到任意无正则性配对单调核；但C205–C207又构造保零集子关系，分别将cap、C141小尾和a>1对数尾的原物理轨道导入GPPA。**完整图表示不涵盖不等于收敛不能借外文证明**；cap/超线性T2物理率需显式不变量桥，log T1物理有限长需额外可和尾桥。C201任意同空间NFB拆分及C203指定标准full-graph lift的必要二次锚仍成立。C197只限制无物理桥的核率推断。本轮[C208–C214](research/canonical/generalized_ppa_modulus.md)已完成固定核完整 GPPA 的一般 RL+真EB统一定理及源 T2 核包含；仍未解决一般C191/C192全部核/子关系分类、任意其它保真lift、精确尾和选择锐模先行性、Spingarn等其它框架。附件是全尺度次线性结构稿，上述无界零片例不在其类中；Ciosmak/Levy–Rice/Ajiev等结构线逐定理先行性另核。10/06 KKT稿仍为凸复合真EB候选接口，总体规模、秩亏和来源覆盖未关闭。

**已接入的外部工具与边界。** [C181/C182](research/canonical/l1_markov_extension.md)已重构332实数平稳链主证明并核Mendel–Naor扩张门：可直接使用任意度量源γ≤1/2的ℓ¹/概率值域扩张及新预算的ℓ¹满输入完成；Hilbert源允许γ≤1。常数放大，完成后零集/真残差另认证。[C183/C184](research/canonical/infinite_fiber_boundary.md)进一步明确：满Minty输入加单点零集仍不能推广有限维满正反纤维；额外非扩张在任意Hilbert恢复非空闭凸弱紧，范数紧仍失败。外部328的一般反身Banach证明没有调用，098/329/327/324仍候选；复数/Lean/全球先行性未核。这些认识不关闭下面的原生认证或总体比较义务。

1. **沿已核链开展明确研究，按依赖补清洗。** 公开必要性方向已有 [C223 完整反例](research/topics/random_markov/fixed_point_free_no_power.md#fpf-theorem)；后续仅在明确需要时核精确版本的发表先行，或另加凸/连通状态域、不同动力收缩合同等新前件；GPPA–RLEB 可沿 C208–C214 进入发布编排。无需等待全部历史清洗；实际依赖到未审来源时，再按[当前覆盖快照](research/audit/CURRENT_COVERAGE.md)和[语义分母计划](research/audit/SEMANTIC_INVENTORY_PLAN.md)补自足定义/证明及去向。已完整枚举的组不重复列为未开始。
2. **先修受检入口断口。** 核完整近端与所选支、真残差与选中步、原生证书与明定不等式类、单步/全时间/相对拓扑。能由现有材料恢复就补正文；原件确缺、外部版本未核或真正开放数学分别登记具体最小门。SS1[旧程序复跑](research/audit/SS1_NUMERICAL_PROVENANCE.md)仍只属有限观察，不能升级为修订稿逐行身份。
3. 每批执行[增长协议](RESEARCH_PROTOCOL.md)的 Claim 版本、符号、合取图和验证门，再让全新空白上下文只读规范层，复述新承重链及失效边界。若仍需猜定义、借历史补证明或拼错对象，修正文/状态并重新接收；必须记录实际阅读范围。
4. **与本批已完成 GPPA 工作分开的后续研究任务：** 按[构造前沿](research/canonical/operator_space_construction_frontier.md#ocf-specification)冻结同一完整母空间、同域成员谓词及非退化量尺；为目标原生模型逐输出认证 C05-v2 的完整门；为应用对象认证 C03/C04/C18 的实际完整纤维、覆盖及数值求值。最优因子、复杂度和开放母空间构造不冒充清洗缺失；是否启动按明确选题和实际依赖决定。

现行规范保留 C157/C158 的选择文献边界，并新增 [C159 同 gauge 阶梯完整图](research/canonical/gauge_dilation_boundary.md#gd-theorem)、[C160 非负起步共同尾与同域 Lipschitz 选择](research/canonical/selection_quasi_arithmetic_boundary.md#qa-selection)。[SS1 全部763 LF](research/audit/SS1_FULL_COVERAGE.md#ss1-full)与[最终 foundations 全部2096 LF](research/audit/FOUNDATIONS_FINAL_COVERAGE.md#ff-scope)现均逐独立断言枚举；LP22/LMZ/P16更完整的原条件与倒数参数映射在[规范接口](research/canonical/selection_primary_interfaces.md)。C11/M1的直接边界与16张指定文献接口也已进入[规范层](research/canonical/c11_m1_literature_interfaces.md)，未读全文仍保留不可调用门。审计记录不承担缺失定义。受检链接续与全库语义完工分开；集成接收见[本批记录](research/audit/BLIND_RECEIPT_2026-10-05_FOUNDATIONS.md)。

## 2026-11-17 三目标研究接入

本轮三个独立报告已放在 [research/topics/next_stage_2026](research/topics/next_stage_2026/README.md)。目标一得到一般函数复合收缩—长度接口：\(d_{k+1}\le\varphi(d_k)\) 只给距离趋零，有限长度还需 \(\sum B(\varphi^{\circ k}(d_0))<\infty\)；\(F(y)=y|y|\) 的完整单调 PPA 是固定 \(\kappa\) 和线性 metric subregularity 都失败而长度仍望远镜可和的真实例。目标二逐式迁移 MOR Theorem 5.1 到函数型精确 PPA，保留 H11/H2/H3/KL；一般非单调 PPA 的 Lyapunov 桥仍 open。目标三已有 C312：full-graph/full-resolvent 满足 (A)+(B) 但不满足传统次单调性；full-graph (A) 仍自动蕴含线性 MSR，因此同时脱离完整 MSR 在量词上不可能。当前真正待攻的是：在 RL 条件下，以 LMSR 为必要基础条件，寻找新条件 \(\mathcal K\)，使整体 \(\mathrm{LMSR}+\mathcal K\) 严格弱于 GMSR，并推出 A+B 或 KL 望远镜替代；子关系边界和 PTD/TC 候选继续保留。

下一步优先级：独立接收 C309 的函数级数证明和二维漂移图的 scope；为 C311 构造一般非单调 PPA 可验证的 Lyapunov/relative-error 合同；将 C312 的 full-graph 严格扩张例、C310 的输出相对步长障碍与允许子关系量词写入统一逻辑契约。任何一个方向都不得把 candidate 或 salvage 升格为已证明的统一定理。

## 完成判据

“一个新研究者可沿**受检链**安全接续”与“全部历史材料已语义验收”是两个不同判断。整个研究地基完工需：规范正文不依赖历史目录补定义或证明；各 Claim 的空间、域、量词、状态及引用版本一致；承重合取边可从正文独立重建；来源单元分母完成并逐项去向明确；若原件缺失或数学仍开放，必须有精确 `source-report`/`open` 边界，不能假称关闭。本批隔离接收的实际范围和未完工边界见 [当前接收记录](research/audit/BLIND_RECEIPT_2026-10-07_CLEANUP.md)；C37证明修补见 [此前10/06记录](research/audit/BLIND_RECEIPT_2026-10-06.md#receipt-result)；先前全库受检范围见 [10/05 全库协调与 GX/AGM 接收记录](research/audit/BLIND_RECEIPT_2026-10-05_GX_AGM.md)；先前受检范围另见 [10/03 记录](research/audit/BLIND_RECEIPT_2026-10-03.md)。

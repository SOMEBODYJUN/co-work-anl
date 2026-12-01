# WKM 研究断点与三位 Pro 的起点

后续研究已把三维 A 的效性补合写成短证明，并给出 B/C 闭合的准确条件。接续三维线先读[三维秩二合成证明与接续点](state/rank_two_threefold_cone_synthesis.md) §§3–6，再按对应输入复核和推进。

审查快照为 `rebuild/research-v2` 的 `950c03a709121aa5e149935fe78e3475c9694109`。审查日期为 2026-11-30。原题 `MKC-ULTIMATE` 包含任意维数的绝对及相对情形，要求实际有效 nef 锥的普通基本域 A、实际有效 movable 锥的普通基本域 B，以及模型和收缩目标有限性 C。全范围仍为 **OPEN**。旧 `RMKC-STRONG-REL2` 有两份本仓复核的 V3 稿件，范围是 terminal、相对维数至多二的 movable 子题。[原题](state/mission_original.md) · [精确定义](state/definitions.md) · [旧子题](subarchives/relative-movable-rel2/README.md)

## 已推进到哪里

| 线 | 截至快照可查的结论 | 接下来仍缺的数学 |
| --- | --- | --- |
| Boss1 绝对锥 | 三维零边界 Picard 数二的闭 nef 两条边有理，已有内部非作者复核。非零边界 Picard 数二另有实际 A、B 和局部模型有限性。主日志记录三条线各有 18 次完整返回，第 19 轮已派，快照中尚无第 19 轮结论。 | 在非零边界的高维剩余类，证明非大、可动的反典范端点在某个射影小修改上变 nef，或对全部弱目标的最小 ample Cartier 顶自交给出统一上界。零边界一般 movable 轨道覆盖仍缺。 [秩二三维](state/rank_two_klt_threefold_nef_rationality.md) · [端点判据](state/big_movable_faces_marked_targets_and_endpoint_walls_v2.md) · [Boss1 主日志](../../research/workspaces/ultimate-boss1-20261129/main/journal.md) |
| Boss2 相对锥 | 相对低维与若干特定纤维族的构造有明确范围。Main R020 把相对小模型上的 A 和有限性传给指定弱模型类别，并归约标准边界的 A/C。主日志写到送审，后续 A018 报告已对两个归约作内部非作者批准。 | 标准边界归约里的普遍 canonical Cartier 核心仍欠。一般 B、任意实系数归约和高维实际泛纤维覆盖未由 R020 解决。 [泛纤维归约与相对二](state/boss2_generic_cover_transfer_and_relative_dimension_two.md) · [R020 正文](../../research/workspaces/ultimate-boss2-20261129/main/relative_small_models_standard_boundary_core_r020.md) · [A018 复核](../../research/workspaces/ultimate-boss2-20261129/informed-a/review_relative_small_models_standard_boundary_core_r018.md) |
| Boss3 相对商、边界与变形 | 已登记的全基底光滑 abelian torsor 有限商定理更窄。A35 只要求在算术泛纤维上存在指定商表示，容许与假设相容的坏特殊纤维。A36 已批准冻结稿的两个普通域和所述未标记目标有限性，快照中 A35 尚未见正式登记。一般 Albanese 的 A37 是冻结作者稿，待非作者审。 | A37 需要实际算术泛纤维 movable 锥轨道覆盖及相关维数实边界 klt 对的 good minimal models。K3 局部变形线仍缺一般正则二阶存在性及若干局部界，能排除的具体情况须按各自的冻结版和复核读。 [已登记光滑商](state/finite_abelian_torsor_quotient_full_relative_criterion_boss3.md) · [A35](../../research/workspaces/ultimate-boss3-20261129-independent/informed-a/round035.md) · [A36](../../research/workspaces/ultimate-boss3-20261129-independent/informed-a/round036-review-quotient-generic-full-relative.md) · [A37](../../research/workspaces/ultimate-boss3-20261129-independent/informed-a/round037.md) |

历史派工记录只说明保存时已派。最近的审核、冻结和登记有各自证据，以对应文件判定成果等级。这里的内部复核是自然语言数学审阅。

## 一处值得先合并核验的结果

取复射影、\(\mathbb Q\) 因子化 klt 三维 \(X\)，\(K_X\equiv0\)、\(\rho(X)=2\)。Boss1 Theorem 11.1 给出两条闭 nef 边界的有理性，并已在有理包上处理普通域。Boss3 A13 的登记结论称任一有理 nef Cartier 类在同一个三维 \(X\) 上有数值等价的半丰有理 Cartier 代表。若两个证明成立，两条原始 nef 边分别取基点自由倍数的有效截面，得到 \(\operatorname{Nef}(X)\subseteq\operatorname{Eff}(X)\)。于是 Boss1 的普通域就是此范围的实际 A。群作用还可直接核对：整格自同构若固定两条射线，也固定各自原始正向格向量，因此忠实数值群至多交换两条射线。若发生交换，取系数 \(a\geq b\geq0\) 的半锥即可。该推导是本次审查提出的合成，尚需对两个长证明和交集作整体验证。[Boss1 Theorem 11.1、§7](state/rank_two_klt_threefold_nef_rationality.md) · [Boss3 A13 注册范围和数学正文](state/numerical_semiampleness_on_klt_threefolds_boss3.md)

这也改变了早期的选题。Boss1 的条件障碍称，若存在光滑单连通、Picard 数二的三维 \(X\) 带有理 nef 类 \(w\)，满足 \(w^3=0\)、\(w^2\ne0\) 和 \(c_2(X)\cdot w=0\)，则 \(w\) 数值无效。A13 在相同范围却给出有效数值代表。若这两个论证均成立，该组合几何不存在。旧日志里数值维数一的潜在无效分支也要对照 A13。A13 所用的 jet、对应和一般化丰沛预印本机制须按准确依赖复核。非 big movable 射线的覆盖与任意模型的有限性仍各有独立义务。[条件障碍 Thm 12.1](state/chern_null_rank_two_geometry.md) · [数值维数一](state/threefold_nonvanishing_and_nu1_geometry.md)

## 目前反复遇到的实质障碍

1. **非大边界的统一几何控制。** 大类内可以逐块使用有限生成和模型地理。仓库也已内部复核一个所有非零闭 movable 类都为 big 的绝对充分条件。若有非大端点，局部结论无法给出邻近全部 chamber 的有限控制。秩二非零边界的例子尤其明确：已能控制每个固定极化度数以下的模型，仍需要一个适用于全部弱目标的上界，或证明端点本身在某个小修改上 nef。[大类条件](state/compact_big_movable_absolute_criterion_boss3.md) · [有界极化与端点 §§2–3](state/bounded_polarization_marked_models_and_rank_two_endpoint.md)
2. **实际几何群与全锥提升。** 泛纤维上的数值对称、几何泛纤维上的映射、\(\mathbb C(S)\) 上的实际几何映射、以及在原总空间上保系数的小映射是不同层次。还要控制退化纤维的竖直方向与群稳定子。正剪切的例子说明，取商后看起来很小的问题，原锥上仍可能有无限核。已经解决的阿贝尔商情形依赖真实映射和 Picard 方向的控制。[抽象提升及限制](state/cone_obstructions_and_lifting.md) · [A37 §§5–11](../../research/workspaces/ultimate-boss3-20261129-independent/informed-a/round037.md)
3. **原命题的一处表述已有几何障碍。** 本仓复核的六维例子里，非 \(\mathbb Q\) 因子化源上的保边界伪自同构把一个有效 Cartier 除子严格变换成非实 Cartier 除子。因此在宽范围表述要明确选择保持 Cartier 空间的群，或建立合适的内在不变空间。另一例是光滑 \((3,2,2)\) 相对三维总空间，实际有效 movable 锥有普通域，而其闭有理包只有弱域。两个例子分别约束对群表示和锥的选择。[几何表述障碍 §§1–2](state/geometric_formulation_obstructions.md)

外部文献核对了这道难度边界。Li–Zhao v8 对 terminal K3 纤维化已有弱有效 movable 域，指定的非退化情形得到普通域。Li II 的一般提升有其终端性、good model 及有理点覆盖口径。Faucher 的 well-clipped 乘积及有限商扩大了特殊纤维类。GLSW 给出 good models 前提下的绝对归约和 Schoen 类结果，Lutz 给出光滑三维变形类内传递。这些定理都带有明确的模型、锥和群假设。[Li–Zhao v8](https://arxiv.org/html/2206.13701v8) · [Li II v1](https://arxiv.org/html/2309.04673v1) · [Faucher v1](https://arxiv.org/html/2603.22457v1) · [GLSW v2](https://arxiv.org/html/2406.07307v2) · [Lutz v3](https://arxiv.org/abs/2410.05949v3)

## 三位 GPT Pro 可各自入手的任务

三位先固定原题和各自输入版本。每人独立留一份可以复查的证明或卡点。另一条线只有拿得出可复用引理、实际构造或确切反例时，才需要转给相关人。

1. **最优先核验三维绝对 A 的合成。** 独立重建 Boss3 A13 在 \(\Delta=0,\rho=2\) 且 Chern 配对为零的承重步骤，核清楚是否在原 \(X\) 上真正产生有效数值代表。与 Boss1 Theorem 11.1 和 Theorem 12.1 合成，交付一个精确 A 定理与潜在反例排除，或指出最先失效的命题、缺的假设及复现办法。更强普遍预印本可以作对照，关键推导应写明读到了哪个版本和哪一节。[A13](state/numerical_semiampleness_on_klt_threefolds_boss3.md) · [旧反例机制](state/chern_null_rank_two_geometry.md)
2. **把相对提升落到一个有非阿贝尔因子的实际家族。** 从 A35 和 A36 的已复核商情形出发，选定一个超出该范围、算术泛纤维有实际群覆盖可作为输入的家族，例如有非阿贝尔因子和坏特殊纤维的正不规则度家族。先复核 A37 §§5–8 的实际 Picard 正截面、平移格和可延拓子群，再证明一个具体原总空间上实际 movable 锥的普通域，或给出限定到特定退化纤维、类和群元素的失败。注明所用 good models 来自哪里和适用于哪些维数。范围和既有的 Li–Zhao、Faucher、仓库 abelian–K3 结果逐项对照。[A36](../../research/workspaces/ultimate-boss3-20261129-independent/informed-a/round036-review-quotient-generic-full-relative.md) · [A37](../../research/workspaces/ultimate-boss3-20261129-independent/informed-a/round037.md)
3. **攻高维非大反典范端点。** 取绝对、Picard 数二、非零边界的剩余类，\(n\ge6\)、\(0\le\kappa(-K_X)\le n-4\)，且 \(d=[-K_X]\) 非大、在闭 movable 锥的相关端点。优先尝试证明指定未覆盖子类中存在实际射影 \(\mathbb Q\) 因子化小修改令 \(d\) nef，或推出全部实际弱目标最小 ample Cartier 顶自交的一个共同上界。若从构造切入，须用它检验可推广的几何机制。已有行列式家族的一个翻转仅是候选范围内的测试。单个固定度数的轨道有限，或一列随手选的极化度数增长，均不足以判定目标。[端点等价和反例检验](state/bounded_polarization_marked_models_and_rank_two_endpoint.md) · [Boss1 R19 精确断点](../../research/workspaces/ultimate-boss1-20261129/main/informed_b_round019_task.md)

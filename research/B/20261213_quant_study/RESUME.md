# 用户已要求继续 B

整体交付后，用户当前明确要求继续运行 B。从 `2c8b71d` 接续的新研究、真实三席配置及精确下一步保存在 [本批入口](../20261214_restarted/README.md)。优先发展学生经历、项目条件的联合测量与多变量研究，不覆盖旧资产。以下等待审阅段落仅记录上轮状态。

# 上轮已交付，等待整体审阅（历史）

用户最新要求完成当前一轮，提交所有 A、B 已有成果后供其审阅。本轮的职业回读、候补、资格条件及备考研究已完成，输入输出和独立复核均已保存。[整体交付及原任务完成情况](../../review/20261214_AB/REVIEW.md)。下方接续计划保留为历史，不表示继续启动下一轮。

# Work B 当前恢复入口

本轮从 `0c4d415` 接续，[当前技术断点](TECHNICAL_STATUS.md)汇集了已运行的版本、方法能力与未验收范围。先按实物与此页核对，旧段落仅作历史记录。Work B 原任务仍在进行。

| 实际研究入口 | 下次可直接推进的观察 |
| --- | --- |
| [详写权重和第三批材料](continuation/report_calibration/RESULTS.md) | 四族 78 条正式路径，联合可判 30 → 43。按三个开考问题继续回查。独立席另定位到两份同届自动化所面试材料，仍需确认个人是否同批及有无单独渠道。并行保留独立标题和共用标题两种详写口径。 [八种重算](continuation/report_calibration/fresh/feedback/branch_scores.csv) · [独立复算](continuation/independent_next/README.md) |
| [项目关卡及跨届](continuation/gate_contrast_next/RESULTS.md) | 15 族 32 条。保留同人不同机试题型与次年取消笔试证据。补南软同届同 085405 对照、明确任务通知和相容日期。 |
| [资历交互](continuation/interaction_next/RESULTS.md) | 差异主要集中在来源组、系数重估和少数个案。继续搜同项目同届同阶段有观察的四格，特别是明确本科来源及真实失败的仅六级组。 |
| [备选截止及承诺](continuation/options_joint_next/RESULTS.md) | 继续至获得机会与同时能正式接受分开。优先补原备选具体释放时间、候补何时变成可接受及是否签排他条款。 |
| [背景、关卡和行动的精确联结](continuation/joint_decision/RESULTS.md) | 现有 2 族 4 条，4 个相似候选经核对否决。沿用完整项目键、确切事件以及时窗找第 3、4 族。 |

三席实际以 `gpt-6.3-astra / xhigh` 启动。详细过程及独立复算见对应研究目录和 [Boss2 日志](../../../archives/college-analysis/workspaces/Boss2/journal.md)。根交接校验和上一批开考扩展已实跑。

---

# Work B 从联合观测断点恢复

从远端 `28de7dd` 接续。已用新目录复算阶段更新、备选可用性和背景开发三项，22 份可比输出与保存文件逐字节一致。冻结交接包 695 项检查通过。下面保留旧断点供查证。

| 实际入口 | 现有结果和接续点 |
| --- | --- |
| [B9 按通知、提交时点更新](joint_followup/phase/README.md) | 19 人、66 个目标、546 条依赖。按旧批次使用信号时改善约 0.0776，只使用当前可支持的 10 条语境依赖时约 0.0033。下一步利用同人的多个提交共享通知顺序来收紧界限。 |
| [备选何时真正可用](joint_followup/options/results/bounds.csv) | 在 8 条最终曾报告有利结果的备选上，比较时点可用份额初次为 3/8 至 5/8，末次为 4/8 至 6/8。接续用新来源核查有效期、承诺、冲突和撤回。 |
| [排名和六级联合测量](joint_followup/structure/design.md) | 开发矩阵含两个指标均可判断的 345 项，较历史同口径多覆盖 20 项、也撤回了 61 项无法由新口径确认的旧覆盖。684 条有明确阶段的建模记录不能替代 59 名主体标签的观察规模。低密度的 22 名主体标签、21 个验证组、55 行保留迁移，尚待测量及计算。 |
| [分关卡背景和替代](joint_followup/eligibility/observations.psv) | 6 条路径已把凭证、目标信息、机构筛选、参加与当前替代机会联在同一对象上。可扩展同人不同关卡接收不同凭证，以及资历已经存在但申请时尚无法被看到的机制。 |

本批三席已实际启动，配置均为 `gpt-6.3-astra / xhigh`，分别接续新来源背景测量、可用备选和 B9 时序界限。主会话另测申请凭证如何在不同关卡兑现。三席本批结果与独立调用待后续保存。

## 本批复算命令

从仓库根执行，输出目录由执行者选择。

```sh
J=research/B/20261213_quant_study/joint_followup
OPENBLAS_NUM_THREADS=1 python -B "$J/phase/replay.py" /path/to/replay/phase
python -B "$J/options/evaluate.py" /path/to/replay/options
OPENBLAS_NUM_THREADS=1 python -B "$J/structure/fit.py" /path/to/replay/structure
python -B scripts/verify_package.py
```

---

# Work B 当前断点

本次从 a47567f 接续，保存了新来源补测、量化反馈和方法独立调用。Work B 原任务仍在进行。先读 [Work B 报告](REPORT.md)、[A 与 B 两份报告索引](A_B_DELIVERY.md) 和 [测量及证据索引](MEASUREMENTS.md)。下文旧席位和路径用于还原过程。研究从本节的实际断点继续。

## 本次保存的成果

| 实物 | 内容与版本 |
| --- | --- |
| [参加状态](attendance/targeted/) | d5f9262 冻结六串 41 项，8eb8f72 保存第一次回读和重算。当前矩阵含原判及独立裁决。严格保留三个未定后，同人差是 −1.03 至 +21.69 个百分点。 [盲于主稿的回读](attendance/independent_challenge.md) |
| [亲历选择](reporting/transfer/) | ad71b98 锁定新 16 个来源族的原文测量，d2a58ea 联结锁定因子预测，亲历取舍的排序未见增益。 |
| [组合分母](portfolios/v3/) | 627e611 保存了 8 篇、7 新族的组合及报告选择比较，按族与按项目的结果可方向相反。 |
| [独立方法与覆盖](methods/independent_v2/) | 627e611 保存独立安装、旧结果逐项复验、逐验证组重训及跨口径反证。 |
| [推荐时点](contact/signals/) | c356afa 保存原文证据、50 条路径和分层边界，明确先后主口径为 13 条。 |

本次三席滚动，均为 gpt-6.3-astra/xhigh。contact 作推荐时点与关卡测量，denominators 作新来源分母与匿名边界，independent 在新环境重跑上游和适配器并挑战项目排序。研究席退出后，challenge 未见主稿回读三个来源的四条路径。Main 裁决、重算并提交。研究者可见的历史答案及实际隔离见各结果记录。没有外查招生机构当前政策。

## 下次接续

先从新增测量已经实际进入计算的四条专题出发，对同一人物、项目和阶段建立可比的联合观察。把提交前资格、本人的替代机会、项目及关卡条件在各来源中的支持逐条对准，保留不同用途的时间资格。报告先给同证据对象上的覆盖增量，再根据实际可用数据发展条件关系或因子，并在未参与这轮变量开发的来源检验。原任务的具体完成度见 [逐项验收](REPORT.md#对照原任务的验收)。


- **选择与排序**。优先按 [A/M 证据需求](A_M_REQUESTS.md) 找同届、项目、方向、学位、关卡一致的异来源对照。严格的两端均具当前证据的招生入口排序只余 4 人、27 对，训练仍含继承标签。固定数据上继续调参不能增加适用范围。
- **参加状态**。先补三条独立回读指出的前序考核证据，并从未回查串追加有两阶段记录的案例，保存从目标关卡到结果的层次。涉及同一项目的未知仍保留在可行界。
- **报告因子**。用未参与开发的来源验证一维职业实践报告轴的检索价值，亲历取舍优先发展正文、评论分别编码的观察。需要新一批不同族才能检验改变回读顺序的价值。
- **预测时点**。读取 Qlib 适配器的时间接口，先补明确提交及可见时间，检查能否组成留后年验证。当前 861 行使用回顾模式，没有用历史事后数据声称申请前能力。

从仓库根逐项复算，前三项输出到新目录：

```sh
B=research/B/20261213_quant_study
mkdir -p /tmp/college-b-replay
X=/tmp/college-b-replay
python -B "$B/attendance/targeted_review.py" "$X/attendance" --reviews "$B/attendance/targeted/source_review.csv"
python -B "$B/reporting/choice_transfer.py" "$X/choice" --reviews "$B/reporting/transfer/source_review.csv"
python -B "$B/portfolios/v3/compare.py" . "$X/portfolios"
python -B "$B/contact/signals/analyze.py"
```

contact 脚本会原位重生三份输出，可在副本运行。适配和逐组重训完整命令见 [独立复算](methods/independent_v2/README.md)。[Boss2 个人日志](../../../archives/college-analysis/workspaces/Boss2/journal.md)

---

# 早期断点

用户已正式启动 B，后续在本目录保存量化成果，不修改 Work A 和历史冻结数据。Boss2 从 `14ee244` 恢复，按任务另开工作区。

- 全语义变量席 `/root/b_semantic_variables` 从现行库、A 多版成果及旧 B 开拓选择机会与阶段等变量，核查联合观测并实际计算。
- 定向补测席 `/root/b_portfolio_evidence` 在全库筛候选，回读报考组合、具名与未具名项目、报告机制及数量约束；首批检索已经实跑。
- 方法席 `/root/b_qlib_methods` 获取固定上游，跑原版入口，将候选处理及验证机制适配到本项目。三席调用配置均为 `gpt-6.3-astra` / `xhigh`，独立新上下文。

Main 正在研究报告结构及不同证据口径对数学比较的影响。接手先检查本目录及实际 Git 记录，再按已交实物继续，用新发现在原文中定向追加观测并重新计算。候选、新观测、跨来源独立组及计算使用量分别报告。平行席不提交，由 Main 按已核文件逐批 checkpoint。B 完成后汇整 Work A 与 Work B 的结果、实际入口及仍未解决的边界。

## 从 01f89b12 接续

已使用附带 work.py 恢复 Boss2。该远端同时保存 A 的阶段验收材料，以及 B 的语义盘点、99 对象定向原文补测、861 项入口对照、组合数量 V1、报告结构因子和首次语义反馈、Qlib 0.9.8 固定源码及上游原例。A 的 24 篇留出裁决及 23 篇全路线复算一致，详见 [A 阶段验收](WORK_A_ACCEPTANCE.md)。

本次滚动三席均为 gpt-6.3-astra/xhigh。methods 接续 Qlib 适配和按其他族支持度分析；reporting 在组合 V1 之外回读新来源并落实分母对照；opportunities 对有时间资格的联系、推荐和实际后续作新测量。Main 从 491 个具名已获机会对象追查参加测量与阶段差异，先公开冻结原测量、实际比较和本轮 18 对象复核清单，再从原文补测。各席保存名只是执行轨迹。

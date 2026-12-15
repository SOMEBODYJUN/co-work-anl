# C00 的第二路互读

本次接手讨论由新会话 `/root/next_work_intake_review` 对照原件完成。主控记录本次调用为 `gpt-6.3-astra / ultra`。旧 B 三席的配置仍按当时的 `xhigh` 记录。我已见主控对收包范围的初步理解，也读过旧题答案。本次检查只用于接续，不计入 A 独立首读、B 新模型验证或 G00。

## 需要改变接手动作的地方

1. [附件说明](received_statement.md)第七节将“现在开始执行”放在供下次转交的范本中。[包内规则](package/AGENTS.md)也要求以当轮用户目标和真实仓库为准。因此这次对齐版本、保存中断产物并把任务写入持续可恢复的工作区，后续研究不提前认领。
2. 单独解包会使两个执行者都读到“C00 ready”。按[派工要求](package/DISPATCH.md)，C00 自身也要有实例清单。两边使用同一份活动登记，包中 CSV、JSON 保留发送时状态。下次在各自检出中先同步，按最新活动表领一项，整合者单写共同状态。
3. “B 同时开始 B02”可以先读基线，但形成新比较需有对应 B01 卡的实际计算和涉及值的 B00 修订。第一批 A01 可并行，A03 依赖 A00 和 A01 首批。独立接手与扩量分侧验收。旧 B 的至少两次语义反馈与重算、结尾汇整 A 与 B 仍须跨工单跟踪。

## 实际核对

- 核对了根规则、认知主文及修正、仓库接手文件、任务包的现行调度和验收文件、00–10 提示、重放说明及两侧断点。按 [收包清单](received_files.json) 逐件比对 605 个文件的字节数及 SHA-256，包内 `sha256sum --check --quiet SHA256SUMS.txt` 的 604 项均通过。未逐字复读历史评审归档。
- [A 断点](../../research/A/20261212_language_study/RESUME.md)的 48 篇开发和 24 篇留出属于已用材料。留出中原会话中断一篇，完整路线配对为 23 篇。用 [corpus.py](../../research/A/20261212_language_study/tools/corpus.py) 的 `initialize(db)`、`append(db, documents())` 和 `thread(db, 'ZH-6EE06AADEA')` 在内存 SQLite 读取原件。正文 2,234、评论 6,254，两个源文件通过工具内置 SHA 校验。回读该公开教学串正文与 11 条评论，核到作者用生源优先解释面试第三却未接收，评论中的听说仍未提供独立政策依据。旧遮罩仅覆盖旧试验族，新题在首稿与问题锁定前应隔离答案及检索。
- [B 断点](../../research/B/20261213_quant_study/RESUME.md)已指向 [12 月 14 日续研](../../research/B/20261214_restarted/README.md)。逐件核 [接收时的 67 文件](intake/b_working_snapshot.json)，`3e094bd` 时有 30 件，另有 37 件未提交。续研 README 用接收时的 `3e094bd` 版本验证，其余按文件实物验证。随后 `e9af49a` 保存了这批增量并更新入口。包内 `2c8b71d` 只用于冻结参照。

| 实际打开的 B 文件 | 行数与核对边界 |
| --- | --- |
| [原宽表](../../data/current/application_analysis_wide.csv) 与 [入口账](../../research/B/20261213_quant_study/joint_followup/structure/transfer/results/ledger.csv) | 分别为 1,229 对象与 861 行入口，不能合计为投递人数。 |
| [面试及周边观察](../../research/B/20261214_restarted/joint_structure/results/matrix.csv) | 65 个记录 ID、34 个来源键、32 个族键，含边界材料。 |
| [项目记录](../../research/B/20261214_restarted/project_conditions/v1/results/matrix.csv) | 299 个路径键、16 个来源键、16 个族键。原问题为 AI 与计算机项目条件，不能直接替代 B02 的入口全集重筛。 |
| [资历与行为](../../research/B/20261214_restarted/research_actions/fitted/matrix.csv) | 142 个人物阶段行，98 个人物标签，97 个分组键。旧组标签不自动代表独立申请者。 |

另按来源 ID、源 SHA、字符起止位置回查 B 主控记录 19 处、项目路径 299 处、面试证据 133 处、科研测量 v2 证据 445 处，引文均与原字段相符。项目 v1 自带散列 16 项均通过。以上只核了对应关系，未逐项裁决语义或重训模型。项目 v1 的 `build.py` 和 `compare.py` 会写回原 `results`，并从上级目录导入 `scan`。后续复算用隔离副本并把副本的 `project_conditions` 加入 `PYTHONPATH`，或另存能指定新输出目录的版本。

旧错误只按仍受影响的用途处理。在 [A 申请表](../../research/A/v5_p2/analysis/applications.csv) 限定 `ZH-F000228C4B:AP001` 至 `AP016`，16 项中 11 项初筛通过、5 项拒绝。通过项有 5 项参加、5 项未参加、1 项未知。B 入口账中同文 AP001–004 和 AP006 均已标有 `repeated_as` 且 `used=False`。不重提“漏六”或把这五对一概当待修。八个长案例被删的旧说已在历史教训 H020、H094 撤回。本次核的是该项处置记录。

## 活动入口复核结论

复核时 C00 在审，其余 14 项无人认领。逐行对照原表和[活动表](TASK_CLAIMS.csv)的编号、名称、角色、依赖、交付和提示，15 项完整一致，活动 JSON 对应 CSV。两位 Boss 的 TASK、日志、存档入口与根入口均指向本轮登记。复查了 24 项输入指纹、15 份派工的已知输入、提示和输出位置，并在仓库根运行 `python3 -B plans/next_work_20261214/intake/verify.py` 通过。

审阅中发现两份 G01 派工误沿用未开发者角色，已复核改回各侧主控并补齐双方提示。B00 已将旧路线换成测量诊断、别名账和消费者重建入口，补列九类科研候选键的关系核查。B02 已补旧入口账、方向表和正文评论两源。299 条项目观察和旧 231 项的纳入规则不同，不能用相减得到新增样本量。

本次共同恢复可结项。后续按[依赖与验收](package/ACCEPTANCE.md)执行，A00、A01 基线、A02、B00、B01 可先领取。结论只适用于包含本次登记的工作树。远端同步情况须按实际提交和推送回执单独核实。

# 从原文到施工单 · 清洗流程迁移核查

用户记得的入口在 **`college-analyses` 的 `正式运行/`**。它把工作分成两条线。滚雪球逐篇读原件、形成语义记录并复核，跨篇研究者围绕问题检索这些记录、回读原件、比较不同解释。两边都能修订观点。新材料可以只留下观察或待查问题，无需凑出一个 Claim。

本次只核对固定提交的目录树、说明、提示词、选定源码和测试定义。没有切换工作分支、执行这些分支的程序、读取样本库或迁入原学科数据。下文前两节记录旧系统的实际能力，后三节为 Minecraft 迁移建议与示例。本文不提供运行服务。

## 一、在哪里找到的

| 分支与固定提交 | 核对依据 | 迁移用途 |
| --- | --- | --- |
| `college-analyses` · `631f5da6d96d1ac2eca2265e39902359f0cabf33` | 根 `README.md` 指向 `正式运行/README.md`、`正式运行/AGENTS.md`。该目录下的 `精简包说明.md`、`verification/cutover/K289.md` 说明已接续的 K289 基线 | 主流程、分队断点、独立首读、逐条处置、跨篇追溯 |
| `rebuild/research-v2` · `998f3daedf11c43b22b944fc803e9e9f57cc9c5c` | `research/RESEARCH_WORKFLOW.md`、`research/schemas/research-packet.schema.json`、`tools/research_runtime.py`、`tools/research_studio.py` | 绑定精确版本、冻结复核输入、追查失效依赖 |
| `research/ppa` · `c380376c47f5ef47a00efc057267d26a21832450` | `RESEARCH_PROTOCOL.md` 第 40–51 行、`research/audit/SEMANTIC_INVENTORY_PLAN.md` 第 1、3、5 节、`research/audit/build_occurrence_index.py` | 区分来源位置、相同内容和独立语义，分开计算枚举与审查进度 |

已具备相应 Git 对象时，可用 `git show 631f5da6d96d1ac2eca2265e39902359f0cabf33:正式运行/README.md` 核对入口。下列所有行号均以表里的固定版本为准。K289 是旧工程交接记录所述进度，本文没有重跑其验证。

## 二、旧系统实际做了什么

### 逐篇处理和跨篇研究

下表路径相对 `college-analyses` 的 `正式运行/`。`A/` 仅在本文代指 `rolling/research/A_rolling/`，便于查找。

| 阶段与实际函数 | 输入、处理和输出 |
| --- | --- |
| `run.py` 的 `configure`、`enter`，`lanes.py` 的 `init`、`_stage`、`entry`，`research/profiles.py` 的 `state_path`、`save_paths` | `prepare --role` 和 `enter` 选择分队或研究位。分队从基线 SQLite 快照建立本队库与 `TASK.json`。结合数据库和工作文件判断首读、续作、复核或主审。未入库的孤立收据触发核查。角色编号和文件存在性不能证明模型会话仍在线。 |
| `A/knowledge.py` 第 62–108 行的 `chunks`、`read_inputs`、`init` | 旧初始化器读仓库或快照中的 `articles.jsonl` 与 `comments.jsonl`。标题和正文按自然段拆块，超过 900 字符时优先在 300–900 范围内找靠后的标点，否则硬切。保存原字符串切片的起止索引和 `source_id#field:序号`。这一步只确定位置。 |
| `A/knowledge.py` 的 `prepare_round`，`A/packet.py` 的 `build`，`A/refresh_context.py` 的 `main` | 从下一篇、指定复读或指定问题与报告版本建立 `input.json`、本轮材料、分类和已发布索引。按角色组装 `first_read.md`、`context.md`、`manifest.json`。刷新文件保存进度和检索入口，正文按需回读。 |
| `A/prompts/{main_orchestrator,common,researcher,reviewer}.md`、`A/DATA_TOOLS.md` 第 148–168、219–324 行 | Research 先读本篇原件，写 `research.first.md`，再查已有认识并完成 `research.md`。Review 先独立写 `review.first.md`，随后对照知识与研究稿，完成 `review.md`、`decision.json` 和所用报告。Main 核对、提交、读回。独立判断需要真实参与者。 |
| `A/knowledge.py` 的 `validate_formal_dispositions`、`semantic_references`、`write_semantic_links` | `promotion_audit` 恰好覆盖每条本轮新增的 `semantic_records` 一次。处置为 `new_claim`、`revise_claim`、`observation`、`keep_semantic` 或 `duplicate`，附 `rationale`、`evidence` 及对应目标。校验引用与对象关系。原程序允许单独提供 `evidence_urls`，不能据此认定已读原文。 |
| `A/knowledge.py` 第 1219–1435 行的 `commit`、`commit_new` | 核对复核时研究稿的版本、轮号、`base` 和队列。以输入及交付物摘要识别重放，在 `BEGIN IMMEDIATE` 内复查。相同提交返回原 `receipt.json`，同轮异稿拒写。局部别名转持久 ID。Claim 的 `summary` 绑定本队报告的确切版本。 |
| `research/catalog.py` 的 `Catalog.semantic`、`version_ref`、`trace`、`search` | 合读基线和各队已提交内容。语义使用 `来源:轮号:记录号`，观点或报告用 `来源:ID@版本`。从报告递归回查引用与原始块，记录已访对象，避免循环。 |
| `research/engine.py` 的 `sync`、`open_intake`、`take`、`deliver`、`products`、`matched_inputs`、`return_unaddressed` | 共享模式可分批入队，独立研究位按需认领。作者首读、交稿，复核者独立首读后比对，退修或接受，发布时另核角色。报告须带原件锚点。没有被实际引用或关联的主批次材料可以回队。入队、关联、发表是三件事。 |

**运行依赖。** 这些入口的核心是本地 Python、SQLite、文件和内部模块。Git 在独立检出间交换已提交成果，`research sync` 处理已经取得的材料。没有看到上述主流程自行抓取整站、调用外部模型或自动产生语义的入口。`packet.py` 组装文件，`take` 记录调用方提供的会话与模型标识。语义理解和复核由宿主派发的会话或实际研究者承担。可选的 `research/experiments.py` 会启动本地子进程，迁移不需要它。

**空库陷阱。** `A/knowledge.py` 第 92 行的 `init` 读同目录 `schema.sql`。该提交的精简目录没有此文件，分支根下另有 `research/A_rolling/schema.sql`，本次未判断其兼容性。正式入口 `lanes.py` 第 57–87 行复制已有库，不能假设拷出几个脚本便可初始化 MC 项目。旧测试 `tests/test_lanes.py` 中的 `test_revisits_scope_commit_order_and_replay` 及 `tests/test_shared.py` 中的 `test_cross_lane_publication_focus_and_return_flow` 可参考其测试场景。

### 两条辅助分支补足的能力

- `rebuild/research-v2` 的 `tools/research_runtime.py` 用 `pin` 固定排序后的 JSON 摘要，`ref_bytes` 验证 `path`、`sha256` 和可选 `section`，`edge_bindings` 绑定端点与证据。`tools/research_studio.py` 第 526 行起的 `freeze`、`_current_freeze`、`review`、`promote` 拒绝旧审查覆盖新稿，登记未决异议。最后一步只准备回流计划。复核者身份声明、程序检查与结论可信度应分开。
- `research/ppa` 的 `research/audit/build_occurrence_index.py` 在顶层逐项核对来源与摘要，按字节分组，用 `write_tsv` 输出 `SOURCE_OCCURRENCES.tsv` 与 `PAYLOAD_GROUPS.tsv`。原脚本含特定资料数量断言，不宜直接运行。`SEMANTIC_INVENTORY_PLAN.md` 另要求内容段和语义单元分别登记去向。同一段可含几条独立断言，转载也可拥有多个地址。

## 三、迁移边界和字段对照

直接沿用分段保留偏移、逐条说明去向、版本化引用、冻结复核、幂等收据与未用材料回队的规则。重写来源准入、章节定位、内容类型、施工规格、验收和空库初始化。先用分文件的可审阅记录与 Git 版本，无需复制历史数据库、多队名额、学科分类或整套提示词。后续若加检索库，应能从记录重建。

左栏为旧文件或字段。右栏是 MC 建议的概念和约束，具体序列化以本项目协议为准。

| 旧记录 | MC 接续对象和新增信息 |
| --- | --- |
| `sources`、`blocks`，出现位置的 `locator`、`sha256` | **source** 记录作品或项目、版本、来源方、URL 或仓库路径、查阅时间、访问范围、引用与再分发权限。能核对的内容才填摘要，无法获取时记原因。 |
| `semantic_records[].id/kind/text/source_blocks`、`semantic_links` | **unit** 是一条可独立判断的自写语义，附具体章、节、段、页或代码范围的 `locator`，指回 source 的确切版本。一个语义可跨数段，同段不同断言可拆开。 |
| `claims[].ref/summary/report`、`observations`、`relations`、`promotion_audit` | **claim** 用 `derivesFrom` 指明实际支持单元，保留范围、限制、反证、竞争解释、处置理由与改变判断的条件。观察可停在 unit，不必一律升级。 |
| `reports[].file/body`、`question`、`hypothesis` | **proposal** 写明想保留什么、为何值得复刻、玩家多了哪种选择、独行与带狗各如何发现、对应 MC 机制、原创改动、风险与放弃条件。提案可引用多个版本化 claim。 |
| 旧系统没有对应游戏对象 | **spec** 分 `item`、`structure`、`encounter`。物品写获取、操作、消耗、丢失补救。结构写包络、接口、可通行净空与撤退路线。遭遇写触发、状态、反馈、失败、重置与存档重载。 |
| `handoff`、`receipt.json`、`freeze_id`、`reviewed_content_refs` 可借鉴 | **build_ticket** 锁定规格版本、前置条件、修改范围、负责人和通过条件。**acceptance** 另存运行版本、场景、操作、期望与实测、证据路径和失败重现步骤。改变规格后重新核对受影响的验收。 |

Claim 类型和审查状态分开。实现观察用 `observed_implementation`，考古观察用 `archaeological_observation`，历史解释用 `historical_interpretation`，小说设定用 `literary_setting`，用户要求用 `user_requirement`，原创玩法用 `original_game_rule`。推测保留解释依据与可证伪条件，暂标 `candidate` 或 `needs_evidence`。同范围的冲突保留双方版本和各自证据，标 `conflicted`。不同体裁可并存。审查后可标 `reviewed` 或 `rejected`。小说原文只能支持对作品的描述，游戏数值和实现效果须另立依据。

## 四、每次只接续一个可核对范围

1. **先确定可读边界。** 只取本次合法可见或获准提供的章节、节选、说明页或代码段。把可阅读、可节引、可存档、可再分发分开记录。默认仓库只存链接、定位、必要元数据及自写归纳。没有依据时不存原文、插图或受限附件，不绕过访问限制，不下载整部小说。
2. **给本轮划界。** 每轮一个章或节。超长节按连续段号再拆，保留首末段和下一未读位置。重号章以平台条目 ID 区分。跨段指代不清就记待补上下文，必要时回看相邻段，重复窗口只计一次。目录、摘要、片段、正文已完整读、访问失败分别计数。先独立读本轮，再按问题查旧 claim 与少量必要原件。
3. **让缺口可见。** 在已读范围中，逐段注明关联 unit 或略过理由。每个新 unit 都有处置和证据，重复指向原单元。字节相同仅合并内容索引，不丢各处 locator。跨平台转述核实共同来源后才能合并，不能算独立佐证。未核材料、冲突和未读段保留在各自队列。分别报告已读范围、已处置单元和通过实测的任务量。
4. **先审主张，再决定施工。** 复核者先看同一可读范围，记录独立意见后再看作者稿。缺少独立复核时如实标待审。冻结 proposal 所用的 claim 版本、规格和测试约束。规格可从 `draft` 经 `reviewed_for_blockout`、`reviewed_for_build` 进入 `implemented`，实际游戏验收有证据后才可标 `playtested`。
5. **留下可恢复记录。** 保存本轮 ID、基础版本、输入和产物摘要、当前阶段、已完成范围、下一位置及未决问题。重放同一输入和交付物只返回原收据。同轮异稿或基线变化先合并差异，再开新修订。若证据失效，沿 `derivesFrom` 反查实际依赖，保留仍有效的独立支持。撤销时新增更正记录并把活动版本指回上次通过的快照，保留旧稿、失败证据和受影响任务，重新审查后才恢复施工。

[原查阅台账](../tombs/research-ledger.md)在工作站提交 `40bfccce1b539266a393b7545458eb676e222121` 记录了 18 页目录检视和 43 个公开正文页的片段抽读。目录和正文分开统计，重号的两个 42 也需分开定位。本次没有重新查阅小说。原台账中按多页合写的印象可用来选题，尚缺具体段落的判断应先补定位。

## 五、用 F1 做一次纸面接续

示例只使用本仓库的[《灶旁第三碗》设计](../tombs/catalog.md#group-f)。下列编号为说明用临时编号，未注册到施工队列，也没有新增实机证据。

| 对象 | 可交给下一位开发者的内容 |
| --- | --- |
| `source F1-S` | 工作站 `40bfccce1b539266a393b7545458eb676e222121` 的 `minecraft/design/tombs/catalog.md` 第 294–303 行。按 Git 原始字节含第 303 行换行的 SHA-256 为 `fad194800426477e0285e05886780523fb869a099a38a7cbaca78d62308a3744`。 |
| `unit F1-U1/U2/U3` | 第 298–299 行给出支廊与回程。第 300–301 行说明放错碗的短暂干扰、菠萝提示和独行观察。第 302–303 行记录支线奖励与三套组合设想。第 294–297 行作为标题、场景与目标上下文。 |
| `claim F1-C1` | `original_game_rule`，`candidate`，`derivesFrom` 指向 U2。设计允许独行者通过蒸汽识别目标。粒子调低后是否仍能读懂，需要实测。 |
| `proposal F1-P1` | 从 C1 保留“同一线索有两种读法”。带狗时观察停步和喷嚏，独行时看蒸汽。新增建议为热碗增加可见的凝水纹，让关闭或减少粒子的玩家也能判断。玩家可绕过支线，或冒短暂遮光的风险换取图纸。 |
| `spec F1-I / F1-R / F1-E` | 均为 `draft`。物品先用原版碗作交互占位，答错返还。房间先做一段供饭廊、灶台、空龛和可回退的门口，保留 U1 的两端连接。遭遇按 U2、U3 设计三套目标，建议由服务端保存目标、干扰和领奖状态，以营火烟粒子配合方块外观。 |
| `build_ticket F1-T1` | 待灰盒批准后，只在测试世界副本搭上述片段。逐套验证独行与带狗两种路线，先错放、盖锅复位、再正确放置，重进世界后复查。先做六种基本组合，再对独行路线降低粒子设置复测。 |
| `acceptance F1-A1` | **未执行。** 通过条件为所有组合都能识别目标，干扰期间能徒步撤退，错放后能重试，重载后目标不变且不重复发奖。保留客户端画面、状态日志与失败步骤。若少粒子时只能依赖狗，退回 P1 修改提示。 |

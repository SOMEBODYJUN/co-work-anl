# A 滚雪球：从一篇到下一篇的程序、提示词与文件全图

本文回答：**当前仓库怎样把一篇原文交给 Research、Review，怎样形成知识并传给下一篇，以及谁负责让这个过程继续到 2000 篇。**

依据版本：`college-analyses` 分支提交 `e13836181c48063a2c6af2bf8b97661ade0d7a82`。文中源码行号均对应这一版本。[查看该版本](https://github.com/SOMEBODYJUN/co-work-anl/tree/e13836181c48063a2c6af2bf8b97661ade0d7a82)。

本次按用户最新要求停在流程梳理与讨论。本文没有启动或续派研究席，没有推进知识库，也不宣称这套流程已被正确执行或质量问题已经解决。下文的执行命令是说明现有接口，不是本次运行记录。

阅读方式：先看第 1、3、5、9、11 节的图和表，再按程序名进入源码。第 15 节专门列出“提示词要求”和“代码实际实现”的边界，避免把设计要求当作已经自动发生的行为。

## 1. 先把整条线画出来

这套系统的调度者是 **Main Agent**。Python 准备和保存资料，宿主的原生工具创建 Research、Review 会话。`graph.json` 描述节点和交接；当前 `knowledge.py` 不解析它来自动启动 Agent。

```mermaid
flowchart TD
    A["Main: read live state and instructions"] --> B["prepare-round: article and knowledge snapshot"]
    B --> C["Research: independent reading and full research"]
    C --> D["Review: independent reading, challenge and final papers"]
    D --> E["Main: read deliverables and resolve questions with Review"]
    E --> F["round-commit: publish the knowledge revision"]
    F --> G{"Main: next task?"}
    G -->|"Next article or revisit"| B
    G -->|"Specific synthesis question"| H["prepare-round: selected report versions"]
    H --> C
    G -->|"Authorized scope complete"| I["Save snapshot, export and Git checkpoint"]
```

图里的 Research、Review 内部还有独立首读和同席续派，见第 5 节。综合轮的阅读对象和 packet 阶段不同，见第 13 节。

| 层次 | 当前仓库中的承担者 | 实际作用 |
|---|---|---|
| 当前任务和停止点 | 用户最新指令、根 `AGENTS.md`、`RUN_A.md` | 决定这次做什么、做多少；长期目标不能覆盖当前暂停 |
| 调度 | Main + 宿主原生 `spawn_agent`、`followup_task` | 创建新席、等待交付、续派同席、选择下一任务 |
| 方法和职责 | `prompts/*.md`、06、07、研究指南 | 教 Agent 怎样理解、推断、写作、复核 |
| 输入组装 | `knowledge.py prepare-round`、`packet.py build` | 从当前数据库准备快照，组装两个阶段的上下文文件 |
| 研究判断 | Research、Review；Main 亲读并提出具体疑点 | 读证据、比较解释、发展和修订 Claim 与论文 |
| 研究定稿 | Review Agent | 裁决推断、补查遗漏、完成论文与最终增量 |
| 持久化 | `knowledge.py round-commit`、SQLite | 分配 ID、增加版本、建立引用和检索关系、发布一轮 |
| 跨环境保存 | `backup`、`export`、`work.py checkpoint` | 保存数据库、可读导出和 Git 资产 |

依据：[Main 职责](prompts/main_orchestrator.md)、[正式角色](prompts/researcher.md)、[Review 职责](prompts/reviewer.md)、[节点契约](graph.json)、[数据工具](DATA_TOOLS.md)。

## 2. 现在保存的到底是什么

以下是依据版本的生产库只读 `status`，不是这轮新做出的研究。

| 对象 | 数量 | 含义 |
|---|---:|---|
| 文章原件 | 2,234 | 全库可检索的主文章 |
| 已采集评论 | 6,254 | 随所属文章保存；不是每条评论对应一个独立人物 |
| 原文块 | 13,957 | 标题和正文的定位单位 |
| 类别 | 20 | 现行动态分类词典 |
| semantic records | 436 | 具体发现、事实、问题、解释等开放结构记录；其中 355 条原始状态为 `open` |
| current Claims | 41 | 每个 Claim ID 的最新观点版本 |
| Claim 历史版本行 | 170 | 41 个 ID 历次修订的累计行数，不是 170 个现行观点 |
| 不同报告 ID | 42 | 报告可以没有被现行 Claim 绑定 |
| 报告版本行 | 132 | 各报告 ID 的历次正文版本，不是每席必须全文阅读 132 篇 |
| observations | 29 | 已正式落入观察表的补充证据或判断 |
| legacy 原始研究记录 | 86 | 导入的旧研究原始 JSON；不等于 86 个现行 Claim |
| 最新已提交知识轮 | K134 | 包括不同种类的知识提交 |
| 正式完成文章 | 131 | 仅统计 `rounds.kind='article'` |
| 待复读文章 | 130 | 当前重读计划尚未完成的来源 |

当前 `reading_plan` 为 `after=134, first=2, last=134, priority=77`。因此下一轮准备的是旧 K77 对应文章 `WE-95CCB5B0F0` 的复读，而不是第 132 篇新文章。工作树已有 K135 输入和 Research 首读/续派文件，生产库仍是 K134；本文不把未提交文件计入知识成果。

当前本轮目录：`state/rounds/K000135/`。依据版本的派工记录止于 Research 同席续派返回，目录尚无最终 Review 交付。这里仅用于定位中断节点，不评价草稿质量。

依据：`knowledge.py:297` 的 `reading_progress()`、`:317` 的 `status()`；生产库 `state/knowledge.sqlite`。

## 3. 原文、分块、20 类、语义、Claim、报告的关系

这里没有一个把文章自动“分词→分类→生成 Claim”的语言算法。

`chunks()` 把原始字符串按段落切成定位块；长段通常在 300～900 字符范围内寻找句末标点切开。这是文件定位和原文恢复操作。**类别归属、语义拆解、跨篇推断和 Claim 判断由 Agent 完成。**

```mermaid
flowchart TD
    A["Raw article and comments"] --> B["Source blocks: exact text locations"]
    B --> C["Agent: read the full process and compare evidence"]
    C --> D["Semantic records and observations"]
    C --> E["Claim and full report"]
    F["Dynamic categories"] -.->|"Route retrieval"| D
    F -.->|"Route retrieval"| E
    D -->|"Evidence and new questions"| E
    E -->|"Versioned source citations"| B
```

这些对象不要求一对一。一段原文可以支持几条语义、归入几类；一条 Claim 可以综合多篇经历。一篇文章可以补强旧 Claim、修订旧报告，也可以提出新 Claim。保留一条开放语义，并不阻止同轮用其他证据建立有范围的 Claim。

| 对象 | 保存位置 | 谁写内容 | 下一篇怎样找到 |
|---|---|---|---|
| 原文 | `sources.raw` | 初始导入，研究提交不改原件 | `thread`、`block`、`search --scope source` |
| 原文块 | `blocks`，含来源、字段、起止字符 | `chunks()` 建立 | `[src:块ID]` |
| 类别 | `categories`、`category_history` | 两席增修，Main 提交 | 类别索引、完整词典、`--category` |
| 开放语义 | `semantic_records`、`semantic_links` | Review 的最终 `decision.json` | `semantic_index`、`search --scope semantic`、`semantic ID --seq N` |
| 观察 | `observations` 及其类别/Claim 关联表 | Review 的最终增量 | `observation ID`、按类检索、Claim 的关联观察 |
| Claim | `claims`，`current_claims` 视图 | 两席研究，Review 定稿 | 当前 Claim 快照、`claim ID[@版本]` |
| 论文 | `reports`，`current_reports` 视图 | Research 草拟、Review 定稿 | `report ID@版本`、报告索引 |
| 论证引用 | `evidence`、`report_dependencies` | 程序解析已写出的引用 | `report`、`trace`，再回读原文 |

`semantic_records` 的主键是 `(seq, record_id)`；跨轮同名时必须带 `--seq`。`trace` 只去重原文块，人物和事件是否独立仍需 Agent 判断。

依据：`knowledge.py:62,84,129,825,869,1172`，以及 [schema.sql](schema.sql)。

## 4. 每篇开始，程序究竟准备哪些文件

Main 调用 `prepare-round --out 本轮目录`，进入 `knowledge.py:595` 的 `prepare_round()`。

1. 读取数据库最新知识轮 `base` 和重读计划。
2. 有待复读对象就取它；否则按原语料顺序取下一篇尚未正式提交的文章。14 篇 K0 预调查样本排除在正式队列之外。
3. 生成 `seq=base+1`。用户传 `--thread` 时也只能传队列当前这一篇，不能藉此跳篇。
4. 从数据库写出当前原文、知识快照和已发布对象索引。
5. 在本轮根目录建立 Research 可恢复检查点。

| 本轮文件 | 内容 | 生成函数/条件 | 后续读者 |
|---|---|---|---|
| `input.json` | kind、base、seq、thread、task、reading_progress；复读有 revisit_of | `prepare_round()` | Main、两席 |
| `input/thread.md` | 本篇完整标题、正文、全部已采评论、元数据和块 ID | `write_thread()` → `thread_markdown()` | 两席首读、Main |
| `input/thread.json` | 同一材料的 source/blocks 原始结构 | `write_thread()` | 需核对结构时使用 |
| `input/categories_index.json` | 全类别名称、定义、核心问题等路由字段 | `category_index()` | 两席续派 |
| `input/categories.json` | 完整类别定义、边界、例证和用途等 | `categories()` | 按相关和相邻类别展开 |
| `input/current_claims.json` | 全部现行 Claim 的摘要、类别、准确报告版本等 | `write_current_claim_snapshot()` | 两席续派必须完整读 |
| `input/report_manifest.json` | current：现行 Claim 实际绑定版本；unbound：未被绑定的现行报告；history：历史版本入口 | 同上 | 两席续派 |
| `input/claim_history.json` | Claim/报告版本索引，没有历史报告全文 | 同上 | 两席续派 |
| `input/semantic_index.json` | 每条语义的 seq、ID、kind、status、类别、校注标识；没有全部语义正文 | 同上 | 两席续派；再按问题读全文 |
| `input/previous.json` | 上一知识轮已发布对象变化 | `prepare_round()` 内 `published()` | 续派接续线索 |
| `input/last_article.json` | 最近 article/revisit 的已发布对象变化 | 已有此类轮时生成 | 续派接续线索 |
| `research.md` | Main 建立的开头与 `research-in-progress` 状态标记 | `bootstrap_research_checkpoint()` | Research 续写 |
| `research.checkpoint.json` | 开头字节数、摘要及状态转换说明 | 同上 | 文件状态核对 |

`previous.json` 和 `last_article.json` 只保留已发布对象变化，**不把上一轮 Research、Review、decision 原稿作为新席答案传下去**。当前 formal packet 也排除 `input/previous/` 旧稿路径。

K0 首轮的特殊文件是 `k0_semantic_records.json`、`k0_claims.json`、`k0_claim_reports_manifest.json`、`k0_claim_history.json`。源码仅在 `base==0` 且上一轮为 pilot 等条件成立时生成它们；当前 K134 接续不是这个分支，不能声称每轮都注入了 269 条 K0 全文。

### 从真实文件看 Claim、语义拆解和逐块记录

| 想看的内容 | 仓库里的实例 | 打开能看到什么 |
|---|---|---|
| 两席要对照的现行 Claim | K135 的 [current_claims.json](state/rounds/K000135/input/current_claims.json) 和 [report_manifest.json](state/rounds/K000135/input/report_manifest.json) | 全部 41 条现行 Claim 的 ID、观点版本、摘要、类别及所绑定的报告版本。例如 `A-ADVISOR@8` 指向 `LEG-A-ADVISOR@7`，按该报告版本回读完整论证 |
| Claim 怎样进入派工 | K135 已保存的 Research [context.md](state/rounds/K000135/packets/research/context.md) 和 [manifest.json](state/rounds/K000135/packets/research/manifest.json) | `prepare-round` 生成快照。packet 将其登记为独立文件，续派时要求完整读取。两席遵守同样顺序，先从原件形成独立判断，再对照现行 Claim，Review 随后才看本轮 Research 稿。K135 已保存的只有 Research 派工与首读，最终对照尚无交付 |
| 按物理位置切出的原文 | K24 的 [thread.md](state/rounds/K000024/input/thread.md) 和 [thread.json](state/rounds/K000024/input/thread.json) | Markdown 有标题、正文与评论的块锚点，JSON 的 `blocks` 有字段、起止字符和原文 |
| 人读出的一段里有几层意思 | K24 的 [research.md](state/rounds/K000024/research.md#1-逐块恢复) | 评论 0004 的一个原文块被拆成三条作用链，分别是校内推免计分、外部考核中被提及、奖学金评价。拆解写在 `逐块恢复` 一节 |
| 一篇提交后的 Claim 变化 | K24 的 [decision.json](state/rounds/K000024/decision.json) 和 [receipt.json](state/rounds/K000024/receipt.json) | `claims` 修订 `A-AWARD-RECOGNITION` 和 `A-AWARD`，`reports` 指向两份报告正文。收据记录具体版本；`semantic_records` 为空，逐块拆解仍可在研究稿里读到 |
| 独立的逐块处置文件 | [预调查第 4 篇的 reading_disposition.json](pilot/articles/04/research_evidence/reading_disposition.json) | 237 条记录对应 1 个标题块、35 个正文块和 201 个评论块。每条有 `source_block`、摘录、处置说明和阅读标记。正式轮的数据工具没有同名或等价文件作为固定交付 |
| 正式入库的语义记录 | K134 的 [decision.json](state/rounds/K000134/decision.json) 和 [receipt.json](state/rounds/K000134/receipt.json) | 保存了 1 条语义并关联 3 个旧 Claim。`promotion_audit` 写了 `observation`，实际 `observations` 为空，收据也记 0 条。这条线索能经语义检索找回，Claim 的关联观察列表里看不到这一笔 |

决定如何更新已有 Claim 时，用三个不同的落库动作。新证据支持原判断且无需改正文时，把观察写入 `observations` 并在 `claims` 字段关联原 Claim ID。证据改变解释或适用条件时，用原 Claim ID 修订并按需绑定报告新版。现有 Claim 表达不了新认识时，新增 Claim 并绑定完整报告。语义有单独的 `semantic_records` 和引用关系，保留语义与修订 Claim 可以同轮发生。

仓库中还有各时期保存的额外文件。比如 K24 有 `node_status.json`、`drafts/`、`reports/`，K135 有 `dispatch.jsonl`、`research.first.md`、`research.reads.jsonl` 和 `main_review.md`。这些文件分别保存调用状态、草稿、论证、独立首读、检索记录和主控复核。按目录查某轮实物时，可以依次看 `input/`、`packets/`、两席研究交付和日志，再用 `decision.json` 与 `receipt.json` 区分本轮产物与实际入库对象。

## 5. 上下文到底怎样进入两个空白 Agent

### 5.1 组装器做的事

`knowledge.py packet` 转调 `packet.py build()`，按所选角色和阶段读取当前检出的文件，写入 `packets/角色/`。

| 产物 | 什么在里面 | 怎样使用 |
|---|---|---|
| `first_read.md` | 06/07 全文、共同方法、角色任务、认知入口、研究指南、本篇路径、独立原件检索入口、首读输出位置 | formal 的 article/revisit 新席先完整读取 |
| `context.md` | 同样的方法正文、续派阅读顺序、当前知识快照路径、输入清单、精确工具命令、输出约定；Review 另有 Research/草稿路径清单 | 同一席续派后完整读取 |
| `manifest.json` | 输入和提示词来源、路径、大小、版本摘要、延后读取的稿件索引等 | 留下这次组装来源；不是读懂或通过的证明 |

两份方法和共同材料对两席一致，角色任务不同。正式 packet 不把全部原文、全部语义或历史报告全文塞进一个提示消息。

### 5.2 共同注入的实际来源

| 来源文件 | 实际内容/作用 | Research | Review |
|---|---|---|---|
| `research/knowledge_transfer/07_Claim判断传承.md` | 七组坏/好对照、原因、迁移、自检、深层派工要求 | 全文 | 全文 |
| `research/knowledge_transfer/06_现实推断操作.md` | 现实生成、目标约束、竞争解释、条件补偿、选择过程、可见性 | 全文 | 全文 |
| `prompts/common.md` | 全读、跨篇搜证、分类检索、Claim 与论文的共同研究方法 | 全文 | 全文 |
| `prompts/researcher.md` | 完整研究、论文草稿、知识变化建议 | 全文 | 不作为角色正文 |
| `prompts/reviewer.md` | 独立重想、检查推断、补充与定稿 | 不作为角色正文 | 全文 |
| `cognition_packet.md` | 当前入口、知识使用和旧包隔离原则 | 全文 | 全文 |
| `context/RESEARCH_GUIDE.md` | 可迁移的阅读、推断、关联和交接方法 | 全文 | 全文 |

synthesis 另加 `prompts/synthesis.md`；pilot/promotion 换用对应角色任务。

### 5.3 谁真正调用模型

**Python 只生成文件。Main 调用原生工具，给新会话实际绝对路径；新席通过读文件，把其中正文载入自己的上下文。** 这不是 Python 自动设置了模型的 system prompt，也不是给一个路径就已经读完。

当前 `main_orchestrator.md` 要求新席不继承父会话历史，设置 `fork_turns=none`，配置写为 `gpt-6.3-astra / ultra`。实际工具调用能用什么参数、运行了什么模型，须以宿主记录为准。本文没有新发起模型调用。

```mermaid
sequenceDiagram
    participant M as Main
    participant P as Packet builder
    participant R as Research
    participant V as Review
    M->>P: Build Research packet
    P-->>M: first_read.md and context.md
    M->>R: Spawn fresh seat; read first_read.md
    R-->>M: research.first.md; return
    M->>R: Follow up same seat; read context.md
    R-->>M: research.md and paper drafts; complete
    M->>P: Build Review packet
    P-->>M: first_read.md and context.md
    M->>V: Spawn fresh seat; read first_read.md
    V-->>M: review.first.md; return
    M->>V: Follow up same seat; read context.md
    Note over V: Independent knowledge comparison first
    Note over V: Read Research draft afterwards
    V-->>M: review.md, decision.json and final papers
```

首次首读结束和同席续派，是 Main 按提示词执行的顺序。`packet.py` 同次已经生成两份文件；它不等待首读返回，也不自动调用 `followup_task`。

### 5.4 “隔离”的实际含义

formal packet 不内联旧稿，也不把其他席检索结果当首读输入。两席首读时只读本篇和全库原件，暂不打开旧知识或另一席文件；续派后才对照现行知识。Review 先留下自己的独立判断，最后才读本轮 Research。

这些主要是阅读顺序和派工约束。两席共享文件系统；`fork_turns=none` 隔离的是父对话历史，**不会自动撤销读取其他目录的文件权限**。执行是否遵守顺序，需要看真实派工与阅读记录。

07 还要求：若两席另开下级研究 Agent，应继续传递两份完整方法正文与当前材料。这里依靠上级实际派工，`packet.py` 不拦截或自动改写下级的调用。

依据：`packet.py:219` 的 `build()`，尤其 `:321` 后的 formal 阅读顺序、`:385` 后的方法组装和首读文件；`knowledge.py:1293` 后的 packet 转调。

## 6. Research 的完整任务

| 次序 | 研究动作 | 读取 | 写出 |
|---|---|---|---|
| 首读 | 按方法通读本篇全部材料，恢复主体、时点、行为、条件、反馈和结果 | `first_read.md`、`input.json`、`input/thread.md` | `research.first.md` |
| 首读搜证 | 用本篇提出的问题，自选日常表达和相反经历，在全库原件找可比较过程 | `read_ar search --scope source`，随后 `block`/`thread` | 首读中的证据和跨篇判断；查询日志 |
| 返回 | 把独立首读交给 Main，不提前决定本轮知识处置 | 首读稿 | 返回消息；Main 保存首读版本 |
| 同席续派 | 读续派包；完整读当前 Claim、报告和历史索引、类别路由，按问题展开语义和报告正文 | `context.md`、当前知识文件及查询工具 | 在根 `research.md` 保留首读并继续研究 |
| 跨篇论证 | 比较正反过程、条件差异、竞争解释，决定旧观点的复用、补证、修订或新建 | 原文、旧报告和具体版本 | 完整研究论证 |
| 写论文 | 为值得新建/修订的认识写充分展开的论文；继承仍有效的旧论据 | 研究证据 | `drafts/*.md`，在研究稿指明入口 |
| 逐条处置建议 | 对本轮每条新语义提出唯一处置及理由 | 本轮发现 | `research.md` 的 promotion audit 草案 |
| 完成交付 | 保留检查点开头，移除 in-progress，只在末行留一个 complete | 本轮根目录文件 | `research.md`、需要的草稿；停止写入 |

研究稿需要说明完整阅读处置、动态分类、实际检索、净增认识和后续入口。只说原帖缺少结果，不能代替在全库搜证；原帖只是提出问题时，可以用其他经历建立独立论证。

引用原文用 `[src:块ID]`，引用已提交报告用 `[report:报告ID@数字版本]`。同轮新报告别名在最终增量中使用。

Research 不执行 `round-commit`。根 `research.md` 是其交付，`packets/research/` 是只读派工目录。

## 7. Review 究竟看不看逻辑推断

**按现行角色任务，必须看，而且承担补充研究与最后定稿。** 这一职责不是检查 JSON 能否被解析。

| 阶段 | Review 要完成的实质工作 | 留在哪里 |
|---|---|---|
| 独立首读 | 不看 Research 答案，完整读本篇与评论；自选查询找正反经历，写最强候选和改判条件 | `review.first.md` |
| 同席续派后 | 核当前知识索引，自己查证和回读，先形成独立跨篇判断 | 将首读原文及独立判断保留在 `review.md` |
| 再看 Research | 比较事实、说话者、时点、项目、关卡、论证步骤与遗漏 | `review.md` 的逐项实质复核 |
| 挑战降级 | 不能只接受“未证因果→不作判断”；有范围的条件机制若已成立，主动修订/晋升 | 复核理由和最终处置 |
| 补充与纠错 | 搜漏掉的证据、反例和竞争解释；解释哪一步需改、为什么 | 完整复核与论文定稿 |
| 定稿 | 摘要和论文保持同一判断，继承有效旧论据，写净增量 | `decision.json`、`reports/*.md` 或确认采用 `drafts/*.md` |
| 作提交判断 | 说明推断是否成立、修改了什么、为何可提交、还存在什么未决 | `review.md`；不能只有一句“通过” |

Review 需要检查的逻辑包括：原文是否支持归因；不同人物/阶段有没有混淆；竞争解释为什么有强弱；是否把同一经历重复当支持；局部事实能否支持有条件的判断；反例会改变哪一段；摘要中的行动判断在论文里有没有证据链。

Review 不得改写 `research.md`。需要修正该研究稿时，由 Main 在同轮重新派 Research；Review 的纠正与论文定稿写在自己的交付中。若 Research 稿被重新改动，原 Review packet 记录的稿件版本也应与实际待复核版本重新对应，不能保留旧 manifest 假装复核了新版。

当前依据版本没有 K135 最终 Review 交付，因此“角色要求审逻辑”和“这轮已审完并放行”是两个不同事实。

依据：[reviewer.md](prompts/reviewer.md) 全文；`knowledge.py:695` 的 Research 不可覆盖核对。

## 8. Main 和外层观察者的边界

| 事项 | Main（流程内） | 外层观察者 |
|---|---|---|
| 读取方法、当前知识和本篇原件 | 必须 | 可以只读观察 |
| 派 Research、续派、等完成后派 Review | 负责 | 不代替空白 Main 派具体研究步骤 |
| 自己查可能改变判断的原件 | 当前 Main 提示词明确要求 | 不把查到的答案、案例、检索词送进运行 |
| 发现研究分歧 | 交 Review 回查、裁决、定稿 | 发现真实问题可停线并另查原因 |
| 改写两席研究结论 | 不覆盖 Review 定稿 | 不在独立运行中指导改稿 |
| 最终研究判断 | Review 定稿；Main 核交付和未决分歧 | 没有额外审批席位 |
| 提交、读回、保存 | Main 自行执行 | 可以保存 Git 运行证据 |

Main 提示词还要求亲读原文、两份独立判断、关键关联原件、旧报告、论文和 decision；在 `main_review.md` 记录具体依据、Review 的处理、未决问题和提交后的读回。实际派工保存在 `dispatch.jsonl`。

这解释了“Main 参与”和“外层把答案补给空白运行”的区别。独立运行允许流程内 Main 履行已经写明的职责；外层额外指导后，不能再把结果称为未受指导的空白成功。

## 9. 研究内容怎样变成正式数据

论文完整内容保存在 Markdown 和数据库报告正文；`decision.json` 是 **Review 定稿的本轮知识增量**。程序不会从 `research.md` 自己读懂并提取 Claim。

```mermaid
flowchart TD
    A["Research and Review: evidence and reasoning"] --> B["Review: final decision.json"]
    B --> C["round-commit: resolve IDs and versions"]
    C --> D["Categories and semantic links"]
    C --> E["Claims and exact report versions"]
    C --> F["Observations and Claim relations"]
    E --> G["Report dependencies and source citations"]
    D --> H["Next prepare-round: fresh knowledge snapshot"]
    F --> H
    G --> H
```

| decision 字段 | Agent 表达什么 | 程序写到哪里 | 关键传递规则 |
|---|---|---|---|
| `categories` | 新类别或现有类别修订 | `categories`、`category_history` | 旧 ID 修订；新建用 `@alias`；类别增量不自动给语义分类 |
| `reports` | 论文全文或文件路径 | `reports` 的新版本 | `file` 必须在本轮内；正文来源可为 `reports/` 或采纳的 `drafts/` |
| `claims` | 新观点或旧观点修订 | `claims` 的新版本、类别关联 | 新 Claim 必须绑定报告；旧 Claim 采用新版报告时须明确写出 `report` |
| `observations` | 补充事实、支持、反例或局部判断 | `observations`、类别和 Claim 关联 | 文本引用原文；写进论文不等于新增观察行 |
| `semantic_records` | 自然语义和开放 JSON 发现 | `semantic_records`、`semantic_links` | 每条写本条类别/原文/Claim/报告引用；按实际字段建立 links |
| `relations` | Claim 间的具体关系 | `relations` | from、to 为实际 ID 或本轮别名 |
| `promotion_audit` | 每条语义的最终处置与依据 | 本轮归档与 changes | 不是写一个 disposition 就自动建 Claim/观察 |
| `handoff` | 净增认识、后续线索和综合问题 | `rounds.handoff` | 保存并解析别名；当前 formal 准备不把自由文本 handoff 直接塞给下一席 |

普通语义处置可选 `new_claim`、`revise_claim`、`observation`、`keep_semantic`、`duplicate`。选择前必须做实质研究。选择 `new_claim` 还要在 `claims` 和 `reports` 写实际对象；选择 `observation` 还要写进 `observations`。

程序不会根据“文章很重要”自动产生报告，也不会根据 promotion audit 里的标签自动补齐知识对象。**只有写进最终增量、被提交的对象，才进入下一轮知识状态。**

strongest_judgment、机制、行动阈值、竞争解释、改判证据和边界是写作与复核要求；提交器没有以固定论文标题或这些字段给研究质量打分。

## 10. round-commit 内部按什么次序工作

入口：`knowledge.py:982 commit()` → `:1073 commit_new()`。

1. 读取 `input.json`、`research.md`、`review.md`、`decision.json` 和增量引用的论文文件；另归档 `drafts/**/*.md`，以及存在的 `experience.md`、`run_log.md`。
2. 核对目录位置、Research 开头与完成状态、Review 派发时的 Research 版本、kind/phase、数组结构、promotion audit 的规定格式等。
3. 计算本轮输入和归档内容的摘要，进入 `BEGIN IMMEDIATE` 写事务。
4. 若同一轮已经提交，完全相同的内容返回原收据；不同内容不能覆盖旧轮。
5. 新轮要求当前数据库最新轮仍等于 `input.base`，并核对新文章/复读/综合的队列与输入。
6. 为新增类别、报告、Claim 解析本轮别名并分配实际 ID；旧 ID 沿用。
7. 保存本轮归档与交接，写类别及历史，再写报告新版本。
8. 解析报告的 `[src:...]` 和 `[report:ID@版本]`，建立原文证据与报告依赖。
9. 写 Claim 新版本，绑定明确的报告版本；写观察及其类别/Claim 关联。
10. 写 semantic 原始 JSON，解析并建立 source/category/claim/report links；写 Claim 关系；保存 changes。
11. 事务成功后输出 `receipt.json`。写收据失败时，同内容重试可以从已提交记录恢复收据。

这一步的原子性保证一轮知识变更一起提交或回滚。**它不判断论证是否正确，也不会因为有 complete 标记就验证了全文阅读。**

`round-commit` 不执行 Git commit/push。数据库提交与仓库保存是两个动作。

### 报告和 Claim 版本怎样接续

| 情况 | Review 的增量 | 结果 |
|---|---|---|
| 只补一条佐证，旧摘要和论证仍适用 | 新 observation 关联旧 Claim | 旧 Claim/报告可不升版本 |
| 改变旧论证或适用条件 | 沿用报告 ID 写新版；必要时沿用 Claim ID 修订 | 历史版本保留 |
| 旧 Claim 应采用新版报告 | 在 Claim 增量明确写 report 为该报告 ID | 新 Claim 版本绑定新报告版本 |
| 只修订报告，没有修改 Claim 绑定 | 只有 reports 增量 | 现行 Claim 仍指向原先的精确版本；新版可在 unbound 中发现 |
| 旧观点不能表达新关系 | 本轮 @report、@claim，并相互绑定 | 新实际 ID 在 receipt.aliases 返回 |
| 新报告依赖旧报告 | 正文写 `[report:旧ID@数字版本]` | 旧论据可递归追溯；不会把旧正文自动复制进新稿 |

## 11. 第 n 篇怎样真正进入第 n+1 篇

必须把两个计数分开：

- `j`：正式完成的独立新文章数，即 `completed_articles`。
- `s`：已提交知识轮，即 `last_round`。

普通新文章提交后 `s→s+1` 且 `j→j+1`。复读、专题综合、历史晋升提交也会增加 `s`，但 `j` 不增加。K0 为第 0 轮，不计正式文章。

```mermaid
flowchart TD
    A["Committed knowledge K_s"] --> B["Main: prepare the next task"]
    B --> C["New input snapshot at base s"]
    C --> D["Research then Review"]
    D --> E["Main: round-commit"]
    E --> F["Committed knowledge K_s+1"]
    F --> G["Main: read back published objects"]
    G --> H{"More work authorized?"}
    H -->|"Yes: rebuild inputs from K_s+1"| B
    H -->|"No"| I["Save and stop"]
```

这里真正的滚雪球回路是：**本轮 Review 定稿 → decision 写清知识对象及关联 → 提交进数据库 → 下轮从更新后的数据库重新取快照 → 新两席再次查询全文、挑战和修订。**

不是把上一位 Research 的工作记忆复制给下一位，也不是只把一个“上一轮完成了”的消息传下去。

### 当前代码会自动传递什么，什么需主动查询

| 下轮需要的知识 | 自动准备 | Agent 仍要做 |
|---|---|---|
| 更新后的分类 | 完整词典和路由索引 | 按材料选相关/相邻类别 |
| 全部现行 Claim | 摘要、类别、报告精确版本 | 完整读索引，按实际问题读 Claim 和论文 |
| 全库语义 | ID/轮次/kind/status/类别索引 | 按问题查询语义正文，不能假定已经收到 436 条全文 |
| 新增观察 | 上轮 changes 有数量线索；观察仍在库中 | 用类别、关键词、Claim 关联或 observation 查询展开 |
| 新论文 | 报告版本索引 | `report ID@版本` 读取正文，`trace` 追原文 |
| 上轮已发布变化 | `previous.json`；最近文章变化另有 last_article | 按实际 ID 查新旧对象 |
| 上轮自由文本 handoff | 不自动传入正式 packet 的下一席 | Main 可读本轮归档；必要时通过 `round N` 查询，或据其中具体问题准备综合 |
| 上轮草稿、旧决定、审计 | 当前正式入口隔离 | 不作为新席的标准答案 |

依据：`prepare_round()` 的 `published()`、`write_current_claim_snapshot()`、`find()`、`claim_detail()`、`report_detail()`。

### 一直走到 2000 篇由谁循环

仓库没有一个已经在这里运行的 `for article in range(2000)` 模型工作器。**Main 根据提示词重复调用数据程序和原生 Agent 工具。** `prepare-round` 一次只准备一轮，`round-commit` 一次只提交一轮；二者都不启动下一篇。

Main 每次提交后读取 status：先服从本次暂停/数量授权，再判断是否继续。长期条件是 `completed_articles>=2000`，不能用 K 序号或语义数量代替。代码本身没有在 2000 处自动阻止再提交；`prepare-round` 的 `done` 表示当前可用文章队列耗尽，并不是“达到 2000”。

当前正式文章是 131，若以后继续授权到 2000，还需 1,869 篇新文章；130 篇待复读不抵这个数。按现有 2,234 篇、排除 14 篇预调查，正式队列共可容纳 2,220 篇；达到正式 2000 不表示全部原件均已正式轮读，仍有 220 篇队列余量。跨篇定向查过某篇，也不自动计为其已正式完成。

## 12. 全库检索实际怎样工作

`knowledge.py:711 find()` 实现 SQL 字面子串检索，不是向量召回、语义分词器或自动理解模型。

| 接口 | 搜什么 | 返回之后还需做什么 |
|---|---|---|
| `search ... --scope source` | 全库原文块，不限于已处理文章 | 读 block，再读 thread 的前后文和评论 |
| `--scope author` | 来源原始元数据 | 从实际 author_key_hash 找候选，凭正文确认人和事件 |
| `--scope claim` | 现行 Claim 标题/摘要 | 读完整 Claim、准确报告版本和底层证据 |
| `--scope report` | 报告标题/全文；是否带类别会影响版本集合 | 用 report 回读准确版本，不能只用片段 |
| `--scope observation` | 已提交观察 | 看其原文、类别和关联观点 |
| `--scope semantic` | kind、text 和保留 JSON | 用语义 ID + seq 回读完整记录及 links |

`词甲|词乙` 为 OR；重复 `--also` 表示每组至少命中一个词。source 是同一原文块内满足各组；一段经历跨块分布时可能漏掉，所以 Agent 要拆查并追整串。类别筛选用于 Claim/report/observation/semantic，不用于 source/author。

默认每页 20、最多 500；Agent 应按具体问题收窄和分页，自己变换人物、动作和相反结果的自然说法。没有命中不能直接宣布不存在。

packet 为每席给出 `read_ar()` shell 函数，实际调用 `knowledge.py --db ... --read-log 本席.reads.jsonl`。日志保存成功返回的请求、定位和当时库轮次，不保存全部正文，也不证明 Agent 已读懂。绕过该入口的文件阅读或网络检索不会自动记在这份日志中。

## 13. 专题综合、预调查和历史晋升在哪里

| 阶段 | 入口和输入 | 两席提示词 | 提交与去向 |
|---|---|---|---|
| 当前 article/revisit | `prepare-round`，本篇和当前知识 | common + researcher/reviewer；有 first_read 和 context 两段 | `round-commit`，再由 Main 选下一任务 |
| 专题综合 | `prepare-round --question ... --reports ID@版本 ...`，写 `input/reports/001.md` 等 | 正式角色 + synthesis；使用 context，不生成文章版 first_read | 提交增加 K；不增加正式文章，回文章队列 |
| 历史预调查 | `prepare-pilot`，逐篇真实样本与前篇已复核类别草案 | pilot_research/pilot_review | 每篇先保存文件，最后汇合两席 `pilot-commit` 为 K0 |
| 历史晋升 | `prepare-promotion --from-seq ... --to-seq ...`，指定语义与现行 Claim | claim_research/claim_review | `round-commit`，不增加文章数 |

专题综合按具体问题触发，不是每十篇固定插入。每十篇是 Main 方法重读周期。当前已有 K0 与晋升记录，正式入口明确不要重复初始化、重做预调查或补跑晋升。

历史 pilot 的 `previous-run` 确实复制前篇稿件与 decision 来接类别草案；这是预调查机制。当前正式 prepare 不复制旧稿。不能把两种流程混称为“每篇都会读旧 Research 包”。

## 14. 长程运行、压缩和中断怎样恢复

### 14.1 Main 的重读

`refresh_context.py` 读取实时 status、现行 Claim 索引、最近十个知识轮变化和十份现行文件全文，生成一份 JSON 与同名 Markdown。Main 必须再完整读 `read_now` 指向的 Markdown。

| 时点 | Main 要调用 | 实际作用 |
|---|---|---|
| 首次启动 | `refresh_context.py --reason startup` | 组装当前状态与方法全文 |
| 十个文章工作单元后 | `--reason periodic` | 重新读当前方法和知识变化 |
| 上下文压缩、重启、换人 | `--reason resume` | 从持久状态恢复任务、角色和停止点 |

十份全文为：`RUN_A.md`、`DATA_TOOLS.md`、main_orchestrator/common/researcher/reviewer 四份提示词、06、07、`cognition_packet.md`、`RESEARCH_GUIDE.md`。

周期按 `reading_progress.units`：从计划 `after` 起算，article/revisit 各算一个工作单元；synthesis/promotion 不算。源码 `refresh_due` 只是非零整十的提示，`refresh_context.py` 不写“已经阅读完成”的库状态，也不自动唤醒 Main。JSON 中“最近十轮”统计的是知识轮，不保证正好十篇文章。

### 14.2 从实际文件恢复

| 当前状态 | 现行恢复动作 |
|---|---|
| 已提交 | 数据库与收据为准；有继续授权才准备下一轮 |
| 已准备、Research 未结束 | 保留本轮，核真实节点和文件，续原角色 |
| Research 首读已返回 | 续同一 Research 席读 context，完成研究 |
| Research 已完成 | 生成 Review packet，开新的独立 Review |
| Review 首读已返回 | 续同一 Review 席，先旧知对照，再看 Research |
| Review 已完成 | Main 核交付、把未决分歧交 Review，之后提交、读回、保存 |
| 进程已不在 | 不能把历史会话 ID 当在线；按宿主真实能力重新接续并记录上下文范围 |
| 目录或机器搬迁 | 以当前根目录重设路径；未开始/待续派的 packet 重新组装，已完成 packet 留作原始证据 |

已有准备目录不能重跑 prepare 覆盖；旧目录若缺 Research 检查点，用 `bootstrap-research --run` 补可恢复入口。发现受污染的未提交现场，不能悄悄改成一次独立成功；具体重做另按已查明的问题和当前授权处理。

### 14.3 三种保存不能混淆

| 保存 | 包含什么 | 不自动包含什么 |
|---|---|---|
| 数据库 round-commit | 正式知识、本轮 input、选定交付和论文原稿 | 所有宿主调用日志、全部 packets、独立 first 文件、reads 日志和 main_review |
| `backup` / `export` | 一致 SQLite 快照 / Markdown、JSON、报告版本、引用原文和轮归档 | 未提交的工作树全部内容 |
| Git checkpoint | 明确选中并实际提交推送的数据库、轮目录、日志和其他文件 | 未纳入保存范围的文件；也不续命 Agent 进程 |

因此，未提交稿、packet、`dispatch.jsonl`、两席 `.first.md`、`.reads.jsonl`、`main_review.md` 需要随轮目录另行保存。数据库归档中没有它们，不等于文件不存在；有数据库备份也不等于这些运行证据已经全部保存。

## 15. 必须明示的代码与文字边界

以下是从当前实现直接读出的事实；不是本次新设的验收或阻断规则，也没有在本轮据此改代码。

| 位置 | 文字要求/容易产生的理解 | 当前源码实际做到哪里 |
|---|---|---|
| `graph.json` | 图会自动执行整个研究 | 是节点契约；当前数据 CLI 没有解析并运行图，Main 执行调度 |
| `packet.py` | 生成包就已把上下文交给模型 | 文件已组装；原生派发和实际完整阅读由 Main 与席位完成 |
| `first_read.md` | 独立首读先返回才能看到下一阶段 | 两份包已同时写出；等待返回和后续阅读顺序是提示词约束，不是文件权限封锁 |
| Review packet | 程序确认了 Research 研究质量 | 它核非空、状态标记、前缀与引用等；判断仍由 Review 完成 |
| `round-commit` | 一提交就证明 Review 已独立审完 | 没有读懂证据的程序，也不凭真实原生会话状态确认 Review 已放行；需 Agent 实际交付 |
| 普通轮 promotion audit | 程序逐一确认所有语义都被审了 | 当前校验格式、标签、重复和非空依据；仅 promotion 专门轮比较完整 scoped ID 集，普通轮没有把 seen 与实际新 semantic IDs 作完整集合相等核对 |
| audit 的 `observation` / `new_claim` | 一个处置标签会生成对应知识 | 不会；相应 observations/claims/reports 增量必须实际存在；合理性由 Agent 逐项核对 |
| 类别 | 顶层 categories 就会给所有语义归类 | 顶层改词典；逐条语义 categories 建链接。另可继承明确对应单条记录的 audit.categories，不能从关键词自动推断 |
| handoff | 所有接续文字每轮自动进入下一席 | 正式 prepare 只传已发布变化索引；自由文本 handoff 保存于库，需 Main 读取/明确调用 |
| 十篇重读 | 程序到点自动重读并重启 Main | 只提供提示与组装器；Main 实际执行、阅读和记录 |
| 2000 目标 | 数据程序保证在 2000 自动停 | 当前是 Main 的授权与计数规则；数据工具只保证单轮和队列逻辑 |
| 历史地基入口 | 所有地方都按同一套先决条件开跑 | `START_WORK.md` 仍写检查 foundation gate；代码仅在 base==0 的文章准备分支调用两项历史 gate，当前 base134 不走；RUN_A 明确沿现有状态接续 |
| 工具说明 | packet 只读文件、不连接数据库 | `DATA_TOOLS.md`/模块开头仍有此说法，但 Review/formal 或 synthesis 的引用检查实际只读连接 SQLite |
| 工作区说明 | 正式 prepare 能把上一轮原稿恢复进新 input/previous | `WORKSPACE.md` 仍有此旧说法；当前 formal 代码只传已发布索引，pilot 才明确复制前篇稿件 |
| 当前范围 | 旧文还写“一轮空白验证”或“直接跑 2000” | 用户本次要求先停下看完整流程；当前暂停覆盖这些旧范围 |

这张表意味着：**不能从“程序通过”推出“整条认知与研究链已正确工作”。** 同样，不能因为某一步主要由 Agent 按提示词执行，就把它描述成仓库里完全没有设计。

后续讨论应逐条确定：哪些职责保留给 Agent，哪些文件应传递，哪些旧说明应统一。本文先把现有图和每条连接摆清楚，没有把讨论中的方案提前写进执行代码。

## 16. 现有命令如何首尾相接

以下仅为现有流程的命令索引。当前暂停，不执行研究推进。

```sh
AR_REPO="$(pwd -P)"
AR_DIR="$AR_REPO/research/A_rolling"
AR_DB="$AR_DIR/state/knowledge.sqlite"

# Main 恢复后：组装，再亲自读取 read_now。
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" status
python3 "$AR_DIR/refresh_context.py" --db "$AR_DB" --reason resume

# 仅在已获继续授权、且没有待续接的本轮目录时准备。
AR_SEQ="$(python3 "$AR_DIR/knowledge.py" --db "$AR_DB" status | python3 -c 'import json,sys; print(json.load(sys.stdin)["last_round"]+1)')"
AR_RUN="$AR_DIR/state/rounds/$(printf 'K%06d' "$AR_SEQ")"
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" prepare-round --out "$AR_RUN"
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" packet \
  --repo "$AR_REPO" --run "$AR_RUN" --role research --stage formal \
  --out "$AR_RUN/packets/research"

# 此处是宿主原生调用，不是一个缺省自动执行的 Python 步骤：
# 新 Research -> 读 first_read.md -> 首读返回 -> 同席读 context.md -> 研究完成。

python3 "$AR_DIR/knowledge.py" --db "$AR_DB" packet \
  --repo "$AR_REPO" --run "$AR_RUN" --role review --stage formal \
  --out "$AR_RUN/packets/review"

# 新 Review -> 独立首读返回 -> 同席旧知对照 -> 再读 Research -> 定稿。
# Main 亲读交付；分歧交 Review；定稿且无未决分歧才提交。

python3 "$AR_DIR/knowledge.py" --db "$AR_DB" round-commit --run "$AR_RUN"
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" status

# Main 按 receipt 的实际 ID/版本，用 claim/report/trace/search 读回。
# 有授权余量才重新计算 AR_SEQ，并从最新数据库准备下一轮。
```

保存使用 `knowledge.py backup --out 新文件.sqlite`、`export --out 目录`；Git 资产由 `work.py checkpoint 明确路径 -m '说明'` 调 `tools/checkpoint.py` 保存推送。Token 文件只用于 Git 认证，不进入研究 packet 或仓库内容。

## 17. 程序与提示词的逐项索引

| 文件/函数 | 本文对应的连接 |
|---|---|
| 根 `work.py:469 open_repo()` | 打开正确分支、认证和按需取文件；它不自动阅读 AGENTS，不启动 A 研究 |
| 根 `AGENTS.md`、`RUN_A.md` | 当前范围、角色边界、启动与停止 |
| `graph.json`、`GRAPH.md` | Main 要执行的节点/边契约与说明 |
| `refresh_context.py:17 CANONICAL`、`:34 main()` | Main 的十份全文和实时状态组装 |
| `knowledge.py:62 chunks()`、`:84 init()` | 历史语料导入与原文定位，不在日常循环重复运行 |
| `knowledge.py:297 reading_progress()`、`:317 status()` | 重读队列、工作单元、计数 |
| `knowledge.py:433 next_article()` | 下一篇尚未正式完成、排除预调查样本的原文 |
| `knowledge.py:496 write_current_claim_snapshot()` | 每轮现行 Claim、报告版本、语义索引 |
| `knowledge.py:595 prepare_round()` | 正式任务选择、输入文件、已发布变化索引 |
| `knowledge.py:651 bootstrap_research_checkpoint()` | 根研究稿的可恢复起点 |
| `packet.py:219 build()` | 本轮角色/阶段、方法全文、文件与两段上下文 |
| `prompts/common.md`、`researcher.md`、`reviewer.md` | 完整研究与实质复核 |
| `prompts/main_orchestrator.md` | 原生派工、同席续派、Main 核对、提交读回 |
| `knowledge.py:711 find()` | 字面检索及类别过滤 |
| `knowledge.py:773 claim_detail()`、`:788 report_detail()`、`:869 semantic_detail()` | 从索引到对象全文 |
| `knowledge.py:825 semantic_references()` | 逐条语义的持久检索链接 |
| `knowledge.py:932 read_artifacts()` | 实际进入数据库归档的文件集合 |
| `knowledge.py:982 commit()`、`:1073 commit_new()` | 本轮持久化、版本、别名、引用、事务和收据 |
| `knowledge.py:1172 trace()` | 从报告依赖递归定位到底层原文块 |
| `knowledge.py:1183 backup()`、`:1204 export()` | 快照与阅读导出 |
| `schema.sql` | 表、键、外键、现行版本视图 |
| `work.py:781` 后 checkpoint 分派、`tools/checkpoint.py:315 locked_save()` | 数据库和运行文件的 Git 提交推送 |

`tools/college_research.py` 等旧控制面仍在仓库，但当前 `RUN_A.md` 的正式链调用 `knowledge.py/packet.py/refresh_context.py`；不能把另一套 `run plan/run packet` 的能力自动算作当前 A 链已经调用。

### 固定版本源码入口

- [RUN_A.md](https://github.com/SOMEBODYJUN/co-work-anl/blob/e13836181c48063a2c6af2bf8b97661ade0d7a82/RUN_A.md)
- [research/A_rolling/knowledge.py](https://github.com/SOMEBODYJUN/co-work-anl/blob/e13836181c48063a2c6af2bf8b97661ade0d7a82/research/A_rolling/knowledge.py)
- [research/A_rolling/packet.py](https://github.com/SOMEBODYJUN/co-work-anl/blob/e13836181c48063a2c6af2bf8b97661ade0d7a82/research/A_rolling/packet.py)
- [research/A_rolling/refresh_context.py](https://github.com/SOMEBODYJUN/co-work-anl/blob/e13836181c48063a2c6af2bf8b97661ade0d7a82/research/A_rolling/refresh_context.py)
- [research/A_rolling/graph.json](https://github.com/SOMEBODYJUN/co-work-anl/blob/e13836181c48063a2c6af2bf8b97661ade0d7a82/research/A_rolling/graph.json)
- [research/A_rolling/prompts/main_orchestrator.md](https://github.com/SOMEBODYJUN/co-work-anl/blob/e13836181c48063a2c6af2bf8b97661ade0d7a82/research/A_rolling/prompts/main_orchestrator.md)
- [research/A_rolling/prompts/common.md](https://github.com/SOMEBODYJUN/co-work-anl/blob/e13836181c48063a2c6af2bf8b97661ade0d7a82/research/A_rolling/prompts/common.md)
- [research/A_rolling/prompts/researcher.md](https://github.com/SOMEBODYJUN/co-work-anl/blob/e13836181c48063a2c6af2bf8b97661ade0d7a82/research/A_rolling/prompts/researcher.md)
- [research/A_rolling/prompts/reviewer.md](https://github.com/SOMEBODYJUN/co-work-anl/blob/e13836181c48063a2c6af2bf8b97661ade0d7a82/research/A_rolling/prompts/reviewer.md)
- [research/A_rolling/schema.sql](https://github.com/SOMEBODYJUN/co-work-anl/blob/e13836181c48063a2c6af2bf8b97661ade0d7a82/research/A_rolling/schema.sql)

## 附录：现行 20 类的名称

它们是由研究维护的检索目录，不是 20 个词，也不是永远固定的 20 个字段。完整定义和边界在生产库及每轮 `input/categories.json`。

| 类别 ID | 名称 |
|---|---|
| CAT-000001 | 阶段背景、既往经历与推荐资格 |
| CAT-000002 | 筛选关卡与机会状态 |
| CAT-000003 | 教师、转介者与招生方的接触、表态及权限 |
| CAT-000004 | 考核内容、作答与现场反馈 |
| CAT-000005 | 经历与评价要求的匹配及其解释 |
| CAT-000006 | 资格条件、认定排序与筛选解释 |
| CAT-000007 | 名额、批次、时点与竞争条件 |
| CAT-000008 | 目标选择、投递组合、可接受条件与退出 |
| CAT-000009 | 专业、学位、科目组合与培养路径 |
| CAT-000010 | 申请、备考与培养信息的需求和确认 |
| CAT-000011 | 准备内容、学习资源与调整 |
| CAT-000012 | 来源生产、叙述目的与跨帖关系 |
| CAT-000013 | 总分、单科门槛与科目投入 |
| CAT-000014 | 申请与备考条件、身心状态与持续行动 |
| CAT-000015 | 研究指导、反馈与自主行动 |
| CAT-000016 | 培养任务、报酬与发展自主权 |
| CAT-000017 | 培养资源、外部转介与支持兑现 |
| CAT-000018 | 同伴竞争、信息互动与争议应对 |
| CAT-000019 | 就学费用、资助与时间成本 |
| CAT-000020 | 教育规模、收费与组织激励解释 |

## 本次交付边界

完成：依据仓库当前源码、实际提示词和生产状态，把输入、派工、研究、复核、落库、继承、重读、恢复及 2000 篇停止条件对应到了程序与文件，并明示代码和文字不一致处。

未做：本轮没有继续 K135、没有启动 Research/Review、没有重跑空白验证或质量测试、没有改写研究结论、没有修改执行代码，也没有把流程图当作修复成功的证明。

下一步应以本文逐条讨论和统一流程；在用户恢复研究推进前，保持当前生产断点。

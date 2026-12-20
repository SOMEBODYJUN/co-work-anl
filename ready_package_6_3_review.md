# A Rolling Ready package 接入前审查（6.3 Astra Ultra）

审查对象是当前上传并解压的 `A_Rolling_Ready/`，目标是把正式 A 工作室接入仓库，保留 K0 生产起点和 K7 隔离验收证据，使新的空白会话只读包内入口即可接续。本审查只做接入前验证，没有派发任何正式 Article、没有调用 Research/Review 子席，也没有向生产库提交内容。

## 结论

**可以接入仓库，未发现会阻断“Article N → Research → Review → round-commit → 下一篇”长期接续的最小工程问题。** 包内入口、图编排、数据工具、生产 K0、验证 K7 与上下文组装可以协同工作。此次没有修改成品包，也没有重做预调查。

## 用户要求后的两项最小接续修正

原审查确认的是成品包原有语义：预调查样本仍会留在正式队列、语义记录按需查询。用户明确要求把 14 篇预调查作为已经完成的 K0 初始认知，且首轮必须完整读取 Review 后语义与旧 A 正式观点，因此随后只做了三项局部修正：正式队列从已提交 pilot round 的 14 个文章 ID 排除；K0 后首个正式轮生成完整 `input/k0_semantic_records.json`；同一首轮再生成现有 39 个 current claims、39 份当前报告和 86 个历史版本清单。Research 先读这些底座，Review 先独立读当前原文并写首读，再读语义与现有 Claim/Report，之后才打开 Research 稿。没有重新从269条语义生成Claim，没有改数据库 schema，没有重做预调查，也没有启动正式文章。

修正后的生产库仍为 K0，`next_article()` 实测返回 `TI-04B392185D`，不属于 14 个预调查 ID；首轮语义快照实测 269 条。27 项回归测试、交付哈希审计、引用审计和文档链接审计通过。

随后完成的 K0 地基双席审查保存在 [`research/A_rolling/foundation_audit/research.md`](research/A_rolling/foundation_audit/research.md) 和 [`research/A_rolling/foundation_audit/review.md`](research/A_rolling/foundation_audit/review.md)。Walker Review 明确把第一篇正式文章闸门置为 blocked：22 条 open 语义缺少 `evidence_status`，13 个继承 Claim 尚无显式 K0 语义接续登记。未完成这两项前，不得启动正式文章。

有三项需要在接入时保持清楚的边界，均不是当前运行阻断：

1. 生产数据库和历史证据中的 `origin`、`folder`、验收 checkout 记录保留了生成时的旧绝对路径。这些是历史来源/运行证据字段，工具不会用它们作为新 packet 的工作根。新 packet 从当前 `pwd -P` 计算所有派工路径。不要把历史绝对路径当作当前入口。
2. 包内 `context/archives_manifest.json` 明确声明 03《101项历史具体教训》和 04《历史复盘原文选录》没有在本包内完整恢复。当前 `RESEARCH_GUIDE.md`、01/02/05/06 与实践归档已作为首读入口，packet 不引用这两份缺失文件，因此不会阻断运行。目标仓库已有完整 `research/knowledge_transfer/03...`、`04...` 时应继续保留，不能删除。
3. 目标是 2000 篇，语料队列有 2234 篇。这是 `RUN_A.md` 明确的执行范围，不是队列错误。若以后要跑全量，另行把停止条件改为 2234，当前接入不改。

## 1. 逐篇图编排是否真实成立

`graph.json` 的 formal 图是单篇串行链：

- `prepare-round` 生成一篇未提交文章的完整标题、正文、全部评论、类别快照和上一轮交接。
- 新 Research 会话读取 `packets/research/context.md`，写 `research.md`，必要时写 `drafts/`。
- Research 完成后，才允许生成 Review packet。Review 会话先独立读取原文并记录首读，再打开 Research 稿，写 `review.md`、`decision.json` 和必要的 `reports/`。
- `round-commit` 事务提交当前两席成果，成功后才进入下一篇。
- 具体跨论文问题才走 synthesis 子路径，综合增加 K 序号但不增加 `completed_articles`，提交后回到文章队列。

`RUN_A.md`、`START_WORK.md`、`GRAPH.md`、`graph.json`、`prompts/main_orchestrator.md` 这五处的先后关系一致。验证库的实际链也与此相符：K1–K5 为逐篇文章，K6 为综合，K7 回到第六篇文章。没有把“批次”作为文章提交单位。

## 2. 生产 K0、验证 K7 与历史资产

### 生产库

`research/A_rolling/state/knowledge.sqlite`：

- `last_round = 0`
- `completed_articles = 0`
- 2234 篇文章、6254 条评论、13957 个原文块
- 20 个类别、269 条开放研究记录、39 个现行观点、86 个报告版本
- `PRAGMA integrity_check = ok`
- 外键违规为 0
- 只有 `seq=0, kind=pilot` 的 K0 轮

生产库与 `checkpoints/K0_20261219T192228Z/knowledge.sqlite` 的状态、表行数及内容一致。快照文件的 SQLite 内部 `schema_version` header 与当前库不同，这是备份时点的内部 schema cookie 差异，不是用户数据或工具 `user_version` 差异。K0 `backup.json` 与快照 SHA-256 一致。

### 验证库

`research/A_rolling/validation/knowledge.sqlite`：

- `last_round = 7`
- `completed_articles = 6`
- K1–K5 文章、K6 综合、K7 文章
- 285 条开放研究记录、41 个现行观点、89 个报告版本
- 2234/6254/13957 的来源底座与生产库相同
- `PRAGMA integrity_check = ok`
- 外键违规为 0

`state/rounds/` 当前没有正式轮目录，`validation/rounds/` 有 K000001–K000007。两份数据库是独立文件，没有 symlink、WAL 或 SHM 旁路文件。正式入口明确禁止把验证库当生产起点。

### 历史资产

K0 预调查逐篇成果在 `research/A_rolling/pilot/`。历史认知正文和索引在 `research/A_rolling/context/`。A01 及机制卡原件在 `research/next_stage/A01/` 与 `research/A/v5_p2/research/mechanism_cards.jsonl`。包内 `SHA256SUMS` 逐项核对无缺失、无哈希错误。

## 3. 空白会话仅读包能否继续

在包根执行 `RUN_A.md` 的第一组只读命令，能得到 K0 状态。之后 `prepare-round --out` 选择队列第一篇 `TI-04B392185D`，而不是误取验证库的第七篇。接着以当前包根显式生成 Research packet，实际试验得到：

- packet 的 `repo`、`run`、`database` 都指向当前包的绝对路径。
- packet 内联当前提示词和 `RESEARCH_GUIDE.md`，并列出包内归档的真实路径与哈希。
- packet 的查询命令使用当前包根和当前数据库，不使用数据库历史 `origin`。
- Review packet 在非空 `research.md` 出现前会明确失败，避免 Review 越过 Research。

将整个包复制到另一目录后重复 `status → prepare-round → Research packet`，新 packet 仍只出现新目录路径，旧包路径不进入新 context。这证明空白会话接续依赖文件和数据库，而不是依赖原会话记忆或旧绝对路径。

必须保持的接续规则是：搬迁后重新生成尚未派发节点的 packet，当前轮正在写入时保留原轮目录；不能直接复用搬迁前 packet 中的绝对路径。

## 4. 最小问题判断

### 不需要改动的项目

- 不需要重写图，不需要将流程改成批量处理。
- 不需要把 Research 和 Review 合并。
- 不需要把 K7 验收内容合并进 K0 生产库。
- 不需要改数据库 schema 或新增 API。
- 不需要重新运行预调查。
- 不需要在此轮创建第一篇正式研究目录。

### 记录但不修复的边界

- 证据 JSON/JSONL 内的旧绝对路径是历史真实性记录，批量替换会破坏其来源语义和既有 `SHA256SUMS`，因此保持原样。
- `verify_delivery.py` 报告两条 `artifact_events_without_fork_metadata`，对应已归档的第五篇 Review 首读披露和失败尝试归档；该审计仍以退出码 0 通过，`packet_hash_errors`、`output_hash_errors`、`fork_errors`、`delivery_binding_errors`、`role_sequence_errors`、`cross_round_sequence_errors` 均为空。它们不是当前正式接续故障。
- 03/04 历史全文缺失已在包内明确披露。当前 packet 不把它们当必需依赖，不生成虚构占位文件。

## 5. 实际执行的只读核对

在包根执行并通过：

```sh
python3 research/A_rolling/knowledge.py --db research/A_rolling/state/knowledge.sqlite status
python3 research/A_rolling/knowledge.py --db research/A_rolling/validation/knowledge.sqlite status
python3 research/A_rolling/audit/verify_delivery.py
python3 research/A_rolling/audit/verify_references.py
python3 research/A_rolling/audit/verify_document_links.py
python3 -m unittest discover -s research/A_rolling/tests -v
```

结果为：26 项工程测试全部通过，交付审计通过，正式采纳引用审计无错误，当前 Markdown 本地链接 94/94 有效。另实际在 K0 生产库上执行了只读 `prepare-round` 与 Research packet 组装并清理了试验目录，没有启动 Research、Review 或 `round-commit`。

## 接入时给 Main 的唯一入口

把包整体放入目标仓库，以包根为工作目录，交给 Main 读取 [RUN_A.md](RUN_A.md)。先执行 status，只使用 `research/A_rolling/state/knowledge.sqlite`。看到 K0 后直接准备正式第一篇，按一篇一提交的图编排推进。`research/A_rolling/validation/` 只作为验收证据保留，不进入生产任务。

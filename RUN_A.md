# 启动 A 正式研究

## 当前接续状态（2026-12-22）

已核实生产状态为 **K134 / 131 篇正式文章**。K85–K134 的 50 篇已逐篇入库；该批新增 50 条 semantic、1 条正式 observation，未新增或修订 Claim，未新增 report。文章数和文件完成标记不能代替研究质量与实际独立调度验收。

本轮发现的刷新时序、传承回执兼容放行、历史 packet 缺失及可推断关系遗漏，见 [接续核查](research/A_rolling/audit/resume_verification_20261222/README.md)。当前先完成根因修复、影响范围回查，再让空白 `gpt-6.3-astra / ultra` Main 自行开 Research/Review，做用户本轮要求的两轮真实验证；观察者不代做语义研究。修复和验证前不继续 K135。保留已有产物与数据库历史，用新版本纠正。这份状态说明和只读审阅均不算已修复或已通过两轮验证。

下文保留长期目标与正常运行说明，接续顺序以上述当前状态为准。

## 交给 Main 的任务

从本包生产知识库的已提交状态接续 A 研究，将正式完成文章数推进到 **2000 篇**。包内共有 2234 篇可用文章；每个研究单元包含一篇标题、正文及全部已采集评论。以 `status.completed_articles` 作为进度和停止条件，专题综合与预调查不计入文章数。

按 `research/A_rolling/graph.json` 和 `research/A_rolling/prompts/main_orchestrator.md` 使用宿主原生子 Agent 编排。每一轮依次执行 **准备 → Research → Review → 提交**。Research 和 Review 都新建会话；宿主提供 `fork_turns` 参数时传 `none`。每次派工前，Main 还必须读取 `research/knowledge_transfer/06_现实推断操作.md` 和 `research/knowledge_transfer/07_Claim判断传承.md`，确认 packet 已内联这两份全文。Main、Research、Review 开启任何 subagent/subsubagent 时，必须把两份正文原样递归传入下一级任务，不能只交路径或摘要。每次派工只交付本轮角色、packet 的实际绝对路径和交付位置，背景由 packet 与包内入口读取。Research 完成后再派发 Review；当前轮成功提交后，再准备下一篇。B 保持暂停。

Research 和 Review seat 都采用两阶段启动。先发短启动任务，让 seat 立即在根目录写首个 checkpoint 并回报 startup ack，Main 看到文件实际变化后再发完整 packet 和研究任务。启动窗口内无首写就停止、归档诊断并修派工时序，不能让 seat 长时间空转。

Review 先独立阅读原始输入，在 `review.md` 留下关键理解，再打开 Research 稿及草稿，复核、深化并写出最终增量。Main 准备文件和提交成果，不代替两席作语义研究。

## 1. 确认生产起点

在包含本文件的包根目录执行：

```sh
AR_REPO="$(pwd -P)"
AR_DIR="$AR_REPO/research/A_rolling"
AR_DB="$AR_DIR/state/knowledge.sqlite"
AR_TARGET_ARTICLES=2000
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" status
```

接手时生产库应已提交 K0。按实际返回接续：

| 状态 | Main 的下一步 |
|---|---|
| `last_round = 0`、`completed_articles = 0` | 从第一篇正式文章开始 |
| `last_round > 0`、`completed_articles < 2000` | 先核对已有轮目录，再从当前断点接续 |
| `completed_articles >= 2000` | 保存快照、导出并报告本次范围完成 |
| 数据库缺失或 `last_round = -1` | 核对是否使用了完整包和正确生产路径；从空库建立 K0 的步骤见 `research/A_rolling/START_WORK.md` |

已有 K0 时先完成 `research/A_rolling/foundation_audit/foundation_gate.json` 指定的地基验收；还必须完成一次可审计的 Claim 晋升轮，把正式文章轮次中的开放语义逐条判定为新 Claim、旧 Claim 修订、观察、继续开放或重复，并补齐现有 Claim 的类别链接。闸门为 blocked 时禁止准备第一篇正式文章。晋升轮接受后，才进入正式阶段，无需再运行 `init` 或预调查。K0 汇合中已完整读取、复核并提交的 14 个预调查样本已经作为初始认知使用，正式队列会自动排除这 14 个样本，不再重复研究。生产库同时保留旧 A 已有的 39 个 current claims 及其 39 份当前报告；晋升轮完成后以新版本接续，不把验证库悄悄混入生产。`completed_articles` 只统计 K0 之后新完成的正式文章；目标 2000 指新增正式文章数。首轮 `prepare-round` 会生成 `input/k0_semantic_records.json`、`input/k0_claims.json`、报告 ID/版本清单和历史版本清单；Research 和 Review 必须完整读取语义与 Claim 索引，报告正文按问题和 ID@版本按需回查，不一次性加载全部报告。

生产数据库固定为 `research/A_rolling/state/knowledge.sqlite`。`research/A_rolling/validation/knowledge.sqlite` 和 `validation/rounds/` 保存隔离验证成果，不作为本次生产起点，也不计入正式完成数。历史导入观点的数量同样不代表正式文章进度。

## 2. 准备当前正式文章

当 `completed_articles < 2000` 时，计算下一知识轮的目录。K 序号包含文章轮和综合轮，因此单独使用文章计数判断目标是否完成。

```sh
AR_SEQ="$(python3 "$AR_DIR/knowledge.py" --db "$AR_DB" status | python3 -c 'import json,sys; print(json.load(sys.stdin)["last_round"] + 1)')"
AR_RUN="$AR_DIR/state/rounds/$(printf 'K%06d' "$AR_SEQ")"
```

若该目录已存在，先按下方“断点接续”处理。只有新轮目录尚未建立时执行：

```sh
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" prepare-round --out "$AR_RUN"
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" packet \
  --repo "$AR_REPO" --run "$AR_RUN" --role research --stage formal \
  --out "$AR_RUN/packets/research"
```

`prepare-round` 自动选择下一篇尚未正式提交的文章，并准备完整原文、当前分类、上一轮交接与原稿。`--thread` 仅可指定队列中的同一篇，不能用于跳过前面的文章。

通过宿主真实提供的原生调用接口启动 Research，将 `$AR_RUN/packets/research/context.md` 展开成实际绝对路径传入。要求读取 packet 和完整输入，写入本轮 `research.md` 及必要的 `drafts/`。原生工具的名称和参数依宿主签名填写；本包的 Python 命令负责数据节点。

## 3. Research 完成后派发 Review

确认 Research 已完成交付，再生成 Review packet：

```sh
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" packet \
  --repo "$AR_REPO" --run "$AR_RUN" --role review --stage formal \
  --out "$AR_RUN/packets/review"
```

新建 Review 会话，同样使用 `fork_turns=none`，以 `$AR_RUN/packets/review/context.md` 的实际绝对路径为入口。Review 独立首读后，再按 packet 提供的路径打开 Research 稿。其交付为 `review.md`、`decision.json`，以及增量中实际引用的论文文件；论文可以采用已经完成的 `drafts/`，也可以定稿到 `reports/`。

Review packet 要求非空 `research.md` 已存在。packet 中列出 Research 稿的路径和哈希，不内联其正文；具体阅读次序由角色任务执行。每个节点的原生会话标识、packet 位置和实际完成状态应随运行记录保存。

## 4. 提交，再开始下一轮

两席交付齐全并完成复核后执行：

```sh
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" round-commit --run "$AR_RUN"
cat "$AR_RUN/receipt.json"
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" status
```

核对本轮收据、知识轮次及 `completed_articles`。提交成功后回到第 2 节，重新计算序号、生成下一篇输入和 packet。相同已提交内容的重复提交会返回原收据；已提交成果有变化时，应保留原轮并在后续研究中修订知识。

遇到具体输入、引用或工具错误，按错误所指对象修复并完成相关复核，再提交同一轮。尚未提交的文章保持当前任务，不能跳过后继续消耗队列。

## 5. 在实质问题出现时插入专题综合

当交接提出明确的跨论文研究问题时，查询并选定具体报告版本，用 `prepare-round --question ... --reports ...` 准备综合轮。两席依次使用 `--stage synthesis` 的 packet，完成研究、复核和 `round-commit`，随后回到文章队列。命令和材料要求见 `research/A_rolling/START_WORK.md`。

综合轮消耗一个 K 序号，但不增加 `completed_articles`。不要以固定轮数、固定比例或只有宽泛主题的任务代替具体研究问题。

## 6. 断点接续与保存

| 当前实际状态 | 接续位置 |
|---|---|
| 轮次已提交 | 以数据库和收据为准进入下一轮 |
| 输入已准备，两席尚未完成 | 在当前轮目录继续对应节点 |
| Research 已完成，`research.md` 齐全 | 生成当前路径的 Review packet，启动新 Review 会话 |
| Review 已完成，复核稿、增量和引用论文齐全 | 执行本轮 `round-commit` |
| 节点中断或文件仍在写入 | 让相应角色根据已保存文件完成当前交付 |

保留未提交轮目录及宿主节点记录。搬迁包、改变数据库路径或准备新的输入后，重新生成下一次派发所用 packet；已完成节点的原 packet 留作真实运行证据。

每次提交后保存进度；定期、会话结束以及达到目标时，建立在线快照和阅读导出：

```sh
AR_STAMP="$(date -u +%Y%m%dT%H%M%SZ)"
AR_SAVE="$AR_DIR/checkpoints/$AR_STAMP"
mkdir -p "$AR_SAVE"
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" backup --out "$AR_SAVE/knowledge.sqlite"
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" status > "$AR_SAVE/status.json"
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" export --out "$AR_DIR/export/$AR_STAMP"
```

`backup` 通过 SQLite 在线备份生成一致快照，包含已提交的 WAL 内容，并拒绝覆盖已有文件。相同时间戳已使用时另选新的保存目录。最终交接写明正式完成文章数、最后知识轮、快照与导出路径、尚在进行的节点及后续入口。仓库自身有版本保存约定时，一并保存这些真实资产。

### Main 认知刷新与上下文压缩恢复

每完成 **10 篇正式文章**，以及发生上下文压缩、切换空白对话或 Main 重启时，先创建一次控制面刷新记录：

```sh
AR_REFRESH="research/A_rolling/state/refreshes/K$(printf '%06d' "$AR_SEQ")_main_refresh.json"
python3 "$AR_DIR/refresh_context.py" --db "$AR_DB" --out "$AR_REFRESH" \
  --reason periodic_10_article_refresh
```

刷新记录只保存生产 `status` 和固定认知文件的 SHA-256，不加载文章全文或报告全文。恢复时 Main 必须先读最近的 `state/refreshes/*_main_refresh.json`、再读本文件和 `status`，最后从当前未提交轮目录接续。刷新不是重新研究，也不能替代逐轮 Research/Review；它用于确认目标、认知版本和生产断点没有漂移。

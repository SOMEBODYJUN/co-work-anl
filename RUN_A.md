# 当前暂停：先查看完整流程

用户最新要求暂停文章推进，先按仓库源码展示程序、提示词、文件与 Agent 怎样传递，以及从第 n 篇到下一篇和 2000 篇的完整关系。先读 [WORKFLOW_MAP.md](research/A_rolling/WORKFLOW_MAP.md) 并讨论。当前不启动/续派两席，也不提交新知识轮；下方“一轮”属于前次范围，不自动执行。保留 K134 生产状态与 K135 未完成文件，恢复推进以用户后续指令为准。

---

# 启动 A 正式研究

## 当前执行范围

本次只做一轮。空白 Main 自行开独立 Research 与 Review，按数据库 reading_progress.next_revisit 选一篇原文重读，真实入库后停止，不准备第二篇。已有 K134、131 篇，读过的原件不重复计篇。此前 K135 未提交现场原样隔离在 interrupted/，不作为本轮答案；本轮从同一数据库断点重新准备。两席不读旧包、隔离现场、其他轮次的稿件、历史审计与决定。先各自研究原件，再以现行语义、Claim 及对应报告核对净增量。Main 不传答案。

研究判断由 Review Agent 复核、补充和定稿，在 review.md 说明推断是否成立、改了什么、为何可提交或还有什么未决。Main 负责调度、交付核对、提交及读回；若发现实质分歧，交 Review 在同一轮裁决，不能自行改写其结论。Review 完成后 Main 自行 round-commit、backup 和 export，不等观察者审批或续派。程序校验文件、引用、版本与事务，不能据其成功判定研究通过。观察者只读记录、保存 Git；运行中不提供案例、检索词、结论或改稿意见，发现真实问题只能停止并另记根因，不把受指导的运行算作空白成功。

## Main 首次启动、重启和每十篇重读

在包根执行下列命令。完整分段阅读 read_now 指向的 Markdown，含生产状态、当前 Claim 索引、最近变化和现行规范全文。切换工作目录后重新定位。先确认已读范围、当前任务和停止点，记录具体判断，随后按 prompts/main_orchestrator.md 实施。实际派工、原始阅读、独立首读、旧知对照、质量复核都由 Main 亲自跟进。旧日志不替代本次阅读。

```sh
AR_REPO="$(pwd -P)"
AR_DIR="$AR_REPO/research/A_rolling"
AR_DB="$AR_DIR/state/knowledge.sqlite"
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" status
python3 "$AR_DIR/refresh_context.py" --db "$AR_DB" --reason startup
```

十篇以 reading_progress.units 为准，重读与新文章各算一个工作单元，综合与晋升不算。refresh_due 提醒先重读，十篇后用 --reason periodic，压缩或重启用 --reason resume。每次的 JSON 和同名 Markdown 按实际时间单独保存，不用旧库补记。重读完成后写下本批最值得延续的具体判断、证据缺口与下一篇入口。新 Main 不继承父对话中的答案。

## 长期目标及方法

面向数学本科生，在每一篇正文和全部评论中研究现实关系，修订能改变判断的知识，长期覆盖 2000 篇独立文章。每次按当前授权停止。生产库已有 K0、历史晋升和当前成果，按顺序重读受影响的文章后才接续尚未研究的文章。不要再运行 init、预调查或补跑晋升。B 继续暂停。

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

K0 地基与历史晋升已完成。14 篇预调查原件不计入正式队列。复读独立计工作量，不重复增加正式文章数。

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

`prepare-round` 优先选定复读计划中尚未回读的文章，计划结束后选择下一篇未正式提交的文章，并准备完整原文、当前分类、现行观点、语义导航与已发布对象索引。`--thread` 仅可指定队列中的同一篇，不能用于跳过前面的文章。

文章与复读两席均按 prompts/main_orchestrator.md，先分段读本席 first_read.md、用全库原件独立研究，首读落盘并返回，最后同席续派读 context.md、独立查证。保留两次交付与查询日志。Research 的最后一次续派将 `$AR_RUN/packets/research/context.md` 展开成实际绝对路径传入。要求读取 packet 和完整输入，写入本轮 `research.md` 及必要的 `drafts/`。原生工具的名称和参数依宿主签名填写；本包的 Python 命令负责数据节点。

## 3. Research 完成后派发 Review

确认 Research 已完成交付，再生成 Review packet：

```sh
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" packet \
  --repo "$AR_REPO" --run "$AR_RUN" --role review --stage formal \
  --out "$AR_RUN/packets/review"
```

新建 Review 会话，同样使用 `fork_turns=none`，独立首读使用 `$AR_RUN/packets/review/first_read.md`。续派时才读 `$AR_RUN/packets/review/context.md`。先独立搜证并写下判断，随后才打开 Research 稿。其交付为 `review.md`、`decision.json`，以及增量中实际引用的论文文件；论文可以采用已经完成的 `drafts/`，也可以定稿到 `reports/`。

Review packet 要求非空 `research.md` 已存在。packet 中列出 Research 稿的路径和哈希，不内联其正文；具体阅读次序由角色任务执行。每个节点的原生会话标识、packet 位置和实际完成状态应随运行记录保存。

## 4. 提交，再开始下一轮

Review 已完成实质复核与定稿，两席交付齐全，Main 已核对实际交付且无待交 Review 裁决的分歧时自行执行：

```sh
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" round-commit --run "$AR_RUN"
cat "$AR_RUN/receipt.json"
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" status
```

核对本轮收据、知识轮次及 `completed_articles`。达到授权数量即停。还有授权余量时回到第 2 节，重新计算序号、生成下一篇输入和 packet。相同已提交内容的重复提交会返回原收据；已提交成果有变化时，应保留原轮并在后续研究中修订知识。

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
| Review 已完成，复核稿、增量和引用论文齐全 | Main 核对交付，无未决分歧时自行执行本轮 `round-commit`，不等外层审批 |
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

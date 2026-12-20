# 数据层审阅、修复与验证

工程修复限于 `knowledge.py`、`schema.sql`、数据测试及本审阅记录，没有替代 Research / Review 作语义判断。工程回归验证使用明确标识为 synthetic 的隔离数据库；合成产物不进入真实研究库。后续依照 Main 的要求追加了本文末节的真实全量重建验证：生产 `state/knowledge.sqlite` 仅以只读事务比较，未被本任务写入。

## 结论

数据工具支持宿主 Main 的顺序流程：准备下一篇 → Research → Review → 一次事务提交 → 下一篇；专题综合独立占用知识轮次，不消耗文章队列。预调查的最终提交生成 K0，保存分类词典、开放发现和研究交接；K0 已覆盖的预调查样本由正式队列自动排除，不重复研究。

已修复实际代码中可复现的版本召回、引用漏记、恢复路径、重复提交和队列校验问题。没有增加模型运行器、调度状态机，或要求模型计算哈希、字符覆盖率及数据库主键。

## 发现及修复

| 实际问题 | 修复后的行为 |
|---|---|
| 类别查报告只按 report ID 找最新版；观点固定引用 `R@1` 时可能错误返回独立修订后的 `R@2` | 类别召回按现行观点的 `(report_id, report_version)` 取确切报告版本。无类别条件时仍搜索现行报告。 |
| `[report:@missing]` 转换后不被旧正则识别，提交成功却没有依赖 | 所有显式报告引用都解析并验证。已有报告必须带数字版本；同轮新报告别名必须确实属于本轮新报告。先保存本轮全部报告，再登记依赖，支持前向引用。未知或跨类型别名使整轮回滚。 |
| 同一轮对同一已有 report / claim / category ID 重复提交，可能暗中生成连续两个版本 | 每一类变更内的 `ref` 必须唯一；所有局部别名仍跨类别、报告、观点保持唯一。 |
| 类别 `parent` 可保存未解析别名、未知目标及循环 | 同轮类别全部写入后验证父类别存在且无循环，允许前向父类别别名和 `null` 清除父类别。 |
| 正式提交只校验 base，未校验 seq、kind 或文章队列；旧 NULL thread 还会污染 `NOT IN` 排队查询 | 提交验证 `seq = base + 1`、合法轮次种类及真实的下一篇文章。综合必须有问题和确切报告版本，不能写入文章完成标记。排队改用 `NOT EXISTS`，旧 NULL 行不会让未完成文章消失。 |
| 同轮重试查询在写锁外，两个同时提交可能有一个错误得到 stale | 幂等查询、基准检查及所有变更处于同一个 `BEGIN IMMEDIATE` 事务。同一输入和产物返回同一收据；同轮不同产物明确拒绝。 |
| DB 提交成功后写 receipt 失败，可能被误判为未提交 | 收据在事务成功后写入；相同提交重试从 DB 重建收据，不重复增加轮次或版本。 |
| 接受轮次内的绝对报告文件路径，并把绝对路径存为 artifacts 键；下一轮恢复可写回旧目录 | 新报告 `file` 须相对本轮目录；冗余相对路径归一化。所有读取检查解析后仍在本轮内，拒绝指向外部的符号链接。历史绝对键可安全转成相对键，恢复目标再次约束在新轮次 `input/previous/` 内；`previous.json` 同步记录归一化路径。 |
| `semantic_records` 的任意扩展 JSON 得以保留，但来源、类别和观点没有索引；`--category` 被静默忽略 | 增加可选的 `semantic_links` 派生索引。出现 `source_blocks`、`categories`、`claims`、`reports` 时验证并关联目标，支持同轮别名；正文中的来源和报告引用也可建立链接。未知目标整体回滚。语义类别搜索实际按索引过滤。 |
| 开放语义记录只有搜索片段，没有完整精确读取命令 | 增加 `semantic RECORD_ID --seq N`。记录 ID 在不同轮次可复用；省略 seq 时若存在歧义会要求指定轮次。 |
| 独立观察及开放发现仅在轮次 JSON 中，没有直接可读导出 | `export` 除既有观点、报告和轮次档案外，增加 `OBSERVATIONS.md`、`SEMANTIC.md`、`observations.json`、`semantic_records.json`，包含未连入稳定观点的材料。 |
| 类别反查与来源反查缺少相应索引 | 增加 claim category、observation category、semantic target、evidence block 索引。 |
| 精确预调查选篇必须额外抽样 | `prepare-pilot --n 0 --include THREAD_ID` 只准备明确指定的篇目，支持重复参数及已有计划扩样；至少选择一篇。 |
| 交付包缺少自包含的数据库备份入口 | 增加 `backup --out FILE.sqlite`，使用 SQLite 在线备份取得一致快照，包含 WAL 中的已提交内容，校验完整性并拒绝覆盖已有文件。返回程序计算的 SHA-256 和快照状态。 |
| packet 转接未将显式 DB 路径交给 builder | `knowledge.py --db ... packet` 透传绝对 DB 路径，由 packet builder 装配当前数据库的查询入口。 |

## 开放语义与兼容边界

`semantic_records` 的必需字段仍只有 `id`、`kind`、`text`。事件、主体、条件、结果、反例、未知、推断等额外字段继续原样存入 JSON，不要求转成固定表结构，不要求先获得稳定类别。

`source_blocks`、`categories`、`claims`、`reports` 都是可选字段。使用这些已知关联字段时，它们应为引用数组；不使用时可以省略。它们的原始 JSON 不会被别名替换覆盖，持久目标由派生索引保存。完整读取结果中的 `data` 是原始扩展 JSON，`links` 是解析后的来源、类别、观点及报告目标；报告链接同时给出确切版本。类别检索使用真实类别 ID。

K0 支持分类词典、`semantic_records` 和 handoff，因此可保存逐篇预调查后 Review 确认的认识，并在正式首轮按类别查回。K0 不接受非空的正式 `reports`、`claims`、`observations`、`relations` 数组；工具会明确报错，避免悄悄忽略研究增量。K0 不增加正式文章完成数。

新数据库的 `PRAGMA user_version` 为 2。写连接会在事务中为旧版数据库补表与索引，并从既有开放记录、原轮次别名映射派生链接；不改写历史 JSON、旧报告版本或来源文本。旧库在尚未迁移时仍可只读查询；缺少语义表时返回零记录，缺少链接索引时按原始 JSON 和原轮次别名计算语义类别过滤。无法解析的历史可选链接保留原记录，不阻断迁移；新提交中的无效链接则拒绝。

新报告文件使用轮次内相对路径。报告正文引用既有报告使用 `[report:ID@数字版本]`，同轮新报告仍使用 `[report:@alias]`。新观点需要非空摘要和一个有效报告；修订旧观点可继续省略未变字段。

## 直接使用的新入口

在既有项目变量 `A`、`DB` 下：

```sh
python "$A/knowledge.py" --db "$DB" prepare-pilot --n 0 \
  --include 实际文章ID --out 实际新目录

python "$A/knowledge.py" --db "$DB" search \
  --scope semantic --category 实际类别ID

python "$A/knowledge.py" --db "$DB" semantic 实际记录ID --seq 0

python "$A/knowledge.py" --db "$DB" backup --out 实际新快照.sqlite
```

上例中的 ID 和路径须来自本地实际查询或准备结果。备份命令和提交命令归 Main；Research、Review 使用只读查询。

## 首次工程回归验证记录

运行命令：

```sh
python -m unittest discover -s tests -v
```

结果：**22 项测试全部通过**。其中数据层新增 12 项回归测试，既有数据全循环及 graph 合约 2 项，packet 集成 8 项。测试来源为 `tests/test_data_regressions.py`、`tests/test_knowledge.py`、`tests/test_packet.py`；最后一类由上下文组装任务维护。

数据验证覆盖了全部数据 CLI 的实际子进程调用：目录与 ZIP 初始化、status、categories、精确预调查准备与 K0 提交、下一篇准备与正式提交、各范围 search、thread、block、legacy、claim、report、trace、observation、semantic、round、export、backup、综合准备。packet 转接另由集成测试验证。

关键回归验证包括：固定报告版本的类别召回；报告前向引用和错误引用回滚；重复 ID 与类别父链；变造清单不能跳序；旧 NULL thread 不遮蔽队列；相对路径与历史绝对键恢复；任意额外 JSON 保留及可选语义索引；旧 schema 只读与写时迁移；提交成功但收据写失败后的重建；两个并发相同提交仅生成一轮且返回相同收据；WAL 已提交内容进入可独立打开的备份；独立观察及开放记录可读导出。

这些测试证明的是数据一致性、接口贯通及恢复行为。真实语料的解释是否充分、类别是否有研究价值、Research / Review 是否认真完成原文阅读，仍由实际节点产物和语义复核证明，不由合成测试或关键词断言代替。

## 追加：真实全量语料与历史知识重建

从交付包根目录中的四份实际输入文件重新执行 `init --repo`，输出到包外的临时 `.work/data_rebuild_verification/knowledge.sqlite`。输入为 `data/sources/articles.jsonl`、`data/sources/comments.jsonl`、`research/next_stage/A01/claims.jsonl`、`research/A/v5_p2/research/mechanism_cards.jsonl`。临时数据库不会进入交付包。

生产库通过 SQLite `mode=ro`、`query_only=ON` 及单一只读事务建立一致快照。比较来源、分块、legacy 全部记录，以及 `seq < 0` 的初始观点、报告和对应证据链接，排除随后 K0 或正式轮的增量。本次快照时生产库最后轮次仍为 `-1`。

**结果：六张初始资产表逐行完全一致，未发现实质数据缺失。** 比较覆盖完整列值，原始 JSON 字符串、报告正文、观点摘要、版本、来源顺序和块偏移均未做归一化；按主键排序后的整表 SHA-256 也完全相同。

| 表 / 资产 | 生产库 | 重建库 | 完整记录与表哈希 |
|---|---:|---:|---|
| sources | 8,488 | 8,488 | 完全一致 |
| 其中 article | 2,234 | 2,234 | 完全一致 |
| 其中 comment | 6,254 | 6,254 | 完全一致 |
| blocks | 13,957 | 13,957 | 完全一致 |
| legacy | 86 | 86 | 完全一致 |
| claims 历史版本 | 86 | 86 | 完全一致 |
| reports 历史版本 | 86 | 86 | 完全一致 |
| evidence 初始链接 | 510 | 510 | 完全一致 |

重建库现行历史观点为 39 个 ID，`integrity_check` 返回 `ok`，外键违规为 0，缺失 legacy 文件为 0。

仅有两类元数据变化：`origin` 从原仓库位置变为交付包位置；文章与评论两份 JSONL 的文件字节哈希发生变化。两份历史知识 JSONL 的文件哈希保持一致。虽然来源 JSONL 的文件级字节表示不同，导入后的来源记录、顺序、原始 JSON 字符串及完整分块均逐行一致，未改变数据库已保留的语料信息。没有为此修改初始化或导出代码。

机器可读证据保存在 `evidence/corpus_rebuild.json`，包含每张表的列、排序键、记录数、生产与重建 SHA-256、四份输入文件的大小及哈希、元数据差异和完整性结果。哈希算法为：对按所述主键排序的每行所有列值生成紧凑 JSON 数组，使用 `ensure_ascii=False` 的 UTF-8 编码并在每行后追加一个 LF，再计算 SHA-256。

## 追加：首篇真实实跑驱动的全文阅读改进

Main 在首篇真实 Research 完成后反馈了一处实际操作障碍：查询 `thread` 的默认 JSON 顶层是 parts 数组，而准备材料 `input/thread.json` 的顶层是 `{thread, parts}`。Research 为避免同时显示 `source.text` 与 `blocks` 造成正文重复，临时编写显示器，曾把查询数组当对象调用 `.get` 而报错，随后自行修正并完成研究。

据此只增加两个只读显示选项，不修改数据库、默认 JSON 接口或编排方式：

```sh
python "$A/knowledge.py" --db "$DB" thread 实际文章ID --format markdown
python "$A/knowledge.py" --db "$DB" report 实际报告ID@版本 --format markdown
```

线程 Markdown 与准备工具的 `thread.md` 共用渲染函数。它保留所有非 `title` / `text` 的原始元数据，包括 `sha` 和嵌套元数据；标题、正文、全部已采集评论按原始块各显示一次，并保留每个块 ID 锚点，不设内容截断或评论数量上限。报告 Markdown 显示所选确切版本的完整正文、标题、知识轮次，以及直接依赖报告和来源块的引用索引。

不带 `--format` 时行为保持原样，也可显式指定 `--format json`：`thread` 仍返回 parts 数组，准备文件仍为 `{thread, parts}`，`report` 仍返回包含 `body`、`dependencies`、`evidence` 等字段的对象。

仅新增两项针对这次问题的 CLI 回归：一项以 80 段长正文及 17 条多段评论验证全部内容、嵌套元数据和块锚点无缺漏、无重复，核对准备文件与 CLI 的一致性和默认 JSON 兼容，并确认查询不改变数据库文件；另一项验证 100 段报告正文完整呈现、版本选择准确、依赖与来源索引保留及默认 JSON 兼容。执行以下命令，两项均通过：

```sh
python -m unittest discover -s tests -p test_data_regressions.py -k markdown -v
```

新入口已通知上下文组装与操作文档任务，后续节点可直接用 Markdown 命令回读全文。

## 追加：逐篇预调查的分类增量与成果接续

逐篇预调查原先要求每篇 Review 重写累计分类，已确认的定义因此会被反复复制。根据 Main 的实际接续需求，`prepare-pilot` 增加可选 `--previous-run DIR`，把这部分重复整理改为确定性的数据准备：

```sh
python "$A/knowledge.py" --db "$DB" prepare-pilot --n 0 \
  --include 本篇实际文章ID \
  --previous-run 前篇已复核目录 --out 本篇新目录
```

Main 在前篇 Review 完成后调用。工具读取前篇 `input/categories.json`（不存在时视为空数组）及 `decision.json` 的 `categories` 增量，按唯一 `@alias` 类型的 `ref` 浅合并，生成本篇 `input/categories.json`。同一 ref 未提供的字段继承旧值；提供的字段整体替换，包括例证数组和嵌套对象。已有分类保持原顺序，新分类按本次出现顺序追加。新分类须有 `name`、`definition`；旧分类可仅提供改变的字段。没有添加动作枚举或删类机制。

前篇只有全量 `decision.categories`、没有分类快照的旧式目录可以接续。首篇不传 `--previous-run` 时生成空分类快照，原有选样行为保持不变。Python 函数在末尾增加 `previous_run=None`，原有位置参数调用兼容；`--from-plan` 仍用于样本计划扩充，与本次成果接续参数独立。

前篇 `research.md`、`review.md`、`decision.json`、`experience.md` 中存在的文件按原字节复制到本篇 `input/previous/`。`input/pilot_previous.json` 提供前篇 task、handoff、当前分类快照路径、各复制文件的相对入口，以及 `{file, field}` 形式的前篇开放发现入口，指向复制后的 `decision.json` 中 `semantic_records` 字段。它也保留相对当前 run 的前篇原目录入口，便于继续回查更早材料。源目录不被改写；当前输出目录已存在时仍直接拒绝。

这些快照仅供下一篇节点阅读，不创建或提交 K0，不执行模型，也不决定研究顺序。逐篇 `decision.categories` 可以只写本篇增改；最终汇合仍由 Research → Review 整理完整初始词典及交接后提交。正式 `prepare-round` 和事务提交流程保持不变。

新增两项针对性回归并通过：连续三篇准备同时验证旧定义保留、仅指定字段变化、例证数组整字段替换、新分类追加、经验原始字节保留、开放发现入口和 task/handoff 正确、前篇所有文件未改写、已有目录拒绝重写及 DB 文件哈希不变；另一项验证旧式全量词典兼容，以及缺少定义的新分类在创建输出目录前明确失败。执行命令：

```sh
python -m unittest discover -s tests -p test_data_regressions.py -k pilot_previous -v
```

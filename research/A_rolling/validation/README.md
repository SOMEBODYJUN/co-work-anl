# 隔离正式验收：6 篇文章与 1 轮专题综合

本目录保存从真实 K0 副本继续执行的正式验收结果。研究和复核由逐轮新建、`fork_turns=none` 的真实角色完成；Main 负责资料准备、实际调度、证据保存与事务提交。原始生产数据库没有执行正式文章。

## 最终状态

| 数据库 | last_round | completed_articles | 用途 |
|---|---:|---:|---|
| `../state/knowledge.sqlite` | 0 | 0 | 已提交 K0；仓库正式生产入口 |
| `knowledge.sqlite` | 7 | 6 | 本次隔离验收的最终一致快照 |

验收终态包含 20 个类别、285 条开放语义记录、41 个当前观点与 89 个报告版本。实际状态、备份收据和导出收据在 `evidence/`，阅读导出在 `export/`。

## 实际提交顺序

| K 轮 | 类型 | 本轮来源或问题 | 类别 / 报告 / 观点 / 观察 / 关系 / 语义增量 |
|---|---|---|---|
| [000001](rounds/K000001/review.md) | 文章 | TI-04B392185D | 1 / 1 / 1 / 4 / 1 / 4 |
| [000002](rounds/K000002/review.md) | 文章 | TI-0CAE94499E | 0 / 0 / 0 / 0 / 0 / 2 |
| [000003](rounds/K000003/review.md) | 文章 | TI-0EB0E98B03 | 0 / 0 / 0 / 0 / 0 / 1 |
| [000004](rounds/K000004/review.md) | 文章 | TI-18B7E4CBA0 | 0 / 1 / 1 / 0 / 0 / 3 |
| [000005](rounds/K000005/review.md) | 文章 | TI-2365BCBCC5 | 0 / 0 / 0 / 3 / 0 / 5 |
| [000006](rounds/K000006/review.md) | 专题综合 | 科研竞赛经历在推荐资格、外校考核与方向匹配中的跨环节作用 | 0 / 1 / 1 / 0 / 3 / 0 |
| [000007](rounds/K000007/review.md) | 文章 | TI-2445316740 | 0 / 0 / 0 / 1 / 0 / 1 |

每轮目录包含原始 `input.json`、共同输入、两席 packet、主稿、Review 定稿、`decision.json`、提交收据、必要辅助原件与完成快照。六篇文章按原始队列顺序执行；第六篇的 K 序号是 7，因为 K6 为不消耗文章队列的综合轮。

## 综合与返回文章队列

专题从已完成 K5 的实际交接问题出发，准备时选择了以下三个确切报告版本：

- `LEG-A-LOCAL-ELIGIBILITY@5`
- `LEG-A-AWARD-RECOGNITION@3`
- `LEG-LEGACY-MC03@1`

其中 AWARD@3 是本次 K4 实际修订并提交的版本，其余为 K0 已持有的导入报告版本。选择过程与原查询回读保存在 `evidence/acceptance_synthesis_selection.json` 及 `evidence/synthesis_selection_*.json`。最终取舍、报告与观点由 K6 Review 作出，见其主稿和 decision。

K7 的输入从已提交 K6 接续；`previous` 指向综合轮，而 `last_article` 仍指向 K5 的第五篇文章。K7 完成后，额外运行一次只读 `prepare-round`，保存下一篇的输入预览；该预览没有派发 Research/Review、没有提交，不算第七篇文章，也没有改变数据库状态。

下一篇预览标识为 `TI-250E29FB06`，基础状态为 K7，拟定序号为 K8。实际命令、输入 SHA 和状态未变证据见 `evidence/next_article_continuity.json`；完整预览在 `next_article_preview/`。

## 调用与字节审计入口

- `evidence/agent_calls.execution.jsonl`：隔离副本中实际追加的原始日志，前 133 行是复制时继承的预调查记录。
- `evidence/agent_calls.jsonl`：仅本次隔离执行的 70 条事件，保留原字段并添加 `delivery_*` 定位。
- 实际派发和完成节点各 28 个；独立首读快照、辅助节点及局部终审核对事件均按真实发生状态保存。
- 主包 `../evidence/agent_calls.jsonl` 已追加上述隔离事件，没有重复追加继承的预调查前缀。
- `evidence/delivery_manifest.json` 记录数据库、日志及逐轮复制规模与核验计数。
- `checkpoints/acceptance_K000003/` 保存实际第三篇提交后的中途备份。
- `evidence/production_status_after_acceptance.json` 确认原生产库仍为 K0、0 篇正式文章。

事件中的 `recorded_utc` 是 Main 实际登记时间。遇到 helper 派发资料延后回传，日志会保留延后登记说明，不重建原派发时刻；登记间隔不等同于研究耗时。

完成事件的 `outputs.*.snapshot` 指向节点实际完成时保存的不可覆盖副本。Research 的 `experience.md` 此后可能由 Review 追加，历史完成事件应核对其 snapshot，而不是用最终同名文件替代。Review 首读事件也保留独立 snapshot。

## 执行路径与交付路径

历史 packet、JSON、日志中的绝对路径按实际执行时的字节保留，没有为搬迁而改写。定位交付文件时使用日志新增的 `delivery_run`、`delivery_input`、`delivery_snapshot` 或 `outputs.*.delivery_path`。

| 实际执行位置（隔离模块内） | 本包交付位置（主模块内） |
|---|---|
| `state/rounds/Kxxxxxx/` | `validation/rounds/Kxxxxxx/` |
| `state/knowledge.sqlite` | `validation/knowledge.sqlite` |
| `checkpoints/acceptance_K000003/` | `validation/checkpoints/acceptance_K000003/` |
| `evidence/next_article_preview/` | `validation/next_article_preview/` |

在新位置查看验收库时，显式给 `knowledge.py --db` 传入本目录的 `knowledge.sqlite`。正式生产则按包根 `RUN_A.md` 使用主模块 `state/knowledge.sqlite`；本验收副本不会替生产队列消耗前六篇。

所有语义研究完整交付在各轮原稿、定稿、报告及数据库中。本说明仅记录执行范围、状态和可追溯入口。

# A 滚雪球研究模块

以一篇文章及全部已采集评论为研究单元，逐篇继承已提交知识。Main 使用宿主原生图编排，依次派发全新 Research 和 Review 会话，再将复核后的增量持久化。研究过程中可以插入有具体问题和报告版本的专题综合。

**正式启动统一使用包根目录 [RUN_A.md](../../RUN_A.md)。** 先查询 `state/knowledge.sqlite`，已有 K0 时直接正式研究。本地全量运行按`status.coverage.done`判断结束，新篇和待复读都须耗尽，旧2000篇上限不适用。

## 操作入口

| 文件 | 内容 |
|---|---|
| [START_WORK.md](START_WORK.md) | 实际命令、综合研究、保存、恢复与 K0 维护 |
| [GRAPH.md](GRAPH.md) / [graph.json](graph.json) | 预调查和正式研究的节点顺序与交接 |
| [DATA_TOOLS.md](DATA_TOOLS.md) | 查询、提交、语义增量、引用、快照与导出 |
| [DESIGN.md](DESIGN.md) | 研究单元、分类用途、关联与知识增长 |
| [WORKER_A.md](WORKER_A.md) | A 的执行任务 |
| [WORKSPACE.md](WORKSPACE.md) | 生产、预调查、验证和历史资产的路径 |
| [WORKER_B_PAUSE.md](WORKER_B_PAUSE.md) | B 的暂停安排 |
| [prompts/](prompts/) | Main、共同认知及两席各阶段的七份提示词 |
| [context/RESEARCH_GUIDE.md](context/RESEARCH_GUIDE.md) | 每个全新研究会话的首读指南 |
| [context/ARCHIVE_INDEX.md](context/ARCHIVE_INDEX.md) | 包内完整历史认知原文及按需阅读映射 |

`knowledge.py` 和 `schema.sql` 使用 Python 3.10+ 标准库完成材料导入、查询、轮次准备、事务提交、快照及导出。`packet.py` 确定性组装当前共同/角色提示词、认知入口、研究指南、输入与交接清单，并校验包内归档。文章两席先用新生成的`packets/<role>/first_read.md`独立原读，返回后续派读context.md对照知识。只回读现行知识指定版本及原件，不把历史稿件或审计作为本轮答案。

K0 保存从逐篇预调查形成的分类词典、开放语义记录与交接。正式轮继续发展类别、观察、报告、观点及它们之间的关系。开放语义用 `semantic_records` 保存，支持按类别检索及按轮次回读完整记录。

生产库与正式轮分别位于 `state/knowledge.sqlite`、`state/rounds/`。`validation/knowledge.sqlite` 与 `validation/rounds/` 用于隔离验证，正式启动始终使用生产路径。实际预调查与验证记录见包根目录 [PILOT_REPORT.md](../../PILOT_REPORT.md)，提示词合订本见 [PROMPTS.md](../../PROMPTS.md)。

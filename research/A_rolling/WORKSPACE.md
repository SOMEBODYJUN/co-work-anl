# 工作区与资产路径

以包含根 `RUN_A.md`、`data/` 和 `research/` 的目录为包根。将整包放入目标仓库后，在该目录运行命令。包内的 Python 工具、提示词、当前指南、历史认知原文、语料和导入旧研究构成当前执行依赖。

## 生产、预调查与验证

以下路径相对包根：

| 路径 | 用途 |
|---|---|
| `research/A_rolling/state/knowledge.sqlite` | 生产数据库，接续 K0 和正式知识 |
| `research/A_rolling/state/rounds/Kxxxxxx/` | 正式文章与专题综合轮目录 |
| `research/A_rolling/pilot/sample_plan.json` | 实际预调查选样计划 |
| `research/A_rolling/pilot/articles/` | 逐篇输入分类快照、两席成果及本篇分类增量 |
| `research/A_rolling/pilot/consolidation/` | 最终汇合研究、复核与 K0 提交成果 |
| `research/A_rolling/validation/knowledge.sqlite` | 隔离验证数据库 |
| `research/A_rolling/validation/rounds/` | 验证文章和综合任务的轮目录 |
| `research/A_rolling/evidence/` | 实际原生节点调用与完成记录 |
| `research/A_rolling/checkpoints/` | 运行时建立的一致数据库快照和进度 |
| `research/A_rolling/export/` | 运行时生成的可读知识导出 |
| `audit/` | 上下文、工具和交付核对记录 |

生产以 K0 为起点；接手时先查 `status`，以后从实际已提交状态接续。文章进度只看生产库 `completed_articles`，K 序号还包含综合轮。验证库维持自己的序列，验证成果不消耗生产文章队列。

轮次输入和节点交付保存在对应目录中；提交后数据库也保存两席原稿、最终增量和引用论文。既保留一致数据库状态，也保留尚未提交的实际文件与宿主节点记录。

## 当前语料与历史研究

| 包内入口 | 内容 |
|---|---|
| `data/sources/articles.jsonl` | 2234 篇可用文章原始记录 |
| `data/sources/comments.jsonl` | 全部已采集评论原始记录 |
| `research/next_stage/A01/claims.jsonl` | 原始 A01 研究记录 |
| `research/A/v5_p2/research/mechanism_cards.jsonl` | 原始机制卡 |
| `research/A_rolling/context/RESEARCH_GUIDE.md` | 当前独立会话的首读指南 |
| `research/A_rolling/context/ARCHIVE_INDEX.md` | 历史认知全文、用途和确切路径 |
| `research/A_rolling/context/archives_manifest.json` | 历史归档的来源、大小和 SHA-256 |
| `research/A_rolling/context/archives/` | 现存完整历史认知与实践原文 |

`init --repo` 只用于另建新库时导入上述语料与旧研究。现有生产库从状态接续。旧研究保留原始标识和版本。当前研究席按packet回读现行Claim/报告指定版本及原件；legacy和旧轮归档供维护追溯，不作为独立首读输入。历史归档中的旧目录和命令保留其原文含义；当前可用入口由归档索引和新 packet 给出。

## 搬迁与交接

保留整包相对布局。Main 在目标位置重新设置 `AR_REPO`、`AR_DIR` 和 `AR_DB`，以显式数据库生成即将派发角色的 packet。新的 packet 从当前位置读取实际提示词、指南与输入，生成当前绝对路径。已完成节点的 packet 与 manifest 作为原始运行记录保留。

正式prepare-round只交已发布对象变化，不复制旧稿到input/previous。该目录仅用于历史预调查接续。检索与回读使用当前knowledge.py。当前执行不需要外部脚本或其他历史工作目录。

定期及结束时运行 `backup --out` 保存一致快照，并保存 status、当前节点、实际轮目录和导出位置。仓库自身有版本管理约定时遵循其保存方式，记录真实完成状态。A 的活动任务入口为根 `RUN_A.md`，B 的暂停安排见 `WORKER_B_PAUSE.md`。

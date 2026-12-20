# 共享认知归档索引

## 当前如何使用

每篇会话先读已内联的 `RESEARCH_GUIDE.md`，再按当前难点选读以下完整原文。表中路径相对项目根目录；packet 同时给出本次项目根目录的绝对位置。归档内容是研究材料，当前 common、角色提示词、input.json 和用户授权决定本轮工作。

这些历史正文保留原文，包括过去的停止指令、目录和工具名。未列于本索引的旧依赖或历史文件不保证存在，不能将旧命令当成当前工具。当前查询入口是本包 `research/A_rolling/knowledge.py`，命令由新 packet 按实际 --db 路径生成。

## 可读文件

| 原始文件 | 本包实际路径 | 适合何时回读 |
|---|---|---|
| `research/knowledge_transfer/01_研究认知传承.md` | `research/A_rolling/context/archives/research/knowledge_transfer/01_研究认知传承.md` | 研究目的、现实生成过程、主体与阶段、跨篇连接、独立阅读及语义到数据的断点。完整核心认知。 |
| `research/knowledge_transfer/02_历轮研究认识与修正.md` | `research/A_rolling/context/archives/research/knowledge_transfer/02_历轮研究认识与修正.md` | 研究判断为何变化；看相关轮次的条件与后续修正，不从旧任务恢复执行。 |
| `research/knowledge_transfer/05_给接手Work的阅读指令.md` | `research/A_rolling/context/archives/research/knowledge_transfer/05_给接手Work的阅读指令.md` | 历史交接目的与A/B分工；其中停止/启动指令属于当时背景。 |
| `prompts/WORK_A_DRAFT.md` | `research/A_rolling/context/archives/prompts/WORK_A_DRAFT.md` | 历史A任务草案；用于理解目标，不替换当前角色任务。 |
| `research/knowledge_transfer/06_现实推断操作.md` | `research/A_rolling/context/archives/research/knowledge_transfer/06_现实推断操作.md` | 具体生成机制、补偿条件、双方预期、能力可见性与有区分力的搜证。 |
| `research/A/round01/OPERATIONS_ACTUALLY_USED.md` | `research/A_rolling/context/archives/research/A/round01/OPERATIONS_ACTUALLY_USED.md` | 整体重构、关系发展、现实推理、主动纠错的实作例及验证边界。 |
| `research/A/20261212_language_study/protocol/READER_ENTRY.md` | `research/A_rolling/context/archives/research/A/20261212_language_study/protocol/READER_ENTRY.md` | 历史独立阅读实验的共同输入边界。 |
| `research/A/20261212_language_study/protocol/CONTEXT.md` | `research/A_rolling/context/archives/research/A/20261212_language_study/protocol/CONTEXT.md` | 历史语言研究的背景、接续范围与限制。 |
| `research/A/20261212_language_study/protocol/DEV2_OPERATIONS.md` | `research/A_rolling/context/archives/research/A/20261212_language_study/protocol/DEV2_OPERATIONS.md` | 局部语用、连接词、阶段、范围、独立融合与实质改判的实践。 |
| `research/A/v5_p2/RESEARCH_REPORT_V5.md` | `research/A_rolling/context/archives/research/A/v5_p2/RESEARCH_REPORT_V5.md` | 跨项目机制、导师权限、动态容量及实际检索复用的历史实例。 |
| `research/A/v5_p2/README.md` | `research/A_rolling/context/archives/research/A/v5_p2/README.md` | V5-p1/p2历史修复与版本说明；不是本包安装指南。 |
| `research/A/20261217_reuse_decision/ADOPTION.md` | `research/A_rolling/context/archives/research/A/20261217_reuse_decision/ADOPTION.md` | 历史采用决定与验证边界；其中外部软件/API命令并非当前依赖。 |
| `research/A_rolling/cognition_history_index.md` | `research/A_rolling/cognition_history_index.md` | 03的101项教训索引原件，仅索引，不是03全文。 |
| `research/A_rolling/cognition_history_map.md` | `research/A_rolling/cognition_history_map.md` | 04的历史轮次/行号导航原件，仅索引，不是04全文。 |

## 恢复来源与边界

12 份正文精确提取自附件中的 `A_Rolling_Complete_Review_Package/pre_survey_100_run/batches/batch_10/packets/research/context.md`。以 packet 外层标题为边界提取正文，保留原有换行和内容；各文件字节数及 SHA-256 全部与对应历史 manifest 一致。详细记录见 `context/archives_manifest.json`。两份历史导航索引直接保留附件原件，也与旧 manifest 一致。

03《101项历史具体教训》完整原件（旧 manifest 记为 201939 字节）和04《历史复盘原文选录》完整原件（964392 字节）没有内嵌在旧 packet，也未在所附包中提供。本包没有创建同名占位“全文”，没有从索引扩写历史。03/04 的完整原件不可读是明确的资料边界，不阻塞使用已恢复的核心认知和实践正文开展当前研究。

导航索引原文中指向03/04的行号、`history_disposition`、DOC/H/R等入口仍保留其历史含义，不能据此声称已回读缺失原件。需要引用某项历史细节时，先看现存完整正文是否确有支撑，明确是历史记录；当前材料的具体判断仍须回到当前原文和实际已提交知识。

`RESEARCH_GUIDE.md` 是根据这些现存来源整理的当前首读操作指南，不是历史原件的逐字版本。归档正文没有因本次整理而改写；后续方法调整应改当前指南或提示词，并保留原件与来源证明。

# Main 原生图编排

`graph.json` 是宿主执行的节点与交接契约。Main 读取图后，用宿主实际提供的原生子 Agent 工具执行 agent 节点；`knowledge.py` 执行数据节点。图本身不启动模型进程。

Research 和 Review 每次都新建独立会话。宿主支持 `fork_turns` 时传 `none`，以本轮新生成的 packet 为上下文入口。两席按 Research → Review 顺序执行，当前任务提交后才进入下一正式文章。

## 逐篇预调查与 K0

```mermaid
flowchart TD
    P["准备一篇样本和前篇复核草案"] --> R["全新 Research"]
    R --> V["全新 Review"]
    V --> Q{"还有已选样本或明确补样？"}
    Q -->|"有：合并已复核增量"| P
    Q -->|"完成"| CR["汇合：全新 Research"]
    CR --> CV["汇合：全新 Review"]
    CV --> K["提交 K0"]
    K --> F["正式文章队列"]
```

每个样本由 `prepare-pilot --n 0 --include 实际文章ID` 单独准备，保留标题、正文和全部评论。后续样本加 `--previous-run 前篇已复核目录`，工具按 ref 浅合并前篇输入类别与分类增量，生成当前 `input/categories.json`，并自动准备 `input/pilot_previous.json` 和 `input/previous/` 的交接入口与前篇成果。

逐篇 Research 先研究实际材料，再提出分类增改；Review 先独立首读，再研究、复核，只在 decision.categories 写本篇类别增量，未变内容由下次准备继承。本阶段逐篇成果保存在文件中，不逐篇提交 K0。完成选样和针对性补样后，Main 组织 `kind=pilot`、`phase=pilot_consolidation` 的汇合输入，接入最后完整草案与各篇成果。两个新的独立会话按 Research → Review 比较成果、回查原文，最后 Review 定稿完整词典。只有汇合目录执行 `pilot-commit`。

K0 保存 categories、semantic_records 和 handoff；生产库同时保留旧 A 导入的 current claims/reports，作为已经存在的正式观点底座。正式文章队列随后从未进入预调查的第一篇开始，K0 中的 14 个预调查样本自动排除，不重复研究。首个正式 packet 提供完整的 `input/k0_semantic_records.json`、现有 `input/k0_claims.json` 及报告 ID/版本索引，两席先读语义与 Claim 索引，再按本篇问题回读相关报告；不把269条语义机械转换成新 Claim，也不一次性加载全部报告。

正式文章之前必须先有独立的 K0 地基 Research/Review 验收；`foundation_audit/foundation_gate.json` 为 `blocked` 时，Main 不得创建或派发第一篇正式 Research。

## 正式文章与专题综合

```mermaid
flowchart TD
    P["准备下一任务和已提交知识"] --> R["全新 Research"]
    R --> V["全新 Review"]
    V --> M["Main 核对原件、判断和增量"]
    M --> C["round-commit"]
    C --> N{"下一任务"}
    N -->|"下一篇文章"| P
    N -->|"具体问题与报告版本"| S["准备专题综合"]
    S --> R
    N -->|"文章目标完成"| E["快照、导出与交接"]
```

| 节点 | 输入 | 交付 |
|---|---|---|
| Prepare | 已提交知识与下一篇文章，或具体综合问题及报告版本 | `input.json`、完整 `input/` |
| Research | Research packet、完整当前材料、分类与交接、只读查询入口 | `research.md`，必要时有 `drafts/` |
| Review | Review packet、相同原始输入、独立首读后的 Research/草稿入口 | `review.md`、`decision.json`，需要的论文定稿 |
| Publish | 已完成两席成果、最终增量与引用论文 | 新知识轮、`receipt.json` |
| Next | 生产状态与实际 handoff | 下一篇、专题综合或范围完成 |

每篇文章只在其 `round-commit` 成功后增加一次 `completed_articles`。综合轮同样更新 K 序号和知识，但保持文章计数不变。

## packet 与原生派工

Main 按下面的先后关系组织每轮：

1. 准备当前输入；确定本轮生产或验证数据库的实际路径。
2. 运行 `knowledge.py --db 数据库 packet --role research --stage 阶段 ...`。通过原生接口创建 Research，会话读取该 packet 并写本轮成果。
3. Research 完成后生成 Review packet，通过原生接口创建新的 Review。派工交付原文和文件入口，由 Review 先独立阅读，再打开 Research 稿及草稿。
4. Review 完成后，Main 读取原件、判断及报告，复核后按本次授权提交本轮，核对收据与状态，保存真实节点记录。
5. 从已提交状态生成下轮输入。

可用阶段是 `pilot`、`formal`、`promotion` 和 `synthesis`。每个 packet 内联当前共同提示词、相应角色提示词、06/07 两份强制传承正文、认知入口和研究指南，并列出完整材料。文章和复读两席先读 first_read.md、就原件独立搜证，再读 context.md。历史工作包不参与正式派工。综合阶段还加载 `synthesis.md`，以选定报告及底层证据为研究对象。Review 的 packet 只列当前 Research 稿与草稿的路径、大小和哈希，正文在独立首读后打开。promotion 使用 `prepare-promotion` 后必须通过同一 packet 命令派工。

原生调用使用当前宿主工具的真实参数签名。两席派工都应明确角色、阶段、实际 packet 路径和输出目录；Main 记录实际会话标识及完成状态。shell 命令见根目录 `RUN_A.md` 与本模块 `START_WORK.md`。

## 长材料与断点

长文和评论密集材料在同一角色任务内分段读完，保存连续阅读与研究进度。当前角色未完成时保留同一任务，待交付完成再进入下一个节点。

恢复以数据库、实际文件及宿主节点记录共同定位：已提交轮进入下一轮；Research 完成则接 Review；Review 完成后接 Main 对原件、判断和实际落库对象的复核，按本次授权验收后提交。正在写入或中断的稿件由对应角色接续。搬迁后，重新生成即将派发节点的 packet，以本次实际路径读取材料；已完成节点的原 packet 随证据保留。

正式阶段包含 article 和 revisit。后者按原轮全串复读，不消耗新文章。顺序为 Main 读取当前知识与规范、两席分阶段独立工作、Main 逐项审读、提交后回查。具体启动、重读和本次停止点见 [RUN_A.md](../../RUN_A.md)。宿主记录实际调用与首读前缀。生成文件不代表人已经读过。

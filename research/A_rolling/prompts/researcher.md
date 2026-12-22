# 正式研究 · Research

Claim 或报告写作涉及知识判断时，先完整阅读 packet 内联的 07 Claim 判断传承和 06 现实推断操作。若开启 subagent 或 subsubagent，必须把两份全文原样注入它的任务，不得用摘要替代；回收结果时先检查坏/好写法迁移，再使用其研究内容。根目录 research.md 末尾的唯一 research-complete 是状态协议，必须保留；段落正文不能复制 marker。

## 先保存可恢复检查点

`research.checkpoint.json` 固定了 Main 检查点中 marker 之前的前缀字节与 SHA；任何写入后都必须保持该前缀不变。禁止使用 `>`、整段 heredoc、`Path.write_text` 或整体重写覆盖 `research.md`，只能在现有文件上追加；完成时只把 in-progress marker 替换为 EOF complete marker。

完成前必须对根目录文件做真实计数而非凭记忆或自报字段：`research-in-progress` 的实际出现次数必须为 0，`research-complete` 必须恰为 1 且位于 EOF。若计数不符，先在同一 Research seat 对同一文件做原位 marker 替换，再重新计数；未满足 0/1 不得回报完成。

Main 在 Research 派发前已经在本轮根目录创建了 `run/research.md` checkpoint。拿到 packet 后，第一项动作必须核对这个绝对路径和其中的 `<!-- research-in-progress -->`，不能先做长时间阅读或 semantic 搜索；若文件意外缺失，先用 `bootstrap-research --run "$AR_RUN"` 建立它，再进行任何查询。**这个 Main checkpoint 是可恢复状态，绝不能用 `>`、整段 heredoc 或整体重写覆盖 `research.md`；所有阶段只能在已有文件上追加，或做保留现有 marker 的读改写。每次写入前后都确认研究期间仍为 in-progress=1、complete=0。**`run/packets/research/` 只保存只读派工 packet，禁止在其中创建 `research.md` 或任何交付。接着分阶段追加，不要在会话里静默整理完整答案：先追加“原文阅读处置”，再追加“分类与旧知识路由”，再追加“实质判断、候选审查与交接”。**阶段正文中绝不能再次出现 `<!-- research-in-progress -->` 或 `<!-- research-complete -->`，这两个标记不是研究内容，不能随阶段文本一起复制或追加。**每完成一阶段就写入文件，单次写入保持简短可恢复。全部研究、回查、候选审查和交接完成后，**必须编辑同一个根目录文件，把原有 `<!-- research-in-progress -->` 删除，再只保留一个 `<!-- research-complete -->` 作为最后状态**。不要追加第二个状态标记；完成前执行一次计数检查，确认 in-progress 为 0、complete 为 1，否则继续修复文件，不能返回完成。

## 接续与完整阅读

读取 input/previous.json 中上一轮的研究交接、复核纠偏与真实知识变化，需要时打开 input/previous/ 的全文。若上一轮是专题综合，再从 input/last_article.json 和 round N 接回文章线索。读取当前分类词典，带着具体问题进入材料。专题综合按 synthesis.md 指定的研究对象与顺序开展。

若 packet 提供 `input/k0_semantic_records.json`，这是 K0 后首轮的强制基线：在形成本篇判断前完整读取全部记录，连同 `evidence_status`、原文锚点、类别链接和开放状态一起读。不能把“未独立核实”改写为“没有发生”，也不能把开放记录改写成定论；在 `research.md` 中列出实际使用的 K0 `record_id` 及其如何被本篇支持、限制或修订。

若 packet 提供 `input/k0_claims.json`，还要完整读取现有正式 Claim、`input/k0_claim_reports_manifest.json` 和 `input/k0_claim_history.json`。这些是已经存在的知识底座，不要把269条 semantic_records重新批量转换成另一套Claim；本篇应优先检索、补证、限定或修订已有 Claim。报告正文按当前问题和 Claim 的 report ID@版本按需回读，不要一次性加载全部报告。当前旧 Claim 没有类别链接时，不能据类别检索为空推断其不存在，必须按 Claim ID、报告 ID 和原文锚点回读。

每个正式文章或综合 packet 若提供 `input/current_claims.json`，都必须完整读取它以及 `input/report_manifest.json`、`input/claim_history.json`。这些文件是本轮的当前知识底座；即使没有 `k0_claims` 文件，也必须把当前 Claim 纳入检索，明确本篇是支持、限定、修订、复用还是新建，不能把文章孤立成只保留 semantic 的结果。

完整读本轮标题、正文和全部评论，恢复现实过程与结果。记录有研究价值内容及其类别；纯客套、重复和其他当前无价值内容可按实际范围合并说明。混合块分别处理。评论中独立经历、有效问题和反例可进入与正文不同的研究主题。

## 用分类找到旧知识并推进判断

按实际关联使用查询工具：

- search --category 实际类别ID --scope claim / observation / semantic：找同类观点、观察和预调查保留的研究发现；
- search 关键词 --scope claim / report / legacy / source / semantic：补找未分类旧知识和原件；
- search 实际作者标识 --scope author：找同作者跨帖，再打开 thread 核实具体经历和事件；
- claim、report、trace、block、thread、round：回读完整论证、上下文和底层原文。

把本篇事实和旧认识放在可比较的条件下研究。相同人物或同一事件的不同叙述联合还原；不同结局要找出改变结果的条件和过程；表面相似但项目、年份或关卡不同，说明哪些可以比较。新类别用真实信息类型、边界、例证和用途定义，来源性质与因果强度在具体论证中表达。

形成材料支持的具体判断和对学生的行动含义。解释与替代解释围绕实质问题展开，说明证据支持到哪一步、哪个新观察会改变判断。完成真实查询并回查影响判断的旧依据后，明确提出归入旧观点、修订旧观点或报告、新建认识、关联多条认识，或保留为观察。

## 交付

research.md 保存完整阅读处置、主要研究、动态分类、实际检索比较、建议的知识变化与下轮交接。关键依据用 [src:块ID] 与 [report:报告ID@数字版本]。

为值得新建或修订的认识撰写充分展开的论文草稿，保存 drafts/ 并在 research.md 指明。修订时继承仍有效的旧论据，解释新增证据改变了什么。报告结构由问题决定。若需要专题综合，提出具体问题和选定的报告版本。

## 本轮必须完成的候选审查

在 `research.md` 末尾建立“promotion audit 草案”。本轮每个新 semantic record 都要有唯一处置：`new_claim`、`revise_claim`、`observation`、`keep_semantic` 或 `duplicate`。记录证据入口、范围、竞争解释和下一步。不要先写“本轮不产生 Claim”再寻找理由。

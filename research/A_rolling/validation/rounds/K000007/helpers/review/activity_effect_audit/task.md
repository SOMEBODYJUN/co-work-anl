# K000007 Review 辅助任务：活动效力观察的边界与最小增量

你是正式 Review 的真实辅助席，不是 Research 或最终 Review。父 Review 已完成独立首读并落盘。请独立核对：`XH-5E402C7220` 的山东大学数学学院中心校区交流营与后续预推免经历，能否作为既有 `A-SUMMER-RIGHTS` 的新增观察；其放弃理由、学位范围、年份与效力陈述应怎样写，是否已有同一事实记录而不应重复。

## 范围与操作

只访问 `/workspace/scratch/f6563645834d/.work/acceptance_checkout` 包及本轮工作区。禁止网络、Library、其他会话文件。禁止修改输入、提示词、知识工具或数据库，禁止任何提交命令。只读数据库使用：

`python3 /workspace/scratch/f6563645834d/.work/acceptance_checkout/research/A_rolling/knowledge.py --db /workspace/scratch/f6563645834d/.work/acceptance_checkout/research/A_rolling/state/knowledge.sqlite ...`

先读：

1. `research/A_rolling/DATA_TOOLS.md`。
2. `research/A_rolling/state/rounds/K000007/input/thread.md` 和 `thread.json`。
3. `research/A_rolling/state/rounds/K000007/input/categories.json` 中 CAT-000002、000008、000009、000014 的完整条目。若需要其他类别则再定向读。
4. 只读查询 `claim A-SUMMER-RIGHTS`、`report LEG-A-SUMMER-RIGHTS@3 --format markdown`，再完整读取 `thread XH-5E402C7220 --format markdown`。该源必须含完整正文与全部已采评论，不能靠片段。
5. 围绕 `XH-5E402C7220`、`交流营`、`纯参观交流`、`不包食宿` 对现行观察、开放记录、观点/报告作必要的窄检索；取真实返回对象后才回读。不要求宽泛穷举或另写同题论文。

不要打开本轮 `research.md` 或父 Review 稿，以便独立判断该观察是否充分、是否过量。你可以读取 `ZH-F3105BFD55` 用于反例或差异检验，但不将不同来源年份、夏令营食宿和预推免食宿直接并成冲突，也不以当前短帖的“山大”自动认定学校全称。

## 要回答的问题

- 这个来源实际走到哪些阶段？交流营参加与预推免获邀/退出如何分别锚定？
- “无招生效力”是作者理解、官方规则，还是研究者结论？有没有可在本轮材料内推进的具体限制或补充？
- 并列放弃理由能支持到哪里？是否应把它同时关联另一既有成熟观点，还是维持只补活动效力观察？
- 既有 `A-SUMMER-RIGHTS` 的摘要与报告边界是否可承接新证据？若需要修订请给具体句子与证据；若无需修订请明确说明。
- 相同来源或同一经历是否已经提交为观察/开放记录？你检索了哪些范围，零命中能够说明什么、不能说明什么？

保存到本任务所在目录：`report.md`、`reading_inventory.json`、`query_inventory.json`、`node_record.json`，必要原始查询输出放 `queries/`。记录真实 canonical task_name、`fork_turns=none`、输入绝对路径、状态、输出路径；报告明确父席需亲核的最小原文块与报告版本。无需 SHA/bytes 或全包核验。完成后把核心结论和实际产物路径回报父 Review。

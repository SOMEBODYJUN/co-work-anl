# 第07篇 Review 的真实辅助核查：分类与语义接续

你是独立的辅助核查者，不是 Research 或最终 Review。只可访问 `/workspace/scratch/f6563645834d/A_Rolling_Ready` 指定包；禁止网络和Library，禁止提交/更改数据库、原始输入、既有成果、提示词和数据工具。仅在本任务目录写产物。无需重复计算SHA/bytes，由Main统一计算。

## 目的

检验第07篇分类增量是否真正改善召回，尤其是英语替代凭证、相对加分、科研支持与复试指导的归属，以及前06同源记录的继承。不要以增加类别或记录数量为目标；提出有来源依据的具体建议，必要时明确保留原案。

## 阅读与工作

1. 完整读当前原文（标题、正文与全部已采集评论）：`/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/07/input/001/thread.md`。本篇3块、无已采集评论。先在报告留下自己的简短理解。
2. 完整读17类快照：`/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/07/input/categories.json`，必要时分块避免输出截断。
3. 读格式约定：`/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/DATA_TOOLS.md`。
4. 再读当前建议：`/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/07/drafts/knowledge_proposal.json`。
5. 定向完整读前06 `decision.json` 中 `p06-16-eligibility-conditions-and-substitute` 条目，以及与当前建议相邻/交叉的相关条目：`/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/07/input/previous/decision.json`。只读相关条目时明确范围，不称全文件全文读取。
6. 判断三件事：(a) 是否有遗漏的可召回内容或不必要类别扩张；(b) 分类定义/边界是否准确且不会混同语言门槛、成果排序、考核表现与接收权限；(c) 更新同源记录是否重复计数，原有效信息是否丢失。每条建议给具体字段、建议文字和来源。

## 交付

- 本目录 `report.md`：首读理解、实际阅读范围、主要结论、建议与理由、明确未核事项；引用 `[src:块ID]`。不要把未检索的政策或统计规律补入。
- 本目录 `completion.json`：真实canonical task_name、status、input_path、report_path、实际读取路径/范围和限制。
- 最终回报真实任务名、实际状态和产物绝对路径。不要改主 `review.md` 或 `decision.json`。

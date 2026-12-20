# 汇合Research真实helper任务

你为本轮汇合Research提供独立语义边界审读；不是最终Review。入口packet：`/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/packets/research/context.md`。本轮phase为pilot_consolidation。

## 范围与输入

- 只访问`/workspace/scratch/f6563645834d/A_Rolling_Ready`包及本轮工作区；不访问网络、Library或其他会话。
- 不修改提示词、数据工具、输入、历史交付、数据库。不提交数据库。
- 先读packet中的共同/角色/指南；再完整读取`input/categories.json`与`input/semantic_batches/001.json`至`006.json`（含每条完整字段）。这些路径均以本轮目录`/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation`为基准。
- 按具体问题回读`input/pilot_articles/01`至`06`的review.md及decision.json；原文可从相应`input/001`至`006/thread.md`及original_run取。
- 最新记录机械接续，不能仅凭记录ID或内容相似认定同源；用provenance与原文核其关系。

## 实际目标

1. 完整审读这6批语义记录，列出本席实际读取的记录ID范围和数目。
2. 审查20类之间是否存在应合并的同义或应保留的不同用途，优先：背景/筛选准则/评价匹配，招生权限/资源转介，考核/备考/来源生产，推荐资格/接收状态/名额时间。
3. 找出本6批中确有的记录重复、过强概括、分类关联遗漏、来源关系与路径基准问题；每条给实际ID、完整引用与修订建议。没有确有问题则说明可保留及具体理由。
4. 仅在实质需要时回查原文或已存完整报告。不要重复整体核验、SHA/bytes、全库校验，由Main/Root承担。

## 输出

写`helpers/research/semantic_boundary_audit/report.md`，须记录真实canonical task_name、读过的完整文件、原文块、判断及证据；可另写结构化`proposals.json`，但不改本轮research.md或drafts。

最终报告实际完成状态、输入路径及产物路径；不能把失败派发或未完成阅读写作完成。不再派helper，以免并发拥挤。完成重要关联后即收口。

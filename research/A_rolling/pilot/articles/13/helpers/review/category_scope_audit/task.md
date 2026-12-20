# 第13篇 Review 辅助核查任务

本任务是 Review 的有限辅助核查，主 Review 自行负责完整研究、旧报告与底层原文回查和最终裁定。仅可访问 `/workspace/scratch/f6563645834d/A_Rolling_Ready` 包内当前任务及所列材料，不访问网络、Library，不改提示词、数据工具、数据库、输入或其他席位成果，不执行提交。

## 输入与顺序

1. `/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/13/input/001/thread.md`：全文四块、采集评论0。先据此在自己的报告留下简短判断。
2. `/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/DATA_TOOLS.md`：重点预调查增量与字段浅合并。
3. `/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/13/input/categories.json`：完整18类。
4. `/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/13/drafts/knowledge_proposal.json`：完整类别增量、10条记录和handoff。

## 具体问题

- 本篇类别增量是否必要且保持已有类别边界？尤其考核公告要求与实际作答、通知体规则与官方认证、培训题型与正式考纲、教师营销身份与招生权限。
- 直接审查语义记录中院内2026、院外2026与2025补选的条件、时间及最终名单适用范围，有无过度确定或丢掉已知事实。
- 对提案类别的数组只做一次必要的旧内容继承核对，指出删失/替换风险；不做文件SHA或重复整体QA。

请用实际原文引用给出可执行的改动建议；允许结论为无需改动，不为了提供发现泛加边界。不得代替主Review检索历史、查网络或认证官方规则。

## 输出与真实状态

仅写到此目录：`helpers/review/category_scope_audit/report.md` 与 `completion.json`。报告记录本人的 canonical task_name、完整实际阅读范围、具体判断和证据；completion.json 记录同一 canonical task_name、`fork_turns: "none"`、输入任务路径、实际状态和产物路径。若受阻，如实说明，不声称完成未做工作。不再派发子helper。

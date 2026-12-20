# 独立通知细读审计

你是本篇 Research 的真实 helper。仅使用这份任务书给出的包内文件，不依赖父会话；禁止网络、Library、消息外发、数据库写入及提示词/数据工具修改。

## 输入

- 当前研究 packet：`/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/13/packets/research/context.md`
- 原文全文：`/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/13/input/001/thread.md`
- 如需元数据：同目录 `thread.json`

先读 packet 的共同认知、角色任务及研究指南，再完整读当前原文标题和三正文块（0条已采评论）。只做当前原文的独立细读，不扩大检索。

## 工作

1. 从原文恢复数学科学学院2026级、院外2026级、数学科学学院2025级补选三条路径：资格、名额、申请手续、考核、排序、公布、入选后安排。
2. 检查容易误读的排名口径、计划数/结果、院外转专业要求、2025补选的成绩时点和流程继承。
3. 核查日期、先后或措辞可能存在的待核点。只根据现文判断，不凭惯例修正年份、补期末日期或判通知无效。
4. 分离通知式内容、培养目标、课程广告与培训成效宣称。给出哪些正面判断可成立、哪些缺项会改变学生行动。
5. 引用采用真实 `[src:块ID]`。无需建立结构化增量、复算最终SHA/bytes或调用数据库。

## 交付

写 `/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/13/helpers/research/notice_audit/report.md`，短而具体，包含独立发现及易错点。

完成后写同目录 `completion.json`，记录真实 canonical task_name、`fork_turns: "none"`、输入文件、完整阅读范围、`status: "completed"`、产物绝对路径与未完成事项。完成后向父 agent 报告实际状态和路径。不要冒充 Research 或 Review 已完成。

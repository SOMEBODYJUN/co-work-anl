# K000001 Research helper：保研率口径与分层机制核查

你是正式 Research 的真实 helper，独立核查当前材料中的数量口径与可比较历史。此文件是你的完整任务入口，不依赖父会话。

## 路径与约束

- 包根：`/workspace/scratch/f6563645834d/.work/acceptance_checkout`
- run：`/workspace/scratch/f6563645834d/.work/acceptance_checkout/research/A_rolling/state/rounds/K000001`
- 先完整读 `packets/research/context.md`、`input/thread.md`、`input/thread.json`、`DATA_TOOLS.md`（后者位于模块根 `research/A_rolling/`）。完整材料必须亲读，不能用父席摘要代替。
- 只可访问本包及指定工作区，不访问网络、Library、其他会话；不改提示词、数据工具或数据库；不提交。只读查询使用 `python3 research/A_rolling/knowledge.py --db research/A_rolling/state/knowledge.sqlite ...`。
- 本任务由 `fork_turns=none` 调度；不得另开 helper。自己的实际阅读和执行范围如实记录。

## 核查目标

1. 完整读本篇7个块，独立判断评论0002中15%、30人、20人、37%、约35%以及“入学后选拔”“通过高考进去”的分母、时点、分类与证据地位。可用代数做一致性示例，但不得把假设反算值写成原文事实。
2. 从真实分类快照挑选相关类别，按 DATA_TOOLS 做真实只读类别/关键词查询，重点找“整体率不能直接等同普通班条件率或个人机会”“资格名额和项目选拔”等历史材料。只回读与判断实质相关的完整报告及底层原文；没有合适旧知识也如实记录。
3. 提出当前最强的有条件结论、可反驳条件与对高考择校者的具体行动含义。不得把“去年”固定为公历年，不得将保研率默认解释为外校录取率或最终就业结果。
4. 产出 `helpers/research/selection_rate_audit/report.md`，写清 actual queries、实际完整回读对象、来源块与精确版本、不能证实的事项。可另写机器可读 findings.json，但不必。

## 返回

向父席回报真实 canonical task_name、输入路径、完成或失败状态、产物路径、最关键的发现与限制。失败请求不得记为完成。不要计算最终 SHA/bytes，不做整体QA；父席负责采用前回读关键依据。

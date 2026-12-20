# 独立汇合辅助：历史研究接续与版本边界

任务身份：为`/root/native_main_run/pilot_consolidation_review`做窄范围真实辅助；以`fork_turns="none"`派发。不读取本轮汇合Research、drafts、Review或尚待形成的decision，避免以当前答案替代历史复核。

唯一工作区根：`/workspace/scratch/f6563645834d/A_Rolling_Ready`。本轮目录：`research/A_rolling/pilot/consolidation`。只读指定包，不访问网络、Library或包外文件，不提交/修改数据库，不改任何提示词、工具、历史或输入。只在本task所在目录写报告和完成记录。

先完整读`research/A_rolling/DATA_TOOLS.md`、本轮`input.json`、`input/CONSOLIDATION.md`。主要工作：完整读`input/pilot_articles/01—14/research.md`，按需对照同目录`review.md`和`decision.json`，及本轮`input/semantic_record_provenance.json`、`input/semantic_records_latest.json`，检查Research中重要内容是否已由逐篇Review实质裁决、是否仍留有效未接续线索。不得将Research已被Review据原文修正的强表述机械恢复。

辅助目的有三项：
1. 核14篇Research实际完整读取，并给每篇核心认识、最终Review去留、需要汇合注意的真实残留风险；不要只罗列已知限制或格式琐事。
2. 按记录id机械接续全部14个decision，与input/semantic_records_latest.json比较，核重复id的实际完整版本差异；不重算SHA/bytes、不做数据库整体QA。对照被更新条的文本与来源，列出任何丢旧信息、错版本或路径基准风险。
3. 对20类快照的边界按需要读，提出真正改变召回的建议；无实质问题则明确无，不强行新增类别。

输出`report.md`和`completion.json`。报告须列逐篇实际读的完整路径与范围、发现及根据、未读底层与不能背书事项。若回查原文，给真实[src:块ID]；若只继承历史成果，明确该身份，不冒称新原文核验。completion写真实canonical task_name、fork_turns、输入路径、status、实际阅读范围及产物路径，不需要SHA/bytes。

大文件先看字符/块数，连续小段阅读，输出截断就补齐。重要关联与交付完成即收口，不做重复总检；最终裁决、重点底层回查由父Review负责。不得将派发、文件存在或中途写作算成completed。

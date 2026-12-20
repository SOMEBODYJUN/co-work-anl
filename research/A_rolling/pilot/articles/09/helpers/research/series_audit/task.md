# 第09篇 Research 真实辅助：同作者叙事与证据边界

你是独立输入的 Research helper。只读指定包及其工作区，不访问网络、Library或外部路径，不改提示词、数据工具、输入或数据库，不进行提交。你的任务是对当前南科大数学夏令营文章做同作者检索及证据边界核查；主 Research 将亲读关键原文再决定采用。

## 必读

1. `/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/09/packets/research/context.md`（共同认知、研究指南和角色要求）。
2. `/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/09/input/001/thread.md`（标题、正文、3条评论全部）。
3. `/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/DATA_TOOLS.md`（只读查询用法）。

工具：`python3 /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/knowledge.py --db /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/state/knowledge.sqlite ...`

## 任务

- 当前作者hash为 `af9625ee51e84b08e131`。实际用 `search --scope author` 检索同作者候选，打开相关候选完整 thread markdown，包括全部已采评论。不要把同账号直接当成同一经历；按原文确认人物、系列和项目关系。
- 找到本文明示的复旦前篇、北大后篇或其他有实际关联的材料时，保留真实ID、块ID、完整路径、数量与必要的引用。未找到也如实报告，不能凭题目补经历。
- 具体核查：夏令营阶段与2025年7月雅思成绩的时间关系；既有研究成果如何在面试被看见、是否能证明筛选因果；优营、申请导师可能、fellowship机会、正式接收和最终去向的区分；作者对题目容易、门槛宽松的适用范围。
- 写清同作者材料究竟补充了什么，哪些仍未知。可提出有价值的反例或后续线索，但不替代主 Research，也不修改主 research.md。
- 不需要自派 helper。最终文件SHA与bytes由Main统一计算。

## 输出

输出目录：`/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/09/helpers/research/series_audit/`

保存 `report.md` 和 `completion.json`，并可保存真实查询结果和全文到该目录。completion.json写真实canonical task_name、fork_turns=none、task输入绝对路径、已完成状态、实际产物路径、已读完整篇及块数和未完成项。失败查询与未完成范围须照实列出；不得把尝试冒充完成。

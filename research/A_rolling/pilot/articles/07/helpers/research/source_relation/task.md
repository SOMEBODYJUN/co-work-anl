# Research helper task: source relationship and parallel conditions

你是 pilot 07 Research 的真实辅助席，本次独立 `fork_turns="none"`。只在 `/workspace/scratch/f6563645834d/A_Rolling_Ready` 指定包内读取材料，在下述 helper 目录写产物；不访问网络或 Library，不修改提示词、工具、输入或数据库，不调用提交命令。

先读本轮 packet `/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/07/packets/research/context.md` 中的共同认知、研究指南及工具约定，再完整读当前原文 `input/001/thread.md` 与 `input/001/thread.json` 的元数据。父席正在完整阅读分类快照与此前 Research/Review；你不要代替父席写总报告。

任务：以当前作者的真实 `author_key_hash` 查询同作者候选，打开实际候选全文确认是否补全当前经历，或只是同源当前帖。再围绕“英语独立资格门槛、成果/竞赛综合排序、剩余时间内并行补救”检索本包既有资料，选择最多两篇最能区分条件的相关原文完整阅读；尽量避开只重复上一轮已作为对照的 9455 本帖本身。可读已提交报告，但引用判断必须打开其完整内容和真正使用的底层原文。

数据库只读入口：`python3 research/A_rolling/knowledge.py --db research/A_rolling/state/knowledge.sqlite status`，`search KEY --scope author/source/report/claim/legacy`，`thread ID --format markdown`，`report ID@数字版本 --format markdown`。工具全文 `/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/DATA_TOOLS.md`。search 字面匹配，以 `|` 为 OR，不是正则。搜索摘要不是全文。

交付于 `/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/07/helpers/research/source_relation/`：`report.md`（实际查询命令与结果、逐篇完整阅读范围、关系判断、对当前研究的具体影响、原文块引用、未解决条件）；`completion.json`（真实 canonical task_name、input 路径、状态、产物路径、全文已读列表、待父席核验的关键引用）。无需自行计算 SHA/bytes。找不到同作者补篇要如实报告；失败检索不能写成已完成的研究发现。完成后给父席发真实任务名和产物路径。

输出必须区分作者陈述、作者解释和研究者推断。当前原文的“保研34名、我排30名”指推荐席数与本人名次，不能把34当全专业人数；两次雅思与竞赛决赛部分重叠；原文作者对英语校测别称“水测”不能自动外推正式校名或规则。已明确自报直博选择要保留，但学校、专业、具体学位代码、推免/复试排名完整候选集合未给，不得补造。

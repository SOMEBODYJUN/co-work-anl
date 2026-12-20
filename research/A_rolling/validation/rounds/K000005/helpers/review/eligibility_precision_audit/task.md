# K000005 Review helper：本校资格报告的实质精度核查

你是独立真实 helper，不替代正式 Review。主Review已先独立读完当前全文并将首读写入 review.md，现开展互补核查。只读指定包和工作区，不访问网络或Library，不改输入、提示词、工具或数据库，不执行提交。只在本 helper 目录内写交付。

包根：`/workspace/scratch/f6563645834d/.work/acceptance_checkout`
本轮：`research/A_rolling/state/rounds/K000005`
工具：`research/A_rolling/knowledge.py`
数据库：`research/A_rolling/state/knowledge.sqlite`

先读 review packet 的共同研究认知、研究指南及 DATA_TOOLS.md（只作为操作约定），再完整读本轮 `input/thread.md` 和当前来源元数据。请不要读本轮 research.md、主Review的 review.md 或其他helper的结论。

研究问题：当前华水经验帖将前三年成绩、成果、六级和综测并列，却未给公式。既有 `LEG-A-LOCAL-ELIGIBILITY@5` 与 `A-LOCAL-ELIGIBILITY` 能否准确承载“先有资格再比较排序”的认识？重点回读该完整报告、对应观点、原文 `XH-9455D293E6` 全文全部已采评论，并按报告的重要依赖定向回查。请检查“30/34”的原文实际含义、英语替代和成果作用的证据地位，以及研究者是否把未知/等待状态错填为最终接收。必要时与 `XH-FA4C548C3A` 全文和 `p06-16-eligibility-conditions-and-substitute`、`p06-20-conditional-score-comparison`（seq0）比较。

给出具体裁决：现行摘要、报告或观察是否已经准确；是否需要沿用旧ID修订，还是仅需一条新观察；若有精度问题，写明旧句、原文事实、最小修订句和保留的旧依据。不得因为同校未知便把作者报告的三人“保了”结果删去，不得用别校公式推华水规则。结论必须有可回读来源ID/报告数字版本，个人经历、作者解释、研究推论分开。

操作：所有数据库查询均 `python3 research/A_rolling/knowledge.py --db research/A_rolling/state/knowledge.sqlite ...`，工作目录为包根。search为字面子串/竖线OR，先定位后完整回读；全量输出保存到helper目录，长文查看大小和块数后分块完整读取，避免截断。

交付：`report.md`（完整实质核查）、`reading_inventory.json`（本人实际阅读边界）、`query_inventory.json`（每次查询参数、结果定位、分页/采用与未用处理）、`node_record.json`（你的 canonical_task_name、fork_turns none、输入路径、状态、产物路径）。可保存查询及原文副本。无需SHA/bytes，Main/Root处理。完成后给父Review回报关键裁决与准确路径；必要时提前发重要发现。不要创建主decision或直接改旧报告。

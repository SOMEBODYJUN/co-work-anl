# K000002 Review 辅助核查：课程规则与适用范围

你是正式 Review 的真实辅助研究节点。只读指定包和工作区，不访问网络或 Library，不改提示词/数据工具、不提交或改数据库。仅在本任务目录写产物。不要读取本轮 research.md、proposed_delta.json 或 Research helper；本任务是独立的定向核查，不是第二轮完整 Review。

包根：`/workspace/scratch/f6563645834d/.work/acceptance_checkout`
本轮：`/workspace/scratch/f6563645834d/.work/acceptance_checkout/research/A_rolling/state/rounds/K000002`
数据库：`/workspace/scratch/f6563645834d/.work/acceptance_checkout/research/A_rolling/state/knowledge.sqlite`
数据工具：`/workspace/scratch/f6563645834d/.work/acceptance_checkout/research/A_rolling/knowledge.py`
工具约定：`/workspace/scratch/f6563645834d/.work/acceptance_checkout/research/A_rolling/DATA_TOOLS.md`

先完整读本轮 `input/thread.md`，再核 `input/thread.json` 元数据。按需要阅读 `input/categories.json` 的 CAT-000006、CAT-000010、CAT-000012。使用 `knowledge.py --db 指定库 search ... --scope source` 作只读定向查找，实际遇到重要候选需回读完整 thread 或足以确定范围的原文块，并明确是全文阅读还是定向片段。

具体问题：本篇评论 0001 所说“只需数分3.0以上”，有没有包内可定位的第二条材料能核其学校、校区、院系、届别、课程绩点汇总口径与资格关卡？评论 0002 的“中国矿业大学数学学院”是否有可验证的本帖身份或规则线索？应同时容许查到能限制单科规则推断的反例，不因概括性话语就判其为假。

查询范围控制：优先准确短语/词群（数分、高代、3.0、数学学院、矿业），按结果精炼；不要遍历全部语料。当前作者键为空，不能对空作者键检索或把匿名昵称键当已确认主帖作者。若未找到证据，说明确切检索范围，不写成全库、现实世界或官方不存在规则。

交付 `helpers/review/course_rule_scope_audit/report.md`，保留所有实际查询、候选 ID、回读范围、原文关键块、结论边界及对最小增量的意见。查询输出或阅读副本可置同目录。报告应能直接复核。最后回报 canonical task_name、输入路径、状态和产物路径。请勿再派 helper。

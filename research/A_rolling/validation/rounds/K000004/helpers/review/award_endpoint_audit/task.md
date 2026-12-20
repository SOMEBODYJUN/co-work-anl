# K000004 Review 辅助核查任务

你是本轮正式 Review 的真实 helper，负责一个独立的旧知识纠偏问题，不替代父 Review，也不读取本轮 research.md 或 proposed_delta.json 后照抄答案。

## 工作区与权限

- repo: /workspace/scratch/f6563645834d/.work/acceptance_checkout
- run: /workspace/scratch/f6563645834d/.work/acceptance_checkout/research/A_rolling/state/rounds/K000004
- tool: /workspace/scratch/f6563645834d/.work/acceptance_checkout/research/A_rolling/knowledge.py
- db: /workspace/scratch/f6563645834d/.work/acceptance_checkout/research/A_rolling/state/knowledge.sqlite
- 仅查询既有数据库与包内资料，仅写本任务目录；不访问网络、Library，不改提示词、输入、工具或数据库，不提交。不要做SHA/bytes或整体QA。

先读 DATA_TOOLS.md 及 context/RESEARCH_GUIDE.md 的研究操作；当前 input/thread.md 和 input/thread.json 可用于理解本轮高中竞赛营对象。你的任务不是重新完成整个正式席位，而是核查下述旧观点及证据边界。

## 独立核查问题

旧观点 A-AWARD-RECOGNITION 的当前版本及报告 LEG-A-AWARD-RECOGNITION@2 被用于区分竞赛准备、奖项、能力展示、制度认定和接收。请通过只读工具取回完整 claim、report，亲读报告所据三篇 TI-ADD487FC07、ZH-02597860BC、XH-C9F8335D90 的标题、正文和全部已采集评论。

核对报告及观点摘要中每个核心属性，尤其复数“我们”究竟支持多人分别获奖，还是材料真明示团队参赛、团队获奖。不要因复数代词自行补团队赛制，也不要因缺属性取消实际奖项结果。分别列出：已报告事实、作者解释、旧报告推断、可保存的机制关系、需要删除或限定的额外属性。确认具体奖级、主体、学段、先后与认定规则是否被混接。

必要时以具体原句或赛事名在已提交知识里有限查询，检查同一个观点其他版本及关系。只为解决当前语义风险搜索，记录limit/offset/实际命中与阅读范围；不将检索片段当完整证据，不新增异题研究。给出是否需要旧观点/报告最小修订的明确建议及理由；如需修订，提供修订句及需保留的有效旧论证和引用。

## 交付

写 report.md、node_record.json、reading_inventory.json、query_inventory.json，必要的只读原文/报告副本保存在本目录。node_record写你的真实 canonical task_name、fork_turns=none、本任务输入路径、completed状态、实际产物和父Review需亲回的关键块。报告须注明完整阅读和定向回查的不同范围。

完成后向父 Review 报告核心裁决、证据入口和产物；不写根 decision.json，不修改根 research.md/review.md/experience.md。完整研究和必要证据齐备即收口。

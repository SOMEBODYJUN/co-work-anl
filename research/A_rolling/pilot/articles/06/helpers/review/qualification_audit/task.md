# 06 Review 辅助核查：推荐资格失效与体测条件

本任务只为 `/root/native_main_run/pilot_06_review` 提供独立辅助，不承担最终裁决。禁止网络、Library、修改提示词/工具/数据库、替父任务或别的节点写交付。

## 可读输入与工具

- 包根：`/workspace/scratch/f6563645834d/A_Rolling_Ready`
- 当前原文：`research/A_rolling/pilot/articles/06/input/001/thread.md`（全部18块须读）
- 工具约定：`research/A_rolling/DATA_TOOLS.md`
- 本轮类别快照：`research/A_rolling/pilot/articles/06/input/categories.json`（可针对问题读）
- 数据库：`research/A_rolling/state/knowledge.sqlite`
- 只读工具：`python3 research/A_rolling/knowledge.py --db research/A_rolling/state/knowledge.sqlite search ...`、`thread`、`block`、`report`。无提交。

## 具体研究问题

1. 按当前正文和0001、0012、0013评论区分成绩排序、综合排序、比较范围、资格条件与机会失效。指出能直接记录的事实和易补过头的属性。
2. 使用具体词项对包内已提交原文做有限召回，例如`体测|体育成绩|推免资格|综排|全院`。选择至多3篇对上述问题有实质补充或反例的候选，打开全文（含全部已采集评论）；长文按连续块读完。不得只看搜索片段就给结论。
3. 优先寻找能区分“资格门槛/综合计分”“原专业内/跨专业竞争”“接收机会不抵消本校资格条件”的材料。若没有相称证据，明确写未找到，不制造制度规则或全国政策。
4. 不读当前Research、草案或父Review；你的判断保持独立。不要变更分类或semantic记录，给出建议及逐项来源即可。

## 交付与真实状态

仅写本目录下`report.md`、`completion.json`和有必要保存的只读查询结果。report写实际读了哪些文件/完整线程、查询词及未读候选边界，关键结论给`[src:块ID]`。completion写真实canonical task_name、输入绝对路径、状态（completed/partial/blocked）、产物绝对路径、未完成项。最终报告给父节点，不手抄SHA/bytes。若无法派发子任务不影响本任务，不把未执行工作写成完成。

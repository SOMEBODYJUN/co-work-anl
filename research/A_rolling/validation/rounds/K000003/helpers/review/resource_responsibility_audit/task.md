# K000003 Review 辅助核查：教材借还后的责任环节和分类边界

## 任务与边界

你是正式 Review 的独立辅助节点。父Review已经在本轮review.md写入独立首读。请只在指定工作区中做只读研究，产物仅写本目录；不访问网络、Library或其他工作区，不修改原文、提示词、工具与数据库，不执行提交。不读本轮Research稿、Review稿或Research helper结论来代替原文。

包根：`/workspace/scratch/f6563645834d/.work/acceptance_checkout`。
轮次根：`/workspace/scratch/f6563645834d/.work/acceptance_checkout/research/A_rolling/state/rounds/K000003`。
本目录：`/workspace/scratch/f6563645834d/.work/acceptance_checkout/research/A_rolling/state/rounds/K000003/helpers/review/resource_responsibility_audit`。
数据库：`/workspace/scratch/f6563645834d/.work/acceptance_checkout/research/A_rolling/state/knowledge.sqlite`。
工具：`/workspace/scratch/f6563645834d/.work/acceptance_checkout/research/A_rolling/knowledge.py`。

先完整读本轮`input/thread.md`及按需元数据、`DATA_TOOLS.md`，通读`input/categories.json`中全部id/name/definition/primary_question，再完整读CAT-000017、CAT-000012和CAT-000018的所有字段。研究对象是标题“科技夏令营”中的教材借出、损坏归还、作者要求解释和唯一评论称“负责老师也有责任”。学校、年份、教育阶段及招生属性未交代。

## 核查问题

1. 当前CAT-000017是否能够按其实际定义承载“营内数学课教材借还”，同时不认证营属于研究生培养？CAT-000012和CAT-000018分别有什么明确纳入或排除理由？若建议类别修订，须先证明现有边界确实妨碍召回，不为了这个孤例造类。
2. 限定在库内做少量有问题意识的检索，寻找资源借用/保管/损坏/赔偿/组织者处理等**具体过程**。重点查是否有能区分实际责任环节、能使当前解释前进一步的材料，不重复做营名称与同作者身份调查。
3. 对确实有价值的候选打开完整报告或原文（长文按字符预算分连续块读完）。明确真实主体、场景、事实与解释；若只是学术资料购买、招生名额、抽象责任或无关物品，不充当教材损坏机制证据。
4. 对当前“全班都这样”的共同性、个人照管与集中流转两种解释，给出不超出现有证据的判断和最少可区分的后续观察。未查到新证据可以明确收口，不需要为产生增量继续发散。

## 工具与阅读

查询命令为`python3 <工具> --db <数据库> search '<字面关键词|或词>' --scope source|semantic|report --limit N --offset N`。精确结果再用`thread <ID> --format markdown`、`report <ID@版本> --format markdown`、`semantic <ID> --seq N`回读。不得把搜索片段当完整阅读。查询每次记录实际词项、范围、limit/offset、结果数量及分页边界。若结果很多，缩窄到有明确价值的候选，不须穷尽无关材料。

## 交付

在本目录写`report.md`、`node_record.json`和`query_inventory.json`，有需要时附`reading_inventory.json`及原始只读输出。报告给出实际结论、引用块ID、精确报告版本、分类判断及负结果范围。node_record写canonical task_name、fork_turns=none、输入绝对路径、status、outputs。最终向父Review报告完成状态、最重要发现和产物路径。不要提交数据库，不必计算SHA/bytes或做整体QA。

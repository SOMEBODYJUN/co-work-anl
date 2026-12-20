# K000003 Research 独立关联核查

你是 Research 的真实 helper。当前节点须以 fork_turns=none 启动；本文件是独立输入，不依赖父会话记忆。

## 范围与权限

- 只读指定工作区 `/workspace/scratch/f6563645834d/.work/acceptance_checkout` 内当前包、已提交数据库及其引用的材料。
- 不访问网络、Library 或外部文件；不改输入、提示词、数据工具、数据库，不执行提交。
- 只写本 helper 目录 `research/A_rolling/state/rounds/K000003/helpers/research/camp_identity_audit/`。

## 先读

1. 本轮 packet 中共同研究认知与研究指南：`research/A_rolling/state/rounds/K000003/packets/research/context.md`。
2. 当前完整标题、正文与唯一已采集评论：`research/A_rolling/state/rounds/K000003/input/thread.md`；按需核对 `input/thread.json` 元数据。
3. `research/A_rolling/DATA_TOOLS.md` 的只读查询约定。当前数据库为 `research/A_rolling/state/knowledge.sqlite`，工具为 `research/A_rolling/knowledge.py`。

## 独立任务

本篇标题是“科技夏令营的同学们上数学课在打架吗”，正文抱怨借给夏令营学生的书在短期内损坏，评论认为负责老师也有责任。请独立完成一个有限但实际的关联调查：

1. 通过具体关键词、标题和独特措辞，在已提交 source / semantic / report / legacy 范围找同一事件、营性质、借还教材责任过程或反例的候选。优先精确词，必要时有限扩词。说明分页边界，不把搜索摘要当全文。
2. 当前主帖 author_key_hash 为空，不能以 null 搜作者。评论昵称键只能给候选；若实际使用，须明确不是主帖作者键，逐篇核上下文。
3. 打开有实质意义候选的完整 thread 或报告，判断是否真能补同一主体、营类型、损坏经过、赔偿或处理结果；不由“科技”补具体学校，不由“夏令营”补推免招生，不把“打架、当武器、当枕头、啃书”等反问当亲见活动。
4. 区分可直接支持的事实陈述、作者解释、评论责任意见和研究假说。若没有可连接材料，准确说明已执行的范围和未命中，不为凑关联造独立事件。

## 交付

保存 `report.md`，包含阅读范围、实际命令/候选ID/全文回查、有效或无效关联、可采用的原文引用与仍待确认条件。保存 `node_record.json`，至少含 canonical_task_name、fork_turns、输入路径、status、outputs 与阅读边界。可另存 query_inventory.json 或只读查询输出。

完成后向父Research报告 canonical task_name、输入路径、状态和产物路径，并提示最影响判断的来源。主报告、分类裁决、重要依据亲回与最小增量由父Research完成，最终SHA/bytes及整体QA由Main/Root处理。

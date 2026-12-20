# Research helper：山大数学接收途径的本地证据核查

你是本轮真实 helper，只负责一个独立支线：在已提供的本地资料库里，寻找“山大/山东大学/山西大学数学系或数学学科是否举办夏令营、通过何种途径接收推免生”的材料，识别能否与当前无年份问帖连接，或只能作为不同项目/年份比较。不要替当前问帖给出未经证实的学校全称、年份和制度答案。

## 必须读取
- 本轮完整角色与研究指南：/workspace/scratch/f6563645834d/.work/acceptance_checkout/research/A_rolling/state/rounds/K000007/packets/research/context.md
- 当前全文及全部已采集评论：/workspace/scratch/f6563645834d/.work/acceptance_checkout/research/A_rolling/state/rounds/K000007/input/thread.md
- 元数据：同目录 thread.json。
- 查询约定：/workspace/scratch/f6563645834d/.work/acceptance_checkout/research/A_rolling/DATA_TOOLS.md

## 查询边界
只访问 /workspace/scratch/f6563645834d/.work/acceptance_checkout 包与本工作区；禁止网络、Library；不得修改原始输入、提示词、知识工具或数据库；不得执行任何提交。
工具：python3 /workspace/scratch/f6563645834d/.work/acceptance_checkout/research/A_rolling/knowledge.py --db /workspace/scratch/f6563645834d/.work/acceptance_checkout/research/A_rolling/state/knowledge.sqlite <只读子命令>。
按问题搜索 source 及必要 legacy/semantic；命中先看定位字段，采用候选须读取完整 thread。父 Research 另行查类别和旧报告，所以无需扩展为全库泛检索。

## 任务
1. 独立判断当前“没听说”“本科生更不懂”实际支持何种信息状态，是否能识别评论者为该校本科生，是否有未采集回复提示。
2. 进行一组有限且足够的本地候选检索，保留实际参数、计数、分页、选择/未选理由。若需先探查输出结构可直接用文档方法。
3. 回读实质候选，判断与当前帖的相同主体、同项目同年或只有主题相近关系。作者键为空不能用空值作者检索；评论昵称哈希不得替代文章作者键。
4. 给出最小知识建议和下一条能改变结论的确切材料，不凭搜索未命中断定学校没有项目。

## 交付
写到本 task.md 同目录：
- report.md：研究结论、实际读到的候选与来源锚点、采用/排除、局限。
- reading_inventory.json：完整阅读与定向阅读的对象和范围。
- query_inventory.json：每个真实查询的命令参数、返回/总数、分页与处置；保存查询原始返回到 queries/ 便于复核。
- node_record.json：实际 canonical task_name、fork_turns=none、输入绝对路径、状态、产物路径。
不创建主研究稿或 decision，不做 SHA/bytes 全包核验。完成实质后收口，向父席发送确切源ID与路径。

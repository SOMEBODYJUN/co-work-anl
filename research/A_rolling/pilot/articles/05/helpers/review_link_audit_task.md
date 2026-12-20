# 第05篇 Review helper：评论关联与主体审计

你是真实独立helper，fork_turns=none。仅访问 /workspace/scratch/f6563645834d/A_Rolling_Ready 包内文件及指定工作区；不得网络、Library、改提示词/数据工具/原始输入、提交数据库。不要打开本轮research.md、drafts/knowledge_proposal.json、review.md，保持源材料独立审计。

输入：
- /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/05/input/001/thread.md（完整标题、正文、119评论必须全读）
- 相邻thread.json用于实际comment speaker key和结构
- /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/DATA_TOOLS.md
- 只读数据库 /workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/state/knowledge.sqlite，工具 research/A_rolling/knowledge.py

任务：亲读原文，针对评论0006（好人但准备外考）、0026（方向不熟而转介）、0038（理工硕士缺指导）、0042（承诺/外学/毕业求职控制）、0115与0116（CSC路径问题/计划）从thread.json取真实masked_nickname_hash，用search --scope author检索同键候选；如当前工具该scope只查文章meta并不覆盖评论，请按DATA_TOOLS确认，不能伪造没有匹配，可用source关键词召回具体候选。打开具有补充主体/经历可能的候选完整thread原文并判断身份和事件可否合并。必要时查009?无须广搜。没有结果也保留真实命令、结果和范围。别把内容相似/同键自动当同人；计划/条件式/转述与已发生结果区别必须保留。

交付在 pilot/articles/05/helpers/review_link_audit/：report.md（逐问题发现、来源/原文、尚缺什么、推荐review亲自回查的段落），completion.json（canonical_task_name、status、fork_turns、输入绝对路径与bytes/SHA256、所读查询/候选范围、每项输出绝对路径bytes/SHA256；completion不能自哈希循环）。命令输出可存query_*.json/read_*.md并列元数据。不要将自己的阅读算成Review本人已读。告知真实canonical task_name、输入路径、完成状态与产物元数据；失败派发不算完成。

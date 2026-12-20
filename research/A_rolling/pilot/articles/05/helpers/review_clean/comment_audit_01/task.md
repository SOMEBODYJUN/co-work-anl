# 第05篇Review的真实辅助核查任务

工作包根：/workspace/scratch/f6563645834d/A_Rolling_Ready
本轮：research/A_rolling/pilot/articles/05
数据库（只读）：research/A_rolling/state/knowledge.sqlite

你是辅助核查，不承担最终Review裁决。请独立完整读本轮input/001/thread.md（标题、正文及119条评论）及DATA_TOOLS.md。需要研究认知时读packets/review_clean/context.md的共同提示词和研究指南；不要打开当前research.md、drafts/knowledge_proposal.json或review.md，保持对评论材料的独立判断。

核查重点：

1. 将评论中有事实内容的叙述按主体（本人、认识者、见闻、假设、评语）、培养阶段、实际动作、目标/状态和结果区分，检出容易被误读或遗漏的细节。
2. 按thread.json核parent/is_author/昵称键/子评论计数和重复内容。不要虚构回复关系、作者答复或独立样本数量。
3. 对评论0006、0026、0042、0067、0115、0116的昵称键作只读author检索。搜索命中只是候选；选中候选须打开完整thread原文，依据内容说明是否补同一事件或只是同键。若命中多而缺可核连接，保留检索范围，避免虚构穷尽。
4. 提出能改变研究解释的具体增补或边界，特别是自律/指导、学术能力/方向、资源拥有/分享、导师干预/时间劳动、CSC/联合培养与出国状态。保持原文事实、评论解释、你的推断分层。

你可以运行knowledge.py的status/search/thread/block/report等只读命令；不提交数据库、不修改提示词、工具、输入或其他角色的文件。只访问此包和上述指定工作区，不访问网络或Library，不读取包外文件。不要创建下级helper。

所有新输入、查询输出和产物仅写在本任务目录：
/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/05/helpers/review_clean/comment_audit_01/

交付report.md及completion.json。completion.json记录真实canonical task_name、输入路径、实际打开的完整/定向阅读范围、查询命令与输出路径、交付路径和completed状态；不要自己宣称未完成的范围。最终SHA/bytes由Main统一计算，你无须提供。工具输出受截断必须补读遗漏后再声称完整读过。

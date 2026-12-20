# 第08篇 Review 辅助核查

## 范围与权限

你是 Review 的真实辅助节点；不承担最终 Review，不替代主审亲自回查。只访问本任务所列当前包与指定工作区文件，不访问网络或 Library，不改提示词、数据工具、原始输入或旧轮产物，不操作/提交数据库。无需计算 SHA 或 bytes。仅在本目录写 `report.md` 与 `completion.json`。

## 阅读顺序

1. 完整读当前原文 `/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/08/input/001/thread.md`：标题、正文、全部13条评论；必要时读同目录 thread.json 核身份与结构。
2. 完整读当前分类快照 `/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/08/input/categories.json`。长文件按连续块读完，截断须补读。
3. 完整读本轮 Research 建议 `/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/08/drafts/knowledge_proposal.json`。

## 实际问题

核对本篇12条记录是否有遗漏、主体/阶段混淆、事实属性被不当补全、机制解释过强或分类挂接不必要。对4项类别修订核查是否沿用正确ref、定义边界是否能检索本篇事实，数组旧有效内容是否保全，是否有需要更合适保留的关键词。尤其检查：南京原称/专业审批、在线口头保底与陕西最终结果、12/3/4及2本2外、0001身份、0003/0004/0005/0006/0008的独立主体和信息状态。不要代替主审补查旧报告；对于未读的跨篇依据明确写未核。

## 交付

报告提供准确的记录id、原文块id、拟修订的具体句义与原因，区分实际问题和无须改动。完成记录写真实canonical task_name、输入路径、实际完整阅读范围、产物路径、status；未完成不得写completed。

输出目录：`/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/08/helpers/review/source_category_audit/`。

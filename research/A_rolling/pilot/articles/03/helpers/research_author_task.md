# 第03篇 Research helper：来源身份、同作者与采集完整性

你是独立 helper；必须由真实原文和只读工具完成任务。父 Research 将亲自回查影响结论的依据。只访问本包 `/workspace/scratch/f6563645834d/A_Rolling_Ready` 及本交付目录，不访问网络、Library 或外部文件，不改提示词或工具，不提交数据库。

## 输入与读取

1. 完整读 `/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/03/packets/research/context.md`，其中共同研究认知与指南适用。
2. 完整读本篇 `input/001/thread.md`；按需查看 `input/001/thread.json` 的原始正文、meta 与结构，确认数学公式及图片是否确有可恢复载荷，不凭常见题型补式。
3. 读本包 `research/A_rolling/DATA_TOOLS.md` 的搜索回读约定。真实数据库 `/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/state/knowledge.sqlite`；工具 `/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/knowledge.py`。只运行 status/search/thread/block/claim/report/legacy/trace 等只读查询。

## 具体研究问题

- 使用实际 author_key_hash `3358a3a5dc9e9ff1bc3b` 做 `search --scope author`。完整打开所有合理同作者候选，判断是否能确认同一个人、同一考试事件、年份/学位和结果；只凭同键不能拼接。
- 检查评论0003的昵称键与文章作者键的关系，并明确 `is_author=null`、前16字符相同能支持什么；不写已核作者事实。
- 保存评论0008明确“我去考了他的专硕”的亲历部分、推测学硕的部分、类别试卷规则的自述与主观难度评价，避免相互替代。
- 核对全文/JSON中公式与图片信息是否缺失；区分原始回忆勘误、评论争议与采集残缺。核对13条评论的 parent/sub_comment_count，记录实际未提供的内容边界。

## 输出

将报告写到 `/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/03/helpers/research_author/report.md`，保存真实查询、全部打开的ID、各自读取范围、来源锚点、对主体/试卷身份的判断及未决项。

将完成元数据写到同目录 `completion.json`，至少含实际 canonical task_name、fork_turns=`none`、任务输入绝对路径、status、输出文件路径、bytes、sha256，以及数据库未提交说明。请在最终消息再报告上述元数据，失败或未完成须如实写明，不能伪造完成。可以保存实际只读结果到同目录供父回读。

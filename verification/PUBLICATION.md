# 两包完整发布记录

用户在本轮明确表示：

> 明确同意将两个包中的原始语料、数据库和历史对话公开发布到这个 GitHub 仓库

适用目标为既定的公开仓库 `SOMEBODYJUN/co-work-anl`、分支 `college-analyses`。本轮先阅读、回查与讨论，再恢复资产并发布。授权覆盖两个包全部内容；账号凭据和Token始终在仓库外。

## 文件与历史

- 认知包全部7个文件原字节保存于 `research/knowledge_transfer/`。
- 仓库包全部652个文件已导入；根README/AGENTS/HANDOFF、清单及当前决策按现状调整，5份原版本逐字节保存在 `verification/handoff_original/`。其他原文件不改。
- 上一轮纠正文件原件保存于 `verification/history/ROUND3_READING_CORRECTION.md`，内容中的“本次”及672文件是其历史状态，不是本轮文件计数或提交号。
- 从远端 `8ae6f2504d8f5ead86d94ce1733d50466adaa0b7` 正常追加；不重建根，不并回旧 `74a7978` 历史。上轮未推送的临时提交 `2f805ac` 不存在于当前工作区，本轮重建实际树并取得新的提交号。

## 本轮核验

输入阶段运行原 `scripts/verify_package.py`：651项清单的字节、SHA、SQLite完整性/数量及正文评论导出全部通过；认知包6项原SHA清单全部匹配。

导入后逐项比对两个ZIP的659个原件及映射，生成当前清单，再运行同一只读核验入口。完整结果在 `PUBLICATION_CHECKS.json`；不包含Token值。文件完整性与旧程序运行情况不代表语义准确率或新方法效果。

本次阅读范围、讨论及动作修正在 `READING_REVIEW.md`。`INTAKE.md` 和恢复包中的重放记录保留为当时记录，本轮不冒称再次运行那些模型。缺失原件继续按根 `MISSING.md` 保留。

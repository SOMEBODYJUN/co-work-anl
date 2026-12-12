# Boss2 个人研究工作区

状态：平台准备完成，待用户分配任务。这里是编号身份，不永久对应 A/B/C；没有运行中的代理。

先读根 AGENTS、认知原文和 verification/READING_REVIEW.md，再读本目录 TASK.md 与 journal.md。通过独立 clone 的 work.py start --actor Boss2 --save college-analysis --branch college-analyses --resume 接续。

资料可直接访问：data/sources/ 的原文和评论、data/current/ 的冻结库、research/A/ 的三轮阅读与V5-p2、research/B/ 的恢复脚本与保存结果、verification/RECOVERY.md 的真实入口。数据库只读，在本目录或本人 RUN 副本试验。

个人工作可自由分目录，有接续价值就写 journal、checkpoint，不等待结果成熟。保存本人目录：

```sh
python3 work.py checkpoint archives/college-analysis/workspaces/Boss2 -m 'Boss2：具体进展与下一步'
```

研究路径超出本目录时一并显式传入 checkpoint。跨 Boss 已推送材料通过 sync 后读取，或 work.py visit <Boss编号> --path journal.md；不能从保存的ID推断代理在线。

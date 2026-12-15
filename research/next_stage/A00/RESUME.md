# Work A 恢复入口

Boss1 在 college-analyses 从 04ca631 启动 A00、A02。先核 Git 实际版本，再看 [活动任务表](../../../plans/next_work_20261214/TASK_CLAIMS.csv) 和 [Work A 工单](../../../plans/next_work_20261214/package/prompts/01_WORK_A.md)。冻结选材与语料指纹见 [seed_manifest.json](seed_manifest.json)。本轮 8 个已知曝光范围外的候选来源族，按长度、评论及体裁的可复现规则分成两批，不能证明过去无人读过。代码的逻辑族用于隔离，不用来直接认定同一人。

批1种子共 8,883 个正文和评论字符，34 条采集评论。由新读者和预判席分别锁首稿，主控超出该席的实读另记。后续批次开题前不要查看当前答案；勿把持久化派工ID当现存在线会话。第一批主控独立原文预判及5条查询已保存，后续裁决与传播结果另报。

按已有工具回放。若需要恢复相同批1候选范围，使用保存的冻结清单，排除后批 family_members 的正文及评论。首个 cache 已实际建成，含 2,230 正文、6,242 评论。既有全库原件与缓存构建输入均用原SHA核验。可用复建代码 [freeze_seeds.py](freeze_seeds.py) 内的 build_batch1_cache 传已冻结清单；重新选材无需用于接续，也不能在更晚HEAD冒称重抽同一集合。

[历史阅读方法与全库工具](../../A/20261212_language_study/README_TOOLS.md) · [Boss1工作区](../../../archives/college-analysis/workspaces/Boss1/TASK.md)

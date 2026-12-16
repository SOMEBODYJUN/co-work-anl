# Work A 恢复入口

本轮 A01 和 G01_A 正在连续处理全库，实际覆盖和当前未完批次见 [全库接续](../G01_A/RESUME.md)。A02 原来余下的 E815 及两条榜首候选已完成原文回查，详见[续查结果](../A02/same_work_continuation/README.md)。

两批首读、真实补证和消费者现已入库。[第二批结果](BATCH2.md) 接到 [A01 现行准备说明](../A01/consumers/current_preparation.md)。A01 的 [覆盖表](../A01/reading_manifest.csv) 与[版本台账](../A01/claims.jsonl) 可按来源接续。A02 另交 [同作两场查证](../A02/same_work_followup/comparison.md) 与 B03 的证据回复。首批旧版与第二批独立预判均可回查。[A03新窗口](../A03/RESULTS.md) 选齐12串，未节省复核。[独立接手](../G00_A/README.md) 的两题均形成可用说明。下一轮扩大复核窗口检验成本，其他覆盖资格按活动表登记。

Boss1 在 college-analyses 从 04ca631 启动 A00、A02。先核 Git 实际版本，再看 [活动任务表](../../../plans/next_work_20261214/TASK_CLAIMS.csv) 和 [Work A 工单](../../../plans/next_work_20261214/package/prompts/01_WORK_A.md)。冻结选材与语料指纹见 [seed_manifest.json](seed_manifest.json)。本轮 8 个已知曝光范围外的候选来源族，按长度、评论及体裁的可复现规则分成两批，不能证明过去无人读过。代码的逻辑族用于隔离，不用来直接认定同一人。

批1种子共 8,883 个正文和评论字符，34 条采集评论。由新读者和预判席分别锁首稿，主控超出该席的实读另记。后续批次开题前不要查看当前答案；勿把持久化派工ID当现存在线会话。第一批主控独立原文预判及5条查询已保存，后续裁决与传播结果另报。

按已有工具回放。若需要恢复相同批1候选范围，使用保存的冻结清单，排除后批 family_members 的正文及评论。首个 cache 已实际建成，含 2,230 正文、6,242 评论。既有全库原件与缓存构建输入均用原SHA核验。可用复建代码 [freeze_seeds.py](freeze_seeds.py) 内的 build_batch1_cache 传已冻结清单；重新选材无需用于接续，也不能在更晚HEAD冒称重抽同一集合。

[历史阅读方法与全库工具](../../A/20261212_language_study/README_TOOLS.md) · [Boss1工作区](../../../archives/college-analysis/workspaces/Boss1/TASK.md)

## 已保存的批1实质结果

[第一批结果](BATCH1.md) 通向四条自主问题、29次搜索、11串完整回读、首稿锁和独立裁决。竞赛作品备考 [已消费 A-AWARD.3](../A01/consumers/award_work.md)。A02 已有 [已知重放和B03证据回复](../A02/tool_replay/comparison.md) 以及 [新题同预算复算](../A02/school_choice/RESULTS.md)。批2已用 [单项修订后的独立入口](a_trials/batch2-entry.md) 启动，须先各自锁首稿，再比对并继续写回。

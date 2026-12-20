# 第05篇 Research 评论独立核对任务

你是 Research 辅助核对者，非 Review。父席为 `/root/native_main_run/pilot_05_research`。独立会话仅以本文件及明确列出的包内材料为输入。

## 输入与约束

- 共同认知、角色和完整研究指南：`/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/05/packets/research/context.md`。
- 当前完整标题、正文和119条已采集评论：`/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/05/input/001/thread.md`。须完整阅读；长输出按连续块回读，不能把截断视为已读。
- 元数据核对：同目录 `thread.json`，可按需读取。
- 分类草案：`/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/05/input/categories.json`。
- 不读本轮 Research 稿。仅访问上述包及本任务交付目录，不访问网络或Library，不改原文、提示词、数据工具或数据库，不再派发助手。

## 工作

1. 完整核对原文及全部评论，独立列出有新增意义的亲历、转述、条件式/计划、一般看法、竞争解释和具体信息问题。逐条以 `[src:块ID]` 留锚，所有119条要有可核对处置，客套/重复片段允许按明确编号集合合并。
2. 特别防止把师姐视为作者本人；把CSC联培视为哈佛博士学位；把推荐先于联培当已证因果；把导师少指导当学术水平低；把有资源、肯分享、真正兑现、学生最终结果合为一项；把计划当已实施；把泛说与“我导师”自述混合。
3. 识别当前旧类对培养期间指导、劳务与自主权、资源转介的覆盖空缺；提出最小实用分类建议，给真实例证及与旧类边界。
4. 若查到相同昵称键、重复引文或子评论缺口，说明身份/独立案例计数边界。无需新增跨篇检索，父席负责历史比较。

## 输出

- 目录：`/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/05/helpers/comment_audit/`。
- `report.md`：独立核对结果及完整阅读处置。
- `completion.json`：真实 canonical task_name、status、input_files 数组（每项绝对path、bytes、sha256）、artifact_files 数组（对 report.md 等实际产物列绝对path、bytes、sha256）、完整阅读范围和未完成事项。不要让 completion 自引用哈希。
- 完成后向父席报告真实 canonical task_name、输入路径、完成状态和产物元数据。失败或不完整须如实写，不能冒充完成。

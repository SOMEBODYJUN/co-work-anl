# Work A 恢复断点

用户已正式启动，研究中。先读 protocol/CONTEXT.md、EXPERIMENT.md、READING_CONTRACT.md 与 materials.json。研究仅本目录，历史A/B冻结只读。子代理6.3 Astra/xhigh，三席滚动；保存的agent名只是历史轨迹，不代表中断后仍在线。

已完成：从远端 d1864a0 全量恢复；Boss1实际start --resume；材料按来源族冻结48开发+24留出；首次结果与比较合同落盘。

进行中：a_full_corpus_tools获取recordlinkage与全库多通道CLI；a_dev1_primary处理dev1首次研究和M0自纠；a_dev1_independent隔离处理同24篇。实际产物见outputs，逐任务见logs/agents.jsonl。

下一步：检查outputs/primary与independent已锁定first及SHA、m0结果；空缺任务继续而不重写first。新的informed执行者只看primary first和原文形成M1；Main/新融合者回原文对齐M2，查共同遗漏。工具可用后执行阅读者事先提出的查询，保留自主与指导区别。dev1经验用于dev2后冻结，再处理holdout；未到阶段不得提前读取holdout正文。

每阶段用仓库根work.py checkpoint准确路径，status=pushed才确认GitHub已保存。所有检索大缓存按工具README重建，源码/版本/命令与真实研究输出必须在Git。不要重做全历史审计或重新规划工程。

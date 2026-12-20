# 汇合输入与路径

本目录是 kind=pilot、phase=pilot_consolidation 的汇合。14篇均已完成真实 Research→独立 Review，具体入口见 input/pilot_articles_index.json 及 input/pilot_history.json。

- input/categories.json 是 prepare-pilot 从第14篇已复核增量自动接续的完整类别草案，Main未手工调整类别。
- input/pilot_articles/01—14/ 保留各篇完整研究、最终复核、decision与经验的逐字节副本。每篇原文在 input/001—014/thread.md 和 thread.json；所有原始篇章及辅助证据仍在各自 original_run。
- input/semantic_records_latest.json 仅按已完成Review的篇次与相同ID机械接续最后一条完整记录，没有作语义筛选、合并、改名或改写。input/semantic_batches/index.json 列出同一数据的连续分批文件，便于按输出预算阅读。
- input/semantic_record_provenance.json 列出每个ID的全部已复核版本、最新来源与分批位置。修订过的记录仍可回到各篇原decision；未变记录不会因前篇增量省略而丢失。
- 各篇原稿和记录中的相对文件路径仍按该篇 original_run 解释。汇合定稿如保留路径字段，应明确其来源基准，不能将旧篇的 current_run 误当成本汇合目录。原稿、历史packet和完成快照不改写。

按现有汇合角色提示完整接续已复核发现、类别边界和检索结果，围绕分歧、同源关系或具体问题回查原文；不要求重新通读14篇全部底层原文。重复副本不是新增证据。

最终语义判断由汇合Research与Review负责：整合同义和边界，确认例证、检索用途与有效记录。可用Python拼接已确认记录并按自己的类别映射和修订判断生成完整decision，保留真实文本与来源；Main不代作语义取舍。Review按角色顺序先保存独立理解，再打开本次汇合Research。

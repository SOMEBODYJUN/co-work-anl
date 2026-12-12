# Work A 当前恢复状态（不含当前案例答案）

正式执行语言研究、M0/M1/M2与全库连接。材料固定48开发+24留出，不重抽样、不覆盖first，不改历史A/B。

Main恢复：AGENTS→protocol/EXPERIMENT.md→protocol/RESUMPTION_AND_PUBLICATION.md→tools/study_status.py。研究子代理按protocol/READER_ENTRY.md，而非沿Main分析阅读。保存的Agent名是轨迹，不证明仍在线。

本次从929fb53恢复：dev1 primary24、independent24、M0 18、M1 24、M2 16；开发评价已存2篇。现三席a_fusion_finish补8篇M2、a_dev1_evaluate回原文评价其余前12篇、a_connection_continue接续锁定独立问题的新增批语义回读；Main评价另外10篇。旧agent不再视作在线。接续者不能冒充原独立用户或同上下文M0。动态数量以实际文件和Git SHA为准。

工具：README_TOOLS.md给固定版本上游、全库检索与增量实测，缓存可重建。开发检索必须 --mask future，避免阅读dev2/holdout整族。方法冻结后才处理holdout。开发者测试与独立使用分开。

每路完成两篇或一项连接实物，即用tools/publish_progress.py提交本路精确路径，只有status=pushed及remote_tip才算远端可恢复；写锁串行，锁忙短重试，其他失败保留结果并报Main。每路receipt在logs/publications/<本路>，下次提交带上。

下一步：完成M2和M1，按原文裁决比较并计算真实成本，保留缺失M0与复启批次差异。由开发观察形成具体操作修订，在dev2复用后冻结，再由新执行者检验holdout。独立工具使用需先锁研究问题，再比较各通道并回读证据；增量应说明真实事前或回顾模拟。

当前案例发现、参照和评价解释仅在Main的analysis/与outputs/main_connections/；实验隔离通道禁止读取。角色入口不放当前答案。

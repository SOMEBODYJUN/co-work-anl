# Work A 当前恢复状态（不含当前案例答案）

正式执行语言研究、M0/M1/M2与全库连接。材料固定48开发+24留出，不重抽样、不覆盖first，不改历史A/B。

Main恢复：AGENTS→protocol/EXPERIMENT.md→protocol/RESUMPTION_AND_PUBLICATION.md→tools/study_status.py。研究子代理按protocol/READER_ENTRY.md，而非沿Main分析阅读。保存的Agent名是轨迹，不证明仍在线。

本次从f6860e3恢复：dev1 primary24、independent24、M0 18、M1 24、M2 24；开发评价已存22篇。当前三席：dev2_primary用既存DEV2_OPERATIONS处理24篇首读、同上下文自纠及额外回读；dev2_independent隔离首读同24篇；dev1_synthesis_challenge已完成补2篇裁决与24篇有限评价复算/挑战，新增dev2_fusion只看两份锁定first及原文接续融合（不看M0/extra）。Main已完成整串字面合取的全库开发实测，保留未获改进的结果。旧agent不视作在线；保存任务名只是轨迹。动态数量以实际文件和Git SHA为准。

工具：README_TOOLS.md给固定版本上游、全库检索与增量实测，缓存可重建。开发检索必须 --mask future，避免阅读dev2/holdout整族。方法冻结后才处理holdout。开发者测试与独立使用分开。

本次共享clone出现已提交未推导致scope互挡；Main已按精确路径核对并推送。当前由各路每两篇报锁定文件，Main约每两篇/两分钟统一只提交本轮已核路径；不要扩大其他路的checkpoint范围。仍只有status=pushed及remote_tip才算远端可恢复，所有失败/receipt保留，继续者不要把本地commit当已发布。

下一步：完成dev1的24篇原文裁决汇总（保留缺失M0与复启差异）；在dev2实际复用现行操作，锁两路first后再安排融合与原文评价。比较单人额外完整回读的真实效果与成本后冻结方法，再由新执行者检验holdout。独立工具使用需先锁研究问题，再比较各通道并回读证据；增量应说明真实事前或回顾模拟。

当前案例发现、参照和评价解释仅在Main的analysis/与outputs/main_connections/；实验隔离通道禁止读取。角色入口不放当前答案。

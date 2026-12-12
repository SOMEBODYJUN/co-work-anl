# Work A 当前恢复断点

正式研究持续，attempt=2。从远端 b583f2b 恢复原48开发+24留出及协议；不重新抽样、不改历史A/B。

上轮子代理因workspace credits耗尽中断，随后scratch清理。原8份primary首读、独立结果、工具源码/测试日志均未推送，当前无法恢复，不计作已完成。不据口述重造旧首读或测试。详见logs/recovery_attempt2.json。

当前三席：a_tools_recovery2实际重新获取上游并建立全库检索；a_dev1_primary_retry2负责dev1首次研究与M0；a_dev1_independent_retry2隔离研究同24篇。模型gpt-6.3-astra/xhigh。新first标attempt2并不可覆盖，每2篇落盘后由Main立即checkpoint。

恢复时先读protocol/CONTEXT.md、EXPERIMENT.md、READING_CONTRACT.md、materials.json；检查outputs实际文件及SHA，不把保存的Agent名当在线。缺哪篇接哪篇，不覆盖first；已看其他通道的人不能冒充独立首读。

下一阶段：新的informed读者看primary first+原文形成M1；M2融合primary+independent并回源查共同遗漏。开发经验用于dev2后冻结；holdout正文在方法冻结前不可读。全库检索问题由原读者自主提出，有指导查询单列；再做增量及新执行者实际调用。

每个完整小批次都推送。当前结果统计由tools/study_status.py根据已存在且可解析文件生成；它不证明语义质量。只在checkpoint返回pushed后报告远端可恢复。

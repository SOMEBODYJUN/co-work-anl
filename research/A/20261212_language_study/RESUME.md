# 当前接续：及时提交与M2/独立调用

从远端76c4f4b恢复，实际primary22、independent24、M0 16、M1 16、M2 0。固定材料继续使用，不重抽样。接续安排及每路即时提交见protocol/RESUMPTION_AND_PUBLICATION.md。下面为上次执行历史，精确完成数随study_status核对。

# Work A 当前恢复断点

正式研究持续，attempt=2。从远端 b583f2b 恢复原48开发+24留出及协议；不重新抽样、不改历史A/B。

上轮子代理因workspace credits耗尽中断，随后scratch清理。原8份primary首读、独立结果、工具源码/测试日志均未推送，当前无法恢复，不计作已完成。不据口述重造旧首读或测试。详见logs/recovery_attempt2.json。

当前三席：a_tools_recovery2实际重新获取上游并建立全库检索；a_dev1_primary_retry2负责dev1首次研究与M0；a_dev1_independent_retry2隔离研究同24篇。模型gpt-6.3-astra/xhigh。新first标attempt2并不可覆盖，每2篇落盘后由Main立即checkpoint。

恢复时先读protocol/CONTEXT.md、EXPERIMENT.md、READING_CONTRACT.md、materials.json；检查outputs实际文件及SHA，不把保存的Agent名当在线。缺哪篇接哪篇，不覆盖first；已看其他通道的人不能冒充独立首读。

下一阶段：新的informed读者看primary first+原文形成M1；M2融合primary+independent并回源查共同遗漏。开发经验用于dev2后冻结；holdout正文在方法冻结前不可读。全库检索问题由原读者自主提出，有指导查询单列；再做增量及新执行者实际调用。

每个完整小批次都推送。当前结果统计由tools/study_status.py根据已存在且可解析文件生成；它不证明语义质量。只在checkpoint返回pushed后报告远端可恢复。

## 已推送与当前实物（第二次执行）

全库CLI与固定上游原例/113项索引测试、模拟831条新增的增量实测、README_TOOLS已保存到Git。默认遮罩holdout整族，开发检索用 --mask future。开发者自测不等独立语义调用。

首批16篇primary和independent first已陆续完成；前16篇M0已写，M1持续处理。精确数量以study_status为准。首读SHA以analysis/first_locks.jsonl及Git对象核对，引用验证reading_integrity只验证字节/位置、不证明语义。

Main从primary事先提出的计时疑问执行检索，回读8篇日记及新增27评论，发现8组双计数均和为88，支持倒计时+日序；这是reader生成问题、Main代理执行的连接，不冒充读者自行工具调用。详见outputs/main_connections/diary_connection.json。勿在M1/M2初步研究完成前向其透题。

评价规则见analysis/EVALUATION_RULES.md，尤其不能把自称修改条数当纠错次数。M2必须另开未看M0/M1的融合者，不能让Main已看其他臂后冒充隔离融合。

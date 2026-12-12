# 阅读实际输出与对照 v1

研究线由用户本轮正式启动。共同背景见CONTEXT，不看本轮其他通道输出。24+24开发、24留出按来源族隔离；所有输入由materials.json与inputs/source_id.json定位。分层只是语言结构候选，不是答案。此次方法效应只外推到实际研究的材料范围，不当成申请人总体统计。

每篇可以有完全不同产出，不规定事实数量。请完整研究正文及全部现存评论，恢复现实过程与语义价值；仅元数据候选不确认同人。第一阶段在给定全文内研究，先记录自己发现的问题和拟查查询；跨篇检索后续独立阶段执行，避免把不同检索预算混为阅读效应。

每篇JSON应包含 source_id、source_sha、reader（真实agent名/模型/effort）、read_sources（实际读过的source ids）、process（连贯现实过程）、claims（可变长度；各含id/陈述/主体对象和阶段/观察或作者解释或推断/准确原文短引与source_id/必要的依据与边界）、questions（自发发现、什么证据会改变判断、拟查query）、uncertainties（真实未决而非一律限制）、research_value（这篇提供什么认识）、cost（全文字符、评论字符/数、实际工具调用或命令与时间记录；token/金额不可得就null）。关键项目清单可作为claims内结构或额外字段，不能为固定schema删信息。空白资料、广告、题目清单等依实际内容判断，不捏造履历。

首次输出使用outputs/primary/<id>.first.json或outputs/independent/<id>.first.json，打开x模式禁止覆盖。写完立刻计算SHA并append相应ledger；首次判断保存后才做自纠。M0：同一primary执行者回读自己与原文，再写outputs/m0/<id>.json，附revision_delta（新增、修正、删除及证据），不改first。M1：新的informed执行者看primary first和原文，完整补充/纠正写outputs/m1；没有primary时先研究其他有first的篇，不看independent或m0。M2：primary first与independent first都锁定后，另阶段融合，保留不同解释，回原文处理冲突，另抽一致/零产出查共同遗漏。

M0/M1/M2共享相同primary起点，比较的是不同第二次研究条件；共享起点不是三份独立初读。M2融合所需额外阅读/调用单列；另以M0扩展自纠作资源相近补充对照时明确写出。首次判断、后续修改与最终裁决分别评价，不能用最终返修结果反推初读准确。

成本以实际墙钟、工具调用/读取字符、输出字符、引用/查询与融合回读为代理；平台未暴露token/价格，不估成实测花费。按批记录实际读了哪些完整输入，不能只抽片段说全文。只写本人目录及logs/<role>；不改协议、输入、其他通道或旧A/B资产，不自行git操作。Main统一checkpoint。

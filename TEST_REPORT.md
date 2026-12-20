# A Rolling 验证报告

## 工程回归结果

在包根目录实际执行：

```sh
python3 -m unittest discover -s research/A_rolling/tests -v
```

**27 项全部通过。** 测试使用隔离的合成数据库和临时文件，不向生产库写入模拟研究结论。完整标准输出见 [unit_tests.txt](research/A_rolling/evidence/unit_tests.txt)，执行时间、命令、退出码和被验证代码的 SHA-256 见 [unit_tests.json](research/A_rolling/evidence/unit_tests.json)。

| 验证组 | 数量 | 实际覆盖 |
|---|---:|---|
| 数据回归 | 16 | 全部数据 CLI、指定报告版本、前向引用、错误引用回滚、重复 ID、类别父链、顺序提交、旧库迁移、开放语义索引、相对路径恢复、幂等与并发提交、收据重建、在线备份、全文显示、逐篇预调查增量接续 |
| 图与数据全循环 | 2 | 原生图角色契约，以及预调查、正式文章、专题综合的数据准备与提交 |
| 上下文交付 | 8 | 三种阶段的真实准备接口、明确数据库路径、搬迁后重新组装、确定性生成、Review 延后打开当前 Research、缺稿处理、大小交接文件、历史归档原件校验 |

### 与连续研究直接有关的检查

- **先后顺序与文章计数。** 正式提交核对真实的下一篇文章及知识基准；综合轮更新知识，但不增加正式文章数。旧记录中的空 thread 不会使队列错误耗尽。
- **提交与接续。** 同一轮同一产物重复提交返回原收据；并发相同提交只产生一轮。数据库提交成功而收据写入失败后，可由原增量恢复收据。
- **版本与证据。** 按类别召回报告时保留观点指向的确切版本；旧报告引用带数字版本，同轮新报告别名会解析为真实版本。所有报告先写入再登记依赖，支持本轮前向引用。
- **开放发现可用。** 自由 JSON 字段保留原样，原文、类别、观点和报告关联形成查询索引；`semantic ID --seq N` 返回全文、原始字段及实际解析的引用。
- **正文与评论完整。** Markdown 显示以 80 段正文、17 条多段评论验证无缺漏或重复，同时保留嵌套元数据与锚点；报告以 100 段正文验证完整显示及指定版本。默认 JSON 接口保持兼容。
- **预调查逐篇接续。** 连续三篇准备验证类别浅合并、未变字段保留、数组整体替换、新类追加，以及前篇研究、复核、增量、经验的原字节保存。汇合提交前不消耗正式队列。
- **搬迁与上下文。** 将测试包移到带空格的新路径后，实际重新生成 packet 并执行其中的查询命令；使用新路径、新提示词和明确数据库。Review packet 提供当前 Research 路径，不内联其正文。
- **可恢复快照。** 在线备份包含已提交 WAL 内容，可独立打开并通过完整性检查；已有快照文件不会被覆盖。

修复的具体原因、接口和兼容说明见 [data_engineering.md](research/A_rolling/audit/data_engineering.md) 与 [context_packaging.md](audit/context_packaging.md)。

## 全量来源与历史知识保存

先逐字段核对来源文本与自动分块，再从交付包中的四份实际 JSONL 重新建立一份独立数据库，与生产库中的初始资产逐行比较。

| 资产 | 实际数量 | 结果 |
|---|---:|---|
| 文章 | 2,234 | 重建记录完全一致 |
| 已采集评论 | 6,254 | 重建记录完全一致 |
| 标题与正文待核字段 | 16,976 | 全部能从分块按原顺序还原 |
| 保存字符 | 3,061,413 | 未发现分块间缺口、覆盖或内容差异 |
| 自动原文块 | 13,957 | 内容、位置、顺序及 ID 完全一致 |
| 历史原件 | 86 | 完整原始记录一致 |
| 初始观点版本 | 86 | 完整字段一致；对应 39 个现行观点 ID |
| 初始报告版本 | 86 | 标题、全文、版本及知识轮一致 |
| 初始证据链接 | 510 | 全部一致 |

`sources`、`blocks`、`legacy`、初始 `claims`、初始 `reports`、初始 `evidence` 六张表分别按主键排序，对整行全部列值进行逐行比较及 SHA-256 校验，结果全部相同。数据库完整性结果为 `ok`，外键违规为 0。

这部分证明交付包保存了全部已提供语料和历史知识，不表示模型已经研究了 2,234 篇文章。真实研究范围、逐篇两席交付和知识提交情况见 [PILOT_REPORT.md](PILOT_REPORT.md)。

两份来源 JSONL 的文件级字节表示与旧库记录的原输入哈希不同，但导入后的原始 JSON 字符串、文本、顺序、块位置及所有关联逐行相同；两份历史知识 JSONL 的原文件哈希也相同。来源位置元数据保留其历史含义。原始核对数据见 [corpus_integrity.json](research/A_rolling/evidence/corpus_integrity.json) 与 [corpus_rebuild.json](research/A_rolling/evidence/corpus_rebuild.json)。

## 仓库启动入口核对

另由一个 `fork_turns=none` 的独立会话完整阅读启动入口、原生图、Main 提示词及 packet 实现，并对照数据工具的实际 CLI、准备、提交、接续、快照和导出代码。正式目标使用文章计数，综合只增加知识轮次；搬迁后从当前根目录生成新 packet，上轮原稿可从数据库恢复到当前输入目录。入口命令与实现一致，生产库与验证库路径明确分开。

这是静态文档与代码核对，没有替代真实研究运行或重新执行测试。完整范围和对应实现见 [launch_guide_review.md](research/A_rolling/evidence/launch_guide_review.md)，实际调用见 [delivery_review_calls.jsonl](research/A_rolling/evidence/delivery_review_calls.jsonl)。

## 研究执行与调用证据

真实 Research、Review 及 Main 接手使用宿主原生子 Agent，会话使用 `fork_turns=none`。输入 packet、原文入口、研究稿、独立首读与复核稿、最终增量和实际经验随各轮目录保留。

[agent_calls.jsonl](research/A_rolling/evidence/agent_calls.jsonl) 记录实际角色、会话标识、派发或完成状态、输入及产物位置与哈希。Main 接手另保存 [native_main_scope.json](research/A_rolling/evidence/native_main_scope.json)，其记录时间明确为实际运行时确认时间。辅助只读核查单列角色，失败的派发不算已完成研究。

数据测试检查接口和一致性；研究是否保留真实结果、正确连接人物、充分利用评论以及形成有用类别，依据实际两席原稿和原文复核。具体结论、修改及正式流程实跑结果统一记录在 [PILOT_REPORT.md](PILOT_REPORT.md)。

## 实际正式链路与最终交付检查

真实两席完成 14 篇预调查、1 次词典汇合，并在隔离副本中逐篇完成原队列 6 篇文章和 1 次专题综合。K1 新建报告与观点，K4 修订旧报告并读回观点的新版本指向，K5 向已有观点补观察，K6 新建综合报告并建立三条关系，K7 从综合返回原队列第六篇并完成提交。逐轮 Research、Review、decision、receipt 与查询原件保存在 `research/A_rolling/validation/rounds/`。

生产库最后知识轮为 0、正式文章数为 0；验收库最后知识轮为 7、正式文章数为 6。两个数据库均通过 `integrity_check=ok`，外键违规为 0；六组初始资产的逐行摘要仍与原始独立重建一致。没有向生产库写入验收的正式轮次。

交付审计核对 22 组两席轮次及跨轮先后关系、实际输入 packet/产物快照 SHA、调用记录中的 `fork_turns=none`、隔离执行到交付目录的路径映射，以及 7 份提示词与汇编的逐字一致性，均无错误。汇合的 269 条当前记录、13 个阅读分批、56 份原字节拷贝与 276 个增量版本的来源位置也全部一致。

引用检查覆盖 69 份被正式采纳的文件，7236 个原文锚点引用和 384 个明确报告版本引用均能解析。模板示例或同轮别名另列，未把它们算作已解析的真实对象。对象存在检查不替代语义审查，研究判断的实质依据见 [PILOT_REPORT.md](PILOT_REPORT.md)。

完整机器结果：[final_delivery_audit.json](research/A_rolling/evidence/final_delivery_audit.json)、[final_reference_audit.json](research/A_rolling/evidence/final_reference_audit.json)、[final_document_links.json](research/A_rolling/evidence/final_document_links.json)。需要复查时，在包根执行以下只读命令：

```sh
python3 research/A_rolling/audit/verify_delivery.py
python3 research/A_rolling/audit/verify_references.py
python3 research/A_rolling/audit/verify_document_links.py
```

以上是最终文件与真实运行证据核对；26 项工程回归的执行记录和对应代码哈希仍为本报告前述原始结果。

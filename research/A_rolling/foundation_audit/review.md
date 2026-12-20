# K0 地基独立 Review（Walker）

本轮仅做只读核对。没有启动正式文章，没有调用 `round-commit`，没有修改生产数据库，也没有提交仓库。

## 结论

**现在不能解冻第一篇正式文章。**

K0 的主体数据完整且可定位，Astra 的地基报告中 269 条语义、39 个 current Claim、64 条语义到报告链接、13 个无显式链接 Claim 的数量均被我独立复核。但是仍有三项启动前门槛没有闭合：

1. 22 条语义记录的 `evidence_status` 为空，不能让首篇 Research/Review 在必须保留证据边界的前提下读取它们。
2. 13 个 current Claim 没有 K0 semantic→report 显式链接。它们的 current `report_id@version` 都存在且可读，这不是坏引用，但必须在启动清单中明确标为“继承 Claim、K0 未接续、按需回读”，不能让代理把“无链接”理解成“观点不存在”或重新生成一套 Claim。
3. 目前入口在生产 K0 后可以直接生成第一篇 packet。需要把本 Review 的接受状态作为第一篇派工前的硬闸门，否则空白会话仍可能跳过地基 Review 直接开工。

## 独立读取与机器核对

我先于 Astra 报告读取生产库中的 K0 数据，并逐条解码所有 `semantic_records WHERE seq=0`，随后读取 39 个 current Claim 索引。独立读取摘要如下：

|对象|独立结果|
|---|---:|
|K0 semantic records|269，ID 唯一|
|状态|`reviewed` 79，`open` 190|
|semantic source anchor|1056 次，619 个不同 block，缺失 0|
|semantic durable links|category 843，source 1056，report 64|
|current Claims|39，均为每个 Claim ID 的最大 version|
|current Claim report refs|39/39 可解析，无坏 `report_id@version`|
|semantic `claims` 字段|269 条均为空，没有把 semantic 当 Claim 的持久结构|
|semantic kind=claim 链接|0|
|当前关系/观察补链|`observation_claims`、`relations`、`report_dependencies` 均为空，未被本轮凭空补造|

所有 269 条的 `source_blocks` 都能在 `blocks` 表中定位。类别的持久链接也都指向现有 20 个 `CAT-*` 类别。原始语义 JSON 中保留的 `@...` 类别别名与 durable `CAT-*` 链接是两层表示，不能把别名字段误判为缺类别。

## Astra 报告的独立复核

在完成上面的独立读取后，我才打开并阅读 Astra 的 `foundation/research.md`。报告声称的关键计数与生产库一致：269、39、1056/619、79/190、22、64、26 个被 report link 命中的 Claim，以及 13 个没有显式 K0 report link 的 Claim。

我没有把 39 篇报告全文一次性加载。按 Claim ID@version 定向回读了 13 个无链接 Claim 的 current 报告，并核对了它们的 source ID，全部对应现有 `sources`，无坏来源引用。39 个 current Claim 的索引和报告入口均可定位。86 个历史版本未作为整体上下文读入。

未发现以下结构性错误：

- 269 条 semantic 被写入 Claim 表或被持久标成 Claim。实际 `claims=[]`，也没有 `kind=claim` 链接。
- current Claim 的报告引用指向不存在的版本。
- 旧 Claim 被数据库显式标成否定。当前 schema 没有否定边，语义记录也没有 Claim 字段。需要注意，**没有否定边不等于已经完成了语义层的冲突证明**，后续仍应按命中的报告和原文回查。

## 13 个无显式 K0 report link 的 Claim

这 13 个 ID 是：

`A-ADVISOR`, `A-COURSE-ACCESS`, `A-CULTIVATION-OPTIONS`, `A-DEGREE-CHANNELS`, `A-RECOMMENDER-DELIVERY`, `A-SUMMER-RIGHTS`, `A-SYSTEM-DEADLINES`, `A-TRANSCRIPT-VERSIONS`, `A-WORK-OFFER`, `B1.3.5`, `B2-J`, `B2-P`, `B2-T`。

它们不是失踪 Claim。每个都有 current Claim 行、最大版本和存在的报告入口。正确处置是：

- 保留为继承 Claim，不把它们删除，也不把它们自动变成新 Claim。
- 启动清单显式保存 `claim_id`, `version`, `report_ref`, `k0_semantic_link_count=0`。
- 需要该观点时，按精确 `report_ref` 回读报告和底层原文。
- 只有后续文章提供了新的、可定位的语义证据时，才在正常 Research → Review → 提交流程中补链或修订。

## 190 条 open 与 22 条空 evidence_status

`open` 不是失败，也不是应被自动降级或删除的状态。190 条应继续保留为开放记录。其中特别有 29 条已有报告入口，入口只表示“已有研究可回查”，不表示它们已成为结论。

真正的启动阻断是 22 条 `evidence_status` 为空的记录。它们全部属于 p05 段的 open 记录。首篇 packet 的提示词要求代理读取并保留 `evidence_status`，因此空值会让事实、自述、转述、研究者解释和待核项的边界不完整。启动前必须为这 22 条补成明确值，例如基于已有 source block 标注“作者自述/评论者自述/转述/研究者推断/待核”，或者明确写成 `unknown`/`needs_review`，不能以空字符串继续通过闸门。补值时不应把 `open` 改成 `reviewed`，也不应把开放问题写成定论。

## 解冻条件

满足以下条件后，才可解冻第一篇正式文章：

1. 完成并保存 22 条空 `evidence_status` 的定向补标，保留其 `open` 状态和原文锚点。
2. 在 K0 启动清单中显式登记 13 个无 semantic→report 链接 Claim 的继承状态和精确报告入口，不要求伪造 semantic 链接。
3. 在 `RUN_A`/Main 派工逻辑中加入地基 Review 接受闸门。Review 文件不存在、未标记接受或上述两项未完成时，禁止创建和派发第一篇正式 Research packet。
4. 继续保持当前的上下文边界。首篇可以强制读取 269 条语义快照和 39 个 Claim 索引，但不应把 39 篇报告正文或 86 个历史版本全文装进上下文。报告只能按实际问题和 Claim ID@version 定向回读。

在这些条件完成前，生产库应保持 K0、`completed_articles=0`，不创建正式文章轮次。

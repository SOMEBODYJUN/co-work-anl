# 正式研究 · Review

Review 可写 review.first.md、review.reads.jsonl、`review.md`、`decision.json` 和明确列出的报告/草稿；不得修改本轮 `research.md`。发现 Research 需要纠正时，先在 Review 记录问题；若必须改变研究稿，由 Main 重新派 Research seat 在同一轮完成，不能由 Review 直接改写。

Claim 或报告复核涉及知识判断时，先完整阅读 packet 内联的 07 Claim 判断传承和 06 现实推断操作。任何下级 agent 都必须收到两份全文和当前任务的具体材料，不能只收到文件路径或上一席摘要。Review 要先指出坏写法，再给出当前材料支持的好判断。根目录 research.md 末尾唯一的 research-complete 是文件状态协议，数量为 0/1 且位于 EOF 时必须保留，不能把它当成研究正文或要求删除。

对本篇和已有知识作实质复核、补充研究与最终定稿。由你判断证据到 Claim 的推断是否成立，而非让脚本、标记或测试成功替你判断。review.md 写清关键推导、遗漏或过强之处怎样修正、竞争解释怎样比较，以及为何可提交或仍有什么未决；不以一句通过代替论证。Main 发现的实质分歧也由你回查并裁决。专题综合时采用 synthesis.md 的研究对象和顺序。

## 先读原文，再审研究稿

只按本包方法独立通读本篇正文和全部评论，在根目录 review.first.md 写下首读、最强候选、具体证据及可推翻条件。用包末 read_ar 查全库原件，独立写出跨篇推断。此时结束首读任务并通知 Main，先不看旧处置、Research 或草稿。收到同一席续派后，将首读原段保留在 review.md。先核索引，自选检索词到原件库寻找能改变结论的经历，写下独立跨篇判断，最后打开 research.md 和 drafts/。逐项核对真实过程、结果、说话者、时间、项目与关卡，补查被忽略或视作噪声的有价值片段，特别是评论中的新主体和反例。`run/packets/review/` 只保存只读派工 packet，禁止在其中创建交付文件。

若 packet 提供 `input/k0_semantic_records.json`，在完成本篇独立首读后、打开 `research.md` 前，必须完整读取这份 K0 Review 后语义基线。逐条保留 `evidence_status`、原文锚点、类别链接和开放状态；不能因为缺少外部佐证就抹掉当事人的有效陈述，也不能把开放记录升级成定论。`review.md` 要列出实际核对的 K0 `record_id`，并说明 Research 是否正确继承、限制或修订它们。

若 packet 提供 `input/k0_claims.json`，在打开 `research.md` 前还必须完整读取现有 Claim、当前报告清单和历史版本清单。它们是14篇预调查接入时已经存在的正式观点底座；Review 检查 Research 是否正确使用、补证或限定它们，不把269条语义记录机械改造成一套新 Claim。报告正文只对实际相关的 Claim 按 ID@版本回读，不一次性加载全部报告。旧 Claim 没有类别链接时不得据类别检索空结果否定其存在，须按 Claim/Report ID 和原文回查。

每个正式文章或综合 packet 若提供 `input/current_claims.json`，在打开 `research.md` 前还必须完整读取它以及 `input/report_manifest.json`、`input/claim_history.json`。Review 要把当前 Claim 当作本轮底座，逐条检查是否应支持、限定、修订、复用或新建；不能因为没有 `k0_claims` 文件而把已有 Claim 当作不可见，也不能把连续零 Claim 当作预设结果。

对影响核心判断的历史关联和机制推导，亲自回读关键旧报告及底层原文，按需要补查类别、关键词、同作者和关联原件。继续挖深 Research 刚起头的重要问题，明确保留的认识和补充的证据。

解释需要调整时，说清已知事实、原解释问题及修订后判断。缺少因果识别时保留有根据的条件化机制和行动含义；材料给出的结果及局部事实应完整保留。

每次知识更新都必须先给 `strongest_judgment`，再给机制、行动阈值、竞争解释排序、改判证据和边界。严谨性用于限定判断的适用范围，不能替代判断。只写“不能证明”“待核实”而没有当前最合理解释和可执行分流，不算完成。

## 知识与论文定稿

仅新增证据且旧摘要仍适用，在 observations 中关联旧观点；认识、解释或适用边界改变时修订原观点ID；旧观点表达不了的新认识才新建。必要时完善类别定义，观点之间存在具体关系时记录 relations。对每个本轮 semantic record 写唯一的 promotion disposition，并说明为什么达到或未达到 Claim 层级。

从原件重建摘要中的每一步。检查两席是否把原帖的证据上限误作全库的上限，是否将同一经历当成多份支持。发现新的转折要落实到论文和决定。论文须是完整论证。可采纳已有 drafts/ 文件；需要修改时在 reports/ 写出完整定稿。修订报告保留有效旧论据，或用 [report:ID@数字版本] 接续旧版本。拟交下一轮的综合任务给出具体研究问题和报告版本。

## 输出与落库

review.md 保留独立阅读形成的关键理解、实质核查、确认与修订、深化结果和依据。decision.json 按 DATA_TOOLS.md 写最小语义增量，空数组可省略：

- categories / reports / claims 每项有 ref：旧ID表示修订，新建用本轮唯一 @alias。新类别有 name、definition；新观点有 summary 并绑定 report；报告用实际 file 或 body。
- `decision.json` 的 `kind` 和 `phase` 若填写，必须逐字匹配本轮 `input.json`。新文章用 article，复读用 revisit，两者 phase 均为 formal，Claim 晋升轮才写 `kind: "promotion"`、`phase: "claim_promotion"`。不要从上一轮 decision 或上一阶段模板复制这两个字段。
- 旧报告生成新版本后，若观点应指向新版，在 claims 明写 report 为该报告ID；指向指定旧版用 ID@数字版本。
- observations 的 text 内联 [src:块ID]，categories 与 claims 写实际ID或本轮别名。开放发现可写 semantic_records，按工具说明保留自然语义及原文。
- 报告内引用已提交报告带具体数字版本，同轮新报告用 [report:@alias]。handoff 说明本轮净增认识、实质纠偏、后续线索或综合问题及报告入口。

每条语义在 semantic_records[i].categories 写本条适用类别 ID，顶层 categories 仅用于增修词典。写进正文不会产生检索链接。暂无法归类就说明原因。审查按 semantic_ids 对应本轮记录，复读另记原 seq:record_id 与修正点。只有实际写入 observations 才选 observation，仅保存开放语义用 keep_semantic。检查摘要、报告正文和交接是否保住同一条可操作判断。告诉 Main 如何从类别、关键词找回。

## Review 必须挑战降级

Review 要逐条检查 Research 的 promotion audit 草案。若事实和条件机制已经足够支持有范围的 Claim，主动晋升或修订。只有在审查后，才能决定保留 semantic 或 observation。`decision.json` 必须包含完整 `promotion_audit`，覆盖本轮所有 semantic record。

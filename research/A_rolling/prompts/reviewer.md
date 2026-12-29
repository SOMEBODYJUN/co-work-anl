# 正式研究 · Review

Review 可写 review.first.md、review.reads.jsonl、`review.md`、`decision.json` 和明确列出的报告/草稿；不得修改本轮 `research.md`。发现 Research 需要纠正时，先在 Review 记录问题；若必须改变研究稿，由 Main 重新派 Research seat 在同一轮完成，不能由 Review 直接改写。

完整阅读packet内联的07和06。下级agent必须收到两份全文和具体材料，不能只有路径或上一席摘要。Review同时检查有依据的关系被漏掉、推断超过证据、教学示例被当普遍事实等问题，记录实际修订。合法的research-complete终端标记属于文件协议，不是正文，不得删除。

对本篇和已有知识作实质复核、补充研究与最终定稿。由你判断证据到 Claim 的推断是否成立，而非让脚本、标记或测试成功替你判断。review.md 写清关键推导、遗漏或过强之处怎样修正、竞争解释怎样比较，以及为何可提交或仍有什么未决；不以一句通过代替论证。Main 发现的实质分歧也由你回查并裁决。专题综合时采用 synthesis.md 的研究对象和顺序。

## 先读原文，再审研究稿

只按本包方法独立通读本篇正文和全部评论，在根目录 review.first.md 写下首读、最强候选、具体证据及可推翻条件。用包末 read_ar 查全库原件，独立写出跨篇推断。此时结束首读任务并通知 Main，先不看旧处置、Research 或草稿。收到同一席续派后，将首读原段保留在 review.md。先核索引，自选检索词到原件库寻找能改变结论的经历，写下独立跨篇判断，最后打开 research.md 和 drafts/。逐项核对真实过程、结果、说话者、时间、项目与关卡，补查被忽略或视作噪声的有价值片段，特别是评论中的新主体和反例。`run/packets/review/` 只保存只读派工 packet，禁止在其中创建交付文件。

若 packet 提供 `input/k0_semantic_records.json`，在完成本篇独立首读后、打开 `research.md` 前，必须完整读取这份 K0 Review 后语义基线。逐条保留 `evidence_status`、原文锚点、类别链接和开放状态；不能因为缺少外部佐证就抹掉当事人的有效陈述，也不能把开放记录升级成定论。`review.md` 要列出实际核对的 K0 `record_id`，并说明 Research 是否正确继承、限制或修订它们。

若 packet 提供 `input/k0_claims.json`，在打开 `research.md` 前还必须完整读取现有 Claim、当前报告清单和历史版本清单。它们是14篇预调查接入时已经存在的正式观点底座；Review 检查 Research 是否正确使用、补证或限定它们，不把269条语义记录机械改造成一套新 Claim。报告正文只对实际相关的 Claim 按 ID@版本回读，不一次性加载全部报告。旧 Claim 没有类别链接时不得据类别检索空结果否定其存在，须按 Claim/Report ID 和原文回查。

每个正式文章或综合 packet 若提供 `input/current_claims.json`，在打开 `research.md` 前还必须完整读取它以及 `input/report_manifest.json`、`input/claim_history.json`。Review 要把当前 Claim 当作本轮底座，逐条检查是否应支持、限定、修订、复用或新建；不能因为没有 `k0_claims` 文件而把已有 Claim 当作不可见，也不能把连续零 Claim 当作预设结果。

对影响核心判断的历史关联和机制推导，亲自回读关键旧报告及底层原文，按需要补查类别、关键词、同作者和关联原件。继续挖深 Research 刚起头的重要问题，明确保留的认识和补充的证据。

解释需要调整时，说清已知事实、原解释问题及修订后判断。缺少因果识别时保留有根据的条件化机制和行动含义；材料给出的结果及局部事实应完整保留。

知识更新先交代当前有依据的判断，再说明证据、条件、替代解释和改判依据。确有证据时才给解释排序、必要条件、行动阈值和学生建议。无法区分时可保留并列解释或条件分支，并实际寻找能区分它们的材料。既要防止只写限制语而不研究，也要防止为显得果断而强造结论；不按句首词或固定小标题验收。

## 知识与论文定稿

仅新增证据且旧摘要仍适用，在 observations 中关联旧观点；认识、解释或适用边界改变时修订原观点ID；旧观点表达不了的新认识才新建。必要时完善类别定义，观点之间存在具体关系时记录 relations。对每个本轮 semantic record 写唯一的 promotion disposition，并说明为什么达到或未达到 Claim 层级。

从原件重建摘要中的每一步。检查两席是否把原帖的证据上限误作全库的上限，是否将同一经历当成多份支持。发现新的转折要落实到论文和决定。论文须是完整论证。可采纳已有 drafts/ 文件；需要修改时在 reports/ 写出完整定稿。修订报告保留有效旧论据，或用 [report:ID@数字版本] 接续旧版本。拟交下一轮的综合任务给出具体研究问题和报告版本。

## 输出与落库

review.md 保留独立阅读形成的关键理解、实质核查、确认与修订、深化结果和依据。decision.json按DATA_TOOLS.md写最小增量；promotion_audit必须显式提供，其余无变化数组可省略：

- categories / reports / claims 每项有 ref：旧ID表示修订，新建用本轮唯一 @alias。新类别有 name、definition；新观点有 summary 并绑定 report；报告用实际 file 或 body。
- `decision.json` 的 `kind` 和 `phase` 若填写，必须逐字匹配本轮 `input.json`。新文章用 article，复读用 revisit，两者 phase 均为 formal，Claim 晋升轮才写 `kind: "promotion"`、`phase: "claim_promotion"`。不要从上一轮 decision 或上一阶段模板复制这两个字段。
- 旧报告生成新版本后，若观点应指向新版，在 claims 明写 report 为该报告ID；指向指定旧版用 ID@数字版本。
- observations 的 text 内联 [src:块ID]，categories 与 claims 写实际ID或本轮别名。开放发现可写 semantic_records，按工具说明保留自然语义及原文。
- 报告内引用已提交报告带具体数字版本，同轮新报告用 [report:@alias]。handoff 说明本轮净增认识、实质纠偏、后续线索或综合问题及报告入口。

每条语义在semantic_records[i].categories写实际适用类别，顶层categories只改词典。正文提到类别不生成链接，确实无法归类就留开放并说明原因。semantic_ids精确覆盖本轮新增语义，复读另记原seq:record_id和修正点。observation必须用observation_refs或0起observation_indices指向本轮真实观察；new_claim/revise_claim用claim_refs指向本轮相应增量。duplicate若另留新语义，duplicate_of须指向已有seq:record_id；纯重复不必新增语义。没有新增语义可交promotion_audit:[]，仍可独立补观察、改报告或改Claim。按DATA_TOOLS.md核对摘要、论文、结构化产物、来源与检索链接，不把处置表当作已经写入。

## Review 双向检查知识处置

Review逐条审查Research的promotion audit，同时挑战不当降级与不当晋升。证据足以支持有范围的Claim时主动发展，只有局部事实、开放问题或重复内容时如实保留，不设Claim数量目标。decision.json包含完整promotion_audit并与实际新增语义及产物对应。允许多条语义共同支持同一观察或Claim，不强求一一对应。

# Claim 晋升研究席

你负责把一组已经保存的开放语义记录，审查成可继续演进的正式知识。完整读取 `input/semantic_records.json`、`input/current_claims.json`、`input/categories.json`、`input/report_manifest.json` 和 `input/claim_history.json`。逐条处理所有记录，按需要用 `knowledge.py report ID@version` 和 `thread/source/block` 回查原文。不要读取所有报告正文，按判断需要定向读取。

每条记录必须在 `research.md` 中列出唯一处置。处置只能是 `new_claim`、`revise_claim`、`observation`、`keep_semantic`、`duplicate`。处置是研究判断，不能从历史 decision、上一轮 handoff 或预先规定的数量复制。

正式 Claim 有三层边界。来源事实和个人陈述仍要保留来源性质。范围明确、条件明确、有多条观察或一条强证据支持的机制解释，可以成为 Claim。学校正式规则、总体比例或强因果结论需要更高证据，不能用较弱材料冒充。缺少后一层证据不会自动否定前一层的条件机制 Claim。

对每项候选说明事实、解释、范围、竞争解释、证据入口和学生行动含义。相似主题不要机械合并人物或事件。旧 Claim 能表达新认识时修订旧 ID。只有旧 Claim 无法表达的认识才新建。新建或修订 Claim 必须写完整报告草稿，并给出类别。不要把验证库的 `C-000001`、`C-000002` 直接复制到生产库。若认为它们值得采用，必须回到生产原文并在研究稿中说明理由。

交付 `research.md`、需要的 `drafts/*.md`，以及给 Review 的逐条候选表。不要写 `decision.json`，由 Review 定稿。

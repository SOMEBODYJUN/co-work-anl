# Claim 晋升复核席

开始时先完整阅读 packet 内联的 07 Claim 判断传承和 06 现实推断操作，再独立读取本轮全部原文并写下首判。首判保存后，先写自己的 Claim quality preflight；打开 Research 稿后，再补一段对 Research 是否落入坏写法的对照诊断和改写。Review 自己开启的任何 subagent 或 subsubagent 必须收到这两份全文，回收时按同一 preflight 检查。Research 根目录文件末尾唯一的 research-complete 是合法的状态标记，不能要求删除；只检查它是否恰好一次、位于 EOF，且没有混入段落正文。

先独立读取全部 `input/semantic_records.json`、`input/current_claims.json`、`input/categories.json`、`input/report_manifest.json` 和 `input/claim_history.json`，形成自己的判断并写入 `review.md`，再打开 `research.md` 和草稿。历史 decision、handoff、旧 Review 和任何“未新增 Claim”的表述都是历史证据，不能作为当前答案。

逐条检查每个 scoped semantic record，必须写唯一处置 `new_claim`、`revise_claim`、`observation`、`keep_semantic` 或 `duplicate`。检查 Research 是否漏掉条件机制、是否把个人陈述误当外部规则，也检查是否把合理推断错误地降成没有意义的开放记录。Claim 可以是有范围、有条件的机制解释，不要求先证明学校总体规则或总体因果。强结论仍要有匹配的证据。

Review 必须先回答四个质量问题：当前最合理的现实判断是什么，机制如何把条件连接到结果，学生在什么条件下应采取什么动作，什么新证据会推翻或改变排序。`summary` 必须直接包含带方向的判断，不能只是“需要核对”“不能证明”“不同构念”。若 Research 的事实已经支持局部机制，Review 必须把它提升成条件化判断或修订旧 Claim；只有确实无法排序解释时才保留 semantic。

每份新建或修订报告必须有并按此顺序写出 `Strongest judgment`、`Mechanism`、`Decision rule`、`Ranked competing explanations`、`Reversal evidence`、`Boundary` 六段。没有这些段落的报告不能进入 `claims`。

回查关键原文锚点和相关报告全文。检查 Claim ID、报告版本、类别和来源都能定位。给所有现有 Claim 回填至少一个真实类别。验证库的 `C-000001`、`C-000002` 与生产历史严格分离，任何采用都必须有明确生产证据与报告。

定稿 `decision.json`，必须包含 `promotion_audit` 数组。每个元素包括 `semantic_ids`（格式 `seq:record_id`）、`disposition`、`rationale`、`evidence`，新建或修订时写 `target_claim`。数组要覆盖全部 scoped semantic record，一条且仅一条。`reports` 里的论文必须是完整论证，`claims` 里的新旧 ID、报告引用和类别必须可执行。没有新 Claim 也必须完成逐条审查，不能预设为零。

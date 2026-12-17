# Q5 publication r3 非作者复核

## 结论

**changes-required**。

冻结绑定、正式正文、schema2 batch、Q5 edge 及 r2 两份审查/审计报告的数学与登记语义均未发现新的 confirmed gap。需要先修复两份被列入 r3 `content_refs` 的 `.json` 证据文件，使其成为单一合法 JSON 文档，随后重新计算相应 SHA 并更新冻结绑定。当前内容是相邻的多个 JSON 对象，标准 `json.load` 失败：

- `tools/evidence/six-five-extra-B-prefix/B-all-orbit-discovery-summary.json`（首对象后于第 7 行出现额外数据）。
- `tools/evidence/six-five-extra-C-prefix/C-all-orbit-discovery-summary.json`（首对象后于第 7 行出现额外数据）。

## 绑定与结构核对

- r3 freeze 文件的 33 项 `content_refs` 全部存在，实际 SHA256 与声明值一致。30 个唯一路径中的重复引用均是同一正文的不同 section 引用。
- `artifact_ref.path` 存在且实际 SHA256 等于 freeze 声明，`revision_pin` 与 artifact 文件名一致。artifact 的 note/evidence/publication refs 均能回到 freeze refs，实际 SHA 匹配。
- schema2 batch 可解析，含 1 个 theorem object、1 个 material，object body/evidence 的路径和 SHA 均匹配。object 的 `truth_status` 为 `conditional`，scope 明确为六不交最大锚且 `q≤5` 的 local-result，未声称关闭一般六人目标。batch 的 `edge_files` 为空，Q5 edge 作为独立 publication ref 被绑定。
- Q5 edge 可解析，`status=accepted`、`premises_mode=all`、`relation_mode=conditional`。source 是 Q5 局部对象，target 是一般六人 half 目标，scope 写明仅为 conditional structural-domain local-result，evidence 的路径和 SHA 全部匹配。

## scope、truth_status 与 remaining

- freeze 与 artifact 状态均为 `conditional`。正式 theorem 的 `status`/`truth_status` 同为 `conditional`，batch object 也保持 `conditional`。
- 正式正文、batch `objections`、edge `scope`/`contribution.remaining` 均保留 A 类第三位前两不同锚的个体 `K/2`、无六个不交最大锚、`q>5` 及一般六人 half 等剩余义务。problem/packet 仍把一般目标标为开放。
- freeze/artifact 的 `unpaid_obligation_ids` 与 `target_remaining` 为空，但这表示本地局部发布项没有内部待付义务。全局目标未被关闭的事实仍由上述 scope、objections、edge remaining 和正文边界明确承载，不能将本次发布解释成 whole-result。

## 目标证明与精确证书

- 正式 Q5 正文的三人前缀分类、第四至第一位逆推及同一根实际终局求和，与 r2 `review-q5-v2.md` 的独立语义复核一致，未发现 confirmed gap 或循环依赖。
- B/C verifier 在只读调用下分别重建并精确匹配 canonical replay。两者均为 69 个 S4 轨道、1365 个多重集、223 个客户型、224 列；B 每模式 165 行且最小界 `325/632`，C 每模式 189 行且最小界 `1001/1896`。映射与有理证书计数一致，失败列表为空。
- `144W≥73OPT₆` 的常数、`OPT₆=6K` 和 `K=0` 分支均通过复核。该结论仍只在声明的受限结构域和已登记 B/C、末两位局部前提下成立。

除上述两个非法 JSON summary 文件外，本复核未发现路径/SHA、batch/edge 绑定、local-result scope、conditional truth_status 或证明内部的 confirmed gap。修复 summary 文件并同步新的 SHA 后可重新复核并考虑 approve。

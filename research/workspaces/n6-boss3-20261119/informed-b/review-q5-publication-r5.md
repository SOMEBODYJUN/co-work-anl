# Q5 publication r5 非作者复核

## 结论

**approve**。

本次复核只读 r5 freeze 的全部 `content_refs` 及其绑定的 batch、edge、artifact、正式正文、r2 审查/审计报告和证据。未发现路径/SHA、JSON 解析、pin 绑定、publication scope 或证明状态的阻塞问题，也未发现新的 confirmed gap。

## Freeze 与 refs

- `Q5-WELFARE-MATH-publication-r5/d8ea9ea2f74919b31e399fa4bc998d61d55b2e232ceea0de0a63239fb37c8de8.json` 可解析，含 31 项 `content_refs`，28 个唯一路径。重复项对应问题页和共同模型定义的 section 引用。
- 31 项 refs 全部存在，实际 SHA256 与 freeze 声明一致。
- `artifact_ref.path` 存在且实际 SHA256 为 `dc7cb05eb45cf704b3f81261c617f99e91563268f9359f49192b12c4a87c688d`，与 freeze 声明相同；`revision_pin` 与 artifact 文件名相符。
- r5 artifact 的 note、7 项 evidence 和 2 项 publication refs 均存在、SHA 匹配且回到同一 freeze refs。artifact 状态为 `conditional`，没有 applications 或未付的局部义务。

## Batch、edge 与 pins

- `q5-registration-batch-r4.json` 是合法 schema 2 文档，含 1 个 theorem object 和 1 个 material。object body/evidence 的路径与 SHA 均通过复核，`object_id` 为 `CA-SIX-DISJOINT-MAXIMA-FIVE-EXTRAS-Q5-WELFARE-v1`，版本为 1。
- batch object `truth_status` 为 `conditional`，scope 明确是六不交最大锚且 `q≤5` 的 local-result。`objections` 保留 A 类、无六锚、`q>5` 和一般六人 half 的剩余范围。batch 的 `edge_files` 为空，但独立 edge-r4 由 artifact publication refs 和 freeze content refs 绑定，未造成悬空引用。
- `q5-contribution-edge-r4.json` 是合法 JSON。`status=accepted`、`kind=implies`、`premises_mode=all`、`relation_mode=conditional`。source ID 与 batch object 一致，target ID 为一般六人 half 目标。
- edge 的 9 项 evidence 路径/SHA 全部匹配 freeze refs；`evidence_pins` 与这些 refs 一致。两个 endpoint pin 均为 64 位十六进制 SHA，source/target 端点 ID 与 edge 声明一致。
- edge 的 `scope` 和 `contribution.remaining` 保持 structural-domain local-result 语义，明确保留 A 类、无六不交最大锚、`q>5` 及一般目标剩余。

## JSON 与证明状态

- r5 refs 中所有 `.json` 文件均可由标准 `json.load` 解析。此前 r3 的两个非法 discovery-summary 文件已从 r5 refs 移除。
- B/C 有理证书、轨道映射和 solver-free replay 文件均在 r5 refs 中，未改动其 SHA。r2 审查/审计报告的受限合成结论与正式 Q5 正文的三人前缀分类、逐位逆推及同一实际终局求和保持一致。
- 正式正文、artifact、batch 和 edge 均保持 `conditional`/local-result，不把 `144W≥73OPT₆` 升级为一般六人 whole-result。`K=0` 分支、`OPT₆=6K` 和 B/C 局部证书范围没有被 r5 改变。

因此 r5 package 可批准发布。复核未修改 registry、map 或任何 refs。

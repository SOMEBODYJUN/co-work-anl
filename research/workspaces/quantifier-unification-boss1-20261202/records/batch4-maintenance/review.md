# Batch4 维护修复：非作者知情复核

结论：**approve，仅批准所列准确字节的等价引用修复。** 本报告不重新认证 Morrison–Kawamata 题的数学，也不扩大其三条 context 边的结论。复核者 `/root/reviewer` 未生成候选 registry 或快照；本次只作只读比较并写本报告，未 register、重绑、提交或推送。

## 准确输入

| 输入 | SHA256 |
| --- | --- |
| 当前正式 `research/registry.json` | `8b11dc6271180573b223cf644b412ca7545b75c020018b40101fd0f84e7d160e` |
| 同目录 `manifest.json` | `bfb9c0674ab7b5f55c1badc112c1c23efcdb480cc6a7cc4127f01151b4f43478` |
| 同目录 `candidate-registry.json` | `31c525107015142636b398d8d4c21353eb33db6dcb334aa32589974097afb534` |
| `tools/evidence/canonical/research-rules-147c95f851dc840e.md` | `147c95f851dc840ec29502ed61a1ef66d87c1c0d23201aeeb89ece9ef8636cc1` |

## 实际核验

1. 用递归 JSON 全字段比较正式表与候选表：恰有六处标量变化，分别是三个对象的 `version:1→2` 和 `evidence[86].path` 从活 `AGENTS.md` 改为上述 canonical 快照。数组长度、对象数量、材料表及所有其余字段完全相同；没有数学正文、statement、model、quantifiers、assumptions、scope、truth_status、body 或其 SHA 的改动。
2. 三个对象逐项核对为 `MKC-CROSSED-PINCH-CARTIER-NEIGHBOURHOODS-AND-HOLONOMY`、`MKC-FOURFOLD-MARKED-CUBIC-NORM-AND-FIRST-NEIGHBOURHOOD`、`MKC-FOURFOLD-MIXED-CONDUCTOR-DISCRIMINANT-AND-ORIGINAL-CUBIC`。各 `evidence[86].sha256` 都保持 `147c95...6cc1`，不是把旧审读追认成当前新规则。
3. 实际运行只读 `git show 694885d5f415b7243cdcb6bc70eb959faac83f8d:AGENTS.md`，以原始字节与快照逐字节比较，相等；两者 SHA256 均为 `147c95f851dc840ec29502ed61a1ef66d87c1c0d23201aeeb89ece9ef8636cc1`。因此修复恢复的是原引用应指向的旧字节。
4. 扫描 `map/edges/**/*.json` 中全部直接源/目标引用，恰有 manifest 所列三条消费者，无遗漏。三者均为 `kind:motivates`、`relation_mode:context`，各 `scope` 明示 Context only。没有将它们当作向 `MKC-ULTIMATE` 的完整蕴含。

| 受影响边文件（共同前缀 `map/edges/mkc-ultimate-boss1-20261129/`） | 本次实读的旧边 SHA256 |
| --- | --- |
| `fourfold_marked_cubic_norm_and_first_neighbourhood_context.json` | `3dc4cb9a63c6a91d5c05e05558fb5e03fd43897cabb68aad9244878e7f6b2154` |
| `fourfold_mixed_conductor_discriminant_and_original_cubic_context.json` | `c5221085d2b5772e93ef8ffc051e8d557e08d85fc663ec25f36cdccec4e834ca` |
| `fourfold_crossed_cartier_neighbourhoods_and_holonomy_context.json` | `467ac144b0da13193e10a5c6dd067431a45d2e5a6f9d97812d070e2d4c511143` |

## 准许范围与后续核对

上述候选可以作为维护增量登记。对象版本与 registration pin 必然随证据路径改动而改变；对三条边可以保留原有数学审读及全部关系、条件、解释、scope 和证据字节，只增加准确限定的本次维护审读说明并重绑相应 pins/digest。完成后须再运行三边 `edge-check` 和全表 `research check`；这些程序仅确认结构和字节一致性。

本批准绑定当前候选，不批准尚未生成的任意新边字节。若重绑同时改变了数学字段或证据，须另列准确差异再审。当前没有发现阻断该等价引用修复的问题；本报告没有实际外审、形式化证明或其他题数学的新保证。

## 登记及最终边的追加复核

**最终维护结论：approve。** 在Main完成登记和三边重绑后，本线再次将当前正式registry与先前批准的candidate作完整JSON比较，二者完全相同，正式registry的完整字节SHA256为 `31c525107015142636b398d8d4c21353eb33db6dcb334aa32589974097afb534`。

对每条最终边，实际用 `git show HEAD:<边路径>` 取得本次维护前字节，与当前JSON逐字段递归比较。每条恰有三处变化：对应源对象的 `endpoint_pins` 项、`review_digest`、`review_note`。后者严格以前文全文为前缀，只追加本次维护范围说明。未改其他endpoint pin，未改kind/status/ALL、源目标、关系模式、conditions、scope、explanation、roles、evidence或evidence_pins。

| 最终边文件（共同前缀同上） | 批准的最终SHA256 |
| --- | --- |
| `fourfold_marked_cubic_norm_and_first_neighbourhood_context.json` | `6b26af7a134f6b669b75757b1de6f16690355989e62dfee93dc251c5c34ce6d1` |
| `fourfold_mixed_conductor_discriminant_and_original_cubic_context.json` | `c2fd1ffbb7be3be6872f17628c2d771f9b01e6dbb23c49de00cec16d7063d76b` |
| `fourfold_crossed_cartier_neighbourhoods_and_holonomy_context.json` | `a3fff8110ed6f5a175c16bee74ea300c564a9ba5d90550a95d1fc8291e66b137` |

追加说明中的 `Maintenance 2026-12-03` 按Main提供的本会话客户端 `America/Los_Angeles` 日期记载；本审计环境使用UTC，日期为2026-12-04。这是两种时区的日期表示，本线不将UTC日期差异判为字节等价或数学错误。客户端来源是Main明确提供的会话环境说明，不冒称本线另行读取了客户端系统。

Main报告三边 `edge-bind/check` 及全仓 `research check` 已通过（4007对象、2822边，unregistered/pending均0）；本线本节独立执行的是上述完整JSON/字节比较，没有重跑或冒称亲自执行该全仓命令。批准最终维护增量仍仅覆盖精确旧证据迁移及三条context绑定，不增加其他题数学认证。

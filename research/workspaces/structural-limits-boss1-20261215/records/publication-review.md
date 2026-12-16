# SIL-MINIMAL-REVIEW 发布附记

审查者 `/root/math_review_astra` 对两份发布冻结的定向核对结论均为 **approve**。本附记沿用同一轮独立实质审查。数学论证、反例和适用边界见同目录 `review.md`，其 SHA-256 为 `011919c84a38d404025797cf17f3cfb3700688ead534c7b3dec991e6af09f64f`。基准为 `SIL-MINIMAL-REV2`，revision_pin 为 `88b2c67cd40aaef8ee9bb8398f233309af940a90ff18b5787e5e0013f0e2868d`。

| 登记审查记录 | 发布冻结 | revision_pin | 清单条目 |
| --- | --- | --- | ---: |
| SIL-OPEN-REVIEW | SIL-OPEN-PUBLISH | `b0afca4ace9bfcae8bdf494e565519af944789ec9e97513b8c47653c5e808f26` | 11 |
| SIL-PROOF-REVIEW | SIL-PROOF-PUBLISH | `4b3f3c83e3e06cea2f500e9e3be8cf93834bb505ca0e4a3a5bf4f04dcf083eae` | 25 |

## 定向核对结果

1. 我逐字节比对了存档原件与 `state/PROBLEM.md`、`state/DEFINITIONS.md`。两对文件分别一致。原始输入路径、任务规格、两份输入包和用户意图附件保持原样。`state/minimal_models.md` 的全文、五处章节引用和证明笔记均对应原审查的 SHA-256 `be1c935b97972a68d3f224ecf51b5fa3d56044332624cad414baf7e50508e5f6`。
2. `open-batch.json` 仅含 SIL-AGENDA、SIL-Q-ADAPTATION、SIL-Q-CLOSURE、SIL-Q-HUMAN 四个 open 问题。`proof-batch.json` 仅含 SIL-MODEL 一项 definition 和 SIL-M1 至 SIL-M5 五项 proved。两批共 10 项，互不重复，覆盖原批准集合。证明冻结中额外列出的开放批次与第一批文件字节相同，供定位四个开放端点，不能据此重复登记或更改问题状态。
3. 逐对象比对发现只有四个开放问题及定义的正文路径、五个定理的定义证据路径改指相同字节的副本。开放问题的定义证据仍指原件。条文、假设、量词、章节、状态和范围未变。四份材料的归属与处置方式不变，理由文字重述了开放状态和局部范围。
4. 六条边均已逐项对照。定义证据路径改指副本，相应端点、证据和边摘要重新绑定。我按发布对象、证据和边内容重算过这些摘要，均相符。前提、目标、语义、范围和未解部分未变。四条局部贡献仍保留各自的未解问题，两条研究动机仍不承担推导。边内提及的 SIL-MINIMAL-REVIEW 是原实质审查，本附记将其对应到表中两份发布记录。

两份清单内所有引用均已核对，包括章节与文件摘要。本附记只确认上述发布变更保留已审数学内容和适用范围。没有增加第二轮数学核验，也没有扩大原批准的结论。

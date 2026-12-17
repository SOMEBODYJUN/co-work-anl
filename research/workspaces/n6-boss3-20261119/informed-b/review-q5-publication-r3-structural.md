# Q5 publication-r3 structural replay audit

审计范围是 `Q5-WELFARE-MATH-publication-r3` freeze 及其 publication draft。以下检查均为只读，未修改 `research/registry.json`，也未把结构检查当作数学真值证明。

## PASS / FAIL

| 检查项 | 结果 | 依据 |
|---|---|---|
| r3 freeze 路径、SHA、revision pin | PASS | `research/runs/n6-boss3-20261119/studio/freezes/Q5-WELFARE-MATH-publication-r3/c642884a1386921e9b67c82257eac03aa4c0c7f0e8b3c1ac203dc115121885f8.json` 实际 SHA `215ccc05a5e0866ec7f004a92916b9175b65607ee1cdd047111a31a022211844`；`studio.json` 与 `status-live3.json` 同值，revision pin `c642884a1386921e9b67c82257eac03aa4c0c7f0e8b3c1ac203dc115121885f8`。 |
| r3 artifact 路径、SHA、revision pin | PASS | artifact 实际 SHA `7f6be0014147c92ce52662db37d63e806a7ed320ed66c7cd3519af4f42bb8779`；记录路径和 SHA 与 `studio.json`、`status-live3.json` 及 freeze `artifact_ref` 一致，revision pin `8b96fe136edc865bb98c3d1660c25806498c2113f149b885ceea6c0b1ea6d689`。 |
| freeze 的 33 个 `content_refs` | PASS | 逐项读取并重算 SHA，`33/33` 存在且完全匹配。重复的 problem/model section refs 也匹配同一文件字节。 |
| 正式 theorem state/body | PASS | `archives/customer-attraction/subarchives/six-providers/state/定理/六不交最大锚与五额外目录的受限六人福利界--定理.md` SHA `f69d3b4a61f8556beb3372e3fe4d8cc4dd81718a38dc7b0609d0a558cd44d2e5` 与 batch body、freeze ref 一致；frontmatter `status: conditional`、`truth_status: conditional`，r3 artifact `state: conditional`。 |
| schema-2 registration batch | PASS | JSON 为 `schema: 2`，`objects=1`、`materials=1`、`edge_files=[]`；`registration.validate_batch` 通过，body/material SHA 与正式正文一致。 |
| B/C exact replay | PASS | 复用并再次执行 r2 的 solver-free verifier，B `69` orbits / `1365` multisets / minimum `325/632`，C `69` / `1365` / `1001/1896`；两份返回值均与 canonical replay JSON 字节相同。 |
| `144W≥73OPT₆` 算术及 K 分支 | PASS | `3*(11/24)+1/2+2*(7/12)=73/24`，故 `24W≥73K`、`OPT₆=6K` 时 `144W≥73OPT₆`。K=0 时 `W=OPT₆=0`；K>0 时 `2W-OPT₆=K/12>0`。 |
| Q5 edge endpoint/evidence pins | PASS | `work.py research edge-check ... --batch-file ...` 返回 `edge-structure-valid-not-a-mathematical-verdict` 且 `canonical_registry_modified:false`；source pin `b257c416702415f0d08f9a60bc67967031bfd78a1dc8b42b360376ea34a92cd6`、target pin `2d5b191271cb052c435121a41935eb3958540d5a53cb05013f13dd45a70f6e31` 均与当前对象一致；9 个 evidence SHA 和 `review_digest=024b930de95232ae22c1de80bc62ac63a61a17c7961648892328dfb608c968c8` 均一致。 |
| Q5 正式登记已完成 | FAIL（未登记） | 当前 `research/registry.json` 没有 `CA-SIX-DISJOINT-MAXIMA-FIVE-EXTRAS-Q5-WELFARE-v1`，也没有该 Q5 edge。draft batch/edge 的结构绑定通过，但仍需正式 admission。现有 target `customer-attraction/six-providers/exact-six-full-history-half-cover` 保持 `truth_status: open`。 |

## 未付范围

- freeze 和 artifact 的 `unpaid_obligation_ids`、`target_remaining` 为空，但这只表示登记元数据没有 obligation 行。正文和 edge 明确保留以下范围。
- A 类“第三位前两步为不同锚”的个体 `K/2` 下界仍未证明。
- 不存在六个两两不交最大锚的目录、锚外互异非空覆盖 `q>5` 的目录，以及一般六人 full-history half 目标仍未关闭。
- 本审计只重放 B/C 证书并核对局部算术与绑定，没有独立重建从这些局部前提到所有第 1 至 4 位下界的数学语义证明。

仓库级只读 `python work.py research check` 返回 `objects=4022`、`edges=2830`、`pending_materials=0`、`unregistered_materials=2`。其中一个是本次尚未正式登记的 Q5 theorem body，另一个是无关的 `archives/structural-intelligence-limits/state/signal_cost_adaptation_draft.md`。本报告没有改动正式登记文件。

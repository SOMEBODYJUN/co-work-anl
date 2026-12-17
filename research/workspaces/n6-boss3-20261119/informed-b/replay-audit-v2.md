# Q5-WELFARE-MATH-r2 replay audit

审计对象是 `n6-boss3-20261119` 的依赖复核版 freeze，不把旧 r1 当作当前 freeze。

## 结论摘要

| 项目 | 结果 |
|---|---|
| r2 artifact/freeze 自身 SHA 与路径 | PASS |
| r2 的 25 个 `content_refs` | 25/25 PASS |
| registry 中 B/C body 与全部 evidence 路径及 SHA | B 10/10、C 14/14 PASS |
| B/C solver-free exact replay | PASS，均与 canonical JSON 字节相同 |
| `144W≥73OPT₆` 算术 | PASS，在 artifact 声明的受限域和逐位下界前提下 |
| K=0 分支 | PASS |
| K>0 分支与 `OPT₆=6K` | PASS |
| B/C 对象和超边结构状态 | PASS，结构检查通过 |
| 原题一般六人 half 是否已闭合 | 未闭合，target registry 对象仍 `open` |

这份报告只做路径、哈希、对象/超边状态、精确重放和算术复核。它不把结构检查或局部 B/C 证书重放升级为原题一般证明。

## r2 artifact、freeze 和路径绑定

当前 r2 文件如下。

| 文件 | 实际 SHA256 | freeze/registry 记录 | 结果 |
|---|---|---|---|
| `research/runs/n6-boss3-20261119/studio/artifacts/BOSS3-Q5-WELFARE-MATH-r2/107848561647e69b29225484c01cc52f34fcbee7073950b63c96faf8c7f9de88.json` | `abcc4898ff6c2ba8cc1558d963d9968239a6eff86d1ca5e249fbc177b50212c3` | freeze `artifact_ref.sha256` 相同 | PASS |
| `research/runs/n6-boss3-20261119/studio/freezes/Q5-WELFARE-MATH-r2/5877e5966de09c5a9e40e8731483c64c77b5dbbf12874f9a3a4f15bf16ac7512.json` | `c5c79740ccc854f26632768f4ae83c28d75bacaa1d3959ebe0ba4439570cc341` | `studio.json` 中 freeze SHA 相同 | PASS |

`studio.json` 中 r2 artifact 和 r2 freeze 的路径、SHA、revision pin 均与实际字节相符。r2 artifact 的 `state` 是 `candidate`，`publication_refs` 为空，`unpaid_obligation_ids` 为空，freeze 的 `state` 也是 `candidate`。

`main/status-live2.json` 仍只列出旧 r1 artifact/freeze，没有列出 r2。这是状态投影落后于 `studio.json` 的元数据差异，本审计按父任务指定的 r2 freeze 继续。

## r2 的 25 个 content_refs

逐项读取并以标准 SHA256 比对，25 项全部存在且匹配。

| # | 路径 | SHA256 |
|---:|---|---|
| 1 | `research/runs/n6-boss3-20261119/studio/artifact-notes/384dd4d20f2f0fe197437c1d11a3abd0cf3e7a95469b26e97f38d927ba0e0905.md` | `384dd4d20f2f0fe197437c1d11a3abd0cf3e7a95469b26e97f38d927ba0e0905` |
| 2 | `archives/customer-attraction/state/定理/末两人逐人保底与全人数弱福利界--定理.md` | `204030503c37b18f8d26ce664b9cb99afc688fed77c8221a00cf0d8d7b21b34b` |
| 3 | `archives/customer-attraction/state/引理/末位最坏背景值与目录计数界--引理.md` | `6263b3d935b1c2d3d7ae6aee4016ae78cb369de1f28ddb284e8202fd21b69c3d` |
| 4 | `archives/customer-attraction/subarchives/six-providers/state/定理/六不交最大锚与五额外目录的B类前缀--定理.md` | `1a5571d8f872f578a61f89656681185044bf3adff3550bc8890ffd69f3e0278b` |
| 5 | `tools/evidence/six-five-extra-B-prefix/verify_B_all_orbits.py` | `8cfd37578233a67ff55db43b2700f0c092a2ddf7927be5d00ae53cd666a8ca27` |
| 6 | `tools/evidence/six-five-extra-B-prefix/B-all-orbit-rational-certificates.json` | `47a1e8b2a792b31fc2ddca384a8b75ef10dec54d6695aafe320c8203f80db1b9` |
| 7 | `tools/evidence/six-five-extra-B-prefix/B-1365-to-69-orbit-map.json` | `f326dbcebf8b18688dfd4a71b76d294568d7cb5936d99f91935ac9bd0ecf976c` |
| 8 | `tools/evidence/six-five-extra-B-prefix/B-all-orbit-exact-replay.json` | `3ed6a868cb9ef45d99ade8d0143b2bbeb18ffb3f2ea3953c6655062247ee28f6` |
| 9 | `tools/evidence/six-five-extra-B-prefix/certify_B_all_orbits.py` | `9cf85d342a683438db132b31dd485f5e4f114f02f73188c067484ba15f0829ac` |
| 10 | `tools/evidence/six-five-extra-B-prefix/B-all-orbit-discovery-summary.json` | `14b2b3e5501c56766c18a2cb68938fcfc04f45ee06d8785cf19948c3ac08ad7a` |
| 11 | `archives/customer-attraction/subarchives/six-providers/state/定理/六不交最大锚与五额外目录的C类前缀--定理.md` | `70695f00db9594fab71adf2d94de7bd3db15640fb9642578549d940b57b794ea` |
| 12 | `tools/evidence/six-five-extra-C-prefix/verify_C_all_orbits.py` | `e3e11384516cba1f21c502a40878e6491e3cecdc360caeed81ae4fe27a2e3f96` |
| 13 | `tools/evidence/six-five-extra-C-prefix/C-all-orbit-rational-certificates.json` | `33fa07717eb06cdf6e3e11ab43d469b68be0956df2bc782246ef8607eb60ebb5` |
| 14 | `tools/evidence/six-five-extra-C-prefix/C-1365-to-69-orbit-map.json` | `8dc4074f4a5aa4de3ea04fd1ff11b7217b1543cd9aeb8e899301fa0054329832` |
| 15 | `tools/evidence/six-five-extra-C-prefix/C-all-orbit-exact-replay.json` | `05b76205161f3752e9f1808ad22b4b354014a49e5aac5cfeb3e1e8fd0e955da0` |
| 16 | `tools/evidence/six-five-extra-C-prefix/certify_C_all_orbits.py` | `6de2f54e4c10519557cb429da60f3e167f2d4dea56b7035167d32a3e027e140b` |
| 17 | `tools/evidence/six-five-extra-C-prefix/C-all-orbit-discovery-summary.json` | `525c5d9c24db66c7ffcc3a7194a0209ac8bb67cb53192e4ec279d7f88211260b` |
| 18 | `tools/evidence/six-five-extra-C-prefix/C-all-orbit-float-scan.json` | `2e7867acd96492e46b10ae52a428b969074b5ad14c59c05ecc4c35d2d511629a` |
| 19 | `research/runs/n6-boss3-20261119/studio/artifacts/BOSS3-Q5-WELFARE-MATH-r2/107848561647e69b29225484c01cc52f34fcbee7073950b63c96faf8c7f9de88.json` | `abcc4898ff6c2ba8cc1558d963d9968239a6eff86d1ca5e249fbc177b50212c3` |
| 20 | `research/workspaces/n6-boss3-20261119/spec.json` | `5d45871b81dff68042f35c8faef132e224c4bea6bab14b9db5a00b4e6a6f8dc3` |
| 21 | `research/runs/n6-boss3-20261119/packet-full.json` | `62bcd3ed08e4d455673e98f5834789121a915adaf0d5881f14f86f1fdfff149b` |
| 22 | `archives/customer-attraction/subarchives/six-providers/state/问题/六人完整历史半覆盖目标--问题.md` | `0626668e7a825108fc0b3699e42394b75b1c2e2a526df220a90d91a02afc8a0c` |
| 23 | `archives/customer-attraction/state/定义/共同目录完整历史模型--定义.md` | `cc4a9dadb09e08b072cb63214d2e084db38db219e4100efbccf9b7f497520e88` |
| 24 | `archives/customer-attraction/state/定义/共同目录完整历史模型--定义.md` | `cc4a9dadb09e08b072cb63214d2e084db38db219e4100efbccf9b7f497520e88` |
| 25 | `research/runs/n6-boss3-20261119/packet-obstacle.json` | `109c9f8ef683db0814d99e72a6bddd6df7def51438ffc8521f4b3f76ef10278b` |

第 23 和 24 项是同一文件的不同 section 引用，字节相同。

## registry 对象和超边

`research/registry.json` 中三个相关端点的当前状态如下。

| object_id | version/kind | truth_status | body/evidence binding |
|---|---|---|---|
| `CA-SIX-DISJOINT-MAXIMA-FIVE-EXTRAS-B-PREFIX-v1` | v1 / theorem | `proved` | `current` |
| `CA-SIX-DISJOINT-MAXIMA-FIVE-EXTRAS-C-PREFIX-v1` | v1 / theorem | `proved` | `current` |
| `customer-attraction/six-providers/exact-six-full-history-half-cover` | v1 / question | `open` | `current` |

B 对象的 body 加 10 个 registry evidence refs 全部路径存在且 SHA 匹配。C 对象的 body 加 14 个 registry evidence refs 全部路径存在且 SHA 匹配。这里额外包含了 B/C registry 记录中的正式四额外定理和 C 迁移、cross-query、tail-menu 三份辅助正文，即使它们没有重复出现在 r2 的 25 项直接 `content_refs` 中。

两个相关超边均在 `research/registry.json` 的 `edge_files` 中，且 `research edge-check` 只读检查均通过。

| edge file | edge_id | status | kind/relation | proof scope |
|---|---|---|---|---|
| `map/edges/n6-boss3-20261118/B-prefix-half-contribution.json` | `boss3-five-extras-B-prefix-half-contribution` | `accepted` | `implies` / `conditional` | `step` |
| `map/edges/n6-boss3-20261118/C-prefix-half-contribution.json` | `boss3-five-extras-C-prefix-half-contribution` | `accepted` | `implies` / `conditional` | `step` |

两条边均保持 `premises_mode: all`，target 仍是上述 `open` 原题对象。边结构检查输出为 `edge-structure-valid-not-a-mathematical-verdict`，所以 accepted 只表示登记结构和绑定有效，不表示 whole target 已证明。

仓库级 `python work.py research check` 输出为：`objects=4022`、`edges=2830`、`pending_materials=0`、`unregistered_materials=1`、`all_materials_registered=false`。唯一未登记的 formal material 是 `archives/structural-intelligence-limits/state/signal_cost_adaptation_draft.md`，不在本 r2 refs、B/C registry evidence 或相关超边 evidence 中。

## 只读 B/C 精确重放

没有以脚本的 `__main__` 入口运行，因为入口会重写 canonical replay JSON。本审计用标准库导入两个 verifier 并直接调用 `verify()`，再将返回对象与已有 canonical JSON 字节逐项比较，未写入任何依赖文件。

| 分支 | orbits | pair multisets | client types | columns | rows/mode | minimum dual bound | canonical byte check |
|---|---:|---:|---:|---:|---:|---|---|
| B | 69 | 1365 | 223 | 224 | 165 | `325/632 > 1/2` | PASS |
| C | 69 | 1365 | 223 | 224 | 189 | `1001/1896 > 1/2` | PASS |

B verifier 的 scope 明确写着不声称 A/C 或原题一般 half。C verifier 的 scope 明确保留 light-anchor reduction，且 A 与原题一般 half 仍开放。已有 `review-q5-v1/replayed-B.json` 和 `replayed-C.json` 的 `canonical_replay_byte_identical` 也均为 true。

## `144W≥73OPT₆` 算术及 K 分支

在 artifact 声明的受限域中，六个两两不交且各大小为全目录最大值 K 的锚给出 `OPT₆=6K`。上界来自任意六个标签的并集至多为六个大小不超过 K 的集合，下界由六锚本身达到。

逐位下界的合计精确为

```text
3*(11/24) + 1/2 + 2*(7/12) = 73/24.
24*(73/24) = 73.
```

因此同一根终局若满足 artifact 的逐位下界，则

```text
W >= 73K/24
144W >= 144*(73K/24) = 438K = 73*(6K) = 73*OPT_6.
2W >= 73K/12 >= 6K = OPT_6,
```

其中 K>0 时最后一个差额为 `K/12`。

K=0 时 K 是全目录最大覆盖大小，所以每个标签覆盖为空，`W=OPT₆=0`。两边均为零，`144W≥73OPT₆` 和 `2W≥OPT₆` 都成立。B/C 正文中带非空额外 E 的局部分支在 K=0 时没有实例，不能用来替代这个全零直接分支。

这一步验证了 artifact 结论中的常数和两个边界分支。它没有独立重建 artifact note 中从真实 IC、B/C 局部定理到第 1 至 4 位逐位下界的完整语义证明。

## 未付义务和范围边界

1. r2 元数据的 `unpaid_obligation_ids` 和 `target_remaining` 都为空，但 artifact statement 自身仍明确写有“一般目录及 A 强个体 K/2 未付”。这项强 A 逐人 `K/2` 不影响上述 `11K/24` 算术闭合，但仍是候选稿的语义剩余义务。
2. B/C registry 对象是各自局部 theorem，两个超边都是 conditional step contribution。它们不支付 A 类、无六不交最大锚的目录、额外覆盖超过五的目录，也不单独关闭一般六人 half。
3. target `customer-attraction/six-providers/exact-six-full-history-half-cover` 仍为 `truth_status: open`。因此本审计结论是受限候选的路径和精确算术 PASS，原题 whole-result 仍 OPEN。


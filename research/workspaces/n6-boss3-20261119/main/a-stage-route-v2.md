# A 阶段路线审查 v2

## 审查范围

本次只读核对了 Boss3 子档 README、`n6-boss3-20261119` Main journal、当前 Q5 artifact/freeze、RUN studio 索引、`research/registry.json` 和 `map/edges/`。另外读取了旧 RUN 的 B/C publication 与 backflow 收据，用来确认命令链。没有修改正式 state、`research/registry.json` 或现役 map 边。

当前题目仍是 `Q-CAG-HALF6`。登记目标 `customer-attraction/six-providers/exact-six-full-history-half-cover` 的 `truth_status` 仍为 `open`。Main journal 的当前路线把 Q5 结果限定在六个两两不交的最大锚、锚外互异非空覆盖至多五种的结构域。该路线使用同一实际叶的收益合计，给出 `24W≥73K`，等价于受限域内 `144W≥73 OPT₆`。一般目录、原题全域和 A 个体 `K/2` 界仍是剩余范围。

## 当前冻结结论

截至本次检查，RUN 中已有两代 Q5 数学 artifact/freeze。

| 资产 | 当前状态和绑定 | 影响 |
| --- | --- | --- |
| `BOSS3-Q5-WELFARE-MATH` | artifact `state=candidate`，`publication_refs=[]` | 只有作者稿和依赖证据，没有正式回流声明 |
| `Q5-WELFARE-MATH-r1` | freeze `state=candidate`，`application_refs=[]`，`target_remaining={}` | 没有 review、promote 或 backflow |
| `BOSS3-Q5-WELFARE-MATH-r2` | artifact `state=candidate`，完整绑定末两人、目录计数及 B/C 精确材料，`publication_refs=[]` | 这是当前较新的数学冻结候选，仍未进入出版包 |
| `Q5-WELFARE-MATH-r2` | freeze `state=candidate`，`application_refs=[]`，`target_remaining={}` | studio 当前 `reviews={}`、`backflow_plans={}` |

当前 r2 的 artifact 与 freeze 指纹如下。

```text
artifact  research/runs/n6-boss3-20261119/studio/artifacts/BOSS3-Q5-WELFARE-MATH-r2/107848561647e69b29225484c01cc52f34fcbee7073950b63c96faf8c7f9de88.json
sha256    abcc4898ff6c2ba8cc1558d963d9968239a6eff86d1ca5e249fbc177b50212c3
freeze    research/runs/n6-boss3-20261119/studio/freezes/Q5-WELFARE-MATH-r2/5877e5966de09c5a9e40e8731483c64c77b5dbbf12874f9a3a4f15bf16ac7512.json
sha256    c5c79740ccc854f26632768f4ae83c28d75bacaa1d3959ebe0ba4439570cc341
```

因此现有冻结只能保持 `candidate`。这里的理由是流程状态和字节缺口同时存在。

- 当前 RUN 没有任何 review record。Main journal 仍写明最终独立批准尚未完成，execution 线的下一动作是核 Q5 冻结和最终 publication 字节。
- r2 freeze 的 `content_refs` 已覆盖数学依赖，但没有 state 正文、registration batch 或本次 Q5 合成边的 publication ref。`lemma.md` 仍是 workspace 证明稿。
- registry 里没有 `BOSS3-Q5-WELFARE-MATH-r2` 或 Q5 合成对象。map 中只有旧 RUN 的 B/C 两条 accepted conditional 局部边，没有 Q5 由受限福利结论指向开放目标的新边。
- artifact 的文字已说明“一般目录及 A 强个体 `K/2` 未付”，但 freeze 的 `target_remaining` 为空。局部结果可以独立发布，不必先证明一般目标，然而 promote 时必须把这个目标剩余显式写成 local-result 的 remaining，不能把它当成 whole-target。

## A 阶段最小可发布动作

最小动作不是直接 `promote` 或 `register`。应先把当前 r2 作为数学候选交一名未参与作者的审查者，保留 `candidate` 状态直到审查结果落盘。审查通过后再生成一次包含正式发布字节的新 artifact/freeze。A 个体 `K/2` 未付不阻止受限 Q5 局部结果发布，前提是回流范围明确写成 `local-result`，并保留一般目标的 remaining。

正式出版包至少还需固定以下三类字节。

1. 将 `lemma.md` 的完整证明固定为六人子档下的 state 正文，给出稳定对象 ID、版本、模型、量词、假设、scope 和 objections。
2. 写 schema 2 registration batch，登记该 Q5 局部对象及其正文、B/C、末两人、目录计数和精确证书材料。
3. 写一条新的 Q5 contribution 边。它应保留六不交最大锚和 `q≤5` 条件，`relation_mode` 使用 conditional，`scope` 使用 contribution，目标仍指向 `customer-attraction/six-providers/exact-six-full-history-half-cover`，并在边或 promote 记录中保留一般目录及 A 个体界的 remaining。现有 B/C 边只能作为依赖，不能充当这条合成边。

若 r2 数学字节不变，发布准备应产生新的 artifact/freeze 版本，不应回写已经冻结的 r2。推荐的顺序是先写最终正文、batch 和边并提交，再执行以下流程。

```sh
python work.py research studio artifact n6-boss3-20261119 \
  --record-file research/workspaces/n6-boss3-20261119/records/q5-artifact-publication-r3.json

python work.py research studio freeze n6-boss3-20261119 \
  --artifact <FINAL-Q5-ARTIFACT-ID> --freeze-id <FINAL-Q5-FREEZE-ID>

python work.py research studio review n6-boss3-20261119 \
  --record-file research/workspaces/n6-boss3-20261119/records/q5-review-publication-r3.json

python work.py research studio promote n6-boss3-20261119 \
  --record-file research/workspaces/n6-boss3-20261119/records/q5-backflow.json
```

`promote` 的输入应使用 `claim_scope=local-result`，不要用 `whole-target`，也不要添加尚未证明的 `target_discharges`。promote 返回 backflow plan 后，才按实际返回路径串行执行。

```sh
python work.py research register \
  --record-file research/workspaces/n6-boss3-20261119/backflow/<PLAN-ID>/proposed.json
python work.py research edge-check map/edges/n6-boss3-20261119/<Q5-EDGE>.json
python work.py research check
python work.py research build
python work.py checkpoint <ACTUAL-PUBLICATION-PATHS> \
  --review-plan research/runs/n6-boss3-20261119/studio/backflow-plans/<PLAN-ID>/<PLAN-REVISION>.json \
  -m 'Publish reviewed Q5 local contribution'
```

最后一条 checkpoint 只有在 register、edge-check、check、build 均通过且实际返回 `pushed` 后，才可称为已发布。当前 RUN 尚无这些回流记录。

## 命令链的现成依据

旧 RUN 的 B/C 局部发布已经留下可复用的命令模式。`B-promote-receipt-final.json` 和 `C-promote-receipt-final.json` 都明确记录了 `register → edge-check → check → build → checkpoint --review-plan`，并将 promote 状态标成 `backflow-plan-ready-local-not-published`。这些收据证明命令存在，不能替代当前 Q5 的 review、registration batch、Q5 合成边或当前 registry 基线核对。当前 RUN 的 studio 索引没有对应的 q5 review 或 backflow plan。

## 路线判定

当前 A 阶段的下一项最小承重动作是完成 r2 的非作者数学 review，并据 review 结果固定一份含 state、batch、Q5 contribution edge 的新 publication freeze。审查前保持 `candidate`，审查后仍须通过 promote、register、edge-check、check、build 和带 review plan 的 checkpoint。Q5 可以作为受限局部结果回流，不能被写成一般六人 half 已闭合。本文只新增本路线报告，未改正式 state、registry 或 map。

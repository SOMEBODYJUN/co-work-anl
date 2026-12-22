# 生产批次 Claim 审计（2026-12-21）

## 审计结论

当前 `college-analyses` 分支没有完成“50 篇文章”的生产批次。生产 SQLite 的最新状态是 `last_round=83`、`completed_articles=81`；若从当前队列继续，下一组连续的 50 篇文章是队列位置 84–133（WE-BEEE5AC199 至 WE-220FFC28EC）。K84 的 Review 和启动失败现场存在于交接材料中，但没有进入当前分支的 SQLite，也没有 K84 的正式提交。

最近已入库的 K77–K83 共 7 篇文章逐轮完成了 Research、Review 和 `promotion_audit`，但每一轮都写入：

- 1 条开放 `semantic_record`；
- `promotion_audit.disposition=observation`；
- 0 条新 Claim；
- 0 份新 report；
- 0 条新正式 `observations` 表记录；
- 0 条 relation。

因此当前“没有 Claim”不是 Claim 行在数据库中被吞掉。数据库仍有 41 条 current Claim、170 个 Claim 版本行、132 个 report 版本行。最近 7 轮的结果是被 Review 保留为开放语义记录，没有晋升为正式 Claim。

## 逐轮结果

| 轮次 | 文章 | semantic | audit disposition | 新 Claim | 新 report | 新正式 observation |
|---:|---|---:|---|---:|---:|---:|
| K77 | WE-95CCB5B0F0 | 1 | observation | 0 | 0 | 0 |
| K78 | WE-9777351ADE | 1 | observation | 0 | 0 | 0 |
| K79 | WE-9F9B3F5BAD | 1 | observation | 0 | 0 | 0 |
| K80 | WE-A4683E8400 | 1 | observation | 0 | 0 | 0 |
| K81 | WE-B08A3428D8 | 1 | observation | 0 | 0 | 0 |
| K82 | WE-B218FBF5DC | 1 | observation | 0 | 0 | 0 |
| K83 | WE-BDCBE43DAA | 1 | observation | 0 | 0 | 0 |

K77–K83 的 `semantic_records` 均保留了源 block 和类别链接；没有发现引用不存在、外键损坏或提交后被覆盖的迹象。

## 为什么会连续没有 Claim

这 7 篇的原始材料主要是机构营销短帖、低细节经验叙述、成功故事、卷面宣传和无载荷图片评论。它们普遍缺少可以闭合“主体—项目—阶段—行为—评价关卡—结果”的链条。Review 对每篇都写了独立首读和 Claim quality preflight，并把“把营销承诺、媒体成功故事或评论猜测直接写成保研效果/成功率/处分结果”列为坏写法。

这个理由足以说明这些材料不能生成强 Claim，但不能把连续零 Claim 自动当作质量已经通过。现行 Claim 传承同时要求：已有 Claim 能表达新认识时应修订旧 ID；有范围、有条件的局部机制不要求先证明总体因果。K77、K78、K82 至少与现有 `C-000002`（组织者报道只能确认活动被安排，个人收益需要参与和结果链）存在候选复用关系，K80、K81 也包含可排序的条件机制。最近 7 轮没有把这些候选与 current Claim 做显式的 `revise_claim`/`duplicate` 对账，而是统一落成开放 `semantic`。这构成需要复核的**晋升覆盖缺口**，不是数据库损坏证据。

## 已确认并修复的实现根因

继续追代码后发现，缺口有一个明确的控制面原因：`prepare_round` 只在 K0 后的第一轮写入 `input/k0_claims.json`、报告清单和历史版本；从 K2 开始，正式文章 packet 没有稳定地写入 `current_claims.json`、`report_manifest.json`、`claim_history.json`。因此后续 Research/Review seat 在实际输入中看不到 current Claim，无法执行要求中的 `revise_claim`/`duplicate` 或按 Claim ID@版本定向回读。

这里要区分“最早的架构缺口”和“这次未恢复的生产回归”：K2 是控制面缺口的首篇；K76 已经对 K1–K75 的 103 条 semantic 做过一次正式 Claim promotion，重新建立了 41 条 current Claim。因此不需要从 K2 重跑文章正文。K76 之后的第一篇正式文章 K77 又回到没有 current Claim 快照的 packet，K77 是本次连续零 Claim 的**首个未恢复轮**，K77–K83 是受影响的 7 轮。

已修复为每个正式文章/综合轮都生成这三个 current Claim 控制文件，并让 Research/Review packet 在存在这些文件时强制完整读取。修复只影响后续新轮次，不改写 K77–K83 的历史判断；那 7 轮应从 K77 开始用一次新的 `prepare-promotion` 做针对性复核。

修复验证：研究模块 33 项测试全部通过；用当前生产库做 K84 的只写控制面演练，下一篇正确解析为 `WE-BEEE5AC199` / `seq=84`，生成 `current_claims.count=41`，Research packet 明确要求读取 current Claim、报告清单和历史版本。

## 完整性与远端核对

- `knowledge.py status`：`current_claims=41`、`semantic_records=379`、`observations=21`、`last_round=83`、`completed_articles=81`。
- SQLite `integrity_check=ok`，外键违规为 0。
- `python -m unittest discover -s research/A_rolling/tests -p 'test_*.py' -v`：33 项测试全部通过。
- 本地 `college-analyses` 和 GitHub `origin/college-analyses` 都没有对象 `2b78089`；GitHub API 对该 SHA 返回 `No commit found`。
- 当前远端 `college-analyses` tip 是 `8fcd48e`（`Keep Review from rewriting Research artifacts`）。因此不能把一个不存在的 SHA 当作已推送的 K84 或 50 篇成果。

## 处理建议

在把这组测试扩到 50 篇前，先对 K77–K83 做一次针对性晋升复核：逐条把开放 semantic 与 current Claim 做 `new_claim`、`revise_claim`、`duplicate`、`observation`、`keep_semantic` 的显式对账；若仍不晋升，必须把“为何已有 Claim 不能表达该局部判断”写入 Review。然后按当前断点 K84–K133 做五个十篇批次，每个批次同时汇报文章数、semantic 数、new/revised Claim 数、正式 observation 数、report 数和停线原因。Claim 不应设硬配额，但连续整批为零必须触发晋升审计，不能直接视为 50 篇测试通过。

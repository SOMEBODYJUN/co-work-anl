# K000064 Review

## 独立首读检查点

我已完整读取本轮 `input.json`、`input/thread.md` 与 `input/thread.json`。当前线程 `WE-1FCF8EB882` 只有两个正文块（标题与正文）和一个无正文评论 source。标题把北京海文考研（北京总部）账号的微博视频描述为“大一大二必做，一张表格管好所有保研数据”；正文仍是视频占位文本，没有视频脚本、字幕、模板字段、作者经历、学校、届次、资格、执行过程或结果。[src:WE-1FCF8EB882#title:0001] [src:WE-1FCF8EB882#text:0001] 空评论没有可采证据。

首读基线结论是，这是一条机构生产的行动号召/宣传入口，不是学生个案，也不能把“必做”或“管好所有”当成效果、规则或录取结论。视频载荷缺失是本轮首要限制。候选核查方向包括来源生产边界、表格记录与真实申请关卡之间的关系，以及必须保留的官方核验、回执与结果状态。

## Research 与基线核对

首读记录完成后，我读取了 `research.md` 和 `drafts/K000064_spreadsheet_boundary.md`。packet 未提供单独的 `k0_semantic_records.json` 或 `k0_claims.json` 文件，因此没有可按 packet 清单逐条展开的 K0 基线；我用正式数据库作只读回查。数据库中没有 `WE-1FCF8EB882` 的现有 semantic 记录，两个 `K000064-*` ID 也均为新 ID。已有记录 `p08-01`、`p08-02` 和 `p08-03` 使用过 XH-E1FC2D65BA 的其他问题面向，但没有覆盖本轮“表格作为决策日志/核验台”的聚合判断。已有 Claim `A-SYSTEM-DEADLINES@5` 与 `A-SCHEDULE@3` 可约束截止、回执和冲突的制度核对，但不把表格使用或其效果写成普遍事实。

Research 对当前帖的证据边界处理正确。它把北京海文账号、标题和视频占位识别为来源主张，未把机构口号改写成学生经历、资格规则、模板交付或录取结果。评论 0001 的 source 存在但没有 block，不能用作候选证据。Research 的跨篇检索也保留了不同来源角色。XH-53645B120B 是机构汇总，ZH-1CCE99D8F4 与 XH-E1FC2D65BA 是个人经历，评论是评价或索取表格的互动，不能合并为使用者效果样本。

有一处引用标注需要留意。`research.md` 与草稿正文在叙述处写了 `A-APPLICATION-RECEIPT@2`，紧邻的报告引用却是 `[report:LEG-A-APPLICATION-RECEIPT@1]`；正式数据库当前可回读的是 `LEG-A-APPLICATION-RECEIPT@1`。本轮不据此新增或修订报告，决策中的开放记录只保留可核的 `[report:LEG-A-APPLICATION-RECEIPT@1]` 边界。

## 逐条 promotion audit

Research 提出且本轮唯一的两个 semantic candidate 是下列 ID。它们在 `research.md` 中各出现一次，数据库中不存在同名记录；本审查在 `decision.json` 中各保留一次审计项，未合并、拆分或凭空增加 ID。

| semantic ID | 审计处置 | 实际核对的 evidence/source blocks | 审查结论 |
| --- | --- | --- | --- |
| `K000064-source-marketing-boundary-open` | `observation` | `[src:WE-1FCF8EB882#title:0001]`, `[src:WE-1FCF8EB882#text:0001]` | 标题与占位正文足以记录机构来源生产、行动号召和载荷缺口。没有视频内容、模板字段、价格、更新机制、学生执行或结果，不达到 Claim。空评论不加入证据。 |
| `K000064-spreadsheet-decision-log-open` | `observation` | `[src:XH-E1FC2D65BA#text:0001]`, `[src:ZH-1CCE99D8F4#text:0001]`, `[src:XH-53645B120B#text:0001]`, `[src:XH-53645B120B:comment-0001#text:0001]` | XH-E1FC2D65BA 直接报告把入面学校、面试时间和学校等级放入表格并据专业适配/时间冲突选择；XH-53645B120B 列出截止、材料、系统差异，评论请求包含官网入口、材料清单和截止时间的汇总表；ZH-1CCE99D8F4 提供复杂报名系统和表格化申请过程。它们支持“可作为记录与外显约束的工具”这一有限观察，不支持平均省时、漏报下降、录取提升或因果 Claim。该候选与已有 p08 记录部分共享 XH-E1FC2D65BA，但新增的来源块、聚合问题和证据边界不相同，不能判为 duplicate。 |

两项都超过 `keep_semantic`，因为第一项保存了可复用的机构宣传/载荷缺口，第二项保存了由多个来源支撑的过程观察；两项均不足以 `new_claim` 或 `revise_claim`。也没有足够理由修订 C-000002 或 A-SYSTEM-DEADLINES，现有 Claim 的范围和证据层边界仍适用。

## 实质复核与学生行动边界

本轮最稳妥的认识是，表格可以承载学校、院系、项目/学位、届次、官方链接、发布日期、材料版本、系统入口、截止时点、提交凭证、当前关卡和下一步等记录。它只有在字段对应真实关卡、官方来源持续核验、状态分开保存时，才可能减少遗漏或让面试/截止冲突可见。写入表格不等于已提交，已提交不等于已回执，入围不等于待录取，待录取还要按当届系统和期限确认。上述是核验顺序与条件化行动建议，不是本帖已证明的效果。

“大一大二必做”“管好所有保研数据”仍只是机构标题主张。当前材料不能判断早期记录是否适用于某校资格公式，不能由表格颜色、排序、购买或评论赞美推出成功概率。下一步应取得视频或模板载荷，逐字段检查是否有院系/届次、官方链接、更新时间、材料版本、状态、回执和变更记录；再对实际使用者记录错过截止、重复提交、回执确认与最终去向，区分工具交付、记录动作和结果。

## 终检与交接

- 当前根目录 `research.md` 的 `research-in-progress` 计数为 0，`research-complete` 计数为 1，完成标记位于文件末尾 `<!-- research-complete -->`。本审查未修改研究稿、数据库、Git 或 packets。
- `promotion_audit` 覆盖两个且仅两个本轮 semantic candidate。每个 ID 恰好出现一次，`evidence` 与 `source_blocks` 均为实际存在的 block ID，未把空评论或未采集视频当证据。
- 本轮没有类别、报告、Claim、正式 observation 表记录或 relation 增量。开放 semantic 记录保持 `status: open`，并保留下一轮取得视频/模板、官网字段与使用者过程证据的入口。
- 需要修正的文字性问题是研究稿/草稿中 `A-APPLICATION-RECEIPT@2` 与实际可回读的 `LEG-A-APPLICATION-RECEIPT@1` 不一致；本轮 decision 只引用后者，不覆盖原稿。

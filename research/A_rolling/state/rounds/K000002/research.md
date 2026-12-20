# K000002 Research｜TI-0CAE94499E｜数学学院保研的绩点要求

## 0. 范围与读取

本席只研究 `TI-0CAE94499E`。我完整读取了标题、正文和全部 3 条评论，并解析了完整 `thread.json`。原文没有学校、院系、年份、专业、学位、申请通道或作者身份，因此不能把评论中的学校或规则自动移给发帖者。

我完整读取了当前分类快照 20 类，并完整遍历上一轮交接和 K0 基线的 269 条 semantic records、39 个 current claims、39 个 report manifest 条目与 86 个历史 claim/report 版本。K000002 packet 没有复制 K000001 中的 `k0_*.json` 快照，故实际使用的基线文件是上一轮已生成并与当前数据库 K0/K1 接续的：

- `research/A_rolling/state/rounds/K000001/input/k0_semantic_records.json`
- `research/A_rolling/state/rounds/K000001/input/k0_claims.json`
- `research/A_rolling/state/rounds/K000001/input/k0_claim_reports_manifest.json`
- `research/A_rolling/state/rounds/K000001/input/k0_claim_history.json`

本轮没有写数据库、没有启动 Review，也没有生成论文草稿。当前稿只提出本轮应由 Review 复核的开放语义增量。

## 1. 当前原文逐条恢复

### 1.1 发帖者的问题

标题是“数学学院保研的绩点要求是啥？”，正文问“要求数分高代都至少3.0以上吗？”[src:TI-0CAE94499E#title:0001] [src:TI-0CAE94499E#text:0001]

发帖者没有说明“数学学院”属于哪所学校，也没有说明是本校推荐资格、外校申请、夏令营、预推免还是最终接收。没有年份和项目口径，不能把“3.0”解释为统一的保研线，也不能把“数分、高代”理解为所有学校都设有的单科硬门槛。

### 1.2 评论的主体和内容

- 评论 1 只说“只需数分3.0以上”。这是匿名评论者的直接断言，没有学校、年份、规则链接、分母或说明它指资格审核还是项目申请。[src:TI-0CAE94499E:comment-0001#text:0001]
- 评论 2 以“中国矿业大学数学学院”为例，认为要求可能随专业和年份变化，通常更看总体绩点和排名，并建议联系学院核实。它同时说“通常情况下”不会要求数分高代各自 3.0，属于一般化回答和建议，不是该校当届正式通知。[src:TI-0CAE94499E:comment-0002#text:0001]
- 评论 3 只有“私”，没有可用事实或规则信息。[src:TI-0CAE94499E:comment-0003#text:0001]

评论没有作者字段，不能把评论 1 和评论 2 当作同一个人的连续回答，也不能把评论 2 提到的中国矿业大学当成发帖者目标学校。

## 2. 直接研究判断

**当前不能确认“数分和高代都至少 3.0”或“只需数分 3.0”。** 原文只提供两条匿名且相互不一致的说法。评论 1 支持“有人把数分 3.0 当作门槛”的线索，评论 2 支持“规则可能按学校、专业、年份而变，整体绩点/排名可能更重要”的竞争解释；两者都没有给出该问题所需的制度原件。

这里有三个必须分开的变量：

1. **课程单科门槛**，例如数分是否必须达到 3.0，高代是否也有同样要求。
2. **整体成绩或排名门槛**，例如总 GPA、专业排名、综合测评和推免名额排序。
3. **外校项目的材料筛选条件**，可能只用于初筛，不等于本校取得推荐资格，也不等于最终接收。

既有 Claim `A-LOCAL-ELIGIBILITY@5` 的跨案例显示，外校机会、校内推荐资格和最终接收需要分开核对，名额、排名、成绩取值和确认时点可能在不同关卡发挥作用。[report:LEG-A-LOCAL-ELIGIBILITY@5] `LEGACY-MC01@2` 进一步提醒，初筛、实际考核、接收和学位/导师通道不是一个单一排序；`LEGACY-MC06@1` 的阶段边界要求不能把后取得成绩或后来的项目规则倒填到早期申请。[report:LEG-LEGACY-MC01@2] [report:LEG-LEGACY-MC06@1]

因此，本篇目前最可靠的学生行动不是按 3.0 自行判断能否保研，而是先确认学校、年份、推荐端还是接收端，再查该阶段的正式通知。需要拿到的最小证据是：

- 适用学校、院系、届次、专业/班型和申请通道。
- 规则中“绩点”的具体口径，是单科课程绩点、课程平均绩点、专业排名还是综合测评。
- 数分和高代是否列为硬性单科条件，是否存在补考、重修、课程版本或成绩取值说明。
- 该条件对应报名、初审、推荐资格公示、考核还是最终录取。

## 3. 跨篇检索与边界

我用 `knowledge.py` 对“数分 高代”“单科 门槛”“绩点”“保研 绩点”“数学学院保研”等词检索 `semantic`、`claim`、`report` 和 `source`。没有发现一条已提交 Claim 能直接证明本篇学校或当届的数分/高代 3.0 规则。

召回到的相关语义记录用于限定解释，而不是替本篇填入规则：

- `p06-20-conditional-score-comparison` 展示某一届具体公式中的极小分差会改变边界排序，但明确它只适用于已知候选集合、届次和公式，不能外推成普遍门槛。
- `p06-21-peer-pools-and-unanswered-rules` 说明班型、排名群体、名额和分母必须分开，不能把一个群体的绩点数字换成另一群体的资格线。
- `p11-05-fd947-gpa-comprehensive-gate` 记录有人自述“绩点够”却因综合测评失利，但学校、公式和官方原因未知，不能把自述换成一般规则。
- `p13-03-cohort-rank-conditions` 显示同样的百分比排名可能有不同成绩时点和算法，规则转述仍需拿到正式办法核对。

我还打开了 `ZH-50CF8BF74A`，其中的山大数学 2024 届保研清单与金融就业解读是另一学校、另一来源目的的宣传性材料，不能用来回答本篇数分/高代门槛，也不把它并入当前案例。

## 4. 分类与知识变化建议

本篇主要落在：

- `@selection_criteria` / “资格条件、认定排序与筛选解释”：要区分单科条件、总体绩点、排名和通道。
- `@background_qualification` / “阶段背景、既往经历与推荐资格”：发帖者询问的是尚未明确阶段的资格信息。
- `@information_confirmation` / “申请、备考与培养信息的需求和确认”：核心产物是向哪个院系核实哪项规则。
- 若后续确认存在单科与总评不能替代的约束，可再关联 `@subject_score_constraints` / “总分、单科门槛与科目投入”。当前不能因为标题提到数分、高代就写成已成立的单科类别事实。

建议保留一条开放 semantic 研究记录，供后续材料支持或否定：

> 某匿名发帖者询问数学学院保研是否要求数分和高代均达到 3.0；评论者一称只需数分 3.0，另一回答称规则随学校、专业和年份变化且通常看总体绩点/排名。目标学校、届次、阶段、单科口径和正式规则均未披露，当前只能把“数分 3.0 是否为单科门槛”保留为待核问题，不能形成统一保研线。

这条记录不应新建 current Claim。它没有足够的学校、年份和正式规则，也没有形成可跨项目推广的机制。若后续找到同校同届公告，优先补充或修订该开放记录；只有多个项目的实际过程能够说明单科门槛在哪个关卡发挥作用，才考虑连接现有 Claim 或形成更高层认识。

## 5. Review 交接

Review 应先独立复述本帖的两条冲突说法，再检查是否把评论 2 的“中国矿业大学”误当成目标学校，是否把“只需数分 3.0”升级成事实。应回查当前 thread 的 4 个有内容 block、上述 3 条 K0 记录和 `LEG-A-LOCAL-ELIGIBILITY@5`、`LEG-LEGACY-MC01@2`、`LEG-LEGACY-MC06@1` 的边界。若没有新增正式规则，最终 `decision.json` 应保持 claims/reports/observations 不新增，只保存一条开放 semantic 记录或明确记录本轮无知识增量。

## 6. 实际读取与检索记录

- 原文完整读取：`research/A_rolling/state/rounds/K000002/input/thread.md`、`thread.json`。
- 控制文件：`categories.json` 全 20 类；`last_article.json`、`previous.json`、上一轮 `research.md`、`review.md`、`decision.json` 与上一轮报告入口。
- K0 基线完整读取：K000001 输入目录中的 `k0_semantic_records.json` 269 条、`k0_claims.json` 39 条、`k0_claim_reports_manifest.json` 39 条、`k0_claim_history.json` 86 条。K000002 packet 未提供这些快照副本，已在 `node_status.json` 记录这一交接问题。
- 查询：`search --scope semantic`（数分 高代、单科 门槛、绩点、保研 绩点）；`search --scope source`（只需数分3.0以上、数分3.0、高代3.0、数学学院保研）；`search --scope claim`（单科、排名 资格）；`search --scope report`（绩点）。
- 完整回读：`claim A-RANK-ENTRY`、`A-LOCAL-ELIGIBILITY`、`LEGACY-MC01`、`LEGACY-MC06`；`report LEG-A-LOCAL-ELIGIBILITY@5`；相关 semantic records `p06-20-conditional-score-comparison`、`p06-21-peer-pools-and-unanswered-rules`、`p11-05-fd947-gpa-comprehensive-gate`、`p13-03-cohort-rank-conditions`；候选原文 `ZH-50CF8BF74A`。

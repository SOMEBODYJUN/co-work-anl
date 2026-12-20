# Claim 晋升研究稿 K1–K31

## 研究范围与数据库边界

本稿按 `research/A_rolling/state/promotion_K1_K31/input.json` 审查 35 条 scoped semantic records，并为 39 条 current claims 提出类别修复映射。完整读取了 `input/semantic_records.json`、`current_claims.json`、`categories.json`、`report_manifest.json`、`claim_history.json` 和 `validation_boundary.json`。报告按判断需要定向回读，重点回读 `R-000001@1`、`LEG-A-AWARD@5`、`LEG-A-AWARD-RECOGNITION@3`、`LEG-LEGACY-MC01@2`、`LEG-LEGACY-MC02@2`、`LEG-LEGACY-MC03@1`、`LEG-LEGACY-MC04@3`、`LEG-LEGACY-MC05@2`、`LEG-LEGACY-MC06@1`、`LEG-B2-T@3`，并回读了本稿引用的原文 blocks。

本轮只读取生产数据库 `research/A_rolling/state/knowledge.sqlite`。验证数据库 `research/A_rolling/validation/knowledge.sqlite` 未查询、未写入，也没有把验证库 Claim 当作生产证据。没有改动数据库，没有写 `decision.json`。

## 证据结论

大多数语义记录是行动前提问、匿名评论、个人回忆或组织者宣传。它们能保留问题、条件或核查入口，不能直接升级为学校统一规则、总体比例、个人结果或因果结论。两条记录有足够的来源层证据支持新的条件性 Claim。第一条将班型、届次、分母和结果端点的对齐明确化。第二条将组织者报道的活动交付与个人参与、反馈和结果分层。两条新 Claim 的完整草稿在 `drafts/A-RATE-DENOMINATOR.md` 和 `drafts/A-ORGANIZER-REPORT-BOUNDARY.md`。

当前没有语义记录足以修改 39 条既有 Claim 的事实摘要或适用范围。既有 Claim 的缺失类别是结构问题，本稿提供完整 repair mapping。Review 可根据这些映射复查是否需要改变既有 Claim 文本。

## Promotion audit

以下每条记录只出现一次处置。`new_claim` 表示本稿提出新 Claim。`observation` 保存来源明确的事实或一次具体经历，但不作机制推广。`keep_semantic` 保留开放问题、行动前需求或低细节解释，等待更强证据。`duplicate` 和 `revise_claim` 在本轮没有使用，因为没有记录与现有 Claim 完全重复，也没有足够证据改变既有 Claim 的核心范围。

### 1. `K000001-dlut-rate-and-track-open`

**处置：`new_claim`。** 评论把普通班约 15%、特殊班全保、学院约 37%和高考入口约 35%混在一起，官方回查却只支持华罗庚班十年累计的特殊班结果。记录同时出现班型选拔、风险集和推免端点混淆，范围与竞争解释足够清楚，可以形成“比较率先对齐班型、届次、分母和端点”的条件性 Claim。竞争解释包括年份不同、口径不同和特殊班滚动淘汰造成的选择差异。证据入口是 `[src:TI-04B392185D:comment-0002#text:0001]` 与 `[report:R-000001@1]`。学生应先取得同届官方分子和分母，再比较本校资格与外部最终接收。详见 `drafts/A-RATE-DENOMINATOR.md`。

### 2. `K000002-math-college-gpa-threshold-open`

**处置：`keep_semantic`。** 记录只包含匿名提问和互相冲突的单科门槛说法，学校、届次、阶段和正式规则都未知。竞争解释包括学校或专业不同、年度变化和总体绩点与单科门槛被混述。证据入口是 `[src:TI-0CAE94499E#text:0001]`、`[src:TI-0CAE94499E:comment-0001#text:0001]`、`[src:TI-0CAE94499E:comment-0002#text:0001]`。应保留为待核规则，向目标学院索取当届细则，不能写成统一保研线。

### 3. `K000003-summer-camp-textbook-damage-open`

**处置：`observation`。** 作者明确报告借出的新书归还时有书页和封面脱落，评论者提出教师管理责任，但没有书况清单、损坏时点、借还规则或责任认定。可复用事实仅是“归还环节被报告有损坏”，原因、普遍性和责任均未定。证据入口是 `[src:TI-0EB0E98B03#text:0001]`、`[src:TI-0EB0E98B03:comment-0001#text:0001]`。后续核对借还记录、规则和处理结果。

### 4. `K000004-shanghai-math-camp-notice-and-promotion-open`

**处置：`keep_semantic`。** 2011 年通知和未具名评论能保存项目定位与评论者评价，不能证明项目实际实施、师资排名、培训效果或学生获奖。竞争解释包括通知是计划而非履行记录，评论是传闻或宣传。证据入口是 `[src:TI-18B7E4CBA0#text:0001]`、`[src:TI-18B7E4CBA0:comment-0002#text:0001]`。应继续寻找同届名单、课表、教师身份和结果。

### 5. `K000005-huashui-course-capacity-and-remediation-open`

**处置：`observation`。** 作者报告热门选修和体育课需要抢课、系统可能崩，并建议查培养方案、提前列课和询问高年级，也提醒转专业可能补修。事实层是个人经验和行动菜单，缺少课程、年度、容量和补修结果，不支持统一系统故障或固定成本。证据入口是 `[src:TI-2365BCBCC5#text:0001]`。可作为学生核查容量和补修计划的具体线索。

### 6. `K000005-huashui-gates-and-composite-scoring-open`

**处置：`keep_semantic`。** 刚毕业作者把转专业、推免和奖学金的条件混在多学院、多环节中，未给学院、届次、正式细则、名额分母或个人结果。竞争解释包括不同学院规则不同、作者回顾压缩了阶段和资格概念。证据入口是 `[src:TI-2365BCBCC5#text:0001]`。保留为核查入口，不形成华水统一门槛或竞赛必需条件。

### 7. `K000005-huashui-information-and-teacher-project-entry-open`

**处置：`keep_semantic`。** 作者认为官网、辅导员和高年级群是重要信息源，主动联系缺人项目的老师可能成为入口，但没有具体通知延误、老师回应、项目参与或接收结果。竞争解释包括信息源只是建议，机会是否实际损失取决于截止时间和教师容量。证据入口是 `[src:TI-2365BCBCC5#text:0002]`。应回查真实通知和教师联系链。

### 8. `K000006-shanda-math-summer-camp-and-recommendation-route-open`

**处置：`keep_semantic`。** 原帖是行动前询问，唯一评论者承认不了解研究生招生。相近帖子主体、年份和院系层级未对齐，低细节自述不能确认夏令营开设、固定入口或接收规则。证据入口是 `[src:TI-2445316740#text:0001]`、`[src:TI-918CFF9E1E#text:0001]`、`[src:TI-F5CFEC18D7#text:0001]`。后续查目标年度院系通知、招生办答复和具体申请结果。

### 9. `K000007-suda-math-freshman-actions-open`

**处置：`keep_semantic`。** 评论提供保持绩点、寻找本科生项目、核实竞赛和志愿认定、尝试计算机课程等建议，没有同一学生的执行、反馈和结果链。竞争解释包括建议者把一般经验当作个体路径，课程入口和规则可能不同。证据入口是 `[src:TI-250E29FB06:comment-0003#text:0001]`、`[src:TI-250E29FB06:comment-0006#text:0001]`、`[src:TI-250E29FB06:comment-0010#text:0001]`。保留为行动前核查清单。

### 10. `K000007-suda-math-score-gap-and-track-open`

**处置：`observation`。** 作者报告江苏高考 638 分进入苏大数学并主观认为“亏分”，随后询问保研规划。评论对基地班、保研率和去向的说法缺年份、分母和规则。可保存“分差形成的主观机会成本”和“后续机会集合尚未核实”，不能判断选错。证据入口是 `[src:TI-250E29FB06#text:0001]`、`[src:TI-250E29FB06:comment-0008#text:0001]`。应查班型入口、排序和实际去向。

### 11. `K000008-shanda-math-cross-center-recommendation-basis-open`

**处置：`keep_semantic`。** 只有行动前问题，没有年份、报名状态、考核、排序、导师表态、本校资格或最终接收。把常见的绩点、科研、英语或面试直接移作该中心规则会越界。证据入口是 `[src:TI-3236E87EF8#text:0001]`。后续按报名、考核、优营效力、导师权限和系统接收逐项核对。

### 12. `K000009-huda-math-modeling-association-promotion-open`

**处置：`keep_semantic`。** 招募帖和评论只说明协会把保研、出国、就业与竞赛指导、讲座和交流联系起来，并未给报名、参加、资源交付、作品、比赛或去向。竞争解释是组织者宣传和评论者自述可能扩大承诺。证据入口是 `[src:TI-338AAE1395#text:0001]`、`[src:TI-338AAE1395:comment-0001#text:0001]`。保留为支持菜单待核。

### 13. `K000009-huda-math-modeling-entry-information-open`

**处置：`keep_semantic`。** 评论询问活动细节、培训时间和收费，另有转述称基础好也可能听不懂，但身份、活动、课程过程和后续调整均不明。竞争解释包括转述者不是参加者以及难度感受属于个人匹配。证据入口是 `[src:TI-338AAE1395:comment-0002#text:0001]`、`[src:TI-338AAE1395:comment-0006#text:0001]`、`[src:TI-338AAE1395:comment-0008#text:0001]`。后续核对课程安排、费用、先修要求和实际教学。

### 14. `K000010-math-education-major-recommendation-rate-information-open`

**处置：`keep_semantic`。** 匿名问题没有学校、届次、专业人数、师范方向是否单列、名额或结果，不能判断“高”或“低”。竞争解释包括本校取得推免资格和外校最终接收被混用。证据入口是 `[src:TI-3493DF0F42#text:0001]`。学生应先给出学校和统计口径，再查官方数据。

### 15. `K000011-zju-math-ability-direction-and-selection-open`

**处置：`keep_semantic`。** 评论把绩点前 3%、数学能力和竞赛科研与浙大数学条件并列，另一个 211 申请者在交大场次因自报总分低于线而未继续。跨学校和项目的对照只能支持“强信号可能进入比较范围，最终还受考核、方向和名额影响”的待检验解释，不能推出浙大规则。证据入口是 `[src:TI-34EFA33DF2:comment-0007#text:0001]`、`[src:XH-D41E989FC2#text:0002]`、`[src:XH-D41E989FC2#text:0006]`。后续需同项目同届过程链。

### 16. `K000011-zju-math-multi-gate-and-direction-choice-open`

**处置：`keep_semantic`。** 正文是行动前问题，评论互相冲突，既有“不收双非”断言，也有往届去向反例，没有同届规则、名额分母或申请结果。竞争解释包括方向选择、班级规模、批次和导师容量。证据入口是 `[src:TI-34EFA33DF2#text:0001]`、`[src:TI-34EFA33DF2:comment-0006#text:0001]`、`[src:TI-34EFA33DF2:comment-0014#text:0001]`。保留为多关卡待核解释。

### 17. `K000012-math-competition-preliminary-award-recommendation-credit-open`

**处置：`keep_semantic`。** 记录只有“听说”预赛奖按省级奖计分的提问，学校、学院、届次、赛段、计分办法和名单均缺失。竞争解释包括预赛与决赛奖项被混用，或不同学院公式不同。证据入口是 `[src:TI-353127F2E0#text:0001]`。后续取得当届推免细则和计分结果。

### 18. `K000013-math-camp-and-exam-materials-promotion-open`

**处置：`keep_semantic`。** 帖子自称提供线上夏令营材料和各校考研真题，但图片、学校名单、题卷、解析、主体、交易和使用结果均缺失。两类资料不能合并成一个项目经历。证据入口是 `[src:TI-4257ABA6BC#text:0001]`。保留为资料来源和真实性核查入口。

### 19. `K000014-fudan-math-camp-difficulty-exam-advisor-information-open`

**处置：`keep_semantic`。** 985 统计专业学生只提出复旦数学夏令营难度、考核和导师联系问题，评论是声誉联想、无来源评价或玩笑，没有当届通知、题型、结果和权限。竞争解释包括项目年份、方向和学位不同。证据入口是 `[src:TI-48550F779C#text:0001]`、`[src:TI-48550F779C:comment-0001#text:0001]`。后续按届次和方向查正式要求与亲历。

### 20. `K000015-math-competition-lecture-support-reviewed`

**处置：`new_claim`。** 学院新闻明确给出 2020 年云夏令营讲座的时间、主讲、平台、内容和问答安排，可支持组织者报道的活动交付，但没有营员参与、建议执行或结果证据。它与 K000030 的学校新闻形成两个独立的发布者侧观察，能形成“组织者报道和个人结果分层”的证据 Claim。证据入口是 `[src:TI-49E3ADA2A5#text:0001]`。竞争解释是未采集到的参加记录可能存在，不能因此升级为个人效果。学生应分别核对通知、出席、交付和结果。详见 `drafts/A-ORGANIZER-REPORT-BOUNDARY.md`。

### 21. `K000016-applied-statistics-camp-exam-information-open`

**处置：`keep_semantic`。** 作者称已进入或获得参加资格，却仍询问考试范围和参考书，学校、届次、学位、通知、题目和结果均不明。评论另问中山项目，不能合并考纲。证据入口是 `[src:TI-49F1DC219F#text:0001]`。后续核对当届通知和实际考核回忆。

### 22. `K000017-math-school-summer-camp-existence-registration-open`

**处置：`keep_semantic`。** 发帖者和评论者都在询问项目是否开设及如何报名，没有学校全称、年份、学位、方向或官方入口。未见公告不能证明项目取消，也不能移植别校流程。证据入口是 `[src:TI-4BEB07EF2E#text:0001]`、`[src:TI-4BEB07EF2E:comment-0001#text:0001]`。后续查目标院系公告。

### 23. `K000018-computational-math-camp-school-and-assessment-open`

**处置：`keep_semantic`。** 记录只有寻找计算数学夏令营经历和追问学校的行动前需求，没有项目身份、年份、入口、考核或结果。中山、复旦或其他项目规则不能代替本篇。证据入口是 `[src:TI-4F4050F55E#text:0001]`。先确认学校与届次。

### 24. `K000019-xiamen-math-recommendation-rate-2024-estimate-open`

**处置：`observation`。** 比较帖给出 2024 届厦大 36.96%并明确排除强基招生人数的计算口径，原始分子、分母和官方表格未在当前材料回读。可保存为“有年份和口径的来源估计”，不能写成官方固定比例、提问者所在届次或最终接收率。证据入口是 `[src:XH-61D405A401#text:0001]`、`[src:XH-61D405A401#text:0002]`。与 K000001 共同支撑 `A-RATE-DENOMINATOR`。

### 25. `K000020-shumo-math-modeling-camp-promotion-open`

**处置：`keep_semantic`。** 2018 年两则同官网广告描述模型理论、代码、解题思路、科研能力和团队协作，属于组织者招募目标，不能证明课表、教师、参训、作品或竞赛结果，也不能计作两个独立项目经历。证据入口是 `[src:TI-592D1D92B2#text:0001]`、`[src:TI-D47F9CB43A#text:0001]`。作为组织者报道边界的竞争检查，不单独晋升。

### 26. `K000021-linyi-math-olympiad-camp-existence-eligibility-open`

**处置：`keep_semantic`。** 作者询问临沂一中夏令营是否举办、外地生资格、难度、决赛通道和食宿，没有年份、通知、报名、考核、名单或安排。竞争解释包括记忆过时或传闻把活动奖励与正式决赛资格混同。证据入口是 `[src:TI-646691FE3C#text:0001]`。后续查组织方和当届正式文件。

### 27. `K000022-zhixin-high-school-math-course-promotion-open`

**处置：`keep_semantic`。** 宣传帖给出教师履历和“教风严谨”等评价，但没有独立履历、课程大纲、适用基础、作业反馈或成绩对照。不能确认一年学完高中数学、教师优于其他课程或产生升学结果。证据入口是 `[src:TI-676E44F84A#text:0001]`。保留为宣传主张和核查清单。

### 28. `K000023-nanjing-normal-math-camp-assessment-open`

**处置：`keep_semantic`。** 匿名评论给出数分、高代、实变和无面试，另有 2023 年相似经历，但身份、年份、学位、通知和项目关系未确认。可作为准备线索，不能当作所有年份规则。证据入口是 `[src:TI-6A8E597C81:comment-0001#text:0001]`、`[src:ZH-52B17682D8#text:0002]`。后续核对当届通知和亲历。

### 29. `K000026-math-summer-camp-candidate-schools-and-timing-open`

**处置：`keep_semantic`。** “上海四校、中科厦门”没有展开学校、项目、年份或来源，另一个评论只是表达参加意愿。不能确认开设、报名、资格、考核或接收。证据入口是 `[src:TI-71675A858F#text:0001]`、`[src:TI-71675A858F:comment-0001#text:0001]`。保留为候选召回线索。

### 30. `K000027-sun-yat-sen-computational-math-camp-assessment-open`

**处置：`keep_semantic`。** 本帖只询问中山计算数学考核，另一个 2026 年亲历报告机试加面试、英文翻译和教师提问。跨篇年份和主体不同，不能外推固定考纲。证据入口是 `[src:TI-76B743637C#text:0001]`、`[src:ZH-2515DC369B#text:0006]`。后续查本帖届次通知。

### 31. `K000028-sustech-math-admission-cultivation-and-abroad-open`

**处置：`keep_semantic`。** 作者报告 2020 年南科大数学夏令营拟录取后询问培养、联合培养和出国，评论没有政策答复，跨篇材料属于不同届次或项目。可以保留课程、导师、fellowship 等条件线索，不能证明本帖资格、资助或去向。证据入口是 `[src:TI-776DE352B3#text:0001]`、`[src:XH-7A96BDD136#text:0004]`、`[src:ZH-A0F4762A87#text:0001]`。后续取得正式学位、导师和资助文件。

### 32. `K000029-school-yard-math-modeling-camp-promotion-and-support-open`

**处置：`keep_semantic`。** 2016 年宣传文本列出组织方、对象、课程定位、参访和就业资源以及报名入口，但没有正式原件、费用、付款、参训、资源交付或结果。竞争解释是招募菜单未必兑现。证据入口是 `[src:TI-7B7277705C#text:0001]`。保留为组织者支持菜单待核，与新 Claim 的证据边界一致。

### 33. `K000030-national-math-star-camp-anhui-team-reviewed`

**处置：`observation`。** 学校新闻明确报道四名学生代表安徽省参加 2012 年全国数学之星夏令营，并列出活动组织和讲座安排。可保存该校报道的局部参加事实，但没有选拔来源、个人表现、奖项、效果或后续去向。证据入口是 `[src:TI-7F942FBCC4#text:0001]`。与 K000015 共同支撑 `A-ORGANIZER-REPORT-BOUNDARY`。

### 34. `K000031-tianjin-math-major-fit-and-career-evidence-open`

**处置：`keep_semantic`。** 当前评论互相矛盾，2019 年同校回顾只能支持个人课程与抽象训练经历，2021 年研究生回顾只能支持个人课程、科研氛围和住宿体验，不能推导本科保研率、企业认可度或总体就业。竞争解释包括阶段不同和评价口径不同。证据入口是 `[src:ZH-58DC66681C#text:0001]`、`[src:ZH-9A15CF5D73#text:0001]`。后续分别核对课程、转专业规则、推荐资格、去向和岗位反馈。

### 35. `K000031-tianjin-math-rank-and-quota-cutoff-open`

**处置：`observation`。** 作者和评论者报告辽宁排名约 2000、1986 至 2068以及上一年最低位次 2022 的自述比较。可保存为接近历史边界的行动线索，但缺高考年份、科类、专业组、省份、正式计划、同分规则和最终结果。竞争解释包括不同年度计划或口径。证据入口是 `[src:TI-830330E7D6#text:0001]`、`[src:TI-830330E7D6:comment-0003#text:0001]`。不能生成固定分数线，后续查官方招生计划和位次。

## Proposed new Claim register

| ref | type | title | categories | draft |
|---|---|---|---|---|
| `@A-RATE-DENOMINATOR` | `new_claim` | 推免率比较必须先对齐班型、届次、分母与结果端点 | `CAT-000001`, `CAT-000006`, `CAT-000007`, `CAT-000009` | `drafts/A-RATE-DENOMINATOR.md` |
| `@A-ORGANIZER-REPORT-BOUNDARY` | `new_claim` | 组织者报道可以证明活动被宣称或安排过，不能单独证明个人参与和结果 | `CAT-000010`, `CAT-000012`, `CAT-000017` | `drafts/A-ORGANIZER-REPORT-BOUNDARY.md` |

没有 `revise_claim` 候选。K000001 和 K000019 的统计口径发现不改变既有 Claim 的具体事实摘要，K000015 和 K000030 的组织者报道也没有改变任何既有 Claim 的结果或权限边界。Review 可以将新 Claim 与既有 `LEGACY-MC04`、`LEGACY-MC06` 和 `LEGACY-MC01` 做互补检查，但不应把它们机械合并。

## Current claim category repair mapping

下表为 39 条 current claims 的完整类别修复建议。类别均来自本轮 `input/categories.json` 的真实 ID。映射按 Claim 的主体、阶段和可检索用途给出，不能替代对 Claim 文本和证据的复核。

| # | claim | proposed categories | mapping rationale |
|---:|---|---|---|
| 1 | `A-ADVISOR@6` | `CAT-000003`, `CAT-000007`, `CAT-000002`, `CAT-000008` | 导师表态与权限、导师容量和批次、机会状态、学生保留或转向选项 |
| 2 | `A-APPLICATION-RECEIPT@1` | `CAT-000002`, `CAT-000006`, `CAT-000010` | 材料收件与资格审核状态、校内资格条件、收件确认渠道 |
| 3 | `A-AWARD@5` | `CAT-000005`, `CAT-000004`, `CAT-000006` | 作品进入评价、具体追问和作答、考核后排序与接收边界 |
| 4 | `A-AWARD-RECOGNITION@3` | `CAT-000006`, `CAT-000005`, `CAT-000011` | 校内认定计分、外部评价使用、把奖项转为准备动作 |
| 5 | `A-COURSE-ACCESS@1` | `CAT-000009`, `CAT-000010`, `CAT-000017` | 课程和专业路径、课程可得性确认、师资与课程资源 |
| 6 | `A-CULTIVATION-OPTIONS@1` | `CAT-000009`, `CAT-000003`, `CAT-000008`, `CAT-000016` | 直博与转硕路径、导师权限、接受或退出选择、培养自主权 |
| 7 | `A-DEGREE-CHANNELS@1` | `CAT-000009`, `CAT-000008` | 学硕专硕及直博入口变化、目标和统考或推免选择 |
| 8 | `A-ENGLISH@8` | `CAT-000004`, `CAT-000005`, `CAT-000011`, `CAT-000009` | 英语考核内容、专业经历如何被使用、针对任务准备、项目方向 |
| 9 | `A-ENGLISH-SUBMISSION@2` | `CAT-000001`, `CAT-000006`, `CAT-000007`, `CAT-000010` | 英语凭证属于阶段背景和资格、截止与审核批次、提交核实 |
| 10 | `A-FUNDING-SCHEDULE@2` | `CAT-000019`, `CAT-000016`, `CAT-000010` | 奖助到账和费用、助研任务与报酬、到账规则核实 |
| 11 | `A-GROUP-TRIAL@2` | `CAT-000015`, `CAT-000003`, `CAT-000009`, `CAT-000008` | 试做中的指导与反馈、导师接触、学位与方向、选择培养组 |
| 12 | `A-INTERVIEW-SCOPE@2` | `CAT-000004`, `CAT-000005`, `CAT-000010` | 面试方向和科目、主动展示内容的评价使用、报名信息确认 |
| 13 | `A-LOCAL-DESTINATION-CONDITION@1` | `CAT-000006`, `CAT-000008`, `CAT-000002`, `CAT-000010` | 本校推荐规则、留校或外申选择、资格状态、政策核查 |
| 14 | `A-LOCAL-ELIGIBILITY@5` | `CAT-000001`, `CAT-000002`, `CAT-000006`, `CAT-000007`, `CAT-000008` | 阶段成绩和英语、资格取得或落空、规则认定、名额时点、备选选择 |
| 15 | `A-OFFER-CHECK@1` | `CAT-000002`, `CAT-000007`, `CAT-000008` | 预录取或导师承诺的状态、有效期和剩余容量、拒绝保底的选择 |
| 16 | `A-PRACTICE-PERMISSION@3` | `CAT-000016`, `CAT-000017`, `CAT-000009`, `CAT-000008` | 实习许可和培养任务、联培或企业支持、学位培养安排、退出或保留选项 |
| 17 | `A-PROGRAM-EXAM-ROUTES@1` | `CAT-000009`, `CAT-000004`, `CAT-000010`, `CAT-000011` | 跨专业和学位入口、笔面试科目、规则确认、备考调整 |
| 18 | `A-RANK-ENTRY@2` | `CAT-000001`, `CAT-000002`, `CAT-000006`, `CAT-000007` | 排名和本科背景、入营状态、筛选解释、补录批次与容量 |
| 19 | `A-RECOMMENDER-DELIVERY@1` | `CAT-000003`, `CAT-000002`, `CAT-000004`, `CAT-000010` | 推荐人资格和发送权限、材料状态、后续考核、提交确认 |
| 20 | `A-SCHEDULE@2` | `CAT-000007`, `CAT-000014`, `CAT-000002`, `CAT-000010` | 考试与面试时点、时间和经费执行条件、缓考或缺席状态、冲突核实 |
| 21 | `A-SUMMER-RIGHTS@3` | `CAT-000002`, `CAT-000007`, `CAT-000006`, `CAT-000003`, `CAT-000008` | 入营和优营状态、批次效力、排序与资格、导师意向、接受选择 |
| 22 | `A-SYSTEM-DEADLINES@4` | `CAT-000002`, `CAT-000007`, `CAT-000010`, `CAT-000008` | 系统状态、截止与递补窗口、通知确认、候补与新报名选择 |
| 23 | `A-TRANSCRIPT-VERSIONS@1` | `CAT-000001`, `CAT-000006`, `CAT-000007`, `CAT-000010` | 成绩单阶段背景、材料资格、学期截止、版本和补验确认 |
| 24 | `A-WORK-OFFER@1` | `CAT-000002`, `CAT-000007`, `CAT-000008`, `CAT-000014` | 工作机会状态、岗位有效期和容量、保底选择、等待造成的执行压力 |
| 25 | `B1.1.1@2` | `CAT-000004`, `CAT-000011`, `CAT-000006` | 笔试题型与现场内容、题解训练、笔试选拔效力 |
| 26 | `B1.2.7@2` | `CAT-000009`, `CAT-000010`, `CAT-000011`, `CAT-000008`, `CAT-000016` | 课程和转向路径、先修信息、试学准备、方向选择、补课与延课任务成本 |
| 27 | `B1.3.5@2` | `CAT-000004`, `CAT-000011`, `CAT-000010` | 数分题型与考核任务、训练方式、资料和考场信息确认 |
| 28 | `B2-H@3` | `CAT-000004`, `CAT-000011`, `CAT-000009` | 高代证明任务、证明训练、数学专业科目入口 |
| 29 | `B2-I@3` | `CAT-000004`, `CAT-000011`, `CAT-000009`, `CAT-000005` | 习题书覆盖的笔面考核、练习使用、项目和方向、题目与评价匹配 |
| 30 | `B2-J@2` | `CAT-000015`, `CAT-000016`, `CAT-000014`, `CAT-000008` | 带教与反馈、自主任务、工作条件、离职或留任选择 |
| 31 | `B2-M@4` | `CAT-000009`, `CAT-000004`, `CAT-000011`, `CAT-000010` | 目标校和方向、改纲后的考核、资料调整、规则确认 |
| 32 | `B2-P@2` | `CAT-000004`, `CAT-000005`, `CAT-000009` | 面试中概率内容、成绩单背景触发追问、统计学项目入口 |
| 33 | `B2-T@3` | `CAT-000002`, `CAT-000007`, `CAT-000010`, `CAT-000009`, `CAT-000011` | 营内资格与推荐状态、日程和批次、报名确认、项目身份、任务准备 |
| 34 | `LEGACY-MC01@2` | `CAT-000002`, `CAT-000006`, `CAT-000007`, `CAT-000009`, `CAT-000003` | 初审考核接收等关卡、背景筛选、批次容量、学位通道、导师和院系权限 |
| 35 | `LEGACY-MC02@2` | `CAT-000003`, `CAT-000007`, `CAT-000002`, `CAT-000006` | 导师表态和权限、导师或学院容量、机会状态、筛选条件 |
| 36 | `LEGACY-MC03@1` | `CAT-000005`, `CAT-000006`, `CAT-000004`, `CAT-000001` | 优势进入评价的过程、背景筛选、考核任务、阶段背景 |
| 37 | `LEGACY-MC04@3` | `CAT-000007`, `CAT-000002`, `CAT-000003`, `CAT-000008` | 批次和动态名额、候补和机会状态、导师容量、退出和竞争选择 |
| 38 | `LEGACY-MC05@2` | `CAT-000008`, `CAT-000009`, `CAT-000003`, `CAT-000016`, `CAT-000007` | 可接受选项、学位与方向、导师可得性、实习许可与培养自主权、时序容量 |
| 39 | `LEGACY-MC06@1` | `CAT-000001`, `CAT-000006`, `CAT-000009` | 阶段背景、项目门槛与评价区分、学位或方向阶段边界 |

## Review handoff

- Review 应优先挑战两条 `new_claim` 是否超出来源层证据。若认为新闻报道只够作 observation，应保留观察并撤回新 Claim，而不是扩大因果含义。
- 对 `A-RATE-DENOMINATOR`，应核对 `R-000001@1` 的官方来源和厦大比较帖原始表格，确认“最终接收率”与“本校取得推免资格”没有被同义使用。
- 对 `A-ORGANIZER-REPORT-BOUNDARY`，应检查是否存在同一活动的参加名单、课程材料或学生反馈。若有，应把组织者报道和参与证据并列，而不是将 Claim 改成活动效果结论。
- 类别修复先使用本表的真实 ID。任何类别新增或改名都应单独记录，不能把验证库类别或旧别名写入生产 Claim。
- 本轮没有数据库提交。Main 负责在 Review 形成 `decision.json` 后决定是否提交生产库。

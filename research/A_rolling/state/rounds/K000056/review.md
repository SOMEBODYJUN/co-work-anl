# K000056 Review

## 独立首读记录（先于 Research）

### 输入与原文

我先打开了本轮 `input.json`、`input/thread.md` 和 `input/thread.json`。本轮元数据是 `kind=article`、`base=55`、`seq=56`、线程 `TI-F5EBEEDD83`，没有报告输入。原文只有一个主帖 source 和一个评论 source，共三个 block。

主帖标题与正文完全相同，均为“请问数学科学学院的夏令营 淘汰率多少啊 有多少人会进营啊”。[src:TI-F5EBEEDD83#title:0001] [src:TI-F5EBEEDD83#text:0001] 这是行动前的公开询问，问的是某个未具名“数学科学学院”夏令营的入营人数和淘汰程度。学校全称、正式院系名、方向、学位、届次、批次、申请阶段、报名人数、名额、审核结果和通知来源全部没有给出。文字本身不能判断“进营”是材料初审入围、获营员资格、实际到场或其他关卡，也不能为“淘汰率”确定分子和分母。

唯一评论是“我也想知道image_emoticon”。[src:TI-F5EBEEDD83:comment-0001#text:0001] 评论者身份未标明，不能证明是主帖作者、申请者、参营者或招生方。评论只复述同一信息缺口，没有学校、年份、名额、个人经历、结果、官方链接或统计数字，不能作为独立申请样本或答复。

### 独立判断与待核线索

目前能确认的是一名未具名读者在准备或评估一个未具名数学科学学院夏令营时，询问入营容量与筛选损耗，另一匿名读者表示同样需要该信息。[src:TI-F5EBEEDD83#title:0001] [src:TI-F5EBEEDD83#text:0001] [src:TI-F5EBEEDD83:comment-0001#text:0001] 这支持记录一个范围受限的信息需求观察，不支持该院系任何入营率、淘汰率、名额或筛选规则 Claim。不能把同名院系或其他学校、其他年份的比例移植到本帖，也不能把问句写成已报名、已进营或已被拒。

值得核查的线索是目标学校全称、数学科学学院正式名称、专业/方向、学位或通道、夏令营年份和批次，以及问题所指关卡。后续若出现数字，必须先区分报名、完整材料、初审入围、获营员通知、实际参加、营内考核、优营/预接收和正式接收，再核对每个数字的分母和时间窗。

## Research 稿核查

我随后打开了本轮完整 `research.md`，并再次核对其列出的三个 source block。Research 正确保留了标题/正文同文，不把它们计为两个事件；也正确把评论者的“我也想知道”处理为同一信息缺口的匿名共鸣，没有把它加进申请人数或当作项目答复。Research 没有把“数学科学学院”擅自补成上交、北师大、南师大、山大或其他学校，也没有把“进营”写成作者已经报名、入营或被拒。对“淘汰率”要求先固定关卡和分母的处理符合原文，研究稿提出的下一步取证也把报名、初审、入营、到场、营内考核和最终接收分开。

我用数据库只读检索并回读了 `K000036-professional-course-only-query`、`K000023-nanjing-normal-math-camp-assessment-open`、`K000049-bnu-math-camp-assessment-ratio-advisor-information-open` 和 `K000019-xiamen-math-recommendation-rate-2024-estimate-open`。它们分别是未具名数学科学学院的专业课问句、明确指向南师大的考核问句、明确指向北师大数学系的比例/考核/导师问句，以及带有厦大届次和特定统计口径的推免率估计。四条记录的 source blocks、项目身份或问题对象均不同，不能 duplicate 当前线程，也不能填补当前帖缺失的学校、年份、名额或分母。当前 source `TI-F5EBEEDD83` 没有既有 semantic、observation 或 claim 记录。相关 Claim 检索没有得到能覆盖这个未具名项目及其入营比例的 Claim。K0 文件未随本轮 packet 提供，因此不存在可列出的 K0 `record_id` 或 K0 Claim ID，不能虚构其核对结果。

### 复核后的认识

这篇材料的可复用内容是一个指向未具名数学科学学院夏令营的行动前信息需求，具体包含入营容量和淘汰程度两个待核维度。问句没有报告事实结果、统计数字或规则；评论没有新增事实。它达到 observation 层级，因为问题对象和后续核查入口明确，能提醒后续研究保留关卡、分母和项目身份边界；它不达到 Claim 层级，也不应保留为仅有语义线索。比例的计算约束是研究方法上的边界，不能改写成该项目的统计结论。

## Promotion audit 定稿

本轮实际 semantic candidate 只有 `K000056-math-science-camp-capacity-question`。Research 表中另列的 `K000056-math-science-camp-capacity-question-duplicate` 不是独立 semantic record，且没有对应 source 或既有记录，Review 不把它列入 audit，避免为同一候选制造第二个处置。该候选经复核后处置为 `observation`，保留开放状态，未晋升或修订 Claim。

- **`K000056-math-science-camp-capacity-question` → `observation`**。主帖标题和正文直接支持未具名数学科学学院夏令营的入营人数、淘汰程度信息需求。[src:TI-F5EBEEDD83#title:0001] [src:TI-F5EBEEDD83#text:0001] 评论只表达同样想知道，不提供项目、年份、名额、申请人数、分母、经历或结果。[src:TI-F5EBEEDD83:comment-0001#text:0001] 学校全称、院系正式入口、方向/学位、届次、批次、申请阶段和统计端点均缺失，不能形成项目比例、名额或筛选机制 Claim，也不能将同名院系和其他年份材料移作当前答案。问题本身保存了可复用的容量/关卡核查入口，超过 keep_semantic，故保留为 open semantic record 并以 observation 处置。

## 交接与下一步

本轮无新类别、报告、Claim 或关系。后续应先锁定学校全称、正式院系、专业/方向、学位、年份、批次及“进营”对应关卡，再取得当届通知、报名/初审/入营/到场/营内考核/优营或预接收/正式接收数据，逐项核对分子、分母和时间窗。匿名评论只能作为未解信息需求的传播线索，不能替代官方数据或亲历结果。

<!-- review-complete -->

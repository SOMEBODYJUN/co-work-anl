# K000083 Clean Retry Review

## Startup checkpoint

- Reviewer startup recorded before opening `research.md`.
- `research.md` exists in the round directory, but this review has not opened or read it at startup.
- No `decision.md` or `DB.md` has been written by this review.
- Review remains in the startup/checkpoint phase pending the complete review packet.

## 独立首读与证据盘点（未打开本轮 research.md 前）

### 首读范围

我已完整阅读本轮 `input.json`、`input/thread.md`、`input/thread.json`、`input/categories_index.json`，以及 `input/last_article.json`、`input/previous.json`、`input/previous/decision.json`、`input/previous/research.md`、`input/previous/review.md` 和 review packet manifest。`input/thread.md` 与 JSON 描述同一条 WE-BDCBE43DAA 微博及 20 条评论，正文载荷只有“分享图片”，图片本身未随本轮输入提供。此段完成时尚未打开本轮 `research.md`。

### 当前原文过程理解

- 可直接观察的来源事实只有一条微博文章，标题和正文均为“分享图片”。没有可读的图片文字、人物身份、学校、时间、处理决定或结果。
- 评论区围绕一组未被正文载荷独立确认的说法展开。评论者提到举报、翻墙/网络工具、论文或 Google Scholar、在校大学生与公职人员的处理风险、数学学院教师使用工具的反问、评优/保研资格、导师是否愿意接收，以及“拼凑”“谣言拼接”“两件事拼接”“QQ 聊天记录可信度”等质疑。
- 另有评论表达性别立场、攻击性或暴力玩笑，及一条自称因相关行为被叔叔约谈、称对在校大学生和公职人员较严格的个人叙述。该叙述没有身份、地点、规则原文或处置文书，不能外推为本帖主体经历或普遍政策。
- 评论 0003、0007、0012、0017 直接提出图件时间不一致、上下文缺失或拼接/谣言可能，构成对来源完整性和同一事件连接的反例线索。评论 0006 称“今年到现在还没人因为举报丢失评优保研资格”，但未给出调查范围或核验材料。评论 0010、0011、0019 含对当事人的贬损、威胁或暴力表述，只能记录为评论反应，不转成事件事实。
- 因而，本轮最稳妥的现实判断是：现有载荷只支持“一个图片帖引发了围绕举报、网络工具使用和学业/纪律风险的争议性传播”这一来源生产观察；它不能建立图片所涉事件真实发生、主体身份、适用规则、处分或保研结果。学生不应依据评论的最坏情形改变升学或学习决策，下一步应取得原图、发布时间链、具体学校/单位规则和直接处置记录，再判断风险。

### 证据盘点与分类路由

- 原始 source blocks：`WE-BDCBE43DAA#title:0001` 和 `WE-BDCBE43DAA#text:0001`，两者文本均为“分享图片”。这是本轮可引用的直接正文载荷。
- 评论 blocks：`WE-BDCBE43DAA:comment-0001#text:0001` 至 `WE-BDCBE43DAA:comment-0020#text:0001`，共 20 条。评论是读者反应、质疑和未核自述，不能替代缺失图片，也不能合并为独立事实来源。
- 相关类别完整条目已按 `categories_index.json` 定向回读：`CAT-000002`（筛选关卡与机会状态）、`CAT-000003`（教师/招生方接触与权限）、`CAT-000006`（资格条件、认定排序与筛选解释）、`CAT-000010`（信息需求和确认）、`CAT-000012`（来源生产、叙述目的与跨帖关系）、`CAT-000014`（申请与备考条件、身心状态与持续行动）、`CAT-000018`（同伴竞争、信息互动与争议应对）。本轮只实际触及 `CAT-000012` 与 `CAT-000018` 的来源争议/评论互动，以及 `CAT-000006`、`CAT-000002` 中被评论提到但尚未证实的资格与处置后果。其余类别不因关键词自动赋值。
- 与上轮 handoff 的关系：上轮只处理 WE-B218FBF5DC 的机构作答宣传观察，本轮 WE-BDCBE43DAA 没有正文互指或同作者键，不能把上轮“规范作答/基础分”观察移入本轮，也不能把上轮待测机制当作当前证据。

### 独立 preflight

- 坏模式诊断：当前最容易写成“不能证明、需要核实”，把证据缺口当作全部结论，既不判断本帖已观察到的传播过程，也不给行动阈值。
- 迁移后的最强判断：在只有“分享图片”而图片缺失、评论彼此质疑拼接且没有规则或结果原件的条件下，最合理的判断是这是一条引发举报/网络工具风险争议的图片传播记录，事件真实性和具体学业/纪律后果均未闭合。现实行动上，把它当作待核风险提示，先索取原图、时间线、适用规则和直接处置记录，不因评论中的威胁、传言或单一自述改变升学选择。
- 竞争解释排序：第一，图片或聊天记录把两件事拼接，评论的时间与上下文质疑最直接支持这一点；第二，确有某个事件但图片未提供完整主体、时间和处置链；第三，评论者把一般性的网络工具使用经验或个人立场投射到图片事件；第四，存在真实调查/处分但评论区没有可靠结果证据。若取得原图且元数据、时间线和官方处理记录相互闭合，排序应改写。
- `claim_transfer_context`: `[{"path":"research/knowledge_transfer/07_Claim判断传承.md","sha256":"23c1a9f4160ef67c6859a65b8dcf4f47b4b89afd5642ec08e5127f958a696351","full_text_passed":true},{"path":"research/knowledge_transfer/06_现实推断操作.md","sha256":"3bb99a5019f6ec2fb9e5bee8352e27e11ef19889cc4cd989dbb34a321f171285","full_text_passed":true}]`
- `claim_quality_preflight`: `{"bad_pattern":"把缺失图片和未核评论写成单纯不能证明","why_bad":"会抹掉已观察到的传播争议、主体与证据层差异，也不给学生下一步可执行的核验阈值","rewritten_judgment":"在正文仅有分享图片且图片缺失、评论质疑拼接与处置结果互相矛盾时，当前更合理的判断是争议性风险传播尚未闭合为真实事件；先取得原图、时间线、适用规则和直接处置记录，再决定是否调整升学或学习行动"}`

## 第三阶段：Research 逐项复核

### 复核对象与隔离状态

首读记录完成后才打开本轮 `research.md`。packet 未提供 `input/k0_semantic_records.json`、`input/k0_claims.json` 或报告清单，因此实际核对的 K0 `record_id` 为 0，Claim ID 为 0。没有把缺失的 K0 快照当作没有历史知识，也没有虚构继承。Research 的唯一候选是 `image-only-reporting-risk-rumor-open`，出现一次，未创建 Claim、report 或 relation。

### Source equality、引用与状态 guards

- `input/thread.json` 的 22 个 blocks 与 `input/thread.md` 逐一对应，Research 中出现 22 个唯一 `[src:...]` 引用，恰好覆盖标题/正文 2 个 blocks 与评论 20 个 blocks。未发现缺失引用、未采集 comment anchor 或多余 source ref。
- 对 22 个引用逐字比较了 `input/thread.json`、数据库 `blocks` 表和当前 thread。数据库中同 ID 的 22 个 block 全部存在，`thread_eq_db=True`、`research_eq_db=True`。正文没有把标题/正文或评论拆成额外主体，也没有把 22 个 blocks 计成 22 个事件。
- `research.checkpoint.json` 的 `prefix_bytes=198` SHA 复算为 `5c2303b74857410364a3aac7bad2fce3c2626ad1d3dd94997262ec0761bdfd66`，与 checkpoint 一致。Research 原始 marker 为 `research-in-progress=0`、`research-complete=1`，complete marker 在 EOF 唯一状态行。文件无 literal `\\n` 残留。
- Research reference guard 为 `source_refs=22`、`report_refs=0`，实际计数一致。调用当前 parser 的 `validate_transfer_context` 返回 `{"files":2}`。`claim_transfer_context` 的 06/07 两个路径、SHA 和 `full_text_passed=true` 均与 packet manifest 一致；quoted keys 与可接受的全角冒号解析实际通过。

### 事实、机制、行动阈值与竞争解释

Research 正确把可见事实限制为一个标题/正文均为“分享图片”的微博和 20 条评论。它保留了评论对网络工具、举报、拼接、时间错位和资格风险的不同说法，区分读者反应、未核自述和攻击性/暴力玩笑，没有把评论拼成一个人物、学校、项目或处分过程。

Research 的 strongest judgment 有方向且有条件。当前更合理的解释是，缺失图片载荷促使评论者用举报/翻墙/处分脚本补叙，且拼接或时间错位比已发生处分更符合证据边界。行动阈值具体到原图/原链接、可识别主体、事件时点、正式调查或处分文件及目标学校适用规则，证据闭合前不把评论当作推免规则或个人风险结论，并明确不因暴力玩笑采取对抗行为。竞争解释已排序为载荷缺失补叙、多事件拼接/时间错位、真实网络访问或举报事件被截取、脱离具体事件的规范/情绪表达，且每项都有可区分的后续证据入口。

Research 的四环节核验链（原始载荷同源性、行为是否正式认定、认定是否适用于目标学校规则、个人是否实际遭遇资格/接收结果）能把来源生产观察与现实后果分离。边界覆盖本 thread 及 20 条评论，reversal evidence 说明原图、时间线、官方通报或独立来源出现时如何改判。没有将“拼接”写成已证事实，也没有把“尚未闭合”当作唯一结论。

### Promotion audit 复核与最终处置

我逐条挑战 Research 的 promotion audit。唯一 semantic candidate 的 22 个证据锚点均为真实 blocks，范围仅限该微博及评论。当前证据已足以形成“无载荷图片引发风险补叙和来源争议”的可复用 observation，但没有主体、时点、规则、正式调查、处分或学业结果，不能晋升为 Claim，也不应创建正式 observation、report 或 relation。故保留唯一 semantic record，disposition=`observation`，不制造 Claim。

### Review 交接

本轮净增认识是把“举报/翻墙/保研风险”从可能的事件叙事降回来源生产观察，并明确从图片载荷到资格结果的四个闭合环节。下一步先取得原图/原始链接、时间和主体，再查正式规则与处置记录；补证前维持未确认状态，不因评论区的惩罚想象改变升学组合或采取对抗行为。

`claim_transfer_context`: [{"path":"research/knowledge_transfer/06_现实推断操作.md","sha256":"3bb99a5019f6ec2fb9e5bee8352e27e11ef19889cc4cd989dbb34a321f171285","full_text_passed":true},{"path":"research/knowledge_transfer/07_Claim判断传承.md","sha256":"23c1a9f4160ef67c6859a65b8dcf4f47b4b89afd5642ec08e5127f958a696351","full_text_passed":true}]

`claim_quality_preflight`: {"bad_pattern":"把评论词汇串成已发生举报、处分和评优保研资格丧失，或因图片缺失只写无法核实","why_bad":"正文没有图片载荷，评论没有共同主体、时点、规则或结果，完整事件链超出证据；但评论的冲突和拼接质疑本身支持缺失载荷促成补叙的机制","rewritten_judgment":"无载荷图片目前只支持读者围绕举报和网络工具风险的补叙，拼接或时间错位比已发生处分更符合边界；在原图、主体、时点和正式记录闭合前，不把评论当作评优保研规则或个人风险结论"}

<!-- review-research-audit-complete -->

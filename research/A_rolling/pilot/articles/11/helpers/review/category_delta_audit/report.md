# 第11篇 Review 辅助核对：类别增量与同 ID 修订

## 身份、状态与边界

- 实际 canonical task name：`/root/native_main_run/pilot_11_review/category_delta_audit`。
- 派发方式：`fork_turns=none`。实际状态：`completed`。
- 本辅助只核类别接续、两条指定旧记录的修订完整性，以及提案所呈现的新记录关联边界；不代替主 Review 裁决。
- 仅访问指定包内材料；未访问网络或 Library，未打开数据库，未修改工具、提示词、输入、旧轮或提案，未提交，未另开 helper。唯一产物是本目录的 `report.md` 与 `completion.json`。

## 一、实际亲读范围与输入定位

以下六项按任务指定顺序读取。路径均以 `/workspace/scratch/f6563645834d/A_Rolling_Ready/` 为包根；完整绝对路径另存于 `completion.json`。

| 顺序 | 输入及定位 | 实际阅读范围 |
|---|---|---|
| 1 | `research/A_rolling/pilot/articles/11/input/001/thread.md` | TI-E4FDDC1301 全部原文、元数据和9条评论；1标题、2正文、9评论正文，共10个来源部分、12个原文块。 |
| 2 | `research/A_rolling/pilot/articles/10/input/001/thread.md` | WE-0F2BF8EB85 全部原文、元数据和11条评论记录；1标题、4正文、10条非空评论正文，共12个来源部分、15个原文块；评论0001为空。 |
| 3 | `research/A_rolling/pilot/articles/11/input/categories.json` | 程序提取并完整亲读 `@peer_competition`（数组索引17）、`@source_production`（11）、`@study_conditions`（13）、`@portfolio_exit`（7），包括各自全部字段和数组。另只对全体类别的ref做接续计数。 |
| 4 | `research/A_rolling/pilot/articles/11/input/previous/decision.json` | 完整亲读 `semantic_records[0]`：`p10-01-liu-preemptive-defense`；`semantic_records[11]`：`p10-12-source-family-and-current-comments`。未扩称已读其余旧记录。 |
| 5 | `research/A_rolling/pilot/articles/11/drafts/knowledge_proposal.json` | 全文，包括类别增量、7条记录及handoff。 |
| 6 | `research/A_rolling/DATA_TOOLS.md` | 全文；重点核“预调查增量与K0”“观察、开放记录与关系”的浅合并、完整记录与持久引用约定。 |

另已完整读取本辅助 `task.md`。未亲读 `TI-FD94721180`、`XH-025F131DF4` 或其他类别例证所引用的关联原文；因此下文对新p11记录的判断属于“提案文本与已读类别定义之间的关联核对”，不是对这些来源事实的独立复核。也未亲读新记录所联 `@background_qualification`、`@selection_criteria`、`@gate_opportunity`、`@preparation_practice` 的完整定义，不对这些类别作完整语义认证。

## 二、类别ref与替换数组核对

依据 `DATA_TOOLS.md` 的“预调查增量与K0”，逐篇只交新增或修订类别；按ref作字段级浅合并，未列类别和字段继承，显式数组整体替换。当前提案符合这一接续形态：只修订既有 `@peer_competition`，没有新ref或删除ref。对输入ref集合和提案进行内存中的浅合并后，仍为18类，未写入任何类别文件或数据库。

定位：提案 `categories[0]`；旧词典 `categories.json[17]`。

| 核对项 | 实际发现 | 建议 |
|---|---|---|
| ref与名称 | 沿用 `@peer_competition`；未列 `name`，因而继承“同伴竞争、信息互动与争议应对”。 | 可保留，不需为修订重复提供name。 |
| definition、boundaries、logic_use | 三个旧字符串均逐字保留为新字符串的完整前缀，再追加限定，没有删改旧规则。 | 可保留结构。新增公开表达、表面合群和关系预期的界限有刘恒原文支撑。 |
| examples | 旧8项逐字保留且顺序不变，新数组10项。追加第9项为刘恒同文细化，第10项为FD947主帖及评论0006、0007。 | 未发现数组替换丢失旧例证。第9项经本辅助亲读核到；第10项须由亲读FD947的主Review确认，不能以本辅助结果替代。 |
| retrieval_terms | 旧22词逐字保留且顺序不变，新数组27词。追加“不发不合群”“互相都不戳破”“放榜日”“别人应得的”“我走我的”。 | 前两词可在已读TI/WE中核到；后三词的原文定位本辅助未复核。 |
| 其他类别 | `@source_production`、`@study_conditions`、`@portfolio_exit` 未列增量，完整继承；其余14类只作ref集合核对，不声称复核其全部定义。 | 无须仅因本篇使用某类就改写其定义。 |

新增边界“公开同步不等信任恢复”“同学都知道只是本人对他人认知的报告”与 `TI-E4FDDC1301#text:0001` 一致。原文既有不接热点和交往收缩，又有因不发不合群而跟随转发，支持把两种行为并存保存；没有对方真实知情、真实信任恢复或避险成效的测量。

本篇只交一个类别修订不等于K0最终词典只有一类。最终汇合仍须依 `DATA_TOOLS.md` 提交完整最终词典；本辅助未开展汇合或提交。

## 三、两条p10同ID修订的完整性与证据边界

### 1. p10-01-liu-preemptive-defense

定位：旧 `input/previous/decision.json` 的 `semantic_records[0]`；新 `drafts/knowledge_proposal.json` 的 `semantic_records[0]`。

实际比较结果：旧7个字段全部存在；id、kind、status、evidence_status不变；旧text逐字完整保留，新内容仅追加。5个旧类别及顺序完全保留；旧3个source_blocks全部保留，追加 `TI-E4FDDC1301#text:0001`；另增加updated_from对象。没有发现以新短文替代旧事实或删除旧来源。

旧事实已经由本辅助在WE原文回核：刘恒来自辽宁、大四，年级/专业断层第一与已保研；入学前目标和举报视频接触；三年多社交防备、两三个跨届跨院好友及“没有利益冲突”；团队竞赛独自报名；朋友圈节日表达及跟随转发；公示后一两个月隐藏去向；有前提的举报意愿。标题“四年”“拉黑全部室友”没有被偷换为实际四年账号拉黑，导语寄回吹风机的未具名学生也没有被合到刘恒。定位为 `WE-0F2BF8EB85#title:0001`、`#text:0001`、`#text:0003`。

追加段可在 `TI-E4FDDC1301#text:0001` 直接核到：同学都知道人设与不戳破属于刘恒的报告；电话中语速慢、回答模糊属于采访者观察，“似乎”保留推测程度。提案没有将其扩大为所有场景事实、临床判断或新的独立受访者。

建议：可沿同一ID采用完整修订。新增TI块是同文载体与解释边界细化，不应增加刘恒人数、经历次数或独立核验次数。

### 2. p10-12-source-family-and-current-comments

定位：旧 `input/previous/decision.json` 的 `semantic_records[11]`；新 `drafts/knowledge_proposal.json` 的 `semantic_records[1]`。

实际比较结果：旧7字段全部保留；id、kind、status不变；2个旧类别及顺序不变；旧18个source_blocks逐字按原顺序完整保留，追加9个TI评论块后为27项。text除将“当前WE”明确为“第10篇WE原文”、将“当前采访者”明确为“WE报道采访者”外，旧文本全部保留，再追加本篇TI评论处置。evidence_status改写为两轮覆盖与本篇新增边界；空评论仅作结构、缺失载荷不补事实的旧约束仍在完整text中保存。

本辅助原文核实：

- WE的11条评论记录中0001为空，0002和0004的子回复计数各为字符串3，无对应子回复正文。非空评论只提供反应、评价或问题，未出现可识别的新本人保研经历。
- TI九条评论均有正文；0004子回复计数为字符串5，现有正文中没有这5条回复；九条的parent_comment_id与is_author均为空。其昵称哈希实际非空，因此只应说父ID、作者标记为空，不应扩大成TI全部身份字段为空。提案追加段当前没有犯后一错误。
- 对TI评论0001至0009的逐条概括与可见文本相符。评论0004“读三年出来就业岗位更少了”是评论者预期，不能变成就业数据、已退出读研或一次三年后追踪结果。评论0003、0005、0006、0009的短语不能补成确切身份、事件年份或完整经历。
- TI标题是WE标题的逐字子串。TI两正文块去空白后，与WE正文自“今年的保研季刚刚结束”开始、至“但拿不到交易记录”结束的片段连续一致。WE紧接下一句才引入李砚，后续方媛、汪琪没有进入TI正文。

**应作一处措辞精确化：**提案写“正文除空白与WE开头连续一致”。WE `#text:0001` 开头还重复了标题和话题标签，所以TI不是WE整个正文字符串的字面前缀；连续一致关系从重复标题之后的导语开始。建议改为：“TI正文去空白后，与WE正文去掉开头重复标题及话题标签后的导语至‘拿不到交易记录’连续一致；WE下一句才介绍李砚。”同文结论成立，调整只消除比较起点歧义。

建议：可沿旧ID保留WE内容并追加TI逐条处置；不得将两平台计为两个独立报道事实样本、两名刘恒或两次举报经历。原始媒体、传播方向、发布时间和节录动机均未核，不从篇次倒推。

两条updated_from都标 `run=pilot/articles/10`、`file=input/previous/decision.json`。实际比对入口是本篇11的 `input/previous/decision.json`，run指来源轮次；报告或后续工具使用时应写明此相对路径的基准，避免把两字段直接拼成第10篇的previous文件。本辅助未把该元数据作新证据来源。

## 四、新p11记录的类别关联核对及未复核范围

本节逐条读过提案，但**没有亲读五条记录引用的FD947原文，也没有亲读对照来源025F**。以下结论不得标成关联原文已验证。

| 完整记录ID与提案定位 | 已读类别定义下的判断 | 对主Review的具体建议 |
|---|---|---|
| `p11-01-fd947-comparison-and-recovery`；semantic_records[2] | 提案明确写同伴结果信息进入自身比较，继而出现学习状态、练习反馈和恢复动作；按提案表述，`@peer_competition`、`@study_conditions`均可成立。没有实际换目标，未联`@portfolio_exit`是审慎的。 | 亲读 `TI-FD94721180#text:0001` 核清消息、浏览、作答、批卷、低分反馈及恢复的顺序。`XH-025F131DF4#text:0002`、`#text:0004`、`#text:0005`和旧`p10-13-peer-outcome-and-self-evaluation`的事实及原身份，本辅助不能独立复核；保持对照而不增计025F。 |
| `p11-02-fd947-job-search-and-exam-plan`；semantic_records[3] | `@portfolio_exit`可保存求职受阻与未来考研意向的不同阶段；`@study_conditions`可保存明确压力和行动条件。初读提案时，朋友圈同伴去向与自身求职、考研计划的关系写得较弱，存在只因同段出现同伴词就联`@peer_competition`的风险。 | 必须据 `TI-FD94721180:comment-0001#text:0001` 核到“同伴信息进入自身比较”后才保留peer；若只有他人去向罗列，缩至portfolio_exit和study_conditions。即便有明确自我比较，也不能进一步写成它触发“28考研”计划，除非原文明说。主Review后续消息见本节下方，属于其亲读反馈，不是本辅助亲读。 |
| `p11-03-fd947-ustc-and-practice`；semantic_records[4] | 按提案，明确接触同伴中科大去向并哭泣，次日有具体练习困难，足以条件性联peer和study；将别人的中科大去向与本人报考分开是必要边界。 | 亲读 `TI-FD94721180:comment-0002#text:0001` 后确认。保留事件顺序，不能估算情绪对次日成绩的净效应；`@preparation_practice`定义不在本辅助亲读范围，由主Review核其纳入条件。 |
| `p11-04-fd947-deservingness-reappraisal`；semantic_records[5] | 按提案，两条评论都有具体同伴比较、羡慕与重评，peer与study关联可以成立。重评可作为自述状态/应对保存，不需要补最终录取。 | 亲读 `TI-FD94721180:comment-0006#text:0001`、`:comment-0007#text:0001`；对方“三年努力”仅是评论者解释，不验证对方真实投入。保持“两个发言记录”，不改写成已核两名自然人，也不把态度重评补成持续恢复。 |
| `p11-05-fd947-gpa-comprehensive-gate`；semantic_records[6] | 未联peer；按提案只见绩点、综测与失利，没有同伴行动或本人比较过程，不应因保研竞争背景追加peer。未报告退出或新路径，不应追加portfolio_exit。 | 亲读 `TI-FD94721180:comment-0008#text:0001` 核明确失利及推断限度。其现联background_qualification、selection_criteria、gate_opportunity三类的完整定义未在本辅助读取范围内，本辅助不作全项通过认证。 |

关于主Review的后续反馈：主Review消息称其已亲读FD947全文及9条评论，并提供评论0001含“朋友圈认识的好多都保研考研去了，只有我一个每天投完简历要么没消息，要么一面就挂了”的原句。若按其已完成的亲读判断，该句足以支撑自我比较，从而保留p11-02的peer关联；仍不支持把该比较认定为28考研计划的原因。本辅助仅收到这条反馈，**未因此把FD947列入自身亲读范围**。主Review另提示p11-01晚间批改的是下午作答的卷；这是其复核发现，建议在最终记录中分开作答与低分反馈的时间，不能从浏览后收到低分反馈倒推浏览影响此前作答。本辅助同样未独立验证该原文细节。

新记录中的身份、年份及独立性提示本身不要求全部追加 `@source_production`；其主要用途仍是保存具体行为、条件与门槛。只因记录含“不合人”“未报年份”就普遍挂来源生产类，会降低分类区分度。当前五条没有普遍加挂该类，建议保留这种具体对象与分类用途的对应。

## 五、向主Review交付的结论

1. **继承与完整性已核到：**旧18个ref保持连续；`@peer_competition`的旧例证、检索词和文字规则完整保留；两条指定p10修订没有丢失旧字段、旧事实、旧类别或旧source_blocks。
2. **当前两帖证据已核到：**新增刘恒解释边界、TI九评论与5条未采子回复的限制成立；TI与WE是同文连续节录关系，不增加独立人数或独立经历。
3. **建议实际修改：**将p10-12同文比较的起点明确为WE去掉开头重复标题及标签后的导语，避免“WE开头”被读成整个正文的字面前缀。
4. **p11类别建议有范围限制：**p11-02须把“同伴比较已发生”与“它造成考研计划”分开；其余新记录按提案表述未见必须扩类之处。FD947、025F及未亲读类别的事实与定义由主Review承担，本辅助不冒称已经验证。

实际产物：本目录 `report.md`、`completion.json`。以上是辅助核对结果，最终采用、删改与decision由主Review决定。

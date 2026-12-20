# K000002 Research helper：单科条件与旧知识回用核对

## 交付状态与范围

- canonical task_name：`/root/native_main_run/acceptance_article_02_research/rule_evidence_audit`
- status：`completed`
- 任务输入：`/workspace/scratch/f6563645834d/.work/acceptance_checkout/research/A_rolling/state/rounds/K000002/helpers/research/rule_evidence_audit/task.md`
- 当前原文：`input/thread.md`、`input/thread.json`，线程 `TI-0CAE94499E`。
- 数据库：`/workspace/scratch/f6563645834d/.work/acceptance_checkout/research/A_rolling/state/knowledge.sqlite`。
- 查询时状态：last_round=1、completed_articles=1、current_claims=40、report_versions=87、semantic_records=273。
- 本 helper 只读包内输入与数据库，用 `knowledge.py --db <上述绝对路径>` 的只读命令查询；只在本 helper 目录写报告、查询结果及回读副本。未访问网络或 Library，未改输入、提示词、数据工具或数据库，未执行提交，未再分派。

**建议本轮只保存一条开放记录；不必新建或修订观点、报告、类别。** 旧观点 `A-LOCAL-ELIGIBILITY@5` 及其报告 `LEG-A-LOCAL-ELIGIBILITY@5` 已能容纳“资格条件与排序分别核验”的研究框架；当前新增的是未具名主帖下两种课程条件回答及其适用范围缺口，尚未补出可确认的同校同届规则。

## 一、完整阅读、主体及原文锚点

本 helper 先完整读 `packets/research/context.md` 中共同认知、Research 角色与研究指南，再完整读当前 `thread.md`，以 `thread.json` 核元数据，完整读包根 `research/A_rolling/DATA_TOOLS.md`。当前全文含标题、正文、三条已采集评论，共五个原文块，全部读完。分类快照定向完整读 CAT-000006 条目，另读 CAT-000010 的名称、定义与边界；不冒称本 helper 完整读了二十类词典。

| 来源 | 可直接保留的原文 | 本轮解释边界 |
|---|---|---|
| 标题 | “数学学院保研的绩点要求是啥？” | 未具名学校的要求询问。[src:TI-0CAE94499E#title:0001] |
| 正文 | “要求数分高代都至少3.0以上吗？” | 问的是两门课程是否各有条件；问句不能写成已确认规则，也未报告本人两科成绩或已申请状态。[src:TI-0CAE94499E#text:0001] |
| 评论0001 | “只需数分3.0以上” | 可保存为对两门课程范围作收窄的简短回答，不能由“只需”推出达到这一项就足以取得全部推免资格。[src:TI-0CAE94499E:comment-0001#text:0001] |
| 评论0002 | “根据往常经验，中国矿业大学数学学院保研的绩点要求可能会因不同专业和年份而有所不同”；“通常情况下，学校或学院不会要求特定的课程绩点，如数分高代至少3.0以上”；“更关注学生的总体绩点和排名” | 校名由此评论提出，回答没有具体年份、专业、办法或条款；“往常经验”“通常”均不能认证学校的当届规则。[src:TI-0CAE94499E:comment-0002#text:0001] |
| 评论0003 | “私” | 无实际私聊内容或政策答复；不补已建立联系、取得文件或得到答案。[src:TI-0CAE94499E:comment-0003#text:0001] |

主帖 `year=null`，原始 meta 为 `{"author_key_hash":null,"platform":"tieba"}`。三条评论的 `year`、`parent_comment_id`、`speaker_metadata.is_author` 均为 null。评论昵称 hash 分别为 `741cb93a263fb7d5`、`a23bfe90d7f1e611`、`e6c9c8c2f61dbf2a`，均不是主帖 author_key_hash。没有进行虚构同作者键查询，也不因评论昵称不同而声称已确认现实中的独立身份。评论0002的 `sub_comment_count="1"` 只表明采集元数据存在子回复计数，当前材料没有可归属给该子回复的正文。

由主题和课程条件语境，**优先按本校推荐资格的疑问研究**有依据；原文没有明确说报名、初筛、资格公示或接收考核，不能把阶段推断写成明示流程。“中国矿业大学”可作为下一步核查的校名线索，不能回填主帖学校，更不能无据补成北京校区或某届某专业。

### 两种回答到底冲突在哪里

如果二者针对同一院系同届规则，那么“数分有3.0条件”与“通常不要求特定课程绩点”在课程条件层面有张力。但当前没有共同适用范围或具体条文，不能据措辞确定两位回答者讲的是同一套制度，也不能凭一条回答更长就裁定其更可靠。

更实质的认识是：**重视总体绩点或排名，并不逻辑排除课程条件同时存在。** 资格筛选可以先查某项条件，再在合格者中计分排序；这是对条件关系的解释，不是据本帖认定学校确有这一流程。同样，“数分3.0以上”至多提供候选课程条件，既不能替代综合排序，也未说明高代是否完全不受其他及格、挂科或课程要求约束。

## 二、真实查询及检索边界

所有数据库查询的公共前缀为：

```sh
python3 /workspace/scratch/f6563645834d/.work/acceptance_checkout/research/A_rolling/knowledge.py --db /workspace/scratch/f6563645834d/.work/acceptance_checkout/research/A_rolling/state/knowledge.sqlite
```

下表列实际追加的参数；完整命令、原始 stdout 和退出状态保存在同目录 `query_initial.json`、`query_followups.json`。表中命中数为该实际查询返回的数量。

| 实际参数 | 返回数 | 用途或处置 |
|---|---:|---|
| `search --category CAT-000006 --scope claim --limit 50 --offset 0` | 1 | 仅 C-000001@1：学院率与群体流动，不能直接回答单科条件。 |
| `search --category CAT-000006 --scope observation --limit 50 --offset 0` | 1 | observation 1：大工群体率与入口口径，非当前规则证据。 |
| `search --category CAT-000006 --scope semantic --limit 50 --offset 0` | 35 | 选中 p06-16、p06-20、p06-21 完整回读。 |
| `search '数分\|3.0\|矿业\|单科\|绩点' --scope claim --limit 100 --offset 0` | 4 | 初步词项召回多为考核/课程问题，未把它们作本校课程规则。 |
| 同上关键词，`--scope report --limit 100 --offset 0` | 8 | 初步候选，保留原始结果。 |
| 同上关键词，`--scope semantic --limit 100 --offset 0` | 28 | 覆盖具体公式、额外资格条件以及无关统考单科记录。 |
| `search '数分\|3.0\|单科' --scope source --limit 100 --offset 0` | 100 | 达到分页上限；这是粗召回，未穷尽，不能据此声称全库没有其他来源。随后改用下方窄词。 |
| `search '矿业' --scope source --limit 100 --offset 0` | 8 | 本帖1块；另7块含四篇学校相关候选及一般矿业学科提及。学校相关候选按下节完整回读。 |
| `search '数分\|3.0\|矿业\|单科' --scope legacy --limit 100 --offset 0` | 12 | 多为数学考核资料与导师名额旧原件，未当具体规则。 |
| `search '3.0' --scope source --limit 100 --offset 0` | 14 | 与当前课程规则直接相关的仅本帖正文和评论0001、0002；其余包括其他课程成绩叙述、日期、3.0w字等。 |
| `search '矿大' --scope source --limit 100 --offset 0` | 4 | 两块来自矿大北京接收经历，一块是数学所接收者谈矿大学生，一块为“青春矿大”转引标签。 |
| `search '数分3' --scope source --limit 100 --offset 0` | 1 | 只有本帖评论0001。 |
| `search '数学学院保研的绩点要求' --scope source --limit 100 --offset 0` | 2 | 本帖标题和评论0002，未找到另一线程。 |
| `search '资格' --scope claim --limit 100 --offset 0` | 8 | 找到 A-LOCAL-ELIGIBILITY@5；分类检索没有命中它，因其当前 categories、observations 均为空。 |
| `search '单科' --scope semantic --limit 100 --offset 0` | 6 | 均为升学考试分科或备考关系，不将其直接归入课程绩点问题。 |
| `search 'TI-0CAE94499E' --scope semantic --limit 100 --offset 0` | 0 | 未找到已提交同原帖开放记录。 |
| 同原帖ID，`--scope report --limit 100 --offset 0` | 0 | 未找到同原帖报告引用。 |
| 同原帖ID，`--scope legacy --limit 100 --offset 0` | 0 | 未找到同原帖旧原件。 |
| `search '3.0' --scope semantic --limit 100 --offset 0` | 0 | 未找到已提交开放记录的该数字线索。 |
| `search '矿业' --scope semantic --limit 100 --offset 0` | 0 | 未找到已提交开放记录的该校名词项。 |

表格中的竖线为显示需要转义，实际命令中的关键词是工具约定的 OR 词项，如 `数分|3.0|矿业|单科|绩点`；完整实际命令以查询日志为准。负面结果仅限这些字面检索与下述已回读材料，不等于外部世界无规则，也不排除本包未被这些词项召回的文字。

## 三、最接近的已提交认识：完整回读及可容纳范围

### 1. A-LOCAL-ELIGIBILITY@5 与 LEG-A-LOCAL-ELIGIBILITY@5

实际执行并完整阅读：

```text
claim A-LOCAL-ELIGIBILITY@5
report LEG-A-LOCAL-ELIGIBILITY@5 --format markdown
```

副本为 `old_claim.json`、`old_report.md`。报告标题为“外校给了机会，本校资格还要核什么”，知识轮次 -1。其第5版保留本校计分、推荐名额、额外英语条件、外校机会和备选启动的区别；报告也明确雅思替代只是作者报告，尚未取得规则文件与最终系统动作。[report:LEG-A-LOCAL-ELIGIBILITY@5]

这份旧报告足以提供当前所需的条件核验框架，但旧版摘要主要列实际经历。本帖没有新获/失资格结果、实计成绩或正式规则，因而没有迫使它改变机制解释、适用范围或行动建议。把本帖升为独立观点，容易把“应分别核条件和排序”重复建库；把其直接当支持观察挂入旧观点，又容易让未核课程说法看似增加了一次已发生的资格案例。

本 helper 完整读了报告全文与其原始研究记录；没有声称逐条重验报告所列的全部九个直接来源块。影响本次判断的英语例已回到完整线程，见下。

### 2. p06-16-eligibility-conditions-and-substitute，seq=0

实际执行 `semantic p06-16-eligibility-conditions-and-substitute --seq 0` 并完整读全部 JSON、links，副本 `semantic_conditions.json`。它明确：额外条件与相对排序分开，替代凭证的有效性、出分、提交、采信也须分开。底层 `thread XH-9455D293E6 --format markdown` 全文已读，含标题、两块正文，无已采集评论；副本 `source_XH-9455D293E6.md`。

关键原文为：

- “如果这个测试过不了，就不能有保研资格”；
- “本以为有了专利加分就稳了，没想到几乎每个保研的同学都有加分”；
- “如果我雅思考到7，也可以免水测”；
- “保研34名，我排30名”。[src:XH-9455D293E6#text:0001]

这个过程支持区分独立语言条件和名额内排序：在作者叙述中，专利、竞赛加分并未直接解除英语限制，达到雅思7后仍等待排名。它不能证明当前学校有数分课程条件，也不能把雅思7换成数分3.0；只有“不同条件的逻辑功能须分别确认”可用于比较。[report:LEG-A-LOCAL-ELIGIBILITY@5]

### 3. p06-20-conditional-score-comparison 与 p06-21-peer-pools-and-unanswered-rules，均 seq=0

两条均实际执行 `semantic ID --seq 0` 并完整读全部 JSON、links，副本 `semantic_formula.json`、`semantic_ranking.json`。底层 `thread XH-FA4C548C3A --format markdown` 完整读完：标题、正文0001—0021、全部十条已采集评论；副本 `source_XH-FA4C548C3A.md`。

原文自称“23级南开数院”，来源元数据 year=2026；两种时间表述分别保存，不把23级自动改为2023年资格评定。[src:XH-FA4C548C3A#text:0001]

所报公式是“BCD绩点 × 95% + 综测/25 × 5%”；资格范围是“大类”“提交推免申请的同学中”“综合成绩前31名”。原文举绩点3.74392、综测10者获得最后一席，绩点3.76488、综测0者差一席，并据末席反推当届“纯绩点保研线”约3.765。[src:XH-FA4C548C3A#text:0005][src:XH-FA4C548C3A#text:0012][src:XH-FA4C548C3A#text:0013][src:XH-FA4C548C3A#text:0015]

这说明应区分课程资格条件、综合计分方式、候选集合和由末席结果反推的参考线。3.765是该来源特定候选集合和所报公式下的事后参考，不是当前3.0的替代答案，也不是可跨校移植的课程门槛。本次没有重新进行该公式精算；开放记录内的验算是旧研究已保存的计算，当前判断只使用原文明确的公式、集合及反推性质。

p06-21 的48席、大类31席、省身17席及不同排名范围，进一步约束“排名达到一定标准”必须说明在哪个集合排名；它不直接补全当前学校、名额或指标。[src:XH-FA4C548C3A#text:0002][src:XH-FA4C548C3A#text:0003][src:XH-FA4C548C3A#text:0012]

## 四、矿业/矿大与同原帖线索：哪些已打开

对实际召回的五篇学校相关候选均使用 `thread ID --format markdown` 保存并完整阅读。下列年份均来自各篇元数据或明确正文，不能转给当前无年份帖子。

| 完整线程与本地副本 | 原文锚点与内容 | 为什么不能补当前规则 |
|---|---|---|
| ZH-67EB787AF1；`source_ZH-67EB787AF1.md` | year=2023，作者本科自述江苏某双非、信息与计算科学；列表写“中国矿业大学北京”参营、优营，正文写“矿大北京线上面试”，后文自报已有其offer。[src:ZH-67EB787AF1#text:0001][src:ZH-67EB787AF1#text:0002] | 这是外校接收经历，校名又明确带北京；未给矿大本科侧数学课程资格，不能当同校同关卡或同人续篇。完整读标题、三块正文，无已采集评论。 |
| ZH-C334CA21EF；`source_ZH-C334CA21EF.md` | year=2024，标题指24年数学所；作者自述提名与面试，称“今年9月份的时候矿大有个学生来找我”，因已招人后名额问题尝试失败。[src:ZH-C334CA21EF#title:0001][src:ZH-C334CA21EF#text:0001] | “矿大”未在该学生叙述中细分学校；问题发生在数学所接收名额，不是本科推荐课程条件。完整读标题、两块正文及四条评论，未见数分3.0。 |
| ZH-DA17F9312F；`source_ZH-DA17F9312F.md` | year=2020，标题“基础数学选择学校，导师？”，正文比较中国矿业大学、北师大、首师大及导师选择。[src:ZH-DA17F9312F#title:0001][src:ZH-DA17F9312F#text:0001] | 是升学/导师选择建议，无本科课程条件或当前帖身份连接。标题、一块正文完整读，无已采集评论。 |
| ZH-A90A32A4B6；`source_ZH-A90A32A4B6.md` | year=2020，标题讨论2021年USNews；正文并列中国矿业大学和中国矿业大学北京。[src:ZH-A90A32A4B6#title:0001][src:ZH-A90A32A4B6#text:0001] | 学科排名议论不能确认本科推荐规则，也提示两个校名不可任意合并。标题、一块正文完整读，无已采集评论。 |
| ZH-058330DB3C；`source_ZH-058330DB3C.md` | year=2026，正文自称以2026一志愿录取样本比较学硕专硕，含“中国矿业大学，计算机科学与技术学硕302.3……计算机技术专硕380.1”。[src:ZH-058330DB3C#text:0001][src:ZH-058330DB3C#text:0002] | 学科、通道、量表与问题均不同；不把文章的统计或解释当外部核实，也不把录取均分当本校数学课程资格。标题、三块正文完整读，无已采集评论。 |

“矿业”检索中其他命中为一般矿业学科/学校沿革片段，“矿大”中另有“青春矿大”转载标签；只做候选筛除，未完整回读这些无关线程，不以它们建立事实判断。当前主帖缺少作者键，不能使用上述任何人的作者键把各篇强行合并。

**定向结果：本次已查关键词与已回读候选中，没有找到第二个能确认当前学校、适用年份和数分3.0具体条款的来源。** 不是确认不存在规则，也不是确定第一条评论错误。

## 五、最小增量与具体研究结论

### 可支持的有限判断

1. 当前存在一项清晰的课程条件疑问：数分和高代是否各需3.0以上；评论0001把候选条件收窄为数分。[src:TI-0CAE94499E#text:0001][src:TI-0CAE94499E:comment-0001#text:0001]
2. 评论0002提供“中国矿业大学数学学院”的核查线索与“通常看总体绩点/排名”的泛称，但没有把该校当届课程要求查实。[src:TI-0CAE94499E:comment-0002#text:0001]
3. 现存旧材料能够说明应把额外资格条件、综合计分及相对排序放在不同层面核验；不能由其中一项存在推断其他项不存在。[src:XH-9455D293E6#text:0001][src:XH-FA4C548C3A#text:0005][src:XH-FA4C548C3A#text:0012][report:LEG-A-LOCAL-ELIGIBILITY@5]
4. 当前没有本人绩点、排名、资格结果或已采信文件，不能评价发帖者能否保研，也不能输出中国矿业大学数学学院的已核门槛。

### 为什么推荐开放记录，而不是新增观点或改报告

CAT-000006 已明确包含未核规则陈述、转述及疑问，并区分独立门槛、综合计分项与未知机制；CAT-000010 已涵盖具体信息需求、答复与仍未确认的条件。当前材料落在现有边界内，不需新增类别，也不必为“课程”两字扩写通用类别。

建议一条开放记录同时保留正文问题、评论0001的局部回答、评论0002提出的校名及泛称，以及主帖年分/作者键缺失。可关联 CAT-000006、CAT-000010，并把 `LEG-A-LOCAL-ELIGIBILITY@5` 作为相关报告引用；关联意为核验框架的接续，不是该校规则已经被旧报告证明。

按 DATA_TOOLS，观察也允许保存“某人说了某句话”这类可复用事实，因此不是技术上禁止观察。本轮选择开放记录的实质理由是：真正要追踪的对象仍是两种回答的适用范围与待核规则，没有新增一次已明确发生的资格过程。若又追加一条同义观察，会重复保存同一条未核来源，且容易让旧观点关联看似有新结果支持。此时一条开放记录已经完整保留净增信息。

建议记录核心文本可以是：

> 未具名数学学院主帖问数分、高代是否都至少3.0以上；评论0001只答“只需数分3.0以上”，宜在两门课程比较范围内理解，未说明达到此项即足以取得推荐资格。评论0002自行指向中国矿业大学数学学院，泛称通常看总体绩点与排名而不要求特定课程，未提供届别、专业或条文；校名是核查线索，尚非主帖身份确证。主帖年份与作者键均为空，昵称hash不作作者键；“私”未带回实际答复。已查本包相近校名及3.0来源，未补到同校同届具体条款。现有资格研究支持分开查课程条件、综合计分、排序及采信程序，不以一般排名关注排除课程条件，不把候选单项条件写成全部资格的充分条件。[src:TI-0CAE94499E#title:0001][src:TI-0CAE94499E#text:0001][src:TI-0CAE94499E:comment-0001#text:0001][src:TI-0CAE94499E:comment-0002#text:0001][report:LEG-A-LOCAL-ELIGIBILITY@5]

这只是 helper 的研究建议，不是 decision.json，也未提交。

### 哪些后续证据会改变判断

最短核查链是先确认主帖实际学校、院系/专业与适用届别，再取得该届推荐办法及课程条件附件。条款若明列数分3.0、未列高代，可确认评论0001所述课程范围；仍须另查其他资格条件和排序方式，不能直接推出充分性。若完整条款只规定学业总指标且明确没有相应课程条件，才有依据限制或否定评论0001在该范围内的适用。若两条回答来自不同届别，应保存规则变化而不是裁成一方普遍错误。末席绩点、公示排名或另校语言案例都不能替代这一步。

## 六、产物与主 Research 接续入口

本目录交付：

- `report.md`：本报告。
- `query_initial.json`：状态、CAT-000006三个范围的真实查询及定向类别快照。
- `query_followups.json`：关键词查询原始返回、窄检索、回读命令及保存路径。
- `old_claim.json`、`old_report.md`：完整观点及报告第5版。
- `semantic_conditions.json`、`semantic_formula.json`、`semantic_ranking.json`：三条完整seq=0开放记录。
- `source_XH-9455D293E6.md`、`source_XH-FA4C548C3A.md`：影响本判断的完整旧原文。
- 五份 `source_ZH-*.md`：上表学校候选完整原文。
- 五份 `search_*.json`：同帖semantic/report/legacy及3.0、矿业semantic的空结果原件。

主 Research 应以自己的回读记录确认采用范围；以上“完整读”均指本 helper 实际阅读，不冒称主 Research 已读。最关键的接续是 `LEG-A-LOCAL-ELIGIBILITY@5`、`p06-16-eligibility-conditions-and-substitute (seq=0)`、`p06-20-conditional-score-comparison (seq=0)`、`p06-21-peer-pools-and-unanswered-rules (seq=0)`，以及各自上述原文块。


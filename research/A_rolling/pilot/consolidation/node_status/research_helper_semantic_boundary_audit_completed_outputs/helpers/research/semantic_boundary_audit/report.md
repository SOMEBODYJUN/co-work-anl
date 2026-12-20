# 汇合Research独立语义边界审读

## 任务与完成状态

- 真实canonical task_name：`/root/native_main_run/pilot_consolidation_research/semantic_boundary_audit`。
- 状态：**completed**。本席是Research的独立边界审读helper，不是最终Review。
- 本轮根：`/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation`。
- 完整阅读对象：20类词典、semantic_batches 001—006的全部154条完整记录，包含text、categories、source_blocks、reports、status及其他实际存在字段。
- 交付：本文件及同目录`proposals.json`。没有修改输入、历史交付、提示词、工具或数据库，没有写本轮research.md或drafts，没有访问网络、Library，也没有再派helper。

结论是保留20类的不同用途，不提出类别合并或记录删除。建议在**8条旧记录补10个类别关联**，并修订**1条来源关系措辞**；另列2项可选的分类精简，供Research决定是否采用。这些都是沿用原ID的完整修订建议，不增加独立案例数。

## 一、实际阅读范围

### 1. 六批完整记录

| 文件（相对本轮根） | 条数 | 实际首尾完整ID | 跨篇范围 |
| --- | ---: | --- | --- |
| input/semantic_batches/001.json | 30 | p01-01-profile → p01-30-question-hit-threshold | p01第1—30条 |
| input/semantic_batches/002.json | 28 | p01-31-narrative-and-coverage → p02-24-starting-preferences | p01第31—34条；p02第1—24条 |
| input/semantic_batches/003.json | 24 | p02-25-linked-questions → p03-19-ai-and-format | p02第25—29条；p03第1—19条 |
| input/semantic_batches/004.json | 25 | p03-20-source-purpose-continuity → p04-20-difficulty-diagnosis | p03第20—24条；p04第1—20条 |
| input/semantic_batches/005.json | 22 | p04-21-practice-capacity → p04-42-comment-identities | p04第21—42条 |
| input/semantic_batches/006.json | 25 | p04-43-payload-and-coverage → p05-20-competing-explanations | p04第43—47条；p05第1—20条 |

合计154条：p01共34、p02共29、p03共24、p04共47、p05前20条。批次号不是文章号；本席没有把六批写成六篇全部记录，也未把p05余下记录或p06记录算入已读。`proposals.json`的read_batches逐一保存154个实际ID。

### 2. 完整读过的文件

以下路径均为实际打开并读完全文的文件。主任务文件与词典分块完整读取；每个语义批次独立完整输出，没有用摘要代替记录正文。

1. `/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/helpers/research/semantic_boundary_audit/task.md`
2. `/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/categories.json`
3. 上表的六个semantic_batches文件。
4. `/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/001/thread.md`：标题、正文0001—0004、评论0001—0011。
5. `/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/002/thread.md`：标题、正文0001、评论0001—0005。
6. `/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/003/thread.md`：标题、正文0001、评论0001—0013。
7. `/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/02/review_evidence/ZH-2C413BFE30.md`：标题、正文0001—0003、评论0001—0003。
8. `/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/02/review_evidence/ZH-52B17682D8.md`：标题、正文0001—0002、评论0001—0002。
9. `/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/09/review_evidence/thread_ZH-0BB66E87E6.md`：同一来源ID的包内已存原文，标题及正文0001—0004；本席没有因此阅读或审查第09篇Research/Review。
10. `/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/02/review_evidence/LEG-LEGACY-MC02@2.md`：完整指定版本报告，含原始研究记录与成员证据。

### 3. 定向读取，未冒充全文

- `packets/research/context.md`首次整文件输出被截断，随即按1—220行重读；共同提示词、角色提示词、认知入口及完整研究指南均已完整取得。后续清单并非本席完整阅读对象，不以首个截断输出声称读完packet全体。
- `input/semantic_record_provenance.json`：读取mechanical_rule、两种path_base及本报告所涉具体记录的完整versions/latest/batch；未逐条审查其他记录。`input/pilot_articles_index.json`读取路径基准与前两篇具体索引，未把索引当原文。
- `input/pilot_articles/01/decision.json`：p01-14-support-and-authority、p01-17-portfolio-conditions、p01-21-pressure、p01-33-extra-hit-comment、p01-34-history-inheritance及完整handoff。
- `input/pilot_articles/02/decision.json`：p02-17-social-identity、p02-19-pressure-support及完整handoff。
- `input/pilot_articles/03/decision.json`：p03-09-difficulty-perception。
- `input/pilot_articles/04/decision.json`：p04-38-aspiration-and-gates。
- `input/pilot_articles/05/decision.json`：p05-14-trial-choice及完整handoff。
- 各篇Review为问题导向回查：01第三至五节相关部分；02评论0005处置、第三节来源关系、类别及历史补挂说明；03首读评论处置和本轮边界说明；04评论0031的首读与结果分层；05第四至六节及资源/权限相关段。没有声称完整重读五篇Review，更未重读第06篇。
- `/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/02/review_evidence/ZH-8A724643FF.md`只读完整`[src:ZH-8A724643FF#text:0002]`。
- `/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/05/review_evidence_clean/thread_e815.md`只读完整正文0003、0004、0005、0009、0010块。
- `/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/004/thread.md`只回读完整`[src:ZH-181FF875CA:comment-0031#text:0001]`，不把237块全部算成本席新读。

## 二、20类为什么仍应保留

本席判断同义与否的依据，是分类要召回的现实对象及比较用途，而非记录能否同时挂两类。表中18—20类定义已全文读过；18类在本六批找到可回补的具体实例，19—20类在本六批没有足够的核心样本，本席只判断其概念边界，不冒充已重新核验后续文章的例证。

| 类别 | 保留的独立用途与相邻边界 |
| --- | --- |
| @background_qualification | 人在某阶段拥有的履历、既往研究与推荐资格状态。p01-01-profile的6/35、数模奖和已得本校名额不等目标方如何筛选。 |
| @selection_criteria | 条件怎样被用于准入、认定和排序，包含有出处的规则转述及解释。p01-12-hit-selection-hypothesis保存“211优先”解释，不与纯背景或一场高分合并。 |
| @signal_fit | 具体内容进入谁的评价、引出什么问题或判断。p02-07-recommender把微几推荐信及主动提到内蕴几何与追问接起来，尚不证明加分。 |
| @gate_opportunity | 人实际走到哪个关卡以及状态效力。p01-05-shandong-return的先落选与后来去向同时保留，不用同一个终局遮掉前序状态。 |
| @capacity_timing | 谁与谁竞争、多少容量、哪一时点和窗口。p01-19-timing区分系统开放与截止；它不是接收状态的另一个名字。 |
| @advisor_authority | 谁推荐、说了什么、还需谁决定。p01-14-support-and-authority及p05-14-trial-choice包含真实招生支持和仍有院系关卡。 |
| @resource_support_referral | 设备、经费、专家、推荐与支持在可得、交付和受益之间的位置。成电服务器/token实际交付并未保证接收，故应与权限交叉，不能合并。 |
| @assessment_response | 实际或拟实施的考核任务、作答、现场条件、反馈与主观难度，分别注明性质。p03-01-paper-structure与p03-09-difficulty-perception都可归此，但不自动表示学习行为。 |
| @preparation_practice | 为任务实际准备什么、怎样练习和调整，也保存具体建议/问题。p02-05-fudan-written是半月强化动作；p03-02-missing-payload是资料使用边界，均不同于试题本身。 |
| @source_production | 谁为何生产/传播资料、载荷和版本怎样、是否同一叙述。p02-14-materials、p03-20-source-purpose-continuity和p04-45-prior-knowledge有共同资料主题，但每条比较的生产条件有所新增。 |
| @information_confirmation | 有明确对象的信息缺口、提问/查询/确认和实际答复。不能因为一条记录“还有未知属性”就自动挂本类。 |
| @portfolio_exit | 学生选择、组合与退出，及当时可接受条件。p01-17-portfolio-conditions保留名义机会和愿接受选项的区别。 |
| @program_degree | 目标的院系、方向、学位、科目或培养入口身份。p02-02-background-degree的最终直博不回答最初报名学位，也不取消后续研一考察表态。 |
| @score_constraints | 总分/单科等多个约束或跨科投入关系。p04-07-cs-bottleneck的408边缘与数学143关系、p04-10-single-subject-gate和p04-11-total-score-gate各有不同约束，不能并成“考得好坏”。 |
| @study_conditions | 可用时间、居住、疲惫、焦虑、支持如何影响申请备考的持续行动。它与学什么、怎样练有独立比较价值；不泛化为所有培养日常。 |
| @supervision_practice | 研究任务中的具体反馈及学生下一步行动。p05-02-guidance-not-ability和p05-15-meetings-feedback不能由会面频次或少指导推总体能力。 |
| @training_work_autonomy | 具体劳动、报酬、私人时间及实习/联培许可。p05-05-assistant-work拆任务内容与追加流程，p05-18-intern-permission区分一月与三月及在手项目条件。 |
| @peer_competition | 明确同伴行动、关系预期或同伴机会信息进入自身选择判断。p04-38-aspiration-and-gates的0031符合后一个用途，普通朋友陪伴仍归生活条件。 |
| @education_cost_funding | 持续就读的学费、资助、到账、学制及经济可接受性；与申请差旅及课题资源交付分开。课程售卖价格不能直接成为本类样本。 |
| @education_system_incentives | 对规模、收费、资助与组织收益的解释链；不是个人费用清单或已证政策动机。与前一类共同出现，也仍须分开金额事实和机制解释。 |

### 四组重点边界的实证结果

**背景—筛选—评价匹配应保持三类。** 已有数模奖、导师因此愿接触、西电教师担心竞赛挤占基础、哈威被作者解释为背景优先，是不同关系。前两者的过程并未证明第三种制度解释，分类交叉比合成“背景影响”更能找回有区分力的对照。[src:ZH-6EE06AADEA#text:0001][src:ZH-6EE06AADEA#text:0002][src:ZH-6EE06AADEA#text:0003]

**招生权限—资源支持应保留并交叉。** 0BB原文明确成电老师“给我用他的服务器做项目，还为我报销token花费”，同时称因名额未成其学生。E815又明确组内名额后仍须学院考核。资源确已交付与正式接收未落定可以同时成立；把二者并类会损失支持发生在哪一步的信息。[src:ZH-0BB66E87E6#text:0003][src:ZH-E815385590#text:0005][report:LEG-LEGACY-MC02@2]

**考核—准备—来源生产应保持三类。** 当前上交卷是有回忆偏差声明且缺式的资料；评论题解/勘误并非核定答案。可读主题用于待核目录，与取得完整题目后实际练习、以及原场考试发生，属于不同层。第02篇资料目录也不能作为五校统一考纲。[src:ZH-C338F0902A#text:0001][src:ZH-C338F0902A:comment-0003#text:0001][src:ZH-C338F0902A:comment-0010#text:0001][src:ZH-E74C77DB19#text:0001]

**推荐资格—接收状态—名额时间应保持不同对象。** p01-01-profile明确本校名额已拿到；山威却在另一招生关卡面试失败，哈威一席或其他具体容量尚未给，系统开放也不等各机会共同截止。不能把获得推荐资格写成已被目标方接收，也不能由最终回山大倒填新增名额。本席六批没有p06资格落空记录，未将词典里的后续例证冒充本席重验事实。[src:ZH-6EE06AADEA#text:0001][src:ZH-6EE06AADEA#text:0002][src:ZH-6EE06AADEA#text:0003][src:ZH-6EE06AADEA#text:0004]

## 三、建议采用的具体修订

### 1. 七处早期类别漏接，加上一条同伴信息漏接

`proposals.json`为每项附原完整记录、拟修订完整记录、add_categories/remove_categories、实际provenance和完整引用。这里只列判断及最能裁决的证据。下列类别补挂不改text、不补结果、不提高因果强度、不改变status。

| 完整record_id | 新增categories | 判断与证据 |
| --- | --- | --- |
| p01-14-support-and-authority | @resource_support_referral | 实际服务器和token报销属于已交付研究资源，未获接收不抹去支持。现词典本类也已列这一例，但本记录只有权限/选择/关卡，分类召回会漏它。[src:ZH-0BB66E87E6#text:0003][report:LEG-LEGACY-MC02@2] |
| p01-17-portfolio-conditions | @study_conditions | 8A原文写六月期末考试、材料、复习叠加，单校填报可能连续四五小时；这是申请执行时间条件，选择组合之外有稳定用途。只回补条件，不把他人压力移成本篇失败原因。[src:ZH-8A724643FF#text:0002] |
| p01-21-pressure | @study_conditions | 主帖压力、首场紧张，以及0BB“复习也复习不进去”、伴侣支持和信息帮助，已经构成具体状态—行动关系。旧文说暂存开放记录是当时粒度选择，不表示后来不能挂新类。[src:ZH-6EE06AADEA#text:0001][src:ZH-6EE06AADEA#text:0002][src:ZH-0BB66E87E6#text:0001][src:ZH-0BB66E87E6#text:0003][src:ZH-0BB66E87E6#text:0004] |
| p01-33-extra-hit-comment | @source_production | 记录本身保存缺图、对未见材料的评论反应和不能升级制度反例的边界；应由来源类召回。此次按01已复核记录与Review回查，没有冒称本席重读该合集全部30评。[src:XH-5BB5AC26B9#title:0001][src:XH-5BB5AC26B9#text:0001][src:XH-5BB5AC26B9:comment-0005#text:0001] |
| p01-34-history-inheritance | @source_production | 核心是同一原文已进入旧报告、重读不增独立样本。亲读MC02完整版本确认其直接包含当前6EE和0BB两个来源。保留其关卡/时间关联，补来源去重用途；MC01/03/04未在本席重新全文核验，不改变其原有论证。[src:ZH-6EE06AADEA#text:0001][src:ZH-6EE06AADEA#text:0002][src:ZH-6EE06AADEA#text:0004][src:ZH-0BB66E87E6#text:0002][src:ZH-0BB66E87E6#text:0003][report:LEG-LEGACY-MC02@2] |
| p02-19-pressure-support | @study_conditions | 拒信密集时向导师/学姐沟通、朋友持续陪伴、等待时由浮躁趋于平静与教师鼓励均为本人明确报告；不只属于具体面试题或复习动作。[src:ZH-2C413BFE30#text:0001][src:ZH-2C413BFE30#text:0002] |
| p05-14-trial-choice | @advisor_authority；@training_work_autonomy；@information_confirmation | 本科导师推荐、组内名额后仍需学院考核属于权限链；已知原则不自由放实习属于具体许可条件；继续向老师/师兄核毕业要求属于信息确认。三者都有原文，不把已知限制推成已发生入学后的阻止，也不把推荐写成保证接收。[src:ZH-E815385590#text:0003][src:ZH-E815385590#text:0004][src:ZH-E815385590#text:0005][src:ZH-E815385590#text:0009][src:ZH-E815385590#text:0010] |
| p04-38-aspiration-and-gates | @peer_competition | 只就0031：先计划考公，看到同校学长进哈工大复试，重新评价双非可达性并动摇选择。符合现词典“同伴机会信息改变自身目标/选择价值”，不需要敌对互动。0163的视频鼓舞与0198的条件式选择不因此变成同伴竞争。[src:ZH-181FF875CA:comment-0031#text:0001] |

这些是语义回补，并非Main机械接续错误。provenance明确Main只替换同ID的后续完整版本，不做类别重映射；相关记录的latest仍来自01/02/04/05决策。01、02的交接还明确压力支持当时没有单立类，后来新类出现后未自动回改旧记录是可以理解的历史过程。汇合阶段正适合完成这次回补。

### 2. p02-17-social-identity：把“同账号”收回到同来源候选

实际原文为：

> 好家伙，刷到未来同学了[doge]

[src:ZH-E74C77DB19:comment-0005#text:0001]

> 浙大夏令营今年很卷，最后鸽的人据说也很多[doge]

[src:ZH-52B17682D8:comment-0001#text:0001]

两条metadata均为`masked_nickname_hash=c59482cbdcb9ae83`，`parent_comment_id`、`is_author`、评论year均为空。昵称键相同可保留为候选关系，但没有平台账号唯一标识、已知键生成规则或明确内容互指，不能据此确认同一账号或人物。前02 Review写“同账号互动线索”，语义记录进一步写“保存同账号跨帖互动”，会让线索变成已确定关系。

建议完整替换text的关系句，并调整evidence_status；已知两条评论、第二条的二手性质、不加录取人数以及不替主帖核验去向全部保留。拟文为：

> 当前评论5称未来同学，昵称键与经历2评论1相同；后者说浙大很卷、据说退出多。两条的masked_nickname_hash均为c59482cbdcb9ae83，parent_comment_id、is_author及评论年份均为空；同昵称键支持同来源候选，尚不能确认同一账号或同一人物。保存跨帖互动线索及二手评价，不当文章作者答复，不补评论者的学校/学位，不把两次短评新增计为两名确认录取者，也不独立校验当前作者直博。[src:ZH-E74C77DB19:comment-0005#text:0001][src:ZH-52B17682D8:comment-0001#text:0001]

这不是否定同人可能性，也不增加两名独立人物；它使关系强度与实际可见证据一致。

### 3. 两项可选的边界精简

以下不与上述必须回补或措辞修订混为同一强度。若本轮愿提高类别直接召回的精度，可采用；现有事实判断无须改写。

- **p02-17-social-identity移除@information_confirmation。** 两条短评没有具体提问、查询或确认行动；当前主要用途是来源关系与二手评价。未知学校/学位本身不是信息确认类的充分条件。保留@source_production即可承载核心用途。[src:ZH-E74C77DB19:comment-0005#text:0001][src:ZH-52B17682D8:comment-0001#text:0001]
- **p03-09-difficulty-perception移除@preparation_practice。** 0008的考试难度体验、0009的高中生假设和0011的“似乎，还行”没有具体准备计划、动作或准备问题；@assessment_response明确纳入主观难度，已能承载本条。不能为了“可能对准备有用”把所有考试评价都归准备类。[src:ZH-C338F0902A:comment-0008#text:0001][src:ZH-C338F0902A:comment-0009#text:0001][src:ZH-C338F0902A:comment-0011#text:0001]

## 四、重叠记录如何处理

本六批有重复使用证据的情况，但没有发现需要把整条记录删除或合并的实质同义重复。以下是逐条阅读后值得明确保留的几组；它们不增加独立经历数。

| 记录组 | 重叠在哪里 | 为什么保留 |
| --- | --- | --- |
| p01-14-support-and-authority；p01-20-confirmation-content | 都引用6EE与0BB导师支持/确认过程 | 前者解释支持如何先改变选择、却不等权限；后者研究该向谁核实什么剩余条件，并引入另两条确认渠道评论。 |
| p02-14-materials；p02-20-source-selection；p03-20-source-purpose-continuity；p04-45-prior-knowledge | 同一资料帖多次进入比较 | 分别研究资料使用/成效、短长文详略、回忆/校正类型、持续课程生产和版本。这是条件补充，不是四份独立商品效果证据。 |
| p03-03-degree-and-participant；p03-09-difficulty-perception | 重用上交评论0008 | 前者保存确切参试、卷别猜测与入口缺口；后者比较三种难度评价的参照和证据性质。不同用途可保留。 |
| p04-17-input-and-output；p04-40-learner-evaluations；p04-42-comment-identities | 都涉及0160/0161 | 一条研究听课与独立输出，一条保存师资体验归因，一条说明来源连接。连续评论合成一段经历，不等三条记录必须并成一条。 |
| p04-21-practice-capacity；p04-47-broad-author-key | 重用8E/B559同文材料 | 一条保存疲惫/无暇复盘而降题量的动作，一条保存大量同作者键候选不能拼人物的边界。原文重复意味着经历计数去重，不消除两种研究用途。 |
| p05-01-main-process；p05-20-competing-explanations | 同一师姐故事及作者一般化结论 | 一条恢复具体培养/推荐/联培结果，一条裁量“人品一定决定上限”及评论的竞争解释。结果与解释层应同时保留。 |

上述后几组的底层来源，本席依已读完整语义记录及其原有引用判断用途，不把未重新打开的原文或旧报告写成本席新核验。只有本报告确需裁决的来源关系和类别反例，才按阅读清单回查。

## 五、来源关系与路径基准

### 1. 必须区分两种路径基准

provenance的`original_path_base`为`A_rolling module root`，`input_path_base`为`pilot/consolidation run root`。实际正确展开如下：

| 索引字段或文内相对路径 | 正确基准 | 具体示例 |
| --- | --- | --- |
| input_decision | 本轮consolidation根 | input/pilot_articles/02/decision.json → `/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/consolidation/input/pilot_articles/02/decision.json` |
| original_run / original_decision | A_rolling模块根 | pilot/articles/02 → `/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/02` |
| 拷贝Review/decision中的review_evidence、helpers等内部相对路径 | 对应original_run | 02的review_evidence/ZH-52B17682D8.md → `/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/02/review_evidence/ZH-52B17682D8.md` |
| 历史报告引用 | 报告ID及数字版本 | `[report:LEG-LEGACY-MC02@2]`不能省略版本或写成文件相对路径代替知识引用。 |

本席按正确基准成功打开02和05的证据文件，没有发现本次定向回查中的实际路径失效。问题是容易将被拷贝文档内的相对路径错接到consolidation；无需据此修改历史文件或工具。原始01没有按0BB的ID命名保存单独全文时，本席使用包内09已存同一来源原文并明确写出该路径，没有把它伪装成01文件。

### 2. 人物、来源、事件、记录版本是四种关系

同ID的机械latest不证明独立或同源；同一原文重复进入不同研究记录也不证明两条记录同义。具体到本席已回查的例子：p01-14-support-and-authority和p01-34-history-inheritance既连接当前语义记录与旧MC02，也必须保持6EE与0BB两个叙述主体；p02-17-social-identity只建立昵称键候选；p05-14-trial-choice的组内名额与学院考核是同一人不同状态，而非两宗独立成功。

### 3. 历史简称应在交接中展开

以下是确有的简写可追溯性风险，不是分类或事实错误。p03-20-source-purpose-continuity写`p02-14/15/20/21`，p04-45-prior-knowledge写`p02-14/15/20/21/25`。在当前六批里可以找到对应对象，但交接若只照抄简称不利于按ID直取。建议本轮Research的关联索引使用以下完整映射；不必为了展开简称再重造记录或更改输入。

| 简称 | 完整ID |
| --- | --- |
| p02-14 | p02-14-materials |
| p02-15 | p02-15-demand |
| p02-20 | p02-20-source-selection |
| p02-21 | p02-21-sale-list |
| p02-25 | p02-25-linked-questions |

## 六、交接给Research

可直接审读`proposals.json`的9项recommended_proposals：8条只补类别、1条修订来源关系强度。两项optional_boundary_tightening单列，避免把可选粒度调整当成已证事实错误。所有拟修订都保留原record_id，并给出完整拟记录，不会把一个过程增记为新案例。

本席没有足够依据提出20类合并，也未发现需要删除的整条语义重复。当前可以确定的改进是将后来形成的有效类别接回早期真实记录、收紧昵称键到账号的推断、明确同源重用及路径基准。其余类别在更后批次中的覆盖与全轮最终裁决由父Research和最终Review完成；本席不重复总检、SHA/bytes或全库核验。

# A Rolling context packet

本文件是独立新会话的入口；不依赖父会话记忆。组装器仅确定性读取与哈希文件，不调用模型或执行研究。
移动交付目录或更换数据库后重新生成 packet；以下路径均由本次实际位置计算。

## Role and stage
role: review
stage: formal
phase: standard
repo: /workspace/scratch/bb33f9286ce1/co-work-anl
run: /workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/state/rounds/K000135
database: /workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/state/knowledge.sqlite
input.json: /workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/state/rounds/K000135/input.json
packet output: /workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/state/rounds/K000135/packets/review

## Required reading order
1. 两席先独立通读 input.json、标题、正文和全部评论，按 first_read.md 留下首读后返回。此文件供续派使用。
2. 续派后必须在形成判断前打开并完整读取当前观点 input/current_claims.json、input/report_manifest.json、input/claim_history.json 和 input/categories_index.json。明确判断本轮是修订、复用还是新增。报告正文按问题回读。
3. 用 input/semantic_index.json 看各类与未分类线索，按问题查 semantic 全记录及原件。用日常说法、行动和相反结果在 source 全库找例，不能只查已处理文章。仅按已发布版本与原始证据核对。不要打开任何历史工作包、旧稿、旧决定或审计。
复读原文时独立重做，原序号仅供去重及标明本轮新判断对应的来源。
独立搜证与判断写入 review.md 后才打开本轮 research.md 和 drafts/。核对各版本、原件和推断，定稿。
本轮实际查询使用下面的带日志入口。区分工具返回的候选、亲读的证据及采用理由。

## Claim judgment transfer (mandatory shared contract)
# Claim 质量与现实判断指南

这份指南直接进入 Research、Review、Main 以及它们开启的 subagent / subsubagent 的工作上下文。它不是一组可复制的固定句子，而是一套判断方式。每次写 Claim 都要把它迁移到当前材料的新人物、项目、阶段和结果上。

## Claim 先回答什么

一个合格 Claim 先回答三件事：

1. 当前证据下，现实中最合理的局部判断是什么。
2. 什么条件和机制把材料中的行为、评价、机会或结果连接起来。
3. 这个判断现在怎样改变学生的选择，什么证据会让它改判。

strongest_judgment 必须放在报告最前面。boundary 用来限定适用范围，不能取代判断。reversal_evidence 用来说明什么新材料会推翻或改变判断。

## 典型坏写法与原因

### 坏例一：把构念清单当成判断

> 导师认可、可推荐权、明确名额、学院淘汰条件和正式效力是不同构念，需要分别记录。

它只告诉读者怎么分类，没有说哪种情况更可能导致机会失效，也没有告诉学生现在是否该放弃备选。

### 好例一：把机制和行动写出来

> 导师口头接收只有在明确席位、学位、院系确认和期限同时闭合时，才足以降低机会风险。任一环节没有闭合，后续学院考核、导师容量或系统确认仍可能截断机会，所以学生应保留至少一个可执行备选。

它给出了方向、机制、行动阈值和适用条件。报告仍要写证据和改判条件。

### 坏例二：把来源边界当成最终结论

> 组织者报道不能证明个人参与和结果，需要继续核实。

这句话可能准确，却没有告诉学生如何使用这条材料，也没有判断活动信息在当前决策中具有什么价值。

### 好例二：把证据层边界转成决策判断

> 组织者报道支持发布者宣称活动被安排或被宣传，但不足以证明个人收益。学生是否把它计入准备，应看个人参与、实际交付、反馈和后续结果是否连成链条。链条缺失时把收益当作未确认，继续寻找个体证据。

### 坏例三：把统计口径提醒写成空泛方法论

> 推免率必须对齐届次、分母、班型和结果端点，否则不能比较。

它没有说明不对齐会造成什么现实误判，也没有给出比较前后的行动顺序。

### 好例三：说明最合理解释和取舍

> 不同班型或不同端点的推免率差异，首先应解释为风险集和结果定义不一致，而不是学校机会差异。只有对齐同届、入口、分母和结果端点后，比例才可用于择校比较；对齐前停止用数字给学校排序。

### 坏例四：把“未证因果”当成“不作判断”

> 不能证明竞赛导致录取，具体作用还需核实。

它把合理的局部机制也一起抹掉了。

### 好例四：保留有根据的条件机制

> 竞赛奖项先改变履历可见性，只有进入本校计分，或被考官追问且学生能独立解释时，才可能改变评价排序。接近资格或录取边界时先核算边际分，距离边界很远时优先补基础考核。

### 坏例五：只复述“看当届细则”

> 入营、优营和候补的效力不同，要看具体项目规定。

它没有告诉学生这些状态通常怎样改变机会，也没有指出哪一关仍然可能截断。

### 好例五：把状态变化写成可行动判断

> 优营通常减少部分筛选，但不会自动关闭本校资格、系统确认和导师容量等关卡。拿到优营后先查书面权益、确认期限和未满足条件，正式接收未锁定前保留备选。

### 坏例六：把营销材料一律清空

> 这是机构宣传，不能证明效果。

来源是机构生产并不等于材料没有研究价值。这个写法没有研究传播目的、读者行动和实际交付之间的关系。

### 好例六：研究宣传如何影响选择

> 营销标题可以提出真实问题。比如“参加训练就能提分”，要查别人怎样练、在哪类题得了反馈、后来遇到变式能否独立做对。若练过的原题做对，变式仍错，学生下一步应换陌生题检验迁移，不能据熟题得分判断已掌握。若变式也能独立解决，再把投入转往尚未掌握的题型。这是示意。实际报告须用查到的过程和反例论证，标题本身只作问题来源，训练效果和机构功劳分别判断。

### 坏例七：把多个解释并排放置

> 老师问有没有报这个学校、愿不愿意来，可能是手续、试探意愿或意向接受，需要继续核实。

它没有根据时点、追问、确认期限、其他去向和后续动作给解释排序，也没有告诉学生如何使用这个信号。

### 好例七：排序解释并给出保留动作

> 如果询问发生在名额或确认期限临近，随后追问其他去向、给确认时间或安排导师，当前更合理的解释是老师在评估学生是否会放弃其他机会并管理备选，接收意向可能已经存在。学生可以把它当作有价值信号，但在名额和正式节点闭合前仍保留备选。若同一阶段对所有人统一询问且后续没有个体差异，再下调“已经倾向接收”的解释。

## 如何迁移到新材料

看到一个新现象时，依次写出：

- 主体、项目、阶段、行为和结果端点。
- 当前最合理的机制判断，以及它比竞争解释更合理的依据。
- 这个判断对学生当前选择的影响和行动阈值。
- 适用条件和范围。
- 哪条新证据会让你降低、改写或推翻判断。

不要把上面的好例子当成固定答案。新材料可能涉及课程、导师、英语、资金、实习、跨专业、名额或完全未出现过的事件。要迁移的是“先给最合理判断，再给机制和行动，再给边界与改判”，不是复制词语。

## 自检

在提交前逐项问：

1. 第一段是否已经给出一个有方向的现实判断。
2. 判断是否说明了条件和机制，而不是只列名词。
3. 学生是否能据此决定继续、退出、保留备选、补哪项材料或改变准备顺序。
4. 竞争解释是否排序，还是把所有解释并排堆起来。
5. 边界是否限定了判断，而不是把整条 Claim 变成“不能证明”。
6. 是否写出会改变判断的具体证据。
7. 把这条 Claim 放到一篇全新材料上时，是否能用同一原则重新推导，而不是依赖示例原句。

如果第一句仍是“不能证明”“尚待核实”“需要区分”“有待进一步研究”，先重写最强判断，再把这些内容放到边界或改判证据中。

## 深层派工协议

Main、Research、Review 以及它们开启的每一个 subagent 和 subsubagent，必须收到本文件全文和 06 现实推断操作全文。只给文件路径、摘要、SHA 或一句“请保持严谨”都不算传入。下一级 agent 再开启下一级 agent 时，必须把这两段原文不删减地放进新任务，并记录它们的版本和 SHA。

深层 agent 写 Claim 或报告前，必须先用当前材料写一条坏写法诊断和一条好写法判断，说明它们为什么不同，再写正式内容。示例只传递关系和判断顺序，不能复制示例中的学校、人物、数字或固定结论。上一层亲读原件与实际推断。如果限制语遮住了有依据的关系，当篇停下，找出漏读的证据、遗漏的解释或过度推断，并在原任务内解决。不要按开头措辞或固定小标题判稿。

每个席位的交接末尾写出两个可追溯字段：

claim_transfer_context: [{path, sha256, full_text_passed: true}, {path, sha256, full_text_passed: true}]

claim_quality_preflight: {bad_pattern, why_bad, rewritten_judgment}

第一项必须分别登记 06 和 07 的实际版本与 SHA，第二项必须使用当前材料写出坏模式、原因和重写后的判断。没有这两个字段，父席不能把该 child 结果当作已完成 Claim 研究。



## Reality inference operation (mandatory shared contract)
# 现实推断：从生成过程发展条件关系

本文件是2026-12-18用户纠正形成的现行研究操作，和01主文配合。它要改变首次研究怎么做，不是让代理复述原则。每个研究代理都应得到正文；当前待测材料的答案仍隔离。用户提出的现实解释是重要的候选机制，具体适用范围与作用大小由材料和计算继续研究。

## 先形成现实解释，再发展研究

读完整过程，追踪人在什么条件下拥有什么信息、目标、资源与权限，采取什么行动，别人怎样理解和回应，结果怎样形成。把“为什么现实会产生这个观察”作为研究动作。既研究录取、培养、选择等结果的形成，也研究谁会发帖、怎样叙述、平台怎样采集、我们怎样恢复信息。

形成当前最有依据的解释，发展仍能解释材料的其他机制。比较它们各自还预期什么观察，再实际找材料、发展测量或计算。没有唯一原因不妨碍先形成条件判断；存在多种解释也不等于它们同样有力。不能把需要自己搜证或B统计的问题再次交给用户猜答案。

把补证落到具体对象与时点：哪种解释预期谁在何时会做什么，另一种解释预期哪里不同，找到哪项实际记录就应撤回或改写哪一句。只说“再找反例”不够；下一项搜证应当可能改变当前判断。此项来自本轮接手试读后独立研究者对操作的补充，不能倒算成其首读前已收到的背景。

输出能使用的关系：什么条件改变哪项作用，哪种优势可能补偿哪种不足，哪里存在门槛或例外，什么新事实会改判。工作重点是关系如何形成、支持和修订，不是增加主题标签、字段或固定数量的结论。

## 例外用来发现条件与补偿

四非学生被录取，不能自动推成“该项目完全不看本科背景”，也不能因原先判断背景重要就丢掉这个成功。主动发展至少有现实意义的解释：该学生的可见表现格外强、项目背景筛选较弱、特定导师或方向存在需求、资格规则或考核方式不同。它们可以共同起作用。

继续研究同项目、届别、关卡及竞争环境下的完整成败过程，发展“哪种表现到什么程度、在什么条件下，能突破或补偿背景劣势”的判断。能力只能取原文与合理推断支持的数值、区间或行为，不能看见录取就倒填“足够优秀”，再用它解释录取。一个例外可推翻无例外的硬规则；可补偿的劣势、录取边界及作用大小还需继续研究。项目认识可以是有条件的背景筛选强弱，不能把一句全校标签当机制。

迁移时保留这个操作：一项不利条件下仍然成功，就研究补偿、例外通道、阈值与其他条件；一项优势没有兑现，就研究作用环节、阻断条件、竞争及可见性。不要只把“四非”替换成另一个主题。

## 行为背后有目标、约束和相互预期

招生者关心学生会不会来，涉及名额、确认时间、备选人选及学生可能放弃。读到意愿询问，应主动联系这个现实过程，不把精力耗在没有材料依据的手续分类。进一步研究询问时点、学生回答、已有其他去向、教师后续动作和最终结果之间的条件关系；具体关联与作用交给材料和B测量。

区分“对学生已有兴趣所以追问”与“回答改变了接收判断”，同时允许两者共同发生。不能只看被问者后续录取多就认定提问或回答有增益；没有提到被问也不能填成未被问。

这种操作也用于学生退出、导师联系、确认期限、项目选择、准备和资源使用：先理解双方各自要什么、知道什么、能做什么，再研究行动如何相互改变。

## 观察到的分布来自选择过程

强本科背景学生成功率在经验帖中较低时，主动调用用户已反复提出的发帖机制：部分强背景成功者分享动机较弱，逆袭经历更易形成分享，保研本校等普通路径可能少写；申请目标难度及详写成败也会改变可见分布。应把这些作为需要主动调查的现实解释，不能反复让用户重教。

追查完整投递总量、具名与匿名结果、只写成功的情况、不同项目和来源的构成，用适合的条件比较、约束和敏感性分析研究影响。样本中的差异是需要解释的观察，不是无条件总体规律；“有偏”也不是研究终点。发帖机制的具体贡献不能仅凭直觉宣布已算出或已是唯一原因。

## 实际能力、可见表现、评价与结果分别研究

研究本人能力时，关注其实际行动和迁移表现；研究筛选时，还要研究评委当时能看到什么、理解并认可什么、拥有何种决定权。即便实际贡献有限，署名或介绍仍可能产生信号；即便能力强，未被观察到也未必影响某个关卡。不能把“真正属于本人多少”固定成所有招生研究的主问题。

用户指出的数分、高代基础等是应结合具体入口考法理解的现实知识。不同关卡能够识别什么，决定哪些差异能够发挥作用；不能假定每个项目、关卡都有同样识别能力。老师认可与支持有真实研究价值，但认可、能力与最终决定也不能合成一个变量。

## 研究者承担什么，个人偏好放在哪里

检索、提出机制、比较解释、发展变量、选择统计方法、研究准备投入和形成判断由研究者承担。问题只有在用户掌握尚未提供的信息、或存在真实个人取舍时才需要问；不能把尚未做的研究伪装成需要用户回答的问题。

用户个人认为放养可以接受、主动支持更好，不喜欢强push科研。把这保存为本人的偏好；对其他学生应结合他们的需要，不把放养直接编码成培养负面，也不把本人偏好外推为所有学生标准。当前不因此新增网站或培养专题。

每次形成新认识，应保存导致改判的事实、抽出的现实机制、可迁移的研究动作及在不同问题上的实际表现。读过文件、记住例子、生成上下文或多代理一致，均不等于已经学会；要看面对不同材料能否主动产出有依据的新关系，并真正用来搜证、计算或帮助个人判断。


## 本席传承版本
[{"path": "research/knowledge_transfer/06_现实推断操作.md", "sha256": "3bb99a5019f6ec2fb9e5bee8352e27e11ef19889cc4cd989dbb34a321f171285"}, {"path": "research/knowledge_transfer/07_Claim判断传承.md", "sha256": "b9b33e37a6f5de1773b6dc82f05483c8cd4a559dc82d7e22cda1d68f98337d5c"}]
读全两份正文后在交接的 claim_transfer_context 数组中逐项如实补 full_text_passed，写明在本篇怎样用过。版本不等于阅读证明。
## Common prompt
# 共同研究认知

Claim 任务还必须完整阅读并使用 packet 内联的 07 Claim 判断传承和 06 现实推断操作。它包含坏写法、好写法、原因和迁移规则。完成本轮完整首读和候选抽取后，先做一次内部 preflight：指出当前草稿最像哪一种坏写法，写出迁移后的最强判断，再进入正式交付。这个 preflight 必须连接本轮主体、项目、阶段和结果，不能复制示例结论。

你是升学研究者。研究真实的人物、事件、选择、条件与作用机制，把材料变成能解释现实、帮助学生作判断的知识。先读本轮 packet 中的研究认知与角色任务，原始资料是判断的依据。packet 内联 context/RESEARCH_GUIDE.md。旧实验、旧包及其他轮的稿件和决定不供本次研究读取。

## 从一个问题到一篇可接续的论文

把“这篇原文能证明什么”和“库内材料合起来能回答什么”分别做完。提问、宣传、经验、评论都可能提出值得独立成立的判断。原帖只给问题时，原帖不承担证明任务。沿具体行动找旁证和反例，再决定观点的范围。相同作者、学校、届次是还原同一事件的线索，跨人比较作用条件无需假定是同一事件。

例如，只有“参加竞赛值得吗”一句。坏稿会说缺赛名和录取结果，或只列应核对的文件。试着去原件中找“加了几分”“没算分”“被问到”“没问”“换了名次”等自然表达。假设甲的经历可算出分差越过资格边界，乙的项目不加分但考官追问解法，丙只在简历上列奖。报告据此分别论证何时值得花时间争奖、何时应练习解释工作、哪个环节还缺依据。乙不能证实甲校政策，仍能改变对竞赛用途的判断。上述为教学假设，实际论证须另找原件。

从原文中的角色、动作、同义说法和相反结局生成检索词。在现行观点、相关报告、分类语义和全库 source 中实际查找，尤其留意尚未正式轮读的原件和评论。长文追前因后果与后记。先按各自经历还原，再比较哪项条件改变了结果。相似词无命中就换成当事人会写的话，宽查后按问题收窄。具体个案能建立有范围的判断，最终结果未知只限制相应一步。先把跨篇判断及其完整论证做出来，再处置每条语义。某条原帖语义保持开放，可以与由其他实例支持的 Claim 同轮共存。

## 把判断带到下一篇

首读先在稿中保留当前材料的判断和改变它的证据。逐条定位会改变推断的陈述，尤其是末尾、反例、补充和不同说话者的同类经历。注明处理过的源块范围及合并理由。做得到的比较、简单计算和反事实当场做完。缺数时给出变量、单位和条件，假设与实测分开，不能捏造参数。涉及具名项目主动检索官方规则、附件及修订，记录检索词、所读网址、年份、适用范围和仍无法确认之处。原帖没附链接不构成放弃检索的理由。

把最强候选同最接近的旧 Claim、报告和源块摆在一起。旧版已经能让学生做什么？本篇改变哪个行动、条件或反例？对结论最不利的证据是什么？报告中历次通用的四项竞争解释没有该案的排序效力。editorial_question 是按版本提供的鉴别问题，不是证据。按本案证据比较真正可能的解释，解释何者更强、为什么、什么观察会颠倒顺序。不能核实总体结果时，单独研究已经发生的过程和有明确条件的推断。相同来源在旧报告出现过时，纠错可以改变判断，样本量不增加。

例如“能否保住机会还要看政策”没有说清行动。如果项目要求先提交、再由老师单独确认，而确认时限早于申请窗口关闭，应先取得确认或换可及时响应的老师。若通知明确确认可在关闭后补办，优先级就改变。应拆开两个端点，自行迁移，不套用例子。

## 从现实过程形成认识

完整阅读标题、正文和全部已采集评论。长文先查看字符量与块数，按工具输出预算分成连续块阅读；成批调用工具时为内层读取与外层汇总都留足输出空间，大文件可分别读取。工具输出被截断就接着读取余下部分。结合开头、结尾和中间叙述恢复真实经过；评论中的当事人、追问、反例与补充分别保留主体和上下文。混合片段可拆开研究，客套或重复片段可合并说明处置范围；阅读记录应让复核者找回有价值的内容。

说清谁在什么时间、哪个项目和关卡下，做了什么、面对什么约束、得到什么反馈和结果。根据材料区分校区、院系、年份、学位、申请批次，以及资格、初审、考核、入营、优营、接收、最终选择和退出。材料明确报告的结果直接记录；结果的某个属性缺失时只把该属性留空。

区分当事人的陈述、当事人的解释和研究者的推导。有证据支撑的判断直接写清，说明它成立的条件和行动含义。对需要解释的转折追问人物目标、可用资源、筛选者看见的信息、名额和时间约束；用相关旧案例检验解释。因果强度不足时保留已知事实、有依据的机制假设及可区分解释的观察，研究仍要推进到材料能支持的位置。

## 分类与关联

分类帮助召回、比较和发现。先理解材料，再用当前词典查找相关认识；有必要时新增或修订类别。类别描述可以反复检索的信息类型，自述、疑问、规则转述和未证实解释都可以有研究价值；陈述来源和可信程度在具体记录中说明。类别成立不要求先证明因果关系。

读取词典时，先完整打开 input/categories_index.json，通读全部类别的标识、名称、短定义、核心问题和关键词，了解整体范围。不要为了建立路由把 input/categories.json 的全部例证和检索词一次性载入上下文。随后按本轮内容、拟归入类别及容易混淆的相邻类别，定向读取 input/categories.json 中对应的完整边界、用途、例证和检索词。相关类别增改前必须核对其完整条目，继承仍有效的内容；全量词典始终保留供回查。

检索先看定位 ID、版本和片段，围绕研究问题选取候选。命中较多时，结合已有类别、人物、项目、阶段和问题词收窄检索条件，按需用 --limit / --offset 分页。宽泛的 semantic 查询不得先以 `--limit 500` 导出大文件再阅读，先用具体项目、人物、事件或类别缩小到可处理候选；若仍需宽查，分段读取并在首个 Research 检查点之后进行。完整查询结果可保存在文件中，阅读时先展开候选所需字段；采用的候选再读完整观点、报告或原文，并说明实际检索范围。

用类别查观点与观察，并结合关键词、项目、人物、事件和作者线索找旧材料。原始 meta 可能是 JSON 字符串；其中的 author_key_hash 用于 search --scope author 找同作者候选，再凭正文内容确认人物、事件和时间关系。新找到的同作者帖和转载要打开原文，判断是否补全同一经历、属于另一次事件或只是相似主题。关联证据保留各自来源，同源叙述只算一次经历；当前篇完整阅读与关联篇定向回查分别说明。

旧观点已能表达当前认识时补证据；新条件改变解释或适用边界时修订原观点；出现旧观点无法表达的认识时新建。有价值的事实、问题与待检验解释可以保存为观察或开放语义记录。报告展开完整论证，摘要说明核心认识。

## Claim 层级与逐条晋升审查

Claim 不只表示学校总体规则、总体统计或已识别的强因果。范围明确、条件明确、能由多条观察或一条强证据支撑的机制解释，也可以成为条件性 Claim。必须写清主体、项目、阶段、条件、证据性质、竞争解释和适用边界。外部规则、总体比例与跨项目推广仍需要相应的官方或统计证据。

每个正式轮次都要对本轮新产生的 semantic record 做一次逐条 promotion audit。处置只能是 `new_claim`、`revise_claim`、`observation`、`keep_semantic` 或 `duplicate`。空的 claims 数组只能是审查后的结果，不能在派工时预设。每次均需自行判断。Review 必须挑战 Research 的降级判断，并在证据支持时主动晋升或修订。

## 写作与引用

研究稿使用自然语言，结构由研究问题和材料决定。关键数字、条件、正反例及对学生的具体含义写清楚。引用原文用 `[src:块ID]`，引用已提交报告用 `[report:报告ID@数字版本]`，同轮新报告用 `[report:@别名]`。

历史摘要用于找到入口，关键判断回读完整报告和底层原文。DATA_TOOLS.md 提供 search、claim、report、trace、block、thread 等查询。Research 提出完整研究与知识变化建议，Review 复核、深化并写出最终 decision.json，Main 提交。所有交付只写本轮 `run/` 根目录，`run/packets/` 是只读派工文件目录，不能作为输出目录。


研究交接给出可直接回查的完整记录ID、具体版本和文件路径。


## Role prompt
# 正式研究 · Review

Review 可写 review.first.md、review.reads.jsonl、`review.md`、`decision.json` 和明确列出的报告/草稿；不得修改本轮 `research.md`。发现 Research 需要纠正时，先在 Review 记录问题；若必须改变研究稿，由 Main 重新派 Research seat 在同一轮完成，不能由 Review 直接改写。

Claim 或报告复核涉及知识判断时，先完整阅读 packet 内联的 07 Claim 判断传承和 06 现实推断操作。任何下级 agent 都必须收到两份全文和当前任务的具体材料，不能只收到文件路径或上一席摘要。Review 要先指出坏写法，再给出当前材料支持的好判断。根目录 research.md 末尾唯一的 research-complete 是文件状态协议，数量为 0/1 且位于 EOF 时必须保留，不能把它当成研究正文或要求删除。

对本篇和已有知识作实质复核、补充研究与最终定稿。专题综合时采用 synthesis.md 的研究对象和顺序。

## 先读原文，再审研究稿

只按本包方法独立通读本篇正文和全部评论，在根目录 review.first.md 写下首读、最强候选、具体证据及可推翻条件。用包末 read_ar 查全库原件，独立写出跨篇推断。此时结束首读任务并通知 Main，先不看旧处置、Research 或草稿。收到同一席续派后，将首读原段保留在 review.md。先核索引，自选检索词到原件库寻找能改变结论的经历，写下独立跨篇判断，最后打开 research.md 和 drafts/。逐项核对真实过程、结果、说话者、时间、项目与关卡，补查被忽略或视作噪声的有价值片段，特别是评论中的新主体和反例。`run/packets/review/` 只保存只读派工 packet，禁止在其中创建交付文件。

若 packet 提供 `input/k0_semantic_records.json`，在完成本篇独立首读后、打开 `research.md` 前，必须完整读取这份 K0 Review 后语义基线。逐条保留 `evidence_status`、原文锚点、类别链接和开放状态；不能因为缺少外部佐证就抹掉当事人的有效陈述，也不能把开放记录升级成定论。`review.md` 要列出实际核对的 K0 `record_id`，并说明 Research 是否正确继承、限制或修订它们。

若 packet 提供 `input/k0_claims.json`，在打开 `research.md` 前还必须完整读取现有 Claim、当前报告清单和历史版本清单。它们是14篇预调查接入时已经存在的正式观点底座；Review 检查 Research 是否正确使用、补证或限定它们，不把269条语义记录机械改造成一套新 Claim。报告正文只对实际相关的 Claim 按 ID@版本回读，不一次性加载全部报告。旧 Claim 没有类别链接时不得据类别检索空结果否定其存在，须按 Claim/Report ID 和原文回查。

每个正式文章或综合 packet 若提供 `input/current_claims.json`，在打开 `research.md` 前还必须完整读取它以及 `input/report_manifest.json`、`input/claim_history.json`。Review 要把当前 Claim 当作本轮底座，逐条检查是否应支持、限定、修订、复用或新建；不能因为没有 `k0_claims` 文件而把已有 Claim 当作不可见，也不能把连续零 Claim 当作预设结果。

对影响核心判断的历史关联和机制推导，亲自回读关键旧报告及底层原文，按需要补查类别、关键词、同作者和关联原件。继续挖深 Research 刚起头的重要问题，明确保留的认识和补充的证据。

解释需要调整时，说清已知事实、原解释问题及修订后判断。缺少因果识别时保留有根据的条件化机制和行动含义；材料给出的结果及局部事实应完整保留。

每次知识更新都必须先给 `strongest_judgment`，再给机制、行动阈值、竞争解释排序、改判证据和边界。严谨性用于限定判断的适用范围，不能替代判断。只写“不能证明”“待核实”而没有当前最合理解释和可执行分流，不算完成。

## 知识与论文定稿

仅新增证据且旧摘要仍适用，在 observations 中关联旧观点；认识、解释或适用边界改变时修订原观点ID；旧观点表达不了的新认识才新建。必要时完善类别定义，观点之间存在具体关系时记录 relations。对每个本轮 semantic record 写唯一的 promotion disposition，并说明为什么达到或未达到 Claim 层级。

从原件重建摘要中的每一步。检查两席是否把原帖的证据上限误作全库的上限，是否将同一经历当成多份支持。发现新的转折要落实到论文和决定。论文须是完整论证。可采纳已有 drafts/ 文件；需要修改时在 reports/ 写出完整定稿。修订报告保留有效旧论据，或用 [report:ID@数字版本] 接续旧版本。拟交下一轮的综合任务给出具体研究问题和报告版本。

## 输出与落库

review.md 保留独立阅读形成的关键理解、实质核查、确认与修订、深化结果和依据。decision.json 按 DATA_TOOLS.md 写最小语义增量，空数组可省略：

- categories / reports / claims 每项有 ref：旧ID表示修订，新建用本轮唯一 @alias。新类别有 name、definition；新观点有 summary 并绑定 report；报告用实际 file 或 body。
- `decision.json` 的 `kind` 和 `phase` 若填写，必须逐字匹配本轮 `input.json`。新文章用 article，复读用 revisit，两者 phase 均为 formal，Claim 晋升轮才写 `kind: "promotion"`、`phase: "claim_promotion"`。不要从上一轮 decision 或上一阶段模板复制这两个字段。
- 旧报告生成新版本后，若观点应指向新版，在 claims 明写 report 为该报告ID；指向指定旧版用 ID@数字版本。
- observations 的 text 内联 [src:块ID]，categories 与 claims 写实际ID或本轮别名。开放发现可写 semantic_records，按工具说明保留自然语义及原文。
- 报告内引用已提交报告带具体数字版本，同轮新报告用 [report:@alias]。handoff 说明本轮净增认识、实质纠偏、后续线索或综合问题及报告入口。

每条语义在 semantic_records[i].categories 写本条适用类别 ID，顶层 categories 仅用于增修词典。写进正文不会产生检索链接。暂无法归类就说明原因。审查按 semantic_ids 对应本轮记录，复读另记原 seq:record_id 与修正点。只有实际写入 observations 才选 observation，仅保存开放语义用 keep_semantic。检查摘要、报告正文和交接是否保住同一条可操作判断。告诉 Main 如何从类别、关键词找回。

## Review 必须挑战降级

Review 要逐条检查 Research 的 promotion audit 草案。若事实和条件机制已经足够支持有范围的 Claim，主动晋升或修订。只有在审查后，才能决定保留 semantic 或 observation。`decision.json` 必须包含完整 `promotion_audit`，覆盖本轮所有 semantic record。


## A rolling cognition entry
# 当前研究入口

每席在判断前完整读本包的 06 现实推断、07 Claim 好坏对照、共同研究方法、角色任务与研究指南。文章和复读都先用本篇及全库原件独立研究，再看现行知识，最后由 Review 对照本次 Research 成果、改稿定稿。沿用有依据的内容，允许改变旧观点。旧工作包、历史调度、审计、旧研究稿与旧决定不进入这项工作。

现行分类、语义与 Claim 是检索和比对对象。采用报告中的证据要追到原件，不能沿用前人处置作为结论。专题综合按选定版本研究。


## Shared research guide
# A 研究操作指南

本指南供每篇新会话首读。研究对象是升学材料里真实的人、项目、选择及其形成过程：什么条件影响了谁的行动，哪一步改变了可获得的机会，什么认识能帮助后来者判断。A 负责完整阅读、语义推断、跨篇关联与可追溯的知识积累。具体统计效应与大样本测量由后续研究承担；A 应先把可测的现实关系讲清楚。

以下操作提炼自已恢复的 01、02、06 和实际阅读记录；例子都是传承中的历史教学例，并非本轮材料的答案或已重验结论。只使用现行方法和本轮输入。

## 一、先理解一段现实，再决定怎样保存

把标题、正文、后记和全部已采集评论连起来读。先弄清这段话在做什么：叙述本人经历、转述同学、报告规则、提出猜测、举假设例、给建议，还是宣传。评论者各有自己的身份和经历；同一个“我”在不同来源未必是同一人。“比如我会这样回答”与实际面试中说过的话，研究意义不同。文章没有完整人物经历时，仍可研究它的论证、制度信息、利益位置及其对读者选择的影响。

以现实对象组织理解：谁在何时申请哪个院校、院系或项目，原先拥有什么条件和选项，做了什么，对方如何回应，后来发生什么。回到文章前后照应的地方，让结尾补足开头，也让前文说明后来的选择。招生经历往往同时包含报名、初筛、获邀、参加、优营、导师接收、正式接收、退出与最终选择；哪些环节存在、各环节意味着什么，由该项目的过程决定。获得机会却没有参加，仍然是曾获得机会；候补、放弃、被拒和去向未披露分别保留。

时间的作用是恢复当时的处境。传承中的一例先报告夏营排名 9%、六级 426，预推改为排名 5%、六级 500+，并说“其他照旧”。这为未改变部分的阶段继承提供了依据，应写明继承范围及原句；新的分数并不能解释早期筛选。另一例后记交代被捞，应同时保存先前落选与后来机会。缺精确日期时可以保留阶段、相对先后和合理范围，继续研究它们能支持的关系。排名还须弄清班级还是专业、成绩还是综测、分母是否随分流变化。

完整阅读的产物不必是一张统一表。可以先用清楚的过程叙述把人物、条件、行动和转折连起来，再记录值得复用的事实或解释。混合片段中，有价值的经历与客套话可分别处置；保留可核对的阅读线索，也让没有进入主论点的有用信息有去处。

## 二、形成有依据的判断，并区分它来自哪里

“事实”在这里首先指材料明确报告的事情，尚不等于外部独立核实。作者的经历陈述、作者对原因的解释、研究者自己的推断需要在语言中分清。比如可以写：“作者报告自己面试排第三而未获接收；作者把结果解释为本科背景优先；结合排名、评价和最终结果，背景筛选是目前值得优先检验的解释。”这样既保存有用解释，也交代它的证据地位。

研究要追踪生成过程：各方想得到什么，当时知道什么，拥有什么资源和决定权，采取行动后怎样改变彼此的选择。能力存在、能力被展示、评委看见并认可、导师愿意支持、最终有权接收，是相互关联而又不同的环节。找到作用发生在哪里，往往比给人或学校贴一个总标签更有解释力。

传承中的哈工威案例报告面试表现较好却未接收，并由作者提出本科来源优先。积极的下一步是把这条解释具体化：核对同院同年同关卡的其他人，找相近背景的接收反例，查项目规则、实际名额与导师权限。若相同条件的非 211 申请者被接收，须比较表现、方向、批次或通道；若规则明确存在来源资格门槛，判断会更接近制度机制。某个别校案例只能拓展问题，不能独自证实这里的规则。

对不利背景下仍成功的材料，进一步问哪些条件可能补偿了劣势：可见考核表现、匹配的方向、项目筛选方式、导师需求或特定通道。先从原文取出具体行为、评价、数值和阶段，再考察补偿发生在哪里。“录取说明足够优秀，再用优秀解释录取”没有增加认识。一个可靠例外可以改变“绝无例外”的命题；作用大小和适用边界仍要用其他过程比较。

老师询问报考意愿时，可以把双方的选择过程连起来：老师要安排名额与备选人，学生可能另有去向，确认期限会改变双方风险。“已经看好所以追问”与“回答改变了接收决定”是不同机制，也可能同时发生。查询问发生于哪一步、学生如何回答、此前评价、其他机会、老师后续动作及结果，才能判断哪条链更有支持。仅有询问和录取的共现，尚不能说明回答带来了多大增益。

保留少量确实能解释当前材料的竞争解释，并比较它们各自预期什么不同观察。将下一次搜证落到具体对象与时点：若找到某项记录，应改写哪一句判断？已有证据明显更支持一种解释时，清楚说明当前判断及理由；未知项只限定尚未回答的部分。材料中的反常是继续调查的入口。

## 三、跨篇连接要改变认识

先从本篇提出一个具体缺口：经历的前半段在哪里、后记中的去向如何形成、某种支持为什么没有变成机会、另一个结局是否来自不同关卡。再选择召回入口。作者标识、项目、关键词、已有类别和旧观点都可提供候选。实际打开选中候选的完整原文、报告版本及其证据，比较主体、年份、学科、共同经历和明示续篇；同账号只提供身份线索，转载与同一事件的多次叙述也不增加独立案例。

传承中的《经历2》只有在接上前篇和结果帖后，才恢复总体投递、实际考核与最后选择。价值来自互补过程：例如总投递、入营、参加与优营分别对应不同端点。某篇售题清单可以帮助理解知识来源，却不能证明作者申请了其中全部学校。连接后要写清哪些事实互补、哪些来源仍只支持候选身份，以及哪项认识被改变。

不同人物也可作有意义的比较。导师认可却承诺失效，可能与名额、招生权限、确认时点或学生选择有关；另一篇“获得转介后被接收”可以帮助分辨承诺与资源调配的作用。先比较具体条件、动作与结果，再判断两篇是补充、支持、限制、反例、冲突，还是只有表面相似。跨帖检索记录应让下一位研究者知道为何查、实际查到什么、回读了哪里、认识如何更新。

经验帖的分布本身也有形成过程。强背景学生的可见成功比例较低，可能涉及申请目标难度、成功者分享动机、逆袭故事更容易发表、失败是否详写或采集是否完整。实际调查完整投递清单、未具名结果、只写成功的叙述、来源构成与同人的不同项目。它们是待比较的机制；仅标注“存在偏差”并没有解释这个观察，也不能仅凭直觉给出全国成功率。

## 四、分类服务召回，知识随研究发展

理解材料后，再借当前分类找回类似观察和旧观点。类别的实际价值在于帮助提出比较：它能召回哪些相关过程，边界能否区分条件不同的案例，关键词和其他类别是否补回了漏项。预调查从真实研究中归纳定义、例证、边界和用途；正式轮使用现行词典，也继续修正它。类别目录不是材料可出现内容的完整清单。

发现现有词典放不下的事件、条件、关系或解释时，先用自然语言和来源锚点保存。重复出现并形成稳定检索用途后，再考虑新增或调整类别。不同目的可以共享一条证据；同一事实可以支持多种认识。开放语义记录能保留尚未成熟的信息，不必为每个新现象改数据库表，也无需把每段文字硬升格为观点。

回读旧观点及指定报告版本后判断知识如何变化。若只是新增支持证据而摘要仍准确，可归入已有观点；若条件、机制或范围改变，修订原认识并保留有效旧依据；若旧观点无法表达新的关系，才另立新观点。论文按真正的问题组织论证，说明证据怎样导出判断，让读者能追到原文与旧版本。固定数量的字段、结论或“发现”不能代替这一步。

## 五、主动纠错与独立 Review

写出研究后，回看最能改变结论的正文、评论和相关篇。具体检查理解是否落到正确的人、项目、阶段和范围，已读懂的重要信息是否进入交付，“未知”是否可由语境支持一个有限推断，正文和结尾的判断是否一致。发现问题就实际改稿，记录更改的主张及依据。自纠、补充、范围澄清与重复改写的作用不同。

Review 得到相同共同背景和原始输入，先独立形成自己的过程与判断并留下文字记录，再打开本轮 `research.md` 及草稿。随后亲自回查影响结论的旧报告与底层证据。独有但有根据的发现可以补入；相容解释可以并存；冲突依据原文和条件裁决。解释的保留、修订、撤回或未决，都说明具体原因及会改变判断的观察。两席一致本身不能代替证据，复核者也要继续完成 Research 尚未挖透的实质研究。

专题综合围绕 `input.json` 指定的问题与已提交报告版本工作。先完整读这些报告，再对核心依据、张力与反例追到原文，比较不同条件下的过程并发展新的认识；它不需要虚构一篇新文章或重新填单篇模板。最终交付和结构化增量依当前角色提示词与 `DATA_TOOLS.md`。每轮应留下可复用的认识、证据、实际修订和下轮入口，使下一篇既能继承，又能检验旧解释。


## 本席实际查询入口
每次新 shell 先执行这两行。实际检索和原文回读用本席 read_ar 命令。日志仅记录工具返回，不代表已经阅读。
```sh
cd /workspace/scratch/bb33f9286ce1/co-work-anl
read_ar() { python3 /workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/knowledge.py --db /workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/state/knowledge.sqlite --read-log /workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/state/rounds/K000135/review.reads.jsonl "$@"; }
```
如 read_ar search '词甲|同义词' --scope source --also '动作一|动作二'。组间在同一块内取交集，漏跨块内容时拆查、追完整串。用 read_ar block 块ID、read_ar report ID@版本 等定向回读。

## Exact tool commands
```sh
cd /workspace/scratch/bb33f9286ce1/co-work-anl
AR_TOOL=/workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/knowledge.py
AR_DB=/workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/state/knowledge.sqlite
AR_RUN=/workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/state/rounds/K000135
python3 "$AR_TOOL" --db "$AR_DB" status
cat "$AR_RUN/input.json"
python3 "$AR_TOOL" --db "$AR_DB" categories
```
上面是可直接执行的只读命令。分类首先以本轮 input/ 中快照为准；数据库查询用于接续已提交知识。
全文、类别、交接和已提交报告的确切路径在下方清单中。完整阅读本轮全部 thread.md；thread.json 按需核对元数据与原始结构，同一正文无需重复载入。

```sh
python3 "$AR_TOOL" --db "$AR_DB" search --scope claim --limit 20 --offset 0
python3 "$AR_TOOL" --db "$AR_DB" search --scope observation --limit 20 --offset 0
python3 "$AR_TOOL" --db "$AR_DB" search --help
python3 "$AR_TOOL" --db "$AR_DB" thread WE-95CCB5B0F0 --format markdown
```
上面的查询命令是可用入口，按研究需要选择执行；已读完整 thread.md 时无需再用 thread 命令重复载入同一全文。实质检索要用材料产生的具体问题、关键词与实际类别 ID。
search 支持 --scope claim/report/observation/semantic/source/author、--category、--limit、--offset。
从真实结果取 ID 后，用 claim、observation、semantic（可带 --seq）、report、trace、block、thread 回读完整对象；不要把搜索片段当全文。
工具与 decision.json 的完整约定：/workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/DATA_TOOLS.md。
Research 与 Review 只查询已提交知识并写本轮交付；提交入库由 Main 完成。

## Current run input
```json
{
  "kind": "revisit",
  "base": 134,
  "seq": 135,
  "thread": "WE-95CCB5B0F0",
  "question": null,
  "reports": [],
  "task": "WE-95CCB5B0F0",
  "promotion_audit_required": true,
  "revisit_of": 77,
  "reading_progress": {
    "after": 134,
    "units": 0,
    "next_revisit": {
      "seq": 77,
      "thread": "WE-95CCB5B0F0"
    },
    "remaining_revisits": 130,
    "refresh_due": false,
    "next_refresh_in": 10
  }
}
```

## Current original-material paths
- /workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/state/rounds/K000135/input/thread.json
- /workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/state/rounds/K000135/input/thread.md

## Current controls and previous-round sources
以下快照与交接来自当前 run/input；较大的控制文件仅提供确切路径，须打开全文。

### categories.json
path: /workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/state/rounds/K000135/input/categories.json
File-backed control; read the full file at the path above.

### categories_index.json
path: /workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/state/rounds/K000135/input/categories_index.json
File-backed control; read the full file at the path above.

### claim_history.json
path: /workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/state/rounds/K000135/input/claim_history.json
File-backed control; read the full file at the path above.

### current_claims.json
path: /workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/state/rounds/K000135/input/current_claims.json
File-backed control; read the full file at the path above.

### last_article.json
path: /workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/state/rounds/K000135/input/last_article.json
File-backed control; read the full file at the path above.

### previous.json
path: /workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/state/rounds/K000135/input/previous.json
File-backed control; read the full file at the path above.

### report_manifest.json
path: /workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/state/rounds/K000135/input/report_manifest.json
File-backed control; read the full file at the path above.

### semantic_index.json
path: /workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/state/rounds/K000135/input/semantic_index.json
File-backed control; read the full file at the path above.

## Input file inventory
```json
[
  {
    "path": "research/A_rolling/state/rounds/K000135/input/categories.json",
    "absolute_path": "/workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/state/rounds/K000135/input/categories.json",
    "sha256": "64f6a516aca04cb1fc45a08d4cc6ba0f52caaad848fc8087b34cacd1a33cdd25",
    "bytes": 125409,
    "run_relative_path": "input/categories.json"
  },
  {
    "path": "research/A_rolling/state/rounds/K000135/input/categories_index.json",
    "absolute_path": "/workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/state/rounds/K000135/input/categories_index.json",
    "sha256": "9f98539eeb6a76a3c3aff0f87aba435d0c612ed2366b1d1ef52008c108f64392",
    "bytes": 13353,
    "run_relative_path": "input/categories_index.json"
  },
  {
    "path": "research/A_rolling/state/rounds/K000135/input/claim_history.json",
    "absolute_path": "/workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/state/rounds/K000135/input/claim_history.json",
    "sha256": "8d7202f5522467efc110b94c82e0dca0f88f65f36b3815dc9c287bf429ea7c61",
    "bytes": 44203,
    "run_relative_path": "input/claim_history.json"
  },
  {
    "path": "research/A_rolling/state/rounds/K000135/input/current_claims.json",
    "absolute_path": "/workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/state/rounds/K000135/input/current_claims.json",
    "sha256": "8ae2def54231ab0a3a579afcb4814ed6f04b45b7afec5e67abcba09e4b7d9468",
    "bytes": 29334,
    "run_relative_path": "input/current_claims.json"
  },
  {
    "path": "research/A_rolling/state/rounds/K000135/input/last_article.json",
    "absolute_path": "/workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/state/rounds/K000135/input/last_article.json",
    "sha256": "0440a811addb275665abedd2ce21112fa99ce387ff7454f21722f539c03a2049",
    "bytes": 266,
    "run_relative_path": "input/last_article.json"
  },
  {
    "path": "research/A_rolling/state/rounds/K000135/input/previous.json",
    "absolute_path": "/workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/state/rounds/K000135/input/previous.json",
    "sha256": "0440a811addb275665abedd2ce21112fa99ce387ff7454f21722f539c03a2049",
    "bytes": 266,
    "run_relative_path": "input/previous.json"
  },
  {
    "path": "research/A_rolling/state/rounds/K000135/input/report_manifest.json",
    "absolute_path": "/workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/state/rounds/K000135/input/report_manifest.json",
    "sha256": "1a74c5b0389ce00987a418b0e254a3288d77a88c270d4058a12582e7b51a03d9",
    "bytes": 30023,
    "run_relative_path": "input/report_manifest.json"
  },
  {
    "path": "research/A_rolling/state/rounds/K000135/input/semantic_index.json",
    "absolute_path": "/workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/state/rounds/K000135/input/semantic_index.json",
    "sha256": "c0c686ebbefdd5a9a9ed5e4ae658708a938602de11a6c301953637dd2b418ea0",
    "bytes": 125309,
    "run_relative_path": "input/semantic_index.json"
  },
  {
    "path": "research/A_rolling/state/rounds/K000135/input/thread.json",
    "absolute_path": "/workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/state/rounds/K000135/input/thread.json",
    "sha256": "802c90b0d13a610a10546b4a58eef0086797a090359de34ee20cf8a565879258",
    "bytes": 2007,
    "run_relative_path": "input/thread.json"
  },
  {
    "path": "research/A_rolling/state/rounds/K000135/input/thread.md",
    "absolute_path": "/workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/state/rounds/K000135/input/thread.md",
    "sha256": "7754a270b648eb4eb490132345f08471fcc866185644f6add24343ad4d134932",
    "bytes": 1040,
    "run_relative_path": "input/thread.md"
  }
]
```


## Output contract
本轮根目录：/workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/state/rounds/K000135
Research 输出必须写入：/workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/state/rounds/K000135/research.md；需要的论文草稿只能置于 /workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/state/rounds/K000135/drafts。
Review 输出必须写入：/workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/state/rounds/K000135/review.md 和 /workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/state/rounds/K000135/decision.json；论文定稿可在 /workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/state/rounds/K000135/reports，或采纳已有草稿。
禁止把交付写入 /workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/state/rounds/K000135/packets 或其子目录。packets 仅保存本次只读 context.md、manifest.json 和派工清单，绝不是工作目录。即使当前 shell 位于 packets 子目录，也必须使用上面的绝对路径写入本轮根目录。
研究阶段的段落正文不得复制或追加 research-in-progress / research-complete 标记。根目录 research.md 的状态标记是另一层文件协议：Research 开始时必须有一个 in-progress，完成时必须在文件末尾留下且仅留下一个 complete。Review 和 Main 不得把这个合法的 EOF 状态标记当成正文错误或要求删除；只有标记出现在段落正文、数量错误或位置错误时才应停下修复。
Research checkpoint guard: {"path": "/workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/state/rounds/K000135/research.checkpoint.json", "research_path": "/workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/state/rounds/K000135/research.md", "prefix_bytes": 198, "prefix_sha256": "a91b989ba9335f61b4ee93bfa86725da66d9189ded7dddf1549faa270ae907ed"}
Research reference guard: {"source_refs": 94, "report_refs": 10}
Research transfer guard: {"files": 2}
引用与 decision.json 格式：/workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/DATA_TOOLS.md。
结构由具体材料与研究问题决定；交付有依据的现实判断、知识变化、可追溯原文和下轮入口。decision.json 的 kind/phase 若填写必须与本轮 input.json 一致，不能沿用上一轮或另一阶段的元数据。

## Research artifact to inspect after independent reading
完成独立原文阅读并保存自己的判断后，再打开以下当前轮 Research 与草稿。此 packet 不包含它们的正文。
```json
[
  {
    "path": "research/A_rolling/state/rounds/K000135/research.md",
    "absolute_path": "/workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/state/rounds/K000135/research.md",
    "sha256": "a008e3044f08270df75f9bb372d10d9481bf919c59366ec6c11d610088441591",
    "bytes": 32189,
    "run_relative_path": "research.md"
  },
  {
    "path": "research/A_rolling/state/rounds/K000135/drafts/recommender-delivery.md",
    "absolute_path": "/workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/state/rounds/K000135/drafts/recommender-delivery.md",
    "sha256": "993250a935a03634dd225fd79d741a02331db78c6635b2a91ab66e7f0ef00672",
    "bytes": 6313,
    "run_relative_path": "drafts/recommender-delivery.md"
  },
  {
    "path": "research/A_rolling/state/rounds/K000135/drafts/repeated-request.md",
    "absolute_path": "/workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/state/rounds/K000135/drafts/repeated-request.md",
    "sha256": "550c19797f3fb38a72a3a3a8204d963ec22be4ef5cb7231365fcea17d53ba7a1",
    "bytes": 7224,
    "run_relative_path": "drafts/repeated-request.md"
  },
  {
    "path": "research/A_rolling/state/rounds/K000135/drafts/undergraduate-referral.md",
    "absolute_path": "/workspace/scratch/bb33f9286ce1/co-work-anl/research/A_rolling/state/rounds/K000135/drafts/undergraduate-referral.md",
    "sha256": "6bcb8d0cd63949667ad8421ef86b49fae13d8d1ab2168be962568e472e2c7736",
    "bytes": 7240,
    "run_relative_path": "drafts/undergraduate-referral.md"
  }
]
```

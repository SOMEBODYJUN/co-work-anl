# K0 Foundation Repair Proposal

- Production DB: `research/A_rolling/state/knowledge.sqlite`
- Production DB modified: **false**
- Formal article started: **false**
- Round commit: **false**
- DB SHA-256 before/after: `4be938f07e3d2d3c7ab6cadb5ead0d20b477aec023476956f413c5a918415839` / `4be938f07e3d2d3c7ab6cadb5ead0d20b477aec023476956f413c5a918415839`

## Scope

This is a proposal only. It adds no rows and updates no production data. It records explicit evidence_status values for the 22 seq0 records whose field was empty, while preserving each record’s `status=open`, text, source_blocks, categories and every other data field. It also records 13 legacy current Claims whose exact report reference exists but which have zero explicit K0 semantic links. No semantic links or Claims are created here.

## 22 semantic_records proposed repairs

### p05-02-guidance-not-ability — 指导行为与学术能力的区别
- Old evidence_status: `None`
- New evidence_status: 熟人转述与评论者自述；作者评价及竞争解释分开，机制未独立验证
- status preserved: `open` → `open`
- Source blocks: ZH-78E211A208#text:0001, ZH-78E211A208:comment-0026#text:0001, ZH-78E211A208:comment-0048#text:0001, ZH-78E211A208:comment-0004#text:0001, ZH-78E211A208:comment-0069#text:0001
- Research summary: 正文报告少指导和意见模糊，不能直接测出导师总体学术能力。0026说自己的老板不熟学生方向却在本领域高产且介绍专家，0048说导师愿改论文而所安排方向缺基础。少投入、方向不匹配、反馈可用性与总体学术能力需要分开；0004关于前期很强、0069关于听不懂只是竞争解释。[src:ZH-78E211A208#text:0001][src:ZH-78E211A208:comment-0026#text:0001][src:ZH-78E211A208:comment-0048#text:0001][src:ZH-78E211A208:comment-0004#text:0001][src:ZH-78E211A208:comment-0069#text:0001]
- Original source evidence excerpts:
  - `ZH-78E211A208#text:0001` — 我还在国内读书的时候，认识个博士师姐，导师特别佛系，自己发文章就很散漫，学生也基本放养。论文从选题，到写作修改，再到发表，基本上不看，即使给意见也是很模棱两可、没有啥用的那种。但是他有个好处，从来不派乱七八糟的活给学生，非常尊重学生的时间和个人生活。即使有什么需要学生帮忙也会非常客气，酬劳另付。学生需要推荐信的时候也不含糊。当时有个大佬来我们学校讲座，导师去拜访的时候，把师姐的简历和发表的某篇文章亲自推荐给了大佬。师姐后来CSC博士联合培养去了哈佛。博士论文优异，发了几篇很好的文章，毕业后找到了不错的教职。所以，你看，导师的水平不一定能决定你发展的上限，但是导师的人品一定能。
  - `ZH-78E211A208:comment-0026#text:0001` — 突然发现我老板差不多就这样🌚我做的方向他不是很了解，但是会给我介绍领域大牛来带我。而且老板在他自己的领域那是一等一的大牛，每年稳定产出领域顶会顶刊。
  - `ZH-78E211A208:comment-0048#text:0001` — 和我的导师非常像，但我的导师会给改论文，差强人意的是导师让我做的东西，他也没有基础
  - `ZH-78E211A208:comment-0004#text:0001` — 如果导师水平不行怎么能跟大牛交流呢，肯定只是后期佛系了而已，前期一定很强
  - `ZH-78E211A208:comment-0069#text:0001` — 你感觉是没啥用，很可能是你听不懂而已
- Uncertainty retained: 熟人转述与评论者自述；作者评价及竞争解释分开，机制未独立验证

### p05-03-specific-feedback — 可操作的论文反馈
- Old evidence_status: `None`
- New evidence_status: 评论者自述的反馈与推荐经历；后续结果和净作用未核
- status preserved: `open` → `open`
- Source blocks: ZH-78E211A208:comment-0007#text:0001, ZH-78E211A208:comment-0010#text:0001, ZH-78E211A208:comment-0092#text:0001
- Research summary: 0007报告论文交给导师后通常最多半小时得到问题定位、补读材料和思考方向；没有后续论文结果。0010同时报告抓学术与外出推荐，0092称有意义建议。尊重、自主、学术指导与外部支持可以并存，不能把好人品与少指导写成必然绑定。[src:ZH-78E211A208:comment-0007#text:0001][src:ZH-78E211A208:comment-0010#text:0001][src:ZH-78E211A208:comment-0092#text:0001]
- Original source evidence excerpts:
  - `ZH-78E211A208:comment-0007#text:0001` — 我导师超级牛逼，一篇论文给到他，一般最多半小时，三言两语告诉你有啥啥问题，需要再看哪方面的材料，再往哪个方向思考。牛逼极了。
  - `ZH-78E211A208:comment-0010#text:0001` — 那我要说一下了，我导师积极抓学生的学术，同时极力推荐学生外出深造。他本身也认识我们圈子的一些大牛，每次都是苦口婆心劝我们珍惜机会，锻造好自己，好好跟着大牛做。我真是幸运[调皮]
  - `ZH-78E211A208:comment-0092#text:0001` — 仿佛看见有人在说我导师哈哈哈，不同的是我导师会给我们提很多有意义的建议吼吼
- Uncertainty retained: 评论者自述的反馈与推荐经历；后续结果和净作用未核

### p05-04-work-time — 少管研究与可支配时间不同
- Old evidence_status: `None`
- New evidence_status: 评论者自述的任务、付酬与时间体验；培养效果和学位结果未核
- status preserved: `open` → `open`
- Source blocks: ZH-78E211A208:comment-0003#text:0001, ZH-78E211A208:comment-0079#text:0001, ZH-78E211A208:comment-0009#text:0001, ZH-78E211A208:comment-0027#text:0001, ZH-78E211A208:comment-0008#text:0001
- Research summary: 0003自述导师学术放养仍派杂活，0079称研究生三年反复搬运体力活并自评没学到。0009则给出打听市场价、活未完成先到账的支付经历，0027说节假日不找学生、有事付酬。0008另述被送研究所后，才重新珍惜原先不挨骂、没杂事的学术自由；其新环境的具体遭遇和科研结果未明。保存任务、支付、时间边界及经历后的重新评价；不由有任务定压榨，不由付酬定培养充分，0079没有明确学位结果。[src:ZH-78E211A208:comment-0003#text:0001][src:ZH-78E211A208:comment-0079#text:0001][src:ZH-78E211A208:comment-0009#text:0001][src:ZH-78E211A208:comment-0027#text:0001][src:ZH-78E211A208:comment-0008#text:0001]
- Original source evidence excerpts:
  - `ZH-78E211A208:comment-0003#text:0001` — 这才是中国好导师。而我的导师是学术方面基本放养，还有乱七八糟的活给学生干
  - `ZH-78E211A208:comment-0079#text:0001` — 研究生三年啥也没学会 就学会了各种搬搬搬🙄🙄整天都是搞一些体力活🙄🙄🙄
  - `ZH-78E211A208:comment-0009#text:0001` — 这就是我导师的作风啊，我导师也好佛系，让我们帮点忙还会给酬劳，而且很大方，还会打听一下市场价，绝不让学生吃亏，而且活没做完钱就到了，导师一直说，这个社会，钱给到位了，别人才能更好更愿意的替你做事，钱都不给到位，谁给你干活呢
  - `ZH-78E211A208:comment-0027#text:0001` — 我导师对我们也是放养，90年代清华博士。平时非常注重我们个人的自由和私人空间，节假日从来不找我们。有事要找我们做也会给我们酬劳，对比周围同学的导师，感觉自己真的很幸运！
  - `ZH-78E211A208:comment-0008#text:0001` — 我导也是。当初年幼无知，不懂得珍惜。被送到研究所接受了生活的捶打，才知道学术自由（不挨骂，没杂事）是多么宝贵的体验。
- Uncertainty retained: 评论者自述的任务、付酬与时间体验；培养效果和学位结果未核

### p05-05-assistant-work — 劳动中的训练内容、额外环节与负荷
- Old evidence_status: `None`
- New evidence_status: 评论者自述与作者亲历分别保留；工作性质、负荷与培养效果未独立验证
- status preserved: `open` → `open`
- Source blocks: ZH-78E211A208:comment-0036#text:0001, ZH-E3AC5B7A18#text:0004
- Research summary: 0036转述室友导师让读书讲解、不派活或助教；另说自己导师派活、付劳务费并要求助教，本人认为正常且能学习。E3AC作者则把批改385×12共4620份作业称为基操，主要抱怨额外按学号重复整理等环节，认为占用时间。两种材料保留各自主体及评价；同称助教或工作，实际内容、量、重复流程、报酬与培养关联不同，不能从任务名称定压榨或学习净效果。[src:ZH-78E211A208:comment-0036#text:0001][src:ZH-E3AC5B7A18#text:0004]
- Original source evidence excerpts:
  - `ZH-78E211A208:comment-0036#text:0001` — 室友导师也是如此，但是组会会要求大家看书和讲解，相应的，不需要干活，也不需要做助教。我导师会派活，发劳务费，要求做助教，但是我觉得这属于正常范畴，不算压榨。等于在干活中学习呢。
  - `ZH-E3AC5B7A18#text:0004` — 385个本科生*12次作业=4620份作业，4千6百份作业是什么概念，轿车满满一后备箱，改作业的工作量有多大呢？想象一下数羊，从第1只，数到第4620只，需要多久！改作业，可没有数羊快，但咱不抱怨，这属于基操。我把作业收起来，批改好，登记成绩，然后送到一校区机械楼负一层，装订存档，存档以后基本八百年不可能再动一次，装订成册已经是讲究了，可导师非要更讲究，非要让我把4620份作业，按学号整理顺序，再装订存档。我已经三令五申让按班级交作业，然而大部分人不守规矩，随便一放就不管了，连个班级都分不开，还夹杂着上次的作业，我又打不得，骂不得，我能怎么办，我必须按学号先分开班级，每个班的作业再整理出顺序，四千六百多份作业，要整理两遍，没有半点捷径！非常的磨人，非常的枯燥，非常的无聊，琐碎，不是一般的费劲，纯粹的无用功，手指…
- Uncertainty retained: 评论者自述与作者亲历分别保留；工作性质、负荷与培养效果未独立验证

### p05-06-self-management — 自主环境中的低行动自述
- Old evidence_status: `None`
- New evidence_status: 评论者自述的行动与自评；客观能力和结果未核
- status preserved: `open` → `open`
- Source blocks: ZH-78E211A208:comment-0012#text:0001, ZH-78E211A208:comment-0105#text:0001, ZH-78E211A208:comment-0040#text:0001, ZH-78E211A208:comment-0094#text:0001
- Research summary: 0012说可自己选题也可不做不喜欢的导师题目，却自称一直划水；0105说无人催便基本不学。它们支持把行动组织与外部节奏需求纳入比较，不证明已毕业失败或客观能力不足。自由不是已经执行，自责也不是能力测量。[src:ZH-78E211A208:comment-0012#text:0001][src:ZH-78E211A208:comment-0105#text:0001][src:ZH-78E211A208:comment-0040#text:0001][src:ZH-78E211A208:comment-0094#text:0001]
- Original source evidence excerpts:
  - `ZH-78E211A208:comment-0012#text:0001` — hhhh，我的导师也这样，为人非常谦逊随和，完全放养，课题完全由自己定，导师给的不喜欢完全可以不做。但是自己要有绝对的自律和自觉。。。我就一直在划水[捂脸][捂脸]
  - `ZH-78E211A208:comment-0105#text:0001` — 跟我的导师好像啊，可惜我不争气呀。。。没人催基本不学了哎
  - `ZH-78E211A208:comment-0040#text:0001` — 这不是我老板吗？硕士期间就很懵逼，懵逼到现在，一无所获，还是自己水平太差了
  - `ZH-78E211A208:comment-0094#text:0001` — 我的硕导就是这样高情商的人，可惜俺能力不足，哈哈😄
- Uncertainty retained: 评论者自述的行动与自评；客观能力和结果未核

### p05-07-outside-doctorate-plan — 人好但计划向外考博
- Old evidence_status: `None`
- New evidence_status: 评论者自述的导师态度、计划与平台；报名、录取和留读结果未核
- status preserved: `open` → `open`
- Source blocks: ZH-78E211A208:comment-0006#text:0001
- Research summary: 0006自称普通211，导师人好且想留其读博，但缺课题、想法或犹豫并偶有其他任务，本人准备往外考博。当前学位未明；留读意愿不等给名额，外考准备不等报名或录取。人际认可和研究条件不匹配可以同时成立。[src:ZH-78E211A208:comment-0006#text:0001]
- Original source evidence excerpts:
  - `ZH-78E211A208:comment-0006#text:0001` — 我导师就是真的很符合描述了，就是偶尔还是会有一些其他的活。但是水平不太行，没课题没想法或者说犹豫不决。学校平台也只是普通211，准备往外考博了。虽然导师是真的人好啊，也很想我留下来读博。
- Uncertainty retained: 评论者自述的导师态度、计划与平台；报名、录取和留读结果未核

### p05-08-support-menu — 资源拥有和支持菜单
- Old evidence_status: `None`
- New evidence_status: 评论者自述的资源与意向菜单；实际交付、接收和使用未核
- status preserved: `open` → `open`
- Source blocks: ZH-78E211A208:comment-0068#text:0001, ZH-78E211A208:comment-0063#text:0001
- Research summary: 0068区分导师拥有资源与愿分享资源；0063按想研究、出国、做横向等列条件式支持菜单。两者保存为关系解释和支持作风描述，不把每项菜单都计成已发生项目、成行或毕业。需要继续查具体交付、对方接收和学生是否实际使用。[src:ZH-78E211A208:comment-0068#text:0001][src:ZH-78E211A208:comment-0063#text:0001]
- Original source evidence excerpts:
  - `ZH-78E211A208:comment-0068#text:0001` — 哈哈哈，差点以为在写我导，话说这不是经典的他有多少资源和他愿意分享给你多少资源的事么～
  - `ZH-78E211A208:comment-0063#text:0001` — 和我导师一样，想干给你指导，不想干给你思路你做实验写文章毕业，想出国给你推荐，想做横向给你任务，想做任务给你课题，感觉自己真的很幸运。。
- Uncertainty retained: 评论者自述的资源与意向菜单；实际交付、接收和使用未核

### p05-09-known-endpoints — 毕业、求职帮助与实习支持的端点
- Old evidence_status: `None`
- New evidence_status: 评论者自述的毕业、求职与实习支持；岗位和实习端点未核
- status preserved: `open` → `open`
- Source blocks: ZH-78E211A208:comment-0015#text:0001, ZH-78E211A208:comment-0076#text:0001
- Research summary: 0015明确按时毕业且导师帮找工作，未明说已获岗位；0076说硕导课题酬劳足、有好实习不干预，未给具名实习完成记录。保留已知结果和支持，不因缺属性取消毕业，也不把求职帮助或一般实习支持当最终就业或成行。[src:ZH-78E211A208:comment-0015#text:0001][src:ZH-78E211A208:comment-0076#text:0001]
- Original source evidence excerpts:
  - `ZH-78E211A208:comment-0015#text:0001` — 我的导师也是这样！按时混毕业了，他帮我找工作，太感激他了~
  - `ZH-78E211A208:comment-0076#text:0001` — 我的硕导也是这样的，佛系，大度，做课题酬劳还给得足，有好实习也不干预你，到现在还感谢她~~~
- Uncertainty retained: 评论者自述的毕业、求职与实习支持；岗位和实习端点未核

### p05-10-identity-stages — 本科毕设、研究生与在外地点的边界
- Old evidence_status: `None`
- New evidence_status: 评论者自述及语境推断分别保留；身份、学位和培养结果未核
- status preserved: `open` → `open`
- Source blocks: ZH-78E211A208:comment-0024#text:0001, ZH-78E211A208:comment-0028#text:0001, ZH-78E211A208:comment-0067#text:0001
- Research summary: 0024明确没读研，自己的工科本科毕设由导师交给两名研究生帮助完成；不能当博士培养案例或确认两名研究生毕业。0028原词研究生不精确补硕士。0067只称本人在加州大学伯克利，不补学位、CSC、联培或师姐身份。[src:ZH-78E211A208:comment-0024#text:0001][src:ZH-78E211A208:comment-0028#text:0001][src:ZH-78E211A208:comment-0067#text:0001]
- Original source evidence excerpts:
  - `ZH-78E211A208:comment-0024#text:0001` — 哈哈，我没读研究生，我本科毕业设计的导师就这个类型的，她自身水平很高，老公是学院院长，孩子已经读大学了，她精力全在家庭上，自己极其佛系，就带了两个研究生，这哥俩天天在她办公室打游戏，闲的快长草了，我是工科，毕业设计搞不定，她直接扔给俩研究生了，那哥俩好容易才找了点事情做，我就请吃了几顿饭，他俩帮我全搞定，她自己就是很散漫，学生也不要求，但是包毕业，做她的学生还是很快乐的
  - `ZH-78E211A208:comment-0028#text:0001` — 这个老师是极品好老师了！不瞎指导，不卡学生，推荐学生。跟着这个老师博士毕业可能会累，但是研究生不错，研究生一般有师兄师姐，咋的能毕业。
  - `ZH-78E211A208:comment-0067#text:0001` — 不知道还以为说的是我导，除了我在加州大学伯克利，其他一毛一样[飙泪笑]
- Uncertainty retained: 评论者自述及语境推断分别保留；身份、学位和培养结果未核

### p05-11-csc-questions — CSC路径问题和未实施计划
- Old evidence_status: `None`
- New evidence_status: 评论者问题、个人准备自述与规则记忆转述分层；资格、获批和成行待核
- status preserved: `open` → `open`
- Source blocks: ZH-78E211A208:comment-0099#text:0001, ZH-78E211A208:comment-0115#text:0001, ZH-78E211A208:comment-0116#text:0001
- Research summary: 0099项目咋跟的对象未明；0115依据记忆质疑哈佛是否在CSC名单并求解释，未见所标子回复；0116本人国内读博，准备CSC赴英，未报获批或成行，成功指代也未明。不能用疑问否定正文已经报告的联培，也不能补当届资格规则。[src:ZH-78E211A208:comment-0099#text:0001][src:ZH-78E211A208:comment-0115#text:0001][src:ZH-78E211A208:comment-0116#text:0001]
- Original source evidence excerpts:
  - `ZH-78E211A208:comment-0099#text:0001` — 项目咋跟
  - `ZH-78E211A208:comment-0115#text:0001` — 哈佛大学我记得不在CSC的名单上，怎么做到的CSC去哈佛联培的呢？求大佬解释。
  - `ZH-78E211A208:comment-0116#text:0001` — 我也是国内读博有类似情况，也准备CSC去英国，不过，去的学校远远没有哈佛名气大，o(╥﹏╥)o，可不可以成功啊？
- Uncertainty retained: 评论者问题、个人准备自述与规则记忆转述分层；资格、获批和成行待核

### p05-13-novice-support — 科研起点与阶段性支持需求
- Old evidence_status: `None`
- New evidence_status: 作者本人科研过程与结果自述；指导作用和产物正式状态未核
- status preserved: `open` → `open`
- Source blocks: ZH-E815385590#text:0001, ZH-E815385590#text:0002
- Research summary: E815本科先在编译和底层算子优化方向尝试，被作者称强且人好的老师直接指导有限，因任务难和积累少两三个月后放弃无成果；后来导师与博士师兄从零带起VIS/VA/时间序列工作，完成研究后会议未中、改投期刊。最终是期刊在投而非已发A类。学生阶段、任务与指导同时改变，不能估单一指导净效应。[src:ZH-E815385590#text:0001][src:ZH-E815385590#text:0002]
- Original source evidence excerpts:
  - `ZH-E815385590#text:0001` — 一路走来确实不容易 感谢家人、朋友和老师们，也把自己的心路历程贴出来。大家可以当故事看，如果能给后来人一些启发就更好了。先简单介绍一下 bg：末九计算机，rk 4/187，一篇 A 类期刊在投，还有一些比较水的竞赛奖，方向主要是 VIS、VA、Time Series 这些。三年的大学生活回头看本科前三年，感觉其实并不算特别顺利。大一的时候还比较像自己最开始想象中的大学生活，敢想敢闯，转专业、学编程、刷绩点，觉得只要努力很多事情都能做到；到了大二以后慢慢碰到各种各样的问题和不顺心不顺利，反而开始有些迷茫。好在大三还是一点点把状态找了回来，也终于有了一些结果。大一：努力认清自己高三发挥失常，最后被录取到了土木专业。当时确实有点天塌了，一方面是觉得计算机专业就业和收入相对好一些，另一方面自己数学还算比较擅长，但是物理…
  - `ZH-E815385590#text:0002` — 老师本人其实非常非常强，人也很好，但对于当时的我来说这个方向确实太难了，本科生能得到的直接指导也相对有限，加上自己的知识积累确实少得可怜。现在想想，如果那个时候已经有今天这么强的 AI，也许还能硬着头皮往下做😭，但当时折腾了两三个月以后还是选择了放弃，最终什么成果也没有，算是第一次比较彻底的科研失败。痛苦科研中（数值优化是真的难）不过那时候课内学习还维持着比较高的强度，成绩也一直不错，大二上依然能保持 rk1。到了大二下，可能是之前给自己的压力比较大，再加上一些其他事情，心理状态不是特别好，整个人明显没有前一年那么有劲了。那段时间做事情比较少，课程状态也开始下降，已经开不出 rk1，不过好在还能维持在前三左右。心情不好就爬岳麓山 风景确实好 本科三年爬了不下50次了科研是在暑假重新开始的。当时找到了一位做 VI…
- Uncertainty retained: 作者本人科研过程与结果自述；指导作用和产物正式状态未核

### p05-14-trial-choice — 推荐、试做、院系考核与最终选择
- Old evidence_status: `None`
- New evidence_status: 作者本人时序、选择与结果自述；选择因果及院校规则未独立核验
- status preserved: `open` → `open`
- Source blocks: ZH-E815385590#text:0003, ZH-E815385590#text:0004, ZH-E815385590#text:0005, ZH-E815385590#text:0009, ZH-E815385590#text:0010
- Research summary: E815经本科导师推荐联系浙大；在试做之前已因方向兴趣、自己对硕士机试的顾虑和对招生通道的理解而开始考虑直博，不能把转意全归两周试做。之后参加两周组内项目，实际获得氛围和强度信息，组内名额后仍需学院考核。9月在浙软直博、复旦工程硕、中科大专硕之间继续核毕业与实习安排，明知浙大组原则不自由放实习而有推荐合作机会，仍更看重方向延续、资源和已了解的团队；最终自报2026年9月24日系统确认。已观察的是试做、对限制的知情取舍与选择，不是长期培养产出，也不认证各校通用招生或实习规则。[src:ZH-E815385590#text:0003][src:ZH-E815385590#text:0004][src:ZH-E815385590#text:0005][src:ZH-E815385590#text:0009][src:ZH-E815385590#text:0010]
- Original source evidence excerpts:
  - `ZH-E815385590#text:0003` — 下面就开始正式记录一下从大三下开始的保研经历。一开始我的想法其实非常坚定：读研，不读博。现在只能说，啪啪打脸🤣保研之旅冬令营（沈自所 空天院）开冬令营的几乎都是中科院的一些研究所，bar也会比较高，基本要9的5%左右。本人寒假的时候去了沈自所的冬令营。说实话，当时主要还是抱着出去玩的心态，而且所里还给报销路费，吃得住得也都挺好，所以整体体验非常不错，也算一段挺好的回忆（最快乐的一个营了）。后续三月份也拿到了优营，不过后来我甚至连体检表都没有交，这件事情就这么不了了之了。冰雪覆盖的河面 南方人还是第一次见😂空天院的冬令营主要是一些线上讲座，真正的线上面试一直拖到暑假才安排，最后也拿到了专硕名额。不过我个人对军工方向确实不是特别感兴趣，所以后面也没有继续联系。四五月套磁四月初投完了论文，开始正式疯狂套磁邮件，现在回…
  - `ZH-E815385590#text:0004` — 夏令营基本是能报的都报了学校 / 项目入营情况是否参加最终结果备注THU❌ 未入——未套磁PKU❌ 未入——未套磁SJTU❌ 未入——疑似卡排名，可能要求 rk 前三左右ZJU✅ 入营✅ 参加✅ 获得组内offer参加组内两周项目，最终获得名额USTC 计算机✅ 入营✅ 参加🟡 中低位候补机试大概做对 3 道人大❌ 未入——UCAS 交叉学院✅ 入营✅ 参加❌ 未获优营需要先线下考试AI Lab、创智❌ 未入——中关村✅ 入营❌ 放弃—与期末考试冲突河套✅ 入营❌ 放弃—与 USTC 时间冲突工业人工智能研究所✅ 入营✅ 参加🟡 后续候补到名额最终释放UCAS 交叉学院（AI方向）很难评。整个夏令营的组织给我的感觉比较混乱，具体安排和分组好像一直到前一天晚上才正式出来，管理水平确实有点草台班子的感觉。最后的结果…
  - `ZH-E815385590#text:0005` — 这就是top3吗😭可能要待四五年的地方最后结果也还不错。虽然没有拿到浙计的名额，感觉可能和今年的名额变化有一些关系（貌似今年某些头部高校直博如上交等 名额有所减少），但最终拿到了浙软那边的名额。因为实际上还是在同一个组里培养，实际指导的老师也没区别，并且组里大部分人也都在浙计，所以对我来说科研培养上基本没有什么实质区别。不过到这里的时候，严格意义上我其实依然可以算是 0 offer，因为 ZJU 还需要参加后续学院考核，并不是夏令营结束以后就能直接录取。工业人工智能研究所八月二十号左右，又突然收到了中科院南京工业人工智能研究所第二批夏令营的通知。因为我家就在南京，所以索性过去玩了一趟，五星酒店好评。说是参加夏令营，其实那几天我基本没怎么去，更多时候都是躺在所里包的酒店里休息……位置在南京的郊区（nm是真的偏 我…
  - `ZH-E815385590#text:0009` — 终章9 月 20 日上午，我收到了 FDU 的录取通知；当天晚上，又收到了 ZJU 的录取通知。同时 USTC 那边也已经确认专硕一定可以录取。之后 HITSZ 给了低位候补，同济那边也打来了电话，最终同样候补到了。到了这个阶段，其实真正需要纠结的已经只剩三个选择：USTC CS 专硕、ZJU 直博、FDU 工程硕。如果走最保守的路线，可能应该选 USTC。老师很年轻，人也很好，整体比较放养，虽然学术上可能很难有特别多资源，但正常读完硕士以后就业应该不会差，而且三年硕士的风险无疑最低。FDU 则是学校 title 相对最好的一个选择，而且不用承担直博的长期风险。但是工程硕本身也有不少不确定性，校企双导师很容易出现两边都不太管的情况，虽然毕业应该不会特别困难，但具体方向和导师基本都要开盲盒。而且合作方是传统制造业…
  - `ZH-E815385590#text:0010` — 相比之下，USTC 虽然风险更低，但组里的资源相对有限，而且年轻导师刚起步，合肥本身能接触到的实习机会也不算很多。再加上我个人确实更喜欢 ZJU 这边的研究方向和组内氛围，仔细想下来，如果因为害怕直博风险而放弃一个自己已经了解得非常清楚、也真正想去的组，以后反而可能会后悔。于是纠结了很久以后，最终还是决定选择 ZJU。现在回头看，这个结果其实有点兜兜转转又回到了最开始。四五月第一次通过本科导师联系到 ZJU 的时候，我甚至根本没有认真想过自己会去读博；夏令营的时候只是觉得这个组很好，想先争取下来再说；预推免的时候又因为 0 offer 焦虑得全国乱跑；最后明明手里已经有了两个硕士 offer，绕了一大圈，居然还是选择了最开始最不想走的那条“直博”路线。很多事情确实很难提前想明白。但这应该已经是现阶段最适合我的选…
- Uncertainty retained: 作者本人时序、选择与结果自述；选择因果及院校规则未独立核验

### p05-15-meetings-feedback — 催促、会面频次与可执行反馈
- Old evidence_status: `None`
- New evidence_status: 不同评论者与作者自述分别保留；反馈作用及退学结果未核
- status preserved: `open` → `open`
- Source blocks: XH-4C3C501884#text:0001, XH-4C3C501884:comment-0002#text:0001, XH-4C3C501884:comment-0014#text:0001, ZH-796273F294#text:0001
- Research summary: 4C3C主帖提前进组一个多月，只被催却觉得缺帮助，问能否退学；评论0002另述不给具体操作，评论0014不被催但每周一对一仍不知做什么。796基础数学作者则说导师给几篇文章后等自己主动联系。主体和阶段不同，不能合成同一导师或推年龄效应；应查讨论后有没有下一步行动，主帖退学结局仍未知。[src:XH-4C3C501884#text:0001][src:XH-4C3C501884:comment-0002#text:0001][src:XH-4C3C501884:comment-0014#text:0001][src:ZH-796273F294#text:0001]
- Original source evidence excerpts:
  - `XH-4C3C501884#text:0001` — 保研了但不想读了可以吗 算是提前进组吧，一个多月了，导师啥也帮不上忙但就知道push，觉得自己不适合读研，明年可以退学吗
  - `XH-4C3C501884:comment-0002#text:0001` — 姐妹，我也提前进组了，老师也是一直让我完成进度让我干这干那，但是从来不给具体的操作就让自己探索。后来我问了问师兄师姐，可能大部分老师都是，老师是给不了建设性的意见的[哭惹R][哭惹R][哭惹R]抱抱姐妹，慢慢探索就好啦[飞吻R]
  - `XH-4C3C501884:comment-0014#text:0001` — 同导师提不出建设性意见，也不催你进度，也不知道干啥，每周有固定的1对1讨论，也没啥收获[哭惹R]我现在处于，每周要做事，但不知道做什么事情的境地[哭惹R]
  - `ZH-796273F294#text:0001` — 先说我的情况吧，我的导师属于后者(年纪比较大的大佬)，老师基本上是放养，基本上都是甩给你几篇文章，然后就是自己做了，你不找他，他绝不主动找你正如题主所说，年轻的导师和年老的导师各有千秋。前者比较有激情，对科研热情高，而且可能会每周与你面对面交流，和年轻老师交流也更随意一点，没有那么多的拘束。后者比较有经验，且在业内有一定威望，这会让你少走很多弯路，要知道数学研究中直觉和经验很重要，更容易出大成果。至于选哪个，这个问题绝对是因人而异，如果你比较独立，有自己的想法，建议选年长的大佬，你只需要让他给你指条大致的方向即可；如果你自己本身比较被动，又对科研热情不高，需要别人鞭策，那还是选择稍微年轻的导师，这样你俩一起讨论，不经意间相当于push自己。就我自己而言，我更倾向于有经验的大佬，因为都到了博士阶段了，很多事情是需…
- Uncertainty retained: 不同评论者与作者自述分别保留；反馈作用及退学结果未核

### p05-16-no-lab — 缺实验支持与未产出的在读者
- Old evidence_status: `None`
- New evidence_status: 评论者在读状态、资源与计划自述；规则和退学结果未核
- status preserved: `open` → `open`
- Source blocks: XH-8240A32266#text:0001, XH-8240A32266:comment-0019#text:0001
- Research summary: 8240评论0019自称在留学和保研间选保研，入组没有实验室、没人会带实验且导师放养，研二开学想退而未行动，研二下仍无产出，并称发表论文为毕业要求。只报在读停滞，不继承主帖另两位同学已退学结果；项目/学位与规则真实性未明。此例使放养必须与具体资源比较。[src:XH-8240A32266#text:0001][src:XH-8240A32266:comment-0019#text:0001]
- Original source evidence excerpts:
  - `XH-8240A32266#text:0001` — 才知道班里两个保研的都退学了。一个研一退学一个研二退学…… 不知道说什么，发个之前吃的DQ吧 #研究生退学[话题]# #保研[话题]# #读研的精神状态[话题]#
  - `XH-8240A32266:comment-0019#text:0001` — 我也是保研来的 当时在留学和保研里选了保研 结果没有实验室 也没有人带我 组里没人会做实验 导师也放养 研二刚开学的时候想过退学但是没勇气 研二下了还没有产出 我们要求发表论文才能毕业 要是留学读一年硕现在都已经工作了[微笑R]
- Uncertainty retained: 评论者在读状态、资源与计划自述；规则和退学结果未核

### p05-18-intern-permission — 实习许可的时长与项目条件
- Old evidence_status: `None`
- New evidence_status: 作者/评论者自述与见闻转述分层；许可规则、审批和结果未核
- status preserved: `open` → `open`
- Source blocks: ZH-38F71182DA#text:0001, ZH-795A6397DA#text:0001, ZH-78E211A208:comment-0076#text:0001
- Research summary: 38F作者说自己读研通常不能外出，研二暑假只准一月；795作者回忆读博时所见，有的研二学弟保证实习期在手项目按时完成后获准三个月。后者是概括所见情形而非可精确计数的一名单独核验者。两个团队、本人/见闻分开；未给学院审批或后续就业，不把作者列举的隐瞒或对抗办法转成建议。当前0076明确硕导一般不干预好实习，仍未给具名活动成行与完成。[src:ZH-38F71182DA#text:0001][src:ZH-795A6397DA#text:0001][src:ZH-78E211A208:comment-0076#text:0001]
- Original source evidence excerpts:
  - `ZH-38F71182DA#text:0001` — 以下仅为个人看法，请谨慎参考。研0，如果还没入组，导师应该不太管你，那完全可以去找实习。师兄师姐说的不让出去实习，应该是读研期间吧？读研的时候我们也是不让出去实习，研二的暑假，也就是研三前的那个暑假，只让实习一个月。再说读研后或者导师开始管你了，也可以找实习，不过最好能保证导师找你的时候你能及时回来，并且不耽误科研。
  - `ZH-795A6397DA#text:0001` — 之前我读博时，有段时间实验室项目多，导师担心硕士都出去实习就没人做项目了，于是也不让硕士去实习。我见过大概如下几类情况：1、有的研二学弟想出去暑期实习，和导师谈过了，保证实习期间在手项目也按时完成，反正就三个月，导师也同意了。2、有的学弟直接请三个月假，说爸妈动手术了需要回去照顾，然后去暑期实习了。3、硬刚导师，又哭又闹，最后导师干脆放手不管，随他便。4、干脆不实习了，闷头刷LeetCode。可供参考。
  - `ZH-78E211A208:comment-0076#text:0001` — 我的硕导也是这样的，佛系，大度，做课题酬劳还给得足，有好实习也不干预你，到现在还感谢她~~~
- Uncertainty retained: 作者/评论者自述与见闻转述分层；许可规则、审批和结果未核

### p05-19-information-formation — 做过了解与当时形成的解释
- Old evidence_status: `None`
- New evidence_status: 两位作者的调查过程与后知信息自述；认知变化的因果作用未核
- status preserved: `open` → `open`
- Source blocks: ZH-E815385590#text:0004, ZH-E815385590#text:0009, ZH-E3AC5B7A18#text:0007, ZH-E3AC5B7A18#text:0008
- Research summary: E815试做后继续问导师/同门，比较已知培养条件。E3AC明确说自己2019报考前查不到组内博士论文，依据硕士论文与群里可见年级，把组理解为年轻；入学后才知较早博士不活跃、未标年级，重新解释了当时的缺失。该文另述师兄劝退而未听进去，具体提醒发生在报考前、录取后或入学后未明，不把整段都倒填为报考前告知。保留做过调查、当时推断及后获信息的区别；负面警示是否足够改变行动，还取决于其具体程度、可比任务和学生对自身能力的预期。[src:ZH-E815385590#text:0004][src:ZH-E815385590#text:0009][src:ZH-E3AC5B7A18#text:0007][src:ZH-E3AC5B7A18#text:0008]
- Original source evidence excerpts:
  - `ZH-E815385590#text:0004` — 夏令营基本是能报的都报了学校 / 项目入营情况是否参加最终结果备注THU❌ 未入——未套磁PKU❌ 未入——未套磁SJTU❌ 未入——疑似卡排名，可能要求 rk 前三左右ZJU✅ 入营✅ 参加✅ 获得组内offer参加组内两周项目，最终获得名额USTC 计算机✅ 入营✅ 参加🟡 中低位候补机试大概做对 3 道人大❌ 未入——UCAS 交叉学院✅ 入营✅ 参加❌ 未获优营需要先线下考试AI Lab、创智❌ 未入——中关村✅ 入营❌ 放弃—与期末考试冲突河套✅ 入营❌ 放弃—与 USTC 时间冲突工业人工智能研究所✅ 入营✅ 参加🟡 后续候补到名额最终释放UCAS 交叉学院（AI方向）很难评。整个夏令营的组织给我的感觉比较混乱，具体安排和分组好像一直到前一天晚上才正式出来，管理水平确实有点草台班子的感觉。最后的结果…
  - `ZH-E815385590#text:0009` — 终章9 月 20 日上午，我收到了 FDU 的录取通知；当天晚上，又收到了 ZJU 的录取通知。同时 USTC 那边也已经确认专硕一定可以录取。之后 HITSZ 给了低位候补，同济那边也打来了电话，最终同样候补到了。到了这个阶段，其实真正需要纠结的已经只剩三个选择：USTC CS 专硕、ZJU 直博、FDU 工程硕。如果走最保守的路线，可能应该选 USTC。老师很年轻，人也很好，整体比较放养，虽然学术上可能很难有特别多资源，但正常读完硕士以后就业应该不会差，而且三年硕士的风险无疑最低。FDU 则是学校 title 相对最好的一个选择，而且不用承担直博的长期风险。但是工程硕本身也有不少不确定性，校企双导师很容易出现两边都不太管的情况，虽然毕业应该不会特别困难，但具体方向和导师基本都要开盲盒。而且合作方是传统制造业…
  - `ZH-E3AC5B7A18#text:0007` — 联合培养对我们来说，是多么梦寐以求的机会，而我们的导师，就因为嫌参加联合培养影响干活，不允许任何人出去联培，老师原话:“都去联培，活谁来干？想都别想！”除了冬天秸秆发酵那个事，需要我们下地挖秸秆，其他的，哪个不能开腾讯会议，远程做？做人为什么这么绝？容不得一丁点利益受损。导师知道不让联培，我们会怀恨在心，但不在乎。做过一个洗浴中心，没让我们做建筑设计，没让做建筑节能，而是做给排水。我们从零开始学习各种阀门的绘制，用CAD画管道盘根错节的管路图，导师说技多不压身，能学到啥呀，这种就纯纯补贴家用的私活，给洗浴中心排管路，这能是个什么横向课题、纵向课题？非要说我学会了画阀门，是的没错，然而再没接过第二单，现在早忘了。管子是双线，每交叉一次，就要做倒角，所以草图用单线画，等定稿了，我再改双线，行不行？不行。不愿意给我们…
  - `ZH-E3AC5B7A18#text:0008` — 只能看到硕士学位论文，基本是围绕红外热成像，检测个这，检测个那，看不出端倪。微信群里，最大的博士是18级，所以我以为，课题组比较年轻，头几届招生没有博士毕业，也是正常的。这是我入学前的印象。入学以后才知道，这个组的研究主线已经涣散了，学生都是单打独斗，那些涣散了的论文，大约是在20年以后才上的知网的。18级以前的博士们，只是不活跃，不吱声，群昵称不写年级，并不是不存在，18级那位，他不是大师兄，12级的才是。导师12年开始带博士，到19年我做背调的时候，一个博士都没毕业，这是我检索不到博士学位论文的真正原因，我也是晴天霹雳一般的震惊。看到了吗？围城内外，两个世界，不入虎穴，焉得虎子。师兄劝退过我，我当时没听进去。为什么呢？首先，导师菜一点，在我看来问题不大，不就是发一篇SCI吗，我硕士发了俩。师兄也讲过排学号的…
- Uncertainty retained: 两位作者的调查过程与后知信息自述；认知变化的因果作用未核

### p05-20-competing-explanations — 天花板主张的有限解释
- Old evidence_status: `None`
- New evidence_status: 作者熟人转述与评论者解释、推测分开；结果关联和净因果未核
- status preserved: `open` → `open`
- Source blocks: ZH-78E211A208#text:0001, ZH-78E211A208:comment-0021#text:0001, ZH-78E211A208:comment-0022#text:0001, ZH-78E211A208:comment-0025#text:0001, ZH-78E211A208:comment-0061#text:0001, ZH-78E211A208:comment-0086#text:0001
- Research summary: 当前作者由成功熟人故事提出人品一定决定上限；评论0021强调幸存者/运气，0022/0061强调外部导师，0025强调学生，0086强调资源。它们不必互斥，也没有可识别的净因果大小。当前优先保存可见支持行为、已有发表和后续结果，继续查推荐接收链、外部实际指导和成果时间，不因提出偏差就取消明确成行或教职。[src:ZH-78E211A208#text:0001][src:ZH-78E211A208:comment-0021#text:0001][src:ZH-78E211A208:comment-0022#text:0001][src:ZH-78E211A208:comment-0025#text:0001][src:ZH-78E211A208:comment-0061#text:0001][src:ZH-78E211A208:comment-0086#text:0001]
- Original source evidence excerpts:
  - `ZH-78E211A208#text:0001` — 我还在国内读书的时候，认识个博士师姐，导师特别佛系，自己发文章就很散漫，学生也基本放养。论文从选题，到写作修改，再到发表，基本上不看，即使给意见也是很模棱两可、没有啥用的那种。但是他有个好处，从来不派乱七八糟的活给学生，非常尊重学生的时间和个人生活。即使有什么需要学生帮忙也会非常客气，酬劳另付。学生需要推荐信的时候也不含糊。当时有个大佬来我们学校讲座，导师去拜访的时候，把师姐的简历和发表的某篇文章亲自推荐给了大佬。师姐后来CSC博士联合培养去了哈佛。博士论文优异，发了几篇很好的文章，毕业后找到了不错的教职。所以，你看，导师的水平不一定能决定你发展的上限，但是导师的人品一定能。
  - `ZH-78E211A208:comment-0021#text:0001` — 幸存者偏差，只能说她运气好
  - `ZH-78E211A208:comment-0022#text:0001` — 呃，你这个师姐的导师已经变成了哈佛那位
  - `ZH-78E211A208:comment-0025#text:0001` — 这完全就是师姐个人厉害吧
  - `ZH-78E211A208:comment-0061#text:0001` — 你这回答的应当理解为：导师的能力确实决定了一个博士生的天花板，所以一定要想你说的师姐一样通过一些方式去跟一个更好的导师。
  - `ZH-78E211A208:comment-0086#text:0001` — 不是人品，是资源
- Uncertainty retained: 作者熟人转述与评论者解释、推测分开；结果关联和净因果未核

### p05-21-current-source-coverage — 完整已采集阅读与来源计数
- Old evidence_status: `None`
- New evidence_status: 采集结构、作者/评论者自述与研究者查询结果分层；身份、关系和规则未补
- status preserved: `open` → `open`
- Source blocks: ZH-78E211A208#text:0001, ZH-78E211A208:comment-0027#text:0001, ZH-78E211A208:comment-0102#text:0001, ZH-78E211A208:comment-0057#text:0001, ZH-78E211A208:comment-0100#text:0001, ZH-78E211A208:comment-0115#text:0001, ZH-78E211A208:comment-0116#text:0001, ZH-2595ABC00A#text:0001, ZH-3CB7FE31C7:comment-0002#text:0001, ZH-AB3C1BA0D9:comment-0002#text:0001
- Research summary: 当前标题1、正文1、评论119共121块完整阅读；119评论year/parent_comment_id/is_author均空。14条非零子评论计数合计45，但没有可关联的子回复正文；不能由计数补政策答案。四组同键为0027/0102、0054/0103、0056/0118、0065/0109，115键不等115人；0018/0117同祝福不同键，0057/0100摘引正文。作者完整键仅召回本帖；六个有信息评论键查询中，0006/0026/0042/0067/0116各只召回本条，0115另回三篇候选。2595主帖叙双非保研后香港读博，3CB评论讲保研去向，AB3评论明示招生意愿猜测；全文均未补哈佛CSC通道，不将同键/前缀变为师姐身份或答复关系。[src:ZH-78E211A208#text:0001][src:ZH-78E211A208:comment-0027#text:0001][src:ZH-78E211A208:comment-0102#text:0001][src:ZH-78E211A208:comment-0057#text:0001][src:ZH-78E211A208:comment-0100#text:0001][src:ZH-78E211A208:comment-0115#text:0001][src:ZH-78E211A208:comment-0116#text:0001][src:ZH-2595ABC00A#text:0001][src:ZH-3CB7FE31C7:comment-0002#text:0001][src:ZH-AB3C1BA0D9:comment-0002#text:0001]
- Original source evidence excerpts:
  - `ZH-78E211A208#text:0001` — 我还在国内读书的时候，认识个博士师姐，导师特别佛系，自己发文章就很散漫，学生也基本放养。论文从选题，到写作修改，再到发表，基本上不看，即使给意见也是很模棱两可、没有啥用的那种。但是他有个好处，从来不派乱七八糟的活给学生，非常尊重学生的时间和个人生活。即使有什么需要学生帮忙也会非常客气，酬劳另付。学生需要推荐信的时候也不含糊。当时有个大佬来我们学校讲座，导师去拜访的时候，把师姐的简历和发表的某篇文章亲自推荐给了大佬。师姐后来CSC博士联合培养去了哈佛。博士论文优异，发了几篇很好的文章，毕业后找到了不错的教职。所以，你看，导师的水平不一定能决定你发展的上限，但是导师的人品一定能。
  - `ZH-78E211A208:comment-0027#text:0001` — 我导师对我们也是放养，90年代清华博士。平时非常注重我们个人的自由和私人空间，节假日从来不找我们。有事要找我们做也会给我们酬劳，对比周围同学的导师，感觉自己真的很幸运！
  - `ZH-78E211A208:comment-0102#text:0001` — 我的导师差不多就是这样长得还帅！感觉自己捡到宝了
  - `ZH-78E211A208:comment-0057#text:0001` — 但是他有个好处，从来不派乱七八糟的活给学生，非常尊重学生的时间和个人生活。即使有什么需要学生帮忙也会非常客气，酬劳另付。当时有个大佬来我们学校讲座，导师去拜访的时候，把师姐的简历和发表的某篇文章亲自推荐给了大佬。戳中泪点。[可怜]
  - `ZH-78E211A208:comment-0100#text:0001` — 导师的水平不一定能决定你发展的上限，但是导师的人品一定能。无比认同
  - `ZH-78E211A208:comment-0115#text:0001` — 哈佛大学我记得不在CSC的名单上，怎么做到的CSC去哈佛联培的呢？求大佬解释。
  - `ZH-78E211A208:comment-0116#text:0001` — 我也是国内读博有类似情况，也准备CSC去英国，不过，去的学校远远没有哈佛名气大，o(╥﹏╥)o，可不可以成功啊？
  - `ZH-2595ABC00A#text:0001` — 两方面来回答这个问题。首先第一方面直接回答问题的疑问，我认为竞赛经历不能决定未来的发展，或者说在大学期间任何一个独立的事情都不能决定未来的发展。我们常会听到高考决定人生未来，或者说考研保研留学考公奠定了什么什么什么的基础。这种提升学历或者从a到b有巨大改变的事情才有可能会决定人生。其实就算是高考，保研这些大事儿。决定未来的发展其实也有限。说说我自己，保研改变了我的人生轨迹，奠定了我现在的很多事情的基础，但后续的很多内容还是得靠后面的奋斗，比如说我读博期间发了5篇SCI/SSCI，和我双非保研985并不构成直接逻辑。保研让我有了去名校读研的机会，进而有了去香港读博的机会，然后在读博期间，我通过自己的努力发表了一系列成果，是这个逻辑，可以说说间接的间接的间接，并不能说保研直接决定了我未来几年能发几篇论文。那么保研这…
  - `ZH-3CB7FE31C7:comment-0002#text:0001` — 也不用非要top1那么高。11年前我保研的时候，我们专业5个名额就已经能做到全员985了，后来我们专业陆续发展到了20多个保研名额，前15名去9 2都没有问题。
  - `ZH-AB3C1BA0D9:comment-0002#text:0001` — 如果说这个第一诚心来北师大，我觉得肯定就要了（个人猜测）
- Uncertainty retained: 采集结构、作者/评论者自述与研究者查询结果分层；身份、关系和规则未补

### p05-22-legacy-reuse — 当前证据在旧卡的复用
- Old evidence_status: `None`
- New evidence_status: 评论者自述与旧报告引用的历史证据分层；不同主体已区分，旧报告适用性待持续核
- status preserved: `open` → `open`
- Source blocks: ZH-78E211A208:comment-0007#text:0001, ZH-78E211A208:comment-0076#text:0001
- Research summary: LEG-LEGACY-MC05@2及原件MC:MC05:5已引用当前0007论文反馈和0076实习支持，并明确是不同发言者。此次重读支持原区分而不新增独立经历；GROUP-TRIAL与PRACTICE-PERMISSION的旧摘要仍有效，本轮补的是完整过程与不同条件的对照，预调查不直接改旧报告。[src:ZH-78E211A208:comment-0007#text:0001][src:ZH-78E211A208:comment-0076#text:0001][report:LEG-LEGACY-MC05@2][report:LEG-A-GROUP-TRIAL@2][report:LEG-A-PRACTICE-PERMISSION@3]
- Original source evidence excerpts:
  - `ZH-78E211A208:comment-0007#text:0001` — 我导师超级牛逼，一篇论文给到他，一般最多半小时，三言两语告诉你有啥啥问题，需要再看哪方面的材料，再往哪个方向思考。牛逼极了。
  - `ZH-78E211A208:comment-0076#text:0001` — 我的硕导也是这样的，佛系，大度，做课题酬劳还给得足，有好实习也不干预你，到现在还感谢她~~~
- Uncertainty retained: 评论者自述与旧报告引用的历史证据分层；不同主体已区分，旧报告适用性待持续核

### p05-23-rhetorical-candidate — CSC检索候选的负核验
- Old evidence_status: `None`
- New evidence_status: 作者互文/概括性叙述与评论者低细节引述分开；无具体主体、项目或年份，待核
- status preserved: `open` → `open`
- Source blocks: ZH-A8BA7065B5#text:0001, ZH-78E211A208:comment-0014#text:0001, ZH-78E211A208:comment-0045#text:0001, ZH-78E211A208:comment-0112#text:0001
- Research summary: A8BA按硕博各年写通用角色并明说互文；CSC第三年出国只是概括性修辞，不提供具体主体/项目/年份，不能编码已成行个案或回答哈佛名单。当前0014、0045、0112仅提历史人名或未具名典故，也不补外部人物故事。[src:ZH-A8BA7065B5#text:0001][src:ZH-78E211A208:comment-0014#text:0001][src:ZH-78E211A208:comment-0045#text:0001][src:ZH-78E211A208:comment-0112#text:0001]
- Original source evidence excerpts:
  - `ZH-A8BA7065B5#text:0001` — 因为只有直博生能帮老板打五年工。硕士第一年借上课的理由什么都不干；第二年给老板画饼 做一个很初级的东西并且投稿；第三年玩失踪，最后关头弄个毕设，然后工作找好就撤退了。博士第一年上课也得干活，不然就是“毕业警告”；第二年还得帮老板把idea发展成论文，并且老板挂一作；第三年CSC出国想忙自己的活，但是肯定也得帮着写本子申项目；第四年被各种事情交织在一起烦，但是发表还没到毕业要求；第五年赶不上毕业，只能一边帮老板干，一边准备延毕；第六年终于搞差不多可以毕业了，找个下家。注意这里有互文。
  - `ZH-78E211A208:comment-0014#text:0001` — 爱因斯坦的导师是谁，波尔的导师是谁。
  - `ZH-78E211A208:comment-0045#text:0001` — 怎么可能，了解一下把老师培养成院士的大神
  - `ZH-78E211A208:comment-0112#text:0001` — 张益唐莫宗坚
- Uncertainty retained: 作者互文/概括性叙述与评论者低细节引述分开；无具体主体、项目或年份，待核

### p05-24-support-control — 利益维护作风与未兑现见闻
- Old evidence_status: `None`
- New evidence_status: 评论者自述与未具名见闻分别保留；具体动作和后果未核
- status preserved: `open` → `open`
- Source blocks: ZH-78E211A208:comment-0034#text:0001, ZH-78E211A208:comment-0042#text:0001
- Research summary: 0034描述平时少管但会维护学生利益，并举奖学金不公平情境；未确认具体申诉、解决或本人获奖。0042见闻描述外出承诺不兑现、临毕业扣着干活和求职召回，本人归属未明。实际动作、情境式支持与正式后果须分别保存。[src:ZH-78E211A208:comment-0034#text:0001][src:ZH-78E211A208:comment-0042#text:0001]
- Original source evidence excerpts:
  - `ZH-78E211A208:comment-0034#text:0001` — 妈呀，简直了，这就是我导师，平时很佛系，基本不怎么太管我们，我们有充足的的时间自己安排事情，但是在学生利益受损时，肯定会第一时间站出来，比如评国家奖学金时有失公平时。反正有利有弊......
  - `ZH-78E211A208:comment-0042#text:0001` — 见过那种天天画大饼今天说让你学这个明天说让你去外面学习然后从来不兑现，只是拼命甩垃圾活给你干，用大饼给你临时打鸡血的么？[飙泪笑]然后还经常抱怨xxx的学生多么多么给力[飙泪笑]也不看看人家舍得掏钱帮联系出去学习半年[飙泪笑]结果到了毕业眼见画大饼不管用了，强行扣着干活，找工作随便有点小事就叫回来[飙泪笑]
- Uncertainty retained: 评论者自述与未具名见闻分别保留；具体动作和后果未核

### p05-25-future-choice-line — 尚未入学者的职业目标变化与材料障碍
- Old evidence_status: `None`
- New evidence_status: 评论者本人状态、选择和材料障碍自述；规则、放弃/入学/就业结果未核
- status preserved: `open` → `open`
- Source blocks: XH-8240A32266:comment-0029#text:0001
- Research summary: 8240评论0029明确保研后尚未入学，已实习两个月，因不喜欢大厂氛围而想改考公考编，遂降低对研究生文凭和继续读研的预期价值，表达不想入学。其自报就业推荐表不给导致不能报名，未说明具体招考、材料发放者及当届规则；没有已办理放弃、已入学退学或新工作结果。这是实际工作体验先改变目标，再受到材料可得性约束的选择过程，不是已在培养中受导师限制。[src:XH-8240A32266:comment-0029#text:0001]
- Original source evidence excerpts:
  - `XH-8240A32266:comment-0029#text:0001` — 我也不想入学了，本来指望拿个研究生文凭并且练练技术更好进大厂。[捂脸R][捂脸R]但是保完研去实习了两个月，感觉受不了大厂那种氛围，觉得还是考公考编，有个压力没那么大且没辞退风险的工作适合我。但是这样的话，研究生文凭就没那么重要了就不想浪费三年时间了[捂脸R][捂脸R]但是保了研，就业推荐表什么的直接不给我，根本报不了名[捂脸R][捂脸R]
- Uncertainty retained: 评论者本人状态、选择和材料障碍自述；规则、放弃/入学/就业结果未核

## 13 inherited Claim registrations

- `A-ADVISOR` v6 — 同一导师后续批次还有没有名额 — report `LEG-A-ADVISOR@6` — `k0_semantic_link_count=0` — `legacy_inherited_no_k0_link`
- `A-COURSE-ACCESS` v1 — 想学的进阶课程能否真正读到 — report `LEG-A-COURSE-ACCESS@1` — `k0_semantic_link_count=0` — `legacy_inherited_no_k0_link`
- `A-CULTIVATION-OPTIONS` v1 — 接受直博前怎样核实换导师、转硕和退出的条件 — report `LEG-A-CULTIVATION-OPTIONS@1` — `k0_semantic_link_count=0` — `legacy_inherited_no_k0_link`
- `A-DEGREE-CHANNELS` v1 — 目标院系调整数学学硕时怎样重选入口 — report `LEG-A-DEGREE-CHANNELS@1` — `k0_semantic_link_count=0` — `legacy_inherited_no_k0_link`
- `A-RECOMMENDER-DELIVERY` v1 — 把推荐信和本人报名材料怎样分别交齐 — report `LEG-A-RECOMMENDER-DELIVERY@1` — `k0_semantic_link_count=0` — `legacy_inherited_no_k0_link`
- `A-SUMMER-RIGHTS` v3 — 入营和优营各改变什么 — report `LEG-A-SUMMER-RIGHTS@3` — `k0_semantic_link_count=0` — `legacy_inherited_no_k0_link`
- `A-SYSTEM-DEADLINES` v4 — 系统开放后怎样核实候补和新报名 — report `LEG-A-SYSTEM-DEADLINES@4` — `k0_semantic_link_count=0` — `legacy_inherited_no_k0_link`
- `A-TRANSCRIPT-VERSIONS` v1 — 成绩单要开到哪学期，材料没出齐时怎样提交 — report `LEG-A-TRANSCRIPT-VERSIONS@1` — `k0_semantic_link_count=0` — `legacy_inherited_no_k0_link`
- `A-WORK-OFFER` v1 — 秋招保底能留到什么时候 — report `LEG-A-WORK-OFFER@1` — `k0_semantic_link_count=0` — `legacy_inherited_no_k0_link`
- `B1.3.5` v2 — 数分题型训练与临场完成量 — report `LEG-B1.3.5@2` — `k0_semantic_link_count=0` — `legacy_inherited_no_k0_link`
- `B2-J` v2 — 入职前该向团队确认什么 — report `LEG-B2-J@2` — `k0_semantic_link_count=0` — `legacy_inherited_no_k0_link`
- `B2-P` v2 — 概率概念需要说到哪一步 — report `LEG-B2-P@2` — `k0_semantic_link_count=0` — `legacy_inherited_no_k0_link`
- `B2-T` v3 — 数学营日程能否当报名通知 — report `LEG-B2-T@3` — `k0_semantic_link_count=0` — `legacy_inherited_no_k0_link`

## Validation

- Found exactly 22 missing evidence_status records, expected 22.
- Found exactly 13 inherited Claims without K0 semantic links, expected 13.
- All 22 statuses remain `open`: True.
- All source block references resolved: True.
- No production DB write was performed.
- No formal article or round commit was performed.

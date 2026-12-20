# K000001 Review

## 0. 独立首读理解（在打开 Research 稿前）

我先完整通读了本轮原始 thread `TI-04B392185D`，并完整读取 K0 地基文件 `k0_semantic_records.json`（269 条）、`k0_claims.json`（39 条）、`k0_claim_reports_manifest.json`（39 个当前报告映射）、`k0_claim_history.json`（86 个历史 Claim 版本与 86 个报告版本）以及分类快照。此节写在打开本轮 Research 稿之前，保持首读判断独立。

原始 thread 极短，标题是“今年高考，想读数学”，核心问题是大连理工数学保研率和教师团队。5 条已采评论给出三类信息。第一，华罗庚班、强基班和普班的保研率口径，评论者给出去年普班约15%、华班30人和强基20人全保、学院合计37%，并据此估通过高考进入数学的大致35%。这只是匿名评论者的回忆/计算，年份、分母、班级流动与官方统计都未核，不能直接当作大工当届概率。第二，教师教学方式与方向评价，评论称多数认真负责、以板书推导为主，计算数学、概率统计金融、偏微分/泛函、几何拓扑、随机优化、控制运筹等方向各有强项。这些是评论者的综合评价，主体、院系、评价样本、具体导师与当前招生阶段均缺失。第三，一名评论者说保研后很多人愿意留本校跟好老师做科研，说明选择可能由导师匹配与科研机会塑造，但不能由意愿叙述推出保研接收或培养质量。

本篇没有作者经历、申请年份、项目/学位、排名、正式招生通知或教师名单。评论没有作者标记，不能认定评论者是大工学生，更不能把不同评论拼成同一人。标题说“今年高考”，但 thread 元数据没有年份，不能将评论中的“去年”对应到具体届次。对学生而言，当前可形成的判断是一个待核的选择问题。大工数学的机会应拆成招生入口（普通班/华罗庚班/强基班）、入学后选拔、推免资格计算、实际名额和最终接收。教师“认真负责”、板书教学和方向强弱需要转换成可验证的课程/科研/导师匹配条件。评论2给出的保研率应回查当届学院官方推免名额、各班人数、强基/华班入选与毕业去向，不能把班级比例平均成个人概率。评论3的方向强项需要区分学校学科声誉、院系实际团队、可进入的导师和本科生可获得的科研训练。

K0 基线的整体理解是，前四篇重点保留了现实过程中的关卡、评价任务、导师支持与容量、时间和选择约束，并把作者陈述、评论传闻、研究者推断分层。后续记录又把这些机制扩展到跨校申请、考研准备、科研培养、同作者连接、来源生产和低细节评论。对本篇最相关的既有认识是：导师认可不等于正式接收权限（`LEGACY-MC02`），机会必须按初筛、考核、接收、学位/导师通道分层（`LEGACY-MC01`），报名和培养选择还受导师可获得性、方向、学位、城市与个人偏好约束（`LEGACY-MC05`），背景与硬性条件必须保持阶段边界（`LEGACY-MC06`）。这些只是跨篇底座，不能替本篇填入大工的当届事实。

从 K0 269 条语义记录的完整阅读，特别注意到现有基线对“匿名评论保留其陈述但不升级为总体统计”“未知不等于0”“同校同类不能自动合并”“班级/学业/综测排名和分母必须分开”“强项只有在具体任务和主体使用时才进入评价”“实际结果和作者解释要分开”等边界执行较好。本篇评审需要检查 Research 是否把这些边界延续到大工问题，是否遗漏了官方项目/招生材料，是否把评论2的推算当作事实，或把方向声誉代替学生可获得的培养过程。

首读阶段形成的待核问题：

1. “华罗庚班”“强基班”“普班”的保研率是否来自同一届、同一学院、同一推免口径，班级容量和入学后选拔如何影响分母。
2. 评论2所说“强基班20人全保”是强基本科项目、强基转入数学班，还是其他班型，保研资格与正式录取是否被混用。
3. 大工数学当届本科培养和推免通知中，推免资格的成绩、综测、体测、班级/专业排名及名额限制是什么，华班与强基是否有特殊规则。
4. “老师认真负责、纯板书推导”应回查课程安排、教学评价、讨论班、科研训练和导师接收机制，不能用单条评论判断所有教师。
5. 计算、概率统计、金融、偏微分、泛函、几何拓扑、随机优化、控制运筹等方向的官方团队和本科生进入路径是否与评论者所说一致。若只能找到招生宣传，须把宣传与学生实际过程分开。
6. 评论者说很多人愿意留本校，是否是偏好陈述，还是有明确导师接收/科研机会和最终去向证据。

在本节写完并保存后，才进入下一步打开本轮 `research.md`、按 K0 record_id 和相关 Claim 回读 Research 论证及底层证据。

## 1. Research 稿实质复核与修订

### 1.1 保留的判断

Research 对原帖的证据等级处理基本正确。五条评论不能拼成同一自然人，评论2的 15%、30 人、20 人全保、37% 和约35% 都只能作为匿名自报线索，不能直接当当前届次概率。`p01-01-profile`、`p01-02-application-overview`、`p01-07-nanjing-normal`、`p01-11-hit-selection-hypothesis`、`p01-12-other-applications`、`p01-14-support-and-authority`、`p01-17-portfolio-conditions`、`p01-31-narrative-and-coverage`、`p01-32-author-candidates`、`p01-34-history-inheritance` 对本篇最有用的边界均得到保持。与本篇最直接的 K0 复用是 `p04-21-practice-capacity` 与 `p04-47-broad-author-key`，它们支持把 ZH-8E4BBE864C / ZH-B559951CF4 作为同一次考研经历处理，也支持不把 ZH-0CDBCB2147 的同键自报升级为独立统计样本。

Research 对官方 2024 华罗庚班新闻页的核心读取也成立。该页确实写明十年来累计培养 204 名学生，并写有“204名毕业生均保送攻读研究生”，同时给出 13 名博士后/研究人员、56 名企业就业、56 名博士在读、79 名硕士在读等去向分解，且说明班级采用大一第一学期末首次选拔、每学年末滚动淘汰和联合科研指导。这里的“204/204”只能描述华罗庚班十年累计毕业生，不能外推到数学科学学院全院、高考进入数学类的普通班，或当前届次。

### 1.2 需要改写或补充的判断

1. **应加入最新官方入口，而不能只停留在 2025 页面。** 学院本科通知目录目前列出 2026 年华罗庚班和数学与应用数学强基班的选拔、滚动公示，以及 2026 年推荐免试拟推免结果公示。它们证明当届数据和班级名单存在可回查入口。附件下载在本次环境被验证码页面阻断，因此没有擅自计数。Research 应把“尚不能确认全院率”改写为“已有逐届官方公示入口，但附件名单和班型分母尚未完成回读”，并给出最新页面的发布日期和附件名称。入口如下。
   - 2026 华罗庚班选拔公示 `https://math.dlut.edu.cn/info/1024/103102.htm`
   - 2026 数学与应用数学强基班选拔公示 `https://math.dlut.edu.cn/info/1024/103112.htm`
   - 2026 华罗庚班滚动公示 `https://math.dlut.edu.cn/info/1024/106212.htm`
   - 2026 数学与应用数学强基班滚动公示 `https://math.dlut.edu.cn/info/1024/106202.htm`
   - 2026 推荐优秀应届本科生拟推免结果公示，学院通知目录链接至 `wbnewsid=100431`。

2. **必须明确区分华罗庚班与数学与应用数学强基班。** 学院通知目录把两者分别列为选拔和滚动公示。评论2把“华罗庚班30人、强基班20人全保”放在同一推算中，但没有证明两班互斥、人数对应同一届或“全保”指取得校内资格还是最终去向。Research 已指出口径缺失，还应显式写出两班不能合并计数，直到读到同届名单和规则。

3. **补入本科培养结构，直接回应高考考生的选择。** 学院“专业介绍”官方页面说明数学类大类修业4年，前1.5年按大类进行通识教育，之后按“志愿优先”进行数学与应用数学、信息与计算科学的专业分流，后2.5年按专业培养；华罗庚班课程兼顾两个专业。这个信息比“方向强”更能影响作者的实际选择，应加入决策含义。官方入口是 `https://math.dlut.edu.cn/bksjy/zyjs.htm`。

4. **教师团队可以先核实组织和名单，再评价质量。** 官方师资信息页列出数学研究所、计算科学研究所、统计与金融研究所、应用数学研究所、运筹学与控制论研究所等组织，并提供教师名单。官方师资概况页给出学院 111 名教职员工、97 名专任教师、44 名教授和 48 名副教授等组织规模。它们能支持“存在对应研究组织和可回查教师名单”，不能支持“老师大部分认真负责”、导师一定收本科生或方向对个人适配。应把评论3的方向名词与这些研究所作为核查入口，而不是把评论3改写成官方学科排名。

5. **官方页面的证据层需写清。** 华罗庚班十年新闻和拔尖班介绍页是学院官方宣传/培养介绍，能支持项目设置、课程和去向自报，仍不等同第三方核验的全院保研率或个体培养效果。2025 拟推免名单页和 2025 接收章程页目前只读到附件入口，未读附件正文，Research 不应从“有公示页面”推出名单人数或章程细则。

6. **“教师团队”问题还缺实际评价机制。** 仅有教师姓名和研究所不能回答本科生能否进入实验室、导师是否带本科生、名额、课程是否每年开设、科研训练如何分配。后续应按“研究所—教师—近年课程—本科科研入口—导师容量—毕业去向”核查。若只有宣传性描述，应保持开放，不用“强在”替学生下结论。

### 1.3 对高考考生的修订后行动含义

- 先确认自己申请的是数学类大类、强基计划还是其他入口，不能把入学后选拔班当成高考自动获得的班级。
- 对华罗庚班和强基班分别追问首次选拔时间、滚动/退出规则、班级人数和推免口径；把“取得本校推免资格”和“最终被研究生项目接收”分开。
- 核对前1.5年大类培养和后2.5年专业分流是否符合自己的方向目标，尤其是希望计算、概率统计金融或纯数学方向的学生。
- 从官方师资名单建立短名单，再问本科科研入口、实际导师容量、课程连续性和学生可见的培养结果；不要把匿名评论的方向列表或“很多人愿意留本校”当成个人机会。

## 2. 本轮实际回读的 K0 记录与 Claim

完整读取了 269 条 K0 semantic records。与本篇 Research 判断实际直接核对的记录为：

- 直接原帖与申请过程边界：`p01-01-profile`, `p01-02-application-overview`, `p01-03-shandong-early-support`, `p01-04-shandong-first-rejection`, `p01-05-shandong-return`, `p01-06-xidian`, `p01-07-nanjing-normal`, `p01-08-chongqing`, `p01-09-shanghai`, `p01-10-hefei`, `p01-11-hit-weihai-process`, `p01-12-hit-selection-hypothesis`, `p01-13-other-applications`, `p01-14-support-and-authority`, `p01-15-signal-conversion`, `p01-16-feedback-learning`, `p01-17-portfolio-conditions`, `p01-18-ethics-and-exit`, `p01-19-timing`, `p01-20-confirmation-content`, `p01-21-pressure`, `p01-22-comment-success`, `p01-23-question-degree`, `p01-24-question-contact-before-entry`, `p01-25-question-registration`, `p01-26-question-rank`, `p01-27-question-advisor-match`, `p01-28-question-nuaa`, `p01-29-question-preparation`, `p01-30-question-hit-threshold`, `p01-31-narrative-and-coverage`, `p01-32-author-candidates`, `p01-33-extra-hit-comment`, `p01-34-history-inheritance`。
- 跨篇同作者、来源与准备边界：`p02-01-family`, `p02-02-background-degree`, `p02-03-funnel`, `p02-12-rejections`, `p02-13-no-prepush`, `p02-14-materials`, `p02-20-source-selection`, `p02-21-sale-list`, `p02-28-event-time`, `p02-29-knowledge-continuity`, `p04-21-practice-capacity`, `p04-47-broad-author-key`, `p07-09-source-relationship-and-coverage`, `p08-12-source-coverage-and-time`, `p09-08-series-and-coverage-boundaries`, `p13-01-notice-object-and-source`, `p13-02-routes-quota-transfer`, `p13-03-cohort-rank-conditions`, `p13-04-application-receipt`, `p13-05-planned-assessment`。
- 其余 K0 记录也已连续读取并保留其 evidence_status、source_blocks、categories 和 data，未将与本篇无关的准备、培养或争议案例伪装成大工证据。

逐条完整读取的 269 个 record_id 清单已由 `input/k0_semantic_records.json` 保留。本轮完整读取的 39 个 current Claim 为：`A-ADVISOR`, `A-APPLICATION-RECEIPT`, `A-AWARD`, `A-AWARD-RECOGNITION`, `A-COURSE-ACCESS`, `A-CULTIVATION-OPTIONS`, `A-DEGREE-CHANNELS`, `A-ENGLISH`, `A-ENGLISH-SUBMISSION`, `A-FUNDING-SCHEDULE`, `A-GROUP-TRIAL`, `A-INTERVIEW-SCOPE`, `A-LOCAL-DESTINATION-CONDITION`, `A-LOCAL-ELIGIBILITY`, `A-OFFER-CHECK`, `A-PRACTICE-PERMISSION`, `A-PROGRAM-EXAM-ROUTES`, `A-RANK-ENTRY`, `A-RECOMMENDER-DELIVERY`, `A-SCHEDULE`, `A-SUMMER-RIGHTS`, `A-SYSTEM-DEADLINES`, `A-TRANSCRIPT-VERSIONS`, `A-WORK-OFFER`, `B1.1.1`, `B1.2.7`, `B1.3.5`, `B2-H`, `B2-I`, `B2-J`, `B2-M`, `B2-P`, `B2-T`, `LEGACY-MC01`, `LEGACY-MC02`, `LEGACY-MC03`, `LEGACY-MC04`, `LEGACY-MC05`, `LEGACY-MC06`。相关报告按版本回读：`LEG-A-COURSE-ACCESS@1`, `LEG-A-ADVISOR@6`, `LEG-LEGACY-MC02@2`, `LEG-LEGACY-MC05@2`。

## 3. Review 结论

Research 的主判断可以保留，但必须补上最新官方入口、数学类专业分流结构、两个拔尖班的明确分离和教师组织/名单入口。评论2的数字仍保持 open，不能升级成正式 Claim。没有足够依据新建 current Claim，也没有修改既有 Claim。新增报告只作为本轮复核与后续核验入口，不作为“大工保研率”定论。

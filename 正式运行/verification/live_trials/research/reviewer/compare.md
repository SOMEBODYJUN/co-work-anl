# 独立知识对照 · 先找出竞争者如何进入算式

本组8项原语义均已读，回看base:0、1、35、81、111的交接及有关推断。按综测、资格、竞赛、班型、普通班、排名、学术专长及旧ID检索，研究台 published 为空。现行判断和同题原件有四处值得推进。

## 推免计分改变的是谁和谁的距离

[claim:base:A-AWARD-RECOGNITION@5] [report:base:LEG-A-AWARD-RECOGNITION@4] 已说靠近边界时加分能换位。但回原串 [src:TI-6FE6314D3B:comment-0004#text:0001]，8分按20%折1.6分属自述，通过35的总加分无法判去掉它还能否入围。相邻评论说只能同档加分 [src:TI-6FE6314D3B:comment-0003#text:0001]，未证实为同一学校。同一人有无获奖和同一奖计多少分之外，还得看**谁的得分决定每一分的价值**。

[semantic:base:0:p06-20-conditional-score-comparison] 的算术已正确，新增结论是若原帖所报前31为唯一次序、两人即末席和紧后、无同分者和名单变动，仅移除末席10分，其余不动就足以让前者失去首轮席位、后者递至31。把两人的原绩点理解为四舍五入五位数，真实差的扰动上限0.000010，对综合分最多影响0.0000095，小于已算优势0.000088；只靠原输入这一级精度难逆转，但按总分三位先排会并列。原文第30冲突照录，不能把绩点第30和综合第32混成同一排名，也不把10分解释为竞赛。查“南开数学科学学院 2027 推免 拟推荐名单 公示 复议 细则”，由本科生培养目录读到 https://math.nankai.edu.cn/2026/0906/c34390a601904/page.htm ，网页发布和落款2026-09-06，附件写2023级，正文公示期却写2025年9月7–9日，明确有放弃顺延可能。https://math.nankai.edu.cn/2026/0905/c34390a601884/page.htm 另有报名各项成绩公示。两页共四附件均无法展开。https://math.nankai.edu.cn/2023/0915/c34390a534137/page.htm 旧细则是平均学分绩95%与百分制综素5%，同类竞赛只按最高，列复议办法，无法单凭它确认2023级绩点制的折除25、排序精度与最终名单。若前面有人退出且顺延，换位仍成立，失去最终资格的解释会改变。

[semantic:base:35:K000035-local-ranking-formula-95-5] 以本组最高作分母。若绩点第一4.42的专长是零，落后d绩点者的专长份额须超过19d/4.42。只要分母会随审核改变，**第三人获补认即使自己追不上，也能压低两位边缘者之间的专长差**。固定权重乘原分的计分不产生这种影响。未发现本人口述所在院系或届别的可靠对应。

为查是否真有这类规则，检索“数学与统计学院 学术专长 最高 绩点 推免”及“site:ncwu.edu.cn 数学与统计学院 2027 推免 2026”。华北水利水电大学数统2025-09-02公布的2026年推免实施细则明确适用学院2022级，https://www2.ncwu.edu.cn/__local/2/53/6F/5E130216E2C748F6BB7B89EE777_9F93BF72_5263A.pdf 第2–7页。体测、学业和外语等要求在先。原始综合分=90×学分绩点/本专业最高绩点+10×学术专长成果分/本专业最高专长分，竞赛按级别、证书顺序等折算。先分专业排固定指标，落选者转按个人原始分/本专业固定指标末席分×100在所属专业类别争剩余指标，数学与应用数学和信息与计算科学同属数学类。其余全院按二次成绩取前两名候补。对同类两专业竞争者，原始分较低者只要离自己专业末席的**相对差**更小，反可居前。也就是说，末席分母本身是行动所需资料。该案只是独立制度对照，没有可靠依据把匿名数统帖归校，且90/10不同于帖中95/5。2027年另查 https://www2.ncwu.edu.cn/shuxue/info/1113/4991.htm 、https://www2.ncwu.edu.cn/shuxue/info/1113/4997.htm 、https://www2.ncwu.edu.cn/shuxue/info/1113/5052.htm ，9月8日审核答辩、9月9–11日认定公示和9月12日拟推荐名单页面可核，细则及名单正文未展开，竞赛统计附件要求验证码，不能继承上届系数或倒推个人名次。

下一次计算以报出的南开二人为唯一实测分值对，区分先舍入输入、后舍入总分和假设性去掉分数。另做纯假设的归一化压力测试，在原始分和专业末席分构成的两专业可行比较中固定学生成绩、只改变分母；对照固定分母时能否换位。零分母、同分和缺少人数时不填分、不认定实际接收。公式实验不统计成功率。

## 先决定能否参评，再决定席位

[claim:base:A-LOCAL-ELIGIBILITY@7] [report:base:LEG-A-LOCAL-ELIGIBILITY@6] 的六条底层原串均回读。旧版内嵌“两个来源”与实际增补数不符，且[semantic:base:0:p06-16-eligibility-conditions-and-substitute]已纠正 [src:XH-9455D293E6#text:0001] 中34是名额，排名第30，后续复试第11属另一榜，性别不详。本人先报专利几乎人人有加分，国二决赛准备和雅思补考有重合，6.5再到7才自认消除资格障碍。与 [src:ZH-9E0BC28991#text:0001] 自称规则变化后8月雅思无位、英语未过无参评资格相比，语言替代的用处来自剩余可考轮次、出分和认可时间。另有化学申请者把竞赛和外校申请挤在一起而两营获优营，9月才拿资格 [src:ZH-9D3A7C5B82#text:0001]，没有证据支持一概少打比赛或一概转投语言。风险在于留给不可由排名替代的条件的窗口是否足够。

[semantic:base:0:p06-04-local-ranking-sequence] 的三席第四来自他人加分后的自述；2021年另文 [src:XH-46433E12F2#text:0001] 是本人论文被排除、省二未到门槛也成三席第四，需追回的是不同证据。前者查同轮名单最后认可及排名版本，后者查本人的资格目录、公布日、适用年与补救窗口。不能叠成同一人两次失分。认真修正首读“耗尽一名余量”的条件，只在前后名次同一候选池且与最终三席可比时才可算。FD947的尝试失败有自述 [semantic:base:0:p11-05-fd947-gpa-comprehensive-gate]，无法反填何种加分。另有人签预接收次日得知本校无位，当日启动调研过的备选并后来通过复试 [src:XH-FD3D463485#text:0002] [src:XH-FD3D463485#text:0003]；与只得到补救机会 [src:ZH-BC329DF30F#text:0001] 、9月中旬才得知名额后留校 [src:XH-409ADE5E25#text:0001] 区别。6/35是成绩位次线索，[semantic:base:0:p01-26-question-rank] 和 [semantic:base:0:p06-15-common-prerequisite] 已支持本校有资格后面临多个接收选择，不能换成绩点。同账号查回包括不同学科、年份的文章，未找到可配对的分数凭证。

## 分母还会在招生入口和培养分流间改变

[claim:base:C-000001@2] [report:base:R-000002@2] [report:base:R-000001@1] 及 [semantic:base:1:K000001-dlut-rate-and-track-open] 回查大工 https://math.dlut.edu.cn/info/1441/25171.htm ，204名毕业生均保送、首次选拔与滚动淘汰为十年培养侧报告。2026年两班分列2023、2024级滚动公示 https://math.dlut.edu.cn/info/1024/106212.htm 及 https://math.dlut.edu.cn/info/1024/106202.htm 。加上首读2021年非数学类预备学员通道，按高考数学入学者计算时要剔除转入者在毕业分子分母中的贡献，再补回转出者及其相应结果。只删录取时强基人数也可能失配，回原文 [src:XH-61D405A401#text:0001] [src:TI-4FBCBC604D#text:0001] 正有此风险。若原班型人数变但无跨入口流动，院总体未必受影响，班内结果仍变。这比一律停止比较更有信息。

## 与同伴和港新申请的关系

[semantic:base:81:dorm-peer-support-six-success-source-boundary-open] 的六人成功故事和 [src:XH-46433E12F2#text:0002] 失位后分享资料可共存。后者帮助发生在失位之后，纵能支持后来准备也不能回头解释前一次名次。查“湖南师范大学 生物科学 6人 寝室 复旦 华中科技 国科大”得 https://news.ifeng.com/c/8xmRlHJwdeI 相似报道，为同事件候选，不能增加案例。2018级另一次新闻不可拼入。

[semantic:base:111:111-extreme-overseas-application-and-transcript-constraint-open] 中“入学后放弃”超出题主“放弃保研入学” [src:XH-09EAC7BC9E#text:0002]，先留是否注册未定。[claim:base:A-TRANSCRIPT-VERSIONS@3] [report:base:LEG-A-TRANSCRIPT-VERSIONS@2] 所据 [src:ZH-B9A2DA058E#text:0001] 限国内项目。查“HKUST 2027 MSc AI latest transcript CHSI”与“HKU MSc CS 2027 supporting documents”。港科大一年制AI 2027秋两轮12月1日、3月1日，另有本科专业或相关工作要求 https://prog-crs.hkust.edu.hk/pgprog/2027-28/msc-ai 。未毕业者交最新成绩单 https://fytgs.hkust.edu.hk/admissions/Admission-to-Hong-Kong-Campus/submitting-an-application/documents-required 。内地本科录取后，学位验证与最终成绩单两件分开，后者可由校级部门安全平台直送或学信网直送成绩验证，期限按录取信或清单 https://fytgs.hkust.edu.hk/admissions/Admission-to-Hong-Kong-Campus/after-getting-an-offer/submitting-official-documents 。https://seng.hkust.edu.hk/academics/taught-postgraduate/offer-fall 明示2027秋工学院MSc不许双重注册。港大CS 2027/28 https://master.cds.hku.hk/msccs/about/msc-in-computer-science-application-procedure-2027-28/ 允许暂交在读成绩单，均分证明另列。由此，拿不到特定“出国版”时应具体问能否按要求核发及直送所需成绩或配合验证。有毕业纸件不自动等于能直送，旧均分证明不自动成为成绩单，不能凭限制推断必须间隔一年，也不能把例校当本人申报校。

# 主审已独立核到的证据

本文件记录本次审查实际动作和可引用证据，不替代最终报告。当前原件只读。

## 输入与结构

输入ZIP SHA256：26c73fe757130bfc078174fa1ca51706ea669ded69afeaeab51a791aa1d66d46。32,166,149字节，3,176 ZIP条目（含目录），解压149,239,079字节。SNAPSHOT标示仓库提交2c8b71d7191aad318ff9a8003a55bee749741953。2,844个仓库文件的大小及SHA均符合FILES.csv。

全量程序检查：1,386 JSON，252 JSONL，500 CSV，88 PSV，8 TSV，221 Python AST，两个SQLite quick_check。原文2,234篇，采集评论6,254条。根扫描器一度用str.splitlines拆JSONL，被原文内Unicode分隔符误分行；改为LF分隔后全部通过。这是本次扫描器问题，不是原包损坏。

根入口、两线报告、当前技术断点、认知01/02、READING_REVIEW已读。历史101台账和历史选录由第一批背景代理逐文件扫描及问题定位，不宣称所有历史原文逐句重读。

## A数字与边界

主审直接读analysis/main_v9/holdout_comparison.json：完整23篇112项，P94/I109/M0 106/extra110/M1 110/M2 112。I→M2多3项2篇，extra/M1→M2各多2项2篇。M2累计区间2243.618秒/extra1040.431秒=约2.16。不同角色与输出细节及预算不一致，且P/I本来均独立首读，不能按94→109说独立性的效果。

主审读protocol/READER_ENTRY、CONTEXT、READING_CONTRACT、EXPERIMENT、FUSION_CONTRACT。共同背景确实明确提供了研究目标、历史认识及教学例，当前答案隔离。不可泛称本批代理没有继承任何认知。协议说明不限单一主题、第一阶段给全文而检索单列，因此材料覆盖问题要解释成目标能力范围未充分测到，不能将通用语言试验直接判为无效。

## 主审回读的面试联读来源

XH-BEDDBBA115全文：自述第一/学生助理经历与备考建议和推广同在；提倡引导熟悉话题，不证明本人用了此策略或因此排名第一。ZH-2A2362F913全文：说想动力系统→被问分析/课程→自己选旋转例→性质证明→时间到仍优秀。XH-73E5D2F5F5全文及30采集评论：考官明确引用『你说过你学过矩阵不等式』，作者忘记、描述并致歉；内积范数追问另属一问。评论中有多种解释和其他人经历，不能替本人填原因。ZH-2864BF9523全文：专业自述抽到准备过题，英语按关键词重组准备内容；这不是主动设定下一问的同一机制。可提出展示如何影响追问的研究问题，尚无录取增益估计。

## B实际代码与原文

已全文读semantic/review.py、attendance/compare.py、continuation/interaction_next/assemble_next.py。review注释及测量文字说多项同源只计一次；attendance.frame却仅按application_id连接。enrich.top3只接受含斜杠的rank表达，百分位约数与单独绝对名次未并用。

主审全文回读ZH-B8404EDAE7：预推表9项，5项有入口。其中自所一项、浙计一项，各自一次。同一原表同时支持AP009与M02:07-0011、AP011与M02:07-0013两对别名；不能当四项申请。主审读第一批duplicate_evidence及ordinal_evidence；仍交第二批独立核语义和计算。

主审读B REPORT、RESUME、TECHNICAL_STATUS、MEASUREMENTS、final_joint/RESULTS、final_decision/RESULTS、final_conditions/RESULTS、grouped_factor_followup/RESULTS与CHALLENGE、schedule_conflict/RESULTS、home_recommendation/RANKING、naming_selection/RESULTS、naming_transfer/RESULTS、joint_decision/RESULTS等全文。

## 主审实际重放

独立新目录运行final_joint/replay.py、final_decision/evaluate.py、final_conditions/evaluate.py，22份输出与原存逐字节一致。final_conditions/check.py第二算法：313组、262688次组内可行补全、48个成绩组合通过。这是本次独立执行与数值核对，不能等同独立语义编码。见diagnostics/root_replay/replay_summary.json。

## 官方材料抽查

本次打开官方西南林大2027拟推荐名单页面（2026-09-09），正文确称261名，表提供各组名次及跳过原因；2026页面确称184名。上工程机汽2027 PDF有24拟推荐及8候补及两CET栏。南开软件2027页可访问，正文条件未由搜索阅读器完整呈现，故不能把这次打开该页说成独立重新核过所有英语条款。

官方抽查不替代全部公开表逐行重建。原包保存去身份化输入和下载重建程序，并未保存所有原始名册；本次数值重放使用其输入。该限制须在最终证据范围写清。

## 第二批期间主审回查

重读B REPORT及final_joint/final_decision/final_conditions完整报告与决策损失函数。独立定位ZH-E3D4B25BB8东南与上交、ZH-D0F494F9CA南大CS、ZH-E377375A22华为候补第一、ZH-1339832528山大候补第三及结尾通知。E3为长文，主审定向读取相关完整事件段，并未此处宣称22,665字全篇通读；第二批席记录其全文覆盖。

E3原文确证入营后PPT模板、老师看稿和先试讲；最后中位优营且作者称第一个offer。作者说夏营与预推合二为一，表列预推；不能把summer标签机械纠成单一pre。J17的晚间出场顺序窗口仍是1天，不等于入营到考核只留1天。D0南大CS原文紧随准备叙述即写提前交卷、挂了。

候补三个对照保留为作者自述与跨专题压力测试：南开第一后来补到、华为工程博士第一未补到、山大第三后来接到电话。不是同队列同年总体概率，未判第一次候补时即知道回顾名次，未修改原留出。原final_decision也未宣称可据前三放弃另一项。

已阅读第二批math_use的findings.json及J17_relation.json，核对输入、诊断与不变的来源族等权界。已读其单模块记录不完整与非独立新人物范围；下一批综合须保留这些限定。

## 最终综合核对

主审全文读完八席最终报告，按第三批裁决改正主帖与评论主体、未明上午下午及撞期先于候补的顺序。原件内final_decision/evaluate.py锁位函数和结果文字已定向对照；原0–48范围保留，残余时间按明确假设说明。择导/实习对照原文ZH-6B914725D8与ZH-E815385590相关段落已亲自读核，保留“好像”与本人已咨询的不同证据状态。下一轮任务已同步修正消费者路径、脚本写回目录、首读隔离与连续有效段的共同时间。

最终对原仓库2,844份逐件复算SHA，无文件变化、无额外文件。最终评审与下一轮任务是本次交付；未开启新的A/B研究实验。

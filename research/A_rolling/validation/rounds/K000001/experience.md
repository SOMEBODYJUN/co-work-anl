# K000001 Research 实际执行与经验

## 本席阅读

- 完整首读：packets/research/context.md（共同、正式角色、研究指南）；模块DATA_TOOLS.md；input.json；input/thread.md；用于核元数据的input/thread.json；input/previous.json；input/categories.json全部20类全字段；input/previous/review.md全文。
- 本轮当前材料：标题、正文和5条已采评论共7块，全部有处置记录。没有把元数据的子回复数当成已读回复，也没有把相同昵称键当成可靠账号认证。
- 关联线程完整新读：ZH-0CDBCB2147、ZH-7105968527、ZH-DDEB3F3D24、ZH-D6E893B231、ZH-6042FFE381、ZH-14CB9993FB、ZH-F000228C4B、ZH-D685DBC631。D6/6042均标题+10正文块；14CB为标题+11正文块。关联线程未见已采评论，不补平台无评论。
- 关联底层定向回查：XH-FA4C548C3A#text:0001、0002、0003、0012、0020，以及XH-FA4C548C3A:comment-0001#text:0001；不冒称本席读完FA4C整条线程。
- 精确旧报告完整新读：LEG-LEGACY-MC05@2、LEG-A-LOCAL-DESTINATION-CONDITION@1；另完整读claim LEGACY-MC05（现行v2）。
- 开放语义完整新读：p06-21-peer-pools-and-unanswered-rules、p08-07-retention-and-notification、p14-05-ecnu-retention-choice，均seq 0。其他semantic搜索结果只作候选，未用搜索片段替其完整论证。
- 未读：K0全部269条底层、7ea3键102篇的全部全文、旧报告全部外部原件。旧Review中的已读范围仅继承，不记为本席新执行。

## 输出预算与补读

首次多个文件合并显示在outer预算下截断；当前7块没有丢失。previous.json单独重读；类别第5类另连第6—10类完整补读，再分批读11—15、16—20。6042完整显示中段截断，随后用block命令完整读0005、0006；14CB先量字符后连续分为0—6999与7000—末尾，全部读完。宽source候选查询有截断，后续按研究问题收窄并完整读取被采用原件，不宣称所有宽查候选已人工全文阅读。

author 7ea3fab4a3303065a189初次返回被截断；再次执行完整查询，原JSON写入research_evidence/author_7ea3_candidates.json，打印全部102个ID。本席只据此确认候选规模及选定对象，未把机器保存等同102篇人工全文阅读。

## 实质研究中的改进

1. 当前评论已经试图按高考入口还原结果，不能只批评它把普通班与特殊班混在一起。应保存作者为何估35%的理由，再指出需要的入口、转入转出和端点证据。
2. “普通班15%”同样是最终群体口径；若学生尚未入学，入学后可进入的华班路径是真实可研究的机会，不应一律删去并只给15%。
3. FA4C的退出到大类记录把静态分层推进到成员流动。本轮没有推定大工也淘汰，而是把会改变结论的具体观测列出来。
4. D6的26与10含“如果只看20%”，不能读成实发名额；人数少不自动等于率低或追名次更难。这是helper提出并由本席回原文采纳的实质纠偏。
5. 同校有研究方向声誉与课程体验的不同评价，不能做正反票数统计。6042补出已获夏营机会后实际试做受挫，任务和反馈比笼统好坏更能说明培养缺口。
6. 同键聚合与内容连接分开：7ea3有102个候选，不合人；a73b实际3篇，结合明确标题链接和2016—2020本科/2019保研等内容相接为同源族。14CB晚写回顾补华班约15/27与后续工作，既不新计人，也不倒填当前年份。
7. 0003与0004共享昵称键只作同来源候选。DDEB跨平台前缀候选内容相容仍不能证明本帖评论者身份，不用一般导师建议补其亲历。
8. 既有MC05能够表达培养选择主线，当前短评只需新增带边界的偏好观察；新建的重点是率与路径，不机械增加两个相近观点。
9. 收口时亲回当前0002，发现“最终班型”容易从分析假设滑成原文已知分母；已实际改论文与建议摘要，明确普班15%、华班30和强基20是否按初始/最终成员统计尚未给。流动机制保留，但按条件写。

## 实际协作

canonical task_name：/root/native_main_run/acceptance_article_01_research/selection_rate_audit。真实spawn成功，fork_turns=none。输入为helpers/research/selection_rate_audit/task.md。helper独立读本篇、分类与材料，围绕比例、分层与旧知识只读查询。已收到真实完成回报，状态completed，并由本席完整读完helpers/research/selection_rate_audit/report.md。另有同目录query_source_rates.json与query_selection_semantic.json两份实际查询结果。没有失败spawn被算作执行完成，也未派更多子agent。

Research采用前亲回D6、当前0002、p06-21及FA4C关键块；helper关于LOCAL-ELIGIBILITY旧稿的其他回读保留为其范围，没有冒称父席新读。

## 交付界限

research.md与drafts/cohort_paths_and_cultivation.md是实质交付；research_evidence保存必要关联全文与检索证据。未访问网络或Library，未改提示词、工具、输入或历史文件，未提交数据库。只做本次引用和语义需要的局部回查；最终整体QA、SHA与bytes由Main/Root处理。


# K000001 Review 实际执行与经验

## 首读顺序与范围

Review先完整阅读packet及内联共同、角色、研究指南，再读input.json、当前thread.md的标题/正文/五条已采评论、20类快照和previous.json。DATA_TOOLS全文亦已读。随后先写review.md第一节，才查询协作状态、派helper及打开当前Research与drafts。本节是Review新增记录，上面的Research记录保留原席语境，二者不互相冒充。

Review本人完整读取四份旧报告：LEG-LEGACY-MC05@2、LEG-A-LOCAL-DESTINATION-CONDITION@1、LEG-LEGACY-MC04@3、LEG-B1.2.7@2；读claim LEGACY-MC05@2；读p06-21与p08-07两条完整semantic（seq 0）。完整回读九条关联线程：FA4C（21正文+10已采评论），D6、6042（各10正文），14CB（11正文），0CDB、710、DDEB（各1正文），F000（4正文）、D685（2正文）。来源文件、确切ID及采用范围详见review.md和review_evidence/reading_inventory.json。

原文之外的Research、草稿、Research经验和两席helper报告全部完整读过。未重复亲读K0全部269条、旧报告的全部底层、宽作者键102篇全文或外部政策原件；这些不计Review的新阅读。thread.json仅检查结构，不把机器JSON载入算重复人工全文。

## 输出截断的实际处理

首次类别0—3与previous并行输出有外层截断，补读CAT-000004全文和previous开头1—150行。类别8—13与DATA_TOOLS并行时，输出内有缺口且另一项省略；随后完整单读CAT-000011/000012和DATA_TOOLS。其余类别连续完整读取。当前7块从最初读取即完整。九篇关联线程和四份报告先以只读命令保存，再逐文件/合适小批全文显示，未留下采用内容的未读区段。

## Review带来的净增

1. 精度边界：约35%明示近似；15%/37%显示精度未明。非整数反算只能提示附加假设未齐，不能补学院人数，也不能自行确认其余两个都是约数。
2. 交叉条件：入口群体在某班内的结果率不自动等于该班全体结果率；入口、班型及结果交叉表是实际缺口。退出者须按定义追结果，不自动删除或当失败。
3. 正面推进：在明确假设排除小部分全成功者时，入口群体率低于学院率有可能；这保留评论35%推理的可理解部分，但不认证具体数值。
4. 补完培养后续：6042/14CB同人的2020续博意愿、2022年5月名额提醒后启动求职、科研写作感受和后来已工作，为MC05新增观察。支持已交付、下一阶段容量、个人任务接受度分别保存；原摘要足够，不为该主线另立观点。
5. 复用裁决：亲读MC04@3、MC05@2、B1.2.7@2后，与独立helper一致认为本轮新增的是入口/班型率/高考决策的联合认识，合理新建一条；K0南开退出事件只被再利用，不重复创建。
6. Research经验第2条中的“最终群体口径”，按其第9条自纠与本次定稿统一收紧为“是否初始或最终成员未明”。Review保留原经验文字以显示历史过程，没有把该早期措辞当最终已知事实。

## 真实协作

Review真实helper：/root/native_main_run/acceptance_article_01_review/knowledge_reuse_audit，fork_turns=none，输入helpers/review/knowledge_reuse_audit/task.md，产物同目录report.md，状态completed，已收到真实完成回报并完整读其报告。它未读Research/drafts/正式review，只作独立旧知识复用审计。它完整读的9份报告中，父Review亲读并采用范围比较的是MC04@3、MC05@2、B1.2.7@2；其余六份及厦大底层不冒称父席已读。更详细查询范围见helper报告。

## 实际交付

review.md保留独立首读并记录最终裁决。decision.json为1类修订、1报告、1新观点、4观察、4开放语义、1互补关系。完整定稿为reports/cohort_paths_and_cultivation.md；原drafts文件未改。review_evidence仅存只读查询返回和实际阅读清单。

研究、重要关联、必要引用和语义增量完成即收口；未联网、访问Library、改输入/提示词/工具或提交数据库。未执行最终整体QA或交付物SHA/bytes计算，这些由Main/Root完成。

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

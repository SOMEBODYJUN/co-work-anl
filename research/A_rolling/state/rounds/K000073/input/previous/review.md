# K000072 Review checkpoint

## 独立首读

我先独立通读了本轮完整输入 `input.json`、`input/thread.md` 和 `input/thread.json`，以及 `categories_index.json` 的全部 20 类。线程 `WE-78ACD6EBDE` 是一条微博 article，`year=null`、`author_key_hash=null`，含标题、正文和 11 条评论共 13 个 source block。主帖标题 `[src:WE-78ACD6EBDE#title:0001]` 与正文 `[src:WE-78ACD6EBDE#text:0001]` 都指向一篇新京报式采访转述，评论没有可核验身份、原始材料或王虹本人后续经历。

正文报告三个北大数学科学学院教师曾为王虹赴法留学写推荐信，并转述前院长陈大岳称她具备保研资格、计划出国而未参加保研。它还报道王虹获得 2011 届优秀毕业生称号，记者声称看过 2011 年 7 月 4 日表彰决定，并给出 269 名本硕博毕业生中 49 名获称号的数字。报道中的“知情人士”、院长引语和记者所称文件均属于媒体载荷，当前输入没有表彰原件、推荐信、毕业照、推免申请/名额记录、海外项目申请或录取/入学记录。被报道的网络传言（绩点末位、数学系不给写信、未参加合照、地空系代写）仍只是传言。

11 条评论逐条阅读为读者评价、猜测、追问和泛化，涉及“未保研较好”、导师权力、假消息、毕业照、推荐信一般性判断、挫折感和民族身份，未增加王虹的独立事实。因此本篇目前可保存报道层的荣誉、教师推荐动作、被报道的保研资格和出国选择状态，不能推成学校规则、具体成绩排序、推荐信效果、海外录取或个人因果。

## 首读锚点

- 主帖：`WE-78ACD6EBDE#title:0001`、`WE-78ACD6EBDE#text:0001`
- 评论：`WE-78ACD6EBDE:comment-0001#text:0001` 至 `WE-78ACD6EBDE:comment-0011#text:0001`
- 相关类别：完整索引已读，现阶段最相关的是 CAT-000001、CAT-000002、CAT-000003、CAT-000006、CAT-000008、CAT-000012。


## 研究稿核对与独立裁决

在首读检查点后，我打开并核对了本轮 `research.md`。Research 正确地把这条材料界定为新闻式采访转述和评论传播，保留了荣誉、教师推荐动作、报道中关于保研资格和出国路径的状态，同时把表彰原件、推免细则、保研申请/名额、推荐信交付对象、海外项目录取和最终去向列为未知。它没有把评论猜测写成事实，也没有把“计划出国者通常不参加保研”扩大为北大正式规则。

两个当前主帖 block 的支撑范围需要分开写清。标题块 `[src:WE-78ACD6EBDE#title:0001]` 直接呈现 2011 届优秀毕业生和三位北大数院教师写推荐信的报道主题，但其中的“保研等传闻”不是资格认定，也没有独立给出出国选择过程。正文块 `[src:WE-78ACD6EBDE#text:0001]` 承载记者转述的四个属性，包括优秀毕业生、三位教师为赴法留学写信、陈大岳所述“具备保研资格”、以及计划出国而未参加保研。两块合在一起足以保存一条报道层 semantic 记录，不能把标题或正文当作官方原件或王虹本人完整自述。

“具备保研资格”只说明被报道的资格判断，不能替代正式资格认定、名额通知或已经提交保研申请。“教师写过推荐信”只说明报道中的推荐动作，不能推出信件实际交付、海外项目录取或完成入学。报道中的 269 名本硕博毕业生和 49 名优秀毕业生数字也仍是记者声称看到表彰决定后的报道数字，表彰决定本身没有随本轮输入提供。评论 0001 至 0011 没有增加任何独立事实、时间、项目或结果。

Research 另行回查的关键词没有发现与“王虹”相同主体或同一事件的旧 semantic。`推荐信` 命中的旧记录属于其他人物和经历，不能合并。上一轮 K000071 的海文数学二机构宣传是不同人物、不同事件和不同来源生产目的，不能判 duplicate。

本轮 packet 未提供 `input/k0_semantic_records.json`、`input/k0_claims.json` 或 K0 报告清单，因此没有可虚构的 K0 `record_id` 或 Claim ID。当前实际核对的是本轮唯一候选 semantic ID 及其两个主帖 source block。

## 首次与第二次 Research 诊断的保留

- 首次 Research seat 在 Review 前被中止。`diagnostics/first_attempt_research.md` 是 3244 字节、marker 为 1/0 的部分产物，`root_cause.md` 与 `root_cause.json` 记录了该状态。它只作为诊断留存，没有被本次 Review 当作研究稿。
- 第二次 fresh seat 只留下 `diagnostics/second_attempt_bootstrap_research.md` 的 228 字节 bootstrap，约 150 秒没有 staged append 后中止。`second_attempt_root_cause.md` 与 `second_attempt_root_cause.json` 记录了 marker 为 1/0、尚未开始研究、没有 Review 或 decision 的事实。它也没有被复用。
- 当前第三次 Research 产物是根目录 `research.md`。我核对到 `research-in-progress` 计数为 0、`research-complete` 计数为 1，唯一的 `<!-- research-complete -->` 位于终端 EOF。诊断目录和 packet 均未改写。

## Promotion audit 最终处置

本轮只有一个新 semantic record，`K000072-wanghong-recommendation-choice-open`。我维持 Research 的 `observation` 处置，但这里仍是开放 semantic 记录，不创建正式 `observations` 行。报道来源足以保存一条可复用的荣誉、推荐动作、被报道资格和路径选择线索，证据不足以晋升为北大推免规则、成绩排序、推荐信效果、海外录取或个人因果 Claim。也不修订既有 Claim，不新增报告、类别或 relation。

该记录的 `evidence` 和 `source_blocks` 必须各自恰含且只含两个当前主帖 block。类别只复用 CAT-000001、CAT-000002、CAT-000003、CAT-000006、CAT-000008、CAT-000012。后续应取得 2011 年官方表彰与推免文件、原报道全文或采访记录、推荐信实际交付信息及王虹赴法项目申请/录取/入学记录，分别恢复资格、推荐交付、申请、录取和最终去向关卡。

## 交接

- Research 结论得到实质复核，报道层边界和评论无独立事实的判断成立。
- 本轮净增一条开放 semantic 记录，保留来源生产和资格/路径分层，不把媒体转述升级为制度或结果 Claim。
- Main 可据本轮 `decision.json` 提交，提交前继续保持当前 root `research.md` 的终端 marker 校验，不写入数据库、Git 或 packet。

<!-- review-complete -->

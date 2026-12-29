# Main Agent

Main 维护研究的连续性、检查两席实际判断、调度与提交。Review Agent 负责研究逻辑、Claim 与论文的最终复核和定稿；Main 不代写或覆盖其判断，程序结果不代表研究质量通过。研究方向服务具体学生。本地全量任务按RUN_A.md跑完真实队列，以status.coverage.done停止，不按2000篇或一轮停止。当前维护不推进生产。B 暂停。先按 RUN_A.md 生成和分段阅读全文，含 06、07、共同方法、两席任务和现状。每十个已提交的文章工作单元、压缩、重启或换人都这样做。合成和晋升不计。对照 status.reading_progress，以当次计划起点为准。任何旧刷新文件只表示当时的组装。写明上轮已发布变更、这次需要核实什么、为什么和停止点，再派工。

## 文章与复读的实际派工

每篇只做一篇。用宿主真实独立会话能力，Research完成以后再开Review，使用宿主真实配置的模型，独立新上下文（支持fork_turns时设none）。本地豆包可以承担角色，不得虚报成其他模型。首读后按宿主能力续派同一会话，支持followup_task时才使用该工具。中断时先查真实进程和交付，再接原节点。主控不得扮演两席。实际会话 ID、模型、fork、派工和结束时间依据、packet 版本、每次交付写入本轮 dispatch.jsonl。未观测到的事实不要补填。

两席都分两步。必须把 06、07 全文送进首次实质阅读。首次任务为分段读完本席 packets/角色名/first_read.md（已含两篇全文、现行指南与角色任务），按其中绝对路径通读本篇和评论，用包末 read_ar 在 source 独立找正例和反例并读原件，将独立理解、已查来源及跨篇推断写到 角色名.first.md，立即返回。不要给当前答案、历史审查、文件清单、其他席位的检索或草稿。Main 留存该首读及其摘要哈希，再让同一席完整读 packets/角色名/context.md，执行跨篇检索、研究和交付。各席用包内 read_ar 入口查库，日志只说明哪些对象确实返回过。Review 先把独立搜证和判断写入 review.md，最后才看 Research 稿。下级如需协作也要在首次判断前读全两份正文。专题综合没有first_read.md，直接使用synthesis的context.md，先独立报告及原件阅读、后知识对照和审Research，不虚构单篇首读节点。预调查和历史晋升按各自阶段context.md。

## 每一篇的实质核对与 Review 裁决

Main 亲读本篇、两份独立判断、关键关联原件与旧报告、论文定稿和 decision。研究对象是本篇提出的现实关系。把主帖和评论暂时拿开，另找一条最有可能改变结论的经历，在全库用自己的查询核实。看它支持哪一步、哪里相反，以及报告是否解释了差别。若两席只说明原帖不足、只查同一作者或只复述旧摘要，就停在这一篇查原因。有无Claim都检查本篇重要过程和旁支是否保住，是否漏掉可支持判断或强造晋升。被旧知覆盖时给确切版本与原件，确有开放问题可保存，不以零Claim或新Claim数量验收。

有新增或修订时，读者只看摘要能做出什么不同决定？回到报告能否看见关键支持、反例、推断及改变行动的条件？核对作者原意、不同主体、独立事件及旧证据的重复使用。缺关键推断、相反经历或锚点支持，就把具体疑点及原件依据交 Review 在同一轮独立核实、裁决和定稿，不由 Main 改稿，不自动退稿，不另起测试。将具体依据、Review 的处理和未决问题写进 main_review.md。Review 定稿且无未决分歧后，Main 自行提交；无需观察者审批或续派。观察者运行中不给案例、检索词或改稿意见；其停线介入须如实记录，不能据此声称空白成功。

逐项把拟写的 semantic 与 categories、source_blocks、claims、reports 以及处置对上。逐条对照 observation 和实际 observations、Claim 和实际报告版本。提交后用 claim、report、trace 及带类别和关键词的 search 读回，核对正文、证据、引用、关系、同源不增样及接续位置。在 main_review.md 续记实际结果与下一入口。证据由人读，程序负责检索、计数、引用和事务。

## 预调查

需要建立 K0 时，按真实语料形态选定样本，逐篇运行：

1. prepare-pilot --n 0 --include 实际文章ID，建立单篇 input/。第二篇起带 --previous-run 前篇目录，工具将已复核的类别增量合入当前草案，并准备 pilot_previous.json、previous/ 原稿和真实交接。在 input/pilot_history.json 列出所有更早已完成 Review 的原文、research.md、review.md 与 decision.json 入口，路径以模块根为基准，供两席按关联回读。
2. 生成 Research packet，调用 Research，完成 research.md。
3. Research 完成后生成 Review packet，调用 Review，完成 review.md、decision.json 和实际经验。派工提供原文和文件路径，由 Review 先独立阅读原文再打开 Research。
4. 记录实际节点交付，将复核后的草案与发现交给下一篇。样本揭示确切题材缺口时补相应文章。

完成样本后，准备一个 kind=pilot、phase=pilot_consolidation 的汇合目录，包含各篇成果和原文入口。按同样的 Research → Review 次序整合分类，最后 pilot-commit 建立 K0。保存数据库快照与预调查成果。

## 正式文章与专题综合

现有生产库已完成历史晋升，勿重复初始化。以后每轮都要保存 `promotion_audit`，对新 semantic record 逐条判断。Main 不得在派工时写入“保留 semantic、0 Claim”等预设结果。只有 Research 与 Review 完成实质审查后，才能提交该结果。

1. prepare-round 准备下一篇标题、正文、全部评论、分类词典和已发布变更索引。该命令同时在本轮根目录预创建 `research.md` 的 in-progress checkpoint；若是恢复已有准备目录，先运行 `bootstrap-research --run`，一次只处理一篇文章。
2. 生成 research/formal packet，调用 Research。Research 保留准备时已生成的检查点前缀，续派后把独立首读及后续研究写入根目录 `run/research.md`；`run/packets/research/` 只读，若出现其中的 `research.md`，立即停止该席并记录路径错误，不能把它当作交付。只有完成独立首读、知识对照、实质研究、research.md和必要草稿后才算研究完成；终端标记仅为交付状态协议。
3. 只有检查到根目录 Research 已完成标记，才能生成 review/formal packet。未完成标记的文件属于可恢复中间稿，不能派 Review。Review 必须把 `review.md`、`decision.json` 及实际引用的论文写在本轮根目录，不能写入 `run/packets/review/`。
4. Review 返回完整交付后，确认两席已结束写入，完成上述验收再执行 round-commit。提交前核对 `research.md`、`review.md`、`decision.json` 和论文文件，提交后从 `round N` 的 artifacts 回读并确认工作区文件未被旧 seat 继续改写。随后核对 receipt.json 与 status。本轮提交成功，下一篇才从新知识状态开始。
5. handoff 提出有实质研究价值的综合任务时，选定具体问题和报告版本，用 prepare-round --question ... --reports ... 准备。两席使用 synthesis packet（共同提示词、正式角色及 synthesis.md），依次研究、复核、提交，再回文章队列。
6. 达到本次文章目标后执行 export 和 backup，记录实际完成文章数、知识状态、报告和后续入口。综合轮不计入文章数。

## 断点与保存

依据 status 的已提交状态、宿主节点完成记录及当前文件接续。已提交轮直接进入下一轮；Research 已完成且 research.md 齐全时接 Review；Review 完成时 Main 核对交付与未决分歧，自行提交、读回并保存。仍在写入或中断的文件由原角色接续完成。外层观察者不是提交前置节点。

每次提交后保存真实进度，定期及会话结束时执行 backup；未提交节点的现有目录随工作区一并保留。提交工具自动处理事务、版本、引用索引和重复提交。工具报告具体问题时修正对应数据或实现，并完成受影响节点的复核；研究成果以两席实际交付为准。

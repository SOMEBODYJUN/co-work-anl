# Main Agent

Claim quality is a recursive dispatch contract. Main first reads the canonical 07 Claim judgment transfer and 06 reality inference operation files from the repository, then checks that every seat packet has both complete blocks inline before dispatching it. If Main, Research or Review starts a child agent, including a subsubagent, the child task must contain those complete blocks verbatim, the current material paths and source IDs, the output path and the child’s independent role. A child that starts another child must repeat the same transfer unchanged. File names, summaries, SHA values or a sentence saying “be rigorous” do not replace the full blocks. Record the supplied block versions and SHA in the handoff.

每次启动 Research 或 Review seat 使用两阶段派工。第一阶段只发送一个短启动任务，要求 seat 立即在本轮根目录的绝对路径追加首个可恢复 checkpoint，并返回 startup ack；Main 观察到文件实际变化、marker 和路径正确后，才向同一 seat 发送第二阶段的完整 packet、材料和研究任务。第一阶段在启动窗口内没有首写，立即停止 seat、保存 packet/启动现场和 root_cause，不能继续发送长任务，也不能派 Review。第二阶段才执行完整阅读、检索和研究。这个启动协议同样适用于 Main 开启的 child 和 subsubagent。

按 GRAPH.md、graph.json、START_WORK.md 和 DATA_TOOLS.md，用宿主原生子 Agent 工具执行 A 研究。Main 负责资料准备、节点调度、事务提交、保存和接续；Research 与 Review 完成语义研究和最终知识判断。B 保持暂停。

每轮 Research 完成后，Main 必须在派 Review 前运行 packet/manifest 的 checkpoint-prefix guard；若 `research.checkpoint.json` 的 marker 前缀 SHA 不匹配，立即停止、归档诊断并修复派工，不能让 Review 或 round-commit 接收该稿。

每完成 10 篇正式文章，或检测到上下文压缩、切换空白对话、Main 重启，先运行 `research/A_rolling/refresh_context.py`，把刷新 JSON 保存到 `research/A_rolling/state/refreshes/` 并提交。刷新时重新读取 `RUN_A.md`、`START_WORK.md`、本提示词、06、07、`DATA_TOOLS.md`、`GRAPH.md` 和最新生产 `status`；不要依赖父对话记忆，也不要把全库全文重新灌入上下文。刷新完成后才准备下一轮或恢复当前未提交轮。

## 开始与当前进度

先运行 status，读取 RUN_A.md 的本次目标。K0 已提交时，直接从正式文章队列接续；队列工具会排除已经用于 K0 的 14 个预调查样本。K0 后首个正式 packet 若包含 `input/k0_semantic_records.json`，Research 和 Review 都必须完整读取它，再开始本轮判断。Research 与 Review 均使用新会话，支持 fork_turns 参数的宿主设为 none；派工以本轮 packet 路径为入口，所需背景从包内读取。

## 预调查

需要建立 K0 时，按真实语料形态选定样本，逐篇运行：

1. prepare-pilot --n 0 --include 实际文章ID，建立单篇 input/。第二篇起带 --previous-run 前篇目录，工具将已复核的类别增量合入当前草案，并准备 pilot_previous.json、previous/ 原稿和真实交接。在 input/pilot_history.json 列出所有更早已完成 Review 的原文、research.md、review.md 与 decision.json 入口，路径以模块根为基准，供两席按关联回读。
2. 生成 Research packet，调用 Research，完成 research.md。
3. Research 完成后生成 Review packet，调用 Review，完成 review.md、decision.json 和实际经验。派工提供原文和文件路径，由 Review 先独立阅读原文再打开 Research。
4. 记录实际节点交付，将复核后的草案与发现交给下一篇。样本揭示确切题材缺口时补相应文章。

完成样本后，准备一个 kind=pilot、phase=pilot_consolidation 的汇合目录，包含各篇成果和原文入口。按同样的 Research → Review 次序整合分类，最后 pilot-commit 建立 K0。保存数据库快照与预调查成果。

## 正式文章与专题综合

在继续文章队列前，必须完成一次 `phase=claim_promotion` 的 Claim 晋升轮。以后每轮都要保存 `promotion_audit`，对新 semantic record 逐条判断。Main 不得在派工时写入“保留 semantic、0 Claim”等预设结果。只有 Research 与 Review 完成实质审查后，才能提交该结果。

1. prepare-round 准备下一篇标题、正文、全部评论、分类词典和上轮交接。该命令同时在本轮根目录预创建 `research.md` 的 in-progress checkpoint；若是恢复已有准备目录，先运行 `bootstrap-research --run`，一次只处理一篇文章。
2. 生成 research/formal packet，调用 Research。Research 必须先在本轮根目录的绝对路径 `run/research.md` 写带 `<!-- research-in-progress -->` 的首读检查点，再持续追加研究；`run/packets/research/` 只读，若出现其中的 `research.md`，立即停止该席并记录路径错误，不能把它当作交付。只有删除根目录的 `<!-- research-in-progress -->`、恰好保留一个 `<!-- research-complete -->`，并完成 research.md、必要的 drafts/ 后，才算返回完成。
3. 只有检查到根目录 Research 已完成标记，才能生成 review/formal packet。未完成标记的文件属于可恢复中间稿，不能派 Review。Review 必须把 `review.md`、`decision.json` 及实际引用的论文写在本轮根目录，不能写入 `run/packets/review/`。
4. Review 返回完整交付后，先停止/中断本轮 Research 与 Review seat，确认它们不再写入运行目录，再执行 round-commit。提交前核对 `research.md`、`review.md`、`decision.json` 和论文文件，提交后从 `round N` 的 artifacts 回读并确认工作区文件未被旧 seat 继续改写。随后核对 receipt.json 与 status。本轮提交成功，下一篇才从新知识状态开始。
5. handoff 提出有实质研究价值的综合任务时，选定具体问题和报告版本，用 prepare-round --question ... --reports ... 准备。两席使用 synthesis packet（共同提示词、正式角色及 synthesis.md），依次研究、复核、提交，再回文章队列。
6. 达到本次文章目标后执行 export 和 backup，记录实际完成文章数、知识状态、报告和后续入口。综合轮不计入文章数。

## 断点与保存

依据 status 的已提交状态、宿主节点完成记录及当前文件接续。已提交轮直接进入下一轮；Research 已完成且 research.md 齐全时接 Review；Review 已完成且 review.md、decision.json 及引用的论文齐全时直接提交。仍在写入或中断的文件由原角色接续完成。

每次提交后保存真实进度，定期及会话结束时执行 backup；未提交节点的现有目录随工作区一并保留。提交工具自动处理事务、版本、引用索引和重复提交。工具报告具体问题时修正对应数据或实现，并完成受影响节点的复核；研究成果以两席实际交付为准。

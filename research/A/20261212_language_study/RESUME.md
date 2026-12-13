# Work A 当前恢复状态（不含当前案例答案）

## 最新断点：48 篇开发及 24 篇留出阶段已完成

Main 从 [本轮报告](REPORT.md) 接续。留出主读、独立首读、独立参照、M1、M2、逐篇裁决各 24 篇。第 2 篇原会话中断，M0 及 extra 各 23 篇；完整配对为 23 篇。全部冻结输入、方法和已锁产物可以从远端恢复，不需要重做首读。三席留出收尾与后续讨论席均是当轮实际调用，旧席位名称只用于追溯。

延续研究时先用 `logs/main_v7/verify_lineage.py` 和 `logs/main_v8/summarize_holdout.py` 核对实际保存结果。跨篇使用 `README_TOOLS.md`，已有问题及检索轨迹见 `outputs/holdout_connections_v9/`。继续验证应在新来源先锁分派规则及预算。不得把已有 24 篇再次计为未见材料；本页与报告含评价入口，只供接手 Main。

正式执行语言研究、M0/M1/M2与全库连接。材料固定48开发+24留出，不重抽样、不覆盖first，不改历史A/B。

Main恢复：AGENTS→protocol/EXPERIMENT.md→protocol/RESUMPTION_AND_PUBLICATION.md→tools/study_status.py。研究子代理按protocol/READER_ENTRY.md，而非沿Main分析阅读。保存的Agent名是轨迹，不证明仍在线。

上次从f6860e3恢复：dev1 primary24、independent24、M0 18、M1 24、M2 24；开发评价已存22篇。当前三席：dev2_primary用既存DEV2_OPERATIONS处理24篇首读、同上下文自纠及额外回读；dev2_independent隔离首读同24篇；dev1_synthesis_challenge已完成补2篇裁决与24篇有限评价复算/挑战，新增dev2_fusion只看两份锁定first及原文接续融合（不看M0/extra）。Main已完成整串字面合取的全库开发实测，保留未获改进的结果。旧agent不视作在线；保存任务名只是轨迹。动态数量以实际文件和Git SHA为准。

工具：README_TOOLS.md给固定版本上游、全库检索与增量实测，缓存可重建。开发检索必须 --mask future，避免阅读dev2/holdout整族。方法冻结后才处理holdout。开发者测试与独立使用分开。

本次共享clone出现已提交未推导致scope互挡；Main已按精确路径核对并推送。当前由各路每两篇报锁定文件，Main约每两篇/两分钟统一只提交本轮已核路径；不要扩大其他路的checkpoint范围。仍只有status=pushed及remote_tip才算远端可恢复，所有失败/receipt保留，继续者不要把本地commit当已发布。

下一步：完成dev1的24篇原文裁决汇总（保留缺失M0与复启差异）；在dev2实际复用现行操作，锁两路first后再安排融合与原文评价。比较单人额外完整回读的真实效果与成本后冻结方法，再由新执行者检验holdout。独立工具使用需先锁研究问题，再比较各通道并回读证据；增量应说明真实事前或回顾模拟。

当前案例发现、参照和评价解释仅在Main的analysis/与outputs/main_connections/；实验隔离通道禁止读取。角色入口不放当前答案。

## 本次接续（从 d2d07b5 恢复）

实际parseable计数：dev1已完成24篇有限裁决与补充挑战；dev2 P14/I18/M0 14/extra12/M2 0。全新三席dev2_primary_resume、dev2_independent_resume、dev2_fusion_resume接续剩余真实阅读及融合，由Main统一精确路径checkpoint。模型均为gpt-6.3-astra/xhigh。旧任务名不代表还在线。

primary剩余索引14–23由新执行者首读，然后本人同上下文M0与extra；原索引12/13已存M0但缺extra，原执行者中断，保留缺件，不让新人补作同上下文。independent补索引2–7；融合只看原文和两锁first，齐件即做，其他臂不开放。Main先独立原文锁有限评价参照，再看本篇各稿；holdout仍不开放。

每两篇或一项实物由Main保存核过路径和SHA后推送，receipt独立保存。当前恢复仓库/workspace/scratch/05276df537ec/college，输入及冻结first不覆盖。接续未宣称方法已验证或全任务完成。

## 当前接续：从916a377恢复

新环境已通过附带work.py open/start --resume恢复Boss1。核对dev2 P24/I24/M0 24/extra22/M2 12；已派三席指定模型分别补剩余融合、dev2 M1、从dev1原文自主锁问题与全库连接。Main继续dev2原文参照及各臂实际比较。holdout仍未开放，原件和first均不覆盖。当前路径为/workspace/scratch/8e2470096dae/college-analyses；日志main_v4记录真实恢复和派发。旧代理名不表示仍在线。

## 当前接续：从 a3065da 恢复

已用附带work.py open及start --resume恢复Boss1。dev2两路first、M0、M1、M2各24，extra22；完整六臂裁决已存4篇。本轮三席gpt-6.3-astra/xhigh：dev2_eval_group1补前10篇、group2补后10篇的全稿原文裁决；connections_follow_v5接续既有自主问题、挑战两源理解并追新证据。Main核比较与真实成本，候选方法待dev2结果后冻结再开holdout。当前holdout未开放，first和历史原件不覆盖。精确轨迹logs/main_v5/recovery.json；旧代理名不视为在线。

## 留出验证已启动（v3冻结）

第二批24篇全稿裁决完成，analysis/DEV2_RESULTS_v5.md与dev2_comparison_v5.json保留实际增益、残留错误及成本。protocol/HOLDOUT_METHOD_v3.md与HOLDOUT_FREEZE_v3.json在Main未读留出正文时冻结。新会话holdout_primary_v3执行原定全部24篇first及本人M0/extra；holdout_independent_v3隔离首读相同24篇；参照、M1/M2随后另席，不能把这些待做步骤记为完成。轨迹logs/main_v5/holdout_dispatch.json。连接席connections_follow_v5已回读新旧批并保存语义裁决与增量等效，待最终说明。新内容继续两篇一推，first不覆盖。

## 本次从 d983c42 接续留出验证

前次本地有P2、I2、M0 1、extra 1，参照0。原轨迹、六件产物及SHA已推 a8d434b。旧执行者已退出。ZH-33446EB3F6保留此前锁定的P，原同上下文M0及extra缺失，缺件不补作、不置零。三席指定配置继续：holdout_primary_resume和holdout_independent_resume各自从第3篇起，holdout_reference_resume独立读24篇并锁有限参照。接续理由和实际派工见logs/main_v6/recovery.json。待完整稿到位后由独立的新执行者做M1/M2。当前成本/引文核对入口：python3 research/A/20261212_language_study/logs/main_v6/holdout_snapshot.py。原冻结27项文件、24篇输入校验通过。

## 从 72ab7ef 接续

Boss1 已恢复并核对 27 项冻结方法、24 篇冻结输入、66 件锁定产物。起点主读 12、独立 14、自纠及额外回读各 11、独立参照 18、M1/M2 各 0。三个新席按原角色从主读第 13、独立第 15、参照第 19 篇开始；各自有效输入和实际派发见 logs/main_v7/recovery.json。第二篇原主读缺原同上下文自纠和额外回读，继续保留为空。Main 对最早两篇五件齐备的稿进行了原文对照，记录在 analysis/main_v7/，不能提供给正在研究的实验者。随后以已经锁定的首读为前提，分别接续 M1 与 M2，实际进度以快照为准。

### 第 7 次接续的留出评价

已锁齐 24 篇独立首读和 24 篇独立参照，主读及同上下文回读在收尾。新席 /root/holdout_m1_v7 与 /root/holdout_m2_v7 均用 gpt-6.3-astra/xhigh，分别执行先看同篇 P 后回读和依赖 P/I 及完整原文的融合。以每份锁及已推路径确认完成量；开始顺序为第 1、3、2 篇再回到原顺序。Main 已在 analysis/main_v7/ 记录八篇首次与自纠的有限参照对照及参照外修正，尚待 M1/M2 配对结果。该目录和参照继续对所有未完成研究的实验席隔离。

## 从 d6b7e83 接续留出收尾

Boss1 已恢复。远端起点有 24 篇 P、I、独立参照，23 篇同人自纠及 23 篇额外回读，20 篇 M1、19 篇 M2、19 篇逐篇裁决。新席按原边界补 M1 第 21–24 篇、M2 第 20–24 篇，另席接续全库跨篇研究。派工、输入边界和缺件见 `logs/main_v9/recovery.json`。第 2 篇的 M0、extra 仍缺，计入有结果的路线，不进入六稿齐备配对。Main 将对最后五篇在全部可用稿锁定后逐篇裁决，再合成留出结果；旧首读、参照和冻结方法不改。

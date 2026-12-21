# blank_main_3round_trial 总结

本次试验只使用 `research/A_rolling/validation/blank_main_3round_trial/knowledge.sqlite` 与其 `runs/`。K77、K78、K79 均从上一轮已提交状态重新 prepare，经过 Research、Review、独立审计后才 `round-commit`。生产库没有作为本试验的写入目标。

## 提交结果

| 轮次 | Research / Review 最终 seat | 最终研究稿 | semantic disposition | 提交后隔离库状态 |
|---|---|---:|---|---|
| K77 | `k77_research_retry3` / `k77_review_retry3` | 12,060B | `K000077-home-advisor-resource-shortcut-open`，observation | `last_round=77`, `completed_articles=75`, `semantic_records=373`, `open=104` |
| K78 | `k78_research_clean` / `k78_review_clean` | 15,792B | `K000078-practical-senior-sharing-anxiety-open`，observation | `last_round=78`, `completed_articles=76`, `semantic_records=374`, `open=105` |
| K79 | `k79_research_clean3` / `k79_review_clean` | 14,424B | `K000079-ai-experience-tool-information-gap-open`，observation | `last_round=79`, `completed_articles=77`, `semantic_records=375`, `open=106` |

K79 receipt 为 `runs/K000079/receipt.json`，K77/K78 receipt 和提交后状态分别在各自 run 根目录。三轮 Claim 数均保持 41，报告数保持 132。每轮 Research 的 source/report 引用、checkpoint prefix、transfer receipt、EOF marker 均由 Main 重新验证。Review decision 的 semantic ID、promotion audit 和 source_blocks 与 Research 对齐，未创建伪 Claim 或报告。

## Seat 调用、重试、根因与修复

### K77

- `k77_research_retry` 首次正式 Research 派工在 Main 228B bootstrap 停留约 195 秒，没有 staged append，停止在 Review 前。诊断在 `diagnostics/K000077_research_startup_no_progress/`，与历史 K65/K67 相同，根因是 seat 启动无进展，不是材料或 packet 生成失败。
- 修复是两阶段启动协议。先让 seat 追加 startup checkpoint，再发送完整 packet、06/07、材料和输出路径任务。
- `k77_research_retry3` 完成 12,060B Research。`k77_review_retry3` 先独立读原文，再读 Research，完成 review/decision。旧的 `K000077_marker_confusion` 只记录曾把合法 EOF `research-complete` 误判为程序标记的旧 Review，未作为 K77 答案，保留在 diagnostics。

### K78

- 初始 `k78_research` 产生 16,923B 但违反 append-only 顺序。正文和 Strongest judgment 出现在 Main checkpoint 前，Research head 被重写/重构，停止在 Review 前，诊断在 `diagnostics/K000078_marker_order/`。
- 修复加入 checkpoint sidecar 的 immutable-prefix SHA guard，Research 派工提示禁止整体覆盖，Review/commit 在接受前验证 prefix。
- `k78_research_clean` 通过 prefix guard、marker、引用与内容检查，完成 15,792B。`k78_review_clean` 完成独立首读、实质复核与 decision。K78 隔离提交成功。

### K79

- 初始 `k79_research` 产生 12,162B，但 `[src:ZH-181875CA:comment-0115#text:0001]` 不存在，真实 DB ID 为 `ZH-181FF875CA:comment-0115#text:0001`。研究稿另写校正仍保留坏锚点，不能手工修正。诊断在 `diagnostics/K000079_invalid_references/`。修复是 `packet.py` 的 reference guard，Review 派工前解析全部 `[src:...]` 和 `[report:ID@version]` 并拒绝未解析锚点。
- `k79_research_clean` 在监视竞态后完成一份 10,711B 稿，但 `claim_transfer_context` 的 07 路径指向 checkout 外的不存在位置。该稿及监视情况分别保存在 `K000079_clean_dispatch_no_progress/` 与 `K000079_transfer_context_path/`，Review 未派发。
- 修复是 transfer path/hash guard。它要求两个 06/07 entries、两个 `full_text_passed=true`、路径存在且 SHA 匹配。该 guard 已在 source commit `b55906b` 推送。
- `k79_research_clean2` 通过引用和 transfer guard，但真实 raw 文件仍有 1 个启动 `research-in-progress` 加 1 个 EOF `research-complete`。seat 自写的 guard_report 声称 0/1，和原文件矛盾，因而未派 Review。诊断在 `K000079_marker_lifecycle/`。
- 修复是 researcher prompt 增加硬性 shell/Python raw count、EOF 检查和同一 seat 的原位 marker replacement 要求。Main/packet guard 始终以原文件计数为准。
- `k79_research_clean3` 完成 14,424B，raw marker 0/1 且 complete 在 EOF，prefix SHA、reference guard（10 src/0 report）和 transfer guard（2 files）均通过。`k79_review_clean` 先写 4,981B 独立首读，再读取 Research，完成 11,640B review 与 6,322B decision。K79 隔离提交成功。

## 当前工程证据

- `research.checkpoint.json` 的 prefix guard 防止 Research 重写 Main checkpoint。
- Review dispatch 前独立检查 raw marker、source/report references、transfer paths/hashes 和 checkpoint prefix。合法 EOF `<!-- research-complete -->` 保留，不作为错误删除。
- 旧失败稿、启动稿和 malformed 稿均留在 `diagnostics/`，没有拿来充当最终答案。
- 生产库切换前应提交当前 researcher prompt 的 marker-count 修复，并在生产 K77 继续执行同样的两阶段 startup、prefix/reference/transfer guards 和 Research→Review→round-commit 流程。

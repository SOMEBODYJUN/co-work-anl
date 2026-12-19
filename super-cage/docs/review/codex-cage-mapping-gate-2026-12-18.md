# GPT/Codex Cage 逐条修复映射闸门

日期：2026-12-18  
用途：在产品修复开始前检查分类、共享原语和独立评判输入是否完整  
状态：设计闸门，未修改产品代码，未运行旧测试

## 每条 active issue 必须具备的字段

每一条属于当前 GPT/Codex 范围的 `N`、`U` 或 `B` 记录都必须有一行 canonical mapping。表格或历史范围编号需要展开成独立行。Cloud Desktop、T3 Code、Orca、Claude Desktop 和 Science 的排除项只在 `O` 索引表出现。

| 字段 | 要求 |
| --- | --- |
| `issue_id` | 与审查账本完全相同，不能用模糊的范围表达代替 |
| `canonical_owner` | 一个共享原语或一个负责该状态不变量的模块，交叉标签不创建第二个 owner |
| `class` | `N`、`U` 或 `B`，`H` 只能作为支撑标签并回指 N/U/B，`O` 不进入修复分母 |
| `primitive` | `OperationContext`、分层 generation/lease、`IntentState`、`EgressPolicy`、`AccountManager`、`FocusManager`、`FileTransaction`、`CapabilityMatrix` 或明确的组合 |
| `source_invariant` | 源码中必须保持的状态不变量和副作用提交门 |
| `target_scenario` | Windows host + Debian guest、Windows guest 或两者的可复现路径，包含正常和失败触发 |
| `observed_evidence` | 当前源码坐标、静态结论、故障注入结果或目标机证据。没有目标机证据时保留 `unverified` |
| `failure_result` | 失败、取消、迟到、断线和未知结果的用户可见语义 |
| `owner_scope` | environment、connection、operation、viewer、account、project 或文件 owner 的边界 |

## 映射文件与分工

- `codex-cage-issue-map-network-2026-12-18.md` 负责 N 和 N/B 条目。
- `codex-cage-issue-map-ux-2026-12-18.md` 负责 U 和 U/B 条目。
- `codex-cage-issue-map-cross-2026-12-18.md` 负责 B 条目的单一 owner、交叉标签和共同验收。
- `codex-cage-classification-2026-12-18.md` 是类别来源，不能替代逐条 mapping。
- `codex-cage-repair-architecture-2026-12-18.md` 和 `codex-cage-network-design-2026-12-18.md` 是共享原语来源，不能替代具体 issue 的场景和证据。

一个交叉问题只能有一个 canonical owner。其他映射文件只能引用它，并且必须共享同一状态机和故障场景。

## 静态完整性检查

提交前运行一个只读的编号比对脚本。脚本需要从审查账本提取反引号编号和表格编号，从分类矩阵提取 N/U/B/O 编号，从三个 mapping 文件提取 `issue_id` 列，然后报告以下情况：

- active ledger ID 没有分类
- active ledger ID 没有 mapping
- 同一 ID 有多个 canonical owner
- O 范围 ID 出现在 active mapping
- mapping 缺少 primitive、source invariant、target scenario 或 failure result
- H 条目没有回指 N/U/B owner
- mapping 引用了账本不存在的 ID

范围表达如 `WIN-FILE-01`～`WIN-FILE-14` 必须在比对前展开成十四个 ID。历史缺失的 `S-09`～`S-23` 仍保留 `historical-index-only` 行，不能用“历史缺失”消除它们。

## 独立评判的检查顺序

1. 先检查编号分母和 `canonical_owner` 的唯一性。
2. 再检查每个 owner 是否真的覆盖所有副作用入口，包括 HTTP、后台 job、guest helper、Windows bridge、Firefox、Chromium、终端、移动端和重启恢复。
3. 对每个 mapping 注入正常、迟到、重复、取消、断线、重启、账号锁、代理暂停、两个窗口和磁盘满。
4. 对 N 运行外部出口、DNS、IPv4、IPv6、UDP、WFP/packet 和进程树观察。
5. 对 U 运行 Windows 一日连续流程并记录点击顺序、焦点、输入目标、等待反馈、返回路径和键盘可达性。
6. 对 B 同时满足 N 与 U 的全部证据要求。

## 通过和阻断

映射闸门只有在以下条件同时满足时才通过。

- 每个 active issue 都有一条 canonical mapping，并且没有 O 条目混入。
- 每条 mapping 都有 primitive、source invariant、target scenario、failure result 和 observed evidence 字段。
- 每个共享原语都有至少一个正常场景和一个故障注入场景。
- 任何未知副作用都不会自动重试或报告成功。
- 网络最终 gate 没有 fail-open 路径，账号锁后旧 epoch、listener、job 和长连接都不能继续写入或联网。
- 文件和剪贴板具备 owner lease、最小权限、内容身份、断线重试和有界回收。
- UI 的视觉 active、后端 active、实际输入目标和用户可恢复入口保持一致。
- Windows host、Debian guest、Windows guest 四层证据分别记录，缺失时保持 `unverified`。

当前状态：**阻断**。分类和架构文档已经保存，逐条 mapping 文件尚未全部生成，独立组尚未对完整 mapping 签字。没有满足本闸门前，不开始产品代码修复。

## 完整逐条映射

`codex-cage-issue-map-complete-2026-12-18.md` 现在提供每个 active ID 的一行 canonical mapping，包含 owner、class、primitive、source invariant、target scenario、observed evidence、unknown result、recovery action 和 owner scope。该文件只是设计分母，不代表源码已修复或目标环境已验收。独立反方仍需复核其 owner 语义、O 排除、交叉项唯一 owner 和目标场景覆盖；在复核完成前状态保持阻断。

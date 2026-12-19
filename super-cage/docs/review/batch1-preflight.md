# 批次 1 改动前审查

日期：2026-12-19  
审查分支：`codex-sandbox`  
审查范围：`OperationContext`、分层 `GenerationLease`、`IntentState`、`ResultProtocol`、`DurableJournal` 及其项目、终端、CLI、浏览器视图适配器。

## 审查边界和当前状态

本次是批次 1 的只读前置审查。没有改动产品源码，也没有重跑已经完成且未经过新路径的旧测试。审查依据为仓库规则、统一施工方案、独立签字稿，以及完整 issue mapping 的 184 条 active 分母。`S-*` 历史项只作为来源索引，不能被当作新的 active 证明。Cloud Desktop、T3 Code、Orca、Claude Desktop 和 Science 不进入本批施工分母。

当前工作区在审查开始时已有其他并行工作留下的 `ui/src/api.js`、`ui/src/client-context.mjs` 未提交改动，以及 `docs/review/batch1-adversarial.md` 未跟踪文档。它们不是本审查产生的改动，本文件不覆盖或回滚它们。产品代码仍未由本审查修改。

## 施工契约必须先固定

批次 1 只建立共享契约和适配层，不把单个页面或单个网络入口的 workaround 当作解决方案。每个外部副作用必须在三个位置校验同一个不可变上下文。

1. 入口准入时校验环境、连接、账号、项目、目标、intent、request 和 owner。
2. 产生外部副作用之前再次校验相应 lease 和代次。
3. 写入本地状态或发布结果之前再次校验，并把无法证明的事实写成 `unknown`。

统一上下文的字段是 `environment_generation`、`connection_generation`、`operation_generation`、`viewer_generation`、`account_epoch`、`project_id`、`provider`、`target_id`、`intent_id`、`request_id` 和 `owner`。五个代次必须有独立撤销范围。尤其是 `viewer_generation` 只能丢弃过期画面或降低刷新频率，不能取消仍需继续的上传、下载、登录、终端或后台作业。

结果协议必须有 `accepted`、`running`、`confirmed`、`failed`、`cancelled`、`unknown`。外部回执丢失、连接半开、进程非零退出但副作用是否发生无法确认时，结果只能是 `unknown`。任何 adapter 都不能把 `unknown` 改成成功，也不能对非幂等副作用做盲目自动重试。

多文件状态必须有带版本、owner、generation、account epoch、hash 和提交点的 durable journal。恢复先验证 journal、进程 owner 和代次，无法证明一致时保持只读历史加 `unknown`。单文件的现有原子写入仍须保留，不能把它误称为跨文件事务。

## 已有原语和缺口

| 现有原语 | 已确认的位置 | 可以复用的部分 | 不能直接充当批次 1 契约的原因 |
| --- | --- | --- | --- |
| 账号 epoch | `internal/workbench/account_epoch.go:3-5`、`account_store.go:195-232` | `setKey` 会替换 epoch，`lock` 会取消旧 epoch。HTTP 请求可通过 `accountEpochKey{}` 继承取消语义。 | 只有账号范围的 `context.Context`，没有环境、连接、操作、视图、intent、request、owner 和结果提交信息。不能用账号 epoch 代替其他代次。 |
| HTTP 账户准入 | `internal/workbench/server.go` 的 API middleware | 继续保留登录/锁定的 fail-closed gate 和 `context.AfterFunc`。 | 当前请求 context 没有类型化的 operation metadata，后台任务可能脱离请求上下文。 |
| job/lifetime context | `internal/workbench/jobs_service.go:68-74` | 现有 job 取消和环境生命周期可以作为 OperationContext 的底层取消来源。 | `operationContext()` 只返回裸 `context.Context`，没有 operation generation、intent、request 或 owner，也没有提交点。 |
| 项目互斥锁和网络等待 | `internal/workbench/project_operation.go:15-85` | 保留 busy/closing/ready 检查、账号 epoch 取消和有限等待。 | 只有进程内 mutex，不能跨请求去重，不能恢复多文件提交，也不能区分提交成功和刷新失败。 |
| 单文件 durable write | `internal/workbench/settings.go:152-188`、`internal/cage/storage.go` 的 `CommitSyncedFile` | 可复用 temp、`fsync`、原子替换、目录同步和备份实现。 | 它没有多文件事务日志、owner、generation、account epoch 或恢复后的 unknown 语义。 |
| storage migration journal | `internal/cage/storage.go`、`storage_runtime.go` | 可借用 journal 写入和原子提交的低层实现。 | 作用域仅是 storage migration。不能把 storage pending 状态当作 project、terminal 或 account 的全局 journal。 |
| 终端/移动端 lease 字段 | `terminal_session.go`、`codex_terminal.go`、`mobile_cli.go` | 保留现有终端 viewer owner、尺寸 owner、mobile request ID 和 Codex session lease。 | 这些是局部协议，含义不同，不能改名后冒充统一 GenerationLease，也没有统一 result protocol。 |
| UI 本地 generation | `ui/src/session-list.mjs:19-130`、`main.jsx` 的 `activeRef`/`desktopFocusRevision`、`views.jsx` 的 visibility/focus guards | 保留轮询代次、activeRef、focus revision、输入目标和按键释放护栏，作为 viewer/focus adapter 的已有安全基础。 | 只存在浏览器进程，不能保护服务器状态、账户锁、项目写入或 SSE 事件。错误路径还会把列表标为 inactive，缺少 unknown/reconcile 语义。 |
| remote connection ID | `ui/src/api.js`、`ui/src/client-context.mjs`、`internal/workbench/remote_gateway.go` | 保留 `X-Cage-Connection`、`assertConnection` 和 routeRemote 的匹配拒绝，作为连接 adapter 的来源。 | 这是连接身份，不是环境、操作或 viewer generation。不可把 connection ID 当作所有状态的一把全局锁。 |

## 必须接入的现有模块

### 服务端上下文、项目和持久化

- 新增一个版本化的共享 OperationContext/lease/result/journal 契约。实现位置可在 `internal/workbench` 的新文件或已有共享内部包，但不能把字段散落到每个 handler 的匿名 struct。
- `internal/workbench/project_operation.go:15-85` 应从裸 `context.Context` 适配到类型化 context，继续执行 ready/closing/busy 检查和 account epoch 取消。适配器要明确 operation lease 的 owner、nonce、request 和 commit point。
- `internal/workbench/project_remove.go:13-106` 当前直接取得 `s.op`，分别写 `projects.json` 和 `workbench.json`，可能在前一文件成功、后一文件失败后留下分裂状态。应接入 intent、幂等 request 和多文件 journal。`detachProjectFolders` 必须仍在确认提交之后运行，不能变成隐藏的自动重试。
- `internal/workbench/project_groups.go:149-308` 目前在确保 shares 后分别写 workspace 和 projects，并依靠 defer 回滚新 share。适配器须保留 macOS approval pending 和 share rollback 语义，把 write/refresh 分开，不得把已有回滚变成无条件 detach。
- `internal/workbench/settings.go` 和 `internal/cage/storage.go` 的单文件安全写入应作为低层 primitive。批次 1 只增加通用 journal 接口和恢复判定，不改变 storage migration 的恢复顺序或网络策略。

### 终端、Codex 和 CLI

- `internal/workbench/terminal_service.go`、`codex_terminal.go`、`terminal_session.go`、`cli_channel.go` 应把 admission context 传到长任务和提交点。当前 `createTerminalLocked`/`createCodexSessionLocked` 只在启动前检查 `input.requestContext` 的账号授权，却用 `s.lifetimeContext()` 绑定 SSH/PTY。要记录 operation lease、owner、commit/recovery 状态，不能在本批改变账号 lock drain 或终止进程策略。
- 终端 viewer 的尺寸 owner、输入 owner、key-release 和 reconnect 逻辑必须保留。它们不能被一个全局 generation 或全局 mutex 替代。
- `cli_channel.go` 的 helper 输出、`discoverTerminalConversations` 和 mobile record 写入需要统一 result protocol。helper 超时、断线或写记录失败只能进入 unknown/可核对状态，不能显示确认成功。
- `terminal_recovery.go` 当前以 `wasTerminalRunning`/`canRecoverTerminal` 和现有 PTY 判断恢复，旧的 running 标志可能在重启后复活已结束会话。批次 1 需要将缺少有效 journal/lease heartbeat 的记录降级为 observed/unknown 或只读历史，不能直接恢复作业。真正的 account lock drain 留到批次 2。
- `mobile_cli.go` 已有 request ID 去重和 `mobileAuthorized` 的账号 epoch 检查，必须保留并通过 adapter 暴露，不能再造第二套 mobile request 状态机。

### UI、连接和视图

- `ui/src/main.jsx` 已有 `activeRef`、`desktopFocusRevision`、终端列表 version guard 和 login pending guard。批次 1 只把它们接入 typed context/result adapter，不改 UI 文案，不把 focus revision 当作 environment generation。
- `main.jsx` 的 browser SSE（约 `1559-1617`）当前直接应用事件，没有统一序列、连接代次、owner 或 reconcile 结果。旧 SSE 事件不得覆盖新 focus/target，半开连接不能被显示为确认成功。
- `ui/src/session-list.mjs:19-130` 的轮询 generation 和 abort 逻辑要继续用于读刷新，但 error 不应把“无法读取”当成“全部 inactive”。应记录 observed/unknown 并按新 request 重新核对。
- `ui/src/views.jsx` 的 RemoteView/TerminalView 可见性、focusedRef、loginFocusRevision、输入 guard、key release、隐藏 stream 保留和 viewer owner 必须保留。隐藏 pane 只能影响 viewer generation，不能取消后台操作或清除可恢复 source。
- `ui/src/workbench-home.jsx` 只接入 observed/intent 分离。批次 1 不重写排序、文案或交互布局。
- `ui/src/api.js` 与 `client-context.mjs` 继续使用 `X-Cage-Connection` 和 `assertConnection`。新的 `connection_generation` 适配必须向后兼容现有连接拒绝，不得把连接切换当作账户、环境或 operation 取消的唯一依据。

## 已确认的根因

1. 没有类型化的共享 OperationContext，现有调用在同一请求、job、浏览器视图和 guest 回执之间传递的是不同裸 context 或字符串 ID。
2. 账号 epoch 只保护账户锁定，不覆盖环境、连接、操作、视图、项目、provider、target、intent、request 和 owner。
3. 项目保存/删除跨 `projects.json` 与 `workbench.json` 分步写入，没有 durable journal、commit/refresh 分离和幂等 intent。
4. 终端 admission 使用请求 context，长寿命 PTY/SSH 使用 lifetime context，提交和恢复没有共同 lease；启动后写 mobile record 也不是原子发布。
5. UI 有局部 generation 和 focus revision，但它们没有与服务端状态或 SSE 序列建立共同提交门，读失败可伪装成 inactive。
6. 不同入口用 HTTP success、`ok`、进程退出或本地 state 代替外部副作用确认，缺少统一 unknown 结果。
7. 已有的单文件原子写入和 storage migration journal 没有覆盖项目、终端、账号和 guest manifest 的多文件一致性。
8. 恢复逻辑信任持久化的 `running` 观察字段，缺少可验证的 owner、lease heartbeat 和最后提交点。

## 禁止在批次 1 中改动的内容

- 不改 `EgressPolicy`、网络 allowlist、DNS/代理/relay、Wintun、Tailnet、ProcessOwner 或账号 lock drain。这些属于批次 2，批次 1 只提供它们消费的 context/lease/journal 契约。
- 不实现 `AccountManager` 的账号合并、quota、roster、default `CODEX_HOME` 或旧 epoch 恢复。这些属于批次 3。
- 不实现 `ProjectTransaction` 的完整项目产品策略，但必须为其提供 commit/refresh split 的基础接口并记录本批适配边界。
- 不实现 `FileTransaction`、Windows file broker、剪贴板、下载清理或终端 delivery。它们属于批次 4，只能消费本批的 intent/lease/result/journal。
- 不实现 `FocusManager`、ConnectionLifecycle、ViewerLifecycle、BoundedCache、CapabilityMatrix 和 UI 文案布局。批次 5 负责完成这些功能，批次 1 保留并暴露现有护栏。
- 不添加全局 generation、通用 retry、隐藏 pane cancel、UI optimistic success，或以单一 mutex 替代 owner lease。

## 回归风险和后续聚焦证据

| 风险 | 受影响位置 | 必须保持的不变量 | 后续只需新增的聚焦证据 |
| --- | --- | --- | --- |
| 适配时绕过账号 epoch | HTTP middleware、`project_operation.go`、CLI/mobile | 锁定取消旧 epoch，旧 epoch 不能提交任何新状态 | 锁定与等待/写入并发注入，检查旧 request 只能得到 stale/unknown |
| 用 viewer generation 取消长任务 | `main.jsx`、`views.jsx`、session poll | 隐藏 pane 不取消 upload/download/login/terminal lease | 隐藏、切 tab、恢复视图期间长任务持续，连接 teardown 才撤销 |
| 用一个全局计数器覆盖并发 operation | 项目、终端、浏览器、文件 adapter | environment/connection/operation/viewer/account 各自比较和撤销 | 两窗口并行不同 target 的提交与迟到回执注入 |
| duplicate request 重放非幂等副作用 | project、terminal、mobile、CLI | 同一 intent/request 只允许一个提交结果，重复只读原结果 | response 丢失后重复点击，确认无重复 share、PTY 或文件写入 |
| 多文件 journal 只写一半 | project、session、manifest | journal commit 点和恢复状态可验证，无法证明即 unknown/read-only | 在每个文件写入点模拟崩溃，检查不出现 projects/workbench 分裂 |
| 旧终端 running 复活 | `terminal_recovery.go` | 无有效 owner/lease/journal 不恢复作业 | 结束、非零退出、重启和旧 manifest 注入，确认只读/unknown |
| SSE 或迟到回执覆盖新 focus | `main.jsx`、remote gateway | event 序列和 connection/target owner 必须匹配 | 半开 SSE、慢 activate、切 Firefox/Chromium、旧 event 到达 |
| 混淆 remote connection ID 与环境代次 | `api.js`、`client-context.mjs`、`remote_gateway.go` | connection 只撤销连接作用域，不能越权改 account/environment | 连接切换中项目写入、登录 popup 和后台下载并行 |
| 破坏 macOS approval pending/share rollback | `project_groups.go` | pending approval 可安全重试，新 share 失败不留下不可见 transport | approval 中断、share 创建后 projects 写失败、重试同一 intent |
| 读失败被显示为 inactive/success | `session-list.mjs`、`workbench-home.jsx` | observed failure 与 committed state 分离，unknown 可核对 | 503/半开/空响应期间刷新，检查 UI 不伪造无会话或成功 |

不跑旧测试作为本批证据。代码施工后只增加命中这些新提交门的契约级故障注入、静态 changed-path 扫描和必要的目标机观察。任何没有经过新路径的既有测试保持不执行。

## Preflight 结论

批次 1 的架构方向可以进入施工，但本审查没有为产品安全或体验发布签字。施工前必须把上述字段、三次校验、unknown 语义、journal 恢复规则和禁止边界落实为可检查的契约；施工中每个 adapter 都要给出 commit point、recovery 和负向回归证据。父施工线可据此安排第一批代码，但不得把“契约已建立”写成“所有 IP/代理隔离或人体工学问题已解决”。

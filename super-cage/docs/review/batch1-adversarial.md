# 批次 1 反方审查

日期：2026-12-19  
审查对象：共享上下文、四层 generation、lease、IntentState、ResultProtocol、DurableJournal 施工批次 1  
审查方式：只读源码和施工方案，没有修改产品代码，也没有重跑旧测试

## 结论

当前只能给出**有条件阻断**。批次 1 的方向正确，但在现有基线中仍有会阻断施工验收的旁路。只有把以下条件写进共享原语，并用新故障注入证明，才能继续批次 2。不能用页面级防抖、单个 `context.Context` 或返回 `{ok:true}` 的兼容层替代这些条件。

## 必须先封住的阻断项

### 1. 四层 generation 不能合并

`ui/src/session-list.mjs:24,39,83-89` 已有一个仅服务于会话轮询的本地 `generation`。`refresh`、`setProviders` 和 `stop` 会中止该轮询，这是可接受的 viewer/request 行为。它不能被提升为全局 operation generation，也不能由 pane 隐藏或切换触发。

批次 1 的实现必须在类型和命名上区分以下四层。

- `environment_generation` 只在客机或环境替换时失效
- `connection_generation` 只在连接重新建立时失效
- `operation_generation` 只在同一副作用被取消、提交或替换时失效
- `viewer_generation` 只丢弃旧画面和旧轮询结果

接线检查必须证明，隐藏 Firefox、切换 Chromium、进入终端或换侧栏 pane 不会撤销上传、下载、登录、终端或 CLI 作业的 operation/transfer lease。若代码只传一个 `generation` 字段，直接阻断。

### 2. 现有账号 epoch 是可取消上下文，不是可审计的 epoch 身份

`internal/workbench/account_store.go:195-218` 将 `a.epoch` 作为 `context.Context` 返回，解锁时取消旧上下文并创建新上下文。`accountEpochKey` 也只存这个 context。它没有单调的可持久化 `account_epoch` 值，结果协议无法记录“哪个账号 epoch 受理、哪个 epoch 提交”。

批次 1 必须把 context 中的 epoch 身份和取消信号分开。每个 `OperationContext` 至少要携带不可猜测的 `account_epoch`、owner、request_id、intent_id、project_id、provider、target_id，以及四层 generation。锁定时旧 epoch 必须在开始、执行副作用前、提交结果前三处都被拒绝。缺字段的旧请求只能得到 `stale_generation` 或 `unknown`，不得借用后来的解锁 epoch。

### 3. 启动恢复仍把持久化 running 当作可以复活的依据

`internal/workbench/mobile_cli_store.go:406-456` 在读取记录时直接把旧的 `running` 或 `stopping` turn 改成 `interrupted` 并写回。`internal/workbench/terminal_recovery.go:160-214` 又以 `TerminalRunning` 或 Codex `Owner == "desktop"` 判断可恢复，并调用 `createTerminal` 重建 PTY。持久化记录本身没有本批要求的 operation lease、heartbeat、owner nonce 或 commit journal。

批次 1 不能把这条路径继续包装成普通成功恢复。读取旧状态应先产生安全 observed state。没有有效 lease、实时 owner 证明和外部进程核对时，状态必须是 `unknown` 或 `ended_unconfirmed`，不能自动复活。若产品仍保留自动恢复，必须在 journal 中记录受理、恢复前核对、恢复提交和失败补偿，且恢复动作只允许幂等的全新 request/lease。

### 4. Codex 终端启动存在副作用后无提交门

`internal/workbench/codex_terminal.go:277-286` 生成 lease 字符串后用 `s.lifetimeContext()` 准备 guest helper 和 SSH 命令。`287-305` 只在启动前一次检查 `mobileAuthorized`，没有在副作用前和结果提交前重新检查 context。`306-323` 启动 PTY 后直接写 `mobileRecord`。写记录失败时只调用 `terminals.remove`，但已经发出的 guest/SSH 副作用没有 journal，也没有 `unknown` 结果。

这同时会破坏账号锁和结果语义。锁定发生在检查之后时，命令可能仍由 lifetime context 继续运行。写入失败或客户端断线时，调用方可能收到普通错误，而真实 guest 进程已经存在。批次 1 必须先定义 `accepted`、`running`、`confirmed`、`failed`、`cancelled`、`unknown` 的提交点。启动前、guest 命令发出前、记录提交前三处都要检查同一 lease。任何“已发副作用但无法证明最终状态”的路径都只能落 `unknown`，并保留核对入口，不得返回成功或自动重复启动。

### 5. 项目保存和移除是多文件事务旁路

`internal/workbench/project_groups.go:295-307` 先由 `replaceRemovedWorkspace` 写 `workbench.json`，再写 `projects.json`。任一步失败都可能留下选择与项目组分裂。`internal/workbench/project_remove.go:72-105` 还会依次写 `projects.json`、`workbench.json`，随后再写一次 `projects.json`，没有跨文件 journal 或恢复顺序。`writePrivate` 只能保证单个文件的临时写入和原子替换，不能证明两文件一起提交。

批次 1 可以先定义 `ProjectTransaction`/`DurableJournal` 接口，但不能宣称这些入口已经具有 durable commit。必须记录 intent、旧版本、目标版本、提交点和补偿动作。崩溃或第二个 writer 介入时，恢复器只能选择最后一个完整 commit 或 `unknown`，不能依据一个文件的新内容自动推断整个项目操作成功。

### 6. 结束回调没有 owner、generation、journal 校验

`internal/workbench/codex_terminal.go:430-436` 的正常退出回调只按 session ID 写 `TerminalRunning=false` 和空 owner。它没有检查 account epoch、operation lease、terminal startup nonce 或当前 owner 是否仍是这次启动的对象。旧 PTY 的迟到退出回调可以覆盖新 PTY 的状态。

批次 1 必须把退出回执绑定到 owner、request_id、operation_generation 和 startup nonce。无法证明回执属于当前 owner 时写 `stale_generation`/`unknown`，不能清理新会话的状态。相同规则要覆盖 terminal、browser、file、CLI 和代理入口，不能只在 Codex 路径局部加判断。

### 7. 浏览器发来的 envelope 不能成为安全边界

当前工作区的 `ui/src/client-context.mjs` 生成 `X-Cage-Environment-Generation`、`X-Cage-Operation-Generation`、`X-Cage-Account-Epoch`、`X-Cage-Owner` 等请求头，`ui/src/api.js` 再把它们附到请求上。这些值来自前端 `setClientContext` 或调用方 override。`createOperationContext` 最后的对象展开还允许调用方覆盖 `account_epoch`、`project_id`、`owner` 等字段。服务端不能把它们当作权限、账号 epoch 或真实 owner 的证明。它们可以用于关联和诊断，但最终 context 必须由服务端当前连接、登录 epoch、项目授权和实际 owner 重新构造并校验。

如果批次 1 只增加这些客户端 header，而没有服务端 `OperationContext` 解析、字段白名单、当前状态交叉核对和拒绝路径，属于假接线，应阻断。尤其不能让调用方自填 `account_epoch`、`project_id` 或 `owner` 就获得旧副作用的提交权限。

## unknown 语义的反方要求

现有代码中大量接口使用 `jsonReply(w, map[string]bool{"ok": true})` 或 `{"closed": true}`。这些字段本身不一定错误，问题在于批次 1 不能把“请求被 handler 接受”或“本地写入完成”适配成外部副作用已确认。尤其是以下情况必须产生 `unknown`。

- guest 命令已发送，SSH、WebSocket 或浏览器连接在回执前断开
- 本地结果写入失败，但 PTY、下载、上传或浏览器动作已经启动
- 旧 generation 的回执到达新 owner
- 读取到旧 `running`、`open`、`connected` 字段，却没有实时 owner 和 heartbeat
- 账户锁、环境替换或连接重建发生在副作用后、结果提交前
- journal 缺失、损坏、版本不匹配或跨文件只完成一半

UI adapter 只能显示 observed state。它不能把 `unknown` 变成 `success`、`confirmed`、`running` 或静默重试。自动重试必须新建 request 和新 lease，并先提供核对路径。

## 不得破坏的现有护栏

- `mobileAuthorized` 的旧 epoch 拒绝逻辑必须保留，并扩展为可审计 epoch 身份，不能改成“当前解锁即可继续”。
- `ui/src/session-list.mjs` 的本地轮询 generation 只保护列表请求，不能与长任务共享取消器。
- `project_groups.go` 在授权和目录校验前不应打开新的共享传输。接入 transaction 时要保留失败清理和 macOS approval 的 pending 语义。
- `terminal_recovery.go` 的历史核对、项目授权和登录身份检查必须保留。新增恢复器不得因“有旧 running 标记”跳过这些检查。
- `writePrivate` 的私有权限、临时文件和同步替换不能被 journal 实现绕过。journal 自身也必须使用私有权限、长度上限、版本校验和敏感字段引用，不能落盘凭据或原始 token。
- 任何 UI optimistic state、pane active 样式或本地缓存都不能充当服务端安全边界。
- 批次 1 不得提前实现批次 2 的 EgressPolicy、代理 pause/renew、账号锁 drain、Tailnet 或进程回收行为。它只能提供这些模块将来消费的 context、lease 和 observed result，不能改变网络出口策略。

## 批次 1 必须新增的最小证据

只增加新路径的故障注入，不重跑没有经过本批代码的旧测试。

1. 同一 operation 在 viewer 切 pane、隐藏窗口、刷新列表时继续完成，迟到旧画面只能被丢弃。
2. environment、connection、operation、viewer 四层各自递增时，只有预期 owner 的副作用被取消。
3. 账号锁和重新解锁夹在启动前、guest 副作用后、结果写入前，旧 epoch 不能写新状态。
4. PTY/guest 命令已启动而 journal 写入失败、连接断开或进程回执丢失时，结果为 `unknown`，不会自动再启动。
5. 两个窗口并发保存、移除项目，模拟任一文件写入失败和进程崩溃，恢复器只选择完整 commit 或 `unknown`。
6. 旧 `TerminalRunning`、`running` turn、旧 owner nonce 和迟到退出回执不能复活或覆盖新终端。
7. 重复 request_id 在幂等入口返回同一已记录结果，非幂等副作用在旧 request 下返回 `stale_generation`/`unknown`。

## 最终判定

在完成上述共享类型、提交门、journal 和故障注入前，批次 1 **阻断进入批次 2**。完成后由独立反方重新核对四层 generation、unknown 映射、旧代次写保护和现有护栏，再决定放行。此次反方没有修改产品代码，也没有把已有测试结果当成本批通过证据。

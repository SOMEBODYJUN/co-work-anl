# GPT/Codex Cage 人体工学施工方案

日期：2026-12-19  
状态：施工前最终方案，供下一轮逐条打补丁使用  
范围：`U` 人体工学与 `B` 交叉问题  
主要验收环境：Windows host + Debian guest  
辅助验收环境：Windows guest、Firefox、Chromium、Codex 终端、编辑器、文件桥、语音和账号登录  
本稿不改变产品代码，也不把 Cloud Desktop、T3 Code、Orca、Science 纳入当前施工范围。

## 1. 施工结论

此前的 U/B 讨论已经收敛为一套方案。可以进入代码施工，但施工必须按本稿的批次和提交门推进，不能把每个按钮当作独立问题修补。

共同根因是“当前对象”在多个地方各自保存。视觉 active、后端 browser active、RemoteView、键盘输入目标、terminal lease、login popup、文件 chooser、Codex account/session 和缓存都可能指向不同的旧代次。修复的中心不是增加更多局部判断，而是让每个异步动作携带同一个上下文、代次、意图和租约，并在提交点重新验证目标。

下列不变量是所有批次的共同前提：

1. **视觉目标、后端目标和输入目标必须可证明一致。** 切换中的目标只显示 pending，不接收键盘、拖放或粘贴。
2. **隐藏 pane 不等于连接关闭。** viewer 可以暂停绘制，connection、transfer 和 session lease 只能由真实 teardown 撤销。
3. **未知不等于成功，也不等于失败。** 外部副作用无法确认时进入 `unknown`，保留恢复、重试或核对入口，不自动重复有副作用的动作。
4. **单一 GPT 账号仍然有 account epoch。** 窗口、guest 进程、登录 job 和恢复任务都可能产生旧 owner，不能依赖“只有一个账号”来省略身份校验。
5. **安全状态和用户状态同代次。** account lock、proxy pause、network reconnect、browser login 和文件交付的 UI 不得继续显示旧状态。
6. **保留现有保护直到新原语被证明等价。** 旧的 active 引用、桌面焦点版本、RemoteView 输入上下文、修饰键释放和路径权限检查不能在中途删除。

## 2. 共享施工契约

### 2.1 `OperationContext`

在前端和工作台 API 之间使用同一组可序列化字段。字段名可以按现有语言习惯映射，但语义不能分裂。

| 字段 | 用途 |
| --- | --- |
| `environment_generation` | Windows host、Debian guest 或 Windows guest 的实例代次 |
| `connection_generation` | 浏览器、终端、SSE、剪贴板或文件桥的连接代次 |
| `viewer_generation` | 当前显示面的代次。只控制绘制和输入绑定 |
| `operation_generation` | 一次 activate、login、transfer、stop、archive 或设置提交的代次 |
| `account_epoch` | 账号身份、锁定、移除和 guest schedule 的代次 |
| `project_id`、`provider` | 项目和 Firefox/Chromium/Codex 等提供者 |
| `target_id`、`owner_id`、`intent_id` | 最终输入或副作用的具体拥有者 |
| `request_id` | 丢弃迟到回执和做幂等审计 |
| `source`、`initiator` | 用户、恢复、调度或外部动作的来源 |

回执必须原样带回上下文中的关键字段。只按 tab ID、session ID、路径或空 `previousID` 过滤是不够的。

### 2.2 状态和租约

所有入口采用统一状态词：`idle`、`pending`、`activating`、`active`、`running`、`stopping`、`delivered`、`failed`、`cancelled`、`unknown`、`rollback`、`archived`。状态改变必须记录原因和 request ID。

传输租约与交付租约分开。上传仍可在 pane 隐藏时持有传输租约，最终 drop、粘贴、终端路径插入或下载确认时必须取得新的交付租约并重新检查 target、geometry、ACL、generation 和窗口是否仍存在。

### 2.3 `FocusManager`

`FocusManager` 只管理输入焦点和 owner 栈，不管理出口策略、账号权限或文件删除。它至少保存：

- 键盘输入 owner 和后台 viewer owner，两者可以不同
- 当前 target、触发元素、原输入模式、环境/连接/viewer 代次
- modal、菜单、登录 popup、终端、编辑器和 browser 的返回栈
- Escape、Tab、IME、修饰键 keyup 和 RemoteView 销毁时的释放动作
- 激活中的禁止输入和失败后的 rollback 目标

不使用全局 mutex。split pane 可以同时保留 viewer，但一条键盘事件只允许一个明确的输入 owner。

### 2.4 `ViewerLifecycle`、`ConnectionLifecycle` 和 `BoundedCache`

viewer 隐藏只降低绘制和刷新频率。连接关闭、环境停止、账号锁定或 lease 失效才触发 connection teardown。事件流、终端输出、Firefox 隐藏流和浏览器缓存必须绑定 owner 与 generation，并按 owner 配额做有界清理。

每次 teardown 都要：撤销输入、关闭 watcher、释放临时文件引用、记录未知外部动作、清理可重建缓存。活动输出、登录 context、文件传输和当前 session 不得被历史清理误删。

### 2.5 `CapabilityMatrix`

能力由服务端和 guest 共同返回，并绑定 environment 与 connection generation。每项能力只有四种可见状态：`supported`、`unsupported`、`pending-reboot`、`degraded`。UI、快捷键、API 和菜单使用同一矩阵。

Windows host、Debian guest、Windows guest、Firefox 和 Chromium 的语言、时区、音频、编辑器端口、缓存维护和远程设置必须分别标注来源。不能把“虚拟机尚未重启”写成笼统的“Windows 设置失败”。

## 3. 施工批次和模块清单

每一批单独提交。每批在本地完成针对性静态审查和新增故障注入后才进入下一批。已经完成的旧全量测试不在这些批次中重复运行。

### 批次 0：契约骨架和映射

**目的**：先建立共享字段、状态和 owner，不改变可见行为。

**模块**：

- `ui/src/display-session.mjs`
- `ui/src/remote-display.mjs`
- `ui/src/remote-input.js`
- `ui/src/terminal-focus.mjs`
- `ui/src/session-provider.mjs`
- `ui/src/file-transfer.js`
- `internal/workbench/browser_client.go`
- `internal/workbench/terminal_session.go`
- `internal/workbench/account_epoch.go`
- `internal/workbench/codex_sessions.go`
- `internal/workbench/browser_files.go`

**交付**：定义 `OperationContext`、`IntentState`、generation、owner token、transfer/delivery lease 和统一回执结构。把现有 U/B 台账映射到唯一 primitive。没有完成映射的入口不得在后续批次直接修改。

**防回归**：旧 active 引用、桌面焦点版本、RemoteView 输入上下文、路径 ACL 和现有 fail-closed 闸门继续生效。新增日志只记录上下文，不把敏感认证 URL 或文件内容写入日志。

**完成门**：任一入口都能回答“谁发起、作用于哪个 target、属于哪一代、何时提交”。缺少答案的入口留在批次 0，不进入行为修改。

### 批次 1：viewer/connection 生命周期、FocusManager 和浏览器登录

**目的**：解决切换慢、旧回执抢焦点、Firefox/Chromium 登录互相覆盖和重复加载。

**模块**：

- `ui/src/display-session.mjs`
- `ui/src/remote-display.mjs`
- `ui/src/remote-input.js`
- `ui/src/terminal-focus.mjs`
- `ui/src/browser-data.jsx`
- `ui/src/browser-settings.jsx`
- `ui/src/browser-favorites.jsx`
- `ui/src/chatgpt-desktop.jsx`（若存在对应入口）
- `ui/src/firefox.jsx`（若存在对应入口）
- `internal/cage/browser-agent.mjs`
- `internal/cage/browser-login.mjs`
- `internal/cage/browser-visibility.mjs`
- `internal/cage/firefox-session.sh`
- `internal/workbench/browser_client.go`
- `internal/workbench/windows_browser.go`
- `internal/workbench/browser_http.go`

**实施**：

1. browser activate 使用 `request → activating → active → rollback`。视觉 active 在后端、viewer 和输入连接确认前只能显示切换中。
2. Firefox 登录 popup 继承 login owner、provider、account epoch 和 connection generation。popup 返回必须映射到原触发元素，不能按 URL 或空 previous ID 认领。
3. Firefox 和 Chromium 的 profile、cookie、登录窗口、语言和 preference 以 provider + environment + owner 隔离。Chromium 登录失败不能覆盖 Firefox 的登录 context。
4. RemoteView 销毁或切换时释放旧连接的所有修饰键。迟到 activate、SSE、登录 job 和截图回执按 request/generation 丢弃。
5. hidden viewer 只暂停绘制，浏览器事件流和长上传继续使用有效 lease。真实断线后才显示重新连接和恢复入口。

**禁止合并**：不得把 FocusManager 与 EgressPolicy 合成一个全局锁，不得用杀浏览器进程代替 viewer teardown。

**完成门**：

- Windows host 上从 Codex → Firefox → Chromium → Firefox 往返，视觉、后端和键盘目标始终一致。
- Firefox 登录 popup 返回原窗口，Chromium 未登录状态不会夺取 Firefox 的焦点或 cookie owner。
- 切换中按键、拖放和粘贴被明确阻止或排队，旧响应不能改变当前 active。
- 隐藏再返回不重建可复用的浏览器连接，不出现旧画面覆盖新画面。

### 批次 2：终端、编辑器输入和 Codex session

**目的**：保证人类连续编程时快捷键、PTY、编辑器端口和 session 状态可靠。

**模块**：

- `ui/src/terminal-focus.mjs`
- `ui/src/terminal-input-chunks.mjs`
- `ui/src/terminal-reconnect.mjs`
- `ui/src/terminal-pending.mjs`
- `ui/src/terminal-clipboard.mjs`
- `ui/src/codex-session-pane.jsx`
- `ui/src/codex-terminal-header.jsx`
- `ui/src/codex-accounts.jsx`
- `ui/src/session-provider.mjs`
- `internal/workbench/terminal.go`
- `internal/workbench/terminal_input_test.go`（仅作为现有契约参考，不重复旧测试）
- `internal/workbench/terminal_session.go`
- `internal/workbench/terminal_recovery.go`
- `internal/workbench/codex_terminal.go`
- `internal/workbench/codex_sessions.go`
- `internal/workbench/codex_accounts.go`
- `internal/workbench/account_store.go`

**实施**：

1. 全局快捷键先询问 FocusManager。终端的 `Ctrl+L`、`Ctrl+D`、`Ctrl+W`、EOF、Escape、IME 和编辑器快捷键不能被 Cage 菜单抢走。
2. keydown、keyup、RemoteView 销毁和窗口失焦形成成对记录。切换或锁定时释放旧修饰键，不能把 Ctrl/Alt/Shift 残留到下一 pane。
3. PTY 写入处理短写、断线和顺序。短写不得报告成功，重连不得重复注入不可幂等的输入。
4. Codex session 使用 `created → starting → running → stopping → stopped/archived/unknown`。结束的 terminal、404 session、stop/archive 超时和外部 writer 竞争都不能恢复为 running。
5. AccountManager、selected account、quota、profile、mobile pinned turn 和 guest schedule 使用同一 account epoch。单账号也不能复用旧快照或 ghost tab。
6. 编辑器端口和终端 attach 绑定 environment/connection generation。端口过期只提示重新连接，不把旧端口交给新 session。

**禁止合并**：不得让终端恢复逻辑直接修改代理出口或账号锁，也不得把 session 删除的未知结果当成成功。

**完成门**：

- 在同一窗口完成终端、编辑器、Firefox、Chromium 之间来回切换，shell 快捷键只作用于当前输入 owner。
- 终端短写、断线、停止、归档、重开和非零退出有明确可继续状态。
- 账号移除/锁定后旧 job、移动 turn、guest schedule 和 Codex terminal 不再产生新副作用。
- 结束 session 不复活，单账号用户不会看到旧 owner、旧 quota 或 ghost tab。

### 批次 3：文件拖拽、上传/下载、剪贴板和终端交付

**目的**：大量书籍、图片和代码文件在切换窗口、滚动、断线和恢复时不丢失、不误交付。

**模块**：

- `ui/src/file-transfer.js`
- `ui/src/browser-uploads.jsx`
- `ui/src/browser-downloads.jsx`
- `ui/src/shared-clipboard.mjs`
- `ui/src/remote-input.js`
- `ui/src/local-terminal-open.mjs`
- `internal/cage/browser-uploads.mjs`
- `internal/cage/browser-downloads.mjs`
- `internal/cage/browser-clipboard.mjs`
- `internal/cage/desktop-files.py`
- `internal/cage/shared-clipboard.py`
- `internal/workbench/browser_files.go`
- `internal/workbench/file_input.go`
- `internal/workbench/remote_files.go`
- `internal/workbench/desktop_file_open.go`
- `internal/workbench/shared_clipboard.go`
- Windows 文件 broker、clipboard 和 attachments 入口

**实施**：

1. chooser、tab、terminal、window 和 source file 都有 owner token。跨窗口 chooser 不能被另一个 tab 的取消动作消费。
2. 传输租约与交付租约分离。传输完成只表示 source 已安全保存，最终 drop、paste、terminal path 或 download ack 必须重新验证 target、geometry、ACL 和 generation。
3. 滚动、resize、切 tab、隐藏 pane 或浏览器重连不会自动取消传输。目标不存在时进入 `unknown`/`failed`，保留源文件和重试入口。
4. direct download 的零字节、部分写入、迟到 finish、窗口关闭和磁盘失败不能报告成功。失败源文件保持可重试，不因清理动作而丢失唯一副本。
5. 剪贴板读取重试只在同一 owner 和权限下进行。Debian 临时文件必须保持正确 UID、模式和 TTL，不能用世界可读文件跨进程传递。
6. 终端附件交付和路径插入使用同一个 commit gate。终端断线后只能显示未确认，不得把文件删除或重复贴入当成恢复。

**禁止合并**：不得用 FocusManager 的输入锁取消后台传输，也不得把“文件已上传”直接当成“文件已送到当前 tab/终端”。

**完成门**：

- Windows host 上拖拽大量文件，途中滚动并切换 Firefox/Chromium/Codex，最终文件只进入用户确认的 target。
- 目标 tab 关闭、连接断开或几何变化时，源文件仍然存在，界面提供可核对结果。
- 下载、上传、剪贴板和 terminal paste 都区分 delivered、unknown、failed、cancelled。
- 同名、同大小和同秒修改时间的文件仍以正确 source identity 交付，不能复用旧路径回执。

### 批次 4：账号、Codex session、能力矩阵和状态文案

**目的**：让用户看到的账号、能力、额度、时区、音频和 session 状态来自同一事实来源。

**模块**：

- `ui/src/codex-accounts.jsx`
- `ui/src/codex-accounts-state.mjs`
- `ui/src/codex-session-pane.jsx`
- `ui/src/session-account.jsx`
- `ui/src/session-account-state.mjs`
- `ui/src/guest-profile.jsx`
- `ui/src/local-terminal-settings.jsx`
- `ui/src/browser-settings.jsx`
- `internal/workbench/codex_accounts.go`
- `internal/workbench/codex_accounts_http.go`
- `internal/workbench/codex_sessions.go`
- `internal/workbench/account.go`
- `internal/workbench/account_epoch.go`
- `internal/workbench/account_store.go`
- `internal/workbench/account_scheduling.go`
- `internal/workbench/guest_profile.go`
- `internal/workbench/browser_language.go`（若存在对应能力入口）

**实施**：

1. UI 只读取 AccountManager/SessionState 的 observed state，不根据旧 localStorage、tab label 或 quota 快照猜测账号。
2. selected account 被禁用、全部账号被禁用、移除和锁定都提供明确恢复路径。禁止 silent fallback 到旧账号或默认账号。
3. CapabilityMatrix 由 host、guest、browser 和 connection 共同报告。语音输出、编辑器端口、语言、时区、远程 Windows 设置和缓存维护显示实际来源与 pending-reboot/degraded 状态。
4. 文案区分“Windows host”“Debian guest”“Windows guest”“Firefox”“Chromium”。不得把虚拟机能力误写成 Windows host 已应用。
5. 账号和 session 的旧回执按 epoch、owner 和 request ID 丢弃。profile、quota、schedule、archive 和 remove 的 unknown 结果不能自动恢复。

**完成门**：用户从早上语音、白天 Firefox 资料查询、晚上 Codex 编程切换时，状态文案始终说明实际环境和下一步动作。所有不可用功能都有明确原因，而不是按钮无响应。

### 批次 5：缓存、长任务和关闭恢复

**目的**：保证连续使用数小时、睡眠唤醒和多窗口操作不会越来越卡或重新加载旧内容。

**模块**：

- `ui/src/display-perf.mjs`
- `ui/src/session-poll.mjs`
- `ui/src/browser-data-state.mjs`
- `ui/src/browser-data.jsx`
- `ui/src/codex-terminal-header.jsx`
- `ui/src/chatgpt-desktop.jsx`（若存在对应入口）
- `internal/cage/browser-visibility.mjs`
- `internal/cage/browser-agent.mjs`
- `internal/cage/browser-agent-keepalive.test.mjs`（仅作契约参考）
- `internal/workbench/session_hold.go`
- `internal/workbench/session_hold_watch.go`
- `internal/workbench/terminal_recovery.go`

**实施**：

- outputSeen、status、Firefox stream、browser metadata 和 session list 使用 owner-scoped bounded cache。缓存条目携带 owner、generation、last-used 和可重建标记。
- 隐藏 viewer 只降低刷新，connection、transfer、login context 和活动 Codex output 仍由 lease 保活。
- 连接关闭、环境停止、窗口退出和账号锁定统一调用 teardown。页面关闭时未确认的外部动作写入 durable journal，恢复时只根据有效 lease/heartbeat 继续。
- 清理先淘汰无 owner 历史，再释放可重建中间状态。不能用全局定时清空替代生命周期。

**完成门**：连续创建、切换和关闭大量 session 后，资源增长有上限。睡眠唤醒后不出现旧画面覆盖新画面，正在传输或运行的任务不会因 pane 隐藏被误取消。

### 批次 6：Windows 人类连续操作验收

**目的**：用真实工作节奏验证前五批的组合行为，不扩展 Cloud Desktop/T3 范围。

**脚本**：

1. Windows host 启动 Cage，Debian guest 恢复，确认 host/guest/Firefox/Chromium 的能力和时区来源。
2. Firefox 完成 Google/ChatGPT 登录，Chromium 保持独立登录状态。来回切换时不重新加载可复用页面。
3. 语音输入和输出期间切换浏览器、Codex 和编辑器。焦点不能被音频或 toast 抢走。
4. 拖入多本书、图片和代码文件，滚动、调整窗口、切换 tab，再回到原目标确认交付。
5. 打开多个 Codex terminal 和编辑器，执行复制、粘贴、`Ctrl+L`、`Ctrl+D`、`Ctrl+W`、EOF、停止、归档、重开和项目切换。
6. 让 Windows 睡眠/唤醒，制造浏览器半开连接、终端断线和短暂代理暂停，确认 UI 显示 pending、unknown 或恢复，而不是假成功。
7. 使用两个 Cage 窗口并行修改项目和设置，检查迟到回执不会覆盖新选择。
8. 关闭窗口或 guest，确认源文件、日志和未确认副作用按照 lease/TTL/journal 规则恢复。

**完成标准**：

- 人类连续操作不需要反复点击来“碰运气”。每次切换都有明确 pending 或 active 状态。
- 视觉 active、后端 active、键盘输入 target 和文件交付 target 始终可对账。
- 浏览器登录、语音、终端、编辑器、文件、Codex session 和代理状态互不夺取焦点或跨 owner 泄漏。
- 任何无法确认的动作都能恢复、重试或核对，不能静默丢失输入、文件或账号状态。
- Windows host + Debian guest 是主结论。Windows guest 作为独立能力矩阵行验收，不能把它的结果冒充 Debian guest。

### 批次 7：独立反方评审和发布门

**目的**：判断“改完不会产生新的 U/B 问题”是否有证据，而不是依靠施工方自评。

反方组只审新增施工差异和共享 primitive，重点故障注入包括：

- activate、login popup、SSE、terminal 和 file delivery 的迟到回执
- Firefox/Chromium 并行、WebView2 新窗口、MFA 返回和 profile 隔离
- modifier key 残留、IME、modal/菜单/terminal 焦点恢复、split pane
- PTY 短写、终端断线、session 404、stop/archive unknown、账号锁和移除
- 大文件上传、滚动/resize/tab switch、跨窗口 chooser、剪贴板首次失败、磁盘空间不足
- Windows 睡眠唤醒、Debian guest 重启、Windows guest 能力不支持、pending-reboot 和 degraded
- cache 上限、viewer 隐藏、connection teardown、页面关闭和恢复 journal

每个故障注入必须证明四件事：旧 target 不能接收新副作用，当前 target 不会丢失，用户得到可行动的状态，安全边界仍 fail-closed。反方组未确认的批次不能合并到下一批。

## 4. 必须一起修改的模块组

| 组合 | 必须一起施工的原因 |
| --- | --- |
| FocusManager + viewer/connection generation + browser login | 只修焦点会让旧连接继续收到输入，必须同时校验激活代次和 popup owner。 |
| terminal input + PTY short-write + Codex session state | 键盘可靠性、短写回执和 session 生命周期共同决定“用户是否真的执行了命令”。 |
| file transfer + chooser owner + drag geometry + clipboard + terminal delivery | 文件传输完成不等于交付完成，所有最终 target 必须在同一 commit gate 重验。 |
| AccountManager + account epoch + Codex session + guest schedule + quota/profile | 单账号、移动端和 guest 都会制造旧 owner，不能分入口修。 |
| viewer lifecycle + SSE/keepalive + bounded cache + teardown | 隐藏、重连和资源清理是同一生命周期，单独定时清理会误伤活动任务。 |
| CapabilityMatrix + Windows host/Debian guest reporting + settings文案 | 用户必须知道能力属于哪个环境、是否需要重启，不能由前端猜测。 |

以下组合刻意不合并：

- `FocusManager` 不负责 `EgressPolicy`、账号 ACL 或文件删除。
- 浏览器进程退出不替代 viewer/connection teardown。
- pane 隐藏不触发文件传输取消或 session 停止。
- UI 的 pending 文案不替代服务端 commit point。
- Windows host 控制面策略不直接改写 Debian guest 数据面策略。

## 5. 提交、回滚和新问题防护

### 5.1 每批提交门

每批只提交该批模块和对应文档/故障夹具。提交前检查：

- 新的异步回调是否携带 `OperationContext`。
- 新的外部副作用是否有 owner、lease、commit point 和 unknown 分支。
- 新的缓存、watcher、timer 是否有 bounded budget 和 teardown。
- 新的键盘/鼠标监听是否经由 FocusManager，是否处理 keyup、IME 和销毁。
- 新的文件临时副本是否有 ACL、TTL、源身份和失败保留规则。
- 新的 network/account 动作是否调用现有 fail-closed gate，而不是通过 UI 直接旁路。
- 是否新增了全局 localStorage、全局 singleton、直接 transport、未绑定的 `window` 监听或无 owner 的 kill。

### 5.2 回滚

每批都使用 feature flag 或双读兼容期，旧路径保留到该批独立门通过。回滚只撤销本地状态和未提交意图。已经发生的外部登录、文件写入、账号锁定、代理暂停或 session stop 不做猜测性反向动作，无法确认时保留 `unknown` 并提供核对入口。

批次 1 回滚到旧 viewer 时必须继续释放旧键；批次 2 回滚时不得重新启用已结束 terminal 的自动恢复；批次 3 回滚时必须保留源文件和传输 journal；批次 4/5 回滚时保留 account epoch、generation 和 cache teardown，不能恢复旧全局快照。

### 5.3 不重复旧测试

本方案不是测试清单。已经完成的旧全量测试不因施工方案重新运行。每批只新增最小的、此前没有覆盖的契约或故障注入，围绕该批的共享原语验证迟到回执、失焦、短写、unknown、租约失效和环境代次。Windows host + Debian guest 的真实人类路径属于批次 6 的新验收，不用已有 smoke 结果代替。

## 6. 最终发布判断

只有在批次 0–6 的完成门全部通过，且批次 7 的独立反方组确认没有新增 U/B 失败模式时，才可以认为 Cage 的人体工学施工完成。该结论只覆盖 GPT/Codex、Windows host + Debian guest 主路径及明确列出的辅助环境，不宣称虚拟机、代理、浏览器指纹或官方应用“不可检测”。网络/IP/代理的 N 方案仍按独立网络施工文档和共同 generation/lease 契约验收。

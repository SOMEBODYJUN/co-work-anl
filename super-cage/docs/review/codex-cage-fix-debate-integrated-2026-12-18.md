# GPT/Codex Cage 统一修复辩论与实施统筹稿

日期：2026-12-19  
文件名按本轮审查约定保留 `2026-12-18` 后缀  
范围：GPT/Codex Cage，Windows 主机、Debian 客机、Windows 客机、Chromium、Firefox、ChatGPT、Codex 终端、编辑器、文件、剪贴板、账号和代理链路  
状态：只讨论修复方案，不修改产品代码，不把任何条目标为已解决

## 结论先行

本轮已经从问题发现阶段进入修复方案辩论阶段。问题清单仍以 `codex-cage-issue-map-complete-2026-12-18.md` 为逐条分母，当前 `O` 范围条目继续排除。Cloud Desktop、T3 Code、Orca、Claude Desktop 和 Science 历史条目只保留追溯索引，不在 GPT/Codex 方案中投入改动。

所有 `N`、`U` 和 `B` 条目保持同等最高优先。这里的分类只用于确定共享修复原语和验收路径，不代表可以先做一小部分再把剩余条目降级。

辩论后的统筹意见如下。

1. 不应逐条打补丁。大多数条目的共同根因是异步操作缺少可核对的上下文、租约、提交点和未知结果。逐条修会复制状态分裂，并让迟到回执继续覆盖新状态。
2. 也不应把所有状态压成一个全局计数器。窗口切换、pane 隐藏、连接重建、环境重启、账号锁和单个操作取消的影响范围不同。必须保留分层代次。
3. 网络隔离与人体工学需要共享状态契约，但不应让一个万能模块包办所有副作用。出口策略、账号 epoch、文件交付、焦点和视图生命周期各有自己的所有权边界，依靠公共上下文和结果协议连接。
4. 产品代码开始修改前，先冻结以下共享契约，并由独立组反驳。契约一旦变更，所有依赖它的 issue 映射和回归场景必须重新评审。
5. 任何外部副作用未确认时只能进入 `unknown`。不得自动重试副作用，不得显示成功，不得因为页面隐藏或窗口切换而删除唯一文件或复活旧会话。

## 方案的共同判定标准

每个候选方案都按同一组问题审查。

- 能否证明出口、账号、环境、连接、项目、文件和输入目标没有越界。
- 能否把用户的点击、拖拽、发送、停止、取消和切换意图保存到最终可见结果。
- 迟到、重复、断线、崩溃、重启、锁定和磁盘满时是否保持可核对。
- Windows 主机与 Debian 客机是否成立，Windows 客机是否有明确能力结果。
- 一个共享修复改动是否会让另一个入口出现新的旁路、误报或资源泄漏。
- 是否能在独立评审中用源码不变量、故障注入和目标机证据复现。

“看起来顺滑”不能作为通过条件。必须同时证明真实外部副作用和用户看到的状态一致。

## 最少共享修复原语

下表是把当前 active issue 映射到的最小公共集合。它不是把不同领域强行合并成一个实现，而是规定每个领域必须共享的状态边界。逐条 owner 和 source invariant 仍以完整映射文件为准。

| 原语 | 负责的共同不变量 | 主要 issue 族群 | 必须与之配合 | 不应吸收的职责 |
| --- | --- | --- | --- | --- |
| `OperationContext` | 每个请求、后台 job、guest 回执和界面动作带有 environment、connection、account、project、target、intent、request 和 owner 身份 | 全部 N、U、B，尤其 `ACCOUNT-*`、`NET-*`、`NATIVE-ACTION-*`、`CODEX-*` | 分层代次、结果状态、租约 | 不直接决定网络允许与否，不直接管理焦点 |
| `GenerationLease` | 用分层代次和短租约拒绝旧请求，防止迟到回执产生新副作用 | `NET-SAFETY-PAUSE-RENEW-RACE-01`、`BROWSER-EVENT-HALFOPEN`、`TERMINAL-ATTACHMENT-DISCONNECT-COMMIT-01`、`UX-BROWSER-ACTIVATE-*` | `OperationContext`、`IntentState`、`DurableJournal` | 不把普通 pane 隐藏误当成连接撤销，不负责文件内容身份 |
| `IntentState` | 用户想做什么和系统已观察到什么分开保存，成功、失败、取消、未知有不同终态 | `CANDIDATE-UX-*`、`PROJECT-SHARE-OPEN-FAIL`、`CODEX-ARCHIVE-*`、设置与会话条目 | `GenerationLease`、`FocusManager`、`DurableJournal` | 不代表外部副作用已经发生，不能单独替代提交确认 |
| `ResultProtocol` | `confirmed`、`failed`、`cancelled`、`unknown` 的语义在前端、服务端和客机一致 | 文件、停止、归档、下载、认证、网络连接和账号 mutation | 每个领域 owner | 不自动重试 unknown，不把 HTTP 200 当成外部成功 |
| `DurableJournal` | 跨文件、host/guest、账号和运行时状态的更新有版本、提交点、恢复顺序和备份 | `RUNTIME-CONFIG-STOP-NONATOMIC-01`、`PERSIST-TEMP-01`、`DIAGNOSTICS-LEGACY-EXPORT-DATA-LOSS-01`、账号 roster、session metadata | `IntentState`、`OwnerLease`、启动恢复器 | 不记录明文凭据，不替代网络 gate |
| `EgressPolicy` | 所有 guest 数据流和明确声明的 host 维护流使用同一目标解析和最终闸门检查 | `NET-01`～`NET-20`、`NET-SUBSCRIPTION-EGRESS-PRIVATE-01`、Firefox DNS、WebRTC、Wintun、代理订阅 | `GateLifecycle`、`OperationContext`、账号 epoch | 不把 host 控制面自动当成 guest 数据流，不由 UI 猜测隔离状态 |
| `GateLifecycle` | pause、lock、renew、重连和失败的并发路径按 desired/observed 状态 fail-closed | `NET-SAFETY-PAUSE-RENEW-RACE-01`、`ACCOUNT-LOCK-ACTIVE-JOB-01`、`NET-WIN-RECONNECT-01` | `EgressPolicy`、`AccountManager`、`ProcessOwner` | 不直接管理 OAuth UI，不因刷新订阅而擅自恢复用户暂停意图 |
| `AccountManager` | source、subject、默认 `~/.codex`、roster、CODEX_HOME、selected account、quota、mobile owner 和 guest manifest 由同一 account epoch 约束 | `ACCOUNT-*`、`CODEX-QUOTA-STALE`、`CODEX-OWNER-STALE`、`CODEX-GHOST-TAB`、`CODEX-REMOVE-SELECTION`、`M-05`～`M-07` | `GateLifecycle`、`CodexSessionState`、`DurableJournal` | 不把同邮箱当作同身份，不删除仍需核对的旧来源 |
| `CodexSessionState` | placeholder、running、ended、archive、purge、schedule 和 recovery 有单一状态机，结束对象不能复活 | `CODEX-CREATE-PLACEHOLDER-GHOST-01`、`TERMINAL-RECOVERY-ENDED-STATE-01`、`CODEX-ARCHIVE-STOP-RESULT-DROPPED-01`、`CODEX-PURGE-EXTERNAL-RACE-01`、`CODEX-SCHEDULE-REMOVE-STALE-01` | `OperationContext`、`AccountManager`、`DurableJournal` | 不把会话显示状态当成进程存活证明 |
| `ProcessOwner` | Windows 进程、relay、terminal 子孙和 listener 由 owner、startup nonce、Job Object 或 process group 管理 | `WIN-PROC-01`、`WIN-LIFE-01`～`WIN-LIFE-03`、`WIN-AGENT-01`、`WIN-DISPLAY-01`、tailnet listener | `GateLifecycle`、`AccountManager`、`ConnectionLifecycle` | 不用“杀整个树”替代 owner 归属，不误杀浏览器本体 |
| `ConnectionLifecycle` | connection、SSE、WebSocket、Firefox hidden stream 和 reconnect 按 connection generation 收敛 | `BROWSER-EVENT-HALFOPEN`、`BROWSER-SSE-NO-PANE-KEEPALIVE-01`、`FIREFOX-HIDDEN-STREAM`、`NET-WIN-RECONNECT-01` | `GenerationLease`、`ViewerLifecycle`、`ProcessOwner` | 不因视觉隐藏取消必须继续的传输 |
| `ViewerLifecycle` 与 `BoundedCache` | viewer 隐藏只影响刷新和最小事件通道，真正 connection teardown 才撤销连接资源，缓存和 stream 有界 | `AUDIO-RECONNECT-STALE`、`FIREFOX-RESOURCE-UNBOUNDED`、`CODEX-OUTPUT-SEEN-UNBOUNDED-01`、`CHATGPT-DESKTOP-STATUS-CACHE-UNBOUNDED-01` | `ConnectionLifecycle`、`FocusManager` | 不让旧 viewer 继续接收输入，不以无限缓存保留恢复能力 |
| `FocusManager` | 视觉 active、后端 active、RemoteView、输入 target、modal owner 和返回焦点一致 | 全部焦点、快捷键、Firefox/Chromium/ChatGPT 登录、拖放和 terminal 输入条目 | `OperationContext`、`GenerationLease`、`ViewerLifecycle` | 不直接决定代理出口，不通过前端 active 样式宣称后端已切换 |
| `FileTransaction` 与 `ClipboardBroker` | selection、owner lease、stage、hash、deliver、ack、cancel、ACL、TTL 和孤儿回收可核对 | `F-01`～`F-08`、`WIN-FILE-*`、`DEB-DL-*`、`MOBILE-FILE-*`、`LINUX-CLIPBOARD-*`、拖拽与粘贴 | `OperationContext`、`FocusManager`、`DurableJournal` | 不在 ack 前删除唯一 source，不把上传完成等同于路径已贴入 |
| `TerminalDelivery` | terminal lease、PTY 写入确认、WebSocket/connection generation 和文件交付分开确认 | `TERMINAL-ATTACHMENT-DISCONNECT-COMMIT-01`、`UX-TERM-PTY-SHORT-WRITE-01`、`S-08` | `FileTransaction`、`ConnectionLifecycle`、`ResultProtocol` | 不把文件 stage 成功当作 terminal paste 成功 |
| `CapabilityMatrix` | Windows host、Debian guest、Windows guest、浏览器和连接的 supported、unsupported、pending-reboot、degraded 统一来自后端声明 | `WIN-VOICE-01`、`WIN-OUTPUT-LINK-01`、语言、地区、时区、音频、编辑器、设备链接和远程设置 | `IntentState`、`OperationContext`、`FocusManager` | 不隐藏能力差异，不让 UI 以猜测替代真实平台状态 |

这些原语的数量已经不能再安全压缩。进一步把 `EgressPolicy`、`AccountManager`、`FocusManager` 和 `FileTransaction` 合成一个通用类会丢失权限模型和回滚边界。相反，`OperationContext`、代次、结果协议和持久日志应当成为所有原语的底层公共契约。

## 争议一，逐条修复还是共享原语

### 逐条修复方案

每个 issue 在自己源码附近加一个条件判断，尽快让现有复现步骤通过。它的优点是改动面小，容易把单个 UI 现象标成修好。

### 反方意见

逐条修复不能解决同一迟到响应在项目、浏览器、Codex、下载和账号入口重复出现的问题。每个入口会采用不同的 stale 判定、重试方式和成功文案。一个入口保留唯一 source，另一个入口却在 cancel 时删除它，最终仍会出现跨窗口和跨层的矛盾。安全边界与用户界面会继续分裂。

### 统筹决策

先冻结公共上下文、分层代次、结果协议和 journal，再按 owner 原语接入。逐条 issue 只作为映射和验收场景，不允许新增旁路状态机。

## 争议二，一个全局 generation 还是分层 generation

### 单一全局计数器方案

任何切换、暂停、重启或窗口关闭都递增一个数字。所有旧操作看到数字变化就取消。

### 反方意见

普通 pane 切换会取消仍应继续的下载、登录或文件 stage。隐藏 Firefox 会让认证失效，浏览器切回后重新加载。反过来，如果为了保留长任务而不递增，账号锁或环境重启又可能让旧网络连接继续存在。单一计数器无法表达不同事件的影响范围。

### 统筹决策

采用至少四层代次。

| 代次 | 触发事件 | 失效对象 | 保留对象 |
| --- | --- | --- | --- |
| `environment_generation` | 客机启动、停止、重启、宿客切换 | 环境内全部连接、进程和文件 delivery lease | 已持久化的 intent 和可核对 source |
| `connection_generation` | 代理重建、网络重连、WebSocket/SSE 终止 | 当前连接、流和连接绑定的输入 | 不依赖该连接的已 stage 文件和用户 intent |
| `account_epoch` | 锁定、登出、切换身份、凭据替换 | 旧账号请求、quota、vault、tailnet、proxy job、Codex owner | 可审计的历史结果和不含秘密的 source metadata |
| `operation_generation` | 单次取消、重复提交、目标改变 | 当前 operation lease、该 operation 的回执 | 其他 owner 的并行操作 |
| `viewer_generation` | pane 隐藏、视图切换、滚动和显示重建 | 视图刷新、视觉输入路由 | 必须继续的后台传输、登录和最小事件通道 |

任何代码只能使用自己拥有的最窄层级来取消操作。环境、连接和账号失效可以向下级传播，viewer 失效不能向上级传播。

## 争议三，万能 rollback 还是提交点与 unknown

### 万能 rollback 方案

错误发生后尽可能把内存、文件、连接和界面恢复到点击前状态。

### 反方意见

外部系统可能已经收到请求，文件可能已经被消费，网络 gate 可能已实际打开，终端可能已经写入部分字节。假设所有副作用都能回滚会制造更严重的假成功。失败回调迟到时还可能把新状态回滚掉。

### 统筹决策

每个 owner 必须定义提交点和观察窗口。

- 提交前失败可以明确 `failed`，且拥有安全的本地回滚。
- 提交后但未收到外部确认时进入 `unknown`，保留 source、intent 和核对入口。
- 只有确认外部状态后才进入 `confirmed`。
- `unknown` 不得自动重试带副作用的请求。用户若选择重试，必须生成新的 request、operation lease 和核对上下文。
- UI 需要显示正在确认、未知和可恢复动作，不能用“失败”掩盖可能已发生的上传、发送、删除或连接。

## 争议四，所有流量一个代理入口还是按策略上下文

### 一个代理入口方案

所有 host、guest、维护下载、浏览器 packet、DNS、WebRTC 和订阅都走同一代理函数。这样代码最少，出口检查集中。

### 反方意见

宿主控制面建立客机的 bootstrap 可能需要不同出口。若把控制面也套入 guest data policy，首次启动会被自己阻塞。若把所有例外放开，又会形成无界旁路。一个入口若缺乏明确 policy context，审查者无法证明哪条流可访问哪个目标。

### 统筹决策

统一目标解析器和最终 gate 检查，但每次连接必须声明 `guest-data`、`host-control` 或 `maintenance` policy context。三种上下文的允许目标、凭据和日志字段分开。所有重定向、DNS 解析结果、CONNECT/SOCKS 握手、WebRTC candidate 和 Wintun packet 在最终建立或写包前再次检查。host control 的允许不代表 guest data 已隔离。

## 争议五，刷新订阅是否算恢复联网

### 刷新即恢复方案

用户点刷新代理订阅时，顺便打开 gate，减少用户还要点一次恢复。

### 反方意见

用户可能只是想获取新节点而仍然保持手动暂停。刷新动作改变联网意图会让 UI 显示暂停却实际有连接，或者让自动恢复绕过账户锁和安全 monitor。

### 统筹决策

刷新只更新候选配置和节点。`desired_closed` 只有明确恢复、切换代理并成功取得新 gate lease 后才变为 `opening`。renew 末端重新检查 desired state、account epoch 和 network generation。暂停与刷新并发时旧 gate 进入 `draining`，不允许刷新回调把 gate 重新打开。

## 争议六，账号按邮箱合并还是保留来源身份

### 邮箱合并方案

同一个邮箱视为同一个 GPT 身份，方便统一 quota、UI 和登录缓存。

### 反方意见

不同 provider、不同 source、不同 `CODEX_HOME`、移动 pinned turn 和 guest manifest 可能拥有不同 subject、权限和 cookie。邮箱只是显示字段，不能证明 session、quota、vault 或网络 lease 可互换。合并会把旧账号的迟到回执写进新账号。

### 统筹决策

账号 identity 至少保留 source、provider、subject、CODEX_HOME、selected account、account epoch、quota cache key、browser vault owner 和 guest manifest version。显示名称可合并，执行身份不能合并。锁定或登出先递增 epoch，再撤销 proxy、tailnet、vault、native proof、terminal lease、mobile queue 和 guest process。旧 epoch 的回执在入口和提交点都拒绝。

## 争议七，停机时杀掉全部进程还是按 owner 清理

### 杀树方案

Windows 主机关闭 Cage 时递归结束所有子进程，确保没有残留网络。

### 反方意见

浏览器本体、用户自有编辑器或不属于 Cage 的进程可能与 relay 共用父子关系。粗暴杀树会破坏正在进行的用户工作，也无法证明旧 listener、socket 或凭据已清理。

### 统筹决策

每个 Cage 启动拥有 startup nonce。进程、listener、临时目录、socket 和路由都带 owner、environment、account epoch 和 nonce。Windows 使用 Job Object 或明确 process group，停止顺序先撤销 gate，再 drain 连接和 queue，最后清理 owner 范围的子孙。无法确认的进程进入 `unknown` 并阻止报告安全关闭。

## 争议八，临时文件加原子 rename 是否足够

### 只用 temp+rename 方案

每个状态文件先写临时文件，调用 flush 后原子 rename。实现简单，能防止半行 JSON。

### 反方意见

manifest、roster、tailnet key、proxy state、session metadata 和 host/guest 文件交付之间仍可能跨文件半提交。一个文件已替换，另一个还未写入，重启后会出现旧账号仍有新连接或文件 source 已删除但 ack 未记录。

### 统筹决策

单文件状态使用 temp、flush、目录 flush、原子 rename 和上一版本备份。跨文件或跨 host/guest 状态使用 `DurableJournal`，记录 intent、版本、提交点、补偿动作和恢复顺序。启动恢复器先读取 journal，再校验 owner、generation、hash 和运行进程，不依据旧 `running` 字段自动复活对象。

## 争议九，pane 隐藏时取消一切还是保留后台操作

### 隐藏即取消方案

不活动 pane 只降低刷新和保留最小事件通道；切到 Firefox 或终端不会自动停止仍持有 operation/connection lease 的长流或下载。只有明确取消、connection teardown、target change、账号/环境撤销才停止副作用。

### 反方意见

用户在拖拽书籍、等待 ChatGPT 登录、下载大文件或跑长终端任务时，切换 pane 是正常动作。把视觉切换当取消会让用户重复操作，产生“又重新加载”的疲劳。若 UI 没有清晰提示，用户会误以为操作已继续。

### 统筹决策

`viewer_generation` 只降低刷新频率和输入路由，后台下载、登录和必要事件保留最小通道。目标改变、连接重建、账号锁和环境停止才撤销对应 lease。切回时必须重新核对 target、hash、operation generation 和 connection generation。若副作用未知，显示可核对状态，不自动重复。

## 争议十，unsupported 入口隐藏还是能力矩阵

### 直接隐藏方案

当前平台不能做的按钮不显示，减少用户遇到错误。

### 反方意见

隐藏会让用户不知道为什么 Windows guest 没有某能力，也会让远程设置、时区、语音、编辑器端口和浏览器语言看起来像随机消失。更新或重启后能力可能变化，前端旧缓存会继续展示错误入口。

### 统筹决策

后端发布 `CapabilityMatrix`。每项能力至少有 `supported`、`unsupported`、`pending-reboot` 和 `degraded`。UI 和 API 消费同一快照并显示原因、所需动作和恢复入口。能力快照绑定 environment 与 connection generation，不能由前端本地猜测。用户不需要看到无法执行的按钮，但需要看到可理解的状态和下一步。

## 不能合并的边界

以下边界必须保持独立，否则一个共享修复会制造新的安全或体验风险。

| 必须分开 | 原因 | 允许共享的部分 |
| --- | --- | --- |
| host control 与 guest data egress | bootstrap、维护下载和用户数据流的信任目的不同 | 目标解析器、最终安全 gate、审计字段格式 |
| `account_epoch` 与 `viewer_generation` | 账号锁必须撤销旧凭据和连接，视图隐藏不能登出用户 | 都携带在 OperationContext 并在提交点校验 |
| 文件 source lease 与终端 paste lease | 文件被消费和字符是否写入 PTY 是两个外部副作用 | 共享 request id、result protocol 和 unknown 语义 |
| `connection_generation` 与 `operation_generation` | 重连可能保留 intent，单次取消不应关闭其他连接 | 分层验证规则和撤销传播方向 |
| Codex session state 与浏览器 viewer state | 会话终态不能由视图关闭决定，视图关闭不能结束客机进程 | 共享 context、owner 和恢复 journal |
| Windows host process owner 与 guest process owner | 不同操作系统的清理和权限机制不同 | owner identity、startup nonce、generation 和审计字段 |
| UI pending 与外部 confirmed | pending 是用户意图，confirmed 需要外部事实 | 共享 request id、状态枚举和恢复入口 |
| 缓存清理与安全 revoke | 清理旧画面不等于撤销网络和凭据 | 共享 connection/account generation 触发通知 |

## 按共享原语映射问题族群

以下不是重复逐条台账，而是修复讨论时的合并单元。每个合并单元必须一次性建立契约，再由其 issue 场景逐项验收。

### 上下文、代次与结果协议

覆盖全部 `N/U/B` 条目，特别是 `ACCOUNT-DEFAULT-CACHE-EPOCH-01`、`ACCOUNT-MUTATION-AFTER-LOCK-01`、`NET-SAFETY-PAUSE-RENEW-RACE-01`、`BROWSER-EVENT-HALFOPEN`、`NATIVE-ACTION-CROSS-GENERATION-01`、`CODEX-ARCHIVE-STOP-RESULT-DROPPED-01`、`TERMINAL-ATTACHMENT-DISCONNECT-COMMIT-01` 和 `RUNTIME-CONFIG-STOP-NONATOMIC-01`。

共同改动必须包括请求身份、owner、分层 generation、lease 失效传播、结果状态和未知恢复入口。它们不能各自在 UI、HTTP handler、guest script 和 Windows bridge 重复定义 stale。

### 网络出口与 gate 生命周期

覆盖 `NET-01`～`NET-20`、`NET-SUBSCRIPTION-EGRESS-PRIVATE-01`、`NET-HOST-PUBLICIP-RESERVED-01`、`NET-SAFETY-PAUSE-RENEW-RACE-01`、`NET-WIN-WINTUN-SEND-DROP-01`、Firefox DNS/重定向、WebRTC、代理订阅、Windows packet relay、`ACCOUNT-LOCK-ACTIVE-JOB-01` 和 `NET-WIN-RECONNECT-01`。

共同改动必须包括地址族和保留地址策略、redirect 逐跳重检、DNS 解析与连接目标绑定、policy context、desired/observed gate、短租约、pause/lock/renew 并发、Wintun 失败关闸和旧连接 drain。浏览器界面只展示 gate 观察结果，不可自行推断“已隔离”。

### 账号、凭据、Codex session 与 guest schedule

覆盖 `ACCOUNT-*`、`CODEX-QUOTA-STALE`、`CODEX-OWNER-STALE`、`CODEX-GHOST-TAB`、`CODEX-REMOVE-SELECTION`、`CODEX-MANUAL-SELECT-DISABLED-01`、`CODEX-ALL-ACCOUNTS-DISABLED-01`、`CODEX-MOBILE-ACCOUNT-REMOVE-RACE-01`、`CODEX-PANE-STALE-404-01`、`AGENT-SCHEDULER-STALE-SELECT-01`、`CODEX-CREATE-PLACEHOLDER-GHOST-01`、`TERMINAL-RECOVERY-ENDED-STATE-01`、`CODEX-PURGE-EXTERNAL-RACE-01`、`CODEX-SCHEDULE-REMOVE-STALE-01` 和 `AGENT-ACCOUNT-REMOVE-GUEST-SCHEDULE-STALE-01`。

共同改动必须先确定 identity subject 与 source，再以 account epoch 约束 quota、roster、vault、tailnet、proxy、mobile queue、Codex owner 和 guest manifest。session state machine 处理 placeholder、running、ended、archive、purge 和 recovery。账号移除的 guest schedule 使用 durable dirty marker 和 retry queue，不能用一次 HTTP 成功代替客机实际收敛。

### 进程、连接和视图生命周期

覆盖 `WIN-PROC-01`、`WIN-LIFE-01`～`WIN-LIFE-03`、`WIN-AGENT-01`、`WIN-DISPLAY-01`、`BROWSER-EVENT-HALFOPEN`、`BROWSER-SSE-NO-PANE-KEEPALIVE-01`、`FIREFOX-HIDDEN-STREAM`、`FIREFOX-RESTART-MISSING`、`NET-WIN-RECONNECT-01`、`AUDIO-RECONNECT-STALE`、`FIREFOX-RESOURCE-UNBOUNDED`、`CODEX-OUTPUT-SEEN-UNBOUNDED-01` 和 `CHATGPT-DESKTOP-STATUS-CACHE-UNBOUNDED-01`。

共同改动必须区分 process owner、connection generation 和 viewer generation。隐藏视图只能降频和释放非必要缓存。连接断开才清除连接资源，环境停止或账号锁先关 gate 再 drain。Windows relay 的停止不能误杀浏览器本体，客机进程恢复不能依赖旧 `running` 标记。

### 焦点、输入、浏览器切换和登录

覆盖全部 `UX-*FOCUS*`、`UX-BROWSER-ACTIVATE-*`、`UX-REMOTE-KEYS-SWITCH-RELEASE-01`、`UX-CHATGPT-LOGIN-FOCUS-01`、`UX-LOGIN-POPUP-RETURN-01`、`FIREFOX-OAUTH-DUPLICATE-01`、`FIREFOX-JOB-PREVIOUS-UNDEFINED-01`、`CHATGPT-JOB-PREVIOUS-UNDEFINED-01`、`WIN-BROWSER-LOGIN-TTL-01`、`WIN-BROWSER-INPUT-02`、`WIN-LOCK-INPUT-RESET-01`、`BROWSER-DROP-COORDINATE-DRIFT-01` 和 `BROWSER-UPLOAD-TAB-SWITCH-01`。

共同改动必须由 FocusManager 管理 request、activating、active、rollback 和 unknown，且把视觉 active、后端 active、RemoteView、输入连接、modal owner 和登录 popup 绑定到同一 target。切换时释放所有修饰键。拖放和粘贴在最终提交前重新检查 tab、几何、terminal lease 和 connection generation。空 `previousID` 不能被当成有意义的历史任务 ID。

### 文件、剪贴板、下载和终端交付

覆盖 `F-01`～`F-08`、`WIN-FILE-01`～`WIN-FILE-14`、`WIN-FILE-OPEN-EXPIRY`、`WIN-FILE-CHOOSER-CROSS-TAB-CANCEL-01`、`DEB-DL-DIRECT-PARTIAL`、`DEB-DL-DIRECT-ZERO`、`MOBILE-FILE-VERSION-STALE`、`MOBILE-UPLOAD-OVERWRITE-RACE`、`MOBILE-UPLOAD-CONCURRENCY-MEMORY-01`、`MOBILE-UPLOAD-NO-CANCEL-01`、`DESKTOP-OPEN-CLAIM-BUSY`、`WIN-DL-FAILED-SOURCE-IMMORTAL`、`HOST-FILE-SELECTION-CONSUME-01`、`LINUX-CLIPBOARD-COLLECT-GATE-01`、`LINUX-CLIPBOARD-IMPORT-WORLD-READ-01`、`WIN-CLIPBOARD-READ-RETRY-01`、`TERMINAL-ATTACHMENT-DISCONNECT-COMMIT-01`、`UX-TERM-PTY-SHORT-WRITE-01`、`BROWSER-UPLOAD-CANCEL-HIDDEN` 和 `BROWSER-AUTH-URL-PERSIST-01`。

共同改动必须明确 selection token、owner lease、source identity、stage/hash/deliver/ack/cancel、ACL、TTL、空间配额和孤儿回收。Windows 最终发布使用 temp、`FlushFileBuffers` 和 rename。Debian clipboard 只允许受控 UID 或 group 读取。认证 URL 不落盘到不受控历史。文件 ack 和 terminal paste ack 分开确认，消费端已收到后不能删除唯一 source。

### 项目、设置、偏好和能力矩阵

覆盖 `CANDIDATE-UX-02`～`CANDIDATE-UX-13`、`CANDIDATE-UX-16`、`CANDIDATE-UX-17`、`CANDIDATE-UX-21`～`CANDIDATE-UX-28`、`PROJECT-SHARE-OPEN-FAIL`、`BROWSER-SETTINGS-DIRTY-DISCARD`、`WIN-SETTINGS-PARTIAL-APPLY-01`、`WIN-SETTINGS-PENDING-APPLY-01`、`UX-TIMEZONE-DISPLAY-SPLIT-01`、`WORKBENCH-HOME-TIME-01`、`FIREFOX-BROWSER-LANGUAGE-SPLIT-01`、`WIN-REMOTE-LOCALE-PENDING-REBOOT-01`、`UX-REMOTE-WINDOWS-REGION-UNSUPPORTED-01`、`UX-NATIVE-CACHE-MAINTENANCE-UNSUPPORTED-01`、`UX-WINDOWS-SYSTEM-LANGUAGE-MISLABEL-01`、`WIN-VOICE-01`、`WIN-OUTPUT-LINK-01`、`WIN-EDITOR-PORT-STALE` 和 `DEVICE-LINK-GENERATION-FORMAT-01`。

共同改动必须把提交成功与刷新失败分开，把能力状态绑定 environment 与 connection generation，保留 pending-reboot 和 degraded 的真实解释。双窗口设置保存前重新读取服务端版本，只提交当前窗口真正修改的字段。时区和语言要区分 host、guest、浏览器和工作台显示来源，不能由一个本地时间格式掩盖系统状态。

## 蝴蝶效应矩阵

每个共享原语的修改都可能影响其他入口。以下是进入实施前必须建立的连锁影响清单。

| 修改原语 | 可能改善 | 可能破坏 | 必须先建立的护栏 |
| --- | --- | --- | --- |
| `GenerationLease` | 丢弃迟到输入、旧下载和旧账号回执 | 误取消长传输、登录或终端任务 | 分层传播、viewer 不向上撤销、每个 owner 记录失效原因 |
| `ResultProtocol` | 去除假成功、明确 unknown | 旧 UI 只认识成功/失败而卡死 | 兼容读取、统一 unknown 操作入口、禁止将 unknown 当 failed 重试 |
| `EgressPolicy` | 统一拒绝私网、metadata、DNS rebinding 和未授权端口 | 阻塞必要 bootstrap、host maintenance 或合法 IPv6 | policy context、目标解析器单测与目标机旁路扫描、最终 gate 再检 |
| `GateLifecycle` | pause/lock/renew 并发不再意外开闸 | 用户手动恢复后仍停在 draining，旧 relay 继续占用 | desired/observed 双状态、drain deadline、unknown 关闭流程 |
| `AccountManager` epoch | 旧账号不能写新状态或继续联网 | 合法长期任务被错误取消，历史 transcript 消失 | 任务 owner 与 account epoch 分开，保留只读历史和可核对 source |
| `ProcessOwner` 清理 | 关闭后不留 listener、代理和客机子孙 | 误杀用户浏览器或编辑器，残留进程漏清理 | startup nonce、Job Object、owner allowlist、清理审计和 unknown |
| `ConnectionLifecycle` | 半开流和旧 SSE 不再写新状态 | 隐藏 pane 时丢登录、下载和最小通知 | viewer 与 connection 分层，后台最小通道，重新连接提交点 |
| `ViewerLifecycle` 和 cache | 切换顺滑，长时内存有界 | 非活动 pane 过度降频导致结果看不到 | 保留必要事件、容量上限、可见时从服务端重取最新观察状态 |
| `FocusManager` | 输入不会穿透、焦点有返回路径 | 全局快捷键和老入口互相抢焦点 | owner 归属、modal 栈、keyUp 清理、输入连接 generation |
| `FileTransaction` | 拖放、下载、剪贴板可恢复，避免唯一副本误删 | TTL 或 quota 错删正在消费的 source | owner heartbeat、ack 观察窗口、孤儿扫描只清理无 owner source |
| `DurableJournal` | 崩溃重启后状态可补偿 | journal 增长、敏感信息意外落盘、恢复动作重复 | 记录引用而非秘密、版本与大小上限、幂等补偿、损坏时保守 unknown |
| `CapabilityMatrix` | Windows host、Debian guest、Windows guest 的差异可解释 | stale capability 让按钮消失或错误显示 | generation 绑定、重新探测、pending-reboot 明示、API/UI 同源 |

任何修改在代码评审前需要列出该表中适用的行，并说明新状态如何避免破坏。没有这份影响分析的局部优化不得合并。

## 依赖图和实施顺序

以下是设计层面的依赖顺序。它不是要求一批一批停下来汇报，而是规定提交之间不能跳过的契约依赖。每个阶段内部仍可并行开发，但必须在共享契约冻结后进行。

### 阶段零，契约冻结和映射锁定

输入是完整 issue manifest、分类矩阵、网络设计、修复架构和独立评审意见。

产出应包括以下内容。

- 一份版本化的上下文字段、generation、lease、result protocol 和错误码表。
- 每个 active issue 的唯一 canonical owner、primitive、source invariant、target scenario、unknown result 和 recovery action。
- 明确哪些状态是 host control、guest data、maintenance、account、viewer 和 operation。
- 兼容读取规则。旧持久化文件、旧前端字段和旧 guest manifest 必须能安全进入新状态，不得默认恢复为 running 或 open。

阶段零未通过，不能开始产品修改。任何编号只有历史记录、没有 source evidence 的，继续标为 `historical-index-only` 或 `unverified`。

### 阶段一，底层上下文、代次、意图和持久日志

先实现或抽象公共契约，不改变用户可见网络策略和交互行为。目标是让现有入口可以携带 context，旧状态可以被读取并转成安全的 observed state。

依赖包括 `OperationContext`、分层 generation、lease 过期、`IntentState`、`ResultProtocol`、幂等 key、单文件原子写和跨文件 journal。该阶段必须定义旧代次返回 `stale_generation` 还是进入 `unknown` 的条件。

阶段一会影响所有入口，风险最大。独立组应先审阅状态机和错误传播，不要等待后续 UI 修改才发现语义冲突。

### 阶段二，EgressPolicy、GateLifecycle 和账号 epoch

在阶段一的 context 和结果协议上，接入所有 guest data、浏览器 packet、DNS、WebRTC、代理订阅和 Windows relay。区分 host control 和 maintenance。接着接入账号 lock drain、tailnet、browser vault、native proof、proxy job、terminal lease、mobile queue 和 guest process 的撤销。

网络阶段不得用 UI 作为安全闸门。关闸、暂停、锁定、Wintun failure、DNS/ACK 失败和 relay crash 必须在服务端或 relay 侧 fail-closed。旧连接进入 `draining` 或 `unknown`，不能被刷新回调复活。

账号 epoch 接入期间，Codex session 和 guest schedule 仍需要兼容旧状态。暂时无法确认的旧作业必须显示 unknown，而不是继续运行。

### 阶段三，ProcessOwner、ConnectionLifecycle 和 ViewerLifecycle

先收敛 Windows host 和 guest 的 owner、startup nonce、Job Object、listener 归属和停止顺序，再处理 WebSocket、SSE、Firefox hidden stream、terminal keepalive 和缓存预算。viewer 隐藏只改变 viewer generation，不能把 operation 或 connection 当场删除。

这个阶段直接决定从 Chromium 切 Firefox、从浏览器切终端、睡眠唤醒和网络短断是否顺滑。所有长流必须有 bounded cache、heartbeat 和 teardown。旧流写入新状态必须被 context 检查挡住。

### 阶段四，AccountManager 与 CodexSessionState

账号 epoch、Codex roster、default `~/.codex`、CODEX_HOME、quota、mobile pinned turn、session owner、placeholder、archive、purge、schedule 和 recovery 统一接入。账号移除和 guest schedule 采用 durable dirty marker 与重试队列。

此阶段不能把“当前屏幕显示的账号”当作执行身份。所有发送、停止、归档、清除和恢复动作必须携带 account epoch、session owner 和 operation lease。

### 阶段五，FileTransaction、ClipboardBroker 和 TerminalDelivery

接入 host 文件选择、Debian clipboard import、Windows 文件桥、拖放、上传、下载、移动端文件、终端附件和 paste。先保证 ACL、owner lease、hash、TTL、source 保留和 unknown 语义，再优化速度和界面反馈。

文件 stage、文件 deliver、terminal paste 和 Codex send 分开确认。用户切换 Firefox 或 terminal 时，后台传输可以继续，但最终目标必须重新确认。取消只取消尚未交付阶段，不能删除唯一 source。

### 阶段六，FocusManager、CapabilityMatrix 和界面连续性

最后将所有 modal、popover、browser activation、Firefox/Chromium/ChatGPT login、terminal input、快捷键、拖放几何、设置、语言、时区、音频、编辑器和设备链接接入统一状态。UI 只能消费服务端 observed state 与 capability snapshot。

这一阶段不应重写后端安全语义。它的职责是让用户看见正确状态、恢复入口和下一步动作。焦点失败必须 rollback 到触发元素或进入明确 unknown，不能静默落到上一个 tab。

### 阶段七，跨平台独立评审和发布闸门

阶段一至六都必须做 focused review。全部原语接入后再做一次跨领域反方审查，重点关注一个领域修复对另一领域的蝴蝶效应。目标机至少覆盖 Windows host + Debian guest 主路径和 Windows guest 独立路径。

发布前不能因为源码看起来完整而跳过目标机证据。没有目标机、故障注入或独立组结论的条目保持 `unverified`。

## 方案级回滚和恢复策略

回滚不等于把所有旧代码重新打开。回滚必须保留已经阻断的安全边界，并能核对哪些外部副作用已经发生。

### 版本和开关

每个共享原语都有独立 schema version 和 capability flag。新字段采用向前兼容读取，缺失字段进入安全的 `unknown` 或 `unsupported`，不得默认 `open`、`running`、`confirmed`。开关按 primitive 和 policy context 分开，禁止一个全局开关同时关闭网络闸门、文件 ACL 和焦点状态。

### 数据回滚

所有单文件状态使用备份版本和原子 rename。跨文件状态通过 journal 恢复到最后一个已记录提交点。恢复前校验 hash、owner、generation 和 account epoch。无法证明一致性时保留 source 和只读历史，显示 unknown，并提供核对或人工恢复入口。

### 网络回滚

网络实现回滚时，默认 gate 保持 closed。旧代理、Wintun adapter、路由、DNS redirect、tailnet listener 和 browser connection 不得因为回滚而自动复活。只有建立新连接 generation、重新检查目标和取得新短租约后才可打开。旧连接未确认清理时，发布闸门不得报告安全。

### 账号回滚

账号变更回滚时保留 source、subject、CODEX_HOME、roster 版本和 guest manifest。旧 epoch 不得重新获得写权限或联网权限。quota、vault、native proof、mobile queue 和 tailnet key 按 epoch 重新验证。显示名称可以恢复，执行身份必须显式选择并产生新 epoch。

### 文件回滚

文件交付回滚时保留原 source、hash、owner lease 和 ack 记录。不能因为 UI 回滚而删除已经可能交付的唯一文件。若 ack 结果未知，保留 source 到观察窗口结束并提示核对。TTL 清理只能处理无 owner、无 heartbeat、已过观察窗口且不在恢复 journal 中的 source。

### 进程和视图回滚

进程回滚按 owner 和 startup nonce 清理。不能以杀全树方式恢复。视图回滚只改变 viewer state，不能恢复旧 connection、account 或 network lease。切回时重新获取 observed state，不重放旧输入和旧拖放。

## 独立反方评判门槛

独立组不负责实现，也不接受“这只是 UI”或“这只是网络”的分割理由。每个阶段和最终整合都要回答以下问题。

### 源码不变量评判

- 每个副作用是否带有正确的 context、owner、generation 和 lease。
- 旧代次能否在入口和提交点被拒绝。
- 每个外部动作是否有提交点、确认、失败、取消和 unknown 路径。
- 是否存在绕过 `EgressPolicy`、`AccountManager`、`FileTransaction` 或 `FocusManager` 的局部入口。
- 是否把秘密、OAuth URL 或敏感 clipboard 内容写入不受控日志、历史或临时目录。

### 故障注入评判

至少注入以下场景。代理切换、pause/renew 并发、账号锁等待锁、DNS rebinding、IPv4/IPv6/UDP、CONNECT redirect、Wintun send/drop、Windows 睡眠唤醒、tailnet logout 写盘失败、旧 SSE、终端短写、文件取消、双窗口提交、磁盘满、guest 断线、进程崩溃、重启恢复、拖放中切 tab、登录 popup 超时、修饰键切换和长时缓存增长。

每个场景必须记录外部事实和 UI 事实。只看到界面变化不能证明网络已关闭，只有请求返回也不能证明文件已交付。

### Windows 主机与 Debian 客机评判

主路径覆盖用户真实的一日流程。早上使用语音和浏览器查资料，中午在 Firefox 登录和查阅大量书籍，拖拽图片和文件，晚上在 Codex 终端、编辑器和浏览器之间反复切换，期间有代理刷新、短暂断网、睡眠唤醒、多个大文件和长会话。评判重点是切换不会重新加载无关内容，输入不会落到旧 tab，网络不会从错误出口发出，账号和文件不会跨 owner 可见。

### Windows 客机独立评判

Windows guest 不能被 Debian 结果代替。单独检查语言、时区、语音、音频、浏览器、编辑器端口、文件桥、剪贴板、Wintun/packet relay、进程树、锁屏、睡眠唤醒和重启恢复。能力矩阵必须把不支持、待重启和降级显示为真实状态。

### 发布判断

只有在所有 active N、U、B 条目均有 canonical owner、shared primitive、source invariant、target scenario、unknown result 和 recovery action，且独立组确认没有新产生同类问题时，才可以进入产品修复后的发布验收。任何层证据缺失时保持 `unverified`，不能用源码静态检查替代目标机证据。

## 仍需在设计会议中明确的决定

这些不是阻塞整个方案的开放问题，但在写代码前必须由架构组记录决定。

1. unknown 观察窗口在不同文件大小、网络请求和浏览器登录场景是否允许不同的上限，以及窗口结束后的人工核对方式。
2. Windows host control 与 guest data 的最小允许目标清单，尤其是 bootstrap、维护下载、DNS、WebRTC 和 IPv6 地址族。
3. `account_epoch` 与长期 Codex 任务的关系。账号锁必须撤销旧凭据，但只读 transcript 和可核对外部结果应如何保留。
4. Firefox、Chromium 和 ChatGPT login popup 的 owner 是否全部由同一个 FocusManager 实例管理，还是由 browser adapter 共享协议并各自实现窗口绑定。
5. guest manifest、tailnet key、proxy state 和 session metadata 的 journal 版本兼容窗口，以及磁盘损坏时的最小安全状态。
6. Windows 客机和 Debian 客机的文件 ACL 对应关系，尤其是多用户或第三 guest UID 场景。
7. long-running viewer 的 bounded cache 上限和观测指标。上限应以用户连续工作体验为目标，同时能在数千会话场景及时回收。

这些决定必须写入契约版本并通知所有 owner。不能通过在不同入口各自选择默认值来“先跑起来”。

## 统筹建议

进入真正修复时，先合并契约和状态模型，再以共享原语为单位实现。每次提交都应说明它覆盖哪些 issue、引入哪些新的状态、影响哪些入口、如何回滚、哪些证据仍缺失。提交顺序遵循依赖顺序，但不需要把用户流程拆成互相矛盾的局部补丁。

最终产品必须同时满足两条判断。用户可以长时间自然地在 Firefox、Chromium、ChatGPT、Codex、终端、编辑器和大量文件之间切换，操作意图不会被旧画面、旧焦点、旧回执或重复加载打断。任何请求、凭据、进程、文件和连接都保持在预期的 host、guest、account、project 和 egress 边界内，不能因为一个体验修复而出现安全旁路，也不能因为一个安全修复而让用户误以为任务已经完成。

## 完整清单覆盖核对

为避免共享原语讨论被误解成只挑选了少数代表问题，本稿与完整逐条映射的 184 行 active 分母对齐。当前类别计数为 `N=14`、`U=104`、`B=66`，总数为 184。`O` 范围条目没有混入这个分母。完整清单中的 `HistoricalIndex` 11 行保留为历史索引，不能被误报为已解决，也不能在缺少原始源码记录时凭空补写行为。

逐条清单使用的 33 个 canonical owner 标签在方案层收敛到下列共享原语。数字是清单行数，不代表优先级。一个 issue 可以在交叉标签中影响多个原语，但只能有一个 canonical owner。

| 清单中的 canonical owner | 行数 | 方案层共享原语 | 统筹说明 |
| --- | ---: | --- | --- |
| `IntentState` + `GenerationLease` | 25 | `IntentState`、`GenerationLease`、`ResultProtocol` | 列表、设置、项目和会话的迟到读取与提交分离 |
| `EgressPolicy` | 24 | `EgressPolicy`、`GateLifecycle` | 目标解析、最终 gate 和 host/guest policy context |
| `FocusManager` | 18 | `FocusManager` | modal、快捷键、输入目标和返回焦点 |
| `FocusManager/IntentState` | 11 | `FocusManager`、`IntentState`、`ResultProtocol` | 视觉状态与异步动作结果共同收敛 |
| `HistoricalIndex` | 11 | 暂不进入产品修复，保留审查索引 | 原始记录缺失时只保留来源、状态和待补证据 |
| `CapabilityMatrix` + `IntentState` | 10 | `CapabilityMatrix`、`IntentState` | 平台差异、待重启、降级和真实生效状态 |
| `ViewerLifecycle` + `BoundedCache` | 7 | `ViewerLifecycle`、`ConnectionLifecycle` | 非活动视图降频，连接销毁时有界回收 |
| `FocusManager` + `OperationContext` | 7 | `FocusManager`、`OperationContext`、`GenerationLease` | 浏览器激活、登录 popup、修饰键和输入路由 |
| `AccountManager` | 6 | `AccountManager`、`account_epoch`、`DurableJournal` | roster、默认目录、凭据缓存与锁定撤销 |
| `TailnetLifecycle` | 6 | `GateLifecycle`、`AccountManager`、`ProcessOwner` | key、listener、logout、autostart 和连接回滚 |
| `ViewerLifecycle` + `bounded cache` | 5 | `ViewerLifecycle`、`ConnectionLifecycle` | 隐藏流、Firefox 重启、长时资源和缓存上限 |
| `FocusManager` | 5 | `FocusManager`、`OperationContext` | 纯焦点与键盘可达性问题 |
| `AccountManager` + `CodexSessionState` | 5 | `AccountManager`、`CodexSessionState`、`DurableJournal` | 账号 owner、quota、ghost、404 和恢复 |
| `FileTransaction` | 4 | `FileTransaction`、`OwnerLease`、`ResultProtocol` | 交付、取消、刷新失败和唯一 source |
| `FileTransaction` + `OwnerLease` | 4 | `FileTransaction`、`OwnerLease`、`DurableJournal` | Windows chooser、下载和跨窗口归属 |
| `NativeActionManager` | 4 | `OperationContext`、`GenerationLease`、`ResultProtocol` | pagehide、host file selection、设备链接和跨代次动作 |
| `MobileFileTransaction` | 4 | `FileTransaction`、`OwnerLease`、`BoundedStream` | 版本、覆盖、并发内存和取消 |
| `ConnectionLifecycle` | 3 | `ConnectionLifecycle`、`GenerationLease` | 半开 SSE、重连和隐藏 stream |
| `ProjectTransaction` | 3 | `IntentState`、`DurableJournal`、`ResultProtocol` | idempotency、commit/refresh split 和双窗口 |
| `SessionStateMachine` | 3 | `CodexSessionState`、`DurableJournal` | placeholder、ended、archive 和 recovery |
| `GateLifecycle` | 2 | `GateLifecycle`、`EgressPolicy`、`GenerationLease` | pause、renew、lock 和 Wintun 失败 |
| `GuestSchedulePublisher` | 2 | `DurableJournal`、`AccountManager`、`CodexSessionState` | guest manifest dirty marker 与最终收敛 |
| `MobileSecurity` | 2 | `AccountManager`、`GenerationLease`、`ResultProtocol` | mobile lock、请求 epoch 和旧回执 |
| `DurableJournal` | 2 | `DurableJournal` | 停止、诊断导出和跨文件恢复 |
| `ClipboardBroker` | 2 | `FileTransaction`、`ClipboardBroker`、`OwnerLease` | ACL、格式收集、重试和第三 UID |
| `TerminalDelivery` | 2 | `TerminalDelivery`、`ConnectionLifecycle`、`ResultProtocol` | PTY 短写和附件断线提交 |
| `WindowsCapabilitySecurity` | 2 | `CapabilityMatrix`、`ProcessOwner`、`EgressPolicy` | Windows 能力、凭据与安全边界 |
| `RolloutLifecycle` | 1 | `DurableJournal`、`ResultProtocol` | 安装、验证和回滚的提交点 |
| `FileTransaction` + `FocusManager` + `EgressPolicy` | 1 | 三者组合，canonical owner 仍为文件事务 | 拖放、认证 URL、剪贴板和输入目标交叉 |
| `EgressPolicy/GateLifecycle` | 1 | `EgressPolicy`、`GateLifecycle` | 代理暂停与出口状态的交叉条目 |
| `WindowsBoundary` | 1 | `ProcessOwner`、`CapabilityMatrix`、`EgressPolicy` | Windows host/guest 的边界契约 |
| `WindowsFileBroker` | 1 | `FileTransaction`、`OwnerLease`、`DurableJournal` | Windows 文件最终发布与孤儿回收 |

这张表说明“最少共享原语”是设计层收敛，而不是删减清单。每一行仍要在修复阶段拥有独立的 source invariant、target scenario、observed evidence、unknown result 和 recovery action。任何 owner 不能借另一行已经通过来自动关闭自己的 issue。

## 设计会议的辩论顺序

为了避免会议只交换观点却没有可执行结果，建议每个 owner 按以下顺序陈述并接受反驳。

1. 先声明当前入口的外部副作用、持久状态和用户可见状态。
2. 说明它依赖的共享原语和最窄适用的 generation。
3. 提供一个“迟到、重复、取消、断线、锁定、重启”反例，展示局部修复会如何影响别的入口。
4. 反方尝试让旧回执、错误 policy context、错误 owner 或错误 viewer 重新写入状态。
5. 记录提交点、unknown 判定、恢复动作和回滚边界。
6. 记录对 Windows host + Debian guest、Windows guest、Firefox、Chromium、Codex、终端、编辑器和大量文件流程的影响。
7. 只有反方不能构造新的 N/U/B 问题时，才把方案状态标为“可进入编码”。

会议记录应保留被否决的替代方案和否决原因。这样后续出现性能或兼容性回归时，可以回到原判定，不会因为局部压力重新引入已经被证明不安全的快捷修法。

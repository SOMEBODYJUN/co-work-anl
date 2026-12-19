# GPT/Codex Cage 网络、IP、代理与沙盒修复方案辩论稿

日期：2026-12-18
范围：当前 active N 与 N/B 网络、IP、代理、账号锁、浏览器出口、进程、文件/剪贴板和沙盒边界问题
状态：**只讨论修复方案，未修改产品代码，未运行旧测试**

这份稿件用于在进入实现前统一争论根因、共享修复点和副作用。它不是“已修复”或“已验收”证明。所有仍缺少 Windows host、Debian guest 或 Windows guest 观察的条目继续保持 `unverified`。

## 先反驳两个极端方案

### 反方一：把所有流量塞进一个全局网络管理器

这种方案看似简单，实际上会把 guest 数据面、主机 bootstrap、代理订阅、更新维护和本地控制面混成一个不可区分的 gate。

- 维护下载或启动所需的受控主机控制面可能被 guest 规则拒绝，用户失去修复环境的能力。
- DNS、Wintun、CONNECT/SOCKS、浏览器 packet relay 和本地 WebView 的生命周期不同，单个全局锁无法表达不同租约和撤销时机。
- 任意一个浏览器 tab 或长下载切换，就可能把整个环境停掉，直接制造“切换就断、恢复要重启”的人体工学问题。
- 共享管理器若接受一个过宽的“内部流量”例外，反而会让 host 例外成为 guest 数据绕行通道。

**结论**：需要一个共享的策略核心和不可绕过的最终边界，但必须保留明确的 policy context、资源级 lease 和独立的控制面适配器。共享的是不变量和判定，不是所有生命周期都强行合并。

### 反方二：所有不确定都立即杀掉、所有切换都 fail-closed

安全边界的最终提交点需要 fail-closed。把这个语义扩大到 viewer 隐藏、普通 tab 切换、订阅刷新或持久化失败的每个中间动作，会产生另一组严重问题。

- pane 隐藏不应撤销仍需继续的文件交付、登录回调或必要后台事件，否则用户每次从 Firefox 切到终端都会丢任务。
- 浏览器 relay 短暂的读写错误应先进入 `unknown`/`draining`，由资源级 lease 处理；直接杀全环境会让恢复路径变成重启。
- 主机控制面完全拒绝会阻塞安全更新和恢复操作。它应该进入显式 `degraded`，只允许窄 allowlist 的维护动作，不能默默 fallback 到 guest 直连。
- 持久化失败时如果先杀进程再清理证据，可能留下既不能确认副作用、又不能恢复的状态。

**结论**：最终 guest egress、账号锁提交、旧 epoch 写入和 listener 接受必须 fail-closed。中间层用 `draining`、`unknown`、重试租约和人工核对表达不确定，不能把所有用户操作当成同一种安全事件。

## 逐组根因与方案辩论

下表把 ledger 中的 N 与 N/B 记录按真正共享的根因合并。每一组列出受影响入口，避免为同一缺陷在多个入口各打一个局部补丁。

| 组 | 覆盖问题 | 根因 | 受影响入口 | 方案 A | 方案 B | 推荐与反驳 |
| --- | --- | --- | --- | --- | --- | --- |
| E1 出口判定分裂 | `NET-01`～`NET-20`、`NET-HOST-PUBLICIP-RESERVED-01`、`NET-SUBSCRIPTION-EGRESS-PRIVATE-01` | 代理、DNS、CONNECT/SOCKS、浏览器 packet、Wintun、订阅和兼容入口使用了不同的目标过滤与地址族规则 | `internal/cage/egress.go`、`internal/netguard`、Workbench proxy、managed proxy、Windows browser/relay、Firefox DNS、遗留 external 模式 | 每个入口各自加拒绝列表 | 一个 `EgressPolicy` 核心，按 `guest_data`、`host_control`、`maintenance` 等 context 运行，并由 DNS、CONNECT、packet、Wintun 适配器在最终边界再次检查 | 采用 B，但禁止“任意内部流量”通配。A 会继续漂移和遗漏旁路。B 若没有 context 仍会把控制面例外扩大成数据面旁路。 |
| E2 地址与重定向 | `NET-03`、`NET-04`、`NET-HOST-PUBLICIP-RESERVED-01`、`NET-SUBSCRIPTION-EGRESS-PRIVATE-01` | 解析后地址、显式数值 URL、重定向和旧 port forward 没有共用同一个保留网段、端口和地址族判定 | 订阅 URL/DoH、Lima port forward、IPv4/IPv6、代理握手、重定向 | 只在 DNS 返回时过滤 | 解析、重定向、CONNECT 目标和实际 socket 建立都验证标准化 `Target`，并在重绑定时重新判定 | 采用 B。仅过滤 DNS 会被显式 IP、重定向或代理内解析绕过。未获授权的 IPv6/UDP 不能因“连接成功”自动成为允许。 |
| E3 暂停、续租与 relay 失效 | `NET-SAFETY-PAUSE-RENEW-RACE-01`、`NET-WIN-WINTUN-SEND-DROP-01`、`NET-20`、`NET-WIN-RECONNECT-01`、`ACCOUNT-LOCK-ACTIVE-JOB-01` | gate 的 desired 状态、观察状态、连接和 network generation 没有在每个提交点再次核对。发送失败可能被吞掉，relay 重建也可能复用旧资源 | safety pause/renew、Wintun allocate/send、Windows packet browser、连接重建、长 TCP/WebSocket/DNS | 发现错误就杀整个环境并要求重启 | `GateLifecycle` 状态机配合短 lease、network generation、draining；allocate/send/heartbeat 失败关闭对应 gate，撤销旧连接，保留可诊断的 `unknown` | 采用 B。A 让单个数据包丢失变成整个工作区不可用，且用户无法区分断网和隔离保护。最终 gate 必须 fail-closed，恢复必须是新 lease，不能复活旧 socket。 |
| E4 主机控制面与 guest 数据面 | `NET-01`、`NET-02`、`NET-HOST-PUBLICIP-RESERVED-01`、`NET-SUBSCRIPTION-EGRESS-PRIVATE-01` | 主机 bootstrap/订阅维护必须有出口，但其例外边界与 guest 数据流没有清晰声明 | managed proxy fetch、DoH、更新维护、guest proxy、host `net.Dialer` | 全部禁止 host 网络 | 三个显式 context，各自有目标 allowlist、端口和审计标签。guest 永不 fallback 到 host direct。维护失败显示 `degraded`，不伪装成 guest 可用 | 采用 B。全禁会让产品无法恢复，隐式放行会破坏隔离。context 缺失时拒绝具体动作并提供明确恢复入口。 |
| E5 子进程代理与凭据环境 | `NET-16`、`NET-19`、`WIN-CLI-CREDENTIAL-PLAINTEXT-01`、`WIN-REMOTE-LOCALE-PENDING-REBOOT-01` | Windows GUI relay、普通终端和远程路径对环境变量、PAC/WinHTTP、大小写代理、凭据变量和 capability 快照的继承不一致 | PowerShell、Git、npm/pip/gh、语言服务、Claude/Codex CLI、browser launcher、远程 host | 启动子进程前删除几个已知变量 | `ProcessOwner` 负责 owner/nonce/cleanup，`CleanEnv` 使用 allowlist，只注入按 context 允许的变量；服务端把 connection generation 与 capability snapshot 传给子进程 | 采用 B。黑名单永远会漏掉新变量，且不能解释代理是否真的被 packet 层接管。allowlist 也不能代替最终网络 gate，两者必须同时存在。 |
| E6 WebRTC、loopback 与浏览器 packet | `NET-17`、`NET-18`、`NET-20` | 浏览器的 no-proxy、loopback bypass、WFP/packet relay 和 DNS/TRR 约束分散，无法证明现有长连接在撤销后截止 | Windows Chromium/Firefox、STUN/UDP、127.0.0.1/::1、本地 broker、DNS/DoH、已有 WebSocket | 在浏览器启动参数中增加更多禁用开关 | 浏览器启动策略只是第一层，broker/packet relay 仍执行目标与 lease 校验，撤销时切断旧连接并观察地址族、UDP、DNS 和回环端口 | 采用 B。启动参数不可作为隔离证明，单独依靠 no-proxy 会在 relay 崩溃或浏览器升级后失效。回环只能允许带有 owner/port/service proof 的 broker。 |
| E7 Firefox DNS 与取消 | `FIREFOX-DNS-TRR-POLICY`、`FIREFOX-DNS-CANCEL-BACKGROUND` | Firefox 没有强制 TRR 策略，gVisor DNS 使用 `context.Background()`，旧导航取消不会释放代理查询 | Debian Firefox 多 tab、DoH/TRR、快速导航、切换代理 | 仅在 Firefox UI 禁用 DoH，DNS 请求仍后台重试 | 由 Cage 下发强制 policy，DNS handler 传入请求 context，并以 per-operation lease 和并发上限取消旧查询 | 采用 B。UI 设置可被用户或升级覆盖。强制 policy 不能阻止所有网络异常，所以仍需 Egress 目标判定和有界取消。 |
| E8 账号锁、epoch 与后台资源 | `ACCOUNT-MUTATION-AFTER-LOCK-01`、`ACCOUNT-DEFAULT-CACHE-EPOCH-01`、`ACCOUNT-LOCK-ACTIVE-JOB-01`、`ACCOUNT-LOCK-TAILNET-ACCESS-01`、`NET-07`、`NET-08`、`NET-12` | 锁定只更新部分内存状态，旧 proof、queue、proxy job、listener、缓存和 native action 没有统一撤销 | 账号设置、两窗口 mutation、native claim/complete、proxy jobs、Tailnet、browser vault、mobile queue | 在每个 API handler 里加 `locked` 判断 | `AccountManager` 递增 `account_epoch`，锁定设置 `desired_closed`，按资源 owner 撤销 proof/lease/listener/job，提交前和回执前均校验 epoch | 采用 B。A 无法覆盖异步队列和已有连接。epoch 只在内存递增也不够，必须与 durable journal 和资源撤销结果关联。锁定后旧回执只能 `stale`/`unknown`。 |
| E9 Tailnet 事务与旧 key | `TAILNET-LOGOUT-PERSIST-FAIL-01`、`TAILNET-KEY-REUSE-CROSS-ACCOUNT-01`、`TAILNET-AUTOSTART-ERROR-SILENT-01`、`TAILNET-CONNECT-ROLLBACK-01`、`TAILNET-DISCONNECT-ROLLBACK-01`、`TAILNET-KEY-PERSIST-ROLLBACK-01` | 内存 enabled/key/listener/子进程与持久设置不是同一事务，保存失败时旧远程访问仍活着 | logout/login、connect/disconnect、autostart、SSH listener、HTTP proxy、key add/remove、跨账号切换 | 每个动作失败就返回错误，依赖下次启动纠正 | `TailnetLifecycle` 以 owner-scoped listener lease 和 durable journal 做 prepare/commit/rollback；持久化失败时停止远程传输并明确 `unknown`，跨账号默认撤销旧 key 或要求显式重新授权 | 采用 B，但“先杀再写盘”也不能是无条件规则。先记录撤销意图和证据，再停止可达资源，最后提交持久状态。任何未确认状态不能显示已注销或已连接。 |
| E10 Linux 剪贴板权限与回收 | `LINUX-CLIPBOARD-IMPORT-WORLD-READ-01`、`LINUX-CLIPBOARD-COLLECT-GATE-01`、`WIN-CLIPBOARD-READ-RETRY-01` | 导入目录权限过宽，回收依赖 file URI 事件，同一序号的暂时读取失败会被永久记为失败 | Windows↔Debian 剪贴板、text/PNG、文件 URI、第三 UID、重启、provider busy | 只改 `chmod` 或只增加一次重试 | `ClipboardBroker` 使用受控 UID/group ACL、source owner/TTL、独立 orphan scanner 和 retry lease；序列号失败进入有界 backoff，成功发布后才推进 observed | 采用 B。仅 chmod 会留下永不回收的文件，单次重试会留下永久丢失。回收器不能删除仍有有效 owner lease 的源文件。 |
| E11 文件、下载与跨窗口取消 | `CANDIDATE-UX-01`、`WIN-DL-FAILED-SOURCE-IMMORTAL`、`WIN-FILE-CHOOSER-CROSS-TAB-CANCEL-01`、`BROWSER-UPLOAD-CANCEL-HIDDEN`、`BROWSER-UPLOAD-TAB-SWITCH-01` | selection、stage、deliver、ack、cancel 和 viewer visibility 混在一个状态。迟到 cancel 或隐藏 pane 可能删除唯一源文件或中断仍需完成的传输 | Windows chooser、拖放、浏览器 upload/download、Firefox/Chromium 切换、大文件、重启 | tab 切换就取消所有传输，或 TTL 到期即删除 | `FileTransaction` 加 owner lease、内容 SHA-256/source manifest、stage/deliver/ack/cancel 事务和孤儿扫描。普通 viewer 切换只改 viewer generation，connection/operation 取消才撤销对应 lease | 采用 B。全局取消违反连续使用体验，盲目 TTL 又会删掉消费端尚未确认的唯一副本。无 ack 保留源并显示 `unknown`。 |
| E12 浏览器认证边界 | `BROWSER-AUTH-URL-PERSIST-01`、`FIREFOX-OAUTH-DUPLICATE-01`、`WIN-BROWSER-LOGIN-TTL-01` | 普通 tab 导航和 login context 没有同一敏感 URL 分类，OAuth popup/重复任务与 focus/connection generation 脱离 | Chromium/Firefox 登录、OAuth state/code、重启恢复、popup、MFA、登录失败 | 只过滤已知 URL 参数 | `BrowserVault` 按 login owner/request key 分类，敏感 URL 不进入普通状态文件或 SSE；Firefox login 请求去重并绑定 owner/TTL，完成/取消都显式收敛 | 采用 B。URL 黑名单不够，query 结构和 provider 会变化。更重要的是不能把登录页转移到任意普通 tab，必须让 vault、focus 和 account epoch 一起撤销。 |
| E13 controller/VNC/端口归属 | `NET-11`、`NET-13`、`NET-14`、`NET-15` | localhost controller、VNC、code-server 与 Lima port forwarding 依赖固定/偏好端口，缺乏监听者身份和 controller proof | WebView、旧 origin、其他本机用户、端口竞争、IPv6 twin、VNC、code-server | 启动时找空闲端口，失败则换端口 | 每个 listener 带 owner nonce、environment/connection generation 和 proof，绑定到受控地址/端口；端口冲突时拒绝或进入可恢复 `unknown`，不能把任意本地 listener 当成正确服务 | 采用 B。随机端口本身不提供归属证明，固定端口也会被本机其他用户占用。拒绝错误 listener 比连到错误服务安全，但 UI 必须给出明确恢复入口。 |
| E14 VM 隔离与辅助通道 | `NET-04`、`NET-05`、`NET-06`、`NET-09`、`NET-10`、`NET-11` | QEMU/VZ/Lima/Incus 的网络与辅助通道能力不同，SSH agent、X11、port forward、保留终端和 symlink 边界没有统一 capability | Debian guest/Windows guest、迁移配置、direct Lima.Shell、Incus、保留 SSH terminal、账号 profile symlink | 按 VM 类型复制一份关闭选项 | `CapabilityMatrix` 声明平台差异，`NetworkConfined` 只允许显式端口和通道，ProcessOwner/AccountManager 在锁定时撤销保留终端和 agent；symlink 写入按 owner/path 约束 | 采用 B。把 Incus 当成 QEMU/VZ 同强度会误导用户。全部关闭辅助通道会损害开发工作流，允许的通道必须有 owner、审计和范围。 |
| E15 移动/设备旧 epoch | `CANDIDATE-UX-18`、`CANDIDATE-UX-19`、`M-05`、`M-06`、`M-07` | 移动上传、文件、终端和设备 revoke 没有统一 device/account epoch，旧手机请求可在锁定后继续写入 | mobile upload/file/terminal、device revoke、finish/abort、账户切换 | 只在 HTTP 入口检查当前设备是否存在 | 设备 lease 绑定 account epoch、device nonce、operation id，锁定/revoke 同时撤销上传和终端，回执前复核；未知副作用不自动重放 | 采用 B。入口判断覆盖不了已排队请求和迟到回执。不能因为界面显示锁定就假设旧连接已经断开。 |

## 共享修复点的争论结论

### 1. `OperationContext` 不是万能的全局状态

建议所有异步副作用携带 `environment_generation`、`connection_generation`、`account_epoch`、`project_id`、`provider`、`target_id`、`intent_id`、`request_id` 和 `owner`。这解决“旧回执写入新状态”的根因，但不能用一个全局 generation 取代层级代次。

- pane 隐藏只递增 `viewer_generation`。
- 连接重建递增 `connection_generation`，撤销连接租约。
- 账号锁递增 `account_epoch`，撤销账号拥有的资源。
- 具体上传、登录或 proxy job 取消只撤销 `operation lease`。

如果把所有层合成一个计数器，切换 Firefox 会杀掉终端上传，锁定账号又可能只影响 UI 而没有撤销 listener。推荐“共享上下文格式，分层代次语义”。

### 2. `EgressPolicy` 必须在最终边界判定

只在 UI、启动参数或 DNS 入口过滤是不够的。最终 CONNECT/SOCKS 目标、DNS 交换、WebRTC/UDP、Wintun packet 和订阅重定向都要在 socket/packet 进入前检查当前目标、地址族、端口、network generation 和 lease。

但最终边界判定也不能成为所有动作的一个“万能拒绝”。`guest_data` 没有目标或 lease 时拒绝。`host_control` 只允许固定维护目标。`maintenance` 只允许受审计的更新目标。任何 context 缺失都拒绝该动作，不允许自动换到另一个 context。

### 3. `unknown` 是安全状态，不是成功或失败的别名

断线、保存失败、发送失败、远程提交回执丢失和 relay 崩溃时，产品不能告诉用户“已完成”，也不能无条件重放可能有副作用的请求。状态应落到 `unknown`，保留 source/operation manifest，提供核对、继续或安全取消。只有新 request/new lease 才能重试，且需要幂等键。

### 4. 进程清理要按 owner，不按整棵机器树

杀整个 Windows relay 或 guest 进程树会连带杀掉用户有意保留的终端、浏览器或编辑器。只用 PID 又会留下后代。推荐启动时写入随机 owner nonce、JobObject/进程组和 listener proof。锁定或连接重建只清理属于该 environment/connection/account owner 的进程。公共服务与 browser viewer 使用不同 owner，不能共享一个“浏览器树”。

## 推荐整合顺序（实现前）

1. 固化不变量、`OperationContext`、分层 generation/lease、`confirmed/failed/cancelled/unknown` 状态和幂等键。
2. 实现 `EgressPolicy` context 与最终边界适配器，先覆盖 guest data、DNS、CONNECT/SOCKS、WebRTC/UDP、Wintun 和订阅重定向，再单独声明 host control/maintenance。
3. 实现 `GateLifecycle` 与 network generation。pause、lock、revoke、renew、relay allocate/send/heartbeat 走同一状态机，旧连接进入 draining/closed。
4. 实现 `AccountManager` epoch 与 `TailnetLifecycle` durable journal，撤销 browser vault、native proof、proxy job、listener、queue 和已有连接。
5. 实现 `ProcessOwner`/`CleanEnv` 与 `CapabilityMatrix`，为 Windows host、Debian guest、Windows guest 声明不同能力，拒绝未声明通道。
6. 实现文件/剪贴板事务、ACL、source manifest、ack、TTL 和 orphan scanner。viewer 切换只改变 viewer generation。
7. 实现浏览器认证边界、Firefox DNS policy/cancel、controller/VNC proof 和 UI 的 `unknown/degraded/unsupported` 状态。
8. 由独立评判组执行 focused fault injection、目标平台观察和反向检查，确认修复没有产生新的网络/IP/代理/沙盒或连续操作缺陷后再进入产品代码批次。

## 不可妥协的不变量

1. **guest 数据没有通过最终 `EgressPolicy`、当前目标检查和有效 lease，就不能发出。**
2. **guest 不得因为策略缺失、relay 失败或 DNS 异常而 fallback 到 host 直连。**
3. **loopback、私网、link-local、CGNAT、metadata、RFC 6890 特殊网段和未授权端口必须由统一目标判定拒绝。**
4. **暂停、账号锁、撤销、relay send/heartbeat 失败和 connection generation 变化必须阻止旧 gate/旧连接续租。**
5. **旧 account epoch、device epoch、operation lease、proof 或 listener 不能提交写入、接受新输入或继续远程访问。**
6. **任何副作用未确认时只能是 `unknown`，不得报告成功、自动重放或删除唯一源文件。**
7. **主机控制面例外必须有独立 context、窄目标 allowlist 和审计记录，不能被 guest 数据调用。**
8. **子进程只继承 allowlist 环境，不能从 Windows host 继承大小写代理、ALL_PROXY、NO_PROXY、PAC 或凭据变量改变出口。**
9. **pane 隐藏和普通 tab 切换不能撤销仍需继续的 operation lease；真正 connection/operation/target 变化才撤销相应层。**
10. **文件和剪贴板交付必须有 owner、ACL、内容身份、阶段回执和可恢复的 source，回收器不得删除有效 lease 内容。**
11. **浏览器认证敏感 URL、OAuth state/code/token 和 browser vault 不得进入普通状态持久化、SSE 公共状态或 restore URL。**
12. **controller、VNC、Tailnet listener 和 HTTP proxy 必须证明 owner、environment/connection generation，不能把“端口可连接”当作归属证明。**
13. **所有重试必须创建新 request/lease 并使用幂等键，旧回执不能覆盖新意图。**
14. **未声明能力必须显示 `unsupported`、`pending-reboot` 或 `degraded`，不能暴露必然失败的可点击路径。**

## 反方最终检查清单

独立评判组在实现前应逐条回答：

- 哪些入口仍可直接 `net.Dialer`、直接 DNS、直接代理 CONNECT 或直接继承 host 环境？
- 哪些 host control/maintenance 例外可以触达 guest data 目标？
- 哪个动作会在 pause、lock、sleep/wake、relay crash、DNS rebinding 或 IPv4/IPv6/UDP 切换时继续发包？
- 账号锁后是否仍有旧 Tailnet peer、HTTP proxy、SSH listener、native proof、mobile queue 或 browser auth context？
- 文件、剪贴板、下载在交付回执丢失时是否保留唯一源并显示 `unknown`？
- 普通 pane 切换是否错误撤销长上传、登录或 Firefox 后台必要事件？
- 进程树和 listener 清理是否只作用于正确 owner，是否会杀掉另一个工作流？
- 任何“自动恢复”是否可能在副作用未知时造成重复发送、重复登录、重复提交或跨账号写入？

只有这些问题都有可审计答案，且独立组认为没有新的同类网络/IP/代理/沙盒缺陷，才可以开始实现批次。实现阶段仍需保留本稿作为反方约束，不能用局部修补推翻这些不变量。

## NET-01 至 NET-20 的逐条决定

这里不把编号合并成“网络问题”后就跳过判断。每一行都有自己的入口、最小修复边界和反方风险。实现时仍由 E1-E14 的共享 primitive 承担代码，不能为每行复制另一套 policy。

| 编号 | 具体处理意见 | 不应采用的局部方案 | 反方风险与验收关注 |
| --- | --- | --- | --- |
| `NET-01` | 退役 external/T3/Magpie 路由要在路由表层永久禁用或标明隔离边界外，Codex-only 入口只产生 `guest_data` context | 仅过滤 UI 菜单，保留可被旧调用者使用的 host `net.Dialer` | 兼容调用者可能在未来回归。禁止把“默认不可见”当成“已隔离”。 |
| `NET-02` | hostproxy/固定 DoH 归入 `host_control`，目标、端口、解析器和审计标签显式 allowlist | 把 host DNS 直接纳入 guest Egress，或认为固定 DoH 天然安全 | 全禁会破坏 bootstrap，宽 allowlist 会让维护面访问任意私网。要注入特殊前缀并记录最终 CONNECT。 |
| `NET-03` | 明确地址族产品策略。若支持 IPv6，使用相同保留网段和 lease 检查，若不支持则在配置解析阶段拒绝并显示原因 | 只用 `net.ParseIP` 接受所有数值地址 | IPv6 twin、mapped IPv4、DNS AAAA 不能绕过 IPv4-only 语义。 |
| `NET-04` | 迁移与 Lima 外部 `portForwards` 经过 `NetworkConfined` canonicalizer，只保留显式服务/端口/owner | 仅关闭当前 Workbench 生成的转发 | 旧配置会在重启后复活。拒绝未知转发时必须给恢复/迁移提示，不能静默删除用户配置。 |
| `NET-05` | SSH agent/X11 是 capability，所有入口（direct shell、迁移、未来 caller）统一声明并默认关闭 | 只在一条 Workbench 命令行加环境参数 | 关闭过宽会损害开发者明确选择的通道。打开时必须绑定 environment owner、目标和审计。 |
| `NET-06` | Incus 单独声明共享内核能力和降级边界，不能复用 QEMU/VZ 的“同强度”安全文案 | 以“没有发现逃逸”作为等同隔离证明 | 用户可能把弱边界当强沙盒。能力矩阵要在 UI/API 同步显示 `degraded`。 |
| `NET-07` | `/api/agent/native*` 每个 action 重新校验 cookie、account epoch、connection generation、proof 和 guest capability | 在路由入口加一次全局 `locked` 判断 | 有些 native action 允许锁屏解锁，粗粒度拒绝会破坏恢复。必须按动作区分。 |
| `NET-08` | native claim/complete 的 proof 绑定 connection、window owner 和 operation lease | 只依赖窗口 proof 字符串 | 两窗口可互相完成 action。跨窗口负对照必须证明旧 proof 不能提交。 |
| `NET-09` | 保留 SSH terminal 改成显式后台策略，锁定时撤销输入和外连 lease，或明确继续运行且单独审计 | 锁定就无条件 kill 前四个 terminal | 无条件 kill 会中断用户编译，保留不受控进程又会违背锁定语义。必须可见地选择其中一种。 |
| `NET-10` | 模型文件写入使用 owner/path 解析和 symlink 约束，跨账号写入需拒绝并保留原子备份 | 直接 `open(path)` 后相信用户预置路径 | symlink 可把账号数据写到另一个 profile 或共享盘。允许 symlink 时需要显式 capability，不允许时必须安全报错。 |
| `NET-11` | code-server cookie、VM origin、port forward 和 browser context 绑定同一 environment/connection owner | 只加一个 host cookie 或只随机端口 | cookie 本身不证明 VM 归属。多 VM、旧 origin 和迁移配置要负对照，不能连接到错误编辑器。 |
| `NET-12` | 锁定立即递增 epoch，并撤销 native proof、queue、claim、complete 和宿主动作 lease | 只清 browser vault 或只阻止新 API 请求 | 已发出的 proof/queue 会继续提交。旧回执只能 `stale`/`unknown`，不能假成功。 |
| `NET-13` | localhost controller 使用 controller proof、owner nonce 和 connection generation，WebView 只接受匹配 origin/ticket | 仅绑定 `127.0.0.1` | 本机其他用户或旧进程也能监听 loopback。绑定地址不是身份认证。 |
| `NET-14` | preferred port/IPv6 twin 冲突进入 `unknown`/可恢复失败，选择端口时验证监听者 proof | 发现端口占用就换端口并继续 | 随机换端口可能把旧 WebView 指向错误 origin。错误服务必须拒绝，不能默默接管。 |
| `NET-15` | VNC 端口、viewer token、guest generation 和监听进程 owner 一起验证 | 只测试端口可连接或只重启 VNC | 伪造服务可接受输入并显示错误 VM。需要监听者身份和旧 generation 负对照。 |
| `NET-16` | Windows workload 统一走 `CleanEnv` allowlist，并为 HTTP(S)、ALL_PROXY、小写变量、NO_PROXY/PAC 设明确语义 | 只补大写 HTTP(S)_PROXY 或只删 ALL_PROXY | 黑名单会漏出新变量，NO_PROXY 过宽会给浏览器/CLI 直连。最终 packet gate 仍要独立检查。 |
| `NET-17` | Windows browser 关闭/限制 WebRTC STUN/UDP/IPv4/IPv6 的策略由 capability 和 packet gate 共同实现，升级后重新确认 | 只添加一次启动 flag | 启动 flag 会被浏览器升级或另一入口绕过。需要实机捕获 STUN、UDP 和 IPv6。 |
| `NET-18` | loopback bypass 只允许带 broker proof 的受控服务和端口，禁止 `<-loopback>`、任意 localhost/::1/编辑器域名放行 | 在 bypass 字符串里继续加入更多域名 | 页面可能触达任意本机服务或 DNS rebinding 目标。允许列表应按 service identity，不按裸 host。 |
| `NET-19` | GUI relay、普通终端和 headless 使用同一 `CleanEnv`，凭据变量默认清除，允许变量按子进程 capability 注入 | 只在远程 headless 路径清环境 | 本地 GUI 路径会成为最容易被忽略的代理旁路。要分别观察 PowerShell、Git、npm/pip/gh、语言服务和 CLI。 |
| `NET-20` | `--no-proxy-server` 仅是第一层，packet relay/gate 必须有 send/heartbeat/lease 截止，撤销时切断已有 TCP/WebSocket | 把浏览器无代理参数当作隔离结论 | relay 崩溃、代理切换和已有连接可能继续发包或静默卡住。须记录进程、网卡、路由、DNS、IPv4/IPv6/UDP。 |

## 特殊 N 条目的逐条决定

| 编号 | 修复辩论结论 |
| --- | --- |
| `NET-WIN-WINTUN-SEND-DROP-01` | `allocate == null`、send 返回错误或 session 异常都必须上抛到 `GateLifecycle`，关闭对应 gate 并让连接进入 `unknown/draining`。不能只补日志，也不能在发送线程里直接杀掉不属于该 owner 的其他 relay。 |
| `NET-HOST-PUBLICIP-RESERVED-01` | host 与 guest 共享 RFC 6890 特殊地址判定，但 host 仍使用独立 context。过滤必须发生在 DoH 解析、重定向和最终 CONNECT 之前，不能只依赖 `IsGlobalUnicast`。 |
| `NET-SUBSCRIPTION-EGRESS-PRIVATE-01` | 客机订阅的 URL、解析结果、重定向和代理握手目标都调用 canonical target policy。私网/loopback/CGNAT/metadata 命中时在握手前拒绝，gate 保持 closed。 |
| `NET-SAFETY-PAUSE-RENEW-RACE-01` | pause intent 写入后，renew 在 acquire、before-open、commit 三个点复核 `networkPaused` 和 generation。任何竞态都只能保留 closed/unknown，不能以旧预检查结果发布 GateOpen。 |
| `FIREFOX-DNS-TRR-POLICY` | Firefox 启动策略强制禁用或绑定 TRR 到受控端点，策略版本绑定 environment generation。UI 自选 DoH 不能覆盖 Cage policy。 |
| `FIREFOX-DNS-CANCEL-BACKGROUND` | DNS handler 传递客户端 context，旧导航取消立即释放 exchange lease，并设置有界并发/超时。取消只停止该 operation，不杀整个 Firefox 或 guest 网络。 |
| `BROWSER-AUTH-URL-PERSIST-01` | 普通导航与 login context 共用敏感 URL 分类，state/code/token 不写普通状态。发现未知 OAuth 参数时宁可不持久化并显示恢复入口，不能假定安全。 |
| `LINUX-CLIPBOARD-IMPORT-WORLD-READ-01` | 目录和文件用受控 ACL/group，第三 UID 读取必须拒绝。权限修复不能让当前 owner lease 丢失，回收由 scanner 负责。 |
| `LINUX-CLIPBOARD-COLLECT-GATE-01` | collect 由 worker-ready/定时 orphan scanner 触发，不依赖 file URI 事件。有效引用和 lease 未结束前不得清理。 |
| `WIN-CLIPBOARD-READ-RETRY-01` | 同一 sequence 的 sharing violation/provider busy/image decode 失败进入有界 backoff，成功后才推进 observed。错误提示去重，避免用户看到无限 toast。 |

## N/B 交叉项逐条归属

这些条目同时影响隔离和连续使用。它们不能由只修网络或只修 UI 的小组分别实现，否则会出现“安全了但每次切换都丢任务”或“流畅了但旧连接还在发包”的分裂结果。

| 问题编号 | 共享 owner | 讨论后的边界 |
| --- | --- | --- |
| `BROWSER-EVENT-HALFOPEN`、`BROWSER-SSE-NO-PANE-KEEPALIVE-01` | `ConnectionLifecycle` | 半开 SSE 不能写新 generation。pane 隐藏只降低刷新，真正断线才撤销 connection lease。 |
| `BROWSER-UPLOAD-CANCEL-HIDDEN`、`BROWSER-UPLOAD-TAB-SWITCH-01`、`BROWSER-DROP-COORDINATE-DRIFT-01` | `FileTransaction` + `FocusManager` | viewer 切换不能隐式取消 operation。拖放目标变化必须回滚/unknown，旧 target 不能接收文件。 |
| `NATIVE-ACTION-CROSS-GENERATION-01`、`NATIVE-ACTION-PAGEHIDE-01` | `AccountManager` + `OperationContext` | native action 同时绑定 connection/account epoch，隐藏页面不等于撤销后端 action。 |
| `CANDIDATE-UX-18`、`CANDIDATE-UX-19`、`M-05`、`M-06`、`M-07` | `MobileSecurity` | 设备撤销与账号锁同时撤销 upload/file/terminal lease。旧手机回执不能恢复已撤销资源。 |
| `MOBILE-UPLOAD-CONCURRENCY-MEMORY-01`、`MOBILE-UPLOAD-NO-CANCEL-01`、`MOBILE-UPLOAD-OVERWRITE-RACE` | `FileTransaction` + `MobileSecurity` | 并发上限和取消只作用于对应 device/operation。未知完成不能覆盖新文件，也不能删除唯一源。 |
| `ACCOUNT-DEFAULT-CACHE-EPOCH-01`、`ACCOUNT-MUTATION-AFTER-LOCK-01`、`ACCOUNT-LOCK-ACTIVE-JOB-01`、`ACCOUNT-LOCK-TAILNET-ACCESS-01` | `AccountManager` + `GateLifecycle` | 锁定是 epoch/lease 事务，既撤销网络可达性，也撤销缓存、proxy job 和账号写入。 |
| `AGENT-ACCOUNT-REMOVE-GUEST-SCHEDULE-STALE-01`、`CODEX-ALL-ACCOUNTS-DISABLED-01`、`CODEX-MOBILE-ACCOUNT-REMOVE-RACE-01` | `AccountManager` + `GuestSchedulePublisher` | 主机移除、guest manifest、mobile roster 需要 dirty marker 和幂等重试。迟到 removal 不能复活账号或把空状态当成功。 |
| `FIREFOX-COPY-SWITCH-LOSS-01`、`FIREFOX-CLIPBOARD-MEDIA`、`WIN-DL-FAILED-SOURCE-IMMORTAL` | `ClipboardBroker` + `FileTransaction` | viewer 切换不丢异步 clipboard/file payload。图片/文件能力缺失要显示能力状态，不能静默转成空文本。 |
| `FIREFOX-HIDDEN-STREAM`、`FIREFOX-RESOURCE-UNBOUNDED`、`FIREFOX-RESTART-MISSING` | `ViewerLifecycle` + `ResourceGovernor` | 隐藏 Firefox 降频并保留必要事件，资源纳入受限 slice，崩溃采用有界重启和新 generation。 |
| `FIREFOX-JOB-PREVIOUS-UNDEFINED-01`、`FIREFOX-OAUTH-DUPLICATE-01`、`WIN-BROWSER-LOGIN-TTL-01` | `BrowserVault` + `FocusManager` | 登录 job 使用明确 request key/owner/TTL，空 previous 不得与空状态匹配，重复 OAuth 复用或关闭旧任务。 |
| `WIN-FILE-CHOOSER-CROSS-TAB-CANCEL-01`、`CANDIDATE-UX-01` | `WindowsFileBroker` + `FileTransaction` | chooser owner 和 source identity 跨 tab 保持唯一，cancel 与 deliver/ack 串行。 |
| `WIN-CLI-CREDENTIAL-PLAINTEXT-01`、`WIN-REMOTE-LOCALE-PENDING-REBOOT-01`、`WIN-SETTINGS-PENDING-APPLY-01` | `WindowsCapabilitySecurity` + `CapabilityMatrix` | 代理清洁环境和 pending reboot 都必须绑定 connection generation，UI 不能显示旧能力。 |
| `UX-REMOTE-WINDOWS-TAILNET-UNSUPPORTED-01`、`WIN-OUTPUT-LINK-01`、`WIN-VOICE-01` | `CapabilityMatrix` | 远程 Windows 不支持的 tailnet/输出/语音能力在入口处明确 `unsupported`，不能把失败交给网络层猜测。 |

## 方案争论的最终裁决

- **推荐**：共享策略核心 + 分层生命周期 + 最终边界适配器。`EgressPolicy`、`GateLifecycle`、`AccountManager`、`ProcessOwner`、`FileTransaction`、`BrowserVault` 和 `CapabilityMatrix` 是共享 primitive，不是把所有请求塞入一个全局锁。
- **拒绝**：仅在 UI/启动参数/单个 API handler 加检查。它们都不能证明最终出口、旧连接、迟到回执或跨窗口 owner。
- **拒绝**：用一次失败就 kill 全环境的“统一 fail-closed”。它会放大故障、破坏长任务和恢复体验。正确做法是最终数据边界 fail-closed，资源级 `draining/unknown`，控制面 `degraded`，恢复只创建新 lease。
- **必须保留**：host control/maintenance 例外独立、guest data 永不 fallback、旧 epoch/lease 永不续租、unknown 不自动重放、pane 切换不撤销 operation、源文件无 ack 不删除。

## 其余 N/B 记录的边界依赖

下列 B 记录主要由人体工学或会话小组负责交互设计，但它们仍有网络/IP/沙盒后果。这里给出安全侧不可省略的接口，避免“交给 UX”被误解为可以跳过隔离判定。

| 问题编号 | 安全侧必须保留的约束 | 交互侧可讨论的内容 |
| --- | --- | --- |
| `CANDIDATE-UX-03`、`CANDIDATE-UX-04`、`PROJECT-SHARE-OPEN-FAIL` | 项目 mutation 绑定 account/project epoch 和 idempotency key。刷新失败不能把旧共享权限、旧目录或旧 agent manifest 当成已更新。 | 成功提交与刷新失败的文案、重试入口和双窗口提示。 |
| `CANDIDATE-UX-14`、`CANDIDATE-UX-15`、`CANDIDATE-UX-20` | 文件 owner、source hash、ACL、delivery/ack 与 connection generation 必须一致，不能因 UI 列表刷新清掉仍在交付的文件。 | 文件列表的 pending/unknown 展示和继续按钮。 |
| `CODEX-ALL-ACCOUNTS-DISABLED-01`、`CODEX-MANUAL-SELECT-DISABLED-01`、`CODEX-MOBILE-ACCOUNT-REMOVE-RACE-01` | selected account、default `~/.codex`、mobile pinned turn、guest manifest 和 quota/cache 使用同一 subject/epoch，不能把禁用账号当作可发包身份。 | 全部账号禁用后的引导页和恢复路径。 |
| `CODEX-ARCHIVE-STOP-RESULT-DROPPED-01`、`CODEX-CREATE-PLACEHOLDER-GHOST-01`、`TERMINAL-RECOVERY-ENDED-STATE-01` | stop、archive、placeholder、terminal lease 和 guest process owner 必须同一事务。未知 stop 不得自动重放或复活已结束进程。 | 归档、停止和恢复状态的可见反馈。 |
| `CODEX-PURGE-EXTERNAL-RACE-01` | 删除前复核 writer owner、inode/version 和 connection/account epoch。未知 writer 时不能 unlink 唯一工作产物。 | 删除确认和失败后的保留/清理操作。 |
| `CODEX-SCHEDULE-REMOVE-STALE-01`、`AGENT-ACCOUNT-REMOVE-GUEST-SCHEDULE-STALE-01` | guest schedule/manifest/shim 使用 durable dirty marker、版本和 retry queue。断线时不能假报 guest 已移除，恢复后也不能复活旧账号。 | 显示“等待客机收敛”的状态和重试。 |
| `DEVICE-LINK-GENERATION-FORMAT-01`、`HOST-FILE-SELECTION-CONSUME-01` | device/link、host chooser 和 pagehide 绑定 server lease、connection generation、owner proof。host 文件未确认交付时保留源。 | 短码切换、文件选择和连接重建时的恢复提示。 |
| `DIAGNOSTICS-LEGACY-EXPORT-DATA-LOSS-01`、`RUNTIME-CONFIG-STOP-NONATOMIC-01` | 诊断/运行时配置用跨文件 journal、fsync 文件和目录、恢复顺序。导出或停止失败时不得删除唯一日志或留下部分 guest 网络配置。 | 导出进度、停止中和恢复入口。 |
| `MOBILE-FILE-VERSION-STALE`、`MOBILE-UPLOAD-CONCURRENCY-MEMORY-01`、`MOBILE-UPLOAD-NO-CANCEL-01`、`MOBILE-UPLOAD-OVERWRITE-RACE` | 移动文件使用 content version/reservation/bounded stream/cancel lease，绑定 device/account epoch，锁定后旧设备不能覆盖或继续上传。 | 并发上限、取消按钮和同名文件冲突提示。 |
| `NATIVE-ACTION-CROSS-GENERATION-01`、`NATIVE-ACTION-PAGEHIDE-01`、`UX-BROWSER-ACTIVATE-INPUT-RACE-01`、`UX-BROWSER-ACTIVATE-ROLLBACK-01` | 页面隐藏、焦点切换和 native action 不得让旧 connection 接收输入或继续执行无主副作用。 | activate/rollback 动画、焦点恢复和快捷键释放。 |
| `RUNTIME-CONFIG-STOP-NONATOMIC-01`、`TERMINAL-ATTACHMENT-DISCONNECT-COMMIT-01`、`UX-TERM-PTY-SHORT-WRITE-01` | PTY/write ack、runtime stop 和 connection disconnect 需要明确 `confirmed/unknown`。路径已贴入不能只凭 upload finished 推断。 | 短写重试、断线提示和人工核对。 |
| `UX-REMOTE-KEYS-SWITCH-RELEASE-01` | 切换时清理旧 connection 的 key state，不得让旧 viewer/guest 继续接收按键。 | 修饰键释放、焦点回到目标 pane 的人体工学。 |

## 本稿对修复阶段的边界

- 本稿**没有**修改 Go、C#、Python、JavaScript、桌面或 guest 代码。
- 本稿**没有**宣称任一网络、代理、IP、沙盒、账号锁或目标机路径已经修复或验收。
- 本稿**没有**重新运行旧测试。实现阶段只应根据每个 primitive 设计新的 focused fault injection 和 Windows/Debian 目标观察，避免用旧绿灯掩盖新边界。
- “主机控制面例外”不是放宽 guest 隔离的理由。“用户体验顺畅”也不是允许旧连接、旧 epoch 或未知副作用继续运行的理由。

实现讨论若推翻本稿推荐，必须同时写出被推翻的不变量、受影响入口、恢复路径和新的泄露/封号/断网风险，不能只以局部测试通过作为理由。

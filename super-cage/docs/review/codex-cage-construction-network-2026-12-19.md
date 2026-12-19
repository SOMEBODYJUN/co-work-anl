# Codex Cage 网络/IP/沙盒最终施工方案

日期：2026-12-19  
状态：施工裁决，供下一轮逐条打补丁使用  
范围：宿主机控制面、客机数据面、维护通道、出口策略、代理闸门、账号锁定、Windows relay/Wintun、跨边界文件权限耦合  
本文件不修改产品代码，也不宣称已经通过新的运行测试。

## 1. 施工结论

网络与沙盒的修改顺序已经确定。第一条代码补丁必须先建立网络状态契约和持久化日志，然后才能改变出口策略。不能先改 UI、浏览器启动参数、Windows relay 或清理进程。原因是这些组件都必须读取同一组 `account_epoch`、`connection_id`、`environment_id`、`network_generation` 和 `operation_id`，否则每个局部修复都可能留下旧代次继续出网的旁路。

最终施工顺序如下：

1. 建立三种 context、代次、租约、`unknown` 结果和 durable journal 的共享契约。
2. 把 `EgressPolicy` 和 `EgressGate` 变成唯一的客机数据面出口边界。
3. 把宿主机控制面、维护通道、代理订阅和 redirect 接到各自明确的 context。
4. 把账号锁定、暂停、恢复、renew、作业取消和 tailnet/HTTP proxy/browser vault/native proof/terminal lease 的 drain 接到同一代次。
5. 把 Windows relay、Wintun、adapter/route、进程 owner 和环境变量清理接到 gate 的生命周期。
6. 再接入文件与剪贴板的 ACL、owner lease、manifest 和回执。文件传输的完整施工由文件边界方案负责，本方案只规定网络安全所需的耦合点。
7. 最后进行独立反方验收和用户可见状态校核。UI 只能消费服务端 capability 和状态，不能自行推断网络是否安全。

每个批次都是独立提交。批次未达到其退出条件时，不进入下一批次。失败副作用必须记录为 `unknown` 或 `failed`，不能用通用自动重试隐藏外部事实。

## 2. 三种运行 context

所有出网、代理拨号、DNS 查询、订阅获取、relay 建立和维护请求都必须携带下面的 context。context 是安全边界和审计字段，不是 UI 标签。

| context | 允许的工作 | 必须经过的边界 | 明确禁止 |
| --- | --- | --- | --- |
| `guest_data` | Debian 或 Windows 客机中的 GPT/Codex、Firefox、Chromium、终端、Git、npm、pip 和用户代码出网 | 客机 EgressPolicy、EgressGate、代理租约、DNS/目标地址重复检查、当前 `network_generation` | 直接访问宿主机管理端口、任意私网或 loopback、借维护通道绕过代理、使用旧代次连接 |
| `host_control_plane` | 宿主机控制 API、vsock/SSH 管理链路、移动端控制、状态与审计回执 | 控制面认证、连接 owner、目标 allowlist、`account_epoch` 和 `connection_id` 校验 | 把控制面凭据或宿主机 socket 注入客机数据面、把控制面通道当作客机任意互联网出口 |
| `maintenance` | 启动所需镜像、代理核心、签名更新、软件包和代理订阅 | 明确的维护 allowlist、签名/哈希校验、redirect 逐跳检查、独立维护日志和租约 | 继承 `guest_data` 的用户凭据，向客机暴露维护代理，借维护请求改变用户暂停或账号锁定意图 |

默认拒绝适用于每个 context。允许项必须由 context 的 capability 和目标 allowlist 明确给出。维护例外不会扩大 `guest_data`，宿主控制面也不会成为隔离证明。

## 3. 共享状态与安全不变量

每个需要外部副作用的请求携带：

```text
request_id
operation_id
connection_id
environment_id
account_epoch
network_generation
context
owner_lease
```

必须满足下列不变量：

- `EgressGate` 开启前，目标地址、DNS 解析结果、代理握手目标、端口和地址族已经通过当前 context 的 `EgressPolicy`。
- DNS、HTTP redirect、CONNECT、SOCKS、重新连接、WebSocket、QUIC/UDP、WebRTC 和浏览器 packet 每次得到新目标时都重新检查。只检查初始 URL 不足以防 DNS rebinding 或 redirect 旁路。
- 账户锁、手动暂停、环境停止或网络策略变更先递增对应代次并持久化 `desired_closed`，再撤销 gate 和租约。旧代次的迟到回执只能落为 `unknown`，不能重新打开 gate 或写入新状态。
- `renew`、代理切换和订阅刷新只能延长当前有效租约，不能改变用户的暂停意图。用户明确恢复并完成新 gate lease 后，才允许从 `desired_closed` 进入 `opening`。
- 运行状态只有在 journal 提交点确认后才切换。内存中成功而磁盘或客机未确认时必须显示 `unknown`。
- 连接、进程、listener、代理作业、browser vault、native proof、文件 lease 和 tailnet key 都绑定 owner lease，至少包含账号代次、连接 ID、环境身份、目标 ID 和请求 ID。
- 客机数据面不能通过 `--no-proxy-server`、清理几个环境变量、普通 HTTP transport dialer 或隐藏 UI 控件证明隔离。最终边界必须是 gate 和目标策略。

## 4. 预定代码触点

下表是施工时的模块边界。路径是当前仓库中的预定触点，实际补丁仍需在实现前核对调用链，不能因为文件名相近而扩大修改范围。

| 责任 | 预定触点 |
| --- | --- |
| 出口策略与闸门 | `internal/cage/egress.go`、`internal/cage/exit_policy.go`、`internal/cage/gate.go`、`internal/cage/gate_control.go`、`internal/cage/gate_proxy.go`、`internal/cage/gate_ipv6.go`、`internal/cage/gate_probe.go`、`internal/cage/managed_proxy.go` |
| 宿主代理与订阅 | `internal/workbench/proxy.go`、`internal/workbench/proxy_interface.go`、`internal/workbench/proxy_exit_policy.go`、`internal/managedproxy/fetch.go`、`internal/managedproxy/core.go`、`internal/managedproxy/store.go`、`internal/hostproxy/transport.go`、`internal/hostproxy/proxy_windows.go` |
| 账号代次与锁定 | `internal/workbench/account_epoch.go`、`internal/workbench/account.go`、`internal/workbench/account_store.go`、`internal/workbench/control_lock.go`、`internal/workbench/control_lifecycle.go`、`internal/workbench/control_port.go`、`internal/workbench/control_proof.go` |
| 作业、终端与 tailnet drain | `internal/workbench/agent*.go`、`internal/workbench/terminal*.go`、`internal/workbench/tailnet.go`、`internal/workbench/control_port.go`、`internal/workbench/control_proof.go`、`internal/workbench/vault_*.go`、`internal/relay/server.go`、`internal/vsockrelay/relay.go` |
| 客机和虚拟机网络 | `internal/vm/networkconfined.go`、`internal/tenant/incus_policy.go`、`internal/tenant/proxy.go`、`internal/tenant/guest_account.go`、`internal/remotehost/connector.go`、`internal/remotehost/tenant_gateway_test.go` |
| Windows relay 与进程 owner | `internal/workbench/windows_network.go`、`internal/workbench/windows_network_process_windows.go`、`internal/workbench/windows_guest.go`、`internal/workbench/windows_safety.go`、`scripts/guest-os/guest-clipboard-windows/NetworkRuntime.cs`、`Relay.cs`、`RemoteNetworkPolicy.cs`、`RemoteSandbox.cs`、`RemoteSandboxPolicy.cs`、`GuestProcessJob.cs`、`WindowsCliRpc.cs`、`BrowserRpc.cs`、`TerminalRpc.cs` |
| 文件/剪贴板网络耦合 | `internal/clipboardfiles/ownership.go`、`internal/clipboardfiles/ownership_windows.go`、`internal/workbench/shared_clipboard.go`、`internal/workbench/windows_attachments.go`、`internal/workbench/browser_file_desktop.go`、`internal/workbench/desktop_file_open.go`、`internal/workbench/host_file_upload.go`、`scripts/guest-os/guest-clipboard-windows/WindowsFilePublication.cs`、`WindowsDesktopFiles.cs` |
| 状态和审计 | `internal/workbench/storage.go`、`internal/workbench/storage_paths.go`、`internal/workbench/safety.go`、`internal/cage/safety.go`、`internal/diagnostics/safety.go` |

## 5. 具体施工批次

### Batch N0：网络契约、代次和 durable journal

**目标**：先建立所有后续批次可共享的类型和恢复记录，不改变现有出网行为。

**必须完成**：

- 定义 `EgressContext`，只能取 `guest_data`、`host_control_plane`、`maintenance`。
- 定义 `EgressPolicy`、`GateLease`、`OwnerLease`、`EgressDecision`、`GenerationTuple` 和 `SideEffectResult`。结果至少区分 `confirmed`、`failed`、`unknown`、`stale_generation`。
- 代次至少拆成环境、连接、操作、viewer 四类。一个全局计数器不能替代这些代次。
- journal 记录 gate、proxy state、tailnet key/listener、launch manifest、账号代次、Windows adapter/route、文件 owner lease 的准备、提交、失败和未知结果。
- 兼容读取旧状态，先记录新字段，不在本批次自动清理旧资源。

**预定模块**：状态结构放在 `internal/cage` 与 `internal/workbench` 的共享边界，持久化接 `internal/workbench/storage.go`、`storage_paths.go` 和现有恢复路径。不要在此批次把 UI 或 Windows 进程树纳入行为改变。

**回滚**：journal schema 必须可向后读取。发现无法解析新记录时，停止打开新 gate，保留旧连接并报告 `unknown`，不得删除旧状态。通过 feature flag 关闭新字段写入，保留已写 journal 供恢复工具处理。

**退出条件**：每种副作用都有 owner、代次、提交点和 `unknown` 分支，恢复顺序可从 journal 重放。没有达到此条件，不能开始 N1。

### Batch N1：EgressPolicy 与 EgressGate

**目标**：将客机数据面的所有目标检查集中到一个最终边界，并保持控制面与维护面使用显式 context。

**必须完成**：

- `EgressPolicy` 统一检查数值 IP、域名解析结果、重定向、CONNECT/SOCKS 目标、端口和地址族。
- 默认拒绝 loopback、link-local、RFC1918、RFC6598 CGNAT、benchmark、文档网段、Class-E、IPv6 未允许范围、metadata 端点和未声明本地端口。规则必须覆盖 IPv4、IPv6、UDP/QUIC、WebRTC 和 DNS 返回值。
- 用户明确启用的本地开发服务使用独立 `user_local_capability`，带具体目标、端口、环境 ID、账号代次和 TTL。不能用“允许私网”替代它，也不能静默扩大到整个宿主机私网。
- 每次 redirect、重连、CONNECT、SOCKS、WebSocket、UDP/QUIC 或 DNS rebinding 都重新决策。
- `EgressGate` 成为真正拨号入口。`Egress.DialContext` 不得被当成最终隔离边界，所有直接调用必须改为从带 context 的 gate 获取连接。
- gate 关闭、租约过期、策略变化或代次不匹配时，新连接立即失败，旧连接进入 drain。不能用重试把旧代次恢复成可用。

**预定模块**：`internal/cage/egress.go`、`exit_policy.go`、`gate*.go`、`managed_proxy.go`，以及所有直接调用拨号器的宿主代理、客机和浏览器路径。`internal/workbench/proxy_exit_policy.go` 只能适配 policy，不另造第二套规则。

**必须与 N2 一起设计但分开提交**：N1 必须提供 context 接口和维护例外的调用契约，N2 才接入具体订阅和宿主控制流量。N1 不能把所有出网都硬套 `guest_data`。

**回滚**：只有在 N0 journal 已记录的情况下，通过 gate feature flag 回到旧读取路径。回滚时必须关闭新代次 gate、标记旧长连接为 `unknown` 并重新建立，不能让两套 gate 同时接受新客机请求。

### Batch N2：宿主控制面、维护通道与订阅

**目标**：让控制面和维护面可用且可审计，同时不能成为客机数据面旁路。

**必须完成**：

- `host_control_plane` 只允许 controller-authenticated 目标和明确的管理端口，携带 `connection_id` 与 `account_epoch`。客机请求不能伪造此 context。
- `maintenance` 只允许签名/哈希校验的 bootstrap、代理核心、镜像、更新和订阅源。订阅 URL 的每个 redirect 都按其 context 重新检查，下载内容必须验证签名或哈希后再应用。
- 手动刷新代理订阅只更新节点和配置，不改变 `desired_closed`、账号锁或用户手动暂停。只有用户明确恢复并建立新的 gate lease 才能打开客机出口。
- 维护失败、DNS 失败、redirect 失败或签名失败必须保留上一份可核对配置，结果为 `failed` 或 `unknown`，不能把部分新节点写成已生效。
- 清理客机环境时，代理变量采用 allowlist。明确处理大小写变体、`HTTP_PROXY`、`HTTPS_PROXY`、`ALL_PROXY`、`NO_PROXY`、PAC、WinHTTP 和凭据变量。维护凭据不能进入 guest process environment。

**预定模块**：`internal/workbench/proxy*.go`、`internal/managedproxy/fetch.go`、`core.go`、`store.go`、`internal/hostproxy/*`、`internal/appupdate/network.go`、Windows 客机的 `RemoteNetworkPolicy.cs` 与安装脚本。订阅刷新和 gate pause 共享 N0 的代次，但不把维护请求当作 guest 数据请求。

**回滚**：新订阅只有在 journal 提交、签名/哈希确认和 gate lease 对齐后才替换旧配置。任一环节失败，恢复旧节点和旧 policy，保留失败证据。不要自动重试会产生重复远端副作用的更新请求。

### Batch N3：账号锁、暂停、恢复与全资源 drain

**目标**：账号安全操作真正切断旧代次，而不是只让 API 返回拒绝。

**必须完成**：

1. 锁定/暂停开始时先递增 `account_epoch`，写入 `desired_closed` 并提交 journal。
2. 使旧 `network_generation`、gate lease、proxy job 和 renew 失效。
3. 按依赖顺序 drain：客机数据连接、代理作业、tailnet listener、HTTP proxy、浏览器 vault、native proof、mobile queue、terminal lease、guest process tree。
4. 每个入口和提交点检查账号代次。迟到回执不得复活旧连接、写入新账号状态或替换当前 proxy state。
5. drain 未完成时锁定结果只能是 `unknown`，并列出未确认资源。不能返回“已锁定”后继续保留可用长连接。
6. 解锁/恢复创建新 epoch 和新 connection lease，不能复用旧 browser vault、默认登录探针、额度缓存或 identity 结果。

**预定模块**：`internal/workbench/account_epoch.go`、`account*.go`、`control_lock.go`、`control_lifecycle.go`、`control_port.go`、`control_proof.go`、`agent*.go`、`terminal*.go`、`tailnet.go`、`vault_*.go`、`internal/relay/server.go`、`internal/vsockrelay/relay.go`。

**必须与 N1 一起验收**：锁定不是只改账号模块。必须证明 gate 关闭、renew 停止、旧连接 drain、listener 撤销和 browser/terminal lease 失效全部由同一 epoch 驱动。

**回滚**：不能回滚已经公开的账号锁 epoch。若 drain 失败，保持 `desired_closed`，标记未确认资源为 `unknown`，使用新 request ID 做恢复或人工核对。禁止把 epoch 直接减回旧值。

### Batch N4：Windows relay、Wintun、adapter/route 和进程 owner

**目标**：Windows 客机上的浏览器、终端和用户代码没有通过 relay、Wintun、环境变量或残留子进程逃出当前 gate。

**必须完成**：

- relay allocate、send、heartbeat、ACK、DNS、adapter 重连和 route 安装都绑定 `connection_id`、`network_generation`、owner lease 和 request ID。
- Wintun ring 分配失败、写包失败、发送超时、DNS/ACK 丢失、adapter 重连失败或 gate lease 失效时，先关闭 gate，再清理 adapter、地址、路由和旧连接。浏览器长连接进入 `unknown`，之后只按新代次重建。
- Windows 进程清理使用 owner identity、startup nonce、listener identity 和 Job Object/process group。不能只按 PID，也不能在释放 viewer relay 时误杀浏览器本体。单独 `cmd.Process.Kill()` 不足以保证子进程退出。
- 子进程环境使用明确 allowlist。清除或转换所有大小写代理变量、`ALL_PROXY`、`NO_PROXY`、PAC、WinHTTP 和凭据变量。不要把 relay 的完整环境复制给普通终端、Git、npm、pip、gh 或语言服务。
- 客机上的 `RemoteSandboxPolicy`、`RemoteNetworkPolicy` 和宿主 `windows_network*` 必须表达同一 policy decision。客机拒绝和宿主拒绝的原因应带同一 request ID，便于证明没有另一条隐蔽出口。
- route、DNS、Wintun 和 relay 的清理失败必须进入 journal。清理未知时不能声称“网络已关闭”，也不能自动复用旧 adapter。

**预定模块**：`internal/workbench/windows_network.go`、`windows_network_process_windows.go`、`windows_guest.go`、`windows_safety.go`，以及 `scripts/guest-os/guest-clipboard-windows/NetworkRuntime.cs`、`Relay.cs`、`RemoteNetworkPolicy.cs`、`RemoteSandbox.cs`、`RemoteSandboxPolicy.cs`、`GuestProcessJob.cs`、`WindowsCliRpc.cs`、`BrowserRpc.cs`、`TerminalRpc.cs`。

**必须与 N3 一起验收**：账号锁或暂停期间，Windows relay 不得被 renew 重新打开。Windows 睡眠唤醒、网络切换和 adapter 重建必须生成新的 connection lease，旧连接只能成为 `unknown` 或被明确关闭。

**回滚**：先关闭新 relay gate 并清理新 adapter/route，再决定是否恢复旧实现。清理失败时保持新 gate 关闭，记录 `unknown`，不通过旧 relay 继续出网。不能两套 relay 同时监听同一 owner 或端口。

### Batch N5：文件/剪贴板边界的网络耦合

**目标**：网络施工不制造文件泄露或跨账号交付旁路。完整文件实现由文件边界施工负责。

**必须完成**：

- 文件 source、destination、clipboard import、download 和 upload 的 owner lease 绑定 `account_epoch`、`environment_id`、`connection_id`、request ID 和 TTL。
- Debian 客机 clipboard import 和共享目录不得使用 world-readable 临时权限。Windows source manifest 由 owner lease、SHA-256、TTL 和孤儿扫描保护。
- 文件 ACL/专用组变更必须和 manifest、lease、ack 处于同一提交协议。不能先单独放宽 ACL，再等待后续补丁写 owner。
- 网络回执丢失时保留可核对 source，不重复交付，不因 UI 断开就删除唯一副本。取消、finish、deliver、ack 的未知结果交给文件 transaction 处理。
- 维护下载缓存与用户 guest data 文件必须使用不同的 context、目录和权限，维护凭据不能被文件交付 API 读取。

**预定模块**：`internal/clipboardfiles/ownership*.go`、`internal/workbench/shared_clipboard.go`、`windows_attachments.go`、`browser_file_desktop.go`、`desktop_file_open.go`、`host_file_upload.go`、`scripts/guest-os/guest-clipboard-windows/WindowsFilePublication.cs`、`WindowsDesktopFiles.cs`。本批次不能重新设计网络策略，只接入 N0 的 lease/context。

**回滚**：ACL 收紧失败时保留旧 source 但标记交付 `unknown`，不能恢复到全局可读。ACL 放宽或删除操作如果回执未知，保持最小权限并等待核对。

### Batch N6：独立反方验收与发布闸门

**目标**：在所有批次完成后，用独立执行路径证明没有新出口、旧代次和跨账号泄露。

**必须完成**：

- 反方检查不得复用实现中的同一判断函数来证明安全。应从外部 packet、DNS、WFP/路由、进程树、文件 ACL、journal 和用户可见状态分别取证。
- 验收覆盖 Debian 客机和 Windows 客机。Cloud Desktop 与 T3 Code 保持历史排除，不把它们混入本次发布判定。
- 每一个安全场景都记录目标、代次、request ID、gate 状态、外部观测、最终结果和是否有 `unknown`。
- 任何 `unknown`、旧连接仍能出网、维护通道可被 guest 使用、账号锁后 listener 仍存在、Windows 子进程残留或跨账号 ACL 可读，均阻止进入发布状态。

## 6. 必须同批次修改的耦合组

以下项目不允许拆成互相独立的“局部修复”。如果代码触及组内任一项，必须在同一批次提供其余契约和回归证据。

| 耦合组 | 必须同时改变 |
| --- | --- |
| 出口安全组 | `EgressPolicy`、`EgressGate`、DNS/redirect/CONNECT/SOCKS 检查、IPv4/IPv6/UDP/QUIC 决策、gate lease、network generation |
| 暂停与恢复组 | desired state、暂停意图、renew、代理刷新、用户明确恢复、旧连接 drain |
| 账号锁组 | `account_epoch`、job cancellation、tailnet listener、HTTP proxy、browser vault、native proof、terminal lease、guest process tree |
| Windows relay 组 | allocate/send/heartbeat、Wintun ring、adapter/route、DNS/ACK、gate close、owner identity、Job Object 清理 |
| 子进程环境组 | allowlist 环境、代理变量大小写、ALL_PROXY/NO_PROXY、PAC/WinHTTP、凭据变量、capability 记录 |
| 订阅维护组 | redirect 逐跳检查、维护 context、签名/哈希验证、配置 journal、旧配置恢复 |
| 文件网络耦合组 | owner lease、account epoch、environment/connection ID、ACL/专用组、manifest、TTL、ack/unknown |
| 持久化恢复组 | journal、临时文件/fsync/rename、上一版本备份、恢复顺序、未知副作用记录 |

## 7. 绝不能混合的改动

- 不能把三种 context 合并为一个布尔值，也不能用全局 `allow_private` 代替用户明确的本地 capability。
- 不能把 `EgressPolicy` 和 UI 焦点、窗口可见性、浏览器 tab 选择放在同一安全判断里。UI 只消费 capability。
- 不能全仓库盲改所有 `net.Dialer` 或关闭所有 IPv6。控制面和维护面有自己的显式 policy，客机数据面需按 context 进入 gate。
- 不能用代理刷新、节点切换或 monitor renew 代表用户恢复联网。刷新配置不得改变暂停意图。
- 不能把账号锁和文件删除、浏览器数据清除、缓存清理混为一个不可恢复操作。先撤销代次和网络资源，再由各自 owner lease 处理文件。
- 不能使用 pane 可见性或窗口焦点来撤销 connection lease。viewer 代次与 connection 代次分开。
- 不能按 PID 全局杀 Windows 进程，不能为释放 relay 杀掉浏览器本体，也不能只杀 shell 父进程。
- 不能把维护下载的凭据或代理环境复制给 guest data 进程，不能用维护成功证明客机隔离成功。
- 不能对 `unknown` 结果通用自动重试。恢复必须使用新 request ID，并先核对外部状态。
- 不能在新 gate 未完成 journal 提交前删除旧 gate、旧 adapter、旧 proxy state 或唯一文件 source。

## 8. 每批次的回滚协议

每个批次提交前必须声明其 commit point、可回滚字段和不可逆动作。通用协议如下：

1. 写入 `prepared` journal，包含 owner、代次和预期副作用。
2. 执行单一外部副作用或一组明确依赖的副作用。
3. 读取外部回执。成功写 `confirmed`，确定失败写 `failed`，丢失或冲突写 `unknown`。
4. 只有 `confirmed` 才能更新内存 desired/observed state 和当前 generation。
5. 回滚只撤销本批次新代次资源。若撤销结果未知，保持 gate 关闭和最小权限，等待核对。
6. 不对旧代次做隐式恢复，不把旧结果复制到新 request ID。
7. 任何恢复都创建新的 operation ID，且在 journal 中链接原操作。

不可逆或难以逆转的动作包括账号 epoch 递增、外部账号锁、远端 key 撤销、远端 listener 删除、文件删除和对外公布的 token 撤销。它们不做数值回滚，只做新 epoch 的恢复流程。

## 9. 新验收矩阵

这里列的是施工完成后要新增或定向执行的验收面，不要求现在重跑已经完成的历史测试。

| 面 | 必须证明 |
| --- | --- |
| context 隔离 | guest data 无法调用 host control-plane 或 maintenance 的凭据、socket、代理和目标 allowlist |
| 目标检查 | 初始 URL、每个 redirect、DNS 重解析、CONNECT/SOCKS、WebSocket、IPv4/IPv6、UDP/QUIC、WebRTC 都使用同一最终 policy |
| 本地 capability | 未声明的 loopback、RFC1918、CGNAT、metadata、宿主机端口全部拒绝。声明的单一用户本地目标只在 TTL 和代次有效 |
| 暂停与 renew | 手动暂停后刷新订阅和 monitor renew 不打开 gate。用户明确恢复才产生新 gate lease |
| 账号锁 | 锁定后旧 epoch 的 guest、proxy、tailnet、vault、proof、terminal 和长连接全部被拒绝、撤销或记录为 unknown |
| Windows relay | Wintun 分配/写包/ACK/DNS/重连任一步失败都会关闭 gate、清理 adapter/route，并阻止旧连接复用 |
| Windows 进程 | owner identity、startup nonce、listener identity 和 Job Object 只清理 Cage 所有的进程，不误杀浏览器本体，也不留下子进程 |
| 环境变量 | 普通客机进程不会继承 relay 凭据或隐藏代理变量。大小写、PAC、WinHTTP、ALL_PROXY、NO_PROXY 均有可见决策 |
| 文件 ACL | clipboard/download/upload 只对当前 owner lease 可读。跨账号、world-readable 临时目录和维护缓存复用均失败 |
| 恢复 | 宿主机重启、客机重启、睡眠唤醒、网络切换、进程崩溃和 journal 截断后，旧代次不会自动出网。未确认项可核对且不会被误报成功 |
| 外部证据 | 通过 packet、DNS、WFP/路由、进程树、ACL 和 journal 交叉验证，不只依赖内部函数返回值 |

## 10. 下一轮施工入口

下一轮从 **Batch N0** 开始，先提交网络契约、代次、owner lease、`unknown` 结果和 journal。N0 通过静态审查后才开始 N1。之后按 N1 到 N6 顺序逐条提交，每个提交只覆盖本批次的模块，不把 UX 设计、Cloud Desktop、T3 Code 或历史已完成的修复混入网络安全提交。

完成 N6 并通过独立反方验收后，才能把网络/IP/沙盒部分判定为可进入发布准备。该判定表示施工方案与证据链完整，不把尚未在真实 Windows 主机、Debian 客机、断网、IPv6、UDP、DNS rebinding 和实际账号锁流程中观察到的事实伪装成已验证。

# GPT/Codex Cage 网络、IP 与沙盒问题映射

日期：2026-12-18  
范围：分类矩阵中的 N 与 N/B 条目，排除 O 历史范围  
状态：修复前映射，未修改产品代码，未运行旧测试

本表把网络和沙盒问题绑定到唯一 canonical owner。交叉体验语义由 cross map 引用同一 owner，不另造安全补丁。

| 问题编号 | canonical_owner | primitive | source_invariant | target_scenario | observed_evidence |
| --- | --- | --- | --- | --- | --- |
| `NET-01`～`NET-20`、`NET-WIN-WINTUN-SEND-DROP-01`、`NET-HOST-PUBLICIP-RESERVED-01`、`NET-SUBSCRIPTION-EGRESS-PRIVATE-01`、`NET-SAFETY-PAUSE-RENEW-RACE-01` | EgressPolicy/GateLifecycle | EgressPolicy + desired/observed gate + network generation | 每个数据流、订阅重定向、CONNECT/SOCKS、DNS、WebRTC、Wintun 和 renew 都在最终边界检查当前地址、端口、代次与 lease；暂停/锁定/relay failure 只能 fail-closed | Windows host + Debian guest、Windows guest；私网/保留地址、DNS rebinding、IPv4/IPv6/UDP、代理 pause/renew、relay crash、已有长连接 | `internal/cage/egress.go`、`internal/netguard/netguard.go`、`internal/workbench/proxy.go`、`internal/workbench/safety.go`、`scripts/guest-os/guest-clipboard-windows/NetworkRuntime.cs`；当前仅源码证据，目标机保持 `unverified` |
| `FIREFOX-DNS-TRR-POLICY`、`FIREFOX-DNS-CANCEL-BACKGROUND` | EgressPolicy | DNS context + operation lease | Firefox DNS/DoH 请求不能绕过 Cage 地址策略，客户端取消必须终止旧查询，不得让废弃查询继续占用代理 | Debian guest Firefox 多 tab 快速导航、代理切换、取消/重连 | `internal/cage/firefox.go`、gVisor DNS handler、`internal/cage/egress.go`；需目标 DNS/出口观察 |
| `ACCOUNT-MUTATION-AFTER-LOCK-01`、`ACCOUNT-DEFAULT-CACHE-EPOCH-01`、`ACCOUNT-LOCK-ACTIVE-JOB-01`、`ACCOUNT-LOCK-TAILNET-ACCESS-01` | AccountManager | account epoch + operation lease + lock drain | 锁定后旧 epoch 不能提交 roster、凭据、quota/cache、proxy job、listener 或长连接；解锁创建新 epoch | 两窗口改账号、等待 operation lock 时锁定、代理 job 运行中锁定、旧 Tailnet 连接 | `internal/workbench/account_store.go`、`account_device.go`、`agent_accounts.go`、`proxy.go`；需锁定/断线/重连证据 |
| `TAILNET-LOGOUT-PERSIST-FAIL-01`、`TAILNET-KEY-REUSE-CROSS-ACCOUNT-01`、`TAILNET-AUTOSTART-ERROR-SILENT-01`、`TAILNET-CONNECT-ROLLBACK-01`、`TAILNET-DISCONNECT-ROLLBACK-01`、`TAILNET-KEY-PERSIST-ROLLBACK-01` | TailnetLifecycle | owner-scoped listener lease + durable journal | key、listener、HTTP proxy、连接和持久配置必须同一身份事务；保存失败不能出现内存已登出而旧连接仍可用或旧 key 跨账号复用 | logout 写盘失败、账号切换、autostart 错误、connect/disconnect 失败、旧连接访问 | `tools/tailnet/main.go`、account lock paths；需 tailnet peer/listener/SSH/HTTP proxy 负对照 |
| `WIN-CLI-CREDENTIAL-PLAINTEXT-01`、`WIN-LOCK-INPUT-RESET-01`、`WIN-REMOTE-LOCALE-PENDING-REBOOT-01`、`UX-REMOTE-WINDOWS-TAILNET-UNSUPPORTED-01` | WindowsBoundary | clean environment allowlist + capability matrix + connection generation | Windows 子进程不能继承宿主代理/凭据旁路；锁定/重连后的输入和能力快照不能跨代次；unsupported 不得暴露可点击路径 | Windows host/guest 普通终端、Git/npm/pip/gh、睡眠唤醒、远程 Windows tailnet、重连 | `scripts/guest-os/guest-clipboard-windows/RemoteSandbox.cs`、`WindowsCliRpc.cs`、`desktop/windows`、`ui/src/settings.jsx`；需真实 Windows 变量/出口/能力观察 |
| `BROWSER-AUTH-URL-PERSIST-01` | BrowserVault | auth classification + connection generation + secure persistence | OAuth state/code/token query 不得落入 `workbench-state.json`、SSE public state 或 restore URL；登录页只能由 login context 管理 | Chromium 手动打开 auth.openai.com/chatgpt URL、重启、导航、登录 callback | `internal/cage/browser-agent.mjs:43-50,605-610,1213-1218`；当前源码已确认，目标文件/重启证据待做 |
| `LINUX-CLIPBOARD-IMPORT-WORLD-READ-01`、`LINUX-CLIPBOARD-COLLECT-GATE-01`、`WIN-CLIPBOARD-READ-RETRY-01` | ClipboardBroker | ACL/group + format-independent collect + retry lease | 剪贴板导入只对受控 UID 可读；collect 不依赖 file URI；同一 sequence 读取失败可退避重试且不吞 payload | Debian text/PNG-only 重启、第三 UID 读取、Windows provider busy/decode race | `internal/cage/shared-clipboard.py:220-267,562-700`、`scripts/guest-os/guest-clipboard-windows/ClipboardAgent.cs:154-205`；需 ACL/重试/回收目标证据 |
| `CANDIDATE-UX-18`、`CANDIDATE-UX-19`、`M-05`、`M-06`、`M-07` | MobileSecurity | mobile account epoch + request lease | 手机旧 epoch 在锁定后不能读取文件、改变终端、abort 上传或写入 session；上传/文件回执必须绑定设备和代次 | 旧手机请求持有后锁定、设备撤销、并发 finish/abort、移动端账户切换 | `internal/workbench/mobile_uploads.go`、`mobile_files.go`、`mobile_terminals.go`、`account_device.go`；需设备锁/撤销目标证据 |
| `WIN-REMOTE-LOCALE-PENDING-REBOOT-01`、`WIN-CLI-CREDENTIAL-PLAINTEXT-01` | WindowsCapabilitySecurity | CapabilityMatrix + ProcessOwner | pending reboot/环境能力和子进程清洁状态必须来自服务端 connection generation，不能让旧能力/变量继续生效 | Windows 重启、远程 host 切换、终端/语言服务新建 | 同上；与 UX map 共享用户可见状态，安全 owner 仍为本行 |

## 网络映射的统一失败语义

所有行都要求 `failed`、`stale` 或 `unknown` 明确可见；未知网络、账号锁、listener、文件权限或订阅副作用不得自动重试并报告成功。主机控制面、维护下载和 guest data 需要三个明确 policy context，不能把 host 例外误套进 guest gate，也不能用 host `net.Dialer` 代替最终 guest EgressPolicy。

# GPT/Codex Cage 交叉问题映射

日期：2026-12-18  
范围：分类矩阵中同时影响代理、IP、沙盒边界和人体工学的 B 类问题  
状态：修复前映射，未修改产品代码，未运行旧测试

B 类问题不能拆成互不知情的安全补丁和界面补丁。每个条目都必须有一个 `canonical_owner`，并由同一共享原语同时保证边界结果和用户可见结果。

## 账号、锁定与 Codex 会话

| 条目 | canonical owner | 共享原语 | 状态不变量 | 目标场景 | 主要证据 |
| --- | --- | --- | --- | --- | --- |
| `ACCOUNT-MUTATION-AFTER-LOCK-01`、`ACCOUNT-DEFAULT-CACHE-EPOCH-01`、`ACCOUNT-LOCK-ACTIVE-JOB-01`、`ACCOUNT-LOCK-TAILNET-ACCESS-01` | AccountManager | account epoch、operation lease、lock drain | 锁定后的旧 epoch 不能提交 roster、凭据、代理、listener 或缓存 | 两窗口修改、等待锁时锁定、代理 job 运行中锁定 | `internal/workbench/account_store.go`、`account_device.go`、`agent_accounts.go`、`proxy.go` |
| `CODEX-MOBILE-ACCOUNT-REMOVE-RACE-01`、`CODEX-ALL-ACCOUNTS-DISABLED-01`、`CODEX-MANUAL-SELECT-DISABLED-01`、`AGENT-SCHEDULER-STALE-SELECT-01` | AccountManager | identity state machine、selected-account lease | roster、default `~/.codex`、mobile pinned turn、guest manifest 和 selected ID 不得分裂 | 手机 turn 运行时移除、暂停手动账号、全部账号禁用、恢复旧 selected ID | `internal/workbench/codex_accounts_http.go`、`codex_accounts.go`、`codex_sessions.go`、`agent_scheduler.go` |
| `CODEX-CREATE-PLACEHOLDER-GHOST-01`、`TERMINAL-RECOVERY-ENDED-STATE-01` | SessionStateMachine | intent/observed state、durable journal、terminal lease | placeholder、TerminalID、running 和 owner 必须原子一致，非零退出不能复活 | PTY 绑定失败、ensure 失败、非零退出、磁盘满、环境重启 | `internal/workbench/codex_terminal.go`、`terminal_session.go`、`terminal_recovery.go`、`mobile_cli_store.go` |
| `CODEX-ARCHIVE-STOP-RESULT-DROPPED-01` | SessionStateMachine | stop intent、unknown result、owner lease | 归档成功不能掩盖 guest stop 未确认，外部 turn 必须进入可核对状态 | stop 超时、锁定中归档、迟到 stop 回执、手机 turn 持续写入 | `internal/workbench/session_metadata.go`、`codex_sessions.go`、`internal/cage/codex_sessions.py` |
| `CODEX-PURGE-EXTERNAL-RACE-01` | RolloutLifecycle | writer lease、commit point、inode/version check | 删除前后 writer 归属必须一致，未知时不能 unlink | foreign writer 在检查后启动、delete 失败、重试清除 | `internal/cage/codex_sessions.py:1399-1437,471-483` |
| `CODEX-SCHEDULE-REMOVE-STALE-01`、`AGENT-ACCOUNT-REMOVE-GUEST-SCHEDULE-STALE-01` | GuestSchedulePublisher | durable dirty marker、retry queue、manifest version | 主机移除成功前 guest manifest/shims 必须收敛，失败不能假装完成 | guest 断线后移除、恢复、重启、新终端 | `internal/workbench/codex_accounts_http.go`、`agent_accounts.go`、`agent_launch.go` |

## 浏览器、终端与输入目标

| 条目 | canonical owner | 共享原语 | 状态不变量 | 目标场景 | 主要证据 |
| --- | --- | --- | --- | --- | --- |
| `UX-BROWSER-ACTIVATE-INPUT-RACE-01`、`UX-BROWSER-ACTIVATE-ROLLBACK-01`、`UX-REMOTE-KEYS-SWITCH-RELEASE-01`、`BROWSER-DROP-COORDINATE-DRIFT-01`、`BROWSER-UPLOAD-TAB-SWITCH-01` | FocusManager | viewer generation、operation lease、pending→active/rollback | 视觉 active、后端 active、RemoteView、输入和拖放 target 必须一致 | 慢 activate、切 Firefox/终端、按住修饰键、滚动后完成拖放、并行上传 | `ui/src/main.jsx`、`views.jsx`、`remote-input.js`、`file-transfer.js`、`internal/cage/browser-agent.mjs` |
| `BROWSER-EVENT-HALFOPEN`、`BROWSER-SSE-NO-PANE-KEEPALIVE-01`、`FIREFOX-HIDDEN-STREAM`、`NET-WIN-RECONNECT-01` | ConnectionLifecycle | connection/viewer generation、heartbeat lease | pane 隐藏只能降频，连接断开才撤销。旧流不能写新状态，也不能因隐藏切换丢失长任务 | 半开 SSE、Firefox 隐藏、Windows 网络重连、浏览器切回 | `ui/src/main.jsx`、`internal/cage/browser-agent.mjs`、`ui/src/display-session.mjs`、`terminal-reconnect.mjs` |
| `NATIVE-ACTION-PAGEHIDE-01`、`NATIVE-ACTION-CROSS-GENERATION-01`、`HOST-FILE-SELECTION-CONSUME-01`、`DEVICE-LINK-GENERATION-FORMAT-01` | NativeActionManager | server lease、connection generation、unknown result | 页面关闭、连接切代或宿主选择失败后，副作用不能继续无主执行，也不能丢失可恢复回执 | pagehide 途中上传、host 文件选择后断线、设备短码切换、重连 | `ui/src/agent-native.js`、`api.js`、`desktop/windows/MainWindow.cs`、`internal/workbench/agent_native.go` |
| `TERMINAL-ATTACHMENT-DISCONNECT-COMMIT-01`、`UX-TERM-PTY-SHORT-WRITE-01`、`S-08` | TerminalDelivery | terminal lease、write acknowledgment、unknown result | 上传完成不等于路径已贴入。PTY 短写和断线必须显示未交付并保留重试 | finish 后断线、PTY 短写、切换到另一个 Codex 终端 | `ui/src/views.jsx`、`internal/workbench/terminal_session.go`、`cli_channel.go` |

## 文件、剪贴板与项目共享

| 条目 | canonical owner | 共享原语 | 状态不变量 | 目标场景 | 主要证据 |
| --- | --- | --- | --- | --- | --- |
| `F-01`、`F-03`～`F-08`、`CANDIDATE-UX-01`、`CANDIDATE-UX-14`、`CANDIDATE-UX-15`、`CANDIDATE-UX-20`、`DESKTOP-OPEN-CLAIM-BUSY` | FileTransaction | owner lease、stage/hash/deliver/ack、durable journal | 交付、取消、清理和刷新必须区分已交付、未确认和失败，消费端收到后不能删除唯一副本 | 大文件、宿主打开、迟到 cancel、刷新失败、窗口关闭 | `internal/cage/desktop-files.py`、`desktop-downloads.py`、`ui/src/browser-downloads.jsx` |
| `WIN-FILE-01`～`WIN-FILE-14`、`WIN-FILE-OPEN-EXPIRY`、`WIN-FILE-CHOOSER-CROSS-TAB-CANCEL-01` | WindowsFileBroker | owner token、TTL、SHA-256、temp+FlushFileBuffers+rename、孤儿扫描 | 同一 chooser 只能有一个提交者，空间和 source identity 有界，失败不会留下不可回收状态 | 双窗口 chooser、多文件中断、重启、大文件 direct-final、保留名和同尺寸替换 | `scripts/guest-os/guest-clipboard-windows/WindowsDesktopFiles.cs`、`AttachmentsRpc.cs`、`WindowsDesktopDownloads.cs` |
| `LINUX-CLIPBOARD-COLLECT-GATE-01`、`LINUX-CLIPBOARD-IMPORT-WORLD-READ-01`、`WIN-CLIPBOARD-READ-RETRY-01` | ClipboardBroker | ACL/group、format-independent collect、retry/backoff | 导入文件只对受控 UID 可读，回收不能依赖 file event，临时读取失败必须重试 | Debian text/PNG-only、第三 guest UID 读取、Windows provider busy | `internal/cage/shared-clipboard.py`、`scripts/guest-os/guest-clipboard-windows/ClipboardAgent.cs` |
| `MOBILE-FILE-VERSION-STALE`、`MOBILE-UPLOAD-OVERWRITE-RACE`、`MOBILE-UPLOAD-CONCURRENCY-MEMORY-01`、`MOBILE-UPLOAD-NO-CANCEL-01` | MobileFileTransaction | content version、reservation、bounded stream、cancel lease | 同名文件不会无条件覆盖，分块读取不能混入不同版本，取消和内存峰值有界 | 两窗口同名上传、同尺寸替换、多大文件并发、锁定后 abort | `internal/workbench/mobile_files.go`、`mobile_uploads.go`、`ui/src/mobile-cli/files.jsx` |
| `PROJECT-SHARE-OPEN-FAIL`、`CANDIDATE-UX-03`、`CANDIDATE-UX-04` | ProjectTransaction | idempotency key、commit/refresh split | 提交成功与刷新失败要分别显示，重复请求不能制造假失败或重复项目 | create/delete 响应丢失、刷新 503、另一个窗口同时修改 | `internal/workbench/project_groups.go`、`project_remove.go`、`ui/src/project-dialog.jsx` |

## 代理暂停、网络状态与运行时清理

| 条目 | canonical owner | 共享原语 | 状态不变量 | 目标场景 | 主要证据 |
| --- | --- | --- | --- | --- | --- |
| `NET-SAFETY-PAUSE-RENEW-RACE-01`、`ACCOUNT-LOCK-ACTIVE-JOB-01`、`NET-WIN-RECONNECT-01` | GateLifecycle | desired/observed gate、network generation、short lease | pause/lock/reconnect 期间不得 renew 或重新打开 gate，旧连接进入 unknown/drain | renew 与 pause 并发、proxy job 运行中锁定、Wintun 重连 | `internal/workbench/safety.go`、`proxy.go`、`windows_network.go` |
| `NET-SUBSCRIPTION-EGRESS-PRIVATE-01`、`NET-HOST-PUBLICIP-RESERVED-01`、`NET-01`～`NET-20` | EgressPolicy | target parser、address-family policy、final gate check | guest data、host control-plane 和维护下载使用明确 policy context，私网/保留地址和未授权端口在最终边界被拒绝 | redirect、DNS rebinding、CONNECT/SOCKS、WebRTC、IPv4/IPv6/UDP、host exception | `internal/cage/egress.go`、`internal/netguard/netguard.go`、`internal/workbench/proxy.go`、Windows relay |
| `WIN-PROC-01`、`WIN-DISPLAY-01`、`WIN-LIFE-01`～`WIN-LIFE-03`、`WIN-AGENT-01` | ProcessOwner | owner identity、startup nonce、Job Object/process group、listener identity | relay 释放不能误杀浏览器本体，停机/锁定后受控子孙不能继续联网或写文件 | 终端子孙进程、viewer 断线、关机/睡眠、多 Windows session | `internal/workbench/terminal_windows.go`、`windows_display.go`、`desktop/windows/MainWindow.cs` |
| `RUNTIME-CONFIG-STOP-NONATOMIC-01`、`PERSIST-TEMP-01`、`DIAGNOSTICS-LEGACY-EXPORT-DATA-LOSS-01` | DurableJournal | cross-file journal、fsync file+directory、recovery order | 多文件状态不能半提交，旧日志只有导出成功后才能删除，重启可补偿 | 磁盘满、导出失败、停止中崩溃、host/guest 状态不一致 | `internal/workbench` persistence paths、`internal/diagnostics` |

## 交叉验收要求

所有 B 条目必须同时检查网络边界和用户体验。每个条目在修复计划中填写以下字段。

- `canonical_owner`
- `shared_primitive`
- `source_invariant`
- `target_scenario`
- `observed_evidence`
- `unknown_result`
- `recovery_action`

一个共享原语的修复不能关闭另一个 owner 的条目。独立评判组需要在正常、迟到、重复、取消、断线、重启、锁定、代理暂停、双窗口和长时大文件场景中同时观察外部事实与界面状态。

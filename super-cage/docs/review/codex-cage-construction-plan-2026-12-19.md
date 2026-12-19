# GPT/Codex Cage 统一施工方案

日期：2026-12-19  
状态：施工基线已收敛，等待主线提交后进入代码施工  
范围：整个 GPT/Codex Cage，重点是 Windows 主机、Debian 客机、Windows 客机，以及 Firefox、Chromium、ChatGPT、Codex、终端、编辑器和大量文件的连续工作流。

本文件把分类矩阵、完整 issue 映射、网络设计、人体工学设计和反方辩论收敛成唯一施工顺序。它不是候选方案集合。后续实现按本文件的批次、边界和闸门执行。

本阶段没有修改产品代码，也没有重跑已经完成且没有经过新路径的旧测试。Cloud Desktop、T3 Code、Orca、Claude Desktop 和 Science 历史条目保留索引，不进入本次 GPT/Codex 施工分母。完整 active 分母仍以 `codex-cage-issue-map-complete-2026-12-18.md` 的 184 行为准，分类以 `codex-cage-classification-2026-12-18.md` 为准。

## 施工总决策

1. 先冻结契约和分母，再修改产品代码。
2. 先落地共享状态原语，再接入网络和账号边界，再接入持久化、文件交付、焦点和能力矩阵。
3. 同一共享根因的 issue 必须同批处理。不能为单个入口复制局部状态机。
4. `viewer_generation` 只控制画面刷新和可见性。它不能取消仍需继续的上传、下载、登录或终端作业。
5. 旧代次、迟到回执、连接中断和未确认的外部副作用都进入 `stale` 或 `unknown`。它们不能自动重试，也不能显示成功。
6. 网络安全闸门在服务端或 relay 最终边界生效。UI 只显示 observed state，不能充当安全边界。
7. 回滚保留已经建立的安全阻断。网络回滚默认保持 closed，文件回滚保留 source，账号回滚不恢复旧 epoch，视图回滚不恢复旧输入。
8. 每批只新增击穿该批共享不变量的故障注入和目标平台证据。没有被新提交路径影响的旧测试不重跑。
9. 每批必须由独立反方组签字后才能进入下一批。发现新 N、U、B 同类问题时回到对应共享批次，不用局部 workaround 掩盖。

## 全局施工契约

### 统一上下文

所有 HTTP 入口、后台 job、浏览器、终端、native action、文件操作、代理和 guest 回执都携带以下字段。

- `environment_generation`
- `connection_generation`
- `operation_generation`
- `viewer_generation`
- `account_epoch`
- `project_id`
- `provider`
- `target_id`
- `intent_id`
- `request_id`
- `owner`

操作开始、执行副作用前、提交结果前都重新检查上下文。代次不匹配只能返回 `stale_generation` 或进入 `unknown`。

### 统一结果状态

每个副作用都使用 `accepted`、`running`、`confirmed`、`failed`、`cancelled` 和 `unknown`。`unknown` 是安全状态，表示外部事实尚未确认。它不等于成功或失败。

停止、上传、下载、登录、代理暂停、账号锁、归档、清除和文件交付都必须有明确的提交点、确认点和恢复动作。未知结果不能自动重试，用户只能在新 request 和新 lease 下重试或进入核对流程。

### 统一持久化

单文件状态使用临时文件、`fsync`、原子替换和上一版本备份。多文件状态使用 durable journal、版本号、owner、generation 和 account epoch。恢复先校验 journal、hash、进程 owner 和代次，再决定是否继续。无法证明一致性时保持只读历史和 `unknown`。

### 不可合并的边界

| 边界 | 固定规则 |
| --- | --- |
| guest 数据面与 host 控制面 | 两套 policy context，guest 不能继承 host 的放行结论 |
| 网络 gate 与 account epoch | gate 代次和账号代次分别递增，锁定必须同时撤销两者 |
| operation lease 与 viewer generation | 隐藏或切 pane 不得取消有效长任务 |
| transfer lease 与 delivery lease | 文件传输可以继续，最终投递必须重新确认目标 |
| browser 本体与 viewer relay | 进程 owner、startup nonce 和回收路径分开 |
| 视觉 active 与输入 target | 必须同一 FocusManager 协议确认，不能只改 CSS |
| UI optimistic state 与 observed state | UI 不得把点击或本地缓存当作外部事实 |
| source 身份与路径名称 | 文件以 hash、大小、版本和 owner 识别，不能只看路径和修改时间 |
| 账号显示名与执行身份 | 不按邮箱或名称合并账号，执行身份由 account epoch 确认 |

## 批次总览

| 批次 | 目的 | 主要 owner | 进入下一批的硬条件 |
| --- | --- | --- | --- |
| 0 | 冻结分母、契约版本和边界 | Mapping gate、独立反方组 | 184 行 active issue 都有唯一 owner，O 条目未混入 |
| 1 | 建立上下文、代次、lease、意图和结果协议 | `OperationContext`、`GenerationLease`、`IntentState`、`DurableJournal` | 所有副作用入口有提交门，旧代次无法写新状态 |
| 2 | 关闭出口、代理、DNS、账号锁和进程边界 | `EgressPolicy`、`GateLifecycle`、`AccountManager`、`TailnetLifecycle`、`ProcessOwner` | 无 fail-open，锁定后旧 epoch、旧连接和旧进程均被撤销 |
| 3 | 统一账号、Codex session、项目和恢复持久化 | `AccountManager`、`CodexSessionState`、`SessionStateMachine`、`ProjectTransaction`、`GuestSchedulePublisher` | 重启、并发 writer 和非零退出不能复活旧身份或旧作业 |
| 4 | 统一文件、剪贴板、下载、上传和终端交付 | `FileTransaction`、`WindowsFileBroker`、`ClipboardBroker`、`TerminalDelivery` | 每次交付可证明 delivered、failed、cancelled 或 unknown，权限和 source 可恢复 |
| 5 | 统一浏览器、焦点、输入、长时资源和能力矩阵 | `FocusManager`、`ConnectionLifecycle`、`ViewerLifecycle`、`CapabilityMatrix` | Windows 连续工作流无错误输入目标、无隐藏任务误取消、无未支持假入口 |
| 6 | 做跨批次接线和组合故障审查 | 所有共享原语之间的接线 | 组合故障没有新 N、U、B 问题，未知语义完整 |
| 7 | 目标平台独立裁决和发布闸门 | 独立反方组、Windows/Debian 验收组 | 两条目标线和全部 B 项有证据并签字，才能进入发布验收 |

## 批次 0  冻结分母和施工边界

**根因** 逐条清单、分类矩阵、网络设计和 owner 映射必须先成为单一事实来源。少一行会造成安全或体验漏审，重复 owner 会形成两套互相覆盖的状态机。

**模块和文件** 只审查并锁定以下文档，不改产品源码。

- `docs/review/codex-cage-issue-map-complete-2026-12-18.md`
- `docs/review/codex-cage-classification-2026-12-18.md`
- `docs/review/codex-cage-repair-architecture-2026-12-18.md`
- `docs/review/codex-cage-network-design-2026-12-18.md`
- `docs/review/codex-cage-mapping-independent-review-2026-12-18.md`

**一起处理的 issue** 全部 184 行 active 分母，以及历史 S 编号的索引完整性。`O` 条目只保留来源和范围说明。

**不能拆的边界** 分类、canonical owner、source invariant、target scenario、unknown result 和 recovery action 必须同一批锁定。不能先修某个网络行，再补它的交叉 B 行。

**依赖** 需要逐行检查 issue 编号、owner 唯一性、H 条目回指 N/U/B、Windows 文件编号展开、历史编号和三种目标平台场景。

**回滚点** 本批不产生产品数据。若映射复核失败，只回滚本文件的文档提交，不得开启任何产品 feature flag。

**完成定义** 184 行 active issue 全部能落到后续批次 1 至 5，且每行只有一个 canonical owner。`O` 不进入 active 分母，`unverified` 不改写为通过。

**进入批次 1** 独立反方组签字确认分母、范围和共享原语名称。未签字时停止产品修改。

## 批次 1  共享上下文、代次、意图和结果协议

**根因** 迟到响应、重复提交、空 previous ID、关闭对象复活和 unknown 假成功在项目、账号、代理、浏览器、终端和文件入口重复出现。没有统一协议，后续安全和 UX 修改会再造竞态。

**模块和文件**

- 新增或抽象共享 `OperationContext`、`GenerationLease`、`IntentState`、`ResultProtocol`、`DurableJournal` 接口。
- 接入入口基线包括 `internal/workbench/project_groups.go`、`project_remove.go`、`terminal_session.go`、`cli_channel.go`、`ui/src/main.jsx`、`ui/src/views.jsx`、`ui/src/session-list.mjs`、`ui/src/workbench-home.jsx`。
- 旧持久化读取入口和 guest manifest 先转为安全 observed state，不默认恢复 `running` 或 `open`。

**一起处理的 issue** `CANDIDATE-UX-02`、`CANDIDATE-UX-05` 至 `CANDIDATE-UX-13`、`CANDIDATE-UX-16`、`CANDIDATE-UX-17`、`CANDIDATE-UX-21` 至 `CANDIDATE-UX-25`、`S-04`、`S-06`、`S-07`、`S-26`、`S-29`、`S-34`、`S-37`、`S-40`，以及完整映射中 primitive 为 `IntentState + GenerationLease` 的所有行。它们共享同一提交门，不在各页面另做防抖或局部 generation。

**不能拆的边界** 四层 generation 必须同时定义。`viewer_generation` 只能降频和丢弃旧画面，不能取消 operation 或 transfer。`unknown` 不能被任何 UI adapter 转成成功。

**依赖** 无产品批次依赖。批次 0 的分母和字段名称必须先锁定。

**回滚点** 新 schema 采用兼容读取和独立 capability flag。关闭本批 flag 时，旧入口仍必须经过 fail-safe adapter。缺失字段进入 `unknown` 或 `unsupported`，不回到 `open`、`running` 或 `confirmed`。

**完成定义** 所有副作用入口在开始、执行前、提交结果前三次校验 context。旧代次只能得到 `stale_generation` 或 `unknown`。journal 有 commit、rollback、recovery 和 unknown 记录。

**新证据** 只做契约级迟到、重复、取消、断线和两个窗口并发故障注入。未经过本批路径的旧 UI 和网络测试不重跑。

**进入批次 2** 静态检查确认没有旁路状态机，独立反方签字确认 commit point、unknown 和 generation 层级。

## 批次 2  出口、代理、账号锁和进程边界

**根因** 网络目标解析、DNS、重定向、CONNECT/SOCKS、WebRTC、Wintun relay、订阅刷新和维护代理的 gate 状态分散。pause、lock、renew、reconnect 并发可能沿旧连接继续联网。账号锁若只改 UI 或 token，browser vault、native proof、Tailnet listener、proxy job、终端和进程仍可能保留能力。

**模块和文件**

- `internal/workbench/safety.go`、`proxy.go`、`windows_network.go` 以及统一 `netguard` 目标解析和 `EgressPolicy`。
- `GateLifecycle`、`AccountManager` 的 lock drain、`TailnetLifecycle`、Windows relay 和清洁环境 allowlist。
- `internal/cage/firefox.go`、`scripts/guest-os/guest-open.sh`、`scripts/guest-os/firefox-control.sh`、`scripts/guest-os/guest-clipboard-windows/RemoteSandbox.cs`、`WindowsCliRpc.cs`。
- `ProcessOwner` 负责 startup nonce、Windows Job Object 或等价进程组、listener owner 和有界回收。

**一起处理的 issue** `NET-01` 至 `NET-20`、`NET-WIN-WINTUN-SEND-DROP-01`、`NET-HOST-PUBLICIP-RESERVED-01`、`NET-SUBSCRIPTION-EGRESS-PRIVATE-01`、`NET-SAFETY-PAUSE-RENEW-RACE-01`、`FIREFOX-DNS-TRR-POLICY`、`FIREFOX-DNS-CANCEL-BACKGROUND`、`ACCOUNT-LOCK-ACTIVE-JOB-01`、`ACCOUNT-LOCK-TAILNET-ACCESS-01`、`ACCOUNT-MUTATION-AFTER-LOCK-01`、全部 `TAILNET-*`、`WIN-CLI-CREDENTIAL-PLAINTEXT-01`、`WIN-LOCK-INPUT-RESET-01`、`WIN-REMOTE-LOCALE-PENDING-REBOOT-01` 和完整映射中 `EgressPolicy`、`GateLifecycle`、`TailnetLifecycle`、`WindowsCapabilitySecurity` 的行。

**固定网络决定**

- guest 数据面、host 控制面、maintenance 下载和用户明确授权的本地能力使用四个 policy context。
- guest 数据面经过目标解析器和最终 `EgressPolicy`，拒绝 loopback、RFC1918、link-local、CGNAT、metadata、RFC6890 特殊网段和未授权端口。不会用全局规则误伤明确授权的本地开发服务。
- 订阅每次 redirect、CONNECT、SOCKS、DNS、WebRTC 和 packet relay 都重新检查目标。
- 手动刷新订阅只更新节点，不改变用户暂停意图。只有明确恢复或切换代理并取得新 gate lease 才能进入 `opening`。
- `--no-proxy-server`、环境变量清理或普通 `DialContext` 都不作为隔离证明。
- lock 先递增 `account_epoch` 并进入 `desired_closed`，再 drain proxy job、Tailnet listener、browser vault、native proof、terminal lease、mobile queue 和 guest process。

**不能拆的边界** `EgressPolicy + GateLifecycle + account_epoch + ProcessOwner` 必须同批接线。单独改 gate、单独改 UI 锁定或单独杀进程都不能关闭旧 epoch 旁路。host control 不能继承 guest data 的放行结果。

**依赖** 依赖批次 1 的 context、lease、journal 和 unknown。文件、浏览器和终端批次只能消费这里的 observed gate 和 account epoch。

**回滚点** 网络实现回滚时 gate 保持 `closed`。旧代理、Wintun adapter、路由、DNS redirect、Tailnet listener 和 browser connection 不得自动复活。只有新 connection generation、重新目标检查和新短 lease 都成功后才可打开。账号回滚保留旧 source 和 manifest，但不恢复旧 epoch 的写权限或联网权限。

**完成定义** 任何 relay、DNS、ACK、heartbeat、renew、pause、lock 或目标校验失败都不会 fail-open。真实出口和进程树能证明旧连接已 drain。锁定后旧 epoch 不能写 roster、凭据、proxy、listener、文件或终端。

**新证据** 只做私网、loopback、link-local、metadata、DNS rebinding、IPv4、IPv6、UDP、redirect、CONNECT、SOCKS、PAC、ALL_PROXY、NO_PROXY、WebRTC、Wintun send/heartbeat failure、pause/renew、lock drain、睡眠唤醒和进程 owner 故障注入。与 gate 无关的旧测试不重跑。

**进入批次 3** 网络反方确认无 fail-open、无旧 epoch 写入、无 relay 失败保持 open、无未授权 host control 继承 guest 放行。

## 批次 3  账号、Codex session、项目和恢复持久化

**根因** roster、默认 `~/.codex`、`CODEX_HOME`、selected account、quota cache、mobile pinned turn、guest launch manifest、placeholder、archive、purge、schedule removal 和 terminal recovery 分散写入。多文件提交、外部 writer、非零退出和重启会留下分裂状态，界面再把旧缓存或空状态当作当前身份。

**模块和文件**

- `internal/workbench/account_store.go`、`account_device.go`、`agent_accounts.go`、`codex_accounts_http.go`、`agent_launch.go`。
- `AccountManager`、`CodexSessionState`、`SessionStateMachine`、`RolloutLifecycle`、`GuestSchedulePublisher`、`ProjectTransaction`。
- `internal/workbench/project_groups.go`、`project_remove.go`、`ui/src/project-dialog.jsx`、`ui/src/workbench-home.jsx`、`ui/src/session-list.mjs`。
- 移动端 pinned turn、旧请求、quota 和 guest manifest 都以 account epoch 与 journal version 为键。

**一起处理的 issue** `ACCOUNT-DEFAULT-CACHE-EPOCH-01`、`ACCOUNT-MUTATION-AFTER-LOCK-01`、`ACCOUNT-LOCK-TAILNET-ACCESS-01`、`AGENT-ACCOUNT-REMOVE-GUEST-SCHEDULE-STALE-01`、`CODEX-QUOTA-STALE`、`CODEX-OWNER-STALE`、`CODEX-GHOST-TAB`、`CODEX-PANE-STALE-404-01`、`CODEX-REMOVE-SELECTION`、`CODEX-MANUAL-SELECT-DISABLED-01`、`CODEX-ALL-ACCOUNTS-DISABLED-01`、`CODEX-MOBILE-ACCOUNT-REMOVE-RACE-01`、`CODEX-CREATE-PLACEHOLDER-GHOST-01`、`CODEX-ARCHIVE-STOP-RESULT-DROPPED-01`、`CODEX-PURGE-EXTERNAL-RACE-01`、`CODEX-SCHEDULE-REMOVE-STALE-01`、`TERMINAL-RECOVERY-ENDED-STATE-01`、`PROJECT-SHARE-OPEN-FAIL`、`CANDIDATE-UX-03`、`CANDIDATE-UX-04`、以及完整映射中 `AccountManager`、`CodexSessionState`、`SessionStateMachine`、`RolloutLifecycle`、`GuestSchedulePublisher`、`ProjectTransaction` 的行。

**固定账号决定** 不按邮箱、显示名或 subject 单独合并账号。锁定时旧 epoch 立即撤销写权限和联网权限。只读 transcript 和可核对外部结果可以保留，但旧作业不继续运行。guest schedule removal 使用 durable dirty marker 和 retry queue，失败显示 unknown，不返回假成功。

**不能拆的边界** roster、default `CODEX_HOME`、selected account、quota、mobile pinned turn、guest manifest 和 session owner 必须同一 account epoch 发布。placeholder、archive、purge、stop 和恢复必须共享同一 `SessionStateMachine`，不能各写自己的 `running` 字段。

**依赖** 依赖批次 1 的 journal、intent、unknown 和批次 2 的 account epoch、lock drain、ProcessOwner。

**回滚点** 多文件提交只回到 journal 最后一个完整 commit。无法证明一致性时保留 source、只读历史和 dirty marker。恢复不重启旧进程、不复活旧 session、不重新打开旧 gate。

**完成定义** 两窗口并发、锁定中 mutation、guest 断线、外部 writer、placeholder 非零退出、archive/stop 迟到、purge race、schedule remove failure 和重启都不会产生 ghost、resurrection 或跨账号写入。

**新证据** 只做 journal 崩溃点、外部 writer、账号锁 drain、Codex 非零退出、旧 quota、移动端 pinned turn 和 guest schedule recovery。未经过 journal 或 account epoch 的旧会话测试不重跑。

**进入批次 4** 独立组确认所有 session 和账号外部副作用都有 commit、recovery、unknown 语义，且旧身份不能复活。

## 批次 4  文件、剪贴板、下载、上传和终端交付

**根因** 选择、暂存、传输、交付、确认、取消、刷新和清理混成一个状态。消费端可能先删除唯一 source，迟到 cancel 可能取消已交付文件，跨窗口 owner 不明。Windows temp、ACL、Debian clipboard 和终端附件没有共享提交点。

**模块和文件**

- `internal/cage/desktop-files.py`、`desktop-downloads.py`、`browser-uploads.mjs`、`shared-clipboard.py`。
- `ui/src/file-transfer.js`、`browser-uploads.jsx`、`browser-downloads.jsx`、`remote-input.js`、`views.jsx`。
- `scripts/guest-os/guest-clipboard-windows/WindowsDesktopFiles.cs`、`AttachmentsRpc.cs`、`WindowsDesktopDownloads.cs`、`ClipboardAgent.cs`。
- `FileTransaction`、`OwnerLease`、`WindowsFileBroker`、`MobileFileTransaction`、`ClipboardBroker`、`TerminalDelivery` 和文件相关 `NativeActionManager`。

**一起处理的 issue** `CANDIDATE-UX-01`、`CANDIDATE-UX-14`、`CANDIDATE-UX-15`、`CANDIDATE-UX-20`、`DEB-DL-DIRECT-PARTIAL`、`DEB-DL-DIRECT-ZERO`、`WIN-DL-FAILED-SOURCE-IMMORTAL`、`WIN-FILE-CHOOSER-CROSS-TAB-CANCEL-01`、`HOST-FILE-SELECTION-CONSUME-01`、`FIREFOX-COPY-SWITCH-LOSS-01`、`MOBILE-FILE-VERSION-STALE`、`MOBILE-UPLOAD-CONCURRENCY-MEMORY-01`、`MOBILE-UPLOAD-NO-CANCEL-01`、`MOBILE-UPLOAD-OVERWRITE-RACE`、`UX-MOBILE-UPLOAD-ERROR-RETRY-01`、`LINUX-CLIPBOARD-COLLECT-GATE-01`、`WIN-CLIPBOARD-READ-RETRY-01`、`TERMINAL-ATTACHMENT-DISCONNECT-COMMIT-01`、`UX-TERM-PTY-SHORT-WRITE-01`，以及完整映射中 `FileTransaction`、`OwnerLease`、`WindowsFileBroker`、`MobileFileTransaction`、`ClipboardBroker`、`TerminalDelivery` 的行。

**固定交付决定** 流程固定为 selection token、owner lease、stage、SHA-256/大小/版本、deliver、ack。transfer lease 和 delivery lease 分开。取消只能取消尚未交付阶段。消费端未 ack 前保留可恢复 source。Windows 使用受控 temp、`FlushFileBuffers`、原子 rename、ACL、TTL、孤儿扫描和有界配额。Debian 临时 clipboard 目录只允许指定 UID 或专用 group 读取，不使用 world-readable 权限。

**不能拆的边界** 权限、owner、source 身份、提交点、ack、cancel 和回收必须同批实现。不能先做 TTL 删除，再补 ack。不能用 viewer 隐藏取消后台传输。

**依赖** 依赖批次 1 的 intent/lease/journal、批次 2 的 account epoch 和 ProcessOwner、批次 3 的 session owner。Firefox、Chromium、终端切换只改变 viewer target，不改变 transfer lease。

**回滚点** 文件交付回滚保留 source、hash、owner lease 和 ack。ack 未确认时 source 继续保留直到观察窗口结束。TTL 只处理没有 owner、没有 heartbeat、已经过观察窗口且不在 recovery journal 的 source。已可能交付的唯一文件不能因 UI 回滚被删除。

**完成定义** 每个结果可证明为 `delivered`、`failed`、`cancelled` 或 `unknown`。跨窗口只有一个 owner。磁盘满、文件占用、断线、刷新失败、迟到 cancel、重复拖放、重启和第三 guest UID 都不会造成数据丢失、权限泄露或假成功。

**新证据** 只做 hash/ACL、交付 ack、迟到 cancel、磁盘满、断线重连、孤儿扫描、Windows temp 发布、Linux clipboard 权限、Firefox/Chromium 切换和终端 paste 短写注入。

**进入批次 5** 文件反方确认 source、hash、ACL、owner、ack 和 recovery 都可观察，且任何 unknown 不会自动重复交付。

## 批次 5  焦点、输入、浏览器生命周期、能力和长时体验

**根因** 视觉 active、后端 active、RemoteView、输入 target 和恢复入口在慢 activate、Firefox 登录 popup、Chromium/Firefox 切换、终端/编辑器切换、快捷键、拖放和页面隐藏时分裂。隐藏 pane 错误断开长任务，半开 SSE 和无界缓存让长时间使用越来越卡。UI 还暴露未支持、待重启或降级能力。

**模块和文件**

- `ui/src/main.jsx`、`views.jsx`、`remote-input.js`、`display-session.mjs`、`terminal-reconnect.mjs`。
- `ui/src/modal.jsx`、`account.jsx`、`settings.jsx`、`session-account.jsx`、`browser-data.jsx`、`browser-favorites.jsx`、`project-dialog.jsx`。
- `ui/src/codex-terminal-header.jsx`、`chatgpt-desktop.jsx`、`browser-uploads.jsx`、`browser-downloads.jsx`。
- `internal/cage/browser-agent.mjs`、`firefox.go`、`desktop/windows/MainWindow.cs`、`internal/workbench/native_routes.go`、`device_link.go`。
- `FocusManager`、`ConnectionLifecycle`、`ViewerLifecycle`、`BoundedCache`、`CapabilityMatrix`、browser activation、remote input、modal focus 和全局快捷键。

**一起处理的 issue** `BROWSER-DROP-COORDINATE-DRIFT-01`、`BROWSER-EVENT-HALFOPEN`、`BROWSER-SSE-NO-PANE-KEEPALIVE-01`、`BROWSER-UPLOAD-CANCEL-HIDDEN`、`BROWSER-UPLOAD-TAB-SWITCH-01`、全部 `UX-*FOCUS*`、`UX-TERM-GLOBAL-KEYS-01`、`UX-REMOTE-KEYS-SWITCH-RELEASE-01`、`UX-BROWSER-ACTIVATE-INPUT-RACE-01`、`UX-BROWSER-ACTIVATE-ROLLBACK-01`、`UX-CHATGPT-LOGIN-FOCUS-01`、`UX-LOGIN-POPUP-RETURN-01`、`FIREFOX-OAUTH-DUPLICATE-01`、`FIREFOX-JOB-PREVIOUS-UNDEFINED-01`、`CHATGPT-JOB-PREVIOUS-UNDEFINED-01`、`WIN-BROWSER-LOGIN-TTL-01`、`AUDIO-RECONNECT-STALE`、`FIREFOX-HIDDEN-STREAM`、`FIREFOX-RESTART-MISSING`、`FIREFOX-CLIPBOARD-MEDIA`、`FIREFOX-DISPLAY-FIXED`、`UX-TERMINAL-INACTIVE-KEEPALIVE-01`、`FIREFOX-RESOURCE-UNBOUNDED`、`CODEX-OUTPUT-SEEN-UNBOUNDED-01`、`CHATGPT-DESKTOP-STATUS-CACHE-UNBOUNDED-01`、全部 `CapabilityMatrix + IntentState` 行，以及完整映射中 `FocusManager`、`ConnectionLifecycle`、`ViewerLifecycle`、`BoundedCache`、`NativeActionManager`、`WindowsBoundary` 的行。

**固定体验决定**

- `FocusManager` 使用 request、activating、active、rollback 四态。视觉 active、后端 active、RemoteView 和输入 target 必须指向同一对象。
- 采用一个 FocusManager 协议和多个 pane/browser adapter，不使用一个全局互斥锁抢走 split pane 焦点。
- 登录 popup 继承 login context。Firefox 和 Chromium 各自保留 browser owner，完成回跳不能抢走用户当前焦点。
- 切换 target 时释放所有按下的键。旧 pane 不能继续接收输入。
- pane 隐藏只降低 viewer 刷新频率，后台下载、登录和必要事件保留最小通道。真正 connection teardown 才撤销 connection lease。
- `CapabilityMatrix` 由服务端按 host、guest、browser、connection generation 提供 `supported`、`unsupported`、`pending-reboot` 和 `degraded`。UI 不猜测能力，也不展示必然失败的可点击入口。
- 长时资源采用固定预算。每个 viewer 事件缓存最多 1,024 条或 4 MiB，终端隐藏输出最多 2 MiB，Firefox 每个 environment 最多 8 个活动资源。活动对象受保护，其他对象按 generation 和 LRU 回收。超过预算显示可继续的历史截断提示，不无限增长。

**不能拆的边界** FocusManager、ConnectionLifecycle、ViewerLifecycle、BoundedCache 和 CapabilityMatrix 必须同批完成。不能用 pagehide 取消所有作业，不能用全局焦点锁代替 pane owner，不能用静态 DOM 检查代替实际输入 target。

**依赖** 依赖批次 1 的 generation/intent、批次 2 的 observed gate、批次 3 的 session state、批次 4 的 delivery lease。UI 不得绕过后端状态或用 optimistic success 覆盖 unknown。

**回滚点** 焦点失败回到触发元素或进入明确 unknown，不静默切回旧 tab。viewer 回滚只改变 viewer state，不恢复旧 connection、account 或 network lease。能力 snapshot 缺失进入 unsupported 或 pending-reboot，不默认可用。缓存开关关闭时保留 bounded safe path，不能恢复无界 Map、Set 或 stream。

**完成定义** Windows 一日连续流程中，语音、Firefox Google 登录、Chromium 查阅、书籍和图片拖拽、Codex 终端、编辑器、设置和大量文件切换都满足输入目标一致、无错误重复加载、无卡键、无旧 pane 抢焦点、无隐藏任务误取消。未支持能力不出现假入口，数千 session 后资源仍在预算内。

**新证据** 只做 Windows host + Debian guest 和 Windows guest 的连续操作、慢 activate、popup 超时、修饰键切换、拖放坐标、SSE 半开、睡眠唤醒、音频重连、时区语言 pending reboot、能力矩阵和长时资源观测。旧单按钮或静态 DOM 测试不作为整批通过证据。

**进入批次 6** 人体工学反方按真实点击顺序确认视觉状态、后端状态和输入 target 一致，网络反方确认 pane 切换没有取消有效副作用，能力反方确认无未支持假入口。

## 批次 6  跨批次接线和组合故障

**根因** 单批通过不能证明组合路径。账号锁可能与文件交付、终端输入和浏览器登录同时发生。pane 切换可能与长上传、代理 pause、宿客断线和重启恢复同时发生。

**模块和文件** 只修改共享原语之间的接线和提交顺序，不新增局部状态机。重点审查以下连接。

- `EgressPolicy` ↔ `AccountManager`
- `GateLifecycle` ↔ `ConnectionLifecycle`
- `IntentState` ↔ `FileTransaction`
- `FocusManager` ↔ `ViewerLifecycle`
- `CodexSessionState` ↔ `GuestSchedulePublisher`
- `ProcessOwner` ↔ `WindowsFileBroker`、`TerminalDelivery` 和 browser relay

**一起处理的 issue** 所有 N/U/B 交叉项的组合行为，包括 `ACCOUNT-LOCK-ACTIVE-JOB-01`、`NATIVE-ACTION-PAGEHIDE-01`、`NATIVE-ACTION-CROSS-GENERATION-01`、`TERMINAL-ATTACHMENT-DISCONNECT-COMMIT-01`、`BROWSER-UPLOAD-TAB-SWITCH-01`、`NET-WIN-RECONNECT-01`、`WIN-SETTINGS-PARTIAL-APPLY-01`、`CODEX-ARCHIVE-STOP-RESULT-DROPPED-01` 和完整映射中的全部 B 项。此批不创建新的 canonical owner。

**不能拆的边界** 组合故障只允许修共享原语接线和提交顺序。禁止新增入口特判、全局 kill、重新引入 viewer cancel 或用 UI 文案掩盖 unknown。

**依赖** 批次 1 至 5 全部独立门槛通过，且每个 issue 的实际代码文件、状态机和证据字段已回填 mapping。

**回滚点** 组合接线回滚到最后一个通过单批门槛的提交。网络仍保持 closed，文件仍保留 source，旧 epoch 仍无权限，视图不重放旧输入。

**完成定义** 代理暂停、账号锁、宿客断线、Windows 睡眠、Firefox popup、Chromium 切换、长上传、终端 stop、文件 ack 延迟和重启恢复的组合正常与故障路径都没有新 N/U/B 问题。

**新证据** 只做跨批次组合故障注入和进程、出口、文件 owner、焦点 target 的同步观察，不重跑孤立旧测试。

**进入批次 7** 不参与实现的独立反方组确认新问题分母仍为空，所有 unknown 语义和回滚点均可执行。

## 批次 7  独立裁决和发布闸门

**根因** 源码看起来合理或旧测试通过，都不能证明 Windows 上连续数小时的真实行为，也不能证明出口和账号隔离。

**模块和文件** 不再新增产品功能。独立组审查全部共享原语、journal、策略配置、Windows host/guest 适配、Debian 文件权限、Firefox/Chromium adapter 和发布配置。

**一起处理的 issue** 184 行 active issue 的最终证据，不再按单个 issue 重写方案。每行必须有 source review、focused fault injection、目标平台观察和独立签字。缺失证据继续保持 `unverified`，不能改成通过。

**不能拆的边界** N、U、B 三类和所有交叉项同时裁决。不能先发布 UX 再补网络，也不能把 Windows guest 结果用 Debian guest 结果代替。

**依赖** 批次 1 至 6 的完成定义全部满足，mapping 已回填实际文件和 commit。

**回滚点** 发布候选版本保留每批 schema、policy 和 capability flag。发现 fail-open、旧 epoch 写入、权限残留、错误输入 target 或无界资源时，回到对应批次，不做全局回滚到未隔离旧实现。

**完成定义** 独立组明确写出没有发现新的同类 N、U、B 问题，并列出证据范围。

- Windows host + Debian guest 主路径通过。
- Windows guest 独立路径通过。
- Firefox、Chromium、ChatGPT、Codex、终端、编辑器和大量文件的一日流程通过。
- 代理暂停、锁定、恢复、宿客重启、浏览器切换、登录 popup、语音、拖放、终端、stop/archive/reopen、磁盘满和长时缓存均有观察记录。
- 不存在 fail-open、旧 epoch 写入、unknown 假成功、文件权限残留、输入落错 target、隐藏 pane 取消有效任务或能力状态误导。

## 固定的设计决定

为避免设计会议再次留下未裁决选项，本施工方案固定以下决定。

| 议题 | 施工决定 |
| --- | --- |
| unknown 观察窗口 | 控制面和 gate 采用 60 秒观察窗口，浏览器登录采用 5 分钟，文件交付采用 10 分钟或直到 ack。窗口结束仍未知时保留 source/journal 并要求用户核对，不自动重试 |
| host control 与 guest data | guest data 只允许经过 EgressPolicy 的声明目标。host control 和 maintenance 各有显式 allowlist，不能继承 guest 放行 |
| 账号锁与长期 Codex 任务 | 锁定立即撤销凭据、连接和写权限。transcript 可只读保留，外部作业结果若未确认就进入 unknown，不继续使用旧身份 |
| Firefox、Chromium 和 popup 焦点 | 一个 FocusManager 协议，browser adapter 各自持有 owner。没有全局互斥焦点锁，也不允许后台回跳抢焦点 |
| journal 版本 | 新 journal 从版本 1 开始递增。缺失或不支持的版本进入只读 unknown，禁止恢复 open/running |
| Windows 和 Debian 文件权限 | Windows 使用当前 Cage 用户的显式 ACL。Debian 使用指定 guest UID 或专用 group，临时目录禁止 world-readable |
| 长时缓存预算 | viewer 事件 1,024 条或 4 MiB，隐藏终端输出 2 MiB，Firefox 每 environment 8 个活动资源。活动对象受保护，其余按 generation/LRU 回收 |

## 回滚总则

回滚不是把全部旧代码重新打开。任何批次回滚必须保持以下安全事实。

- 网络默认 closed，旧 proxy、route、adapter、listener 和 browser connection 不自动复活。
- 账号旧 epoch 不恢复写入或联网权限。
- 文件保留 source、hash、owner、ack 和 journal，不能因 UI 回滚删除唯一副本。
- 进程按 owner 和 startup nonce 清理，不能杀整棵机器树。
- 视图只回滚 viewer state，不重放旧输入，不恢复旧 connection 或 network lease。
- schema 缺失字段进入 unknown 或 unsupported，不默认确认成功。

## 施工提交规则

每个产品提交必须在提交说明中写明以下内容。

1. 覆盖的 issue IDs 和 canonical owner。
2. 新增或修改的共享原语、状态和提交点。
3. 受影响的 Windows host、Debian guest、Windows guest、Firefox、Chromium、ChatGPT、Codex、终端、编辑器和文件入口。
4. 具体回滚 flag、数据恢复点和 unknown 处理。
5. 本批新增证据，以及明确未重跑的旧测试。
6. 独立反方签字位置和进入下一批的条件。

在批次 0 至 7 完成前，不把源码静态审查称为发布可用。在批次 7 独立签字前，不把 `unverified` 改成通过。

## 关联文档

- [codex-cage-classification-2026-12-18.md](./codex-cage-classification-2026-12-18.md)
- [codex-cage-repair-architecture-2026-12-18.md](./codex-cage-repair-architecture-2026-12-18.md)
- [codex-cage-network-design-2026-12-18.md](./codex-cage-network-design-2026-12-18.md)
- [codex-cage-issue-map-complete-2026-12-18.md](./codex-cage-issue-map-complete-2026-12-18.md)
- [codex-cage-fix-debate-integrated-2026-12-18.md](./codex-cage-fix-debate-integrated-2026-12-18.md)
- [codex-cage-fix-debate-sequence-2026-12-18.md](./codex-cage-fix-debate-sequence-2026-12-18.md)


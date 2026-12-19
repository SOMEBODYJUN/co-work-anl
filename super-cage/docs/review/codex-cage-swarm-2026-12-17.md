# Codex Cage swarm 审查汇总

日期：2026-12-17  
分支：`codex-sandbox`  
产品基线：`e3d9fc586a69e0111fbf2a63b7e229608c0d835e`

审查保存提交：本轮审查提交（见当前 `HEAD`）

本记录只保存审查结果。六个 6.3 Astra 方向均按只读方式复核，没有修改产品代码，也没有重复运行已完成的测试。

范围说明：远端仓库还有 `main`、`college-analyses`、`rebuild/research-v2`、`research/ppa`、`shop-search`、`work/cn-crisis` 和 `work/notes` 等分支。本记录只针对原本已检出的 `codex-sandbox`，没有把其他研究线混入本审查。

平台标记说明：`desktop/windows/` 证据指 Windows 主机上的 Cage 桌面/WebView2；`scripts/guest-os/guest-clipboard-windows/` 和 `scripts/guest-os/windows-browser.mjs` 指 Cage 内的原生 Windows 客机及其浏览器；`internal/cage/`、`internal/workbench/` 的普通 browser/terminal 证据指 Linux/Debian 客机路径，Windows 主机使用这条路径时仍然适用。Windows 主机的新环境默认选择 Debian 13；Windows 11 客机需要用户明确选择，并且要求 Windows 11 x64 专业/企业/教育版和完整 Hyper-V。后续登记同时写明 host、native-Windows-guest 或 Linux-guest，避免把“Windows 用户”误读成某一种客机。

## 结论状态

当前问题按两类继续维护，两个类别中的每一条都按同等最高优先处理，不再用高、中、低或 P1/P2/P3 分层。

1. 用户体验、操作归属和数据完成状态
2. 网络、IP、代理和沙盒边界

当前发布状态仍是 `UNVERIFIED`。真实 Windows、Debian 客机、macOS、移动设备、外部网络观察器和完整安装版链路没有形成 E4/E5 证据。

当前没有任何条目达到 `target-verified`。历史运行证据来自多个旧基线，只能证明当时版本的现象，不能证明当前审查快照的状态。产品源码基线是其父提交 `e3d9fc5`。

## 一、用户体验、操作归属和数据完成状态

### 仍未关闭的问题（同等最高优先）

| 编号 | 残留问题 | 主要证据 | 关闭条件 |
| --- | --- | --- | --- |
| S-01 | 空白终端可能认领错误会话 | `internal/workbench/codex_sessions.py:382` | 只按 account、thread、project 三元组恢复，空白终端不得宣称已有会话 |
| S-03 | 旧会话的 fork 或 exec fork 可能落到当前账号 | `internal/cage/client_runtime.py:678`、`internal/cage/codex-account.py:938` | fork 保留原 account/subject，跨账号必须显式选择 |
| S-05 | 停止后旧孙进程仍可与下一轮并行 | `internal/cage/codex_sessions.py:180,1339,1352` | 释放下一轮前核对整个 PGID 和受管子孙进程 |
| S-08 | A 轮迟到的 Esc 可能写入 B 轮 | `internal/workbench/cli_channel.go:944,957,970`、`terminal_session.go:264,349` | 输入携带 turn、lease、generation，失效动作丢弃并返回未确认 |
| F-01 | 桌面应用收到附件后迟到取消仍可能删除副本 | `internal/cage/desktop-files.py:158` | 消费端已收到后保留副本，取消只影响未交付请求 |
| L-01 | 停止状态 503 或任务替换会误报或持续等待 | `ui/src/quit.js` | 按 task ID 查询，有界重试并展示最终状态 |
| L-02 | Windows updater、工作台 catalog 和随包文档来源不一致 | `desktop/windows/AppUpdater.cs:13`、`internal/appupdate/catalog/catalog.go:18` | 统一发布来源、版本、哈希、签名和安装渠道 |
| S-31 | 连续浏览器 reset 失败可能覆盖唯一恢复副本 | `internal/cage/browser-data-profile.mjs:65-66,91-134` | 当前结果与未恢复副本分开保存，只有成功或明确确认才解除保护 |

### 同一收敛清单中的其他未关闭问题

| 范围 | 编号 | 现象 |
| --- | --- | --- |
| 会话与终端 | S-04、S-06、S-07、S-24 | 历史发现、创建回执、结束落盘和普通标签切换期间的迟到打开会改变错误焦点或产生重复终端 |
| 项目与资源 | S-25、S-27、S-28、S-30、S-35、S-36、S-38 | 迟到列表、共享链接、Skill 断链、模板替换、损坏记录和部分恢复会造成错误状态或不可恢复入口 |
| 下载与文件 | F-03、F-04、F-05、F-06、F-07、F-08、S-32、S-33、S-39、S-42、S-47 | 保存、清理、剪贴板、批量传输、上传、目录切换和宿主打开的阶段回执不完整 |
| 连续工作 | S-51、S-52、S-53、T-01、T-02 | 缓存刷新入口、终端焦点、同名项目标签和断线输入仍有问题 |
| 手机 | M-01、M-02、M-03、M-04 | 未确认发送、停止提示、草稿附件和迟到创建结果会冻结或覆盖用户当前页面 |
| 文案与小交互 | S-26、S-29、S-34、S-37、S-40、S-55、S-56、L-03、L-04、L-05、L-06 | 协议大小写、历史集合、兼容入口、缓存保存、macOS 恢复、筛选、迁移和提示语不一致 |

`PERSIST-TEMP-01` 仍保留为历史持久性问题。原子写失败后会留下 4096 字节临时文件，尚未完成现行清理逻辑的统一复核。

### 已标记为候选修复但仍需真实验收

`S-02`、`S-43`、`S-44`、`S-45`、`S-46`、`S-48`、`S-50`、`S-54`、`S-57`、`S-58`、`F-02`、`N-01`、`L-07` 已在当前审查记录中标注为代码候选修复。它们需要 Windows WebView2、真实 Debian 客机、外部编辑器、真实浏览器、官方 ChatGPT 登录、断网、重启和旧数据场景验收后才能关闭。

## 二、网络、IP、代理和沙盒边界

### 仍需定性或收口的网络策略

| 编号 | 残留边界 | 主要证据 | 当前判断 |
| --- | --- | --- | --- |
| NET-01 | 退役 T3/Magpie 等 external 模式使用宿主 `net.Dialer`，可绕过 Cage Egress | `internal/workbench/t3code_proxy.go:266-294,648-699` | Codex-only 默认路由已过滤。兼容代码仍需永久禁用或明确标记为隔离边界外 |
| NET-02 | 订阅和代理基础设施 DNS 经 hostproxy 与固定数值 DoH | `internal/managedproxy/fetch.go:21-75,105-110`、`store.go:303-304` | 这是主机控制面例外。严格无宿主 DNS/IP 暴露目标需要产品策略和外部观察证据 |
| NET-03 | 配置允许数值 IPv6 代理端点 | `internal/cage/config.go:68-86` | `net.ParseIP` 接受 IPv6。若目标是 IPv4-only，需要补充地址族策略 |
| NET-04 | Lima 保留迁移或外部配置中的额外 `portForwards` | `internal/vm/networkconfined.go:18-37`、`internal/vm/lima.go:270-275` | NetworkConfined 未覆盖端口转发残留，需要拒绝或显式白名单 |
| NET-05 | SSH agent/X11 关闭只在部分入口被强制 | `internal/vm/lima.go:740-742`、`internal/workbench/entry_config.go:804-806`、`runtime.go:98` | Workbench 主路径有关闭参数，直接 Lima.Shell、迁移配置和未来调用者仍需覆盖验证 |
| NET-06 | Incus 是共享内核降级边界 | `internal/tenant/incus_policy.go:98-109` | 没有逃逸证据，但不能与 QEMU/VZ 使用相同隔离强度表述 |
| NET-07 | `/api/agent/native*` 在 cookie 校验后可能绕过 account lock、epoch 和部分 guest checks | `internal/workbench/server.go:650-708`、`internal/workbench/agent_native.go:35-176` | 可能是锁屏解锁设计，也可能形成账户锁边界旁路。必须按动作逐项定性 |
| NET-08 | Native complete/claim 主要依赖窗口 proof，未再次绑定 connection | `internal/workbench/agent_native.go:115-174` | 需要两个窗口交叉读取和完成实验，确认 running item 是否可能跨窗口归属 |
| NET-09 | 账户锁路径保留最多四个最近 SSH terminal | `internal/workbench/entry_ssh.go:1409-1447`、`entry_kept.go:119-160` | 若锁定代表停止客机执行，需要证明保留进程无输入和外连。若允许后台运行，需要把它写成明确边界并做独立观察 |
| NET-10 | 账号模型文件提交路径会跟随用户预置 symlink | `internal/cage/agent-runtime.py:2829-2848` | 需要明确是否允许用户自建 symlink，并做跨账号 profile 写入负对照 |
| NET-11 | code-server 的 host cookie 与遗留 Lima port forwarding 组合可能形成跨 VM 浏览器归属风险 | `internal/cli/code.go:85-88,181-215`、`internal/vm/networkconfined.go:18-37`、`internal/vm/lima.go:270-275` | 需要端口白名单、编辑器 host 隔离和多 VM 浏览器实机验证 |
| NET-12 | 账户锁定不会明显撤销已有 native window proof 或队列项目 | `internal/workbench/agent_native.go:104-174`、`account_device.go:129-153`、`account_store.go:220-234` | 需要锁定后逐动作验证旧 proof、queue、claim、complete 和宿主动作 |
| NET-13 | 桌面 WebView 直接加载 localhost 控制器，没有 controller proof | `internal/workbench/control_proof.go:79-90`、`desktop.go:76-78` | 需要验证其他本机用户、端口竞争、旧 origin 和 ticket 不能获得控制权 |
| NET-14 | 本地其他用户占用 preferred port 或 IPv6 twin 会改变 controller origin 或阻止启动 | `internal/workbench/control_port.go:21-34,69-89` | 需要多用户端口争用、旧 WebView origin 和无法启动时的会话归属观察 |
| NET-15 | VNC 本地端口占用或伪造服务可能造成显示/输入归属误判 | `internal/workbench/vnc.go:22-52` | 需要核对监听者身份、端口争用和 guest generation，不能与 controller localhost 风险合并 |
| NET-16 | Windows workload 只注入大写 HTTP(S)_PROXY，未统一覆盖 ALL_PROXY、小写变量和 NO_PROXY | `scripts/guest-os/guest-clipboard-windows/RemoteSandbox.cs:198-228` | 需要对子进程、Git、npm/pip/gh、语言服务和失败代理逐项做实际出口观察 |
| NET-17 | Windows 浏览器路径没有 Linux 侧的非代理 WebRTC UDP 启动参数 | `scripts/guest-os/windows-browser.mjs:239-245,778-779,870-887` | 需要实机核对 WebRTC/STUN 的 IPv4/IPv6/UDP 在 WFP、重启和浏览器升级后仍关闭 |
| NET-18 | Windows 浏览器的 proxy bypass 在本地和远程路径都允许 `<-loopback>`；本地还显式放行 `127.0.0.1`、`localhost` 和编辑器域名，未限定到受控端口/服务，可能让页面直接接触任意 loopback 转发面 | `scripts/guest-os/windows-browser.mjs:46-48,239-245`、`RemoteBrokerPolicy.cs:156-202` | 需要核对 127.0.0.1、::1、localhost、任意本地端口和 DNS rebinding，只允许受控 broker |
| NET-19 | Windows 本地 GUI relay 的普通终端环境复制整个 relay 进程环境；没有像远程 headless 那样的清洁 allowlist，用户/宿主设置的代理、旁路和凭据变量可能进入 PowerShell、Git、语言服务和 CLI | `scripts/guest-os/guest-clipboard-windows/WindowsCliRpc.cs:154-159,225-237`、`TerminalRpc.cs:191-193`、`Relay.cs:42-55` | 在真实 Windows 上分别设置大小写代理、ALL_PROXY、NO_PROXY、PAC/WinHTTP 变量和凭据变量，观察普通终端、Claude CLI、Git、npm/pip/gh、语言服务的最终环境与出口；确认 WFP/packet 模式不能被环境变量改道 |
| NET-20 | Windows browser packet 模式显式使用 `--no-proxy-server`，安全性完全依赖外层 packet relay/Egress；当前没有证据证明 relay 崩溃、代理切换、租约撤销或浏览器已有长连接都会及时 fail-closed | `scripts/guest-os/guest-clipboard-windows/BrowserRpc.cs:405-414`、`scripts/guest-os/windows-browser.mjs:779,872-873`、`internal/workbench/windows_network.go:80-130` | 真实 Windows 长时间浏览、代理切换、relay crash、gate revoke、重连和已有 TCP/WebSocket 逐项观察进程、网卡、路由、DNS、IPv4/IPv6/UDP 与出口；不能把浏览器无代理参数当作独立隔离证明 |
| NET-WIN-WINTUN-SEND-DROP-01 | Windows Wintun relay 向客机发送数据包时，`allocate` 返回空指针会直接丢弃该包，`send` 的返回值和错误也被忽略；relay 与 gate 仍保持 ready/open，宿客 TCP、DNS 或 ACK 可静默丢包，浏览器/Codex 只表现为卡顿或超时，隔离状态与真实可用状态不一致 | `scripts/guest-os/guest-clipboard-windows/NetworkRuntime.cs:264-269` | 在 Wintun ring/queue 满、session 异常和发送失败场景记录宿主到客机的 TCP/DNS/ACK 丢包、relay 状态、gate 状态、浏览器重试和最终恢复；发送失败应上抛并终止 relay，由上层关闭 gate 并触发恢复 |
| NET-HOST-PUBLICIP-RESERVED-01 | 管理代理订阅的主机路由只用 `IsGlobalUnicast`、私有/回环/链路本地、CGNAT 和 benchmark 网段过滤地址，没有拒绝 `192.0.0.0/24`、文档网段、Class-E 等 RFC 6890 特殊前缀；DoH 返回这些地址时，主机维护面可能对特殊或本地路由目标建立固定 CONNECT，和 guest netguard 的保留地址策略不一致 | `internal/managedproxy/fetch.go:21-75,101-102,167`、`internal/netguard/netguard.go:121-156` | 通过被篡改订阅域名或显式数值 URL 返回每个特殊前缀，记录 DoH 解析、CONNECT 目标和主机出口；主机与客机应复用同一保留地址拒绝策略 |
| NET-SUBSCRIPTION-EGRESS-PRIVATE-01 | 客机路径下载代理订阅时直接把 `cage.NewEgress(cfg).DialContext` 交给 HTTP transport，未调用 `Egress.Allows` 或其他 netguard 目标过滤；显式数值 URL 或重定向到 `127.0.0.1`、RFC1918、169.254/16、100.64/10 等地址时，订阅请求可经上游 CONNECT/SOCKS 触达私有目标，绕过 host BootstrapClient 的公网地址限制 | `internal/workbench/proxy.go:157-177,281-289`、`internal/cage/egress.go:88-94`、对照 `internal/managedproxy/fetch.go:49-59,101-103` | 对客机订阅 URL、DoH 解析和重定向逐项注入私有/保留地址，确认请求在代理握手前被拒绝且 gate 保持关闭；主机与客机订阅路径应共享同一目标地址策略 |
| NET-SAFETY-PAUSE-RENEW-RACE-01 | 手动暂停/关闭外网先设置 `networkPaused` 并取消 monitor，但安全 monitor 在暂停前通过预检查后，进入 `finishSafetyObservation` 不再复核暂停状态，可能在暂停请求等待安全锁期间续租并发布 GateOpen，形成短暂重新开放 | `internal/workbench/safety.go:341-369,1535-1590` | 阻塞 Gate Renew 与并发 `/api/safety/close`，确认暂停期间没有 GateOpen、旧连接没有继续延长，暂停语义在并发边界保持 fail-closed |

### 已有防护但缺真实边界证据

源代码中已看到代理绑定回环地址、`allow-lan=false`、IPv6/UDP 默认关闭、Egress 代次和租约检查、旧连接清理路径，以及 QEMU/VZ 网络限制。这些属于源码层结论。

租户、手机和 relay 管理连接也属于主机控制面。`internal/mobilelink/tenant.go:120-130` 与 `internal/mobilelink/link.go:96-226` 使用宿主代理和网络连接，不能被 guest Egress 结论覆盖。应用更新和镜像下载同样需要单独记录出口。

VM base builder `vmname.Template+"-building"` 使用 `cage.NewEgress` 而不是完整 Gate lease/report 链路，见 `internal/limaembed/limaembed.go:69-125`。这是维护路径例外，需要确认构建环境没有项目挂载和用户数据，并把它从普通 Codex VM 的隔离结论中单独列出。

仍需在真实 Windows 宿主和 Debian 客机中观察 IPv4、IPv6、UDP、DNS、长连接暂停、代理故障、租约失效、重启、显式恢复和旧连接截止时间。还要核对宿主下载、bootstrap DNS、Lima 自定义端口、SSH agent/X11、进程树、Unix socket 和监听地址。

### 宿客边界的待验项目

- 文件共享需要覆盖 symlink race、跨挂载、权限、大小、取消、重试和迟到释放。
- 剪贴板和附件需要覆盖文本、图片、文件、断线恢复和消费端已收到后的取消。
- 账户锁需要覆盖 browser、file、proxy、terminal、native queue、claim、result 全部入口。
- vsock 失败后的 exec 降级需要验证 guest 身份、命令白名单、网络门禁和退出清理。
- 启动、崩溃、停止、重启后要采集宿主和客机进程树、监听端口、SSH 环境与转发清单。
- Incus 需要单独做 capability、mount、device、proc/sys、unshare 和 cgroup 边界验收。
- 账户锁后要分别验证旧窗口 proof、native queue、claim、complete、设备和诊断动作是否仍被允许。

## 台账完整性

当前审查文档明确延续到 `S-58`，但 `S-09`～`S-23` 的原始独立条目没有在现行文档中完整恢复。`S-09` 和 `S-23` 只有历史索引，`S-10`～`S-22` 没有现行条目。它们不能被推定为已解决，后续需要从历史登记逐条回填并去重。

统一状态应使用 `discovered`、`code-fixed-awaiting-target-evidence`、`target-verified`、`blocked-environment`、`historical-index-only` 和 `missing-record`。每条记录都要保存首次发现版本、当前 HEAD、证据引用、复现范围和目标环境缺口。主记录中的旧基线只能作为历史证据，不能证明当前 HEAD `e3d9fc5` 已通过。

本次 persistent 回查确认 Git 是浅克隆，当前只有 `e3d9fc5` 和审查文档提交，没有可恢复的旧审查提交。附带历史只保留主题摘要，没有 `S-09`～`S-23` 的编号映射。因此这些主题暂时保持未分配状态，不把它们强行归入现有编号。

可追溯但尚未分配编号的历史主题有：电脑短码批准请求缺少后端核对值、MCP 配置共享的凭据保护缺口、诊断归档的凭据保护缺口、重启时把已结束终端当作可恢复终端、过期原生操作回执阻塞后续请求，以及归档写入失败后仍删除旧诊断日志。当前可核对的两个主题坐标是 `ui/src/devices-dialogs.jsx:90-95` 与 `internal/workbench/devices.go:799-823`，以及 `internal/diagnostics/legacy.go:49-58` 与 `internal/diagnostics/stream.go:50-55`。它们只能作为待回填线索，不能替代缺失的逐条证据。

其中 MCP 配置保护、重启误恢复和过期原生回执目前只有历史摘要，没有足够的逐条原始证据。它们保持 `historical-index-only`，不新造编号，也不宣称当前版本仍然复现。

现行 `RELEASE-GATE.md` 和 `runtime-controls.md` 仍保留旧基线的 FAIL 行。它们应与当前 HEAD 状态并列保存，不能直接覆盖 `code-fixed-awaiting-target-evidence`。`PERSIST-TEMP-01`、五类 boundary contract 和 SBOX-B01～B06 也需要进入统一台账，否则会继续脱离两类总账单独存在。

`RELEASE-GATE.md` 只覆盖旧的八组发布闸门条目，是发布闸门子集，不是全量问题表。它没有覆盖 S-05、S-08、S-31、PERSIST-TEMP-01、S-24～S-58、F-03～F-08、L-03～L-07、M 和 T 系列。`BOUNDARY-CONTRACTS.md` 的 25 个场景也是最低边界矩阵，不是整个产品的覆盖分母。

### 新的待定候选

`CANDIDATE-UX-01`：手机 composer 上传完成的附件写入 `.super-cage/attachments` 后，移除附件或切换项目只清理前端状态和中止进行中的请求，没有看到删除已完成文件的调用。证据在 `ui/src/mobile-cli/composer.jsx:19-50` 和 `ui/src/mobile-cli/services.mjs:71-91`。这可能造成私有附件长期累积和后续归属混淆，但附件是否应在发送后保留尚未形成产品契约，因此先记为待定候选，不分配正式 F/M 编号。

`S-41` 的快速下载问题需要重新标定状态。当前 `ui/src/browser-downloads.jsx:31-38,55-68` 会按 `startedAt >= mountedAt` 观察挂载后的记录，后端在 `internal/cage/browser-downloads.mjs:104-114` 写入开始时间。历史复现不能直接证明当前 HEAD 仍有同一缺陷，保留为候选修复和目标环境验收项。

`S-49`、`S-55` 和 `S-56` 应从当前未修复清单降为候选修复复核项。当前代码分别有失败打开不清除焦点、活动会话补入侧栏预览和项目筛选保留逻辑。`S-24` 仍保留为当前候选缺陷，因为普通 `select()` 不增加 `desktopFocusRevision`，迟到的 A 打开仍可能在用户切到 B 后调用 `showTerminal(... focus:true)`。旧复现来自历史基线，仍需目标界面验收。

`S-43` 仍需区分两种情况。首次读取失败时保留历史行的逻辑已经存在，但成功读过列表后再遇到 503 时，首页是否显示“列表暂未更新”和重试入口仍需核对 `ui/src/session-list.mjs:51-63` 与 `ui/src/workbench-home.jsx:231-240`。

`CANDIDATE-UX-02`：工作台首页过滤掉没有标题的会话。`ui/src/workbench-home.jsx:60-63` 只保留有 `title` 的记录，空态在 `:273-276` 可能显示“还没有会话”，而后端会保留无标题的会话记录。需要确认产品是否提供稳定的标题回退，避免用户误以为会话不存在。

`CANDIDATE-UX-03`：项目创建提交成功但响应丢失时，重试可能把已存在项目显示成创建失败。前端 `ui/src/project-dialog.jsx:147-157,201-208` 没有请求幂等键，后端在 `internal/workbench/project_groups.go:301-307` 可能先提交 `projects.json` 再回包，重复请求会在 `:210-214` 因文件夹已属于项目返回 400。需要按目录或请求 ID 做结果核对。

`CANDIDATE-UX-04`：项目删除提交成功后，后续刷新请求失败可能把已完成删除显示成操作失败。`internal/workbench/project_remove.go:97-105` 先完成删除和解绑，`ui/src/project-dialog.jsx:99-105` 与 `ui/src/main.jsx:2741-2744` 再刷新状态。需要把提交结果和刷新结果分开表达。

`CANDIDATE-UX-05`：本机项目共享提交成功但回执丢失时，项目选择器不会留下共享行，重试会因同一目录已在共享而返回 409。`ui/src/project-dialog.jsx:55-66`、`internal/workbench/cloud_client_share.go:254-285`。需要按目录或会话重读共享状态，避免把已完成共享显示成失败。

`PROJECT-SHARE-OPEN-FAIL`：本机项目共享流程先通过 `shareLocalProject` 建立 grant 并把共享加入状态，再调用 `/projects/open`；如果打开项目失败、连接切换或回执丢失，catch 只显示错误，不撤销刚建立的共享。用户以为打开失败，但选中的本机目录仍保留 Cage 读写授权和客机挂载，可能造成长期权限残留与下次归属混淆。证据在 `ui/src/project-dialog.jsx:55-66`。应把共享和打开作为可回滚事务，或在打开失败后明确保留/撤销并给出状态。

`AUDIO-RECONNECT-STALE`：音频连接握手期间关闭环境声音、切换窗口或环境会让 `live()` 变为 false；`connect()` 直接返回，却没有清除 `opening=true`。重新启用音频后所有连接尝试都会因 `opening` 仍为真而跳过，声音永久停在 idle，只有重建整个 `AudioOutput` 才能恢复。证据在 `ui/src/audio-output.js:69-88`。所有取消/代次失效路径都应清理 opening、socket 和重试状态。

`FIREFOX-DISPLAY-FIXED`：独立 Firefox 固定启动 `Xtigervnc :79 -geometry 1600x1000 -depth 24`，后端报告固定 `display_scale=1`，standalone `RemoteView` 又跳过 `/firefox/resize`，只在主机端缩放固定 framebuffer。Windows 主机窗口变窄、分屏或高 DPI 时仍传输并解码完整 1600×1000 帧，页面滚动和动画会额外消耗 SSH/VNC 带宽、解码和绘制时间，符合“又慢又卡”的性能路径。证据在 `internal/cage/firefox-session.sh:31-34`、`internal/workbench/firefox.go:95-107,166-174`、`ui/src/views.jsx:127-152`。应让 Firefox 显示尺寸跟随可见 pane，或至少在固定尺寸下做自适应质量/帧率控制，并用首帧、输入到画面和长滚动慢尾对照。

`FIREFOX-HIDDEN-STREAM`：Firefox 的 `firefoxVNC` viewer 加入时传入空的可见性更新回调；RemoteView 切到终端或其他页面后虽然把显示 session 标记 hidden，后端 VNC reader 仍继续读取并向 WebSocket 写完整帧，直到隐藏流超时。切换工作时，Firefox 仍占用 CPU、带宽和浏览器解码预算，进一步放大卡顿。证据在 `internal/workbench/firefox.go:166-175`、`internal/workbench/vnc.go:137-162`、`ui/src/display-session.mjs:87-105`。隐藏 Firefox 应暂停/降频传输，并在重新显示时请求一次完整帧。

`FIREFOX-RESOURCE-UNBOUNDED`：独立 Firefox systemd unit 使用 `cage-firefox` 用户，但没有加入 `cage-browser.slice`，也没有独立 CPU/内存/OOM 预算；resource governor 只管理 `CAGE_BROWSER_USER` 和 `cage-browser.slice`。长期多标签、媒体或缓存增长时，Firefox 可抢占 Debian 客机的终端、Codex 和控制面资源，表现为整个 Cage 变慢甚至 OOM。证据在 `internal/cage/firefox.go:28-50`、`internal/cage/resource-governor.py:54-58,249-267`。应把 Firefox 纳入浏览器资源类或建立明确的受限专用 slice，并保留控制面优先级。

`FIREFOX-RESTART-MISSING`：Firefox systemd unit 没有 `Restart=on-failure`；session 脚本中 X server、Openbox、Firefox 或 OAuth opener 任一进程退出都会结束服务。Firefox ESR 崩溃或被杀后服务停在 failed/inactive，工作台只显示失败，需要用户手动重试，长时间研究会话不会自动恢复。证据在 `internal/cage/firefox.go:28-50`、`internal/cage/firefox-session.sh:53-74`。应增加有界自动重启和明确的重启代次，避免崩溃后静默消失或无限重启。

`FIREFOX-CLIPBOARD-MEDIA`：独立 Firefox 的 `RemoteView standalone` 明确把图片/文件粘贴实现为拒绝，只允许文本；普通 Linux 浏览器路径支持文件和图片传输。用户从书籍、截图或代码资料复制到 Firefox 研究页时只能先转成文本或改走其他浏览器。证据在 `ui/src/views.jsx:160-181`。应接入 Firefox 的文件/图片传输链，或在粘贴入口明确显示当前限制和替代操作。

`FIREFOX-DNS-TRR-POLICY`：独立 Firefox 启动脚本只设置 XDG/HOME 后直接启动 `/usr/bin/firefox-esr`，仓库没有 Firefox `policies.json`、`user.js` 或 `network.trr.*` 的强制策略。Firefox 用户可以在自身设置中启用内置 DoH/TRR，把查询交给任意外部端点，绕过 Cage `Egress` 对 AAAA、本地名称和受控 DoH 端点的 DNS 约束。Firefox 的 TCP 仍经过客机 Egress gate，但 DNS 查询策略和内部名称的外发边界不再由 Cage 控制。证据在 `internal/cage/firefox-session.sh:4-5,44`、`internal/cage/egress.go:167-183`。生产策略需要明确禁用 TRR，或强制绑定到受控端点，并在真实外站观察器与本地名称负对照中验收。

`FIREFOX-DNS-CANCEL-BACKGROUND`：gVisor DNS handler 对每个请求调用 `h.exchange(context.Background(), r)`，客户端取消、Firefox 放弃旧导航或页面切换不会把取消信号传入 Egress DNS 查询。`Egress.ExchangeDNS` 每次最多重试三次并可持续约 20 秒，代理抖动或多标签快速导航时，已无用的旧查询仍会占用代理连接和 goroutine，放大浏览器切换卡顿。证据在 `third_party/gvisor-tap-vsock/pkg/services/dns/dns.go:36-45`、`internal/cage/egress.go:189-214`。应把请求上下文传入 DNS exchange，并用快速取消/并发上限对照验证旧查询的释放时间。

`UX-DESKTOP-EXCLUSIVE`：工作台把 Firefox、ChatGPT/Codex 桌面应用作为 `desktopOpen` 下的单一桌面视图，`ui/src/main.jsx:332,2428-2432` 只渲染当前桌面应用，普通浏览器与终端区域在 `:2448-2511` 明确受 `!desktopOpen` 限制；`ui/src/desktop-workspace.jsx:57-58` 也把另一个桌面应用面板隐藏。用户无法在同一个 Cage 窗口里保留 Firefox 研究页面，同时查看 Chromium 页面、终端或编辑器，必须整页切换，连续“查资料—写代码—回看资料”会丢失并行参照和操作上下文。此项需要产品决策是否提供可控的桌面应用分屏/浮层，并验证切换时焦点、剪贴板和网络状态不会互相夺取。

`BROWSER-EVENT-HALFOPEN`：工作台的 `/browser/events` EventSource 只有 `onopen` 和 `onerror` 状态，`onopen` 后 `browserStreamReady` 一直保持为真；状态轮询在 `main.jsx:1387-1394` 只有事件流未就绪、尚未初始化或存在待登录页时才读取 `/browser/tabs`，而 `browser-agent.mjs:806-810` 的心跳只是 SSE 注释，没有被前端转成超时或重连信号。Windows 宿主、SSH 通道或中间代理出现半开连接时，连接可能既不触发 `onerror`，也不再传递标签事件，Firefox/浏览器标签、下载和焦点会长期停留在旧快照，用户只能重载整个工作台。应给事件流加心跳截止时间和主动重连，并在失联期间用有界快照轮询保留可用状态。

`BROWSER-UPLOAD-CANCEL-HIDDEN`：网页上传对话框在取消时先把当前请求 ID 写入本地 `hidden`，再异步调用取消接口并吞掉失败；如果 Windows 宿主、SSH 或浏览器控制通道在取消瞬间中断，后端 `UploadManager` 仍会保留请求和临时文件，但当前工作台不会再显示这个请求，也没有重试或恢复入口，直到下一次同一标签发起上传才触发 `cancelTab`。证据在 `ui/src/browser-uploads.jsx:21-25`、`internal/cage/browser-uploads.mjs:141-146`。取消应保留可见的待清理状态，或在取消回执失败时重新显示并提供重试，避免长时间研究会话留下看不见的上传占用。

`CANDIDATE-UX-06`：设备配对已经落盘但回执丢失时，JoinDialog 可能显示失败，单次配对码也无法重试。`internal/workbench/device_links.go:460-476` 先保存 joined-computer 再回包，`ui/src/devices-dialogs.jsx:210-217,236` 只有收到成功状态才进入 joined。需要用设备列表重读结果或提供幂等配对回执。

`CANDIDATE-UX-07`：慢速创建浏览器标签的响应可能在用户已经选择其他标签后重新激活新标签。`ui/src/main.jsx:639-653` 只检查 `desktopFocusRevision`，普通 `select()` 不增加该代次。需要把普通导航代次纳入响应归属。

`CANDIDATE-UX-08`：慢速浏览器设置或内部页面响应可能重新夺回当前焦点。`ui/src/main.jsx:667-686` 采用同一类代次检查，普通标签选择期间仍需验证。

`CANDIDATE-UX-09`：慢速终端创建响应可能把焦点从用户当前标签抢回新终端。`ui/src/main.jsx:748-787` 只绑定桌面焦点代次，普通 `select()` 的导航意图没有进入请求归属。

`CANDIDATE-UX-10`：关闭 A 标签的慢速删除响应可能在用户切到 B 后执行旧的 fallback `select(next.id)`。`ui/src/main.jsx:1183-1249` 捕获渲染时的 active，只检查桌面交接代次。需要延迟 DELETE 与标签切换对照，确认关闭结果不会覆盖新的用户选择。

`CANDIDATE-UX-11`：项目打开已经完成，但打开后的刷新请求失败时，项目选择器可能把整次打开显示成失败。`ui/src/project-dialog.jsx:149-165` 等待 `onOpened`，`ui/src/main.jsx:2018-2024` 在回调中执行刷新读取。需要把打开回执和后续刷新状态分开，并在重试前核对当前 workspace。

`CANDIDATE-UX-12`：设备连接已经注册但连接回执丢失时，设备行会显示失败且不会导航。`internal/workbench/device_links.go:731-778` 先建立 live link 再回包，`ui/src/devices-open.mjs:7-13` 与 `ui/src/devices-page.jsx:97-102` 依赖回包更新界面。需要在失败后重读设备和连接状态，再决定是否重试。

`CANDIDATE-UX-13`：浏览器扩展安装已经提交但回执丢失时，预览仍指向已失效的 pending session，重试会显示过期。`internal/cage/browser-extensions.mjs:96-113` 与 `ui/src/browser-extensions.jsx:88-132` 需要在不确定结果后重读已安装扩展，再决定是否重试。

`WIN-VOICE-01`：Windows WebView2 当前无条件拒绝 microphone/getUserMedia 权限，Science/web front 还通过 `Permissions-Policy: microphone=()` 禁止页面请求；Cage 音频链只有客机输出，没有主机麦克风输入。证据在 `desktop/windows/MainWindow.cs:253-260`、`internal/workbench/science_front.go:541`、`internal/workbench/audio.go:46-47,84-85`、`windows_audio.go:36-64`、`internal/cage/desktop-session.sh:1-18` 和 `internal/cage/guest-audio.sh:1-2,15-20`。这会直接阻断 Windows 用户早晨用 ChatGPT/Codex 语音提问，需单独定性为产品功能缺失和目标机验收项。

发布文档也有一项状态候选：`internal/appupdate/policy/design.md:56` 仍描述旧的 v0.1.15 资产命名，而当前 catalog 已接受新的 signed DMG/setup 命名规则。该内容应标为历史说明，不能作为当前发布行为证据。

`CANDIDATE-UX-16`：设备重开先关闭旧 link，再尝试重新打开。重开失败会把原本可用的连接降级为断开。`internal/workbench/device_links.go:731-740`。需要先保留旧连接，只有新连接提交成功后再替换。

`CANDIDATE-UX-17`：设备忘记操作先关闭活动连接，再持久化 joined-computers。持久化失败时界面报错但连接已关闭。`internal/workbench/device_links.go:781-800`。需要把关闭动作和持久化结果拆开，失败时保留可恢复状态。

设备成功打开后更新 `LastOpen` 时还忽略了写盘错误（`internal/workbench/device_links.go:761-767`），可并入设备元数据回执核对。

`CANDIDATE-UX-14`：网页附件提交后，旧上传目录会保留到 tab 替换或销毁。同一文档连续提交会累积 retained 目录，当前没有按文档、字节或 TTL 的清理上限。证据在 `internal/cage/browser-uploads.mjs:23-25,49-55,127-159` 与 `internal/cage/browser-agent.mjs:433-436`。这属于隐私保留策略候选，需要明确生命周期和上限。

`CANDIDATE-UX-15`：桌面下载成功后会继续保留 guest staging source，记录 manifest 可裁剪但没有同等的 source TTL。证据在 `internal/cage/desktop-downloads.py:48-58,150-168`。需要定义敏感文件源的保留和销毁责任，避免把可重用性默认变成长期残留。

`CANDIDATE-UX-18`：浏览器设备诊断会收集 UA、Client Hints、屏幕/DPI、Canvas checksum、WebGL vendor/renderer/version、WebGPU 能力和最多八个 audiooutput 标签。它们本身不是账号数据，但组合后会形成可区分 Windows 虚拟化图形/音频环境的指纹信号；当前只看到通过本地诊断请求和报告返回，尚未形成外部传输证明。证据在 `internal/cage/device-observation.mjs:5-85`、`internal/cage/browser-audit.mjs:1-37`、`internal/workbench/device_check.go:381-399`。需要明确最小收集、用户同意、报告/诊断包脱敏策略，并在真实 Windows 外站观察器中核对这些信号是否暴露给网页。

`CANDIDATE-UX-19`：浏览器保险箱的 pending 登录候选是全局集合，status 没有按 tab 过滤，candidate 动作也没有校验候选所属 tab；宿主保存路径还直接接受返回的 candidate。Tab A 登录产生的 origin、用户名甚至密码候选可能在切到 Tab B 后被工作台看到、取回，或被保存到当前错误网站的记录中。证据在 `internal/cage/browser-vault.mjs:169-197`、`internal/workbench/vault_http.go:193-215`。需要两个不同账户/站点 tab 的跨标签负对照，并覆盖活动标签切换、锁定和浏览器崩溃恢复。

`CANDIDATE-UX-20`：隐藏浏览器剪贴板 source 的 CDP session 失效后，缓存的 `sourceReady`/`clipboardSource` 没有重建路径；后续状态仍可能显示 available，Windows 宿主剪贴板变化会静默停止同步，直到重启整个浏览器。证据在 `internal/cage/browser-clipboard.mjs:102-118,160-177,209-212`。需要销毁并重建隐藏 target、CDP 重连和多 tab 切换验收，确认自动重建、首个事件不丢失以及失效时正确降级。

`S-59`：原生 Agent 请求在窗口认领后进入 `running`，没有崩溃/超时结果；窗口中途退出时，外部 Agent 长期只看到 running，约 30 分钟后项目静默删除并变成 410，无法判断副作用是否已执行，重试可能重复执行。证据在 `internal/workbench/agent_native.go:73-84`。需要 running lease、未知结果状态和窗口崩溃后的重读/重试策略。

`S-60`：关闭 Herdr 开关只保存 `enabled=false`，不停止已运行的 herdr-core 或 takeover 终端，也没有确认提示；后台程序继续运行，但界面按 disabled 折叠，用户看不到存活状态。证据在 `internal/workbench/herdr.go:259-278`、`ui/src/herdr-panel.jsx:126-158`。需要明确“关闭服务”和“仅不再接管新终端”的语义，并在 Windows/客机进程与终端列表中核对实际结果。

`M-05`：移动端从已清除历史中拆分会话的接口没有执行 mobile account/epoch 校验；旧 paired phone 在账户锁定或 epoch 变化后仍可能持有旧会话 ID，继续写入拆分后的 mobile records。证据在 `internal/workbench/session_earlier.go:149-172,214-258`。需要锁定、撤销设备和 epoch 变化后的旧请求负对照。

`M-06`：移动端上传 abort 只按 upload ID 删除临时文件并返回 204，没有与 start/chunk/finish 相同的 `mobileAllowed` 校验；锁定后持有旧 ID 的手机仍可能改变主机上传状态并丢弃附件。证据在 `internal/workbench/mobile_uploads.go:181,270,317,366-381`。需要账户锁、设备撤销、epoch 更新和并发 finish/abort 的状态核对。

`M-07`：已通过移动端账户与 epoch 准入的请求在账户随后锁定时，部分读写处理函数没有检查被取消的 request context 或重新调用 `mobileAllowed`。`mobileTerminalResize` 仍可改变终端尺寸，`mobileTerminalOutput` 在首个 `outputAfter` 前仍可能回传一帧，`mobileFileList` 和 `mobileFileRead` 仍可列目录或读取文件。证据在 `internal/workbench/mobile_terminals.go:147-181,237-263`、`internal/workbench/mobile_files.go:180-190,299-354`、准入和取消在 `internal/workbench/server.go:759-773`、`internal/workbench/account_device.go:129-151`。验收是持有请求后锁定账户，所有在途移动端请求都应在取消点停止并返回锁定或取消状态。

`CANDIDATE-UX-21`：Codex 面板始终把环境默认 `~/.codex` 登录作为 `detected`，同时展示 roster 中的账号；同一个 GPT 身份如果既存在默认登录又被加入单账号 roster，用户会看到两个看似相同的账号和两套额度状态，新终端实际只使用 roster 账号。证据在 `internal/workbench/codex_accounts_http.go:185-215`、`ui/src/codex-accounts.jsx:67-85,157-158,242-246`。需要单一 GPT 账号同时出现在默认目录和 roster 的目标对照，明确合并、隐藏重复或标注实际新终端使用的身份，避免误以为账号被复制或额度不一致。

`CODEX-QUOTA-STALE`：Codex 账号退出、换号或额度查询返回 `identity_changed` 时，只更新状态为 `signed_out`/`changed`，没有清除旧的 quota、plan、email 和相关展示缓存。单一 GPT 账号换号后，面板仍可能显示前一个身份的额度和套餐，用户会误判当前账号是否耗尽，调度也可能继续依据旧额度。证据在 `internal/workbench/codex_accounts.go:207-215`、`internal/workbench/codex_accounts_http.go:678-696`。应在身份变化时原子清除旧身份的额度/套餐并让 UI 明确显示未知，随后重新读取当前账号。

`CODEX-OWNER-STALE`：Codex 会话行点击逻辑先按 `cli_session_id` 找到本地未关闭标签并直接返回 `focus`，之后才检查服务端给出的 `phone`/`external` owner。外部进程或手机接管同一 thread 后，旧本地标签仍会被聚焦，绕过只读提示；用户从侧栏继续发送或停止时会落到旧连接，无法判断当前写入者。证据在 `ui/src/session-provider.mjs:68-75`。应先按 owner 判定，再确认本地 terminal 的 lease/connection 与当前 owner 一致后才允许 focus。

`CODEX-GHOST-TAB`：会话排序把“关闭标签且当前 sessions 列表不含该 ID”的标签保留下来，随后把它作为没有 `historySession` 的终端行重新拼入侧栏。会话归档、永久删除或一次成功的列表刷新之后，旧 Codex 行会继续出现并可被点击，显示已经不存在的上下文。证据在 `ui/src/session-order.mjs:3-20`。应区分一次成功的空列表与列表读取失败；带 `cli_session_id` 的关闭标签在服务端确认删除/归档后应清理或明确标记，而不是用 ID 缺失作为保留条件。

`CANDIDATE-UX-22`：Windows 桌面文件轮询把请求 ID 加入 `handled` 的时机早于本机桥接动作成功。上传/打开请求在 `native(...)` 因窗口切换、连接短暂中断或桌面桥失败时，后续轮询仍会看到同一请求但直接跳过；打开请求甚至可能已经被 claim 成 busy，用户只能重启工作台或重新触发请求才能恢复。证据在 `ui/src/browser-downloads.jsx:102-155`，以及请求状态在 `internal/cage/desktop-files.py:61-72,87-112`。应只在成功完成或明确取消并得到回执后标记 handled，失败时保留可重试状态并让下一次可见轮询重新处理。

`CODEX-REMOVE-SELECTION`：移除 Codex 账号时只删除 `Accounts` 项，没有清理调度设置里的 `SelectedAccountID`。唯一账号或当前手动选中账号被移除后，下一次新建 Codex 会进入 manual scheduling 的“暂无可分配账号”错误，不会回退到环境默认 `~/.codex` 登录；界面却明确承诺最后一个账号移除后沿用默认登录。证据在 `internal/workbench/codex_accounts_http.go:548-568`、`internal/workbench/codex_accounts.go:370-373,407-417` 和 `ui/src/codex-accounts.jsx:188-193`。应在移除时原子重置无效的 selected ID/手动模式，或让空 roster 明确回退默认登录，不能留下一个已不存在的选择。

`CANDIDATE-UX-23`：终端 WebSocket 断开或正在重连时，`send()` 会明确抛出“终端已断开”，但普通 `terminal.onData` 路径用 `void enqueue(...).catch(() => {})` 吞掉拒绝；断线期间输入的命令、代码和回车既不缓存，也没有“未送达”提示。用户看到重连提示后继续工作，会误以为内容已经执行，恢复后只能手动重做。证据在 `ui/src/views.jsx:751-758`。应在断线窗口显式阻止并提示每次输入，或提供有界、带终端代次的待发送队列，不能静默丢输入。

`WIN-EDITOR-PORT-STALE`：Windows 编辑器重启会无条件读取项目 profile 中残留的 `port` 文件，并把这个端口传给 `code.exe serve-web`；编辑器崩溃或强制关闭后旧端口被其他进程占用时，没有清除、探测或回退到动态端口的路径，导致“恢复编辑器”持续失败，直到手工替换状态文件。证据在 `scripts/guest-os/guest-clipboard-windows/WindowsEditorServer.cs:53-71`。应验证端口归属并在占用/过期时回退到 `--port 0`，启动成功后再原子更新缓存。

`WIN-FILE-OPEN-EXPIRY`：Windows 原生文件打开请求未认领时只保留 60 秒；工作台窗口隐藏时会暂停桌面文件轮询。用户在浏览器、Codex 或编辑器之间切换超过一分钟后再回到 Cage，待打开的项目文件请求已经被客机静默丢弃，没有可恢复提示。证据在 `scripts/guest-os/guest-clipboard-windows/WindowsDesktopFiles.cs:153-161,188-195`、`ui/src/browser-downloads.jsx:75-105`。应让请求 TTL 与工作台可见性协调，或在恢复轮询时返回明确的过期状态和重试入口。

`NET-WIN-RECONNECT-01`：Windows packet relay 每次重连都会创建同名 Wintun adapter 并重新执行 IP、默认路由和 DNS 配置，但 `Wintun.Dispose` 只结束 session、关闭 adapter，没有删除旧 adapter 或清理旧地址/路由。relay 断线后的重连循环可能因同名适配器或已存在地址配置失败，gate 保持 closed，全天切换网络后只能重启客机恢复。证据在 `scripts/guest-os/guest-clipboard-windows/NetworkRuntime.cs:179-218,270`、`internal/workbench/windows_network.go:135-157`。应让重连路径幂等清理并重建 adapter/address/route，或复用确认归属的现有 adapter 后再开放 gate。

`CANDIDATE-UX-24`：收藏链接的点击动作把 URL 交给主界面的 `openBrowserPage`，该函数无条件调用 `/browser/new` 创建新标签；反复查阅收藏会不断增加标签，无法直接在当前标签导航，和浏览器常规高效工作流不一致。证据在 `ui/src/browser-favorites.jsx:308-318`、`ui/src/main.jsx:663-664,2131-2133`。应提供当前标签打开与新标签打开的明确入口，或至少让主操作复用当前标签。

`CANDIDATE-UX-25`：地址栏草稿只要同一 tab 收到 URL 更新就会被 `useEffect` 直接替换；用户正在输入长搜索词或代码研究 URL 时，重定向/导航事件会覆盖尚未提交的文本，且没有恢复草稿的提示。证据在 `ui/src/pane-headers.jsx:101-107`。应区分用户编辑中的 dirty 状态与服务端导航回执，不能用每次 URL 变化覆盖输入框。

`WIN-OUTPUT-LINK-01`：终端输出中的普通 HTTP(S) 链接经确认后调用 `window.open(..., "_blank")`，但 Windows WebView2 宿主无条件把 `NewWindowRequested` 标记为已处理且不创建 Cage 浏览器标签或外部导航。Windows 用户点击 Codex/终端输出里的文档、研究和代码链接后没有页面、错误或重试入口，表现为链接失效。证据在 `ui/src/views.jsx:409-419,441-458`、`desktop/windows/MainWindow.cs:253-260`。应把确认后的链接导入 Cage 浏览器标签，或明确提供受控的外部打开路径，并对失败显示状态。

`WIN-BROWSER-INPUT-02`：Windows 浏览器服务的 `input-reset` 直接清空 `heldKeys`，没有向对应页面发送尚未释放的 `keyUp`。`BrowserRpc` 在指针输入完成后，以及浏览器粘贴、复制、剪切和文本编辑完成后都会调用这个 reset。用户按住 Ctrl、Shift 或 Alt 后执行一次点按、拖动或粘贴，浏览器已经收到 `keyDown` 却收不到对应 `keyUp`，后续输入会一直带着错误修饰键，直到输入连接或浏览器重建。证据在 `scripts/guest-os/windows-browser.mjs:1293-1313,1344`、`scripts/guest-os/guest-clipboard-windows/BrowserRpc.cs:278-296`。reset 应先按保存的目标和 session 串行补发 keyUp，再清理状态，或把指针状态清理与键盘状态清理分开。复现是 Windows 客机浏览器中按住修饰键跨一次指针或粘贴操作后输入普通字符。

`WIN-CLI-CREDENTIAL-PLAINTEXT-01`：Windows CLI 的非默认账户启动会把 DPAPI 凭据解密到 `config/.credentials.json`，只在正常 `AccountLease.Dispose` 时重新加密并删除明文。桥进程崩溃、强制终止、断电或宿主停止时没有启动清理，下一次启动还会继续复用已有明文文件，访问令牌可能长期留在客机磁盘。证据在 `scripts/guest-os/guest-clipboard-windows/WindowsCliRpc.cs:342-356`。验收应覆盖进程 Kill、客机停止、宿主断电恢复和重新启动，确认明文不会残留且能安全恢复加密凭据。

`WIN-LOCK-INPUT-RESET-01`：Windows 客机收到锁屏/会话切换事件时，`ClipboardAgent` 只递增 `sessionEpoch` 并刷新剪贴板，没有通知 `BrowserWindowCapture` 或 `NativeInputCoordinator` 关闭输入 lease。连接保持期间按住 Ctrl 或鼠标按钮再锁屏，解锁后旧物理键/按钮状态仍可能保持，直到 viewer 断开或显式释放。证据在 `scripts/guest-os/guest-clipboard-windows/ClipboardAgent.cs:48-59`、`BrowserRpc.cs:90-134`、`NativeGuestInput.cs:60-77`、`BrowserWindowCapture.cs:29-43`。验收应覆盖 Win+L、快速用户切换、睡眠唤醒和连接保持，锁屏时必须撤销并释放所有输入状态。

`WIN-SETTINGS-PARTIAL-APPLY-01`：Windows 时区和语言设置先发布新的 `guest-config.json`，再由 PowerShell 分步修改系统时区、用户区域和系统区域。取消 token 会直接 Kill PowerShell，脚本的回滚 catch 没有机会执行，已完成的前几步可能留在系统中，而 catch 只恢复配置文件，造成配置与 Windows 实际区域设置分裂。证据在 `scripts/guest-os/guest-clipboard-windows/WindowsSystemSettings.cs:22-44`。验收应覆盖锁屏、睡眠、桥重启、网络中断和进程终止，确保设置事务可回滚或明确处于待恢复状态。

`WIN-BROWSER-LANGUAGE-STALE-01`：运行时配置变更把 `BrowserLanguage` 计入 `changed`，但只有时区或系统 locale 变化时才调用 Windows `network-settings`。用户只修改浏览器语言时，主机 `config.json` 已保存并触发重启，Windows 客机的 `guest-config.json` 没有同步，`BrowserRpc.ReadConfiguration` 继续读取旧语言或缺省值。之后 `navigator.language` 与主机设置分裂，安全检查可能反复关闭 gate，浏览器也可能静默使用错误语言。证据在 `internal/workbench/runtime.go:920-928`、`scripts/guest-os/complete-windows-guest.ps1:277`、`scripts/guest-os/guest-clipboard-windows/WindowsSystemSettings.cs:26-32`、`BrowserRpc.cs:413-415`。验收应覆盖只改浏览器语言、重启、登录和安全检查恢复。

`WIN-REMOTE-LOCALE-PENDING-REBOOT-01`：远程 Windows 的系统语言应用调用 `Set-WinSystemLocale` 后没有安排远端客机重启，停止路径只撤销 broker grant。Windows 安全探针同时要求 active process/system locale 与新配置一致，注册表里待重启的 locale 不足以通过检查，用户改语言后重连和重检可能一直无法打开 gate，除非手工重启远程客机。证据在 `internal/workbench/windows_guest.go:418-431`、`scripts/guest-os/guest-clipboard-windows/WindowsSystemSettings.cs:33`、`scripts/guest-os/guest-clipboard-windows/remote-safety.ps1:58-75`、`internal/workbench/windows_safety.go:126-128`。验收应覆盖远程 Windows 改语言、断开、重连和安全重检，并明确自动重启或待重启状态。

`UX-REMOTE-WINDOWS-REGION-UNSUPPORTED-01`：区域设置页对远程 Windows 客机仍显示通用的时区和系统语言控件，但远程 Windows profile 明确禁止 `network-settings` 操作。用户保存后会得到失败提示，或者配置写入而客机实际区域没有变化，随后安全 gate 持续无法通过。证据在 `ui/src/settings.jsx:460-611`、`internal/workbench/runtime.go:920-928`、`internal/workbench/windows_safety.go:155-169`、`internal/guestos/windows_profile.go:124-133`。验收应让远程 Windows 入口明确显示不可用边界，或提供真实的远程区域设置路径。

`UX-REMOTE-WINDOWS-TAILNET-UNSUPPORTED-01`：远程 Windows 浏览器对所有 `/tailnet` 操作直接返回“功能尚未接通”，但工作台仍暴露通用 Tailscale API 和入口，指南也没有标明远程 Windows 限制。用户会看到可操作的 Tailscale 面板，点击后只得到通用失败，无法判断是网络问题还是平台不支持。证据在 `scripts/guest-os/windows-remote-browser.mjs:41-46`、`internal/workbench/native_routes.go:21-26,33-36`、`docs/guide/tailscale.md:17`。验收应在远程 Windows 工作流中隐藏入口或明确显示平台能力边界。

`UX-NATIVE-CACHE-MAINTENANCE-UNSUPPORTED-01`：设置页对 macOS 和 Windows 客机显示缓存盘点、清理和恢复入口，但 `nativeWorkbenchRoute` 白名单没有这些路径，原生客机会稳定收到“此功能尚未接入”错误。后端和 guest 侧已有 cache maintenance 实现，UI 能操作却永远失败。证据在 `internal/workbench/native_routes.go`、`ui/src/settings.jsx`、`internal/workbench/cache_maintenance.go`。验收应按客机能力隐藏入口或接通完整的 inventory/clean/restore 回执。


`UX-WINDOWS-SYSTEM-LANGUAGE-MISLABEL-01`：设置页把 locale 选项命名为“系统语言”，但 Windows 客机实现只修改时区、用户区域格式和 system locale，没有修改 Windows 壳的显示语言、Preferred UI Languages 或键盘布局。用户会以为 Windows 界面和输入法也会切换，实际只改变区域格式和部分进程区域。证据在 `ui/src/settings.jsx:546-577`、`scripts/guest-os/guest-clipboard-windows/WindowsSystemSettings.cs:17-33`。验收应改成明确的“系统区域/格式”语义，或实现完整的显示语言与输入法切换。

`WIN-SETTINGS-PENDING-APPLY-01`：Windows 客机停止时修改时区或区域设置只写入主机配置，不会调用客机 `network-settings`，下次启动也没有补应用路径。安全探针会读到旧的 active timezone/locale，设置匹配失败并保持 gate 关闭，界面没有待应用提示。证据在 `internal/workbench/runtime.go:921-957`、`internal/workbench/windows_safety.go:155-169`、启动路径 `internal/workbench/windows_guest.go:359-416`。验收应覆盖客机已停止时编辑设置、下一次启动、检查失败和恢复，明确禁止编辑、保存为待应用或启动时先同步。

`UX-TIMEZONE-DISPLAY-SPLIT-01`：环境时钟按 Cage 设置的 `settings.timezone` 渲染，但会话首页、归档、Claude 额度、浏览器历史/下载和移动文件修改时间继续使用 Windows WebView 的本地时区与 locale。代理出口或客机时区与 Windows 主机不同时，跨午夜会出现互相矛盾的“今天/昨天”、文件时间和额度重置时间，长期研究和代码工作中容易误判事件顺序。证据在 `ui/src/environment-clock.jsx:4-25`、`ui/src/workbench-home.jsx:25-37,260`、`ui/src/cli-sessions.jsx:13,208-213`、`ui/src/claude-accounts.jsx:55-57,165-191`、`ui/src/browser-data-state.mjs:77-119`、`ui/src/mobile-cli/files.jsx:29,101`。这属于整体时间语义设计缺口，验收应统一显示时区或在每个时间点明确标注来源。

`FIREFOX-BROWSER-LANGUAGE-SPLIT-01`：设置页把 `BrowserLanguage` 作为独立网页首选语言，但 Debian Firefox systemd 服务显式清除 `CAGE_LANGUAGE`，启动脚本没有设置 `intl.accept_languages` 或 `intl.locale.requested`。Chromium 会按配置注入语言，Firefox 的 Accept-Language、`navigator.language` 和 UI locale 继续跟系统 locale 走，用户单独设置网页语言时两个浏览器的行为不一致。证据在 `internal/cage/firefox.go:44,138-166`、`internal/cage/firefox-session.sh`。验收应覆盖系统语言与网页首选语言交叉组合，并统一两个浏览器的语言语义或明确区分。

`WORKBENCH-HOME-TIME-01`：后端 Claude/Codex 会话的 `updated_at` 使用 Unix 秒数，桌面首页直接调用 `Date.parse`，数值会变成无效日期并省略“最近”时间；归档页用 `new Date` 把秒数当毫秒，显示到 1970 年。移动端已经单独做秒转毫秒归一化，桌面路径缺少同样处理。证据在 `internal/workbench/cli_channel.py:359`、`internal/workbench/codex_sessions.py:1079-1084`、`ui/src/workbench-home.jsx:25-37,260`、`ui/src/cli-sessions.jsx:13,208-213`、`ui/src/mobile-cli/main.jsx:47-52`。验收应覆盖首页、归档、跨时区和新旧会话时间显示。

`ACCOUNT-MUTATION-AFTER-LOCK-01`：账号配置 mutation 在 HTTP 入口经过一次账户/epoch 准入后，多个路径直接等待 `s.op.Lock()` 并保存状态，没有在等待期间或保存前重新检查 request context、account epoch 或锁定状态。账户在排队期间锁定时，Agent/Claude/Codex 的调度、账号资料和 API key roster 仍可能提交，`addAgentAPIKeyAccount` 还可能先写入客机凭据，再在锁后保存本机 roster。证据在 `internal/workbench/agent_accounts.go:721-740,840-950,1170-1230,1450`、`internal/workbench/claude_accounts_http.go:83-170`、`internal/workbench/codex_accounts_http.go:90-123`。验收应在操作等待锁期间锁定账户，确认配置、roster 和客机凭据都停止或完整回滚。

`ACCOUNT-DEFAULT-CACHE-EPOCH-01`：Agent、Codex 和 Claude 的默认登录探针缓存按 agent 和 20 秒 TTL 复用，却没有绑定账户 unlock epoch。账户锁定、重新解锁或切换默认身份后，普通面板读取可能继续显示旧 subject、email、套餐和额度，通用 Agent 列表也会把旧身份继续标成 detected。证据在 `internal/workbench/agent_accounts.go:375-393`、`internal/workbench/codex_accounts.go:220-250`、`internal/workbench/claude_accounts.go:62-89`、账户 epoch 取消在 `internal/workbench/account_store.go:220-232`。验收应覆盖锁定、重新解锁、切换默认登录和 20 秒内打开账号面板，确认缓存按 epoch 失效。

`ACCOUNT-LOCK-ACTIVE-JOB-01`：账户锁定只取消账户 epoch 和清除密钥，没有取消 job manager 中已经运行的代理刷新、节点选择、订阅或其他账户相关长作业。代理 mutation 通过后台作业使用独立的 operation context，锁定后仍可能继续改写 managed proxy、订阅和 gate 状态，甚至在用户认为账户已锁定时重新打开外网。证据在 `internal/workbench/account_device.go:129-151`、`internal/workbench/account.go:159-160`、`internal/workbench/proxy.go:141-155,191`、`internal/workbench/jobs.go:121-147`、`internal/workbench/jobs_service.go:68-74`。验收应在代理作业各阶段锁定账户，确认作业取消、回滚或保持 gate closed，并且不会继续写入账户关联状态。

`ACCOUNT-LOCK-TAILNET-ACCESS-01`：账户锁定只取消本地账户 epoch、清除密钥和浏览器 vault，不会停止已启用的 `cage-tailnet` 子进程、tsnet SSH listener、HTTP proxy 或已有 Tailnet 连接。工作台 API 会返回锁定状态，但直接的 Tailnet 对端仍可能通过已建立的 100.x 访问 SSH 或代理，锁定语义与远程可达性分裂。证据在 `internal/workbench/account_device.go:129-151`、`internal/workbench/account.go:159-160`、Tailscale 运行路径和 `server.go` 的账户门禁。验收应明确锁定是否撤销 Tailnet peer、listener、proxy 和已有连接，并在锁定后逐项做远端连接负对照。

`TAILNET-LOGOUT-PERSIST-FAIL-01`：Tailscale logout 先完成远端 Logout 并设置 `Enabled=false`，随后保存设置；保存失败时直接返回，没有停止子进程、清理 SSH 配置或撤销 listener。内存中的连接仍可能继续运行，下一次浏览器重启还可能按旧设置自动启动。证据在 `tools/tailnet/main.go:284-300`。验收应注入持久化失败，确认 logout 仍然 fail-closed 地停止传输和清理本地访问配置。

`TAILNET-KEY-REUSE-CROSS-ACCOUNT-01`：Tailscale logout 保留本地 SSH key 配置，重新连接另一 Tailscale 账号后，旧账号曾授权的外部 SSH key 仍可访问同一环境。这个便利行为没有清晰的账号切换提示，形成跨账号权限保留。证据在 `tools/tailnet/main.go:284-300`、`docs/guide/tailscale.md`。验收应覆盖退出账号、连接另一账号和旧 key 的访问，明确清理、重新确认或显著提示语义。

`TAILNET-AUTOSTART-ERROR-SILENT-01`：Tailscale 节点启动和自动恢复失败时，启动错误可能被上层吞掉，持久设置仍显示 `Enabled=true`，UI 只显示 Stopped 或旧状态，没有明确重试和恢复入口。用户以为 Tailnet 已启用，远程入口实际不可用。证据在 `tools/tailnet/main.go` 的启动/自动恢复路径和工作台 Tailscale 状态映射。验收应注入启动失败、重启和浏览器重新打开，确保错误落盘并提供恢复动作。

`TAILNET-CONNECT-ROLLBACK-01`：Tailscale connect/login 在 `start`、保存 Enabled 意图后，后续 `Status` 或交互登录失败时直接返回，没有停止已经启动的 tsnet、撤销 listener 或回滚 Enabled。进程、配置和 UI 状态可能分裂，重试又会复用半初始化节点。证据在 `tools/tailnet/main.go:260-300`。验收应覆盖登录失败、控制面超时和回调丢失，确认连接资源和持久意图一致。

`TAILNET-DISCONNECT-ROLLBACK-01`：Tailscale disconnect/logout 保存 `Enabled=false` 失败时直接返回，已有 tsnet、SSH listener、forward 和连接不会停止，旧配置也继续保留。用户以为退出或断开失败只是提示，实际远程访问仍然存活。证据在 `tools/tailnet/main.go:300-330`。验收应注入 settings 写入失败，确认 fail-closed 地停止本地传输和远程入口。

`TAILNET-KEY-PERSIST-ROLLBACK-01`：add-key/remove-key 先修改内存中的 key 列表，持久化失败时不恢复内存状态。当前进程可能继续接受已移除的 key，或显示已添加但重启后消失。证据在 `tools/tailnet/main.go:330-370`。验收应注入 key 保存失败、重启和已有连接，确保内存、磁盘和授权判断保持一致。

`ORCA-RESET-IDENTITY-FAKE-SUCCESS-01`：Orca 身份重置调用 guest runtime 的 `serve reset-identity` 时忽略非零返回和异常，始终返回 `ok:true`，Go 层随即清空本地配对 ID 并回 200。服务端身份未重置而本机显示成功，后续配对、恢复和锁定行为会进入不一致状态。证据在 `internal/cage/agent-runtime.py:7801-7819`、`internal/workbench/orca.go:1179-1194`。验收应注入 reset 失败和服务不可用，确保本机状态与客机实际身份一致。

`ORCA-RESET-STALE-HOST-ENV-01`：Orca 打开环境只按 endpoint 查找已有 host environment，没有校验 server identity 或 device ID。身份重置只清 config ID，旧的 Orca Desktop 环境和凭据仍可按相同 loopback endpoint 被复用，用户看到“重置后重新打开”却继续进入旧身份。证据在 `internal/workbench/orca.go:973-996`。验收应覆盖身份重置、同 endpoint 重建和旧配对凭据，确保 reset 后必须重新建立身份。

`ORCA-STOP-RUNINTENT-LOSS-01`：Orca stop/uninstall 先清除持久 RunIntent，再执行客机停止。停止失败、端口错误或回执丢失时服务可能仍在运行，但重启和锁定恢复不会再恢复它。证据在 `internal/workbench/orca.go:890-908`。验收应覆盖 stop 失败、回执丢失、重启和锁定，保持运行意图直到停止结果明确。

`T3-RUNINTENT-ERROR-STATE-01`：T3 Code guest stop 成功后，清除 RunIntent 写盘失败仍返回错误，服务已经停止但磁盘仍保留运行意图，下次恢复会误启动。Magpie 配置转换也存在先停服务、保存失败后旧 RunWorkspace 留在盘上的同类状态分裂。证据在 `internal/workbench/t3code.go:683-702` 及 Magpie 配置转换路径。验收应覆盖停机成功、持久化失败和下次恢复，确保运行状态与持久意图一致。

`T3-EXTERNAL-URL-QUERY-01`：T3 external/direct URL 校验对带 query 的 URL 使用完整字符串补斜杠，`https://host/app?token=x` 会变成 `https://host/app?token=x/`，把路径分隔符写入 query，改变 token 或路径语义。证据在 `internal/workbench/t3code.go:72-90`。验收应覆盖带 query、fragment、端口和尾斜杠的受控外部 URL。

`CLAUDE-DESKTOP-UNINSTALL-MISSING-01`：Claude Desktop 只有 install、update、start、stop 路径，没有卸载 endpoint 或 RemoveScript。用户无法从 Cage 完整移除已安装组件，升级失败或账号切换后会留下旧应用和旧状态。证据在 `internal/workbench/claude_desktop.go:77-80`。验收应覆盖安装、更新失败、停止、卸载和重新安装的完整生命周期。

`CLAUDE-DESKTOP-JOB-REPLACED-STALE`：Claude Desktop 的完成 effect 只处理 `status.job.id === jobID`。如果提交的 job A 尚未进入状态流就被后续 job B 替换，effect 会持续忽略 B，`jobID` 永不清空，工具栏和桌面操作永久保持 busy。ChatGPT/Firefox 已有 job replacement 处理，Claude Desktop 路径缺失。证据在 `ui/src/claude-desktop.jsx:219-228`。验收应覆盖 job 被替换、状态延迟和失败回执，确保旧 job 结束后解除 busy 或显示可恢复错误。

`SCIENCE-HOST-STATE-REMOTE-LEAK`：`GET /api/claude-science/host-render` 没有 `scienceWindowOnly` 门禁，普通认证请求包括远程配对端、手机和浏览器都能读取 `front.snapshot()`，其中包含登录状态、SignIn tab、错误、AuditHit、Violations 和 transport 信息。若这些状态只属于本机 Science 窗口，这会泄露本机登录/审计状态。证据在 Claude Science host-render handler 和 `scienceHostAvailability` snapshot 路径。验收应覆盖远程、手机、本机窗口和账户锁，确认只返回必要的裁剪状态。

`APP-UPDATE-CHAIN-PERSIST-SPLIT-01`：应用更新把 `attempts.json` 和 `chain.json` 分开保存，没有跨文件事务。一个写成功、另一个失败时，磁盘中的更新阶段与真实环境状态分裂，恢复逻辑只标记 Attention 或 retire，不一定恢复被停止的环境；失败后还可能永久阻止同版本自动重试。证据在 `internal/workbench/app_update.go:699-707,729-735,930-981`。验收应覆盖停止后写盘失败、进程重启和同版本重试，确保更新阶段、环境运行状态和恢复意图一致。

`MACOS-COMPONENT-MIGRATE-POSTCOMMIT-01`：macOS 维护脚本在发布新 manifest 后删除唯一备份，再执行 Claude Desktop migrate。迁移在权限、应用版本、签名或 rename 阶段失败时，旧应用无法回滚，维护流程可能留下无法启动的 Claude Desktop。证据在 `scripts/guest-os/maintain-macos-workbench.sh:185-194`、`scripts/guest-os/claude-desktop-macos.sh:117-142`。验收应把 migrate 成功作为提交点，失败时保留旧应用和备份。

`MIGRATE-STATE-RENAME-MARKER-01`：VM 迁移成功改名后，状态文件 rename 失败只记录告警，整个迁移仍写入全局 migrated marker。下一次启动跳过迁移，物理 VM 已是新名而 markers、file mounts 和终端元数据仍指向旧名，项目共享和状态恢复会失效。证据在 `internal/cli/app.go:131-145`。验收应把状态 rename 失败视为迁移失败，禁止写完成 marker 并支持重试或补偿。

`APP-UPDATE-INSTALL-VERIFY-ROLLBACK-01`：macOS 应用安装脚本复制新 App 后，codesign、stapler 或 spctl 验证失败只返回错误，不删除坏的新 App，也不恢复旧备份。下一次运行因目标已存在而直接退出，用户留下不可用或未公证应用且无法自动重试。证据在 `scripts/release/install-app.sh:45-63`。验收应注入每个 post-copy 验证失败，确认旧版本恢复、错误可见且下一次安装可重试。

`ORCA-AUTO-TUNNEL-PORT-STALE-01`：Orca 自动隧道端口一旦分配就持久化，后续即使其他进程占用该端口，自动模式也不会重新选择端口，启动直接返回地址已占用。证据在 `internal/workbench/orca.go:242-253`。验收应覆盖进程占用旧端口、重启、force repair 和端口释放，自动模式应重新选择可用端口并更新状态。

`ORCA-FORCE-REPAIR-DUPLICATE-01`：Orca force repair 忽略 `RemoveEnvironment` 错误后继续添加新环境，旧环境条目可能仍然存在，响应却报告成功，后续打开和配对会看到重复或陈旧的 host environment。证据在 `internal/workbench/orca.go:991-996`。验收应注入删除失败，确认修复失败可见且不会新增重复环境。

`ORCA-PAIR-PERSIST-FAIL-01`：Orca 配对成功后保存 `PairedEnvID` 的错误被忽略。客户端已经新增环境，但本机配置仍可能没有配对 ID，下一次打开会重复查找、重复配对或误报未配对。证据在 `internal/workbench/orca.go:982-1030`。验收应注入配置写入失败，确保配对回滚或明确返回未完成状态。

`ORCA-UNINSTALL-PERSIST-FAIL-01`：Orca uninstall/reset 修改 `Enabled` 和 `PairedEnvID` 后忽略保存错误，客机服务已经停止而配置仍显示启用或旧配对，下一次恢复会重新启动错误状态。证据在 `internal/workbench/orca.go:700-707,1189-1192`。验收应注入配置写入失败，确保运行状态和持久配置一致。

`CLAUDE-DESKTOP-LAUNCH-RACE-01`：Claude Desktop deep-link helper 只检查 scheme 和 systemd active，未校验 keyring-ready、app.pid 或同一 service InvocationID。服务停止/重启竞争时可能启动第二个 Claude 实例，或连接到旧的未授权会话。证据在 `internal/cage/claude-desktop-open.sh:5-9`，对照 `chatgpt-desktop-open.sh:10-53`。验收应覆盖应用关闭、重启、旧实例残留和账号锁定。

`TOOL-TAB-ORIGIN-REUSE-01`：T3 Code 和 Magpie 复用浏览器标签时只按 origin 判断，不验证配置的 base path 或具体应用身份。共享 origin 的不同外部 URL/应用可能激活错误的旧标签，用户看到工具入口切换成功却进入另一项目或另一应用。证据在 `internal/workbench/t3code.go:903-923`、`internal/workbench/magpie.go:871-874`。验收应覆盖同 origin 不同 path、不同工具和多个项目的标签复用。

`T3-UNINSTALL-MISSING-01`：T3 Code 面板提供更新/重装入口，但 backend 只支持 config、install、open、start、stop、restart，没有卸载 endpoint 或清理脚本。用户无法完整移除组件、旧端口和旧运行状态，重装前只能依赖覆盖安装。证据在 `internal/workbench/agent_access.go` 的 T3 路由和 `internal/workbench/t3code.go` 生命周期路径。验收应覆盖安装、更新失败、停止、卸载、清理和重新安装。

`TOOLS-UPDATE-RUNNING-BINARY-STALE-01`：T3 Code、Magpie 和 Orca 的更新/重装作业只替换磁盘 binary、脚本或 current symlink，没有停止或重启已经运行的 guest 进程。状态读取新版本文件，实际服务仍执行旧版本，UI 会同时显示“新版本 + Running”，兼容性修复也要等用户手动重启才生效。证据在 `internal/workbench/t3code.go`、`magpie.go`、`orca.go` 的 install/status 路径。验收应覆盖运行中更新、版本显示、进程路径和更新后的自动重启策略。

`AGENT-SCHEDULER-STALE-SELECT-01`：Agent 调度池残留无效 `SelectedAccountID` 时，`chooseAgentAccount` 把找不到的索引强制变成 0，exhaust/manual 路径会静默从池首账号开始分配。用户移除或切换账号后，新终端可能被路由到未选择的账号，造成额度、登录身份和任务归属错误。证据在 `internal/workbench/agent_scheduler.go:520-604`、`internal/workbench/agent_accounts.go:1105`。验收应覆盖删除当前账号、恢复旧配置和新建终端，遇到陈旧选择应回退到明确默认策略或显示冲突。

`CODEX-MOBILE-ACCOUNT-REMOVE-RACE-01`：移动端新建 Codex 会话先选择账号，释放账号锁后才创建并写入 mobile record，没有与桌面移除账号共用 operation lock 或再次确认账号仍存在；已有手机 turn 运行时，移除接口也不检查 `mobileCLI.codexPhoneLoad()`。并发移除或移除正在运行的 pinned turn 时，会话可能持久化已删除的 CodexAccount ID/Subject，后续首条消息或接续永久报账号已移除且没有恢复入口。证据在 `internal/workbench/codex_sessions.go:493-509,550-570,589-622`、`internal/workbench/codex_accounts_http.go:534-562`。验收应覆盖移动端创建与桌面删除账号并发、已有手机 turn 删除和恢复，确保账号移除原子完成或转入明确可恢复状态。

`CODEX-ALL-ACCOUNTS-DISABLED-01`：Codex 面板允许把 roster 中所有账号都取消参与分配，但只要 roster 仍有账号，后端仍启用调度，新终端会直接报“暂无可分配 Codex 账号”，不会回退环境默认 `~/.codex` 登录。UI 只显示启用调度数为 0，没有明确恢复或回退提示。证据在 `internal/workbench/account_scheduling.go:33`、`internal/workbench/codex_accounts.go:370`、`ui/src/codex-accounts.jsx:198-203,263-267`。验收应禁止无提示的全关闭，或明确手动恢复和默认账号回退语义。

`CODEX-CREATE-PLACEHOLDER-GHOST-01`：创建 Codex 会话先持久化 mobile placeholder，再启动 PTY 并写入 `TerminalID`、lease 和 running 状态。`createProvider` 已写入记录后，`ensureCodexSessions` 失败、PTY 绑定写失败或后续写盘失败时只移除内存 terminal，不删除或标记已有 mobile record，结束回调也无法修复空 `TerminalID`；Codex 非零退出还可能只清内存 owner 而保留 `TerminalRunning`。下一次会话列表或环境恢复会保留不可恢复的 Ghost 行，甚至复活已崩溃会话。证据在 `internal/workbench/codex_terminal.go:278-320,413-440`、`internal/workbench/terminal_session.go:119`、`internal/workbench/mobile_cli_store.go:512-548`。验收应注入会话初始化失败、PTY 绑定写失败、非零退出、重启和会话列表刷新，确保 placeholder 原子回滚或进入明确失败状态，结束态始终回写。

`AGENT-ACCOUNT-REMOVE-GUEST-SCHEDULE-STALE-01`：移除 Agent 账号后，主机 roster 立即删除并异步发布 guest schedule。guest 暂时不可达时发布失败没有重试，也不清理旧 manifest/shims，客机仍可能保留已移除 OAuth 账号的候选和凭据，后续 shell 自动调度继续使用旧账号。证据在 `internal/workbench/agent_accounts.go:1355-1379`、`internal/workbench/agent_launch.go:386-390`。验收应覆盖移除后客机断线、重启、重新连接和下一次自动启动，确认 guest 侧撤销最终收敛。

`NATIVE-ACTION-PAGEHIDE-01`：原生 Agent 消费者在 `pagehide` 时只把 `stopped` 设为真并取消轮询计时器，已经进入 `executeAgentNative` 的操作没有取消信号。窗口关闭、导航或宿主切换后，选文件、上传、设备操作等副作用仍会继续执行并尝试提交完成回执，用户已经看不到结果，队列可能长期停在 running 或进入未知状态。证据在 `ui/src/agent-native.js:149-205`、`internal/workbench/agent_native.go:117-163`。验收应覆盖页面关闭、窗口崩溃和连接切换时的在途原生动作，明确取消、未知结果或可安全重试的状态。

`NATIVE-ACTION-CROSS-GENERATION-01`：原生操作只在调用前后检查 `connection_id`，连接在宿主文件选择、打开或上传过程中切换时，旧连接动作仍可能执行最长数十分钟，完成结果随后因代次变化被丢弃。用户看不到副作用是否发生，重试可能重复打开、上传或写入文件。证据在 `ui/src/api.js:137-161`、`ui/src/agent-native.js:157-163`、`desktop/windows/MainWindow.cs:703-726,768-780`。验收应让 connection generation 持有可取消的 native action lease，切代时中止后端动作或明确记录 unknown 并禁止自动重试。

`DIAGNOSTICS-LEGACY-EXPORT-DATA-LOSS-01`：控制器不可用时，诊断导出先调用 `ImportLegacy` 消费旧日志，再生成 ZIP。旧日志在单条追加成功与否没有完整回执，`Stream.flush` 吞掉 `appendEvents` 错误并清空 batch；`ImportLegacy` 随后删除旧文件。磁盘满、目标 ZIP 写入失败或追加失败时，旧的 control/proxy/setup 日志可能已经删除，诊断包又没有生成，导致故障证据不可恢复。证据在 `internal/workbench/diagnostics.go:146-161`、`internal/diagnostics/legacy.go:49-58`、`internal/diagnostics/stream.go:48-55`。验收应先复制到临时存储，只有导出成功后删除旧日志，并让每次追加失败向导出返回错误。

`TERMINAL-RECOVERY-ENDED-STATE-01`：环境停止或重启时 `terminals.closeAll()` 只关闭 PTY，持久 mobile record 的 `TerminalRunning`/`TerminalClosed` 没有同步为已结束。恢复逻辑随后依据旧的 `wasTerminalRunning` 重新创建终端，已由用户结束或被停止的 Codex/Claude 终端可能被复活，侧栏和会话状态也会重新出现。证据在 `internal/workbench/runtime.go:857`、`internal/workbench/terminal_service.go:502-515`、`internal/workbench/terminal_recovery.go:30-39,160-181`、`internal/workbench/mobile_cli_store.go:579-592`。验收应区分环境停止、用户关闭、客机崩溃和正常终端退出，恢复前核对真实 CLI 活跃状态。

`CANDIDATE-UX-26`：浏览数据能力检测使用模块级 60 秒缓存，只按时间判断有效，没有绑定当前 Cage connection/environment。用户在同一工作台切换环境后重新打开隐私/清理界面，可能继续使用上一环境的能力结果，显示错误的功能入口或把操作提交到不匹配的旧能力假设。证据在 `ui/src/browser-data.jsx:27-45`。缓存键应包含 connection/environment 代次，切换后立即失效。

`CANDIDATE-UX-27`：收藏夹组件在挂载时和每次打开时都启动 `/favorites` 读取，没有请求代次或取消机制；初始读取、打开面板和收藏修改并发时，迟到的旧响应可以覆盖刚保存的列表，用户会看到收藏刚刚消失并可能再次重复保存。证据在 `ui/src/browser-favorites.jsx:43-49,63-70,105-108`。应按连接和请求代次只接受最新读取，或在 mutation 后使旧读取失效。

`CANDIDATE-UX-28`：设置页的“计算资源”分组维护了 `resourceDirty`，关闭设置时 `confirmDiscard()` 会检查它，但分组切换的 `changeSection()` 只检查账号、代理、本机终端和客户端设置，遗漏资源修改。用户编辑 CPU/内存等资源后切换到其他设置分组，资源表单会卸载并静默丢失，整个设置旅程的离开保护不一致。证据在 `ui/src/settings.jsx:102-105,157-175`、`ui/src/resources.jsx:65-72,785`。分组切换应复用同一份 dirty 检查和确认语义。

`UX-TERM-GLOBAL-KEYS-01`：工作台的全局主修饰键处理在捕获阶段没有排除终端输入焦点。终端获得焦点时，Ctrl+T 会创建浏览器标签，Ctrl+L 会聚焦并选中浏览器地址栏，Ctrl+D 会修改收藏，Ctrl+W 会关闭当前终端标签；这些按键不会送入客机 shell，常用的删词、EOF、清屏或终端关闭语义因此被跨界替换。证据在 `ui/src/main.jsx:1677-1682,1737-1771`。触发是 Debian 客机终端或 Windows 主机工作台终端输入获得焦点后按这些主修饰键。全局浏览器快捷键应只在浏览器界面生效，终端需要保留原始控制输入，关闭终端应使用明确的侧栏或工作台动作。验收需覆盖终端输入、浏览器地址栏、编辑器、Windows 与 Debian 客机之间的焦点切换。

`UX-FAVORITES-MODAL-FOCUS-01`：收藏夹面板使用 `role="dialog"` 和遮罩，却没有 `aria-modal`、焦点循环或背景 inert。打开后仅把焦点放入搜索框，连续 Tab/Shift+Tab 可以离开面板进入遮罩下的工作台，屏幕阅读器也会继续把背景控件当作可操作。证据在 `ui/src/browser-favorites.jsx:86-103,200-214`。Windows 工作台打开收藏夹后进行键盘浏览即可触发。应让焦点留在面板，背景不可操作，关闭时恢复打开按钮焦点。

`UX-TAB-SEARCH-SHORTCUT-01`：标签搜索浮层是 `role="dialog"`，但没有 `data-browser-dialog`。主窗口的捕获阶段只识别带该标记的对话框，因此浮层打开时按 Ctrl+W 会直接执行 `closeTab(current)`，关闭当前浏览器或终端标签，而不是关闭搜索浮层。证据在 `ui/src/workspace-tabs.jsx:274-294,545-552`、`ui/src/main.jsx:1677-1689,1748`。应把标签搜索浮层纳入对话框快捷键守卫并按层级关闭，验收 Ctrl+W、Escape 和关闭后的原焦点恢复。

`UX-SIDEBAR-COLLAPSE-FOCUS-01`：键盘或屏幕阅读器触发“收起侧栏”后，`WorkspaceSidebar` 被卸载，没有把焦点移到新出现的“展开侧栏”按钮或当前窗格首控件。焦点落到 body，Tab 顺序从工作区开头重新开始，用户失去当前操作位置。证据在 `ui/src/workspace-sidebar.jsx:136-147`、`ui/src/main.jsx:2042-2043,2285-2286`。验收是收起后焦点落在展开按钮，展开后恢复原侧栏触发位置。

`UX-GENERIC-MODAL-CLOSE-01`：通用 `Modal` 只有 `role="dialog"` 和 `aria-modal`，没有 `data-browser-dialog`。Windows 原生 Ctrl+W 通过 `cageNativeAction` 进入工作台后，关闭逻辑只识别浏览器对话框、少数登录状态和主页面状态，Virtual Machines 等通用 Modal 打开时会直接关闭当前浏览器或终端标签，Modal 仍在或被错误替换。证据在 `ui/src/modal.jsx:93-104`、`desktop/windows/MainWindow.cs:142-153`、`ui/src/desktop-entry.jsx:35-39`、`ui/src/main.jsx:1836-1868`。验收应让所有顶层 Modal 先消费 closeTab/Ctrl+W，并恢复原触发焦点。

`UX-TAB-MENU-KEYBOARD-01`：标签操作菜单使用 `role="menu"` 和 `role="menuitem"`，但没有打开时的焦点转移、Arrow/Home/End 导航、Tab 边界或所有关闭路径的触发按钮恢复。右键或长按打开后，焦点仍在标签行，Tab 可以进入背景工作区，屏幕阅读器无法按菜单规范操作。TerminalMenu、WorkspaceTabs 和其他客户端 RowMenu 也没有被全局 closeTab 守卫识别，Windows Ctrl+W 会直接关闭活动标签而不是菜单。证据在 `ui/src/workspace-tabs.jsx:240-257,296-362`、`ui/src/terminal-menu.jsx:25-43,67-116`、`ui/src/other-clients-section.jsx:20-52`。验收应覆盖鼠标、触摸和键盘打开，菜单方向键、Escape、Ctrl+W、外部点击和动作完成后的焦点归属。

`UX-ACCOUNT-CONFIRM-FOCUS-01`：账户菜单执行锁定或退出确认时先关闭 AccountMenu，再挂载通用确认 Modal。Modal 记录的 `previous` 已经是被卸载的菜单项，关闭确认后 `previous.focus()` 无效，焦点落到 body，键盘用户需要重新 Tab 找到账户入口。证据在 `ui/src/account.jsx:640-666`、`ui/src/main.jsx:509`、`ui/src/modal.jsx:55-90`。验收应保存账户触发按钮并在确认完成、取消和失败后恢复其焦点。

`UX-MACOS-LOGIN-TAB-TRAP-01`：macOS 登录/维护全屏对话框虽然标记 `aria-modal` 并在 Shift+Tab 时处理一个方向，但正向 Tab 没有从最后一个可聚焦控件循环回首个控件。键盘焦点会从对话框逃到背景，登录期间的连续键盘操作因此失去上下文。证据在 `ui/src/macos-login.jsx:184-209,316-375`。验收应覆盖首次设置、维护和登录三个阶段的正向/反向 Tab 循环。

`UX-NETWORK-POPOVER-CLOSE-01`：网络状态说明使用 `role="dialog"`，但没有 `data-browser-dialog`。Windows Ctrl+W 和工作台全局 closeTab 守卫只识别浏览器对话框和少数全屏状态，网络说明打开时会关闭当前浏览器或终端标签，而不是关闭 popover。证据在 `ui/src/network-explanation.jsx:171-183`、`ui/src/main.jsx:1681-1690`、`desktop/windows/MainWindow.cs:142-153`。验收应让 Ctrl+W、Escape 和外部点击都只作用于当前网络说明，并恢复状态按钮焦点。

`UX-EARLIER-PARTS-FOCUS-01`：清除前对话的 Modal 内部从列表切换到详情时，当前列表按钮被卸载，详情视图没有把焦点移到返回或恢复动作。Modal 只在整个对话框卸载时恢复最初触发控件，因此键盘用户进入详情后焦点可能落到 body。证据在 `ui/src/earlier-parts-dialog.jsx:22-61`、`ui/src/modal.jsx:55-90`。验收应覆盖进入详情、返回列表、恢复为单独会话和全部清除动作的焦点连续性。

`UX-OTHER-CLIENT-MENU-KEYBOARD-01`：其他客户端列表的 RowMenu 使用 `role="menu"`，但没有首项聚焦、方向键/Home/End 导航、Tab 边界或非 Escape 关闭后的触发按钮恢复。键盘打开菜单后会继续落入背景列表，屏幕阅读器不能按菜单语义操作。证据在 `ui/src/other-clients-section.jsx:20-52`。验收应覆盖键盘、鼠标和触摸打开，菜单操作完成、外部点击及焦点恢复。

`RUNTIME-CONFIG-STOP-NONATOMIC-01`：运行中配置变更先停止环境，再写入 `config.json`、managed proxy node store 和 `workbench.json`。后续 `workbench.json` 写入失败时只回滚 `config.json`，不会恢复已停止的客机、`previous-profile` 或已持久化的 managed proxy ExitPolicy，下一次加载可能得到旧配置与新代理策略的分裂状态，环境也保持停止。证据在 `internal/workbench/runtime.go:920-960`、`internal/workbench/proxy_exit_policy.go:38-61`。验收应注入各文件写失败和停止后重启失败，确认跨文件提交具备回滚或恢复补偿。

`BROWSER-DISPLAY-DENSITY-ROLLBACK-01`：浏览器显示密度设置在 `set()` 中先更新内存 `scale`，再写入 `.new` 文件并 rename。磁盘满、权限或瞬时 I/O 失败时文件仍保存旧 DPI，但内存已经等于新值，后续同一值重试会因 `value === scale` 直接返回，不再写文件或重启 xsettingsd。浏览器 API 返回失败后，重试又会显示已生效而 Chromium/XSETTINGS 继续使用旧密度，直到 agent 重启。证据在 `internal/cage/display-density.mjs:46-52`、调用在 `internal/cage/browser-agent.mjs:905`。验收应注入写入失败，确认内存、文件、重试和浏览器实际密度保持一致。

`BROWSER-SETTINGS-DIRTY-DISCARD`：浏览器设置页修改新标签页地址后，未保存状态只存在该页组件内部，没有上提到工作台离开保护。切换设置分组、关闭 browser-settings 标签、Ctrl+W 或重新打开页面都会卸载组件并丢弃草稿，用户看不到确认或保存失败提示。证据在 `ui/src/browser-settings.jsx:36-72`、`ui/src/main.jsx:678-682`。验收应覆盖修改后切换分组、切换标签、关闭标签和重启浏览器，确保保存、取消和离开保护语义一致。

`UX-BROWSER-DOWNLOAD-FOCUS-TRAP-01`：下载面板使用 `role="dialog"` 和 `data-browser-dialog`，打开时只聚焦第一个按钮，没有 `aria-modal`、Tab 循环或背景 inert。连续 Tab 会进入地址栏和工作区背景控件，屏幕阅读器仍把面板外内容当作可操作。证据在 `ui/src/browser-downloads.jsx:255,342-365`。验收应让焦点保持在下载面板，关闭后恢复触发按钮焦点。

`UX-NETWORK-POPOVER-FOCUS-01`：网络状态说明弹层使用 `role="dialog"` 并把焦点放到容器，却没有 `aria-modal`、Tab 循环或背景 inert。用户通过键盘打开后可以 Tab 离开弹层并触发工作区背景动作。证据在 `ui/src/network-explanation.jsx:180-187`。该问题独立于已有的 Ctrl+W 误关闭标签问题，验收应覆盖键盘导航、重检、详情和资源入口。

`UX-BROWSER-PRIVACY-INTERNAL-FOCUS-01`：浏览器隐私设置在网站数据、浏览记录和网站详情之间用条件渲染替换整段 DOM，进入子页或返回时没有把焦点移到新视图标题、返回按钮或原入口。键盘用户会落到 body，需要重新 Tab 扫描设置页。证据在 `ui/src/browser-data.jsx:317,366,500-510`。验收应覆盖进入网站数据、浏览记录、网站详情和返回路径的焦点连续性。

`UX-MOBILE-SESSION-ACTIONS-KEYBOARD-01`：手机会话行的更多操作打开后，焦点仍回到主选择按钮，操作组位于主按钮之前；ArrowLeft 只关闭操作组而不恢复明确焦点。键盘正向 Tab 会跳过置顶、重命名和归档，屏幕阅读器无法按预期访问会话动作。证据在 `ui/src/mobile-cli/session-row.jsx:33-44,71-84`。验收应覆盖键盘打开、第一动作聚焦、动作完成和关闭后的焦点恢复。

`UX-MOBILE-DRAWER-FOCUS-01`：移动端覆盖式 WorkspaceDrawer 打开时没有保存触发按钮焦点，关闭、返回、选择工具或边缘手势完成后也没有恢复焦点。`dialog.showModal()` 关闭后焦点落到 body 或页面起点，反复切换手机工作区会丢失当前位置。证据在 `ui/src/mobile-cli/workspace-drawer.jsx:73-99`、调用路径在 `ui/src/mobile-cli/main.jsx:154,314,339,348-365,383-390,437`。验收应覆盖展开、Escape、返回、选工具、选会话和 docked 模式。

`UX-MOBILE-SHEET-FOCUS-01`：移动端通用 Sheet 打开时只把焦点放到内容容器，关闭时直接 `dialog.close()`，没有保存或恢复触发控件焦点。新建文件夹、文件预览、任务详情和环境节点等多个入口都会复用该组件，键盘用户关闭后会落到 body，Tab 从页面首控件重新开始。证据在 `ui/src/mobile-cli/sheet.jsx:6-23`、复用在 `ui/src/mobile-cli/files.jsx:114-134`、`ui/src/mobile-cli/task-views.jsx:65-80`。验收应覆盖所有打开、返回、Escape、遮罩点击和动作完成路径。

`UX-ACCOUNT-MENU-KEYBOARD-01`：AccountMenu 挂载后只处理 ArrowUp/Down，没有 Tab 边界、Home/End 或统一的 closeTab/cage-close-modal 处理。打开账户菜单后 Tab 会离开 `role="menu"` 进入背景工作区，Ctrl+W 也可能穿透到工作台动作，屏幕阅读器的菜单路径中断。证据在 `ui/src/account.jsx:581-594,633-640`。验收应覆盖 Tab、Shift+Tab、Home/End、Ctrl+W、Escape、外部点击和动作完成后的焦点归属。

`UX-SESSION-ACCOUNT-POPOVER-01`：终端会话账号切换面板只是条件渲染的普通 div，没有 Escape、外部点击、`role="dialog"` 或 `aria-controls` 语义。打开后按 Escape 或点击终端其他区域不会关闭，只能再次点击账号按钮，键盘用户无法得到明确的弹层边界。证据在 `ui/src/session-account.jsx:79-107`。验收应覆盖键盘打开、Escape、外部点击、切换账号和关闭后的焦点恢复。

`UX-TAB-SEARCH-FOCUS-01`：标签搜索浮层只包含 `role="dialog"` 和自动聚焦输入，没有 `aria-modal` 或 Tab 循环。搜索时继续 Tab 会进入背景工作区，关闭后虽然尝试回焦触发按钮，但浮层期间的键盘路径已经离开当前任务。证据在 `ui/src/workspace-tabs.jsx:274-294,548-559`。验收应与 `UX-TAB-SEARCH-SHORTCUT-01` 一起覆盖焦点边界、Escape、Ctrl+W 和外部点击。

`DEB-DL-DIRECT-PARTIAL`：Debian 客机的桌面下载监听器在最终文件首次写入后，只要看到一次 `IN_CLOSE_WRITE` 就把下载标记为完成并开始保存。分块写入采用“写一块、关闭、追加下一块”时，首块关闭会满足 `wrote_target` 条件，`save()` 只复制当时的前缀，后续追加不会再被监视，工作台却显示已保存。证据在 `internal/cage/desktop-downloads.py:125-135`。需要对最终路径做稳定大小和哈希二次确认，或只接受完整写入后的原子 rename。复现是 Debian 下载直接写最终名，首块写入后延迟追加剩余内容，再对照主机文件长度和 SHA-256。

`DEB-DL-DIRECT-ZERO`：Debian 桌面下载监听器对直接导出创建最终文件、写入 0 字节后关闭的情况只看到 `IN_CREATE/IN_CLOSE_WRITE`，没有 `IN_MODIFY` 或原子 rename，因此不会调用 `save()`，请求会等待约 1800 秒后失败，空文件也不会保存。现有 `DEB-DL-DIRECT-PARTIAL` 只覆盖写入过首块后提前完成。证据在 `internal/cage/desktop-downloads.py:106-135`。验收应覆盖空文件直接导出和正常 Chromium 空文件 rename，分别确认空文件及时完成且不会把初始占位文件误判为完成。

`MOBILE-UPLOAD-OVERWRITE-RACE`：移动端上传 `overwrite=true` 在 start 阶段只检查目标是否可写，没有按项目、目录和名称保留目标。两个请求可同时创建临时文件并在 finish 阶段都通过检查，后完成者静默替换先完成者，先返回成功的窗口随后看到自己的文件被另一窗口覆盖。证据在 `internal/workbench/mobile_uploads.go:192-216,355-360`。验收应覆盖两个窗口同时上传同名文件、不同大小和同大小内容，确认目标 reservation、冲突或明确的 last-writer-wins 语义。

`UX-TERM-PTY-SHORT-WRITE-01`：终端输入队列取出整条输入后只调用一次 `io.WriteString`，忽略短写返回的字节数。Unix PTY master 明确设置为 nonblocking，PTY/ConPTY/SSH 满载或短暂断连时可能只写入前缀，剩余命令已从队列删除且不会重试，用户看不到未送达提示。证据在 `internal/workbench/terminal_session.go:349-368`、`internal/workbench/terminal_unix.go:26-43`。验收应覆盖短写、短写伴随错误和断线，确保完整写入或保留未写尾巴并返回明确失败。

`MOBILE-UPLOAD-CONCURRENCY-MEMORY-01`：手机文件页对一次选择的所有文件立即并发调用 `files.upload`，每个上传先把整个文件读入 `arrayBuffer`，再复制成 `Uint8Array` 并计算 SHA-256。一次选择多个接近 100 MiB 的文件会同时保留多份完整字节数组，移动端容易触发内存压力、页面被杀和整批上传失败。证据在 `ui/src/mobile-cli/files.jsx:63-70`、`ui/src/mobile-cli/services.mjs:71-87`。验收应限制并发或采用有界流式读取，覆盖多文件大批量上传的内存峰值、取消和重试。

`MOBILE-UPLOAD-NO-CANCEL-01`：手机文件页启动上传时没有创建 `AbortController`、取消按钮或卸载清理。切换项目/目录、离开文件页或关闭手机页面后，已启动的上传仍继续读取整份文件并发送分块，组件已经不可见却继续占用带宽和客机临时空间，回调也只能落到旧组件状态。证据在 `ui/src/mobile-cli/files.jsx:63-70`、上传接口支持的 `signal` 在 `ui/src/mobile-cli/services.mjs:71-87`。验收应覆盖传输中离开页面、切换项目和主动取消，确认请求发送 abort、临时文件清理和可恢复提示。

`UX-MOBILE-UPLOAD-ERROR-RETRY-01`：手机文件上传失败后只显示错误文字和“知道了”，点击后从队列移除，原始 `File` 引用也没有保留。网络短断、客机重启或磁盘临时错误后，用户必须重新打开系统文件选择器并重新定位文件，批量上传中的失败项尤其难恢复。证据在 `ui/src/mobile-cli/files.jsx:63-70,90-93`。验收应保留失败项并提供安全重试，覆盖网络恢复、部分批次失败和页面重开。

`HOST-FILE-SELECTION-CONSUME-01`：Windows 主机原生文件选择结果在 `uploadHostFiles` 开始时就从 `fileSelections` 删除，随后才调用后端上传。连接、客机或控制器在传输开始前瞬时失败时，选择 token 已经失效，界面只能要求用户重新打开系统文件选择器。Linux 桌面桥也采用相同的先消费后传递顺序。证据在 `desktop/windows/MainWindow.cs:768-783`、`desktop/linux/cage-desktop.c:972-986`、`ui/src/file-transfer.js:17-32`。验收应覆盖选择后立即断连、恢复后重试和重复提交，成功、明确取消或过期前保留一次性重试租约。

`DEVICE-LINK-GENERATION-FORMAT-01`：后端设备连接回执使用 64 位十六进制 generation，生成 `device:<id>:<hex>`，但前端 `deviceIdOf` 只接受全数字 generation。设备 open 成功后，前端把真实连接判为无效，不保存连接也不导航到移动工作台，整条 Joined Computer 链路无法使用。证据在 `internal/workbench/device_links.go:731-778`、`ui/src/devices-state.mjs:13-15`、`ui/src/devices-open.mjs:7-13`。验收应覆盖加入、打开、重连、锁定和 generation 变化。

`BROWSER-DROP-COORDINATE-DRIFT-01`：网页文件拖放在开始时记录 viewport 坐标，文件传输可能持续很久，完成时只校验 document/session，再用当前 viewport 重算并派发 drop。用户等待上传期间滚动页面、调整窗口或改变布局后，文件会落到错误区域或页面主体，且不会提示坐标已经失效。证据在 `ui/src/remote-input.js`、`ui/src/file-transfer.js:17-32`、`internal/cage/browser-uploads.mjs:78-96,108-120`。验收应覆盖大文件传输期间滚动、resize、分屏和页面布局变化，检测 geometry/scroll proof 变化并要求重新定位。

`BROWSER-UPLOAD-TAB-SWITCH-01`：浏览器上传请求由全局 `BrowserUploads` 挂载，但 `/upload-start` 和 `/upload-finish` 要求请求所属 tab 仍是 active tab。用户在网页 A 开始拖文件后切到网页 B、Firefox 或终端，完成选择时后端会拒绝，UI 只显示上传失败，用户必须手动回 A 重试；多个 tab 同时请求时 modal 也可能展示错误的上传任务。证据在 `internal/cage/browser-agent.mjs:1045-1055`、`ui/src/main.jsx:2705`、`ui/src/browser-uploads.jsx:7`。验收应覆盖切 tab、切 Firefox、切终端和并行上传请求，显示所属标签并提供返回原页或安全取消入口。

`FIREFOX-COPY-SWITCH-LOSS-01`：Firefox standalone 复制依赖异步 RFB clipboard 事件。用户选中文本后立即切 Chromium、终端或其他工作面时，RemoteView 卸载会销毁输入连接并取消待处理复制，主机剪贴板写入尚未完成的文本丢失，回到 Firefox 也没有恢复入口。证据在 `ui/src/views.jsx:160-182,109-118,297-305`、`ui/src/remote-input.js:361-401,496-504,742-753`。验收应覆盖 Firefox 复制后立即切换、隐藏窗口和回切，确保复制结果在异步完成前仍有安全的持久通道。

`UX-BROWSER-ACTIVATE-INPUT-RACE-01`：浏览器或编辑器标签选择先更新工作台的 active 状态，再等待 `/browser/activate`。RemoteView 和输入连接在此期间继续复用旧页面，用户看到标题已经切到 B 时按键仍可能发送到旧页面 A，随后显示才切换。慢 renderer、CDP 或编辑器连接时会把代码和表单输入写入错误页面，界面没有切换中状态或输入保护。证据在 `ui/src/main.jsx:569-592`、`ui/src/views.jsx:54-56,86-97,306`、`ui/src/remote-input.js:519-570`。验收应覆盖慢速激活、浏览器与编辑器来回切换、切换中键盘和粘贴，确保输入目标与视觉页面始终一致。

`UX-BROWSER-ACTIVATE-ROLLBACK-01`：浏览器标签选择失败时，工作台已经提交本地 active 状态，catch 只显示 toast，不回滚到原标签；后端仍保留原 active。目标标签仍存在时，轮询不会修正这个分裂状态，用户看到 B 被选中却无法输入，必须再次点击或等待其他状态变化。证据在 `ui/src/main.jsx:569-592,1469-1487`、`internal/cage/browser-agent.mjs:589-599,1157-1168`。验收应覆盖目标销毁、CDP 激活失败和连接短断，确认失败后视觉 active、后端 active 与输入目标回到同一标签。

`UX-REMOTE-KEYS-SWITCH-RELEASE-01`：Linux/Debian 客机远程输入控制器在隐藏、切换浏览器/Firefox/终端或销毁 RemoteView 时，`guest-keys.stop()` 只清空本地 `down` 状态和重复计时器，没有为仍按下的键发送 keyUp。按住 Ctrl、Shift 或 Alt 切走后，客机 X server 仍保留 key-down，回来后普通字符继续带着错误修饰键，直到显示连接重建。证据在 `ui/src/guest-keys.mjs:48-53`、`ui/src/views.jsx:90-101`。验收应覆盖按住修饰键切换 Chromium、Firefox、终端和隐藏后返回，确认每个仍按下的键都收到释放事件。

`UX-AGENT-LOGIN-443-ROUTE-01`：终端登录链接正则允许 OAuth 主机显式写 `:443`，但 `isAgentLoginLink` 又把任何显式端口判为无效，于是同一个安全的 HTTPS 443 登录链接回退到 `window.open`。Windows WebView2 宿主的 NewWindowRequested 路径不会创建 Cage 标签，用户点击后看不到登录页。证据在 `ui/src/terminal-login-link.mjs:105-150`、`ui/src/views.jsx:422-470`、`desktop/windows/MainWindow.cs:253-260`。验收应覆盖带端口和不带端口的 Agent OAuth 链接，统一进入受控登录标签或显示明确失败状态。

`WIN-BROWSER-LOGIN-TTL-01`：Windows 客机浏览器的临时登录 context 固定 15 分钟后直接关闭，没有给工作台发送过期状态或保留恢复入口。Google MFA、账号恢复或研究站点登录超过 15 分钟时，登录页和输入内容会消失，用户必须重新开始登录。证据在 `scripts/guest-os/windows-browser.mjs:1420-1426`、`internal/cage/browser-login.mjs:133-140`。验收应覆盖登录超过 TTL、MFA 等待、回到工作台和重新打开登录，显示即将过期或提供安全续期。

`BROWSER-AUTH-URL-PERSIST-01`：普通 Chromium 标签手动导航到 `auth.openai.com` 或 `chatgpt.com` 登录地址时，标签仍被视为普通 web tab，`rememberSelection()` 会把包含 OAuth state、code 或会话参数的完整 URL 写入 `workbench-state.json`。重启浏览器会重新打开该地址，敏感登录参数可能长期落盘。只有通过专用 login context 打开的页面被标为 login，普通 `/navigate` 没有同等过滤。证据在 `internal/cage/browser-agent.mjs:43-50,605-610,1213-1218`。验收应覆盖手动打开官方登录 URL、激活、重启和状态文件，过滤敏感 query 或禁止持久化登录页面。

`UX-TERMINAL-INACTIVE-KEEPALIVE-01`：工作台保持所有终端标签挂载，非活动终端仍按前台可见页面发送 25 秒 keepalive，直到隐藏 120 秒才暂停。watchdog 只看浏览器文档的 `visibilityState`，没有使用终端 pane 的 `visible` 状态。多个终端来回切换时，非活动流继续接收输出、写入 xterm 并占用带宽和 CPU。证据在 `ui/src/main.jsx:2510-2555`、`ui/src/views.jsx:537-550,651-703`。验收应覆盖多个终端、浏览器和编辑器切换，确认非活动终端进入有界暂停并在回到前台后可靠恢复。

`BROWSER-SSE-NO-PANE-KEEPALIVE-01`：浏览器事件流只按环境 ready 和 browser capability 建立，不受浏览器 pane、Firefox/ChatGPT 桌面窗口、终端、设置页或工作台窗口可见性控制。切换到其他工作面后，guest browser agent 仍每 10 秒发送 heartbeat，主机继续维护 SSH/SSE 通道和事件解析。证据在 `ui/src/main.jsx:1559-1617`、`internal/cage/browser-agent.mjs:815-817`、`internal/workbench/browser_http.go:95-123`。验收应覆盖切到 Firefox、终端、设置和隐藏窗口，确认需要后台下载/登录事件时保留最小状态通道，浏览器画面回归时用一次有界快照补齐。

`UX-DOWNLOAD-AUTOSAVE-FOCUS-01`：浏览器下载完成通知不检查当前工作台面板或窗口可见性。用户切到 Firefox、ChatGPT、终端、编辑器或把 Cage 放到后台时，后台下载仍可能立即触发 Windows/macOS/Linux 原生另存对话框并夺回焦点，打断当前操作。证据在 `ui/src/main.jsx:501,1559-1617`、`ui/src/browser-downloads.jsx:25-76,206`、`desktop/windows/MainWindow.cs:717-725`。验收应覆盖下载完成时处于其他面板、Firefox、后台窗口和隐藏工作区，采用可见通知队列或等用户回到浏览器面板后再打开另存对话框。

`UX-ACCOUNT-PROFILE-STALE-01`：账户资料页只在挂载时把用户名和头像复制到本地表单。另一个窗口保存资料后，当前窗口只修改头像并提交时，会把旧用户名和新头像一起发送，后端 `updateProfile` 无字段版本或条件更新，静默覆盖另一窗口刚保存的用户名。证据在 `ui/src/account.jsx:675-693,733-742`、`internal/workbench/account_store.go:310-343`。验收应覆盖两个窗口交错修改用户名和头像，保存前刷新或按字段提交，并在冲突时给出明确提示。

`DESKTOP-OPEN-CLAIM-BUSY`：桌面文件打开请求在 `claim_open` 中先设置 `request["busy"] = True`，随后 `downloads.host_visible_path(path)` 对仍处于 saving/failed 或源身份失效的下载抛错，异常路径没有清除 busy。后续轮询只得到 `handled: true`，不会再进入 `complete_open`，该请求持续卡住直到 daemon 重启。证据在 `internal/cage/desktop-files.py:87-102`。需要在 claim 失败时回滚 busy，或写入可见的失败状态并提供重试。复现是下载尚未 saved 时同时触发桌面打开，或让源映射在 claim 期间失效。

`MOBILE-FILE-VERSION-STALE`：手机项目文件读取只用 `size-mtime.UnixNano` 作为版本。分块读取的首尾检查在同大小文件被原子替换并恢复原修改时间时仍会得到相同版本，前后 chunk 可能来自不同内容，手机服务按同一 version 拼接后静默得到损坏文件。证据在 `internal/workbench/mobile_files.go:264-266,330-352`、`ui/src/mobile-cli/services.mjs:55-69`。版本需要包含不可伪造的 change token 或内容身份，冲突时拒绝继续拼接。复现是读取大文件首块后替换为同大小内容并恢复 mtime，再读取后续 chunk。

`WIN-DL-FAILED-SOURCE-IMMORTAL`：Windows 桌面下载的空间回收把 failed 且非 Watching 记录视为可清理，但 `RemoveSource` 又无条件要求状态为 saved。失败下载因此永远无法删除 source 目录，反复失败下载会累积到 manifest 上限，后续新下载报 desktop_download_limit，同时长期占用主机磁盘。证据在 `scripts/guest-os/guest-clipboard-windows/WindowsDesktopDownloads.cs:164-190`。需要为 failed source 建立按身份核对的清理分支，或在失败状态落盘明确的孤儿回收标记。复现是制造多个失败下载后观察 source 目录、manifest 上限和下一次下载的错误。

### 本轮新增的 GPT-only 源码问题

以下条目是本轮在 GPT/Codex、Chromium/Firefox、终端、文件和代理相关路径中新增的源码发现。它们都与现有问题同等最高优先；本轮没有扩展 Cloud Desktop 或 T3 Code 范围，也没有修改产品代码或重跑旧测试。

`UX-CHATGPT-LOGIN-FOCUS-01`：后台终端触发 ChatGPT/Firefox 登录时，浏览器事件虽然广播 `focus=true`，前端 `focusLogin` 只接受同时带 `native_window` 和 `login` 的 tab。Chromium publicState 的普通登录 tab 没有 `native_window`，因此 `browserDismissed` 不会清除，工作台仍把 ChatGPT/Codex 桌面面板置于前台，登录页留在浏览器背后，用户看不到授权页。证据在 `ui/src/main.jsx:1597-1606`、`ui/src/main.jsx:517-524`、`internal/cage/browser-agent.mjs` 的 login-open/activate 广播路径。验收应从终端发起登录、工作台当前位于 ChatGPT/终端/Firefox 三种面板时验证焦点、active tab 与可见登录页一致。

`UX-LOGIN-POPUP-RETURN-01`：登录终端只把初始授权页 ID 写入 `loginReturns`。OAuth provider 在同一 context 打开 popup 时，browser agent 会把 popup 标为 login 并自动激活，但前端没有把 popup ID 关联到原终端；初始页被回调导航或关闭后，popup 仍没有“返回登录终端”入口，用户只能手动寻找终端。证据在 `ui/src/main.jsx:724-736,2135-2138`、`internal/cage/browser-login.mjs:104-112`、`internal/cage/browser-agent.mjs:300-307,590-603`。验收应覆盖 ChatGPT 设备码/OAuth 弹窗、初始页回调关闭和多个并行登录，所有同一 login context 的 popup 都应保持可返回的终端关联。

`FIREFOX-OAUTH-DUPLICATE-01`：Firefox 登录打开脚本每次都执行 `firefox-esr --new-tab`，没有按 URL 或登录任务去重；ChatGPT/Codex 重试同一授权请求时会产生多个相同 OAuth 页，用户完成其中一个后其余页面仍悬挂并干扰焦点、返回终端和登录状态。Chromium `LoginBrowser.open` 已按 login/request key 去重，Firefox 路径语义不一致。证据在 `scripts/guest-os/guest-open.sh:17-23`、`scripts/guest-os/firefox-control.sh:33-57`、对照 `internal/cage/browser-login.mjs:128-139`。验收应连续重试同一 URL、切换 Firefox/Chromium 和完成/取消回调，确保复用同一登录页或明确关闭旧任务。

`UX-CHATGPT-TOOLBAR-PREFERENCE-LEAK-01`：ChatGPT Desktop 使用的 `DesktopToolbar` 把隐藏偏好写在全局 `cage-desktop-toolbar-hidden`，没有按应用或 Cage connection 区分。用户在一个 ChatGPT/Codex 桌面面板或远程 VM 隐藏工具栏后，切到另一个 GPT 面板或环境也一起隐藏，控件看似消失，只能寻找小箭头恢复。证据在 `ui/src/claude-desktop.jsx:48-57`、`ui/src/chatgpt-desktop.jsx:248-263`。验收应在同一环境的 ChatGPT/Codex 面板切换及远程环境切换后核对偏好隔离、恢复入口和持久化范围。

`GPT-DESKTOP-DIRECTORY-CHOOSER-LEAK-01`：ChatGPT Desktop 的文件 hook 对带 `request.directory` 的原生目录选择直接跳过，不认领也不取消；Desktop 关闭、切到浏览器或选择器组件卸载时没有 cleanup。后端 directory chooser 没有与窗口失联绑定的 TTL，长时间使用后会永久占用 broker 请求槽和桌面请求列表，重新打开时还可能看到旧 modal。证据在 `ui/src/browser-downloads.jsx:104-109`、`ui/src/chatgpt-desktop.jsx:216`、`internal/cage/desktop-files.py:48-69,193-204`。验收应打开目录选择后切换/关闭 ChatGPT Desktop、重启和恢复，确认请求取消或有界过期，broker 槽位和 UI 列表最终收敛。

`CODEX-OUTPUT-SEEN-UNBOUNDED-01`：Codex 终端头部的模块级 `outputSeen` Set 只按 session/tab ID 增加，从未在关闭、归档或 watcher 无引用时删除。用户长时间反复创建大量 Codex 会话时，旧随机 ID 和输出到达状态会在同一工作台页面永久累积，造成无界前端内存增长和后续判断负担。证据在 `ui/src/codex-terminal-header.jsx:15-25`。验收应创建、关闭、归档大量会话并观察 Set/heap，关闭后应清理或使用有界 LRU，当前活跃终端输出提示不能受影响。

`CHATGPT-DESKTOP-STATUS-CACHE-UNBOUNDED-01`：ChatGPT Desktop 以 `connection_id` 为 key 把完整 desktop status 放进模块级 `chatgptStatus` Map，环境断开、切换或远程连接注销时没有删除旧 key。反复切换大量 Cage 环境后，旧 VM 状态对象和显示快照一直留在浏览器进程，长时间工作会形成无界内存和陈旧状态复用风险。证据在 `ui/src/chatgpt-desktop.jsx:17,43,62`。验收应反复连接、断开、切换远程环境并观察缓存键和 heap，连接销毁时应回收或有界保留，重新连接不能读取错误环境快照。

`CODEX-MANUAL-SELECT-DISABLED-01`：Codex 调度为 `manual` 时，账号卡片仍允许把当前 `SelectedAccountID` 取消参与分配；前端只提交 `enabled:false`，不清理选中 ID，后端 `allocateCodexAccount` 随后把它视为不可用并让每个新 Codex 终端失败，面板没有冲突或回退提示。证据在 `ui/src/codex-accounts.jsx:119-124`、`ui/src/codex-accounts.jsx:235-244`、`internal/workbench/codex_accounts.go:397-420,470-476`。验收应覆盖暂停当前手动账号、切换到其他账号、恢复和新建终端，确保原子改选、清除 manual 或明确给出恢复动作。

`CODEX-PANE-STALE-404-01`：Codex 会话页已有 transcript 后，`GET /cli/sessions/{id}` 返回 404/400 时只保留旧 `view`，不设置错误；首次加载即 404 则长期显示“正在读取会话”并轮询。归档、永久删除或服务端重启清除记录后，用户仍会看到旧内容并可点击停止/继续，界面与服务端分离。证据在 `ui/src/codex-session-pane.jsx:26-68`。验收应覆盖已打开会话随后归档、删除、重启和恢复，404 应转为终态并禁用动作，提供返回归档/重新读取入口。

`LINUX-CLIPBOARD-COLLECT-GATE-01`：Debian shared-clipboard bridge 只有在每个 X11 worker 曾回报 `clipboard_files` 后才调用 `CacheRegistry.collect`。重启后若当前剪贴板始终为 text/PNG，没有 file URI 事件，旧 session 的文件目录、ownership 和 lock 记录会永久不进入回收，直到某个 worker 产生文件剪贴板事件。证据在 `internal/cage/shared-clipboard.py:562-571,642-645,685-700`。验收应预置旧 session cache 后重启 bridge，在 `:77/:78` 只使用 text/PNG，确认 worker-ready 或定时检查仍清理未引用内容并保留当前引用。

`LINUX-CLIPBOARD-IMPORT-WORLD-READ-01`：Debian shared-clipboard 从 Windows 或另一图形会话导入的附件创建在 `/tmp/cage-clipboard-*` 下，但 `extract_files` 把根目录和子目录设为 `0755`、文件设为 `0644`。随机路径不能阻止同一客机内其他普通用户枚举并读取书籍、图片或代码文件，超出只允许 `cage`/`cage-browser` 共享的边界。证据在 `internal/cage/shared-clipboard.py:220-227,243-267`。验收应以第三个普通 guest UID 枚举和读取导入文件必须拒绝，同时两个受控 UID 仍能完成剪贴板共享；权限、回收和重启不能互相破坏。

`WIN-CLIPBOARD-READ-RETRY-01`：Windows `ClipboardAgent` 第一次读取选区失败时把 `observed` 推进到失败 sequence，并发布错误；同一剪贴板序号后续不会再尝试读取，临时 sharing violation、provider busy 或图像解码竞争会让用户必须重新复制或重启 agent。证据在 `scripts/guest-os/guest-clipboard-windows/ClipboardAgent.cs:154-157,159-205`。验收应让文件/PNG provider 在首次读取短暂失败且 sequence 不变，确认退避重试并最终发布 payload，同一次失败错误提示去重。

`FIREFOX-JOB-PREVIOUS-UNDEFINED-01`：Firefox 安装/启动 job 记录 `previous: currentJob?.id`，完成 effect 以 `currentJob?.id === job.previous` 作为等待条件。没有前一 job、控制器重启或状态快照暂时缺少 job 时两边都是 `undefined`，新 job 永不清除，Firefox 工具栏和登录操作永久 busy，只能重载工作台。证据在 `ui/src/firefox.jsx:53-63`。验收应覆盖无前序 job、轮询丢失 job、重启和失败回执，确保 unknown 状态能结束或提供重读/重试。

`CHATGPT-JOB-PREVIOUS-UNDEFINED-01`：ChatGPT Desktop pending effect 同样在 `status.job?.id === pendingJob.previousID` 时直接等待。无前序 job 或状态快照暂时缺少 job 时 `undefined === undefined` 永远成立，pending 不清除，工具栏和打开/返回登录动作永久锁死。证据在 `ui/src/chatgpt-desktop.jsx:162-164`。验收应覆盖工作台重启、VM 状态短暂为空、job 成功/失败和新 job 替换，unknown 必须转为可恢复状态。

`CODEX-ARCHIVE-STOP-RESULT-DROPPED-01`：Codex 归档先持久化 `Archived=true`、关闭本地终端，再调用 guest `runCodexSessions(..., "stop", ...)`；无论 stop 返回错误、`ok:false`、context 超时或账户 epoch 取消，函数都无条件返回成功，只有成功时才清 owner。用户看到归档完成，但手机或外部 turn 可能继续写入，恢复后仍会遇到旧运行状态。证据在 `internal/workbench/session_metadata.go:70-126`、`internal/workbench/codex_sessions.go:249-279`、`internal/cage/codex_sessions.py:1352-1386`。验收应分别注入停止失败、超时、锁定和迟到回执，归档结果必须表达 stop 未确认并保留可恢复动作。

`CODEX-PURGE-EXTERNAL-RACE-01`：永久清除 Codex rollout 只在删除前一次检查 `foreign(path, thread, rollout_users(), set())`，随后调用外部 CLI `delete` 并无条件 `path.unlink()`；检查后外部 Codex 进程仍可恢复并写同一 rollout。竞争发生时可能删除活动或新写入的会话文件，造成 transcript 丢失。证据在 `internal/cage/codex_sessions.py:1399-1437`、`internal/cage/codex_sessions.py:471-483`。验收应在检查与删除之间启动外部 writer、让 delete 失败/超时并核对 inode/内容，删除必须持有租约或二次确认，不能无条件 unlink。

`CODEX-SCHEDULE-REMOVE-STALE-01`：移除 Codex roster 后，主机只异步发布 guest `launch.json` 和 shims；`guestQuick` 或 `sync-auto-shims` 失败时直接返回，没有 dirty 标记或重试。期间客机仍保留已移除账号的调度候选，shell 自动调度可以继续选旧账号，而主机面板已经显示移除成功。证据在 `internal/workbench/codex_accounts_http.go:530-570`、`internal/workbench/agent_launch.go:42-120`。验收应在移除后断开客机、恢复、重启和下一次新终端时核对 guest manifest/shims，发布失败必须可见并最终收敛，不能继续使用旧账号。

`WIN-FILE-CHOOSER-CROSS-TAB-CANCEL-01`：Windows 桌面文件轮询把同一个 chooser 暴露给多个工作台窗口。窗口 A 开始 `files-finish` 后进入 `Submitting` 并等待原生对话框时，窗口 B 的旧轮询处理失败可能无条件调用 `files-cancel`；`Cancel` 不检查 `Submitting`，会取消 A 的批次和临时文件，导致 A 交付失败或宿主收不到文件。证据在 `scripts/guest-os/guest-clipboard-windows/WindowsDesktopFiles.cs:108-149,230-270`、`scripts/guest-os/guest-clipboard-windows/ClaudeWindowRpc.cs:278-282`。验收应让两个窗口同时轮询、A 提交而 B 处理旧状态，A 必须只完成一次，B 应得到已认领结果；只有持有同一操作租约的窗口才能取消。

`TERMINAL-ATTACHMENT-DISCONNECT-COMMIT-01`：终端附件队列在上传/finish 返回后只检查 pane 可见和焦点，没有再次检查 terminal WebSocket 是否仍打开，就无条件 `terminal.paste(text)` 并报告“附件已保存到 Super Cage，路径已插入终端”。传输完成与粘贴之间若终端关闭、断线或重连，远端 shell 可能没有收到路径，附件却已落盘且 UI 误报成功。证据在 `ui/src/views.jsx:760-782`。验收应在 finish 与 paste 间断开/关闭终端，结果必须标为未交付并提供可重试路径；正常重连不得重复粘贴旧附件。

### Windows 一日大量文件专项

以下条目针对 Windows 用户从早到晚连续上传书籍、习题、图片和代码资料的场景，先使用专项编号，不与历史 F/M 编号混用。

| 编号 | 风险 | 证据 | 需要核对 |
| --- | --- | --- | --- |
| WIN-FILE-01 | 桌面文件桥按单文件、请求数和并发数限制，但没有全局字节配额；chooser/upload 请求缺少运行时 TTL，长时间使用可能打满客机运行盘 | `internal/cage/desktop-files.py` Broker receive/finish/cancel 路径 | 全天累计上传、客户端中断、未关闭 chooser、daemon 重启前后的空间和清理 |
| WIN-FILE-02 | 浏览器附件每文件 2 GiB、每请求 100 个，没有总量上限；完成提交后的 retained 目录等 tab 导航或销毁才清理 | `internal/cage/browser-uploads.mjs:23-25,49-55,127-159` | 同一文档连续提交、长时间不导航、多个 tab、运行盘空间和敏感文件残留 |
| WIN-FILE-03 | 桌面下载 manifest 最多保留记录，但 prune 不负责删除 source 目录，成功和失败源可能长期累积 | `internal/cage/desktop-downloads.py:48-58,150-168` | 反复导出大型研究结果后检查 source、manifest、重启恢复和空间回收 |
| WIN-FILE-04 | Windows 另存名称只做 basename/控制符检查，没有覆盖保留设备名、尾随点/空格和名称规范化冲突 | `internal/cage/save-download.py` | `CON`、`NUL`、尾随点/空格、中文和重名文件在 Windows 资源管理器中的真实结果 |
| WIN-FILE-05 | finish、deliver 和 cancel 并发时，第三方可能已经开始读取，随后 cancel 删除上传文件并让 finish 报取消 | `internal/cage/desktop-files.py` Broker finish/cancel | 宿主打开、浏览器读取、取消、重试和断线同时发生时的哈希与最终文件状态 |

Windows-only 扩展条目：

| 编号 | 风险 | 证据 | 需要核对 |
| --- | --- | --- | --- |
| WIN-FILE-06 | `%USERPROFILE%\\Cage\\Attachments` 的完成 paste/drop/chooser 文件没有 TTL，启动时没有孤儿目录扫描 | `scripts/guest-os/guest-clipboard-windows/AttachmentsRpc.cs` | 一日多批附件、崩溃、窗口关闭、重启后目录数量、大小和清理责任 |
| WIN-FILE-07 | `Cage\\DesktopDownloads` manifest 上限不约束孤儿源目录，未确认 saved source 没有同等 TTL；源身份没有 SHA-256 | `scripts/guest-os/guest-clipboard-windows/WindowsDesktopDownloads.cs` | 进程崩溃、未 ack 大文件、同尺寸同 mtime 改写和重启后的源目录扫描 |
| WIN-FILE-08 | Windows final-file watcher 在没有 `.crdownload` 时可能首次写入就标记 saved，文件仍在分块写入 | `scripts/guest-os/guest-clipboard-windows/WindowsDesktopDownloads.cs` | direct-final 大文件写入、首块后延迟追加、主机复制时的大小和哈希 |
| WIN-FILE-09 | `FinishBatch` 交付失败只清 Receiving 状态，batch/目录可能等到下一次批次才清理 | `scripts/guest-os/guest-clipboard-windows/AttachmentsRpc.cs` | 宿主断线、窗口切换、取消和重试后批次目录与文件是否永久残留 |
| WIN-FILE-10 | Windows browser 的 Uploads/Downloads 源目录在普通历史 prune 时保留，源身份只按路径/大小等信息核对 | `scripts/guest-os/windows-browser.mjs`、`internal/cage/browser-downloads.mjs` | 浏览器历史清理、重启、同尺寸替换和大文件源目录回收 |
| WIN-FILE-11 | Windows browser Save Download 直接写最终文件，缺少 fsync/FlushFileBuffers 和 temp-to-rename 发布窗口 | `scripts/guest-os/windows-browser.mjs:saveDownload` | 强制重启/断电模拟后核对长度、哈希、目录项和是否出现半持久文件 |
| WIN-FILE-12 | Windows 多文件 batch 中途失败会删除目录但保留 batch 状态，后续 FinishBatch 可能携带已删除路径或整批丢失 | `scripts/guest-os/guest-clipboard-windows/AttachmentsRpc.cs:120-137` | 第 N 个文件中断后重传/FinishBatch，核对前 N-1 文件、回执、目录和重试归属 |
| WIN-FILE-13 | `files-download-ack` 在源文件不存在或身份无法重新确认时仍把 saved 记录标成 `Acknowledged`，可能让后续清理把唯一可追溯回执当作已交付 | `scripts/guest-os/guest-clipboard-windows/WindowsDesktopDownloads.cs:297-323` | 删除/替换源文件后 ack，核对回执是否明确未交付、是否仍可重试以及 prune 是否误删记录 |
| WIN-FILE-14 | image batch 交付成功后先移除 batch 记录，再删除临时目录；目录删除失败会把已交付结果报告成失败并遗留无记录目录，后续无法按 batch 重试或回收 | `scripts/guest-os/guest-clipboard-windows/AttachmentsRpc.cs:70-76` | 交付完成瞬间锁定/占用 image 目录，核对宿主回执、重试语义、目录孤儿扫描和空间回收 |

Windows 运行时与宿主生命周期专项：

| 编号 | 风险 | 证据 | 需要核对 |
| --- | --- | --- | --- |
| WIN-LIFE-01 | Windows 关机、注销或 Task Manager 强关允许直接进入 `FormClosed`；该路径只释放 WebView 和本地生命周期，没有明确调用后端 stop/handoff，不能证明客机、控制器、SSH 和代理树在宿主结束前停止 | `desktop/windows/MainWindow.cs:88-92`、`desktop/windows/Program.cs:51-70` | 正常退出、注销、关机、Task Manager、进程崩溃分别采集宿主/客机进程树、监听端口、代理连接和 guest 状态 |
| WIN-LIFE-02 | Windows 锁屏、快速用户切换、睡眠/唤醒没有看到宿主会话或电源事件处理；旧 native proof、guest egress、控制器和网络租约是否撤销/重建未证实 | `desktop/windows/Program.cs:23-70`、`desktop/windows/MainWindow.cs:82-92` | Win+L、Fast User Switching、睡眠/唤醒、网络恢复后核对旧窗口动作、代理暂停状态、控制器代次和出口观察 |
| WIN-LIFE-03 | 同一 SID 与配置根目录使用 `Local\\Cage-<key>` mutex/pipe；不同 Windows session（快速用户切换或多个 RDP 会话）可各自获得 owner，再共享同一 control/profile/port，单一控制器归属未证实 | `desktop/windows/Program.cs:36-60` | 多 session 并发启动、唤起、端口竞争、账号锁、窗口 proof、配置写入和 profile lock 的跨 session 负对照 |
| WIN-PROC-01 | Windows 客机终端 relay 的停止路径只直接 Kill relay/ConPTY 进程；host-side terminal 和 guest-side shell/relay 的子孙进程是否始终受同一 Job Object 树级清理约束未证实，可能在断线、deadline、锁定或 VM stop 后继续联网/写文件 | `internal/workbench/terminal_session.go:211-229`、`terminal_windows.go:100-135`、`windows_terminal.go:55-59,125-130,185-193` | 终端内启动 PowerShell/SSH/语言服务/后台子进程，分别做关闭、断线、超时、账号锁和客机停止，记录完整进程树、句柄、文件写入和出口连接 |
| WIN-DISPLAY-01 | Windows 桌面 viewer relay 在窗口/WS 断开时依赖 context cancel、管道关闭和 `cmd.Wait`，没有本路径的显式 subtree/job 证明；桌面 relay 子孙进程残留可能继续占用图形会话或网络 | `internal/workbench/windows_display.go:167-177,190-215` | viewer 切换、WS 断线、窗口隐藏、客机重启后采集 relay/浏览器/图形子进程、句柄、监听端口和退出时限 |
| WIN-AGENT-01 | Windows 原生客机的 Agent 目录仍把非 Claude CLI 显示为可“一键官方安装”，但后端对安装、本地包、卸载和通用 runtime probe 全部返回“不支持”；用户点击后才收到冲突，且自定义 Agent 表单仍声称可零代码接入 | `ui/src/agent-settings.jsx:405-421,1099-1158`、`internal/workbench/agent_manager.go:349-355,573-665,804-812,868-894,996-1019` | Windows 目标机打开 Agent 设置，逐项核对目录、安装、更新、本地包、卸载、账号和自定义 Agent 的可用能力；界面必须提前标明支持范围或提供真实可用路径，不能把后端拒绝当作安装失败 |

按 Windows 用户的一日工作流归并，当前未关闭项是：

| 使用时段 | 主要入口 | 仍需优先核对的问题 |
| --- | --- | --- |
| 早晨语音与信息查询 | ChatGPT/Codex 浏览器、Claude Desktop 音频、登录与代理 | `WIN-VOICE-01` 输入链缺失；`NET-17/18/20` 的 WebRTC、loopback 和 packet relay；锁屏/唤醒后的 proof、租约和出口 |
| 中午书籍、习题和图片 | 多 tab 上传、剪贴板、批量附件、下载和项目目录 | `WIN-FILE-01/02/06/08/09/12/13/14` 的累计字节、孤儿目录、批次失败、源身份和未确认回执；中文/Emoji/保留名及同尺寸替换 |
| 晚上编程与研究 | PowerShell/Claude CLI、Git、语言服务、浏览器编辑器、长时间终端 | `NET-16/19` 的子进程环境与代理出口；`WIN-PROC-01`、`WIN-DISPLAY-01` 的树级清理；`WIN-AGENT-01` 的 Agent 目录能力声明；`S-03/05/08` 的账号、终端和迟到输入归属 |
| 全天跨时段 | 代理切换、暂停恢复、崩溃、重启、多会话 | `WIN-LIFE-01/02/03`、`NET-04/05/07/12/14/15/20`；必须采集真实 Windows 的进程树、监听端口、DNS/IPv4/IPv6/UDP、WFP/packet 状态和文件 SHA-256 |

Windows/Debian 目标验收应记录两台机器上的目录字节量、文件 SHA-256、manifest、孤儿目录和进程状态。Windows 需要覆盖多 tab 大文件、没有 `.crdownload` 的分块写入、同尺寸恢复 mtime、重启清理、未 ack 源、中文/Emoji/保留名/重名。Debian 对照需要覆盖 runtime/uploads aggregate、desktop-downloads source、browser Downloads、host-to-guest 哈希和 partial retry。

项目删除也有相同的待核对模式。`internal/workbench/project_remove.go:97-105` 先完成删除和解绑，`ui/src/project-dialog.jsx:99-105` 及 `main.jsx:2741-2744` 随后的刷新失败仍可能把已完成删除显示成失败。需要把提交结果和刷新结果分开表达。

`F-02` 的历史快照大小在不同记录中出现 74,984 字节和 72,341 字节两个数值。应标为不同历史样本并绑定各自基线，当前 1 MiB 上限描述不能覆盖旧复现数字。

相近条目保留不同编号，因为触发条件不同。`S-49` 与 `S-52` 分别是打开失败和切换外部应用后的焦点丢失。`S-44`、`S-45`、`S-50` 分别是下载源身份、写入后登记失败和迟到查询覆盖。`S-24`、`S-46`、`S-49` 分别是迟到打开夺焦、恢复后列表失败和打开失败清除焦点。

## 后续顺序

先完成 `S-09`～`S-23` 的历史回填和两类问题的统一编号。随后冻结网络和沙盒边界策略，再对会话归属、停止树、文件完成状态和发布渠道做统一设计。用户体验细节放在这些状态不变量确定之后处理。每个实现项都要保留正常、失败、迟到回执和目标平台验收条件。

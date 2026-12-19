# Codex Cage Windows 施工与实机验收方案

日期：2026-12-19  
状态：施工前的目标机方案，不修改产品代码，不替代实机证据  
范围：Windows 11 主机 + Debian 13 客机为主路径，同时保留 Windows 11 客机的独立验收路径。Cloud Desktop 和 T3 Code 不在本轮施工范围内。

## 1. 目标和平台边界

Cage 的两个目标线在 Windows 方案中同等重要：

- **网络、IP、代理和沙盒边界**：客机数据面只能从当前有效的 Cage 出口发出。暂停、锁定、睡眠、重启、代理故障或代次变化不能留下可用的旧连接、监听器、凭据或进程。
- **人体工学和连续操作**：用户在 Firefox、Chromium、Codex、终端、编辑器、文件拖拽和语音之间切换时，当前窗口、当前 tab、输入焦点、可见状态和实际执行目标保持一致，长任务不会因切换画面而丢失或误投。

平台角色必须单独记录，不能把一个平台的结果推给另一个平台：

| 角色 | 责任 | 不能替代的证据 |
| --- | --- | --- |
| Windows 11 主机 | Hyper-V/虚拟机生命周期、Cage 控制面、主机代理 relay、文件和输入桥 | 不能证明 Debian 客机没有直接出口 |
| Debian 13 客机 | 浏览器、Codex、终端、项目文件和客机数据面 | 不能证明 Windows 主机的 WFP/WinHTTP/环境清理正确 |
| Windows 11 客机 | Windows 浏览器、音频、文件桥、进程和代理行为 | 不能用 Debian 结果替代 Windows 客机结果 |
| 外部观测点 | 代理服务端和受控公网测试端点 | 不能仅凭应用日志证明实际出网路径 |

主机控制面若有明确的维护出口，必须在策略中单独声明。控制面成功不能被写成客机隔离已成功。

## 2. 施工前置依赖

在任何运行时边界改动进入可合并状态前，准备并登记以下依赖。缺一项时只能做源码设计或静态审查，不能宣称目标机验收通过。

### 2.1 机器和权限

- Windows 11 Pro、Enterprise 或 Education x64，启用 Hyper-V，具备创建、暂停、恢复和销毁测试客机的管理员权限。
- 至少一台干净的 Debian 13 客机镜像，另备一台干净的 Windows 11 客机镜像。镜像版本、补丁级别、时区、语言、DPI、音频设备和网卡型号写入验收记录。
- Cage 的构建产物和调试日志可在三台机器上取得。测试账号、项目和代理凭据必须与真实生产账号隔离，严禁把真实 token、真实私人文件或真实登录 cookie 放入抓包材料。
- 记录主机、客机、Cage、浏览器和代理的版本，以及每次启动生成的 `environment_generation`、`connection_generation`、`network_generation`、`account_epoch` 和 `request_id`。

### 2.2 观测工具

Windows 主机和 Windows 客机准备：

- Wireshark/Npcap 或组织批准的等效抓包器，能够按接口区分主机控制面、客机虚拟交换机和 relay。
- Windows Filtering Platform 记录，`netsh trace` 或等效内核级出站记录，PowerShell 的接口、路由、DNS、TCP/UDP 连接和进程树快照。
- 能记录 Windows Job Object、子进程启动参数、环境变量、打开的 listener 和退出时间的脚本。
- 文件内容 SHA-256、文件大小、修改时间、Windows ACL、临时目录和孤儿文件扫描脚本。

Debian 客机准备：

- `tcpdump`/Wireshark、接口和路由快照、DNS 查询日志、连接和进程树记录。
- 记录文件 owner、mode、ACL、临时目录、剪贴板导入目录和 guest relay 日志。

代理服务端和外部观测点准备：

- 一个可审计的代理端点和一个受控公网回显端点。回显数据至少包含源地址、地址族、端口、代理连接 ID、时间和协议。
- 能区分 HTTP、HTTPS CONNECT、SOCKS、DNS、UDP/QUIC、WebRTC/ICE 的观测结果。测试端点不得把测试源地址、cookie 或 token 写入公共日志。

### 2.3 证据格式

每个动作记录：时间、操作者、平台、当前窗口/tab/pane、可见状态、实际目标、`owner`、代次字段、请求 ID、代理观测、文件 hash、最终状态和恢复动作。结果只允许 `confirmed`、`failed`、`cancelled` 或 `unknown`。丢失回执时必须写 `unknown`，禁止把日志推断成成功。

## 3. 施工顺序和批次闸门

下面是施工顺序，不是逐个入口的局部修补顺序。每个批次完成后先做静态审查和新故障注入，再进入下一批。旧测试不在本方案中重复运行。

### 批次 A：共享契约和持久状态

先落地并统一使用：

- `OperationContext`，包含环境、连接、操作、viewer、账号、项目、目标、owner 和 request 标识。
- `IntentState`，分离用户意图和外部观察结果，明确 `unknown`。
- generation/lease 校验，入口、执行副作用前和提交回执前都重新校验。
- Durable journal、版本、hash、`fsync`、原子发布和上一份备份。只在有效 lease、heartbeat 和正确 owner 下恢复运行对象。

此批次不能偷偷改变浏览器、代理或文件行为。它为后续批次提供兼容读取和清晰迁移记录。

### 批次 B：代理、IP、账号 epoch 和进程边界

- 统一 `EgressPolicy` 和 GateLifecycle，覆盖 host bootstrap、guest 出口、订阅、CONNECT、SOCKS、DNS、浏览器 packet、UDP/QUIC 和 relay。
- 暂停、锁定、撤销、renew 共享同一代次和 fail-closed 末端。旧连接、listener、queue、browser vault、native proof、terminal lease 和 guest process tree 必须排空或记为 `unknown`。
- 清洁子进程环境，只按 allowlist 注入代理配置。明确处理大小写代理变量、`ALL_PROXY`、`NO_PROXY`、PAC、WinHTTP 和凭据变量。
- Windows relay 的 adapter、Wintun ring、路由、DNS 或 heartbeat 任一失败都关闭 gate，切断旧长连接并记录原因。不能用 `--no-proxy-server`、清理环境变量或应用层日志作为隔离证明。
- 进程清理由 owner、启动 nonce 和 Job Object/进程组约束，不能用宽泛的进程名杀掉用户自己的浏览器或其他窗口。

### 批次 C：文件、剪贴板、Codex 会话和终端交付

- 文件操作使用 selection token、owner lease、stage、SHA-256、deliver、ack。finish、cancel、deliver、ack 串行化，源文件在回执不明时保留。
- Windows 文件发布使用受控临时目录、`FlushFileBuffers` 和 rename。Debian 导入目录使用受控 UID/组，禁止 world-readable 临时目录。
- `~/.codex`、roster、selected account、quota cache、guest launch manifest、session metadata 共用 account identity 和 epoch。已结束、非零退出、归档或被撤销的终端不可自动复活。
- 终端附件粘贴前校验 terminal、connection 和 target generation。写入失败只能返回 `failed` 或 `unknown`，不能显示“已插入”。

### 批次 D：人体工学和连续操作

- `FocusManager` 同时驱动 Firefox、Chromium、Codex、终端、编辑器、modal、弹窗和 RemoteView。视觉 active、后端 active 和输入目标必须同一 tab。
- 登录 popup 继承 login context，返回后恢复原触发按钮焦点。切换 pane 只改变 viewer generation，不能无故撤销仍需继续的上传、下载或浏览器长连接。
- 切换和停止时释放所有按下的键。旧 WebSocket、SSH、SSE 或 clipboard relay 不能接收新动作。失败界面提供明确的重试、返回或核对入口，不能后台抢焦点。
- 能力矩阵按 Windows host、Debian guest、Windows guest、connection 和 environment generation 返回 `supported`、`unsupported`、`pending-reboot` 或 `degraded`。不支持的入口不能显示成可点击的正常功能。

## 4. Windows 主机 + Debian 13 客机的实机验收顺序

每一阶段都先保存基线，再执行动作，再检查外部观测、Cage 记录和用户可见状态。任一阶段出现无法确认的副作用，停止推进并保留现场。

### 阶段 0：干净启动和基线

1. 关闭遗留的 Cage、浏览器、relay、代理和客机。记录 Windows 进程树、Job Object、监听器、虚拟网卡、路由、DNS、环境变量和文件 ACL。
2. 启动 Hyper-V 和 Debian 客机，启动 Cage。记录所有代次、gate 状态、owner、listener、代理连接 ID 和 guest 进程。
3. 在外部观测点验证当前允许的出口，分别保存 IPv4、IPv6、DNS 和 UDP/QUIC 基线。基线中不能出现未经声明的直接客机出口。

### 阶段 1：早晨登录、语音和 Firefox/Chromium

1. 以测试账号在 Firefox 完成登录，把 Firefox 作为需要账号的浏览器。确认登录 popup、回跳、当前 tab 和可见焦点一致。
2. 从 Cage 请求语音/音频工作流，核对麦克风、扬声器、音频设备选择、权限提示和恢复入口。记录 Windows 音频设备与 Debian guest 音频路径，不把“UI 播放”当成输出确认。
3. 打开 Chromium 进行无需账号的资料检索，再切回 Firefox。确认 Cage 不强行把账号任务跳到 Chromium，也不因切换重载 Firefox 或丢失当前页面。
4. 在切换期间抓包，确认两浏览器均走当前 EgressPolicy。登录凭据、浏览器 vault、代理环境和旧 account epoch 不得出现在另一浏览器或另一客机上下文中。

### 阶段 2：资料检索和长任务

1. Firefox、Chromium、Codex 浏览器视图之间来回切换，使用分屏、隐藏 pane、弹窗和新 tab。每次切换记录当前输入目标和 viewer generation。
2. 启动一个大下载、一个上传或长 SSE/WebSocket，再切换到其他 pane。确认非活动 pane 降低刷新而不丢失有效传输，且输入不会投递到隐藏目标。
3. 触发取消、网络抖动、代理刷新和页面关闭。外部事实未确认时显示 `unknown`，禁止自动重复上传或产生第二个文件。
4. 测试键盘焦点、全局快捷键、modal 关闭、返回原触发按钮和拖拽目标。观察真实操作者是否需要重复点击、等待无提示加载或寻找隐藏状态。

### 阶段 3：中午文件工作流

1. 从 Debian guest 和 Windows host 分别选择书籍、图片和大文件。验证选择窗口归属当前 owner，两个窗口并存时不会交错提交目录。
2. 执行拖拽、粘贴、下载另存、取消、重试、断线重连和跨窗口交付。每个阶段保存 source/destination hash、大小、ACL、owner lease 和 ack。
3. 注入迟到回执、磁盘空间不足、权限不足和目标窗口关闭。已交付的唯一副本不能因 cancel 被删除，未确认的交付不能显示成功。
4. 扫描 Windows 和 Debian 临时目录、clipboard import、宿主共享目录和 guest cache，确认 TTL、配额、ACL 和孤儿回收结果。

### 阶段 4：晚上编程和会话恢复

1. 在 Codex 中打开多个项目、终端、编辑器和浏览器任务，切换项目后新终端必须归属当前项目。记录 account epoch、project ID、terminal ID、owner 和 PTY/进程 nonce。
2. 运行生成大量文件的任务，期间切换 Firefox、Chromium、文件选择器和终端。确认文件、剪贴板、终端输入和浏览器导航不会跨 target 或跨 project。
3. 分别执行 stop、archive、reopen、非零退出、崩溃后恢复和正常关闭。已结束终端、非零退出任务和已撤销 lease 不得复活。
4. 关闭并重启 Cage，再重启 Debian 客机。只有持有有效 lease 和 heartbeat 的意图可恢复，其余显示明确状态或 `unknown`。

### 阶段 5：暂停、锁定、睡眠、恢复和主机关机

1. 在活动下载、上传、浏览器长连接和终端运行时手动暂停代理，随后刷新订阅。刷新只能更新节点，不能把用户暂停意图改成恢复联网。
2. 锁定账号，观察 account epoch 递增、gate 撤销、连接截止、凭据和 browser vault 清理、进程树回收。迟到回执不能重新打开旧网络或写回旧账号。
3. 让 Windows 主机睡眠、唤醒、重启和强制关闭 guest。确认旧 adapter、路由、relay、监听器、WebSocket、SSE 和终端进程在唤醒后不能继续发包。
4. 重新解锁时必须建立新 epoch、generation 和 lease。只允许新代次的请求，旧代次请求明确失败或 `unknown`。

### 阶段 6：长时和资源边界

连续进行多轮浏览器切换、项目切换、文件传输和会话创建，观察数小时内的进程、句柄、缓存、订阅节点、viewer/operation map、listener 和日志体积。不能用短时测试推断长时稳定性。发现无界增长时保留 heap/handle 证据和可复现步骤，不能通过临时重启掩盖。

## 5. 网络、IP 和代理抓包清单

每个地址族和协议都要在主机和客机分别采集。抓包过滤必须能回答“谁、从哪里、通过哪个 gate、到哪里、在什么 generation 下发出”。

### 5.1 目标地址和解析

- `127.0.0.0/8`、`::1`、link-local、RFC1918、CGNAT、metadata、文档网段、benchmark、Class-E 和未声明端口必须按策略拒绝。
- 测试域名解析到保留地址、DNS rebinding、重定向、CONNECT/SOCKS 二次目标和代理订阅 redirect。每一步重新走同一目标解析器和 EgressPolicy。
- 明确 IPv4、IPv6、UDP、QUIC、WebRTC/ICE 的允许策略。不能因 TCP 抓包正常而推断 UDP 或 IPv6 没有旁路。

### 5.2 代理和 relay 故障

分别注入代理节点失效、认证失败、Wintun ring 分配失败、adapter 重连失败、DNS/ACK 丢包、heartbeat 超时、gate lease 过期和 relay 进程崩溃。每次都应看到 gate 进入 fail-closed，旧连接截止，状态转为 `failed` 或 `unknown`，恢复只能用新 request/generation。

### 5.3 主机和客机环境

在 PowerShell、Git、npm、pip、gh、语言服务器、Firefox、Chromium 和 Codex 终端中检查代理相关环境和启动参数。宿主的大小写代理变量、`ALL_PROXY`、`NO_PROXY`、PAC、WinHTTP 或凭据变量不得绕开 Cage 的 allowlist。Debian guest 的 shell、systemd user service、浏览器和子进程同样检查。

### 5.4 控制面例外

主机控制面、客机数据面和维护下载分别标识 `connection_id`。控制面可以有明确的管理出口，但必须在报告中单列，不能把“主机能管理客机”写成“客机已经隔离”。

## 6. 人体工学连续流程记录

实机验收必须由一名真实操作者按顺序完成以下一日流程，不能只靠脚本点击：

1. 早晨在 Firefox 登录并使用语音，再用 Chromium 查无需登录的资料。
2. 中午在浏览器和 Codex 之间切换，读取书籍和图片，拖拽、粘贴、另存和取消大文件。
3. 晚上打开多个项目、终端、编辑器和浏览器任务，生成大量文件，停止、归档、恢复并继续工作。
4. 在每个阶段插入代理刷新、暂停、窗口切换、睡眠唤醒和断线重连。

每个动作都记录点击/键盘次数、等待时间、当前焦点、可见反馈、是否需要重新加载、是否发生后台抢焦点、是否误投到另一个窗口，以及失败后的恢复路径。体验问题即使没有网络旁路，也应登记为施工前必须处理的 U 条目。浏览器重新加载、长任务被切换打断、焦点落到隐藏 pane、拖拽目标不明确、重复提交和需要反复点击均不能以“机械点击成功”结案。

## 7. 没有目标机证据不得合并的源码改动

以下改动在 Windows 11 主机 + Debian 13 客机和 Windows 11 客机至少各有一次完整证据前，不得合并为已完成：

- `EgressPolicy`、netguard、DNS/redirect/CONNECT/SOCKS、IPv4/IPv6/UDP/WebRTC/QUIC 路径、代理订阅和 `GateLifecycle`。
- Wintun、Windows packet relay、虚拟网卡、路由、WFP/WinHTTP、adapter/heartbeat、暂停/锁定/renew/revoke 并发。
- 子进程清洁环境、Job Object/进程组回收、guest 进程树、旧连接和 listener 截止。
- Windows 文件 broker、共享目录、ACL、剪贴板 import、临时文件、`FlushFileBuffers`、rename、孤儿回收和大文件传输。
- Firefox/Chromium 登录 popup、WebView2/浏览器新窗口、账号 vault、音频/麦克风、浏览器认证 URL、代理环境继承。
- `FocusManager`、RemoteView、终端输入、拖拽/粘贴、切换 pane 对 operation lease 的影响、睡眠唤醒和重启恢复。
- capability matrix 中任何声称 Windows host、Debian guest 或 Windows guest 支持/不支持的能力。
- 账号 epoch、roster、quota、launch manifest、session recovery、terminal stop/archive/reopen 与跨窗口 owner lease。

只有不改变上述运行时边界的文档、纯类型定义或静态校验器改动，才可以在目标机证据前合并。即使是 UI 改动，只要改变了浏览器、文件、终端、代理或账号状态的时序，也归入目标机证据要求。

## 8. 回滚、证据和最终放行

- 每个施工批次使用 feature flag 或兼容路径，先验证回滚，再进入下一批。迁移失败保留上一份持久状态，禁止半迁移继续发起副作用。
- 任何副作用回执丢失、外部状态未知或抓包无法归属到当前 generation 时，保留现场和源文件，显示 `unknown`，禁止自动重试和“清理后当成功”。
- 证据层次必须同时包含源码静态审查、针对新契约的故障注入、Windows host + Debian guest 实机、Windows host + Windows guest 实机。少一层就保持 `unverified`，不能用旧测试或另一平台结果补齐。
- 独立评判组在每个批次结束时检查：所有问题是否映射到共享原语；旧代次是否无副作用；目标平台是否按本方案观察；用户可见结果是否与外部事实一致；是否出现新的网络/沙盒或人体工学问题。
- 最终放行需要所有 N、U、B 条目都有 owner、场景、证据和恢复动作，Windows 两条客机路径的网络和连续操作验收均通过，工作区干净，提交已推送。旧测试不重复运行，代码施工开始后只运行与新批次直接对应的新验证。

本文件只建立 Windows 施工和验收闸门。它没有声称当前源码已通过实机验收，也没有替代真实 Windows、Debian、代理服务端或外部抓包证据。

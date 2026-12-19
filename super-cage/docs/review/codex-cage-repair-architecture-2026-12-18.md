# GPT/Codex Cage 统一修复架构讨论稿

日期：2026-12-18
范围：GPT/Codex 工作流及其共用 Cage 基础设施
状态：只讨论架构，不修改产品代码

## 目标与分类

本轮问题按两条目标线归类。每条仍保持同等最高优先，分类只用于选择共享修复原语和验收方法。

- **代理、IP、网络与沙盒边界**：请求、凭据、进程、监听器、文件或账号状态可能越过预期的 host、guest、account、project 或 egress 边界。
- **人体工学与连续操作体验**：用户看到的状态、焦点、输入目标、操作顺序、恢复入口、等待反馈或长时性能不符合连续工作直觉。
- **交叉条目**：同时影响两条目标线，必须由同一设计和同一验收覆盖。典型场景包括账号锁与后台 job、浏览器切换与旧连接输入、文件交付与权限残留、代理暂停与用户可见状态、终端恢复与进程出口。

网络、账号锁撤销、Tailnet、代理和 guest 边界条目进入第一条线。浏览器与 Firefox 登录、Codex 会话和终端交互、焦点与快捷键、拖拽、下载、设置、时区语言和长时页面状态进入第二条线。文件权限、终端子进程、剪贴板、浏览器认证 URL 和账户状态同时标记为交叉条目。

## 共享修复原语

### 操作上下文

所有异步操作统一携带 `environment_generation`、`connection_generation`、`account_epoch`、`project_id`、`provider`、`target_id`、`intent_id`、`request_id` 和 `owner`。HTTP 入口、后台 job 和 guest 回执在排队后、执行副作用前、提交结果前都重新验证上下文。旧代次返回 `stale` 或 `unknown`，不能报告成功。

### 意图与观察状态

Terminal、browser tab、upload、download、native action、account mutation、proxy gate 和 job 都使用意图与观察状态分离的状态机。结果只能进入 `confirmed`、`failed`、`cancelled` 或 `unknown`。请求使用幂等键。持久状态写入使用临时文件、`fsync`、原子 rename 和保留备份。重启只恢复仍持有有效 lease 和 heartbeat 的运行意图。已关闭、归档、非零退出和已撤销对象不可被恢复逻辑复活。

### 代次与租约

环境停止、重启、账号锁、代理暂停、tab 关闭和连接重建会撤销对应旧 lease 并递增相应代次。普通 pane 隐藏或切换只递增 `viewer_generation`、降低刷新频率并保留仍需继续的传输；只有真正的 connection 重建、operation 取消或 target 变更才撤销副作用。输入、粘贴、上传完成、终端 stop、浏览器 activate 和 job 完成回执必须匹配正确层级的代次。切换时对所有按下的键发送 `keyUp`，旧 WebSocket、SSH 和 SSE 不能继续接收新动作。

## 代理、IP 与沙盒整合方案

所有 guest 数据流、代理订阅、重定向、CONNECT/SOCKS、DNS 解析、WebRTC 和 Windows packet relay 统一通过 `EgressPolicy`。地址解析和连接建立共用目标解析器，拒绝 loopback、RFC1918、link-local、CGNAT、metadata、RFC6890 特殊网段和未授权端口。主机控制面例外独立声明出口，不能继承 guest 隔离结论。

Gate 使用 `closed`、`opening`、`open`、`closing`、`paused` 和 `revoked` 状态与短 lease。pause、lock、revoke 和 renew 的并发路径必须 fail-closed。Windows relay 的 allocate、send、heartbeat 任一失败都关闭 gate 并切断旧连接。子进程环境使用清洁 allowlist，只注入 Cage 允许的代理变量，避免宿主的大小写代理、ALL_PROXY、NO_PROXY、PAC 或凭据变量改变出口。

账户锁必须同时撤销 browser vault、native proof、Tailnet listener、HTTP proxy、代理 job、终端输入和已有连接。解锁后建立新的 account epoch，旧 epoch 的回执一律无效。

## 人体工学与连续操作整合方案

浏览器、Firefox、ChatGPT Desktop、Codex 终端和编辑器共用 `FocusManager`。选择流程是 `request`、`activating`、`active` 或 `rollback`。视觉 active、后端 active、RemoteView 和输入目标必须指向同一 tab。登录 popup 继承 login context，job 的空 `previousID` 不得与空状态误判为相同任务。

全局快捷键先判断当前 terminal、browser、editor 和 modal 输入目标。Modal、设置、账号菜单和登录页在打开、取消、失败和关闭后恢复触发按钮焦点。全局偏好按 app 和 connection 隔离。非活动 pane 只保留下载、登录和必要状态的最小通道，避免旧画面抢焦点并持续消耗资源。

## 文件与终端交付

文件操作统一为 selection token、owner lease、stage、hash、deliver、ack。cancel 只能取消尚未交付阶段。finish、deliver、ack 与 cancel 按同一 lease 串行，跨窗口和跨 tab 只能有一个 owner。源文件身份至少包含 SHA-256、大小和版本 token。Windows 使用 temp、`FlushFileBuffers` 和 rename 发布最终文件。启动扫描孤儿目录、TTL 和全局字节配额。

剪贴板导入目录使用受控 ACL 或专用 group，只允许指定 guest UID 读取。终端附件在 paste 前检查 WebSocket、terminal generation 和 connection generation。粘贴失败返回 `unknown` 或可重试结果，不得报告路径已插入。

## 账号与 Codex 会话

默认 `~/.codex`、roster、selected account、quota cache、mobile pinned turn 和 guest launch manifest 共用 identity subject 与 account epoch。账号 mutation 在 operation lock 后二次验证。身份变化原子清除 quota、plan、email 和 selection。移除账号同时写入 guest schedule dirty marker，并由重试队列最终收敛。创建 placeholder、非零退出、archive、purge 和恢复都必须使用同一 session state machine，不能留下空 `TerminalID` 或复活已结束会话。

## 平台能力矩阵

Windows host、Debian guest 和 Windows guest 为每项能力提供 `supported`、`unsupported`、`pending-reboot` 和 `degraded` 状态。UI 与 API 使用同一能力声明。未支持的操作不显示可点击入口。时区、语言、音频、WebRTC、文件桥、终端、浏览器登录和代理模式都绑定 connection 与 environment generation。

## 实施依赖

1. 先实现操作上下文、状态机、generation/lease 和原子持久化。
2. 再实现 EgressPolicy、gate 状态机、账号 epoch 和锁撤销。
3. 然后接入 FocusManager、输入释放、文件事务和终端交付。
4. 最后接入 UI 文案、能力矩阵和长时缓存清理。

每个现有问题必须映射到至少一个共享原语。禁止在单个入口添加绕过共享层的局部修补。

## 独立反方验收

静态评判组检查每个副作用是否有上下文、lease 和提交门，每个错误路径是否有回滚或 unknown 状态。网络评判组注入私网和保留地址、DNS rebinding、IPv4、IPv6、UDP、代理暂停、账户锁、relay crash 和长连接。人体工学评判组按真实 Windows 一日流程操作登录、Firefox、Chromium、语音、书籍和图片拖拽、终端、编辑器、Codex stop/archive/reopen、切换、睡眠唤醒和恢复。故障组注入迟到回执、断线、重复请求、双窗口、磁盘满、进程崩溃和重启。

每个 N、U、B 条目都必须记录 source invariant、target scenario 和 observed evidence。源码静态检查只能证明路径和不变量，不能替代 Windows host、Debian guest 或 Windows guest 的目标证据。

进入产品修复前，独立组必须确认分类完整，且每个条目都映射到共享修复原语。修复完成后至少需要 source review、focused fault injection、Windows host 与 Debian guest 验收、Windows guest 验收四层证据。任意一层缺失时，条目保持 `unverified`。

任何未知副作用都不得自动重试，也不得报告成功。只有在副作用是否发生已经确认，或界面明确显示 `unknown` 并提供安全恢复路径时，独立组才可以通过该场景。

只有两条目标线的状态不变量、交叉条目和目标平台场景全部通过，且独立组确认没有新产生的同类问题，才进入发布验收。

# GPT/Codex Cage 修复方案反方辩论稿

日期：2026-12-18  
范围：代理、IP、沙盒边界与人体工学连续操作  
状态：修复前设计审查，只读，不修改产品代码，不重复既有测试

## 评判立场

统一修复架构可以作为讨论起点，但不能因为共享原语看起来完整，就把每个局部方案直接合并。反方的任务是主动构造“修好一个入口后打开另一条旁路”的情况。下面的每项风险都必须在设计阶段形成阻断条件、替代方案和可观察证据。任意一项没有满足时，相关实现不能进入产品代码。

这份文档补充统一修复架构、网络设计草案和独立评判记录。它不重新列举历史问题，而是专门检查拟议修复可能制造的第二类问题。

## 反方总原则

- 代理和沙盒的安全边界要在最终出口生效。用户体验保护的是正在进行的意图、文件和可恢复状态，不得把安全失败伪装成成功。
- 界面切换、短暂断线和后端回执丢失不能被等同为用户取消。安全资源可以立即失效，用户数据和可核对的操作状态必须保留。
- 任意外部副作用都要有请求身份、owner、generation、lease 和提交点。`unknown` 是一种真实结果，不能被快捷地变成 `failed` 或 `confirmed`。
- 反方阻断的是绕过共享层、跨身份混用、错误清理和错误输入目标。替代设计仍应让用户可以继续工作、恢复和核对，而不是只让系统拒绝更多操作。

## 逐项反方辩论

### 1. “遇到代理问题就允许直连”

**看似合理的方案**

代理故障时让浏览器、Codex 或下载器直接连接，或者只在调用 `DialContext` 前做一次目标检查。这样可以减少卡顿，也能让宿主控制面继续启动。

**隐藏回归**

- `net.Dialer`、订阅重定向、CONNECT、SOCKS、DNS、WebRTC、UDP、Windows packet relay 或子进程自己的网络栈可能绕过一次性检查。
- 首次域名解析通过检查后，重定向或第二次解析得到的私网、loopback、link-local、metadata 或未授权端口仍可能建立连接。
- 为了“保证可用”而加入的直连 fallback 会把暂停、账户锁和代理过期变成静默越界，用户看到的界面仍显示 Cage 已隔离。
- 把宿主 bootstrap、维护流量和 guest 数据流混成一个通道，会令控制面例外扩散到浏览器和文件任务。

**阻断条件**

- `guest_data`、`host_control`、`maintenance` 必须是不同的显式 route class。每类都要有独立 allowlist、`connection_id`、`environment_id`、`account_epoch` 和 network generation。
- 地址解析器、重定向链、代理握手、连接重试和最终发送边界必须调用同一个 `EgressPolicy`。检查初始 URL 或单个 `DialContext` 不得作为隔离证明。
- `paused`、`revoked`、lock 和 lease 失效时禁止任何自动直连。控制面例外只能使用声明过的目标，且不能继承 guest 的放行结果。
- 直连 fallback 直接阻断。若确实需要恢复，必须创建新 intent，由用户或明确的策略重新授权，并留下可审计记录。

**替代方案**

代理故障时关闭 guest 数据 gate，保留可见的失败或 `unknown` 状态。允许 host control 在自己的 allowlist 内继续完成清理或恢复。代理恢复后用新 connection generation 重建，不复用旧连接和旧浏览器 socket。

### 2. “任何不确定都立即 fail-closed 并清空现场”

**看似合理的方案**

只要心跳丢失、刷新超时、窗口隐藏或 gate 状态不明，就关闭所有连接、杀掉浏览器和终端，删除临时文件。这样可以避免泄露。

**隐藏回归**

- 普通 pane 切换会取消长上传、下载、语音或编辑任务，用户失去一整天的工作并倾向于重复点击。
- 断线时删除唯一文件会把安全处置变成数据丢失。用户无法判断文件是否已经到达消费端。
- 频繁关闭和重建会产生重复登录、重复发送、重复上传，体验变差，且无法区分旧副作用。
- 反复触发 fail-closed 可能诱发开发者加入危险的全局直连或“忽略错误”开关。

**阻断条件**

- fail-closed 只约束新的 egress 和新的副作用。它不能自动改变用户的 operation intent，也不能在未确认消费结果时删除源数据。
- 隐藏或切换 pane 只改变 `viewer_generation` 和刷新策略。连接重建、账户锁、环境停止和明确取消才撤销相应 operation lease。
- 外部事实不明时保留 `unknown`、原始 manifest、源文件和可见的恢复入口。安全 gate 可以关闭，状态不能被伪造为完成或失败。
- 清理动作必须区分 drain、revoke 和 destructive cleanup。后者需要 owner、lease、消费确认和恢复日志。

**替代方案**

使用分层代次和分层租约。安全路径先关闭 egress，再保留可核对的传输和查看状态。后台任务继续占有 operation lease，但不能在旧 connection 或旧 target 上执行交付。用户回到 pane 后看到真实进度、`unknown` 或明确的重试入口。

### 3. “切换 pane 就递增一个 generation，旧任务全部取消”

**看似合理的方案**

所有操作共用一个 generation。用户离开 Firefox 或终端时，旧 generation 失效，能够简单防止迟到回执写入错误窗口。

**隐藏回归**

- 下载或上传仍在进行时，离开 pane 会取消传输，重新进入时又生成重复任务。
- 传输已经完成但交付目标暂时不可见时，结果被当作失败，文件或登录状态不再可恢复。
- 如果为了保留长任务而完全不检查 target，迟到的粘贴、拖放或终端输入可能进入另一个 pane。
- 两个 split pane 同时存在时，一个全局 generation 让合法任务互相撤销。

**阻断条件**

- 至少分开 `environment_generation`、`connection_generation`、`account_epoch`、`operation_generation`、`viewer_generation` 和 `target_generation`。
- 传输 lease 与交付 lease 分离。传输可以在 pane 隐藏后继续，交付、粘贴、拖放和激活必须在副作用前重新核对 target、几何信息、输入目标和 connection generation。
- 旧 target 只能得到 `stale_target` 或 `unknown`，不能静默改投当前 pane。UI 要显示“传输完成，等待目标”之类的真实状态。
- 切换时发送必要的 `keyUp`，旧 WebSocket、SSH、SSE 和输入队列不得继续接收新动作。

**替代方案**

让后台 operation 由 owner lease 持有，viewer 只订阅其摘要。重新选择 pane 时，用户明确选择交付目标。若目标已关闭，保留文件和操作记录，等待恢复或由用户取消，不自动猜测。

### 4. “按邮箱或 subject 合并账号”

**看似合理的方案**

默认 `~/.codex`、roster、浏览器登录和移动端状态只要邮箱或 subject 相同，就视为同一个账号。这样可以去掉重复登录和 quota cache。

**隐藏回归**

- 同一邮箱在不同 provider、组织、登录来源或 `CODEX_HOME` 下可能拥有不同权限、额度和项目。
- 旧账号的 browser vault、proxy job、terminal lease、mobile pinned turn 或 guest launch manifest 可能被新账号继承。
- 账号切换后旧窗口仍能用被合并的缓存执行请求，产生越权和审计混淆。
- 删除一个来源会误删另一个来源的 roster 或 quota，用户无法恢复。

**阻断条件**

- 身份至少保留 source、`CODEX_HOME`、provider、account ID、subject、project/session 归属、mobile pinned turn、guest launch manifest 和 quota cache。默认 `~/.codex` 与 roster 不能仅凭邮箱合并。
- Canonical identity 只能在同一环境和同一来源范围内确认。UI 必须显示实际选择的来源和账号，不得只显示一串邮箱。
- account lock、logout、换号和解锁都递增 `account_epoch`，撤销旧账号的 browser vault、native proof、proxy job、listener、terminal input 和连接。
- 迟到的旧 epoch 回执只能变为 `stale` 或 `unknown`，不能写入新账号状态。

**替代方案**

使用显式的 account record 和 source-aware roster。用户首次合并时要求一次可见的迁移动作，迁移前保留两个来源的可恢复快照。缓存键至少包含环境、来源、provider、account ID、subject 和 epoch。

### 5. “TTL 到期就删除文件 lease 对应的文件”

**看似合理的方案**

为避免敏感文件残留，租约到期、取消或进程崩溃时立即删除 staging、source 和 delivery 文件。

**隐藏回归**

- 消费端仍在读取时，删除会产生截断文件或 Windows sharing violation。用户看到“已发送”但另一端拿到半个文件。
- 回执丢失时无法区分“未交付”和“已交付后回执丢失”，删除唯一副本会阻止安全核对和恢复。
- owner 崩溃后没有 transfer/recovery owner，旧文件永久泄露，或者清理任务误删另一个 owner 的同名文件。
- 同大小同秒修改时间的替换文件可能被错误复用，用户得到旧内容。

**阻断条件**

- stage、hash、deliver、ack 是分开的状态。source lease、delivery lease 和 reader lease 不能混成一个 TTL。
- 只有在消费端确认、没有活跃 reader、没有 pending ack 且 owner 已完成交接后才能删除唯一副本。`unknown` 保留 source 和 manifest。
- lease 必须绑定 owner token、request ID、内容 hash、大小、版本 token 和 account/environment scope。路径和 PID 不能作为身份。
- Windows 发布使用临时文件、`FlushFileBuffers` 和原子 rename。恢复扫描需要校验 hash、owner、generation 和 ACL。

**替代方案**

采用“保留、核对、再回收”的回收策略。超时先标记 orphan 并降低可见性，等待可证明的 reader/ack 结束。拥有者崩溃时转移 recovery lease，无法确认时保留到受控配额上限并明确提示。

### 6. “用 process tree kill 清理 Windows”

**看似合理的方案**

账户锁、代理暂停或 browser relay 出错时调用 `taskkill /T`、按 PID 杀树或终止所有同名进程。实现简单且看似能阻止泄露。

**隐藏回归**

- PID 可能已经复用，旧 PID 终止了新的浏览器、Codex GUI 或其他用户进程。
- viewer relay、浏览器本体、下载器、共享服务可能不在同一树，杀树既会误杀用户窗口，也会留下仍可联网的子进程。
- 仅杀主进程可能留下 helper、socket、Wintun 进程或脚本子孙，代理和文件写入仍在继续。
- 粗略清理会破坏用户未保存的编辑内容，并使下次恢复流程无法判断外部副作用。

**阻断条件**

- 每个 Cage 启动的外部进程携带 owner token、startup nonce、environment/connection generation、listener identity 和明确的 executable identity。
- Windows 使用 Job Object 或等价的受控进程组。viewer relay 与浏览器本体分组，不能把用户浏览器作为 relay 的子孙随意终止。
- 清理先 drain，再核对 nonce、owner、可执行文件路径和命令行，最后只终止拥有的 Job Object。禁止按名称或裸 PID 扫杀。
- 终止后要验证 listener、handle、adapter、子孙进程和文件写入已停止。无法确认时进入 `unknown`，不能把清理报告成完成。

**替代方案**

为 relay、browser、terminal 和 transfer worker 建立独立 supervisor。每个 supervisor 只管理自己的 Job Object，并向统一 journal 写入启动、drain、终止和核验结果。用户浏览器需要关闭时，必须有显式的用户操作或独立策略授权。

### 7. “未知状态自动重试”

**看似合理的方案**

请求超时或连接断开时自动重发 stop、archive、upload、navigate、paste、account mutation 或 proxy operation，尽快把界面恢复成成功。

**隐藏回归**

- stop、archive、paste、账号变更或文件交付可能已经发生，再试一次会重复副作用或作用于新 target。
- 导航、上传和拖放的迟到回执可能来自旧 connection。自动重试会在新页面或新账号上产生第二份结果。
- 失败提示被隐藏，用户会继续点击，形成多个未关联的 request ID。
- “幂等”只在服务端真正实现 request key、提交点和过期策略时成立，不能由客户端猜测。

**阻断条件**

- `unknown` 只允许查询、reconcile、状态探针和安全的读操作。任何非幂等副作用禁止自动重试。
- 每类操作必须定义提交点、幂等键、外部核对方式和人工恢复入口。即使声称幂等，也要在服务端校验 request ID、owner、account epoch 和 target generation。
- 用户界面明确显示未确认，不把超时改成失败或成功。用户选择重试时创建新的 intent，并保留旧 intent 的关系。
- 旧回执只能更新对应 operation journal，不能直接改写当前 UI 或新账号状态。

**替代方案**

先查询外部事实，再决定继续、取消或人工确认。对于可证明未提交的动作，使用新 request ID 重试。对于已经可能提交的动作，等待 reconcile 或让用户选择恢复，避免重复 side effect。

### 8. “用一个全局 FocusManager 统一抢焦点”

**看似合理的方案**

Firefox、Chromium、Codex、终端、编辑器和登录 popup 共用一个全局锁。任何后台任务完成后立即把焦点切回自己的 pane，从而保证输入不会落错地方。

**隐藏回归**

- 下载、登录或后台回执会抢走用户正在输入的终端、编辑器或浏览器焦点。
- split panes、多个窗口和 modal 需要并行合法目标，一个全局锁会把后一个操作误判为冲突或静默夺焦。
- 登录 popup 返回后未恢复触发按钮，键盘输入落入错误页面。视觉 active、后端 active 和实际 OS input target 可能分裂。
- 旧 pane 的异步完成回调可能在用户已经切换后激活它，造成点击和快捷键的错误执行。

**阻断条件**

- FocusManager 使用 owner-scoped focus ticket、pane ID、window ID、target generation 和明确的 `request`、`activating`、`active`、`rollback` 状态。它不是全局单一输入锁。
- 后台完成事件默认不能抢焦点。只有用户明确的激活动作或等待中的目标交付获得输入优先权。必要时用非夺焦提示显示完成。
- modal、设置、账号菜单、登录 popup 的打开、取消、失败和关闭都恢复触发按钮或原始 target。切换时旧 target 的键盘状态要清理。
- 视觉 active、后端 active、RemoteView 和 OS input target 必须在提交点重新核对。任何分裂都返回 `stale_target`，不能把输入转发到当前看似方便的 pane。

**替代方案**

让每个 pane 保持自己的 focus ticket，由一个协调器只做冲突检测和状态展示。后台操作发布摘要事件，用户通过明确操作进入目标 pane。目标消失时保留任务和结果，不自动替换目标。

## 额外的交叉阻断

### 能力矩阵不能成为陈旧缓存

Windows host、Debian guest、Windows guest、Firefox、Chromium、音频、WebRTC、文件桥和代理模式的能力声明必须绑定 connection/environment generation。连接重建后旧的 `supported` 不能继续驱动按钮。`pending-reboot`、`degraded` 和 `unsupported` 需要不同的恢复入口，不能都显示成可点击成功路径。

### 多文件状态不能假装成单文件事务

`temp + fsync + rename` 只保证单个文件替换。manifest、roster、launch.json、tailnet key、proxy state、session metadata 和 Windows 状态跨文件更新时，必须有 durable journal、版本号和恢复顺序。不能在 UI 已显示新账号时仍让旧代理或旧 guest manifest 运行。

### 安全清理不能吞掉用户证据

日志、manifest、hash、owner、nonce 和 unknown 记录是恢复及审计所需的证据。清理敏感值时只清理凭据内容，不得删除能够证明副作用是否发生的元数据。错误路径至少保留 request ID、epoch、generation、目标和结果状态。

## 进入实现前的阻断清单

- 每个 active issue 都有唯一共享原语、owner、跨边界标签和目标平台场景。
- 任何 egress 路径都能证明最终 gate、地址解析、重定向、代理握手和 packet 边界使用同一策略。
- pane 隐藏不会取消仍需继续的 operation，target 变更又能阻断旧输入和交付。
- 账号身份不会按邮箱或 subject 粗暴合并，旧 epoch 的连接和缓存无法写入新状态。
- 文件删除需要 ack、reader、owner transfer 和内容身份，unknown 保留可核对副本。
- Windows 清理使用 owner、nonce、Job Object 或等价 supervisor，不使用裸 PID、同名扫杀或无界 process tree kill。
- unknown 没有自动的非幂等副作用重试，界面提供 reconcile 或明确恢复动作。
- FocusManager 不会让后台事件抢焦点，split pane 和 popup 返回路径保持目标一致。
- 独立反方先审查这些阻断条件，再审查具体代码。若实现引入任何直连 fallback、全局 generation、邮箱合并、TTL 强删、广泛杀进程、unknown 重试或全局夺焦，应直接退回方案讨论。

## 反方结论

当前修复方向只有在以上阻断条件全部写进设计和实现门槛后才可继续。最危险的错误不是漏掉一个 UI 提示，而是用一个“统一快捷修复”破坏原本仍然安全或仍然可恢复的状态。代理安全需要在最终出口 fail-closed，人体工学需要保留用户意图和上下文，两者必须由分层 generation、owner lease、明确提交点和可见 `unknown` 同时保证。

因此本轮反方结论是**有条件通过进入方案细化，未通过直接改代码**。后续每个修复方案都必须先回答四个问题。它改变了哪个状态不变量，哪些副作用会受到影响，如何证明旧状态不会越界，失败或未知时用户怎样继续工作。没有完整答案的方案保持阻断。

## 第二轮交叉场景辩论

下面的场景把多个“看起来安全”的改动同时打开，检验它们组合后是否会产生新问题。它们是静态设计检查，不代表已经在 Windows 或 Debian 客机上完成运行验收。

### 场景 A：代理节点刷新遇到 Firefox 下载和终端长任务

如果刷新代理时直接复用现有 gate 的关闭路径，旧连接会被撤销，正在运行的浏览器下载、终端 Git 拉取和语音流同时断开。安全上不能让旧连接继续联网，但用户也不能被迫重新提交每个任务。

当前 gate 的转换会先递增 epoch，再在解锁后关闭登记的连接。这种顺序适合撤销出口，不能直接当作“所有 operation 都取消”的通用语义。方案必须把 connection revoke、operation drain 和 viewer refresh 分成三层。下载或上传进入 `unknown` 时保留 source lease 和任务记录，Firefox 的显示流可以在新 connection generation 下重新建立。任何自动重建都只能恢复查看和查询，不能自动重复上传、提交表单或发送消息。

### 场景 B：DNS 的安全重试被误用到外部副作用

DoH 查询是读操作，使用同一代理传输并在总 deadline 内进行有限重试，可以减少瞬时 EOF 的误报。这个实现模式不能复制给上传、停止、归档、粘贴或账号变更。DNS 的 response ID、响应格式和 query 内容可以核对，外部副作用通常没有同等级别的确认。

设计评审必须把“读操作重试”和“副作用 reconcile”写成两个不同的策略类型。评审看到一个通用 `retry()` 或 `retryable` 字段时应直接要求拆分，避免未来开发者把 DNS 的三次重试套在文件交付或代理节点切换上。

### 场景 C：Windows PID 记录与进程组修复相互矛盾

现有运行记录包含 PID、启动时间、配置指纹和可选 Job ID，启动时间比较能够降低 PID 复用误杀风险。若修复方案为了清理子进程而改成“按同名进程全部杀掉”，就会丢失这层保护。反过来，若只保留 PID 和启动时间，又可能留下未登记的 relay helper、socket listener 或子孙进程。

实现应把现有 `ProcessStartMatches` 作为最小核验，不应把它当作完整 owner。新增的 supervisor 必须继续核对 executable identity、owner token、startup nonce、Job Object 和 listener identity。旧记录无法提供这些字段时只能进入受限的“不可安全自动清理”状态，不能借兼容读取路径扩大杀进程范围。

### 场景 D：Firefox 独立服务与全局焦点恢复

独立 Firefox 使用独立用户、systemd service、return socket 和登录 popup 回调。全局 FocusManager 若把回调看成“后台完成就抢焦点”，会在用户使用 Chromium、终端或编辑器时突然切回 Firefox。若进程清理把 return helper 与浏览器本体视为一个树，又会破坏登录完成后的回跳。

焦点票据必须携带 login context、popup ID、触发按钮 target 和 pane ID。回调只更新登录状态或发出非夺焦通知。只有用户点击“返回登录页”或同等显式动作才取得输入焦点。Firefox service 的停止、重启和 callback helper 的回收也要有独立 owner，不能用通用 browser cleanup 处理。

### 场景 E：账号锁、文件交付和后台 job 同时发生

账号锁通常会撤销 browser vault、proxy job、terminal lease 和连接。如果后台下载已经把文件交付到 guest，但回执在锁操作期间丢失，清理逻辑不能因为旧 account epoch 而删除唯一 source，也不能把回执写入新账号。

正确顺序是先递增 account epoch，阻止旧 epoch 的新副作用，再把在途 operation 标记为 drain 或 unknown。交付 manifest 保留原 account ID、project/session、owner、hash 和 target generation。核对结果可以写入审计 journal，但不得更新新账号的 UI 状态。用户重新解锁后可以选择核对和继续，不能由恢复逻辑自动把旧账号任务迁移过去。

### 场景 F：pane 切换、文件 lease 和焦点回执同时迟到

用户从 Firefox pane 切到终端 pane 时，后台下载完成回执、拖放请求和键盘释放事件可能以任意顺序到达。若回执只检查一个全局 generation，它可能把文件路径贴入终端，或把旧 pane 重新激活。若所有状态都立即取消，用户又失去已经完成的下载。

完成回执要先写入 operation journal，再由 delivery lease 检查 target、focus ticket、connection generation 和当前可见状态。目标失效时只保存“已完成，等待交付”，不自动粘贴、不自动拖放、不夺焦。旧 pane 的 pending `keyUp` 必须完成，避免切换后出现按键粘滞。

### 场景 G：能力矩阵更新触发大范围重载

代理或 guest 连接重建后，能力矩阵会从 `supported` 变成 `pending-reboot` 或 `degraded`。如果 UI 以能力变化为理由重新挂载整个工作台，所有 pane、焦点票据和长任务的 viewer generation 都会被清空。若 UI 不刷新，又会继续显示旧的 Firefox、音频或文件按钮。

能力快照应当绑定 connection/environment generation，但更新只影响受影响的操作入口。长任务状态和 operation lease 不能随组件重载丢失。新能力尚未确认时，按钮显示明确的等待或恢复动作，不能把旧 `supported` 当作继续执行的许可。

### 场景 H：状态文件原子替换与外部过程实际状态分裂

配置和 manifest 使用临时文件、`fsync` 和原子 rename 可以避免单文件半写，但无法让已启动的代理、guest、浏览器和远程 job 同时切换。若 UI 先显示新账号或新节点，后台过程仍使用旧配置，就会出现可见状态和真实出口分裂。

跨边界改动必须有 journal 记录准备、外部 apply、确认或 unknown。只有外部观察达到新目标后，UI 才提交 observed state。apply 失败时不能假装回滚已经发生的网络或浏览器副作用。无法核对时保留旧记录和恢复入口，禁止覆盖掉最后一个可用配置。

## 方案辩论时必须提出的反例

每份具体修复方案提交时，作者必须主动回答下列反例，而不是只展示正常路径。

| 反例 | 要求的答案 |
| --- | --- |
| 代理在 CONNECT 已发送后断线 | 哪个 commit point 记录外部事实，如何避免重复连接，用户如何核对 |
| pane 隐藏时长任务完成 | 文件在哪里，谁持有 delivery lease，如何避免后台夺焦 |
| 账号锁与旧回执并发 | 旧 epoch 如何被拒绝，审计记录怎样保留，新账号怎样不被污染 |
| 文件消费端已读但 ack 丢失 | 是否保留 source，如何证明可以回收，用户怎样恢复 |
| Windows PID 已复用 | 哪些身份字段能阻断误杀，缺字段时采取什么安全动作 |
| stop 或 archive 返回 unknown | 是否只 reconcile，如何避免再次产生不可逆副作用 |
| Firefox popup 回跳时用户正在终端输入 | 谁拥有 focus ticket，如何恢复触发按钮，是否禁止后台夺焦 |
| 能力从 supported 变成 degraded | 哪个按钮被禁用，已有任务和 pane 状态是否保留 |

如果回答只是“关闭全部资源后重试”，则没有处理用户意图和未知外部事实，方案应退回。

## 反方第二轮结论

现有代码和文档已经包含一些有价值的安全基线，例如代理连接没有直接 fallback、gate epoch 在关闭连接前失效、进程记录保存启动时间、作业文档要求先核对 `outcome_unknown`。这些基线不能被新的“统一管理器”简化掉。后续实现评审应把现有基线列为不可回退的不变量，再讨论增加的上下文、租约和焦点协调。

第二轮仍然支持进入方案细化，仍然不支持直接修改产品代码。只有当每个交叉场景都能说明安全出口、用户意图、外部提交点、恢复证据和目标焦点如何同时成立，才可将设计转成实现任务。

## 现有界面安全护栏不能被新管理器覆盖

静态阅读当前界面可以看到已有的局部护栏。`ui/src/main.jsx` 保存 `activeRef` 和 `desktopFocusRevision`，浏览器激活请求返回后只有在 tab ID 和 revision 仍匹配时才提交 active 状态并调用 remote focus。`ui/src/remote-input.js` 在剪贴板、caret、IME 和粘贴路径反复核对 `isActive`、target ID、copy context、文档可见性和窗口焦点，失焦时释放按下的远程键。

这些检查不是可以被一个新的全局 FocusManager 删除的重复代码。它们分别防止以下竞态。

- 用户切换 pane 后，旧的 `/browser/activate` 回执才到达。
- 复制或图片传输在新 tab 上返回，旧 tab 的 context 仍然存在。
- 原生 IME 在 WebView 和本机编辑器之间切换时，DOM blur 与真实输入目标暂时不同步。
- 浏览器下载通知、登录回跳和设置页回调在用户正在终端输入时尝试聚焦。

新的协调层应当成为这些局部护栏之上的 owner/target 记录，而不是替换它们。它需要把 focus ticket 传到现有 `select`、`remote-input`、浏览器激活和 modal 恢复路径。若任一旧检查被移除，必须给出等价的服务端或客户端证明。若全局协调器和局部 `requestAnimationFrame` 同时调用 `.focus()`，必须定义一个提交顺序和取消关系，防止后到的旧回调重新夺焦。

同理，现有入口会在应用启动时清除 `AGENT_VM_UNSAFE_OPEN_NETWORK` 等继承环境变量。任何修复方案都不得把“代理直连调试开关”重新传入 guest、浏览器或后台服务。需要诊断时应使用单独、显式且可审计的 host-control context，不得把 unsafe 变量当作普通配置。

## 第三轮反方判定

这轮静态补充没有发现可以安全地用单个全局开关解决的交叉问题。当前代码的局部 generation、context 和 focus checks 应当成为修复方案的输入条件。反方建议把“保留已有护栏”列为每个改动的 review checklist，并要求 changed-path map 证明新管理器没有绕过旧入口的 target、revision、visibility 和 key release 检查。

## 网络边界的额外反方条件

### Gate epoch 不能替代 account epoch

当前 gate 自己维护连接 epoch，gate record 还使用 run ID 和受保护的本机控制 socket。这个 epoch 只能证明某个 gate 运行实例仍然有效，不能证明账号、项目或 provider 仍然相同。账号锁定后，任何 `renew`、`proxy-revision` 或新连接都必须同时核对 account epoch。不能把 gate 的 run ID 当成账号身份，也不能让一个仍然有效的 gate lease 为新账号继承旧浏览器或旧 job。

建议把 gate context 明确扩展为 `{run_id, connection_id, account_epoch, environment_generation, network_generation}`。锁定流程先使 account epoch 失效，再调用 gate close。任何并发 renew 在入口和提交点都必须看到新 epoch，否则即使 gate 自己的 epoch 没有过期，也只能返回 `stale_account`。

### 原子 rename 不能被当作崩溃持久化证明

网络门槛控制记录、代理配置、manifest 和 roster 使用临时文件再 rename，可以避免读到半个 JSON，但如果没有文件和目录同步，断电或宿主崩溃后仍可能出现旧文件、新 UI 和运行中旧代理三者不一致。设计应把 journal、版本、外部观察和恢复顺序绑定起来，不能只增加一个 `fsync` 就宣称跨文件事务完成。

### 明确的本地访问能力不能被全局规则误伤

现有网络策略允许用户显式配置本机 Ollama、实验室地址或其他特定私网服务。反方不主张把所有 RFC1918 或 loopback 永远放行，也不主张把用户已授权的本地能力偷偷改成公网代理。新的 `EgressPolicy` 应把 `guest_public`、`user_local_capability`、`host_control` 和 `maintenance` 分开。每个本地例外必须绑定具体地址、端口、账号和项目，并在 UI 中明确显示。否则“全局拒绝私网”会破坏用户主动选择的开发工作流，而“全局允许私网”又会把意外请求带回宿主。

### IPv4-only 的现状不能被隐式扩大

当前 guest TCP 和 DoH 走受控代理，IPv6 literal、UDP 和 ICMP 会被 gate 拒绝，DNS 对 AAAA 查询返回空结果。这是一个明确的安全边界，也造成浏览器对 IPv6-only 站点的可见失败。修复体验时不能为了“网站更快打开”而自动启用主机 IPv6、QUIC 或 WebRTC。若将来支持这些协议，必须为每个协议增加独立 packet 边界、DNS 记录核对、代理出口和 revocation 证据。没有这些证据时，继续保持失败并给出可理解的提示。

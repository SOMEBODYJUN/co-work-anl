# GPT/Codex Cage 统筹修复顺序与独立评审辩论稿

日期：2026-12-18
范围：当前 GPT/Codex Cage active issue，覆盖 Windows host、Debian guest、Windows guest，以及 Windows 用户在 Firefox、Chromium、ChatGPT、Codex、终端、编辑器和文件操作之间的连续工作流。
状态：只讨论实施顺序与评审门槛，未修改产品代码，未重跑旧测试。

## 结论先行

当前不采用“修一个 issue，立即跑一组旧测试，再继续下一个”的碎片化方式。完整逐条分母和 canonical owner 以 [codex-cage-issue-map-complete-2026-12-18.md](./codex-cage-issue-map-complete-2026-12-18.md) 为准。本文件把每一行映射归入共享根因和实施批次。每行仍必须保留自己的 source invariant、target scenario、observed evidence、failure result 和 owner scope。

原因是这些问题共享同一组异步状态。`environment_generation`、`connection_generation`、`operation_generation`、`viewer_generation`、`account_epoch`、owner lease 和 durable journal 只要改动一层，浏览器、终端、代理、账号、文件和 UI 都可能同时改变行为。单 issue 的绿色结果不能证明交叉路径安全，也不能证明 Windows 上的连续操作符合直觉。

本次推进顺序采用以下规则。

1. 先冻结分母和共享不变量，任何漏列、重复 owner 或把 O 范围外问题混入修复计划都会阻断。
2. 先落地可被所有入口复用的状态原语，再接入安全边界，再接入持久化、文件交付和用户界面。
3. 每一批由同一根因的一组 issue 共同评审。批内只做必要的聚焦故障注入，不重跑已经通过且没有经过该批变更路径的旧测试。
4. 任何迟到、断线、锁定、重启、重复提交或宿客回执无法确认的副作用都进入 `unknown`，不得自动重试或显示成功。
5. 只有独立反方组确认一批不会制造新的 N、U、B 问题，下一批才可开始。

## 候选顺序的反方辩论

设计组讨论了四种顺序。这里的选择依据是共享状态依赖和最坏副作用，而不是旧台账出现的先后。

| 候选顺序 | 支持理由 | 反方问题 | 决议 |
| --- | --- | --- | --- |
| 按台账编号逐条修 | 容易分派和汇报 | 相邻编号不代表共享根因，旧代次、账号锁和文件交付会在多个入口重复实现 | 否决 |
| 先做 UI/人体工学 | Windows 用户可以较早看到变化 | UI 会把未确认的 gate、账号和文件状态显示成成功，后续安全修复又会推翻输入、焦点和恢复语义 | 否决 |
| 先做网络 gate，再各自修入口 | 先降低出口泄露风险 | 没有统一 operation context 和 account epoch，gate 仍会被旧请求、旧连接和旧进程绕过 | 只接受为批次 2，前面必须有批次 1 |
| 共享契约 → 出口/账号 → 持久化/会话 → 文件交付 → 焦点/能力 → 跨批整合 | 先固定代次、lease、unknown 和提交点，再让各入口复用 | 前置设计较多，需要反方先审接口而不是等待局部绿色测试 | 采用 |

这个决议也解释了为什么批次 1 不以“修好某一个 issue”为完成条件。它的完成条件是所有副作用入口都能表达同一套上下文和结果状态。批次 2 至 5 再以共享 owner 统筹 issue，批次 6 检查跨 owner 的组合副作用。

## 统一的 issue 证据链

每个 active issue 必须沿同一条链记录，不能只写一个修复动作。

| 链接位置 | 必须回答的问题 | 允许的证据 |
| --- | --- | --- |
| 根因 | 哪个状态不变量被破坏，谁能写入这个状态，哪个代次或 lease 没有被检查 | 源码调用图、状态转移、并发时序、现有审查坐标 |
| 改动模块 | 哪个共享原语负责收紧不变量，哪些入口只负责接线 | 变更文件清单、owner 唯一性检查、接口契约 |
| 依赖 | 该模块依赖哪一个 generation、account epoch、journal、进程 owner 或能力声明 | 依赖图、初始化和关闭顺序、失败回滚路径 |
| 回归场景 | Windows host、Debian guest、Windows guest 的正常和失败路径是什么，用户怎样从 Firefox/Chromium/终端/编辑器切换 | 新故障注入、跨窗口、睡眠唤醒、重启、代理暂停、账号锁、磁盘满、输入切换 |
| 验证证据 | 怎样证明副作用确实发生、未发生或明确未知，怎样证明没有同类新问题 | source review、focused fault injection、目标平台观察、独立反方签字 |

完整 mapping 中的每一个 issue 都要绑定到下面某一个 canonical owner。若一行不能绑定到共享 owner，保持阻断，不允许新增局部补丁。

## Owner 到实施批次的归属

下表覆盖完整 mapping 中出现的 active owner。覆盖行数按所列共享原语统计，交叉 owner 可能在多个行重复计数，具体 ID 仍以完整 mapping 为准。`HistoricalIndex` 仅保留历史可追溯性，不进入产品修复批次。

| canonical owner | 覆盖行数（交叉可重复） | 主要根因 | 计划批次 |
| --- | ---: | --- | --- |
| `OperationContext`、`GenerationLease`、`IntentState` | 46 | 迟到回执、旧代次写入、desired 与 observed 分裂 | 1，贯穿所有批次 |
| `EgressPolicy`、`GateLifecycle` | 28 | 出口目标解析分散，pause、lock、renew 和 relay 竞态可能 fail-open | 2 |
| `AccountManager`、`CodexSessionState`、`SessionStateMachine`、`RolloutLifecycle` | 15 | 账号 epoch、默认目录、Codex 会话和归档状态没有同一提交门 | 3 |
| `TailnetLifecycle`、`GuestSchedulePublisher` | 8 | 账号变化与 guest manifest、listener、schedule 的收敛不完整 | 2，3 |
| `DurableJournal`、`ProjectTransaction` | 5 | 多文件更新和项目选择缺乏可恢复的提交点 | 3 |
| `FileTransaction`、`OwnerLease`、`WindowsFileBroker`、`MobileFileTransaction` | 14 | 文件身份、所有权、交付确认、取消和清理竞态 | 4 |
| `ClipboardBroker`、`TerminalDelivery` | 4 | 剪贴板和终端附件交付结果与权限边界不清 | 4 |
| `NativeActionManager`、`WindowsBoundary` | 5 | 页面隐藏、跨代次 native action 和进程边界不一致 | 4，5 |
| `ConnectionLifecycle`、`ViewerLifecycle`、bounded cache | 15 | pane 切换错误撤销长任务，半开连接和长期缓存无界增长 | 5 |
| `FocusManager`、`OperationContext` | 42 | 视觉 active、后端 active、输入 target 和恢复入口分裂 | 5 |
| `CapabilityMatrix`、`IntentState` | 10 | UI 暴露未支持或待重启能力，状态文案与真实环境脱节 | 5 |
| `MobileSecurity` | 2 | 移动端旧请求跨账号或跨代次仍可写入 | 3，4 |
| `WindowsCapabilitySecurity` | 2 | Windows 环境能力、凭据和系统边界未通过统一声明 | 2，5 |
| `HistoricalIndex` | 11 | 历史编号缺少原始记录 | 不修复，保持索引 |

## 分批实施与评审门槛

### 批次 0 先冻结分母和变更边界

**根因** 目前有逐条清单、分类矩阵和跨类 owner，但它们的完整性本身仍是设计前提。少一行会让评审漏掉副作用，重复 owner 会形成两套状态机。Cloud Desktop、T3 Code、Orca、Claude Desktop 和 Science 只保留 O 索引。

**涉及模块和文件** 只读审查 `codex-cage-issue-map-complete-2026-12-18.md`、分类、网络设计、修复架构和独立评审文档。产品源码不改。

**依赖** 需要 issue 编号比对、canonical owner 唯一性、H 条目回指 N/U/B、O 排除和每行五个证据字段。

**回归场景** 逐项检查 Windows 文件编号展开、历史 S 编号、交叉 B 项只有一个 owner。检查目标平台场景是否同时写入 host、Debian guest、Windows guest。

**独立门槛** 反方组对分母签字。任何 active issue 没有映射、owner 语义冲突、O 混入或目标场景缺失时，停留在批次 0。此批没有通过前不修改产品代码。

### 批次 1 先实现共享状态契约

**根因** 多数问题不是单个按钮或单个 HTTP handler 出错，而是异步副作用没有携带足够的上下文。旧响应可覆盖新选择，关闭后的对象可被恢复，未知结果被当成成功。没有统一契约时，后续安全和 UX 修复会各自复制竞态逻辑。

**改动模块** `OperationContext`、分层 `GenerationLease`、`IntentState`、提交点和 durable journal 接口。改动范围应集中在共享类型、状态转移和通用校验，不在本批改变具体 UI 行为。每个副作用入口都要能记录 owner、request ID、intent ID、account epoch、project、provider、target 和代次。

**依赖** 所有后续批次依赖这个契约。`viewer_generation` 只管理画面刷新，不撤销仍需继续的 connection 或 transfer lease。真正的 connection 重建、operation cancel、account lock 和 target 变更才撤销相应 lease。

**回归场景** 注入迟到响应、重复响应、空 previous ID、连接半开、切换 pane、暂停后 renew、终端退出后恢复、两个窗口同时提交。确认旧代次只能得到 `stale` 或 `unknown`，不能写入新状态。

**独立门槛** 静态组检查所有副作用提交门和代次层级。故障组只运行新建的契约级故障注入，不重跑没有经过此层的旧测试。若任一入口仍有旁路状态机，批次阻断。

### 批次 2 先关闭出口、账号锁和进程边界

**根因** 网络出口、DNS、重定向、CONNECT/SOCKS、WebRTC、Wintun relay、订阅刷新和维护代理使用了分散的目标解析与 gate 状态。pause、lock、renew、reconnect 并发时可能沿旧连接继续联网。账号锁如果只改 UI 或 token，browser vault、native proof、Tailnet listener、proxy job、终端输入和已有连接仍可能保留能力。

**改动模块** `EgressPolicy`、目标解析器、`GateLifecycle`、`AccountManager` 的 lock drain、`TailnetLifecycle`、Windows relay、进程 owner 和清洁环境变量 allowlist。主机控制面例外要单独声明，不能继承 guest 数据面的放行结果。Windows 子进程使用 owner identity、startup nonce 和 JobObject 或等价进程组约束。

**依赖** 依赖批次 1 的 operation context、account epoch 和 lease。UI 只能显示 gate 的 observed state，不能直接把用户点击当作联网已恢复。文件和浏览器批次必须消费这里的出口与账号状态。

**回归场景** 覆盖私网、loopback、link-local、metadata、RFC6890、DNS rebinding、IPv4、IPv6、UDP、redirect、CONNECT、SOCKS、PAC、ALL_PROXY、NO_PROXY、WebRTC、Wintun send/heartbeat 失败、订阅刷新时保持手动暂停、锁定时旧连接 drain、解锁后新 epoch、Firefox 与 Chromium 来回切换、宿客重启和 Windows 睡眠唤醒。

**独立门槛** 网络反方必须观察真实出口和进程树。任何 fail-open、旧 epoch 可写、relay 失败仍保持 open、未授权主机控制流继承 guest 放行、或锁定后长连接继续发送，均阻断后续批次。没有目标平台证据时不宣称通过。

### 批次 3 再统一持久化、账号和 Codex 会话恢复

**根因** 默认 `~/.codex`、roster、selected account、quota cache、mobile pinned turn、guest launch manifest、placeholder、archive、purge、schedule removal 和终端恢复分散写入。多文件更新、外部 writer、非零退出和重启会留下分裂状态，界面再把空状态或旧缓存解释为当前账号或可恢复会话。

**改动模块** `DurableJournal`、`ProjectTransaction`、`AccountManager`、`CodexSessionState`、`SessionStateMachine`、`RolloutLifecycle`、`GuestSchedulePublisher`、移动端旧请求保护。账号 mutation 在 operation lock 后二次验证。默认目录与账户 subject、selected ID、quota 和 guest manifest 通过同一 account epoch 发布。终端只能恢复仍有有效 lease 和 heartbeat 的运行意图。

**依赖** 依赖批次 1 的 intent 和 journal，以及批次 2 的 account epoch 和锁 drain。不能在持久化层自行发明另一套账号或连接代次。

**回归场景** 两窗口改账号或项目、等待锁时锁定、移除账号后 guest 断线、重启时外部 writer 正在写、placeholder 创建后进程非零退出、archive/stop 回执迟到、purge 与外部写入并发、schedule removal 失败后恢复、Codex 默认目录切换、quota 旧缓存、移动端 pinned turn 跨账号。

**独立门槛** 通过恢复模拟检查每个 journal 记录的 commit、rollback、recovery 和 unknown 语义。旧会话、旧账号和旧 guest manifest 不能复活。只要存在“主机成功但 guest 未收敛仍显示成功”的路径，批次阻断。

### 批次 4 处理文件、剪贴板、终端附件和 Windows 文件桥

**根因** 文件请求把选择、暂存、传输、交付、确认、取消、刷新和清理混成一个状态。消费端可能先删除唯一副本，迟到 cancel 可能取消已交付文件，跨窗口 owner 不明。Windows temp 发布、ACL、文件身份、剪贴板目录和终端附件也没有共享提交点。

**改动模块** `FileTransaction`、`OwnerLease`、`WindowsFileBroker`、`MobileFileTransaction`、`ClipboardBroker`、`TerminalDelivery` 和 `NativeActionManager` 的文件 action。流程固定为 selection token、owner lease、stage、SHA-256/大小/版本、deliver、ack。取消只能作用于尚未交付阶段。Windows 使用受控 temp、`FlushFileBuffers`、原子 rename、ACL、TTL、孤儿扫描和有界配额。Debian 剪贴板目录只允许指定 guest UID 或专用 group 读取。

**依赖** 依赖批次 1 的 intent/lease、批次 2 的进程和账号边界。`viewer_generation` 不能撤销长传输。交付 lease 必须独立于焦点和页面可见性。

**回归场景** 大文件、零字节文件、部分下载、源文件替换但大小和时间相同、迟到 cancel、窗口关闭、刷新失败、宿客断线后重连、Windows 文件被占用、磁盘满、重复拖放、Firefox 与 Chromium 来回切换、终端 paste 期间 WebSocket 断线、Linux 剪贴板权限、移动端并发上传和覆盖写。

**独立门槛** 每个交付结果必须能区分 `delivered`、`failed`、`cancelled` 和 `unknown`。消费端未 ack 前保留可恢复副本。验证包括 ACL、内容 hash、进程 owner、恢复扫描和跨窗口 lease。任何报告成功但无法确认文件字节或目标路径的路径，均阻断。

### 批次 5 统一焦点、输入、浏览器生命周期和能力矩阵

**根因** 视觉 active、后端 active、RemoteView、输入 target 和恢复入口在慢 activate、Firefox 登录 popup、Chromium/Firefox 切换、终端/编辑器切换、全局快捷键、拖放和页面隐藏时分裂。隐藏 pane 错误地断开长任务，半开 SSE 和 bounded cache 又使体验越来越卡。UI 还会显示未支持、待重启或降级的能力。

**改动模块** `FocusManager`、`ConnectionLifecycle`、`ViewerLifecycle`、bounded cache、`CapabilityMatrix`、remote input、browser activation、Firefox/Chromium relay、ChatGPT/Codex terminal header、全局快捷键和 modal focus。activate 使用 `pending → activating → active/rollback`。切换时发送所有按下键的 `keyUp`，popup 继承登录 context。pane 隐藏只降低 viewer 刷新频率，连接断开才撤销 connection lease。能力状态绑定 connection 与 environment generation。

**依赖** 依赖批次 1 的代次和意图、批次 2 的 observed gate、批次 3 的 session state、批次 4 的文件交付。UI 不得绕过后端状态或以 optimistic success 覆盖 unknown。

**回归场景** Windows 一日连续流程，早晨语音与浏览器、白天多书和图片拖拽、晚上大量代码和文件生成。反复在 Firefox（登录 Google）与 Chromium、ChatGPT、Codex、终端、编辑器之间切换。覆盖慢 activate、popup 登录、按住修饰键拖放、滚动后 drop、设置 modal、账号菜单、tab search、睡眠唤醒、窗口隐藏、网络短断、数千会话后的缓存、音频重连、时区语言和 pending reboot。

**独立门槛** 人体工学反方按点击顺序和恢复路径记录操作，不能只看 DOM 或单元测试。必须证明用户看到的 active 与实际输入 target 相同，切换后没有键卡住、旧 pane 抢焦点、重复加载或错误账号。能力矩阵不允许未支持操作出现可点击入口。任何新增等待、重复点击、状态误导或长期性能退化，批次阻断。

### 批次 6 做跨批次整合，而不是回到逐 issue 修补

**根因** 单批内部通过不代表边界组合通过。网络锁定可能同时发生在文件交付、终端输入和浏览器登录。pane 切换可能与长上传、账号 mutation 和代理 pause 同时发生。单模块测试无法观察这些蝴蝶效应。

**改动模块** 只允许修正共享原语之间的接线和提交顺序，不新增局部旁路。重点检查 `EgressPolicy ↔ AccountManager`、`GateLifecycle ↔ ConnectionLifecycle`、`IntentState ↔ FileTransaction`、`FocusManager ↔ ViewerLifecycle`、`CodexSessionState ↔ GuestSchedulePublisher`。

**依赖** 批次 1 至 5 的独立门槛都通过，且每个 issue 的 mapping 已更新为实际文件和实际状态机。任一批次仍有 unknown 语义未定义，不能进入整合。

**回归场景** 组合注入账号锁、代理暂停、宿客断线、Windows 睡眠、Firefox popup、Chromium 切换、长上传、终端 stop、文件 ack 延迟和重启恢复。每个组合至少执行一次正常路径和一次故障路径。

**独立门槛** 由不参与实现的反方组复核跨 owner 时序和进程树。检查新产生的 N、U、B issue 是否全部进入 mapping。只要出现一个新同类问题，回到对应共享批次，不允许用局部 workaround 关闭。

### 批次 7 发布前独立裁决

**根因** “代码看起来合理”或“已有测试通过”不能证明目标机真实行为。用户需要的是 Windows 上连续数小时、跨浏览器和大量文件的稳定体验，同时保持纯净出口和账号隔离。

**证据组合** 每条 issue 至少有四层证据。源码静态 review 证明不变量和提交门，focused fault injection 证明失败语义，Windows host + Debian guest 证明主要部署，Windows guest 证明另一种客机路径。无法取得某一层时保持 `unverified`，不能改写成通过。

**发布回归场景** 独立组按 Windows 用户的一日流程运行，并同时观察出口、DNS、连接、进程、账号 epoch、文件 owner、焦点和等待反馈。必须覆盖代理暂停、锁定、恢复、宿客重启、浏览器切换、登录 popup、语音、拖放、终端、编辑器、Codex stop/archive/reopen、磁盘满和长时缓存。

**最终门槛** 两条目标线和所有交叉 B 项均通过。不存在 fail-open、旧 epoch 写入、未知结果假成功、文件权限残留、输入落到错误 target、pane 切换取消有效长任务或能力状态误导。独立组明确写出“没有发现新的 N/U/B 同类问题”及其证据范围后，才可进入发布验收。

## 只新增与变更路径有关的证据

旧测试已经提供过的结论不在本阶段重复消费。每批只建立能击穿该批共享不变量的新证据，若某个旧测试因改动路径必须重新运行，由独立组说明它覆盖了哪一个新提交点，不能把整套旧测试作为默认门槛。

| 批次 | 新证据 | 不做的事情 |
| --- | --- | --- |
| 1 | 迟到、重复、取消、旧代次、unknown 的契约级故障注入与静态提交门扫描 | 不重复跑未经过共享契约的历史 UI 或网络测试 |
| 2 | 目标解析、DNS rebinding、IPv4/IPv6/UDP、pause/lock/renew、relay crash、进程 owner 和真实出口观察 | 不重复跑与 gate、epoch、relay 无关的旧前端回归 |
| 3 | journal 崩溃点、外部 writer、账号锁 drain、Codex 非零退出、恢复和 schedule 收敛 | 不重复跑没有经过 journal 或 account epoch 的旧会话测试 |
| 4 | hash/ACL、交付 ack、迟到 cancel、磁盘满、断线重连、孤儿扫描和 Windows temp 发布 | 不重复跑与文件交付路径无关的旧测试 |
| 5 | Windows 连续操作、焦点和输入 target、Firefox/Chromium 切换、popup、长时缓存、睡眠唤醒和能力矩阵 | 不把静态 DOM 检查或旧单按钮测试当作整批通过 |
| 6 至 7 | 跨批组合故障、独立反方观察、三种目标平台和一日工作流证据 | 不以任何单批绿色结果替代组合证据和独立签字 |

## 反驳碎片化修复的评审立场

“修一个 issue 就测试一个 issue”会制造四种假象。

- 它把共享竞态切成局部故事。一个旧响应问题可能同时存在于账号、项目、下载、终端和浏览器，局部测试只能覆盖其中一个入口。
- 它把错误的层级当成修复。用 `viewer_generation` 取消上传看起来能清理 UI，却会破坏长传输和文件恢复。用 UI 锁定按钮代替 account epoch 又无法撤销旧连接。
- 它把交叉路径留到最后。网络暂停、账号锁、宿客重启和窗口切换同时发生时，两个看似通过的局部修复会互相覆盖状态。
- 它会重复消耗旧测试而不增加证据。用户已要求不要重跑已经跑过的测试，因此本方案只在共享原语变化的路径上新增聚焦故障注入，并把目标平台和独立反方观察作为新的证据层。

正确的粒度是“一个共享根因、一组共同 owner、一次跨入口故障注入、一个独立评审门”。issue 仍逐条记账，但修复和验证必须按共享状态机成批推进。

## 当前决策

本文件只保存讨论结果，未修改产品代码，也未运行旧测试。后续实施必须从批次 0 的分母签字开始。若完整 mapping 的独立复核发现 owner、场景或证据字段存在语义错误，先修正文档并重新评审，不得提前写产品代码。父任务可在所有参与的 Astra 评审组完成反方辩论后，将各批次门槛合并为最终修复计划。

## 附录 A 逐条 issue 到批次的覆盖索引

下表由完整 mapping 的 184 行生成，用来防止实施顺序遗漏单个 issue。每个 ID 的根因、模块、依赖、场景和证据字段仍以完整 mapping 原文为准。本表只声明它在哪一批由其 canonical owner 统筹处理。

附录只写每个 issue 的主实施批次。owner 表中的“2，5”或“3，4”表示前一批负责共享状态，后一批只负责接线和跨场景复核，不会再次复制一套修复。

| canonical owner | 批次 | issue IDs |
| --- | --- | --- |
| `AccountManager` | 3 持久化/账号/Codex恢复 | `ACCOUNT-DEFAULT-CACHE-EPOCH-01`、`ACCOUNT-LOCK-TAILNET-ACCESS-01`、`ACCOUNT-MUTATION-AFTER-LOCK-01`、`CODEX-ALL-ACCOUNTS-DISABLED-01`、`CODEX-MANUAL-SELECT-DISABLED-01`、`CODEX-MOBILE-ACCOUNT-REMOVE-RACE-01` |
| `AccountManager + CodexSessionState` | 3 持久化/账号/Codex恢复 | `CODEX-GHOST-TAB`、`CODEX-OWNER-STALE`、`CODEX-PANE-STALE-404-01`、`CODEX-QUOTA-STALE`、`CODEX-REMOVE-SELECTION` |
| `CapabilityMatrix + IntentState` | 5 焦点/能力矩阵 | `FIREFOX-BROWSER-LANGUAGE-SPLIT-01`、`UX-DESKTOP-EXCLUSIVE`、`UX-NATIVE-CACHE-MAINTENANCE-UNSUPPORTED-01`、`UX-REMOTE-WINDOWS-REGION-UNSUPPORTED-01`、`UX-TIMEZONE-DISPLAY-SPLIT-01`、`UX-WINDOWS-SYSTEM-LANGUAGE-MISLABEL-01`、`WIN-BROWSER-LANGUAGE-STALE-01`、`WIN-OUTPUT-LINK-01`、`WIN-SETTINGS-PENDING-APPLY-01`、`WIN-VOICE-01` |
| `ClipboardBroker` | 4 文件/剪贴板/终端交付 | `LINUX-CLIPBOARD-COLLECT-GATE-01`、`WIN-CLIPBOARD-READ-RETRY-01` |
| `ConnectionLifecycle` | 5 生命周期/进程动作/焦点接线 | `BROWSER-EVENT-HALFOPEN`、`BROWSER-SSE-NO-PANE-KEEPALIVE-01`、`FIREFOX-HIDDEN-STREAM` |
| `DurableJournal` | 3 持久化/账号/Codex恢复 | `DIAGNOSTICS-LEGACY-EXPORT-DATA-LOSS-01`、`RUNTIME-CONFIG-STOP-NONATOMIC-01` |
| `EgressPolicy` | 2 出口/账号锁/进程边界 | `FIREFOX-DNS-CANCEL-BACKGROUND`、`FIREFOX-DNS-TRR-POLICY`、`NET-01`、`NET-02`、`NET-03`、`NET-04`、`NET-05`、`NET-06`、`NET-07`、`NET-08`、`NET-09`、`NET-10`、`NET-11`、`NET-12`、`NET-13`、`NET-14`、`NET-15`、`NET-16`、`NET-17`、`NET-18`、`NET-19`、`NET-20`、`NET-HOST-PUBLICIP-RESERVED-01`、`NET-SUBSCRIPTION-EGRESS-PRIVATE-01` |
| `EgressPolicy/GateLifecycle` | 2 出口/账号锁/进程边界 | `NET-WIN-WINTUN-SEND-DROP-01` |
| `FileTransaction` | 4 文件/剪贴板/终端交付 | `CANDIDATE-UX-01`、`CANDIDATE-UX-14`、`CANDIDATE-UX-15`、`CANDIDATE-UX-20` |
| `FileTransaction + FocusManager + EgressPolicy` | 4 文件/剪贴板/终端交付 | `FIREFOX-COPY-SWITCH-LOSS-01` |
| `FileTransaction + OwnerLease` | 4 文件/剪贴板/终端交付 | `DEB-DL-DIRECT-PARTIAL`、`DEB-DL-DIRECT-ZERO`、`UX-MOBILE-UPLOAD-ERROR-RETRY-01`、`WIN-DL-FAILED-SOURCE-IMMORTAL` |
| `FocusManager` | 5 焦点/能力矩阵 | `BROWSER-DROP-COORDINATE-DRIFT-01`、`BROWSER-UPLOAD-TAB-SWITCH-01`、`UX-ACCOUNT-CONFIRM-FOCUS-01`、`UX-ACCOUNT-MENU-KEYBOARD-01`、`UX-BROWSER-ACTIVATE-INPUT-RACE-01`、`UX-BROWSER-ACTIVATE-ROLLBACK-01`、`UX-BROWSER-PRIVACY-INTERNAL-FOCUS-01`、`UX-EARLIER-PARTS-FOCUS-01`、`UX-FAVORITES-MODAL-FOCUS-01`、`UX-GENERIC-MODAL-CLOSE-01`、`UX-MACOS-LOGIN-TAB-TRAP-01`、`UX-MOBILE-DRAWER-FOCUS-01`、`UX-MOBILE-SESSION-ACTIONS-KEYBOARD-01`、`UX-MOBILE-SHEET-FOCUS-01`、`UX-NETWORK-POPOVER-CLOSE-01`、`UX-OTHER-CLIENT-MENU-KEYBOARD-01`、`UX-REMOTE-KEYS-SWITCH-RELEASE-01`、`UX-SESSION-ACCOUNT-POPOVER-01`、`UX-SIDEBAR-COLLAPSE-FOCUS-01`、`UX-TAB-MENU-KEYBOARD-01`、`UX-TAB-SEARCH-FOCUS-01`、`UX-TAB-SEARCH-SHORTCUT-01`、`UX-TERM-GLOBAL-KEYS-01` |
| `FocusManager + OperationContext` | 5 焦点/能力矩阵 | `CHATGPT-JOB-PREVIOUS-UNDEFINED-01`、`FIREFOX-JOB-PREVIOUS-UNDEFINED-01`、`FIREFOX-OAUTH-DUPLICATE-01`、`UX-AGENT-LOGIN-443-ROUTE-01`、`UX-CHATGPT-LOGIN-FOCUS-01`、`UX-LOGIN-POPUP-RETURN-01`、`WIN-BROWSER-LOGIN-TTL-01` |
| `FocusManager/IntentState` | 5 焦点/能力矩阵 | `APP-UPDATE-CHAIN-PERSIST-SPLIT-01`、`APP-UPDATE-INSTALL-VERIFY-ROLLBACK-01`、`BROWSER-DISPLAY-DENSITY-ROLLBACK-01`、`BROWSER-SETTINGS-DIRTY-DISCARD`、`MACOS-COMPONENT-MIGRATE-POSTCOMMIT-01`、`MIGRATE-STATE-RENAME-MARKER-01`、`UX-ACCOUNT-PROFILE-STALE-01`、`UX-BROWSER-DOWNLOAD-FOCUS-TRAP-01`、`UX-CHATGPT-TOOLBAR-PREFERENCE-LEAK-01`、`UX-DOWNLOAD-AUTOSAVE-FOCUS-01`、`UX-NETWORK-POPOVER-FOCUS-01` |
| `GateLifecycle` | 2 出口/账号锁/进程边界 | `ACCOUNT-LOCK-ACTIVE-JOB-01`、`NET-SAFETY-PAUSE-RENEW-RACE-01` |
| `GuestSchedulePublisher` | 3 持久化/账号/Codex恢复 | `AGENT-ACCOUNT-REMOVE-GUEST-SCHEDULE-STALE-01`、`CODEX-SCHEDULE-REMOVE-STALE-01` |
| `HistoricalIndex` | O 历史索引，不进入修复 | `S-11`、`S-12`、`S-13`、`S-14`、`S-15`、`S-16`、`S-17`、`S-18`、`S-19`、`S-20`、`S-21` |
| `IntentState + GenerationLease` | 1 共享状态契约 | `CANDIDATE-UX-02`、`CANDIDATE-UX-05`、`CANDIDATE-UX-06`、`CANDIDATE-UX-07`、`CANDIDATE-UX-08`、`CANDIDATE-UX-09`、`CANDIDATE-UX-10`、`CANDIDATE-UX-11`、`CANDIDATE-UX-12`、`CANDIDATE-UX-13`、`CANDIDATE-UX-16`、`CANDIDATE-UX-17`、`CANDIDATE-UX-21`、`CANDIDATE-UX-22`、`CANDIDATE-UX-23`、`CANDIDATE-UX-24`、`CANDIDATE-UX-25`、`S-04`、`S-06`、`S-07`、`S-26`、`S-29`、`S-34`、`S-37`、`S-40` |
| `MobileFileTransaction` | 4 文件/剪贴板/终端交付 | `MOBILE-FILE-VERSION-STALE`、`MOBILE-UPLOAD-CONCURRENCY-MEMORY-01`、`MOBILE-UPLOAD-NO-CANCEL-01`、`MOBILE-UPLOAD-OVERWRITE-RACE` |
| `MobileSecurity` | 3 持久化/账号/Codex恢复 | `CANDIDATE-UX-18`、`CANDIDATE-UX-19` |
| `NativeActionManager` | 5 生命周期/进程动作/焦点接线 | `DEVICE-LINK-GENERATION-FORMAT-01`、`HOST-FILE-SELECTION-CONSUME-01`、`NATIVE-ACTION-CROSS-GENERATION-01`、`NATIVE-ACTION-PAGEHIDE-01` |
| `ProjectTransaction` | 3 持久化/账号/Codex恢复 | `CANDIDATE-UX-03`、`CANDIDATE-UX-04`、`PROJECT-SHARE-OPEN-FAIL` |
| `RolloutLifecycle` | 3 持久化/账号/Codex恢复 | `CODEX-PURGE-EXTERNAL-RACE-01` |
| `SessionStateMachine` | 3 持久化/账号/Codex恢复 | `CODEX-ARCHIVE-STOP-RESULT-DROPPED-01`、`CODEX-CREATE-PLACEHOLDER-GHOST-01`、`TERMINAL-RECOVERY-ENDED-STATE-01` |
| `TailnetLifecycle` | 2 出口/账号锁/进程边界 | `TAILNET-AUTOSTART-ERROR-SILENT-01`、`TAILNET-CONNECT-ROLLBACK-01`、`TAILNET-DISCONNECT-ROLLBACK-01`、`TAILNET-KEY-PERSIST-ROLLBACK-01`、`TAILNET-KEY-REUSE-CROSS-ACCOUNT-01`、`TAILNET-LOGOUT-PERSIST-FAIL-01` |
| `TerminalDelivery` | 4 文件/剪贴板/终端交付 | `TERMINAL-ATTACHMENT-DISCONNECT-COMMIT-01`、`UX-TERM-PTY-SHORT-WRITE-01` |
| `ViewerLifecycle + BoundedCache` | 5 生命周期/进程动作/焦点接线 | `CANDIDATE-UX-26`、`CANDIDATE-UX-27`、`CANDIDATE-UX-28`、`CHATGPT-DESKTOP-STATUS-CACHE-UNBOUNDED-01`、`CODEX-OUTPUT-SEEN-UNBOUNDED-01`、`FIREFOX-RESOURCE-UNBOUNDED`、`UX-TERMINAL-INACTIVE-KEEPALIVE-01` |
| `ViewerLifecycle + bounded cache` | 5 生命周期/进程动作/焦点接线 | `AUDIO-RECONNECT-STALE`、`BROWSER-UPLOAD-CANCEL-HIDDEN`、`FIREFOX-CLIPBOARD-MEDIA`、`FIREFOX-DISPLAY-FIXED`、`FIREFOX-RESTART-MISSING` |
| `WindowsBoundary` | 5 生命周期/进程动作/焦点接线 | `UX-REMOTE-WINDOWS-TAILNET-UNSUPPORTED-01` |
| `WindowsCapabilitySecurity` | 2 出口/账号锁/进程边界 | `WIN-CLI-CREDENTIAL-PLAINTEXT-01`、`WIN-REMOTE-LOCALE-PENDING-REBOOT-01` |
| `WindowsFileBroker` | 4 文件/剪贴板/终端交付 | `WIN-FILE-CHOOSER-CROSS-TAB-CANCEL-01` |

逐条评审时，评审人先在本索引找到 issue 所属批次，再回到完整 mapping 核对五个证据字段。若同一 ID 出现两个 owner，或某一 ID 不能落到批次 1 至 5，映射闸门自动阻断。批次 6 和 7 不接管新的 owner，它们只检查跨批次副作用和最终证据。

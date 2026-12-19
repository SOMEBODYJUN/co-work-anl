# GPT/Codex Cage 统一施工方案独立签字审查

日期：2026-12-19  
范围：`codex-sandbox` 中仍属于 GPT/Codex Cage 的 `N`、`U`、`B` 问题。`N` 表示出口、IP、代理、账号锁和沙盒边界，`U` 表示人体工学和连续操作，`B` 表示两者的交叉影响。Cloud Desktop、T3 Code、Orca、Claude Desktop 和 Science 只保留历史索引，不进入本轮施工。  
评审角色：独立施工反方。本文不修改产品源码，不重跑已经通过且没有经过新改动路径的旧测试。

## 结论先行

现有分类、架构、网络、UX、整合顺序和反方辩论已经形成一套可施工的方向。它们还没有形成“改完一定不会产生新问题”的运行证据，因此不能为产品作安全发布签字。

本审查给出一个明确的施工准许结论。

- **可以在本文件的硬门槛下开始写产品代码。** 进入代码施工的前提是统筹施工稿把本文件的门槛、批次边界、回滚点和证据格式写入最终方案，并由独立反方逐批签字。
- **不能把开始施工解释为产品已经安全或体验已经完成。** 没有目标机证据、未知结果核对和跨批整合证据，任何“全部解决”“不会再有问题”都不成立。
- **不能用旧测试绿色代替新证据。** 只执行能击穿本批新提交点的聚焦故障注入、静态 changed-path review 和目标平台观察。历史测试只有在其路径被本批改动改变时才由独立组选择性重跑，并注明理由。

如果统筹施工稿缺少下面任一硬门槛，施工状态应退回方案会议，而不是用局部补丁绕过缺口。当前签字是**有条件准许施工，拒绝发布级安全声明**。

## 施工安全判定的边界

“没有新问题”只能在明确的观察范围内成立。每一批必须同时给出以下四项内容。

1. 变更路径中被保持的不变量，以及被主动改变的不变量。
2. 正常、迟到、重复、取消、断线、锁定、重启和未知结果的状态转移。
3. 受影响的 Windows host、Debian guest、Windows guest、Firefox、Chromium、ChatGPT、Codex、终端、编辑器和文件路径。
4. 独立证据和未覆盖范围。没有证据的部分保持 `unverified`，不能写成通过。

静态审查可以证明代码没有明显旁路，不能证明目标机没有旁路。界面显示可以证明用户看到了某个状态，不能证明真实出口已经关闭或文件字节已经交付。HTTP 成功、`ok: true`、进程退出和单文件 `rename` 都不能单独证明外部副作用完成。

## 不可妥协的合并门槛

下列门槛适用于每一批以及最终整合。任意一项失败，合并必须停止。修复人员不得用 UI 文案、重试或局部开关掩盖失败。

| 门槛 | 合并前必须证明 | 直接退回的情况 |
| --- | --- | --- |
| 分母和范围 | 每个 active issue 只有一个 `canonical_owner`，每一行都有分类、共享原语、源不变量、目标场景、未知结果和恢复动作。`H` 必须回指 `N/U/B`，`O` 只保留历史索引 | 漏项、重复 owner、把排除范围重新带入、把历史索引写成已解决 |
| 分层代次 | `environment_generation`、`connection_generation`、`operation_generation`、`viewer_generation` 和 `account_epoch` 各自有定义、比较位置和撤销范围 | 一个全局计数器替代所有代次，或用 gate epoch 充当账号身份 |
| 上下文完整 | 每个副作用带有 owner、request、intent、账号、项目、provider、target、environment 和相应 lease。服务端和 guest 都校验 | 前端字符串、单次 cookie 或 UI active 状态被当作安全边界 |
| 结果协议 | 每个外部动作都有提交点、`delivered`、`failed`、`cancelled`、`unknown` 和恢复入口。未知状态不得自动重放非幂等副作用 | HTTP 成功即成功，断线后盲重试上传、停止、归档、粘贴、账号变更 |
| 最终出口 | `EgressPolicy` 在最终 gate 或 packet 边界统一执行，分别处理 guest data、host control、maintenance、`user_local_capability`。DNS、IPv4、IPv6、UDP、WebRTC、CONNECT、SOCKS、redirect、loopback、tailnet、Wintun 均可审计 | 直连 fallback、扩大 `NO_PROXY`、把 host 例外继承给 guest、因体验而隐式开启 IPv6、QUIC 或 WebRTC |
| 锁与排空 | pause、lock、revoke、renew 共享同一网络和账号代次。锁定后旧 job、listener、vault、proof、proxy 和连接不能续租或写入新状态 | 只更新 UI 或 token，旧连接继续发送，订阅刷新被误当成用户恢复联网 |
| owner 租约 | 多窗口、split pane、tab、重连和迟到回执按 owner、nonce、target 和 request 隔离。旧 owner 不能取消或写入新 owner | 全局 chooser、全局焦点锁、回执只检查一个全局 generation |
| Windows 进程边界 | relay、helper、浏览器服务和 guest 过程使用 executable identity、owner token、startup nonce、listener identity、Job Object 或等价 supervisor | 裸 PID、同名扫杀、无界 process-tree kill、误杀浏览器本体或留下未登记子孙进程 |
| 持久化提交 | manifest、roster、proxy state、tailnet key、session metadata、Windows 状态和 guest 状态使用 durable journal、版本和恢复顺序 | 只用 `temp + rename`、UI 先显示新状态、外部过程仍运行旧状态、崩溃后无法判定提交点 |
| 文件和剪贴板 | 文件有内容身份、owner lease、ACL、交付确认、有界保留和孤儿扫描。消费端未确认前不能删除唯一副本。Debian 导入目录按最小权限保护 | TTL 强删仍被读取的文件、world-readable 导入目录、跨账号复制、迟到 cancel 删除已交付内容 |
| 长任务语义 | pane 隐藏或切换只影响 `viewer_generation` 和刷新节奏，不撤销仍需继续的 operation 或 transfer lease。真正取消必须来自显式取消、连接撤销、目标变更、账号或环境撤销 | 切换 Firefox、Chromium、终端就取消上传、下载、显示流或把完成回执贴入新 pane |
| 焦点和输入 | `FocusManager` 保留现有 `activeRef`、revision、visibility、target 和远程按键释放护栏。激活有 pending、rollback、恢复触发按钮焦点 | 后台回调夺焦、旧 tab 重新 active、按键卡住、输入落到旧终端、全工作台重载清空长任务 |
| 能力状态 | `CapabilityMatrix` 绑定 connection/environment generation，区分 supported、pending、degraded、unsupported 和 pending-reboot | 旧缓存继续驱动按钮，未支持能力显示为可点击成功路径 |
| 观察证据 | 独立组能从日志、抓包、进程树、文件 hash、ACL、lease、focus ticket 和 UI 记录重建时序 | 只有单元测试、截图、HTTP 返回或主实现者自证 |
| 回滚安全 | 回滚回到旧的安全边界，保留未知记录、最后可用配置和恢复入口。不能回滚到更宽松的出口或无 owner 的清理逻辑 | 用旧 fail-open 版本救急、删除审计证据、覆盖最后一个可恢复副本 |

## 批次反回归矩阵

下面的批次顺序沿用统一顺序稿。每批必须满足进入条件，完成独立证据后才能进入下一批。批次内可以共同修改同一共享原语的接线，不能把不同提交语义的功能混在一起。

### 批次 0　冻结分母、范围和证据格式

**涉及模块和问题族群**

- `codex-cage-issue-map-complete-2026-12-18.md`、分类矩阵、网络设计、修复架构、整合顺序和反方稿。
- 所有 active `N/U/B` 行的唯一 owner、共享原语、平台目标和证据字段。
- `H` 到 `N/U/B` 的回指以及 `O` 历史排除。

**根不变量**

每个 active 行只允许一个施工责任人和一条状态机路径。缺少原始记录的历史索引不能被误报为已解决，也不能被临时补丁偷偷带入施工分母。

**必须共同改变**

映射、changed-path 模板、故障证据模板和审计字段必须同时冻结。每行至少保留 issue ID、canonical owner、source invariant、target scenario、observed evidence、unknown result、recovery action 和 owner scope。

**禁止混入**

不改产品代码，不新增局部修复，不把旧测试绿色作为分母证据，不把 Cloud Desktop、T3 Code、Orca、Claude Desktop 和 Science 重新作为本轮施工对象。

**回滚点**

只回滚这批文档提交。分母冻结后不能通过删除 issue 或改标签来消除施工阻断。

**新证据**

静态比对 active ID、owner 唯一性、`H` 回指、`O` 排除和平台覆盖。此批不重跑历史测试。

**进入条件**

现有分类、完整 issue map、网络和 UX 辩论稿可互相引用。

**退出条件**

所有 active 行都有唯一 owner 和证据字段。没有漏项、重复 owner、范围冲突或平台缺口。否则不得改产品代码。

### 批次 1　共享状态契约和结果协议

**涉及模块和问题族群**

`OperationContext`、分层 `GenerationLease`、`IntentState`、提交点、`ResultProtocol`、通用校验和 durable journal 接口。覆盖迟到回执、重复响应、旧代次写入、未知结果、两个窗口和重连问题。

**根不变量**

副作用只能由仍然有效的上下文、代次和 owner lease 在提交点写入目标状态。`viewer_generation` 只管理视图刷新，不能撤销仍在进行的 operation 或 transfer。

**必须共同改变**

所有副作用入口必须携带上下文并在入口和提交点校验。现有 `activeRef`、desktop focus revision、remote input target、可见性和 key release 护栏必须接入而不是删除。结果协议必须区分读操作重试和外部副作用 reconcile。

**禁止混入**

不在本批改变具体 UI 文案、网络 allowlist、文件清理策略或账号合并策略。不能用全局 generation、通用 `retry()` 或隐藏 pane cancel 代替分层协议。

**回滚点**

使用版本化契约和兼容适配层回滚到施工前安全行为。适配层不能关闭旧代次检查，不能把未知改写成成功。

**新证据**

只做新契约的聚焦故障注入和静态提交门扫描。至少覆盖迟到、重复、取消、旧代次、空 previous ID、半开连接、pane 切换、暂停期间 renew、终端退出后恢复和双窗口提交。

**进入条件**

批次 0 退出签字。

**退出条件**

每个 active 副作用入口都有上下文、提交点、未知语义和恢复动作。旁路状态机为零。旧代次只能得到 `stale` 或 `unknown`，不能写新状态。

### 批次 2　出口、账号锁、宿客计划和进程边界

**涉及模块和问题族群**

`EgressPolicy`、目标解析器、`GateLifecycle`、`AccountManager` lock drain、`TailnetLifecycle`、`GuestSchedulePublisher`、Windows relay、清洁环境变量 allowlist、ProcessOwner 和启动 nonce。

**根不变量**

所有 guest data 流量必须经过最终出口策略，且与 host control、maintenance、`user_local_capability` 分开。账号锁或环境撤销后，旧 epoch 不能续租、联网或写入新账号状态。

**必须共同改变**

出口上下文、gate 状态、账号 epoch、relay process owner、listener identity、proxy job、vault、native proof、tailnet listener 和旧连接排空必须共同设计。订阅刷新只更新节点，不自动改变用户的手动暂停意图。

**禁止混入**

禁止直连 fallback、把所有私网永久拒绝或永久放行、把 gate epoch 当账号身份、把 IPv4-only 隐式扩大到 IPv6/QUIC/WebRTC、把旧 PID 记录改成同名扫杀。

**回滚点**

只允许回滚到上一版仍然 fail-closed 的 gate 和账号锁逻辑。不能回到更宽松出口，不能在回滚时删除 lock、unknown、抓包和进程证据。

**新证据**

真实观察 DNS rebinding、IPv4、IPv6、UDP、redirect、CONNECT、SOCKS、PAC、`NO_PROXY`、WebRTC、Wintun send/drop、relay crash、pause/renew、lock/revoke、订阅刷新、宿客重启、Windows 睡眠唤醒和 Firefox/Chromium 切换。同步记录出口、进程树、epoch、listener 和 UI observed state。

**进入条件**

批次 1 退出签字。

**退出条件**

不存在未登记的出口、旧 epoch 可写、锁定后继续发送、host control 继承 guest 放行、无 owner 子进程或 relay 失败仍显示 open。没有目标机证据时保持阻断。


# Batch 1 第二轮施工边界与账号 epoch 适配审查

日期：2026-12-19
审查方式：只读检查现有账号访问、会话上下文和 Batch 1 施工文件。本文不修改产品代码，也不为 Batch 2 的出口或代理实现提供放行意见。

## 结论

第二轮只能修正 Batch 1 的共享契约原语和它们的服务端适配面。它可以定义服务器如何生成、比较和撤销一个不透明的账号 epoch 身份，也可以保留现有 `context.Context` 的取消信号。它不能把账号锁 drain、代理 gate、Tailnet、进程回收、文件事务或浏览器焦点提前接进来。

现有 `localAccount.epoch` 是一个可取消的 `context.Context`，不是可以写入 journal 的账号身份。`access()` 把这个 context 返回给大量调用点，`mobileAuthorized()` 和多个代理/终端路径还用 context 指针相等以及 `Err()` 判断当前解锁周期。第二轮不能把 `uint64` 字段直接套在这个 context 上，也不能把浏览器传来的 header 当成身份。必须把身份和取消信号拆成两个并存的对象。

## 允许施工的内容

以下内容属于 Batch 1，可以进入第二轮代码和 focused checks。

1. `OperationContext`、`GenerationLease`、`IntentState`、`ResultProtocol` 和 `DurableJournal` 的安全字段、校验、幂等和恢复原语。
2. 服务器拥有的 opaque account-epoch adapter。它生成新的 epoch ID，保存当前 epoch 的有效性，并暴露与旧 context 取消信号兼容的只读快照。
3. `begin`、effect 前、result commit 前三次校验所需的接口，以及明确的 `stale_generation`、`unknown` 和 `unsupported` 结果。
4. 契约级故障注入，覆盖旧 epoch、context 被取消、重复 request、viewer 切换和 journal 损坏。
5. 一个不改变现有网络策略的服务端入口适配，若确实需要证明三次校验。该适配只能拒绝过期请求或产生 observed/unknown 结果，不能打开、暂停、续租或重选代理。

## 明确禁止提前做的内容

第二轮不得修改以下行为，也不得以“适配器”名义隐式接入这些批次。

| 不属于第二轮的项目 | 原因 |
| --- | --- |
| `EgressPolicy`、目标解析、DNS、CONNECT、SOCKS、PAC、WebRTC、Wintun 或订阅刷新 | 属于 Batch 2 的出口安全 gate，Batch 1 只能提供可消费的 context 和 observed result |
| pause/renew/open/close、账号锁 drain、旧连接回收、Tailnet listener 和 browser vault 撤销 | 这些需要 `GateLifecycle + account_epoch + ProcessOwner` 的组合接线 |
| `ProcessOwner`、startup nonce、Windows Job Object、guest 进程清理 | 属于 Batch 2 的进程边界，不能用 `GenerationLease` 假装已经回收外部进程 |
| `AccountManager` 的锁定流程、roster、默认 `CODEX_HOME`、凭据或账号合并 | 属于 Batch 3 的账号/持久化施工，Batch 1 只定义 epoch identity 的接口 |
| `FileTransaction`、下载/上传/剪贴板/终端交付的 source/delivery lease | 属于 Batch 4，不能把普通 operation lease 伪装成文件交付证明 |
| `FocusManager`、browser viewer relay、输入 target、缓存和 UI pane 行为 | 属于 Batch 5。`viewer_generation` 只能丢弃旧画面，不能取消长作业 |
| 前端自填 `X-Cage-*` header、乐观状态或本地缓存作为权限证明 | 客户端值只能关联诊断，服务端必须以当前连接、epoch 和 owner 重新构造并校验 |

如果一次改动同时触及上表内容，应拆回对应批次，不能以“共享契约”名义提前合并。

## 现有账号机制的事实边界

当前 `localAccount` 至少有以下两个不同用途，不能再合并。

- `epoch context.Context`：由 `setKey()` 创建、由 `lock()`/下一次 `setKey()` 取消，适合中止正在等待的 goroutine 和网络/进程子上下文。
- `vaultLease string`：在 `setKey()` 生成，但当前源码没有证明它已被所有授权入口作为 epoch 身份使用。第二轮不得未经审计就把它改名为 account epoch，避免把旧语义和新权限混在一起。

现有调用点使用 `context` 指针相等来判断旧解锁周期，例如 `mobileAuthorized()`、T3 proxy 和服务恢复路径。这个护栏必须保留，直到所有调用点都有明确的 adapter。仅比较随机 token，或只检查“现在仍然解锁”，都会允许旧请求借用后来的解锁周期。

## 推荐的 opaque token adapter

这是设计约束，不代表本轮已经实现。

### 服务端对象

服务端应维护一个不可猜测、每次成功解锁都重新生成的 `epochID`，并把它和可取消 context 放在同一个受 mutex 保护的快照中。建议的语义如下。

```text
AccountEpochSnapshot {
    ID       opaque server-issued identifier
    Context  cancellation signal for this exact unlock cycle
    Valid    true only while this snapshot is the current unlocked cycle
}
```

`ID` 是身份标签，不是单独的授权凭证。请求必须由服务端从当前连接/handler 上下文取得快照，不能采用调用方提交的 ID 来取得权限。ID 必须使用高熵随机值，日志和 durable journal 只保存不可逆的 hash 或受限引用，避免把可关联的原值落盘。

### 适配规则

1. `setKey()` 在取消旧 context 后生成新的 ID 和新的 context。相同密钥再次解锁也必须得到新 ID。
2. `lock()` 先让当前快照失效并取消 context，再清理密钥。旧快照即使被某个 goroutine 持有，也必须在三次校验中被拒绝。
3. `access()` 的兼容返回值可以继续提供 `context.Context`，但新增 adapter 必须同时提供 `AccountEpochSnapshot`。旧调用点只消费 context 的取消语义，新的契约入口消费 ID + context 的双重身份。
4. 比较必须同时满足 `snapshot.ID == current.ID`、`snapshot.Context == current.Context`、`snapshot.Context.Err() == nil` 和请求 context 未取消。任何一项失败都返回 `stale_generation` 或 `unknown`。
5. `OperationContext.AccountEpoch` 如需序列化，只能表达服务端已发行的 opaque ID，并且必须有显式 presence。缺失不是零值，空字符串也不是合法初始 epoch。
6. 前端、移动端、guest 或远程浏览器提交的 `account_epoch` 只能作为关联字段。handler 必须忽略或拒绝未由当前服务端快照签发的值，不能用它覆盖当前 owner、project 或 account。
7. journal 记录使用 `epoch_hash`、owner nonce、request/intent ID 和 generation metadata。恢复时必须先与当前快照比对，无法证明属于当前 epoch 就进入 `unknown`/只读历史，不得恢复写权限。
8. account epoch 不是网络 gate。锁定时是否 drain proxy、listener、browser 或 guest process 留给 Batch 2 的 `GateLifecycle + ProcessOwner`，本轮只保证新契约拒绝旧 epoch。

### 兼容旧 context 的最小接口形状

实现可选择不同命名，但必须表达下面的关系，不能返回单一裸 token。

```text
CurrentAccountEpoch() (snapshot, unlocked)
Snapshot.Context() context.Context
Snapshot.Identity() opaque ID
Snapshot.Matches(current) bool
```

`Matches` 不得只比较 ID，也不得只比较 context 指针。为避免旧入口大范围重写，adapter 可以先在服务端 admission 层把现有 `context.Context` 放入 snapshot，然后让 effect/result 检查复用同一 snapshot。后续批次再逐个把 network、account、file 和 process owner 接到同一接口。

## Batch 1 入口接线的监督条件

若第二轮选择接入一个真实入口，必须在审查报告中逐项写出：

- admission 使用的服务端 snapshot 来源
- effect 前重新检查的字段和失败结果
- result commit 前重新检查的字段和失败结果
- 副作用已发出但 journal/连接/epoch 失效时为何只能是 `unknown`
- 该入口没有改变 network gate、lock drain、process owner、file delivery 或 viewer cancel 语义

不能用 UI header、handler 已进入、local write 成功或 `ok:true` 作为外部副作用 confirmed 的证据。没有三次检查和 unknown 路径的入口适配应继续阻断，不得写成“Batch 1 已接入全部副作用”。

## 第二轮独立反方核对清单

- [ ] generation 字段有 presence，合法零值和缺失字段可区分。
- [ ] account epoch 是服务器发行的 opaque identity，取消 context 仍单独保留。
- [ ] 同一个 ID 不能跨越 `setKey()` 或 `lock()` 继续写入。
- [ ] adapter 不接受前端自填身份覆盖当前服务端 snapshot。
- [ ] lease 有 nonce、owner capability、撤销和有界 TTL。
- [ ] intent confirmed 有明确 commit point，重复 request 只返回原结果。
- [ ] journal kind/status、载荷大小、完整性和崩溃恢复语义互相一致。
- [ ] viewer generation 不会使仍在运行的 operation/transfer 失效。
- [ ] changed-path 检查没有引入 EgressPolicy、代理/DNS/Wintun、FocusManager、FileTransaction 或 ProcessOwner。
- [ ] 由于环境没有标准 Go toolchain，不能把未运行的 Go focused tests 写成通过；必须保留静态检查和未运行说明。

## 放行意见

在满足上述边界和 adapter 规则、并由独立反方复核之前，Batch 1 第二轮只能视为“契约施工中”。本文件没有为任何 IP/代理隔离、账号锁 drain、Windows/Debian 目标机或整套人体工学体验签字。它只批准继续收敛共享契约，禁止提前改动后续批次的产品行为。

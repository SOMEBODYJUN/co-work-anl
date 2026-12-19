# Batch 1 下一阶段独立复核

日期：2026-12-19  
审查对象：当前 `codex-sandbox` 工作树（`1654888`）及 Batch 1 scope、validation、adversarial 报告  
审查方式：只读检查源码、路径和 git 变更，不修改产品代码，不把未运行的 Go 测试记为通过

## 判定

**NO-MERGE。** 施工工作树后来加入了部分 Batch 1 原语，并把 session metadata 写入接到三处检查，但仍没有足够证据安全合并。当前实现没有 durable journal、跨重启幂等或负向故障注入，且真实入口的 request identity 和结果核对仍有旁路。

## 增量复核（施工代码出现后）

以下新增文件和改动已做静态检查：

- `operation_contract.go` 增加 `AccountEpochSnapshot`、generation presence、lease、in-memory request registry、`checkBatch1Operation` 和 `unknown` 结果类型。
- `account_store.go` 在每次 `setKey()` 生成随机 `epochID`，并在 `lock()` 清除。`currentBatch1Operation` 同时比较 ID 和同一取消 context，证明了服务端 current snapshot 的基本形状。
- `session_metadata.go` 的 `updateSessionMetadata` 现在在 admission、写入前和写入后的 result commit 前调用 `checkBatch1Operation`。写入后检查失败会返回 `OperationUnknown`，HTTP 适配会以 409 返回该结果。

这三点是正向进展，但没有达到放行条件。新增的 `operation_contract_test.go` 覆盖了当前 epoch、内存 lease revoke、缺失 generation 和同一 context 内的重复 metadata 请求，但没有锁定在写入后、结果提交前的并发场景，也没有验证跨 HTTP 重试、进程重启、journal 恢复或 unknown 核对路径。

因此不能证明以下三个条件已经成立：

1. 账号 epoch 由服务端生成并绑定当前解锁周期，调用方提交的字符串不能覆盖当前快照，旧 context、旧 ID 和新解锁周期之间有双重匹配。
2. 至少一个真实入口在 admission、effect 前、result commit 前使用同一个服务端快照、generation 和 lease 重新校验。
3. 副作用已经发出但 epoch、连接、journal 或结果提交证据失效时只能持久化为 `unknown`，并保留可核对路径，不返回确认成功或隐式重试。

## 证据

- 当前 `git status` 显示 `account_store.go`、`server.go`、`session_metadata.go` 修改以及未跟踪的 `operation_contract.go`。这些施工改动尚未形成可审查的提交。
- `account_epoch.go` 仍只定义旧的 `accountEpochKey`，新的服务端 ID 位于 `localAccount.epochID`。它没有持久化或 journal hash，且只在 session metadata 入口接线。
- `session_metadata.go` 是目前唯一找到的真实 Batch1 入口。项目、Codex/terminal、CLI、browser 和 guest 的其他副作用仍未引用共享三次检查。
- `operationRegistry` 仅为当前进程的内存 map。重启后 request 结果和撤销状态消失，无法证明同一 request 只执行一次或恢复后应为 `unknown`。
- 当前仓库已有的 `batch1-round2-scope.md`、`batch1-round2-adversarial.md` 和 `batch1-round2-validation.md` 均把这些项目列为放行条件或阻断项。文档更新本身不能替代实现和负向故障注入。

## 必须补齐的最小证据

### 当前代码仍阻断合并的具体问题

- `operationRegistry` 的 key 是 `session id + request ID`，状态只在内存中保存。进程重启、结果 map 丢失或 effect 后崩溃时，无法恢复原结果，也无法把已发出的写入安全地标为 `unknown`。
- `updateSessionMetadata` 在 `session_metadata.go:87-93` 持有 `s.account.mu` 调用 `mobileAuthorized`，随后在 `:114` 和 `:128` 调用 `checkBatch1Operation`。后者通过 `currentBatch1Operation` 再次获取同一个非重入 mutex。带 account context 的 metadata 请求因此会在 effect-before 检查处死锁，新增 focused test 也无法完成。
- mobile metadata 只有在请求带 `Idempotency-Key` 时才有稳定 request ID。缺失 header 时每次调用都会随机生成新 ID，重复点击会再次执行副作用。terminal metadata 传入 `nil` context，丢失请求取消和 Idempotency-Key，并自动采用当前 epoch，因而没有相同的重试语义。
- registry key 没有绑定 epoch、payload/intent 摘要或 owner。相同 key 的请求可以在后续解锁周期命中旧进程内结果，且不同 payload 不会被拒绝。至少需要 epoch hash、intent digest 和明确的 stale/unknown 分支。
- 当前代码没有可调用的持久化 journal、lease owner capability 或跨进程 revoke registry。`GenerationLease.revocation` 仍是进程内指针，JSON 恢复后不能撤销其他持有者。
- 三次检查的入口已经存在，但没有故障注入证明锁定发生在写入后、result commit 前时一定返回 `unknown`，也没有证明 commit 失败或进程崩溃后不会重复写入。`json.Marshal`、`writePrivate` 和 catalog 更新也没有 durable commit point。
- 代码变更尚未提交，且 `operation_contract.go` 使用未格式化的空格缩进。没有可运行的 focused compile/test 结果，不能把静态检查写成通过。

### 服务端 opaque epoch

- 服务端在每次 `setKey()` 生成新的高熵 opaque ID，和该解锁周期的取消 context、有效性及 owner 保存在受保护的 current snapshot 中。
- admission 从服务端 snapshot 重建 operation context。浏览器、移动端或 guest 自填的 epoch 只能关联诊断，不能取得或替换权限。
- `Matches` 同时检查 ID、同一个取消 context、未取消状态、当前 owner 和请求 context。`lock()` 和下一次 `setKey()` 必须使旧快照在三处检查中失败，并返回 `stale_generation` 或 `unknown`。
- journal 只保存受限的 epoch hash 或引用，恢复无法证明属于当前快照时只能进入 `unknown` 或只读历史。

### 真实入口三次检查

至少接入一个已存在的副作用入口，并在报告中指明：

- admission 使用的服务端 snapshot、owner、request/intent 和 lease 来源
- effect 前重新检查的字段和失败结果
- result commit 前重新检查的字段和失败结果
- effect 已发出而连接、epoch、journal 或 owner 失效时的 `unknown` 记录及核对入口
- 重复 request 只返回原结果，不重新发出非幂等副作用

HTTP handler 已进入、本地文件写成功、进程退出或 `ok:true` 都不能单独作为外部副作用 confirmed 的证据。

## 越界检查

当前快照没有发现提前实现 Batch 2 的 `EgressPolicy`、代理/DNS/Wintun、Tailnet、账号锁 drain、`ProcessOwner`、文件交付或 `FocusManager` 的新改动。继续施工必须保持这个边界。共享 epoch、lease、journal 和 result adapter 只能提供后续批次消费的契约，不能隐式改变网络、进程、文件或 viewer 行为。

## 测试与合并条件

本次没有运行 Go 测试，因为环境中的 `/usr/bin/go` 不是可用的标准 Go toolchain（`go version` 返回 `Go: Unknown option: version`），也没有可用的 `gofmt`。已做 `git diff --check`。下一次复核至少需要新的契约级负向检查，覆盖旧 epoch、取消 context、跨请求重复 request、effect 后失联、result commit 前锁定、journal 缺失或损坏，以及真实入口的三处校验。满足这些条件并由独立反方复核后，才可重新评估合并。


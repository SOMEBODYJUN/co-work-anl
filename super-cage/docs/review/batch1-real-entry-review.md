# Batch 1 真实入口独立复核

日期：2026-12-19  
审查对象：当前工作树中 `internal/workbench/operation_contract.go`、`operation_contract_test.go`、`account_store.go`、`server.go` 和 `session_metadata.go`  以及 Batch 1 construction 和 `batch1-round2-scope.md` 规定的边界。

审查只做源码、changed-path 和契约静态检查，没有修改产品代码，也没有运行旧测试。标准 Go 工具链不可用，因此不把 Go 编译或测试写成通过。

## 判定

**NO-MERGE。** `session_metadata` 是一个真实副作用入口，已经出现三处校验和写入后 `unknown` 分支。当前实现仍缺少 Batch 1 要求的 durable journal、可恢复的幂等提交和独立代次撤销，因此不能合并为完成的 Batch 1 共享契约。

## 已确认的正向接线

- `admitSessionMetadataOperation` 从服务端当前账号快照取得 epoch，并检查请求携带的旧 `context.Context` 是否是同一个解锁周期。
- `updateSessionMetadata` 在 admission 返回后调用一次 `checkBatch1Operation`，在写入文件前再次调用，写入后再调用一次。写入后检查失败返回 `OperationUnknown`，不会把已经写入的字节报告成 `confirmed`。
- `viewer_generation` 没有参与 `sameOperation`，符合切换视图不能取消后台操作的边界。
- `setKey` 为每次解锁生成新的 `epochID`，`lock` 取消旧 context 并清除 ID。`AccountEpochSnapshot.matches` 同时比较 ID、context 指针和未取消状态。
- changed paths 只有上述五个工作台文件。静态扫描没有发现 `EgressPolicy`、代理/DNS/Wintun、Tailnet、`ProcessOwner`、`FileTransaction` 或 `FocusManager` 的提前接线。`git diff --check` 通过。

这些内容证明入口已有施工方向，不能证明故障恢复和跨边界语义已经闭合。

## 合并阻断项

### 1. 没有 durable journal 或恢复路径

`operationRegistry` 在 `operation_contract.go` 中只保存进程内的 `results` 和 `inFlight` map。代码没有 `DurableJournal`、commit/rollback/recovery 记录，也没有启动时读取未完成 intent 的逻辑。

因此在 `writePrivate` 成功后、进程在 result check 或 `finish` 前崩溃时，下一次请求无法知道字节是否已经落盘。结果既不能安全地恢复为 `unknown`，也不能保证重复 request 只返回原结果。当前 `OperationUnknown` 只存在内存 map 中，重启后不可查询，也没有核对或恢复入口。

### 2. 三处校验没有独立的 environment、connection 和 operation 代次

`batch1Generation` 只初始化一次。`currentBatch1Operation` 将同一个值同时写入 `EnvironmentGeneration` 和 `ConnectionGeneration`，没有独立的当前 connection 或 environment 状态，也没有撤销接口。

`batch1OperationGeneration` 虽然在 admission 时递增，但 `currentBatch1Operation` 没有保存或读取当前 operation generation。它把传入 operation 复制为 current，所以旧 operation generation 不会因为新的 operation 开始而失效。`GenerationLease.revoke` 只改动 lease 内存指针，没有服务端 owner capability、共享撤销表或恢复后的撤销证明。

因此三处检查目前实质上只能阻断账号 context 被取消、请求 context 被取消和同一进程内 lease 指针被 revoke。它们不能证明旧 connection、environment 或 operation 代次已经撤销。

### 3. 幂等 key 缺失时会随机生成，重复点击仍会重放副作用

`updateSessionMetadata` 在没有 `operationRequestID` 时生成新的随机 request ID。当前 UI 的 metadata 请求没有提交 `Idempotency-Key`，所以重复点击会得到不同 key 并执行新的文件写入。terminal metadata 路径也没有从 HTTP header 绑定 request ID。

现在 registry key 包含 session ID、account epoch、request ID 和输入 fingerprint。这个改动隔离了不同 epoch，但同一个 request ID 搭配不同输入会生成另一个 key，结果是第二个非幂等写入照样执行，而不是返回参数冲突。幂等契约需要拒绝同 key 的不同 intent 或 payload，不能静默创建第二次提交。

现有 `TestBatch1SessionMetadataRequestIsIdempotent` 只在直接调用中手工放入同一个 request ID 和同一个 context，不能证明 HTTP 重试、无 header 重试、不同 payload、进程重启或响应丢失后的行为。

### 4. account epoch 仍无法作为完整的可恢复字段

`OperationContext.AccountEpoch` 是普通 `string`，没有 presence bit。JSON 恢复时无法区分缺失字段、空字符串和服务端发行的合法 opaque ID。Batch 1 scope 要求序列化 epoch 具有显式 presence，缺失值必须进入 stale/unknown。

真实账户锁定接口使用 `localAccount.lockAccess`。它会取消旧 context，但没有像 `lock` 一样清除 `epochID`，也没有通过真实 `/api/account` lock handler 的 focused check 证明正在执行的 metadata 写入最终一定得到 `unknown`。当前 fault injection 直接调用 `s.account.lock`，只覆盖了测试辅助路径。取消 context 使现有比较大多能失败，但这不是可审计的 lock/revoke 提交记录。

### 5. unknown 没有持久化事实和核对动作

写入后失效的分支确实保留了文件字节并返回 `unknown`。它没有记录写入后的 source hash、commit point、epoch hash 或可重放的 reconcile intent。`OperationResult` 的 unknown 结果没有 payload，也没有 durable lookup endpoint。进程重启、结果 map 丢失或 catalog 尚未更新时，用户无法从这个契约得知应核对哪一个文件事实。

### 6. 结果协议只实现了部分状态

`OperationStatus` 声明了 `accepted`、`running`、`confirmed`、`failed`、`cancelled` 和 `unknown`，真实入口只记录 `confirmed`、`failed` 和 `unknown`。没有 accepted/running 的提交记录、取消转移或恢复动作。对于短 metadata 写入可以采用同步提交，但需要明确记录它没有这些状态，不能把声明存在当作协议已实现。

## 需要补齐的证据和修复

1. 为该入口接入带 version、owner、generation、epoch hash、payload/hash 和 commit point 的 durable journal。崩溃恢复必须把已发出但无法证明的写入保留为 `unknown`，并提供核对路径。
2. 要求稳定的 request/intent ID，或由服务端为同一可重试请求提供稳定关联。相同 key 的输入摘要不一致时返回明确冲突，不能改用新 registry key 重放。
3. 维护彼此独立的 environment、connection 和 operation current/revocation 状态。lease 撤销必须能被服务端共享状态和恢复流程观察，不能只靠内存指针。
4. 为 account epoch 增加显式 presence，并让真实 lock handler 的撤销与 admission、effect 前、result commit 前三处校验共享同一快照。
5. 增加 focused checks，至少覆盖 HTTP 无 key 重复、同 key 不同 payload、写入后进程故障、journal 丢失/损坏、真实 lock handler 并发、跨 unlock 重试和独立 generation 撤销。

## 测试记录

没有运行标准 Go 测试、旧测试、Windows、Debian guest 或生产构建。已运行 `git diff --check`，退出成功。当前测试文件的 direct checks 不能替代上述 focused evidence。


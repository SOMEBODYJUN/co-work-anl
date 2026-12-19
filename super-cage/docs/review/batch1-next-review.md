# Batch 1 下一阶段独立复核

日期：2026-12-19  
审查对象：当前 `codex-sandbox` 工作树（`1654888`）及 Batch 1 scope、validation、adversarial 报告  
审查方式：只读检查源码、路径和 git 变更，不修改产品代码，不把未运行的 Go 测试记为通过

## 判定

**NO-MERGE。** 当前快照没有可审查的 Batch 1 共享契约实现，也没有服务端 opaque account epoch adapter 或真实副作用入口。工作树中不存在 `operation_contract.go`、`operation_contract_test.go`，也没有 `GenerationLease`、`ResultProtocol`、`DurableJournal` 或 `AccountEpochSnapshot` 的实现。`internal/workbench/account_epoch.go` 仍只有现有的 `accountEpochKey` 标记类型。

因此不能证明以下三个条件已经成立：

1. 账号 epoch 由服务端生成并绑定当前解锁周期，调用方提交的字符串不能覆盖当前快照，旧 context、旧 ID 和新解锁周期之间有双重匹配。
2. 至少一个真实入口在 admission、effect 前、result commit 前使用同一个服务端快照、generation 和 lease 重新校验。
3. 副作用已经发出但 epoch、连接、journal 或结果提交证据失效时只能持久化为 `unknown`，并保留可核对路径，不返回确认成功或隐式重试。

## 证据

- `git status --short --untracked-files=all` 只有工作区启动锁文件，没有 Batch1 产品代码或测试变更。
- `find super-cage/internal/workbench -iname '*operation*contract*'` 没有结果。
- `account_epoch.go` 仅定义 `accountEpochKey`。现有 `localAccount.epoch` 仍是可取消 `context.Context`，`vaultLease` 仍不是已接入所有授权入口的服务端 epoch adapter。
- 项目、Codex/terminal、CLI、browser 和 guest 入口仍未引用一组共享的 admission/effect/result 检查。源码中没有可指向三次检查和 `unknown` 提交点的入口适配。
- 当前仓库已有的 `batch1-round2-scope.md`、`batch1-round2-adversarial.md` 和 `batch1-round2-validation.md` 均把这些项目列为放行条件或阻断项。文档更新本身不能替代实现和负向故障注入。

## 必须补齐的最小证据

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

本次没有运行 Go 测试，因为当前快照没有待审查的 Batch1 实现，且环境不提供可用的标准 Go toolchain。下一次复核至少需要新的契约级负向检查，覆盖旧 epoch、取消 context、重复 request、effect 后失联、result commit 前锁定、journal 缺失或损坏，以及真实入口的三处校验。满足这些条件并由独立反方复核后，才可重新评估合并。


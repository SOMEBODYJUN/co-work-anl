# 批次 1 验证报告

日期：2026-12-19  
范围：`internal/workbench/operation_contract.go`、`operation_contract_test.go`，以及批次一只读预检和反方报告。  
验证原则：只检查这次新增的共享契约路径，不重跑没有经过这些文件的旧测试。

## 当前结论

**有条件阻断，暂不具备批次一退出签字条件。** 新文件建立了四层 generation 字段、lease、intent/result 状态词汇和文件 journal 的最小形状，四个 focused 测试覆盖了视图切换、lease 过期、状态转移和 journal 损坏。实现仍缺少若干会影响安全语义和恢复一致性的约束，且当前环境没有可用的标准 Go 工具链，因此 focused Go 测试无法执行。

## 已运行的 focused checks

- `git diff --no-index --check /dev/null internal/workbench/operation_contract.go`
- `git diff --no-index --check /dev/null internal/workbench/operation_contract_test.go`
- changed-path 扫描，确认批次一文件没有引入 `EgressPolicy`、代理/DNS/Wintun、`FocusManager`、`FileTransaction`、`ProcessOwner` 等后续批次实现。
- 静态声明和文件末尾换行检查。
- 新测试清单检查，确认只有四个 `TestOperationContract*` 测试，未运行旧 Go、前端、Python 测试、Lint 或生产构建。

以上静态检查未发现格式尾随空白或批次越界词汇。`/usr/bin/go` 是仓库环境中的非标准二进制，执行 `go test ./internal/workbench -run '^TestOperationContract' -count=1` 返回 `Go: Unknown option: test`。这不是测试失败，而是测试工具不可用，不能宣称 focused 测试通过。

## 阻断项

1. **缺少幂等 request 语义。** `IntentState.Transition` 允许相同状态再次转移，并递增 sequence。重复 request 不能保证返回原结果，也没有按 `request_id` 去重的接口。应明确重复请求只读已记录结果，非幂等副作用不能重新执行。
2. **时间单调性未校验。** `Transition` 接受早于 `UpdatedAt` 的时间，`NewIntentState` 也接受零时间。恢复排序和 journal 顺序可能被倒退时间污染。
3. **journal 多进程写入未锁定。** `FileOperationJournal` 只有进程内 mutex。两个进程可以同时读取相同长度后追加相同 sequence，无法证明 owner 或跨进程提交点。
4. **journal 总大小限制可被静默截断。** `Read` 对 `io.LimitReader(f, 16<<20)` 扫描，文件超过 16 MiB 时可能只读前缀而不报错，随后错误地接受不完整历史或按错误 sequence 追加。应在读取前检查文件大小并拒绝超限或明确进入 unknown。
5. **journal kind 与内容没有一致性约束。** `JournalCommit` 可以携带 `unknown` 结果，`JournalUnknown` 可以携带 `confirmed` 结果。恢复器无法依靠 kind 判断提交、回滚或未知事实。
6. **上下文字段缺失仍可被当作合法零值。** 四个 generation 和 `account_epoch` 使用非指针 `uint64`，JSON 缺失字段与真实零代次相同。现有测试没有证明缺字段进入 `stale`/`unknown`。需要版本化缺失字段策略或显式 presence 校验。
7. **journal 记录缺少完整性和载荷边界。** `Payload` 没有长度限制或 hash，journal 也没有记录独立 owner nonce/hash。损坏、截断或超大载荷的恢复语义仍不明确。
8. **共享原语尚未接入副作用入口。** 当前新增文件只提供契约类型和测试，项目、终端、CLI、浏览器和 guest 入口尚未在 admission、before-effect、before-result 三个点使用同一 context/lease。不能把本批写成所有副作用已封闭。
9. **账号 epoch 尚未与现有锁定上下文桥接。** `AccountEpoch uint64` 只是新字段，现有实现仍以可取消 `context.Context` 表示账号 epoch。没有可持久化、单调且可核对的 epoch 身份，旧请求可能无法证明属于哪个解锁周期。
10. **lease 缺少独立 nonce 和撤销记录。** 只有 context 与过期时间，无法在同一 generation 内区分被撤销的 lease，恢复器也没有 owner heartbeat。
11. **accepted 允许直接 confirmed。** `IntentState` 的状态转移没有要求命名 commit point，可能绕过执行中和提交点语义。
12. **append 崩溃恢复不完整。** 追加写入在 fsync 前后崩溃时没有上一版本备份、尾部截断修复或 `unknown` 恢复标记，整本 journal 可能被判坏而无安全恢复路径。
13. **journal entry 仍绑定 viewer_generation。** `OperationJournalEntry.Validate` 要求嵌套 intent/result 与 entry context 的 viewer generation 相同。实现接线时若视图变化更新了 context，可能把本应继续的后台操作结果拒绝为 stale。应明确 durable operation 是否保留 admission viewer，或比较时完全忽略 viewer generation。

## 反方与预检合并结论

独立反方报告另外确认旧 running 自动恢复、Codex 启动/退出提交门、项目跨文件 journal、账号 epoch 可审计身份和 unknown 结果适配仍未落地。UI/guest 预检确认本批不应伪造 `X-Cage-*` header，也不应把 viewer generation 接入取消逻辑。批次二的出口、代理、账号锁 drain、Tailnet、进程回收和网络 allowlist没有进入本次代码范围。

## 放行条件

- 为重复 request、倒退时间、超大 journal、缺字段、kind/status 不一致和 viewer 变化增加批次一 focused negative tests。
- 对 journal 提供跨进程 owner/锁或明确的单 writer 约束，并在恢复时检测截断、版本和完整性。
- 明确 `unknown` 的持久化、核对和重试规则，不把 handler 接受或本地写入当作外部 confirmed。
- 至少将共享契约接入一个真实副作用入口，证明三次提交门检查和旧代次拒写。其余入口可留到后续批次，但必须登记适配边界。
- 使用标准 Go 工具链运行新增 `TestOperationContract*` focused 测试。旧测试仍保持不重跑。
- 独立反方重新审查并签字后，才可进入批次二。

本报告未修改产品代码，也未提交或推送。由主线统一整理报告、代码和反方文档后再决定是否提交。

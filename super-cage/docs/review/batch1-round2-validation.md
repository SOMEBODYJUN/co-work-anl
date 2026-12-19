# 批次 1 第二轮验证报告

日期：2026-12-19
范围：`internal/workbench/operation_contract.go`、`operation_contract_test.go`，以及本批审查文档。
审查方式：只做 changed-path 静态检查和契约源码审查，不修改产品代码，不重跑未经过新路径的旧测试。

## 判定

**NO-MERGE。** 第二轮代码补入了 generation presence、内存 lease revoke 状态、journal 链式 hash、备份写入、总大小限制和进程间 lock 目录。它仍不能作为安全的 Batch 1 共享契约合并。journal 同时损坏时会被静默当成空历史，kind 与 result status 仍可互相矛盾，重复 `request_id` 没有幂等去重，账号 epoch 也仍只是调用方可提供的字符串。项目、终端、CLI、浏览器和 guest 入口没有接入 admission、effect 前和 result commit 前的三次检查。

## 已执行的 focused static checks

- `git diff --check` 在当前已跟踪差异上退出 0。
- 两个未跟踪 Go 文件分别执行 `git diff --no-index --check /dev/null <file>`。命令仅以“文件存在差异”的退出码 1 结束，输出没有 whitespace error。
- 检查文件末尾换行、NUL 字节和行尾空白。两个 Go 文件和本报告均有末尾换行、没有 NUL 或行尾空白。
- changed-path 禁止范围扫描未发现 `EgressPolicy`、代理/DNS/Wintun、`FocusManager`、`FileTransaction`、`ProcessOwner`、SOCKS、WebRTC 或 Tailnet 接线。
- 手工核对声明和测试意图。当前有五个新测试：`TestBatch1PresenceAndViewer`、`TestBatch1OpaqueAccountEpoch`、`TestBatch1LeaseRevoke`、`TestBatch1IntentCommitAndTerminal`、`TestBatch1JournalKindAndRecovery`。它们覆盖缺失 generation、viewer stale、可取消 epoch、lease revoke、terminal intent、kind/status 负向检查和一次 journal round trip，没有覆盖双重 journal 损坏恢复、重复 request、跨进程锁恢复、非法 payload 或三处真实入口检查。

## 未运行项

标准 Go 工具链不可用。`gofmt` 不在 PATH，`go version` 和 `go test` 调用到 `/usr/bin/go` 的棋类程序，分别返回 `Go: Unknown option: version` 和 `Go: Unknown option: test`。因此没有声称 Go 编译、`gofmt` 或 focused Go 测试通过。Windows、Debian guest、UI、Python、lint 和生产构建也未运行。

## 阻断项

1. **双重 journal 损坏可被当成空 journal。** `Read` 在主文件解析失败后尝试 `.bak`，备份解析失败或不存在时无条件 `return nil, nil`。`Append` 也将不存在备份解释成空历史。主文件和备份都损坏时必须拒绝、保留 `unknown`，或返回可核对的损坏状态，不能静默从 sequence 1 继续写。

2. **journal kind/status 仍可矛盾。** `JournalCommit` 只要求结果非空且 `Status == confirmed`，却不拒绝同时携带 `Intent`。`JournalRecovery` 虽要求 unknown result，却不约束载荷、intent 或提交核对字段。`JournalRollback`、`JournalCommit` 和 `JournalUnknown` 也没有统一的 kind 与 intent/payload 互斥规则，恢复器无法只凭记录类型判断提交、补偿或未知事实。

3. **journal lock 没有崩溃恢复语义。** `.lock` 目录能够阻止常规并发，但进程在持锁时崩溃会遗留目录并永久返回 `ErrJournalBusy`。锁目录没有 owner、时间戳或可验证 lease，也没有安全的 stale-lock 恢复路径。这个阻断需要明确“只读 unknown”或带 owner 证明的恢复，而不是依赖人工删除。

4. **没有 request 幂等语义。** `IntentState` 只保存 `RequestID`，没有按 `request_id` 查询既有结果的接口。重复请求可以再次进入副作用流程。`Transition` 对相同状态只在 message 和 commit point 也相同时返回原值，并不等于非幂等副作用幂等。

5. **lease revoke 不是持久化或服务端共享身份。** 新的 `leaseRevocation` 只在内存中通过指针共享，JSON 序列化、重启或重新加载后撤销状态消失。它也没有 owner nonce、account epoch 快照或恢复核对接口，因此不能证明旧 lease 在进程边界之后仍被撤销。

6. **account epoch 仍不是服务端发行身份。** `OperationContext.AccountEpoch` 是可序列化的普通字符串，没有服务器 current snapshot、presence 或 lock/setKey 桥接。虽然新增了 `AccountEpochSnapshot`，`Check` 只比较 ID 和传入 context 是否未取消，没有证明传入 context 是快照中同一解锁周期的取消信号。调用方可以构造任意字符串或另一个未取消 context，源码没有 admission 入口把它重建为当前服务端 epoch。

7. **备份替换仍有双损坏窗口。** 当主文件损坏但 `.bak` 有效时，`Append` 先从有效备份恢复数据，却在替换时把损坏的主文件复制到 `.bak`，再重命名新临时文件。两次替换之间崩溃会留下主、备都不可恢复。恢复顺序必须保留最后一个可验证副本。

8. **payload 完整性和 marshal 错误未封闭。** `Payload` 没有单独的长度或内容校验，`journalHash` 和写入循环忽略 `json.Marshal` 错误。非法 `json.RawMessage` 可能生成错误 hash 或空写入，直到后续读取才失败。失败应在提交前拒绝并进入明确的恢复状态。

9. **共享原语尚未接入真实副作用。** 新文件没有被项目保存/移除、Codex/terminal、CLI、browser 或 guest 入口引用。当前无法证明 admission、before-effect、before-result 使用同一个不可变 context，也无法证明副作用后 journal、连接或 epoch 失效会落到 `unknown`。

## 放行条件

- 让主 journal 和备份同时损坏或缺失时明确失败/`unknown`，并增加截断、超限、非法 payload 和 kind/status 负向测试。
- 定义按 `request_id` 的幂等读取与重复请求行为，禁止重复非幂等副作用。
- 将 lease 撤销和 account epoch 绑定到服务端共享状态，保留取消 context，并拒绝客户端自填身份覆盖当前快照。
- 定义 journal lock 的崩溃恢复和 owner 证明，明确 stale lock 的只读/unknown 结果。
- 明确 journal entry 的 kind、intent、result、payload 互斥规则，并检查所有 marshal/写入错误。
- 至少接入一个真实副作用入口，证明三次 generation/epoch/lease 检查以及副作用后无法确认时的 `unknown` 结果。
- 在标准 Go toolchain 上运行 `gofmt` 和 `go test ./internal/workbench -run '^TestBatch1' -count=1`，再由独立反方复核。

本报告只新增审查文档，没有修改产品代码。

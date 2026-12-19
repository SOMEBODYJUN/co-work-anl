# Batch 1 第二轮反方审查

日期：2026-12-19
审查对象：`internal/workbench/operation_contract.go`、`internal/workbench/operation_contract_test.go`
对照材料：`docs/review/batch1-round2-scope.md`、`batch1-adversarial.md`、`batch1-validation.md`、`batch1-ui-guest-preflight.md`
审查方式：只读源码和测试静态检查。没有运行旧测试，也没有修改产品代码。

## 结论

**NO-MERGE，继续阻断。** 主线已经补入 generation presence、`AccountEpochSnapshot`、内存 lease revoke state、终态 intent 检查、严格部分 journal kind/status、entry/总大小上限、目录 lock 和目录 fsync。当前仍不能作为安全的 Batch 1 共享契约合并。账号 epoch adapter 还没有服务端发行/当前快照接线，lease 仍没有 owner capability 和持久化撤销，request 幂等、journal 崩溃恢复以及真实入口三次检查也没有完成。

## 已确认的正向部分

- 四个 generation 具有 `Present` 字段，缺失字段不能通过 `Generation.Validate`。
- `CheckAt` 比较 environment、connection、operation、account epoch、owner 和 operation identity，同时忽略 viewer。`CheckView` 单独比较 viewer，符合切换画面不应取消后台 operation 的边界。
- `AccountEpochSnapshot` 保留了取消 context，`Validate` 会拒绝已取消的 context。focused test 覆盖了错误 ID和取消后的拒绝。
- `NewGenerationLease` 拒绝非正值和超过 15 分钟的 TTL。由构造函数创建的 lease 副本共享 `leaseRevocation`，普通 `Revoke` 可让这些副本观察到撤销。
- confirmed 结果要求 `commit_point`，相同终态的不同内容会被拒绝。
- journal 读取校验 sequence、前一条 hash、entry hash、版本、单条大小和文件总大小。写入会 fsync 临时文件、备份临时文件和父目录。
- changed path 仅为两个契约文件。静态扫描未发现 `EgressPolicy`、代理/DNS/Wintun、`FocusManager`、`FileTransaction` 或 `ProcessOwner` 的提前实现。

这些改进证明原语在收敛，不能证明副作用已经封闭。

## 仍然阻断的问题

### 1. AccountEpochSnapshot 没有服务端发行和 current-snapshot 绑定

`NewAccountEpochSnapshot` 接受调用方提供的任意非空 ID 和任意未取消 `context.Context`。它没有生成高熵 ID，也没有保存当前账号 epoch 的服务端状态。`Check(id, current)` 只比较传入字符串并检查 `current.Err()`，没有证明 `current` 就是快照内的 `Cancel` context。调用者可以把快照 context 与另一个仍然存活的 context 组合，继续通过检查。

`OperationContext` 仍只保存普通 `AccountEpoch string`，没有 snapshot、presence 或 `CurrentAccountEpoch` 适配。现有代码也没有 `setKey`/`lock` 接线。因此旧解锁周期无法跨请求、journal 或恢复路径被审计，客户端可以提交任意非空 epoch 字符串。

**要求**：服务端持有当前 epoch snapshot，生成不可猜测的 ID，并以 ID、同一个取消 context、有效性和当前 owner 一起匹配。handler 必须从当前 snapshot 重建 operation context，不能采用客户端身份覆盖。旧 epoch 必须在 admission、effect 前、result commit 前都拒绝。

### 2. lease revoke 仍是进程内状态，没有 capability 或恢复证明

`leaseRevocation` 指针只在 `NewGenerationLease` 返回的进程内副本间共享。JSON 序列化不会保存该指针，重启或反序列化后只剩 `Revoked` 字段。没有独立 owner nonce、owner capability、服务端 revoke registry、heartbeat 或恢复接口。对反序列化 lease 调用 `Revoke` 仍只是本地副本操作，不能撤销其他持有者。

此外 lease 不绑定 `AccountEpochSnapshot`，`Validate` 只做 context generation 比较和时间检查，没有账号取消信号。focused test 只检查内存副本，不能证明进程边界后的撤销。

**要求**：lease 绑定不可替代 nonce、owner capability 和当前 epoch。撤销必须更新受保护的服务端状态，所有检查点读取同一状态。恢复时必须区分 revoked、expired、stale 和 unknown。

### 3. intent 没有 request 幂等存储

`Transition` 现在会拒绝相同 status 的不同 message/commit point，终态局部不可变性已经改善。但 `IntentState` 仍只有 `RequestID` 字段，没有按 `request_id` 查询既有结果或原子去重的接口。相同 request 仍可重新进入 admission 并再次发出非幂等副作用。测试只证明单个对象的状态转移，没有证明重复请求跨调用或跨进程只返回原结果。

**要求**：用 durable 或受保护的服务端索引原子记录 request/intent 的 accepted、running、commit 和结果。重复 request 只能返回原结果，不得重新执行。补偿或核对必须创建新 request 和新 lease。

### 4. journal 双重损坏仍会静默变成空历史

主文件缺失时当前 `Read` 会尝试 `.bak`，这是改进。但主文件损坏且备份缺失，或主文件和备份都不存在时，`Read` 最终仍返回 `nil, nil`。`Append` 在主文件损坏、备份不存在时也把备份的 `os.ErrNotExist` 当作空历史。这样会掩盖已有损坏并从 sequence 1 继续写入，无法区分首次创建和恢复证据缺失。

**要求**：区分“从未创建”与“已有记录但无法恢复”。双重损坏、截断、版本不匹配或缺失应返回明确错误或持久化 `unknown`/只读历史，不得静默清空或覆盖证据。

### 5. journal lock 没有崩溃恢复语义

`lock` 以 `os.Mkdir(path+".lock")` 防并发，但没有 owner、PID、nonce、时间戳或 stale-lock 处理。持锁进程崩溃后目录会永久存在，后续读写永久返回 `ErrJournalBusy`，即使主和备份完整。目录 fsync 改善了持久性，不能解决孤儿 lock。

**要求**：使用可恢复的文件锁，或记录可验证 owner/lease 并安全识别 stale lock。无法证明锁已失效时必须失败关闭并保留核对路径，不能要求无证据地删除锁。

### 6. journal payload 和 marshal 错误仍未封闭

`Payload` 没有单独的 JSON 有效性检查。`journalHash` 和 Append 的 JSON 序列化循环都忽略 `json.Marshal` 错误。非法 `json.RawMessage` 可以得到错误 hash 或空写入，直到下一次读取才失败。单条和整本大小上限已增加，但失败发生在构造/临时文件阶段时没有清理临时文件，也没有明确的 unknown 结果。

第一次 Append 在 `old` 为空时也没有无条件清空调用者提供的 `PreviousHash`。带有残留 previous hash 的第一条记录会被写入并通过当次 `Validate`，随后 `readPath` 因首条记录必须以空 previous hash 开始而拒绝整本 journal。

**要求**：在 hash 和写入前验证 payload JSON，传播所有 marshal 错误，强制首条 `PreviousHash` 为空，写失败清理临时文件，并把不可恢复的写入故障进入明确恢复状态。

### 7. kind/status 仍未形成完整恢复协议

`JournalIntent` 现在要求 accepted，`JournalRecovery` 要求 unknown，属于进展。但 `JournalCommit`、`JournalRollback` 和 `JournalUnknown` 仍允许携带不应出现的另一类对象或任意 payload，Recovery 也没有记录核对证据、owner nonce、lease、epoch hash 或 commit point。恢复器不能仅凭 kind 安全决定提交、补偿或未知事实。

**要求**：为每个 kind 规定精确的 intent/result/payload 互斥关系、status、commit point 和 context 字段。Recovery 必须记录核对证据与可重试条件。

### 8. 没有真实副作用入口的三次检查和 unknown 结果

当前两个文件只定义类型和方法。项目保存/移除、Codex/terminal、CLI、browser 和 guest 入口都没有使用同一 immutable context/lease 在 admission、effect 前、result commit 前校验。副作用已经发出后 journal、连接或 epoch 失效时，没有适配器把结果持久化为 `unknown` 并提供核对路径。

**要求**：至少接入一个真实入口，证明服务端 snapshot 来源、effect 前 lease/epoch/generation 复核、result commit 前再次复核，以及副作用后无法证明时只能是 `unknown`。其他入口可留给后续批次，但必须明确未接线边界。

### 9. viewer 分离仍只有类型级证据

`sameOperation` 忽略 viewer 是正确的局部规则，但没有后台 operation、transfer 或 viewer relay 调用点。测试只能证明方法返回值，不能证明隐藏 pane、切换浏览器或刷新列表不会取消真实作业。该行为仍需后续 owner/lease 接线证明。

## 测试和工具说明

- 当前 focused tests 已增加到五个，覆盖 presence/viewer、snapshot cancel、lease memory copy、terminal intent 和基本 journal kind round trip。仍未覆盖重复 request、双重 journal 损坏、stale lock、非法 payload、第一条 previous hash、跨进程 lease 恢复、真实入口三次检查或完整 kind/payload 矛盾。
- 本次只做静态检查和 changed-path 扫描。没有运行旧测试，也没有把 Go 测试写成通过。环境中的 `/usr/bin/go` 不是可用的标准 Go 工具链，`gofmt` 也不可用，因此没有编译通过声明。
- 源码使用大量压缩长行，本环境无法执行 `gofmt`。这不等于语法错误，但仍需标准 Go 工具链完成编译和 focused negative tests。

## 越界检查和放行意见

未发现本轮提前实现 Batch 2 的网络出口、代理 gate、Tailnet、进程回收、文件交付或浏览器焦点行为。继续修复必须保持该边界。

**结论仍为 NO-MERGE。** 先完成服务端 opaque account epoch、lease capability/revoke、request 幂等、journal 崩溃恢复和错误传播，再接入至少一个真实入口的三次检查与 unknown 结果。完成后由独立反方重审。

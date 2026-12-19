# GPT/Codex Cage 映射独立反方复核

日期：2026-12-18  
范围：`codex-cage-classification-2026-12-18.md`、`codex-cage-repair-architecture-2026-12-18.md`、`codex-cage-network-design-2026-12-18.md`、当前已生成的 UX 与 cross mapping。  
状态：**阻断**。只读复核，没有修改产品代码，也没有运行旧测试。

## 必须先解决的阻断项

### 1. 映射行不满足逐条闸门

UX 与 cross 文件把多个编号、范围编号放在同一行。`WIN-FILE-01`～`WIN-FILE-14`、`WIN-LIFE-01`～`WIN-LIFE-03`、`F-01`～`F-08` 都没有展开成独立 `issue_id` 行。每行只有 primitive、invariant、scenario、源码路径，缺少闸门要求的 `failure_result`、`owner_scope`、`observed_evidence`、`unknown_result` 和 `recovery_action`。源码路径不能替代 observed evidence，尤其不能替代 Windows host、Debian guest 和 Windows guest 的证据状态。

### 2. active 编号仍然没有 canonical mapping

以下分类中的 active 编号在两个现有 mapping 文件中没有逐条映射，不能进入修复讨论的完整分母。

- `BROWSER-DISPLAY-DENSITY-ROLLBACK-01`
- `BROWSER-SETTINGS-DIRTY-DISCARD`
- `GPT-DESKTOP-DIRECTORY-CHOOSER-LEAK-01`
- `UX-ACCOUNT-PROFILE-STALE-01`
- `UX-BROWSER-DOWNLOAD-FOCUS-TRAP-01`
- `UX-CHATGPT-TOOLBAR-PREFERENCE-LEAK-01`
- `UX-DOWNLOAD-AUTOSAVE-FOCUS-01`
- `UX-NETWORK-POPOVER-FOCUS-01`
- `WIN-SETTINGS-PARTIAL-APPLY-01`
- `S-59`、`S-60`

另外，按分类矩阵的显式展开要求，`WIN-FILE-02`～`WIN-FILE-13`、`WIN-LIFE-02`～`WIN-LIFE-03`、`F-02`、`F-04`～`F-07`、`S-10`、`S-22`、`S-41`、`S-48` 也必须有独立行。当前范围写法不能作为这些编号的 mapping。

### 3. 一个问题出现了多个 canonical owner

当前 cross mapping 的机器检查发现两个冲突。

| issue_id | 当前 owner 1 | 当前 owner 2 | 阻断原因 |
| --- | --- | --- | --- |
| `ACCOUNT-LOCK-ACTIVE-JOB-01` | `AccountManager` | `GateLifecycle` | 账号锁和网络 gate 的提交门没有唯一归属，修复时可能形成两个不一致的撤销状态机 |
| `NET-WIN-RECONNECT-01` | `ConnectionLifecycle` | `GateLifecycle` | 浏览器连接恢复和网络 gate 恢复都可以接受不同的旧代次，无法定义单一最终事实 |

必须选一个 canonical owner，另一处只引用同一状态机和同一故障场景。

### 4. 已发现的 owner 与问题语义不匹配

- `CANDIDATE-UX-20` 被放入 `FileTransaction`，但账本描述的是隐藏浏览器剪贴板 CDP session 失效、source cache 重建和 tab 切换。它需要 `ClipboardBroker` 或 `ConnectionLifecycle` 的唯一 owner，不能由文件交付事务代替。
- `BROWSER-AUTH-URL-PERSIST-01` 在 UX mapping 中使用 `FileTransaction + FocusManager + EgressPolicy`，同时分类矩阵把安全 canonical owner 定为 N。三个 primitive 的并列写法违反单 owner 规则，也没有说明 URL 状态持久化的实际 owner。
- `LINUX-CLIPBOARD-IMPORT-WORLD-READ-01` 在 UX mapping 中与 `FocusManager`、`EgressPolicy` 并列，但它的核心边界是不受控 UID 读取导入文件，canonical owner 应为 `ClipboardBroker`，焦点和出口只能是引用条件。

### 5. 架构文档和 UX mapping 对 generation 语义相互矛盾

修复架构仍写着“窗口切换会撤销旧 lease 并递增代次”。UX mapping 又规定 pane 隐藏只改变 viewer 级传输，真正 connection 断开才撤销 connection lease。两者没有定义 window、pane、viewer、connection、operation 的层级关系。按当前架构直接实施会让用户在 Firefox、Chromium、终端两边切换时中断隐藏流、长上传和登录任务，按 UX mapping 实施又会与旧架构文本冲突。

在进入修复前必须明确至少四层代次：environment、connection、operation、viewer。窗口或 pane 的可见性变化只能影响 viewer，不能自动撤销 connection 或 operation。账号锁、代理暂停、环境停止才可以按状态机撤销相应连接与操作租约。

## 已通过的范围检查

- 当前两个 mapping 文件没有发现 Cloud Desktop、T3 Code、Orca、Claude Desktop 或 Science 的 O 条目泄漏。
- 本复核没有把 `unverified` 当作已解决证据，目标机证据缺失仍保持未验证。

## 结论

在补齐逐条编号、补齐失败和未知结果字段、消除 owner 冲突、修正语义错配并统一 generation 层级前，映射闸门保持阻断，不能开始产品代码修复。

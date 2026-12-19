# GPT/Codex Cage 人体工学与交叉问题修复方案辩论

日期：2026-12-18  
范围：GPT/Codex Cage 的 `U` 人体工学问题与 `B` 边界交叉问题
主要平台：Windows host + Debian guest
连续使用对象：Firefox、Chromium、Codex 终端、编辑器、文件桥、语音和账号登录
状态：只讨论修复方案，未修改产品代码，未运行已经完成过的旧测试

## 1. 讨论边界与判定方法

本稿承接 `codex-cage-classification-2026-12-18.md`、`codex-cage-issue-map-ux-2026-12-18.md` 和 `codex-cage-issue-map-cross-2026-12-18.md`。编号仍按原台账保留，分类只用于选择共享修复点。每一条 `U` 与 `B` 都保持同等最高优先级。

本轮只回答三个问题。

1. 用户在真实连续操作中会在哪里被阻断、误导或迫使重做。
2. 代码层面的共同根因是什么，应该由哪个共享原语承载。
3. 两套以上修复方向在焦点、输入、拖拽、登录、终端、文件、长时性能和边界安全上各有什么副作用。

“局部入口补丁”可以快速减少一个表面症状，但不能作为最终方案。最终方案必须让视觉状态、输入目标、后端状态、文件交付状态和代理边界在同一代次与租约下收敛。任何未知副作用都不能自动重试，也不能向用户报告成功。

## 2. 真实 Windows 一日使用路径

下面的路径是评判人体工学的共同剧本，不是单个按钮的自动化脚本。

1. **启动与恢复**。Windows host 唤醒，Debian guest 和 Cage 恢复。用户看见项目、上次 Codex 会话、代理状态、时区和声音状态。
2. **早晨语音和资料查询**。用户让 Codex 用语音回答股票或资料问题，同时可能打开 Firefox 查阅登录后的网页。语音输出、浏览器事件流和 Codex 输出应当并行，不应因切换 pane 而重新加载。
3. **Firefox 与 Chromium 并行**。Firefox 保留 Google 或 ChatGPT 登录，Chromium 用于另一个未登录或隔离用途。用户从 Codex 切 Firefox，再切 Chromium，再切回 Firefox。切换时不能把键盘送到错误 tab，也不能让 Chromium 的登录失败把 Firefox 的登录 context 覆盖。
4. **大量书籍和图片文件**。用户拖拽多个文件，滚动页面，切换 tab，继续提问。上传可以在 pane 隐藏时继续，但最后的 drop、粘贴或终端路径插入必须重新检查目标和几何位置。文件桥不能因为同名、同大小或窗口切换而错交付或删除唯一副本。
5. **晚间编程研究**。用户打开多个 Codex 终端、浏览器页面和编辑器，频繁执行复制、粘贴、停止、归档、重开和项目切换。终端快捷键不能被 Cage 全局快捷键抢走。PTY 短写、终端断线和旧 session 不能变成界面上的假成功。
6. **睡眠、网络短断和恢复**。Windows 睡眠后恢复，Firefox、Chromium、SSE、终端和代理可能处于不同连接代次。恢复应保留可继续的意图，撤销已经失效的连接，显示明确的等待、失败或未知状态。
7. **退出与第二天继续**。用户关闭窗口或切换环境。未确认的外部副作用、文件交付和登录 popup 要留下可核对结果，不能把半完成对象恢复成运行中对象。

这条路径说明人体工学和代理边界不能分别修。一次错误的 tab 激活既可能把用户输入送错页面，也可能把登录凭据或认证 URL 送到错误环境。一次错误的文件回执既可能让用户重复工作，也可能导致唯一副本被清理。

## 3. U/B 问题按共享根因逐条归并

每一行列出的编号全部纳入同一场设计辩论。编号没有列出的部分仍按原映射文件处理，历史索引只有在原始证据可恢复后才改变状态。

| 共享问题组 | 台账编号 | 真实操作症状 | 共同根因 | 共享修复点 |
| --- | --- | --- | --- | --- |
| 输入目标、模态、菜单和快捷键 | `UX-TERM-GLOBAL-KEYS-01`、`UX-FAVORITES-MODAL-FOCUS-01`、`UX-TAB-SEARCH-SHORTCUT-01`、`UX-SIDEBAR-COLLAPSE-FOCUS-01`、`UX-GENERIC-MODAL-CLOSE-01`、`UX-TAB-MENU-KEYBOARD-01`、`UX-ACCOUNT-CONFIRM-FOCUS-01`、`UX-MACOS-LOGIN-TAB-TRAP-01`、`UX-NETWORK-POPOVER-CLOSE-01`、`UX-EARLIER-PARTS-FOCUS-01`、`UX-OTHER-CLIENT-MENU-KEYBOARD-01`、`UX-BROWSER-PRIVACY-INTERNAL-FOCUS-01`、`UX-MOBILE-SESSION-ACTIONS-KEYBOARD-01`、`UX-MOBILE-DRAWER-FOCUS-01`、`UX-MOBILE-SHEET-FOCUS-01`、`UX-ACCOUNT-MENU-KEYBOARD-01`、`UX-SESSION-ACCOUNT-POPOVER-01`、`UX-TAB-SEARCH-FOCUS-01` | 用户在终端输入 `Ctrl+L`、`Ctrl+D`、`Ctrl+W` 或 Escape 时，命令被 Cage 菜单截走。关闭 modal 后焦点丢到 body 或错误 pane，Tab 顺序跳出界面。 | 全局 keydown 逻辑没有统一 owner。modal、菜单、terminal、browser 和 editor 各自保存焦点，关闭和失败路径没有同一恢复规则。 | `FocusManager`，包含 owner 栈、触发元素、可见 target、输入 target、Escape/Tab 边界和键盘释放。 |
| 浏览器激活、登录 popup 和切换竞态 | `UX-BROWSER-ACTIVATE-INPUT-RACE-01`、`UX-BROWSER-ACTIVATE-ROLLBACK-01`、`UX-REMOTE-KEYS-SWITCH-RELEASE-01`、`UX-CHATGPT-LOGIN-FOCUS-01`、`UX-LOGIN-POPUP-RETURN-01`、`FIREFOX-OAUTH-DUPLICATE-01`、`UX-AGENT-LOGIN-443-ROUTE-01`、`WIN-BROWSER-LOGIN-TTL-01`、`FIREFOX-JOB-PREVIOUS-UNDEFINED-01`、`CHATGPT-JOB-PREVIOUS-UNDEFINED-01` | Firefox 正在登录或慢速 activate 时，用户切到 Chromium 或 Codex。迟到回执把旧 tab 变成 active，按住修饰键继续作用在旧目标，popup 返回后焦点落在错误窗口。 | 视觉 active、后端 active、RemoteView、输入连接和登录 job 没有共同的 target、request、generation 和 owner。空 `previousID` 被当成真实匹配条件。 | `FocusManager` + `OperationContext`，登录 popup 继承 login owner，激活中禁止错误 target 接收输入，空 previous ID 只能表示缺失。 |
| 浏览器显示、SSE、Firefox 隐藏流和长任务 | `AUDIO-RECONNECT-STALE`、`FIREFOX-DISPLAY-FIXED`、`FIREFOX-HIDDEN-STREAM`、`FIREFOX-RESTART-MISSING`、`FIREFOX-CLIPBOARD-MEDIA`、`BROWSER-EVENT-HALFOPEN`、`BROWSER-UPLOAD-CANCEL-HIDDEN`、`UX-TERMINAL-INACTIVE-KEEPALIVE-01`、`BROWSER-SSE-NO-PANE-KEEPALIVE-01`、`FIREFOX-RESOURCE-UNBOUNDED`、`CODEX-OUTPUT-SEEN-UNBOUNDED-01`、`CHATGPT-DESKTOP-STATUS-CACHE-UNBOUNDED-01` | 从 Firefox 切到 Chromium 后再回来，每次都重新加载或出现旧画面。隐藏 pane 的长任务被取消，半开 SSE 仍占用资源，长时间使用后输出和状态缓存增长。 | pane 可见性被错误地当成 connection 生命周期。viewer、connection、operation 和 environment 没有分层代次。资源没有 owner-scoped teardown。 | `ViewerLifecycle` + `ConnectionLifecycle` + `BoundedCache`，隐藏只降低 viewer 刷新频率，真正断线才撤销 connection lease。 |
| 意图、列表、项目、设置和迟到响应 | `CANDIDATE-UX-01`～`CANDIDATE-UX-13`、`CANDIDATE-UX-16`、`CANDIDATE-UX-17`、`CANDIDATE-UX-21`～`CANDIDATE-UX-28`、`S-02`、`S-04`、`S-06`、`S-07`、`S-24`、`S-26`、`S-29`、`S-34`、`S-37`、`S-40`、`S-43`、`S-46`、`S-49`、`S-52`、`S-54`～`S-58`、`T-01`、`T-02`、`PROJECT-SHARE-OPEN-FAIL`、`S-59`、`S-60` | 两个窗口同时修改项目、收藏、筛选或设置。旧读取响应回来后覆盖新选择，提交成功但刷新失败被报告成失败，用户重复点击造成重复项目或错误恢复。 | desired intent 与 observed state 混在一起。请求没有 idempotency key，迟到响应没有 request ID、resource version 或 owner 校验。 | `IntentState` + `GenerationLease` + `ProjectTransaction`，提交、刷新和 unknown 分开显示。 |
| Codex 账号、额度、session 和移动端 owner | `CODEX-QUOTA-STALE`、`CODEX-OWNER-STALE`、`CODEX-GHOST-TAB`、`CODEX-REMOVE-SELECTION`、`CODEX-MANUAL-SELECT-DISABLED-01`、`CODEX-ALL-ACCOUNTS-DISABLED-01`、`CODEX-PANE-STALE-404-01`、`AGENT-SCHEDULER-STALE-SELECT-01`、`CODEX-MOBILE-ACCOUNT-REMOVE-RACE-01`、`CODEX-CREATE-PLACEHOLDER-GHOST-01`、`TERMINAL-RECOVERY-ENDED-STATE-01`、`CODEX-ARCHIVE-STOP-RESULT-DROPPED-01`、`CODEX-PURGE-EXTERNAL-RACE-01`、`CODEX-SCHEDULE-REMOVE-STALE-01`、`AGENT-ACCOUNT-REMOVE-GUEST-SCHEDULE-STALE-01` | 用户只有一个 GPT 账号时，旧 quota、旧 owner 或 ghost tab 仍可见。账号暂停或移除后，旧 mobile turn、guest schedule 或 Codex 终端继续调度。结束的 terminal 重启后又显示运行中。 | roster、默认 `~/.codex`、selected account、session owner、quota cache、mobile pinned turn 和 guest manifest 没有共同 account epoch。placeholder、stop、archive、purge 和 recovery 不是同一状态机。 | `AccountManager` + `CodexSessionState` + `GuestSchedulePublisher`，单账号也必须有唯一 identity subject 和递增 epoch。 |
| 文件、下载、上传、chooser 和终端交付 | `DEB-DL-DIRECT-PARTIAL`、`DEB-DL-DIRECT-ZERO`、`MOBILE-UPLOAD-OVERWRITE-RACE`、`MOBILE-UPLOAD-CONCURRENCY-MEMORY-01`、`MOBILE-UPLOAD-NO-CANCEL-01`、`UX-MOBILE-UPLOAD-ERROR-RETRY-01`、`HOST-FILE-SELECTION-CONSUME-01`、`MOBILE-FILE-VERSION-STALE`、`DESKTOP-OPEN-CLAIM-BUSY`、`WIN-DL-FAILED-SOURCE-IMMORTAL`、`WIN-FILE-CHOOSER-CROSS-TAB-CANCEL-01`、`TERMINAL-ATTACHMENT-DISCONNECT-COMMIT-01`、`UX-TERM-PTY-SHORT-WRITE-01`、`WIN-FILE-01`～`WIN-FILE-14`、`WIN-FILE-OPEN-EXPIRY`、`F-01`～`F-08`、`CANDIDATE-UX-14`、`CANDIDATE-UX-15`、`CANDIDATE-UX-20`、`GPT-DESKTOP-DIRECTORY-CHOOSER-LEAK-01` | 用户拖拽大量书籍或图片，切 tab、滚动、切浏览器后回来。上传取消不了、同名覆盖、direct download 只有部分或零字节、窗口关闭后还显示成功，终端路径没有真正贴入。 | selection、stage、hash、deliver、ack、cancel 被合并成一个布尔结果。chooser、tab、terminal 和窗口没有唯一 owner。源文件身份、TTL、权限和回收没有共同事务。 | `FileTransaction` + `WindowsFileBroker` + `TerminalDelivery`，传输租约独立于交付租约，finish 后必须有 ack 或 unknown。 |
| 拖放、剪贴板、认证 URL 与键盘转移 | `BROWSER-DROP-COORDINATE-DRIFT-01`、`BROWSER-UPLOAD-TAB-SWITCH-01`、`BROWSER-AUTH-URL-PERSIST-01`、`FIREFOX-COPY-SWITCH-LOSS-01`、`LINUX-CLIPBOARD-COLLECT-GATE-01`、`LINUX-CLIPBOARD-IMPORT-WORLD-READ-01`、`WIN-CLIPBOARD-READ-RETRY-01`、`WIN-BROWSER-INPUT-02`、`WIN-LOCK-INPUT-RESET-01` | 用户在上传过程中滚动或切 tab，鼠标位置映射到旧 pane。剪贴板第一次读取失败后没有重试，认证 URL 被落盘，Windows 修饰键残留，Debian 临时文件被其他 UID 读取。 | source、target、connection generation、ACL 和 retry 状态没有共同 broker。拖放完成时使用的是开始时的几何和 tab，而不是当前确认的 target。 | `FileTransaction` + `FocusManager` + `ClipboardBroker` + `EgressPolicy`，隐藏 pane 可传输，最终交付必须重验 target、几何、ACL 和代次。 |
| Windows 能力、语言、时区、音频和编辑器状态 | `WIN-VOICE-01`、`WIN-OUTPUT-LINK-01`、`WIN-BROWSER-LANGUAGE-STALE-01`、`WIN-REMOTE-LOCALE-PENDING-REBOOT-01`、`UX-REMOTE-WINDOWS-REGION-UNSUPPORTED-01`、`UX-NATIVE-CACHE-MAINTENANCE-UNSUPPORTED-01`、`UX-WINDOWS-SYSTEM-LANGUAGE-MISLABEL-01`、`WIN-SETTINGS-PENDING-APPLY-01`、`UX-TIMEZONE-DISPLAY-SPLIT-01`、`FIREFOX-BROWSER-LANGUAGE-SPLIT-01`、`WORKBENCH-HOME-TIME-01`、`DEVICE-LINK-GENERATION-FORMAT-01`、`UX-DESKTOP-EXCLUSIVE`、`WIN-EDITOR-PORT-STALE`、`WIN-SETTINGS-PARTIAL-APPLY-01` | UI 显示已应用，但 guest 或浏览器仍是旧语言、旧时区、旧音频输出或旧编辑器端口。Windows host、Debian guest、远程 Windows 和浏览器能力混为一谈。 | UI 只根据本地猜测显示能力，没有 host、guest、browser、connection generation 和 pending-reboot 维度。 | `CapabilityMatrix` + `IntentState`，能力由服务端和 guest 共同报告，unsupported、pending-reboot 和 degraded 都是可见状态。 |
| pagehide、外部进程、原生动作和持久化结果 | `S-01`、`S-03`、`S-05`、`S-08`、`F-01`、`L-01`、`S-31`、`NATIVE-ACTION-PAGEHIDE-01`、`NATIVE-ACTION-CROSS-GENERATION-01`、`RUNTIME-CONFIG-STOP-NONATOMIC-01`、`DIAGNOSTICS-LEGACY-EXPORT-DATA-LOSS-01` | 页面关闭、窗口切换、guest 断线或外部 writer 竞争时，系统把未确认副作用当成失败或成功。重启后旧终端、旧配置或旧日志被错误恢复。 | 没有明确 commit point，所有错误都尝试 rollback。跨 host、guest、browser 和外部进程的副作用没有 durable journal。 | `NativeActionManager` + `DurableJournal` + `IntentState`，确认不了就进入 unknown，恢复只看有效 lease 和 heartbeat。 |
| 代理暂停、重连、锁定与界面状态 | `NET-SAFETY-PAUSE-RENEW-RACE-01`、`ACCOUNT-LOCK-ACTIVE-JOB-01`、`NET-WIN-RECONNECT-01`、`CANDIDATE-UX-18`、`CANDIDATE-UX-19`、`BROWSER-AUTH-URL-PERSIST-01`、`AGENT-SCHEDULER-STALE-SELECT-01` | 用户暂停或锁定代理后，界面可能仍显示可联网，旧 job 或浏览器连接继续使用旧 gate。重连期间 UI 误报恢复或重复开启出口。 | desired gate、observed gate、network generation、account epoch 和 job lease 没有统一闸门。 | `GateLifecycle` + `EgressPolicy` + `AccountManager`，pause、lock、revoke 和 renew 使用同一代次，旧连接进入 drain 或 unknown。 |

### 3.1 分类矩阵中未在交叉表单独展开的 U 编号

以下编号仍属于本轮 U 设计分母。它们在原分类矩阵中有归属，但没有单独占一行，因此在这里明确绑定 owner，避免“没有单独列出”被误解为遗漏。

| 编号 | 归属 owner | 本轮讨论位置 | 需要保留的额外约束 |
| --- | --- | --- | --- |
| `PERSIST-TEMP-01`、`N-01` | `DurableJournal` + `FileTransaction` | 外部副作用、文件交付和持久化结果 | 临时副本必须有 owner、TTL、ACL 和重启回收顺序，不能用清理成功冒充交付成功。 |
| `BROWSER-SETTINGS-DIRTY-DISCARD`、`BROWSER-DISPLAY-DENSITY-ROLLBACK-01` | `IntentState` + `FocusManager` | 意图、列表、项目、设置和迟到响应 | 未保存草稿、提交成功和刷新失败分开显示。回滚只恢复本地意图，不撤销已提交的远端副作用。 |
| `UX-BROWSER-DOWNLOAD-FOCUS-TRAP-01`、`UX-NETWORK-POPOVER-FOCUS-01`、`UX-DOWNLOAD-AUTOSAVE-FOCUS-01` | `FocusManager` + `FileTransaction` | 输入目标、模态、菜单和文件交付 | 下载完成提示、网络 popover 和自动保存不能抢走终端焦点，关闭后回到原触发元素。 |
| `UX-ACCOUNT-PROFILE-STALE-01` | `AccountManager` + `CodexSessionState` | Codex 账号、session、归档和恢复 | profile、quota、owner 和 selected account 必须使用同一 account epoch，单账号也不能复用旧快照。 |
| `UX-CHATGPT-TOOLBAR-PREFERENCE-LEAK-01` | `IntentState` + `CapabilityMatrix` | Windows 能力、语言、时区、音频和编辑器能力 | Firefox、Chromium、ChatGPT Desktop 和 guest 的偏好按 provider、app、environment 和 connection 隔离，不能跨窗口泄漏。 |
| `DEVICE-LINK-GENERATION-FORMAT-01` | `NativeActionManager` + `CapabilityMatrix` | Windows 能力和原生动作 | 设备短码、连接代次和显示格式要绑定同一 generation。旧短码不能继续启动新连接。 |

`CANDIDATE-UX-14`、`CANDIDATE-UX-15`、`CANDIDATE-UX-18`、`CANDIDATE-UX-19`、`CANDIDATE-UX-20`、`CANDIDATE-UX-21`～`CANDIDATE-UX-28`、`F-01`～`F-08` 已在上表的文件、代理、意图、账号或缓存行展开。`S-55`、`S-56`、`S-57` 仍保持原台账的历史索引语义，不能因为方案覆盖而宣称已验证。

## 4. 方案辩论

### 4.1 焦点、输入和全局快捷键

**方案甲：每个组件自行保护。**

- modal 在挂载时保存 `document.activeElement`，关闭时自行恢复。
- terminal 在自己的 keydown handler 中优先处理 `Ctrl+L`、`Ctrl+D`、`Ctrl+W`。
- browser、menu、settings 分别加 `stopPropagation` 和 Tab 限制。
- 优点是改动面小，单个组件可以快速验收。
- 反驳是焦点 owner 仍然分裂。浏览器 activate 期间 terminal 和 browser 可能同时认为自己 active。两个 modal 嵌套时，内层关闭会把焦点恢复给已经卸载的元素。Windows WebView2、Firefox popup 和手机 drawer 的 Escape 行为会继续出现分叉。按住 Ctrl/Shift/Alt 切换时，组件没有共同的 keyUp 释放记录。
- 拖放和终端粘贴无法知道当前 target 是否已经换代，局部 `stopPropagation` 不能保护后台副作用。

**方案乙：集中式 `FocusManager`，组件只注册适配器。**

- owner 栈记录 `environment_generation`、`connection_generation`、`viewer_generation`、`target_id`、触发元素和输入模式。
- 激活为 `request → activating → active → rollback`。`activating` 时阻止错误 target 输入，界面明确显示切换中。
- 全局快捷键先询问当前 owner。terminal、browser、editor 和 modal 各有自己的输入语义。切换时对旧连接发送 `keyUp`，失败时恢复触发元素或进入可恢复状态。
- 优点是焦点、键盘、拖放 target 和登录 popup 可以共享一个 owner。
- 反驳是集中管理器可能变成单点复杂度，错误的全局锁会让两个合法 split pane 不能同时工作。解决办法是区分“键盘输入 owner”和“后台 viewer owner”，允许两个 pane 保持 viewer，但同一键盘事件只允许一个明确 target。辅助技术和 IME 需要保留原生 focus，不得只依赖 CSS active。

**决定方向：方案乙，采用集中式 manager 加局部适配器。**

不采用全局 mutex。焦点锁只约束输入提交，不能撤销隐藏 pane 的传输租约。modal 关闭、登录 popup 返回、失败 rollback 和 mobile drawer 都必须返回原触发元素。该决定同时覆盖 `UX-TERM-GLOBAL-KEYS-01` 及本组所有 modal、menu、tab focus 编号。

### 4.2 浏览器 activate、Firefox 登录和 Chromium 并行

**方案甲：乐观切换。**

- 点击 tab 后立即把视觉 active 改为新 tab。
- 后端 activate、RemoteView 和输入连接异步追赶。
- 失败时直接回到旧 tab，迟到响应只按 tab ID 过滤。
- 优点是点击感觉快，代码不需要显示 pending 状态。
- 反驳是 tab ID 不足以区分同一 tab 的不同 connection generation。慢 CDP、popup、MFA 和 WebView2 新窗口期间，迟到回执可能把旧 tab 重新激活。用户以为自己在 Firefox 输入，实际键盘进入 Chromium。登录 job 的空 `previousID` 还会把两个空状态错误合并。
- 认证 URL 或 cookie context 可能被错误 owner 复用，形成 B/N 交叉风险。

**方案乙：事务式 activate。**

- 创建 `OperationContext`，包含 request ID、source target、destination target、provider、login owner、connection generation 和撤销条件。
- `activating` 阶段不向 destination 发送键盘和拖放事件。RemoteView、后端 active 和视觉 active 全部确认后才进入 `active`。
- 失败时回到 source 的已知状态。无法确认的外部 popup 或浏览器副作用进入 `unknown`，给出重新获取焦点、重试登录或关闭 popup 的动作。
- Firefox 登录 owner 与 Firefox tab 绑定，Chromium 只使用自己的 login context。切换不复制 cookie，也不把 Chromium 的未登录状态显示成全局账号状态。
- 优点是不会因为一次慢请求把输入和认证送错环境。
- 反驳是用户会看到短暂的“切换中”。如果锁住整个 Cage，等待会更难受。应只锁定目标输入，保留旧 pane 的只读画面和后台传输。超时要显示原因和可重试入口，不能无声回退。

**决定方向：方案乙。**

重点不是让 Firefox 或 Chromium 互相替代，而是让用户知道当前输入目标。主路径是 Firefox 登录、Chromium 并行资料浏览、Codex 终端来回切换，三者各自保持 owner。`FIREFOX-OAUTH-DUPLICATE-01`、`UX-LOGIN-POPUP-RETURN-01` 和 `BROWSER-AUTH-URL-PERSIST-01` 必须由同一 context 处理。

### 4.3 viewer、SSE、隐藏 pane 与长时资源

**方案甲：pane 切换就卸载并重连。**

- 隐藏 Firefox、Chromium 或终端时销毁 viewer、SSE 和部分 stream。
- 回到 pane 时重新加载最新内容。
- 优点是实现简单，短期内内存和事件监听器容易下降。
- 反驳是用户会经历“每次切回来都重新加载”。隐藏时正在进行的登录、下载、Codex 输出或音频会被取消。半开 SSE 在重新建立前可能丢事件，旧 viewer 还可能短暂写入新状态。每日反复切换会变成明显的操作阻力。

**方案乙：分层生命周期。**

- `environment_generation` 管 guest 环境，`connection_generation` 管真实连接，`viewer_generation` 只管当前 pane 的显示代次。
- 隐藏 pane 降低刷新频率，保留必要的 connection lease 和 operation lease。只有断线、取消或 target 变更才撤销副作用。
- viewer 重新可见时从最近确认的 sequence 或 cursor 补齐，不信任旧画面。SSE 半开由 heartbeat 和 connection owner 回收。
- `BoundedCache` 按 connection、session、viewer owner 设容量和 TTL。关闭 tab、断开环境和完成 operation 都执行 teardown。
- 优点是切换顺滑，长任务不因视觉隐藏而丢失，同时有明确资源预算。
- 反驳是后台连接会增加 CPU、内存和网络占用。若缓存边界只按全局数量，活跃 Codex 输出可能被错误淘汰。必须把活动租约和可淘汰历史分开，并在内存压力下先降刷新频率，再释放无 owner 的历史对象。

**决定方向：方案乙。**

该方案覆盖 `FIREFOX-HIDDEN-STREAM`、`BROWSER-SSE-NO-PANE-KEEPALIVE-01`、`UX-TERMINAL-INACTIVE-KEEPALIVE-01` 和 unbounded 族群。目标是切换不重载，资源增长有边界，connection teardown 必须真实释放引用。

### 4.4 文件、拖拽、下载和终端路径交付

**方案甲：pane、tab 或窗口变化就取消传输。**

- 只要用户切 tab、隐藏 pane、关闭 chooser 或切换 terminal，就取消上传或下载。
- 优点是取消语义容易解释，旧 target 不会收到文件。
- 反驳是用户拖拽书籍后想继续查资料时会被迫重做。大文件和 direct download 更容易出现零字节或部分文件。用户看不到取消原因，会重复点击并制造并发上传。取消不能替代权限和 owner 校验，仍然可能留下未回收源文件。

**方案乙：传输租约与交付租约分离。**

- `selection → stage → hash → transfer → deliver → ack` 逐段记录状态。传输阶段可以跨 pane 继续，交付阶段必须重新确认 target、tab、terminal、几何、ACL 和 connection generation。
- chooser、tab、window 和 terminal 各自有 owner token。finish 只表示传输完成，不表示已经贴入终端或写到最终路径。
- 目标断线、窗口关闭或 ack 未到时显示 `unknown`，源文件保留在受限暂存区，直到确认或用户选择安全回收。
- Windows 最终文件使用 temp、`FlushFileBuffers` 和原子 rename。文件 identity 包含 hash、大小、版本和 TTL，避免同尺寸替换误判。
- 优点是用户可以连续工作，文件不会因为视觉切换而丢失，安全边界也有明确回执。
- 反驳是状态更多，界面必须让用户理解“已上传但尚未交付”。如果界面只显示一个进度条，unknown 会被误认为卡住。需要显示阶段、目标和重试动作，并且限制并发流和内存峰值。

**决定方向：方案乙。**

同一设计覆盖 `WIN-FILE-01`～`WIN-FILE-14`、`DEB-DL-DIRECT-PARTIAL`、`MOBILE-UPLOAD-NO-CANCEL-01`、`BROWSER-DROP-COORDINATE-DRIFT-01`、`TERMINAL-ATTACHMENT-DISCONNECT-COMMIT-01` 和 `F-01`～`F-08`。拖放完成时不能继续使用开始时的坐标。隐藏 pane 可以传输，但最终 drop 或 paste 必须以当前 target 的几何和 lease 为准。

### 4.5 Codex 账号、session、归档和恢复

**方案甲：逐个接口修补。**

- 在 quota、owner、remove、archive、scheduler、mobile 和 recovery 入口分别加条件判断。
- 优点是每个 bug 的 diff 小，容易按编号提交。
- 反驳是单账号也会有多个 epoch、多个窗口和 guest manifest。一个入口修好后，另一个入口仍可能用旧 selected ID 或旧 quota。placeholder、stop、archive 和 purge 的状态机继续分裂。用户会看到 ghost tab 或结束后复活的 terminal。
- 逐接口判断无法保证账号锁撤销代理、浏览器 vault、Tailnet listener、终端输入和后台 job 的顺序。

**方案乙：AccountManager 与 CodexSessionState 统一身份和生命周期。**

- 单账号也持有唯一 identity subject 和递增 account epoch。roster、默认 `~/.codex`、selected account、quota、mobile pinned turn 和 guest schedule 都引用同一 epoch。
- session 使用 `created → starting → running → stopping → stopped/archived/unknown`。placeholder 与 TerminalID、owner、running 状态通过 durable journal 原子提交。
- 账号移除或锁定先撤销旧 epoch，阻断新副作用，再由 `GuestSchedulePublisher` 以 dirty marker 和 retry queue 收敛 guest manifest。
- 404、删除、归档、stop 超时和外部 writer 竞争进入终态或 unknown，不恢复已结束对象。
- 优点是单账号用户也不再看到“上一个身份”或旧 owner。移动端和桌面端共享同一事实来源。
- 反驳是迁移代价大，旧数据可能没有 epoch。迁移时应生成明确的 legacy epoch，禁止把缺失身份当作当前身份。任何无法确认的旧 job 只能显示 unknown，不能自动继续。

**决定方向：方案乙。**

用户只有一个 GPT 账号不降低状态复杂度。设备、窗口、guest 进程和登录 job 仍然会制造旧 epoch。该方案覆盖 `CODEX-QUOTA-STALE`、`CODEX-OWNER-STALE`、`CODEX-GHOST-TAB`、`CODEX-ALL-ACCOUNTS-DISABLED-01`、`CODEX-MOBILE-ACCOUNT-REMOVE-RACE-01`、`TERMINAL-RECOVERY-ENDED-STATE-01` 和归档、purge、schedule 族群。

### 4.6 Windows host、Debian guest、语言、时区、音频和编辑器能力

**方案甲：前端根据本地环境隐藏或显示按钮。**

- Windows UI 通过本机检测决定语音、编辑器、语言、时区、缓存维护和远程设置是否可用。
- 优点是前端改动直接，用户立即看到按钮变化。
- 反驳是 host、guest、remote Windows、Firefox 和 Chromium 的能力不同。按钮可以显示为可用，但 guest 尚未重启或浏览器仍用旧语言。用户会认为 Cage 失灵，反复点击造成重复 mutation。安全边界也可能被错误的 UI affordance 误导。

**方案乙：服务端和 guest 共同提供 `CapabilityMatrix`。**

- 每项能力返回 `supported`、`unsupported`、`pending-reboot` 或 `degraded`，并绑定 environment 与 connection generation。
- UI、API、菜单和快捷键使用同一矩阵。unsupported 不显示必然失败的入口，pending-reboot 显示需要重启的真实状态，degraded 给出当前可用范围。
- 时区显示同时带 host 与 guest 来源。浏览器语言分别记录 Firefox 和 Chromium，不把一个浏览器的语言状态冒充全局状态。
- 优点是 Windows host + Debian guest 的差异显式化，用户不会把虚拟机状态误解成 Windows host 设置。
- 反驳是能力矩阵可能过时。必须以 connection generation 失效，重连或 guest 重启后重新获取。缓存只保存短期快照，不能决定安全动作。

**决定方向：方案乙。**

该方案覆盖 `WIN-VOICE-01`、`WIN-OUTPUT-LINK-01`、`WIN-BROWSER-LANGUAGE-STALE-01`、`UX-TIMEZONE-DISPLAY-SPLIT-01`、`WIN-EDITOR-PORT-STALE`、`WIN-SETTINGS-PENDING-APPLY-01` 和远程 Windows 不支持等问题。文案必须明确写出 host、guest、浏览器和是否需要重启，不能笼统写成“Windows 设置”。

### 4.7 长时运行的缓存、事件和资源

**方案甲：定时清理。**

- 每隔固定时间清空旧 output、status、Firefox stream 和事件集合。
- 优点是实现直观，短时间内可降低内存。
- 反驳是清理时机和对象 owner 无关。正在使用的输出可能被删除，重连后无法补齐。定时器本身可能在 tab 关闭后继续持有引用。资源增长和用户可见状态会互相影响。

**方案乙：owner-scoped bounded cache。**

- 每个 cache、stream、watcher 记录 owner、generation、最后使用时间和是否被有效 lease 引用。
- 先淘汰无 owner 的历史，再降低隐藏 viewer 刷新频率，最后才释放可重建的中间状态。活动 Codex 输出、登录 context 和文件 transfer 不得被历史清理误伤。
- connection teardown、tab close、environment stop 和 operation completion 都调用统一 teardown。
- 优点是资源预算与状态语义一致，长时间创建数千 session 仍可预测。
- 反驳是实现需要监控和配额。必须记录淘汰原因和可重建依据，否则用户会看到“消失的旧输出”。可重建对象和不可重建对象要分开存放。

**决定方向：方案乙。**

适用于 `FIREFOX-RESOURCE-UNBOUNDED`、`CODEX-OUTPUT-SEEN-UNBOUNDED-01`、`CHATGPT-DESKTOP-STATUS-CACHE-UNBOUNDED-01` 及 `CANDIDATE-UX-26`～`CANDIDATE-UX-28`。不能用单一全局上限代替 owner 预算。

### 4.8 外部副作用、pagehide、停止、归档和持久化

**方案甲：错误就回滚。**

- 请求失败、窗口关闭或断线后撤销本地写入和外部动作。
- 优点是界面看起来保持一致，逻辑容易写成成功/失败两态。
- 反驳是浏览器导航、native action、外部进程、guest stop、文件 rename 和代理 gate 不都可回滚。回滚失败会产生双重副作用，重试可能重复执行。用户看到失败但外部动作已经发生，或者看到成功但 guest 仍在运行。

**方案乙：明确 commit point 与 `unknown`。**

- 每个动作标出排队、已接受、外部执行、已提交、已确认。commit point 前可取消，commit point 后只能查询或补偿。
- pagehide、断线、磁盘满和外部 writer 竞争不做假回滚。结果进入 `unknown`，提供查询、恢复或安全停止动作。
- `DurableJournal` 以文件和目录 fsync、原子 rename、版本检查和恢复顺序保存 intent。重启只恢复持有有效 lease 和 heartbeat 的 intent。
- 优点是结果不会被谎报，恢复可解释。
- 反驳是 unknown 增加用户决策。界面应显示影响范围、已知事实、下一步动作和是否安全重试，禁止把 unknown 变成灰色无响应。

**决定方向：方案乙。**

覆盖 `NATIVE-ACTION-PAGEHIDE-01`、`NATIVE-ACTION-CROSS-GENERATION-01`、`CODEX-ARCHIVE-STOP-RESULT-DROPPED-01`、`CODEX-PURGE-EXTERNAL-RACE-01`、`RUNTIME-CONFIG-STOP-NONATOMIC-01` 和诊断导出丢失问题。

### 4.9 代理暂停、网络重连和用户可见状态

**方案甲：只改网络 gate，UI 继续显示原状态。**

- 代理层 fail-closed，暂停或锁定时阻断连接。
- 优点是边界补丁集中，UI 不会牵涉网络代码。
- 反驳是用户会继续点击浏览器、Codex 和下载，看见长时间等待或错误。UI 仍显示已连接会诱导重复操作。恢复时旧 job 可能用旧 lease 重新开启 gate，形成安全与体验的双重问题。

**方案乙：GateLifecycle 与 UI 状态共用同一代次。**

- gate 使用 `closed/opening/open/closing/paused/revoked`，网络 generation 与 account epoch 一起传递给浏览器、终端和后台 job。
- pause、lock、revoke 先阻断新副作用，再 drain 旧连接。UI 显示暂停、重连中、已撤销或未知，不能伪装成在线。
- `EgressPolicy` 在 DNS、CONNECT/SOCKS、WebRTC、IPv4/IPv6/UDP 和 Windows relay 的最终边界再次检查。UI 只是状态呈现，不是安全边界。
- 优点是用户知道为什么操作不能继续，旧出口不会悄悄恢复。
- 反驳是状态传播面广。要避免每个 UI 组件自己解释网络状态，统一事件格式和 generation 校验。后台刷新订阅不能被误当成用户主动恢复联网。

**决定方向：方案乙。**

虽然本稿聚焦 U/B，`NET-SAFETY-PAUSE-RENEW-RACE-01`、`ACCOUNT-LOCK-ACTIVE-JOB-01` 和 `NET-WIN-RECONNECT-01` 不能脱离人体工学单独修。用户可操作证据和出口证据必须在同一验收剧本中出现。

## 5. 统一修复设计的取舍

### 5.1 必须共享的字段

所有浏览器、终端、文件、账号、代理和 native action 都至少携带以下上下文。

- `environment_generation`
- `connection_generation`
- `viewer_generation`，仅用于显示层
- `account_epoch`
- `project_id`
- `provider`
- `target_id`
- `intent_id`
- `request_id`
- `owner`
- `lease_expiry`

每个副作用必须在排队后、执行前和提交前再次验证。过期代次只能返回 `stale` 或 `unknown`，不能返回成功。

### 5.2 不能合并的层次

- viewer 隐藏不等于 connection 断开。
- transfer 完成不等于 file delivery 完成。
- 登录 popup 的窗口焦点不等于 provider account 已确认。
- account roster 更新不等于 guest schedule 已收敛。
- stop 请求被接受不等于 guest process 已停止。
- host timezone 改变不等于 Debian guest 或 Firefox 已应用。

把这些层次重新合并，会让局部测试看起来通过，却在连续使用中产生新的 B 问题。

### 5.3 与 Windows host + Debian guest 的特殊取舍

- Windows host 的系统时区、声音设备、文件 chooser 和窗口焦点是 host 事实。Debian guest 的 locale、时区、代理和浏览器进程是 guest 事实。UI 必须明确来源。
- Firefox 作为登录浏览器，Chromium 作为并行浏览器，两者不能共享未经授权的 cookie、认证 URL 或 active target。
- Windows WebView2、Firefox、Chromium 和 guest 浏览器的 popup 生命周期不同，不能用单一“窗口已打开”布尔值代表登录完成。
- Windows 文件桥需要处理临时文件、权限、同名覆盖、磁盘满和重启扫描。Debian 文件桥需要处理 UID、ACL 和受控目录。不能把两个平台的回收假设混为一谈。
- 长期运行的 Codex 输出、Firefox stream、音频和文件传输要有独立预算。Windows host 睡眠唤醒后，旧 connection generation 必须失效。

## 6. 建议的设计落地顺序

这里只给依赖顺序，不代表已经修改代码。

1. **先定不变量和结果状态**。定义 `confirmed`、`failed`、`cancelled`、`unknown`，明确 commit point、owner、lease 和代次关系。
2. **建立操作上下文和持久化基础**。统一 request、intent、account epoch、generation、idempotency key 和 durable journal。先解决迟到、重复、重启和外部副作用语义。
3. **建立边界基础**。落地 `EgressPolicy`、`GateLifecycle`、account lock drain、process owner 和 guest schedule 收敛。UI 只能消费结果，不能替代 gate。
4. **建立 FocusManager 与 Connection/ViewerLifecycle**。先保证 Firefox、Chromium、Codex 终端在切换时不会错收输入，也不会因 pane 隐藏而丢失长任务。
5. **建立 FileTransaction、ClipboardBroker 和 TerminalDelivery**。再处理拖放、下载、上传、剪贴板、终端路径贴入和 Windows chooser。
6. **接入 AccountManager、CodexSessionState 和平台 CapabilityMatrix**。清理 ghost、stale quota、旧 owner、语言/时区/音频/编辑器假状态。
7. **接入 owner-scoped bounded cache**。最后按照活动 lease、可重建性和平台资源预算处理长时间运行。
8. **最后才收敛 UI 文案和微交互**。文案必须展示真实阶段和来源，不能先做漂亮的成功提示再补状态机。

## 7. 独立反方组的辩论与验收门槛

进入产品修复前，独立组要分别反驳下列断言。

| 需要反驳的断言 | 反方要注入的场景 | 不能接受的结果 |
| --- | --- | --- |
| “激活完成后旧输入自然会停止” | 慢 CDP、Firefox MFA、Chromium 切换、按住 Ctrl/Shift/Alt、WebView2 popup | 输入进入错误 tab，修饰键残留，登录 owner 被覆盖 |
| “隐藏 pane 可以直接销毁连接” | Firefox 登录、Codex 长输出、隐藏下载、睡眠唤醒、半开 SSE | 切回必须重做，事件丢失，旧流写新 pane |
| “文件上传完成就是交付完成” | 大文件、同名覆盖、目标断线、PTY 短写、窗口关闭、磁盘满 | 唯一源文件被删，终端没有路径却显示成功，零字节文件被当成完成 |
| “一个账号不需要 epoch” | 双窗口、移动端 pinned turn、guest 重启、quota 延迟、账号锁定 | 旧 owner、ghost tab、旧 quota 或旧 job 继续出现 |
| “前端隐藏按钮就等于能力不可用” | Debian locale 未重启、Firefox/Chromium 语言分裂、远程 Windows、时区、音频设备、编辑器端口 | UI 显示已应用但实际未应用，重复点击造成状态覆盖 |
| “定时清理足以解决内存” | 数千 Codex session、关闭 tab 后 reconnect、隐藏 Firefox、长音频、连接重建 | 活跃输出被清理，旧引用继续增长，恢复读到旧缓存 |
| “所有失败都可以 rollback” | pagehide、native action、proxy pause、guest stop、外部 writer、磁盘满 | 外部动作已发生却报告失败，重复重试造成双重副作用 |
| “网络断开只需显示错误 toast” | pause 与 renew 并发、账号锁、IPv4/IPv6/UDP、DNS rebinding、Wintun 重连 | UI 显示在线，旧出口继续使用，用户重复点击触发旧 job |

反方组必须同时观察外部事实和用户可操作性。只看到界面没有越过边界，不能证明用户没有被送到错误 target。只看到 UI 顺滑，也不能证明文件、凭据、代理和进程没有越过 boundary。

## 8. 结论

本轮辩论支持以共享状态原语为核心的整合方案。

- 焦点、输入、登录和拖放使用 `FocusManager + OperationContext`。
- 浏览器、终端、Firefox、Chromium 和音频使用分层 `ConnectionLifecycle + ViewerLifecycle`。
- 文件、剪贴板和终端附件使用 `FileTransaction + ClipboardBroker + TerminalDelivery`。
- Codex 账号和 session 使用 `AccountManager + CodexSessionState + GuestSchedulePublisher`。
- Windows host、Debian guest、浏览器语言、时区、音频和编辑器使用 `CapabilityMatrix + IntentState`。
- 代理暂停、账号锁、重连和用户可见状态使用 `GateLifecycle + EgressPolicy`。
- pagehide、停止、归档、native action 和恢复使用 `DurableJournal + unknown`。
- 长时状态使用 owner-scoped `BoundedCache`，而不是无条件定时清理。

局部逐项补丁仍可作为实现任务的拆分方式，但不能改变共享状态模型。当前没有进入产品代码修改，也没有重跑已完成的测试。下一阶段应由主线召集安全边界、人体工学、运行时和回归反方组，对上述决定逐项提出反例和具体接口契约。只有反方组确认不会引入新的 U、B 或 N 问题，才进入代码修复与新的定向验证。

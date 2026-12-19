# Windows 主路径真实影响评估

日期：2026-12-19
分支：`codex-sandbox`
评估基线：当前工作区 `HEAD 3ad37e388b0705c1ef69e2d894e96586c3def2e7`
范围：Windows 11 主机、Debian 13 客机、Firefox 登录、Chromium 资料浏览、ChatGPT/Codex、终端、编辑器、语音、拖拽文件和代理/IP 闸门。

本文件是影响评估，不是修复方案批准，也没有修改产品代码。没有重复运行已经完成的测试。工作区中其他代理留下的未提交施工草稿保持原样。

## 判断规则

- **实际**：会在用户描述的一日流程中直接阻断、丢输入/文件、误导当前目标，或造成可到达的 IP、代理、凭据边界风险。值得进入施工清单。
- **间接**：只有在特定故障、长时间运行、手动改变设置或多窗口/多账号场景下才出现。保留登记，等同一条真实路径施工时一起验证。
- **无明显影响**：当前没有对应的日常动作、用户可观察后果或目标范围证据。暂不施工，不因为代码洁癖修它。

“暂不施工”不表示已解决。它表示在真实用户影响出现前不消耗改动风险。

## 直接进入施工清单

| 条目 | 影响 | 是否值得修 | 最小改法 | 回归风险 |
| --- | --- | --- | --- | --- |
| `WIN-VOICE-01` | 实际。Windows WebView2 拒绝麦克风，早晨的语音提问无法完成。 | 是 | 只补齐 Windows 主机到客机的麦克风授权、设备选择和回执，保持页面权限与 Cage 音频策略一致。 | 高。必须避免把宿主麦克风暴露给未授权页面，并确认没有改变客机输出路径。 |
| `FIREFOX-DISPLAY-FIXED`、`FIREFOX-HIDDEN-STREAM` | 实际。固定 1600×1000 帧且隐藏后仍传输，会让 Firefox 切换、滚动和分屏明显卡顿。 | 是 | 让可见 pane 传递尺寸或降帧/降质，隐藏时暂停或降频，重新显示时请求完整帧。 | 高。可能造成首帧黑屏、输入坐标偏移或恢复时画面不完整。 |
| `FIREFOX-RESOURCE-UNBOUNDED` | 间接到实际。多标签、媒体和长时间研究会抢占 Debian 的 Codex/终端资源。 | 是 | 只把 Firefox 加入已有浏览器资源预算，给 CPU、内存和 OOM 处理设界限。 | 中高。限制过严会杀掉用户正在看的页面，必须保留可见错误和恢复入口。 |
| `BROWSER-EVENT-HALFOPEN` | 实际。半开 SSE 会让浏览器标签、下载和焦点停在旧快照，用户只能重载。 | 是 | 加心跳截止时间，失联时有界重连和 `/browser/tabs` 快照回退。 | 中。要防止事件与快照重复应用，不能在切换时夺回错误 tab。 |
| `UX-CHATGPT-LOGIN-FOCUS-01`、`UX-LOGIN-POPUP-RETURN-01` | 实际。Firefox 登录 popup/回跳可能落到后台或错误窗格，用户看不到下一步。 | 是 | 登录请求携带当前 Firefox tab 和 opener owner，popup 回来只恢复原登录 tab，不改变用户已经选中的目标。 | 高。OAuth 回调、MFA 和 WebView2 新窗口拦截容易产生错误归属，必须保留失败重试。 |
| `FIREFOX-OAUTH-DUPLICATE-01` | 实际。反复登录或 MFA 重试会不断新建重复标签，造成用户迷路。 | 是 | 只按同一登录上下文复用或关闭重复 auth tab，不按全局 URL 粗暴合并。 | 中高。不同账号或不同 origin 不能被错误复用。 |
| `UX-BROWSER-ACTIVATE-INPUT-RACE-01`、`UX-BROWSER-ACTIVATE-ROLLBACK-01` | 实际。Firefox、Chromium、Codex 来回切换时，慢回执会把旧页面重新设为 active，下一次点击/输入投到错误目标。 | 是 | 切换期间显示 pending，后端确认后才提交 active，失败回滚并阻止 pending 目标收输入。 | 高。会影响所有 browser/terminal/editor 切换，必须保持当前用户主动选择优先。 |
| `UX-REMOTE-KEYS-SWITCH-RELEASE-01`、`WIN-BROWSER-INPUT-02`、`WIN-LOCK-INPUT-RESET-01` | 实际。Ctrl/Shift/Alt 或鼠标按钮在切换、锁屏、粘贴后残留，会让后续输入持续错误。 | 是 | 在切换、锁屏和 reset 前按目标连接补发所有 keyUp/button-up，再清空状态。 | 中高。补发必须只发给旧目标，不能把释放事件注入新 tab。 |
| `BROWSER-UPLOAD-TAB-SWITCH-01`、`BROWSER-DROP-COORDINATE-DRIFT-01` | 实际。拖书籍/图片时切 tab 或滚动，完成动作可能投到旧 tab 或旧坐标。 | 是 | 上传可以继续，但最终 drop/paste 前重新确认当前 tab、目标几何和连接代次。 | 高。需要防止重复上传和把文件送进错误页面。 |
| `TERMINAL-ATTACHMENT-DISCONNECT-COMMIT-01` | 实际。终端断线时界面可能显示路径已经贴入，Codex 实际没有收到。 | 是 | 终端连接和代次仍有效且收到确认后才标记完成，否则显示未确认并保留一次可重试交付。 | 高。不能自动重复执行可能带副作用的命令。 |
| `CANDIDATE-UX-22` | 实际。Windows 桌面文件请求在桥接动作成功前就记为 handled，短暂断线后请求被静默跳过。 | 是 | 只在桥接成功或收到明确取消回执后标记 handled，失败保留可见重试。 | 中。必须避免重复打开或重复上传已经完成的请求。 |
| `WIN-FILE-OPEN-EXPIRY` | 实际。用户在浏览器、Codex、编辑器之间切换超过一分钟后，待打开文件被静默丢弃。 | 是 | 延长到合理的人类切换窗口，或过期时显示可重试状态，不再静默删除。 | 低中。TTL 过长会增加临时请求，需要有界清理。 |
| `WIN-EDITOR-PORT-STALE` | 实际。编辑器崩溃后复用旧端口，恢复编辑器会持续失败。 | 是 | 启动前检查端口归属，失效或占用时使用动态端口，成功后再原子更新缓存。 | 中。必须防止连接到其他项目或其他本地进程。 |
| `WIN-OUTPUT-LINK-01` | 实际。Windows WebView2 拦截新窗口后，Codex 输出中的文档/研究链接没有页面也没有错误。 | 是 | 把确认过的链接导入 Cage 浏览器 tab，失败时显示可理解的状态。 | 中。链接仍需受 Cage 出口和安全策略控制，不能无条件外开。 |
| `CANDIDATE-UX-23` | 实际。终端断线期间输入被吞掉，没有未送达提示，用户会误以为代码已执行。 | 是 | 断线时明确阻止输入并提示，或使用有界、带终端代次的待发送队列。 | 高。自动重放命令可能重复副作用，默认应提示而非盲重放。 |
| `CODEX-GHOST-TAB`、`CODEX-PANE-STALE-404-01`、`TERMINAL-RECOVERY-ENDED-STATE-01` | 实际到间接。晚上的 Codex 工作会看到已归档/已结束的假行，重启后甚至复活旧终端。 | 是 | 成功的空列表与读取失败分开，结束/删除回执确认后清理侧栏，恢复前核对真实运行状态。 | 高。不能因为一次读失败就删除仍在运行的会话，也不能复活已结束进程。 |
| `BROWSER-AUTH-URL-PERSIST-01` | 实际。手动导航到 OpenAI auth URL 时，state/code 等敏感查询可能写入恢复状态。 | 是 | 持久化前识别 auth URL，去除敏感查询，只保留登录上下文所需的短期引用。 | 高。不能破坏合法 OAuth 回跳，也不能把 token 写入日志、SSE 或恢复文件。 |
| `NET-SUBSCRIPTION-EGRESS-PRIVATE-01` | 实际的安全边界风险。客机订阅 URL 或重定向到私有/保留地址时，当前路径缺少统一目标过滤，可能触达不应到达的地址。 | 是 | 在代理握手前复用已有保留地址拒绝规则，覆盖数值 URL、DNS、重定向和上游 CONNECT/SOCKS。 | 高。错误拒绝会让订阅失效，必须区分允许的公网控制面和客机数据面。 |
| `NET-SAFETY-PAUSE-RENEW-RACE-01` | 实际的安全边界风险。用户暂停时，已通过预检查的 monitor 可能继续续租并短暂重新开放 gate。 | 是 | 在续租提交点再次检查 pause/lock/generation，暂停优先且 fail-closed。 | 高。会影响所有代理切换和恢复流程，必须同时检查旧长连接。 |
| `NET-WIN-RECONNECT-01` | 实际到间接。Windows relay 断线重连可能留下旧 adapter/路由，全天切网后只能重启客机。 | 是 | 重连时只清理和重建本 relay 所有的 adapter、地址、路由、DNS，失败保持 gate closed。 | 高。清理错误可能影响宿主其他网卡，必须按 owner 精确识别。 |
| `NET-WIN-WINTUN-SEND-DROP-01` | 实际到间接。relay 丢包却继续报告 ready，浏览器/Codex 只表现为卡顿，用户无法知道网络状态。 | 是 | 发送失败或 ring 不可用时关闭 relay 和 gate，向上层报告明确原因并允许恢复。 | 高。错误处理会触发重连，必须防止短暂丢包造成无限重启。 |
| `NET-19`、`NET-20` | 间接到实际。宿主代理变量继承或 packet relay 失败可能让 CLI/浏览器走错出口，或在 relay 崩溃后继续保持错误状态。 | 是 | 先清洁子进程环境并验证 relay/gate 状态，任何不确定都关闭出口；不要把 `--no-proxy-server` 当成隔离证明。 | 高。Git/npm/pip/gh、语言服务和浏览器启动方式不同，需保持用户正常联网。 |

## 保留登记，等真实路径或特定故障再施工

| 条目 | 影响 | 是否值得现在修 | 原因 |
| --- | --- | --- | --- |
| `WIN-CLI-CREDENTIAL-PLAINTEXT-01` | 间接。只在 Windows 非默认账号启动、桥进程崩溃或断电时暴露明文凭据风险。 | 暂不单独施工，纳入下一次 Windows 账号/进程边界批次。 | 当前日常描述是单一 GPT 账号，先和账号锁、进程退出一起做完整负对照，避免只改清理而破坏正常启动。 |
| `FIREFOX-DNS-TRR-POLICY`、`FIREFOX-DNS-CANCEL-BACKGROUND` | 间接。用户手动开启 Firefox TRR 或快速取消大量导航时才会触发。 | 值得保留，等代理/IP 批次施工。 | 这是网络边界项目，需要外部 DNS/出口观察，不能只改 Firefox 偏好设置后宣称隔离。 |
| `WIN-CLIPBOARD-READ-RETRY-01`、`LINUX-CLIPBOARD-IMPORT-WORLD-READ-01` | 间接到实际。图片/书籍资料复制和多用户 Debian 权限场景会触发。 | 值得修，但和文件交付批次一起做。 | 剪贴板读取、ACL、重试和文件回收必须保持同一来源/目标归属，单独补一个重试容易造成重复粘贴。 |
| `WIN-SETTINGS-PARTIAL-APPLY-01`、`WIN-SETTINGS-PENDING-APPLY-01`、`WIN-BROWSER-LANGUAGE-STALE-01`、`UX-WINDOWS-SYSTEM-LANGUAGE-MISLABEL-01` | 间接。只有用户改时区、区域或语言时才会阻断，日常使用不必频繁修改。 | 值得修，但不是当前日常第一施工项。 | 先把 host、guest、浏览器和待重启状态分开，再处理事务性回滚，避免 UI 显示已应用而安全检查持续失败。 |
| `CODEX-QUOTA-STALE`、`CODEX-OWNER-STALE`、`CODEX-REMOVE-SELECTION`、`CODEX-ALL-ACCOUNTS-DISABLED-01` | 间接。用户只有一个 GPT 账号，正常不切换账号时不一定能看见。 | 暂不单独施工。 | 保留为单账号负对照。只有出现旧额度、错误 owner 或“无可分配账号”时才进入实际修复，不能为理论上的账号复制先引入大改动。 |
| `ACCOUNT-DEFAULT-CACHE-EPOCH-01`、`ACCOUNT-LOCK-ACTIVE-JOB-01`、`ACCOUNT-LOCK-TAILNET-ACCESS-01` | 间接到实际。账户锁、代理长作业或 Tailnet 同时运行时才会影响安全。 | 值得修，但应与真实锁定/暂停路径一起处理。 | 这些是 IP/凭据边界，不应被“单账号”排除，但也不应先做一个脱离入口的全局框架。 |
| `FIREFOX-RESOURCE-UNBOUNDED`、`CODEX-OUTPUT-SEEN-UNBOUNDED-01`、`CHATGPT-DESKTOP-STATUS-CACHE-UNBOUNDED-01` | 间接。长时间、数千会话或多媒体才会显著。 | 先观察，再按真实增长证据修。 | 没有资源曲线时直接设硬上限会删掉用户仍要回看的历史。 |
| `CANDIDATE-UX-24`、`CANDIDATE-UX-25` | 间接。收藏反复打开或地址栏输入期间发生导航时才明显。 | 可以随浏览器导航批次处理。 | 属于操作顺手程度，不能优先于登录、切换和文件交付阻断。 |
| `UX-TERM-GLOBAL-KEYS-01`、大量通用 modal/键盘焦点条目 | 间接。只在特定快捷键和键盘工作流下出现。 | 先保留，等登录/切换焦点修复后再复核。 | 先修基础输入 owner 后，很多焦点问题可能自然消失，逐个补丁会重复改动。 |
| `WIN-VOICE` 以外的音频重连、设备音频细节 | 间接。只在声音连接被取消、睡眠或切换时出现。 | 纳入语音批次，不单独先改。 | 先保证主机麦克风与客机输出的真实能力，再处理重连细节。 |

## 当前不因代码洁癖施工

以下登记仍可留在台账，但在目标用户流程中没有当前可见后果或属于明确范围外，因此本评估不给它们施工许可。

- Cloud Desktop、T3 Code、Orca、Science、移动端专属条目，以及 macOS 专属条目，不代表 Windows host + Debian guest 的日常主路径。
- 只在历史摘要中存在、没有当前源码坐标和复现动作的 `S-09`～`S-23`，保持 `historical-index-only`，不能伪装成当前可修 bug。
- `CANDIDATE-UX-18` 的设备指纹诊断收集，目前只有本地诊断代码证据，没有证明它被发送给外部站点。先做数据流确认，不因“可能指纹”直接改浏览器。
- 纯文案、协议大小写、可访问性细节、没有对应日常动作的排序或缓存微优化，不作为本阶段修复目标。
- 之前提出的通用 `OperationContext`、`DurableJournal`、`FocusManager` 等大框架不是用户影响本身。除非某个具体条目有实测阻断或边界风险，否则不先建框架再寻找用途。

## 结论

当前不是“所有登记都必须马上修”，也不是“已经没有问题”。真实 Windows 一日流程中最值得先处理的是：

1. Firefox 登录和 Firefox/Chromium/Codex 切换时的目标、焦点和输入归属。
2. Firefox 卡顿、半开事件流和隐藏视图仍占资源。
3. 书籍/图片拖拽、桌面文件请求、终端附件交付和断线输入不能静默丢失。
4. Windows 键盘/锁屏状态必须在切换时释放。
5. ChatGPT/Codex 语音入口必须能真正使用。
6. 代理订阅私网旁路、暂停续租、Windows relay 重连和 Wintun 失败必须保持 fail-closed。
7. 认证 URL、代理/凭据环境和临时文件不能跨边界泄露。

这些项目每一项都能对应用户一次明确操作或一次明确网络/凭据故障。其余条目先保留登记，等出现同一类真实影响后再合并施工，不因为“源码看起来不够优雅”而扩大改动面。

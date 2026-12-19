# 真实文件工作影响评估（2026-12-19）

## 结论先行

本轮只做源码和现有登记的影响筛选，没有修改产品代码，也没有重跑已经完成的测试。筛选标准是 Windows 主机用户在同一 Cage 中反复查资料、复制书籍/图片/代码、切换 Chromium/Firefox/终端，以及 Debian 客机上运行浏览器和终端时，是否会出现以下结果：

- 文件实际没有交付，但界面报告成功。
- 用户必须重复选择、重复拖放或重复复制才能完成本来正常的操作。
- 文件进入了不应读取它的客机用户或留下无法回收的敏感副本。

符合这些条件的条目才进入施工候选。只表现为内部结构不够漂亮、需要断电或特定竞态才可能出现的条目，不进入当前施工批次。

## 现在可以施工的真实影响项

| 编号 | 真实影响 | 源码依据 | 最小修复方向 | 只做针对性验收 |
| --- | --- | --- | --- | --- |
| `LINUX-CLIPBOARD-IMPORT-WORLD-READ-01` | Debian 客机导入的书籍、图片和代码副本由 `0755` 目录和 `0644` 文件承载。同一客机内的第三个普通 UID 可以枚举并读取，属于实际隐私边界破坏。 | `internal/cage/shared-clipboard.py:243-267` | 让导入根目录、子目录和文件只对两个受控共享账号及其共享组可读。不要直接把权限改成仅 owner，先确认 `cage` 与 `cage-browser` 的组/ACL，否则会把正常跨浏览器剪贴板一并打坏。 | 在 Debian guest 用第三个 UID 读取必须拒绝。`cage` 与 `cage-browser` 仍能交换文件。重启、回收和失败导入都保持同样权限。 |
| `TERMINAL-ATTACHMENT-DISCONNECT-COMMIT-01` | 附件已经落盘但终端 WebSocket 在 `finish` 和 `terminal.paste` 之间关闭时，UI 仍报告“路径已插入终端”。晚间编程会把后续命令粘到错误或不存在的终端，用户无法凭状态判断文件是否真的交付。 | `ui/src/views.jsx:760-782` | 在 `finish` 返回后、调用 `paste` 前再次验证同一个终端连接和 pane 代次。验证失败时保留附件、明确报告“未插入”，给一次重试，重连后不能自动重复粘贴旧路径。 | 注入 finish 后断线、关闭终端、重连后再粘贴三种情况。成功路径只粘贴一次，失败路径不显示成功。 |
| `HOST-FILE-SELECTION-CONSUME-01` | Windows 原生文件选择 token 在真正上传前就被删除。主机、客机或控制通道在传输开始前短暂断开时，已选的一批书籍/图片丢失，只能重新打开系统选择器。Linux 桌面桥有同样的先消费顺序。 | `desktop/windows/MainWindow.cs:768-783`、`desktop/linux/cage-desktop.c:972-986`、`ui/src/file-transfer.js:17-32` | 把选择 token 保留到上传成功或明确取消。传输中标记为 in-flight，失败后保留一次有界重试租约，不能让同一 token 同时启动两次上传。 | 选择后立即断开、恢复后重试、重复点击和过期四种情况。成功只交付一次，失败能重试且最终过期。 |
| `BROWSER-UPLOAD-TAB-SWITCH-01` | 在 Chromium 网页 A 开始文件选择后切到网页 B、Firefox 或终端，后端用全局 active tab 拒绝 finish。用户在查资料和提交文件之间切换是日常流程，当前结果是上传失败并要求回原页重做。 | `internal/cage/browser-agent.mjs:1045-1055`、`ui/src/main.jsx:2705`、`ui/src/browser-uploads.jsx:7` | 保留请求所属 tab、session 和 DOM 目标。允许在 tab 仍存在且 session 未变时完成到原 tab，或在 UI 中明确提供“返回原页继续”，不要简单移除所有 active 校验以免把文件交给错误页面。 | A 开始后切 B、切 Firefox、切终端和两个 tab 并行上传。只能交给创建请求的 tab，原 tab 被关闭时要可解释失败和安全取消。 |
| `WIN-FILE-CHOOSER-CROSS-TAB-CANCEL-01` | 两个工作台窗口同时轮询同一 Windows chooser 时，旧窗口可能在新窗口提交期间调用无条件 cancel，导致正在提交的批次和临时文件被删，A 窗口最终交付失败。 | `scripts/guest-os/guest-clipboard-windows/WindowsDesktopFiles.cs:108-149,230-270`、`ClaudeWindowRpc.cs:278-282` | cancel 只能由当前 chooser 持有者执行，至少拒绝 `Submitting` 状态的旧取消；使用短租约或窗口实例 token 区分两个轮询者。 | 两个窗口同时轮询，A 提交、B 处理旧状态。A 只能完成一次，B 得到已认领/已结束状态，不能删除 A 的批次。 |
| `BROWSER-DROP-COORDINATE-DRIFT-01` | 拖放坐标在开始时按 viewport 比例保存，长文件传输结束后按新的 viewport 重算。用户等待时滚动、调整窗口或分屏，会把文件投到错误位置，且页面没有告诉用户坐标已失效。 | `ui/src/remote-input.js`、`ui/src/file-transfer.js:17-32`、`internal/cage/browser-uploads.mjs:78-96,108-120` | 为 drop 请求保存目标 frame/元素几何和滚动证明。完成时证明仍匹配才派发，失配时要求重新定位并保留已上传字节，不能静默投到页面主体。 | 大文件传输期间滚动、resize、分屏和布局变化。匹配时只 drop 一次，失配时显示可恢复提示，不伪造成功。 |
| `WIN-FILE-OPEN-EXPIRY` | 主机文件打开请求 60 秒未认领就静默过期。用户在 Chromium、Firefox、Codex 或编辑器之间切换超过一分钟后回到 Cage，项目文件请求消失，没有重试提示。 | `scripts/guest-os/guest-clipboard-windows/WindowsDesktopFiles.cs:153-161,188-195`、`ui/src/browser-downloads.jsx:75-105` | 轮询恢复时返回明确的 expired 状态和重新打开入口，或把 TTL 与工作台隐藏时间协调。不要把过期当成普通空列表。 | 隐藏窗口超过 60 秒、恢复轮询、重启后分别确认状态可见并能重试，未认领请求最终有界清理。 |
| `FIREFOX-CLIPBOARD-MEDIA` | 独立 Firefox 的 RemoteView 当前拒绝图片/文件粘贴。用户只能先转文本或切回 Chromium，直接影响中午书籍、截图和资料研究。该项跨浏览器组件，但属于真实文件交付阻断。 | `ui/src/views.jsx:160-181` | 如果 Firefox 继续作为登录和研究浏览器，接入已有文件/图片传输链。短期不能接入时，粘贴入口必须明确显示限制和替代操作，不能只吞掉输入。 | Firefox 文字、图片、单文件、多文件各一条路径。成功交付到 Firefox 当前页面，失败显示原因且不留下隐藏上传。 |

## 需要目标机证据后再施工

这些源码迹象可能影响一整天大量文件工作，但当前登记只证明代码路径，尚未证明在目标 Windows/Debian 版本上会稳定复现。先做一次最小现场采样，达到“文件错误、空间增长或回执丢失”再施工。

| 编号 | 先观察什么 | 当前判断 |
| --- | --- | --- |
| `WIN-FILE-01` / `WIN-FILE-02` | 从早到晚多批次上传后，客机运行盘和 `Uploads`/retained 目录字节是否持续增长，取消、导航和重启后是否回收。 | 真实长期空间风险，不能凭代码洁癖直接加总配额。 |
| `WIN-FILE-03` / `WIN-FILE-06` / `WIN-FILE-07` / `WIN-FILE-09` / `WIN-FILE-10` | 下载失败、窗口关闭、客机重启后，source、附件目录和 manifest 是否留下孤儿，是否能按回执重试。 | 只有确认孤儿或敏感源长期存在才施工。 |
| `WIN-FILE-08` / `DEB-DL-DIRECT-PARTIAL` / `DEB-DL-DIRECT-ZERO` | 模拟直接写最终名的分块下载，比较工作台“已保存”时的长度和 SHA-256。 | 一旦出现前缀文件被当成完整文件，属于真实数据损坏，应单独修 watcher。 |
| `WIN-FILE-11` | Windows 客机强制重启/断电后的最终文件长度、哈希和目录项。 | 只有能看到半持久文件才施工临时文件加 FlushFileBuffers。 |
| `WIN-FILE-12` / `WIN-FILE-13` / `WIN-FILE-14` | 多文件第 N 项中断、源被替换、image 目录删除失败后的 UI 回执、重试和孤儿目录。 | 先确认用户是否收到“成功但不可重试”或空间残留。 |
| `WIN-FILE-04` | 在 Windows 资源管理器中测试 `CON`、`NUL`、尾随点/空格、Unicode 规范化和重名。 | 当前 `AttachmentsRpc.NameValid` 已覆盖大部分保留名。不要因旧登记直接重复修，需先证明仍有漏网名。 |
| `WIN-FILE-05` | finish、deliver、cancel 并发时检查最终文件是否被删、哈希是否完整、回执是否可重试。 | 竞态需要可复现的错误结果才进入施工。 |

## 暂不施工的类别

以下内容在没有用户可感知结果或目标机证据前，按代码清洁度处理：

- 只涉及内部 Map、manifest 的理论无界增长，但没有观察到内存、空间或陈旧状态影响。
- 只要求更换抽象层、增加通用 operation/journal/lease 框架，却没有对应的真实文件入口和可复现错误。
- 只在断电、强杀或不支持的第三方文件系统上才可能出现的完整性假设，且没有现场样本。
- 历史版本已经有修复、当前源码路径不同或只能从旧复现推断的条目。

## 推荐施工顺序

1. 先修 `LINUX-CLIPBOARD-IMPORT-WORLD-READ-01`，这是已有明确权限结果的 Debian 文件隐私问题。保留 `cage`/`cage-browser` 共享能力，先用受控组或 ACL 设计，不做 owner-only 粗改。
2. 同一批或紧邻批次修 `TERMINAL-ATTACHMENT-DISCONNECT-COMMIT-01` 和 `HOST-FILE-SELECTION-CONSUME-01`。它们都会造成“文件已处理但用户实际没有拿到”的直接错误，修复面小，能用故障注入验证。
3. 再处理 `BROWSER-UPLOAD-TAB-SWITCH-01`、`WIN-FILE-CHOOSER-CROSS-TAB-CANCEL-01`、`BROWSER-DROP-COORDINATE-DRIFT-01`。这批重点是跨窗口/跨 tab 的操作归属，先定清原始 tab 和操作租约，再动实现。
4. 最后处理 `WIN-FILE-OPEN-EXPIRY-01` 与 Firefox 图片/文件粘贴。它们主要是可恢复性和体验阻断，不应通过无限延长 TTL 或隐藏失败来掩盖状态。
5. `WIN-FILE-01/02/03/06/07/08/09/10/11/12/13/14` 统一等一次目标机文件、哈希和目录采样，再决定是否施工。这样不会为尚未影响用户的“可能残留”造出新的清理竞态。

## 本轮边界

没有因为登记里出现 `WIN-FILE-*` 就把所有条目当成同等 bug。上表的“现在可以施工”是源码已经能说明用户结果会错或权限会越界的项。第二表保留了真实风险，但明确需要 Windows 11 客机、Debian 客机和长时文件工作流证据后再动代码。

# Codex Cage 持续审查与验收记录

本轮 persistent 6.3 Astra swarm 的两类问题总账见 [codex-cage-swarm-2026-12-17.md](codex-cage-swarm-2026-12-17.md)。

## 2026-12-17 集中修复

本轮 6.3 Astra 只读复核后，先修复了四条用户路径。首次读取会话失败时，首页保留错误状态和重新读取入口，不再显示为空列表。下载面板用请求代次丢弃迟到的已保存位置响应。恢复工作时已结束的终端不再被当作可复用终端，恢复失败也保留原有焦点记录。ChatGPT 目录选择器跟随当前工作项目，选择器打开期间会拦截工作台的重复打开快捷键。

前端 542 项测试、Lint 和生产构建均通过。真实 Windows 宿主、Debian 客机和官方 ChatGPT 登录仍需实机验收。

本轮继续修复了三项边界。ChatGPT 的凭据、画面调整和 VNC 路由在客机停止或尚未连接时先返回明确的 409。主机侧维护代理拒绝字面 IPv6 目标。另存为已经写入目标文件但历史登记失败时，向桌面端返回已保存路径和警告，不再把成功覆盖误报成整体失败。仅有压缩 Codex 历史且 CLI 不支持删除时，删除请求会保留连接和历史并返回重试提示。

补充验证通过。`codex_sessions_test.py` 41 项、前端 542 项、Lint 和 Python 编译检查通过。标准 Go 编译器仍未提供，Go 改动完成静态核对，未宣称 Go 测试通过。

文件传递轮询的响应上限按用途拆开。普通文件操作继续限制在 64 KiB，桌面请求快照提高到受控的 1 MiB，避免较多下载记录或长路径阻断新的目录选择。浏览器下载记录现在持久保存开始时间，工作台首次轮询拿到已完成的小文件时可以识别为本次打开后产生的下载并触发保存。

`browser-downloads.test.mjs` 5 项、桌面文件服务 Python 测试 9 项通过。前端 542 项和 Lint 继续通过。

共享项目的 Git 检查已调整为共享目录专用的 `core.checkStat=default`。审查中发现 `minimal` 在主机替换文件并保留大小和整秒修改时间时会让客机暂存旧字节。项目移除脚本和范围限定保持不变。真实 Windows 外部编辑器、Debian 客机和不同文件系统的字节一致性仍需目标环境复跑。

## ChatGPT 和 Codex 图形窗口的项目选择

基线 `codex-sandbox@5ff8592549803cf50df03948881303fd18e39d73`。按用户指定继续审查当前代码，验收范围为工作台页面、项目控制器与目录交付组件。本节补清前一轮 S-54 的操作入口。 [运行证据](audit/evidence/runtime-controls.md#图形项目选择与目录交付复跑)

| 用户点的位置 | 当前代码实际连接的功能 |
| --- | --- |
| 左边「项目」中的项目名或编辑器按钮 | 项目名更新工作台的 `selectedProject`，编辑器按钮打开指定目录的 code-server。S-54 中 Beta 编辑器确实接到 Beta；接着按快捷键新建的普通终端或 Codex CLI 会话请求仍用了先前在侧栏选中的 Alpha。见 `ui/src/main.jsx:2325,openEditor:1160–1169`。 |
| 工作台的「最近会话」和项目下的旧会话 | 工作台读取 `/api/cli/sessions?providers=codex`，从此处继续的是 Cage 管理的 Codex CLI 会话。工作台可以把这条会话连接到相应终端，见 `ui/src/main.jsx:256,openSessionTerminal:1058–1082`。 |
| 「ChatGPT / Codex」图形窗口中打开文件夹 | 窗口显示客机中运行的 ChatGPT 应用。应用请求选择目录后，工作台显示「选择工作项目」，把用户确认的目录经 `internal/workbench/file_input.go:fileInputAction:287–305,326–331` 映射给客机。`internal/cage/desktop-files.py:choose_directory:198–208/deliver:577–589` 用请求 ID 向文件选择窗口返回一个目录 URI。返回值能表明目录交付进度；应用中的活动项目和旧对话由应用管理。 |

生产页面的正常对照中，侧栏选 Beta 只改工作台的选择。应用随后发起目录请求时，选择器默认使用已保存的工作台路径 Alpha（`ui/src/project-dialog.jsx:21–25`）。在该弹窗明确选 Beta，提交的就是 Beta。如果直接接受默认项，交付 Alpha。Beta 绑定的第二个目录在列表里作为说明展示，图形选择器只能逐项目选择默认目录。共享服务可以同时连接这些成员目录，交给应用的本次选中结果仍是一个目录。 [项目目录连接](../../internal/workbench/projects.go#L61)

**S-57 · P2 · 图形项目选择期间短暂读取失败，恢复后已选目录被换回默认项。** `ui/src/browser-downloads.jsx:useDesktopFiles:108–118,161–176` 在请求列表出现错误时清空 `uploads`。`ui/src/chatgpt-desktop.jsx:36–37,215–227` 因而卸载弹窗。相同 ID 重新读到时，`ui/src/project-dialog.jsx:24–25` 从已保存的工作台路径重新初始化。生产页面中，选 Beta 后在确认前让读取返回一次 503。原弹窗消失，下一次成功读取同一请求后默认变成 Alpha，随后点击「使用此项目」发送了 Alpha。对照组无错误时完整提交 Beta。拟验收的行为是同一待处理请求短暂读取失败后保留用户已选目录，并单独处理客机确认关闭或取消的请求。

**S-58 · P2 · 应用选项目弹窗开着时再按 `Ctrl+O`，工作台的确认按钮会提交另一个弹窗。** `ui/src/main.jsx:1666–1723` 的快捷键守卫识别工作台 `projectDialog`，应用的目录弹窗由 `ui/src/chatgpt-desktop.jsx:215–228` 单独渲染。两个 `ProjectDialog` 都把提交按钮连到 `open-project`，见 `ui/src/project-dialog.jsx:184–187,199–204`。生产页面复现两个同 ID 表单并存。应用选择框里选了 Beta，后来弹出的工作台「打开项目」框勾着 Alpha；点后者的确认按钮，发出的却是 Beta、`activate:false`，随后把 Beta 交给原应用目录请求。单独使用 `Ctrl+O` 时正常提交 Alpha、`activate:true`，没有应用目录交付。拟验收的行为是一个确认按钮只处理其所在窗口的选择，并避免待确认的应用选择被工作台快捷键干扰。

## Windows 切项目和找回会话（2026-12-16）

基线 `codex-sandbox@2e70eb43a570653f482a098962945db840295b04`。用户已表示上一轮第一项可以接受。本轮接着验证项目编辑器、新建终端和会话续作。6.3 Astra 先检查从编辑器创建终端的目录，主审复验普通终端并补测 Codex 会话、侧栏和归档。 [本轮运行证据](audit/evidence/runtime-controls.md#windows-项目目录和会话导航复跑)

**S-54 · P2 · 切到另一项目的编辑器后，快捷键新建终端沿用原选中项目。** `ui/src/workspace-sidebar.jsx:439–462` 的项目名按钮会设置项目，编辑器按钮只开编辑器。`ui/src/main.jsx:openBrowserTab:636–650` 更新标签焦点，`contentWorkspace:437–442` 只为终端从活动标签取目录。`newTerminalHere:1135–1137`、快捷键 `1729` 和 `createTerminal:765–769` 据此提交目录。`ui/src/terminal-menu.jsx:67–73` 未显示目标项目。生产工作台的 Windows 上下文中，侧栏原选 Alpha，打开 Beta 编辑器后按 `Ctrl+Shift+Enter`，普通终端和 Codex 会话的创建请求都写 Alpha。显式选中 Beta 再打开同一个编辑器，普通终端进入 Beta；编辑器和侧栏原属同一项目的对照也正确。用户可能以为即将操作的是眼前文件所在项目。普通终端生产处理器会将请求目录交给 `internal/workbench/terminal_service.go:createTerminalLocked:682–700` 的项目连接流程。本轮观察了真实页面和提交的目录，实际客机终端及编辑器内按键转发待 Windows 实机复核。候选验收时让工作台快捷键以当前编辑器工作目录为默认，并向用户显示将打开的实际目录。

**S-55 · P3 · 活动会话排在项目侧栏第六条以后，重开时侧栏可能没有选中项。** `ui/src/session-order.mjs:projectSessionRows:22–27` 优先应用用户手动顺序，`ui/src/workspace-sidebar.jsx:122–130,429–431,493–501,525–535` 重开时默认只展示五条；自动展开项目本身没有展开整个历史列表。生产页面的七条合成会话中，将当前会话移到第七条后收起列表，主区域继续显示原终端，侧栏不再显示该行。重开依旧回到原终端，再点「展开显示」可看到同一条选中行，全程没有创建或打开会话请求。前五条的对照重开后仍有选中行。界面应能定位当前会话，同时保留用户排定的顺序。

**S-56 · P3 · 取消归档当前筛选项目的最后一条会话后，列表自动切到所有项目。** `ui/src/cli-sessions.jsx:ArchivedSessions:109–132` 成功后移除该行。`146–155,170–174` 在当前项目不再出现在剩余结果时回退到全项目。选 Alpha 后取消归档最后一条，界面提示成功，列表出现原先过滤掉的 Beta；还有一条 Alpha 的对照保留筛选。两组均只有一条 Alpha 恢复请求。建议让当前项目筛选保留在空结果状态，用户可主动切换范围。此处观察的是范围变化；每次操作的恢复对象均正确。

## Windows 保存成果、编辑项目和找回工作（2026-12-16）

复核基线 `codex-sandbox@9ce96eddd92901e7e5d1d0a0aa692724e2f1f3fc`。主审重跑生产工作台和下载控制器。6.3 Astra 独立从项目入口追到标签和搜索，并运行了标题生成及筛选对照。安装版日用体验仍待同一 Windows 宿主与实际 Debian 客机贯通验收。

| 用户操作 | 当前结论及影响 |
| --- | --- |
| 把 ChatGPT 成果保存到电脑再打开 | 有 Windows 原生「另存为」和宿主下载记录。普通浏览器小文件可能跳过提示（S-41）。从 A 的记录再次导出时，若 B 覆盖了 A 的另存副本，实际可能导出 B 的内容（S-44，本轮重现）。用户有可能把另一份文件当成本次成果发出。 |
| 用本机 VS Code 或 Cursor 继续 Codex 项目 | 已授权的 Windows 共享项目能从本机编辑器打开原文件夹。Cage 的编辑器按钮打开客机 code-server。仅保存在客机的项目目前没有交给宿主编辑器的直接入口。两个不同项目打开同名目录时，内置标签还可能难以辨认（S-53）。 |
| 找回昨晚的会话和文件 | 首页最近会话、项目侧栏和设置中的归档可分别查找。冷读历史出错时可能误显示为空（S-43）。转去 Firefox 或 ChatGPT 后关掉工作台，重开时可能需要手动找回仍活着的原终端（S-52）。环境停机后的线程续接另验（S-46、已结束终端补证）。 |
| 在 Windows 和客机间找文件 | 共享项目写回 Windows 原目录，客机私有文件需要交付到宿主。共享项目默认按 20 秒配置路径、属性及未找到结果的缓存。修改设置后实际挂载仍可能沿用原缓存，手动刷新入口却先消失（S-51）。共享项目暂存内容也已在保留旧时间且等长的条件下复现与磁盘不同（S-48）。 |
| 使用做到一半的界面入口 | 短码配对点击「允许」曾在生产处理器返回 409。兼容入口三项旧历史动作返回 404（S-34）；默认 Codex 使用不同路由。Windows 远端客机文件编辑器入口有明确的未接通提示。 |
| 检查设计重复与旧代码 | 原生更新器与工作台更新查询的来源不一致（L-02）。下载组件、宿主保存记录与应用内打开分别处理文件位置，清记录和再次导出时可能出现不同结果。停用的上游入口仍有实现和旧文案，清理范围需沿兼容路由及共用依赖核对。 |

**S-52 · P2 · 去 Firefox 或 ChatGPT 查资料后关闭工作台，重开忘记原 Codex 终端位置。** `ui/src/main.jsx:openDesktopFromSidebar:2236–2242` 普通应用切换走 `showDesktop:513–535`，在第 521 行清掉最后终端记录。`rememberTerminalFocus:203–209` 与 `ui/src/terminal-focus.mjs:writeTerminalFocus:15–19` 立即删除持久记录。重开时 `main.jsx:1435–1449` 依赖该记录定位。生产页面中，直接重开和先切回 B 再重开均自动回到 B。在 Firefox 或 ChatGPT 页面重开，工作台停在首页，B 仍活着且可手动打开。四组均未触发新建会话请求或后端续接请求。S-49 已记录另一个会话打开失败产生的相似结果，本项在普通应用切换中出现，无需接口故障。设计上应保留最后一次成功进入的项目会话，同时让应用切换期间已明确选择的页面保持焦点。刷新窗口对照不涉及 Windows 系统休眠或停机。

**S-53 · P2 · 两个项目的同名目录在编辑器标签中难以区分，也无法用项目名搜索。** `ui/src/workbench-home.jsx:64–69,275–286` 和 `ui/src/workspace-sidebar.jsx:419,457–464` 使用项目分组名。`ui/src/workspace-state.mjs:projectName/tabName:35–50` 为带工作目录的编辑器标签重新取目录末段，未沿用分组名。`ui/src/workspace-tabs.jsx:131–135,438–448,564–579` 仅按标题和 URL 搜索及显示标签。默认横排工作台中，分别打开「上海」和「广州」的「报价」，两个编辑器均显示「文件 · 报价」。搜「上海」「广州」「沪」各 0 条，搜「报价」为 2 条。合成编辑器收到的是各自正确的目录。两个项目间来回工作时，标签、关闭入口和搜索结果需要能辨认归属。应保留用户自定标签名，并能按项目名和可读路径查找。实际 VS Code 或 Cursor 文件读写仍须在共享目录实测。

十分钟内可按下载一个小文件、另存并再开、切到另一项目编辑器、查资料后重开工作台的顺序触及这些问题。复现次数用于判断相应操作的结果，实际使用中的出现频率待有连续操作样本后统计。优先修正会成功交付错误内容的 S-44，再把共享项目的字节一致性、最后会话位置和任务停止确认纳入同一候选的验证。 [运行证据](audit/evidence/runtime-controls.md#windows-文件身份和会话位置复跑) · [Windows 用户路径验收](codex-cage-audit-plan.md#windows-前十分钟与隔日验收2026-12-16)

## Windows 日常使用复核（2026-12-15）

测试基线为 `codex-sandbox@cd50d255dc1e52b0bc80122dcfa0fc83ab2e52d6`。对象为 Windows 11 x64 宿主配 Debian 13 客机。此前留在工作区的记录已接回本页、计划和运行证据。下文其他平台和此前授权段落保留作历史记录。当前交付为审查结果和候选修复顺序。用生产页面、独立组件与源代码证据回答日常使用问题，实机发布仍为 `UNVERIFIED`。

| 用户问题 | 当前结论及影响 |
| --- | --- |
| GPT 文件能方便保存到电脑吗？ | Windows 有原生另存为和下载面板，快下载有时跳过另存为提示（S-41）。旧文件位置在资源管理器移动后仍可被记录选中，控制器尝试读旧路径，可能连再次另存也失败（`browser_files.go:downloadInfo:123–136/browserDownload:475–490`）。应用内打开成果经过独立的桌面文件桥，宿主受理前短断线可能导致同一请求被跳过（S-39）。普通浏览器下载、客机桌面应用下载和应用内直接打开需分别实机验证。 |
| Codex 项目能用其他编辑器打开吗？ | Windows 授权共享的项目可从本机 VS Code 或 Cursor 打开原目录。工作台的「浏览文件」及侧栏的编辑器按钮走客机 code-server（`workbench-home.jsx:285–287` → `main.jsx:openEditor:1160–1169` → `browser-agent.mjs:editor:653–689`）。客机私有项目没有直接交给宿主编辑器的项目入口。 |
| 隔天能接着做吗？ | 正常读取后，首页最多显示 5 条有标题的最近会话，侧栏能展开项目历史，归档另从设置进入。慢读或首次读失败时首页会说没有会话（S-43）。旧历史漏发现、单条损坏阻断列表、迟到打开抢焦点分别见 S-04、S-35、S-24。任务进程的存活状态、官方图形应用历史和 Cage CLI 会话恢复分别验收。 |
| 宿客文件管理符合直觉吗？ | 共享项目写回原目录，客机私有项目要主动交付。默认开启 Linux 项目路径和属性缓存，本机的新建／改名最长可能等 20 秒才能按名称在客机看到，有「刷新项目文件」入口（`projects.go:projectShareOptions:317–342`、`workspace-sidebar.jsx:340–345`）。下载记录清除后又从宿主显示旧路径（S-42），进一步混淆记录和文件归属。 |
| 有没有半接通能力？ | 桌面短码配对已复现正常审批返回 409；兼容模式三个旧会话中继动作返回 404（S-34），当前默认 Codex 会话走另一条入口。Windows 云端客机的文件编辑器有明确未接通提示（`main.jsx:openEditor:1160–1163`）。 |
| 有没有重复实现或设计问题？ | 保存路径、下载面板和应用内打开分别维护结果；清除仅走其中一部分（S-42）。Windows 更新来源有两个（L-02）。禁用的上游界面仍有实现和旧说明，清理前要核对共享依赖和兼容入口。编辑器的恢复动作重启所有项目共用的服务，当前确认只写「请先保存文件」，其他项目未保存内容的实际影响待验证（`pane-headers.jsx:264–266`、`main.jsx:recoverEditor:2054–2059`、`browser-agent.mjs:restartEditor:691–701`）。 |
| 十分钟普通使用能碰到什么？ | 有历史的用户冷启动遇到慢读取，下载一个小 CSV，打开 A 时先去 B，或本机改名后立刻让 Codex 找文件，均有可进入的故障或等待路径（S-41、S-43、S-24、路径缓存）。短断线遇到终端输入还可能丢键（T-01），重连对重命名框的影响见 T-02。现有样本确认触发条件，缺真实十分钟发生率。 |
| 普通用户会受到什么影响？ | 用户会把已保存成果当成没下载，把暂不可读的昨天会话当成没保存，或者在切换后继续对错的会话输入。停任务也必须按实际进程状态核对，历史 S-05 中旧进程在界面确认停止后仍可存活。风险最高的是错误会话身份、停止误判和可能损失恢复资料，日常操作最先受影响的是找文件和找昨天的工作。 |

**S-41 · P2 · 浏览器下载完成太快时可能跳过 Windows 另存为。**【源码已确认】`ui/src/browser-downloads.jsx:useDownloadNotifications:25–76` 依赖先看到 `downloading` 或 `saving` 才将普通浏览器下载纳入提示。桌面应用另有 `startedAt` 条件。普通下载由 `internal/cage/browser-downloads.mjs:begin/enqueue:104–117,158–175` 发布，Windows 另存为入口为 `desktop/windows/MainWindow.cs:717–725`。【当前环境已实测】使用实际 Hook 与替身 bridge。首次只见 `saved` 为 0 次另存；先见中间态再完成为 1 次；刚开始的桌面下载首次仅见完成也为 1 次。成品保存与是否弹另存为是不同结果。【产品设计判断】以当前窗口见到的新下载事件和下载 ID 决定提示，同一下载最多弹一次，重开时保留历史而不弹旧对话框。

**S-42 · P2 · 清除下载记录成功后，下载面板仍可显示旧文件名和本机路径。**【源码已确认】`ui/src/browser-data-state.mjs:categories:16` 将下载面板记录写入清除范围。`internal/cage/browser-data.mjs:clear:395–407` 清浏览器与客机记录，`internal/workbench/browser_workspaces.go:browserStateForHost:25–57` 还维护宿主已保存记录，`internal/workbench/browser_file_desktop.go:serveSavedDownloads:85–105` 返回宿主记录。面板在 `ui/src/browser-downloads.jsx:BrowserDownloads:281–305` 补回仅存在于宿主的条目。【当前环境已实测】实际 `DownloadManager.forget` 返回 `removed=1,kept=0` 且快照为空，合入同 ID 宿主记录时实际面板合并代码又产生 1 项；宿主列表为空时为 0 项。合成成品内容一致。【产品设计判断】按下载来源、连接及时间范围同步清除记录，保留已下载文件和允许重试的未交付项。

**S-43 · P2 · 首次读历史失败时，首页把已有会话显示成「还没有会话」。**【源码已确认】`ui/src/session-list.mjs:run:49–75` 在错误时发布 `error` 并保留行；冷启动的行本来为空。`ui/src/main.jsx:2290–2296,2551–2581` 只给侧栏传列表错误和重读入口。首页在 `ui/src/workbench-home.jsx:60–63,227–267` 按行数直接显示空态。【当前环境已实测】生产构建、Chromium、Windows 嵌入上下文夹具。挂起首次会话读取时首页判空；返回 503 后侧栏提示暂未更新，首页仍判空；点侧栏重读后出现原会话。【产品设计判断】让首页呈现首次读取、错误重读和已确认空列表三种状态；之前成功读过的列表在后台刷新失败时可继续展示并标注其状态。

在 Windows 候选版上先对齐**文件交付、会话身份与恢复、任务停止**。文件确认要核对实际字节、宿主路径及再打开。会话确认要核对项目、账号和官方线程。停止确认要观察实际进程。随后验收更新来源、配对与多窗输入。按 [Windows 续作计划](codex-cage-audit-plan.md#windows-续作计划2026-12-15) 补真实运行，并记录 [本轮证据](audit/evidence/runtime-controls.md#windows-使用路径本轮复跑2026-12-15)。

### 文件交付与终端恢复续查

第二批 Windows 用户路径仍按仓库默认产品核对。6.3 Astra 负责下载另存的文件和回执，主审独立复跑并检查终端恢复。审查起点为 `53feb04`，产品代码与 `cd50d255` 一致。

**S-44 · P1 · 从 A 的下载记录导出，可能成功保存成 B 的内容。**【源码已确认】`internal/workbench/browser_file_desktop.go:BrowserFileForConnection:150–187` 将所选导出位置写回同一下载 ID。`internal/workbench/browser_files.go:downloadInfo:123–129/browserDownload:475–493` 优先按该位置读取，核对的是当前文件是否可读，来源和字节都沿用路径。`desktop/windows/MainWindow.cs:717–726` 允许用户正常确认覆盖。【当前环境已实测】生产 `BrowserFile`、认证的回环控制器和真实磁盘。A 为 1,048,576 字节，另存后移动副本会导致 A 再次导出报源不可用，独立的 A 原下载仍有原字节。将副本移回，再将 3 字节的 B 正常另存覆盖同一位置，从 A 条目重新导出成功，实为 B 的三个字节，A 原下载仍保持完整。【产品设计判断】分别保存下载源与最近导出位置。路径被移动或替换时，下载源仍在且验证一致即可重新导出，源也不可用时说明需要重新下载。

**S-45 · P2 · 文件已覆盖成功，界面可能仍报告另存为失败并保留旧位置。**【源码已确认】`internal/workbench/browser_file_desktop.go:saveDownloadedStream:201–227` 先写入并替换成品，`BrowserFileForConnection:180–187` 随后登记位置，`rememberDownload:63–70` 在锁忙时返回重试。`cmd/cage/main.go:433–439`、`desktop/windows/MainWindow.cs:725–726` 和 `ui/src/browser-downloads.jsx:207–215,415–422` 只把错误传到界面，不发布确定写入路径。【当前环境已实测】持有合成测试配置中的下载记录锁，将 B 另存覆盖另一个测试文件。真实目标内容由 `OLD` 变为 `FEB`，另存返回「下载位置正在更新，请重试」，记录仍指向前次副本。原测试确认传输未完成时老目标保持完整。【产品设计判断】分别回执成品写入与历史登记。只重试登记，避免用户误判目标是否已被覆盖。

**S-46 · P2 · 会话恢复已成功，一次终端列表失败会清掉「上次工作」的位置。**【源码已确认】`ui/src/main.jsx:openSessionTerminal:1077–1082,1103–1112` 将恢复请求和后续终端列表读取串成一次结果。一次读失败按会话打开失败返回。状态轮询在 `1435–1449` 调 `goHome`，继而在 `203–213` 清掉记忆。之后列表即使带回该终端也没有自动聚焦；恢复提示在 `2425–2429` 只提供关闭提示的按钮。【当前环境已实测】生产页面以本地 Windows 客户端和 Debian 状态夹具启动。恢复接口已返回 200，第一次 GET 终端列表返回 503，随后列表正常显示原终端；首页仍保持活动，最近终端记忆为空。点侧栏原终端可继续并重新留下记忆，只有一次恢复请求。无故障对照会直接选中原终端。【产品设计判断】保留原会话和终端标识，短暂重试只读列表，并仅在实际恢复完成时更新记忆。

**补证 · 已结束的终端条目会挡住原会话恢复。** 历史已有同主题报告，本次补齐复现，沿用原主题。Windows 宿主控制器共用 `internal/workbench/runtime.go:857` → `terminal_service.go:closeAll:502–515` 保留终端输出项。`terminal_recovery.go:restoreWorkbenchTerminal:170–176` 看到同一终端 ID 就返回成功，未检查结束状态。前端 `ui/src/terminal-focus.mjs:27–33` 也先选同 ID 条目。【当前环境已实测】生产工作台加真实 Linux PTY 和合成历史。活动控制组复用原终端。停止后恢复返回 nil，原终端仍从生产路由返回 `closed:true`，没有核对历史和新建终端；只移除结束的终端条目后，恢复过程按原线程、项目、账号及终端 ID 建立新终端。对照依赖回环 SSH 和 CLI 替身，Windows ConPTY 的最终输出及关闭时序待实机。

**S-47 · P2 · 网页已收到所选附件，迟到的取消却让它读不到文件。**【源码已确认】`ui/src/browser-uploads.jsx:choose:68–88` 等待文件交付时仍可取消。`internal/cage/browser-agent.mjs:1045–1055` 的取消独立于完成派发。`internal/cage/browser-uploads.mjs:finish/cancel:100–147` 在浏览器应用文件选择到生产代码收到回执之间，取消会删除网页尚需读取的副本；事后检查请求已移除并报取消。Windows 宿主的默认 Debian 客机走此链路，Windows 兼容客机也使用同一上传模块（`scripts/guest-os/windows-browser.mjs:1534–1536`）。【当前环境已实测】两次用实际 Chromium 文件选择事件和生产上传管理器，在文件控件已收到一次 change 后延后回执。无取消时完整读取合成 CSV；取消时文件名仍显示，读取返回 `NotFoundError`，工作台回报「上传已取消」。这是工作台浏览器网页的文件选择，和 F-01 的客机桌面应用文件桥分别验证。【产品设计判断】到达浏览器提交点后保留已交付副本，即使回执迟到；按网页实际接收结果反馈，并在页面切换或关闭后清理。

S-44 进入发布前数据完整性队列。将 S-45 与 S-39、S-41、S-42、S-47 一同按文件来源和交付回执复测。将 S-46 与停止后挂旧终端、S-24、S-35、S-43 一同按原会话和终端恢复验收。详见 [本轮运行证据](audit/evidence/runtime-controls.md#文件交付与终端恢复复跑)。

【Windows 运行器已实测】同产品代码的审查提交 `3d7c936` 通过 Windows x64 安装流水线。已验 Windows 原生工作台启动、安装文件事务与回滚、未签名安装包构建、安装和覆盖安装期间保留合成用户资料、卸载和快捷方式。实际 Windows 与 Debian 客机配对后的 Google 登录、官方应用使用、成果重开和隔日续作继续保留为实机验收项。 [构建和安装作业](https://github.com/SOMEBODYJUN/co-work-anl/actions/runs/49698484632/job/153093463047)

## Windows 共享项目与续作复核（2026-12-16）

复核基线 `codex-sandbox@f54ce1f5a7bcd379038e915e5438f71d1ab8304f`。本节面向 Windows 宿主与默认 Debian 13 客机，从本机编辑、暂存、另存到重开工作台。6.3 Astra 独立核对共享目录的 Git 与 SFTP，主审核对实际工作台的会话和下载面板。与同提交的正常操作和失败对照见[运行记录](audit/evidence/runtime-controls.md#windows-共享项目续作与下载回执复跑)。

**S-48 · P2 · 本机替换共享项目文件后，客机 Git 暂存区可能仍是旧版。**【源码已确认】`internal/workbench/projects.go:ensureProjectShare:228–258,274–281` 在 Linux 客机创建授权项目共享，先运行 `projectGitScript:364–391`，再组装 SSHFS 缓存选项。生产脚本将 `core.checkStat=minimal` 限在共享项目下，与文件缓存开关独立。`startProjectTransport:183–205` 用随包 SFTP 服务，`third_party/sftp/attrs.go:fileStatFromInfo:101–116` 将修改时间转为整秒。【当前环境已实测】由生产 Go 函数生成隔离的 Git 配置，45 次操作中有 9 次磁盘读到 `theme=blue`，而 `git add` 后暂存及 `git write-tree` 仍含 `theme=rose`。这 9 次都处在共享目录默认 `minimal` 组，包含保留旧修改时间的普通覆盖、原子替换和原地写后恢复原时间。目录外和显式 `default` 在匹配对照中读到新版。原子替换组额外等待 21 秒再暂存，结果仍旧。SFTP `Stat`、`Lstat` 独立实测能把两个亚秒不同的时间投影为同一个整秒，读取仍返回不同字节。另有一个元数据更窄的场景能在裸 Git 复现。当前没有创建包含错误内容的提交，也未观察到磁盘文件丢失。【产品设计判断】共享项目需逐字节验证用户明确选择暂存的文件。状态查询的性能改进与提交数据正确性分别验收，确保普通覆盖和原子替换均进入对照。【待目标实机验证的缺口】用 Windows 外部编辑器与保留时间的文件复制做不同对照，分别核对宿主文件和 Debian 暂存区的哈希。等待缓存期及手动刷新后再比一次，并记录默认缓存开关的影响。

**S-49 · P2 · 打开另一个会话失败，会抹掉原来仍在用的会话位置。**【源码已确认】`ui/src/main.jsx:openSessionTerminal:1058–1077` 在普通打开的 HTTP 请求发出前调用 `rememberTerminalFocus(null)`。该函数在 `203–209` 立即清除记录，`ui/src/terminal-focus.mjs:writeTerminalFocus:15–19` 删除本机键。`openSessionTerminal:1084–1112` 报错后未恢复原值，重开时 `App:117–123` 与 `1431–1440` 无原 ID 可自动定位。【当前环境已实测】生产工作台，Windows 客户端、Debian API 夹具，B 正在显示。打开 A 只返回一次 503，B 继续选中且其终端仍在列表，重载后却落到首页。直接重载的对照回到 B，A 正常打开的对照重载回到 A。故障组手动点 B 可继续原终端。【产品设计判断】先保留最后成功的位置，成功进入新会话再提交焦点记录。用户在等待期间主动导航的结果优先。与 S-46 一同修复，分别覆盖“尝试前已经有可续终端”和“恢复已成功后列表暂不可读”。

**S-50 · P2 · 另存为完成后，迟到的下载查询会让面板重新显示旧路径。**【源码已确认】Windows `desktop/windows/MainWindow.cs:707–727` 回传 `browser-file` 的结果。`internal/workbench/browser_file_desktop.go:BrowserFileForConnection:180–187` 落盘并记下新位置后回执。`ui/src/browser-downloads.jsx:saveDownload:207–215` 发更新事件，`BrowserDownloads:281–300,385–394` 同时允许开合面板触发查询。每个响应均直接写入展示状态，先发出的旧请求能覆盖已显示的新路径。打开和定位动作在 `445–450` 发送下载 ID。【当前环境已实测】生产页面和合成原生桥。对同一下载 ID，在已有旧位置查询挂起时另存为。新位置先正常显示，旧请求到达后回退到旧位置，关闭再开恢复显示新路径。顺序响应的对照保留新路径。该复测观测的是面板状态，原生保存对话框和资源管理器未在当前实验中运行。【产品设计判断】以一次保存的回执和下载 ID 更新对应记录，忽略比已采用结果更旧的同连接查询。与 S-44、S-45 一同验收实际路径、内容和回执。

**S-51 · P2 · 关闭项目文件缓存后，到重启前反而会失去可用的刷新按钮。**【源码已确认】`ui/src/settings.jsx:659–665` 明示缓存设置下次启动生效。控制器 `internal/workbench/runtime.go:apply:897,938–946,957–963,973–982` 保存设置但不因这一项重启；`internal/workbench/projects.go:ensureProjectShare:238–248,274–281` 复用现有挂载，只有新挂载读取新选项。工作台 `ui/src/main.jsx:465–472,2296` 直接按设置值控制 `workspace-sidebar.jsx:336–345` 中的刷新入口。【当前环境已实测】Go 用存活的替身共享核对，保存 `false` 后共享对象未替换，首次挂载的 20 秒缓存选项与下一次挂载选项不同。生产工作台的 Windows 客户端夹具显示刷新原先可用，保存关闭后按钮消失，期间没有重启请求。【产品设计判断】用现有挂载的实际状态决定是否显示刷新。让用户能在设置等待生效期间看见宿主刚做的改名或新建。【待目标实机验证的缺口】Windows 本机改名或创建此前查找不到的文件，在 Debian 现有共享、重开后的共享和新添加的共享各测可见时间，检查有效挂载参数与刷新按钮是否一致。

Windows 安装流水线的成功仍对应 `3d7c936`。真实 Windows + Debian 13 上的 Google 登录、ChatGPT 产物交付、Codex 开发、外部编辑器回读、休眠后再续作依照[验收计划](codex-cage-audit-plan.md#windows-共享项目与工作连续性复核2026-12-16)保留 `UNVERIFIED`。

## 2026-12-15 补查记录

源码基线 `codex-sandbox@cd50d255dc1e52b0bc80122dcfa0fc83ab2e52d6`。路径相对 `super-cage/`。按工作包二后半段至八继续审查，审查文档为本轮仓库改动范围。原有附件和远端检出只提供 S-01～S-08 的逐条材料。前一轮汇总提及 S-09～S-23，现保留编号，已知主题只作历史索引，不能作为本轮实证。独立补查从 S-24 登记，待原条目可核时再去重。下方旧批次的授权、完成度和计数仅对应各自历史日期。

### 工作包二后半段 · 会话切换、后台任务、分叉与恢复

| 入口到结果 | 分支核查 |
| --- | --- |
| 【源码已确认】桌面继续会话 `ui/src/main.jsx:openSessionTerminal:1058–1115` → `internal/workbench/mobile_cli_http.go:mobileOpenTerminal:56–68` → `internal/workbench/codex_terminal.go:createCodexSessionLocked:150–187,226–268` | 另一终端已占用则显示只读或返回冲突。现有活终端直接复用，重新打开已归档记录被拒。复核旧客户端请求的交接，普通选项卡切换不会取消普通打开，见 S-24。 |
| 【源码已确认】同会话后台发送 `internal/workbench/codex_sessions.go:codexConversationAction:493` → `internal/workbench/codex_sessions.py:send:1221–1319` → `launch:1208–1218` → `supervise:1323–1337` → `view:1002` | 在锁内 dedupe 和落盘，再独立进程组启动。支持重接时重建运行状态。`bind_lease:417–433` 仅接受唯一且未认领真实历史，`admit_tui:1605–1642` 拒绝同线程手机执行、其他 TUI、无历史及无法确认续接版本。`settle_lease:382–414` 是退出后候选归属路径，保留既有 S-01。 |
| 【源码已确认】分叉账号 `internal/cage/codex-account.py:auto:896,938–955` → `internal/cage/client_runtime.py:codex_history_request:678–684` | 历史路由识别 `resume`、`unarchive`，`fork` 和 `exec fork` 不走这一分支。现以合成 UUID 核对命令分类，复核既有 S-03，未把最终账号选择当作本轮实测。Claude 交接的 `--fork-session` 另见 `internal/workbench/claude_switch.go:switchClaudeAccount:722–795`、`internal/workbench/cli_channel.py:launch:795–803`。 |
| 【源码已确认】恢复 `internal/workbench/runtime_restore.go:restoreWorkbenchRuntime:194–246` → `internal/workbench/terminal_recovery.go:restoreWorkbenchSessions:123–157/restoreWorkbenchTerminal:160–214` | readiness、账号代次和现有持久记录三道条件。终端在同 ID 已存在时直接返回，任何记录内的终端 ID 并不等同进程存活。自动恢复与手开同用 `mobileConnectMu`，慢链可能让无关打开排队，未证实死锁。外部会话另有并发、限时 reconcile。 |

**S-24 · P2 · 慢打开会话会把用户切至其他标签后的焦点拉回。**【当前环境已实测】在 Node 中执行原 JSX 的 `rememberTerminalFocus`、`select`、`showTerminal` 与 `openSessionTerminal` 函数体，夹具只替代 API 和状态写入。用户在 A 打开尚未返回时选 B，所记录的活动标签依次为 `terminal:B`、`terminal:A`。【源码已确认】`ui/src/main.jsx:select:566–577` → `rememberTerminalFocus:203–209` 只取消恢复型请求。`openSessionTerminal:1059,1077–1083` 的焦点准入依赖 `desktopFocusRevision`，递增点为 `showDesktop:517`。普通标签切换后旧响应仍可经 `openTerminalTab:1038–1049` 改选中项。【产品设计判断】使用由用户导航更新的代次控制迟到结果是否能夺焦，并保留已成功打开的标签。【待目标实机验证的缺口】WebView2 中让会话 A 打开等待，再切到 B，等 A 打开成功，分别核对活动标签、`document.activeElement` 与两端 PTY 的输入计数，当前夹具只确认选中态。

【待目标实机验证的缺口】此前汇总报告过恢复把关闭终端当成成功。本轮静态核对 `terminal_recovery.go:175–176` 只检查列表是否包含旧 ID。目标 Windows 中先让旧 ConPTY 结束并保留终端项，再恢复同一会话，核对旧 PTY 退出后能否启动同一原线程的替代终端。`ClosePseudoConsole` 和实际官方 TUI 未运行。

### 工作包三 · 项目开发、工具、预览与协同

| 用户动作 | 实际链路及异常 |
| --- | --- |
| 【源码已确认】导入、保存、打开项目 | `ui/src/project-dialog.jsx:browse:107/choose:113/performOpen:135–169` 通过远端目录或宿主选择，保存与打开分成两个动作。`internal/workbench/project_groups.go:saveProject:149,254–307` 发生写入或审批失败时仅撤销本次建立的共享，存储成功后再剥离旧关系。`internal/workbench/projects.go:openProject:84/ensureProjectShare:209` 固定授权目录。打开失败不应被当作此前保存未发生。 |
| 【源码已确认】项目归属、移除及编辑器 | `internal/workbench/project_remove.go:removeProject:13–105/checkProjectFoldersIdle:108–172/detachProjectFolders:175–187` 拒绝占用或不明状态，核对会话和编辑器，更新清单后关闭共享并清理 Git 配置。`ui/src/main.jsx:openEditor:1160–1169` → `internal/workbench/browser_service.go:browserAction:98,158–199` → `internal/cage/browser-agent.mjs:editor/restartEditor:653–701`，目录映射后按 folder URL 复用。恢复重启的是同一 `cage-editor.service`，是否保留其他项目脏页需要真实编辑器。 |
| 【源码已确认】终端与文件 | `internal/workbench/terminal_service.go:createTerminal:526–550/createTerminalLocked:678–713` 冷启动准备后重进、共享会话以绑定项目为准。`internal/workbench/mobile_cli_http.go:mobileNewSession:657–722/authorizedMobileSessionRecord:757–779` 写会话及二次授权。`ui/src/file-transfer.js:sendFiles:7–31` → `internal/workbench/file_input.go:fileInputAction:227/fileInputUpload:437` 顺序发送，失败时尽力取消，参见既有 F-06、F-07。 |
| 【源码已确认】Git、Worktree、Review 和外部客户端 | `internal/workbench/projects.go:projectGitScript:364/projectGitForgetScript:416` 管理项目 Git 环境。Git 可在客机终端操作。搜索本版本 `ui/src` 的 worktree、review 和编辑器协议，未发现独立工作树／审查动作。`internal/cli/code.go:codeSession:137–222` 为独立 CLI 的 code-server/Lima 入口，打印地址先于启动，不代表可直接打开。`ui/src/main.jsx:openT3Code:799–839/openOrca:1005` 的保留实现属于上游兼容入口，默认路由过滤见包八。终端链接 `ui/src/views.jsx:openExternalTerminalLink:409–419,441–457` 是确认后打开 URL，不证明建立了宿客端口转发。 |

**S-25 · P2 · 初始共享列表迟到会覆盖刚建立的共享。**【源码已确认】`ui/src/project-dialog.jsx` 的初始 `useEffect:43–53` 只按连接或卸载使请求失效。原生 `share:54–65` 成功后添加新条目，迟到的 GET 会整体覆盖列表，`selectedShare:92` 和停止共享按钮 `:236` 随之消失。实际 GET 快照和删除等待分别在 `internal/workbench/cloud_client_share.go:136–146,175–177`。【当前环境已实测】使用原 hook 回调，同连接 GET 先到或后到，打开步骤都受控失败以保留对话框。先到保留 A，后到仍选 A 路径但列表为空。本轮未观察真实挂载。【产品设计判断】同连接本地写入后使旧读失效，再从当前服务读回。需要同时验证删除、切连接和卸载。【待目标实机验证的缺口】在已连接工作台由 `desktop/windows/MainWindow.cs:675–686` 发起正常共享，延后一轮只读列表，打开失败后对照共享清单与停止按钮，确认是否可完成回收。

**S-26 · P3 · 省略协议且主机写作 `Localhost` 的 HTTP 预览失败。**【源码已确认】`ui/src/api.js:normalizeURL:164–178` 的识别不区分大小写，但选择缺省协议的第 175 行区分大小写。`ui/src/main.jsx:navigate:1248–1261` 归一化后经 `ui/src/safety-state.mjs:isGuestLocalURL:207` 与 `/browser/navigate` 到 `internal/cage/browser-agent.mjs:1213–1218`。【当前环境已实测】原函数配合真实回环 HTTP 监听，`localhost` 和显式 `http://LOCALHOST` 读取正确响应，省略协议的 `LOCALHOST`、`Localhost` 两个请求误用 HTTPS，返回 `ERR_SSL_WRONG_VERSION_NUMBER`。【产品设计判断】以归一化主机身份选择默认协议，保留用户明确输入的协议。

### 工作包四 · 代理、网络闸门、登录与设备授权

| 实际链路 | 异常分支及状态 |
| --- | --- |
| 【源码已确认】代理出口与 DNS → `internal/cage/gate.go:NewEgressGate:136–164/transitionLocked:264–289/Grant:328/Renew:348` → `track/DialContext/dialDNS/ExchangeDNS:421–480` → `internal/cage/egress.go:ExchangeDNS:166–205` | 配置、检查编号、运行标识和时效关联。切代取消前一代并登记连接清理。拨号迟到时关闭连接，DNS 迟到时拒绝结果。普通外部 DNS 由同出口 DoH 处理，失败有次数和时限。`gate.go:489–523` 读写核对代次，关闭设置即时截止时间。真实存量连接的截止时刻仍需外部观察。独立 Windows 远端中继 `internal/cage/gate_proxy.go:GateProxy:22–107` 走另一条连接清理链，见包八。 |
| 【源码已确认】暂停、订阅和自动恢复 → `internal/workbench/network_intent.go:restoreNetworkIntent/saveNetworkIntentLocked/resumeNetworkIntentAt:19–82` → `internal/workbench/network_recovery.go:runNetworkRecovery:197–223` | 缺失或坏记录按暂停，持久化错误时本次保持关闭，恢复核对暂停代次、配置和运行标识。写失败不证明旧磁盘内容已更新。继续跟踪手动订阅刷新 N-01，以实际保存的暂停值和重开状态为证据。 |
| 【源码已确认】登录手递交 → `internal/cage/guest-open.sh:43–54,61–75,112–121,150–161` → `internal/cage/browser-login.mjs:DesktopLoginFocus:31–49/LoginBrowser.open/close:115–178` | CLI 设备登录与官方应用回调各有入口，焦点单次交接及 30 秒到期，浏览器认证上下文限时 15 分钟。定时关闭错误没有状态上报，释放成功才删除上下文条目。`internal/workbench/codex_accounts_http.go:refreshCodex/runCodexRefresh:424–495` 同账号合并、20 秒完成时限、账号 epoch 取消，回执发布前重读所绑定身份及还在等待的请求。 |
| 【源码已确认】项目和设备授权 → `internal/workbench/cloud_client_share.go:clientShareSession/drainClosedClientShares:93–122/createClientProjectShare:232–264`；`internal/workbench/account_device.go:revokeDevice/unlockDevice:69–114` | 项目共享绑定已授权工作目录、访问模式及当前会话。断线等待资源清理完成。设备撤销先落盘，原设备 ID 无效后需通过正常账号登录；手工锁定不会自动解锁。电脑短码的前轮 409 现象列为待核历史主题，不能以已有后端正向测试证明前端接通。 |

【产品设计判断】区分当前运行进程已关闭、本次持久化成功、关闭已由独立观察确认三个结果。认证上下文到期清理应有可观测状态和有界重试。此处保留已有 fail-closed 边界。

【待目标实机验证的缺口】本机 `socket(AF_NETLINK)` 和 `socket(AF_UNIX)` 返回 `EPERM`，没有 `/dev/net/tun`。在 Windows 宿主与实际 Debian 客机中，用获准的实验代理起普通 HTTPS/DoH 长连接，记录网络观察器的已连接时间，点暂停后观察截止和活动连接，再保持暂停重启，最后明确恢复并核对报告与新连接。用无敏感数据的账号做正常 OAuth 手递交，观察焦点一次性和 15 分钟清理。撤销配对设备后重开，从该设备验证正常密码登录要求。具体条件路径和本机结果见包八与运行记录。

### 工作包五 · 扩展、GPT 与资料工作

| 入口与边界 | 复核结果 |
| --- | --- |
| 【源码已确认】受管 Codex CLI → `internal/cage/codex-account.py:main:743–760/share_resources:655–682/shared_overrides:620–645` | 每次启动读取公共及账号、cwd 祖先配置层。更具体层已有值时扣除相应公共键，覆盖参数在执行前组装。公共层读失败提示，具体层读失败退回 CLI 自身处理。`auto:896–915` 对固定受管账号和未绑定普通终端管理命令分流，管理命令的列表不能证明实际会话已加载工具。历史提到的配置保密问题只做防护审查，不生成触发路径。 |
| 【源码已确认】官方桌面 → `ui/src/chatgpt-desktop.jsx:refresh/run:88–145` → `internal/workbench/chatgpt_desktop.go:chatgptDesktopSupported:46–54/chatgptDesktopStatus:57–82/chatgptDesktopAction:85–149` | 只接受 Debian 13 客机，未启动 409、读失败 502、其他客机 501。包、进程与桥接状态由 Cage 处理，工具注册、批准和成果都在客机官方应用。`docs/guide/chatgpt-codex.md:21–24` 明确需应用内独立配置，再用真实工具回执验证。 |
| 【源码已确认】跨会话／资料 → 默认 `codex_sessions.py:view:1002` 与前述租约挂载。Claude 兼容 `internal/workbench/cli_channel.py:launch:734–738,756–766,791–819` 先写本地 settings / MCP 文件，再判重并校验目录或历史 | 后一条存在部分文件先写的风险，未证实上游允许的并发路径。附件与下载组件的合成文档测试通过可运行用例，真实 D-Bus 分支跳过。文件桥、旧卷和桌面重开入口继续在包八复核。 |

**S-27 · P2 · 同内容文件改作共享链接时，写失败会移除账号本地文件。**【源码已确认】`internal/cage/codex-account.py:share_resources:676–681` 在 `unlink` 后创建链接，两步之间失败可中止整个启动，`main:744` 没有恢复先前文件。【当前环境已实测】临时目录准备内容相同的账号 `AGENTS.md` 与共享源。对照正常路径变成有效链接。仅替换 `Path.symlink_to` 以模拟写失败，账号文件消失，共享源仍存在，函数抛 `OSError`。【产品设计判断】同目录暂存链接后原子替换，并在出错时清理暂存。保留用户不同内容的账号本地版本。

**S-28 · P2 · 共享 Skill 删除后，账号目录留断链且未提示。**【源码已确认】`internal/cage/codex-account.py:share_resources:660–675` 锁前只枚举现有项目，锁内只遍历当前 pairs，单独删除公共 Skill 后旧链接没有进入检查。【当前环境已实测】用临时合成 Skill 先运行正常共享，再移走公共空目录，复跑结果为空告警，账号条目 `is_symlink=True`、`exists=False`。未验证官方 CLI 菜单具体反馈。【产品设计判断】在资源锁内维护由应用管理的项目列表，区分有意保留的自建条目与应报告或清理的失效链接。

【待目标实机验证的缺口】在 Windows + Debian 13 用无副作用工具产出唯一回执，分别从应用重启的新会话、CLI 两个实验账号以及原历史续接核对真实工具列表、回执、Skills 选择和两份无关资料的哈希。当前 Linux 测试未加入真实官方应用、MCP 回调和 D-Bus 文件选择。官方 CLI 回环运行结果见运行记录。

### 工作包六 · 窗口、设备与工作连续性

| 工作场景 | 复核结果 |
| --- | --- |
| 【源码已确认】多个窗口、关闭和重开 → `desktop/windows/Program.cs:Main:36–50` → `desktop/windows/MainWindow.cs:54,87–92,165–173,258,266–291` | 同 SID 和安装根互斥，第二次启动经命名管道唤醒。普通关闭隐藏而保留窗口，真实退出取消生命周期并释放托盘和 WebView2。失活通知、框架和整页异常路径分离。兼容 `desktop/Cage.swift:384–398,688–707` 及 `desktop/linux/cage-desktop.c:1158,1202–1207,1239–1242,1313–1316,1401–1402` 分别实现隐藏、重显、退出和失败反馈。 |
| 【源码已确认】焦点、剪贴板和键盘 → `ui/src/remote-input.js:installRemoteInput:505–517,742–749`；`ui/src/shared-clipboard.mjs:shareClipboard:45–54,126,180–225` | 失活取消交接，失焦／销毁释放按键。切代取消等待和原生同步，旧 socket 回调复核代次，隐藏停轮询，断线重试，销毁关连接。既有 F-05、T-02 和 S-24 按各自时序登记。 |
| 【源码已确认】长后台、断线及设备接力 → `ui/src/mobile-cli/transport.mjs:requestAPI:5–25`、`ui/src/mobile-cli/main.jsx:162–168` → `ui/src/views.jsx:TerminalView:609–702,733–750,913–931` → `internal/workbench/vnc.go:streamDisplay:164–194` → `internal/workbench/desktop_visibility.go:join:196/setVisible:211/close:250–274` | 请求绑当前连接，取消和断网分别处理。视图卸载撤监听和计时器。隐藏流宽限内可恢复，重显取消超时，最终释放单个查看者而保留其他设备的使用需求。已有回环验证。系统休眠、睡醒和隔日重连是另一个证据层。 |
| 【源码已确认】通知和文件轮询 → `ui/src/main.jsx:496–498` → `ui/src/browser-downloads.jsx:useDesktopFiles:82–194/useDownloadNotifications:25–76` → `internal/workbench/file_input.go:334–351` | 窗口隐藏暂停定时，重显唤醒。正在进行的轮询不随隐藏主动取消，受 5 秒宿主超时。未就绪 409，控制失败 503。回执观察与调用队列见 S-29。 |

**S-29 · P3 · 同一窗口的下载历史去重集合持续累积。**【源码已确认】`ui/src/browser-downloads.jsx:useDownloadNotifications:30–42,59–76` 把当前状态表替换成列表快照，另外两个集合没有相应淘汰。【当前环境已实测】执行原回调，稳定 `useRef`、原生保存对照，每个下载经过 `downloading → saved → saved → []`。1、100、1000 个下载，保存回调次数分别为 1、100、1000，证明重复快照未多次弹出。列表清空后 `previous.size=0`，`observed` 与 `prompted` 各为 1、100、1000。没有量化真实进程的内存影响。【产品设计判断】对已完成历史做有限期保留，保持在途和短时回填的去重。

【待目标实机验证的缺口】当前无 `dotnet` 和原生 WebView2，不能执行真实的激活、系统剪贴板与唤醒链。目标 Windows 上同时打开两个工作台视图和一个配对手机，运行一个可按编号持续输出的终端任务，锁屏、休眠并跨夜，分别观察首次输入目标、回放偏移、通知去重、最后设备移除后进程、流和电源请求。各分场景现有测试见运行记录。

### 工作包七 · 安装、数据维护、升级与卸载

| 环节 | 实际链路及失败处理 |
| --- | --- |
| 【源码已确认】基础镜像与资源 → `internal/cli/setup.go:setupCmd:147–148/buildBase:419–438,473–532/swapBase:245–265` → `internal/cli/start.go:applyResources:109–128` | `setup` 的旧基底重建可从构建副本续作，空间不足只发告警。`applyResources` 中 CPU、内存、SSH 编辑失败会停止，磁盘编辑失败只告警，启动成功与扩容成功应分别看。Intel Mac 的资源条件独立，见 `internal/vm/macos_intel_darwin_amd64.go:307–310`。旧基底克隆失败见 S-30。 |
| 【源码已确认】迁移和恢复 → `internal/cage/storage.go:MoveStorageWithRuntime:454–611/recoverStorageWithRuntime:630–711` | 先记录事务和原客机状态，再复制、切副本／链接和位置。取消后给恢复单独 3 分钟。按位置 ID 分辨已提交或回滚，只删除双标记一致的副本。旧目录保留类似回退副本，需要另验独立备份可恢复。`internal/vm/migrate.go:MoveOld:78–119` 是旧 VM 迁移支路。跨盘复制成功后先清源再整理，整理失败时目标可能阻断重试，当前属于静态后续核对。 |
| 【源码已确认】Windows 覆盖更新 → `internal/workbench/app_update_prepare.go:PrepareAppUpdate/finishAppUpdateHandoff:118–142` → `desktop/windows/UpdateInstaller.cs:Run:25,72–118,126–166` → `internal/workbench/runtime_restore.go:retryWorkbenchRuntime/restoreWorkbenchRuntime:162–246` | 静默旧后台 404 时阻断，手动走兼容路径。记录 attempt、等退出和释放。Windows 等父进程 45 秒、安装器 10 分钟，超时终止后的再次等待未另设时限。恢复忙时 500 ms 且不耗失败次数，实错退避 1/2/4/8 秒。新 UI `workbenchReady` 可以在锁屏、初始化轮询结果返回前或未满 `status.ready` 时确认，见 `ui/src/account.jsx:276–283`、`ui/src/initialization.jsx:144–145`、`ui/src/main.jsx:1538–1548`、`desktop/windows/AppUpdater.cs:MarkReady:75–82`。该回执仅确认界面可响应。 |
| 【源码已确认】打包与卸载 → `../.github/workflows/codex-sandbox-windows.yml:118–173` → `scripts/build-windows.ps1:87–89` → `desktop/windows/Backend.cs:10/AppUpdater.cs:Handle:42–54` → `packaging/windows/Cage.nsi:Main:593–795/Uninstall:858–910` | 默认 Windows 产物为未签名预览，预览标记使原生更新仅提供手动入口。正式签名更新与回滚属于另一构建条件（`scripts/ci-windows-build.ps1:117–121,223–225`）。安装先暂存和记录事务，失败尝试恢复旧件。未完成安装事务会阻止卸载，卸载助手失败退出 2，只尝试删空安装目录。个人文件保留由安装契约区分。 |

**S-30 · P2 · 替换基础 VM 模板时，后续克隆失败会留下模板空窗。**【源码已确认】`internal/cli/setup.go:swapBase:245–265` 在锁中先删旧模板再克隆构建副本。【当前环境已实测】Go overlay 仅增加临时测试，执行生产函数和 `internal/vm/vmtest/fake.go:Clone:103` 同接口后端。12 GiB 旧模板和独立 12 GiB 项目 VM，构建新模板 16 GiB。成功则 16 GiB 模板就绪，构建 shell 失败保留旧模板。只令最终克隆失败，返回错误，旧模板及就绪标记消失，16 GiB 构建副本与项目 VM 均在。业务风险是后续创建不可用，已有项目数据未丢。【产品设计判断】在切换前验证新模板并保有可原子恢复的旧引用，或者明确保留可重试的替换阶段。【待目标实机验证的缺口】对支持的宿主虚拟化后端，在可恢复样本盘上令最终模板复制失败，核对原项目 VM、模板标记、新环境创建与重试结果。当前没有真实虚拟磁盘。

【待目标实机验证的缺口】本机无法运行 Hyper-V/NSIS/PowerShell。用旧版本含个人文件的样本盘做一次中断后覆盖安装，再正常启动并核对应用版本、浏览器资料、项目、终端和暂停意图，用另一目录重装并卸载旧副本，校验预期保留目录。macOS 还需签名／公证发布路径和实机迁移；当前发布就绪命令的签名缺项不能推断远端配置状态。

### 工作包八 · 从注册、平台分支和后台入口反查

| 入口族 | 实际可达性、处理与剩余证据边界 |
| --- | --- |
| 【源码已确认】程序入口、路由与兼容范围 | `cmd/cage/main.go:442–452`、`cmd/cage-client/main.go:68` → `internal/workbench/server.go:181–328,385–628,670–770`。实际构造启用 Codex-only，`codex_cage.go:retiredClientRoute:10–23` 在路由发现和分派中排除 Claude 专用、旧外部会话、T3、Magpie、Herdr、Orca。`runtime_restore.go:queueWorkbenchRuntimeRestoreLocked:34–45` 另拦已退役服务的后台自启。原生客机通过 `native_routes.go:nativeWorkbenchRoute:7–31` 再过滤。macOS 初装与 Windows 远程绑定继续裁剪；`remote_gateway.go:routeRemote:261–308` 区分本地控制、运行环境和 tenant。路由有注册仍不代表默认可达。 |
| 【源码已确认】退出、定时和恢复 | `internal/workbench/lifecycle.go:startMonitors:112–206/beginClose:209–220` 有独立后台任务，小时唤醒涵盖诊断清理、更新和订阅到期。`runtime.go:networkMonitorRound:1057–1117` 让出给等待项目操作，`TryLock` 失败记录跳过，5 秒是节拍。`safety.go:monitorSafetyWithProbe:1210–1467/deferUnconfirmedObservation:1527–1583` 在压力和不确定观测下重验上下文，只记重检时间，未验证报告不会续租。`proxy.go:586–605` 在空闲且到期时后台刷新。真实监控长时间排队上界和真实连接截止尚缺观测。 |
| 【源码已确认】其他网络宿主和远程链 | `internal/limaembed/limaembed.go:40–51,70–138` hostagent 模板和产品闸门使用不同入口。`cmd/cage/main.go:281–293`、`internal/containerenv/worker.go:209–257,306–315/network.go:39–84` 建立容器自己的闸门。`internal/workbench/windows_guest.go:280–294/windows_network.go:98–152` 配对 helper 单独管理。`deploy/windows/remote-egress/main.go:29–98` 用回环代理入口。`internal/remotehost/manager.go:run:78–136,137–165` 拒收并关闭迟到会话。`internal/relay/server.go:join:235–320/remove:352–380` 锁中摘房间，锁外关闭双端，物理断线需目标验证。`internal/workbench/devices.go:inviteDevice:651–776` 落盘前再次核对邀请代次和取消状态。 |
| 【源码已确认】普通终端、SSH 接入和旧 worker | `internal/workbench/terminal_service.go:1–1126/mobile_cli_http.go:1–948/mobile_cli.go:1–410/mobile_cli_store.go:1–592/mobile_cli_supervisor.py:1–150` 已核主要入口、准入、输入和恢复。`entry_ssh.go:1–1605/entry_kept.go:1–322` 补读全部函数及切换到保留终端。纯 exec／SFTP 不走窗口 PTY，PTY 的重连匹配设备和终端，兼容旧 worker 重启标为中断，不重放消息。保留终端清理 `entryCheckKept:224–252` 用检查前快照，`entryKeptBusy:258–274` 可等客机 20 秒，终态移除前未重查新接入或 `entry_http.go:entryOff:273–296` 已释放的状态。静态竞态待控调度，尚未登记为实测缺陷。 |
| 【源码已确认】浏览器资料、Guest 服务、剪贴板文件 | `internal/workbench/browser_settings.go:browserPreferences/saveBrowserHome:13–76` 先更新客机再写盘，失败回滚未单独核对结果。`browser_data.go:browserDataInput.validate:308–398/browserData:510–575/browserClear:664–759/resetBrowser:889–1036/browserDataAutoClean:1045–1100` 包括业务超时、读取回执及关停重接。`internal/cage/browser-agent.mjs:991–994,1060–1079,1247` 标记路由与重启；`internal/cage/guest-services.sh:52–76,90–120,133–171/guest-start.sh:88–107/guest-wait-services.py:8–33` 处理编辑器、显示、窗口管理器和浏览器依赖及 60 秒 readiness。`internal/workbench/control_port.go:36–61,84–95,129–175` 管理复用和关端口。 |
| 【源码已确认】资料重新打开和宿主菜单 | `internal/workbench/desktop_file_open.go:31–99,101–213,242–288` 每次 claim 再读项目授权，Linux 走 `guestPath`，Windows 和 macOS 各有合成映射及系统打开动作，远端要求先保存。`file_input.go:334–435` 先保存完成记录再发确认，下次轮询补确认。`browser_files.go:408–465` 对 `.part` 校验、同步、排他发布，回执失利用文件身份处理。需实机核对跨项目撤销、宿主打开成功但确认丢失、Save As 到新目录后的再次打开。 |
| 【源码已确认】诊断、原生队列、缓存与附件 | `internal/workbench/diagnostics.go:diagnosticExport:76–104/exportDiagnostics:129–223` 单次导出、暂存、归档完成检查和重命名；`internal/diagnostics/store.go:cleanLocked:123–162` 按日期与容量清理。`agent_native.go:agentNative:35–175` 区分提交、领取、完成与回执过期，领取后不再按 pending 时限处理，前轮队列主题保留。`cache_maintenance.go:cacheMaintenanceRun/selection/cacheMaintenanceAction:66–173` 锁内校验当前运行及一次性清单，结果不确定后重新盘点。`desktop-files.py:Broker.start/snapshot:47–73,119–174/main:716–721` 由轮询或启动做清理。`browser-uploads.mjs:100–159` 由关页与主框架切换释放附件。 |
| 【源码已确认】仍活跃的补漏入口 | `internal/workbench/favorites.go:serveFavorites:58/changeFavorites:92`、`appearance.go:getAppearance/saveAppearance:154–191`、`resources.go:resourceStatus:35/applyResources:139`、`vault_http.go:vaultList/vaultMutation/guestVault/vaultBrowser:40–220` 和 `tailnet.go:tailnet:16–92` 仍注册。已核设置有效性与授权、返回及错误出口。Vault 的解锁、重新认证和网页源绑定保留为防护范围。Go 组件覆盖了收藏并发写、主题异常写入和资源的数据回读，真正客机系统服务与外部身份未贯通。 |

**S-31 · P1 · 再次重置浏览器失败后，后续启动可能移除之前唯一的恢复副本。**【源码已确认】`internal/cage/browser-data-profile.mjs:writeResult:65–66/applyPendingReset:91–134` 用单一结果文件保存保护目标。新结果 `expired` 或 `failed` 覆盖 `incomplete` 后，下一轮启动的清理失去旧副本保护。【当前环境已实测】三个临时目录写入合成标记。先模拟 seed 失败且回滚失败，留下旧目录，下一次启动创建空 profile。无第二个请求时旧标记仍在。第二请求过期或再次失败两个分支中，后一次启动实际删除旧标记。生产函数、真实临时文件、仅故障点注入，未验证真实磁盘事故频率。【产品设计判断】分别持久化未恢复的副本与当前请求结果，只有成功恢复或经用户确认的成功重置才解除保护。候选版需复跑两类失败与无请求对照。

**S-32 · P2 · 清除下载记录的成功状态可能无法跨重启维持。**【源码已确认】`internal/cage/browser-downloads.mjs:DownloadManager.forget:189–199` 在旧清单仍有效时修改内存、清暂存，未处理 `persist()` 的失败结果。`internal/cage/browser-data.mjs:clear:391–407` 的上层完成摘要没有该阶段写入失败的状态。【当前环境已实测】保存一个合成终态下载，模拟清单写回失败，返回 `{removed:1,kept:0}` 且内存为零，同目录重建管理器重新读到一条。原下载成品不参与断言。【产品设计判断】先持久发布新清单，再清理对应暂存，失败明确回报本步骤与已提交阶段。

**S-33 · P2 · 桌面下载重试落盘失败会停在「保存中」。**【源码已确认】`internal/cage/desktop-downloads.py:Downloads.retry:170–178` 先改为 `saving` 且不可重试，`persist()` 抛错时没有启动线程。`save:150–168` 又存在文件复制后记录写不了的不同异常出口，可能留下已复制的文件，后者本轮未做双副本结论。【当前环境已实测】用一条仍有完整源的失败下载，对重试的写盘点注入 `OSError`，内存 `saving`、不可重试，重建管理器后读回 `failed`、可重试。【产品设计判断】写入失败还原可重试状态，提交后重试时能找回已复制的成果。

**S-34 · P2（兼容入口）· 转发设备的旧历史操作没有接通。**【源码已确认】`ui/src/mobile-cli/main.jsx:718–719,760` 在有 `earlier_parts` 的非 Codex 会话显示入口，`earlier.jsx:12,20,27,34` 签发三个读或拆分请求。`internal/workbench/mobile_cli_http.go:51–53` 工作台有注册，`internal/workbench/device_links.go:743` 转发前使用 `internal/mobilelink/operations.go:sessionPath:36/allowed:186–191/operations:285–287`。当前默认 Codex 会话不会显示该功能。【当前环境已实测】原 Go 转发处理器配合计数后端，同样传输正常会话读取和打开获 200，三条旧历史操作均 404 且没有触发后端调用。【产品设计判断】明确兼容能力，按产品定位接通合法操作或隐藏该链路在此连接上的按钮。

**S-35 · P2 · 单条损坏会话记录会阻断整个冷读目录。**【源码已确认】`internal/workbench/mobile_cli_store.go:record:408–456/summaries:458–505` 任何合法文件名的无效内容即返回错误，`internal/workbench/terminal_recovery.go:restoreWorkbenchSessions:144–147` 整轮提前结束。【当前环境已实测】用实际 Go store：健康记录独立可读，冷读列表为 1；再加入另一条合法命名的截断 JSON，用新 store 冷读列表为 0 且报无效记录，健康条目仍能按 ID 读取。没有运行 HTML 页或真实 VM 重启。主机接口的 500 来自 `mobile_cli_http.go:383–386` 静态推导。【产品设计判断】保留损坏文件供恢复并报告具体条目，隔离单条失败以便其他会话继续恢复。

**S-36 · P2 · 缓存只恢复一部分时会显示全部完成。**【源码已确认】`internal/workbench/cache_maintenance.py:restore:400–426` 跳过仍标记为已移动但源缺失的项目，结果中没有失败行则为 `complete`。`batches:334–349` 在剩余源暂不可见时隐藏该批次。【当前环境已实测】三个缓存移入恢复批次，临时移走其中一个。恢复返回 `complete` 但只恢复两个，盘点失去该批次。将合成项放回后按原编号重试能恢复第三个项。受保护内容未变，没有永久丢失的证据。【产品设计判断】缺失项目保留在恢复列表并报告 `partial`，重试原批次只作用于尚未提交的项目。

**S-37 · P3 · 外观设置已保存时，浏览器缓存写入失败会误报整体失败。**【源码已确认】`ui/src/appearance.jsx:AppearanceProvider/update:110–137` 的同一异常处理包住已成功的 API 和后续本地缓存写入。【当前环境已实测】Node 执行原函数，`api` 在两个独立用例都收到并确认 `mode=dark`。正常 localStorage 返回 `true`，模拟 `QuotaExceededError` 后返回 `false` 并设置 UI 错误。API 及缓存为替身，不推断服务端真实磁盘状态。【产品设计判断】服务器结果与本地启动缓存分别处理，刷新时仍可重新加载服务器值。

补查 `internal/workbench/environment_versions.go:synchronizeEnvironment:167–201/upgradeEnvironmentTools:207–256`，更新先收住网络，工具任务退出后取消并等待监测，成功才重新连接。`internal/workbench/native_maintenance.go:114–195` 原生路径在作业接受前后均复核使用状态，读回已装版本后才清待恢复标记。`windows_resources.go:18–37,117–165` 保存资源与实际重配分开，重配失败可能留停机。`macos_resources.go:58–81` CPU 比例要求同一次启动、短间隔和计数单调。`internal/workbench/jobs.go:submit:50–83,123–152/finishLocked:155–176/close:269–277` 停止抢占、按作业 ID 发布，关闭等待带取消。`server.go:requestStopWith:1121–1136` 忽略停止标记写错，`internal/cage/job_stop.go:20–85` 标记对迟到后台启动仍有意义，目标需复测标记失败后的停止确认。

低频入口补查 `ui/src/appearance.jsx:50–77,106–136`、`ui/src/browser-favorites.jsx:43–49,71–121` 与 `internal/workbench/favorites.go:58–163` 的校验、锁内重读及落盘错误。`internal/workbench/audio.go:audio:48–104/streamAudio:107–136` 按通道计数、释放源并等发送结束，区分原生平台。`internal/workbench/native_control.go:exchange:52–94/expire:96/close:106/macOSWindowQuick:157–177` 指派串行槽、有时限及一次回退。Windows 的旧 Claude 快速控制唯一入口由 Codex-only 过滤，macOS 浏览器窗口仍可达独立入口 `macos_claude.go:18–24,78–103`。

**S-38 · P2（容器模式）· 早起的容器状态查询可以在晚回时恢复旧缓存。**【源码已确认】`internal/containerenv/engine.go:FreshState:223–228/finishStateRead:242–260` 按运行记录与缓存代次校验，随后用完成时间确定替换。对同代的两次独立查询，较早开始却较晚完成的结果有更新的完成时间，因而可覆盖已发布结果。【当前环境已实测】生产 `Runtime` 使用本地替身引擎。旧查询先开始且阻塞，新查询返回 `new`，普通 `State` 也返回 `new`。释放旧查询后，普通 `State` 返回 `old`。未观察真实容器上的用户可见频率或写操作后果。【产品设计判断】保留单次共享读取，发布时校验单调查询顺序与运行代次，防止结果倒退，继续拒绝复用失败结果。

【当前环境已实测】对账前轮主题中两条，在合成数据上重新运行生产函数。短码配对 `ui/src/devices-dialogs.jsx:decide:90–95` 发送空对象，与 `internal/workbench/devices.go:answerInvite:799–823` 的当前核对字段不匹配。现有前端 fixture `ui/scripts/devices-fixture.mjs:141–145` 无条件收下，因此其通过不证明实际批准接通。Go 实际审批处理器返回 409，传入当前窗口显示的合成值则返回 200 并进入确认。旧日志 `internal/diagnostics/legacy.go:ImportLegacy:49–58` 无法看到 `internal/diagnostics/stream.go:flush:50–55` 的写入错误。目的目录为无效文件时实际报告成功、删除旧件且无归档。正常对照归档存在。两条为历史主题复核，仍不替前轮文件分配缺失的编号。保留已绑定当前邀请的校验，并要求诊断导入成功写入后才移除源。

【源码已确认】补齐 `internal/containerenv/worker.go:connectGuestSSH/shareEnvironment:332–506`，连接和共享遇到超时、中断或挂载未通过会关闭当前 transport。`internal/tenant/runtime.go:sleep/close:94–106/bootstrap/check/recheck:139–209` 清理活跃请求、闲置连接，认证状态和工作台响应分别复核。`internal/workbench/windows_projects.go:ensureWindowsProjectShare:122–190/windowsProjectForHost:191–206` 先校验，再发布共享与反向映射，已结束的连接拒绝复用。`windows_network.go:openWindowsPacketRelay/readWindowsPacketReady:173–258` 有 25 秒准入时限，双向关闭和子进程等待。`macos_screen_sharing.go:inspectMacOSScreenSharing/probeScreenSharingRFB/readScreenSharingRFB:250–505` 区分端口、握手与原生授权，不把有服务回包当作已授权。Windows 项目与 macOS 显示正反支路的宿主侧组件夹具已补验，实际系统后端仍需接通。

#### 从文件重开和原生安装恢复接续

**S-39 · P2 · 主机程序尚未受理文件打开时，短暂失败会阻断同一请求恢复。**【源码已确认】`ui/src/browser-downloads.jsx:useDesktopFiles:106,141–159` 在调宿主桥前登记 `handled`，失败后只报告错误，后续轮询跳过同一 ID。`desktop/windows/MainWindow.cs:699–706` 发起本机后端动作，`internal/workbench/desktop_file_open.go:DesktopFileForConnection:172–189` 在绑定连接后才领取。领取前失败时，`internal/cage/desktop-files.py:Broker.snapshot:61–72` 仍会列出该请求，超过 60 秒后清理。【当前环境已实测】执行生产前端 Hook，并替换轮询、React 状态和宿主桥。在同一连接中，两次轮询均读到有效请求，首次宿主调用模拟领取前失败后，第二次轮询没有再调用宿主，文件保持未打开。正常对照仅执行一次并领取。【产品设计判断】只在确认尚未领取后允许重试。领取或已经打开但回执未送达的情况应查原请求结果，避免重复弹出本机应用。【待目标实机验证的缺口】Windows WebView2 中让本机文件操作在连接绑定前遇到短暂控制器中断，恢复后核对同一请求的宿主调用次数和客机终态。另用正常文件打开核对 Windows 单次打开。

**S-40 · P3（macOS 安装恢复）· 首次进入恢复时，解析失败返回两条冲突的提示。**【源码已确认】`internal/workbench/macos_install_recovery.go:macOSInstallRecovery:78–97` 在 `readJSON` 已写错误后再写 409。`internal/workbench/server.go:readJSON:803–824` 为内容类型或格式分别写 415 或 400。HTTP 保留首个状态码，随后又返回「请先确认原安装记录」。已存在恢复记录的分支在 `macos_install_recovery.go:151–154` 会直接返回。【当前环境已实测】分别通过隔离 Go HTTP recorder 和生产工作台路由验证。格式无效时为 400 和两条提示，格式合法但阶段不符时为 409 和一条提示。【产品设计判断】分别处理输入解析和恢复阶段，只返回本次失败原因。保留两条请求作为回归对照。

【源码已确认】复核 `internal/workbench/file_input.go:desktopFileRequests/acknowledgeDesktopDownloads/resolveSharedDesktopDownload:334–435`、`desktop_file_open.go:desktopFileOpenAction/DesktopFileForConnection/hostFileCommand/openHostFile:101–213,242–286` 和 `browser_file_desktop.go:BrowserFileForConnection/saveDownloadedStream:114–227`。宿主认领后只有一条完成回执，成功后回执接口仍可能失败。已有文件落盘、记录保存和宿主打开回执应分别验证。另存后移走文件的回退缺口与 Linux 客机下载打开分流是前轮已知条目，本次只核对源码现状。

【源码已确认】`internal/workbench/terminal_windows.go:startTerminal/Wait/closeConsole/Close:30–121,133–161` 的失败退出回收 pipe 和控制台，`Close` 并发排空输出以等待 ConPTY，`Kill:134` 的对象是宿主进程。`internal/maclogin/login_darwin.go:currentScreen/close/handle:47–56,90–133` 与 `internal/guestos/macos_profile.go:FinishMacOSSetup:217–240` 覆盖安装画面和持久化，错误仍提示重试。`internal/cage/chatgpt-desktop-install.sh:cage_install_chatgpt:94–140` 先预下载再关应用，最后安装或校验失败时脚本没有重启分支。`internal/workbench/maintenance.go:runDesktopPackageMaintenance:270–280` 回报作业错误，`ui/src/chatgpt-desktop.jsx:106–124,155–174` 显示错误并刷新状态，同一次更新只有成功分支会尝试打开应用。`packaging/windows/Cage.nsi:Main/Uninstall:755–833,835–910` 中安装助手的失败会中止，快捷方式和注册表写入的实际失败反馈仍需受控 NSIS 实测。实机接续见执行计划。

### 全量缺陷优先级清单与跨模块协调修复方案

以下排序覆盖当前可逐条核对的记录及此前已知主题。历史 S-09～S-23 的原始条目、优先级和逐项证据尚未恢复，合并时需保留原编号。S-24～S-38 为本轮可独立复核的 15 条，无法据此判定它们与缺件有没有重合。

| 顺位 | 问题范围 | 建议的同版本收口与验收 |
| --- | --- | --- |
| 1 · 持久性与身份发布前修复 | S-31、S-44；S-01～S-03、S-05、S-08、F-01、F-02、N-01、L-01、L-02。另有前轮已知短码配对、MCP 配置保护、诊断归档和旧日志主题需与原编号合并。 | 先保护浏览器恢复副本和旧日志，保证下载 ID 对应原成果，再修复会话归属、停止目标与进程组、凭据归属与输出保护。保留严格的账号／项目身份确认。网络暂停、恢复与更新来源作为独立发布前条件。用合成记录、旧版本配置、正常授权回执及目标平台外部观察验收。 |
| 2 · 恢复与用户操作结果 | S-04、S-06、S-07、S-24、S-25、S-27、S-28、S-30、S-32～S-36、S-38（容器模式）、S-39、S-41～S-43、S-45～S-51；F-03～F-08、L-03～L-05、L-07、T-01～T-02、M-01～M-04、PERSIST-TEMP-01。 | 用真实业务 ID 绑定异步完成和导航代次。将执行、持久化、结果读回与资源清理分阶段确认。隔离单条损坏，失败恢复能从同一编号查询。对挂载、暂存、上传、下载、恢复和升级做并发、取消、失败后续跑的正常对照。 |
| 3 · 文案、浏览器预览和长期资源 | S-26、S-29、S-37、S-40（macOS 安装恢复）、L-06。 | 统一默认协议识别、外观保存反馈和下载通知去重保留期。用真实本地 HTTP、1/100/1000 条历史、本地缓存失败及安装恢复的单一错误响应作为回归。 |

| 修复顺序 | 依赖与独立验收 |
| --- | --- |
| 先保护历史和原件 | 按操作分别持久化待恢复副本、可信终态与清理责任。失败注入覆盖复制前、发布前、发布后未收到回执和下次重读。回归需保留 S-31 的第三次启动、S-32 的冷读、S-35 的损坏单条及 S-36 的部分恢复对照。S-38 需同时验证较早查询晚回、失败读不被复用和记录变化即时更新。 |
| 再对齐会话和异步结果 | 稳定账号、项目、官方线程和轮次身份；接收回执与执行确认分开。让终止操作只消费本轮请求，阻止旧响应改变当前意图。按同配置重跑 S-05～S-08、S-24、S-25 和手机长断线。 |
| 再落实连接、授权和本地交接 | 保持暂停意图与网络代次，观察已存在连接清理。修复正常设备批准字段衔接而保留身份核对。以正常授权测试项目、实验账号及配置隔离验收扩展和跨设备回调，凭据防护以防护测试与密钥不入证据为约束。 |
| 最后完成实际候选版交付验证 | 一台 Windows 宿主与实际 Debian 13 客机，原生终端、官方应用、真实挂载和手机配对，从带旧数据的安装开始，跑到关机、隔日恢复、覆盖更新、迁移回滚、卸载。核对版本、状态、持久化结果和部署渠道。Linux 或模拟组件测试只计各自范围。 |

### 覆盖结论

【产品设计判断】包二后半至包八均已推进并落盘，当前完成的是所列入口与分支。本轮源码反查覆盖了默认入口、注册过滤、复用服务、主要恢复与条件平台的接通判断。完整的 1,566 文件候选源、1,682 边界归属和 3,963 位置已重新枚举。未对每个候选逐分支签收，官方应用内部也无仓库代码可审。可逐条复核的剩余源码与实机检查列于[当前覆盖计划](codex-cage-audit-plan.md#2026-12-15-执行与覆盖)。发布结果维持 `UNVERIFIED`，没有可发布结论。

下文保留[第一轮执行位置](codex-cage-audit-plan.md#当前执行位置2026-12-14)及其问题和证据。旧文中的“最新一批”“本轮”“累计 26 组”对应各历史批次。当前从本页新增问题及计划中的接续点推进。

## 第一轮：发起并控制一次 Codex 开发任务

审查版本：`cd50d255dc1e52b0bc80122dcfa0fc83ab2e52d6`；2026-12-14；主代理与用户指定的 6.3 Astra 协作。只覆盖工作包一和工作包二前半段。本文代码路径相对 `super-cage/`，坐标以该提交为准。短文件名中，Go文件及`codex_sessions.py`位于`internal/workbench/`，`codex-account.py`位于`internal/cage/`，JSX/mjs位于`ui/src/`。以下四种标记分别表示源码事实、本地观察、具体运行缺口及设计建议，互不替代。

### 轻量产品校准

以下整表为【源码已确认】。

| 当前实际入口/组件 | 实际职责及边界 | 代码坐标 |
| --- | --- | --- |
| Windows/桌面工作台 → Go Server | 管理环境、项目共享、账号调度、PTY、会话索引和原生桥；实际构造默认为 `codexOnly=true` | `internal/workbench/server.go:231,385,680` |
| 官方 ChatGPT/Codex 图形应用 | Cage 负责软件包、systemd 桌面会话、VNC/输入、目录选择与认证交接；官方应用内部模型/任务状态不由 Cage 自有会话控制器实现 | `ui/src/chatgpt-desktop.jsx:212`；`internal/workbench/chatgpt_desktop.go:85,151,239`；`internal/cage/chatgpt_desktop.go:71,87` |
| 工作台“Codex 会话” | React/xterm → WebSocket → 宿主 PTY 中的 SSH → Debian 客机官方 CLI TUI；可绑定 Cage 会话和官方线程 | `ui/src/main.jsx:745,766`；`internal/workbench/codex_terminal.go:150,246,286,408` |
| 手机向空闲 Codex 会话发消息 | 同一会话的另一执行入口；客机监督进程运行 `codex exec --json`，界面轮询官方 rollout；不是桌面 TUI 内插单 | `internal/workbench/codex_sessions.go:493`；`codex_sessions.py:1221,1269,1323` |
| 有代码/UI但当前主动禁用的模块 | Claude 账号/桌面/Science、T3 Code、Magpie、Herdr、Orca、旧 external-session 入口被过滤。各 hook `enabled:false`；终端接管/原生 Magpie 自动路由在 Codex-only 分支不会接管。属于保留上游实现，不能认定为产品未完成 Bug | `internal/workbench/codex_cage.go:10`；`server.go:387,680`；`ui/src/main.jsx:262`；`magpie_route.go:82` |
| 仍按环境条件提供的其他代码 | macOS/Windows guest/远程路径不等于本轮 Windows 宿主 + Debian CLI 已运行；本轮只确认 Linux Codex 路径 | `internal/workbench/codex_terminal.go:16,155`；`macos_cli.go:28` |

【源码已确认】`codex-session-pane.jsx:60` 是其他进程拥有线程时的只读/停止/转终端页面，并非 Cage 自研的可审批 Codex 聊天前端。`codex_sessions.go:533` 明确拒绝 `approve`。Orca Codex bridge 是账号登记桥且当前禁用，不能把它当任务 app-server。

### 身份绑定和实际状态转换

以下两表均为【源码已确认】；“核查”描述实现及缺口，不等于已在 Windows 运行。

| 身份 | 创建、绑定、使用位置 | 防错或实际限制 |
| --- | --- | --- |
| 前端 placeholder/tab ID | `main.jsx:createTerminal:753`；`terminal-pending.mjs:pendingTerminalTab:15` | 只用于替换等待标签；没有作为创建请求幂等键传给后端，见 S-06 |
| 宿主终端 ID | `terminal_service.go:startSessionAdmitted:145`；`terminal_session.go:summary:148` | 管理 SSH 的宿主 PTY；它不是客机 PID，也不是模型轮次 ID |
| Cage 会话 `record.ID` / `sharedID` | `codex_terminal.go:createCodexSessionLocked:246,297,310` | `TerminalID` 指宿主终端，`Connection` 指客机状态目录；结束回调和关联落盘存在 S-07 的时序缺口 |
| 账号 ID / subject | `codex_accounts.go:selectCodexAccount:319`、`allocateCodexAccount:397`、`pinnedCodexSelection:550`；`codex_terminal.go:232,278` | 新启动按调度分配，普通启动不接受任意显式 ID；续接固定原账号。客机 `codex-account.py:744` 再核对 subject，错误以 78 退出；登录与运行身份分开 |
| 客机 connection / lease / PID / PGID | `codex_terminal.go:250,277` → `codex_sessions.py:tui_launch:1556`、`admit_tui:1605,1640` | 租约记录 PID、启动指纹、PGID、账号及目录；`execve:1600` 把启动器替换为账号助手/CLI。`run_state:180` 的手机执行存活判断却只跟监督 PID，见 S-05 |
| 官方 thread UUID / 轮次标识 | `codex_sessions.py:bind_lease:417`；`started_thread:907`；`turn_id:631`；`codex_sessions.go:437` | TUI 根据实际持有历史回填；exec 从 `thread.started` 回填。Cage 从 rollout 的输入位置生成 TUI 展示轮次 ID；手机 request_id 通过 `merge_sent:961` 映射。不是将每次 TUI 输入逐条变成宿主结构化任务 |

| 转换 | 完整调用位置 | 异常、超时、乱序分支核查 |
| --- | --- | --- |
| 选择已授权项目 → 准备执行 | `main.jsx:766` → `terminal.go:newTerminal:79` → `terminal_service.go:createTerminal:526` → `codex_terminal.go:197` → `projects.go:prepareProject:41/shareProject:61` → `project_groups.go:projectAdditionalDirectories:84` | `s.op.TryLock` 忙时拒绝，连接/授权失败即返回；`add=false` 不隐式授权新目录；额外目录也逐项检查。创建 HTTP 不带 request context 进入 `createTerminal`，受理后的客户端断线不会自动回滚，见 S-06 |
| 项目/账号就绪 → 组装启动参数 | `codex_terminal.go:224,243,278,280,286,408` → `codex_sessions.py:tui_launch:1556/tui_args:1538` | 准备助手有 15 秒限时；CLI 可选 `-C`、`--add-dir`、`--no-daemon` 逐个探测。自定义启动命令不等于 `codex` 时走普通终端（`codex_sessions.go:157`），不会无声抹掉用户的 flags |
| 预备租约 → 官方 CLI TUI | `codex_sessions.py:admit_tui:1605` → `os.execve:1600`；账号助手 `codex-account.py:744` → `os.execve:760` | admission/state 文件锁下核查手机活跃轮、其他终端租约、外部 writer、账号/线程变化；续接要求有历史且 CLI 明确支持 resume；失败退出 75，账号拒绝退出 78。宿主 `terminal_session.go:185,529` 暴露退出码，`codex_terminal.go:421` 触发账号复查 |
| 键盘/纠偏/排队 → CLI | `views.jsx:751,755` → `terminal.go:242,248` → `terminal_session.go:280,294,349` → PTY `Write` | 工作台转发字节，Enter/Tab/Esc 的任务语义由官方 TUI处理。`inputChain` 仅排序输入；Go 输入队列按字节预算背压，不是任务队列。断线丢键已有 T-01，本轮不重记。队列没有 turn/lease 约束，见 S-08 |
| CLI 输出 → 当前屏幕/重连 | `terminal_session.go:read:541` → `terminal_session.go:subscribeFrom:450/terminalSubscription.next:478` → `terminal.go:writeTerminalStream:278` → `views.jsx:receiveFrame:575` | 16 KiB 读块、512 KiB保留历史、慢订阅者4 MiB预算；溢出从历史补读，无法续偏移时重置并重画。`terminal.go:194` 限输入帧/读超时，前端 `views.jsx:622,697,714` 有重连和连接超时。断开订阅不杀任务（`terminal_session.go:506`） |
| 需要工具许可 → 执行/拒绝 | 官方 GUI 内部或官方 TUI 内部；Cage 的相关接入为前述 VNC/PTY；`codex_terminal.go:278` 不覆盖审批/沙箱策略；账号配置合并见 `codex-account.py:66,622,755` | 没有 Cage 拦截 Codex 工具请求再结构化放行的代码。TUI显示审批、用户键入选择由CLI处理。手机exec路径拒绝approve（`codex_sessions.go:533`），不应把通用 Claude approval UI/测试当作 Codex审批验证；具体缺口见 G-01 |
| 桌面/手机停止绑定 TUI 当前轮 | `codex-terminal-header.jsx:49` 先读最后running轮 → `mobile_cli_http.go:911` → `cli_channel.go:stopTerminalConversation:943` → `terminal_session.go:enqueueInput:280` | 检查快照最后ID/status、授权，重复stop有5秒抑制（`mobile_cli_store.go:284`）；只发送 Esc，不发系统信号。无官方“已停”确认屏障，输入队列写出时不再检查轮次；审批中stop与立即新消息受 S-08/G-01 约束 |
| 手机空闲会话发起 exec | `mobile-cli/main.jsx:642` → `mobile_cli_http.go:863` → `cli_channel.go:698` → `codex_sessions.go:493` → `codex_sessions.py:send:1221` | 前端保留request_id重试；宿主操作锁/账号/目录检查；客机admission锁中核同ID摘要、已有活跃轮、桌面租约、其他writer；同ID同内容返回成功，异内容拒绝；先持久化接收再launch。`queued`是接收回执，不是并行待办队列 |
| 手机 exec 停止 → 再发 | `codex_sessions.py:launch:1208/supervise:1323/stop:1352` → 下一次 `send:1246` | 独立session/PGID；原设计 INT等待5秒、TERM2秒、KILL1秒，`ProcessLookupError`结束；现存监督进程过早结束导致未清组，见 S-05。未知PID指纹拒绝发送/停止，避免误杀复用PID |
| 成功/异常结束 → 落盘 → 下一条消息 | `codex_sessions.py:transcript:789`（`task_complete`/`turn_aborted`/error）、`supervise:1343`、`view:1002`、`merge_sent:961` → `codex_sessions.go:400,424,433,469`；TUI结束 `terminal_session.go:515` → `codexSessionFinished:413` | 原生rollout由CLI写；Cage另存exec接收摘要、结果与宿主索引。部分JSON行跳过，消息按有界尾读；错误码/无完整结果从exec.log提取。读取SSH有15秒context（`codex_sessions.go:255`），返回不可确认时不盲目重发。TUI每轮结束不关闭进程，下一条由同TUI处理；exec下一条只有上轮不再alive才允许。完整历史修复、分叉、跨会话恢复留下一轮 |

### 新确认问题及修复约束

**S-05 · P1 · 手机任务停止成功后，旧孙进程仍可与下一轮并行。**

【源码已确认】`codex_sessions.py:run_state:180` 在监督进程记录exit或退出后判ended；`supervise:1339` 仅等待直接CLI子进程；`stop:1376` 以该监督状态决定是否升级TERM/KILL，没有验证PGID内剩余进程。`send:1246` 随即允许下一轮。不是缺少调用 `killpg`，而是已有升级清理会被过早退出条件跳过。

【当前环境已实测】原版Python助手 + 真实Linux进程组。替身CLI派生同PGID、忽略SIGINT的孙进程（没有setsid脱组）。停止返回 `{"ok":true}`，旧孙进程仍为`S`；相同connection更换request_id可发送，新轮exit=0时旧进程仍为`S`。测试以subreaper回收，未留下临时子进程。证明助手清理契约失败，不证明官方CLI所有任务会触发。原始片段：`supervisor 11 / grandchild 13 / PGID 11 → stop ok → old S → resend ok → new exit 0 / old S`。

【产品设计判断】停止应在可确认的执行容器/进程组清理完成后才释放新轮准入；升级信号不能只看组长。需要同时保留PID指纹与不误杀其他进程的约束。回归应覆盖同组残留、正常全部退出、未知身份拒绝，不削弱客机隔离。

**S-06 · P2 · 桌面创建回执丢失后，点重试会创建第二个活终端。**

【源码已确认】`main.jsx:createTerminal:766,770` 的错误保留placeholder；`main.jsx:2505` 重试同创建入口，没有request_id；`terminal_service.go:terminalRequest:26` 也没有幂等键；`codex_terminal.go:246,250` 每次生成新会话ID与connection。`s.op`只防同时执行，不能找回已成功的上次创建。不是重复发模型消息的已知问题。

【当前环境已实测】生产Go HTTP创建处理器、记录文件、真实Linux PTY及回环SSH；客机使用已有替身CLI/helper夹具。将第一次成功响应视为丢失，再提交完全相同body：返回不同终端与Cage会话ID，两条都live。`TestRound1LostCreateReceiptDuplicatesLiveCodex` 观察到 `057df408810d20f6/2147cd9896782460`，对应不同会话 `15dc5ddf…/35b733df…`。没有宣称重复执行了尚未发送的用户任务。

【产品设计判断】由placeholder携带稳定创建请求ID，后端将ID绑定同一创建结果；结果不明时先核对已有终端。回归要求丢回执重试回到同一个终端，同时真正新建两次仍可获得两个独立终端。

**S-07 · P2 · 快速正常退出与关联落盘乱序，留下错误的恢复标记。**

【源码已确认】`terminal_service.go:181` 已启动 `session.run()`/finished回调，`codex_terminal.go:294` 返回后才写 `TerminalID/TerminalRunning=true:310`。回调 `codexSessionFinished:433` 只在record已经绑定该终端时写false；没有保证绑定先于结束。`codex_sessions.go:448` 刷新可修正显示Owner/Running，却没有重置持久的TerminalRunning。恢复候选看 `terminal_recovery.go:30,37,160`。零退出本应清理，因此不是非零退出保留恢复的正常设计。

【当前环境已实测】真实HTTP open/PTY，替身SSH立即exit0。通过临时Go overlay在 `codex_terminal.go:294` 后等待worker结束，只固定源码已允许的先后顺序，不加入新状态写入。得到 `HTTP 200; exit=0; ended=true; TerminalRunning=true; recovery candidate=true`。此观察含调度控制，不是原版产品在实机上的发生率。

【产品设计判断】先完成租约/终端关联再发布运行worker，或在同一终态协议中防止运行标记覆盖已结束结果。下一轮验证恢复时只允许本来未完成的终端重开。当前只确认错误恢复候选；有历史、无冲突等条件仍由 `codex_terminal.go:357` 检查，不能推断会自动重发任务。

**S-08 · P1 · 对A轮的停止请求会作为无身份的Esc，在B轮可见后才写出。**

【源码已确认】`cli_channel.go:944` 的turn检查发生在受理时；`escape:957` 重新按会话查终端后只调用 `enqueueInput("\x1b"):970`。`terminal_session.go:264` 队列只存string；`writeInput:349` 写出前没有turn、lease或generation校验。短时间重复stop的抑制不能解决延迟输入错轮。属于控制动作缺失身份绑定的代码缺陷，不仅是UI建议。

【当前环境已实测】生产Go stop处理器/输入队列 + 可控PTY替身。前一笔Write阻塞时stop A返回HTTP200；把客机观察切为B running、真实读取B视图后才放行前笔；随后PTY收到A的Esc。日志为 `A stop HTTP 200, B observed status running, subsequent PTY write "\x1b"`。未使用官方TUI，因此没有把“B被实际中断”冒充已测结果。

【产品设计判断】控制动作需要绑定仍有效的轮次/租约，并区分“发送中断键”和“官方轮次已停止”；在不能确保目标的情况下返回状态变化，而不是把接收入队当停止完成。应保留CLI原有纠偏/排队体验，不能用不加区分的强杀替代所有Esc。

### 具体运行缺口与单步复核

以下整表为【待目标实机验证的缺口】。这些是对已追清代码的具体待验点，不是整个审查停止的理由。

| 编号及尚缺证据 | 卡住的组件/系统调用 | Windows宿主 + Debian客机的一步操作与独立观察 |
| --- | --- | --- |
| G-01：真实工具审批中按stop是否拒绝审批并结束原轮 | 官方TUI审批内部不在仓库；本机官方CLI `0.172.0-alpha.2` 在 `thread/start` 读取AGENTS时，构造bubblewrap沙箱报 `No such file or directory (os error 2)`，未到模型或工具阶段；不是证明Cage产品沙箱坏了 | 在一个无害项目中让工具请求必须审批，保持审批框打开时点一次“停止本轮”；观察官方rollout的`turn_aborted`及工具原本要写的标记文件没有产生 |
| G-02：stop后立即输入下一条、迟到Esc在官方TUI的具体作用 | S-08已证明控制器迟到写出；CLI的composer/审批焦点和轮次消费没有结构化回执 | A输出末尾点stop并立即提交无害B；核对A/B的rollout轮次与B是否被意外中断，必要时为SSH输入施加短延迟复核，不改真实项目 |
| G-03：官方CLI派生后台孙进程时的清理 | S-05已验真实Linux进程组，CLI本身是否额外管理其工具子进程未验；不能以监督PID消失代替所有进程消失 | 从手机发起在测试项目运行后台sleep并记录PID/PGID的任务，点stop后立即发“读取标记”，在客机用`ps`核对原PGID及记录的PID是否都消失 |
| G-04：Windows ConPTY关闭及SSH远端退出 | Linux无法执行 `CreatePseudoConsole/CreateProcess/ClosePseudoConsole`；`terminal_windows.go:49,99,134,140` 只在目标OS运行；本地Kill指向SSH进程，不能由此断言客机树已清空 | 在真实终端运行无害子进程后关闭终端，核对宿主ssh已退出、客机PID/PGID已清理，且下次同项目可开终端；同时观察UI不挂住 |
| G-05：S-07恢复标记的用户可见后果 | 已控制调度证明错误标记；未运行真实Windows控制器重启与自动恢复 | 恢复一条已有历史的Codex终端后立即正常退出CLI，再重启工作台；检查是否错误重开该终端，且没有自动提交新消息 |
| G-06：官方GUI内的纠偏/审批/排队/下一轮 | 本轮仓库只覆盖图形接入边界，没有安装后的官方应用和显示服务；无法审查不可见的官方实现 | 在同一测试项目的官方应用完成“发起→审批→运行中纠偏→排队→停止→下一条”，核对应用自身历史与文件结果；不以Cage CLI测试替代 |

【产品设计判断】当前源码实现的边界很清楚：普通TUI保留官方任务交互，Cage负责进程与索引；手机空闲会话exec不提供运行中插单或Codex结构化审批。需要产品层明确说明两入口能力差异，不能因为仓库有通用approval组件就宣传已支持所有Codex审批。

【当前环境已实测】完整运行命令、失败原因和正常对照见[原运行记录的第一轮追加](audit/evidence/runtime-controls.md)。没有修改正式实现、永久测试、配置或真实账号，没有提交推送。本轮到此停止；下一轮准确接续位置保存在原计划。

---

以下为此前已有审查记录：

此前执行方式参照[真实边界契约](audit/BOUNDARY-CONTRACTS.md)。历史批次在 `02b3eab` 上用生产模块与真实内核 `EFBIG` 复现 [PERSIST-TEMP-01](audit/findings/persistence-contract.md)：两个原子写入器各遗留4096字节临时文件，恢复写入后仍在，旧内容完整。原证据保留，不计作本轮新发现。

审查基线为 `codex-sandbox` 的 `80eb417d32648333ed565b65a60a5416717484b6`。2026-12-14 更新桌面终端输入、双窗口设置和手机会话恢复的验收。本轮提交审查记录，产品测试使用该基线。Computer Use 按已定范围排除。[产品基线](https://github.com/SOMEBODYJUN/co-work-anl/tree/80eb417d32648333ed565b65a60a5416717484b6) · [上轮审查记录](https://github.com/SOMEBODYJUN/co-work-anl/blob/2a1f67c2785dc7f6cc6d718ce36d709c4e7ca2b8/super-cage/docs/review/codex-cage-audit.md) · [前轮核对的同提交 Linux CI](https://github.com/SOMEBODYJUN/co-work-anl/actions/runs/49450872530)

本轮和 6.3 Astra Ultra 将审查推进到整段用户旅程。启动到停止重开，以及合成 Git 项目从接手到重开续作，已有连贯复测。代理与隔离的验收条件、完整工作日阶段、逐文件批次和给 Pro 的接手任务见 [全流程审查执行计划](codex-cage-audit-plan.md)。

深度审查的首批复跑在[机器证据](audit/evidence/first-batch.json)和[独立复核](audit/evidence/independent.md)登记，本页的问题编号沿用。候选版验收从[发布闸门](audit/RELEASE-GATE.md)继续。

## 上次登记的复现

与 6.3 Astra Ultra 并行验收。我检查桌面终端与双窗口设置，协作者检查手机与桌面会话接力、停止和丢回执。以下七处用合成会话与文件复现。

| 编号和影响 | 复现结果 | 候选版本的通过条件 |
| --- | --- | --- |
| T-01 · P2 · 短时重连期间按键静默丢失 | 实际工作台的普通终端通过模拟 WebSocket 连接。先按 `a`，连接断开期间按 `b`，恢复后按 `c`，终端只收到 `ac`。断开期间键盘仍在终端里，短时重连提示没有出现。正常连接前后的按键均送达。 [终端发送](../../ui/src/views.jsx#L751) · [重连提示延迟](../../ui/src/terminal-reconnect.mjs#L18) | 正常且快速完成的空闲重连继续保持安静。用户恰好输入时，应能看到连接和输入结果，必要时可以重试。按键丢失、重复输入及命令投递不确定各有测试。 |
| T-02 · P2 · 重连抢走重命名框的焦点 | 打开普通终端标签的「重命名」，输入 `draftd`。连接恢复后，弹窗仍在，焦点已跳进终端，下一键 `e` 发给了终端，标签名保留在 `draftd`。同一弹窗在断线前正常接收按键。 [重连时聚焦](../../ui/src/views.jsx#L715) · [标签重命名](../../ui/src/main.jsx#L2730) | 用户在弹窗、地址栏或其他分屏输入时，落点由当前焦点决定。当前仍在终端时，恢复后可立即输入。用无副作用的单键比对两条路径。 |
| L-07 · P2 · 第二个设置窗口静默覆盖第一个的已保存选项 | 同一配置开两个窗口。A 保存 12 小时制，B 读到了新的后台设置，表单仍显示它最初载入的 24 小时制。B 只打开项目文件缓存，提交却带上旧的时间格式。实际 Go 接口复现两个保存任务均成功，磁盘最终是 24 小时制加已开启的缓存。读最新设置再保存的单窗口对照保留两项。 [设置草稿](../../ui/src/settings.jsx#L114) · [保存请求](../../ui/src/settings.jsx#L224) · [实际保存](../../internal/workbench/server.go#L955) | 两个窗口修改不同字段都能保留。修改同一字段有确定的处理规则。保持单窗口保存、配置校验、取消和既有生效时机。 |
| M-01 · P2 · 手机发送结果未确认时，联网恢复后会话仍冻结 | 模拟手机发信已收妥但丢回执，随后五次确认读取均返回 503。网络恢复并触发 `online`，模拟 60 秒内项目列表已恢复，当前会话未发起新的读取，输入仍冻结。点「再次连接」后显示原消息，全程只有一次发送。短时故障有自动恢复对照。 [手机会话轮询](../../ui/src/mobile-cli/main.jsx#L551) · [未确认发送恢复](../../ui/src/mobile-cli/main.jsx#L564) | 从短时和长时中断恢复后，允许确认原消息的实际结果并继续输入。维持同一请求编号、草稿及防止重复执行的约定。 |
| M-02 · P2 · 手机已停止任务却持续显示错误提示 | 模拟停止已执行但回执丢失。同一轮的停止请求只发一次，之后会话详情返回 200 并显示「已停止」，输入恢复。再收到两次增量读取的 204 后，错误仍在且提示没有对应的重连按钮。正常停止对照无提示。 [手机停止逻辑](../../ui/src/mobile-cli/main.jsx#L686) · [操作提示](../../ui/src/mobile-cli/main.jsx#L750) | 能读取到本次任务已停止后，清理对应的暂时错误。停止未确认时能核对任务状态，提供与提示一致的操作入口。保持正常停止与运行任务的既有行为。 |
| M-03 · P2 · 手机返回原会话时草稿附件消失 | 在已有会话输入文字，等 `return.txt` 上传完成，再点新对话并从最近列表打开原会话。文字仍在，附件条目为零，发送按钮可用。实际发送请求只有文字。直接发送的对照请求包含已上传附件的项目路径。验证点是草稿和发信请求，文件在实际项目里的存留待实机确认。 [会话草稿](../../ui/src/mobile-cli/main.jsx#L426) · [附件状态](../../ui/src/mobile-cli/composer.jsx#L15) | 切换并返回后，草稿保留附件或明确告知该附件需要重新选择。两个会话各自的草稿、文件路径和上传进度保持对应。 |
| M-04 · P2 · 手机慢速新建终端跳回旧页面并清空新草稿 | 在手机终端列表新建 Codex 终端，暂挂创建回复。用户点击新对话，在首页输入草稿。旧请求返回 200 后跳入刚建终端，点击「返回终端列表」后回到首页，草稿已空。等待创建、查看终端、返回列表的正常对照通过。 [手机新建终端](../../ui/src/mobile-cli/terminals.jsx#L51) · [手机工作区导航](../../ui/src/mobile-cli/main.jsx#L420) | 创建完成后新终端仍可从列表找到。迟到的结果遵守最近一次导航和用户正在编辑的草稿。分别验证成功、失败、切换页面和回到原列表。 |

## 更早登记的文件复现

| 编号和影响 | 复现结果 | 候选版本的通过条件 |
| --- | --- | --- |
| F-06 · P2 · 终端批量传输失败后留副本 | 向同一活跃终端依次传入 `notes.txt` 和一份触发默认元数据拒绝的合成 `clip.webm`。实际工作台收下第一件，第二件返回 422，宿主批次返回错误且无路径。取消返回成功，接收目录仍有一份 `notes.txt`。只选有效文档重试，终端传输返回一个路径，目录有两份同 SHA-256 的文档，宿主原件哈希一致。走了真实工作台处理器、宿主逐件发送和实际 Debian 接收脚本，以本地夹具代替 SSH。 [宿主发送](../../internal/workbench/host_file_upload.go#L58) · [终端取消](../../internal/workbench/file_input.go#L310) · [客机保存](../../internal/cage/desktop-files.py#L694) | 成功批次仍按顺序给原终端插入可读路径。第二件被拒绝、传输中断和光标切走各测一次。整批失败后，要么清除未交付的本批副本，要么明确返回已接收项并保证重试可续。用户源文件及以前已交付的附件继续可读，默认元数据规则照常拦截。 |
| F-07 · P2 · 手机上传已保存却报失败 | 在实际 Go 接口完整上传合成文件，模拟最后的成功回执丢失。接着取消返回 204，同 ID 再确认返回 404，同目录同名重新上传返回 409。项目里有一份内容一致的成品，临时文件已清理。用真实手机网页和模拟传输复现对应的界面结果：显示失败，列表未刷新，再选同一文件提示「已有同名文件」。正常上传对照会刷新列表。 [手机上传提交](../../internal/workbench/mobile_uploads.go#L305) · [前端上传](../../ui/src/mobile-cli/services.mjs#L71) · [文件列表](../../ui/src/mobile-cli/files.jsx#L63) | 断线恢复后能确认已保存的结果。保留上传哈希校验、临时文件清理以及同名文件默认保护。分别验证完成前中断和提交后丢回执，界面均能说明当前状态并给出正确操作。 |
| F-08 · P2 · 手机切目录时旧行仍可点击 | 在生产构建的手机网页进入 `docs`，让目录请求挂起后返回 503。面包屑已是 `docs`，列表仍显示根目录的 `root-only.txt` 且可点击。实际查看请求发给 `docs/root-only.txt`。503 后旧行依旧可点。正常进入目录时，列表正确替换，预览读取 `docs/docs-only.txt`。Chromium 使用模拟项目和受控的目录响应。 [手机文件视图](../../ui/src/mobile-cli/files.jsx#L43) | 目录或项目变化后，显示的列表和点击目标始终对应同一位置。模拟切换、延迟、503、重试、回退和两边同名文件。保持正常导航与预览，慢读时有可见状态。 |

## 累计待处理问题

P1 是发布前需要解决的问题，涉及操作实际归属、数据完成状态、联网意图或交付渠道。P2 是有复现条件的恢复和交互问题。P3 是会误导操作的文案。下表保留历史编号和原始证据。本轮候选已修复 S-02、S-44、F-02、S-48、N-01、L-07，以及前文列出的 S-43、S-46、S-50、S-54、S-57、S-58。真实目标环境仍按“已修复”条目的验收条件复跑。

| 编号 | 级别 | 用户可见结果及前轮证据 |
| --- | --- | --- |
| S-01 | P1 | 同项目空白终端在另一段新对话结束后退出，可能认领那段对话。已用本地合成历史复现。续接与删除均依赖准确归属。 [会话回填](../../internal/workbench/codex_sessions.py#L382) |
| S-02 · 已修复 | P1 | 仅剩 zstd 压缩历史时永久删除报成功，文件仍存在。现在无法确认压缩历史已删除时会保留连接并返回重试提示。 [历史删除](../../internal/workbench/codex_sessions.py#L1389) |
| S-03 | P1 | 同一旧对话续接找到原账号，`fork` 和 `exec fork` 却落到当前账号。两测试账号和锁定版 CLI 命令形态已有证据。 [历史路由](../../internal/cage/client_runtime.py#L678) · [账号绑定](../../internal/cage/codex-account.py#L938) |
| S-04 | P2 | 跨项目有 300 条更新历史时，原项目未登记的旧对话可能不在发现结果里，按 UUID 仍可回看。 [项目历史发现](../../internal/workbench/codex_sessions.py#L1104) |
| F-01 | P1 | 桌面应用收到附件路径以后，丢回执引发的迟到取消仍会删除副本。原件留在宿主。 [桌面文件接收](../../internal/cage/desktop-files.py#L158) |
| F-02 · 已修复 | P1 | 50 条长路径下载记录形成 72,341 字节的实际快照。桌面请求快照现在有独立的 1 MiB 上限，普通文件操作仍是 64 KiB。 [工作台文件桥](../../internal/workbench/file_input.go#L151) |
| F-03 | P2 | 下载保存和恢复有四个边界：超长文件重名后保存失败，同一位置第二次写入可能显示第一版，历史淘汰后私有暂存有残留，桌面失败要切到普通浏览器找重试。第二次写入的组件缺陷已复现，真实应用何时使用同一保存位置仍待核对。 [下载记录与暂存](../../internal/cage/desktop-downloads.py#L48) |
| F-04 | P2 | 旧的导出失败在每次打开工作台时都会再次弹出，期间没有新下载。 [通知](../../ui/src/browser-downloads.jsx#L25) |
| F-05 | P2 | 初次连接或重连时，客机第一笔复制可能被尚在读取的旧宿主快照覆盖。 [剪贴板合并](../../ui/src/shared-clipboard.mjs#L75) |
| F-06～F-08 | P2 | 终端批次残留、手机上传丢回执、手机旧目录误点。复现证据见更早的文件复现表格。 |
| N-01 · 已修复 | P1 | 手动刷新代理订阅现在保留已保存的暂停意图，定时刷新继续保留该意图。实际联网仍需通过既有闸门检查。 [订阅刷新](../../internal/workbench/proxy.go#L142) |
| L-01 | P1 | 桌面退出或重启等停止任务时，一次状态 503 会造成误报，或在停止回执被其他任务覆盖后持续等待。 [停止等待](../../ui/src/quit.js#L1) |
| L-02 | P1 | Windows 原生更新器和工作台「检测更新」来源不同，安装随附文档也指向上游。证据是渠道不一致，自动安装上游未证实。 [原生更新](../../desktop/windows/AppUpdater.cs#L13) · [工作台目录](../../internal/appupdate/catalog/catalog.go#L18) |
| L-03 | P2 | 迁移成功后，按提示清掉旧备份，重建同名空目录仍无法选回。已复现 A → B 后数据可读、A 复用被拒。 [存储迁移](../../internal/cage/storage.go#L365) |
| L-04 | P2 | 客机画面有焦点时，`Ctrl+,` 可能打开工作台设置。原生关闭也可能隐藏应用并留下项目选择，重新打开时再次出现。Chromium 与回环显示复现，WebView2 待验。 [前端键盘和关闭分流](../../ui/src/main.jsx#L1688) · [项目选择](../../ui/src/chatgpt-desktop.jsx#L215) |
| L-05 | P2 | 资源保存成功、随后的读取返回 503 时，界面仍要求放弃修改。重开能读到新配置，常规保存及校验通过。 [资源设置](../../ui/src/resources.jsx#L21) |
| L-06 | P3 | 普通项目创建说明和上传成功提示仍显示已退役的应用名。 [项目说明](../../ui/src/project-dialog.jsx#L288) · [上传提示](../../ui/src/browser-downloads.jsx#L132) |
| L-07 · 已修复 | P2 | 设置保存前会重新读取当前服务端设置，并只提交本窗口实际修改的字段，避免第二个窗口用旧草稿覆盖其他窗口刚保存的选项。 |
| T-01～T-02 | P2 | 短断线期间终端丢键，重连后抢走重命名框焦点。 |
| M-01～M-04 | P2 | 手机长断线后发送待确认、停止误提示、返回会话时草稿附件消失，以及迟到的新建终端打断导航并清空草稿。 |

## 已通过的正常路径和待验边界

| 环节 | 现有证据与范围 |
| --- | --- |
| 本轮的终端与浏览器 | 复跑 542 项前端测试及 ESLint，通过。双端同时查看同一终端，大小按输入侧调整，切标签、隐藏两分钟、两边重载和历史截断后全屏重绘均通过 Chromium 模拟。终端断线补读和主动探测沉默连接通过。浏览器事件流遇到 502 后随状态轮询重新接通，保留终端列表。生产构建还通过远程画面焦点交还测试，包含临时失焦、组合键及迟到的原生回执。两个终端脚本在临时副本更新了启动按钮文案。 |
| 本轮的控制器和手机接力 | 工作台终端定向组 18 项及 3 个子用例通过，两窗口设置另有真实接口复现。手机与桌面共用同一会话的接力、同编号发送去重、断线与重启恢复、占用冲突、停止和归档通过 12 项 Go 测试及 3 个子用例。执行使用实际工作台、会话助手、本地回环 SSH 和替身 CLI。手机界面的四条故障用 Chromium 和模拟接口复现。真实手机上的行为和官方 CLI 需要在目标系统再验。 |
| 上轮前端 | 542 项现有测试通过，ESLint 和生产构建通过，构建检查了 329 个资源。Chromium 跑过手机文件正常上传、目录进入及文件预览，也注入了丢回执、慢读和 503。库内 Codex 流程脚本通过，验证手机使用 Codex，以及 Firefox 设备登录和 OAuth 回到原终端。 |
| 上轮工作台与客机 | 定向组 20 项 Go 测试通过，另有 11 个子用例通过。包含终端附件、桌面文件轮询、手机文件、停机交接和两条新复现。文件元数据包 32 项及 2 个子用例通过。Debian 文件接收测试通过 7 项，另有 2 项需要隔离 D-Bus 会话而跳过。工作台测试的 SSH 夹具使用工作目录下的临时目录。 |
| 后台运行 | 应用更新的 8 项定向测试通过，覆盖手动模式、持续空闲、检查途中出现新任务和停止失败。主机防休眠的重试及释放用例通过。设备配对、保持运行及新建配对码的 3 条测试在本环境停于测试所需的 `/tmp` 缺失。后台终端脚本在临时副本对齐当前启动按钮文案后通过。模拟隐藏两分钟后释放显示流，回前台从原偏移续读，期间产生的输出不丢不重。前台终端保持连接，已结束的终端能显示最后的输出。该场景覆盖终端流，目标 Windows 的实际电源请求、客户端重连和最后一台设备移除仍待贯通。 |
| 前轮的安装与登录 | 模拟跑过 Debian 单一选项、安装中刷新、失败续装、联网检查后进入工作台、Firefox 登录回切和连续 20 次热切换。真实 Debian 上的 Firefox 模拟授权、关闸与锁定版 CLI 的回环 MCP/插件见同提交 Linux CI。 |
| 前轮的日常操作与防护 | 普通终端等待、取消、重试，正常退出后重开原项目和会话，以及项目授权、代理 DNS、地址策略等有模拟或独立组件证据。完整关闸、真实 SSH、设备配对、Windows 实机、真实账号和第三方 OAuth 仍各有验收缺口。 |

## 下一轮的覆盖和最终方案评审

| 工作路径 | 下一轮验收与保留的对照 |
| --- | --- |
| 安装、升级、恢复 | 检查有用户数据的覆盖更新、安装中断、容量或权限不足、备份迁移及卸载重装。在同一渠道核对产物版本和校验值。每个启动、停止和重启操作跟踪到本次任务的终态。 |
| 连续开发 | 用同一 Git 项目从阅读、计划、独立工作树、运行测试、查看差异做到提交和次日续作。验证账号切换、会话分叉、归档、永久删除及历史重建。记录错误会话能否被操作，保留已有的占用与授权限制。 |
| 日常研究和文件 | 同一份带已知内容的 PDF、CSV 和图片贯通导入、查证、计算、导出、重开与续作。覆盖中文和 emoji 文件名、重名、批次中断、丢回执、另存失败和跨设备换目录。文件哈希、保存位置、上传记录和恢复界面相互核对。 |
| 设备、窗口和后台 | 在目标 Windows 上看 WebView2 焦点、关闭、锁屏、系统定时休眠和重新打开。真手机做初配、掉线重连及移除，确认设备状态、任务、窗口和电源状态一致。Windows WebView2 核对短时断线输入与焦点，两窗口核对独立设置保存。 |
| 网络和授权 | 用同版本在明确离线、代理故障、租约失效、重新授权、升级与回滚场景验 DNS、旧连接处理和无直连回退。保留已有的项目挂载、撤销授权和文件传递边界。真实线上账号、第三方授权和官方云执行按各自可用入口单独留证。 |
| 性能与发布 | 用同一宿主、样本、账号类型和网络条件比较基线与候选。记录冷启动、切换后首键、首字、长会话回看和后台导出的中位数与慢尾。只在候选完整通过正常和故障路径后评估交付。 |

等审查汇总后，用同一个候选版本评估三项修改方向。先解决会话归属及删除验证。再让退出、网络意图和文件完成状态按本次操作核对。最后处理已证实的窗口焦点、目录状态、设置提示以及更新入口。每项候选改动都挂对应问题编号、失败复现和原有正常对照。哪些行为值得调整以及怎样实现，留待最终方案一起评审。

后续在这份文档更新问题编号、复现条件、覆盖版本和验证结果。新增证据能合并到已有问题时更新原条目。候选版需要记录实际生效的构建版本、通过结果及仍待实机确认的边界。

## 2026-12-20 Windows 实机反馈 · 音频组件更新失败

用户在 Windows 主机运行 `codex-sandbox-v0.1.35` 时，环境组件更新在 Debian 客机的音频配置阶段失败，日志为 `chown: invalid user: ‘cage:cage-audio’`。源码确认 `internal/cage/guest-audio.sh` 在创建 `cage` 用户前就使用该用户执行音频 FIFO 所有权设置，旧环境缺少该用户时必然退出，工作台因此停在“环境组件需要更新”闸门，浏览器与 ChatGPT / Codex 桌面入口无法完成正常初始化。

修复提交 `ebec741` 在音频组配置前创建缺失的 `cage` 会话用户，`guest_audio_test.go` 固定创建顺序；提交 `a32bf76` 更新客机内容哈希。集成与网络闸门、Debian 13 Firefox、桌面回调、升级恢复、Windows 2025 安装/重装/卸载与 WHPX 检查均通过。Windows x64 产物已发布为 `codex-sandbox-v0.1.35-audio-fix`，校验值记录在该发布的 `SHA256SUMS`。这项修复解除环境更新失败后，才可以观察桌面工作区的浏览器与 ChatGPT / Codex 保持挂载的切换体验。真实用户 Windows 上的安装仍需用该发布包复现一次。

## 2026-12-22 Windows 工作台体验修复

原提交 `a442913` 增加了工作区切换入口，原 `DesktopWorkspace` 仍只显示一个画面。Debian 13 的状态接口默认省略 `guest_system`，旧工作台的入口判定依赖该字段。Windows 原生文字桥还会清掉未通过完整组合事件写入的文字。

| 操作 | 本次变更 |
| --- | --- |
| 进入工作台并同时使用两个应用 | 识别默认 Debian 客机，从工作台直接进入并排。ChatGPT / Codex 和独立 Firefox 各自保有画面和工具栏，拖动分隔线调整宽度，窄窗改为上下排列。键盘与组合文字送入获得焦点的画面。需要更新时，首页直接进入环境更新。 |
| 阅读独立 Firefox | 按 Firefox 注册表中 ESR 关联、显式默认项及可用项选择原有配置。启动窗口填满自己的显示区域，分栏后允许画面按可用空间重新布局。 |
| 使用 Windows 输入法 | 文字系统直接提交时，按当前输入目标接收。离开输入目标时释放按键、清理组合与待处理输入。听写文字沿文字通路发送。 |
| 处理资料 | ChatGPT 工具栏可直接另存下载。浏览器文件重试绑定原上传控件，已完成的目录选择及时释放请求名额，普通 GitHub 源码链接按普通链接打开。 |
| 在工作台打开项目 | 返回工作台时收起桌面画面，继续浏览所选项目，避免新项目入口仍使用保留的旧编辑器目录。 |
| 更新已有客机 | 按客机实际配置创建和初始化音频用户。麦克风管道沿用音频目录的所有者和组，支持保留的自定义客机用户。此项与 Firefox、文件助手更新使用新的环境组件修订号。 |

浏览器与回环画面协议、Windows 原生输入单元测试和 Debian 客机脚本各有对应覆盖。第三方豆包输入法的实际行为需在安装该输入法的 Windows 设备上核对。

## 2026-12-22 v0.1.36 分屏尺寸与连续操作

用户实机截图揭示了上一版验收缺少的窗口尺寸覆盖。ChatGPT 登录窗口的固定最小尺寸会超出客机屏幕，留下黑边及偏移的内容。分隔线拖动期间，旧帧又被整体缩小。独立回归在 1440×900、DPR 1.5 下复现了画布从 584×828 缩至约 456×647，底部留下约 181 CSS 像素空白。

本版让实际应用窗口和画面尺寸共同跟随窗格。拖动期间维持已确认的显示比例，按有界频率向客机提交最新尺寸，新帧按该尺寸重排。Firefox 使用自己的 1 倍帧缓冲比例。ChatGPT 的窗口适配随其私有显示连接运行，核对应用进程归属，处理登录窗口和最大化主窗口，排除提示框、文件对话框及其他进程窗口。已有运行中的客机可在新显示连接建立时取得此修复。

连续操作也有配套调整。左右及上下排列分别保存比例，分隔线支持取消拖动并处理窗口失焦，拖动结束恢复原输入应用。侧栏展开保留应用焦点，客机接收自身的设置快捷键。较窄窗口使用预期的侧栏宽度，底栏地址按空间收起，停止及重启入口保持可达。下载历史里的旧失败仍在下载列表显示，新发生的失败继续提示。

新增回归核对真实 noVNC 帧的拖动比例、迟到响应、两路画面点击坐标、按键释放及焦点恢复。Linux 窗口回归使用 TigerVNC 与 Openbox 和产品的窗口规则，覆盖固定登录窗口、窗口替换、后续 DPI 提示变化、对话框排除及显示连接退出后的清理。测试入口随既有 Windows 发布流程执行。

发布检查还复现了提示条遮挡画面的问题。在 DPR 1.5 的工作台里，提示条覆盖了拖动后的画面边缘点击位置，导致客机收不到点击事件。普通提示区域现允许指针穿透，提示中的按钮与链接继续接收点击。新增回归在提示条仍显示时验证下方客机点击，并验证提示按钮可以操作。

# 首批补充运行记录

## 图形项目选择与目录交付复跑

基线 `5ff8592549803cf50df03948881303fd18e39d73`。浏览器使用当前生产前端、Linux Chromium 158.0.8127.0、Windows 本机客户端和 Debian 状态夹具。已保存的工作台路径为 `C:/Audit/Alpha`，左侧可选 Beta，Beta 另绑定 `D:/Audit/Reference`。模拟客机返回应用发起的同一个文件夹请求，记录工作台页面和实际 HTTP 请求。

| 对照 | 观察结果 |
| --- | --- |
| 选择项目的正常路径 | 左侧选 Beta，打开图形面板时没有打开工作台项目或 CLI 会话的请求，也没有目录交付。应用文件夹请求出现后弹窗预选 Alpha；确认默认项提交 Alpha，手动选 Beta 并确认提交 Beta，二者都是 `activate:false`。该弹窗独立可选路径为 Alpha 和 Beta，Reference 仅出现在绑定目录说明中。 |
| S-57 · 同一请求的一次读取故障 | 在 Beta 已勾选时令下一轮读取返回 503。DOM 中的对话框消失；下一次读取同一请求成功，对话框重开并选中 Alpha。点击确认实际发送 Alpha。正常对照发送 Beta。 |
| S-58 · 多一个工作台弹窗 | 先把应用弹窗选到 Beta，再按 `Ctrl+O`，得到两个可见对话框和两个 `id="open-project"`。工作台弹窗中勾着 Alpha，点击其「打开项目」实际发送 Beta、`activate:false`，并向应用的原目录请求交付 Beta。单开工作台弹窗的对照发送 Alpha、`activate:true`，没有目录交付。 |
| 客机 Broker 正常对照（6.3 Astra） | 使用 `internal/cage/desktop-files.py:Broker.choose_directory/finish` 和真实合成目录，仅将 `deliver` 回调替换为记录器。先登记两个请求，再逆序交付「广州 #+%」和「上海」。两次 `ok:true` 的 ID 与目录分别一致，待处理数量 2→1→0；重复提交同 ID 各得到「上传窗口已关闭」，没有产生新交付。应用的实际项目与对话未在此对照中运行。 |

```sh
npm --prefix ui run build
node docs/review/audit/cases/windows-graphic-projects.mjs
node docs/review/audit/cases/windows-graphic-projects.mjs --verify
```

脚本默认模式 5 组观察退出 0。`--verify` 基线退出 1，报告已选项目被重置和工作台按钮提交了应用选择器。前端现有 542 项通过。Go 的项目复用、工作台激活及文件请求快照三个既有定向测试通过。Python 文件组件测试通过 7 项、跳过 2 项；隔离 D-Bus 会话受本地套接字能力限制。图形应用实际接收目录后是否切换已有项目或对话，当前证据未覆盖。

## Windows 项目目录和会话导航复跑

基线 `2e70eb43a570653f482a098962945db840295b04`。使用同一生产构建、Linux Chromium 158.0.8127.0 和 Windows 本机客户端／Debian 状态夹具。观察活动标签、筛选、创建终端的请求体及恢复请求。运行期间使用的项目和历史均为合成数据。

| 组别 | 操作与结果 |
| --- | --- |
| S-54 · 项目到终端 | Astra 使用上海和广州两个独立目录，确认先选广州与直接打开广州编辑器的结果不同。主审用 Alpha、Beta 复跑。Alpha 编辑器创建普通终端请求为 Alpha，直接开 Beta 编辑器时普通终端及 Codex 会话请求都为 Alpha，先选 Beta 后开 Beta 编辑器的普通终端请求为 Beta。菜单在四组均没有项目字段。路径请求与夹具响应一致。 |
| S-55 · 当前会话可见性 | 已打开两个终端，项目共七条会话。在实际侧栏通过 `Alt+ArrowDown` 把当前会话移到第七条。收起后选中行隐藏；重载恢复同一终端但选中行仍隐藏。展开后原行显示为选中。切换到前五条的活动会话后重载，内容与选中行均正确。新建和打开会话的 POST 合计为 0。 |
| S-56 · 取消归档 | 当前筛选 Alpha。只剩一条时恢复它，筛选变「所有项目」，显示一条 Beta。另有 Alpha 项的对照仍显示 Alpha，Beta 隐藏。两组各 1 条恢复请求，只命中原 Alpha 会话。 |

```sh
npm --prefix ui run build
node docs/review/audit/cases/windows-project-and-session.mjs
node docs/review/audit/cases/windows-project-and-session.mjs --verify
```

默认模式记录七组结果。`--verify` 的四个失败断言分别对应 Beta 编辑器发往 Alpha 的普通终端与 Codex 请求、活动会话在侧栏隐藏、项目筛选自动扩大。应用既有前端测试 542 项通过，其中定向的会话顺序、列表和恢复组 24 项通过。Windows WebView2、真实终端工作目录、宿客编辑器和隔日恢复尚无实机观测。

## Windows 文件身份和会话位置复跑

基线 `9ce96eddd92901e7e5d1d0a0aa692724e2f1f3fc`。Linux x86-64、Node 24.24.0、Go 1.26.10、Chromium 158.0.8127.0。工作台页面取生产构建，Windows 客户端及 Debian 运行状态由仓库夹具提供。下载复验由实际 Go 处理器、认证的回环控制器与隔离目录完成。

| 复核 | 本轮观测与对照 |
| --- | --- |
| S-44 · 下载字节 | 使用临时 Go overlay 仅扩充 `TestNativeSaveUsesAuthenticatedControllerAndPersistsChosenPath`。A 原件与未覆盖前重复导出均为相同的 1,048,576 字节。将 B 另存覆盖 A 最后记录的位置后，从 A 再另存返回成功，成品为 B 的 3 字节 `FEB`。单独读回 A 首次文件仍为原字节。探针退出 0 表示重现已有故障。Windows 原生另存对话框由安装版另验。 |
| S-52 · 目标终端 | 四个独立页面实测。直接重开，或从 Firefox 手动切回 B 后再重开，均显示原 B。打开侧栏「独立 Firefox」或「ChatGPT / Codex」后重开，最后终端记忆消失并停在首页。手动选择 B 恢复同一活终端，四组的终端新建、会话新建和会话重开请求数均为 0。控制器、系统窗口与真实客机无运行。 |
| S-53 · 同名编辑器标签 | 6.3 Astra 直接运行生产标题函数和筛选表达式，主审再用 Chromium 点击实际页面的两个编辑器入口。两个项目按钮分别显示「上海」和「广州」。打开 `C:/沪/报价` 和 `D:/穗/报价` 后，标签均为「文件 · 报价」。搜索「上海」「广州」「沪」各 0 项，「报价」2 项。选择第一项只激活对应的合成编辑器 ID，两个目录的请求归属正确。 |

浏览器回归脚本以现有工作台夹具启动，使用构建后的页面。默认运行记录基线，`--verify` 要求从应用切换回来能找回原终端，并要求同名目录可区分且能按项目名检索。设置 `CAGE_TEST_BROWSER_PATH` 可指定现有 Chromium，`CAGE_PLAYWRIGHT_MODULE` 可指定现有 Playwright。

```sh
npm --prefix ui ci
npm --prefix ui run build
node docs/review/audit/cases/windows-work-continuity.mjs
node docs/review/audit/cases/windows-work-continuity.mjs --verify
```

浏览器脚本默认模式退出 0，记录五个场景。`--verify` 退出 1，列出两个切换后的恢复失败、一个标签重名及两项按项目名检索失败。两条会话恢复的正常对照均成功。

本轮前端 542 项、Python 会话助手 41 项和四个原有 Go 下载用例全部通过。前端 Lint、生产构建通过，校验 329 项构建资源。Go 工作台测试跨编译输出 Windows x86-64 PE32+ 文件。能力探测的两个角色均退出 2，当前 Linux 不具备 Windows 宿主，实际产品客机也未接入。真实 Google 登录、Windows 原生保存、SSHFS 共享、休眠和隔天续接保持 `UNVERIFIED`。

## Windows 使用路径本轮复跑（2026-12-15）

基线 `cd50d255dc1e52b0bc80122dcfa0fc83ab2e52d6`。本节独立于下方历史记录。实际使用 Go 1.26.10、Node 24.24.0、生产前端构建和 Linux Chromium。6.3 Astra 核对文件交付、宿主编辑器与下载面板，主审复跑组件及首页。

- S-41 · 从 `ui/src/browser-downloads.jsx:25–77` 取生产 Hook，保留五个持久 Hook ref 和实际保存队列，替身返回可用的原生桥与导出次数。相同合成文件三个正常状态序列给出 **0、1、1 次**另存调用，依次为普通浏览器首次看到完成、先看到下载再完成、桌面文件首次看到完成。Windows 文件选择框未调用。
- S-42 · 用原 `DownloadManager.forget/snapshot` 和合成文件、成功的清单写入回执。客机清除前后快照 **1 → 0**。把宿主已保存记录送进 `browser-downloads.jsx:290–305` 原合并逻辑，清除后仍是 **1** 条本机路径；空宿主列表对照为 **0**；成品内容一致。宿主 OS 原生会话未运行。
- S-43 · 实际 Chromium 加载生产构建，复用仓库 `ui/scripts/workbench-fixture.mjs`，声明本地 Windows 客户端与 Debian 13 环境。挂起首次 `GET /api/cli/sessions` 时首页显示「还没有会话」。回复 503 后侧栏显示「会话列表暂未更新」，首页继续判空。点击侧栏「重新读取会话」，原会话「整理登录流程」重新出现在首页。记录的是真实 DOM，历史接口与 Windows 平台来自夹具。
- S-24 · 同一生产页面先暂挂会话 A 的打开响应，再在侧栏选中已打开的 B。B 的 `aria-selected` 为真时放行 A，A 成为活动标签。这里记录选中状态，未发真实终端按键。
- `npm --prefix ui test` 全部 **542** 通过，0 跳过。Lint 与生产构建退出 0，构建验证 329 项资源。会话、终端和手机恢复定向组 90/90，属于前述全集的子集。`python3 internal/workbench/codex_sessions_test.py` 41/41，使用生产助手和替身 CLI。
- `python3 -B internal/cage/desktop-files.test.py` 7 通过、2 跳过，`python3 -B internal/cage/desktop-downloads.test.py` 5 通过、1 跳过。未到真实 D-Bus 的三个条件分支不计通过。
- Go 工作台原测试的 Windows 项目重连、文件桥、缓存选择和受授权编辑器组 11 顶层通过，1 个实际桌面揭示用例跳过。用原夹具环境变量指定工作区临时路径。原生下载 3 个 Windows 子项通过。首次混跑多平台子项整条命令退出 1，后按 Windows 过滤复跑，不能将首轮记为通过。
- `GOOS=windows GOARCH=amd64 CGO_ENABLED=0 go test -c ./internal/workbench` 退出 0，得到 x86-64 PE32+ 测试二进制。Windows 分支完成编译。
- 两次 `target_lab.py` 能力预检均退出 2，目标验收保持 `UNVERIFIED`。宿主角色实际运行在 Linux。Debian 13 侧的 Unix socket 和网卡枚举返回 `EPERM`，回环 TCP 与临时文件读回成功。真登录、安装、系统休眠、原生文件处理和真实宿客挂载仍缺直接观测。

## 文件交付与终端恢复复跑

产品起点 `53feb04`，审查用合成文件、原 Go 处理器和生产前端。以下复跑覆盖文件字节、处理状态和真实界面。

- S-44、S-45 · 两次运行临时 overlay 的 `TestNativeSaveUsesAuthenticatedControllerAndPersistsChosenPath`，均退出 0。沿用原认证回环控制器，临时扩充文件场景。A 未被覆盖时另存内容与原件一致；移动 A 的副本后再次另存报「下载源文件已不可用」。覆盖同名位置后，从 A 再导出得到 B 的三个字节，原 A 仍有 1,048,576 字节。生产 `rememberDownload` 的文件锁被占用时，另存报锁忙，目标从 `OLD` 变为 `FEB`，历史仍指向之前的位置。Go 1.26.10，临时测试目录重定向到工作区，产品实现未替换。
- S-46 · Chromium 158 运行实际工作台构建，登录和平台数据由本地 Windows 工作台夹具提供。正常对照受理一次恢复即选中原会话并保留记忆。只令首次恢复后 `GET /api/terminals` 返回 503，后续同 ID 已恢复终端出现但仍在首页，最近终端记忆被清空。人工点原终端后可继续，恢复请求次数仍为 1。初次夹具响应缺少 `text/plain`，预期提示的断言超时；补成生产错误响应格式后上述对照通过。
- 旧终端补证 · 临时 `TestAuditRestoringAnEndedTerminal` 使用生产终端管理器、真实 Linux PTY、生产恢复函数及认证回环 SSH 的合成 CLI。活终端对照正常复用。实际 `closeAll` 后，生产终端列表报告 `closed:true`，恢复返回 nil 且没有核对客机历史。移除已结束条目后，在同一账号、原线程与终端 ID 上恢复成功。首次夹具因 SSH 路径不在工作区白名单，正向对照失败；只增加本次合成测试目录后，重新运行 Go 定向组 **4 顶层通过**，另三个测试覆盖传输中断不覆盖、历史保留选择的位置、停止环境后已完成资料仍可用。
- S-47 · 两次独立 Chromium 复验。Astra 运行原工作台文件选择与取消函数并使用生产上传管理器，主审独立运行生产 `UploadManager.opened/receive/finish/cancel` 与实际 Chromium CDP。文件控件收到一次 change 且列出「合成.csv」后暂停回执。正常读回 `12,8,10`；取消后同一个 File 对象延迟读取为 `NotFoundError`，管理器返回「上传已取消」。合成 CSV 留在回环环境。文件选择、下载清理与批量文件传递定向测试 17/17。
- 仓库会话烟雾脚本使用真实生产页面、Chromium 与 Windows 嵌入端上下文，明暗共 **21 个检查通过**，包含会话打开、停止、归档、恢复，以及旧服务策略的正常对照。服务仍为夹具。登录与运行恢复 Go 混合组 9 个顶层通过、1 个在创建固定 `/tmp` 的代理夹具时失败，整条命令退出 1。
- 原前端终端焦点、重连、会话列表和会话类型定向测试 **33/33**。本轮未在原生对话框、Windows ConPTY 或实际官方应用执行上述复现。
- 上一提交 `53feb04` 的 Actions `49696682466` 已核对，Linux 集成和网络组件作业成功，Windows 作业跳过。当前分支已有可用的 Windows 安装程序验收工作流，范围为安装、升级、卸载和工作台烟雾测试。其 Windows 脚本不启动虚拟机。

- 独立 Firefox 授权逻辑及远程输入原测试 62/62。本次 [同提交工作流](https://github.com/SOMEBODYJUN/co-work-anl/actions/runs/49698484632) 的 Linux 作业也成功，覆盖 Debian 13 独立 Firefox、本地测试身份服务回调、原 CLI 对本地模型夹具的新建及续接。
- Windows x64 作业 `153093463047` 成功，验收基线为 `3d7c936971117d22cc150e80bad142f70e826899`。在 Windows 运行器执行原生外壳、更新通道、安装事务与回滚用例，并从本次检出构建安装程序。隔离测试用户完成安装、工作台启动、覆盖安装、卸载，核对快捷方式和合成资料保留。未签名预览版归档 [codex-sandbox-windows-x64-75](https://github.com/SOMEBODYJUN/co-work-anl/actions/runs/49698484632/artifacts/16954809128) 已上传，归档 SHA-256 为 `19086e8c05d16be3602e39a6824203daadb2208b9b37c92c09bd5a64410097aa`。这是归档校验值，安装器自身校验见归档内的 `SHA256SUMS`。测试脚本不启动实际客机，整条真实工作日的宿客验收仍为 `UNVERIFIED`。

## Windows 共享项目、续作与下载回执复跑

基线 `f54ce1f5a7bcd379038e915e5438f71d1ab8304f`。Linux x86_64、Debian 13、Node 24.24.0、Go 1.26.10（按官方发布清单核对下载哈希）、Git 2.56.1、Chromium 158.0.8127.0。浏览器载入实际生产构建，用 Windows 客户端状态和合成 Debian API 回应。Go 验证使用实际工作台处理器和隔离目录。没有运行 Windows 系统调用或产品 VM。

| 复核 | 操作、结果和正常对照 |
| --- | --- |
| S-48 · Git 暂存 | 编译生产 `projectGitScript`，将 Git 系统配置与它写入的 include 路径指向临时目录，用测试夹具替代 `sudo`。三个配置组为共享目录 `minimal`、不匹配的目录、同共享目录显式 `default`。每组五种操作各做三次。暂存原 `theme=rose\n` 后，以保留早于索引的修改时间的等长 `theme=blue\n` 普通覆盖、原子替换或原地写后恢复旧时间。每种在 `minimal` 下 3/3 暂存旧内容，匹配对照全为新版。普通覆盖使用同秒不同亚秒的源时间。改为新修改时间或改变长度的对照 18/18 正确。同步读取工作区、`git diff --name-only`、`git show :sample.txt` 和 `git write-tree`，得到总计 9 次旧暂存、36 次正确。另用原子替换等待 21 秒再 `git add`，仍只在 `minimal` 下取得旧版。另一次裸 Git 对照表明，当原地复制保留原 mtime、两次 ctime 同秒时，默认设置也可能漏判；同秒普通编辑和默认配置下原子替换的对照取得新版。 |
| S-48 · SFTP 时间 | 通过两条内存管道直接对接生产 `reversesshfs.ServeConfined` 与随包 SFTP 客户端。宿主时间 `1700000000.10`、`1700000000.75` 的两个等长版本，SFTP `Stat` 和 `Lstat` 均返回 `1700000000.00`，实际读取成功由 `theme=rose` 变为 `theme=blue`。下一秒的对照 `1700000001.12` 返回 `1700000001.00`。本实验没有完整 SSHFS 挂载。 |
| S-49 · 打开 A 失败前后的 B | 点选 B，实际 `localStorage` 中含 B 的终端和线程 ID。直接重载回到 B。故障条件仅给 `POST /api/cli/sessions/{A}/open` 返回 `503 text/plain`。B 仍选中、原终端仍在，保存键已被删除。重载停在首页，手点 B 又保存原 ID。另一个正常条件打开 A，成功后重载回到 A。共三个独立浏览器夹具。 |
| S-50 · 两次下载位置查询 | 面板原先展示 `C:\Users\Audit\Downloads\audit-report.csv`。保留再次开面板时第一条 `GET /api/browser/files/saved` 的旧响应，使用另存桥回执提供 `C:\Users\Audit\Documents\audit-report.csv`，后续查询先回新路径，放回原响应后实际 DOM 由新路径回退旧路径，重开面板才重新显示新路径。对照组让响应自然依序完成，面板显示新路径。桥与返回路径合成，浏览器 DOM 和事件逻辑使用生产构建。 |
| S-51 · 缓存状态与刷新 | Go 临时 overlay 用生产 `Server.apply` 保存 `ProjectFileCache=false`，用 `ensureProjectShare` 检查原共享的存活替身继续被复用。原挂载选项对应 `entry_timeout=20,attr_timeout=20,negative_timeout=20`，之后新挂载计算的选项没有这些设置。生产页面先成功点击刷新一次，打开设置关闭缓存并保存，检查 `刷新项目文件` 数量由 1 到 0，启动、停止或重启请求均为 0。关闭前正常控件与保存后控件在同一页面观察。 |

- `npm --prefix ui test` 542 项通过，`npm --prefix ui run lint` 和 `npm --prefix ui run build` 通过，校验 329 个构建资源。`codex-sessions-smoke.mjs` 在生产页面的明暗方案共 20 项通过。`browser-download-panel-smoke.mjs` 含 Windows 上下文的下载路径、布局、定位和重试对照，退出 0。组件浏览器仍在 Linux 上运行。
- `python3 -I internal/workbench/codex_sessions_test.py` 41 项，浏览器下载、上传和数据清理的四个原 Node 测试文件合计 39 项，均退出 0。
- Go 项目 Git、缓存和刷新组的五个既有测试、两个临时对照测试均通过。Windows 客机中继夹具的确认回执、内容传输与重试三项单独复跑全过。含 Codex SSH 和 macOS 夹具的首次混合组退出 1。初始 `TestMain` 写死 `/tmp`，用 `CAGE_TEST_SSH_SHIM` 与 `CAGE_TEST_SSH_CONTROL` 重定向后，测试 SSH shim 仍拒绝该工作区临时路径。临时 overlay 只给测试 shim 增加专用临时目录后，重新选测的 12 项里 11 项通过，包括 Codex 已有会话打开、两项归档、Windows 项目重连、下载与另存认证。`TestCodexNewSessionUsesAllocatedAccountAndBindsItsThread` 的兼容夹具仍在 Magpie 路由检查得到 409，该组退出 1。首轮 macOS 登录状态不可读，Windows 重试项在独立组转绿。没有完整混合组通过记录。
- 能力探测中回环 TCP 可用，`socket(AF_UNIX)` 和 `socket(AF_NETLINK)` 返回 `EPERM`。没有 `/dev/kvm`、`/dev/net/tun` 和系统 D-Bus 套接字。未执行真实 Windows ConPTY、WebView2、Windows 原生另存为、SSHFS 挂载、休眠或 Google 登录。目标 Windows 连续使用仍待验证。

## 接续补查 · 文件重开与平台恢复

- S-39 用 Node 24.24.0 执行 `ui/src/browser-downloads.jsx:useDesktopFiles:82–195` 原函数。React Hook、定时器和两个接口为替身。正常对照的两次轮询一共调用宿主一次并领取请求。注入一次领取前临时失败后，同一 ID 在第二次轮询仍待领取，宿主调用次数仍为 1，未打开文件。使用的均是合成事件，没有运行官方应用或宿主 shell。
- S-40 用 Go 1.26.10 运行原 `readJSON` 和 `macOSInstallRecovery` 缺记录分支，配置为隔离的 `httptest.ResponseRecorder`。格式未完成的 JSON 响应为 400，正文有「请求格式无效」和「请先确认原安装记录」两行。合法的 `resume` 在缺恢复记录时返回 409，正文仅含后一句。干扰仅限请求正文，未接真实 macOS 虚拟机。
- 用工作区可写目录设 `TMPDIR` 和 `XDG_RUNTIME_DIR` 后运行 `dbus-run-session -- /usr/bin/python3 -B internal/cage/desktop-files.test.py`，D-Bus 在打开 Unix socket 时返回 `Operation not permitted`，命令退出 127，未进入 D-Bus 测试。直接跑原套件获得桌面文件 7 通过／2 跳过、桌面下载 5 通过／1 跳过。原生 D-Bus 文件描述符和宿主应用打开尚未实测。
- 使用仓库的 `target_lab.py` 分别检查 Windows 宿主角色和 Debian 客机角色，两次退出 2，均为 `BLOCKED`。环境为 Linux，Debian 13 版本识别、回环 TCP 和临时文件读回通过。`if_nameindex` 与 Unix socket 返回 `EPERM`，`nft`、`tcpdump` 缺失，也没有可操作的 Windows 宿主和实际产品客机。此结果用于标注实机边界。
- 对同提交的构建副本跑 `npm --prefix ui test`、`npm --prefix ui run lint`、`npm --prefix ui run build`，均退出 0，前端 542 项通过，构建核对 329 个资源。对 `internal/cage/chatgpt-desktop-install.sh` 跑 `bash -n` 成功，只验证语法，未安装或更新实际软件。
- `go test -count=1 -v -timeout=80s ./internal/cage -run '^Test(ChatGPTDesktopPackageMaintenance|FirefoxAndChatGPTShareGuestPackageLock)$'` 退出 0。两个顶层测试和 35 个子项通过。原仓库夹具覆盖依赖预下载失败、停止服务失败、损坏后的续装、安装及更新顺序和并发的包维护入口。APT、服务状态与软件包为隔离夹具，部分索引读走本机 apt，未操作实际客机软件。
- `GOOS=windows GOARCH=amd64 CGO_ENABLED=0 go test -c ./internal/workbench` 成功输出 PE32+ x86-64 测试二进制。此处只验证对应平台分支可以编译，`CreatePseudoConsole`、`ClosePseudoConsole`、WebView2 和 NSIS 尚未运行。
- 首次 Go 定向组中，租户 8 个顶层用例通过，容器 2 个顶层用例通过。工作台 `TestMain` 在 `ssh_shim_test.go:98` 试图创建固定 `/tmp` 路径，报目录不存在，整条命令退出 1。租户用例使用原生产控制器及替身后端核对挂起、唤醒、活动判断和慢停止。容器用例检验挂载策略与资源更新作用域，未调用实际 Docker 或 Podman 守护进程。
- 以工作区目录和原夹具支持的 `CAGE_TEST_SSH_SHIM`、`CAGE_TEST_SSH_CONTROL` 变量单独复跑工作台定向组，9 个顶层测试及 4 个子项通过，退出 0。包含合成挂载、Windows 项目重连、文件下载和回执、macOS 安装恢复路线及 S-40 的生产路由复核。生产路由响应与隔离探针一致。临时测试只在构建副本中，另存和原生 shell 仍需实际桌面环境验证。

## 2026-12-15 本机结果

本节是当前检出 `cd50d255` 的观测。下方 2026-12-14 记录来自历史工作区，其夹具与运行结果不能直接归为本轮。

### 包二后半段

| 本机检查 | 结果 |
| --- | --- |
| `TMPDIR=<工作区临时目录> PYTHONDONTWRITEBYTECODE=1 python3 internal/workbench/codex_sessions_test.py` | 41/41 通过，12.030 秒。仓库原 helper，CLI 替身。子集另按两端同会话准入、重启重建、请求去重及 PID 写入失败后仍可停止核对，5/5 属于同一套测试，不重复计数。 |
| `cd ui/src && node --test session-*.test.mjs terminal-reconnect.test.mjs mobile-session-recovery.test.mjs` | 54/54，通过，0 跳过。 |
| S-24 受控时序 | 读取 `ui/src/main.jsx` 的 203–209、566–590、1026–1115 行函数体。令 `/open` promise 等待时执行 `select(terminal:B)`，再从 `/terminals` 返回与会话 A 绑定的终端。实际 `setActive` 先 B 后 A。Node 24.24.0，状态写入为替身，没有运行 DOM 或 PTY。 |
| `codex_history_request` 分类 | 导入原 Python 模块，用合成 UUID 测 `resume`／`exec resume` 两条返回 UUID，`fork`／`exec fork` 返回 `None`。未接真实账号。 |
| 预启动中断对照 | 用合成记录模拟持久化完成、启动前中断。原请求 ID 重试返回 `ok=True` 且没有第二次启动。`view` 立即与模拟 300 秒后均报告 `interrupted`，允许再次发送。回执属接受和去重，未观察到完成误报。 |

### 包三

- `node --test ui/src/{file-transfer,terminal-*,mobile-tasks,local-terminal-state}.test.mjs` 66 通过，0 跳过。项目目录内的 Python `cli_channel_test.ChannelTests` 两个 `test_account_switch_*` 通过，含项目子目录与目录外进程。该测试未创建真实 Git worktree。
- 独立 Git 2.56.1 + Python 3.12.16 合成项目 A/B。A 的新 worktree 先令 `add(2,1)` 断言预期失败（退出 1），修正后通过。临时提交后移除并重建 worktree，确认同一提交与测试结果。A/B 的主树干净、同名原件一致。测试对象是系统工具，未经过宿客挂载及工作台。
- S-25 用 Node `Promise.withResolvers` 控制 GET 原快照，使用对话框原回调和替身 `useEffect`/状态 setter/原生响应。GET 先到时 `shares=[A]` 与 `selectedShare` 一致。GET 最后到时 `path=/A` 仍在且 `shares=[]`，选中共享丢失。两条正常授权条件一致。
- S-26 用 Node 24.24.0 在 127.0.0.1 随机端口启动 HTTP 服务器，回环实连，执行原 `normalizeURL`。无协议小写和显式协议大写通过，无协议大小写变体报 TLS 协议错误。没有打开互联网端点。

### 包四

- `node --test --test-name-pattern='^a reconnect|^a late CLI|^only a user|^in-flight|^desktop focus|^reopening|^login redirects' cage/browser-login.test.mjs` 从 `internal/` 执行，7/7 通过。受控 CDP / 焦点夹具，无真实 OAuth。
- 当前 x86_64 Linux 探测，127.0.0.1 TCP 本地监听及 `pty.openpty()` 成功。`AF_UNIX`、`AF_NETLINK` 返回 1（`EPERM`），缺 `/tmp`、`/dev/kvm`、`/dev/net/tun` 及系统 D-Bus socket。系统 PATH 上 `/usr/bin/go` 是围棋程序。已下载官方 Go 1.26.10 并比对官方 SHA-256 `ccfe7ae822d2c2f41f4fe7c956199967a4dac22d0ee0d2b2bfdb440aab3b20c5`，实际 `go version` 为 `go1.26.10 linux/amd64`。定向 Go 结果单独追加。

### 包五

- `python3 -B codex-account.test.py` 定向执行 `test_run_shares_local_customizations_but_not_login_or_routing`、`test_plugin_and_mcp_management_use_the_terminal_profile`、`test_resume_routes_rollouts_to_original_profile`，3/3。使用 `FAKE_CODEX`，不证明真实工具执行。
- S-27 使用纯临时文件及一次 `Path.symlink_to` 抛 `OSError`，正常对照保有有效链接，失败保有公共源而账号路径消失。S-28 的正常链接在删除合成源后再执行资源函数，确认断链和空告警。没有使用实际账号或正式路径。
- `cli_channel_test.py` 选 `test_launch_selects_the_configured_session_channel`、`test_launch_resumes_a_frozen_history_by_a_jsonl_path`、`test_launch_adds_bound_directories_as_literal_arguments`。在项目路径内 2/3 失败，两个断言要求路径字符串不含 `cage`，见 `cli_channel_test.py:327,340`。从工作区空的短路径重试 3/3；产品与断言均未改。
- `python3 -B desktop-files.test.py` 9 项，7 通过、2 跳过。`python3 -B desktop-downloads.test.py` 6 项，5 通过、1 跳过。均退出 0， D-Bus 等跳过分支未计入通过。

### 包六

- 定向 Node 组覆盖 devices-state、idle-poll、shared-clipboard、terminal-focus、terminal-reconnect、terminal-clipboard、display-session、remote-input、diagnostics、mobile-session-recovery、quit，共 140/140。外加 `idle-lifecycle.test.mjs` 初次因 Vite 未安装加载失败。依赖补齐后定向 22/22，后被全集覆盖。
- 用 Go 1.26.10 执行 `go test -v -count=1 ./internal/diagnostics`，19/19，含实际多进程写日志、跨日轮转、进程退出码。没有实际客机。
- `go test -overlay=<仅嵌入资源占位与测试 shim 临时目录> -v -count=1 ./internal/workbench -run <VNC、可见性与诊断的 11 个定向用例>` 11/11，10.132 秒。`TestVNCHiddenStreamStaysOpenUntilTheGraceEnds`、`TestVNCReturningViewerShowsTheGuestAgainAndKeepsTheStream` 边界为真实回环 TCP 替身客端和 HTTP/WebSocket。`TestDiagnosticExportsIncludeSeparateDesktopLog` 使用实际两套日志和 ZIP 读回。overlay 不修改产品状态逻辑。
- S-29 用原 `useDownloadNotifications` 和 `saveDownload` 两段函数体复演 1000 个合成下载，本地变量尺寸与回调计数见审查记录。用于判定资源留存的上界断言失败，正常去重对照通过。

### 包七

- `node --test internal/cage/browser-data-storage.test.mjs scripts/{release-version,cleanup-apps,bundle-qemu-sources,fetch-build-artifact}.test.mjs` 在可写 TMPDIR，24 通过、4 个 macOS 条件用例跳过。独立 Python `editor-migrate.test.py` 1/1，`agent-upgrade.test.py` 4/4。浏览器 LevelDB 读取器合成两条元数据记录，完整返回 2，裁去末字节只读取前 1，复原返回 2，完整但 limit=1 按预期报超限。此为降级读取，未证明真实数据损失。
- Go `./internal/host ./internal/cage ./internal/vm ./internal/cli` 包用例定向 9 顶层通过、2 跳过。`TestMoveOld` 缺 guest agent，`TestDiskSpaceBeforeVMDirectoryExists` 缺第二卷。`TestStorageRuntimeUsesVerifiedCopyAndRetainsOriginal`、`TestStorageRuntimeFailureRetainsBothCopiesUntilRecovery` 与 `TestStorageRuntimeCrashRecoveryUsesDurableCommit` 三项经过生产事务，验证了挂接失败、助手中断及模拟提交前／后恢复。
- S-30 `go test -overlay=<临时测试文件> ./internal/cli -run '^TestAuditRefresh$'` 只注入测试及 fake 后端克隆结果。成功／shell 失败／克隆失败依次为新模板 16 GiB／旧模板 12 GiB／模板缺失，三个分支项目 VM 均 12 GiB。测试按预期全部返回，克隆故障分支的操作自身退出 1。完整路径见主记录。
- `node scripts/check-release-readiness.mjs` 退出 1，当前本机没有 macOS 签名公证材料和 Windows PFX 配置。该命令没有通过。未构建安装包或访问发布凭据。

### 包八

- `python3 -I -B super-cage/docs/review/audit/tools/io_boundaries.py --ref HEAD` 从仓库根运行，退出 0。实际基线为 `cd50d255dc1e52b0bc80122dcfa0fc83ab2e52d6`，发现 1,566 个候选源文件、1,682 个边界归属和 3,963 个 I/O 位置。词法候选不解析所有收发关系及分支，原工具通过计数 0，未折算完成率。
- S-31 用真实 `applyPendingReset` 与三个临时样本。样本均完成 `incomplete`、模拟应用重建空 profile。再执行无请求、过期和普通失败三个分支，第三次执行后的旧标记存在值分别 `true`、`false`、`false`，默认 `removeLater` 运行，另用捕获删除路径作独立对照。
- S-32 用生产 `DownloadManager.forget` 和实际清单，仅一次 `persist` 返回 false，内存记录 `1→0`，冷启动 `0→1`。S-33 同样只在首次重试写回记录时注入错误，重新构造实际 Python 下载管理器，观测 `saving/false→failed/true`。均为合成资料。
- S-34 临时 `-overlay` 测试 `TestAuditEarlierFeature`（包 `internal/mobilelink`），真实 operations handler，`httptest` 和模拟后端。普通读／打开为 200，三个旧历史操作 404，后端调用次数保持 2。S-35 临时 `-overlay` 测试 `TestAuditCatalogColdRead`（包 `internal/workbench`），实际 store、两种临时目录状态，分别读到 `1,nil` 与 `0,无效记录`，健康条目直读均可用。两个 Go 测试通过表示观察到预期差异。
- 文件重开／下载／浏览器资料的 Go 定向组 `go test -overlay=<workbench测试夹具> -count=1 ./internal/workbench -run 'Test(NativeDesktopProject|DesktopFile|DesktopDirectory|DesktopDownloads|NativeDownloadsPublish|NativeDownloadFailure|BrowserData)'` 退出 0（4.216 秒），无真实平台 shell。Node 浏览器下载、上传、清理、存储组 39/39。文件 Broker 的 32 槽在模拟过期但未 snapshot 时不释放，轮询后归零。上传收到 3 字节后中断，临时文件和忙标记全部归零，正常重试读到原 3 字节。
- UI 与客机浏览器组件组覆盖 URL、数据状态、安全状态、浏览器数据／存储／扩展／可见性／显示／保活，87 项中 86 通过、1 跳过。直接调用本机 `/usr/bin/chromium` 补跑时，第 153 行指向的实际浏览器不存在，没有进入断言。随后恢复隔离浏览器，安装与运行结果见本节最终验证表。

### 补查结果和全局核对

- S-36 在原 `CacheMaintenanceTests` 合成 HOME 下创建三个缓存批次项，移开一份源再恢复，记录 `complete`、`outcomes=2`、盘点批次为空。移回后用原批次重试，第三项成功且敏感内容保护对照通过。16 个原 Python 用例通过、2 个 Windows ACL/所有权用例跳过。Go 三项缓存 HTTP 定向成功。
- S-37 提取真实 `update` 回调，对照 localStorage 成功与 `QuotaExceededError`。两组服务端替身均确认 `mode=dark`，返回值分别 true 与 false，第二种设置用户可见错误。
- 全量 `npm --prefix ui test` 542 通过、0 失败、0 跳过，`npm --prefix ui run lint` 与 `npm --prefix ui run build` 退出 0，构建校验 329 个资源。最初只复制 UI 的尝试因丢失相邻源码和 noVNC 脚本退出 1，已改用完整同提交快照成功重跑。
- Chromium。系统包装器没有真实二进制，Playwright 下载源返回 HTTP 403/400，安装退出 1。工作区通过 npm 安装 `@sparticuz/chromium@158.0.1` 提供 Chromium 158.0.8127.0，成功运行生产构建的 `codex-sessions-smoke.mjs`，明暗两种方案共 20 个检查。另对 S-24 在实际 Chromium + 生产页面暂挂 A 的 HTTP 打开，点选 B 后释放 A，观察 `aria-selected` 从 B 转回 A。为真实 DOM、模拟 API，未执行真实 PTY。图片为临时测试输出。
- `go test` 工作台第一次缺 `go:embed web/*` 退出 1。完整快照构建前端后，仅对测试 `ssh_shim_test.go` 置换临时路径及测试夹具允许的临时目录。混合组共开始 88 个顶层，其中 71 通过、16 失败，其后 `TestWorkbenchRecoveryRequiresNativeHistoryAndKeepsTerminalID` 触发全组 115 秒上限，进程退出 1。失败包括兼容路由夹具入 Magpie、测试依赖缺失 `/tmp`。用原生产默认配置的子集复跑另有 30 个顶层全部通过，不能与 71 简单相加。外观、收藏、项目、作业、音频及原生控制的另一组选测有 29/29，加前端三个专题 26/26，均为独立选择复测。
- egress gate Go 定向 9 个顶层，4 通过、5 失败（另 17 个通过子项），退出 1。`TestGateStatusCarriesTheRemainingLeaseAndClientTimesIt` 缺 `/tmp`，转发及普通 CONNECT 正常对照未进入替身上游（403、找不到许可或等握手）。目标连接试验未通过。另将 gate 夹具临时目录重定向后观察 Unix socket `operation not permitted`，仍不能据此判断真宿主休眠、存量连接关闭和重新发证。Go 复跑 3 个普通监测唤醒用例均过，涉及 VM、浏览器重接、Windows 本地和远程与 Linux 非作业路径。
- `python3 scripts/test-codex-cli-transport.py /opt/codex/bin/codex`，仅回环和合成身份，官方 CLI `0.172.0-alpha.2` 在 `thread/start` 读 AGENTS 时构造 bubblewrap 报 `No such file or directory (os error 2)`，未发首条模型请求，命令退出 1。独立 `bwrap --ro-bind / / -- /bin/true` 返回 `Failed to mount tmpfs`、退出 1。未调整沙箱权限，也未重定义官方通过条件。

- S-38 `go test -overlay=<仅新增容器诊断> ./internal/containerenv ./internal/tenant -run <状态读取与 tenant 闲置恢复定向组>`，首轮用普通共享读和独立 FreshState 混合，普通读等待未释放的首请求超时，15 过、1 失败，退出 1。两次独立 FreshState 的复核，16 个顶层通过、0 跳过，日志 `explicit fresh=new, before late result=new, after late result=old`。生产函数未改，状态来自临时引擎脚本。
- Windows/macOS 工作台定向 `Test(WindowsProjectTransportIsLiveAndConfined|WindowsDefaultEnvironmentRequiresLiveShare|WindowsProjectReconnectKeepsWorkspaceAndChangesGrant|WindowsPacketReadyRequiresMatchedAuthenticatedStream|ReadScreenSharingRFB|AssembleScreenSharingStatus|OpenMacOSScreenSharingActions)`，7 个顶层及 5 个子项通过，退出 0，无原生系统程序运行。
- 复核历史短码及日志主题的 Go 临时 overlay，第一次审批测试因漏设 `Content-Type` 得 415，组退出 1。补齐测试夹具头后，两处探针通过并确认故障预期。生产处理器的空对象为 409、正确合成核对值为 200。旧日志使用正常目录与用文件占据归档目录两条样本，两条都返回 nil 都移除源，只有正常目录生成归档。未改产品，临时样本无实际账号或历史记录。



## 第一轮追加（2026-12-14；cd50d255dc1e52b0bc80122dcfa0fc83ab2e52d6）

【当前环境已实测】本轮仅复用现有测试和临时诊断。Go 1.26.10（下载后核对官方SHA-256）、Node 24.24.0、Python 3.12.16。没有使用真实OpenAI账号。Linux可建立回环TCP/SSH和PTY；`socket(AF_UNIX)` 返回 `EPERM`；未执行Windows系统调用。中间产物在本轮工作区的 `tmp-main/` 和 `tmp-astra/`，不加入永久测试框架。

| 运行/观察 | 结果及其准确边界 |
| --- | --- |
| `python3 internal/workbench/codex_sessions_test.py` | 【当前环境已实测】41项通过。原版生产Python助手，已有替身CLI。覆盖接收去重、线程/租约、结束与历史等现有断言；不能证明官方TUI交互正确 |
| `npm --prefix ui test`，`npm --prefix ui run build` | 【当前环境已实测】542项前端测试通过；生产构建及verify-build成功。另先执行的49项定向测试为此全集子集，不重复统计 |
| Go会话、输入输出、恢复及GuestSession定向组 | 【当前环境已实测】77个顶层测试中74通过，3个上游兼容模式断言失败；**整个命令退出1，没有记为全绿**。生产Go未改。测试overlay仅调整SSH夹具目录/安全路径白名单，并令`newCodexFixture`的`codexOnly=true`与实际构造器一致。实际调用包括回环SSH与生产助手，CLI为替身 |
| 三项剩余断言 | 【源码已确认】`TestCodexSessionsDiscoveryViewAndMessages`、`TestCodexDesktopListingIsOptIn`假定未传providers时隐藏Codex；Codex-only实际默认列Codex。`TestCodexNewSessionUsesAllocatedAccountAndBindsItsThread`后半假定默认创建Claude，而当前产品默认创建Codex。这三项不能在修改过模式的夹具中验收上游兼容行为，不作为本轮产品缺陷，也不算通过。没有为让结果变绿而改断言 |
| S-05：进程组残留 | 【当前环境已实测】未改Python源码；真实`send→launch→supervise→stop→send`。同PGID的孙进程忽略SIGINT，组长/直接CLI退出后，旧孙进程在新轮完成时仍存活。subreaper回收了子进程 |
| S-06：创建回执丢失 | 【当前环境已实测】临时`TestRound1LostCreateReceiptDuplicatesLiveCodex`使用原版Go HTTP/记录/PTY、已有回环SSH/helper夹具，`codexOnly=true`。第一次创建的响应被视为丢失；相同body重试返回两个不同且仍live的终端/会话。没有改生产函数或注入调度 |
| S-07：结束先于发布 | 【当前环境已实测】`TestAstraExit`使用真实Go HTTP/PTY、替身SSH。Go overlay只在`createCodexSessionLocked`的启动返回后插入`workers.Wait()`，固定原代码允许的先结束顺序；未修改状态写法。得到exit0、done关闭、持久running=true、恢复候选=true。不是无调度控制的实机频率证据 |
| S-08：迟到Esc | 【当前环境已实测】`TestAstraStop`运行原版Go stop/输入队列，使用可控PTY与替身客机view：前一笔Write阻塞，受理stop A，观察B running后放开，随后Write为Esc。未使用官方TUI，未断言B实际中断 |
| 官方CLI真实回环验证 | 【当前环境已实测】运行`scripts/test-codex-cli-transport.py /opt/codex/bin/codex`，二进制版本为`0.172.0-alpha.2`，与历史固定版`0.171.0`区分。脚本使用空HOME、合成key和本地Responses/MCP端点。进入首轮前在读取AGENTS的沙箱helper构造失败，见下文；没有第一条模型请求，不能记为任务、MCP或审批通过 |

【当前环境已实测】原Go测试首次在 `ssh_shim_test.go:98` 的硬编码`/tmp`失败；临时overlay改为`os.TempDir()`后，SSH安全夹具仍拒绝工作区临时路径。只将本轮精确临时根加入测试白名单，未放宽产品路径权限。另一个上游通用夹具默认`codexOnly=false`，会走当前产品已禁用的Magpie自动路由；本轮模式校准仅作用于临时测试副本，保留了上述三个模式不匹配失败。未把这些夹具失败伪装成产品Bug或Windows缺陷。

本轮命令（从 `super-cage/` 执行，`ROUND1_TMP` 指本轮工作区 `tmp-main`，`go` 指已校验的工具链）：

```sh
TMPDIR="$ROUND1_TMP" PYTHONDONTWRITEBYTECODE=1 python3 internal/workbench/codex_sessions_test.py
npm --prefix ui test
npm --prefix ui run build
TMPDIR="$ROUND1_TMP" go test -overlay "$ROUND1_TMP/current-fixture-overlay.json" -json ./internal/workbench -run 'Test(Codex|TerminalInput|TerminalStream|TerminalResume|BoundCodex|GuestSession)' -count=1
TMPDIR="$ROUND1_TMP" go test -overlay "$ROUND1_TMP/receipt-overlay.json" ./internal/workbench -run '^TestRound1LostCreateReceiptDuplicatesLiveCodex$' -count=1 -v
TMPDIR="$ROUND1_TMP" PYTHONDONTWRITEBYTECODE=1 python3 scripts/test-codex-cli-transport.py /opt/codex/bin/codex
```

临时overlay/测试源码及日志只为本轮诊断保留，当前工作区位置：

- `tmp-main/round1_receipt_test.go`、`receipt-test.log`、`go-current.jsonl`、`ui-tests.log`、`official-cli-loopback.log`。
- `tmp-astra/astra_test.go`、`run.sh`、`go.log`、`stop.log`。`run.sh`明确列出调度等待点和替身边界；重复观测不当作新的问题或独立验收数量。

关键原始观察：

```text
S-05: supervisor 11; grandchild 13; PGID 11
stop {'ok': True}; after stop S
resend {'ok': True}; new exit 0; old child S
reaped (14, 0); reaped (13, 9)
S-06: distinct terminals=057df408810d20f6/2147cd9896782460
sessions=15dc5ddf-6a35-4e6f-85ca-da14e50a7108/35b733df-f9a3-4a34-a6a6-251842cf4645; both live
S-07: http 200 exit 0 ended true running persisted true recovery candidate true
S-08: A stop HTTP 200, B observed status running, subsequent PTY write "\x1b"
Official CLI: thread/start failed: failed to load AGENTS.md instructions for environment `local`:
fs sandbox helper failed ... error building bubblewrap command: No such file or directory (os error 2)
```

【待目标实机验证的缺口】Windows ConPTY、实际官方TUI审批中stop、迟到Esc对B轮的作用、官方CLI工具子进程清理、真实恢复及官方GUI整段任务交互均没有本轮通过证据。每点对应组件、函数和Windows一步复核动作见[原问题记录](../../codex-cage-audit.md#具体运行缺口与单步复核)，不以本地替身证据抵扣。

【产品设计判断】本轮源码范围可以交接，发现尚待修复；不能据本轮测试数宣称可发布。以下历史运行记录保留原版本边界。

---

产品和构建范围对应 `1d5c7081e155a7fc0e861f6948d44bfdf8338ade`。实验环境为 Linux x86_64，使用 Go 1.26.10、Node.js 24.24.0、Python 3.12.16 和 zstd 1.5.7。Go SDK 的 SHA-256 与官方发布目录一致。

| 运行 | 观察 |
| --- | --- |
| `make cage-ui` 与 `npm --prefix ui test` | 实际前端构建成功，校验 329 项资源。原有前端测试 542 项通过。 |
| `go test -count=1 ./internal/transfermeta` | 34 条测试观察通过，含子用例。 |
| 工作台保存、存储和手机上传现有定向组 | `TestSettingsJobRetainsSaveWhenNetworkCheckFails`、`TestStorageFirstSelectionAndMigrationThroughWorkbench`、`TestMobileUploadCreatesDirectoriesAndVerifiesContent` 通过。 |
| `TestPauseAndResumeStorageFailuresKeepGateClosed` | `BLOCKED`。两个子用例在准备夹具时均报 `stat /tmp: no such file or directory`。独立探测中回环 IPv4 可以绑定，Unix 套接字绑定返回 `Operation not permitted`。 |
| 使用真实 Go 控制器复跑 F-07 | 普通上传及落盘对照 `PASS`。在合成项目中丢弃第一次完成响应，使用原编号取消返回 204，继续确认返回 404，同文件名重试返回 409。实际目录只有一件成品，19 字节，SHA-256 与上传载荷相同。此次使用真实工作台处理器和文件系统，回执丢失在测试边界注入，等级 E3。 [机器证据](mobile-server.json) |

新控制器探针通过 Go overlay 加入审查用例，产品源码保持原样。需要先在 `super-cage/` 构建 UI。从仓库根运行：

```sh
python3 -I -B super-cage/docs/review/audit/cases/mobile_server.py --go go
```

工作台定向组在本机使用测试中已有的 `CAGE_TEST_SSH_SHIM` 与 `CAGE_TEST_SSH_CONTROL` 入口，把夹具目录设于工作区。它们不改变应用权限或生产闸门。Windows 环境缺口及更新包对照独立记录在[实机实验室](../cases/platform.md)。

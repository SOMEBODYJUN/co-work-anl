# Windows 更新渠道与实机验收

基线为 `1d5c7081e155a7fc0e861f6948d44bfdf8338ade`，仓库版本 `0.1.35`。从仓库根复跑以下只读探针。标准输出为证据记录，退出码 2 表示本地源码不可用。

```sh
python3 -I -B super-cage/docs/review/audit/cases/platform_probe.py \
  --ref 1d5c7081e155a7fc0e861f6948d44bfdf8338ade
```

| 断言 | 结果 | 实际路径 |
| --- | --- | --- |
| 预览安装包的原生托盘和手动更新使用本分支的构建渠道 | E1 对照确认 | 构建脚本写入 `resources/codex-sandbox-preview`。原生程序按该标记返回 `manual`，托盘及 `appReference` 使用本分支的 Actions 和提交链接。现有 Windows 测试也包含预览版与普通版对照，本轮未运行该测试。 [构建脚本](../../../../scripts/build-windows.ps1#L87) · [原生更新器](../../../../desktop/windows/AppUpdater.cs#L13) · [托盘入口](../../../../desktop/windows/MainWindow.cs#L71) · [原生参考链接](../../../../desktop/windows/MainWindow.cs#L749) · [Windows 测试](../../../../desktop/windows.tests/Program.cs#L715) |
| 工作台的「检测更新」和所展示的版本数据使用同一预览渠道 | `FAIL` · E1 · L-02 | 此按钮向 `/api/client/about` 发出 POST，本地处理器查询 `sweetcornna/Super-Cage` 的 `main` 及发行数据。使用 Windows 原生桥打开结果链接时，目的地却由原生预览配置决定。也就是说，用户看到的版本比较和随后进入的下载页来自两个渠道。 [设置入口](../../../../ui/src/about-settings.jsx#L121) · [路由](../../../../internal/workbench/server.go#L500) · [处理器](../../../../internal/workbench/about.go#L10) · [元数据查询](../../../../internal/appupdate/about.go#L77) · [目录](../../../../internal/appupdate/catalog/catalog.go#L18) |
| 随安装包交付的说明使用该预览渠道的下载与操作说明 | `FAIL` · E1 · L-02 | 构建脚本原样复制 `README.txt`，NSIS 收录暂存的应用目录。说明的入门和问题反馈链接仍指向上游，同一说明还包含应用内更新指导。 [打包复制](../../../../scripts/build-windows.ps1#L210) · [NSIS 收录](../../../../packaging/windows/Cage.nsi#L627) · [安装说明](../../../../packaging/windows/README.txt#L34) |
| 安装后从两个入口观察实际请求、链接和可用更新，再核对已安装说明 | `BLOCKED` · 目标 E5 | 本次执行环境是 Debian 13 x86_64。本地没有目标安装包、校验文件和构建元数据，PATH 上也没有 PowerShell、.NET、QEMU 或 ADB。对审查提交的 push，`[skip windows]` 使该工作流的 Windows 打包 job 条件为假。当前未核对远程历史产物。 [工作流](../../../../../.github/workflows/codex-sandbox-windows.yml#L117) |

探针只读取本地 Git 文件。工作台检查链到达元数据查询，预览原生更新器在发起下载前返回手动状态。实际 HTTP 回应、Windows 窗口行为、安装与覆盖升级仍待实机证据。

另以 Go 1.26.10 在 Debian 13 上跑了 6 个现有组件测试及 8 个子测试，全部通过。测试使用内存 HTTP 响应和发布目录样本，覆盖发行版本与预发行比较、提交关系、部分成功、无签名包手动提示、已签名包选择及禁止降级，证据等级 E2。首次构建缺少 `/tmp`，将 `TMPDIR` 和 `GOTMPDIR` 指向工作区临时目录后，两包均完成。从 `super-cage/` 运行以下定向组，依赖已缓存时可禁止下载。

```sh
GOPROXY=off go test -count=1 -v \
  -run '^(TestAboutReleaseIncludesPrereleasesWithoutRequiringPlatformAssets|TestAboutSourceComparisonDirection|TestAboutChecksPreservePartialSuccess|TestPublishedDesktopPackagesAreManualNotCurrent|TestSignedWindowsInstallerIsSelected|TestLatestKeepsChannelAndNeverDowngrades)$' \
  ./internal/appupdate ./internal/appupdate/catalog
```

## 最小实机实验室

| 就绪条件 | 启动前记录的证据 |
| --- | --- |
| 目标宿主 | Windows 11 x64，Intel 或 AMD 硬件虚拟化、Windows Hypervisor Platform 与随包 WebView2。记录 OS 构建、CPU 架构、WHPX 是否可用、WebView2 版本、可用空间、计划分配给客机的 CPU 和内存，以及可还原的宿主测试账户和快照。安装、覆盖、卸载、睡眠和唤醒使用同一台可恢复的测试宿主。 [安装要求](../../../../packaging/windows/README.txt#L1) |
| 可追溯构建 | 保存生成 Windows 安装包的 CI 地址和完整提交。核对 `windows-desktop-build-metadata.json` 的平台、版本和提交，使用 `Get-FileHash -Algorithm SHA256` 独立对照 `SHA256SUMS`，记录 `Get-AuthenticodeSignature` 状态。覆盖升级需要同一预览渠道的旧包和候选包。 [构建校验](../../../../scripts/ci-windows-build.ps1#L94) · [CI 工件清单](../../../../../.github/workflows/codex-sandbox-windows.yml#L166) |
| 持久使用数据 | Debian 13 客机首次启动后保留测试工作区。准备两个不同结构的合成项目、两个拥有对应产品权限的测试账号、可校验的研究文件和一台已授权测试手机。按实际来路记录客机、CLI、Firefox、官方桌面应用与手机客户端的版本。分别记录会话、项目、账号和设备的测试别名。 |
| 外部观察器 | 测试控制器通过 Windows UI Automation 记窗口、焦点和原生对话框，通过浏览器轨迹记网页步骤。用独立文件清单记录宿主与客机文件的路径、大小和 SHA-256，通过 Windows 系统进程列表与客机系统日志判断进程终态。在隔离测试网络记录 DNS 和目的地元数据，保留操作与观察的时间戳。公开证据使用测试别名并排除凭据、会话内容及原始网络载荷。 |

## 第一轮实机执行

1. 使用源于同一候选提交的安装包，以独立的正常安装对照启动 WebView2 和 Debian 13。记录已安装 `version.txt`、预览标记、`README.txt` 的哈希和快捷方式目标。测试控制器保留首次可操作的时间戳。
2. 在原生托盘打开预览下载页，另行在工作台关注版本和提交结果，对照两次 UI 操作在隔离观察器记录的目的地。核对安装说明的渠道和实际版型。完成手动覆盖升级后重开应用，比对配置、项目文件、客机磁盘和会话标识。再次进行受控中断和恢复，核对版本、安装记录与用户数据均落到可用状态。
3. 在保留上述状态的快照中推进跨日场景。同一测试账号先在 Windows 开发、上传文件和安排后台任务，再用真实手机继续，并在一次受控断线后回到电脑确认同一任务。隔夜重开后核对任务是否重复、文件哈希与归属是否一致。记录官方应用和账号流程能实际连接到哪一步。
4. 初次长跑安排 72 小时。保持至少一个后台任务、两个项目、多窗口和真实文件历史，记录开始、跨日、重连、休眠唤醒和退出后的 RAM、CPU、磁盘、进程数、任务终态和文件校验值。复用同一批项目和会话，在受控试验点以宿主或客机快照复跑中断，再完成迁移、恢复、重装和用户数据保留检查。每项单独落结论，未取得实机观察的数据保留为 `BLOCKED` 或 `UNVERIFIED`。

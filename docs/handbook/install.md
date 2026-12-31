# 装好工作站，第一次打开

## 从 GitHub 到开始菜单

1. 在 Windows 11 x64 本人账户下，从[工作站发行页](https://github.com/SOMEBODYJUN/co-work-anl/releases/tag/personal-proxy-v3.3.0)下载 `PersonalProxy-3.3.0-Start.zip`，完整解压到一个新目录。使用随包 `Start.cmd` 即可下载、校验和装配。双击前先核对发行位置与公布的 SHA-256。无需把 GitHub、Google 或模型密钥交给安装程序。
2. 让豆包协助时，请它从 Windows 宿主运行下方命令，按实际解压位置替换路径。无需切换到管理员、修改执行策略或重装个人 Python。关掉正在更新的工作站窗口再进行升级。
3. 装完点「开始 → Personal Proxy → HarnessKit 个人工作站」。直接打开「Gopeed 下载」「Bookkeeping 账本」「Texo 公式识别」等也可以。每个入口都能脱离 AI 单独使用。打开「中文使用手册」可查看各站步骤。

```powershell
$ps = "$env:SystemRoot\System32\WindowsPowerShell\v1.0\powershell.exe"
& $ps -NoProfile -ExecutionPolicy Bypass -File 'D:\下载\PersonalProxy-3.3.0-Start\Get-Workstation.ps1'
```

日常优先用开始菜单或 `pp.cmd`。手册里需要直接运行 `.ps1` 时，若 Windows 提示当前会话禁止脚本，核对这是已安装的工作站目录后，在这个 PowerShell 窗口执行 `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`，再运行对应命令。该设置只作用于当前进程，关闭窗口即结束，不更改用户或机器的持久策略。

如果只想先取全套发行资源，在命令末尾加 `-NoInstall`。网络中断后重跑同一命令，已核验的文件会复用。`-Offline -SkipOfficial` 用于已缓存整套资源的离线装配，仅复用现有 Hermes、Docker Desktop 与 Obsidian，不向这些厂商取包。只加 `-Offline` 时还会尝试使用已核验的本机官方安装包，缺包的组件会单独报错。网络默认沿用系统配置，仅在本机策略允许时才对支持的下载使用 `-NetworkRoute Direct`。此选项不会切换全局代理或 TUN。

| 默认位置 | 放什么 |
| --- | --- |
| `D:\AIOS\packages` | 原版资源、配套源码、依赖、镜像和后续官方安装包。保留用于首次开站、按需安装与修复 |
| `D:\AIOS\PersonalProxy` | 固定入口、手册、校验清单和工作站脚本 |
| `D:\Tools\packages` | 便携工具、受保护的账本程序、独立学习环境和剪辑器 |
| `D:\AIOS\Skills` | 完整上游方法、发现清单与原生规则 |
| `D:\Personal` | 按使用需要产生的 Life、Study、Projects 和 Inbox 内容 |
| `%LOCALAPPDATA%\PersonalProxy` | 当前装配状态、临时本机页面凭据、云本交接状态和 Monica 实例密钥。请勿同步或分享 |
| `%USERPROFILE%\.gemini\config` | Antigravity 原生插件、方法索引、规则和按需启用的 MCP |

自定目录时给入口指定 `-PayloadDir`、`-InstallRoot`、`-PackagesDir`、`-SkillsRoot`、`-PersonalRoot`、`-ConfigRoot`。使用不同的本机绝对目录，保持路径简短。不要选择原有 Vault、科研项目、旧手机备份、其他软件的安装目录或同步盘。既有个人资料不会集中迁移。已有兼容的宿主程序会优先复用，运行脚本使用已确认的宿主绝对路径，避免改动沙箱、系统 PATH、私人虚拟环境或 WSL 发行版设置。

## 哪些步骤需要我自己操作

| 目的 | 操作与实际边界 |
| --- | --- |
| 本地管家和手机 | 由原生 Windows 注册 Hermes，首次打开时本人选择已获授权的模型并核实计费。开启官方 `hermes.exe` 执行别名后重跑装配，可继续登记账本方法和信息查询。Gopeed 密钥、手机和微信配对见[设备手册](devices.md) |
| 个人档案与订阅 | 按需首次打开 Docker Desktop，由本人处理许可和必要重启，核对现有 WSL 2.1.5 以上与 Linux 引擎。首次打开 Monica 或采集时会导入已核验镜像。Monica 数据在 Docker 管理的数据库和附件卷中，备份时还需本机实例密钥，详见[生活手册](life.md) |
| AI 查询阅读历史 | 完成一次采集后在 Antigravity 的 MCP 管理中启用 `trendradar`，或使用 `agy mcp enable trendradar`。Hermes 可用 `hermes mcp enable trendradar` 和 `hermes mcp test trendradar`。用完在对应宿主停用，避免下次启动模型时自动唤醒 Docker |
| 专业方法与私人方法 | 重启 Antigravity，用 `/skills` 和原生插件列表核对加载。仅对自己选定的私人方法目录登记路径，保留原文。示例见下方 |
| 云端任务与学习 | Drive 交接由本人完成 [OAuth 授权](cloud.md) 后才启用。NotebookLM 和 Colab 网页用本人账户登录。Qlib 与 Colab CLI 按需从随包依赖展开，详见[学习手册](learning.md) |
| 创作与剪辑 | [Flow](https://flow.google.com/) 登录后以账户里实际积分与提示为准。开始菜单打开 Shotcut 和本地示例无需云端授权，详见[艺术手册](art.md) |

## 复装、诊断和按需启动

```powershell
$root = 'D:\AIOS\PersonalProxy'
& "$root\pp.cmd" -Id status
& "$root\pp.cmd" -Id ocr
& "$root\pp.cmd" -Id ocr -Action stop
& "$root\pp.cmd" -Id pygwalker -Action pick
& "$root\pp.cmd" -Id pygwalker -Action stop
& "$root\pp.cmd" -Id qlib
```

PyGWalker 默认打开合成样本。选择自己的文件时用 `pick`，换数据前先停止上一页。Texo 静态资源闲置约 20 分钟后自动释放，已载入的模型留在浏览器中。PyGWalker 根据页面心跳退出。账本和 Monica 关闭浏览器后仍在运行，分别用 `-Id bookkeeping -Action stop` 和 `-Id monica -Action stop` 停站。工作站不会按进程名强退其他 Python、浏览器或 Docker。

```powershell
$ps = "$env:SystemRoot\System32\WindowsPowerShell\v1.0\powershell.exe"
& $ps -NoProfile -ExecutionPolicy Bypass -File "$root\bootstrap_local.ps1"
```

此命令复用已记录的目录并重新核对本机装配。缺少发行文件或核心脚本损坏时，先回到同一版 Start 包运行原命令。若提示保留已修改文件，核对差异后移开确属损坏的文件，再重新装配。保留 Gopeed 的 storage、自己的技能原件、设置、个人数据和 Docker 卷。若遇同名非托管 MCP 或快捷方式，先确认所属产品，避免直接删除。

退出码 0 表示所选范围已完成，2 表示部分组件有问题或需要设备初始化，1 表示核心阶段中止。`READY` 表示本地装配步骤成功，`VERIFIED` 表示已校验资源，`ON_DEMAND` 表示首次启动时继续。`CHECKED` 和 `SKIPPED` 会说明仅检查了哪些已安装应用、跳过了哪些厂商步骤。`FAILED` 应按本机报错修复，`PENDING_DEVICE` 需在宿主完成对应操作。上述状态不代表已登录、拥有额度或真实业务已经验收。

要将 Colab CLI 加入 HarnessKit，在确认已有 Ubuntu 24.04 和 `/usr/bin/python3.12` 后，给上面的本机复装命令追加 `-PrepareColab -Distro Ubuntu-24.04`，可按实际发行版名称调整。装配仅在原生 `colab --help` 成功返回后登记入口。也可运行 `pp.cmd -Id colab` 直接使用命令行帮助。

在下方示例中，把最后一项换成你选定且含 `SKILL.md` 的目录。要同时挂载给已初始化的 Hermes，再追加 `--hermes-cli $p.HermesCli`。这一步只登记原目录，请自行确认允许该宿主读取其中内容。

```powershell
$p = (Get-Content -LiteralPath "$env:LOCALAPPDATA\PersonalProxy\install.json" -Raw -Encoding UTF8 | ConvertFrom-Json).paths
& $p.Python -I -B -X utf8 "$($p.Root)\scripts\professional.py" link --skills-root $p.Skills --config-root $p.Config --path 'D:\我的方法\选定目录'
```

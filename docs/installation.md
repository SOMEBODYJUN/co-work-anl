# 在本机部署 Personal Proxy

安装器使用 Python 3.10 及以上版本的标准库。初始化无需联网，无需管理员权限。拉取公开上游时需要 Git。操作前进入仓库根目录。下载 ZIP 的用户也能在解压后的根目录运行。

## Windows 上首次运行

Windows PowerShell 5.1 可以直接启动宿主 Python。以下示例需要可写的 D 盘，没有 D 盘时直接使用下一节的隔离试装命令。如果宿主解释器位置改变，修改第一行。

```powershell
$Python = "C:\Python314\python.exe"
& $Python -I -X utf8 .\scripts\workstation.py doctor --json
& $Python -I -X utf8 .\scripts\workstation.py validate
& $Python -I -X utf8 .\scripts\workstation.py plan --profile core
& $Python -I -X utf8 .\scripts\workstation.py init
& "D:\Tools\bin\pp.cmd" search 账单
```

`scripts\bootstrap.ps1` 是相同的快捷入口，例如 `.\scripts\bootstrap.ps1 init`。它优先选择 `C:\Python314\python.exe`，找不到时再从当前环境查找。若系统脚本策略阻止启动，使用上面的 Python 命令即可。保留原有 Python 3.13 私有环境、浏览器登录、桌面、手机和笔记库。命令不会修改系统 PATH 或全局安装 Python 包。

| 安装位置 | 内容 |
| --- | --- |
| `D:\AIOS\workstation` | 可独立运行的工作站文件。宿主配置可以使用初始化结果中的 `argv` 数组 |
| `D:\AIOS\skills\pp-*` | 随仓库部署的共享 Skills |
| `D:\AIOS\inventory\pp-managed-v1.json` | 受管文件名与已写入内容的摘要 |
| `D:\AIOS\handbook\pp-installation.md` | 本文的本机副本 |
| `D:\Tools\bin\pp.cmd`、`pp.ps1` | Windows 命令行和 PowerShell 快捷入口 |
| `D:\Tools\packages\<source-id>` | 显式拉取的固定版本源码 |
| `D:\Personal` 和 `D:\Sandbox` | 新资料的分类目录与临时项目空间，仅补建缺失目录 |

`doctor` 检查本次运行的解释器、工具路径和目录存在性。空值表示此命令当前未找到。应用登录、设备配对、网络、付费权益和图形界面均需实机核验。报告会列出本机路径，分享前请去掉个人信息。

后文和各 Skill 中的 `pp` 代表已部署的快捷入口。PowerShell 中先定义 `$PP = 'D:\Tools\bin\pp.cmd'`，再用 `& $PP doctor` 这样的形式调用。脚本策略允许时也可以用同目录的 `pp.ps1`。遇到路径包含空格、中文或特殊符号时，使用 `pp.ps1` 或通过 Python 直接运行部署后的 `scripts\workstation.py`。

## 在任意系统隔离试装

没有 D 盘或希望先体验时，在解压目录或仓库根目录选择下面一组命令。PowerShell 示例使用当前用户目录下的独立文件夹。试装后继续使用本节的 `$PP`，不要直接照抄其他示例的 D 盘路径。

```powershell
$Python = 'C:\Python314\python.exe'
$Trial = Join-Path $HOME 'Personal Proxy Trial'
& $Python -I -X utf8 .\scripts\workstation.py validate --json
& $Python -I -X utf8 .\scripts\workstation.py init --state-root $Trial --json
$PP = Join-Path $Trial 'Tools\bin\pp.cmd'
& $PP doctor
& $PP search '账单'
```

Linux 和 macOS 可在终端执行以下命令。

```sh
sh scripts/bootstrap.sh validate
sh scripts/bootstrap.sh init --state-root "../local demo" --json
"../local demo/Tools/bin/pp" catalog
"../local demo/Tools/bin/pp" plan --profile all
"../local demo/Tools/bin/pp" search Obsidian
```

Linux 和 macOS 默认使用 `~/.local/state/personal-proxy`。在源码目录运行时，每次命令都可在子命令后指定 `--state-root`。部署后的入口会自动沿用本机路径。四个目录分盘时可用 `--personal-root`、`--aios-root`、`--tools-root` 同时指定三项，另用 `--sandbox-root` 指定临时区，默认与 AIOS 同级。路径可以包含中文和空格。请将本机状态目录放在 Git 检出目录之外，临时试装后避免把本地路径和数据提交到仓库。

## 拉取源码和执行配方

`plan --profile core` 只列核心站点。`plan --profile all` 列全量站点。两者都给出源码 ID、配方 ID 和本机验收方法，不会批量下载或启动后台服务。没有配方的项目请使用目录中记录的原生入口。

下面以查询隔离账本路径为例。配方仅调用上游的 `db-path` 命令，不需要提供微信或支付宝账单。

```powershell
$PP = "D:\Tools\bin\pp.cmd"
& $PP fetch bookkeeping
& $PP run-recipe bookkeeping-check
& $PP run-recipe bookkeeping-check --apply
```

- `fetch` 在临时目录按锁定提交进行浅拉取，比较 Git 返回的提交与锁文件，检出后复查来源、HEAD 和工作区。成功才移入目标目录。再次执行时已有匹配的干净副本可以离线复用。不会下载 LFS 大文件或自动展开子模块。
- `run-recipe` 默认仅展示命令、工作目录、平台条件、缺失工具及说明。`--apply` 检查平台和命令，按需执行 `fetch`，再按参数数组逐步运行。命令会使用本机权限，请查看配方的实际用途。上游客户端自己的授权、安装和网络行为由客户端决定。
- `STATION_DATA` 占位符指向 `AIOS/state/<source-id>`，`REPO_ROOT` 指向当前脚本所在的工作站包。也可使用 `SOURCE_DIR`、`TOOLS_ROOT`、`PERSONAL_ROOT`、`AIOS_ROOT` 和 `PYTHON`。在命令数组内使用美元符号和花括号，例如 `${PYTHON}`。
- 配方输出只显示步骤及结果，不转发上游的标准输出、错误流和凭据。失败时按预览中的目录、参数和失败步骤单独诊断，避免公开包含账号信息的原始日志。执行成功后仍按该站点的本机验收项核对。

## 重复部署和故障处理

在原始检出目录更新代码，或将新版 ZIP 解压到另一个空目录，再以相同参数执行 `validate` 和 `init`。安装器按上次保存的摘要更新未被修改的受管文件，不移除已经不再分发的文件。已有同名非受管文件和用户改动会保留，并在 `preserved` 列出。受管清单丢失时已有文件仍按个人文件保留。

只在 `AIOS\workstation` 部署副本中导入私人 Skill。导入会更新 `catalogs\capabilities.json`，下次初始化可能返回 `conflict` 和退出码 2。先检查 `preserved` 中的每一项。如果只有这份目录冲突，先备份个人目录文件和相应的 `skills` 子目录，在空目录试装新版，按卡片 ID 对比并合并变更。进入已部署的工作站目录，运行 `& $PP validate --json` 和 `& $Python -I -X utf8 scripts/registry.py search 'my-study'` 核对合并结果，查询词换成自己的卡片 ID。不要为消除冲突直接删除原目录或受管清单。

每个子命令均支持 `--json`。成功退出码为 0，校验、拉取或运行失败为 1，参数错误、部署冲突或缺少目录表为 2。若来源地址、提交或工作区与锁不符，使用新的空包目录，或先自行保存现有改动。安装器不会自动重置或清除已有源码。链接和 Windows 重解析点会拦截部署，避免写入其他位置。

在仓库根目录运行以下离线测试。测试使用临时目录和一次性本地 Git 仓库，不需要外部服务。

```sh
python -m unittest discover -s tests -p "test_workstation*.py" -v
```

## 从原话跟踪任务

`scripts/workflows.py --file <个人目录中的记录.json>` 在本地保存任务原文、需求和证据。下面使用演练文件，`$Python` 沿用本页开头的定义。

```powershell
$Workflow = "D:\AIOS\workstation\scripts\workflows.py"
$File = Join-Path $env:TEMP ("pp-" + [guid]::NewGuid().ToString() + ".json")
& $Python -I -X utf8 $Workflow --file $File init --title "预览演练" --text "只列出清单，不删除"
& $Python -I -X utf8 $Workflow --file $File requirement --message M1 --quote "不删除" --meaning "保留源文件"
& $Python -I -X utf8 $Workflow --file $File step --title "核对演练列表" --requires R1
& $Python -I -X utf8 $Workflow --file $File record --step S1 --status passed --evidence "演练清单为空，未进行文件操作"
& $Python -I -X utf8 $Workflow --file $File verify
& $Python -I -X utf8 $Workflow --file $File amend --text "同时按日期排序"
& $Python -I -X utf8 $Workflow --file $File verify
```

第二次验证会提示 M2 尚未映射及旧记录需复核。每条消息需要原样引用，每个生效需求需要关联步骤和当前版本的通过记录。若新指令明确取代旧需求，可在新 `requirement` 命令中追加 `--supersedes R1`，旧原文与证据仍保留。用 `record --requires R1` 可只记录步骤的部分需求。最新状态为 `blocked`、`failed` 或 `pending-local` 均阻止通过。验证通过退出 0，未完成退出 1，输入错误退出 2。实际语义及证据真实性仍由执行者核对。

## 接收一个已导出的文件

先在应用内选择并导出一个普通文件，再将其实际路径传给 `scripts/inbox.py`。例如用一份示例笔记试运行。

```powershell
& $Python -I -X utf8 D:\AIOS\workstation\scripts\inbox.py "D:\示例笔记.md" --dest "D:\Personal\Inbox" --kind note --title "课堂笔记"
```

可用来源包括 `wechat`、`health`、`finance`、`note`、`document`。每份内容按 SHA-256 去重。结果目录包含保留完整字节的 `raw`、记录原文件名的 `manifest.json` 和留给人工核对的 `note.md`。不超过 2 MiB 的 UTF-8 或带字节序标记的 UTF-16 文本、Markdown、HTML 文件还会提取 `extracted.txt`。原始导出内容可能含隐私，请保留在本地个人目录。导入器不会执行文本中的命令。再次提交相同内容时保留第一份草稿，发现受管文件被改动会返回 `conflict`，退出 2，不覆盖改动。

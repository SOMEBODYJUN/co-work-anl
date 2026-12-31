# Personal Proxy · 个人 AI 工作站

一个把既有开源软件、原生云端服务和个人 Skills 组织在一起的装配工程。

**私人管家是 Hermes；专业执行是 Antigravity；HarnessKit 与 Skill Dock 共用中文能力库；桌宠负责纯 Chat。** 目录、安装、更新与日常操作都有人工入口。工程不会替用户重新编写这些完整应用。

工作分支：[work/ai-workstation](https://github.com/SOMEBODYJUN/co-work-anl/tree/work/ai-workstation)。本次施工范围是第 3 步专业复核、第 4 步基础设施与共享能力库、第 5 步各工作站装配与必要改造。账户登录、手机配对、真实模型和个人数据的接通须在用户本机完成。

**工程验收已完成。** Windows/Linux 功能、三个前端、Windows 原生 Rust、真实账本导入，以及信息站和 Monica 容器均已通过；具体版本、次数和本机接入项目见 [验收记录](docs/ACCEPTANCE.md)。

## 从 GitHub 下载后开始

下载本分支 ZIP 并解压到独立目录，或检出本分支。在含 `scripts` 的根目录打开 PowerShell。以下命令需要 Python 3.10 以上版本和可写的 D 盘。若 Python 路径不同，替换第一行。没有 D 盘或只想试装时，先按[安装说明](docs/installation.md)中的隔离试装步骤指定其他位置，后续示例都要换成实际路径。

```powershell
$Python = 'C:\Python314\python.exe'
& $Python -I -X utf8 scripts/workstation.py validate --json
& $Python -I -X utf8 scripts/workstation.py init --json
& $Python -I -X utf8 'D:\AIOS\workstation\scripts\workstation.py' doctor --json
```

默认创建 `D:\Personal`、`D:\AIOS`、`D:\Tools`、`D:\Sandbox` 的约定目录，把管理工程部署到 `D:\AIOS\workstation`，并生成 `D:\Tools\bin\pp.cmd` 和 `pp.ps1`。安装器保留既有资料和用户修改，不会自动启动后台服务。

**后续操作使用部署后的副本。** 私人 Skill、账户快照与运行记录无需回传 GitHub。

```powershell
$PP = 'D:\Tools\bin\pp.cmd'
& $PP catalog
& $PP search '信息'
& $PP plan --profile all
& $PP run-recipe bookkeeping-init
```

最后一条只显示配方。核对平台、路径和缺失工具后，加 `--apply` 执行。执行配方需要 Git，首次获取上游需要联网。完整步骤见 [安装与部署](docs/installation.md)。

## 常用入口

| 要做的事 | 入口 |
| --- | --- |
| 看懂所有工作站和日常流程 | [中文 Handbook](docs/HANDBOOK.md) |
| 安装、目录、自检与故障恢复 | [安装说明](docs/installation.md) |
| 两个中文能力面板、桌宠构建 | [桌面集成](docs/integrations.md) |
| 从圆头耄耋更新到菠萝之王 | [Windows 安装、保留配置与验收](docs/pineapple-windows.md) |
| 了解已确认选型和施工边界 | [设计基线](docs/DESIGN.md) |
| 查真实来源、许可证和各站准备方式 | [上游与配方](docs/upstreams.md) |
| 查看测试证据及本机待验项目 | [验收报告](docs/ACCEPTANCE.md) |
| 让后续 Agent 接着做 | [施工日志](WORK_LOG.md) |

## 两个能力面板和桌宠

只想把桌宠换成菠萝时，请按[菠萝之王 Windows 更新说明](docs/pineapple-windows.md)使用安装包内的 `pineapple-windows.ps1`。脚本核对安装包和原安装记录，保留原工作站版的配置。产品名已变，直接双击新安装包可能留下两个卸载项。单独更新桌宠无需初始化整个工作站。

两个能力面板可在部署后的目录分别构建。

```powershell
$Adapter = 'D:\AIOS\workstation\integrations\prepare.py'
& $Python -I -X utf8 $Adapter skill-dock --build frontend --install-dock
& $Python -I -X utf8 $Adapter harnesskit --build native
```

前端需要 Node/npm，桌宠另需 pnpm；原生桌面构建需要 Rust、Tauri 平台依赖，HarnessKit 还需 Cargo Tauri CLI。详见桌面集成文档。也可以先用 `--build frontend` 验证界面。

两个面板读取同一份 `catalogs/capabilities.json`，支持中文检索、用途与类型筛选、展开子动作、引用拖拽、添加与更新。桌宠沿用原生流式聊天和系统凭据存储，默认不填模型、不保留聊天历史，不执行 Agent 工具。

## Skills 与宿主连接

把已有学习 Skill 文件夹导入部署副本：

```powershell
& $Python -I -X utf8 'D:\AIOS\workstation\scripts\registry.py' import-skill 'D:\我的技能\学习方法' --id pp-my-study
& $Python -I -X utf8 'D:\AIOS\workstation\scripts\connect.py' --host hermes
```

第一条保留原 `SKILL.md` 正文并登记卡片；第二条输出 Hermes 原生命令供其已登录终端执行。Antigravity 和其他 JSON MCP 宿主可以用 `connect.py --config <真实配置路径>` 预览，再加 `--apply` 合并。已有服务与其他配置保留；不会改内置程序。

## 复核工程

```sh
python scripts/workstation.py validate --json
python -m unittest discover -s tests -v
node --test tests/test_integrations_cards.mjs
```

完整执行证据以验收报告为准。源码锁、前端构建、离线功能、Windows 安装、账户业务分层记录；没有执行的项目保持待验。

## 接续开发

先读 [AGENTS.md](AGENTS.md)、本说明、最新工作日志和 Git 状态。本分支允许直接提交与推送。Token 只从仓库外读取；个人数据、上游构建目录、依赖与凭据不提交。初次打开仍可使用用户提供的 `work.py`：

```sh
python /path/to/work.py --repo ./ai-workstation open --branch work/ai-workstation --full --token-file /path/to/token.txt
```

当前检查点详见 `WORK_LOG.md`。请把确实发生的版本、测试、失败和下一步写进去，不将计划或样例结果记作用户真实环境已通过。

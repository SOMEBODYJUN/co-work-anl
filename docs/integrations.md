# 两个能力入口与快捷问答

更新桌宠请先读[菠萝之王 Windows 更新说明](pineapple-windows.md)，可单独安装。两个管理器在[初始化工作站](installation.md)后构建，共用一份 `D:\AIOS\workstation\catalogs\capabilities.json`。桌宠只连接用户选择的聊天接口。

| 入口 | 在哪里打开 | 这里做了什么 |
| --- | --- | --- |
| [HarnessKit 1.19.0](https://github.com/RealZST/HarnessKit/tree/1573269b3e572d3891db726ab53fcc6bba2384d7) | 桌面版左侧“个人能力库” | 在原有侧栏加一页，Rust 命令读取固定目录。保留原管理器的安装、更新、项目切换功能。浏览器服务器模式不提供此页。 |
| [Skill Dock 1.1.1](https://github.com/gjellerup1857/antigravity-skill-dock/tree/914e56617666b12a98cda1bd21b34da87297e9e6) | Antigravity 右侧“+” → Skill Dock → 顶部“个人能力库” | 在原 MCP App 加面板。新接口 `pp_catalog` 只供面板读取，无可选路径、程序名或其他参数。保留原插件的项目挂载、差异同步与钩子。 |
| 菠萝之王 0.1.2（[上游 0.1.1](https://github.com/LiYuuuuy/maodie-desktop-pet/tree/4ce34b1ca20b10f1b20a3955a742a1c5d3381e0c)） | 右击桌宠打开对话，齿轮进入设置 | 以菠萝的照片为原型，沿用 Rust、Tauri 2、React 和工作站的流式聊天。聊天只传文字，不接入 MCP、命令、文件或工作站目录。 |

## 构建与安装

准备 Python 3.10+、Git、Node.js 22.12+ 与 npm。桌宠还用 pnpm 10。构建桌面应用需要当前稳定版 Rust 和 [Tauri 2 平台依赖](https://v2.tauri.app/start/prerequisites/)，Windows 需要 MSVC C++ 构建工具、Windows SDK 与 WebView2。HarnessKit 使用 Cargo 的 Tauri CLI 2，缺少时执行 `cargo install tauri-cli --version "^2" --locked`。桌宠由项目的 pnpm 依赖提供 CLI。

桌宠从源码升级时，在新解压的仓库根目录执行 `.\scripts\pineapple-windows.ps1 -Build`。脚本在 `D:\maodie-dog-build` 下新建独立目录，将 `integrations/patches/maodie.patch` 与 `integrations/pineapple` 应用到锁定的上游，再构建和安装。原来的配置标识 `com.maodie.personal-proxy` 保持不变。跨产品名升级请勿直接双击安装包。

两个能力面板使用以下 PowerShell 命令。替换实际 Python 路径和自定义根目录，保持工作站目录固定。GitHub ZIP 解压后先按安装文档初始化，无需为本仓库创建 Git 历史。

```powershell
$Python = "C:\Python314\python.exe"
$Adapter = "D:\AIOS\workstation\integrations\prepare.py"
$Packages = "D:\Tools\packages"
$Desktop = Join-Path $Packages "desktop"
$PP = "D:\Tools\bin\pp.cmd"

& $PP fetch skill-dock
& $PP fetch harnesskit

& $Python -I -X utf8 $Adapter skill-dock --sources $Packages --dest $Desktop --build frontend --install-dock
& $Python -I -X utf8 $Adapter harnesskit --sources $Packages --dest $Desktop --build native
```

两条构建命令可以分别执行。在 `D:\Tools\packages\desktop\<id>` 下生成独立副本，应用补丁并安装锁定依赖。省略 `--sources` 时会从 GitHub 获取上游。可用 `--tools-root` 改工具根目录，或用 `--dest` 直接指定副本的父目录。非默认部署可用 `--workstation` 指向含 `catalogs` 的目录。脚本默认使用自身所在的工作站包。

- **Skill Dock** 的 `--install-dock` 会把构建结果放到当前用户的 `%USERPROFILE%\.gemini\config\plugins\skill-dock`。脚本保留已有插件，发现同名目录就停止。升级前退出宿主并把原插件备份到插件目录之外。需要先审阅时去掉该选项，检查 `plugin.json`、`mcp_config.json` 和 `hooks.json`。安装后重新加载插件，在宿主中启用。MCP 服务绑定本机 Node，原生钩子仍需要宿主能找到 `node`。不修改 Antigravity 可执行文件或内置规则。
- **HarnessKit** 的 Windows 安装包位于 `desktop\harnesskit\target\release\bundle`。HarnessKit 本机构建关闭上游更新签名产物，保留上游应用标识。已有安装请先备份，直接升级为上游发行版会丢失此页。
- **仅测试前端** 可以用 `--build frontend`。两个桌面项目都需要 `--build native` 才能验证原生窗口、凭据和拖放。只准备源码时，Skill Dock 上游自带的 `dist` 仍是旧版，务必完成构建。
- **重复运行** 会检查已处理提交、补丁、生成文件和本地编辑。上游变更、适配代码变更或工作站移动后，选择新的 `--dest` 重新构建，保留原副本供回滚。单独更新能力卡片只需在两个入口分别点“刷新”。

## 怎样引用和维护能力

1. 可按类型和用途组合筛选，也可输入中文名称、标签或子动作。展开卡片查看路径、调用说明和子动作。
2. 把“拖拽 / 复制引用”拖到接收文本的输入框。内容是可核对的名称、标识、路径和指令。子动作使用原始提示词。面板不会执行卡片里的命令。若宿主不接受 `text/plain`，点击复制，剪贴板受限时手动复制。Skill Dock 在宿主提供 `updateModelContext` 时还可“附到对话”，这会向宿主传递引用文本，使用前检查其中的本机路径。
3. “添加与更新”可生成 PowerShell 命令。选择带 `SKILL.md` 的文件夹，填绝对路径。中文名称可另外填 `pp-my-study` 等未使用的英文标识；`pp-study` 已由内置学习入口占用。要更新已有卡片，先展开并复制卡片 JSON，保存为自己的文件，修改后选择“更新卡片 JSON”。核对命令后在本机执行，随后刷新。若 `python` 不在 PATH，把生成命令开头换为 `& $Python`。
4. 卡片“复制获取源码命令”只会生成对应上游的获取指令。它不会安装软件。两个管理器各自的原生项目副本、开关、搜索索引仍由原产品维护。需要复制共享 Skill 到指定项目时，使用 `scripts\registry.py sync` 并先确认目标目录。

## 桌宠首用

轻点菠萝通常会得到一次歪头回应，偶尔会短叫。原地按住半秒再松手，它会开心地摇尾巴。按住移动可拖动。启用随机行为时，菠萝会坐着、散步或趴下休息。关闭随机行为可让它留在原地。

设置中填写可信服务的 HTTPS Base URL、模型名和 API Key，先保存，再测试。地址应为服务根路径，例如 `https://example.com/v1`，不含查询串或密钥。测试访问 `/models`，对话使用 OpenAI 兼容的 `/chat/completions` 流式接口。有些兼容服务没有模型列表接口，请按供应商说明核对。接口调用可能计费。

接口和模型默认留空，API Key 由系统凭据存储按完整接口地址分别保管，与原版桌宠的凭据隔离。修改地址会清空尚未保存的密钥输入。更换地址前先在旧地址下清除不再使用的 Key。清除凭据不会撤销服务商的 API Key。测试和对话均不跟随 HTTP 重定向，遇到 3xx 时请向服务商确认最终的 HTTPS 地址。

默认不保存聊天历史。开启“保存最近一次会话”后，桌宠会在本机存储最近的聊天文字，重新启动时只会恢复与当前接口地址完全匹配的记录。切换地址会停止旧请求并清空会话。停止、服务报错或输出长度受限时会保留已经显示的文字，不会把未完成的助手回答放进下一次请求。流式接口需要发送 `[DONE]` 结束标记，连接提前关闭时会提示回答可能不完整。停止无法撤回已发出的请求或取消已产生的费用。

## 验收与回退

| 检查项 | 通过条件 |
| --- | --- |
| 同一份能力库 | 导入临时 Skill，两个面板刷新后都能按用途找到它。更新一个子动作，再刷新，两个入口复制的内容一致。 |
| 拖放与权限 | 在记事本及宿主输入框分别试拖。拒收时能复制。仅在宿主支持时出现“附到对话”。未主动发送前不调用模型。 |
| 快捷问答 | 未配置时引导设置。用自己的服务验证中文流、停止、清空。拖一个无关的测试文件到桌宠后原文件保持原位。 |
| 回退 | 关闭应用，在宿主停用插件并恢复备份。桌面应用可卸载适配版、恢复原版。保留共享目录与个人资料。 |

在仓库根目录运行 `python -m unittest discover -s tests -p "test_integrations*.py"` 和 `node --test tests/test_integrations_cards.mjs`。构建两个管理器后，可运行 `node tests/test_integrations_ui.mjs "D:\Tools\packages\desktop"`，用临时用户目录启动本地 Skill Dock 服务，核对二者绑定的工作站及组件，模拟检索、刷新和拖出子动作。测试不会改写真实目录。

可在两个管理器副本内分别运行 `npm test`。在桌宠副本运行 `pnpm test`、`pnpm lint`，检查历史隔离、重启和未完成回答的处理。在桌宠的 `src-tauri` 内运行 `cargo test --locked`，检查凭据标识、拒绝重定向、取消、分段中文、服务报错和截断。原生测试用本机回环端口模拟重定向，无需模型账户。Windows 实机、宿主版本、系统钥匙串和用户接口需单独验收。

## 修改与授权

补丁位于 `integrations/patches/`，共享卡片组件位于 `integrations/shared/`。上表三个链接锁定对应提交。仓库附带 [HarnessKit Apache 2.0](../integrations/HarnessKit-LICENSE.txt)、[Skill Dock MIT](../integrations/Skill-Dock-LICENSE.txt) 与 [桌宠代码 MIT](../integrations/Maodie-LICENSE.txt) 原文。HarnessKit 的图标和角色美术、桌宠原始参考图及衍生动画另有权利限制。本仓库不打包这些素材及含素材的安装程序，使用或分发前须自行核实授权。

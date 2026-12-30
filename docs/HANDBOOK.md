# Personal Proxy 日常使用手册

## 第一次打开

生活事务从 **Hermes** 开始，工程、科研和长任务在 **Antigravity** 的对应项目进行。只想快速问一句就用桌宠。外部查看能力来源与版本用 **HarnessKit**，项目里临时挑几项能力用 **Skill Dock**。

以下操作在 [首次部署](installation.md) 完成后进行。打开 PowerShell，在同一个窗口执行。若安装时换过根目录或 Python 路径，先调整下列变量。

```powershell
$Python = 'C:\Python314\python.exe'
$Root = 'D:\AIOS\workstation'
$PP = 'D:\Tools\bin\pp.cmd'
$Personal = 'D:\Personal'
Set-Location -LiteralPath $Root
& $Python -I -X utf8 scripts/workstation.py validate --json
& $PP doctor
& $PP plan --profile core
```

`validate` 检查来源、配方和卡片引用，`doctor` 查看可用程序，`plan` 列出实际入口与验收条件。缺少某个选装工具时，只处理当前任务需要的那项。`& $PP plan --profile all` 可查看所有工作站。

下文的配方编号可用 `& $PP run-recipe <编号>` 预览。检查 `supported`、`missing`、`cwd` 和 `commands`，确认后追加 `--apply`。执行配方需要 Git。四个以 `-env` 结尾的配方还需要 `uv`，由它为各站创建独立的 Python 3.11 环境，首次运行可能下载解释器和依赖。运行成功后仍需核对站点的本机验收条件。

例如，在两个面板搜索“晨报”，展开“信息站”，选择“核验订阅”或“生成晨报”，把引用拖到宿主输入框。若拖入无效，使用复制。**拖入只传递说明与路径**，在发送前检查其中的个人信息。是否能执行取决于宿主、已安装程序和授权。

## 资料放在哪里

| 位置 | 放什么 | 使用规则 |
| --- | --- | --- |
| GitHub 检出目录 | 发布工程、更新和公共测试 | 不在此导入个人 Skill、运行记录或凭据 |
| `D:\AIOS\workstation` | 已部署程序、`catalogs\capabilities.json` 和 `skills` | 两个面板及本机 MCP 使用这里的目录，升级前备份个人改动 |
| `D:\AIOS\skills` | 初始化部署的共享技能副本 | 导入新的私人 Skill 后不会自动复制到所有宿主 |
| `D:\AIOS\state\<源码 ID>` | 站点配置、虚拟环境、账本和运行结果 | 不与 Git 源码混放，联系簿数据另在 Docker 卷 |
| `D:\Tools\packages` | 锁定上游源码及桌面改造副本 | 不把用户资料放进程序目录 |
| `D:\Personal\Inbox` | 本人选中的单文件导入草稿 | 校对后另存至对应资料库，原件保留 |
| `D:\Personal\Cognition` | 知识笔记和个人观点 | 遵守当前库的属性、标签与链接约定 |
| `D:\Personal\Study`、`Projects`、`Library` | 课程、自习、具体项目、书籍和资料 | 以当前项目为工作边界 |
| `D:\Personal\Life` | 健康、财务、设备与生活记录 | 限本人访问，不随外部提问自动上传 |

## 工作站入口对照

表格按[站点清单](../catalogs/stations.json)整理。能力编号供搜索或 MCP 的 `get_skill` 使用，未在宿主加载时不能直接当作斜杠命令。各站能做什么、需要哪些本机条件，可点编号查看。

| 工作站 | 人工入口 | AI 入口及范围 | 能力编号 |
| --- | --- | --- | --- |
| 贾维斯 | 官方 Hermes Desktop → Settings → Providers → Accounts | hermes doctor 后核对 hermes tools 与模型授权。 | [pp-hermes](../skills/pp-hermes/SKILL.md) |
| Antigravity | [官方入口](https://antigravity.google/) | 从工作项目启动 agy，按项目载入能力。 | [pp-antigravity](../skills/pp-antigravity/SKILL.md) |
| HarnessKit 外部管理 | HarnessKit 桌面版 → Agent Paths | 外部审计、来源和更新管理，按当前客户端能力写入。 | [pp-harnesskit](../skills/pp-harnesskit/SKILL.md) |
| Skill Dock 内部面板 | Antigravity 侧栏 → Skill Dock | 用 /skill-dock 检查分层、项目开关及回写差异。 | [pp-skill-dock](../skills/pp-skill-dock/SKILL.md) |
| 桌面快捷问答 | 右键桌宠 → 聊天 → 设置 | 独立 HTTPS Chat Completions 流式接口，无执行权限。 | [pp-maodie](../skills/pp-maodie/SKILL.md) |
| 信息站 | 本地查看 TrendRadar output 下报告，订阅地址由本人维护。 | 同机向 RSSHub 请求经核验的路由，再由 TrendRadar 读取订阅。 | [pp-information](../skills/pp-information/SKILL.md) |
| Obsidian 笔记 | [官方入口](https://obsidian.md/download) | 通过官方插件读取指定库的副本，校订时先展示差异。 | [pp-obsidian](../skills/pp-obsidian/SKILL.md) |
| NotebookLM | [官方入口](https://notebooklm.google.com/) | 使用本人已选材料在官方界面做来源问答。 | [pp-notebooklm](../skills/pp-notebooklm/SKILL.md) |
| Gemini Live | [官方入口](https://gemini.google.com/) | 实时口语与多模态问答使用官方 Live 入口，以本账户端侧功能为准。 | [pp-gemini-live](../skills/pp-gemini-live/SKILL.md) |
| 记账 | 本地 Bookkeeping Dashboard | 本地 CLI 读取标准账单副本，避免将原始流水送入模型。 | [pp-bookkeeping](../skills/pp-bookkeeping/SKILL.md) |
| Office 文件 | 在工作文件副本上预览编辑结果。 | officecli 使用本地文件路径，仅操作工作副本。 | [pp-officecli](../skills/pp-officecli/SKILL.md) |
| 家庭与联系人 | [本机界面](http://127.0.0.1:8065) | 先读取本机 /docs/api 与 /docs/mcp，按最小权限接入。 | [pp-monica](../skills/pp-monica/SKILL.md) |
| 科研技能 | 在能力库选择所需的研究技能。 | 仅挂载当前项目需要的 SKILL.md 和对应依赖。 | [pp-orchestra](../skills/pp-orchestra/SKILL.md) |
| 量化研究 | 隔离环境中的研究笔记本 | 使用 pyqlib 和合法本地样本做离线回测。 | [pp-qlib](../skills/pp-qlib/SKILL.md) |
| 艺术工作站 | [官方入口](https://labs.google/fx/tools/flow) | 优先使用已有官方权益。GenMedia 仅准备本地清单。 | [pp-genmedia](../skills/pp-genmedia/SKILL.md) |
| Linux 服务器 | [官方入口](https://1panel.cn/) | 仅利用用户指定的服务器及其已授权面板。 | [pp-1panel](../skills/pp-1panel/SKILL.md) |
| Gemini Agent | [官方入口](https://gemini.google.com/) | 仅使用个人账户已开放的原生功能，不能假定能控制本机。 | [pp-gemini-agent](../skills/pp-gemini-agent/SKILL.md) |
| Google Workspace | [官方入口](https://developers.google.com/workspace/guides/workspace-cli) | 用官方 gwscli 逐项授权 Tasks、Calendar、Drive、Gmail。 | [pp-workspace](../skills/pp-workspace/SKILL.md) |
| 微信 | 微信官方客户端 | 只处理主动导出或官方授权的内容，发送前预览确认。 | [pp-wechat](../skills/pp-wechat/SKILL.md) |
| Colab | [官方入口](https://colab.research.google.com/) | 仅将已选项目和公开样本带入笔记本。 | [pp-colab](../skills/pp-colab/SKILL.md) |
| 数据分析 | 本地分析 Notebook 与 DuckDB 查询 | 使用隔离 Python 环境读取获准的本地表。 | [pp-data](../skills/pp-data/SKILL.md) |
| 文档转换与 PDF | PDF4QT 编辑器 | Pandoc 转换副本，核对公式、脚注、目录。 | [pp-documents](../skills/pp-documents/SKILL.md) |
| 数学公式识别 | 本地 PP-FormulaNet 或 https://console.cloud.google.com/ai/document-ai | 清晰公式交本地流水线，语义和手写图示交授权多模态入口。 | [pp-math-ocr](../skills/pp-math-ocr/SKILL.md) |
| 专业绘图 | draw.io 编辑器与 AntV | 在专业项目中选用图表与可编辑图源。 | [pp-graphics](../skills/pp-graphics/SKILL.md) |
| 网站运营 | 按项目选择运营子技能。 | 先做本地草稿与 SEO 检查，不自动发布。 | [pp-web](../skills/pp-web/SKILL.md) |
| 互联网下载 | Gopeed 桌面版 | 只使用已授权的公开链接或用户指定下载地址。 | [pp-downloads](../skills/pp-downloads/SKILL.md) |
| 局域网直传 | LocalSend 电脑和移动客户端 | 先确认设备身份再发起传输。 | [pp-transfer](../skills/pp-transfer/SKILL.md) |
| 跨网与云盘传输 | Rclone 配置与传输进度 | 首次仅用 rclone copy --dry-run，核对远端与目标目录。 | [pp-cloud-files](../skills/pp-cloud-files/SKILL.md) |
| 跨设备剪贴板 | SyncClipboard 设置 | 仅在已授权终端间使用，不同步口令、令牌或验证码。 | [pp-clipboard](../skills/pp-clipboard/SKILL.md) |
| 电脑操作 | 在测试桌面检查实际驱动及权限。 | 简单任务先用接口，界面交互仅覆盖已指定窗口。 | [pp-desktop-control](../skills/pp-desktop-control/SKILL.md) |
| 手机操作 | 手机确认 USB 调试后使用 scrcpy。 | adb devices 只读核对，再按需挂载 Mobile MCP。 | [pp-android](../skills/pp-android/SKILL.md) |
| 能力发现 | 通过共享库查找现有工具。 | 先用 find-skills 或 hf-discover 做外部发现，不自动安装。 | [pp-discovery](../skills/pp-discovery/SKILL.md) |
| 意图与执行边界 | 人工预览目标、范围、限制和完成条件。 | 用原话映射和后续短修正复核产物，按需审阅 Goal 与 Watchdog。 | [pp-intent](../skills/pp-intent/SKILL.md) |
| 专业开发与评估 | 项目内选择设计、构建与评估工具。 | 按需挂载官方 Skills，以合成样本做质量回归。 | [pp-engineering](../skills/pp-engineering/SKILL.md) |

另有七张跨站卡片，分别是 [健康](../skills/pp-health/SKILL.md)、[个人认知](../skills/pp-cognition/SKILL.md)、[自有学习方法](../skills/pp-study/SKILL.md)、[专业搜索](../skills/pp-research/SKILL.md)、[资源与额度](../skills/pp-resources/SKILL.md)、[日常与校园](../skills/pp-life/SKILL.md) 和 [手册查询](../skills/pp-handbook/SKILL.md)。

## 让宿主找到这些能力

先看连接方案。以下两条不会改宿主配置。

```powershell
& $Python -I -X utf8 scripts/connect.py --host hermes
& $Python -I -X utf8 scripts/connect.py --host antigravity
```

- Hermes 使用自带配置。核对第一条返回的 `argv`，在已登录 Hermes CLI 的终端重新运行第一条并加 `--apply`，按原生提示选择工具。不要向它传 JSON 配置路径。
- Antigravity 从宿主设置确认实际使用的 MCP JSON 配置文件并先备份。运行下面的预览，只在确认目标、Python 路径和已有服务名无误后才追加 `--apply`。配置路径不明时保留预览结果，不猜文件地址。

```powershell
$McpFile = Read-Host '输入 Antigravity 当前 MCP JSON 的完整路径'
& $Python -I -X utf8 scripts/connect.py --host antigravity --config $McpFile
```

重新加载后让宿主“先用 find_skills 搜索晨报，再用 get_skill 查看 pp-information，仅说明空源时的行为”。看到对应子动作即可验证读取。工具名还包括 `list_stations` 和 `workflow_template`，这四个工具只读目录与说明。外部程序的真实执行需要宿主另有相应工具和授权。

## 独立导入自己的学习 Skill

1. 在本人电脑上选定含 `SKILL.md` 和配套文件的原目录，剔除凭据、私人历史与其他无关内容。下面第一条导入命令会写入部署副本，不修改原件。
2. 用未占用的英文小写标识。查询返回卡片后，核对导入前后的正文和附件，两个管理面板刷新后应可搜索到。
3. 使用方法和学习客户端由你决定。没有 Skill 接口的客户端可自行使用其中的说明。只在需要接入特定宿主时才同步。

```powershell
$Study = Read-Host '输入已有学习 Skill 目录'
& $Python -I -X utf8 scripts/registry.py import-skill $Study --id my-study
& $Python -I -X utf8 scripts/registry.py search 'my-study'
& $Python -I -X utf8 scripts/registry.py export --format markdown
```

`register <卡片文件>` 用于登记已有工具的 JSON 说明。更新同名卡前保存原卡，确认后才加 `--replace`。`sync --target hermes --dest <目录>` 或 `sync --target antigravity --dest <目录>` 会复制目录内符合条件的**全部技能**，有写入行为。先在空目录核对范围和冲突；仅需一项时可在相应面板选择那一项。含私人技能时不把目录或导出文件提交到发布仓。

## 六条常用流程

### 1. 我选源，信息站出报告

1. 预览 `& $PP run-recipe trendradar-prepare`，再加 `--apply` 创建缺失的配置。编辑 `D:\AIOS\state\trendradar\config\config.yaml` 中的 `rss.feeds`，每条填 `id`、`name`、`url`。在同目录 `frequency_words.txt` 写自己关注的关键词。留空时不按词过滤，默认仍有一天的新鲜度限制。
2. 优先使用站点直接提供的 RSS。只有转换路由需要 RSSHub。使用 Docker Compose 时，容器内访问 `http://rsshub:1200/<路由>`，Windows 浏览器检查 `http://127.0.0.1:1200/healthz`。
3. 确定有 Docker Compose v2 并核对[配方](upstreams.md)后，按需执行下列命令。报告时区默认 `America/Los_Angeles`，只影响报告与容器。可以在当前终端设置 `$env:PP_REPORT_TZ` 覆盖。

```powershell
& $PP run-recipe rsshub-up --apply
& $PP run-recipe trendradar-once --apply
& $PP run-recipe information-stop --apply
```

阅读 `D:\AIOS\state\trendradar\output\html\latest\daily.html`，先核对日期、订阅源和链接，再在卡片选择“生成晨报”。明确区分无新增、抓取失败和筛选排除。配置默认不调用模型或推送，不启动持续任务。

### 2. 保留原意地整理笔记

1. 选定要整理的文件与主库的笔记规范，先在副本中调用 `pp-obsidian` 的“校订表达”，把错字、术语疑点和风格建议分开。保护公式、代码、链接、引文和原有疑问。
2. 使用“组织页面”处理结构，再让 `pp-cognition` 按原文位置串联观点。打开 Obsidian 检查链接和实际预览，逐项采纳修改。Linter 负责格式，Easy Typing 负责输入体验。
3. 如果中途改口，例如“只看周二”，把它作为补充原话记录，只替代日期要求。下面示例创建一份新记录，展示如何保持“保留公式”继续生效。`verify` 在没有步骤证据时应返回未完成。

```powershell
$Log = Join-Path $Personal ("Inbox\notes-" + [guid]::NewGuid().ToString() + ".json")
$Ledger = @('-I', '-X', 'utf8', 'scripts/workflows.py', '--file', $Log)
& $Python @Ledger init --title '整理笔记' --text '只整理周一和周二的笔记，保留公式'
& $Python @Ledger requirement --message M1 --quote '周一和周二' --meaning '整理这两天的笔记'
& $Python @Ledger requirement --message M1 --quote '保留公式' --meaning '公式保持原样'
& $Python @Ledger amend --text '只看周二'
& $Python @Ledger requirement --message M2 --quote '只看周二' --meaning '范围收窄为周二' --supersedes R1
& $Python @Ledger step --title '比对周二原稿和整理稿' --requires R2 R3
& $Python @Ledger verify
```

实际核对后用 `& $Python @Ledger record --help` 查看证据录入参数。记录原稿与整理稿的路径、检查方法和真实结果，再次验证。账本检查关联和版本，语义仍需按原句核对。

### 3. 把微信导出内容变成可回查的资料

只选择本人明确提供的文章、文本、收藏或视频文件。授权渠道没有导出能力时，可使用自行整理的合法副本。导入器一次接收一个文件，不接收应用数据库和密钥。

```powershell
$Selection = Read-Host '输入这次导出文件的完整路径'
& $Python -I -X utf8 scripts/inbox.py $Selection --kind wechat --dest (Join-Path $Personal 'Inbox\WeChat')
```

输出目录内含原件 `raw`、草稿 `note.md` 和清单 `manifest.json`。能提取文本时另有 `extracted.txt`。`duplicate` 表示已有相同记录，`conflict` 表示已有内容发生变化，先比较再决定，不覆盖人工修改。让 `pp-wechat` 提取事实、观点和待办，涉及视频时先确认有权交给多模态入口。仅有标题或链接时不能声称看过视频。对外回复先给草稿。

### 4. 识别教材公式和手写推导

1. 对清晰公式先截取一小块，保留原页码与原图。用 `& $PP run-recipe paddleocr-env` 预览，确认下载和磁盘占用后加 `--apply`。首次识别还需要获取模型。
2. 在该站的独立环境按[上游公式识别示例](https://www.paddleocr.ai/latest/en/version3.x/pipeline_usage/formula_recognition.html)试一页。给 `pp-math-ocr` 选择“识别公式”，按原图逐符号核对 LaTeX 的正负号、上下标、根号范围和矩阵维度。
3. 批注、箭头和推导关系选择“理解手写图示”。只提交可上传的区域，要求把原文转写、图形关系和模型推断分开。使用 Google Document AI Math OCR 前另查地区、处理价格和数据权限。无法确定的符号标上页码和待核项，不擅自补全。

对于已裁切的单个印刷公式，可用[官方单公式模块](https://www.paddleocr.ai/latest/en/version3.x/module_usage/formula_recognition.html)。以下示例从本地文件读取，不接收网址。首次运行会下载模型，先用公开样本。查看输出 JSON 中的 `rec_formula`。预览渲染另需 LaTeX 环境。

```powershell
$OCR = 'D:\AIOS\state\paddleocr\venv\Scripts\paddleocr.exe'
$Crop = Get-Item -LiteralPath (Read-Host '输入已裁切的公式图片路径') -ErrorAction Stop
$Result = Join-Path $Personal ("Inbox\formula-" + [guid]::NewGuid().ToString())
if ($Crop -is [System.IO.FileInfo]) {
    & $OCR formula_recognition --input $Crop.FullName --model_name PP-FormulaNet_plus-S --device cpu --cpu_threads 2 --save_path $Result
}
```

### 5. 在本地与 Colab 之间复现实验

1. 先读当前研究项目的说明和历史。用 `& $PP run-recipe orchestra-check` 预览，确认后执行 `& $PP run-recipe orchestra-check --apply`，获取固定版本并检查选题与论文写作两个目录的 `SKILL.md` 是否在版本库中。此步骤不会自动安装技能，只选择这次需要的子目录，项目独立保存输入、代码及实验结果。
2. 表格质量检查先用 `duckdb-env`，探索图形用 `pygwalker-env`，量化实验才用 `qlib-env`。这些是可预览的配方编号。各有独立环境，避免同时启动大型任务。
3. 选 `pp-colab` 的“整理笔记本”，检查数据许可、路径和密钥。仅转移所需文件，以短 CPU 会话和脱敏样本复现。GPU、付费计算或额外存储需要先核实预算。下载并核对结果后结束会话。
4. 保存数据来源、配置、依赖版本、随机种子、命令、误差和失败记录。用 `pp-orchestra` 复核主张与实验是否匹配，附上可重现的文件位置。

### 6. 分开处理健康、家庭和财务

- **健康**。从[小米官方入口](https://www.mi.com/sg/support/article/KA-11566/)取得本人数据。对明确选中的导出文件使用上述收件命令，把 `--kind` 换成 `health` 并将目标改为 `D:\Personal\Life\Health\Inbox`。先检查单位与缺失值。检索医学证据只用去身份化问题，标注研究人群、适用条件和原始出处。
- **家庭**。先确认 Docker 使用本机引擎。全新 Monica 才使用 `monica-init`，它在创建密钥前会查询同名卷。已有数据先恢复匹配的密钥与卷。`monica-up` 启动后访问 `http://127.0.0.1:8065`，先用虚构联系人测试。用完运行 `monica-stop`，按[备份说明](upstreams.md)保留密钥和数据。
- **财务**。收件草稿不会自动写入账本。用下方命令处理一份已核对的标准 CSV。上游 `import-check`、查询与看板可能初始化或迁移数据库，仅在可丢弃的备份副本上运行。
- **日常事务**。`pp-life` 可按当地官方入口核对餐饮会员、出行、物流与学校通知。地点、时段、有效期与价格以本人授权页面为准。付款、发送和正式提交须有明确授权。

#### 在隔离账本试一次导入

先用虚构数据。标准 CSV 必需列为 `transaction_time,type,amount,account`。时间使用 `YYYY-MM-DD HH:MM:SS`，金额使用最多两位小数的正数，收支方向写在 `type`。可选列为 `category_level1,category_level2,category,currency,transaction_object,target_account,participant,note`，转账另填 `target_account`。为避免同义列悄悄覆盖，不接受 `date` 等别名或其他列；把原交易号保存在 `note`，另保留原始导出文件核对跨文件重叠。

缺失币种按 CNY 处理；账户币种必须一致。上游往来款只按人民币汇总，因此借入、借出、收款、还款仅接受 CNY，已有外币借贷也会阻断相关汇总，不自动换汇。余额修正请在单独核对后通过上游功能处理。

```powershell
$Demo = Join-Path $Personal ("Life\Finance\trial-" + [guid]::NewGuid().ToString())
& $PP run-recipe bookkeeping-init --state-root $Demo --apply
if ($LASTEXITCODE -ne 0) { throw '账本初始化失败' }
$Book = Join-Path $Demo 'Tools\packages\bookkeeping\scripts\bookkeeping.py'
$Trial = Join-Path $Demo 'AIOS\state\bookkeeping\bookkeeping.db'
$Csv = Read-Host '输入已整理的标准 CSV 路径'
$ImportArgs = @('-I', '-X', 'utf8', 'scripts/bookkeeping_import.py', $Csv, '--script', $Book, '--db', $Trial)
$Preview = & $Python @ImportArgs | ConvertFrom-Json
$Preview
```

`preview` 表示在内存副本中试算，`written` 为 0。`confirmed` 是已确认笔数，`pending` 是已入账但待分类的笔数，`unconfirmed` 包含对方账户尚未核实的转账，这些交易暂不影响余额。只在目标正确、已有备份、核实跨文件重叠并确定要入账后，单独执行以下命令。写入必须带本次预检的 `--expect-sha256`；内容变化会拒绝提交。

```powershell
if ($Preview.status -eq 'preview' -and $Preview.sha256) {
    & $Python @ImportArgs --apply --expect-sha256 $Preview.sha256
}
```

同一账本对文件内容保存 SHA-256 回执。原样重放或仅改文件名会得到 `duplicate`，写入零笔。改动内容、编码或换行都会产生新摘要。不同文件间不自动合并，导入前按原交易号和实际业务逐笔排除重叠。避免同一账本混用上游 `import` 命令，它会按时间与金额等条件自动删除候选，未确认的转账又可能重复。

需要查看临时库时，运行 `& $Python -I -X utf8 $Book --db $Trial dashboard --host 127.0.0.1 --port 8765`，访问[本地看板](http://127.0.0.1:8765)，结束时按 Ctrl+C。预检和写入前都先正常关闭所有使用账本的程序并备份；发现 `-wal`、`-shm` 或 `-journal` 文件时脚本停止，不要手工删除这些事务文件。用 `& $PP run-recipe bookkeeping-init --apply` 只新建缺失账本，已有非空文件保留原样。把 `$Book` 和 `$Trial` 分别改成实际锁定脚本与账本路径，默认是 `D:\Tools\packages\bookkeeping\scripts\bookkeeping.py` 与 `D:\AIOS\state\bookkeeping\bookkeeping.db`，重新生成 `$ImportArgs` 并预览。

旧库已有账户或流水且缺少回执时会拒绝导入。保留旧库和备份，按首段命令创建独立根目录，用互不重叠的原始标准 CSV 逐份重建，逐笔复核未确认交易及余额。无法重建时继续保留旧库，不手工伪造回执。

## 资源与计费仅在需要时查询

```powershell
& $Python -I -X utf8 scripts/resources.py antigravity
& $Python -I -X utf8 scripts/resources.py billing-accounts
& $Python -I -X utf8 scripts/resources.py drive --remote 'drive:'
```

以上是查询预览。可选提供方还有 `projects` 与 `colab`。[官方 Colab CLI](https://github.com/googlecolab/google-colab-cli) 只支持 Linux 与 macOS。Windows 原生使用 Colab 网页，或在已配置的 WSL2 Linux 内运行 `colab usage`。[Antigravity 用量命令](https://antigravity.google/docs/cli/commands/usage/) 不能用于 Gemini API Key 登录。把 `drive:` 换成已配置的 Rclone 远端名。确认登录、工具版本与输出位置后，**只给需要查询的那一条追加 `--refresh`**。每次查询后进程退出。成功结果默认写到部署目录 `.local\resources\<提供方>.json`，包含原始返回，需保护文件权限。可以用 `--output` 指定另一处私有位置。失败时检查上次成功时间，不把旧数据当成实时余额。

账单账号列表只能确认可见账号。Cloud 赠金、Gemini API 抵扣、Ultra 第三方试点额度、Antigravity 使用量、Colab 计算单元和 Flow 积分各自核实。官方页面没有公开数值时标为未知。详情见[授权、隐私与计费边界](upstreams.md)。不要从其他客户端借用令牌或在额度不足时自动转付费通道。

## 第一次实机验收

| 验收对象 | 可以记录为通过的证据 |
| --- | --- |
| 目录与两个入口 | 用一份无敏感信息的测试 Skill 导入，两个面板刷新后都能复制相同动作，MCP 返回相同正文 |
| 宿主与桌宠 | 实机看到登录范围；非敏感对话可中止和清空；拖放普通测试文件后原件仍在原处 |
| 信息站 | 空源没有订阅默认平台，加入本人选定的一条源后能看到当次报告、标题、链接和正确时区 |
| 资料与学习 | 重新导入同一文件能识别重复，编辑后再次导入保留人工修改。自有学习方法正文可核对 |
| 设备与云服务 | 真机确认配对、权限撤销与只读查询结果，快照显示真实时间和来源，查询正常退出 |
| 数据与备份 | 测试记录能恢复，导入前后余额可复算，实验可在独立会话用同一数据和参数复现 |

保留日期、所用版本、操作、结果与脱敏证据位置。遇到问题先运行 `& $PP doctor` 和对应配方预览，核对缺失工具、平台、网络和授权。未执行的项保留待验状态，发布仓只收录可公开复现的结果。

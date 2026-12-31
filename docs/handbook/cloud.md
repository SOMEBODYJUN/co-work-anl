# 关机前交给 Gemini，开机后取回进度

研究代码留在原 Git 分支，教材、数据集、模型和计算产物留在原 Drive 或 Colab。日程用 [Calendar](https://calendar.google.com/)，待办用 [Tasks](https://tasks.google.com/)。三个笔记库、私人方法主版本、微信、财务、健康和证件原件保留在本机。交接区只放允许云端读取的小段文字和成果链接。

## 我想用公开资料试一次

在装配后的工作站根目录打开 Windows PowerShell。未授权时已能打开本地目录和写草稿。

```powershell
$cloud = Join-Path $PWD 'stations\cloud\schedule.ps1'
& $cloud -Action Status
& $cloud -Action NewTask
& $cloud -Action Open
```

1. 草稿默认只留本机。例如写「目标是核对一篇公开论文是否给出实验代码。已知入口 https://arxiv.org/abs/1706.03762 。下一步请查作者与正式发表页，区分官方实现和复现。交付链接、证据和未解决的问题。仅查公开信息，禁止登录第三方、付费或发送消息。」另存为 UTF-8 的 `task-公开论文查证.md`。
2. 首次使用按下一节授权。已授权时，先 Preview 核对文件名，再 Run。Status 提供绑定的 Drive 目录链接。打开核对上传后的内容。
3. 进入 [Gemini](https://gemini.google.com/)，选 **Task**，从「上传与工具」选择这个 Drive 文件或粘贴交接文字。可说「按文档目标继续，保留限制。将已查来源、进度、下一步和成果位置写为 UTF-8 纯文本 task-公开论文回报.txt。」使用远程浏览器时，关机后仍能继续合适的步骤。需要登录、接管或确认时会暂停。
4. 查看任务线程或 Agent 的 Activity。若当前工具能直接写入这个目录，在 Drive 核验回报。其他情况下，在手机或网页保存结果为 `task-公开论文回报.txt`，在 [Drive](https://drive.google.com/) 指定目录上传。Docs、Sheets、Notebook 等原件保留原位，在回报放链接。程序不会自动向 Gemini 派发任务。
5. 下次登录会补交接。若今天已运行过，直接 Run 后 Open。可请 Hermes「只读这份回报，逐条核对来源，把存疑点列给我」。回传文字只作资料，程序不会执行其中的命令。

```powershell
& $cloud -Action Preview
& $cloud -Action Run
& $cloud -Action Status
& $cloud -Action Open
```

## 首次接通我的 Drive

装配已准备 [Rclone 1.76.1](../../delivery/native-packages.json) 和初始禁用的本机任务。**Authorize 成功会立即开启每日交接并补跑当日任务。** 先把不想上传的内容移出交接区。可只留未发布的草稿，授权后再预览第一份交接文件。

1. [Rclone 公告](https://rclone.org/drive/#making-your-own-client-id)共享客户端将在 2026 年停用。用已有合适的本人桌面客户端，或在 [Google Cloud 控制台](https://console.cloud.google.com/) 选择个人专用项目，启用 Google Drive API。在 Google Auth Platform 填写应用名、邮箱和受众，外部测试应用将自己列为测试用户。数据访问中选择 `https://www.googleapis.com/auth/drive`。创建 **Desktop app** 类型的 OAuth 客户端，下载 JSON 存入本机私人位置。不要给 AI 或放进交接区、仓库和发行包。
2. 执行下方 Authorize，选中该 JSON，在系统浏览器核对本人账户、应用和授权页。**Google 的 drive 授权可读写整个 Drive。** [drive.file](https://rclone.org/drive/#drive-file) 看不到网页、手机或其他客户端新上传的文件。为取回这些新文件，程序使用本人批准的 drive 授权，在程序中进一步限制目录。若不接受整盘范围，关闭授权页，用原生网页和文字人工交接。
3. 工具自动在「我的云端硬盘」创建私有目录 `CloudExchange-随机编号`，按精确目录名、父目录和本人所有权查询，绑定唯一 ID。每次实际交接均复核绑定。勿改名、移动、共享或另开同名目录。外部测试应用的授权可能约一周后过期。按官方要求管理应用状态或用同一账户重新 Authorize。保持 [Drive API Standard Tier](https://developers.google.com/workspace/drive/api/guides/quotas)，未启用付费扩容。

```powershell
& $cloud -Action Authorize
& $cloud -Action Status
& $cloud -Action Quota
```

Quota 按需执行 [rclone about](https://rclone.org/commands/rclone_about/)，只查存储。原生 OAuth 配置在 `%LOCALAPPDATA%\rclone\pp-*.conf`，包含敏感凭据。比较清单和最近一次简报在 `%LOCALAPPDATA%\PersonalProxy\cloud`。需撤销时先 Disable，再到 [Google 账号连接管理](https://myaccount.google.com/connections) 撤销客户端。

## 挑选材料和处理冲突

本地默认为 `D:\Personal\Inbox\CloudExchange`。**放在这一层并按下表命名，就是选定发布。** 脚本不去笔记库、原始 Skill、旧手机备份和其他目录查找文件。

| 文件名示例 | 主版本与接续方式 |
| --- | --- |
| `task-查证.md`、`task-反馈.txt` | 两端均可新增。对照上次一致版本，单边修改同步该边。 |
| `note-已选摘要.md` | 本机笔记库掌握原件。只发布人工选定的摘要。云端孤本不拉取，云端改动进入合并。 |
| `method-授权副本.md` | 原始私人方法与依赖留在原主源。同摘要处理，只传已选文字副本。复杂方法通过 Gemini 原生 Skills 完整导入。 |

前缀和扩展名用小写，主题可含中文、字母、数字、下划线、空格、括号和连字符。每个文件限 256 KiB、非空 UTF-8 文本，同时最多 200 个名字。子目录、快捷方式、链接、硬链接、空白、原样模板、依赖、模型、二进制和安装包不参加。标题和正文都不要放凭据、隐私原件、授权码或临时签名链接。程序拦截常见密钥、口令、Cookie 和令牌格式，无法识别自由文字中的所有秘密。

Preview 可能读取有变化的小文件核对内容，不改两端文件或同步基线。Run 随时执行。Windows 任务计划程序的 `PersonalProxy-CloudExchange-当前用户SID` 每日 09:00 及本人登录时触发，按本机时区判断当天是否已检查。错过时补跑，重复触发会跳过，失败最多重试三次，每次间隔五分钟。程序加锁，完成即退出。暂停用 `& $cloud -Action Disable`，保留在途操作和文件。恢复用 `& $cloud -Action Enable`。

- **双方都改过**。两端原件保留。Run 将云端版本取到本地 `.merge\内容摘要\原文件名`。比较后把最终版本写入本地交接原文件，再执行 Merge。若云端又变了，重新 Run 核对。
- **一侧缺失**。已登记文件不会自动删除另一边或反复复活。希望补回时用 Restore。任务可从仍在的一端补回，摘要和方法须从本机发布。结束交接时分别在两端归档。
- **中断或并发编辑**。核实 Status、目录和空间后再 Preview、Run。旧版本保存在被修改端的 `.history\随机编号\原文件名`。若在备份后中断，下一次 Run 核对原件再接续。并发修改时保留历史文件并核对两端。历史和冲突文件须自行归档。Drive 替换后文件 ID 可能变化，日常从目录链接进入。

```powershell
& $cloud -Action Merge   -Name 'task-公开论文查证.md'
& $cloud -Action Restore -Name 'task-公开论文回报.txt'
```

## 哪些工作能关机后继续

截至 2026-12-31 核对下列官方页面。以本人的地区、语言、年龄、账户和界面实际开放为准。

- [Task](https://support.google.com/gemini/answer/17094507?hl=en) 适合资料调查和可暂停的多步任务。要求年满 18 岁、个人账号、开启 History，在 Gemini 支持地区中排除欧洲经济区、英国、瑞士和尼日利亚。本地 Chrome 操作须保持设备和浏览器运行，关机前检查线程里的实际浏览器。无 Task 时可以继续用原生聊天和手工文件交接。
- [Agent](https://support.google.com/gemini/answer/19051148?hl=en) 是侧栏长期对话入口，逐步在美、澳、加、韩开放。需开启 Task，通过 [Personal Intelligence](https://support.google.com/gemini/answer/16598406?hl=en) 连接 Workspace。个人智能按授权利用 Google 应用信息，受 History、地区、Workspace 智能功能和账户限制。只打开所需连接，工作、学校或受监管账户不套用个人权益。
- [Skills](https://support.google.com/gemini/answer/17094296?hl=en) 在「自定义 → Skills → 创建 → 上传」选择顶层含 `SKILL.md` 的兼容目录或 ZIP，名称用小写单词和连字符，总计至多 100 MB。核对引用和权限后创建，任务里用 @ 选择。脚本不能请求外部网站。保留私人方法原文，缺依赖或不兼容时在本地原宿主运行。
- [自定义 Connected Apps](https://support.google.com/gemini/answer/17209137?hl=en) 目前要求美国、英文、18 岁以上个人账号且开启 History，在网页连接可信的 MCP 服务器 URL。本机 stdio 和本地回环地址不能直接供云端使用。工作站不把本机端口暴露到公网。

## 我想查剩余额度，决定去哪里做

下表是官方公开档位及本人查询路径，未读取个人余额。关掉自动充值、超额扣费和自动计费回退，余额或资格不清楚时停下核实。

| 任务 | 查询与判断 |
| --- | --- |
| 确认订阅和存储 | [Google One](https://one.google.com/) 查实付方案，[存储](https://one.google.com/storage) 看共享容量。[Ultra](https://support.google.com/googleone/answer/16286513?hl=en) 按档位有 20 或 30 TB，5x 或 20x 只描述特定产品用量。 |
| Gemini 和 Antigravity | Gemini 设置看 Usage limits。Antigravity 在模型选择器查看，或按[官方命令](https://antigravity.google/docs/cli/commands/usage/)执行 `agy usage --json`、会话内 `/usage`、`/credits`。API 密钥登录改查 [AI Studio 用量](https://aistudio.google.com/usage)。 |
| 创作 | [Flow](https://labs.google/fx/tools/flow) 头像看余量，[活动页](https://one.google.com/ai/activity) 查明细。[官方规则](https://support.google.com/flow/answer/16526234?hl=en)列每日 50，Pro 月增 1,000，两个 Ultra 价格档月增 10,000 或 25,000，未用专属月额不结转。另购 AI credits 可跨部分支持的产品使用。生成前核对模型和成本。Vertex、GenMedia 和开发者 API 不能默认抵扣 Flow 专属积分。 |
| 临时算力 | [Colab](https://colab.research.google.com/) 资源面板查看。[Pro](https://support.google.com/googleone/answer/14534406?hl=en) 列 200 CCU，Ultra 依方案为 1,000 或 2,000。按[学习入口](learning.md)用已装配的 [Colab CLI](https://github.com/googlecolab/google-colab-cli) 执行 `& $py @study colab usage`，查看余额、每小时消耗和活动分配。结束时保存并释放会话。[官方 MCP](https://github.com/googlecolab/colab-mcp) 另需宿主连接，不重复部署。 |
| 开发者赠金 | [本人权益页](https://me.developers.google.com/benefits) 查看领取状态及适用账单。[规则](https://developers.google.com/profile/help/benefits)列 Pro、Ultra 5x、Ultra 20x 每月分别 10、40、100 美元，按首次激活周年月日发放。可适用部分 GenAI 和 Cloud 服务，取决于实际绑定与资格。[Gemini API 计费](https://ai.google.dev/gemini-api/docs/billing)可能要求先预付，不自动开通。 |
| Cloud 试用及 OCR | [Cloud Billing](https://console.cloud.google.com/billing) 选账户，在 Credits 检查余额、Scope、起止日期和项目。按[迎新规则](https://docs.cloud.google.com/free/docs/free-cloud-features)，300 美元试用为 90 天，不抵 AI Studio Gemini API。2026-11-16 起注册试用或升级的账户还有 Gemini platform（原 Vertex AI）限制。[Document AI](https://cloud.google.com/products/document-ai/pricing) 单独核对处理器、附加功能、页数与适用 SKU，勿假定可抵扣。 |
| 学生与远程开发 | [GitHub 学生权益](https://education.github.com/pack) 逐项查资格和到期日。[Codespaces](https://github.com/codespaces) 或 `gh codespace list` 查机器，[Billing](https://github.com/settings/billing) 查计算和存储用量。停止机器仍须检查保留存储。 |

已配置 [gcloud](https://docs.cloud.google.com/sdk/gcloud/reference/billing/accounts/list) 时可用 `gcloud billing accounts list` 和 `gcloud billing projects list --billing-account=账户ID` 核对项目归属。赠金明细回 Billing 核对。Google [Workspace CLI](https://developers.google.com/workspace/guides/workspace-cli) 当前为 `gwscli`，命令随服务动态发现，可用 `gwscli drive --help` 查看。它与社区 `gws` 不同。日常交接已由 Rclone 完成，无需再授权另一套 Workspace CLI。

## 验证与维护

[脚本](../../stations/cloud/sync.py)使用 Rclone 原生单文件传输、校验和历史目录。普通 [bisync](https://rclone.org/bisync/) 会传播删除，故由本机保存上次一致的摘要，逐项决定方向。真实 Rclone 1.76.1 Linux 校验官方 SHA256SUMS 后，使用隔离中文路径和合成数据验证双向新增、同大小修改、冲突合并、删除不传播、敏感项排除、重复触发和中断恢复。可设置环境变量 `PP_TEST_RCLONE` 为固定版绝对路径，运行 `python -I -X utf8 tests/cloud/test_exchange.py`。[Windows 验证](https://github.com/SOMEBODYJUN/co-work-anl/blob/work/ai-workstation/.github/workflows/cloud.yml) 检查发行文件、PowerShell 和实际任务注册。个人浏览器授权、Drive 真实回传、设备登录补跑和各产品余额需本人环境核验。

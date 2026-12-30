# 上游选择、安装与复查

2026-12-30（UTC）核对。先按[首次安装](installation.md)准备四个根目录。下文以 Windows x64、约 14 GB 可用物理内存、可选 WSL2 为基线。原生桌面留在 Windows。Docker、模型、量化和视频工具按项目轮流启用，避免一起常驻。

## 清单怎么用

- [源码版本](../catalogs/sources.lock.json)保存完整 Git 提交、许可证摘要和上游证据。每个来源首条链接对应核实的源码树。没有明确许可证的项目只留索引。
- [工作站](../catalogs/stations.json)列出人工入口、代理入口与实机验收。[能力目录](../catalogs/capabilities.json)与各自的 SKILL.md 描述可组合动作，执行取决于宿主权限和用户要求。
- [安装配方](../configs/recipes.json)是参数数组。先用 `pp run-recipe <编号>` 预览，确认目录、平台和依赖后加 `--apply`。执行会先获取锁定源码，桌面安装包与市场插件可能另有版本。没有配方的网页和扩展直接从原生入口进入。
- Windows 默认程序源码位于 `D:\Tools\packages\<源码 ID>`，站点私有状态位于 `D:\AIOS\state\<源码 ID>`。个人材料、导出与备份归入 `D:\Personal`。密钥、日志与原始资料均不提交到仓库。

## 私人管家、专业宿主与快捷聊天

**Hermes**。保留[官方发行版 v1.1.2](https://github.com/NousResearch/hermes-agent/releases/tag/v1.1.2)，避免替换发行方的 Google OAuth 客户端。Windows x64 的 `hermes-windows` 仅下载约 1.78 GB 的 MSIX 包。发行页未附单独 SHA-256，配方仅检查官方 HTTPS 地址和文件长度。打开前用系统应用安装程序核实数字签名和发布者，不通过时停止。需要 CLI 时查看[官方安装说明](https://github.com/NousResearch/hermes-agent#hermes-cli)，原生安装目录通常在 `%LOCALAPPDATA%\hermes`，WSL 使用独立的 `~/.hermes`。选一个主要环境，避免两个网关共用账户。安装后先执行 `hermes doctor`，再用 `hermes tools` 和 `hermes model` 检查权限与模型。程序诊断不代表已登录。

**Google AI Ultra**。Google 在[合作工具公告](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents/)列出 Hermes。试点公告暂至 **2027-01-09**。个人订阅主账号或家庭管理员还需满足地区要求。使用前和试点到期后都要重新查看官方资格。仅在获准的官方程序中通过 Settings → Providers → Accounts 选择 Google AI Ultra，或用 `hermes auth add google-ai-ultra`。第三方推理共享独立月度额度，不授予 Gmail、Drive 或 API Key。根据 [Hermes 接入说明](https://hermesagent.com/docs/guides/google-gemini)，此通道适用无偿服务条款，提示、上下文、输出与工具调用可能用于服务改进和人工审核。敏感内容留在本机。额度耗尽或授权不可用就暂停该入口，不自动切换付费后端。

**通用模型 API**。桌宠的 Chat Completions 接口采用独立 HTTPS 根地址、模型和 Key。可按 [Google 兼容接口](https://aistudio.google.com/docs/openai)核实 `https://generativelanguage.googleapis.com/v1beta/openai`、模型列表与流式支持。先在[计费页](https://aistudio.google.com/docs/billing)核对当前项目的免费层、付费层与限额。符合条件的个人主订阅者可按[官方说明](https://aistudio.google.com/docs/google-ai-plans)申领 API 抵扣，需核对实际到账的账单账户与余额，预付账户可能涉及首笔购买。不假定已到账或自动免费。模型 Key、Antigravity 登录和 Hermes 授权不能互借。

**专业宿主**。从 [Antigravity](https://antigravity.google/)安装官方客户端。HarnessKit 管跨客户端的发现与审计，Skill Dock 管项目内选择、比较和回写。当前 HarnessKit 对 Antigravity 的覆盖包括 Skills、MCP 和 CLI，原生插件与 Hook 交给宿主。双入口共享中文卡片，宿主自身的缓存与配置仍独立。同步前预览差异，避免两端同时写同一文件。

按[桌面集成步骤](integrations.md)先配 Tauri 2、系统构建工具、Node 和 Rust。Windows 使用 WebView2 和 MSVC。配方 `harnesskit-build`、`skill-dock-build`、`maodie-build` 在隔离副本应用补丁，`skill-dock-install` 只向空插件位置安装。HarnessKit 的保留美术和桌宠的角色衍生图不在代码许可覆盖范围内。不得据此重新分发素材。桌宠仅用于问答，原版的文件投喂功能不应出现在纯聊天构建中。

## 信息站

先创建状态目录副本。第一次只写缺失文件，再次运行保留个人配置。未选源时不会订阅默认平台。

```powershell
$PP = 'D:\Tools\bin\pp.cmd'
& $PP run-recipe trendradar-prepare --apply
```

在 `D:\AIOS\state\trendradar\config\config.yaml` 中，把 `rss` 下的 `feeds: []` 换成经过核验的源。以下域名是占位符，需要替换。

```yaml
  feeds:
    - id: my-source
      name: 自选来源
      url: https://example.org/feed.xml
```

报告时区默认沿用现有环境的 `America/Los_Angeles`。Docker 仅为容器和报告设置时区，不修改 Windows 或 WSL 系统时区。需要按其他地区统计时，运行配方前可在当前终端临时设置 `$env:PP_REPORT_TZ` 为 IANA 时区名。原生运行使用副本中 `app.timezone`。

普通 RSS 直接使用原站地址。需要转换时，在 RSSHub Radar 或官方路由文档中核对路由和站点授权。选用 Docker Compose v2 的同一项目网络时，TrendRadar 内填 `http://rsshub:1200/<实际路由>`，浏览器在宿主机访问 `http://127.0.0.1:1200/healthz`。轻量配置使用内存缓存，不启用 Redis 或独立浏览器，依赖登录或额外渲染的源可能不可用。空频率词表不按关键词过滤，默认仍有一天的新鲜度限制，可在副本 `frequency_words.txt` 中按空行分组填写主题。

```powershell
# 只有订阅使用 RSSHub 才需要第一步
& $PP run-recipe rsshub-up --apply
& $PP run-recipe trendradar-once --apply
& $PP run-recipe information-stop --apply
```

打开 `D:\AIOS\state\trendradar\output\html\latest\daily.html`，核对本轮时间、链接与来源名。上游抓取失败时可能仍产生空报告或保留上轮报告，因此应检查实际内容。默认单次运行、无预选信息源、无推送、无模型、无网络搜索。Docker 镜像独立固定在[信息站配置](../configs/stations/information.compose.yaml)，摘要来自核对日的 [RSSHub](https://hub.docker.com/v2/repositories/diygod/rsshub/tags/latest) 和 [TrendRadar](https://hub.docker.com/v2/repositories/wantcat/trendradar/tags/latest) 公开清单，标签会变动。源码提交与镜像摘要是两套记录，未证明二者可以逐字节重构。

## 私人资料与日常事务

| 工作站 | 入口与注意事项 |
| --- | --- |
| Monica | 先确认 Docker 指向本机。全新状态下运行 `monica-init`，生成密钥前会查询是否有同名数据卷。核查 Windows 私有目录 ACL，再用 `monica-up` 构建上游 Apache 镜像并验证 http://127.0.0.1:8065/up 。单机 SQLite 和同步队列，未开启计划任务。停止用 `monica-stop`。 |
| 记账 | `bookkeeping-check` 确认目标，`bookkeeping-init` 只新建缺失账本。按[手册](HANDBOOK.md)用 `scripts/bookkeeping_import.py` 预检与导入。相同字节的文件在同一账本只导入一次，保留相似交易。不同文件的重叠需单独核对。上游 `import-check` 和看板可能迁移数据库，只在备份副本上用。 |
| 日历、待办、邮件与云盘 | [Google 正式 Workspace CLI](https://developers.google.com/workspace/guides/workspace-cli) 为 `gwscli`，Node 22+ 可用 `npm install -g @googleworkspace/gwscli`。按服务配置个人 OAuth，先考虑只读范围。仅在实际任务需要时增加写权限。 |
| 微信、手机与健康 | 微信仅处理主动导出或官方授权内容。不安装第三方聊天数据库读取器。ADB 仅限本人授权设备。健康数据使用[小米官方导出](https://www.mi.com/sg/support/article/KA-11566/)，医学证据核对 [PubMed 原文索引](https://pubmed.ncbi.nlm.nih.gov/help/)及权威指南。 |
| 设备与传输 | `gopeed-windows`、`syncclipboard-windows` 只下载并比对 SHA-256，分别负责网络下载和剪贴板。`localsend-windows`、`localsend-cli-windows` 用于同网传输。`rclone-windows` 用于跨网复制。`scrcpy-windows` 用于本人手机投屏。 |
| 服务器 | [1Panel](https://github.com/1Panel-dev/1Panel) 只在已选定且有恢复方案的 Linux 服务器部署。此处不运行远程安装脚本。 |

Monica 使用[上游自托管配置](https://github.com/monicahq/monica/blob/330b2ba37cb03d3ab44cacf2e7f28a30512e4e63/resources/docker/.env.docker)和[文件密钥入口](https://github.com/monicahq/monica/blob/330b2ba37cb03d3ab44cacf2e7f28a30512e4e63/resources/docker/entrypoint.sh)。启动前确认 `personal-monica` 为本次独占的 Compose 项目名。停服后应成对备份 `personal-monica_storage` 卷与 `D:\AIOS\state\monica\private\monica.key`，密钥另加保护。已有数据卷时不得重新生成密钥，先恢复同一份备份。镜像构建会下载系统包与构建依赖，不能保证离线复建。

## 笔记、科研、文档与创作

| 目标 | 配方与检查 |
| --- | --- |
| 笔记 | `obsidian-windows` 安装应用。按使用入口选择 `obsidian-agy` 或 `obsidian-hermes` 安装[官方插件](https://github.com/obsidianmd/obsidian-skills)。Linter 与 Easy Typing 在 Obsidian 社区插件中启用，先用测试库。 |
| 学习与研究 | 个人学习 Skill 走 `scripts/registry.py import-skill`，保留原方法和宿主选择。`orchestra-check` 获取并核验选题与写作子目录，按需另行导入。NotebookLM、Gemini Live 与 Colab 使用官方界面，不自动搬运本地库。 |
| 数据分析 | `duckdb-env`、`pygwalker-env`、`qlib-env` 分别创建 Python 3.11 环境。独立界面可用 `duckdb-cli-windows`。Qlib 安装不包括行情授权与数据下载。 |
| 文档 | `officecli-windows`、`pandoc-windows` 使用 WinGet。PDF4QT 通过 `pdf4qt-windows` 获取官方 MSI 并校验。先使用副本核对公式、字体和分页。 |
| 数学识别 | `paddleocr-env` 仅安装 CPU 依赖。按[公式流水线](https://www.paddleocr.ai/latest/en/version3.x/pipeline_usage/formula_recognition.html)单页测试并核对 LaTeX。首次使用需额外获取模型。手写批注、图示和上下文理解走受权多模态入口。[Document AI Math OCR](https://docs.cloud.google.com/document-ai/docs/enterprise-document-ocr) 单独核对计费与数据区域。 |
| 创作 | `genmedia-prepare` 只创建本地分镜与预算模板，不调用 Vertex AI 或部署云项目。`remotion-prepare` 仅在独立目录安装锁定的直接依赖，禁用安装脚本。先核对 [Remotion 授权](https://www.remotion.dev/docs/license)，本地渲染还需检查浏览器与编解码器。 |

WinGet 的确切版本列在配方，入口是[微软社区包清单](https://github.com/microsoft/winget-pkgs/tree/master/manifests)。已装旧版不会被配方强制升级。清单失效、条款未确认或用户环境不匹配时，应到项目原始发布页核对。三个带 SHA-256 的 Windows 下载记录见[安装清单](../configs/stations/windows-x64.json)，来源为 [Gopeed](https://github.com/GopeedLab/gopeed/releases/tag/v2.0.0)、[SyncClipboard](https://github.com/Jeric-X/SyncClipboard/releases/tag/v3.3.6)、[PDF4QT](https://github.com/JakubMelka/PDF4QT/releases/tag/v1.7.2.0)。下载校验和执行安装分开进行。

每个 Python 站的解释器在 `D:\AIOS\state\<源码 ID>\venv\Scripts\python.exe`，Linux 使用 `venv/bin/python`。配方锁定直接依赖，传递依赖、系统构建工具、扩展市场版本与模型权重仍需目标机核实。用本机的实际结果更新验收记录，不把已解析的包列表当成成功运行。

## 本次核验

- 通过 Git 查询真实来源和完整提交。桌面补丁绑定相同的源码提交，更新时同步检查补丁和版本。
- 运行上游 TrendRadar 6.13.0 配置加载与单次分析，空源未尝试联网。模拟源仅允许本机访问，成功将一条虚构标题保存至 SQLite 和最新 HTML。没有测试实际账号、远端站点或 Docker 网络。
- 四个独立 Python 配方已使用 uv 按 Windows x64、Python 3.11 目标解析依赖。Linux x64 实装后进行了 DuckDB 查询、PyGWalker 离线 HTML 生成、Qlib 合成收益分析和 PP-FormulaNet_plus-S 单公式识别。Windows 未实装，详见[独立站点复核](ACCEPTANCE.md)。
- 用 `python -m unittest discover -s tests -p "test_recipes*.py" -v` 复查模板重跑、密钥保留、链接拒绝、安装包校验和命令范围。Windows 安装、Docker、云端授权与设备配对须另行验收。

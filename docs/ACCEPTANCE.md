# 验收记录

执行日期：2026-12-30。工程检查、真实上游测试与用户本机业务分别记录。本页不将计划、模拟账户或未执行项目记为通过。

## 工程范围

47 个固定提交来源、34 个工作站、35 个配方、41 张中文卡片及对应 Skills、95 个子动作、六个工作流模板。全部站点有人工入口和本机验收项目。

## 已取得的本地证据

| 项目 | 实际验证 |
| --- | --- |
| 来源和交叉引用 | `workstation.py validate --json` 校验所有锁表、配方、卡片和本地说明 |
| Python 功能 | Windows 修复后的本地全量为64项：63通过、1项Windows专用测试等待新CI |
| ZIP部署 | 无 `.git` 的全新包在含中文空格的四个独立根目录部署，重复写入0；升级更新未改文件，用户改动保留并返回冲突 |
| 编码和入口 | 隔离 Python、UTF-8 与 CP1252 重定向通过；Windows `cmd`/PowerShell另由CI运行 |
| MCP和目录 | 实际启动生成配置指定的服务和转接入口，193条消息返回192条响应，通知无响应；覆盖41卡片、95子动作、6模板 |
| 两个管理器 | 对真实41卡片重新构建，MCP服务与共享组件联调；两边刷新后子动作文本一致 |
| 浏览器交互 | Chromium运行production前端，模拟Tauri/宿主，验证筛选、引用、刷新；未冒充真实原生窗口 |
| 原话修正 | 单字修正可使旧通过失效；未映射消息、失败、缺证据、本机待验均阻断完成 |
| 导入 | UTF-16 HTML与文本原件保留、提取、去重、人工改动保护，未读取账户数据库 |
| 账本 | 固定Bookkeeping在隔离目录初始化SQLite，两次成功，无用户交易 |
| 信息站 | 固定TrendRadar处理一条本机RSS，产生SQLite和HTML；空订阅不自行选择来源 |
| 上游前端 | HarnessKit、Skill Dock、桌宠生产构建通过；共享卡片3项、Skill Dock 25项、桌宠14项测试通过；桌宠ESLint与TypeScript通过 |

## 独立站点复核

本轮只用公开发行信息、临时目录和合成样本。Windows 版本核验、Linux 运行与本机验收分开记录。

| 范围 | 复查入口与结果 |
| --- | --- |
| 47 个 Git 提交 | [来源锁](../catalogs/sources.lock.json)中 42 个按 GitHub REST 的 `GET /repos/{owner}/{repo}/commits/{revision}` 核对完整 SHA。其余 5 个 `agents-cli`、`agent-dock`、`scientific-skills`、`promptfoo`、`weixin` 当时以 `git ls-remote <repo> HEAD` 匹配。分支会移动，后续以锁定提交或 `pp fetch <源码 ID>` 复核。 |
| Windows 安装来源 | [配方](../configs/recipes.json)的 8 个 WinGet 包 ID 与指定版本均匹配 [微软清单](https://github.com/microsoft/winget-pkgs/tree/master/manifests)。对照 GitHub Releases 的 assets 元数据，Gopeed、SyncClipboard、PDF4QT 三个 URL 和 SHA-256 与[安装清单](../configs/stations/windows-x64.json)一致。Hermes HTTPS HEAD 返回 1,782,520,714 字节，未下载整包或验签。 |
| Docker | Docker Hub 的 diygod/rsshub、wantcat/trendradar 清单摘要与[配方镜像](../configs/stations/information.compose.yaml)一致。用 [Compose v5.8.1](https://github.com/docker/compose/releases/tag/v5.8.1) 在临时目录对信息站和 [Monica](../configs/stations/monica.compose.yaml) 运行 `config`，核对回环端口、卷、只读路径与密钥挂载。未运行 Docker Engine，未构建 Monica。 |
| Python | Linux x64、CPython 3.11.18、uv 0.13.15。按四个 `-env` 配方在各自的 venv 安装依赖，`uv pip check` 均通过。Windows x64 Python 3.11 只做依赖解析，OCR 修正后重新解析通过。 |
| 数据分析 | DuckDB 2.0.1 执行 `select 2+2` 得到 4。PyGWalker 0.5.0.5 以 offline 模式从三行合成数据生成 HTML。Qlib 0.9.7 的 `risk_analysis` 对四个合成收益值计算出均值 0.0125、最大回撤 −0.05。Gym 提示 NumPy 2 兼容风险，未验证强化学习、市场数据或回测。 |
| 公式识别 | 实测 PaddleOCR 3.8.0 启动公式解码器时，tokenizers 1.0.1 缺少 `Tokenizer.from_buffer`。固定 0.22.2 后，PaddlePaddle 3.3.1 CPU 加载官方 PP-FormulaNet_plus-S，正确将合成图片 x²+y²=25 转为 `x^{2}+y^{2}=25`。只验证单个公式的 JSON 转写，未验证 LaTeX 排版、整页、手写或云端服务。 |
| 创作 | 以[本地模板](../configs/stations/remotion.package.json)执行 `npm install --ignore-scripts`，`npm list --depth=0` 核对 Remotion 和 CLI 均为 4.0.552，React 与 React DOM 均为 19.3.1。未渲染视频、启用云资源或调用模型。 |
| 账本 | 在含中文、空格的临时根运行新版 `bookkeeping-init --apply` 两次。另用上游 CLI 对合成 CSV 连续导入两次，支出 12、收入 100 各保留一笔，余额 88。向未知账户转账 20 在未确认表保留两笔，必须人工核对。`import-check` 会调用 `init_db()`，预检只用临时库或可丢弃的备份副本。 |

复查本地保护逻辑可运行 `python -I -X utf8 -m unittest discover -s tests -p "test_recipes*.py" -v`。这 11 项检查不访问网络，也不代替上述上游实测。公式及账单的操作步骤见[日常手册](HANDBOOK.md)。

## 独立复核修复的问题

1. 隔离运行的模块导入、Windows路径/输出编码和启动参数。
2. 私人Skill默认导入源码仓；改为部署副本，升级冲突必须报告和保留。
3. 桌宠历史端点隔离、Windows凭据标识大小写、请求重定向。
4. 首包等待取消、旧事件、SSE错误/截断、未完成回复续传。
5. Colab官方CLI不支持Windows原生时，明确引导WSL或原生网页。

所有结论只覆盖实际执行范围，不作绝对“零bug”保证。

## 用户本机业务验收

| 项目 | 通过条件 |
| --- | --- |
| Antigravity | 当前账号、MCP与Skill Dock可用；真实窗口可拖入引用或复制 |
| Hermes | 官方安装、明确模型权益、共享Skills/MCP及一个生活任务通过 |
| 桌宠 | Windows窗口、系统凭据、授权模型中文流、停止与切换端点通过 |
| Obsidian | 本人选定Vault与Schema，旧笔记保留，整理不改观点 |
| 财务/健康/微信 | 指定导出原件保留，金额/字段/多模态理解经实际核对 |
| 手机和设备 | 本人完成配对，目标设备与权限正确 |
| 信息站 | 本人选择订阅，实际环境完成一次真实采集 |
| 云端资源 | 订阅、API、赠金、创作积分分开核验，不用样例冒充余额 |

## GitHub Windows 与 Linux 验证

[0286533 对应运行](https://github.com/SOMEBODYJUN/co-work-anl/actions/runs/52775264533)：Linux 功能验证、三个前端构建和 Windows 原生任务通过。Windows 上 `cargo test --locked` 完成桌宠 8 项 Rust 测试（含本次新增 5 项），HarnessKit `cargo check --locked -p hk-desktop` 通过。

同次运行的 Windows 离线任务未通过：路径 `stat` 与句柄 `fstat` 的时间语义差异导致导入误报；PowerShell 5.1 拆开含空格路径的参数。本轮保留文件变化检测并修正参数转发，新增 `pp.ps1` 与中文路径回归，待新 CI 核实。早期 `f869f66` 检查点因能力表先于完整 Skills 提交而失败，完整 Skills 已在 `0286533` 提交，不隐去这次集成失败。

Windows CI验证代码和编译条件，不能替代用户原机、账号、设备或真实服务。最新修复的远端运行结果将在本轮收尾写入。

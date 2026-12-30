# 验收记录

执行日期：2026-12-30。工程检查、真实上游测试与用户本机业务分别记录。本页不将计划、模拟账户或未执行项目记为通过。

## 本次完成情况

第3～5步的远端工程交付已完成：施工前来源复核、基础设施与共享能力库、工作站装配及必要改造。代码验收基准为 [`b71f88e`](https://github.com/SOMEBODYJUN/co-work-anl/commit/b71f88e15a424bcff0f734d396acf5737edb86a4)。[该次 GitHub Actions](https://github.com/SOMEBODYJUN/co-work-anl/actions/runs/52780737830)六个作业全部成功；之后的本次收尾只补充验收文档，未修改运行代码。

| 远端作业 | 结果与覆盖 |
| --- | --- |
| runtime · Windows | 77项功能测试通过；额外13项直接调用固定版本Bookkeeping通过；中文空格目录、PowerShell 5.1和快捷入口通过 |
| runtime · Linux | 76项通过，1项Windows专用按平台跳过；额外13项真实Bookkeeping通过 |
| upstream-ui | 三套固定源码生产构建成功；共享卡片3项、Skill Dock 25项、桌宠14项测试通过 |
| windows-native | 桌宠8项Rust测试通过，HarnessKit原生代码 `cargo check --locked` 通过 |
| container-smoke · information | RSSHub健康接口200；合成RSS精确进入SQLite和HTML报告；停止并清理测试资源成功 |
| container-smoke · monica | 固定源码构建并启动；健康接口与登录页200；密钥挂载与SQLite迁移通过；停止并清理测试资源成功 |

使用7名GPT-6.3 Astra / xhigh子代理，分为施工、独立复核和下载者路径复核，再将实际发现的问题交回修复。凭据不写入仓库；Git跟踪的104个交付文件的提交内容扫描未发现提供的凭据或PAT格式密钥。

本机业务验收仍按后文执行，工程测试不代表个人账号、模型额度、设备和真实资料已接通。

## 工程范围

47 个固定提交来源、34 个工作站、35 个配方、41 张中文卡片及对应 Skills、95 个子动作、六个工作流模板。全部站点有人工入口和本机验收项目。

## 功能与部署证据

| 项目 | 实际验证 |
| --- | --- |
| 来源和交叉引用 | `workstation.py validate --json` 校验所有锁表、配方、卡片和本地说明 |
| Python 功能 | 最终Windows 77项通过，Linux 76项通过、1项Windows专用按平台跳过 |
| ZIP部署 | 无 `.git` 的全新包在含中文空格的四个独立根目录部署，重复写入0；升级更新未改文件，用户改动保留并返回冲突 |
| 编码和入口 | 隔离 Python、UTF-8 与 CP1252 重定向通过；Windows `cmd`/PowerShell 5.1 的中文空格路径、返回码、尾斜线已由CI实测通过 |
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
| Docker | Docker Hub 的 diygod/rsshub、wantcat/trendradar 清单摘要与[配方镜像](../configs/stations/information.compose.yaml)一致。用 [Compose v5.8.1](https://github.com/docker/compose/releases/tag/v5.8.1) 在临时目录对信息站和 [Monica](../configs/stations/monica.compose.yaml) 运行 `config`，核对回环端口、卷、只读路径与密钥挂载。初轮仅做配置校验，随后已在上述GitHub隔离运行器中完成真实Docker Engine验证、Monica源码构建和应用启动。 |
| Python | Linux x64、CPython 3.11.18、uv 0.13.15。按四个 `-env` 配方在各自的 venv 安装依赖，`uv pip check` 均通过。Windows x64 Python 3.11 只做依赖解析，OCR 修正后重新解析通过。 |
| 数据分析 | DuckDB 2.0.1 执行 `select 2+2` 得到 4。PyGWalker 0.5.0.5 以 offline 模式从三行合成数据生成 HTML。Qlib 0.9.7 的 `risk_analysis` 对四个合成收益值计算出均值 0.0125、最大回撤 −0.05。Gym 提示 NumPy 2 兼容风险，未验证强化学习、市场数据或回测。 |
| 公式识别 | 实测 PaddleOCR 3.8.0 启动公式解码器时，tokenizers 1.0.1 缺少 `Tokenizer.from_buffer`。固定 0.22.2 后，PaddlePaddle 3.3.1 CPU 加载官方 PP-FormulaNet_plus-S，正确将合成图片 x²+y²=25 转为 `x^{2}+y^{2}=25`。只验证单个公式的 JSON 转写，未验证 LaTeX 排版、整页、手写或云端服务。 |
| 创作 | 以[本地模板](../configs/stations/remotion.package.json)执行 `npm install --ignore-scripts`，`npm list --depth=0` 核对 Remotion 和 CLI 均为 4.0.552，React 与 React DOM 均为 19.3.1。未渲染视频、启用云资源或调用模型。 |
| 账本 | 在含中文、空格的临时根运行新版 `bookkeeping-init --apply` 两次。另用上游 CLI 对合成 CSV 连续导入两次，支出 12、收入 100 各保留一笔，余额 88。初轮发现向未知账户转账20在未确认表保留两笔；工作站现使用下节的单文件适配器修正重放，保留相似的不同交易。`import-check` 会调用 `init_db()`，预检只用临时库或可丢弃的备份副本。 |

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

同次运行的 Windows 离线任务未通过：路径 `stat` 与句柄 `fstat` 的时间语义差异导致导入误报；PowerShell 5.1 拆开含空格路径的参数。本轮保留文件变化检测并修正参数转发，新增 `pp.ps1` 与中文路径回归；[f0cf33b 对应运行](https://github.com/SOMEBODYJUN/co-work-anl/actions/runs/52777517854)的 Windows 离线64项、Linux离线和三个前端已通过。早期 `f869f66` 检查点因能力表先于完整 Skills 提交而失败，完整 Skills 已在 `0286533` 提交，不隐去这次集成失败。

Windows CI验证代码和编译条件，不能替代用户原机、账号、设备或真实服务。`f0cf33b` 的整次远端运行已成功。后续 `b71f88e` 的账本适配器和两套容器也全部通过，见本页首表。

## 第三轮下载者路径复核

独立代理把当前工作树打包成无 `.git` 的 ZIP，使用 Linux Python 3.12.16 在中文、空格目录解压。101 个交付文件，首次部署139项，重复写入0项；77条本地文档链接有效。逐项核对34站点、41卡片、95子动作、35配方，预览未写入工作站状态。

离线复用4份锁定上游，账本检查/初始化、Orchestra 检查、TrendRadar 和 GenMedia 准备各执行两次。生成的配置实际启动MCP后可读41内置卡片、1导入卡片和6个模板；Hermes和Antigravity技能目录同步各两轮。用合成样本验证资料导入、重复去重、人工改动保留和原话跟踪演练。

私人Skill导入会改变能力目录。随后再次 `init` 返回冲突码2并保留42张卡片，是升级保护；[安装说明](installation.md)已提供备份、空目录试装、按卡片ID合并与复核步骤。未把Linux隔离测试冒充用户账号或设备验收。

## 账本单文件导入复核

在 [锁定的 Bookkeeping](https://github.com/bingchuH/Bookkeeping/blob/138d0f138e59f0069bddb6ca51ea6dacb7019bfb/scripts/bookkeeping.py) 中，`dedupe_imported_unconfirmed_by_time` 只与正式表比对，未确认转账重放可能留两笔。另一个去重步骤会按账户、秒级时间窗口及金额删除候选。上游没有保留可用于区分所有流水的稳定交易标识。

[导入适配器](../scripts/bookkeeping_import.py) 验证固定脚本内容，调用其单行写入和余额复算接口。预览只读打开原库，在内存副本试算。正式写入将两类流水、余额和 `pp_import_files_v1` 文件回执放在同一 SQLite 事务内。未调用上游自动迁移或模糊去重，未改上游源码。使用方法见[日常手册](HANDBOOK.md)。

- 同一份合成 CSV 依次预览、导入、改名后重放。写入数为 0、3、0。支出 12、收入 100，余额 88，未知对方的转账 20 只留一笔待确认。
- 同时同额但商户不同的两笔交易都保留。两账户各收入 100 后内部转账 20，余额分别为 80 和 120。
- 预览、重放、已有账户或流水但无回执、导入中途遇到无效金额时，测试前后数据库文件字节一致。不同内容的文件会被视为新批次，重叠流水仍需按原始交易号核实。
- `python -I -X utf8 -m unittest discover -s tests -p "test_bookkeeping_import.py" -v` 最初通过7项，独立复核后增至13项。将 `PP_BOOKKEEPING_SCRIPT` 设置为锁定上游脚本的完整路径可运行真实版本；Linux与Windows CI均13项通过。只在临时账本写合成数据。

### 账本导入的独立二次审查

初版适配器的7项检查后，再由另一位审查者结合真实上游扩为13项，13/13通过。修正了缺少预检摘要仍可写入、日期别名覆盖、外币借贷误汇总为CNY、旧账户无回执，以及WAL预检创建伴随文件的问题。现仅接受标准列，提交需要 `--expect-sha256`；借贷仅支持CNY，发现既有外币借贷会拒绝汇总，不换汇。既有账户或流水无回执时不迁移、不写入。

真实CLI演练使用中文、空格、`#`、`%`目录和相对文件路径。借入20、归还8后，账户及应付均为1200分；未知目标转账5保留一笔未确认；同文件重放写入0笔。预检用只读原库的内存副本，要求先正常关闭所有账本程序，检查数据库状态及事务伴随文件。

最终CI已执行上述全部检查。信息站使用实际配方和固定镜像；Monica使用实际配方、固定源码、生成的独立密钥和SQLite测试卷。两项均在专用GitHub托管Linux作业运行并清理自身项目，未操作用户原有容器或真实账号。

# 施工日志

## 2026-12-30 · 第 1 轮：从已存在分支接续

- 起点：`1bc6d304a4c421f35186895c475bcb97a985d4f9`，分支只有规则、README 和忽略文件，没有既有工作站代码。
- 使用本轮提供的 `work.py open --branch work/ai-workstation --full`，凭据仅从仓库外文件读取。
- 已核对根规则、README、Git 状态，以及此前真实用户决定。已冻结职责、目录与验收范围，见 `docs/DESIGN.md`。
- 施工中：安装器与目录部署、官方上游锁和配方、HarnessKit / Skill Dock / 桌宠小改造、共享目录和工作流。
- 模型：三名施工子代理均为 GPT-6.3 Astra，推理档 xhigh；主代理负责交叉核查与提交。
- 当前验证：目标分支与完整检出正确、工作区初始干净；功能验证尚未开始。
- 下一检查点：核心文件合并后，运行临时目录安装与协议测试，构建上游前端，交给新一轮独立代理审查。

## 2026-12-30 · 第 1 轮集成检查点

- 已落盘：固定上游来源、工作站清单、安装配方、隔离目录部署工具、宿主 MCP 入口、能力登记器、原话验收账本、授权单文件导入器及三套上游补丁。
- 本地统一运行：`python -m unittest discover -s tests -v`，41 项通过。`validate --json` 当次读取 47 个来源、34 个工作站、35 个配方。共享能力表与完整中文 Skills 正在补齐，因此这不是最终验收。
- 施工代理实际构建了 HarnessKit、Skill Dock、Maodie 前端；原生 Windows、Keyring 和用户模型尚未验证。
- 第二轮已更换为独立运行时审查与桌面审查代理。发现 `connect.py/resources.py` 的隔离导入及 Windows 启动编码问题，已派发修复并补回归。
- 新增 GitHub Actions：Linux/Windows 离线验证、重复部署、三套上游前端构建与测试。远端结果待记录。

## 2026-12-30 · 第 2 轮独立复核

- 三名新的 GPT-6.3 Astra / xhigh 代理分别审查运行时、桌面补丁与各工作站配方，发现实际问题后直接修复并重验。
- 0286533 已推送：完整41卡片、41Skills、95子动作、6个模板与中文手册；修复隔离启动、中文路径、数据保护与桌宠流式/历史问题。
- 本地57项功能测试：56通过，1项Windows专用测试留给CI；MCP真实进程193条消息覆盖完整目录。
- 远端运行52775264533：Linux离线和三套前端通过；Windows离线测试发现平台差异，正在读取日志修复。Windows Rust原生任务在执行中。
- 站点独立复核实装了DuckDB、PyGWalker、Qlib和Paddle；发现Paddle实际推理的tokenizers兼容问题，正在固定实测版本。不是仅凭依赖解析宣布可用。

## 2026-12-30 · Windows 实测反馈修复

- `0286533` 的 [GitHub 运行](https://github.com/SOMEBODYJUN/co-work-anl/actions/runs/52775264533) 已完成：Linux 与三套前端通过，Windows 原生桌宠 8 项测试及 HarnessKit Cargo 检查通过。
- 同次 Windows 离线任务失败。已修复 `inbox.py` 对 Windows 路径/句柄时间戳差异的误判，以及 PowerShell 5.1 的含空格参数转发；保留真实变更检测，补充 UTF-8 BOM 的 `pp.ps1` 与中文路径入口回归。
- 本地全量 `python -B -I -X utf8 -m unittest discover -s tests -q`：64项，63通过，1项Windows专用留给新CI。
- 站点实装已完成：公式OCR以 `tokenizers==0.22.2` 修复真实推理；账本初始化不迁移已有数据；Monica启动前检查密钥与孤立数据卷；Compose固定项目名。
- 上游的账本预检会迁移库，未知转账重复导入可能保留多笔，已写入Skill、卡片和Handbook，未把此上游边界记成通过。
- 第三轮新代理正在从ZIP下载者角度核对说明、入口和流程；最新完整验收证据在 `docs/ACCEPTANCE.md`。下一步重跑Windows并处理真实失败，完成最终交接。

## 2026-12-30 · 第三轮交付路径与账本收口

- `f0cf33b` 已推送且 [全部CI成功](https://github.com/SOMEBODYJUN/co-work-anl/actions/runs/52777517854)：Windows64项、Linux63项加1项平台跳过、三前端、Windows桌宠8项Rust测试和HarnessKit原生检查。
- 第三轮独立代理完成无Git ZIP、中文空格根目录、重复部署0写入、77条文档链接、35配方预览、真实MCP与私人Skill导入/冲突保护实测，修正手册命令。文件为 README.md、docs/installation.md、docs/HANDBOOK.md。
- 新增 `scripts/bookkeeping_import.py`，绕过上游按时间金额模糊去重与未知转账重复的路径；整文件回执、流水和余额同事务，保留真实相似交易，预检不写盘。由第二位审查者再修正摘要、列名、外币借贷、旧账户和WAL边界。13项离线与真实锁定上游均通过。
- 主代理本地全量77项：76通过、1项Windows专用留给CI；`.github/workflows/verify.yml` 新增两平台真实账本测试。
- 新增 `tests/smoke_containers.py`，仅供专用GitHub托管Linux作业，沿用实际配方和锁定版本，实际测试RSSHub、TrendRadar及Monica，清理仅限测试项目。下一步读取远端容器结果，修复实际失败并完成交接。

## 2026-12-30 · 第3～5步工程交付完成

- 代码基准 `b71f88e15a424bcff0f734d396acf5737edb86a4` 已推送，[六个GitHub作业全部成功](https://github.com/SOMEBODYJUN/co-work-anl/actions/runs/52780737830)。本次收尾提交只更新文档，运行代码保持该验收版本。
- Windows功能77/77，Linux76通过加1项Windows跳过；两平台各另跑真实锁定账本13/13。三前端构建、共享组件及宿主测试通过；Windows桌宠8项Rust测试和HarnessKit原生检查通过。
- 实际信息站：RSSHub健康接口200，一条合成RSS精确进入SQLite与HTML。实际Monica：固定源码构建成功，健康和登录页200、独立密钥挂载与SQLite迁移通过。两套测试资源已分别清理。
- 交付为47来源、34工作站、35配方、41中文卡片/Skills、95子动作、6工作流模板，根目录入口README与完整docs/HANDBOOK.md。安装入口 scripts/workstation.py，桌面装配 integrations/prepare.py，共享MCP adapters/pp_mcp.py，财务适配 scripts/bookkeeping_import.py。
- 本轮7名GPT-6.3 Astra / xhigh代理参与三轮交叉工作及缺陷回修。104文件提交内容扫描没有发现提供的凭据或PAT格式密钥。
- 下一阶段在用户Windows完成：README中的validate/init/doctor，按需运行配方、构建或安装桌面入口，再登录Hermes/Antigravity与授权模型、选RSS来源、选择Obsidian Vault、配对手机并用真实资料验收。用户已有软件/资料和私人Skills继续保留。
- 具体已执行、失败后修复、仍需本机账户设备的边界均见docs/ACCEPTANCE.md。接续者先读本日志、AGENTS.md、README，检查本机状态，不从头重做选型或把工程通过当成用户账号业务通过。

## 菠萝之王 0.1.2 · 资源和安装流水线

- 从 `3d52c70` 继续，用 `integrations/prepare.py` 固定 4ce34b1 并应用原定制聊天补丁。新增 `integrations/pineapple` 六组各 8 帧的透明素材与狗图标，保留 `com.maodie.personal-proxy`，新建副本不留猫素材。原始照片和本机数据均不入库。
- 原版禁用投喂后 happy 无法触发，现用原地长按松手，短按保留抚摸或短叫。修复了重复触发与动作切换时的陈旧计时器问题。
- 本地已通过 25 项前端测试、类型与 lint 检查、隔离部署及生产前端构建。本地 Linux 运行原生构建到 cargo metadata 时缺少 Cargo。新工作流在独立 Windows 环境按相同配方运行 pnpm tauri build、NSIS 安装和 WebView2 截图。
- 下一步核实本次 Windows 构建结果与安装截图。尚无用户 Windows 执行连接，没有改动用户的安装或配置。升级脚本只在安装包核验和正常退出后卸旧，保留整个配置目录。

### 导出校正与回归

- 首次推送 `5f2c1d0` 的透明通道归一误伤了主体，不能用该提交的安装包。已从正确的首版导出重新编码，仅把 8 位 alpha 的 1、2 归零，逐像素核对。48 帧的可见足底按 alpha ≥ 128 计为 y=476–478，外圈 16 像素完全透明，平均覆盖率 24%–37.5%。
- 构建前增加 `node --test tests/pineapple-assets.test.mjs`，逐帧解码 alpha 并检查尺寸、帧数、图案差异、透明边界、可见比例与足底。已通过。Linux Chromium 加模拟 Tauri 通道实测生产前端，在六种状态中均观察到 00–07，另验证拖动、长按排队打开聊天和模拟中文流。等待新 Windows 构建。

### 菠萝之王 · 接续 Windows 窗口验收

- 从 `9cb7131` 接续。[临时 Windows 运行 52956524198](https://github.com/SOMEBODYJUN/co-work-anl/actions/runs/52956524198) 的原生构建、NSIS 安装、单进程启动和配置检查成功。下一步截图连接 WebView2 时收到 ECONNREFUSED，未取得界面证据。仓库注册的自托管运行器数量为 0，尚未连接用户电脑。
- 本地重建锁定上游 4ce34b1 加工作站补丁与菠萝素材的副本，pnpm 安装、类型检查和生产构建通过。核对这次提供的十张图片及现有 48 帧，保留正面左黑耳、右花耳和鼻梁两点的统一画风。
- 在临时 Windows 内让安装、启动和界面测试共用一个进程树和独立 WebView2 测试配置目录，轮询三窗口就绪，诊断只记录进程数量。未给用户安装包开启调试。下一步复查真实运行结果及动作和升级回归。

### 菠萝之王 · 交互节奏和跨产品升级

- 保留现有六个状态、48 帧、原图标与 `com.maodie.personal-proxy`。坐姿歪头和眨眼后停在自然帧，约 4.2 秒一个周期。睡眠约 3.3 秒一个周期，轻抚一秒，长按开心两秒。行走图向右，只有向左走时翻转。按正面照片，观者左边是黑耳，右边是花耳，鼻梁有上下两点。
- 复现并修复开着聊天拖动导致状态不同步、关掉随机行为仍持续行走、等待时间为空或溢出导致频繁切换。通过原配方在两个干净目录基于 `4ce34b1` 应用定制补丁，前端 28 项、lint、类型检查、生产构建通过。Linux 工作站测试 76 项通过，1 项 Windows 专用跳过。
- Linux Chromium 加模拟 Tauri 通道在生产构建中观察到全部 6×8 帧。实测歪头周期约 4218 毫秒，拖动再关聊天、长按后排队打开聊天、关闭随机后停止位移均通过。模拟中文分段回复、停止、迟到片段、排除未完成回答和清空通过，没有使用个人密钥。
- 更新脚本新增安装路径与卸载器链接检查，修复 Windows Git 只读对象清理，仅当本次新建且已空时删除构建根目录。PowerShell 7.4.13 在 Linux 上配合模拟注册表、进程、安装器和隔离目录通过 16 项测试，含配置恢复和清理边界。工作流全部 PowerShell 块解析通过。
- Windows 验收新增旧产品名、旧安装版本的真实 NSIS 测试安装，复用同一狗版二进制，仅在临时虚拟机生成，不上传测试旧包。跑完核对 HKCU、嵌套中文配置、单进程和六状态窗口。新装检查与升级检查独立分组。下一步记录实际结果，用户电脑上的旧版、配置和个人服务尚未接入。

# 菠萝之王 · 独立桌宠验收

安装与更新见[Windows 更新说明](pineapple-windows.md)。本记录只涉及独立桌宠。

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

### 菠萝之王 · Windows 安装包与升级检验

- [e8fc155 原生构建 52959625915](https://github.com/SOMEBODYJUN/co-work-anl/actions/runs/52959625915) 生成 `菠萝之王_0.1.2_x64-setup.exe`，13,105,842 字节。独立下载核对 SHA-256 为 `3210F6EF83709B02276F13F6C3BA194F763D15BAE266DF8CD3950B2A096A9918`，配套脚本除 CRLF 外与仓库一致。新副本仅含 48 帧、7 个桌面图标文件，ICO 含 16/24/32/48/64/256 像素。
- 一次性 Windows 环境先安装旧产品名和 0.1.1 版本的 NSIS 样本，再用 0.1.2 更新脚本完成卸旧、安装、核对两份配置文件、旧卸载项消失及单进程启动。样本复用本次狗版二进制，未取用用户旧程序及个人数据。
- [新装 52959107081](https://github.com/SOMEBODYJUN/co-work-anl/actions/runs/52959107081) 和上述升级运行均在连接 WebView2 时失败。未观察到进程使用环境变量指定的调试参数，未取得窗口截图。改为仅在一次性 Windows 上启动时为该应用设置 WebView2 选项，并在 finally 中清理。仅当同分支先前构建的源提交是当前祖先且安装输入完全相同，才可复用原始安装包并复核摘要，重新安装采图，不重复声称做了升级。用户安装配置不变。

### 菠萝之王 · 续查 Windows 窗口

- 从 `ea98f9c` 续做独立桌宠。复查 10 张参考照片和 48 帧，深浅底合成未见明显彩边，足底 y=476–478。独立目录按锁定上游和本库补丁重建，资源检测、前端 28 项测试、类型检查、lint 和生产构建通过。
- [运行 52961037819](https://github.com/SOMEBODYJUN/co-work-anl/actions/runs/52961037819) 安装后确认 2 个配置文件和单进程，但 WebView2 没有收到调试参数。按[微软文档](https://learn.microsoft.com/microsoft-edge/webview2/concepts/security)修正一次性测试机上管理员进程忽略用户级选项的问题，仅为桌宠启动设置临时选项，退出步骤前移除。安装包和用户配置不变。另增保存行为偏好后的合成接口和模型保留检查。
- 下一步查看此提交的 Windows 运行及已安装窗口截图。尚无用户 Windows 执行连接，未在用户电脑上安装。
- [运行 52962479383](https://github.com/SOMEBODYJUN/co-work-anl/actions/runs/52962479383) 确认 WebView2 158 在 Windows 会话 2 收到测试参数，连接成功，启动时只暴露一个 Tauri 页面。改按桌宠、右键聊天、齿轮设置的实际顺序附加窗口，逐步采图，并核对加载的模型与地址。

### 菠萝之王 · 已安装 Windows 界面核验

- [959dc08c5 的 Windows 运行 52962943595](https://github.com/SOMEBODYJUN/co-work-anl/actions/runs/52962943595) 成功。复用已核验的同一 0.1.2 安装包，在临时机新装，核对 2 份配置、卸载项和唯一进程。WebView2 实测透明背景、无边框、行走、睡眠、长按开心、坐姿、轻抚、右键聊天、设置保存和短叫。核对模型与接口原值留存。[8 张安装后窗口截图](https://github.com/SOMEBODYJUN/co-work-anl/actions/runs/52962943595/artifacts/18328468093) 已下载逐张复看。旧名样本升级证据仍见 52959625915。
- 单独在 Chromium 158 上用模拟窗口接口播放生产前端，向右行走 3 圈，00–07 顺序完整，实测平均约 12 帧/秒。07→00 后腿深浅交替，按默认 256 像素看没有整身跳位，保留原始 8 帧。
- 新增面向解压目录的更新入口和中文说明，继续在一次性 Windows 上复验中文带空格目录、模拟下载标记及无凭据的聊天错误恢复。用户 Windows 和个人模型仍未连接。

### 菠萝之王 · 一键更新与流式聊天回归

- [d9f7c29fd 的 Windows 验收 52963503310](https://github.com/SOMEBODYJUN/co-work-anl/actions/runs/52963503310) 成功。将打包内容放入含空格的中文目录，为更新脚本添加下载区域标记 ZoneId=3，从 `pineapple-update.cmd` 启动 Windows PowerShell 5.1。验证脚本摘要后仅解除该文件的下载标记，新装、2 个配置文件、唯一进程、六动作、右键聊天和设置保存通过。[8 张截图](https://github.com/SOMEBODYJUN/co-work-anl/actions/runs/52963503310/artifacts/18327889259)。已下载并解压核对安装包、更新器哈希、许可证、说明和 UTF-8 BOM。说明改用“指定仓库”，后续说明变更自动同步打包。
- 已安装程序向合成接口配置发送测试文字，Windows 凭据不存在，原生后端在联网前返回缺少密钥，前端显示错误并可清空恢复。独立 Chromium 生产前端结合模拟 Tauri 事件验证中文分段回复、停止、丢弃迟到片段、下一轮排除未完成回答及清空。另在隔离 Rust 工程中直接引用锁定配方产出的 `stream.rs` 和 `error.rs`，依赖版本与校验值均来自原 Cargo.lock，3 项原生测试及其离线复测全部通过，覆盖 UTF-8 逐字节重组、异常响应和取消请求。未向个人模型发送请求。
- 用户 Windows 尚未连接。下一步在用户账户下退出旧桌宠，完整解压[指定成功构建](https://github.com/SOMEBODYJUN/co-work-anl/actions/workflows/pineapple-windows.yml?query=branch%3Awork%2Fai-workstation)的 `pineapple-king-windows-x64.zip`，双击 `pineapple-update.cmd`。按[本机验收说明](pineapple-windows.md)核对旧程序卸载、配置保留、单进程、透明拖动和个人服务。

### 0.1.2 最终交付

[Windows 运行 52964162276](https://github.com/SOMEBODYJUN/co-work-anl/actions/runs/52964162276) 已通过。修正了慢启动时测试参数在聊天和设置窗口加载前提前清理的问题，清理仍在临时机的 finally 中执行。用户安装器保持原摘要。已下载[一键更新 ZIP](https://github.com/SOMEBODYJUN/co-work-anl/actions/runs/52964162276/artifacts/18329147089)，核对 6 个文件，压缩包为 13,099,909 字节，SHA-256 为 `c4c7ef3ae6bceee77ff5164f16745c72d2fb346c5c79e4ba904b706fb3571ac6`。[安装后 8 张截图](https://github.com/SOMEBODYJUN/co-work-anl/actions/runs/52964162276/artifacts/18328309793)。仍须连接用户 Windows，在原账户执行解压后的 `pineapple-update.cmd`，验收原配置、流式服务和桌面拖动。

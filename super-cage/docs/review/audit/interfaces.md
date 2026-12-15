# 首批接口调用链

| 入口与输入 | 去向及权限核对范围 | 持久化和结果 | 先导观察 |
| --- | --- | --- | --- |
| Windows 关闭或重启确认，停止任务编号 | `stopAndExit` 调用停止请求及状态轮询，成功后经 `quitNow` 原生桥关闭窗口。观察要求原任务编号与状态匹配。 | 独立 VM 终态和原始回执需要实机；本批在函数中控制状态回调。 | `L-01.control`、`L-01.status-503`、`L-01.replaced`。[退出](../../../ui/src/quit.js) · [控制器](../../../internal/workbench/server.go#L1113) · [原生窗口](../../../desktop/windows/MainWindow.cs#L601) |
| 桌面附件，选择或粘贴后发送文件和请求编号 | WebView2 选择及宿主上传，控制器转客机 Broker，交付给当前应用。窗口选择与文件目标需绑定到当前操作。 | 新进程读回实际客机附件，分别核对完成前取消和已交付后迟到取消。 | `F-01` 及两个对照。[桥](../../../desktop/windows/MainWindow.cs#L745) · [控制器](../../../internal/workbench/file_input.go#L227) · [客机](../../../internal/cage/desktop-files.py#L158) |
| 桌面文件请求快照，读取待处理项和下载状态 | 工作台读取客机门户快照，经共享响应传输上限。真实 SSH 和原生文件选择器待验。 | 独立读回历史中的每份导出及其哈希。控制器上限由源码核对。 | `F-02` 及短快照对照。[文件快照](../../../internal/workbench/file_input.go#L151) |
| 手机上传，项目、目录、文件、偏移、编号及 SHA-256 | 手机组件分阶段请求，移动接口按项目范围处理。回执夹具复跑与现有 Go 正常路径分别有记录。 | 提交后核对目标文件，读取暂存目录和重复提交结果。 | `F-07` 及两个对照。[客户端](../../../ui/src/mobile-cli/services.mjs#L71) · [控制器](../../../internal/workbench/mobile_uploads.go#L305) |
| 历史查看和永久删除，会话 ID、项目与连接信息 | 会话助手读取连接状态及历史，负责将会话归属映射到操作。使用同项目合成会话核对。 | 读取真正的连接文件及 JSONL 或 zstd 历史。分别比较邻接历史、删除回执和重新读取。 | `S-01`、`S-02` 及对照。[会话绑定](../../../internal/workbench/codex_sessions.py#L382) · [删除](../../../internal/workbench/codex_sessions.py#L1389) |
| 工作台「检测更新」及 Windows 托盘，产品版型和当前版本 | `/api/client/about`、原生更新器及安装说明采用各自的发布来源。观察范围覆盖构建标记和源码链接。 | 目标安装未运行，实际安装包、签名、网络请求和升级结果待验。 | `L-02-source`、`L-02-target`。[工作台处理器](../../../internal/workbench/about.go#L10) · [原生更新器](../../../desktop/windows/AppUpdater.cs#L13) |

继续排查动态分派、平台限定、前端无入口的处理器和仍可达的历史入口。已有实际例子包括最外层分派的控制器身份校验、`codexOnly` 的退役筛选，以及 `handoff` 两个运行模式的实现。[服务入口](../../../internal/workbench/server.go#L385)

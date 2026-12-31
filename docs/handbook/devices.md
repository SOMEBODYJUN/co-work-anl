# 日常电脑、手机和 Hermes

## 我只想下载、查找或者传文件

- 在应用入口点开 **Gopeed**，新建任务，粘贴公开文件地址，选择保存目录。下载中暂停、继续，在已完成任务里打开文件夹。Windows 版把任务库放在程序旁的 `storage`，升级时保留整个目录。浏览器接管从 [Gopeed 官网](https://gopeed.com) 进入对应扩展商店。
- 用 **Everything** 查文件名，用 **ripgrep** 查文本内容。Everything 首次使用先在选项里检查索引范围，排除 `D:\K70 PRO` 和其他不想索引的目录。ES 连接已运行的 Everything。以下示例只查指定目录，先换成真实存在、已授权的资料目录。
- **LocalSend** 两端连同一个可信局域网。手机点发送，选照片或一个测试文件，再选电脑，电脑核对设备名、接受、打开接收目录。若找不到设备，先排查访客网络和无线隔离，只在专用网络允许 LocalSend 通信。发行资源含 Android ARM64 版，其他架构或 iOS 使用[官方渠道](https://localsend.org/download)。
- **SyncClipboard** 桌面端进入「服务器」，设强密码、用户名和端口，开启服务。**电脑本身也要添加账号**，填本机回环地址与该端口。手机进入「设置 → 服务器配置 → ＋ → SyncClipboard 服务器」，用电脑局域网地址、相同账号测试并保存。先复制一段无敏感信息的短句，前台来回切换，测试双向同步。普通 HTTP 只适合隔离可信网络，不向公网开放。同步敏感内容前暂停客户端，关闭不必要的历史记录。
- Android 10 以上后台读取剪贴板另需设备权限。默认使用前台同步或主动分享。后台下载和后台上传分开设置，见[官方说明](https://syncclipboard.top/mobile/sync.html)。发行资源含 Android ARM64 原版。电脑关机时它的内置服务器也会停止。

在工作站根目录的 Windows PowerShell 中执行以下命令。用自定义安装目录时给解析函数加 `-PackagesDir`。

```powershell
. .\scripts\lib\native.ps1
& (Resolve-NativePackage es) -path 'D:\Personal\Study' -n 20 '*.pdf'
& (Resolve-NativePackage ripgrep) -n -F -- '贝叶斯' 'D:\Personal\Study'
.\scripts\devices.ps1 -Action Host
.\scripts\devices.ps1 -Action Phone
```

Host 查询系统版本、可用内存、C/D 盘空间和内存占用前五的进程。Phone 调用已有 Android SDK 的 ADB，只输出连接、待授权、离线数量。非标准安装加 `-AdbPath` 指定已有 adb.exe。USB 调试授权由手机本人完成。

## 我想让 Hermes 帮忙

1. 打开 Hermes Desktop，选择本人已授权的模型提供方。先核对套餐或点数，关闭不需要的计费回退。可以先说「只运行工作站里的 scripts/devices.ps1 -Action Host，告诉我 D 盘还剩多少空间，哪些进程占内存最多」。核对实际工具结果。没有模型授权时，手工运行上面同一条命令。
2. 需要 AI 下载时，在 Gopeed 设置中开启 API 和 MCP，绑定 `127.0.0.1`，启用 API 令牌，记下实际端口。假如端口为 9999，执行 `.\scripts\devices.ps1 -Action Gopeed -GopeedPort 9999`。脚本检查监听进程、回环地址和未授权请求的 401 响应，再启动 Hermes 原生认证。只在 Hermes 隐藏输入提示中粘贴令牌。工具选择输入 `select`，先勾选查询、创建、暂停和继续，保留删除权限关闭。已有同名配置时先核对归属。复查用 `.\scripts\devices.ps1 -Action GopeedTest`。关闭 Gopeed 后接口随程序关闭。
3. 手机微信入口执行 `.\scripts\devices.ps1 -Action Weixin`，在原生 gateway 向导里选择 Weixin，扫码并只允许本人配对。用 `-Action GatewayStatus` 检查状态，确未运行时才用 `-Action GatewayRun` 前台运行。原版按用户配置自动安装 [weixin 插件](https://github.com/NousResearch/hermes-official-plugins/tree/29d4315d151fed9cd4c8c4e196f3dc5007ad4167/weixin)。发行资源另含该提交完整插件源码。若插件已被手动移除，确定仍要使用时由 Hermes 原生命令 `hermes plugins install weixin` 重新接入。插件安装会访问官方目录。凭据留在 Hermes 当前配置的本地 .env 和 weixin/accounts 下，禁止同步。
4. iLink Bot 接收发给机器人的新消息及支持的媒体，无法据此读取全部聊天、收藏或视频号历史。先转发自己有权使用的文章、链接或附件，再让 Hermes 整理标题、出处和待办。链接受限时使用微信原生分享或合法导出的内容。

## 安装与恢复依据

[发行清单](../../delivery/native-packages.json) 列出版本、许可、目标平台、官方来源和摘要依据。16 个随包文件合计 549,779,298 字节，包括 10 个 Windows 便携包、2 个 Android 包、3 个上游源码包及完整微信插件目录。Gopeed 的 GPL 源码与程序一同提供。程序原有第三方声明和 [外部许可证](../../delivery/licenses) 都要随包保留。

[Hermes 官方发行](https://github.com/NousResearch/hermes-agent/releases/tag/v1.1.2) 的 x64 包需要 Windows 11 22621 以上，安装后约 4.55 GB。上游[第三方凭据声明](../../delivery/licenses/hermes-agent-v1.1.2.txt) 限制再分发时使用其 Google OAuth 客户端。统一装配直接从官方取原始签名包，保留原版登录流程。以[上游 x64 摘要及发布者](../../delivery/hermes-windows-autoupdate.json)核对整包，Windows 负责信任验证。手动 MSIX 渠道按版本重新装配更新。已有 Microsoft Store 安装继续使用原渠道。

Docker Desktop 4.103.0 使用[官方用户级安装](https://docs.docker.com/desktop/setup/install/windows-install/)，需要兼容的 Windows 11、WSL 2.1.5 以上和可用虚拟化。软件条款由本人首次打开时处理。仅在需要容器时启动。两个官方接续文件中断后重新运行同一装配入口，保留校验通过的分块。仅在本机网络策略允许时选择 Direct。分块摘要用于恢复，发行者签名另验。

已测的 Gopeed Linux 官方服务通过原生 MCP 返回 10 项工具，合成 4 MiB 文件完成暂停、续传与逐字节核对。Windows 桌面、手机配对及模型登录以实际设备为准。

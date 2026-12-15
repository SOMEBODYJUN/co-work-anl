---
title: Codex Cage 安装与登录
---

Codex Cage 在 Debian 13 客机中打开 OpenAI 官方 ChatGPT 桌面应用。登录后在应用内打开 Codex。也可以安装 Codex CLI，在项目终端使用。Firefox、账号资料和项目都保存在客机或原共享位置。

## 安装或升级

1. 打开 [Windows 安装包构建记录](https://github.com/SOMEBODYJUN/co-work-anl/actions/workflows/codex-sandbox-windows.yml?query=branch%3Acodex-sandbox)，选择已成功的构建，下载其中的 `codex-sandbox-windows-x64-*` 产物。解压后，使用 PowerShell 的 `Get-FileHash -Algorithm SHA256 -LiteralPath '<安装器路径>'` 对照随包的 `SHA256SUMS`。安装器为 `Codex-Cage-<版本>-windows-amd64-setup-unsigned.exe`。构建提交号在 `windows-desktop-build-metadata.json`，产物保留 7 天。
2. 全新安装在 Windows 11 上选择 **Debian 13 x64**，需要开启 BIOS/UEFI 虚拟化和 Windows 虚拟机监控程序平台（WHPX）。覆盖旧版前，先保存工作、停止环境并退出。安装器沿用原登记位置和虚拟磁盘。[Windows 安装前准备](../windows.md#安装前准备)
3. 启动客机。若旧版在首次安装工具时出现 `Unknown Cage tool.`，覆盖升级后选择 **继续安装**，保留原来的安装进度和虚拟磁盘。如提示版本不匹配，在 **设置 → 环境与恢复** 选择 **更新环境组件**。组件更新会停用旧版随装的其他应用服务，保留账户资料和项目文件。随后选择代理节点，等联网自检通过。
4. 在侧栏打开 **ChatGPT / Codex**，选择 **下载并安装**。这一步会补齐独立 Firefox，然后验证 OpenAI 签名的 APT 索引和软件包 SHA-256。下载中断可重试，安装脚本会尝试恢复中断的软件包配置和下载进度。如果 Firefox 的修复提示要求先关闭它，从工具栏关闭后再重试。

## 登录和使用

1. 从 **ChatGPT / Codex** 应用发起登录。选择 Google 时，在自动打开的客机 Firefox 中按网页提示登录和验证。如果 Firefox 提示打开 `codex://`，确认后返回应用。工作台在应用接收回调后切回 ChatGPT。
2. 在应用内打开 Codex，选择项目文件夹并运行任务。共享目录中的改动会写入实际项目文件。
3. 如果使用 **Codex CLI**，先在工作台安装 CLI，并在 ChatGPT 的安全设置中允许设备码登录。使用组织工作区时，由管理员在工作区权限中启用。然后到 **账号管理** 发起设备授权，点击终端显示的链接，在独立 Firefox 输入一次性代码。使用 **返回登录终端** 切回原终端，等它报告成功后再打开 Codex 会话。[OpenAI 设备码登录说明](https://learn.chatgpt.com/docs/auth#login-on-headless-devices)
4. 粘贴时先点浏览器中的目标输入框，再按 `Ctrl+V`。也可以使用 Firefox 工具栏的 **粘贴文本**。工具栏会把剪贴板原文本送入浏览器，设备码开头的零会保留。

## 插件和 MCP

- 在客机里的 ChatGPT 桌面应用中，从 **插件** 安装插件，从 **设置 → MCP servers** 添加 STDIO 或 HTTP MCP。保存后按应用提示重启或新开会话，再发一条实际会调用工具的请求。[OpenAI MCP 设置说明](https://learn.chatgpt.com/docs/extend/mcp?surface=cli#configure-in-the-chatgpt-desktop-app)
- 使用 CLI 的受管账号时，在该账号的 Codex 会话里用 `/plugins` 和 `/mcp` 检查可用工具。也可以退出到同一终端后用 `codex plugin` 或 `codex mcp` 管理这个账号的配置。未绑定账号的普通终端管理自己的 Codex 配置，受管账号的插件安装和私有 MCP 凭据各自保存。

## 登录卡住时

- **失败在哪一步**。Firefox 已打开但网站还在验证时，应用尚未收到回调。如果 Firefox 显示交接失败，从应用重新发起登录。回调失败和网络错误会在工作台显示各自提示。
- **检查线路**。在联网自检通过后，把 [登录线路检查脚本](../../scripts/check-chatgpt-login-route.sh) 放进共享项目目录，从客机终端运行 `sh check-chatgpt-login-route.sh`。脚本采样 `chatgpt.com`、`auth.openai.com` 和 `accounts.google.com` 的 DNS、TCP、TLS 与 HTTP 结果。收到 403 或 429 代表已连到服务端，登录状态以 Firefox 页面为准。
- **反复验证**。记录时间、页面域名、Ray ID 和当时的联网状态。检查 Firefox 网络面板中的失败请求时，保留域名和错误类别即可，授权链接和会话数据留在客机。[Cloudflare 验证排查](https://developers.cloudflare.com/cloudflare-challenges/troubleshooting/challenge-solve-issues/)

## 维护和验收

- 应用工具栏提供更新、关闭和卸载。退出时用 **停止环境** 关闭客机。原虚拟磁盘、共享项目和 Firefox 资料会留在磁盘上。
- 客机流量受出口闸门约束。手动暂停、检测到网络异常或授权过期时，闸门阻断连接。维护作业仅在其临时通道内访问允许的软件源。
- CI 覆盖工作台、Debian 13 真实 Firefox 的本地 HTTPS 授权往返和剪贴板、网络故障、Codex CLI 会话，以及 Windows 安装与卸载。
- 如需回退，停止环境并退出，用原安装器覆盖，再按旧版工作台提示同步环境组件。继续使用原虚拟磁盘和项目目录。

在实际使用的 Windows、Debian 客机和代理出口上，按顺序验收一次完整流程。

| 环节 | 通过条件 |
| --- | --- |
| 安装和升级 | 新环境能启动 Debian 13。覆盖升级后能打开原客机与项目，并完成组件同步。 |
| 登录 | 从 ChatGPT 发起 Google 登录，在 Firefox 完成网页验证。授权返回后，工作台切回 ChatGPT，并显示已登录账号。 |
| 运行任务 | 在应用内用 Codex 打开测试项目，请它创建一个临时文件。实际在原项目目录确认文件内容。如使用 CLI，再从原登录终端完成设备授权并运行一次任务。 |
| 重启和恢复 | 停止环境后重启，已登录账号和项目仍可使用。暂停工作台联网时现有外网连接断开，自检通过后可重新发起请求。 |

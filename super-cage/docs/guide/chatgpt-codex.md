---
title: ChatGPT 与 Codex Linux 应用
---

`codex-sandbox` 基于 Super Cage v0.1.35，将 OpenAI 官方 ChatGPT Linux 应用接入 Debian 13 客机。Codex 在官方应用内打开。Cage 的客机、浏览器、终端、项目共享和网络管理由工作台统一管理。

## 安装和日常使用

1. 在安装包构建记录中打开所需提交对应的成功运行，下载 `codex-sandbox-windows-x64-*`。新构建将未签名的 `Super-Cage-<版本>-windows-amd64-setup-unsigned.exe`、校验文件 `SHA256SUMS` 和提交信息 `windows-desktop-build-metadata.json` 放在同一个压缩包里。解压后，用 `Get-FileHash -Algorithm SHA256 -LiteralPath '<安装器路径>'` 核对校验值。对应源码单独下载，产物保留 7 天。预览版的更新入口也打开此分支的构建记录。预览包沿用 Super Cage 的安装标识，已有安装时会沿用登记的安装位置。[安装包构建记录](https://github.com/SOMEBODYJUN/co-work-anl/actions/workflows/codex-sandbox-windows.yml?query=branch%3Acodex-sandbox)
2. Windows 11 家庭版选 **Debian 13 x64** 客机。此路线需要 BIOS/UEFI 虚拟化和 Windows 虚拟机监控程序平台（WHPX）。先确认本机已有所需功能，详见 [Windows 安装前准备](../windows.md#安装前准备)。
3. 启动环境。首装的 Debian 镜像写入成功后才进入启动路径，复制或解压中断后可重新尝试。如果工作台提示组件版本不匹配，先点击 **更新环境组件**，再完成网络自检。配置好代理后，在侧栏选择 **ChatGPT / Codex**，点击 **下载并安装**。安装程序通过 Cage 的临时软件通道验证 OpenAI 签名的软件索引，按索引下载并核对软件包的 SHA-256。如果传输中断，可重试同一操作继续下载。重试会先尝试完成上次中断的 Debian 软件包配置。
4. 在本机工作台侧栏打开 **独立 Firefox**，首次点击 **下载并安装 Firefox**。可以用它手动访问 Google 登录页或其他网站。返回 **ChatGPT / Codex** 并发起登录时，应用给出的 OpenAI 或 Google 官方授权地址会在同一客机的 Firefox 中打开。按页面提示完成验证和登录，如果 Firefox 询问是否打开 `codex://`，核对后选择返回 ChatGPT。应用收到回调后，工作台会切回 ChatGPT。
5. 在工作台打开需要共享的项目文件夹。项目共享会影响该目录下的真实文件。应用关闭后，登录资料和应用数据留在客机磁盘。Claude Desktop 与 ChatGPT 共用图形会话，切换前请保存并关闭当前应用。
6. 在应用工具栏点击 **更新应用** 或 **卸载应用**。更新通过安装包配置的签名 APT 源。卸载移除应用包，保留客机项目和应用数据。
7. 结束使用时从工作台或托盘选择 **停止环境**。单独关闭图形窗口时，Super Cage 可以继续在后台保留客机和终端。

OpenAI 将 Debian 13 桌面系统列为 Linux 预览版支持平台。Linux 预览版暂未提供 Computer Use。Cage 的 ChatGPT 桌面入口目前仅支持 Debian 13 客机。[OpenAI 安装指南](https://learn.chatgpt.com/docs/linux/linux-app)

## 登录兼容性测试版

本轮修复了 Firefox 首次启动时的授权返回注册和就绪通知时序。首次创建浏览器账户配置目录后再注册 `codex://`，并在图形窗口和授权通道都可用时通知工作台。关闭 Firefox 时先让浏览器写完资料，再结束图形会话。状态读取改为依次完成，避免较早的「未运行」结果覆盖较新的运行状态。打开或关闭 Firefox 期间，后台继续检查网络并为有效授权续期。

后续复查还修复了启动中的 ChatGPT 将授权地址误送到原 Chromium 的路径，以及慢速客机上授权通道过早结束、丢失打开确认的问题。Firefox 的安装状态现在同时检查登录所需依赖；中断的安装会显示「修复 Firefox」，重试时先完成遗留的软件包配置。状态读取失败时可以直接重新检查。更新客机组件后再启动 ChatGPT，确保使用新的授权脚本。

关闭 Firefox 时先通过窗口管理器请求正常关闭，给浏览器保存资料的机会；只有窗口无响应或超时才回退到终止进程。安装或修复 Firefox 会补齐 `wmctrl`，升级后若出现「修复 Firefox」提示，请先关闭 Firefox 并完成修复，再发起新授权。[Mozilla 关于 Linux 终止信号与会话保存的问题记录](https://bugzilla.mozilla.org/show_bug.cgi?id=2086801)

Debian 13 的客机组件现在会核对 Mesa EGL、GLX、DRI 依赖并补齐缺项，包括提供 `libEGL.so.1` 的 `libegl1`。设备检查同时展示实际 DRM 渲染节点和 WebGPU 适配器结果。Windows 默认 QEMU 的图形显示仍由客机 TigerVNC 承担。软件渲染能力、WebGL 和 WebGPU 可用性应以浏览器当前观测为准。

自动检查新增了 Debian 13 的真实 Firefox 图形启动测试。测试容器关闭外网，在本地 HTTPS 测试站点检查原始授权地址交接、刷新与新标签后的 Cookie 和网站存储、以及原生 GIO 的 `codex://` 返回。这套测试使用临时账户、临时证书和合成授权参数。Google 和 OpenAI 的真实账号登录由用户在目标机器上手动验收。

图形测试还检查浏览器能否加载并执行另一个站点的脚本，在同一标签页完成跨站跳转并返回，以及两站各自的 Cookie 和存储是否按预期保留。此测试使用容器内的假站点和一次性数据。真实登录时的出口稳定性、服务端验证和应用接受令牌由实机登录覆盖。

测试证书只安装到临时 Firefox 实际选用的资料目录，不修改产品的证书信任。集成测试通过后，CI 才开始生成 Windows 安装器。上述代码问题会影响登录，但是否解释了某台机器上的 Cloudflare 循环，仍需在该机器上重新登录确认。

登录时从 ChatGPT / Codex 应用发起授权，工作台会自动显示客机 Firefox。授权完成后，若应用还在启动，客机会短暂等待当前会话就绪。若应用已经退出或授权未能交接，Firefox 页面上方会提示重新发起登录。若仍卡在 Cloudflare 页面，授权还没返回应用。此时记录出现问题的时间和 Ray ID，并检查工作台的网络状态，便于区分站点验证与客机断网。

Firefox 支持通过快捷键复制和粘贴文本。先点击网页里的目标输入框，再按 `Ctrl+V`，macOS 工作台可按 `Command+V`。也可点击 Firefox 工具栏的 **粘贴文本**，将本机剪贴板文本送入当前输入框。授权码会保留开头的零。升级此修复后先停止 Firefox，更新环境组件，再重新打开 Firefox，使客机的剪贴板通道生效。

### 使用自己的代理验收登录

1. 选定平时要用的代理节点，等待工作台网络自检通过。把 [登录线路检查脚本](../../scripts/check-chatgpt-login-route.sh) 放进已共享到 Debian 客机的目录，从 Cage 内的终端进入该目录并运行 `sh check-chatgpt-login-route.sh`。
2. 脚本分别通过客机的普通网络路径访问 `chatgpt.com`、`auth.openai.com` 和 `accounts.google.com`。它只输出 UTC 时间、域名和结果，省略 IP、凭据和授权参数。`DNS`、`TCP`、`TLS` 表示对应阶段失败。`HTTPS 403` 或 `HTTPS 429` 表示已完成 TLS 并收到 HTTP 响应，仍需看 Firefox 里的网站提示。工作台的固定出口检查和这三个目标的采样结果可以一起对照。
3. 在 **ChatGPT / Codex** 发起一次 Google 登录，在自动打开的 Firefox 窗口完成授权。验收以应用收到回调、实际完成一个 Codex 任务为准。若仍重复验证，记下发生时间、Ray ID、当时的工作台联网状态，以及 Firefox 网络面板中失败请求的域名和错误类别。避免复制完整授权链接或导出包含会话信息的请求日志。

- **升级**。先保存工作、停止环境并退出 Super Cage。运行 `codex-sandbox` 的 Windows x64 测试安装器进行覆盖安装，沿用原环境和存储位置。打开原 Debian 客机，在 **设置 → 环境与恢复** 中按提示更新环境组件，待网络自检通过后安装 Firefox。Firefox 可以通过关闭后的 **检查 Firefox 更新** 按钮从 Debian 更新。
- **浏览器**。Firefox 使用独立客机账户、独立图形会话与自己的持久资料。画面和键鼠通过 SSH 转发的 VNC 传递。授权 URL 直接传给 Firefox，工作台只接收切换页面通知。Firefox 使用自身的 JavaScript、Cookie、站点存储和证书验证。应用仍通过自身的 OAuth 回调完成授权。客机管理员依然拥有系统级权限。[Google 支持的浏览器](https://support.google.com/accounts/answer/7675428) · [OAuth 原生应用规范](https://www.rfc-editor.org/rfc/rfc8252)
- **Windows 图形**。Windows 预览安装器使用不打开宿主显示窗口的 QEMU，桌面由 Debian 内的 TigerVNC 提供。此配置没有 VirGL DRM 渲染节点，安装 Firefox 时补齐 Mesa 的 EGL、GLX 和 DRI 用户态组件供浏览器自行选择软件渲染。可在 Firefox 的 `about:support` 中查看「图形」。WebGL、WebGPU 的可用性仍由软件渲染能力和浏览器决定。[QEMU VirtIO GPU 文档](https://www.qemu.org/docs/master/system/devices/virtio/virtio-gpu.html)
- **验收**。在 Firefox 标准窗口中手动登录 Google，再从 ChatGPT 发起一次新授权，完成服务端验证并确认返回应用。如果 Cloudflare 仍重复挑战，记录时间、Ray ID、Firefox 版本和发生问题的步骤，用于与服务方排查。保留授权标签的原始会话，避免复制含 OAuth 参数的 URL 到日志或反馈。[Cloudflare 挑战循环排查](https://developers.cloudflare.com/cloudflare-challenges/troubleshooting/challenge-solve-issues/)
- **回滚**。停止环境并退出后，用此前保存的 `codex-sandbox` 预览安装器覆盖安装。打开同一客机，按旧版工作台提示同步环境组件。Firefox 资料会留在客机的 `/var/lib/cage-firefox`。保留环境目录、虚拟磁盘和共享项目目录。

## 隔离和故障恢复

- **图形与凭据**。Claude 和 ChatGPT 走同一套显示、输入、文件门户、密钥环解锁和关闭脚本。应用和浏览器位于同一台客机，浏览器使用独立的客机账号。两款桌面应用都以 `cage` 用户运行，应用各自管理数据。
- **网络**。普通应用流量受客机外的出口闸门约束，由已选 Mihomo 节点转发。DNS 走 Cage 的专用解析通道，UDP 和 IPv6 的直接外联受同一策略限制。软件维护通道仅临时对批准的下载来源开放。
- **网络变化**。发现网卡切换或无法确认绑定时，工作台先禁止续期，再撤销联网授权。即使首次关闸请求失败，旧授权也会在租约到期时失效。失败的绑定保留待恢复状态，按 15 秒间隔重试。安装、更新和启停 ChatGPT 或 Firefox 时，工作台会继续检查网卡绑定和代理状态。检测到绑定异常时关闭联网授权及正在使用的软件源下载通道，允许已经进入本地安装阶段的包管理器完成写入。作业结束后可以重新绑定并检查出口。手动暂停继续生效。出口与已保存策略不一致时，自检会继续阻断业务流量。

## 验证记录

| 项目 | 当前证据 |
| --- | --- |
| 官方包来源与登录协议 | 已下载检查官方 amd64 包 `26.1123.101703` 的元数据、启动文件和签名 APT 源配置。 |
| 工作台与客机脚本 | 前端检查和构建、安装脚本语法、登录回调交接、共享图形启动互斥。浏览器测试模拟了关闭客机浏览器后再次发起登录，以及授权回调后返回 ChatGPT 工作台。 |
| 代理中断后重试 | 已验证失败后保留待恢复状态的单元行为。真实链路切换、故障期间旧连接中断与新连接阻断仍待实机验证。 |
| Windows x64 安装包 | 提交 `7c754841f` 的最新构建已通过安装、重装、卸载及用户数据保留测试，并检查了随包 QEMU 的固件和 WHPX 支持。安装器、SHA-256 校验文件和构建提交信息已上传，产物保留 7 天。[查看该次构建](https://github.com/SOMEBODYJUN/co-work-anl/actions/runs/47416800836) |
| Windows 11 家庭版与 Debian 13 客机 | 仍待在目标设备验证安装器首装、WHPX 启动 Debian 13、客机内安装 ChatGPT，以及重启后的状态恢复。 |
| 真实登录与 Codex | 尚未在 Cage 客机实测首次登录、重启后恢复登录或完成一次 Codex 任务。 |

实机验收时，保持一条到受控测试服务器的长连接，同时记录主机网络、代理和闸门状态。分别测试断开代理、切换 Wi-Fi 与网线、同一无线网卡换网、睡眠唤醒和重新连接后出口变化。同一网卡换网时，适配器名可能保持不变，这种情况要核对后续出口复检与租约生效的时间。每次记录长连接何时关闭，并从客机的浏览器、终端和 ChatGPT 检查新连接。对 DNS、IPv4、IPv6 和 UDP 使用测试目的地与宿主侧抓包核对，最后确认通过新一轮自检后才恢复外联。

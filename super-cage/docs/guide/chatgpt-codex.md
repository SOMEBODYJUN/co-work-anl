---
title: ChatGPT 与 Codex Linux 应用
---

`codex-sandbox` 在 Debian 13 客机中接入 OpenAI 官方 ChatGPT Linux 桌面应用。官方应用内包含 Codex 工作区，图形窗口、项目文件、终端、浏览器和登录资料都留在客机中。

## 使用方式

1. 启动 Debian 13 客机并完成 Super Cage 网络自检。
2. 在侧栏选择“ChatGPT / Codex”，点击“下载并安装”。
3. 安装完成后打开应用，在客机图形窗口中按 OpenAI 官方流程登录。
4. Codex 会使用官方应用内的工作区。关闭应用后，客机磁盘中的登录状态和会话继续保留。

Claude Desktop 与 ChatGPT / Codex 共用一个客机图形显示，同一时间只允许一个图形应用运行。切换前先保存并关闭当前应用。

## 网络边界

ChatGPT / Codex 使用与浏览器和终端相同的客机网络边界，继续经过 Cage 的 Mihomo、DNS、IPv4/IPv6 和故障关闭策略。代理检查失败时不会回退到宿主机直连。

这些机制用于隔离和防止意外泄漏，不能保证第三方平台账号不会触发风控，也不改变平台的地区准入或认证机制。

## 验证范围

当前分支已完成源码集成、前端构建和安装脚本静态检查。Debian 客机首次安装、OpenAI 登录、Codex 线程、代理断开、IPv6/DNS 旁路和 Windows x64 安装包仍需在目标机器上实机验收。

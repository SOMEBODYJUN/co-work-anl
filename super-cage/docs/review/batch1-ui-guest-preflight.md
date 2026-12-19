# 批次 1 UI 与 guest 接口预检

日期：2026-12-19  
范围：`ui/src`、`internal/workbench/remote_gateway.go`、`scripts/guest-os/guest-clipboard-windows`  
结论：本批不修改 UI 或 guest 产品代码。

## 已确认的现状

- `ui/src/client-context.mjs` 目前以 `connection_id` 作为客户端连接代次，`assertConnection` 会拒绝迟到响应。它没有 `environment_generation`、`operation_generation`、`viewer_generation`、`account_epoch` 或统一的 intent/result 对象。
- `ui/src/api.js` 在响应提交后调用 `assertConnection`。上传也只校验连接代次。现有请求没有统一携带批次 1 的 `OperationContext`。
- `internal/workbench/remote_gateway.go` 返回的 `ClientContext` 只有连接、模式、主机和平台等字段。`/api/client/context` 尚未发布批次 1 的四层代次或操作状态。
- `ui/src/remote-hosts.jsx` 在连接身份改变时重新加载页面。这是连接代次变更的 stale 边界，不能视为 pane 切换行为。
- `ui/src/display-session.mjs` 隐藏 pane 时只暂停显示更新，持有可复用的显示流。该模块没有把 viewer 隐藏当成 operation 取消，符合批次 1 的边界。
- Firefox、浏览器上传、文件交付和终端相关调用仍各自拥有 `AbortController` 或局部状态机。它们应在后续 ViewerLifecycle/FileTransaction/FocusManager 批次接线，本批不能用一个 UI header 声称已经解决。
- Windows guest 的 C# RPC 当前没有批次 1 `OperationContext`、`IntentState` 或 `unknown` result 字段。后端本批只新增共享 Go 契约类型，没有对应 guest endpoint 可消费这些字段。

## 本批决策

1. 不在 `api.js` 或 `client-context.mjs` 伪造 `X-Cage-*` envelope。服务端尚未解析这些 header，先发 header 会形成“已接线”的假象，也无法让 guest 回执获得同一上下文。
2. 不把 `viewer_generation` 接入现有取消逻辑。隐藏或切 pane 不应取消仍需继续的上传、下载、登录或终端作业，接线必须和后续 owner/lease 状态机一起完成。
3. 保留现有 `connection_id` stale 防护。连接代次变化时拒绝迟到响应和旧页面回写，属于现有兼容边界。
4. 后续 UI 接线需要服务端先发布可读取、可核对的 context/result 协议，并明确 operation lease 与 viewer generation 的独立生命周期。届时只给支持该协议的入口加 capability gate，缺字段进入 `unknown`，不能默认成功。

## 证据与未运行项

本预检只做源码静态检查，没有重跑此前测试。批次 1 的新契约测试由共享后端实现和独立验证组负责。真实 Windows guest、Firefox/Chromium 切换和大文件长任务仍需要目标机证据。

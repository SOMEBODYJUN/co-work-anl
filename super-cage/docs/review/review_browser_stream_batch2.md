# 第二批浏览器事件流复核

日期：2026-12-19
分支：`codex-sandbox`
范围：Windows 工作台与 Debian 客机 Chromium/Firefox 的浏览器 SSE 心跳、半开连接、快照回退和旧 stream 回调竞态。

## 结论

半开 SSE 是真实可达的用户阻断：旧实现只写 SSE 注释心跳，浏览器的 `EventSource` 不会把注释交给应用；TCP 连接保持 OPEN 时，工作台不会触发 `onerror`，也不会轮询 `/browser/tabs`，因此标签、下载和 active 焦点可以永久停在旧快照。

当前补丁让 guest 发送命名 `heartbeat` 事件，工作台在 25 秒内没有收到命名心跳时关闭当前 stream、触发状态轮询取得完整快照，再通过 stream epoch 建立新连接。每个回调和 watchdog 都检查 `live` 与 generation，旧连接关闭后的排队消息不能覆盖新连接的状态。

## 施工边界

- 只改变浏览器事件流的 liveness，不改变 tab 选择、输入坐标或代理出口。
- 快照回退仍通过现有 `/browser/tabs`，不会把旧 stream 的 active 选择强行写回工作台。
- 文件选择 token 提前消费、终端附件回执和 Wintun 静默丢包属于后续批次，本批没有混入改动。

## 针对性验证

- `node --test ui/src/browser-stream.test.mjs`：2 项通过，覆盖新鲜心跳、缺失心跳和超时边界。
- `npx eslint src/main.jsx src/browser-stream.mjs src/browser-stream.test.mjs`：通过。
- `node --check internal/cage/browser-agent.mjs`：通过。
- `git diff --check`：通过。

标准 Go 测试和完整 UI 套件没有因本批重复运行。真实 Windows WebView2、客机浏览器和代理重连仍需目标机故障注入验收。

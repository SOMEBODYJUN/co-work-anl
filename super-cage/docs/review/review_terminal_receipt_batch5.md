# 第五批终端输入回执复核

日期：2026-12-19
分支：`codex-sandbox`
范围：Windows 工作台终端的文件/图片粘贴、WebSocket 输入队列和用户成功提示。

## 结论

旧流程在 `terminal.paste()` 之后立即显示“路径已插入终端”。浏览器 `ws.send` 只表示本地 WebSocket 已接受发送，服务端是否把内容放入终端输入队列没有回执；半开连接或服务端断开时，Codex 可能没有收到路径而用户已经看到成功。

当前补丁为粘贴生成一次性 receipt，并把它放进输入消息。服务端在 `enqueueInputWait` 成功后把 receipt 放入唯一 writer 的回执队列，回发 `input-accepted`。客户端收到回执后才显示“已送入终端输入缓冲”；连接断开、切换、超时或服务端写回失败会显示未确认并要求用户回到终端核对，绝不自动重放。

旧客户端不带 receipt 时仍按原输入路径工作；新客户端收到旧服务端没有回执时会按未确认处理，避免把发送排队误报成终端已接收。

## 施工边界

- 回执语义是“进入终端输入缓冲”，不冒充 Codex 已执行命令或已处理路径。
- 回执由 `writeTerminalStream` 唯一写者发送，避免 gorilla WebSocket 并发写。
- 输入队列满时，原有 `enqueueInputWait` 背压继续生效；只有真正入队后才发回执。
- 断线不自动重放粘贴内容，避免重复执行命令或重复提交路径。

## 针对性验证

- `npx eslint src/views.jsx`：通过。
- `git diff --check`：通过。
- 当前环境的 `/usr/bin/go` 不是可用的标准 Go 工具链，未宣称 Go 编译或终端 WebSocket 集成测试通过。目标环境仍需验证 ack 成功、半开断线、队列满、ack 迟到和一次性状态提示。

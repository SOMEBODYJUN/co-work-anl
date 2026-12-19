# 第四批 Windows 文件选择 token 复核

日期：2026-12-19
分支：`codex-sandbox`
范围：Windows WebView2 原生文件选择、host 到 guest 的 `upload-files` 调用、失败后的文件重试。

## 结论

旧流程在 `Backend.Json(upload-files ...)` 开始前就删除 `fileSelections`。客机断线、代理重连或 host 到 guest 的上传失败时，工作台随后取消 guest 请求并提示重试，但 Windows 文件选择器的 token 已经丢失，用户必须重新挑选大量文件。

当前实现把 token 变成同步 claim：同一个 token 同时只能由一个目标/请求/连接占用；成功收到 `Backend.Json` 回执后才消费 token；失败时只释放对应 owner，token 保留到原来的十分钟租约。过期清理和 16 项容量淘汰不会删除 in-flight token，全部条目都在传输时会拒绝新选择。

工作台在 Windows native bridge 上保存失败的 selection token。下一次同一目标、同一多选约束且已经创建了新的 guest request 时，显示“重试上次所选文件”。finish 阶段已经拿到 host 成功回执后不盲重试，避免未知成功导致重复交付；不同平台不显示这一 Windows 专用重试入口。

## 不变量

- 失败的 host 上传不会把 selection token 变成可并发复用的 token。
- 重试使用新 guest request，旧请求先按现有取消路径处理，避免重复使用可能含有前缀文件的请求。
- 成功 host 回执后 token 被消费；失败只由原 owner 释放 claim。
- token 仍有界保存并在十分钟后过期，不把本机路径无限留在工作台进程内。

## 针对性验证

- `node --test ui/src/browser-upload-retry.test.mjs`：2 项通过，覆盖新 request/目标/平台匹配和 Windows 之外禁用重试。
- `npx eslint src/browser-uploads.jsx src/browser-upload-retry.mjs src/browser-upload-retry.test.mjs`：通过。
- `git diff --check`：通过。
- 当前环境没有 `dotnet`、`csc` 或 Windows 运行时，未宣称 C# 编译、native bridge、客机断线重试或多窗口并发故障注入通过。目标 Windows 机仍需验证 host failure 保留 token、success 单次消费、同 token 并发拒绝和过期清理。

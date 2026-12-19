# 第六批登录上下文清理复核

日期：2026-12-19
分支：`codex-sandbox`
范围：Agent 登录终端结束、guest 浏览器 login context 回收和异常终止。

## 结论

旧逻辑只为 `loginGuestID == ""` 的终端注册终端结束清理。Agent 登录终端拥有非空 `loginGuestID`，因此依赖 CLI 自己在 `finally` 中调用 `--finish-login`；SIGKILL、CLI 崩溃、宿主机崩溃或 guest 通道中断时，临时浏览器上下文和 cookie jar 会保留到 15 分钟 timer。

当前 `terminalLoginLink` 对所有登录上下文注册同一个幂等 `/login-finish` 回收，仍使用原登录 ID 和终端结束信号。正常 CLI finally 与工作台回收可以重复调用而不会重复保留上下文；异常终止会在终端结束后尽快关闭 guest context，15 分钟 timer 继续作为最后兜底。

## 不变量

- 不把 OAuth URL、token 或 cookie 写入清理请求。
- 清理只使用已绑定的 login ID，不能回收其他终端的上下文。
- Agent 正常 finally 路径保持不变，额外清理是幂等补偿。
- guest API 超时或工作台结束时不阻塞终端关闭。

## 验证边界

- `git diff --check`：通过。
- 当前环境没有可用标准 Go 工具链，未宣称 Go 编译或真实 SIGKILL/guest 断链故障注入通过。目标 Windows/Debian 客机仍需确认 Agent 正常 finally 与终端异常结束的双重 `/login-finish` 都安全幂等。

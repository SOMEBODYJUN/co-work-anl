# 第一批登录修复安全审查

审查范围覆盖 `browser-login.mjs`、`browser-agent.mjs`、工作台的 `terminal_login_link.go`、Claude/Codex `PendingLogin` 恢复逻辑，以及 Agent CLI 的 `cage-open` 登录桥接。本文是只读审查，没有改动实现代码。

## 结论

当前实现对 OAuth 参数的宿主 UI 暴露已经有较完整的隔离。登录页使用独立 BrowserContext，工作台只看到脱敏后的 origin，`workbench-state.json` 跳过登录 tab，OAuth 回调中的 `code`、`state` 和 Science `nonce` 不进入公开 tab 状态。登录请求以 `login` 和 URL 的 SHA-256 指纹关联，重复请求会复用同一上下文，参数变化会先清理旧上下文。Claude/Codex 的账号登记状态通过 `PendingLogin` 持久化，控制器重启后会重新探测并登记，且不会把授权 URL 或 OAuth secret 写入该文件。

本批新增的 `browser-auth-privacy.mjs` 还会对普通 Chromium 导航中的 OpenAI/ChatGPT 授权 URL 隐藏公开 URL，并阻止其成为 restore URL。UI 侧新增了 Chromium login focus 识别和 popup `openerId` 到登录终端的映射。

## 发现

### 中等风险：异常终止时 Agent 登录 tab 最多保留 15 分钟

`terminal_login_link.go` 只为 `terminal.loginGuestID == ""` 的终端注册终端关闭清理。Agent 登录终端拥有非空 `loginGuestID`，因此依赖 Agent CLI 自己在 `agent-runtime.py` 的 `finally` 中调用 `--finish-login`。正常退出和常规信号路径可以清理，但 `SIGKILL`、宿主机崩溃、CLI 被强制终止或 guest SSH 通道中断时，`finally` 不会执行。此时 `LoginBrowser` 的 15 分钟 timer 最终会销毁上下文，但在此之前旧授权 tab 和其 cookie jar 仍可留在 guest 浏览器进程中。

建议工作台在登录终端完成、关闭或观察到 SSH 通道消失时，无条件向对应 `loginGuestID` 发送一次无 URL 的 `/login-finish`。该调用应保持幂等，并继续保留浏览器端 15 分钟 timer 作为最后兜底。不要把 OAuth URL 放入清理请求或日志。

### 低到中等风险：通用 Agent URL 分类使用子串匹配

`terminal_login_link.go` 的 `agentAuthorizationURLOnly` 以 `strings.Contains(lowerPath, token)` 判断路径，token 集合包含 `"cli"`、`"auth"`、`"login"`、`"verify"` 等。于是受信任 host 上的普通路径，例如 `/client`、`/climate` 或 `/docs/authors`，可能被当作登录链接并进入 ephemeral login tab。由于 host 仍然必须来自该 Agent 的 OAuth allowlist，这不是任意外域跳转或 token 直接泄露，但会造成普通网页导航误判，也扩大了可被 Agent CLI 自己触发的登录上下文范围。

建议改为每个 Agent/provider 的明确登录路径集合，或至少按路径段和已知路由匹配，并为普通页面、query 中含 `login`、路径中含 `client`/`climate` 的反例补测试。浏览器侧 `LoginBrowser` 已有 host、scheme、port、userinfo 和长度限制，这部分不应放宽。

### 已修复：普通敏感 URL 的页面标题回显 OAuth secret

审查最初发现 `browser-auth-privacy.mjs` 只负责 `publicURL()` 和 restore selection 的地址脱敏。普通导航到 OpenAI/ChatGPT OAuth 地址时，tab 本身没有 `login` 标记，`displayTitle(tab)` 会读取原始 Chromium `tab.title`。授权页或恶意回调页可以把 `document.title` 设置成 `state`、`code` 或 access token，随后 `publicState()` 会把标题发到工作台事件流。登录上下文创建的 tab 因 `LoginBrowser.tab()` 已强制使用“账号授权”标题，不受这一条影响。

当前工作树已在 `displayTitle()` 中对 `isSensitiveAuthURL(tab.url)` 返回固定的“账号授权”标题，阻断了该回显路径。实现提交前仍应保留普通 tab 的敏感 URL 加 secret title 回归测试。

若本批目标覆盖所有 Agent provider，当前隐私模块只识别 `auth.openai.com` 和 `chatgpt.com`，还应为其他受支持 OAuth host 增加覆盖，或者采用更保守的 secret-bearing query/path 规则。

## 已核对的安全不变量

- **授权 URL 持久化**。`rememberSelection()` 跳过 `tab.login`，登录上下文使用 `disposeOnDetach: true`，`LoginBrowser.tab()` 仅保留 origin。新隐私模块也阻止 OpenAI/ChatGPT 敏感 URL进入 restore state，`displayTitle()` 对敏感 tab 返回固定标题。
- **OAuth state/code 泄露**。登录上下文中的 URL 被归一化为 origin，favicon 请求也因 URL 不匹配而不会附带授权页图标状态。Science 页额外删除 `nonce`、`code`、`state`。新隐私模块覆盖 OpenAI/ChatGPT 的普通敏感 URL，敏感 tab 标题固定为“账号授权”。工作台错误映射记录 route/status，不回显 guest 返回的原始 URL。
- **login context 与 popup 关联**。上下文由 `login` 与 URL 指纹绑定，重复同一请求复用当前页或 popup，参数改变先关闭同一 login 的旧上下文。popup 继承同一个 BrowserContext，并由 `tab()` 统一标为 login。
- **重启恢复**。Claude/Codex 的 `PendingLogin` 只保存随机账号 ID，不保存授权 URL。面板读和账号选择会在无活动登录终端时调用恢复探测，成功后登记身份，失败时保留待处理记录，避免重启后覆盖未确认的登录目录。
- **代理/IP 不变**。登录请求始终从工作台转到 guest `/login-open`，再由 guest browser-agent 导航。浏览器服务受 guest egress gate 约束，启用了 `--force-webrtc-ip-handling-policy=disable_non_proxied_udp`，没有宿主侧直接打开授权 URL 的替代路径。代理节点 revision 变化会关闭 gate 连接并要求重新检查。
- **普通网页路径隔离**。非登录终端的 `guest-open.sh` 仍走 `/new`，登录专用 `CAGE_CLAUDE_LOGIN` 才走 `/login-open`。登录 URL handler 还要求 HTTPS、无 userinfo、无端口和 allowlist host。

## 验证

- `node --test internal/cage/browser-login.test.mjs internal/cage/browser-science.test.mjs` 通过 15/16。唯一失败是测试环境没有 `/tmp`，`mkdtemp('/tmp/science-XXXXXX')` 报 `ENOENT`，不是实现断言失败。
- `npm test`（`ui/`）通过 545/545。
- Go 测试未能执行。当前 `/usr/bin/go` 在此环境中返回 `Go: Unknown option`，工具链入口不可用。

## 后续验证建议

1. 在 guest 中强制 `SIGKILL` Agent CLI，确认终端结束事件会清理对应 login context，而不等待 15 分钟 timer。
2. 覆盖 `/client`、`/climate`、`/docs/authors` 等普通路径，验证不会进入 login tab。
3. 在真实代理节点切换和 gate 过期期间重复登录，观察授权请求只走 guest 出口，并确认失败时不会回退到宿主网络。

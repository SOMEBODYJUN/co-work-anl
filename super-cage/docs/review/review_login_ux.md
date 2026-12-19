# 第一批登录 UX 独立审查

日期：2026-12-19  
范围：Windows WebView2 工作台、客机 Chromium/Firefox 登录焦点、OAuth popup 回返终端，以及 `activeRef`、`desktopFocusRevision` 和登录上下文的异步边界。

## 结论

当前差异经过静态复核和针对性测试后，未发现仍可复现的第一批登录 UX 阻断项。以下修复点已经接线并覆盖了对应的客户端状态路径。

- Chromium 登录页的焦点判断只依赖 `login` 和当前 `active` tab，不再要求 `native_window`。这覆盖了 Windows WebView2/Chromium 公共 tab 记录没有该标记的情况。
- OAuth popup 通过 `openerId` 继承原登录页到登录终端的映射。EventSource 和 `/browser/tabs` 轮询两条发布路径都调用 `extendLoginReturns`，多级 popup 也能继续传递映射。
- 登录页获取焦点时递增 `desktopFocusRevision`，因此较早发出的设置、内部页或浏览器打开请求在回执迟到时不会重新夺回登录页焦点。
- 登录 popup 只在登录浏览上下文内被标记为 `login`。普通 Chromium tab 不会被错误纳入登录返回链。
- 手动访问的 OpenAI/ChatGPT 授权 URL 不再进入恢复选择，公开 tab URL 通过 `safeAuthPublicURL` 清除 query 和 fragment。新增隐私模块已由 `internal/cage/guest.go` 嵌入客机服务。

## 重点检查

### WebView2 与 Chromium/Firefox

`ui/src/main.jsx` 的浏览器事件处理使用 `browserFocusIsLogin`。收到 Chromium 登录 tab 的焦点事件时，工作台不会因缺少 `native_window` 而保留旧 pane。`desktopFocusRevision` 在 Firefox/ChatGPT 桌面交接和 Chromium 登录页交接时都形成新的焦点边界。

Windows 原生壳层仍通过 WebView2 的 `NewWindowRequested` 拦截工作台页面的新窗口。登录授权页在客机浏览器链路中打开，当前差异没有改变该原生壳层策略，也没有证据表明应由 WebView2 直接承载客机 OAuth popup。

### OAuth popup 回返

`internal/cage/browser-agent.mjs` 只向公开 tab 状态提供登录 tab 的 `openerId`。UI 侧仅对 `login` tab 传播返回映射，终端关闭或授权页关闭后由 `pruneLoginReturns` 清理。未发现通过普通 tab 或旧 terminal ID 认领登录回执的路径。

### 异步回执与 active 引用

浏览器 tab 选择仍检查 `activeRef.current` 与 `desktopFocusRevision`。登录页聚焦新增同一 revision 失效动作，覆盖了设置页、内部页和新浏览器 tab 请求在登录回调后迟到的情况。隐藏 pane 仍只影响 viewer 展示，不会取消登录上下文或浏览器连接。

## 验证

- `node --test internal/cage/browser-login.test.mjs internal/cage/browser-auth-privacy.test.mjs ui/src/login-terminals.test.mjs`，21 项通过。
- `cd ui && npm test`，545 项通过。
- `cd ui && npx eslint src/main.jsx src/login-terminals.mjs`，通过。
- `cd ui && npm run build`，此前构建与资源校验通过，329 个前端资源已验证。
- `node --check` 已覆盖 `internal/cage/browser-agent.mjs`、`internal/cage/browser-login.mjs` 和 `ui/src/login-terminals.mjs`。模块加载在缺失 guest 配置文件时停止于配置读取，未再出现 named export 错误。

## 仍需保留的证据缺口

本审查是源码和测试审查，没有 Windows 11 + WebView2 实机、Windows host + Debian guest 实机或真实 Firefox/Chromium OAuth popup 往返抓焦点证据。因此施工方案要求的目标机验收仍应标记为 `unverified`，不能把本文件当作实机放行签字。

另有账号登录上下文的异常终止清理问题属于安全审查范围，不影响本文件对焦点和回返行为的结论，应由安全审查单独跟进。


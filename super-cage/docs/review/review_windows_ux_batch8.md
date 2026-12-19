# 第八批 Windows 操作体验复核

日期：2026-12-19
分支：`codex-sandbox`
范围：浏览器快速切换的 active 归属、Firefox 独立浏览器的文件/图片粘贴。

## 结论

本批发现两条用户可见阻断：

1. 快速点击浏览器 A→B 时，A 的迟到 `/browser/activate` 回执或旧事件可能夺回 active；失败也不回滚，重载还会持久化未确认的目标。
2. Firefox 独立浏览器明确拒绝图片和文件粘贴，用户查资料时必须切回 Chromium。

当前修复为浏览器激活增加用户意图 epoch、串行 activation 请求和最后一次点击优先；只有最新意图成功才写 active 持久化，失败回到此前确认目标。旧事件在最新 pending 期间不能覆盖 UI。

Firefox 的 `cagePasteContent` 复用现有 `sendFiles`/`sendImage` 到 desktop 文件服务，文字仍走原有文本路径；目标切换时传输会按现有 valid 检查取消。

## 针对性验证

- `npx eslint src/main.jsx src/views.jsx`：通过。
- `git diff --check`：通过。
- 当前环境没有标准 Go/.NET 工具链，未宣称浏览器激活竞态、Firefox 多文件粘贴或断线目标切换的实机集成测试通过。目标 Windows 机需验证 A→B 快速点击、A 迟到/B 成功、A 失败回滚，以及 Firefox 文字/图片/单文件/多文件路径。

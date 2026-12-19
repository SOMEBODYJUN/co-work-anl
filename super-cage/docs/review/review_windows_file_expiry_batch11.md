# 第十一批 Windows 文件打开与 chooser 生命周期

日期：2026-12-19
范围：Windows Desktop 文件打开请求过期提示、原生 chooser 提交期间的跨窗口取消。

## 实现

- 未认领的文件打开请求在 60 秒后先进入五分钟的 `expired` 可见状态，工作台提示用户回原应用重新打开，不再把过期当成空列表静默丢失。
- `files-open` 的过期回执显式返回 `expired`，重复完成不会触发文件打开。
- chooser 的轮询清理和取消路径都跳过 `Submitting`，旧工作台窗口不能在另一个窗口提交期间关掉原生 dialog 或删除附件 batch。
- 提交失败后 `Submitting` 复位，用户仍可按原有取消路径安全清理；会话失效和超过 30 分钟仍有界回收。

## 验证

- `npx eslint src/browser-downloads.jsx` 通过。
- `git diff --check` 通过。
- 当前环境没有 Windows/.NET 工具链，未宣称 C# 编译或双窗口原生 chooser 故障注入通过。目标 Windows 机需验证过期状态可见、提交期间旧窗口取消被拒绝、失败后可清理。

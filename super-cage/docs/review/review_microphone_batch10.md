# 第十批受控麦克风输入施工

日期：2026-12-19
分支：`codex-sandbox`
范围：Windows host 工作台麦克风、Debian guest Pulse source、Firefox/Chromium getUserMedia 输入。

## 实现

- Windows WebView2 只对 Cage 工作台 origin 放行 Microphone 权限，其他页面仍拒绝。
- 工作台新增用户点击开启/关闭麦克风按钮。采集只在用户动作后启动，转换为 48 kHz、16-bit、mono PCM，通过认证工作台 WebSocket 发送。
- backend 限制单个麦克风会话，固定写入 guest 的 `/var/lib/cage-audio/microphone.pcm`，只接受二进制 PCM，不接受命令或路径。
- guest PulseAudio 预先配置固定 `module-pipe-source`、`cage_microphone` 默认 source，模块加载仍被禁止，FIFO 由受控目录和权限管理。
- 窗口隐藏、切换、断线、组件禁用或用户关闭都会停止采集并关闭 WebSocket/设备轨道。

## 验证

- `node --test ui/src/audio-input.test.mjs`：2 项通过，覆盖 PCM 边界与重采样。
- `npx eslint src/audio-input.js src/audio.jsx src/main.jsx`：通过。
- `git diff --check`：通过。
- 当前环境没有标准 Go、C# 或 Windows/guest 运行时，未宣称 WebView2 权限、Pulse source、Windows 设备和 Firefox getUserMedia 实机验证通过；目标机需验证用户授权、设备切换、隐藏撤销和断线恢复。

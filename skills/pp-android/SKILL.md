---
name: pp-android
description: "在已授权 Android 设备上投屏和执行受限操作。"
---

# 手机操作

只允许本人配对，登录与敏感确认由本人完成，不绕过锁屏限制。

## 入口

- 手机确认 USB 调试后使用 scrcpy。
- adb devices 只读核对，再按需挂载 Mobile MCP。

## 可单独选择的动作

### 投屏 · `mirror`

用 adb devices 确认目标设备，隐藏序列号。确认手机上的 USB 授权后，用 scrcpy 进入手动投屏。

### 检查移动界面 · `mobile`

在本人指定的非敏感页面用 Mobile MCP 读取结构或执行测试操作，核实结果后断开会话，报告权限范围。

## 验收

- 确认目标设备、撤销调试授权并断开连接。

## 上游依据

- [adb-mirror](https://github.com/Genymobile/scrcpy/tree/04ef9f60945843dd14b3a10ae8c1c6d40d71a224)
- [mobile-mcp](https://github.com/mobile-next/mobile-mcp/tree/6c2931587fba1ac44c46d5b8bdf11419cd645998)

用 `pp run-recipe <id>` 预览相关配方。可用编号有 `scrcpy-windows`。

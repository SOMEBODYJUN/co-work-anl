---
name: pp-clipboard
description: "检查跨设备剪贴板端点与敏感内容隔离。"
---

# 跨设备剪贴板

只接入本人可信端点，不能可靠过滤敏感内容时暂停同步。

## 入口

- SyncClipboard 设置
- 仅在已授权终端间使用，不同步口令、令牌或验证码。

## 可单独选择的动作

### 验证同步 · `pair`

核对两端地址与信任范围，用自造测试文本验证双向同步和延迟，不采集真实历史记录。

### 检查暂停状态 · `pause`

在处理密码、验证码或隐私信息前核对两端暂停状态，用第二段测试文字确认停止，完成后按本人要求恢复。

## 验收

- 测试普通文字与关闭同步，确认凭据隔离。

## 上游依据

- [syncclipboard](https://github.com/Jeric-X/SyncClipboard/tree/a81f296b22f6d6304402cf85aab073e7e20710a1)

用 `pp run-recipe <id>` 预览相关配方。可用编号有 `syncclipboard-windows`。

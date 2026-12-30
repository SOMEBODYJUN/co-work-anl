---
name: pp-transfer
description: "在同网授权终端之间直接传文件。"
---

# 局域网直传

先核对设备别名和收件方。不要关闭接收确认，公开网络下不传敏感材料。

## 入口

- LocalSend 电脑和移动客户端
- 先确认设备身份再发起传输。

## 可单独选择的动作

### 局域网直传 · `send`

列出目标设备、文件名和大小，确认接收方后通过 LocalSend 传输，完成时核对文件数量与摘要。

### 检查发现问题 · `diagnose`

核对同网状态、客户端权限、防火墙允许范围和接收端在线状态。仅报告必要改动，不关闭安全防护。

## 验收

- 同网传虚构样本，两端核对大小和文件摘要。

## 上游依据

- [localsend](https://github.com/localsend/localsend/tree/0ec50e5829e8cdb3e8b53379b25edccbdb42f47d)

用 `pp run-recipe <id>` 预览相关配方。可用编号有 `localsend-windows`、`localsend-cli-windows`。

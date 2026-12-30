---
name: pp-maodie
description: "只做快捷聊天，接口和历史与两个 Agent 隔离。"
---

# 桌面快捷问答

不给聊天窗添加工具执行、文件上传或自动记忆。关闭保存并不阻止对话内容随请求发送。

## 入口

- 右键桌宠 → 聊天 → 设置
- 独立 HTTPS Chat Completions 流式接口，无执行权限。

## 可单独选择的动作

### 核对服务 · `connect`

按服务商文档核验 Base URL、模型名、计费、/models 和流式 /chat/completions 支持。只由用户在系统凭据界面录入独立 Key。

### 快速回答 · `chat`

只依据我输入的内容回答。遇到需要查文件、运行命令或代我操作的请求，请写出可交给专业宿主的简短文字，保留我原来的限制。

## 验收

- 使用非敏感文字验证流式回答、取消及清空历史。
- 向桌宠拖放测试文件后文件仍在原处。

## 上游依据

- [maodie](https://github.com/LiYuuuuy/maodie-desktop-pet/tree/4ce34b1ca20b10f1b20a3955a742a1c5d3381e0c)

用 `pp run-recipe <id>` 预览相关配方。可用编号有 `maodie-build`。

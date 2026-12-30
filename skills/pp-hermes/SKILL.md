---
name: pp-hermes
description: "整理日常事务、核对授权，把专业工作交给对应项目。"
---

# 贾维斯

个人资料按事项最小化。确认服务商的数据处理条款前，私人流水、病历和联系人不进入云端。

## 入口

- 官方 Hermes Desktop → Settings → Providers → Accounts
- hermes doctor 后核对 hermes tools 与模型授权。

## 可单独选择的动作

### 整理待办 · `intake`

按我的原话归类这次输入，注明时间、对象与缺失字段。先给出可核对的草稿，未经授权不写日历、不联系他人。

### 交给专业项目 · `handoff`

提取专业任务目标、项目路径、已批准输入、限制和验收方法。只在指定工作区交给 Antigravity，回传成果路径与未决项。

### 审阅记忆 · `memory`

把稳定偏好与临时决定分开，列出拟保留、改写和移除的项。变更长期记忆前逐项核对，不把凭据写进记忆。

## 本机操作

在官方客户端核对模型来源。Google AI Ultra 试点的初始结束日为 2027-01-09，资格与数据条款见 [官方公告](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents/) 和 [Hermes 提供商文档](https://hermesagent.com/docs/guides/google-gemini)。额度用尽后不切换付费后端。

## 验收

- 空白对话能响应且未启用付费回退。
- 模拟事务只生成草稿，未经确认不外发。

## 上游依据

- [hermes](https://github.com/NousResearch/hermes-agent/tree/bd18357fd4bdbdde20fa5d9738aa90e252334257)

用 `pp run-recipe <id>` 预览相关配方。可用编号有 `hermes-check`、`hermes-windows`。

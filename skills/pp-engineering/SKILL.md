---
name: pp-engineering
description: "按现有工程约束组织专业设计、实现与质量回归。"
---

# 专业开发与评估

优先沿用原生项目。Google Agents CLI 仅复用所需 Skills，避免启动云资源或同时启用多个持续钩子。

## 入口

- 项目内选择设计、构建与评估工具。
- 按需挂载官方 Skills，以合成样本做质量回归。

## 可单独选择的动作

### 设计 Agent · `design`

选择 Context Engineering 与 Google Agents 技能，定义目标、最小工具集、输入输出、失败处理和人工交接点。现有 Agent 足够时直接复用。

### 执行工程 · `build`

按 Superpowers 的适用方法先复现目标行为，完成最小改动，运行对应测试和构建。新项目才考虑 Tauri 模板。

### 比较质量 · `quality`

对正常、歧义和短修正样例建立期待结果，使用原项目测试或 Promptfoo 本地用例比较新旧表现，报告失败原文与证据。

## 验收

- 验证单一项目上下文、测试报告并确认无云资源创建。

## 上游依据

- [superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195)
- [context-engineering](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering/tree/0129d834c3f03effb7567ab54560ab67c5aa4048)
- [agents-cli](https://github.com/google/agents-cli/tree/e03bee121cbfe5761964b3ddbdc1ac252f45b756)
- [agent-dock](https://github.com/gjellerup1857/antigravity-agent-dock/tree/b30c14da9804b0e7322e61323b20720b8b689a90)
- [promptfoo](https://github.com/promptfoo/promptfoo/tree/a43654ae0058028ed9c0238ce8e309619b211654)
- [tauri-template](https://github.com/dannysmith/tauri-template/tree/8e0db1e348cfcb32ac8a4cf2af733f282e8cc629)

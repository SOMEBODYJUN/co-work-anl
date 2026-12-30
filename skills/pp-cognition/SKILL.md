---
name: pp-cognition
description: "把零散想法组织为有依据、可修订的个人观点。"
---

# 个人认知

分开本人的原话、外部资料与模型推断。只在确认过的笔记范围内建立连接。

## 入口

- Obsidian → Cognition
- 从已选笔记抽取观点与依据。

## 可单独选择的动作

### 提炼观点 · `extract`

从指定笔记抽取观点、事实依据、疑问与反例，保留原句、日期和文件内位置，不把一次想法写成稳定偏好。

### 追踪修订 · `revise`

逐条比较新旧观点与证据，标出相容、修订、冲突和待验证项。在副本中建立双向引用并保留旧版本。

## 本机操作

本机工作流为 `workflows/cognition-capture.json`，可用只读 MCP 的 `workflow_template` 按 `cognition-capture` 查看。按实际运行结果记录证据。

只接收已获准的单个文件。需要本地留档时用 `python scripts/inbox.py <文件> --kind note --dest <私有收件目录>`，对同一内容复用记录，保留人工修改。

## 验收

- 观点与引用逐项回到本人原文。

## 上游依据

- [obsidian-skills](https://github.com/obsidianmd/obsidian-skills/tree/43d0e1faa2c671b07264cfd5e2406d6f5745eba5)

用 `pp run-recipe <id>` 预览相关配方。可用编号有 `obsidian-agy`、`obsidian-hermes`、`obsidian-windows`。

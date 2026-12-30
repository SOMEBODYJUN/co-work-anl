---
name: pp-obsidian
description: "校订指定库的笔记，用官方 Skills 维护 Markdown、Bases 和画布。"
---

# Obsidian 笔记

官方插件 skills 位于 plugins/obsidian/skills。Easy Typing 负责输入，Linter 只做确定性格式整理。

## 入口

- https://obsidian.md/download
- 通过官方插件读取指定库的副本，校订时先展示差异。

## 可单独选择的动作

### 校订表达 · `proof`

对所选笔记副本逐段给出原文、建议、理由和置信度。保护专名、引用、双链、属性、公式与代码，风格修改单独列出，保留原稿。

### 组织页面 · `layout`

用库内现有风格整理标题层级、段落节奏、提示块和索引。检查悬空链接、图片路径及公式预览，给出可撤销的差异。

### 组织知识图谱 · `canvas`

选取我指定的笔记建立 Canvas 或 Bases 草稿。逐条核对节点文件、筛选字段和边的依据，对推断关系单独标注。

## 本机操作

本机工作流为 `workflows/cognition-capture.json`，可用只读 MCP 的 `workflow_template` 按 `cognition-capture` 查看。按实际运行结果记录证据。

## 验收

- 在临时库验证 Markdown、Canvas 和 Bases，确认可以恢复原稿。

## 上游依据

- [obsidian-skills](https://github.com/obsidianmd/obsidian-skills/tree/43d0e1faa2c671b07264cfd5e2406d6f5745eba5)
- [obsidian-linter](https://github.com/platers/obsidian-linter/tree/6d63f48371cf60bfe33d4a1f818f12fadcceb38c)
- [obsidian-typing](https://github.com/Yaozhuwa/easy-typing-obsidian/tree/e06f0fa77e3714831c869fe3d2a06e3038163117)

用 `pp run-recipe <id>` 预览相关配方。可用编号有 `obsidian-agy`、`obsidian-hermes`、`obsidian-windows`。

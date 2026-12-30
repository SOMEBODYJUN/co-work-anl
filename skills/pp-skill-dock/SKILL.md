---
name: pp-skill-dock
description: "在当前专业项目挂载所需能力并检查回写差异。"
---

# Skill Dock 内部面板

共享卡片提供文本引用。宿主接受指令后才可能执行，拖入本身不会发出请求。

## 入口

- Antigravity 侧栏 → Skill Dock
- 用 /skill-dock 检查分层、项目开关及回写差异。

## 可单独选择的动作

### 组合子动作 · `compose`

在 Skill Dock 中只展开与当前任务有关的卡片，依序选取子动作并列出中间产物与各自验收点。附入当前对话前检查敏感路径。

### 检查项目副本 · `diff`

对工作区与总库做逐文件比较，区分项目特例和可共享改进。回写前保留不冲突的旧版本，出现并发更新时暂停写入。

## 验收

- 在空项目启用一项再停用，检查全局库未被静默改写。

## 上游依据

- [skill-dock](https://github.com/gjellerup1857/antigravity-skill-dock/tree/914e56617666b12a98cda1bd21b34da87297e9e6)

用 `pp run-recipe <id>` 预览相关配方。可用编号有 `skill-dock-build`、`skill-dock-install`。

---
name: pp-workspace
description: "通过官方 gwscli 处理任务、日历、邮件与云盘。"
---

# Google Workspace

先检查 gwscli version 和单服务帮助。Workspace 的读写授权与模型推理授权分开。

## 入口

- https://developers.google.com/workspace/guides/workspace-cli
- 用官方 gwscli 逐项授权 Tasks、Calendar、Drive、Gmail。

## 可单独选择的动作

### 整理待办和灵感 · `tasks`

把行动项、随手灵感与长期计划分开。待办和灵感先整理为 Tasks 草稿，保留原话与明确日期，长期计划附笔记索引。

### 核对日程 · `calendar`

只读查询所选日程，标出重叠、时区及路上时间。提出调整方案，不自行重排或邀请。

### 起草邮件 · `mail`

仅据指定邮件线程和文件准备回复，确认收件人、附件和共享权限，发送与共享须明确授权。

## 验收

- 只读测试日程和待办，分开记录读写授权范围。

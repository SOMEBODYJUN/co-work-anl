---
name: pp-monica
description: "在本机 Monica 维护经批准的联系人与往来。"
---

# 家庭与联系人

使用本机 /docs/api 或 /docs/mcp 核实实际版本。联系人、家庭关系和备注在本机处理。

## 入口

- http://127.0.0.1:8065
- 先读取本机 /docs/api 与 /docs/mcp，按最小权限接入。

## 可单独选择的动作

### 查找联系人 · `lookup`

只按指定姓名或关系查询本地 Monica，列出识别对象所需的最少字段。同名先核对，避免披露无关联系人信息。

### 起草往来记录 · `journal`

从我给的文字中提取已确认的日期、事件、参与人和待办，分别列明推断项与拟写入联系人记录，写入前先复核。

## 验收

- 创建虚构联系人，验证备份恢复和授权范围。

## 上游依据

- [monica](https://github.com/monicahq/monica/tree/330b2ba37cb03d3ab44cacf2e7f28a30512e4e63)

用 `pp run-recipe <id>` 预览相关配方。可用编号有 `monica-init`、`monica-up`、`monica-stop`。

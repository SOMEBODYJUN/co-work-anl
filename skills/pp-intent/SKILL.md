---
name: pp-intent
description: "保存原始消息、短修正和逐项验收依据。"
---

# 意图与执行边界

用 scripts/workflows.py --file 指向仓库外的本地记录，按 init、amend、requirement、step、record、verify 维护。Goal Skills 辅助明确目标，Agent Watchdog 可复核已授权会话，语义仍需逐项判断。

## 入口

- 人工预览目标、范围、限制和完成条件。
- 用原话映射和后续短修正复核产物，按需审阅 Goal 与 Watchdog。

## 可单独选择的动作

### 建立原话映射 · `map`

保持原句和消息顺序。每个要求引用逐字片段，单列解释、禁止事项和验收方式。不得把我的举例升级成硬约束。

### 合并短修正 · `amend`

把新的短句作为独立消息追加。指出它具体替代的要求编号，将其他仍有效的要求原样保留，列出因此需要重测的步骤。

### 审计交付 · `verify`

将每个生效要求对应到步骤、证据、消息版本和结果。复核原句与产物的实际含义，区分未通过、未验证和仅限实机验证，避免把结构检查当成语义保证。

## 本机操作

本机工作流为 `workflows/intent-preservation.json`，可用只读 MCP 的 `workflow_template` 按 `intent-preservation` 查看。按实际运行结果记录证据。

例如原话“只整理周一和周二的笔记，保留公式”，补充“只看周二”。用 amend 追加消息，再用 requirement --supersedes 替代日期范围。保留公式继续生效，新结果须基于最新消息重验。

## 验收

- 短修正保留其余原始诉求，持续执行不重复触发。

## 上游依据

- [goal-skills](https://github.com/DOIT-Ben/goal-skills/tree/da3b931ed152537b6614ad7b4b3a5e0c6692c3d8)
- [agent-watchdog](https://github.com/BuilderIO/skills/tree/575d0376f8adf9bc87b2f5b1a18f3e2d3d7dde6d)
- [persistent-mode](https://github.com/caruno-git/antigravity-persistent-mode/tree/36f8170b501820a1d837d51bd346f909861dffa3)

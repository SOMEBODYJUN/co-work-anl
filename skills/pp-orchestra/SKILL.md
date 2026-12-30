---
name: pp-orchestra
description: "按题目选择研究构思、证据审查和论文表达技能。"
---

# 科研技能

在 21-research-ideation 与 20-ml-paper-writing 中按需取用。证据评估只取 scientific-critical-thinking，遵守材料访问范围。

## 入口

- 在能力库选择所需的研究技能。
- 仅挂载当前项目需要的 SKILL.md 和对应依赖。

## 可单独选择的动作

### 梳理研究问题 · `question`

基于已选资料区分已知结论与开放问题，写出范围、可检验假设、反例条件及缺失证据，保留原文定位。

### 审阅论证 · `audit`

按 scientific-critical-thinking 检查证据质量、统计前提、偏倚和替代解释，制作主张与证据对应表。没有找到的文献不要补写。

### 修订论文 · `writing`

采用合适的写作 Skill 检查章节、图表与主张能否相互支撑。将措辞建议和还需补实验或引用的部分分开。

## 本机操作

本机工作流为 `workflows/research-experiment.json`，可用只读 MCP 的 `workflow_template` 按 `research-experiment` 查看。按实际运行结果记录证据。

## 验收

- 用合成资料核实选中技能的输入、输出与来源引用。

## 上游依据

- [orchestra](https://github.com/Orchestra-Research/AI-Research-SKILLs/tree/773a52944ba4747a18bd4ae9ade53fff041adcbc)
- [scientific-skills](https://github.com/k-dense-ai/scientific-agent-skills/tree/cf1d86a151032053f89089b79f24642240b754cb)

用 `pp run-recipe <id>` 预览相关配方。可用编号有 `orchestra-check`。

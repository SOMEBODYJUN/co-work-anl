---
name: pp-genmedia
description: "从脚本到镜头安排，按授权素材制定制作与剪辑计划。"
---

# 艺术工作站

Flow 官方积分、Vertex AI 账单和 Remotion 授权分别核实。未确认预算不启动云生成或部署。

## 入口

- https://labs.google/fx/tools/flow
- 优先使用已有官方权益。GenMedia 仅准备本地清单。

## 可单独选择的动作

### 编排分镜 · `story`

按题材与总时长拆出镜头号、景别、画面、对白和时长，登记素材授权与角色连续性。

### 核算资源 · `estimate`

分工具列出每镜工作量、重试假设、已有权益和额外费用。未核实额度留空，不发起云请求。

### 制作剪辑表 · `edit`

用已授权素材制定 Remotion 本地剪辑计划，逐镜核对帧率、声音权利、字幕与转场。

## 本机操作

本机工作流为 `workflows/creative-project.json`，可用只读 MCP 的 `workflow_template` 按 `creative-project` 查看。按实际运行结果记录证据。

## 验收

- 确认分镜、权利记录和成本估算，不部署云项目。

## 上游依据

- [genmedia](https://github.com/GoogleCloudPlatform/genmedia-creative-studio/tree/839a486107f2900da318d5ef8d50545d7de361ba)
- [remotion](https://github.com/remotion-dev/remotion/tree/f215c210d0047340c37a5050b02f26254be4cd7d)

用 `pp run-recipe <id>` 预览相关配方。可用编号有 `genmedia-prepare`、`remotion-prepare`。

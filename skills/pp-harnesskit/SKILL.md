---
name: pp-harnesskit
description: "从外部检查能力来源、重复安装和更新影响。"
---

# HarnessKit 外部管理

先在 Agent Paths 核实客户端。正式插件与 Hook 归各宿主控制，同一个配置文件只由一个入口修改。

## 入口

- HarnessKit 桌面版 → Agent Paths
- 外部审计、来源和更新管理，按当前客户端能力写入。

## 可单独选择的动作

### 检查重复能力 · `audit`

在 HarnessKit 及共享目录比对项目、用户、内置三种来源，标记重名、过期和重复激活。先报告路径和哈希差异，保留用户改动。

### 评估更新 · `update`

对选中组件比较锁定提交、官方版本和本机修改。给出备份、补丁复测和回退步骤，不批量覆写两个入口的配置。

## 验收

- 在测试项目检测 Hermes 和 Antigravity，同一技能不重复安装。

## 上游依据

- [harnesskit](https://github.com/RealZST/HarnessKit/tree/1573269b3e572d3891db726ab53fcc6bba2384d7)

用 `pp run-recipe <id>` 预览相关配方。可用编号有 `harnesskit-build`。

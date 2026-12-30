---
name: pp-handbook
description: "按任务给出真实的人工入口、命令及验收方法。"
---

# 工作站使用手册

以 docs/installation.md、docs/integrations.md、docs/upstreams.md 和本机清单为准。不要把目录收录或预览成功当成已经安装。

## 入口

- docs/installation.md
- 从本机目录查真实入口、配方和验收。

## 可单独选择的动作

### 查使用教程 · `guide`

通过 list_stations 和 get_skill 定位我指定的功能。说明人工入口、可用子动作、所需权限、本机验收和回退方式，命令先预览。

### 诊断故障 · `trouble`

按目录校验、环境预检、源码、构建、授权及终端运行划分故障。只索取脱敏错误摘要，给出可逆检查步骤与复验标准。

## 本机操作

在已初始化环境使用 `pp plan --profile all` 查看站点，用 `pp run-recipe <编号>` 预览。仅明确要求执行时追加 `--apply`。通过 `pp doctor` 区分程序缺失与待登录。

## 验收

- 输出最短操作路径、成功标志与恢复办法。

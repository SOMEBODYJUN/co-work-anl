# Personal Proxy · 施工设计基线

日期：2026-12-30。适用分支：`work/ai-workstation`。

## 本轮交付范围

完成第 3 步（施工前专业复核）、第 4 步（基础设施与共享能力库）、第 5 步（各工作站的可重放安装与必要开源改造）。本仓库交付的是已有软件的装配工程：锁定来源、安装工具、共享 Skills、宿主适配、工作流、验收和中文手册。每个软件保留自己的原生界面和账户体系。

Windows 实机安装、设备配对、用户账户登录、真实数据和权益核验属于下一阶段。云端的通过记录不能替代这些实测。所有状态必须能指出验证命令或证据；不承诺“零 bug”。

## 已冻结的职责

| 层 | 选型与职责 |
| --- | --- |
| 私人管家 | Hermes Agent，生活、健康、财务、设备、日常事务；复杂科研与工程交给专业宿主 |
| 专业执行 | Antigravity；不改其本体、内置配置或认证机制 |
| 云端入口 | Gemini Agent、NotebookLM、Gemini Live，按其原生支持范围使用 |
| 快捷问答 | maodie-desktop-pet，沿用 Rust / Tauri 2 / React，纯 Chat |
| 能力管理 | HarnessKit 外部入口 + Skill Dock 内部入口，共用中文目录 |
| 信息站 | TrendRadar + RSSHub，订阅源由用户自己选择 |
| 认知 | Obsidian 与官方 Skills；用户自己的学习 Skills 可独立导入 |
| 个人资料与财务 | Monica、Bookkeeping；处理用户主动导出的数据 |
| 科研与量化 | Orchestra Skills、Qlib、DuckDB、PyGWalker、Colab；按项目隔离依赖 |
| 文档与数学识别 | OfficeCLI、PDF4QT、Pandoc；Paddle 公式识别按需使用，手写和图示转多模态入口 |
| 创作 | Google Flow / GenMedia、Remotion，沿用原生产品与明确权益 |
| 设备、文件与运维 | Gopeed、LocalSend、Rclone、SyncClipboard、ADB、1Panel，各保留人工入口 |

Folo、OpenClaw 作为个人管家的旧方案、租房专项不在本次安装范围。既有科研分支不属于本分支施工范围。用户后续明确说明 Antigravity 地区问题已解决；本工程不再把旧诊断当成当前状态，也不把它写成已完成在线验收。

## 目录约定

```text
D:\Personal\Inbox
D:\Personal\Cognition
D:\Personal\Study\Courses
D:\Personal\Study\SelfStudy
D:\Personal\Projects
D:\Personal\Library\{Books,Papers,Datasets,References,Templates}
D:\Personal\Life\{Health,Finance,Identity,Media,Possessions,Devices,Records}
D:\AIOS\{skills,plugins,mcp,workflows,agents,scripts,adapters,handbook,inventory,audits,logs}
D:\AIOS\workstation
D:\Tools\{bin,packages}
```

安装器只创建缺失目录和受本工程管理的文件。旧笔记、学习资料、项目、虚拟环境、浏览器登录、微信资料和云盘内容不迁移。`D:\AIOS` 既有审计文件保留。官方软件仍使用官方安装路径。本地根目录可以通过参数调整，测试使用临时根目录。

## 数据与接口契约

- `catalogs/sources.lock.json`：准确上游 URL、固定 Git 提交、许可证和证据。
- `catalogs/stations.json`：每个工作站的人工入口、AI 入口、安装分组和本机验收条件。
- `catalogs/capabilities.json`：统一中文卡片；类型、用途、路径、子动作及自然语言调用意图。
- `configs/recipes.json`：按平台明确列出的命令数组。展示计划与实际执行分离，无隐式 shell 求值。
- `skills/pp-*/SKILL.md`：小型协调 Skills。直接使用成熟应用，显式引用现有功能，不实现第二套产品。
- `integrations/`：对锁定上游的可重复小改造。两个面板读取同一目录；桌宠保留原生凭据存储。
- `adapters/pp_mcp.py`：共享目录和工作流的本地只读 MCP 入口，适配支持 stdio MCP 的宿主。
- `scripts/registry.py`：导入本地 Skills、注册卡片、导出目录、向宿主显式同步。

`type` 取 `skill / mcp / cli / plugin / workflow / agent / web / desktop`。卡片包含 `id`、`name`、`description`、`category`、`tags`、`path`、`actions` 和 `entrypoints`。子动作包含中文 `label`、`description`、原样传递的 `prompt`，可选 `command` 是参数数组。拖拽只表达引用意图，不冒充宿主已执行工具。

## 运行原则

先找本地已装能力，再查官方来源。每个任务保留原话、细节、验收映射和进度，避免短词或临时补充被摘要丢掉。任务循环有具体检查点，失败后修复并重验；上下文切换使用工作日志接续。

各平台订阅、API、云赠金和创作积分分账记录，不能互相推定。安装不会自动开通云资源或购买服务。Google 权益信息只在需要时读取，读完退出。云端服务的授权和计费条件以当时的官方说明与账户实际状态为准。

私人数据只在用户选定路径处理。微信接入使用官方接口或用户导出；账单、健康和个人认知不写入本仓库。公开素材、第三方代码与角色资产的许可分别核实。

## 验收层次

1. **工程检查**：目录契约、JSON、来源锁、配置引用、安装入口和文档命令。
2. **隔离运行**：临时根部署、重复运行、用户修改冲突、错误输入、导入和去重、MCP 协议与流程状态。
3. **上游改造**：固定源码应用、前端实际构建、可重复生成、原生编译条件记录。
4. **实机接通**：Windows 原生窗口、账户、配对、模型与真实数据；每项独立记录，失败不会被标成已通过。

## 施工分工和接续

主代理负责集成、能力契约、工作流、独立复核与提交。GPT-6.3 Astra / xhigh 子代理分别负责基础安装、官方来源/工作站配方、上游桌面改造。第二轮用独立审查任务验证实现和文档，发现问题后回到施工。每次提交更新 `WORK_LOG.md` 与验收记录，不把尚未执行的检查写为成功。

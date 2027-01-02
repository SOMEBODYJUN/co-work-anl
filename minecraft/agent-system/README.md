# Minecraft 研发 Agent 系统

**工作入口：[START.md](START.md)。** 新执行者从这里取得项目、方法、认领、阅读、交接、制作、复核与继续工作的操作方式。`python agent_work.py start` 支持独立检出通过Git协调；同一检出多人使用 `--local --worker 代号`，由整合者提交。普通运行手册见 [OPERATING](OPERATING.md)，专业方法见 [methods](methods/README.md)。[实际判据与记录](ACCEPTANCE.md)单独说明正式验收是否成立，工具测试不替代游戏体验。

以下保留旧部件候选和研发背景，不再代表运行器完全未实现。当前已实现协作入口并开展独立执行者内容生产；完整内容簇、独立评价及跨会话边界以实际证据为准。

**现在先读[三层联动研发任务](PROGRAM.md)。** 当前目标同时包含真实游戏研究与制作方法、让新 Agent 独立协作的制作体系，以及根据实际失败改进两者的研发机制。古墓是未来正式验收的完整内容簇，也可以在研发阶段用作有价值的真实工作问题；旧 `studio-v1` 队列不自动恢复。

下面的 `agent/v1` 已做过**候选部件的设计审查**，但这不等于三层任务已设计成熟、完整 Agent 已实现或生产可用。旧审查大量精力投向极端控制/恢复，少了游戏设计能力和跨域实际生产的证据；在真实研究中按需要复用或修订这些合同。当前不存在已通过的正式完整墓葬 Demo。

| 工作 | 入口 |
| --- | --- |
| 做什么、为谁、成功如何判断 | [PRODUCT.md](design/PRODUCT.md) |
| 用户需求及背景的来历 | [REQUIREMENTS.json](design/REQUIREMENTS.json) |
| 部件、持久执行与真实模型 | [ARCHITECTURE.md](design/ARCHITECTURE.md) |
| 状态、命令、事件与提交合同 | [CONTRACTS.md](design/CONTRACTS.md) |
| 原始上下文、长期记忆和取回 | [CONTEXT-POLICY.md](design/CONTEXT-POLICY.md) |
| 接管、恢复、保留、升级和告警 | [OPERATIONS.md](design/OPERATIONS.md) |
| 怎样判断设计是否有用 | [QUALITY.md](design/QUALITY.md) |
| 原型故障与后续验证 | [RUNTIME-AUDIT.md](design/RUNTIME-AUDIT.md) · [VALIDATION.md](design/VALIDATION.md) · [独立反证](design/REDTEAM.md) |
| 设计决定、实现顺序和评审 | [DECISIONS.json](design/DECISIONS.json) · [IMPLEMENTATION.json](design/IMPLEMENTATION.json) · [REVIEW.md](design/REVIEW.md) |

旧 `studio-v1` 自动派工不进入当前活动目标。新的真实游戏研发实验则可以开始；实际游戏、冻结的菠萝模型与已有环境保留，工程阶段沿用 Minecraft Java 1.21.1 / NeoForge 21.1.269 基线并在当前环境实测。

在当前 Work 会话中，真实模型执行由宿主调用原生子代理工具；持久队列不能自行获得这种能力。独立常驻服务需要自己的运行环境、模型适配和授权，不在本轮冒称部署成功。两种运行路径共享同一份业务合同。

## 持续执行的核心关系

```mermaid
flowchart TD
    G["持久目标与当前纠正"] --> P["计划与调度"]
    C["上下文与有效版本"] --> P
    P --> M["真实模型执行"]
    M --> T["受控工具与隔离产物"]
    T --> M
    M --> V["检查结果与实际效果"]
    V -->|"返工或新缺口"| P
    V -->|"当前版本可接受"| S["提交状态与产物"]
    S --> P
    P -->|"资源或会话边界"| H["保存断点与下一步"]
    H --> P
```

目标、计划、模型运行、工具副作用、产物接受与最终满足各自留账。恢复从最后已确认结果继续，出现未知副作用先对账，不能把重新调用模型当恢复本身。

## 历史背景：研究和制作共同启动

下一步按 [PROGRAM](PROGRAM.md) 同时研究仓库、游戏体验、真实资料、既有设计之间的生长、实际 MC 制作、Agent 方法。先让真实工作暴露缺口，按需复用[ENG 候选部件](design/IMPLEMENTATION.json)；不再将 ENG-01/02 视为启动真实游戏研究的硬前置。旧三份可复跑探针已执行：

```bash
python -B minecraft/agent-system/probes/legacy_faults.py --check
python -B minecraft/agent-system/probes/history_projection.py --check
python -B minecraft/agent-system/probes/check_design.py
```

前两者验证旧局限与Git历史行为；第三者只核旧设计追溯和无环依赖。它们都不是新运行器或三层研发的验收。

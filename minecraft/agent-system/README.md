# Minecraft 研发 Agent 系统

当前任务是**设计能长期承担 Minecraft 模组与整合包研发的完整 Agent 系统**。古墓是未来领域实例，当前不执行内容创作。用户上传的云端游戏开发导出是上下文之一，最新纠正优先。旧 `studio-v1` 是队列与资料读取原型，其结果回放和单元测试没有证明完整 Agent 的生产可用性。

本轮已完成需求重建、旧原型故障反证、模块合同、交叉评审和修订，状态为 **reviewed_for_implementation**。新协调器与强制执行通道尚未实现，商用运行尚未验收。完成状态以本目录的证据和评审记录为准。不会以增加文件、角色或测试数量作为成熟度证明。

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

旧游戏任务不进入本系统的活动目标。实际游戏、冻结的菠萝模型与已有环境保留，未来工程阶段沿用已验收的 Minecraft Java 1.21.1 / NeoForge 21.1.269 基线。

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

## 当前断点

下一步按 [实施计划](design/IMPLEMENTATION.json) 的ENG-01/02建立目标/控制与状态工件基础，再接真实模型、上下文与工具往返。本轮三份可复跑校验均已执行：

```bash
python -B minecraft/agent-system/probes/legacy_faults.py --check
python -B minecraft/agent-system/probes/history_projection.py --check
python -B minecraft/agent-system/probes/check_design.py
```

前两者验证旧局限与Git历史行为；第三者只核设计追溯和无环依赖。它们都不是新运行器验收。

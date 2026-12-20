# 给本地执行代理的顶级 swarm A/B 任务

你要完成的是任务级工程实验，不是三块面板的截图。先克隆 `research/ppa`，阅读 `AGENTS.md`、`research/ppa/subject_evaluation.md`、`research/code/webots_formation_ab/OPEN_SWARM_HOST_EVALUATION.md` 和 `research/ppa/formation_ab_experiment_protocol.md`。

## 目标

验证 H-profile 作为现有 swarm host 的分支认证层，能否在同一任务、同一输入、同一计算预算下减少错误隐式根导致的断联、恢复和额外能耗。H 层不能替换 host 的任务分配、MPC/CBF/consensus 控制器或低层执行器。

## 主机与环境

首选 CrazyChoir 的固定上游快照

```text
https://github.com/OPT4SMART/crazychoir.git
6c1e2091aabe3d5ed6234da5dee91483775a37ba
```

它的 30-agent Webots 入口是 `crazychoir_examples/launch/huge_formation_webots.launch.py`。先运行原始 4-agent smoke test，再运行原始 30-agent smoke test。然后由独立生成脚本把同一世界和同一控制器扩展到 `N=50`、`N=100`。如果本机没有 ROS 2、Webots ROS 2 driver 或该仓库的依赖，必须在结果中写 `host_unexecuted`，不能把本地四轮 Python 仿真写成 CrazyChoir 结果。此时只完成安装日志和可复现命令，不得宣称 G2 通过。

## 三个严格相同的实验臂

对每个 seed 和每个场景复用完全相同的初始位姿、目标、图、障碍、丢包/噪声序列、host 参数、求解器容差、最大迭代次数和 CPU 时间预算。

* **A host**。原始 host 控制器和安全过滤器，不加分支认证。
* **B residual-only**。同一个 host，在同一个候选根上只检查近端残差。
* **C host+H**。同一个 host 和候选根，加入 work-ball、感知图连通性、方向残差、收缩条件和累计 `D` 漂移预算。拒绝时只能减小步长、回退到上一个已认证根或调用 host 原有 fallback。

适配器应在 host 原命令到 Webots driver 之间插入。记录原命令、候选根、接受/拒绝原因和恢复动作。不要把 H 直接改成另一个规划器。

## 任务与场景

必须是移动任务。初始编队和目标编队不得相同，至少需要经过一段走廊、绕过障碍并完成目标覆盖或取送任务。运行以下场景

1. 开阔地基线
2. 大隐式步长和双根压力
3. 感知半径 80%、90%、99% 的边界编队
4. 5%、10%、20% 丢包
5. 1 cm、5 cm 传感器噪声
6. 障碍走廊和临时边失效后恢复
7. 目标改变并重新规划

每个场景至少 30 个成对 seed。`N=50` 和 `N=100` 至少各跑一次完整矩阵，记录实际 agent 数。若只完成 smoke test，报告必须写明未达到 G1。

## 必须输出的证据

每个 arm、场景和 seed 写一行 JSONL，字段至少包括

```text
mission_success
wrong_branch_acceptance
connected_components
disconnect_steps
replans
retries
fallbacks
formation_rms
minimum_edge_margin
obstacle_clearance
cumulative_D_drift
certified_step
control_energy_proxy
compute_ms
communication_bytes
validator_overhead_ms
```

报告每个场景的均值、最坏值、95% 置信区间和三臂配对差值。C 只有在任务成功率与安全指标不下降，同时错误根、断联恢复代价或资源指标至少一项显著改善时，才可以写成工程优势。验证器开销必须单独列出。不要把构造性的 branch witness 当成美元节省、硬件电池节省或真实墙钟加速。

## 自动拒绝条件

以下任一项存在时，返回 `NOT_READY`，并列出缺项

* 初始位置和目标位置完全相同，或所有 agent 没有实际移动
* 只有 4 个 agent，或没有记录实际 agent 数
* 只有 residual-only 与 H 两臂，没有原始 host 臂
* H 臂偷偷替换了 host 控制器
* 丢包导致的图断开被计成错误根，或错误根被计成图断开
* 少于 30 个成对 seed
* 没有公开 host 的固定 commit 和原始运行日志
* 只展示截图，没有逐步日志和任务 KPI

结束时生成 `host_run_metadata.json`、`swarm_ab_results.jsonl`、`swarm_ab_summary.md` 和 `subject_gate.json`。`subject_gate.json` 只有在 G0--G5 全部满足时才允许写 `all_passed=true`。

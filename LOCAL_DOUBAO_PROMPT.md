# 给本地豆包的 Webots 执行提示词

你在我的本地电脑上完成 Webots 的确定性编队 A/B 仿真。不要改动数学论文和原始验证脚本，只在新目录和 Webots 运行目录写入结果。

## 仓库

克隆并切换到研究分支

```bash
git clone -b research/ppa https://github.com/SOMEBODYJUN/co-work-anl.git
cd co-work-anl
```

先阅读

```text
AGENTS.md
research/ppa/formation_simulation_setup.md
research/ppa/formation_ab_experiment_protocol.md
research/code/webots_formation_ab/README.md
research/code/webots_formation_ab/VALIDATION_TARGETS.md
```

## 软件

安装当前稳定版 Webots。Webots 官方仓库是

```text
https://github.com/cyberbotics/webots
```

确认 Webots 能启动后，打开

```text
research/code/webots_formation_ab/worlds/formation_ab_story.wbt
research/code/webots_formation_ab/worlds/formation_ab.wbt
```

## 先跑数学基线

在仓库根目录运行

```bash
python research/code/formation_application/branch_probe.py
python research/code/formation_application/paired_ab_experiment.py
python research/code/dd_application_probe/finite_range_alignment.py
python research/code/siopt_distance_profile_v2/verify.py
```

保存终端输出和 `research/code/formation_application/paired_ab_results.json`。

## 先跑三联屏故事场景

先打开 `formation_ab_story.wbt`。这个场景必须同时展示三块面板。红色是 residual-only 错误根，绿色是 graph guard 连通根，蓝色是 H-validator 通过根。保存 `formation_story_results.json` 和截图。

## 再跑 Webots 审计场景

在 Webots 中运行 `formation_ab.wbt`。控制器目录已经在仓库中

```text
research/code/webots_formation_ab/controllers/supervisor_ab/supervisor_ab.py
```

依次观察三个 gate

```text
residual_only
graph_guard
h_validator
```

把控制台输出和 `paired_ab_webots_results.json` 保存到一个新的结果目录，例如

```text
research/code/webots_formation_ab/results/run_YYYYMMDD_HHMMSS/
```

不要覆盖基线 JSON。

## 结果报告

报告必须包含

- 三个 gate 选择的根
- sensing component 数量
- branch_error
- work-ball distance
- H-validator 检查项
- `H0`, `Q`, `m`, `D`
- `pose_surplus_identity` 左右两端及误差
- 数学基线与 Webots 结果是否一致
- Webots 版本、操作系统和运行时间

明确说明这是 Supervisor 驱动的可视化确定性仿真。不要把它写成硬件实验，也不要声称已经测出美元节省或墙钟加速。

## 后续 ROS2/Gazebo 接口

完成 Webots 第一阶段后，再把 `accept/reject/reduce_step/fallback_host` 接到现有 ROS2/MPC/CBF 节点。不要先改理论。先保留相同的输入、候选根和 KPI，再增加噪声、丢包、障碍和宿主控制器。

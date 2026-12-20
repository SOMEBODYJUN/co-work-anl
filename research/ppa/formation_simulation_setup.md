# Formation A/B simulation setup

This repository currently contains a dependency-light deterministic simulator and a paired A/B branch experiment. The current execution environment has Python, NumPy and SciPy, but no ROS 2, Gazebo, Webots or CoppeliaSim. The deterministic experiment is therefore the reproducible certificate layer. A 3-D physics benchmark should be run after connecting the same validator to a host simulator.

## Recommended software order

### Webots first

Webots is the shortest path for a student reproduction. It is open source under Apache 2.0 and supports Python controllers, ROS/ROS 2 interfaces, mobile robots, drones, sensors and multi-robot worlds.

Download: <https://github.com/cyberbotics/webots>

Use Webots when the goal is to compare formation tracking, finite-range sensing, packet loss and branch acceptance with minimal setup.

### CoppeliaSim Edu

CoppeliaSim Edu is suitable for student and university experiments with richer scene composition and Python/ROS interfaces. Its educational license is restricted to students, teachers and professors at schools or universities, and it cannot be used commercially.

License and download: <https://manual.coppeliarobotics.com/licensing.html>

Use it when the university account is available and the experiment needs convenient multi-robot scene editing or multiple physics engines.

### ROS 2 plus Gazebo

Use ROS 2 plus Gazebo when the comparison must wrap an existing ROS controller, MPC node, CBF-QP node or topology-maintenance node. Gazebo provides binary and headless installation paths. The ROS 2 layer supplies the host-controller interface.

Gazebo installation: <https://gazebosim.org/docs/latest/install/>

ROS 2 overview: <https://docs.ros.org/en/foxy/_downloads/2a9c64e08982f3709e23d20e5dc9f294/ros2-brochure-ltr-web.pdf>

## Stage 0 runs now without additional software

```bash
python research/code/formation_application/branch_probe.py
python research/code/formation_application/paired_ab_experiment.py
python research/code/dd_application_probe/finite_range_alignment.py
python research/code/siopt_distance_profile_v2/verify.py
```

The paired experiment compares residual-only, graph/work-ball and H-validator gates on the same implicit input and both exact roots. It tests both candidate orders and includes a drift-budget rejection unit test.

## Stage 1 host-controller interface

The host controller publishes a candidate root and metadata. The validator consumes

```text
state, candidate_root, step_h, sensing_graph, work_radius, gap_lower_bound, tolerance
```

and returns

```text
accept
reject_branch
reduce_step
fallback_host
```

The online checks are

```text
proximal residual
sensing-graph connectivity
work-ball margin
velocity contraction
cumulative pose-drift budget
```

The host controller remains responsible for nominal MPC, CBF, consensus, ADMM or low-level tracking. The validator only decides whether the candidate root is safe to execute.

## Stage 2 A/B matrix

Run three paired variants with the same initial states, controller gains, solver tolerance and random seeds.

1. Host controller only.
2. Host controller plus residual-only acceptance.
3. Host controller plus H-validator.

Sweep nominal motion, large implicit correction, near-boundary connectivity, 5/10/20 percent packet loss, 1/5 cm position noise, root ambiguity, and temporary edge failure.

Record branch-error acceptance, disconnect duration, solver retries, fallback count, accepted-step rate, maximum certified step, cumulative pose drift, inner solves, CPU time, communication bytes and mission success.

The H layer is worthwhile on a platform when its added per-step cost is smaller than the recovery cost it avoids. A direct decision rule is

\[
 C_H < (p_{\mathrm{wrong}}-p_H)C_{\mathrm{recovery}}.
\]

The deterministic repository result establishes the mechanism. Webots, CoppeliaSim Edu or ROS 2/Gazebo experiments are needed to estimate hardware-facing probabilities, wall-clock time and energy.

# Paired A/B formation branch experiment

This deterministic, ROS-free experiment tests the first engineering failure mode before moving to ROS2/Gazebo or hardware.

```bash
python research/code/formation_application/branch_probe.py
python research/code/formation_application/paired_ab_experiment.py
```

The same implicit input has two exact proximal roots. The candidate order is intentionally adversarial so a residual-only gate sees the detached root first.

| Gate | Selected root | Branch error | Extra online checks |
| --- | --- | --- | --- |
| `residual_only` | detached | yes | none |
| `graph_guard` | connected | no | graph scan and work-ball |
| `h_validator` | connected | no | graph scan, work-ball, drift update |

The experiment measures branch correctness and validator overhead. It does not claim wall-clock or hardware performance. The next paired benchmark can wrap the same validator around an existing MPC, CBF-QP, ADMM, or ROS2 formation controller and add sensor noise, packet loss, obstacle motion, and solver-failure sweeps.

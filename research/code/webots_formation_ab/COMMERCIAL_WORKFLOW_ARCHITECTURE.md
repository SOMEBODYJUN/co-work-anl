# Commercial workflow simulation architecture

The four-agent story world is a unit test. The product-facing experiment is a moving six-agent mission with an existing-controller host and an H-profile acceptance layer.

## Mission

Six differential-drive agents start in a connected formation, cross a warehouse-like scene, pass a narrow sensing corridor, avoid static obstacles and reach a target zone. The experiment injects temporary edge failure, packet loss, sensor noise and a large implicit correction near the communication boundary.

The intended failure chain is

```text
implicit candidate root
  -> wrong physical branch
  -> communication disconnect
  -> replan / fallback
  -> extra time and energy
```

The H layer is evaluated on whether it rejects the candidate before execution.

## Host workflow

```text
Task manager
  -> distributed MPC / consensus nominal command
  -> CBF-QP collision and obstacle filter
  -> optional ADMM coordination
  -> implicit correction solver
  -> candidate root
  -> H root validator
  -> accept | reduce_step | continuation | host_fallback
```

The H layer does not replace MPC, CBF, ADMM or low-level tracking. It consumes the same candidate and returns a branch certificate.

## Webots modules

- `Supervisor` logs ground-truth pose, sensing graph, obstacle clearance, battery proxy and recovery events.
- Each agent has LiDAR, GPS/IMU state and an emitter/receiver pair.
- `scenario_manager.py` controls packet loss, edge failure, noise and task phases.
- `host_mpc.py` produces the nominal formation/goal candidate.
- `cbf_filter.py` enforces collision, obstacle and connectivity constraints.
- `h_validator.py` checks proximal residual, work tube, graph connectivity, contraction and cumulative `D` drift.
- `run_sweep.py` executes paired seeds and writes CSV and JSON summaries.

## A/B arms

1. Host MPC/CBF/consensus only.
2. Same host plus residual-only implicit-root acceptance.
3. Same host plus H-profile branch validation.

All arms use identical initial states, seeds, sensing data, solver tolerance, horizon and compute budget. Candidate order is randomized and then repeated in reverse order to report worst-case branch error.

## Scenario matrix

- `S0_nominal`: open space, connected graph, no noise. H should be nearly tied and its overhead is measured.
- `S1_large_implicit_step`: finite sensing and large correction produce multiple roots.
- `S2_boundary`: one edge starts at 80%, 90% and 99% of sensing radius.
- `S3_noise_loss`: 5%, 10% and 20% packet loss with 1 cm and 5 cm position noise.
- `S4_obstacle_corridor`: narrow passage with CBF/MPC fallback and obstacle clearance.
- `S5_edge_failure`: one communication edge is disabled and restored during the mission.
- `S6_replan`: mission goal changes after a branch decision and recovery cost is measured.

Use at least 30 paired seeds per scenario.

## KPIs

- mission success and final connectedness
- wrong-branch acceptance rate
- disconnected episodes and duration
- solver retries, restarts and host fallbacks
- accepted-step ratio and maximum certified `h / h_safe`
- formation RMS error and minimum obstacle clearance
- cumulative pose drift and H budget usage
- energy proxy `sum(||u_k||^2 dt)`
- controller latency, CPU/GPU use and communication bytes
- validator overhead and diagnostics returned per rejection

A deployable integration needs unchanged mission success and connectivity safety, together with a reduction in at least one recovery or resource metric. A cost model is

\[
C_H < (p_{\mathrm{wrong}}-p_H)C_{\mathrm{recovery}}.
\]

## Staged delivery

**Stage A** keeps the dependency-light Python certificate and paired-root witness. It validates the mathematical mechanism and reporting schema.

**Stage B** adds the moving Webots world, sensors, obstacle geometry and packet-loss hooks. It validates the task-level failure chain.

**Stage C** wraps the same `h_validator.py` around an existing ROS 2 MPC/CBF/ADMM host. It measures controller-level retries, fallbacks and latency.

**Stage D** repeats the paired A/B experiment on physical robots. Only this stage supports hardware-specific energy, wall-clock and recovery-cost claims.

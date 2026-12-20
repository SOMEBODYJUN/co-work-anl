# Engineering value red-team for the finite-sensing formation application

## Engineering baselines

The relevant baselines are a distributed MPC controller with hard and soft connectivity constraints, and a ROS-style CBF/consensus controller with a topology-maintenance node. A published distributed MPC design integrates formation, obstacle avoidance, collision avoidance, and communication connectivity, and reports real quadrotor experiments. An open ROS 2/Gazebo controller combines CBF QP collision avoidance, consensus, and an optional topology node. These systems are the right comparison class. Explicit Euler is only a numerical baseline.

## Proposed integration

Keep the existing MPC or CBF controller. Treat its command or implicit correction as a candidate root. Add an H-profile branch filter that evaluates

- proximal-equation residual,
- work-ball membership,
- connected sensing graph,
- directional velocity-equation residual,
- cumulative (D)-based pose-drift budget.

Accept the candidate when all certificates pass. Otherwise invoke the existing fallback, reduce the local step, or replan. The module needs local edge data, one Laplacian-vector product, and the candidate residual. It does not replace the existing optimizer or planner.

## Measurable value chain

| Engineering outcome | KPI | Cost mechanism |
| --- | --- | --- |
| Fewer wrong implicit branches | wrong-branch acceptance rate | fewer disconnected runs and recovery maneuvers |
| Fewer failed inner solves | retry/restart count and solve time | lower CPU/GPU use and lower deadline misses |
| Preserved communication skeleton | disconnect events and minimum edge margin | fewer operator interventions and mission aborts |
| Controlled pose drift | cumulative drift divided by certified budget | fewer formation reacquisitions and reconfiguration events |
| Same safety with lower compute | safety violations at fixed compute budget | lower onboard hardware or power demand |
| Same compute with higher feasibility | accepted-step rate under stress | longer useful mission envelope |

No dollar saving or runtime improvement is established until an A/B implementation is run.

## Minimum A/B study

Use the same ROS 2/Gazebo scenario, graph, sensing radius, disturbances, and candidate optimizer. Compare

1. baseline distributed MPC with connectivity constraints,
2. baseline CBF/consensus controller with topology maintenance,
3. the same baseline plus the H-profile branch filter.

Sweep step size, packet loss, sensing noise, temporary edge failures, and multi-root initial guesses. Run at least 100 deterministic seeds or a documented stress grid. Record feasible-step rate, wrong-branch rate, retries, wall-clock solve time, CPU/GPU load, communication bytes, disconnections, emergency stops, cumulative pose drift, and mission completion. The smallest publishable claim is a paired improvement in one safety KPI and one resource KPI at equal task success.

## Commercial red-team verdict

The theory has a plausible engineering role as a low-intrusion certification and branch-selection layer. It can reduce recovery and replanning cost when the implicit subproblem has multiple physical branches. The current deterministic replays prove this mechanism, but they do not yet establish superiority over a production MPC/CBF stack or a monetary saving. The paper must state that boundary and provide the A/B protocol as the route to an engineering claim.

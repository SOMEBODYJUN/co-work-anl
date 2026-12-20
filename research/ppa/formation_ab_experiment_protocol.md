# Formation-controller A/B experiment protocol

This protocol compares an existing formation controller with and without the H-profile branch validator. The H layer is a post-solve validator. It does not replace the host MPC, CBF-QP, consensus, ADMM, or low-level tracking controller.

## 1. Host controller and three variants

Use one host controller and generate the same nominal command or implicit candidate for all variants.

| Variant | Candidate generation | Acceptance rule |
|---|---|---|
| Host baseline | Existing distributed MPC, CBF-QP, or consensus controller | Host rule only |
| Residual-only | Same host and same inner solver | Accept if proximal-equation residual is below tolerance |
| Host + H | Same host and same inner solver | Work ball, connected graph, directional residual, contraction, and cumulative (D)-drift budget |

If a production MPC already includes an explicit connected-branch identifier and cumulative pose budget, record that separately. It already contains part of the H interface.

## 2. Deterministic simulation environment

Use a ROS2/Gazebo world when the host stack is available. The repository also contains a dependency-light deterministic simulator for the certificate itself. The minimum world contains four agents, a finite sensing radius, one connected chain or square formation, and a target motion that requires the formation to translate while preserving its communication graph.

Each trial fixes the same initial state, target, sensing radius, controller gains, solver tolerance, maximum inner iterations, and random seed. Run the following scenario families.

1. **Nominal connected motion.** No packet loss and no sensor noise.
2. **Large implicit correction.** Increase the host implicit step until the residual-only solver has multiple roots or leaves the work tube.
3. **Near-boundary connectivity.** Initialize one edge at 80%, 90%, and 99% of the sensing radius.
4. **Packet loss.** Drop neighbor messages independently at rates 5%, 10%, and 20% with fixed seeds.
5. **Sensor noise.** Add zero-mean position noise with standard deviations 1 cm and 5 cm.
6. **Root ambiguity.** Use the compact-support potential witness in `research/code/formation_application/branch_probe.py`, where one input and one step have a connected root and a disconnected true-zero root.
7. **Transient topology change.** Disable one edge for a fixed interval and restore it, while retaining the same work-ball and branch checks.

The final two cases test the failure mode that motivates the H layer. They should be retained even when the full ROS2 stack is unavailable.

## 3. Online interfaces

The host passes the current state, step (h), candidate root, sensing graph, work-ball radius (R), spectral-gap lower bound (g), and inner tolerance (\theta). The validator returns

```text
accept, reject_branch, reduce_step, or fallback_host
```

with diagnostics

```text
proximal_residual
connectivity_margin
work_ball_margin
velocity_contraction_ratio
step_drift
cumulative_drift_budget
```

On `reject_branch`, warm-start from the last accepted root and continue inside the work tube. On `reduce_step`, reduce (h) and retry. On `fallback_host`, invoke the original MPC or safety filter. No candidate is silently replaced by an unverified root.

## 4. Metrics

Report paired metrics for every fixed trial seed.

- Mission success with all required edges connected at the final time.
- Wrong-branch acceptance rate.
- Number of disconnected episodes and total disconnected duration.
- Solver retries, restarts, and host fallbacks.
- Accepted-step ratio and maximum certified (h/h_{\rm safe}).
- Cumulative pose drift and minimum connectivity margin.
- Inner linear solves and nonlinear iterations per accepted step.
- CPU time, memory, and communication bytes per control cycle.
- Formation error and velocity error at termination.
- Energy or battery proxy when the platform exposes it.

The primary comparison is branch safety at equal task success. The secondary comparison is resource use at equal safety. A valid product claim needs an improvement in at least one resource metric with no decrease in mission success or connectivity safety.

## 5. Cost model

Let (C_H) be the added validator cost per step and (C_{\rm recovery}) the cost of a branch-induced recovery, replan, communication restart, or manual intervention. If the baseline wrong-branch probability is (p_{\rm wrong}) and the H layer reduces it to (p_H), the expected net benefit condition is

[
 C_H < (p_{\rm wrong}-p_H)C_{\rm recovery}.
]

For the finite-sensing model, the validator adds one graph/Laplacian pass and drift bookkeeping, approximately (O(|E|d+Nd)). The current deterministic witness establishes a worst-case residual-only branch error on the constructed input and zero H-validator branch error. The paired replay tests both candidate orders and separately tests rejection when the cumulative drift budget is exceeded. Platform experiments must estimate these probabilities under noise, packet loss, and solver failures.

## 6. Baseline interpretation

The strongest existing baselines are distributed MPC with hard and soft connectivity constraints, CBF-QP connectivity filters, and consensus/topology-maintenance nodes. These methods remain the host controller in the A/B study. The H layer addresses a different failure mode. It validates the selected root of an implicit nonlinear solve and accounts for cumulative pose drift. The comparison is therefore complementary rather than a claim that H replaces MPC or CBF.

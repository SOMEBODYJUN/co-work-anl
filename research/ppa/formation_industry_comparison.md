# Industry-workflow comparison for the H-profile branch validator

The production comparison is a host-controller comparison. H is a post-solve certificate, not a replacement for MPC, CBF-QP, consensus, ADMM, or low-level tracking.

## Common host workflow

At each control cycle a host stack receives neighbor states and a task reference. It generates a nominal formation command or an implicit proximal candidate. A safety layer handles obstacle and collision constraints. A communication/topology layer checks the current graph. The candidate is then executed or rejected.

The H integration inserts one gate after candidate generation.

```text
state and task
    -> host MPC / CBF-QP / consensus / ADMM
    -> candidate implicit root
    -> H root validator
    -> execute, reduce step, warm-start continuation, or host fallback
```

The H gate computes the proximal-equation residual, graph connectivity, work-ball margin, velocity contraction, and cumulative position-drift budget. Its additional work is one sparse graph/Laplacian pass and norm bookkeeping, approximately `O(|E|d + Nd)`.

## Fair A/B variants

| Variant | Host candidate generation | Acceptance gate |
|---|---|---|
| Host | unchanged production host | host rule |
| Host + residual | unchanged production host | proximal-equation residual only |
| Host + graph | unchanged production host | residual, graph and work-ball |
| Host + H | unchanged production host | residual, graph, work-ball, contraction and cumulative `D` budget |

All variants use the same initial states, task references, sensing radius, controller gains, horizon, solver tolerance, iteration budget, random seeds and fallback policy.

## Scenario matrix

| Scenario | Failure mode exercised | Expected H value |
|---|---|---|
| Nominal connected motion | no root ambiguity | tie, plus certificate overhead |
| Large implicit correction | multiple proximal roots | reject detached root |
| Near sensing boundary | work-ball and graph margin collapse | early reject or reduce step |
| Obstacle detour | host changes nominal command | preserve branch after replanning |
| Packet loss | stale or incomplete neighbor state | expose unsafe candidate and fallback |
| Sensor noise | noisy graph and residual checks | quantify false rejection versus safety |
| Temporary edge failure | topology change | prevent execution outside allowed branch |
| Recovery after disconnection | expensive replan and reconnection | reduce recovery episodes and energy |

The current deterministic root witness exercises the large-correction and branch-ambiguity rows. ROS2/Gazebo or hardware runs should add the remaining rows.

## Engineering KPIs

Report paired values for every fixed seed.

- Mission success with required edges connected at termination
- Wrong-branch acceptance rate
- Number and duration of disconnection episodes
- Solver retries, restarts and host fallbacks
- Accepted-step ratio and maximum certified step relative to the host safety scale
- Cumulative pose drift and minimum connectivity margin
- Inner linear solves and nonlinear iterations
- CPU/GPU time and communication bytes
- Energy or battery proxy
- Formation and velocity error at termination

The primary comparison is branch safety at equal mission success. The secondary comparison is resource use at equal safety.

## When H wins

H has a real engineering advantage when all of the following hold.

1. The host uses a nonlinear or implicit candidate solve with more than one physically distinct root.
2. A disconnected or unsafe root can satisfy the algebraic proximal residual.
3. Recovery requires replanning, communication repair, manual intervention or significant extra energy.
4. The host does not already carry a branch identifier, connected-component invariant and cumulative pose-drift budget.

In that regime the expected net benefit condition is

\[
 C_H < (p_{\mathrm{wrong}}-p_H) C_{\mathrm{recovery}},
\]

where `C_H` is the per-cycle validator cost and `C_recovery` is the cost of the avoided recovery.

## When H ties or loses

H adds cost without a new guarantee when the host already enforces the same branch identity, graph invariant and drift budget. It can also lose when the sensing graph is noisy enough to trigger false rejection, when the work tube is too conservative, or when the implicit root is unique and easy to solve. These cases belong in the experiment rather than being hidden.

## What the current evidence supports

The repository proves the branch mechanism and gives deterministic path, ring and grid replays. The paired root experiment gives a worst-case residual-only branch error and zero H-validator branch error on the constructed witness. The evidence does not yet measure production wall-clock time, dollar savings, hardware energy or packet-loss robustness. Those require the paired host-controller benchmark described above.

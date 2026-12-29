# Application chapter plan: from distance profile to branch-safe formation motion

## Chapter purpose

The application section should answer one engineering question in one sentence:

> When an existing formation host has already produced a locally feasible implicit command, can the distance-profile certificate prevent the host from accepting a globally invalid formation branch without replacing the host controller?

The chapter must keep three objects separate.

1. **Task allocation and nominal control.** The host chooses the mission, target formation, obstacle constraints and nominal command.
2. **Implicit root selection.** The inner solver turns the nominal command into one or more proximal candidates.
3. **Branch certification.** The H layer checks which candidate belongs to the intended connected work tube and how much tangential pose drift it spends.

H is a root validator. It is not a planner, a formation controller, an MPC replacement, or a graph-repair policy.

## Reader-facing story

Use a finite-sensing inspection formation as the running example. Agents must transit through a narrow sensing corridor, maintain one connected communication skeleton, and preserve the formation shape while the global pose is allowed to translate. A large implicit correction can expose two candidates with the same local proximal residual. One candidate stays in the connected work tube. Another is a disconnected zero branch created by finite sensing. The host may accept either when it checks only the scalar residual.

The application claim is conditional and testable.

- In a unique-root, open-space step, H accepts the same host command and adds only certificate overhead.
- When a disconnected candidate is locally feasible but globally invalid, H rejects it before publication or invokes the host's existing reduced-step fallback.
- The measurable benefit is fewer wrong-branch acceptances, disconnected intervals, recovery/replan events and recovery energy at equal mission success.

Do not present a static robot picture as the application result. The primary artifact is a synchronized A/B/C mission log. A visual simulator is optional evidence for the physical interface.

## Recommended section order

### 1. Mission and host interface

Define the agent configuration (q), velocity (p), finite sensing radius (\rho), communication graph (G(q)), connected target manifold (S_{\rm conn}), and the disconnected zero branch (S_{\rm disc}). State the exact host interface

\[
\text{mission/host controller}
\longrightarrow
\text{candidate proximal roots}
\longrightarrow
\text{H certificate}
\longrightarrow
\text{driver or host fallback}.
\]

State that all three experimental arms use the same host, initial state, observations, graph, obstacles, solver tolerance and compute budget.

### 2. Model-specific proximal equation

Use the finite-sensing velocity-alignment model in `formation_application.tex`.

\[
F(q,p)=(-p,L(q)p),
\qquad
q=a+hp,
\qquad
b=(I+hL(q))p.
\]

Explain that the local connected root is obtained in a work tube where the graph gap is positive and the Picard map is contractive. Explain separately that a disconnected configuration can satisfy the same implicit equation because finite-range edge weights vanish outside sensing range.

This section establishes that the host's local solve is meaningful and that the competing branch is an actual root of the same input and same step.

### 3. H certificate as an online acceptance layer

Introduce the profile identity for (y=(q,p)), (v=F(y)), and (S=S_{\rm conn}).

\[
\|v\|^2D_y=\|P_Sx-P_Sy\|^2.
\]

Interpret the terms operationally.

- proximal residual checks that the implicit equation was solved,
- work-ball membership checks that the root remains in the intended branch,
- graph connectivity checks the finite-sensing physical requirement,
- (D_y) updates the cumulative pose-drift budget.

Give the acceptance rule as an explicit algorithm.

```text
candidate roots from the unchanged host/inner solver
for each candidate
    compute proximal residual
    compute work-ball margin and connected components
    compute profile surplus D and cumulative drift budget
    accept the first candidate passing all checks
if none passes
    reduce h, warm-start from the previous certified root,
    or call the host's existing fallback
```

The fallback must be named before the experiment. H is not allowed to silently become a new planner.

### 4. Baselines and hypotheses

Use three synchronized arms.

| Arm | Host | Candidate gate | Hypothesis |
|---|---|---|---|
| A | original host | original host acceptance | exposes the host's ordinary branch behavior |
| B | same host | residual-only/local feasibility | isolates the information missing from a scalar residual |
| C | same host | residual + work-ball + graph + H drift | rejects globally invalid roots while preserving valid steps |

Do not call B the universal industry baseline. It is an information-isolation baseline. A must be the real public host workflow selected for the final platform run. If A already enforces a branch identifier and cumulative drift invariant, state that H adds no new information for that host.

The preregistered hypotheses are:

- **H1, branch safety.** In ambiguity scenarios, C has a lower wrong-branch acceptance rate than A and B.
- **H2, task consequence.** At equal mission success and collision safety, C has fewer disconnected steps, recovery events and recovery energy.
- **H3, no harm in ordinary cases.** In unique-root scenarios, C accepts the same host commands. Its extra compute and communication cost are reported separately.
- **H4, conditional scope.** If no globally invalid candidate is offered, C cannot improve task quality and should not be advertised as doing so.

### 5. Experiment scenarios

The chapter should report a scenario matrix rather than one witness.

1. open-space unique-root transit,
2. large implicit correction with two roots,
3. sensing radius at 80%, 90% and 99% of the nominal edge margin,
4. 5%, 10% and 20% communication packet loss,
5. 1 cm and 5 cm state noise,
6. obstacle corridor with temporary edge failure,
7. goal change followed by replan.

Use paired seeds. The same random draws must feed A, B and C. The local Python oracle can validate the mechanism across 64/100 agents before platform integration. The final public-host experiment must record the host commit and actual command logs.

### 6. Metrics tied to the theory

Report the following for every arm, scenario and seed.

- mission completion and deadline,
- wrong-branch acceptance,
- connected-component count and disconnected duration,
- solver retries, reduced steps and host fallbacks,
- formation RMS error,
- minimum edge margin,
- obstacle clearance,
- cumulative (D)-drift and certified-step fraction,
- control-energy proxy,
- host compute time,
- H validator overhead,
- communication bytes.

The primary endpoint is not a screenshot and not raw convergence speed. It is the paired reduction in branch-induced recovery cost at equal mission safety.

### 7. Economic interpretation

Use the measurable inequality

\[
C_H < (p_{\rm wrong}-p_H)C_{\rm recovery}.
\]

Estimate (C_H) from validator CPU and communication overhead on the same platform. Estimate (C_{\rm recovery}) from the measured replan, disconnected-operation and energy proxy. Keep dollar claims out unless a partner supplies platform-specific costs.

## Mapping to the current manuscript

| Application claim | Existing manuscript location | Required role in chapter |
|---|---|---|
| distance profile and surplus identity | Theorem `thm:sharp` and profile definitions | mathematical source of the certificate |
| complete proximal coverage and local connected root | compiler and formation work-ball equations | makes the host candidate well-defined |
| disconnected exact branch | `sec:formation-true-zero` | proves residual-only ambiguity is real |
| graph/work-ball acceptance rule | `eq:formation-stop` and integration subsection | online validator definition |
| physical pose-drift meaning of (D) | `eq:formation-surplus` | translates theorem surplus into a mission budget |
| same-oracle comparison | `sec:formation-baselines` | defines what H adds and what it cannot claim |
| host integration | `sec:formation-integration` | shows low-intrusion placement after the host candidate |
| deterministic path/ring/grid replay | existing application replay table | unit and mechanism validation only |
| public-host A/B/C mission | new experimental subsection | required before claiming engineering superiority |

## What the chapter must not claim

- A constructed branch witness is not an empirical frequency estimate.
- A Python oracle is not a CrazyChoir, Webots or hardware measurement.
- H is not superior to a production controller that already carries the same branch and drift information.
- A lower recovery count in a mechanism harness is not a dollar saving or wall-clock speedup.
- A four-agent static world is not evidence for a 50/100-agent mission.

The chapter is complete only when the theory-to-application chain is visible in one figure and one paired table:

\[
\text{profile surplus}
\rightarrow
\text{branch certificate}
\rightarrow
\text{candidate acceptance}
\rightarrow
\text{graph/pose consequence}
\rightarrow
\text{measured recovery cost}.
\]

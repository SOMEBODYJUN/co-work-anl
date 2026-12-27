# Weak Minty acceleration and oracle phase transitions

RUN: RUN-20261226-weak-minty-acceleration, specification v1, 2026-12-26.

Study only algorithmic residual rates, oracle lower bounds and sharp parameter barriers. Intrinsic metric research remains preserved but is not the active task.

Common object: smooth or globally L-Lipschitz single-valued F:R^n→R^n, a zero x* satisfying <F(x),x−x*>≥ρ||F(x)||² for every x, ρ≤0, ||x0−x*||≤R. State when smoothness is added. Normalize L=R=1 when convenient and set τ=−ρL. User-supplied frontier assertions require primary-source verification, including sign/factor conventions.

Explicit oracle: one exact evaluation F(x) per query, all deterministic adaptive linear-span algorithms x_{j+1}∈x0+span{F(x0),…,F(xj)}; allow knowledge of L,ρ,R, no knowledge of x*. Distinguish best queried residual, last queried residual, and an extra unqueried output. Worst case permits dimension depending on query budget. If a lower bound has a narrower algorithm class, state it. Randomization and arbitrary-point algorithms are separate models.

Implicit oracle: full J_{λF} or an explicitly stated single-valued selection. Prove or assume coverage and identify all-branch versus selected-branch guarantees. Separate fixed bounded steps, chosen growing steps, and cost of realizing a resolvent from F evaluations. Exact unbounded-step oracle complexity must not be compared with point-query complexity as equal-cost work.

Targets: an algorithm breaking squared-residual O(1/N), a matching lower bound and sharp τ transition, or a precise intermediate geometric condition with actual rate payoff. Small-N PEP must distinguish finite-data relaxation from global WMVI interpolation; an SDP upper bound for a fixed method is not a minimax lower bound for all algorithms. Provide primal/dual feasibility and tolerances or exact certificate where applicable.

Initial independent seats (all gpt-6.3-astra, max): constructor—explicit upper bounds and multistep invariants; adversary—resisting oracle/lower bound/PEP with runnable computation; translator—exact PPA contrast and primary frontier. Each writes only its report and assigned code directory, does not read unpublished other reports. Root coordinates. Root publishes findings before cross-review. No bare priority or solved-open-problem claim without proof and independent reconstruction.

No additional hypotheses silently enter the original class. Stop a failed route once a counterexample is explicit, retain the valid narrower result and exact missing proof obligation. Deliver direct mathematical statements, proofs, reproducible data and primary literature comparisons.


## v2 — author-locked precision closure

The author formally locks explicit_phase.md and resolvent_budget.md at commit 90245cb0fcbbfa1fb430acae1382cdf4f9a199a4 as the core paper skeleton. Work only on (1) exact prior-art boundaries, including actual LongTails core Lean proofs and 2023–2026 Minty/star-cocoercive/WMVI oracle lower bounds; (2) joint minimax dependence on N and δ=1−τ as τ↑1. No unrelated geometric conditions, models, applications, or old conjugacy branch.

Preserve the v1 oracle, normalization and output conventions. A weaker-model, per-method, or dimension-dependent bound is not the original minimax result. Existing lower bounds are 1/[4(N+1)] and the exact plateau for τ≥cos(π/(N+1)); current best upper bound is min{1,27/[4δ²N]}. Investigate cyclic-shift blocks with m≈δ⁻¹ᐟ² and zero chains, and any genuine matching improvement. A guessed exponent or small-N fit stays open. If no matching theorem is proved, give the strongest rigorous two-sided joint bounds and the exact remaining gap.

Three independent seats: prior-art forensic/source comparison; lower-bound construction and adversarial review; upper-bound optimization/restart and invariants. Read no unpublished continuation reports until root publishes results. Write only assigned appended report sections and assigned code, keep the two locked canonical files intact until root integrates checked changes. A no-hit literature search never proves complete originality. Distinguish a prior theorem, a direct consequence, a new proof/constant/model, and an unverified source. User requests direct exact comparison and full proofs, not progress bureaucracy.

## v3 — smooth full-black-box upgrade

The author locks the joint C543 lower bound and C542 resolvent-budget law as the paper's two pillars. Investigate only upgrading C543 from deterministic linear-span to all deterministic and randomized adaptive exact-value black-box algorithms, with arbitrary query norms and arbitrary final output, while preserving global C-infinity, L-Lipschitz, WMVI coefficient tau and initial root radius R. Deadzone smoothing and random orthogonal rotations must be justified rather than assumed. A hard randomized instance is fixed independently of the realized algorithm seed. Dimension may depend on N and delta. Bounded-query or finite-precision results are narrower and must not be silently promoted. Optimize the 2500-squared constant only if proof simplicity survives. Three seats: full-model construction, independent adversarial/model review, smooth realization plus CDHS primary prerequisites. Preserve locked canonical proofs; write a new version only for actually proved stronger quantifiers.

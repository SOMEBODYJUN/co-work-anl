# Weak Minty acceleration and oracle phase transitions

RUN: RUN-20261226-weak-minty-acceleration, specification v1, 2026-12-26.

Study only algorithmic residual rates, oracle lower bounds and sharp parameter barriers. Intrinsic metric research remains preserved but is not the active task.

Common object: smooth or globally L-Lipschitz single-valued F:R^n→R^n, a zero x* satisfying <F(x),x−x*>≥ρ||F(x)||² for every x, ρ≤0, ||x0−x*||≤R. State when smoothness is added. Normalize L=R=1 when convenient and set τ=−ρL. User-supplied frontier assertions require primary-source verification, including sign/factor conventions.

Explicit oracle: one exact evaluation F(x) per query, all deterministic adaptive linear-span algorithms x_{j+1}∈x0+span{F(x0),…,F(xj)}; allow knowledge of L,ρ,R, no knowledge of x*. Distinguish best queried residual, last queried residual, and an extra unqueried output. Worst case permits dimension depending on query budget. If a lower bound has a narrower algorithm class, state it. Randomization and arbitrary-point algorithms are separate models.

Implicit oracle: full J_{λF} or an explicitly stated single-valued selection. Prove or assume coverage and identify all-branch versus selected-branch guarantees. Separate fixed bounded steps, chosen growing steps, and cost of realizing a resolvent from F evaluations. Exact unbounded-step oracle complexity must not be compared with point-query complexity as equal-cost work.

Targets: an algorithm breaking squared-residual O(1/N), a matching lower bound and sharp τ transition, or a precise intermediate geometric condition with actual rate payoff. Small-N PEP must distinguish finite-data relaxation from global WMVI interpolation; an SDP upper bound for a fixed method is not a minimax lower bound for all algorithms. Provide primal/dual feasibility and tolerances or exact certificate where applicable.

Initial independent seats (all gpt-6.3-astra, max): constructor—explicit upper bounds and multistep invariants; adversary—resisting oracle/lower bound/PEP with runnable computation; translator—exact PPA contrast and primary frontier. Each writes only its report and assigned code directory, does not read unpublished other reports. Root coordinates. Root publishes findings before cross-review. No bare priority or solved-open-problem claim without proof and independent reconstruction.

No additional hypotheses silently enter the original class. Stop a failed route once a counterexample is explicit, retain the valid narrower result and exact missing proof obligation. Deliver direct mathematical statements, proofs, reproducible data and primary literature comparisons.

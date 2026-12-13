# Strict weakening of the complete DD convergence hypotheses

The author's question is whether a clean, model-checkable convergence theorem
can strictly weaken the original DD hypotheses while permitting infinite total
trajectory length. Original scope must be retained: arbitrary nonempty closed
S in finite dimension, true residual, one input nearest-anchor witness per
allowed edge, the original PPA and its quantifiers. Coverage, zero absorption
and localization remain explicit.

Baseline snapshot: d1a13ce066635f7078f1d8253cbcad3b347184ce.
Read AGENTS.md, RESEARCH_PROTOCOL.md, research/topics/dd2/core.md and
dd1_recovery.md. C518 and C519 add geometry/model restrictions; neither is a
strict logical weakening on the original class. Do not silently assert otherwise.

Question: Can one state and prove a unified sufficient condition H_new with
H_DD => H_new, a certified instance of H_new outside H_DD with infinite
trajectory length, and an independently checkable operator-level hypothesis?
Do not use a disjunction with the old theorem as a cosmetic solution. Do not
assume existence of an unknown correction/Lyapunov function without a practical
verification interface, or require a trajectory Cauchy/variation condition.

HYP-001: New edge-level direction information, uniform scalar functions and
finite algebraic certificates may be explored, but extra assumptions must be
shown to follow from every old DD instance if strict weakening is claimed.
HYP-002: Negative results must identify the precise information model excluded;
no conclusion about all conceivable convergence conditions from a single family.

Three independent first reports: constructor proposes a mechanism and proves it;
adversary seeks universal closed-set obstructions and scalar-indistinguishable
examples; translator audits exact inclusion and proposes a checkable formulation.
Agents use gpt-6.3-astra at max as explicitly requested. Reports stay in this RUN,
not the canonical claim register until independently checked. Do not read other
unpublished reports. A reviewed useful result is committed and pushed; otherwise
save an honest checkpoint and the exact remaining obligation.

## Subsequent author steering

The author rejected C520 as the desired research contribution: its local
all-target distance budget and telescoping argument do not develop the original
DD seesaw. Keep its mathematical record, withdraw the main-line recommendation,
and do not call the original goal completed. Future work must retain the joint
residual, defect and nearest-point geometry. Do not substitute an arbitrary
potential, all-target distance budget, summable unknown correction or future-tail
condition. A concrete remaining question is common geometric realizability of
two adjacent original graph edges and whether their compensation can interact.

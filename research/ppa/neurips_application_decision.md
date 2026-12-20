# NeurIPS application decision

## Primary application

The primary NeurIPS-facing application is **H-certified last-iterate self-play in degenerate zero-sum games**.

The host is an existing learner such as GDA, OGDA, extragradient or CFR running on OpenSpiel. H is a release gate around the host update. It certifies the current policy that will actually be deployed.

The target gap is specific. Average regret and average-policy exploitability can be acceptable while the current policy keeps rotating or drifting along a non-isolated Nash set. A live agent cannot deploy the average of all historical policies after an episode begins. The theory contributes point convergence or bounded projected drift for the current policy in the degenerate, rotational, non-Fejér regime.

## Why this is a real application problem

This applies to self-play, adversarial policy training, online bidding, resource allocation and multi-agent control. The cost is policy churn, unstable releases, repeated rollback and an exploitable current policy. H is valuable when the host already works on standard stationary games but loses last-iterate stability under duplicate actions, redundant policy coordinates, nonconvex parameterization or time-varying opponents.

## Public host and controls

Use OpenSpiel for exact matrix and extensive-form game interfaces, exploitability/NashConv evaluation and reproducible policy logs. Use a duplicated-action zero-sum matrix family as the controlled non-isolated equilibrium benchmark, then use Kuhn or Leduc poker as the external imperfect-information check. The repository's finite-Fourier saddle family supplies the continuous nonconvex--nonconcave track where the H compiler is analytically available.

| Arm | Update | Acceptance |
|---|---|---|
| A | Existing host update | Existing host rule |
| B | Same update and same implicit oracle | Local residual or duality-gap gate |
| C | Same update and same implicit oracle | H profile, work-tube and projected-drift certificate |

Include OGDA, EG and regularized GDA as positive controls where their assumptions hold. On ordinary stationary bilinear games H should tie up to validator overhead. This is a required no-regression control.

## Main endpoint

The main endpoint is **last-policy stability at equal exploitability**, not average training loss.

Report last-iterate exploitability/NashConv, average-iterate exploitability, distance to the Nash set, projected policy drift, raw path length, branch switches, policy replacements, pseudo-gradient calls, wall-clock time and H overhead. The key result is a reduction in current-policy drift or release churn in the degenerate regime while preserving normal host behavior.

## High-impact external validation

AC power-flow branch certification is the second application. It has a stronger physical safety narrative and public MATPOWER/pandapower/VeraGrid hosts. The same H idea can reject an alternative root with the same nodal residual while preserving a high-voltage continuation branch. The GMD alternative-root case is a strong validation because the alternative branch can remain within ordinary voltage ranges, so a fixed voltage threshold is insufficient. It should be used as external validation after the game benchmark, with continuation power flow as a serious reference.

Gauge-aware pose-graph SLAM is a third extension. It maps H's non-isolated solution-set geometry to SE(d) gauge freedom and ambiguous loop closures, but it requires a more difficult candidate-edge replay and gauge-quotient implementation.

## Go/no-go gates

Proceed to the NeurIPS paper only if all are observed on public-host and exact tracks:

1. H reduces last-policy drift or branch switches where the equilibrium set is non-isolated.
2. H preserves exploitability and reward on unique-root and standard-game controls.
3. The gain remains after equalizing pseudo-gradient calls and including validator overhead.
4. The result becomes neutral when OGDA, EG or regularization already guarantees last-iterate stability.
5. The equilibrium distance oracle and candidate policy logs are reproducible.

Do not claim that H replaces OpenSpiel algorithms, OGDA, EG, CFR or regularized GDA. The claim is that H adds a certified current-policy release layer in a regime where average metrics do not certify last-iterate deployment stability.

## Paper title

**Branch-Certified Last-Iterate Self-Play in Degenerate Nonconvex Games**

The AC power-flow study provides the physical branch-selection validation. The underground exploration study remains a task-level transfer application after a real host exposes candidate branches.

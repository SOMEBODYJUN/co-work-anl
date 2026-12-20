# Candidate application: H-certified last-iterate self-play in degenerate zero-sum games

## Executive decision

This is a viable **NeurIPS application/method direction** if the paper is framed as a last-iterate certification layer for nonconvex, nonconcave and degenerate game learning. It is not credible as a claim that H replaces CFR, OGDA or extragradient on ordinary bilinear games. On well-conditioned games, those methods should remain the control arm and H should tie them up to validator overhead.

The defensible contribution is narrower and more useful:

> When an existing self-play host produces locally acceptable policy corrections but the Nash set is non-isolated, rotational, or temporarily perturbed, H certifies one deployed policy branch and bounds transverse/tangent drift. The certificate targets the **last policy that will actually be deployed**, whereas average regret and average policy exploitability can hide cycling and branch drift.

The paper must demonstrate this on a public game host and on a transparent hard family with exact equilibrium geometry. A 2-D rotation plot alone is insufficient.

## Why this is an application problem

A live agent cannot execute an average of policies after the episode has started. It needs a current policy whose exploitability is acceptable and whose behavior does not keep switching between equilibrium branches. This matters in competitive self-play, adversarial policy training, online bidding and distributed resource allocation.

The failure mode is common when the game has any of the following features:

- duplicate actions, redundant information sets, or symmetry, producing a continuum of Nash policies;
- a skew interaction block, which creates rotational policy updates;
- nonconvex policy parameterization or periodic features;
- a slowly changing opponent, data distribution or environment;
- stale or minibatch gradients, so the update is not Fejer monotone.

In these regimes a low average regret or low average exploitability does not imply that the current policy is converging to a single usable policy. The relevant deployment quantities are last-iterate exploitability, policy-to-policy movement, branch switches, and the cost of replacing a policy in the live system.

## Literature boundary and the exact gap to target

The gap should be stated precisely rather than as a blanket claim that game learning fails.

- OpenSpiel is a public framework containing zero-sum, general-sum, matrix, sequential and imperfect-information games, with Python/C++ algorithms and exploitability/NashConv utilities. It is a reproducible host for the experiments.
- `STay-ON-the-Ridge` (COLT 2023) explains that in nonconvex--nonconcave min--max problems known gradient methods can cycle or fail to converge to a game-theoretically meaningful point.
- NeurIPS 2023 work on time-varying zero-sum games notes that most established last-iterate results assume a stationary repeated game, and that EG and OGDA can behave differently under periodic perturbations.
- NeurIPS 2022 regularized GDA obtains last-iterate bounds in zero-sum Markov games after adding entropy regularization. This gives a strong baseline, but it changes the problem and selects a particular policy through the regularizer.
- Existing last-iterate results for bilinear or strongly regularized games are not a counterexample to this proposal. They define the positive control regime. The target is the degenerate/nonmonotone regime where strict monotonicity, a unique equilibrium, a fixed game, or an entropy selection rule is unavailable.

The paper should report which baseline theorem applies to each game. A result is interesting only on rows where the broad baseline assumptions are false and the H assumptions are true.

References

- OpenSpiel, https://github.com/google-deepmind/open_spiel and https://openspiel.readthedocs.io/en/stable/intro.html
- Daskalakis et al., *STay-ON-the-Ridge: Guaranteed Convergence to Local Minimax Equilibrium in Nonconvex-Nonconcave Games*, COLT 2023, https://proceedings.mlr.press/v195/daskalakis23b.html
- Feng et al., *On the Last-iterate Convergence in Time-varying Zero-sum Games*, NeurIPS 2023, https://proceedings.neurips.cc/paper_files/paper/2023/hash/457ab261562014550e53351422f69834-Abstract-Conference.html
- Zeng et al., *Regularized Gradient Descent Ascent for Two-Player Zero-Sum Markov Games*, NeurIPS 2022, https://proceedings.neurips.cc/paper_files/paper/2022/hash/df2a0ada77d0d126841ba2a2f67f875e-Abstract.html
- Wu et al., *Learning Zero-Sum Linear Quadratic Games with Improved Sample Complexity and Last-Iterate Convergence*, arXiv:2309.04272, https://arxiv.org/abs/2309.04272

## What H contributes

For a saddle operator (F), let (S=operatorname{zer}F) be the Nash set in the chosen policy coordinates. For an implicit correction (x^{k+1}=y^k+lambda F(y^k)), H evaluates the distance profile

\[
 H_{y,v}(\tau)=\frac{d(y+\tau v,S)^2}{\|v\|^2}-\tau^2, \qquad v\in F(y).
\]

The profile supplies three quantities that ordinary residual checks omit.

1. The intercept is the true distance-to-Nash residual.
2. The left slope is the directional defect of the game update.
3. The concavity surplus is the energy available to control a change of equilibrium branch or tangent drift.

The sequence theorem then uses one energy drop to control both normal error and projected or stroboscopic displacement. Under the stated (g^{-1/2}) integrability condition, the projected policy sequence can have finite total drift even when the raw update path has infinite length. This is exactly the situation in which a residual-only gate can accept a policy that is locally plausible but keeps rotating along the Nash manifold.

The implementation must present H as a **certificate/acceptance layer** around a host update. It must not silently change the game objective, planner, or equilibrium selection rule. If H rejects a step, the host can reduce the step, take an implicit correction, or retain the previous certified policy. Every rejection and fallback must be logged.

## Public host and three benchmark tracks

### Track A: OpenSpiel duplicated-action matrix games

Use OpenSpiel's matrix-game API to create a zero-sum RPS family in which one or more actions are exact duplicates. The aggregate RPS distribution can have an isolated value while the policy coordinates have a continuum of Nash policies because probability can be split across duplicate actions. This is a controlled non-isolated equilibrium set with an exact distance oracle.

Run the following arms with identical payoff batches and seeds.

- simultaneous GDA, the average-regret control;
- OGDA and extragradient, strong last-iterate controls on stationary bilinear rows;
- CFR/OMWU where available, reported as average-iterate/no-regret controls;
- implicit proximal update with residual-only acceptance;
- implicit proximal update with the H profile and drift budget.

The RPS rows are a sanity control. H should not claim a speedup there. The result should show that H preserves the standard solution and adds a branch-drift certificate without changing the host's policy on unique-root steps.

For reproducibility, the first matrix is the duplicated-action RPS matrix

\[
 A_{\mathrm{dup}}=\begin{bmatrix}
 0&0&-1&1\\
 0&0&-1&1\\
 1&1&0&-1\\
 -1&-1&1&0
 \end{bmatrix}.
\]

If $x$ and $y$ are row and column strategies, the Nash set in the interior is
\(\{x_1+x_2=x_3=x_4=1/3,\;y_1+y_2=y_3=y_4=1/3\}\), with the two duplicate-action splits free. The Euclidean distance to this affine slice intersected with the simplex is an exact projection problem. This gives a non-isolated equilibrium set without hiding the distance oracle behind a learned classifier.


### Track B: nonconvex--nonconcave continuous game from the repository

Use the finite-Fourier saddle family already specified in `research/ppa/real_application_value.md`:

\[
 L(u,v)=\frac{\alpha}{2}\|u\|^2+\phi_1(u)+u^\top Bv
 -\frac{\alpha}{2}\|v\|^2-\phi_2(v),
\]

with (\phi_i(s)=\sum_jw_{ij}[1-\cos(d_{ij}^{\top}s)]), a skew cross block (B), and (a>\alpha). This is a genuine nonconvex--nonconcave saddle operator with rotational dynamics. The full-space zero set, residual bound, proximal fixed-point contraction and H profile are analytically available.

Use the repository's same-oracle comparison at α=1, a=5, β=7 as the calibrated row. It already gives, for target contraction (r=1/2), the strict certified-step ordering

\[
 \lambda_H\approx0.8596 < \lambda_{\rm angle}\approx1.1748
 < \lambda_{\rm residual}\approx1.4485.
\]

Report this as a certificate/inner-solver cost reduction, not as a claim that no bespoke spectral proof can recover the same constant.

To obtain a non-isolated equilibrium while retaining exact geometry, add redundant Fourier coordinates or duplicate feature channels whose aggregate contribution is unchanged. The equilibrium set is then a known affine or product manifold. H measures the normal error and the tangent drift separately.

### Track D: periodic zero-sum game and the stroboscopic certificate

The strongest direct match to the theory is a phase-periodic game. Wrap a small OpenSpiel matrix game with a known phase $p_k\in\{0,\ldots,m-1\}$ and use payoff matrix $A_{p_k}$, with $A_{k+m}=A_k$. This models seasonal competition, a periodically changing resource price, or a repeated opponent whose environment has a known cycle. The lifted state is $(policy,p)$, and the object to certify is the $m$-step map from phase $p$ back to phase $p$.

This is not an invented failure mode. The NeurIPS 2023 time-varying zero-sum study reports that, in periodic games, extragradient can converge while OGDA and momentum diverge. It therefore gives a public, high-quality negative control for the claim that all optimistic methods behave alike. H's stroboscopic/two-step theorem can be tested on the phase-lifted map: the raw policy path may have nonzero or infinite total length, while the phase-sampled policy sequence has finite drift and converges to one periodic policy cycle.

Report both quantities. A claim of ordinary last-iterate convergence would be false when the true optimum is periodic. The honest application claim is that H certifies a stable **phase-aware policy cycle** and detects when a stationary-policy release is invalid. This gives a realistic deployment rule for systems whose opponent or demand has a known periodic schedule.

### Track C: public imperfect-information game proxy

Use OpenSpiel Kuhn/Leduc poker or another small imperfect-information zero-sum game as a policy-level proxy. The policy is represented in sequence form or a differentiable softmax chart. Compare current-policy exploitability/NashConv with average-policy exploitability, and log policy displacement after every update. The purpose of this track is external validity, not a theorem about every poker implementation.

The paper must state the coordinate chart and how $d(\cdot,S)$ is computed. For a small game, compute the Nash set by a linear program or a high-accuracy equilibrium polytope. For a larger game, use a certified lower/upper distance bound and label the result as empirical rather than exact.

PettingZoo can be a secondary host for a stochastic multi-agent RL check, but it should not be the first implementation. Stochastic policy-gradient noise makes the distance-to-Nash oracle and the H assumptions harder to audit. OpenSpiel gives exact exploitability utilities and is therefore the reproducibility anchor.

## Experimental protocol

### Baselines and fairness

All arms receive the same initial policies, action batches, random seeds, learning-rate grid, oracle call budget and stopping tolerance. If H uses an implicit inner solve, count every pseudo-gradient evaluation and report the inner residual. The residual-only and angle-only arms must use the same proximal oracle and differ only in information retained by the certificate.

Do not compare H against a deliberately broken host. Include OGDA, EG and a regularized GDA control on the rows where each is applicable. A standard stationary bilinear game must be a no-degradation control.

### Metrics

Report all of the following at each iteration and in aggregate:

- last-iterate exploitability or NashConv;
- average-iterate exploitability;
- distance to the Nash set and distance of the projection to its final point;
- policy displacement ‖ both one-step and cumulative projected drift;
- raw path length, to expose the permitted infinite-length regime;
- branch switches or duplicate-action mass transfers;
- fraction of updates rejected, shortened or reverted by H;
- pseudo-gradient evaluations, wall-clock time and memory;
- reward/regret and deployment-window regret when only the current policy is executed.

The main plot should have four panels: last vs average exploitability, policy drift, H surplus/acceptance decisions, and oracle calls at matched final exploitability.

### Hypotheses

- **H1, no-regression control.** On standard stationary bilinear/OpenSpiel rows, H and the best existing last-iterate method have the same equilibrium and comparable or slightly higher cost due to certification overhead.
- **H2, degenerate branch.** On duplicate-action or redundant-information rows, an average-regret baseline can have a small average exploitability while its current policy keeps oscillating or moving along the equilibrium manifold. H gives finite projected drift and a stable final policy.
- **H3, nonconvex rotation.** On the Fourier saddle family, residual-only and angle-only certificates require larger steps or more inner calls for the same certified contraction. H retains the skew block and is strictly better in the same-oracle threshold already recorded in `real_application_value.md`.
- **H4, perturbation.** Under a piecewise-stationary or periodic perturbation, H either certifies a stable policy within each stationary segment or explicitly rejects the claim when the moving-equilibrium assumptions fail. The latter is a valid negative result and prevents overclaiming.

A successful result is not simply “H converges.” It is a paired result at equal final exploitability and safety: the H arm must reduce last-policy drift, branch switches or policy replacement cost while the validator overhead is reported and remains acceptable.

## Real deployment interpretation

This application has a real operational interpretation without pretending that a toy game is a production system. In self-play training, adversarial policy updates and online competitive control, a controller may publish one policy checkpoint to a live agent or downstream service. Averaging all historical policies is unavailable after publication. A policy that keeps moving along an equilibrium manifold can change actions materially even when exploitability and average regret look good.

H can be used as a release gate:

1. the existing learner proposes a policy correction;
2. the proximal solver returns one candidate;
3. H checks normal error, directional defect and tangent/branch surplus;
4. the system publishes the candidate only if the certificate passes, otherwise it reduces the step or retains the last certified policy.

The economic or safety proxy is reduced policy churn and fewer unstable releases, not a universal iteration-speed claim. The paper must quantify policy replacements, failed deployment windows and validator overhead.

## Falsification and go/no-go criteria

Stop this direction if any of the following occurs:

- H only reproduces a known OGDA/EG theorem on every row;
- the hard rows do not have a verifiable equilibrium set or a reproducible distance oracle;
- H's cumulative drift bound is not reflected in measured last-policy drift;
- H rejects so many valid updates that deployment regret or compute cost worsens;
- improvement appears only against vanilla GDA while OGDA, EG and regularized GDA already match it;
- the reported gain disappears when all baselines receive equal pseudo-gradient calls.

Proceed to a NeurIPS paper only if the public-host track and the exact continuous track agree on the same phenomenon: average metrics can be acceptable while the current policy is unstable, and the H certificate reduces this instability under assumptions that are explicitly checked.

## Minimal implementation order

1. Implement `h_degenerate_matrix` in OpenSpiel with duplicated actions and an exact Nash polytope/distance oracle.
2. Reuse the existing Fourier saddle oracle and H compiler from `research/ppa/real_application_value.md`.
3. Implement the five arms and common logging schema before adding any visual demo.
4. Run the stationary bilinear no-regression control.
5. Run the degenerate matrix and Fourier rows with a fixed seed grid and equal oracle budgets.
6. Add one small imperfect-information OpenSpiel game only after Tracks A and B pass.

The first deliverable is a table of last-iterate exploitability, projected drift and pseudo-gradient calls. A 3-D animation is optional and has no evidentiary value unless these tables support the claim.

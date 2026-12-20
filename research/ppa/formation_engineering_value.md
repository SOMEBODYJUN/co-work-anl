# Engineering value model for the finite-sensing application

This note compares the H-profile branch certificate with the two engineering baselines already used in the application chapter. The baseline comparison is worst-case and deterministic. It does not claim a hardware speedup.

## Baselines

**Residual-only implicit solve.** Accept a candidate whenever
\[
\|x-y-hF(y)\|\le\varepsilon.
\]
On the compactly supported potential witness, the same input and the same step have two roots with residuals below \(2.1\times10^{-16}\). One root has one sensing component and the other has four. Therefore the worst-case branch-selection failure of residual-only acceptance is one on this constructed input. Lowering \(\varepsilon\) cannot remove this ambiguity because both exact residuals are zero.

**Work-ball and H-profile certificate.** Accept only when the candidate is inside the work ball, the sensing graph is connected, and the directional velocity residual satisfies
\[
\|(I+hL(q))p-b\|\le\theta hg\|p\|.
\]
For the velocity-alignment model,
\[
\|F(y)\|^2D=h^2\|p\|^2
\]
is computed from the same Laplacian-vector product already needed by the solver. A connected-component pass costs \(O(N+E)\), a work-ball pass costs \(O(N)\), and the H-profile surplus uses no additional nonlinear solve.

## Quantified replay results

| graph | nodes | edges | certified \(h/h_{\rm safe}\) | inner solves on first step | detached components | drift budget used |
|---|---:|---:|---:|---:|---:|---:|
| path | 16 | 15 | 5.28 | 2 | 16 | 2.5% |
| ring | 32 | 32 | 7.38 | 2 | 32 | 0.3% |
| grid | 64 | 112 | 10.56 | 2 | 8 | 5.2% |
| grid | 144 | 264 | 15.84 | 1 | 12 | 3.4% |

The connected branch remains connected for five outer steps in all four replays. The detached construction has zero proximal-equation residual in every case and is rejected by the work-ball and graph tests.

## What can be claimed as engineering value

1. **Branch-failure prevention.** On the explicit same-input witness, residual-only acceptance has no information to distinguish a valid connected root from a disconnected true zero. The certificate rejects the disconnected root deterministically.
2. **Larger certified synchronization step.** Relative to the explicit displacement safety cap used in the replay, the accepted implicit branch operates at 5.28--15.84 times that cap. This is a safety-domain comparison. It is not a wall-clock or physical-time speedup claim.
3. **Low certificate overhead.** The additional work is one graph traversal, a work-ball check, and norm arithmetic. The H surplus reuses the Laplacian product. The replay needs one or two sparse linear solves on the first inner step.
4. **Auditable failure semantics.** When a candidate is rejected, the system can report a violated condition, such as leaving the work ball, losing graph connectivity, or exceeding the velocity-equation residual. Residual-only solvers provide no branch-level diagnosis.

Dollar savings, hardware reliability, packet-loss robustness, and total mission time require a platform-level benchmark against the specific MPC, safety-filter, or graph-repair controller used by the partner. The current theorem supports the four claims above and does not support a universal runtime or cost claim.

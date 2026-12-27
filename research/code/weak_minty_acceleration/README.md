# Weak Minty complexity checks

Run from the repository root:

```sh
python3 research/code/weak_minty_acceleration/lower_pep/verify_global_chains.py
python3 research/code/weak_minty_acceleration/lower_pep/verify_ogda_identities.py
python3 research/code/weak_minty_acceleration/implicit/check_spherical.py
```

- `verify_global_chains.py`: Python 3.12.16 integer/rational checks at N=2,3,4,5, seven values per known coordinate and an exactly zero last coordinate. Verifies global-hard-instance residual floors, anchored inequality and attaining trajectories on this finite grid. Cosine thresholds are displayed to nine decimal places. No randomness or SDP solver. [Output](lower_pep/global_chains.txt).
- `verify_ogda_identities.py`: Python 3.12.16 / SymPy 1.14.0, four exact zero remainders for the two descent identities and two equivalent completions of the corrected potential. Also reproduces the withdrawn earlier formula's counterexample. [Output](lower_pep/ogda_identities.txt).
- `check_spherical.py`: Python 3.12.16 / NumPy 2.3.5 float64. L=1.7, R=1.25, step cap=1.6, N=2,3,4,5 and h=0,1. Seed 20261226, 512 sampled Jacobians per case, finite-difference scale equal to the transition width times 1e-5, absolute tolerance 2e-13 and finite-difference tolerance 1e-8. Checks triangular exact-resolvent equations, residual norm, hidden-coordinate support, root distance, budget, anchored inner product and derivative. [Output](implicit/spherical_checks.txt). Maximum implicit-equation error was 5.088e-16; maximum derivative finite-difference error was 1.158e-10. The non-smooth clip boundary is avoided by these derivative probes.

These are finite formula/regression checks. The canonical [explicit proof](../../topics/weak_minty_complexity/explicit_phase.md) and [implicit proof](../../topics/weak_minty_complexity/resolvent_budget.md) establish all inputs, global Lipschitz conditions, arbitrary algorithm coefficients and resisting-oracle consistency. There is no finite SDP interpolation claim and no extrapolation of an asymptotic rate from the four numerical rows.

Joint-parameter checks (run from the same root):

```sh
python3 research/code/weak_minty_acceleration/joint_upper/verify_gate.py
python3 research/code/weak_minty_acceleration/joint_upper/verify_halpern.py
python3 research/code/weak_minty_acceleration/joint_lower/verify_hessenberg.py
```

- `joint_upper/verify_gate.py`: Python 3.12.16 / SymPy 1.14.0, exact Gaussian-rational finite moment witnesses at m=1,2,4,8,12,16,20,24 and δ=1/(64m). All moments through m vanish; m+1 is visible. Spectrum, weighted slack, anchor inequality and 9,408 point-pair gate/Lipschitz inequalities checked exactly. [Output](joint_upper/gate.txt). Uniform constants and continuum-node existence are proved in [C543](../../topics/weak_minty_complexity/joint_regime.md#wm-joint-minimax), not inferred from this sample.
- `joint_upper/verify_halpern.py`: SymPy verifies the three energy/geometry identities exactly, all remainders zero. NumPy 2.3.5 checks twelve deterministic eight-block examples at δ=1,1/16,1/256,1/4096, both geometry branches, 288–32824 actual calls; scaled tolerance 2e-10. [Output](joint_upper/halpern.txt). This reconstructs LongTails' public value-only algorithm; it is not claimed as a new upper method.
- `joint_lower/verify_hessenberg.py`: NumPy 2.3.5 / SciPy 1.17.0, deterministic float64 matrix-free checks through dimension10001. [Output](joint_lower/hessenberg.txt). Checks an independently proved constant-residual transition; the exponential lower alone is insufficient for the matching long-budget bound.

Smooth arbitrary-point black-box checks:

```sh
python3 research/code/weak_minty_acceleration/blackbox_constructor/verify_copies.py
python3 research/code/weak_minty_acceleration/blackbox_adversary/verify_exposure.py
python3 research/code/weak_minty_acceleration/blackbox_smoothing/check_margins.py
```

Python 3.12.16, SymPy 1.14.0 and exact rational/Gaussian-rational arithmetic. No random sampling or SDP. The first script uses seven actual core examples, 63 normalized predecessor checks with amplitudes through 10^120, 189 anchored checks, 126 residual tests and 1071 weighted Lipschitz pairs ([copies.txt](blackbox_constructor/copies.txt)). The second verifies 95 finite projection trace averages and 24 WMVI identities/normalized gate tests through 10^±150 ([exposure.txt](blackbox_adversary/exposure.txt)). The last checks the exact scalar margins and 2400 constant ([margins.txt](blackbox_smoothing/margins.txt)). These checks do not prove the conditional Haar law; the complete [C543-v2 proof](../../topics/weak_minty_complexity/blackbox_joint.md#wm-blackbox-joint) proves the global and all-algorithm statements analytically.

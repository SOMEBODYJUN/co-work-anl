# Intrinsic monotonization checks

Run from the repository root:

```sh
python3 research/code/intrinsic_monotonization/verify_geometry.py
python3 research/code/intrinsic_monotonization/verify_critical_rotation.py
python3 research/code/intrinsic_monotonization/verify_separation.py
```

Environment: Python 3.12.16, SymPy 1.14.0. No external data or randomization.

`verify_geometry.py` uses exact symbolic algebra for the arbitrary-angle radial strain tensor, three-dimensional coordinate sectional curvatures, nonnormal planar and mixed three-dimensional fields, the Weak Minty identity, the Hopf disk and the planar radial/angular block. Its recorded output is [verify_geometry.output.txt](verify_geometry.output.txt). These identities support C533 and C536; global existence and smooth gluing are proved analytically in the [topic](../../topics/intrinsic_monotonization/README.md).

`verify_critical_rotation.py` uses binary64 arithmetic for 4096 implicit steps with F=-I+J, lambda=kappa=1 and initial point (1,0). It compares ordinary Euclidean PPA, the actual hyperbolic exponential step and the flat twist control, including a direct hyperboloid exponential check. Maximum absolute radial discrepancy was 2.22e-16. Its recorded output is [verify_critical_rotation.output.txt](verify_critical_rotation.output.txt). This is a finite check of the C535 rotational example, not a test of every matrix or input.

`verify_separation.py` uses exact SymPy algebra for C537/C538: it recomputes both two-dimensional Lie derivatives, determinants and curvatures from the metrics, the zero-line Jacobian, the three-dimensional Killing rotation, warped strain, gradient bound and transverse rate. Both groups passed. [verify_separation.output.txt](verify_separation.output.txt) records the output. Completeness and exclusion of every complete flat metric are analytical results, not established by these finite algebra checks.

# Sharp distance-profile certificates for complete proximal steps

This is the revised manuscript after the first SIAM red-team round. The paper is intentionally restricted to three audited layers.

1. A complete-fiber one-step distance-profile theorem with a sharp two-branch threshold.
2. A degree-based coverage compiler for a skew-coupled saddle class.
3. A fully explicit nonlinear skew-coupled VI with complete resolvent coverage and a strict same-oracle comparison against residual-only and scalar strong-monotonicity certificates.

The manuscript does not claim a general nonmonotone PPA theory, universal finite-length convergence, or an ADMM/Douglas--Rachford theorem.

## Build

```bash
tectonic main.tex
```

The deterministic model check is in `../../code/siopt_distance_profile_v2/verify.py`.

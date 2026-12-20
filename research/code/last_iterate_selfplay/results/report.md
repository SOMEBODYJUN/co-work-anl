# H-certified last-iterate self-play benchmark

NumPy-only exact duplicated-action RPS and finite-Fourier saddle. The host is explicit GDA. The residual arm shortens high-residual proposals. The H arm additionally checks a distance-profile energy drop and tangent/step budget, then uses an implicit correction or retains the last certified state.

| track | arm | seed | last exp. | average exp. | final distance | policy drift | tangent drift | switches | eval/update | rejects |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| duplicated_rps | host_gda | 0 | 0.6154 | 0.0398 | 0.3527 | 192 | 6.164 | 23 | 1.000 | 0 |
| fourier_saddle | host_gda | 0 | 2.724e+45 | 8.863e+42 | 1.12e+45 | 3.526e+45 | 3.526e+45 | 0 | 1.000 | 0 |
| duplicated_rps | host_gda | 1 | 0.6116 | 0.03977 | 0.353 | 192 | 6.204 | 23 | 1.000 | 0 |
| fourier_saddle | host_gda | 1 | 2.743e+45 | 8.922e+42 | 1.127e+45 | 3.55e+45 | 3.55e+45 | 0 | 1.000 | 0 |
| duplicated_rps | host_gda | 2 | 0.6171 | 0.03982 | 0.3526 | 192 | 6.2 | 22 | 1.000 | 0 |
| fourier_saddle | host_gda | 2 | 2.767e+45 | 9.003e+42 | 1.137e+45 | 3.582e+45 | 3.582e+45 | 0 | 1.000 | 0 |
| duplicated_rps | residual_only | 0 | 0.8491 | 0.02243 | 0.3744 | 91.86 | 3.005 | 20 | 1.996 | 1195 |
| fourier_saddle | residual_only | 0 | 3.46e+18 | 2.116e+16 | 1.422e+18 | 5.817e+18 | 5.817e+18 | 0 | 2.000 | 1000 |
| duplicated_rps | residual_only | 1 | 0.8495 | 0.02245 | 0.3745 | 91.84 | 3.011 | 19 | 1.996 | 1195 |
| fourier_saddle | residual_only | 1 | 3.485e+18 | 2.131e+16 | 1.432e+18 | 5.858e+18 | 5.858e+18 | 0 | 2.000 | 1000 |
| duplicated_rps | residual_only | 2 | 0.8518 | 0.02246 | 0.3744 | 91.81 | 3.025 | 21 | 1.996 | 1195 |
| fourier_saddle | residual_only | 2 | 3.519e+18 | 2.152e+16 | 1.446e+18 | 5.917e+18 | 5.917e+18 | 0 | 2.000 | 1000 |
| duplicated_rps | h_gate | 0 | 0.6119 | 0.03955 | 0.3562 | 192 | 0.73 | 0 | 2.000 | 1200 |
| fourier_saddle | h_gate | 0 | 2.104e-10 | 0.02204 | 8.766e-11 | 23.07 | 23.07 | 0 | 2.624 | 1000 |
| duplicated_rps | h_gate | 1 | 0.6115 | 0.03955 | 0.3562 | 192 | 0.73 | 0 | 2.000 | 1200 |
| fourier_saddle | h_gate | 1 | 2.123e-10 | 0.02214 | 8.845e-11 | 23.23 | 23.23 | 0 | 2.625 | 1000 |
| duplicated_rps | h_gate | 2 | 0.6107 | 0.03955 | 0.3562 | 192 | 0.73 | 0 | 2.000 | 1200 |
| fourier_saddle | h_gate | 2 | 2.056e-10 | 0.02233 | 8.568e-11 | 23.61 | 23.61 | 0 | 2.627 | 1000 |

## Interpretation

Duplicated RPS has a non-isolated Nash set because actions 0 and 1 are exact duplicates. Its aggregate exploitability can be low while the current duplicate split moves. The H arm limits this tangent branch movement. The Fourier row is a rotational/nonconvex saddle with an exact origin distance oracle. This is an exact synthetic benchmark and does not claim to replace OpenSpiel OGDA, EG or CFR on ordinary stationary games.

## Reproduction

```bash
python3 research/code/last_iterate_selfplay/last_iterate_selfplay_experiment.py
```

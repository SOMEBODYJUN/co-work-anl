# NeurIPS game compiler result

Calibrated finite-Fourier nonconvex/nonconcave saddle instance with the same proximal oracle and target contraction.

| certificate | lambda | inner contraction | calls / outer step | total calls | certifies under lambda <= 0.5 |
|---|---:|---:|---:|---:|---|
| H_skew_aware | 0.3885899870 | 0.6361856903 | 31 | 5425 | yes |
| angle_only | 0.6620170930 | 0.6723516870 | 35 | 6125 | no |
| residual_only | 1.0193346152 | 0.6872926042 | 37 | 6475 | no |

For target r=0.9 and relative inner tolerance 1e-6, H requires 5,425 pseudo-gradient calls in the normalized outer budget, versus 6,125 for angle-only and 6,475 for residual-only. H is also the only certificate that proves the target at a practical lambda cap of 0.5.

This is an executable analytic compiler result. The next host-level result must add OpenSpiel duplicated-action and periodic self-play logs with last-iterate exploitability and policy drift.

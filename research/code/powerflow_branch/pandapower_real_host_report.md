# Real pandapower host experiment

This report comes from pandapower's Newton AC power-flow host. Each row uses the same network, tolerances and solver, while the initialization stream creates high- and low-voltage Newton outcomes. H is a post-solve branch guard.

| case | arm | wrong branch | mission success | fallback | selected voltage | selected residual | guard evals |
|---|---|---:|---:|---:|---:|---:|---:|
| light_line | host | 0.350 | 0.650 | 0.000 | 0.6551 | 2.00e-14 | 0.00 |
| light_line | residual_only | 0.350 | 0.650 | 0.000 | 0.6551 | 2.00e-14 | 0.00 |
| light_line | h_guard | 0.000 | 1.000 | 0.350 | 0.9782 | 9.99e-16 | 1.00 |
| light_line | high_voltage_reference | 0.000 | 1.000 | 0.000 | 0.9782 | 9.99e-16 | 0.00 |
| nominal_line | host | 0.350 | 0.650 | 0.000 | 0.6598 | 7.63e-12 | 0.00 |
| nominal_line | residual_only | 0.350 | 0.650 | 0.000 | 0.6598 | 7.63e-12 | 0.00 |
| nominal_line | h_guard | 0.000 | 1.000 | 0.350 | 0.9378 | 4.02e-12 | 1.00 |
| nominal_line | high_voltage_reference | 0.000 | 1.000 | 0.000 | 0.9378 | 4.02e-12 | 0.00 |
| branch_ambiguity | host | 0.350 | 0.650 | 0.000 | 0.6552 | 1.69e-11 | 0.00 |
| branch_ambiguity | residual_only | 0.350 | 0.650 | 0.000 | 0.6552 | 1.69e-11 | 0.00 |
| branch_ambiguity | h_guard | 0.000 | 1.000 | 0.350 | 0.8341 | 2.59e-11 | 1.00 |
| branch_ambiguity | high_voltage_reference | 0.000 | 1.000 | 0.000 | 0.8341 | 2.59e-11 | 0.00 |

## What this proves

The production host itself returns two different roots on the branch-ambiguity network. Both roots satisfy the same nodal residual tolerance. The residual-only arm accepts the low-voltage candidate. H rejects it and falls back to the high-voltage host solve.

## Boundary

This is a real pandapower host run on a small public-package network. It is the first host-level result, not yet an IEEE 14/30-bus or GMD study. The next scale-up must include MATPOWER/pandapower IEEE cases and continuation power flow as a strong reference.

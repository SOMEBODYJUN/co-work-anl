# Application advantage experiment

The task is a 100-agent hazardous-zone inspection mission. The scheduler, formation controller, obstacles, route and fault sequence are shared by all three arms.

| scenario | arm | success | wrong root | disconnect steps | replans | recovery energy | total energy | H overhead | false rejects |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| open_field_unique_root | host_only | 1.000 | 0.000 | 0.00 | 0.00 | 0.00 | 113.62 | 0.00 | 0.00 |
| open_field_unique_root | host_residual | 1.000 | 0.000 | 0.00 | 0.00 | 0.00 | 113.62 | 0.00 | 0.00 |
| open_field_unique_root | host_H | 1.000 | 0.000 | 0.00 | 0.00 | 0.00 | 113.62 | 12.80 | 0.00 |
| narrow_corridor_ambiguity | host_only | 0.500 | 0.500 | 14.00 | 1.00 | 21.00 | 134.62 | 0.00 | 0.00 |
| narrow_corridor_ambiguity | host_residual | 0.500 | 0.500 | 14.00 | 1.00 | 21.00 | 134.62 | 0.00 | 0.00 |
| narrow_corridor_ambiguity | host_H | 1.000 | 0.000 | 0.00 | 0.00 | 0.00 | 113.62 | 12.80 | 0.00 |
| temporary_link_loss | host_only | 1.000 | 0.000 | 0.00 | 0.00 | 0.00 | 113.62 | 0.00 | 0.00 |
| temporary_link_loss | host_residual | 1.000 | 0.000 | 0.00 | 0.00 | 0.00 | 113.62 | 0.00 | 0.00 |
| temporary_link_loss | host_H | 1.000 | 0.000 | 0.00 | 0.00 | 0.00 | 113.62 | 12.80 | 0.00 |
| goal_change_unique_root | host_only | 1.000 | 0.000 | 0.00 | 0.00 | 0.00 | 107.11 | 0.00 | 0.00 |
| goal_change_unique_root | host_residual | 1.000 | 0.000 | 0.00 | 0.00 | 0.00 | 107.11 | 0.00 | 0.00 |
| goal_change_unique_root | host_H | 1.000 | 0.000 | 0.00 | 0.00 | 0.00 | 107.11 | 12.80 | 0.00 |
| obstacle_detour_ambiguity | host_only | 0.500 | 0.500 | 7.00 | 0.50 | 10.50 | 124.12 | 0.00 | 0.00 |
| obstacle_detour_ambiguity | host_residual | 0.500 | 0.500 | 7.00 | 0.50 | 10.50 | 124.12 | 0.00 | 0.00 |
| obstacle_detour_ambiguity | host_H | 1.000 | 0.000 | 0.00 | 0.00 | 0.00 | 113.62 | 12.80 | 0.00 |

## Interpretation

The open-field, link-loss and goal-change scenarios test harm-free behavior. H is useful in the corridor and detour scenarios only when the host exposes a locally plausible root that breaks the global sensing graph. The experiment reports validator overhead separately and does not claim universal improvement.

## Scope

This is a reproducible Python application model. It is not a CrazyChoir, Webots or hardware measurement.

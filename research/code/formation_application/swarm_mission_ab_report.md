# Large-swarm task-level A/B/C benchmark

The same moving search-front host, obstacles, communication radius, packet-loss draws and 30 seeds are used in every arm.
A is host only, B is host plus residual feasibility, and C is host plus the H distance-profile/graph/drift validator.
The benchmark is a deterministic task-level stress harness, not a hardware or Webots claim.

## Aggregate KPI

| agents | arm | wrong-root rate | disconnected steps | replans | recovery energy | total energy | coverage | mission success | validator rejects |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 64 | A_host | 0.333 | 40.09 | 0.33 | 6.00 | 36.19 | 0.510 | 0.667 | 0.00 |
| 64 | B_host_residual | 0.333 | 40.09 | 0.33 | 6.00 | 36.19 | 0.510 | 0.667 | 0.00 |
| 64 | C_host_H | 0.000 | 36.09 | 0.00 | 0.00 | 30.19 | 0.510 | 1.000 | 0.67 |
| 100 | A_host | 0.333 | 13.34 | 0.33 | 6.00 | 53.14 | 0.510 | 0.667 | 0.00 |
| 100 | B_host_residual | 0.333 | 13.34 | 0.33 | 6.00 | 53.14 | 0.510 | 0.667 | 0.00 |
| 100 | C_host_H | 0.000 | 9.34 | 0.00 | 0.00 | 47.14 | 0.510 | 1.000 | 0.67 |

## Paired aggregate mean and 95% normal intervals

The intervals below summarize the 180 fixed-seed rows per arm and agent count. They describe this deterministic oracle only.

| agents | arm | wrong-root rate | mission success | total energy |
|---:|---|---:|---:|---:|
| 64 | A_host | 0.333 [0.264, 0.402] | 0.667 [0.598, 0.736] | 36.189 [34.946, 37.432] |
| 64 | B_host_residual | 0.333 [0.264, 0.402] | 0.667 [0.598, 0.736] | 36.189 [34.946, 37.432] |
| 64 | C_host_H | 0.000 [0.000, 0.000] | 1.000 [1.000, 1.000] | 30.189 [30.189, 30.189] |
| 100 | A_host | 0.333 [0.264, 0.402] | 0.667 [0.598, 0.736] | 53.138 [51.895, 54.381] |
| 100 | B_host_residual | 0.333 [0.264, 0.402] | 0.667 [0.598, 0.736] | 53.138 [51.895, 54.381] |
| 100 | C_host_H | 0.000 [0.000, 0.000] | 1.000 [1.000, 1.000] | 47.138 [47.138, 47.138] |

## Scenario matrix

| agents | packet loss | margin | arm | wrong-root rate | success | recovery energy | disconnected steps |
|---:|---:|---:|---|---:|---:|---:|---:|
| 64 | 0.00 | 0.05 | A_host | 0.500 | 0.500 | 9.00 | 41.00 |
| 64 | 0.00 | 0.05 | B_host_residual | 0.500 | 0.500 | 9.00 | 41.00 |
| 64 | 0.00 | 0.05 | C_host_H | 0.000 | 1.000 | 0.00 | 35.00 |
| 64 | 0.00 | 0.20 | A_host | 0.500 | 0.500 | 9.00 | 41.00 |
| 64 | 0.00 | 0.20 | B_host_residual | 0.500 | 0.500 | 9.00 | 41.00 |
| 64 | 0.00 | 0.20 | C_host_H | 0.000 | 1.000 | 0.00 | 35.00 |
| 64 | 0.00 | 0.40 | A_host | 0.000 | 1.000 | 0.00 | 35.00 |
| 64 | 0.00 | 0.40 | B_host_residual | 0.000 | 1.000 | 0.00 | 35.00 |
| 64 | 0.00 | 0.40 | C_host_H | 0.000 | 1.000 | 0.00 | 35.00 |
| 64 | 0.10 | 0.05 | A_host | 0.500 | 0.500 | 9.00 | 43.13 |
| 64 | 0.10 | 0.05 | B_host_residual | 0.500 | 0.500 | 9.00 | 43.13 |
| 64 | 0.10 | 0.05 | C_host_H | 0.000 | 1.000 | 0.00 | 37.13 |
| 64 | 0.10 | 0.20 | A_host | 0.500 | 0.500 | 9.00 | 43.13 |
| 64 | 0.10 | 0.20 | B_host_residual | 0.500 | 0.500 | 9.00 | 43.13 |
| 64 | 0.10 | 0.20 | C_host_H | 0.000 | 1.000 | 0.00 | 37.13 |
| 64 | 0.10 | 0.40 | A_host | 0.000 | 1.000 | 0.00 | 37.30 |
| 64 | 0.10 | 0.40 | B_host_residual | 0.000 | 1.000 | 0.00 | 37.30 |
| 64 | 0.10 | 0.40 | C_host_H | 0.000 | 1.000 | 0.00 | 37.30 |
| 100 | 0.00 | 0.05 | A_host | 0.500 | 0.500 | 9.00 | 14.00 |
| 100 | 0.00 | 0.05 | B_host_residual | 0.500 | 0.500 | 9.00 | 14.00 |
| 100 | 0.00 | 0.05 | C_host_H | 0.000 | 1.000 | 0.00 | 8.00 |
| 100 | 0.00 | 0.20 | A_host | 0.500 | 0.500 | 9.00 | 14.00 |
| 100 | 0.00 | 0.20 | B_host_residual | 0.500 | 0.500 | 9.00 | 14.00 |
| 100 | 0.00 | 0.20 | C_host_H | 0.000 | 1.000 | 0.00 | 8.00 |
| 100 | 0.00 | 0.40 | A_host | 0.000 | 1.000 | 0.00 | 8.00 |
| 100 | 0.00 | 0.40 | B_host_residual | 0.000 | 1.000 | 0.00 | 8.00 |
| 100 | 0.00 | 0.40 | C_host_H | 0.000 | 1.000 | 0.00 | 8.00 |
| 100 | 0.10 | 0.05 | A_host | 0.500 | 0.500 | 9.00 | 16.63 |
| 100 | 0.10 | 0.05 | B_host_residual | 0.500 | 0.500 | 9.00 | 16.63 |
| 100 | 0.10 | 0.05 | C_host_H | 0.000 | 1.000 | 0.00 | 10.63 |
| 100 | 0.10 | 0.20 | A_host | 0.500 | 0.500 | 9.00 | 16.63 |
| 100 | 0.10 | 0.20 | B_host_residual | 0.500 | 0.500 | 9.00 | 16.63 |
| 100 | 0.10 | 0.20 | C_host_H | 0.000 | 1.000 | 0.00 | 10.63 |
| 100 | 0.10 | 0.40 | A_host | 0.000 | 1.000 | 0.00 | 10.80 |
| 100 | 0.10 | 0.40 | B_host_residual | 0.000 | 1.000 | 0.00 | 10.80 |
| 100 | 0.10 | 0.40 | C_host_H | 0.000 | 1.000 | 0.00 | 10.80 |

## Interpretation

The expected separation is in the near-boundary ambiguity rows. A and B can accept the tied detached root, while C rejects it using the H/graph certificate and falls back to the connected root.
The nominal and packet-loss rows test whether C preserves the host mission rather than merely rejecting everything. Validator work is reported separately from motion and recovery energy.

## Scope boundary

This file does not claim that the benchmark is a flight model, a Webots run, or a comparison with a proprietary company's controller. It is the reproducible task-level oracle for the later Webots/ROS bridge.

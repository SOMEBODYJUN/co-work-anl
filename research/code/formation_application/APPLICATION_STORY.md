# Application story for the Webots run

## Mission

One hundred micro-UAVs inspect a hazardous industrial zone after an incident. The host stack assigns a moving inspection route, keeps a formation through a narrow corridor, avoids no-entry structures, and maintains a finite sensing/communication graph. A temporary link loss and a large correction step occur at the corridor boundary. The task ends when the inspection sectors are covered and the formation returns as one connected component.

The story is a search-and-inspection mission. It is a safe engineering analogue for the user's swarm example and keeps the comparison focused on coordination reliability, recovery time and energy proxy.

## What the existing host does

CrazyChoir remains the host. Its task assignment, guidance, formation controller, Webots driver and low-level command path stay unchanged in arm A. The experiment adds a relay between the host command topic and the Webots driver.

The host can produce two locally plausible implicit corrections at the boundary. Both have an acceptable local residual. One preserves the work tube and the communication graph. The other separates the two halves of the swarm. A residual-only acceptance rule cannot distinguish them.

## Three synchronized arms

| Arm | Control workflow | Branch decision |
|---|---|---|
| A | Public host only | Host's original candidate selection |
| B | Same host plus residual-only gate | Accept candidate when local residual passes |
| C | Same host plus H relay | Check work-ball, graph, direction and cumulative `D` budget, then accept or reduce step |

Every arm receives the same initial poses, route, graph, obstacle map, packet-loss schedule, sensor noise, seed, tolerance and time budget. H is an acceptance layer. It does not become a new planner.

## The event shown in the report

At the corridor boundary the host exposes the tied roots. Arm A and arm B can select the detached root. The graph splits, the mission invokes its existing recovery path and extra energy is recorded. Arm C rejects that root before publication, takes the connected root or a reduced step, and continues the same mission.

The open-space control is equally important. When the host supplies a unique connected root, all three arms must accept the same command. Any H rejection in that control is a regression.

## Why this is not a cherry-picked claim

The repository contains two different checks.

1. The moving 64/100-agent oracle uses paired seeds, packet-loss levels and ambiguity margins. It measures task-level consequences.
2. `robustness_sweep.py` varies root separation, direction, agent count, packet loss and seed. It also offers a clean unique-root control. Across 4,320 ambiguous cases, H rejects every globally invalid root selected by the baseline and has zero false rejections in the clean control. Small shifts that leave the graph connected are not labeled failures.

These are conditional results. They establish where H should help and where it should tie the host. They do not establish that every swarm controller or every mission benefits.

## Webots acceptance outputs

The external run must produce one JSONL row per arm, scenario and seed with mission success, wrong-root acceptance, graph components, disconnect duration, replans, retries, fallbacks, formation RMS, edge margin, obstacle clearance, cumulative `D` drift, certified step, energy proxy, compute time, communication bytes and validator overhead.

The fail-closed `subject_gate.py` rejects the result if the public host did not execute, if the scenario matrix is incomplete, if metrics are null, or if a resource benefit at equal safety is missing.

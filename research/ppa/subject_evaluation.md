# Subject evaluation for the one-hour engineering demonstration

This is a strict gate review of the current formation application. The claim under review is that the H-profile can improve an existing swarm-control workflow by rejecting an incorrect implicit root before it causes disconnection, replanning and extra energy.

## Current verdict

**Research mechanism and dependency-local task oracle pass. Commercial demonstration fails.** The current repository has a correct mathematical branch witness, a 64/100-agent moving task oracle, and a four-agent Webots world. It still does not contain an executed public host controller or a host-integrated simulator experiment.

## Hard gates

### G0. Mathematical mechanism

Required evidence

- Same input and step with two exact roots.
- Residual-only can accept the wrong root.
- H checks work-tube, graph and cumulative drift.
- (D) is linked to physical pose drift.

Status

**Pass.** `branch_probe.py` and `paired_ab_experiment.py` provide this mechanism and the H identity.

### G1. Large moving task

Required evidence

- At least 50 agents, with a 100-agent run preferred.
- Agents move through a nontrivial task map.
- Finite communication radius and graph changes.
- Obstacles or narrow passages.
- Ground-truth pose, graph and task progress logs.

Status

**Partial.** `swarm_mission_ab.py` now runs a dependency-local moving task with 64 and 100 agents, finite communication, obstacles, 30 seeds, and A/B/C arms. It is a task oracle, not a Webots/ROS execution. The Webots product world still has four differential-drive agents, so the simulator-level G1 gate remains open.

### G2. Real host baseline

Required evidence

At least one public, runnable host controller must be used without replacing its nominal control logic. Candidate hosts include Crazyswarm/Crazyswarm2, Mavswarm, a ROS2 formation package, or a public distributed MPC/CBF implementation. The baseline must generate candidate controls under the same world and seed.

Status

**Fail.** The current `formation_agent.py` is a repository-local nominal controller. It is not a public host baseline and does not implement MPC, CBF-QP, ADMM, or a published swarm workflow.

### G3. Three-arm integration

Required arms

1. Public host controller only.
2. Same host plus residual/feasibility acceptance.
3. Same host plus H branch validator.

All arms must share initial states, controller parameters, observations, solver tolerance and compute budget. H may reject, reduce step, warm-start, or invoke the host fallback. H may not silently replace the host controller.

Status

**Fail.** The current mode worlds are not connected to a public host and the residual-only arm is not a host-level implicit solver comparison.

### G4. Scenario matrix and repeated seeds

Required scenarios

- nominal open space
- large implicit correction and root ambiguity
- 80/90/99 percent sensing-radius boundary
- 5/10/20 percent packet loss
- 1/5 cm sensor noise
- obstacle corridor
- temporary edge failure and recovery
- goal change and replan

Required repetitions

At least 30 paired seeds per scenario. Report means, worst cases and confidence intervals.

Required metrics

- mission success
- wrong-branch acceptance
- disconnected duration
- solver retries/restarts/fallbacks
- maximum certified step
- formation RMS error
- obstacle clearance
- cumulative (D)-drift
- CPU/GPU latency
- communication bytes
- energy proxy

Status

**Fail.** The local oracle reports 30 seeds across two packet-loss levels and three ambiguity margins with confidence intervals. It does not yet cover the required sensing-radius, noise, obstacle-corridor, edge-failure and goal-change families, and it lacks the complete host KPI schema.

### G5. Cost and product claim

Required evidence

The report must show a resource improvement at equal safety and mission success. A valid economic condition is

\[
C_H < (p_{\mathrm{wrong}}-p_H)C_{\mathrm{recovery}}.
\]

The experiment must measure (C_H), wrong-branch probability and recovery cost on the same platform. A deterministic constructed witness can establish branch logic but cannot establish dollars, wall-clock savings or battery savings.

Status

**Fail.** Current reports give a cost model but no public-host or hardware measurements.

## What would qualify as a top-level demonstration

The minimum acceptable subject is a 50-agent Webots or ROS2/Gazebo warehouse/search task with one public host controller. The host must generate nominal formation commands. A finite-sensing communication graph, obstacles, packet loss and one temporary edge failure must be active. The H plugin must be the only difference between arms 2 and 3.

The final figure should show one synchronized mission timeline for the three arms. It must include the moment of root ambiguity, the candidate selected by each arm, graph connectivity, drift budget, recovery/fallback and energy proxy. A second figure should aggregate 30 paired seeds per scenario.

Until G1--G5 pass, the correct claim is “mathematical mechanism and deterministic integration prototype.” The stronger claim “engineering advantage over mature swarm workflows” remains unproven.

## Red-team update on the pre-repair large-swarm harness

A pre-repair untracked version of `research/code/formation_application/swarm_mission_ab.py` was inspected and rejected. Its `pos` initial grid and `targets` grid were identical for both `n=64` and `n=100`, so the nominal command was identically zero before obstacle/separation perturbations.

That version also ran only ten seeds per parameter tuple and used slow nested graph loops. Those defects were fixed in commit `e6989c2228`, which adds the moving 64/100-agent oracle. The repaired output remains explicitly local and does not count as a public-host or Webots result.

### Repaired oracle result

The committed oracle uses 180 fixed-seed rows per arm and agent count. At both 64 and 100 agents, A/B have wrong-root rate 0.333 and mission success 0.667, while C has wrong-root rate 0 and mission success 1.0. Recovery energy drops from 6.0 to 0.0 in the aggregate. This is evidence for the branch-filter mechanism under the constructed task model. It does not establish performance of CrazyChoir, Crazyswarm2, a proprietary workflow or physical hardware.

The public-host note selects CrazyChoir as the primary candidate because it provides a ROS 2/Webots path and a published 30-Crazyflie Webots precedent. That selection is a preparation step. It does not count as G2 until the repository pins a commit, launches the host, records its nominal commands and runs the same seed through host, residual-only and host-plus-H arms.

### Public-host selection correction

The CrazyChoir repository's documented Webots launch starts four Crazyflies and requires ROS 2 Foxy. Its workshop paper gives a 30-agent precedent, but that precedent is not a runnable 50/100-agent upstream baseline. Crazyswarm2 is a stronger public host when Webots is not a hard requirement: it is MIT-licensed, has a maintained ROS 2 simulation backend using the Crazyflie firmware in software-in-the-loop, and reads robot count and initial poses from `crazyflies.yaml`. Either choice must be pinned to a commit and executed before G2 can change status.

# Subject evaluation for the one-hour engineering demonstration

This is a strict gate review of the current formation application. The claim under review is that the H-profile can improve an existing swarm-control workflow by rejecting an incorrect implicit root before it causes disconnection, replanning and extra energy.

## Current verdict

**Research mechanism passes. Commercial demonstration fails.** The current repository has a correct mathematical branch witness, a deterministic task-level cost simulation, and a moving four-agent Webots world. It does not yet contain a 50--100-agent experiment or a real open-source host controller.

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

**Fail.** The current Webots product world has four differential-drive agents. No large swarm world or scaling benchmark is implemented.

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

**Fail.** The current deterministic sweep is a mechanism test. It does not provide the repeated host-controller scenario matrix.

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

## Red-team update on the untracked large-swarm harness

A new file `research/code/formation_application/swarm_mission_ab.py` was inspected but is not accepted as G1 evidence. Its `pos` initial grid and `targets` grid are identical for both `n=64` and `n=100`, so the nominal command is identically zero before obstacle/separation perturbations. It therefore does not execute a transit, coverage or search mission. The check was run directly and returned zero displacement for every agent in both sizes.

The harness currently runs only ten seeds per parameter tuple, uses a repository-local nominal controller, and computes graph components with nested Python pair loops on every step. The attempted 480-trial sweep did not finish within 120 seconds on the review host. These are implementation defects, not evidence against the H mechanism, but the output must not be reported as a large-swarm engineering result until they are fixed.

The public-host note selects CrazyChoir as the primary candidate because it provides a ROS 2/Webots path and a published 30-Crazyflie Webots precedent. That selection is a preparation step. It does not count as G2 until the repository pins a commit, launches the host, records its nominal commands and runs the same seed through host, residual-only and host-plus-H arms.

### Public-host selection correction

The CrazyChoir repository's documented Webots launch starts four Crazyflies and requires ROS 2 Foxy. Its workshop paper gives a 30-agent precedent, but that precedent is not a runnable 50/100-agent upstream baseline. Crazyswarm2 is a stronger public host when Webots is not a hard requirement: it is MIT-licensed, has a maintained ROS 2 simulation backend using the Crazyflie firmware in software-in-the-loop, and reads robot count and initial poses from `crazyflies.yaml`. Either choice must be pinned to a commit and executed before G2 can change status.

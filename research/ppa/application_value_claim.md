# Application value claim for the H branch certificate

## The application problem

The application is **candidate-root certification inside an existing swarm-control workflow**. It is not a task-scheduling algorithm and it is not a replacement for the formation controller.

A host stack already performs three jobs:

1. The mission layer assigns inspection sectors and route waypoints.
2. The formation or trajectory controller computes a candidate command.
3. A local solver or implicit correction chooses one candidate root before the command reaches the vehicles.

The failure addressed by H occurs at the third boundary. Two candidate roots can have the same local proximal residual while only one preserves the global work tube, sensing graph and bounded drift. A residual-only acceptance rule can therefore publish a locally plausible command that splits the swarm or triggers an expensive recovery path.

H is a **branch certificate** inserted after the host produces candidates and before the accepted command is published. It checks the work-ball condition, graph connectivity, directional residual and cumulative distance-profile surplus. If the candidate fails, H returns a reduced step, a previously certified root or the host's existing fallback.

## Concrete mission story

A large inspection swarm enters a hazardous industrial zone after an incident. The host assigns moving inspection sectors, maintains a formation through a narrow corridor, avoids no-entry structures and returns the swarm as one connected component. A communication boundary, sensor disturbance or large correction step creates a pair of locally acceptable candidate roots.

The detached root sends two parts of the swarm toward different feasible branches. The immediate task-level effects are:

- loss of the connected sensing graph,
- incomplete sector coverage,
- replanning or restart,
- extra control effort and communication traffic,
- a delayed return to the mission route.

The H arm rejects the detached root before publication. The host still owns route planning, formation control and recovery logic.

## What is being compared

| Arm | Mission and host control | Candidate acceptance |
|---|---|---|
| A, host | Original host workflow | Original host rule |
| B, residual-only | Exactly the same host and candidates | Local residual or feasibility test only |
| C, host plus H | Exactly the same host and candidates | H work-ball, graph, direction and cumulative-surplus certificate |

The comparison is paired. Every arm receives the same initial poses, route, obstacle map, sensing radius, packet-loss schedule, sensor noise, solver tolerance, maximum compute budget and random seed.

Residual-only is a diagnostic baseline. It isolates the information that H adds. It is not a claim that every existing company or open-source controller uses residual-only acceptance.

## The specific engineering advantage

H is valuable in the regime where all of the following hold:

- the host exposes more than one locally plausible candidate,
- the local residual does not distinguish the candidates,
- at least one candidate violates global graph/work-tube geometry,
- recovery from that branch costs more than the certificate computation.

The measurable benefit is therefore

\[
\Delta C = C_{\mathrm{recovery}}(p_{\mathrm{wrong}}-p_H)-C_H.
\]

An application claim is supported only when \(\Delta C>0\) at equal mission success and equal safety constraints. The comparison must report the validator overhead separately.

In the no-ambiguity regime H should accept the same host command. Its expected effect is a small certification cost. The theory does not claim a universal speedup or an improvement when the host never generates a globally invalid branch.

## What this demonstrates about the theory

The theory contributes a usable certificate for a failure that local descent information cannot see. The application does not depend on a faster optimizer. It depends on selecting the correct member of a set of locally acceptable corrections.

The relevant chain is

\[
\text{same host candidate residual}
\;\longrightarrow\;
\text{different global branch geometry}
\;\longrightarrow\;
\text{different swarm recovery cost}.
\]

The H profile is the missing bridge between the local solver's acceptance test and the mission-level consequence.

## Required measurements

Each arm, scenario and seed must produce one structured record with at least:

- mission completion and deadline,
- wrong-branch acceptance,
- connected components and disconnected duration,
- replans, retries, restarts and fallbacks,
- formation RMS error,
- minimum sensing-graph margin,
- minimum obstacle clearance,
- cumulative distance-profile surplus \(D\),
- accepted or rejected step and fallback reason,
- control-energy proxy,
- host compute time,
- communication bytes,
- H validator overhead.

The report must include paired means, worst cases and confidence intervals. A clean unique-root control is required to measure false rejection and host degradation.

## Falsification criteria

The application claim is rejected if any of the following occurs:

- H changes the host's mission or planner instead of certifying its candidates.
- H rejects valid unique-root commands often enough to reduce mission success.
- H lowers wrong-branch acceptance but increases total recovery cost after including validator overhead.
- The host never produces candidate ambiguity in the measured workflow.
- The result relies on a hand-written branch event without logging candidate roots from the host.

## Paper-level claim

> We add a branch-certification layer to an existing swarm host. Under the measured regime where locally acceptable implicit corrections include a globally disconnected branch, the certificate prevents branch-induced recovery while preserving the host command on unique-root steps. The benefit is conditional on branch ambiguity and is evaluated at equal mission safety with validator overhead reported separately.

# Real-world application selection for the H branch certificate

## Decision

The primary application should be **multi-robot autonomous mapping and inspection in GPS-denied underground or confined industrial environments**.

This includes underground mines, tunnels, storage tanks, industrial cavities and hazardous plant areas. The system uses a host autonomy stack to plan exploration, map the space, avoid obstacles and return home. H is added after the host proposes a local correction and before that correction is committed.

## Why this is the right match

The environment creates the exact conditions in which H has a role.

- The map and communication graph change as robots enter new voids or turn behind rock, steel and concrete.
- State packets can be delayed, stale or unavailable.
- Several local motions can satisfy the same short-horizon residual.
- A globally bad branch can cut the relay path or the return path while still looking locally feasible.
- A failed branch costs battery, re-exploration time, lost map continuity, operator attention and possibly the robot itself.

The task is already real. JPL's NeBula autonomy is designed for multi-robot operations in unknown extreme environments and explicitly lists mesh communication, resilient navigation and multi-robot SLAM. JPL's CoSTAR team used the system in subterranean exploration. Exyn sells autonomy for GPS-denied, hazardous and unilluminated mapping, including communications-denied BVLOS operation and battery-aware return-to-home. Flyability's Elios 3 supports GPS-denied indoor inspection, SLAM mapping and autonomous return-to-home with an operator in control.

## What the successful commercial systems already do

Commercial and research systems already succeed through conservative engineering.

- They keep the task planner and vehicle controller separate.
- They use SLAM, obstacle avoidance, return-to-home and health monitoring.
- They degrade gracefully when communication is missing.
- They use operator supervision and fallback rules.
- They prioritize mission completion and safe return over aggressive local progress.

H does not replace these mechanisms. It certifies a host candidate when local residual information cannot tell whether the candidate stays on the connected exploration branch.

## The measurable H contribution

The experiment should compare three arms on the same host and same sensor stream.

| Arm | Workflow |
|---|---|
| A | public host autonomy stack and its existing fallback |
| B | the same host plus the host's local residual or feasibility test |
| C | the same host plus H's work-ball, graph and drift certificate |

The primary event is a degraded-communication replan. A stale neighbor-state packet makes two host corrections locally admissible. A keeps the host-selected correction. B accepts the lowest local residual. C checks whether the candidate preserves the relay graph, the exploration tube and the cumulative drift budget.

The application claim is supported only when C preserves mission success and safety while reducing one of the following:

- disconnected exploration episodes,
- failed return-to-home or forced manual recovery,
- repeated mapping of the same area,
- battery consumed by recovery,
- operator interventions,
- mission deadline misses.

The clean unique-root control must show that C accepts the host command and adds only measured certification overhead.

## Why warehouse fleets are secondary

Ocado and Amazon demonstrate that large commercial fleets can be reliable. Ocado reports thousands of bots on a 3D storage grid and a software air-traffic system that replans continuously. Amazon reports a very large deployed mobile-robot fleet and fleet-level orchestration. Those systems are valuable secondary references, but their grid topology, redundancy and proprietary orchestration hide the candidate-root interface needed for a first H experiment.

A warehouse study is appropriate later as a robustness layer around an open AMR host. It should not be the primary claim until a public host exposes the candidate corrections and the graph state needed by H.

## Recommended first paper experiment

Use a public underground or confined-space host with a reproducible simulator and a small heterogeneous team. The mission is autonomous mapping with a return-to-home requirement.

1. Start with one robot and a single return corridor.
2. Add a relay robot or a second explorer.
3. Inject delayed neighbor-state packets and temporary communication loss.
4. Log every host candidate, local residual, graph state and H decision.
5. Compare A, B and C on paired seeds.
6. Scale only after the candidate-root event is observed in the real host.

This is a real application of the theorem because the mission fails through the exact chain the theory controls.

```text
stale local state
  -> multiple locally admissible corrections
  -> one correction leaves the connected exploration branch
  -> relay or return path is lost
  -> recovery, re-exploration or mission abort

H intercepts the branch before execution.
```

## Scope

The correct claim is resilience to branch ambiguity under degraded communication and stale state. The correct comparison is against the public host's own successful workflow with the same sensors and fallback. A universal claim that H improves every commercial fleet is unsupported.

## Public reference systems

- JPL NeBula autonomy: https://robotics.jpl.nasa.gov/what-we-do/research-tasks/nebula-autonomy/
- Exyn Nexys: https://www.exyn.com/en/products/exyn-nexys
- Exyn robotic autonomy: https://www.exyn.com/robotic-autonomy
- Flyability Elios 3 autonomy: https://www.flyability.com/software/drone-autonomy
- Ocado technology: https://www.ocadogroup.com/about-us/our-technology
- Amazon Robotics: https://www.aboutamazon.com/news/operations/amazon-robotics-culture

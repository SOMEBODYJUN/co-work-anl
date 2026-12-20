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

## 2026 evidence and ranked alternatives

The ranking below is based on four criteria. The application must have a real operating workflow, a plausible candidate-branch event, a failure cost that can be measured without inventing dollar values, and a public route to reproducible experiments.

### 1. Underground mine and post-incident search

This is the primary application. It has the strongest alignment with the H certificate and the best public test material.

DARPA's Subterranean Challenge required systems to map, navigate and search unknown tunnel, urban-underground and cave environments. The program explicitly identified unstable structures, degraded conditions, severe communication constraints and large operating areas as the mission difficulty. CERBERUS and CSIRO Data61 used heterogeneous ground and aerial robots, wireless breadcrumb relays and autonomous task allocation. CSIRO's account describes robots leaving communication range, returning to report, and serving as relay nodes for another robot.

The operational need is current rather than hypothetical. NIOSH's FY2023 report states that mine emergencies often damage or overload communication infrastructure and calls for deployable wireless mesh support for video, 3-D mapping and environmental monitoring. A 2025 PBE/Rajant mine-collapse case reports a deployed robot relay chain reaching roughly 1.7 km underground, with eight in-mine hops and real-time video and LiDAR backhaul. These sources establish an existing workflow. They do not establish an H benefit by themselves.

The H experiment should therefore be a host-level branch test. The host keeps SLAM, task allocation, obstacle avoidance and return-home logic. H is inserted after candidate corrections are generated. The event of interest is a delayed state or temporary relay failure that leaves two corrections locally admissible, while one correction breaks the communication/return graph or spends too much pose-drift budget. The endpoints are disconnected duration, return-to-home failures, repeated exploration, relay deployments, battery consumed in recovery, operator interventions, map coverage and deadline completion.

Public infrastructure is unusually strong. The OSRF SubT Virtual Testbed contains the Gazebo simulation, ROS interfaces and plugins. The SubT challenge repositories contain virtual-world point clouds, obstacle and artifact ground truth, and course topology. Team CERBERUS also released sensor and trajectory data from the four-robot final run. This permits a real host replay before any hardware or Webots work.

References

- DARPA Subterranean Challenge, https://www.darpa.mil/research/challenges/subterranean
- DARPA final-event results and mission constraints, https://www.darpa.mil/news/2021/subterranean-challenge-winners
- CSIRO Data61 robots and communication relays, https://www.csiro.au/en/news/All/Articles/2021/December/Robots-to-the-rescue-in-hazardous-environments
- NIOSH FY2023 mine-rescue robotics report, https://www.cdc.gov/niosh/docs/2026-100/pdfs/2026-100.pdf
- OSRF SubT Virtual Testbed, https://github.com/osrf/subt
- SubT virtual ground truth, https://github.com/subtchallenge/virtual_ground_truth
- CERBERUS open dataset, https://github.com/leggedrobotics/cerberus_darpa_subt_datasets

### 2. Mixed-fleet industrial inspection

This is the strongest industrial extension, especially for hazardous and normally unmanned facilities. Equinor deployed an ANYmal at the Northern Lights CCS facility through its open-source Flotilla fleet manager. Shell Rheinland reports a single operational layer coordinating a tracked robot, a legged robot and a drone. A Vigier cement-plant case reports 33,000 inspections at 450 points over 16 months, while Cosmo Oil began a 2026 refinery field validation of autonomous navigation and sensor data collection.

These systems succeed through mapped inspection points, mission scheduling, health monitoring, sensor fusion and human review. H should not replace the fleet manager. Its contribution is to certify a candidate detour or mission correction when a temporary closure, gas alarm or communication gap leaves several locally feasible routes. The candidate must retain the required inspection subgraph and stay inside the safe work tube. The measurable outcomes are missed points, repeated route length, hazardous-zone entries, manual callbacks, mission lateness and battery use.

The limitation is reproducibility. Facility maps and fleet logs are usually private. This scenario should be a second application or a partner-data study, with an Open-RMF/Gazebo plant model used only as a transparent proxy. The Vigier cost numbers are a vendor case report and must be labeled as self-reported.

References

- Equinor Northern Lights and Flotilla deployment, https://www.anybotics.com/news/equinor-deploys-anymal-at-northern-lights-ccs-facility/
- Shell Rheinland mixed fleet, https://www.korial.com/customer-stories/shell-rheinland
- Vigier cement autonomous inspection case, https://www.anybotics.com/news/vigier-ciment-autonomous-inspection-case-study/
- Cosmo Oil 2026 refinery field validation, https://www.cosmo-energy.co.jp/en/information/press/2026/260709-01.html

### 3. Warehouse AMR fleets

This is the best open software benchmark and a necessary negative control. Amazon reports more than 750,000 industrial robots in its 2025 account and more than one million robots across its network in the 2026 update. VDA 5050 specifies the industrial master-control interface, including order assignment, route calculation, deadlock resolution, energy management and communication-error handling. Open-RMF supports heterogeneous fleets, route requests, pauses and path negotiation. Its 2026 next-generation prototype documents two concrete issues: conflicting destination requests and temporary obstacles that remain local to one robot unless observations are promoted to a global map.

H can be evaluated at the path-commit boundary under dynamic aisle blockage. The comparison must be against the public host's actual negotiation and reservation logic, not against an invented residual-only version of Amazon. If the host already carries the same branch and occupancy invariant, H should show no additional benefit. This is important evidence of scope, not a failure of the theory.

Open-RMF/Gazebo can provide 50--100 robot paired tests with dynamic obstacles and delayed observations. Report throughput, order latency, deadlock and replan counts, waiting time, battery proxy and validator overhead. The primary mining study should precede this benchmark.

References

- Amazon Robotics deployment, https://www.aboutamazon.com/news/operations/amazon-robotics-culture
- Amazon robotics fleet update, https://www.aboutamazon.com/news/operations/amazon-robotics-robots-fulfillment-center
- VDA 5050, https://www.vda.de/en/topics/automotive-industry/vda-5050
- Open-RMF fleet interfaces, https://github.com/open-rmf/rmf_docs/blob/main/docs/source/interfacing/index.rst
- Open-RMF next-generation traffic and global-map prototype, https://discourse.openrobotics.org/t/next-gen-open-rmf-traffic-management/57646

### 4. Port AGVs and autonomous harbour inspection

Port automation has high economic stakes but a weaker immediate H fit. HHLA's Altenwerder terminal uses AGVs, automated cranes and transponder-based localization. Rotterdam is building a port digital twin and has a 2030 autonomous-navigation ambition. In 2026 Rotterdam demonstrated an autonomous inland vessel operating between terminals in busy traffic, with a human still able to intervene. DP World Antwerp tested an electric AGV in a live mixed-traffic terminal.

H could guard route branches during temporary lane closures, mixed traffic and stale digital-twin state. The direct metrics are crane and vessel waiting, AGV empty travel, manual takeover, throughput and energy. However, current port systems are highly engineered and much autonomy is still pilot-stage. The public evidence is therefore better for a future extension than for the first H paper.

References

- HHLA port automation, https://hhla.de/en/the-power-of-networks/automation
- Port of Rotterdam smart infrastructure and digital twin, https://www.portofrotterdam.com/en/port-future/smart-infrastructure
- Rotterdam 2026 autonomous vessel demonstration, https://www.portofrotterdam.com/en/news-and-press-releases/rotterdam-reaches-milestone-autonomous-shipping-inland-vessel-sails
- DP World Antwerp AGV demonstration, https://pioneers-ports.eu/portfolio-item/from-concept-to-reality-pioneers-in-action/

### 5. Satellite formation flying

Satellite swarms are mathematically attractive but should be a later study. NASA's Starling mission demonstrated four-CubeSat swarm maneuver planning, inter-satellite networking, relative navigation and autonomous coordination. NASA's formation-flying work also describes the nine-spacecraft HelioSwarm geometry. NASA's small-spacecraft guidance review documents the need for autonomous operations under limited ground communications and notes real actuator, valve and propulsion anomalies.

H can certify a relative-orbit correction that preserves the formation communication graph and a safe non-isolated formation tube, while bounding anchor drift. The failure costs are fuel, ground intervention, lost science coverage and collision risk. Basilisk is an open, Python-scriptable astrodynamics framework with Monte Carlo and hardware-in-the-loop modes, so a later A/B/C experiment is feasible. Flight-software deployment would require a separate safety and verification program, so this is not the first application claim.

References

- NASA formation flying and HelioSwarm, https://www.nasa.gov/ames-engineering/spaceflight-division/flight-dynamics/formation-flying/
- NASA Starling mission, https://www.nasa.gov/smallspacecraft/what-is-starling/
- NASA SmallSat GNC state of the art, https://www.nasa.gov/smallsat-institute/sst-soa/guidance-navigation-and-control/
- AVSLab Basilisk, https://github.com/AVSLab/basilisk

## Final choice

Use underground multi-robot mapping/search as the paper's main application. Use the SubT simulator and open data, not Webots, for the first host-level experiment. Add warehouse AMR as a negative-control benchmark and industrial inspection as a transfer case. Keep ports and satellite formation as external-validity or future-work sections unless an actual host with candidate-root logs is available.

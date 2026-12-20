# Candidate NeurIPS application: gauge-aware branch certification for pose-graph SLAM

## Decision

The strongest SLAM application for H is a **branch-certification layer for pose-graph or bundle-adjustment backends under ambiguous loop closures**. The first implementation should use an open graph-optimization host such as GTSAM or g2o, with ORB-SLAM3 used as an end-to-end front-end and replay source after the host-level test is stable.

The paper should be framed as **gauge-aware certification of globally consistent loop-closure updates**, rather than as a new SLAM front end or a replacement for nonlinear least squares. The host still detects features, proposes place matches, estimates relative transforms and optimizes the graph. H runs at the commit boundary for a proposed loop-closure update or batch correction.

## Why SLAM matches the theory

A pose graph contains two different geometric phenomena that are easy to conflate.

1. **Gauge freedom.** With only relative measurements, applying one common rigid transform to every pose and landmark leaves all relative residuals unchanged. A 2-D graph has a global SE(2) orbit and a 3-D graph has a global SE(3) orbit. Public implementations explicitly fix one pose or otherwise anchor the frame to remove this null direction. This is a non-isolated solution set and is the natural quotient-space setting for H.
2. **Wrong branches.** A perceptually plausible but false loop closure can create a second locally attractive graph configuration. Its local factor residual can be small after nonlinear optimization even though it bends the trajectory, breaks inter-robot consistency, or places the map on the wrong global branch. This branch is not a gauge copy of the accepted map. It changes gauge-invariant distances, loop-cycle consistency and map topology.

H is useful precisely at the boundary between these effects. It should ignore motion along the gauge orbit, while certifying that the proposed update remains in the connected work tube of the trusted map and that its projection drift is within budget.

The relevant object is therefore

\[
S = \{\text{accepted graph solutions}\}/\mathrm{SE}(d),
\]

with distances and drift measured after gauge alignment. A candidate update \(x^+\) is accepted only when the host residual, work-ball condition, graph connectivity and H distance-profile surplus all pass. The certificate can return a reduced step, the last certified map, or the host's existing rejection path.

## Real failure event

The event is a **false or ambiguous loop closure**, not an arbitrary numerical failure.

- Two places have repeated visual or geometric structure.
- The front end proposes a relative transform that survives its local geometric checks.
- The host optimizer finds a low-residual solution after adding the edge.
- The solution is locally smooth near the new edge but globally deforms a long trajectory or creates an inconsistent inter-robot map.
- A later relocalization, map merge, planning query or multi-robot handoff fails because the accepted map has moved to the wrong branch.

False-positive loop closures are a documented problem in collaborative SLAM. An open study describes them as capable of seriously interfering with and corrupting back-end pose-graph optimization and evaluates consistency-based rejection on public and synthetic data. This gives the experiment a real failure mode and a relevant baseline family. It does not justify claiming that every production SLAM system fails this way. The paper must measure the event on the chosen host and report its frequency.

## Open host and data route

### Primary host

Use GTSAM or g2o for the controlled backend experiment.

- [GTSAM factor-graph tutorial](https://gtsam.org/tutorials/intro.html) exposes nonlinear factors, values, Levenberg--Marquardt and incremental inference concepts. A first pose is commonly fixed to establish a global frame.
- [g2o](https://github.com/RainerKuemmerle/g2o) is an open graph-optimization framework with SLAM and bundle-adjustment examples. Its graph input makes edge injection and candidate logging straightforward.
- [ORB-SLAM3](https://github.com/UZ-SLAMLab/ORB_SLAM3) is the end-to-end front-end option. It provides visual, visual-inertial and multi-map SLAM examples on EuRoC and TUM-VI. Its loop-closing and map-reuse machinery can supply realistic candidate edges, while the first paper experiment should keep the H insertion point explicit in a replayable backend.

### Public data

Use two complementary sources.

1. **EuRoC MAV or TUM-VI** for visual or visual-inertial trajectories with ground truth. EuRoC is convenient for a first reproducible run because ORB-SLAM3 publishes example commands and the sequence includes pose ground truth.
2. **DARPA SubT public assets** for the application extension where multi-robot map fusion and degraded communication matter. The [OSRF SubT virtual testbed](https://github.com/osrf/subt) includes Gazebo worlds, ROS interfaces and plugins. The [SubT virtual ground-truth repository](https://github.com/subtchallenge/virtual_ground_truth) provides point clouds and artifact locations. The [systems finals ground truth repository](https://github.com/subtchallenge/systems_finals_ground_truth) provides surveyed artifact and course data. These assets support multi-robot replay without depending on Webots.

[KITTI odometry](https://www.cvlibs.net/datasets/kitti/eval_odometry.php) is a useful third check because it provides stereo sequences and ground-truth trajectories, but it is less directly aligned with ambiguous loop-closure injection than EuRoC and SubT.

## Exact insertion point

For each proposed loop-closure edge or graph correction, log the same host state for all arms.

1. The front end proposes a candidate relative pose and inlier set.
2. The host applies its existing geometric and robust-loss checks.
3. The host computes a provisional optimized graph state \(x^+\).
4. H evaluates the provisional state against the last certified state \(x\), after gauge alignment.
5. If H passes, the edge is committed. If H fails, the experiment invokes a predeclared fallback such as edge rejection, a reduced update, or the host's own recovery path.

H must not alter feature extraction, candidate generation, mission planning or the host optimizer's objective in the main comparison. This isolation makes the application contribution auditable.

## A/B/C experiment

| Arm | Backend and candidate stream | Commit rule |
| --- | --- | --- |
| A | Original GTSAM/g2o or ORB-SLAM3 replay | Host's default loop-closure rule |
| B | Same host and same candidates | Host residual plus its robust kernel, RANSAC or consistency filter |
| C | Same host and same candidates | B plus gauge-aware H certificate |

The candidate stream and random seed are paired. A clean unique-closure control is required. The stress set adds controlled perceptual aliasing, delayed inter-robot map packets, and wrong relative transforms whose edge-level residual is within the host's acceptance range.

The stress set should contain three categories.

- **Benign gauge motion.** Apply a common rigid transform to all poses and landmarks. C must accept it after gauge alignment.
- **Valid loop closure.** Use a ground-truth revisitation or a synthetic edge consistent with the map. C must accept it with low false rejection.
- **Wrong branch.** Inject a geometrically plausible false edge or replay a descriptor match from a repeated structure. The edge must have a locally admissible residual, while the optimized graph violates a gauge-invariant cycle, connected map tube or trusted projection-drift budget. C should reject or reduce it before permanent map deformation.

A fourth category should use host-rejected candidates. H should not be credited for rejecting an edge the host already rejects.

## H quantities for SLAM

The implementation must define each quantity in the quotient geometry, rather than using raw coordinates that change under gauge anchoring.

- **Work-ball.** Gauge-align the provisional map to the last certified map, then bound the largest pose/landmark displacement over a selected active subgraph.
- **Graph guard.** Require the accepted factor graph to stay in the same connected map component and preserve the required inter-robot or return-to-origin communication subgraph when the SubT extension is used.
- **Directional residual.** Evaluate the H profile along the proposed correction and use the host's trusted map projection as the anchor.
- **Distance-profile surplus \(D\).** Accumulate the projection or branch drift budget. Gauge motion is removed before computing this quantity.
- **Gauge-invariant diagnostics.** Report cycle residuals, aligned ATE/RPE, relative-pose errors, map deformation and loop-edge consistency. Raw absolute pose error is not a valid primary metric without alignment.

The theory-to-application map is

\[
\text{non-isolated gauge orbit}
\rightarrow
\text{quotient projection and tangent drift}
\rightarrow
\text{candidate branch certificate}
\rightarrow
\text{safe loop-closure commit}.
\]

## Metrics that can establish value

The paper should report paired means, worst cases and confidence intervals over sequences and seeds.

### Primary safety and correctness metrics

- false loop-closure acceptance rate,
- gauge-aligned absolute trajectory error and relative pose error,
- maximum map deformation after a wrong edge,
- cycle-consistency violation,
- successful relocalization or map merge after the event,
- fraction of runs that remain on the trusted branch.

### Operational metrics

- loop-closure precision and recall,
- number of rejected valid closures,
- number of host re-optimizations and recoveries,
- time to restore the trusted map after a rejected edge,
- optimizer wall-clock time and H overhead,
- memory and edge-log size.

The claim is an application-level win only when the reduction in wrong-branch damage exceeds H's compute and any false rejection cost. A result that only lowers residual is insufficient.

## What would make this a NeurIPS paper

The publishable contribution is a three-part result.

1. **A geometric interface.** H is defined on the quotient of a pose-graph solution set by the global gauge group. The certificate explicitly separates harmless gauge drift from harmful branch drift.
2. **A controlled counterexample family.** The same host, same candidate edge and same local residual produce a valid branch and a wrong branch. The difference is visible only through global graph geometry and cumulative projection drift.
3. **A reproducible systems consequence.** On EuRoC/TUM-VI and a SubT replay, H preserves benign and valid closures while reducing wrong-branch acceptance, map deformation and recovery cost. The code, edge-injection protocol and logs are released.

This is stronger than a toy residual comparison because it connects a non-isolated solution geometry to a failure mode that matters in real SLAM pipelines. It also leaves existing host systems intact, making the result testable as a drop-in certification layer.

## Claim boundaries and falsification

The following statements must not appear without direct measurements.

- H does not replace ORB-SLAM3, GTSAM, g2o, robust kernels, RANSAC or place recognition.
- H does not guarantee rejection of every false loop closure. It certifies only the assumptions encoded by the work tube, graph guard and distance-profile budget.
- The global gauge orbit must be factored out. A failure to align poses would count harmless coordinate motion as branch drift.
- A synthetic false edge alone is not enough. At least one public-data replay must feed the same candidate-generation and optimization path, with the injection clearly labeled.
- If the host never emits an ambiguous locally admissible edge, H has no demonstrated application benefit on that host. The result should then be reported as a negative control rather than forced into a positive claim.

Reject the application route if any of the following is observed.

- C changes the candidate stream or mission policy, so the comparison is no longer a certification study.
- C rejects valid closures often enough to worsen aligned accuracy or recovery cost.
- The wrong branch is detectable by a host test already included in B, leaving no incremental H contribution.
- H's overhead exceeds the measured cost of branch-induced recovery in the target workload.
- The metric improvement disappears when gauge alignment, all seeds and the clean unique-root control are reported.

## Recommended paper title and experiment order

Working title: **Gauge-Aware Branch Certification for Robust Pose-Graph SLAM under Ambiguous Loop Closures**.

Run the work in this order.

1. Implement a small 2-D g2o or GTSAM graph with an explicit SE(2) gauge orbit and a repeated-structure false edge. Verify the H certificate analytically and numerically.
2. Replay EuRoC or TUM-VI through ORB-SLAM3 or a public front end, export candidate loop edges and optimize them in the controlled backend.
3. Add SubT multi-robot map fusion and delayed-packet replay as the mission-level extension.
4. Compare A/B/C with paired seeds, report negative controls and release all candidate and certificate logs.

The first milestone is therefore a host-level graph experiment, not a Webots visualization. A later simulator or hardware demonstration is useful only after the branch event and H's incremental benefit are measured in the backend.

## Public references

- GTSAM, https://gtsam.org/tutorials/intro.html
- g2o, https://github.com/RainerKuemmerle/g2o
- ORB-SLAM3, https://github.com/UZ-SLAMLab/ORB_SLAM3
- False loop-closure rejection study, https://www.mdpi.com/2079-9292/10/21/2638
- KITTI odometry benchmark, https://www.cvlibs.net/datasets/kitti/eval_odometry.php
- DARPA SubT virtual testbed, https://github.com/osrf/subt
- SubT virtual ground truth, https://github.com/subtchallenge/virtual_ground_truth
- SubT systems-final ground truth, https://github.com/subtchallenge/systems_finals_ground_truth

## Comparison with the other leading applications

SLAM is not the strongest first application on every criterion.

| Candidate | Host-level failure already documented | Open reproducible host | H-specific risk | Recommended role |
| --- | --- | --- | --- | --- |
| AC power flow | Same balance equations admit high-voltage and low-voltage alternative roots. Ordinary residual checks do not identify the safe continuation branch. | MATPOWER, pandapower and VeraGrid, with IEEE cases and continuation references | The safe component must be defined before H can reject an alternative root. Simple voltage limits may solve easy cases. | Strongest first application for a crisp branch certificate and operational interpretation |
| Pose-graph SLAM | False loop closures can corrupt a back-end graph despite a locally plausible edge and low local residual. | GTSAM, g2o, ORB-SLAM3, EuRoC, TUM-VI, KITTI and SubT assets | Candidate loop-edge streams and the incremental H insertion point require an explicit replay or injection protocol. Robust consistency methods are strong baselines. | Strongest NeurIPS-facing second application, especially when gauge quotient and map recovery are measured |
| SubT underground exploration | Communication loss, stale maps and disconnected relay routes create mission-level failure costs. | OSRF SubT and SubT ground-truth repositories | Existing hosts expose task and communication decisions more readily than candidate-root data. The H event must be generated and logged without hand-written branches. | Mission-level extension after a host-level certificate is established |

Therefore the SLAM paper should not claim that H is the best solution for all nonlinear systems. Its defensible value is narrower and sharper: **a gauge-aware, auditable branch certificate for ambiguous loop-closure updates whose local residual is acceptable but whose global map branch is unsafe**. AC power flow remains the cleaner primary validation of branch identity. SLAM provides the richer NeurIPS application when the controlled backend experiment demonstrates an incremental gain over the host's own consistency checks.

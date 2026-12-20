# Red-team review of the application advantage

## Verdict

The dependency-local `swarm_mission_ab.py` result is a valid **mechanism oracle**. It is not yet evidence that a real swarm host gains an engineering advantage from H. The reported change from wrong-root rate `0.333` to `0`, mission success `0.667` to `1.0`, and recovery energy `6` to `0` is conditional on a branch event that the harness constructs directly.

The application claim must therefore be stated as follows:

> When an existing host produces more than one locally admissible implicit correction and at least one candidate violates the global work-tube or communication geometry, H can reject that candidate before the host pays its recovery cost. When the host produces a unique valid candidate, H should accept it and add only validator overhead.

A universal claim that every swarm controller, every mission, or every disturbance benefits is unsupported.

## Why the current oracle is deliberately favorable to H

1. `detached_candidate` directly adds a fixed `4.8` displacement to the two halves of the formation. It does not come from the host solver or a physical observation.
2. The root event occurs at one fixed step and only for `margin <= 0.20`.
3. A and B select the first tied root according to `seed % 2`, so the wrong-root frequency is partly prescribed by the harness.
4. B is not a separate public residual implementation. It follows the same root ordering as A and therefore has no chance to differ.
5. The H arm selects the connected candidate by construction when the event occurs. It does not compute a full candidate set or solve an implicit equation at runtime.
6. Recovery energy and mission failure are assigned by the harness after the detached root is accepted. The resulting cost reduction is a model consequence, not a measured battery or wall-clock saving.
7. The task controller is repository-local. It is not CrazyChoir, Crazyswarm2, MPC, CBF-QP, ADMM, or another published host implementation.
8. The normal mission and the stress event share the same simplified geometry. Sensor noise, controller latency, actuator limits, and packet semantics are not yet host measurements.

These choices are acceptable for a mechanism witness. They must not be presented as a commercial comparison or as a CrazyChoir result.

## Non-cherry-picked protocol

The next experiment must freeze the following before running any seed.

### Candidate generation

The public host generates the nominal command and all candidate corrections. The experiment records every candidate, its local residual, solver iterations, and compute time. The H layer receives the same candidate list as A and B. It may accept, reject, reduce the step, or call the host's existing fallback. It may not create a replacement candidate on its own.

The residual-only arm computes the same residual quantity used by the host and accepts the lowest admissible local residual. The H arm adds the global certificate. The host-only arm follows the upstream host behavior.

### Scenario sampling

Use a pre-registered matrix with the same seed in all three arms.

- open-space transit with unique roots
- large-step corridor transit with root ambiguity
- sensing radius at 80%, 90% and 99% of nominal
- packet loss at 5%, 10% and 20%
- sensor noise at 1 cm and 5 cm
- obstacle corridor
- temporary edge failure
- goal change and replan

Each scenario has at least 30 paired seeds. Root ambiguity is produced by the host or by an independently specified solver stress parameter. The experiment must not choose the root ordering from the seed parity after inspecting the outcome.

### Required controls

- **Unique-root control**. Only the valid candidate is supplied. H false-rejection rate must be zero.
- **Connected alternative control**. A second candidate is supplied but remains graph-valid. H must not reject it solely because it is a second root.
- **Invalid-root stress control**. A candidate is supplied with the same local residual and a globally invalid graph/work-tube state. This is the mechanism target.
- **Host robustness control**. If the host itself already rejects the invalid candidate, H must report no additional benefit and its overhead must remain visible.

### Metrics

Report paired per-seed values for mission success, wrong-branch acceptance, connected components, disconnect duration, replans, retries, fallbacks, formation RMS, minimum edge margin, obstacle clearance, cumulative `D` drift, accepted step, host compute time, H compute time, communication bytes, and energy proxy.

Report the paired difference and a 95% bootstrap interval. The engineering claim requires equal or better mission success and safety for C, with a reduction in wrong-root acceptance, recovery cost, or resource use. Validator overhead must be included in the resource total.

## What would count as application evidence

The application result is persuasive only if the public host produces real candidates, the H arm changes the branch decision at observed ambiguity events, and the unique-root controls show no regression. A constructed witness can explain why H should work. It cannot establish how often a real host encounters the mechanism or how much money, battery, or wall-clock time it saves.

The Webots four-agent world has already failed this test because it produced one candidate per step, `ambiguity=0`, no implemented B residual gate, and a physically unstable chassis. It must remain a smoke-test artifact until those definitions and the physical model are repaired.

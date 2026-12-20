# What the Webots run validates

The Webots scene is not only a visual demo. Each output corresponds to one mathematical claim.

## 1. Same implicit problem

All three gates receive the same input, the same step and the same two candidate roots. This prevents a controller change from being confused with a root-selection effect.

## 2. Root correctness

The proximal-equation residual is reported for each candidate. The residual-only gate is allowed to accept the first algebraically valid root. The graph guard and H-validator must reject a root outside the intended branch.

## 3. Physical branch

The sensing-component count and work-ball distance test whether the selected root remains in the connected formation branch.

## 4. Normal progress

The connected candidate carries the velocity state used by the mathematical witness. The report must preserve the velocity norm and the connected-branch contraction data from `branch_probe_results.json`.

## 5. Tangential drift

The controller prints `H0`, `Q`, `m`, `D`, and the pose-surplus identity

```text
||F(y)||^2 D = h^2 ||P_T p||^2
```

The absolute identity error must be below `1e-10`. This is the direct application meaning of the anchor-switching surplus.

## 6. Baseline comparison

The expected qualitative result is

```text
residual_only -> detached, branch_error=true
h_validator   -> connected, branch_error=false
```

The Webots run is successful only when it reproduces the deterministic Python A/B result and writes all theory quantities into `paired_ab_webots_results.json`.

## 7. Scope

This first Webots world uses a Supervisor to make root selection and the certificate visible. It validates the branch logic and the theory-to-application interface. A later ROS2/Gazebo or hardware run is required for wall-clock time, actuator dynamics, packet loss, sensor noise and energy measurements.

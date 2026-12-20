# Webots formation A/B demonstration

This is the first visual simulation target for the H-profile branch validator. It is deliberately small and deterministic. A Webots Supervisor displays the same implicit two-root witness under three acceptance gates.

The project compares

- `residual_only`, which accepts the first algebraically valid candidate
- `graph_guard`, which checks the sensing graph and work ball
- `h_validator`, which also checks the cumulative drift budget

The project is a certificate demonstration. The Supervisor directly places the four agents to make the root-selection mechanism visible. It is not a rigid-body flight-dynamics benchmark. The same validator is later wrapped around a real host controller in ROS 2/Gazebo or a hardware stack.

## Install Webots

Download the current stable Webots release from <https://github.com/cyberbotics/webots>. Webots is open source under Apache 2.0.

## Run

1. Open Webots.
2. Open `worlds/formation_ab.wbt`.
3. Press the Run button.
4. Read the controller console and inspect the three sequential A/B phases.
5. Find `paired_ab_webots_results.json` beside the world file or in the controller working directory.

The controller shows the selected root, component count, branch error, and H-validator checks for each gate.

## Reproduce the mathematical certificate first

From the repository root run

```bash
python research/code/formation_application/branch_probe.py
python research/code/formation_application/paired_ab_experiment.py
python research/code/dd_application_probe/finite_range_alignment.py
python research/code/siopt_distance_profile_v2/verify.py
```

The Webots scene is the visual front end for the same deterministic witness. The paired A/B result is the source of truth for branch correctness.

## Story world

`worlds/formation_ab_story.wbt` is the presentation scene. It uses three colored panels and animates all three from the same initial formation. The red panel moves to the residual-only wrong branch, the green panel moves to the graph-guard connected branch, and the blue panel moves to the H-validator accepted branch. It is intended to make the theory-to-application advantage visible at a glance. `formation_ab.wbt` remains the audit scene.

# Open swarm host evaluation

This note selects an open-source host stack for the task-level A/B experiment. The host must provide a real multi-agent workflow, a simulator entry point, and an insertion point before commands are sent to the vehicle. The H validator is an acceptance layer around that host. It does not replace the host planner, safety filter, or low-level controller.

## Candidate matrix

| Project | License | Simulation entry point | Demonstrated scale or scope | Host algorithms / interfaces | Fit for this experiment |
| --- | --- | --- | --- | --- | --- |
| [OPT4SMART/CrazyChoir](https://github.com/OPT4SMART/crazychoir) | GPL-3.0 | `ros2 launch crazychoir_examples formation_webots.launch.py`; repository includes `webots_ros2` | README starts four-Crazyflie formation. The companion ROS 2 workshop paper reports a Webots grid formation with 30 Crazyflies and generates one driver/state-publisher node per vehicle. | ROS 2 Python layers for control, planning, cooperative decision-making, and radio communication. Examples cover formation, trajectory tracking, and pickup-and-delivery/task assignment. | **Best Webots host.** It already contains the task-level and firmware-to-Webots path needed for a credible moving-swarm study. |
| [IMRCLab/crazyswarm2](https://github.com/IMRCLab/crazyswarm2) | MIT | `ros2 launch crazyflie_examples launch.py script:=hello_world backend:=sim` | Robot count and initial poses are read from `crazyflies.yaml`; the simulator uses Crazyflie firmware software-in-the-loop and can include dynamics. | ROS 2 API shared by simulated and physical backends, trajectory/high-level commands, C++/Python examples. | Strong maintained ROS 2 backend. The official simulator is its own SIL/physics backend. Webots support is discussed as a separate issue, so it is a secondary host if Webots is mandatory. |
| [malintha/multi_uav_simulator](https://github.com/malintha/multi_uav_simulator) (MAVSwarm) | GPL-3.0 | ROS simulator launch | README states up to about 10 physics-simulated robots on one desktop. | Lee geometric tracking controller, trajectory optimization, receding-horizon planning. | Useful controller baseline, but insufficient as the primary 50--100-agent host. |
| [SICC-Group/PhySwarm](https://github.com/SICC-Group/PhySwarm) | GPLv3 | Webots E-puck worlds and MAPPO scripts | Paper supplement reports basic 8-agent runs and scalability tests up to 48. | Foraging, navigation, rescue, density-field and MAPPO controllers. | Good ground-robot stress-test fallback. It is not a Crazyflie/ROS 2 host, so it should not be mixed into the primary comparison without a separate adapter. |
| [Aerostack2](https://github.com/aerostack2/aerostack2) | BSD-3-Clause | ROS 2 Humble/Jazzy multirotor simulator or Gazebo. Its aerial-platform abstraction also supports PX4, MAVLink, and Crazyflie backends. | Official documentation describes a swarm-oriented, sim-to-real framework, but no upstream 50/100-agent Webots result was found. | Modular platform, state-estimator, controller, and behavior plugins with standard ROS 2 interfaces. | Best engineering-style cross-host. Use for a secondary Gazebo/PX4 run if resources permit. It does not satisfy the primary Webots requirement by itself. |
| [PX4 multi-vehicle SITL](https://docs.px4.io/main/en/simulation/multi-vehicle-simulation) | BSD-3-Clause (PX4) | Gazebo, Gazebo Classic, FlightGear, or headless SIH. PX4 assigns each instance a unique ROS 2 namespace through XRCE-DDS. | Official guide explicitly targets many-vehicle simulation and recommends Gazebo for swarm simulations. | Flight-control/autopilot and ROS 2 topics, not a complete formation/task planner. | Credible low-level autopilot baseline, but requires a separate swarm planner and cannot replace CrazyChoir's task layer. |

## Selection

Use **CrazyChoir + Webots** as the paper's primary host. It is the only candidate in this list that combines a Webots world, vehicle-level firmware bindings, ROS 2 multi-agent processes, and task examples that can be expanded beyond a four-agent demonstration. The 30-agent Webots result is the concrete scale precedent. A 50/100-agent run is an engineering extension that must be reported as such, rather than claimed as an upstream capability.

Use Crazyswarm2 only as a secondary backend or controller cross-check. Its MIT license and current Humble/Jazzy support are attractive, but replacing CrazyChoir's Webots path with Crazyswarm2's simulator would change the physical and communication model in the main experiment.

If a second engineering host is needed, Aerostack2 is the cleanest choice because its BSD-3-Clause platform abstraction lets the same mission node target simulation and hardware. PX4 SITL can provide an autopilot-level stress test. Neither one should be silently pooled with the CrazyChoir numbers because their dynamics, middleware, and communication models differ.

## Pinned upstream revision and verified entry points

The CrazyChoir facts above were checked against the following immutable upstream snapshot on 20 December 2026:

```text
repository: https://github.com/OPT4SMART/crazychoir.git
branch:     master
commit:     6c1e2091aabe3d5ed6234da5dee91483775a37ba
tags:       no release tags reported by GitHub at this revision
submodules:
  ChoiRbot          a73276b85d2e260583d55175e01061c4cdd8b4b0
  ros2-vicon-receiver 423cb8577908a0ca55fe20a44049a59aaca55f03
  webots_ros2       0e5bb7ce1336071b807315284c186caa947d8075
```

The following source files were inspected at that commit.

* `crazychoir_examples/launch/formation_webots.launch.py` sets `N = 4`, generates `my_world.wbt` from `empty_world.wbt` and per-robot templates, and loops over `N` to add a Webots driver, state publisher, guidance node, controller node, and leader trajectory node.
* `crazychoir_examples/launch/huge_formation_webots.launch.py` sets `N_x = 5`, `N_y = 6`, hence `N = 30`, builds a 5-by-6 desired grid and a 30-node communication matrix, generates the world, then loops over all 30 agents to add the same per-agent driver/guidance/controller stack. This is the direct upstream evidence for the 30-agent Webots run.
* `crazychoir_examples/launch/task_assignment_webots.launch.py` sets `N = 6`, uses `disropt.utils.graph_constructor.binomial_random_graph(N, 0.2, seed=3)`, and launches a task table, guidance, simple takeoff/landing guidance, and planner for each agent.
* `crazychoir_examples/launch/aggregative_webots.launch.py` includes target and moving intruder objects and a graph generated by `binomial_random_graph` and `metropolis_hastings`.

The upstream README command is:

```bash
ros2 launch crazychoir_examples formation_webots.launch.py
```

The `huge_formation_webots.launch.py` entry is the one to parameterize for `N = 50` and `N = 100`. It currently hard-codes the 30-agent grid and adjacency matrix, so our generator must replace those constants with a seeded graph and generated positions. The extension is therefore a new benchmark harness, not an upstream claim that 100 agents have already been demonstrated.

## Actual execution boundary

The upstream repository was cloned and inspected at the pinned revision. It was **not executed in this executor** because the current environment does not provide ROS 2 Foxy, the Webots ROS 2 driver, or the CrazyChoir submodule build. No upstream run, 30-agent timing, or 50/100-agent performance number is claimed here. The existing local Webots product world is a separate dependency-light prototype and should not be presented as a CrazyChoir run.

The first reproducible integration step is to install the upstream dependencies in a Linux/ROS 2 environment, build the pinned submodules, run the 4-agent command, and then run `huge_formation_webots.launch.py`. Only after those smoke tests pass should the H adapter and the generated 50/100-agent benchmark be reported.

## H-validator insertion

The host loop should have this order for every control tick:

```text
task assignment / nominal planner
  -> formation or trajectory controller
  -> obstacle and collision safety filter
  -> candidate implicit correction / root solver
  -> H validator
       accept: publish the candidate command
       reject: reduce step, continue from a certified root, or call host fallback
  -> CrazyChoir ROS 2 command topics
  -> Webots firmware and sensors
```

The validator node receives, for every agent and tick, the candidate pose/velocity, the current sensing graph, the selected root and its proximal residual, and the work-tube/`D` budget. It publishes a certificate containing `accepted`, `reason`, `components`, `branch_error`, `residual`, `drift_budget`, and `recovery_action`. The host receives the same candidate and sensor sample in all A/B/C arms.

The pinned CrazyChoir implementation gives a concrete relay boundary. `motor_ctrl_xyz.py` consumes `/{agent}/traj_params` (`trajectory_msgs/JointTrajectory`) and publishes `/{agent}/odom`. `motor_ctrl_fpqr.py` and `motor_ctrl_vel.py` consume `/{agent}/cmd_vel` (`geometry_msgs/Twist`) and also publish odometry. A minimally invasive adapter therefore subscribes to the original command topic, subscribes to `/{agent}/odom`, and publishes `/{agent}/validated_traj_params` or `/{agent}/validated_cmd_vel`. The Webots driver launch remaps the motor controller's input to the validated topic. This leaves the upstream guidance, controller, and firmware bindings unchanged in arm A, while arms B and C differ only in the relay's acceptance rule.

## Required experiment

Generate the CrazyChoir launch/world from a fixed seed and an integer `N` in `{30, 50, 100}`. Keep the original 30-agent formation as a smoke test, then run the 50/100-agent benchmark headlessly. Use the same initial poses, obstacle map, packet-loss schedule, sensor noise, solver tolerance, and compute budget in each arm.

* **A — host:** CrazyChoir planner/controller and safety filter, with no branch validator.
* **B — residual gate:** A plus the residual-only root acceptance rule.
* **C — H validator:** A plus the full H-profile branch certificate and drift budget.

The task should be a moving mission rather than a static formation snapshot. Recommended scenario sequence is formation transit through a narrow corridor, an obstacle detour, temporary communication-edge loss, and a pickup/delivery or target-coverage phase. Record mission completion/deadline, collision and near-miss counts, connected-component episodes, wrong-branch acceptance, re-plans/fallbacks, control effort as an energy proxy, command latency, communication bytes, and validator overhead. Report paired seeds and confidence intervals. If C does not reduce wrong-branch or recovery costs without degrading mission success and connectivity, the theory has not yet shown an engineering advantage.

## Source links

* [CrazyChoir repository](https://github.com/OPT4SMART/crazychoir)
* [CrazyChoir ROS 2/Webots paper](https://imrclab.github.io/workshop-uav-sims-icra2023/papers/RS4UAVs_paper_11.pdf)
* [CrazyChoir RA-L paper](https://arxiv.org/abs/2302.00716)
* [Crazyswarm2 repository](https://github.com/IMRCLab/crazyswarm2)
* [Crazyswarm2 simulation usage](https://imrclab.github.io/crazyswarm2/usage.html)
* [MAVSwarm repository](https://github.com/malintha/multi_uav_simulator)
* [PhySwarm repository](https://github.com/SICC-Group/PhySwarm)

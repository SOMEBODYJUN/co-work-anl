# Product-level Webots scenario

This world is the first non-static Webots scenario in the repository. Four differential-drive robots execute a leader/follower formation task through a corridor with obstacles.

## What moves

- The leader follows a sequence of waypoints.
- Three followers track slots relative to the leader through neighbor messages.
- Every robot drives two wheel motors.
- GPS and IMU provide local state.
- A front distance sensor supplies obstacle information.
- Emitter/Receiver devices provide finite-range communication.

## What the validator does

The host command is generated from the formation task and obstacle term. Before wheel commands are sent, the H integration layer checks

- predicted sensing-graph connectivity
- work-tube position margin
- cumulative position-drift budget
- candidate velocity contraction

A rejected candidate is reduced or stopped. This is the controller integration point for an MPC/CBF/ADMM host, not a replacement for the host planner.

## Engineering comparison

Run the same world in three modes

1. host controller only
2. host plus residual/feasibility acceptance
3. host plus H branch validator

Record

- communication disconnects
- emergency stops
- task completion
- recovery/replan events
- wheel command effort
- cumulative pose drift
- validator rejections
- CPU and communication overhead

The earlier deterministic branch witness remains the unit test for root selection. This world is the first step toward a task-level benchmark with moving agents, obstacles and communications.

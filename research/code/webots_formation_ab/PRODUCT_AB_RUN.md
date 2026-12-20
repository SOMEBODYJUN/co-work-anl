# Moving Webots product A/B run

The static story world is a unit test. The product experiment uses the moving differential-drive world.

Run the same scene in three modes

```text
formation_product_host.wbt
formation_product_residual_only.wbt
formation_product_h_validator.wbt
```

All three worlds use the same robots, obstacle corridor, waypoint task, sensing radius and communication channel. Only the acceptance mode changes.

- `host` sends the nominal formation command without H acceptance.
- `residual_only` represents a host that accepts a candidate after local feasibility/residual checks.
- `h_validator` applies graph, work-tube and cumulative drift checks before sending wheel commands.

Record for every run

- mission completion
- communication neighbor count
- H rejections
- obstacle-triggered turns
- cumulative drift
- wheel command effort
- time to reach the final waypoint
- controller restarts or fallback events

This is the first moving task-level comparison. Full S0--S6 sweeps with packet loss, sensor noise, temporary edge failure and host MPC/CBF integration remain separate from the unit-test scene.

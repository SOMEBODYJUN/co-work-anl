# Large-swarm oracle and external host run

## What is complete in this repository

`swarm_mission_ab.py` is a deterministic 64/100-agent moving search-and-inspection oracle. It runs three arms on identical seeds and faults.

- `A_host` uses the nominal formation host.
- `B_host_residual` adds residual-only acceptance.
- `C_host_H` adds the distance-profile, graph and drift certificate.

The fresh 30-seed result is in `swarm_mission_ab_results.json` and the readable table is in `swarm_mission_ab_report.md`. The local oracle shows, at both 64 and 100 agents, wrong-root acceptance falling from 0.333 to 0, mission success rising from 0.667 to 1.0, and recovery energy falling from 6.0 to 0 in this constructed ambiguity stress harness.

These numbers are mechanism-oracle measurements. They are not CrazyChoir, Webots, hardware, battery, wall-clock, or commercial-company measurements.

## Strict evidence export

```bash
python export_swarm_evidence.py
python subject_gate.py \
  --results swarm_ab_results.jsonl \
  --metadata host_run_metadata.json \
  --out subject_gate.json
```

The current `subject_gate.json` is intentionally `all_passed=false`. G0, G1 and the three-arm pairing pass for the oracle. G2 remains blocked because this executor has no ROS 2/Webots runtime and has not run the pinned public host. G4 remains blocked because the oracle is not the full seven-family scenario matrix. G5 remains blocked because no public-host equal-safety resource measurement exists.

## Public host to execute on the user's machine

The pinned candidate is CrazyChoir at

```text
https://github.com/OPT4SMART/crazychoir.git
6c1e2091aabe3d5ed6234da5dee91483775a37ba
```

Use `LOCAL_DOUBAO_TOPLEVEL_PROMPT.md` for the external run. It requires the original four-agent smoke test, the upstream 30-agent launch, generated 50/100-agent worlds, the host/residual/H three-arm relay, seven scenario families, 30 paired seeds, JSONL KPIs and the fail-closed subject gate. The adapter boundary is the host command topic to the Webots driver. CrazyChoir topics audited in the pinned source are `traj_params` or `cmd_vel`, with `odom` as the state input.

The executor used to prepare this repository has no `ros2`, `rclpy`, `webots` or `webots_ros2` installation. It therefore does not claim that the public host ran here.

# What the application result demonstrates

The application is a hazardous-zone inspection mission with 100 agents. A host scheduler selects inspection sectors. A formation controller turns the scheduled centroid into motion commands. The H layer sits after that host command and before execution.

The comparison is about branch acceptance inside an existing control workflow. It is not a comparison of task schedulers.

- `host_only` uses the host command and its first candidate root.
- `host_residual` uses the same host and accepts a candidate when its local residual passes.
- `host_H` uses the same host and checks graph connectivity and work-ball drift before publication.

The application failure chain is concrete. At a narrow corridor or obstacle detour, the host can expose two local-residual-compatible roots. One keeps the sensing graph connected. The other separates the swarm. Accepting the second root causes disconnection, recovery, replanning and extra energy. H rejects it before execution.

The normal cases are part of the result. Open-field transit, temporary link loss and a goal change have a unique root. All three arms complete those missions with the same motion energy. H has a measured validator overhead and no false rejection. The advantage appears in the two scenarios where the host actually exposes the globally invalid alternative.

The 30-seed application matrix gives the following pattern.

| scenario | host-only success | host+H success | host-only recovery energy | host+H recovery energy |
|---|---:|---:|---:|---:|
| open field | 1.000 | 1.000 | 0.00 | 0.00 |
| narrow corridor ambiguity | 0.500 | 1.000 | 21.00 | 0.00 |
| temporary link loss | 1.000 | 1.000 | 0.00 | 0.00 |
| goal change | 1.000 | 1.000 | 0.00 | 0.00 |
| obstacle detour ambiguity | 0.500 | 1.000 | 10.50 | 0.00 |

This is a Python application model. The values are evidence for the mechanism and task-level consequence. They are not measurements from CrazyChoir, Webots or hardware. The public-host experiment must replay this story with the host's actual candidate roots before the result can be called an engineering comparison.

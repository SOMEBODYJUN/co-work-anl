# What the real pandapower result means

The host is pandapower 3.5.6 running its Newton AC power-flow solver. The network is built through pandapower's public API with a 10 kV slack bus, a load bus, a real line element and a fixed Newton tolerance.

The same network has two Newton outcomes when the initialization changes. The high-voltage solve is the accepted operating branch. The low-voltage solve has the same nodal residual tolerance, so a residual-only stopping rule accepts it.

Across 20 paired seeds per line case:

| line case | host/residual wrong-branch rate | host/residual success | H success | H fallback rate |
|---|---:|---:|---:|---:|
| light line | 0.35 | 0.65 | 1.00 | 0.35 |
| nominal line | 0.35 | 0.65 | 1.00 | 0.35 |
| branch ambiguity | 0.35 | 0.65 | 1.00 | 0.35 |

The result is an actual host-level observation. The host did not fail because Newton could not solve the equations. It failed because Newton solved the equations on the wrong physical branch for some initializations. H detected that the candidate had left the high-voltage work tube and fell back to the validated high-voltage solve.

The practical message for a grid operator is straightforward. A power-flow solve that reports a small residual still needs a branch identity check before its voltage state is passed to contingency analysis, reactive support, load shedding or dispatch. H adds that check around the existing solver.

The current test is a small two-bus network. The next public validation uses pandapower IEEE cases and MATPOWER continuation power flow as a reference. The reported small-network result already establishes that the branch event occurs inside a real open-source host, rather than inside a hand-written equation-only simulator.

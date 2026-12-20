# Real pandapower branch experiment

pandapower 3.5.6; enforced-equation mismatch infinity-norm tolerance 1e-08 MVA; work radius 0.25.

This is a real package run. IEEE case14 and case30 are public stressed-load controls.
The two-bus network is built through pandapower's public constructors and supplies the
actual two-root candidate event. Arm B uses only pandapower's enforced-equation mismatch infinity norm. Arm C adds
a predeclared safe-branch work tube around the high-voltage root.

## IEEE controls

| case | scale | runpp converged | residual (MVA) | Vmin (pu) | B residual accepted | C H guard |
|---|---:|---:|---:|---:|---:|---:|
| case14 | 1.0 | True | 1.0103029524088925e-12 | 1.01 | True | True |
| case14 | 2.0 | True | 2.1521687210146467e-09 | 0.973064649724246 | True | True |
| case14 | 3.0 | True | 2.478572902475662e-12 | 0.8894860083785903 | True | True |
| case14 | 4.0 | True | 2.2704457203204242e-07 | 0.698531862055661 | False | False |
| case30 | 1.0 | True | 9.570008119297313e-08 | 0.9606237083908952 | False | False |
| case30 | 2.0 | True | 9.982459303614633e-10 | 0.8909981449212527 | True | True |
| case30 | 3.0 | True | 1.3112844143847724e-10 | 0.7785560358021679 | True | True |
| case30 | 4.0 | False | None | None | False | False |

The IEEE controls show whether the guard changes ordinary host behavior. The tested
case14 and case30 starts produced one converged root per stress point. A positive
application result must therefore come from the explicit two-root event below, not
from claiming a benefit on these unique-root controls.

## Two-root event

| candidate | initialization | V(load bus) | angle (deg) | residual (MVA) | B residual-only | C H guard |
|---|---|---:|---:|---:|---:|---:|
| high_voltage | flat vm=1.0, va=0.0 | 0.8341486613038369 | -17.439991836823676 | 1.609823385706477e-13 | True | True |
| low_voltage | low vm=0.3, va=-60 degrees | 0.3227940687884756 | -50.758598676824434 | 1.6653345369377348e-14 | True | False |

The low-voltage root is a real pandapower `runpp` output from a low initial state,
not a manually shifted vector. Both roots meet the same residual tolerance. B accepts
both. C accepts the high-voltage root and rejects the low-voltage root because its
distance to the trusted safe branch exceeds the work tube.

## Boundary

The current C implementation is an integration witness, not the final H theorem
compiler. It uses a singleton safe-root chart for the two-bus event and a work-ball
distance in `(Vm, Va)` coordinates. The next experiment must replace that chart with
a MATPOWER/VeraGrid continuation branch, add GMD-like reactive injections, and compare
against `runcpf` and the published dV/dQ alternative-root detector.

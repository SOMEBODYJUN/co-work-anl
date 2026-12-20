# Candidate application: branch certification for AC power flow and OPF

## Executive verdict

AC power flow is a credible high-value application of the H-profile, because the
nonlinear equations can have several zero-residual solutions with very different
physical meanings. The canonical pair is a high-voltage operating solution and a
low-voltage alternative solution. A residual-only stopping rule cannot distinguish
them. The grid literature treats the alternative solutions as a real voltage
stability and geomagnetically induced current (GMD) analysis problem, rather than a
toy numerical pathology.

This is a **candidate branch-certification application**, not evidence that H has
already improved a public power-flow package. The first implementation should be a
post-solve guard around an existing host. MATPOWER is the best first host because it
has public AC power-flow and continuation-power-flow interfaces. pandapower is the
best Python host for a later replication. VeraGrid/GridCal is a useful independent
solver and continuation baseline.

The paper-level claim must be conditional:

> For operating points where the same AC balance equations admit a locally
> admissible high-voltage branch and an alternative branch, H certifies the
> continuation branch before it is committed. It rejects the alternative branch
> at the same residual tolerance, while preserving the host result on unique-root
> and correctly continued steps.

No claim should be made that H beats continuation power flow in every regime.
MATPOWER and VeraGrid already provide continuation methods. H's distinct role is a
cheap branch guard for an ordinary Newton, distributed OPF, or topology-changing
re-solve when a full continuation trace is unavailable or too expensive.

## Why this is a real failure mode

The AC power-flow equations solve for bus angles and voltage magnitudes under nodal
power-balance equations. MATPOWER describes the problem as solving \(g(x)=0\) for
unknown voltage quantities and provides both AC and DC solvers
([MATPOWER power-flow manual](https://matpower.app/manual/matpower/PowerFlow.html)).

The equations are nonlinear and can have multiple solutions. A public paper from
Texas A&M and PowerWorld calls one solution the normal or desired solution and the
others alternative solutions, often with low voltages. It reports that such
solutions are particularly problematic when studying GMD because changes in
reactive power injections can make a solver land on an alternative branch. The paper
develops a detector for large systems because a small residual alone does not encode
the desired branch:

- Shetye, Overbye, Birchfield, Weber and Rolstad, *Computationally Efficient
  Identification of Power Flow Alternative Solutions with Application to
  Geomagnetic Disturbance Analysis*,
  [public PDF](https://overbye.engr.tamu.edu/wp-content/uploads/sites/146/2020/06/LowVoltageSolution_forwebsite.pdf).

The older multiple-solution literature gives the same operational distinction. The
standard Newton method with a flat start generally finds the high-voltage stable
solution, while specially chosen initial values can make Newton converge to a low
voltage solution. Goswami and Acharjee explicitly compute multiple low-voltage
solutions of the IEEE 14-bus system:

- S. K. Goswami and P. Acharjee, *Multiple low voltage power flow solutions using
  hybrid PSO and optimal multiplier method*,
  [abstract and article record](https://www.sciencedirect.com/science/article/pii/S0957417409007404).

This gives an externally documented version of the exact event H is designed to
handle: two roots satisfy the local equation, while only one is the intended
operating branch.

The GMD study also supplies the important hard case for this application. In its
2000-bus synthetic system, reducing the electric field after a failed 7.5 V/km
solve produced a different branch at 7 V/km. Several buses on that alternative
branch had apparently normal voltages. The paper reports an average voltage of
about 0.913 pu, with values as high as 0.948 pu, among the buses flagged by the
negative \(dV/dQ\) test. Thus a fixed \(V_{\min}\) rule is not enough to certify
branch identity. This is the regime in which a continuation-linked work tube and
profile budget can be tested against a sensitivity/Jacobian detector.

## Open-source host options

| Host | What it already provides | Role in the experiment |
|---|---|---|
| [MATPOWER](https://matpower.org/) | AC `runpf`, OPF, and predictor-corrector `runcpf`; standard IEEE cases | Primary host and continuation reference |
| [pandapower](https://pandapower.readthedocs.io/en/latest/powerflow/ac.html) | Newton, Iwamoto Newton, backward/forward sweep, Gauss-Seidel, fast-decoupled and HELM; explicit initialization controls | Python reproduction and solver-family stress test |
| [VeraGrid/GridCal](https://veragrid.readthedocs.io/en/latest/md_source/continuation_power_flow.html) | Newton variants, retry-with-other-methods, initial guesses, continuation power flow and voltage-collapse curves | Independent implementation and negative-control host |

pandapower's documentation is especially useful for a reproducible host because it
states the default Newton algorithm, the available alternatives, the residual
tolerance, and the initial-voltage controls. `runpp` accepts flat, DC, previous-result
and explicit voltage initialization. That makes it possible to generate paired
high- and low-branch solves without changing the network or the residual tolerance.
VeraGrid documents the same predictor-corrector continuation path, including the
stored voltage solutions, loading parameter and convergence error.

## Minimal numerical witness

A two-bus system is enough to demonstrate the branch event before moving to IEEE
cases. Let the slack voltage be \(V_1=1\), line reactance be \(X=0.5\), and bus 2
consume \(P=0.5\), \(Q=0.2\) per unit. With \(V\) and \(\delta\) denoting the bus-2
voltage magnitude and angle, solve

\[
 f_1(V,\delta)=\frac{V\sin\delta}{X}+P=0,
 \qquad
 f_2(V,\delta)=\frac{V^2-V\cos\delta}{X}+Q=0.
\]

Newton solves from two initial guesses give the following roots.

| Initial guess | \(V\) | \(\delta\) | \(\|f(V,\delta)\|_2\) |
|---|---:|---:|---:|
| \((1,0)\) | 0.8341486613 | -0.3043852791 | \(1.23\times10^{-13}\) |
| \((0.25,-1)\) | 0.3227940688 | -0.8859046706 | \(2.16\times10^{-13}\) |

Both are numerical roots at the same tolerance. The second is a low-voltage
alternative. A low-voltage operating point can trigger reactive support, load
shedding, emergency redispatch or a false voltage-stability conclusion even though
the equation residual is essentially zero.

The witness can be reproduced without a simulator. The repository includes an
analytic Newton script at
[`research/code/powerflow_branch/two_bus_branch_witness.py`](../code/powerflow_branch/two_bus_branch_witness.py),
which prints both roots and their residuals:

```python
import numpy as np
from scipy.optimize import root

X, P, Q = 0.5, 0.5, 0.2

def mismatch(z):
    V, delta = z
    return np.array([
        V * np.sin(delta) / X + P,
        (V * V - V * np.cos(delta)) / X + Q,
    ])

for guess in ([1.0, 0.0], [0.25, -1.0]):
    result = root(mismatch, guess)
    print(result.x, np.linalg.norm(mismatch(result.x)), result.success)
```

This is a witness of branch ambiguity. It does not by itself establish an H
advantage. In particular, a hand-written voltage threshold would be a weak baseline
and would not test the distance-profile mechanism.

## How H maps to the power-flow host

The host remains responsible for the AC equations, device models, OPF objective,
line limits and generator limits. H is inserted after a host solve proposes one or
more candidate roots and before the root is used by dispatch, contingency analysis
or a downstream controller.

1. **Define the intended branch.** Start from a validated base operating point and
   build the high-voltage continuation branch \(S_{\mathrm{HV}}\) with MATPOWER
   `runcpf` or the equivalent VeraGrid continuation driver. Store a local branch
   chart, tangent and conservative work tube around the last certified point.
2. **Generate candidates.** Run the ordinary host Newton or OPF correction from its
   production warm start. For the ambiguity stress test, also run from a deliberately
   low-voltage initialization. Every candidate must satisfy the same nodal residual
   tolerance.
3. **Apply the H certificate.** Use the candidate graph direction and the distance
   profile relative to the local \(S_{\mathrm{HV}}\) chart. Require work-tube
   membership, branch continuation consistency and the cumulative profile-surplus
   budget. A candidate outside the tube is rejected or sent to the host's existing
   step reduction/fallback. H never silently changes the OPF objective or invents a
   new dispatch.
4. **Commit or fallback.** Commit the certified root. If none is certified, retain
   the last certified root, reduce the correction step, or invoke `runcpf`; report
   the fallback explicitly.

The branch target must be stated carefully. If \(S\) is the union of every AC root,
then the low-voltage root has zero distance to \(S\) and no distance certificate can
reject it. The application therefore uses the **safe branch component**
\(S_{\mathrm{HV}}\), together with a work tube and physical operating constraints.
This is the key modeling condition and must be visible in the theorem-to-application
translation.

For a load or GMD sweep, the clean mathematical construction is to augment the
state with the continuation parameter. If \(z=(\theta,V)\) and \(\ell\) is the
loading parameter, define

\[
 S_{\mathrm{HV}}=\{(z_{\mathrm{HV}}(\ell),\ell):\ell\in I\},
 \qquad
 g(z_{\mathrm{HV}}(\ell))-\ell b=0,
\]

where the branch is seeded at a validated base point and traced only on the
high-voltage component. A candidate \((z,\ell)\) at the same target loading has
the same parameter coordinate as the certified branch but can be far away in
voltage-angle coordinates. The H distance profile and work tube are then evaluated
in this augmented state space. This avoids pretending that the union of all roots
is a single safe set.

## Experimental design

### First real pandapower run

The repository now contains a real package integration at
[`research/code/powerflow_branch/pandapower_branch_experiment.py`](../code/powerflow_branch/pandapower_branch_experiment.py).
It ran with pandapower 3.5.6 and produced
[`REPORT.md`](../code/powerflow_branch/results/pandapower_ieee_branch_run/REPORT.md),
[`results.json`](../code/powerflow_branch/results/pandapower_ieee_branch_run/results.json)
and [`results.csv`](../code/powerflow_branch/results/pandapower_ieee_branch_run/results.csv).

The run has two honest parts. Public `case14` and `case30` were solved with stressed
load scales and act as unique-root/no-regression controls. The two-bus network was
constructed through pandapower's public API and yielded two actual `runpp` roots
from different initializations. Both had residual below \(2\times10^{-13}\) MVA.
Arm B accepted both roots using only residual. The H-inspired work-tube guard in arm
C accepted the \(V=0.8341\) high-voltage root and rejected the \(V=0.3228\) root.
The report labels this as an integration witness, not the final continuation-branch
compiler. The next run must use a public continuation trace and a GMD-like reactive
injection sweep.

### Host and cases

Use MATPOWER first with `case9`, `case14`, `case30` and a stressed version of each
case. The stress sweep scales selected loads and reactive injections toward the
continuation nose. Replicate the same cases in pandapower so that initialization and
solver-family effects are independently tested. Use the public GMD alternative-root
paper's motivation to add a reactive-injection disturbance sweep after the basic
load sweep.

### Arms

| Arm | Candidate generation | Acceptance rule |
|---|---|---|
| A, host | Production `runpf` or OPF warm start | Host's usual residual and limit checks |
| B, residual-only | Same candidates, including low-voltage starts | Residual tolerance only, plus ordinary device limits |
| C, H branch guard | Exactly the same candidates and tolerances | Residual + work tube + branch identity + H surplus budget |
| D, continuation reference | MATPOWER `runcpf` or VeraGrid CPF | Predictor-corrector continuation branch |

Arm B isolates the information H adds. It is not a claim that a commercial grid
operator uses residual-only acceptance. Arm D prevents an inflated claim by showing
whether H merely reproduces an available continuation trace. The publishable result
must identify the regime where C approaches D's branch safety with less tracing or
less restart cost.

### Stress factors

- load scale and reactive load scale,
- topology changes and line outages,
- GMD-like reactive injection perturbations,
- warm-start versus flat-start versus low-voltage initialization,
- Newton, Iwamoto Newton, fast-decoupled and HELM where supported,
- residual tolerances \(10^{-6},10^{-8},10^{-10}\),
- work-tube radius and profile-drift budget.

### Metrics

Report paired results for every case and seed.

- wrong-branch acceptance rate,
- minimum and mean bus voltage, with the low-voltage buses identified,
- branch-flow and generator-limit violations,
- load-shedding or redispatch required after accepting a branch,
- continuation or restart steps,
- host solve time and H guard time,
- number of rejected candidates and fallback calls,
- false rejection on a unique-root or correctly continued step,
- distance to the stored high-voltage branch and cumulative H surplus,
- GMD disturbance cases completed without an alternative-root diagnosis error.

The primary endpoint is **wrong-branch acceptance at equal residual tolerance**. A
secondary endpoint is **recovery or continuation cost after including H overhead**.
The study must include cases where H adds no benefit, including a unique-root case
and a host already enforcing the same branch invariant.

## What would count as a real advantage

The application is worth pursuing only if the following all occur on public cases.

1. Two candidates satisfy the same AC residual tolerance, and at least one is on the
   high-voltage continuation branch.
2. Arm B accepts an alternative branch that Arm C rejects using a predeclared
   work-tube and profile budget.
3. Arm C accepts the high-voltage candidate and does not increase false rejection
   materially on unique-root cases.
4. The H check costs less than the recovery, restart, or full continuation work it
   avoids in the ambiguous regime.
5. A model-specific voltage threshold cannot reproduce the result without using the
   branch information that H formalizes.

If `runcpf` already traces the branch at acceptable cost for every tested case, then
H has not demonstrated a practical gain over that host. The correct conclusion would
be that AC power flow is a useful validation case and a transfer application, not
the main paper application. This negative result is essential for credibility.

## Why the application is high value

The consequence is operational. A wrong root can make an operator believe the
network is in a valid equilibrium, mask a voltage-stability problem, or send a
contingency/GMD study down an alternative branch. The proposed layer does not need to
replace a utility's entire solver. It can be a small post-solve certificate around
open-source or distributed local solvers, with the expensive continuation trace used
only for branch seeding or fallback.

The strongest story is therefore not “H solves power flow faster.” It is:

> H separates equation satisfaction from safe branch identity in a nonlinear grid
> solve, and it makes that identity check explicit, auditable and reusable across
> Newton, OPF and distributed solver hosts.

## Scope and open risks

- Alternative roots are already studied in power systems. H must beat a concrete
  sensitivity, Jacobian-sign, voltage-limit or continuation baseline rather than
  claiming to discover the phenomenon.
- If the safe branch is supplied by a continuation trace, H is a guard around that
  trace. The paper must say where H saves work or prevents a warm-start branch jump.
- A scalar \(V_{\min}\) check may reject the two-bus low root, so larger meshed cases
  and disturbances where alternative roots satisfy ordinary bounds are needed.
- The safe branch component, branch chart and work tube must be constructed from
  public data. A manually shifted root is not sufficient evidence.
- MATPOWER and pandapower use different data conventions. The same case, tolerance,
  initialization and unit conversions must be logged.

## Sources

1. MATPOWER, [Power Flow](https://matpower.app/manual/matpower/PowerFlow.html).
2. MATPOWER, [Continuation Power Flow](https://matpower.app/manual/matpower/ContinuationPowerFlow.html).
3. MATPOWER, [`runcpf`](https://matpower.org/documentation/ref-manual/legacy/functions/runcpf.html).
4. pandapower, [Balanced AC Power Flow](https://pandapower.readthedocs.io/en/latest/powerflow/ac.html).
5. VeraGrid, [Continuation Power Flow](https://veragrid.readthedocs.io/en/latest/md_source/continuation_power_flow.html).
6. VeraGrid, [Power Flow](https://veragrid.readthedocs.io/en/stable/md_source/power_flow.html).
7. Shetye et al., [Alternative solutions and GMD analysis](https://overbye.engr.tamu.edu/wp-content/uploads/sites/146/2020/06/LowVoltageSolution_forwebsite.pdf).
8. Goswami and Acharjee, [Multiple low-voltage solutions](https://www.sciencedirect.com/science/article/pii/S0957417409007404).


# H-profile branch certificate as a formation-controller plugin

This note specifies an integration layer for an existing finite-sensing formation controller. The plugin certifies an implicit candidate and selects a physically admissible branch. It does not replace the controller, the MPC, or the safety filter.

## Inputs and outputs

At time (k), the host controller provides the current state ((a_k,b_k)), the implicit step (h), and a candidate root (y_k=(q_k,p_k)) satisfying

\[
q_k=a_k+h p_k,
\qquad
b_k=(I+hL(q_k))p_k+r_k.
\]

The plugin receives the sensing graph, radius (\rho), a work-ball (\mathcal W_R), a spectral-gap certificate (g) on that ball, and a relative inner tolerance (0\le\theta<1). It returns `accept`, `fallback`, or `reduce_step`, together with the connectivity margin, proximal residual, contraction ratio, and cumulative drift budget.

## Online certificate

Compute

\[
r_k=\|r_k\|,
\qquad
c_k=\rho-\max_{(i,j)\in E_k}\|q_{k,i}-q_{k,j}\|,
\qquad
\Delta_k=h\|p_k\|.
\]

The H-profile for (F(q,p)=(-p,L(q)p)) gives

\[
\|F(y_k)\|^2D_k=h^2\|p_k\|^2
 =\|P_Sx_k-P_Sy_k\|^2.
\]

Use (g_{\rm eff}=(1-\theta)g). Accept the candidate when

\[
q_k\in\mathcal W_R,
\qquad c_k>0,
\qquad r_k\le \theta h g\|p_k\|,
\qquad
\|p_k\|\le \frac{\|b_k\|}{1+h g_{\rm eff}},
\]

and the cumulative budget obeys

\[
B_k+\Delta_k\le B_{\max}.
\]

The work-ball and graph tests reject detached roots. The residual test controls the inexact implicit solve. The H-profile term controls the physical position drift spent by the accepted root.

## Root selection and fallback

Warm-start the host inner solver from the previously accepted root. If a candidate fails the graph or work-ball test, continue the inner solve from the previous root while enforcing the work-ball constraint. If no candidate meets the certificate within the host iteration budget, call the existing MPC or safety filter with the tightened work-ball and connectivity margin. A step-size reduction is a secondary fallback. The plugin never silently accepts a different disconnected root.

## Cost

For a sparse graph, one certificate evaluation costs one graph scan and one Laplacian application, (O(|E_k|d)), plus (O(Nd)) for the drift and work-ball checks. The spectral gap (g) can be computed offline on a nominal work tube or maintained as a conservative lower bound. The plugin therefore adds a linear pass over the sensing graph and avoids a second global optimization solve in the accepted case.

## Engineering comparison

| Host mechanism | Branch guarantee | Cumulative drift budget | Typical online role |
|---|---|---|---|
| Residual-only implicit solve | No | No | Accepts any algebraic root |
| Graph barrier or connectivity projection | Instantaneous graph constraint | Usually no | Repairs a current state |
| MPC or safety filter | Constraint feasibility if optimization succeeds | Depends on horizon and model | Expensive fallback or primary controller |
| H-profile plugin | Work-ball branch, graph connectivity, and implicit residual | Yes, through (D_k) | Cheap certificate and root selector |

The relevant production metrics are detached-root rejection rate, fallback frequency, accepted-step ratio, maximum certified (h/h_{\rm safe}), inner Laplacian solves, communication-loss events, and cumulative position drift. A hardware study should compare these metrics with the same host controller with and without the plugin.

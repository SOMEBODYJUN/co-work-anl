# Singular-metric distance profiles: derivation and algorithm audit

## 1. Quotient representation

Let (M\succeq0) be symmetric and nonzero, (K=\ker M), and (A=M^{1/2}). Define
\[
\|z\|_M=\|Az\|,\qquad d_{S,M}(z)=\inf_{s\in S}\|A(z-s)\|.
\]
The correct state space is the quotient represented by (A\mathbb R^n=K^\perp). Put
\[
C=\overline{AS},\quad \bar y=Ay,\quad \bar v=Av.
\]
Then, whenever \(\bar v\ne0\),
\[
d_{S,M}(y+\tau v)=d_C(\bar y+\tau\bar v),\qquad
H^M_{y,v}(\tau)=\frac{d_C(\bar y+\tau\bar v)^2}{\|\bar v\|^2}-\tau^2.
\]
Thus every statement about a singular metric is a statement on the quotient. If \(Av=0\), the denominator is zero and the profile is undefined; a kernel direction is invisible to the proposed certificate.

## 2. Concavity and the exact remainder

For every closed (C\subset K^\perp),
\[
\frac{d_C(\bar y+\tau\bar v)^2}{\|\bar v\|^2}
=\inf_{p\in C}\frac{\|\bar y-p\|^2+2\tau\langle\bar v,\bar y-p\rangle+\tau^2\|\bar v\|^2}{\|\bar v\|^2}.
\]
Consequently
\[
H^M_{y,v}(\tau)=\inf_{p\in C}\frac{\|\bar y-p\|^2+2\tau\langle\bar v,\bar y-p\rangle}{\|\bar v\|^2}
\]
is concave as an infimum of affine functions and (H^M(\tau)\ge-\tau^2). For a concave function, the left derivative exists at every interior point and
\[
D_M(0,\lambda):=H^M(\lambda)-\lambda H^{M\prime}_{-}(\lambda)-H^M(0)\ge0.
\]
If (p_\lambda\in P_C(\bar y+\lambda\bar v)) is a selected nearest point and the corresponding slope is attained, then
\[
H^{M\prime}_{-}(\lambda)=
\frac{2\langle\bar v,\bar y-p_\lambda\rangle}{\|\bar v\|^2},
\]
and direct expansion gives
\[
D_M(0,\lambda)=
\frac{\|\bar y-p_\lambda\|^2-d_C(\bar y)^2}{\|\bar v\|^2}.
\]
If (p_\lambda=As_\lambda) and (P_C(\bar y)=As_0) are attained by points of (S), this is
\[
D_M(0,\lambda)=
\frac{\|y-s_\lambda\|_M^2-d_{S,M}(y)^2}{\|v\|_M^2}.
\]
Without attainment in (S), the quotient formula remains valid but the lifted formula does not. For a convex (C), (P_C) is single-valued and the slope identity is unambiguous. For nonconvex (C), it is a statement about the selected active projection and can fail at projection bifurcations.

## 3. Curvature decomposition

If (C) is closed convex, (q_M(\tau)=d_C(\bar y+\tau\bar v)^2/\|\bar v\|^2) is (C^1), convex and (2)-smooth along every line. In the a.e./distributional sense,
\[
0\le \frac12q_M''(\tau)\le1,
\qquad -\frac12H^{M\prime\prime}(\tau)=1-\frac12q_M''(\tau)\in[0,1],
\]
so
\[
-\frac12H^{M\prime\prime}(\tau)+\frac12q_M''(\tau)=1.
\]
A curvature lower bound (-H^{M\prime\prime}/2\ge\kappa) is equivalent to (q_M''\le2(1-\kappa)) on the interval used by the step. It does not follow from (M\succeq0) alone. For a prox-regular nonconvex (C), the same identity is replaced locally by a bound involving the shape operator and the reach; at points where the projection is multivalued there is no global (C^2) profile.

The projection-drift estimate is quotient-valued:
\[
\|P_C(\bar y+\lambda\bar v)-P_C(\bar y)\|^2
\le \|\bar v\|^2D_M(0,\lambda)
\]
for closed convex (C). It controls (M)-distance of representatives, not Euclidean drift inside (K).

## 4. What singularity breaks

1. **No profile on the kernel.** If (v\in K), then \(\|v\|_M=0\). Any claimed bound dividing by \(\|v\|_M^2\) is meaningless.
2. **No Euclidean convergence from an (M)-certificate.** Take (M=\operatorname{diag}(1,0)), (S=\{0\}\), and (F\equiv0). The preconditioned inclusion (M(x-y)=0) permits arbitrary changes in the second coordinate. The profile sees zero motion in that coordinate and cannot imply single-valuedness or convergence of (y_k\) in Euclidean norm.
3. **Image closure and lifting.** (AS) need not be closed even when (S) is closed. Distances are unchanged by closure, but a nearest point in (C=\overline{AS}) need not lift to (S); formulas involving (s_\lambda\in S) then require an attainment assumption.
4. **Operator compatibility.** A degenerate preconditioned resolvent (M(x-y)/\lambda\in F(y)) is well posed only after imposing range/kernel compatibility, for example (x-y\in K^\perp), (F(y)\cap\operatorname{ran}M\ne\varnothing), and uniqueness on each affine kernel class. Otherwise the resolvent may be empty or set-valued for reasons invisible to (H^M).
5. **Metric versus algorithmic variable.** In a preconditioned inclusion the natural direction is (d=(x-y)/\lambda) with (Md\in F(y)), not an arbitrary (v\in F(y)). If one instead sets (d=M^\dagger v), one must assume (v\in\operatorname{ran}M) and fix a kernel gauge. The profile must be built with (d), and the denominator is (\|d\|_M^2=\langle v,M^\dagger v\rangle).

## 5. Algorithm audit

### Degenerate/preconditioned PPA — [可统一但需补充条件]

For (M\succ0), the preconditioned PPA inclusion
\[
M(x-y)/\lambda\in F(y)
\]
is an ordinary PPA in the Hilbert metric (\langle\cdot,\cdot\rangle_M), so its one-step analysis is exactly the (H^M) analysis. For (M\succeq0), it is exactly the same after replacing the state by (Ay\) and the solution set by (C=\overline{AS}), provided the iteration stays in a fixed affine slice transverse to (K) and the resolvent is well defined there. Without these assumptions the profile gives only quotient convergence. No new theorem follows merely from writing (M); the gain is the curvature/overrelaxation certificate in the quotient.

### PDHG / Chambolle–Pock — [可统一但通常 эквивалентно; singular boundary has obstacle]

PDHG is a preconditioned proximal point / splitting method on the primal-dual product space. The usual block preconditioner is positive definite under the strict condition \(\tau\sigma\|K\|^2<1\); at equality it is only semidefinite. In the positive-definite case one may form (A=M^{1/2}) and apply the profile to the lifted product-space solution set. At the semidefinite boundary, \(\ker M\) contains coupled primal-dual directions, so (H^M) cannot control the corresponding Euclidean components. One must work on the quotient and prove invariance of the quotient class, or add a coercive diagonal/gauge. The profile does not by itself improve the classical step-size condition.

### ADMM / DRS — [存在本质障碍 for direct one-curve identification]

ADMM is DRS on a dual inclusion after a change of variables. DRS itself is an averaged composition of reflected resolvents, not generally one resolvent (J_{\lambda F}) of the original sum. Hence a profile for one resolvent leg does not automatically control the composite map. It can be applied to the dual DRS fixed-point operator after proving that the fixed-point residual is the graph of an operator with the required solution set and metric regularity. Rank-deficient constraints create a nontrivial kernel and require quotient/gauge assumptions. PRS is a composition of reflections and is nonexpansive, not averaged; monotonicity alone does not yield global convergence, so the τ=-λ profile of a single reflection cannot certify PRS.

### Condat--Vũ / Davis--Yin — [存在本质障碍 for a direct H-profile theorem]

These schemes contain a forward (explicit) evaluation in addition to resolvent steps. A product-space preconditioner can make the full update a forward-backward or three-operator fixed-point map, but the increment is not generally (\lambda v) with (v\in F(y)) at the same base point. The single distance profile therefore applies to the backward resolvent leg, while the forward displacement adds a separate cross term. To recover one profile one must encode the whole update as (F_T=T^{-1}-I), which can destroy monotonicity, metric subregularity, or single-valuedness. This is a genuine obstruction, not a notation issue.

## 6. Required conditions for a valid singular-metric theorem

A reusable theorem should assume: (i) (M\succeq0) and (Av\ne0); (ii) (C=\overline{AS}) is closed convex (or locally prox-regular on the whole step segment); (iii) the preconditioned graph is compatible with (\operatorname{ran}M), and all iterates are restricted to a fixed complement of (K); (iv) every required projection in (C) is attained, with a lift to (S) only when a primal statement is needed; (v) curvature (q_M''\le2(1-\kappa)) is assumed or proved on the actual step interval. Under these conditions all concavity and (D_M\ge0) identities survive verbatim on the quotient. Claims about full Euclidean point convergence, singular-boundary PDHG, or PRS need additional hypotheses and cannot be inferred from (H^M) alone.

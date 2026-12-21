# Adversarial MOR referee notes for the H-profile proposal

## 1. Status of the relaxed-PPA inequality
Let (x=y+\lambda v), (x_\alpha=y+(1-\alpha)\lambda v), and (H(\tau)=d_S(y+\tau v)^2/\|v\|^2-\tau^2). If (H) is (2\kappa)-strongly concave on the interval joining (\lambda) and ((1-\alpha)\lambda), then
\[
 H(\tau_\alpha)\le H(\lambda)+H'_-(\lambda)(\tau_\alpha-\lambda)-\kappa(\tau_\alpha-\lambda)^2.
\]
Since (\tau_\alpha-\lambda=-\alpha\lambda), adding (\tau_\alpha^2), subtracting (\lambda^2), and multiplying by \(\|v\|^2) gives exactly
\[
 d_S(x_\alpha)^2+\alpha\{2-\alpha(1-\kappa)\}\|x-y\|^2
 \le d_S(x)^2-\alpha\lambda\|v\|^2H'_-(\lambda).
\]
This is a valid one-step inequality, but it is not by itself a convergence theorem. The right-hand slope term must be controlled uniformly. Also, the curvature assumption is only needed on the relevant segment; a global bound must be stated separately.

At \(\alpha=2\), the coefficient is (4\kappa), but the right side is still (d_S(x)^2-2\lambda\|v\|^2H'_-(\lambda)). If (H'_-(\lambda)) is negative, the claimed dissipation can be overwhelmed. Therefore “\(\kappa>0\) permits reflection” is only a geometric statement until a slope lower bound is imposed.

## 2. Correct combination with a slope/comonotonicity bound
If one has the pointwise estimate (H'_-(\lambda)\ge 2\bar\eta), then
\[
 d_S(x_\alpha)^2+\alpha\left[2-\alpha(1-\kappa)+\frac{2\bar\eta}{\lambda}\right]\|x-y\|^2\le d_S(x)^2.
\]
Thus a sufficient strict-dissipation range is
\[
 0<\alpha<\frac{2+2\bar\eta/\lambda}{1-\kappa}
\]
when (\kappa<1), with the obvious separate interpretation when \(\kappa=1\). This formula is conditional on the exact normalization of \(\bar\eta\). If the literature uses a weak-Minty inequality involving \(\|y-p\|^2\), it cannot be substituted into this display without a conversion argument.

For reflection, the same calculation yields a sufficient local condition
\[
 4\kappa-\frac{4\rho}{\lambda}>0
\]
from (H'_-(\lambda)\ge-2\rho), i.e. \(\lambda\kappa>\rho\). This is for one reflected resolvent. It does not automatically imply convergence of PRS or DRS compositions, where two different graph points and an angle/cross-term must be controlled.

## 3. Explicit non-cocoercive example with \(\alpha>2\)
Take (S=\mathbb R\times\{0\}\) and
\[
 F(u,n)=(c n,d n),\qquad d>0,\ c\ne0.
\]
For (y=(u,n)), (v=F(y)),
\[
 q(\tau)=\frac{(1+d\tau)^2}{c^2+d^2},\qquad
 H(\tau)=\frac{1+2d\tau-c^2\tau^2}{c^2+d^2},
\]
so (H''=-2c^2/(c^2+d^2)) and \(\kappa=c^2/(c^2+d^2)>0\). The PPA resolvent is single-valued because
\[
 x_n=(1+\lambda d)y_n,\qquad x_u=y_u+\lambda c y_n.
\]
The relaxed step satisfies
\[
 x_n^+=\left(1-\frac{\alpha\lambda d}{1+\lambda d}\right)x_n,\qquad
 x_u^+=x_u-\frac{\alpha\lambda c}{1+\lambda d}x_n.
\]
Therefore (d_S(x^+)=|1-\alpha\lambda d/(1+\lambda d)|d_S(x)), and the exact range is
\[
0<\alpha<2\frac{1+\lambda d}{\lambda d}.
\]
For \(\lambda d=1\), this is (0<\alpha<4), so every \(\alpha\in(2,4)\) converges in distance to the nonisolated solution line. The operator is not monotone for (c\ne0): for (z=(u,n)), \(\langle Fz,z\rangle=cn u+dn^2\), which is negative for suitable (u\). Hence standard monotone/cocoercive theory is unavailable. This is a clean demonstration that the profile geometry can certify overrelaxation in a nonmonotone example. It also shows why the slope cannot be omitted: at \(\lambda=1,c=10,d=1\), (H'_-(1)=2(1-100)/101<0), even though \(\kappa=100/101\) is large.

The example should be described as “outside the global cocoercive class” rather than assigned \(\bar\eta=0\) unless a paper explicitly defines a restricted weak-Minty parameter on the selected normal fibers. Under the usual global pairwise definition, no finite hypomonotonicity constant exists here.

## 4. What is and is not unified by a single profile
* A single profile controls points on one affine ray (y+\tau v). It can unify relaxed PPA, one reflected resolvent, and metric PPA provided all steps use the same graph point and the required curvature interval.
* DRS/PRS use two resolvents. Their composition involves two graph directions and a cross term. One profile per resolvent is insufficient without a coupling/angle hypothesis.
* FBS uses (y=J_{\lambda B}(x-\lambda A x)), hence the implicit graph relation is (x-\lambda A x=y+\lambda v_B), while the actual iterate is (x). The forward vector (A x) is not the same direction as (v_B). A single H-profile for (B) does not encode the mixed residual (A x+v_B\). A lifted product-space profile is possible only with additional metric and monotonicity assumptions.
* EG, FBF, and OGDA evaluate the operator at multiple points. Their directions are generally non-collinear. A one-dimensional profile cannot encode the extra evaluations or the two-step cross terms. Any claimed “complete unification” must either use a multi-profile/two-point object or impose collinearity.
* PDHG and Condat--Vũ can be represented as preconditioned splitting of a KKT operator, but only after specifying the lifted product space, preconditioner, and step-size/cocoercivity assumptions. This representation is not a consequence of the scalar H-profile alone.

## 5. Singular M warning
For (M\succeq0), define (\|z\|_M=(z^TMz)^{1/2}). If \(\|v\|_M>0\), then
\[
H^M(\tau)=\inf_{p\in S}\frac{\|y-p\|_M^2+2\tau\langle v,y-p\rangle_M}{\|v\|_M^2}
\]
is an infimum of affine functions and is concave. Thus (D_M\ge0) follows from concavity. However:

1. If (v\in\ker M), the normalization is undefined.
2. (d_{S,M}) is only a pseudodistance. Distinct points differing by a kernel vector have zero distance.
3. The profile cannot control kernel drift, so metric convergence does not imply Euclidean convergence.
4. A genuine preconditioned resolvent inequality needs the graph relation and all iterates to be interpreted in the quotient by \(\ker M\), or one must add a coercivity/closed-range condition and a separate kernel estimate.
5. The identity \(-H^{M\prime\prime}/2+q^{M\prime\prime}/2=1\) is algebraic where derivatives exist, not a curvature theorem. Lower bounds on either term require geometry of the (M)-projected set and are not automatic when (M) is singular.

A safe theorem should assume either (M\succ0), or work explicitly on (\mathcal H/\ker M\) with (S\) saturated along the kernel and (v\notin\ker M).

## 6. Referee-level bottom line
The genuinely defensible contribution is a sharp one-dimensional relaxed/reflected resolvent inequality with an explicit slope term and a local curvature interval. The stronger claim that one scalar profile already gives a full theory of PDHG, ADMM, DRS, FBS, EG, and OGDA is false without lifting or multi-point profiles. The manuscript must separate:
(i) exact identities, (ii) one-step profile consequences, (iii) algorithm-specific embeddings, and (iv) genuine new convergence results.

## 7. Additional preconditioned-PPA caveat
For a singular preconditioner the usual relation (x-y=\lambda M^{-1}v) is not an ambient vector identity. A preconditioned inclusion has (M(x-y)\in\lambda F(y)), and the displacement is determined only modulo \(\ker M\). Therefore the profile (H^M_{y,v}(\tau)) along (y+\tau v) corresponds to an actual algorithmic ray only after specifying whether (v) denotes the displacement, an (M)-dual residual, or a representative in \(\operatorname{ran}M\). This identification is automatic for (M\succ0), but must be an explicit assumption in the semidefinite case.

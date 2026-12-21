# Task 1: exact distance-profile calculations for relaxed PPA and reflection

## 1. Standing notation and the strong-concavity calculation

Let (S\subset\mathbb R^n) be nonempty and closed, (y\in\mathbb R^n), and (v\ne0). Put
\[
 q(\tau)=\frac{d_S(y+\tau v)^2}{\|v\|^2},\qquad H(\tau)=q(\tau)-\tau^2.
\]
For a PPA graph point (x=y+\lambda v), let (m=H'_-(\lambda)). Assume that on the interval joining (\tau\) and \(\lambda\), (H) is (2\kappa)-strongly concave, i.e.
\[
 H(\tau)\le H(\lambda)+m(\tau-\lambda)-\kappa(\tau-\lambda)^2,
 \qquad 0\le\kappa\le1.
\]
This is the only curvature assumption needed below. It is equivalent to (H''\le -2\kappa) a.e. when the second derivative exists. Since (q=H+\tau^2), the identity (q''/2+(-H'')/2=1) gives the corresponding normal/tangential split. In an affine-subspace example, (kappa) is exactly the squared fraction of (v) in the tangent space.

For the relaxed step (x^+=y+(1-\alpha)\lambda v), set (\tau=(1-\alpha)\lambda). Then (\tau-\lambda=-\alpha\lambda), and hence
\[
\begin{aligned}
q(\tau)
&=H(\tau)+\tau^2\\
&\le H(\lambda)-\alpha\lambda m-\kappa\alpha^2\lambda^2+(1-\alpha)^2\lambda^2\\
&=q(\lambda)-\alpha\bigl(2-\alpha(1-\kappa)\bigr)\lambda^2-\alpha\lambda m.
\end{aligned}
\]
Multiplying by \(\|v\|^2\) gives the exact profile inequality
\[
 d_S(x^+)^2+\alpha\bigl(2-\alpha(1-\kappa)\bigr)\|x-y\|^2
\le d_S(x)^2-\alpha\lambda\|v\|^2m. \tag{P}
\]
No monotonicity assumption on (F) was used in this derivation.

The geometric coefficient is positive for
\[
0<\alpha<\frac{2}{1-\kappa}\quad(\kappa<1),
\]
and for every (\alpha>0) when (\kappa=1). At (\alpha=2), (x^+=2y-x=R_{\lambda F}x), and (P) becomes
\[
 d_S(R_{\lambda F}x)^2+4\kappa\|x-y\|^2
\le d_S(x)^2-2\lambda\|v\|^2m. \tag{R}
\]
Thus the (4\kappa) term is a direct consequence of the distance geometry. It is not a consequence of cocoercivity.

## 2. How a comonotonicity bound enters, and its exact limitation

If (F) is (\eta)-comonotone in the usual graph sense,
\[
\langle v-w,y-z\rangle\ge \eta\|v-w\|^2,
\]
and (p\in S) with (0\in F(p)), then the affine-envelope formula for (H) gives, whenever a projection (p_x\in P_S(x)) realizes the left derivative,
\[
 m=\frac{2\langle v,y-p_x\rangle}{\|v\|^2}\ge 2\eta
\]
only if the comonotonicity inequality is valid for that same pair ((y,v),(p_x,0)). For a convex (S), (p_x) is unique and this statement is literal. Substituting (m\ge2\eta) into (P) yields
\[
 d_S(x^+)^2
\le d_S(x)^2-
\alpha\lambda\|v\|^2\bigl((2-\alpha(1-\kappa))\lambda+2\eta\bigr). \tag{C}
\]
Consequently a sufficient profile/comonotonicity range is
\[
0<\alpha<\frac{2+2\eta/\lambda}{1-\kappa}
\]
provided the numerator is positive. This formula is dimensionally correct only when (\eta) is expressed in the same units as the resolvent step (\lambda). The often-quoted (2(1+\bar\eta)) is the normalized case \(\lambda=1), or the convention in which the comonotonicity parameter is already divided by \(\lambda).

This is not an automatic “sum” of two independent benefits. The profile inequality uses the slope at the projection point of (x), while a weak Minty condition may use a different solution anchor. If the available condition is only
\[
\langle v,y-p\rangle\ge -\rho\|v\|^2
\]
for some (possibly non-nearest) (p\in S), then (m\ge-2\rho) does not follow without an additional anchor/projection compatibility assumption. Under that compatibility, (C) holds with (\eta=-\rho), and the alpha range is
\[
0<\alpha<\frac{2-2\rho/\lambda}{1-\kappa}.
\]
For a primal hypomonotonicity condition (\langle v-w,y-z\rangle\ge-\rho\|y-z\|^2), no constant lower bound on (m) follows directly because the right-hand side involves \(\|y-p_x\|^2\), not \(\|v\|^2\). One must add a local residual/metric-subregularity estimate or keep the state-dependent term.

## 3. Explicit nonisolated-solution example with \(\eta=0\), \(\kappa>0\), and \(\alpha>2\)

Let
\[
S=\mathbb R\times\{0\},\qquad F(u,n)=n(a,b),
\]
where (a\ne0) and (b>0). Then (S=F^{-1}(0)), and for (y=(u,n)),
\[
v=(an,bn),\qquad \|v\|^2=(a^2+b^2)n^2.
\]
The natural solution anchor (p_0=(u,0)\in S) satisfies
\[
\langle v,y-p_0\rangle=bn^2\ge0.
\]
Thus the weak-Minty/comonotone-with-respect-to-this-anchor parameter is (\eta=0), even though the full graph is not cocoercive: taking two points with arbitrary tangential difference makes any inequality \(\langle\Delta v,\Delta y\rangle\ge \bar\eta\|\Delta v\|^2\) fail for every finite \(\bar\eta\) when (a\ne0).

For this pair,
\[
q(\tau)=\frac{(1+b\tau)^2}{a^2+b^2},
\quad
H(\tau)=\frac{1+2b\tau-a^2\tau^2}{a^2+b^2},
\quad
\kappa=\frac{a^2}{a^2+b^2},
\]
and
\[
m=H'(\lambda)=\frac{2(b-a^2\lambda)}{a^2+b^2}.
\]
Choose (a=b=1) and (\lambda=1/4). Then \(\kappa=1/2), (m=3/4>0), and (P) allows every (0<\alpha<4), including (\alpha=3>2). The resolvent is single-valued because
\[
x=y+\lambda F(y)=(u+\lambda n,n+\lambda n),
\]
so (y_n=x_n/(1+\lambda)). The relaxed normal coordinate is
\[
x^+_n=\frac{1+(1-\alpha)\lambda}{1+\lambda},x_n.
\]
At (\alpha=3), this factor is \((1-1/2)/(5/4)=2/5), so (d_S(x^+)=(2/5)d_S(x)) exactly. The tangential coordinate changes but is irrelevant to distance to (S). Classical positive-cocoercivity results cannot certify this example through a global cocoercivity constant, while the profile calculation does certify it.

The example also identifies the mechanism cleanly: the output has a tangential component (an), and the line (S) makes that component contribute to (\kappa). The solution set is nonisolated, and no hidden strong monotonicity is present.

## 4. Reflection and the local PRS/DRS implication

Equation (R) gives a direct local condition for distance decrease of a single reflected resolvent:
\[
H'_-(\lambda)\ge -2\kappa\lambda
\quad\Longrightarrow\quad
 d_S(R_{\lambda F}x)^2\le d_S(x)^2.
\]
If the inequality is strict by a margin (\delta>0), then
\[
 d_S(R_{\lambda F}x)^2+4\kappa\|x-y\|^2
\le d_S(x)^2-2\lambda\|v\|^2\bigl(m+2\kappa\lambda\bigr),
\]
which supplies a local quasi-Fejer decrease once the last term is bounded below by a residual estimate. With a weak-Minty slope bound (m\ge-2\rho), the sufficient condition is (\rho\le\kappa\lambda), and strict local decrease follows when (\rho<\kappa\lambda) and (v\ne0).

This statement is about one reflected resolvent. It does not by itself prove convergence of Douglas--Rachford or Peaceman--Rachford compositions. For DRS, the two reflected resolvents act on different intermediate points and generally have different solution sets/profiles. A composition theorem needs an additional compatibility assumption (common fixed-point set, controlled change of metric/profile between the two legs, or a Lyapunov function for the product map). Without that assumption, applying (R) to each factor does not telescope. Therefore the safe claim is a local sufficient condition for a single PRS/reflected-resolvent leg, and a building block for DRS/PRS under a separate composition estimate.

## 5. Sharpness and scope

For an affine subspace (S), the curvature coefficient is exact. If (v=v_T+v_N) with (v_T\in T_S), (v_N\perp T_S), then
\[
q(\tau)=\frac{\|r+\tau v_N\|^2}{\|v\|^2},
\quad H''(\tau)=-2\frac{\|v_T\|^2}{\|v\|^2},
\quad \kappa=\frac{\|v_T\|^2}{\|v\|^2}.
\]
Thus the factor (2/(1-\kappa)) cannot be improved using only the lower bound (H''\le-2\kappa). Any stronger alpha range must use additional operator information through the slope (m), a residual bound, or a composition structure.

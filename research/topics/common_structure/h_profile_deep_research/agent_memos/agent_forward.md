# Explicit and forward algorithms: what one distance profile can and cannot represent

## 1. Sign convention and the explicit step

Let (v
eq0) and define
\[
q(\tau)=\frac{d_S(y+\tau v)^2}{\|v\|^2},\qquad H(\tau)=q(\tau)-\tau^2.
\]
For a forward step (z=y-\gamma v), the relevant point of the same line is
\[
 z=y+\tau v\quad\text{with }\tau=-\gamma.
\]
Thus the forward step is not the PPA point (y+\lambda v) at positive τ. It is the value (q(-\gamma)), and the PPA energy identity at τ=λ cannot simply be reused.

For every closed set (S),
\[
H(\tau)=\inf_{p\in S}\frac{\|y-p\|^2+2\tau\langle v,y-p\rangle}{\|v\|^2}
\]
is concave. This only gives a one-sided (upper) affine support estimate. It does not imply convexity of (q=H+\tau^2). For a nonempty closed convex (S), (q) is convex and (2)-smooth along the line, i.e. (0\le q''\le2) a.e. where the derivative exists. If (p=P_S(y)) is unique,
\[
q'(0)=\frac{2\langle v,y-p\rangle}{\|v\|^2}.
\]
The (2)-smooth upper bound gives, for any γ≥0,
\[
q(-\gamma)\le q(0)-\gamma q'(0)+\gamma^2.
\]
Consequently, a strict distance decrease from this estimate requires a positive directional margin, for example (q'(0)>\gamma). A metric-subregularity bound on (H(0)) alone does not supply this margin. In particular, a forward step has a different sign obstruction from a proximal step.

If (S) is a linear subspace and (v=v_T+v_N) is its tangential/normal decomposition, then
\[
q(\tau)=\frac{\|y_N+\tau v_N\|^2}{\|v\|^2},
\quad q'(0)=\frac{2\langle y_N,v_N\rangle}{\|v\|^2},
\quad q''=2\frac{\|v_N\|^2}{\|v\|^2}.
\]
The tangential part is invisible to distance reduction. A forward step can therefore move arbitrarily far along (S) while the profile remains unchanged. This is a basic reason why H cannot by itself control algorithmic stability or objective decrease.

## 2. Gradient descent and explicit monotone operators

For (F=\nabla f), (S=\operatorname{argmin}f), gradient descent is (z=y-\gamma\nabla f(y)). It is represented by the profile at τ=−γ, but only after choosing (v=\nabla f(y)). The profile provides a geometric distance estimate, not the usual function-value descent inequality
\[
f(y-\gamma\nabla f(y))\le f(y)-\gamma(1-L\gamma/2)\|\nabla f(y)\|^2,
\]
which uses Lipschitz continuity of the gradient (the descent lemma). There is no implication from a bound on (H(0)) or (H'_{-}(\lambda)) to this objective inequality.

For a monotone (F) with zero set (S),
\(\langle F(y),y-p\rangle\ge0\) for every (p\in S). This gives (q'(0)\ge0) whenever the projection is unique, but the upper estimate above still requires a quantitative lower bound on (q'(0)) relative to γ for a strict decrease. A purely monotone, un-Lipschitz forward method can diverge. Example on \(\mathbb R\): (F(t)=t^3) is monotone and has (S=\{0\}), but (y^+=y-\gamma y^3=y(1-\gamma y^2)) is expansive whenever \(\gamma y^2>2\). Thus the H-profile does not replace a Lipschitz/cocoercivity assumption for explicit steps.

**Conclusion:** gradient/explicit forward steps are representable at one profile point (τ=−γ), but no new nonmonotone linear-convergence theorem follows from the H geometry alone. Label: **[can be represented, with an essential forward-step obstruction]**.

## 3. Forward--backward splitting (proximal gradient)

For (0\in A x+B x), the standard FBS iteration is
\[
z_k=J_{\gamma A}(x_k-\gamma Bx_k),\qquad x_{k+1}=z_k.
\]
The resolvent relation gives
\[
\frac{x_k-\gamma Bx_k-z_k}{\gamma}\in A z_k.
\]
Hence the natural residual of the full inclusion at (z_k) is
\[
v_k=\frac{x_k-z_k}{\gamma}-Bx_k\in A z_k+Bz_k+\bigl(Bz_k-Bx_k\bigr).
\]
Unless (B x_k=B z_k), (v_k\notin (A+B)(z_k)). Therefore ((z_k,v_k)) is generally not a graph point of the target operator and (H_{z_k,v_k}) for (A+B) is not defined in the required sense. One can write an inexact graph relation with error
\[
e_k=Bx_k-Bz_k,
\qquad v_k-e_k\in(A+B)(z_k),
\]
but then the profile inequalities acquire error terms involving \(\langle e_k,z_k-p\rangle\). Controlling them requires a Lipschitz or cocoercivity bound on (B), a relative-error condition, or a metric in which the forward map is averaged.

The classical FBS convergence theorem under maximal monotonicity of (A) and β-cocoercivity of (B) uses (0<\gamma<2\beta) and averagedness of (J_{\gamma A}(I-\gamma B)). This is a forward-backward operator-theoretic condition, not a consequence of one distance profile. Under merely hypomonotone/submonotone (A+B), the residual error above is not controlled by (H_{z_k,v_k}) alone.

**Conclusion:** H can represent the backward resolvent part and the forward correction separately, but not the composite FBS graph point without an extra error channel. Label: **[essential obstacle for a single H; an enlarged two-point/error profile would be needed]**.

## 4. Extragradient and Tseng forward--backward--forward

For a variational inequality with operator (F), the extragradient method is
\[
y_k=x_k-\gamma F(x_k),\qquad x_{k+1}=x_k-\gamma F(y_k).
\]
There are two operator values (F(x_k)) and (F(y_k)). Relative to the profile based at (y_k) with (v=F(y_k)), the update is
\[
x_{k+1}=y_k+\gamma\bigl(F(x_k)-F(y_k)\bigr),
\]
which is not a point (y_k+\tau F(y_k)) on the profile line unless (F(x_k)) is collinear with (F(y_k)). Relative to the profile based at (x_k), the second value also does not lie on the same line. A single H therefore loses the secant direction that is central to EG.

Tseng's FBF method is
\[
y_k=x_k-\gamma F(x_k),\qquad x_{k+1}=y_k+\gamma\bigl(F(x_k)-F(y_k)\bigr).
\]
The same two-vector obstruction is exact. Its convergence proof uses a Lipschitz bound on (F) and a three-point/quasi-Fejér inequality, which cannot be reconstructed from (H_{x_k,F(x_k)}) or (H_{y_k,F(y_k)}) separately. One would need a two-direction profile
\[
(\tau,\sigma)\mapsto d_S\bigl(y+\tau F(y)+\sigma(F(x)-F(y))\bigr)^2
\]
or an enlarged product-space operator whose state contains both evaluations.

**Conclusion:** no single-profile theorem covers EG/FBF in general. Label: **[essential obstacle]**.

## 5. OGDA and history-dependent schemes

A standard OGDA update is
\[
x_{k+1}=x_k-2\gamma F(x_k)+\gamma F(x_{k-1}).
\]
It depends on two iterates and two directions. Even if (S) is a linear subspace, the update generally lies in the affine plane generated by (F(x_k)) and (F(x_{k-1})), not on one profile line. The state-space lifting \(X_k=(x_k,x_{k-1})\) converts OGDA into a one-step method, but the lifted solution set and lifted operator are different objects. A profile in the original space cannot encode the momentum term.

The same issue applies to heavy-ball and inertial proximal methods. A profile can be applied to the lifted product-space iteration only after proving that the lifted map has the required graph relation and metric regularity. This is an additional theorem, not a formal corollary of the original H profile.

**Conclusion:** **[essential obstacle]** for a one-profile claim; a product-space/profile generalization is a separate research problem.

## 6. Literature that is safe to cite for these distinctions

- H. H. Bauschke and P. L. Combettes, *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*, 2nd ed., Springer, 2017. Forward--backward splitting and cocoercive forward maps are treated through averaged operators and resolvents.
- P. L. Combettes and V. R. Wajs, “Signal recovery by proximal forward-backward splitting,” *Multiscale Modeling & Simulation* 4 (2005), 1168--1200. Classical FBS convergence under cocoercive/Lipschitz forward terms.
- P. L. Lions and B. Mercier, “Splitting algorithms for the sum of two nonlinear operators,” *SIAM Journal on Numerical Analysis* 16 (1979), 964--979. Douglas--Rachford splitting for maximal monotone operators.
- P. L. Combettes, “Solving monotone inclusions and convex optimization problems,” *IEEE Journal of Selected Topics in Signal Processing* 1 (2007), 459--475. Proximal splitting framework.
- G. M. Korpelevich, “The extragradient method for finding saddle points and other problems,” *Ekonomika i Matematicheskie Metody* 12 (1976), 747--756. Original extragradient method.
- P. Tseng, “A modified forward-backward splitting method for maximal monotone mappings,” *SIAM Journal on Control and Optimization* 38 (2000), 431--446. Forward--backward--forward splitting under Lipschitz/monotonicity assumptions.
- A. Mokhtari, A. Ozdaglar, and A. Jadbabaie, “A Proximal Point Approach to Approximately Solving Saddle-Point Problems,” *SIAM Journal on Optimization* 29 (2019), 2509--2531. Illustrates that saddle-point/optimistic schemes require a two-sided state or regularity mechanism beyond a one-step distance profile.

The list above deliberately does not claim that any of these works proves a new H-profile theorem. Their role is to identify the assumptions that a single-profile reduction would have to reproduce: cocoercivity/Lipschitzness for explicit steps, and two-evaluation/state lifting for EG/FBF/OGDA.

## 7. Overall label table

| Algorithm | Profile relation | Main missing datum | Verdict |
|---|---|---|---|
| Explicit gradient/forward | (z=y-\gamma v), τ=−γ | directional lower bound and objective smoothness | **Representable at one point, but no automatic new theorem** |
| FBS / proximal gradient | resolvent part only; full residual has error (B x-B z) | forward error/cocoercivity | **[essential obstacle]** |
| EG | two values (F(x),F(y)) | secant direction | **[essential obstacle]** |
| Tseng FBF | two values and correction | secant/Lipschitz control | **[essential obstacle]** |
| OGDA/inertial | history and two directions | lifted state dynamics | **[essential obstacle]** |

The strongest honest unification claim is therefore narrower than “one H curve eats all algorithms”: the profile gives a common geometric language for implicit resolvent steps and for a single explicit line step. Algorithms whose update contains multiple operator evaluations or memory require a higher-dimensional/profile-on-product-space extension, and there is a genuine algebraic obstruction to reducing them to the original one-variable H.

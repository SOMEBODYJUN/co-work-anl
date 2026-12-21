# Literature memo: relaxed PPA, weak Minty, semidefinite PPPA, and reflections

## Verified sources and exact statements

1. **Eckstein & Bertsekas (1992)**, *On the Douglas--Rachford splitting method and the proximal point algorithm for maximal monotone operators*, Mathematical Programming 55, 293--318, DOI 10.1007/BF01581204. The generalized/inexact PPA uses
\[
z^{k+1}=(1-\rho_k)z^k+\rho_k w^k,
\quad \|w^k-J_{c_kT}z^k\|\le \varepsilon_k,
\]
with maximal monotone T, summable errors, and relaxation bounded away from 0 and 2 (the exact standard condition is \(0<\inf_k\rho_k\le\sup_k\rho_k<2\)). It does **not** establish \(\rho>2\) for general maximal monotone operators. The paper interprets DRS as PPA on a splitting operator and derives generalized ADMM. MIT author PDF explicitly states the interval \((0,2)\).

2. **Combettes & Pennanen (2004)**, *Proximal Methods for Cohypomonotone Operators*, SIAM Journal on Control and Optimization 43(2), 731--742, DOI 10.1137/S0363012903427336. Their Algorithm 1.1 is an inexact relaxed proximal iteration. For a \(\rho_i\)-cohypomonotone operator, Theorem 3.1 assumes \(\inf_n(\gamma_n-\rho_{i(n)})>0\) and
\[
\varepsilon\le \frac{\lambda_n}{1-\rho_{i(n)}/\gamma_n}\le 2-\varepsilon.
\]
Thus the effective relaxation parameter is \(\mu_n=\lambda_n/(1-\rho/\gamma_n)\in[\varepsilon,2-\varepsilon]\), i.e. \(\lambda_n<2(1-\rho/\gamma_n)\). Their Lemma 2.4 rewrites a relaxed resolvent of A as a resolvent of \((A^{-1}+\rho I)^{-1}\). This is a **local weak-convergence** result under cohypomonotonicity, with errors and common-zero sweep; the source does not claim arbitrary \(\lambda>2\) under mere monotonicity.

3. **Pennanen & Combettes (2004)**, *Proximal methods for locally cohypomonotone operators*, SIAM J. Control Optim. (the PDF above is the same paper under the title used in the journal record). The local nature and the scaling above are central. The condition is governed by the operator-side parameter \(\rho\), not by curvature of the zero set.

4. **Bredies, Chenchene, Lorenz & Naldi (2022)**, *Degenerate Preconditioned Proximal Point Algorithms*, SIAM Journal on Optimization 32(3), 2376--2401, DOI 10.1137/21M1448112, arXiv:2109.11481. They analyze \(u^{k+1}=u^k+\theta_k(J_{M^{-1}A}u^k-u^k)\) for a positive-semidefinite (possibly singular) preconditioner, with \(\theta_k\in(0,2]\) and \(\sum_k\theta_k(2-\theta_k)=\infty\) in the standard Fejér proof. The paper explicitly treats Chambolle--Pock, forward Douglas--Rachford and Peaceman--Rachford through a degenerate preconditioned PPA. It does not provide a generic \(\theta>2\) range under mere monotonicity.

5. **Lorenz, Marquardt & Naldi (2023)**, *The Degenerate Variable Metric Proximal Point Algorithm and Adaptive Stepsizes for Primal-Dual Douglas--Rachford*, arXiv:2302.13128. It extends the singular-preconditioner framework to variable metrics and adaptive stepsizes, proving weak convergence. This is still a quasi-Fejér/averaged-operator framework and does not produce a general curvature-based overrelaxation beyond 2.

6. **Evens, Pas, Latafat & Patrinos (2025)**, *Convergence of the preconditioned proximal point method and Douglas--Rachford splitting in the absence of monotonicity*, Mathematical Programming 214 (2025), DOI 10.1007/s10107-024-02182-0, arXiv:2305.03605v2. This is the closest current comparison. For PPPA
\[
\bar z^k\in(P+T)^{-1}Pz^k,\qquad z^{k+1}=z^k+\lambda_k(\bar z^k-z^k),
\]
with \(P\succeq0\), they assume an oblique weak Minty condition
\[
\langle v,z-z^\star\rangle\ge \langle v,Vv\rangle
\]
for \((z,v)\in\operatorname{gph}T\), a symmetric possibly indefinite V, plus full-domain/outer-semicontinuity and a preconditioner compatibility condition. Define
\[
\alpha_k=1+\frac{\langle P(z^k-\bar z^k),V P(z^k-\bar z^k)\rangle}{\langle z^k-\bar z^k,P(z^k-\bar z^k)\rangle}.
\]
Their Theorem 2.4 gives convergence when
\[
\lambda_k\in(0,2\alpha_k),\qquad \liminf_k\lambda_k(2\alpha_k-\lambda_k)>0.
\]
For \(V=\rho I\) and \(P=\gamma^{-1}I\), Corollary 2.5 gives
\[
\lambda_k\in(0,2(1+\rho/\gamma)),
\quad \liminf_k\lambda_k(2(1+\rho/\gamma)-\lambda_k)>0,
\]
assuming \(\gamma>[-\rho]_+\). Their Theorem 2.4(iv) gives the residual bound \(\min_{k\le N}q_P(z^k-\bar z^k)\le q_P(z^0-z^\star)/((N+1)\kappa)\) when \(\lambda_k(2\alpha_k-\lambda_k)\ge\kappa>0\). For DRS they use a primal-dual PPPA with a PSD preconditioner and allow nonmonotone sums. This is a genuine operator-side enlargement beyond 2, but the enlargement is controlled by V/comonotonicity, not zero-set curvature.

7. **Choudhury, Gorbunov & Loizou (NeurIPS 2023)**, *Single-Call Stochastic Extragradient Methods for Structured Non-Monotone Variational Inequalities: Improved Analysis under Weaker Conditions*, arXiv:2302.14043, DOI 10.52202/075280-2833. Gives stochastic SPEG/SOG guarantees under quasi-strong monotonicity and weak Minty VI, with expected residual conditions. This is not a relaxed PPA theorem and should not be cited as one.

8. **Pethick, Fercoq, Latafat, Patrinos & Cevher (ICLR 2023)**, *Solving stochastic weak Minty variational inequalities without increasing batch size*, arXiv:2302.09029. Gives almost-sure convergence for stochastic extragradient-type methods under weak MVI, with two stepsizes and a fixed first stepsize. Again, this is an EG-type result, not a proof of over-relaxed PPA beyond 2.

9. **Alacaoglu, Böhm & Malitsky (JMLR 24, 2023)**, *Beyond the Golden Ratio for Variational Inequality Algorithms*. Establishes adaptive golden-ratio/Popov/reflected-gradient equivalences and extensions to weak Minty problems. It concerns reflected/forward methods, not the exact PPA relaxation range.

10. **Luke & Tam (Mathematics of Operations Research, 2025)**, *Generalized Monotonicity and the Proximal Point Algorithm*, DOI 10.1287/moor.2025.0863. Their central result uses metric subregularity plus a quantified submonotonicity property to obtain local linear convergence of PPA. This is the closest ``metric subregularity + weakened monotonicity'' comparison, but it studies the standard PPA step and does not claim a universal \(\alpha>2\) relaxation interval.

11. **Spingarn (1982)**, *Submonotone mappings and the proximal point algorithm*, Numerical Functional Analysis and Optimization 4, 123--150, DOI 10.1080/01630568208816109. Extends PPA from maximal monotonicity to maximal strict hypomonotonicity. No generic over-relaxation beyond 2 is obtained.

12. **Pennanen (2002)**, *Local convergence of the proximal point algorithm and multiplier methods without monotonicity*, Mathematics of Operations Research 27, 170--191. This is cited in Combettes--Pennanen as the local nonmonotone PPA precursor. It uses local regularity/hypomonotonicity style assumptions, not zero-set curvature.

13. **Iusem, Pennanen & Svaiter (2003)**, *Inexact variants of the proximal point algorithm without monotonicity*, SIAM Journal on Optimization 13, 1080--1097. It handles inexact nonmonotone PPA under relative-error conditions. It is a genuine nonmonotone PPA reference, but no curvature-driven \(\alpha>2\) theorem.

14. **Wang, Ma, Yang & Zhou (2024)**, *Relaxed Proximal Point Algorithm: Tight Complexity Bounds and Acceleration without Momentum*, Optimization Online, arXiv/working paper. For convex nonsmooth minimization, it studies constant \(\alpha\in(0,\sqrt2]\), dynamic and silver schedules, with tight nonergodic rates and accelerated schedules. This is a complexity paper for convex optimization, not an operator-theoretic \(\alpha>2\) result.

## What the H-profile comparison can and cannot claim

For \(x=y+\lambda v\), \(x^+=y+(1-\alpha)\lambda v\), let \(H=q-\tau^2\). If \(-H''/2\ge\kappa\) on the segment between \((1-\alpha)\lambda\) and \(\lambda\), strong concavity gives directly
\[
q((1-\alpha)\lambda)\le q(\lambda)-\alpha\lambda H'_{-}(\lambda)-\alpha\bigl(2-\alpha(1-\kappa)\bigr)\lambda^2.
\]
Multiplication by \(\|v\|^2\) yields exactly the proposed energy inequality. At \(\alpha=2\), the coefficient is \(4\kappa\), so the profile gives a nonnegative dissipative term whenever \(\kappa>0\).

However, this geometric curvature does not automatically replace an operator-side Minty/comonotonicity assumption. It is a one-step inequality tied to a particular graph ray and to a selected zero set. To obtain global convergence, one still needs: resolvent existence/single-valuedness, a uniform curvature bound along all iterates, a common zero anchor, and a mechanism controlling tangential drift or selecting one zero. Existing oblique weak-Minty PPPA already has a different adaptive threshold \(2\alpha_k\), with \(\alpha_k\) a Rayleigh quotient in the operator-side matrix V. A combined theorem would need both inequalities and would naturally use the minimum of the geometric and operator-side one-step budgets; no source found proves such a combined bound.

## Important obstruction to the requested \(\bar\eta=0\), non-isolated line example

If \(S\) contains an unbounded affine line and T is globally monotone, then for every \((y,v)\in\operatorname{gph}T\) and every zero \(s\in S\), monotonicity with \((s,0)\) gives \(\langle y-s,v\rangle\ge0\). Varying s along the line forces the component of v tangent to the line to be zero. Therefore the profile curvature fraction \(\kappa\) coming from a tangential component cannot be positive in that global monotone/line setting. The same issue applies to a global weak-Minty inequality with a constant finite right-hand side when the zero set is an unbounded line: varying the line coordinate forces the tangent component to vanish. Thus a claimed example with an unbounded non-isolated solution line, global \(\bar\eta=0\) monotonicity/comonotonicity, and \(\kappa>0\) is structurally impossible unless one restricts the graph/domain, uses a bounded/non-affine zero set, or weakens the comparison to a local/subset condition. This should be stated as a limitation, not hidden.

## Reflection / PRS consequence

The H-profile inequality at \(\alpha=2\) is a valid one-step estimate. It does **not** by itself imply convergence of Douglas--Rachford or Peaceman--Rachford in a nonmonotone splitting. For DRS/PRS one needs the lifting to a (possibly preconditioned) PPPA and a global condition guaranteeing that the associated profile/halfspace inequality holds on the shadow sequence. The 2025 Evens--Pas--Latafat--Patrinos paper is currently the closest result: it proves relaxed DRS convergence from oblique weak-Minty/semimonotone assumptions with PSD preconditioners. A local H-curvature condition could at most be proposed as an additional sufficient condition after proving invariance of the local neighborhood and compatibility with the primal-dual lifting.

## Key URLs used for verification

- Eckstein--Bertsekas author PDF: https://web.mit.edu/dimitrib/www/Eckstein_Bertsekas_D-R.pdf
- Combettes--Pennanen PDF: https://nms.kcl.ac.uk/teemu.pennanen/cohSICON.pdf
- Bredies--Chenchene--Lorenz--Naldi: https://arxiv.org/abs/2109.11481 and DOI https://doi.org/10.1137/21M1448112
- Evens--Pas--Latafat--Patrinos preprint: https://arxiv.org/abs/2305.03605 and DOI https://doi.org/10.1007/s10107-024-02182-0
- Luke--Tam MOR article: https://doi.org/10.1287/moor.2025.0863
- Spingarn: https://doi.org/10.1080/01630568208816109
- NeurIPS weak-Minty SPEG/SOG: https://arxiv.org/abs/2302.14043
- ICLR stochastic weak-Minty: https://arxiv.org/abs/2302.09029
- Alacaoglu--Böhm--Malitsky JMLR: https://www.jmlr.org/papers/v24/22-1488.html

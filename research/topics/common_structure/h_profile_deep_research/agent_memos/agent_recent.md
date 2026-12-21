# Recent literature audit: metric subregularity, weak Minty, and splitting (verified 2020–2026)

This memo records only papers found through publisher/arXiv records. It distinguishes exact claims from gaps. It is not a claim that the literature search is exhaustive.

## 1. Papers directly relevant to weak Minty / nonmonotone PPA and splitting

### Evens, Pas, Latafat, Patrinos (2023), Math. Programming
**Title:** *Convergence of the Preconditioned Proximal Point Method and Douglas–Rachford Splitting in the Absence of Monotonicity*. Preprint arXiv:2305.03605; published in Mathematical Programming (2023).

The paper studies relaxed preconditioned PPA under an **oblique weak Minty** condition and a positive-semidefinite preconditioner, then transfers the result to DRS through a primal-dual reformulation. It introduces **semimonotone operators** (parameters `(mu,rho)`) and calculus rules covering hypo-/co(hypo)-monotone cases. It proves global convergence of relaxed PPPA and DRS under oblique weak Minty assumptions, including examples where the primal, dual, and primal-dual operators are not monotone. It also gives local linear convergence under metric subregularity. A key warning for the current project: its relaxation and stepsize bounds are controlled by oblique weak-Minty / semimonotonicity parameters of the operator and preconditioner, not by a curvature parameter of the solution set distance profile.

The paper's DRS section states sufficient conditions for the sum of two semimonotone operators. In the optimization example with a smooth term of convexity parameter `sigma<0`, it compares its stepsize range with prior DRS envelope results and obtains a larger interval when semimonotonicity of the nonsmooth term is available. It explicitly includes cases where the primal, dual, and primal-dual inclusions are nonmonotone.

### Evens, Latafat, Patrinos (2025), JOTA 206(1), 1–45, DOI 10.1007/s10957-025-02680-x
**Title:** *Convergence of the Chambolle–Pock Algorithm in the Absence of Monotonicity*.

The abstract and bibliographic record are verified. It analyzes Chambolle–Pock/PDHG under an **oblique weak Minty condition** on the associated primal-dual operator, and under semimonotone individual operators. It gives stepsize and relaxation ranges depending on the norm and other singular values of the linear map. In nonmonotone cases there are additional bounds on stepsizes and relaxation parameters; in strongly monotone cases the relaxation parameter may exceed the classical upper bound 2. It claims tightness through examples. This is the closest current PDHG precedent to the proposed H-profile program, but the control is through an operator-level oblique weak-Minty geometry and singular values, not the proposed distance-profile curvature `kappa`.

### Pethick, Latafat, Patrinos, Fercoq, Cevher (ICLR 2022)
**Title:** *Escaping Limit Cycles: Global Convergence for Constrained Nonconvex-Nonconcave Minimax Problems*.

The paper proposes an extragradient-type method for constrained nonconvex–nonconcave minimax problems satisfying a weak Minty variational inequality. It introduces an adaptive stepsize and proves global convergence even when standard algorithms exhibit limit cycles. The paper states that its weak-MVI parameter range is less restrictive than prior work. This is a first-order/extragradient result rather than a PPA profile result.

### Böhm (TMLR 2023; arXiv version 2022)
**Title:** *Solving Nonconvex-Nonconcave Min-Max Problems exhibiting Weak Minty Solutions*.

The paper studies a generalized OGDA under weak Minty solutions, proving a `1/k` best-iterate rate in squared operator norm, matching the contemporary EG result, and proposes adaptive EG. The assumption is weak Minty, not metric subregularity of a PPA residual and not a distance-profile curvature condition.

## 2. Metric-subregularity results for PDHG / stochastic PDHG

### Alacaoglu, Fercoq, Cevher (SIAM J. Optim. 32(2), 2022, 1288–1318, DOI 10.1137/19M1296252)
**Title:** *On the Convergence of Stochastic Primal-Dual Hybrid Gradient*.

They prove almost-sure convergence for stochastic PDHG in the convex case and linear convergence under **metric subregularity of the KKT operator**. The assumption covers strongly convex–strongly concave problems and many nonstrongly convex/nonsmooth cases, including linear programs, Lasso, and support-vector machines. The standard primal-dual stepsize rule is used. Their regularity is an error bound on the KKT mapping and does not include weak Minty/submonotonicity.

### Fercoq (Open Journal of Mathematical Optimization 4, 2023, article 6, DOI 10.5802/ojmo.26; arXiv:2206.03041)
**Title:** *Quadratic Error Bound of the Smoothed Gap and the Restarted Averaged Primal-Dual Hybrid Gradient*.

The paper introduces a quadratic error bound for a smoothed primal-dual gap and uses it to prove tighter linear-convergence rates for PDHG. Averaging and restarting improve how the regularity constant enters the rate. It is an error-bound/smoothed-gap theory, not a nonmonotone weak-Minty theory.

### Alacaoglu, Fercoq, Cevher (2023/2024 SIAM J. Optim. article record)
The same stochastic-PDHG line explicitly defines metric subregularity of the KKT operator and lists PLQ models and compact-domain conditions ensuring it. This supports the statement that metric subregularity is established for PDHG-type methods, but no source found here identifies a unifying scalar distance-profile `H` or permits overrelaxation from a solution-set curvature parameter alone.

## 3. Metric-subregularity results for ADMM / DRS

### Pan, Liu, Chen (IEEE Transactions on Automatic Control; DOI 10.1109/TAC.2022.3185178; issue publication 2023)
**Title:** *Linear Convergence of ADMM Under Metric Subregularity for Distributed Optimization*.

The authors show linear convergence of distributed ADMM by imposing metric subregularity on a mapping associated with the ADMM iteration. They explain that second-order conditions and strong convexity imply metric subregularity under reasonable smoothness assumptions, and prove nonergodic rates. This is an operator-residual error-bound result, not a weak Minty/submonotone or distance-profile result.

### Aspelmeier, Charitha, Luke (SIAM J. Imaging Sci. 9(1), 2016; DOI 10.1137/15M103580X)
**Title:** *Local Linear Convergence of the ADMM/Douglas–Rachford Algorithms without Strong Convexity and Application to Statistical Imaging*.

Older but still foundational. It uses strong metric subregularity of the DRS fixed-point mapping and coercivity at fixed points to obtain local linear convergence without strong convexity, especially for convex piecewise-linear-quadratic objectives. This is the standard regularity route for DRS/ADMM and should be cited as background, not as a 2020–2026 result.

### Evens et al. (2023) above
Their nonmonotone DRS result is the strongest directly relevant modern reference found in this search. It uses the preconditioned-PPA representation with a PSD preconditioner and oblique weak Minty conditions. The paper itself explains that metric subregularity gives local linear convergence after global convergence conditions are met.

## 4. Degenerate / PSD preconditioned PPA

### Bredies, Chenchene, Lorenz, Naldi (SIAM J. Optim. 32(3), 2022, 2376–2401, DOI 10.1137/21M1448112)
**Title:** *Degenerate Preconditioned Proximal Point Algorithms*.

They formulate a degenerate PPA with a bounded self-adjoint PSD preconditioner `M` such that `(M+T)^{-1}M` is single-valued and full-domain (admissibility). They prove weak convergence under maximal monotonicity and mild assumptions, show that degeneracy permits variable reduction, and derive Chambolle–Pock, forward Douglas–Rachford, and Peaceman–Rachford as preconditioned PPA instances. The standard relaxed dPPM uses `rho in (0,2]` (with uniform separation from 0 and 2 for weak convergence in the stated theorem). This is a direct precedent for treating `M` semidefinite, but it does not assert that a singular-M distance profile remains an ordinary Euclidean concave profile.

### Lorenz, Marquardt, Naldi (2023 preprint arXiv:2302.13128)
**Title:** *The Degenerate Variable Metric Proximal Point Algorithm and Adaptive Stepsizes for Primal-Dual Douglas–Rachford*.

They combine degenerate PPA with variable preconditioners and prove weak convergence of the variable-metric iteration and a primal-dual DRS variant. Their analysis gives a heuristic for adapting preconditioners. Again, the result is monotone-inclusion based; no weak-Minty curvature profile appears.

## 5. Extragradient and nonmonotone VI papers

### Lei, He (JOTA 188(2), 2021, 432–446, DOI 10.1007/s10957-020-01791-x)
**Title:** *An Extragradient Method for Solving Variational Inequalities without Monotonicity*.

They construct an extragradient projection method whose global convergence assumes only existence of a solution to the Minty VI, and explicitly applies to quasimonotone VIs. This is a Minty-solution condition and does not use metric subregularity of the zero set.

### Jolaoso, Aphane (Journal of Inequalities and Applications 2020, article 195)
**Title:** *Weak and Strong Convergence Bregman Extragradient Schemes for Solving Pseudo-Monotone and Non-Lipschitz Variational Inequalities*.

They use Bregman subgradient extragradient schemes with Armijo line search for pseudomonotone, possibly non-Lipschitz operators in reflexive Banach spaces, proving weak/strong convergence. This is broader than monotonicity but does not identify the `H` profile.

### Choudhury, Loizou (NeurIPS 2025)
**Title:** *Extragradient Method for `(L_0,L_1)`-Lipschitz Root-finding Problems*.

They introduce an alpha-symmetric `(L_0,L_1)`-Lipschitz condition, prove sublinear convergence for monotone and linear convergence for strongly monotone operators, and local convergence guarantees for weak Minty operators. This is a current EG reference, but it controls a Lipschitz/operator-norm condition rather than the proposed distance-profile curvature.

## 6. What these papers do and do not establish for the proposed H-profile program

1. **Already well covered:** monotone PPA/DRS/PDHG; metric-subregularity-based local linear rates for ADMM/DRS/PDHG; weak-Minty/oblique weak-Minty convergence for nonmonotone PPA, DRS, and recently PDHG; EG/OGDA weak-Minty convergence and limit-cycle avoidance.
2. **Not found in the verified search:** a theorem that uses the distance-to-solution-set profile
   `H_{y,v}(tau)=d_S(y+tau v)^2/||v||^2 - tau^2`
   and a lower curvature bound of `-H''/2` to enlarge the relaxation interval independently of comonotonicity; a theorem that simultaneously combines this solution-set curvature with an operator weak-Minty/comonotonicity slope in one sharp relaxation formula; a theorem that treats singular PSD preconditioning by simply replacing Euclidean distance by `d_{S,M}` without quotient/nondegeneracy hypotheses.
3. **Likely publication boundary:** the claim “our profile yields alpha>2 from kappa>0 even when comonotonicity is absent” can be new only if the paper proves (i) the exact profile inequality, (ii) a genuine algorithmic convergence theorem, and (iii) a counterexample showing the operator-only bounds cannot recover it. Existing Evens et al. and PDHG 2025 results are the closest competitors and must be compared explicitly.
4. **Caution:** the existence of a profile curvature bound is not automatic for an arbitrary closed nonconvex `S`; for singular `M`, a pseudometric may identify distinct points and make `d_{S,M}` zero away from `S`. Any unified theorem must state quotient-space or kernel-saturation assumptions.

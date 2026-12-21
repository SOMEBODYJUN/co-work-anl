# Independent assessment: reusable mathematical value

I read the supplied A and B texts and C TeX in full, including B's technical appendix and all C proofs. I read the supplied rubric. This assessment concerns the exact submitted packages, with prose assigned weight zero. I did not open earlier evaluations or use their scores. For A I also consulted the publisher PDF, specifically its Theorem 2 and proof on pp. 2893–2894, because the extracted text has damaged symbols. C receives credit only for the supplied distance/directional-bound source, not for any absent profile theory.

## Scores and comparative judgment

| Paper | Originality | Mathematical value | Mathematical support | Unrounded composite | Headline |
|---|---:|---:|---:|---:|---:|
| A | 61 | 62 | 66 | 62.4 | 62 |
| B | 74 | 81 | 80 | 78.0 | 78 |
| C | 68 | 70 | 67 | 68.6 | 69 |

The arithmetic is 0.4 originality + 0.4 mathematical value + 0.2 mathematical support. B provides the most reusable mathematical package: a general mechanism converting algorithmic residual estimates into point convergence rates, a route for checking the relevant second-order error bounds, and several genuine model classes. C supplies a useful, more narrowly geometric toolkit for nonmonotone PPA, with nearest-zero conditions weaker than full graph inequalities and a substantive limiting-threshold analysis. A supplies a useful operator characterization and local convergence specialization, but its analytic engine is substantially inherited and its demonstrated uses are narrower. Neither venue nor industrial experimentation enters these judgments.

## A: useful operator language, specialized convergence value

The contribution to credit is the organized study of the graph inequality

\[
\langle u-v,u^+-v^+\rangle\ge-\tau\|(u+u^+)-(v+v^+)\|^2,
\]

its symmetry under inversion, its equivalence to a reflected-resolvent Lipschitz bound, and its combination with metric subregularity for local linear PPA convergence. The graph/resolvent correspondence is useful to another analyst: an inequality on the original operator can supply the almost firm nonexpansiveness needed by established fixed-point convergence theory. The distinction from a full hypomonotonicity assumption is real. The square-root example shows a graph condition need not imply ordinary hypomonotonicity without a Lipschitz localization.

The novelty should be measured against A's own acknowledged predecessors. A imports the almost-averaged-plus-subregularity convergence theorem from Luke et al. [26], imports the graph/resolvent equivalence in its introduction from the same source, and explicitly describes its convergence theorem as an improvement from existence of convergent sequences to every suitably localized selection relative to its earlier extended abstract. It is a substantive operator-level extension and consolidation, not a new general convergence mechanism. Bauschke–Moursi–Wang's earlier averaged-resolvent characterizations also mean that a graph/resolvent dictionary by itself does not establish major methodological priority. The exact submonotone inequality is different from their comonotonicity inequality; I am not treating it as a restatement.

The scope is finite-dimensional, fixed-step, exact, and local. Assumption 2 requires more than an error bound and a small graph violation: it includes self-mapping of D, maximal submonotonicity of the scaled operator, local coverage by the restricted resolvent, and compatibility of the constants. These are meaningful sufficient hypotheses but not automatically checkable from a generic nonconvex objective. In particular, scaling preservation is absent, as the paper itself emphasizes. Its scalar examples distinguish regularity notions; they do not establish all the main convergence hypotheses for a substantial application family. The sparse recovery modification in the conclusion is expressly proposed, so it does not count as a proved model use. The Bregman connection is useful evidence of relevance, but the supplied package does not work out that model's constants and all assumptions.

The central energy-plus-error-bound mechanism can be reconstructed. However, Theorem 2's literal same-ball self-mapping assertion is false. This objection was checked against the publisher's statement, rather than inferred from a damaged minus/equality sign. Set E=D=R², lambda=1, and

\[
 F(s,t)=(-t/5,t),\qquad J_F(s,t)=(s+t/10,t/2)=T(s,t).
\]

The zeros form the horizontal axis, and the error bound has modulus rho=1/sqrt(26/25). The reflected resolvent is `(2T-I)(s,t)=(s+t/5,0)`, with squared operator norm 26/25, giving global submonotonicity with tau=1/100. It is maximal: `I+F` is onto and any extension preserving the graph inequality would have to agree at each resolvent input, since equality of the input forces equality of the two graph points. All Assumption 2 neighborhoods can be the whole space, and tau(1+rho)²<1/2. But ||T||>1, so no ball about zero is invariant under its unique resolvent. For example T(1,1/10)=(101/100,1/20) has larger norm than (1,1/10). Rescaling a point just inside any proposed ball refutes the asserted nonempty intersection with that same ball. The orbit still converges linearly, to (s+t/5,0); a smaller starting neighborhood and a larger containing neighborhood repair the convergence formulation. This is a support deduction for a false claimed localization, not a claim that the entire operator theory or linear-convergence mechanism is false.

Thus 61/62/66 recognizes a useful specialized theorem package, an incomplete priority separation beyond its acknowledged framework, and a reconstructable mechanism with a demonstrably incorrect main localization claim.

## B: strongest reusable tool and demonstrated scope

The most valuable result is Theorem 4.4. Suppose a method supplies a surrogate step e_k, a relative error `dist(0,partial f(x^{k+1})) <= b beta(e_k)`, and `e_k <= ell dist(x^k,Xi)`. Combining these with `psi(dist(x,Xi)) <= gamma dist(0,partial f(x))` gives the distance recursion

\[
 d(x^{k+1},\Xi)\le\tau(d(x^k,\Xi)),\qquad
 \tau(t)=\psi^{-1}(\gamma b\beta(\ell t)).
\]

The trapping and summable-tail argument then turns that set-distance recursion into a rate for convergence to one point. This is a useful recipe an algorithm analyst can reuse: identify beta from the algorithm, prove the step-to-target estimate, and insert the problem's error-bound modulus. It does not require the target to consist of isolated solutions. For powers, the rate `(q+1)/p` transparently separates Hessian regularity, residual accuracy, and degeneracy. The one-dimensional proximal example proves attainability of a quadratic rate; it does not prove sharpness of every modulus and algorithm case.

The other useful bridge is Proposition 6.3 with Theorem 6.4: weak separation around a local minimum identifies the local distances to first-order stationary points, second-order stationary points, and the minimum level set. Strict saddles and KL/subanalytic information can therefore verify an error bound directed to second-order points. This is materially more useful than merely postulating an error bound at a hidden limiting set. Lemma 7.5 then verifies the algorithm-dependent surrogate estimate for regularized Newton steps; the appendix controls momentum sufficiently to retain the higher-order residual estimate.

Originality is not in inventing an arbitrary admissible-function error bound. Zheng–Zhu (2016), cited as [42], already studied generalized subregularity of multifunctions with an admissible function and supplied variational sufficient conditions. Yue–Zhou–So already proved quadratic cubic-regularization convergence under a uniform neighborhood error bound to the second-order set, including degenerate examples. Relative to those results, B combines target-set generalization, pointwise rather than uniform hypotheses, arbitrary moduli, an abstract point-rate transfer, Holder-continuous Hessians, and controlled momentum. That is enough for a supported mechanism distinction, while falling short of a major new foundational theory. I did not find a complete theorem-by-theorem separation from every abstract inexact or high-order proximal framework, so priority beyond these exact distinctions remains unverified.

The demonstrated classes are substantial and should count without industrial tests: the smooth Hadamard parametrization of Lasso, best symmetric rank-one approximation (with a simple positive largest eigenvalue for the explicit nondegeneracy route), and generalized phase retrieval. The underdetermined phase-retrieval setting assumes independent measurement vectors, hence n<=m; it is a genuinely checkable algebraic condition, but should not be mistaken for unique reconstruction up to sign. The Gaussian setting instead uses imported landscape theorems and sample-size requirements. The Hadamard example uses imported KL exponents and strict complementarity. Spectral simplicity, matrix rank, and strict complementarity are realistic conditions to test on an original finite-dimensional model. Arbitrary admissible moduli and KL exponents are less easy to compute, and the theorem only produces superlinear convergence when the modulus composition actually shrinks faster than linearly.

The global regularized subproblem is a real algorithmic cost; the result does not validate arbitrary inexact inner solves or unrestricted momentum. B assumes bounded sublevels and regularity on a surrounding convex set. Polynomiality alone supplies an exponent, not a fast enough exponent. These limitations keep the value below the 85+ category despite the range of examples.

The central abstract proof and the regularized-step estimate are sound upon direct reconstruction. There are bounded ancillary problems: Example 6.8 uses d=a_i to isolate one Hessian summand under mere linear independence, although the cross terms do not vanish; a dual direction orthogonal to the other measurement vectors repairs that argument. The stated equivalence between (6.6) and (6.7) misses the factor two in `inf_{u*v=x}(||u||²+||v||²)=2||x||_1`; the Lasso parameter/strict-complementarity transfer requires consistent normalization. Remark 4.5's automatic surrogate bound for arbitrary nonconvex proximal methods also needs qualifications: a stationary saddle need not be fixed by a globally minimizing proximal step. These issues should be corrected and limit support, but do not refute Theorem 4.4 or the central Newton convergence mechanism. I did not fully independently reprove all imported KL exponent and random-landscape theorems. The support score therefore remains 80, not in the thoroughly verified 90+ band.

## C: useful direct geometry, narrower verification and applications

The exact C package contains a meaningful refinement of the nonmonotone PPA analysis. It requires a directional inequality only against a nearest zero of the input, and uses the original minimum residual at the output. With L=ell/lambda it combines an energy bound with a diameter/triangle bound:

\[
 d(y)\le\min\{L b_\sigma,\ L\sqrt{(1+2\sigma)/(1+L^2)}\}\,d(x).
\]

Their union gives the piecewise threshold T(L), including an additional regime L<1/2. This is more than renaming A's assumptions: A uses a full two-graph-point inequality and a transferred input residual bound, whereas C allows the comparison zero to vary with the input and directly uses the output error bound. C's nearest-zero example actually fails Fejer decrease relative to some other zeros. Its ray example demonstrates the second estimate can succeed when the energy estimate alone fails. These are constructive mathematical separations, even though the examples are designed operators.

The more substantial part is the limiting-threshold analysis. For convex solution sets the projection inequality controls motion of the projected points and supplies an integrable-margin tail estimate. The low-L argument uses the geometry of a relative interior ball to force a summable distance tail. The nonconvex counterexample correctly warns that distance-to-set decrease is not point convergence, and the two-step criterion offers a repair. These ideas are potentially reusable in fixed-point or feasibility analyses. The nonlinear target inversion can also save another analyst a scalar optimization step. The proofs remain based on elementary geometry, summability, and standard continuation; that simplicity does not remove their value, but neither the inversion formulas nor Hilbert-space notation by themselves establish a major new method.

C should not claim that moving beyond full graph monotonicity is itself unprecedented. Earlier weak-Minty theory already compares graph points only with a specified subset of zeros. Evens et al. Definition 2.1 uses `<v,u-u*> >= <v,Vv>` for all u* in that subset. C differs by using a nearest zero dependent on the input and by the residual/distance profile, not merely by replacing full graph monotonicity with a zero-relative inequality. Its comparison table is too compressed to establish an exact separation from all these prior frameworks. I therefore give originality 68 rather than certify full priority.

Its formal scope is broad: Hilbert-space conditional convergence, general nonlinear residual moduli, finite-dimensional set-valued continuation, and a variable-step continuous single-valued theorem. Its practically checkable scope is smaller. A nearest-point projection and a uniform lower directional profile can be as difficult to establish as a convergence estimate; for nonconvex infinite-dimensional S, nearest points need not exist, which C correctly makes a hypothesis. The two-step inequality is strong and its verification is not developed for a named problem class. Homotopy existence requires nonempty convex values with the stated continuity plus bounds uniform over every homotopy parameter. The Holder graph proposition gives a directional profile but no worked combination proving a new model's convergence. No absent profile-characterization theory is included in this score.

The actual model classes are constructed multivalued ray/line examples, a linear rotation, and the explicit strongly coupled smooth saddle family with smallest singular value of B at least 14. The saddle assumptions can be checked from a singular-value estimate and gradient bound, so this is a genuine, useful application family. It is also already covered by a weak-Minty estimate: `<F(z),z> >= -4||z||² >= -||F(z)||²/16` using `||F(z)||>=8||z||`. Thus it demonstrates the theorem's operation, not a named model beyond previous convergence theory. No several-problem demonstration comparable to B is present.

Support is reduced by a false auxiliary finite-length theorem. Theorem `series` assumes monotonicity of Q but not of B_Phi, then substitutes `d_k <= Q^k(d_0)` into B_Phi. That substitution is invalid and the statement itself admits a counterexample. On R² let S=R×{0}, R=1,

\[
 t_k=2^{-(k^2+k\sqrt2)},\quad x^k=(k,t_k),\quad Q(t)=t/2.
\]

Define B_Phi(t_k)=2, B_Phi(t)=t otherwise, and B_Phi(0)=0. Set `Phi(t)=t B_Phi(t)-B_Phi(t)^2`; its defining quadratic-root formula indeed recovers this B_Phi. Any dyadic orbit `{t/2^j}` meets at most one t_k, so the required series is finite for every t. Yet `t_{k+1}<=Q(t_k)` and `||x^{k+1}-x^k||<=2=B_Phi(t_k)`, while x^k has infinite length and diverges. Requiring B_Phi nondecreasing or using its monotone envelope would repair the criterion. This is a false ancillary theorem, not a counterexample to the valid linear core.

There is also a scope omission in Theorem `general`: its directional/residual hypotheses are imposed only at d(x)>0, but its conclusion at d(x)=0 invokes a directional bound there. Phi(0)=0 alone does not impose that missing bound or stationarity. The origin condition must be stated. The two-step proof also needs a correct a priori choice of R, since energy monotonicity does not directly ensure each distance stays below the maximum of the first two distances; a larger energy-controlled R can handle the localization. These issues explain 67 support despite useful central arguments.

## Primary-source checks and missing evidence

- A publisher PDF: https://pubsonline.informs.org/doi/pdf/10.1287/moor.2025.0863, Theorem 2 and proof on pp. 2893–2894. The same-ball claim is present in the publisher version.
- Zheng–Zhu, *Generalized Metric Subregularity and Regularity with Respect to an Admissible Function*: https://epubs.siam.org/doi/10.1137/15M1016345. The public abstract establishes the existing admissible-function notion; full theorem-level comparison was unavailable there.
- Yue–Zhou–So, original manuscript: https://arxiv.org/pdf/1801.09387. It already proves quadratic CR convergence with an error bound to the second-order set and models with nonisolated minimizers.
- Bauschke–Moursi–Wang: https://arxiv.org/pdf/1902.09827, especially Propositions 3.8–3.13. The prior operator/resolvent dictionary is related but not identical to A's submonotonicity.
- Evens–Pas–Latafat–Patrinos, original manuscript: https://ftp.esat.kuleuven.be/pub/SISTA/bevens/MP23_arxiv.pdf, Definition 2.1. It confirms zero-relative, rather than full graph-pair, conditions predate C's presentation.

This is a contribution-level comparison, not a claim of exhaustive literature priority or an independent replication of every imported theorem. The support penalties concern identified logical statements and are kept separate from intrinsic value. B > C > A is the resulting composite ordering; the components show why it is not a ranking by proof length, polish, venue, or application rhetoric.

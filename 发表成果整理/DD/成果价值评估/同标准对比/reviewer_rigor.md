# Independent comparative review — rigor emphasis

I read the three masked submissions, their central theorem hypotheses and proofs, and the supplied rubric. This evaluation concerns mathematical contributions, not writing, length, venue, or identity. The scores describe the submitted result packages; repairable false claims lower support without erasing valid contributions. I did not read other review outputs. The audit is substantial but not an exhaustive verification of every cited dependency.

| Paper | Originality | Mathematical value | Mathematical support | Weighted total | Rounded headline |
|---|---:|---:|---:|---:|---:|
| A | 64 | 68 | 60 | 64.8 | 65 |
| B | 78 | 82 | 74 | 78.8 | 79 |
| C | 73 | 75 | 67 | 72.6 | 73 |

The weights are 0.4, 0.4, 0.2. My ordering is **B, C, A**. The support differences are not judgments of stylistic polish. B has a stronger application-backed contribution package, C contains an appreciable geometric extension beyond A, and A specializes an existing abstract fixed-point mechanism while adding useful operator structure.

## A: contribution and rigor

### Contribution-level assessment

The worthwhile contribution is the operator-side submonotonicity framework, its relation to a resolvent with an almost firm nonexpansiveness property (Propositions 3–5), maximal extensions and fiber structure (Proposition 2 and Theorem 1), and the intended local linear convergence result (Theorem 2). Example 2 really distinguishes submonotonicity from hypomonotonicity: the negative square-root map has unbounded negative slope near zero, while its transformed graph satisfies the specified finite submonotonicity violation. This is a useful specialized extension.

The convergence mechanism itself is substantially inherited. A explicitly cites the abstract almost averaged mapping plus metric subregularity result, and its Proposition 1 is an adaptation of the earlier fixed-point convergence framework. Lemma 1 transfers an error bound from F to the resolvent residual by the triangle inequality. Consequently, the genuinely new part is not the general principle that an error bound plus an almost firm inequality gives a contraction. The operator characterization and local selection/localization package constitute the substantive increment. No independently established broad application is supplied; the sparse recovery discussion is prospective.

### Genuine failures, with full counterexamples

**Theorem 2's claim that some Euclidean ball is invariant under at least one resolvent output is false as stated.** This is a local formulation failure, not a counterexample to the underlying possibility of locally convergent PPA orbits.

Let E=R², D=R², lambda=1, and

\[
 F(u,v)=(-v/10,v),\quad S=\operatorname{zer}F=\mathbb R\times\{0\}.
\]

Its unique resolvent is

\[
 T(a,b)=(a+b/20,b/2),\qquad 2T-I=\begin{pmatrix}1&1/10\\0&0\end{pmatrix}.
\]

The reflection has squared norm 101/100. Hence the graph inequality defining global submonotonicity holds with tau=1/400, either directly by expansion or by Proposition 4's elementary identity. F is globally maximal submonotone with this violation: if an additional graph pair (y,w) is proposed, take the existing graph pair with the same sum y+w, which exists since I+F is onto. Submonotonicity between the two pairs then reads 0 <= -||y-y_old||², forcing equality of the pairs. This also proves maximality on U=W=R² without any outside theorem.

Metric subregularity holds globally with rho=10/sqrt(101), because dist((u,v),S)=|v| and ||F(u,v)||=sqrt(101)|v|/10. All of Assumption 2 hold: the zero set is nonempty and closed, T is a self-map, the neighborhoods can be R², the localized range condition holds globally, and

\[
 \tau(1+\rho)^2<\frac1{400}\,4=\frac1{100}<\frac12.
\]

Nevertheless, for every delta>0 set

\[
 x=\frac{\delta}{\sqrt{1011/1000}}(1,1/10).
\]

Then

\[
 \|x\|^2=\delta^2\frac{1.01}{1.011}<\delta^2,
 \qquad \|Tx\|^2=\delta^2\frac{1.012525}{1.011}>\delta^2.
\]

Thus J_F(x) intersects no delta-ball around the origin, contradicting the first conclusion of Theorem 2 for every delta. The orbit itself converges, with a small tangential displacement. A corrected local theorem would use a smaller initial region inside a larger iteration region, or a finite-tail localization condition. The proof as printed passes between different radii without establishing its stated same-ball conclusion.

**Proposition 6(b)'s conversion constant is false.** Let F(x)=-x/2 on R, U=W=R. F is hypomonotone with sigma1=1/2, and its inverse is hypomonotone with sigma2=2. The proposition's harmonic parameter is sigma=2/5<1/2, and its claimed violation is tau=2sigma/(1-sigma)=4/3. For the graph pair (1,-1/2),(0,0), its required inequality becomes

\[
 -\frac43(1-1/2)^2=-\frac13\le -\frac12,
\]

which is false. The sufficient conversion following from Proposition 3(c) is tau=sigma/(1-2sigma), equal to 2 in this example. This is a bounded ancillary error, not a refutation of the definition or resolvent correspondence.

There are further endpoint/constant issues worth checking before reuse. Proposition 1 allows equality at the upper bound in (8), while claiming a factor strictly below one. At equality the displayed factor is one. A full example is T a 60-degree rotation on R², alpha=1/2, epsilon=1, rho=1, Fix T={0}: all Assumption 1 inequalities hold with equality where relevant, (8) holds, and nonzero iterates do not converge. The strict inequality is necessary. Remark 3 also prints a monotone-case rate with lambda² in the numerator; the familiar energy estimate uses rho² there. These are localized failures rather than grounds to discard all the preceding structural algebra.

### Support and residual uncertainty

The basic graph identities, inverse symmetry, maximal-extension argument, residual transfer, and summable-step lemma can be checked directly. Theorem 1's weak convexity construction requires some care with a supremum and properness; I did not establish a counterexample to its stated representation and do not count that as a false theorem. Theorem 2's central contraction idea is reconstructable, but the actual stated localization conclusion has the counterexample above. This justifies support 60 rather than treating the package as either fully sound or entirely invalid.

## B: contribution and rigor

### Contribution-level assessment

The strongest reusable result is the combination of an abstract rate-transfer theorem (Theorem 4.4), an error bound relative to a selected stationary target set, and the high-order regularized Newton estimates leading to Theorem 7.7 and Corollary 7.8. If the residual after a step is O(e_k^{q+1}), the step surrogate is bounded by distance to Theta, and dist(x,Theta)^p is bounded by the gradient residual, the derived local order is (q+1)/p. The proof explicitly separates the descent/relative-error mechanism, localization, distance contraction, and point convergence.

Compared with cubic regularization under a uniform neighborhood error bound, the meaningful changes are a pointwise error bound near an accumulation point, general exponents/gauges, a Hölder continuous Hessian, and a controlled momentum step. Lemmas 7.5–7.6 and the appendix supply the required control of the actual versus regularized iterates. Proposition 6.3 and Theorem 6.4 give a useful bridge from first-order to second-order stationary sets using local minimality and weak separation. Corollary 6.5 supplies checkable KL-based exponents. Example 4.6 verifies attainability of the quadratic rate on |t|^(3/2).

The underlying notion of a gauge/admissible-function metric error bound is not itself newly created here: B cites the 2016 admissible-function regularity paper. The new value lies in the selected target set and convergence/application framework. Its applications to the over-parameterized sparse model, rank-one approximation, and phase retrieval give more concrete scope than either A's prospective discussion or C's mostly deliberately constructed examples. I do not credit B with inventing cubic regularization, the basic error-bound recurrence, or the already known landscape/KL results used in those examples.

### A genuine literal gap, and its bounded scope

**Lemma 4.1(iii) is false under the printed definition of admissibility alone.** On page 3 an admissible beta satisfies beta(0)=0 and beta(t)->0 implies t->0; the converse continuity at zero is not imposed. Lemma 4.1 uses beta(e_k)->0 from e_k->0.

Take

\[
 f(x)=x^2,\quad x^k=1+\frac1{k+1},\quad
 e_k=\frac1{(k+1)(k+2)},\quad
 \beta(0)=0,\quad\beta(t)=1\ (t>0).
\]

Beta is admissible by the printed definition. H0 holds by decreasing x^k>0. H1 holds with c=1 because |x^{k+1}-x^k|=e_k and e_k->0. H2 holds with b=3 and w^{k+1}=2x^{k+1}<=3. H3 holds by continuity of f. The initial sublevel set [-2,2] is bounded. Yet Omega={1}, while Gamma={0}. Therefore the stationary-accumulation conclusion fails. This is repaired by requiring beta(t)->0 as t decreases to zero. The power functions used in the Newton application satisfy that requirement, so this counterexample does not invalidate Theorem 7.7's actual Newton mechanism.

General gauge theorems also use ordinary inverses of increasing admissible functions without fully stating continuity/range assumptions that make these inverses defined. I treat this as incomplete general-gauge hypotheses, not a counterexample to the power-gauge corollaries.

### Bounded proof and application issues

In Example 6.8(I), linear independence of the measurement vectors is enough to construct a direction annihilating every other measurement, but it does not justify setting d=a_i0 in the Hessian test. Cross terms generally remain. For instance, a1=(1,0), a2=(1,1), b1=b2=1, phi(t)=t², and x=(0,1) give the claimed chosen direction d=a1 a positive quadratic form, rather than the asserted negative one. A dual-vector direction repairs the argument, and the claimed strict-saddle conclusion survives. I count this as a bounded proof error, not a false landscape theorem.

The over-parameterization formula (6.7) also has a factor-of-two normalization issue relative to (6.6): minimizing ||u||²+||v||² subject to u circ v=z yields 2||z||_1. Matching the stated Lasso coefficient requires half that coefficient in the smooth penalty. The proof of Corollary 7.13 chooses a generally nonconvex expanded sublevel set for the convex set in Assumption 7.1, but a sufficiently large bounded convex set fixes that issue because the objective is polynomial and coercive. Example 7.11's ridge-function sublevel sets are unbounded when m>=2, so its suggestion of a compact F satisfying Assumption 7.1 is not a verified algorithmic application as written.

The main power-gauge rate theorem survives these checks: the regularization subproblem estimates, momentum bounds, bounded-orbit localization, and distance-to-Theta step estimate are substantive and reconstructable. The omitted KL rate proof in Proposition 7.9 follows the supplied abstract framework, though I did not rederive every sublinear constant or audit every landscape/KL reference. Support 74 reflects actual false generality plus bounded proof/application errors, while preserving the well-supported central results.

## C: contribution and rigor

### Contribution-level assessment

The principal distinction from A is mathematically real. C uses an inner-product lower bound relative to a nearest zero to the **input**, combined with the minimum-norm residual at the **output**; it does not impose a two-graph-point submonotonicity inequality. Example 3.1 demonstrates a branch that increases distance to another zero while satisfying the nearest-zero condition. Thus its linear theory is not merely A with different notation.

Theorems 2.2–2.3 derive the two distance estimates and the piecewise sufficient contraction threshold T(L), including the better small-L branch and inverse parameter formulas. Their algebra checks. Theorem 2.4 correctly separates existence of a selected resolvent from finite-tail localization. Unlike A's same-ball conclusion, C states an explicit initial-tail condition that keeps all later iterates in the chosen open set.

The most substantial extra material is Theorem 4.1's limiting-threshold convergence for convex solution sets, including the projection-motion integral estimate and its small-L finite-length argument; Proposition 4.2's discrete nonconvex obstruction; and the two-step energy remedy in Theorem 4.3. I checked the main projection inequalities, the weighted Cauchy–Schwarz estimate controlling the accumulated defects, and the tail-to-linear-rate step. These are appreciably more than constant rearrangements. The homotopy existence argument and Theorem 6.3's angle threshold are useful finite-dimensional additions, although they use standard selection/continuation and degree tools. The general nonlinear theorem gives an explicit way to combine target decrease and residual information, with very broad gauge assumptions.

The limits to value are checkability and demonstrated use. A nearest-zero condition is weaker, but it can still require inaccessible geometric information about the solution set. The deliberately engineered examples show separation and parameter effects; they are not independent evidence of wide application. Nor does the comparison table by itself establish priority against every weak Minty/cohypomonotone theory. The originality score credits verified separation from A and the limiting-threshold work, while leaving broader priority unresolved.

### False finite-length criterion: complete counterexample

**Theorem 5.4 (label thm:series) is false without a monotonicity/envelope assumption on B_Phi.** Its proof applies B_Phi to d_k <= Q^k(d_0) as though B_Phi were nondecreasing. No such hypothesis is stated, and it does not follow from the definition.

Let H=R², S=R x {0}, U=R², R=1, Q(t)=t/2, and

\[
 d_k=3^{-k},\quad H_k=\sum_{j=1}^k\frac1j,\quad x^k=(H_k,d_k).
\]

Define a finite nonnegative function B on [0,1] by B(0)=0 and

\[
 B(3^{-k})=\frac2{k+1}\quad(k=0,1,\ldots),\qquad
 B(t)=t\quad\text{at other }t>0,
\]

and set Phi(t)=t B(t)-B(t)^2. Since B(t)>=t/2,

\[
 B_\Phi(t)=\frac{t+\sqrt{t^2-4\Phi(t)}}2=B(t).
\]

We have d(x^{k+1})=d_k/3 <= Q(d_k). Also

\[
 \|x^{k+1}-x^k\|
 \le\frac1{k+1}+\frac{2}{3^{k+1}}
 \le\frac2{k+1}=B_\Phi(d_k).
\]

Every dyadic orbit {t/2^j:j>=0} meets {3^{-k}:k>=0} in at most one point: two intersections would imply a nontrivial power of 2 equals a power of 3. Consequently, for every t in [0,1], the required series sum_j B_Phi(Q^j(t)) is a geometric series with at most one finite exceptional term, and hence converges. All of the theorem's assumptions hold. Nevertheless H_k diverges, and the sequence has infinite length and no point limit. A nondecreasing B_Phi, or an appropriate nondecreasing majorant satisfying the series condition, repairs the statement. This failure does not affect the linear bound B_Phi(t)<=b_sigma t used in Theorem 2.4, or Theorem 4.1.

### Separate zero-input omission in Theorem 5.2

Theorem 5.2 (thm:general) imposes its hypotheses only for d(x)>0, but concludes the bound also for d(x)=0. Phi(0)=0 alone cannot constrain a step from a zero unless the directional inequality is imposed there.

Here is a full-resolvent counterexample, without empty-output vacuity. On R take lambda=1, S={0}, F(0)=R, F(1)={-1}, and F(y)=empty otherwise. Then J_1(x)={0} for x!=0 and J_1(0)={0,1}. Set Phi identically zero, psi(rho)=rho/4, and varphi(t)=t/2. At every positive input distance the only output is zero, so all directional and residual assumptions hold. The scalar parameters are gamma=1/2, z=2, Sigma=2, satisfying (5.3), with the continuous-gauge infimum not attained in the strict superlevel set. Yet x=0,y=1 violates d(y)<=varphi(0). Adding stationarity at zeros, or imposing the directional inequality there too, repairs the endpoint. The positive-distance three-case proof otherwise checks.

### Remaining support and scope

Theorem 4.3's proof chooses R merely above the two initial distances before proving the distances stay below R. An energy-level radius supplies a standard repair; the global-for-every-R hypotheses make this a bounded localization issue. Lemma 6.1 uses standard finite-dimensional continuous selection/continuation machinery under closed-convex l.s.c. or compact-convex u.s.c. values. I checked the a priori bound but did not independently prove each named continuation theorem. The statement's intended quantifier order requires one common Phi_mu for all graph pairs, as suggested by its notation.

Thus C retains sound central linear, geometric, and angle-based contributions, but the finite-length theorem is genuinely false in its stated generality and a second theorem omits a zero-input hypothesis. Support 67 reflects these concrete issues, not its presentation.

## Prior-art checks and audit boundary

I consulted the following primary sources to verify theorem context and avoid attributing novelty merely to a change of terminology:

- A's primary PDF, including the exact Theorem 2 statement and Proposition 6(b): https://pubsonline.informs.org/doi/pdf/10.1287/moor.2025.0863 . The same-ball formulation and the constant 2sigma/(1-sigma) are present in the primary source; the counterexamples above do not depend on decoding a replacement character as a minus sign.
- The earlier almost averaged fixed-point framework, especially Corollary 2.3: https://repository.tudelft.nl/file/File_76d9e281-aa79-41c8-b78a-4ec0a7056b5b . It already couples almost averaging and metric subregularity to obtain quantitative contraction.
- Cubic regularization under an error bound: https://manchungyue.com/CR.pdf . Its Assumption 2 imposes dist(x,X)<=kappa||grad f(x)|| on a uniform neighborhood N(X;rho), confirming the specific assumption relaxed by B's pointwise analysis.
- The primary 2016 admissible-function regularity abstract: https://epubs.siam.org/doi/10.1137/15M1016345 . This verifies that the broad gauge-regularity concept predates B; I did not obtain its full proof and do not assert a theorem-by-theorem redundancy.
- B's supplied original PDF at sources/lmz_preprint.pdf, to check its printed admissibility definition rather than infer it from the masked text alone.

I did not audit every load-bearing reference in full, nor certify global priority against all papers cited in C. These are explicit evidence limits, not reasons to assign a missing-source zero. The comparison is stable at the level of the result packages: B provides the strongest demonstrated algorithmic and variational scope; C offers a real weaker-geometry and limiting-threshold extension but needs two theorem repairs; A has useful structural material but its main localization claim and some auxiliary constants require correction.

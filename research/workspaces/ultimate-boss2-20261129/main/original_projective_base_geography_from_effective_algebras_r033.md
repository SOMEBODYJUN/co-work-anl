# Main R033 — finite effective algebras and geography over the original projective base

Author /root, Boss2 Main, original RUN ultimate-boss2-20261129.

Status: candidate requiring serious different-author review. R032 has passed the exact B025 review. The new argument passes from absolute finite algebras to finite small geography over an unchanged projective base. Absolute finite generation and an actual relative orbit cover remain premises. Neither is proved for an arbitrary source. Unrestricted MKC-ULTIMATE A/B/C remains **OPEN**. Main work adds no worker round.

## 1. Relative theorem and its two inputs

Let f:(X,Delta)->B be a surjective projective morphism of normal integral projective varieties over C. Assume X is Q-factorial, Delta is effective real, (X,Delta) is klt and K_X+Delta is numerically trivial over B. Retain this B, allowing it to be non-Q-factorial and allowing f to have disconnected fibres. Relative numerical equivalence is tested on all contracted curves; it is not a quotient by base line bundles.

Use the original finite-real effective cone, closed movable cone, actual coefficient-preserving groups, unrestricted nonextracting weak markings and all normal connected targets projective over B. Set
\[
 C_A(X/B)=\operatorname{Nef}(X/B)\cap\operatorname{Eff}(X/B),\qquad
 C_B(X/B)=\overline{\operatorname{Mov}}(X/B)\cap\operatorname{Eff}(X/B).
\]
An ordinary domain has whole-closed-translate/interior separation for the faithful numerical image. Property F has its **absolute** R032 meaning: every finite list of actual effective Cartier divisors on projective X has a finitely generated complete global multisection C-algebra. Only local relative finite generation is not substituted for F.

**Theorem 1.** Assume F and a rational polyhedral cone P contained in C_B(X/B) with
\[
                   C_B(X/B)=\bigcup_{g\in\Gamma}gP             \tag{1}
\]
for an actual subgroup Gamma of PsAut(X/B,Delta), on every real point. Then, over this same B, the unmarked original weak pair types are finite; every weak pair has ordinary Cartier A; every Q-factorial weak pair has ordinary Cartier B; every non-Q-factorial weak pair has intrinsic Weil B in the exact I002 sense; and all normal connected targets from all weak pairs have finitely many unmarked types and each has ordinary Cartier A.

There is no Picard equality, generic-dimension bound, terminality hypothesis or factoriality hypothesis on B. The cover (1) is relative for the actual over-B group. No full Cartier pseudo-action on a nonfactorial source is asserted.

The proof first establishes a result without (1).

**Theorem 2.** Assume only the neutral klt hypotheses and F. Let C_0 be a rational polyhedral cone of actual effective Q-divisors. Adjoin finitely many actual ample effective generators and the pullback A of one very ample base divisor to obtain a rational effective divisor cone C. Then:

1. C intersected with the inverse image of the closed relative movable cone is a finite union of closed rational polyhedral cones S_i. Each has one fixed actual small Q-factorial marking psi_i:X-->X_i over B, on which every rational divisor in S_i is relatively semiample as that specified divisor.
2. C intersected with the inverse image of Nef(X/B) is a finite union of closed rational polyhedral cones. Every rational divisor in this nef cut is relatively semiample on X itself.

All real boundary points are included. In particular a relatively nef Q-Cartier divisor with an actual relatively effective positive multiple is relatively semiample under F. This is conditional nonbig semiampleness, not an invocation of unrestricted abundance.

## 2. Actual numerical spaces and small markings

Let psi:X-->Y be a Q-factorial small marking over B and p:R->X, q:R->Y a common resolution. If D is numerically zero on every X/B curve, then E=p^*D-q^*psi_*D is q-exceptional and has intersection zero on every q-contracted curve: its p-image is an f-contracted curve or a point. Both signs of negativity force E=0. Lifting Y/B curves gives psi_*D numerically zero over B. The inverse map gives the converse. Thus strict transform induces the true isomorphism
\[
                              N^1(X/B)\simeq N^1(Y/B).       \tag{2}
\]
This proof permits extra vertical classes from non-Cartier base Weil divisors.

If both D and D_Y=psi_*D are nef/B, the same exceptional E is q-nef and therefore E<=0. Its negative is p-nef, so E>=0. Hence
\[
             D,D_Y\text{ nef/B}\quad\Longrightarrow\quad p^*D=q^*D_Y.
                                                                    \tag{3}
\]
Conversely equality and nefness of D_Y imply nefness of D by lifting curves. If the rational D_Y is relatively semiample and equality holds, a divisible p^*D is generated over B. The equality p_*O_R=O_X identifies its complete local sections with those of D. Their evaluation generates D: if every local section vanished at a point, all pulled sections would vanish on its nonempty p-fibre. This descends actual relative generation.

A small map taking a relatively ample real class to a relatively nef real class is an isomorphism over B. Apply (3) and relative ampleness to obtain the reverse morphism. A projective small morphism to a Q-factorial target is an isomorphism, since a relatively ample rational line would equal the pullback of its rational Cartier pushdown and have degree zero on any contracted curve. This is the relative ample-nef comparison of R028/R032.

The exact real boundary is retained on every such small model. R020 section 3 proves that these markings are crepant, klt and neutral over B, including a nontrivial finite Stein factor. It rationalizes the boundary on its finite support and uses numerical-zero abundance to express the adjoint as an actual real pullback from the connected Stein base. Common prime divisors carry that expression and its discrepancies to a small model. No F or cover hypothesis enters this step. [R020, section 3](relative_small_models_standard_boundary_core_r020.md)

## 3. Big relative moving divisors have absolute moving twists

Fix an actual very ample H_B on B and put A=f^*H_B, with an effective representative. For a point base take A=0; that case is R032. We give the positive-dimensional base argument.

**Lemma 3.** If D is an actual effective rational Cartier divisor, big/B and in the numerical closed movable cone over B, then for every sufficiently large integer t the particular D+tA is absolutely big and moving. A divisible complete system has no fixed prime. It need not be nef on X.

Choose a rational effective klt boundary Delta_0 on the original support with K_X+Delta_0 numerically zero over B, by R020's rational affine argument. For small rational epsilon>0 the pair (X,Delta_0+epsilon D) is klt, its boundary is big/B and its adjoint is big/B. BCHM supplies a terminating big-boundary minimal model program. Its numerical negative directions are those of D.

No step contracts a prime. A prime contracted by a D-negative extremal contraction is covered by curves in its ray. Every relatively moving Cartier class is nonnegative on that ray: after a positive base twist a complete effective member avoids the prime; choose a covering curve not contained in that member. The base twist has zero degree on the ray. Nonnegativity persists on the closure of the movable cone. Previous small steps identify that closed cone by common prime divisors and (2). A D-negative divisorial step would contradict the inequality. Thus the program gives a small Q-factorial model theta:X-->M/B with the particular D_M nef and big/B. The neutral small-map comparison applies to Delta_0 and Delta. Relative base point freeness for the rational klt neutral pair makes a positive Cartier multiple of D_M generated over B. [BCHM, Theorem 1.2 and Corollary 1.4.2](https://arxiv.org/pdf/math/0610203) · [R020, sections 3–4](relative_small_models_standard_boundary_core_r020.md)

Let g:M->T/B be its connected section contraction. It is birational: relative bigness gives full image dimension, and its zero-dimensional connected generic Stein fibre has degree one. For divisible k, kD_M=g^*L_T with L_T an actual relatively ample Cartier line. For all large integers t the line L_T+kt H_B|_T is absolutely ample, because T is projective over projective B. Therefore D_M+tA_M is absolutely big and semiample. Across the small marking the complete section spaces agree at all divisible degrees and every prime. Their strict transform has no fixed prime and remains big. This proves Lemma 3.

Only a big relative program and relative base point freeness were used. No nonbig terminating program and no numerical replacement of the specified line entered the argument.

## 4. A finite collection of absolute strata remembers the base

Adjoin A and finitely many actual ample effective Cartier divisors spanning absolute N^1(X) to the generators of C_0, after positive index clearing. Let C lie in their finite rational divisor space V. F and R032 Lemma 3 give finite generation and gen for every rational divisor. The ample-support and numerical-span hypotheses of KKL Theorem 5.4 are paid. It gives relatively open rational strata N_i, closed rational polyhedral closures Q_i, and Q-factorial optimal markings psi_i:X-->X_i whose transforms of the whole Q_i are semiample. [R032, sections 2–3](finite_effective_algebras_without_picard_equality_r032.md) · [KKL, Theorem 5.4](https://arxiv.org/pdf/1202.1164)

Retain precisely an index i for which N_i contains a rational absolute big-moving divisor and A belongs to Q_i. The first condition makes psi_i small by strict optimality and R032's avoid-a-prime proof. Optimality is used at a point of N_i, not merely in its closure. The second condition makes A_i=psi_{i*}A semiample. Smallness identifies its complete section algebra with that of A. For the original connected Stein factorization X->B_0->B,
\[
                              \operatorname{Proj}R(X,A)=B_0,          \tag{4}
\]
since the pullback of H_B to finite B_0 is ample and the degree-zero Stein algebra was retained. Thus A_i defines X_i->B_0->B. On the common open of psi_i its section ratios are exactly those of f. Consequently psi_i is over the original B. The actual strict transform of A is the actual pullback on X_i, because both Cartier divisors agree at all common prime divisors. A divisible Veronese in (4) also proves the line identification.

This gives one finite list of actual small markings over B, with their closed semiample divisor cones Q_i. No unbounded selection of different base morphisms is being made.

## 5. The quotient keeps the actual divisor

Use the auxiliary linear map r:V->V/RA, where RA is the one direction of the specified actual A. This is not the relative numerical projection. Each r(Q_i) is a closed rational polyhedral cone. For a retained index set
\[
                               S_i=C\cap(Q_i+\mathbb RA).              \tag{5}
\]
We claim
\[
 C\cap\pi_B^{-1}\overline{\operatorname{Mov}}(X/B)
                              =\bigcup_{i\ {m retained}}S_i.        \tag{6}
\]

First take rational D in C which is relatively big and in the closed relative movable cone. Lemma 3 puts D+tA in the absolute big-moving locus for every large integer t. Finitely many strata N_i contain these points. One fixed i occurs for an unbounded sequence. It contains an absolute big-moving point, so its optimal marking is small, and
\[
                          A=\lim_{t\to\infty}(D+tA)/t\in Q_i.
\]
Thus i is retained, and r(D)=r(D+tA) lies in r(Q_i). Hence D lies in S_i. No uniform threshold for t as D varies is required.

Now take any real D in the left side of (6). Choose an actual absolute ample effective rational H among the adjoined generators. For epsilon>0 the numerical class of D+epsilon H is relatively big and interior to the closed movable cone. Rational approximation of its nonnegative coefficients in C stays in this open numerical locus. The preceding paragraph puts their r-images in the finite union of closed r(Q_i). That union contains r(D+epsilon H) by closure, and then r(D) as epsilon tends to zero. This puts D in a single S_i, including irrational and zero generic-degree boundary points and all relative lineality.

Conversely, rational D in S_i has a representation D=Q+cA with rational Q in Q_i and rational c: solve the nonempty rational polyhedral feasibility system for those coefficients. Its specific strict transform is
\[
                               D_i=\psi_{i*}Q+cA_i.                   \tag{7}
\]
The first summand is actually semiample over a point; the second is an actual base twist, whose sign is irrelevant to relative generation. Thus the specified D_i is relatively semiample. Its complete relative system transforms across the small map without a fixed prime, so D is relatively moving. Rational generators of S_i give the same numerical conclusion for every real point. These points are finite-real effective because S_i is contained in the actual effective cone C. This proves (6) and Theorem 2(1).

Projecting only to N^1(X/B) at this step would not prove (7) for D: an unrelated Picard twist could have the same numerical class. The quotient by RA, and no larger subspace, retains the required actual divisor.

## 6. The original nef cut is a finite linear condition

For each retained small marking choose a common resolution p_i:R_i->X and q_i:R_i->X_i. On V the exceptional difference
\[
                    e_i(D)=p_i^*D-q_i^*\psi_{i*}D                     \tag{8}
\]
is rational linear and supported on one finite set of exceptional primes. A common resolution for a finite rational divisor basis and common Cartier-index clearing suffices. Every transformed D from S_i is nef/B by (7), extended to real coefficients. Formula (3) and its converse give
\[
                       D\in S_i:\quad D\text{ nef/B}
                                      \Longleftrightarrow e_i(D)=0.   \tag{9}
\]
Nef(X/B) is contained in the closed movable cone: ample relative classes have generated effective multiples after a base twist, and nef classes are limits of ample classes. Thus (6) and (9) imply
\[
 C\cap\pi_B^{-1}\operatorname{Nef}(X/B)
                    =\bigcup_{i\ {m retained}}(S_i\cap\ker e_i).    \tag{10}
\]
It is a finite union of closed rational polyhedral cones. For rational D in one piece, (7), (8) and generation descent from section 2 make D itself semiample over B. This proves Theorem 2(2).

If a relatively nef rational L has only an actual relatively effective positive multiple, choose q and a large base twist so that qL+nA is linearly equivalent to an actual effective E. Apply (10) in a cone containing E. Semiampleness of E over B is semiampleness of qL+nA, hence of L. Effectivity after a power is used; a nontrivial nontorsion degree-zero generic line has not been included merely because its numerical class is zero.

Every x in C_A(X/B) has a finite actual effective presentation. The projected rational nef pieces in (10) therefore prove
\[
                         C_A(X/B)\subset\operatorname{Nef}^{+}(X/B).  \tag{11}
\]
Likewise (6) makes every x in C_B(X/B) nef and effective on one actual small model over B. Both conclusions include every real nonbig boundary point.

## 7. From the actual relative cover to finitely many small pair types

Let P be the cone in (1). For each of its rational generators choose an actual effective rational divisor with that relative numerical class. Such witnesses exist: write the generator as a finite nonnegative real sum of actual effective Cartier classes, then solve the resulting rational linear system with nonnegative coefficients. A nonempty rational polyhedron has a rational point. If the initial convention supplies only relative effectivity, a sufficiently positive actual base twist supplies a global effective representative without changing its class. This is a choice of effective witnesses for finitely many generators, not a linear section of relative numerical equivalence.

Apply Theorem 2 to their divisor cone. Intersect the resulting rational S_i with the inverse image of P and project to N^1(X/B). This gives finitely many rational polyhedral cones P_i covering P. Each is contained in C_B(X/B), and its transform on one actual small marking psi_i:X-->X_i/B is in C_A(X_i/B). Rational generators can be represented by the relatively semiample specified divisors of (7).

Take any Q-factorial small marking theta:X-->Y over B and any relatively ample class h on Y. It has an actual effective representative after a base twist, so theta^*h belongs to C_B(X/B). By (1), some actual g in Gamma moves this class into P, hence into one P_i. The induced small map Y-->X_i carries h to a nef class. Section 2 makes it an actual isomorphism over B. Every component of the exact boundary is preserved by g and transported by the markings; this is an isomorphism of the real pairs. Therefore only finitely many unmarked Q-factorial small pair types occur.

For one such Y, retain each i for which the resulting pair isomorphism Y->X_i occurs, and choose one actual isomorphism alpha_i for that i. The finite conical hull
\[
 P_Y=\operatorname{cone}\bigl\{\alpha_i^*\psi_{i*}P_i:
                              Y\simeq_B X_i\text{ as pairs}\bigr\}
          \ \subset\ C_A(Y/B)                                      \tag{12}
\]
is rational polyhedral. Comparing any other isomorphism Y->X_i with alpha_i gives an actual coefficient-preserving regular automorphism of Y over B. The construction in the previous paragraph proves
\[
 \operatorname{Amp}(Y/B)\subset
              \operatorname{Aut}(Y/B,\Delta_Y)\,P_Y.                 \tag{13}
\]
The automorphism is over B itself, not merely an automorphism of B or of the numerical class A.

F passes from X to every nonextracting weak model by the pure algebra argument of R032 section 6. Pull finitely many actual effective divisors to one common resolution, push them to X, and compare complete sections by all prime inequalities. This identifies the required multigraded algebra. Positive Cartier indices and finite Veronese restoration handle the chosen Cartier multiples. No absolute neutrality is used in that algebra argument; its use here is legitimate for a pair which is only neutral over B. All these models are projective absolutely because B is projective. [R032, section 6](finite_effective_algebras_without_picard_equality_r032.md)

Thus Theorem 2 applies to Y, and (11) gives C_A(Y/B) contained in the rational hull of its closed nef cone. The true relative numerical nef cone is pointed, full dimensional and invariant under the faithful integral numerical image of the full regular pair group. Pointedness follows directly from the definition by all contracted curves: a class whose two signs are nef has every such intersection zero. The standard integral numerical lattice is preserved. Looijenga's Proposition–Definition 4.1 applied to (13) covers the entire rational hull, hence forces it to equal C_A(Y/B). Its rational polyhedral domain construction gives whole-closed-translate/interior separation for the full faithful regular group on all real points, including every effective nonbig boundary. The zero-dimensional numerical space has the single cone {0} and trivial faithful image. [Looijenga, Proposition–Definition 4.1 and Application 4.14](https://arxiv.org/pdf/0908.0165)

We have proved finite unmarked Q-factorial small pair types and ordinary A on every such type, over the unchanged B. R020 Theorem 1 now supplies finite unmarked nonextracting weak pair types, ordinary Cartier A on every weak pair, and finite unmarked normal connected target types with ordinary Cartier A on each target. Its argument permits nonfactorial targets, nonbig contractions and the finite original Stein extension; it does not presume target klt singularities. This establishes both finiteness clauses and all A clauses of Theorem 1. [R020, Theorem 1 and sections 4–6](relative_small_models_standard_boundary_core_r020.md)

## 8. Ordinary B on every weak model, with the relative lineality retained

Fix any Q-factorial weak pair Y/B. It inherits F as above, and is klt and neutral over B by the original definition and crepant weak-model comparison. For every finite-real effective movable class x on Y, choose its finite actual effective presentation and apply (6). It becomes a finite-real effective nef class on an actual Q-factorial small model of Y over B. Conversely, on every such small model the rational nef cuts in (10) express every effective nef class as a finite real sum of actual relatively semiample rational classes. Pulling their complete systems back through the small marking produces relative movable classes. Consequently the equality is on the original full real cone:
\[
 C_B(Y/B)=\bigcup_{\eta:Y\dashrightarrow Y'\ {m small}/B}
                                     \eta^*C_A(Y'/B).                 \tag{14}
\]
An ineffective degree-zero Picard twist is not used to deduce either inclusion. The rational cuts are applied to the actual finite effective witnesses.

Every Y' in (14) is again an original nonextracting weak pair. By section 7, only finitely many unmarked types occur and each has an ordinary rational polyhedral A-domain. Choose one actual small marking from Y for each occurring type and pull back those finitely many domains. Their finite conical hull Q is rational polyhedral and contained in C_B(Y/B). Any other marking to the same pair differs, after the chosen pair isomorphism, by an actual coefficient-preserving pseudo-automorphism of Y over B. Equation (14) therefore gives the exact cover
\[
 C_B(Y/B)=\operatorname{PsAut}(Y/B,\Delta_Y)\,Q.                       \tag{15}
\]

The closed relative movable cone need not be pointed. In particular, the true numerical space can retain lineality from non-Cartier vertical directions and generic Picard classes. We do not apply the pointed Looijenga theorem directly to that cone. Instead apply the reviewed exact-effective-cover implication I004 section 7: for a klt neutral real pair, a rational polyhedral cone inside the finite-real effective movable cone whose actual group orbit covers every real point gives an ordinary domain for the full faithful numerical group over the original base. That implication includes both the effective and closed-movable linealities, the Albanese translation kernel, singular boundary fibres and the finite Stein action. Its serious different-author A005 review checks the group kernel and open-set good-model step independently of a cone-conjecture assumption. All its hypotheses are present in (15). [I004, section 7](../independent/albanese_polarization_004.md) · [A005 complete review](../informed-a/review_albanese_polarization_r005.md)

This proves ordinary Cartier B on every Q-factorial weak model. For a non-Q-factorial weak pair, take its small Q-factorialization, which is another original weak pair. I002 identifies the codimension-one divisorial sections and the intrinsic Weil numerical action, so the ordinary domain descends in precisely that intrinsic Weil sense. It does not assert that every pseudo-automorphism preserves the original Cartier subspace. Ordinary Cartier A on that same model was already obtained in section 7 through the regular group. [I002, sections 1–3](../independent/weil_descent_002.md)

Theorem 1 follows.

## 9. What this pays, and what it leaves open

The new contribution is the passage from absolute finite effective algebras to finite actual small geography over one unchanged projective base, including every nonbig real boundary. Its mechanism uses an absolute moving twist only in the relatively big locus, a finite collection of absolute optimal strata whose closures contain A, and a quotient by the single actual divisor direction RA. The nef cut on the original source is then the kernel of finitely many exceptional-divisor linear maps. No termination or abundance theorem for an arbitrary nonbig perturbation is assumed.

Two inputs still carry the general cone conjecture in Theorem 1: absolute F for the arbitrary source, and the actual full-real relative movable orbit cover (1). Neither follows from this proof. An absolute pseudo-automorphism cover cannot simply be used for (1): a pseudo-map preserving the numerical class of A can induce a nonidentity map on the base, whereas (1) requires actual maps over that base. The auxiliary quotient V/RA is not an identification of N^1(X/B) with absolute classes modulo base pullbacks. Non-Cartier vertical directions remain in the true relative numerical space.

Projectivity of B is used essentially to produce global actual effective witnesses, absolutely ample base twists, and an absolute multisection algebra to which KKL applies. No statement for an arbitrary quasi-projective B or a source merely projective over B is claimed here. R032's relative algebra localization alone was not substituted for the new geography argument.

A concrete next application is A026's canonical Fermat suspension of the blowup of an I1 node on an index-two Halphen surface. The surface has actual effective klt boundary R/2 and 2(-K)=R. Reviewed R031 supplies absolute F on its Fermat suspension. If the pending A027 review confirms A026's full rational polyhedral relative movable cone, that whole cone itself supplies (1) using the identity subgroup. The present theorem would then establish all relative weak/target A, corrected B and both C over the original line even before an explicit chamber list. The four proposed local chambers and their actual full groups require their own proof and are not consequences of merely counting polyhedral cones. This application is conditional on the exact A026 and present R033 reviews; it is not used in their proofs. [R031](invariant_ray_signed_algebras_rational_surfaces_r031.md) · [A026 candidate](../informed-a/halphen_fermat_original_line_r026.md)

For the three-net fivefold over its nonfactorial pair-coordinate base, B025 is pursuing its own relative-dimension-one geography argument and explicit zero-cubic chambers. R033 does not supply missing absolute F on that fivefold. That independent route must retain its own hypotheses and exact group calculation.

Universal MKC-ULTIMATE A/B/C, and the original Cartier-action defect on unrestricted nonfactorial pseudo-automorphisms, remain as recorded. This conditional criterion is not a universal PASS.

## 10. Exact mathematical dependencies and review target

The operative internal dependencies are:

- R032, `finite_effective_algebras_without_picard_equality_r032.md`, SHA-256 `2d22fe5aa2e446db3b2277e8a62b33c796528b29639619a4c58eaedd1182c365`: all-divisor gen, actual effective divisor geography, and the pure-algebra weak-model transfer of F. Its exact B025 different-author review is bound.
- R020, `relative_small_models_standard_boundary_core_r020.md`, SHA-256 `d68d6f8c663d96c0aa8c394ee3ce6a113f5776c8fdece43d121b2aeefd576617`: neutral small-map comparison and finite-small/A to all-weak/target transfer over the original base.
- I004, `../independent/albanese_polarization_004.md`, SHA-256 `89b239d08e73e89837926d038baffce6f13310c0131af320aac4d48020b0134e`, together with its A005 review SHA-256 `b7ff99bd618034a6000d4f01ebc249769cd5ccccbb5acd483a043219b94a316a`: exact effective full-real cover to ordinary relative B, with lineality retained.
- I002, `../independent/weil_descent_002.md`, SHA-256 `d9e355aafe294fae2880aef984b81628742cc420956a1680a5ee10d6d8f8664b`: explicit intrinsic Weil interface on nonfactorial weak models.

The load-bearing new steps requiring different-author scrutiny are Lemma 3, the recovery of the original Stein map from A in a closed absolute stratum, the full-real closure argument in the actual-divisor quotient (6), the exceptional linear test (9), and the passage from those finite pieces to the actual over-B regular-group cover (13). The claims about relative single-divisor generation concern the specified effective divisor, so a reviewer must not replace it by an arbitrary numerical representative. No numerical experiment substitutes for these proofs.

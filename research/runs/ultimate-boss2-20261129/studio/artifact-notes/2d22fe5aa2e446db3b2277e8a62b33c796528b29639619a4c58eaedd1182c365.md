# Main R032 — the finite-effective-algebra criterion without Picard equality

Author /root, Boss2 Main, original RUN ultimate-boss2-20261129.

Status: candidate for a fresh different-author mathematical review. This note removes one hypothesis from the reviewed Main R028 criterion. It also proves an algebra-localization statement over an arbitrary specified projective base. It does not prove either of the two remaining universal premises, and it does not transfer an absolute automorphism domain to an unrelated relative group. Unrestricted MKC-ULTIMATE A/B/C remains **OPEN**. Main synthesis and reviews add no worker research round.

## 1. Statement, conventions and exact change

All varieties in this note are integral, normal and projective over C, unless a different hypothesis is explicitly given. A divisor called effective is an actual effective divisor. The numerical effective cone is the cone of finite nonnegative real sums of such Cartier classes. It is not replaced by its closure. Write
\[
 C_A(X)=\operatorname{Nef}(X)\cap\operatorname{Eff}(X),\qquad
 C_B(X)=\overline{\operatorname{Mov}}(X)\cap\operatorname{Eff}(X).
\]
All ordinary domains refer to the faithful numerical image of the actual coefficient-preserving full group: each nonidentity whole closed translate is disjoint from the domain's relative interior. Weak markings and connected normal targets have the original unrestricted nonextraction and target conventions.

Say that X has property **F** when, for every finite list of actual effective Cartier divisors E_1,...,E_s, the complete algebra
\[
 R_X(E_1,...,E_s)=
 \bigoplus_{\boldsymbol n\in\mathbb N^s}
 H^0\bigl(X,\mathcal O_X(\textstyle\sum n_iE_i)\bigr)       \tag{1}
\]
is finitely generated over C, with its actual multiplication. Lists of effective Q-Cartier Q-divisors are equivalent after clearing positive denominators.

**Theorem 1 (two-premise absolute criterion).** Let (X,Delta) be a Q-factorial effective real klt pair with K_X+Delta numerically trivial. Assume F. Assume also that there is a rational polyhedral cone P contained in C_B(X) and an actual subgroup Gamma of PsAut(X,Delta) such that
\[
                         C_B(X)=\bigcup_{g\in\Gamma}gP.     \tag{2}
\]
Then there are finitely many unmarked original weak pairs and finitely many normal connected targets from all those weak pairs. Every weak pair and every such target has ordinary Cartier A. Every Q-factorial weak pair has ordinary Cartier B, and every non-Q-factorial weak pair has ordinary intrinsic Weil B in the precise sense of I002. In particular the full stated package holds on the source.

There is **no** hypothesis on Pic^0(X), and no assumption Pic(X)_Q=N^1(X)_Q. Property F and the actual all-real cover (2) are still hypotheses. The intrinsic Weil assertion does not assert an undefined full pseudo-action on the Cartier numerical space of a non-Q-factorial model.

The comparison with R028 is exact: its hypothesis 1 is deleted, its hypotheses 2 and 3 are retained, and its conclusion is unchanged. The replacements for every use of Picard equality are proved below. In particular we retain actual effective representatives in the divisor space before numerical projection.

In dimension zero the cones and faithful groups are trivial and the conclusions are immediate. The numerical-interior arguments below concern positive-dimensional X.

**Theorem 2 (localization on a fixed projective base).** Suppose X has F, and let f:X->B be a dominant projective morphism to an integral projective variety B. For every finite list of Cartier divisors D_i for which f_*O_X(D_i) is nonzero, the complete multisection sheaf
\[
 \mathcal R_f(D_1,...,D_s)=
 \bigoplus_{\boldsymbol n\in\mathbb N^s}
 f_*\mathcal O_X(\textstyle\sum n_iD_i)                     \tag{3}
\]
is a locally finitely generated O_B-algebra. The same conclusion holds if each D_i has some positive multiple with nonzero relative sections. Every single rational Cartier divisor has a finitely generated relative section algebra, allowing the algebra with no positive graded pieces.

B is the specified base, may be non-Q-factorial, and f need not have connected fibres. Theorem 2 alone supplies neither a relative cone cover nor a relative finite-model theorem. It does not identify relative numerical equivalence with a quotient by base line bundles.

## 2. Why every rational divisor is gen

The following elementary point is the missing interface in the older criterion.

**Lemma 3.** On a normal projective X with F, R(X,D) is finitely generated for every Q-Cartier Q-divisor D. Consequently, when X is Q-factorial, every Q-divisor is gen in the exact sense of KKL Definition 4.7.

Choose q>0 making qD Cartier. If every positive graded piece of R(X,qD) is zero, this ring equals C. If there is a nonzero section in degree m>0, its zero divisor E is an actual effective Cartier divisor with
\[
                            E\sim mqD.
\]
Property F for the one-element list E gives finite generation of R(X,E), hence of the isomorphic ring R(X,mqD). Finite generation is invariant under a positive rational rescaling of a rational divisor, by KKL Lemma 3.1. This proves finite generation of R(X,D) in both cases. In the first case no omitted positive piece can be nonzero: a positive power of a nonzero section would occur in the q-Veronese.

For completeness, the Veronese implication does not declare missing degrees to contain sections. A section in any homogeneous degree is integral over a common q-Veronese, since its qth power is in that subring. Ratios of two homogeneous sections in the same residue class of the finite quotient grading belong to the fraction field of the Veronese: for nonzero a,b of that class, b/a=(ba^{q-1})/a^q. Choosing one nonzero representative in each occurring residue class therefore places the entire ring in a finite extension of that fraction field. Normalization of a finitely generated C-domain in a finite field extension is finite; its submodule consisting of the original integral algebra is finite over the Noetherian Veronese. This is also the finite-index argument checked in R029 and R031. It retains every actual zero component.

The conclusion applies separately to every D' numerically equivalent to D, because it applies to every rational Cartier divisor without any numerical hypothesis at all. This is exactly gen. It does not assert that a nef line with no sections is semiample. For example a nontorsion degree-zero line on an elliptic curve has section ring C and has no generated positive power.

The universal quantifier in F is essential. Finite generation for one given cone alone would not ensure finite generation for all its numerically equivalent twists. KKL's examples distinguishing finite generation and gen are therefore not being bypassed by a numerical substitution. [KKL, Lemma 3.1, Definition 4.7 and Example 4.8](https://arxiv.org/pdf/1202.1164)

## 3. Effective divisor cones and their numerical projections

Let pi:Div_R(X)->N^1(X)_R be the actual numerical projection. Work in a finite-dimensional rational subspace of Div_R(X) whenever a cone is used. The map pi need not be injective there.

First, a rational numerical class x in Eff(X) has an actual effective rational witness. By the finite-real convention there are finitely many effective Cartier E_j and real nonnegative coefficients c_j with x=sum c_j[E_j]. The linear system expressing this equality has rational coefficients and a rational right hand side. Its nonnegative feasible set is a nonempty rational polyhedron, hence has a rational point. The corresponding rational sum E is effective and pi(E)=x. This constructs a representative, without asserting that an arbitrary representative of x has sections.

Choose finitely many such actual representatives for the rational generators of a numerical polyhedral cone, and adjoin finitely many effective ample Cartier divisors whose numerical classes span N^1. Let
\[
                  \mathcal C=\sum_i\mathbb R_{\ge0}E_i
                     \ \subset\operatorname{Div}_{\mathbb R}(X).       \tag{4}
\]
All its rational elements are actual effective Q-divisors, and its entire cone is the support of its complete divisorial algebra. F supplies finite generation. One may apply the effective-generator version KKL Theorem 1.1, or its Theorem 5.4: if the integral divisor monoid rather than the given multigrading is used, choose its finite Hilbert basis, clear all Cartier indices, apply F to these effective generators and use positive rescaling. Identifying equal divisor degrees is a surjection of the corresponding complete graded algebras.

Lemma 3 pays every gen condition in KKL Theorem 5.4. The ample generator pays its ample-support hypothesis. The chosen numerical span pays its spanning hypothesis. No injectivity condition on pi occurs in that theorem. It supplies finitely many relatively open rational polyhedral strata N_i, their closed rational polyhedral closures Q_i, and Q-factorial projective optimal markings
\[
                         \psi_i:X\dashrightarrow X_i.                \tag{5}
\]
The transform of the entire Q_i is semiample on X_i; optimality, including the strict condition at a contracted prime, holds at a point of N_i. This distinction between a stratum and its closure will matter below. [KKL, Theorem 5.4, especially (2) and (3)](https://arxiv.org/pdf/1202.1164)

Here are the convex facts we use. The linear image pi(Q_i) is a closed rational polyhedral cone, even if distinct images overlap. A finite union of these images is closed. For a convex cone C in its span,
\[
                 \pi(\operatorname{relint}C)
                         =\operatorname{relint}\pi(C).               \tag{6}
\]
Moreover, a linear surjection between the indicated finite-dimensional spans is an open map. These facts can be seen by restricting to a complementary subspace of the kernel and taking a small ball at a relative interior point; equivalently by the supporting-hyperplane characterization of a relative boundary. In particular, numerical interior points have divisor lifts in relint(C). Rational points are dense in an open subset of a rational divisor space. We never require the numerical images of all the N_i to form a disjoint fan.

KKL Corollary 3.4 is also used in the divisor space: the inverse image of the closed movable cone on a finitely generated support is a finite union of its rational polyhedral pieces. If the support contains an ample divisor, the same holds for the nef inverse image, and all its elements are semiample. For rational divisors the latter means actual generated multiples, not a choice of a different numerical representative. [KKL, Corollary 3.4](https://arxiv.org/pdf/1202.1164)

## 4. A finite family of small semiample cones from the covering cell

Enlarge the given numerical P by a full-dimensional rational cone A of ample effective classes, putting P'=P+A. Convexity and the definition of C_B give P' contained in C_B(X). Choose the actual effective representatives and the actual divisor cone C as in section 3, so pi(C)=P'.

Apply (5). The closures of the full-dimensional strata cover C; this follows also by approaching each point from the complement of the finitely many lower-dimensional strata. For each such stratum choose a rational point in its relative interior. Its numerical image is interior to P', by (6) and openness, and is big and moving: P' is full-dimensional and lies in the closed movable cone and in the effective cone, so its interior lies in their interiors. Finite generation and the movable cut in Corollary 3.4 imply that the chosen actual divisor has a multiple with no fixed prime.

Each corresponding marking psi_i is small. It is a birational contraction by the optimal-model theorem and therefore extracts no divisor. If it contracts a source prime F, strict optimality for the chosen actual divisor D gives, on a common resolution p:R->X, q:R->X_i, an equality
\[
                        p^*D=q^*D_i+E
\]
with a strictly positive coefficient on the transform of F. Choose an effective member of a divisible complete moving system of D avoiding F. After its principal correction the same equality has source coefficient zero at F, whereas q^* of its effective target transform and E have nonnegative coefficients, the latter strictly positive at F. This is impossible. Thus no source prime is contracted.

The original real boundary is carried by strict transform. R020 section 3's numerical-zero abundance and actual adjoint comparison make these Q-factorial small models klt and crepant neutral pairs with the same coefficients. That comparison never used Picard equality. Let
\[
                          Q_i^{\rm num}=\pi(Q_i).
\]
These finitely many closed polyhedral cones cover P. They lie in C_B(X), and their actual small transforms lie in C_A(X_i), with semiample rational generating representatives. Every assertion includes all real points of each cone. If two divisor strata have overlapping numerical images, we keep both markings; this causes no problem.

## 5. Ordinary A and finitely many small-model types

We use the comparison proved in R028 section 7: a small birational map between Q-factorial projective varieties taking an ample real class to a nef real class is an isomorphism. On a common resolution the difference of the two actual pullbacks is exceptional on both sides; the two signs of the negativity lemma force equality. The ample source system then gives a morphism in the reverse direction, and a projective small morphism to a Q-factorial target is an isomorphism. This argument concerns the marked numerical transform of an actual ample class, and has no Pic^0 assumption.

Let delta:X-->Y be any marked Q-factorial small model of the pair. Transform an arbitrary ample real class x on Y back to X. It is in C_B(X); use an actual element of Gamma in (2) to put it into some Q_i^{num}. The resulting small map from Y to X_i takes x to a nef class and is an actual isomorphism of pairs. Consequently the unmarked small pair types are finite.

For a fixed Y choose one actual pair isomorphism Y->X_i for each i which occurs, and pull the corresponding semiample numerical cone back to Y. Their finite conical hull P_Y is rational polyhedral and lies in C_A(Y). Any second occurrence of the same i differs by an actual regular automorphism of (Y,Delta_Y). Hence
\[
                    \operatorname{Amp}(Y)
                    \subset \operatorname{Aut}(Y,\Delta_Y)P_Y.        \tag{7}
\]

Property F passes across a Q-factorial small map by equality of complete section spaces at the common prime divisors, with Cartier indices cleared. In fact section 6 proves the stronger statement for every nonextracting weak target. To treat the whole effective nef boundary on Y, choose x in C_A(Y), choose the finite actual effective presentation witnessing x, and add an actual ample effective divisor. Apply Corollary 3.4 to this finitely generated divisor cone. Its nef cut is a finite union of rational polyhedral cones whose actual rational generators are semiample. Projecting gives a finite polyhedral cover of x inside C_A(Y). In particular
\[
 C_A(Y)\subset \operatorname{Nef}^{+}(Y)
 :=\operatorname{cone}\bigl(\operatorname{Nef}(Y)\cap N^1(Y)_{\mathbb Q}\bigr).
                                                                    \tag{8}
\]
Nothing here says that every line numerically equivalent to one chosen generator has a section.

The absolute nef cone is pointed and full-dimensional; its faithful group preserves the numerical lattice. The polyhedral-type theorem applied to (7) covers Nef^+(Y) by the orbit of P_Y. All those translates lie in C_A(Y), yielding the reverse inclusion in (8) and all-real coverage. Looijenga's rational dual Dirichlet construction gives an ordinary domain for the full faithful regular numerical group. This is the same group-enlargement and boundary argument as R028; no arithmetic replacement of the actual group occurs. [Looijenga, Proposition-Definition 4.1 and Application 4.14](https://arxiv.org/pdf/0908.0165)

The reviewed Main R020 Theorem 1 now applies to the established finite set of Q-factorial small pair types and ordinary A on each. It gives finitely many unmarked original weak pairs, ordinary Cartier A on each, finitely many normal connected targets from all of them, and ordinary Cartier A on every target. Its reduction uses big pull-pushes of actual target polarisations and recovers the complete target section algebra; it requires no general nonbig abundance. This pays the A/C part of Theorem 1 without any Picard-numerical equality.

## 6. Property F on every weak target

Let phi:X-->Y be an arbitrary original nonextracting weak marking, allowing non-Q-factorial Y. Choose a common projective resolution p:R->X and q:R->Y. For a finite list of actual effective Cartier L_i on Y put
\[
                             D_i=p_*q^*L_i.
\]
Each D_i is an actual effective Q-Cartier divisor on X. For all nonnegative multidegrees, after one common Cartier index is cleared, normality gives equality of the complete section spaces
\[
 H^0\bigl(X,\textstyle\sum n_iD_i\bigr)
       =H^0\bigl(Y,\textstyle\sum n_iL_i\bigr)               \tag{9}
\]
inside the common rational function field. A section on Y pulls effectively to R and pushes effectively to X. Conversely every prime of Y is retained on X by nonextraction, and its coefficient test is therefore among the X tests. The latter tests imply the Y tests. The chosen principal corrections respect multiplication, so (9) is an equality of complete multisection algebras.

Property F on X proves it on Y after index clearing; KKL Lemma 3.1 restores all degrees. This argument applies to the Cartier inputs on a nonfactorial target. When Y is Q-factorial, Lemma 3 consequently makes every rational divisor on Y gen. This replaces the birational-irregularity argument used in R028 sections 7 and 9. We neither need nor conclude that Pic^0(Y) vanishes.

## 7. Every all-real moving class on a weak model reaches one small nef model

Fix a Q-factorial weak pair Y and x in C_B(Y). Choose actual effective Cartier divisors in one finite presentation of x, add a full-dimensional actual ample effective cone, and let C be their divisor cone. Its numerical image T'=pi(C) contains x and an ample full-dimensional cone. Section 6 and Lemma 3 allow KKL geography on this actual C.

Keep a stratum N_i precisely if it itself contains a rational divisor whose numerical class is big and moving. Its optimal marking is small by the strict avoid-a-prime argument in section 4. The transform of the entire closed Q_i is semiample and nef on that same small model. Do not infer smallness from a moving point belonging only to the closure of a stratum.

Let h lie in the interior of the added ample numerical cone. For epsilon>0, x+epsilon h is an interior moving and big class and is in relint(T'). Equation (6) gives a divisor lift D_epsilon in relint(C). The subset of relint(C) mapping to the open big-moving locus is open and contains this lift. Approximate it by rational actual divisors in that open set. Each such divisor lies in a retained stratum. Since the union of the finitely many closed numerical images pi(Q_i) of retained strata is closed, it contains x+epsilon h. Letting epsilon tend to zero, it contains x. Thus x lies in the numerical image of a **single** closed piece on a fixed small model and is nef and effective there.

This proves
\[
 C_B(Y)=\bigcup_{\psi:Y\dashrightarrow Y'\ {\rm small}}
                              \psi^*C_A(Y').                         \tag{10}
\]
For the reverse inclusion, the finite effective nef cut from section 5 represents each C_A(Y') class by a finite real sum of actual semiample rational generators. Their transforms across the small map are moving effective divisors, hence lie in C_B(Y). This proves (10) at every real nonbig boundary point as well as in the big cone. Numerical images may overlap; a finite closed **union**, rather than its convex hull, is the necessary conclusion in this step.

## 8. Ordinary B on all weak models

Every small model of Y is a weak model of X. The A/C result in section 5 therefore gives finitely many unmarked small pair types among them and ordinary A on each. Choose a marked representative Y-->Y_j for every such type and its ordinary rational polyhedral nef domain A_j. Equation (10), an actual pair isomorphism to the representative, and an actual automorphism of that representative carry any x in C_B(Y) into one of the marked pullbacks of A_j.

Their finite conical hull lies in C_B(Y) and is covered under the full actual PsAut(Y,Delta_Y) exactly as in R028 section 11. The absolute closed movable cone is full-dimensional and pointed, and the faithful numerical action preserves its lattice. Looijenga's ordinary-domain construction gives ordinary B on the exact finite-real effective movable cone. The exact orbit cover identifies the required rational hull with that cone; it is not substituted in advance.

For non-Q-factorial Y choose a projective small Q-factorialization Y^q->Y. It is another weak model of X. I002 identifies its intrinsic Weil numerical space, finite-real effective movable cone and full actual pseudo-group with the intrinsic versions on Y. Apply the preceding result to Y^q. Cartier A was already obtained on Y and on every normal connected target in section 5. This completes Theorem 1 in all of its stated quantifiers.

## 9. Localization proof over the original projective base

We prove Theorem 2 independently of the cone argument. Let H be a very ample Cartier line on the actual B and write A=f^*H. For each Cartier input D_i with nonzero f_*O_X(D_i), choose m_i large enough that
\[
                      E_i=D_i+m_iA
\]
has an actual effective representative. Indeed the nonzero coherent sheaf f_*O_X(D_i) has a nonzero section after a sufficiently positive H-twist; projection formula gives the required section upstairs. On integral X dominating integral B this direct image is torsion-free, but only nonzero coherent sections after twisting are needed here. Choose also an effective divisor representative of A. Property F gives a finitely generated N^{s+1}-graded complete algebra
\[
                         R=R_X(E_1,...,E_s,A).                       \tag{11}
\]
Use finitely many nonzero sections s_j of H whose principal opens U_j=B_{s_j} form an affine cover. Their pullbacks are homogeneous elements of last degree one in R. On every such open there is a natural equality of N^s-graded algebras
\[
 \bigl(R[(f^*s_j)^{-1}]\bigr)_{\text{last degree }0}
    =\bigoplus_{\boldsymbol n\in\mathbb N^s}
          H^0\bigl(X_{U_j},\textstyle\sum n_iE_i\bigr).     \tag{12}
\]
The equality follows one degree at a time: a section on the complement of the Cartier zero divisor of f^*s_j extends after multiplication by a sufficiently high power of that section. Conversely dividing a global section by such a power restricts to a section on that complement. The required power may depend on the section and on n, which is exactly what localization permits. Multiplication on both sides agrees, so (12) is stronger than equality of dimensions or support.

Localization preserves finite generation. The last-degree-zero subring is the invariant ring for the one-dimensional torus acting by the last integer degree; it is finitely generated. More elementarily, take finitely many homogeneous generators of the localization (including the inverse of f^*s_j). The monoid of nonnegative exponent vectors with total last weight zero is a rational polyhedral lattice monoid, hence has a finite Hilbert basis. Its monomials generate the weight-zero subring; homogeneous relations cause no obstruction to this surjection.

The section s_j trivializes H on U_j. Dividing by its power sum m_i n_i identifies the right side of (12), degree by degree and multiplicatively, with
\[
                    \bigoplus_{\boldsymbol n\in\mathbb N^s}
                      H^0\bigl(X_{U_j},\textstyle\sum n_iD_i\bigr).
                                                                    \tag{13}
\]
This is (3)'s algebra of sections on the affine U_j. A finite set of C-algebra generators is also a set of O_B(U_j)-algebra generators, because the latter coefficient ring already maps into the degree-zero algebra. Properness makes the relevant pushforwards quasi-coherent, so the affine statement proves local finite generation of the sheaf on B. If f_*O_X is a nontrivial finite Stein algebra, it remains its actual degree-zero part; it was not replaced by O_B.

If only a positive multiple of each D_i has nonzero relative sections, first multiply the inputs separately to achieve that situation. Restore the omitted degrees by the finite-index grading argument on each affine U_j. In that argument the zero-degree coefficient ring is now a finitely generated C-algebra (the proper Stein algebra on U_j), not necessarily C; the same integrality, finite fraction-field extension and finite normalization proof applies. A singly graded Q-Cartier D either has no nonzero positive relative piece, or has one such piece and therefore falls under this argument after a positive multiple. This proves the remaining assertions of Theorem 2.

Every operation in (11)-(13) uses X over the same B and the pullback of an actual Cartier line on B. Neither factoriality nor numerical pullback exactness of B is used. No base change or replacement by a Q-factorialization occurs.

## 10. Consequences, counterchecks and remaining conditions

Theorem 1 genuinely allows a nonzero Pic^0. For example let X be an elliptic curve and Delta=0. Every nonzero effective divisor has positive degree and a generated positive multiple; the zero divisor has the trivial generated line. The algebra of any finite list is finitely generated by the multisection theorem for semiample line bundles (Hu-Keel Lemma 2.8). The numerical cone is one rational ray, so (2) holds. Meanwhile Pic(X)_Q is much larger than N^1(X)_Q. A nontorsion degree-zero line has no positive section. Theorem 1 applies and does not misclassify that actual line as semiample. [Hu-Keel, Lemma 2.8](https://arxiv.org/pdf/math/0004017)

Nor does F assert finite generation for every arbitrary mixed list of noneffective divisors. On that same elliptic curve take a positive-degree line L and a nontorsion degree-zero line M. The ring R(L,M), with nonnegative degrees (a,b), has no nonzero component (0,b) for b>0, whereas every (1,b) has nonzero sections. If it had finitely many homogeneous generators, an element of first degree one could use exactly one positive-first-degree generator and only generators of degree (0,0); only finitely many second degrees would occur. This contradicts the nonzero (1,b) components for all b. Thus that mixed ring is not finitely generated. Theorems 1 and 2 use their actual effectivity hypotheses and never adjoin an arbitrary Pic^0 direction as a free effective variable.

Property F passes to every weak model by section 6. Therefore the localization result also applies to the actual Cartier inputs on each such model whenever its specified base is projective. This is available, for example, for the projective original bases in the ongoing Halphen and pair-coordinate experiments. It does not by itself say that their necessary absolute F premise is paid. The reviewed R028, R029 and the candidate R031 provide F only for their stated families.

The two remaining premises of Theorem 1 are major global conditions. There is no proof here that an arbitrary klt neutral pair has F, or that its full actual group has a polyhedral finite-real movable cover. Theorem 2 supplies no way to replace an over-B group by an absolute group. Relative lineality, possible failure of numerical base-pullback exactness, all relative markings, and a relative geography interface still need their own argument before a relative analogue can be asserted.

The next concrete Main experiment is to test such a geography interface on a fixed projective B. Add A=f^*H to finitely many actual effective representatives; inspect those absolute finite-geography strata reached by D+tA as t tends to infinity. A fixed stratum in such a sequence has A in its closure, suggesting recovery of the unchanged base from its semiample transform. The obligations are to prove actual movability of the appropriate D+tA, over-B compatibility of the marked small models, and closed-image coverage on the relative finite-real boundary. These are an explicit next problem, not part of the present theorem.

## 11. Operative dependencies and review instructions

The new contributions are Lemma 3, replacement of numerical right inverses by actual effective divisor cones throughout the all-model argument, and the exact localization identity (12) with its effectivity scope. The rest uses the following reviewed interfaces in their precise scopes:

* Main R028, [signed_fibre_algebras_all_weak_cones_r028.md](signed_fibre_algebras_all_weak_cones_r028.md), SHA256 878caf4e9bf7697a7e81d6e333b3e286d62c21eaac7256e868b87c69917ceba7: the older criterion, small ample-nef comparison, ordinary full-group construction, and all-model synthesis. Its A024 nonauthor approval is bound. Its Picard equality is replaced only as proved here.
* Main R020, [relative_small_models_standard_boundary_core_r020.md](relative_small_models_standard_boundary_core_r020.md), SHA256 d68d6f8c663d96c0aa8c394ee3ce6a113f5776c8fdece43d121b2aeefd576617: Theorem 1 and section 3, finite small pair types with A imply all weak/target A and both C; real neutral small modifications remain crepant.
* I002, [weil_descent_002.md](../independent/weil_descent_002.md), SHA256 d9e355aafe294fae2880aef984b81628742cc420956a1680a5ee10d6d8f8664b: intrinsic Weil B under small Q-factorialization, with no asserted full Cartier pseudo-action.
* Kaloghiros-Küronya-Lazić, *Finite generation and geography of models*, arXiv:1202.1164v3, Lemma 3.1, Corollary 3.4, Definition 4.7 and Theorem 5.4. The primary PDF was checked at those statements, including the closed-piece conclusion on printed page 20. <https://arxiv.org/pdf/1202.1164>
* Looijenga, *Discrete automorphism groups of convex cones of finite type*, Proposition-Definition 4.1 and Application 4.14. <https://arxiv.org/pdf/0908.0165>
* Hu-Keel, *Mori dream spaces and GIT*, Lemma 2.8, used only for the elliptic-curve consistency example. <https://arxiv.org/pdf/math/0004017>

Review every former use of Picard equality; check rational effective witnesses, full divisor-space interiors, strict optimality before passing to closures, all-real finite unions, the pull-push algebra (9), weight-zero finite generation and restoration of relative Veronese degrees. The elliptic Pic^0 example and its non-finitely-generated mixed ring are explicit controls against an illegitimate numerical or signed-direction enlargement. No computer test is offered as proof of these general statements.

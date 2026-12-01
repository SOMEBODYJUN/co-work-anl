# Main R028 — signed fibre algebras and the cone package on every weak model

Author /root, Boss2 Main, original RUN ultimate-boss2-20261129.

Status: new candidate requiring a serious different-author review. R026 and R027 are its construction and lattice dependencies; their fresh A023 reviews are in progress. The universal arbitrary-dimensional MKC-ULTIMATE A/B/C remains OPEN. This note proves an absolute criterion and pays it on the particular non-Mori-dream Fermat family of R027. An unrelated prescribed relative base is not covered.

## 1. The criterion and the concrete conclusion

All varieties are normal and projective over C. Effective means a finite nonnegative real sum of actual effective Cartier classes. A weak model means the original nonextracting birational marking, including divisorial and non-Q-factorial targets. Ordinary domains are taken for the full faithful coefficient-preserving numerical group, with every nonidentity whole closed translate disjoint from the domain's interior.

Here is the abstract implication used below.

**Finite-algebra criterion.** Let (X,Δ) be a Q-factorial effective real klt pair with K_X+Δ numerically trivial. Assume:

1. Pic(X)_Q=N¹(X)_Q.
2. For every finite list of effective Cartier divisors D_1,...,D_s, the complete multisection algebra R_X(D_1,...,D_s) is finitely generated.
3. There is a rational polyhedral cone P contained in C_B(X)=closedMov(X)∩Eff(X), whose orbit under an actual coefficient-preserving subgroup of PsAut(X,Δ) covers C_B(X) on all real points.

Then there are finitely many unmarked original weak pairs and finitely many normal connected targets from all of them. Every weak pair has ordinary Cartier A, every Q-factorial weak pair has ordinary Cartier B, and every non-Q-factorial weak pair has the intrinsic Weil B of I002. Every normal connected target has ordinary Cartier A. In particular the full package holds on the source. This criterion does not silently replace intrinsic Weil B by a possibly undefined full Cartier pseudo-action.

For the family in R027, let π:S→P¹ be a smooth rational elliptic surface with a section and all fibres reduced and irreducible, let F=−K_S, and choose r≥5 distinct smooth fibres F_i. Take Δ_S=(F_1+...+F_r)/r and its smooth Fermat suspension p:Z→S. Thus dim Z=r, K_Z is linearly trivial, Pic(Z)=Pic(S)⊕ZH, and ρ(Z)=11.

The new algebra result is:

> Every finite collection of effective Cartier divisors on Z has a finitely generated complete multisection algebra, although Cox(Z) is not finitely generated.

The crucial improvement over R027 is that the divisors need not belong to the movable cone. It proves hypothesis 2 of the criterion. Hypotheses 1 and 3 are R026 and R027. Consequently all of the absolute conclusions of the criterion hold for (Z,0), including A and the appropriate B on every divisorial or nonfactorial weak model, and Cartier A on every normal connected contraction target. The section-ring proof includes nonbig classes.

## 2. The elliptic lattice and a signed vertical direction

Retain R027's exact notation
\[
 \operatorname{Pic}(S)=\mathbb ZO\oplus\mathbb ZF\oplus\Lambda,\qquad
 O^2=-1,\quad O\cdot F=1,\quad F^2=0,
\]
where Λ has the positive height pairing ⟨ , ⟩ and q(t)=⟨t,t⟩/2. Every lattice point t determines the unique actual section
\[
 C_t=O+t+q(t)F.
\]
For a class D=bO+λ+dF with b>0,
\[
 D\cdot C_t=d-b+bq(t)-\langle\lambda,t\rangle.                 \tag{1}
\]
R027 proves
\[
 \operatorname{Eff}(S)=\overline{\operatorname{Eff}}(S)
 =\{b>0,\ d\ge b\kappa(\lambda/b)\}
   \ \cup\ \{b=0,\lambda=0,d\ge0\},                          \tag{2}
\]
where κ is the attained lower convex lattice envelope of q. It is convex, κ≥q, and has finitely many rational affine pieces on each compact subset of Λ_R. All negative curves are (−1)-sections. Every nef rational line is semiample, by the klt surface abundance input used in R027.

Fix actual effective integral divisors E_1,...,E_s on S, and write
\[
 E_i=b_iO+\lambda_i+d_iF.
\]
Then b_i≥0, and b_i=0 implies λ_i=0,d_i≥0. Consider the algebra with a **signed** fibre exponent
\[
 \mathcal B=
 \bigoplus_{\substack{\boldsymbol n\in\mathbb N^s\\ k\in\mathbb Z}}
 H^0\!\left(S,\sum n_iE_i+kF\right).                        \tag{3}
\]
Multiplication uses fixed representatives of all these line bundles in the rational function field. This is a direct sum graded by N^s×Z, not a claim that −F has sections.

Put
\[
 b(\boldsymbol n)=\sum n_ib_i,\quad
 \lambda(\boldsymbol n)=\sum n_i\lambda_i,\quad
 d(\boldsymbol n,k)=\sum n_id_i+k.
\]
When b>0 the ratio z=λ/b belongs to the fixed compact rational polytope
\[
 K=\operatorname{conv}\{\lambda_i/b_i:b_i>0\}.               \tag{4}
\]
Indeed the weights n_ib_i/b add to one; the indices of fibre degree zero contribute no λ. If no b_i is positive, all occurring classes are fibre multiples and the argument below reduces to k+Σn_id_i≥0.

Choose finitely many rational affine functions ℓ_j(z)=⟨u_j,z⟩+v_j whose maximum equals κ on K. These are obtained from its finitely many supporting affine pieces on a compact neighbourhood of K. Equations (2) and (4) show that the real parameter support of (3), allowing a multiple when the parameter is rational, is exactly
\[
 \mathcal S=
 \left\{(\boldsymbol n,k):
 n_i\ge0,\quad
 d(\boldsymbol n,k)\ge
 \langle u_j,\lambda(\boldsymbol n)\rangle+
 v_jb(\boldsymbol n)\ \text{for all }j\right\}.             \tag{5}
\]
At b=0 these inequalities say precisely d≥0. Thus S is rational polyhedral, including its zero-fibre-degree part. It is pointed: a line would have all n_i=0, and then both k and −k nonnegative, hence k=0. In particular every rational polyhedral subcone has a finitely generated integral parameter monoid.

A rational parameter in S has an effective multiple. This follows from (2), rational nonnegative solutions in a finite effective presentation, and Pic(S)_Q=N¹(S)_Q. An integral parameter need not have a section in that exact degree; the ensuing argument handles that possibility without filling in nonexistent graded pieces.

## 3. A finite bound on every possible negative section

Let D=Σn_iE_i+kF be any real class in S. For b>0, (1), (2) and κ≥q give
\[
 \frac{D\cdot C_t}{b}
 \ge q(z)-1+q(t)-\langle z,t\rangle
 =q(t-z)-1.                                               \tag{6}
\]
Consequently
\[
 D\cdot C_t<0\quad\Longrightarrow\quad q(t-z)<1.             \tag{7}
\]
Because z belongs to the one compact K, only finitely many lattice points t can occur. Let T be the finite set of lattice points at distance at most √2 from K in the height metric. At b=0, D=dF is nef and has no negative part.

Use the ordinary surface Zariski decomposition D=P_D+N_D for these pseudo-effective real classes. A negative definite set of (−1)-curves on S is pairwise disjoint: two intersecting members have the two-by-two intersection determinant 1−(C·C')²≤0. Therefore the support of N_D consists of disjoint sections. Orthogonality P_D·C=0 at each active section gives
\[
 \operatorname{coeff}_{C_t}N_D=-D\cdot C_t>0.              \tag{8}
\]
Conversely a section outside this support has nonnegative intersection with P_D and with every component of N_D, so it cannot have negative intersection with D. Thus the support is exactly the set of negative sections in (7). We have the global formula on S
\[
 N_D=\sum_{t\in T}\max\{0,-D\cdot C_t\}\,C_t.              \tag{9}
\]
This is a finite sum uniform in all signed k and all n_i≥0 for which D is pseudo-effective. It does not say that S has finitely many negative sections.

Cut S by the finitely many hyperplanes D·C_t=0, t∈T. On each resulting closed rational polyhedral cone, N_D and P_D are rational linear functions of the parameter. They remain additive on that cone. At a wall the coefficient is zero, so either adjoining chamber gives the same decomposition. For integral parameters both N_D and P_D are integral divisors, because (8) is integral.

Every P_D with rational parameter is nef and effective after a multiple. Surface abundance for the fixed klt pair (S,Δ_S) makes that particular rational line semiample. If A is any effective divisor linearly equivalent to an integral D, intersection with the disjoint negative sections forces A to contain N_D with at least the indicated multiplicities. Hence multiplication by the canonical section of N_D gives
\[
 H^0(S,P_D)\ \xrightarrow{\ \sim\ }\ H^0(S,D),              \tag{10}
\]
in every integral parameter degree, including a degree in which both spaces vanish. This follows at the level of actual divisors and sections.

Choose an integral Hilbert basis e_1,...,e_m of one parameter cone. The P_{D(e_j)} are semiample integral lines, and the multisection algebra of finitely many semiample lines is finitely generated. This is Hu–Keel Lemma 2.8, used also in R027. The algebra on that parameter cone is an image of this algebra: send a section in degree (a_1,...,a_m) to its product with the canonical section of Σa_jN_{D(e_j)}, in parameter degree Σa_je_j. Additivity and (10) prove surjectivity in each degree. Taking the finite union of generating sets over the parameter cones proves
\[
                         \mathcal B\text{ is finitely generated}.       \tag{11}
\]
No uniform bound on all effective divisors of S is asserted; K and T depend on the specified finite list E_i.

## 4. Every finite effective algebra on the Fermat source

Let L_1,...,L_s be any effective Cartier divisors on Z. Write their classes uniquely as
\[
 L_i=p^*D_i+a_iH.
\]
R026's integral Picard splitting and generic fibre give a_i≥0 integral. R026's effective formula, with L=F semiample, says that
\[
 E_i=D_i+a_iF\in\operatorname{Eff}(S).
\]
A positive multiple of each E_i is linearly equivalent to an actual effective integral divisor, because its class is rational and Pic(S)_Q=N¹(S)_Q. Replace the L_i independently by such positive multiples and choose the effective representatives E_i. Finite generation is unchanged by these replacements, by the multiveronese property for complete divisorial rings (KKL Lemma 3.1). Thus we may work with the exact line classes
\[
                    L_i=p^*E_i+a_i(H-p^*F).               \tag{12}
\]

Use B from (3). A coefficient section of base degree (n,k) has two auxiliary weights
\[
 (\,k+\mu(\boldsymbol n),-\mu(\boldsymbol n)\,),\qquad
                  \mu(\boldsymbol n)=\sum a_in_i .
\]
Give each u_j weight (0,1) and v weight (−1,1). In
\[
 \mathcal A=
 \mathcal B[u_1,\ldots,u_{r-1},v]/
       (u_1^r+\cdots+u_{r-1}^r+\sigma v^r),               \tag{13}
\]
the coefficient σ is in base degree (0,r), since it is a section of rF. Every term of the relation has auxiliary weight (0,r). Thus the quotient has a well-defined Z²-weight grading and still has its nonnegative n-grading.

Divide monically by u_1^r. A normal-form monomial with v exponent j has zero auxiliary weight exactly when
\[
             k=j-\mu(\boldsymbol n),\qquad
             \text{total coordinate degree}=\mu(\boldsymbol n).         \tag{14}
\]
Consequently the zero-weight subalgebra, with its n-grading, is
\[
 \mathcal A_0=
 \bigoplus_{\boldsymbol n\in\mathbb N^s}
 H^0\!\left(Z,\sum n_iL_i\right).                         \tag{15}
\]
Indeed its coefficient in (14) is H⁰(S,Σn_iE_i+(j−μ)F), exactly the R026 section formula for Σn_iL_i. The same monic formula identifies multiplication, not just the dimensions of the pieces.

The algebra A is finitely generated by (11). Choose finitely many generators homogeneous in the two weights and the n-grading. The zero-weight subalgebra of the polynomial algebra on those generators is generated by the integral monoid of nonnegative exponent vectors of total weight zero, which is finitely generated by Gordan's lemma. Any weight-zero element of the quotient has a weight-zero polynomial lift, by taking that weight component of a lift. Therefore A_0 is finitely generated. This proves the asserted property for every finite effective collection on Z.

The argument must retain **signed** k in (3). Replacing that ring by the nonnegative fibre ring in R027 would fail for L_i=H−p*F and for other effective divisors outside the movable cone. Conversely the present proof uses a fixed finite E_i list throughout, and gives no finite set of generators for the full Cox ring.

For comparison, the entire effective cone of Z also has an actual translation cover:
\[
 \operatorname{Eff}(Z)
   =p^*\operatorname{Eff}(S)+\mathbb R_{\ge0}(H-p^*F).
\]
The Mordell–Weil group fixes H,F and acts as in R027. A covering cell for Eff(S), obtained by λ/b in a closed fundamental lattice parallelepiped, together with H−p*F gives a rational polyhedral covering cone upstairs. This additional fact is not needed to replace the movable premise in the criterion.

## 5. The precise finite-geography input

Here is the sole general finite-generation-to-model input. For a projective Q-factorial variety, a finitely generated rational divisorial cone containing an ample divisor and spanning N¹ has a finite rational polyhedral subdivision with Q-factorial optimal models, provided its interior divisors are gen. The transforms of the closed pieces are semiample. A divisor is gen when every numerically equivalent rational divisor has a finitely generated section ring. We use KKL, Theorem 5.4; its Corollary 3.4 identifies the nef and movable cuts of a finitely generated cone, and its Theorem 3.2 makes asymptotic orders linear on finitely many pieces. The closed-piece statement in Theorem 5.4(3) is checked on PDF p.20, including the closure bar.

In the criterion, gen is paid. On a given finitely generated multisection cone, any rational diagonal section algebra is finitely generated by the same monoid argument. Pic(X)_Q=N¹(X)_Q makes any numerically equivalent rational divisor Q-linearly equivalent to it, so a Veronese of the two complete rings is isomorphic. This uses hypothesis 1; finite generation by itself would not imply the needed model theorem.

All rational cones of numerical classes below can be represented in a finite-dimensional space of actual Q-divisors. Rational effective numerical classes have effective rational witnesses: choose a finite effective presentation and solve its rational nonnegative linear equations. Numerical and rational linear equivalence then identify the chosen actual lines. Adjoining finitely many ample effective representatives permits the geography theorem in every application. Positive scalings, restriction to rational submonoids and passing from a multigrading to its divisor monoid preserve finite generation.

The resulting finite closed numerical pieces are images of the finite divisor cones. Projection preserves rational polyhedrality. Full-dimensional pieces in the divisor cone have numerical image containing an open subset of the numerical support. This is useful when selecting a big moving point.

## 6. A finite family of small semiample cones covers the movable covering cell

Apply the criterion's hypothesis 3 and choose a full-dimensional rational cone A generated by ample effective Cartier classes. Set P'=P+A. It is contained in C_B(X), contains ample classes and spans N¹. Hypothesis 2 and §5 give finite closed rational pieces Q_i covering P', with markings
\[
                       \psi_i:X\dashrightarrow X_i.
\]
It is enough to use the closures of the full-dimensional pieces; they cover P'. Choose in each such piece a rational interior class. Its numerical class is big and movable. Under the finite-generation assumption a divisible representative has no fixed prime, by the movable cut in KKL Corollary 3.4 (equivalently the vanishing of prime asymptotic orders).

The marking ψ_i is small. It is a birational contraction by the optimal-model theorem, hence it extracts no divisor. If it contracted a source prime, negativity for this divisor would require a strictly positive exceptional coefficient on a common resolution. A member of a movable multiple avoiding that source prime has effective target strict transform, whose Cartier pullback has nonnegative coefficient there. Its source coefficient is zero, a contradiction. Thus no source prime is contracted either. The transformed Q_i is generated by semiample rational lines on X_i. The small models remain klt and neutral with the strict original boundary, by the actual adjoint pullback and crepancy argument in Main R020 §3.

We have obtained, under actual marked small maps,
\[
 P\subset\bigcup_iQ_i,\qquad
 Q_i\subset C_B(X),\qquad
 (\psi_i)_*Q_i\subset\operatorname{Nef}(X_i)\cap
                                  \operatorname{Eff}(X_i).             \tag{16}
\]
All inclusions in (16) hold for every real point of the closed pieces. Their rational rays have actual semiample multiples on the indicated model.

## 7. Ordinary A on all small models and finite small-model types

We recall the comparison needed here. A small birational map between Q-factorial projective varieties that sends an ample real class to a nef real class is an isomorphism. On a common resolution, the difference of the two pullbacks is exceptional on both sides. One sign is nef over the first projection and the other over the second; the negativity lemma forces equality. Ampleness then makes one projection constant on the fibres of the other, yielding a small birational morphism to the Q-factorial target. Such a morphism is an isomorphism: an ample rational line equals the pullback of its rational Cartier pushdown and cannot be positive on a contracted curve.

Fix any marked Q-factorial small model δ:X⇢Y of the pair. Conjugating the actual subgroup in hypothesis 3 gives genuine coefficient-preserving pseudo-automorphisms of Y. Transport (16) to Y. For any ample real class x on Y, its transform back on X belongs to C_B(X). An actual group element takes that class into some Q_i. The resulting small map
\[
                         Y\dashrightarrow X_i
\]
takes x to a nef class and is therefore an actual isomorphism of pairs. This already proves that the unmarked Q-factorial small models have only finitely many types.

For each index i for which this happens, choose one such actual isomorphism Y→X_i and pull the semiample cone (ψ_i)_*Q_i back to Y. The conical hull P_Y of the finitely many resulting cones is rational polyhedral and lies in C_A(Y). Any other occurrence of the same i differs from the chosen occurrence by an actual regular automorphism of the pair Y. Therefore
\[
                    \operatorname{Amp}(Y)\subset
                       \operatorname{Aut}(Y,\Delta_Y)\,P_Y.             \tag{17}
\]

We now justify all-real boundary coverage. The finite-effective algebra property passes across a small modification by equality of complete section spaces at the common prime valuations. Pic(Y)_Q=N¹(Y)_Q as well: the klt models have rational singularities, and the irregularity of a resolution is birationally invariant; Pic(X)_Q=N¹(X)_Q gives irregularity zero. The numerically trivial part of Pic modulo Pic⁰ is torsion.

Let x be any real class in C_A(Y). Its finite actual effective presentation gives a rational effective cone T containing x. Adjoin an ample effective divisor. Finite generation and KKL Corollary 3.4 make T∩Nef(Y) rational polyhedral, with actual semiample rational generators. Thus
\[
 C_A(Y)\subset
 \operatorname{cone}\bigl(\operatorname{Nef}(Y)\cap N^1(Y)_{\mathbb Q}\bigr)
 =:\operatorname{Nef}^{+}(Y).                             \tag{18}
\]
The nef cone is pointed and the faithful group preserves the numerical lattice. Looijenga's polyhedral-type theorem applied to (17) says that the orbit of P_Y covers Nef⁺(Y). Every such translate lies in C_A(Y), proving the reverse inclusion in (18) and exact coverage of C_A(Y), including all its real boundary points. Its dual Dirichlet construction, with a rational dual-interior functional having trivial stabilizer, yields the stipulated ordinary rational polyhedral domain for the full faithful regular group.

The application only needs the rational hull in (18). It does not replace an ineffective irrational nef limit by an effective class.

## 8. Every weak pair and every normal connected target: A and C

Sections 6–7 give the exact conjunction S(X,Δ) in Main R020 Theorem 1: finitely many unmarked Q-factorial small models, with ordinary A on every one. That reviewed theorem applies over the absolute base point. It gives finitely many original weak pairs, ordinary Cartier A on each, finitely many normal connected contraction targets from all of them, and ordinary Cartier A on every such target.

For clarity, its mechanism retains all the quantifiers needed here. Given any nonextracting weak marking X⇢W, pull an actual ample W-polarization to a common resolution and push to X. Its complete section ring agrees with the W ring at all degrees by prime inequalities, and its system is big and movable. A small big-divisor program gives an actual small model X' with a connected birational morphism X'→W. All further connected targets from W are then connected targets from X'. The finite-type and ordinary nef assertions on those targets use actual regular source maps and equality of contraction fibres, as in the connected-target theorem of Main R019 incorporated in R020. No factoriality of W or of the lower target is assumed.

This invocation supplies A and C, not B. The latter is proved in the next two sections, using the stronger algebra property that was unnecessary for R020's big-polarization reduction.

## 9. Finite effective algebras on every weak model

Let φ:X⇢Y be any of the nonextracting weak markings. For any finite list of effective Cartier divisors L_i on Y, choose a common resolution α:R→X, β:R→Y and put
\[
                       D_i=\alpha_*\beta^*L_i.
\]
Each D_i is an actual effective rational Cartier divisor on the Q-factorial X; clear its index. For every nonnegative multidegree n there is an equality inside the common rational function field
\[
 H^0\!\left(X,\sum n_iD_i\right)
   =H^0\!\left(Y,\sum n_iL_i\right),                       \tag{19}
\]
after the common index clearing. A section on Y pulls to an effective divisor on R and pushes effectively to X. Conversely every Y-prime is a retained X-prime by nonextraction, so the X section inequalities imply the Y inequalities. Normality supplies the section on Y. The choices are compatible with multiplication, so (19) is equality of complete multisection algebras. Positive scaling does not change finite generation.

Hypothesis 2 therefore holds on every weak model for its Cartier divisors, including a nonfactorial Y. On a Q-factorial weak Y the gen requirement also holds: klt rational singularities and birational invariance again give Pic(Y)_Q=N¹(Y)_Q. In the concrete family, these Y are canonical with actually trivial Cartier canonical class. Indeed the nowhere-zero rational volume form on Z has order zero on every retained Y-prime, and its discrepancies on a common resolution are nonnegative. This gives the same canonical divisor and no loss of the weak-pair hypothesis.

The equality (19) is used on actual divisors. A numerical pushforward between arbitrary nonfactorial spaces has not been assumed.

## 10. All-real movable classes on a weak model have small nef models

Fix a Q-factorial weak pair (Y,Δ_Y), and let
\[
                         x\in C_B(Y)
\]
be arbitrary, with real coefficients. Choose a finite rational effective cone T containing x and a full-dimensional ample effective cone A. Apply §5 to T'=T+A, using §9. There are finitely many closed rational geography pieces.

Write the geography as its disjoint relatively open strata N_i with closed polyhedral closures Q_i. Retain a stratum precisely when N_i itself contains a rational class in the actual moving cone. Its marking is optimal at that point, and hence is small by the same avoid-a-prime argument as in §6. The transform of the entire Q_i is semiample and nef on that fixed small model. Every rational moving point of T' belongs to one N_i and thus is covered by a retained Q_i. A lower-dimensional N_i is included by exactly the same test. We do not infer smallness of a marking merely from a moving point on the boundary of its closure, where its negativity could become zero.

Choose h in the interior of A. Since the actual moving cone is full-dimensional and convex, x+εh is an interior moving point for every ε>0. It also belongs to the interior of T'. Approximate it by rational points in this open intersection. A finite union of closed retained cones is closed, so it contains x+εh, and then x as ε decreases to zero. Consequently x lies in one retained cone and is nef and effective on one actual Q-factorial small model of Y. This works for nonbig irrational boundary points. In particular
\[
 C_B(Y)=
 \bigcup_{\psi:Y\dashrightarrow Y'\ {\rm small}}
          \psi^*C_A(Y').                                \tag{20}
\]
For the reverse inclusion, a finite real sum of semiample rational rays on a small model transforms to an actual moving finite sum, hence to C_B(Y). For an arbitrary C_A class on a small model, its finite effective cone nef cut from §7 supplies such semiample rays. Thus no abundance assertion outside the proven finite-algebra hypotheses enters (20).

The finite-union argument is necessary. Merely putting x in the convex hull of cones from different small models would not show that x is nef on a single model.

## 11. Ordinary B on every weak model

All small models of Y are weak models of X by composition, and §8 gives finitely many unmarked pair types among them. Choose one marked small representative
\[
                         \psi_j:Y\dashrightarrow Y_j
\]
for each such type. Every Y_j has ordinary A by §8. Let A_j be its rational effective nef domain.

By (20), an arbitrary x∈C_B(Y) becomes nef and effective on some small model Y'. Choose an actual isomorphism of pairs from Y' to the relevant Y_j, then an actual automorphism of that pair taking the class into A_j. Composing with ψ_j^{-1} gives an actual coefficient-preserving pseudo-automorphism of Y. Therefore the conical hull
\[
                     P_B=\operatorname{cone}\bigcup_j\psi_j^*A_j
\]
is a rational polyhedral cone contained in C_B(Y), and its orbit under the **full actual** PsAut(Y,Δ_Y) covers C_B(Y) on every real point.

In the absolute numerical space the closed movable cone is full-dimensional and pointed, being contained in the pointed pseudo-effective cone. The faithful group preserves an integral numerical lattice. Looijenga's polyhedral-type and ordinary-domain construction gives ordinary B, with precisely the whole-closed-translate/interior separation required in the original convention. The obtained rational hull is identified with the actual effective intersection by the exact cover, rather than presumed in advance.

For a non-Q-factorial weak Y choose a projective small Q-factorialization Y^q→Y. It is itself a weak model of X, so the preceding argument applies to Y^q. I002 identifies the intrinsic Weil numerical spaces, finite-real effective and movable cones, and the full actual pseudo-groups. This gives ordinary intrinsic Weil B on Y. Its Cartier A is already provided by §8. We make no claim that every pseudo-automorphism of a nonfactorial Y acts on its original Cartier numerical subspace.

This completes the finite-algebra criterion. For the concrete Z, §4 proves its algebra premise, R026 its Picard premise, and R027 its all-real actual movable cover. The criterion therefore gives the stated full absolute weak-model and target package for that family.

## 12. Remaining scope and next mathematical test

The result does not make arbitrary Calabi–Yau effective multisection rings finitely generated. Hypothesis 2 is a substantial effective boundary condition; adjoining ample divisors to a nonbig class is exactly where unproved good-model or semiampleness assertions would otherwise enter. The uniform finite-section bound (7) is special to the rational elliptic lattice and its disjoint (−1)-negative parts.

The full Cox ring in this family remains infinitely generated because the surface has infinitely many section rays and R026 identifies its Cox ring as the zero-H-degree part. There is no contradiction: each of the finite algebras above controls one specified coefficient cone, and the finitely many possible negative sections depend on that cone.

The immediate extension to test is a rational elliptic base with reducible fibres. Its negative part may contain intersecting (−2)-components as well as sections. A viable extension needs a finite list of these components, a uniform bound for all section cosets, rational inverses of their intersection matrices, and an integral common denominator on every coefficient cone. Another route is a higher-dimensional base with a paid finite negative-part decomposition. Neither extension is asserted here. The independent relative calculation for the original P¹ base is separate from this absolute theorem.

Universal A/B/C, the arbitrary-dimensional zero-boundary core and arbitrary original relative bases remain OPEN. This Main manuscript adds no worker round.

## 13. Sources and exact operative files

The signed-fibre finite-generation argument, its two-weight Fermat transfer and the full weak-model synthesis are the deductions in this note.

* R027, main/fermat_movable_thresholds_and_elliptic_base_r027.md, SHA256 caa857a17878db9f70d0d8f6b1c4ee46c68e1ec1be0e305e99be473c5bcd45fc: actual elliptic lattice, attained locally finite κ, nef and movable source cover, and its exact scope.
* R026, main/fermat_class_groups_cox_rings_and_dream_models_r026.md, SHA256 931dadc60c99e4d6e57af39131b4234d78b30b5b0d841553d0f1763c363b42b0: integral Picard splitting, complete section formula and effective cone.
* R020, main/relative_small_models_standard_boundary_core_r020.md, SHA256 d68d6f8c663d96c0aa8c394ee3ce6a113f5776c8fdece43d121b2aeefd576617: Theorem 1, small-model A and finiteness imply all original weak/connected-target A and C. Its different-author A018 review is already bound.
* I002, independent/weil_descent_002.md, SHA256 d9e355aafe294fae2880aef984b81628742cc420956a1680a5ee10d6d8f8664b: the exact intrinsic Weil small-factorialization interface.
* Kaloghiros–Küronya–Lazić, Finite generation and geography of models, arXiv:1202.1164v3, 26 October 2012, Lemma 3.1, Theorem 3.2, Corollary 3.4 and Theorem 5.4. <https://arxiv.org/pdf/1202.1164v3>
* Hu–Keel, Mori dream spaces and GIT, Lemma 2.8. <https://arxiv.org/pdf/math/0004017>
* Totaro, The cone conjecture for Calabi–Yau pairs in dimension two, Lemma 3.2; surface input as used in R027. <https://www.math.ucla.edu/~totaro/papers/public_html/cone.pdf>
* Looijenga, Discrete automorphism groups of convex cones of finite type, Proposition–Definition 4.1 and Application 4.14. <https://arxiv.org/pdf/0908.0165>

Review especially support (5) at b=0, the uniform finite negative-section set, integer and vanishing graded pieces in (10), both auxiliary weights in (14), the precise closed-piece KKL conclusion, actual isomorphisms in §7, nonextracting multisection equality (19), and the finite **union** argument in §10.


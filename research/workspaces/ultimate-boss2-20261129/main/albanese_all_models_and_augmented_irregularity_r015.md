# All absolute models under Albanese reduction and high augmented irregularity

Author `/root`. Main R015, 2026-11-29. New proof candidate; a fresh different-author audit is required. The proof builds on the exact I002 intrinsic-Weil theorem, Main R010/R013/R014, and the two B012 marked-target manuscripts. Those dependencies retain their own review states. This manuscript supplies neither an arbitrary zero-irregularity cover nor the unrestricted relative conjecture. Main work adds zero worker rounds.

## 0. Statements, hypotheses and conventions

All varieties are normal, integral and projective over the complex numbers. A neutral pair means an effective real klt pair \((X,\Delta)\) with \(K_X+\Delta\equiv0\). Its actual regular and pseudo-automorphism groups preserve every coefficient. Weak models are nonextracting projective birational markings in the original Li-v1 category; their target may be non-\(\mathbb Q\)-factorial and divisors may be contracted. Connected targets include contractions from every such weak model, with the projectivity convention of the original packet. All counts of models are unmarked isomorphism classes of pairs, and all counts of contraction targets are unmarked isomorphism classes of varieties.

For a nonfactorial source use, only where stated, the corrected intrinsic space
\[
 W_{\mathbb Q}(X)=\operatorname{WDiv}(X)_{\mathbb Q}/
 \{D\in\operatorname{CDiv}(X)_{\mathbb Q}:D\equiv0\}.
 \tag{0.1}
\]
I002 identifies this space with \(N^1(X')_{\mathbb Q}\) on any projective small factorialization. It identifies the full actual pseudo-group, finite effective real Weil cone, reflexive movable cone, their closures, and a preserved lattice. Write \(E_X^W\) and \(K_X^W\) for the effective cone and the closed movable cone in this space. This does not assert a Cartier action of every pseudo-automorphism on an arbitrary nonfactorial source. The original Cartier nef assertion is unchanged. When \(X\) is \(\mathbb Q\)-factorial, (0.1) and all the movable assertions are the original ones.

For an integer \(d\ge0\), let \(\mathsf H_d\) be the following hypothesis on **every** \(\mathbb Q\)-factorial neutral pair \((F,\Theta)\) with \(q(F)=h^1(F,\mathcal O_F)=0\) and \(\dim F\le d\):

1. The original effective nef assertion A holds for its full coefficient-preserving numerical regular group.
2. There are finitely many unmarked projective small \(\mathbb Q\)-factorial models of that pair.

The second requirement is a genuine global finiteness hypothesis. The first is required for every pair in the indicated class, so it also applies to all its small models, whose irregularity is zero. No higher-dimensional assertion \(\mathsf H_d\) is supplied here.

**Theorem A (all-model reduction).** Under \(\mathsf H_d\), for every neutral pair \((F,\Theta)\) of dimension at most \(d\) and every abelian variety \(A\), the pair
\[
                 (A\times F,p_F^*\Theta)
\]
has the original Cartier nef domain, the intrinsic effective movable domain, finitely many unmarked weak models, and finitely many connected targets from all those weak models. Every such target has an ordinary domain on its actual effective Cartier nef cone. In the weak-model case the acting group preserves the pushed real boundary; for an arbitrary contraction target it is its full regular group. The same conclusions hold through every finite tower of regular quotients with the actual quotient boundaries, even when some intermediate varieties are nonfactorial and later actions do not lift to earlier stages.

Consequently, in dimension at most \(n\), the full **absolute** A/B/C package, with the stated correction to B on nonfactorial sources, is equivalent to \(\mathsf H_n\). It is enough in \(\mathsf H_n\) to take rational boundaries. For a particular positive-irregularity \(n\)-fold the first Albanese reduction needs only \(\mathsf H_{n-q(X)}\). These assertions do not replace the original relative base by the Albanese base.

**Theorem B (high augmented irregularity).** Suppose a neutral \(n\)-fold \((X,\Delta)\) admits a finite connected quasi-étale cover \(Z\to X\) with
\[
                             q(Z)\ge n-2.
 \tag{0.2}
\]
Then the full original **absolute** A/B/C hold on \((X,\Delta)\), in its original Cartier space. In fact \(X\) is \(\mathbb Q\)-factorial,
\[
                  \overline{\operatorname{Mov}}(X)=\operatorname{Nef}(X),
 \tag{0.3}
\]
and every projective nonextracting birational map from \(X\) to a normal projective variety is a morphism. Thus every weak model and every connected contraction from a weak model is obtained by an actual morphism from this fixed source. The same A/B/C and structural conclusions hold through every finite tower of regular coefficient-preserving quotients of this pair, with the actual quotient boundary at each step.

Equivalently, (0.2) may be stated as \(\widetilde q(X)\ge n-2\), where the supremum defining augmented irregularity runs over finite connected quasi-étale covers. In this setting the integer supremum is bounded by \(n\), so the condition supplies an actual cover. This is a special geometric class in unbounded dimension, not a proof for all neutral pairs.

Every domain here has the original ordinary strength: a closed rational polyhedral domain covers all the stated finite effective real cone, has trivial stabilizer in the faithful group, and its interior meets no nonidentity entire closed translate. Numerical or rational-hull covers alone are not substituted for these targets.

## 1. An exact section-ring observation for nonextracting maps

Let \(\phi:X\dashrightarrow Y\) be a projective nonextracting birational marking of normal projective varieties, with \(X\) \(\mathbb Q\)-factorial. Choose a very ample Cartier divisor \(H\) on \(Y\), sufficiently general so it contains none of the finitely many centres of the \(X\)-prime divisors contracted by \(\phi\). Let \(D\) be its strict transform. It is effective and rational Cartier on \(X\). After a common positive multiple it is integral Cartier. There is an equality of the **actual complete graded section algebras**
\[
                     R(X,D)=R(Y,H),
 \tag{1.1}
\]
with the same multiple on both sides and with the function fields identified by \(\phi\).

Indeed a prime of \(Y\) is a prime valuation on \(X\), by nonextraction, so a section on \(X\) satisfies every prime inequality for a section on normal \(Y\). Conversely a rational section of \(kH\) that satisfies these inequalities is a regular section of the invertible sheaf \(\mathcal O_Y(kH)\), since \(Y\) is normal. It has nonnegative order in a local trivialization at every valuation centred on \(Y\). At a prime contracted from \(X\), the chosen divisor \(H\) has zero order at its centre, so these are exactly the additional inequalities for \(kD\). Thus every downstairs section is upstairs. This works in every divisible degree; varying the section, rather than the fixed choice of \(H\), gives the complete systems. There are only finitely many contracted source primes because the exceptional locus is closed with finitely many irreducible components on a common projective graph.

The same argument shows \(D\) has no fixed prime in its sufficiently divisible complete systems: at a contracted prime choose a target section nonvanishing at its centre; at an uncontracted prime use generation of \(H\). Consequently \([D]\in\overline{\operatorname{Mov}}(X)\), and (1.1) shows it is big. On a common resolution resolving the complete system we have
\[
                      p^*D=q^*H+E,
 \tag{1.2}
\]
where \(E\ge0\) is the fixed divisor of the pulled system. It is exceptional for \(p\), because there were no fixed source primes, and for \(q\), because every target prime occurs already on the source and the systems agree at that valuation. All statements concern actual divisors or line bundles, not just numerical equivalence.

### When the two closed cones coincide

If \(\overline{\operatorname{Mov}}(X)=\operatorname{Nef}(X)\), then \(D\) is nef. In (1.2), \(E\) is \(q\)-exceptional and \(q\)-nef. Negativity gives \(E\le0\); hence \(E=0\). Every \(p\)-contracted curve has degree zero against \(q^*H\), and therefore is contracted by \(q\). The morphism \(q\) is constant on each connected complete fibre of \(p\): a positive-dimensional projective image of a fibre would contain a curve, and ample cuts in a component dominating that curve would yield a curve contradicting the degree test. The image of \((p,q)\) in \(X\times Y\) is thus finite and birational over normal \(X\), hence isomorphic to it. This proves that \(\phi\) is a morphism.

This lemma needs no abundance or semiample boundary assumption. It applies in particular to every weak model. Such a morphism has connected fibres by normality of the target. If its target is also \(\mathbb Q\)-factorial and the marking is small, it is an isomorphism: an ample divisor upstairs, pushed forward to a rational Cartier divisor downstairs, would otherwise pull back to itself and have degree zero on a contracted curve. Thus in this case there is just one small \(\mathbb Q\)-factorial model up to pair isomorphism. The negativity input is [Fujino, Lemma 4.16](https://www.math.kyoto-u.ac.jp/~fujino/fundamental5.pdf).

If the source has an effective nef orbit cover under its actual coefficient-preserving automorphisms, every connected contraction from any weak model is now a contraction from \(X\). Move its pulled-back target ample class into that finite covering cone. Two classes in the relative interior of the same face vanish on exactly the same curves of \(X\); nonnegativity on the whole cone proves the assertion generator by generator. Connected fibres and normal targets give mutual factorization and a unique target isomorphism. There are finitely many faces. In the birational case the marked equality carries the actual pushed boundary to the other one, so it counts pairs as required. This proves both original finitenesses C under (0.3) and A. Self pseudo-automorphisms are regular by the same lemma, so B is A on the same cone and same full faithful group.

## 2. Small models of an abelian product with a zero-irregularity factor

**Product lemma.** Let \((F,\Theta)\) be a \(\mathbb Q\)-factorial neutral pair with \(q(F)=0\), and let \(A\) be an abelian variety. Every projective small \(\mathbb Q\)-factorial model of \((A\times F,p_F^*\Theta)\) is, as an unmarked pair, of the form
\[
                       (A\times F',p_{F'}^*\Theta'),
 \tag{2.1}
\]
where \((F',\Theta')\) is a projective small \(\mathbb Q\)-factorial model of \((F,\Theta)\). After choosing the isomorphism in (2.1), its marking is the identity on the displayed abelian factor times the corresponding birational marking of \(F\). Only an upper bound on unmarked product classes is claimed; different factors might give isomorphic products.

The exact class/Picard computation in Main R013 §4 gives
\[
 \operatorname{Pic}(A\times F)=\operatorname{Pic}(A)\oplus\operatorname{Pic}(F),
 \qquad
 \operatorname{Cl}(A\times F)=\operatorname{Pic}(A)\oplus\operatorname{Cl}(F).
 \tag{2.2}
\]
For recall, take a resolution \(\widetilde F\to F\); klt rational singularities give \(q(\widetilde F)=0\). The mixed Picard terms vanish, so the smooth product Picard group splits. Pushing down strict transforms gives the class-group equality; restriction on the two coordinate fibres gives injectivity. Invertibility of the product reflexive sheaf descends along the faithfully flat projection, giving the Cartier equality. In particular the product is \(\mathbb Q\)-factorial. The smooth product input is [Skorobogatov–Zarhin, Proposition 1.7](https://arxiv.org/pdf/1112.3089); the descent arguments are recorded in the cited local proof.

Let \(\alpha:A\times F\dashrightarrow M\) be one of the specified small models, and take an ample Cartier \(H\) on \(M\). Multiply so its strict transform \(D\) is Cartier. The exact small section comparison and (2.2) give actual line bundles \(L\) on \(A\) and \(N\) on \(F\) such that
\[
 \mathcal O(D)=L\boxtimes N,
 \qquad
 R(M,H)=R(A\times F,D)
       =\bigoplus_{k\ge0}H^0(A,L^k)\otimes H^0(F,N^k).
 \tag{2.3}
\]
The multiplication is the tensor product multiplication, by the external product identification, not merely equality of dimensions.

The divisor \(D\) is big, since its section algebra is that of an ample divisor on the birational model. A big divisor restricts big to a general fibre of either projection: write a positive multiple as an ample divisor plus an effective divisor and choose a fibre not contained in the latter. Its restrictions are the classes of \(L\) and \(N\). Both are big. A big line bundle on an abelian variety is ample: a positive power has an effective divisor, every effective abelian divisor is nef, and a nef big class is positive definite in the Rosati description of the ample cone. This is also the abelian cone computation in [Prendergast-Smith, Proposition 1.2](https://arxiv.org/pdf/1008.4509). Replace the common degree once more so \(L\) is globally generated, or very ample.

The last ring in (2.3) is finitely generated, because \(H\) is ample on \(M\). Fix \(a\in A\) and a trivialization of \(L\) at \(a\). Evaluation at \(a\) gives a multiplicative surjection of graded rings
\[
    \bigoplus_{k\ge0}H^0(A,L^k)\otimes H^0(F,N^k)
                   \longrightarrow \bigoplus_{k\ge0}H^0(F,N^k).
 \tag{2.4}
\]
Surjectivity holds in every degree, since global generation supplies a section of \(L\) nonzero at \(a\) and its powers. Thus \(R(F,N)\) is finitely generated. Put \(F'=\operatorname{Proj}R(F,N)\). This is normal: a complete section ring of an integral Cartier divisor on a normal variety is integrally closed in its graded fraction field, as follows from the defining prime valuation inequalities; normality passes to its degree-zero affine Proj charts. Bigness of \(N\) makes the associated rational map \(F\dashrightarrow F'\) birational.

The Proj of the Segre product in (2.3) is the product of the two Projs. To see this without a generation assumption, pass to a common Veronese so both finitely generated section rings are generated in degree one. Their homogeneous equations give the usual Segre embedding of the two projective schemes; its homogeneous ring is their diagonal tensor product. Veronese changes neither Proj nor the rational marking. Since \(L\) is ample, \(\operatorname{Proj}R(A,L)=A\). Hence
\[
                         M\simeq A\times F'
 \tag{2.5}
\]
with the indicated product rational map from the original product. This proves the assertion about the marking, after selecting this target isomorphism; it does not require that an initially chosen presentation of \(M\) use the identity marking on \(A\).

Smallness of \(\alpha\) implies smallness of \(F\dashrightarrow F'\). Indeed an extracted or contracted factor prime pulls back to an extracted or contracted product prime; conversely the isomorphism of the product rational map in codimension one gives the isomorphism of the factor map there. Rational factoriality of \(M\) implies rational factoriality of \(F'\): pull any prime Weil divisor from \(F'\) to its product, take a Cartier multiple, and descend invertibility of the corresponding reflexive sheaf along the faithfully flat projection. The strict boundary on \(M\) is \(p_{F'}^*\Theta'\). Small numerical comparison and two-sided negativity make its log pullback equal to that on \(A\times F\); hence it is klt and neutral. Restriction to the factor, using \(K_A\sim0\), gives these properties for \((F',\Theta')\). Its rational singularities and a common resolution give \(q(F')=q(F)=0\).

Conversely every indicated small factor model gives a product small model. Thus finite factor small models imply finite product small models. On every product representative the exact nef/effective splitting in Main R013 §4, the abelian cover of Prendergast-Smith, and the assumed factor cover give a finite effective nef cone covering the ample interior under actual product automorphisms. Main R010 upgrades that actual dense/interior cover to the entire finite effective real nef cone and an ordinary domain for the full coefficient-preserving group. Equivalently one can use the exact product of the two full covers first. The existence of automorphisms mixing isomorphic factors cannot reduce this coverage: the full group contains the displayed product group.

## 3. Marked-cone quotient descent with a nonfactorial source

Here is the extension of B012 needed to use the actual Albanese cover. Its input is deliberately stronger than a single movable domain.

**Marked-source hypothesis \(\mathsf S(X,\Delta)\).** There are finitely many unmarked projective small \(\mathbb Q\)-factorial models of \((X,\Delta)\), and the original actual effective nef assertion A holds on each such model for its coefficient-preserving regular group. The source \(X\) itself need not be factorial. A projective small factorialization exists for a klt pair.

**Proposition.** If \(\mathsf S(X,\Delta)\) holds for a neutral pair and \(G\subset\operatorname{Aut}(X,\Delta)\) is finite, with actual quotient pair \((Y,\Delta_Y)\), then:

* \(Y\) has finitely many weak models and finitely many connected targets from all those models, with the marked refinement up to descents of actual centralizing source maps.
* Every such target has an ordinary domain on its actual effective Cartier nef cone, with the coefficient-preserving group for a weak target.
* \(\mathsf S(Y,\Delta_Y)\) holds again; \(Y\) also has its original Cartier nef domain and its intrinsic effective movable domain.

This is an absolute proposition. It does not assert that a finite action on \(X\) acts regularly on a chosen small factorialization, or that \(Y\) is factorial.

### 3.1. The actual source, its small models and the fixed slice

Choose once a projective small factorialization \(X'\to X\) with crepant real boundary. I002 gives the numerical identification (0.1) and the identification of the actual coefficient-preserving pseudo-groups, including all integral divisor valuations. Any other small \(\mathbb Q\)-factorial model of one of \(X,X'\) is such a model of the other. On each of the finitely many representatives choose its actual effective nef covering cone. Mark them in
\[
                   V=W(X)=N^1(X'),\qquad K=K_X^W.
\]
Their translates by \(\Gamma=\rho(\operatorname{PsAut}(X,\Delta))\) cover a dense subset of \(\operatorname{int}K\). This is precisely the big-adjoint argument in B012, all-weak-targets §4, applied to \(X'\): a rational big movable class has an effective representative; a small effective perturbation of a rational neutral klt boundary has a big klt adjoint; BCHM gives its small nef model. Transport that model to one of the representatives and use its actual regular nef cover. This argument needs no good model for a nonbig class. All the finitely many marked cones are actually effective on \(X'\), and nef on their chosen models.

The cone \(K\) is pointed and full dimensional, by its identification with the absolute closed movable cone of the projective \(X'\). The group preserves the intrinsic integral Weil lattice. The actual finite \(G\) acts on \(V\) but its action on \(X'\) may be only pseudo-regular. Its invariant subspace contains a point of the ambient movable interior: average an ample Cartier class of \(X\). Such a class is interior in \(W(X)\), because for a Weil basis \(D_j\), sufficiently large \(m\) makes all reflexive sheaves \(\mathcal O_X(mH\pm D_j)\) globally generated. Their classes lie in the reflexive moving cone and surround \(m[H]\). This is an ambient interior assertion, not an assertion that the pullback of \(H\) is ample on \(X'\).

Main R013 §§1–3 supplies exactly the intrinsic finite-pullback equalities and actual centralizer theorem:
\[
 q^*:W(Y)\simeq V^G,\quad
 q^*E_Y^W=E_X^W\cap V^G,\quad
 q^*K_Y^W=K\cap V^G,
 \qquad
 [C_\Gamma(\rho G):\rho(C_{\operatorname{PsAut}(X,\Delta)}(G))]<\infty.
 \tag{3.1}
\]
The kernel correction in this theorem is performed on the **actual normal source \(X\)**, where its intrinsic numerical kernel is regular and a closed algebraic group of finite type. It is not performed in an arbitrary regular subgroup on \(X'\). Finite \(G\) need not be numerically faithful. Thus the fixed-cell argument and Looijenga's finite-intersection property used in B012 give a finite list of rational pieces
\[
                          R\subset V^G\cap K
\]
and one actual marking \(\eta_R:X\dashrightarrow M_i\) to a projective small \(\mathbb Q\)-factorial model for each piece, nef on that model, covering a centralizer covering cone including all of its outer faces. These pieces can be taken inside the effective cone, since they are intersections with the effective initial marked cones. The markings are genuine small maps of the prescribed source; no regular lift of \(G\) to \(M_i\) is used.

### 3.2. Normalization of every quotient weak model

Take an actual weak marking \(Y\dashrightarrow W\) and a connected contraction \(W\to T\). Neutrality and nonextraction give crepancy by the same exceptional-difference and two-sign negativity argument as Main R014. Normalize \(W\) in the field \(\mathbb C(X)\) with its specified extension of \(\mathbb C(Y)\); call the result \(Z\). It is finite and normal, has the original regular deck action, and \(Z/G=W\). The prime-DVR argument in B012 §1 uses only normality of the original \(X,Y\). It shows that each \(Z\)-prime was an \(X\)-prime with the same ramification index and the same coefficient in the actual pulled boundary. Thus the pulled boundary on \(Z\) is the effective strict transform of \(\Delta\), its adjoint is real Cartier and neutral, and the finite discrepancy formula makes the pair klt.

The marking \(X'\dashrightarrow Z\) is also nonextracting because \(X'\) and \(X\) have the same prime valuations. Their neutral log pullbacks are equal. Prescribe the finitely many prime valuations on \(X'\) missing on \(Z\). Each has log discrepancy \(1-\operatorname{coeff}\Delta_{X'}\le1\). BCHM extraction, as in B012 §1, gives a projective \(\mathbb Q\)-factorial \(M\to Z\) extracting exactly these primes. Its marking from \(X'\), hence from \(X\), is small. Nothing requires this chosen extraction to be equivariant.

Take the connected Stein factor \(Z\to V_T\to T\). The regular deck group acts on \(V_T\), and \(V_T/G=T\) by the invariant direct-image algebra and connectedness of \(W\to T\). A target ample Cartier divisor pulls back to an actual generated line on \(M\). Its strict class on \(X\) is rational in \(K\cap V^G\), even when it is only a Weil divisor there: codimension-one pullback of the dominant rational map to \(T\) is \(G\)-invariant. By (3.1) an **actual** centralizing map reduces this class to one of the pieces \(R\).

On a common resolution of \(M\) and its chosen \(M_i\), the pullbacks of this same actual target line and its strict transform are equal by nefness on both sides and two-sided negativity. The target morphism is constant on the other resolution fibres and factors onto \(M_i\). Its connected first map has exactly the zero-curve set determined by the relative-interior face of \(R\). As in B012 §3, two occurrences on the same face give the same marked upstairs target. Dominance of the source rational maps makes the resulting target isomorphism \(G\)-equivariant, though \(M_i\) itself has no stipulated regular deck action. Quotienting gives the marked isomorphism of the downstairs targets. This proves finiteness of all weak pairs and all connected targets, with their original boundary markings in the birational case.

Every step after taking the intrinsic invariant class is now on the \(\mathbb Q\)-factorial marked models \(M,M_i\), exactly as in the full B012 proof. Thus nonfactoriality of \(X\) does not enter a hidden Cartier pullback or an unproved equivariant extraction.

### 3.3. Actual nef domains on every target and persistence

Fix one marked map \(Y\dashrightarrow W\to T\) and vary every rational ample class on this same \(T\). The construction has finitely many labels \((R,F)\), where \(F\) is the face containing the reduced class in relative interior. For one occurrence of a label fix the actual morphism
\[
                           h_0:M_i\longrightarrow V_0\longrightarrow T.
\]
Pullback by the surjective morphism \(h_0\), followed by the small intrinsic identification, gives a rational injection
\[
           j_0:N^1(T)\longrightarrow W(X),\qquad j_0(d)=\eta_R^*h_0^*d.
 \tag{3.2}
\]
Injectivity and the converse nef test follow by lifting curves with ample cuts. The cone \(j_0^{-1}(R)\) is rational polyhedral and nef on \(T\). A second occurrence with the same fixed original map and same label gives an isomorphism of its connected normalized target with the first. The marked equality forces equivariance, so it induces a regular automorphism of \(T\) relating the two polarizations. In the birational case this automorphism preserves the pushed real coefficients. Thus these finitely many preimage cones cover all rational ample classes up to a genuine subgroup of the indicated full target automorphism group. The algebra and markings are exactly those of B012, towers-and-target-nef §1; they require no Cartier interpretation of all of \(W(X)^G\).

For clarity the effectivity step remains valid here. A rational ray of \(j_0^{-1}(R)\) gives an effective rational divisor \(E\) on the \(\mathbb Q\)-factorial \(M_i\) numerically equal to \(h_0^*d\). Write \(h_0=bv\), with \(v\) connected and \(b\) finite with the displayed regular quotient action. Take a rational neutral klt boundary \(B_0\) on \(M_i\). Both \(K+B_0\) and \(K+B_0+\epsilon E\) are numerically trivial over \(v\) for small rational \(\epsilon>0\). Hacon–Xu Corollary 1.6 makes both rationally linearly trivial over \(v\); subtracting descends a Cartier multiple of \(E\) to an actual line on \(V_0\). Its canonical section descends by \(v_*\mathcal O=\mathcal O\). The orbit sum and local finite Cartier norm give an actual effective Cartier multiple of the numerical class \(d\) on \(T\), including when \(T\) is nonfactorial.

In the reverse direction, pull a finite effective real Cartier presentation of a nef class on \(T\) to \(M_i\). The fixed-model nef polytope for small klt effective perturbations of \(B_0\) expresses it as a real combination of rational nef classes on the same finite support. Curve lifting makes those classes nef on \(T\). If the original effective real Cartier divisor was expressed with Weil prime coefficients, the finite-support Cartier locus is rational linear; decompose its nonnegative cone into rational rays and clear indices first. Thus on this target the rational nef hull equals the original finite effective real nef cone. These are the full effectivity details of B012's target theorem, and use [Hacon–Xu, Corollary 1.6](https://arxiv.org/pdf/1107.4149), not nonvanishing of an arbitrary unrepresented nef class. Looijenga gives ordinary separation for the faithful full target group, as in that theorem.

Every small \(\mathbb Q\)-factorial model of \(Y\) is one of its weak models. To see this even if \(Y\) is nonfactorial, its small transform has real Cartier adjoint by factoriality; the difference of pullbacks is exceptional and numerically zero over the target, and hence zero. Curve lifting gives neutrality and the same crepant equality gives kltness. The just-proved finite weak count and effective nef assertion on each target therefore imply \(\mathsf S(Y,\Delta_Y)\). The identity target gives A on \(Y\). Finally the dense effective marked cones on \(X'\) give its full effective movable cover by Main R010; I002 transports it to \(W(X)\), and Main R013 descends it to \(W(Y)\), with the required full actual group and ordinary separation. This proves the proposition.

The same argument, beginning with the trivial finite group, shows that \(\mathsf S(X,\Delta)\) by itself implies the full absolute package on \(X\) and its targets. Since \(\mathsf S\) persists, induction gives the claimed finite quotient towers. No uniform bound over different towers or over different initial varieties is asserted.

## 4. The dimension induction, including all small models

We prove that \(\mathsf H_d\) implies \(\mathsf S(A\times F,p_F^*\Theta)\) for every neutral \(F\) of dimension at most \(d\) and every abelian \(A\). The induction parameter is \(\dim F\); the dimension of the accumulated abelian factor is unrestricted.

If \(q(F)=0\), choose a projective small factorialization \(F'\to F\). It is crepant with its actual real boundary, and rational singularities give \(q(F')=0\). The product \(A\times F'\to A\times F\) is small, projective and \(\mathbb Q\)-factorial by (2.2). Its small \(\mathbb Q\)-factorial models are exactly those of the latter source under this marking. The product lemma expresses every one as \(A\times F_i\) for a small factor model. The finite factor count is the second clause of \(\mathsf H_d\). Every \(F_i\) is again a neutral zero-irregularity pair of the same dimension, so the first clause supplies its actual nef domain. The last paragraph of §2 supplies it on the product. This proves \(\mathsf S\) in the zero-irregularity case, without assuming it.

If \(q(F)>0\), use the genuine homogeneous Albanese presentation from Xu, in the exact real-boundary form proved in Main R013 §5:
\[
   (B\times F_1,p_{F_1}^*\Theta_1)\longrightarrow(F,\Theta)
                  =(B\times F_1,p_{F_1}^*\Theta_1)/H,
 \tag{4.1}
\]
where \(B\) is abelian of dimension \(q(F)\), \(H\) is a finite regular group acting diagonally with translations on \(B\), the map is finite étale, and
\[
                      \dim F_1=\dim F-q(F)<\dim F.
\]
The pair on \(F_1\) is effective real klt and neutral. The construction uses a rational klt neutral boundary on the same support and with the same equality partition of coefficients. The connected acting group fixes every support component and hence the original real coefficients. Its pulled real boundary is vertical, by translation invariance. Thus (4.1) is a presentation of the actual marked real pair, not merely an auxiliary rational pair. The published inputs are [Xu, Theorems 3.1 and 4.5](https://arxiv.org/pdf/1611.01804), with numerical-zero abundance for the rational auxiliary boundary.

By induction \(\mathsf S(A\times B\times F_1,p_{F_1}^*\Theta_1)\) holds. The proposition in §3 applies to the actual finite regular quotient giving \(A\times F\). It gives \(\mathsf S\) there. This is the point for which nonfactorial sources had to be treated: neither \(F_1\) nor its product was assumed factorial, and a regular action on a chosen small model was not supplied by Xu.

The dimension strictly decreases at every positive-irregularity step, so this induction terminates. The trivial-group case and the tower conclusion of §3 give all assertions of Theorem A.

For dimension at most \(n\), the full absolute A/B/C clearly imply \(\mathsf H_n\) on their zero-irregularity \(\mathbb Q\)-factorial subfamily. Conversely apply the proved result with \(A\) a point. Rational boundaries suffice: Main R014's single rational approximation preserves the coefficient equality partition and every real weak target, with an injection of unmarked pair classes into those for the rational boundary. In particular the finite small-model count transfers, and the nef cone and exact coefficient-preserving group are unchanged. One may also check this restricted step directly, since all small target models here are factorial. The approximation changes neither the underlying variety, its dimension, nor its irregularity. Thus rational \(\mathsf H_n\) supplies the real \(\mathsf H_n\) used in the induction.

For a given \(X\) with positive irregularity, begin at (4.1); its first residual factor has dimension \(n-q(X)\). The same proof therefore needs only \(\mathsf H_{n-q(X)}\), not the hypotheses in all smaller dimensions of the total abelian product separately. For an arbitrary zero-irregularity source of dimension \(n\) there is no strict decrease. That is precisely the remaining source problem; this induction cannot bootstrap \(\mathsf H_n\) from \(\mathsf H_{n-1}\) in that case.

## 5. Finite quasi-étale covers of high irregularity

First \(\mathsf H_2\) is unconditional. A projective small birational marking between normal \(\mathbb Q\)-factorial surfaces is an isomorphism: use a common resolution and note that a nontrivial exceptional locus of a birational surface morphism contains a curve divisor. Thus the small-model count is one up to pair isomorphism. The nef assertion is [Totaro, Theorem 4.1](https://arxiv.org/pdf/0901.3361); the zero- and one-dimensional cases are elementary. His finite-support coefficient convention, if phrased with support stabilizers, is passed to the coefficient-preserving subgroup by its finite index and the finite coset hull before choosing an ordinary faithful domain. Alternatively use the exact real-boundary comparison in Main R014. The abelian input used throughout is [Prendergast-Smith, Theorem 0.1](https://arxiv.org/pdf/1008.4509).

When \(q(U)\ge\dim U-2\), the first residual factor of (4.1), or \(U\) itself if its irregularity is zero, has dimension at most two. Theorem A and \(\mathsf H_2\) give all absolute assertions including every weak target. There is also the stronger geometry (0.3), already proved for this high-irregularity class in Main R013 §7: every final zero-irregularity factor has dimension at most two and is factorial over \(\mathbb Q\); its product with the accumulated abelian factor is factorial by (2.2). Both nef and closed movable cones are the same on surfaces and on abelian varieties and split on these products. Passing backwards through (4.1), finite quotient norms preserve rational factoriality and identify each cone with its fixed slice. This gives rational factoriality and (0.3) on \(U\). Section 1 consequently makes every nonextracting birational map from \(U\) regular and gives all C directly, independently of the general all-model induction once A and (0.3) are supplied.

Now suppose (0.2). Take the normalization \(\widehat Z\) of \(X\) in the finite Galois closure of \(\mathbb C(Z)/\mathbb C(X)\). It is finite and projective over \(X\). The cover \(\widehat Z\to X\) is quasi-étale. At a codimension-one point of normal \(X\) the original extension is unramified at every point above it, and residue extensions are separable in characteristic zero. Its conjugate extensions and their compositum are still unramified over the associated discrete valuation ring (equivalently use its strict henselization). Thus the Galois closure has no codimension-one branch divisor. This is an assertion about this actual cover, not a supposition that its action lifts to a factorialization.

Pull back the real boundary to \(\widehat Z\). Codimension-one unramifiedness makes it effective and gives the exact adjoint pullback. Finite discrepancy comparison makes the pair klt and neutral. The finite map \(\widehat Z\to Z\) splits \(\mathcal O_Z\) as a direct summand of its finite direct image by the trace divided by its positive degree. For a normal base the field trace of an integral local function is integral and hence regular, so this splitting requires no flatness assumption. Finite direct image has no higher direct images on quasi-coherent sheaves. Taking cohomology gives
\[
                       q(\widehat Z)\ge q(Z)\ge n-2.
 \tag{5.1}
\]
The previous paragraph therefore applies to \(\widehat Z\): it is \(\mathbb Q\)-factorial and has equal closed movable and nef cones, with its actual effective nef domain.

The map \(\widehat Z\to X\) is the quotient by an actual finite regular coefficient-preserving deck group. The local Cartier norm makes \(X\) \(\mathbb Q\)-factorial. Finite pullback identifies both nef and closed movable cones of \(X\) with their invariant slices on \(\widehat Z\), so (0.3) follows. The actual effective nef domain descends by Main R012 (or §3 here). By §1 its actual pseudo-group is its regular group, B is the same domain on the same cone, and every weak map is a morphism. The face argument then proves both original finitenesses C, retaining the real pushed boundary for weak models. This proves Theorem B.

For the augmented-irregularity wording, every finite quasi-étale cover remains a neutral real klt pair. Xu's presentation applied to its rational auxiliary boundary gives \(q\le n\), since its Albanese fibre has dimension \(n-q\). Thus the possible irregularities form a nonempty subset of the finite set \(\{0,\ldots,n\}\); the supremum is a maximum. No limiting or unattained cover is needed.

Finally a finite regular quotient of any pair already having rational factoriality, (0.3) and the effective nef cover retains all three properties by the same norm and fixed-slice arguments. Its boundary is the actual finite quotient boundary \((e-1+a)/e\), effective and klt. The preceding paragraph can therefore be repeated at every stage of an arbitrary finite tower, including branched quotients and actions that do not lift through earlier stages. This proves the last assertion of Theorem B. It is not a claim that augmented irregularity itself is preserved under a branched quotient.

## 6. Audit boundary and unpaid core

The new bridges are the section-ring classification of all small models of an abelian product with a zero-irregularity factor, and the extension of marked finite-quotient target descent to a nonfactorial actual source through its intrinsic Weil space. They let the Albanese dimension induction retain the model-finiteness hypothesis needed at each subsequent quotient, instead of only retaining two cone domains. The high augmented-irregularity corollary additionally has a direct fixed-source proof through (0.3).

The arguments use the actual original groups, real coefficient markings, finite effective cones and all weak/contraction target quantifiers. The nonfactorial movable correction is explicit. They use existing target polarizations and big perturbations where good models are known, never good minimal models for every nonbig effective class. They make no claim that a finite deck group lifts regularly to one small factorialization. The original relative conjecture, including movable lineality over the prescribed base, is not reduced by these absolute arguments.

For arbitrary \(q=0\) neutral pairs, neither clause of \(\mathsf H_d\) in general dimensions is proved here. Providing a finite orbit cover and global small-model finiteness for that class remains essential. The unrestricted Morrison–Kawamata A/B/C remain **OPEN**. This complete candidate and its exact dependency versions must receive a fresh nonauthor mathematical audit before any new conclusion is treated as checked.

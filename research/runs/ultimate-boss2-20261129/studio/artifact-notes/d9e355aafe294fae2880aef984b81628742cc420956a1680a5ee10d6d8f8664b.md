# Weil numerical classes, movable divisors and nef descent on a klt source

Independent line, dispatch 002, 2026-11-29. Candidate proof for separate-author review. The full-group movable statement below changes the numerical space on a non-\(\mathbb Q\)-factorial source. The nef statement keeps the original Cartier space and the actual regular automorphism group. Neither statement supplies the general cone theorem on a \(\mathbb Q\)-factorial source.

## 1. The intrinsic space and its marking

Let \(X\) be a normal quasi-projective complex variety, in particular any normal complex projective variety, and let \(f:X\to S\) be projective and surjective. The base can be taken normal quasi-projective as in Li. The comparisons over a fixed \(S\) only use a separated variety as base and the stated quasi-projectivity of \(X\). Fibres of \(f\) can be disconnected. Let \(\Delta\geq0\) be a real Weil divisor, \(K_X+\Delta\) real Cartier, and \((X,\Delta)\) klt. For applications to the parent impose \(K_X+\Delta\equiv_S0\). No step replaces this hypothesis by relative linear triviality. Numerical triviality means degree zero on every proper integral curve contracted by the indicated morphism.

For \(k=\mathbb Q,\mathbb R\), write \(\operatorname{WDiv}(X)_k\) for finite Weil divisors with coefficients in \(k\), and \(\operatorname{CDiv}(X)_k\) for the span of Cartier divisors in that group. Define
\[
 T_k(X/S)=\{D\in\operatorname{CDiv}(X)_k:D\equiv_S0\},\qquad
 W_k(X/S)=\operatorname{WDiv}(X)_k/T_k(X/S).
 \tag{1}
\]
Thus (1) is specified on \(X\) itself. The quotient by principal divisors is already included. The original Cartier space \(V_k=N^1(X/S)_k\) embeds, with exact sequence
\[
 0\longrightarrow V_k\longrightarrow W_k(X/S)
 \longrightarrow \operatorname{WDiv}(X)_k/\operatorname{CDiv}(X)_k
 \longrightarrow 0 .
 \tag{2}
\]
In particular the extra quotient measures the failure of Cartier divisibility on \(X\) and is independent of \(S\). No splitting of (2) is chosen.

**Theorem.** For every projective small \(\mathbb Q\)-factorialization \(q:Y\to X\), strict transform gives a rational isomorphism
\[
 \theta_q:W_k(X/S)\xrightarrow{\ \sim\ }N^1(Y/S)_k .
 \tag{3}
\]
On \(V_k\) this is \(q^*\). The comparison for any marked pseudo-isomorphism between projective small models over the original \(S\) is strict transform and is transitive. Each actual over-\(S\) pseudo-automorphism acts on (1), even if the whole space \(V_k\) is not invariant. The action preserves a full lattice and the effective and movable cones of §3.

**Existence and crepancy.** Apply Birkar–Cascini–Hacon–McKernan, Corollary 1.4.3 with the empty set of valuations and the given klt pair. This gives a projective small \(\mathbb Q\)-factorialization. The paragraph following the corollary states this specialization. The transform \(\Delta_Y\) is effective and
\[
 K_Y+\Delta_Y=q^*(K_X+\Delta).
\]
Indeed use compatible canonical divisors and compare Weil coefficients in codimension one, since \(q\) has no exceptional primes. The equality identifies all log discrepancies, gives a klt pair and preserves numerical triviality over \(S\) when assumed. It requires no rationality of the coefficients. [BCHM, Corollary 1.4.3 and its proof](https://arxiv.org/pdf/math/0610203v2)

**Descent on the fibres of \(q\).** Every Cartier divisor \(L\) numerically trivial on all \(q\)-contracted curves has its line bundle pulled back from \(X\). Here are details, including a way to use an ample version of base point freeness. Choose a \(q\)-ample Cartier divisor \(A\) on \(Y\) and an ample line bundle \(H\) on the quasi-projective \(X\). For \(n\) large \(q_*\mathcal O_Y(-A)\otimes H^n\) is globally generated. Its generic rank is one, so the projection formula supplies a nonzero section of \(\mathcal O_Y(-A)\otimes q^*H^n\). Write its effective Cartier divisor as \(E\). Thus \(E\equiv_q-A\). For small real \(\epsilon>0\), \((Y,\Delta_Y+\epsilon E)\) is klt by a resolution of its fixed support. For any \(a>0\),
\[
 aL-(K_Y+\Delta_Y+\epsilon E)\equiv_q\epsilon A
\]
is \(q\)-ample. Fujino, *Fundamental theorems for the log minimal model program*, Theorem 13.1, gives \(q\)-generation of \(\mathcal O_Y(mL)\) for all sufficiently large integers \(m\). Its hypotheses require a nef Cartier \(L\), a real Cartier adjoint, the displayed relative ampleness, and generation on the non-lc locus, which is empty. [Fujino, Theorem 13.1 and the descent argument in Theorem 16.3(3)](https://www.math.kyoto-u.ac.jp/~fujino/fundamental5.pdf)

For each such \(m\), the relative evaluation map defines \(r:Y\to\mathbb P_X(q_*\mathcal O_Y(mL))\), with \(\mathcal O_Y(mL)=r^*\mathcal O(1)\). A positive-dimensional projective image of a \(q\)-fibre contains a curve, and such a curve is dominated by a curve of the fibre (intersect a dominating component with general hyperplanes). Its positive \(\mathcal O(1)\)-degree contradicts \(L\equiv_q0\). The \(q\)-fibres are connected, so the image of each is a point. The reduced image of \(r\) is proper and quasi-finite birational over normal \(X\), hence equals \(X\). Thus \(mL\) as a line bundle is pulled back from \(X\). Apply this for consecutive \(m,m+1\) and take the difference to obtain the assertion for \(L\).

In particular, if \(D\) is a rational Weil divisor on \(X\), then
\[
 D_Y\equiv_q0\quad\Longleftrightarrow\quad D\in\operatorname{CDiv}(X)_{\mathbb Q}.
 \tag{4}
\]
For the forward direction multiply \(D_Y\) by a Cartier index, descend its line bundle, and push the linear equivalence down. Smallness identifies the divisors on the common big open. Equality up to a principal divisor is enough to make the indicated multiple of \(D\) Cartier. Conversely the pullback of a rational Cartier divisor is its strict transform and has zero \(q\)-degree. Equation (4) asserts rational Cartier divisibility of an integral Weil divisor in the appropriate case, without asserting it was Cartier. Independently, Boucksom–de Fernex–Favre–Urbinati prove numerical \(\mathbb Q\)-Cartier divisibility equals \(\mathbb Q\)-Cartier divisibility on a variety with rational singularities. Their small-model identification gives the defect space in (2). [BdFFU, Corollary 5.4(ii), Example 5.8 and Theorem 5.11](https://sebastien.boucksom.perso.math.cnrs.fr/publis/BdFFU.pdf)

For real divisors fix their finite prime support \(P_1,\dots,P_e\). The functionals \(a\mapsto(\sum a_i (P_i)_Y)\cdot C\) for \(q\)-contracted curves have rational coefficients. They span a finite-dimensional space and a finite selection of them gives all their common equations. Their kernel is a rational vector subspace of \(\mathbb R^e\). Each rational vector therein is rational Cartier downstairs by (4). Taking a rational basis proves (4) over \(\mathbb R\). The same finite-support argument applied to Cartier divisors and curves contracted by \(f\) shows that \(T_{\mathbb Q}\otimes\mathbb R=T_{\mathbb R}\), so \(W_{\mathbb Q}\otimes\mathbb R=W_{\mathbb R}\).

If \(D_Y\equiv_S0\), then in particular \(D_Y\equiv_q0\), and (4) makes \(D\) Cartier over \(k\), with \(D_Y=q^*D\). For any proper curve \(C\subset X\) contracted by \(f\), a curve \(C'\subset Y\) in its inverse image surjects onto it. One can take a multisection of a component dominating \(C\) by the same projective slicing argument. The projection formula gives \(D\cdot C=D_Y\cdot C'/\deg(C'/C)=0\). Conversely \(D\in T_k(X/S)\) has \(q^*D\equiv_S0\). This identifies the kernel in (3) exactly with the denominator in (1). Surjectivity follows because every \(k\)-Cartier divisor upstairs is the strict transform of its pushforward. Formula (3) proves finite dimensionality. It also identifies \(q^*V_k\) with the annihilator of **all** \(q\)-contracted curves in \(N^1(Y/S)_k\), and gives
\[
 0\longrightarrow N^1(X/S)_k\stackrel{q^*}{\longrightarrow}N^1(Y/S)_k
 \longrightarrow N^1(Y/X)_k\longrightarrow0 .
 \tag{5}
\]
The right map forgets the other \(S\)-contracted curve tests and is surjective by definition. This argument applies to this small birational morphism of klt type. It makes no assertion about the kernel of general pullback/relative sequences for fibre spaces.

## 2. Every small comparison and the actual group

Let \(\phi:Y_1\dashrightarrow Y_2\) be an isomorphism in codimension one between normal projective-over-\(S\), \(\mathbb Q\)-factorial models. Use the common function field under the marking and a projective resolution \(p:R\to Y_1,\ r:R\to Y_2\) of its graph. For any rational or real Cartier \(D\equiv_S0\) on \(Y_1\), put \(D'=\phi_*D\). The divisor \(p^*D-r^*D'\) is \(r\)-exceptional. On an \(r\)-contracted curve both terms have degree zero, since the image under \(p\) lies over the same point of **\(S\)**. The negativity lemma applied with both signs gives equality as actual divisors. Lifting \(S\)-contracted curves from \(Y_2\) and using the projection formula now gives \(D'\equiv_S0\). Applying the inverse gives the converse. The same argument even allows the first source to be non-\(\mathbb Q\)-factorial as long as the specific \(D\) and its strict transform are both real Cartier. For \(D=K_X+\Delta\equiv_S0\) it proves crepancy on any marked \(\mathbb Q\)-factorial small model. The common-resolution exceptional-divisor argument is also used in BdFFU, Proposition 5.3. [BdFFU, §5.1](https://sebastien.boucksom.perso.math.cnrs.fr/publis/BdFFU.pdf)

Two \(\mathbb Q\)-factorializations of \(X\) carry the identity marking at its prime generic points. Their comparison by the preceding argument is exactly \(\theta_{q_2}\theta_{q_1}^{-1}\), since both sides send the class of the transform of each prime to the class of the other transform. Composing any two comparisons agrees with the composite marking on every prime, hence on the entire vector space. The same conclusion for two small non-\(\mathbb Q\)-factorial models of klt type follows by inserting one \(\mathbb Q\)-factorialization of each and using this equality. It is essential that all comparisons respect the fixed original morphisms to \(S\).

Given an actual \(S\)-pseudo-automorphism \(g\) of \(X\), the conjugate \(q^{-1}gq\) is an actual \(S\)-pseudo-automorphism of \(Y\). On a common big open their codimension-one prime valuations are identical. Conversely every actual \(S\)-pseudo-automorphism of \(Y\) conjugates back. Both the condition of preserving the boundary with coefficients and that of preserving its support are read directly on those prime valuations. Thus
\[
 \operatorname{PsAut}(X/S,\Delta)\simeq\operatorname{PsAut}(Y/S,\Delta_Y)
 \tag{6}
\]
for either convention, and the pushforward actions correspond by (3). This proves well-definedness of the fraction-field action on the denominator in (1), without requiring every Cartier divisor on \(X\) to be carried to a Cartier divisor. We divide by each action's numerical kernel when speaking of a domain.

For clarity, a lattice preserved by (6) is the image of **integral Weil divisors** in \(W_{\mathbb Q}\). It need not equal the image of integral Cartier divisors on any chosen \(Y\). To see finite generation, resolve \(p:R\to Y\) projectively, with \(R\) smooth quasi-projective, and take a smooth projective compactification \(\bar R\). Each Weil prime on \(Y\) is the pushforward of the restriction of a divisor on \(\bar R\). A numerically trivial divisor on \(\bar R\) restricts to a divisor \(L\equiv_S0\) on \(R\). Since \(Y\) is \(\mathbb Q\)-factorial, \(P=p_*L\) is rational Cartier. Negativity on \(L-p^*P\), an exceptional divisor of zero \(p\)-degree, gives equality, and curve lifting shows \(P\equiv_S0\). Pushforward therefore factors through the finitely generated group of Cartier numerical classes of \(\bar R\), and its image is precisely the group of integral Weil classes. A finitely generated subgroup of a finite-dimensional rational space that spans it is a full lattice. Prime permutations preserve it. This does not identify numerical and linear equivalence on \(X\). The image of integral Cartier classes downstairs similarly provides a full invariant lattice for the regular automorphism group on \(V_{\mathbb Q}\).

## 3. Effectivity, movability, and the downstairs Cartier slice

Let \(E^W\) be the image in \(W_{\mathbb R}\) of finite nonnegative real Weil divisors. For an integral Weil divisor \(D\), call a positive multiple \(mD\) generated in codimension one over \(S\) when the evaluation
\[
 f^*f_*\mathcal O_X(mD)\longrightarrow\mathcal O_X(mD)
\]
is surjective at each prime generic point. Here \(\mathcal O_X(mD)\) is the divisorial reflexive sheaf. Define \(M^W\) to be the cone of classes of integral Weil divisors with such a multiple. The corrected actual movable cone is \(B^W=\overline{M^W}\cap E^W\). Zero is included in all generated cones. For \(X\) in the original Cartier formulation, denote its three corresponding cones by \(E_X,M_X,B_X=\overline{M_X}\cap E_X\). For \(Y\), use \(E_Y,M_Y,B_Y\) in its Cartier space. Li's definition on a Cartier divisor uses the relative complete linear system and permits a positive multiple. [Li 2023 v1, §2.1](https://arxiv.org/html/2309.04673v1#S2.SS1)

**Comparison before taking closure.** For every open set \(U\subset S\) the sections on \(f^{-1}U\) are rational functions whose valuations at all its prime divisors satisfy \(\operatorname{ord}_P(u)+m\,\operatorname{coeff}_P D\geq0\), together with the zero section. This follows from normality. Small comparisons identify the conditions and the prime generic points, so surjectivity there is preserved in both directions. Multiples can be made Cartier on a \(\mathbb Q\)-factorial model. Finite sums of movable integral divisors admit a common multiple generated at each prime by products of sections locally on the base. Effectivity is independently preserved prime by prime, and each effective rational Weil divisor on \(Y\) has an effective Cartier multiple. Hence
\[
 \theta_q(E^W)=E_Y,\qquad \theta_q(M^W)=M_Y .
 \tag{7}
\]
The isomorphism is a homeomorphism of finite-dimensional real spaces. Therefore it sends the closure of the second cone to \(\overline{M_Y}\), separately from (7), and sends \(B^W\) to \(B_Y\). The assertion covers real boundary points whether or not represented by effective movable divisors. No replacement of the effective cone by its closure is involved. It also transports the rational hull \(\operatorname{Conv}(\overline{M^W}\cap W_{\mathbb Q})\) to its own counterpart, without identifying this hull with \(B^W\).

Under \(V_{\mathbb R}\subset W_{\mathbb R}\) the following are exact:
\[
 E_X=E^W\cap V_{\mathbb R},\quad M_X=M^W\cap V_{\mathbb R},\quad
 \overline{M_X}=\overline{M^W}\cap V_{\mathbb R},\quad B_X=B^W\cap V_{\mathbb R}.
 \tag{8}
\]
For the first two equalities take a point \(w=\sum_i a_i[D_i]\) in the relevant full cone with \(a_i\geq0\), with each \(D_i\) an effective integral Weil divisor, respectively an integral Weil divisor movable in the preceding sense. Since \(w\in V_{\mathbb R}\), its representative on \(Y\) is numerically trivial over \(q\). In the finite coefficient space the nonnegative \(a_i\) satisfying this condition form a rational polyhedral cone, by the rational curve tests used in (4). Express \(a\) as a finite nonnegative real combination of rational generators. For each generator \(b\), \(\sum b_iD_i\) is rational Cartier on \(X\) by (4) and remains effective in the first case. In the second case clear coefficients and Cartier indices and take a common multiple of the original moving systems. Products generate at each prime, giving an actual movable Cartier multiple downstairs. This proves both reverse inclusions. The forward inclusions follow from the definitions. The argument does not require effectiveness or movability to be invariants of an arbitrary choice of representative.

For the closure equality choose a very ample Cartier \(H\) on \(X\) and integral Weil divisors \(D_1,\ldots,D_r\) representing a rational basis of \(W\) after scaling. For a common \(n\), each \(\mathcal O_X(\pm D_i)\otimes\mathcal O_X(nH)\) is globally generated. It is the divisorial sheaf for \(nH\pm D_i\). The convex hull of their classes contains a neighbourhood of \(n[H]\) in \(W_{\mathbb R}\). Hence \([H]\in V_{\mathbb R}\cap\operatorname{int}M^W\). For \(w\in V_{\mathbb R}\cap\overline{M^W}\), the combinations \((1-t)w+t[H]\) lie in \(V_{\mathbb R}\cap M^W\) for \(0<t\le1\). This is the elementary interior-segment property of a convex set, also valid when it contains lines. Taking \(t\downarrow0\) proves the third equality, and the last follows by the first. In dimension zero the identities are immediate.

The largest subgroup of the full actual pseudo-automorphism group acting by strict transform on the original rational Cartier space is the inverse image of \(\operatorname{Stab}(V_{\mathbb Q})\) in the representation on \(W_{\mathbb Q}\). Indeed a rational Weil representative whose class lies in \(V_{\mathbb Q}\) differs from a rational Cartier divisor by an element of \(T_{\mathbb Q}\), hence is rational Cartier. The same description over \(\mathbb R\) agrees because \(V\) is rational. It is not in general the whole group, by the toric calculation. Existence of a domain for the group action on all of \(B^W\) is **equivalent** by (3), (6), and (7) to that same domain statement for the full group of the single model \((Y,\Delta_Y)/S\), including its kernel, orbit equality, rational rays, closed-translate/interior separation and setwise stabilizer. This is an equivalence for the corrected formulation, not an action on the original \(B_X\).

## 4. Descent of the actual nef domain to the original Cartier space

Write \(A_Y=\operatorname{Nef}(Y/S)\cap E_Y\) and \(A_X=\operatorname{Nef}(X/S)\cap E_X\). By projection and lifting contracted curves,
\[
 F:=q^*A_X=A_Y\cap q^*V_{\mathbb R}.
 \tag{9}
\]
The cone \(F\) is a face of \(A_Y\) because all \(q\)-contracted curve degrees are nonnegative on \(A_Y\), and their simultaneous zero set there is (9) by (5) and (8). The cone spans \(q^*V_{\mathbb R}\). In fact, for a finite Cartier basis \(L_i\) up to rational scaling, \(nH\pm L_i\) with \(H\) very ample and \(n\) large are globally generated and ample, giving a neighbourhood of \(n[H]\) in \(A_X\). Every nef cone here is pointed because both signs being nef forces all degrees to vanish.

**Sufficient input on one chosen model.** Suppose there is a rational polyhedral \(P\subset A_Y\) for which
\[
 \Gamma_Y P=A_Y,\qquad
 \Gamma_Y=\mathrm{im}\big(\operatorname{Aut}(Y/S,\Delta_Y)\to\operatorname{GL}(N^1(Y/S)_{\mathbb R})\big).
 \tag{10}
\]
Use the same coefficient- or support-preserving convention upstairs and downstairs. No separation property of \(P\) is required. Then \(A_X\) has an ordinary rational polyhedral fundamental domain for the faithful image of the full \(\operatorname{Aut}(X/S,\Delta)\), with closed nonidentity translates disjoint from its relative interior. Hypothesis (10) is an actual effective nef orbit cover on \(Y\) up to and including its boundary. A theorem only on an ample interior or only on a movable cone has different hypotheses.

**Which automorphisms descend?** If \(\gamma\in\Gamma_Y\) preserves \(F\) setwise, choose a representative regular automorphism \(u\) of \(Y/S\). For any \(q\)-contracted curve \(C\), \(u^*q^*H\) lies in the span of \(F\), so \(H\cdot(q u)_*C=0\). The absolute ample \(H\) on \(X\) forces \((qu)(C)\) to be a point. As in §1 a positive-dimensional fibre image would contain a dominated curve. Thus \(qu\) is constant on each connected \(q\)-fibre. The image of \((q,qu):Y\to X\times_S X\) is proper over its first factor, with fibres consisting of one point, and is birational to normal \(X\). Its reduced image is therefore the graph of a morphism \(v:X\to X/S\). Applying the same reasoning to \(u^{-1}\) makes \(v\) an automorphism. It preserves the chosen boundary convention in codimension one. Conversely a regular lift to \(Y\) of an automorphism of \(X/S\) preserves \(F\). On \(\operatorname{span}F\), the faithful image of the upstairs face stabilizer (quotiented by its pointwise kernel) thus identifies with the numerical image of the regularly liftable subgroup downstairs. This image \(J\) is contained in the faithful full downstairs group \(G\). The proof does not require every automorphism on \(X\) to lift regularly to this \(Y\).

**From the face interior to its whole actual boundary.** Work inside \(\operatorname{span}F\), identifying \(A_X\) and \(F\). For any \(x\in\operatorname{ri}F\), choose \(g\in\Gamma_Y\) with \(x\in gP\). The intersection \(P\cap g^{-1}F\) is a face of \(P\) and contains \(g^{-1}x\). The smallest face of \(A_Y\) containing this intersection equals \(g^{-1}F\). Indeed a face containing a relative interior point of a face contains the latter face, by the segment property. Since \(P\) has finitely many faces, only finitely many different \(g^{-1}F\) occur for translates meeting \(\operatorname{ri}F\). Choose one \(g_i\) for each. Each \(F\cap g_iP\) is a rational polyhedral face of \(g_iP\), and its rational structure is also that of \(q^*V_{\mathbb Q}\) by (5). Let \(Q\) be the cone spanned by these finitely many intersections. It is rational polyhedral and lies in \(F\). If \(g^{-1}F=g_i^{-1}F\), then \(gg_i^{-1}\) stabilizes \(F\). It follows that
\[
 JQ\supset\operatorname{ri}F,\qquad GQ\supset\operatorname{ri}F .
 \tag{11}
\]
This finite-face argument by itself only covers the relative interior.

For every \(x\in F\), including boundary points, (10) gives a representation of \(x\) by nonnegative real coefficients on rational rays of some \(gP\). Since \(F\) is a face, each generator with positive coefficient lies in \(F\). In particular \(F\subset U_+\), where \(U=\operatorname{ri}F\) and \(U_+=\operatorname{Conv}(\overline U\cap q^*V_{\mathbb Q})\). We treat the zero-dimensional case by its singleton cone and trivial faithful group. Otherwise \(U\) is an open full-dimensional nondegenerate convex cone because \(\overline U\) is contained in the closed pointed nef cone, and \(G\) preserves a full rational lattice. By Looijenga's Proposition–Definition 4.1, the *same* \(Q\subset U_+\) whose \(G\)-orbit covers \(U\) in (11) satisfies \(GQ=U_+\). Since \(GQ\subset F\), this proves
\[
 GQ=F=U_+ .
 \tag{12}
\]
This verifies coverage of every included irrational and rational effective boundary point by using the upstairs coverage at that point. On a quasi-projective base all relative ample classes are effective numerically by a sufficiently ample base twist and real combinations. In that situation \(\overline U=\operatorname{Nef}(X/S)\). Equation (12) only needs the actual cone \(F\). [Looijenga, *Discrete automorphism groups of convex cones of finite type*, Proposition–Definition 4.1](https://webspace.science.uu.nl/~looij101/conepaper.pdf)

For completeness, Looijenga's Application 4.14 constructs a rational polyhedral Dirichlet cone \(P_0\) covering \(U_+\) up to \(G\), by minimizing a rational functional \(\xi\) in the interior of the dual on each orbit. Its translates are maximal cones of the same fan. Distinct maximal cones miss one another's relative interiors. Its setwise stabilizer \(K\) is finite because it permutes the finitely many primitive extremal rays of the full-dimensional pointed \(P_0\) in the group-stable lattice. The rays span and \(G\) is faithful. Pick a rational functional \(\lambda\) fixed by no \(1\ne k\in K\), possible since \(K\) is finite. Intersect \(P_0\) with all the halfspaces \(\lambda(x)\le\lambda(kx)\), obtaining \(P_1\). Finite minimization gives \(KP_1=P_0\) and \(P_1\) has full dimension. If \(x\in\operatorname{ri}P_1\), the inequality for each \(1\ne k\) is strict, since its equality is a proper hyperplane. Membership in \(kP_1\) would give \(\lambda(k^{-1}x)\le\lambda(x)\), contrary to the strict inequality for \(k^{-1}\). Translates by elements outside \(K\) miss \(\operatorname{ri}P_1\subset\operatorname{ri}P_0\) by the fan property. This gives the required ordinary domain, including trivial setwise stabilizer, in the faithful group on \(F\). [Looijenga, Application 4.14](https://webspace.science.uu.nl/~looij101/conepaper.pdf)

## 5. The two unmarked finiteness statements and the base

**Weak log canonical models.** Use the targets in Li 2023 v1 §2.2, including birational contractions which may contract divisors. Let \(T\to S\) be any admissible normal projective-over-\(S\) target. A marking \(\phi:X\dashrightarrow T/S\) corresponds bijectively to \(\phi q:Y\dashrightarrow T/S\), with inverse precomposition by \(q^{-1}\). One marking extracts no divisors if and only if the other extracts no divisors, because the prime divisors on the two marked sources define exactly the same function-field valuations. The boundary on \(T\) obtained by strict pushforward is the same for both. Crepancy in §1 identifies every source discrepancy, so all inequalities in the weak-model definition agree. Nefness on \(T/S\) and the other target conditions agree as well. The argument works for either discrepancy-sign convention provided the same convention is used on both sources. Consequently the marked target pairs agree in this correspondence and forgetting markings gives the **same** set up to the stipulated isomorphism over \(S\). Finiteness for \(Y\) in this very sense implies finiteness for \(X\). Counting only \(\mathbb Q\)-factorial small target models on \(Y\) would be an insufficient premise for this statement. [Li 2023 v1, §2.2, weak-model definition above Lemma 2.1](https://arxiv.org/html/2309.04673v1#S2.SS2)

**Contraction targets.** If \(h:X\to T/S\) is a projective surjective contraction to a normal variety with \(h_*\mathcal O_X=\mathcal O_T\), then \(hq:Y\to T/S\) has the same property, since \(q_*\mathcal O_Y=\mathcal O_X\). Hence the set of unmarked isomorphism classes over \(S\) of targets for \(X\) is a subset of the corresponding set for \(Y\). Equality of sets is not needed. For connected-fibre contractions, composition has connected fibres as well. The target convention of Li's Theorem 1.5 and the packet admits this composite, including when its relative Picard number exceeds one. [Li 2023 v1, introduction, Theorem 1.5](https://arxiv.org/html/2309.04673v1)

All four reductions above quantify over the original \(S\). If an available theorem starts instead with the connected-fibre Stein base \(t:S'\to S\), there is a separate change of acting group. Every complete curve is contracted over \(S\) exactly when contracted over \(S'\), since \(t\) is finite. Actual global effectivity is independent of this base change. For any coherent sheaf \(L\) used in relative evaluation, the natural \(t^*t_*h_*L\to h_*L\) is surjective because \(t\) is affine. The relative evaluation images for \(th\) and \(h\) therefore agree. This proves equality of the corresponding effective and movable cones, before and after closure, without identifying the groups. Over normal bases, an \(S\)-pseudo-automorphism acts on \(f_*\mathcal O_X\) by the same valuation description on inverse images of opens (normality and codimension two), hence on its relative Spec \(S'\). Its subgroup over \(S'\) has finite index since \(\operatorname{Aut}(S'/S)\) embeds into the automorphism group of the finite function-field extension. A weak/ordinary fundamental domain for that subgroup on a degenerate movable cone does not pass to the full group by this observation alone. No such general finite-extension implication is used here. The explicit disconnected example in the companion manuscript proves the statement for its particular group.

## 6. Scope

For the corrected all-model movable formulation, the full \(\mathbb Q\)-factorial conjecture over the same bases and for the same effective cone is both sufficient and necessary, by (3), (6), (7) and the \(\mathbb Q\)-factorial subcase. For nef, (10) suffices on one small model, with the original full regular group and Cartier space as conclusion. Both original finiteness targets transfer from their precise counterparts on that model. Establishing those \(\mathbb Q\)-factorial inputs in arbitrary dimension remains open. The literal full-group Cartier movable action fails in the explicit example. Its original cone \(B_X\) is the intersection with a Cartier subspace that the full group moves. Even for \(S=X,\ f=\mathrm{id}_X\), (2)–(5) give \(V=0\) and \(W\simeq N^1(Y/X)\), which can be nonzero. The corrected construction deliberately remembers the divisorial defect.

Related terminology uses several numerical equivalences for Weil divisors. Formula (1) fixes precisely the one computed by **marked small models over \(S\)**. Chiecchio's separate reflexive-positivity definitions of Weil nefness and its numerical quotient are not used as identifications. The tests above use the usual Cartier nef cone on \(X\). [Chiecchio, §§4 and 8](https://arxiv.org/pdf/1410.6230v2)

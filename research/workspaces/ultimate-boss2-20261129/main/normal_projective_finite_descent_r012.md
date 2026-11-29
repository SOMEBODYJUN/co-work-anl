# Finite quotients of normal projective cones via rigidity of finite group actions

Main R012, research candidate. Author: /root. The fixed-cone argument in §1 is the joint Main–A011 argument of the immutable R011 manuscript; it is reproduced with attribution, rather than claimed as a new argument here. The replacement of its Calabi–Yau numerical-kernel argument by finite-group rigidity, the normal non-Q-factorial nef application, and the bounded-order finite-action conclusion are the present extension. The full original arbitrary-dimensional absolute and relative Morrison–Kawamata A/B/C remain OPEN.

## Statements and conventions

Work over an algebraically closed field of characteristic zero; for the original problem the field is \(\mathbb C\). Let \(X\) be a normal projective integral variety. A marking \(\Delta\) is a finite effective real Weil divisor, and every map in \(\operatorname{Aut}(X,\Delta)\) or \(\operatorname{PsAut}(X,\Delta)\) preserves its actual coefficients. No assertion involving \(K_X+\Delta\), klt singularities, or \(\operatorname{Aut}^0\) being abelian is assumed in this manuscript. Let \(G\subset\operatorname{Aut}(X,\Delta)\) be a finite subgroup and let \(q:X\to Y=X/G\) be its projective normal quotient. Along a prime of \(Y\), with ramification index \(e\) and common upstairs marking coefficient \(a\), set

\[
                   a_Y=(e-1+a)/e.                         \tag{0.1}
\]

This defines the finite real marking \(\Delta_Y\). A map normalizing the actual group \(G\) and preserving \(\Delta\) descends to a map preserving \(\Delta_Y\). Formula (0.1) is also the usual ramification boundary formula when the data define a log pair. The assertions here concern the specified numerical cones even when that adjoint is not defined as an \(\mathbb R\)-Cartier divisor.

Let \(E_X\) be the cone of finite nonnegative real sums of numerical classes of actual effective Cartier divisors. Use either of the following settings:

* **Nef setting:** \(K_X=\operatorname{Nef}(X)\), \(P_X=\operatorname{Aut}(X,\Delta)\). Normality and projectivity suffice; neither \(X\) nor \(Y\) is required to be \(\mathbb Q\)-factorial.
* **Movable setting:** assume \(X\) is \(\mathbb Q\)-factorial, put \(K_X=\overline{\operatorname{Mov}}(X)\) on the Cartier numerical space, and put \(P_X=\operatorname{PsAut}(X,\Delta)\). Then \(Y\) is also \(\mathbb Q\)-factorial. The marking need not be a klt neutral boundary.

The numerical action is the pushforward action, and \(\Gamma_X\) is its faithful image. Put

\[
             (K_X)_+=\operatorname{cone}
                        (K_X\cap N^1(X)_{\mathbb Q}).
\]

**Theorem A (conditional absolute descent).** Suppose a rational polyhedral cone \(\Pi_X\subset E_X\cap K_X\) has \(\Gamma_X\)-translates covering \(E_X\cap K_X\). Then the corresponding cone \(E_Y\cap K_Y\) has an ordinary rational polyhedral fundamental domain for the full faithful coefficient-preserving group on \(Y\). In particular every actual finite-sum effective real boundary class is covered. If instead the input is only polyhedral type on \((K_X)_+\), the conclusion is polyhedral type and an ordinary domain on \((K_Y)_+\), with no additional assertion of effectivity of all its rational generators. A finite collection of covering cones can be replaced by its conical convex hull.

**Theorem B (finite regular actions of bounded order).** In the nef setting, suppose \((\operatorname{Nef}(X)_+,\Gamma_X)\) is of polyhedral type. For every finite abstract group \(F\),

\[
       \operatorname{Hom}(F,\operatorname{Aut}(X,\Delta))
                         /\operatorname{Aut}(X,\Delta)
\]

is finite, with conjugation on the target. Consequently, for every fixed positive integer \(M\), there are only finitely many conjugacy classes of finite regular subgroups of order at most \(M\), and only finitely many isomorphism classes of the corresponding quotient marked varieties \((X/G,\Delta_G)\). Nonfaithful actions are included in the homomorphism assertion. This does not count actions on arbitrary birational models of \(X\).

An ordinary domain here is a closed rational polyhedral cone whose translates cover the target and whose interior meets no nonidentity closed translate, after passing to the faithful numerical group. Its stabilizer is trivial. The zero-dimensional numerical space has target \(\{0\}\) and trivial faithful group.

## 1. Fixed slices of polyhedral cones

This is the joint Main–A011 fixed-fan lemma from [R011, §2]. Let \(V_{\mathbb Q}\) be finite dimensional, \(\Lambda\) a full lattice, and \(C\subset V\) a full-dimensional open convex cone with pointed closure. Let \(\Gamma\subset\operatorname{GL}(\Lambda)\) preserve \(C\) and be of polyhedral type on

\[
                    C_+=\operatorname{cone}
                         (\overline C\cap V_{\mathbb Q}).
\]

For a finite subgroup \(H\subset\Gamma\), put \(U=V^H\). Averaging a point of \(C\) gives \(p\in C\cap U\). Adding a positive multiple of \(p\) to a fixed boundary point gives

\[
 \overline{C\cap U}^{\,U}=\overline C\cap U,
 \qquad (C\cap U)_+=C_+\cap U.                            \tag{1.1}
\]

For the second equality apply the rational Reynolds operator \(|H|^{-1}\sum_hh\) separately to every rational generator in a finite positive presentation. Thus it also holds at irrational boundary points of the rational hull.

Looijenga's Application 4.14 gives a \(\Gamma\)-invariant rational polyhedral fan \(\Sigma\) covering \(C_+\), with one orbit of maximal cones and consequently finitely many orbits of all cones. The stabilizer of a point \(p\in C\) in the lattice group is finite: the order interval

\[
       B_p=\{v:p+v,p-v\in\overline C\}
\]

is a compact convex symmetric neighbourhood of zero. An unbounded sequence in it would, after normalization and a subsequence, put both a nonzero vector and its negative in \(\overline C\). A group preserving \(B_p\) has uniformly bounded operators and inverses, and therefore has finite intersection with \(\operatorname{GL}(\Lambda)\).

For a cone \(\sigma\in\Sigma\) meeting \(C\), its setwise stabilizer \(\Gamma_\sigma\) is finite. It permutes its finitely many extremal rays and their primitive lattice generators; the kernel fixes its span, hence an interior-cone point, and is finite by the preceding paragraph. Boundary-only cones need not have finite stabilizers and are not used for this assertion.

Choose representatives \(\tau_i\) of the finitely many cone orbits that meet \(C\). If \(\gamma\tau_i\) is \(H\)-stable, then \(h\mapsto\gamma^{-1}h\gamma\) maps \(H\) into the finite group \(\Gamma_{\tau_i}\). Only finitely many such homomorphisms occur. Two choices \(\gamma,\gamma'\) giving the same homomorphism satisfy \(\gamma(\gamma')^{-1}\in C_\Gamma(H)\). Hence there are finitely many \(C_\Gamma(H)\)-orbits of \(H\)-stable cones meeting \(C\).

For each \(x\in C\cap U\), the unique cone whose relative interior contains \(x\) is \(H\)-stable. Intersecting representatives of the preceding finitely many orbits with \(U\), and taking their conical convex hull, gives a rational polyhedral cone \(Q\subset C_+\cap U\) whose centralizer translates cover \(C\cap U\). Looijenga's Proposition–Definition 4.1 extends this cover to \((C\cap U)_+\). This argument allows \(U\) to lie on walls of all maximal chambers.

The faithful restriction image of the centralizer preserves \(\Lambda\cap U\). Its restriction kernel is finite because it fixes \(p\). If \(\Gamma_0\subset C_\Gamma(H)\) has finite index, take the positive hull of the finitely many coset translates of \(Q\); it is still rational polyhedral and its \(\Gamma_0\)-translates cover. Thus finite-index restriction preserves the conclusion.

## 2. Finite group homomorphisms into an algebraic group

**Rigidity input.** For a finite abstract group \(F\) and an algebraic group \(T\) over the present algebraically closed field, \(\operatorname{Hom}(F,T)/T\) is finite.

Here is the exact use of the primary theorem. Identify the constant finite group scheme with \(F\). The homomorphism functor is a closed subscheme of \(T^{|F|}\), imposing the finitely many multiplication and identity equations, and so is of finite type. This also follows from Brion [BR, §4.3]. In characteristic zero the group \(F\) is linearly reductive and \(T\) is smooth. By [BR, Theorem 6.3 and Remark 6.4], every \(T^0\)-conjugacy orbit is open and is a connected component. A finite-type scheme has finitely many connected components. Therefore there are finitely many \(T^0\)-, hence \(T\)-conjugacy orbits. This uses algebraically closed points; replacing them by rational points over an arbitrary function field is not justified.

If \(K\triangleleft T\) has finite index, then \(\operatorname{Hom}(F,T)/K\) is also finite: each \(T\)-orbit is a union of at most \([T:K]\) \(K\)-orbits, by a finite coset decomposition. No commutativity, divisibility, or properness of \(T^0\) is required.

## 3. The numerical kernel is an algebraic group

Let \(P\) be either of the full actual groups in the theorem, with numerical representation \(\rho:P\to\Gamma\). Put \(K=\ker\rho\).

In the movable setting a numerically trivial pseudo-automorphism is regular. Choose a Cartier ample divisor \(A\). Its strict transform by the pseudo-automorphism is a \(\mathbb Q\)-Cartier divisor numerically equivalent to \(A\); a Cartier multiple is ample. On the common big open, normality identifies the complete section rings of corresponding divisible multiples. Both ample section rings recover \(X\) by Proj, so their induced birational identification is an isomorphism. Apply the same argument to the inverse. Thus in either setting

\[
        K=\operatorname{Aut}(X,\Delta)
                   \cap\ker(\operatorname{Aut}(X)\to\operatorname{GL}(N^1(X))).
                                                               \tag{3.1}
\]

Brion's ample-class stabilizer theorem [BA, Theorem 2.10 and Corollary 2.11] shows that the numerical kernel of \(\operatorname{Aut}(X)\) has finitely many components. The action on the numerical lattice is locally constant and trivial on \(\operatorname{Aut}^0(X)\). This kernel is therefore a finite union of components, an algebraic subgroup. The coefficient-preserving marking stabilizer is closed: it is the finite union of the simultaneous stabilizers of the finitely many prime subvarieties with their permitted equal-coefficient permutations, using their Hilbert or cycle points. Intersecting with the numerical kernel proves that \(K\) is a closed algebraic subgroup of finite type. In characteristic zero it is smooth.

For completeness the numerical action used above is well-defined for small maps on a \(\mathbb Q\)-factorial normal projective variety, without rational-singularity assumptions. On a common projective resolution \(p,q:W\to X\), if \(D\equiv0\) and \(D'\) is its strict transform, then \(p^*D-q^*D'\) is \(q\)-exceptional and numerically trivial over \(q\). The negativity lemma applied to this divisor and its negative makes it zero. Thus \(q^*D'\equiv0\), and testing curve lifts gives \(D'\equiv0\). This verifies compatibility with numerical equivalence; invertibility follows from the inverse small map.

Now put \(H=\rho(G)\) and \(T=\rho^{-1}(H)\subset P\). For each \(h\in H\), choose an actual \(g_h\in G\) over it. Then

\[
                       T=\bigcup_{h\in H}g_hK.             \tag{3.2}
\]

Every element of \(T\) is regular, even if \(P\) contains nonregular pseudo-automorphisms. Each coset in (3.2) is a closed finite-type translate of \(K\) in the automorphism scheme. Their finite disjoint union is an algebraic subgroup with the inherited group law, and \([T:K]=|H|\). In particular §2 applies to \(\operatorname{Hom}(G,T)/K\). This is the step that replaces the abelian connected-kernel assumption of R011.

## 4. Lifting a finite-index numerical centralizer to actual maps

Let \(C=C_\Gamma(H)\). For each \(\gamma\in C\), choose a lift \(p\in P\), and form the homomorphism

\[
        \iota_p:G\to T,\qquad g\longmapsto pgp^{-1}.
\]

It lands in \(T\) because \(\gamma\) centralizes \(H\). A different lift \(kp\), with \(k\in K\), changes it by \(K\)-conjugation. Conjugation by a lift of an element of \(C\) also permutes all \(K\)-conjugacy classes of homomorphisms \(G\to T\): the numerical calculation preserves \(T\) and the normal subgroup \(K\). Thus \(C\) acts on the finite set \(\operatorname{Hom}(G,T)/K\).

The stabilizer of the class of the original inclusion \(\iota:G\hookrightarrow T\) consists exactly of \(\rho(C_P(G))\). Indeed, if \(p\iota p^{-1}=k\iota k^{-1}\) for some \(k\in K\), then \(k^{-1}p\) centralizes the actual group \(G\) and has numerical image \(\gamma\). The converse follows by using an actual centralizing lift. Consequently

\[
                  [C_\Gamma(\rho G):\rho(C_P(G))]<\infty.   \tag{4.1}
\]

This includes nontrivial elements of \(G\) acting trivially numerically. No chosen numerical lift is assumed a priori to commute with \(G\), and the finite set used in (4.1) counts actual group homomorphisms rather than merely embeddings of their numerical images. Conjugation by an arbitrary pseudo-automorphism need only act on that finite set as an abstract group automorphism; no unsupported algebraicity assertion about that conjugation has been used.

## 5. Quotient spaces and actual finite-sum effective cones

We give the nef argument without a factoriality assumption. Finite pullback induces

\[
              q^*:N^1(Y)_{\mathbb R}\xrightarrow{\sim}
                            N^1(X)_{\mathbb R}^{G}.        \tag{5.1}
\]

It is injective because every curve downstairs is finitely dominated by a curve upstairs, and the projection formula detects its degree. To prove rational surjectivity, start with a rational invariant numerical class and a Cartier multiple of a representative. Average the actual divisor over \(G\) to get an invariant rational Cartier divisor. Such a divisor descends as a rational Cartier divisor, as follows.

An invariant Weil divisor upstairs uniquely equals the Weil pullback of a rational Weil divisor downstairs: its coefficient is constant on a prime orbit, and is divided by the common ramification index. Suppose that invariant divisor is Cartier after a multiple. Near a finite orbit in \(X\), its Cartier line is trivial on the semilocal ring, so it has one rational local defining function on an open neighbourhood of the orbit. Intersect the finitely many translates of this neighbourhood, and multiply the translated local defining functions. The product is invariant, hence belongs to the invariant function field. Its divisor upstairs is \(|G|\) times the invariant Cartier divisor on that neighbourhood. Taking the image of the complement gives an open neighbourhood downstairs with the same preimage property. Injectivity of Weil pullback shows that the invariant rational function is a Cartier local equation for the corresponding multiple downstairs. This proves the claimed descent. Averaging preserves the initial invariant numerical class, which gives (5.1) over \(\mathbb Q\), and hence over \(\mathbb R\).

The same argument applies to each effective summand separately. If \(v=\sum_i a_i[D_i]\in E_X\) is invariant, average each actual effective Cartier divisor \(D_i\), descend its averaged rational Cartier divisor by the local norm argument, and retain the finite coefficients \(a_i\). Conversely finite pullback preserves Cartier effectivity. Thus

\[
            q^*E_Y=E_X\cap N^1(X)^G,
 \qquad     q^*\operatorname{Nef}(Y)
                         =\operatorname{Nef}(X)\cap N^1(X)^G.     \tag{5.2}
\]

The second equality follows directly from finite curve lifts. In particular no assertion that all Weil classes downstairs are Cartier was needed for (5.1)–(5.2).

In the movable setting \(X\) is \(\mathbb Q\)-factorial. For every prime downstairs its Weil pullback upstairs is rational Cartier; the preceding local norm argument makes that prime rational Cartier downstairs. Thus \(Y\) is \(\mathbb Q\)-factorial. Finite pullback of a generated-in-codimension-one Cartier system has no divisorial base locus. Conversely choose a member of an upstairs movable system avoiding all the finitely many primes over any one given downstairs prime. Its cycle pushforward belongs to a fixed Weil linear system downstairs, since ratios of equations push by the field norm. After one common Cartier multiple on the quotient, this gives members avoiding the chosen prime. The pulled-back pushforward class is the sum of the \(G\)-translates, with the ramification multiplicities already included in cycle push-pull. Averages of finite movable sums therefore descend to movable classes. Averaging approximants and taking limits gives

\[
       q^*\overline{\operatorname{Mov}}(Y)
          =\overline{\operatorname{Mov}}(X)\cap N^1(X)^G.   \tag{5.3}
\]

An actual centralizing pseudo-automorphism descends to a pseudo-automorphism of the quotient. Choose big opens on which it is an isomorphism and intersect their finitely many \(G\)-translates. On these invariant big opens it is equivariant and the finite quotients are isomorphic big opens. Their complements still have codimension at least two. Centralizing regular maps descend regularly. In both cases the inertia indices and the marked coefficients in (0.1) are preserved.

## 6. Applying the cone lemma and obtaining ordinary domains

In the nef setting the ordinary numerical Cartier lattice is invariant. In the movable setting use the full lattice of integral numerical Weil divisor classes. Here is the lattice verification, as in R011: take a projective resolution \(r:Z\to X\); proper numerical cycle pushforward and the Cartier divisor-to-cycle injection identify pushforward with a rational linear map \(N^1(Z)_{\mathbb Q}\to N^1(X)_{\mathbb Q}\). Every integral Weil divisor on \(X\) is the pushforward of its Cartier strict transform on \(Z\). The image of the finite-rank integral lattice upstairs under this rational linear map is a full discrete lattice, and is precisely the group of numerical integral Weil classes. Small strict transforms permute its integral divisor representatives. This does not assume a uniform Cartier index. The numerical cycle statements are [FL, Remark 2.4 and Example 2.7].

For either setting \(C_X=\operatorname{int}K_X\) is full dimensional and contains the ample cone. Its closure is pointed: for nef classes this follows from the definition of numerical equivalence by curve degrees; for movable classes use containment in the pseudoeffective cone and the positive ample degree norm on pseudoeffective divisor cycles [FL, Theorem 1.4(3)], together with the Cartier-to-cycle injection. Averaging an ample point puts an ambient ample point in \(U=N^1(X)^G\), and (5.2)–(5.3) identify the downstairs interior with \(C_X\cap U\). For a closed convex cone containing such a point, an ambient supporting functional at a boundary point is strictly positive on that point, so a relative interior point of the section cannot lie on the ambient boundary.

Under the actual-effective covering hypothesis, \(E_X\cap K_X\) contains \(C_X\): ample classes are effective after positive Cartier multiples, and the interior of the closed movable cone belongs to the cone of finite moving classes by the elementary relative-interior property of a convex cone and its closure. In the nef case the interior is exactly the ample cone. Therefore \(\Gamma_X\Pi_X\) covers \(C_X\), and Looijenga's interior-cover criterion says

\[
                    \Gamma_X\Pi_X=(K_X)_+.
\]

The given full actual-effective cover hence identifies

\[
                         E_X\cap K_X=(K_X)_+.              \tag{6.1}
\]

If only a rational-hull cover is assumed, no use of (6.1) is made. The fixed-slice lemma of §1 and the finite-index lifting result (4.1) give a finite rational polyhedral cover of \((K_X)_+\cap U\) under actual centralizing maps. By the rational averaging identity (1.1), this is exactly the pullback of \((K_Y)_+\). In the actual-effective setting, (5.2)–(5.3) and (6.1) make it exactly the pullback of \(E_Y\cap K_Y\).

Thus the descended actual subgroup already has a finite cover of the required target. The full downstairs faithful coefficient-preserving group preserves the same target and the same kind of lattice, so that same cone is a cover for the full group. Looijenga's Application 4.14 supplies an ordinary domain. In that construction choose a rational point in the open dual with trivial stabilizer. Such a choice exists: on a sufficiently small compact neighbourhood in the open dual the cone lattice action has only finitely many possible stabilizers, by the order-interval bound, and their proper rational fixed spaces cannot contain all rational points in that neighbourhood. The associated chamber has trivial faithful stabilizer and no nonidentity translate meeting its interior. This proves Theorem A with its stated exact cones.

## 7. Finiteness of regular actions

Assume the hypotheses of Theorem B and let \(\Sigma\) be the fan used in §1 for the ample cone. Given a homomorphism \(j:F\to\operatorname{Aut}(X,\Delta)\), average an ample class over its finite image. The resulting ample point is fixed by \(\rho j(F)\). The unique fan cone containing it in its relative interior is stable under that numerical image and meets the ample cone.

There are finitely many orbits of such cones, with representatives \(\tau_i\), and their numerical stabilizers \(\Gamma_{\tau_i}\) are finite. Conjugate the numerical image into one of these stabilizers and choose an actual regular lift of the conjugating numerical element. The conjugated homomorphism then takes values in

\[
            T_i=\rho^{-1}(\Gamma_{\tau_i})
                    \subset\operatorname{Aut}(X,\Delta).
\]

Each \(T_i\) is an algebraic group of finite type: it is a finite union of regular cosets of the algebraic kernel \(K\). By §2 there are finitely many \(T_i\)-conjugacy classes of homomorphisms \(F\to T_i\). These are already conjugacies in the full actual automorphism group. Finitely many \(i\) therefore give finitely many full-group conjugacy classes of \(j\).

There are finitely many abstract groups of order at most \(M\), for example by the finite number of multiplication tables of those sizes. Restricting the preceding assertion to injective homomorphisms yields finitely many conjugacy classes of finite subgroups of those orders. A coefficient-preserving conjugacy of two actual actions induces an isomorphism of their quotient varieties and preserves the ramification marking (0.1). This proves the asserted finiteness of quotient marked varieties. It does not assert that different conjugacy classes give nonisomorphic quotients.

The regularity restriction matters in this proof. For an arbitrary finite numerical stabilizer inside a pseudo-automorphism image, its full inverse image need not consist of regular maps, so the finite-type algebraic-group step for \(T_i\) would be missing. Section 3 avoided that problem for a *fixed regular finite subgroup* by using its actual regular lifts \(g_h\). Theorem B does not silently extend to all finite pseudo-automorphism actions.

## 8. What does not follow from this extension

Theorem A descends a supplied global cover. It constructs no such cover for an arbitrary variety and makes no finiteness assertion for all weak log canonical targets or for actions on all small models. Theorem B concerns bounded-order regular actions on one fixed source. A rational polyhedral nef domain does give finitely many targets of semiample connected contractions of that source by its finitely many faces and actual curve-zero tests, but this observation does not replace the original all-weak-model requirement.

The algebraic-kernel argument is absolute. On a relative numerical space, a numerically trivial group can have infinitely many components, as in relative elliptic translation groups; it need not be an algebraic group of finite type. No relative numerical-kernel assertion is inferred from Brion's ample-class theorem, which uses an absolute ample class.

Nor does finite geometric conjugacy imply finite rational conjugacy over a function field. There is an elementary obstruction to replacing the abelian Lang–Neron step of the arithmetic R011 manuscript by the present rigidity input. Put \(k=\mathbb C(u,t)\), \(L=k(\sqrt u)\), and \(J=\operatorname{Gal}(L/k)=\{1,\sigma\}\). The norm-one torus \(T=R^1_{L/k}\mathbb G_m\) is split over \(L\), and under \(T(L)\simeq L^*\) the semilinear action is \(z\mapsto1/\sigma(z)\). A 1-cocycle is therefore an element of \(k^*\), while a coboundary is a norm or its inverse. Hence

\[
                       H^1(J,T(L))=k^*/N_{L/k}(L^*).       \tag{8.1}
\]

For every \(a\in\mathbb C\), the valuation at \(t-a\) is unramified and inert in \(L/k\): its residue extension is \(\mathbb C(u)(\sqrt u)/\mathbb C(u)\), of degree two. The valuation of every norm there is even. The classes of the elements \(t-a\), for distinct \(a\), are independent modulo norms over \(\mathbb F_2\), because their valuation vectors have a single odd entry. Squares are norms of elements already in \(k^*\). Thus (8.1) is infinite. This is an obstruction to that proposed cohomological shortcut, not a counterexample to arithmetic cone descent. It also explains why the exact finite Lang–Neron cohomology proof for the Calabi–Yau connected kernel remains material in A011.

## Primary sources and internal dependency

* [BR] M. Brion, *Homomorphisms of algebraic groups: representability and rigidity*, [arXiv:2101.12460v3](https://arxiv.org/pdf/2101.12460v3), §4.3, Theorem 6.3 and Remark 6.4. The finite-group source makes the homomorphism scheme of finite type; the theorem's general property (FT) alone would not imply finitely many components for arbitrary source groups.
* [BA] M. Brion, *Notes on automorphism groups of projective varieties*, [author PDF](https://www-fourier.univ-grenoble-alpes.fr/~mbrion/autos_final.pdf), Theorem 2.10 and Corollary 2.11, for the finite component group of an absolute numerical-class stabilizer.
* [L] E. Looijenga, *Discrete automorphism groups of convex cones of finite type*, [arXiv:0908.0165v2](https://arxiv.org/pdf/0908.0165v2), Proposition–Definition 4.1 and Application 4.14, for the cover criterion, fan and ordinary chamber.
* [FL] M. Fulger and B. Lehmann, *Positive cones of dual cycle classes*, [arXiv:1408.5154](https://arxiv.org/pdf/1408.5154), Theorem 1.4(3), Remark 2.4 and Example 2.7, for the positive cycle degree norm, pushforward and numerical divisor injection.
* [R011] Main and A011, [finite fixed-group quotient cone descent](finite_quotient_cone_descent_r011.md), immutable body SHA-256 86884832cbdff9dfee965f03e9b58d378e627ce94ac608012d62cf92aed0bc87, freeze MKC-B2-FINITE-FIXED-GROUP-QUOTIENT-CONE-DESCENT-MAIN-R011-V1, canonical revision 9fdf87756731df33bd8177d25a57d082a5c08bc7871ecd5ddd1f6ec886f0708d. Its joint convex lemma is reproduced in §1. The present argument replaces its actual-group kernel proof, rather than using the neutral/klt hypothesis from that proof.

All assertions are submitted for a fresh nonauthor mathematical audit. The original general conjecture and its prescribed scope are unchanged.

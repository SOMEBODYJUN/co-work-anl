# Relative nef domains and all weak targets through finite pseudo-quotients

Main R019, author /root. Complete candidate for different-author review. The new point is a relative A/C implication that uses no shape, pointedness, or fundamental domain for the movable cone. Main R017 supplies small regularization and the intrinsic trace-extension argument; here the representation used for regular automorphisms is the original Cartier representation. The absolute and relative universal Morrison–Kawamata A/B/C remain OPEN.

## 1. Exact hypothesis and conclusions

All varieties are normal and projective over \(\mathbb C\); every morphism is over a prescribed normal projective \(S\). A neutral pair means an effective real klt pair \((X,\Delta)\) with \(K_X+\Delta\equiv_S0\). Do not assume factoriality or connected fibres over \(S\). Write \(X\to S_0\to S\) for its actual Stein factorization. The finite map may be nontrivial. All numerical spaces in the nef assertions are Cartier classes modulo degrees on **all** \(S\)-contracted complete curves.

A weak pair is the original nonextracting weak log canonical model, with its actual strict pushed coefficients. The set includes divisorial markings and nonfactorial targets. Use the unmarked pair isomorphism convention over \(S\). For such a pair \(W\), let A(W) mean an ordinary rational polyhedral fundamental domain on
\[
 E_A(W)=\operatorname{Eff}_{\mathrm{Cartier}}(W/S)\cap\operatorname{Nef}(W/S)
\]
for the faithful image of the **full actual** \(\operatorname{Aut}(W/S,\Delta_W)\). Effectivity means finite nonnegative real sums of effective Cartier classes. An ordinary domain has trivial stabilizer and its interior misses every other entire closed translate. At a contraction target without a prescribed boundary use the full regular automorphism group.

Define the source property
\[
 \mathcal W(X):\quad
 \begin{cases}
 \text{there are finitely many unmarked weak pairs of }(X,\Delta)/S;\\
 \text{A(W) holds on every one of these weak pairs.}
 \end{cases}                                                     \tag{1.1}
\]
It is an explicit premise, not a known assertion for arbitrary neutral pairs.

**Theorem 1.** Suppose \(\mathcal W(X)\). Let \(G\) be any finite subgroup of the actual coefficient-preserving \(\operatorname{PsAut}(X/S,\Delta)\). Choose a projective small crepant regularization \(X\dashrightarrow Z\) of this action and take its finite quotient \(Y=Z/G\) with the ramification boundary. Then \(\mathcal W(Y)\) holds. All normal connected projective-over-\(S\) contraction targets from **all** weak pairs of \(Y\) have finitely many unmarked isomorphism types, and each has an ordinary effective Cartier nef domain. These statements are independent of the chosen small regularization and propagate through every finite succession of such operations. The groups at later stages need not lift to any earlier stage.

**Theorem 2.** Under \(\mathcal W(X)\), for every fixed finite abstract group \(F_0\), homomorphisms
\(F_0\to\operatorname{PsAut}(X/S,\Delta)\) have finitely many conjugacy classes. In particular the finite subgroups of order at most any fixed \(N\) have finitely many actual conjugacy classes. For that fixed \(N\), the weak pairs and all connected targets arising from all **one-step** small regularized quotients form finite total sets. No bound uniform in tower length is claimed.

Theorems 1–2 do not assert movable B in general. A specific nef line is not asserted semiample merely because its numerical class has an effective representative. Sections 2–5 also prove two useful conclusions without the full premise (1.1): A descends under a finite **regular** quotient of a neutral pair; and A on a neutral source gives finite connected targets and A on each target.

## 2. The regular Cartier kernel over the original base

Set \(R=\operatorname{Aut}(X/S,\Delta)\), \(V=N^1_{\mathrm{Cartier}}(X/S)_{\mathbb Q}\), \(\rho:R\to\Gamma\subset\operatorname{GL}(V)\), and \(K=\ker\rho\). The Cartier numerical lattice is finite rank, spans \(V\), and is preserved by regular maps. The induced Stein action has finite image in \(\operatorname{Aut}(S_0/S)\). Let \(K_0\) be the subgroup of \(K\) fixing \(S_0\), put \(k=\mathbb C(S_0)\), and let \(X_\eta\) be the connected generic fibre.

A rational effective neutral klt boundary with the same support exists by the finite-support rational Cartier-locus argument of Main R014. On a small factorialization the conditions are rational affine numerical equations; the actual base-plus-principal expressions descend through the small map. Relative numerical-zero abundance gives an actual adjoint multiple pulled back from the **connected** \(S_0\). Its restriction to \(X_\eta\) is rationally linearly trivial. Thus
\[
 A=\operatorname{Aut}^0(X_\eta,\operatorname{Supp}\Delta_\eta)
\]
is an abelian variety over \(k\). This uses the identity component, so finite permutations of components or coincidences of real coefficients cause no change. The geometric assertion is Xu's theorem, applied to the rational boundary and descended in characteristic zero. [Main R014](rational_boundary_all_targets_r014.md) · [Hacon–Xu, Corollary 1.6](https://arxiv.org/pdf/1107.4149) · [Xu, Theorem 4.5](https://arxiv.org/pdf/1611.01804)

Put \(B=K_0\cap A(k)\), using the injective restriction to the generic fibre. For any relatively ample Cartier \(H\), an element of \(K_0\) fixes the geometric numerical class of \(H_\eta\). Spread each geometric generic curve after a finite field extension and specialize its intersection degree to see that relative numerical triviality implies this assertion. The numerical polarized stabilizer on the geometric normal projective fibre has finitely many components. Its weighted-support stabilizer has identity component \(A_{\bar k}\). Consequently \(K_0/B\) is finite. This argument concerns regular maps throughout and does **not** identify the Cartier kernel with an intrinsic pseudo-kernel. [Brion, Theorem 2.10](https://www-fourier.univ-grenoble-alpes.fr/~mbrion/autos_final.pdf)

If \(H_0\subset\Gamma\) is finite and \(D_{H_0}=\rho^{-1}(H_0)\subset R\), then \(B\triangleleft D_{H_0}\): conjugation preserves the relative numerical and Stein kernels and carries the connected generic support group to itself, also under a semilinear Stein permutation. Since \(D_{H_0}/K\), \(K/K_0\) and \(K_0/B\) are finite,
\[
                         D_{H_0}/B\text{ is finite}.             \tag{2.1}
\]

The arithmetic fact needed below is
\[
                         B/mB\text{ and }B[m]\text{ are finite for every }m>0.   \tag{2.2}
\]
Here are the geometric and arithmetic steps, retaining the nonfactorial model. Let \(I\) be the image of the constant \(k/\mathbb C\)-trace in \(A(k)\). Main R017 §3 proves that **every** point of \(I\) extends as a regular automorphism of this very model, preserving each boundary component and acting trivially on its intrinsic Weil numerical lattice. In particular \(I\subset B\), although the present kernel may be larger than the intrinsic one.

For precision, that trace argument first uses the rational neutral boundary and an adjoint pluriform together with the actual base line. The connected proper generic group has no nontrivial character on the one-dimensional log pluriform space; it therefore preserves the computed log discrepancies of all valuations. For a klt pair only finitely many **exceptional** prime valuations have log discrepancy at most one. Over each of their finitely many proper base centres, and those of the vertical boundary, include the finitely many on-model prime components above that centre. A finite permutation kernel in \(A(k)\) preserves every on-model prime valuation in both directions and all actual coefficients. Thus it extends small. The trace image is divisible, so it lies in this finite-index kernel. Its induced integral lattice action is trivial because all finite congruence quotients of a divisible abelian image are trivial and separate integral matrices. An intrinsic numerically trivial small map carries an actual ample Cartier line to a rational Cartier ample line; equality of its codimension-one section algebras makes it regular by relative Proj. This proves the required trace inclusion without assuming a Cartier action for every pseudo-map of a nonfactorial space. [Main R017, §§1–3](relative_pseudo_groups_and_small_quotients_r017.md)

Lang–Néron now makes \(A(k)/I\), and hence its subgroup \(B/I\), finitely generated. Divisibility of \(I\) gives finiteness of \(B/mB\), and \(B[m]\subset A(\bar k)[m]\) is finite. This proves (2.2). It is not necessary that the trace be preserved by every semilinear conjugator. [Conrad, Theorem 7.1](https://math.stanford.edu/~conrad/papers/Kktrace.pdf)

For any action of a finite group \(F_0\) on \(B\), set \(m=|F_0|\). The maps
\[
 H^1(F_0,B)\longrightarrow H^1(F_0,mB)\longrightarrow H^1(F_0,B)
\]
have finite kernels: use respectively the exact sequences with \(B[m]\) and \(B/mB\). Their composite is multiplication by \(m\), zero in finite-group cohomology. The first map therefore has finite image and finite kernel, so \(H^1(F_0,B)\) is finite. This applies to every conjugation twist, not just a trivial action.

For a fixed numerical homomorphism \(r:F_0\to\Gamma\), all actual regular lifts lie in \(D_{r(F_0)}\). There are finitely many projections to the finite group (2.1). For one projection with a lift, compare with a fixed lift; the differences are \(B\)-cocycles for its conjugation action. The finite cohomology set gives finitely many \(B\)-conjugacy classes, hence finitely many \(K\)-conjugacy classes. Keeping only lifts with the prescribed \(r\) cannot enlarge the count, since \(B\subset K\).

In particular, for every finite actual regular \(G\subset R\),
\[
 [C_\Gamma(\rho(G)):\rho(C_R(G))]<\infty .                       \tag{2.3}
\]
The numerical centralizer acts on the finite set of \(K\)-conjugacy classes of **labelled** lifts of \(G\to\Gamma\). The stabilizer of the original inclusion is exactly the image of its actual centralizer: correcting a numerical lift by an element of \(K\) gives an element centralizing every original deck transformation. Invisible elements of \(G\) and its Stein action are included.

## 3. Pointed nef geometry and finite actual regular actions

Let \(C=\operatorname{Amp}(X/S)\), \(\bar C=\operatorname{Nef}(X/S)\), and \(C_+=\operatorname{cone}(\bar C\cap V)\). The curve-defined nef cone is pointed, even if the movable cone has lineality. The ample cone is its full-dimensional interior. Every relatively ample class is a finite positive combination of rational relatively ample classes, and each rational one is effective after a twist from the projective base. Thus \(C\subset E_A(X)\).

If A(X) holds with rational cone \(\Pi\subset E_A(X)\), then \(\Pi\subset C_+\) and \(\Gamma\Pi\supset C\). Looijenga's Proposition–Definition 4.1 gives equality for the **same** cover, \(\Gamma\Pi=C_+\). The assumed cover of the entire actual effective nef cone therefore yields
\[
                            E_A(X)=C_+.                         \tag{3.1}
\]
This does not assert \(C_+=\bar C\). [Looijenga, Proposition–Definition 4.1](https://arxiv.org/pdf/0908.0165)

We use two pointed-cone consequences, with their finite-group mechanisms made explicit. A polyhedral-type action admits a whole invariant rational fan with finitely many cone orbits. A finite numerical subgroup fixes the average of an ample point and hence preserves the fan cell containing that point in its relative interior. A cell meeting the ambient ample interior has finite stabilizer: its primitive ray vectors are permuted, and their sum is an ambient interior point, whose lattice stabilizer is finite. Moving such a cell into the finite orbit list places every homomorphism from a fixed finite group into one of finitely many finite stabilizers. Thus numerical homomorphisms have finitely many conjugacy classes. Section 2 then gives finitely many **actual regular** homomorphisms \(F_0\to R\) up to \(R\)-conjugacy, whenever A(X) holds.

For a finite numerical subgroup \(H_0\), apply the same fan argument to its fixed ample locus. After moving a cell into the finite list, the labelled conjugate \(H_0\)-action in its finite stabilizer has only finitely many possibilities. Two cell identifications giving the same labelled action differ by the centralizer of \(H_0\). The fixed cones of this finite list therefore give a rational polyhedral centralizer cover of the fixed ample interior. Their generators are rational nef fixed vectors; Looijenga 4.1 upgrades it to the fixed rational hull. Averaging rational nef presentations gives
\[
              C_+\cap V^{H_0}=(C\cap V^{H_0})_+.                \tag{3.2}
\]
This is the whole-fan fixed-cell argument of Main R011–R012; boundary-only cells with infinite stabilizers were not used. [Main R012, §§2–4](normal_projective_finite_descent_r012.md) · [Looijenga, Application 4.14](https://arxiv.org/pdf/0908.0165)

The final ordinary-domain step in these pointed spaces is also exact: choose a rational dual interior point with trivial stabilizer, using properness and discreteness on a compact order interval, and the polyhedral-type minimization domain. Every comparison with a nonidentity translate is a nonzero linear functional, strictly positive on the domain interior. Thus the interior is disjoint from the entire other closed translate and the stabilizer is trivial. If the numerical space is zero the faithful group is trivial and the singleton domain suffices.

## 4. A descends under a finite regular quotient

Let \(q:X\to Y=X/G\) for finite actual regular coefficient-preserving \(G\). The finite discrepancy formula with the ramification boundary makes \(Y\) neutral and klt, with an effective real boundary. Rational invariant boundary approximations and convex combination justify the real case without factoriality.

On Cartier numerical spaces, finite pullback and curve lifting give
\[
 q^*:N^1_{\mathrm{Cartier}}(Y/S)_{\mathbb Q}\simeq V^G .        \tag{4.1}
\]
For surjectivity average a rational Cartier representative of an invariant class. An invariant rational Cartier divisor descends to a rational Cartier divisor: use a local equation simultaneously on the finite orbit and its finite norm, or the tensor of its translated line bundles and a suitable power to descend. This also proves the required Cartier assertion on a nonfactorial quotient. Curves lifting all contracted curves prove injectivity and equivalence of nefness. No identification with an unproved quotient of Néron–Severi groups is used.

The same is true of the actual finite-sum effective Cartier nef cones. To see the potentially nonfactorial real step, write a fixed class as a finite positive real sum of effective Cartier classes and average this presentation. Each orbit sum of its actual effective Cartier divisors is an invariant effective Cartier divisor and descends as an effective rational Cartier divisor by the local norm. This gives a finite positive effective presentation downstairs, without requiring the individual orbit sums to be nef. Curve lifting handles nefness of the total class. Hence
\[
                   q^*E_A(Y)=E_A(X)\cap V^G.                   \tag{4.2}
\]

Assume A(X). Equations (3.1)–(3.2) and the fixed-cell cover give a cover on (4.2) by the numerical centralizer. Equation (2.3) replaces it by the image of the actual regular centralizer after taking finitely many translates of the covering cone. Those actual maps descend to coefficient-preserving regular automorphisms of \(Y/S\). The full downstairs group, including nonlifting maps, contains these maps and preserves (4.2), so it has the same finite polyhedral orbit-cover property. Pointed nef refinement in §3 gives the required ordinary full-group A(Y).

Only the nef cone entered this proof. There is no relative movable-cone pointedness or affine-block premise and no claim that every finite numerical symmetry has an actual lift.

## 5. A on a neutral source controls every connected target

Let \(W/S\) be one neutral pair satisfying A(W), with an actual effective nef cover \(\Pi\). For a connected contraction \(h:W\to T/S\) to a normal projective-over-\(S\) target, pull back an ample target polarization and move its numerical class into \(\Pi\) by an actual regular pair automorphism of \(W\). The minimal face of \(\Pi\) containing it records exactly its zero curve degrees: every curve functional is nonnegative on \(\Pi\), and vanishing at a relative-interior point is equivalent to vanishing on that whole face.

Two connected contractions with these same zero curves have isomorphic targets. Indeed, if a component of a fibre of one had positive-dimensional image under the other, projective slicing would give a complete curve in that fibre with positive-dimensional image. This contradicts the curve condition. Connectedness joins the images of fibre components, so each map is constant on the other's fibres; normality and the proper graph give the mutually inverse factorizations. Therefore the finite faces of \(\Pi\) give a finite set of unmarked connected targets from \(W\). This applies to a nonfactorial source and to targets without an adjoint.

Fix one such \(h\) and let its polarizations vary. For each attained face \(F\), choose one occurrence
\(h_F=h\circ a_F^{-1}:W\to T\), with \(a_F\in\operatorname{Aut}(W/S,\Delta_W)\), and put
\[
 j_F=h_F^*:N^1(T/S)\hookrightarrow N^1(W/S),\qquad
                         Q_F=j_F^{-1}(\Pi).                    \tag{5.1}
\]
The injection is rational and detects nefness by lifting curves. Thus \(Q_F\) is rational polyhedral and nef. If another polarization is moved into the same face by \(a\), the maps \(h\circ a^{-1}\) and \(h_F\) have the same curves and differ by an **actual** target automorphism. This gives an ample-cone cover of \(T\) by the finitely many \(Q_F\) under its full actual group. If \(h\) is birational and the target has its strict boundary, the comparing maps and the source pair automorphisms show that the target automorphism preserves every coefficient. Every real ample polarization is included: the source cover holds on real classes, and the vanishing-curve criterion depends only on the fixed underlying map. An attained face admits a rational polarization occurrence because (5.1) is rational and relative ampleness is open.

It remains to prove that this cover has the **original effective** target. A rational generator \(d\) of \(Q_F\) has an effective rational Cartier numerical witness \(D\) on \(W\) for \(j_Fd\). Indeed an effective finite real presentation of this rational vector can be rationalized by rational linear feasibility in its finite Cartier support. Choose a rational neutral klt boundary \(B_0\) on \(W\) and a small rational \(\epsilon>0\) such that \((W,B_0+\epsilon D)\) is klt. Both
\(K_W+B_0\) and \(K_W+B_0+\epsilon D\) have numerical degree zero over the **connected** \(h_F\). Relative numerical-zero abundance applied twice makes appropriate actual multiples of both adjoints pullbacks of line bundles from \(T\). Subtracting gives
\[
                           nD\sim h_F^*L_T                     \tag{5.2}
\]
for some \(n>0\) and an actual line \(L_T\). Since \(D\) is effective and \(h_{F*}\mathcal O_W=\mathcal O_T\), its nonzero section descends to a section of \(L_T\). Curve lifting in (5.2) gives \([L_T]=nd\). Thus every rational generator of every \(Q_F\) is actually effective. This uses neither semiampleness of an arbitrary nef line nor a norm under an arbitrary nonflat contraction.

For the reverse inclusion into the rational nef hull, take an arbitrary finite effective real Cartier nef class on \(T\). Choose its actual finite effective Cartier support, pull it back to a small factorialization of \(W\), and choose a rational neutral klt boundary there. A sufficiently small rational coefficient polytope in the pulled-back effective support is klt. The fixed-model Shokurov rational nef polytope for the log adjoints projects to a rational polytope of nef classes. All its numerical directions remain pullbacks from \(T\); curve lifting therefore makes all rational projected vertices nef on \(T\). After scaling, the original real class is a finite nonnegative combination of these rational nef classes. This proves
\[
 E_A(T)\subseteq\operatorname{Amp}(T/S)_+.
\]
The rational nef polytope is the nonbig fixed-model theorem, not a finite-model assertion for arbitrary boundary perturbations. [Kawamata, Theorem 2.10.1(2)](https://chenjiangfudan.github.io/home/pdf/kawamata_book_2024.4.pdf)

Finally the cone spanned by the finitely many \(Q_F\) lies in \(E_A(T)\) by (5.2), and its actual translates cover the ample interior. Looijenga 4.1 makes its orbit the entire rational nef hull. The preceding inclusion and the actual effectivity of the cover give equality with \(E_A(T)\). The ordinary refinement proves A(T), including a target that is neither klt nor neutral. This completes the target assertion.

There is a useful optional strengthening. If \(\operatorname{Nef}(W/S)\) itself is its rational hull, then the whole \(\operatorname{Nef}(T/S)\) is its rational hull: express each pullback point in a finite rational nef cone upstairs and intersect that cone with the rational pullback subspace. Rational polyhedral intersection supplies rational nef generators downstairs. The two-adjoint argument (5.2) then makes the whole target nef cone effective. This is still a statement about numerical representatives.

## 6. Normalize every quotient weak target

First let the finite group act regularly on a source \(X\) satisfying (1.1), and write \(Y=X/G\). For any stipulated weak marking \(Y\dashrightarrow W\), two-sided negativity for the difference of compatible adjoint pullbacks makes it crepant; the target is klt and neutral. Normalize \(W\) in \(\mathbb C(X)\), obtaining \(a:Z\to W\). The field action is regular on this normalization and \(Z/G=W\).

A prime of \(Z\) lies above a prime of \(W\). That prime is a retained prime valuation on \(Y\), and its DVR has exactly the same extensions in \(\mathbb C(X)\) on \(X\) and on \(Z\). Thus \(X\dashrightarrow Z\) extracts no prime. At retained primes the ramification indices agree, so
\[
              K_Z+\Delta_Z=a^*(K_W+\Delta_W)
\]
has the actual effective strict transform of \(\Delta\), with no negative coefficient invented by normalization. It is real Cartier, klt by the finite discrepancy formula, and neutral by curve lifting. Two-sided negativity again makes this a weak marking of the original source. This is the prime/inertia normalization argument of Main R015 and R017, and includes nonfactorial and divisorial weak targets. [Main R015, §3.2](albanese_all_models_and_augmented_irregularity_r015.md) · [Main R017, §5](relative_pseudo_groups_and_small_quotients_r017.md)

By (1.1) there are finitely many unmarked possibilities \((Z_i,\Delta_i)\) for \(Z\). Transporting its actual action to one fixed representative gives a homomorphism \(G\to\operatorname{Aut}(Z_i/S,\Delta_i)\). A(Z_i) and §3 give finitely many such homomorphisms up to actual regular conjugacy. Their quotients and the inertia-determined boundaries therefore give finitely many possibilities for \((W,\Delta_W)\). Section 4 gives A(W) for each. Hence \(\mathcal W(Y)\) holds. Section 5 applied to this finite weak list proves finiteness and A for all connected targets from it. The proof does not need finite actual automorphism groups on the \(Z_i\); finite conjugacy of the specified finite actions is sufficient.

## 7. Small regularization, choices and iteration

Main R017 Theorem 1 regularizes any finite actual pseudo-group on a projective small crepant neutral model \(Z\), without a movable-cone shape premise. It need not be Q-factorial. Small crepant markings preserve the **entire** weak-pair sets by composition: the retained prime valuations, actual coefficients and crepant adjoint data are the same. Thus \(\mathcal W(X)\) transfers to \(Z\), and §6 applies to \(Z/G\).

Two chosen small regularizations give invariant function fields with the same prime valuations: the source prime sets agree, their finite group orbits and inertia indices agree, and the quotient coefficients agree. The two quotient models are small crepant marked models of the same quotient pair. Their entire weak-pair sets therefore coincide, as do the connected targets from those weak pairs. All asserted nef statements apply on each relevant model. This is choice independence in the original unmarked conventions, not an assertion that two chosen compact quotients are themselves isomorphic.

The result supplies exactly (1.1) on the new quotient, so it can be applied again to any finite actual pseudo-group of that new space. There is no lifting premise in this induction. This proves Theorem 1.

For Theorem 2, regularize the finite image of a homomorphism \(F_0\to\operatorname{PsAut}(X/S,\Delta)\). Its regularization belongs to the finite weak list. Keep only list members attainable by a small marking and choose one actual small marking from \(X\) for each. Comparing any other small marking into that same representative differs by an actual coefficient-preserving pseudo-automorphism of \(X\). On the chosen representative §3 gives finitely many regular homomorphisms from \(F_0\) up to regular conjugacy. Conjugating back by the chosen marking proves the assertion for the original pseudo-group. Noninjective homomorphisms cause no difficulty, since their finite images are the groups regularized. There are finitely many finite abstract groups of order at most \(N\). For each of their finitely many action classes, §6 gives finitely many quotient weak pairs, and §5 gives finitely many connected targets. This proves the bounded-order total-set assertion.

## 8. What this reduction does not supply

The property (1.1) is not proved here for an arbitrary neutral pair. Even assuming it, this argument produces no full effective relative movable domain: an effective boundary class with a nonbig horizontal generic restriction need not have a proved nef marking. Absolute dense-interior arguments cannot simply be applied through relative lineality. The companion R019 rank-one theorem verifies the needed premises in one existing geometric regime and separately supplies B there. General higher-rank generic effective boundary coverage and the arbitrary-dimensional zero-irregularity absolute core remain unpaid.

This paper does not strengthen an author-candidate family result merely by taking its quotient. Every application must identify the actual finite weak list and A on **each** weak pair, or separately prove (1.1). All mathematical conclusions above await exact different-author review; program structure checks cannot verify them.

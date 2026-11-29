# Arithmetic generic rank one over the original base, including pseudo-quotient towers

Main R019, author /root. Complete candidate for different-author review. The connected Q-factorial theorem with arbitrary vertical classes is the already completed B003 theorem, not a new result of this paper. The new assertions proved here are its full original-base movable refinement, the original nonfactorial nef and intrinsic movable statements with A on every weak and connected target, and stability under arbitrary finite small regularized pseudo-quotient towers. The proof uses the companion R019 nef/all-weak descent theorem. Universal arbitrary-dimensional A/B/C remain OPEN.

## 1. The exact geometric class

Let \(f:(X,\Delta)\to S\) be a projective surjection of normal projective complex varieties, with an effective real klt boundary and \(K_X+\Delta\equiv_S0\). Let \(X\to T\to S\) be the actual Stein factorization and \(k=\mathbb C(T)\). Assume there is a projective small Q-factorialization \(X^q\to X\) for which the connected function-field generic fibre \(F^q\) has
\[
                               \rho(F^q/k)=1.                  \tag{1.1}
\]
The fibre has positive dimension. Its Picard number here is arithmetic, before algebraic closure. There is no restriction on its geometric Picard number, the total dimension, the number or classes of vertical primes, or jumps in fibre dimension. In §4 we prove that (1.1) is independent of the chosen small factorialization and is equivalent to saying that the actual connected generic fibre of \(X\) is Q-factorial over \(k\) and has arithmetic Picard number one.

**Theorem.** Under (1.1):

1. The original Cartier nef cone of \(X/S\) is entirely finite-sum effective and equals its rational hull. The full faithful coefficient-preserving regular group has an ordinary rational polyhedral domain on it.
2. On a Q-factorial \(X\), the original finite-sum effective closed-movable intersection has an ordinary domain for the full faithful coefficient-preserving pseudo-group over the **original** \(S\). On an arbitrary \(X\), the same assertion holds in the explicitly corrected intrinsic Weil numerical space, not an unproved strict-transform action on Cartier classes. The actual finite-sum moving cone equals this effective closed-movable intersection. The closed movable rational hull has its separate weak-domain assertion.
3. Every nonextracting weak pair is included in a finite unmarked list over \(S\), including divisorial markings and nonfactorial targets. The normal connected contraction targets from **all** weak pairs form a finite unmarked list. Every weak pair and every such connected target has a whole Cartier nef cone equal to its effective cone intersection and its rational hull, with an ordinary full-group nef domain.
4. These conclusions and hypothesis (1.1) persist through every finite succession of quotients by finite actual coefficient-preserving pseudo-groups after projective small crepant regularization. Regularizations and quotients can be nonfactorial; actions at later stages need not lift. For a fixed source and an order bound, there are finitely many conjugacy classes of finite actual pseudo-groups and finitely many total one-step quotient weak and connected target types.

Every ordinary domain has trivial stabilizer and separates its interior from every nonidentity whole closed translate. Nef statements concern numerical classes; no assertion is made that every numerically equivalent actual nef line is semiample. The strong claims are for the stated rank-one class and do not give (1.1) for arbitrary fibres.

## 2. Precisely what is taken from the connected theorem

Suppose first that \(X\) is Q-factorial and work over its connected \(T\). The restriction
\[
       N^1(X/T)_{\mathbb Q}\longrightarrow N^1(F/k)_{\mathbb Q}
\]
is onto: close a divisor representing a generic Cartier line as a Weil divisor on \(X\) and clear its Cartier index. A relatively numerically trivial line restricts numerically trivially, by spreading each geometric generic curve after a finite extension and specializing degrees. Thus the arithmetic rank-one image formulation in B003 is exactly (1.1) here.

Keep the notation \(V=N^1(X/T)_{\mathbb R}\), \(s\) for a positive rational generic height normalized on a fixed ample class, \(W=\ker s\), and \(U\subset W\) for the span of **all** vertical prime classes. The connected theorem proves the following operative ingredients:

- The full coefficient-preserving numerical pseudo-group \(\Gamma_T\) has finite action on \(U\), finite linear action on \(W/U\), a full lattice of actual translations on the height-one affine space in \(V/U\), and finite kernel on \(V/U\). The last assertion follows from the reviewed projective numerical no-shear argument. A genuine generic lift and actual prime closures, not an abstract affine action, supply the lattice.
- The actual effective cone is \(\{s>0\}\cup U\). Both signs of every vertical class have effective representatives. A horizontal effective class has positive height. The actual finite-sum moving cone agrees with the effective closed-movable intersection.
- For any **specified finite** list of effective rational divisors that are generically ample, together with finitely many effective rational vertical divisors, the intersection of their numerical cone with closed movability is rational polyhedral and covered by finitely many whole marked nef pieces on actual small crepant Q-factorial models. This is B003 §3, not a universal geography theorem for nonbig horizontal divisors. Its common open and every intermediate canonical target are checked there using Hashizume and the fixed-model rational nef theorem.
- The whole nef cone is actually effective and is its rational hull, and it has the ordinary full regular-group domain. There are finitely many weak pairs and connected targets from all nonextracting normal projective birational targets. Each weak target is obtained by an actual morphism from a small model after a genuine coefficient-preserving marking change, using its own polarization and unchanged complete section algebra.

The complete proof and its exact audits are earlier inputs. [B003, §§2–8](../informed-b/rank_one_domains_with_vertical_divisors_r003.md) · [No-shear proof](../independent/vertical_shear_001.md) · [Its audit](../informed-a/review_vertical_shear_r002.md) · [B003 release audit](../informed-b/review_rank_one_vertical_release_r005.md)

In particular nothing below replaces the finite-support good-model argument by a density assertion or assumes that the entire nef cone is one rational polyhedral cone. The next section needs the flexibility of its **specified finite list**, rather than only the old connected group's particular chamber.

## 3. The ordinary movable domain for the full original-base group

### 3.1. The finite extension and the actual cones

A complete curve on \(X\) is contracted over \(S\) exactly when it is contracted over \(T\), since \(T\to S\) is finite. The Cartier numerical, nef and actual effective spaces are identical. Relative moving systems are identical as well: for a divisorial sheaf \(\mathcal L\), the map \(\nu^*\nu_*f_{T*}\mathcal L\to f_{T*}\mathcal L\) is surjective on an affine chart of the finite map \(\nu:T\to S\). The relative evaluation images on \(X\) therefore agree. Take their finite positive sums and closures only after this identification.

An actual pseudo-automorphism over \(S\) acts on \(f_*\mathcal O_X\): on a normal open, regular rational functions are determined by their orders at its prime divisors, which a pseudo-isomorphism identifies. Hence it induces a regular automorphism of \(T/S\). The latter group is finite, as it injects into the automorphism group of \(k/\mathbb C(S)\). Its kernel is the actual over-\(T\) group. Thus its faithful numerical image \(\Gamma_S\) contains \(\Gamma_T\) as a finite-index normal subgroup. The same argument applies to regular maps. It is only a finite extension statement, and is not by itself ordinary movable separation. [The Stein identification in I003, §§2 and 10](../independent/stein_domains_003.md)

The full \(\Gamma_S\) preserves \(U\): it permutes vertical prime valuations together with their finitely many allowed base images. Its image on \(U\) is finite, since finitely many such prime classes span \(U\), and above a fixed proper base centre only finitely many on-model primes occur. It preserves \(W\) because generic numerical triviality is invariant under the generic semilinear correspondence. For detail, the generic correspondence is small between the Q-factorial arithmetic rank-one fibres over two conjugate embeddings of \(k\). The actual transform of an ample generic line is big, hence a positive multiple of the unique ample numerical ray. It is ample; the ample-marking section-algebra argument makes the generic correspondence an isomorphism. Thus its numerical action is defined and preserves that ray.

The quotient lattice \(V/W\) has rank one. Its positive primitive generator is fixed by every invertible integral action, so \(s\) is invariant under the whole \(\Gamma_S\), with the original normalization retained. Finiteness of the linear image on \(W/U\) passes from \(\Gamma_T\) to its finite extension. The full discrete translation lattice of the connected subgroup remains present. Finally
\[
                  J=\ker(\Gamma_S\to\operatorname{GL}(V/U))
                      \quad\text{is finite}.                  \tag{3.1}
\]
Its intersection with \(\Gamma_T\) is the finite connected kernel, and this intersection has finite index in \(J\). No new no-shear claim for an arbitrary disconnected source is needed.

### 3.2. Build a chamber for this entire affine group

On the affine slice \(s=1\) of \(V/U\), the **full** image of \(\Gamma_S\) has finite linear part, a full translation lattice and bounded-denominator integral affine matrices. Choose a rational positive definite metric invariant under its finite linear part and a rational centre with trivial stabilizer. Such a centre exists: lattice discreteness and finite linear part make the set of elements fixing some point of a fixed compact ball finite, so one can avoid their finitely many proper affine fixed spaces. The nearest-orbit cell \(Q\) is a bounded rational polytope. Comparisons with the positive and negative basis periods first bound it; after that, only finitely many orbit centres can cut it. Every orbit has a nearest point. Each nonidentity comparison is strict in its interior and reversed on the whole corresponding closed translate. If the slice has dimension zero, take its unique point and the trivial faithful affine action.

Let \(p:V\to V/U\) and \(D_Q=\mathbb R_{\ge0}Q\). Each rational vertex of \(Q\) is a rational convex combination of finitely many points in the connected translation lattice orbit of a fixed ample class. Taking that same combination of the actual transformed effective ample divisors gives an effective rational movable divisor whose generic restriction is ample and whose projected class is that vertex. Choose finite effective rational representatives for both signs of a vertical prime basis. Consequently
\[
 \mathcal R=p^{-1}(D_Q)
\]
is the numerical cone generated by a finite list of actual generically ample effective rational divisors and effective rational vertical divisors.

Apply **the finite-list lemma** of B003 §3 over connected \(T\) to this new list, which was chosen for the full \(\Gamma_S\). It yields
\[
 \Pi_0=\overline{\operatorname{Mov}}\cap\mathcal R
       =\bigcup_a K_a,\qquad
 K_a=\mathcal R\cap\alpha_{a*}^{-1}\operatorname{Nef}(M_a/T),   \tag{3.2}
\]
where the \(M_a\) are actual projective small crepant Q-factorial models, the pieces and their convex union are rational polyhedral, and every rational ray has a genuinely moving multiple. All identifications remain valid over \(S\). This is why simply taking an arbitrary finite extension of an old movable chamber was unnecessary.

The full \(\Gamma_S\)-translates of \(\Pi_0\) cover every positive-height point of the actual effective movable cone. Every effective point of height zero is in \(U\) and is already in \(\Pi_0\). Thus this is an all-real boundary cover. It is full-dimensional because the cone contains the open ample cone and the integral group is countable. Its interior projects into the interior of \(D_Q\), since linear projection is open and \(\Pi_0\subset p^{-1}(D_Q)\). Elements acting nontrivially on \(V/U\) have their entire closed translates disjoint from this interior, by the nearest-orbit cell. Its remaining setwise stabilizer is exactly the finite \(J\) in (3.1).

Cut \(\Pi_0\) by \(\ell(x)\le\ell(jx)\) for all \(j\in J\), where \(\ell\) is a rational functional fixed by no nonidentity member of this faithful finite group. Finite minimization gives coverage, and every nonidentity inequality is strict in the resulting full-dimensional interior. The same reversed-inequality test excludes the entire other closed translate. This proves the ordinary movable assertion for the **full original-base** group, retaining both signs of vertical effectivity and every ineffective direction outside the actual cone. It is not an application of a general finite-index theorem for cones with lineality.

Each rational generator in (3.2) has an actual semiample strict transform on its selected small model by the finite-list lemma. Its source strict transform is relatively moving. Finite real combinations and genuine group translates therefore give equality of the finite-sum moving cone with the effective closed-movable intersection. The reverse inclusion from a moving class is immediate after a base twist. The weak rational-hull domain follows separately by quotienting the rational lineality of the closed movable cone and using the pointed refinement; lifting the quotient chamber adds the whole lineality and may leave an infinite stabilizer, just as in B003 §9. No ordinary assertion on that larger hull is made.

### 3.3. Nef and weak-pair passage through the finite Stein map

The whole nef cone was already equal to its rational hull and actual effective part over \(T\), and these are the same sets over \(S\). Its over-\(T\) rational cover remains an actual cover for the larger regular group. Pointed nef refinement gives ordinary A for the full regular group over \(S\); this step has no movable-lineality issue.

Every proper normal model birationally marked from \(X/S\) has a morphism to its same \(T\). Indeed the functions from the finite normal algebra of \(T/S\) are integral over functions of \(S\) and hence regular on this normal model. The morphism is projective by its graph in the finite base change. Weak-model curves, discrepancies and coefficients agree over the two bases. A connected contraction also carries this \(T\)-structure by its structure-sheaf direct image. Forgetting the \(T\)-structure gives a surjection of the corresponding unmarked isomorphism classes over \(T\) onto those over \(S\). Therefore the finite lists supplied by B003 remain finite over the original base. In particular no connected generic fibre has been substituted for the original disconnected morphism in a conclusion.

## 4. Generic birational rigidity in arithmetic rank one

We record an elementary marking fact that will pay every later rank assertion. Let \(F\) be a normal Q-factorial projective variety over a characteristic-zero field \(k\), with \(\rho(F/k)=1\). A nonextracting birational map
\(F\dashrightarrow F'\) to a normal projective target is an isomorphism.

Choose an ample Cartier line \(A'\) on \(F'\) and pull it back and push forward along a graph to get an effective rational Cartier divisor \(D\) on \(F\), after an allowed very ample multiple. For every common divisible degree, the complete section spaces of \(D\) and \(A'\) agree. Pull-push gives one inclusion, and normality together with the retained target prime valuations gives the other. Hence \(D\) is big, and in arithmetic rank one its numerical class is a positive multiple of the ample generator. It is ample. The complete Proj of an ample Cartier multiple reconstructs \(F\); the identical graded algebra reconstructs \(F'\). These identifications are the original marked function-field map, proving it an isomorphism. No geometric Picard-rank-one assertion is used.

A small marking or nonextracting map of total spaces induces a nonextracting map on their connected generic fibres: the closure of a generic prime is a total prime. All total normal birational targets retain the same marked Stein field. Applying the fact to \(F^q\) proves that the generic map \(F^q\to F_X\) in (1.1) is an isomorphism. Thus \(F_X\) is Q-factorial and rank one. Conversely if \(F_X\) has these properties, any projective small factorialization restricts to a projective small birational morphism to a Q-factorial target and is an isomorphism there: the pushforward of a relatively ample line is Q-Cartier and its pullback is that line, which precludes a contracted curve. This proves the equivalence and independence claimed in §1.

It follows also that **every** stipulated weak pair of \(X\) has the same actual connected generic fibre, with its coefficient-marked boundary, under its original generic birational marking. A small regularization changes no generic fibre in this class. This assertion about the actual generic models is stronger than preservation of a numerical rank alone.

## 5. Original nonfactorial sources and every target

Let \(q:X^q\to X\) be a projective small factorialization, with its strict boundary. It is crepant and neutral; (1.1) holds. Sections 2–3 give the full original-base assertions on \(X^q\). The intrinsic small-model comparison of I002 identifies the whole actual effective Weil movable cone, its closed mobility, the finite-sum moving classes and the full faithful pseudo-group of \(X\) with those on \(X^q\). Thus B transfers exactly in that corrected space. This does not manufacture a Cartier action on a nonfactorial \(X\). [I002, §§1–4](../independent/weil_descent_002.md)

The original Cartier nef assertion requires a different argument. The morphism \(q\) is connected. Apply the target theorem in the companion R019 §5 to the neutral source \(X^q\), where A and the equality of the **whole** nef cone with its rational hull are known. It gives A(X) for the full actual regular group of \(X\), and its optional strengthening makes the whole Cartier nef cone of \(X\) its effective part and its rational hull. It makes no claim that every automorphism lifts regularly to a fixed factorialization. [Relative nef and all-weak descent, §5](relative_nef_weak_quotient_descent_r019.md)

Small crepant precomposition identifies the entire sets of weak markings from \(X\) and \(X^q\), with all retained prime valuations and boundary coefficients. In particular B003 and §3.3 give finitely many weak pairs over \(S\). Let \(W\) be any one. By §4 its connected generic fibre is the same Q-factorial arithmetic rank-one variety. Choose a small factorialization \(W^q\to W\), which is generically an isomorphism. The Q-factorial theorem applies to \(W^q\) over its connected Stein base and then §3 over \(S\). Apply the companion target theorem to \(W^q\to W\) to get A(W) and whole-nef effectivity and rationality on this exact nonfactorial weak pair. Therefore the source property \(\mathcal W(X)\) of the companion is now proved, including A on **every** weak pair.

Finally, apply that target theorem to every connected contraction out of each member of the finite weak list. It gives finite connected-target lists and A on each target. The optional whole-nef conclusion applies again, since the whole nef cone of each weak source has just been shown to be its rational hull. This proves all assertions about the original Cartier spaces on these targets, including ones with no klt or neutral structure assigned. All effectivity is a finite real effective presentation; no limiting replacement of effective classes has entered.

The original finite-sum moving assertion on nonfactorial models uses reflexive moving Weil systems as in I002. The Cartier nef conclusion is literal and separate. These are the precise strongest formulations permitted by the original formulation-precision requirement.

## 6. Stability through arbitrary finite pseudo-quotients

Let a finite actual coefficient-preserving pseudo-group \(G\) act on a pair of this class. Main R017 Theorem 1 gives a projective small crepant regularization \(Z\), possibly nonfactorial, over the original \(S\). Its connected generic fibre is the same Q-factorial rank-one \(F\) by §4. Write \(Y=Z/G\), with its actual ramification boundary. It is a normal neutral real klt pair. Let \(k'\subset k\) be the corresponding connected Stein fields; they are a finite extension, and \(k'=k^G\) under the induced semilinear action. After localizing over the new Stein generic point, the finite quotient is a finite morphism from the old generic fibre, viewed as a \(k'\)-variety with constant field \(k\), to the connected generic fibre \(F_Y\).

The old generic source is Q-factorial as a scheme. A finite quotient of a Q-factorial normal variety is Q-factorial: pull back a Weil divisor, take a Cartier multiple on the source, choose a local equation simultaneously around the finite orbit and take its product norm. Its downstairs divisor is a positive multiple of the original Weil divisor. This works for a semilinear finite action and does not require a smooth or factorial total regularization. Thus \(F_Y\) is Q-factorial over \(k'\).

Finite pullback injects
\[
                    N^1(F_Y/k')_{\mathbb Q}\hookrightarrow N^1(F/k)_{\mathbb Q}.
                                                                    \tag{6.1}
\]
Curves lift under a finite dominant morphism; viewing the source over a finite smaller constant field does not change its divisor classes, complete curve tests or numerical space. An ample line downstairs pulls back to a nonzero ample class because the generic dimension is positive. Hence the target in (6.1) and its nonzero source both have dimension one. This is an arithmetic rank calculation. The geometric rank may remain larger, and no geometric invariant-subspace rank-one assertion is needed.

Choose a projective small factorialization \(Y^q\to Y\). Its generic restriction is a small projective morphism onto the Q-factorial \(F_Y\), hence an isomorphism. Hypothesis (1.1) holds on \(Y\). The proof of §§2–5 therefore applies afresh to its **own entire** groups, proving A/B/C and target domains on the quotient. The companion Theorem 1 also gives its A/C propagation from the already verified \(\mathcal W(X)\), but B here is paid separately by the preserved arithmetic generic rank one and the explicit full original-base construction of §3.

The same reasoning applies at every finite stage, including a later pseudo-group that has no lift through any earlier finite map. Choice of small regularization does not alter the generic fibre or the weak-pair set of the resulting marked quotient, by the common prime-orbit and inertia argument in the companion §7. Its Theorem 2 applies to the now verified \(\mathcal W(X)\), giving finite actual pseudo-group conjugacy for a fixed abstract finite group and the bounded-order total one-step quotient assertions. No finite actual regular-group premise is imposed and no bound uniform in the number of quotient steps is asserted.

## 7. Remaining universal obligations

This theorem does not extend the arithmetic rank-one hypothesis to a nonfactorial generic fibre having only Cartier Picard number one: a small factorialization might introduce additional generic numerical directions, so (1.1) must actually be checked. It does cover arbitrary nonfactorial **total** spaces whose generic fibre is Q-factorial of arithmetic rank one, arbitrary vertical class spans, and the original finite Stein action.

For higher generic numerical rank, an effective horizontal prime can restrict to a nonbig boundary class. The connected finite-support geography used in §3 then lacks its common-open good-model premise. In the absolute zero-irregularity core, generic translations can contribute no orbit reduction. Neither the nef/all-weak quotient theorem nor the present rank-one extension removes either obstruction. The unrestricted absolute and relative A/B/C remain OPEN; the new statements require exact different-author mathematical review.

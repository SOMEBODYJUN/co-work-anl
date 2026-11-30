# Encoding the original base in a boundary and a bounded-polarization criterion

Main R021, author /root. Complete candidate for nonauthor review. The base-encoding theorem below is a geometric argument. Its bounded-polarization corollary expressly uses the external constructibility theorem specified in section 6; the required uniform polarization bound is not proved. The arbitrary-dimensional original Morrison–Kawamata A/B/C remain OPEN.

Work over C. Let f:(X,Delta) -> S be a projective effective rational klt pair, with X and S normal projective, and K_X+Delta numerically trivial over the given S. X need not be Q-factorial. Use its connected Stein factor f_0:X -> S_0, followed by the finite morphism S_0 -> S. All model counts and original groups refer to this specified S. A weak marking is nonextracting, carries the strict boundary, and has the normal klt neutral target required in the original mission. It may contract divisors. No pseudo-action on a noninvariant Cartier space is presumed.

Write J=Aut(S_0/S), a finite group, and let H be the image in J of the full actual coefficient-preserving group PsAut(X/S,Delta). The induced Stein action is defined on the common prime open by the normal finite integral algebra; it extends as in Main R018. We use H as an actual finite subgroup of Aut(S_0), not merely as an abstract numerical image. Let q:S_0 -> T=S_0/H be its normal projective quotient.

## 1. The base-encoding theorem

**Theorem 1.** There is an effective rational Cartier sum E on X, pulled from S_0, with the following properties.

1. (X,Delta+E) is klt and its adjoint is the pullback of an ample Q-line on S_0. Thus it is an absolute good klt minimal pair with log canonical model exactly S_0.
2. Over the original S, its marked nonextracting weak maps are exactly those of (X,Delta). On every such target Y, the added boundary is the strict transform E_Y=f_{Y,0}^*E_0. All modified targets are absolute good klt pairs in one crepant birational class.
3. On the source, the actual groups satisfy

\[
 \operatorname{Aut}(X,\Delta+E)=\operatorname{Aut}(X/S,\Delta),\qquad
 \operatorname{PsAut}(X,\Delta+E)=\operatorname{PsAut}(X/S,\Delta).          \tag{1.1}
\]

The groups on the left are absolute. Equation (1.1) is an equality of actual maps. It is not an equality of absolute and relative numerical spaces.
4. Every absolute isomorphism between two modified weak pairs is over the original S. The forgetful map from absolute isomorphism classes of modified weak pairs to original over-S isomorphism classes of weak pairs is well-defined and surjective, and each fibre has at most |J| elements. The same assertions hold for any specified collection of marked weak models closed under changing an over-S marking, in particular for all projective Q-factorial small models.

The coefficients of E can be chosen pairwise distinct and different from every nonzero coefficient of Delta; their total is less than one. This theorem does not require standard coefficients, an irregularity restriction, A or B, or a finite-model hypothesis. It does not assert that the regular group of every modified weak target is the entire original over-S group on that target: its Stein image can be restricted to H. The full source statement (1.1) is exact.

## 2. A finite list of divisors whose stabilizer is exactly H

Suppose first dim S_0 > 0. Choose an ample line M_0 on T. Fix a rational number eta with 0 < eta < 1, smaller than every positive coefficient of Delta if its support is nonempty. Take a sufficiently high power M of M_0 so that M is very ample and

\[
                                L_0+\eta q^*M                         \tag{2.1}
\]

is an ample Q-line on S_0. Here L_0 is any actual Q-line with K_X+Delta ~_Q f_0^*L_0. Such L_0 exists by numerical-zero abundance on the connected Stein map: a generated multiple has a connected target finite birational over normal S_0, hence that target is S_0. This is the same actual line descent used in Main R019/R020. There is no assumption that L_0 descends to S.

Write N+1=h^0(T,M). Choose a basis s_0,...,s_N generically in this vector space and also the section s_*=s_0+...+s_N. Put

\[
 D_i=\operatorname{div}(s_i),\quad D_*=\operatorname{div}(s_*),\qquad
 B_i=q^*D_i,\quad C_i=f_0^*B_i,                                     \tag{2.2}
\]

and use the analogous starred notation. The finite list of sections can be chosen so that every C_i and C_* is reduced, they share no prime components, they contain no old boundary prime, and (X,Delta+C_i) and (X,Delta+C_*) are log canonical. These choices also avoid each specified proper image of an old vertical prime that would otherwise occur in all pullbacks.

Here are the relevant generality arguments. The pulled system is basepoint-free on X. On a log resolution of (X,Delta), its general member contains none of the finitely many exceptional divisors and is transverse to the fixed simple-normal-crossing support. Bertini gives the log-canonicity assertion, also for a system composed with a curve: a general fibre divisor on the smooth resolving space is reduced, and its distinct fibre components are disjoint there. General members of the base system avoid branch components of q and all finitely many forbidden prime images. Generic geometric integrality of the connected f_0-fibre gives a dense base open with reduced integral fibres. All vertical primes over its complement are among the finitely many divisorial components of that inverse image. Avoiding their proper images when necessary prevents new divisorial multiplicities in (2.2). Thus every prime of each chosen C has multiplicity one. The same facts also follow by choosing general members directly in the basepoint-free pulled system and avoiding its finitely many fixed prime images.

Each required good-section condition is a nonempty Zariski open in H^0(T,M). In the open set of ordered bases, each coordinate projection to a basis vector is dominant, and the map taking a basis to its sum is dominant as well. The inverse images of these finitely many open conditions have a nonempty intersection. Pairs of general sections have no common divisorial pullback, by basepoint-freeness and the finite vertical-component list. This gives all choices in (2.2) simultaneously. No infinitely many weak models need to be inspected for this selection.

**Lemma 2.** The subgroup of Aut(S_0) preserving every B_i and B_* as actual divisors is exactly H.

Certainly H preserves them. Conversely let beta preserve them. The fixed divisor B_0 gives an identification beta^*q^*M with q^*M under which beta^*q^*s_0=q^*s_0. Preservation of each other divisor yields

\[
                    \beta^*q^*s_i=\lambda_i q^*s_i,\qquad
                    \beta^*q^*s_*=\lambda_* q^*s_*                   \tag{2.3}
\]

with constants lambda_i,lambda_* in C^*. The ratios are nowhere-zero regular functions on the normal projective S_0, hence constants. Pullback respects addition. Linear independence of q^*s_0,...,q^*s_N in (2.3) therefore makes all lambda_i equal to lambda_*. The morphism defined by these sections is the closed embedding of T by |M| composed with q. Hence q beta=q. The automorphism group of S_0 over its finite quotient T is H: on function fields the finite faithful action gives the Galois extension C(S_0)/C(S_0)^H, and normality identifies its field automorphisms with the deck group. This proves the lemma.

This construction uses N+2 actual divisors, not a claimed generic-stabilizer theorem for one hypersurface. It works when T is a curve: D_i may be a sum of points, and preserving its full pullback divisor is all that the argument requires.

## 3. The new klt boundary and every marked target

Choose N+2 positive distinct rational numbers c_0,...,c_N,c_* whose sum is eta. Each is less than eta, hence different from the old nonzero coefficients by the choice of eta. Put

\[
                       E_0=\sum_i c_i B_i+c_*B_*,\qquad E=f_0^*E_0.    \tag{3.1}
\]

The pair is klt. Indeed its boundary is the convex combination with positive klt coefficient 1-eta of Delta and the log-canonical boundaries Delta+C_i, Delta+C_* with respective coefficients c_i,c_*. On a common log resolution all discrepancies are the corresponding convex combinations; the positive klt term makes every one strictly greater than -1, and every boundary coefficient is less than one. Also

\[
                  K_X+\Delta+E\sim_{\mathbb Q}
                    f_0^*(L_0+\eta q^*M).                            \tag{3.2}
\]

By (2.1) this is nef and semiample absolutely. Connectedness of f_0 and an ample Veronese of its actual base line identify its complete log canonical Proj with S_0. Thus the original Stein morphism is recovered intrinsically as the absolute log canonical morphism of the modified pair.

Every normal projective birational S-model Y of X admits the compatible map f_{Y,0}:Y -> S_0. On affine S-opens, the elements of its finite Stein algebra are rational functions integral over the base ring, hence are in the normal local rings of Y. The same function-field algebra identifies its connected Stein base. This argument is unaffected by the nonfactoriality of Y.

Let phi:X dashrightarrow Y be a nonextracting weak marking of the original pair. Every Y-prime is an X-prime valuation. Since B_i is Cartier on S_0, its pullback coefficient at that valuation is unchanged. Consequently the strict transform of C_i is exactly f_{Y,0}^*B_i as a divisor; there are no new target primes contributing an extra component. The same holds for the starred divisor. In particular the added boundaries remain reduced within each coefficient block and retain their distinct coefficient labels.

The original neutral weak adjoints are crepant on a common resolution, by the weak-pair definition and both signs of exceptional negativity. Adding the same pulled base divisor on that resolution proves

\[
          p^*(K_X+\Delta+E)=q_Y^*(K_Y+\Delta_Y+E_Y).                   \tag{3.3}
\]

Thus the new target is klt and satisfies the analogue of (3.2), with the very same ample base Q-line. It is an absolute good klt pair. Conversely, for a nonextracting weak marking of the modified pair over S, subtract the same actual Cartier base divisors. Their strict-transform identities follow from the prime-valuation argument just used. The remaining boundary is the strict original Delta, is effective, and its adjoint is Q-Cartier and numerically zero over S. Subtracting an effective boundary from the klt target keeps it klt, and (3.3) minus the common base pullback gives the original crepant weak marking. This proves the exact marked-map equality in Theorem 1. It includes divisorial contractions and non-Q-factorial targets. All modified pairs are in the one absolute crepant birational class expressed by (3.3).

## 4. Full source groups and absolute isomorphisms of targets

An absolute isomorphism h between two modified weak pairs induces an automorphism beta of their log canonical model S_0. The canonical models are identified with S_0 by their compatible f_{Y,0}, and h commutes with those canonical morphisms up to beta. Each c_i is distinct and not an old coefficient. Equality of boundaries therefore preserves the entire divisor of coefficient c_i, including any permutation of its components, and likewise the starred block. By their actual pullback descriptions this forces beta^*B_i=B_i and beta^*B_*=B_*. For example it follows by the injectivity of divisor pullback under a surjective connected morphism; one can test a prime on its dominating valuations, all of positive multiplicity. Lemma 2 gives beta in H. Since H is a subgroup of Aut(S_0/S), h is over the original S. Subtracting its fixed coefficient blocks shows that it preserves the original target boundary as well.

On X the same argument applies to an absolute pseudo-automorphism preserving Delta+E. A common Cartier plurilog-canonical Veronese has identical complete sections under its codimension-one identification: normality determines a rational pluriform section by its inequalities at all prime valuations, and the coefficients are preserved. Pullback of rational pluriforms thus gives an automorphism of the complete log canonical ring. Its Proj gives a regular beta on S_0. At the generic points of the retained primes the equality of the c_i coefficient blocks again gives beta^*B_i=B_i; their pullback identities make this equality of actual divisors on S_0. Lemma 2 now proves that the map is over S, and recovering the original Delta proves inclusion in the right side of (1.1).

Conversely, any original over-S pseudo-automorphism induces an element of H by definition. Each divisor q^*D_i is H-invariant. The prime-valuation identity for their pullbacks then shows preservation of all C_i as actual divisors, and the map preserves Delta+E. Restricting to regular maps gives the two equalities (1.1). This proof is on actual birational maps and canonical section algebras. It never asserts that every nonfactorial source has a full pseudo-action on Cartier N1.

We have not asserted that every original over-S isomorphism between arbitrary weak models induces an element of H. Such an isomorphism may differ from the chosen source pseudo-group, especially after divisorial contractions. Its induced Stein automorphism does lie in the finite group J. This is exactly what is needed for the fibre bound in Theorem 1.

Fix one original unmarked weak pair (Y,Delta_Y) over S. Transport to it all added boundaries arising from the marked weak pairs in that over-S isomorphism class. Two Stein identifications of this fixed target with S_0 differ by an element j of J. Hence every transported added boundary is among the at most |J| divisors f_{Y,0}^*j^*E_0, for one fixed identification. There are no further marking choices in these actual base pullbacks. Thus there are at most |J| modified absolute isomorphism classes over this original class. The forgetful map is well-defined because an absolute modified isomorphism has just been proved to be an original over-S isomorphism; it is surjective by section 3. The same reasoning applies when the collection is restricted to small models or another over-S isomorphism-stable set of markings.

When dim S_0=0, take E=0. Numerical-zero abundance makes the rational adjoint Q-linearly trivial, so the source and all its weak models are absolute good klt pairs. Every actual map between them is automatically over the fixed point image in S, and J=H is trivial. All assertions follow without added divisors. Dimension-zero sources cause no polarization or numerical-space difficulty and can be treated as a singleton model separately. This completes Theorem 1.

## 5. What is, and is not, encoded

The marked weak maps did not change. The added boundary encodes enough of the original base to prevent an absolute pair isomorphism from moving it by an arbitrary automorphism. Distinct coefficient blocks, a full projective coordinate basis and its sum are essential in the argument. A single general divisor whose stabilizer was checked only inside the finite group J would not prove the assertion for the entire Aut(S_0).

The argument preserves the exact full original source groups, even if fibres over S are disconnected. It does not identify absolute nef cones with relative ones, nor does it turn the modified pair into an absolute numerically trivial pair. Its adjoint is positive in base directions. Thus an absolute Morrison–Kawamata theorem for neutral pairs cannot be applied to this modification. The appropriate applications are to absolute good minimal pairs or to their canonical morphism to S_0.

The boundary-support degree in the next criterion cannot simply be discarded. A bounded collection of underlying polarized varieties need not bound the chosen morphism to S_0 or the degrees of these added divisors under arbitrary identifications. Controlling the added support is what retains the original base in the absolute bounded family. Likewise a fixed generic-fibre volume is not the global polarization bound stated next.

## 6. The external input and the exact bounded-polarization criterion

Use the following external input at its exact version: [D. Serebrennikov, *Constructible properties of minimal models*, arXiv:2611.25693v1, Theorem 4.1 and Definition 2.10](https://arxiv.org/html/2611.25693v1). For a collection of crepant-birational projective good klt pairs, its absolute pair-isomorphism classes are finite exactly when it admits very ample polarizations with uniformly bounded top degree and uniformly bounded reduced-boundary degree; its coefficient set is finite. This recent preprint is an explicit theorem input here, not a result proved by our computations. The geometric Theorem 1 is independent of that input.

Let C be either the collection of all original weak markings from the fixed rational source, or its collection of all projective Q-factorial small markings. Use the one boundary E constructed for this source, on every member. Put d=dim X>0 and write B_Y=Delta_Y+E_Y.

**Corollary 3 (with the cited constructibility theorem as input).** The following two assertions are equivalent:

* The original collection C has finitely many unmarked pair-isomorphism classes over the given S.
* There is an integer N, depending on the fixed source and the fixed boundary construction, such that every Y in C has an actual globally very ample integral line A_Y with

\[
                A_Y^d\le N,\qquad (B_Y)_{\mathrm{red}}A_Y^{d-1}\le N.   \tag{6.1}
\]

No such N is supplied by the corollary.

Indeed all modified pairs (Y,B_Y) are projective good klt and are crepant birationally equivalent by (3.3). Their coefficients belong to the one finite set of original and added rational coefficients. The cited input applies to this exact collection. It equates (6.1) with finiteness of its absolute modified pair-isomorphism classes. The surjection and finite-fibre assertion of Theorem 1 equate the latter finiteness with the required original over-S unmarked count. This proves both implications. In the finite direction one can also choose a very ample line on each of the finitely many modified representatives and take the maximum of their two degrees; the finite Stein refinements in section 4 ensure that no extra boundary placements are omitted.

In the small-model case no conclusion about all weak pairs is obtained from the bound alone. If A is also known on every Q-factorial small model, Main R020 Theorem 1 turns this small-model count into W, all weak-model A, both forms of C and all connected-target A. Thus, with the indicated external input, the following are equivalent for a fixed Q-factorial rational neutral source:

\[
\begin{gathered}
\text{finite unmarked weak pairs and A on every weak pair};\\
\text{A on every Q-factorial small model and the bound (6.1) on those models}.
\end{gathered}                                                       \tag{6.2}
\]

The additional connected-target conclusions follow from Main R020/R019. For a non-Q-factorial source one can use its projective small Q-factorialization and the exact original weak-set transfer. The source Cartier A remains the original one; intrinsic Weil movable assertions remain separate.

## 7. Relation to the canonical core and the full task

Main R020 reduces standard-boundary A/C through dimension n to the explicit canonical core: every Q-factorial canonical source with Cartier K actually pulled from its connected Stein base has A and finitely many unmarked Q-factorial small models. For each such fixed source, Theorem 1 applies with Delta=0. Corollary 3 replaces the finite-small-model condition by (6.1) for its augmented small models. The bound may depend on that fixed source; there is no uniform number across all canonical varieties of dimension n. Universal A on the core and the existence of this sourcewise bound are both still unpaid. The added coefficients in this proof need not be standard, because the boundedness theorem concerns good klt pairs; the original standard-boundary reduction uses its own exact covers.

For a real boundary in the original mission, Main R014 provides a rational boundary with the required preserved coefficient relations, target Cartier constraints and an injection of the relevant original unmarked weak classes. Applying a proved bound of the present kind to its rational model class would therefore imply finiteness for the original real class. This observation does not assert a converse from that injection, nor turn arbitrary rational coefficients into standard ones.

The recent paper's generic restriction orbit statements concern classes on the generic fibre. They do not claim finiteness of all classes in the total relative Cartier space with a fixed generic volume. We do not use those statements to infer a rational polyhedral domain or a bound for (6.1). In particular neither the ineffective movable lineality nor nonbig real effective boundary classes are settled by a fixed-volume result. Full original B and general arbitrary-dimensional A/C remain OPEN.

## Internal dependencies and scope

The actual Stein factor, relative numerical-zero descent, and base-divisor strict-transform comparison are used in their proved scopes from [Main R018](relative_boundary_covers_fixed_base_r018.md) and [Main R019](relative_nef_weak_quotient_descent_r019.md), with their [A016](../informed-a/review_relative_boundary_covers_r016.md) and [A017](../informed-a/review_relative_nef_weak_quotient_descent_r017.md) nonauthor reports. The new multi-divisor projective-coordinate argument proves the entire absolute stabilizer assertion; that stronger assertion is not attributed to R018's finite-J selection. The small-model implication in (6.2) is [Main R020](relative_small_models_standard_boundary_core_r020.md), currently undergoing its own exact nonauthor review. The real-to-rational implication uses [Main R014](rational_boundary_all_targets_r014.md) and its [B013 review](../informed-b/review_rational_boundary_targets_r013.md). The small-factorialization representation distinction is [I002](../independent/weil_descent_002.md) with its [review](../informed-a/review_weil_descent_r004_v2.md). The new sourcewise bound and the universal cone conjecture are not formal consequences until their remaining hypotheses are actually proved.

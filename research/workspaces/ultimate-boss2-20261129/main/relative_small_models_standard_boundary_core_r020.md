# Relative small-model reduction and a canonical core for standard-boundary A/C

Main R020, author /root. Complete candidate for a different-author review. This is a reduction theorem with an explicitly unpaid universal core. It does not prove the arbitrary-dimensional Morrison–Kawamata conjecture and does not claim a general movable-cone domain.

Work over the complex numbers. The original base S is normal and projective; X is normal and projective over S. A neutral pair means an effective real klt pair (X,Delta) with K_X+Delta numerically trivial on every curve contracted by the given morphism to S. Keep that morphism even when its fibres are disconnected. The connected Stein base is denoted S_0. Numerical spaces are the original Cartier spaces defined by all contracted curves, and effective cones consist of finite nonnegative real sums of actual effective Cartier classes. A means an ordinary rational polyhedral domain for the full faithful coefficient-preserving regular group on the effective nef cone, with trivial stabilizer and separation from the interior of every other whole closed translate.

A weak marking is the original nonextracting projective birational marking, with strict boundary on the normal target, including divisorial and non-Q-factorial targets. Models are counted up to unmarked isomorphism of pairs over the original S. Connected targets are all normal projective-over-S targets of connected contractions from all weak models, with the target convention of the original mission. For a connected target that is not itself a weak pair, its nef assertion uses the full over-S regular group. This manuscript retains these distinctions.

## 1. Statements and the precise unpaid core

For a Q-factorial neutral pair define S(X,Delta) to be the following conjunction:

1. There are finitely many unmarked projective Q-factorial small modifications of (X,Delta) over S.
2. Every one of those small models satisfies A for its own full coefficient-preserving regular group.

Define W(X,Delta) to mean finitely many unmarked weak pairs and A on every weak pair, as in Main R019. A small modification is not required to be a morphism to X. Its boundary is the strict transform; the neutral and crepant assertions needed to use these models are proved below.

**Theorem 1 (small models suffice for relative A/C).** For a Q-factorial real neutral pair,

\[
                       S(X,\Delta)\quad\Longleftrightarrow\quad W(X,\Delta).
\]

Either condition implies finitely many connected targets from all weak pairs and A on each such target. For a possibly non-Q-factorial neutral pair, it suffices that S(X^q,Delta^q) hold for one projective small Q-factorialization q:X^q -> X. The resulting conclusion is independent of that choice. None of these assertions assumes a pointed movable cone, a pre-existing movable fundamental domain, or abundance for a nonbig movable divisor.

Fix an integer n >= 0 and the original base S. Let K_n(S) be this universal assertion:

> For every normal projective Q-factorial canonical U over S of dimension at most n, whose canonical divisor is Cartier and satisfies K_U ~ f_{U,0}^* L_0 for an actual integral line bundle L_0 on its connected Stein base, U satisfies A and has finitely many unmarked projective Q-factorial small modifications over S.

The symbol ~ here is actual linear equivalence of integral line bundles/divisors, not just numerical equivalence. The connected Stein base may depend on U and may be any finite normal Stein factor over the original S occurring in the construction. A line bundle on that Stein base need not descend to S. When the Stein base is a point, this condition is K_U ~ 0.

**Theorem 2 (standard-boundary relative core).** K_n(S) is equivalent to the following A/C assertion through dimension n:

> Every projective effective klt neutral pair over S whose coefficients belong to {1-1/m : m a positive integer} satisfies A and has finitely many unmarked weak pairs.

Under either assertion, every weak pair and every connected target from every weak pair satisfies the appropriate full-group Cartier A, and there are finitely many such connected targets. Sources and weak targets may be non-Q-factorial, and the original morphism may have disconnected fibres.

The two assertions in the equivalence remain unpaid in unrestricted dimension. The content is that the canonical core needs only A and the Q-factorial small-model count, with K actually pulled back from its own Stein base. In particular the relative standard-boundary A/C consequence does not require the extra movable-shape premises present in the earlier Main R018 consequence. No B assertion is made in Theorem 2.

## 2. Inputs and why they are sufficient

The operative proved-candidate inputs are as follows. They are used only within their exact stated scopes.

* Main R019, [relative nef and weak quotient descent](relative_nef_weak_quotient_descent_r019.md), especially its connected-target theorem in section 5: A on a neutral source gives finitely many connected targets and A on each. Under W, finite regular quotients and finite small-regularized pseudo-quotients again satisfy W and the full connected-target conclusions. Its [A017 nonauthor review](../informed-a/review_relative_nef_weak_quotient_descent_r017.md) approves that conditional A/C scope. No general B is imported.
* Main R018, [relative exact standard-boundary covers](relative_boundary_covers_fixed_base_r018.md): one can add a carefully chosen standard vertical boundary while preserving the exact source regular and pseudo-groups over the original S and the marked weak maps. The modified pair has an actual connected cyclic log-crepant zero-boundary cover with canonical Cartier source and canonical line actually pulled from a finite Stein base. Its [A016 review](../informed-a/review_relative_boundary_covers_r016.md) approves this construction. The unmarked forgetful map is a surjection, not an asserted bijection.
* The intrinsic small-factorialization and weak-set correspondence of I002, [Weil descent](../independent/weil_descent_002.md), with its [exact review](../informed-a/review_weil_descent_r004_v2.md). Its movable representation is not substituted for the Cartier representation in A.

The only new MMP argument below concerns a big movable pullback of an actual target polarization. Its inputs are the big-boundary existence and termination statements of [BCHM, Theorem 1.2 and Corollary 1.4.2](https://arxiv.org/pdf/math/0610203v2), projective small Q-factorialization from Corollary 1.4.3 with no prescribed exceptional divisors, the usual relative basepoint-free theorem for a nef Cartier divisor on a rational klt pair, and [Hacon–Xu, Corollary 1.6](https://arxiv.org/pdf/1107.4149v2) for a numerically trivial rational klt adjoint on a connected base. These are not used to run a terminating MMP for an arbitrary nonbig real divisor.

## 3. Neutral pullbacks, Stein bases and small modifications

Every normal projective birational model Y of X over S admits a morphism to the same S_0 when their function fields agree. On an affine open of S, the finite algebra defining S_0 consists of rational functions in K(X) integral over the base algebra. They are integral over every normal local ring of Y lying over that open, hence belong to those rings. They glue to the required factorization. The algebraic closure of K(S) in K(X), together with normality, identifies its Stein factor with S_0 as well. This does not require that the initial fibres over S be connected.

On a Q-factorial X write the finitely many supported boundary components as Delta_i. The affine condition

\[
              [K_X]+\sum b_i[\Delta_i]=0\quad\hbox{in }N^1(X/S)
\]

is defined over Q. The coefficient vector of Delta lies in the relative interior of a small rational polytope in this affine locus; its vertices can be chosen sufficiently close to it so that every resulting rational boundary B_j is effective and klt. Coefficients initially zero are omitted. Thus Delta is a finite convex real combination of such rational B_j. Klt openness here is on a fixed finite support, using one log resolution. A zero-dimensional rational affine locus already consists of its rational point.

For each B_j the curves over S and over its finite Stein base are the same. Hacon–Xu numerical-zero abundance on the connected contraction gives a semiample multiple of K_X+B_j. The connected morphism defined by that multiple has no positive-dimensional image on an S_0-fibre: the adjoint has degree zero on every such curve. Projective slicing would produce a curve of positive degree if such an image were positive dimensional. Its connected Stein target is therefore finite birational over the normal S_0 and is S_0. Consequently a positive integral multiple of K_X+B_j is an actual pullback of a line bundle on S_0. Taking the convex combination yields

\[
                         K_X+\Delta\sim_{\mathbb R} f_0^*L_{\mathbb R},      \tag{3.1}
\]

for a finite real combination of actual line bundles on S_0. It is not claimed that this line descends through the finite S_0 -> S.

Let X dashrightarrow M be any projective Q-factorial small modification over S. Use the just constructed map M -> S_0. Equality of prime divisorial valuations carries (3.1), including its principal rational-function terms, to K_M+Delta_M. It is R-Cartier, numerically trivial over S, and its pullback to a common resolution agrees with that of K_X+Delta. The latter equality follows either from the same actual base-pullback expression or from both signs of the exceptional negativity lemma. Thus the small modification is crepant and the transformed pair is klt. This pays the neutral-pair hypothesis on every small model occurring in S(X,Delta).

On a non-Q-factorial neutral source, choose the projective small Q-factorialization of the klt pair supplied by BCHM and I002. The pullback of the given R-Cartier adjoint has the same coefficients as the strict adjoint at every prime, because the morphism has no exceptional prime. Thus the two adjoints are equal as R-divisors, so the factorization is crepant, klt and neutral over S. For Theorem 1 it suffices to apply the Q-factorial argument above on that model; no equivariant factorization is needed.

## 4. Every weak marking is a morphism from a small model

Let phi:X dashrightarrow Y be any weak marking from a Q-factorial neutral pair. Choose an actual relatively very ample Cartier line H on Y, replace it by a positive power if needed, and twist it by the pullback of a sufficiently ample line from the original projective S. We may regard H as an effective globally very ample divisor. Let p:V -> X, q:V -> Y be a common projective resolution and put D=p_*q^*H. Choose the member H generally enough to avoid the generic images of the finitely many relevant exceptional primes on V. The resulting D is an actual effective Q-Cartier divisor on X.

For every m divisible enough to make mD Cartier, and on the inverse image of every S-open, the complete section spaces of mD and mH agree inside the rational-function field. In one direction a section with effective divisor on Y pulls to V and pushes effectively to X. Conversely every prime of Y is a retained prime on X by nonextraction. Nonnegativity on X therefore gives nonnegativity at every prime of Y; normality of Y gives the required section. This is equality of the complete graded relative section algebras, not merely a comparison of numerical classes or selected linear subsystems.

The system on X has no fixed prime. For any specified X-prime choose a hyperplane on Y not containing its centre; the pulled and pushed section then avoids that prime. D is big over S because its complete relative section algebra equals that of a relatively ample divisor on a birational target. In relative dimension zero this is the usual relative-bigness convention as well.

Choose a small positive real epsilon with (X,Delta+epsilon D) klt. Its boundary is big over S, and its log canonical divisor is numerically epsilon D over S. Run the big-boundary MMP with scaling provided by BCHM. Numerical negativity for this MMP is precisely negativity for the current strict transform of D. The program terminates in a Q-factorial minimal model M; it cannot end in a Mori fibre space since the adjoint is pseudo-effective, indeed big, over S.

Every step is small. If a D-negative divisorial contraction occurred, its exceptional divisor would be covered by contracted curves. The strict transform of the complete movable system remains movable at that stage: sections are preserved on small preceding models by the common prime inequalities. Choose a member avoiding the exceptional divisor and a general covering curve not lying in its support. Its intersection with that curve is nonnegative, contrary to D-negativity. Inducting over the finitely many steps excludes every divisorial contraction. Thus X dashrightarrow M is a Q-factorial small modification over S, and section 3 makes (M,Delta_M) crepant and neutral.

The given D_M is a nef and big Q-Cartier divisor over S. To apply the usual basepoint-free theorem without a real-boundary shortcut, choose on this fixed Q-factorial M a rational effective klt boundary B_0 with K_M+B_0 numerically zero over S, by the rational-affine argument of section 3. After multiplying D_M to be Cartier, D_M-(K_M+B_0) is nef and big over S. The relative basepoint-free theorem makes a positive multiple of this specific D_M generated over S. The connected morphism of its complete algebra is therefore

\[
                                  M\longrightarrow Y.                 \tag{4.1}
\]

The target is exactly Y: the complete section-algebra equality proved above survives every small step, and relative Proj of the complete algebra of a relatively ample line on normal Y recovers Y. In particular (4.1) recovers the original marking, after the chosen small change. No conclusion about a specified arbitrary nonbig nef line was needed. This also shows that all further connected contractions from Y are connected contractions from M, by composition.

## 5. Proof of Theorem 1 and the full target assertions

Assume S(X,Delta), and choose its finite unmarked Q-factorial small-model representatives M_1,...,M_s with their actual strict boundaries. Section 4 realizes every weak marking as a connected birational morphism from one representative after an isomorphism of pairs over S. Apply the connected-target theorem of Main R019 to each (M_i,Delta_i), which satisfies A by hypothesis. That theorem gives finitely many unmarked connected targets from M_i and A on every such target. In the birational marked case its face-comparison automorphisms preserve the pushed boundary, so the A statement on each weak pair is for the required coefficient-preserving full group.

For clarity, the target theorem uses actual regular source maps: pulling an ample target class into a fixed rational polyhedral covering cone associates its contraction to a face. Equal face occurrences give the same vanishing curves and an actual isomorphism of normal connected targets. Comparing occurrences for different polarizations of one fixed target gives its actual target group. Effectivity of rational target rays is obtained by two numerical-zero adjoints and section descent, not by the unsupported assertion that every numerically effective line descends. Its reverse finite-real nef inclusion uses a rational nef polytope on a fixed model. These are why the theorem yields full target A rather than just a finite list of contractions.

The finite union of these target lists contains every weak pair. It also contains every connected target from any weak pair, since the latter maps compose with (4.1). This proves W and the extra connected-target assertions. Conversely W includes the Q-factorial small models among its weak pairs and supplies A on each, so it immediately implies S.

For a possibly non-Q-factorial X, take one projective small Q-factorialization q:X^q -> X. Its prime divisorial valuations coincide with those of X, and its neutral adjoint is crepant. Composition with q or its rational inverse gives the same weak-marking set: nonextraction is precisely retention of target prime valuations, and strict coefficients and crepancy are unchanged on a common resolution. Thus the unmarked weak-pair sets of X and X^q agree, with the same normal target varieties and coefficients. Apply the Q-factorial result to X^q. In particular X itself belongs to the resulting weak list, so it receives the original Cartier A statement. Applying the connected-target theorem to the list gives every connected target from X and every other weak pair. A second small Q-factorialization gives the same weak set by the same argument. No equivariant Q-factorialization has been asserted.

## 6. Stability of the canonical actual-pullback core

Let U be a member of K_n(S), with K_U ~ f_{U,0}^*L_0 an actual integral equivalence. Choose a rational section of L_0 and a rational function representing this equivalence, so it is an equality of a canonical divisor with a Cartier base pullback plus a principal divisor. Any normal projective small model U' over S maps to the same connected Stein base by section 3. The identical equality holds on U' by the equality of prime valuations. It follows that K_{U'} is Cartier and actually pulled back from that same L_0. On a common resolution the two canonical pullbacks agree. Thus every Q-factorial small model is crepant and canonical, and belongs to the same core class.

Consequently the universal A part of K_n(S) applies to every Q-factorial small modification of U, not just to one originally selected source. The other part supplies their finite unmarked count. Theorem 1 gives W(U) and all connected-target conclusions.

The same conclusion holds for a canonical U that is not Q-factorial but has the actual Cartier base-pullback canonical line: choose a projective small Q-factorialization, whose canonical line is the pulled-back actual line and whose discrepancies are unchanged. Its dimension is the same and its Stein base is unchanged. Apply K_n(S) and Theorem 1. This is the reason for using the actual-pullback core, rather than silently assuming that the index-one property is stable under every small marking from the weaker hypothesis K Cartier and numerically trivial.

## 7. Exact covers and the proof of Theorem 2

Assume K_n(S). Let (X,Delta) be any standard-boundary neutral pair of dimension at most n over the original S. Its finitely many standard coefficients are rational; K_X+Delta is Q-Cartier. First consider positive-dimensional connected Stein base S_0.

We use the exact construction of Main R018, with all its base and group bookkeeping. Let J=Aut(S_0/S), a finite group, and let H be the image of the full actual coefficient-preserving source pseudo-group in J. On T=S_0/H choose a suitable very ample divisor, avoiding all the finitely many forbidden old vertical centres and their J-translates, and with stabilizer exactly H after pullback. It produces a reduced Cartier pullback C on X. For an appropriately divisible integer r >= 2 set

\[
                    \Delta^+=\Delta+(1-1/r)C.                          \tag{7.1}
\]

The old and new supports are separate, the pair stays klt, and all coefficients are standard. The choice makes the full source Aut and PsAut over the original S exactly the original groups. Every weak model maps to S_0. Strict transform of C is its actual base pullback, so the marked weak maps for Delta and Delta^+ are precisely the same; both signs of negativity give the adjoint compatibility. Forgetting the extra divisor is a surjection from modified unmarked weak pairs to original unmarked weak pairs. It need not be injective, because an isomorphism of the original pairs need not preserve the extra divisor.

Here is the actual line data used in this cover, to fix the scope of the reduction. Numerical-zero abundance gives r_0(K_X+Delta) ~ f_0^*L_0 on the connected Stein base. Orbit norm followed by an inertia-killing power descends a suitable power of L_0 to T. Choose the extra divisor in a sufficiently positive class of the form L_T+rM_T. In Main R018 notation there is an actual integral line R_0 on S_0 and a rational function phi with

\[
             r(K_X+\Delta^+-f_0^*R_0)=\operatorname{div}(\phi).          \tag{7.2}
\]

The normalization of t^r=phi gives a connected finite cyclic map pi:Z -> X of degree exactly r. The added prime has valuation minus one modulo r in (7.2), which forces connectedness and exact degree. At an old coefficient 1-1/m the inertia is exactly m; at the new divisor it is r. The finite ramification formula therefore cancels the entire pulled boundary. In particular

\[
             K_Z\sim \pi^*f_0^*R_0,
       \qquad K_Z=\pi^*(K_X+\Delta^+)\quad\hbox{as log-crepant divisors}. \tag{7.3}
\]

The first relation is an actual integral line equivalence; the principal term is the function t in the construction. Z is klt by finite log crepancy and its canonical divisor is Cartier, so its discrepancies are integral and Z is canonical. Its connected Stein base T' over S is finite over S_0, and (7.3) is the pullback of the actual integral line R_0|_{T'}. Thus Z, or a small Q-factorialization of it, belongs to the exact core in section 6. It is not necessary for T' to equal S_0 or for this line to descend to the original S.

Section 6 proves W(Z) and A on every connected target of every weak model of Z. The cyclic deck action is regular over S, and its quotient pair with the ramification boundary is exactly (X,Delta^+). Apply Main R019's finite regular quotient theorem, using W(Z), to obtain W(X,Delta^+) and all its connected-target conclusions. This step uses no movable-cone shape. In particular it does not impose the pointed-movable or one-dimensional-affine hypotheses used in the earlier R018 consequence through Main R017.

Now forget the added boundary. Every original weak marking comes from a modified one, and finiteness of modified unmarked pairs implies finiteness of original unmarked pairs by the stated surjection. On any fixed original weak model Y, choose its corresponding modified boundary. The modified regular group is a subgroup of the original coefficient-preserving regular group, acting on exactly the same Cartier space and effective nef cone. A for that subgroup gives a finite rational polyhedral cover of the common cone. The pointed nef cone and its ample interior identify this cone with its rational hull by Looijenga's Proposition–Definition 4.1; the same covering cone works for the larger group. Application 4.14, with a rational dual-interior functional having trivial stabilizer in the faithful lattice group, produces an ordinary domain for the larger full group, including whole-translate/interior separation. This is the pointed-nef argument used in Main R019; it is not a finite-index shortcut for a movable cone with lineality. If the numerical space is zero, its faithful group is trivial and {0} is the ordinary domain. Thus every original weak pair receives A. Its connected-target conclusion follows again from Main R019, or from the identical underlying target maps and the preceding finite lists.

When S_0 is a point, apply the absolute exact index cover of Main R018 instead of adding a vertical divisor. Minimal index gives its connectedness, standard coefficients give exact inertias, and the cover is canonical with K actually linearly trivial. If the original S is larger than the image, the factorization is still through that point; the same proof over the original S applies. The case of dimension zero is included, with trivial numerical spaces. This completes the forward implication of Theorem 2 for all permitted sources and original morphisms.

Conversely assume its standard-boundary A/C assertion. Any U in K_n(S) is a standard-boundary pair with boundary zero. Apply the assertion to U. It gives A and a finite unmarked list of all weak models, which includes the Q-factorial small models. This is exactly K_n(S). The extra A assertions on all weak pairs and connected-target finiteness in the statement also follow by applying the standard-boundary assertion to each weak pair and Main R019 to those pairs; alternatively they have already been obtained in the forward proof.

## 8. Consequences, distinctions and remaining obligations

For an individual source for which the small-model premise in Theorem 1 is paid, W is now available without assumptions on the movable cone. Hence all finite towers of regular quotients or finite small-regularized pseudo-quotients have the A/C conclusions of Main R019, even if a later finite action does not lift through earlier covers. Its finite actual conjugacy theorem and its bound on the total set of one-step quotient targets for bounded group order also apply. There is no uniform assertion in arbitrary tower length. These are applications of a conditional theorem whose premise is explicitly identified here.

The new core equivalence is for A and both forms of C. Finitely many unmarked small models plus A on each does not in this proof supply a marked nef model for every nonbig real effective movable class. Section 4 used bigness of a target polarization, not a general boundary-class MMP. Nor does a rational orbit cover alone give the required ordinary separation on a relative movable cone with ineffective lineality. Both issues remain outside Theorems 1 and 2. Intrinsic Weil space remains necessary for formulating a full pseudo-action on some non-Q-factorial sources; the original Cartier A assertions above do not change that representation issue.

The zero-boundary cover is specific to standard coefficients. At a divisor of ramification index e, a finite zero-boundary log-crepant cover of a coefficient a must satisfy e a=e-1, hence a=1-1/e. No finite tower changes this necessary equality for its total ramification index. Main R014's rationalization preserves the relevant weak-model and group data, but does not replace an arbitrary rational coefficient by a standard one. Thus the reduction does not silently dispose of the general real-boundary mission.

Finally, no relative irregularity-zero reduction has been proved here. The absolute irregularity reduction and absolute standard-boundary core in Main R015/R018 have separate proofs; their product arguments are not inserted into a varying family over S. The exact unpaid relative core remains K_n(S), while the full unrestricted A/B/C includes the additional boundary, movable and representation obligations just stated. All remain recorded as OPEN until independently supplied proofs pay them.

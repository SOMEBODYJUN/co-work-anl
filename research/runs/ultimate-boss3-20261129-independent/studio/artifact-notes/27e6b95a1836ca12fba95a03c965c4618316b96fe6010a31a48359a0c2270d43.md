# Arithmetic quotient chambers and the precise geography input

Boss3 Main (/root), 30 November 2026. **Author candidate, not independently reviewed.** This is an arithmetic-field implementation of the centralizer argument already used in Main finite-quotient V2 and A32, together with a check of the geography input needed when the cover does not extend over the base. No priority claim is made for finite-quotient cone results. The complete arbitrary-dimensional absolute and relative Morrison–Kawamata A+B+C mission remains OPEN.

The new proposed relative application has a projective Q-factorial complex total space X, a projective contraction f:X→S to a normal quasi-projective base, an effective real klt boundary Delta with K_X+Delta numerically trivial over S, and an **actual K-defined** presentation F=U/G of its generic fibre over K=C(S), where U is a projective torsor under an abelian variety B/K and G is a finite group of affine K-automorphisms. The cover may degenerate arbitrarily away from the generic point. A presentation only after algebraic closure is a different hypothesis.

The present assertions are: (i) the full faithful arithmetic generic pair group, and every finite-index subgroup of it, has an ordinary rational polyhedral domain on the actual effective cone; (ii) generic pseudo-automorphisms are regular; (iii) the required good-model and finite-geography inputs hold for these quotient fibres, with the cone conventions and boundary strata specified below. Assertions about the final relative ordinary domain and finiteness of all weak targets are reserved for a later assembly with the three separately frozen generic-degeneration manuscripts.

## 1. Generic Cartier classes, actual effectivity and small maps

Work first over the characteristic-zero field K. The quotient F of the smooth torsor is projective, geometrically integral, normal and Q-factorial. Q-factoriality follows by pulling a prime Weil divisor up to the smooth cover, making its finite orbit sum Cartier locally, and descending a norm after another multiple. Characteristic zero gives exact invariants. These statements do not require the finite quotient morphism q:U→F to be flat.

Choose an actual ample line H on F and put lambda=phi_(q^*H). Let J be the image of G in End_K(B), let dagger be the associated Rosati involution, and let

    C=Cent_(End_K^0 B)(J),   O=C cap End_K(B).

The rational numerical pullback identifies R_Q=N^1(F/K)_Q with C^(dagger=1). Here all classes are defined over K. Surjectivity upstairs can be obtained by a scalar finite K-map U→B and the Poincare line of a rational symmetric K-homomorphism; after division by its factor 2m^2 this realizes any such homomorphism. Downstairs, finite Weil pushforward of a representative and a Q-Cartier multiple give the G-invariant class. The invariant polarization makes each h∈J unitary. Invariance of a symmetric class is therefore equivalent to commuting with J. These are rational realizations; there is no assertion that every invariant integral line descends.

The algebra C is semisimple and dagger-stable, with positive involution. Its real positive-involution classification identifies the ample cone with the product of positive definite real symmetric, complex Hermitian and quaternionic Hermitian cones, and its nef closure with the corresponding semipositive cones. See [Prendergast-Smith, §§3–4](https://www.ms.u-tokyo.ac.jp/journal/pdf/jms190202.pdf). The arithmetic space must not be replaced by the entire geometric Néron–Severi space.

Every effective Cartier line on U is nef and semiample. For nefness translate an effective divisor off a point of a fixed curve, then use numerical translation invariance. For semiampleness let N be the connected kernel of its polarization. Restriction to N-cosets is independent of the coset and numerically trivial. On a coset not contained in the divisor, its nonzero section has no zero, since a nonempty effective divisor has positive degree against an ample complete-intersection curve. Consequently the divisor is a union of N-cosets and descends, with its canonical linearization, to an ample divisor on the quotient torsor. This argument can be made after an algebraic closure; global generation of a power descends by flat base change for sections.

An effective line L on F therefore has semiample pullback q^*L. Choose a basepoint-free power. For each finite G-orbit, a section can be chosen nonzero at every orbit point because the field is infinite. Multiplication of its G-translates gives an invariant section of a fixed further power, nonzero on that orbit. The projection formula and (q_*O_U)^G=O_F descend that section. The argument after an algebraic closure gives generation there and hence over K. Thus every effective line on F is semiample, even with divisorial ramification.

Every rational nef numerical class on F also has an actual effective rational representative. One direct construction is the positive rational squared-basis construction of A32 §6: for a rational selfadjoint semipositive a, its nonzero algebra Q[a] is a product of totally real fields; choose a rational basis near its real coordinate axes whose squares are a basis, and express a as their positive rational combination. Pull back a high globally generated ample Poincare line along denominator multiples of those endomorphisms and a scalar finite map of the torsor. Choose a section nonzero on the image of each map. Each resulting divisor is actually effective. Finite Weil pushforward and Q-factoriality then give the prescribed downstairs numerical class. This construction, with its arithmetic and Picard details, is written in [the positive-pencil manuscript, §§2–6](session-20261130-quotient-positive-pencil-and-effective-fibres.md).

It follows that

    Eff(F/K)=Nef(F/K)_+=Mov(F/K),
    closed Mov(F/K)=Nef(F/K).

The plus sign means the cone of finite nonnegative real sums of rational nef classes. It is not the entire closed semipositive cone: an irrational rank-one extreme ray need not be present. Every effective real divisor is a finite positive sum of Q-Cartier prime divisors, and hence is an R-semiample divisor in the sense of a finite positive sum of semiample rational divisors.

A big rational divisor on F is ample. Its pullback to U is big; after taking a multiple it is an ample divisor plus an effective divisor, whose numerical class is nef. Finite pullback detects ampleness. Now let alpha:F⇢Y be any nonextracting birational marking to a normal projective K-variety. Choose a sufficiently general very ample Cartier divisor H_Y, avoiding the finitely many centres on Y of unmatched prime divisors on F, and let L be its strict transform. Q-factoriality makes L Q-Cartier. In every sufficiently divisible degree, sections of L and of H_Y are the same rational functions: inequalities agree at matched primes, and at an unmatched prime the section is regular at its centre on normal Y and H_Y has no component through that centre. The opposite inclusion uses that alpha extracts no prime. Thus L is big and ample, and the same section algebra recovers F and Y by Proj. The marking is an isomorphism. In particular

    PsAut_K(F,Delta_F)=Aut_K(F,Delta_F).

The same conclusion follows from the section-algebra proof in A32 §8 without any specialization argument. Applied to the generic restriction of an actual small self-map of X, it proves that the latter restriction is regular. No claim is made here that every generic automorphism extends to X.

## 2. The actual congruence maps over K

Choose a finite Galois extension K'/K with a point of U and use that point as an origin. The actions of G and Gal(K'/K) commute and together form a finite group F_0 of affine semilinear transformations. Write their parts as r_f and c_f, so c_(fg)=c_f+r_fc_g. With M=|F_0| and a=sum_f c_f, reindexing gives

    r_f a=a−M c_f.

For u=1+Mv∈O^× define on the split torsor

    Phi_u(z)=u z−v a.

The displayed identity proves that Phi_u commutes with every member of F_0. It therefore descends over K, centralizes G, and gives an actual automorphism of F. If u=1+Mv and w=1+Mw', direct composition has correction

    v+w'+M v w'=(uw−1)/M,

so Phi_u Phi_w=Phi_(uw); the inverse is Phi_(u^−1). This works without commutativity of O. Its numerical pullback is d↦u^dagger d u. The subgroup O^×(M) is finite index in O^×, because O/MO is finite. This is an actual subgroup of maps, not just numerical endomorphisms. The same formula for nonunits which are isogenies was used in the positive-pencil manuscript.

## 3. Preserving the given real boundary

Let Delta_F≥0 be any real klt boundary with K_F+Delta_F numerically trivial. Let R_q be the actual ramification divisor on U. Since K_U is trivial,

    q^*Delta_F is numerically equivalent to R_q.

The codimension-one fixed loci of nonidentity elements g∈G are translates of D_g=ker(1−h_g)^0. Whenever such a fixed locus is divisorial, E_g=(1−h_g)B is an elliptic K-subvariety. All divisorial ramification components arise in this way. Let

    B_0=ker(phi_(R_q))^0,   B_1=B_0^perp

for the chosen invariant polarization. A positive sum of the semipositive forms of the ramification components has kernel equal to their common kernel. Thus B_0 is the connected intersection of those D_g. Unitarity gives D_g^perp=E_g, so B_1=sum_g E_g and B_0×B_1→B is an isogeny.

Each prime component of q^*Delta_F is invariant as an actual divisor under translation by B_0. Indeed its effective numerical class is nef on U. Restrict the numerical equality to each B_0-coset. A positive real sum of nonnegative restrictions is zero, hence every summand restricts numerically to zero. On a coset not contained in the prime, the restricted effective divisor must be empty. The prime is therefore a union of complete B_0-cosets. In particular this argument fixes individual primes and their actual real coefficients; it is not just numerical preservation.

Every unit of O preserves each E_g, with its inverse. Restriction is a homomorphism from O^× to a finite product of the finite origin-preserving automorphism groups of elliptic curves. Its kernel O_0^× is finite index and fixes B_1 pointwise. Such a unit preserves B_0 as well. If u=1+Mv lies in this kernel, then v(B)⊂B_0 and v|_(B_1)=0. To justify division by M, compose v with B→B/B_0: its M-multiple is zero, and a homomorphism from the connected B into the finite M-torsion is zero. The same argument on connected B_1 gives the second assertion. There is no integral product-order decomposition being assumed.

Consequently Phi_u(z)−z=v(Mz−a) belongs to B_0 after the splitting extension. The actual divisor q^*Delta_F is fixed, so finite Weil pullback detects Phi_u^*Delta_F=Delta_F. We have constructed an actual coefficient-preserving subgroup associated with

    O_0^× cap O^×(M),

which is finite index in O^×. If R_q=0 then q^*Delta_F=0 by effectivity and numerical triviality, and this additional kernel is unnecessary. If B_0=0, the same argument simply says the permissible centralizer subgroup is finite. It does not assert finiteness of the full abstract automorphism group of F.

This is the arithmetic version of the [arbitrary-boundary manuscript](session-20261130-arbitrary-boundary-abelian-quotient-criterion.md). No vertical-divisor argument or regular extension across S is used in this section.

## 4. An ordinary domain for the full arithmetic pair group

Let E be any finite-index subgroup of Aut_K(F,Delta_F), and Gamma its faithful action on R_Q. Intersect the actual subgroup from §3 with E. Its preimage in O^× still has finite index. Define H_alg as the Q-algebraic image of the **whole algebraic group C^×** acting by inverse congruence. Do not define it as the Zariski closure of O^×. The arithmetic-image theorem makes the numerical image of our finite-index order subgroup arithmetic in H_alg. Its intersection with H_alg(R)^0 has finite index. The identity component is the connected automorphism group of the product positive Hermitian cone; disconnected real components are handled by that intersection.

Ash reduction gives a rational polyhedral cone in Nef(F/K)_+ whose translates cover the open ample cone. The relevant arithmetic-image and reduction statements are [Milne, Introduction to Shimura Varieties, Proposition 3.2](https://www.jmilne.org/math/xnotes/svi.pdf) and [Prendergast-Smith, Theorem 2.4](https://www.ms.u-tokyo.ac.jp/journal/pdf/jms190202.pdf). The containing group Gamma preserves a full numerical lattice and the pointed ample cone. Looijenga's Proposition–Definition 4.1 therefore applies to Gamma itself and gives polyhedral type on the finite rational hull. No finite-index assertion about the centralizer subgroup inside the entire downstairs group is needed.

For completeness the passage to an ordinary domain has a separate finite-stabilizer check. The discrete lattice group acts properly on the interior of the dual cone: on a compact ball of such covectors, upper and lower comparisons on the pointed nef cone bound the matrix of any element which translates that ball to meet itself, using a basis of cone vectors. Only finitely many integral matrices then occur. Choose a rational covector xi in a sufficiently small ball avoiding the proper fixed spaces of these finitely many nonidentity elements. It has trivial Gamma-stabilizer. Looijenga's Application 4.14 gives the rational polyhedral domain defined by minimizing xi along orbits.

If a nonidentity translate of its closed cone meets its interior, the defining nonzero linear inequality is strictly positive at that interior point; applying the reverse inequality to its preimage contradicts it. Thus the whole translated closed cone misses the interior, and the setwise stabilizer is trivial in the faithful group. This is the ordinary domain required here, including the actual finite-sum boundary, not merely a weak chamber on the open cone. See [Looijenga, Proposition–Definition 4.1 and Application 4.14](https://webspace.science.uu.nl/~looij101/conepaper.pdf).

The generic extension candidate proposes that the subgroup E arising from actual coefficient-preserving pseudo-automorphisms of X has finite index. Conditional on that separate exact lemma, this section provides the generic ordinary chamber for the **entire** relative group's arithmetic generic image. The regularity in §1 identifies this image with precisely the extendable subgroup, without losing generic small maps.

## 5. Good models on the very general quotient fibre

The presentation U/G spreads over a nonempty open of S: spread the abelian variety, the torsor, a projective polarization and its finite action; shrink to make the former an abelian scheme and the torsor smooth, and identify the finite quotient with X on that open using the generic isomorphism and finite presentation. Thus every fibre on that open is a finite quotient of a projective abelian torsor. This statement is used only to establish an existence input; it supplies no regular automorphisms over the omitted fibres.

On such a complex fibre F_s, **every effective real divisor is R-semiample**, as proved in §1. More strongly, every klt pair (F_s,Theta) with kappa(K_(F_s)+Theta)≥0 already has a good minimal model on F_s itself. In the usual floor definition, a nonzero section of floor(m(K+Theta)) gives

    K+Theta ~_R (floor(m(K+Theta))+div(h)+{m(K+Theta)})/m >=0.

The effective divisor on the right is a finite real sum of Q-Cartier prime divisors, each semiample; hence the adjoint is R-semiample. If one uses invariant R-Iitaka dimension, the existence of an effective R-linearly equivalent divisor is part of that convention and gives the same conclusion. No conjectural abundance in the ambient dimension is assumed. In particular this pays the stronger effective-klt-pair hypothesis on the very general fibre, as well as the weaker perturbation hypothesis used in some formulations.

The generic-boundary extension manuscript proves, by rationalizing inside the finite coefficient support and applying the numerical-dimension-zero theorem to rational vertices, that K_X+Delta~_(R,S)0. The same rationalization can be used here even before that extension assertion: choose finitely many effective klt rational vertices Theta_j with K_X+Theta_j~_(Q,S)0 and Delta in their convex hull. A sufficiently small rational polytope formed from these vertices and finitely many effective Q-Cartier divisors has only klt boundaries and every relative adjoint is R-linearly effective. This ensures the effectivity hypothesis at **every** point of the parameter polytope used below, not just at its centre.

The relative good-model existence theorem [Li–Zhao v8, Theorem 2.4, including its real-boundary explanation](https://arxiv.org/pdf/2206.13701v8), based on [Hacon–Xu, Existence of log canonical closures, Theorem 2.12](https://arxiv.org/pdf/1105.1169), now gives a good model over S for each of these effective perturbations. Arbitrary singular special fibres are permitted in this existence statement.

## 6. The exact finite-geography assertion to use

Let P be a rational polyhedral cone of **actual finite-sum effective numerical classes** on X/S. Choose finite effective Q-Cartier generators for it; such representatives for rational rays are obtained by solving a finite rational linear system on the prime support of any real representative. We need the following version of geography:

* P has a finite rational stratification with good Q-factorial birational models for the rational adjoint perturbations on each stratum;
* the closure of a stratum is rational polyhedral, and its transforms are nef on the chosen model whenever that model is chosen small for a movable stratum;
* P intersect closed Mov equals P intersect Mov, and this intersection is rational polyhedral;
* only finitely many marked ample chambers can meet P.

These are the consequences of the relative geography proof of [Höring–Pacienza–Xie, §3 and Proposition 4.2](https://math.univ-cotedazur.fr/u/hoering/articles/a50-rel-cone-conjecture.pdf), with its very-general-fibre existence input supplied by §5, or of the corresponding proof in Li–Zhao with that input substituted. The source proof is an induction on the dimension of a rational coefficient polytope, using relative good models and the semiample contraction of a rational interior adjoint. Its operations are relative to normal bases. In this use no step pushes an arbitrary Weil base divisor forward or pulls one back: actual effective Q-Cartier divisors on X and relatively ample Cartier divisors on the intermediate normal bases suffice. Thus the Q-factoriality of S used elsewhere in these papers for global cone nondegeneracy or Cartier-effectivity conventions is not needed for this local geography argument. This normal-base implementation, and the distinctions in the next paragraph, are explicit review obligations of this candidate.

One must retain strata and their **closures** correctly. A model good for a relatively open stratum need only be a weak model on a boundary face. A divisorial contraction must not be asserted to be a strictly discrepancy-improving minimal model at the zero class. This is why the displayed version above does not use such an assertion about all points of a closed cone. For a movable stratum its Q-factorial good model can be taken small by [Li–Zhao, Lemma 2.3](https://arxiv.org/pdf/2206.13701v8). Its nef inequalities and the common-resolution weak-model inequalities extend to the closure. Every boundary effective divisor has a good model by §5; consequently the weak model at that boundary is good as well. Its transform is semiample and its original class is movable. Rational points of each resulting polyhedral piece generate it. This proves the second and third bullets without taking a closure of the effective cone. For an arbitrary class in closed Mov intersect Eff, apply the same argument to the finite rational effective cone generated by its prime support. It follows that

    closed Mov(X/S) cap Eff(X/S)=Mov(X/S).

For clarity on the last bullet, if a marked ample chamber meets P, choose a rational class D in the intersection and an effective rational representative. The corresponding marked target is the Proj of the section algebra of K_X+Theta_0+epsilon D for a rational numerical-zero working boundary Theta_0 and sufficiently small rational epsilon. A fixed good model from the finite stratification has a morphism to that target. When the marked chamber is that of a small modification, this morphism is small and birational. A projective small birational morphism onto a Q-factorial target is an isomorphism: push down a relatively ample divisor, take its Cartier multiple, and pull back; the exceptional difference has no prime support and hence is zero, which excludes contracted curves. One fixed good model therefore supplies at most one marked ample chamber. This proves finiteness directly, without a terminal assumption or a general base nondegeneracy assertion.

The independent failure of a claimed whole-group invariant positive definite form in the separate positive-cone audit is irrelevant to this geography proof. No such form occurs here. The only positive form needed in the later quotient-domain construction is the Rosati module form, subsequently averaged over a **finite** numerical kernel quotient.

## 7. Remaining assembly and review boundaries

This manuscript does not identify a closed irrational generic ray with an effective class, does not extend the finite cover over all of S, and does not replace actual real boundary preservation by support preservation. The source X remains projective and Q-factorial. The actual K-presentation remains a hypothesis.

The three frozen companion candidates are the [generic boundary extension](session-20261130-generic-boundary-automorphism-extension.md), [connected Picard kernel](session-20261130-quotient-connected-automorphisms-and-translation-lattice.md), and [positive pencil with actual effective affine fibres](session-20261130-quotient-positive-pencil-and-effective-fibres.md). Their conjunction with the present generic chamber and geography is designed to supply the inputs of Boss1's operator-domain argument. It must still be checked against the full faithful group on L and on V, the finite stabilizer cuts, the nef transfer, and the section-algebra proof for actual normal weak-model and contraction targets. Those are substantive remaining tasks, not conclusions of a structural registry check.

**Provenance and exact predecessor pins.** Main finite-quotient V2 has SHA256 `3993fde84757974d042f5e8eef3f4835265862b9a8fcb3cddf178ffadb979ec9`; A32 has SHA256 `644b174062b822be3e536c207542a9583a18f296bb3873559df74e5ef6f43549`. The Boss1 canonical abelian-generic theorem has SHA256 `57fe201fc9e2c0ba4faf5364bf9759d7fc7620e19d52b54394dc395002efee03`. Its geography, Picard/operator and target mechanisms are antecedents. This source proposes the finite-quotient arithmetic and actual-boundary implementation and records its own unresolved review checks.

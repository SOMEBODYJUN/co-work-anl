# Dense interior coverage and the actual real effective boundary

Author: /root. Round: Main R010. Status: scoped proof candidate, requiring a full nonauthor mathematical audit. This Main contribution counts as zero worker rounds. The original arbitrary-dimensional, absolute and relative Morrison–Kawamata A/B/C remain OPEN.

## 1. The precise implication

Let X be a normal projective complex variety, V=N^1(X)_R with its Cartier rational structure, and E its finite-sum effective cone. Let K be a full-dimensional closed convex cone in the pseudoeffective Cartier cone, and let C=int(K). Assume a group of actual automorphisms, or a group of actual pseudo-automorphisms with a well-defined strict-transform action on this Cartier space, preserves K and E. Write Gamma for its faithful linear image. Suppose Gamma preserves a full lattice in V_Q.

Suppose there is a rational polyhedral cone Pi contained in E intersection K for which Gamma Pi contains a dense subset of C. Then

    E intersection K = K_+ = Gamma Pi,
    K_+ := cone(K intersection V_Q).

Moreover the action of this same faithful Gamma on E intersection K has an ordinary rational polyhedral fundamental domain: all translates cover, its stabilizer is trivial, and a nonidentity closed translate misses its ordinary interior.

The dense-coverage hypothesis is a mathematical global hypothesis. A finite computation, local coverage near finitely many rays, or minimality against a finite list of group elements does not establish it. A finite family of rational polyhedral cones inside E intersection K can replace Pi, by taking their conical convex hull.

Applications include K=Nef(X) for the actual coefficient-preserving automorphism group of any fixed pair, and K=closed Mov(X) for the actual coefficient-preserving pseudo-automorphism group when X is Q-factorial. No Calabi–Yau or abundance hypothesis is needed for this implication. Those hypotheses enter any prospective proof of its currently unpaid dense global cover. The non-Q-factorial Cartier-action issue is not repaired by silently changing V or enlarging the group.

## 2. The three convex-geometric inputs

Use Looijenga, *Discrete automorphism groups of convex cones of finite type*, [arXiv:0908.0165](https://arxiv.org/pdf/0908.0165), Theorem 3.8, Proposition-Definition 4.1, and Application 4.14 with its preceding core argument. For an open nondegenerate cone and a lattice-preserving group:

1. Two rational polyhedral cones in K_+ have only finitely many distinct intersections of one with translates of the other.
2. A polyhedral cone in K_+ whose translates contain C already has translates equal to K_+.
3. Under this polyhedral-type hypothesis, for rational xi in the open dual cone, a point x of K belongs to K_+ exactly when xi assumes a minimum on Gamma x. If xi has trivial stabilizer, its minimizing chamber is an ordinary rational polyhedral fundamental domain.

The minimum statement is used only after establishing polyhedral type. It follows by taking the dual core conv(Gamma xi)+C^*, whose normal cones cover K_+. Its minimum on x is the infimum of xi on Gamma x. This explains the orbit pairing in the final sentence of Application 4.14, without interpreting its compressed notation as a new group action.

## 3. Dense coverage is already full interior coverage

All generators of Pi lie in K and are rational, so Pi is contained in K_+. Fix x in C. Since C is open, choose a full-dimensional rational polyhedral cone Q contained in C union {0} such that x lies in int(Q). One explicit construction chooses a small simplex of rational points in C around x in an affine section transverse to the ray, then takes its positive hull.

The Siegel property says that the collection

    {gamma Pi intersection Q : gamma in Gamma}

has finitely many distinct members. Each is closed in V, so their union is closed in Q. Its intersection with int(Q) contains a dense subset of int(Q): the given dense subset of C intersects every nonempty open subset there. It follows that int(Q), and in particular x, is in Gamma Pi. As x was arbitrary, Gamma Pi contains C. The second convex input now gives

    Gamma Pi = K_+.

Since Gamma preserves the actual effective cone and Pi lies in it, this already gives K_+ contained in E intersection K. This inclusion does not require nonvanishing of every rational boundary class as a separate assumption: it is a consequence of the stipulated effective covering cone. The converse will use actual effectivity and an absolute degree.

## 4. A strictly positive rational height on the pseudoeffective cone

Fix an ample integral Cartier divisor H on X, of dimension n at least one. Define

    h(D) = H^(n-1) . D.

The value on an integral effective Weil divisor is its positive integer projective degree after replacing H by a very ample multiple; integrality is sufficient, so we make that replacement once. We also view h as a rational linear functional on V.

Two facts justify strict positivity even for singular X. The numerical Cartier-to-Weil cycle map

    N^1(X)_R -> N_(n-1)(X)_R,  D -> D cap [X],

is injective. Ample degree restricted to the pseudoeffective cycle cone agrees with a norm on the ambient cycle space. See Fulger–Lehmann, *Positive cones of dual cycle classes*, [arXiv:1408.5154](https://arxiv.org/pdf/1408.5154), Example 2.7 and Theorem 1.4(3). The cycle image of the closure of the effective Cartier cone lies in the pseudoeffective cycle cone by continuity. Consequently h(D)>0 for every nonzero pseudoeffective Cartier class D.

In particular K is pointed. On its intersection with a unit sphere the continuous function h has a positive minimum, so h lies in the open dual C^circ. This is stronger than positivity on individual effective divisors; the uniform positivity on the closed cone is needed for the core argument.

For a curve, V has rank one and the same statement is the ordinary positive degree. The zero-dimensional or zero-rank case is separated at the end.

## 5. Actual real effectivity forces a full-group height minimum

Let x in E. Choose an actual representative

    D = a_1 D_1 + ... + a_s D_s,   a_i>0,

where each D_i is an integral effective Cartier divisor. This finite representation is precisely the finite-sum convention. Under an actual automorphism its transform is again integral effective Cartier. Under a pseudo-automorphism it is integral effective Weil; in the stated Cartier-action setting its total numerical class is the stipulated strict transform. On a Q-factorial source each transformed D_i is also Q-Cartier, as needed to compute its class separately.

For every gamma choose an actual map representing it. Strict transform does not change the positive real coefficients. Therefore

    h(gamma x) = sum_i a_i n_i(gamma),
    n_i(gamma) = deg_H(gamma_* D_i) in Z_(>=0).

All signs of the action are harmless here since a group contains the inverse of every map. For any real T, the part of this value set at most T is finite: necessarily 0<=n_i<=T/a_i for every i. In particular it has at most product_i(1+floor(T/a_i)) possible coefficient tuples. Taking T=h(x) leaves a nonempty finite set, so h achieves its minimum over the entire Gamma orbit.

There is no claim that finitely many prescribed generators find the minimum, that a bounded word search certifies it, or that an arbitrary local minimum is global. The assertion is existence over all actual group elements. Irrational coefficients cause no problem because they are fixed and there are only finitely many of them; one must not instead use a false discreteness statement for arbitrary signed real combinations of integers.

The argument generalizes the finite-real-coefficient height observation in the independent line's R007 explicit threefold calculation. Here a single ample cycle degree supplies it on every absolute projective source with the indicated actual action.

If the specified actual effective R-Cartier divisor is initially expressed in effective Weil primes rather than effective Cartier summands, one may either apply the same degree calculation directly to those primes for an automorphism, or first rationalize on its finite support. The local Cartier equations define a rational linear subspace of that finite coefficient space: an intersection of rational kernels reduces to finitely many kernels in finite dimension. Its nonnegative coefficient cone is rational polyhedral. Expressing the given point in its rational rays and clearing denominators gives exactly a finite positive sum of effective integral Cartier divisors. This concerns actual divisors, with no numerical nonvanishing substitution.

## 6. Completion of the real boundary and an ordinary domain

For x in E intersection K, Section 5 supplies an attained minimum of h on Gamma x. Section 3 has already established polyhedral type, and Section 4 puts the rational h in the required open dual. Convex input 3 therefore implies x in K_+. Combined with the previously proved reverse inclusion this gives the exact equality of Section 1. In particular all actual irrational effective boundary points are covered by the same finite polyhedral cone.

For clarity, the height used for this equality need not have trivial stabilizer. To choose an ordinary domain, choose a different rational xi in C^circ with trivial Gamma-stabilizer. Such a point exists, as follows. The Siegel property for the dual open cone gives proper discontinuity there. Choose a compact ball B inside C^circ with nonempty interior. Only finitely many gamma have gamma B intersecting B. A point of B fixed by any gamma must be fixed by one of these finitely many elements. Faithfulness makes the fixed space of each nonidentity element a proper rational linear subspace. Their finite union cannot contain the rational points of int(B). Choose xi outside it.

Application 4.14 then gives the closed rational polyhedral cone

    Sigma = {x in K_+ : xi(gamma x)>=xi(x) for every gamma in Gamma}.

Its translates cover K_+=E intersection K. If gamma is nonidentity, its closed translate misses int(Sigma), since gamma does not fix xi. In particular gamma cannot stabilize Sigma. The chamber has full-dimensional ordinary interior, because it is the normal cone of an extreme point of the dual core. This verifies the exact ordinary-domain convention, including the closed-translate/interior condition. The proof uses the faithful image of the actual geometric group, rather than every arithmetic symmetry preserving an intersection form.

When V=0 the faithful group is trivial, the target and domain are {0}, and all these conditions hold directly. If dim(X)>0, the ample class already makes V nonzero.

## 7. The lattice for a Q-factorial projective source

For automorphisms, the free part of the numerical Cartier group is an invariant full lattice. For pseudo-automorphisms of a normal Q-factorial projective complex X, the possibly different lattice of numerical integral Weil classes is enough. Here is a verification that it is a lattice and is preserved.

Take a projective smooth resolution pi:Y->X. Every integral Weil divisor on X is the pushforward of its integral Cartier strict transform on Y. Pushforward descends to the numerical cycle groups and the Cartier-to-cycle map on X is injective. Thus a numerically trivial Cartier divisor on Y has numerically trivial Q-Cartier pushforward on X. There is a well-defined rational surjective linear map

    N^1(Y)_Q -> N^1(X)_Q,  [B] -> [pi_* B].

Surjectivity follows also by pulling back Cartier divisors on X. Its image on the finitely generated integral numerical Cartier group of Y consists of exactly all numerical integral Weil classes on X. A rational matrix on a finite lattice has a discrete finitely generated image; because this image spans V_Q, it is a full lattice. Actual pseudo-automorphisms and their inverses permute integral Weil divisors by strict transform, so preserve this image lattice. They do not have to preserve the original integral Cartier lattice.

The pushforward used here is the numerical cycle pushforward of Fulger–Lehmann Remark 2.4 and the injection already checked in Section 4. No uniform Cartier index for all prime divisors is assumed without proof. For a non-Q-factorial source the same reasoning does not make every Weil image a Cartier class, so the movable application remains explicitly restricted as in Section 1.

## 8. Consequences and the remaining global problem

For the nef cone it is therefore enough to prove one actual effective rational polyhedral cone covers a dense set of ample classes under the actual coefficient-preserving automorphism image. The same cone then covers every effective nef real class, and the ordinary domain follows. For the movable cone on a Q-factorial source, dense coverage of its full open interior by actual effective cones under the actual pseudo-automorphism image suffices. Neither assertion assumes good minimal models for the non-big boundary.

This refines the final boundary obligation in informed-a/global_semiample_blocks_domains_r006.md for the absolute projective setting. Its other global hypotheses are not supplied here. The theorem also applies if a verified subgroup supplies dense coverage and the desired faithful group is larger: its orbit of the same Pi covers that dense set and the proof is repeated for the larger actual group. This does not authorize replacement of the group by a numerical orthogonal group that has no geometric realization.

For a nef cover the existing contraction-face argument gives finitely many connected contraction targets from X up to the actual automorphism action and target isomorphism: move a pulled-back ample class into Pi, place it in the relative interior of a face, and test zero degrees against each of its finitely many nef generators. Two classes in that face have the same contracted curves. Projectivity, connected fibres and normal targets identify the two contractions by mutual factorization. There are finitely many faces. This consequence does not classify all weak minimal models or all movable chambers. Those still require the exact additional model arguments in the original mission.

In particular the finite chord-ray germs, the finite collections of shallow repairs, and the old-frame cone in the explicit threefold do not currently satisfy the dense global coverage hypothesis. This theorem cannot convert those local results alone into a full cone theorem.

## 9. Why the absolute height proof does not automatically descend to a base

Let f:B=Bl_p(P^2)->P^2, with exceptional curve E and H the pullback of a line. Choose four distinct lines through p and let Delta be one quarter of the sum of their strict transforms. The strict transforms are disjoint; the smooth pair is klt. Directly,

    K_B+Delta = (-3H+E)+(H-E) = -2H,

so it is numerically trivial over the prescribed base. The relative numerical space has rank one. Its nef cone is R_(>=0)[-E], since E^2=-1. Its actual effective cone is the whole line: E represents [E], and a strict transform of a line through p represents [-E].

A functional strictly positive on the nonzero relative nef cone is therefore negative on the effective class [E]. Thus no relative functional can simultaneously play the two roles of Section 4 and Section 5, even in this elementary klt numerical-Calabi–Yau example with pointed relative nef cone. The relative cone here is itself rational polyhedral; this is an obstruction to the proposed transfer of this proof, not a counterexample to the relative conjecture.

Additional relative work would need to handle effective vertical classes and their signs separately, retaining the given base and the actual group. Earlier Stein-factor and vertical results remain available at their paid hypotheses. This manuscript proves no such general relative extension.

## 10. Audit boundary

The exact contribution is an absolute dense-cover-to-full-real-cover implication, including strict-transform integrality, singular-source positive height, an invariant Q-factorial Weil lattice, and ordinary domains. The existence of the global dense cover remains OPEN. No universal termination of a normalization algorithm, no full Morrison–Kawamata finiteness theorem, and no change to the original absolute/relative A/B/C is claimed.

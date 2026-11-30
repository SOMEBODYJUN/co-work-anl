# Arbitrary real Calabi–Yau boundaries on finite quotients of abelian torsors

Boss3 Main (/root), 30 November 2026. **Author candidate; not independently reviewed.** This manuscript supplies a proposed boundary extension of the reviewed smooth-base finite-quotient criterion. Its normal-base version additionally depends on the entire A32 criterion, which is presently an author candidate. The complete arbitrary-dimensional Morrison–Kawamata mission remains OPEN.

## 1. Exact scope and dependencies

Let S be a connected normal klt complex quasi-projective variety, A/S an abelian scheme of positive relative dimension, and T/S a projective fppf torsor under A. Assume T is Q-factorial. Let a finite group G act faithfully by S-automorphisms of T, put X=T/G, and let f:X→S be the induced morphism. Let Δ be **any effective real divisor** such that (X,Δ) is klt and K_X+Δ≡_S0. There is no requirement that Δ equal the natural branch boundary, that its coefficients be rational, that G be commutative, or that the torsor split.

Conditional only on the exact geometric and arithmetic statements in A32, the following four cone and target conclusions are claimed for this Δ: the actual finite-sum effective cone equals the rational hull of the relative nef cone and the effective movable cone; the full actual coefficient-preserving faithful automorphism and pseudo-automorphism groups have ordinary rational polyhedral domains; every normal projective nonextracting marked birational target is isomorphic to X over S; and actual connected contractions have finitely many orbits and hence finitely many unmarked normal targets over S. The ordinary-domain condition requires every nonidentity whole translate to miss the domain interior and a trivial setwise stabilizer in the faithful group. This statement starts from numerical triviality and adds no separate relative real linear-triviality conclusion for the arbitrary boundary. Source Q-factoriality is retained; no target Q-factoriality is imposed.

When S is smooth, T is smooth and this boundary extension instead depends on the already independently reviewed Main finite-quotient V2:

- [Main finite-quotient V2](session-20261130-finite-quotients-smooth-abelian-torsors-v2.md), 23,943 bytes, SHA256 `3993fde84757974d042f5e8eef3f4835265862b9a8fcb3cddf178ffadb979ec9`.
- [A31 exact V1/V2 mathematical review](../informed-a/round031-review-finite-quotients-abelian-torsors.md), 43,853 bytes, SHA256 `62711ed2a67498ee6bbd173110781708ce3fc8dc118f09bb778177605ba9f6f3`.
- [A32 normal-base source](../informed-a/round032.md), 51,252 bytes, SHA256 `644b174062b822be3e536c207542a9583a18f296bb3873559df74e5ef6f43549`. Its exact freeze is `BOSS3-NORMAL-BASE-FINITE-ABELIAN-TORSOR-QUOTIENT-R32-V1`, revision `172c05cb5b692faead432fe7159dbc48a81c9de1ff5f87288efdd07b01a2406f`; the source remains an author candidate pending fresh nonauthor review.

The new mathematical assertion needed from this manuscript is a **finite-index subgroup of the same integral centralizer unit group whose actual affine lifts preserve Δ as a divisor**. Numerical stabilization alone would not suffice. We prove this assertion below over the arithmetic generic field, then check every vertical divisor globally. All other conclusions are inherited only after the precise premises in §7 are verified. No claim of novelty over earlier absolute results is made.

## 2. Ramification and its connected kernel over the arithmetic field

Write K=C(S), B=A_η, and U=T_η. Let R be the actual ramification divisor of π_η:U→X_η. Since U is a smooth torsor under an abelian variety, K_U is trivial. The codimension-one canonical formula and K_X+Δ≡_S0 give

    [π_η^*(Δ_η)]=[R] in N¹(U/K)_R.                         (2.1)

Both sides are actual finite effective real sums. We may test classes after algebraic closure and a choice of origin on U. Numerical zero over K is geometric numerical zero: a geometric curve is defined over a finite extension, and pushing it down tests the same degree up to a positive factor. None of the chosen origins is used to define a global automorphism.

Let ℛ be the finite subset of elements g∈G whose fixed locus on U over Kbar has a divisorial component. Write h_g∈Aut_K,gp(B) for the linear part. The equations for fixed points have the form (1−h_g)x=c_g. If a solution exists, the fixed locus is a translate of ker(1−h_g). In characteristic zero its connected components are smooth translates of

    D_g=ker(1−h_g)⁰,

and g∈ℛ means dim D_g=dim B−1. In particular h_g is nonidentity. The codimension-one ramification support is exactly the union of these components as g ranges through ℛ. This follows either from the inertia group at a generic ramification point or directly from the finite quotient: outside fixed loci of nonidentity elements the action is free and the map is étale. Generic divisorial inertia is nontrivial and fixes its prime pointwise, so every ramification prime is included. Multiple components, noncommuting g, and ramification indices only alter the positive multiplicities, not the connected kernels.

The class of a translate of a codimension-one abelian subvariety D_g is the pullback of a positive-degree point divisor on the elliptic quotient B/D_g. Its connected numerical kernel is exactly D_g. Positivity of effective abelian divisor classes therefore gives

    B₀=ker(φ_R)⁰=(intersection_(g∈ℛ) D_g)⁰.               (2.2)

Here φ_R is the homomorphism associated with the integral line bundle O(R); if R=0 take B₀=B. Equality can be tested by positive semidefinite forms after spreading the finite data to a finitely generated characteristic-zero field and embedding it in C. The kernel of a finite positive sum of positive semidefinite forms is the intersection of their kernels. Alternatively restrict the sum to an abelian subvariety and test all ample intersections. Formula (2.2) is defined over K, since every h_g is.

For known absolute context, Shibata proves the ramification translate description and an abelian-times-Q-Fano finite-cover structure over C. The elementary fixed-locus calculation above is written over K and does not apply that absolute splitting theorem to a family. [Shibata, Lemma 4.2 and Theorem 4.3](https://arxiv.org/pdf/2112.09826#page=11).

## 3. An actual effective divisor is constant on the kernel cosets

We use two elementary facts about an abelian variety. An effective divisor is nef: for any integral curve, translate the divisor so that it does not contain that curve and compute its nonnegative proper intersection; translations preserve numerical classes. A nonzero effective divisor on a positive-dimensional projective variety cannot be numerically trivial, since its intersection with a sufficiently ample divisor to the complementary power is strictly positive.

After passing to Kbar and choosing an origin, write the actual divisor on the left side of (2.1) as Σ a_i Z_i, with a_i>0 and the Z_i distinct geometric prime divisors. Since R restricts numerically to zero on B₀ and each Z_i is nef, every Z_i restricts numerically to zero on B₀. Indeed for each curve in B₀, all degrees are nonnegative and their positive weighted sum is zero. This conclusion also holds on every translate of B₀.

Fix a translate t+B₀ and one Z_i. If the translate is not contained in Z_i, the defining section restricts to a nonzero section on t+B₀. Its zero divisor is effective and numerically trivial, so it is empty by the preceding ample-intersection test. Thus every coset is either contained in Z_i or disjoint from it. Consequently translation by every point of B₀ fixes Z_i as a reduced prime divisor, and fixes Σ a_i Z_i with all its actual coefficients. This is an equality of divisors, not a claim that line bundles with the same class have the same section.

This argument also covers B₀=B: any effective divisor with numerical class zero is empty. If B₀=0 the statement is automatic. Descent back to K is immediate because equality of divisors is detected by the faithfully flat algebraic closure. We have proved

    every allowed π_η^*Δ_η is invariant under translation by B₀.           (3.1)

A map of the torsor U whose displacement lies in B₀ at every geometric point therefore preserves the actual divisor. One may express this by descent to U/B₀, but no existence theorem for a relative quotient scheme is needed in the argument that follows.

## 4. Finite index from the elliptic images of the reflections

Choose a G-invariant ample polarization λ on B, induced by the tensor product of the translates of a relatively ample bundle on T. Then h_g†=h_g⁻¹. Put

    R₀=End_K(B), C=Cent_(R₀⊗Q)({h_g:g∈G}), O=C∩R₀.

These are the same algebra and order as in the reviewed smooth-base proof, or in A32 after its normal-base homomorphism-extension argument. An element of O× is an actual K-group automorphism of B, not just a rational isogeny.

For each g∈ℛ the image

    E_g=(1−h_g)B

is a K-defined one-dimensional abelian subvariety, hence an elliptic curve with its inherited origin. The λ-orthogonal complement of D_g is E_g. To check this, the Rosati adjoint of 1−h_g is 1−h_g⁻¹, whose image equals the image of 1−h_g; the orthogonal-complement identity for a polarized homomorphism then applies. It can equally be verified on the rational Tate modules with their nondegenerate polarization pairings, followed by equality of the connected abelian images. Orthogonal complementation of (2.2) gives

    B₁=B₀^perp=sum_(g∈ℛ) E_g.                            (4.1)

The sum is the image of the addition morphism from the finite product of the E_g. It is an abelian subvariety over K. The addition B₀×B₁→B is an isogeny because the restriction of an ample polarization to B₀ is a polarization. No integral splitting B≅B₀×B₁ is asserted.

Every u∈O× commutes with each h_g, and so u and u⁻¹ preserve D_g and E_g. In particular u preserves B₀ and B₁. Restriction gives a group homomorphism

    O× → product_(g∈ℛ) Aut_K,gp(E_g).                    (4.2)

Each group on the right is finite. In characteristic zero this can be seen directly after algebraic closure from y²=x³+a x+b: an automorphism fixing the origin has x↦c²x and y↦c³y, with c⁴a=a and c⁶b=b; nonsingularity excludes a=b=0. Its order group has size 2, 4 or 6. [Milne, Elliptic Curves, Proposition IV.7.13](https://www.jmilne.org/math/Books/EC2.pdf#page=145).

Let U₀ be the kernel of (4.2). It has finite index in O×, bounded by 6^|ℛ|. If ℛ is empty take U₀=O×. Every u∈U₀ is the identity on every E_g, hence on their sum B₁. It preserves B₀. The isogeny B₀×B₁→B shows that (u−1)(B)⊂B₀. Thus, for any positive integer M and any u∈U₀ with u=1+Mv and v∈O,

    v(B)⊂B₀ and v|_(B₁)=0.                              (4.3)

For the first assertion compose v with B→B/B₀: multiplication by M annihilates that homomorphism, and the connected image of an abelian variety cannot be a nontrivial finite group. The second assertion follows by the same argument on B₁. This verifies divisibility across a possible nontrivial isogeny overlap; no integral product-order decomposition was used.

The finite-index assertion is the main additional input. It does not require rational polyhedrality of a complementary cone or a Q-Fano quotient over K. In particular it does not require an invariant positive definite form under the entire infinite cone automorphism group.

## 5. The actual affine lifts preserve every allowed boundary

For a smooth base, the reviewed V2 constructs a fixed positive integer M such that all u∈O× with u=1+Mv have actual G-centralizing affine lifts on T. On a finite generic splitting field its formula is

    F_u(z)=u z−v s,

for the single cocycle sum s fixed in that construction. The affine displacement is v(Mz−s), whose image lies in B₀ by (4.3). Formula (3.1) therefore proves that the lift preserves π_η^*Δ_η. This assertion is invariant under changing the chosen splitting origin. V2 already proves the cocycle descent, group law, inverse and regular-source extension over all of S; none is replaced by a numerical assertion here.

For the normal-base version, A32 gives global homomorphism extension and a global G-equivariant map β':T→A with

    β'(z+a)=β'(z)+Ma,
    F_u(z)=z+vβ'(z),
    F_u F_w=F_(uw),  F_u⁻¹=F_(u⁻¹),  F_u g=g F_u.

The maps exist on all of T. On the generic fibre (4.3) again puts the displacement in B₀ and gives exact boundary equality. We do not extend an ordinary rational map from a merely normal source.

Set U_Δ=U₀∩O×(M). This is a finite-index subgroup of the same O×: U₀ has finite index by (4.2), and the congruence kernel has finite index because O is a finite-rank integral lattice. For every u∈U_Δ the generic lift preserves π_η^*Δ_η coefficient by coefficient.

To pass from generic to global equality, it remains to consider vertical divisors on T. For any vertical prime P, the relative dimension of T/S is g everywhere, and dim P=dim S+g−1. The dimension-of-fibres inequality forces the image of P to have dimension at least dim S−1. Since the image is a proper closed subset by properness, it is a prime divisor D on S. The geometrically integral fibre over the generic point of D gives a unique prime over D; smoothness gives multiplicity one. Hence P is the closure of that fibre, and every S-automorphism of T fixes P. No Cartier presentation of D on a singular base is necessary. Every horizontal prime is determined by its generic divisor. Thus

    F_u^*(π^*Δ)=π^*Δ on T for every u∈U_Δ.               (5.1)

Finite pullback is injective on real Weil divisors: each coefficient is multiplied by a positive ramification index on every prime lying above it. Since F_u centralizes G, its descended automorphism on X consequently preserves Δ exactly. The image of U_Δ is therefore a subgroup of the full actual coefficient-preserving group, with its original faithful numerical action.

For completeness, there are no vertical ramification primes in this setting. If a nonidentity g fixed a vertical prime pointwise, it would fix the whole generic fibre over a base divisor. Its linear homomorphism h_g−1 would vanish on that fibre and hence everywhere by rigidity for abelian schemes. Then g would be translation by a global section a, with |G|a=0. The group A[|G|] is finite étale in characteristic zero; a torsion section agreeing with zero at a point of connected S agrees everywhere. This would make g the identity, a contradiction. [Milne, Abelian Varieties, Proposition 20.1 and Proposition 20.7](https://www.jmilne.org/math/xnotes/AVs.pdf#page=42). The proof of (5.1) already fixes all vertical primes individually, so it does not need this auxiliary no-vertical-ramification assertion.

## 6. Controls which distinguish the new assertion from the old boundary premise

Let T=E×A₀ over a point, with E an elliptic curve, and let G act by (−1,1). Then X≅P¹×A₀. Here R is four copies of A₀, B₀=A₀, E_g=E and U₀ fixes E pointwise. Choose any finitely many distinct points p_i on P¹ and coefficients 0<a_i<1 with Σa_i=2. The real divisor Δ=Σa_i({p_i}×A₀) is klt and K_X+Δ≡0. The p_i and the coefficients need not match the four branch points with coefficient 1/2. Nevertheless the subgroup supplied above fixes the P¹ quotient and preserves Δ, while retaining finite index in the integral centralizer. This is an actual boundary extension.

At the opposite extreme B₀=0, the elliptic images generate B and U₀ is the identity. Since U₀ has finite index in O×, the integral centralizer unit group itself is finite. Applying the already specified arithmetic cone theorem then gives a rational polyhedral cone. This is a consequence of the finite-index argument, not a separate unproved appeal to Q-Fano descent. If R=0, (2.1) forces Δ_η=0, and all boundary components are vertical; U_Δ is the original congruence subgroup. All three cases include the zero-dimensional kernel or complement without a missing division by its dimension.

## 7. Exact inheritance of the four cone and target conclusions

The geometry of X, the relative Cartier space, its rational structure, the equality of all-fibre nefness with arithmetic generic positivity, and the equality E=N_+ depend only on T/S and G. Neither V2 nor A32 uses the special boundary to prove these assertions. They remain exactly the same objects for the present Δ. In particular E is a cone of finite sums of actual effective Cartier classes, not the pseudoeffective closure. The same source proves closed Mov=N, so both original effective cones equal E.

On V_Q=C^(†=1), the rational algebraic group is C× and its full algebraic image under u↦((x↦(u⁻¹)†x u⁻¹)) is the group to which the arithmetic theorem is applied. It is not replaced by the Zariski closure of O×. Replacing the congruence subgroup by U_Δ changes its arithmetic image only by finite index. Ash's open-cone rational polyhedral covering therefore still applies, as does its finite-index coset refinement. The full faithful numerical group of actual Δ-preserving automorphisms contains this covering subgroup, preserves the same cone and rational lattice, and hence satisfies the Looijenga polyhedral-type criterion. The exact ordinary-domain and trivial-stabilizer argument from the source then applies to the full group. No assertion that every downstairs automorphism lifts is used. [Ash input and full-group argument in Main V2, §5](session-20261130-finite-quotients-smooth-abelian-torsors-v2.md).

The exact section-algebra argument for a nonextracting birational marking X⇢Y uses source Q-factoriality, relative equality of big and ample classes, and equality of rational functions with prescribed orders at all prime divisors on X and Y. It has no boundary premise. It proves the same marking is an isomorphism, including normal targets without Q-factoriality. Consequently every actual pseudo-automorphism is an automorphism, and its coefficient-preserving numerical group is covered as well.

For contractions the source's bimodule argument gives finitely many O×-orbits of the relevant J-stable abelian kernels. Restricting to a finite-index subgroup splits each orbit into finitely many orbits: choose finitely many coset representatives in O×/U_Δ. The source's actual affine lifts now lie in Aut(X/S,Δ), and its common rational projector identifies contracted curves on **every** special fibre, after finite pullback. Its proper graph argument then identifies normal targets. These facts depend on the numerical action and the all-fibre extension of the homomorphisms, which are unchanged; the only new requirement was actual preservation of Δ, paid by (5.1). Thus the same finite target list conclusion follows.

These inheritance statements must be checked against the full sources in the fresh review. In the normal-base case an approval of the present generic boundary argument alone cannot approve A32's separate global multiplication, effectivity, cone, or target arguments. The smooth-base specialization has the independently reviewed V2 as its base case. Neither case provides a finite abelian-torsor cover for an arbitrary klt Calabi–Yau pair, allows degenerating abelian fibres, or settles the complete mission.

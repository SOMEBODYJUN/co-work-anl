# The pointwise stabilizer of the two transverse conic parameters

Original-only independent I025, on the smooth complex R016 diagonal Schoen resolution R over a point with zero boundary. Take exactly the I024 pairing-three conics C1 and C2 on its rational elliptic surface Y, with centers h1/2 and h2/2. Let π=(β1 p1,β2 p2) be their morphism to B'=P¹×P¹, with function field K. The symbol T denotes the pullback of translation by P=(2Δ−p1*J1) on its generic genus-one curve C, where Ci·Ji=1. Let Kπ be the numerical image of all actual birational self-maps over the identity of B'. Distinguish fixing the base pointwise from fixing two pencil classes while allowing projectivities of their parameter lines.

## Integral computation on the generic curve

The generic curve is a geometrically integral double-cover fiber product and Δ cuts degree one. In particular C has a K-rational point. Restriction Pic(R)→Pic(C) is surjective by taking closures of divisors on the smooth model. Its kernel is generated *integrally* by vertical primes. A generic principal relation is the divisor of a rational function in the common function field of the curve over K and the complex threefold. Subtract its divisor on R to get this description of the kernel.

Here are all divisors needed for that kernel. The morphism π is equidimensional of relative dimension one by I007, so a prime divisor over a point does not occur. Each of the eight split conics of a factor gives two multiplicity-one components of the preimage of its parameter line; these are pullbacks of its two components on Y. At the generic point of any other base curve, unless it is one of those sixteen lines, both conics are smooth. Their whole branch pairs differ over an algebraic closure of the residue field: equality is confined to finitely many parameter pairs by distinctness of the two branch-image curves (I012). The two quadratic function fields over the old base line are then linearly disjoint. The fiber product is generically étale over that line, integral and generically reduced. One common branch point can give a singular fiber but does not change this divisor conclusion. The small resolution contributes no prime divisors. Thus the remaining vertical primes are whole multiplicity-one pullbacks of base curves. Their classes come from the two factor conic fibers. All these classes are in the images of Ci-perpendicular divisor classes on the two factors. Conversely a degree-zero line bundle on the generic rational conic of βi is trivial (over its field, by genus zero and degree zero). The corresponding surface classes are vertical; their pullbacks are vertical for π. This proves the equality of integral vertical subgroups, including multiplicities.

The I006 integral generation and the old mixed coordinate k give
\[
 \operatorname{Pic}(R)=
 \left((\operatorname{Pic}Y\oplus\operatorname{Pic}Y)/
                 \langle(F_Y,-F_Y)\rangle\right)\oplus\mathbb Z\Delta .
\]
Here the displayed direct sum inside parentheses uses two formal copies before imposing the fiber relation. Indeed k(Δ)=−1 and k vanishes on the factor classes. With k=0, their two generic degrees and two old section vectors recover the two classes on Y up to their fiber constants, and the remaining absolute constant fixes the sum. This leaves exactly the indicated integral relation. The Ci-degree map from each factor onto Z is surjective, by Ci·Ji=1. The old surface fiber has Ci-degree two. On quotienting by the integral vertical subgroup, one obtains
\[
 \operatorname{Pic}(C)=\mathbb Z\delta\oplus
  (\mathbb Z j_1\oplus\mathbb Z j_2)/\langle 2j_1-2j_2\rangle ,
 \qquad \deg(\delta,j_1,j_2)=(1,2,2).
\]
Here δ denotes the restriction of the strict diagonal and ji denotes the restriction of pi*Ji. In particular the degree-zero rational Mordell–Weil group is exactly
\[
 E(K)=\mathbb Z(2\delta-j_1)\oplus (\mathbb Z/2)(j_2-j_1).
\]
The rational point identifies Picard-scheme rational points with actual line bundles; equivalently every degree-zero class is the difference of a unique rational point and the chosen origin by genus-one Riemann–Roch. The order-two summand follows from the integral relation, even though it vanishes in the numerical vector space of the generic curve.

## Actual maps and the remaining group intersection

The two deck involutions s1,s2 are old maps: on the respective elliptic coordinate of the old square they act by xi ↦ hi−xi, keeping the other coordinate. The restriction of each conic class to the generic old elliptic curve is the complete degree-two system with sum hi, which identifies its involution. Their product has no fixed geometric point on C because the two branch pairs are disjoint at the generic pair of independent parameters. It is the nonidentity two-torsion translation. To see the linear part, each involution separately has fixed geometric points and is nonidentity. The generic elliptic curve has j different from 0 and 1728. For example a very general first-conic slice is an elliptic K3 with multiplicative I2 fibers from the eight split conics in the second pencil (I007); its j has a pole there. A constant generic j on B' would be constant on that slice. Hence its based automorphism group in characteristic zero is exactly {±1}. The two individual deck maps have linear part −1, and their product is a nonidentity translation of order two. The integral Picard quotient identifies it with j2−j1, the unique such point.

Every fiberwise K-automorphism of C gives a birational self-map of R over B' and conversely by the equality of function fields. The smooth projective trivial-canonical R makes all such maps pseudo-automorphisms. Its numerical representation is faithful here: a numerical kernel fixes the old fiber, and the complete old stabilizer acts faithfully by its section polynomials. We can split the sign using the actual s1. Writing ε=s1s2 and using the same symbols for pullbacks, this gives
\[
 K_\pi=(\langle T\rangle\times\langle\epsilon\rangle)\rtimes\langle s_1\rangle
       \simeq(\mathbb Z\oplus C_2)\rtimes_{-1} C_2 .
\]
The sign conjugates T to its inverse and fixes the central involution ε. Both involutions ε,s1 are in the old H and hence in G. Therefore
\[
 K_\pi\cap G=((\langle T\rangle\cap G)\times\langle\epsilon\rangle)
                         \rtimes\langle s_1\rangle.
\]
The pointwise-stabilizer intersection is finite of order four exactly when every nonzero transverse power misses G. Otherwise its index in Kπ is the least positive returning exponent. There is no hidden second infinite Mordell–Weil direction or torsion twist to check. This identifies the full fiberwise group in the ambient pseudo-group; the integer exponent remains open.

Finally an actual map fixing each of the two pencil rays fixes their primitive positive classes and section rings, so it acts over a pair of projectivities of B'. The sixteen lines just characterized are intrinsically recognized by having two generic vertical primes. The projectivity in either factor preserves its set of eight distinct split-conic parameters, and faithful projective automorphisms of a line are determined by their effect on an ordered triple. Thus the quotient of the full ordered pencil stabilizer by Kπ embeds in a product of two groups each of order at most 8·7·6. This upper bound allows an effective next geometric test on the specific plane pencil. A finite kernel quotient for the ambient stabilizer alone does not decide which translations lift to integral words in G. The absolute/relative parent A/B/C remain open.

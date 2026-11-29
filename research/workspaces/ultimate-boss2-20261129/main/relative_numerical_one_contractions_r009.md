# Relative propagation of effective numerical dimension one

Boss2 Main, R009. Author: /root. Candidate proof, using the separately frozen and nonauthor-reviewed absolute numerical-one theorem. The new work here is relative propagation on the prescribed base, exact real-divisor decomposition, finite-support contraction finiteness, and a non-equidimensional test. No full cone cover is asserted.

## 1. Statement and the input being used

Let \(f:X\to S\) be a projective surjective morphism of normal quasi-projective complex varieties. Suppose that \((X,\Delta)\) is klt, \(\Delta\geq0\) is real, \(K_X+\Delta\) is real Cartier and
\[
                         K_X+\Delta\equiv_S0.
\]
Neither \(X\) nor the prime components of the boundaries below are required to be Q-factorial. Write \(X\xrightarrow{p}S'\xrightarrow{q}S\) for the connected Stein factorization. For an \(f\)-nef real Cartier divisor \(D\), let \(\nu_\eta(D)\) mean its numerical dimension on the geometric generic fibre of \(p\). Use value zero on a zero-dimensional generic fibre. Divisors called effective in this note are actual finite effective Weil sums, not just classes in the closure of an effective cone.

**Theorem.** If \(D\geq0\) is real Cartier, \(f\)-nef and \(\nu_\eta(D)\leq1\), there are a normal variety \(T\), projective maps
\[
             X\xrightarrow{g}T\xrightarrow{h}S,\qquad f=h g,
\]
with \(g_*\mathcal O_X=\mathcal O_T\), and an \(h\)-ample real Cartier divisor \(A\) such that
\[
                         D\sim_{\mathbb R}g^*A .
\]
The dimension of \(T\) over the generic point of \(S'\) is \(\nu_\eta(D)\). For rational \(D\), one may take \(A\) rational; equivalently, the specified rational divisor is \(f\)-semiample. The statement allows higher-dimensional special fibres of \(T\to S\).

**Finite-support assertion.** Fix finitely many prime Weil divisors \(P_1,\ldots,P_s\) on \(X\). As \(D=\sum a_iP_i\), \(a_i\geq0\), ranges over the real Cartier \(f\)-nef divisors with \(\nu_\eta(D)\leq1\), the connected contractions \(g\), with their morphisms to this original \(S\), have finitely many isomorphism types. This is a finiteness assertion on one fixed source and one fixed finite support. The support is not assumed to be an orbit representative for anything.

The absolute input is the following exact scoped result, not general abundance:

**Input N1.** On a normal projective complex klt numerical Calabi–Yau pair, every specified effective nef rational Cartier divisor of numerical dimension one is semiample.

Its proof is the frozen B008 analytic reconstruction together with Main R007 whole-floor extension; the A009 nonauthor review rechecks both and corrects the normal-source vanishing citation to Fujino 3.2. The B008 real-divisor manuscript and its separate A009 review prove more in the absolute setting. The theorem here needs only the rational part of N1. All these dependencies are listed in the artifact manifest.

The other external inputs are Gongyo's numerical-zero theorem for rational klt pairs, the relative nef-and-abundant theorem of Fujino, the Shokurov–Birkar nef polytope theorem, and projective Q-factorialization for a klt pair. Their precise roles are separated below.

## 2. Generic abundance from complex closed fibres

We will use the following elementary passage so that no analytic argument is silently applied over \(\mathbb C(S')\).

Let \(u:V\to B\) be a projective connected-fibre morphism of normal complex varieties, let \(L_1,\ldots,L_t\) be a finite list of rational Cartier divisors, and fix a rational klt boundary. After shrinking the normal base to a nonempty smooth open, the morphism is flat, the geometric fibres are integral and normal, and the induced fibre pairs are klt. One can see the last statement on one log resolution: remove the images of vertical divisors, use generic smoothness on its finitely many strata, and restrict the discrepancy formula. All remaining boundary coefficients are below one.

Choose an index \(m_0\) clearing the finitely many Cartier indices, and a relative ample Cartier divisor. Intersections of powers of the \(L_i\) with complementary powers of this ample divisor are constant on the resulting flat family. For each positive integer \(m\), upper semicontinuity supplies a nonempty open on which
\[
 h^0(V_b,\mathcal O_{V_b}(mm_0L_i))
       =h^0(V_\eta,\mathcal O_{V_\eta}(mm_0L_i))
\]
for every \(i\). There is a complex point lying in all these countably many opens: an irreducible variety over the uncountable field \(\mathbb C\) cannot be a countable union of proper closed subsets. For instance, descend the countably many closed equations and an affine chart to a countable subfield and choose a closed complex point with sufficiently many algebraically independent coordinates. On this one fibre all the relevant section dimensions equal their generic values simultaneously. Hence Kodaira dimensions and, for nef divisors, numerical dimensions agree with the generic ones.

This passage also works when an actual effective divisor must restrict effectively: remove the images of its vertical components and impose flatness of its horizontal support. On the chosen fibre the pullback is an actual effective Cartier multiple. For a base of dimension zero the passage is unnecessary. Formation of sections over a field commutes with field extension; thus the generic values equal those on the geometric generic fibre.

We use this observation only with the two established absolute conclusions: a rational klt numerical-zero adjoint is Q-linearly trivial, and an effective nef divisor of numerical dimension one is semiample by N1. There is no assertion that one fibre alone implies global generation. Relative abundance is obtained first and a separate relative theorem supplies global generation.

## 3. Rational neutral boundary and its actual descent

First replace \(S\) by its connected Stein base \(S'\) for the argument. This does not change the curves being tested for relative nefness. Descent back to \(S\) is dealt with in Section 7.

The rationalization argument on fixed support works on this quasi-projective source. Fix a canonical Weil divisor and the prime components of \(\Delta\). In their finite rational span, the locally real Cartier vectors form a rational linear subspace. Indeed, at each point the condition is the kernel of the rational map to the local divisor class group tensored with \(\mathbb Q\), followed by extension of scalars to \(\mathbb R\). Any family of kernels on a finite-dimensional vector space has the same intersection as a finite subfamily, by decreasing dimension. A rational point in this common kernel is locally Q-Cartier. Quasi-compactness and a common multiple of finitely many local indices make it globally Q-Cartier.

The equations imposing degree zero on every \(p\)-contracted curve are likewise rational linear equations on this finite-dimensional Cartier subspace, so again finitely many suffice. Impose coefficient one on the canonical-divisor symbol. The resulting affine space, containing the given coefficient vector, is defined over \(\mathbb Q\). On a fixed resolution of the finite support, effectiveness with the same positive support and klt are open conditions around the given vector. Choose a nearby rational vector \(\Delta_0\) in this affine space. Thus
\[
 \Delta_0\geq0,\qquad (X,\Delta_0)\ \text{klt},\qquad
 L_0:=K_X+\Delta_0\ \text{Q-Cartier},\qquad L_0\equiv_{S'}0 .
\]
This does not replace the original boundary in an acting group.

On the complex fibre chosen as in Section 2, the rational klt adjoint \(L_0\) is numerically zero. Gongyo's Theorem 1.2 makes it Q-linearly trivial. Equality of all section dimensions then gives
\[
                   \kappa(L_{0,\eta})=\nu(L_{0,\eta})=0.
\]
Consequently \(L_0\) is \(p\)-nef and \(p\)-abundant in the precise sense of Fujino, Definition 2.2. Corollary 2.5 of that paper makes \(L_0\) \(p\)-semiample. Its connected contraction \(u:X\to U\) has a projective map \(v:U\to S'\) and \(L_0\sim_{\mathbb Q}u^*H\), with \(H\) \(v\)-ample.

Every \(p\)-contracted curve is \(u\)-contracted, since \(L_0\equiv_{S'}0\). If a fibre of \(v\) had positive dimension, it would contain a projective curve. Cutting the inverse image of that curve by sufficiently ample relative hypersurfaces produces a curve upstairs dominating it generically finitely. Its \(L_0\)-degree would be positive, a contradiction. Thus \(v\) is proper and quasi-finite, hence finite. Connectedness of \(p\), or equivalently \(p_*\mathcal O_X=\mathcal O_{S'}\), forces this finite connected Stein factor to be \(S'\) itself. We have obtained the actual equality
\[
                         L_0\sim_{\mathbb Q}p^*M                 \tag{1}
\]
for a Q-Cartier divisor \(M\) on \(S'\). Numerical triviality alone was not used as a substitute for (1).

Sources: [Gongyo, Theorem 1.2](https://www.ms.u-tokyo.ac.jp/~gongyo/papers/abundance_sub6.pdf); [Fujino, On Kawamata's theorem, Definition 2.2 and Corollary 2.5](https://www.math.kyoto-u.ac.jp/~fujino/on-kawamata-final.pdf).

## 4. The rational relative assertion

Let \(D\) be rational, effective, \(p\)-nef and \(\nu_\eta(D)\leq1\). On the good closed fibre in Section 2, if its numerical dimension is zero then the effective restriction is zero: a nonzero effective divisor has positive intersection with an ample divisor to the complementary power. If the numerical dimension is one, N1 makes the specified restricted divisor semiample. In both cases the generic restriction of \(D\) is abundant. This conclusion concerns its actual line bundle, including its possible degree-zero twist.

Choose a rational \(\epsilon>0\) so small that \((X,\Delta_0+\epsilon D)\) is klt. The adjoint is \(p\)-nef and, by (1), its generic restriction is Q-linearly equivalent to \(\epsilon D_\eta\). It is therefore \(p\)-abundant. Fujino's relative Corollary 2.5 gives semiampleness of \(K_X+\Delta_0+\epsilon D\) over \(S'\). Twisting by the pullback in (1) and clearing denominators proves \(p\)-semiampleness of the actual \(D\).

This argument has no assertion about termination of an arbitrary MMP, or about abundance of a non-nef effective divisor. Both applications of relative abundance have their abundance hypotheses proved on the generic fibre before they are used.

## 5. A rational cone of actual divisors on fixed support

Write \(D(a)=\sum_{i=1}^s a_iP_i\), for distinct fixed prime Weil divisors. Let \(U_{\mathbb Q}\subset\mathbb Q^s\) be the rational subspace of Q-Cartier combinations; its scalar extension is exactly the real Cartier subspace, by Section 3. Define the coefficient cone
\[
 \mathcal C=\{a\in U_{\mathbb R}:a_i\geq0,\ D(a)\text{ is }p\text{-nef}\}.
                                                               \tag{2}
\]
It is a rational polyhedral cone. Here is a proof that keeps the non-Q-factorial source and the given divisor, rather than only its numerical class.

Take a projective small Q-factorialization \(\mu:X^{\mathrm q}\to X\) of the klt pair \((X,\Delta_0)\), supplied by BCHM, Corollary 1.4.3 with the extraction set empty. Put \(\Delta_0^{\mathrm q}=\mu_*^{-1}\Delta_0\). Then \(K_{X^{\mathrm q}}+\Delta_0^{\mathrm q}=\mu^*(K_X+\Delta_0)\). Each Cartier combination in (2) pulls back to its strict Weil transform because the morphism is small. It is nef over \(S'\) precisely when its strict transform is: curves downstairs have generically finite dominating curves upstairs, obtained by projective complete intersections, and the projection formula applies.

In coefficient space intersect the nonnegative orthant with \(\sum a_i\leq1\) and with \(U_{\mathbb R}\). Choose a sufficiently small positive rational \(\epsilon\) such that every boundary
\[
                  \Delta_0^{\mathrm q}+\epsilon D(a)^{\mathrm q}
\]
on this compact rational simplex is klt. A single resolution of its finite support proves existence of this uniform \(\epsilon\). Apply the relative Shokurov–Birkar polytope theorem to the finite span of these primes. Its nef boundary locus is rational polyhedral. The affine rational inverse image under the displayed map, cut by the rational simplex and \(U_{\mathbb R}\), is therefore a rational polytope \(P\). Since \(K_{X^{\mathrm q}}+\Delta_0^{\mathrm q}\equiv_{S'}0\), it is exactly
\[
                              P=\mathcal C\cap\{\sum a_i\leq1\}.
\]
Taking its cone gives (2). Rational points of (2) descend to actual Q-Cartier effective divisors on \(X\); no individual \(P_i\) has been declared Q-Cartier.

Sources: [BCHM, Corollary 1.4.3 and the empty-extraction case following it](https://arxiv.org/pdf/math/0610203v2); [Birkar, Proposition 3.2(3), with arbitrary relative extremal rays](https://arxiv.org/pdf/0907.4170v1). The familiar absolute numerical-cone consequence is also recorded in [Gachet–Lin–Stenger–Wang, Propositions 4.4–4.8](https://cecilegachet.github.io/articles/c8-effcc.pdf). No good-minimal-model assumption from their later chamber-finiteness theorem is used here.

## 6. Real coefficients and one common relative contraction

Let \(a\in\mathcal C\), and let \(F\) be its minimal face. Express \(a\) as a strictly positive sum of rational generators of every extremal ray of \(F\):
\[
                a=\sum_{j=1}^t \lambda_j a^{(j)},\qquad\lambda_j>0 .
\]
Such an expression exists for each relative interior point of a finitely generated cone. The zero face is treated separately. We obtain the literal identity of effective divisors
\[
                         D(a)=\sum_j\lambda_jD_j .              \tag{3}
\]
Every \(D_j=D(a^{(j)})\) is rational Cartier and \(p\)-nef.

Suppose \(\nu_\eta(D(a))\leq1\). If the generic fibre dimension is at least two, intersect the square of (3) with an ample class to complementary degree. Every mixed intersection of the nef \(D_{j,\eta}\) is nonnegative. The sum is zero, so in particular \(D_{j,\eta}^2 H^{d-2}=0\) for all \(j\). Hence \(\nu(D_{j,\eta})\leq1\). In dimensions one and zero this bound is automatic. If the sum has numerical dimension zero, use the corresponding first-power ample intersection to see the same for every summand. These intersection arguments may be carried out on a projective resolution of the geometric generic fibre.

Section 4 makes each actual \(D_j\) relatively semiample. Choose generated Cartier multiples and their projective morphisms over \(S'\). Form the product morphism and its connected Stein factor
\[
                            X\xrightarrow{g}T\to S'.
\]
For each \(j\), its generated line bundle is the pullback of a relatively ample tautological line on its image. Pull these lines back to \(T\), divide by their indices, and denote the resulting divisors by \(A_j\). Then \(D_j\sim_{\mathbb Q}g^*A_j\). The positive real sum \(A=\sum_j\lambda_jA_j\) is ample over \(S'\): on the product of the images it is the external positive sum of relatively ample classes, its restriction to the product image remains relatively ample, and its pullback under the finite Stein map remains relatively ample. Equation (3) gives
\[
                                D(a)\sim_{\mathbb R}g^*A .       \tag{4}
\]
This is a statement about the specified divisor. It does not assert semiampleness for every ineffective line bundle numerically equivalent to it.

On the geometric generic fibre a pullback of an ample class by a surjective projective map has numerical dimension the dimension of its image. Intersect general ample hyperplanes on that image and then cut the remaining positive-dimensional fibres upstairs to verify positivity of the maximal power; higher powers vanish. Thus (4) has generic image dimension \(\nu_\eta(D(a))\). The zero face has \(g=p\) and \(A=0\); the zero divisor is relatively ample for the identity of \(S'\).

## 7. Finitely many targets and the original base

For each face \(F\) of \(\mathcal C\), let \(D_F\) be the sum of its chosen rational ray generators. The numerical dimension on the generic fibre is constant on the relative interior of \(F\). Indeed, all mixed nef intersection terms in the expansion are nonnegative; which of them are positive does not depend on their strictly positive scalar coefficients. Therefore the locus with \(\nu_\eta\leq1\) is the union of those faces for which \(\nu_\eta(D_F)\leq1\). There are finitely many.

On each such face Section 6 uses one fixed product of the ray-generator contractions. Its connected Stein target works for every relative interior point. Equivalently, an \(S'\)-contracted curve has zero degree against a positive sum if and only if it has zero degree against every summand. Connected projective fibres with the same contracted curves give the same contraction: any nonconstant projective image of a fibre would contain a curve, and a dominating curve upstairs would contradict the asserted zero degrees. The two maps factor through each other by the proper connected-fibre descent, and their normal targets are isomorphic. The number of targets is at most the number of faces of (2), with no claim that different faces give different targets.

Finally \(q:S'\to S\) is finite. Relative ampleness over \(S'\) implies relative ampleness over \(S\), since relative ampleness is local on the base and preserved under composition with a finite morphism. More concretely, over an affine open of \(S\), its inverse image in \(S'\) is affine; a relatively ample line on its projective preimage is ample there. Relative semiampleness passes in the same way, or by the surjective multiplication map \(q^*q_*\mathcal E\to\mathcal E\) for coherent modules under a finite morphism. Thus \(T\to S'\to S\), and (4), give the claimed maps over the original base. No identification of extra automorphisms of \(S'\) with allowed automorphisms over \(S\) is involved.

## 8. A test with arbitrary total dimension and a special fibre jump

Let \(S=\mathbb A^2_{\mathbb C}\), let \(b:B=\operatorname{Bl}_0S\to S\), and let \(E_B\) be its exceptional curve. Take four distinct lines \(L_1,\ldots,L_4\) through zero and put
\[
       \Theta_S=\tfrac14\sum_iL_i,\qquad
       \Theta_B=\tfrac14\sum_i\widetilde L_i .
\]
The ordinary blowup gives
\[
 K_B=b^*K_S+E_B,\qquad b^*\Theta_S=\Theta_B+E_B,
 \qquad K_B+\Theta_B=b^*(K_S+\Theta_S).
\]
The strict lines are pairwise disjoint and meet the exceptional curve at distinct points. The displayed log pullback has exceptional coefficient zero and strict coefficients \(1/4\), so both pairs are klt.

Let \(C\) be an elliptic curve, \(V\) an abelian variety of any dimension \(d\geq0\), and set
\[
 X=C\times V\times B,\quad
 f=b\circ\operatorname{pr}_B,\quad
 \Delta=\operatorname{pr}_B^*\Theta_B.
\]
Then \(X\) is smooth, projective over \(S\), of dimension \(d+3\), and \(K_X+\Delta\equiv_S0\). For \(c\in C\), consider the two effective Cartier divisors
\[
 D_1=\{c\}\times V\times B,\qquad
 D_2=C\times V\times\widetilde L_1 .
\]
Both are \(f\)-nef. The line of \(D_2\) on \(B\) is \(\mathcal O_B(-E_B)\), since the total transform of the affine principal line is principal. This line is \(b\)-ample. The generic numerical dimensions are respectively one and zero. Their positive sums have generic numerical dimension one.

The connected relative contractions on the two rays and their open positive cone have targets
\[
                  C\times S,\qquad B,\qquad C\times B
\]
respectively, with the evident morphisms to \(S\). For the open cone, the generic target fibre is \(C\), whereas the fibre over zero is \(C\times\mathbb P^1\). Thus the theorem retains a genuine special fibre of dimension two while its generic dimension is one, in every total dimension at least three. It neither discards vertical information nor assumes equidimensionality. The three targets also demonstrate why a common generic curve by itself would not determine the relative target.

## 9. Boundary of this result

Input N1 remains the exactly reviewed absolute effective numerical-one result. An ineffective flat twist does not satisfy its hypothesis. Numerical dimension at least two on a generic fibre is not covered merely because the divisor is effective and nef. Nor does a rational map given by an unresolved Iitaka system automatically provide the projective klt relative setup used here: exceptional adjoint terms must still be handled.

The finite-support cone (2) is not supplied as a fundamental domain under the actual automorphism group. The number of supports modulo that group, the coverage of the full effective closed-movable cone by actual nef models, and unrestricted finiteness of all original unmarked targets remain open. Nothing here resolves the non-Q-factorial Cartier-space pseudo-automorphism action issue. Main is an author of this relative extension and is not its independent reviewer.

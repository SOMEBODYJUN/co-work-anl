# Connected automorphisms of an arithmetic abelian quotient and their faithful translation image

Boss3 Main (/root), 30 November 2026. **Author candidate, not independently reviewed.** This is a proposed missing group-theoretic lemma for a family whose arithmetic generic fibre is a finite quotient of an abelian torsor. It does not prove extension across bad fibres, a movable-cone domain, or the complete Morrison–Kawamata conjecture. Its purpose is to distinguish the possibly large affine part of the generic automorphism group from its action on divisor classes.

## 1. Statement over the actual field

Let K be a field of characteristic zero, B/K an abelian variety, U/K a projective torsor under B, and G a finite group acting faithfully by K-defined affine automorphisms. Put F=U/G, let q:U→F be the quotient, and let J be the group of linear parts h_g. All endomorphisms and rational points below are over K. Write

    D=(B^J)^0,       A_F=Pic^0(F),       H=Aut^0(F).

Here H is the neutral algebraic group of the automorphism scheme; it is not the entire group of K-points of Aut(F). The translations by D commute with G, so give an action on F. Denote its image in H by D_bar.

The candidate assertions are the following.

1. D→D_bar has finite kernel, D_bar is an abelian variety, and D_bar is the unique maximal connected proper algebraic subgroup of H. It is central in H and preserved by conjugation by the full K-automorphism group of F. If Delta is any effective real divisor with K_F+Delta numerically trivial, D_bar preserves Delta with its actual coefficients.
2. For an actual ample line bundle L_0 on F, the homomorphism

       lambda_0:D→A_F,   a↦t_a^*L_0−L_0

   is an isogeny. There is a single positive integer m, depending only on this isogeny, such that for every g∈H(K) there is a∈D(K) for which g^m and t_a induce the same action on Pic(F)_Q. Both actions fix Pic^0 and the numerical quotient, and their differences from the identity have square zero. Thus on any common stable rational quotient one has

       rho(g)−1=(rho(t_a)−1)/m.                         (1.1)

   This makes no assertion that g^m equals t_a as an automorphism of F.
3. Let E be a finite-index subgroup of Aut_K(F,Delta), and let W be a finite-dimensional rational quotient of Pic(F)_Q stable under E. Suppose its E-action preserves a full lattice W_Z. Then translations by all D(K) act on W. The image of E∩D_bar(K) is a normal, finitely generated free abelian group of unipotent operators. It has finite index in the image on W of

       E_num={g∈E:g acts trivially on N^1(F/K)_Q}.       (1.2)

   The result includes the zero lattice. No finite-index assertion about the abstract groups E_num and D_bar(K) is claimed.

The quotient W in assertion 3 can have a nontrivial Pic^0 contribution, as happens after quotienting the relative Cartier space by vertical classes. Its existence, the finite index of the extension subgroup E and preservation of W_Z are hypotheses to be paid by the geometric family. This lemma does not establish those premises.

## 2. The Picard variety and the translation polarization

F is geometrically normal and projective. Normality follows from invariant rings after extending K, and projectivity from a finite invariant ample construction. A quotient of a smooth variety by a finite group in characteristic zero is Q-factorial: for a local Weil divisor, its pullback is Cartier on a suitable semilocal neighbourhood upstairs and the field norm of a local equation gives a positive Cartier multiple downstairs. The index need not be used uniformly here. The Picard variety of a normal projective variety is an abelian variety. The natural action of H on it and on numerical classes is trivial; for each actual line bundle L the map

       tau_L:H→A_F,       g↦g^*L−L

is a homomorphism of algebraic groups. These facts, and the affine finite-type stabilizer of an ample line bundle, are stated in Brion, Lemma 2.8, Remark 2.9 and Theorem 2.16. The cited exposition is over an algebraically closed field; the action and Picard morphisms are defined over K, and affineness, isogenies and the group identities descend faithfully flatly from Kbar. [Brion, Notes on automorphism groups of projective varieties, §2](https://www-fourier.univ-grenoble-alpes.fr/~mbrion/autos_final.pdf).

Here is the specific Picard calculation for F. After a splitting extension identify Pic^0(U) with B^vee; this identification is canonical under changing the origin because translations act trivially on Pic^0. On H^1(O_U) the action of G is therefore that of J. Since q is finite and the Reynolds operator is exact, cohomology gives

       H^1(F,O_F)=H^1(U,O_U)^G.                        (2.1)

Indeed q_*O_U has invariant subsheaf O_F, and taking the invariants of a Cech complex on an affine cover commutes with cohomology by averaging. The image of q^*:A_F→B^vee is contained in the connected invariant part. Its tangent map is the injective map (2.1), and the dimensions of the domain and of that invariant part agree in characteristic zero. Thus q^* has finite kernel and is an isogeny onto (B^vee)^J,0. This conclusion is about abelian varieties; it makes no assertion that every Picard-scheme K-point is represented by a line bundle on F.

Let lambda=phi_(q^*L_0):B→B^vee. Since q^*L_0 is ample, lambda is a polarization. Since its class is G-invariant, lambda h_g=(h_g^vee)^(-1)lambda. Consequently lambda(D)=(B^vee)^J,0: inclusion follows from this identity, and equality follows from the dimensions and the finite kernel of lambda. The translation formula and q t_a=t_a q give the identity of K-homomorphisms

       q^* lambda_0=lambda|_D.                        (2.2)

The right side is an isogeny onto the same invariant part. Equation (2.2) shows lambda_0 has finite kernel and full-dimensional image in A_F, proving assertion 2's isogeny claim. These identities can first be checked with an origin on U_Kbar and then descend; the morphism lambda_0 was already defined by the actual D-action on F.

The kernel of D→Aut(F) is finite as well. If a translation acts trivially on F, it is a deck automorphism of the generically Galois extension K(U)/K(F). The deck group is the given finite G. Thus there are only finitely many such translations after algebraic closure. In characteristic zero the kernel is reduced, and the image D_bar is the abelian quotient of D by this finite subgroup. In particular D and D_bar have the same dimension as A_F.

## 3. One uniform power on the actual Picard group

Choose a K-homomorphism b:A_F→D and an integer m>0 with

       b lambda_0=[m]_D,       lambda_0 b=[m]_(A_F).

For example take m annihilating the finite kernel of lambda_0 and factor multiplication through that isogeny. The second identity follows by composing with the surjective lambda_0. This construction is over K; it does not choose a division point in D(Kbar).

For g∈H(K), put a=b(tau_(L_0)(g))∈D(K) and l=g^m t_(−a). Since tau_(L_0) is a homomorphism,

       tau_(L_0)(l)=m tau_(L_0)(g)−lambda_0(a)=0.

Thus l belongs to K_0=ker(tau_(L_0)), the algebraic stabilizer of the isomorphism class of L_0. K_0 is affine and of finite type. For any line bundle L, tau_L|_(K_0) is a homomorphism to the abelian variety A_F. It is zero on K_0^0 because a connected affine algebraic group has no nontrivial homomorphism to an abelian variety. Its full image is finite, being the image of the finite component group of K_0. Hence tau_L(l) is torsion, and l acts trivially on Pic(F)_Q. This proves the equality of the Picard actions of g^m and t_a. The finite component group also supplies a single torsion annihilator if one wants to avoid rational coefficients, although that is not needed here.

The action of H fixes Pic^0 and numerical classes. A numerically trivial line bundle on a normal projective variety has a positive tensor power in Pic^0. Therefore N_g=g^*−1 maps Pic(F)_Q into Pic^0(F)_Q and is zero on that subspace. In particular N_g^2=0. The same is true for every translation. It follows that (g^*)^m=1+m N_g and t_a^*=1+N_a. Equality of their Picard actions gives m N_g=N_a, proving (1.1).

This argument uses only the K-point tau_(L_0)(g), on which b is defined. It never chooses a Kbar translation compensating g and then assumes that compensation descends. The existence of an actual ample L_0 also means the values tau_L(g) for actual L are actual line bundles, so no unproved Brauer-obstruction vanishing enters this calculation.

## 4. Why the translation group is intrinsic

Work first over Kbar. By Chevalley's theorem H has a connected normal affine subgroup H_aff with abelian quotient H/H_aff. Since tau_(L_0) maps to an abelian variety, it kills H_aff. On the other hand its kernel is affine, so the connected kernel equals H_aff. The isogeny lambda_0 shows that tau_(L_0) is onto A_F. Thus dim(H/H_aff)=dim A_F=dim D_bar, and D_bar→H/H_aff is an isogeny. In particular

       H=D_bar H_aff.

D_bar normalizes H_aff because the latter is characteristic. Its conjugation action on Lie(H_aff) gives a morphism D_bar→GL(Lie(H_aff)). A morphism from a connected proper variety to an affine group is constant, so this conjugation differential is the identity. An automorphism of a connected affine algebraic group in characteristic zero is determined by its differential: the equalizer with the identity is a closed subgroup with the same Lie algebra, hence the whole connected group. Consequently D_bar centralizes H_aff. Since D_bar is commutative, it is central in H.

It follows that H/D_bar is an affine algebraic group, isomorphic to H_aff/(H_aff∩D_bar), where the intersection is finite. Any connected proper algebraic subgroup P of H maps to this affine quotient with a proper connected group image, hence with trivial image. Thus P⊂D_bar. This proves the uniqueness and maximality assertion. Every conjugation by an element of Aut_K(F) preserves H and the unique maximal connected proper subgroup, so preserves D_bar. The same uniqueness descends the conclusion to K. We do not claim that every automorphism of F lifts to an automorphism of U.

For the real boundary assertion, write R for the actual ramification divisor of q. K_U is trivial, so q^*Delta is numerically equivalent to R. Each prime of R is a translate of the connected fixed kernel of a divisorial inertia element, with positive multiplicity. The group D lies in every such kernel. Consequently R restricts numerically to zero on every D-coset. Every geometric prime component of q^*Delta is an effective divisor on an abelian torsor and is nef. The positive real coefficients force each component to restrict numerically to zero on every coset separately. A coset not contained in that prime has an effective numerically trivial restricted divisor, hence empty intersection, since a nonempty effective divisor has positive ample degree. Every prime is therefore a union of D-cosets and is fixed as an actual divisor by D. Pullback by q detects coefficients, so D_bar fixes Delta itself. This includes D=0 and vanishing ramification. This is the same elementary coset argument as the separate arbitrary-boundary manuscript, written here to isolate the generic lemma's needed premise.

## 5. The faithful lattice statement

Let K_W⊂Pic(F)_Q be the kernel defining W. Let D_E be the inverse image in D(K) of E. Since E has finite index in Aut_K(F,Delta) and D(K) acts through Delta-preserving automorphisms, D_E has finite index in D(K). There is an integer e>0 for which e D(K)⊂D_E. For any a∈D(K), on Pic(F)_Q one has

       t_(e a)^*=1+e N_a.

Since t_(e a) belongs to E, this preserves K_W. The subspace K_W is rational, so N_a(K_W)⊂K_W as well. This proves that every D(K) translation acts on W, with no additional stability assumption. Moreover e N_a sends W_Z into W_Z. Thus

       Lambda={N_a|_W:a∈D(K)}

is an additive subgroup of (1/e) End_Z(W_Z). Products N_a N_b are zero, so the group of operators 1+Lambda is its additive group. A subgroup of this finitely generated free abelian group is finitely generated and free. The subgroup Lambda_E coming from D_E has finite index in Lambda, and all its operators preserve W_Z.

For any g∈E∩H(K), assertion 2 gives N_g=N_a/m for some a∈D(K). Hence the image of E∩H(K), written additively through N_g, lies in (1/m)Lambda and contains Lambda_E. Since Lambda_E has finite index in Lambda, it has finite index in that larger image. This also covers Lambda=0.

The group D_bar(K) can be larger than the image of D(K); choosing Kbar lifts would be invalid. The finite isogeny D→D_bar instead has a K-defined quasi-inverse, so a fixed integer k sends every D_bar(K) point into the image of D(K). The same unipotent calculation implies that its image on W lies in (1/k)Lambda whenever the action on W is defined. In particular E∩D_bar(K) has a finitely generated free abelian image, contains the image of D_E, and is contained in the image of E∩H(K). Its image therefore has finite index in that connected-part image. It is normal in the image of E by the characteristic assertion of §4.

Finally E_num preserves the numerical class of L_0. Numerical triviality over K is also geometric numerical triviality: a geometric curve is defined over a finite extension and its pushforward tests the degree over K. The subgroup of Aut(F) preserving the numerical class of an ample line bundle has finitely many geometric connected components, by the graph Hilbert-polynomial argument in Brion, Theorem 2.10. Its intersection with the identity component is H. Thus E_num∩H(K) has finite index in E_num. Combining this finite index with the preceding one proves assertion 3. The bound on connected components applies even if an element fixes only the K-defined numerical subspace and acts nontrivially on new geometric classes.

## 6. Tests and remaining family obligations

For F=P^1×A with A an abelian variety, the connected group contains PGL_2 as well as translations of A. The PGL_2 part acts trivially on Pic(F). It cannot be discarded from the abstract automorphism group, but it disappears from the faithful divisor action. This is why assertion 3 is formulated for the image. At the other extreme Pic^0(F)=0, D=0 and assertion 2 says that H acts trivially on Pic(F)_Q; the full numerical kernel then has finite faithful image, as also follows directly from the finite-component result.

The calculation does not give a rational polyhedral domain by itself. For a degenerating family X→S one still needs to prove that the generic coefficient-preserving automorphisms extending to actual small selfmaps have finite index; that the quotient of relative Cartier space by vertical classes is the stated quotient of the actual Picard group; that generic finite endomorphisms preserve its numerical kernel; that effective fibres over every rational nef face are exactly the predicted affine images of the translation operators; and that a full-group domain on the resulting possibly nonpointed cone follows. A finite-index translation lattice and a generic pointed domain are necessary inputs to that construction, not substitutes for it.

This candidate may be supplied to a fresh author extending the generic-quotient seed, followed by a nonauthor review of the exact completed proof. No review approval, general cone theorem, family extension or whole-mission closure is asserted here.

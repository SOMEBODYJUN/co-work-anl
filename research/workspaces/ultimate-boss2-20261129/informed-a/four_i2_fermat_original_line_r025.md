# Simultaneous component specialization and all relative Fermat models

Author /root/boss2_ideas_r025, informed A025, original Boss2 RUN ultimate-boss2-20261129. New candidate for independent review. Throughout, the base map on the complex projective line B=ℙ¹ is the identity. All effectivity statements use finite nonnegative real sums.

## 1. The four-fibre example

Let S be the minimal smooth relatively minimal surface with section O of the elliptic curve over K=ℂ(t)

    y² = x³ + x² + (t⁴−1)x.                                      (1)

For r≥5 let σ be a section of O_B(r) with r distinct simple zeros, each at a smooth elliptic fibre. In the quotient projective bundle P_B(O_B^{r−1}⊕O_B(1)) let W be the hypersurface ∑u_j^r+σv^r=0 and let Z=S×_B W. Use p:Z→S, q:Z→W and H=q⁎O_W(1). The pair is (Z,0)/B. In particular this is a result in every specified dimension r over its original base.

**Theorem.** The actual simultaneous component action of the Mordell–Weil group is the eight-element even-weight subgroup of (ℤ/2)⁴. The narrow height lattice is D₄, the free height lattice is D₄∗ and the torsion is ℤ/2. With the four singular base points individually labelled and a=hyperplane coefficient, b=elliptic fibre degree, x_i=degree on the nonidentity component, the true relative Cartier lattice on Z is

    {(a,b,x) ∈ ℤ²⊕ℤ⁴ : ∑x_i is even}.                         (2)

The finite-real effective cone has a,b≥0 and arbitrary x. The nef and both moving cones have a,b≥0 and 0≤x_i≤b. The four-dimensional effective lineality is realized by actual vertical primes with both signs. Over B there are exactly 81 marked nonextracting weak maps, 17 unmarked weak-model types, 164 marked connected contractions of Z and 36 unmarked connected normal targets from all weak models. Every pseudo-automorphism of a weak model is regular. On every model the group, its true numerical image, its ordinary domains and its local and simultaneous Cartier indices are described below. The two unmarked types obtained by contracting one component in each of the four fibres are distinguished by the lattice of Cartier degrees on the generic elliptic factor: ℤ in one orbit and 2ℤ in the other.

Most of the proof also gives a formula for any rational elliptic surface having only I₂ among its reducible fibres. Working with this generality explains which parts of the calculation depend on the particular equation. The unrestricted conjecture in arbitrary absolute and relative settings remains open.

## 2. The minimal surface and the simultaneous homomorphism

Put d=t⁴−1. For (1), b₂=4, b₄=2d, b₆=0 and b₈=−d². Thus

    Δ=16(t⁴−1)²(5−4t⁴),                 c₄=16(4−3t⁴).

The factors are squarefree and coprime. At the four roots of d and the four roots of 5−4t⁴, c₄ is respectively 16 and 4. The multiplicative cases are four split I₂ and four I₁. A unit c₄ implies local minimality at these roots. At s=1/t put X=s²x and Y=s³y. The equation becomes Y²=X³+s²X²+(1−s⁴)X, with discriminant −64 at s=0. This is smooth. The other finite fibres have unit discriminant. The global minimal Weierstrass fundamental line is O_B(1). The canonical bundle formula gives K_S=−F for the fibre F, and R¹π∗O_S=O_B(−1) gives q(S)=0. A smooth surface with κ=−∞ and q=0 is rational. Equivalently this is the degree-one fundamental-line case of the rational elliptic surface criterion. The section T=(0,0) is a nonzero two-torsion point. At all four roots of d it passes through the Weierstrass node. Locally the surface tangent cone at (0,0,t_i) has quadratic equation y²−x²−d'(t_i)x(t−t_i)=0, of full rank. Its blowup resolves the ordinary double point. The direction of T has nonzero base coordinate, while the strict transform of the old fibre meets the exceptional conic in the two directions with zero base coordinate. Thus T meets the nonidentity component at each of the four fibres. These calculations use Tate's multiplicative criterion on a minimal model. [Tate, §§6–7](https://wstein.org/Tables/antwerp/tate/tate.pdf)

For a useful general calculation, suppose momentarily that S/B is any smooth relatively minimal rational elliptic surface with O, whose reducible fibres are m≥1 fibres C_{i0}+C_{i1} of type I₂, other fibres reduced irreducible. Write α_i=C_{i1}, with O on C_{i0}. The Picard lattice splits as ℤO⊕ℤF⊕Λ, where Λ=⟨O,F⟩^⊥ is E₈(−1). This follows from rank ten, unimodularity, the characteristic class K_S=−F and the signature. The α_i are pairwise orthogonal roots and R=⊕ℤα_i. Write R'=(R⊗ℚ)∩Λ. Since the pairing with every α_i is integral, each v∈R' has half-integral coordinates in the α_i. Define a binary linear code

    C = R'/R ⊂ (ℤ/2)^m,     c ↔ (1/2)∑ c_i α_i mod R.       (3)

The evenness of Λ forces each codeword weight to be divisible by four. Indeed the square of the half-sum is −wt(c)/2 modulo 2ℤ. Integrality of pairings between two lifts also gives C⊂C^⊥, with the usual binary dot product.

Restriction to the generic elliptic curve gives E(K)=Λ/R. Every degree-zero divisor there extends by closure, the section splits degree, and the kernel of generic restriction consists of vertical prime classes. Those classes are generated by F and R because C_{i0}=F−α_i. The torsion subgroup is exactly R'/R. For λ∈Λ, let P be the actual point determined by the restriction and the chosen origin. The vertical difference between λ and [P]−[O] changes the degree on α_i by an even integer. Each section meets one component once at a smooth point. Consequently the geometric specialization homomorphism is given by

    ε : E(K) → (ℤ/2)^m,       ε([λ])_i = λ·α_i mod 2.         (4)

The image of the *integral* degree map Λ→ℤ^m consists of exactly the v with v mod 2∈C^⊥. Necessity follows by evaluating λ on the half-sums (3). For sufficiency, the pairing prescribed by v defines an integer homomorphism R→ℤ. Precisely those congruences let it extend over R'. Since R' is primitive in the free abelian group Λ, every such homomorphism extends to Λ. Unimodularity represents it by an integral vector of Λ. This also proves that (4) has image G=C^⊥. Every vector of that image is therefore realized by a K-point. Its translation extends over B on the unique smooth relatively minimal surface, permuting the components by the prescribed bits. Modulo R, classes with all pairings even have unique representatives in M=Λ∩R^⊥: subtract the integral root multiples needed to annul the pairings. The narrow group is M. A nonzero torsion half-sum c maps to c itself in (4), so the narrow group contains no nonzero torsion. [Totaro, Lemma 6.2 and proof of Theorem 8.2](https://arxiv.org/pdf/0808.0695)

For (1) we have m=4, and T supplies the nonzero word of weight four. No other nonzero word is possible in (3). More explicitly, if λ_T is the elliptic component of the degree-zero lift [T]−[O], torsion puts it in R' and its four pairings are 1. Thus λ_T=−(α₁+α₂+α₃+α₄)/2. The primitive closure has index two over A₁⁴ and determinant four. Together with three of the four original roots the negative half-sum gives a D₄ simple system (its central node pairs positively with all three). Therefore

    C=⟨1111⟩,              G={g : ∑g_i=0 mod 2}.               (5)

The orthogonal complement M is D₄ with the positive height form. For the isometry type one can apply Oguiso–Shioda's Main Theorem, table No. 13: the input root lattice is A₁⁴ and the independently proved torsion order is two. Their distinct row No. 14 has torsion order one. The positivity convention reverses the surface intersection form. Projection of unimodular Λ perpendicular to the primitive M identifies its image with M∗, with kernel R'. This is the usual orthogonal-projection description of the height pairing. In particular E(K) as an abstract group is ℤ⁴⊕ℤ/2, its free height quotient is D₄∗, and the index of the narrow subgroup in the whole group is eight. The explicit image (5) in the four labelled fibres is additional to the abstract table. [Oguiso–Shioda, Main Theorem, rows 13–14](https://doi.org/10.14992/00009974) · [Schütt–Shioda, §§11.5–11.8](https://arxiv.org/pdf/0907.0298)

Here is also a direct section check, independent of the lower bound from unimodularity. Label the points (1,i,−1,−i). Let g=(t−1)(t−i) and h=(t+1)(t+i), so gh=t⁴−1. Put x=Ag for a nonzero complex constant A. The equation asks for

    y² = A g² Q(t),                    Q=A²g+A+h.
    disc_t(Q)=−2i(A⁴+6A²+1)−4A(A²+1).

Choose any root of the displayed quartic. Its constant term is nonzero and its values at A=±i are nonzero. Thus Q has degree two with zero discriminant, and A Q(t)=(lt+n)² for some complex l,n. Taking y=g(lt+n) gives a genuine polynomial section of (1). It passes through the node exactly at {1,i}. Replacing t by −it in both coordinates yields another K-section on the same equation, with nodes at {i,−1}. Here the substitution only constructs new rational functions: the translations subsequently used fix B pointwise. Their two binary words and 1111 are independent, so actual sections already generate the eight allowed patterns. The admissible check is exact, with no approximation to the algebraic constants.

## 3. True relative Cartier lattice and finite effective boundaries

Retain the general m-fibre assumptions and any σ as in §1, disjoint from all singular elliptic fibres. The total spaces W and Z are smooth. Over an elliptic singular fibre the map W→B is smooth. At a cone vertex of W the simple σ-zero gives a nonzero base derivative, and S→B is smooth there. Adjunction gives K_W=w⁎O_B(−1) and K_Z∼0. The fibres of p over the surface are integral Fermat hypersurfaces, with the special integral cones at the zeros. Restriction to the arithmetic generic p-fibre gives its Picard group ℤO(1) by hyperplane Lefschetz since r−2≥3. An integral divisor on the smooth Z then differs from a multiple of H by a vertical divisor, modulo a principal divisor. There is a unique multiplicity-one inverse-image prime for each surface prime and none over codimension two, by flatness and the integral fibres. A function with no horizontal divisor is constant on the proper geometrically integral generic p-fibre and hence belongs to ℂ(S). This gives Pic(Z)=p⁎Pic(S)⊕ℤH, also an absolute numerical splitting by the fixed v=0 section of p and a curve of positive hyperplane degree in a p-fibre. The absolute rank is eleven. [Grothendieck, SGA 2, XII, Corollaire 3.7](https://arxiv.org/pdf/math/0511279)

Write an integral line as p⁎D+aH, with D=bO+λ+kF, and put x_i=D·C_{i1}. Its degrees on the two components at t_i are b−x_i and x_i. The true relative image is

    N¹(Z/B)_ℤ = {(a,b,x)∈ℤ^{m+2}: x mod 2∈G}.
    ker(N¹(Z)→N¹(Z/B)) = p⁎(ℝF ⊕ M_ℝ).                       (6)

Indeed for any irreducible vertical curve Γ the intersection is D·p∗Γ+aH_W·q∗Γ. Its nonconstant elliptic projection is a positive multiple of F away from the special fibres, or of one actual component at one special fibre. The positive hyperplane-degree test comes from any curve on W_t at fixed surface point. The slices C_{ij}×{y} and a smooth elliptic fibre at a fixed point of its Fermat fibre test every indicated degree. Surjectivity onto the specified integral lattice follows from the preceding integral degree calculation for Λ, independently of the O and H directions. For (1) this gives (2), real dimension six, and absolute kernel of rank five. Quotienting the absolute Cartier space only by base pullbacks would give dimension ten.

The relative cones are given exactly by

    Eff  = {a,b≥0,  x∈ℝ^m},
    Mov = closedMov = Nef = {a,b≥0,  0≤x_i≤b for each i}.     (7)

For an effective line, generic restriction to E×_K W_η has nonzero section. The Künneth tensor product bounds both generic degrees below by zero. Conversely p⁎O and H are effective and carry b=1 and a=1, respectively. At t_i the effective Cartier prime p⁎C_{i1} has x_i=−2 and b=0, and its companion p⁎C_{i0} has x_i=2, with all other x zero. Finite real linear combinations with nonnegative coefficients give every x in (7). Relative nefness follows from the curve tests in (6). For a movable complete system, the curves C_{ij}×{y} sweep the prime p⁎C_{ij}. A member avoiding that prime meets a general such slice nonnegatively, forcing both of its component degrees ≥0. Generic effectivity gives a≥0. Conversely the cone in the last display is generated by H and the finitely many rays of the unit cube at a=0,b=1. Every cube vertex has an integral class at b=2, obtained from 2O−∑_{i:x_i=2}C_{i1}. It has positive generic degree and is π-nef and π-big. Since K_S∼−F, relative base point freeness gives a relatively generated multiple. After twisting by a base line it is effective and moving with the indicated numerical class. The hypersurface hyperplane is relatively generated. Thus all real points already belong to the finite moving cone and to the finite-real effective cone. These arguments include their faces.

For an individual relatively nef line with b>0 the same theorem applies to the particular surface line D. Tensoring pullbacks with aH gives relative semiampleness. At b=0, all x_i vanish and λ∈M. If λ≠0, its image in E(K) is nonzero nontorsion by the injective narrow lattice calculation. Every positive multiple of p⁎D+aH has zero generic sections for any a≥0. If λ=0, the line is aH+f⁎O_B(k), relatively generated. In particular the nonzero elliptic torsion in (1) creates no torsion exception on this relatively nef degree-zero face.

## 4. Simultaneous contractions and their Weil indices

Encode a choice by a word v∈{*,0,1}^m. At a star contract neither component. At j∈J={i:v_i≠*} contract C_{j,v_j}. Put I=[m]∖J and δ_j=1 if v_j=0, δ_j=0 if v_j=1. The face for this contraction has x_j=δ_j b. Every word can be realized projectively, including when its full choice of labels violates every global section pattern. Choose b=4 and set x_i=2 on stars, x_j=4δ_j on J. The integral line

    D_v = 4O − ∑ (x_i/2) C_{i1}                               (8)

has precisely the required component degrees and positive generic degree. It is relatively nef and big, hence some power gives a generated complete system. Take its connected contraction c_v:S→S_v over B. The target is normal, the generic morphism is an isomorphism, and the exceptional curves are exactly the prescribed disjoint curves of square −2. No weak-marking quotient by the Mordell–Weil group was used to construct (8). In particular this construction realizes all 2^m corner choices even when (4) is far from surjective.

Put Z_v=S_v×_B W and h_v=c_v×_B1. Each contracted point on S_v is an A₁ singularity. For the nonidentity component the minimal Weierstrass contraction gives the familiar local equation UV=t² near the special point (t now denotes a local parameter). More explicitly, the nearby Hessian at the node of the cubic is nondegenerate in the two fibre variables. Splitting these two square terms leaves the critical value of the cubic, of order two by the discriminant and the distinct third root. Local roots of units give the equation. The morphism determined by (8) has this same local contraction, by equality of its contracted curves after restriction to an open of B containing just the chosen special point. For contraction of the identity component use an actual section meeting the other component **at this one fibre**. Such a section exists: the root α_i is primitive in unimodular Λ, so the projection of (4) on this coordinate is onto. Its translation identifies the two local contractions after discarding the other special points. This local identification needs no global independent interchange at different fibres.

The exceptional sets of h_v are precisely P_j=p⁎C_{j,v_j} for j∈J. Its fibres over the associated strata are C_{j,v_j}×{y}. The map to S_v is smooth there, and the product agrees elsewhere with the smooth part of Z. Thus Z_v is normal and projective over B, with a transverse A₁ along each of the disjoint smooth strata {c_v(C_{j,v_j})}×W_{t_j}. The birational map h_v has connected fibres. The nowhere-zero volume form on Z has zero divisor on every retained prime of Z_v. It defines Cartier canonical divisor zero there, and h_v is crepant. Discrepancies on any higher resolution are those of a smooth source with this form, hence nonnegative. All the Z_v are canonical weak models. The surface contraction is also crepant, since K_S∼−F comes from the base and the exceptional resolution curves have discrepancy zero.

We record the integral descent that controls both the singular points and the target lattices. For h=h_v (likewise c_v), any integral line L on the smooth source numerically trivial on the h-fibres descends as a line on the target. Indeed L and L−K_Z are relatively nef over h and the latter is relatively big because h is birational. The klt relative base point free theorem gives h-generation of kL for **every** sufficiently large k. The resulting section morphism is constant on every h-fibre by degree zero on its curves. Its reduced image in the projective bundle over the target is proper and quasi-finite over the target, birational and hence isomorphic by normality. Pulling back O(1) proves descent of kL. Two consecutive k prove integral descent of L. This proof works after restriction to a base open containing any specified subset of the contracted strata. For c_v use K_S pulled back from B. [Fujino, Corollary 1.2](https://www.math.kyoto-u.ac.jp/~fujino/on-ql-schemes4.pdf)

For any integral Weil divisor A on Z_v let D be its Cartier strict transform on Z. Put d_j=D·(C_{j,v_j}×{y}), independent of y by (6). Then

    2D+∑_{j∈J}d_j P_j   is pulled back from Z_v.               (9)

It has degree zero on every exceptional curve since P_j has degree −2 on its own slices and zero on the others. The descent just proved applies, and pushforward gives that 2A is Cartier. If d_j is even, use the integral correction (d_j/2)P_j on the base open removing the other strata. If d_j is odd, an integral Cartier pullback near any point of that stratum would differ there from the strict transform by an integral exceptional multiple and would have zero degree on its exceptional fibre. This would require d_j−2k=0. This proves the exact local criterion at every point. Any local Weil divisor class may be tested by taking closures of its prime components. Each stratum has a divisor of exact index two, using the image of a surface section meeting the chosen exceptional curve and its pullback upstairs. On the four-fibre example use O or T as appropriate. Thus no quotient-model Cartier ambiguity is left.

More precisely the simultaneous defect is

    Cl(Z_v)/Pic(Z_v) ≅ pr_J(G)+⟨δ⟩ ⊂ (ℤ/2)^J,                 (10)

with the identical result on S_v. Indeed smooth-source divisor classes push surjectively to the Weil class group. The parities of the strict transform degrees are unchanged by adding exceptional divisors and principal divisors. Their vanishing is equivalent to integral Cartier descent by applying the correction in (9) divided by two when all entries are even. All original degree vectors arise by (6). At a contracted spot the special degree is x_j or b−x_j, so its parity word is pr_J(x)+bδ. This proves the image and kernel in (10). Each individual local index divides two regardless of the number of fibres contracted.

Pullback identifies the *integral* relative Cartier lattice of Z_v with (6) subject to x_j=δ_j b on J. Necessity follows by fibres, sufficiency by integral descent of actual representatives. Numerical injectivity downstairs follows by lifting any contracted-over-B curve via projective slicing to a dominating curve upstairs. Real dimension is m+2−|J|. For (1) the integral relation in the free coordinates becomes

    ∑_{i∈I} x_i + b∑_{j∈J}δ_j ≡ 0 mod 2.                     (11)

On the surface omit a. For all four contracted, even δ admits every generic Cartier fibre degree, while odd δ permits precisely the even degrees. Formula (10) also distinguishes the two: all four even-parity defect patterns form the image of order eight in the former case, and all sixteen defect patterns occur in the latter. For any proper J all its defect patterns occur. In particular an actual section on the generic elliptic curve need not extend to a Cartier section divisor on the partial Weierstrass model. The generic curve and the minimal smooth surface are the same for both choices.

## 5. Exhaustion of weak markings and normal connected contractions

Let φ:Z⇢Y be any birational map over B to a normal projective-over-B variety, extracting no divisors. On a common resolution α:V→Z, β:V→Y set L=α∗β⁎A for a relatively very ample Cartier divisor A on Y. Twisting by a base line allows global very ampleness. For all opens U⊂B and all k≥0 there is the exact identity inside the common rational function field

    H⁰(Z_U,kL)=H⁰(Y_U,kA),                                    (12)

with the usual compatible multiplication. One inclusion follows by pulling effective Cartier sections to V_U and pushing to Z_U. Conversely every prime valuation on Y_U arises on Z_U with the same coefficients on the two divisors by nonextraction. Normality gives the other inclusion. A target hyperplane avoiding the centre of a given source prime produces a source member avoiding that prime, even if it is contracted by φ. Hence L moves in codimension one. By (7) its a and both degrees at each elliptic component are nonnegative.

The generic Hilbert polynomial of A has degree r−1 and positive leading coefficient. On E×_K W_η the generic spaces of L are exterior tensor products. If a=0 they grow at most linearly, and if b=0 the elliptic factor has dimension at most one and the other factor grows in degree at most r−2. Thus a,b>0. The *specific* L has a relatively generated power by §3. Relative Proj of (12) identifies its section map with φ on the common dense open, and thus gives the marked morphism as a genuine connected contraction. At every special fibre both component degrees have sum b>0, so at most one vanishes. A zero-degree vertical curve must project to a point of W since a>0 and all summands are nonnegative. Its elliptic projection must be one of these zero-degree components. This is exactly the contracted-curve set of a single h_v.

For clarity, two connected projective maps from a projective source over B with normal targets and the same contracted curves determine each other. On any irreducible component of a fibre of the first, variation of the second would give a curve mapping to a curve by projective slicing. Hence the second is constant componentwise and, by connectedness, on the whole fibre. Apply this in both directions. The reduced image of their joint map is proper quasi-finite over each target. Each projection is birational, since in characteristic zero a finite map with singleton geometric fibres cannot have generic degree exceeding one. Normality gives the claimed unique over-B target isomorphism. This proves from (12) that the h_v are precisely all marked nonextracting maps, including any target initially allowed to be nonfactorial. They are all crepant, and distinct v have different omitted prime sets. In the stricter convention of a log minimal marking requiring a discrepancy increase on every contracted source divisor only the identity survives; the other markings computed here are weak.

Starting from Z_v, any nonextracting marking composes with h_v to a nonextracting marking of Z. No valuation already omitted by h_v may reappear as a prime. Thus every such composite must be h_u with u extending v, leaving all previous choices unchanged. Conversely every extension descends because its connected morphism is constant on h_v-fibres, with factorization justified by the same proper graph argument. The induced birational morphism is crepant and surjective. It follows in particular that every pseudo-automorphism of Z_v is regular: a proper extension would also contract the image of a retained source prime, which a pseudo-isomorphism cannot do. This exhaustion treats all weak models even when several disjoint singular strata are already present.

For an arbitrary normal connected target T of Z, pull back an ample polarization over B. Its zero curves determine the connected map, and (7) applies. All possibilities are as follows.

| Hyperplane degree | Generic elliptic degree | Marked map |
| --- | --- | --- |
| a>0 | b>0 | h_v: Z→Z_v |
| a=0 | b>0 | c_v p: Z→S_v |
| a>0 | b=0 | q: Z→W |
| a=0 | b=0 | f: Z→B |

In the first two rows v is the entire word of zero component degrees, with positive degrees on every star. For a=0, a curve is killed when p is constant on it or its image is a contracted surface component. For b=0 every elliptic direction has degree zero. These checks apply to all curves on the reducible and the coefficient-zero fibres. The displayed maps have connected fibres by construction. The hyperplane factor and base rows are unique. From Z_v the same table is obtained by restricting the first two rows to extensions u of v, by the factorization argument. From a fixed v there are 3^{m−|J|} marked weak maps and 2·3^{m−|J|}+2 marked connected maps. In particular for (1) the numbers from the marked smooth source are 81 and 164.

## 6. Full over-base group, isomorphism types and ordinary domains

Write F_r=(μ_r^r/μ_r)⋊Sym_{r−1}. This is Aut(W/B). Indeed the generic frame gives the diagonal form (1,…,1,s) over K. The class of s in Kˣ/(Kˣ)ʳ is nontrivial by any simple zero. The ample hyperplane generator is intrinsic by Lefschetz and its section space recovers the given projective embedding. The reduced Hessian determinant locus of the defining form is the union of the r coordinate hyperplanes. Hence every arithmetic generic automorphism is monomial. A permutation must send some ordinary coefficient to another, so the scalar multiplying the defining polynomial is an rth power modulo K*^r. The distinguished coefficient therefore stays fixed and all diagonal ratios belong to the constant μ_r. All these matrices and the ordinary-coordinate permutations extend on the bundle. A regular map is determined on the generic fibre. A nonextracting birational self-map of W is also regular: the relative numerical space is the hyperplane ray (apply the generic Lefschetz and vertical-divisor calculation over B, whose fibres are integral). A target ample pull-push has positive generic coefficient by (12) on W and generic bigness. Its line is relatively ample by fibrewise numerical invariance of ampleness. Relative Proj yields an isomorphism.

A multiplicative fibre implies a pole of the j-invariant. Over K an origin-preserving automorphism is therefore 1 or −1. Uniqueness of the relatively minimal regular surface extends every K-automorphism of E to S/B, so Aut(S/B)=E(K)⋊{±1}. Inversion acts trivially on each order-two component group and translations act by (4). An isomorphism of two contracted surfaces over B lifts uniquely to their minimal resolutions, both S, and matches exactly the exceptional curves. In the other direction a surface automorphism carrying those curves to each other descends by the contracted-fibre criterion. It follows that S_v≅S_u over B exactly when J_v=J_u and the change of labels on this subset belongs to pr_J(G).

The product has no extra factor-dependent automorphisms. Suppose Z_v≅Z_u over B. The images of the singular loci on the base determine J_v=J_u, since W is smooth over the contracted fibres and Z is smooth everywhere else. On composing with h_v, the two projections from Z_u give connected maps from Z to S_u and to W. Dimensions 2 and r−1≥4 distinguish the two rows of the table. The former map factors through S_w for a word w extending v. A surface isomorphism S_w≅S_u forces its singular base set to equal J_u, so w=v. The latter map is q up to a W-automorphism. Hence every isomorphism is a product of the two factor isomorphisms. Conversely such a product always works. This includes smooth J empty. In particular the full group on each weak model is

    PsAut(Z_v/B)=Aut(Z_v/B)=(ker(pr_J∘ε)⋊{±1}) × F_r.          (13)

On S_v the group is the first factor, and surface pseudo-isomorphisms are regular. Equivalently one may apply the surface version of (12) and the positive degree criterion, obtaining exactly the extensions c_u even from singular S_v. In (13) translations fixing the prescribed choices must fix each label since the base is pointwise fixed. Their faithful numerical action on the surviving coordinates is precisely

    G_I={g∈G:g_j=0 on J},       x_i ↔ b−x_i when g_i=1.         (14)

It fixes a,b. These sign changes are faithful on the stated real coordinates of the surviving fibres. Every other factor in (13) acts trivially on them. For (1), the index of the translation stabilizer in E(K) is 2^{min(|J|,3)}, and the faithful numerical group has order 2^{max(|I|−1,0)}. When J is nonempty the nonzero torsion translation lies outside the stabilizer. The narrow subgroup on a fully contracted model has rank four and index eight.

For general m the number of unmarked weak models is therefore

    N = ∑_{J⊂[m]} 2^{|J|}/|pr_J(G)|
      = ∑_{J⊂[m]} 2^{dim{c∈C:supp(c)⊂J}},                     (15)

where both sums include the empty and full subsets. The second equality follows by annihilating pr_J(G) in the binary coordinates on J and extending a word by zeros outside J. Since the two factor dimensions r and 2 and the remaining dimensions r−1 and 1 are all different, the unmarked connected count is 2N+2. This count classifies normal targets from all weak models, because every further connected contraction composes with its original h_v and all the listed targets already occur from the smooth source.

In (1) projection of the even code onto every proper subset is surjective: choose the last unprescribed bit to prescribe the total parity. At J=[4] there are two orbits. In the following table the third column already includes the choice of the subset J, since the four base points cannot permute.

| Number of contracted fibres | Marked weak maps | Unmarked weak types |
| ---: | ---: | ---: |
| 0 | 1 | 1 |
| 1 | 8 | 4 |
| 2 | 24 | 6 |
| 3 | 32 | 4 |
| 4 | 16 | 2 |
| Total | 81 | 17 |

The connected-target total is 2·17+2=36. As a separate count on words, the identity fixes 81, each of the six weight-two elements fixes 9, and the weight-four element fixes 1, giving (81+54+1)/8=17. The generic Cartier degree distinction (11) independently separates the two full-contraction orbits.

On Z_v the real effective cone is the slice of the first cone of (7) by x_j=δ_j b and the moving and nef cones equal the corresponding slice of its second cone. For effectivity, necessity holds by pullback of effective Cartier divisors. Conversely take any finite effective real representative of the desired pullback class from §3 and push it to Z_v. Its prime components become effective rational Cartier classes by (9). The pullback of this pushdown differs from the representative only in the exceptional primes. Each exceptional degree is zero on the whole real class, and the exceptional intersection matrix on slices is diagonal with entries −2, so this difference vanishes numerically (indeed its coefficients vanish). For nefness, lifting curves proves the pullback test in both directions. Each vertex at b=2 has its integral semiample representative from §3 with the prescribed zero degrees, so it descends by §4. Relative generation descends across a connected contraction by the projection formula and surjectivity. A base twist makes its sections global if wanted. The ray H descends from W. Conversely every relatively moving system downstairs is nonnegative on surviving swept component slices and on the generic curves by the same avoid-a-prime argument. This proves equality for finite-real moving classes and for the closed effective intersections. On S_v omit the hyperplane coordinate. W/B has one generated ray, and B/B the zero space.

Finally put z_i=2x_i−b on the surviving set I. In the nef cone impose

    ∑_{i:g_i=1} z_i ≥ 0       for each nonzero g∈G_I.            (16)

This is an ordinary rational polyhedral fundamental domain for both A and B. Select an orbit point maximizing ∑z_i over the finite sign-change group. The maximizing condition is exactly (16), so every point including the boundary is covered. Each nonzero group element yields a nonzero linear functional and the inequalities can all hold strictly at a common interior point, for instance 0<z_i<b. They therefore hold strictly throughout the interior of the domain. A point there cannot be in any nonidentity *closed* translate, by comparing the same orbit sums. The faithful action and trivial stabilizer are explicit. For (1) the group on I has the even sign changes there. One may equivalently use just z_i+z_j≥0 for every pair of surviving indices, since each even support partitions into pairs. With at most one surviving index no additional inequality occurs. The same construction applies to the surface targets, with trivial actions on the W/B ray and B/B. Each of these nef or moving cones has rational semiample numerical generators, so the rational-hull versions agree with their specified effective nef and moving intersections.

## 7. Scope and a further test

The relative classification above proves more than an abstract finite quotient: its congruence (2), full group (13), Cartier defect (10) and two distinct full contractions depend on the integral interaction of four fibres over the fixed original line. General formula (15) applies to rational elliptic surfaces with only two-component multiplicative reducible fibres and a section. The original arbitrary-dimensional absolute and relative MKC-ULTIMATE A/B/C, mixed Kodaira configurations with larger component groups, and arbitrary nonfactorial varieties remain separate problems.

A concrete next relative test uses the full-two-torsion surface y²=x(x−(t²−1))(x−(2t²+t+2)). Its discriminant is 16 times the square of the product of those two quadratics and their difference. The three quadratics have six distinct roots and nonzero leading coefficients, so the expected multiplicative family is I₂⁶ with smooth infinity. Determine the three nonzero torsion words and the stabilizer actions on its partial and full contractions by (3), (10) and (15), verifying the actual labelled components on the Weierstrass resolution. An extension beyond binary choices would require the local class-group characters and chain contractions of an I₃, including the action of elliptic inversion.

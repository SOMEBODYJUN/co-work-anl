# Main R031 — a fixed effective ray, signed algebras, and every rational surface base

Author /root, Boss2 Main, original RUN ultimate-boss2-20261129. Candidate awaiting a serious different-author review of this exact version. The argument below is independent of the new unreviewed extensions R029 and R030. It uses the already independently reviewed R024 construction, R026 divisor calculation, and R028 all-weak-model criterion. The unrestricted absolute and relative MKC-ULTIMATE A/B/C remains OPEN.

## 1. The precise result and the change of method

Let S be a smooth projective rational surface over C, let Δ be an effective rational divisor, and suppose that (S,Δ) is klt and K_S+Δ is numerically trivial. Put L=−K_S. Thus L is an integral line class, L is Q-linearly equivalent to Δ, and L is nonzero in N¹(S). No semiampleness of L, elliptic fibration, section, Halphen index, or restriction on its Iitaka dimension is assumed.

For every finite list of actual effective integral divisors E₁,…,E_s on S, consider the complete signed algebra

\[
 B(E_\bullet;L)=
 \bigoplus_{\boldsymbol n\in\mathbb N^s,\ k\in\mathbb Z}
 H^0\!\left(S,\sum_i n_iE_i+kL\right).
 \tag{1}
\]

The claims are:

1. The actual real parameter cone
   \(\{(n,k):n_i\ge0,\ \sum n_i[E_i]+k[L]\in\operatorname{Eff}(S)\}\)
   is rational polyhedral. Here Eff is the original cone of finite positive real sums of actual effective Cartier classes. It is not silently closed.
2. The entire algebra (1), including all signed integral degrees and any holes in its section support, is finitely generated.
3. Choose r≥5 with rΔ integral and r(K_S+Δ) linearly trivial, and choose σ∈H⁰(S,rL) with div(σ)=rΔ. The Fermat variety

\[
 Z=\{u_1^r+\cdots+u_{r-1}^r+\sigma v^r=0\}
 \subset\mathbb P_S(\mathcal O^{r-1}\oplus\mathcal O(L))
 \tag{2}
\]

is locally factorial, projective, Gorenstein canonical, of dimension r, with K_Z linearly trivial and Pic(Z)_Q=N¹(Z)_Q. Every finite effective multisection algebra on Z is finitely generated. Its entire effective closed movable cone has a rational polyhedral orbit cover under actual automorphisms lifting Aut(S,Δ).
4. Consequently the absolute conclusions of Main R028 apply: ordinary Cartier A on every original nonextracting weak model and every normal connected contraction target; ordinary Cartier B on every Q-factorial weak model; intrinsic Weil B on a non-Q-factorial weak model; and both unmarked finiteness conclusions C. No literal strict-transform action on a nonfactorial Cartier space is supplied.

The new step is a convex-cone lemma. The surface nef-cone theorem, by duality, supplies an effective-cone cover for the actual boundary-preserving group. That group fixes the anticanonical class. Siegel finiteness then controls subtraction of arbitrary positive multiples of this fixed class from any fixed finite list of effective inputs. This avoids a separate enumeration of negative curves for each anticanonical Iitaka dimension.

## 2. Finite translates meeting in the open cone

Let V_Q be a finite-dimensional rational vector space with a full lattice Λ, let C⊂V_R be an open convex cone whose closure is strictly convex and has nonempty interior, and set

\[
 C^+=\operatorname{cone}\bigl(\overline C\cap V_\mathbb Q\bigr).
\]

Let Γ⊂GL(Λ) preserve C. The action here is already the faithful numerical image. We use Looijenga's Siegel property, Theorem 3.8: for rational polyhedral cones P,Q in C⁺, the set of γ with γ relint(P) meeting relint(Q) is a finite union of cosets of the subgroup fixing pointwise the smallest face of C⁺ containing relint(P). [Looijenga, *Convex cones of finite type*, Theorem 3.8](https://arxiv.org/pdf/0908.0165)

**Lemma 2.1.** For any two rational polyhedral cones P,Q⊂C⁺, the set

\[
 \{\gamma\in\Gamma:\gamma P\cap Q\cap C\ne\varnothing\}
 \tag{3}
\]

is finite.

To prove this, take x in one of these intersections. There are unique faces F of P and G of Q for which x belongs to γ relint(F) and relint(G). Both of these relative interiors meet C, so the smallest ambient face of C⁺ containing either is the entire C⁺. Its pointwise stabilizer in the linear group Γ is the identity: C contains an open set spanning V_R. The stronger, coset form of Theorem 3.8 applied to F,G therefore gives only finitely many such γ for this ordered pair of faces. P and Q have finitely many faces. Their finite union gives (3). This proves finiteness of the group elements themselves, not merely finiteness of their intersection sets. Intersections lying wholly on the boundary are deliberately excluded from (3).

## 3. Subtraction along a fixed effective direction

Assume in addition that there is a rational polyhedral Π⊂C⁺ with ΓΠ=C⁺. Let e∈C⁺∩V_Q be fixed by every element of Γ. For a fixed finite set d₁,…,d_s∈C⁺∩V_Q define

\[
 K_-=
 \left\{(n,t)\in\mathbb R_{\ge0}^{s+1}:
          \sum n_i d_i-te\in C^+\right\}.
 \tag{4}
\]

**Theorem 3.1.** K_- is a rational polyhedral cone. The full signed version

\[
 K=\left\{(n,k)\in\mathbb R_{\ge0}^s\times\mathbb R:
                  \sum n_i d_i+ke\in C^+\right\}
 \tag{5}
\]

is rational polyhedral as well. The conclusion includes the nonbig, irrational real boundary points of the parameter cone.

Choose a rational a∈C and put

\[
 \Sigma=\operatorname{cone}(d_1,\ldots,d_s,e,a),\qquad
 \Pi'=\Pi+\mathbb R_{\ge0}e.
\]

These are rational polyhedral cones in C⁺. Lemma 2.1 gives a fixed finite set G₀ of all γ with γΠ′∩Σ∩C nonempty. Consider any (n,t) in (4), and write d=Σn_i d_i−te. For every ε>0, d+εa lies in C. Choose γ_ε with d+εa∈γ_εΠ. Since γ_ε fixes e,

\[
 \sum n_i d_i+\epsilon a
       =(d+\epsilon a)+te
       \in\gamma_\epsilon\Pi'\cap\Sigma\cap C.
 \tag{6}
\]

Thus γ_ε belongs to G₀, independently of n,t,ε. Along a sequence ε→0 choose one γ recurring infinitely often. The cone γΠ is closed, so d∈γΠ. Conversely every γΠ is contained in C⁺. Therefore

\[
 K_-=
 \bigcup_{\gamma\in G_0}
 \left(\mathbb R_{\ge0}^{s+1}
  \cap\{(n,t):\sum n_i d_i-te\in\gamma\Pi\}\right).
 \tag{7}
\]

Each set on the right is rational polyhedral. The set on the left is convex and conic because C⁺ is. A finite union of rational polyhedral cones which is convex and conic is the cone generated by the union of their finite rational generating sets. Hence it is itself rational polyhedral and closed. This proves (4) without replacing C⁺ by its closure. Indeed the limiting step stayed inside finitely many closed cones already contained in C⁺.

For (5), its k≥0 part is the whole corresponding orthant, since all d_i and e belong to C⁺. Its k≤0 part is the linear image of (4). These two rational polyhedral cones have a convex conic union, giving the claim.

There is an identical finite-direction version: replace te by Σt_j e_j where finitely many rational e_j∈C⁺ are fixed pointwise by Γ; take Π′=Π+cone(e_j) and include those e_j in Σ. Positive and negative parts of signed parameters, followed by a rational linear projection, give the same conclusion. Only the single anticanonical direction is used below. A direction merely preserved up to an infinite orbit does not satisfy this proof.

## 4. The actual effective cone of a rational klt Calabi–Yau surface

For our smooth rational S, Pic(S) is a finite-rank free group and Pic(S)_Q=N¹(S)_Q. An effective nonzero rational boundary numerically equivalent to −K_S is consequently Q-linearly equivalent to it. The boundary cannot be zero: the canonical class of a smooth projective rational surface is not numerically trivial. Thus some positive multiple of L is an actual nonzero effective divisor.

Every rational nef class is effective after clearing its denominator. Here is the elementary numerical calculation for an integral nef line P. Riemann–Roch and rationality give

\[
 \chi(P)=1+\tfrac12(P^2+P\cdot L)\ge1.
\]

An ample A has A·(K_S−P)<0, since a nonzero multiple of L is effective. Hence H²(P)=H⁰(K_S−P)=0 and h⁰(P)≥1. This is the argument of Totaro's Lemma 4.2.

If D is a rational pseudoeffective class, its surface Zariski decomposition D=P+N has rational coefficients: the finite negative intersection matrix determines N by rational linear equations, and P is rational nef. The preceding paragraph makes P Q-effective and N is Q-effective by definition. Because rational numerical and rational linear equivalence agree on S, D is Q-effective. Consequently

\[
 \operatorname{Eff}(S)
   =\operatorname{cone}\bigl(\overline{\operatorname{Eff}}(S)
                                  \cap N^1(S)_\mathbb Q\bigr),
 \qquad
 \operatorname{Nef}(S)\cap\operatorname{Eff}(S)
   =\operatorname{Nef}(S)^+.
 \tag{8}
\]

For the second equality, the inclusion from right to left follows from rational nef effectivity. The reverse inclusion also follows directly from Totaro's surface theorem and Looijenga's equality assertion: its polyhedral orbit cover of the nef effective cone contains the ample cone, so it equals the rational hull of the closed nef cone. No assertion that the entire closed effective cone is generated by its rational points is made.

Totaro's Theorem 4.1 supplies the cone theorem for the actual group Aut(S,Δ), with the given coefficients and support. Its numerical image Γ preserves the lattice and the intersection pairing. Looijenga's Proposition-Definition 4.1 says that the polyhedral-type property is equivalent to the property for the contragredient action on the open dual cone. On a surface the nondegenerate rational intersection form identifies the dual of the ample cone with the pseudoeffective cone of divisors; an automorphism is an isometry, so this identification intertwines the contragredient action with the original action on divisor classes. The interior of that dual is the big cone C. We therefore obtain a rational polyhedral cone

\[
 \Pi_S\subset\operatorname{Eff}(S),\qquad
         \Gamma\Pi_S=\operatorname{Eff}(S).
 \tag{9}
\]

The equality with the original finite-real effective cone follows from (8). In particular L belongs to C⁺ and is fixed by Γ, as the anticanonical class. Theorem 3.1 applies to L and every fixed effective list E_i. This proves the real support assertion for (1).

The external surface facts used here are Totaro's Theorem 4.1, Lemma 4.2, and the usual surface Zariski decomposition. The cone duality is specifically Looijenga 4.1, including its starred conditions, not an identification of the nef and effective cones. [Totaro, *The cone conjecture for Calabi–Yau pairs in dimension two*](https://www.math.ucla.edu/~totaro/papers/public_html/cone.pdf) · [Looijenga, §§3–4](https://arxiv.org/pdf/0908.0165)

## 5. Every finite effective algebra on S

We prove the algebraic input separately so that the support argument does not conceal finite generation. Let E₁,…,E_s be actual effective integral divisors on S, and let C₁,…,C_N be the finite union of their irreducible supports. Write

\[
 D(n)=\sum n_iE_i=\sum_j d_j(n)C_j,
 \qquad n_i\ge0,
\]

where all d_j are nonnegative integral linear forms on the parameter orthant. For an effective R-divisor, its Zariski negative part is coefficientwise at most that divisor. Thus every possible negative part of D(n) is supported on this same finite set of C_j.

For each subset I of these indices whose intersection matrix M_I=(C_i·C_j) is negative definite, set

\[
 x_I(n)=M_I^{-1}(D(n)\cdot C_i)_{i\in I},\quad
 N_I(n)=\sum_{i\in I}x_i(n)C_i,\quad
 P_I(n)=D(n)-N_I(n).
 \tag{10}
\]

Include I empty. The following finitely many rational linear inequalities define a rational polyhedral parameter cone Λ_I:

* n_i≥0 and x_i(n)≥0;
* every coefficient of P_I(n) on the finite set C_j is nonnegative;
* P_I(n)·C_j≥0 for every j=1,…,N.

The equations P_I(n)·C_i=0 for i∈I are automatic from (10). For any irreducible curve outside this finite support, the effective divisor P_I(n) has nonnegative intersection with it. Thus the last two sets of conditions make P_I(n) genuinely nef on every curve. Together with the negative definite matrix and the orthogonality equations, they give the Zariski decomposition, by uniqueness. Conversely the actual Zariski decomposition of D(n) meets these conditions for its negative support. Therefore the finitely many Λ_I cover the entire real parameter orthant, and on each one both P and N are rational linear functions of n. Zero coefficients on a face cause no problem.

Choose J>0 clearing all denominators of all inverse matrices in (10). For n∈Λ_I∩JZ^s, P(n) and N(n) are integral divisors. The complete section equality for an integral Zariski decomposition is

\[
 H^0(S,P(n))\xrightarrow{\ \cdot s_{N(n)}\ }H^0(S,D(n)),
 \tag{11}
\]

an isomorphism in every such degree. This includes the nonbig case. The map is multiplicative on Λ_I because N is linear there. Each P(n) is effective and nef. On a klt Calabi–Yau surface, an effective nef rational divisor is semiample: apply surface abundance to K_S+Δ+εP and use K_S+Δ∼_Q0. This is precisely Totaro's Lemma 3.2; it concerns this effective line, not arbitrary Pic⁰ twists of its numerical class.

Take a finite Hilbert basis for Λ_I∩JZ^s. Its finitely many positive-part lines are semiample. Their multisection ring is finitely generated, and its surjective regrading to the parameter monoid gives the positive-part ring on this cone. Multiplying by the fixed sections in (11) gives the original ring on the cone. The regrading does not require the cone to be simplicial or the parameters to be independent: choose one expression in the Hilbert basis for each parameter to see surjectivity on its entire section space. [Hu–Keel, Lemma 2.8](https://arxiv.org/pdf/math/0004017)

Every homogeneous degree in the J-Veronese lies in at least one Λ_I. The union of finitely many finite algebra-generating sets therefore generates that entire Veronese. The passage from this Veronese to the full ring is justified by the following lemma, which will also be used for the signed algebra.

### 5.1. A finite-index grading lemma, including holes

Let A be a domain graded by a submonoid of a finite-rank free abelian group M. Suppose A₀ is finite dimensional over C, and fix q>0. Write A^{(q)} for the sum of components whose M-degree lies in qM. Assume A^{(q)} is a finitely generated C-algebra. Then A is a finitely generated C-algebra in the situations here, where the grading realizes A inside a Laurent polynomial extension of a common function field.

Here is the precise argument, which in fact does not require the A₀ condition. Every homogeneous a∈A is integral over A^{(q)}, since a^q∈A^{(q)}. Since integral elements form a ring, every element of A is integral over A^{(q)}. For each of the finitely many cosets of qM in M with a nonzero homogeneous component choose a nonzero homogeneous a_c. If b has degree in that same coset, then

\[
 \frac b{a_c}
       =\frac{b\,a_c^{q-1}}{a_c^q}
       \in\operatorname{Frac}(A^{(q)}).
 \tag{12}
\]

The numerator and denominator are actual elements of the divisible-degree subring; holes in other degrees are irrelevant. Thus Frac(A) is generated over Frac(A^{(q)}) by the finitely many a_c, each algebraic of degree at most q. This is a finite field extension. The integral closure of the finite-type C-domain A^{(q)} in that extension is finite as a module. A is an A^{(q)}-submodule of this finite module, so it is finite too, by Noetherianity. In particular it is a finitely generated algebra. Finite normalization in finite field extensions holds for finite-type algebras over C; see the Nagata-ring facts [Stacks, 0334](https://stacks.math.columbia.edu/tag/0334), [0335](https://stacks.math.columbia.edu/tag/0335), and [032E](https://stacks.math.columbia.edu/tag/032E).

The multisection algebras here are domains by their usual embedding in C(S)[t₁^{±1},…,t_s^{±1}]; the same holds with the additional signed variable. This proves that every finite effective multisection algebra on S is finitely generated.

## 6. Rational support plus ordinary algebras gives the signed algebra

Let K be the rational polyhedral parameter cone established in §4. The integral monoid K∩Z^{s+1} has a finite Hilbert basis v₁,…,v_N. This use of the real support cone does not assert that every integral degree has a nonzero section. For each Hilbert generator v_j, its image D(v_j)=Σn_iE_i+kL is a rational effective numerical class, hence Q-effective as a line class by Pic(S)_Q=N¹(S)_Q. Choose a common positive integer q such that every qD(v_j) is linearly equivalent to an actual effective integral divisor G_j.

Every divisible parameter m∈K∩qZ^{s+1} is a nonnegative integral sum of the qv_j. Fixing actual rational functions for the equivalences qD(v_j)∼G_j, multiplication gives a surjective regrading map from the finite effective multisection algebra R(S;G₁,…,G_N) onto

\[
 \bigoplus_{m\in K\cap q\mathbb Z^{s+1}}H^0(S,D(m)).
 \tag{13}
\]

For any parameter m choose one Hilbert-basis expression; the associated linear equivalence identifies its full section space, which proves the asserted surjectivity even when different expressions give the same parameter. The source is finitely generated by §5. The ring (13) is exactly the divisible-degree subring of (1), because a degree with a nonzero section has class in the actual effective cone and hence parameter in K. It is therefore finitely generated. Apply §5.1 with M=Z^{s+1}. This proves finite generation of (1), including all integral degrees outside the chosen Veronese and any missing individual section spaces.

More generally the same proof works on any projective variety with Pic_Q=N¹_Q, provided its actual effective cone equals C⁺, has polyhedral type under an actual group fixing L, every finite ordinary effective multisection algebra is finitely generated, and every rational effective class has an effective multiple as a line. This is an implication with explicit premises. These premises are all proved above for the present rational surfaces; they are not assumed for an arbitrary Calabi–Yau variety.

## 7. The Fermat geometry and the actual lifted group

The geometry of (2) is supplied by the already reviewed Main R024 and R026 at the pins recorded in §10. Their hypotheses hold: S is smooth, (S,Δ) is klt with rational effective boundary, rΔ is integral and r(K_S+Δ) is principal. R024 gives normal Gorenstein canonical Z with K_Z∼0, connected equidimensional fibres, exactly one reduced vertical prime over each base prime, no vertical primes over a codimension-two base set, and a section with v=0. R026, using the generic dimension r−2≥3 Lefschetz theorem, gives

\[
 \operatorname{Pic}(Z)=\operatorname{Cl}(Z)
          =p^*\operatorname{Pic}(S)\oplus\mathbb ZH,
 \qquad
 N^1(Z)_\mathbb Q=p^*N^1(S)_\mathbb Q\oplus\mathbb QH.
 \tag{14}
\]

In particular Z is locally factorial, even when σ has multiple or singular zero divisor. The local canonical assertion uses the klt condition for Δ, not a smoothness assumption on its support. No product compactification or unproved crepant root-base-change is substituted for (2).

For every g∈Aut(S,Δ), the canonical line has a natural transport g*L≃L. The transported σ has the same actual divisor as σ; their ratio is a unit on the normal projective surface, hence a nonzero constant. An rth root of this constant gives a regular linear action on the L-summand of the bundle preserving (2). Take all such lifts. They form a group projecting onto Aut(S,Δ), with the finite scalar root ambiguity. It is unnecessary to choose roots compatibly as a homomorphism. Every lift fixes H numerically and acts on p*N¹(S) by the original g. These are actual automorphisms of this fixed Z, not an abstract lattice group. R024 §6 proves the same lifting directly.

The exact coefficient formula of R026 gives the full finite-real effective cone. As L is Q-effective, it simplifies to

\[
 \operatorname{Eff}(Z)
       =p^*\operatorname{Eff}(S)
                   +\mathbb R_{\ge0}(H-p^*L).
 \tag{15}
\]

To check the nontrivial inclusion explicitly, an actual effective line p*D+aH has a≥0 by restriction to the generic fibre. In its nonzero monic coefficient expansion some term is a section of D+jL with 0≤j≤a. Therefore D+aL is Q-effective; its positive multiple is an actual effective divisor. Then

\[
 [p^*D+aH]=p^*[D+aL]+a[H-p^*L]
\]

has the required form. The converse uses actual pullbacks of effective divisors and the effective Cartier divisor v=0 of class H−p*L. Finite positive real sums give exactly (15). Consequently

\[
 \Pi_Z=p^*\Pi_S+\mathbb R_{\ge0}(H-p^*L)
 \tag{16}
\]

is a rational polyhedral effective orbit cover under the lifted actual group. This stronger effective cover alone would not prove the movable assertions: finite generation on its cuts is still needed and is supplied next.

## 8. Every finite effective algebra upstairs

Take any finite list of actual effective integral lines L_i on Z. By (14), write L_i=p*D_i+a_iH with a_i∈Z_{≥0}. By the coefficient argument above, E_i=D_i+a_iL is Q-effective. After a positive Veronese in the input grading, choose actual effective integral representatives E_i, using linear equivalences throughout; finite-index recovery is §5.1. Let μ(n)=Σa_i n_i and form the finitely generated algebra (1) for this effective E-list.

Give its homogeneous component (n,k) the two auxiliary torus weights

\[
              (k+\mu(n),-\mu(n)),
\]

and give u_j weight (0,1) and v weight (−1,1). The fixed σ is the element of B of degree (0,r), so its auxiliary weight is (r,0). The polynomial

\[
                   u_1^r+\cdots+u_{r-1}^r+\sigma v^r
 \tag{17}
\]

has weight (0,r), and its quotient algebra is finitely generated. Its weight-zero subalgebra is finitely generated by the torus invariant theorem. A monomial with v-exponent j and total coordinate degree m has weight zero with a coefficient in B_{n,k} precisely when

\[
                 m=\mu(n),\qquad k=j-\mu(n).
 \tag{18}
\]

Its coefficient line is then

\[
         \sum n_iE_i+kL=\sum n_iD_i+jL.
\]

Eliminate u₁^r in (17). The resulting monic normal monomials, with the u₁-exponent less than r, give exactly the complete coefficient spaces of H⁰(Z,Σn_iL_i) in R026, in every n, with their multiplication. Thus this weight-zero algebra is the complete multisection algebra of the prescribed lines. This is the same exact two-weight argument checked in R028; it does not need L to be nef or semiample. Recovering the original grading by §5.1 proves the claim for every finite actual effective list on Z.

## 9. Full real movable cover and application to every weak model

We spell out why the effective cover (16) now yields a finite rational movable cover. Enlarge Π_Z by one ample effective rational class A_Z, forming Σ_Z. All its rational generators have effective Cartier multiples. Fix a rational linear right inverse of the numerical divisor map, choosing the representative of A_Z to be ample; Pic(Z)_Q=N¹(Z)_Q guarantees that rational numerical relations are rational linear equivalences. The finite multisection algebra on chosen generators is finitely generated by §8, unchanged by the necessary line equivalences and multiples.

The support of this algebra is the entire rational polyhedral divisor cone lifting Σ_Z, since all generator classes have effective multiples. It contains an ample divisor. The finite-generation movable-cut theorem, KKL Corollary 3.4, therefore makes the intersection of this support with the closed movable cone rational polyhedral. Passing through the chosen linear right inverse and intersecting back with Π_Z gives a rational polyhedral cone

\[
             \Theta=\Pi_Z\cap\overline{\operatorname{Mov}}(Z).
 \tag{19}
\]

This is an intersection with the actual effective cone already containing Π_Z, so every point of Θ belongs to the original effective closed movable cone C_B(Z). This application is also the exact finite-algebra cut used in Main R028; the auxiliary ample class is included to meet its hypothesis. [Kaloghiros–Küronya–Lazić, *Finite generation and geography of models*, Corollary 3.4](https://arxiv.org/pdf/1202.1164)

For every x∈C_B(Z), formula (16) gives an actual lifted automorphism g with g*x∈Π_Z. Regular automorphisms preserve the closed movable cone, so g*x∈Θ. Conversely every translate of Θ remains effective and movable. Hence

\[
                   C_B(Z)=\bigcup_g g^*\Theta.
 \tag{20}
\]

No density argument discards a real boundary ray here: the cover (16) already holds on the finite-real effective cone, and (19) is a closed finite cut within that cone. The strict-transform action on the initial locally factorial Z preserves its actual Cartier lattice. Thus (20) is in particular a cover by a subgroup of the full PsAut(Z); applying the ordinary-domain result to the full faithful numerical group is legitimate.

All hypotheses of the reviewed Main R028 criterion are now paid on this absolute source: Q-factorial klt with K numerically zero, Pic_Q=N¹_Q, finite generation of every finite actual effective algebra, and the full real effective-movable orbit cover by actual maps. The criterion, including its nonbig boundary argument, gives finitely many original nonextracting weak models up to isomorphism, ordinary A on each, Cartier B on each Q-factorial one and intrinsic Weil B on the others. Its invocation of Main R020 gives A on every normal connected contraction target and both C conclusions. The conclusion allows divisorial weak models and nonfactorial targets. It does not infer B for every lower-dimensional target from a zero-boundary theorem that has no such hypothesis.

## 10. Pins, remaining conditions, and the next attempt

The operative internal inputs are:

| Manuscript | SHA-256 of the exact working/frozen note |
| --- | --- |
| main/fermat_zero_boundary_suspension_r024.md | 2acba4ef1e50ba1d54eff8192fee1577081ceaf816b80aa7f3298f67a952607e |
| main/fermat_class_groups_cox_rings_and_dream_models_r026.md | 931dadc60c99e4d6e57af39131b4234d78b30b5b0d841553d0f1763c363b42b0 |
| main/signed_fibre_algebras_all_weak_cones_r028.md | 878caf4e9bf7697a7e81d6e333b3e286d62c21eaac7256e868b87c69917ceba7 |

R024 was reviewed by A021, R026 by A023, and R028 by A024. The new convex lemma and all deductions in this manuscript still need a different-author review of this exact artifact. A short preliminary pressure test by A025 agreed with the face-by-face application of Siegel 3.8; it is not recorded as a frozen review or substituted for one.

The theorem treats arbitrary smooth rational klt Calabi–Yau surface bases and every allowed r, including anticanonical Iitaka dimensions zero, one, and two. It is a family of arbitrary large-dimensional canonical zero-boundary varieties with the full stated absolute weak-model and target package. It does not solve the universal zero-boundary core, establish the finite-algebra premise in arbitrary dimension, or provide an effective-cone orbit cover for an unrelated higher-dimensional source. Nor does it give a list of the models over an arbitrary prescribed original base; the construction here is absolute.

The next concrete extension is to preserve a prescribed morphism S→B. First determine which part of the surface group providing the effective cover acts over B and whether it still has finite index, or build a genuine relative cover in the true contracted-curves numerical space. A second test is a smooth q=0 surface with K torsion, where L is torsion instead of a nonzero effective ray: the support cone has a full signed line, and the finite-index algebra lemma should replace the nonzero-ray argument. Both require their actual group and Picard identifications to be stated rather than inferred from the rational case. The general MKC-ULTIMATE A/B/C, including the previously identified literal nonfactorial Cartier-action defect, stays OPEN.

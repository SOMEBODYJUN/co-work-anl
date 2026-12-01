# Main R027 — complete movable thresholds and a non-Mori-dream Fermat family

Author: /root, Boss2 Main, original RUN ultimate-boss2-20261129.

Status: new candidate requiring a serious different-author check. Its R026 divisor-algebra dependency also awaits its first such review. The universal arbitrary-dimensional MKC-ULTIMATE A/B/C remains OPEN. This note proves a specified absolute A/B/C family beyond the Mori dream subclass; it does not assert the corresponding target-cone statements or an arbitrary original-base extension.

## 1. Statements and scope

Let X be projective Q-factorial and Gorenstein over C, let (X,Δ) be rational klt with K_X+Δ Q-linearly trivial, and let p:Z→X be the R024/R026 Fermat construction at degree r≥5. Suppose L=−K_X is semiample. In the numerical splitting p*D+aH, the entire closed movable cone is

\[
\boxed{\ 
\overline{\operatorname{Mov}}(Z)
=\{p^*D+aH:a\ge0,\ D\in\overline{\operatorname{Eff}}(X),\
D+aL\in\overline{\operatorname{Mov}}(X)\}.
\ }                                                     \tag{1}
\]

For the original actual finite-real effective intersection this gives

\[
\boxed{\
C_B(Z)=
\{p^*(E-aL)+aH:a\ge0,\ E\in C_B(X),\
E-aL\in\overline{\operatorname{Eff}}(X)\}.
\ }                                                     \tag{2}
\]

The closure in the subtraction condition is deliberate. Eff in C_B is still a finite positive real sum of actual effective Cartier classes.

Here is a concrete application. Let π:S→P¹ be a smooth rational elliptic surface with a section and all fibres reduced and irreducible. For example use the blowup of a general pencil of plane cubics with nine distinct basepoints and twelve nodal members. Put F=−K_S, choose r≥5 distinct smooth fibres F_i, and set

\[
\Delta=\frac1r(F_1+\cdots+F_r),\qquad Z=Z_r(S,\Delta).     \tag{3}
\]

Then Z is smooth projective of dimension r, K_Z is linearly trivial, and ρ(Z)=11. Its Cox ring is not finitely generated. Nevertheless it has both ordinary absolute rational polyhedral domains under the full actual groups Aut(Z) and PsAut(Z), for the full respective effective cones. It also has finitely many unmarked nonextracting weak models, including divisorial and nonfactorial models, and finitely many normal connected projective contraction targets from all of them. The proof of the latter assertions includes nonbig pullbacks of target polarisations.

These are the absolute A/B and both finiteness assertions C for the specified source (Z,0). A/B on every arbitrary nonfactorial target, and the same assertions over an unrelated prescribed S, are not claimed by this note.

## 2. The two end coefficients detect moving linear systems

Use R026's exact section formula for a Cartier D and integer m≥0:

\[
H^0(Z,p^*D+mH)
=\bigoplus_{b\in\mathcal B_m}H^0(X,D+j(b)L).              \tag{4}
\]

Here b is a monomial of total degree m, its v exponent is j(b), and its u_1 exponent is less than r. Monic division in u_1 proves this formula with its multiplication, for every Cartier twist.

The divisor B=(v=0) is integral: over X it is the product with the integral degree-r Fermat hypersurface in P^{r−2}, of dimension r−3≥2. It has v order one. All vertical primes are the unique reduced p*P of R024. For a rational divisor, “moving after a multiple” means that a positive integral multiple has no fixed prime component. Then

\[
p^*D+mH\text{ is moving after a multiple}
\quad\Longleftrightarrow\quad
\begin{cases}
m\ge0,\\
D\text{ is effective after a multiple},\\
D+mL\text{ is moving after a multiple}.
\end{cases}                                             \tag{5}
\]

For necessity, first take a multiple with a moving system. To avoid B, (4) must have a nonzero j=0 coefficient; therefore D has a section. To avoid p*P, at least one coefficient section in some D+jL must avoid P. Choose once and for all q such that qL is generated. Raise that coefficient to its q-th power and multiply by a section of q(m−j)L nonzero at the generic point of P. This is a section of q(D+mL) avoiding P. The same q works for every P, even if the useful j depends on P. Thus q(D+mL) has no fixed prime.

Conversely choose a common multiple with a nonzero section s of D and a moving system for D+mL. The complete system upstairs contains

\[
s\,u_2^m,\qquad t\,v^m\quad
(t\in H^0(X,D+mL)).                                     \tag{6}
\]

The first avoids B. For any base prime choose t avoiding it; the second then avoids its vertical prime upstairs. On the generic fibre the second kind has divisor supported only on v=0, so no other horizontal prime is fixed. These are all primes. The case m=0 is just the pullback moving system. A negative m is excluded by the generic fibre. Q-factoriality and the class-group splitting allow common Cartier multiples throughout.

This is a statement about the specified line bundles. It is stronger than a calculation of a numerical cone and does not require finite generation.

## 3. All real boundary points and the subtraction threshold

The necessary inclusion in (1) follows from (5) on moving integral classes, finite addition and closure.

For sufficiency, first observe that any Q-Cartier representative of a rational class in the interior of the closed movable cone is moving after a multiple. Subtract a sufficiently small rational ample class. The remainder is in the finite convex moving cone, since a full-dimensional convex cone and its closure have the same interior. Express that remainder as a finite rational positive combination of moving Cartier classes. The difference of the given representative and the corresponding actual moving Q-divisor has ample numerical class, hence is an ample Q-divisor. It has a generated multiple. Adding these systems proves the assertion. This uses ampleness to absorb any numerically trivial difference; it does not declare all boundary movability numerically invariant.

Suppose (D,a) satisfies the right side of (1). For an ample Cartier A put D_ε=D+εA and a_ε=a+ε. The first is big and

\[
D_\epsilon+a_\epsilon L
=(D+aL)+\epsilon(A+L)
\]

is in the interior of the movable cone, because L is nef. Choose rational nearby pairs preserving these open conditions and tending to (D,a). A Q-Cartier representative of their first component has an effective multiple; the preceding paragraph makes the representative of its sum with a_εL moving after a multiple. Clearing denominators and applying (5) gives moving classes upstairs converging to the required class. This proves (1), including a=0 and irrational boundaries.

Semiample L has an effective multiple. R026's exact effective formula therefore simplifies to

\[
\operatorname{Eff}(Z)
=p^*\operatorname{Eff}(X)+\mathbb R_{\ge0}(H-p^*L),        \tag{7}
\]

using H=(H−p*L)+p*L. Uniqueness of the H coefficient says that p*D+aH is actually effective precisely when a≥0 and D+aL is in actual Eff(X). Intersecting (7) with (1) proves (2).

For a general base, the remaining covering condition is now concrete: on a base C_B orbit-cover one must control

\[
\tau_L(E)=\sup\{a\ge0:E-aL\in\overline{\operatorname{Eff}}(X)\}.             \tag{8}
\]

No rational piecewise-linearity of this function on an arbitrary base is asserted. The following lattice calculation pays it for (3).

## 4. The elliptic lattice and its actual group

Fix the zero section O. The Picard lattice of S is

\[
\operatorname{Pic}(S)=\mathbb ZO\oplus\mathbb ZF\oplus\Lambda,               \tag{9}
\]

where O²=−1, O·F=1, F²=0, and Λ is perpendicular to O,F. Give Λ its positive height form ⟨x,y⟩=−x·y and write q(x)=⟨x,x⟩/2. It is an even positive definite rank-eight lattice. Picard and numerical equivalence coincide on this rational surface.

For every t∈Λ the integral class

\[
S_t=O+t+q(t)F                                             \tag{10}
\]

is one actual section. Indeed it has fibre degree one, square −1 and Euler characteristic one. Serre duality gives H²=0 because (K_S−S_t)·F=−1; Riemann–Roch supplies an effective representative. As every fibre is reduced and irreducible, the representative is one degree-one horizontal curve plus a nonnegative multiple of F. The normalization of that curve maps with degree one to P¹; its map to S is a section and hence a closed immersion. Adjunction gives square −1, so comparison of squares removes the vertical multiple. Two distinct curves cannot have the negative intersection of this same class, proving uniqueness.

Restriction to the generic elliptic curve identifies the section group with Λ, after quotienting by O,F. Its translations extend to actual automorphisms of the minimal smooth surface. This extension and the intersection-preserving action are recorded in [T08, proof of Theorem 8.2]. With pullback signs chosen to send S_t to S_{t-w}, translation by w sends

\[
D=bO+\lambda+dF
\quad\longmapsto\quad
bO+(\lambda-bw)+(d-\langle\lambda,w\rangle+bq(w))F.         \tag{11}
\]

The formula can be checked on the spanning section classes and F. Thus the group used below is geometric, not just a lattice isometry group.

Every negative curve on S is a section. A vertical prime is a whole fibre of square zero. A horizontal prime of fibre degree b≥2 has square
2p_a(C)−2+b≥0 by adjunction; a degree-one horizontal curve is a section. The surface cone theorem then gives

\[
\overline{\operatorname{Eff}}(S)
=\overline{\operatorname{cone}\{F,S_t:t\in\Lambda\}}.      \tag{12}
\]

The precise surface input is that K-negative extremal rays are section rays and K-zero extremal rays are fibre or reducible-fibre-component rays; there are no components of the latter kind here. See [T08, pp.19–20]. The intersection pairing identifies the numerical curve and divisor spaces. The next section proves that the closure in (12) can actually be removed.

## 5. Two finite lattice envelopes on one cell

For z∈Λ_R let

\[
\kappa(z)=\inf\left\{\sum c_iq(t_i):
c_i\ge0,\ \sum c_i=1,\ \sum c_it_i=z,\ t_i\in\Lambda,\ N<\infty\right\}.
                                                               \tag{13}
\]

The infimum is attained. To check this, regard each finite combination as a probability measure on the discrete lattice. Cube interpolation gives a finite feasible value. A minimizing sequence has bounded second moment, hence is tight, and its first moment converges along a weak subsequence. The limit has the required mean and its second moment is at most the limiting minimum. The original function κ is finite, convex and therefore continuous. Choose an affine supporting function ℓ at z. Since ℓ(t)≤q(t) at lattice points, the limiting measure has expected q at least expected ℓ=κ(z); hence it attains the same minimum. Equality forces its support into the set q(t)=ℓ(t). That set is bounded and finite because a positive quadratic function minus an affine function tends to infinity. Thus the minimizer is a finite combination after all.

On any compact set P, subgradients and intercepts of supporting functions are uniformly bounded, using an upper bound and the lower bound zero on a slightly larger compact neighbourhood. Their contact lattice points therefore lie in one bounded ball. Only finitely many lower faces of the convex hull of those finitely many rational-height points can occur over P. Consequently κ has finitely many rational affine pieces on P. This proves the finiteness of the calculation; no finite lattice sample is assumed exhaustive.

For b>0, the cone generated by F and the sections is exactly

\[
d\ge b\,\kappa(\lambda/b).                                \tag{14}
\]

At b=0 it is λ=0,d≥0. This cone is closed. For b positive it is a closed epigraph. At a finite limit with b→0, the inequality κ(z)≥q(z) gives
⟨λ,λ⟩≤2bd, forcing λ→0 and d≥0. Attainment in (13) thus proves, in the finite-sum sense,

\[
\operatorname{Eff}(S)=\overline{\operatorname{Eff}}(S)
=\operatorname{cone}\{F,S_t:t\in\Lambda\}.                 \tag{15}
\]

For the nef cone define

\[
\nu(z)=1+\max_{t\in\Lambda}(\langle z,t\rangle-q(t)).        \tag{16}
\]

Duality with (12) gives

\[
D=bO+\lambda+dF\text{ nef}\quad\Longleftrightarrow\quad
\begin{cases}
d\ge b\,\nu(\lambda/b),&b>0,\\
\lambda=0,\ d\ge0,&b=0.
\end{cases}                                             \tag{17}
\]

Here D·F=b≥0 and D·S_t=d−b+bq(t)−⟨λ,t⟩. If b=0, the inequalities for all t force λ=0. On a compact z-set, the maximizing t in (16) is bounded by its negative quadratic term. Thus ν too has finitely many rational affine pieces there.

Choose one closed rational fundamental parallelepiped P for Λ in Λ_R. Cutting (15) or (17) by λ∈bP gives a rational polyhedral cone; its b=0 face is exactly the fibre ray. Formula (11) puts every real class of positive b into that common cell and fixes the b=0 ray.

Nef(S) is contained in the closed effective cone by ample perturbation, and (15) makes it actually effective here. Every rational nef line is semiample by surface abundance for the klt pair (S,Δ), equivalently [T10, Lemma 3.2]. On a surface a moving divisor is nef and ample classes approach every nef class. Therefore

\[
\overline{\operatorname{Mov}}(S)=\operatorname{Nef}(S)
\subset\operatorname{Eff}(S).                            \tag{18}
\]

The chosen parallelepiped supplies covering cells. It is not itself asserted to be an ordinary domain for every overgroup.

## 6. Smooth suspensions and ordinary A/B for the entire cones

For (3), L=F=π*O(1), and σ is pulled back from a degree-r polynomial with distinct zeros at smooth fibres. The construction is an actual fibre product

\[
Z=S\times_{\mathbb P^1}W,\qquad
W=\left(\sum u_j^r+\sigma_rv^r=0\right)
\subset\mathbb P_{\mathbb P^1}(\mathcal O^{r-1}\oplus\mathcal O(1)).
                                                               \tag{19}
\]

H is generated. Z is smooth: where a u_j is nonzero there is a nonzero fibre derivative. At a vertex the coefficient zero is simple and π is smooth, so a base derivative is nonzero. Over a nodal elliptic fibre σ is nonzero and the Fermat map is smooth over the base; its base change to the smooth total S remains smooth. Adjunction gives K_Z=0. R026 gives Pic(Z)=Pic(S)⊕ZH and rank eleven.

The section group acts on Z by its actual action on S and the identity on W in (19). It fixes H and acts by (11). No root choice, nonproper unit lifting, or numerical surrogate group is used.

Write a class as

\[
\mathcal D=p^*(bO+\lambda+dF)+aH.
\]

R026's nef formula, since F is nef, and (1) give

\[
\operatorname{Nef}(Z)=\{a\ge0,\ D\in\operatorname{Nef}(S)\},                \tag{20}
\]

\[
\overline{\operatorname{Mov}}(Z)
=\{a\ge0,\ D\in\operatorname{Eff}(S),\
D+aF\in\operatorname{Nef}(S)\}.                           \tag{21}
\]

Every class in (20) is actually effective by (18) and H. Every class in (21) is actually effective by (7), since D+aF is nef and effective. Thus these are exactly the requested effective nef and effective closed movable cones.

For b>0, (21) reads

\[
a\ge0,\quad d\ge b\kappa(\lambda/b),\quad
d+a\ge b\nu(\lambda/b).                                  \tag{22}
\]

At b=0 it reads λ=0,a,d≥0. The nef cone instead has a≥0 and d≥bν(λ/b), with the same b=0 rule. Impose λ∈bP. Homogenizing the finite affine pieces of κ and ν makes both cells rational polyhedral. At b=0 their faces are exactly cone(H,p*F). Translation (11) puts every point into its cell, including irrational boundaries and this entire zero-b face.

We now have rational polyhedral orbit covers by an actual subgroup of Aut(Z). The full faithful numerical images of Aut(Z) and PsAut(Z) preserve the respective closed cones. These cones are full-dimensional and pointed; pointedness also follows directly from a,b≥0 and the b=0 rule. Looijenga's polyhedral-type theorem and dual Dirichlet construction give ordinary rational polyhedral domains for the full actual groups. The covers already equal the entire closed cones, so there is no rational-hull enlargement. The construction's strict interior inequalities ensure the stronger convention that every nonidentity closed translate misses the domain interior, as in the version audited in R025.

There are infinitely many negative section rays in (15), so Cox(S) is not finitely generated. For example each section is an indecomposable negative effective divisor, and finitely many homogeneous Cox generators cannot supply infinitely many such rays. R026's degree-zero subring equivalence gives the same failure for Cox(Z). The A/B proof has not assumed global Mori dreamness.

## 7. Every finite actual effective coefficient cone on S has a finitely generated section algebra

Let D_1,…,D_s be finitely many actual effective integral divisors on S. Then

\[
R_S(D_1,\ldots,D_s)
=\bigoplus_{\boldsymbol n\in\mathbb N^s}
H^0(S,\sum n_iD_i)                                      \tag{23}
\]

is finitely generated.

For proof, use the surface Zariski decomposition D=P_D+N_D. For all nonnegative combinations of the chosen representatives, N_D≤D, hence its support lies in their one finite union of prime supports. Every negative curve here is a (−1)-section. A negative definite set of such curves is pairwise disjoint: an intersecting pair has a two-by-two intersection determinant at most zero. For each active component C,

\[
\operatorname{coeff}_C N_D=-D\cdot C.                    \tag{24}
\]

There are only finitely many possible supports, and on each support both parts are rational linear in the n_i. The corresponding coefficient cones are rational polyhedral. To see that no infinitely many nef tests are hidden in this assertion, the positive part is supported in the same finite union and is effective. Every curve outside that support has nonnegative intersection with it. Nefness therefore requires only the finitely many intersection inequalities on that fixed support, together with the linear coefficient and orthogonality conditions. This gives finite rational cones for the Zariski pieces.

Choose a finite integral Hilbert basis of each coefficient cone's semigroup. On every such degree the positive part is nef and effective, hence semiample by (18) and surface abundance. For an integral D both parts are integral by (24). Multiplication by the canonical section of N_D identifies H⁰(P_D) with H⁰(D), in every multiple. One may check this by intersecting every effective representative with each disjoint negative section, which forces at least the multiplicity in (24).

On a fixed cone, P and N are additive. Its section algebra is consequently an image of the multisection algebra of the finitely many semiample positive parts, with their fixed negative sections inserted. The semiample algebra is finitely generated by Hu–Keel Lemma 2.8. The finite union of these generating sets generates (23). This works also for cones containing F or repeated numerical degrees. It does not say that S has only finitely many negative sections.

## 8. A finitely generated section algebra on the movable cover upstairs

Take integral generators of the movable covering cone in §6,

\[
\mathcal L_i=p^*D_i+a_iH\quad(1\le i\le s).               \tag{25}
\]

After positive multiples we may take a_i nonnegative integers and D_i actual effective integral divisors. Indeed (21) and (15) put each rational base class in the actual effective cone; a rational point of a cone generated by integral effective classes has a finite rational nonnegative expression. Pic(S) is its numerical lattice, so clearing denominators gives actual effective linearly equivalent representatives.

Let B be (23) for D_1,…,D_s,F, with homogeneous pieces

\[
B_{\boldsymbol n,k}=H^0(S,\sum n_iD_i+kF),\qquad
\boldsymbol n\in\mathbb N^s,\ k\ge0.
\]

It is finitely generated by §7. Form B[u_1,…,u_{r−1},v]. Give a coefficient of degree (n,k) two auxiliary integer weights
\((k,-\sum a_in_i)\), give u_j weights (0,1), and v weights (−1,1). The Fermat polynomial is homogeneous of weight (0,r), since σ has base degree (0,r). Its ideal is homogeneous, so the quotient has a weight decomposition.

The weight-zero subalgebra is precisely

\[
R_Z(\mathcal L_1,\ldots,\mathcal L_s)
=\bigoplus_{\boldsymbol n\in\mathbb N^s}
H^0(Z,\sum n_i\mathcal L_i).                              \tag{26}
\]

In fact a monic-normal-form monomial has coefficient degree k equal to its v exponent j, and total coordinate degree \(\sum a_in_i\); (4) now identifies every summand and every multiplication.

The zero-weight algebra is finitely generated. Choose finitely many homogeneous generators of the quotient. In a polynomial algebra mapping onto it, the monomials of auxiliary weight zero form the semigroup of nonnegative integral solutions of two rational linear equations. Gordan's lemma gives a finite Hilbert basis. Each invariant element has a zero-weight polynomial lift by taking that component of any lift, so the images of these monomials generate. No unproved invariant-theory or global Cox finiteness premise is used.

This argument works for any finite set of rational classes in (21), after the same effective base representatives are chosen. In particular one may append an ample class to the chosen cover. It is local multisection finite generation, consistent with the non-finite generation of the entire Cox ring.

## 9. Every nonextracting weak model and every normal connected target

A finitely generated N^s-graded algebra as in (26) has only finitely many projective diagonal Proj quotients as its rational nonnegative degree varies. For an explicit reason, choose homogeneous generators with degrees w_1,…,w_N. At a point of its affine spectrum, semistability for a character n says that n belongs to the cone of weights of generators nonzero there. There are finitely many such weight subsets, and hence finitely many semistable loci. Their good torus quotients are unique and equal to the Proj of the diagonal algebras. This is the affine torus GIT argument of Hu–Keel §2, applied to this partial section algebra. Degree zero contributes just the point.

Let φ:Z⇢Y be any original nonextracting weak model, Y normal projective, and let h:Y→T be a connected projective morphism to a normal target. The identity of Y is allowed. Take ample Cartier A_T and A_Y=h*A_T. On a common resolution α:R→Z, β:R→Y set

\[
D_Z=\alpha_*\beta^*A_Y.                                 \tag{27}
\]

A generated multiple of A_Y pushes to a system without a fixed prime on Z, so D_Z is actually effective and moving after a multiple. In every degree there are exact section-ring identifications

\[
R(Z,D_Z)=R(Y,A_Y)=R(T,A_T).                               \tag{28}
\]

For the first, a section downstairs pulls to an effective divisor on R and pushes to Z. Conversely each prime of Y corresponds to a prime of Z by nonextraction, so its section inequality follows from that on Z. Exceptional primes impose no further inequality on pulled-back sections. The second equality is the projection formula and h*O_Y=O_T. This works when A_Y is not big, and identifies the original marked composite to T.

An actual translation takes [D_Z] into the §6 covering cone. Pic(Z) is free and equals its numerical lattice. Therefore a positive multiple of the translated divisor is linearly equivalent to a nonnegative integral combination of (25). Its section ring is a diagonal algebra of (26), up to Veronese, and its Proj is one of the finitely many quotients above. These include all T and all Y.

Thus both absolute finiteness assertions C hold for this source. Divisorial and nonfactorial weak models and all normal connected contraction targets are included. No target was replaced by a factorialization, and the nonbig boundary rings were not discarded. Since the source boundary is zero, there is no further boundary-label orbit to count.

In fact finitely many marked section-Proj maps remain after source translations. To use this statement over a separately prescribed base, those translations must act over that base; absolute finiteness alone does not establish finiteness of arbitrary base structures. Only the absolute statement is asserted here.

## 10. Remaining work

The general new interface is (1)–(2). In the specified rational elliptic family, the lattice envelopes pay the threshold condition and local multisection finite generation pays every weak and connected target in C. The source is smooth, zero-boundary and non-Mori-dream in every dimension r≥5.

Next tasks are to determine the actual small chambers across the section walls and establish the ordinary cone statements on each resulting weak model, with the intrinsic-Weil convention retained on nonfactorial models. Finite target types alone do not prove those cone statements. The original elliptic-base relative problem can also be considered using the subgroup fixing P¹, but an unrelated base is not covered here.

For an arbitrary semiample anticanonical X, the subtraction threshold, coefficient-cone finite generation and actual over-S stabilizers remain genuine conditions. The general zero-boundary core, and all unrestricted original A/B/C quantifiers, remain OPEN. This Main note adds zero worker rounds.

## 11. Sources and pins

The section-system, lattice-envelope, partial-ring and target arguments are the deductions in this note.

* Main R026, fermat_class_groups_cox_rings_and_dream_models_r026.md, SHA256 931dadc60c99e4d6e57af39131b4234d78b30b5b0d841553d0f1763c363b42b0: class group, numerical splitting, all section degrees, effective/nef formulas and Cox equivalence. Its fresh review is still required.
* Main R024, fermat_zero_boundary_suspension_r024.md, SHA256 2acba4ef1e50ba1d54eff8192fee1577081ceaf816b80aa7f3298f67a952607e: construction and fibres; its A021 review is bound.
* [T08] Totaro, Hilbert's fourteenth problem over finite fields, and a conjecture on the cone of curves, arXiv:0808.0695v1, proof of Theorem 8.2, printed pp.19–21: actual section translations and the surface extremal-ray input. <https://arxiv.org/pdf/0808.0695>
* [T10] Totaro, The cone conjecture for Calabi–Yau pairs in dimension two, Lemma 3.2: the surface abundance interface for nef effective divisors. <https://www.math.ucla.edu/~totaro/papers/public_html/cone.pdf>
* Hu–Keel, Mori dream spaces and GIT, arXiv:math/0004017v1, Lemma 2.8 and §2: semiample multisection algebras and the torus quotient construction. <https://arxiv.org/pdf/math/0004017>
* Looijenga, Discrete automorphism groups of convex cones of finite type, arXiv:0908.0165, Proposition–Definition 4.1 and Application 4.14: ordinary domain refinement. The exact whole-closed-translate convention was reviewed with Main R025. <https://arxiv.org/pdf/0908.0165>

Review especially the real-boundary passage, the attained and locally finite κ envelope, the b=0 faces, the finite-support Zariski algebra, the weight-zero Fermat algebra and the nonextracting nonbig target identities.

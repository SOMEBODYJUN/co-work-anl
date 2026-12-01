# Main R026 — high-degree Fermat class groups, exact cones and Cox rings

Author: /root, Boss2 Main, original RUN ultimate-boss2-20261129.

Status: candidate deduction, requiring one serious different-author review before use as a load-bearing result. The full unrestricted MKC-ULTIMATE A/B/C remains OPEN. This note makes the Fermat reduction more explicit and proves a specified Mori dream subclass; it does not prove finite generation or a cone conjecture for an arbitrary original source.

## 1. Statement, conventions and inputs

Work over the complex numbers. Initially let X be a normal projective Q-factorial variety, let Δ be an effective rational divisor, and assume that (X,Δ) is klt and

\[
K_X+\Delta\sim_{\mathbb Q}0.
\tag{1}
\]

Choose r at least 5 with rΔ integral and r(K_X+Δ) principal. Let

\[
p:Z=Z_r(X,\Delta)\longrightarrow X
\tag{2}
\]

be the coarse Fermat hypersurface of Main R024. That construction has now received the different-author A021 review. Its properties used here are the following: Z is normal projective, Gorenstein canonical, and K_Z is linearly trivial; p has connected fibres of pure dimension r−2; above every prime divisor P of X there is exactly one prime E_P of Z, with multiplicity one in the pullback; there is no vertical prime above a subset of X of codimension at least two. It has a fixed section with last coordinate zero. These are the precise geometric inputs, rather than an assumption that an arbitrary equidimensional morphism has these properties.

On the canonical covering stack the equation is

\[
u_1^r+\cdots+u_{r-1}^r+\sigma v^r=0
\quad\text{in}\quad
\mathbb P_X\bigl(\mathcal O_X^{r-1}\oplus L\bigr),
\qquad L=\omega_X^{-1}.
\tag{3}
\]

Here the display means the stack construction when K_X is only Q-Cartier. The projective bundle uses the quotient convention; H denotes its tautological class. The divisors u_j=0 descend to integral Weil divisors of class H, a positive multiple of H is Cartier, and H restricts to O(1) on the generic fibre. In the Gorenstein case all the displayed bundles live on X itself, H is Cartier, u_j has degree H, and v has degree H−p*L. The section σ has degree rL and divisor rΔ. No other coordinate convention is used.

The conclusions are:

1. For r≥5 the coarse Z is already Q-factorial. If X is locally factorial and Gorenstein, then Z is locally factorial. In particular the latter holds when X is smooth.
2. There are exact decompositions of divisor class groups and numerical spaces. For Gorenstein X the entire actual finite-real effective cone and the entire nef cone have the formulas in §§3–4.
3. For smooth X with finitely generated free Picard group and Pic(X)_Q=N^1(X)_Q, the full Cox ring has the explicit hypersurface presentation in §5. Z is a Mori dream space if and only if X is one.
4. Consequently this specified class of Fermat suspensions over smooth Mori dream bases satisfies the full effective-cone and weak-model/connected-target package, over any admissible original base of the projective source. On a nonfactorial weak model the B statement is the already specified intrinsic-Weil version; this does not repair the ill-defined literal Cartier action.

Throughout, Eff means finite positive real sums of actual effective Cartier divisors. It is not replaced by its closure. Relative numerical equivalence is tested on actual curves contracted by the given map to S. No quotient by base pullbacks is substituted for it.

## 2. The generic Picard group and every Weil divisor

### 2.1. Generic Picard rank one

Write K=C(X). The generic fibre F is the smooth degree-r hypersurface in P_K^{r−1} given by (3), with σ a nonzero element of K after trivialization. Its dimension is r−2≥3. Grothendieck–Lefschetz gives

\[
\operatorname{Pic}(F)=\mathbb Z\,[\mathcal O_F(1)].
\tag{4}
\]

One can apply SGA 2, Exposé XII, Corollaire 3.7 directly over K. Alternatively apply it after algebraic closure; Pic(F) injects into Pic(F_{\overline K}) by the degree-zero part of Galois descent, and O_F(1) already descends. Both yield (4). Smoothness identifies the Weil and Cartier class groups of F.

The dimension restriction matters. At r=4 the generic surface is geometrically a Fermat quartic and this Picard calculation is not available. None of the assertions in this section is inferred for r=4.

### 2.2. A divisor calculation, including independence

For any Weil divisor D on Z, its restriction to F is linearly equivalent to mH_F for a unique integer m. There is therefore a rational function a in K(Z)* for which

\[
D-mH-\operatorname{div}(a)
\]

has no horizontal components. It is a finite sum of the E_P. The codimension-one fibre statement in §1 gives

\[
E_P=p^*P
\tag{5}
\]

as Weil Q-divisors: a Cartier multiple of P pulls back with exactly that multiple as coefficient, and there is no additional prime over higher codimension. Thus

\[
\operatorname{Cl}(Z)
 =
p^\natural\operatorname{Cl}(X)+\mathbb Z H.
\tag{6}
\]

Here p^\natural is the cycle pullback P↦E_P. It respects principal divisors, since every codimension-one fibre is reduced, so it is well-defined on Cl(X). On Q-Cartier divisors it agrees with usual pullback.

There are no hidden relations. If p^\natural D+mH is principal, restriction to F gives m=0. The principal function then has no divisor on the proper, geometrically integral F, so it lies in K*. Its divisor on Z is the pullback of its divisor on X. This proves

\[
\operatorname{Cl}(Z)\simeq
\operatorname{Cl}(X)\oplus\mathbb Z H.
\tag{7}
\]

Every P is Q-Cartier on the assumed Q-factorial X, while H is Q-Cartier by construction. Equation (7) proves that Z is Q-factorial, without first choosing a small Q-factorialization. If X is locally factorial and K_X is Cartier, both P and H are Cartier. Every Weil divisor of Z is then Cartier, so Z is locally factorial. In the latter case

\[
\operatorname{Pic}(Z)\simeq
p^*\operatorname{Pic}(X)\oplus\mathbb Z H.
\tag{8}
\]

In general (8) holds after tensoring with Q. This uses no assertion about vanishing cohomology on X and does not assume that Δ has smooth support.

### 2.3. Absolute and original-base numerical decompositions

Let X→S be any prescribed morphism for which the relative problem is being considered. The section s of §1 satisfies s*H=0: its defining quotient comes from the fixed trivial summands. A curve in a fibre of p has positive H-degree. Hence if

\[
aH+p^*D\equiv_S0,
\]

testing first on a p-fibre curve gives a=0, and testing on s(C) for every actual curve C contracted by X→S gives D≡_S0. Together with (7), this proves

\[
N^1(Z/S)_{\mathbb R}
 =
p^*N^1(X/S)_{\mathbb R}\oplus\mathbb R H.
\tag{9}
\]

The same proof with S a point gives the absolute decomposition. This is an argument with actual contracted curves, not an invocation of a generally false base-pullback description of a relative kernel.

## 3. The exact effective cone in the Gorenstein case

Assume in this and the next section that K_X is Cartier. Put L=−K_X as an actual line bundle. For any Cartier D on X and any integer m≥0, let B_m be the set of monomials

\[
u_1^{i_1}u_2^{i_2}\cdots u_{r-1}^{i_{r-1}}v^j,
\qquad
0\le i_1<r,\qquad \sum i_\nu+j=m.
\tag{10}
\]

The equation (3) is monic in u_1. Polynomial division makes these monomials a basis, with their stated line-bundle twists, and gives

\[
H^0\!\left(Z,p^*D+mH\right)
\simeq
\bigoplus_{b\in B_m}
H^0\!\left(X,D+j(b)L\right).
\tag{11}
\]

For completeness, passage from the homogeneous coordinate algebra to sections loses no term: in the ambient projective bundle of fibre dimension r−1, the exact hypersurface sequence has R^1p_*O_P(m−r)=0. This holds for every m because projective space of dimension at least two has no intermediate first cohomology of O(k). Its pushforward is the graded quotient by (3), and the monic normal form gives (11), compatibly with multiplication. This is a relative projective-space computation; it does not require H^1(X,D+jL)=0.

For m<0, the generic fibre has no nonzero section of mH, and a section on the integral Z cannot vanish on its dense generic fibre without vanishing identically. Thus there are no such sections. For each j between 0 and m there is at least one monomial in (10), since a free variable u_2 remains after the monic elimination.

It follows exactly, both absolutely and after taking the true relative numerical image, that

\[
\operatorname{Eff}(Z/S)
 =
p^*\operatorname{Eff}(X/S)
+\mathbb R_{\ge0}H
+\mathbb R_{\ge0}(H-p^*L).
\tag{12}
\]

To prove the nontrivial inclusion, take an actual effective Cartier divisor E on Z. By (7), after a positive multiple it is linearly equivalent to p*D+mH with D Cartier and m an integer. Its generic restriction gives m≥0. A nonzero section in (11) has some nonzero component in H^0(X,D+jL). Therefore

\[
[E]=p^*[D+jL]+(m-j)H+j(H-p^*L)
\tag{13}
\]

after the same positive rescaling. The first term is represented by an actual effective divisor. The other two generators have actual sections u_1 and v. This proves (12) first on each integral effective ray, and then on all finite real sums. No limit is used in either direction. The zero divisor and any relatively zero generators cause no exception.

Equation (12) is valid even if Eff(X/S) is not closed and even if its relative image has lineality. In those cases the right side is not silently closed.

## 4. The entire nef cone

Still assume X Gorenstein and Q-factorial. For real a and D in N^1(X/S)_R, one has the equivalence

\[
aH+p^*D\in\operatorname{Nef}(Z/S)
\quad\Longleftrightarrow\quad
\begin{cases}
a\ge0,\\
D\in\operatorname{Nef}(X/S),\\
D+aL\in\operatorname{Nef}(X/S).
\end{cases}
\tag{14}
\]

Necessity of a≥0 follows on a p-fibre curve. The fixed section s gives necessity of D nef. Let C be an irreducible curve in X contracted over S. If C is not contained in Supp(div σ), restriction of the nonzero section σ to the normalization of C gives

\[
rL\cdot C\ge0,
\]

so (D+aL)·C≥0 already. If C lies in Supp(div σ), the quotient to L defines the vertex section over C with all u_j=0. It lies on Z because σ vanishes there, and H restricts to L on this section. Nefness on that curve gives (D+aL)·C≥0. These two cases prove necessity for every actual contracted curve.

Conversely let Γ be an irreducible curve of Z contracted over S and normalize it. The pullback of the ambient quotient is a surjection

\[
\mathcal O_{\widetilde\Gamma}^{r-1}
\oplus(p|_{\widetilde\Gamma})^*L
\longrightarrow H|_{\widetilde\Gamma}.
\]

At least one summand maps nontrivially. A nonzero map of line bundles on a smooth projective curve gives

\[
\deg H|_{\widetilde\Gamma}
\ge
\min\{0,\deg(p|_{\widetilde\Gamma})^*L\}.
\tag{15}
\]

If Γ maps to a curve C, the right degree uses the positive degree of Γ→C. Combining (15) with a≥0 gives

\[
(aH+p^*D)\cdot\Gamma
\ge
\min\{p^*D\cdot\Gamma,\ p^*(D+aL)\cdot\Gamma\}
\ge0.
\]

If Γ maps to a point of X, nefness follows directly from H being p-ample and a≥0. This proves (14) for all real classes, without a rational-density substitute at a boundary.

The formula also explains a possible later route: if L is nef over S, the third condition is redundant, so Nef(Z/S)=p*Nef(X/S)+R_{\ge0}H. For general effective L it is not redundant. This note does not assume that −K_X is nef merely because Δ is effective.

## 5. The full Cox ring and a precise finite-generation equivalence

For this section assume X is smooth projective, Pic(X) is free of finite rank, and Pic(X)_Q=N^1(X)_Q. Choose a basis of Pic(X), and fix tensor-compatible representatives for its line bundles; this fixes the usual Cox multiplication. By (8), adjoining H gives a basis of Pic(Z).

View σ as the homogeneous element of Cox(X) in degree rL determined by the chosen trivializations. Then (11), all its negative-m vanishings, and compatibility of its monic normal forms give an isomorphism of Pic(X)⊕ZH-graded algebras

\[
\operatorname{Cox}(Z)
\simeq
\frac{\operatorname{Cox}(X)[u_1,\ldots,u_{r-1},v]}
{(u_1^r+\cdots+u_{r-1}^r+\sigma v^r)}.
\tag{16}
\]

The degrees are

\[
\deg u_j=H,\qquad
\deg v=H-L,\qquad
\deg \sigma=rL.
\tag{17}
\]

Thus all terms of the relation have degree rH. This is a description of every section in every Picard degree, including negative coordinates in the chosen base basis. It is not just a subalgebra generated by some visible sections. Injectivity follows from uniqueness of monic division in u_1, and surjectivity from (11).

If Cox(X) is finitely generated, (16) proves the same for Cox(Z). Conversely the coefficient of H gives Cox(Z) a nonnegative integer grading, and

\[
\operatorname{Cox}(Z)_{\deg_H=0}=\operatorname{Cox}(X).
\tag{18}
\]

A finitely generated nonnegatively graded algebra has finitely generated degree-zero algebra: replace a finite generating set by its homogeneous components; a monomial of total degree zero uses only degree-zero generators. Hence

\[
\operatorname{Cox}(Z)\text{ is finitely generated}
\quad\Longleftrightarrow\quad
\operatorname{Cox}(X)\text{ is finitely generated}.
\tag{19}
\]

The comparison Pic(Z)_Q=N^1(Z)_Q follows from (8)–(9) and the corresponding hypothesis on X. Both spaces are Q-factorial. Applying Hu–Keel Proposition 2.9, with the equivalent full Picard-lattice convention for Cox rings, gives

\[
Z\text{ is a Mori dream space}
\quad\Longleftrightarrow\quad
X\text{ is a Mori dream space}.
\tag{20}
\]

This also identifies the exact obstruction to using the suspension as an automatic finite-generation argument. Its nonnegative grading retains the whole old Cox ring as degree zero. Merely producing a zero-boundary hypersurface does not pay any missing finite-generation premise for the original source.

The free-Picard and smooth-base assumptions in this section avoid a separate torsion/Weil-Cox descent argument. Equation (20) is not asserted here for an arbitrary nonfactorial base or for a Cox ring with unstated torsion conventions. The earlier Q-factoriality result has the broader scope stated in §2.

## 6. The full package for a projective Mori dream source

This section records the exact consequence needed for (20), including nonfactorial weak models and the original base. The standard Mori dream inputs are Hu–Keel Definition 1.10 and Proposition 1.11, and Okawa Theorem 1.1. The bookkeeping of actual groups and targets below is part of the deduction.

Let V be a Q-factorial projective Mori dream space and let (V,B) be any klt real pair eligible for the original numerically neutral problem. A fixed morphism V→S is allowed. S may be any admissible quasi-projective original base; the source is projective as an absolute variety in this section. All its birational projective weak models over S are then projective absolute varieties over the proper image of V in S.

### 6.1. Both ordinary effective domains on V

There are finitely many SQMs

\[
f_i:V\dashrightarrow V_i
\tag{21}
\]

whose nef cones are generated by semiample Cartier classes and cover the entire closed movable cone. The effective cone is generated by finitely many actual effective divisors, for example the homogeneous Cox generators. Consequently

\[
\operatorname{Eff}(V)=\overline{\operatorname{Eff}}(V),\qquad
\operatorname{Nef}(V)\subset\operatorname{Eff}(V),\qquad
\overline{\operatorname{Mov}}(V)\subset\operatorname{Eff}(V),
\tag{22}
\]

and all three are rational polyhedral. These statements concern finite sums: a nonnegative real combination of the finitely many genuine effective generators is again a finite such sum.

The faithful numerical image of Aut(V,B) is finite. Indeed it permutes the finitely many extremal rays of the pointed full-dimensional nef cone, and an integral lattice automorphism preserving a ray sends its primitive lattice generator to itself. An element fixing all these generators acts identically. The same reasoning with the pointed, full-dimensional closed movable cone proves finiteness of the numerical image of PsAut(V,B). There is no enlargement from either actual coefficient-preserving group to an arithmetic group.

For a finite faithful rational group G preserving a full-dimensional rational polyhedral cone C, choose a G-invariant rational positive definite form and a rational vector x_0 in the interior of C with trivial stabilizer. Such a vector exists because the fixed subspaces of the finitely many nonidentity transformations form a finite union of proper linear subspaces. The cone

\[
\Pi=\{x\in C:\langle x,x_0\rangle
\ge\langle x,gx_0\rangle\text{ for every }g\in G\}
\tag{23}
\]

is rational polyhedral and its translates cover C, by taking a maximum in a finite orbit. Since the form is invariant and positive definite, x_0 satisfies every nonidentity inequality strictly: its scalar product with itself exceeds that with any different orbit vector of equal norm. Hence Π has nonempty interior. At every interior point of Π these same inequalities are strict, since their linear forms are nonzero. Thus a nonidentity closed translate misses the interior of Π. This is the ordinary domain convention used in the original task. The argument still applies when C has lineality; it needs no strict convexity. If the cone spans a proper subspace, carry out the construction on that subspace with the faithful image there. Dimension zero has trivial faithful group and is immediate.

Apply this to the actual finite images and the cones in (22). It gives A and B, with the required ordinary overlap condition.

### 6.2. Why the same conclusion holds over the original S

Use the actual quotient map q:N^1(V)_R→N^1(V/S)_R. Since V is projective, every relative line bundle class is in this quotient, without asserting that the kernel consists of base pullbacks.

The relative movable cone is q of the absolute one. In one direction this is immediate. In the other, a relatively generated moving system becomes globally moving after twisting its coherent relative section sheaf by a sufficiently large power of an ample line bundle on the quasi-projective S; the twist changes no relative class. Apply this to the defining movable Cartier classes and pass to closure. The image of the absolute rational polyhedral cone is closed, so

\[
\overline{\operatorname{Mov}}(V/S)=
q\bigl(\overline{\operatorname{Mov}}(V)\bigr).
\tag{24}
\]

Also

\[
\operatorname{Nef}(V/S)=q(\operatorname{Nef}(V)).
\tag{25}
\]

Here is a finite-cone proof of the potentially delicate direction. The absolute curve cone is rational polyhedral, and its extremal rays are generated by actual curves: take a semiample divisor in the relative interior of the dual nef facet and a curve in one of its nontrivial fibres. Choose such a curve on each extremal ray. A relative nef class D has nonnegative degree on every chosen curve contracted over S. If A is ample on S, f*A has strictly positive degree on each of the finitely many other chosen curves. Thus D+tf*A is absolutely nef for one sufficiently large t. This proves (25) even if the relative numerical kernel is larger than the base-pullback subspace.

The same twisting argument or the definition by actual divisors gives Eff(V/S)=q(Eff(V)); each rational generator is effective after a base twist. Hence both cones in (24)–(25) lie in the actual finite-sum relative effective cone.

The actual over-S groups are subgroups of the corresponding absolute groups, and their numerical actions on the relative quotient are images of the already finite absolute actions. Formula (23) therefore supplies their ordinary domains, including when a relative movable cone has lineality. No finite Stein base replaces S.

### 6.3. Every nonextracting weak model is reached by one of finitely many maps

Let φ:V⇢W be any of the original nonextracting weak models, with W normal and projective; W need not be Q-factorial. Take a common resolution a:R→V, b:R→W and an ample Cartier divisor A on W. Put

\[
D=a_*b^*A.
\]

It is Q-Cartier because V is Q-factorial. The system induced by multiples of A has no fixed prime on V, so D is movable. After a Cartier multiple, the full section rings agree:

\[
R(V,D)=R(W,A).
\tag{26}
\]

Indeed a rational function giving a section on W pulls back to an effective divisor on R and then pushes to an effective divisor on V. Conversely every prime of W has its corresponding prime on V because φ is nonextracting, and their divisor inequalities force the section condition on W. Both inclusions apply in every positive degree; exceptional primes on V impose no extra condition on pulled-back sections.

On some V_i from (21), D is nef and semiample. Its morphism has target Proj R(V,D)=W, and therefore

\[
V\dashrightarrow V_i\longrightarrow W
\tag{27}
\]

is the original marking up to its unique target isomorphism. There are only finitely many such contraction maps from the finitely many V_i: their semiample contractions are indexed by the finitely many faces of their nef cones. This argument includes divisorial and nonfactorial W. It does not infer their finiteness merely from a list of small models.

For any further connected projective contraction W→T to a normal target, compose with V_i→W. This is a connected contraction from V_i, hence is again one of those finite face maps. Thus all the original W and all their T lie in a finite list of marked target maps up to target isomorphism. If boundary labels are retained, the boundary on W is the pushforward of the one fixed B along its marking, so the same target isomorphism preserves every coefficient.

For maps over the specified S, the target isomorphism is automatically over S. Both maps to S agree after composition with the dominant map from V, and equality extends on the integral normal target. This proves the original-base statement, rather than the invalid inference that finite absolute underlying varieties alone imply finite varieties with arbitrary S-structure.

### 6.4. A on every normal target, and B on every weak model

Let π:V_i→T be any connected contraction just obtained. In the rational polyhedral nef cone of V_i, the classes zero on every π-contracted curve form a rational face F. Each rational extremal generator of F is semiample. Its associated morphism is constant on every connected π-fibre: otherwise a positive-dimensional projective image contains a curve, and a curve upstairs mapping onto it has positive degree. The morphism therefore factors through T, and a positive multiple of the generator is the pullback of a semiample Cartier divisor on T. Consequently

\[
\pi^*\operatorname{Nef}(T)=F,
\tag{28}
\]

with all rational rays semiample and actually effective after a positive multiple. Surjective pullback is injective on N^1(T). This proves that the entire nef cone of T is rational polyhedral and effective. Its actual automorphism group has finite faithful numerical image by the primitive-ray argument, so (23) proves A on T. The same finite curve/twisting argument as in §6.2 proves A over the original S. This proof never assumes that a numerically fibre-trivial line bundle descends for an arbitrary morphism: semiampleness on the Mori dream source supplies that descent.

For a Q-factorial W in (27), Okawa Theorem 1.1 says that the surjective image W of the Mori dream V_i is itself a Mori dream space. Hence §§6.1–6.2 apply to its actual coefficient-preserving groups.

For a nonfactorial weak W, take a projective small Q-factorialization \(\widetilde W\to W\) of its klt pair. It creates no prime divisor, so the composite marking V⇢\(\widetilde W\) is still nonextracting. Applying (27) to this marking produces some Mori dream V_j→\(\widetilde W\). Okawa then makes \(\widetilde W\) a Mori dream space. The intrinsic-Weil identification and actual codimension-one group comparison in I002 transfer its B statement precisely to W. Every pseudo-automorphism of W lifts by composition with the two small maps to an actual pseudo-automorphism of \(\widetilde W\); it is a subgroup action on the same Weil numerical space.

The known literal obstruction to a Cartier PsAut action on an arbitrary nonfactorial W is not contradicted. The conclusion on such W is exactly the intrinsic-Weil repair already separated in the original research record.

## 7. A completely explicit smooth subfamily

Take X=P^1, L=O_{P^1}(2), choose r≥5, and let σ be a degree-2r homogeneous polynomial with 2r distinct zeros. Put Δ=(1/r)div σ. Then (X,Δ) is klt and K_X+Δ is Q-linearly trivial. The Fermat Z has dimension r−1, and it is smooth: where some u_j is nonzero its fibre derivative is nonzero; at a vertex over a zero of σ, the simple base zero gives a nonzero base derivative. Adjunction gives K_Z=0.

With B=p*O_{P^1}(1), (12) and (14) become

\[
\operatorname{Eff}(Z)
=\operatorname{cone}(B,H-2B),\qquad
\operatorname{Nef}(Z)
=\operatorname{cone}(B,H).
\tag{29}
\]

Here H is redundant in the first cone because H=(H−2B)+2B. In fact

\[
\overline{\operatorname{Mov}}(Z)=\operatorname{Nef}(Z).
\tag{30}
\]

For an integral class dB+mH, formula (11) says that if d<0 then every section has a positive v exponent. The divisor (v=0) is an irreducible divisor, so such a class cannot be movable. If m<0 there are no sections. Thus every movable integral class has d,m≥0. Conversely B and H are basepoint-free: for H use the globally generated bundle O^{r−1}⊕O(2). Passing to the closed cones proves (30).

The full graded ring is

\[
\mathbb C[x_0,x_1,u_1,\ldots,u_{r-1},v]\big/
\left(\sum u_j^r+\sigma_{2r}(x_0,x_1)v^r\right),
\tag{31}
\]

with degrees deg x_i=B, deg u_j=H, deg v=H−2B. This explicit zero-boundary family therefore has both ordinary domains and the finite weak/connected-target package of §6. It provides a test of every twist in the general calculation. The argument does not use a finite numerical sample as a replacement for a proof.

## 8. What is paid and what is still unpaid

The new structural facts are the complete class-group computation at r≥5, the consequent Q-factoriality of the original coarse Fermat model, the exact finite-real effective cone and nef cone in the Gorenstein case, and the full Cox presentation with its two-way finite-generation equivalence. Once independently checked, the first fact removes the need to choose a small Q-factorialization when using this higher-degree source in R025.

The Mori dream consequence is unconditional under its explicitly stated base/Picard assumptions. Its extension to all original weak markings and normal connected targets is proved in §6 with actual groups and actual relative numerical spaces.

The following are not conclusions of this note:

* finite generation of the original Cox ring for a general log Calabi–Yau source;
* a polyhedral orbit cover of the general Fermat movable cone under its full actual group;
* the full arbitrary-dimensional zero-boundary core;
* elimination of the original nonfactorial Cartier-action obstruction;
* an assertion that all relative bases or all original sources are projective Mori dream spaces.

In particular, (19) is a precise obstruction to solving the general problem by declaring the new hypersurface Mori dream. A next concrete attempt is to use the explicit section algebra to control movable fixed divisors and actual orbit reduction without finite generation, or to exploit the higher-degree Q-factorial source in the original-base face descent. The present Main note adds zero worker rounds.

## 9. Sources and exact dependency records

The class-group, cone, Cox-presentation and scope arguments above are Main's deductions. External facts are used at the following precise interfaces.

* Grothendieck, SGA 2, Exposé XII, Corollaire 3.7, printed p.121 (PDF p.129 in the 2005 retypeset arXiv file): the Picard group of a projective complete intersection of dimension at least three is freely generated by O(1). Its application here is to a smooth generic hypersurface. <https://arxiv.org/pdf/math/0511279>
* Hu–Keel, Mori dream spaces and GIT, arXiv:math/0004017v1: Definition 1.10 and Proposition 1.11 on printed pp.4–5 give the finite semiample SQM fan and its contraction interpretation; Proposition 2.9 on printed p.13 gives the Cox finite-generation characterization. Only these exact statements are used. <https://arxiv.org/pdf/math/0004017>
* Okawa, On images of Mori dream spaces, arXiv:1104.1326v2, Theorem 1.1, printed p.2: a surjective morphism between normal Q-factorial projective varieties sends a Mori dream source to a Mori dream target. Q-factoriality is explicitly retained when invoking this theorem. <https://arxiv.org/pdf/1104.1326>
* Main R024, fermat_zero_boundary_suspension_r024.md, SHA256 2acba4ef1e50ba1d54eff8192fee1577081ceaf816b80aa7f3298f67a952607e: exact construction, canonical singularities, codimension-one fibres and fixed section. A021 supplied its different-author proof review.
* I002, weil_descent_002.md, SHA256 d9e355aafe294fae2880aef984b81628742cc420956a1680a5ee10d6d8f8664b: the separately specified intrinsic-Weil model and actual small-model comparison for nonfactorial weak targets.

Review targets are the integral class-group argument, coefficient signs in (11)–(17), the vertex-curve necessity in (14), the full rather than partial Cox grading, and the nonextracting section-ring and original-base target arguments in §6. No unconditional universal result is inferred from an approved special case.

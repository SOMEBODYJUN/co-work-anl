# Main R025 — actual nef and movable face descent for the Fermat construction

Author: `/root` (Boss2 Main). Status: **candidate, awaiting a fresh nonauthor mathematical check**. The results are conditional transfers of cone conjectures. They do not establish the zero-boundary source conjecture. They retain finite-real-sum effectivity and the faithful image of the actual coefficient-preserving group.

## 1. Statement and precise hypotheses

All varieties are over `C`. Initially let `X` and `Z` be normal projective varieties, let `X` be Q-factorial, and let

\[
 p_0:Z\longrightarrow X
\]

be a projective contraction. Assume the following.

* `Z` is Q-Gorenstein and klt. Its geometric generic fibre over `X` is smooth, geometrically integral and has `Pic^0=0`.
* For each prime divisor `P` on `X`, there is exactly one prime divisor on `Z` dominating `P`, with multiplicity one in `p_0^*P`. There is no prime divisor on `Z` whose image has codimension at least two in `X`.
* The discriminant of `(Z,0)→X`, defined by generic log canonical thresholds, is a specified rational boundary `Δ`. Every actual automorphism of `(X,Δ)` lifts to an automorphism of `Z`. Every actual pseudo-automorphism lifts in codimension one when the movable assertion is used.

Let `q:Y→Z` be a projective **small Q-factorialization**, and put `p=p_0q`. A terminalization with divisorial exceptional components must not be substituted for this `q`. Let `f:X→S` be a projective morphism to a normal projective variety, keeping this original `S` throughout.

**Nef descent.** If ordinary A holds for `(Y,0)/S` under its actual automorphism group, then ordinary A holds for `(X,Δ)/S` under its full actual automorphism group.

**Movable descent.** Suppose in addition that `S` is a point and `K_Y∼Q0`. If ordinary B holds for `(Y,0)` under its actual pseudo-automorphism group, then ordinary B holds for `(X,Δ)` under its full actual pseudo-automorphism group.

There is also a conditional relative movable version: the same proof works for Q-factorial `X` over projective `S` if the closed relative movable cone on `Y` is pointed and the pseudo-automorphisms being used are crepant. Pointedness is not asserted automatically. The closed-cone pullback equality itself is proved for singular Q-factorial `X` in §6.

The hypotheses hold for the absolute rational Fermat construction in Main R024, with `r≥4`: the generic fibre is a smooth degree-`r` Fermat hypersurface in `P^{r−1}`, of dimension `r−2≥2`, and hence has `Pic^0=0`. Its canonical divisor is trivial. All statements below depend on the exact R024 construction remaining valid after its separate nonauthor audit.

For the nef assertion, absolute triviality in R024 allows any prescribed projective `S` by composition. A new genuinely relative Fermat construction may also be inserted into this abstract criterion once its hypotheses have been proved. No unreviewed relative construction is an operative dependency of this note.

## 2. The vertical divisor and numerical kernel lemma

Fix a relatively ample line bundle on the generic fibre `Y_η` of `p`. Its degree pairing defines a rational functional

\[
 \ell(D)=D|_{Y_\eta}\cdot A_\eta^{d-1},
 \qquad d=\dim Y-\dim X.
 \tag{1}
\]

For `d=0` one may instead omit this lemma and use the birational identification, but the application here always has `d≥2`. Equation (1) is well defined on the actual curve-numerical space `N^1(Y/S)`: generic-fibre intersections specialize to curves in fibres of `Y→X`, all contracted over `S`. Numerical triviality over `S` therefore kills them. One may choose `A_η` as the restriction of a very ample divisor on `Y`.

The geometric generic fibre is unchanged by a small modification: its smoothness makes its local rings factorial, and a projective small birational morphism to a locally factorial variety is an isomorphism. Thus `Y_η=Z_η` here.

Smallness adds no prime divisors. Consequently every vertical prime of `Y→X` is the unique prime `E_P` over a prime `P⊂X`, and

\[
 E_P=p^*P
\tag{2}
\]

as Q-Weil divisors, since the coefficient at its generic point is one. There is no component supported over codimension two. Equation (2) uses Q-factoriality of `X` to form the Q-Cartier pullback.

If `D≥0` is an effective R-divisor on `Y`, then `ℓ(D)≥0`, with equality exactly when all its prime components are vertical. Thus a class in the *finite-sum* effective cone with `ℓ=0` has an effective representative of the form `p^*D_X`, where `D_X≥0` is an R-divisor on `X`. Q-factoriality expresses each of the finitely many primes of `D_X` as a positive rational multiple of an effective Cartier divisor. We have proved the exact equality

\[
 \operatorname{Eff}(Y/S)\cap\ker\ell
   =p^*\operatorname{Eff}(X/S).
\tag{3}
\]

No pseudo-effective closure appears in (3). It is also not a claim that every element of `ker ℓ` is a pullback.

The stronger kernel statement needed on the nef cone is

\[
 \ker\bigl(N^1(Y/S)\longrightarrow N^1(Y_{\bar\eta})\bigr)
      =p^*N^1(X/S).
\tag{4}
\]

To prove it, take a rational Cartier class in the left side and an actual line bundle representing an integral multiple. On the smooth geometric generic fibre, a numerically trivial line bundle is torsion when `Pic^0=0`: the kernel of `Pic→NS/torsion` is then finite. After a further multiple the restriction is geometrically trivial. The map `Pic(Y_η)→Pic(Y_{̄η})` has trivial kernel for geometrically integral proper varieties, by the descent exact sequence and Hilbert 90. Hence that multiple is already trivial over `C(X)`. A rational trivialization produces a rational function on `Y`; subtracting its principal divisor leaves only vertical primes. Equation (2) now proves (4) for rational classes. Both the restriction map and its kernel are rational linear maps/spaces of finite dimension, so this proves (4) over `R` as well.

Pullback is injective on `N^1(X/S)`: for every complete curve `C` on `X` contracted over `S`, a component of `p^{-1}C` dominating `C` contains a complete curve mapping generically finitely to `C`; the projection formula tests the degree on `C`. This is a curve argument. It does not replace relative numerical equivalence by the usually larger quotient modulo divisors from `S`.

If a nef class has `ℓ=0`, its restriction to the generic fibre is nef of zero ample degree, hence numerically zero. Equation (4) applies, and the same curve-lifting argument detects nefness downstairs. Therefore

\[
 \operatorname{Nef}(Y/S)\cap\ker\ell
      =p^*\operatorname{Nef}(X/S).
\tag{5}
\]

Combining (3) and (5), the full actual effective nef cone downstairs is an exposed rational face upstairs:

\[
 F_A=\bigl(\operatorname{Nef}(Y/S)\cap\operatorname{Eff}(Y/S)\bigr)
             \cap\ker\ell
       =p^*\bigl(\operatorname{Nef}(X/S)\cap\operatorname{Eff}(X/S)\bigr).
\tag{6}
\]

Its span is `p^*N^1(X/S)`, since the relatively ample cone has that span and its classes have effective representatives after an ample twist from the projective base.

## 3. The convex face argument, including all real boundary points

Here is the precise convex step. Let `C` be a closed, pointed, full-dimensional convex cone in a rational vector space with lattice `L`; put `C_+=cone(C∩L_Q)`. Let `C_e⊂C` be an invariant convex cone containing the interior of `C`, and suppose an integral group `Γ` has a rational polyhedral cone `Π⊂C_e` with `ΓΠ=C_e`.

Since `Π⊂C_+` and `ΓΠ` contains `int C`, Looijenga's Proposition–Definition 4.1 implies

\[
 C_e=\Gamma\Pi=C_+.
\tag{7}
\]

Let `F` be a closed face of `C` with rational span, and suppose its relative interior meets `C_e`. The restriction of its stabilizer `Γ_F` to `span F` is of polyhedral type. We give the finite-face reduction explicitly.

Every point of `relint F` is a convex combination of rational points of that relative interior, because `span F` is rational. Hence `relint F⊂C_+`. For `x∈relint F`, (7) puts `x` in some `γΠ`. Let `τ` be the minimal face of `Π` whose relative interior contains `γ^{-1}x`. The smallest face of `C` containing `γτ` is exactly `F`; a face of a convex cone contains all of a segment when it contains an interior point of that segment. There are only finitely many choices of `τ`. For each occurring choice select one `γ_τ` taking its smallest ambient face to `F`. Then `γγ_τ^{-1}∈Γ_F`, and

\[
 \Gamma_F\left(\sum_\tau\gamma_\tau\tau\right)
       \supset\operatorname{relint}F.
\tag{8}
\]

The cone inside parentheses is a rational polyhedral cone in `F∩C_+`. The group preserves the lattice `L∩span F`. Applying Proposition–Definition 4.1 in `span F` extends (8) to *all* of `F_+=F∩C_+`, not merely rational classes or its interior. Passing to the faithful restriction removes the kernel. Proposition 4.6 allows any commensurable actual integral group, and Application 4.14 gives an ordinary rational polyhedral fundamental domain.

For the last ordinary assertion, choose a rational dual-interior point with trivial stabilizer in the faithful action. Such a point exists: proper discontinuity in the interior gives only finitely many possibly fixing elements in a sufficiently small compact neighbourhood, and a rational point can avoid their proper fixed subspaces. The resulting domain has `γΠ∩int Π=∅` for every nonidentity numerical action. Thus it has the convention required in the original statement, including boundary points of a translate.

This paragraph is not applied to a relative closed movable cone containing a line. Pointedness in this argument is an explicit hypothesis, whereas the relative nef cone is pointed by its very curve-numerical definition.

## 4. Finite small Q-factorializations and regular lifts

For a projective klt Q-Gorenstein `Z`, the projective small Q-factorializations of `Z`, with their marking over `Z`, form a finite set. Here is the argument needed for the lift, including why an arbitrary choice of small model does not force every lift to be regular.

Start with `q:Y→Z`, and choose a `q`-ample Cartier divisor `A`. For an ample `H` on `Z` and a sufficiently large integer `m`, the sheaf `q_*O_Y(−A)⊗O_Z(mH)` has a nonzero section. Its pullback gives

\[
 E\geq0,\qquad E\sim q^*(mH)-A.
\]

For small rational `ε>0`, `(Y,εE)` is klt. Since `q` is small and `Z` is Q-Gorenstein, `K_Y=q^*K_Z`, so

\[
 -(K_Y+\varepsilon E)\equiv_Z\varepsilon A
\]

is ample over `Z`. On each affine open set of `Z`, `Y` is therefore of Fano type over that affine set. The relative Mori dream space conclusion of BCHM, Corollary 1.3.1 in arXiv v2, gives finitely many small Q-factorial models there. Every other projective small Q-factorialization of `Z` is such a small model of `Y`. A finite affine cover gives finitely many possible lists of restrictions. Marked isomorphisms over overlaps are unique on a common dense open, hence glue uniquely on normal varieties; this gives the asserted global finiteness. In this version of BCHM, Corollary 1.3.2 is a different statement and is not the citation being used.

Let `G` be the group of actual automorphisms of `Z` lying over members of `Aut(X,Δ)/S`, retaining both the map on `Z` and its base map. Its projection onto `Aut(X,Δ)/S` is surjective by the lift hypothesis. It acts on the finite set of marked small Q-factorializations. The stabilizer of the chosen `Y` is finite index in `G` and acts regularly on `Y`. Its image in `Aut(X,Δ)/S` is consequently finite index. The choice of a scalar root in an individual Fermat lift need not define a group section; this argument needs only the actual group of all lifts and its surjection.

## 5. Nef face stabilizers are actual original-base automorphisms

Suppose `g∈Aut(Y)/S` preserves the face (6) numerically. Take a relatively ample Cartier divisor `H_X` on `X`. Its pullback is in `relint F_A`. Thus `g^*p^*H_X` is numerically `p^*h` for a relatively ample real class `h` on `X`.

The line bundle `g^*p^*H_X` is relatively semiample and defines the contraction `p∘g`. Its contracted curves are exactly the curves contracted by `p`, by (5) and the relative ampleness of `h`. Every fibre of either contraction is connected and projective. A morphism which contracts all curves in such a fibre has point image: a positive-dimensional projective image contains a curve, and cutting its preimage supplies a curve with nonconstant image. Rigidity and normality therefore give factorizations in both directions and an actual isomorphism `α:X→X` over the same `S` such that

\[
 p\circ g=\alpha\circ p.
\tag{9}
\]

Because `q` is crepant, it does not change the generic thresholds defining the discriminant. Equation (9) and the invariance of log canonical thresholds under isomorphism give `α_*Δ=Δ`, with its exact coefficients. Thus every regular face-stabilizing action descends to the actual required group. Conversely, §4 shows that the descending image contains a finite-index subgroup of that full group.

Assuming A for `Y/S`, equations (5)–(7) and the face argument in §3 give polyhedral type on `F_A` for its actual regular stabilizer. The injection `p^*` identifies this with the actual downstairs cone. Its image is commensurable with the full downstairs group by §4 and (9). The ordinary-domain conclusion in §3 proves the stated nef transfer.

For a modified discriminant `Δ+f^*B/r`, one may replace the coefficient-recovery sentence only after proving that `Δ` is intrinsically recovered from it and that the correct full group has finite-index lifts. This note does not assume those assertions without proof.

## 6. A norm proof of closed-movable descent over a Q-factorial base

This section proves, for the Q-factorial `X` of §1,

\[
 \overline{\operatorname{Mov}}(Y/S)\cap p^*N^1(X/S)
       =p^*\overline{\operatorname{Mov}}(X/S).
\tag{10}
\]

It works over projective `S` and does not presume pointedness. The latter is needed only when applying §3. The proof uses norms of **actual** divisors rather than presuming that `D↦p_*(D·A^d)` descends to a linear map on the numerical space over a singular `X`.

The easy inclusion uses the absence of divisors over codimension two. A Cartier linear system with no fixed divisors on `X` pulls back to one with no fixed divisors on `Y`: every prime on `Y` maps either onto `X` or onto a prime on `X`, and a general member avoids its generic point. Relative systems can first be made global by twisting with a sufficiently ample divisor from `S`. Passing to cones and then their closures gives this inclusion.

For the converse we need the following elementary passage from numerical movability to actual R-linear systems.

**Perturbation lemma.** On a projective Q-factorial variety `V→S`, let `D` be an actual R-Cartier divisor whose class is in `overline{Mov}(V/S)`, and let `A` be ample. For every `ε>0`, there is a real `t` and a fixed ample Cartier divisor `H_S` on `S` such that

\[
 D+\varepsilon A+t f_V^*H_S
      \sim_{\mathbb R}\sum_{j=1}^k a_j M_j,
 \qquad a_j\geq0,
\tag{11}
\]

where the `M_j` are actual Cartier divisors with no fixed prime components. If `S` is a point, take `t=0`.

To prove this, the ample cone lies in the interior of the convex movable cone, and a convex cone has the same interior as its closure. Hence `[D+εA/2]` belongs to the finite-sum movable cone. Choose an actual finite positive R-sum `M` of relatively moving Cartier divisors with this numerical class. After suitable twists from `S`, all its finitely many systems can be made global and moving; these twists change no relative class. The actual R-divisor

\[
 N=D+\varepsilon A/2-M
\]

is numerically zero over `S`. Thus `N+εA/2` is relatively ample. Adding a sufficiently large multiple of `f_V^*H_S` makes it ample on `V`. An ample R-divisor is an actual positive R-combination of ample Q-divisors: in the finite rational vector space spanned by its Cartier components, take a small rational simplex in the open ample locus containing its coefficient vector. Each of these ample Q-divisors has a basepoint-free positive Cartier multiple. This proves (11). The numerical-trivial part is absorbed by an ample perturbation; it is not assumed R-linearly trivial. Only finitely many summands are used for each `ε`.

Now represent an arbitrary real downstairs class by an actual R-Cartier divisor `L` and assume `p^*L∈overline{Mov}(Y/S)`. Fix a very ample Cartier divisor `A` on `Y`, put `d=dim Y−dim X`, and set

\[
 c=\deg(A^d|_{Y_\eta})>0,
 \qquad H=p_*(A^{d+1})\in\operatorname{CH}_{\dim X-1}(X).
\tag{12}
\]

The symbol `H` denotes a **fixed divisor linear-equivalence class**. On normal `X`, rational equivalence of codimension-one cycles is Weil linear equivalence. Q-factoriality supplies a Q-Cartier representative of `H`. We do not construct a numerical map for arbitrary divisors on `Y`.

Apply (11) to `D=p^*L`. For this finite list of moving Cartier divisors `M_j`, choose a general complete intersection `W` of `d` members of `|A|`. It is normal and integral, maps generically finitely onto `X` with degree `c`, and meets each of the finitely many base loci in codimension at least two in `W`. The choice also avoids all the finitely many components needed to restrict the actual divisors and principal functions in (11). These are repeated Bertini statements. When `dim X=1`, this gives a normal curve; when `dim X=0`, the downstairs numerical space is zero. Write `π:W→X`.

For a moving `M_j`, the restricted sections have no common prime on `W`. Their pushed effective divisors are linearly equivalent on `X`, since

\[
 \pi_*\operatorname{div}(u)
       =\operatorname{div}\bigl(\operatorname{Nm}_{\mathbb C(W)/\mathbb C(X)}u\bigr).
\tag{13}
\]

This identity holds for a proper generically finite morphism, with no flatness requirement; see Stacks, Lemma 42.18.1. For any prime `P` of `X`, only finitely many primes on `W` dominate it, and a member can avoid all of them. Its pushforward therefore avoids `P`. The complete Weil linear system of this common class has no fixed prime component. After multiplying by a Q-factorial Cartier index, it is a moving Cartier class on `X`.

Restriction and norm pushforward are additive on these divisor linear-equivalence classes and extend R-linearly. The projection formula gives

\[
 \pi_*\bigl((p^*L)|_W\bigr)=cL,
 \quad
 \pi_*(A|_W)\sim H,
 \quad
 \pi_*\bigl((f_Y^*H_S)|_W\bigr)=c f_X^*H_S.
\tag{14}
\]

Consequently (11) yields

\[
 c[L]+\varepsilon[H]\in\operatorname{Mov}(X/S)
 \qquad\text{for every }\varepsilon>0.
\tag{15}
\]

Although `W` can depend on `ε` and on the finite systems in (11), the class `H` in (12) does not: complete intersections of members of `|A|` have the same Chow class, proper pushforward preserves rational equivalence, and codimension-one rational equivalence on `X` is linear equivalence. Hence letting `ε→0` in (15) puts `[L]` in `overline{Mov}(X/S)`. This proves (10) for **all real** classes, without approximating an irrational face by hypothetical rational points inside that face.

For use of §3, we also identify the full closed exposed face. Restriction sends a moving class on `Y` to a moving or trivial class on the smooth generic `p`-fibre. Thus it sends the closed movable cone into that fibre's pseudo-effective cone. Ample degree is strictly positive on any nonzero pseudo-effective divisor class there. More explicitly, for a basis `D_i` of its numerical divisor space choose `m_i` with `m_i A±D_i` ample. Effective classes `E` satisfy

\[
 |E\cdot D_i\cdot A^{d-2}|
      \leq m_i E\cdot A^{d-1}.
\]

The inequality survives closure. The Hodge index theorem makes the pairing with the `D_i` nondegenerate, so zero ample degree forces the class to vanish. Equation (4), followed by (10), proves

\[
 \overline{\operatorname{Mov}}(Y/S)\cap\ker\ell
       =p^*\overline{\operatorname{Mov}}(X/S).
\]

Its span is the rational space `p^*N^1(X/S)`. Combining this with the exact finite-sum equality (3) gives

\[
 F_B=\bigl(\overline{\operatorname{Mov}}(Y/S)\cap\operatorname{Eff}(Y/S)\bigr)
          \cap\ker\ell
       =p^*\bigl(\overline{\operatorname{Mov}}(X/S)\cap\operatorname{Eff}(X/S)\bigr).
\tag{16}
\]

This is an all-real equality of the requested cones, including the actual effective boundary. No pseudo-effective closure is substituted for `Eff`.

## 7. Pseudo-automorphisms preserving the face descend to the actual group

Assume now that pseudo-automorphisms of `Y` under consideration are crepant; this holds in the absolute application with `K_Y∼Q0`. Suppose `g∈PsAut(Y)/S` preserves the face (16) numerically. This face spans `p^*N^1(X/S)`, so its span is preserved too.

Choose a sufficiently ample line bundle `H` on `X` and sections whose ratios generate `C(X)`. Their pullback divisors are effective and have `ℓ=0`. Each strict transform under `g` again has class in `p^*N^1(X/S)`, hence `ℓ=0`, and is effective. By the *divisor-level* proof of (3), it is vertical for `p`.

Consequently the transformed ratios restrict to rational functions without zeros or poles on the geometric generic fibre. That fibre is geometrically integral and proper, so these functions belong to `C(X)`. Applying the argument to `g^{-1}` as well gives

\[
 g^*C(X)=C(X).
\tag{17}
\]

Thus `g` induces a birational map `α:X⇢X` over the original `S`. It is a pseudo-automorphism. Indeed, for each base prime `P`, the prime `E_P=p^*P` has class in the preserved pullback span. Its transform is an effective prime of zero `ℓ`, hence is exactly `E_{P'}` for a base prime `P'`. Multiplicity one in (2) says that the corresponding valuation on `C(X)` is the primitive valuation of `P'`. Applying the same reasoning inversely proves that all base prime valuations are permuted in both directions; no base prime is extracted or contracted.

For the coefficient assertion, one must use crepancy, not just the fact that `g` is defined outside codimension two. Under the crepant identification of divisorial valuations, the discrepancies of `(Y,0)` and the orders of the transformed base prime agree. Thus the generic thresholds agree and `α_*Δ=Δ` exactly. In the absolute `K_Y∼Q0` case, crepancy also follows directly by taking a pluricanonical global generator: its pullback by a pseudo-automorphism is a scalar multiple, and the equality on a common resolution identifies all discrepancies.

Conversely, each actual `α∈PsAut(X,Δ)` lifts to a pseudo-automorphism of `Z` by hypothesis. The induced birational map on any small `Y` is again a pseudo-automorphism: `Y` and `Z` have precisely the same prime divisorial valuations. It stabilizes (16). Hence the numerical action of the face stabilizer downstairs is **exactly** the faithful image of `PsAut(X,Δ)` in the absolute setting. If only a finite-index lifting statement is available, commensurability suffices instead.

For `S=point`, the closed movable cone is full dimensional and pointed, being contained in the pointed pseudo-effective cone and containing the ample cone. Apply §3 to B on `Y`, the exposed face (16), and the group just identified. This proves B on `(X,Δ)` with its full actual group. Under the additional pointedness and crepancy hypotheses stated in §1, the same reasoning proves the relative version.

## 8. What is paid and what remains open

The new ingredients are the exact finite-real effective face, the genuine regular-group comparison through **finitely many small Q-factorializations**, the all-real norm argument over a singular Q-factorial base for the **closed** movable cone, and the field-and-prime argument for an arbitrary face-stabilizing pseudo-automorphism. They address the A/B-descent gaps explicitly left in Main R024 within the scope above.

The following are still unpaid here.

1. A or B for the higher-dimensional zero-boundary source `Y` itself. The argument is a reduction, not a universal cone-cover proof.
2. A general relative Fermat construction when `K_X+Δ` has a genuine base twist, and simultaneous real-boundary rationalization with all required actual groups. These are not inferred from the absolute construction.
3. Extending the cone arguments without Q-factoriality. In §6 norm pushforward yields a Weil divisor; a Cartier multiple on the base is supplied precisely by Q-factoriality. No numerical pushforward on an arbitrary singular Cartier space is presumed.
4. Removing the pointedness proviso from the relative movable application. A relative closed movable cone can require a separate treatment of its linear part. The relative nef proof does not encounter that problem.
5. Original Cartier-space pseudo-actions on non-Q-factorial models. The previously established obstruction remains; this note only uses Q-factorial source spaces and does not silently replace them with an intrinsic Weil model.

No worker round is counted for this Main note or its future audit. All unrestricted original A/B/C obligations remain OPEN.

## 9. Dependencies and primary sources

**Operative local dependency.** Main R024, `research/workspaces/ultimate-boss2-20261129/main/fermat_zero_boundary_suspension_r024.md`, SHA256 `2acba4ef1e50ba1d54eff8192fee1577081ceaf816b80aa7f3298f67a952607e`; freeze `MKC-B2-FERMAT-ZERO-BOUNDARY-SUSPENSION-MAIN-R024-V1`, canonical revision `cf266adf0f4941bb80852704082b5acad9e8ca96d367d663163fee30d1d9d230`. The abstract criterion in §§1–7 is otherwise proved here.

* E. Looijenga, *Discrete automorphism groups of convex cones of finite type*, [arXiv:0908.0165v2](https://arxiv.org/pdf/0908.0165v2), Proposition–Definition 4.1, Proposition 4.6 and Application 4.14; the precise statements were checked in the primary PDF. The finite-face argument (8) is written out rather than attributed to a stronger unstated face theorem.
* C. Birkar, P. Cascini, C. Hacon and J. McKernan, *Existence of minimal models for varieties of log general type*, [arXiv:math/0610203v2](https://arxiv.org/pdf/math/0610203v2), Corollary 1.3.1 (relative Mori dream spaces for Q-factorial dlt log Fano pairs over an affine base), together with the small Q-factorialization result of Corollary 1.4.3.
* The Stacks Project, [Tag 02RS, Lemma 42.18.1](https://stacks.math.columbia.edu/tag/02RS): proper generically finite pushforward of a principal divisor is the divisor of the field norm. The statement and its codimension-one reduction were checked directly. The proper pushforward and Cartier-intersection projection formula used in (12)–(14) are the standard Chow-cycle operations; no smooth-base operational class is required.

The original mission, definitions and formulation-precision pins, and the unmodified full A/B/C goal, are inherited from this RUN. This note neither changes them nor counts a conditional transfer as a completed universal theorem.

# Main R024 — a zero-boundary Fermat construction for rational klt Calabi–Yau pairs

Author: `/root` (Boss2 Main). Status: **candidate; a fresh nonauthor mathematical review is required**. This note proves a construction and a conditional transfer of unmarked finiteness. It does not prove the zero-boundary cone conjecture, the original general relative conjecture, or the nef/movable transfer discussed in §9.

## 1. Exact statement and scope

Work over the complex numbers. Let `(X,Δ)` be a projective klt pair with an effective **rational** boundary and

\[
K_X+\Delta\sim_{\mathbb Q}0. \tag{1}
\]

Initially assume that `X` is Q-Gorenstein (Q-factorial suffices). Choose an integer `r≥4` such that `rΔ` is integral and `r(K_X+Δ)` is principal. There is a projective morphism

\[
p:Z_r(X,\Delta)\longrightarrow X \tag{2}
\]

with the following properties.

1. `Z_r` is normal, Gorenstein and canonical, with **Cartier linearly trivial** canonical divisor. Its dimension is `dim X+r−2`.
2. The morphism is surjective with connected fibres. Over the smooth locus of `X` it is flat; all its fibres have pure dimension `r−2`. Over every prime divisor of `X`, the geometric generic fibre is integral and reduced. There is a section.
3. Its discriminant coefficient over a prime divisor `P` of `X`, defined as one minus the log canonical threshold of `p*P` at the generic point of `P`, is exactly `coeff_P Δ`. This uses the **zero** boundary on `Z_r`.
4. Each actual automorphism of `(X,Δ)` lifts to an automorphism of `Z_r`, with an `r`-th-root choice of a scalar. Each actual pseudo-automorphism of a Q-factorial `(X,Δ)` lifts to a pseudo-automorphism of `Z_r`. No faithful numerical representation on a nonfactorial Cartier space is asserted.
5. The same fixed `r` constructs birationally identified zero-boundary canonical spaces for **every** original nonextracting weak model after taking a small Q-factorialization. No bound on the canonical indices of those models is required. A single projective crepant terminalization of the first `Z_r` has all these spaces as nonextracting weak models.

Consequently, a full unmarked weak-model-and-connected-target finiteness theorem for this one higher-dimensional, zero-boundary terminal source implies finiteness of the underlying original weak-model varieties and all their connected contraction targets. If coefficient-labelled pair isomorphism types are required, the nef-cone conjecture for the resulting finitely many zero-boundary canonical weak models also gives the pair finiteness; see §7.

The statement remains over any prescribed projective base `S` when (1) holds **absolutely**: all maps are then composed with the original map to `S`. Merely `K_X+Δ∼Q,S0` is not (1), and is not covered by this construction. Section 9 isolates that unpaid extension.

## 2. A local klt suspension lemma, including a singular ambient variety

**Lemma.** Let `U` be a normal Q-Gorenstein klt complex variety, `f` a nonzero regular function, and suppose `(U,(1/r)div(f))` is klt. Then

\[
H=\left( z_1^r+\cdots+z_{r-1}^r+f=0\right)
 \subset U\times\mathbb A^{r-1} \tag{3}
\]

is normal and klt. If `U` is Gorenstein, then `H` is Gorenstein and canonical.

Here is a multiplier-ideal proof which does not use a smooth-ambient minimal-exponent theorem on singular `U`. Set `s=r−2`, `W=U×A^s`, and

\[
I=(f,z_1^r,\ldots,z_s^r),\qquad \alpha=(r-1)/r<1.
\]

At each point, klt openness gives `c>1/r` such that `(U,c div(f))` is klt nearby. Choose nonnegative numbers `λ_0<c` and `λ_j<1/r` (`1≤j≤s`) with sum `α`. Such a choice exists because `c+s/r>α`. The product log resolution shows

\[
\mathcal J\bigl(W,(f)^{\lambda_0}
             \prod_{j=1}^s(z_j^r)^{\lambda_j}\bigr)=\mathcal O_W.
\]

The multiplier-ideal summation formula on a normal Q-Gorenstein variety therefore gives `J(W,I^α)=O_W`. Precisely this ambient generality is in Jow–Miller, Corollary 2, rather than an extension inferred from its smooth introductory paragraph [JM]. There is also a direct valuation check: the displayed product pair is klt, and for every divisorial valuation `ν`, its weighted order is at least `α ν(I)`, because `ν(I)` is the minimum of the orders of the displayed generators. Thus its strict discrepancy inequalities imply those for `(W,I^α)`. The summation formula can be omitted from this local argument.

For a general linear combination `g` of the displayed generators, a log resolution of `I` and Bertini give `J(W,α div(g))=J(W,I^α)` for `α<1`: the moving strict transform has coefficient less than one and meets the fixed divisors normally, so it contributes nothing to the round-down. All combinations with every coefficient nonzero are carried to

\[
g=f+z_1^r+\cdots+z_s^r
\]

by rescaling the `z_j` and multiplying the equation by a nonzero constant. Thus this particular `g` has the required klt pair. The assertion is local, so the general-member open set is only needed on an affine neighbourhood of the point under consideration.

The divisor `D=(g=0)` is reduced: a multiplicity at least two would contradict klt because `2α>1`. The degree-`r` cyclic cover

\[
H\longrightarrow W,\qquad z_{r-1}^r=-g
\]

is normal. Indeed its coordinate algebra is finite free over the Cohen–Macaulay algebra of `W`, hence is S2; it is regular over the generic point of each branch component and is étale over the other regular codimension-one points. The remaining bad locus has codimension at least two. The codimension-one ramification formula is

\[
K_H=\pi^*\bigl(K_W+(1-1/r)D\bigr).
\]

Finite adjunction preserves klt here: on a valuation extension of ramification index `e`, the log discrepancy upstairs is `e` times the log discrepancy of the displayed pair downstairs. This proves klt. If `U` is Gorenstein, the hypersurface algebra is Gorenstein; its discrepancies are integers greater than `−1`, hence nonnegative. This proves the last assertion.

When `U` is smooth, there is also an independent check. Its local minimal exponent satisfies

\[
\widetilde\alpha(f+\sum_{j=1}^{r-1}z_j^r)
 =\widetilde\alpha(f)+(r-1)/r>1.
\]

The equality uses a weighted homogeneous summand, so the vector-field hypothesis of Saito's Theorem 0.8 is met [S94]. The strict inequality follows from `lct(f)>1/r` and `lct(f)=min(\widetilde\alpha(f),1)`. The rational-singularity criterion and the Gorenstein property give canonical singularities [CDMO, §2]. This is only a cross-check; the preceding cyclic-cover proof handles the singular canonical index cover as well.

## 3. The projective construction and the index issue

If `K_X` is Cartier, write `L=ω_X^{-1}` and choose

\[
\sigma\in H^0(X,L^{\otimes r}),\qquad \operatorname{div}(\sigma)=r\Delta.
\]

Use the **quotient** convention

\[
P=\mathbb P_X\bigl(\mathcal O_X^{\oplus(r-1)}\oplus L\bigr),
\qquad H=\mathcal O_P(1).
\]

The trivial summands give coordinates `u_j` which are sections of `H`; the last coordinate `v` is a section of `H⊗p*L^{-1}`. Define

\[
Z=\left(u_1^r+\cdots+u_{r-1}^r+\sigma v^r=0\right)\in |rH|. \tag{4}
\]

These twists matter. In this convention

\[
\omega_P=H^{-r}\otimes p^*(\omega_X\otimes\det E)=H^{-r},
\]

so adjunction gives `ω_Z≅O_Z`. The equation does not contain an extra base twist.

For Q-Gorenstein `X`, make exactly the same construction on its canonical covering stack `q:𝔛→X`. This stack is Gorenstein, has local canonical index-cover atlases, has finite cyclic inertia, and is the scheme `X` at every codimension-one point [AC, Definition 2.1.1]. Put `L=ω_𝔛^{-1}`. The global section of the reflexive sheaf `ω_X^{[-r]}` with divisor `rΔ` corresponds to a section of the invertible sheaf `L^r` on `𝔛`. Equivalently it is a rational section with no codimension-one pole, which extends on the normal stack.

There is **no assumption** that `rK_X` is Cartier, and no need to choose `r` divisible by the local canonical indices. The canonical stack is used precisely to make these arbitrary powers into line bundles. Equation (4) defines an anticanonical hypersurface `𝔝` in the rank-`r` projective bundle over `𝔛`; let `Z` be its coarse space.

For clarity, this is a projective scheme construction, not just a proper stack left as the deliverable. Locally it is the finite quotient of a projective-bundle hypersurface over a finite canonical index cover. Globally a sufficiently divisible power of `H` has trivial inertia and descends to a relatively ample invertible sheaf on the coarse space. The coarse space is therefore projective over `X`, and is a scheme. One can also express the ambient coarse space as the relative Proj of the finitely generated reflexive graded algebra

\[
\bigoplus_{k\ge0}\ \bigoplus_{j=0}^k
 \operatorname{Sym}^{k-j}(\mathcal O_X^{r-1})\otimes\omega_X^{[-j]}.
\]

Finite generation follows locally after a Cartier index multiple, or from the finite cyclic invariant presentation. The equation descends in this algebra.

## 4. Singularities, canonical trivialization, and fibres

On a local canonical index cover `U→X`, the pair pulled back from `(X,Δ)` is klt by finite adjunction. The variety `U` is Gorenstein and klt, hence canonical. In the chart `v≠0`, equation (4) is (3), so §2 gives Gorenstein canonical singularities. At a point with some `u_j≠0`, the fibre derivative `r u_j^{r−1}` is nonzero. The hypersurface is smooth over `U` there and is again canonical.

All inertia is supported over the non-Gorenstein locus of `X`, which has codimension at least two. The projective hypersurface has pure fibre dimension `r−2` over its stack base, so its inverse image still has codimension at least two. Thus the local finite atlas-to-coarse quotient is quasi-étale. It follows that the coarse space is klt. Moreover the trivialization

\[
\omega_{\mathfrak Z}
 =\left(\omega_{\mathbb P(E)}\otimes\mathcal O(rH)\right)|_{\mathfrak Z}
 \simeq\mathcal O_{\mathfrak Z}
\]

is an equivariant trivialization of the canonical sheaf, rather than merely a nonequivariant trivialization on each index cover. It descends on the free codimension-one locus and extends reflexively to `ω_Z≅O_Z`. Since `Z` is klt it is Cohen–Macaulay, so this is its invertible dualizing sheaf. Hence `Z` is Gorenstein and canonical.

The generic fibre is a smooth degree-`r` Fermat hypersurface in `P^{r−1}` after an algebraic field extension. For `σ=0` the fibre is the projective cone over the smooth degree-`r` Fermat hypersurface in `P^{r−2}`. The latter is integral when `r≥4`; this explains the choice of `r`, rather than the smaller value useful just for the singularity lemma. Over codimension one of `X` the stack is trivial, so these fibres are integral and reduced. The same local finite-quotient description gives pure dimension `r−2` at every point of `X`; flatness is asserted only over its smooth locus. In particular no prime divisor of `Z` lies above a subset of codimension at least two in `X`.

Surjectivity is immediate from the hypersurface fibres. Normality and geometric connectedness of the generic fibre imply `p_*O_Z=O_X` by Stein factorization. A constant point

\[
[u_1:u_2:u_3:\cdots:u_{r-1}:v]=[1:\zeta:0:\cdots:0:0],
\qquad \zeta^r=-1,
\]

defines a section on the stack and hence a section on the coarse spaces.

## 5. Exact recovery of the coefficient-labelled boundary

At the generic point of a boundary prime, `X` is smooth and the local equation, after an étale extension and a change of unit, is

\[
G=u_1^r+\cdots+u_{r-1}^r+t^n=0,
\qquad 1\le n<r. \tag{5}
\]

Here `n/r` is its coefficient in `Δ`; the strict inequality is part of klt. We claim

\[
\operatorname{lct}_{Z,\eta_P}(p^*P)=1-n/r. \tag{6}
\]

The Newton polynomial (5) is nondegenerate: on every torus face, any variable actually occurring has a nonzero partial derivative. A regular subdivision of its Newton fan, also retaining the coordinate divisor `(t=0)`, gives an embedded toric log resolution near the vertex [H]. For a nonnegative primitive weight `(w_1,…,w_{r−1},w_t)`, the log discrepancy of the ambient pair `(A^r,(G=0)+c(t=0))` is

\[
\sum_jw_j+(1-c)w_t-\min\{rw_1,\ldots,rw_{r-1},nw_t\}. \tag{7}
\]

At `c=1−n/r`, put `a=min{rw_j,nw_t}`. The first sum is at least `(r−1)a/r`, and `(n/r)w_t≥a/r`; hence (7) is nonnegative. The strict transform has coefficient one, and the coordinate divisor has coefficient less than one, so this verifies log canonicity on the log resolution. For weights `w_j=n/gcd(n,r)` and `w_t=r/gcd(n,r)`, equality holds and any larger `c` makes the discrepancy negative. Adjunction/inversion of adjunction gives (6). Away from the vertex the value cannot be smaller, as the same resolution or its smooth charts shows.

At a prime outside the boundary the generic fibre is smooth, and the threshold is one. Thus the discriminant of the zero-boundary morphism (2) is exactly `Δ`, including every coefficient. This is more information than its reduced support. This computation is also an explicit way to check the boundary after a target isomorphism; no claim of uniqueness of a generalized moduli part is needed.

## 6. Actual automorphisms and a common construction for all weak models

For `a∈Aut(X,Δ)`, the canonical pullback linearizes `ω_X` and its canonical stack. The pullback of `σ` has the same zero divisor as `σ`; their ratio is a regular unit on a connected projective variety and is a scalar. Rescaling the last coordinate by an `r`-th root of that scalar gives an automorphism of (4). The set of all such lifts is a group surjecting onto the original coefficient-preserving group, with the evident finite root-choice ambiguity. This is a statement about actual maps, not an identification with a convenient arithmetic overgroup.

For a pseudo-automorphism of a Q-factorial pair, apply the same construction on its codimension-one isomorphism locus. Its complement in the base has codimension at least two. By §4 its inverse image contains no divisor in `Z`, so the lift and its inverse are isomorphisms in codimension one. Thus they are actual pseudo-automorphisms.

Now fix a rational top form `η` in the common function field and a rational function `h` with

\[
\operatorname{div}(h)=r(K_X+\Delta),\qquad K_X=\operatorname{div}(\eta). \tag{8}
\]

Let `(X_i,Δ_i)` be any original nonextracting weak model. If necessary take a small projective Q-factorialization `(Q_i,Δ_{Q_i})→(X_i,Δ_i)`, available for a klt pair. A small Q-factorialization creates no divisors, so the composed marking from the original source is still nonextracting. Strict transform/pushforward of (8) gives the **same** identity

\[
\operatorname{div}_{Q_i}(h)=r(K_{Q_i}+\Delta_{Q_i}). \tag{9}
\]

The section `σ_i=h η^{-r}` therefore lies in `H^0(Q_i,ω_{Q_i}^{[-r]})` and has divisor `rΔ_{Q_i}`. In particular the very same integer `r` works, despite possibly changing Cartier indices. The common function field of all `Z_i=Z_r(Q_i,Δ_{Q_i})` is the function field of

\[
u_1^r+\cdots+u_{r-1}^r+h v^r=0
\quad\hbox{over }\mathbb C(X). \tag{10}
\]

Every `Z_i` is projective canonical with Cartier trivial canonical divisor. Take one projective crepant Q-factorial terminalization `Y→Z_0`. Its canonical divisor is trivial and it is terminal. The birational map from `Y` to each `Z_i` is crepant. In this setting this can be seen directly on a common smooth projective resolution: canonical singularities identify each one-dimensional space of global top forms with the top forms on that resolution. Their nowhere-zero generators therefore pull back to proportional rational top forms. Their divisors on the resolution, which are exactly the discrepancy divisors, agree. It cannot extract a prime divisor. A divisor on `Z_i` exceptional over `Y` would have discrepancy zero by crepancy, whereas terminality of `Y` makes every exceptional discrepancy positive. Consequently

\[
Y\dashrightarrow Z_i\longrightarrow Q_i\longrightarrow X_i \tag{11}
\]

exhibits `Z_i` as an allowed nonextracting weak zero-boundary model of the **one fixed** source `Y`, followed by a connected projective contraction. For any original connected contraction `X_i→T`, composition in (11) is connected too. If the original problem has a prescribed base `S` and (1) holds absolutely, every arrow is over that same `S`. No finite Stein base is silently substituted.

## 7. What finiteness is transferred, and exactly which inputs it consumes

Assume the original full zero-boundary finiteness package for `Y`: finitely many unmarked weak models, and finitely many normal connected contraction targets from all of them, over the prescribed base if present. Then (11) places every underlying original `X_i` and every `T` among those targets. Their unmarked isomorphism types are therefore finite. This implication does not require a new bounded-polarization estimate and does not replace the target by a Q-factorial one.

If the chosen weak-model equivalence remembers the labelled divisor `Δ_i`, underlying-variety finiteness alone does not justify pair finiteness. Add the ordinary effective nef-cone theorem for every canonical zero-boundary weak model of `Y`. There are only finitely many isomorphism types `Z^{(j)}` by the preceding input. For each one, a rational polyhedral orbit-cover of its nef cone gives finitely many orbits of its faces: a point in a face lies in a translated polyhedral cone, and the minimal face of that polyhedral cone determines the minimal face of the ambient cone. There are only finitely many choices of the former. A semiample numerical class in the relative interior of the latter determines its connected contraction, since it determines exactly the contracted curves; two such morphisms factor through each other by rigidity and their normal targets are isomorphic.

Thus there are finitely many contraction orbits from each `Z^{(j)}` under its actual automorphism group. Isomorphic contractions have equal discriminant divisors after target isomorphism. Section 5 recovers precisely `Δ_i`, also on a non-Q-Gorenstein `X_i`, because its Q-factorialization is an isomorphism at generic points of prime divisors. This proves finiteness of the labelled pairs under the added nef-cone input. It avoids the invalid inference that finitely many underlying varieties automatically means finitely many boundaries.

This is a **reduction** to an unsolved zero-boundary source problem in a higher dimension. It is not a proof of either of its finiteness premises.

## 8. Why this does not contradict the standard-coefficient finite-cover obstruction

The earlier finite-cover reduction requires coefficients `1−1/e` in order that a finite map remove the boundary crepantly. Here the fibre has dimension `r−2>0`, and §5 gives every rational coefficient `n/r<1`. For example `n=1,r=4` produces coefficient `1/4`, which is not `1−1/e` for an integer `e≥1`.

The construction is not a finite cover of `X`. After a root base change the generic Fermat fibre becomes constant, but a product compactification over that base cover need not be crepant birational to the original hypersurface compactification. Using that product without its vertical discrepancies would give a wrong canonical-bundle calculation. Equation (4), adjunction, and the exact threshold calculation are the proofs used here.

## 9. Unpaid continuations; no silent promotion to A/B/C

* **General relative pairs.** From `K_X+Δ∼Q,S0` one may only obtain an actual base twist in `r(K_X+Δ)`. In (4) this prevents adding the constant Fermat terms with the required common bundle class. Taking a root gerbe of that twist and then a coarse quotient can introduce a divisorial ramification boundary on the total space; it does not automatically produce another zero-boundary model. This remains unpaid.
* **Real boundaries.** A separate simultaneous rational replacement preserving every required weak marking and actual group is needed before applying this note to an irrational boundary. Earlier rationalization lemmas must be checked in their exact scope; they are not re-proved or silently invoked here.
* **Nef descent.** Pullback identifies an effective nef face in the smooth/Q-factorial cases, and the coefficient-labelled group lifts. A full face-stabilizer proof, the passage from a Q-factorial zero-boundary source to the possibly nonfactorial coarse source, and every original relative numerical quotient remain to be written and checked before claiming A.
* **Movable descent.** For a small Q-factorialization of `Z`, all vertical prime divisors lie over base primes. This suggests a face argument, but equality of the entire effective **closed** movable slice, the actual stabilizer action, and all real boundary points need a proof. No theorem B is claimed here.
* **Core problem.** Even a completed descent would still require the unrestricted zero-boundary cone/finiteness theorem. The original arbitrary-dimensional A, B, C remain OPEN.

## 10. Primary sources and checks

The mathematical arguments above are Main's candidate deductions. External results are used only at the following stated interfaces.

* [JM] Shin-Yao Jow and Ezra Miller, *Multiplier ideals of sums via cellular resolutions*, 4 September 2007 manuscript, Theorem 1 and Corollary 2, printed pp.1–2. The normal Q-Gorenstein ambient scope and the exact summation formula were read directly. <https://sites.math.duke.edu/~ezra/ShinYaoJow/multIdealSums.pdf>
* [AC] Dan Abramovich and Jiun C. Chen, *Flops, flips and perverse point sheaves on threefold stacks*, arXiv:math/0304354v1, §2.1, Definition 2.1.1, printed p.3. The canonical covering stack definition in that section is for a normal quasi-projective Q-Gorenstein variety, with no dimension restriction, although its later flop applications concern threefolds. <https://arxiv.org/pdf/math/0304354>
* [S94] Morihiko Saito, *On microlocal b-function*, Bulletin SMF122 (1994),163–184, Theorem0.8, printed p.165. The vector-field hypothesis is retained and is satisfied by the Fermat summand. <https://www.numdam.org/article/BSMF_1994__122_2_163_0.pdf>
* [CDMO] Qianyu Chen, Bradley Dirks, Mircea Mustaţă and Sebastián Olano, *V-filtrations and minimal exponents for local complete intersections*, Crelle811 (2024),219–256, §2, equations(2.7),(2.10) and the paragraph following; these record the lct comparison and Saito's rational-singularity criterion. <https://doi.org/10.1515/crelle-2024-0023>
* [H] Jason Howald, *Multiplier Ideals of Sufficiently General Polynomials*, arXiv:math/0303203, for nondegenerate Newton polynomials and toric embedded resolution. In §5 the actual weight inequalities are written, rather than inferring the discriminant from a slogan about isotriviality. <https://arxiv.org/abs/math/0303203>
* Standard birational inputs: finite crepant adjunction for klt pairs, projective small Q-factorialization of klt pairs and crepant terminalization of canonical pairs from BCHM, and the negativity lemma for birational nef canonical models. Their operative hypotheses are stated in §§2,4,6. The projective bundle convention, all twists, every fixed-r identity, the no-extraction argument, and the distinction between pair and underlying-target finiteness are explicit review targets.

No worker round is added by this Main note. A fresh, different author must review the construction and its transfer before it is adopted as a load-bearing reduction.

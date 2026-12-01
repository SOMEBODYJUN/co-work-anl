# Main R030 — Halphen index, actual lifts and the absolute Fermat package

Author /root, Boss2 Main, original RUN ultimate-boss2-20261129. New candidate requiring a different-author review. The proof extends Main R029, whose V1 is frozen and not yet independently reviewed. This is an absolute theorem for a specified family, not a solution of unrestricted MKC-ULTIMATE.

## 1. Statement with the actual anticanonical grading

Let S be a smooth projective rational surface over C such that L=−K_S is semiample, nonzero, and has Iitaka dimension one. Let π:S→B=P¹ be the associated morphism with connected fibres. There is a positive integer m such that the class of a general fibre is F=mL; m need not equal one. Thus S is a relatively minimal rational genus-one surface, allowing Halphen index greater than one and all possible reducible fibres. In this note the signed exponent is an exponent of **L**, not of F.

For every finite list of actual effective integral divisors E_i on S, the complete algebra
\[
 \bigoplus_{\boldsymbol n\in\mathbb N^s,\ k\in\mathbb Z}
 H^0\left(S,\sum n_iE_i+kL\right)                         \tag{1}
\]
is finitely generated and its actual real parameter support is rational polyhedral. Integral parameters may have a zero section space even inside that support.

Choose any r≥5 divisible by m, and a section σ of rL whose divisor is the sum of r/m distinct smooth fibres. The Fermat hypersurface
\[
 Z=\{u_1^r+\cdots+u_{r-1}^r+\sigma v^r=0\}
       \subset\mathbb P_S(\mathcal O^{r-1}\oplus\mathcal O(L))
                                                               \tag{2}
\]
is smooth, K_Z is linearly trivial, dim Z=r, and Pic(Z)=Pic(S)⊕ZH has rank eleven. Every finite actual effective multisection algebra on Z is finitely generated. There is a rational polyhedral orbit cover of the entire real effective closed movable cone under actual automorphisms of Z lifting Mordell–Weil translations of the genus-one surface.

Applying Main R028, every original nonextracting weak model has ordinary Cartier A, every Q-factorial weak model has ordinary Cartier B, and each non-Q-factorial weak model has intrinsic Weil B. Every normal connected contraction target from these weak models has ordinary Cartier A. Both requested absolute unmarked finiteness conclusions C hold. An arbitrary nonfactorial Cartier pseudo-action is not substituted for the intrinsic Weil action. This proof does not identify the full relative model and target list over the specified B.

## 2. Replace the zero section by an actual minus-one curve

The surface has a minus-one curve C_*: it is rational with K²=0, and cannot be an absolutely minimal rational surface, whose Picard lattice has rank at most two and positive K². Adjunction gives
\[
              C_*^2=-1,\quad L\cdot C_*=1,\quad L^2=0.     \tag{3}
\]
When m>1, C_* is a multisection of degree m, not a section. We never use it as an origin of the arithmetic generic genus-one curve.

The same unimodular-lattice splitting as R029 now reads
\[
 \operatorname{Pic}(S)=\mathbb ZC_*\oplus\mathbb ZL\oplus\Lambda,
                                                               \tag{4}
\]
with Λ negative E8 and positive height form ⟨ , ⟩. Every actual minus-one curve has the form
\[
                      C_t=C_*+t+q(t)L,
 \qquad q(t)=\langle t,t\rangle/2,\quad t\in\Lambda.         \tag{5}
\]
Only actual curves are used from this lattice list. The surface cone theorem says the remaining extremal rays are the finitely many minus-two fibre components and, if necessary, L. The only possible limit of distinct minus-one rays is the L-ray. These assertions, the relation F=mL and the finite number of Mordell–Weil orbits of minus-one curves hold without a section; see the proof of [Totaro, Theorem 8.2, pp.19–20](https://arxiv.org/pdf/0808.0695).

The normalized compact-ray argument of R029 §2 therefore still proves Eff(S)=closedEff(S) using finite real sums. The rational nef cone is semiample: two general smooth fibres with coefficients 1/(2m) give an effective klt boundary numerically opposite to K_S, and the surface abundance argument applies to actual effective nef divisors. Picard and numerical rational equivalence coincide on the rational surface. In particular this statement does not presuppose a section or a trivial torsor class.

## 3. Vertical subtraction with fibre multiplicity retained

For a reducible fibre, let μ be the multiplicity of the entire fibre, and write its primitive fibre cycle as \(\sum e_jC_j\). Thus
\[
                   F=\mu\sum e_jC_j=mL.                  \tag{6}
\]
The number \(c=m/\mu\) is a positive integer: intersect (6) with C_* and use (3). The component matrix M is negative semidefinite with positive radical vector e, and every proper principal block of −M is positive definite. For D=bC_*+λ+dL,
\[
             \sum e_j(D\cdot C_j)=cb.                     \tag{7}
\]
The vertical obstacle problem of R029 §3 consequently applies for b≥0, with c b in place of the weighted degree b. It produces the unique normalized minimal nonnegative fixed coefficients x, with all remaining component degrees nonnegative. The finite proper-block formulas, bounded denominators, comparison with every effective vertical representative and section-space identity remain unchanged. In particular N_v(D+kL)=N_v(D), since L has zero degree on all fibre components.

There is one lattice point that must be changed from the section case. A component C_j can now meet C_* several times and there is no preferred identity component. Define
\[
               \rho_j=C_j-(C_*\cdot C_j)L\in\Lambda.       \tag{8}
\]
These vectors have exactly the component intersection pairings, and \(\sum e_j\rho_j=0\). Let R be their real span over all reducible fibres. Each fibre contributes its finite negative definite root space; different fibres are orthogonal. An effective divisor E_i of L-degree zero is vertical, so its Λ-projection modulo R is zero. This uses the actual genus-one morphism defined by a multiple of L, and does not identify a generic degree-zero line with a line from B.

Put \(D^v=D-N_v(D)=bC_*+\lambda^v+d^vL\). For b>0 the R-perpendicular projection of λ^v/b is in the compact hull of the finitely many projections λ_i/b_i for inputs with b_i>0. The R-projection is also uniformly bounded: the remaining component degrees satisfy
\[
       0\le D^v\cdot C_j\le cb/e_j,
       \qquad \sum e_j(D^v\cdot C_j)=cb,                  \tag{9}
\]
and their values determine that projection by the invertible root matrix. The affine term in these equations is now b(C_*·C_j), which is fixed and causes no loss of boundedness. If b=0, both projections vanish and D^v=d^vL.

An effective D^v has d^v≥0, since its coefficient at C_* is at most b and its other prime components intersect C_* nonnegatively. For an actual minus-one curve (5),
\[
             D^v\cdot C_t=d^v-b+bq(t)-\langle\lambda^v,t\rangle.
                                                               \tag{10}
\]
The compact bound on λ^v/b gives the identical finite cutoff of R029 §4. Thus only finitely many actual minus-one curves can have negative intersection for any parameters n_i≥0, d^v≥0 and arbitrary signed k. At b=0 the test is simply d^v≥0. This is the only place where unbounded vertical coefficients could have invalidated the extension, and (8)–(9) retain them explicitly.

## 4. The same finite algebras, without a generic origin

Blow down one of these finitely many minus-one curves C. Its smooth target Y_C satisfies
\[
                         h_C^*(-K_{Y_C})=L+C,
                         \quad (L+C)^2=1.                 \tag{11}
\]
This class is nef on C and on every other curve, by nefness of L and nonnegative intersections of distinct curves. Hence Y_C is weak del Pezzo and is a Mori dream surface by the log Fano argument of R029. If D^v·C≤0, the exact divisor equality and all section spaces are
\[
 D^v=h_C^*(h_C)_*D^v+\gamma C,\quad \gamma=-D^v\cdot C\ge0,
 \qquad H^0(S,D^v)=H^0(Y_C,(h_C)_*D^v).                   \tag{12}
\]
No map of generic elliptic curves occurs in (11) or (12).

The finite vertical cones, the finite nef tests (10), and the pieces where a chosen C has nonpositive degree and the pushed class belongs to Eff(Y_C) give exactly the same finite polyhedral cover of the actual parameter support as in R029 §6. On the nef pieces use finitely many actual semiample divisors. On a blowdown piece use the weight-zero algebra of Cox(Y_C) tensored with the parameter semigroup ring. One common finite-index grading makes N_v integral, and the finite-index graded-domain argument of R029 §7 recovers all original degrees. These maps identify complete section spaces, with zero pieces retained, and respect multiplication. Thus every step of the proof of (1) is valid for signed L, including arbitrary multiple and reducible fibres.

## 5. A finite nef cover by genuine torsor translations

Write J_η for the Jacobian of the arithmetic generic genus-one curve S_η over C(B). Its group J_η(C(B)) acts on the torsor S_η without a chosen origin. Those translations extend to regular automorphisms of the relatively minimal surface over B. There are finitely many orbits on the actual minus-one curves. The argument in Totaro's cited proof uses their intersection numbers with the finite fibre components, bounded by m, and their classes modulo m Pic(S). It does not require all degree-one multisections to be translates of a chosen one.

Choose actual curves C_1,...,C_q representing these finitely many orbits and set
\[
 \Pi_i=\mathbb R_{\ge0}L+
            (\operatorname{Nef}(S)\cap C_i^\perp),\qquad
 \Pi=\Pi_1+\cdots+\Pi_q.                                  \tag{13}
\]
Each face is the pullback nef cone of its weak del Pezzo blowdown. Thus Π is rational polyhedral and is contained in Nef(S). The subtract-the-largest-L argument places any nef class in Π_C for some actual minus-one curve C, except that the L-ray is already in every Π_i. An actual Jacobian translation carries C to one of the chosen representatives. Hence its translates of Π cover the full nef cone, including real boundary points. This uses only a finite list of actual orbits, not a splitting of the full automorphism group of a torsor.

## 6. Lifting those translations to the fixed Fermat equation

Although (2) need not be presented as an untwisted fibre product over B when m>1, every required surface translation still has a regular lift. For g∈Aut(S/B), the canonical line gives an isomorphism g*L≃L. The fixed σ has a divisor consisting of the selected fibres, which g preserves as an actual divisor. Therefore the ratio of the transported σ to σ is a global unit on the normal projective surface, hence a scalar c_g∈C*. Choose one rth root of that scalar. Acting on the L-summand of the projective bundle by the inverse root, with the canonical line transport and identity on the trivial summands, preserves the hypersurface equation and gives a regular lift of g. This is the proper-base lifting argument of R024/R026.

The roots need not form a chosen homomorphism in g. Take all such lifts; their compositions and inverses are lifts, and their group projects onto the required actual surface group with a finite scalar kernel. On numerical classes every lift fixes H and acts by g on p*N¹(S); it also fixes L. This is all the orbit-cover construction needs. It does not assume the full torsor automorphism extension splits, nor assume that a degree-one section exists.

The selected σ has simple zeros precisely at smooth fibres, since rL=(r/m)F. Locally at these divisors, the derivative of the coefficient resolves the possible Fermat cone vertex. Elsewhere p:Z→S is smooth; this includes every multiple or reducible fibre of π. Thus Z is smooth. Adjunction and the Picard computation of R026 give K_Z∼0 and the asserted rank-eleven splitting.

## 7. All-real movable coverage and all weak models

The exact monic coefficients and two-end conditions of R026/R027 give
\[
 \operatorname{Nef}(Z)=p^*\operatorname{Nef}(S)+\mathbb R_{\ge0}H,
 \qquad C_B(Z)=
 \{p^*(E-aL)+aH:a\ge0,\ E\in\operatorname{Nef}(S),\ E-aL\in\operatorname{Eff}(S)\}.
                                                               \tag{14}
\]
Here L is semiample and Eff(S) is closed with every point an actual finite real sum, as established above. Choose finite integral semiample generators of Π in (13). The support theorem for (1), with its signed exponent set to −a, makes
\[
                    E\in\Pi,\quad a\ge0,\quad E-aL\in\operatorname{Eff}(S)
                                                               \tag{15}
\]
a rational polyhedral parameter cone, after projection from the generator coefficients. Its image in (14) is covered by the actual lifts in §6 and covers the entire C_B(Z) under that subgroup. This includes all real and nonbig boundary points.

For any finite effective list upstairs, write L_i=p*D_i+a_iH. The monic coefficients give a_i≥0 and effective rational classes E_i=D_i+a_iL downstairs. After individual positive multiples choose genuine integral effective E_i. Apply (1) to them. The two auxiliary weights in R028 §4 or R029 §9, with L replacing F, give the complete multisection algebra of the L_i as the weight-zero quotient of the Fermat polynomial algebra. Thus it is finitely generated for arbitrary effective input lines, not just movable ones. All three hypotheses of Main R028 are now verified. Its full absolute conclusions, with the stated Cartier/Weil distinction and all original nonextracting weak models, follow.

If the Mordell–Weil group is infinite, Cox(S) and Cox(Z) need not be finitely generated; none of these proofs require them to be. The sharp next question over the **original** B is different: determine the Stein target of the H-system and its special fibre over the multiple fibre, then the full relative automorphism group and all relative weak-model/target types. Treating (2) as a literal untwisted product, or writing the torsor automorphism group as a semidirect product without a chosen origin, would skip those geometric issues. For a nonconstant-j Halphen surface of index two or three with irreducible fibres, this is a concrete next test. The arbitrary-dimensional zero-boundary core and the unrestricted MKC-ULTIMATE A/B/C remain OPEN.

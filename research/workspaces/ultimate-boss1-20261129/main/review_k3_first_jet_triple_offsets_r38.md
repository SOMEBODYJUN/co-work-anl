# Full different-author bearing of I38: first-jet triple offsets and the exceptional axis

**Verdict: approve the exact frozen local statement.** Reviewer `/root` differs from the sole author `/root/mkc_independent_first_jet_triple_offsets_r38`. This review covers the complete mathematical source and its remaining conditions. It adds no original research dispatch. No later I39 result is used, and the isolated independent line receives no review or Main calculation.

The assessed freeze is `MKC-K3-FIRST-JET-TRIPLE-OFFSETS-AND-EXCEPTIONAL-DOUBLE-AXIS-V1-REV1`, semantic pin `793b5e1df8daa96136814a1a0f8e10609024ac5b8c623d8286d19aa506e884a2`, raw SHA256 `1f936542f59edafab06aa956063c784964ab1ad1630305d737764adf5cc93081`. It has 93 ordered references, totaling 1,229,535 bytes. The [source](../independent/round038.md) has 36,433 bytes and SHA256 `208d00c3e9551feef8c52472e90af35506b61accd9a7a9ad5077dcb5de60136d`. Main read the full source and checker, replayed its exact original evidence, and reconstructed the new algebra in [a separate program](k3_first_jet_root_checks_r38.py) using only earlier Main hull and stationary tools. The source proof and both computational roles are distinguished below.

The main theorem excludes every original reduced zero-volume vertical prime for the specified first jet, all 32 higher coefficients and a smooth integral geometric generic K3 surface. It also gives sharp original simultaneous flags, exact finite tests on other flags and valuations, and the stated exceptional example when the two parameters vary. Neither all first-order quadrics nor the remaining exceptional family is excluded by this freeze. Compact realization and the unrestricted MKC-ULTIMATE A/B/C remain OPEN.

## 1. Original model, coefficient spaces and actual base parameter

The conditional interface begins with a smooth simply connected projective threefold of Cartier Picard rank two, numerically trivial canonical class, and an actual nef Cartier class with cube and second-Chern pairing zero but nonzero square. Its connected square-ten K3 pencil is required to be a primitive cubic in the original parameter `t` on the split smooth quintic hull. An original simple trace zero requires a vertical prime of `t`-value one and volume order zero, every competing vertical prime positive, and both original rank-7 and rank-22 section lattices with a common integral lift and the prescribed extra lengths. The local exclusion supplies no such divisor; it does not independently solve any of these remaining lattice or global realization requirements. [Original formulation](../../../../archives/morrison-kawamata-cone/state/formulation_precision.md) · [Source, §1](../independent/round038.md)

Coordinates are `(b,a,x,y,f,h,s)`, with

\[
bf=4ay-3x^2,\quad bh=3af-2xy,\quad bs=9xf-8y^2,
\quad as=3xh-2yf,\quad xs=4yh-3f^2.
\]

The 23 independent quadrics omit the five reducible products in the source; `k=33+06/8=9xf/8`. The original order-three kernel has basis

\[
(44,45,46,55,56,66,14,15,16,25,k,35,36),
\]

and the order-two kernel has the 19 products obtained by removing `00,01,02,03` from the 23-dimensional basis. Main reconstructed these spaces before computing any local coefficient. In particular, the 13 and 19 global inputs are not replaced by arbitrary formal functions.

Put `W=s+h`, `c=27/8`,

\[
M_c=b+27x/2+(54-16c)y-36cf+8c^2h,
\quad Q=W^2+t\{(M_c+tb)^2+2Ws\}+t^2G_2+t^3G_3.
\]

On `s=1` take `u=f`, `w=y+9u/4+c`, `z=W`. The equations give `h=z-1`, `x=4hy-3u²`, `a=3hx-2uy`, `b=9ux-8y²`. In particular `m=M_c|_{z=0}=-8w²-27u³`. Both `M_c` and `b` are affine in `z`. Write `a_z=∂_zM_c`, `b_z=∂_zb` and `B=b|_{z=0}-a_z`. The actual translation `Z=z+t` gives exactly

\[
Q=Z^2+t\{m+tB-t^2b_z+Z(a_z+tb_z)\}^2
 +t^2\{G_2(u,w,Z-t)-1\}+t^3G_3(u,w,Z-t),
\]

where `B=243u+243u²/2-36uw-8w²-27u³`. This identity preserves the original parameter, section lattice and field.

At the cusp a reduced prime has positive integral values of `u,w`, so `U=u/t,V=w/t` are finite. After this substitution the derivative in `Z` has constant linear coefficient two and its constant term starts at order two. Consequently the unique stationary root is `ψ=O(t²)` with polynomial coefficients in `U,V` at every finite order. Dividing `Q(Z)-Q(ψ)` by `(Z-ψ)²` and taking the unit square root with constant one gives the henselian normal `N`, with `N²=-Q(ψ)`. This is an invertible local normal change, not a base change.

## 2. Full low constraints and the eight free coefficients

The first equation is `G₂(q)=1`. Vanishing of the complete weight-three affine polynomial gives `G₂,u=G₂,w=0` and `G₃(q)=G₂,z(q)`. Set `r=-G₂,z(q)/2`. The complete weight-four equation is

\[
\tfrac12d^2G_2(q)[(U,V,-1)^2]+dG_3(q)[(U,V,-1)]-G_{2,z}(q)^2/4=0.
\]

The last term is the stationary correction. The `V²` coefficient already vanishes on the original 13-column space. With these equations,

\[
Q(\psi)=t^5(P+tR+t^2S+t^3T+\cdots).
\]

For the raw graph `Z=rt²`, let `p_i=[t^i]Q` and `d₃=[t³]Q_Z`. Its derivative is `t³d₃+O(t⁴)`, so its difference from the true root is `-t³d₃/2+O(t⁴)`. Taylor expansion therefore gives `P=p₅` and `R=p₆-d₃²/4`. Evaluating the raw constant section alone would give the wrong sixth coefficient.

The exact residual image at every fixed `r` is

\[
64V^4-3888UV^2+\alpha U^3+\beta U^2V+
C_{20}U^2+C_{11}UV+C_{02}V^2+C_{10}U+C_{01}V+C_{00}.
\tag{1}
\]

For the upper bound, the shifted square begins with `t²(-8V²+243U+ra_z(q))`. Its square accounts for the fixed quartic and mixed cubic. Every original `G₂` restriction at `z=0` has ordinary degree at most three and `w`-degree at most one; its third jet can supply only `U³,U²V` among the remaining cubics. Terms containing `z`, and all weight-five `G₃` contributions, have tangential degree at most two. This also explains why no independent `V³` appears at this commissioned parameter.

For the lower bound, the eight jets `(1,u,w,z,u²,uw,u³,u²w)` on original columns `(44,45,55,56,14,15,25,k)` have determinant **54**. Setting the first six to `(1,0,0,-2r,0,0)` meets their exact low conditions, and their last two set `α,β`. The four global linear forms `(s,f,w,W)` vanish at the original point `p`. All their ten pairwise products belong to the 19-column space and restrict to a basis of degree-at-most-two polynomials in the three local variables. The constant term pays the remaining weight-three equation, three linear terms pay the constant and affine part at weight four, and the six quadratics evaluated at `(U,V,-1)` prescribe the six lower coefficients of (1). These are 18 independent affine linear constraints for fixed `r,P`, leaving dimension 14 in the original 32-dimensional input space. Main's separate program verifies the determinant and membership of all ten products; the argument establishes surjectivity at every complex `r`.

The specific variation

\[
\delta G_2=\theta W^2,\qquad \delta G_3=\theta(Ws+rW^2)
\]

belongs to these original spaces and preserves `r,P` and all low equations. On `z=-t+rt²`, its raw change at weight six is `-θr²` and its derivative change at weight three is `-θ`. Thus

\[
R_\theta=R+\theta(d_3/2-r^2)-\theta^2/4.
\tag{2}
\]

At any fixed point this nonconstant complex quadratic attains every complex value. This statement is about the coefficient fibre; it does not assert smooth geometric generic fibres for every prescribed value.

## 3. Every triple offset and the exact original simultaneous flags

If `(λ,μ)` is a point of multiplicity at least three of (1), translate by `X=U-λ,Y=V-μ`. All constant, linear and quadratic terms vanish, so

\[
P=64Y^4+C(X,Y),\quad
C=\alpha X^3+\beta X^2Y-3888XY^2+256\mu Y^3.
\tag{3}
\]

The fixed `XY²` term makes the multiplicity exactly three. Conversely the eight-parameter surjectivity realizes each such translated expression. There cannot be two triple points: restriction to their joining line would have two roots of multiplicity at least three but degree at most four, hence would be identically zero. Its top part `64V⁴` forces the joining direction to have constant `V`. At a second point `(X,0)` with `X≠0`, the value and mixed Hessian force `α=β=0`, while the remaining second `Y` derivative is `-7776X`, a contradiction. This also excludes positive-dimensional families of triple points over residue extensions.

For `U=λ+tJ,V=μ+tK`, Taylor's formula gives the three possible first rows

\[
\begin{array}{c|l}
6&R(\lambda,\mu)\\
7&S(\lambda,\mu)+dR[J,K]\\
8&C(J,K)+\tfrac12d^2R[(J,K)^2]+dS[J,K]+T(\lambda,\mu).
\end{array}
\tag{4}
\]

The last row has degree exactly three, and cannot be zero or a square in `C(J,K)`. At row six a nonzero constant is a square in the original complex residue field. At row seven odd valuation gives exactly one ramified quadratic lift. The original base coordinate Jacobian is `t⁴`. Including the original trace factor `t`, the different of a relative-index-`e` lift and the normal denominator gives order `5e+e-1-ed/2`. Thus row six has two reduced lifts of order two, row seven one index-two lift of order four, and row eight one reduced prime with a quadratic residue extension and order one. No conjugate residue is counted as a second nonsplit prime.

All three rows are attained by primitive cubics with smooth geometric generic surface. Define `A=a-12y-2cf-24cW`, `D=x+4y+4cW`, `L=x+4ch`. The three original pairs are

\[
(s^2+W^2,Ws-59049f^2+AL),\quad
(s^2,-59049f^2+AL),\quad
(s^2,-59049f^2+AD).
\]

At `r=λ=μ=0` they all have `P=64V⁴-3888UV²`. The first values on the simultaneous moving chart are respectively

\[
-1/4,\quad -729J/2+162K,\quad
-3888JK^2-31377280473J^2/64-729J/2+162K.
\tag{5}
\]

Main reconstructed their original basis coefficients and true stationary series independently and obtained exactly (5). Their global admissibility is checked separately in §10.

## 4. Unequal flags, their boundary defect and moving triple-point recursion

On `U=λ+tJ,V=μ+tν+t²K`, put `F=P+tR+t²S+…`. The exact row at original order `d` is

\[
\sum_{i+j+2l=d-5}
\frac{(J\partial_U+\nu\partial_V)^j(K\partial_V)^lF_i(\lambda,\mu)}{j!l!}.
\]

This is the ordinary commuting Taylor formula and includes every term. By original order ten its coefficient of `K²` is

\[
-3888J+768\mu\nu+R_{VV}(\lambda,\mu)/2.
\tag{6}
\]

Only the cubic (3) and the indicated Hessian term can contribute at that order. Its leading coefficient as a quadratic in `K` has a simple zero in `J`, so it is not a square in `C(J)`; hence the whole row is not a square in `C(J,K)`. The original Jacobian is now `t⁵`. First orders `6,7,8,9,10` give trace orders `3,6,2,4,1`. At even order eight, a nonzero coefficient `R_V` of `K` is nonsquare; when that coefficient vanishes, the remaining nonzero polynomial in `J` is a square precisely when all its root multiplicities are even. Odd orders always give the single ramified lift. These are exact tests, not an assertion that every allowed last row occurs in a smooth family.

The source explicitly tests the stronger actual linear interpolation for `r=λ=μ=ν=0` and the displayed `P`. Vanishing of the raw value through order nine and raw normal derivative through order four, together with the low constraints, gives coefficient and augmented rank 30. Main independently builds these linear equations from the original columns and obtains the same ranks and the same forced zeros `G₂[15]=G₃[11]=G₃[12]=G₃[15]=0`. On the true `a=1` chart at `P∞`, these entries are the only possible value or first-derivative contributions. The threefold hull parameters there are `(b,x,h)`; `f,y,s` have no linear terms. The resulting whole pencil is singular at that point. The last algebraic flag therefore is not promoted to a smooth-generic example.

For an actual moving triple point impose the six equations `F,F_U,F_V,F_UU,F_UV,F_VV=0` successively modulo `t^h`. When the old solution holds modulo `t^h`, changing the point by `t^h(j,k)` cannot change the value or gradient at the next deciding order: their relevant derivatives already vanish at the central triple. It changes the Hessian at that order by the linear map `Hess C(j,k)`. Thus the first three residual coefficients must vanish, and the final three require `Hess C(j,k)=-E_h`. A nonzero kernel direction of this map annihilates the homogeneous binary cubic, so that cubic is a pure cube. With the fixed mixed coefficient, this occurs exactly when `μ≠0` and

\[
C=256\mu\left(Y-\frac{81}{16\mu}X\right)^3.
\]

In that case the next solutions form either no set or an affine line; otherwise there is at most one next vector. This checks the complete recursive alternatives, also after residue extension.

This recursion cannot survive indefinitely for any fixed smooth-generic member. The original affine hypersurface over `C(t)` is smooth, so its equation and three spatial partial derivatives generate the unit ideal. Clearing polynomial denominators gives a nonzero `D(t)` in their ideal over `C[t,u,w,z]`. On the formal stationary graph at a surviving triple modulo `t^h`, the equation has order at least `5+h`, the two tangential partials order at least `4+h` by `u=tU,w=tV`, and the normal derivative vanishes. Every polynomial coefficient of the cleared identity is integral there. Thus `4+h≤ord₀D`. The bound works uniformly across all truncated choices for that fixed pencil and is computable by elimination. It is not a uniform numerical bound across all coefficients.

## 5. Plane contact at every depth

The key geometric estimate is that for every polynomial (1), the plane jets with `ord P≥a` have codimension at least `ceil(a/2)` at sufficiently long truncation. I checked all point types, including nonreduced components and a repeated cubic tangent.

At a smooth point of `P=0`, the equation is a parameter and costs `a` coefficients. At a point of multiplicity two, choose a nonzero quadratic direction, solve its stationary graph and complete a square in that direction. The local equation is a unit times `Y²-h(X)`. At fixed `X` jet, if `h(X)` vanishes modulo the requested order then `Y` has order at least `ceil(a/2)`. Otherwise a square root of its leading unit has at most two choices. If `ord Y=d<a/2`, its coefficients through order `a-d-1` are determined. Either case imposes at least `ceil(a/2)` coefficients. Taking fibres over all `X` jets proves the estimate even along a double component. Formal or étale coordinate changes give equivalent long-jet dimensions; the possible nonzero quadratic directions may be covered by finitely many choices, for example the two coordinate directions and their sum.

At the unique possible triple point use (3), and stratify by `h=min(ord X,ord Y)`. If `h≥a/4`, the two coordinate orders alone cost `2h≥a/2`. Otherwise blow up once. In the chart `(X,Y)=(s₀,s₀v)`,

\[
P=s_0^3H,\qquad H=C(1,v)+64s_0v^4;
\]

in the other chart `H=C(v,1)+64s₀`. On the second chart, and on the first where `v≠0`, `H` is a smooth parameter. Put `j=max(0,a-3h)`. Conditions `ord s₀=h` and `ord H≥j` have codimension at least `max(h,j)` upstairs; independence of these two conditions is not assumed. The map to plane jets loses exactly the last `h` coefficients of `v` at sufficiently large length, all free, so the image costs an additional `h`. The total is at least `h+max(h,j)≥(3h+j)/2≥a/2`.

In the remaining first-chart direction `v=0`, `C(1,v)` is either a unit or has order `d≤2`, because its `v²` coefficient is `-3888`. In the latter case `H=v^d` times a unit. Upstairs the separate coordinates impose `h+ceil(j/d)`, and the same `h` lost coefficients give total `2h+ceil(j/d)≥a/2`. In the unit case contact requires `3h≥a` and the original coordinate orders suffice. These cases exhaust every triple tangent. They establish the estimate rather than infer it from sampled jets.

## 6. Arbitrary divisorial valuations, original lifts and finite stopping cuts

On the finite divided chart write `n=N/t²`. Its equation and trace residue are

\[
n^2=-tF(t,U,V),\qquad
\omega=\text{unit}\cdot t\,dt\wedge dU\wedge dV/n.
\tag{7}
\]

Let `v₀` be an arbitrary normalized vertical divisorial valuation of the base field finite on this chart, with `b=v₀(t)>0`, `k=ord_v₀(dt∧dU∧dV)`, `a=v₀(F)`. The required inequality is

\[
b+\lceil a/2\rceil\le k+1.
\tag{8}
\]

To prove it, on long jets set the first `b` coefficients of `t` to zero and the first `a` coefficients of `F` to zero. These are polynomial equations at each finite order, since higher `t` powers cannot contribute. Give `U_i,V_i` weight `Li` and surviving `t_i` weight `Li-1` for `L>1`. The highest-weight part of coefficient `i` is exactly the corresponding coefficient of `P`; a term containing `t^d` has weight `Li-d`. The whole initial ideal contains the plane contact equations. Passing to it preserves dimension, with the weight-zero constant variables retained as a polynomial coefficient base or by a refining term order. The proved plane estimate gives codimension at least `b+ceil(a/2)`.

On a smooth model realizing the divisor, sufficiently long transverse jets through its general point have one constant-coordinate condition. The Jacobian map modulo the jet parameter has Smith exponents whose sum is `k`. Its full rank is `3l-k` at length `l>k`; the one transverse condition removes at most one more rank. Its image therefore has dimension at least `3l-k-1` in the imposed contact locus. Comparing the two bounds proves (8). This includes arbitrary nonmonomial and moving algebraic centres. Applying the same argument for arbitrarily large `a` rules out an infinite value for `F` at such a divisor.

For the quadratic lift put `m=b+a` and let `c₀` be the leading unit of `-tF`. If `m` is even, a square `c₀` gives two relative-index-one lifts with the original residue field, and a nonsquare gives one such lift with a quadratic residue extension. If `m` is odd there is one lift of relative index two and unchanged residue field. These assertions are over the actual completed original base valuation. The field has characteristic zero, so the different exponent is `e-1` and residue extensions are separable. Preparation isolates this finite normal factor from roots at infinity. Sufficiently long original rational truncations distinguish split lifts; a nonsplit prime is counted once.

The exact trace order is

\[
e(b+k)+e-1-em/2\ge\lceil3eb/2-1\rceil>0.
\tag{9}
\]

The equality before the inequality follows directly from (7), the tame different and the normal denominator. Substituting (8) proves the positive bound with the correct integer rounding. Thus the conclusion is not limited to reduced primes once the valuation is finite on this divided chart. To decide its leading unit, compute `F` only through `t^{floor(2(k+1-b)/b)}`. Every omitted term has strictly higher value than its possible deciding order by (8).

Nonreduced competitors with `u/t,w/t` not finite are not silently assigned to this chart. On the original finite cusp chart, the original stationary root exists integrally with order at least one. Let `m'=v₀(-Q(ψ))` and `k'=ord_v₀(dt∧du∧dw)`. The exact even-case order is `b+k'-m'/2`; the odd-case order is `2b+2k'+1-m'`, with the same square and residue tests. Therefore the stated two equalities characterize zero order, and the strict inequalities determine its sign. There is a finite effective cut for every such valuation: `Res_Z(Q,Q_Z)` is nonzero, because the smooth integral generic affine hypersurface defines a squarefree positive-degree polynomial over the generic projected base. Its polynomial resultant identity evaluated at the stationary root gives `m'≤v₀(Res)`. Truncation through `floor(v₀(Res)/b)` decides the value and unit. This is a valuation-by-valuation exact classification outside (7), not an asserted uniform positivity theorem there.

## 7. Restoring all coefficients and every reduced central centre

The preceding principal stratum imposed the low identities. Each earlier failure is addressed by the source, so the conclusion applies to all original 32 higher coefficients. If `G₂(q)≠1`, a reduced lift has `N/t` a unit and the original trace in `(t,U,V)` has a factor `t²`, giving positive order. When weight two vanishes, a nonzero constant at weight three forbids a reduced lift by parity. If its affine polynomial is nonconstant, its exact quotient `Y=Q(ψ)/t³` is a tangential coordinate. From `N²=-t³Y`, the original residue `t³dt∧dT∧dY/N` becomes a unit times `dt∧dT∧dN`. At a reduced prime `v(N)≥2`, which gives positive order.

If the weight-three identity holds and the weight-four polynomial is nonzero, the equation after `N=t²n` has nonzero constant, a simple zero, or a critical zero of a quadratic polynomial. The first two are smooth in the appropriate normal or tangential coordinate, with the remaining trace factor positive. At a critical zero a nonzero Hessian direction and `n` give two nondegenerate central normals. Completing their product expresses the residue as a unit times `t dt∧dT∧dR/R` in either factor. A logarithmic wedge has at most a single simple pole, so its order is at least `2v(t)-1`. Finally the complete weight-four identity is covered by (9).

The rest of the original central fibre is also exhausted. On `W=s=0`, the hull forces `h=f=y=x=0`, and `M_c=b` on the remaining line. Nonzero `M_c` gives an odd order-one leading square and precludes a reduced lift. The endpoint `P∞` has true coordinates `(b,x,h)` and independent differentials of `W` and `M_c|_{W=0}`. On `s=1` the same independence holds along the smooth part of `-8w²-27u³=0`. Complete the first normal and then the second after division by `t`; the equation becomes `N²+tY²=k(t,T)`. The same trace has the two expressions `t dt∧dY∧dT/N` and `dt∧dN∧dT/Y`. For `e=v(t)` their logarithmic estimates give

\[
\max(2e-1+v(Y)-v(N),\ e-1+v(N)-v(Y))
\ge\lceil3e/2-1\rceil>0.
\]

Thus every original reduced trace-zero candidate in the commissioned first-jet family is excluded. No full section-lattice comparison or discriminant-contact claim is inferred from a nonexistent candidate.

## 8. Both moving parameters and the exact exceptional remainder

Allow arbitrary `c,γ` and replace the first jet by `2γWs`, retaining every original `G₂,G₃` column. The actual shifted normal is `Z=z+γt`. In the earlier identity replace `B` by `b|_{z=0}-γa_z`. Its three decisive coefficients are

\[
B_0=54\gamma c-8(1+\gamma)c^2,\quad
B_u=\gamma(36c+243/2),\quad B_w=16c-54\gamma.
\tag{10}
\]

Main checked these identities symbolically in both parameters. If `B₀≠0`, the whole weight-four polynomial has fixed `V²` coefficient `-16B₀`: the contribution from the square is `2B₀(-8V²)`, the relevant stationary correction is constant, and the original `G₂` space has no `w²` term. The earlier two-normal analysis applies. If `B₀=0,B_u≠0`, the weight-five polynomial has quartic `64V⁴` and fixed nonzero `UV²` coefficient `-16B_u`. It may additionally contain a cubic in `V`. After translation to a triple this changes only the coefficient of `Y³`; the nonzero `XY²` term still proves exactly the plane contact estimate above. All earlier weight failures are already covered.

The simultaneous zeros of `B₀,B_u` are exactly `(0,0)` and `(-27/8,-1/3)`. The first has the complete earlier own-I37 proof, whose full Main bearing is separately recorded. This freeze leaves the second pair as an exceptional family. In particular, no argument using a fixed nonzero `UV²` coefficient is extended across its vanishing.

At the exceptional pair `B_w=-36`. A fourth-power residual on an axis is forced to be `P=64(V-μ)⁴`, `μ=-9/4`. On its reduced centre put `V=μ+tK,n₁=N/t³`. The equation divided by `t⁶` is

\[
n_1^2+R(U,\mu)+t\{L_1(U)K+I(U)\}
+t^2\{R_{VV}(U,\mu)K^2/2+S_V(U,\mu)K+T(U,\mu)\}+\cdots=0,
\tag{11}
\]

with `L₁=R_V|axis`, `I=S|axis`, and trace `t dt∧dU∧dK/n₁`. The source's degree bounds follow from the original shifted square: its first factor is `Φ₂=-8V²-36V+ra_z(q)` and the next contains `-27U³` plus lower degree. At `V=μ`, `Φ₂,V=0`. The original higher-column bounds and the affine dependence of `d₃` on `U` then imply `deg_U R≤3` and `deg_U L₁≤2`.

The four original allowed changes in `G₃` given by `Af,AW,Df,DW` preserve all previous coefficients and `d₃`. At `(U,V,z/t)=(U,μ,1/3)` their quadratic factors are

\[
A_2=(27U^2+45U+45)/2,\qquad D_2=-3(U^2+U+1).
\]

The coefficient matrix of `UA₂,A₂/3,UD₂,D₂/3` has determinant **81**, independently checked by Main. Hence the residual cubic on the axis has all four coefficients independently available at fixed earlier data. If this residual vanishes and `L₁` is nonzero, the next plane equation is `L₁K+I`. Divide out `gcd(L₁,I)`. Each vertical component has multiplicity at most two. The remaining graph is smooth; wherever it meets a vertical component its `K` coefficient is nonzero by coprimality, so that meeting is transverse. In local smooth coordinates the equation is a unit times `x^d`, or `x^dy`, with `d≤2`. Counting the two coordinate orders gives the same half-contact estimate. Applying the valuation proof to (11) excludes every reduced zero in this subcase. A nonzero axis residual with a triple root and the simultaneous two zero identities are expressly not settled in general by this freeze.

## 9. The actual exceptional member and its paid next cut

Let `H=w+27W/4`, `θ=-531441/8` and use the exceptional `c,γ`. The original quadrics are

\[
G_2=\gamma^2s^2+\theta W^2,
\]

\[
\begin{split}
G_3={}&648w^2+8748wW+59049W^2/4+\gamma\theta Ws\\
&-729Af-8019Df/2-6561DW/2+486DH\\
&-54A^2-702AD-9207D^2/4.
\end{split}
\]

Every displayed factor for `G₃` vanishes at the original point, and Main reconstructs the exact membership in the two original bases. Its own stationary solver gives the fourth power, `R|axis=R_V|axis=0`, and

\[
I(U)=243(U-1)^3(U+2)(3U^2-2).
\]

The interpolation stages are legitimate: `AH,DH` preserve the residual cubic, and their matrix for the value and first derivative of `L₁` at one has determinant `-81`. The quadrics `A²,AD,D²` preserve both previous residuals, and their matrix for the first three jets of `I` at one has determinant `-1062882`. Main checks these matrices using the original jets rather than author-supplied arrays.

At `U=1` the actual next quadratic in (11) is

\[
H_2(K)=648K^2-3402K-111962841705/256,
\]

with discriminant `9069082766937/8≠0`. This was independently recovered both from the successive stationary layers and directly on `u=t+t²J,w=μt+t²K`. A reduced prime over the triple root has `U=1+tJ,n₂=n₁/t` finite, with central equation `n₂²+H₂(K)=0` and trace `t dt∧dJ∧dK/n₂`. This central curve is smooth: where `n₂=0` the derivative `H₂'` is nonzero, and elsewhere `2n₂` is nonzero. The residue is regular times its positive `t` factor in either coordinate. All deeper vertical divisors are therefore positive. The other roots of `I` are simple, so its derivative is a unit in a tangential direction and gives the same conclusion after the elementary normal equation; a nonzero `I` value excludes a reduced lift by parity. Thus this specific smooth-generic exceptional member also has no original reduced trace zero.

The general attainable `I`, the possible identically zero next quadratic at a multiple root, and further stationary cuts are left to a subsequent original dispatch. None of its later conclusions is imported here.

## 10. Primitivity and the full geometric certificates

For the three examples (5), the original section evaluated at `p` is `t(1+t)²`, leaving only `t=-1` to test for a possible common finite nonzero section factor. On `u=w=0` the second and third examples restrict there to `(1-(729/8)²)(z-1)²`, a nonzero polynomial. The first example has nonzero normal derivative `-t³` along `z=-t`, so its section is also nonzero at `t=-1`. The central coefficient is `W²`, and the highest section restricts to `b²` on `W=s=0`. They are primitive of degree three in the original parameter. For the exceptional member the value at `P∞` is `-54t³`, ruling out any finite nonzero common section factor and certifying a nonzero top coefficient, with the same nonzero central coefficient.

The frozen program checks complete projective `t=1` smooth fibres over primes `13,17,13,13` for these four members. Main read and replayed this test and its own-I37 dependency. On `b=1` and `s=1` it uses genuine polynomial graph coordinates for the hull and verifies that the equation and all three true partials have unit ideal. On the remaining locus `b=s=0,h=1`, write `f=I,a=B'`, giving `x=I³/2,y=3I²/4,b=3B'I-3I⁵/4`. The tested ideal `(b,Q,Q_I,Q_B')` is the unit ideal. These coordinates extend with `s` via a denominator `6-Is`, invertible on this locus. If a point there were singular in the full three-dimensional hull, these two tangent derivatives would in particular vanish, so this unit-ideal test excludes it. The remaining point is `P∞`; its value or derivative in the true `h` direction is nonzero. The patches exhaust the projective hull.

The rational equations are defined over the corresponding local integer rings, with all denominators units at the tested prime. The relative singular locus is closed in a projective model. A characteristic-zero singular point would have closure meeting the special fibre by properness, contradicting the computed empty geometric singular locus there. Hence the actual rational `t=1` fibre is smooth, and openness gives a smooth geometric generic fibre. For an anticanonical section of the smooth quintic Fano threefold, adjunction and the anticanonical sequence give trivial canonical bundle, connectedness and vanishing `H¹(O)`, hence a K3 surface. Its hyperplane square is ten; a nonprimitive hyperplane would have square divisible by a square greater than one, impossible for ten in the even integral K3 lattice. These certificates establish the individual geometric examples. They are not used in place of the all-coefficient and all-valuation proofs.

## 11. Exact approval boundary and evidence

The [Main independent reconstruction](k3_first_jet_root_checks_r38.py) checks original-basis membership, the determinant 54 and all ten quadratic jets, the true next-value variation, all three simultaneous flags, the nonsquare leading term on the unequal flag, the rank-30 boundary-singular family, all exceptional sample stationary layers and three interpolation determinants, and the symbolic two-parameter zero locus. Its [full output](../records/k3_first_jet_r38_root_complete_output.json) and zero stderr are pinned in the replay record. The [author checker](../independent/round038_offsets.py), [machine receipt](../independent/round038_receipt.json), original journal prefix and append, and all 93 ordered content references are separately verified. The exact declaration binding attests to this different-author report; the studio command itself verifies only the binding structure.

Approval retains every original limitation. The fixed first-jet family and the stated nonexceptional two-parameter strata have the complete reduced-zero exclusion. The exceptional simultaneous identities have only the reported example and specified subcases in this version. Nonreduced competitors outside the divided chart have effective individual sign tests, with no blanket positivity assertion. Other first-order quadrics, other normals or hulls, any surviving original full lattices and all-competitor conditions, discriminant contact and compact realization remain unpaid. Ordinary effective absolute and relative A/B for the faithful images of the actual real-labelled groups, both unmarked C conclusions, and every outstanding formulation and representation bridge of MKC-ULTIMATE remain OPEN.

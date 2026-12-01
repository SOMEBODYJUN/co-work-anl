# Full nonauthor review: the displaced normal and the first X4 affine-root family

Reviewer: `/root`, Boss1 Main. Mathematical author: `/root/mkc_independent_displaced_nodal_r32`. RUN `ultimate-boss1-20261129`. **Decision: approve the exact frozen candidate at its stated original-model scope.** This is one complete bearing review and adds zero mathematical research rounds. No result or review feedback has been sent to the isolated independent line.

The reviewed object is `MKC-K3-DISPLACED-NORMAL-EXCLUSION-AND-X4-MOBIUS-LATTICES-V1-REV1`, semantic pin `df493ed20d7b8fe07416f13dfffe984119a3f1cdad7f84591cdeccd8348fdaa0`, raw SHA256 `018f3161741e01e10f16259391b894727a22e78414c5c2bffcb1b359c146f14e`. Its full source is [independent/round032.md](../independent/round032.md), 41,312 bytes, raw SHA256 `205d2b219cc02ab4b8cb5594c73ae68cd9b73497d9f023b285d1fb5c85103936`. I read the full mathematical source, complete [author checker](../independent/round032_displaced.py), candidate statement and exact freeze. All 41 ordered frozen content references, totaling 743,048 bytes, were verified against their actual bytes. This statement of byte verification does not pretend that every historical administrative item was freshly reviewed as a mathematical paper.

I reconstructed the actual coordinate inverses, differential orders, every-centre argument and lattice proofs below. The independently written [Main checker](k3_displaced_normal_root_checks_r32.py) imports only Main's earlier reconstruction of the original hull, truncated series arithmetic and elimination by constants. It does not import an independent-line checker. Its [output](../records/k3_displaced_normal_r32_root_output.json) supplies all-parameter coefficient tests, the independent full 32-dimensional free-direction determinant calculation and ten actual section matrices. A separate [reproduction record](../records/k3_displaced_normal_r32_root_replay.json) pins the source, frozen content, author replay and Main calculation. The original author replay retains its actual stdout and empty stderr in the earlier intake records.

## 1. The exact theorem being approved

The parent mission still asks for absolute and relative ordinary effective nef and movable fundamental domains for faithful numerical images of the actual real-labelled groups, both unmarked finitenesses, and the formulation bridges, in arbitrary dimension and rank. None of those unrestricted assertions is concluded here.

This source fixes a smooth simply connected complex projective threefold (X), (K_X\equiv0), Picard rank two, and an actual nef Cartier line (L) with (L^3=c_2(X)L=0), (L^2\ne0). It retains the original connected primitive square-ten K3 pencil, the chosen split smooth quintic del Pezzo hull, primitive cubic base equation, smooth geometric generic K3, and the simple zero of the original trace. It does not assert that these hypotheses exhaust all hull presentations of the original threefold problem.

For this original model a reduced zero-volume prime with (v(t)=1) must exist, and all distinct divisorial valuations above this base value have positive original volume order. The two actual section lattices must obey

\[
\ell_1=7(n-1),\qquad \ell_2=44n-25
\]

for one integer (n). The source retains the original derivation rather than assuming that the equation model is a compact realization: fibre multiplicity divides both 2 and 5; the primitive null slope denominator divides both 7 and 44; the presentation Euler characteristics are 7 and 25. The previous reviewed original derivation is used with all its stated geometric hypotheses. These conditions are not applied to an arbitrary singular equation without a proposed original realization.

The new result excludes the full 38-dimensional original perturbation space when (M=X_0+X_1+X_2+X_4), and then all linear normals with nonzero (X_0) coefficient. The exact lengths 9/57, 9/58 and the diagnostic tangent lists are stated for the assigned displaced normal; they are not promoted to uniform lists for every nonzero-(X_0) normal. A separate (M=X_4) calculation proves the full original lengths 7/44 on one specified 32-dimensional affine-root family. The reciprocal-root family is an unresolved next task in this exact source. Later I33 or I34 work is not used to fill that gap in this review.

## 2. The original global coefficient spaces and residue convention

On (X_0=1), the original independent coordinates are (a,x,y), with

\[
f=4ay-3x^2,\quad h=3af-2xy,\quad s=9xf-8y^2.
\]

The two remaining quadratic relations follow identically; all five are kept when working in the projective coordinate ring. Main's earlier direct elimination of all 28 quadratic products gives 23 independent hull quadrics. Restriction to ordinary jets of orders below (4,3,2) at the original point has the stated ranks 17,10,4, hence kernel dimensions 6,13,19. The degree-labelled union has dimension 38. The particular (K_0=y^2+X_0s/8=9xf/8) column is part of the original kernel and must not be discarded merely because its displayed monomial (y^2) has low order before the hull relation.

The full degree-two equation lattice has rank 22: the coefficient of (s^2) in the equation is a unit modulo (t), so one removes that original quadratic column over the original DVR. This operation is different from removing a column separately on each selected residue branch. Both linear and quadratic maps are evaluated in the same original equation and with the same branch and uniformizer conventions.

The volume is the stated unit times (t\operatorname{Res}(dt\,da\,dx\,dy/Q)). On a true quadratic presentation (n^2=C), let a base valuation have log discrepancy (A_\tau), (m=\tau(t)>0), and (r'=\tau(C)). For a lift with ramification index (e), the base three-form has order (eA_\tau-1), (t) contributes (em), and (n) contributes (er'/2). The resulting order is

\[
e(A_\tau+m-r'/2)-1.
\]

For (C=tb) it is (e(A_\tau+(m-\tau(b))/2)-1). This includes the different of the original quadratic extension. Odd (r') gives (e=2). For even (r'), the leading unit must be tested in the actual residue field: a nonsquare gives one unramified residue extension, and a square gives two original factors. Splitting over an algebraic closure would not give the required number of original primes.

I also checked that this source uses an algebraic local construction for the critical point. The derivative in the normal direction has unit derivative modulo (t). Its chosen solution therefore lies in an étale neighbourhood; the associated divided critical value is regular there. Selecting that solution in the henselian local field preserves the valuation and residue field. The Morse unit has reduction 1, so this change neither creates a ramified constant extension nor changes the quadratic factor under examination. This pays the interface between a formal calculation and the algebraic theorem used next.

## 3. The one external local theorem and its application

I opened and read the theorem on page 1 of [Kawakita, *Inversion of adjunction on log canonicity*](https://arxiv.org/pdf/math/0511254). In the characteristic-zero setting, the ambient is normal, the reduced divisor has no common component with the other effective boundary, and the log canonical divisor is real Cartier. Log canonicity near that divisor is equivalent to log canonicity of its normalized different. Here every application has a smooth ambient and a smooth Cartier section, so the different is the ordinary restricted half-boundary.

In particular, for a regular (g) with nonzero (g_0=g|_{t=0}), the half-plane pair being log canonical gives

\[
\tau(g)\le2(A_\tau-m).
\]

The boundary (g) has no component (t=0) because (g_0\ne0). This is an inequality for every divisorial valuation centred over the relevant locus, not a finite list of weight vectors. The source uses a plane test line in exactly the same way; the restricted half-divisor has coefficients at most one and the test line is not a component of the residual boundary. These hypotheses are verified separately in the collision cases below.

## 4. Exhausting the exterior and the original line

The exterior chart is complete. On (s=0), imposing (h=0) and the five hull equations forces (f=y=x=0), so the complement of (L_s=[X_0:X_1:0:\cdots:0]) is covered by (h=1). The displayed inverse with coordinates (u=f,v=X_1,z=s) has denominator (6-uz), a unit everywhere along (z=0). Substitution into the five hull equations confirms it, including points where the earlier chart (X_0=1) is unavailable.

For the assigned normal, the first base coefficient in that chart is

\[
q_1=((1+3u)v+d(u))^2+k(u),\qquad
d(u)=u^3/2+u-3u^5/4,\quad \deg k\le2.
\]

Off (1+3u=0), the restriction to any constant-(u) test line is a genuine quadratic in (v). It has zero multiplicity at most two, which proves the half-plane pair is log canonical even at a repeated root. On the collapsed line, the exact value (d(-1/3)=-113/324\ne0) is essential. Setting (U_0=u+1/3) and the source's coordinate (W_0) gives either a unit, or

\[
U_0\{2d_0W_0+k_1+U_0(W_0^2+k_2)\}.
\]

At the unique intersection the second factor has nonzero (W_0)-derivative. Both factors are smooth and transverse. This checks the whole collapsed line, rather than only its generic point. Completing the actual (z)-critical graph gives (n^2=tb) with (b_0=-q_1). The inequality in section 3 then yields volume order at least (3em/2-1>0) over the exterior.

On (L_s) the first coefficient is ((X_0+X_1)^2). Away from (q=[1:-1:0:\cdots:0]), the equation solves for (t), and the original form is (t) times a regular volume generator. Pullbacks to further divisors have positive order. This includes the generic point of the line, the original point (p), and the point (X_0=0). Thus only the displaced point can support the required reduced prime for this normal.

## 5. The true displaced inverse and stationary value

A reduced original prime centred at (q) has positive integral values of (a+1,x,y,D), and (v(t)=1). All the finite ratios used in the source are consequently integral at it. In the chart (x=tZ,y=tY,a=-1+tA,D=tN), direct solution gives

\[
A=\frac{N-1-Z+4Y+3tZ^2}{1+4tY},\qquad J=1+4tY.
\]

Main independently reconstructed this inverse and all 38 column derivatives. The chain rule includes (A_N=1/J), and the actual normalized equation (\mathcal F=t^{-3}Q) starts as

\[
N^2+(16c_{1,44}-48c_{1,45}+144c_{1,55})Y^2
 +(4c_{2,14}-12c_{2,15})Y+c_{3,11}.
\]

The three coefficient rows have rank three. Setting the last polynomial (H) to zero leaves exactly 35 parameters. The critical section is obtained from the actual (\mathcal F_N), not by setting (D=0). In particular the term (72sxy) and every original (G_{j,a}) enter the derivative formula. The example with extra (tf^2+t^2af) has the stated initial drift (t(16Y^2+4Y)), so a zero-graph replacement would be wrong in general.

The Jacobian of (dt\,da\,dx\,dy) is (t^3/J). Cancelling the equation's (t^3) leaves the original single factor (t), together with the units (J^{-1}\partial N/\partial n). The volume formula in section 2 therefore applies without an omitted power. This is also why calculations made only in an unshifted normal cannot settle the lifting problem.

If (H\ne0), the central radicand is (-H(Y)). Its half-divisor is a union of lines of multiplicities at most two, or empty. The resulting inequality for (C) gives volume order at least (2em-1>0) at every lift. If (-H) is a square there are two generic original factors, otherwise one quadratic residue factor. Their collisions over particular values of (Y) are covered by the same inequality. At a generic simple factor the volume order is 1.

## 6. The entire stationary collision family and arbitrary further flags

When (H=0), the first stationary value is (C=tb). In (K=Z+2Y/9) the negative central residual is

\[
1296K^2Y^2+K(A_0+B_0Y+C_0Y^2)+Y(D_0+E_0Y+F_0Y^2).
\]

Main's independent all-column calculation gives exactly the six-dimensional span (Y,Y^2,Y^3,Z,ZY,ZY^2) on the nullspace of the three leading constraints. There are no extra degree-four perturbations: the only quartic is the square of the leading (s/t^2). The six residual parameters are independent. Thus the source's plane analysis applies to the whole original coefficient space on this stratum.

For (Y\ne0), a constant-(Y) line sees a quadratic in (K) with nonzero leading coefficient. On (Y=0), if (A_0\ne0) the curve is smooth at its only intersection; if (A_0=0,B_0\ne0) the factor (Y) and the other factor meet transversely; if (A_0=B_0=0,D_0\ne0), the residual factor is a unit near the line. In the last case the expression is

\[
Y^2\{1296K^2+C_0K+E_0+F_0Y\}.
\]

The coefficient-one test line is now (Y=0). The remaining half-boundary has no component equal to that line and restricts to half a nonzero quadratic. Inversion of adjunction permits the double-root tangency case as well as two transverse components. This verifies log canonicity in every row, including the apparent worst contact of a parabola and the double line.

The rational-square criterion follows by the quadratic (K)-discriminant: its constant and low-degree coefficients force (A_0=B_0=0), then (D_0=F_0=0), and (E_0=C_0^2/5184). Conversely those equalities give (Y^2(36K+C_0/72)^2). Being a square here does not split the original quadratic over the generic first plane: (C=tb) still has odd (t)-valuation.

Consequently (r=\tau(b)\le2(A_\tau-m)) for every divisorial valuation in the finite chart. Inserting this in the original order formula gives strict positivity. In the especially relevant case (m=e=1), a zero would require (r=2A_\tau-1), one larger than the allowed upper bound. Arbitrarily long flags, rational offsets, nonmonomial valuations and all translated specializations are included because the inequality quantifies over every divisorial valuation of the smooth base. Finite weight tests do not supply that quantifier.

For valuations at (q) with (v(t)>1), finite ratios need not be integral. The source supplies the unscaled derivative test involving (Q_a), but does not claim positivity in every such outside chart. This is not a gap in excluding the required original prime: that prime must have (v(t)=1), and all its ratios are integral. The candidate envelope preserves this distinction.

## 7. The complete generic nonsplit lattice, including its resonance

The full source basis has orders ((0,1,1,1,2,2,2)). Its divided residues are

\[
1,K,Y,P_*,K^2,KY,YP_*,\qquad
P_*=N_*+gY,\quad g=113/27.
\]

When (-H) is nonsquare, (1,P_*) are independent over (\mathbb C(K,Y)). This proves independence over constants of all seven residues and the first length 9. All coordinates are original section combinations; the basis change has a constant unit determinant over the base DVR.

The 23 indicated quadratic products form a basis of the entire hull quadratic lattice. This can be checked before imposing the equation by their jets at the displaced point, or directly in the affine hull polynomial ring, as done in the complete author checker. The source then uses the original equation to remove the product (33) and replace (55) by (55/t). This is a valid integral change of equation lattice: the coefficient of (55) in the equation is a unit, that of (33) is (t) times a unit, all other coefficients are divisible by (t), and the (tG_1) columns involve only (f,h,s), which introduce no leading (33) term in this basis. Higher base degrees cannot cancel that coefficient. Solving the relation in both directions proves the asserted basis; it is not a nonintegral column rescaling introduced merely to lower a determinant.

The residue relation is

\[
P_*^2=2gYP_*-(g^2+h_2)Y^2-h_1Y-h_0.
\]

Set (c=g^2+h_2). The source's successive groups give five independent quadratic forms, six independent cubic forms, a new (Y^3) when (c\ne0), the transferred (K^2Y^2), and five independent fourth-order forms. The last fourth-order term always includes (2gY^3P_*), where (g\ne0). Comparing coefficients of (1,P_*) proves the independence claims across degrees.

At (c=0), the stated integral combination of (B_3B_6,B_2B_6,tB_2^2,t^2B_0B_2) cancels its third-order residue. Its next residue contains (-1296K^2Y^3). This comes from the fixed quartic correction to the same equation, multiplied by (Y); every perturbation and every competing correction has smaller total degree. Reduction by the quadratic relation cannot increase that degree. Thus the one elementary order rises by exactly one, rather than disappearing or requiring an unbounded further search.

The complete lists are therefore

\[
\begin{array}{c|c|c}
\text{map}&\text{orders}&\text{length}\\\hline
H&0,1^3,2^3&9\\
2H,\ c\ne0&0,1^3,2^5,3^8,4^5&57\\
2H,\ c=0&0,1^3,2^5,3^7,4^6&58.
\end{array}
\]

Main independently recomputed the original seven and 22 columns for three nonsplit equations, including the resonance. The results match all three lists. Constant-field elimination includes every positive shift by the original (t); attaining a full-rank graded block proves subsequent blocks remain full. Combined with the uniform residue proof, this checks the complete lattices, not just a bounded lower estimate.

## 8. The two tangent valuations, original multiplicities and diagnostic limits

For the actual diagnostic pencil (Q_d), the central residual is (-1296K^2Y^2). The source pays primitivity from the independent restrictions of the base coefficients to (L_s), and pays existence of a smooth geometric generic member for general (J_2). On the central section at (t=1) the only relevant base point has a nonzero transverse derivative from ((a+1)h); off the common (f=h=s=0) locus the varied quadratic is basepoint-free. Smoothness of the particular rational coefficient choice is not asserted or needed for its local lattice calculation.

At the (K=0) tangent, the leading equation after the specified substitution is

\[
U^2+(1064/3)Y^2-12Y.
\]

Its linear term at (Y=0) makes the radicand nonsquare in the actual generic residue field, including when the quadratic coefficient varies to zero. This is one unramified original residue prime, (v(t)=1), with positive volume order 1. At the (Y=0) tangent, the displayed product of two linear functions of (W) has distinct roots over (\mathbb C(T)), so is nonsquare there. The original quadratic has odd valuation and is ramified. The auxiliary choice (t=\pi^2,D=\pi^5U) retains original value group (\mathbb Z), since 2 and 5 are coprime. It gives (v(t)=2) and volume order 2.

Main independently reconstructed both full normalized equations and evaluated the unchanged original 7+22 systems in each. For the second one, shifts of source coefficients are by (\pi^2), never by (\pi). Both complete whole-original-(t) lists are

\[
(0,1,2^3,3^2),\quad (0,1,2^3,3^3,4^5,5^6,6^3),
\]

with sums 13 and 84. The equality of the lists does not identify the primes or their original multiplicities. These have positive volume and cannot serve as the required reduced zero prime.

The author checker also evaluates the generic doubled first plane, the two constant split branches and the two meeting split branches, obtaining 9/57, 10/65 and 10/68 at the specified coefficients. I read the actual reduction and original-base shifts for those tests and checked the finite tangent offsets and their collisions against the displayed true stationary equation. The source correctly labels the split values as diagnostic examples; it does not claim parameter-independent lists. The every-centre proof is the valuation inequality in section 6, not an extrapolation from these examples.

## 9. Why every nonzero X0 normal is included

The additional geometric lemma is valid: if a plane polynomial of degree four has top homogeneous part a nonzero multiple of two independent squared linear forms, its half-divisor is log canonical at every finite point. Indeed (\lambda^4P(z/\lambda,y/\lambda)) is a polynomial family with a simple-normal-crossings half-boundary at (\lambda=0). Adjunction inversion gives a log canonical neighbourhood of the origin in the three-dimensional total space. Any non-log-canonical point of the original plane would give the non-log-canonical curve ((\lambda,\lambda p')) over (\lambda\ne0): there the pair is a product under an invertible change of coordinates and a violating divisor extends with unchanged discrepancy. The curve meets every open neighbourhood of its limit at the origin. This is a contradiction. Nonclosed centres specialize to the non-log-canonical closed locus. The argument does not presume that the whole central plane's neighbourhood is a product.

For (M=dX_0+bX_1+\lambda X_2+\eta X_3+\gamma X_4+\mu X_5+\kappa X_6), (d\ne0,b\ne0), the only zero on (L_s) has (a_0=-d/b\ne0). The true normal inverse has derivative (b), a unit. The first normalized coefficient is (N^2+H(Y)), with (H) of degree at most two. If it vanishes, the first remaining stationary coefficient has quartic top part (Y^2(36a_0Z-8Y)^2). These linear factors are independent because (a_0\ne0). All other terms have total degree at most three, including those produced by the true nonlinear inverse. Taylor degree in the scaled variables is bounded by its base order; the terms (t^jG_j) contribute at most degree (4-j\le3). The stationary displacement changes no first residual coefficient when (H=0).

Main's series calculation keeps all five added normal coefficients and (a_0) symbolic (with the normal derivative normalized to one for the computation). It verifies these degree bounds for all 38 original columns and the fixed quartic. The written proof handles an arbitrary nonzero derivative (b) by solving with that unit; it does not rely on changing the prescribed original base parameter or on declaring the computed rational examples generic.

For (b=0), the zero is at (X_0=0). The chart (X_1=1) has the exact inverse

\[
f=(2Bh+3x^3)/(6-Bx),\quad y=(Bf+3x^2)/4,\quad s=3xh-2yf.
\]

The normal derivative in (B) is (d\ne0), and the original drift is (tB). The leading perturbation is the source's quadratic in (Y); when it vanishes the fixed quartic is (9Z^2Y^2). Main independently checked all five hull identities in this chart and all original column degree bounds using the actual homogeneous quadrics, not an invalid substitution into the (X_0=1) affine expressions.

Finally the general exterior normal is ((3du+b)v+d_1(u)), with the stated (d_1). At its collapsed line, a nonzero (d_1(u_0)) gives the previously checked unit/transverse cases. If it vanishes, the successive alternatives are a unit, a simple component, or (U_0^2(W_0^2+k_2)). The last half-boundary has normal crossings, including (k_2=0). Thus the exterior is also covered for every such normal. The first trace-zero reduced prime is absent in each case, which proves the asserted exclusion without requiring all higher-multiplicity outside-chart competitors to be classified.

## 10. The separate X4 leading polynomial and first lattice

At the generic original line, the true coordinates (a=A,x=tX,f=tF) give Jacobian (t^2/(4A)). Since (Q=t^3\mathcal P), the original leading factor (t) cancels as well. A simple root of the displayed initial polynomial (P_A(F)) therefore has zero original volume. This is a change of geometry from the displaced case and is correctly treated separately.

When (P_A) is irreducible quadratic, (1,F_*) are independent over (\mathbb C(A)); comparing (X)-coefficients and then powers of (A) proves independence of the seven divided original linear residues. The first index is 6. Two distinct rational roots give two distinct original zero primes. At a repeated root the coefficient (81F_0^2X^2) in the next layer is nonzero; other original perturbations have (X)-degree at most one in that layer. The critical value thus has odd (t)-order. The resulting original ramified prime still has volume zero, with (v(t)=2), and rules out a different reduced original prime by the strict competitor condition.

When the quadratic coefficient vanishes identically, (p_1(0)=2) and (p_0(0)=1); there is a genuine rational root. The source correctly reduces its numerator and denominator before classifying the first index. A reduced degree-two ratio gives five independent pure (A)-functions; a nonconstant Möbius ratio gives exactly one linear relation among them. A constant ratio is separate. The one dependent section in the Möbius case acquires a nonzero quadratic (X^2) coefficient (-81R F_0^2/p_1), so the first length is 7. The constant case has first length 8. No condition on the second lattice can be omitted when the first length is 7, since it forces the same (n=2) and hence required length 63.

## 11. All 32 free coefficients of the affine-root family

For the six fixed coefficients in the source, (F_0=(A-1)/2). The seven displayed sections are a unimodular original DVR basis. Main derived their matrix in the original seven homogeneous coordinates, found determinant (-32/27), and inverted it exactly. Their divided residues have weights ((0,0,1,1,1,2,2)) and forms

\[
1,A,X,A^{-1},A^2,S=AX-1/(36A^2),
\quad V=C(A)X^2+D(A)X+E(A),
\]

where (C(A)=-81(A-1)^2/(8(A+1))\ne0). The functions (D,E) may vary arbitrarily with the free coefficients; the residue proof never fixes them.

The selected 22 products have total weight 46. In degree zero in (X), seven residues give (A^{-2},\ldots,A^4). The next group supplies five independent (X)-coefficients and one extra pure (A^{-3}), which is not in that span. The six degree-two leading coefficients reduce, up to common constants, to (1,A,A^2,C/A,C,A^2C). Poles at zero and (-1), and degree at infinity, prove independence. Main independently cleared one common denominator and found a nonzero determinant 4 for the normalized six functions. The two cubic coefficients and quartic coefficient then finish the triangular comparison in (X). Lower terms (D,E) cannot change it. This proves independence of all 22 residues for every free parameter.

Independence alone gives the selected-product lattice, not yet the original quadratic lattice. The missing original products in this section basis are (04,05,13,15,16,34). Restrict the five original hull relations to those six columns. Their signed cofactor vector pairs with the fixed equation to (-729t^2/32). Main computed this from its independent full basis inverse. It also reconstructed the six leading constraints directly on the 38-dimensional original perturbation space, found their rank six, and applied the determinant functional to all 32 vectors of the resulting nullspace. Every contribution starts at order at least three. Thus no exceptional free parameter cancels the order-two coefficient.

The five original hull quadrics and (Q\bmod t=s^2) are independent modulo (t). The ambient equation quotient is free, and the index of the chosen 22-product lattice in the actual one is exactly two. Applying the same divisorial extension lattice gives

\[
\ell_1=7,\qquad\ell_2=46-2=44.
\]

This is a uniform original-lattice statement over all 32 parameters. It excludes the required 7/63 pair. Any different proposed original prime is also excluded, because this actual generic-line prime has zero volume. The two individual pencil calculations 8/50 and 7/44 in the source illustrate the constant and affine cases but do not carry the uniform proof.

The primitive and smooth-geometric-generic qualifications of the exhibited families are kept distinct from exact local calculations on a rational sample. The selected generic coefficient variations supply smooth members by the specified base-locus derivative and basepoint-free variation. There is no assertion that every coefficient of the 32-dimensional space yields an integral smooth generic K3. A coefficient that fails that original hypothesis is already ineligible; the lattice argument applies wherever the indicated original branch exists.

## 12. Computation record, exact scope and decision

The Main checker completed with exit code zero and empty stderr. It verifies the global 6/13/19 dimensions, all-parameter displaced and infinity degree bounds, all 38 true assigned chain rules, rank three leading constraints and rank six next residual image, exact exterior identity, the full 32-dimensional affine-root free space and order-two quotient determinant, and five paired original maps. Those maps are the nonsplit linear, nonsplit conic, nonsplit resonance, unramified tangent and ramified tangent equations. They give respectively 9/57,9/57,9/58,13/84,13/84. The last shifts by the original base power two. The output consists of two progress JSON lines followed by its final JSON object; it is not represented as a single JSON document.

An initial local checker assertion accidentally included the formal zero monomial contributed by zero polynomial columns in a coefficient-matrix support inventory. The rank was already six; filtering rows whose coefficients all vanish corrected the support assertion. No source theorem, original coefficient or expected length was changed. The initial stderr is preserved separately. The corrected checker and final output are the pinned evidence for this review.

The complete author checker was also read. Its earlier recorded run is successful with empty stderr and includes the other split diagnostics, stationary finite flags, all 38 next boundary layers, the exact six-column determinant and both individual X4 matrices. Finite replays verify the claimed arithmetic and implementation. The proofs of all-centre positivity and the all-parameter X4 index rest on the written discrepancy, independence and determinant arguments reconstructed above.

The candidate envelope matches those results. In particular it does not state that all (M=X_4) cases are resolved, that all nonzero-(X_0) normals have identical lattice lists, that the doubled tangent is an original reduced prime, or that compact realization follows from a smooth equation sample. It leaves the reciprocal Möbius family, other normals and presentations, original global realizability/contact, and the unrestricted parent mission open. The contact counts 84,252 and (204+\mu_X(0)) are inherited remaining obligations on an actual survivor, not an isolated-Milnor computation on the positive-dimensional singular support here.

I therefore approve this exact frozen source and statement as a restricted mathematical result. A canonical publication must preserve the entire model, original field, global coefficient kernels, true critical graph, original-base shifts, diagnostic qualifiers and unresolved X4 family. It must also preserve the exact archived I28 original inputs through their existing archive/manifest/restorer, rather than changing frozen raw bytes. This review is not an independent execution-line dispatch and does not stop research on full MKC-ULTIMATE.

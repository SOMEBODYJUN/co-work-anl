# Full different-author bearing: all X4 coefficients and the first X5 lattice

**Reviewer:** Main `/root`, Boss1, RUN `ultimate-boss1-20261129`. **Decision:** approve the exact local statement in `MKC-K3-X4-MOBIUS-ALL-COEFFICIENTS-AND-FIRST-X5-LATTICES-V1-REV1`, semantic pin `09d9fab66b6fe80f96068106495472b1581bb6c7b2ace42f9851dc4b53579b4f`, raw SHA256 `7a532938c035918c33c732ad6dc2152abd7a5a6609e350e5f194eb9967a94720`. Its sole mathematical author is `/root/mkc_independent_reciprocal_mobius_r33`. Main was not a coauthor and supplied that isolated worker no mathematical feedback. This report is not sent back into the independent line.

I read the entire 32,799-byte mathematical source `independent/round033.md`, SHA256 `e7e1cca80680e2fc418eecbd0a1ddda7f75393d3df2d6cdc3a5f4f991c3948c8`, its complete 9,191-byte checker `independent/round033_mobius.py`, the frozen statement, and its original-coordinate interfaces. The source equals its immutable artifact-note copy. All 47 ordered frozen references, totaling 827,104 bytes, are checked at their exact hashes. The earlier original-model constraints and global hull reconstructions retain their existing full bearings. Here I reconstruct the new root classification, true first graph corrections, coefficient-uniform residue independence, both original lattices, and the geometric diagnostic pencils. The author checker was replayed successfully, including all six complete pairs of original section matrices. A new Main checker imports only Main's previously reconstructed hull and its own coordinate conversion, never the author's checker or its basis lists.

The exact approved conclusions are the exclusion of all 38 original coefficients for the fixed normal X4, the complete `(7,44)` lattices on all admitted nonconstant fractional-linear root strata, and the same obstruction on the stated first 32-dimensional X5 stratum. The different X5 root in the final section has only its first length proved in this frozen source. No I34 result is imported. All assumptions of the specified original smooth simply connected rank-two Chern-null threefold, primitive degree-ten K3 pencil, chosen split V5 hull, original parameter and actual volume trace are retained. This does not settle arbitrary hulls, general K3 pencils, all threefolds, any unrestricted ordinary cone theorem, or either unmarked C statement.

## 1. The original lattices and what suffices to exclude a presentation

The original model is smooth projective, has Cartier Picard rank two and an actual nef Cartier L with `L^3=c2(X)L=0` and `L^2≠0`. In the branch under study its connected K3 pencil is presented on the fixed smooth quintic del Pezzo threefold, by a primitive cubic in the original base parameter t. The trace has exactly one simple zero. The existing model argument forces its vertical fibre prime to be unique and reduced: rank one of the restriction kernel makes distinct fibre components have zero mutual ample intersection, which would disconnect the connected fibre; the integral Riemann–Roch divisibilities `e|2` and `e|5` remove the fibre multiplicity. The same integral polarization lift is used in both degrees. The slope denominator divides 7 and 44, so it is one. Consequently the required extension lengths are

\[
\ell_1=7(n-1),\qquad \ell_2=44n-25,\qquad n\in\mathbb Z.
\]

These are antecedents of this conditional branch, not arbitrary numerical choices. A reduced original volume-zero prime with first length 7 fixes n=2 and requires second length 63. Length 44 fails by 19. A first length 6 or 8 already fails divisibility by 7. A volume-zero prime of base multiplicity two cannot be the unique reduced original prime. Two distinct reduced volume-zero primes cannot both occur: if either is proposed as the original prime, smoothness forces strictly positive volume order at the other divisor over the original model. The same strict-positivity observation applies if a proposed original centre is elsewhere. Thus one known offending zero prime suffices; the proof need not list every other centre after that obstruction is found.

Write `(b,a,x,y,f,h,s)=(X0,…,X6)`. The five hull relations are

\[
bf-4ay+3x^2,quad bh-3af+2xy,quad bs-9xf+8y^2,
\quad as-3xh+2yf,quad xs-4yh+3f^2.
\]

They give 23 independent quadratic products. On b=1, the ordinary jets at the original point yield dimensions 6,13,19 for the three perturbation kernels. The word ordinary matters: no weighted surrogate replaces these kernels. In Main's independent construction, all 28 products are reduced by coefficient comparison, then each kernel is the nullspace of the actual low-degree jet matrix. The resulting 38 directions agree as a subspace with the source's explicit lists. Modulo t the extra equation is s², so deleting its one unit relation leaves the free original rank-22 presentation. All lattice operations occur over `R=C[[t]]`, with scalar field `C((t))`; they do not enlarge the constants to `C(A)`.

For a selected original reduced prime, let `N_ext` consist of those generic sections with nonnegative divisorial order. If divided sections spanning the generic section space have residues independent over C, they form an R-basis of `N_ext`: the smallest t-order in any Laurent-series coefficient combination cannot cancel. This is a complete saturation argument, valid for all coefficient orders, rather than an estimate from a truncated sample. Horizontal regularity is inherited from the generic global sections. Under the proposed actual model's unique vertical prime, normal extension is exactly this one-prime condition.

## 2. True original factors at the generic line

At the generic point of `L_s=[b:a:0:…:0]`, set `b=1,a=A,x=tX,f=tF`. The exact hull formulas are

\[
y=\frac{t(F+3tX^2)}{4A},\quad h=3AtF-2tXy,
\quad s=9t^2XF-8y^2.
\]

All five relations vanish identically. The change from the smooth coordinates `(a,x,y)` has Jacobian `t²/(4A)`. With the simple original trace zero and `P=Q/t³`, the volume near a simple finite factor is a unit times

\[
\frac{dt\,dA\,dX}{4A P_F}.
\]

This is an actual birational chart of the original equation field. Localizing its algebraic model at `(t,g(F))`, where g is a simple irreducible residue factor of P, gives a regular discrete valuation ring. Its uniformizer is t and its residue field is `C(A,X)[F]/(g)`. The implicit series merely computes that DVR; it is not an independently selected formal sheet in an unrelated field. At a rational simple root the residue field is exactly `C(A,X)`. The volume order is zero in each such case.

For M=f the leading equation is

\[
p_2F^2+p_1F+p_0,
\quad p_2=1+c_{1,44}+3Ac_{1,45}+9A²c_{1,55},
\]
\[
p_1=2+Ac_{2,14}+3A²c_{2,15},\qquad p_0=1+A²c_{3,11}.
\]

Its coefficient map has rank six. Main independently takes its nullspace inside all 38 original kernel directions and obtains dimension 32. Each of those directions starts at t⁴ in Q. Their t⁴ coefficients have X-degree at most one. The fixed contribution of s² has leading term `(9XF-F²/(2A²))²`; its X² coefficient is `81F²`. These identities were checked from the true hull coordinates on all 32 nullspace directions. The particular source table records the same image by its original labels; the identity for `K0=9xf/8` follows directly from the third hull relation. No subleading h term is silently omitted.

This fixed X² coefficient will both rule out a repeated reduced root and protect residue independence from every free coefficient. The graph correction is always computed from the same equation, `F1=-P_t(r)/p1` in the linear-leading case, not by independently tuning the residue functions of different sections.

## 3. Exhaustion of leading roots

If p2 is nonzero and has two distinct rational roots, the two algebraic localizations just described give two distinct original-field reduced volume-zero primes. That contradicts the original-model condition without any appeal to a later lattice computation.

If the quadratic is irreducible over `C(A)`, adjoining the independent variable X does not split it. In its actual degree-two residue field, the seven divided coordinate residues may be taken as

\[
1,A,X,F_*/(4A),F_*,3AF_*,9XF_*-F_*²/(2A²).
\]

Their independence over C follows by first comparing the X coefficient, which separates 1 and F* over `C(A)`, and then comparing the two field components. The remaining rational coefficients `1/A,1,A` are independent. The orders sum to 6, not a permissible multiple of 7. This uses the nonsplit original residue field throughout.

At a repeated quadratic root r, p0(0)=1 ensures that r is not the zero rational function. Divide by the nonzero generic p2 and take the actual critical graph. Its first critical value has X² coefficient `81r²/p2`, which is nonzero. Hence the radicand has original t-order one. Equivalently the algebraic curve model at the generic root has nonzero t derivative, so it has one prime with a uniformizer z and `v(t)=2`. In the normalized quadratic coordinate the volume is a unit times `dt dA dX/z`; both dt and z have order one, giving volume order zero. This is neither a reduced original prime nor a strictly positive competitor. No ramified base change is used to disguise that multiplicity.

If p2=0 then p1(0)=2, so the leading polynomial is nonzero linear over `C(A,X)`, with simple rational root `r=-p0/p1` and `r(0)=-1/2`. Its reduced degree is at most two. If that degree is two, the five functions `1,A,r/A,r,Ar` are C-independent: multiplying a proposed relation by A and evaluating at zero first kills the r/A term, and the remaining relation would express r as a quotient of two affine functions. The two X-coefficients 1 and r separate the remaining sections. The first length is again 6.

For a constant root, the initial independent residues have orders `0,0,1,1` and functions `1,A,X,A^-1`. Subtract `9rtx` from s to obtain a nonzero A^-2 residue at order two. The adjusted f and h columns have X² coefficients `-81r²/p1` and `-243Ar²/p1`; these are independent over C. Their two orders are also two, giving first length 8. Lower free corrections cannot change these quadratic coefficients. This deals with every constant root, not just one parameter value.

Every remaining root is nonconstant fractional-linear. Factoring `p0=1+cA²` shows that the common factor with p1 has the form `1+uA`, and then

\[
p_0=(1+uA)(1-uA),\quad p_1=2(1+uA)(1+vA),
\quad r=-\frac{1-uA}{2(1+vA)},\quad u+v\ne0.
\]

A constant p0 forces u=0 and the reciprocal subcase; a constant denominator in the reduced root gives v=0 and the affine subcase. A common quadratic factor gives the constant case already excluded. The remaining parameters satisfy uv(u+v)≠0, including u=v. This is exhaustive over C and does not assume generic distinct poles. In all these cases the six leading coefficients are fixed by u,v and the remaining 32 original coefficients are arbitrary.

## 4. Reciprocal family: the missing lower residues are essential

For u=0 and v≠0 use the source's actual linear change to B0,…,B6. Main independently computed its determinant as `32v/27`, a unit of R. Its divided residues at weights `(0,0,1,1,1,2,2)` are

\[
1,A,X,Y,Z,S,V,\qquad Y=A^{-1},\ Z=(1+vA)^{-1},
\]
\[
S=ZX+G,\quad G=Y²Z²/36,\quad
V=-81S²/8+L(A)X+J(A).
\]

The true graph computation confirms that L has at worst a simple pole at A=0 for every one of the 32 free directions; J needs no bound. Main computed all these individual linear contributions, including the fixed intrinsic correction. The four functions `1,A,Y,Z` separate by their poles, the two X-coefficients `1,Z` are independent, and V has a nonzero quadratic coefficient. This proves the entire first lattice, not just its determinant length.

For the 22 selected degree-two products, the first seven pure functions are `1,A,A²,Y,Y²,Z,Z²`. Clearing one common denominator gives a constant-coefficient matrix with determinant v⁷ in Main's normalization. The next five X-coefficients are `1,A,Y,Z,Z²`, with determinant -v⁵. The sixth at-most-linear product is YS; after cancelling its X term by `YZ=Y-vZ`, its residue YG has a pole of order three at zero. The preceding seven pure functions have pole order at most two. This proves independence of all thirteen products through this group.

The first five quadratic leading coefficients are `1,Z,Z²,YZ²,Z³`, with full coefficient determinant -v⁶. The sixth quadratic product is AV. Its leading coefficient cancels in the actual combination of divided residues

\[
vAV+\kappa S²-\kappa XS,\qquad\kappa=-81/8.
\]

Using `(1+vA)S²-XS=GX+(1+vA)G²`, its remaining X coefficient is `κG+vAL`. At zero it has the fixed double-pole coefficient `κ/36=-9/32`; the second term is regular, whereas all previous X coefficients have pole order at most one. This supplies the extra independent column. Finally the two cubic leading coefficients are nonzero multiples of Z²,Z³, and the quartic one of Z⁴. The entire 22-column divided-residue system is independent for every choice of the lower coefficients. Examining only the highest X powers would incorrectly lose both the YG column and this double-pole column.

The selected undivided products have total weight 46. In the six omitted coordinates `(05,06,13,14,15,34)`, the signed cofactors of the five hull rows are

\[
(0,729/(64v),-729/(32v),-729/(32v²),0,0).
\]

Their pairing with the fixed original equation is `729t²/(32v)`. Main derived the original projective coordinate vectors from its own hull basis, transformed all 38 columns, and verified that their entire 32-dimensional leading-kernel subspace contributes only multiples of t³. Thus the relation determinant has exact t-order two on the whole coefficient space. There is no exceptional free-coefficient locus.

## 5. Genuine fractional-linear roots and the coincident-pole case

For uv(u+v)≠0 set `α=u/(2v), β=-(u+v)/(2v)`. The actual B-change has determinant `32v³/(27(u+v)²)`. Its first five residues remain `1,A,X,Y,Z`, while

\[
S=ZX-\frac{r²Y²}{18\beta},\qquad [X²]V=C=-\frac{81r²}{2(1+uA)}.
\]

Main checked these identities from the full original equation, including the subleading contribution from the fixed ah term. Every free contribution to V has X-degree at most one. The pure and linear groups therefore have the same pole argument as above, including the nonzero triple pole supplied after cancelling YS's X term.

Replace product 16 by 06. The six quadratic leading coefficients are now `1,Z,Z²,YC,ZC,C`. If u≠v, YC alone has a pole at zero; ZC has a triple pole at -1/v; and C has a simple pole at -1/u absent from the remaining three powers of Z. Its numerator takes the nonzero value 2 before squaring at that last point. When u=v the latter two pole comparisons become orders four and three at the same point. Neither case assumes anything about V's lower coefficients.

As an independent check covering the collision without a limiting argument, Main formed the complete six-function coefficient matrix over `Q(u,v)` with one common polynomial denominator. Its determinant factors as

\[
-1088391168\,u³v^5(u+v)².
\]

The separately substituted collision matrix has determinant `-4353564672 v^10`. The numerical factors depend on the common-denominator normalization; the nonvanishing factors show explicitly that no u-v restriction occurs. The two cubic coefficients C,ZC and the quartic C² are independent in their respective degrees.

The missing coordinates are `(05,13,14,15,16,34)`. The cofactor vector has only its 16 entry nonzero, namely `-729(u+v)^4/(64v^5)`. The fixed equation

\[
s²+2t²\{b+(u+v)a\}f+(2uv/3)t²ah+t³(b²-u²a²)
\]

therefore has relation determinant `-729u(u+v)^4t²/(32v^5)`. All 32 original free directions are again zero modulo t³ in this determinant. The index is exactly two, uniformly on this entire parameter domain and at the pole collision.

## 6. Affine and first X5 families

For v=0, u≠0 write T=uA. The actual affine change has determinant `-32u/27`. Its residues are

\[
1,T,X,T^{-1},T²,S=TX-u²/(36T²),V,
\qquad [X²]V=-81(T-1)²/[8(1+T)].
\]

The selected pure products cover the seven consecutive powers T^-2 through T^4. Their five ordinary linear coefficients cover T^-1 through T^3; the extra T^-1 S gives the nonzero pure T^-3 term. The six quadratic coefficients `1,T,T²,C/T,C,T²C` separate successively at zero, infinity and -1. Main's complete coefficient matrix has determinant `-1088391168`. Higher degrees separate by X as before. The omitted-coordinate cofactor vector in `(04,05,13,15,16,34)` is

\[
-\frac{729}{32u²}(1,0,0,0,1/2,-t).
\]

The original fixed equation pairs to `-729t²/(32u²)`, and every free nullspace direction contributes a multiple of t³. The t-dependent cofactor is retained; replacing it by its reduction modulo t before checking the lower columns would not be a valid test. This covers the whole affine family.

For M=h the first stated 32-dimensional family has fixed equation `s²+2t²bh+t³b²`, leading graph `6AF+1`, and root `r=-1/(6A)`. It is simple over the original residue field and gives a reduced zero prime. The source's B-change has determinant `-256/3`; its divided residues are

\[
1,A,X,Y²,Y,S=YX+Y^4/108,V,
\qquad V=S²+L(A)X+J(A).
\]

Main checked from every original free direction that L has pole order at most two at zero. The pure quadratic products span Y^-2 through Y^4. Five linear coefficients span Y^-1 through Y^3, and YS adds the pure fifth-order pole. The first five quadratic leading coefficients have Y-degrees 0,1,2,4,3. For the sixth, `AV-XS` has X coefficient `G+AL`, where `G=Y^4/108`. Its fixed fourth-order pole cannot cancel against AL, which has pole order at most one, or the previous coefficients of order at most three. Cubic and quartic coefficients finish independence.

The missing coordinates are `(05,06,13,14,15,44)`, with cofactors `(0,1/64,0,9/256,0,0)`. The fixed determinant is `-9t²/256`; all 32 free directions vanish modulo t³. This proves precisely the first X5 family, not every X5 normal.

## 7. Recovering the original degree-two lattice and individual elementary orders

The relation index needs to be subtracted rather than added. Let P be the R-span of the 22 selected undivided products. Their independent divided residues give `length(N_ext/P)=46`. The five primitive hull relations and Q are independent modulo t in the 28 formal products; their quotient is the original free rank-22 presentation. Appending the selected product coordinate vectors computes `length(N/P)` by the determinant of the six relations in the omitted coordinates. The four uniform calculations prove that length is exactly two. Hence

\[
\operatorname{length}(N_ext/N)=46-2=44.
\]

For the individual orders choose the omitted product with a unit cofactor: 14 in the reciprocal family, 16 in the mixed family, 04 in the affine family, and 14 in X5. The other five omitted products can then be eliminated over R by an invertible hull minor. This is a primitive elimination, not one over `C((t))` only. Subtract the explicitly listed selected-product combinations when needed to remove its order-one residue. In the reciprocal case that is `(tB0²-B0B4)/v`; in the affine case it is `tB1²`; in X5 it is `tB0²`. The mixed omitted product already has order two.

Call the adjusted product D'. The remaining equation has coefficient `t²` times an R-unit on D', and a unit coefficient on the selected 55 product, because Q modulo t is a nonzero constant times B5². Thus it eliminates 55 and makes D' together with the other 21 selected products an R-basis of N. The adjusted section has order at least two. In the equation for t²D', the independence of the already divided selected residues forbids any term of order less than four, while the nonzero 55 coefficient forces the divided residue at order four to have a nonzero 55 component. Therefore D' has order exactly two, and the replacement preserves independence after division. This also proves there is no exceptional rank drop in any lower block.

Before replacement the selected weights are `0^3,1^4,2^6,3^6,4^3`. Replacing one 4 by 2 gives

\[
(0^3,1^4,2^7,3^6,4^2),
\]

whose sum is 44. The complete linear list is `(0^2,1^3,2^2)`, whose sum is 7. These are elementary orders relative to the same original t and original two presentation lattices. All four families therefore contradict the simultaneous original-model requirements. Together with the leading-root alternatives in section 3, this excludes every one of the 38 coefficients for fixed M=f, even if a would-be original prime is proposed at a different centre.

## 8. Exact finite matrix checks and their scope

The original author's checker was fully read and its retained successful Main replay is `records/independent_round033_checker_output.txt`, with empty `records/independent_round033_checker_stderr.txt`. It verifies the original kernels, all 15 nonzero t⁴ entries among the 32 free directions, the four entire cofactor vectors, all 128 free-column determinant divisibilities, and six actual pairs of original section matrices. The examples are the assigned reciprocal pencil, its dense 32-column perturbation, mixed `(u,v)=(2,1)`, collision `(1,1)`, affine `(2,0)`, and X5.

For each actual pencil it solves the unique root of that same transformed equation in `Q(A,X)[[t]]`. It reduces the original seven coordinates and the original 22 quadratic generators before changing the basis. The one common denominator is taken over every coefficient and every retained layer of both maps. As a t-independent residue-field unit it can multiply the entire map without changing the shifted coefficient relations. There is no evaluation at a generic numeric A and no separate column scaling. The common-denominator degrees are 26,26,29,29,16,26 respectively. The coefficient matrices through t⁴ all give the two full lists above. Full rank at the final block plus multiplication by t accounts for every later layer. These are exact diagnostic checks; the arbitrary-coefficient quantifier comes from sections 2–7, not extrapolation from the examples.

Main's independent checker `main/k3_mobius_root_checks_r33.py` has SHA256 `f8c01c6db899f27cc28edc8a21aeeb0954b496092e24b7bbe5d96d257429d717`. Its successful 4,179-byte output is `records/k3_mobius_r33_root_output.json`, SHA256 `81d2c7dade4cc29fd01c2488360f5f96ef22a6e3c2463c7bb746f74fe6708aab`, with empty stderr and exit zero. It reconstructs the global quadratic basis and all jet kernels from Main's own hull; takes the full 32-dimensional leading nullspace; recomputes the four true basis changes and graph corrections; verifies all 32 perturbation determinant divisibilities in each family; and computes the symbolic pole-rank matrices, including the collision. It does not import any independent-line executable. The several progress JSON lines preceding its final JSON object are intentional output, not multiple mathematical returns.

## 9. Primitive smooth-generic diagnostic pencils

For each M=f fractional-linear family, or the first X5 family, add `t³{(a+b)h+J2(f,h,s)}` with J2 a general quadratic in f,h,s. These are allowed original kernel columns. Restriction to L_s is respectively `t³(b²-u²a²)` or `t³b²`. At finite nonzero t it is not identically zero; at infinity the degree-three coefficient is not identically zero; at zero the equation is s². Thus the homogeneous base-degree-three coefficient vector has no common zero and is primitive.

At t=1 the variable J2 system has no base point off L_s: the hull relations imply that f=h=s=0 forces y=x=0. The derivative in a coefficient of a nonzero square gives smoothness of the universal incidence there, and the basepoint-free Bertini argument gives a smooth general member. On L_s, when u≠0 the two restricted zeros are simple and already give a nonzero tangent derivative. For u=0 and for X5, only the point b=0,a=1 remains. There `(b,x,h)` are smooth coordinates, with

\[
f=(2bh+3x³)/(6-bx),\quad y=(bf+3x²)/4,\quad s=3xh-2yf.
\]

The added `(a+b)h` gives a nonzero h derivative at that point; the quadratic J2 terms have zero first derivatives there. This proves smoothness at t=1 for a nonempty open set of J2. Properness and openness then give a smooth geometric generic surface. It is an anticanonical section on the fixed Fano hull; adjunction gives trivial canonical bundle and the anticanonical sequence gives H¹(O)=0, so it is K3. The hyperplane square is ten; a nonprimitive integral polarization would have a square divisor greater than one dividing ten, impossible.

This verifies the claimed diagnostic geometry. It constructs no compact original threefold satisfying the trace and simultaneous indices. It cannot turn an excluded lattice into a genuine original model.

## 10. Next case and the remaining global debts

The final frozen section changes the X5 fixed equation to `s²+2t²(b+a)h+t³(b²-a²)`, with root `(A-1)/(6A)` and leading slope `6A(1+A)`. The root is simple, so its valuation is reduced and has zero original volume order. The functions `1,A,r,r/A` span the four Laurent powers from A^-2 to A; the two X coefficients 1 and 9r are independent. The adjusted h column has nonzero X² coefficient `-9(A-1)²/[8A²(1+A)]`. Thus its first length is 7. The second lattice is explicitly unpaid in this frozen source, regardless of any later own-line work. No comparison statement here changes that historical scope.

Any survivor outside the proved exclusions would still require both original lattices, all distinct original-field vertical competitors with strictly positive volume order, and the original total discriminant contact 252 with central contact `204+mu_X(0)`, where `0≤mu_X(0)≤48` under the actual isolated-fibre hypotheses. The isolated Milnor-number bound is not applied to the positive-dimensional singular support of a presentation surface. None of the families approved as excluded needs a discriminant calculation after its earlier obstruction. Other normal directions, other hulls, nonprimitive alternatives outside the present hypotheses, and actual compact realizations remain outside this theorem. Full MKC-ULTIMATE A/B/C and the formulation bridges remain OPEN.

The review is a complete mathematical bearing for this exact local source, with an independent uniform algebra check. It is not a registry program verdict, a full parent solution, or an additional mathematical research round.

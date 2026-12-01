# I29 swapped normal: complete different-author mathematical review

**Verdict: approve the exact frozen candidate, with its stated original-model and presentation hypotheses.** The reviewer is `/root`, different from the sole mathematical author `/root/mkc_independent_swapped_normal_r29`. Main supplied no mathematical input to this isolated dispatch. This review does not authorize a general cone-conjecture conclusion or a classification of all primitive cubics. The global exclusion applies to equation (2) of the source, with all 38 allowed perturbation coefficients, the particular split hull and primitive polarization, and the original volume and two complete-section constraints. Section 8's mixed-normal calculation is a diagnostic of one equation, not the full mixed-normal exclusion proved in later work. No later independent result is used here.

The complete source is [independent/round029.md](../independent/round029.md), 35,571 bytes, SHA256 `4f196029b5af8f99ada8f2c10e46892c214d22aff6b096ed3768dc2c4d767fcb`. The freeze is `MKC-K3-SWAPPED-NORMAL-GLOBAL-PRESENTATION-EXCLUSION-V1-REV1`, semantic pin `f205613fc01d83280e99b0ebfc6d941d065813836042d5de080005859e566f6c`, raw SHA256 `62efdbd498bc25992263556d6cb766eef18424e470bcc57d565a20daff11b225`. All 29 ordered content payloads, totalling 559,821 bytes, were checked against that freeze. The full source and full author checker were read. The supporting original-model interfaces in the completed I26–I28 history retain their previous full bearing audits; the new arguments below were reconstructed. Neither reading an old approval nor the byte check is represented as a new proof of all older work.

The [independent new Root checker](k3_swapped_normal_root_checks_r29.py) is 7,268 bytes, SHA256 `273aef92b3e561c2da11b5984a1b89a760e5e325d5ab97f3e89a40c0953f9980`. It imports only Root's own previous affine-hull and complete jet-kernel reconstruction, never an author checker. It uses a different 23-product basis and a separate triangular formal division by the entire unchanged equation, followed by constant sparse elimination with all time shifts. The [exact replay record](../records/k3_swapped_normal_r29_root_replay.json) contains both this output and the separately successful original checker output. Arithmetic verifies finite maps and ranks; the following reasoning supplies the geometric quantifiers.

## 1. What the original model requires, and the full coefficient family

The model is a smooth simply connected projective complex threefold with numerically trivial canonical class, Picard rank two, the stated actual nef Cartier null class, and its connected K3 pencil with primitive square-ten generic polarization. The split smooth quintic del Pezzo hull and primitive degree-three equation are additional fixed presentation data. They are not deduced for every MKC input by this paper. The source retains a smooth geometric generic K3 and the unique simple trace zero. The actual volume form on the equation is a unit times

\[
 t\operatorname{Res}(dt\,da\,dx\,dy/Q).
\]

The source's necessary original conditions are exactly one reduced original vertical prime of value one on the base coordinate and volume order zero, strictly positive volume order at every distinct original-field vertical divisor over that fibre, and the simultaneous complete section lengths

\[
 \ell_1=7(n-1),\qquad \ell_2=44n-25,\quad n\in\mathbb Z.
\]

The previous primitive-fibre and lift argument is used with both divisibilities, not with a guessed lattice normalization. Its two original Riemann–Roch differences force fibre primitivity, and connectedness plus the vertical intersection statement force one reduced prime. Smoothness of the actual threefold gives positive discrepancy for every different exceptional divisor. The primitive null generator is fixed by the coprime seven- and forty-four-column coefficients. The actual equation bundles have Euler characteristics 7 and 25. Consequently the two length tests concern the same integer lift; allowing a separate integer for each degree would invalidate the obstruction.

The affine hull functions are the seven sections

\[
 1,a,x,y,f=4ay-3x^2,h=3af-2xy,s=9xf-8y^2.
\]

Root starts with all 28 products and takes independent columns by exact rational elimination. Their rank is 23, with a different chosen basis from the source. Requiring order at least four, three and two at the specified point gives kernel dimensions 6, 13 and 19. This establishes the completeness of the perturbation space, not just membership of sample polynomials. The source's alternative five scalar pivots in the quadratic relations and its named lists describe the same spaces. Its special `K` section really is a scalar multiple of `xf` by the hull equation. There are 38 free coefficients.

The four coefficient sections of the cubic have distinct point orders 4, 2, 1 and 0: respectively the fixed square, the swapped-normal square, the next nonzero linear term, and the final constant term, with higher-order perturbations unable to cancel them. Thus this is a primitive base-degree-three equation, including at infinity. The central support has positive-dimensional singular locus, so no isolated-Milnor-number formula is silently applied to it.

## 2. The actual critical graph and its volume valuation

In the point chart `a=tA, x=t(N-1), y=tY`, the transformed equation divided by `t^3` has the exact form

\[
 F=N^2+64tY^4+\sum_{i=2}^{6}t^iE_i(N).
\]

The leading second normal derivative is two. Formal implicit inversion determines one critical graph `N=phi` in `t^2 C[A,Y][[t]]`. The quotient `(F(N)-F(phi))/(N-phi)^2` has constant term one and hence a unit square root. Completing the square uses this single actual inverse for the equation and every section. It is not legitimate to change the normal independently in the two section systems, and neither the text nor the checker does so.

Write `g=F(0)`, `p=F_N(0)`, `c=F_NN(0)/2`, `d=F_NNN(0)/6`. Here `p=O(t^2)`, `c=1+O(t^2)`, `d=O(t^2)`, and the fourth-and-higher remainder is `O(t^2 N^4)`. Evaluation at `-p/(2c)` gives

\[
 F(\phi)=g-\frac{p^2}{4c}-\frac{dp^3}{8c^3}+O(t^{10}).
\]

The critical-point correction has order at least six; the residual first derivative at the provisional point is of that order, so its effect on the value starts at order twelve. Division by `-t` gives the exact formula through the source's tested order, including the positive cubic correction in `b=-F(phi)/t`. Omitting that term could alter the seventh coefficient. The defining recurrence, rather than this truncation, controls all later terms and all finite translations.

The first chart's Jacobian has order three and cancels the equation factor `t^3`, leaving the original volume as `t dt dA dY/u` up to a unit in the quadratic normal form `u^2=tb`. For a base divisor of log discrepancy `D`, base value `m>0`, residual value `r`, and extension index `e`, the order is

\[
 e\bigl(D+(m-r)/2\bigr)-1.
\]

This follows by adding the discrepancy of the regular base differential, the tame ramification correction and the valuation of `t/u`. In particular the putative original prime has `m=e=1`, `r=2D-1` and nonsquare residual; a square at that value gives two distinct zero primes, and the next residual value gives a ramified zero prime of base multiplicity two. These are statements about original-field valuations. Rational blowup coordinates give the original subfield, finite polynomial approximations to the formal graph detect the finite valuations, and separating residue coordinates identify the form order. A field extension used merely to see two roots is not substituted for two original valuations.

## 3. The complete affine constraints and local closed flags

The three polynomials `P(A), C(A), B(A)` extracted in the source have degree at most two. Their explicit nine affine coefficients follow from substituting the actual seven hull functions and the 38 permitted perturbations. Root independently expands the chart

\[
 a=tA,\quad x=-t+t^3U,\quad y=t^2W
\]

and solves the entire condition that the equation have no terms below degree seven in `t`. The successive independent ranks are 3, 6 and 9, leaving an affine space of dimension 29. This agrees with, but does not rely on, the author's named coefficient rows. Applying the next coefficient map to the entire nullspace gives exactly the nine monomials `A^i W^j`, `0<=i,j<=2`, and the constant normal-linear monomial `U`. Root's basis gives a nonzero minor `-1190155742208`. The author has a different basis and minor `-396718580736`; equality of those numbers is neither expected nor needed. Both have rank ten.

The true normal derivative on the constraint locus is a constant, as the source's coefficient equations show. The leading equation is therefore `U^2+delta U+J(A,W)`, with all nine coefficients of `J` and `delta` independently available. Its residual discriminant is `Psi=delta^2/4-J`. A nonzero nonsquare yields one unramified zero prime, a nonzero square yields two, and `Psi=0` forces the next coefficient: the central `-64Y^4` contributes `-64W^4`, with no other layer able to cancel that monomial. Thus the latter case really has order four and the ramified base-two zero prime. The assertion is uniform over the entire affine locus.

For the shortest closed flag the tangent must be `Y=0`, since a nonzero transverse component of the central fourth power has insufficient cost. Every finite translated flag is `A=A0+tT`, `Y=beta t+t^2W'`, including affine changes of the final residue variable. The necessary order seven forces the `P`, `C` and `B` tests with required vanishing orders six, four and five. Their degree bound of two forces all three polynomials to vanish identically. Taylor comparison of the resulting residual biquadratic then says that `Psi` has multiplicity at least four at `(A0,beta)`. A biquadratic translated to that point has only one possible degree-four monomial, so

\[
 \Psi=c(A-A_0)^2(W-\beta)^2.
\]

This is a square or zero. The distinct prime above the whole exceptional line is therefore already prohibited, independently of the attempted closed prime's later section matrix. The finite higher critical coefficients in the text are needed to assert the exact order condition, but no adjustment of them changes this necessary leading conclusion.

For a prime dominating that line, finite rational offsets of the free residue variable preserve the generic valuation. A later blowup at one value gives a different divisor. Unless the previous divisor has already supplied a forbidden zero prime, its remaining transverse multiplicity is at most two. Repeated finite point blowups over the residue function field do not increase multiplicity; a key polynomial of residue degree `e` uses at least `e` times that multiplicity. The resulting sum cannot reach the required `2D-1`. Thus the nonsplit first generic-line prime is the case to test in the full section lattices.

The longer closed-flag argument retains the already examined finite-time-chart classification from I25/I28. Its point/curve count gives `D=1+2k+l`; the original competitor bound forces the final multiplicity at least three. The only surviving multiplicity string has `j=k+1-l` initial fours followed by `2l-1` threes. The case `j=0` contradicts the pure central quartic after propagating the final triple tangent. The smooth graph obtained from the second transverse derivative leaves either the regular terminal coordinates or the one quadratic key shown in the source. Finite offsets have their actual stated orders. In the corresponding monic standard expansion, `P=0` implies membership in `(t,y')^2`, preserved by division in the quadratic key. The weight inequalities for the finitely many comparator monomials of cost at most six give at most `4k+2l`, while the required value is `4k+2l+1`. The comparator `(1,1,2)` must therefore also have value at least seven; for `k>=2` it is distinct, and for `k=l=1` the direct argument applies. These are local supplementary exclusions. The global argument in §5 below covers the entire presentation without assuming that this classification lists every possible centre.

## 4. Both complete section maps over the exceptional line above the point

For nonsquare `Psi`, `1,U*` are independent over `C(A,W)`. The source's seven changed global columns form a unimodular change over `C[[t]]` of the original hyperplanes. Their divided residues are

\[
 1,A,U_*,W,4AW,12A^2W,-8W^2
\]

with unsorted weights `0,1,3,2,3,4,4`. Independence over the constants gives all seven elementary orders, including every possible positive-time cancellation. It does not require the residual quadratic to be generic within its nonsplit locus.

The 16 even and six odd products listed in the manuscript have independent divided residues: distinct monomials in the two free parameters, and six independent monomials times `U*`. Adding the normal square gives the 23 hull quadrics by five separate unit pivots. The coefficient of that square in the actual relative equation is `t` times a unit, whereas the last-section square has a unit coefficient. The degree-one perturbations and the first-order changed-square term belong to the retained products. Solving the single integral relation therefore enlarges the product lattice by index one, replacing the last square by its quotient by `t`. This step is essential: merely multiplying the seven normalized sections would give the wrong rank-22 lattice.

The complete lists are

\[
 (0,1,2,3,3,4,4),\qquad
 (0,1,2,2,3,3,4,4,4,5,5,5,6,6,6,7,7,7,7,7,8,8).
\]

Their lengths are 17 and 107. The quadratic constraint alone gives `n=3`, but then the first constraint requires 14, contradicting 17. Thus the necessary common integer lift fails. Root independently obtains both lists from the unchanged original sections of the explicit nonzero-critical-displacement example, using the full actual equation for normal division. That calculation is an independent check of the integral correction; the residue proof above establishes uniformity for every nonsquare residual and all higher coefficients.

## 5. The original singular line excludes every centre in the entire presentation

This is a distinct calculation from the exceptional line over the point. At the generic point of the original line put `a=A`, `x=t(Z-1)`, `y=tW`. Now `A` is a unit and the Jacobian has order two. The equation still has order three, so the original volume's extra factor `t` cancels completely. Its central transverse equation is

\[
 Z^2+H(A,W),\quad
 H=A^2\{\alpha(A)W^2+\beta(A)W+\gamma\},
\]

where `alpha,beta,gamma` have respectively three, two and one free scalar coefficients in the original 38-dimensional space. Root computes this exact rank-six image from all columns, without imposing the earlier rank-nine locus. If `H=0`, the coefficient at the next time order has the uncancellable monomial `64W^4`. The coefficient degree bounds of the three permitted kernels make this uniform.

For a nonzero square `-H` in `C(A,W)`, the two roots are simple at the generic strict transform. Each therefore gives a different original-field reduced prime with volume order zero. If `H=0`, the strict equation is `Z^2+tF1+...` with `F1` a unit at the generic point. The total space is regular there, `t` is a unit times the square of a local parameter, and taking the residue with respect to `t` gives a volume generator. Hence there is an original prime of base multiplicity two and volume order zero. Both cases contradict the required original fibre immediately.

If `-H` is nonsquare, there is exactly one unramified zero prime at this generic line. Its divided seven residues, in the source's order, are

\[
 1,A,Z_*,W,4AW,12A^2W,\Sigma,
 \qquad \Sigma=36A(Z_*-1)W-8W^2,
\]

with weights `0,0,1,1,1,1,2`. The coefficient of `A Z* W` in the last expression prevents any extra constant relation. For the quadratic list the first 17 residues give the stated even monomials and the first five odd monomials. The next four contribute the independent coefficients `-8,36A,36A^2,36A^3` of `Z* W^2`, and the final square contributes `-576A Z* W^3`, absent earlier. None of these arguments assumes an algebraically closed residue field or a generic conic. They require exactly that the quadratic be nonsplit over the original `C(A,W)`.

The same integral hull-basis and equation-index argument gives

\[
 (0^2,1^4,2),\quad\ell_1=6;
 \qquad(0^3,1^6,2^8,3^5),\quad\ell_2=37.
\]

Root's direct matrices reproduce both complete lists. Neither length can satisfy the required integer lift. Therefore this original-line prime cannot be the required original fibre prime. If a proposed original fibre prime is elsewhere, this prime is a distinct zero-order competitor and is again prohibited. The square and doubled cases were already prohibited. This three-way split proves exclusion of every coefficient triple in the entire presentation, including proposed original centres at infinity or outside the local flag list. It does not assert that all other divisors on an excluded equation have positive order; one exhibited prohibited prime suffices.

## 6. Smooth generic K3 diagnostics and the mixed-normal test

The two diagnostics in source (11) lie in the exact 38-parameter family: `xf` is the named cubic-vanishing hull section, and all the displayed third coefficients have the required point order. Their perturbation by arbitrary quadrics in `f,h,s` has projective base support exactly the original line. At `t=1`, the fixed equation restricts there to `X0^2` and meets the line only at the point with `X1=1`. The linearized five hull equations at that point leave local parameters `X0,X2,X5`. The added `X1X5` has derivative one in `X5`, while every other term contributes zero in that direction. Thus this sole base point of the hypersurface is smooth for every perturbation.

Away from the line, some parameter square is nonzero, so the universal incidence is smooth by differentiation in that coefficient. Generic smoothness in characteristic zero yields general smooth sections off the base. Together with the preceding fixed-point calculation, this gives a nonempty parameter open with a smooth `t=1` section, and proper openness gives a smooth geometric generic pencil member. Adjunction and the ample anticanonical sequence on the fixed Fano hull give its trivial canonical line and vanishing first cohomology. Its square-ten polarization cannot be an integral multiple, since a nontrivial square factor cannot divide ten. These are smooth K3 pencils that fail the original threefold tests; they are not counterexamples with the prescribed original Chern data.

For `Qp` the normal translation is genuinely nonzero, and the nonsquare residual persists for every allowed `J0` because the coefficient of `A^2` in its discriminant as a quadratic in `W` is nonzero. For `Qs` the original-line conic is `Z^2+4A^2W`, nonsplit over the original rational function field. Root uses the exact rational control `J0=f^2+2h^2+s^2` to verify the six section matrices, but does not claim that this particular constant choice was separately proved geometrically smooth. General smoothness and the exact matrix computation have different quantified uses.

Finally the mixed normal `x+lambda a+t`, `lambda!=0`, removes this specific original-line obstruction: its first coefficient is a unit at the generic line, so the total space is regular by solving for `t`, and the original form has a positive `t` factor there. The fixed degree-six coefficient in the next exceptional calculation and divisibility by `(1+lambda A)^2` force the possible fivefold zero to `A=-1/lambda`. The diagnostic at `lambda=1` has one actual critical graph and a nonsquare residual with nonzero cubic `W` term. Root independently computes its original linear and quadratic orders as the full lists of lengths 25 and 159. All terms of that equation and their first derivatives vanish along the moving original section `a=-t, x=y=0`, so the geometric generic fibre is singular. The source explicitly states both failures and leaves the full mixed-normal family to the next dispatch. No later result is needed for approval here.

## 7. Remaining conditions and decision

The contact budget quoted at the end is an inherited necessary test for a genuine survivor; these equations fail before reaching it. The proof neither calculates an isolated Milnor number on the singular central support nor treats a local equation as a compact original threefold. The source preserves actual rather than numerical polarization data, common rather than independently chosen section lifts, original-field rather than split-cover primes, and prescribed presentation rather than all possible hull coordinates.

The arbitrary-dimensional and arbitrary-rank absolute and relative ordinary effective A/B, actual coefficient-preserving groups and unmarked model/contraction C remain OPEN. This review approves the exact I29 local and global-presentation assertions and its diagnostic computations, with the immutable ordered contents above. It is one serious different-author bearing review and adds zero research rounds. Any canonical publication wrapper still requires its own exact version comparison; the approval does not apply to a future rewritten statement.

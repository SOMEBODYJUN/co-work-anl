# Different-author bearing review: coupled doubled-line lattices and competing primes

**Verdict: approve the exact conditional local result.** Reviewer `/root` is not the mathematical author of the source. This review introduces no change to its frozen bytes and adds no mathematical dispatch. The original arbitrary-dimensional absolute and relative ordinary effective A/B for the actual groups and unmarked C remains **OPEN**.

Review ID: `MKC-K3-DOUBLED-LINE-COUPLED-LENGTHS-AND-COMPETING-PRIMES-V1-R26-NONAUTHOR`. The reviewed freeze is `MKC-K3-DOUBLED-LINE-COUPLED-LENGTHS-AND-COMPETING-PRIMES-V1-REV1`, revision `3d8d7c97c3684e6b0629311039ff195c86f9f7f3c358ef6b83cf944f685e7c99`, raw SHA256 `42f5173aa560d23a34de99ad3a2256dc5b96c9b81b425170533fb16eac4cc151`. Its mathematical author is `/root/mkc_independent_nonreduced_double_line_r26`.

## 1. What was read, reconstructed and accepted

I read the entire [round026 source](../independent/round026.md), 42,537 bytes, SHA256 `44db41a06a72d17fe11e2552c3cf046017627bb8f5927360bfdb16480ab62b2c`, and the entire [author's checker](../independent/round026_coupled.py), 10,620 bytes, SHA256 `2848364fc1523165ad33004deb2aeb98f0bd0bc1f3d4663871e0b419c0879308`. The first frozen content ref is an immutable complete copy of the same source. All twenty ordered frozen references, totalling 419,465 bytes, matched their raw hashes. [The byte verification and separate author replay](../records/k3_doubled_line_r26_author_replay_and_freeze_verification.json) records those checks, including the complete output. A successful replay is evidence about the calculation, not the basis for accepting the geometric proof.

I reconstructed all the new arguments: the coupled maps, selected lattices, multiplication of obstruction modules, the global quadratic normal derivative, the unbounded competing-valuation inequalities, the extra product argument at the next flag, both central-curve constructions, and the full scope of the diagnostic cubic. The predecessor's original-model reductions and regular/quadratic-key flag classification are used with their previously audited assumptions. I read the entire [different-author I25 bearing report](../informed-a/review_k3_reduced_first_curve_exclusion_r25.md), 32,556 bytes, SHA256 `02f3a3fc0e8e363420a60c72e483af6409c3488a4601a95814d14f47debd8aff`; its bound approval is `f2cbedfeec32599f1817b135e63f8be5b8307378bb24a94cc85998c210e50218`. The earlier [original competing-prime reduction](../../../../archives/morrison-kawamata-cone/state/k3_competing_fibre_valuations_and_reduced_point_centres.md) and [point-flag/depth result](../../../../archives/morrison-kawamata-cone/state/k3_reduced_point_flags_seven_to_nine_and_depth_bound.md) have separate source and publication approvals. This is an incremental full bearing review of the new source with that explicit reviewed lineage, not a claim that I freshly reread every historical primary theorem in all twenty references.

I also independently read the relevant primary descriptions of the two del Pezzo models: Furushima, *Mukai–Umemura's example of the Fano threefold with genus 12 as a compactification of C3*, §1, especially the V5 model, Lemma 1 and Proposition 1, [DOI](https://doi.org/10.1017/S0027763000004141); and Bauer–Catanese, *S5-equivariant syzygies for the Del Pezzo surface of degree 5*, §2, [DOI](https://doi.org/10.1007/s12215-020-00483-9). These sources supply the ambient model and plane-frame/conic-pencil descriptions. Neither source is being cited as proving the new obstruction-module injection or the new global critical-value argument.

The [independent checker](k3_doubled_line_recompute_r26.py), 7,726 bytes, SHA256 `bc992b5955a6bc06e8c1afaa6567cb90eed411e887c4e10f4a766dfde9134202`, imports no author code. It computes actual plane jet ranks, both selected determinants, all seven possible low linear pivot sets at the next flag, the distinct product costs, symbolic inequalities for every allowed flag length, and the projective equations. Its [exact output](../records/k3_doubled_line_r26_root_recompute.json), 2,774 bytes, SHA256 `8ac8e9737d16861f2e47ebfffb008812a8f5eec99a6f741c1fc89b592bc22794`, passed. The proof below explains the geometric interfaces that this finite algebra does not establish on its own.

## 2. Exact original model and conclusion

The source concerns the actual smooth simply connected complex projective threefold X with numerically trivial canonical class and Cartier Picard number two, and its actual nef Cartier L with L cubed and c2(X)L zero but L squared nonzero. It additionally retains the actual connected K3 pencil, primitive polarization of square ten, a chosen split smooth quintic del Pezzo hull V, and the primitive base-degree-three presentation with smooth generic fibre. At the unique simple zero of the original volume trace it assumes the actual equation

\[
 Q=s^2+tq_1+t^2q_2+t^3q_3,
 \qquad q_i\in H^0(V,2H),\qquad D=(s=0)\text{ smooth},\qquad q_1|_D\ne0.
\]

The paper does not establish that every threefold in the full cone conjecture has such a hull or presentation. The conclusion is that this original presentation cannot have either of the following specified first central curves:

1. C=2E+R, with E a line on D, R smooth in |2H_D-2E|, and R intersecting E as 3p+p' at distinct points off the three other lines meeting E. The same argument covers the smooth contact divisor 4p, with the same avoidance condition.
2. C=2E+R, with R integral, having its sole ordinary node at p, one branch tangent to E to order exactly two and the other transverse, R|E=3p+p', and the two indicated points off the three meeting lines.

The genuine original regularity test supplies one integral reduced fibre valuation. After eliminating the normal square, its restriction w to a smooth three-parameter base has

\[
 w(t)=1,\qquad w(b)=2d-1,\qquad A_P(w)=d,\qquad v(u)=d,
 \quad u^2=tb,
\]

with nonsquare leading residue. Every distinct base prime tau with tau(t)=1 must satisfy tau(b)<=2A_P(tau)-2. Both section lattices arise from the same original lift and the same integer n:

\[
 \ell_1=7(n-1),\qquad \ell_2=44n-25.
\]

I checked that the source consistently keeps these two equations coupled. No separately chosen twist, adjusted quadratic lattice, arbitrary residue field extension, or new model supplies one of the two numbers. The original-field lifting and volume-order formula are the previously reviewed geometric input. In particular a competing prime is useful only after it is realized in that same field and shown distinct from w. The constructions below do both.

The primitive volume/discriminant requirement of the original family remains an additional necessary condition. The exclusions in this source occur before that test and therefore need no replacement of it by a plane Milnor number or a finite search depth.

## 3. Actual section spaces and the selected row systems

There are seven global hyperplane columns. Degree two is the twenty-two-dimensional relative quotient of the twenty-three-dimensional hull system by the actual equation, not an unrelated set of local quadrics. A central complement to s squared remains a basis over C[[t]] by Nakayama. The 28 pairwise products generate it, subject to the five hull relations and the one relative relation.

For the actual equation F in the normal coordinate r, solving F_r(phi)=0 and inverting its unit normal quadratic form gives one Morse coordinate u. Every actual hyperplane becomes g_j+u h_j. The same inverse and the same coefficients then give the even and odd parts of a product:

\[
 (g_i g_j+tb h_i h_j)\; +\;u(g_i h_j+g_j h_i).
\]

This calculation is exact in the completed local ring. It includes the normal derivatives of the original hyperplanes and the higher inverse terms. It is the reason one may not prescribe the two degrees' Taylor coefficients independently. Nonsquareness of the leading quadratic extension makes the even and odd sectors independent over the two free residue parameters. Thus taking every positive t-shift and every row below a cut tests the actual lattice integrality.

For the smooth-residual flags the reviewed derivative-graph classification gives weights (1,k,q), q=2k+1, d=3k+2. The coordinate x is the even part of an actual global hyperplane ratio, minus a series depending only on t. On the actual line E this ratio is an affine coordinate. A regular transverse coordinate z restricts to E's equation. The central factors and the forced total weight ensure its weight is q; allowed graph offsets do not change the independent transverse residue. With T=x/t^k, W=z/t^q, U=u/t^d, a row indexed by (a,b,o) has weight ka+qb+do.

The selected row counts are (2,3,1) in the even sector and (1) in the odd sector for degree one, and (3,4,5,3,1) even with (2,3,1) odd for degree two. Their unscaled coefficient matrices are invertible over C[[t]]. I checked the central assertion geometrically and independently by plane jet ranks. Taking E to be the exceptional curve over the fourth frame point, H_D=3h-e1-e2-e3-e4. The complete dimensions are

\[
 h^0(H_D-jE)=(6,4,1,0),\qquad
 h^0(2H_D-jE)=(16,13,9,4,1,0).
\]

The successive restrictions on E are complete polynomials of degrees 1,2; then a nonzero scalar after removing the three meeting lines. In degree two they have degrees 2,3,4; then a complete quadratic system times the product of those three lines, and finally a scalar times their squared product. The avoidance of the three meeting points is essential: these residual factors are units at p. The normal odd kernels are precisely s times the appropriate lower system, giving the stated odd rows. Any nonzero odd coefficients in chosen lifts of even surface sections only make the central matrix block triangular; they do not remove invertibility.

Let M_m be the equation lattice, M_m^v the actual valuation-integral lattice, and M_m^I the lattice defined by the selected coefficient integrality. Then

\[
 M_m\subset M_m^v\subset M_m^I,
 \quad B_1=\operatorname{length}(M_1^I/M_1)=17k+7,
 \quad B_2=108k+44.
\]

These determinant identities are direct sums of row weights. The largest selected weights, 2q and 4q, bound the poles and justify the finite stopping cuts used by the full-column algorithm. This is an actual stopping argument, not a decision to truncate until the numerical output stabilizes.

## 4. The smallest smooth flag: an injection of the actual obstruction modules

Put D_m=B_m-ell_m. The assertion D2>=D1 is stronger than separate determinant bounds and is the first bearing step.

The selected inverse implies f in M1^I belongs to t^(-2q)M1. Any negative coefficient not already constrained by the selected rows has unscaled weight below 2q. The first omitted transverse row has weight q+3k>=2q, the first omitted odd row has weight d+k=2q, and rows with at least two transverse powers have weight at least 2q. Therefore the entire negative part of f is even, consists only of pure powers T^a with a>=2, and starts no earlier than order 2k-2q=-2k-2.

The actual meromorphic linear section

\[
 P_a=t^{-k}(h_a/h_0-\alpha(t))
     =T+t^{d-k}U h_a',\qquad d-k=2k+2,
\]

has valuation zero. Multiplying f by the second term has no negative order, including after use of the full integral relation for U squared. Multiplication by T shifts every possible negative pure power to exponent at least three, which is outside the quadratic selected rows. Thus P_a f belongs to M2^I. Moreover P_a f belongs to M2^v if and only if f belongs to M1^v, since v(P_a)=0. The multiplication is by an actual element of M1 tensor C((t)), so its product is in the original degree-two space. It gives the claimed injective C[[t]]-linear map

\[
 M_1^I/M_1^v\longrightarrow M_2^I/M_2^v.
\]

Neither mere multiplication of formal residue monomials nor the numerical determinant bounds alone would establish this map. The source checks the missing odd correction, and its exponent exactly matches the worst possible pole. This closes the potential defect.

At k=1 the first three cut dimensions give ell1>=16. This uses completeness of the constant and first tangential jets and the fact that the central hyperplane restriction to E has no pure quadratic term in the chosen actual affine coordinate. The odd part starts at five. Combining 16<=ell1<=24, ell2<=152 and the same n forces (ell1,ell2)=(21,151). Then (D1,D2)=(3,1), contradicting the injection. Equivalently ell1=21 forces ell2<=149. The argument holds for the full original coefficients and offsets, not only for the diagnostic family.

## 5. Every larger smooth flag: a global first-order restriction

The second bearing step uses global degree on E. The two conic pencils inducing D to P1 times P1 have sum H_D-E. Multiplication of their (1,1) sections spans all (2,2) sections. Since q1 restricted to D vanishes twice on E, it is a sum of products of sections of H_D that vanish on E. Such sections lift to actual hyperplanes on V. The kernel of restriction for quadrics is s H0(V,H). Hence

\[
 q_1=sL_*+P_*,
\]

where P_* is a sum of products of actual hyperplanes vanishing on E. All its first derivatives vanish along the actual ambient line. This last ambient conclusion is obtained from the product representation; vanishing twice on E inside D alone would not suffice.

Expansion at the critical normal graph gives

\[
 b=-f_1|_{r=0}
       +t\big((f_{1,r}|_{r=0})^2/4-f_2|_{r=0}\big)+O(t^2).
\]

Consequently the coefficient of t on E is the expression of the global section (L_* squared/4-q2)|E of O_E(2). A moving-coordinate correction differentiates the central value, which already vanishes twice on E; it therefore adds zero on E to this first coefficient. Unit changes preserve the vanishing statement. The large w-weight forces vanishing to order greater than two at p. A degree-two section with this vanishing is identically zero. The actual completed germ therefore lies in (t,z) squared.

For k>=2 let tau have weights (1,1,3) in these same regular coordinates. Its discrepancy is five, and it is distinct from w because its value on x is one instead of k. On every monomial t^i x^a z^b in the critical value, i+b>=2 and

\[
 w=k\tau-(k-1)(i+b)\le k\tau-2(k-1).
\]

If tau of a term were at most eight, its w-weight would be at most 6k+2. The original w(b)=6k+3 excludes every such term. Hence tau(b)>=9, whereas the original volume test permits at most eight. This proof is uniform in k. The independent check verifies the symbolic identity, not merely the author's finite sample k<=30.

A fixed finite jet of the regular formal coordinates can be approximated in rational étale coordinates to ordinary order greater than max(k,9). It preserves the relevant leading residues and the distinct values on x. The monomial tau arises by the ordinary point blowup and the indicated transverse curve blowups in the finite chart. The reviewed original-field lifting then applies, including even contact and its ramification. These steps prevent a purely formal valuation on a wrong extension from being used as a contradiction.

The smooth contact 4p uses the same selected systems and all-triple graph; no new assumption of reduced central support or finite Milnor bound is introduced.

## 6. The separate next-flag product calculation

At k=2, q=5, d=8, the seven smallest possible distinct residue costs are 0,2,5,5,7,7,8 on 1,T,T squared,W,T cubed,TW,U. The extra unit in the cost of a pure T power of exponent at least two comes from the actual affine hyperplane restriction to E. Their sum is 34, and the coupled original equations and selected bound force ell1=35 and ell2=239.

The leading order of U squared is cubic in W with nonzero constant leading coefficient. Ordering a monomial T^a W^b U^o by (2b+3o,a) makes leading indices additive under multiplication, including two odd terms. Such a leading index identifies an independent residue over C; this is the required relation between actual product sections and elementary orders.

There are exactly seven allowable seven-pivot possibilities at total length 35. Five contain U, with one of the five nonconstant later pivots delayed by one. Grouping the 28 products by their distinct sum indices gives 22 independent residues and total costs 223,226,227,227,229. All are less than 239. My checker enumerates this entire finite list independently.

The two even-only possibilities require an additional geometric argument and are not dismissed by the list. The corrected actual normal section S=(s+tL_*/2)/h0 has zero central even restriction. Its pure T powers of exponent at least two have an additional t squared, and its transverse terms have an additional t. These properties survive adding tM1: a central hyperplane on E has no such higher pure term. At the first allowed new costs five and seven the corresponding new pivot monomials cannot occur in S. All earlier residual terms can be successively cancelled by strictly positive t-multiples of previously available lifted sections. The coefficient of U at order eight remains a unit and cannot be changed by those corrections. It supplies the missing odd pivot, excluding both even-only possibilities. This verifies the source's independent k=2 calculation. The unbounded proof in §5 does not depend on it.

## 7. Nodal residual and all its mixed charts

The biform (1+x squared)y squared+x squared y-x squared is irreducible: its y-discriminant is x squared(4+5x squared), which is nonsquare, and its coefficients have no common homogeneous root creating a vertical component. Its ordinary node at the origin uses the full arithmetic genus one of a (2,2) curve, leaving no further singularity. Restriction to the diagonal E gives x cubed(1+x). A projective automorphism of the diagonal can keep both specified points off the three contraction images. Thus this is an actual central divisor on D, distinct from the smooth-residual case.

Its central quartic tangent is three copies of E and one transverse line. The all-triple alternative would propagate a nonzero pure binary cubic back to the original central germ, contradicting central multiplicity four. Surviving flags start with a four and have 1<=l<=k, q=k+l, d=1+2k+l and required order 4k+2l+1. The previously reviewed derivative-graph argument gives either the regular chart or the single possible genuinely quadratic term

\[
 x=t^kT,\quad y=t^qW,
 \qquad\text{or}\qquad
 x=t^kT,\quad y=c t^{q-1}T^2+t^qW,
 \quad 2\le l\le k.
\]

The regular key K=x squared-c inverse t^j y, j=k+1-l, has weight 2k+1. It yields the standard basis t^i y^b K^m x^epsilon with epsilon zero or one. The induced central weight is ka+floor(a/2)+(q-1)b. This is needed to check that a positive t-correction cannot secretly remove the original low quartic tangent. A direction different from E has tangent multiplicity at most one and a central term below the required weight, both in the regular and mixed systems. Therefore the flag direction is E.

Replacing y by the actual central equation z=y-H_E(x), H_E of order at least two, preserves the type of chart because 2k>=q. At equality it shifts the independent final residue and does not destroy it. The key still has value 2k+1. Original ordinary multiplicity four annihilates every coefficient tx^a for a<=2 in the degree-two global section of §5, so b lies in (t,z) squared in these adapted coordinates as well.

For k=l=1 the selected linear bound is 18, and the first three complete cuts give ell1>=6+5+4=15. No integer in [15,18] is divisible by seven. This is an exact small-case exclusion, before the competitor argument.

For k>=2 use tau of weights (1,1,2), discrepancy four. In the regular chart,

\[
 w=k\tau-(k-1)i-(k-l)b\le k\tau-2(k-l).
\]

Thus tau<=6 would give w<=4k+2l, below the required order. In the mixed chart, expanding in the regular key preserves i+b>=2. The tau-initial term of K is x squared since j+2>2. Distinct standard monomials have distinct tau-initial monomials and distinct independent w-initial expressions, so cancellations between different basis terms do not defeat the estimate. Their weights are

\[
 \tau=i+2b+2m+\epsilon,
 \qquad
 w=i+(k+l-1)b+(2k+1)m+k\epsilon.
\]

Under tau<=6 and i+b>=2 the maxima for b=0,1,2,3 are respectively 4k+4, 4k+l+1, 4k+2l-1, 3(k+l-1). For 2<=l<=k all are at most 4k+2l. The independent checker enumerates the 32 possible low standard monomials and, after substituting k=l+h and l=2+j, proves each difference has nonnegative coefficients in nonnegative h,j. This proves the bound for every mixed flag, not just bounded k. Consequently tau(b)>=7 violates the allowed maximum six. This exhausts precisely the nodal configuration stated in §2.

## 8. The projective diagnostic and what it fails

I checked the smoothness and completeness claims of the explicit central construction. In the X0 chart, the equation of D is z-3z squared+(1+4y)h; its equation and three partial derivatives generate the unit ideal. The reverse chart is symmetric. On the remaining locus with X3 nonzero the boundary equation becomes 9z squared+9z+8, which has simple roots. On the last boundary line, the explicit tangent with dX2=1 and dX6=3X5 satisfies the five linearized hull equations and has ds=1. Thus no boundary singularity of D is missed.

After division by E, the four sections A,B,C*,J map to the quadric H*=-12AC*+AJ/4+12B squared+BJ. The residual is cut by BC*+C* squared+AJ+J squared. The determinant of the Hessian pencil, multiplied by sixteen, is

\[
 16u^4-760u^3+u^2-110544u+2304.
\]

Its derivative has no common factor, and the member at infinity is nonsingular. The usual kernel-vector/adjugate calculation shows that a singular common point would create a multiple determinant root, so the complete intersection is smooth. Its (2,2) divisor sequence gives connectedness; smooth connected implies integral here. Its intersection with E is 3[0]+[-1], avoiding the contraction images. The independent polynomial check verifies the discriminant and the boundary smoothness calculations; the author replay also verifies the actual divided-section identity.

The four actual coefficients of the displayed cubic are linearly independent: restrict to D and then twice-divided E to obtain the independent functions proportional to y cubed(1+y), y fourth and y squared. Hence it really has primitive base degree three. Both full section matrices use these same coefficients, all 22 actual products, all positive shifts and the higher normal relation. I verified the algorithm's reduction and stopping cut, and replayed the exact orders. It returns (24,152) at k=1 and (41,260) at k=2, including the complete ordered elementary divisors recorded in the source.

However, s,A,B,C*,J all vanish on the actual line E inside V. Every coefficient of this cubic therefore belongs to its squared ideal. Every generic fibre is singular along E. The example proves consistency of the central-curve equations and of the complete coupled calculation; it does not realize the assumed smooth generic K3 family or the original threefold. The source explicitly records this failure and extracts no finite discriminant contact from it. Its two order-zero valuations also violate the unique original-volume condition. This limitation is substantive and must remain in any publication.

## 9. Remaining obligations and acceptance boundary

Section 8 of the source proposes C=2B for a cuspidal anticanonical B as the next distinct test. At the historical twelve-point/one-curve flag it states the necessary linear length 126, required quadratic length 811 and a quadratic selected capacity 817. These are a proposed next calculation, not an assertion of a coupled cubic realizing the numbers. The doubled-line argument supplies no ideal (t,y) squared there because the central cusp square already has a pure x sixth term. This review preserves that historical status and does not import later independent-line work.

General nonreduced first curves, other supports, centres at the three meeting lines, singular doubled hyperplanes, other hulls and polarizations, and the original existence/classification of the opposite null ray remain unpaid. The source neither assumes nor proves arbitrary-dimensional abundance, an effective-cone/rational-hull bridge, an ordinary domain for an enlarged group, or unmarked model/contraction finiteness beyond its exact inherited results.

The exact new source is acceptable as a conditional local exclusion with these retained hypotheses. The multiplication map, the global first-order section on the line, and the competing-prime calculation are genuine bearing proofs. The separate computations support their finite interfaces. A future canonical publication must retain the entire original model, the specified smooth/nodal central configurations, the avoidance conditions, the common original section lift, the distinction between the diagnostic and a smooth generic family, and the unpaid general cases. The parent `MKC-ULTIMATE` stays **OPEN**.

# Different-author mathematical review: point flags seven through nine and the depth bound

**Verdict: approve the original-model mathematical assertion at its exact reduced-branch scope.** Reviewer /root, Boss1 Main, RUN ultimate-boss1-20261129; mathematical author /root/mkc_independent_point_discrepancy_seven_r24. This is one serious different-author reconstruction, not another research dispatch. Main also prepared the candidate envelope. This review is not represented as an independent editorial audit of Main's own packaging; any later canonical publication needs its separate different-author comparison.

I read all 46,469 bytes of independent/round024.md and all 9,317 bytes of round024_flags.py. The note in the freeze is the entire source, not an abstract. I reran the author's program and wrote and ran a separate checker without importing its code. I reconstructed the new regular-key, maximal-contact, surface geometry, global coefficient, and simultaneous-Jacobian arguments below. The complete earlier independent23 proof and its full different-author report have already been read by Main; the bound source review is1453b01e76acfb4a90ce03c23e67ac8b99ac90509807d0cf3b6c10f1dbb9d53e. Earlier own-line inputs are retained and byte-verified in the new freeze. I use their explicitly reviewed original-model and residual-contact statements as dependencies, rather than claiming a new complete audit of every cited paper or every earlier branch.

## 1. The original model and the inherited numerical obligations

The variety is an actual smooth simply connected complex projective threefold X with K_X numerically trivial and Cartier Picard number two. Its actual nef Cartier L has L^3=c2(X)L=0 and L^2 nonzero. It carries the actual connected K3 fibration to P1. The primitive fibre degree is ten; the chosen split hull V5 is smooth; the primitive equation has base degree three and its volume trace has one simple zero. Locally it is Q=s^2+tq1+t^2q2+t^3q3, with D=(s=0) smooth, q1 restricted to D nonzero, and C its **reduced** divisor. All exclusions and the depth bound retain these conditions.

The single reduced integral fibre of the original model, its nowhere-zero volume, and the same integral hyperplane lift give ell1=7(n-1) and ell2=44n-25. For the critical-value equation u^2=tb the actual base restriction w has w(t)=1, A_P(w)=d, w(b)=2d-1 and v(u)=d. Its residual quadratic is nonsquare, so the even and odd sectors cannot cancel. Every different competing prime with t-order one has w'(b)<=2A_P(w')-2. These are statements on the original algebraic field; the earlier reconstruction uses finite field extensions, finite normal-coordinate approximations, independent residual differentials and distinction of split branches. They are not inferred from choosing a formal cover alone.

The whole critical-value germ at a singular point obeys

    47 + sum_p(mu(C,p)+mu(b_p)) = 204 + mu_X(x),
    sum_y mu_X(y) = 48.

Consequently mu(b_p)<=205-mu(C,p). This is a three-variable Jacobian length, not an order guessed from the degree-three base coefficients. The source recalls its global critical-cycle, discriminant and polar-flatness construction, consistently with the reviewed prior theorem. In particular the Jacobian ideal used below has finite colength. I have not replaced this restrictive global input by a hypothesis on an arbitrary local cubic arc.

## 2. Completeness of the numerical flags

With t-order one a centre cannot lie on two positive components of the pullback of t=0. In a permissible finite chart t is a parameter, and the centre ideal has value one. Each point blowup lowers the remaining positive log discrepancy by two and each generic curve blowup by one. Thus the process terminates. The image of each successive centre is dense in the preceding one, so all k closed points precede the l generic curves. The initial closed residue field is C.

The first nonzero homogeneous form bounds the next strict multiplicity, and a degree-e residual curve or point requires a factor of degree e. The multiplicities are nonincreasing. The final ancestor inequality, subtracted from the required sum, forces the final multiplicity to be at least three. The first proper ancestor bounds the first by four. Thus every strict multiplicity is three or four. Solving the sum gives j4=k+1-l fourfold entries and the remaining entries threefold, with1<=l<=k+1 and0<=j4<=k. In particular every fourfold entry is among the closed-point centres. A degree at least two at any later centre would force6<=4, so all the curve directions and further finite transverse points have degree one. This both justifies the rational tangent coordinates and excludes unlisted finite residual extensions in these cases.

Pure chains of at least two points have total order at most4k, short of4k+1. The prior ordinary-point and all-curve exclusions cover the other patterns being omitted. Direct enumeration using all nonincreasing lists with entries three and four and every proper ancestor constraint gave exactly (k,l)=(2,2) at d7, (2,3),(3,1) at d8, and (3,2) at d9. At d10 the two next lists are (3,3) and (4,1). The finite enumeration corroborates, rather than replaces, the preceding proof.

## 3. The regular quadratic key and its order inequality

For the two-curve cases the line and point offsets can be removed by original regular expressions. The remaining second tangent has degree at most two: after the first transverse blowup, multiplicity three forces the degree-four coefficient to be divisible by the square of the line coordinate. The coefficient of that square has degree at most two in the line parameter; its triple root has the same bound. Removing its affine part is regular. A nonzero quadratic coefficient gives

    x=t^k V,   y=c t^(k+1) V^2+t^(k+2) W,
    K=x^2-c^(-1)t^(k-1)y=-c^(-1)t^(2k+1)W.

The completed original regular ring is free with basis1,x over C[[t,y,K]], by the monic quadratic relation. A standard monomial t^i y^j K^m x^e has value i+(k+1)j+(2k+1)m+ke and leading residue proportional to V^(2j+e)W^m. At a fixed weight the two residual exponents recover j,e,m and then i. Thus no leading cancellation is possible, also for infinite series since each finite weight has only finitely many monomials.

The ordinary order of this monomial is at least i+j+2m+e, and its weight is at most(k+1) times that lower bound. The direction of this inequality matters: if every occurring weight exceeds(k+1)s, every occurring monomial has ordinary order greater than s, so the entire element has ordinary order greater than s. Taking the contrapositive gives w(g)<=(k+1)ord(g). There is no division by t. For k2 it gives w(b)<=12<13; for k3 it gives w(b)<=16<17. This excludes every genuinely quadratic two-curve tangent in the d7 and d9 rows with all their allowed offsets.

## 4. The all-triple case really has regular maximal contact

When j4=0, the tangent at the last point is the cube of a line distinct from t=0. The equal multiplicity-three conditions at preceding closed points force its nonzero binary cubic part to propagate backwards. One fixed surface direction h therefore has b_hhh(p) nonzero. The implicit function theorem applied to b_hh supplies a regular formal graph h=H_*(t,a). This is an original regular coordinate change, and a finite Taylor approximation suffices at any tested order.

In the last chart a=t^k V after the actual point offsets, while h=P(t,V)+t^(k+l)W. Derivatives in W hold t,a fixed. Dividing b by t^(3(k+l)) is regular at the final generic centre; two W derivatives show w(b_hh)>=k+l. The unit derivative in the implicit equation then gives h-H_*=t^(k+l)(W+R(V)+O(t)). Its residue and V are independent. Hence the valuation is exactly monomial in regular coordinates of weights(1,k,2k+1), because l=k+1. This covers arbitrary later rational tangent functions, without extending an unjustified polynomial degree bound to every later tangent. At d8,(k,l)=(2,3), the surface weights are(2,5). The argument retains possible curvature of H_*(0,a), which must be allowed in the surface estimates.

## 5. Surface strata and the actually realizable central divisor

On the degree-five del Pezzo, the five conic pencils have sum2H_D and pairwise intersection one. The ten lines have the two-subset incidence rule, so at most two meet through a point and they do so transversely. An index outside the labels of those lines gives four disjoint exceptional curves that avoid the point. Contracting them yields a plane model locally isomorphic there. The reduced image of C is a sextic with multiplicity2 or3 at each frame point, according to whether the contracted curve is itself a component. The proof never assumes those multiplicities are exactly two in every model.

If mult_p C>=5, a line through p would have to occur twice because C.E=2 and(C-E).E=3. Off the lines all five conic fibres are forced components and exhaust2H_D. They meet transversely at p with distinct tangent directions. In the d7 affine case the surface weights(2,4) require weight at least7 for weights(1,2). That valuation is the sum of the multiplicities at p and the first point in the chosen tangent direction. The five conics give at most6, so the remaining ordinary central multiplicity is four and its first infinitely-near multiplicity at least three.

A line E through a point of multiplicity four occurs once and its direction is a simple factor: the residual has multiplicity three and intersects E exactly three times there. A triple tangent factor therefore precludes two lines, and on one line it differs from the line's direction. Equal initial fourfold multiplicities in the d8(3,1) and d9 affine cases leave a nonzero binary central quartic. Weights(3,4) and(3,5) with required values15 and17 force a triple factor respectively. Thus the same zero-line or transverse-one-line strata apply.

For d7, in every allowed plane model the tangent line meets the sextic with order at least4+3>6 and is forced as a component. The residual quintic meets it with orders at least3+2=5; any frame point on that line would exceed this total. Its pullback is consequently a smooth rational degree-three curve, hence a twisted cubic in the anticanonical embedding. Off the ten lines all five classes would be components, impossible by degree15>10. On one line the three allowed twisted cubics together with that line exhaust the class. They are pairwise tangent of intersection two at p and transverse to the line. There are no further intersections, so delta=9, four branches and mu(C,p)=15.

The explicit sextic Y(Y-X)(X^2+XY-X-Y^2+Y)(2X^2+5XY-4X-4Y^2+4Y) in the stated four-frame blowup really supplies this curve. The two conics are irreducible and smooth, since a putative line component through p would be the tangent and leave three noncollinear frames on the other component. Their curvatures0,-1,-3/4 are distinct. Both the symbolic equations and all frame conditions reproduce in the source checker. This is existence of the central divisor only, and is not presented as existence of the original threefold.

For the d8 all-triple flag, weights(2,5) and order15 give central multiplicity three and the same tangent at the next point with multiplicity three. A del Pezzo line through p would have that tangent, and its residual would have intersection at least2+2=4 against a class of intersection3. Hence this flag is off all ten lines. This removes the stratum where the transverse-one-line capacity formula would be inapplicable.

## 6. Complete global corrections and uniform length bounds

The DVR module has global ranks7 and22. The latter is the actual quadratic complement to s^2 in the23-dimensional hull system, extended using the moving equation. Expand the entire normal inverse and reduce powers of u with u^2=tb before computing ranks. At each level the columns are t^r times global basis vectors with **constant** coefficients. The even/odd row sectors are independent by the original nonsquare condition. At a fixed order the exceptional monomials in the two residual coordinates are independent over C. Therefore the prescribed full row maps are exactly the valuation test, not a rank over the residue function field. Projection of the kernel to the r0 columns gives dim S_i=N-R_i+R_(i-1), since the positive-r columns are the shifted preceding matrix. Smith reduction then gives the length as their sum.

For the upper estimate, reduction modulo s has quotient V_m=H0(D,mH_D) and kernel sV_(m-1). In the kernel the odd coefficient at t0 is the actual section in V_(m-1). Thus even arbitrary higher global corrections cannot exceed ell2<=T2+6d+T1. The local normal unit does not change the relevant weighted orders.

For a linear lower estimate at i<=d, central monomials of weight<i impose at most that many conditions on the7-dimensional reduction. At every positive t coefficient only the lower truncated jets1,x,y,x^2 are needed. Off the lines the complete second jets are available. On one transverse line E the leading quadratic space of sections vanishing twice is e times all linear forms: every such section contains E by intersection, and this space has dimension two. Since e does not vanish on the triple tangent, it has a nonzero x^2 coefficient. Thus precisely the required four-jet projection is onto. This permits successive global corrections while preserving all earlier coefficients; no arbitrary normal derivative is set to zero by fiat. The odd sector begins only at d.

Counting central monomials gives lower linear lengths29,31,36,40 for(2,4;7),(2,5;8),(3,4;8),(3,5;9). The original divisibility by7 converts these to n>=6,6,7,7 and required quadratic lengths239,239,283,283. The last possible central jet can be larger than the positive-t correction jet. For instance at i7 in weights(2,4), x^3 and xy are central conditions but are not needed for a positive-t correction. This distinction is valid in every row.

I independently derived the capacities from the ordinary-dimension tables. Off lines these are(6,5,3,0) and(16,15,13,10,6,1,0); on one line they are(6,5,3,1,0) and(16,15,13,10,7,3,1,0). The off-line proof uses the five conics to make H-2E nef and H-E ample on the point blowup, Riemann-Roch/Kodaira below the endpoint and the forced sum of five conics at multiplicity five. On one line the plane residual quintic/quartic computation gives the multiplicity-four dimension7; separating radial and transverse conditions in F5+F6 gives dimension3 at multiplicity five; the unique binary sextic gives dimension1 at six. These apply uniformly, including special points of that stratum.

For ordinary degree j, a g_j-dimensional binary initial space has distinct echelon orders in the high-weight tangent. On a transverse line, a divisor of degree m and multiplicity j contains E at least ceil((j-m)/2) times when positive, since its residual intersects E by m+r. This limits the tangent-factor order. The exceptional ordinary cubic and sextic have maximal tangent order1 and2. Higher ordinary terms cannot raise the minimum weight above its initial form. Filtering the entire vector space first by ordinary order therefore proves the bounds for arbitrary curved coordinates as well.

Writing surface weights as(P0,Q0), the resulting convenient formulas are T1<=4P0+4Q0 and T2<=24P0+21Q0 off the lines, and T1<=6P0+3Q0, T2<=29P0+20Q0 on one transverse line. These formulas follow directly from the dimensions and forced factors; the separate checker derives them without importing the author's lists. They give quadratic caps198/204,229,232/245,263/274, strictly below the respective required239,239,283,283. The formal one-line arithmetic at(2,5) is not used, because that geometric stratum was already excluded. This proves every row for d7 through9, with arbitrary admissible offsets and all global ambient coefficients.

## 7. One Jacobian ideal, two valuations, no double count

This is the new bearing depth argument. In one regular coordinate ring at the original point set j=(b_t,b_x,b_y). For any divisorial tau on that smooth base,

    tau(b_zi) >= tau(b)+sum_(j!=i) tau(zj)-A_P(tau).

At the generic point of a smooth model of the divisor, factor the powers of a uniformizer from the three differentials in db wedge dzj wedge dzk. At most one logarithmic differential of that uniformizer survives. The wedge order is at least tau(b)+tau(zj)+tau(zk)-1. Dividing by the original volume of order A_P(tau)-1 gives the inequality. A zero derivative is harmless. Formal coordinate approximations preserve any finite valuation calculation. An invertible regular coordinate change transforms the gradient ideal by an invertible matrix, so it is the same ideal, not a replacement critical function.

At the last of k closed points, after polynomial point offsets and the actual line shear, w0 is monomial of weights(1,k,k). The same coordinates on the final actual valuation have w(x)=k,w(y)>=k+1; the residue of x/t^k is transcendental because the succeeding centres dominate the first line. The order at w0 is3k+j4, and at w it is2d-1. Applying the differential inequality to each derivative yields

    j subset {w0>=D0} intersection {w>=D1},
    D0=2k+j4, D1=3k+l+1.

It is essential that these are simultaneous constraints on this very b_p. A single independent set in the quotient consists of t^i x^j with i+kj<D1, together with t^i x^j y^m, m>=1, i+k(j+m)<D0. In a relation in the ideal, every lowest w0 piece below D0 has distinct residual monomials and must vanish coefficientwise. Repeating removes every term involving y. The remaining t,x monomials of weights below D1 have distinct powers of the transcendental residue of x/t^k and vanish as well. Thus the set is independent even though the two lower sets overlap on t,x monomials; no overlap has been counted twice.

Its cardinality is sum_j(D1-kj)_+ + sum_(j>=1)j(D0-kj)_+. The first four entries of the first sum give6k+4l+4. Since0<=j4<=k, the second sum is k+3j4. Substitution j4=k+1-l gives at least10k+l+7. This is valid for every later rational tangent, without assuming monomiality of the final valuation.

For j4>0 the reduced central curve has multiplicity at least four. The local intersection of its two partial derivatives gives mu(C,p)>=(m-1)^2>=9, and the global budget gives mu(b_p)<=196. Hence10k+l<=189. If k18, l<=9 and d<=46; if k<=17, l<=k and d<=52. In particular k<=18.

For j4=0 the central multiplicity is at least three, so mu(b_p)<=201. The already proved regular maximal-contact chart has weights(1,k,2k+1). The same gradient ideal has valuation at least4k+2. For k>=2 the monomials of smaller weight split into10k+10 without y and3k+3 with one y, with no higher y term. Their independent residues give13k+13<=201, hence k<=14 and d=3k+2<=44. The k1 case is the earlier d5 flag. Together these prove k<=18 and d<=52. The separate direct-set checker obtains the largest arithmetically permitted(d,k,l)=(52,17,17). The argument does not assert that this endpoint is geometrically realizable or that the continuously varying centres form a finite set of models.

## 8. Reproduction and the exact unpaid scope

The new Main checker is main/k3_point_flags_r24_recompute.py. It imports none of the author's code. It enumerates full nonincreasing multiplicity lists subject to every ancestor inequality, derives the capacities from ordinary dimensions and intersection-forced factors, counts central correction conditions, and enumerates one union of monomial exponent triples for the simultaneous Jacobian test. The direct output agrees with every stated uniform bound and the maximum52. The author's complete mixed-coefficient map, common-tangent sextic, frame-constrained global spaces and finite bounds also rerun successfully. These finite checks do not replace the field, geometry or differential proofs above.

The first unclosed case is d10. The(3,3) flag has chart x=t^3V,y=c t^5V^2+t^6W after original regular offsets. If c is nonzero its key x^2-c^(-1)ty has value seven; the ordinary order inequality alone allows w(b)=19. The(4,1) flag has regular weights(1,4,5). Both still require the same original two Euler lengths, nonsquare residue, all competing primes and complete Milnor identity. The task's reductions of these next cases are compatible with the source, but they are not exclusions proved by this review. Fresh independent25 receives only its own prior source, not this review or other-line mathematics.

No claim covers nonreduced C, singular doubled D, other supports, other hulls or polarizations, changed base degree or the remaining deeper flags. No existence or complete exclusion of the original degree-ten threefold follows. The complete arbitrary-dimensional absolute and relative ordinary A+B+C, actual-group domains and unmarked birational finiteness remain OPEN.

## Ordered frozen byte checks

| # | Repository path | Bytes | SHA-256 |
| ---: | --- | ---: | --- |
| 1 | research/runs/ultimate-boss1-20261129/studio/artifact-notes/280e29252fd576da32b4359d752afdd10f470302cb261a542a0a41187cb8607b.md | 46469 | 280e29252fd576da32b4359d752afdd10f470302cb261a542a0a41187cb8607b |
| 2 | research/workspaces/ultimate-boss1-20261129/independent/round019.md | 38414 | 60c38fbfcb56c21a5b252bd0fcb67a008f9295322207d868c9487fc5c561388c |
| 3 | research/workspaces/ultimate-boss1-20261129/independent/round020.md | 31261 | 62f7f232a931b4a9e3b12de34d2ed180950a7f54d788569dda9141c5d9b79484 |
| 4 | research/workspaces/ultimate-boss1-20261129/independent/round021.md | 34937 | ed75cad5bdb9e194d0780753d5e1eb0aab33ccc60c1a373ed45897b70552d958 |
| 5 | research/workspaces/ultimate-boss1-20261129/independent/round022.md | 40552 | bf0c12a34e9c9ff6476c7d3daf69a81dd17c34622f6bd214b64d2a9e11209a32 |
| 6 | research/workspaces/ultimate-boss1-20261129/independent/round021_interpolation.py | 3017 | d58212b0513ebd2175ed06230b862daa8821ac9fcbc2f52127a31a878e430031 |
| 7 | research/workspaces/ultimate-boss1-20261129/independent/round022_lifts.py | 4867 | 4a3c4473e7b19920b16b796b60cca31d68e4264250c86c86c6c6732b94bb7551 |
| 8 | research/workspaces/ultimate-boss1-20261129/independent/round023_jets.py | 7205 | 566898286e0ec4b282afdb0abea2ea5b9a8d2f91215a15065aa744f49f3fe4fc |
| 9 | research/workspaces/ultimate-boss1-20261129/independent/round023.md | 56951 | b9835c597fde8ab075b7598db1785872d30899cef6f6ae2c9b2ebf22c50f1367 |
| 10 | research/workspaces/ultimate-boss1-20261129/independent/round024_flags.py | 9317 | ab4d2f7a534fa50c6beedc8398c8ea0ffc077c9205cc002a465616021aed4f33 |
| 11 | research/runs/ultimate-boss1-20261129/studio/artifacts/MKC-K3-POINT-FLAGS-SEVEN-TO-NINE-AND-DEPTH-BOUND-V1/85ee79b2abf0b26264129745c012fbf00c5831f6bf9444f54a453fbe795d16a4.json | 3560 | 7a5ee7a0a2a092c23b15a0f6bfe711e85b8d51a6526669a521603de07ac54cd6 |
| 12 | research/workspaces/ultimate-boss1-20261129/spec.json | 1329 | 09d9f9e38a8d0290a93a49f8e28b346f67ad148c82cb272fd84cc3e78a4f9554 |
| 13 | research/runs/ultimate-boss1-20261129/packet-full.json | 11484 | 7c5757d1889e3987fa42da25d2bcdf5d82b56b631f90c0b9b884e18e4cc73680 |
| 14 | archives/morrison-kawamata-cone/state/mission_original.md | 3273 | f1aa7ca43bcff65f02bd5f0e99c78278f6b5720cbec4d56e9c182e51444da16c |
| 15 | archives/morrison-kawamata-cone/state/definitions.md | 3900 | 3728e0bb32149dcf7022275a00ff2606f238c2dd5c84a79def5e596ae3a7b299 |
| 16 | archives/morrison-kawamata-cone/state/formulation_precision.md | 1771 | e2c46e5b098ade7c41f9c25a73c75556ec57fd634d7da86f4e39354071a53953 |
| 17 | research/runs/ultimate-boss1-20261129/packet-obstacle.json | 10875 | 4154d955f2d9199181ab9b47af71d64bfbf1d8da17101a56a5587d0a28c6eb16 |

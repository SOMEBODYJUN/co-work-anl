# Full bearing of the changed central hyperplane and original stationary lattices

**Verdict: approve the exact frozen I35 candidate.** Reviewer Main, `/root`, is not a mathematical author of the isolated source. Its sole author is `/root/mkc_independent_changed_central_hyperplane_r35`. This review adds zero research rounds. No mathematical feedback from this review is supplied to the independent line.

The object is `MKC-K3-CHANGED-CENTRAL-HYPERPLANE-STATIONARY-LATTICES-V1-REV1`, semantic **cc772b2281ad1770afda8910348cb2885186c42bbef04e7b6bdb923650af7e71**, raw freeze SHA256 **a4327fbdb411b5eef5137721c632faddb479ab038835029eb4e95939b5df21bd**. All **63 ordered content refs, 937,568 bytes**, were checked against the exact freeze. The complete [source](../independent/round035.md), 35,204 bytes with SHA256 05a0964da2385b079e5efa46a1c32fd82d39729b6f676e14c700705859ce1cde, and its entire checker were read, including the restored coefficients, original lattice bases and the expressly unpaid next family. No I36 or subsequent result is imported.

Main's independent [original-column checker](k3_changed_central_root_checks_r35.py) is 8,952 bytes, SHA256 97eb66fd1c029af3e0b941de583fa992b6a4e1e564d6d770fc2af1358af39721. It imports only Main's earlier hull and jet-kernel reconstruction. Its [complete output](../records/k3_changed_central_r35_root_complete_output.json) is 3,954 bytes, SHA256 00ece3e4ae64dd56bc3274da56fcd2ca7eb9441cce0aa8b754aeee1f283f344a, with exit zero and empty stderr. The [unchanged author replay](../records/independent_round035_checker_output.txt) is 961 bytes, SHA256 b7cbb57f5b04063130a845bcb3057a8fb541cc4db9eea71b07abee04c5d7d2a1, also with exit zero and empty stderr. These computations check identities and finite original section maps; the quantified valuation and saturation conclusions are justified below.

## 1. Original model, modules and quantifiers

Retain the original conditional interface: a smooth simply connected projective complex threefold of Cartier rank two, numerically trivial canonical class, and actual nef Cartier L with L³=c₂(X)L=0 and L² nonzero numerically. Its connected square-ten K3 pencil has the stipulated presentation on the fixed split smooth quintic del Pezzo threefold V in P⁶. The base coordinate t is the original primitive cubic parameter, its geometric generic K3 is smooth and integral, and the original trace has its specified simple zero. The required divisor is one original-field vertical prime with v(t)=1 and volume order zero, and every distinct original-field vertical prime above the same value must have positive order.

The inherited original Euler and integral-lift comparison requires, for a single integer n,

\[
                 (\ell_1,\ell_2)=(7(n-1),44n-25).
\]

The two modules are the original seven linear and twenty-two quadratic sections over R=C[[t]]. They are not replaced by their saturation before measuring length. This review establishes a presentation exclusion inside these hypotheses, not the general existence or completeness of such a presentation for an arbitrary Calabi–Yau threefold.

In coordinates (b,a,x,y,f,h,s), retain the five relations

\[
bf=4ay-3x^2,\quad bh=3af-2xy,\quad bs=9xf-8y^2,\quad
as=3xh-2yf,\quad xs=4yh-3f^2.
\]

Main reconstructs the 23-dimensional degree-two space from all 28 products and then the three actual jet kernels, of dimensions 6,13,19. It verifies the source's named bases against those entire spans. In the lexicographic product basis omit 22,23,24,34,26 and put k=33+06/8=9xf/8. The equation is

\[
 Q=(s+h)^2+t(h+tb)^2+tG_1+t^2G_2+t^3G_3.
\]

First set c311=c312=c313=c214=c215=0, leaving all33 other coefficients arbitrary. They are constants over C. Later restore all five. Since the coefficient of s² in Q modulo t is one, the twenty-two products obtained by additionally omitting 66 form the original free quadratic module. Both the symbolic and finite calculations retain exactly these original columns.

The central divisor D=(s+h=0) is integral and normal. On s=1 it is the affine plane with coordinates u=f,v=y and inverse

\[
h=z-1,\quad x=4(z-1)v-3u^2,\quad a=3(z-1)x-2uv,
\quad b=9ux-8v^2,\qquad z=s+h.
\]

The complement in D is exactly L_s=[b:a:0:0:0:0:0]: if h=s=0, the hull equations force f=y=x=0. This complement cannot be a second surface component. At its generic point a is nonzero and the linear normal is 3af, so D is generically smooth there. At P_infinity=[0:1:0:…:0], z has h-derivative one. The only remaining possible singular point is p=[1:0:…:0]. A reduced Cartier hypersurface in smooth V is S₂, and regularity in codimension one proves normality. This is the normal projective surface needed in the global pole argument; no smoothness assumption at p is made.

## 2. Actual critical value at infinity

Every reduced prime centred at P_infinity has b,x of order at least one. The leading equation first forces h of order at least two. Thus b=tB,x=tX,h=t²H is a chart for every such prime, without inverting a residue of B or X. The inverse

\[
 f=\frac{t^3(2BH+3X^3)}{6-t^2BX},\quad
 y=(bf+3x^2)/4,\quad s=3xh-2yf
\]

has unit denominator. The coordinate Jacobian is t⁴ times a unit; dividing Q by t⁴ and retaining the trace gives the original residue volume t dt dB dX/S_H, up to a unit.

Main independently substituted every original column and verified the complete relevant layers. In the source notation l=(3c216+c225)X+c315, L=2B+l, A=1+c155+6X, and P,M₀,M₁,R exactly as in its section2, they are

\[
 S=H^2+t(B^2+LH+AH^2)+t^2(P+M_1H+O(H^2))
                  +t^3(R+O(H))+O(t^4).
\]

The unit H-Hessian gives a unique critical graph. Its first terms and the critical value are

\[
\phi=-tL/2+t^2(AL-M_1)/2+O(t^3),
\qquad D_c=-S(\phi)/t
 =-B^2+t(L^2/4-P)+t^2(-R+M_1L/2-AL^2/4)+O(t^3).
\]

Taylor division, followed by the square root of a unit, gives the invertible normal N=(H−phi)sqrt(U) and the same finite factor N²=tD_c. This is a critical-value computation on the actual hypersurface. Evaluating the old equation at the unshifted normal zero would lose the M₁L and L² corrections.

On B=0 the first axis coefficient vanishes identically precisely at c315=3c216+c225=c2k=c314=0. The next one is −X⁴(c144X²/4−3c216X/4+9c333/16); its zero locus imposes c144=c216=c333=0. The subsequent coefficient is M₀²/4−c244X⁶/4+3c316X⁵/4. Comparing its lowest through highest powers gives the stated c235=c316=c325=0 and c244=c145²/4. No genericity assumption is used in these successive identical-vanishing tests.

There is also an exact finite formula for every deeper specialization. At B=0 the seven coordinates are affine-linear in H, with the precise v₀,v₁ of the source. Consequently S=A₀H²+p₀H+C₀. Main verified t-degrees 5,7,9, respectively, and A₀(0)=1. Thus

\[
 D_c(t,0,X)=\frac{p_0^2-4A_0C_0}{4tA_0}
\]

has numerator degree at most14. Its first nonzero coefficient among those fifteen polynomial tests determines the first axis term; if there is none, the axis value is identically zero. The G_j=0 control gives exactly −9t⁶X¹⁰/[16((1+3tX)²+t)]. That geometrically reducible control is used for arithmetic only, and is not counted as an admissible K3 presentation.

## 3. Original-field lifts and the uniform volume bound

For an offset B=r₀+…+r_(m−1)t^(m−1)+t^mY over C(X), the base Jacobian order is m. Finite algebraic residue coordinates mean the associated irreducible original base prime; their conjugates are not automatically separate primes. A separable residue extension does not replace t by a square root. Let d be the order of tD_c and c its nonzero leading residue. For d=2j there are two lifts if c is square, and one residue-quadratic lift if not, each with v(t)=1 and volume order1+m−j. For d=2j+1 there is one ramified lift, v(t)=2, with volume order2(m+1−j). These are precisely the factors of the integral closure of the corresponding henselian DVR in the finite quadratic factor at H=0.

For m≥1, the Y²t^(2m) coefficient of D_c is −1. Terms divisible by t contribute to that quadratic coefficient only in higher order after substitution. This gives d≤2m+1 and a finite cut for every such offset. Hensel iteration through this cut is enough to determine its exact residue square class. The source's eight checks are evaluations of this rule on actual original equations, including the simple offsets above d₂ and the two deep reducible controls. They are not the proof for all closed offsets.

For an arbitrary original divisorial valuation, normalize its restriction to C(t,B,X) and put e₀=v₀(t), k₀=ord(dt dB dX), d=v₀(tD_c). If its relative ramification index is e=1 or2, the exact order is

\[
                    e(e_0+k_0)+e-1-ed/2.
\]

The three contributions are the original trace, the pulled base differential with its characteristic-zero tame different e−1, and the normal denominator. Even-square sheets are distinguished by residues of finite rational truncations of the original normal change; odd order is detected by its same finite truncation. Formal normal notation therefore does not merge distinct original primes. Other roots escaping this finite chart cannot identify two of its distinct primes.

The important uniform argument needs no enumeration of infinitely near offsets. Since D_c=−B²+O(t), its B-critical graph has unit Hessian −2. A second Taylor division gives

\[
                         N^2+tV_1^2=g(t,X).
\]

The volume is a unit times both t dt dV₁ dX/N and dt dN dX/V₁. At a prime put e=v(t),r=v(N),q=v(V₁). The wedge of logarithmic differentials has at most one pole: all singular terms are proportional to the same dπ/π, and a second such factor vanishes. The two expressions therefore give the lower bounds2e−1+q−r and e−1+r−q. Taking their maximum gives

\[
                    \operatorname{ord}\omega\ge\lceil3e/2-1\rceil.
\]

This is positive for every reduced prime, and at least two when e≥2. It remains valid after imposing algebraic residue conditions on X and on the transverse coordinate. The normal changes are algebraic henselian with unit relative Jacobians; alternatively truncate beyond the finite order of the differential at the chosen prime. Neither normal is identically zero in the original field: the base coordinates remain algebraically independent and the finite quadratic factor is integral under the geometric-generic assumption. All required reduced centres at infinity were already in this chart. The argument does not assert that every unrelated ramified prime of the projective pencil must lie in it.

## 4. Finite line centres and the exterior equation

At p, original a,x,y have positive order while h,s have order at least two. The original jet orders4,3,2 make every t^jG_j of order at least five. The fixed t³b² is the unique term at order three, excluding a reduced prime. At a finite nonzero point of L_s use a,x,f and y=(f+3x²)/(4a). The linear normal3af forces f of order at least two; the other coordinates then give the same uncancelled residue1 at order three on the33-space. Together with infinity this treats all of L_s.

On s=1 write Q=z²+tP₁+t²P₂+t³P₃. Main verified

\[
P_1|_D=D_1(u)=c144u^2+(c146-c145)u+1+c155-c156+c166.
\]

If D₁ is nonzero, the only possible reduced centres are its roots. A nonzero constant has none. At a simple root alpha put u=alpha+tU,z=tZ. The divided equation has unit U-derivative D₁'(alpha), while the original volume has the positive factor t. At a double root D₁=d(u−alpha)², the next strict coefficient after the first normal has U²-coefficient d≠0; all the other contributions there are at most linear in U. Taking the second stationary normal after dividing its derivative by t gives exactly the two-normal bound of section3. This includes special v-offsets and repeated zeros in the other coefficient.

It remains to impose D₁=0 identically. Then P₁=WΛ globally, with Λ=c145f+(1+c155)h+c166s. Put lambda=Λ|D. Every exterior valuation has v(z)≥v(t), since otherwise z² has unique smallest order. Therefore z=tZ loses no relevant valuation. After division by t² the volume has unit prefactor, and the central equation is

\[
                Z^2+\lambda Z+16v^2+E_1(u)v+F_1(u)=0.
\]

The fixed coefficient16 is essential. Main verified every second-kernel contribution and the exact E₁,F₁ displayed in the source. On the33-space E₁ is affine and F₁ cubic. Its discriminant is never identically zero and is square in C(u,v) exactly when

\[
                   \lambda^2-4F_1=-E_1^2/16.
\]

A rational square root of a polynomial in v cannot have a finite denominator pole; the leading coefficient forces its root to be plus or minus(8iv−E₁/(4i)). Thus the identity is necessary and sufficient. On the33-space its cubic coefficient forces c2k=16; the remaining coefficient equations are retained, not replaced by that necessary equation alone.

If it is not square there is one reduced prime over the generic point of D, with residue field C(D)(sqrt(Delta)); if it is square there are two reduced primes, each with residue field C(D). Both cases have volume order zero by the nonzero normal derivative. These are actual codimension-one points in a birational chart of the original hypersurface, regular at their generic points. The two split primes are distinguished by the original W/t. No base extension was made to create them.

## 5. Exhaustion of all other nonpositive exterior primes

The (Z,v)-Hessian of the central equation is diagonal(2,32). The actual stationary translation and unit quadratic changes give UV=g(t,u), with original volume a unit times dt du dU/U or dt du dV/V. The logarithmic bound is e−1. Hence every prime with v(t)>1 has positive order. If u has a fixed residue alpha, writing du=(u−alpha)dlog(u−alpha) improves this to e+v(u−alpha)−1>0.

For transcendental u, the nonsquare case has g(0,u) nonzero; its vanishing would be exactly the preceding square identity. In the split case g has order precisely one in t over C(u). The order-one coefficient at the crossing is the nonzero restriction C|delta=0 proved in the next section. Therefore when e=1 at least one of U,V is a unit. For the volume to have order zero, the two residue differentials du and dlog of that unit must be independent. This forces two independent residue coordinates on the central surface, so the centre is a generic central component. Its regular codimension-one local ring has the unique normalized divisor already listed. If the centre has smaller dimension, the leading residue wedge vanishes and the integer order is positive. This also treats closed offsets where the central roots meet. It proves exhaustion, not merely the existence of the listed generic primes.

## 6. Complete original lattices and all-series saturation

Let Ucal,Vcal be the restrictions of the seven linear and23 quadratic ambient sections to D. Main independently computed their constant-field ranks6,16. The kernels are W and W times the seven linear sections, since D is the actual reduced Cartier hyperplane. Select six and16 constant independent lifts. Together with W in degree one and W times six linear lifts in degree two, they form bases modulo t of the original modules; Nakayama and their full rank give R-bases.

On the nonsplit prime, division of the extra columns by t gives Z_* and Z_*Ucal. The residue Z_* is outside C(D). Independence of1,Z_* over C(D) proves independence of all seven or22 divided columns over C. The elementary orders are therefore(0⁶,1) and(0¹⁶,1⁶), with lengths(1,6). This argument checks that no other constant or base-series combination produces an additional division.

On a split branch, its root is the restriction of an actual original linear section ell_i. Choose ell_j=−Λ−ell_i. The restriction of P₂−ell_i ell_j vanishes on D, so it is WL₂ for an actual original linear L₂. With w=W−t ell_i, delta=ell_i−ell_j and C=P₃+ell_i L₂, the same original quadratic equation is

\[
                    w(w+t\delta+t^2L_2)+t^3C=0.
\]

At the chosen generic prime, r=overline(w/t²)=−C|D/delta|D. In the affine exterior C has v-degree four with leading coefficient64 from b₀². All19 original G₃ columns have v-degree at most two, and ell_i L₂ at most three. Since delta has v-degree one, r has degree three at v=infinity whereas Ucal has degree at most two. The linear divided residues are independent, giving(0⁶,2).

For quadratic cancellations one must control every prime of D, not just the affine degree. The affine divisor delta=0 is a graph v=mu+n in the33-space. On it b₀=−8v²−36uv−27u³ has leading term−27u³. Every G₃ column and ell_iL₂ have degree at most four. Thus C has degree six and leading coefficient729 there. Main checked these bounds on all19 original columns. Along the only boundary divisor L_s, ell_i and ell_j vanish and C=b², generically nonzero. Hence C and delta share no divisor component anywhere on D.

If q is in Ucal and rq is in Vcal, then q/delta has no height-one pole because C is nonzero at every divisor of delta. Normality makes it regular on D; projectivity and integrality make it constant. Conversely r delta=−C is in Vcal. Thus there is exactly one residual overlap, with q proportional to delta. This pays the missing possible cancellations globally.

Use delta as one of the six lifted linear basis elements. Sixteen quadratic lifts and the six columns wUcal are an original R-basis. Replace w delta by

\[
                    w\delta+t^2C+twL_2=-w^2/t.
\]

The left side proves that it is an original integral column; the change is the identity modulo t and hence unimodular. Its valuation is three, with residue−r² after division. Along the affine graph delta=0, r has a simple pole and r² a double pole. The other21 divided residues have at most simple poles; the preceding single-overlap result makes those21 independent. This yields the complete quadratic orders(0¹⁶,2⁵,3) on each split branch and lengths(2,13).

Finally, for each resulting R-basis the divided residues are independent over constants. For any Laurent-series combination, the lowest power has a nonzero residue unless all coefficients at that order vanish. This proves saturation under arbitrary C((t)) coefficients, not merely independence of a selected list of rational sections. Main independently confirmed the entire original seven and22 column maps on a nonsplit example and both split signs by sparse constant-field elimination, with every t-shift through orders1 or3. The final graded blocks have full rank. The computed multisets exactly match the preceding uniform proof.

Neither first length1 nor2 is 7(n−1) for an integer n. In the split case the other branch is already a separate reduced order-zero competitor. Thus no listed possibility satisfies the original interface even before any global contact calculation.

## 7. The restored five coefficients

At p the jet-order argument is unchanged. At a finite nonzero line point the order-three equation becomes1+c311 a₀²=0. If there is a solution it is simple. With a=a₀+tA,x=tX,f=t²F, Main independently obtained the entire next coefficient

\[
9a_0^2F^2+(6a_0+c214a_0+3c215a_0^2)F+c312a_0X+2c311a_0A.
\]

The last derivative is nonzero. The original trace/Jacobian prefactor is t, so every reduced valuation above these smooth strict charts has positive order. At infinity a nonzero c311 leaves an uncancelled order-three constant after h has order at least two. Otherwise the central strict polynomial is H²+c215H+c312X. It is smooth if c312≠0, or has two simple H-roots if c312=0,c215≠0. In the remaining case the first critical value is −B²−c214X³/2−3c313X²/4, whose B-Hessian is still−2. The uniform two-normal bound applies without constraining these two coefficients.

In the exterior, the added second-order terms are c214a₀u−c215a₀. They change E₁ by c214(12u−2u²)−c215(12−2u), and F₁ by9c214u³−9c215u². Main verified these full identities. The v²-coefficient remains16; E₁ has degree at most two and F₁ at most three. The same exact square test applies, and each possible root is still an original linear restriction because u²=−(x₀+4v)/3. These lifts vanish along L_s.

The source allows the bounding graph v=ku²+mu+n. For k≠0, b₀ has leading term−8k²u⁴, and all19 G₃ columns have degree at most six; ell_iL₂ has the same bound. Thus C has nonzero top64k⁴u⁸. For k=0 the degree-six computation remains valid. This conditional degree estimate is harmless even if a particular branch of the square equations forces k=0; it asserts no existence for the larger bounding class. At the boundary C=b²+c311a² is never identically zero. The global no-common-component argument, unique overlap and saturation all survive. Likewise the fixed nondegenerate central Hessian and the simple/double D₁-root argument exhaust the other exterior valuations. This proves the full38-coefficient assertion.

## 8. Actual pencils and the scope of the next calculation

The three specific rational examples retain G₃=(a+b)h+f²+2h²+s² and respectively(G₁,G₂)=(0,0),(−h²,0),(−h²,16k). Their D₁ and discriminants give the three claimed behaviours: no reduced zero, one nonsplit zero, or two split zeros. The last uses the original identity2bh+16k=2bW+16y². They restrict to t³b² on L_s and have nonzero leading coefficient at base infinity; Q at zero is W². Hence their original polynomial degree is primitive, with no common base factor.

The unchanged author checker verifies a smooth fibre at t=1 using both polynomial graphs b=1,s=1 modulo7,7,11. The remaining h=1 chart has the stated hull inverse and the unit ideal generated by b,q,q_U,q_V at s=0. These ideals exclude even the subset of possible singularities where the missing third derivative vanishes. The final point P_infinity has nonzero h-derivative. The denominators are units in the respective characteristics and the hull charts are smooth there. A characteristic-zero singular point would specialize in the proper projective rank-defect locus to a point excluded by these tests. Openness then gives smooth geometric generic fibre. Adjunction on V and its anticanonical exact sequence give a connected K3; H²=10 makes the hyperplane class primitive. This establishes actual equation-level examples, not a compact original threefold.

I35 section7 changes only M to a+h. Its calculation is limited to the displayed reduction: at p a=−t+t²A, then x=t²U,y=t²V and a=−t+t³A₁; the complete order-six coefficient is−4c304V and, after it vanishes, the order-seven coefficient is A₁²+V(dV+eU+g) with the stated original d,e,g. Nonzero e or d supplies a nondegenerate pair; nonzero g supplies a smooth derivative. The remaining29-space has the fixed leading quartic part V²(12−2U−8V)². The true A₁-stationary correction cannot alter this first critical coefficient since the zero-order equation is A₁². On the exterior the first restriction is((12−2u)v+9u²−1)²+G₁(u,−1,1); away from u=6 its v-normal is nondegenerate. At u=6 the displayed323²+G₁ value can vanish and was left open.

The asserted smooth-generic existence on that new stratum follows from the actual subfamily G₁=G₂=0,G₃=ah+J₂(f,h,s). The parameter system has no base point off L_s, and at its only line zero a=−b the derivative of ah is nonzero. Its primitive base restriction is also given. None of this settles the stationary quartic, the exterior exceptional centre, original lattices or compact realization. Those are explicitly unpaid in this exact source. The later independent calculation is neither an input to this review nor a repair to it.

The approved conclusion is therefore the complete original reduced-zero classification and original lattice obstruction for W=s+h,M=h on all38 coefficients, with the exact finite-offset formulas, actual diagnostic pencils and a correctly bounded next calculation. The required total contact252 and distinguished204+mu_X(0),0≤mu_X(0)≤48, are not used and remain independent obligations for any new presentation. Other hull presentations and compact realizations, unrestricted ordinary effective absolute/relative A/B for actual real-labelled groups, both unmarked C and all formulation bridges remain **OPEN**.

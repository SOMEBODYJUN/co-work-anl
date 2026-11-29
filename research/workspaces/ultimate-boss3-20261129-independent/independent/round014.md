# Round 014 · The ninth free lift, its exact Serre extension and shortened curvilinear clusters

These are independent candidates for nonauthor review. The complete absolute and relative Morrison–Kawamata conjecture A+B+C in arbitrary dimension remains **OPEN**. The effective cones, faithful ordinary domains and both unmarked finiteness assertions retain the original scope.

Let \(S\subset X\) be a smooth complex projective K3 of self-intersection zero in a smooth projective fourfold with \(K_X\simeq\mathcal O_X\). Suppose the saturated span of the global normal sections is the ample generator \(A\) of \({\rm Pic}(S)=\mathbf ZA\), and \(n=A^2\ge4\). Write \(P\) for the zero scheme of its inclusion into the normal bundle. For the new motion theorems **every local factor of \(P\) is curvilinear**. The total length is \(n\), an even integer. Local multiplicities \(D\), including seven, are not individual choices of the global degree.

1. At a hypothetical first failed regular quadratic, the actual global free jet extends through order \(14\), with \(b^{13}\in I^{12}\) at each puncture. In particular its ninth obstruction vanishes. The new fifth-order calculation forces \(M(0,w)\in(w^{3s})\) and the actual regular cubic term \(c(0,w)\in(w^{2s})\) when \(b=zM+w^{D-s}U\), \(I=(z,w^D)\), \(D\ge7s\) and \(U\) is a unit. At the ninth step the charged local cyclic length is at most \(9D-24s+\max(0,8s-D)<9D\). This pays the simultaneous evaluation in degree ten.
2. The exact reciprocal functional determines a vector bundle on \(S\). The destabilizing section gives a curve containing its **entire annihilator scheme**, including its nonzero components at other points. Counting test functions modulo the curve and bounding its infinitely near multiplicities proves the subsequent steps through \(14\). The double curve and the two-component divisor in \(|2A|\) are included.
3. The fifth equation and the last already realized cubic moment give an order-dependent weighted ideal. In combination with a simultaneous projective vanishing theorem this gives actual Hilbert smoothness and dimension \(2+n/2\) whenever every curvilinear factor has length at most **36**. The all-position half-length argument alone gives 34; the sharper first remaining curve estimate in §7 gives 36. Section 6 proves an all-order theorem with arbitrary lengths under a nef condition on explicitly shortened clusters. It also handles previously uncharged nonreduced points and any number of reduced companions. The specified line-bundle nonvanishing consequence in §8 requires additional hypotheses on the ambient fourfold and on the specified line bundle.
4. In the unrestricted induction the first remaining target is \(q=14,\ m=15,\ d=16\). Any failure carries the *same* reciprocal functional on an integral divisor in \(|A|\); \(|2A|\) is excluded even here. Section 7 gives its length and contact constraints, and forces a charged length of at least 146. The noncurvilinear higher-order square-square problem and the independent original cone and finiteness obligations remain open.

## 1. The actual torsors and the preceding global orders

Let \(N=N_{S/X}\), \(v:A\hookrightarrow N\), and \(U_0=S\setminus P_{\rm red}\). By adjunction and the determinant with \(v\) there is an exact sequence
\[
 0\longrightarrow A\longrightarrow N\longrightarrow I_P A^{-1}
 \longrightarrow0,\qquad \ell P=n,\qquad H^0(N)=H^0(A).
 \tag{1}
\]
The ideal is locally a codimension-two regular sequence \((f,g)\). Its length follows from \(c_2(N)[S]=[S]^2=0\); \(h^0(A)=2+n/2\) follows by K3 Riemann–Roch and Kodaira vanishing. In particular \(H^1(A^{\pm h})=H^0(A^{-h})=0\) for \(h>0\).

A regular mapped jet has local source \(\mathcal O_S[t]/(t^{h+1})\), conormal \(A^{-1}\), a map to \(X\) with first normal derivative \(v\), and source identifications which may change both base and parameter. Such a first jet is obtained by local ambient tangent lifts of \(v\) and their tangential differences. In lifting a fixed regular order \(h-1\), the last overlap mismatch before source corrections takes values in \(T_X|_S A^{-h}\). Its quotient by the source derivative is \(I_P A^{-h-1}\). The derivative is injective on sheaves by its tangent and normal graded pieces. Projection makes the mismatches a cocycle because a triple defect before projection is a source derivative. When the cocycle is exact, correct the local maps on smooth affine charts, absorb the remaining differences in source changes, and use injectivity to kill their triple defects. Thus the obstruction is
\[
  \beta_h\in H^1(I_PA^{-h-1})=H^0(P,A^{-h-1}|_P).
\]
On \(U_0\) its finite residues have local primitives, so a first failed regular order \(k\) still supplies a global free order \(k\) there. A free jet is the embedded transverse image over \(U_0\). For a given global free order \(m-1\), the same calculation there gives a single obstruction \(e_m\in H^1(U_0,A^{-m-1})\), with unique extension modulo source change if it vanishes since \(H^0(U_0,A^{-m-1})=0\). In degree \(d=m+1\), localization gives
\[
 H^1(U_0,A^{-d})\ \lhook\joinrel\longrightarrow\
 \bigoplus_{p\in P_{\rm red}}H^2_p(S,A^{-d})\ \longrightarrow H^2(S,A^{-d}).
 \tag{2}
\]
Write \(\Psi_m\) for the image of \(e_m\), up to the indicated choice of overlap orientation. It annihilates \(H^0(S,dA)\) under Serre duality. Locally, in line and volume frames, its module is \(D_R=R_{fg}/(R_f+R_g)\), for \(R=\widehat{\mathcal O}_{S,p}\). The submodule killed by a finite ideal \(J\) is dual to \(R/J\): use the direct limit of \({\rm Ext}^2(\mathcal O_Z,A^{-d})\) and finite-scheme Serre duality. Thus (2) tests a simultaneous evaluation, and zero in its middle term gives a genuine global free extension.

The actual moment formulas needed here can be obtained as follows. On a common ambient coordinate chart use its two surface coordinates as the moving source base, which is possible by inversion on the central surface. Extend the fixed regular order \(k-1\) as an arbitrary regular trial \((a(t),a_2(t))\), setting \(F=a'\), \(G=a_2'\), \(F(0)=f,G(0)=g\). On the two puncture charts the images of an existing free jet are uniquely normalized to
\[
 (a(t),a_2(t)+H_f(t)/F(t)),\qquad
 (a(t)-H_g(t)/G(t),a_2(t)).
\]
Both corrections start in degree \(k\) with the same \(b\in R_f\cap R_g=R\), representing \(\beta_{k,p}\bmod I\). A different regular order-\(k\) trial may add an element of \(I\) to \(b\). On the overlap the second graph requires the first graph's correction to equal
\[
 {\cal S}(H_g)=\sum_{j\ge1}\frac{F}{j!}(F^{-1}\partial_t)^{j-1}
                 \left(\frac{H_g^j}{G^{j-1}F}\right).
 \tag{3}
\]
Indeed, in the variable \(x=a(t)\) invert the substitution \(x=u-(H_g/G)\circ a^{-1}(u)\) and expand \(a_2\circ a^{-1}(u)\) by formal reversion. The degree in the displacement is \(j\); integrating by parts in the usual formal residue proves the derivative formula. The degree-\(m\) coefficient of \({\cal S}(H_g)-H_f\), with all lower orders actually fixed, represents \(\Psi_m\) in reverse orientation.

For clarity, the operation \(\int_0^T(a(T)-a(t))^r(-)\,dt\) on that difference has in degree \(m+r+1\) the class \(f^r m!r!/(m+r+1)!\) times \(\Psi_m\). Lower classes vanish and higher powers of the baseline in this coefficient have only lower-class inputs. Integrating (3) by parts \(j-1\) times in \(a(t)\) puts each \(j\le r+1\) term in \(R_g[[T]]\). The first boundary term at \(j=r+2\) is \(r!H_g^{r+2}/((r+2)!G^{r+1}F)\); the next is \(r!(F^{-1}\partial_t)(H_g^{r+3}/(G^{r+2}F))/(r+3)!\). Zero-endpoint terms vanish by the order of \(H_g\). Terms with \(j\) factors start in degree \(j(k-1)+1\). In particular, with \(Q=\lfloor(m-1)/(k-1)\rfloor\),
\[
 I^{Q-1}\Psi_m=0,\qquad
 f^{i-2}\Psi_{i(k-1)+1}=
 \frac{(ik)!}{i!\,[i(k-1)+1]!}
       \left[\frac{b^i}{fg^{i-1}}\right]\quad(i\ge2).
 \tag{4}
\]
Use \(r=Q-1\) for the vanishing and \(r=i-2\) for the projection. The determinant-one shear \((f,g)\mapsto(f+\alpha g,g)\) preserves the intrinsic supported class and the \(g\)-side leading \(b\). Polarization gives the whole ideal power in (4). At an existing critical order, shearing gives \(b^i\in (f+\alpha g,g^{i-1})\) for every \(\alpha\), hence \(b^i\in I^{i-1}\). Indeed \({\rm gr}_I R=(R/I)[F_0,G_0]\); an initial form of smaller degree divisible by every \(F_0+\alpha G_0\) vanishes by Vandermonde interpolation even over \(R/I\). Whenever \(b^{i-1}\in I^{i-2}\), writing that power in \(f+\alpha g,g\) also gives
\[
 I^{i-2} R\Psi_{i(k-1)+1}\ \subset\ \bar b\, D_R[I],
 \tag{5}
\]
because only its \(g^{i-2}\) summand survives in the sheared fraction. The simple fractions \(D_R[I]\) form a free \(R/I\) module of rank one in the chosen frames. All multiplications and normalizations occur on an actual common chart. Source reparameterization and moving base changes on ambient overlaps are already divided out in the derivation of (2).

We record how the induction reaches the starting point. For a local class \(\lambda\), its cyclic module \(M=R\lambda\) is its perfect-pairing quotient \(R/{\rm Ann}(\lambda)\). Thus \(\ell M[I^j]=\ell(M/I^jM)\le D\binom{j+1}2\) for \(D=\ell R/I\). If \(I^rM=0\), splitting \(r=i+j\) bounds its length by \(D(\binom{i+1}2+\binom{j+1}2)\). With (5) of length at most \(s=\ell(\bar b(R/I))\), splitting \(h+j=i_0-2\) at critical index \(i_0\) bounds the length by
\[
 D\left\{\binom{h+1}2+\binom{j+1}2\right\}+(h+1)s.
 \tag{6}
\]
To see this, multiply \(I^jM\) by each of the \(h+1\) monomials generating \(I^h\), bounding the joint kernel by \(\ell M[I^h]\). A finite scheme of length strictly less than \((d-1)n\) is separated by \(dA\), for \(d\ge2\), either by Knutsen or by the exact extension proof in §4 below.

For \(k=2\) write \(q=m-1\), hence \(d=q+2\). Using (4)–(6) successively at \(q=2,3,4,5,6\) gives per-factor bounds \(D,2D,3D,11D/2,33D/5\), respectively. At \(q=4,5\) one uses \(s\le D/2\) from the square-zero previous charge, with splits \(1+1,2+1\). At \(q=6\) use \(s\le D/5\) from \(b^5\in I^4\) for \(I=(z,w^D)\), and split \(2+2\). Each bound sums to strictly less than \((q+1)n\). Therefore the actual next order exists by (2), giving the next power in (4). After \(q=6\), a charged factor has \(D\ge6s\). The fourth free equation in §2 gives \(M(0,w)\in(w^s)\); assigning weights \(e_0=D-2s,1\) to \(z,w\), the reversion-and-splitting argument of §3 gives at \(q=7\) the cutoff \(4D-3s\). Its balanced cyclic length from (14) below is \(6D+3s<8D\) (the two halves lie between \(2e_0\) and \(3e_0\)). An uncharged factor has a later local first departure \(j\ge3\), if any: a common regular determinant correction modulo \(I\) represents the given free jet regularly one further order when its residue vanishes. Apply (4) with this actual local baseline. For \(q=7\) this gives \(I^2M=0\) and length at most \(2D\). Thus degree nine pays the whole global free eighth, \(b^7\in I^6\), and \(D\ge7s\) on every remaining charged factor.

For a first failed regular \(k\ge3\), even with arbitrary lci \(P\), the complete system \(|I_P(2A)|\) has at least \(n+2\) sections and no fixed curve: division by a fixed \(tA\) would leave at most \(2+n/2\). Two members without a common component define a complete intersection of ideal \(J\subset I_P\). Its \(r\)-th power has resolution with left and middle terms \(\mathcal O(-2(r+1)A)^r,\mathcal O(-2rA)^{r+1}\), from the consecutive two-generator syzygies. Therefore \(dA\) separates \(R/I_P^r\) simultaneously for \(d>2(r+1)\), by vanishing of \(H^1\) and \(H^2\) on the positive twists. At each successive \(m\), \(r=\lfloor(m-1)/(k-1)\rfloor-1\), so \(d=m+1>2(r+1)\); \(r=0\) already gives zero. Equations (2),(4) yield every global free order and all \(b^i\in I^{i-1}\). A nonzero curvilinear residue of order \(D-s\) would then satisfy \(is\le D\) for all \(i\). This excludes every higher first regular failure when all factors are curvilinear.

Section 47.18 of the Stacks Project gives the local-duality framework. Knutsen's Proposition 3.1 and Lemma 3.6 concern the minimal-failure construction for K3 surfaces. Our argument for a fixed functional in §4 uses its full local extension class. [Local duality](https://stacks.math.columbia.edu/tag/0A81) · [A. L. Knutsen, *On kth-order embeddings of K3 surfaces and Enriques surfaces*](https://arxiv.org/pdf/math/0008169) · [Independent curved moment derivation, §§1–4,7](round013.md)

## 2. The actual fifth equation, including the regular cubic and quartic

Use \(f=z,g=w^D\) in a local ambient normal frame. A minimal generating pair of the curvilinear ideal is taken to this pair by an invertible matrix over \(R\), realizable as a change of ambient normal coordinates over the surface coordinates. At \(k=2\) only the first regular jet is fixed. We may choose the **linear local trial** \(a=zt,a_2=gt\) on this chart. The actual free images in these coordinates still contain all higher coefficients in \(H_f,H_g\). Set \(p=zg\), \(b=zM+B,\ B=gh=w^{D-s}U(w)\), \(h=w^{-s}U(w)\) with \(U\) a unit and \(M\in R\) arbitrary. This expression includes every regular representative, including its \(w^D\) part. Put \(C=C_{3,f}\), \(D_f=C_{4,f}\). Reversion of the two graph parameters, whose series have coefficients \(C_{j,f}/p\) and \(-C_{j,g}/p\), gives in forward orientation
\[
 \begin{split}
 C_{3,g}-C&=-2b^2/p,\\
 C_{4,g}-D_f&=5b^3/p^2-5bC/p,\\
 C_{5,g}-C_{5,f}&=-14b^4/p^3+21b^2C/p^2-3C^2/p-6bD_f/p.
 \end{split} \tag{7}
\]
For instance the inverse-series nonlinear coefficients from degrees three to five are \(2u^2,\ -5u^3+5uv,\ 14u^4-21u^2v+3v^2+6ux\) for coefficient variables \(u,v,x\). The left sides of (7) are differences of the actually existing coefficients. Only their common regular choices will be named.

The cubic gives \(C=2gh^2/z+c\), \(C_{3,g}=c-2zM^2/g-4Mh\), with \(c\in R\) the actual common cubic. The fourth right side divided by five is
\[
 (zM^3+3M^2gh)/g^2-Mc/g+(Mh^2-ch)/z-gh^3/z^2.
\]
Write \(M=M_0+zM_1+\cdots,\ c=c_0+zc_1+\cdots\) as series in \(z\) over \(\mathbf C[[w]]\). As \(D\ge3s\), the last summand lies in \(R_z\). The actual fourth requires \(K=h(M_0h-c_0)\in\mathbf C[[w]]\), implying \(M_0\in(w^s)\). Its \(f\)-side coefficient is exactly
\[
           D_f=5gh^3/z^2-5K/z+d,\qquad d\in R.                        \tag{8}
\]
All other parts of the overlap after this assignment belong to \(R_g\), so \(d\) is the unrestricted actual common regular quartic in this splitting.

Substitution in the last equation of (7) gives the following negative \(z\)-coefficients, before residue projection. Higher \(z\)-coefficients and regular common choices are still allowed.
\[
 \begin{array}{c|l}
 z^{-3}&-14gh^4\\
 z^{-2}&7h^2(4M_0h-3c_0)\\
 z^{-1}&-2h^3M_1+9h^2c_1-6h d_0-3(2M_0h-c_0)^2/g .
 \end{array}                                                          \tag{9}
\]
For example the unspecialized \(z^{-2}\) term is \(h(30K-2Mh^2+9ch)\); its \(z^1\) terms give the first two terms of the simple pole. The substitution of \(K\) in the \(z^{-1}\) numerator gives the displayed square. Each displayed negative \(z\)-coefficient must be \(w\)-regular since the actual fifth exists. The triple pole is regular for \(D\ge4s\). The other two require
\[
 4M_0h-3c_0\in(w^{2s}),\qquad
 {\rm ord}_w(2M_0h-c_0)\ge \left\lceil (D-3s)/2\right\rceil .           \tag{10}
\]
Indeed the first three simple-pole terms have \(w\)-pole at most \(3s\), for arbitrary \(M_1,c_1,d_0\); greater pole order of the square would have nothing to cancel it. For \(D\ge7s\) both linear combinations are divisible by \(w^{2s}\). Their coefficient matrix in \(M_0h,c_0\) is invertible. Consequently \(M_0\in(w^{3s}), c_0\in(w^{2s})\). The explicit \(d_0,c_1,M_1\) in (9) identify what the stronger square bound retains. No higher free coefficient has been set to zero.

## 3. Weighted bounds from all previous free coefficients

At a target \(q\ge8,\ m=q+1\) suppose the single global free order \(m-1\) exists. In the inductive applications its previous critical condition is \(D\ge(q-1)s\) on charged factors. For a positive integer \(e\) give \(z,w\) weights \(e,1\), write \(v_e\) for the least weight, and \(F_x(e)\subset R\) for the ideal of monomials of weight at least \(x\). The fixed choice \(e=D-4s\) is positive and satisfies \(2e\ge D-s\) since \(D\ge7s\). Equations (9)–(10) give \(v_e(b)\ge D-s\). Moreover
\[
 v_e(C_{3,f}),\,v_e(C_{3,g})\ \ge D-e-2s.
\]
For \(C_{3,f}\), the displayed pole \(2gh^2/z\) has this weight, \(c_0\) has weight at least \(2s\), and \(zc_1+\cdots\) has weight at least \(e\). The formula (7) then gives the same estimate on \(C_{3,g}\).

A stronger choice valid at each individual target comes from the other known moment layer. For each \(i\ge3\) for which the critical \(i+1\) has already been realized, apply the integral calculation in §1 with \(r=i-3\) and the linear trial. Its two upper boundary terms in degree \(2i-1\) give exactly
\[
 z^{i-3}\Psi_{i+1}=
 \frac{(2i-1)!}{(i+1)!(i-2)!}
    \left[\frac{b^{i-2}C_{3,g}}{z g^{i-2}}\right]
 +\frac{(2i)!}{(i+1)!i!}
    \left[\frac{b^i}{z^2g^{i-1}}\right].
 \tag{11}
\]
The first term uses the one cubic in \(H_g^{i-1}\), the second differentiates the leading term of \(H_g^i\). All lower indices give \(R_g\) terms and later ones lie above the degree. In the second fraction the double-pole numerator after dividing by \(g^{i-1}\) is \(gh^i\), regular because the realized power gives \(is\le D\). Its simple-pole numerator is \(iM_0h^{i-1}\). In the first fraction the simple-pole numerator is \(h^{i-2}(c_0-4M_0h)\). The ratio of the second scalar to the first is \(2/(i-1)\). Vanishing of the actual supported class gives
\[
 c_0-\frac{2(i-2)}{i-1}M_0h\ \in(w^{(i-2)s}).                         \tag{12}
\]
Consecutive already lifted \(i=q-2,q-1\) have different scalars, thus \({\rm ord}_w(M_0h),{\rm ord}_w(c_0)\ge(q-4)s\). More precisely the coefficient for \(i=q-1\) differs from \(2\). Combining this last equation with (10) improves both lower bounds to
\[
 T=\min\!\left\{(q-3)s,\ \left\lceil(D-3s)/2\right\rceil\right\}.
\]
Thus we may also take
\[
 e_*=\max\!\left\{\left\lceil(D-s)/2\right\rceil,\ D-(q-1)s\right\}.   \tag{13}
\]
Indeed \(2e_*\ge D-s\), and \(e_*\ge D-2s-T\), since \(D-2s-\lceil(D-3s)/2\rceil=\lfloor(D-s)/2\rfloor\). The \(zM_0,z^2M_1,B\) terms in \(b\) all have weight at least \(D-s\). The regular \(c\) has weight at least \(D-e_*-2s\) by the bound on \(c_0\) and by \(2e_*\ge D-s\). This verifies the cubic estimate in this weight as well.

For either of the two weights put \(P_0=D+e=v_e(p)\), \(\lambda_0=e+s=P_0-(D-s)\). Every actual previously realized coefficient satisfies \(v_e(C_{j,*})\ge P_0-(j-1)\lambda_0\). At \(j=2,3\) this is exactly what was just proved. For the inductive step the nonlinear coefficient of the inverse parameter is a polynomial homogeneous of grade \(j-1\) in the lower \(C_{i,*}/p\), of grades \(i-1\). This follows by scaling the input and output parameter together. Multiplying back by \(p\) gives the asserted lower weight for the difference. Split a soluble Laurent difference between the two localizations monomial by monomial; this preserves the weight and each finite denominator bound. Any other actual split changes the pair by a common regular series. For \(j\ge4\) the target weight is at most \(D-2e-3s\le0\), so every such series is permitted. For the new obstruction the nonlinear difference itself gives a representative with this bound. At \(q=7\) in §1, \(e_0=D-2s\) similarly gives target weight zero for the cubic and nonpositive weights thereafter, requiring only the fourth equation there.

A surviving term \(z^{-i}w^{-j}\) reads the test monomial \(z^{i-1}w^{j-1}\). Therefore
\[
 F_L(e)\Psi_{q+1}=0,\quad L=(q-2)e+q s-D,\qquad
 \ell(R\Psi_{q+1})\le H_e(a)+H_e(b'),\quad a+b'=L,
 \quad H_e(x)=\sum_{i\ge0}(x-ie)_+ .                                   \tag{14}
\]
Here \((y)_+=\max(y,0)\) and the cutoffs are nonnegative integers. The off-by-one follows because a supported monomial has \(ei+j\le q\lambda_0-P_0\), so its test has weight at most \(L-1\). A unit change of duality frame preserves the annihilator. For the length bound \(F_aF_{b'}M=0\). By perfect duality, \(\ell M\le\ell(M/F_aM)+\ell(M/F_{b'}M)\). In particular (14) concerns an individual cyclic class and applies equally to a functional on any smaller scheme satisfying the displayed annihilator.

At \(q=8\), take the fixed \(e=D-4s\) and balanced \(a=\lfloor L/2\rfloor,b'=\lceil L/2\rceil\). Now \(L=5e+4s\), and both cutoffs lie between \(2e\) and \(4e\). The first three columns of the sum give \(3L-6e\); the two fourth-column contributions sum to \((L-6e)_+\). Hence the charged length is at most
\[
                9D-24s+(8s-D)_+ <9D.
 \tag{15}
\]
At \(D=7,s=1\) the bound is \(40\), strictly below \(63\). In reverse orientation \(z^6\Psi_9=1430[1/(zw)]\) for \(b=w^6\bmod I\) with the indicated normalized leading unit. At an uncharged point a later first local departure \(j\ge3\) gives \(I^3M=0\) by (4), hence \(\ell M\le4D\); a locally regular lower jet gives zero. Summing at all factors makes the degree-ten evaluation onto the simultaneous exact scheme surjective by the strict threshold. Equation (2) pays the global ninth, so \(b^8\in I^7\) at every factor. The length-seven charge, even in an even degree with arbitrary curvilinear companions, is impossible.

## 4. A curve containing the annihilator of the specified functional

Let \(d\ge2\) and let \(\lambda\ne0\) be any simultaneous functional in the middle of (2) annihilating \(H^0(dA)\). Use its exact ideal \(J_p={\rm Ann}_R(\lambda_p)\) at every nonzero component and the unit ideal elsewhere. These give a finite algebraic scheme \(Z\) because each \(J_p\) contains a power of the maximal ideal. Set \(l=\ell Z\). The pairing \((u,v)\mapsto\lambda_p(uv)\) on \(R/J_p\) is perfect by the definition of \(J_p\). In particular \(\lambda_p\) is a generator of its dual over the local Artin algebra. This is a generator statement at *each* point of the whole scheme. It also gives the Cayley–Bacharach property relative to \(dA\): an ideal of length one in \(\mathcal O_Z\) is a socle line in one local factor, on which this generator is nonzero, so a global section restricting into that line restricts to zero.

For the Serre extension, apply \({\rm Ext}(-,\mathcal O_S)\) to \(0\to I_Z(dA)\to\mathcal O_S(dA)\to\mathcal O_Z(dA)\to0\). Under duality the map \({\rm Ext}^2(\mathcal O_Z(dA),\mathcal O_S)\to H^2(-dA)\) is dual to the restriction of global sections, so the **same** \(\lambda\) lifts to an extension
\[
             0\to\mathcal O_S\to E\to I_Z(dA)\to0.                       \tag{16}
\]
Locally \(J_p\) is a two-generator complete intersection. To verify this without requiring a curvilinear \(Z\), take the minimal free resolution of \(R/J_p\) over the regular surface ring. It has length two. The rank of its last free term equals the generator number of \({\rm Ext}^2_R(R/J_p,R)\), which by the finite duality just checked is one. Alternating ranks then give middle rank two. The two generators of the primary ideal are a regular sequence. Their Koszul extension \(0\to R\to R^2\to J_p\to0\) generates \({\rm Ext}^1_R(J_p,R)=R/J_p\); the class in (16) differs by a unit because it maps to the specified generator \(\lambda_p\). Its middle term is free. Elsewhere (16) is locally split, hence \(E\) is locally free everywhere. Its determinant is \(dA\) and \(c_2(E)=l\).

If \(l<d^2n/4+4\), put \(r=\lfloor d/2\rfloor\). K3 Riemann–Roch gives
\[
 \chi(E(-rA))=4+\{d^2/4+(r-d/2)^2\}n-l>0 .
\]
Either \(E(-rA)\) or its dual \(E(-(d-r)A)\) has a nonzero section. In the odd case a nonzero section of \(A\) also provides a section of the first twist from the second. Saturating the resulting line in \(E\) gives \(\mathcal O_S((d-t)A)\) with \(d-t\ge r\); saturation is a line since its rank-one quotient is torsion free on a smooth surface. Its composition to \(I_Z(dA)\) is nonzero since \(d-t>0\) has no map to \(\mathcal O_S\). This defines an effective Cartier divisor \(C\in|tA|\) containing all of \(Z\) scheme-theoretically. Thus \(1\le t\le\lceil d/2\rceil\), and the other rank-one quotient of \(E\) is \(I_W(tA)\) for some finite \(W\). Consequently
\[
                   l=t(d-t)n+\ell W\ \ge t(d-t)n.                      \tag{17}
\]
The argument applies directly to the actual \(\Psi_m\), with all other nonzero components. There is no minimization that could discard the top moment. Conversely any evaluation failure on any given scheme supplies some reciprocal functional whose exact quotient is contained in that scheme. Since \(d^2/4\ge d-1\), (17) immediately proves the strict \((d-1)n\) separation assertion of §1. With the predecessor's bound \(l\le64n/7\) at \(d=10\), (16)–(17) already force \(t=1\) for the entire specified obstruction, since \(t\ge2\) costs at least \(16n\). The stronger estimate (15) excludes even this case.

If \(C\) contains \(Z\), let \(c_C\) denote its equation in the same regular parameters and \(v=v_e(c_C)\). Multiplication by \(c_C\) on the weight-graded ring is strict with weight shift \(v\), since the associated graded polynomial ring is a domain. Equivalently \(v_e(uc_C)=v_e(u)+v\). Therefore the number of test functions of weight \(<a\) on \(C\) is \(H_e(a)-H_e(a-v)\), with zero for nonpositive arguments of \(H_e\). Perfect duality as in (14), now modulo \(c_C\), implies for every integer \(K\ge0\)
\[
 \begin{split}
 \ell(R\lambda_p)&\le H_e(a)+H_e(b')-H_e(a-v)-H_e(b'-v)\\
 &\le B_q-KL+K(K-1)e+2Kv,\qquad B_q=H_e(a)+H_e(b').
 \end{split}                                                            \tag{18}
\]
The second inequality counts the first \(K\) columns in each subtracted term using \(x_+\ge x\). It is legitimate only after the scheme containment, supplied here by (16).

For geometric control, follow the prescribed smooth formal branch \(z=0\) by \(e\) successive blowups with its infinitely near centers. The centers depend only on a finite jet and are algebraic on the successive exceptional curves. The last exceptional valuation is \(v_e\), as substitution \(z=w^e z_e\) shows. If \(\mu_1,\ldots,\mu_e\) are the successive multiplicities of a curve at those centers, zero after its transform misses the chain, then \(v_e(c_C)=\sum\mu_i\). This follows by successive extraction of strict-transform factors; each center is on the last exceptional curve away from the older exceptional curves. For an integral \(C\in|tA|\) the genus change under a point blowup is \(\binom\mu2\), by adjunction, and its final integral strict transform has nonnegative arithmetic genus. Thus on all the chosen chains together
\[
              \sum \binom{\mu_i}{2}\le 1+t^2n/2.                         \tag{19}
\]
For an integral \(A\)-curve write \(\delta_p=\sum_{i\ {\rm at}\ p}\binom{\mu_i}2\). Since \(\mu\le1+\binom\mu2\), \(v_p\le e_p+\delta_p\), \(\sum\delta_p\le1+n/2\). Any member of \(|A|\) is integral because nonzero effective classes are positive multiples of the primitive generator. For \(C\in|2A|\) put \(E_0=\sum_{\rm charged} e_p\). If \(C\) is integral, \(2\mu\le3+\binom\mu2\) gives \(\sum_{\rm charged}v_p\le3E_0/2+(1+2n)/2\). If \(C=C_1+C_2\) consists of two distinct integral \(A\)-curves, apply the primitive bound to each and add their valuations. If \(C=2C_1\), its valuation is twice the primitive valuation and the same estimate applies. These exhaust the possibilities in Picard rank one. In all three cases
\[
                   \sum_{\rm charged}v_p\le2E_0+n+2 .                  \tag{20}
\]
No genus formula for a reduced curve was applied to a double curve.

## 5. Global quadratic lifting through order fourteen

Continue from (15) with the same actual global free jet. At each \(9\le q\le14\) under consideration its previously realized power forces \(D\ge(q-1)s\) at a charged point. Use the fixed weight \(e=D-4s\) for this section, hence \(L=(q-3)e+(q-4)s\). For uncharged points the \(j\ge3\) argument in §1 gives \(I^{\lfloor q/2\rfloor-1}M=0\). If a point has stayed regular through the whole available order its local obstruction is zero. Define \(\epsilon_q=(qs-D)_+\le s\) on charged factors. The columns in the balanced sum (14), and the ordinary \(I\)-adic split on uncharged factors, give the following exact weight bounds for \(B_q\) and upper bounds elsewhere.

| \(q\) | \(d\) | Charged \(B_q\) | Uncharged upper bound | Divisor possibilities from (17) |
| --- | --- | --- | --- | --- |
| 9 | 11 | \(12e+20s\) | \(4D\) | \(t=1\) |
| 10 | 12 | \(16e+24s+\epsilon_q\) | \(6D\) | \(t=1\) |
| 11 | 13 | \(20e+35s\) | \(6D\) | \(t=1\) |
| 12 | 14 | \(25e+40s+\epsilon_q\) | \(9D\) | \(t=1,2\) |
| 13 | 15 | \(30e+54s\) | \(9D\) | \(t=1,2\) |
| 14 | 16 | \(36e+60s+\epsilon_q\) | \(12D\) | \(t=1,2\) |

For an odd \(q=2y+3\), both halves of \(L\) are between \(ye\) and \((y+1)e\), giving \(B_q=(y+1)L-y(y+1)e\). For an even \(q=2y+2\), the first \(y\) columns give \(yL-y(y-1)e\) and the possible extra columns sum to \((L-2ye)_+=\epsilon_q\). These relations use \(e\ge(q-5)s\) and \((q-4)s<2e\), including integer floor and ceiling endpoints. In each row \(B_q\le b_qD\) where \(b_q=12,16,20,25,30,36\), respectively, and uncharged terms obey that same bound. Thus \(l\le b_q n<d^2n/4\) throughout. The minimum \(t(d-t)\) for \(t\ge2\) up to \(\lceil d/2\rceil\) is \(2(d-2)\); for \(t\ge3\) it is \(3(d-3)\). These give the last column, conditional on an actual nonzero reciprocal functional.

If \(t=1\), take the indicated \(K\) in (18) and use \(v_p\le e_p+\delta_p\). The charged length bound is the following middle column plus \(2K\delta_p\).

| \(q\) | \(B_q-KL+K(K+1)e\) | \(K\) |
| --- | --- | --- |
| 9 | \(6D-14s\) | 2 |
| 10 | \(8D-20s+\epsilon_q\) | 2 |
| 11 | \(8D-18s\) | 3 |
| 12 | \(10D-24s+\epsilon_q\) | 3 |
| 13 | \(10D-22s\) | 4 |
| 14 | \(12D-28s+\epsilon_q\) | 4 |

Let \(S_0=\sum_{\rm charged}s\ge1\) at a genuine first quadratic regular failure. The uncharged bounds in the first table and (19) make the full length at \(q=9,10,11\) at most \(8n+4,\ 10n+4,\ 11n+6\). These are strictly below the respective lower bounds \(10n,11n,12n\): when charges are present \(n\ge q-1\). At \(q=12,13\) the full upper bounds are \(13n+6-23S_0,\ 14n+8-22S_0\), strictly below the respective \(13n,14n\).

For \(t=2\), sum (18) over the charged factors and use (20). This contributes an additional \(2K(n+2)\) to the sum of the following per-point bounds. The uncharged part still uses the first table.

| \(q\) | \(B_q-KL+\{K(K-1)+4K\}e\) | \(K\) |
| --- | --- | --- |
| 12 | \(20D-48s+\epsilon_q\) | 1 |
| 13 | \(20D-44s\) | 2 |
| 14 | \(24D-56s+\epsilon_q\) | 2 |

At \(q=12,13\) the respective full lengths are bounded above by \(22n+4,\ 24n+8\), strictly less than the required \(24n,26n\) when \(n\ge q-1\). At \(q=14\) the full upper bound \(28n+8-55S_0\) is strictly below \(28n\). This proof includes integral double-class curves, reducible curves and nonreduced double curves; the calculation uses their appropriate multiplicity bounds in (20).

At each of \(q=9,10,11,12,13\), a nonzero \(\Psi_{q+1}\) would furnish (16), and every possible \(t\) has just been excluded. Hence (2) gives the next global free jet, and only then (4) supplies \(b^q\in I^{q-1}\) for use at the next row. Equivalently, evaluation onto the actual simultaneous annihilator is surjective: any functional witnessing a failure on that scheme inherits the same weighted ideals on charged factors and the same ideal powers on uncharged ones and leads to the same contradiction. The particular \(\Psi\) itself was eligible for (16) without any reduction. This proves actual free order fourteen and \(b^{13}\in I^{12}\) for all-curvilinear \(P\), however large the individual initial lengths. In particular a first failure cannot be supported on a factor of length at most twelve. The next section uses these fourteen orders as the starting point for an all-order result.

## 6. Shorter clusters, including every uncharged companion

For any nonreduced factor of length \(D\ge2\) define the positive integer
\[
 a(D)=\max\!\left(\{\lfloor D/2\rfloor\}\ \cup\
 \left\{\left\lceil\frac{(q-3)D-(q^2-4q+2)}q\right\rceil:
                              14\le q\le D+1,\ q\in\mathbf Z\right\}\right).
 \tag{21}
\]
The right set is empty for \(D<13\). In particular \(a(D)\le D\). This number depends only on \(D\). It retains the indicated shorter part \(Q_p\) of each intrinsic curvilinear factor, whose local ideal in adapted parameters is \(J_p=(z,w^{a(D)})\). Such subfactors are intrinsic since \(\mathbf C[[w]]/(w^D)\) has a unique quotient of each length. Let \(Q\) be the union of these shortened nonreduced factors and \(T_0\) the original reduced factors.

We prove that at **each** target \(q\ge14\) with global order \(q\) already available and \(b^{q-1}\in I^{q-2}\), the actual order-\((q+1)\) obstruction is killed simultaneously by \(I_Q^q I_{T_0}\). On a charged factor the previously realized condition gives \(q\le D/s+1\le D+1\), so (13)–(14) apply. The smallest \(e_*\)-weight in \(J_p^q\) is \(q\min(a(D),e_*)\). If \(e_*\le a(D)\), this is at least \(L\) because \(q s-D\le s\le2e_*\). If \(e_*>a(D)\), the first alternative in (13) is at most \(\lfloor D/2\rfloor\), so \(e_*=D-(q-1)s\). Then \(L=(q-3)D-(q^2-4q+2)s\le q a(D)\) by (21) and \(s\ge1\). Thus \(J_p^q\Psi_{q+1,p}=0\). This uses the actual terminal cubic moment for index \(q-1\); no common bound on arbitrary freely assigned local series was assumed.

Here is the uncharged-point proof, including its odd endpoint. If the given free order \(q\) has a regular representation there, the local obstruction is zero. Otherwise let \(j\ge3\) be its first departure. Use its own fixed regular baseline through \(j-1\) and (4); put \(r=\lfloor q/(j-1)\rfloor-1\) when this is nonnegative (below the first nonlinear critical obstruction the class is zero). Then
\[
         I^r M=0,\qquad r\le \min(\lfloor q/2\rfloor-1,D).
 \tag{22}
\]
Indeed the preceding critical index \(r\) has order \(r(j-1)+1\le q\), so if \(r\ge2\) the nonzero residue of this departure has \(rs_j\le D\) by (4); \(r=0,1\) are immediate. At \(D=1\) this proves that \(\mathfrak m_p\) kills the class, even when it acquired a new higher-order coefficient.

For \(D\ge2\), write \(a_0=\lfloor D/2\rfloor\). As \(I=(z,w^D)\), a monomial \(z^xw^y\) is in \(I^r\) exactly when \(Dx+y\ge Dr\). The least such weight among generators of \((z,w^{a_0})^q\) is \(a_0q\). For even \(D\), (22) immediately gives \(a_0q\ge Dr\). Suppose \(D\) is odd, hence at least three. If \(q\le2D+1\), set \(h=\lfloor q/2\rfloor\le D\); then \(a_0 q\ge(D-1)h\ge D(h-1)\). If \(q\ge2D+3\), then \(a_0q\ge (D-1)(2D+3)/2\ge D^2\). At the only remaining \(q=2D+2\), \(a_0q=D^2-1\). Whenever \(r<D\) this suffices as well. The exceptional \(r=D\) forces \(j=3\), and the target is precisely its critical index \(D+1\). The actually realized preceding power \(b_j^D\in I^{D-1}\) gives \(s_j\le1\). Formula (5) shows \(I^{D-1}M\subset\bar b_j D_R[I]\), killed by \(w\). All generators containing \(z\) already have original \(I\)-weight at least \(D^2-1+(D-a_0)\ge D^2\). The last, \(w^{D^2-1}=(w^D)^{D-1}w^{D-1}\), kills \(M\) by (5). Thus in every case \((z,w^{a_0})^q\), and therefore \(J_p^q\), kills the actual class. This argument permits the entire earlier local baseline to be curved at such points.

Blow up the \(a(D)\) successive free centers of each \(Q_p\) and the reduced points \(T_0\), obtaining \(\pi:S'\to S\). Write \(A'=\pi^*A\), and \(E_Q,E_T\) for the sums of the **total** exceptional transforms over the two groups. Suppose
\[
       A'-E_Q\quad\hbox{and}\quad A'-E_Q-\tfrac12 E_T\quad\hbox{are nef}.
 \tag{23}
\]
This is an all-order sufficient criterion at arbitrary curvilinear lengths. Indeed \(K_{S'}=E_Q+E_T\). At every \(q\ge14\),
\[
 \begin{split}
 (q+2)A'-qE_Q-E_T-K_{S'}
 &=4(A'-E_Q-\tfrac12E_T)+(q-3)(A'-E_Q)+A'.
 \end{split}                                                             \tag{24}
\]
This integral divisor is nef and big because \(A'\) is nef and big. Kawamata–Viehweg vanishing gives \(H^1(S',(q+2)A'-qE_Q-E_T)=0\). The pushforward of \(\mathcal O(-qE_Q-E_T)\) is \(I_Q^q I_{T_0}\). For a cluster of length \(a\), the valuation inequalities for a monomial \(z^i w^j\) at the successive exceptional divisors are \(hi+j\ge hq,\ 1\le h\le a\), or equivalently \(i\ge q\) or \(j\ge a(q-i)\). Distinct monomials of a fixed weight are linearly independent as generic polynomials in the last exceptional coordinate. These conditions describe precisely \((z,w^a)^q\); at a reduced companion the required power is one. The low-degree Leray injection now gives \(H^1(S,I_Q^q I_{T_0}((q+2)A))=0\). This proves **one simultaneous evaluation** for the smaller annihilating scheme, including all the other factors. By the local paragraphs and (2) it pays the next global order. Induction starting at §5 gives every free order, and hence \(is\le D\) for every \(i\) if any original charged factor remained. This excludes the first regular quadratic failure under (23).

A sufficient numerical condition for (23) is
\[
                  \sum_{D_p\ge2}a(D_p)+\left\lceil |T_0|/2\right\rceil
                  \le n/2.                                               \tag{25}
\]
Partition \(T_0\) into two groups differing in size by at most one. For each of the two unions of \(Q\) with one group, its length is at most \(n/2\). Since \(h^0(A)=2+n/2\), two independent sections of \(A\) vanish on that entire finite union. Their integral divisors have no common component. On the blowup, subtracting the required total exceptional transforms keeps them effective. For any nonexceptional curve select a member avoiding it. On exceptional curves the negative sum has nonnegative intersection, zero on preceding exceptional strict transforms and one on the last over a required cluster. The divisor \(A'-E_Q-E_{T_i}\) is therefore nef. Averaging the two divisors gives the second class in (23); the same argument through \(Q\) alone gives the first.

In particular \(a(D)=\lfloor D/2\rfloor\) for \(2\le D\le34\). To check the entire infinite range of possible orders, (21) equals its floor term whenever
\[
           (q-6)D+q(D\bmod 2)\ \le\ 2(q^2-4q+2)
           \qquad(q\ge14).                                                \tag{26}
\]
For even \(D\) the limiting right-hand bound on \(D\) is \(2(q+2)+28/(q-6)\); for odd \(D\) it is \(2(q+2)+(28-q)/(q-6)\). Both increase on real \(q\ge14\), as verified by differentiating. At \(q=14\) these are \(35.5\) and \(33.75\), respectively. They include all even lengths through \(34\) and all odd lengths through \(33\). The floor sum plus \(\lceil|T_0|/2\rceil\) is at most \(n/2\): for even \(|T_0|\) this is immediate, and for odd \(|T_0|\) there is an odd nonreduced length because \(n\) is even. Thus (25) holds on **every** such union with no position hypothesis. For larger lengths (21) and (23) still apply to the actual clusters. For example, the expression before the ceiling and maximum in (21) equals \(D+4-q-(3D+2)/q\); hence the guaranteed shortening improves with the size of a large cluster. The bounded-length result and the conditional arbitrary-length result have different quantifiers.

The vanishing theorem used in (24) is the nef-and-big version on a smooth complex projective surface. [Y. Kawamata, *A generalization of Kodaira–Ramanujam's vanishing theorem*](https://geodesic.mathdoc.fr/item/MAN_1982__261_182862/)

## 7. First remaining unrestricted obstruction and the independent surface limitation

Without the sufficient geometric condition in §6, the first unpaid global free order is \(m=15\), with \(q=14,d=16\). The actual global order fourteen is available. A nonzero reciprocal \(\Psi_{15}\) would have these simultaneous properties.

* Its full Artin Gorenstein scheme \(Z\), locally a complete intersection, lies on a single integral \(C\in|A|\), with \(15n\le l=\ell Z=15n+\ell W\) from (16)–(17). The possible double class was excluded in §5 for this very order. Scheme containment holds at all nonzero components, including initial uncharged ones.
* Each charged factor has \(D\ge13s\). For its \(e=D-4s\) centers let \(\delta_p=\sum\binom{\mu_i(C)}2\); then the primitive row in §5 gives
\[
  3n+28S_0-\sum_{\rm charged}(14s-D)_+
   \ \le\ 8\sum_{\rm charged}\delta_p\ \le\ 4n+8 .
 \tag{27}
\]
In particular \(27S_0\le n+8\). The sharper weighted restriction (18) also holds point by point with the actual \(e_*\) in (13), taking \(L=12e_*+14s-D\). The top fraction in (4) at this shear is nonzero precisely for \(13s\le D<14s\), by reduction modulo \(z\). A hypothetical \(\Psi_{15}\) need not have a nonzero top layer on every charged component; the full functional was used throughout.
* The all-order criterion (23) must fail for the shortened family, and in particular there must be a factor of length at least \(35\). More precisely, for failure at this single step the half-length estimate and the same two-pencil proof already work if all *actually charged* factors satisfy (26) with the right side multiplied by their individual \(s\). If that's the case shorter uncharged factors and the reduced companions obey §6 independently. Thus at least one initial charge must fail this numerical test. These are necessary conditions. No polarized K3 and ambient fourfold carrying the configuration have been constructed here.

A stronger necessary size follows from the order-dependent weight, including on previously uncharged points. For a point whose first local departure was \(j=3\), the present target \(15\) is its critical index seven and the realized index six gives \(s_j\le D/6\). Formula (6) with \(h=2,j_{\rm split}=3\) bounds its length by \(9D+3s_j\le19D/2\). At a still later local departure \(j\ge4\), (22) gives \(I^3M=0\) and length at most \(4D\). If the fixed lower jet is regular there its obstruction is zero. Thus every initially uncharged point costs at most \(19D/2\).

On an initially charged point take \(e=e_*=\max(\lceil(D-s)/2\rceil,D-13s)\) and \(L=12e+14s-D\). The inequalities \(D\le2e+s,\ D\ge13s\) and \(e\ge6s\) put the balanced cutoffs between \(5e\) and \(7e\). Counting their first six columns and the possible seventh yields \(B=6L-30e+(14s-D)_+\). In the primitive-curve case (18) with \(K=4\) consequently gives
\[
 \ell(R\Psi_{15,p})\le P_*+8\delta_p,\qquad
 P_*=14e+28s-2D+(14s-D)_+.                                               \tag{28}
\]
If \(e=\lceil(D-s)/2\rceil\), then \(P_*\le5D+22s+7\le11D-9\) since \(D\ge13s\). If the second choice governs, \(D\ge25s\), so \(P_*=12D-154s\). Therefore, if every charged point had \(D\le154s-9\), each would contribute at most \(11D-9+8\delta_p\), and each uncharged point at most \(11D\). With at least one charge and \(\sum\delta_p\le1+n/2\) the full length would be at most \(15n-1\). This contradicts (17). Thus an **actual unpaid fifteenth** must have a charged factor with
\[
                         D\ge154s-8\ge146.                                \tag{29}
\]
In particular the fifteenth free order exists simultaneously if all factor lengths are at most 145, or under the sharper charge-dependent alternative just proved. Once this target is passed, the §6 induction can start with \(q=15\). The even and odd length bounds following (26) at \(q=15\) are \(334/9\) and \(319/9\), respectively, and increase thereafter. Hence for **every configuration whose largest curvilinear length is at most 36** the half-length powers suffice at every remaining \(q\), the two-pencil argument pays all simultaneous evaluations, and no first regular quadratic failure is possible. The general positional criterion (21)–(25) remains valid independently.

For example, at \(D=35,s=1\), \(q=14\), the improved weight is \(e_*=22\) and \(L=243\), whereas \(14\lfloor35/2\rfloor=238\). The half-length ideal alone lacks the full weight bound at this point, although (28)–(29) pay the actual global order when all charges are this small. In particular the actual coefficient on each of the few missing test weights, or a global improvement of (27), is further information. This arithmetic instance is not a global nonseparation example. A first-failure representative is always the full \(b=zM+B\) for the fixed linear local normalization at a quadratic departure. If a *nonlinear* regular trial is substituted to change \(b\) by an element of \(I\) while keeping the images fixed, one must also change \(F,G,H_f,H_g\) in (3). Relations (7)–(12) are tests on the full actual coefficients in the specified linear normalization; they do not declare every representative of an abstract residue to have the same \(M_0\).

The distinct intrinsic restriction example of round 013 persists. On a primitive Picard-one K3 of degree \(60\), degree-one separation of \(\mathcal O_p/\mathfrak m^5\) follows from Knutsen (length \(15\), \(60\ge4(15-1)\), and a minimal failure would require \((A-2tA)\cdot A\ge0\)). Hence a member of \(|A|\) can have an ordinary quadruple point. The degree-\(60\) polarized surface exists by the K3 period theorem applied to a primitive vector of square \(60\) and a generic period avoiding the other integral hyperplanes. Take the length-\(60\) curvilinear scheme on one smooth branch. The four normalized orders of its ideal on the curve at that point are \(60,1,1,1\); the normalization defect is \(6\), by the six pairwise transverse intersections. Therefore the intersection of the curve with the 60th power scheme has length at least \(60(60+3)-6=3774\). On the integral curve of genus \(31\), degree \(63A\) has only \(63\cdot60-30=3750\) sections by adjunction and Riemann–Roch. Section evaluation onto this whole thickening fails. Neither a ninth or fifteenth obstruction, nor a realizing projective fourfold, follows from that example. The schemes in §§3–6 carry additional supported-class information.

The higher first failure on \(I=(z^2,w^2)\) also remains separate. Section 1 still gives all free orders for \(k\ge3\) and all power tests, which imply \(b\in\overline I\) by the finite Rees-algebra argument of round 013. The residue \(zw\bmod I\) passes the power tests: its even powers lie in \(I^{2h}\) and its odd powers in \(I^{2h}\) at exponent \(2h+1\). At \(k=2\) the separate fifth calculation in round 013, §6 rules it out even with arbitrary regular representatives. The \(k=2\) linear trial and the single generator \(z\) of the curvilinear normal ideal used in §§2–6 are not available as such in the higher-order square-square calculation. No higher-order exclusion is concluded.

[I. Dolgachev, period description for lattice-polarized K3 surfaces](https://arxiv.org/abs/alg-geom/9502005) · [Independent surface example and square-square computation, §§6–7](round013.md)

## 8. Hilbert smoothness, the specified line and the original mission

Under (23) or the unconditional length bound \(36\) proved in §7, start with the actual regular first jet. A first failed prolongation along any chosen regular branch would either be quadratic, just excluded, or have order \(k\ge3\), excluded in §1 for curvilinear \(P\). Successively choose regular prolongations, obtaining a compatible sequence. For each \(\sigma\in H^0(A)\), take source graphs beginning with \(t_i=\epsilon\sigma_i\). In going from order \(j-1\) to \(j\), their last vertical mismatch on the source transitions transforms by the central linear parameter transition and is a Čech cocycle in \(A\). Changes of base of that last order affect a positive-order graph only later. Since \(H^1(A)=0\), correct the last graph coefficient and continue. Each ambient image is a flat embedded graph: projection to the ambient surface coordinates has invertible central reduction and is invertible over the Artinian base, also over the zeros of \(v\). This gives a compatible Hilbert formal arc with tangent \(v\sigma\) through the specified \(S\).

Such tangents fill \(H^0(N)\) by (1). A nonzero relation in the minimal power-series presentation of the completed local Hilbert ring would have a nonzero initial homogeneous polynomial, vanishing on all these tangents. This is impossible over \(\mathbf C\). The completed ring is a power series ring, so the projective Hilbert scheme is smooth at \([S]\) of dimension \(2+n/2\). This also gives formal smoothness for arbitrary preexisting embedded finite jets via the Hilbert functor, without requiring them to factor through the chosen regular center. The reduced Hilbert component has positive dimension and is smooth at \([S]\). Sufficiently ample general hyperplane sections through that point, taking the integral curve component through it, give a projective integral curve of genuinely distinct embedded surfaces. Pulling back the universal family gives a flat projective family with smooth integral general member by openness.

For a **specified Cartier line bundle** \(L_X\), suppose additionally that \(\rho(X)=2,\ q(X)=0\), that \(H\) is very ample, and that \(\ell=c_1(L_X)\) is nonzero nef of numerical dimension two with \(L_X|_S\equiv0\). It is then trivial on \(S\) because \({\rm Pic}(S)=\mathbf Z A\). Intersection constancy and nefness show \(L_X|_{S_t}\equiv0\) on general smooth members: its intersection with the ample \(H|_{S_t}\) is zero, and surface Hodge index applies. The three-dimensional incidence has an integral divisor \(D_X\) as its image, since an integral surface cannot contain infinitely many distinct integral surfaces of dimension two. Resolve the dominating incidence component. For the pullback \(M\) of \(L_X\), a general fiber divisor \(F\) and an ample \(H'\) on this resolution, \(F^2H'=MFH'=0\) and \(M^2H'\ge0\). Hodge index for the intersection form with \(H'\), and \(F\ne0\), imply \(M\equiv uF\). Generically finite pushforward therefore gives \(\ell^2 H D_X=0\). In rank two the kernel of this functional on divisor classes is \(\mathbf R\ell\), since \(\ell^3H=0\) and \(\ell^2H^2>0\). Positivity against \(H^3\) and rationality give \(D_X\equiv cL_X\) for a positive rational \(c\). A numerically trivial line bundle here is torsion because \(q(X)=0\). Clearing denominators and torsion gives \(H^0(X,L_X^h)\ne0\) for some \(h>0\).

Actual multiplier ideals of the minimal metric are an independent hypothesis. With precisely the primary finite level and the strict generic vanishing order of round 013, §8, the global free order fourteen strengthens the necessary lower bound on its nilpotence exponent to \(b_a\ge15\) in the still putative quadratic all-curvilinear branch; under (23) arbitrarily high orders contradict any such fixed level. Indeed the pullbacks of the globally generated multiplier-ideal sections vanish on the free jet by the same negative-degree first-coefficient test, whereas the generic ideal contains the \(b_a\)-th maximal-ideal power. This supplies no unconditional statement about mass or generic Lelong numbers. Intrinsic higher Picard rank, non-nef saturated normal span and other local Artin types remain outside the new motion theorem.

The arbitrary-dimensional original problem requires ordinary rational polyhedral domains for the actual effective nef and effective movable cones of the faithful numerical actions, absolutely and for all projective surjective klt Calabi–Yau pairs. It also requires both unmarked finiteness conclusions over the base. The definition/representation and descent bridges in the original specifications, including non-\(\mathbf Q\)-factorial Cartier spaces, nonconnected fibers and the rational hull versus actual effective cones, remain part of that mission. The component proved here provides none of the missing general group covers, ordinary domains or finite counts. [Z. Li, *On the relative Morrison–Kawamata cone conjecture (II)*, 2023 v1, Conjecture 1.1](https://arxiv.org/html/2309.04673v1)

## 9. Inputs and exact checks

Inputs were the repository instructions, runtime and line prompts, the original mission and exact definitions with their referenced hashes, the obstacle-only packet, the round 014 dispatch, and the independent line's own journal and bearing rounds 012–013. The first, exact-definition, precision and obstacle SHA-256 values respectively are f1aa7ca43bcff65f02bd5f0e99c78278f6b5720cbec4d56e9c182e51444da16c, 3728e0bb32149dcf7022275a00ff2606f238c2dd5c84a79def5e596ae3a7b299, e2c46e5b098ade7c41f9c25a73c75556ec57fd634d7da86f4e39354071a53953, and 4154d955f2d9199181ab9b47af71d64bfbf1d8da17101a56a5587d0a28c6eb16. The dispatch SHA-256 is 0117cf55a8a18b076338bc58d50c319ab21856c10efb34a4cea5d7f901f6dbd3. The independent I13 text and companion have SHA-256 a8ae2e4fb3358beb230609a4793eb799830858b97075bf6cf24cbfbe17c9faed and d264738263460709c6effd0df0d0063a865fed4d284367335f9be8948644fce5. I12 has SHA-256 9b78278903864cc6228a4758161495dd8433ff980fe2a15ec62490d0983791b2. The journal prefix has 38,904 bytes and SHA-256 0e9a5e5d7b1ad9f2668855ae806d2995f27896283b0dce7fb2a5affdcb5852dd. Procedural filename discovery also displayed the opening twenty lines of the independent I01 record, which were not used in the proof. The full packet, informed/Boss proofs, canonical solution packets, registry and credentials were not read. The stated new results are independent-line candidates. Main alone handles freezing and publication.

The companion reconstructs the actual inverse series through order five, checks each Laurent coefficient of (9), the rational moment constants through index 79, all fixed-weight and curve-table expressions at every permissible \(s\) through \(D=240\), the shortened cluster and odd endpoint arithmetic through \(D=240\), and the fifteenth primitive curve formula through \(D=399\). Formulas (9)–(29) give the general proofs. [Exact Python/SymPy checks](round014-check.py)

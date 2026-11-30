# Round 025 · The two degree-two alternatives and the primitive residue in degree twelve

The full arbitrary-dimensional absolute and relative Morrison–Kawamata conjecture A+B+C remains **open**. This independent author candidate concerns the first remaining quadratic continuation problem on a punctured K3.

Let \(S\) be a smooth projective complex K3 of self-intersection zero in a smooth projective fourfold \(X\) with \(K_X\simeq\mathcal O_X\). Suppose the saturated span of the global sections in \(N_{S/X}\) is the ample generator \(A\) of \({\rm Pic}(S)=\mathbb Z A\), and \(n=A^2\ge4\). The zero scheme \(P\) of the inclusion \(A\to N_{S/X}\) is a finite planar complete intersection locally and has total length \(n\). Set \(U=S\setminus P_{\rm red}\). Start at a first failed regular quadratic and use the specified global free image through order ten provided by the independent I24 candidate. A **charged** point has nonzero initial quadratic residue \(\bar b_p\) in its local Artin ring.

**Degree twelve.** If the actual eleventh free obstruction is nonzero, its complete annihilator scheme lies on a single integral \(C\in|A|\). Both the reduced members of \(|2A|\) and the doubled primitive member are excluded as the degree-two outcome of the fixed-functional Serre construction. Moreover there is an initially charged **noncurvilinear** point \(p\) with nonzero eleventh component and
\[
                    20\delta(C,p)\ \ge\ 7\,\ell(\mathcal O_{P,p})+2.       \tag{1}
\]
Section 4 gives a stronger simultaneous inequality. Section 5 specifies the local polynomial identities and the unique global principal part that the full obstruction would have to realize on that very curve.

Consequently the specified image actually extends compatibly and uniquely through free order eleven whenever every initially charged factor is curvilinear, even with arbitrary uncharged lci companions. More generally it extends if every primitive curve, at all initially charged noncurvilinear points it contains, satisfies \(20\delta(C,p)<7\ell(\mathcal O_{P,p})+2\). For example it suffices that such germs are smooth or nodal. In these cases \(b_p^{10}\in I_p^9\) at every point. The unrestricted primitive case remains open.

**Failure of uniform interpolation.** A degree-26 Picard-one K3 admits a mixed lci \(P\) of length 26 on a primitive rational curve for which \(12A\) already fails to separate \(V(I_P^8)\). Its trace has length 299 and degree-twelve sections on the curve have dimension 299, but the trace evaluation has a one-dimensional cokernel. The example admits local quadratic chart data through ten at every puncture and a nonzero eleventh top at the charged length-nine point. That local top is transverse to the curve. The global relation on the larger comparison scheme has nonzero tangential terms at the normalized nodes. The actual deformation cannot realize it. The surface example and the conditional embedded theorems have these distinct conclusions.

## 1. Input from the specified lower image

Adjunction, the determinant with \(A\to N_{S/X}\), and \(c_2(N_{S/X})[S]=0\) give \(0\to A\to N_{S/X}\to I_P A^{-1}\to0\) and \(\ell P=n\). A regular mapped jet permits changes in both the surface base and the transverse parameter. At a first regular quadratic failure its local determinant residues form a class in \(H^1(I_PA^{-3})=H^0(P,A^{-3}|_P)\), whose restriction still yields the free quadratic image on \(U\). Negative-line \(H^1\) vanishing on \(S\) and localization inject the obstruction for the specified free tenth into \(\bigoplus_p H^2_p(S,A^{-12})\). Write its components as \(\Psi_p\). The tuple annihilates \(H^0(S,12A)\) by Serre duality. Its vanishing gives an actual lift over the whole \(U\), unique as an embedded image since \(H^0(U,A^{-12})=0\).

Use local line and volume frames, \(R=\widehat{\mathcal O}_{S,p}\), \(I=(f,g)\), \(N_p=\ell(R/I)\), and \(D_R=H^2_{\mathfrak m}(R)\). The moving-source inverse-overlap calculation on a common ambient chart, after a determinant-one shear \(h=f+\lambda g\), gives
\[
 I^9\Psi_p=0,\qquad
 h^8\Psi_p=\gamma\left[\frac{b^{10}}{h g^9}\right],
 \qquad \gamma=\frac{20!}{10!\,11!}=16796 .                               \tag{2}
\]
It uses the actual tenth image, whose preceding moments give \(b^j\in I^{j-1}\) for \(2\le j\le9\). These tests are independent of the representative of \(\bar b\), by binomial expansion. The charts use their ambient surface coordinates as the moving source base. The top projection in (2) leaves all lower contributions to \(\Psi_p\) in place. If the new order exists, varying the shear in (2) forces \(b^{10}\in I^9\) by polynomial interpolation in \({\rm gr}_I R=(R/I)[F,G]\). [Own I13, §§1–2](round013.md) · [Own I14, §1](round014.md) · [Own I24, §§1–4](round024.md)

Let \(M_p=R\Psi_p\), \(l=\sum\ell M_p\), \(T_p=\ell(I^8M_p)\), \(\tau_p=\ell(\bar b_p(R/I))\), and denote sums by \(T,\tau\). Each nonzero \(M_p\) identifies with the cyclic algebra \(R/{\rm Ann}\Psi_p\) with perfect pairing induced by \(\Psi_p(uv)\). The moment and the generic-slice lemma of I24 give
\[
 T_p\le\tau_p-\mathbf 1_{\{9\tau_p>N_p\}},\qquad
 2\tau_p\le N_p.                                                            \tag{3}
\]
In fact writing \(b^9\) in the eighth power of any sheared pair in (2) puts the top inside \(\bar b D_R[I]\). If a coefficient of \(b^9\) in that power is a unit, on a generic one-dimensional slice \(b^9=u g^8,\ b^8=v g^7\) with \(u\) a unit. Cancellation yields \(g=bt,\ b=u t^8,\ g=u t^9\) there and \(\tau_p=N_p/9\). In the strict branch every coefficient belongs to the maximal ideal and the principal top ideal loses at least one dimension. Square zero of \(\bar b\) gives the other bound. In particular \(T\le\tau-1\) if \(9\tau>n\).

For nonnegative \(h+j=8\), multiply \(I^jM_p\) by the \(h+1\) generating monomials of \(I^h\). The joint kernel lies in \(M_p[I^h]\), of length \(\ell(M_p/I^hM_p)\) by perfect pairing. If a local curve equation \(d\) kills \(\Psi_p\), this gives, for \(B=R/(d), J=IB\),
\[
 \ell M_p\le\ell(B/J^j)+\ell(B/J^h)+(h+1)T_p.                            \tag{4}
\]
Before obtaining the curve use \(B=R\) and \(\ell(R/I^k)=N_p\binom{k+1}{2}\). The split \(4+4\) gives \(l\le20n+5T\le45n/2\).

For a nonzero tuple, the union \(Z\) of these exact cyclic quotients has a dual generator at every point. It is locally a complete intersection, since a planar Artin Gorenstein quotient has last free resolution rank one and hence two ideal generators. The Ext sequence for \(I_Z(12A)\subset\mathcal O_S(12A)\) lifts the specified generators to \(0\to\mathcal O_S\to E\to I_Z(12A)\to0\) because of the global annihilation. Locally each lift is a unit multiple of the Koszul class, so \(E\) is a bundle. Riemann–Roch gives \(\chi(E(-6A))=4+36n-l>0\), and this twist is self-dual. Saturate a nonzero section to a line \(\mathcal O((12-t)A)\subset E\), with \(t\le6\). Its composite gives a nonzero section of \(I_Z(tA)\), hence a curve \(D\) through the whole \(Z\) and \(t\ge1\). Comparing the second Chern classes with the rank-one torsion-free quotient \(I_W(tA)\) gives
\[
                   l=t(12-t)n+\ell W.                                     \tag{5}
\]
The bound \(l<27n\) leaves \(t=1,2\). These are alternatives for the saturated subline in (5). A scheme lying on a primitive \(C\) of course also lies on many larger divisors. [Own I14, §4, fixed functional](round014.md) · [Knutsen, Proposition 3.1 and Lemma 3.6](https://arxiv.org/pdf/math/0008169)

An initially uncharged point may contribute a new nonzero \(\Psi_p\). Locally a vanishing quadratic residue permits a regular representative of the specified quadratic. Continue as long as its given free restrictions are regular. At the first later local departure of order \(k\ge3\) the curved overlap for that new regular baseline gives \(I^{\lfloor10/(k-1)\rfloor-1}M_p=0\) when that exponent is nonnegative. If the previous tenth is regular locally a further regular local trial exists, giving zero. Thus \(I^4M_p=0\) in all uncharged cases, and the split \(2+2\) gives \(\ell M_p\le6N_p\). I17 also excludes every initially charged local factor of length at most six at a quadratic first failure, with arbitrary lci companions. Hence the case under study requires even \(n\ge8\). For entirely curvilinear \(P\) the desired eleventh was already included in I14; the proof below of the mixed case assumes at least one noncurvilinear factor. [Own I14, §§1,5](round014.md) · [Own I17, §3, classification through length six](round017.md)

## 2. Reduced divisors in the double class

We first give a length estimate on a curve, valid even on a locally nonreduced Cartier divisor. For the one-dimensional Cohen–Macaulay ring \(B=R/(d)\) take a generic combination \(a\in I\) regular on \(B\), \(e=\ell(B/aB)\), \(L=\ell(B/J)\). The fractional \(B\)-module \(V=J/a\) contains 1, so \(V^k\supset V\). Multiplication by \(a^k\) gives
\[
 \ell(B/J^k)=ke-\ell(V^k/B)\le(k-1)e+L,\qquad k\ge1.                     \tag{6}
\]
Indeed \(\ell(V/B)=e-L\) and \(V^k\subset a^{-k}B\). At points outside the divisor all trace lengths and \(e,L\) are zero. Always \(L\le N_p\).

Suppose first that \(D\in|2A|\) is reduced. For each proper base point \(p\) resolve the local pencil generated by \(f,g\) by successively blowing up its base points, including infinitely near points. Write \(r_i\ge1\) for the order of the residual pencil at each center, and \(m_i\) for the multiplicity of the strict transform of \(D\) there, including zero. Then
\[
             \sum_i r_i^2=n,\qquad E_D:=\sum_{p}e_p=\sum_i r_i m_i.         \tag{7}
\]
To verify the first identity, at a center choose two generic independent combinations of the local pencil, both of minimal order \(r_i\). Their strict transforms generate the residual ideal after factoring the common exceptional power. The intersection drops by \(r_i^2\), by \(E_{\rm exc}^2=-1\) and orthogonality of pullbacks to the exceptional curve. The remaining intersections are precisely the residual base points. The nonnegative sum of the residual colengths strictly decreases, proving termination and the equality. For the second formula choose one pencil member of the required order at all the finitely many centers and attaining the minimal branch orders on \(D\). On the final surface its strict transform may also be chosen to avoid the finite set where the transform of \(D\) meets the exceptional fiber, since the residual pencil has no base points. These are finitely many open conditions. Applying the same intersection formula with \(D\) gives (7). This proof works for the formal two-generator germs of the finite scheme, or on algebraic neighborhoods using algebraic generators. [Fulton, *Intersection Theory*, blow-up intersection formula](https://link.springer.com/book/10.1007/978-1-4612-1700-8)

The reduced divisor has at most two irreducible components. On the blown-up surface its strict transform has arithmetic genus at least \(-1\), by normalization and nonnegative local delta invariants. The starting arithmetic genus is \(1+2n\). Adjunction at each blow-up gives
\[
 \sum_i\binom{m_i}{2}\le 2n+2,\qquad
 E_D^2\le n\sum_i m_i^2\le n(4n+4+E_D).                                  \tag{8}
\]
Here \(\sum m_i\le\sum r_i m_i\); all terms use the same centers. This implies \(E_D<17n/6\). Otherwise \(E_D(E_D-n)\ge187n^2/36>4n^2+4n\) for \(n\ge4\). Apply (4) with \(h=1,j=7\) and then (6). One obtains \(l\le 2n+6E_D+2T\le3n+6E_D<20n\). This excludes both the irreducible and the two-component reduced \(t=2\) cases of (5).

## 3. The doubled primitive curve

The remaining member of \(|2A|\) is \(2C\) with \(C\in|A|\) integral and reduced. Write \(c\) for its local equation. All normalization invariants in this section belong to \(C\) itself. At \(p\in C\) set \(B=R/(c)\), \(J=IB\), \(B'\) its normalization, \(e=\ell(B/aB)\) for a generic \(a\in I\) realizing the least \(I\)-order on every branch, and
\[
     L=\ell(B/J),\quad \alpha=N_p-L,\quad
     \delta=\ell(B'/B),\quad \beta=\ell(aB'/J).
\]
The length comparison in \(B'/J\) gives \(e=L+\delta-\beta\). The image of the initial principal residue ideal in \(B/J\) loses at most \(\alpha\), and its subsequent map into \((aB'+bB')/aB'\) loses at most \(\beta\). The ninth power bounds every branch deficit by a ninth of the corresponding \(I\)-order. Hence
\[
              \tau_p\le\alpha+\beta+\lfloor e/9\rfloor.                   \tag{9}
\]
Use \(L=e=\delta=\beta=0,\ \alpha=N_p\) off \(C\). Write \(\alpha,\beta,E,L\) also for the sums when used in global formulas, and \(G=1+n/2-\sum_p\delta_p\ge0\). Then \(L=n-\alpha\), \(E=3n/2+1-G-\alpha-\beta\).

Each noncurvilinear factor contributes \(\alpha_p+\beta_p\ge1\). Indeed if both vanished on \(C\), we would have \(c\in I\subset\mathfrak m^2\), \(J=aB'\). The two generators of \(J\) give at most two for \(B'\) over \(B\). A transverse linear form generates \(\mathfrak m_B B'\) on all branches and its intersection multiplicity on \(C\) equals \(\ell(B'/\mathfrak m_B B')\). This is the multiplicity of \(C\), hence exactly two. Then \(c\notin\mathfrak m I\) and \(J\) is principal, while the endomorphism rings of a principal regular ideal and of \(aB'\) are respectively \(B,B'\). Equality would force a smooth curve germ. Off \(C\) the claim follows from \(\alpha_p=N_p\). Thus \(\alpha+\beta\ge1\) in the mixed or entirely noncurvilinear case. [Own I17, §2](round017.md) · [Own I24, §§3–4](round024.md)

We now estimate the actual ribbon trace. At \(p\in C\) let \(K=(I:c)\), so \(\ell(R/K)=\alpha_p\), by multiplication by \(c\) on \(R/I\). For \(k\ge2\) the exact sequence for multiplication by \(c\) gives
\[
 \begin{split}
 d_k:=\ell(R/(I^k,c^2))
 &=\ell(B/J^k)+\ell(R/((I^k:c)+(c)))\\
 &\le (2k-3)e+2L+k\alpha_p .                                             \tag{10}
 \end{split}
\]
In fact \((I^k:c)\supset I^{k-1}K\). The second length is at most \(\ell(B/J^{k-1})+\ell(J^{k-1}/J^{k-1}KB)\). The last quotient has \(k\) generators over \(B/KB\), of length at most \(\alpha_p\). Formula (6) on the reduced \(C\) bounds the two lengths of ordinary powers. Off \(C\) take the left side to be zero. This is the additional information from the second layer of \(2C\).

Now \(c^2\) annihilates the entire actual class. Use (4) on the ribbon with \(h=2,j=6\), then (10) on its two terms:
\[
 \begin{split}
 l&\le10E+4L+8\alpha+3T\\
  &=19n+10-6\alpha-10\beta-10G+3T.                                      \tag{11}
 \end{split}
\]
If \(9\tau\le n\), the mixed deficit gives \(l\le19n+4+n/3<20n\) for \(n\ge8\). If \(9\tau>n\), use \(T\le\tau-1\) and sum (9). Substitution gives
\[
 l\le \frac{39n}{2}+\frac{22}{3}
       -\frac{10}{3}\alpha-\frac{22}{3}\beta-\frac{31}{3}G
    \le \frac{39n}{2}+4 .                                                  \tag{12}
\]
This is strict against \(20n\) for \(n>8\). At \(n=8\) equality would require \(\alpha=1,\beta=G=0\) and \(T=\tau-1=\alpha+E/9-1\). Here \(E=12\) and \(E/9\) is nonintegral, giving strictness as well. All \(t=2\) outcomes of (5) are now excluded. For the pure-curvilinear case one can instead use its established vanishing for this target. The estimates in (11)–(12) were used in the case with a noncurvilinear factor, where the stated deficit has been proved.

## 4. Which points must contribute to a primitive obstruction

Write \(C=D\in|A|\). It is integral and reduced. The complete actual scheme has \(l=11n+\ell W\). Let \(X_0\) be the set of initially charged **noncurvilinear** points where \(\Psi_p\ne0\), and \(Y_0\) the initially charged curvilinear points where \(\Psi_p\ne0\). Both sets lie on \(C\). Let \(U_0\) be the remaining points, including initially charged points with zero eleventh component. Denote the respective sums of \(N_p\) by \(n_X,n_Y,n_U\). Write \(\delta_X,\delta_Y\) for the sums of the full curve delta invariants there, and \(\alpha_X,\beta_X\) for the sums on \(X_0\). Put \(G_*=1+n/2-\delta_X-\delta_Y\ge0\), and \(\sigma_X=\#\{p\in X_0:9\tau_p>N_p\}\).

* At \(p\in U_0\), \(\ell M_p\le6N_p\), by §1 for initially uncharged points and by its zero length for the others.
* At \(p\in Y_0\), take \(I=(z,w^{N_p})\) and write the initial deficit \(s_p=\tau_p>0\). The ninth power gives \(9s_p\le N_p\). Put \(\epsilon_p=(10s_p-N_p)_+\le s_p\). The actual lower cubic and quartic and the higher weighted reversion estimate of I14 §3 apply on this one puncture for every choice of lower common coefficients. I14 §5, the \(q=10,K=2\) row, bounds its length on this primitive curve by \(8N_p-20s_p+\epsilon_p+4\delta(C,p)\). Specifically its weight is \(e_0=N_p-4s_p\), cutoff \(7e_0+6s_p\), and balanced uncut rank \(16e_0+24s_p+\epsilon_p\). Removing two columns on each side of the pairing subtracts \(2(7e_0+6s_p)-2e_0-4v_{e_0}(c)\). The chain valuation obeys \(v_{e_0}(c)\le e_0+\delta(C,p)\), by the drop in genus over those infinitely near points. No curvilinearity at a different point is needed.
* At \(p\in X_0\), (4) with \(h=1,j=7\), (6), (9) and (3) give
\[
 \ell M_p\le
 \frac{74N_p+56\delta_p-56\alpha_p-38\beta_p}{9}
       -2\mathbf1_{\{9\tau_p>N_p\}} .                                    \tag{13}
\]
Indeed the first bound is \(2L_p+6e_p+2T_p\) and \(e_p=N_p-\alpha_p+\delta_p-\beta_p\).

Put \(S_Y=\sum_{Y_0}s_p,\ \epsilon_Y=\sum_{Y_0}\epsilon_p\). Summing all three types and using \(\delta_Y=1+n/2-G_*-\delta_X\) yields the necessary condition
\[
 \boxed{
20\delta_X\ge9n-36+18n_U-2n_X+56\alpha_X+38\beta_X+
       9(20S_Y-\epsilon_Y)+18\sigma_X+36G_* .\ }                          \tag{14}
\]
If \(X_0\) were empty, the right side would be at least \(9n-36>0\). Otherwise \(\alpha_X+\beta_X\ge\#X_0\) by §3, so (14) implies
\[
 20\delta_X\ge7n_X+9(n-n_X)+38\#X_0-36\ge7n_X+2\#X_0.
\]
This proves (1) at a point with a nonzero actual component. Local delta one also fails (1) at every potentially charged noncurvilinear point, since in this setting \(N_p\ge7\).

The all-charges-curvilinear conclusion through order eleven also has a direct continuation already implicit in I14's next three rows. For this specific subclass one obtains compatible **free order fourteen** even with arbitrary initially uncharged lci companions. At \(q=11,12,13\) (free orders \(q+1\)) these companions are killed by \(I^4,I^5,I^5\), hence cost respectively \(6N_p,9N_p,9N_p\) by the perfect-pairing split. An initially charged curvilinear point has \(N_p\ge(q-1)s_p\) from the preceding actual order. The I14 §5 raw length bounds are \(20n,25n,30n\) respectively, leaving \(t=1\) at \(q=11\) and \(t=1,2\) at \(q=12,13\). With \(S_b=\sum_{\bar b_p\ne0}s_p\ge1\), its primitive upper bounds are \(11n+6,\ 13n+6-23S_b,\ 14n+8-22S_b\), below \((q+1)n\). Its \(t=2\) upper bounds in the last two rows are \(22n+4,\ 24n+8\), below \(2qn\) since \(n\ge q-1\). Those estimates use curve valuations only on the charged curvilinear chains. The other points used only the three stated raw length bounds, valid for arbitrary lci types. The two-component and doubled-primitive estimates in those earlier rows are applied separately to their primitive components with multiplicity as in I14 (20). Each global lift supplies the next power before it is used. In this subclass \(b^{13}\in I^{12}\) everywhere. This continuation is a consequence of the earlier individual rows with their hypotheses made pointwise. The new degree-two argument in §§2–3 is for the unrestricted eleventh test, including initially charged noncurvilinear points. [Own I14, §§3–5](round014.md)

## 5. The top polynomial and globalization on the same primitive curve

This gives more than a numerical condition on the possible \(C\). Put \(A_p=R/I\) and \(\omega_0=[1/(fg)]\), a generator of \(D_R[I]\) over \(A_p\). Write \(P_8(F,G)\in A_p[F,G]_8\) for the degree-eight form of \(b^{10}\) modulo \(I^9\), allowing zero. It is defined because \(b^9\in I^8\) and is independent of the representative using the preceding powers. Only the pure \(g^8\) term of \(P_8\) in the pair \(h=f+\lambda g,g\) survives (2), and \([1/(hg)]=[1/(fg)]\) under the determinant-one change of parameters. Homogeneity and interpolation give the identity in \(D_R[I][X,Y]\)
\[
        (Xf+Yg)^8\Psi_p=\gamma\,P_8(-Y,X)\,\omega_0.                      \tag{15}
\]
In particular \(I^8\Psi_p=0\) exactly when \(b^{10}\in I^9\). A vanishing top leaves the lower rows open. Off a curve containing the whole tuple its local component is zero, so every point with a nonzero polynomial must belong to that curve.

At a point on such a curve, let its equation \(c\) have \(I\)-adic order \(a\le8\), and write \({\rm in}_I(c)=\sum_{i=0}^a u_i F^i G^{a-i}\) with \(u_i\in A_p\). Every one of the following polynomial coefficients must vanish in \(A_p\):
\[
 \left(\sum_{i=0}^a u_i\,\partial_X^i\partial_Y^{a-i}\right)
                         P_8(-Y,X)=0 .                                    \tag{16}
\]
Indeed differentiation of the left side of (15) multiplies \((Xf+Yg)^{8-a}\Psi_p\) by \(c\), up to the nonzero falling factorial. The higher terms of \(c\) land in \(I^9\Psi_p=0\). This includes \(\bar c\,P_8=0\) if \(a=0\). If \(c\) is a minimal generator of \(I\), choose the oriented pair with \(f=c\), rescaling the frames as needed. Equation (16) then says \(P_8\) is a multiple of \(F^8\), equivalently \(b^{10}\in(c^8)+I^9\). For a charged curvilinear point with \(I=(z,w^N)\), \(\epsilon=10s-N>0\), a representative \(b=w^{N-s}u(w)\) gives \(P_8=\bar u^{10}w^{N-\epsilon}G^8\). A smooth curve containing \(P\) locally can itself be used as \(z\) here, and its linear \(F\) condition contradicts this top. All assertions for \(c\) concern the equation actually known to kill \(\Psi\).

For example if a primitive \(C_0\) contains all of \(P\), I24 (15) states directly that its section kills the full actual degree-twelve tuple in the presence of a noncurvilinear factor. Thus every charged curvilinear \(p\) smooth on \(C_0\) already satisfies \(10s_p\le N_p\), including in the presence of other charged noncurvilinear factors. More generally at any reached quadratic target \(q\ge10\), \(c_0^{q-9}\Psi_{q+1}=0\) by the same result since \(c_0^{q-9}\in H^0(I_P^{q-9}((q-9)A))\). In a local frame with \(f=c_0\) a minimal generator, differentiate the degree-\((q-2)\) counterpart of (15) \(q-9\) times in \(X\). The \(X\)-degree of \(P_{q-2}(-Y,X)\) is at most \(q-10\), so
\[
                b^q\in c_0^8 I^{q-10}+I^{q-1}\quad\text{at }p.             \tag{17}
\]
In particular on a smooth such germ \(q s_p\le N_p\) at this target even before a global next free extension has been obtained. Only targets with the preceding actual free order enter (17).

There is also an exact condition on the lower rows. Set \(L_C=\mathcal O_C(12A)\). Its global sections are restrictions from \(S\) since \(H^1(S,11A)=0\). If \(Z\subset C\) is the exact union in §1, a tuple of functionals on \(L_C|_Z\) annihilates the global sections if and only if it is the collection of principal parts of one rational section
\[
 \eta\in{\rm Hom}_C(I_{Z/C}L_C,\omega_C),\qquad
                      \omega_C L_C^{-1}\simeq\mathcal O_C(-11A).           \tag{18}
\]
Such a section is unique for a prescribed tuple. Apply \({\rm Hom}_C(-,\omega_C)\) to \(0\to I_{Z/C}L_C\to L_C\to L_C|_Z\to0\). By curve duality the map from \({\rm Ext}^1(L_C|_Z,\omega_C)\) to \({\rm Ext}^1(L_C,\omega_C)\) is dual to restriction. The preceding kernel in \({\rm Hom}(I_{Z/C}L_C,\omega_C)\) is \(H^0(C,\mathcal O_C(-11A))=0\). Integrality identifies a map in (18) with multiplication by a rational section in the indicated line. In a local trivialization, its value on a test is the sum, over all normalization branches over that point, of the residues of the test times \(\eta\), with the consistent duality orientation. A zero component requires a regular section of \(\omega_C L_C^{-1}\) there, which on singular branches means the dualizing-sheaf condition. At every contributing point these values must give the **actual** \(\Psi_p\) on all tests, including (15) after each top multiplier and every lower coefficient of the prescribed tenth jet. A choice of local coefficients merely satisfying (16) gives no such equality. [Lipman, *Dualizing sheaves, differentials and residues*, residue theorem and §§7–9](https://smf.emath.fr/system/files/filepdf/AS-117.pdf) · [Own I13, §1](round013.md)

For orientation, the long-contact geometry left by the bounds already occurs in an unbounded family of **plane germs**. Take \(k\ge3\), \(I=(xy,x^2-y^{2k})\) of length \(N=2k+2\), and \(c=(x-y)x(x-y^k)\). Here \(c\in\mathfrak m I\), by expanding and substituting \(x^3=x(x^2-y^{2k})+xy^{2k}\). The three smooth branches give pairwise contacts \(1,1,k\), so \(\delta=k+2\). The least branch orders of \(I\) are \(2,2k,k+1\). Hence \(L=N,\ E=3N/2,\ \alpha=0,\ \beta=1\), with \(\delta=1+N/2\). At \(N=64\) these are the curve-length and genus entries of the earlier formal bound. This computes genuine local curve invariants only. The initial charged compatible jets, a global primitive curve with this single singularity, and (18) are further requirements. The separate example below takes place on an actual Picard-one K3.

## 6. A degree-twelve failure on a mixed Picard-one K3

Choose a very general primitively polarized K3 of degree \(26\), genus 14 and Picard group \(\mathbb Z A\). Chen's Theorem 1.2 provides a primitive integral rational curve \(C\) with 14 ordinary nodes. Partially normalize 13 nodes by \(\nu:Y\to C\), leaving one node \(p_0\) on the integral rational arithmetic-genus-one curve \(Y\). Let \(\Delta\) be the divisor of the 26 distinct preimages of the normalized nodes. At the remaining node choose a local surface parameter \(\ell\) transverse to both branches and put \(T_0=(\ell^2)|_C\), a Cartier divisor of length four at \(p_0\). Its ideal on the smooth surface is \((c,\ell^2)\subset\mathfrak m^2\) for an equation of \(C\), giving a noncurvilinear lci. We use \(T_0\) also on \(Y\), where \(\nu\) is an isomorphism near \(p_0\). [Chen, *Rational Curves on K3 Surfaces*, Theorem 1.2](https://arxiv.org/pdf/math/9804075)

Choose a smooth point \(Q\) away from \(\Delta\) so that, for \(D_0=\Delta+T_0+9Q\),
\[
                \nu^*L_C(-8D_0)\simeq\mathcal O_Y.                        \tag{19}
\]
Indeed \(L_C\) has degree 312 and \(\nu^*L_C(-8\Delta-8T_0)\) has degree 72. On the normalization \(\mathbb P^1\) of \(Y\), take the two preimages of its node as \(0,\infty\). Degree-zero lines on \(Y\) are indexed by the nonzero scalar gluing the fibers of the trivial line there. Relative to a fixed smooth point the Abel map from \(Y_{\rm sm}\simeq\mathbb C^*\) to that group is an isomorphism: the ratio \((t-Q)/(t-Q_*)\) has evaluations in ratio \(Q/Q_*\) at \(0,\infty\), up to inversion of the gluing convention. Thus \(Q\mapsto\mathcal O_Y(72Q)\) onto \({\rm Pic}^{72}(Y)\) has 72 distinct preimages of each value, and at most 26 are excluded by \(\Delta\). This proves (19).

Let \(P\) consist of the 13 reduced nodes, the length-four \(T_0\), and the length-nine curvilinear \(9Q\) on the smooth locus of \(C\). Then \(\ell P=13+4+9=26\), and the surface ideals are lci at every point. The trace on \(C\) of \(I_P^8\) is exactly \(\nu_*\mathcal O_Y(-8D_0)\): at a normalized node with branches \(u,v\), \((u,v)^8=(u^8,v^8)\) is the pushforward of vanishing to order eight on both branches. At \(p_0,Q\) use their Cartier ideals. With the twist \(L_C\) this trace ideal is \(\nu_*\mathcal O_Y\) by (19). The trace evaluation therefore has cokernel of **exact dimension one**, as \(h^1(Y,\mathcal O_Y)=1\), \(\nu\) is finite and \(h^1(C,L_C)=0\). The trace quotient has length \(13\cdot15+8\cdot4+8\cdot9=299=h^0(C,L_C)\). Thus even an equality-of-dimensions test misses the failure. Evaluation of \(12A\) on \(V(I_P^8)\) cannot be onto, since it would be onto this closed trace. Any proposed comparison with local ideals \(I_p^8K_p\), \(K_p\subset R\), fails surjectivity here as well. In particular this applies to the direct \(s=9\) version of I24's top-rank comparison.

The failing relation can be distinguished on explicit test functions. Under curve duality it generates \({\rm Hom}(\nu_*\mathcal O_Y(-8D_0)L_C,\omega_C)\), identified by finite duality with \(H^0(Y,\omega_Y)\) using (19). A nonzero differential in this last line has no zero as a section of the invertible dualizing sheaf: in normalization coordinates it is a multiple of \(dt/t\). At either preimage of a normalized node its local scalar relative to a trivialization of \(L_C\) has a pole of order exactly eight. A test equal to the seventh power of a branch coordinate on that branch and zero on its partner gives a nonzero residue. Thus at each of these 13 nodes the relation survives multiplication by \(\mathfrak m^7\). The actual eleventh obstruction at any initially uncharged such point is killed by \(\mathfrak m^4\). At \(Q\) the same comparison differential has pole order 72 on the single branch, and therefore evaluates nontrivially on its 71st tangential power. It factors through \(C\), so multiplication by the surface equation \(c\) kills the relation.

For a direct test of the local deformation data, use \(z=c,w\) at \(Q\), \(f=z,\ g=w^9,\ b=w^8\); at the other punctures take zero quadratic charge and regular linear trials. At \(Q\) choose the normalized \(g\)-side with \(H_g=b\,t^2\) and linear local baseline. On the overlap let \(p=fg\). The reparameterization is \(t=s-(b/p)s^2\); formal inversion gives \(H_f=p(s-t)\) with coefficient
\[
 [t^j]H_f={\rm Cat}_{j-1}\frac{b^{j-1}}{(fg)^{j-2}}
          ={\rm Cat}_{j-1}z^{-(j-2)} w^{10-j},\qquad j\ge2.               \tag{20}
\]
The coefficients belong to \(R_f\) through \(j=10\), giving compatible actual embedded maps on these formal puncture charts through ten. The next difference has class \(16796[1/(z^9w)]\) in \(D_R\). It reads the surface monomial \(z^8\) and its \(z^8\)-multiple is the nonzero simple residue \(16796[1/(zw)]\). This prescribed example has zero components at all other punctures. Its cyclic length is nine and the coefficient does not factor through \(C\). Even allowing arbitrary lower charts with this residue, (2) forces the same nonzero \(z^8\)-projection since \(b^{10}=w^{80}\notin(z,w^{81})\). On a global actual tenth, \(C\) passes through \(P\), and I24 (15) would force \(z\Psi_Q=0\) by the single global section of \(A\). Equivalently the already proved all-charges-curvilinear criterion rules out this initially charged length nine with these uncharged lci companions. Therefore these local jets cannot give the prescribed global punctured tenth at a first regular failure in a fourfold. The comparison relation, the local obstruction and the genuine conditional global conclusion can all be tested separately on this same surface configuration.

## 7. Remaining implication and reproducibility

At unrestricted free order eleven in degree twelve, it remains to exclude or realize one integral primitive curve containing the entire actual functional, a participating noncurvilinear charge satisfying (14), all the local coefficient equations (15)–(16), and the unique global principal-part condition (18) for the actual lower image. The genus/contact family in §5 supplies local geometry. The degree-26 K3 in §6 disproves uniform interpolation and precisely distinguishes its functional from an actual obstruction. Neither gives the outstanding global tuple. The independent unbounded all-curvilinear free-eighteen problem and the actual closure and conductor hypotheses of I15–I16 remain open. A regular quadratic on all of \(S\), general Hilbert smoothness, semiampleness and the cone-domain and finiteness statements require separate arguments. [Fixed mission conventions](../../../../archives/morrison-kawamata-cone/state/formulation_precision.md) · [Li, 2023, Conjecture 1.1](https://arxiv.org/html/2309.04673v1)

The author used the own-line I13 curved moments, I14 fixed-functional and curvilinear estimates, I17 small-length classification and I24 tenth extension and top-rank lemma. The two new degree-two bounds, the primitive mixed-support inequality and local polynomial tests, and the mixed K3 comparison example are proved here. The bounded checker replays the degree-two threshold inequalities, exact monomial ribbon traces, the primitive coefficients, the local curve invariants and the degree-26 trace and inverse series. The separate rational gluing check uses 26 reciprocal marked points and the rational function \(\prod(t-a)^4/(t^{16}(t-1)^{72})\) on the normalization. Its leading gluing coefficients at zero and infinity agree. The geometric K3 existence and the unbounded estimates have their proofs in the text. The current author has performed no nonauthor review. [Checker](round025-bridge-check.py) · [Author replay](round025-certificate.txt)

# Round 030 · The actual normal bundle measures pencil contact and the slope of ordinary-power interpolation

Let a smooth projective complex K3 surface \(S\) of self-intersection zero lie in a smooth projective fourfold \(X\) with trivial canonical bundle. Suppose the saturated span of the global sections of \(N=N_{S/X}\) is the ample generator \(A\) of \({\rm Pic}(S)=\mathbb ZA\), with \(n=A^2\ge4\). The inclusion \(v:A\longrightarrow N\) has planar lci zero scheme \(P\) of length \(n\). Write \(U=S\setminus P_{\rm red}\). The full arbitrary-dimensional absolute and relative Morrison–Kawamata A+B+C mission remains **open**. The following are independent author candidates.

* The divisor \(\pi^*A-E\) of I29 is nef exactly when the **actual normal bundle \(N(2A)\)** is nef. One constant \(\sigma\) is both the threshold of the twisted normal bundle and the asymptotic degree for separation of all ordinary powers of \(I_P\). In every power the upper bound is \(\lfloor r\sigma\rfloor+2\). If \(\sigma>1\), one integral curve computes it and forces failures growing at least linearly in \(r\) in each degree \(r+c\) for fixed \(c\).
* If a section of \(N(2A)\) is nonzero at every point of \(P_{\rm red}\), the specified quadratic has compatible embedded lifts to **every order on \(U\)**. This is a finite test on the original surface. When a primitive equation through \(P\) exists, the same test decides the nefness in both directions. Ambient equations generating the conormal in degree two give a further concrete case, with \(P\) the full base scheme of a primitive pencil.
* For \(I=(x^m,y^m)\) and \(b=x^{m-1}y\), there are actual punctured embedded charts through order \(m+1\) for which **every** ordinary-power test holds and the order-\(m+2\) discrepancy is nonzero. Its exact annihilator is \((x,y^{m^2-m-1})\). The two-chart obstruction explains why testing all the powers does not certify the extension of a specified local embedded image.

## 1. Saturation, curve quotients and infinitely near contact

Adjunction and the self-intersection formula give
\[
             0\longrightarrow A\xrightarrow{v}N
             \longrightarrow I_PA^{-1}\longrightarrow0,\qquad
             \det N\simeq\mathcal O_S,\quad \ell P=n .
                                                                         \tag{1}
\]
Resolve each pencil \(I_p=(f_p,g_p)\) by point blowups \(\pi:\widetilde S\to S\). Let \(I_P\mathcal O_{\widetilde S}=\mathcal O_{\widetilde S}(-E)\). Locally the pulled-back normal vector has entries \((e f',e g')\), where \(e=0\) defines \(E\) and \((f',g')=\mathcal O_{\widetilde S}\). Dividing by \(e\) gives a subbundle. The original map factors by the canonical section of \(\mathcal O(E)\), so the saturated sequence is
\[
 0\longrightarrow \pi^*A(E)\longrightarrow \pi^*N
   \longrightarrow \pi^*A^{-1}(-E)\longrightarrow0.                     \tag{2}
\]
The quotient in (2) is a line bundle. Its sign also follows by taking determinants.

For an integral curve \(C\in|uA|\), write \(\nu:\bar C\to S\) for its normalization composed with inclusion. Define the effective divisor \(D_C\) by \(I_P\mathcal O_{\bar C}=\mathcal O_{\bar C}(-D_C)\) and set \(E_C=\deg D_C\). On each branch this divisor uses the minimum of the two generator orders. A generic pencil member attains all these orders simultaneously at the finitely many branches of each germ. Hence \(E_C\) is the sum over \(p\in P_{\rm red}\cap C\) of \(\ell(\mathcal O_{C,p}/(g))\) for such members. In the total-transform exceptional basis write \(E=\sum_i r_i E_i^{\rm tot}\), and let \(\mu_i(C)\) be the multiplicity of the successive strict transform at each center. Then
\[
              \sum_i r_i^2=n,\qquad E_C=\sum_i r_i\mu_i(C).
                                                                         \tag{3}
\]
Blowing up subtracts the product of multiplicities from the intersection of two curves and the residual intersection is the sum over their infinitely near intersections. Apply this first to two general members of the local pencil and next to one general member and \(C\). On the final resolution the transformed pencil is free and a general member avoids the finite intersections of the strict transform of \(C\) with the exceptional fiber. Equivalently, \(\bar C\) lifts to the resolution by properness and its pullback of \(E\) is \(D_C\). Each exceptional prime \(F\) has \((-E)\cdot F\ge0\), since near its fiber the pullbacks of the two original generators generate \(\mathcal O(-E)\). In the total-transform basis this degree on \(E_i^{\rm str}\) is \(r_i-\sum_{j\ {\rm proximate\ to}\ i}r_j\). Further blowups of a resolved pencil pull back the same invertible ideal. In particular a new contracted curve has degree zero.

On \(\bar C\), (2) gives a positive subline \(A_{\bar C}(D_C)\) of degree \(un+E_C\) and the quotient \(A_{\bar C}^{-1}(-D_C)\) of degree \(-un-E_C\). This is the Harder–Narasimhan filtration. Indeed any line quotient receiving a nonzero map from the subline has degree at least \(un+E_C\). Every other line quotient factors through the displayed quotient and is isomorphic to it. Both statements hold on every finite cover of \(\bar C\), with degrees multiplied by its degree. Thus
\[
            \mu_{\min}(\nu^*N)=-un-E_C,\qquad
            \mu_{\min}(\nu^*N(2A))=un-E_C .                               \tag{4}
\]

For real \(a\ge0\) use the quotient convention for \(p:\mathbb P_S(N)\to S\). Nefness of the real twist \(N((a+1)A)\) means nefness of \(\mathcal O_{\mathbb P(N)}(1)+(a+1)p^*A\). We obtain
\[
 N((a+1)A)\ {\rm nef}
 \quad\Longleftrightarrow\quad a\pi^*A-E\ {\rm nef}
 \quad\Longleftrightarrow\quad E_C\le a\,un\ \text{for every integral }C\in|uA|.
                                                                         \tag{5}
\]
For the middle condition, strict transforms and all exceptional primes have just been checked. For the left condition, a curve in the projective bundle contained in a fiber has positive tautological degree. Any other irreducible curve there normalizes to a finite cover of the normalization of its image curve and defines a quotient line on that cover. Equation (4) tests its least possible degree after the indicated twist. Conversely the displayed quotient in (4) defines a curve in the projective bundle with the required degree. On an exceptional fiber of \(\pi\) the pullback of \(N\) is trivial, even though the saturated subline of (2) can have negative degree there.

Set \(\sigma=\sup_C E_C/(un)\). It belongs to \([1,2]\). For finiteness, \(H^0(I_P(2A))\) has dimension at least \(n+2\). A fixed component would leave at most \(h^0(A)=2+n/2\) sections, so every integral \(C\) can be avoided as a component by some divisor in this system. Restriction of its equation to the branches of \(C\) gives \(E_C\le2un\). If \(\sigma<1\), some \(a<1\) in (5) would give a nef surface divisor of square \(n(a^2-1)<0\), impossible. Thus (5) includes the threshold itself and identifies it intrinsically from \(N\). [Own I13, §4](round013.md) · [Own I29, §§4–5](round029.md)

## 2. An integral curve computing every threshold greater than one

For an integral \(C\in|uA|\), its strict transform is integral of arithmetic genus at least zero. Adjunction at all the centers of (3) gives \(\sum_i\mu_i(\mu_i-1)\le u^2n+2\). Moreover \(\sum_i\mu_i\le E_C\), since each center of the unresolved pencil has \(r_i\ge1\). Cauchy–Schwarz now yields
\[
 E_C^2\le n(u^2n+2+E_C),\qquad
 \frac{E_C}{un}\le \frac1{2u}+
               \sqrt{1+\frac{1/4+2/n}{u^2}} .                            \tag{6}
\]
Given any \(\lambda>1\), a curve with ratio at least \(\lambda\) must satisfy \((\lambda^2-1)u^2-\lambda u\le 2/n\), since \(x^2-nx\) is increasing for \(x\ge un\). Thus only finitely many integral degrees \(u\) and integral contact values can exceed any fixed \(\lambda>1\). If \(\sigma>1\), choose \(1<\lambda<\sigma\). The largest of the ratios attained in this finite numerical range is \(\sigma\). This proves rationality and attainment on an integral curve. The class bound in (6) alone supplies no uniform finite search at \(\lambda=1\).

## 3. Ordinary powers and exact asymptotic degree

For \(r\ge1\) let \(s_r\) be the least positive \(d\) for which \(H^0(S,dA)\) separates \(V(I_P^r)\), equivalently \(H^1(S,I_P^r(dA))=0\). These are ordinary powers. Separability persists as \(d\) increases by multiplying by a section of the base-point-free \(A\) which is a unit on the whole finite scheme. For every \(r\ge1\),
\[
                    s_r\le\lfloor r\sigma\rfloor+2,\qquad
                    \lim_{r\to\infty}s_r/r=\sigma .                      \tag{7}
\]

Here is the upper bound for arbitrary \(d\ge r+2\). A nonzero annihilating functional on \(V(I_P^r)\) gives its own exact local quotient \(M_p=R_p/{\rm Ann}(\Psi_p)\), with perfect multiplication pairing. Set \(l=\sum_p\ell M_p,\ h=\lfloor r/2\rfloor,\ j=\lceil r/2\rceil\). Since \(I^rM=0\), the two sides of the pairing give
\[
 l\le \Big[\binom{h+1}{2}+\binom{j+1}{2}\Big]n,
\]
using the associated graded of each two-generator regular sequence. This is \(h(h+1)n\) for \(r=2h\), and \((h+1)^2n\) for \(r=2h+1\), strictly less than \(d^2n/4\). Lift the prescribed local dual generators to the Serre extension \(0\to\mathcal O_S\to V\to I_Z(dA)\to0\), where \(Z\) is their union. The obstruction to doing so is the given functional on \(H^0(dA)\), which vanishes. At a nonzero component the planar Artin Gorenstein ideal is a complete intersection, and a generator gives a locally free extension. K3 Riemann–Roch applied to \(V(-\lfloor d/2\rfloor A)\) gives positive Euler characteristic. By duality and multiplication by a nonzero section of \(A\) for odd \(d\), this twist has a section. Saturating it, and comparing the second Chern classes with the rank-one torsion-free quotient, gives a Cartier \(D\in|tA|\) through the whole \(Z\), where
\[
                1\le t\le\lceil d/2\rceil,\qquad l\ge t(d-t)n .
\]
This is the fixed-functional argument of I29 §3. It applies to the present arbitrary \(d\ge r+2\). In fact \(t\le h+1\). If \(t\ge h+2\), the permitted range forces \(d\ge2h+3\). On the integer interval through \(\lceil d/2\rceil\) the cost is nondecreasing. It is at least \((h+2)(h+1)n\), strictly above both raw bounds.

On this same possibly nonreduced \(D\), put \(B=R/(c_D), J=IB\) at its support points. Take a general pencil generator \(g\) regular on all associated components, \(e=\ell(B/gB)\). For \(i\ge b=t-1\), \(g^{i-b}J^b\subset J^i\) gives
\[
 \ell(B/J^i)\le(i-b)e+\ell(B/J^b)\le(i-b)e+\binom{b+1}{2}\ell(R/I).
\]
The two sides of the perfect pairing are now bounded by \(\ell(B/J^h)+\ell(B/J^j)\). Summing, using \(h+j=r\), yields
\[
       (d-r-1)tn\le(r-2t+2)(E_D-tn),\qquad E_D=\sum_{C\subset D}m_C E_C .
                                                                         \tag{8}
\]
The additivity includes the multiplicities \(m_C\), by local intersection with \(g\). If \(r=2h+1\), the bound on \(t\) gives \(r-2t+2\ge1\); for \(r=2h\) it gives a nonnegative coefficient. Since \(E_D\le \sigma tn\), (8) requires \(d\le r\sigma+1\). Taking the least integer strictly greater than \(r\sigma+1\) proves the first half of (7). No pushforward formula for powers of the exceptional ideal occurs here. [Own I29, §§2–5](round029.md)

For the lower estimate put \(\Delta(C)=\sum_{p\in P_{\rm red}\cap C}\delta(C,p)\). At these points let \(B=\widehat{\mathcal O}_{C,p}\), \(B^\nu\) its normalization and \(J=I_pB\). A general \(g\) gives \(g^rB\subset J^r\subset g^r B^\nu\). Hence, with \(0\le\beta_{r,p}=\ell(g^rB^\nu/J^r)\le\delta(C,p)\),
\[
                 \ell(B/J^r)=r e_p-\delta(C,p)+\beta_{r,p}.              \tag{9}
\]
Restriction of the whole evaluation to this closed trace factors through \(H^0(C,dA)\). For \(d>u\), adjunction and curve duality give \(h^0(C,dA)=dun-u^2n/2\). Passing to the trace can only decrease cokernel dimension. Consequently
\[
 \begin{split}
 h^1(S,I_P^r(dA))&\ge
 \max\{0,rE_C-dun+u^2n/2-\Delta(C)+\textstyle\sum_p\beta_{r,p}\}\\
 &\ge\max\{0,rE_C-dun-1\}.
 \end{split}                                                             \tag{10}
\]
The final inequality is the arithmetic genus bound \(\Delta(C)\le1+u^2n/2\). The estimate uses every branch in the trace and makes no assumption about the actual jet functional.

The length of \(V(I_P^r)\) is \(nr(r+1)/2\), while \(h^0(rA)=2+nr^2/2\). Thus \(s_r\ge r+1\) for \(nr>4\). For \(\sigma=1\), this and (7)'s upper bound prove the limit and leave only \(r+1,r+2\) as possible values in that range. If \(\sigma>1\), choose a computing curve from §2. Once \(s_r>u\), (10) gives the explicit interval
\[
          \left\lceil\frac{rE_C-1}{un}\right\rceil
                    \le s_r\le\lfloor r\sigma\rfloor+2 .                  \tag{11}
\]
In particular, for each fixed integer \(c\) and all \(r\) with \(r+c>u\),
\[
             h^1(S,I_P^r((r+c)A))
                        \ge \max\{0,r(E_C-un)-c\,un-1\}.
\]
This proves the limit in (7) and its strict converse to the I29 interpolation criterion. Nefness of \(N(2A)\), separation in every \(r\ge1\) and every \(d\ge r+2\), and eventual separation in degrees \(r+c\) for **some fixed** integer \(c\), are equivalent. The general relationship between asymptotic regularity and the nef threshold of an ideal is a classical benchmark. The explicit upper offset, the curve trace lower offset and the identification with this embedded normal bundle are the assertions proved here.

## 4. Tests on normal sections and ambient equations

Taking the determinant with \(v\) in (1) and twisting gives
\[
           0\longrightarrow 3A\longrightarrow N(2A)
                    \longrightarrow I_PA\longrightarrow0.                \tag{12}
\]
The map on global sections is onto because \(H^1(3A)=0\). At every support point \(p\) its right map on fibers \(N(2A)|_p\to(I_P A)\otimes k(p)\) is an isomorphism. In local coordinates it sends two coefficient entries to their combination of a minimal pair of generators for \(I_p\). A change of lift by the left summand has zero value in that fiber because \(v(p)=0\).

If \(s\in H^0(N(2A))\) is nonzero at every support point, its equation \(c=v\wedge s\) defines a primitive \(C_0\in|I_P A|\). At each \(p\), \(c\notin\mathfrak m_p I_p\), so it can be completed to a regular generating pair \((c,f)\) of \(I_p\). Consequently \(P\) is Cartier on \(C_0\), including at singular points. The trace ideal on \(C_0\) is principal, \(E_{C_0}=n\). For every other integral \(C\in|uA|\), the equation of \(C_0\) in \(I_P\) bounds the branch contact by \(C_0\cdot C=un\). This proves \(\sigma=1\) and therefore nefness of \(N(2A)\). Equivalently it is enough that at each of the finitely many \(p\) the evaluation of the global sections of \(N(2A)\) is nonzero. A finite union of proper linear subspaces cannot exhaust the space of sections.

More precisely, if **any** \(C_0\in|I_P A|\) exists, the preceding test decides the issue exactly. Every curve other than \(C_0\) still has ratio at most one. Locally on \(C_0\), \(\ell(B/J)=\ell(R/I_p)\). For a general generator \(g\), \(e_p-\ell(B/J)=\ell(J/gB)\). It vanishes precisely when \(J\) is principal and generated by a nonzerodivisor. This is equivalent to \(c\notin\mathfrak m I_p\). Indeed if \(J\) is principal, lift its generator to \(f\in I_p\). Then \(I_p=(c,f)\) by lifting in \(R/(c)\), and minimality follows because \(I_p\) has height two. Thus
\[
       \sigma= E_{C_0}/n=1+n^{-1}\sum_{p\in P_{\rm red}}\ell(J_p/g_pB_p).
                                                                         \tag{13}
\]
The converse section condition follows by lifting \(c\) in (12). If two independent primitive equations exist, their divisors have no common component by Picard rank one, meet in length \(n\), and their common zero scheme contains the length-\(n\) scheme \(P\). It is exactly \(P\), including its nilpotents. These equations generate \(I_P\) locally at every support point. In particular \(h^0(I_P A)=2\) in this case, from the twisted Koszul sequence. Formula (13) also treats a single primitive equation and its non-Cartier contacts.

Suppose there is a line bundle \(H\) on \(X\) restricting to \(A\). Differentials along \(S\) of sections of \(I_{S/X}(2H)\) give sections of \(N^\vee(2A)\simeq N(2A)\) by the actual trivial determinant. Nonzero evaluation at each \(p\) suffices by (12). If these sections generate \(N^\vee(2A)\) on \(S\), their images generate \(I_P A\). Since \(I_p/\mathfrak m_p I_p\) has dimension two at every support point, there are at least two independent primitive equations, so \(P\) is the primitive complete intersection just proved. In that case \(s_r=r+2\) for every \(r\ge1\). Its ordinary-power resolution twisted by \(d=r+1\) has left term \(\mathcal O_S^r\) and middle term \(A^{\oplus(r+1)}\), hence \(h^1(I_P^r((r+1)A))=r\).

For example these conormal sections generate if \(H\) embeds \(X\) in projective space and the ideal of \(S\) there is generated along \(S\) by quadrics and linear forms. Multiply each linear equation by a linear form nonzero at the point in question. The resulting differentials span the ambient conormal after twisting, and the natural conormal map onto \(N_{S/X}^\vee(2A)\) is surjective. In particular when \(H|_S=A\) embeds \(S\) by its complete linear series in its span and \(n\ge8\), Saint-Donat's quadrics theorem for this Picard-one K3 supplies the hypothesis in the span. Its linear equations handle the complement. One may equally check the actual equations or just their fiber values, with no projective-model theorem. These are additional positivity hypotheses on an embedding. The general fourfold assumptions alone have not supplied them. [Own I11, Saint-Donat's Theorem 7.2](round011.md) · [Own I29, §5, primitive complete-intersection resolution](round029.md)

## 5. Consequences for the specified punctured embedded image

At a first failed regular quadratic, a free quadratic exists on \(U\). For every actually reached order \(q\ge2\) its obstruction to the next embedded image has supported tuple \(\Psi_{q+1}\) annihilating \(H^0((q+2)A)\). The moving-surface-coordinate inverse-overlap computation gives \(I_P^{q-1}\Psi_{q+1}=0\), including \(q=2,3\). Thus (7) supplies the next actual lift whenever
\[
                (q-1)(\sigma-1)<2.                                        \tag{14}
\]
Indeed \(q+2>(q-1)\sigma+1\) and \(d=q+2\ge(q-1)+2\); interpolation on that power kills the given tuple. Localization and \(H^1(S,-(q+2)A)=0\) give a compatible successor, unique as an embedded image because \(H^0(U,-(q+2)A)=0\). For \(\sigma=1\) induction proves every free order for the specified quadratic, including the normal-section and ambient-equation cases of §4. This argument does not turn a nonzero comparison cokernel from (10) into a free failure. Such a cokernel can contain functionals the actual overlaps never realize. [Own I13, §§1–2](round013.md) · [Own I29, §1](round029.md)

At the first unrestricted target after I29, \(q=12\), a new ambient sufficient test is nefness of the rational twist \(N((49/20)A)\) **on the normalizations of all integral primitive curves**. Indeed by (4) this means \(E_C\le29n/20\) for those curves. A first failed regular quadratic has \(\tau_\Sigma=\sum_p\ell(\bar b_p\mathcal O_{P,p})>0\). The I29 full-tuple reduction leaves only the following possible degrees of the least normal quotient after twisting by \(2A\):
\[
 \begin{array}{c|c}
 \text{full Cartier carrier}& \mu_{\min}(\nu^*N(2A))\\ \hline
 C & [-n/2,\ -9n/20-\tau_\Sigma/20]\\
 2C& [-n/2,\ -16n/35-3\tau_\Sigma/70].
 \end{array}                                                             \tag{15}
\]
The table uses \(E_C\le3n/2\) in the noncurvilinear case. In the all-curvilinear case I14 already pays this order. Since \(51/35>29/20\), the stated primitive-curve test excludes both carriers. Under the test the specified image lifts through free thirteen and the sheared top gives \(b^{12}\in I^{11}\). The unrestricted earliest remaining obstruction is the actual one in these intervals. For \(D=C,2C\) it would have to give a single section in \({\rm Hom}_D(I_{Z/D}(14A),\omega_D)\), with its exact local annihilators. At a reduced germ all branch conductor and gluing residues must equal the given tuple. On \(2C\) both the reduced test lift \(\tilde u\) and the transverse test \(c\tilde u\) are required in the Weierstrass trace modulo \(c^2\). These tests all concern the same local functional under each pencil direction. Formula (15) alone neither supplies those equations nor proves their incompatibility. [Own I29, §§3,6](round029.md)

### A bundle model separating the ambient positivity premise

Take a smooth Picard-one quartic \(S\subset\mathbb P^3\). Select a point \(p\) where its tangent plane cuts a curve \(C_0\) of multiplicity two. Such a point exists. Otherwise the second fundamental form would vanish everywhere, the Gauss map would have identically zero differential in characteristic zero and hence would be constant. All tangent planes would be the same, forcing the surface into that plane. Picard rank one makes every plane section integral. Let \(P\) be \(p\) and three other distinct smooth points of \(C_0\). Its four reduced pencil ideals each resolve by one blowup. Their contact with \(C_0\) is \(2+1+1+1=5\). Every other integral curve of class \(uA\) has contact at most \(4u\), by intersection with \(C_0\). Thus \(\sigma=5/4\) exactly.

This \(P\) is the zero scheme of a saturated positive line in an actual rank-two bundle \(M\) with \(\det M=\mathcal O_S,\ c_2(M)=0\). To construct it, the map
\[
 {\rm Ext}^1(I_P(-2A),\mathcal O_S)\longrightarrow
 {\rm Ext}^2(\mathcal O_P(-2A),\mathcal O_S)
\]
is onto since \(H^2(2A)=0\). Lift a generator at each of the four points. The local Koszul extensions are free, so the middle term of the resulting extension is a vector bundle. Twist by \(A\) to get \(0\to A\to M\to I_PA^{-1}\to0\). Equation (1)'s determinant, second Chern class and global-span properties all hold. The zero section in \({\rm Tot}(M)\) realizes \(M\) as the normal bundle in a smooth fourfold with trivial canonical bundle. The total space is nonproper. The projective bundle of lines in \(\mathcal O_S\oplus M\) provides a smooth projective compactification with the same normal bundle; its canonical bundle has degree \(-3\) on a line in a projective-plane fiber. On the normalized \(C_0\), \(M(2A)\) has quotient degree \(-1\). This refutes automatic nefness from the sequence and Chern data, or even from a smooth nonproper trivial-canonical ambient space. An embedding with **both** projectivity and trivial canonical bundle and this normal data has not been constructed.

## 6. All powers on actual incompatible punctured charts

For an integer \(m\ge2\) work on the punctured formal surface \(R=\mathbb C[[x,y]]\) in a smooth fourfold chart with transverse coordinates \(U_1,U_2\). Use \(I=(x^m,y^m)\), \(b=x^{m-1}y\notin I\). For \(j=hm+k,\ 0\le k<m\),
\[
 {\rm ord}_I(b^j)=\lfloor j(m-1)/m\rfloor+\lfloor j/m\rfloor
 =\begin{cases}j& k=0,\\ j-1&k>0.\end{cases}
\]
Thus every power test holds. Use the actual graph on \(D(x)\)
\[
              U_1=x^m t,\qquad U_2=y^m t+x^{-1}y\,t^2.
\]
The quadratic determinant with \((x^m,y^m)\) is \(b\). On \(D(y)\) prescribe the graph with \(U_2=y^m s\). On the common open \(s=t+\lambda t^2\), where \(\lambda=x^{-1}y^{1-m}\). The inverse coefficient in \(U_1\) is
\[
      [s^j]U_1=(-1)^{j-1}{\rm Cat}_{j-1}\,
                       x^{m-j+1}y^{-(m-1)(j-1)},\qquad
             {\rm Cat}_k=\frac1{k+1}\binom{2k}{k}.
\]
It is regular on \(D(y)\) through degree \(m+1\). These are compatible embedded charts there to that order, including all coefficients. At degree \(m+2\) the first-coordinate discrepancy must be multiplied by \(\pm y^m\) to take the normal determinant. The full obstructing surface class is
\[
        \Psi_{m+2}=\pm{\rm Cat}_{m+1}
                 [1/(x\,y^{m^2-m-1})]\in R_{xy}/(R_x+R_y).               \tag{16}
\]
The two exponents are positive, so this is nonzero. Multiplication on its Laurent monomial gives exact annihilator \((x,y^{m^2-m-1})\). The new top power has passed and the lower coefficient of the actual charts prevents extension. On choosing even \(m\ge4\), these are precisely ideals in the square-colength nef subclass of I29 whenever \(n=m^2\) and \(P\) is concentrated at that point. Therefore the specified global projective branch in that subclass cannot restrict to these local charts through \(m+1\). Formula (16) gives an example on a smooth local fourfold, and does not claim a global projective realization or a compatible infinite nonregular image.

For the fourfold question, existence of compatible embedded punctured images at all orders, regular extension of a formal map over \(P\), and existence of the requisite projective Hilbert motion are separate steps. The present argument establishes the first under (5) with \(a=1\). It establishes no general regularity at the punctures, semiampleness, or cone-domain or finiteness conclusion.

The checker verifies direct inverse coefficients, their first polar classes and annihilating monomials, a satellite pencil with all exceptional degrees, singular-curve ordinary traces, and the finite numerical inequalities supporting the uniform arguments. The mathematical inputs beyond the fixed mission and obstacle packet were restricted to the independent line. A path locator displayed filenames outside that line. No other line's mathematical file was opened. [Exact checker](round030-bridge-check.py) · [Exact output](round030-certificate.txt)

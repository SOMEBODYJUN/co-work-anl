# Round 029 · The twelfth punctured lift and interpolation on resolved pencils

Let \(S\) be a smooth projective complex K3 surface of self-intersection zero in a smooth projective fourfold \(X\) with \(K_X\simeq\mathcal O_X\). Suppose the saturated span in \(N_{S/X}\) of its global sections is the ample generator \(A\) of \({\rm Pic}(S)=\mathbb Z A\), and put \(n=A^2\ge4\). The zero scheme \(P\) of \(A\hookrightarrow N_{S/X}\) is locally a planar complete intersection of total length \(n\). Write \(U=S\setminus P_{\rm red}\).

**Twelfth lift.** At a first failed regular quadratic, the specified free eleventh image of I28 extends compatibly and uniquely as an embedded image through order twelve on \(U\), for every such \(P\). Consequently \(b^{11}\in I^{10}\) at every puncture, for every representative of the initial quadratic determinant residue. The proof excludes the full degree-thirteen functional on all possible Cartier carriers, including a doubled primitive curve.

**All-order interpolation under a contact condition.** More generally, let \(P\) be any length-\(n\) finite planar lci on this polarized K3. Resolve its local pencils by successive point blowups \(\pi:\widetilde S\to S\) and write \(I_P\mathcal O_{\widetilde S}=\mathcal O_{\widetilde S}(-E)\). If \(\pi^*A-E\) is nef, then
\[
           H^1(S,I_P^r(dA))=0\qquad(r\ge0,\ d\ge r+2).                  \tag{1}
\]
These are ordinary ideal powers. Under this additional hypothesis the specified quadratic image has compatible embedded free lifts to every order on \(U\). The nefness hypothesis holds, in particular, for a single puncture of order \(m\) and colength \(m^2=n\) for every even \(m\ge4\). Section 5 proves the nefness and gives a sharp example at \(d=r+1\).

The arbitrary-dimensional absolute and relative Morrison–Kawamata A+B+C mission remains **open**. Both assertions above are independent author candidates.

## 1. The complete obstruction and its local comparison schemes

Adjunction and the second Chern class give \(0\to A\to N_{S/X}\to I_P A^{-1}\to0\) and \(\ell P=n\). A free image through order \(q\) is the embedded transverse image of the jet on \(U\), with source base and parameter changes allowed. The next obstruction in \(H^1(U,A^{-(q+2)})\) injects by localization into the tuple \((\Psi_p)\) of local surface-cohomology classes at \(P_{\rm red}\), since \(H^1(S,-(q+2)A)=0\). The tuple annihilates \(H^0(S,(q+2)A)\) by surface duality. Its vanishing gives the lift, unique as an image since \(H^0(U,-(q+2)A)=0\). All projections below are multiplications of this same tuple. [Own I13, §§1–2](round013.md) · [Own I28, §§1–3](round028.md)

At a puncture take \(R=\mathbb C[[x,y]]\), an ordered generating pair \(I=(g,f)\), \(N=\ell(R/I)\), and \(D_R=H^2_{\mathfrak m}(R)\). Fix the moving surface coordinates of one ambient chart, the linear first-order baseline, and line and determinant frames in the I28 orientation. Let \(b\in R\) be the common quadratic coefficient, and \(C_3\in R_f\) the cubic of that actual chart. Write \(\tau=\ell(\bar b(R/I))\), \(M=R\Psi\), \(K={\rm Ann}_R\Psi\). At a zero component \(K=R\). At every reached \(q\ge4\), put \(k=q-3\). The preceding powers \(b^j\in I^{j-1}\) for \(2\le j\le q-1\), the top moment, and the two-row lattice estimate give
\[
 I^{q-1}M=0,\qquad I^{q-2}M\subset \bar b D_R[I],\qquad
 \rho(h):=\ell(Rh^k\Psi)\le {2(N-\tau)\over q-2}                        \tag{2}
\]
for every pencil direction \(h\) in a generating pair. The right-hand bound uses the true cubic on a doubled pencil, including its common regular freedom. It applies when the initial residue vanishes as well. Write \(Z_p=\operatorname{Spec}(R/K)\) for every nonzero component and \(Z=\coprod Z_p\). The identity \(M\simeq R/K\) makes \(\ell Z=\sum_p\ell M_p\).

In the target \(q=11\), \(d=q+2=13\), \(k=8\). A direction \(g\) has the exact scheme
\[
 (K:g^8)=(g^2,f^{10}):
       \bigl(g f C_3 b^9+\tfrac15 b^{11}\bigr),\qquad
                      9\rho(g)\le 2(N-\tau).                              \tag{3}
\]
Indeed the doubled-slice numerator, up to a nonzero scalar, is \(gC_3(b/f)^9+\tfrac15 f(b/f)^{11}\pmod{g^2}\). The actual cubic split gives \(f C_3\in R\). Clearing \(f^{10}\) and applying the fraction test \([u/(g^2 f^{10})]=0\) exactly for \(u\in(g^2,f^{10})\) proves (3). For any finite list of directions put
\[
 J_{\rm cmp}=I^{10}+\sum_i h_i^8(K:h_i^8)\ \subset K.
\]
Nine distinct pencil directions recover \(\bigcap_i(K:h_i^8)=(K:I^8)\) by polarization. At the next level the rotated degree-nine initial form of \(b^{11}\) modulo \(I^{10}\) gives \((Xf+Yg)^9\Psi\), up to the framed simple fraction and Catalan factor \(58786\), by the sheared top moment. In particular \(I^9M=0\) exactly when \(b^{11}\in I^{10}\). Each colon in (3) uses the coefficients of the given charts in that direction. The comparison can be larger than \(Z\). The length argument uses \(Z\) itself. [Own I13, (11)–(13)](round013.md) · [Own I25, (15)–(16)](round025.md) · [Own I27, (1), (5)–(6)](round027.md) · [Own I28, (3)–(9)](round028.md)

Initially uncharged points can have nonzero lower rows in \(\Psi_{12}\). At such a point continue a regular local representative of the specified image while possible. A common determinant correction in \(I\) can be solved by a regular correction of its two normal coordinates. If the first departure occurs in degree \(j\), the curved-baseline moment gives \(I^{\lfloor11/(j-1)\rfloor-1}M=0\). If the eleventh image is still regular there, a regular local twelfth trial gives zero. The resulting full local bounds are

| First local departure \(j\) | Annihilating power | Upper bound for \(\ell M\) |
|---|---:|---:|
| \(3\) | \(I^4\) | \(6N\) |
| \(4\) | \(I^2\) | \(2N\) |
| \(5,6\) | \(I\) | \(N\) |
| \(7,\ldots,11\), or regular through eleven | \(R\) | \(0\) |

For \(I^aM=0\), split \(a=h+j'\) and use the perfect pairing on \(R/K\) to bound \(\ell M\) by \(\ell(R/I^h)+\ell(R/I^{j'})\). Here \(\ell(R/I^j)=\binom{j+1}{2}N\) by the regular-sequence associated graded ring. The global estimates may use (2) simultaneously at every puncture, retaining all these possible later departures. [Own I13, §§2,5](round013.md) · [Own I14, §1](round014.md)

## 2. Several directions on one Cartier curve

Suppose an effective Cartier divisor \(D\in|tA|\) contains \(Z\) scheme-theoretically. At a point on \(D\) take \(B=R/(c_D)\), \(J=IB\), and \(g\) a generic combination of a generating pair, regular on \(B\); complete it to \((g,f)\). Put \(e=\ell(B/gB)\). Off \(D\) take \(B=0,e=0\). There are infinitely many choices since \(I\) is primary. Write \(E_D=\sum_{p\in P_{\rm red}} e_p\). Here \(D\) can be reducible or nonreduced.

For each \(0\le s\le k=q-3\) and choices of \(s+1\) general directions \(h_i\) at this point,
\[
 \ell M\ \le\ (k-s)e+\ell(B/J^s)+\sum_{i=0}^s\rho(h_i)
 \ \le\ (k-s)e+\binom{s+1}{2}N+
                {2(s+1)(N-\tau)\over q-2}.                                \tag{4}
\]
For \(s=0\) the middle trace length is zero. To prove this, put \(H=(h_0^k,\ldots,h_s^k)B\). The quotient \(M/HM\) is a quotient of \(B/H\) since \(c_D\in K\), and \(HM=\sum R h_i^k\Psi\). It remains to construct directions satisfying the trace inequality on that very \(B\).

Choose distinct scalars \(a_0=0,a_1,\ldots,a_s\), set \(h_i=g+\lambda a_i f\) and vary \(\lambda\). For \(\lambda\ne0\), invert the scalar Vandermonde on the columns indexed by \(j=0,\ldots,s\) of the binomial expansion of \(h_i^k\) and divide its \(j\)-th new row by \(\lambda^j\). After rescaling, the \(j\)-th generator is a polynomial in \(\lambda\) with value \(g^{k-j}f^j\) at zero. Terms of exponent \(b>s\) carry \(\lambda^{b-j}\). Since the first direction is \(g\), its power \(g^k\) belongs to both the general and special ideals. Work in the fixed finite-dimensional vector space \(B/(g^k)\). Multiplication by the resulting generators from \(s+1\) copies of that space has a matrix polynomial in \(\lambda\). A nonzero minor at zero stays nonzero off a finite set. The generic **quotient length is at most the special quotient length**. Specializing the new generators gives \(g^{k-s}J^s\). Regularity of \(g\) identifies \(g^{k-s}B/g^{k-s}J^s\) with \(B/J^s\), while \(\ell(B/g^{k-s}B)=(k-s)e\). This proves (4), including \(s=k\). It uses the full local ring of the Cartier divisor. One may choose the directions independently at each of the finitely many points. The global functional, the curve and its scheme stay fixed.

At \(s=1\) the geometric saving over a single direction is \(e-\ell(B/J)\), at the cost of one more actual directional rank. Equivalently on a reduced germ with a nonzerodivisor rational scalar \(v\) for the functional, use the two fractional lattices \(g^k vB\) and \(h^k vB\). The generic outward index between them is at least \(e-\ell(B/J)\) by the same first difference. Formula (4) avoids having to choose rational trivializations, or assume a leading coefficient is nonzero, on a multiple component.

## 3. The fixed functional and every principal-part row

For a nonzero globally annihilating tuple, \(R/K\) is an Artin Gorenstein algebra with dual generator \(\Psi\): multiplication followed by \(\Psi\) has zero radical by the definition of \(K\). The last rank of its minimal free resolution over the regular surface ring is therefore one and its ideal is a two-generator complete intersection. The Ext sequence for \(I_Z(dA)\) lifts the **prescribed dual generators** to
\[
                0\to\mathcal O_S\to V\to I_Z(dA)\to0 .
\]
Locally the extension is a unit multiple of the Koszul extension and \(V\) is locally free. Its second Chern class is \(l=\ell Z\). If \(l<d^2n/4+4\), the twist by \(-\lfloor d/2\rfloor A\) has positive Euler characteristic \(4+\{d^2/4+(\lfloor d/2\rfloor-d/2)^2\}n-l\). Serre duality, and multiplication by a nonzero section of \(A\) in the odd case, give a section of this twist. Saturation in \(V\) produces \(\mathcal O_S((d-t)A)\); its composite into \(I_Z(dA)\) is nonzero since \(d-t>0\). The rank-one torsion-free quotient of \(V\) is \(I_W(tA)\). Hence there is a Cartier divisor containing the entire \(Z\) with
\[
       1\le t\le\lceil d/2\rceil,\qquad l=t(d-t)n+\ell W.                   \tag{5}
\]
This construction applies equally to any evaluation failure on \(V(I_P^r)\), by taking a nonzero functional and then its own exact quotient. [Own I14, §4](round014.md)

The section attached to the full tuple on this \(D\) belongs to
\[
 {\rm Hom}_D(I_{Z/D}\mathcal O_D(dA),\omega_D)
 \ \subset\ Q(\mathcal O_D)\otimes\mathcal O_D((t-d)A).                    \tag{6}
\]
Locally \(I_{Z/D}\) contains a nonzerodivisor, so every homomorphism is multiplication by a rational section in the total quotient sheaf. Curve duality applied to the ideal sequence realizes a given tuple precisely when it annihilates \(H^0(D,dA)\). Restriction from \(S\) is surjective by \(H^1(S,(d-t)A)=0\), and \(H^0(D,(t-d)A)=0\) by the restriction sequence with kernel \(\mathcal O_S(-dA)\). This proves uniqueness even on a ribbon. The annihilator on \(B\) of the local functional with framed scalar \(v\) is exactly \(\{a\in B:av\in B\}\). The line in (6) has arithmetic degree \(t(t-d)n\), by adjunction and intersection. At \(d=13\) it is \(-12A|_D\) for \(t=1\) and \(-11A|_D\) for \(t=2\), of total degrees \(-12n,-22n\) respectively. On each primitive component of a reduced double-class divisor the restriction has degree \(-11n\). On \(2C\) it restricts to \(-11A|_C\) and its subsheaf killed by \(c_C\) is \(-12A|_C\). No divisor of a generically nilpotent scalar is used in (5).

For clarity, on a reduced curve let the normalization of the completed germ be \(\prod_j\mathbb C[[t_j]]\) and its conductor \(\bigoplus_j t_j^{\kappa_j}\mathbb C[[t_j]]\). In the same line frame, with a chosen dualizing generator \(\eta\), every local test \(u\) must give \(\sum_j{\rm res}_{t_j}(u_jv_j\eta_j)=\Psi(u)\). Test each pure branch monomial \(\mathbf1_jt_j^{\kappa_j+a}\) for \(a\ge0\), together with representatives of a basis of \(B\) modulo its conductor. These tests determine the full continuous functional, including all lower and gluing rows at singularities or intersections. A zero component makes \(v\) regular there. On a reducible divisor formula (6) couples the components of the same section.

There is an equally explicit test on \(2C\). Use a local linear parameter \(x\) making a reduced equation \(c(x,y)\) Weierstrass monic of degree \(b_0\) in \(y\), absorbing the unit into the frames. For \(D=mC\), \(m=1,2\), denote by \(\theta_{c^m}\) the coefficient of \(y^{m b_0-1}\) in the remainder modulo \(c^m\) over \(\mathbb C((x))\). The pairing \((u,v)\mapsto\theta_{c^m}(uv)\) has antidiagonal units and zeros below total degree \(m b_0-1\) in the power basis. It gives a generator of the dual module over \(\mathbb C[[x]]\). Thus the actual test in compatible frames is \({\rm res}_x\theta_{c^m}(uv)\,dx\). For a reduced equation this is the normalization formula, by the simple-root trace \(u\mapsto{\rm Tr}(u/c_y)\) over \(\mathbb C((x))\). On the double, lift each reduced conductor or quotient test \(u\) by its representative \(\tilde u\) of \(y\)-degree \(<b_0\). Use **both** \(\tilde u\) and \(c\tilde u\). Polynomial division gives \(B_2=\widetilde B\oplus c\widetilde B\) as a \(\mathbb C[[x]]\)-module. Moreover \(\theta_{c^2}(c\tilde u v)=\theta_c(u\bar v)\). The tests on \(\tilde u\) retain the transverse term and the carry in multiplication modulo \(c^2\). This finite-module description keeps the lower gluing equations even when restriction of \(v\) to \(C\) vanishes. On every carrier these tests must equal the coefficients of the actual surface overlap on all lifts, with \(K\) and (3) computed from that same image. [Own I25, §5](round025.md) · [Own I27, §2](round027.md)

## 4. All carriers at the twelfth lift

For \(h+j=q-2\), multiply \(I^jM\) by the \(h+1\) generating monomials of \(I^h\). The joint kernel lies in \(M[I^h]\), whose length equals \(\ell(M/I^hM)\) by perfect pairing. With \(T_p=\ell(I^{q-2}M)\), this gives
\[
 \ell M\le\left\{\binom{h+1}{2}+\binom{j+1}{2}\right\}N+(h+1)T_p.
                                                                            \tag{7}
\]
At \(q=11\), \(h=4,j=5\), (2) gives \(T_p\le\tau_p\le N_p/2\), the latter from \(\bar b^2=0\). Thus \(l\le55n/2<30n\). At \(d=13\) the first cost \(t(13-t)n\) for \(t\ge3\) in (5) is \(30n\). Only \(t=1,2\) are possible.

We record the curve-contact bounds used at these two degrees. For a primitive \(C\in|A|\), irreducibility and reducedness follow from \({\rm Pic}(S)=\mathbb ZA\) and positivity. At \(p\in C\) let \(B=R/(c)\), \(B'\) its normalization, \(L=\ell(B/J)\), \(\alpha=N-L\), \(\delta=\ell(B'/B)\), \(\beta=\ell(gB'/J)\). A general \(g\) realizes the least \(I\)-order on each branch, so \(J\subset gB'\). Comparing indices gives \(e=N+\delta-\alpha-\beta\). Off \(C\) take \(\alpha=N\) and \(e=\delta=\beta=0\). Put \(G=1+n/2-\sum_p\delta_p\ge0\) by the genus of the normalization. If any factor of \(P\) is noncurvilinear, then \(\sum_p(\alpha_p+\beta_p)\ge1\). Indeed at such a point on \(C\), simultaneous equality would give \(c\in I\subset\mathfrak m^2\) and \(J=gB'\). The latter is two-generated, so \(B'\) needs at most two generators over \(B\). The length of \(B'/\mathfrak m_BB'\) equals the multiplicity of \(C\), by a generic linear parameter with least branch orders. This forces multiplicity two. Then \(c\notin\mathfrak m I\), making it a minimal generator; the image \(J\) is principal with a regular generator. Its endomorphism ring is \(B\), whereas that of \(gB'\) is \(B'\), impossible at this singularity. Off \(C\) the deficit is already \(N\). Consequently
\[
                  E_C=3n/2+1-G-\sum_p(\alpha_p+\beta_p)\le3n/2.            \tag{8}
\]
All support points enter, including those with zero functional. [Own I17, §2](round017.md) · [Own I25, §3](round025.md)

For an arbitrary reduced \(D\in|2A|\), let \(r_i\) be the multiplicities of the resolved local pencils at all their proper and infinitely near base points and \(\mu_i\) the multiplicities of the strict transform of \(D\) there. On blowing up, the intersection of two general generators drops by \(r_i^2\); the surviving residual intersections are its next base points. This finite process gives \(\sum_i r_i^2=n\). A general member of each pencil, chosen at all its centers and avoiding the strict transform of \(D\) over the final fiber where the pencil has no base point, similarly gives \(E_D=\sum_i r_i\mu_i\). A reduced double-class curve has at most two integral components. Its final strict transform has arithmetic genus at least \(-1\), so successive adjunction gives \(\sum_i\binom{\mu_i}{2}\le2n+2\). Thus
\[
             E_D^2\le n(4n+4+E_D),\qquad E_D<17n/6\quad(n\ge4).            \tag{9}
\]
For the last inequality \((17/6)(11/6)n^2>4n^2+4n\) for \(n\ge4\). For a doubled primitive \(D=2C\), intersection multiplicity with a regular \(g\) is additive in the equation \(c^2\), so \(E_{2C}=2E_C\le3n\) by (8). This calculation uses the trace on the full double in (4) and the genus of its reduced component in (8). [Own I25, §§2–3](round025.md)

If all factors are curvilinear, the specified branch already extends through fourteen by I14 §5. In every other case sum (4) over all points and write \(\tau_\Sigma=\sum_p\tau_p\). On a primitive curve use \(s=1\). On every double-class divisor use \(s=2\), with \(\ell(B/J^2)\le \ell(R/I^2)=3N\), including a ribbon. Equations (8)–(9) give respectively
\[
 \begin{aligned}
 t=1:\quad l&\le7E_C+n+\tfrac49(n-\tau_\Sigma)
                \le \tfrac{215}{18}n<12n,\\
 t=2:\quad l&\le6E_D+3n+\tfrac23(n-\tau_\Sigma)
                \le \tfrac{65}{3}n<22n .
 \end{aligned}                                                              \tag{10}
\]
Both contradict (5). This proves the unrestricted twelfth extension. Applying the top projection in §1 after this vanishing yields \(b^{11}\in I^{10}\) at each point, invariant under changes of representative by the preceding power tests. [Own I14, §5](round014.md) · [Own I28, §§1–2](round028.md)

## 5. An all-order contact obstruction for ordinary ideal powers

For an effective Cartier \(D\) and every \(i\ge a\ge0\), the containment \(g^{i-a}J^a\subset J^i\) and regularity of \(g\) give
\[
             \ell(B/J^i)\le(i-a)e+\ell(B/J^a)
                          \le(i-a)e+\binom{a+1}{2}N.                       \tag{11}
\]
To prove (1), take \(r\ge1\) and \(d=r+2\). The following proof also applies directly at \(d=r+3\), the degree of the quadratic free target when \(r=q-1\). Assume an evaluation failure on \(V(I_P^r)\), and take the exact cyclic quotient of a globally annihilating nonzero functional. Put \(h=\lfloor r/2\rfloor,\ j=\lceil r/2\rceil\). Perfect pairing and \(I^rM=0\) give
\[
 l\le\left\{\binom{h+1}{2}+\binom{j+1}{2}\right\}n .
\]
The coefficient is \(h(h+1)\) for \(r=2h\) and \((h+1)^2\) for \(r=2h+1\), each strictly below \(d^2/4\). Hence (5) gives a carrier. It satisfies \(t\le h+1\). In fact if \(t>h+1\) can occur up to \(\lceil d/2\rceil\), the only such value for \(d=r+2,r+3\) is \(t=h+2\); its cost is at least \((h+2)(h+1)n\), larger than either raw bound. On the carrier the same split gives \(l\le\sum_p\{\ell(B/J^h)+\ell(B/J^j)\}\). Take \(a=t-1\) on each side in (11). This yields the necessary condition
\[
       (r-2t+2)(E_D-t n)\ \ge\ (d-r-1)t n.                                \tag{12}
\]
The coefficient on the left is nonnegative. Equality to zero there is impossible since the right-hand side is positive. In particular \(E_D>tn\). With \(D=\sum m_i C_i\), degree and pencil contact are both additive with multiplicities. Thus some integral \(C_i\in|u_i A|\) has \(E_{C_i}/u_i\ge E_D/t>n\). This applies at **every reached quadratic order**, without a prior classification of its carriers. The estimate also applies to a failure on the entire comparison \(V(I_P^r)\).

For the geometric interpretation, write \(E=\sum_i r_i E_i^{\rm tot}\) in total exceptional transforms on the resolved pencils of §4. On a strict transform of an integral \(C\in|uA|\), intersection with \(\pi^*A-E\) is \(un-E_C\), by the same blow-up computation, using all infinitely near multiplicities. Each exceptional curve lies over a single \(p\). On a neighborhood of its fiber the invertible ideal \(\mathcal O(-E)\) is generated by the pullbacks of the two original local generators, so its degree there is nonnegative; \(\pi^*A\) has degree zero there. These are all the integral curves on \(\widetilde S\). Consequently the nefness in (1) is equivalent to \(E_C\le un\) for every integral curve as above. Condition (12) is then impossible. Surjectivity of \(H^0((r+2)A)\) on \(V(I_P^r)\) gives \(H^1(I_P^r((r+2)A))=0\) by \(H^1((r+2)A)=0\). For \(d>r+2\) apply the same surjectivity at \(r'=d-2\) and restrict from \(V(I_P^{r'})\) to \(V(I_P^r)\); the finite-scheme restriction is onto. At \(r=0\) use positive-line vanishing directly. This proves (1) without any assertion about the direct image of \(\mathcal O(-rE)\).

Under the stated nefness, start at the actual quadratic and proceed one order at a time. At reached \(q\ge2\), I13 (11) gives \(I_P^{q-1}\Psi_{q+1}=0\); the proof of this annihilation also covers \(q=2,3\). Now \(d=q+2\) satisfies (1), so the tuple vanishes and localization supplies its compatible successor. Thus every free order exists on \(U\) in this subclass, and each successive sheared top gives its power membership. The construction only claims the given embedded images on \(U\).

Here is a nef case with unrestricted nonlinear terms in the two local generators. Suppose \(P\) is supported at a single \(p\), \(m=\operatorname{ord}_p I\), and \(\ell(R/I)=m^2=n\) with \(m\ge4\) even. Two general generators both have order \(m\). Blowing up \(p\) subtracts \(m^2\) from their intersection. Every common zero of their leading forms on the exceptional \(\mathbb P^1\) would yield a positive residual intersection, impossible since their original intersection is exactly \(m^2\). Hence their residual ideal is the unit ideal along this entire exceptional curve and away from it near the fiber. There are no infinitely near base points, including at special tangent directions. On this one blowup \(E=mE_1\), \((\pi^*A-E)\cdot E_1=m>0\). Any further point blowup pulls the invertible ideal back, so the divisor in the test is the pullback of this same class; newly contracted curves have intersection zero. For an integral \(C\in|uA|\) with proper multiplicity \(b_p\), adjunction on its integral strict transform gives \(b_p(b_p-1)\le u^2m^2+2\). If \(b_p\ge um+1\), the left side is at least \(u^2m^2+um>u^2m^2+2\). Thus \(b_p\le um\) and \((\pi^*A-mE_1)\cdot \widetilde C=um^2-m b_p\ge0\). This proves the required nefness on every integral curve and every exceptional component. For example \(I=(x^m,y^m)\) belongs to this noncurvilinear family. A different sufficient case is a Cartier \(P\) on one primitive curve \(C_0\): its own contact is \(\ell P=n\), while for every other integral \(C\in|uA|\) the local equation of \(C_0\) belongs to \(I\) and bounds \(E_C\) by \(C_0\cdot C=un\). This recovers the corresponding ordinary-power interpolation of I24 §5.

The degree in (1) is sharp as an interpolation assertion. Take a Picard-one smooth quartic K3 in \(\mathbb P^3\), \(A=\mathcal O_S(1)\), and \(P\) its transverse intersection with a general line, the base scheme of a pencil of planes. The four reduced points resolve in one blowup each, and \(\pi^*A-E\) is generated by this pencil. The ordinary power of the global two-section complete intersection has resolution
\[
 0\longrightarrow\mathcal O(-(r+1)A)^r
 \longrightarrow\mathcal O(-rA)^{r+1}\longrightarrow I_P^r\longrightarrow0 .
\]
Locally the consecutive syzygies of the monomials in the regular sequence generate the kernel (reduce a relation modulo the first generator, cancel the last coefficient and induct). The same matrices give the stated global twists. Twisting by \((r+1)A\) gives \(h^1(I_P^r((r+1)A))=r\) since \(H^1(A)=H^2(A)=0\) and \(h^2(\mathcal O_S)=1\). This is an evaluation failure on a surface comparison scheme. [Own I13, §4](round013.md) · [Own I24, §5, quartic surface input](round024.md)

## 6. The next unrestricted order and checks against stronger implications

At the now-reached \(q=12\), the target is free order thirteen in degree \(d=14\). Formula (2) gives \(10\rho(h)\le2(N-\tau)\) at exponent \(k=9\). A hypothetical full nonzero tuple can be carried in (5) only on a primitive \(C\), or on \(2C\) for a primitive \(C\). To see the degree bound, apply (7) with \(h=j=5\), obtaining \(l\le30n+6\sum T_p<33n\). For strictness, \(T_p\le\tau_p\le N_p/2\). In case \(\tau_p=N_p/2\), the attained powers at ten and eleven and I24 §2 give \(T_p\le\tau_p-1\). Indeed a unit coefficient of \(b^{11}\) in \(I^{10}\) on a general one-dimensional slice forces \(g=u z^{11}, b=u z^{10}\) with \(u\) a unit there, hence \(\tau_p=N_p/11\). Otherwise all its coefficients lie in \(\mathfrak m\), and the sheared top lies in \(\mathfrak m\bar b D_R[I]\). The first \(t\ge3\) would cost \(33n\). For reduced double-class divisors (4), (9) with \(s=2\) cost at most \(7(17/6)n+3n+3n/5=(703/30)n<24n\). This excludes the irreducible degree-two and both distinct-component cases.

If only curvilinear points are initially charged, I25 §4 already supplies this order even with other lci companions. In the general case the remaining costs in (4) give, respectively,
\[
 \begin{array}{ll}
    D=C:  & E_C\ \ge\ 29n/20+\tau_\Sigma/20 ,\\
    D=2C: & E_C\ \ge\ 51n/35+3\tau_\Sigma/70 .
 \end{array}                                                               \tag{13}
\]
For \(C\) use \(13n\le8E_C+n+2(n-\tau_\Sigma)/5\). For \(2C\) use \(24n\le14E_C+3n+3(n-\tau_\Sigma)/5\). Each contact in (13) must coexist with (8), its actual local annihilators, one global section of (6) with \(d=14\) and all conductor, gluing and, on the double, transverse tests. For initially uncharged points at this target, departures \(j=3,4,5,6\text{ or }7,\ge8\) cost at most \(9N,4N,2N,N,0\), respectively, by the curved moment and the balanced splits in §1. In particular the unrestricted thirteenth follows for configurations where every primitive curve has \(E_C<29n/20+\tau_\Sigma/20\) and \(E_C<51n/35+3\tau_\Sigma/70\). The inequalities in (13) are necessary conditions, and do not alone give the next unrestricted extension. The near-maximal primitive contact in the formal singularities of I25 §5, \(E_C=3N/2\), illustrates the remaining range. [Own I24, §2](round024.md) · [Own I25, §§4–5](round025.md)

Actual local projections can attain the twelfth bound. In a smooth fourfold chart take \(I=(x^{10a},y^d)\) and \(1\le s\le d\), \(a\ge1\). On \(D(x)\) set the normal coordinates \(U_1=x^{10a}t,\ U_2=y^d t+x^{-a}y^{d-s}t^2\). The initial residue is \(\pm x^{9a}y^{d-s}\), of length \(\tau=as\) inside \(R/I\), with \(N=10ad\). On \(D(y)\), \(w=U_2/y^d=t+x^{-a}y^{-s}t^2\). The inverse coefficient in \(U_1\) at order \(j\) is \((-1)^{j-1}{\rm Cat}_{j-1}x^{10a-(j-1)a}y^{-(j-1)s}\). Through eleven it is regular on \(D(y)\). The determinant of the next discrepancy multiplies the first-coordinate error by \(\pm y^d\), giving for \(11s>d\)
\[
              \Psi_{12}=\pm58786[1/(x^a y^{11s-d})].
\]
Its exact annihilator is \((x^a,y^{11s-d})\). Every \(h=y^d+\lambda x^{10a}\) has \(\ell(Rh^8\Psi_{12})=a(11s-9d)_+\). At \(s=d\) it attains \(9\rho=2(N-\tau)\). At \(11s=10d\) the entire ninth projection vanishes and the eighth has length \(ad\). These are obstructions to the given local punctured graphs, which (10) prevents from realizing a nonzero projective tuple.

Even all power memberships need additional input for regularity. In the proved square-colength family take \(I=(x^m,y^m)\), \(b=x^{m-1}y\notin I\). The \(I\)-order of \(b^j\) is \(\lfloor j(m-1)/m\rfloor+\lfloor j/m\rfloor\ge j-1\) for every \(j\). This is an example for the ideal test; no all-order charts with that particular residue are asserted. The unrestricted unpaid step is to exclude or realize the complete primitive or doubled-primitive functional in (13). Regular extension at \(P\), projective Hilbert motion, semiampleness and the absolute and relative ordinary-domain and finiteness assertions require further arguments.

The exact checker computes quotient lengths on reduced curves, double curves and a triple curve before and after pencil confluence, including strict specializations. It tests omitted directions, the two ribbon residue layers, and actual inverse charts at twelve, and compares the finite Serre costs across both parities. The proofs of (1), (4), (10) and (12) are uniform. [Checker](round029-bridge-check.py) · [Exact stdout](round029-certificate.txt)

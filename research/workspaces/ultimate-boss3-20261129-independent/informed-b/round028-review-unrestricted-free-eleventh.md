# B28 nonauthor review of the unrestricted punctured free eleventh

**APPROVE** frozen I28, revision `e8b84d62eddb82f9174bfe0ad8d622a308cbe847f9b41469f31270dc14f17ab5`. In the specified projective K3 configuration, the actual punctured free tenth image at a first regular quadratic failure has a unique compatible eleventh embedded image. Every initial quadratic determinant representative satisfies \(b^{10}\in I^9\). The full arbitrary-dimensional absolute and relative Morrison–Kawamata A+B+C mission remains **OPEN**.

| Frozen claim | Verdict and scope |
|---|---|
| Local inequality I28 (9) | **APPROVE.** For every ordered minimal pair \((g,f)\) of a primary planar complete intersection and every actual quadratic free image through \(q\ge4\), \((q-2)\ell(Rg^{q-3}\Psi_{q+1})\le2(N-\tau)\). It bounds one multiplication of the full obstruction. |
| Global implication I28 §3 | **APPROVE.** The entire degree-twelve tuple on the given K3 vanishes for every mixture of planar lci factors. The primitive carrier argument and the signed-degree inequality concern that same tuple. |
| Actual local examples I28 §4 | **APPROVE.** Direct chart reversion gives the whole eleventh class, its annihilator when nonzero, the seventh rank, all stated lattice equalities and the zero-eighth/nonzero-seventh family. These are local examples on a smooth fourfold chart. |

I am the informed nonauthor reviewer `/root/boss3_review_r028b`. My first exposure was this dispatch. The sole I28 author was `/root/boss3_independent_r028`. I worked from the frozen source copy and its exact predecessors. This is an internal proof reconstruction with separate exact finite checks. The mathematical scope of the antecedents used and the byte identities appear in §7.

## 1. The specified obstruction and its two surviving overlap terms

Let \(S\subset X\) be the smooth complex projective K3 in a smooth projective fourfold with \(K_X\simeq\mathcal O_X\) and \([S]^2=0\). The saturated line spanned by the global normal sections is the ample generator \(A\) of \(\operatorname{Pic}(S)\), with \(n=A^2\ge4\). Adjunction and the determinant with its inclusion \(v\) give \(N_{S/X}/A=I_PA^{-1}\). The common normal coefficients generate a regular sequence at each zero by saturation and smoothness of the surface. The second Chern number gives \(\sum_pN_p=n\), \(N_p=\ell(\mathcal O_{P,p})\). K3 Riemann–Roch makes \(n\) even. Put \(U=S\setminus P_{\rm red}\).

For a specified preceding regular mapped jet, the last ambient difference modulo changes in both source base and transverse parameter has sheaf \(I_PA^{-m-1}\). On \(U\) the source derivative embeds and the last transverse quotient is \(A^{-m-1}\). Projected mismatches on triples form a cocycle. When it is a coboundary, correcting the local lifts and absorbing the residual source differences gives a compatible extension. The source derivative is injective on the central tangent and normal graded pieces. The fixed quadratic residue at a first regular failure is the local component of \(H^1(I_PA^{-3})=H^0(P,A^{-3}|_P)\). Its free restriction exists on \(U\). The earlier independently checked I24 supplies *this image* through ten, including all its higher common coefficients. For every actually reached \(q\), localization sends the next class in \(H^1(U,A^{-q-2})\) injectively to its supported tuple, whose image in \(H^2(S,A^{-q-2})\) is zero. Here \(H^1(S,A^{-q-2})=0\) by duality and Kodaira vanishing. Thus the tuple pairs to zero against the single space \(H^0(S,(q+2)A)\).

I obtained the two-term identity directly by reversing the original graphs. Work in \(R=\mathbb C[[x,y]]\) in a single smooth ambient chart, with determinant and line frames fixed. Take the two *ambient* surface coordinates as source base by formal inversion, since their central derivative is the identity. Over this base the order-one normal baseline can be chosen exactly \((gt,ft)\). In reverse orientation the two graphs through the attained order are
\[
 (gs-H_f(s)/f,fs)\quad\hbox{on }D(f),\qquad
 (gt,ft+H_g(t)/g)\quad\hbox{on }D(g).
\]
Write \(p_0=gf\), \(H_f(s)=bs^2+C_3s^3+\cdots\). On the overlap \(s=t+H_f(s)/p_0\), and the required value of \(H_g(t)\) is \(p_0(s-t)\). The common quadratic coefficient is in \(R_f\cap R_g=R\) by normality and the primary-pair hypothesis. Derivatives below run in the transverse formal parameter with the actual ambient base fixed. They therefore include whatever motion of a previously chosen source base is present in the graph. The global descent above has already accounted for changes of ambient chart.

In \(p_0(s-t)\), the term with \(j\) factors of \(H_f\) is \(p_0^{1-j}\partial_t^{j-1}(H_f^j)/j!\). This follows by Lagrange reversion, or by testing the change \(t=s-H_f(s)/p_0\) against Laurent monomials and integrating by parts. At degree \(i+1\) its coefficient is
\[
 \frac{(i+j)!}{(i+1)!\,j!}\,(gf)^{1-j}[t^{i+j}]H_f(t)^j.
\]
One may assign any trial coefficients at degree \(i+1\) on the two charts. Their difference changes the class by \(R_f+R_g\). The lower coefficients agree through \(i\) as graphs, so this difference represents the actual next obstruction in \(D_R=R_{fg}/(R_f+R_g)\). Multiply by \(g^{i-3}\) for \(i\ge3\). For \(j\le i-2\) the resulting \(g\)-exponent \(i-2-j\) is nonnegative, leaving the entire term in \(R_f\). For \(j>i\) the order of \(H_f^j\) exceeds \(i+j\). The term \(j=i-1\) has exactly one cubic among its \(i-1\) factors. The term \(j=i\) contains only quadratics. Their coefficients give
\[
 g^{i-3}\Psi_{i+1}
 =A_i\left[\frac{b^{i-2}C_3}{g f^{i-2}}\right]
   +\frac{2A_i}{i-1}\left[\frac{b^i}{g^2 f^{i-1}}\right],
 \qquad A_i=\frac{(2i-1)!}{(i+1)!(i-2)!}.
\]
This recovers the endpoint computation of I26 (6) and I27 (1) without using their restricted local models. Quartics and higher terms can change the full unmultiplied \(\Psi\). They vanish in the displayed multiplication for the reason just computed. The actual \(C_3\), including its regular freedom, remains.

The same reversion at degree three gives \(C_{3,g}=C_3+2b^2/(gf)\) with this orientation. Hence \(F_2=gC_3+2b^2/f=gC_{3,g}\) lies in both localizations, and is in \(R\). The independent initial row is \(F_1=2b\). Its definition requires the common quadratic coefficient alone.

Writing \(D=R/(g^2)\), \(Q_D=D[1/f]\), \(z=b/f\), the last two endpoint terms are \(A_i/(i-1)\) times the class of \(F_i/g^2\), where \(F_i=2fz^i+(i-1)gC_3z^{i-2}\) is taken in \(Q_D\). The map \(Q_D/D\to D_R\) taking \(r/f^h\) to \([r/(g^2 f^h)]\) is injective. The zero test is \(r\in(g^2,f^h)\), by cancellation of regular-sequence powers in the direct-limit presentation of local cohomology. Changing the lift modulo \(g^2\) adds an \(R_f\) term and changing it by an integral value adds an \(R_g\) term. Multiplication by \(f\) is injective on \(R/(g)\) and on \(R/(g^2)\), by the regular sequence and the filtration of \(R/(g^2)\) with two quotients \(R/(g)\).

A last projection by \(g^{i-2}\) instead leaves only the all-quadratic term with coefficient \((2i)!/(i!(i+1)!)\). The next power \(g^{i-1}\) kills every term. Shearing the first ambient normal by a scalar multiple of the second preserves the determinant and the input graph's \(b\). The class computes the same supported element on the refined cover. Taking sufficiently many distinct scalar shears gives the ideal-power vanishing. At a reached \(i+1\) the top projection requires \(b^i\in(h,f^{i-1})\) for every \(h=g+\lambda f\). The regular sequence has \({\rm gr}_I R=(R/I)[G,F]\). A lower-degree initial form in this intersection evaluates to zero at \(G=-\lambda F\) for every \(\lambda\). Vandermonde inversion over the constant field kills its coefficients even if \(R/I\) has nilpotents. Thus the reached \(q\) supplies \(b^j\in I^{j-1}\) for \(2\le j\le q-1\).

An arbitrary ordered minimal generating pair is obtained by an invertible matrix over \(R\), by lifting the change of basis in \(I/\mathfrak m I\). Applying this matrix to the two ambient normals with coefficients in the moving ambient surface coordinates gives legitimate formal normal coordinates. The order-one derivative and the determinant transform in the corresponding frames. Unit changes of frame preserve cyclic lengths and \(\tau=\ell((\bar b)\subset R/I)\). Binomial expansion using the earlier powers shows that the power tests are unchanged on adding \(fM+gV\) to \(b\). The two-term formula uses the actual coefficients in the newly chosen charts together. In particular the \(gV/f\) part of \(z\) contributes on the \(g^2\)-slice when present. Matching lower embedded images is what permits the truncations in this argument.

## 2. Exact lattice index and the decreasing increments

Put \(B=R/(g)\), \(Q_B=B[1/f]\), and write a bar for reduction of doubled-slice elements to \(B\) or \(Q_B\). The sequence \(0\to B\xrightarrow{\iota}D\to B\to0\), \(\iota(h)=g\widetilde h\), stays exact after inverting \(f\). At all \(0\le j\le q-1\), \(\bar f\bar z^j\in B\). For \(j\ge2\) this is the previous power test modulo \(g\) and cancellation of the nonzerodivisor \(\bar f^{j-1}\). No cancellation of \(\bar b\) is used.

Consider \(\mathcal V=\{(u,v)\in Q_B\oplus Q_D:\bar v=2\bar z u\}\), with \(a\in D\) acting as \((\bar a u,av)\), and \(\mathcal L=\mathcal V\cap(B\oplus D)\). The map
\[
 T(u,v)=(\bar z u,\;zv+\iota((\bar C_3/\bar f)u))
\]
is \(D\)-linear since \(a\iota(t)=\iota(\bar a t)\). Its second entry reduces to \(2\bar z^2u\), so its target is \(\mathcal V\). Use \(S_1=(\bar f,2b)\), \(K=(0,\iota(\bar f))\), \(M_0=DS_1+DK\subset\mathcal L\). The first step has second row \(2b^2/f+gC_3=F_2\). Thereafter \(F_{i+1}=zF_i+gC_3 z^{i-1}\). It follows that
\[
 T^{i-1}S_1=(\bar f\bar z^{i-1},F_i),\qquad
 T^j K=(0,\iota(\bar f\bar z^j)).
\]
These formulas on \(\mathcal V\) permit fractional later rows. The existing image implies precisely the integrality needed through \(F_{q-1}\).

Project onto the first coordinate. The image of \(\mathcal L\) is \(J=(\bar f B:\bar b)\), since \(\bar v=2\bar b u/\bar f\) must belong to \(B\) and every such value admits a lift to \(D\). Its kernel is \((0,\iota(B))\). The first image of \(M_0\) is \(\bar f B\). A combination \(aS_1+dK\) with zero first entry has \(\bar a\bar f=0\), so \(a\in gD\). Its second entries then run through exactly \(\iota((\bar b,\bar f)B)\), using the factor 2 as a unit. The kernel quotient thus has length \(\ell(B/(\bar b,\bar f))=N-\tau\). The image quotient \(J/\bar f B\) is the kernel of multiplication by \(b\) on the length-\(N\) algebra \(R/I\), also of length \(N-\tau\). The exact sequence of these quotients gives \(\ell(\mathcal L/M_0)=2(N-\tau)\). In particular neither a nonreduced component of \(g\) nor any gluing in \(B\) has been discarded.

Let \(M_j=\sum_{a=0}^jT^aM_0\). The previous second rows \(F_1,\ldots,F_{q-1}\), their first entries and the companions through exponent \(q-2\) are integral, so \(M_{q-2}\subset\mathcal L\). The natural map \(M_j/M_{j-1}\to M_{j+1}/M_j\) induced by \(T\) is onto because \(TM_{j-1}\subset M_j\) and \(M_j+TM_j=M_{j+1}\). Hence the increment lengths \(h_j\) through \(q-2\) are finite by the computed colength, and \(h_{q-1}\) is finite by the surjection. The projection to \(Q_D/D\) kills \(M_{q-2}\). Of the two new generators at index \(q-1\), the companion still maps to zero by the last previous power \(\bar f\bar z^{q-1}\in B\), while the other maps to \([F_q]\). By §1 the image has length exactly \(\rho_q(g)=\ell(Rg^{q-3}\Psi_{q+1})\). Consequently
\[
 (q-2)\rho_q(g)\le (q-2)h_{q-1}\le\sum_{j=1}^{q-2}h_j
   =\ell(M_{q-2}/M_0)\le2(N-\tau).
\]
This derivation uses \(T\) on \(\mathcal V\). The explicit last increment in §6 can be outside \(\mathcal L\).

## 3. Why the eleventh tuple has a primitive carrier

Suppose the actual eleventh tuple is nonzero. In this section let \(M_p=R\Psi_p\), \(l=\sum_p\ell M_p\), \(T_p=\ell(I^8M_p)\), with sums \(T,\tau\). Its exact local quotient \(R/{\rm Ann}(\Psi_p)\) has the perfect pairing \((a,b)\mapsto\Psi_p(ab)\). The local top just proved gives \(I^9M_p=0\). In a sheared pair only the pure eighth power of the complementary generator in \(b^9\in I^8\) survives the simple-fraction calculation for \(b^{10}\). Thus polarization gives \(I^8M_p\subset(\bar b)D_R[I]\), with \(D_R[I]\) free of rank one over \(R/I\). If \(b^9\notin\mathfrak m I^8\), choose a general shear where its surviving coefficient is a unit. On this hypersurface slice a complementary parameter \(a\) is regular and \(b^9=u a^8,\ b^8=v a^7\), with \(u\) a unit. Hence \(a=bt,\ b=u t^8,\ a=u t^9\), \(t=v/u\), by cancellation of nonzerodivisors there. The nine successive quotients by \(t\) have equal length, giving \(\tau_p=N_p/9\). When \(9\tau_p>N_p\), all coefficients of \(b^9\) can therefore be taken in \(\mathfrak m\) in every pair. This saves one dimension of the nonzero principal ideal \((\bar b)\) by Nakayama. Also \(\bar b^2=0\) forces its image into its kernel. In particular
\[
 T_p\le\tau_p-\mathbf 1_{\{9\tau_p>N_p\}},\qquad 2\tau_p\le N_p.
\]

If a local equation \(d\) kills the *entire* functional, set \(B_d=R/(d), J_d=IB_d\). Multiplying \(I^jM_p\) by the \(h+1\) monomials of \(I^h\) with \(h+j=8\) maps into \(h+1\) copies of \(I^8M_p\). Its kernel lies in \(M_p[I^h]\), dual to \(M_p/I^hM_p\). Adding the bound for \(\ell(M_p/I^jM_p)\) gives
\[
 \ell M_p\le\ell(B_d/J_d^j)+\ell(B_d/J_d^h)+(h+1)T_p. \tag{a}
\]
Initially take \(B_d=R\). Here \(\ell(R/I^j)=N_p\binom{j+1}{2}\). The split \(4+4\) gives \(l\le20n+5T\le45n/2\).

The Artin schemes of the nonzero exact quotients form \(Z\). They algebraize since their ideals contain a power of the maximal ideal. Their socles have dimension one by the pairing. Over a regular surface the last term of their minimal free resolution therefore has rank one by local duality, so the ideal is a two-generator regular sequence. Surface Serre duality applied to the exact ideal sequence of \(Z\) lifts the given functional, which kills all global \(12A\) sections, to
\[
 0\longrightarrow\mathcal O_S\longrightarrow E\longrightarrow I_Z(12A)\longrightarrow0 .
\]
At each support point the local extension maps to the dual generator there. It is a unit multiple of the Koszul extension in \({\rm Ext}^1_R(I_Z,R)\), so \(E\) is locally free there and hence everywhere. Now \(E(-6A)\) is self-dual with \(\chi=4+36n-l>0\). It has a nonzero section by Serre duality. Saturating its image in \(E\) gives a line \(\mathcal O_S((12-t)A)\) with \(t\le6\), whose nonzero composite to \(I_Z(12A)\) produces an effective \(D\in|tA|\) through all \(Z\). Indeed a positive line cannot map into \(\mathcal O_S\), and a constant section cannot vanish on the nonempty \(Z\). Writing the torsion-free rank-one quotient as \(I_W(tA)\) gives \(l=t(12-t)n+\ell W\). Therefore \(t=1,2\), since \(t\ge3\) would cost \(27n\). This construction retains every nonzero component and every test of the chosen functional.

**Reduced \(D\) of class \(2A\).** At each point of the divisor take a generic \(a\in I\) regular on \(B_d\), \(e=\ell(B_d/aB_d)\), \(L=\ell(B_d/J_d)\le N_p\). In the total ring \(V=J_d/a\) contains 1, so \(V^j\supset V\). Comparing lengths after multiplication by \(a^j\) gives
\(\ell(B_d/J_d^j)=je-\ell(V^j/B_d)\le(j-1)e+L\).
Set \(e=L=0\) off \(D\). Resolve each local two-generator pencil by blowing up successive base points. Let \(r_i\) be the residual pencil order and \(m_i\) the multiplicity of the strict transform of \(D\), possibly zero. The intersection of two general members drops by \(r_i^2\) at each center. After removing the common exceptional factor their residual intersections are precisely the remaining base points, so the process terminates and \(\sum r_i^2=n\). A general member attains the minimal orders at these finitely many centers and avoids the finitely many intersections of the final strict transform of \(D\) with the exceptional fibers. The same blowup formula gives \(E_D=\sum e_p=\sum r_i m_i\). Formal centers are obtained from finite jets at ordinary infinitely near points.

The reduced divisor has at most two global irreducible components by the Picard hypothesis. The initial arithmetic genus \(1+2n\) drops at each blowup by \(\binom{m_i}{2}\), and the final reduced divisor has arithmetic genus at least \(-1\). Hence \(\sum\binom{m_i}{2}\le 2n+2\). Cauchy–Schwarz and \(\sum m_i\le E_D\) give \(E_D^2\le n(4n+4+E_D)\). As \(187n^2/36>4n^2+4n\) for \(n\ge4\), this implies \(E_D<17n/6\). The split \(h=1,j=7\) in (a) now gives \(l\le2n+6E_D+2T<20n\), excluding the required \(t=2\) lower bound for either reduced type.

**The doubled primitive curve.** The other \(t=2\) possibility is \(2C\) for integral reduced \(C\in|A|\). On \(C\) use \(B=R/(c)\), \(B^\nu\) its branch normalization, \(J=IB\), and one general \(a\in I\) attaining the least \(I\)-valuation on every branch. Then \(JB^\nu=aB^\nu\). Write \(L=\ell(B/J)\), \(\alpha_p=N_p-L\), \(\delta_p=\ell(B^\nu/B)\), \(\beta_p=\ell(aB^\nu/J)\). Counting \(B^\nu/J\) in two ways yields \(e=L+\delta_p-\beta_p\). Off \(C\) put \(\alpha_p=N_p\) and the other invariants zero. Using sums \(\alpha,\beta,E,L\), adjunction gives \(G=1+n/2-\sum_{P}\delta_p\ge0\) and
\[
 L=n-\alpha,\qquad E=3n/2+1-G-\alpha-\beta.
\]
The image of the original residue ideal in \(B/J\) loses at most \(\alpha_p\) in length. Its map to \((aB^\nu+bB^\nu)/aB^\nu\) loses at most \(\beta_p\). On each branch, \(b^9\in I^8\) bounds the positive deficit \(e_j-\nu_j(b)\) by \(e_j/9\), including zero branch values of \(b\). Thus \(\tau_p\le\alpha_p+\beta_p+\lfloor e_p/9\rfloor\).

For every noncurvilinear factor, \(\alpha_p+\beta_p\ge1\). At a point on \(C\), equality to zero would give \(c\in I\subset\mathfrak m^2\) and \(J=aB^\nu\). Its two generators give \(\dim_\mathbb C B^\nu/\mathfrak m_B B^\nu\le2\). A generic transverse linear form generates \(\mathfrak m_B B^\nu\) on all branches. Its total intersection order equals the multiplicity of \(C\), by comparing \(B\) with \(B^\nu\) using multiplication on \(B^\nu/B\). This multiplicity is thus exactly two. Then \(c\notin\mathfrak m I\) and is a minimal generator of \(I\). Consequently \(J\) is principal and regular, with endomorphism ring \(B\), while \(aB^\nu\) has endomorphism ring \(B^\nu\). Equality would make the local ring normal and smooth, contradicting multiplicity two. Off the curve \(\alpha_p=N_p>0\) pays the same deficit.

For a point on \(C\), put \(K=(I:c)\). Multiplication by \(c\) on \(R/I\) gives \(\ell(R/K)=\alpha_p\). For \(k\ge2\), multiplication by \(c\) on the double trace gives
\[
 \ell(R/(I^k,c^2))
 =\ell(B/J^k)+\ell\big(R/((I^k:c)+(c))\big)
 \le(2k-3)e+2L+k\alpha_p .
\]
Indeed \(I^{k-1}K\subset(I^k:c)\). The additional quotient on \(B\) beyond \(B/J^{k-1}\) has at most \(k\) generators over \(B/KB\), of length at most \(\alpha_p\). Apply the previous ordinary power bound to \(k\) and \(k-1\). Since \(c^2\) kills the whole functional, (a) on the ribbon with \(h=2,j=6\) gives
\[
 l\le10E+4L+8\alpha+3T=19n+10-6\alpha-10\beta-10G+3T.
\]
When there is a noncurvilinear factor, \(\alpha+\beta\ge1\). A first regular quadratic failure has an initial charge somewhere. The earlier exact I17 §3 result reviewed in A22 excludes all initial charges on length \(\le6\) factors with arbitrary companions. Thus even \(n\) is at least 8 in the case under consideration. If \(9\tau\le n\), the last upper bound is at most \(19n+4+n/3<20n\). If \(9\tau>n\), at least one local top loses a dimension and \(T\le\tau-1\). Substituting the bound \(\tau\le\alpha+\beta+E/9\) above gives
\[
 l\le39n/2+22/3-(10/3)\alpha-(22/3)\beta-(31/3)G\le39n/2+4 .
\]
For \(n>8\) this is strict against \(20n\). At \(n=8\), equality would force \(\alpha=1,\beta=G=0\), \(E=12\), and the integer \(\tau=1+12/9\). This is impossible. The entirely curvilinear case already has vanishing through this order by the earlier actual I14 §5 theorem. These arguments exhaust the degree-two alternatives. In the only remaining case, \(D=C\in|A|\) is reduced and integral, \(Z\subset C\) scheme-theoretically, and \(l\ge11n\).

## 4. Which points can contribute on the primitive curve

If the original quadratic residue at \(p\) vanishes, its local regular representative can realize the specified punctured quadratic, since the determinant differences from regular trial coefficients fill \(I\). From this representative proceed with the given higher free restrictions while a regular representative exists. The local punctured last difference with any regular trial is an element of \(R\) by Hartogs. A residue in \(I\) can be absorbed into regular coefficients, so a first departure \(k\ge3\), if present, has a regular baseline through \(k-1\) for this same image. If the tenth is regular there, a further local regular trial gives zero class. Otherwise I13's curved-baseline moment applied at \(m=11\) kills the full local class by \(I^{\lfloor10/(k-1)\rfloor-1}\). For this application the regular baseline may be nonlinear. Integrating the reversion in its first-coordinate variable against the kernel of that order puts every term through the attained critical index into one localization. The \(j\)-factor term starts at \(j(k-1)+1\), so larger indices cannot contribute in degree 11. Shearing gives the full ideal power. For \(3\le k\le10\) its exponent lies between zero and four. In particular \(I^4M_p=0\). Perfect pairing split \(2+2\) gives \(\ell M_p\le2\ell(R/I^2)=6N_p\). A charged point whose eleventh component vanishes has length zero.

Here is the other premise of I25 actually needed for the final signed inequality. At a participating charged curvilinear point choose \(I=(z,w^N)\), \(s=\tau>0\), \(9s\le N\) by the ninth power, \(e_0=N-4s\), \(\epsilon=(10s-N)_+\le s\). The previously checked weighted estimate of I14 §§2–3 is pointwise. Briefly, writing \(b=zM+w^{N-s}u(w)\), \(h=w^{-s}u(w)\), the actual fourth and fifth equations give \(4M(0,w)h-3c_0\in(w^{2s})\) and \(2M(0,w)h-c_0\in(w^{\lceil(N-3s)/2\rceil})\), for the common cubic \(c_0\). Thus \(M(0,w)\in(w^{3s})\), \(c_0\in(w^{2s})\). In weights \(e_0,1\), \(b\) has weight at least \(N-s\), and the cubics have weight at least \(N-e_0-2s\). The inverse coefficient at index \(j\) is homogeneous of grade \(j-1\) in previous normalized coefficients of grades \(i-1\). Splitting the soluble terms between the two monomial localizations preserves the resulting weight. Arbitrary common regular choices respect it from \(j=4\) onwards, since the required weight is then nonpositive. At eleven every test of weight at least \(L_0=7e_0+6s\) kills the functional.

For balanced cutoffs \(a+b'=L_0\), the two test-space dimensions are bounded by \(H(a)+H(b')=16e_0+24s+\epsilon\), \(H(x)=\sum_{i\ge0}(x-ie_0)_+\). The possible fifth column gives \((L_0-8e_0)_+=\epsilon\). Since the actual curve equation \(c\) kills this functional, the two counts on the curve subtract \(H(a-v)+H(b'-v)\), \(v={\rm wt}_{e_0}(c)\). Keeping two columns on each side subtracts at least \(2L_0-2e_0-4v\). Following the \(e_0\) infinitely near centers in the \(z=0\) direction gives \(v=\sum\mu_i\le e_0+\delta(C,p)\), since \(\mu_i\le1+\binom{\mu_i}{2}\) and those blowups cost at most the local genus drop. This yields
\[
 \ell M_p\le 8N-20s+\epsilon+4\delta(C,p).
\]
The calculation uses the linear baseline of this one charged curvilinear factor. Its companions can have arbitrary lci type.

Let \(X_0,Y_0\) be the participating initially charged noncurvilinear and curvilinear points respectively. Use \(n_X,n_Y,n_U\) for the sums of their lengths and that of all others, \(\delta_X,\delta_Y\) for their curve invariants, and \(G_*=1+n/2-\delta_X-\delta_Y\). At \(X_0\), (a) with \(1+7\), followed by \(T_p\le\alpha_p+\beta_p+e_p/9-\mathbf1_{\{9\tau_p>N_p\}}\), gives
\[
 \ell M_p\le(74N_p+56\delta_p-56\alpha_p-38\beta_p)/9
       -2\mathbf1_{\{9\tau_p>N_p\}}.
\]
Sum this with the curvilinear and other-point bounds. Write \(S_Y=\sum_{Y_0}s_p,\ \epsilon_Y=\sum_{Y_0}\epsilon_p,\ \sigma_X=\#\{p\in X_0:9\tau_p>N_p\}\). Substitution of \(\delta_Y=1+n/2-\delta_X-G_*\) into \(11n\le l\) gives exactly I25 (14),
\[
 20\delta_X\ge9n-36+18n_U-2n_X+56\alpha_X+38\beta_X+
               9(20S_Y-\epsilon_Y)+18\sigma_X+36G_* .
\]
If \(X_0\) were empty the right side would be at least \(9n-36>0\) while \(\delta_X=0\). Thus an initially charged noncurvilinear point participates with nonzero *eleventh* component. This conclusion includes configurations where uncharged points have nonzero later components, or some initially charged points have zero later component. The numerical obstruction arises from the selected \(\Psi\). An arbitrary relation on a containing comparison scheme need not annihilate the same ideals or coincide with it.

## 5. The full principal part and the contradiction

Put \(L_C=\mathcal O_C(12A)\). The restriction \(H^0(S,12A)\to H^0(C,L_C)\) is onto by \(H^1(S,11A)=0\). Local finite-scheme duality views our actual tuple as a functional on \(H^0(L_C|_Z)\). Dualize \(0\to I_{Z/C}L_C\to L_C\to L_C|_Z\to0\) into the dualizing line \(\omega_C\). Global curve duality identifies the map on \({\rm Ext}^1\) with the dual of restriction of sections. Hence the functional lifts to \({\rm Hom}_C(I_{Z/C}L_C,\omega_C)\). The kernel is \(H^0(C,\omega_C L_C^{-1})=H^0(C,-11A)=0\) by adjunction and negative degree on an integral curve. The lift is thus unique. Since the ideal is rank one on the integral curve, such a map is multiplication by a rational section of \(\omega_C L_C^{-1}\). It is regular outside \(Z\), and the nonzero section has nonzero generic value on every branch of its normalization, also at an analytically reducible point.

More explicitly, write \(B_C=\widehat{\mathcal O}_{C,p}\), \(\widetilde B=\prod_j\mathbb C[[t_j]]\), \(v\) for the local scalar in a regular line frame, and \(\eta\) for a generator of \(\omega_C\). The local duality boundary sends \(v\) modulo \(B_C\) to the functional
\[
 h\longmapsto\sum_j {\rm Res}_{t_j}(h_jv_j\eta_j)
\]
in the common residue orientation. For the conductor \(\mathfrak d=\oplus_jt_j^{\kappa_j}\mathbb C[[t_j]]\), test each individual branch monomial \(\mathbf1_jt_j^{\kappa_j+k}\), \(k\ge0\), then every member of a basis of \(B_C/\mathfrak d\). The first tests exhaust the conductor by continuity of a finite principal part. The latter add every remaining gluing constraint. For these plane Gorenstein curve rings \(\ell(B_C/\mathfrak d)=\ell(\widetilde B/B_C)\) by dualizing the normalization inclusion, though using a full basis does not require this count. Plain branch idempotents need not be admissible tests. Thus \(v\) matches all lower rows of the actual tuple, has annihilator \(B_C\cap v^{-1}B_C\), and belongs to \(B_C\) at a zero component.

At each participating initially charged point choose one \(g\) in its local pencil attaining the least branch valuations simultaneously on this *carrier* \(C\). Only finitely many cancellation directions are excluded, since \(I\) is primary and the residue field is infinite. Any complementary \(f\) making a basis of \(I/\mathfrak m I\) is allowed in §2. Put \(e_p=\sum_j\nu_j(g)\), \(w=g^7 v\), \(H=wB_C\cap B_C\). Multiplication of the local principal part shows that \(\ell(wB_C/H)=\ell(Rg^7\Psi_{11,p})=\rho_p\). In the total quotient ring \(w\) is invertible. Consequently \(w\widetilde B/wB_C\) and \(\widetilde B/B_C\) have the same finite length. These two defects cancel when comparing \(wB_C\) and \(B_C\) through a common deep lattice. On the product of DVRs the signed difference is \(-\sum_j\nu_j(w)\). Therefore
\[
 -\sum_j\nu_j(v)
 =7e_p+\ell(wB_C/H)-\ell(B_C/H)\le 7e_p+\rho_p.
\]
This sign convention counts a zero against a pole. At an initially uncharged point on \(C\), the same identity for \(w=v\) gives at most \(\ell M_p\le6N_p\). At any zero component the signed contribution is nonpositive, even at a singularity, because its scalar is regular. Off \(P\) it is regular as well. The pencil member used in §2 may be nonreduced and need have no branch in common with \(C\).

Now \(T_0=X_0\cup Y_0\), \(n_T=\sum_{T_0}N_p\), \(n_U=n-n_T\). For \(p\in T_0\) use \(d_p=\alpha_p+\beta_p\), with \(a=g\) in §3. We have \(e_p=N_p+\delta_p-d_p\). The genus remainder \(G_T=1+n/2-\sum_{T_0}\delta_p\) includes the normalization genus and singularities elsewhere, hence is nonnegative. Furthermore \(d_p\ge1\) at each \(X_0\) point. The pullback of \(\omega_C L_C^{-1}=\mathcal O_C(-11A)\) has degree \(-11n\). Thus the total signed pole order on the normalization is \(11n\). The preceding local bounds give
\[
 11n\le 7n_T+7\sum_{T_0}\delta_p-7\sum_{T_0}d_p+
                 \sum_{T_0}\rho_p+6n_U.
\]
Substitute \(\sum_{T_0}\delta_p=1+n/2-G_T\), then subtract \(n_T/2\) from the rank sum. This gives I28 (11) with its exact coefficients,
\[
 \sum_{T_0}(\rho_p-N_p/2)
 \ \ge\ \tfrac32 n_U+7\big(\sum_{T_0}d_p+G_T-1\big)\ \ge 0.
\]
The final inequality uses \(X_0\ne\varnothing\). Zero components at charged points are covered in \(n_U\) with their nonpositive sign. Distinct points can choose their pencil directions independently because the singular carrier and the rational section have already been fixed globally. At \(q=10\), §2 puts the left side at most \(-\sum_{T_0}(N_p+\tau_p)/4<0\). This contradiction excludes the entire eleventh tuple.

The localization injection in §1 now gives \(e_{11}=0\). The extension torsor of the specified image therefore has an element, unique as an embedded image by \(H^0(U,A^{-12})=H^0(S,A^{-12})=0\) (Hartogs). This is a lift over the entire punctured surface modulo the allowed source-coordinate changes. Applying the sheared top test at this newly realized order gives \(b^{10}\in I^9\) at every point, also where the initial charge was zero. If a regular quadratic is already available, its free restriction has the separate earlier route by regular prolongations until a first departure of order at least three and I13's higher-departure theorem; the new I28 argument addresses the quadratic first-failure case.

## 6. Sharp charts and controls

Fix integers \(r\ge1,\ d\ge2,\ 1\le s\le d\). On \(D(x)\) use \(U_1=x^{9r}t,\ U_2=y^dt+x^{-r}y^{d-s}t^2\). In the reordered frame \((U_2,U_1)\) of §1, \(g=y^d,\ f=x^{9r}\), \(H_f=-x^{8r}y^{d-s}t^2\). The length of \(R/I\) is \(9rd\). The principal initial residue has \(r\) surviving \(x\)-columns times \(s\) surviving \(y\)-rows, so \(\tau=rs\). On \(D(y)\) normalize \(w=U_2/y^d=t+x^{-r}y^{-s}t^2\). The coefficient in \(U_1(w)\) is
\[
 (-1)^{j-1}{\rm Cat}_{j-1}\,x^{(10-j)r}y^{-(j-1)s},\qquad
 {\rm Cat}_a=\binom{2a}{a}/(a+1).
\]
All coefficients through \(j=10\) are in \(R_y\). These are actual equal images on the overlap to that order. At \(j=11\) the determinant multiplier \(y^d\) gives, up to the orientation sign, \(16796[x^{-r}y^{d-10s}]\). An arbitrary last trial changes the representative by a Čech coboundary. If \(10s\le d\) its class is zero. Otherwise put \(E=10s-d\). The full class is nonzero with annihilator \((x^r,y^E)\) by the regular-sequence fraction test. For \(h=y^d+\lambda x^{9r}\), every term of \(h^j\) containing \(x^{9r}\) vanishes on it. Hence the cyclic rank at \(j\) is \(r(E-jd)_+\), and its generic seventh rank is \(r(10s-8d)_+\).

At \(s=d\) this is \(2rd=(N-\tau)/4\). For \(d=2\) the quadratic initial space is spanned by \(y^2\), and a general \(y^2+\lambda x^{9r}\) is irreducible cuspidal for odd \(r\), since \(\gcd(2,9r)=1\). At \(d\ge9r\) the minimal pencil multiplicity is \(9r\), allowing arbitrarily large multiplicity. The direction \(g=y^d\) itself is nonreduced. On this double slice, \(z=-x^{-r}, C_3=0\). Every \((u,v)\in\mathcal L\) has \(u=-x^r\bar v/2\), so the second coordinate identifies \(\mathcal L\) with \(D\). It sends \(S_1\) to \(-2x^{8r}\) and \(K\) to \(g x^{9r}\). Under this identification \(M_0=x^{8r}D\), \(T=-x^{-r}\) on the fractional space, \(M_j=x^{(8-j)r}D\) for \(0\le j\le9\). Every length increment is \(\ell D/x^rD=2rd\), \(M_8=\mathcal L\), and the entire last increment projects to \(Q_D/D\). This proves every equality in I28 (9) at these examples.

At \(d=10k,\ s=9k\), \(E=8d\). Its whole class is \(\pm16796[x^{-r}y^{-8d}]\). All products in \(I^8\) kill it, while the seventh rank is exactly \(rd>0\). In particular \(s<d\) can give a genuine zero divisor as initial residue on \(R/(g)\). Varying \(r,k\) grows both multiplicity and rank. These local compatible tenth charts give no global section matching their full eleventh principal parts on a primitive carrier in the projective setup.

The separate reviewer program recovers the coefficients of arbitrary quartic- and quintic-decorated input graphs in its stated finite family by expanding the Lagrange coefficient \([u^{j-1}](1+D_2u+\cdots+D_5u^4)^{-j}/j\). It checks composition by integer specialization as well. At \(4\le q\le14\) it exercises 198 actual decorated jets, including 88 in which dropping the cubic alters the projected class and 198 in which omitting the higher input changes the unprojected class. It enumerates both shifted monomial generators across 528 lattice increments in 66 sharp examples and separately verifies 12 zero-eighth controls. For \(B_m=\{(u,v):u\equiv v\bmod t^m\}\), the code also computes both terms of the signed lattice index by exact ranks in a finite common branch quotient on 160 pairs. Four cases have a nonzero gluing class of length \(m\) with both branch valuations zero; 48 have a pole on one branch and a zero on the other. These are finite cross-checks of signs, whole-row interpretation and equality cases. The universal and global proofs are in §§1–5.

## 7. Exact inputs, objections and remaining scope

The freeze is `BOSS3-K3-UNRESTRICTED-FREE-ELEVENTH-R28-V1`. Its 17 content references match their SHA-256 digests. The immutable note, direct I28 source and author certificate were read. The source copies agree byte for byte. I reran the author program and compared its output with the supplied 383-byte certificate. Its 40 finite lattice ranks, 32 projected source rows and 48 local examples all reproduced.

| Object or input | SHA-256 of exact bytes |
|---|---|
| Freeze wrapper | `520c960adb7179d0e435e721d93c08cbb1731058da7423e389fd69160b11a291` |
| Artifact wrapper, revision `d3cc360928f2ee6d529e8d1625af9ebec6f732397d7e62c0cd22be039c947068` | `0ae7d9bae51f3bc042c437977680785f0000afa61df8742926a87c050153aadf` |
| I28 and immutable note, 17,363 bytes each | `58e52c70fc617a310f0c68e365a48fe2fd6534b1af930de272e0cce42c6f562b` |
| I28 checker, 9,858 bytes | `b453e85067e8a70fec75bfcd2ee3da7eedbb92b756ef601dc109cd0bf57a69ba` |
| I28 stdout, 383 bytes | `fc72e43606a9cafc5b7b33227a3ac6172f29d6703371f5f8151b3726244876c3` |
| I13 §§1–2 and higher-departure inputs | `a8ae2e4fb3358beb230609a4793eb799830858b97075bf6cf24cbfbe17c9faed` |
| I14 §§1–5, including the pointwise curvilinear weight | `1247122636c9b5321d1c036d0bf73524966c2f58e6fb2953b56b04b22d5ef5f2` |
| I17 §§2–3, curve deficit and small initial charges | `fc20cc09e1005309c5f6f96afb2226472f844d4351ee575ea0be0d297353d5db` |
| I24 §§1–4, previous free tenth and top estimate | `aa49b3017a04507b0e2fecc0f49765b8f4be09b02642c7715fd7518e12f1b1b7` |
| I25 §§1–5, carrier and full-functionality conditions used above | `d721c9e9482cb51177d5d2e2712c3e53b6c7e527f19c3572be7ff4bf6b1ce358` |
| I26 §2, general unnormalized cubic endpoint (6) | `419ca2e0fae4424cf574cfb7bb623e8f5a2fe84d437eceef0511edcb90dabadd` |
| I27 §§1–2, projected coefficient and full primitive signed degree | `ca3860ff29e077b250f9766d8d6a38bb0e568857a10bde4133100ba90b639372` |
| Earlier A22 exact chain review | `ec7bb7f4755f4f59d2dedb731a9da0f0b96fb079d86f8cd839a3b28e6d897f28` |
| Earlier B24 actual free tenth review | `f86bf82dd4234113e54699e54c0026fb315ceb955d11a5b0f4e53f31586f940e` |
| Fixed mission | `f1aa7ca43bcff65f02bd5f0e99c78278f6b5720cbec4d56e9c182e51444da16c` |
| Fixed definitions | `3728e0bb32149dcf7022275a00ff2606f238c2dd5c84a79def5e596ae3a7b299` |
| Fixed formulation precision | `e2c46e5b098ade7c41f9c25a73c75556ec57fd634d7da86f4e39354071a53953` |
| RUN spec | `01d2e046af41ca8825b59df8dc936418844c9fb40098acc1930bc7abf8bafae5` |
| Full and obstacle packets respectively | `7c5757d1889e3987fa42da25d2bcdf5d82b56b631f90c0b9b884e18e4cc73680`, `4154d955f2d9199181ab9b47af71d64bfbf1d8da17101a56a5587d0a28c6eb16` |
| Reviewer checker, 7,682 bytes | `d27207432eb1d185078669f9ad98878a3e9c15578f8a636efa4bec15a810f297` |
| Reviewer stdout, 344 bytes | `5b3782c39b8d2c0ef4caf8bbc5ef3fe52941a2098a84e4f8e5bbd504da90d144` |

The canonical JSON digest also independently recovers the freeze revision in the verdict, the artifact revision above, the spec pin `a9cb6d9f78e7d8f06854e41b2005e5177642621df0c6f62434fb5e55d0cdf593` and packet pins `26d991208bc57b8c0d9b29cf6ff7165f73009e7e8068cc1e184e0da1aeb9f0eb`, `1ce560b9246f8969630385a3ad907d640aa40ac6eee09a36cc1a24dd14404b6a`.

The I25 assertions independently reconstructed here are the degree-twelve exact-functional Serre construction, both reduced degree-two cases, the primitive ribbon exclusion with its small endpoint, the later-first-departure bound, the participating charged noncurvilinear point and the full primitive principal part. The I26 contribution used is its reverse cubic endpoint for an arbitrary generating pair. The I27 assertions independently reconstructed are its full directional cubic class, branch and finite-gluing correspondence, signed index on the original lattice, primitive deficit and aggregate degree inequality. A22 and B24 supply the previously reviewed actual lower images and small-type exclusions at their exact stated scopes. This review does not re-adjudicate I25's other orders or degree-26 surface example, the specific I26 three-branch exclusions and examples, or I27's nodal subclasses, other recurrence bounds and examples.

| Objection tested | Finding |
|---|---|
| An opposite cubic sign, a change of base, or untracked higher coefficients might alter the projected class. | **Not real.** The two normalized graphs give \(s=t+H_f(s)/(gf)\); full coefficient extraction and the actual truncations in §1 fix the sign and the only two surviving rows. |
| Nonreduced \(g\), zero divisors \(\bar b\), or a fractional last companion might invalidate the colength. | **Not real.** The projection calculation is on \(B,D\), uses only regularity of \(f\), and retains the last companion via the power at \(q-1\). |
| Passing to a curve or its normalization might discard lower rows or count a zero as a pole. | **Not real.** The exact Gorenstein quotient, unique rational section, conductor tests and signed difference in §§3–5 keep the same functional. |
| A local sharp example might furnish a projective obstruction, or zero eighth projection might suffice for an eleventh lift. | **Not real.** Formula (12) gives a nonzero full class with zero top in the second family. The global obstruction would additionally require one section with all of §5's matches. |

No confirmed bearing defect or unresolved step in the three frozen claims was found. The newly reached \(q=11\) permits \(9\ell(Rg^8\Psi_{12})\le2(N-\tau)\). A global exclusion of the actual twelfth obstruction requires its own carrier and degree argument. Regular extension across \(P\), projective Hilbert motion or semiampleness from this general case, and the original arbitrary-dimensional absolute and relative ordinary domains and unmarked birational finiteness remain open. No parent closure is implied.

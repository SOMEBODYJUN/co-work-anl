# Normality, period variation and primitive degree eight on the original K3 pencil

**Exact original-model hypotheses.** Let X be a smooth simply connected complex projective threefold with K_X numerically trivial and Picard number two. Assume an actual nef line bundle L with L³=c₂(X)L=0 and L² not numerically zero, and an actual connected-fibre surjection f:X→P¹ with smooth geometric generic K3 fibre. The primitive ample generator of the geometric ray of L may have any degree unless explicitly restricted below. No normality, reducedness or semistability assumption is made on the original fibres.

**Reviewed conclusions.** Every original fibre is an integral normal surface or twice such a surface, with at most one double value. The reduced hypersurface singularities are isolated, and their original Milnor totals are 48 in the reduced case and 36 in the double case. The separate reduced quadratic cover is exactly the one in the full proof. On the reduced test family all fibre tangent sheaves are slope semistable, with at most two vector fields; the smooth local polarized Hilbert chart and its codimension-at-least-two non-ADE locus extend each specified moduli section satisfying the exact weight and generic-support conditions. Primitive degree eight is impossible, including all multiples on the original null ray and the possible double fibre. The relevant determinant degrees before a positive power are -204 on the reduced original base and -306 on the normalized quadratic base. In every degree the period map is nonconstant: the semistable Hodge degree is at least 1/2 on the reduced original pencil, at least 3/8 on the original pencil with one double, and at least 3/4 on its normalized quadratic base.

**Proof and remaining conditions.** The complete 60259-byte source by /root/mkc_independent_r18 is retained byte for byte below. The actual nonauthor /root/mkc_informed_a_r19_resumed reconstructed the full proof, read its complete round017 dependency, checked all nine frozen references and approved source review revision 60a4887e4ad2b4541fc966f0d30b4c7ea407ac6c045bc0234a3ab6a13b2b18ec. Main read the full 30160-byte review and verified the hashes. The general determinant-line test still requires an actual effective section nonvanishing at the particular geometric generic period. No such section is supplied for every remaining higher degree. The comparison after dropping the null hypothesis separately assumes all original reductions normal. Existence of a suitable opposite morphism in unrestricted cases, all remaining varying degrees, and the full arbitrary-dimensional absolute and relative MKC-ULTIMATE A+B+C remain OPEN. This is internal independent review; historical candidate wording below is retained as provenance.

## Complete mathematical source

# Independent round 018 — Variation of the opposite K3 pencil and exclusion of primitive degree eight

**Unreviewed theorem candidate.** Let \(X\) be a smooth simply connected complex projective threefold with \(K_X\equiv0\) and \(\rho(X)=2\). Suppose \(L\) is a nef line bundle with
\[
                L^3=0,\qquad c_2(X)L=0,\qquad L^2\not\equiv0.       \tag{1}
\]
Suppose there is an actual surjective morphism \(f:X\to B=\mathbb P^1\) with connected fibres and smooth geometric generic K3 fibre. Write \(F=f^*\mathcal O_B(1)\). On that geometric fibre let \(h\) be the primitive ample generator of the ray of \(L\), and \(d=h^2\).

1. In **every** degree, every original scheme fibre is either an integral normal surface or twice an integral normal surface. There is at most one double value. The singular points of all the reductions are isolated hypersurface singularities. Their Milnor numbers, counted on the downstairs reductions and without multiplying the contribution of a double value by two, sum to 48 if all fibres are reduced and to 36 if a double value occurs.
2. On the original pencil when it is reduced, or on the precise normalized quadratic base change of §3 when it has a double fibre, the reflexive tangent sheaf of each fibre \(S\) is slope semistable for the restriction of the pullback of \(L\). In particular \(h^0(S,T_S)\le2\). The local complete-intersection polarized Hilbert scheme at a high embedding of \(S\) is smooth. The locus with at least one singularity worse than a rational double point has codimension at least two there. The proof permits nonzero vector fields on \(S\).
3. **Primitive degree eight is impossible.** This conclusion allows every multiple of the geometric primitive polarization on the original null ray and all original scheme fibres, including the possible double one. The genus-five determinant section from round 017 extends through every remaining actual trait. Its line has degree \(-204\) on the reduced original base, or \(-306\) on the normalized quadratic base, before taking the fixed positive power giving the section. Its value on the geometric generic fibre is nonzero.
4. Section 6 gives a determinant-line test in all degrees. It retains the generic-support condition on the moduli section. Verifying an appropriate effective class with that condition for every \(d>8\) is an additional, open obligation.
5. **The polarized period map is nonconstant in every degree.** The degree of Fujino's semistable Hodge divisor on the original base is at least \(1/2\) for a reduced pencil and at least \(3/8\) if its double fibre occurs. On the normalized quadratic base in the second case the lower bound is \(3/4\). The Milnor estimate establishing this conclusion is independent of the degree-eight determinant relation.

These statements assume the specified morphism on the smooth simply connected threefold. Existence of the original null ray in general and the arbitrary-dimensional absolute and relative cone and finiteness questions remain open.

## 1. Original geometric data

The arguments fixing the vertical lattice in round 017, §1, have the following consequences here. Simple connectedness gives \(H^1(\mathcal O_X)=0\) and torsion-free \(H^2(X,\mathbb Z)\). A numerically trivial divisor has zero real first Chern class by the divisor Hodge index theorem. The exponential sequence therefore gives \(K_X\simeq\mathcal O_X\) and identifies \(\operatorname{Pic}(X)\) with its integral numerical lattice. Duality gives \(H^2(\mathcal O_X)=0\).

The nef classes \(L,F\) are distinct since \(F^2=0\). Neither is ample since their cubes vanish. In the two-dimensional divisor space these are the two boundary rays of the nef cone. Thus \(L+F\) is ample and \(L\) is relatively ample. In particular \(L\) has strictly positive degree on every integral vertical curve. Flatness over \(B\) follows from the nonzerodivisor local parameter on integral \(X\).

For very ample \(H\), the nonzero functional \(D\mapsto HFD\) has kernel \(\mathbb RF\) and vanishes on every vertical prime. Distinct vertical prime divisors thus have zero \(H\)-intersection with each other. If two components of a fibre met, their proper Cartier intersection would contain an effective nonzero curve of positive \(H\)-degree. Connectedness now makes each scheme fibre \(eD\) with \(D\) a single prime Cartier divisor. The fibre as a Cartier hypersurface has no embedded components. For a smooth K3 fibre, the tangent restriction sequence gives \(c_2(X)F=24\). Riemann–Roch on the threefold gives \(\chi(\mathcal O_X(D))=2/e\), so \(e=1,2\). Two distinct doubled fibres would yield \(D_0\sim D_1\) since \(2D_0\sim2D_1\) and \(\operatorname{Pic}(X)\) has no torsion. A rational function with their difference as divisor would square, up to a nonzero constant, to a base function with one simple zero and one simple pole. Geometric integrality of the generic fibre makes \(\mathbb C(B)\) algebraically closed in \(\mathbb C(X)\), whereas this base function has no square root in \(\mathbb C(B)\).

Write \(D_*=0\) if all fibres are reduced, and otherwise write \(D_*\) for the reduction of the unique double fibre. In the latter case \(2D_*\sim F\). We have so far established the scheme multiplicities and the irreducible supports. Normality is a consequence of the Chern calculation below.

## 2. A relative discriminant inequality and the critical locus

For a coherent sheaf \(E\) of rank \(r\) on a smooth variety set
\[
             \Delta(E)=2r c_2(E)-(r-1)c_1(E)^2
                      =c_1(E)^2-2r\,\operatorname{ch}_2(E).
\]
The Chern character for a coherent sheaf is computed by a locally free resolution in \(K\)-theory. The following application of Mehta–Ramanathan and Moriwaki specifies which stability and which intersection are used.

**Lemma 2.1.** Let \(p:W\to C\) be a surjective morphism from a smooth projective complex threefold to a smooth projective curve. Let \(E\) be a positive-rank coherent sheaf on \(W\), locally free outside finitely many points. Suppose there is a smooth fibre \(Y\), disjoint from these points, which is a K3 surface and \(E|_Y\simeq T_Y\). Then
\[
                     \Delta(E)\cdot H\ \ge 0                         \tag{2}
\]
for every nef real divisor \(H\) on \(W\). More generally the same proof works for each ample \(H\) for which \(E|_Y\) is slope semistable for \(H|_Y\).

*Proof.* Start with an ample integral \(H\). The tangent bundle on a smooth complex K3 is slope stable for each ample polarization. One proof uses the Ricci-flat metric in that class. Its tangent is Hermite–Einstein with irreducible holonomy. A parallel complex line splitting on the simply connected compact K3 would split its complete Ricci-flat universal cover into flat complex one-dimensional factors. The Hermite–Einstein subbundle inequality, with equality only in the parallel case, gives stability. This invocation is solely on the smooth compact K3.

Put \(H_Y=H|_Y\). For \(k\) sufficiently large and divisible, a general curve in the complete system \(|kH_Y|\) is smooth and the restriction of \(E|_Y\) is slope semistable there by the Mehta–Ramanathan restriction theorem. In the stable case one can take a stable restriction. We can impose this condition on a smooth surface \(U\in|kH|\) in \(W\). Indeed \(H^1(W,\mathcal O_W(kH-Y))=0\) for large \(k\), giving surjectivity onto the complete system on \(Y\), and Bertini gives smooth integral \(U\) avoiding all the finitely many nonfree points. Then \(p_U:U\to C\) is projective and surjective. Over \(p(Y)\) it has the smooth connected curve \(U\cap Y\) as fibre. It is flat there, for instance by torsion-freeness over the smooth base curve. The bundle \(E|_U\) is locally free on the whole surface.

Moriwaki's *Relative Bogomolov's inequality*, Theorem A (Corollary 2.5), in characteristic zero makes \((p_U)_*\Delta(E|_U)\) weakly positive at \(p(Y)\). The hypotheses on normalization and semistability at that point hold for this smooth curve. On a complete curve weak positivity at one point gives nonnegative degree. In fact a sufficiently high positive multiple of \(n(p_U)_*\Delta(E|_U)+A_C\) has a section nonzero there for each \(n>0\) and ample \(A_C\). Divide its nonnegative degree by the multiple and let \(n\) grow. Thus
\[
             0\le\int_U\Delta(E|_U)=k\int_W \Delta(E)H.
\]
The equality is valid because a neighbourhood of \(U\) avoids the nonfree locus. Vary \(H\) through the ample rational cone and use continuity to reach its nef closure. For \(E|_Y=T_Y\), the same fixed smooth \(Y\) works for every ample test. \(\square\)

Now divide the differential \(df:T_X\to f^*T_B\) by its divisorial common factor. At a reduced fibre there is no such factor at its generic point, since characteristic zero makes its reduced hypersurface generically smooth. At the double value write the base parameter as \(t=ug^2\), with \(u\) a unit and \(g=0\) its reduced Cartier divisor. Locally \(dt/g=2u\,dg+g\,du\) is nonzero at the generic point of \(D_*\). Generic smoothness on the curve excludes any horizontal divisorial factor. The image after removing that divisor defines a closed \(Z\) of codimension at least two and gives the exact sequence
\[
 0\longrightarrow E\longrightarrow T_X
   \longrightarrow I_Z\otimes J\longrightarrow0,\qquad
 J=f^*T_B(-D_*),\qquad c_1(J)=2F-D_* .                              \tag{3}
\]
The last arrow is onto the indicated image. The kernel is the vertical tangent kernel of the original map as well. It is reflexive. Indeed the quotient is torsion-free, and the depth lemma for this sequence with locally free middle term gives \(S_2\) for the kernel. A reflexive sheaf on a smooth threefold is locally free off finitely many points, by the dimension-two regular local case. On a general smooth K3 fibre its restriction is precisely the fibre tangent bundle.

Let \([Z]_1=\sum_C\ell(\mathcal O_{Z,\eta_C})[C]\), the effective curve cycle of \(Z\). The ideal sequence gives \(c_2(I_Z\otimes J)=[Z]_1\). Its isolated or embedded point contributions have higher codimension. In (3), \(c_1(E)=-c_1(J)\) is vertical and \(c_1(J)^2=0\) numerically. Consequently
\[
       c_2(E)=c_2(X)-[Z]_1\quad\text{numerically},\qquad
       \Delta(E)L=4c_2(X)L-4[Z]_1 L.                                \tag{4}
\]
Apply (2) to \(E\) and the nef \(L\). Its left side is nonnegative. Equation (1) makes the right side \(-4[Z]_1L\). Every curve in \(Z\) is vertical: \(f\) is smooth over a dense open in the base and (3) is surjective to a line away from the critical locus there. Each such curve has strictly positive \(L\)-degree by relative ampleness, and all its multiplicities in \([Z]_1\) are positive. Thus \([Z]_1=0\), \(Z\) has dimension at most zero, and \(\Delta(E)L=0\). Equality of one numerical intersection has forced absence of curve support here because the cycle is effective and its support consists entirely of those positive-degree curves.

At a simple fibre, \(Z\) detects precisely the singular points of its reduction. At a double value take a local analytic square root of \(u\), replace \(g\) by \(w=\sqrt u\,g\), and use \(t=w^2\). The divided map is a unit times \(dw\), so it detects precisely the singular points of \(w=0\). Every reduced fibre is an integral Cartier surface, Cohen–Macaulay and now regular in codimension one. Serre's criterion gives normality. This proves the support assertion on \(X\) prior to any cover.

The same computation gives an exact zero-dimensional count. The divided differential is a section of the rank-three bundle \(\Omega_X^1\otimes J\). Its isolated nonempty zero schemes are local complete intersections since each is defined by three components in a regular three-dimensional local ring with finite quotient. Their lengths sum to the top Chern number, also when the set is empty. At a point of a reduced fibre these components are the derivatives of its local equation \(t\). At a double value they are those of \(w\) times a unit. Each length is the Milnor number of the reduced surface hypersurface singularity. With \(c_1(X)=0\) and \(c_1(J)^2\equiv0\), the Chern-root formula gives
\[
          \sum_{x}\mu_x = \int_X c_3(\Omega_X^1\otimes J)
               =-\int_X c_3(X)+c_2(X)(2F-D_*).                     \tag{5}
\]
Under (1), \(\int_X c_3(X)=0\). If it were nonzero, Lazić–Oguiso–Peternell, Theorem 1.3, would make \(L\) semiample, while Oguiso's numerical-dimension-two \(c_2\)-contraction obstruction, Corollary (3.2), requires \(\rho(X)\ge3\) in that case. Since \(c_2(X)F=24\) and \(c_2(X)D_*=12\) in the double case, (5) gives the claimed 48 and 36. It records no multiplicity of a moduli divisor.

## 3. The reduced pencil, including its tangent sheaves

If \(D_*=0\), set \(W=X,\ C=B,\ p=f,\ \pi=\operatorname{id}\) and \(q=1\). Otherwise take the quadratic morphism \(\rho:C\to B\) branched at the double value \(b_0\) and at one smooth K3 value \(b_1\). Write \(a_i\) for the points above them. Both base curves are projective lines. Let \(W\) be the normalization of the dominant base change, \(\pi:W\to X,\ p:W\to C,\ q=2\). Geometric generic integrality gives a field of the asserted degree at the generic point. At \(b_0\) the normalization in local coordinates is \(v^2=u,\ s=vg\), where \(s^2=t=ug^2\). It is étale over \(X\) there, including at the isolated singular points of the reduction. At \(b_1\) it is the ordinary base change of a smooth morphism, with simple ramification over the smooth fibre. Away from the two values it is étale. Hence \(W\) is smooth and projective. Its fibres over \(C\) are reduced and connected, the latter by Stein factorization and geometric integrality of the generic fibre. In particular \(p^{-1}(a_0)\to D_*\) is a connected étale double cover of a **now established normal** surface, so it too is normal and integral. Every other fibre is integral and normal as well. None of these deductions assumes that \(W\) has Picard rank two or is simply connected.

Write \(M\) for the line on \(C\) with \(\omega_{W/C}=p^*M\), namely \(M=\mathcal O_B(2)\) in the identity case or \(M=\rho^*\mathcal O_B(2)(-a_0)\) in the quadratic case. In the latter case \(K_W=\pi^*K_X+R=R\) with \(R=p^{-1}(a_1)\), and Hurwitz on \(C\) gives the expression for \(M\). Thus \(m_H:=\deg M\) is respectively 2 or 3. We will use
\[
 c_1(W)\text{ is vertical},\qquad
 c_2(W)=\pi^*c_2(X)\ \text{numerically},\qquad P:=\pi^*L
 \text{ is nef and relatively ample}.                              \tag{6}
\]
For the Chern equality, \(T_W\to\pi^*T_X\) is injective with cokernel on \(R\) identified with the pullback of the tangent line to \(B\) at \(b_1\). Local coordinates for the simple base ramification give this description globally along \(R\). This line on \(R\) is trivial, and \(\operatorname{ch}_2(\mathcal O_R)=-R^2/2=0\). The squared first Chern classes of both tangent bundles also vanish numerically. In particular \(c_2(W)P=0\). Finite pullback preserves nefness, and every curve in a \(p\)-fibre maps finitely onto a curve of positive \(L\)-degree in the corresponding fibre downstairs. Relative ampleness also follows by finite pullback of \(L+F\) and a base twist.

Let \(\mathcal T=\ker(T_W\to p^*T_C)\). All \(p\)-fibres are reduced with at most isolated hypersurface singularities, so the differential has only a finite critical scheme. The calculation (3)–(4) on \(W\) now gives \(c_1(\mathcal T)\) vertical, \(c_2(\mathcal T)=c_2(W)\) numerically and
\[
                            \Delta(\mathcal T)P=0.                   \tag{7}
\]
Here \(c_1(W)\) may be nonzero, but its product with \(c_1(p^*T_C)\) is zero.

**Proposition 3.1.** For each closed fibre \(i:S\hookrightarrow W\), \(T_S=\mathcal Hom(\Omega_S^1,\mathcal O_S)\) is slope semistable on the polarized normal surface \((S,P|_S)\).

*Proof.* By adjunction \(\omega_S=\mathcal O_S\). The tangent sheaf is reflexive and its determinant is trivial, by restriction to the smooth locus and reflexive extension. The natural restriction map \(\mathcal T|_S\to T_S\) differentiates functions on \(S\) and is an isomorphism on \(S_{\rm reg}\). In particular it is an isomorphism at each codimension-one point of \(S\). We require no isomorphism at its isolated singularities.

A destabilizing saturated rank-one subsheaf of \(T_S\) would produce a torsion-free rank-one quotient of negative \(P|_S\)-degree. For such sheaves on a normal surface the degree is the degree of the corresponding Weil divisor class against the ample Cartier polarization. Compose with \(\mathcal T|_S\to T_S\), and write \(Q\) for the image. It has the same rank and first Weil Chern class as the chosen quotient since they coincide outside finitely many points. Take the elementary modification on the given total space
\[
              0\longrightarrow \mathcal T^{-}\longrightarrow\mathcal T
                    \longrightarrow i_*Q\longrightarrow0 .          \tag{8}
\]
On \(S_{\rm reg}\) off finitely many further points both \(\mathcal T\) and \(Q\) are bundles of ranks two and one on their respective spaces. A local basis for the surjection along the Cartier divisor exhibits its kernel there as the sum of a line and the ideal of the divisor times a line. It follows that \(\mathcal T^{-}\) is locally free outside finitely many points on \(W\). On a different smooth K3 fibre it restricts to the unchanged K3 tangent bundle, so Lemma 2.1 gives \(\Delta(\mathcal T^{-})P\ge0\).

To check the sign in (8), \(\operatorname{ch}_1(i_*Q)=[S]\), and
\[
   \operatorname{ch}_2(i_*Q)\cdot H
       = c_1(Q)\cdot H|_S-\tfrac12 S^2H
       = c_1(Q)\cdot H|_S                                             \tag{9}
\]
for every Cartier divisor \(H\) on \(W\). For an ample \(H\), restrict to a general smooth member of a sufficiently high multiple. Its intersection with \(S\) is a smooth curve avoiding all singular and nonfree points. The first equality follows on that curve in the smooth surface from the Cartier immersion formula \(\operatorname{ch}(i_*Q)=i_*(\operatorname{ch}(Q)\operatorname{td}(N_i)^{-1})\). The restriction is Tor independent since the test surface cuts a nonzerodivisor on \(Q\). Division by the multiple and linearity prove (9) for arbitrary \(H\). In particular finite residual lengths at the surface singularities do not enter this calculation.

Both \(c_1(\mathcal T)\) and \(S\) are vertical with zero pairwise products. Applying the second expression for \(\Delta\) in §2 and (9) gives
\[
       \Delta(\mathcal T^{-})P-\Delta(\mathcal T)P
                         =4\,c_1(Q)\cdot P|_S.                        \tag{10}
\]
The right side is negative while (7) makes the left side nonnegative. This excludes the quotient and proves semistability. \(\square\)

This conclusion applies to \(T_S\) on the actual étale cover of \(D_*\), not to an assumed K3 tangent on the generally different downstairs double reduction. As a local check, a singular point of \(D_*\) produces two points with the same Milnor number on the cover. A smooth branch fibre produces no critical points. Formula (5) deliberately counts on the original threefold.

## 4. Polarized deformations of the isolated surface fibres

Let \(S\) be any one of the reduced normal fibres of \(p:W\to C\). Flatness, connectedness and adjunction give
\[
 \chi(\mathcal O_S)=2,\quad h^0(\mathcal O_S)=h^2(\mathcal O_S)=1,
 \quad h^1(\mathcal O_S)=0,\quad \omega_S\simeq\mathcal O_S .
\]
The ambient \(W\) is smooth, so all its surface singularities are isolated two-dimensional hypersurface germs in three variables. Each smooth fibre already satisfies these assertions.

**Lemma 4.1.** For this \(S\),
\[
               h^0(T_S)\le2,\qquad H^0(S,\Omega_S^1)=0.             \tag{11}
\]
The second assertion concerns Kähler differentials.

*Proof of the first assertion.* The degree of the determinant of \(T_S\) is zero. A nonzero global vector field has no divisorial zeros. Indeed the rank-one saturation of its image in \(T_S\) has reflexive hull \(\mathcal O_S(D)\) with \(D\) its effective divisorial zero cycle. A nonempty \(D\) has positive degree against \(P|_S\), contrary to Proposition 3.1. If all global sections are generically dependent on a fixed nonzero section \(v\), then any global section \(w\) is \(av\) for a rational function \(a\). At every height-one point \(v\) is primitive in a free module over the DVR, so \(a\) is regular there. Normality and projectivity give \(a\in\mathbb C\). If \(v,w\) are generically independent, their wedge is a nonzero constant section of \(\det T_S=\mathcal O_S\). They identify \(\mathcal O_S^2\) with \(T_S\) off the singular points, and the identification extends by reflexivity of both sheaves. There are then exactly two independent sections. This argument requires no classification of surface group actions or any assertion that the tangent sheaf of a singular hypersurface could be free.

*Proof of the second assertion.* In the local hypersurface presentation the conormal relation gives \(0\to\mathcal O_S\to\mathcal O_S^3\to\Omega_S^1\to0\). The first arrow is injective since \(S\) is integral and generically smooth. The depth lemma gives depth at least one at each isolated singular point. As \(\Omega_S^1\) is locally free elsewhere it has no torsion. It therefore suffices to check that every global Kähler differential pulls back to zero on a projective resolution \(\nu:\widetilde S\to S\) with connected simple normal crossing exceptional fibres.

In the analytic exponential sequence the map on global units from \(H^0(\mathcal O_S)=\mathbb C\) to \(H^0(\mathcal O_S^*)=\mathbb C^*\) is onto. Consequently \(H^1(S,\mathbb Z)\) injects into \(H^1(S,\mathcal O_S)=0\). Finite triangulability and the universal coefficient theorem give \(H^1(S,\mathbb C)=0\). The pullback to \(\widetilde S\) of a global Kähler one-form is a closed holomorphic form on the smooth projective surface. On each exceptional component it vanishes as a pulled-back differential because the component maps to a point. The cohomology class restricts to zero on each complete exceptional fibre as well. One can represent a loop on the simple normal crossing curve by a concatenation of paths on its components, and integrate the form on these paths. This also accounts for cycles in the dual graph.

By the low-degree Leray sequence for \(\nu\), \(\nu_*\mathbb C=\mathbb C\) and proper base change, the kernel of
\[
 H^1(\widetilde S,\mathbb C)\longrightarrow
       H^0(S,R^1\nu_*\mathbb C)
\]
is the image of \(H^1(S,\mathbb C)=0\). The preceding restrictions show that the class is zero in that kernel. The natural map from holomorphic one-forms on the smooth projective \(\widetilde S\) to \(H^1(\widetilde S,\mathbb C)\) is injective by Hodge theory. Thus the form vanishes on \(\widetilde S\), hence on \(S_{\rm reg}\) and then on \(S\). This proof does not discard reflexive one-forms defined only across the regular locus. \(\square\)

**Lemma 4.2.** Embed \(S\) by the complete very ample system \(H_S=kA_S\), with \(k\) sufficiently divisible and large and \(A_S\) an ample line bundle. At this point of the Hilbert scheme the chart is smooth. The differential of the map of its analytic germ to the product of the local miniversal hypersurface deformation bases has cokernel of dimension at most \(h^0(T_S)\le2\).

*Proof.* Choose \(k\) so that \(H^{>0}(H_S)=0\). Duality gives \(H^1(-H_S)=0\). Write \(\mathbb P\) for the projective space of the embedding and \(N\) for its normal bundle. The embedding is regular since \(S\) is lci over \(\mathbb C\) and \(\mathbb P\) is smooth. Its usual conormal sequence is exact on the left by generic smoothness, injectivity generically between the first two terms, and local freeness of the first. We claim \(H^1(S,N)=0\). By Serre duality for this projective Gorenstein surface it suffices to show \(H^1(N^\vee)=0\). In
\[
 0\longrightarrow N^\vee\longrightarrow \Omega^1_{\mathbb P}|_S
                 \longrightarrow \Omega_S^1\longrightarrow0
\]
the last sheaf has zero \(H^0\) by (11). The Euler sequence identifies \(H^1(\Omega^1_{\mathbb P}|_S)=\mathbb C\), generated by the hyperplane class, since \(H^0(-H_S)=H^1(-H_S)=0\). Its image in \(H^1(\Omega_S^1)\) is nonzero. Restrict further to the cotangent bundle of a smooth ample curve in \(S_{\rm reg}\) avoiding all isolated singularities. There it is \(c_1(H_S|_{\rm curve})\), of strictly positive degree. Hence \(H^1(N^\vee)=0\) and the claim follows. The standard embedded lci lifting criterion now gives a smooth Hilbert scheme at \([S]\): local embedded liftings over a square-zero extension exist in equations and their gluing obstruction lies in \(H^1(N)\).

Put \(T^1=\mathcal Ext^1_S(\Omega_S^1,\mathcal O_S)\), of finite length, and let \(Q_0\) be the image of \(T_{\mathbb P}|_S\to N\). Dualizing gives the two exact sequences
\[
 0\to T_S\to T_{\mathbb P}|_S\to Q_0\to0,\qquad
 0\to Q_0\to N\to T^1\to0.                                         \tag{12}
\]
The Euler sequence and the high embedding give \(H^1(T_{\mathbb P}|_S)\simeq H^2(\mathcal O_S)=\mathbb C\) and \(H^2(T_{\mathbb P}|_S)=0\). The map \(H^1(T_S)\to H^1(T_{\mathbb P}|_S)\) is onto. To see this, pull back the Euler extension along \(T_S\to T_{\mathbb P}|_S\). This extension of \(T_S\) by \(\mathcal O_S\) is locally split, because the original Euler sequence is split locally with locally free quotient. Its class in \(H^1(T_S^\vee)\subset\operatorname{Ext}^1_S(T_S,\mathcal O_S)\) is nonzero: on the smooth open its transition cocycle is, up to sign, \(d\log\) of the transition functions of \(H_S\), which maps on the smooth curve above to its nonzero first Chern class. The connecting map to \(H^2(\mathcal O_S)\) is cup product with that extension. By Serre duality the pairing of \(H^1(T_S)\) with \(\operatorname{Ext}^1_S(T_S,\omega_S)\) is perfect, so the connecting map is nonzero as asserted.

Finally on \(S_{\rm reg}\) a nowhere-zero two-form identifies \(T_S\) with \(T_S^\vee\), and both sheaves are reflexive on the normal surface, giving the identification globally. It does not identify the possibly smaller \(\Omega_S^1\) with \(T_S^\vee\). Serre duality gives \(h^2(T_S)=h^0(T_S)\). From (12), the preceding surjectivity and \(H^1(N)=0\),
\[
 \operatorname{coker}\big(H^0(N)\to H^0(T^1)\big)
       \simeq H^1(Q_0)\simeq H^2(T_S),\qquad
       \dim\operatorname{coker}\le2.                                 \tag{13}
\]
In local hypersurface equations this arrow sends the embedded first-order perturbation to its class modulo the equation and its derivatives. Therefore (13) gives the differential of an inducing map to the product of local miniversal analytic bases, whose tangent spaces are their Tjurina algebras. Those bases are smooth. The map need not itself be a submersion. \(\square\)

**Proposition 4.3.** In an analytic neighbourhood of this embedded \(S\) in its smooth Hilbert chart, the locus with a non-ADE singularity has codimension at least two. At the general member of every singular-fibre divisor through \([S]\), the isolated singularities may be taken of type \(A_n\) (including nodes).

*Proof.* For an isolated surface hypersurface in three variables, consider the locus in its smooth miniversal base where some singular point has Hessian rank at most one. This locus has codimension at least four. To verify it, augment the Tjurina-basis unfolding with redundant parameters for all polynomials of degrees at most two in the three ambient variables. The augmented base maps submersively to the miniversal base at the distinguished point, since its first-order map contains the complete Tjurina basis. Local contact equivalence of the unfolded germs preserves Hessian rank at a singular point.

In the augmented family, for a fixed moving ambient point \(x\), the equation and its three derivatives give four independent conditions on the coefficients. Once the value and gradient have been prescribed, the quadratic polynomials in the variables centred at \(x\) realize every symmetric three-by-three Hessian matrix there. The locus of symmetric matrices of rank at most one has dimension three in dimension six, as seen from matrices \(v v^{\rm t}\) over \(\mathbb C\). Thus the fixed-point conditions together have codimension seven. Allowing \(x\) to move adds three dimensions, giving the asserted codimension four on the augmented base and hence on the miniversal base. Work with small representatives of these germs: the relative singular scheme is finite over the germ near the original isolated singularity, and the image in parameter space of the indicated closed incidence has the same dimension bound. The union over a finite collection of singularities in the product of miniversal bases still has codimension at least four. Off the chosen neighbourhoods properness and smoothness at the original points exclude new singularities after shrinking the Hilbert chart. We can also shrink to normal integral lci fibres, using openness of these fibre properties.

At a remaining singular point of Hessian rank at least two, the complex analytic splitting lemma writes the local equation as \(x^2+y^2+b(z)\). For an isolated singularity \(b(z)\) has finite order at least two and can be taken equal to a power of \(z\) in an analytic coordinate. The singularity is then \(A_n\). In particular our bad locus includes every non-ADE point, without an assumption about its log-canonical threshold or modality.

Let \(G:\mathcal H\to V\) be an inducing map from the smooth Hilbert germ to the product of smooth miniversal bases, with differential of corank \(\delta\le2\) by (13). In local coordinates choose \(\delta\) complementary target tangent vectors and augment \(G\) to \((x,u)\mapsto G(x)+\sum_{\ell=1}^{\delta}u_\ell v_\ell\). This is submersive near the central point by the holomorphic implicit function theorem. The inverse image of the codimension-four locus in \(\mathcal H\times\mathbb C^\delta\) has codimension at least four. Intersecting that inverse image with \(u=0\) bounds its dimension by \(\dim\mathcal H+\delta-4\), hence its codimension in \(\mathcal H\) is at least \(4-\delta\ge2\). This uses only an upper bound on dimension under restriction, and does not assume transversality of the original map. Since a smoothing to a smooth K3 exists in the original family, the smooth-fibre open in the relevant irreducible neighbourhood is nonempty. The divisor statement follows. \(\square\)

The distinction between the two codimensions is essential. The locus of any nonnode has only a codimension-two estimate in the full miniversal space. It would not suffice to subtract a tangent defect of two from that estimate. Allowing all \(A_n\) at a general divisorial point provides the required codimension four before restriction.

## 5. An extension statement for actual determinant lines

Let \(A\) be a Cartier extension on \(X\) of the primitive geometric polarization \(h\). For clarity, invariance of \(h\) follows since \(L\) fixes its ample ray and the primitive generator of that ray is unique. A Galois-invariant geometric line on the smooth generic fibre over \(K=\mathbb C(t)\) has its descent obstruction in \(\operatorname{Br} K=0\) by Tsen. A divisor representative on the generic fibre extends by closure to a Cartier divisor on the smooth \(X\). The restriction map from the rank-two numerical space has rank one and its kernel is spanned by \(F\) (a positive polarization is in the image). Hence, numerically,
\[
              A=aL+bF,\quad a>0,\quad
              A^2F=d,\quad A^3=3db,\quad c_2(X)A=24b.               \tag{14}
\]
Relative ampleness follows by an ample base twist. Write \(A'=\pi^*A\). Each \(jA'\) for \(j>0\) is \(p\)-ample and, after adding a sufficiently large base twist and subtracting \(K_W\), becomes ample on \(W\). Kodaira vanishing, followed by Leray and Serre vanishing on \(C\) for twists of the higher direct images, gives \(R^{>0}p_*(jA')=0\). For example a nonzero positive higher direct image would have nonzero global sections after a large twist, contrary to this Kodaira vanishing. The Cartier fibre sequences give \(H^{>0}(S,jA'|_S)=0\) on each actual scheme fibre of \(p\). Cohomology and base change thus give the vector bundles and the Hodge line
\[
     V_j=p_*(jA'),\quad r_j=\operatorname{rk} V_j=2+d j^2/2,\qquad
     \Lambda=p_*\omega_{W/C}=M.                                     \tag{15}
\]
These ranks are calculated on the smooth K3.

Take integers \(\beta,e_1,\ldots,e_s\) of finite support with
\[
                    \sum_{j=1}^s j r_j e_j=0 .
\]
Consider the functorial determinant expression
\[
                 \mathcal N=\Lambda^\beta
                          \bigotimes_{j=1}^s(\det V_j)^{e_j}.        \tag{16}
\]
On the stack of smooth primitively quasi-polarized K3 surfaces of degree \(d\) use the analogous direct images in (15). Positive powers of a big and nef polarization on a smooth K3 have vanishing higher cohomology. The weight condition makes (16) independent of changing a representative of the relative polarization by a line from the base. Suppose a positive power \(\mathcal N^n\) on that stack has a regular section \(\tau\) nonzero at the geometric generic period of our original family.

**Proposition 5.1.** The pullback of \(\tau\) from the smooth locus of \(p\) extends to a section of the same positive power of the actual line (16) over all of \(C\).

*Proof at ADE traits.* At a smoothing with an ADE fibre, even when the threefold of the smoothing is not smooth, the Brieskorn–Tjurina simultaneous resolution after a finite base change gives a smooth K3 family and a proper morphism to the base-changed family, exceptional only along curves over the isolated surface singularities. Locally the required statement is Morrison's simultaneous resolution Corollary 1. For the finitely many different points one can take a common finite cover of the analytic disk and glue the local modifications to the identity on the complement. One may use the analytification of the quasi-polarized moduli section on this disk. For an algebraic transversal, the formal modifications can alternatively be realized in a proper algebraic space by Artin's existence theorem, as in the proof of Hassett–Tschinkel, Proposition 7 and the ADE example following it. The original family at such a trait is flat Gorenstein lci with smooth generic fibre. The base-changed total space is lci and nonsingular outside points of the central surface singular locus and is therefore normal. Its birational resolution therefore has structure-sheaf pushforward equal to its structure sheaf. Pull \(A'\), or the corresponding polarization in a local family, up to the resolution. The direct images of each \(jA'\) agree with those from below by projection formula and cohomology base change. The relative dualizing lines agree off the exceptional curves and hence on the full smooth resolved total space by codimension two. Thus the Hodge lattices agree as well. The pulled-back line is big and nef on every resolved fibre, and primitivity of its generic class persists in the integral local system of the smooth K3 family. The given regular quasi-polarized moduli section is consequently regular on the cover with exactly the determinant lattices in (16). The ramification index multiplies the order on the original disk by a positive integer. This proves nonnegative order downstairs.

*Proof at any remaining normal hypersurface fibre.* Fix \(S\) and choose \(k\) large for its complete embedding by \(kA'|_S\) in Lemma 4.2 and for relative very ampleness and base change near this fibre in the supplied pencil. A frame of \(p_*(kA')\) gives the map of the original local family to the Hilbert chart. We explain how to carry the lower-degree root onto this chart.

Over the strict henselization at its Hilbert point, proper base change for \(\mu_k\) identifies the \(H^2\) and \(H^1\) of the universal proper family with those of its closed fibre. The obstruction in \(H^2(\mu_k)\) to a \(k\)-th root of the hyperplane is zero since the required root exists on \(S\). A root on the strict-local family follows from the Kummer sequence. Its difference from the specified root on \(S\) lies in \(\operatorname{Pic}(S)[k]\). Lift a corresponding \(\mu_k\)-torsor using \(H^1\) and twist to choose precisely that root. By finite presentation the chosen line and its power isomorphism descend to a pointed étale neighbourhood of the Hilbert point. On the strict-local actual smoothing, two such roots agreeing on \(S\) agree up to isomorphism: their torsion difference is represented by a \(\mu_k\)-torsor and the \(H^1\)-comparison is injective, with \(\mathcal O_S^*(S)=\mathbb C^*\) \(k\)-divisible. This verifies the root comparison on the trait, and the weight condition in (16) also removes any base scalar ambiguity.

Shrink the resulting regular chart so its fibres are integral normal lci surfaces and \(H^1(\mathcal O)=0\). Constancy of \(\chi=2\) and duality then give \(h^0(\omega)=1\) fibrewise. The evaluation from the Hodge line to the relative dualizing sheaf, understood after pullback, is an isomorphism on the original \(S\), and remains an isomorphism near it by properness. We may also ensure the finite list of positive direct images in (16) are bundles commuting with base change using their higher-cohomology vanishings at \(S\). The lifted root is relatively ample after shrinking. On smooth members it is primitive. Indeed the connected smooth-fibre open of an irreducible chart has locally constant divisibility of an integral polarization in the smooth K3 cohomology local system, and the original smoothing supplies a smooth fibre with the specified primitive class.

The smooth-fibre open of this regular chart now carries the section, so it is a rational section of the actual determinant expression on the chart. It is generically nonzero because its pullback to the supplied original smoothing is nonzero generically. A prime divisor whose general fibre is smooth has no pole. At any divisor of singular fibres through the chart point, Proposition 4.3 gives only ADE singularities at the general parameter. A general transverse analytic disk through a smooth closed point of this divisor can avoid all other divisors in question and can have smooth generic surface. The disk order of a nonzero rational section then equals its order along this prime. The preceding ADE argument gives nonnegative order. The codimension estimate obtained analytically suffices for these algebraic divisors, since a complex algebraic divisor through the point has analytic germs of codimension one there. On a regular local ring a rational section of a line bundle with nonnegative orders at all height-one primes is regular. Pull it back along the original trait, where the identified root, section bundles and Hodge line are the actual ones. It agrees on the smooth generic fibre with the supplied \(\tau\), so its order at the central fibre is nonnegative, including for arcs tangent to the higher-codimension bad set. This proves the proposition. \(\square\)

This extension uses codimension on a larger space of polarized deformations through the actual fibre. It makes no assertion that a fixed original smoothing meets a singularity stratum transversely, or that a special surface itself admits a simultaneous resolution to smooth K3 fibres after finite base change.

## 6. The degree of the transferred line

For the lci morphism \(p\), \(T^{\rm vir}_{W/C}=[T_W]-[p^*T_C]\) has \(c_1=-p^*c_1(M)\) and \(c_2=c_2(W)\) numerically since all products of the vertical first Chern classes vanish. Grothendieck–Riemann–Roch applied on the complete smooth base to the actual bundles (15) gives
\[
 \deg V_j={j^3\over6}(A')^3+{j\over12}c_2(W)A'
                       -{r_j\over2}m_H
          =qbjr_j-{r_j\over 2}m_H.                                 \tag{17}
\]
Indeed the linear terms involving the relative first Chern class have coefficients \(j^2 d/4\) and \(24/24\) against \(-M\). The latter \(24\) comes from integration of \(c_2\) on a smooth K3 fibre. In the second equality we used (6), (14), the projection formula and \(r_j=2+d j^2/2\). Thus whenever the nonvanishing and section hypotheses of Proposition 5.1 hold,
\[
    \deg_C\mathcal N=
      \left(\beta-\tfrac12\sum_j r_j e_j\right)m_H\ \ge0,\qquad
                  \beta\ \ge\ \tfrac12\sum_j r_j e_j .              \tag{18}
\]
In (18) the term \(qb\sum_j j r_j e_j\) cancels by the weight condition. The inequality uses \(m_H=2\) or 3. It is uniform in primitive degree, in the multiplicity of the line \(L|_Y\), and in the singularities of the original scheme fibres.

One way to express the remaining moduli test is with \(g=1+d/2\) and \(\gamma=\kappa_{3,0}-(g-1)\kappa_{1,1}/4\) on smooth quasi-polarized K3 moduli. The right side of (17) assigns zero to this normalized kappa combination and assigns \(m_H\) to \(\lambda\). These two rational classes are expressible through the determinants of the first two positive direct images and \(\Lambda\) by smooth GRR: after adding \(r_j\lambda/2\) the coefficients of \((\kappa_{3,0},\kappa_{1,1})\) are \((j^3/6,j/12)\), independent for \(j=1,2\). Consequently an effective rational class \(a\lambda+b'\gamma\) with support missing the geometric generic period must have \(a\ge0\). Here effectivity means a rational Picard-class identity with an actual effective divisor, so a positive multiple gives a section. The support condition cannot be dropped. For example the all-genus rank-at-most-four quadric class of Farkas–Rimányi, Theorem 1.3, is a positive constant times \((2g-1)\lambda+2\gamma/(g+1)\) for \(g\ge4\). Its \(\lambda\)-coefficient has the allowed sign. Generation of the tautological ring by Noether–Lefschetz classes in Pandharipande–Yin likewise supplies no sign for an arbitrary resulting linear combination.

## 7. Primitive square eight on the original threefold

Assume \(d=8\). We recall why the *actual generic period* avoids the divisors needed here. The invariants of the finite Galois action on \(\operatorname{Pic}(Y)\), for \(Y\) the geometric generic K3, are exactly \(\mathbb Zh\). A finite set of generators is defined over a common finite extension. An invariant rational class has a multiple descending by the norm, whose divisor closure is Cartier on \(X\). Since \(F\) is killed by restriction, the rank of the invariant lattice is at most one and \(h\) supplies the primitive invariant. For any divisor class outside \(\mathbb Zh\), write its distinct conjugates \(D_1,\ldots,D_k\), \(a=hD_i,\ v=D_i^2\). Their sum is \((ka/d)h\) with \(d/\gcd(d,a)\mid k\). Each nonzero difference is integral, perpendicular to \(h\), even and negative by Hodge index. It cannot have square \(-2\), since Riemann–Roch and duality would make one sign effective and \(h\) is ample. Thus every such difference has square at most \(-4\). Squaring the sum and using \(D_i D_j\ge v+2\) gives
\[
                    a^2-dv\ge 2d(1-1/k).
\]
For \(v=0,\ a=1,2,3\) this gives lower bounds \(14,12,14\) respectively instead of \(1,4,9\). The generic period therefore avoids the three reduced divisors \(P_1,P_2,P_3\) of an isotropic class of those degrees and the reduced perpendicular-root divisor \(S_{\rm nod}\). These are geometric conditions, preserved by the preliminary base extension.

On the smooth quasi-polarized K3 stack in degree eight write \(K_8=\kappa_{1,1}-\kappa_{3,0}\). Marian–Oprea–Pandharipande, *Segre classes and Hilbert schemes of points*, §4.4.4, Proposition 4 give
\[
 \tfrac83 K_8-24\lambda+24P_1+4P_2-S_{\rm nod}=0,\qquad
 -\tfrac{128}{3}K_8+424\lambda-440P_1-92P_2-8P_3+15S_{\rm nod}=0 .
\]
All symbols on the right denote Chow divisor classes. The authors' companion *Divisor calculations over the moduli of K3 surfaces*, §0.2, explicitly takes the divisors reduced, with \(P_1\) included in \(P_2\) and \(P_3\) by multiples of an elliptic class. Their differences are effective Cartier divisors on the smooth stack. Elimination gives
\[
 \begin{split}
 40\lambda&=56P_1+28P_2+8P_3+S_{\rm nod},\\
 5K_8&=18P_1+24P_2+9P_3+3S_{\rm nod},\\
 4(23K_8-102\lambda)
     &=156(P_2-P_1)+84(P_3-P_1)+45S_{\rm nod}.                    \tag{19}
 \end{split}
\]
The generic-period condition just proved ensures that the canonical section on the right of the last identity is nonzero on this pencil.

For the smooth stack, GRR with \(r_1=6,r_2=18\) gives \(K_8=18c_1(V_1)-3c_1(V_2)+27\lambda\). Integral weights representing \(23K_8-102\lambda\) in (16) are
\[
                       e_1=414,\qquad e_2=-69,\qquad \beta=519.
\]
The scalar weight is \(414\cdot6-69\cdot2\cdot18=0\). By (19) and \(\operatorname{Pic}_{\mathbb Q}=A^1_{\mathbb Q}\) on this smooth stack, there is a fixed positive power of \(\mathcal N\) carrying the regular section just described. Fix any isomorphism after clearing denominators and torsion. Proposition 5.1 now applies to that particular section. However
\[
       \beta-\tfrac12(r_1 e_1+r_2e_2)
          =519-\tfrac12(2484-1242)=-102.
\]
Its actual line has degree \(-102m_H\) by (18), strictly negative in both cases. A positive power of a negative-degree line on a complete curve cannot have a generically nonzero regular section. This proves the claimed exclusion in every primitive square-eight configuration of the original threefold.

Equivalently the degrees before substituting (14) give
\[
         \deg\mathcal N
              =23q\big(c_2(X)A-A^3\big)-102m_H.
\]
The setup (1) is what supplied normality and fibre-tangent semistability in §§2–3. The equality \(c_2(X)A=A^3\) is forced by (14) at \(d=8\), even when a primitive relative extension is not on the absolute null ray. Accordingly this proof does not assert the same sign conclusion for every rank-two threefold with an arbitrary relative polarization and arbitrary nonnormal fibres after omitting (1).

As an arithmetic check, the smooth \((2,2)\) divisor in \(\mathbb P^1\times V\) obtained from a general pencil of quadrics on a smooth intersection \(V\subset\mathbb P^5\) of two quadrics by a quadratic base cover branched at smooth values has the hyperplane data \(A^3=8,\ c_2(X)A=56\), as calculated in round 017, §5. It has reduced fibres and \(m_H=2\). The degree formula yields \(23\cdot48-204=900\). The independently tabulated complete-intersection test in Marian–Oprea–Pandharipande §0.4.4 has \(4\cdot900=45\cdot80\) in (19). This checks coefficient normalizations on a family with a nonzero Chern pairing, without presenting such a family as a realization of (1).

## 8. Positive variation in every polarization degree

The Milnor budget has a further consequence independent of §§4–7. Let \(L^{ss}_{W/C}\) denote the semistable part in Fujino's canonical bundle formula for the polarized K3 fibration \(p\). This is a rational divisor class on the complete curve. We obtain
\[
           \deg L^{ss}_{W/C}\ \ge\ \tfrac14 m_H\ >0.                 \tag{20}
\]
In particular the period map of every hypothetical pencil satisfying (1) is nonconstant. The entire isotrivial branch left conditional in round 017, including a nonabelian descent group and geometric Picard rank at least 13, is excluded. This conclusion does not identify the varying generic fibre by its degree.

First consider an isolated singular point \(x\) of a reduced surface hypersurface \(v=0\) in a smooth complex threefold, with Milnor number \(\mu>0\). Cluckers–Kollár–Mustaţă, *The log canonical threshold and rational singularities*, Corollary 1.6, gives the local inequality \(\widetilde\alpha_x(v)^3\mu\ge27/8\) for its minimal exponent. The comparison \(\operatorname{lct}_x(v)=\min(1,\widetilde\alpha_x(v))\) therefore gives
\[
  0\le1-\operatorname{lct}_x(v)
       \le\max\{0,1-3/(2\mu^{1/3})\}\le {\mu\over32}.                \tag{21}
\]
For the last numerical inequality set \(y=\mu^{1/3}\). Then
\(y^4-32y+48=(y-2)^2(y^2+4y+12)\ge0\), which gives
\(1-3/(2y)\le y^3/32\). The zero in the maximum is bounded as well. To check the constants in the cited input, its proof uses their inequality \(\widetilde\alpha_x(v)\ge\operatorname{lct}_x((v)+J_v^2)\) and the multiplicity inequality of de Fernex–Ein–Mustaţă for this primary ideal. Since \(J_v\) is generated by the three partial derivatives and is a parameter ideal at the isolated critical point, \(e(J_v)=\ell(\mathcal O/J_v)=\mu\), and \(e((v)+J_v^2)\le e(J_v^2)=8\mu\). With \(\operatorname{lct}(\mathfrak a)^3 e(\mathfrak a)\ge27\) this recovers the coefficient \(27/8\). The ambient dimension in (21) is three.

For \(t\in C\) define
\[
       b_t=1-\operatorname{lct}_{p^{-1}(t)}(W,p^*t).
\]
Here the threshold tests the entire fibre. At a reduced smooth point it equals one, and at a fibre with isolated singularities it is the minimum of one and the thresholds of the finitely many local equations. Thus \(b_t\) is the maximum of the local deficits, bounded by \(\sum_{x\in p^{-1}(t)}\mu_x/32\) by (21). The preliminary reduced pencil has
\[
                      \sum_{t,x}\mu_x=24m_H .                        \tag{22}
\]
In the identity case this is (5) with \(m_H=2\). In the quadratic case every downstairs singular point at a simple bad value has two copies, since the base cover is unramified there. Each singular point of the double reduction also has two copies by the degree-two étale map near it, with the same reduced hypersurface equation after a unit change. The second branch value is smooth. Thus the total on \(W\) is \(2\cdot36=72=24\cdot3\). Two lifted points in the same fibre count twice in (22), while its threshold still uses the maximum of their deficits.

Fujino, *A canonical bundle formula for certain algebraic fiber spaces and its applications*, Theorem 1.2, Corollary 1.3 and Definition 3.5, applies to smooth projective \(W,C\), relatively ample \(A'\), and smooth K3 fibres outside a finite simple normal crossing divisor on \(C\). The generic canonical index is one. Since \(\omega_{W/C}=p^*M\) and \(p_*\mathcal O_W=\mathcal O_C\), all the relative pluricanonical direct images are \(M^{\otimes j}\) with their natural products. In Fujino's Proposition 3.2 one can take \(L_{W/C}=M\) and auxiliary divisor zero, using a rational frame of \(M\) on \(C\) and its pullback. Hence
\[
 \deg L^{ss}_{W/C}=m_H-\sum_{t\in C}b_t
       \ \ge\ m_H-\tfrac{24m_H}{32}=\tfrac14m_H.
\]
His theorem identifies a positive integral multiple of this class with the pullback of an ample projective embedding line along the extended period map to the Baily–Borel compactification. A constant map would have degree zero. A polarized geometric generic fibre isomorphic to a polarized complex K3 becomes constant over an open set after a finite base extension, by spreading its isomorphism. Its period on the open set, and then on the complete base, would be constant. This contradiction proves the asserted exclusion. In particular a varying fibre cannot have geometric Picard rank 20: a primitive rank-20 Picard lattice leaves a zero-dimensional polarized period domain, and the geometric divisor generators are defined after a finite base extension.

The comparison with downstairs at a double fibre can also be made numerically. Let \(b_0'\) be the coefficient on the reduced fibre over \(a_0\). Étale locally \(t=w^2\) downstairs, so the original log canonical threshold there is \((1-b_0')/2\), with original discriminant coefficient \((1+b_0')/2\). At every other bad value the two lifted coefficients equal the original one, and the auxiliary smooth branch value has zero coefficient in both formulas. The downstairs Hodge line before subtracting its thresholds is \(\mathcal O_B(2)\), whereas \(m_H=3\) upstairs. These facts give
\[
                  \deg L^{ss}_{W/C}=q\,\deg L^{ss}_{X/B}.
\]
Accordingly (20) gives lower bounds \(1/2\) downstairs without a double fibre and \(3/8\) downstairs with a double fibre. It gives \(3/4\) on the reduced quadratic base in the second case.

For comparison, assume all the original threefold and K3 fibration hypotheses of §1 other than (1), and assume separately that every original reduction is normal. One may choose an arbitrary relative polarization. Formula (5) holds with the term \(-\int_X c_3(X)\) retained. The same base-change count gives \(\sum_{t,x}\mu_x=24m_H-q\int_X c_3(X)\) on the reduced pencil. Thus
\[
            \deg L^{ss}_{W/C}\ge \tfrac14m_H+
                                        \tfrac q{32}\int_X c_3(X).
\]
In this comparison class a polarized isotrivial pencil requires \(\int_X c_3(X)\le-16\) when all original fibres are reduced and \(\int_X c_3(X)\le-12\) when one is double. For (1), normality and zero third Chern number were deductions, so neither needs to be added as an independent hypothesis of (20).

## 9. Dependencies, scope and open obligation

I checked the numerical and geometric dependencies of the predecessor used here. The existence of the primitive relative extension and its independence from a base twist are verified directly in (14). The finite orbit bound is proved again before (19) using the invariant geometric Picard lattice of the **original** pencil. It is used over the original function field prior to the base change, because the invariant lattice may enlarge on a cover. The companion text to the genus-five Chow relations expressly includes the repeated isotropic classes in its reduced divisors. The integral coefficients in (19) and the GRR computation from the two actual direct images agree. The original difference \(c_2A-A^3\) and all the weights are unchanged numerically by twisting the primitive extension by a vertical rational class at degree eight. I found no correction to those hypotheses or constants.

Round 017 stopped its Hilbert argument when \(H^0(T_S)\ne0\). That vanishing was used to force full local versality, which is unnecessary for regularity along divisors. Here (13) retains the possible nonzero cokernel and Proposition 4.3 bounds its effect. The new normality argument precedes use of the étale cover of the double reduction. The old high-Picard-rank isotrivial implication in round 017 was conditional. Section 8 now excludes its premise in the original null geometry without needing its finite-group calculations. The earlier degree-four and degree-six discriminant arguments are not dependencies for §§1–8.

The next K3-pencil obligation after the previously treated primitive degrees \(2,4,6\) and this degree \(8\) result lies in **varying** primitive degrees \(d\ge10\). To use (18) one must find, in each proposed class of pencils, a determinant expression violating its numerical inequality and an actual effective moduli section nonzero at the geometric generic point. Smooth ample geometric generic K3 surfaces can have extra divisor classes with nontrivial finite orbit. Replacing them all by Picard-rank-one fibres, or deducing effectivity of a class from its membership in a Noether–Lefschetz span, would leave a real gap. A higher-degree example would still have to satisfy (1), the full hypotheses on \(X\), the exact original multiplicities, the Milnor and variation bounds, and fibre-tangent semistability on the reduced pencil.

The original absolute and relative arbitrary-dimensional A+B+C problems remain open. No effective-nef or effective-movable counterexample is realized here, no unmarked minimal-model or contraction finiteness statement is deduced in general, and no action on a non-\(\mathbb Q\)-factorial relative Cartier space is supplied.

### Primary evidence

- S.-T. Yau, *On the Ricci curvature of a compact Kähler manifold and the complex Monge–Ampère equation, I* (1978), and S. Kobayashi, *Curvature and stability of vector bundles* (1982), for the smooth-K3 stability input. V. B. Mehta and A. Ramanathan, *Restriction of stable sheaves and representations of the fundamental group*, Invent. Math. 77 (1984), 163–172, and their earlier *Semistable sheaves on projective varieties and their restriction to curves*, Math. Ann. 258 (1982), 213–224, give the large complete-system restriction results. A. Moriwaki, *Relative Bogomolov's inequality and the cone of positive divisors on the moduli space of stable curves*, Theorem A and Corollary 2.5, is applied only on the smooth test surface. [Yau](https://doi.org/10.1002/cpa.3160310304) · [Kobayashi](https://doi.org/10.3792/pjaa.58.158) · [Mehta–Ramanathan](https://doi.org/10.1007/BF01389140) · [Moriwaki](https://arxiv.org/pdf/alg-geom/9612011)
- V. Lazić, K. Oguiso and T. Peternell, *Nef line bundles on Calabi–Yau threefolds, I*, Theorem 1.3 and its following paragraphs. K. Oguiso, *On algebraic fiber space structures on a Calabi–Yau 3-fold*, Corollary (3.2). These are the two distinct previously known inputs forcing \(\int c_3=0\) under (1). [Lazić–Oguiso–Peternell](https://arxiv.org/pdf/1601.01273v3) · [Oguiso](https://doi.org/10.1142/S0129167X93000248)
- A. and D. Gourevitch, *Geometry of obstructed equisingular families of algebraic hypersurfaces*, Theorem 2.34, for the Tjurina-basis miniversal hypersurface deformation. B. Fantechi and R. M. Miró-Roig, *On the moduli space of simple sheaves on singular K3 surfaces*, §5, treat isolated lci local deformation spaces and describe polarized smoothing criteria. The bound allowing a two-dimensional tangent defect and the codimension-four Hessian calculation are proved here. D. R. Morrison, *Some remarks on the moduli of K3 surfaces*, simultaneous resolution Corollary 1, and J. Wahl, *Simultaneous resolution of rational singularities*, provide the local ADE inputs. M. Artin, *Algebraization of formal moduli. II. Existence of modifications*, Theorems 3.1–3.2, and the proof of B. Hassett–Y. Tschinkel, *Weak approximation over function fields*, Proposition 7, specify the algebraic-space version of such local modifications. The strict-local Kummer comparison uses proper base change for finite coefficients. [Gourevitch–Gourevitch](https://www.wisdom.weizmann.ac.il/~dimagur/Hypersurfaces.pdf) · [Fantechi–Miró-Roig](https://arxiv.org/abs/2403.00735) · [Morrison](https://web.math.ucsb.edu/~drm/papers/remarksK3.pdf) · [Wahl](https://www.numdam.org/item/CM_1979__38_1_43_0/) · [Artin](https://annals.math.princeton.edu/1970/91-1/p03) · [Hassett–Tschinkel](https://cims.nyu.edu/~tschinke/papers/yuri/06wa/wa5.pdf) · [Proper base change](https://stacks.math.columbia.edu/tag/095T)
- A. Marian, D. Oprea and R. Pandharipande, *Segre classes and Hilbert schemes of points*, §4.4.4, Proposition 4, and *Divisor calculations over the moduli of K3 surfaces*, §§0.2 and 0.4.4, for the Chow identities, reduced divisor convention and test pencil. G. Farkas and R. Rimányi, *Quadric rank loci on moduli of curves and K3 surfaces*, Theorem 1.3, and R. Pandharipande and Q. Yin, *Relations in the tautological ring of the moduli space of K3 surfaces*, specify the higher-degree comparison in §6. [Marian–Oprea–Pandharipande](https://mathweb.ucsd.edu/~doprea/segre.pdf) · [Divisor conventions and tests](https://mathweb.ucsd.edu/~doprea/curves.pdf) · [Farkas–Rimányi](https://arxiv.org/abs/1707.00756) · [Pandharipande–Yin](https://arxiv.org/pdf/1607.08758)
- R. Cluckers, J. Kollár and M. Mustaţă, *The log canonical threshold and rational singularities*, Corollary 1.6 and Theorem 1.2. T. de Fernex, L. Ein and M. Mustaţă, *Multiplicities and log canonical threshold*, Theorem 0.1, gives the primary-ideal multiplicity inequality. O. Fujino, *A canonical bundle formula for certain algebraic fiber spaces and its applications*, Nagoya Math. J. 172 (2003), 129–171, Theorem 1.2, Corollary 1.3, Proposition 3.2 and Definition 3.5, identifies the semistable class and its period map. [Cluckers–Kollár–Mustaţă](https://arxiv.org/pdf/2202.08425) · [de Fernex–Ein–Mustaţă](https://arxiv.org/pdf/math/0205171) · [Fujino](https://doi.org/10.1017/S0027763000008679)

One original-profile research dispatch. The immediate predecessor has 62,039 bytes, SHA-256 f5203c8f4b2c3a7c0ed73e8ebc1381b7cedc4bc936bdcc33c82e074c4da139ee. The preserved incoming independent journal has 44,601 bytes and SHA-256 60bcfe2bab5a629916b807c3363e46ccec34cec58496654532dfd00e3c6083a0.

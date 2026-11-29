# Round 011 · Embedded motion through a moving normal zero scheme

This is the eleventh actual independent round of Boss3. Its new results are candidates for nonauthor review. The complete arbitrary-dimensional absolute and relative Morrison–Kawamata effective nef and effective movable domain conjectures and both unmarked finiteness assertions remain **OPEN**.

For the first nonzero regular-jet obstruction, the next obstruction to an actual embedded K3 deformation is computed in §2, including the first-order change of the puncture. The new all-order result is §3. If the obstruction is nonzero at every point of a union of independent curvilinear double points accounting for the entire normal zero scheme, the actual Hilbert germ is a complete intersection of dimension two, allowing nilpotents. Section 4 treats the first nonzero ambient Picard restriction at any order. Section 5 gives a necessary ideal-power condition at every free order and an example where all of these conditions hold but no fifth free lift exists. No isolated projective counterexample is constructed.

## 1. The ambient fourfold, the finite obstruction space and graph jets

Let \(S\) be a smooth projective complex K3 in a smooth connected projective fourfold \(X\) with \(K_X\simeq\mathcal O_X\) and \([S]^2=0\). Fix volume forms. Set \(N=N_{S/X}\). Adjunction gives \(\det N=\mathcal O_S\), self-intersection gives \(\int_S c_2(N)=0\), and Riemann–Roch gives \(\chi(N)=4\). Suppose \(h=h^0(N)>2\). Any two normal sections have constant determinant, so generically independent ones would trivialize \(N\) and give \(h=2\). The saturated rank-one span is a line bundle \(A\) by depth two, and its determinant quotient is an ideal times \(A^{-1}\). Assume \(A\) is nef and big. Locally the inclusion is a pair \(v=(f,g)\) without a common divisor. At a zero it is a regular sequence. We have
\[
 0\longrightarrow A\xrightarrow{v}N\longrightarrow I_P A^{-1}\longrightarrow0,
 \qquad n=\operatorname{length}P=A\cdot A,\quad
 V=H^0(A)=H^0(N),\quad h=2+n/2.                                      \tag{1}
\]
The length follows from \(c_2(N)=0\). Here \(A^d\) on a sheaf denotes a tensor power. Put \(U=S\setminus\operatorname{Supp} P\). Kawamata–Viehweg and duality give \(H^1(A^{\pm d})=H^0(A^{-d})=0\) for \(d>0\). In particular regular local sections of these line bundles on a punctured surface chart extend across its deleted points by normality.

The coordinates for the embedded obstruction group and its form are
\[
 E=H^1(N)\simeq H^1(I_P A^{-1})\simeq H^0(P,A^{-1}|_P),\qquad
 (u,u')=\pm\operatorname{Tr}_P(uu'),\quad \omega_P=A^{-2}|_P.             \tag{2}
\]
Indeed \(P\) is the zero scheme of \(N A^{-1}\), so the last identity is complete-intersection adjunction. The two cohomology isomorphisms follow from (1) and the evaluation sequence. Locally the determinant preimages of a residue \(z\) on the opens \(D(f),D(g)\) differ by \(zv/(fg)\). Pairing with \(z'\) gives the duality fraction \(zz'/(fg)\) for the two-generator Koszul complex. Its trace gives (2), with a common orientation sign. Equivalently, duality for this complex identifies its middle wedge product with the determinant on \(N\), and its quotient with finite duality on the *whole* \(P\). The same calculation identifies the forget-support transgression of \(z/(fg)\) in \(H^2(S,A^{-d})\) with the functional \(s\mapsto\operatorname{Tr}_P(z\,s|_P)\) on \(H^0(A^d)\), for \(z\in H^0(P,A^{-d-2}|_P)\). The local fraction of a numerator \(z\in R\) vanishes in \(R_{fg}/(R_f+R_g)\) precisely for \(z\in(f,g)\), by the regular-sequence colon identity \(((f^{a+1},g^{a+1}):(fg)^a)=(f,g)\).

Here are the antecedents from I10 §§1–4 that enter the new calculations. A regular mapped order \(d\) is a smooth-local truncated parameter \(t\) through degree \(d\), with underlying \(S\), conormal \(A^{-1}\), and a map into \(X\) of normal derivative \(v\); base coordinates may change on overlaps. A free order is the corresponding embedded normal-direction thickening on all \(U\); it gives a section in each successive exceptional bundle over \(U\). An embedded order \(d\) is a flat subscheme in \(X_{\mathbf C[\epsilon]/(\epsilon^{d+1})}\) specializing to \(S\). At \(p\in P\) a regular mapped order may lose immersion, although an embedded graph still projects locally isomorphically to its surface base with parameter \(\epsilon\).

Fix a first failed regular order \(k\ge2\), following a regular \(F_{k-1}\). A local lift of the target map differs on overlaps by \(T_X|_S A^{-k}\); a correction by source derivatives removes the tangent directions of \(S\) and the normal line \(v(A)\). The resulting quotient cocycle is in \(I_P A^{-k-1}\). The source derivative is injective as a sheaf, including at \(P\), since its normal quotient map is \(v\). After cancelling a coboundary in that quotient, the remaining source corrections therefore satisfy the triple condition. Thus the exact obstruction is
\[
 0\ne\beta=\beta_k\in H^1(I_P A^{-k-1})
        \simeq H^0(P,A^{-k-1}|_P).
\]
Over \(U\) this obstruction is a coboundary, represented by local lifts of a finite numerator. The free order \(k\) exists uniquely up to source isomorphism there, since \(H^0(U,A^{-k-1})=0\). Choose completed local coordinates \(R[[x,y]]\), \(R=\widehat{\mathcal O}_{S,p}\), using the ambient surface coordinates as the source base. Relative to a chosen regular local prolongation, write \(b\in R\) for the transverse coefficient of this free order. It represents \(\beta_p\bmod I\), \(I=(f,g)\). Fractional correction vectors may be taken to be \(q_f=(0,b/f)\) on \(D(f)\) and \(q_g=(-b/g,0)\) on \(D(g)\); their difference is \(b v/(fg)\). A change of regular prolongation adds an element of \(I\) to \(b\).

For each \(\sigma\in V\), graphs \(t=\epsilon\sigma+\cdots\) through order \(k-1\) exist inside the previous regular mapped jet. Each successive graph error is a cocycle in \(A\), killed by \(H^1(A)=0\); changes in the base are invertible on the graph. Substitution into the mapped overlap error multiplies its highest term by \(\sigma^k\). Changes of the highest graph coefficient contribute \(v(A)\), and changes of base contribute \(T_S\). Naturality of the connecting maps for (1) identifies the *embedded* order-\(k\) obstruction in (2) with
\[
                     K_k(\sigma)=\beta\,\sigma^k|_P.                     \tag{3}
\]
The CY4 form and chart are justified in §3. Its isotropy gives \(\operatorname{Tr}_P(\beta^2\,\operatorname{Sym}^{2k}V)=0\) by polarization. For \(k=2\), direct local gluing also gives the third free obstruction \([2b^2/(fg)]\) at each puncture. When degree \(2k\) products generate the finite evaluation, \(\beta^2=0\) in every local ring. In that case \(Q\subset P\) cut out by \(\operatorname{Ann}(\beta)\) has length at most \(n/2\), since the square-zero endomorphism given by \(\beta\) has rank at most half the length. In this notation
\[
                   W=H^0(I_Q A)=\{\sigma:\beta\,\sigma=0\},
                  \qquad \dim W\ge2.                                    \tag{4}
\]
For all these directions (3) vanishes and embedded order \(k\) exists.

In particular, if \(\operatorname{Pic}(S)=\mathbf Z A,\ n\ge4\), the full \(H^0(A^d)\) evaluates surjectively on \(P\) for \(d\ge3\), and \(\operatorname{Sym}^d V\) spans this space. For the first assertion a minimally deficient subscheme of length \(l\le n\) in Knutsen's Propositions 3.1 and 3.6 gives an effective \(D=tA\), \(t\ge1\), with \(dtn/2\le l\), since \(d^2 n\ge4(l-1)\). This is impossible for \(d\ge3\). Applying his small-length criterion to \(A\) gives very ampleness: a failure for \(l\le2\) forces \(tn/2\le2\), and the sole possible equality \(n=4,\ t=1,\ l=2\) would require \(A\equiv2D\). Saint-Donat's Theorem 6.1(ii) then gives normal generation. Thus \(\beta^2=0\) throughout this intrinsic branch. Ambient Picard rank two is imposed separately in §6.

[J. Lipman, *Lectures on Grothendieck duality*, VIII, §§4–5](https://www.math.purdue.edu/~jlipman/Spain/articles/8.%20Fleshing_out.pdf) · [A. L. Knutsen, *On kth-order embeddings of K3 surfaces and Enriques surfaces*, Propositions 3.1, 3.6–3.7](https://arxiv.org/abs/math/0008169v2) · [B. Saint-Donat, *Projective models of K-3 surfaces*, Amer. J. Math. 96 (1974), Theorems 6.1 and 7.2](https://doi.org/10.2307/2373709)

## 2. The next embedded obstruction, including a moving double point

**Local formula at \(k=2\).** Assume \(\beta^2=0\). The local third free obstruction in §1 vanishes at every puncture, and the global class in \(H^1(U,A^{-4})\) injects into \(H^2_P(S,A^{-4})\). Thus there is an actual, unique global free cubic. Write the transverse coefficients of its normalized graphs on \(D(f),D(g)\) as \(C_f,C_g\). Using respectively \(x=f t_f\) and \(y=g t_g\), the graphs read
\[
 y=g t_f+(b/f)t_f^2+(C_f/f)t_f^3,\qquad
 x=f t_g-(b/g)t_g^2-(C_g/g)t_g^3.
\]
Composition requires \(C_g=C_f-2b^2/(fg)\). Write \(b^2=fr+gs\). Then
\[
                  C_f=2s/f+c,\qquad C_g=-2r/g+c
\]
with a common regular \(c\in R=R_f\cap R_g\). When \(X\) is fixed, \(c\) is that of the actual global free cubic in these coordinates.

Take \(\sigma\in W\) and any *embedded* extension to order two of its graph. With a fixed ambient base its graph is \(\epsilon v\sigma+\epsilon^2(h_x,h_y)\). Over \(U\) it lies in the unique free quadratic. In fact, the transverse discrepancy of an embedded lift relative to the local graphs in that free order would be a global section of \(A^{-1}|_U\). This section vanishes by Hartogs and the negative degree of \(A^{-1}\). Locally the condition is
\[
        f h_y-g h_x=b\sigma^2.
\]
Write \(b\sigma=fu+gv'\) in \(R\). All regular solutions then have
\[
           h_x=-v'\sigma+f\tau,\qquad h_y=u\sigma+g\tau,\qquad \tau\in R .
\]
No value, support or derivative of a deformed puncture has been prescribed here. Read the cubic graph with \(t_f=\epsilon\sigma+\epsilon^2h_x/f+\cdots\). Its required transverse coefficient at order three is
\[
 \begin{split}
       D&= C_f\sigma^3+2b\sigma h_x/f
         =C_g\sigma^3+2b\sigma h_y/g\\
        &=\sigma^2(c\sigma+2d)+2b\sigma\tau,\qquad
        d=(s\sigma-bv')/f=(bu-r\sigma)/g\in R.                         \tag{5}
 \end{split}
\]
The two formulas agree by the determinant condition. The divisibility defining \(d\) follows by multiplying \(b\sigma=fu+gv'\) by \(b\) and comparing with \(\sigma b^2\), using regularity of \(f,g\).

The actual order-three obstruction in \(H^1(N)\) is the tuple \(D|_P\) in (2), up to the single overall sign. Here is the descent behind this identification, which also applies to (6) below. Choose regular local trial prolongations of the *embedded* graphs at the next order. On \(U\), compare them with local graph prolongations inside the given free order; the latter exist on a small chart by taking one more scalar coefficient. Normal projection modulo \(v(A)\) makes this comparison independent of that scalar. The transverse discrepancies are sections of \(A^{-1}\) on the punctured charts and hence extend regularly to their full charts. Their differences on overlaps are exactly the projected embedded obstruction cocycle. The connecting isomorphism in (2) identifies it with their common residue modulo \(I_P\). Subtracting a different regular local trial contributes \(\det(v,\text{regular pair})\in I\). In the fixed coordinates above the zero trial for the next coefficient gives precisely \(D\). This also proves sufficiency when the entire tuple vanishes. In (5) changing \(\tau\) contributes zero on \(P\) because \(b\sigma\in I\).

**Formula for every \(k\ge3\).** Choose a regular local baseline for \(F_{k-1}\), written \(p(t)=vt+w_2t^2+\cdots+w_{k-1}t^{k-1}\) at fixed base; higher baseline coefficients can be set to zero in these coordinates. The two lifts of order \(k\) use \(q_f t^k,q_g t^k\) from §1. Their source change at the first discrepant order is \(t_g=t_f+b\,t_f^k/(fg)+\cdots\). Through order \(k+1\) its only transverse contribution is \(2b\,\det(v,w_2)/(fg)\). Substitution in an order-\(k\) correction itself first contributes at \(2k-1>k+1\). The local class vanishes because \(\det(v,w_2)=f w_{2,y}-g w_{2,x}\). The global obstruction in \(H^1(U,A^{-k-2})\) again injects into local cohomology, so **the free order \(k+1\) always exists** at a first regular failure \(k\ge3\). Its transverse coefficients may be written
\[
 C_f=c-2b w_{2,x}/f,\qquad C_g=c-2b w_{2,y}/g
\]
with common regular \(c\), since \(C_f-C_g=2b\det(v,w_2)/(fg)\).

For the fixed lower embedded graph take \(t_0=\sigma\epsilon+t_2\epsilon^2+\cdots+t_{k-1}\epsilon^{k-1}\) in the local regular \(F_{k-1}\). Subtract the regular baseline \(p(t_0)\) at the later orders. Write \(h=(h_x,h_y)\) for the actual order-\(k\) difference from this baseline. The same transverse comparison as above gives \(fh_y-gh_x=b\sigma^k\). Thus \(h_x=-v'\sigma^{k-1}+f\tau,\ h_y=u\sigma^{k-1}+g\tau\) when \(b\sigma=fu+gv'\). The order-\(k\) change of parameter on the \(f\)-chart is \(h_x\epsilon^k/f\). At order \(k+1\), taking the determinant with \(v\) gives
\[
 \begin{split}
 D&=C_f\sigma^{k+1}+ kb\sigma^{k-1}t_2
                      +2\sigma\det(v,w_2) h_x/f\\
  &=c\sigma^{k+1}+kb\sigma^{k-1}t_2
                      +2\sigma(w_{2,y}h_x-w_{2,x}h_y)\\
  &\equiv c\sigma^{k+1}-2\sigma^k(w_{2,y}v'+w_{2,x}u)\pmod I .
                                                                         \tag{6}
 \end{split}
\]
The \(g\)-chart gives the same regular \(D\). The term involving \(t_2\) drops modulo \(I\) by \(b\sigma\in I\). The other changes by an order-\(k\) tangent are also zero modulo \(I\). All displayed coefficients refer to the actual ambient jets, including the uniquely determined free order, in one local ambient splitting. The descent paragraph shows how changes of these coordinates leave the global obstruction well defined.

At a curvilinear double point on which \(\beta\ne0\), its residue is a nonzero scalar multiple of the socle. Thus \(\sigma|_P\) is in the maximal ideal and \(\sigma^2|_P=0\). Equations (5)–(6) give **zero for the next embedded obstruction at that factor**, for every \(k\ge2\). At a factor where \(\beta=0\), write \(b=fU_0+gV_0\); choose \(u=U_0\sigma,\ v'=V_0\sigma\). In (5) the choices give \(d=\sigma(s-bV_0)/f\), with regular quotient, and in (6) the analogous factor is immediate. Thus the embedded residue there is \(\alpha_p\sigma^{k+1}\), where \(\alpha_p\) depends on the actual free order \(k+1\) and the lower regular data, independently of \(\sigma\). For a more general charged Artin factor (5) and (6) retain respectively a factor \(\sigma^2\) and \(\sigma^k\); these powers need not vanish.

Here is the change of an actual normal zero ideal within the calculation, at \(k=2\). On a charged double factor take a surviving \(\sigma\) whose differential along the double's tangent is nonzero. Trivialize \(A\) and take \(w=\sigma\) as local base parameter, so \(I=(z,w^2)\); an invertible normal-frame change realizes \(v=(z,w^2)\). Then \(b=\mu w+zU_0+w^2V_0\), \(\mu\in\mathbf C^\times\). Formula (5) permits every regular second coefficient
\[
 h=(-\mu w-V_0w^2+z\tau,\ U_0w^2+w^2\tau).
\]
Differentiate the actual order-two graph to the dual numbers; differentiation from order two to order one is well defined. In the fixed ambient base and normal coordinates its relative normal section is
\[
 (w+2\epsilon\tau)
 \big(z-2\epsilon(\mu+V_0w),\ w^2+2\epsilon U_0w\big)
 \pmod{\epsilon^2}.                                                       \tag{7}
\]
After its Cartier factor the ordered pair gives a flat deformation of the double ideal, since its special generators are a regular sequence (equivalently apply the local flatness criterion to its relative Koszul resolution). The first generator changes by a function with nonzero constant \(-2\mu\). Local identification of the underlying surface with its base depends on coordinates. Formula (7) exhibits the allowed variation in those coordinates, including for every \(\tau\), and does not impose constancy of a marked zero scheme on the Hilbert functor. It is a consequence for an actual extension with this tangent wherever the specified first obstruction occurs; existence of a projective example with that obstruction is unknown.

**One charged double and otherwise reduced support.** Suppose \(\operatorname{Pic}(S)=\mathbf ZA\), \(n\ge8\), and \(P\) is one curvilinear double at \(p\) and otherwise reduced. Then a first nonzero \(\beta\) must be concentrated at \(p\); write \(T=P\setminus P_p\). Every \(\sigma\in W=H^0(I_p A)\) gives an actual order-\(k+1\) embedded extension. Indeed its only candidate residue is \(\alpha\sigma^{k+1}\) on \(T\). The square of this vector vanishes under (2) by CY4 isotropy, so \(\operatorname{Tr}_T(\alpha^2\operatorname{Sym}^{2k+2}W)=0\). This tests all functions on \(T\), as follows.

In this Picard case the very ample image of \(S\) is cut out by quadrics for \(n\ge8\), by Saint-Donat's Theorem 7.2. Its genus is at least five. Neither an elliptic divisor of degree three nor his exceptional genus-two and rational divisor configuration exists in \(\mathbf Z A\). Also \(S\) contains no projective line. Write projective coordinates \(x_0,W\) with \(x_0(p)\ne0\). A quadric through \(S\) is \(x_0\ell+Q_2(W)\). For any \(t\in T\) some such \(\ell\) is nonzero at \(t\); otherwise every quadric restricts to zero on the line \(pt\), since it vanishes at both \(p,t\) with a double zero at \(p\). This would put the line in \(S\). A general linear combination gives a single \(\ell\) invertible on \(T\). Replacing \(x_0\ell\) by \(-Q_2(W)\) in a monomial shows \(\ell^3\operatorname{Sym}^3 V\subseteq\operatorname{Sym}^6 W\) in the section ring. Degree three evaluates onto \(T\) by §1. Multiplying by additional copies of \(\ell\) proves full degree-\(2k+2\) evaluation by \(W\) for all \(k\ge2\). Thus \(\alpha^2=0\) on the reduced \(T\), hence \(\alpha=0\). The next obstruction *after* these extensions is still open in this partial-support case. The proof allows new coefficients and moving centers thereafter.

## 3. An all-order motion theorem for independent charged double points

**Theorem.** In (1), let \(P\) consist of \(q=n/2\) distinct curvilinear double points with supports \(p_1,\ldots,p_q\). Suppose the first regular obstruction \(\beta_k\) generates the socle at each point and \(V\to\bigoplus_i A|_{p_i}\) is onto. Then the completed local ring of the actual projective Hilbert scheme at \([S]\) is a complete intersection of dimension two. Its associated graded ring in suitable coordinates is
\[
 \mathbf C[x_1,\ldots,x_{q+2}]/(x_1^k,\ldots,x_q^k).
                                                                         \tag{8}
\]
In particular \(S\) lies on an actual positive-dimensional reduced family. The numerical and linear consequences for a null surface are given in §6. Neither a smooth Hilbert point nor an immersed formal arc with a prescribed tangent is asserted.

**The actual chart.** For \(I_S=I_{S/X}\), the surjective pair \(\mathcal O_X\to\mathcal O_S\) is the case \(q_{\rm pair}=-1\) of Bae–Kool–Park. Its complex is \(I_S\), of rank one and trivial determinant, a simple perfect complex. Their Theorem 3.19 is an open embedding of the pair moduli into fixed-determinant simple complexes, so the chart gives the Hilbert scheme with its scheme structure. At the point, Proposition 4.24(1) identifies (2), with its Serre form, with \(\operatorname{Ext}^2_X(I_S,I_S)_0\), with its symmetric form. The map is their (82), obtained from \(H^1(N)\to\operatorname{Ext}^1_X(I_S,\mathcal O_S)\) followed by the boundary for \(0\to I_S\to\mathcal O_X\to\mathcal O_S\to0\).

In particular the element in (3) is the ideal-sheaf obstruction for that specified extension. Briefly, over the order-\(j-1\) base let the flat ideal be \(I_B\), and \(J\) its preimage in the ambient structure sheaf over the order-\(j\) base. The quotient obstruction is the extension \(0\to\mathcal O_S\to J/\epsilon^j I_S\to I_B\to0\); local splittings have differences the normal vectors of the embedded graphs. Forgetting the quotient map splices this extension with the displayed ideal sequence. This splice agrees with the obstruction obtained from derived restriction of a locally free resolution: a free term surjecting to \(J\) maps to \(J/\epsilon^j I_S\), and the kernel of its map to \(I_B\) maps to \(\epsilon^j\mathcal O\simeq\mathcal O_X\). These maps give the comparison of the two-extensions, the identity on the two end terms; the left Tor term is \(I_S\) by flatness of \(I_B\) over its base. This is also the usual natural comparison of quotient and complex deformation obstructions. The trace component is zero because the determinant lifts.

The minimal CY4 Darboux chart used in the proof of Bae–Kool–Park Theorem 4.6 before (69) gives an isotropic section \(K\) of an orthogonal bundle on a smooth base, with its classical zero scheme the Hilbert germ. Minimality gives \(dK(0)=0\), tangent \(V\) and middle fiber \(E\). Completing, the source is \(D=\mathbf C[[V^\vee]]\). A formal orthogonal trivialization fixing the assigned central fiber exists by Gram–Schmidt over \(D\) and square roots of units of constant term one. We have the identity \((K,K)=0\) in \(D\). A lift of a specified Hilbert jet into the smooth base tests its next ideal-sheaf obstruction by the corresponding next coefficient of \(K\), up to common sign. All homogeneous terms below degree \(k\) vanish: for each tangent (3) was preceded by actual lifts through \(k-1\), so its first supposed nonzero smaller homogeneous term would vanish on all of \(V\). With the smaller terms zero, the order-\(k\) coefficient on any such arc depends only on its tangent; thus the homogeneous degree-\(k\) vector is exactly (3) under the above comparison. After a tangent kills (3), isotropy also applies to the *next* obstruction of the actual chosen extension, as used in §2. This uses the usual fixed-determinant theory, without assuming semiregularity or a nonzero virtual cycle.

[Y. Bae, M. Kool and H. Park, *Counting surfaces on Calabi–Yau 4-folds I*, arXiv:2208.09474v2, Theorem 3.19, proof of Theorem 4.6, (80)–(85), Proposition 4.24](https://arxiv.org/html/2208.09474v2) · [C. Brav, V. Bussi and D. Joyce, Theorem 5.18 and Definition 2.13](https://arxiv.org/abs/1305.6302v4) · [D. Huybrechts and R. Thomas, *Deformation-obstruction theory for complexes via Atiyah and Kodaira–Spencer classes*, §§2–3](https://arxiv.org/abs/0805.3527v2)

**All higher coefficients.** In \(E\) each local summand is the two-dimensional algebra \(\mathbf C[\eta_i]/(\eta_i^2)\) after choosing frames. Its socle is isotropic by (2); distinct summands are orthogonal. Their direct sum \(E_+\) has dimension \(q\) and is maximal isotropic, because the *whole* \(E\) has dimension \(2q\). Choose socle basis \(e_i\) including the nonzero scalars of \(\beta_i\); choose dual vectors \(e_i'\) with \((e_i,e_i')=1\) and make them isotropic by adding appropriate multiples of \(e_i\). This is a hyperbolic basis of the full obstruction space. Write \(K=\sum_i(F_i e_i+G_i e_i')\) in the formal trivialization. By (3) the degree-\(k\) parts of \(F_i\) are \(\lambda_i^k\), where \(\lambda_i(\sigma)=\sigma(p_i)\) in the chosen frames; the \(G_i\) start later. The surjective reduced evaluation in the theorem makes the \(\lambda_i\) independent linear forms. In particular their powers form a regular sequence in the polynomial associated graded of \(D\).

It follows that the \(F_i\) are a regular sequence in \(D\) and \(\operatorname{gr}(D/(F))=\operatorname{gr}(D)/(\lambda_i^k)\). For the induction, a non-zero-divisor initial form makes multiplication by the element injective and makes its order on each nonzero element exactly additive; thus the initial ideal of its principal ideal is generated by that initial form. Apply this to each successive separated complete quotient. Now the *exact* identity \(\sum_i F_iG_i=0\) makes \((G_i)\) a first Koszul cycle for the regular sequence \(F\). Its first Koszul homology vanishes, so \(G_i=\sum_j a_{ij}F_j\) with \(a_{ij}=-a_{ji}\) in \(D\). The ideal of **all** components of \(K\) is therefore \((F_1,\ldots,F_q)\), to every order. The conclusion covers arbitrary high-order cross terms in the actual chart. Since \(h=q+2\), its dimension is two and the associated graded is (8).

Completion preserves the dimension of a finite-type complex local ring, and quotient by its nilradical preserves its prime spectrum. Consequently a reduced irreducible component of the projective Hilbert scheme through \([S]\) has dimension two. Intersect such a component by sufficiently ample general hypersurfaces through the point and take an integral curve through it. Pull back the universal family to the normalization of this curve. It is flat, nonconstant, and has smooth integral general members by openness at \(S\). This produces algebraic motion even if its normalization map ramifies at the chosen point. For example the abstract complete intersection \(x_1^2=w_1^5,\ x_2^2=w_2^5\) has the initial form pattern \(k=q=2\) and no formal arc through its origin with nonzero first derivative. It illustrates only the distinction between reduced motion and a prescribed first derivative.

There is a checkable test for that stronger first-derivative conclusion in the actual chart when \(k=2\). Choose coordinates \(x_i=\lambda_i\) and two remaining \(w\)'s. Section 2 shows \(K_3(\sigma)=0\) on \(W=(x=0)\): the degree-three term on this subspace is the actual next obstruction, since \(dK_2(\sigma)=0\) there. For \(0\ne w_0\in W\), put \(w=t w_0,\ x_i=t^2 u_i\) into the convergent chart \(F\) (the orthogonal frame and smooth coordinates can also be chosen analytically). Each \(F_i\) is divisible by \(t^4\). Its quotient at \(t=0\) is \(u_i^2\) plus a linear function in the \(u_j\) from degree three and a constant from degree four. If these actual polynomials have a common simple root, the analytic implicit function theorem gives \(u(t)\), hence a convergent embedded Hilbert arc with tangent \(w_0\). The other coordinates \(G\) vanish on it by the exact identity of ideals in the completion, or by the same regular-sequence argument in the analytic local ring. No simple-root assertion is needed for the algebraic motion just proved.

[The Stacks Project, Koszul regular sequences, Lemma 15.31.2](https://stacks.math.columbia.edu/tag/062F)

## 4. The earliest nonzero ambient Picard class in any degree

Let \(L\) be an actual line bundle on \(X\) trivial on \(S\). Let \(J=I_{S/X}\). Suppose a trivialization of \(L\) over \(V(J^j)\) is fixed, where \(j\ge1\). Choose local ambient frames extending it. Their formal transition logarithms \(l_{ab}\in J^j\widehat{\mathcal O}_X\) form an additive cocycle. Its degree-\(j\) symbol defines \(\xi_j\in H^1(\operatorname{Sym}^jN^*)\) for this choice. At the earliest nonzero ambient order the intrinsic class is its image modulo the boundaries from \(H^0(J/J^j)\). The construction below applies to *each* available choice; it does not assume that an arbitrary lift of a class in this quotient is the actual obstruction.

Evaluation of a degree-\(j\) conormal polynomial on \(v^j\) maps onto \(I_P^j A^{-j}\); its local image is the ideal generated by all degree-\(j\) monomials in \(f,g\). The finite vanishing and evaluation sequence identifies \(H^1(I_P^j A^{-j})=H^0(V(I_P^j),A^{-j})\). Define
\[
 a_j\in H^0(P,A^{-j}|_P)
\]
by projecting \(\xi_j\) to this finite space and then restricting to \(P\). Equivalently there are unique local primitives \(a_{j,a}\) for the cocycle \(l_{ab}^{(j)}(v^j)\) in \(A^{-j}\), meaning the cochain with that differential is unique, since \(H^1(A^{-j})=H^0(A^{-j})=0\). Their residues modulo \(I_P^j\) agree. For \(j=1\) this is the actual \(L^\times\) normal extension residue \(a\). For \(j>1\) the projection may lose the entire nonzero intrinsic class, including by passing from \(V(I_P^j)\) to \(P\).

**Higher trace identity.** At every first failed regular order \(k\) as in §1, for each such choice,
\[
 \operatorname{Tr}_P\big(a_j\,\beta_k\,s|_P\big)=0
                     \qquad\big(s\in H^0(S,A^{j+k-1})\big).             \tag{9}
\]
This requires no free order beyond \(k\). To see why, assign to a local parameter jet of order \(d\) the additive sheaf with local terms \(t^j\mathcal O[t]/(t^{j+d})\), meaning the degrees from \(j\) through \(j+d-1\). Lift its base and parameter substitutions temporarily to the precision indicated by this quotient. Changing a lift by order \(d+1\) changes a term of degree at least \(j\) by order at least \(j+d\): the parameter derivative lowers degree by one, and a tangential derivative need not lower it. The same holds for composition and the cocycle condition. These additive sheaves \(M_{j,d}\) are therefore determined by the existing \(d\)-jet, with successive graded lines \(A^{-j},\ldots,A^{-j-d+1}\). They need no global retraction to \(S\). A section of \(J^j\) pulls back to \(M_{j,d}\) using its \(d\)-jet map, by the identical degree estimate in the two normal variables; changes in target base coordinates preserve the ideal-power filtration. This construction respects overlaps and addition.

On the global regular \(F_{k-1}\), the pulled-back log cocycle has a unique trivializing additive cochain: the \(H^0\) and \(H^1\) of all its graded lines vanish. Its first coefficient is \(a_{j,a}\) above. On the free \(F_k|_U\), the obstruction to lifting that chosen cochain one step is a class in \(H^1(U,A^{-(j+k-1)})\), from the top additive line of \(M_{j,k}\). Near a puncture use a single ambient line frame, fixed ambient base, and the regular baseline of §1. The two corrections differ by the source change \(t\mapsto t+b t^k/(fg)\) through degree \(k\). Substitution in the old regular log cochain contributes at the top degree only \(j\,a_{j,a}b/(fg)\), from its first term \(a_{j,a}t^j\). Higher terms have larger order. Higher unspecified source changes act trivially, and the ambient line frame is the same on both charts. Thus the support boundary of the global obstruction is the duality fraction of \(j a_j\beta_k\). It dies after forgetting supports by the localization sequence. Applying the finite-duality identity in §1 and dividing by the nonzero integer \(j\) gives (9).

In the intrinsic generator case and \(j\ge2\), degree \(j+k-1\ge3\) evaluation is onto. Perfection gives \(a_j\beta_k=0\) on the entire \(P\). In particular, if the first ambient Picard class occurs in order \(j\ge2\) and for one earlier trivialization its projected residue generates its line at every nonreduced factor, no first regular failure is possible. The \(\beta_k\)'s on reduced factors already vanish by their square; the rest are killed by the units. Applying the regular graph argument to all orders gives compatible Hilbert arcs for every \(\sigma\). A nonzero relation in the minimal completed Hilbert ring would then have a nonzero first homogeneous polynomial vanishing on every \(\sigma\), impossible. Thus the actual Hilbert scheme is smooth of dimension \(h\) there. For \(j=1\) use (9) directly whenever degree-\(k\) evaluation is onto. The exception at \(k=2\) in the intrinsic generator case is the pencil complete intersection described in I10 §5: its dual evaluation annihilator is generated by a local unit at every factor, so the nilpotent product \(a_1\beta_2\) still vanishes. We assert neither a nonzero projection for every nonzero higher class nor triviality on all ambient neighborhoods when its first projection vanishes.

## 5. Necessary powers at every free order and the exact fifth-order test

This part concerns a prescribed free quadratic near a puncture in \(R=\mathbf C[[z,w]]\), with regular sequence \(f,g\), \(I=(f,g)\), and second transverse residue represented by \(b=\det(v,w_2)\) at fixed ambient base. The entire chosen quadratic, including its regular terms, is used in this definition of \(b\). Choose \(t=x/f\) and \(s=y/g\) on the two opens. An order \(m\ge3\) free lift supplies mutually inverse series through degree \(m\) with \(p=fg\):
\[
 s=t+\sum_{d=2}^m C_{d,f}\,t^d/p,\qquad
 t=s-\sum_{d=2}^m C_{d,g}\,s^d/p,\qquad
 C_{2,f}=C_{2,g}=b,\quad C_{d,f}\in R_f,\ C_{d,g}\in R_g.
\]
For \(C=C_{3,f},\, D_f=C_{4,f},\, E_f=C_{5,f}\) the inverse coefficients give
\[
 \begin{split}
 C_{3,g}-C&=-2b^2/p,\\
 D_g-D_f&=5b^3/p^2-5bC/p,\\
 E_g-E_f&=-14b^4/p^3+21b^2 C/p^2-3C^2/p-6bD_f/p.                    \tag{10}
 \end{split}
\]
These follow by substitution: the inverse of \(t+At^2+Bt^3+Ct^4+Dt^5\) has coefficients \(-A,\ 2A^2-B,\ -5A^3+5AB-C,\ 14A^4-21A^2B+6AC+3B^2-D\). The formula was independently recomposed by signed rational polynomial arithmetic. In the second equation put \(b^2=fr+gs,\ C=2s/f+c\); its right side becomes \(5(br/(fg^2)-bs/(f^2g)-bc/(fg))\). Multiplication by \(f\) and \(g\) shows \(bs,br\in I\) when a fourth lift exists, equivalent to \(b^3\in I^2\), since \(I/I^2\) is free on \(f,g\).

**All-order necessary condition.** Every free lift to order \(m\ge3\) satisfies
\[
                             b^{m-1}\in I^{m-2}.                         \tag{11}
\]
In the inverse coefficient of degree \(m\), a monomial in input coefficients involves at most \(m-1\) factors: a coefficient of order \(d\ge2\) has weight \(d-1\), and the total weight is \(m-1\). The unique monomial with \(m-1\) factors is \((b/p)^{m-1}\), with nonzero coefficient \((-1)^{m-1}\mathrm{Cat}_{m-1}\); it is the coefficient of the inverse of \(t+(b/p)t^2\), obtained directly from its quadratic equation. The weight statement follows by substituting \(t\mapsto ht,\ s\mapsto hs\), or recursively comparing coefficients. Multiply the inverse-coefficient equality by \(p g^{m-2}\). It shows \(g^{m-2}C_{m,g}\in R_f\cap R_g=R\) and, reducing modulo \(g\) after localizing at \(f\), shows that a nonzero scalar times \(b^{m-1}/f^{m-2}\) belongs to the image of \(R/(g)\). All smaller-factor terms have a surviving factor \(g\) and otherwise only \(f\)-denominators or elements of \(R_f\). Since \(f\) is a non-zero-divisor modulo \(g\), this implies \(b^{m-1}\in(g,f^{m-2})\).

Make the ambient coordinate shear \(y\mapsto y+a x\) for each scalar \(a\); it replaces \(g\) by \(g+af\), keeps \(f\) and the transverse determinant \(b\), and preserves existence of the actual jet. Thus the last inclusion holds with every \(g+af\). For \(e=m-2\),
\[
              \bigcap_{a\in\mathbf C}(g+af,f^e)=I^e .
\]
Indeed \(\operatorname{gr}_I R=(R/I)[F,G]\) for a regular sequence. If an element of the intersection had \(I\)-order \(d<e\), its nonzero degree-\(d\) initial form would be a multiple of \(G+aF\) for every \(a\), since this linear polynomial is a non-zero-divisor in the graded ring. Evaluating at \(G=-aF\) and using a Vandermonde matrix over \(\mathbf C\) forces every coefficient to vanish even over the Artin coefficient ring. Conversely \(I^e=(f,g+af)^e\subset(g+af,f^e)\). This proves (11).

For any centered divisorial valuation with \(v(b)<v(I)\) we obtain
\[
                         m\le 1+\frac{v(I)}{v(I)-v(b)}.                 \tag{12}
\]
Thus compatible free jets at all orders would force \(b\in\overline I\) by the valuative criterion of integral dependence. Already \(I=(z,w^d)\) and \(b|_{z=0}\) of order \(r<d\) require \((m-1)r\ge(m-2)d\) from (11) modulo \(z\). For \(d=2,r=1\), the third local free jet exists, and all fourth free jets fail. Condition (11) concerns the actual \(b\) in fixed coordinates. Its necessity is invariantly transported by existence of the jet; no assertion identifies integral closure with \(I\).

**Stress test.** With \(f=z^2,\ g=w^2,\ b=zw,\ p=b^2\), \(b\notin I\) but \(b^2\in I^2\) makes it integral over \(I\). Every (11) holds, since \(\lfloor(m-1)/2\rfloor+\lfloor(m-1)/2\rfloor\ge m-2\). Set \(r=g,\ s=0\) in (10), so \(C=c\in R,\ C_{3,g}=c-2\). The fourth equation becomes \(D_g-D_f=5(1-c)/(zw)\). It is solvable precisely for \(c=1+zu+wv\). A particular choice is \(D_f=5v/z+d,\ D_g=-5u/w+d,\ d\in R\), and these are all the choices for that decomposition. The fifth difference in (10) is
\[
                 \frac{-14+21c-3c^2-6bD_f}{z^2w^2}.
\]
Here \(bD_f=5wv+zwd\) is regular with zero constant. The numerator has constant \(4\), so it is nonzero in \(R/(z^2,w^2)\), and the simple fraction is nonzero in local cohomology. There is a fourth lift (take \(c=1,\ D_f=D_g=0\)); **no choice gives a fifth lift**. This rules out a sufficiency claim for all power tests and all divisorial comparisons simultaneously. It is a punctured local algebra computation, with no projective, minimal-current or isolated-Hilbert realization implied.

There is also a direct proof of the integral-closure implication. If (11) holds for every \(m\), choose \(0\ne d\in I\). Then \(d b^j\in I^j\) for every \(j\ge1\). The algebra \(R[It,bt]\) is contained as an \(R[It]\)-module in \(d^{-1}R[It]\), a finite module over the Noetherian Rees algebra. Thus \(bt\) is integral over \(R[It]\). Taking the homogeneous component of the integral equation gives an integral equation for \(b\) over \(I\). This argument gives no implication \(b\in I\).

## 6. Projective, nef and actual minimal-metric consequences

For the application assume \(\rho(X)=2\); let \(H\) be very ample, \(L\) a Cartier multiple of a nonzero rational nef class with \(\nu(L)=2\), \(\ell=c_1(L)\), and \(L|_S\equiv0\). On a K3 this restriction is trivial, since a numerically trivial line or its inverse has a section by Riemann–Roch and a nonzero effective divisor has positive ample degree. In this setting
\[
                 [S]=c\,\ell^2,\qquad c=\frac{H^2[S]}{H^2\ell^2}>0 .
\]
Indeed \(\ell^3=0\) in cohomology by letting the masses of positive representatives of \((\ell+\epsilon H)^3\) tend to zero against \(H\). The class \(u=[S]-c\ell^2\) satisfies \(Hu=0\): its inverse hard-Lefschetz image under \(H^2:H^2(X)\to H^6(X)\) applied to \(Hu\) is rational of type \((1,1)\), perpendicular to both \(H,L\) for the divisor Hodge-index form. Those classes span the rank-two Néron–Severi space, on which the form is nondegenerate. Then \(u^2=0\) by nullity and self-intersection, and Hodge–Riemann on primitive real \((2,2)\) gives \(u=0\). The isolated case reduced in I10 §6 has \(X\) itself a simply connected strict CY4; the Hilbert calculations above use the actual fixed-volume fourfold even before that additional reduction.

An actual reduced Hilbert curve from §3 or §4 gives a positive power with a section when \(q(X)=0\), in particular in that strict case. On the smooth general members numerical constancy gives \(LH[S_t]=0\), so nefness and the surface Hodge index give \(L|_{S_t}\equiv0\). Their union is an integral divisor \(D\): infinitely many different integral surfaces in a curve family cannot all fill the same integral surface. On a resolution of the projective three-dimensional incidence component, the pullback \(M\) of \(L\) is nef and perpendicular to a general fiber \(F\) in the Hodge-index form for an ample class \(H'\). Since \(F^2=0\), \(M^2H'\ge0\) forces \(M\equiv rF\), hence \(M^2\equiv0\). Generically finite pushforward to \(D\) gives \(\ell^2 HD=0\). That functional has kernel precisely \(\mathbf R\,\ell\) at rank two, since \(H^2\ell^2>0,\ H\ell^3=0\). Thus the effective prime \(D\) is a positive rational multiple of \(L\) numerically. With \(q(X)=0\) a numerically trivial line bundle is torsion, so clearing denominators and torsion gives \(H^0(X,L^e)\ne0\) for some \(e>0\). The last step is explicitly linear.

Let \(T_{\min}\) be a specified current with minimal singularities in \(\ell\), with \(\lambda=\nu(T_{\min},S)>0\) and no positive divisorial part. Section 2 supplies a uniform improvement within the intrinsic generator branch \(n\ge4\), for *all* schemes \(P\):
\[
        c\lambda^2\le 4/7,\qquad
        k+1\le 4\big((c\lambda^2)^{-1}-1\big)
           \quad\text{if \(k\) is the first regular failure}.            \tag{13}
\]
For the first inequality there are always three global free orders: either regular order two exists, making a free order three by the next-regular-obstruction construction of §1, or its failure has \(\beta_2^2=0\) by the projective evaluation and its free cubic exists by §2. For the second inequality, there are \(k+1\) global free orders by §2. Only global free centers count here. A local fourth lift in §5 says nothing about the fourth center at other punctures.

For completeness, the actual current estimate from I9 §§2–3 is as follows. For \(J_m=\mathcal I(mT_{\min})\), Nadel vanishing makes \(J_m(mL+5H)\) globally generated by 0-regularity. The generic first order \(l_0=\operatorname{ord}_S(J_m)\) satisfies \(l_0/m\to\lambda\) by divisorial integrability with the Jacobian term and Demailly's lower approximant for a local plurisubharmonic weight. For \(p\) successive global free centers over \(U\), choose a general generator attaining the finitely many exceptional valuation minima. Write \(l_i\) for its successive strict-transform multiplicities. The order-\(l_i\) first nonzero normal jet has graded degrees bounded above by the ample degree of
\[
  5H|_S+\big((i+1)l_i-\textstyle\sum_{j<i}l_j\big)A .
\]
Indeed the center normal is an extension \(0\to A^{-(i+1)}\to N_i\to A\to0\) over \(U\), from the relative tangent of the exceptional projective line and the newest exceptional normal. Every earlier exceptional subtraction restricts recursively by \(l_jA\). The sections extend in the graded lines across the deleted points. Thus \((i+1)l_i\ge\sum_{j<i}l_j-C\), \(C=5H^2[S]/(A H|_S)\), and induction gives \(l_i\ge(l_0-C)/2\) for \(i\ge1\). Two general generated divisors have proper intersection by the no-divisorial-part condition and generic integrability. The point-blowup intersection formula in the transverse regular surface gives the cycle coefficient along \(S\) at least \(l_0^2+p\max(0,(l_0-C)/2)^2\). Divide by \(m^2\) and intersect with \(H^2\), obtaining \(c(1+p/4)\lambda^2\le1\). This proves (13). In a rank-two failure-of-sections regime the no-divisorial-part condition follows since a positive divisorial component \(D\) would satisfy \(\ell^2HD=0\) by pseudoeffectivity of the residual current and nefness, giving the just-proved section under \(q=0\). Positive minimal mass on *this* smooth K3 remains a hypothesis.

There is also a bound for an actual ideal at one level. For \(m\) with \(l_0>C\), assume its generic localization \(Q_m=(J_m)_{\eta_S}\) is primary to the maximal ideal \(\mathfrak m\); this holds for large \(m\) under the stated \(\lambda>0\) and no positive divisorial part. Fix \(b_m\) with \(\mathfrak m^{b_m}\subseteq Q_m\). On a free order \(p\) over \(U\), the first nonzero coefficient of any generating divisor section would occur in degree \(d\ge l_0\) and yield a nonzero section of \(5H|_S-dA\) over \(U\); that line has negative ample degree. Thus all generators vanish on the free thickening. At the generic point their ideal contains \(\mathfrak m^{b_m}\), whose image in the curvilinear quotient contains \(t^{b_m}\). Hence \(p+1\le b_m\), and in the first-failure situation \(k+2\le b_m\). The valuation bound (12) applies to that same chain when its *second* coefficient admits a valuation gap. Local contributions at distinct punctures are not additional generic surface-center multiplicities. No lower estimate on \(c\lambda^2\), or universal integer \(b_m\) as \(X,L,S\) vary, follows here.

[A. Nadel, *Multiplier ideal sheaves and Kähler–Einstein metrics of positive scalar curvature*, Ann. of Math. 132 (1990)](https://annals.math.princeton.edu/1990/132-3/p04) · [J.-P. Demailly, *Regularization of closed positive currents and intersection theory*, J. Algebraic Geom. 1 (1992), Proposition 3.1](https://www-fourier.univ-grenoble-alpes.fr/~demailly/research.html) · [J.-P. Demailly, L. Ein and R. Lazarsfeld, *A subadditivity property of multiplier ideals*, §1](https://arxiv.org/abs/math/0002035)

**Remaining geometry.** The first unchecked case even with \(\operatorname{Pic}(S)=\mathbf ZA,\ n\ge8\) is one charged double and the other factors reduced, all actual available Picard residues nonunits on that double. Section 2 kills order \(k+1\) on the surviving hyperplane. At \(k=2\) the free fourth is impossible there; any next embedded order must use local graphs without that free fourth. No proof forces compatible embedded lifts beyond the order calculated. In the fully charged case, failure of the independent reduced evaluation also prevents the regular-sequence argument given here. Larger nonreduced local factors retain the explicit terms (5)–(6); partial socle span is not a maximal isotropic summand of the full obstruction space. The actual projective hypotheses have not forced the finite support, independence, any unit higher residue, or a universal positive metric threshold. For arbitrary intrinsic Picard rank and non-nef normal sublines there are further unresolved cases. Neither this classwise nonvanishing implication nor local stress data construct the requested effective-cone orbit covers, prove either unrestricted unmarked finiteness statement, or bridge the relative, rational-hull, stabilizer and non-\(\mathbf Q\)-factorial representation issues.

**Inputs.** The original mission, definitions, formulation precision, root AGENTS, research workflow and runtime/line instructions, obstacle packet, independent journal and this line's I9–I10 were read. I7, I8, I9 and I10 have the predecessor digests specified in the dispatch; I10 is frozen at SHA-256 `72522f2571feacc3865e9a608790e5513b9574059f295016ca29612b8ba30f00`. The obstacle packet SHA-256 is `4154d955f2d9199181ab9b47af71d64bfbf1d8da17101a56a5587d0a28c6eb16`, dispatch `af36c7f1b54031606effa8872b9567dac7c30df531696ef9ced8eb1e341d6370`, and journal before this entry `1920486ecb16a62b07846c55bc71c33a9102fdac981001b8f687f1e94f0a918b`. Filename discovery exposed unrelated filenames only. No full packet, informed proof, other Boss proof, canonical solution, registry or credential was read. Only Main publishes.

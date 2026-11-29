# The two surface pencils agree on all 108 common curves

Independent round 015, original-author manuscript for nonauthor verification. Work over a point over \(\mathbb C\), with boundary zero. Let \(Y\to B=\mathbb P^1\) be a rational elliptic surface with section and twelve integral nodal fibers, and let \(R=\operatorname{Bl}_{\Delta}(Y\times_B Y)\) be its diagonal small resolution. Use the three regular coordinates \(p_1,p_2,p_3\), with \(p_3=p_1+p_2\) on the smooth group locus. For an independent triple of shallow centers as in independent R008–R014, write \(S_{it}\) for the 27 level surfaces, \(L_i\) for the plane line class in slot \(i\), \(P=\sum S_{it}=3L\) and \(F\) for the old abelian fiber. The contraction defined by \(L^+\) up to a positive multiple is \(R^+\to W\), and \(R^{++}\to W\) is its opposite projective small model. The companion studies the actual system of \(H=4L-F\). Bryan's construction supplies the diagonal resolution. [Bryan, §§3.5 and 5](https://arxiv.org/html/1902.08695v1)

For every such \(Y\) and every such marking, the old elliptic pencil on each marked surface gives, by the projectivity of independent opposite_contraction_014.md, a specified opposite pencil. The two specified maps to the *same* base \(B\) agree on each of the 108 curves along which distinct marked quadrics meet in \(W\). Their common restriction on the normalization of each curve has degree one. This is an identity of geometric maps on common curves, including for \(y^2=x^3+z^4x+1\). It is stronger than the R014 comparison of separate surfaces or of their numerical data.

## The two ruling pencils on one support

A marked surface on \(R\) is \(Y\). Its transform \(S^+\) is obtained by contracting the two disjoint sections at the first flop, and then maps to its supporting quadric \(U\) by contracting six more curves. Its opposite transform \(T\) blows up six other points of \(U\). The original base parameter gives the rational map \(\rho:U\dashrightarrow B\). These descriptions and the distinction between the two sets of six points are proved in shallow_flop_residual_008.md, generic_shallow_quadric_010.md and opposite_contraction_014.md.

Fix a mark in slot \(i\), and call the two other slots \(j,k\). In the \(j\)-plane let \(b\) be the unique triple basepoint of the \(k\)-plane line system on this surface. Define \(c\) in the \(k\)-plane by interchanging \(j,k\). The two ruling coordinates on \(U\) can be taken to be
\[
       u=\{\text{line through }b\text{ in the }j\text{-plane}\},\qquad
       v=\{\text{line through }c\text{ in the }k\text{-plane}\}.
\]
Both are morphisms on \(Y\) after its prescribed plane blowups. In the \(k\)-plane the first ruling \(u\) is the pencil of conics through \(c\) and the three double basepoints of the \(j\)-plane line system. In fact the latter line class is \(5L_k-3E_c-2\sum E_\beta-\sum E_\gamma\), with three double and three simple entries. The \(j\)-triple section over \(b\) has class \(3L_k-2E_c-\sum E_\beta-\sum E_\gamma\) by the R010 calculation. Subtraction gives \(2L_k-E_c-\sum E_\beta\), as claimed.

The two triple sections, over \(b,c\) respectively, give graphs \(v=\alpha(u)\), \(v=\beta(u)\) of projectivities. On \(U\) the R014 isomorphism from the original six-point blowup to the opposite one is induced by \(\theta(u,v)=(\alpha^{-1}(v),\beta(u))\). Define
\[
        \rho'=\rho\circ\theta^{-1},\qquad
        \theta^{-1}(u,v)=(\beta^{-1}(v),\alpha(u)).
\]
Exchanging \(j,k\) exchanges \(u,v\) and replaces the ordered graphs by \(\beta^{-1},\alpha^{-1}\), so it gives the same transformation. On \(T\) the resulting pencil lies in \(\lvert -K_T\rvert=\lvert\mathcal O_T(H)\rvert\). Indeed \(F^+|_{S^+}=-K_{S^+}\) and \(\theta\) lifts to an isomorphism. Equivalently, if \(J\) is the pullback of \(\mathcal O_U(1,1)\) and \(E_1,\dots,E_6\) are the new exceptionals, then \(H|_T=4J-(2J+\sum E_l)=-K_T\). These are chosen geometric pencils regardless of the existence of any global changed map.

## Which plane curves must be compared

Marks of the same original color are disjoint on \(R^+\). For differently colored marks \(m,n\) their common curve before the first flop is a section pair. Its image in the remaining \(k\)-slot is a section with label \(s\) determined by the old group equation. Set \(d=L_k S_s\). The projective pairing is \(3\max(0,d-1)\) by equality_pencils_014.md (5). If \(d\ge2\), the pair section is a common curve mapped birationally onto its image in \(W\). The 18 first centers are disjoint from it, because a first center has a different nearest label in one of the two fixed slots. The only positive-dimensional fibers on the marked hyperplane are the 81 ordinary curves from R008. No other common curve of distinct quadrics in \(W\) is missed. At the generic point of any such curve the small contraction is an isomorphism. On the first model the only possible positive-dimensional intersection away from its first flop loci is the old pair section. No first flopped ruling lies in a support, since the support containing an original center meets the new ruling at one point, and all other supports miss that center.

There are 27 pairs with \(d=3\) and 81 with \(d=2\). For a pair with \(d=3\), both supports have the same triple basepoint \(c\) in the missing plane. The plane cubic of \(S_s\) has a double point at \(c\) and passes simply through six other marked points. For \(d=2\), the plane image is a smooth conic \(C\) through five marked points. They comprise two distinct points \(A,D\) and three further points \(B_1,B_2,B_3\). For the first support its triple point in this plane is \(A\), its three double basepoints are the \(B_i\), and \(D\) is a simple basepoint of the other plane line system. For the second support the roles of \(A,D\) are exchanged and the three double basepoints are unchanged.

Here is an exact proof of these finite incidence assertions. Use the representative and the nine-element sets of shallow_flop_checks_008.py, for which R009 proves numerical transport to every independent marking. For each pair \(m,n\) compute \(s\) by completing the relation in its missing slot. For each supporting mark \(v=m,n\), compute the old remaining plane degree at \((v,(k,t))\) for all nine \(t\). The entries of degrees 3, 2, 1 label the triple, double and simple points of its line system in plane \(k\). The multiplicity of \(S_s\) at each of the nine \(k\)-points is \(|s-t|^2/2-1\), the actual section intersection on \(Y\). The function plane_overlaps in marked_pencil_checks_015.py tests every displayed set equality and every entry of these multiplicity lists for all three choices of missing slot. Plane blowdowns are actual morphisms with disjoint exceptional sections. A degree-two image of the irreducible section is an irreducible plane conic in characteristic zero. R009 transports the label calculation, and no map acting by a Weyl isometry on \(Y\) is required.

## Degree three in the missing plane

On either of the two supports choose the other supporting color as the \(j\)-coordinate. The shared curve is the first graph, coming from the \(j\)-triple section. Applying \(\theta^{-1}\) sends this graph to the second while keeping its \(v\)-coordinate. On both supports this coordinate is projection from the very same point \(c\) in the same \(k\)-plane. Along the shared curve the input is \(p_k=S_s\). The output lies over the exceptional section of \(c\) on \(Y\). The projection from \(c\) has degree \(3-2=1\) on the normalization of the cubic of \(S_s\); on the exceptional section of \(c\) it is the isomorphism taking a tangent direction to its line. Composing the first map with the inverse of the second and applying the old base parameter on that section gives the same isomorphism to \(B\) from either support.

## Degree two and the common second point on a line

Keep the missing plane fixed. On the first support \(u\) is the pencil of conics through \(A,B_1,B_2,B_3\), and \(v\) is projection from \(A\). For \(p\in C\), write \(u_0\) for the constant conic parameter of \(C\). The output of \(\theta^{-1}\) on this shared curve corresponds in the missing plane to the point \(q_A(p)\) obtained as follows. Take the member of the four-point conic pencil tangent at \(A\) to the line \(Ap\). Intersect it with the line \(AD\), taking the second point after \(A\).

Indeed \(\beta^{-1}(v)\) is exactly the parameter of that tangent conic. The graph for \(\beta\) is the exceptional over \(A\), and evaluation there is tangent direction at \(A\). Also \(\alpha(u_0)\) is the direction \(AD\). On \(Y\) the \(u_0\)-fiber consists of the strict conic \(C\) and the exceptional over \(D\), since the conic passes once through precisely those five of the nine plane points. The first graph section, coming from the distinct \(j\)-triple label, is disjoint on \(Y\) from the common \(j\)-section. It meets the exceptional over \(D\) once, as \(D\) is a simple basepoint. Thus the first graph takes the value of \(v\) there, namely \(AD\). The ruling coordinates of the second point now give the asserted formula for \(\theta^{-1}\) on a dense open of \(C\). The second support gives the same construction with \(D,A\) exchanged.

The equality \(q_A(p)=q_D(p)\) holds for any five distinct points of a smooth conic. Parametrize it by \([X:Y:Z]=[1:x:x^2]\) with \(A\) at zero and \(D\) at infinity. Let \(b_1,b_2,b_3\) be the three remaining finite nonzero parameters, with elementary symmetric functions \(s_1,s_2,s_3\). The two respective pencils have equations
\[
\begin{split}
 Z^2-s_1YZ+s_2XZ-s_3XY+\lambda(XZ-Y^2)&=0,\\
 YZ-s_1XZ+s_2XY-s_3X^2+\mu(XZ-Y^2)&=0 .
\end{split}
\]
The required tangent conditions at \(A,D\) are respectively \(s_2+\lambda=s_3/x\) and \(\mu-s_1=-x\). Substitution on the joining line \(Y=0\) gives the same residual point on both sides,
\[
                       q_A(p)=q_D(p)=[1:0:-s_3/x].
\]
This is a projectivity from the normalized conic to \(AD\), which extends at zero and infinity. The line \(AD\) contains exactly two marked basepoints and has no vertical component on \(Y\). Its strict transform is therefore a section of the original cubic pencil. Composing the displayed map with that section's parameter gives the same isomorphism to \(B\) on the two supports. Equality on the dense open determines the whole map on the normalized shared curve.

The two arguments prove compatibility of the projective parameter along every curve of intersection down on \(W\). Scalar identifications of local sections are an additional condition. They do not settle matching on the opposite exceptional rulings over the 81 points, compatibility in scheme-theoretic multiple intersections, extension of sections to \(R\), or isomorphism of the two threefold contractions. Neither these comparisons nor the individual surface projectivities identify a threefold pseudo-automorphism. The unrestricted original A/B/C mission in arbitrary dimension remains open.

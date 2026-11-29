# What a changed equality pencil would require on the small contraction

Use the notation and all-member hypotheses of equality_pencils_014.md. This companion records projective and numerical obstructions for the sole remaining possibility \(b_*=48\), together with an unconditional property of the 27 actual surfaces. The arguments apply over a point with zero boundary on each of the twelve-integral-nodal diagonal threefolds.

## The globally opposite projective model

Suppose an actual central equality map changes \(F\), and normalize its output sign. Set \(P_y=g^*P_x=3L_y\). The main proof gives
\[
 g^*F=H_y,\qquad H_y=4L_y-F,\qquad g_*F=H_x=4L_x-F.                  \tag{1}
\]
In particular the complete system of \(H_x\) must be a pencil with irreducible general member birational to the general original abelian surface, and \(h^0(R,mH_x)=m+1\) for every integer \(m\ge0\). This tests a single specified class at the original marking. Any two changed equality maps with the same \(x\) differ by right composition with an old-pencil stabilizer, since both push \(F\) to \(H_x\).

For the marking \(y\), denote by \(R_y^+\to W_y\) the smooth first model of R008, and by \(R_y^{++}\to W_y\) the opposite, projective, relatively \(-F\)-ample model of second_shallow_model_010.md §1. On \(R_y^+\) the transform of \(F\) is relatively ample. In consequence (1) forces an isomorphism of the polarized contractions
\[
                       R_y^{++}\simeq R_x^+\quad\text{over }W_y\simeq W_x.    \tag{2}
\]
Indeed the relative Proj over \(W_x\) of the fiber divisor's section algebra is \(R_x^+\), by its relative ampleness. Under the projective isomorphism of the two \(W\)'s this is the divisorial section algebra of \(H_y\). All the maps in question are small, so divisorial sections on the inverse image of each base open are computed by the same codimension-one valuation inequalities. A multiple of \(L_y\) is pulled back from \(W_y\). Taking a common Veronese and twisting each graded part by a power of a base line bundle leaves relative Proj unchanged. The algebra of \(H_y=4L_y-F\) therefore has the same relative Proj as that of \(-F\), which is \(R_y^{++}\) by construction. This proves (2), including smoothness everywhere on the opposite model under the stated realization hypothesis.

## Further exceptional fibers are required

On \(R_y^+\) the four products of \((P,F)\) in descending \(P\)-degree are \(486,324,54,-18\). The last follows by flopping the 18 ordinary curves of original fiber degree one starting with \(F^3=0\). Moreover \(c_2(R_y^+)P=216\) and \(c_2(R_y^+)F=36\). For the latter, a general strict fiber is an abelian surface blown up at the 18 transverse intersection points. It retains \(\chi(\mathcal O)=0\), so adjunction and Riemann–Roch on the smooth \(K\)-trivial threefold give \(c_2 F=12\chi(\mathcal O_{F^+})-2(F^+)^3=36\). The first \(c_2\) value follows by summing the same formula on the 27 marked surfaces, as in R008.

It follows that \(H_y\) has cube \(-342\) and \(c_2\)-degree \(252\) on \(R_y^+\). By (1)–(2) its strict transform on \(R_y^{++}\) must have cube \(-18\) and \(c_2\)-degree \(36\), the values of \(F\) on \(R_x^+\). The 81 known contracted curves over the marked hyperplane are disjoint ordinary curves of \(F^+\)-degree one and \(P^+\)-degree zero. The ordinary flop at these curves gives changes \(+81,-162\), respectively. Consequently the full required changes differ from the known ordinary contributions by
\[
                         \Delta(H_y^3)=+243,\qquad
                         \Delta(c_2 H_y)=-54.                            \tag{3}
\]
In particular (1) requires a positive-dimensional exceptional fiber of \(R_y^+\to W_y\) outside the marked hyperplane. If none existed, the known disjoint ordinary flops would be the entire change and (2) would contradict the two computed integers. Applying the same argument to the inverse normalized map requires further fibers on \(R_x^+\to W_x\) as well. Thus absence of additional fibers for the single specified \(x\) would rule out every changed equality map there.

For completeness the ordinary flop formulas for a divisor of old degree \(d\) are a change of cube by \(-d^3\) and of \(c_2\)-degree by \(2d\). On the common blowup the new pullback is the old pullback plus \(dE\), with \(E^3=2\) and \(E^2\) against the old pullback equal to \(-d\). For \(d\ge0\) the Euler characteristic changes by the sum of the Euler characteristics of \(\mathcal O_E(d-k,-k)\) for \(1\le k\le d\), equal to \(-(d^3-d)/6\). Here the old pullback restricts as \(\mathcal O_E(d,0)\) and \(E|_E=\mathcal O_E(-1,-1)\) on the exceptional quadric. Blowup pullback preserves Euler characteristic. Threefold Riemann–Roch gives the \(c_2\) change. Interchanging the resolutions gives the signed formula also for \(d<0\). For a disjoint union the contributions add.

In any \(R_z^+\to W_z\) of this independent family, every integral curve \(C\) in an exceptional fiber outside the marked hyperplane has positive \(F^+\)-degree divisible by three. In fact each individual marked surface is disjoint from \(C\). If \(A_i\) is the pullback of the plane line of slot \(i\), the integral relations \(3A_i^+=\sum_t S_{it}^++F^+\) give
\[
                          3A_i^+ C=F^+ C>0 \qquad(1\le i\le3).           \tag{4}
\]
Positivity uses relative ampleness of \(F^+\) over \(W_z\). All three \(A_i^+\) remain basepoint-free. Their old plane maps are morphisms, each of the 18 first curves has zero degree for all three, and the pullback of \(A_i^+\) to the common blowup equals the basepoint-free old pullback. The identified complete sections therefore generate \(A_i^+\). In particular if \(F^+C=3\), all three plane maps identify \(C\) isomorphically with a projective line in their respective planes. Each has degree one on \(C\), and a finite birational map to a normal projective line is an isomorphism.

Under (1), if every additional exceptional fiber is a single ordinary \((-1,-1)\) curve, there are exactly nine additional fibers, all of degree three, all mapped isomorphically to lines by these three plane maps. To see this, let \(d_j\) be their positive fiber degrees. The ordinary flops of \(H_y\)-degree \(-d_j\) give \(\sum d_j^3=243,\ \sum d_j=27\) by (3). By (4) each \(d_j\) is a positive multiple of three. Since \(d_j^3\ge9d_j\) with equality only at three, the two sums force the assertion. Formula (3) and the need for at least one additional fiber hold without this ordinary-fiber assumption. Neither (3) nor (4) asserts that the nine putative curves exist.

## The two local six-point blowups are actually isomorphic

The integral involution in the companion respects every triple intersection with at least one marked surface between the first and opposite models, sending \(F\) to \(H_x\). Initially, three differently colored marks have intersection \(q(t_3-t_1-t_2)-1\), by restricting the third mark to the section pair of the first two. Two identical marks and one of a different color give \(-1\) by \(S|_S=-F_Y\). All other triples of marks give zero by disjointness or \(F_Y^2=0\). With one fiber and two marks the value is one when the colors differ and zero otherwise. All original products containing \(F^2\) vanish. At each first center subtract the product of the three divisor degrees. At each of the 81 second centers the same rule supplies the opposite-model entries. The sets of centers are disjoint before these operations, so all marked degrees at them are the original section-polynomial values \(q(t-s_i)-1\), with fiber degree one. Unknown centers lie away from every mark and leave every product involving a mark unchanged. Equivalently compute these products on the smooth neighborhood of that marked surface. The replay compares every such entry after extension by \(H_x=4P_x/3-F\). This certifies that these higher intersection tests leave the displayed lattice possibility intact.

On a marked surface of \(W_z\), take the quadric \(U=\mathbb P^1_1\times\mathbb P^1_2\) from R008. The old small resolution's surface \(S^+\) is the blowup of the six points \(Q_i,R_j\) of generic_shallow_quadric_010.md §1. The opposite model's surface \(T\) is the blowup of \(Q_i^*,R_j^*\). These are geometric statements on every member. In the two rulings the two distinguished smooth \((1,1)\) curves are graphs of projectivities \(\alpha,\beta:\mathbb P^1_1\to\mathbb P^1_2\). The six original points have the form \(Q_i=(a_i,\alpha(a_i)), R_j=(b_j,\beta(b_j))\). By the proven crossing formula in that manuscript the opposite six are
\[
 Q_i^*=(a_i,\beta(a_i)),\qquad
 R_j^*=(\alpha^{-1}(\beta(b_j)),\beta(b_j)).
\]
The projective automorphism of the quadric
\[
                    (u,v)\longmapsto(\alpha^{-1}(v),\,\beta(u))
\]
sends all six original points to the corresponding opposite six. It exchanges the rulings and the two distinguished graphs and lifts to an isomorphism \(S^+\simeq T\) preserving the pullback of \(\mathcal O(1,1)\) and matching the six labeled centers. Thus the two abstract polarized marked blowups on each individual support already pass this local isomorphism test, even on the symmetric surface. The formula does not give compatible isomorphisms along intersections of different supports or an isomorphism of the threefold contractions. That gluing and the global algebra of \(4L_x-F\) remain part of the actual realization problem.

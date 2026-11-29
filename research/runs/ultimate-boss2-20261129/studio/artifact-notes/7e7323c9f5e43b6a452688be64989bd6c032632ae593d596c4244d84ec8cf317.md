# Coincident conic branch pairs on the absolute banana threefold

Let \(Y\to B=\mathbb P^1_{\mathbb C}\) be a rational elliptic surface with zero section and twelve integral nodal fibers. Let \(R=\operatorname{Bl}_\Delta(Y\times_B Y)\) with zero boundary, and denote the old fiber divisor by \(F\). The small resolution is smooth and projective with trivial canonical bundle. R006, absolute_banana_cones_006.md §§1–2, gives the integral numerical coordinates \(Q=\left(\begin{smallmatrix}A&k\\ k&B_0\end{smallmatrix}\right),\lambda,d\), and generation by the two factor Picard groups and the diagonal. In particular \(k(\Delta)=-1\). The discussion includes the symmetric example \(y^2=x^3+z^4x+1\). [Bryan, §5](https://arxiv.org/html/1902.08695v1)

Use the actual conic bundles \(\beta_i:Y\to U_i=\mathbb P^1\) of two norm-four section vectors \(h_i\in\Lambda=E_8\). Their fiber classes are \(H_i=2O+h_i+2F_Y\). Normalize the representatives as in R007, primitive_components_007.md §1, so that
\[
 (\langle h_1,h_2\rangle,e,b)=(2,2,1)\quad\hbox{or}\quad(3,1,2),
 \qquad e=H_1H_2,\quad be=2 .                                      \tag{1}
\]
Write \(m(D)\) for the degree of \(D\) on the generic complete-intersection curve of \(\pi=(\beta_1p_1,\beta_2p_2)\). The two distinct isotropic classes \(h_i\bmod 2\Lambda\) have polar pairing zero for \(b=1\) and one for \(b=2\). In each such pair of residues the representatives in (1) exist. In coordinates with the first class represented by the signed \(2e_j\), a four-unit second representative can have inner product two, and a half-integral representative with a \(3/2\) entry can have inner product three. R007 verifies all 70 and 64 second residues of the respective types for each first residue. Actual section translations in the two factors shift the specified centers independently by lattice vectors. They preserve the corresponding branch images, and conjugation gives the translated formulas. The choice of lattice coordinates serves to label actual pencils.

**Branch alternative.** For \(b=2\), the branch-image curves are distinct on every member. For \(b=1\), if the images coincide, one of the following two alternatives holds.

1. Every generic coincidence has diagonal degrees \(1,1\) on its two graphs. The actual degree-zero line bundle \(P_b=(b\Delta-p_1^*J_1)|_{C}\), with \(H_1J_1=1\), gives the primitive infinite-order translation and both diagonal changes of R007, equation (2).
2. Over each very general conic of either pencil there are four coincidences. At every one the graph degrees are \(0,2\). The two moving graph classes imply \(2|k(D)|\le m(D)\) on the entire closed movable cone. The same specified \(P_1\) has exact order two on the generic curve.

For distinct branch images the same infinite-order translation exists for both values of \(b\), independently of the \(j\)-base stabilizer. The alternative gives a geometric conclusion for every pair on every member. The final section realizes the order-two case explicitly on the symmetric surface.

## Common branch pairs and the actual graph curves

The finite double cover \(Y\to B\times U_i\) has branch divisor of bidegree \((2,4)\). The branch-pair map \(\psi_i:U_i\to\operatorname{Sym}^2 B\) is given by three quartics without common zero and is nonconstant. These assertions, including exclusion of a fixed branch point on \(B\), were proved in R006, transverse_pencils_006.md §1. Each map is finite onto its image, of degree at most four. General independent parameters give two smooth conics with disjoint branch pairs even when their *images* coincide. The fiber product is a smooth geometrically integral genus-one curve generically over \(K=\mathbb C(U_1\times U_2)\), by the distinct quadratic extensions and Riemann–Hurwitz. Call it \(C\). It lies in the common smooth locus of the small resolution. The fiber-degree functional is
\[
 m(D)/4=f_D(h_1/2,h_2/2)+\operatorname{tr}Q(D)/2,
\]
by evaluation on the two factor Picard groups, the diagonal and \(F\), as in R007, independently of branch-image coincidences.

When the images coincide, the coincidence locus \(\psi_1(u)=\psi_2(v)\) is finite and dominant over both parameter lines after retaining its curve components. Take general complex points on each component. Both conics are smooth and their common branch pair consists of two distinct good parameters. The first conic avoids the twelve nodal points of \(Y\), as does the second. Over \(\mathbb C\) two connected quadratic covers of \(\mathbb P^1\) with this same branch pair are isomorphic over \(B\). Their function fields differ by a square after writing the branch divisor, since a rational function with even divisor on \(\mathbb P^1\) is a square times a constant. There are exactly two isomorphisms. The fiber product consists of their two graphs \(\Gamma_+,\Gamma_-\), each a genuine smooth rational curve on \(R\) and on the smooth surface given by the first conic base change. The graphs meet transversely once above each branch value by the simple local equation \(s^2=t^2\) and occur with multiplicity one. This construction asserts existence on each indicated complex fiber. It makes no rational choice of one graph over the function field of the coincidence locus. After at most a finite extension of that function field the graphs spread as two families. Their first and second conic parameters are both nonconstant, so each family sweeps a surface and its general curves are distinct.

Their degrees on the diagonal are nonnegative integers totaling \(e\). Neither graph lies in the diagonal, since that would identify two conics as curves on \(Y\), although their classes are distinct. Addition of the two graph cycles gives a transverse fiber, of diagonal degree \(H_1H_2=e\). For every factor pullback each graph has precisely half the full fiber degree, since it projects with degree one onto each conic. Generation and the sign of \(k(\Delta)\) therefore give, for either graph and every real divisor class,
\[
       D\Gamma=m(D)/2+(e/2-d_\Gamma)k(D),\qquad d_\Gamma=\Delta\Gamma.  \tag{2}
\]
A movable integral system has only finitely many base curves, so a general curve in either graph family is avoided by some member, in the sense that it is not contained in that member. This gives nonnegative intersection. The graph degrees are generically constant on a finite cover where the graphs have been chosen. Thus (2) is a fixed numerical functional there and continuity gives its nonnegativity on all of \(\overline{\mathrm{Mov}}(R)\), including irrational classes. This argument neither assumes vertical prime components defined separately over the original coincidence field nor uses bare pseudoeffectivity. For \(e=1,2\) every unbalanced distribution is exactly \(0,e\). If it occurs generically on any component the two inequalities give
\[
                        e|k(D)|\le m(D).                              \tag{3}
\]

## The height on a conic K3, including every coincidence fiber

Choose a very general first conic. The surface \(S\subset R\) above it is the smooth elliptic K3 obtained by double base change of \(Y\), branched at two good parameters and unramified over the twelve nodes. Denote its old fiber by \(f\), its transverse fiber by \(l\) and its diagonal old section by \(\delta\). Thus \(fl=2,\ f\delta=1,\ \delta^2=-2,\ l\delta=e\). In the transverse pencil there are the eight split conics of factor two, each with two old sections as components, and in addition the coincidence fibers just described. A smooth conic with a different whole branch pair gives an irreducible fiber even if one branch point is shared, since the two distinct quadratic function fields are linearly disjoint. The chosen first conic avoids the nodes of the small resolution, the finitely many nongeneric coincidences, split second conics in the coincidence calculation and any collision of a branch parameter with the intersection of the two components of a split conic. Thus every reducible fiber on this slice is an \(I_2\). In the equal-image case there are at most four extra \(I_2\)'s, with both graphs old sections. In the distinct-image case there are none. No assumption on the full Picard rank of this K3 is made.

For each reducible fiber choose one of its two components \(\Theta\) and put \(r_\Theta=\Theta-l/2\). They are mutually orthogonal of square \(-2\), with \(fr_\Theta=lr_\Theta=0\). Let \(W\) be the perpendicular projection of \(L=b\delta-f\) away from these vectors. Since \(Ll=0\),
\[
  W^2=L^2+\tfrac12\sum_\Theta (L\Theta)^2
       =-2b^2+\tfrac12 r.                                            \tag{4}
\]
Here \(r\) counts the extra fibers with unbalanced diagonal degrees. For the eight old split fibers, \(L\Theta=bH_1S_t-1\) as in R007 §§2–3. For \(b=1\) four old pairs have degrees \((0,2)\) and four have \((1,1)\). For \(b=2\) the eight pairs have \((0,1)\). Their corrections to \(L^2=-2b^2-2b\) are respectively two and four. On an extra fiber \(L\Theta=b d_\Gamma-1\), whose square is one for an unbalanced pair and zero for a balanced one. The exchanged slice has exactly the same calculation, with its own count \(r'\le4\).

The integral \(J_1\) exists by primitive norm-four \(h_1\) and the unimodular lattice. \(P_b\) as above has degree \(be-2=0\) on \(C\). Translation by it acts on the torsor \(C/K\), extends birationally to \(R\), and is a pseudo-automorphism since \(R\) is smooth projective with trivial canonical class (compare discrepancies on a common resolution using the volume form). Its restriction to a very general conic slice is a regular automorphism since it is birational on the smooth minimal K3 and preserves the transverse pencil. Restrictions of the threefold pullbacks agree there outside a finite set, which determines divisor classes on the smooth surface. The lift of \(P_b\) on the first slice is \(L\) itself. On the other slice twice its difference from \(b\delta-f\) is vertical because \(2J_1-F_Y\) has degree zero on the generic conic of the first pencil and is trivial on that conic. All uses of the exchanged lift below are in the rational divisor space modulo verticals.

Project any \(D|_S\) by the same perpendicular projection, writing \(D_0\) for the result. Modulo \(\mathbb Rl\),
\[
             D_0=(m/2)f-(k/b)W.                                     \tag{5}
\]
To check this on the full absolute space, the first factor restricts to its conic degree times \(f\). For the second factor, subtract its conic degree times \(f=F|_S/2\). The remaining rational combination is transverse-vertical because its factor class has degree zero on the generic rational conic. Degree zero on a smooth genus-zero curve kills a line bundle, also over its function field. The projected transverse verticals are multiples of \(l\). The remaining generator is the diagonal, whose projected class is \((W+f)/b\), and \(m(\Delta)=e=2/b\). These checks prove (5) without assuming the distinct-branch description of the vertical divisor group.

Write \(u=t_{P_b}\). On the generic genus-one curve, pullback by the \(n\)-fold translation changes a line bundle by \(-nmP_b\). On the slice, after projection, this gives \(D'_0-D_0=-nmW+c l\), where \(D'=(u^n)^*D\). Translation preserves the space spanned by the \(r_\Theta\), sending each to itself or its negative. It preserves the square of the projections. Hence, for \(m\ne0\),
\[
                    c=nD_0W-n^2mW^2/2.                              \tag{6}
\]
If \(W^2<0\), comparison of (5) for \(D,D'\) modulo \(l\) gives \(k'=k+bnm\), since \(W\) cannot be a multiple of \(l\). This inference needs only one slice of negative projected square. It is an identity on all real classes by linearity, using first the integral generators and their abundant nonzero-degree sums.

Now suppose any component generically gives an unbalanced pair. Inequality (3) holds for all movable classes, including \(u^*F\). On the latter class \(m=4\). At \(F\), \(k=0\). A slice with \(W^2<0\) would give \(k(u^*F)=4b\), contradicting (3) because \(be=2\). On both slices (4) is at most zero, so it must be zero on both. Therefore \(r=r'=4b^2\), which, since there are at most four coincidences, forces \(b=1\) and four unbalanced pairs on every very general slice in either order. The common image is then a line by the quartic degree of the maps. For \(b=2\) any shared image would necessarily give an unbalanced graph, and is thus impossible.

In this four-pair case \(W\) is orthogonal to the isotropic nonzero fiber \(l\) and has square zero, so Hodge index gives \(W\in\mathbb Rl\). Consequently
\[
        2L+\sum_\Theta (L\Theta)\Theta=c' l
\]
numerically on the first K3. The coefficient \(c'\) is integral. Intersect with \(f\). The numerator \(2b+\sum L\Theta\) is even since four old and four new terms are odd, and \(fl=2\). On a K3 integral numerical equivalence is linear equivalence. This makes \(2L\) linearly equivalent to an integral vertical divisor, so \(2P_1\) is trivial on the transverse generic curve of each very general first slice. The identity holds on \(C/K\). Spread the line-bundle class over the smooth transverse parameter open and use separatedness of its relative Jacobian, since the very general first-parameter lines are dense. A line bundle on a proper geometrically integral curve with zero Picard-scheme class is trivial over its field (equivalently use descent of its one-dimensional space of sections). \(P_1\) itself is nontrivial. On the first slice \(L\) has odd degree on a component of an old split \(I_2\). Every integral vertical divisor has even degree there by the two-component intersection matrix. Triviality on the global generic curve would make its lift vertical on a very general first slice, contradicting that degree. This proves the promised exact order.

## The infinite primitive case

If the images are distinct, or all general coincidence graphs are balanced, both projected squares are \(-2b^2\). Equation (5) shows that every global vertical divisor has \(k=0\) (restrict to a very general slice). Thus \(k\) is well-defined on actual generic line bundles by lifting to \(R\). Smoothness gives lifts by closure, and their kernel consists of vertical divisors. For \(b=1\) the nonzero minimum possible \(|k|\) on the degree-zero group of such line bundles is one and \(P_1\) attains it. For \(b=2\) every degree-zero class has even \(k\), since the factor pullbacks have even degrees and the diagonal has degree one. Here \(P_2\) attains two. These are actual infinite-order translations, primitive in the indicated integral degree-zero group, without an assertion that every rational point of a Picard scheme is a line bundle in every torsor case.

Finally intersect (6) with \(f\). Using (5), \(fl=2\), and \(f\) perpendicular to all component differences, its contribution is
\[
 f(D'_0-D_0)=-2nkW^2/b-n^2mW^2.
\]
The first slice gives \(B'_0-B_0\), the exchanged one gives \(A'-A\). Together, including \(m=0\) by linearity, they give
\[
 k'=k+bnm,\qquad A'-A=B'_0-B_0=4bnk+2b^2n^2m.                    \tag{7}
\]
This calculation uses every reducible fiber and applies equally in the balanced shared-image case. Equations (2), (3) and (7) are the geometric input for the companion trace argument.

## An actual order-two pair on the symmetric surface

Now specialize to \(Y\) given by \(y^2=x^3+z^4x+1\). Choose two distinct complex roots \(c_1,c_2\) of \(c^3=-1\) and a square root \(d_i^2=c_i\) for each. The three sections
\[
          p_0=(0,1),\qquad p_1=(c_1,d_1z^2),\qquad p_2=(c_2,d_2z^2)
\]
are fixed by the lift \(\alpha:(z,x,y)\mapsto(-z,x,y)\). Each misses the zero section. Any two meet only at infinity, and there they meet once transversely. Indeed in the chart \(t=1/z,\ X=t^2x,\ Y'=t^3y\), the equation is \(Y'^2=X^3+X+t^6\). All three pass through \(X=Y'=0\) in the smooth fiber at \(t=0\). The coordinate pair \(t,Y'\) is regular there, and the three expansions for \(Y'\) are \(t^3,d_1t,d_2t\) with distinct linear coefficients. Using the R006 identity \(S_pS_q=|p-q|^2/2-1\) shows that these are three mutually orthogonal roots of the section lattice.

Take \(h_1=p_0+p_1,\ h_2=p_0+p_2\) using the actual elliptic group law. Both have square four, inner product two, and represent distinct classes modulo \(2\Lambda\) since their nonzero difference has square four. The lift \(\alpha\) preserves each fiber class \(H_i\). It acts trivially on both conic parameter lines because it fixes the smooth old fiber \(E_0\) pointwise and \(\beta_i|_{E_0}\) is surjective of degree two. Thus every smooth general conic is preserved. Its branch pair over \(B\) is invariant under \(\gamma:z\mapsto-z\). As the branch-pair map is nonconstant, a general pair is \(\{z,-z\}\) away from the fixed base points. The two images are the same line of such pairs in \(\operatorname{Sym}^2 B\).

At a general coincidence both conics are unramified over zero. On either conic the nontrivial involution \(\alpha_i\) lifting \(\gamma\) fixes the two points over zero, which are its only fixed points on that rational curve. Every isomorphism \(\theta:C_1\to C_2\) over \(B\) intertwines \(\alpha_1,\alpha_2\). Indeed \(\theta\alpha_1\theta^{-1}\) is one of the two lifts of \(\gamma\) to the double cover \(C_2\), and only \(\alpha_2\) fixes both points over zero. The other lift differs by the deck involution, which exchanges them. Hence the diagonal action of \(\alpha\) preserves *each* graph, and preserves the diagonal divisor. If the diagonal degree on a graph is one, its sole intersection point with the diagonal is fixed and lies over zero.

A balanced distribution would therefore give two common conic points on \(E_0\). They are distinct, because the two graphs meet one another only over their branch values, excluding zero here. Thus the two conics would cut the same degree-two divisor on \(E_0\). The sum of that divisor's two points in the old elliptic law equals \(h_i(0)\) for the \(i\)-th pencil. This follows from its reflection \(x\mapsto h_i-x\), also on the smooth \(E_0\). But \(h_1(0)-h_2(0)=p_1(0)-p_2(0)\ne0\), since \((c_1,0),(c_2,0)\) are distinct two-torsion points. Each coincidence is therefore unbalanced generically. The two graphs impose (3), and the specified \(P_1\) has exact order two. This example supplies a geometric reason that a claim of an infinite primitive translation at every pair on this surface would fail. The universal slab statement uses the actual moving graph curves in this case.

# An actual movable residual outside the absolute affine-level cone

Independent R008, candidate for nonauthor verification. Use the absolute smooth twelve-nodal banana resolution \(R\), coordinates and groups of independent absolute_banana_cones_006.md and the two sharp transverse slabs and affine-level cone \(K_0\) of independent primitive_components_007.md and affine_residual_007.md. The model has zero boundary. We construct integral **movable** classes surviving both slab families in every original unimodular/section frame, as well as the original Gauss and section-height normalization, that fail a remaining common-Voronoi vertex. We give one additional explicit big effective generator covering this exhibited family. These statements concern the proposed local reduction and include no assertion that the witnesses are global height minima under arbitrary words.

## 1. Three shallow holes and 27 actual level surfaces

Use the Euclidean \(E_8=D_8\cup(D_8+(\tfrac12)^8)\) and the regular projections \(p_i\) given by \(v_1=(1,0),v_2=(0,1),v_3=(1,1)\). Choose
\[
 h_1=(2,1,1,1,1,0,0,0),\quad h_2=(-2,1,-1,0,0,1,1,0),\quad
 h_3=h_1+h_2,\qquad x_i=h_i/3.
\]
All \(h_i\) have square eight; the first two span dimension two modulo \(3\Lambda\). Each \(x_i\) has squared nearest distance \(8/9\). Its nine nearest lattice points \(T_i\) comprise zero and the roots \(r\) with \(\langle h_i,r\rangle=3\). No nonroot can tie since \(2|x_i|<2\); all root scalar products are at most three. Each nearest set forms a regular eight-simplex with pairwise squared distances two and centroid \(x_i\). These assertions follow directly from the 112 integral and 128 half-integral root coordinates, exhaustively checked by shallow_flop_checks_008.py. In particular \((x_1,x_2)\) is an actual vertex of the common subdivision: the first two individual cells already meet at a vertex in each slot.

The nine corresponding sections \(S_t\) on \(Y\) are disjoint \((-1)\)-curves. The class \(L_i=3O+h_i+3F_Y\) has square one and
\[
                         L_i S_t=3q(t)-\langle h_i,t\rangle\ge0 .
\]
It is the line class of their plane blowdown: contracting the nine gives a smooth rank-one rational surface, hence the plane, and \(L_i\) is orthogonal to those sections, primitive of square one with positive fiber intersection. All elliptic fibers are irreducible. No three of its nine basepoints are collinear, since the proper transform of such a line would have nonpositive elliptic fiber degree and cannot be an entire genus-one fiber. We have \(\sum_{t\in T_i} S_t=3L_i-F_Y\), by the centroid and section formula. Let
\[
                P=\sum_{i=1}^3\sum_{t\in T_i}G_{v_i,t}.
\]
Each of the 27 surfaces is an actual \(Y\), using the regular triangular symmetries. Its matrix, centers and dual value are
\[
 Q(P)=\begin{pmatrix}18&9\\9&18\end{pmatrix},\qquad
 \lambda(P)=Q(P)x,\qquad {\cal L}_x(P)=0 .                              \tag{1}
\]
In fact each summand individually has value zero. By R007, \({\cal L}_x\) is nonnegative on the entire actual finite-sum cone \(K_0\).

There are exactly 18 triples \((t_1,t_2,t_3)\in T_1\times T_2\times T_3\) with \(t_1+t_2=t_3\). Each of the 27 individual levels is incident to precisely two. These counts are a finite proof by looping over \(9^2\) pairs in the displayed sets, as in the exact script. The triples specify disjoint curves \(\sigma_{(t_1,t_2)}\) on \(R\), since sections in the same \(T_i\) are disjoint. Each has normal bundle \(\mathcal O(-1)\oplus\mathcal O(-1)\): near the section pair the old group schemes are smooth and the two normals of the surface sections give the two relative tangent lines of degree \(-1\). Each has \(P\)-degree \(-3\). Indeed each color of levels contributes \(-1\) for its containing surface and zero for the other eight.

## 2. A projective flop of precisely the 18 curves

Fix any one support surface \(S=G_{v_i,t}\), \(t\in T_i\). Use another coordinate \(p_j\) to identify it with \(Y\); on it the third projection \(p_l\) is a section translation and possibly inversion in that elliptic coordinate. Denote by \(L,L'\) the two plane line classes from slots \(j,l\) on \(S\). Then
\[
                 P|_S=3D,\qquad D=L+L'-F_Y,\quad LL'=5,\quad D^2=0.   \tag{2}
\]
The first color contributes \(-F_Y\); the other two contribute \(3L-F_Y\) and \(3L'-F_Y\). Both line classes have square one and elliptic fiber degree three. Their two normalized lattice centers differ, up to sign, by \(t-x_i\). The surface pairing gives \(LL'=1+\tfrac92|t-x_i|^2=5\). Exactly the two incident triple sections are contracted by both plane systems.

Consequently \(P+3F\) is nef. On a support it restricts to \(3(L+L')\); outside the supports \(P\) is effective and \(F\) nef. Its only null curves are the 18 triples. A curve outside the support with \(F>0\) has strictly positive intersection, and every old vertical curve tests positively against \(P\) by the R006 relative ampleness criterion \(0<k<\min(A,B)\). It is big as \((P+3F)^3\ge3(P+3F)^2F>0\). The basepoint-free theorem gives a small birational contraction with precisely these fibers, using the normal connected-fiber model and a sufficiently divisible multiple.

Flop all 18 curves over this contraction. This is the projective ordinary threefold flop \(R\dashrightarrow R^+\); a concrete construction blows up the disjoint \((-1,-1)\) curves, then uses the other ruling in every exceptional \(\mathbb P^1\times\mathbb P^1\). Locally the common plane map in slots 1 and 2 gives the usual node at each pair of plane basepoints: their two transverse pencil generators are local parameters on each plane, with the equality of the ratios giving the two-by-two determinant. The old elliptic pencil supplies its first small resolution. Thus substituting the other small resolution at these isolated points is the ordinary local operation. It is projective over the common contraction: equivalently take relative Proj of the divisorial algebra of the transform of \(P\), which is relatively ample on the new rulings (\(P\)-degree \(+3\)), and is an invertible algebra in degree one off the nodes. Finite generation here is local, the usual opposite small resolution at a node, also for the positive third Veronese. The source \(R^+\) is smooth projective with \(K=0\). Write a superscript \(+\) for strict transforms. A support surface \(S^+\) is the blowdown of the two incident triple sections in \(S\). It misses the other chosen curves. On the common blowup each incident section has normal degree \(-1\) in \(S\), and its lift in the exceptional quadric is contracted by the other ruling. Hence if its contracted sections are \(E_a,E_b\), the pullback to \(S\) of \(P^+|_{S^+}\) is \(3(D-E_a-E_b)\): it agrees away from the two curves, and intersection zero with either exceptional section gives the coefficients.

Use the plane model of \(L\) with exceptional curves \(E_1,\ldots,E_9\), so \(F_Y=3L-\sum E_i\). Write \(L'=5L-\sum m_i E_i\). The multiplicities are nonnegative integers, two are zero, their sum is 12 and the sum of their squares is 24. The only remaining nonzero list is \((3,2,2,2,1,1,1)\); this is checked by the integer partitions in the replay or by subtracting one from each of seven positive entries. Label the triple entry \(A_0\) and the double entries \(B_1,B_2,B_3\). The corrected class \(D'=D-E_a-E_b\) equals
\[
      3L-2E_{A_0}-\sum_{j=1}^3 E_{B_j}
      =(L-E_{A_0})+(2L-E_{A_0}-\sum_{j=1}^3E_{B_j}).                   \tag{3}
\]
The two terms are the free pencils of lines through one point and conics through four points in general position. On the plane blown up in those four points the combined map to the product of their parameter lines is birational: a general line and conic through \(A_0\) have one further intersection. The only contracted curves there are the three strict lines \(A_0B_j\). Indeed a curve contracted by the first pencil is a component of one of its fibers; the only reducible fibers on this four-point blowup are the three lines \(A_0B_j\) and their exceptional partners, of which the second pencil contracts just the line. The generic fiber of the first meets the other pencil in degree one. On \(S^+\) there are in addition three remaining exceptional curves with \(m_i=1\). Thus \(D'\) descends nef of square two with exactly six null curves there.

Globally \(P^+\) is nef: curves outside its effective support test nonnegatively; each support tests by (3). Its cube is \(\sum_S(P^+|_{S^+})^2=27\cdot9\cdot2=486\). On the common blowup the ordinary flop changes a triple product by minus the sum of the products of the three old curve degrees. For an explicit check, if the exceptional quadric is \(E\) and a divisor has old degree \(q\), its new pullback is its old pullback plus \(q E\). Here \(E^3=2\) and \(E^2\) against an old pullback is minus its old curve degree. Expanding yields the stated sign. Hence
\[
       (P^+)^2F^+=2\det Q(P)-18\cdot9=324,\qquad
       (P^+)^2(P-3F)^+=-486.                                            \tag{4}
\]

## 3. The contraction defined by \(P^+\) is small

Let \(\phi:R^+\to W\) be the normal connected-fiber birational contraction of a sufficiently divisible free multiple \(dP^+\); it exists by nefness, bigness and \(K=0\). The canonical effective divisor \(dP^+\) is the inverse image of an ample hyperplane divisor \(H\) on \(W\), using the corresponding section of the chosen system.

All null curves in this inverse image are disjoint \((-1,-1)\) section curves. To see this, each of the six curves on any \(S^+\) listed in §2 is also on a second support. An exceptional curve with \(m_i=1\) is contracted by \(L\) and has \(L'\)-degree one. A line \(A_0 B_j\) has \(L\)-degree one and \(L'\)-degree \(5-3-2=0\). All are old elliptic sections; each therefore has exactly two nearest slots and plane degree one in the third. They miss every one of the 18 old negative curves: two fixed nearest slot values determine the third, and distinct nearest sections in a slot are disjoint. Hence their ordinary section normals were unchanged by the first flop. Any two such null curves have a shared slot color among their two nearest ones. If their labels there are unequal, the two support surfaces are disjoint, also after the disjoint flops. If those labels agree, the two curves lie on the same \(S^+\), where (3) exhibits its six pairwise disjoint curves. The exact check gives 81 distinct null sections in this hyperplane. A connected positive-dimensional fiber over \(H\) has support one of these isolated curves, since its support is contained in the 27 surfaces where we classified all the curves; no surface maps to a point since every restriction has positive square.

No divisorial exceptional center can be a curve on \(W\). Such a projective curve meets the ample hyperplane \(H\). Near its corresponding exceptional fiber, a smooth rational curve with normal \(\mathcal O(-1)^2\) has a neighborhood with no compact curves other than itself, by Grauert's negative-normal-bundle contraction criterion (contract it to a point in a Stein neighborhood; a compact curve has point image). Properness of \(\phi\) allows shrinking the target neighborhood until its preimage lies in this neighborhood of the whole fiber. A family of positive-dimensional fibers along the putative center is then impossible. This argument concerns the support of the fiber and permits a nonreduced scheme fiber. A center contained in \(H\) would also force a contracted divisor to be one of the support surfaces. [Grauert, Über Modifikationen und exzeptionelle analytische Mengen, §3](https://doi.org/10.1007/BF01441136)

Suppose a prime \(E^+\) maps to a point. It cannot lie over \(H\), by the positive squares of all support restrictions. Thus it is disjoint from every support surface on \(R^+\). On \(R\), its effective strict transform \(E\) cuts each \(S=G_{v_i,t}\) only in the two contracted sections if it meets it at all. Indeed away from those intersections on \(S\) the two models agree (and the other 16 flop curves miss \(S\)). Let \(c_s\ge0\) be the coefficient of such a triple curve \(s\) in the restriction. It is the same on its three incident supports, since the two possible curves on any one support are disjoint of self-intersection \(-1\), giving \(c_s=-E\cdot\sigma_s\). This includes coefficient zero. Write \(A,B,k,\lambda_1,\lambda_2\) for the coordinates of \(E\). Counting the old elliptic degrees of these restrictions in each of the three colors gives
\[
             9B=9A=9(A+B-2k)=\sum_s c_s,\qquad A=B=2k.                  \tag{5}
\]
The third degree is the binary form on the kernel of \(v_3\). Every restriction to \(G_{e_1,t}\) is supported on nearest sections of the second line class \(L_2\), so its intersection with \(L_2/3=H_{x_2}\) is zero:
\[
                    f_E(t,x_2)+B U_2=0\quad(t\in T_1).
\]
For \(t\in T_1\), \(q(t)=\langle x_1,t\rangle\); the nine points affinely span eight-space. Subtracting these equations gives \(\lambda_1=A x_1+kx_2\), and the exchanged equations give \(\lambda_2=kx_1+B x_2\). Averaging the displayed equality at the simplex centroid yields \(f_E(x)+4A/9+B U_2=0\). Thus \({\cal L}_x(E)=A/9-5k/9=-k/3\). By (1), (5) and the now fixed \(\lambda\)'s, all twenty coordinates give
\[
                           E=(k/9)(P-3F).
\]
If \(k=0\) this would be a nonzero effective prime of numerically zero class on a projective variety. If \(k>0\), (4) gives \((P^+)^2E^+=-54k<0\), impossible for a nef class on an effective divisor. Positivity in (5) excludes \(k<0\). This finishes the proof of smallness.

## 4. The actual movable counterexample and its effective repair

Under the small map \(\phi\) the strict image \(F_W\) is a Weil divisor. For every sufficiently large integer \(n\), Serre generation makes the reflexive sheaf \(\mathcal O_W(nH-F_W)\) globally generated (using the ample line bundle of \(H\)). On the common codimension-one isomorphism locus the generated sections pull back; on normal \(R^+\) they extend as sections of \(\mathcal O_{R^+}(ndP^+-F^+)\). This leaves no fixed prime. Transform through the first small flops to \(R\). Therefore for every sufficiently large multiple \(m=nd\),
\[
                         D_m=mP-F
\]
is an actual movable integral linear system on \(R\), belonging to the finite-sum effective movable target. All satisfy \({\cal L}_x(D_m)=-1\); thus they lie outside \(K_0\), even allowing its entire original-pencil stabilizer. This is a rank-two-modulo-three shallow vertex with all \(U_i=5/9\). The sufficient Hodge and simple surface-restriction tests in deep_slices_008.md do not certify it at equal weights.

For every old frame, every translated deep-pair slab of mixed step \(b=1,2\) has strictly positive slack on \(P\). Use both linear signs \(\Phi^\pm=m_z/4\pm k'/(2b)\). Their nonnegativity on each affine level is the direct primitive-row calculation of affine_residual_007.md §4; it uses only the E8 type of the tested deep pair. If a sign vanished on \(P\), it would vanish on all nine first-color levels. In the tested frame they have the same primitive row \(r\), and their lattice labels form the same regular simplex up to lattice automorphism and translation and possibly common sign. The level formula has its only label-dependent term \(q(rz-t)\), so \(rz\) would be their unique circumcenter. It is a half-lattice point, whereas the actual circumcenter is a lattice translate of an order-three shallow point. This is impossible. The integral degrees imply \(\Phi^\pm(P)\in\frac14\mathbb Z\), hence \(\Phi^\pm(P)\ge1/4\) uniformly in all such frames. Since \(\Phi^\pm(F)=1\), all \(D_m\) for \(m\ge5\) pass both families strictly, even in every old frame. This includes every available geometric slab on the symmetric surface and even the additional numerical slabs there; on the family with trivial \(j\)-base stabilizer all the R007 distinct-branch configurations are available.

The binary \(Q(D_m)=mQ(P)\) is already Gauss-reduced, \(0\le2k=A=B\). Its trace is minimal among unimodular frames since the shortest nonzero value of \(Q(P)\) is 18 and both basis lengths attain it. Old section translations can minimize \(d\) since \(Q>0\); they preserve the all-frame conclusion and nonmembership of the invariant \(K_0\). The companion height is nonnegative on these actual effective classes. Thus these are counterexamples to inclusion of the stated local-test residual, including integral basis and section-height normalization. An uphill sequence of pseudo-maps, or an absolute orbit representative minimizing the common height over **all words**, remains a different condition.

There is an explicitly specified genuine effective generator even without a bound for the Serre-generation threshold. Each \(S^+\) is the plane blown up at seven points, has \(K^2=2\) and \(\chi(\mathcal O)=1\). By adjunction and Riemann–Roch on a smooth Calabi–Yau threefold, \(c_2(R^+) S^+=12\chi(\mathcal O_{S^+})-2 (S^+)^3=8\). Therefore \(c_2(R^+)P^+=216\). Vanishing for the nef big multiple and invariance of sections under small maps give \(h^0(R,kP)=81k^3+18k\) for every positive integer \(k\). On a general old abelian fiber \(h^0(kP|F_b)=243k^2\), by ampleness and the determinant. Subtracting \(q\) general old fibers one at a time from \(5qP\) loses at most \(q\cdot243(5q)^2\) sections. Hence
\[
                h^0(R,q(5P-F))\ge4050q^3+90q,\qquad q\ge1 .
\]
The integral class \(5P-F\) is big and effective, and \(\operatorname{cone}(P,5P-F)\) inside actual effectivity covers every exhibited \(mP-F\) for \(m\ge5\). It also covers the real sector \(sP-tF\) with \(s\ge5t\ge0\) as finite sums. We assert movability for the sufficiently divisible large \(m\) proved above. This finite addition does not give a cover for other vertices or for the full pseudo-automorphism group.

All arguments using the three plane blowdowns work also on the explicit symmetric surface \(y^2=x^3+z^4x+1\). They use actual sections of its \(E_8\), integral nodal fibers and the regular triangular projections. The two small targets are projective unmarked targets constructed here; no infinitude of inequivalent unmarked models or contractions follows. Ordinary domains, full-group finite coverage and the original arbitrary-dimensional A/B/C statements remain open.

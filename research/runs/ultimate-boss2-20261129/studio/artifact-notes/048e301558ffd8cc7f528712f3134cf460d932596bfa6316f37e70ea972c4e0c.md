# The fiber class at an actual central equality map

Independent R014, original-author candidate. Work over a point on the smooth threefold \(R=\operatorname{Bl}_{\Delta}(Y\times_B Y)\), where \(Y\to B=\mathbb P^1_{\mathbb C}\) is a rational elliptic surface with section and twelve integral nodal fibers. The boundary is zero. Write \(F\) for the original fiber, \(\Lambda=E_8\) for the section lattice, \(G=\operatorname{PsAut}(R,0)\) for the full actual group, and \(T(D)=\operatorname{tr}Q(D)\) for the trace on the original generic abelian surface. We use linear classes, equal here to numerical integral classes. Independent R006, absolute_banana_cones_006.md §§1–2, computes these groups of divisor classes and the stabilizer of \(F\). Bryan describes the underlying diagonal resolution. [Bryan, §§3.5 and 5](https://arxiv.org/html/1902.08695v1)

Use the regular directions \(e_1,e_2,e_1+e_2\). Let \(x_3=x_1+x_2\) be three shallow holes for which \(3x_1,3x_2\) are linearly independent modulo \(3\Lambda\). Write \(S_{it}\) for the nine nearest section surfaces in each color \(i\), \(P_x=\sum_{it}S_{it}=3L_x\), and \(G_\triangle\) for the maps with \(T(g^*P_x)=36\) sending the entire third color to the old diagonal direction, of either sign. All statements below hold on every indicated nodal member, including \(y^2=x^3+z^4x+1\), for maps of arbitrary word length.

**The fiber dichotomy.** At any actual equality \(T(g^*P_x)=36\),
\[
 g^*F=F\quad\text{or}\quad g^*F=4g^*L_x-F,\qquad
 g_*F=F\quad\text{or, respectively,}\quad g_*F=4L_x-F.                 \tag{1}
\]
The second alternative has trace 48 on the pullback. Every equality map that sends even one entire source color to one entire target color preserves \(F\). In particular
\[
 b_\triangle=0,\qquad b_*\in\{0,48\}.                                  \tag{2}
\]
The identity realizes zero. We determine the actual group \(G_\triangle\) and the minimizing maps on a negative open sector below. For the possible trace 48, there is only one alternative partition of the 27 labels. The replay exhibits an integral involution meeting the resulting marked intersection tests. Geometric realization of this single alternative is open.

## Compatible target centers

Independent central_rigid_trace_013.md proves that the strict images of the 27 primes at equality consist of three disjoint-nine-section blocks in directions \(e_1,e_2,e_1\pm e_2\). Compose on the pullback output with the actual old sign change if necessary. It preserves both \(F\) and the trace of every class. Denote target centers by \(y_i\), orienting the third row as \(e_1+e_2\). The sign will be removed from (1) at the end.

In a block, disjoint section curves have squared mutual distance two. The nine labels form a regular simplex of full affine dimension, with centroid \(y_i\) and squared circumradius \(8/9\). Every other lattice vector \(w\) has squared distance at least two from each vertex, so averaging gives \(|w-y_i|^2+8/9\ge2\). Thus precisely these nine are nearest. The \(A_8\) simplex calculation of shallow_classification_009.md §1 gives \(3y_i\in\Lambda\) of nonzero residue modulo \(3\Lambda\).

The source primes have rank nineteen. This fact forces the target centers to add. In the R006 coordinates a target level in row \(v\) is \((v^{\mathsf T}v,v^{\mathsf T}t,|t|^2/2-1)\). Project away its last coordinate. The three independent row matrices and the full affine dimension of each of the first two simplices already give rank nineteen. Consequently the last coordinate, on these 27 vectors, must be a linear combination of the other nineteen. On the first and second blocks the linear gradients in the label \(t\) must be \(y_1,y_2\), respectively, by the constant circumradius. On the third block the slot coordinates give their sum as gradient, which must equal \(y_3\). Hence \(y_3=y_1+y_2\).

The nonzero first two residues cannot be dependent. Dependence with nonzero sum would give \(y_2=y_1\bmod\Lambda\). The actual plane-chord moving curves of chord_and_slice_pencils_008.md §1, transported by old section translations, make \(\mathcal L_y\) nonnegative on the full effective cone in that case. It vanishes on these 27 levels and takes value one on \(F\). Their sum could not be big, whereas \(P_y=g^*P_x\) is big by its section ring. This excludes the dependent case on every member. Thus \(y\) is another independent triple. Independent shallow_classification_009.md transfers the proofs of the small models to every such marking by construction with its actual plane blowdowns. It uses no geometric Weyl symmetry of \(Y\).

## A pairing supplied by the projective systems

For any such marking \(z\), use the first smooth projective flop and small contraction \(R\dashrightarrow R_z^+\to W_z\) of shallow_flop_residual_008.md §§1–3. The first step flops 18 disjoint section curves. A multiple of \(P_z^+\) pulls back a very ample Cartier class on \(W_z\). Define
\[
                 B_z(D,E)=P_z^+D^+E^+ .
\]
At an actual equality the complete section algebras of \(P_y\) and \(P_x\) identify. Their projective contractions are isomorphic, with corresponding marked primes. Both small contractions are isomorphisms away from finitely many points of their targets. Indeed their exceptional loci have dimension at most one and a positive-dimensional fiber contains a curve component there. A general common hyperplane of a sufficiently divisible multiple misses those finitely many points on both sides. Intersections of any two strict divisors restricted to this hyperplane agree under its isomorphism. Dividing by the common multiple proves
\[
                    B_y(g^*D,g^*E)=B_x(D,E).                            \tag{3}
\]
This argument allows any additional exceptional fibers away from the marked surfaces.

Write \(P=P_z\) in the following values. The first flop, with \(P\)-degree \(-3\) and \(F\)-degree one at each of its 18 curves, gives
\[
 B(P,P)=486,\quad B(P,F)=324,\quad B(F,F)=54,\qquad
 B(P,S)=18,\quad B(F,S)=12                                             \tag{4}
\]
for every marked prime \(S\). The first, second and fourth values are computed in R008. Before the flop \(PFS=18\) on an old abelian fiber. Each of the two first centers in \(S\) contributes a correction \(-(-3)(1)(-1)=-3\). The other centers have \(S\)-degree zero. Also \(PF^2=0\) before the flop. These give the remaining two values.

Each diagonal entry is \(-12\). Indeed \(P^+|_{S^+}=3H\) for \(H\) the pullback of \(\mathcal O(1,1)\) on the quadric obtained by contracting six disjoint curves of \(S^+\), and adjunction gives \(S^+|_{S^+}=K_{S^+}\). Distinct marks of one color have pairing zero. For distinct colors their intersection before the flop is the old section pair with those two values because the two regular projections together are an old triangular change of coordinates. Let \(t_k\) be its value in the remaining row and \(d_k\) its degree against that row's plane line class. Then
\[
                   B(S_i,S_j)=3\max(0,d_k-1).                          \tag{5}
\]
The full sum of nine in each slot is three times its plane pullback minus \(F\). The two fixed nearest labels have plane degree zero, giving \(3(d_k-1)\) before the flop. If \(d_k=0\), this section pair is a first center with correction \(+3\). Only a center contained in both marks can contribute.

The restriction of \(B_z\) to the nineteen-dimensional marked span is nonsingular. One exact integer certificate uses all nine in each of the first two colors and the first of the last color in the representative of R008, sorted by doubled Euclidean coordinates. Its Gram determinant is \(15179941387074281472\). Adding \(F\) gives determinant \(-2459150504706033598464\). The replay constructs every entry by (4)–(5) and uses fraction-free elimination. R009's classification gives the same matrix in a transported marking at every independent triple. Label translations and simultaneous lattice isometries in this calculation transport plane degrees and incidences. All surface models are constructed with their actual section labels.

Let \(H=g^*F\). From (3) and the constancy in (4), \(H-F\) is orthogonal on the \(y\)-side to every marked prime, and \(B_y(H,H)=54\). Write \(V=3F-2P_y\). It spans that orthogonal complement by (4) and the two nonzero determinants. Directly \(B_y(F,V)=-486\) and \(B_y(V,V)=-1458\). Thus \(H=F+cV\) gives \(c=0\) or \(-2/3\), which proves the pullback assertion (1). The pushforward assertion is obtained by applying \(g_*\) to the same identity. Both are invariant under undoing the old output normalization since it fixes \(F\). The trace of the second class is \(4\cdot36/3=48\). This use of (3) constrains actual maps without assigning any map to the reflected vector.

## A full unmixed color determines the actual old pencil

If \(g\) sends one entire source color to one target color, their nine-term sums on their respective copies of \(R\) are \(3A-F\) and \(3A'-F\) with \(A,A'\) integral pullbacks of plane line classes. Their equality under pullback forces \(g^*F-F\in3\operatorname{Pic}(R)\). In the reflected alternative the difference is \(4L_y-2F\). Its slot coordinates modulo three disallow this divisibility. In fact writing \(h_i=3y_i\), the slot vector of \(L_y\) is
\[
             (2h_1+h_2,\ h_1+2h_2).
\]
This follows from summing the nine labels in each row, with \(y_3=y_1+y_2\). At least the first entry is nonzero modulo \(3\Lambda\) by independence. Multiplication by four preserves this obstruction, and \(F\) has zero slots. This proves (2), with a geometric exclusion that holds for the full group, also on the symmetric member.

The exact \(G_\triangle\) consists of arbitrary old section translations, allowable common base lifts, and signed permutations of the two coordinate axes in the old integral basis. Indeed preservation of \(F\) gives the old group description of R006. Within it the third color going to the diagonal forces the first two rows to the two distinct coordinate axes. Conversely all stated maps have this property and attain 36. Thus \(G_\triangle=\operatorname{Stab}_G(T)\), including the numerical kernel if one uses actual maps. A trace stabilizer fixes the fiber by \(T(g^*F)=0\) and (1), applied since it also fixes \(T(P_x)\). In the old group precisely the integral orthogonal matrices preserve the trace on all classes. This argument determines the set of maps even when the bare base admits extra automorphisms.

## Only one alternate partition and three possible additional trace functionals

All nine members of any target color are pairwise \(B_y\)-orthogonal. By (3) their nine preimages must be pairwise \(B_x\)-orthogonal. In the full graph (5) there are exactly six pairwise-orthogonal nine-subsets. The three original color blocks form one partition. The other three blocks form a second partition and contain exactly three labels of each original color. There is no further partition. For a direct reproduction, index the three R008 nearest simplices by \(i=0,1,2\), sorting their nine doubled-lattice labels lexicographically and coding each slot by a nine-bit mask with the first label at bit zero. The second partition, as triples of masks, is
\[
                   (98,22,261),\qquad(145,104,26),\qquad(268,385,224).
\]
The exact replay enumerates orthogonal subsets by always taking their next smallest remaining vertex and retaining its zero-pairing neighbors. It then checks every disjoint pair and its complement. This computation directly uses the projective pairing, independently of the earlier count of 488 rank-compatible partitions.

A pencil-preserving map acts by an old integral row transformation and transports whole colors. A changed equality map has no entire color in common, by the divisibility result. It would therefore exchange the original and the second partitions. In fact the second alternative passes all full-lattice tests used here. In the same reference marking the replay specifies a permutation preserving (5) and exchanging the two partitions. Send \(F\) to \(4L_x-F\). The exact resulting linear map on the full twenty-dimensional integral Picard lattice sends all 27 primes according to that permutation, is an involution and preserves \(B_x\). To check integrality, the program uses pairings with a unimodular simple-root basis in both slots and solves a full rational linear system whose initial twenty vectors have index nine. Preservation of the marked form together with (4) proves the isometry on all classes. Consequently even an integral marked isometry with the requested fiber image leaves a genuine projective realization question.

For \(D=\sum_\alpha c_\alpha S_\alpha+uF\), write \(c=\sum c_\alpha\), let \(p_i\) be the three original block sums of coefficients and \(q_i\) the three second-partition block sums. On the cone through the neighborhood \(U\) of changed_pencils_013.md, every minimum is a central equality map, and the cone is in the actual effective movable target. If no changed equality exists the exact minimum there is \(c+\min_i p_i\). If one exists the exact minimum is
\[
              c+\min\{\min_i p_i,\ \min_i q_i+48u\}.                   \tag{6}
\]
Every pure trace functional occurs by old triangular permutations. Given a changed equality, normalize its output sign and compose there with the regular triangular permutations to send any one of its three blocks to the diagonal. The central sum still has trace 36 and (1) again gives fiber trace 48. The higher trace cost is one precisely on that nine-block. This realizes all three additional functionals simultaneously if any occurs. Both descriptions are independent of the chosen expression for \(D\). The old block sums and \(c\) are read from the three matrix coordinates, \(u=\mathcal L_x(D)\), and the numerical involution above identifies the mixed sums with old ones on the marked span.

Suppose the smallest coefficient in the first two colors exceeds the largest in the third by \(\delta>0\). For \(D=\sum c_\alpha S_\alpha-sF\) in this local cone and \(0\le s\le\delta/8\), the identity is a full-group minimum. When \(s<\delta/8\), precisely the elements of \(G_\triangle\) minimize. Each mixed block replaces six of the third-color labels by six higher-cost labels, giving \(q_i-p_3\ge6\delta\). Its largest possible saving is \(48s\). The other two pure blocks also cost strictly more. At the endpoint further ties are allowed. This evaluates an open negative side of the original effective movable cone using actual maps. At the unweighted center the R013 large-\(n\) rule gives either \(36n\) or \(36n-48\) for every real \(n\ge23\), with one choice for the whole tail. The integer 23 is the threshold in that minimization rule. Movability at a particular smaller multiple still requires its own system.

The companion determines what the remaining pencil would force on the projective small contraction. The complete global effective movable coverage, the ordinary-domain conditions and the unmarked finiteness assertions remain open. These are absolute threefold results. They do not resolve the arbitrary-dimensional absolute and relative A/B/C mission or its formulation bridges.

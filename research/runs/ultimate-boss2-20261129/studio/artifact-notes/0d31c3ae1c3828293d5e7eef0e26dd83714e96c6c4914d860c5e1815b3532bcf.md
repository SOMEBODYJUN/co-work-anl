# Shallow slices on the absolute banana threefold

Independent R009, original-author candidate. Let \(R=\operatorname{Bl}_\Delta(Y\times_B Y)\), for a rational elliptic surface with section and twelve integral nodal fibers over \(B=\mathbb P^1_{\mathbb C}\), and let the boundary be zero. We retain the actual integral lattice \(\operatorname{Pic}(R)=\operatorname{Sym}_2(\mathbb Z)\oplus\Lambda^2\oplus\mathbb Z\), \(\Lambda=E_8\), and the three regular projections \(p_i\) with rows \((1,0),(0,1),(1,1)\) of independent absolute_banana_cones_006.md §§1–2. Put \(x_3=x_1+x_2\), \(T_i=\{t\in\Lambda:|x_i-t|=\rho_i\}\), \(\rho_i=\operatorname{dist}(x_i,\Lambda)\). A shallow hole means an individual Voronoi vertex of radius below one. A common vertex refers to the joint subdivision for all three arguments in dimension sixteen. The distinction matters in the table below. The affine-level cone \(K_0\) and its dual test \(\mathcal L_x\) are those of independent affine_residual_007.md §2. The lattice symmetries in the following classification transport calculations; the divisors, sections, contractions and flops are constructed on the given variety for each set of labels.

## All pairs of actual shallow holes

Use the sum-zero hyperplane in nine Euclidean coordinates, with \(A=\mathbb Z^9\cap\mathbf1^\perp\) and
\[
 \Lambda=\{u\in\tfrac13\mathbb Z^9:\ \sum u_i=0,\ u_i-u_j\in\mathbb Z\}.
\]
This is the index-three even unimodular extension of \(A_8\). Its roots are the 72 differences of coordinate vectors and the 168 vectors represented, as functionals on the hyperplane, by the signed sums of three distinct coordinates. To put any shallow hole in this model, its nearest lattice points affinely span and all have pairwise squared distance two: their mutual distances are below two and the lattice is even. There are exactly nine, forming a regular eight-simplex of squared circumradius \(8/9\). Translate one vertex to zero. The eight remaining roots generate a copy of \(A_8\) by their Gram matrix (diagonal two, off-diagonal one). Its index is three, and the discriminant group of \(A_8\) is cyclic of order nine. The unique subgroup of order three determines the extension. Thus an isometry of simplices extends to an isometry of the ambient lattices. In coordinates take \(9x_1=(-8,1,1,1,1,1,1,1,1)\). This point is a shallow hole: zero and the eight coordinate differences from the first index at squared distance \(8/9\) are its nine nearest (the root inequalities, or the script, test this directly). Arbitrary permutations fix its class modulo \(\Lambda\).

Let \(h=3x_2\) and consider its residue in \(\Lambda/3\Lambda\). The subgroup \(3\Lambda\) consists of the integral sum-zero vectors with all coordinates congruent modulo three. Write the coordinates of \(h\) as \(m_i+c/3\) with \(c=0,1,2\). Let \(n=(n_0,n_1,n_2)\) count the three residue classes of the integers \(m_i\). A simultaneous cyclic shift in these three labels gives exactly the same residue data: two sum-zero representatives are equivalent precisely when their nine integer residues differ by a common shift. Up to the permutations fixing the first shallow class we use the lexicographically largest cyclic rotation of \(n\). Conversely these data suffice; the coordinate sum condition on the counts is \(n_1+2n_2=0\bmod3\). Addition of \(3x_1\) increments \(c\) cyclically at unchanged count type. The entries below are the least squared norms of the class at each fractional part. The final column counts ordered residues with a fixed fractional part, for this fixed first hole, before taking coordinate permutations.

| \(n\) | \(c=0\) | \(c=1\) | \(c=2\) | Size |
|---|---:|---:|---:|---:|
| (3,3,3) | 6 | 8 | 8 | 560 |
| (4,4,1) | 8 | 4 | 4 | 630 |
| (5,2,2) | 4 | 6 | 6 | 756 |
| (6,0,3) | 6 | 2 | 8 | 84 |
| (6,3,0) | 6 | 8 | 2 | 84 |
| (7,1,1) | 2 | 4 | 4 | 72 |
| (9,0,0) | 0 | 8 | 8 | 1 |

For a direct finite proof, enumerate nondecreasing nine-tuples \(v=3h\) with \(v_i\equiv c\bmod3,\ \sum v_i=0,\ \sum v_i^2\le72\). Every coordinate lies between \(-8\) and 8. Each displayed minimum is attained; orbit counts are the multinomials \(9!/\prod n_j!\), divided by three only at (3,3,3). They total \(3^8\) over the fractional parts. At every minimum-eight entry the nearest set of \(x_2\) is a full simplex of nine, as checked directly by `two_shallow` in shallow_slice_checks_009.py; the other entries have radius below \(\sqrt{8/9}\). Every shallow point has \(3x_2\in\Lambda\) from the coordinate model above. This proves both necessity and sufficiency without invoking a classification of holes.

Here is the full incidence for two shallow slots. An incidence is a triple \((a,b,a+b)\in T_1\times T_2\times T_3\). Columns of degrees below give the number of incident triples at an individual level, with exponents recording the number of such levels of that degree. Slots one and two have the identical histogram. The nearest sets are computed in ninths by testing zero-sum lattice vectors of common residue \(0,3,6\bmod9\) whose individual coordinates differ from \(9x_i\) by at most nine; retain the true minimum. All eight-dimensional distance and incidence calculations are exact in the replay.

| \((c,n)\) | \(\rho_3^2\) | \(\#T_3\) | Triples | Degrees in slots 1,2 | Degrees in slot 3 |
|---|---:|---:|---:|---|---|
| (0,441) | 4/9 | 1 | 4 | \(0^5 1^4\) | 4 |
| (1,333) | 8/9 | 9 | 18 | \(2^9\) | \(2^9\) |
| (1,630) | 2/9 | 1 | 6 | \(0^3 1^6\) | 6 |
| (1,900) | 8/9 | 9 | 0 | \(0^9\) | \(0^9\) |
| (2,333) | 2/3 | 3 | 9 | \(1^9\) | \(3^3\) |
| (2,603) | 2/3 | 3 | 6 | \(0^6 2^3\) | \(2^3\) |
| (2,900) | 0 | 1 | 9 | \(1^9\) | 9 |

It follows that there are exactly two simultaneous three-shallow types. In the (1,900) type \(x_2=x_1\bmod\Lambda\), and the actual chord family gives \(\mathcal L_x\ge0\) on the entire effective cone by independent chord_and_slice_pencils_008.md §1. In the (1,333) type the first two order-three residues span a two-space. Its representative is necessarily the R008 rank-two triple by that example's independence and the classification. For fixed first shallow class it has 560 distinct second residues. There are 1920 first shallow classes, from the sum of sizes of the least-norm-eight entries (counting each of their fractional parts).

## Actual small models and effective repairs

For any rational triple \(x_i\) with all \(\rho_i<1\), set on the actual surface
\[
 H_y=O+y+(1+|y|^2/2-\rho(y)^2/2)F_Y,
 \qquad H_yS_t=(|t-y|^2-\rho(y)^2)/2.
\]
This is big and nef of square \(1-\rho(y)^2>0\), with \(H_y F_Y=1\), by the surface test of independent contracted_schoen_005.md §2. An irreducible null curve has negative square by the index theorem. An old horizontal curve of degree \(e\) has square at least \(e-2\) by adjunction with \(K_Y=-F_Y\), so a negative horizontal curve is a section. All vertical fibers are irreducible and intersect positively. The exact null curves are consequently the disjoint \(S_t\) for \(t\in T(y)\).

On \(R\) let \(H=\sum_i p_i^*H_{x_i}\). It is nef and big: the two first factors already give positive cube, since the mixed products \((p_i^*H_{x_i})^2p_j^*H_{x_j}=H_{x_i}^2(H_{x_j}F_Y)>0\) for \(i,j=1,2\) distinct. It is relatively ample over the old base by the three strict banana degrees (matrix \(\left(\begin{smallmatrix}2&1\\1&2\end{smallmatrix}\right)\)). Its horizontal null curves project into a null section in each slot and hence are exactly the incidence triples just defined. Distinct triples are disjoint; two distinct sections within any \(T_i\) have squared label distance two. Their normals are the two degree-minus-one directions of the smooth relative group along a section pair. A sufficiently divisible multiple of \(H\) defines a connected small contraction of precisely these curves, by the basepoint-free theorem. Each is an ordinary \((-1,-1)\) curve; flopping all gives a smooth projective small model. For projectivity one may use threefold flop existence with the actual relatively anti-ample divisor \(-F\) (every old curve has \(F\)-degree one), or relative Proj of its opposite rank-one divisorial algebra at the disjoint ordinary nodes as in R008. If the incidence is empty, \(H\) is ample. This supplies the advertised models even at the two inequivalent triangle cases with identical three radii. It also applies to all the nondeep rows of the next table.

All parts of the R008 non-diagonal construction transport to **every** simultaneous independent three-shallow location on each of the actual nodal surfaces being considered. For clarity, this uses the *proof* of independent shallow_flop_residual_008.md §§1–4, not an asserted geometric Weyl action. In each slot take the nine real sections with the new labels and contract them to a plane. On each support the translated other two plane systems have intersection five and precisely two common contracted sections by the table. The basepoints remain in the required general linear position because all old elliptic fibers are irreducible. Its surface calculation, with multiplicities \((3,2,2,2,1,1,1,0,0)\), applies verbatim. The same integral incidence counts and disjointness hold for the 81 residual hyperplane null curves. The degree and affine-span arguments excluding exceptional divisors use just these plane classes and incidences, the integral Picard lattice, and the triple intersections after the 18 flops. With \(P_x=\sum_{i,t\in T_i}G_{v_i,t}\), the strict transform therefore has cube 486 and gives the second small contraction of R008. Its smallness makes the actual systems \(mP_x-F\) movable for all large sufficiently divisible \(m\); \(\mathcal L_x(mP_x-F)=-1\). Both signed families of the R007 slabs are strictly satisfied in every old frame for these \(m\) as in R008. The R008 section estimate produces the integral big effective \(5P_x-F\). No step requires a new self-map of \(Y\) interchanging its two plane markings.

There is a finite collection of real full-dimensional local repairs. Choose an actual section translation in each of the two slots to put representatives of \(x_1,x_2\) in a bounded lattice parallelepiped. This leaves at most \(1920\cdot560\) ordered non-diagonal representatives. For fixed such \(x\), the 27 actual generators \(G_{v_i,t}\) all lie on \(\mathcal L_x=0\) and span its nineteen-dimensional kernel: three row matrices are independent, and first/second-slot differences of the simplex vertices independently span sixteen lattice parameters. A full linear functional is then left only in the last scalar. The equal positive sum \(P_x\) is in the relative interior of the polyhedral cone of these 27 vectors. Adding \(F\) and \(5P_x-F\), which evaluate to opposite signs, gives a rational polyhedral cone in actual finite-sum effectivity containing an ordinary neighborhood of \(P_x\) and of every relative-interior point of that nineteen-dimensional face cone. For example write such a point with each coefficient positive, subtract a small multiple of \(P_x\) with the residual coefficients still positive, and use \(5P_x=(5P_x-F)+F\) to get a positive expression spanning all twenty directions. This covers real, also irrational, perturbations in those neighborhoods. Alternatively local **movable** rational polyhedral neighborhoods of \(P_x\) exist: the small contraction defined by \(P_x^+\) identifies codimension-one sections; for any integral basis \(D_j\), Serre generation makes \(ndP_x\pm D_j\) actual movable for one sufficiently large \(n\) and a free multiple \(dP_x^+\). The cone on their finitely many rays contains \(P_x\) as an interior point. The first (fully specified) collection is effective; the second may depend on the Serre thresholds. Section translations give the same statements in every old section frame. Adding the finitely many representatives and their nearest levels to the finite cone for \(K_0\) provides an inner effective cone whose old-group translates cover these repairs, including the real sectors \(sP_x-tF,\ s\ge5t\ge0\). Its translates are not being identified with the entire effective movable target.

## The complete slice with one fixed shallow slot

Fix \(x_1\) in the above shallow class. Subtract a nearest lattice vector from \(y=x_2\), and choose the nearest center for \(x_1+y\). Each resulting closed cell is \(V\cap(d+V)\), \(d\in\Lambda-x_1\), \(|d|\le2\), where \(V\) is the Voronoi cell of zero. The functional \(\mathcal L_x\) is affine there. In ninths the coordinates of \(d\) have common residue \(2,5,8\bmod9\) and sum zero. Permutations suffice to reduce to the following six nondecreasing vectors: \((-16,2^8),(-7^3,2^5,11),(-7^2,2^7),(-4^5,5^4),(-10,-1^6,8^2),(-1^8,8)\), where the superscripts denote counts. The second yields the empty intersection. The script enumerates all such vectors of norm at most two directly.

The following are all the possible unordered pairs of \((\rho^2,r)\) in the other slots at a genuine common vertex, with \(r=\dim\operatorname{Aff}(T)\). A radius of \(\sqrt{8/9}\) at smaller rank is recorded separately. The margin is \(2\sum_{i<j}U_iU_j-\sum_i U_i^2-2\min U_i\), \(U_i=1-\rho_i^2/2\). Nonnegativity suffices on actual closed movability by the surface theorem of independent deep_slices_008.md §1. A negative margin only reports failure of that uniform sufficient test.

| First pair | Second pair | Margin |
|---|---|---:|
| (0,0) | (8/9,8) | 1/9 |
| (2/9,0) | (8/9,8) | 2/27 |
| (2/9,0) | (1,8) | 1/12 |
| (4/9,0) | (8/9,8) | 1/81 |
| (5/9,0) | (1,8) | 0 |
| (43/72,1) | (7/8,7) | −5/144 |
| (2/3,1) | (8/9,7) | −2/27 |
| (2/3,2) | (8/9,8) | −2/27 |
| (56/81,1) | (74/81,7) | −56/729 |
| (17/24,1) | (67/72,7) | −17/216 |
| (62/81,3) | (74/81,7) | −1/9 |
| (7/9,3) | (8/9,7) | −41/324 |
| (4/5,4) | (8/9,4) | −31/225 |
| (68/81,4) | (68/81,4) | −95/729 |
| (8/9,8) | (8/9,8) | −5/27 |

Exact finite proof of the table: the 240 root inequalities define \(V\) by independent deep_slices_008.md §2. Group coordinates of equal \(d_i\) and sort \(y_i\) in each group. A root inequality on the intersection has bound \(1+\min(0,\langle r,d\rangle)\), so the increasing arrangements of root coordinates on each block give all needed upper bounds by rearrangement. The replay intersects these halfspaces and the sorting constraints starting with the enclosing simplex \(y_i\ge-2,\ \sum y_i=0\). It keeps integer homogeneous coordinates and the full incidence mask of each vertex. For a cut, the new vertices are the surviving ones and intersections with crossing edges; two vertices form an edge exactly when no third vertex lies on all their common active walls. An edge requires at least seven independent common normals in the original eight-space (also for a lower-dimensional polytope, counting its affine hull), so the preliminary cardinality test is safe. For each final vertex it discards artificial chamber vertices by requiring rank eight of the *unrestricted* active root normals, before computing the two separate nearest ranks and distances. The numbers of wedge vertices for the six vectors above are respectively \(1,0,92,74,14,92\); true vertex representatives inside those wedges number \(1,0,39,27,7,34\). A vertex of the full slice lies in some wedge. Since the first slot is already a vertex, the genuine slice vertices are exactly the common subdivision vertices on it: the first-slot active equations fix eight coordinates, and the other two must fix the remaining eight. R008 had settled the slice with a deep slot. These two cases still leave common vertices at which no individual slot is a Voronoi vertex.

The results above apply to both the very general and the explicit symmetric surface \(y^2=x^3+z^4x+1\). The only finite group used to classify configurations is a symmetry of the Euclidean calculation. Covering every global full-pseudo-group height minimum and the ordinary domain and unmarked finiteness implications remain open. In particular the examples failing \(K_0\) still do not assert global minimization. The ordinary conjectures in arbitrary dimension are unchanged.

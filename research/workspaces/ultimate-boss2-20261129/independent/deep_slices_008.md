# Surface intersections for mixed affine-level tests

Independent R008, candidate for exact-version nonauthor review. Work over a point on the smooth projective diagonal small resolution \(R\) of the self-product of a rational elliptic surface \(Y\) with section, nonconstant \(j\) and twelve irreducible nodal fibers. Use the integral \(E_8=\Lambda\), \(Q,\lambda,d,F,G_{v,t}\) of independent absolute_banana_cones_006.md §§1–2. In the triangular chamber write \(Q=\sum_{i=1}^3 a_i v_i^t v_i\), where \(v_1=(1,0),v_2=(0,1),v_3=(1,1)\) and \(a=(A-k,B-k,k)\ge0\). Put \(x_3=x_1+x_2\), \(\rho_i=\operatorname{dist}(x_i,\Lambda)\), \(U_i=1-\rho_i^2/2\), and
\[
 {\cal L}_x(D)=f_D(x_1,x_2)+\sum_i a_iU_i .
\]
By independent affine_residual_007.md §2, the inequalities \({\cal L}_x\ge0\) together characterize the finite-sum cone \(K_0\) of all genuine affine levels and \(F\) here (permuting the triangle puts its weights in Gauss order). We prove new inequalities on actual movable classes and settle every test with a deep slot subject to the indicated two-deep slabs in the frames actually used.

## 1. Intersection with the pullback of a surface nef class

Let \(\Delta_{ij}=U_i+U_j-U_l\) for \(\{i,j,l\}=\{1,2,3\}\). For \(D\in\overline{\operatorname{Mov}}(R)\) with \(Q>0\), put \(\theta=a_l/(a_j+a_l)\). At an arbitrary \(x\) a sufficient condition for \({\cal L}_x(D)\ge0\) is
\[
                 U_i\theta^2-\Delta_{ij}\theta+U_j-\tfrac12\ge0.          \tag{1}
\]
In particular it suffices, independently of \(D\), that for some \(i\)
\[
  T(U):=2(U_1U_2+U_2U_3+U_3U_1)-U_1^2-U_2^2-U_3^2\ \ge\ 2U_i.          \tag{2}
\]

Take \(i=1,j=2,l=3\), \(z=x_1\), \(B=a_2+a_3\), \(k=a_3\). On \(Y\) use
\[
 H_z=O+z+(1+q(z)-\rho(z)^2/2)F_Y,\qquad H_z S_t=q(t-z)-\rho(z)^2/2.
\]
It is nef by the complete surface curve test of contracted_schoen_005.md §2. For rational \(z\) and rational \(\epsilon>0\), \(H_{z,\epsilon}=H_z+\epsilon F_Y\) is ample by the surface Nakai criterion, integrality of the elliptic fibers and \(H_z^2=1-\rho(z)^2\ge0\). A general smooth member \(T\) of a sufficiently divisible multiple avoids the surface's twelve nodal points and meets the bad fibers transversely. Write \(n=TF_Y\). Then \(S=p_1^{-1}(T)\) is the smooth elliptic base change with all old fibers irreducible, old fiber \(f\), and old zero section \(O_S\) with \(O_S f=1,\ O_S^2=-n\). Its varying section \(\delta\) gives the point of \(T\) in the second copy of \(Y\). Put \(u=U_1+\epsilon\).

For any old section \(P\) on \(S\) set \(w(P)=[P]-[O_S]-(n+P O_S)f\). It is orthogonal to \(O_S,f\) and additive in \(P\). Indeed the difference for an addition restricts trivially on the generic old elliptic curve, hence is vertical, numerically a multiple of \(f\); orthogonality kills the difference. Use minus the surface pairing divided by \(n\) as the metric on this complement. Constant sections \(t,t'\in\Lambda\) have Gram form \(\langle t,t'\rangle\) there, by base change of the old \(Y\) sections. Every old section has square \(-n\) by its normal bundle, or translation. The actual intersections \(\delta S_t=T S_t=n[q(t-z)-\rho(z)^2/2+\epsilon]\) give \(\langle w(\delta),w(t)\rangle=\langle z,t\rangle\) and \(|w(\delta)|^2=|z|^2+2u\). Thus \(w(t+m\delta)\) has coordinates \((t+m z,m)\) of squared norm \(|t+m z|^2+2u m^2\). Extra sections on special surfaces have no effect on this subspace.

In \(D|_S=B O_S+w+n(B+d_0)f\) the coordinates of \(w\) in that metric and the value of \(d_0\) are
\[
            w=(\lambda_2-kz,-k),\qquad d_0=f_D(z,0)+Au.                 \tag{3}
\]
Indeed \(G_{e_1,t}\) restricts to \(nH_{z,\epsilon}S_t\,f\); second-factor and third-row levels restrict to the old sections \(t\) and \(t-\delta\). The varying first point stays in the smooth elliptic group even over bad fibers. Also \(F|_S=n f\). These types span the absolute space and verify (3) without an unknown perpendicular correction.

A movable integral system has base locus of codimension at least two. A sufficiently general \(S\) meets each of its finitely many base curves in a finite set or misses it, so its restriction is nef on the smooth surface. Finite positive sums of movable systems admit the same argument with a common \(S\). By continuity \(p_1^*H_{z,\epsilon}D^2\ge0\) on the whole closed movable cone. Computing this square by (3), taking \(\epsilon\downarrow0\), and approximating real \(z\) by rational vectors gives
\[
 0\le B^2+2B[f_D(z,0)+A U_1]-|\lambda_2-kz|^2-2U_1k^2.                \tag{4}
\]
Completing the square in \(x_2\) bounds \(f_D(x)+A U_1+B/2-U_1 k^2/B\) below by \((B/2)|x_2-(\lambda_2-kz)/B|^2\). Comparison with \({\cal L}_x\) gives (1). Condition (2) is the nonpositive-discriminant test since \(4U_iU_j-\Delta_{ij}^2=T(U)\). The three rows have the actual regular triangle symmetries of absolute_banana_cones_006.md §2. Choose their signs so the third is the sum of the other two up to sign. The \(U\)'s are unchanged, proving the permuted versions of (1).

## 2. Exact vertex types on a deep slice

Suppose \(x_1\) is any deep hole, i.e. \(\rho_1=1\). A lattice isometry and translation in the Euclidean calculation put \(x_1=e_1\). This does not posit a realization of \(W(E_8)\) on \(Y\). After subtracting a lattice point nearest to \(x_2=y\), and selecting a nearest lattice point to \(x_3\), the cell in \(y\) becomes
\[
             V\cap(d+V),\qquad d\in\Lambda-e_1,\quad |d|\le2,           \tag{5}
\]
where \(V\) is the Voronoi polytope at zero. The functional \({\cal L}\) is affine on (5), by cancellation of its quadratic terms. The root inequalities \(\langle r,y\rangle\le1\) cut out \(V\). In fact any nonzero \(t\in E_8\) has \(\langle t,r\rangle\ge2\) for some root: in integral coordinates either the two largest absolute entries have sum at least two, or parity forces \(t=0\). In half-integral coordinates the only remaining possibility is a half-root itself. Subtracting such an \(r\) strictly decreases the norm and \(q(t)-q(t-r)\ge1\). Induction gives every other Voronoi inequality.

The following table is exhaustive at vertices of (5). The last column is \(2U_2-1-\Delta_{12}^2/(2U_1)\), whose nonnegativity is (2) for \(i=1\). It is invariant under exchange of the listed distances.

| Unordered \(\{\rho_2^2,\rho_3^2\}\) | Certificate | Last column |
|---|---|---:|
| \(\{2/9,8/9\}\) | (4) | \(1/12\) |
| \(\{5/9,8/9\}\) | (4), including equality | \(0\) |
| \(\{0,1\}\) | (4), including equality | \(0\) |
| \(\{1/2,1\}\) | Pairing-three slab on the two deep rows | \(-1/16\) |
| \(\{1,1\}\) | Pairing-two slab on two independent deep rows | \(-1/4\) |

Indeed \(d\) is integral of odd coordinate sum or half-integral in the complementary parity coset. Its possible squares are \(1,2,3,4\). Even sign changes and permutations preserve \(E_8\) and this coset. At square three take \(d=(1,1,1,0^5)\). For each of its first three coordinate pairs, the root inequalities for \(y,d-y\) force the pair sum to be one, hence the entries are each \(1/2\). Their half-root inequalities give \(\sum_{j=4}^8|y_j|\le1/2\): all tail sign choices occur because changing all five tail signs reverses parity. Conversely these bounds imply all the root inequalities for both centers. The vertices have both squared distances one. At square four the closed unit balls meet only at their midpoint, which if present has both squared distances one.

For squares one and two the exact enumeration uses at most fourteen inequalities. At square one take \(d=e_1\), ordering the last seven coordinates in a signed \(D_7\) chamber. At square two make one fixed odd coordinate sign change to put \(d=(1/2)^8\), switch the parity of half-roots accordingly, and sort all eight coordinates. Within the wedge only the dominant normal in each orbit of the stabilizing permutations and even signs is needed: rearrangement puts the greatest scalar product there, with the required sign parity carried on the smallest entry in the signed chamber. The two inequalities for that normal combine to \(\langle r,y\rangle\le1+\min(0,\langle r,d\rangle)\). Including wedge walls gives respectively 12 and 14 rational inequalities. The script deep_slice_checks_008.py solves every eight-wall subsystem by exact fraction-free elimination, keeps all feasible points, and discards artificial wedge vertices where the actual, unwedge-restricted active normals have rank below eight. The wedge counts are 25 and 21. The genuine vertex representatives number 9 and 7; their full histograms are in the replay output. Every vertex of the full polytope lies in a translated wedge. Together with the elementary square-three and square-four cases this proves the table.

For either remaining negative entry take the two deep slots as coordinate rows. In that frame write \(m\) for the two-conic product degree and \(k'=a_l\ge0\) for the remaining coefficient. The exact functional is \(m/4-k'(1-U_l)\) by affine_residual_007.md §3. The residues of the deep points are polar-nonorthogonal if the third squared distance is \(1/2\), distinct polar-orthogonal if it is one. The respective sharp inequalities \(m\ge k'\) and \(m\ge2k'\) suffice. Affine interpolation proves the whole deep slice. Triangular symmetry permits any initial deep slot. If slabs are imposed only in the original ordered Gauss frame, we use a slab in a different triangular frame **only when it has actually been verified**. A trace minimum in one basis has not been shown to give all of those other inequalities. When \(j\) has trivial base stabilizer the required translations all exist by R007. On the explicit symmetric surface use a verified branch-distinct configuration or impose the numerical slab as a hypothesis. The geometric tests (1)–(4) apply to both surfaces unconditionally.

## 3. A uniform neighborhood of the zero-mixed face

On the normalized Gauss region of R007 there is a uniform rational \(\eta>0\) such that every actual \(D\in C_B\) satisfying the two original-frame slabs at their applicable deep pairs, with all distinct residue-pairs tested, and \(0\le k\le\eta\min(A,B)\), belongs to \(K_0\). Slabs in different triangular frames are unnecessary for this assertion. The same normalization and finite dual box as R007 suffice, also for irrational inputs.

Write \(V_*(y)=\nu(y)-q(y)\), using the attained lattice interpolation of contracted_schoen_005.md §2. Thus \(V_*\le1/2\) and \(U(y)\ge1/2\), with the latter strict outside the deep holes. On the actual level surface \(x_1=t\), the restriction of a movable system avoiding this surface is effective or zero. The effective cone of \(Y\) is closed. Intersect with \(H_{x_2}\) to get \(f_D(t,x_2)+B U_2\ge0\), also on the closed movable cone. Average over a finite minimizing lattice distribution of \(t\) of mean \(x_1\) to obtain \(f_D(x)+A V_*(x_1)+B U_2\ge0\). The difference to the desired functional is
\[
                   A[U_1-V_*(x_1)]-k\,\Delta_{12}.                     \tag{6}
\]
The other slot gives the same comparison with \(B,x_2\) in the first term. Always \(0\le\Delta_{12}\le3/2\). Take the common rational vertex subdivision in the R007 normalized dual box, for instance with each of the sixteen Euclidean coordinates in \([-4,4]\). Among its vertices take the minimum \(\gamma\) of the strictly positive numbers \(U_i-1/2\) for \(i=1,2\), or \(\gamma=1/2\) if this set is empty. This finite rational constant is strictly positive. Set \(\eta=\min(1/2,2\gamma/3)\). At each vertex with some nondeep \(i=1,2\), (6) or its exchange suffices. At vertices where both original slots are deep, use the original-frame slabs or the same-residue nef product of R007. This proves nonnegativity throughout the box, enough by R007's bound for a maximizing subgradient. Rank one and zero have the earlier actual finite-sum descriptions. Thus this result covers a positive-thickness portion of the mixed residual. For a trivial \(j\)-base stabilizer the R007 all-real descent supplies the applicable original-frame slabs. The result asserts membership in the explicitly covered inner effective cone and gives no separation statement for \(C_B\).

Outside this neighborhood there remain vertices with all three slots nondeep, \(T(U)<2\min_iU_i\), and no successful coefficient-dependent test (1) or surface-restriction certificate (6). The companion realizes one such vertex type geometrically. General membership of every actual residual point and the unrestricted A/B/C assertions are open.

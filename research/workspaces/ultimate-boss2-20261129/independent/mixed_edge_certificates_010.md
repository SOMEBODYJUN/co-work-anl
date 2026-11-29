# Two actual moving-curve certificates on a mixed Voronoi edge

Independent R010, author proof for exact-version review. On the absolute nodal banana threefold \(R\) of independent second_shallow_model_010.md consider the R007 affine-level functional \(\mathcal L_x\) for \(x_1,x_2\in\Lambda_{\mathbb R}\), \(x_3=x_1+x_2\), \(\Lambda=E_8\). This paper proves it is nonnegative on all of \(\overline{\operatorname{Mov}}(R)\) for an entire edge, including a genuine common vertex with no individual hole and one complete orbit of the eight negative-margin, single-shallow types of R009. Its earlier uniform surface Hodge margin is strictly negative at both endpoints. The curves are built on each actual rational elliptic surface. The result uses no very-general-parameter hypothesis or conjectural cone inclusion.

## The endpoints and the scope of the classification

Use R009's Euclidean sum-zero nine-coordinate model \(\Lambda=\{z\in(\tfrac13\mathbb Z)^9:\sum z=0,\ z_i-z_j\in\mathbb Z\}\). The following coordinates are in units of \(1/36\), and exponents denote repetitions. We always take \(x_3=x_1+x_2\).

| Endpoint | \(36x_1\) | \(36x_2\) | \((\rho_1^2,\rho_2^2,\rho_3^2)\) | Affine ranks of the nearest sets |
|---|---|---|---|---|
| \(x\) | \((-32,4^8)\) | \((-25,2^7,11)\) | \((8/9,43/72,7/8)\) | \((8,1,7)\) |
| \(x'\) | \((-31,-4,5^7)\) | \((-26,10,1^6,10)\) | \((8/9,49/72,7/8)\) | \((7,2,7)\) |

The joint rank is 16 at each endpoint. In the second row even the slot of squared radius \(8/9\) has nearest face of dimension only seven. To verify these assertions enumerate each of the three fractional residues of lattice points within coordinate distance one in each slot. Keep points of least squared distance; the lattice covering radius is one. Differences of nearest points give the active normals, embedded as \((r,0),(0,r),(r,r)\) in the three slots. Exact rational elimination gives the stated ranks. The common nearest-label sets along this segment have ranks \((7,1,7)\) and joint rank 15. Any such common label remains nearest on the entire segment by convexity of its Voronoi cell. Conversely a tie at an interior point must hold at both ends since differences of squared distances are affine and the common label is already nearest at both. Thus these two distinct vertices bound one entire edge. The values of \(T(U)-2\min U_i\) from R008 are \(-5/144\) and \(-41/576\), respectively.

For the first endpoint the certificate below settles each realization of its entire distance/rank type. Here is the extra orbit check beyond the distance histogram of R009. With \(x_1=p=(-8,1^8)/9\) fixed, two second centers \(y,y'\) are equivalent under lattice translations and coordinate permutations preserving \(p\bmod\Lambda\) if and only if their multisets of coordinate residues modulo one agree after a common shift by \(0,1/3\), or \(2/3\). Indeed after permuting the coordinates, all coordinates of the difference have the same one-third-integral fractional part and their sum is zero, precisely the definition of \(\Lambda\). Conversely all such shifts and permutations preserve this multiset comparison. The permutation's change in \(p\) is itself a lattice translation. Also the actual triangular change on centers \((p,y)\mapsto(p,-p-y)\) exchanges the last two slots up to sign. Taking the least sorted residue multiset over these six choices gives the canonical key used in geometric_slice_checks_010.py. The R009 wedge proof enumerates all true common vertices on that shallow slice. Applying the key to those with both other ranks below eight gives exactly eight keys, one for each of the eight R009 distance/rank rows in question. Thus the certificate at \(x\) applies to the full \((43/72,1),(7/8,7)\) row. Transport of labels through a Euclidean permutation produces new actual sections and new genuine surface nef classes, with the same intersection computations. It does not require the permutation to lift to a self-map. At \(x'\) we assert the explicit vertex and its legitimate transports; we do not assert a classification of every vertex without an individual hole.

## A test on an actual level

For a lattice label \(t\) in slot \(i\), fix the level \(S=G_{v_i,t}\simeq Y\). Choose a different free slot \(j\): use \(j=2\) when \(i=1\), and \(j=1\) when \(i=2\) or \(3\). In that identification of \(S\) with \(Y\), take the normalized nef class \(H_y\) of R008 at the displayed center \(y\). A shallow \(y\) gives a plane line divided by three, and a deep \(y\) gives a free conic fiber divided by two. They have old elliptic degree one. Write \(\mathcal R_{i,t,y}\) for intersection with this moving curve on \(S\). A movable divisor has a member avoiding \(S\). Its restriction is effective or zero, so this functional is nonnegative on closed movability.

Set \(z_i=t,\ z_j=y,\ z_3=z_1+z_2\), determining the remaining slot. On \(F\) the test is one. For every \(s\in\Lambda\) it has values
\[
 \mathcal R_{i,t,y}(G_{v_m,s})=
  \tfrac12\bigl(|z_m-s|^2-b_m\bigr),\qquad
  b_i=2,\qquad b_m=\rho(y)^2\quad(m\ne i).
\]
The fixed slot uses \(S_tS_s=q(t-s)-1\), also at self-intersection. In the two varying slots one has \(H_yS_s=q(y-s)-\rho(y)^2/2\) and its section translate or inverse. All three are regular triangular projections. The value sought at endpoint \(u\) is \((|u_m-s|^2-\rho_m^2)/2\). At either endpoint average a chosen test over coordinate permutations preserving the ordered pair of fractional coordinates \((u_{1,k}\bmod1,u_{2,k}\bmod1)\) in each position. In slot \(m\) such a permutation acts affinely as \(z\mapsto u_m+\sigma(z-u_m)\); the translation part lies in \(\Lambda\), and the three shifts are compatible with addition. Every averaged term is consequently a finite positive sum of actual curve tests, independently of surface automorphisms.

Writing \(e_m=z_m-u_m\), the exact constant errors of an unaveraged test are \((|e_m|^2+\rho_m^2-b_m)/2\). The linear errors vanish for a mixture precisely when its first two mean error vectors vanish. After averaging, it suffices to test their coordinate sums over all but one permutation block; each error has full coordinate sum zero. The third error vector is then zero by addition.

## The two finite positive mixtures

The next table gives all labels and free centers in units of \(1/18\). Use the following vectors in the order displayed.

| Symbol | Nine integers |
|---|---|
| \(A\) | \((-18,0,0,0,0,0,0,18,0)\) |
| \(B\) | \((-18,0,0,0,0,0,0,0,18)\) |
| \(C\) | \((-30,-12,6,6,6,6,6,6,6)\) |
| \(D\) | \((-30,6,-12,6,6,6,6,6,6)\) |
| \(E\) | \((-18,18,0,0,0,0,0,0,0)\) |
| \(U\) | \((-12,-3,-3,-3,6,6,6,-3,6)\) |
| \(V\) | \((-10,2,2,2,2,2,2,-10,8)\) |
| \(W\) | \((-15,-6,3,3,3,3,3,3,3)\) |
| \(Z\) | \((-14,4,-2,-2,4,4,4,-2,4)\) |
| \(T\) | \((-15,3,-6,3,3,3,3,3,3)\) |

| Endpoint | Fixed \(i\) | \(18t\) | \(18y\) | Exact weight |
|---|---:|---|---|---:|
| \(x\) | 1 | \(A\) | \(U\) | \(5/24\) |
| \(x\) | 1 | \(A\) | \(V\) | \(1/8\) |
| \(x\) | 3 | \(C\) | \(W\) | \(9/16\) |
| \(x\) | 3 | \(B\) | \(W\) | \(5/48\) |
| \(x'\) | 1 | \(A\) | \(Z\) | \(1/6\) |
| \(x'\) | 2 | \(E\) | \(W\) | \(1/6\) |
| \(x'\) | 3 | \(C\) | \(W\) | \(5/36\) |
| \(x'\) | 3 | \(D\) | \(T\) | \(1/3\) |
| \(x'\) | 3 | \(B\) | \(W\) | \(7/36\) |

The squared free radius is \(8/9\) for \(V,Z\) and one for \(U,W,T\). For \(V,Z\) the replay also checks the full rank-eight nearest simplex, which distinguishes these two plane systems from the rank-seven position in the endpoint table. The exact program tests the three constant errors and two independent first block sums at \(x\), then the three constant errors and four independent first block sums at \(x'\). All the weighted sums are zero and both weight sums are one. Expanding the square proves equality of the mixture with the stated functional on every one of the three infinite level families and on \(F\). Those classes span the full twenty-dimensional space. Thus \(\mathcal L_x,\mathcal L_{x'}\) are nonnegative on the entire closed movable cone. No rational approximation of the input divisor is needed beyond the definition of closed movability.

On the shared edge, for each slot fix a common nearest label. The expression \((|u_m-s|^2-\rho(u_m)^2)/2\) is affine in \(u_m\) there, by subtracting its squared distance to that fixed label. Since the levels and \(F\) span, for every point \(u=(1-\lambda)x+\lambda x'\), \(0\le\lambda\le1\), its test is \((1-\lambda)\mathcal L_x+\lambda\mathcal L_{x'}\). This supplies actual geometric inequalities along the full edge, including irrational parameter values, on both the very general and explicit symmetric threefolds. Seven negative-margin single-shallow rows, other no-hole vertices, and full-orbit coverage remain open.

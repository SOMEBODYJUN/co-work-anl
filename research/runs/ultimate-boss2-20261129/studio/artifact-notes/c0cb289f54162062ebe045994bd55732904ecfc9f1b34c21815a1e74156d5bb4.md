# Four one-shallow facets with a genuine trace descent

Let \(R\) be the absolute smooth banana threefold with the boundary zero as in central_fiber_jets_011.md. In the regular triangular frame write \(x_3=x_1+x_2\), \(T_Q=A+B\) for the trace of the old generic divisor matrix \(Q=\left(\begin{smallmatrix}A&k\\k&B\end{smallmatrix}\right)\), and let \(\mathcal L_x\) be the R007 affine-level functional. We exhibit a one-step *actual* group reduction at four of the seven one-genuine-shallow rows left over by R010. The theorem concerns oriented frames and does not rely on the numerical permutation group acting on \(R\).

Suppose first that the \(j\)-map of \(Y\) has trivial base stabilizer, as for very general \(Y\). For every real \(D\in C_B\), in the four ordered configurations below, \(\mathcal L_x(D)<0\) implies that one explicitly prescribed conic translation from a finite list strictly reduces \(T_Q\). In particular these four oriented tests hold at every \(T_Q\)-minimum under the full, actual coefficient-preserving pseudo-automorphism group. More generally the tests hold for every closed movable \(D\) satisfying the indicated two-deep inequalities. For the explicit symmetric \(Y\), the same descending implication holds whenever the geometrically required conic pairs in the certificate have distinct branch-pair image curves; the numerical decomposition and the statement for classes satisfying its inequalities hold on every member. No blanket assertion about branch images on the symmetric surface is used.

## The two kinds of tests

Use the sum-zero nine-coordinate \(E_8\) of R009. For a fixed first-slot level \(S_t\simeq Y\) and free normalized nef plane or conic class \(H_y\) on it, let \(\mathcal R_{t,y}\) denote intersection with that moving-on-surface curve. This is nonnegative on all closed movable divisors: a movable system has a member avoiding \(S_t\), whose restriction is effective, and sums and limits give the assertion. Its value on \(F\) is one. On any level \(G_{v_m,a}\) the value is \((|w_m-a|^2-b_m)/2\) where \(w=(t,y,t+y)\), \(b=(2,\rho(y)^2,\rho(y)^2)\). The fixed-slot formula is the old section intersection on \(Y\). The two other slots use its section translate or inverse, as in mixed_edge_certificates_010.md.

For two deep centers \(u,v\) whose sum is deep, the three centers \(z=(u,v,u+v)\) satisfy
\[
 \mathcal L_z(G_{v_m,a})=(|z_m-a|^2-1)/2,\quad
 \mathcal L_z(F)=1,\quad \mathcal L_z(D)=m_z(D)/4-k(D)/2 .        \tag{1}
\]
Here \(m_z\) is the degree functional of the two conic pencils. The two half-lattice residues are distinct and polar-orthogonal since their sum is deep. The R007 primitive_components_007.md and affine_residual_007.md show how to realize the parameter \(b=1\) translation at each such pair whenever its branch images are distinct: choose norm-four representatives with inner product two and conjugate by actual section translations to obtain the specified centers. In particular every pair used below is available for trivial \(j\)-base stabilizer. If \(g_z\) is the primitive translation in the convention of R007 (2), its inverse changes trace by
\[
          T_Q((g_z^{-1})^*D)-T_Q(D)=4(m_z(D)-2k(D))
                                        =16\mathcal L_z(D).      \tag{2}
\]
This is an identity on the whole real divisor space. Its decreasing consequence uses no integrality of \(D\) or rational approximation to an orbit. The full group contains every such map, and the boundary zero is preserved. For actual finite-sum effective classes the minimum exists by R007's finiteness of bounded sums of the finitely many positive real coefficients times nonnegative integers.

## Coordinates and the two-term certificates

In all cases \(x_1=(-8,1^8)/9\). Exponents indicate a repeated coordinate. The second center and the exact squared distances/ranks in the last two slots are as follows.

| Row | \(x_2\) | \((\rho_2^2,r_2),(\rho_3^2,r_3)\) |
|---|---|---|
| A | \((-2,-2,-2,-1,1,1,1,2,2)/6\) | \((2/3,1),(8/9,7)\) |
| B | \((-3,-3,-3,-2,2,2,2,2,3)/9\) | \((56/81,1),(74/81,7)\) |
| C | \((-8,-5,-5,-5,4,4,4,4,7)/18\) | \((7/9,3),(8/9,7)\) |
| D | \((-6,-1,-1,-1,-1,1,3,3,3)/9\) | \((68/81,4),(68/81,4)\) |

Let \(G_x\) permute positions with identical pairs of residues \((x_{1h},x_{2h})\pmod1\). Its affine action on a vector in slot \(m\) is \(w\mapsto x_m+\sigma(w-x_m)\). The translation is a lattice vector and the three translations add compatibly. Bars below mean a uniform finite average after applying these label operations to both centers in a test. Each transformed label again supplies a genuine section, nef surface class or conic pair under the above hypothesis.

The following integer table uses units of \(1/18\) throughout. Write \(t_0=(-18,0^7,18)\), \(t_1=(-18,0^4,18,0^3)\), \(u_0=(-15,3^7,-6)\), \(v_0=(-6,-6,-6,-6,3,3,3,3,12)\).

| Row | \(18t\) | \(18y\) | \(18u\) | \(18v\) |
|---|---|---|---|---|
| A | \(t_0\) | \((-6,-6,-6,3,3,3,3,12,-6)\) | \((-15,3,3,3,3,3,3,-6,3)\) | \((-6,-6,-6,-6,3,3,3,12,3)\) |
| B | \(t_0\) | \((-6,-6,-6,0,6,6,6,6,-6)\) | \(u_0\) | \(v_0\) |
| C | \(t_0\) | \((-12,-3,-3,-3,6,6,6,6,-3)\) | \(u_0\) | \(v_0\) |
| D | \(t_1\) | \((-12,0,0,0,0,-6,6,6,6)\) | \((-15,3,3,3,3,-6,3,3,3)\) | \((-12,-3,-3,-3,-3,6,6,6,6)\) |

For each row the linear-functional identity is
\[
         \boxed{\displaystyle
         \mathcal L_x=\frac13\overline{\mathcal R}_{t,y}
                         +\frac23\overline{\mathcal L}_{u,v}.}     \tag{3}
\]
Here the second notation means the triple \(u,v,u+v\). The free class is a conic in rows A,C and a plane line in B,D, normalized to old fiber degree one. For an exact check, enumerate nearest lattice labels by the three common coordinate residues modulo one and squared distance at most one, using the proven covering radius. The four target joint ranks are 16, with just the first slot individually rank eight. All \(u,v,u+v\) have radius one and full rank, and each \(y\) has its claimed full rank and radius.

For each of the two terms in (3), let \(e_m\) be its evaluated center minus \(x_m\) and \(b_m\) its offset. Its three constant errors are \((|e_m|^2+\rho_m^2-b_m)/2\). The first row of numbers below for each location is for the surface term, the second for the two-deep term.

| Row | Surface errors | Two-deep errors |
|---|---|---|
| A | \((-1/9,1/6,1/18)\) | \((1/18,-1/12,-1/36)\) |
| B | \((-1/9,14/81,5/81)\) | \((1/18,-7/81,-5/162)\) |
| C | \((-1/9,1/9,1/18)\) | \((1/18,-1/18,-1/36)\) |
| D | \((-1/9,8/81,8/81)\) | \((1/18,-4/81,-4/81)\) |

Within each residue block the averaged first moments are constant. The exact replay verifies that the block sums of \(e_1,e_2\) from the surface term equal minus twice those from the two-deep term. The omitted last block in each slot follows from total coordinate sum zero; the third moment follows from addition. Expanding squares shows (3) on every level in each of the three infinite families and on \(F\), which together span all twenty dimensions. This proves the identity at the advertised centers. Transporting by other coordinate permutations and lattice translations gives the complete ordered type for A–C by the unique R010 canonical key and the unequal last two radii. In row D the swap gives the same pure residue key: the residues of \(-x_1-x_2\) shifted by \(1/3\) have exactly the multiset of \(x_2\). The R009 simplex marking argument allows any shallow first slot by using the new actual sections in that marking. No global Weyl action is assumed.

If the left side of (3) is negative on a closed movable divisor, the first term is nonnegative and consequently one of the finite two-deep terms is strictly negative. Its actual inverse translation strictly decreases trace by (2) whenever that pair is realized. This proves the asserted geometric reduction; in fact only some pair with a negative test needs to have distinct branch images. At a full-group minimum of this trace all realized pairs satisfy (1) nonnegatively.

At these vertices, an average using only functionals nonnegative on every affine level meets an exact obstruction. The nearest-level vectors span the nineteen-dimensional kernel of \(\mathcal L_x\): their differences have the sixteen-dimensional joint active rank, and the three independent row matrices supply three further directions. If a positive finite average vanished on those levels, every term would vanish there separately. After normalization on \(F\) every term would already have to equal \(\mathcal L_x\). The level-surface term of (3) escapes this obstruction because it takes value \(-1\) on its own nearest level. This explains why ordinary convex interpolation between other already known vertex functionals alone cannot give (3).

## An entire two-dimensional face adjacent to the central obstruction

Keep the first center fixed at \(p=(-8,1^8)/9\). Parametrize the second center by \(y=A+r(B-A)+s(C-A)\), using the second centers in the table. The common nearest sets of A,B,C have sizes \((9,2,6)\), affine ranks \((8,1,5)\), and joint rank 14. Thus they specify a two-dimensional affine flat in the sixteen-dimensional joint space, namely this plane. Their common face is **exactly** the quadrilateral with \((r,s)\) vertices
\[
       A=(0,0),\qquad B=(1,0),\qquad C=(0,1),\qquad X=(-3,2).
\]
For an exact check select one shared nearest label in each of slots two and three. On the indicated plane, impose all 240 root inequalities for each choice, using the R008 proof that these are the full Voronoi inequalities. The differences of squares are affine, and the other shared labels stay tied everywhere on the plane. Constant inequalities are satisfied at A. The two varying groups give a bounded polygon since slot two is constrained to a bounded lattice Voronoi cell and the two plane directions are independent. Enumerating the feasible intersections of all pairs of nonparallel supporting lines gives precisely these four points in geometric_checks_011.py. The edges AB and BC have joint common rank 15. In particular the face has not been inferred from selected pairwise adjacencies.

At \(X\) the second center is \((-5,-2,-2,-2,1,1,1,4,4)/9\). All three slots are shallow, and its class modulo the lattice differs from \(p\): their componentwise difference has different residues modulo one. It also differs from \(-p\), since the third center is shallow. Hence its two order-three classes are independent. R010's known global outer inequality there is \(\mathcal L_X(D)+c(a_1+a_2+a_3)\ge0\) on the full pseudoeffective cone, with \(c=2/63\) for every nodal \(Y\) and \(c=7/234\) for very general \(Y\). Here the \(a_i\) are the three linear row coefficients of \(Q\).

The tests of a class are affine along this entire face, by subtracting squared distance to a common nearest label in each slot. In the triangle ABC the three certified tests imply \(\mathcal L_{p,y}(D)\ge0\). In the other triangle \(ACX\) the barycentric weight of \(X\) is \(-r/3\). Thus for any actual effective movable class satisfying the three finite lists of two-deep inequalities, including every actual full-group minimum in the displayed frame when the \(j\)-base stabilizer is trivial,
\[
       \mathcal L_{p,y}(D)
            +\frac{\max(0,-r)}3\,c(a_1+a_2+a_3)\ \ge0           \tag{4}
\]
throughout this quadrilateral. This includes irrational parameters and irrational finite-sum classes. Any negative minimum of the test on this *face* occurs at \(X\) (uniquely if negative), with the three other vertex values nonnegative. This localizes the unpaid correction to an identified three-shallow corner and does not assert that a full-group minimum can reach a particular negative value there.

Changing triangular slots changes the coordinate trace in (2). A transported certificate therefore gives descent in its stated transported trace, or a test for a divisor already satisfying its transported two-deep inequalities. One fixed-frame full-group minimum has not been shown to minimize those other traces. Three of the seven R010 mixed rows still lack even the displayed two-term reduction. In addition this argument gives no universal nonnegativity on arbitrary closed movable classes for the four rows without the slab hypotheses, and it does not cover every no-hole vertex or exhibit a finite cone of all full-group minima.

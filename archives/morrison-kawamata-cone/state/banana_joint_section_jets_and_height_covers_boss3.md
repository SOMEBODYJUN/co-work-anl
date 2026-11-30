# Joint section jets and explicit height covers — reviewed Boss3 publication

This is a complete source-preserving publication of B22, independently reconstructed in B23. The historical author-candidate label inside the reproduced manuscript is retained. Only the exact stated special-family theorems and the explicitly hypothesized general section-jet inequality are approved. B21's separate small-degree floor and the remaining lower-height classification are not promoted. The arbitrary-dimensional absolute and relative full Morrison–Kawamata target remains OPEN. Root adds only the explicit finite negative-pair cutoff proved in the appendix below; that appendix requires this publication review.

## Reproduced exact mathematical manuscript

# Simultaneous sections on the old abelian surface and a height bound on the positive-degree remainder

**Boss3 informed-b, actual round 022. Author candidate for independent review.** On the very general complex diagonal banana threefold we give a finite rational polyhedral cone of actual effective Cartier classes which covers, after actual old translations, an ambient neighbourhood of the entire upper-height region in the B21 matrix box. The region has arbitrary real first and second Mordell–Weil vectors. Its lower endpoint is strictly below the zero of the actual cubic on the original small resolution, uniformly over the box. At the central matrix we also construct a separate ambient finite effective cone around an interval below this region. The interval consists of original full-group trace minima. Its least B21 fibre degrees run from \(3/25\) to \(12/25\). At its first endpoint six specified section pairs together give positive volume even though the original cube plus any five individual section contributions is negative. These results constrain the remaining nonbig points. Their existence or exhaustion is open, as is the full arbitrary-dimensional absolute and relative A+B+C mission. [Mission](mission_original.md) · [Definitions](definitions.md) · [Domain and representation conventions](formulation_precision.md)

## 1. The old small resolution and a cubic in all twenty coordinates

Let \(R\) be the blowup of the nine simple base points of a very general plane cubic pencil with twelve integral nodal singular fibres. Write \(H,E_1,\ldots,E_9\) for the marked surface classes, \(O=E_9,\ F=3H-\sum E_i\), and \(\Lambda=(F,O)^\perp\), with pairing \(\langle s,t\rangle=-s\cdot t\). Thus \(\Lambda=E_8\) with root norm squared two. Let \(\mu(L)=L-(FL)O-(FL+LO)F\). Put \(X=\mathrm{Bl}_{\Delta}(R\times_{\mathbf P^1}R)\), with projections \(p_i\), strict diagonal \(\delta\), old morphism \(g:X\to\mathbf P^1\) and fibre class \(z\). All absolute numerical classes below are real Cartier classes. On this smooth threefold the lattice is \((\operatorname{Pic}(R)^2\oplus\mathbf Z\delta)/\langle F_1-F_2\rangle\), of rank twenty. Let \(E\) be the cone of finite nonnegative real sums of actual effective Cartier divisor classes, \(\mathcal M=\overline{\operatorname{Mov}}(X)\), and \(\Psi\) the faithful numerical image of actual absolute pseudo-automorphisms. An original full minimum is a point of \(\mathcal M\) whose height \(a(x)=\operatorname{tr}P(x)\) does not decrease under any \(\Psi\)-element. [Geometry and lattice, B9 §1](../../../research/workspaces/ultimate-boss3-20261129-independent/informed-b/round009.md) · [Reviewed banana geometry](banana_triple_k3_and_elliptic_base_faces_boss3.md)

For \(P=(\begin{smallmatrix}p&b\\b&q\end{smallmatrix})\), \(m=(m_1,m_2)\in\Lambda_{\mathbb R}^2,\ k\in\mathbb R\), write the unique class as
\[
 x=p_1^*((p+b)O+m_1)+p_2^*((q+b)O+m_2)-b\delta+(k+p+q+b)z .
\]
We work in the chamber \(a_1=p-b>0,\ a_2=q-b>0,\ a_3=b>0\). Write \(D=\det P=a_1a_2+a_1a_3+a_2a_3,\ \theta=P^{-1}m\), and
\[
 I=k-\tfrac12\langle m,P^{-1}m\rangle,\qquad
 K(P)=\tfrac12(a_1+a_2+a_3)+\frac{a_1a_2a_3}{2D}.
\]
Our claim on the **original** smooth model is
\[
                       x^3=6D\big(I+K(P)\big),\qquad \operatorname{vol}_X(x)\ge x^3 . \tag{1}
\]
Other small markings may have different classical cubes.

Here relative ampleness is a geometric assertion at every fibre of the old morphism. The degree-three plane presentation gives a finite map to the relative dual plane, using the ordered secant and tangent, with \(T_H=p_1^*H+p_2^*H-\delta\) the pullback of the relatively ample line. For fixed parameter and line the integral cubic has finitely many root pairs. Over a nodal pair the only newly possible contracted curve is the exceptional line, on which the tautological \(-\delta\) has degree one from the blowup of the two-generator diagonal ideal. Thus the map is proper and quasi-finite, hence finite. The six permutations of the three roots act on the normalization of the relative line space in the ordered-root field and therefore regularly on \(X\). There are three actual maps to \(R\), the two projections and the third-root projection, with smooth-fibre coordinates \(s,t,h-s-t\) for the point \(h\) specified by \(H\). Pull back \(O+2F\) along each to obtain \(L_j\). This surface line is ample by the surface index and curve tests, or directly by its square three and its positive degrees on \(O\), the integral fibres and all other horizontal curves. Each \(L_j\) is nef. The corresponding matrices are \(e_1e_1^t,e_2e_2^t,(e_1+e_2)(e_1+e_2)^t\). A difference with \(P=0\) has zero degree on **every** old fibre curve. It is a sum of \(z\) and pullbacks of surface classes orthogonal to \(F\), whose intersections vanish by projection to a point or a multiple of the integral old cubic. In particular \(T_H\equiv_g\sum_jL_j\), by their common matrix. [B14 §1, finite secant, deck maps and exceptional line](../../../research/workspaces/ultimate-boss3-20261129-independent/informed-b/round014.md) · [B16 review §2](../../../research/workspaces/ultimate-boss3-20261129-independent/informed-b/round016-review-k3-and-elliptic-base-covers.md)

Consequently \(x\equiv_g e T_H+\sum_j(a_j-e)L_j\), with \(0<e<\min a_j\). On a smooth old fibre the first summand is ample and the others nef. On an integral nodal fibre every curve off the exceptional line has positive \(T_H\)-degree by finiteness, and each \(L_j\)-degree is nonnegative. On the exceptional line \(T_H\) has degree one, \(L_1,L_2\) have degree zero, and \(L_3\) has degree one by the relative numerical identity. In particular the degree of \(x\) there is exactly \(b>0\). For the strict transforms of the two coordinate curves through the node pair, one old point varies along the nodal cubic and the other is its node. The line through that node and a general varying point has its third root again at the node. The three projection degrees on these two curves are therefore respectively \( (1,0,0) \) and \( (0,1,0) \), so their degrees on \(x\) are \(p-b\) and \(q-b\). The sole curve exceptional for the resolution over each singular point is the previously described line of degree \(b\). The old singular surface fibre itself remains irreducible since the resolution is small; every other curve on that surface is already covered by the finite-map and nef argument above. The sum of a relatively ample real class and relatively nef classes is relatively ample, by the relative ample cone criterion, or by applying ample-plus-nef on each projective fibre and the fibrewise ampleness criterion for a proper morphism. This proves relative ampleness even at the two sides of \(p=2b\) in the box below. For rational \(x\), clear denominators. Relative Serre vanishing gives \(R^ig_*\mathcal O_X(nx)=0\) for \(i>0\) and all sufficiently large divisible \(n\), so \(H^i(X,nx)=0\) for \(i\ge2\). Threefold Riemann–Roch gives \(\chi(X,nx)=n^3x^3/6+O(n^2)\), and \(h^0=\chi+h^1\) proves the inequality. Numerical continuity of volume extends it to all real data. [Stacks, relative ampleness](https://stacks.math.columbia.edu/tag/01VG) · [Serre vanishing](https://stacks.math.columbia.edu/tag/01XO) · [Lazarsfeld–Mustaţă, numerical volume and continuity](https://www.numdam.org/articles/10.24033/asens.2109/)

To obtain the equality in (1), absorb the last \(F\)-twist in the first surface factor and denote the two resulting lines \(A,B\). Three factor pullbacks intersect by the surface projection formula. On the diagonal \((p_1^*A+p_2^*B)^2\delta=(A+B)^2\), since its map to \(R\) is the blowup at the twelve nodes. In the conifold chart the diagonal surface records the tangent-direction ratio at the old node. Adjunction gives \(\delta^2p_i^*A=K_R A=-FA\) and \(\delta^3=K_\delta^2=-12\). Equivalently the last number follows by expanding \(T_H^3=0\). Thus
\[
 x^3=3(qA^2+pB^2-2bAB)-3b^2(p+q)+6b^3.
\]
After substitution, the \(k,m\) terms are \(6Dk-3(q\|m_1\|^2-2b\langle m_1,m_2\rangle+p\|m_2\|^2)\). The remaining term is \(3[D(a_1+a_2+a_3)+a_1a_2a_3]\), proving (1). In particular at \(P_5=(\begin{smallmatrix}2&1\\1&3\end{smallmatrix})\), \(x^3=6(5I+11)\) for **all** real old pairs and heights. The B18 pointed flag bound used a marked slice. No pointed presentation of \(x\) is needed here.

## 2. An exact multipoint lower bound from jets on the actual section pairs

For \(w=(u,v)\in\Lambda^2\), denote by \(C_w\) the old section pair, with each section \(S_u=O+u+\|u\|^2F/2\). Sections lie in the smooth relative group locus, also above a nodal fibre. At a node the differential of the surface morphism vanishes and it cannot have a section through that point. In the smooth product the relative tangent bundle along the section pair is the sum of the two \(\mathcal O_{\mathbf P^1}(-1)\) normal lines of the surface sections. It is the normal bundle \(N_{C_w/X}\) since the section splits the tangent of the base. Its degree on \(x\), including the original height, is
\[
 \ell_w=k-\langle m,w\rangle+\tfrac12\|w\|_P^2
        =I+\tfrac12\|\theta-w\|_P^2 .                                  \tag{2}
\]
Indeed \(\ell_w\) is the zero-pair degree after translation by the actual old sections. This translation sends \(m\) to \(m-Pw\) and \(k\) to the right side of (2). It preserves \(I\) and permutes all these curve covectors. [B9 §6, old action](../../../research/workspaces/ultimate-boss3-20261129-independent/informed-b/round009.md) · [B21 §1, coordinate convention](../../../research/workspaces/ultimate-boss3-20261129-independent/informed-b/round021.md)

Choose finitely many distinct \(w_i\) with \(d_i=-\ell_{w_i}>0\). On the old generic abelian surface \(A_\eta=E_\eta^2/\mathbb C(t)\), blow up the corresponding distinct actual rational points with exceptional divisors \(J_i\), by \(\pi\). Suppose \(0\le s_i\le d_i\) and
\[
                    \pi^*(x|_{A_\eta})-\sum_i s_iJ_i
               \quad\hbox{is geometrically nef}.                        \tag{3}
\]
Then
\[
             \operatorname{vol}_X(x)\ \ge\
               x^3+\sum_i(3d_i s_i^2-2s_i^3).                           \tag{4}
\]
Zero orders may simply be omitted. In particular a full order \(s_i=d_i\) contributes \(d_i^3\). A family of single-point estimates cannot on its own justify simultaneous use of the sum.

Suppose first the data are rational. Shrink all positive orders by \(1-\epsilon\), with \(0<\epsilon<1\) rational. The resulting class in (3) is ample by the surface criterion. Indeed it is a convex combination of the nef class and the big nef pullback of the original generic ample class. Its square is positive. Every strict-transform curve has positive intersection from that ample class, and each exceptional curve has its positive shrunk order. Serre vanishing on the actual blowup gives surjectivity of the **joint** evaluation of \(H^0(A_\eta,nx)\) to the sum of its fat-point restrictions of orders \(r_i=n(1-\epsilon)s_i\), for all sufficiently large divisible \(n\). For example the blowup exact sequence uses \(H^1(\pi^*nx-\sum r_iJ_i)=0\); sections of \(\pi^*nx\) are the original sections and the restrictions to \(r_iJ_i\) are the order-\(r_i\) jets. The last identification follows from the ideal filtration on a blowup of a smooth point, whose successive terms on \(J_i\simeq\mathbf P^1\) are \(\mathcal O_{J_i}(j),\ 0\le j<r_i\), with vanishing \(H^1\) and the same homogeneous jets as in the original regular local ring. Geometric surjectivity descends by field base change.

On the whole base the restriction induces a sheaf map
\[
     g_*\mathcal O_X(nx)\longrightarrow
     \bigoplus_i g_*(\mathcal O_X(nx)\otimes\mathcal O_X/\mathscr I_{C_i}^{r_i})
                   =:\mathcal J_n .
\]
Its cokernel is torsion on \(\mathbf P^1\) by the joint generic surjectivity. The maps on \(H^1\) from the source to its image, and from the image to \(\mathcal J_n\), are both surjective. The first uses \(H^2\) of a sheaf on a curve equal to zero and the second uses \(H^1\) of torsion equal to zero. This is an exact one-sided inequality in each divisible degree. **No estimate of the length of the torsion cokernel or asymptotic subtraction of that length is used.** Distinct section pairs may meet at some special parameters. The target is the direct sum of their separate neighbourhoods, the generic points are distinct, and such coincidences can affect only the torsion cokernel. Repetition of the same generic point is excluded.

Each individual thickened section maps finitely to the base (proper with finite fibres), so pushforward is exact there. Regular embedding gives the filtration in order \(j\) by \((j+1)\) copies of \(\mathcal O_{\mathbf P^1}(-nd_i+j)\), because the conormal is \(\mathcal O(1)^2\). For \(j<r_i\le nd_i\) all these lines have zero \(H^0\), so the entire \(H^1\) dimension is the sum of the negatives of their Euler characteristics. At \(r_i=n t_i\) its contribution is
\[
 \sum_{l=1}^{r_i}l(nd_i-l)=n^3(3d_it_i^2-2t_i^3)/6+O(n^2).
\]
Apply §1 to recover \(H^1(X,nx)=H^1(\mathbf P^1,g_*nx)\) and \(h^0=\chi+h^1\). First take \(n\) along the divisible sequence, then \(\epsilon\downarrow0\). For real data fix a strict shrink and approximate \(x\) and its reduced orders jointly by rational data in the ample blowup cone with positive orders strictly below their \(d_i\), using openness and continuity. Passing to the limit proves (4), including equality in (3). [Stacks, normal cone and conormal algebra](https://stacks.math.columbia.edu/tag/062Z) · [Serre vanishing](https://stacks.math.columbia.edu/tag/01XO)

Here is a finite way to verify (3) on this abelian surface. Use its three maps \(\alpha_j(s,t)=s,t,s+t\); translation and sign in the actual third-root map only rename values. Call \(B_{j,v}\) the elliptic fibre over \(v\). The numerical class of \(x|_{A_\eta}\) is the sum of the three fibre classes with weights \(a_j\). Different directions intersect once. For each occurring value choose \(\lambda_{j,v}\ge0\) satisfying
\[
 \sum_v\lambda_{j,v}\le a_j,\qquad
 \sum_{j}\lambda_{j,\alpha_j(w_i)}\ge s_i,\qquad
 \sum_{i:\,\alpha_j(w_i)=v}s_i\le\sum_{l\ne j}a_l.                     \tag{5}
\]
Every irreducible geometric curve other than an axis fibre intersects each of the chosen fibres at its points with local multiplicity at least its own point multiplicity. Sum using the first two inequalities. For a curve which equals an axis fibre, its numerical degree is \(\sum_{l\ne j}a_l\) and the third set of inequalities applies. Exceptional curves of the blowup have nonnegative order. These are all irreducible curves, proving (3) without assumptions on unlisted elliptic slopes or curves of higher genus. In particular at a **single** point every order \(s\le\min_j\sum_{l\ne j}a_l\) satisfies (5), by distributing \(s\) among the three available weights. The minimum is the actual one-point Seshadri constant there since one of those elliptic fibres realizes it.

On a bounded old marking of a compact range of positive \(P\) and bounded-below \(I\), every negative curve in (2) is drawn from one finite list: \(\|\theta-w\|_P^2<-2I\) and the least eigenvalue is uniformly positive. Equalities among the three coordinates of the generic points in (5) are ordinary equalities in the free lattice \(E_\eta(\mathbb C(t))=\Lambda\). Thus (1)–(5) give finite, exact inequalities using actual geometric evaluations. Positivity in (4) proves bigness. The opposite implication has not been shown.

## 3. The nearest-pair bound needed across the matrix box

Let
\[
 \mathcal P=\{|p-2|,\,|b-1|,\,|q-3|\le1/16\},\qquad
 t=q-b^2/p,\quad \alpha=b/p,\quad L=b(1-b/p).
\]
Here and below the notation for the box means that all three inequalities hold. Define \(R(P)^2=\max_\theta\min_{w\in\Lambda^2}\|\theta-w\|_P^2\). This is the ordinary lattice covering radius squared, with no assumption that any Weyl element is an automorphism of \(X\). We prove
\[
 R(P)^2\le p+t-L/4+9L^2/(64t),\qquad
 K(P)-R(P)^2/2\ge\frac{L}{8}\Big(1-\frac{73L}{16t}\Big)>\frac1{1200}. \tag{6}
\]
At \(P_5\) the first upper bound is \(2809/640\) and the half-gap is at least \(7/1280\).

We supply the detailed geometry of the lattice bound because independent coordinate rounding only gives \(9/2>22/5\) at \(P_5\), insufficient even for strict positivity at the zero cubic. The covering radius of \(\Lambda=E_8\) is one. After a nearest lattice translation and a finite Weyl reflection, the nearest representative belongs to the dominant simplex cut out by the highest-root pairing \(\le1\). The latter inequality follows from the root nearest-point inequality. Its vertices are zero and the fundamental weights divided by the highest-root marks. In B21's order \(H-E_1-E_2-E_3,E_i-E_{i+1}\ (1\le i\le7)\), the marks are \((3,2,4,6,5,4,3,2)\) and the squared vertex norms are \(8/9,1,7/8,5/6,4/5,3/4,2/3,1/2\). They follow from the inverse Cartan matrix. In the usual Euclidean \(E_8=D_8\cup(D_8+\tfrac12(1,\ldots,1))\) coordinates the point \(e_1\) has distance one from the lattice, with exactly sixteen nearest vectors \(e_1\pm e_j,\ j=1,\ldots,8\). The half-integral coset is at squared distance at least two. Folding \(e_1\) gives the unique unit-norm vertex of the simplex by strict convexity, so every copy of that vertex has this same surrounding configuration. [B21 §2 and root calculation](../../../research/workspaces/ultimate-boss3-20261129-independent/informed-b/round021.md)

For \(0\le r\le1/3\), every \(\theta_2\) either has squared nearest distance at most \(1-(2r/3-r^2)\), or lies within \(r\) of such a deep hole. For the proof write its nearest folded point as \((1-s)v+s u\), where \(v\) is the norm-one vertex, \(\|u\|^2\le8/9\), and \(0\le s\le1\). For \(s>0\), putting \(e=\|s(u-v)\|\), the squared norm deficit is at least
\[
                s/9+(1-s)e^2/s \ge 2e/3-e^2
\]
by arithmetic-geometric mean. For completeness, when a deficit is \(\le g=2r/3-r^2\), one also has \(s\le9g\); the quadratic inequality \(e^2\le s(g-s/9)/(1-s)\) gives \(e\le(1-\sqrt{1-9g})/3=r\) directly. Indeed the rearranged inequality \(s^2/9-(g+r^2)s+r^2=(s/3-r)^2\ge0\) proves that upper bound for \(s<1\). The applications use \(r<1/3\), so the case \(s=1\) is excluded for deficit \(<g\). At \(r=1/3\) use the strict second alternative or continuity. The case \(s=0\) is immediate.

We need the following covering bound for the sixteen neighbours \(v_i\) of a single deep hole \(v\). For every target \(y\in\mathbb R^8\) and \(0\le\alpha\le1\),
\[
       \min_{i,u\in\Lambda}\|y-\alpha v_i-u\|^2
                     \le1-\alpha(1-\alpha).                             \tag{7}
\]
After a translation of the target and an isometry, the centres are \(\Lambda\pm\alpha e_j\). Order the distances \(x_j/2\) of the eight target coordinates to their nearest integers so \(1\ge x_1\ge\cdots\ge x_8\ge0\). For the integral \(D_8\) centres use the coordinate with largest distance. If the coordinatewise nearest integers have even sum we may use their translate by the appropriate signed \(\alpha e_j\). If the sum is odd, move that one integer by one toward the target across the nearest interval and offset it back by \(\alpha\). The resulting squared distances, multiplied by four, are \(\sum x_i^2+v'^2-2v'x_1\) for \(v'=2\alpha\) or \(2(1-\alpha)\), respectively. The larger value is bounded by \(F_v(x)=\sum x_i^2+v^2-2vx_1\), where \(v=1+2|\alpha-1/2|\in[1,2]\), since the difference between the two evaluations has the sign of \(1-x_1\). The half-integer coset gives the analogous bound with the order reversed in \(1-x\). Ties among nearest integers cause no difficulty.

At \(v=1\) choose the first bound when \(\sum_{2\le i\le7}x_i\le3\), otherwise the second by complement symmetry. This still gives a permitted upper bound at every \(v\). On that fixed half of the order simplex,
\[
 F_v(x)-(v-1)^2=\sum x_i^2+1-2x_1+2(v-1)(1-x_1)\le3.
\]
Indeed the expression is increasing in \(v\le2\) and convex in \(x\). The nine original vertices have \(k\) leading ones, \(0\le k\le8\). Intersecting its edges with the single rational plane and retaining the original feasible vertices gives precisely 21 vertices. Substitution at \(v=2\) has maximum three (the checker gives all values). Equivalently all vertices with \(x_1=1\) have the same additive correction zero, while the other five have \((x_1,F_1)=(0,1),(3/4,37/16),(3/5,49/25),(1/2,7/4),(1/2,2)\). This proves (7), since \((3+(v-1)^2)/4=1-\alpha(1-\alpha)\).

Complete the binary square in the order
\[
 p\|\theta_1-u+\alpha(\theta_2-v')\|^2+t\|\theta_2-v'\|^2 .
\]
In the first alternative for \(\theta_2\) choose the nearest lattice \(v'\), then round the first coordinate. The bound is \(p+t(1-2r/3+r^2)\). In the second alternative choose among the sixteen neighbours by (7), absorbing \(\alpha\theta_2\) in the target of (7). Their individual distances to \(\theta_2\) are at most \(1+r\), so the bound is \(p-L+t(1+r)^2\). Set \(r=3L/(8t)\) to equate the bounds. A direct substitution gives \(2K(P)=p+t-L^2/t\). This proves the first and algebraic part of (6).

For the uniform constants, \(L/t=b(p-b)/(pq-b^2)\) increases in \(p,b\) and decreases in \(q\) on the box. The derivative in \(p\) has numerator \(b^2(q-b)>0\); that in \(b\) has the sign of \(q(p-2b)+b^2>0\) there, even using \(q\le49/16,\ p-2b\ge-3/16,\ b\ge15/16\). Thus \(L/t\le136/631<16/73\) at \((p,b,q)=(33,17,47)/16\), and in particular \(r<1/3\). Also \(L\ge(15/16)(1-17/31)=105/248\). The lower bound for the half-gap in (6) is at least \(2205/2503808>1/1200+1/25000\). All bounds concern the original sixteen-dimensional joint torus and arbitrary real coordinates.

## 4. A finite ambient effective cone for a uniform height region

Let \(c=1/1200,\ \eta=c^3/72=1/124416000000\). For every real \(x\) with \(P\in\mathcal P\),
\[
 I\ge-K(P)-\eta\quad\Longrightarrow\quad
             \operatorname{vol}(x)\ge c^3/2=1/3456000000.               \tag{8}
\]
This does not require either effectivity or full minimality as an assumption. At height \(I=-K-\eta\), (2) and (6) give an actual old section pair with \(d_w=-\ell_w\ge c+1/25000\). On \(\mathcal P\) the single jet \(s=c\) satisfies (5), since even the smallest pair of the three weights exceeds one. From \(D\le87/16<6\) and (4) we obtain \(x^3+3d_wc^2-2c^3\ge-6D\eta+c^3>c^3/2\). Increasing the height adds an actual effective multiple of \(z\) and cannot lower volume. This proves (8). At \(P_5\), its lower endpoint is \(-11/5-\eta\). Moreover every B21 degree there and above is at least \(1/5-4\eta>0\), because its completed square has binary term at least \(18/8\); the minimum in that term is an exact integral two-column calculation, independent of the location of \(m\). Thus at the central matrix (8) covers a genuine range of uniformly positive degrees. [B21 §§1–2, affine degrees and binary costs](../../../research/workspaces/ultimate-boss3-20261129-independent/informed-b/round021.md)

Here is one explicit, finite specification of an ambient rational polyhedral cone inside \(E\) effecting that cover. Coordinates for each \(m_i\) are the eight rational Euclidean coordinates in the standard \(E_8\) realization above, using any fixed rational isometry of the marked lattice. Let the mesh be \(h=2^{-48}\). Take the grid points with each \(p,b,q\) and each coordinate of \(m_i\) in \([-5,5]\), \(k\in[-6,6]\). Keep those satisfying \(a_j>0,\ \min_j\sum_{l\ne j}a_l>c\), and for which some \(w\in\Lambda^2\) with \(\|w_i\|\le4\) satisfies
\[
                   -\ell_w\ge c,\qquad x^3+3(-\ell_w)c^2-2c^3>0 .       \tag{9}
\]
Let \(\Pi_{\rm upper}\) be the cone of the kept points and \(z\). These are finite rational tests with indicated bounds; the full grid, which is large, need not be stored. Each kept rational vertex is big by the single actual curve in (4). A Cartier multiple of a rational big class has an effective representative, so this finite cone lies in actual \(E\). This makes no assertion that every generator is movable.

Normalize any lower-endpoint input of (8) by subtracting an independently nearest integral old section in each \(\theta_i\), using the true old translation formula; now \(\|\theta_i\|\le1\). It preserves \(P,I\). The witness in (6) has each \(\|w_i\|<4\) since \(P\ge(5/4)\operatorname{Id}\), \(R(P)^2<p+t\le41/8\), and the marked \(\theta_i\) are bounded by one. The matrix bound follows by subtracting the operator perturbation at most \(1/8\) from \(P_5\ge(11/8)\operatorname{Id}\). The marked class has \(\|m_1\|\le50/16,\ \|m_2\|\le66/16,\ |k|<4\) since \(2K=p+t-L^2/t\) and \(\|\theta\|_P^2\le p+2b+q\). All nearby grid points used below are inside the indicated global box.

For explicit rounding margins let all twenty entries change by at most \(h'\le2h\). The Euclidean vector changes in each \(m_i\) are at most \(3h'\). Formula (2) in its affine form changes by at most \(57h'\) for the bounded \(w\). The cubic changes by at most \(6000h'\). To check the latter use \(|p|,|b|,|q|\le5,\ |k|,\|m_i\|\le6\) on the interpolating segment. The term \(6Dk\) has differential bounded by \(1020h'\). The \(m\)-quadratic terms in §1 give \(2592h'\). The remaining polynomial \(3[2b^3-2b^2(p+q)+p^2q+pq^2]\) gives \(1800h'\). Their sum is below \(6000h'\). Since \(57(2h)<1/25000\) and \((6000+171c^2)2h<c^3/2\), each such grid point verifies (9). The other strict weight inequalities persist with room by the box bounds. Every point within \(h/2\) in sup norm of the marked lower endpoint belongs to a grid cell all of whose vertices pass these tests. Its convex combination is inside \(\Pi_{\rm upper}\). Higher \(I\) is obtained by adding a nonnegative multiple of the included \(z\), carrying the same ambient neighbourhood. Undoing the actual old translation proves the finite-cover claim for every class in (8) and all its fixed actual transports. The cone is a sufficient inner cover for this stated region. It does not identify the effective cone below it.

## 5. Six simultaneous jets give a second ambient cover strictly below the first

In the original plane marking take \(A=E_1+E_2+E_3,\ N=H-E_4,\ U=p_1^*A+p_2^*A-\delta+z,\ V=p_2^*N\). The reviewed construction makes \(U,V\) the two pullback pencils on a projective small model flat over the quadric blown up at three points. Its general genus-one fibre is smooth and integral. The full \(\Psi\)-minima of \(U,V\) equal their original traces four and two, respectively. These are genuine absolute group statements of B14/B15, using the K3 rulings and the exclusions of every smaller trace. In particular \(x_0=U+V/2\) is a full minimum of trace five, with old matrix \(P_5\). It pulls back the big nef base class \(u+v/2\), of square one on the base, and has zero threefold volume. [B15 §§2–6](../../../research/workspaces/ultimate-boss3-20261129-independent/informed-b/round015.md) · [B16 independent review §§5–8](../../../research/workspaces/ultimate-boss3-20261129-independent/informed-b/round016-review-k3-and-elliptic-base-covers.md) · [Reviewed publication](banana_triple_k3_and_elliptic_base_faces_boss3.md)

Put \(r=E_5-E_6\), choose the **actual** old translation by \(w=(0,r)\), and denote its pullback of \(x_0\) by \(y\). Form \(x_t=(1-t)x_0+ty\), \(0<t\le1/25\); the \(t\) in this section is a chord parameter. Every such class is in \(E\cap\mathcal M\) and minimizes the full trace at five, by convexity of the comparisons and the fact that old translations preserve trace on the whole space. Write \(u_0=\mu(A),v_0=\mu(N)\). The unshifted \(m\) is \((u_0,u_0+v_0/2)\) and \(k=2\), since each \(E_i\) and \(N\) is disjoint from \(O\) and \(\delta\) has degree \(-1\) on the old diagonal zero section. The Gram numbers are \(\|u_0\|^2=12,\|v_0\|^2=4,\langle u_0,v_0\rangle=6\). Both vectors are orthogonal to \(r\), with \(\|r\|^2=2\). The full changes from \(x_0\) to \(y\) are \((0,(-r,-3r),3)\) in \((P,m,k)\). Thus
\[
  I(x_t)=-12/5+3t(1-t),\quad x_t^3=-6+90t-90t^2 .
\]
Both old vector coordinates are nonintegral over this entire interval: their pairings with \(r\) are \(-2t,-6t\). True old translations at \(P_5\) change the vectors by lattice elements. These examples are outside the integral-first setting.

For each of the six ordered old section pairs \(C_{ij}=(E_i,E_j)\), \(i\ne j\le3\), \(U C_{ij}=-1,\ V C_{ij}=0\). Every one of their section parameters is orthogonal to \(r\). Hence \(x_t C_{ij}=-1+3t\). The two individual coordinate projections each have three fibres through two of these points. The sum projection also has three such fibres, because reordering a pair preserves its sum and the three pairwise sums are distinct in the field group. In (5) give weight \(1/3\) to each of the three first-coordinate fibres and \(2/3\) to each of the three second-coordinate fibres, with zero in the third direction. These use precisely the capacities \(a_1=1,a_2=2\). Every point receives weight one. The six constraints on pairs in one fibre, and those for the third direction, hold since the corresponding degrees are \(3,2,3\), all at least two. Therefore \(s_i=d_i=1-3t\) satisfies (3) jointly on all six. Formula (4) gives
\[
       \operatorname{vol}(x_t)\ \ge\ x_t^3+6(1-3t)^3
                           =36t+72t^2-162t^3>0.                          \tag{10}
\]

We compute the minimum B21 degree \(d(x_t)\), to show exactly where this test lies in the positive-degree subset. Consider all the degree-five del Pezzo fibrations geometrically reconstructed in B21 and their transports by actual old integral translations and unimodular binary changes. All their general fibre degrees are nonnegative on \(x_0,y\). They are half-integers there since \(2x_0,2y\) are integral and each smooth general curve gives an integral covector. A curve covector of this family vanishing at \(x_0\) has to be the covector \(h\) of the displayed fibration. Here is the geometric argument without a polytope count. A general complete fibre on the rival small model misses the indeterminacy curves of the comparison, whose images cannot fill its surface base. Its image on our model has zero degree against the pullback of \(u+v/2\). The latter base class is big: write it as an ample class plus a finite effective real class. If the general curve maps nontrivially to our base, its image meets the ample part positively, and cannot lie in the support of the effective part for general points. Thus it lies in our fibre. The two smooth integral general fibres through a general point coincide there, with multiplicity one. This identifies their covectors on the whole absolute space.

For this \(h\) the mixed products on the actual old conic K3 give
\[
 h(x)=4k+6p+4q+2b-\langle m_1,\mu(2A+2F-N)\rangle-\langle m_2,\mu(2N)\rangle .
\]
Indeed the first-factor and second-factor degree lines are \(2A+2F-N\) and \(2N\), and \(\delta,z\) have degree four, by intersecting the new pencil \(\pi^*A+2e-\delta_K\) on the generic \(N\)-K3. This proves \(h(y)=12\) from the full changes above and orthogonality of \(r\). Every distinct tested covector has value at least \(1/2\) on \(x_0\), hence at least \((1-t)/2\) on \(x_t\). Therefore
\[
                   d(x_t)=12t \qquad (0<t\le1/25).                     \tag{11}
\]
No degree for an unlisted full-group transport enters (11). In particular the interval \(1/100\le t\le1/25\) is bounded away from zero degree and lies strictly below (8) at \(P_5\), since \(I\le-1428/625<-11/5-\eta\). [Actual field degree, B15 §4](../../../research/workspaces/ultimate-boss3-20261129-independent/informed-b/round015.md) · [B21 §§1,3](../../../research/workspaces/ultimate-boss3-20261129-independent/informed-b/round021.md)

At \(t=1/100\) the exact figures are \(I=-23703/10000,\ d=3/25,\ x_t^3=-5109/1000\). On the original model the complete pencil \(U\) has base locus exactly the six \(C_{ij}\). Any other irreducible curve therefore has nonnegative \(U\)-degree, and \(V\) is nef on that model. This shows \(\ell_w(x_0)\ge-1\) for **every** old section pair. Translation merely permutes their covectors by (2), so \(\ell_w(x_t)\ge-1\) for every one of them. At most five terms \(3d_i s_i^2-2s_i^3\) with \(0\le s_i\le d_i\le1\) contribute at most five, regardless of the chosen points. Adding five to this original cube is still negative. Six jointly certified terms instead prove \(\operatorname{vol}(x_t)\ge183519/500000\). This refutes any claim that five single-section corrections to this particular cubic suffice to certify positivity whenever the joint test does. It is not an obstruction to other methods of proving the same example big.

For a separate explicit ambient rational cone, take the convex hull of the twenty-dimensional coordinate boxes of radius \(10^{-7}\) in sup norm centred at \(x_{1/100}\) and \(x_{1/25}\), and cone their vertices. At these two endpoints use uniform orders \(19/20\) and \(17/20\), respectively, on the six fixed section pairs. For sup perturbation \(h'\le10^{-7}\) assign each of the three first and second fibres weights \(a_1/3\) and \(a_2/3\) respectively. Every point then receives at least \(1-4h'/3\) and each two-point fibre has capacity at least \(2-4h'\), so (5) persists. The six negative degrees change by at most \(57h'\) each, while the cube changes by at most \(6000h'\) as in §4. The coordinate bounds there also hold at these endpoints, since \(\|m_1\|<4,\ \|m_2\|<5,\ k<3\). At their centres the buffered lower bounds in (4) are respectively \(7203/20000\) and \(15309/10000\), both larger than \((6000+6\cdot3\cdot57)10^{-7}\). Each endpoint box therefore consists of big classes. Its rational vertices are in actual \(E\). Convexity gives one ambient finite actual-effective cone for the entire closed interval, with the same open radius around each marked point. Using old or other genuine transports carries this finite cover in the transported coordinates. This argument does not claim that every class of the surrounding boxes meets the original full-minimum inequalities.

## 6. Transfer, dependency boundaries and the first unpaid implication

There is a dimension-independent part of §2. Let \(g:Y^n\to\mathbf P^1\), \(n\ge2\), be projective with smooth projective total space and smooth generic fibre, \(L\) relatively ample, and distinct actual sections \(C_i\) of normal bundle \(\mathcal O(-1)^{n-1}\). Put \(d_i=-LC_i>0\) and choose \(0<s_i\le d_i\). Assume the shrunken simultaneous fat-point orders \(n'(1-\epsilon)s_i\) are separated on the generic fibre by large divisible multiples \(n'L\), for rational data and all positive rational \(\epsilon<1\). Then
\[
       \operatorname{vol}_Y(L)\ \ge\
          L^n+\sum_i\big(n\,d_i s_i^{n-1}-(n-1)s_i^n\big).              \tag{12}
\]
The normal filtration now has \(\binom{j+n-2}{n-2}\) copies of \(\mathcal O(-n'd_i+j)\). Summing their \(H^1\) and multiplying the leading coefficient by \(n!\) gives the displayed polynomial, equivalently by integrating \(u^{n-2}(d_i-u)/(n-2)!\) from 0 to \(s_i\). The two exact \(H^1\) surjections on a curve, higher direct-image vanishing, and the leading term of Riemann–Roch work verbatim. For real data require approximation with such separated orders tending to the stated ones; positivity and volume continuity then suffice. The theorem is a lower bound without a Calabi–Yau assumption. The special lattice and coordinate-fibre certificate (5) verify its hypotheses here.

The joint lower bound does not classify the nonbig locus. Even after choosing a compact true-translation marking in \(\mathcal P\), original nonbig full minima with positive B21 degree must satisfy the B21 floor \(d\ge\varepsilon_*\), the new strictly lower height \(I<-K(P)-\eta\), and every necessary inequality that follows by requiring the right side of (4) to be nonpositive. The specific interval and its neighbourhood covered in §5 are additional exclusions. On bounded marked data the candidate section pairs are finite, but failure of (3), (5) or strict positivity in (4) is not a nonbig certificate. Neither a complete actual effective cover of the lower-height residual nor an unclassified nonbig point has been established. The finite list of elliptic fibrations with old preliminary changes is distinct from the full \(\Psi\)-orbit of all genus-one/K3 fibrations. The old degree floor supplies no lower bound uniformly over this latter set.

For a general absolute or relative klt Calabi–Yau pair there need not be a chosen morphism to a curve, this normal bundle, a supply of low-degree actual sections, an ample chart of this kind or simultaneous positivity at an unknown boundary class. Neither (12) nor any lattice enumeration produces such fibrations or proves a finite cover of the residual by actual effective classes under the required group. Even an absolute cover for this example would still require its separate cone-geography and finiteness implication. The general ordinary faithful nef and movable domains, unmarked models and contractions, and the non-\(\mathbb Q\)-factorial/group-action and effective-versus-rational-hull formulation bridges all retain the original scope.

The numerical proof of (1), (4), (6), (8) and the upper finite cone needs the reviewed finite secant and smooth diagonal geometry, the old coordinates, the lattice computation proved in §3, and the generic cohomology argument. It does not need B17's fifth plane, the B16 explicit twenty-by-twenty matrices, B18’s all-order thresholds, B19’s convex roof, B20's transverse plane or B21's degree-zero census. The positive-degree interpretation of (8) at \(P_5\) additionally uses B21's binary minimum, independently checkable through its finite determinant test. The exact \(d\) of the interval uses only the reconstructed genuine family, the reviewed \(U,V\) minima and field degree, and the big-base uniqueness argument reconstructed above. The further residual statement \(d\ge\varepsilon_*\) retains B21's author-candidate status. This B22 manuscript and its proofs await nonauthor review.

The [standard-library checker](../../../research/workspaces/ultimate-boss3-20261129-independent/informed-b/round022_verify.py) run by \(\texttt{python -B round022_verify.py}\) reproduces the [certificate](../../../research/workspaces/ultimate-boss3-20261129-independent/informed-b/round022_certificate.json) byte-for-byte. It checks independent original surface and invariant cubic evaluations, the true height translations, the inverse Cartan data, the complete 21-vertex convex bound, the rational uniform margins and full six-section example with both buffered ambient endpoints. Arithmetic replay supplies neither generic jet surjectivity nor the existence of any morphism. The latter are addressed in §§1–2 and the specified reviewed geometric inputs. [Reviewed B14/B15 source](banana_triple_k3_and_elliptic_base_faces_boss3.md) · [B21 predecessor](../../../research/workspaces/ultimate-boss3-20261129-independent/informed-b/round021.md)


## Publication appendix: an explicit finite negative-section cutoff

Fix a rational height bound \(H\ge0\), retain B22's matrix box \(|p-2|,|b-1|,|q-3|\le1/16\), and use actual independent old translations so that both components of \(\theta\) lie in closed \(E_8\) Voronoi cells of norm at most one. Restrict to \(I\ge-H\). Every negative old section pair belongs to the explicit finite set
\[
 \mathcal W_H=\{(u,v)\in E_8^2:\ \|u\|^2+\|v\|^2\le4+16H/5\}.
\]
Indeed \(P-(5/4)\mathrm{Id}\) is positive definite throughout the box: its first diagonal is at least \(11/16\), the second at least \(27/16\), and the determinant is at least \((11\cdot27-17^2)/256=1/32\). Thus \(\ell_w<0\) implies
\[
 \|\theta-w\|^2<8H/5,\qquad
 \|w\|^2\le2\|\theta\|^2+2\|\theta-w\|^2<4+16H/5.
\]
When \(H=0\) there are no negative section pairs. Discreteness of \(E_8^2\) makes the displayed set finite for every specified \(H\). Its bound is deliberately inclusive; no enumeration to that radius is claimed.

Consequently all B22 jet certificates on this marked bounded-height region use subsets of this one finite list. Zero-order terms may be omitted, and positive orders require negative degree. The three-direction fibre coincidences among this fixed list are exact lattice equalities in the Mordell–Weil group and are independent of the continuous coordinates. Optimizing the stated sufficient joint-jet inequalities can therefore be posed using this finite list and the continuous order/weight variables. This gives a finite search space for these particular sufficient tests; it does not prove their optimality, exhaust all actual effective divisors, decide nonbigness when they fail, or produce a fundamental domain.

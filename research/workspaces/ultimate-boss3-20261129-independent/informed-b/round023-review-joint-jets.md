# Round 023 nonauthor review of the joint section jets and the two ambient covers

**Decision — approve the B22 freeze at its stated special-family scope.** On the fixed very general complex diagonal banana threefold, the original chamber, the simultaneous section-jet inequality, the uniform upper-height cone and the separate cone around the trace-five chord all pass mathematical reconstruction. The endpoint test genuinely needs more than five of the stated individual corrections to make this particular cubic lower bound positive. B21's separate uniform small-degree theorem retains its prior review status. The arbitrary-dimensional absolute and relative Morrison–Kawamata mission remains open.

**Binding.** RUN ultimate-boss3-20261129-independent, informed-b. Reviewer /root/boss3_execution_r023, fresh informed nonauthor. The frozen author is /root/boss3_execution_r022. My first exposure to this result was the assigned B23 review and its frozen materials. This is an internal conventional mathematical review with independent exact arithmetic. The freeze BOSS3-BANANA-JOINT-SECTION-JETS-HEIGHT-COVERS-R22-V1 has revision ce32cd109adc1275ae45806f01d9361bd5f451f6ba6c89ce938c728a506b09e7 and raw wrapper SHA-256 4a2c2063133e12c6637ca6d34ceb93aec6b842eaeda8051b045cab57e7878922. Artifact BOSS3-BANANA-JOINT-SECTION-JETS-AND-POSITIVE-DEGREE-HEIGHT-COVERS-R22 has revision 68aed1a8db765f54b459edaa6e658276911f7a1b9105b4078cb36869e5b833ee. I verified the raw digest of each of the 18 listed content references, including the exact manuscript, both input programs and certificates, reviewed geometry, mission, spec and packets. The inventory at the end gives their byte counts and digests. The working manuscript equals its immutable artifact note byte for byte. [Frozen manuscript](round022.md) · [B23 assignment](session-20261130-round023-launch.md)

## 1. Geometric inputs and the original small resolution

I used B9 §§1,6 for the numerical lattice and section actions, B14 §§1,4,5 for secants, triple base loci and the K3 trace comparison, and B15 §§2–4,6 for the actual two rulings, their flat model, generic degree and trace. I checked those same bearing passages against the B16 ruling (§§2–3,5–7) and the scoped reviewed text. From B21 §§1–3 I reconstructed the named fibration family, affine degree and the binary lower bound; §§6–7 specify the status of the remaining gap. No B17–B20 candidate is a premise of the two B22 covers. [B9](round009.md) · [B14](round014.md) · [B15](round015.md) · [B16 review](round016-review-k3-and-elliptic-base-covers.md) · [Reviewed article](../../../../archives/morrison-kawamata-cone/state/banana_triple_k3_and_elliptic_base_faces_boss3.md) · [B21](round021.md)

Let \(R\) be the nine-point blowup of the marked cubic pencil, \(F=-K_R\), \(O=E_9\), and \(g:X\to\mathbb P^1\) the resolved self-product. Each of its twelve singular old fibres comes from an integral nodal plane cubic. Adjunction for the fibre product and its small crepant resolution gives \(K_X\sim0\). A divisor on its generic elliptic square extends by closure on smooth \(X\). The two axial Picard groups and the diagonal generate there by the see-saw principle and \(\operatorname{End}_{\bar k} E=\mathbb Z\) (the old \(j\)-invariant varies). The kernel contributions are the whole fibres since the surface fibres remain irreducible. The difference \(F_1-F_2\) is the single relation, and a section pair has degree one on the common fibre class \(z\). This gives rank twenty. In the marked coordinates \(p,b,q,m_1,m_2,k\), both \(m_i\) range over all of \(\Lambda_{\mathbb R}\) and \(P=\left(\begin{smallmatrix}p&b\\b&q\end{smallmatrix}\right)\). [Bryan, §5](https://arxiv.org/abs/1902.08695)

For the plane class \(H\), the relative cubic embeds even along each nodal fibre. On two affine plane charts the minors of the two evaluation rows generate the relative diagonal ideal. On its blowup this ideal becomes \(\mathcal O_X(-\delta)\), since its generic diagonal multiplicity is one and the resolution has no exceptional prime divisor. The wedge of evaluations therefore defines the secant map to \(\mathbb P^1\times(\mathbb P^2)^\vee\), with hyperplane pullback \(T_H=H_1+H_2-\delta\). At a smooth diagonal point it is the tangent. A fixed old parameter and line determine finitely many ordered root pairs because an integral plane cubic has no line component. Over the pair of nodes the only newly available curve is the small exceptional line. The two generators of the diagonal ideal give its line of directions and \(\mathcal O_X(-\delta)\) restricts there as \(\mathcal O(1)\). The secant map thus has proper zero-dimensional fibres and is finite. In a general fibre there are six ordered choices. All permutations of the three roots act on this degree-six function field over the relative dual plane. Finite normal \(X\) is its normalization, so the permutations extend regularly. In particular the third root gives an actual morphism \(r_3:X\to R\), alongside \(r_1,r_2=p_1,p_2\). On the generic square its coordinate is \(h-s-t\) for the \(H\)-determined point \(h\).

The line \(O+2F\) on \(R\) has square three and degrees one on \(O\) and on each old fibre. Every other irreducible horizontal curve has \(O\)-degree nonnegative and \(F\)-degree positive. It is ample. Its three pullbacks \(L_i\) are nef. Their generic numerical matrices are the rank-one forms in the directions \((1,0),(0,1),(1,1)\). A class with zero old matrix has zero coefficient of \(\delta\) and is a sum of \(z\) and factor pullbacks from \(F^\perp\). For every contracted curve on every old fibre either a factor projection is constant or its image cycle is a positive multiple of the integral old cubic. Thus these twenty-coordinate classes have zero relative degree whenever their matrix vanishes. In particular \(T_H\equiv_g L_1+L_2+L_3\). Write \(a_1=p-b,\ a_2=q-b,\ a_3=b\). Throughout \(a_i>0\), take \(0<e<\min a_i\). The identity
\[
 x\equiv_g eT_H+\sum_{i=1}^3(a_i-e)L_i
\]
exhibits a relatively ample finite pullback plus relatively nef terms. The fibrewise ample cone criterion, equivalently ample plus nef on the projective fibres, applies. It controls the entire singular surfaces as well as the following curves.

| Curve on an old nodal fibre | Degrees against \((L_1,L_2,L_3)\) | Degree against \(x\) |
|---|---|---|
| First point varies and the second is the node | \((1,0,0)\) | \(p-b\) |
| Second point varies and the first is the node | \((0,1,0)\) | \(q-b\) |
| Exceptional line over the pair of nodes | \((0,0,1)\) | \(b\) |

For the first two rows the node contributes two to the line-cubic intersection on a general line through it. The residual third ordered root is therefore the node. In the last row the line through the node varies, and the remaining root sweeps the cubic with generic degree one. This also follows from \(T_H\)-degree one and the two constant projections. Every other curve has positive \(T_H\)-degree by finiteness. The argument is uniform over all twelve fibres and all real \(m_1,m_2,k\). In particular no wall \(p=2b\) occurs in this relative ampleness assertion. [Stacks Project, relative ampleness](https://stacks.math.columbia.edu/tag/01VG)

For the cube let \(A=(p+b)O+m_1+(k+p+q+b)F\) and \(B=(q+b)O+m_2\). In local coordinates \(xy=x'y'\), put \(a=x-x'\), \(d=y-y'\). The relation can be written \(a y+d x'=0\). Restricting the graph of \([a:d]\) to the diagonal gives \(u y+v x=0\), the blowup of the point \((x,y)=(0,0)\). Thus \(\delta\) is \(R\) blown up once at each of the twelve nodes. Adjunction on \(X\) gives \(\delta|_\delta=K_\delta\), \(\delta^3=-12\), and \(\delta^2p_i^*M=-FM\). The sign of \(-\delta\) on the small exceptional line is positive. In particular, for \(H_0=p_1^*A+p_2^*B\),
\[
 H_0^3=3[(FB)A^2+(FA)B^2],\qquad H_0^2\delta=(A+B)^2,\qquad H_0\delta^2=-F(A+B).
\]
Expanding \((H_0-b\delta)^3\) gives
\[
 6Dk-3\big(q\|m_1\|^2-2b\langle m_1,m_2\rangle+p\|m_2\|^2\big)
 +3\big[D(p+q-b)+(p-b)(q-b)b\big],
\]
where \(D=pq-b^2\). This is \(6D(I+K(P))\) with the definitions in B22 (1). For rational \(x\), clear denominators. Relative Serre vanishing for the proper morphism and its relatively ample line kills all positive \(R^ig_*\mathcal O_X(nx)\) for large divisible \(n\). The base is a curve, so \(H^{\ge2}(X,nx)=0\) and \(h^0=\chi+h^1\). Riemann–Roch has leading term \(n^3x^3/6\); continuity of numerical volume then yields \(\mathrm{vol}(x)\ge x^3\) for all real inputs in the chamber. [Stacks Project, Lemma 30.16.2](https://stacks.math.columbia.edu/tag/0B5S) · [Lazarsfeld–Mustaţă, §4](https://www.math.stonybrook.edu/~roblaz/Reprints/Laz.Mustata.CBALS.pdf)

## 2. Simultaneous evaluation and the actual section pairs

The section with label \(u\in\Lambda\) has \(S_u=O+u+\|u\|^2F/2\). The Mordell–Weil identification uses the actual \(E(\mathbb C(t))\). It can also be read from restriction \(\operatorname{Pic}(R)\to\operatorname{Pic}(E)\), the fibre kernel and the zero point; with integral fibres the degree-one, square-minus-one lifts are actual sections. A section misses an old node since there the differential of \(R\to\mathbb P^1\) vanishes, whereas its composition with a section has identity differential. Along every \(C_{u,v}\), the old smooth product has two relative tangent directions. Their restrictions are the two section normal bundles on \(R\), each of degree \(-1\). Thus \(N_{C_{u,v}/X}=\mathcal O(-1)^{\oplus2}\) over the entire base. In particular this also holds for a diagonal pair.

One can recover (2) without using intersection numbers across an arbitrary flop. For \(u\ne v\), the diagonal meets \(C_{u,v}\) with degree \(S_u S_v=-1+\|u-v\|^2/2\), including multiplicities of collisions. For \(u=v\), its degree is \(K_\delta S_u=-1\) by the preceding computation. Applying the other factor intersections gives
\[
 xC_{u,v}= k-\langle m,w\rangle+\tfrac12\langle w,Pw\rangle
          = I+\tfrac12\|\theta-w\|_P^2,\qquad \theta=P^{-1}m .
\]
Actual old translations act on the smooth group locus containing all section pairs, and give small maps of the threefold. They preserve \(P\), carry \(m\) to \(m-Pw\), and carry \(k\), the degree of the zero pair, to the expression on the right in its affine form. Degree-zero line bundles transform this way by the old polarization; alternatively substitution on both axial lines and on the translated diagonal graph gives the same formula. This preserves \(I\), translates \(\theta\) by \(-w\) and permutes the whole list of section covectors. General old integral binary changes act by congruence on \(P\) and the corresponding transpose on \(m\).

Fix a finite set of distinct actual pairs, with \(d_i=-xC_i>0\), omitting zero orders. Blow up their distinct rational points on \(A=E_{\mathbb C(t)}^2\) with exceptional lines \(J_i\). Suppose the geometric class \(N=\pi^*(x|_A)-\sum s_iJ_i\) is nef, \(0<s_i\le d_i\). Set \(H=\pi^*(x|_A)\). It is big and nef and strictly positive on every nonexceptional curve. For \(0<\epsilon<1\), the class \((1-\epsilon)N+\epsilon H\) has positive square (at least \(\epsilon^2 H^2\)), intersects nonexceptional curves positively, and has degree \((1-\epsilon)s_i>0\) on each \(J_i\). Nakai–Moishezon on the geometric smooth projective surface proves ampleness in the rational case, and the real ample-cone version gives the same strict position for rational approximation. The rational tensor power is a line over \(\mathbb C(t)\), since the original line and the centres descend. Ampleness descends under extension of this field; equivalently, vanishing and surjectivity can be checked after the faithfully flat extension by proper cohomology base change. No points defined only on the geometric fibre have been used.

There is also a direct way to see openness at a real strict shrink. Put \(J=\sum s_iJ_i\). For small \(\delta>0\), \(H-\delta J\) is ample. Indeed \(-J\) is relatively ample for the point blowup with positive exceptional orders. Express the original ample surface class and the strictly positive vector of orders as finite convex combinations of rational ample classes and positive rational vectors, respectively. For each of the finitely many pairs, a sufficiently large multiple of the old ample pullback plus the relatively ample exceptional term is ample. Choose a common small rational \(\delta\), then combine with the product convex weights. For \(\delta<1-\epsilon\), \(H-(1-\epsilon)J\) is a convex combination with positive ample coefficient of \(H-\delta J\) and \(H-J=N\). Its restriction to the space of rational approximation data is therefore an open condition.

For rational data and large divisible \(n\), take \(r_i=n(1-\epsilon)s_i\). Serre vanishing for the shrunk line annihilates \(H^1\) of \(\pi^*(nx)-\sum r_iJ_i\). The restriction sequence on the blowup then surjects from \(H^0(A,nx)\) onto the direct sum of the order-\(r_i\) jet spaces. At a smooth point the layer of degree \(j\) on the exceptional line is \(\mathcal O_{\mathbb P^1}(j)\). Its sections identify with the degree-\(j\) polynomials in two local parameters and have dimension \(j+1\), with \(H^1=0\). Induction identifies sections on \(r_iJ_i\) with the original local ring modulo the \(r_i\)-th power, including \(j=0\). This is one simultaneous evaluation map.

Let \(V_n=g_*(nx)\) and let \(J_n\) be the direct sum of pushforwards of each section's separate order-\(r_i\) neighbourhood, twisted by \(nx\). Generic evaluation is the map just proved by localization to \(\mathbb C(t)\). Write \(K_n,B_n,T_n\) for kernel, image and cokernel of \(V_n\to J_n\). The two exact sequences on \(\mathbb P^1\) give
\[
 H^1(V_n)\twoheadrightarrow H^1(B_n)\twoheadrightarrow H^1(J_n).
\]
The first arrow uses \(H^2(K_n)=0\); the second uses \(H^1(T_n)=0\) for a torsion sheaf. Distinct pairs may coincide at finitely many closed parameters. These intersections can enlarge the cokernel, which remains torsion regardless of its length. The cohomological inequality therefore applies to the direct sum of the separate jets. Generic repetition of a pair would invalidate this argument and is excluded in the hypotheses.

Each thickened curve is finite over the base by proper quasi-finiteness. The regular embedding gives \(j+1\) copies of \(\mathcal O(j-nd_i)\) in filtration degree \(j\). Since \(j<r_i\le nd_i\), those pieces have no \(H^0\), so their first cohomology dimensions add by the Euler characteristic. With \(t_i=r_i/n\) the contribution is
\[
 \sum_{l=1}^{r_i}l(nd_i-l)
 =n^3(d_i t_i^2/2-t_i^3/3)+O(n^2).
\]
Leray on the relatively ample line identifies \(H^1(X,nx)=H^1(V_n)\). Inserting the lower bound into \(h^0=\chi+h^1\), then sending \(\epsilon\) to zero, gives
\[
 \mathrm{vol}_X(x)\ \ge\ x^3+\sum_i(3d_i s_i^2-2s_i^3).
\]
For real inputs, perform a strict shrink first, approximate \(x\) and all shrunk orders jointly by rational data inside the open ample locus with \(0<t_i<d_i\), and use continuity before removing the shrink. The strict ambient chamber conditions remain open. This also covers equality on the original nef boundary. In dimension \(N\ge2\), a section with normal \(\mathcal O(-1)^{N-1}\) has layer multiplicity \(\binom{j+N-2}{N-2}\). Under the explicit separation hypotheses of B22 (12), its leading contribution times \(N!\) is
\[
 \frac{N!}{(N-2)!}\int_0^s u^{N-2}(d-u)\,du
 =Nds^{N-1}-(N-1)s^N .
\]
This conditional over-\(\mathbb P^1\) statement needs exactly the normal and separation data stated there.

For the finite sufficient criterion, work geometrically with the three maps \(s,t,s+t\). Their fibres have the three rank-one matrices above and different directions intersect once. On an irreducible curve \(C\) other than one of these fibres, intersect the positive combination with the chosen finitely many fibres of weights \(\lambda_{j,v}\). The unused nonnegative remainder in each numerical fibre class is nef. Each chosen smooth fibre through a centre contributes local intersection at least \(\operatorname{mult}_{w_i}C\). The incidence inequalities thus bound the sum \(\sum s_i\operatorname{mult}_{w_i}C\). A fibre in direction \(j\) itself has degree \(\sum_{\ell\ne j}a_\ell\); it contains just those designated points with its value \(v\). The third inequality in (5) handles those curves, including empty fibres, and each exceptional line has degree \(s_i\). This accounts for every irreducible curve on the blowup, including elliptic curves of other slopes and curves of higher genus. At a single point any \(s\le\min_j\sum_{\ell\ne j}a_\ell\) can be distributed among the three available weights because their total is at least \(s\). A minimizing fibre achieves the corresponding upper bound on the Seshadri constant. The equality is for this real geometric numerical class, at the chosen point.

## 3. Independent reconstruction of the uniform joint lattice estimate

Use the standard integral and half-integral cosets \(D_8\cup(D_8+\frac12{\bf1})\), with \(D_8\) the even-sum integral vectors. An explicit rational isometry from the marked surface basis sends \(H-E_1-E_2-E_3\) to \((-1,-1,-1,1,1,1,1,-1)/2\), the first six successive differences \(E_i-E_{i+1}\) to \(e_i-e_{i+1}\), and \(E_7-E_8\) to \(e_7+e_8\). Their Gram matrices agree and the target basis has covolume one. This also fixes rational coordinates for both finite cones if desired.

After translating a point to the closed cell nearest zero, apply a finite Weyl reflection to make it dominant. Its pairing with the highest root is at most one, by comparing to that root. The resulting simplex has vertices zero and the fundamental weights divided by the corresponding highest-root marks. Independently enumerating all 112 integral and 128 half-integral roots gives the unique dominant root, with marks \((3,2,4,6,5,4,3,2)\). The nonzero vertices have squared norms
\[
 (8/9,\ 1,\ 7/8,\ 5/6,\ 4/5,\ 3/4,\ 2/3,\ 1/2).
\]
This gives covering radius at most one. At \(e_1\) the nearest integral vectors are precisely \(e_1\pm e_j\), sixteen in all at distance one. Half-integral vectors have squared distance at least two. Thus the radius is one and folding \(e_1\) gives the unique unit vertex \(v\), by strict convexity. Every copy of \(v\) obtained by these lattice isometries has the same sixteen-neighbour configuration. Only integral translations in the two factors are subsequently used as geometric actions; the Weyl group here computes distances.

Write a folded point as \((1-u)v+u w\), where \(w\) belongs to the opposite face and \(\|w\|^2\le8/9\), and put \(e=u\|w-v\|\). With \(u>0\) its squared-norm deficit obeys
\[
 1-\|(1-u)v+uw\|^2\ \ge\ u/9+(1-u)e^2/u.
\]
For \(0<r\le1/3\), put \(g(r)=2r/3-r^2\). A deficit strictly below \(g(r)\) has \(u<1\). Multiplication by \(u\) and the identity
\((1-u)r^2-u(g(r)-u/9)=(u/3-r)^2\)
give \(e\le r\). Equality of the deficit with \(g(r)\) already qualifies for the alternative of squared distance at most \(1-g(r)\). The cases \(u=0\) and \(r=0\) are immediate. This avoids inferring \(e\le r\) from a nonmonotone quadratic in \(e\).

For a shift \(\alpha\in[0,1]\) of the sixteen neighbours, an isometry and a common translation of the target give centres \(\Lambda\pm\alpha e_j\). Let \(x_1\ge\cdots\ge x_8\) denote twice the distances of the coordinates to their nearest integers. With even nearest parity, choose the largest-distance coordinate and shift by signed \(\alpha\). With odd parity, change its nearest integer by one towards the target and shift back by \(\alpha\). The two formulae for four times the squared distance are \(F_u(x)=\sum x_j^2+u^2-2ux_1\), with \(u=2\alpha\) or \(2(1-\alpha)\). The larger bound is \(F_v\) for \(v=1+2|\alpha-1/2|\); their difference has the sign of \(1-x_1\). For half-integral centres exactly the same parity calculation applies to the reversed list of \(1-x_j\). Choose whichever list has middle-six sum at most three. This choice works for every \(\alpha\), including both endpoints and parity ties.

On that half-simplex, \(F_v-(v-1)^2\) increases with \(v\le2\), and at \(v=2\) equals \(\sum x_j^2+3-4x_1\), a convex function. For completeness, the original nine vertices have \(k\) leading ones, with middle sums \(0,0,1,2,3,4,5,6,6\). There are five feasible original vertices and sixteen strict crossing edges, giving 21 vertices after clipping. In my independent computation I selected every eight of the ten linear inequalities (upper endpoint, seven consecutive orders, lower endpoint, middle sum), solved all 45 exact active systems, discarded singular or infeasible systems, and deduplicated. The three maximizing vertices give value three; all 21 are accounted for. Thus
\[
 \min_{i,u\in\Lambda}\|y-\alpha v_i-u\|^2
 \le [3+(v-1)^2]/4=1-\alpha(1-\alpha)
\]
uniformly in \(y,\alpha\). The bounded exhaustive check has no lattice-distance oracle or numerical tolerance.

Now \(t=q-b^2/p,\ \alpha=b/p,\ L=b(1-b/p)\). Completing the square gives
\(p\|\theta_1-u+\alpha(\theta_2-v')\|^2+t\|\theta_2-v'\|^2\).
If the squared nearest distance in the second coordinate is at most \(1-g(r)\), round it and then the first coordinate for an upper bound \(p+t(1-2r/3+r^2)\). Otherwise use the best of the deep hole's sixteen neighbours for the first term; each lies at distance at most \(1+r\) from \(\theta_2\). This bounds the sum by \(p-L+t(1+r)^2\). Their intersection at \(r=3L/(8t)\) yields the advertised bounds
\[
 R(P)^2\le p+t-L/4+9L^2/(64t),\qquad
 K(P)-R(P)^2/2\ge (L/8)(1-73L/(16t)).
\]
I checked symbolically \(2K=p+t-L^2/t\). On the closed \(1/16\)-box, \(L/t=b(p-b)/(pq-b^2)\) increases in \(p,b\) and decreases in \(q\). The first numerator derivative after the quotient rule is \(b^2(q-b)\), the second has sign \(q(p-2b)+b^2\ge(225-147)/256>0\). Hence the maximum is \(136/631<16/73\) at \((33,17,47)/16\), and \(r<1/3\). Also \(L\ge105/248\). The common half-gap is at least \(2205/2503808>1/1200+1/25000\). At \(P_5\) one gets \(R(P_5)^2\le2809/640\) and half-gap at least \(7/1280\). These are bounds for the true sixteen-dimensional torus, independent of the divisor's two real Mordell–Weil vectors.

## 4. Upper height, all twenty coordinates and the explicit finite cone

Let \(c=1/1200,\ \eta=c^3/72=1/124416000000\). At \(I=-K(P)-\eta\), the closest actual pair in the preceding joint norm has \(d_w>c+1/25000\). The smallest of the three one-point fibre capacities exceeds one in the whole box (the capacities are \(p,q,p+q-2b\)), so order \(c\) is available at that very pair. Since \(D\le(33\cdot49-15^2)/256=87/16<6\), the cubic there is \(-6D\eta\), and (4) gives
\[
 x^3+3d_wc^2-2c^3>c^3-6D\eta>c^3/2=1/3456000000 .
\]
For fixed \(P,m\) every higher \(I\) adds a nonnegative multiple of the actual old fibre \(z\), preserving this volume lower bound. This conclusion has no full-minimum, movability or a priori effectivity hypothesis.

At \(P_5\), B21's old-family degree is bounded below on this entire height region. To check the necessary part of its precursor, on the generic smooth \(N\)-K3 the field fibre has class \(\pi^*A+2e-\delta_K\), with \(A=E_1+E_2+E_3,\ N=H-E_4\). The degree lines on the factors are \(C_1=2A+2F-N,\ C_2=2N\), and the degrees on \(\delta,z\) are four, as further checked in §5. Put \(s=(\mu(C_1),\mu(C_2))/4\). Its Gram entries are \(7/4,1,1\). Thus completing the square in the actual affine field degree after an old binary change \(G\) and integral translation \(w\) gives
\[
 h_\omega(g_{G,w}x)/4
 = I+\operatorname{tr}(CG^tPG)
       +\tfrac12\|\theta-w-Gs_\omega\|_P^2,\qquad
 C=\begin{pmatrix}5/8&-1/4\\-1/4&1/2\end{pmatrix}.
\]
For each of the finitely many surface Weyl re-markings, the transformed exceptional classes of fibre degree one and square \(-1\) are actual disjoint sections. Riemann–Roch gives effectivity since \(F(K_R-S)<0\); the sole degree-one horizontal component is a section, and the square forces its additional whole fibres to have coefficient zero. Blowing these sections down recovers the corresponding plane presentation. The birational changes of plane marking preserve the required simultaneous very-generality after the finite intersection of the very-general loci. The B15 fibration is constructed separately in each presentation, so a Weyl automorphism of \(X\) is unnecessary.

Here \(C>\mathrm{Id}/4,\ P_5>\mathrm{Id}\), and the identity has binary cost \(18/8\). Every rival capable of improving or tying satisfies \(\|G\|_{\rm Fr}^2<9\). Testing all entries \(-2,\ldots,2\) with determinant \(\pm1\) and this norm bound leaves 104 matrices. For columns \(\xi,\zeta\), \(8\) times the cost is \(5P_5[\xi]+4P_5[\zeta]-4P_5[\xi,\zeta]\). Its minimum is 18, attained by \(\pm\mathrm{Id}\) and \(\pm\left(\begin{smallmatrix}1&1\\0&-1\end{smallmatrix}\right)\). Consequently \(h_\omega(g_{G,w}x)\ge4(-11/5-\eta+18/8)=1/5-4\eta>0\). This check uses neither B21's residue census nor its independent degree-gap theorem.

For the ambient cone take mesh \(h=2^{-48}\) and the finite grid from B22 §4, with \(p,b,q\) and all sixteen Euclidean \(m_i\) entries in \([-5,5]\), and \(k\in[-6,6]\). Keep test (9) and the two strict numerical chamber and one-point capacity tests. Its witnesses have both \(\|w_i\|\le4\), a genuinely finite enumeration: in the integral or half-integral coset each coordinate belongs to \([-4,4]\) and one also tests the parity and norm. Each retained rational point has positive volume by (4) with its own actual curve of order \(c\). A rational numerical Cartier class of positive volume has an effective Cartier multiple. Together with \(z\) this proves the generated rational cone is contained in finite real sums of actual effective Cartier classes.

For coverage, use an actual old translation to bring each \(\theta_i\) into its closed E8 cell, where \(\|\theta_i\|\le1\), keeping \(P,I\) fixed. Since \(P_5\ge(11/8)\mathrm{Id}\) and the operator change is at most \(1/8\), \(P\ge(5/4)\mathrm{Id}\). Also \(R(P)^2<p+t\le41/8\), so a winning joint witness has \(\|w_i\|\le1+\sqrt{(41/8)/(5/4)}<4\). The marked endpoint has \(\|m_1\|\le50/16,\ \|m_2\|\le66/16\) and \(|k|<4\): use \(2K=p+t-L^2/t\) and \(0\le\|\theta\|_P^2\le p+2b+q\) in \(k=-K-\eta+\|\theta\|_P^2/2\). All grid vertices used in rounding thus lie inside the global bounds.

If each of the twenty entries changes by at most \(h'\le2h\), each vector change has norm at most \(\sqrt8 h'<3h'\). In the affine \(\ell_w\), the height costs \(h'\), the two vector terms at most \(24h'\), and the three binary terms together at most \(32h'\). This gives \(57h'\). Along the entire segment, \(|p|,|q|,|b|\le5,\ |k|,\|m_i\|\le6\). In the polynomial for the cube, the differential of \(6Dk\) costs at most \(6(6\cdot20+50)h'=1020h'\). That of the vector part costs \(3(4\cdot36+8\cdot5\cdot6\cdot3)h'=2592h'\). For the remaining term \(3(2b^3-2b^2(p+q)+p^2q+pq^2)\), the three partials before the outer factor are bounded by \(125,350,125\), giving \(1800h'\). Thus \(6000h'\) is sufficient. In particular
\[
 57(2h)<1/25000,\qquad (6000+171c^2)(2h)<c^3/2 .
\]
The centre's strict witness and its volume margin survive at all these neighbouring grid vertices, including a centre on a face of the input matrix box. The fixed positive weight margins survive as well. Every point of the closed sup ball of radius \(h/2\) about the marked lower endpoint lies in a mesh cell whose vertices are within \(3h/2\) of the centre. It is a convex combination of kept vertices. Adding the same nonnegative multiple of \(z\) to every point in this ball gives the ambient ball around each marked higher endpoint. Undoing the actual translation gives an open neighbourhood of every unmarked input in the union of actual translates. The neighbourhood is ambient in rank twenty; its coordinate radius is uniform in the stated compact marking. Further fixed genuine transports preserve the cone property. This is a constructive finite description; no enumeration of the enormous mesh is needed.

## 5. Full trace, the old-family degree and the chord cone

Use the actual \(U=p_1^*A+p_2^*A-\delta+z,\ V=p_2^*N\) from §4. On the B14/B15 projective small model they pull back the two rulings \(u,v\) of the quadric blown up at three points. The new map has smooth geometrically integral general genus-one fibre. The full-group trace minima of \(U,V\) are four and two. Their use here requires full-group lower bounds, so I checked the reasons. Small maps preserve the complete section ring and its connected Iitaka fibration, including the divisorial component valuations over the base. The primitive triple pencil has three fibres with three divisorial components each. A rank-zero old marking would give the old abelian surface pencil. In a rank-one nonbig old marking a single-factor pencil of positive old degree is a conic ruling, with eight split two-component fibres. A positive integral diagonal nonbig marking gives the sum of two conic pullbacks with two-dimensional image. These exclusions use the previously reviewed diagonal/rank-one classification in its stated integral scope. Any remaining positive integral mixed matrix in Gauss-reduced coordinates has both diagonal entries at least two. Reduction does not increase trace, which gives the lower bound four in every marking. For \(V\), trace zero again gives the old abelian pencil, and at trace one the old single-factor nef class would have fibre degree one; an isotropic conic ruling has fibre degree two by adjunction, and a big surface class has Iitaka dimension two. The displayed matrices attain the lower bounds. None of these comparisons uses the possible old minimum of the fifth del Pezzo plane. [B14 §5](round014.md) · [B15 §6](round015.md) · [Reviewed scope](../../../../archives/morrison-kawamata-cone/state/banana_triple_k3_and_elliptic_base_faces_boss3.md)

For \(x_0=U+V/2\) every full-group trace is therefore at least \(4+2/2=5\), and the identity realizes it. On the small fibration model \(x_0\) is the pullback of the big nef base class \(u+v/2\), of square one, with nonbig threefold pullback. Let \(r=E_5-E_6\) and \(y\) be its actual old translation by \((0,r)\). The trace covector is invariant under this translation on the whole space. For every \(\gamma\), \(\gamma y\) is another full-group translate of \(x_0\), so \(y\) has the same full minimum. The linear comparisons and convexity of \(E\cap\overline{\operatorname{Mov}}\) put the full chord \(x_t=(1-t)x_0+ty\) in that cone with the original trace minimizing at five.

Here \(u_0=\mu(A),v_0=\mu(N)\) have squared norms \(12,4\) and pairing \(6\). Both pair trivially with \(r\), of squared norm two. The centre coordinates are \(P=P_5,\ m=(u_0,u_0+v_0/2),\ k=2\). Indeed \(\delta\) has degree \(-1\) on \((O,O)\); the factor contributions from \(A,N\) there vanish. The translation changes \((m_1,m_2,k)\) by \((-r,-3r,3)\). Direct substitution now gives
\[
 I(x_t)=-12/5+3t(1-t),\quad x_t^3=-6+90t-90t^2 .
\]
The two old vector pairings with \(r\) are \(-2t,-6t\). On \(0<t\le1/25\) neither can be integral, and further actual old translations at this integral \(P\) change both vectors by lattice elements.

The six pairs \((E_i,E_j)\) for \(i,j\in\{1,2,3\}, i\ne j\) are distinct rational points on the generic square. The \(U\)- and \(V\)-degrees there are \(-1\) and \(0\); the sections' old vectors are orthogonal to \(r\), giving \(x_tC_{ij}=-1+3t\). Each coordinate direction has three distinct fibres occupied by two points each. For the sum direction the two orders of each pair give the same sum, and different unordered pairs have different sums by cancellation of the common entry in \(E(\mathbb C(t))\). At \(P_5\) the weights \((a_1,a_2,a_3)=(1,2,1)\) allow assignments \(1/3\) on the three first fibres and \(2/3\) on the three second fibres. Every centre receives one. Fibre capacities are \(3,2,3\), so each two-point fibre accepts \(2(1-3t)\), including the three sum fibres. All six full orders \(d_i=s_i=1-3t\) are consequently admissible *on the same blowup*. The joint estimate yields
\[
 x_t^3+6(1-3t)^3=36t+72t^2-162t^3>0
 \quad (0<t\le1/25).
\]

For the old-family minimum, the generic \(N\)-ruling K3 is the old base change along a degree-two ruling line; the modifications occur over special values. Its intersection rules are \((\pi^*D)(\pi^*D')=2DD'\), \(e\pi^*D=FD,\ \delta_K\pi^*D=ND,\ e\delta_K=1,\ \delta_K^2=-2\). The new fibre \(f_0=\pi^*A+2e-\delta_K\) has \(f_0e=2\), \(f_0\delta_K=4\). A second-factor line restricts to \((ND)e\) and \(z\) restricts to \(2e\). These give \(C_1,C_2\) from §4, \(FC_i=4,\ OC_1=2,\ OC_2=0\), and explicitly
\[
 h(x)=4k+6p+4q+2b-\langle m_1,\mu(C_1)\rangle-\langle m_2,\mu(C_2)\rangle .
\]
Thus \(h(x_0)=0,\ h(y)=12\): both slope vectors pair trivially with \(r\). Every named old-transported/re-marked curve covector is nonnegative on the effective \(x_0,y\), since its general curves cover its small model, and its values there are half-integers since \(2x_0,2y\) are Cartier.

If another such degree vanishes at \(x_0\), take its general complete fibre. A pseudo-isomorphism identifies open sets with complements of dimension at most one. These complements in the rival source cannot dominate its surface base, so the general complete fibre lies in the common open. It maps to a complete curve on the chosen model. A positive-dimensional image on the first base would have positive degree against \(u+v/2\) for the general member: write this big class as an ample class plus a finite effective real class, and choose the fibre through a general point lying outside the inverse image of the latter's support. Therefore the rival curve is in a fibre of the first fibration. At a general point that fibre is smooth and integral, and the complete curves agree with multiplicity one under the isomorphism. Hence their covectors coincide on the entire Cartier space. For a different covector its value at \(x_0\) is at least \(1/2\). It follows that its value on the chord is at least \((1-t)/2\), whereas the identified \(h(x_t)=12t\). The inequality \(12t\le(1-t)/2\) holds up to and including \(1/25\), with ties harmless. This proves the exact **B21 family** minimum \(d(x_t)=12t\). The trace comparison has full-group scope. The degree minimum here uses the specified B21 family with all its old words.

At \(t=1/100\), every actual old pair has \(x_t\)-degree at least \(-1\). Indeed on the original model the two generators of the \(U\)-pencil cut out precisely the inverse image of the negative scroll section in the triply marked secant construction. Above that section the three transverse roots are distinct, giving just the six curves described above. All other curves have nonnegative \(U\)-degree since a pencil member avoids their generic point. The original \(V\) is nef. These facts bound every \(\ell_w(x_0)\) below by \(-1\), and the old translation permutes this entire list, giving the same lower bound at \(y\) and then on the chord. For fixed \(d>0\) the correction \(3ds^2-2s^3\) on \([0,d]\) increases to \(d^3\). Any five allowed old-section corrections at this endpoint therefore have sum at most five, so even their largest possible test value is at most \(-109/1000\). The six simultaneous terms have positive test value \(183519/500000\). This concerns the specified cubic and section bounds, and gives no exact volume.

| Marked endpoint \(t\) | \(I\) | Named fibre minimum | Original cube | Six full gains plus cube | Uniform box order | Six buffered gains plus cube |
|---|---:|---:|---:|---:|---:|---:|
| \(1/100\) | \(-23703/10000\) | \(3/25\) | \(-5109/1000\) | \(183519/500000\) | \(19/20\) | \(7203/20000\) |
| \(1/25\) | \(-1428/625\) | \(12/25\) | \(-318/125\) | \(24138/15625\) | \(17/20\) | \(15309/10000\) |

Throughout the closed interval \(I\le-1428/625<-11/5-\eta\). “Below” compares the certified height ranges; disjointness of the generated effective cones is unnecessary. At each endpoint take the closed twenty-dimensional sup box of radius \(\rho=10^{-7}\) in the same rational basis. Throughout it assign \(a_1/3,a_2/3\) to each of the three first and second fibres, respectively. Each point receives at least \(1-4\rho/3\), and each two-point capacity is at least \(2-4\rho\), exceeding the prescribed single and double orders. At the centres \(d=97/100,22/25\) is strictly larger than the corresponding order even after deducting \(57\rho\). Each witness vector has norm below four, and throughout these boxes the coefficient range for the cubic derivative holds since at the centres \(\|m_1\|<4,\ \|m_2\|<5,\ k<3\). The buffered lower bound can lose at most \((6000+6\cdot3\cdot57)\rho\); the two table margins exceed this. Hence each endpoint box consists of big classes. Its rational vertices have effective Cartier multiples. Cone all the vertices of both boxes. For each point of the chord, add the same perturbation vector of sup norm at most \(\rho\) to *both* endpoints, then interpolate; this constructs the entire ambient box about that chord point inside the convex hull. This verifies the second finite actual-effective cone, including the interval endpoints.

## 6. Ruling, remaining obligation and evidence

| Challenge to the frozen argument | Ruling and consequence |
|---|---|
| Relative ampleness might fail at an old node, or after changing the two real old vectors (B22 lines 24–32). | Not real. The finite secant line is relatively ample, the three genuine root pullbacks are nef, and zero old matrix is numerically trivial on every old fibre curve. The diagonal computation recovers all signs. |
| Separate sections could overcount negative jets when they meet above a closed point (lines 43–69). | Not real. The shrunken blowup separates the joint generic jets. Two exact \(H^1\) surjections control their direct sum for every sufficiently divisible degree. |
| Unlisted curves, the continuous offset or a clipped vertex could invalidate the lattice or nef estimates (lines 71–122). | Not real. The remaining curves are covered by local intersection multiplicities. Both lattice cosets are treated for all offsets. The complete active-set enumeration checks the terminal rational bound. |
| Rounding or restriction to the height graph might lose an ambient direction (lines 126–141, 173). | Not real. Each of the twenty entries may vary independently within the stated margins. Mesh-cell convexity, the effective \(z\)-ray and chord interpolation give the required open neighbourhoods. |
| The six terms might be individual gains with incompatible witnesses, or the degree comparison might assume a full-orbit census (lines 145–173). | Not real. One six-point nef test supplies all jet orders at once. Old-family integrality and uniqueness on a big base give the degree. The full trace is controlled independently by \(U,V\). |
| Positive-degree lower-height real nonbig inputs might remain uncovered (lines 175–188). | Open, as claimed. Neither a complete cover nor a residual point follows from these sufficient tests. B21's separate floor remains an inherited candidate if cited there. |

More explicitly, restrict to the closed movable cone and original full-group minima with \(P\) in the box, and put \(\theta\) in the bounded marking by true translations. Any surviving nonbig point of *positive named degree* must have \(I<-K(P)-\eta\), avoid the chord's certified big neighbourhood and its applicable transports, and satisfy
\[
 x^3+\sum_i(3d_i s_i^2-2s_i^3)\le0
\]
for every admissible finite jet choice under (3), including every choice proved admissible by (5). On bounded marked \(P,I\), negative old pairs come from a finite set by \(\|\theta-w\|_P^2<-2I\) and the uniform positive least eigenvalue. One fixed covering-family degree \(h\ge0\) already bounds \(I\) below on compact \((P,\theta)\) by the completed square. If one also invokes B21 (13), its further necessary inequality is \(d(x)\ge\varepsilon_*>0\) *for the B21 family*. Dependence on that separate unreviewed degree-gap theorem remains explicit; the B22 bounds and both finite cones stand without it. A failed sufficient jet test leaves that class undecided. The present results neither exhibit a residual point nor establish its nonbigness. The actual lower-height classification and finite cover remain open.

The ambient cones have generators in the actual effective Cartier cone \(E\); the assertions do not require every generator to lie in the movable cone. Ordinary faithful domains and unmarked minimal-model and contraction finiteness still require their own closing argument even on this example. The arbitrary-dimensional absolute and relative nef and movable conjectures, unmarked finiteness, the effective-versus-rational-hull issue, and the general non-\(\mathbb Q\)-factorial representation bridge keep the scopes in the mission and the two formulation files. [Mission](../../../../archives/morrison-kawamata-cone/state/mission_original.md) · [Definitions](../../../../archives/morrison-kawamata-cone/state/definitions.md) · [Precision](../../../../archives/morrison-kawamata-cone/state/formulation_precision.md)

**Reproducibility.** Both frozen author checkers were read in their bearing arithmetic scope and replayed to their pinned stdout, including B22's 1,668 bytes. The independent B23 checker uses Python 3 and SymPy over exact integers/rationals. It verifies the cubic and asymptotic coefficients symbolically, reconstructs the marked E8 isometry and highest root from 240 explicit roots, checks all 45 active systems in the clipped simplex, checks all 104 eligible central binary matrices, and evaluates the mesh margins and chord directly from the surface intersection matrix. The code and its deterministic stdout certificate are linked below. No arithmetic checkpoint establishes a morphism, ampleness or a cohomological surjection. [Independent exact program](round023-review-check.py) · [Independent certificate](round023-review-certificate.json)

The independent program has 8,021 bytes, SHA-256 198c82eddaa8341b489f755b9813b77eb5c564d587c04d921a576522d66e8307. Its exact stdout has 2,329 bytes, SHA-256 df10a16da770cda1478172baa3de3323eaefe18a1bfa8ce2b77882a02464813b. The incoming informed-b journal was checked at 86,991 bytes, SHA-256 9914cdb251db0005f76b492e8c031fee5ad792df266f9b76d9344a1fb1aec859.

### Frozen input inventory

The paths below are unambiguous within the freeze's content references. All SHA-256 values are raw file digests. The packet hashes are raw byte digests, distinct from their semantic packet pins.

| Frozen file | Bytes | SHA-256 |
|---|---:|---|
| B22 manuscript (immutable artifact note) | 38224 | 8ee88837c772a102699e5fb73036e4a24c5917baed91911bc9bf55f996d16bf8 |
| banana_triple_k3_and_elliptic_base_faces_boss3.md | 138352 | 810131235a853f026c08211e70369d5eab19294ceb054843f20407c7ab7c3cb1 |
| definitions.md | 3900 | 3728e0bb32149dcf7022275a00ff2606f238c2dd5c84a79def5e596ae3a7b299 |
| formulation_precision.md | 1771 | e2c46e5b098ade7c41f9c25a73c75556ec57fd634d7da86f4e39354071a53953 |
| mission_original.md | 3273 | f1aa7ca43bcff65f02bd5f0e99c78278f6b5720cbec4d56e9c182e51444da16c |
| round009.md | 63287 | d84d3f15a96ff195286d5871c94272fa67fe012f7bd64c39cbebf581bc949d43 |
| round014.md | 63652 | 35132b84fd19db6023dad596615bc308e77ad926f6f26cfe61b2e78900660aba |
| round015.md | 60150 | cd1da5edd59b198796329a30fda748ed427234f9ca486184d1fe2fc076907ce8 |
| round016-review-k3-and-elliptic-base-covers.md | 76129 | 8b5fc29c81d98ccf729619e6520942d08667d0879cd3cd712840c297a4255309 |
| round021.md | 39075 | deeb75b8acfee13a037cf9cb02e80b4967f08451ca5bf0e8d7e3fb243576b03c |
| round021_certificate.json | 4827 | 9f6e303fa4b1c057333884b6dbef822fc07d2f7093e2a827c199c09f2756044e |
| round021_verify.py | 6682 | 2f0b71428596edfddb106e13b8b35ad3d78edac72fa6454dd4a85d1ef53bc1cf |
| round022_certificate.json | 1668 | f34eeb2ed61e5990abb6380bf9bcf4ca8e7cd0b4fd752c650a83941c24c9e565 |
| round022_verify.py | 7744 | 468ccb8217327243ebd84693bf7e0ea64a32ce95745526cfbd7e0cfa12871ff6 |
| B22 artifact wrapper | 4448 | a3d7df2c978c93970701b17f2b324169297df533e08b2bb0dbe49cc7dfea8d25 |
| spec.json | 1812 | 01d2e046af41ca8825b59df8dc936418844c9fb40098acc1930bc7abf8bafae5 |
| packet-full.json | 11484 | 7c5757d1889e3987fa42da25d2bcdf5d82b56b631f90c0b9b884e18e4cc73680 |
| packet-obstacle.json | 10875 | 4154d955f2d9199181ab9b47af71d64bfbf1d8da17101a56a5587d0a28c6eb16 |

# The trace-five elliptic fibre degrees, their 15,120 base slices and a uniform gap for nonbig full minima

**Boss3 informed-b, actual round 021. Author candidate awaiting independent review.** On the fixed very general complex diagonal banana threefold, take every geometrically re-marked degree-five del Pezzo fibration of B15 and every preliminary old integral translation and binary change of basis. Write \(d(x)\) for the least of their actual elliptic fibre degrees. At the old matrix \(P_5=(\begin{smallmatrix}2&1\\1&3\end{smallmatrix})\), both old Mordell–Weil vectors and the old fibre height vary independently over the reals. Modulo the actual old translations, the whole locus \(d=0\) in the closed movable cone consists of **15,120 disjoint closed three-cubes**. Every cube pulls back from a big nef class on its base, including its boundary. For original full-group trace minima there is a uniform gap. In an explicit neighbourhood of binary matrices, any nonbig closed-movable input has either \(d=0\) or \(d\ge\varepsilon_*>0\). At \(P_5\) the sharp accumulation range of \(\operatorname{vol}(x)/d(x)\) as positive \(d(x)\) tends to zero on the full minima is \([3,21/4]\). These results leave open a region of uniformly positive degree. The original arbitrary-dimensional absolute and relative A+B+C problem is open. [Mission](../../../../archives/morrison-kawamata-cone/state/mission_original.md) · [Definitions](../../../../archives/morrison-kawamata-cone/state/definitions.md) · [Domain conventions](../../../../archives/morrison-kawamata-cone/state/formulation_precision.md)

## 1. The actual degree and its old transforms

Work over \(\mathbf C\). Let \(R\) be the blowup of the nine simple base points of a very general cubic pencil. Use \(H,E_1,\ldots,E_9\) for its plane line and exceptional curves, \(F=3H-\sum E_i,\ O=E_9\), and \(\Lambda=(F,O)^\perp\) with inner product \(\langle r,s\rangle=-rs\). This is the positive \(E_8\) lattice. The old fibres are integral. The threefold is the smooth projective small resolution \(X=\mathrm{Bl}_{\Delta}(R\times_{\mathbf P^1}R)\), with projections \(p_i\), strict diagonal \(\delta\), and old fibre \(z=p_1^*F=p_2^*F\). All twenty real numerical coordinates are retained. Let \(E\) be finite nonnegative real sums of actual effective Cartier classes, \(\bar E\) its closure, and \(\mathcal M=\overline{\mathrm{Mov}}(X)\). Write \(\Psi\) for the faithful numerical image of the actual absolute pseudo-automorphisms. Small smooth markings preserve these cones and section spaces. The old group \(J=\Lambda^2\rtimes{\rm GL}_2(\mathbf Z)\) over the identity embeds in \(\Psi\).

Put \(\mu(L)=L-(FL)O-(FL+LO)F\). Write \(P=(\begin{smallmatrix}p&b\\b&q\end{smallmatrix})\), \(m=(m_1,m_2)\in\Lambda_{\mathbf R}^2\), \(k\in\mathbf R\). The class is
\[
 x=p_1^*((p+b)O+m_1)+p_2^*((q+b)O+m_2)-b\delta+(k+p+q+b)z .
\]
The actual old pullback \(g=g_{G,w}\), with integral binary matrix \(G\) of determinant \(\pm1\) and \(w\in\Lambda^2\), changes these coordinates to
\[
 (G^tPG,\ G^t(m-Pw),\ k-\langle m,w\rangle+\langle w,Pw\rangle/2).
 \tag{1}
\]
In this formula and below the inner product on a pair is the sum of the two products. The old generic abelian axes give \(a(x)=p+q\ge0\) on \(\bar E\). An **original full minimum** in this manuscript is any \(x\in\mathcal M\) satisfying \(a(\gamma x)\ge a(x)\) for every \(\gamma\in\Psi\). A closed limit of the original full-minimum interiors satisfies these comparisons. Old translations preserve them since they preserve \(a\). No minimum attainment assumption for an arbitrary closed-movable ray is required. [Full old action on generators, B9 §6, (17)–(19)](round009.md) · [Reviewed threefold and actual group](../../../../archives/morrison-kawamata-cone/state/banana_triple_k3_and_elliptic_base_faces_boss3.md)

Set \(A=E_1+E_2+E_3,\ N=H-E_4,\ U=p_1^*A+p_2^*A-\delta+z,\ V=p_2^*N,\ W_i=p_2^*E_i\ (1\le i\le3)\). The B15 construction makes these the pullbacks of \(u,v,w_1,w_2,w_3\) under a flat genus-one fibration \(f:X'\to B=\mathrm{Bl}_3(\mathbf P^1\times\mathbf P^1)\) after the two projective small modifications. Its generic curve is geometrically integral with a section. In the K3 over a generic \(N\)-ruling, write \(\pi\) for the first projection, \(e\) for the old elliptic fibre and \(\delta_K\) for the diagonal section. The new fibre is \(\pi^*A+2e-\delta_K\), with \(e\delta_K=1,\delta_K^2=-2\). Its degrees on first-factor lines are intersection with \(C_1=2A+2F-N\), by \((\pi^*D)(\pi^*L)=2DL,\ e\pi^*L=FL,\ \delta_K\pi^*L=NL\). A second-factor line restricts to \((NL)e\), so its degrees are intersection with \(C_2=2N\). The new fibre has degrees \(2\) on \(e\), \(4\) on \(\delta_K\) since \(AN=0\), and \(4\) on \(z\). Thus \(h=h_f\), the degree of this actual fibre, is nonnegative on \(\bar E\). This remains true after any actual small pullback. [Reviewed generic K3 and field fibre, B15 §§3–5](../../../../archives/morrison-kawamata-cone/state/banana_triple_k3_and_elliptic_base_faces_boss3.md)

Use the common finite surface Weyl group \(\mathscr W\) generated by permutations of \(E_1,\ldots,E_8\) and reflection in \(H-E_1-E_2-E_3\). For each of its elements, rebuild \(f\) on the corresponding plane presentation of this same \(R\). Indeed its nine exceptional classes have degree one and square minus one, hence are actual sections. Riemann–Roch first gives effectivity, since \(K_R\) minus such a class has negative fibre degree. The effective curve has a single section plus integral old fibres, and its square forces the vertical coefficient to vanish. The nine sections are disjoint by intersection. Contracting them gives a smooth rational surface of Picard number one, hence the plane, with the transformed \(H\) as its line by old fibre degree. Point permutations and elementary quadratic changes act birationally on the open marked-pencil parameter space, with inverse changes of marking. Avoiding the finite union of the countable very-generality exceptions gives B15's field, flatness and component conclusions in all these presentations simultaneously. We use these separately constructed morphisms on small models of \(X\). The finite surface group is used to label their classes. [Geometric re-marking argument, B17 §5](round017.md) · [Reviewed actual fibration and component hypotheses](../../../../archives/morrison-kawamata-cone/state/banana_triple_k3_and_elliptic_base_faces_boss3.md)

For \(P>0\) write \(\theta=P^{-1}m,\ I=k-\langle m,\theta\rangle/2,\ \|t\|_P^2=\langle t,Pt\rangle\). Define
\[
 s=(\mu(C_1)/4,\mu(C_2)/4),\qquad
 C=\begin{pmatrix}5/8&-1/4\\-1/4&1/2\end{pmatrix}.
\]
For each of the honest re-markings use \(s_\omega=\omega s\) componentwise. Then
\[
 \frac{h_\omega(g_{G,w}x)}4=
 I+\operatorname{tr}(CG^tPG)+\tfrac12\|\theta-w-Gs_\omega\|_P^2.       \tag{2}
\]
To verify, \(FC_1=FC_2=4,\ OC_1=2,\ OC_2=0\). Substitution in the absolute class above gives \(h/4=k+3p/2+q+b/2-\langle m,s\rangle\). The Gram entries of \(s\) are \(7/4,1,1\) in the order \(11,12,22\). Subtracting \(\|s\|_P^2/2\) from \(3p/2+q+b/2\) leaves \(\operatorname{tr}(CP)\). Now (1) gives (2), including its old section-pair height. Both \(I\) and the degree sum in (2) account for the change in \(k\) under a true translation.

Define \(d(x)=\min_{\omega,G,w}h_\omega(g_{G,w}x)\). Below we prove attainment and uniform finiteness where it is used. Translations in this formula are integral in both old factors. The function is \(J\)-invariant on \(P>0\). Only this specified family of actual fibrations is included in \(d\).

## 2. Twelve binary residues and a finite test on the joint torus

Let \(v_\omega=\omega\mu(C_1)\bmod 4\Lambda\). Since \(2s_1+s_2=\mu(A)\) and \(2s_2=\mu(N)\in\Lambda\), one has \(s_2\equiv2s_1\bmod\Lambda\). Thus modulo \(\Lambda^2\) the pair \(Gs_\omega\) is \((\ell_1v_\omega/4,\ell_2v_\omega/4)\), where \(\ell=G(1,2)^t\bmod4\) has an odd entry. For a fixed \(\ell\), the centres \(w+Gs_\omega\) are exactly this coset. Matching one centre under two integral matrices uses an integral change of \(w\). Write \(c_\ell(P)\) for the least \(\operatorname{tr}(CG^tPG)\) in that congruence class. Therefore
\[
 \frac{d(x)}4= I+
 \min_{\ell,v}\left\{c_\ell(P)+\tfrac12
 \operatorname{dist}_P\!\left(\theta,(\ell_1v/4,\ell_2v/4)+\Lambda^2\right)^2\right\},     \tag{3}
\]
where \(v\) belongs to the single reconstructed finite orbit. The representative of \(v\bmod4\) in the distance is immaterial. The minimum for a coset distance is attained because the lattice is discrete and \(P\) is positive definite.

At \(P_5\) the exact binary costs are as follows. A sign on \(\ell\) changes the displayed representative \(G\) to \(-G\).

| \(\ell\) up to common sign | \(8c_\ell(P_5)\) | One attaining \(G\), given by rows |
|---|---:|---|
| \((1,2)\) | 18 | \((1,0),(0,1)\) |
| \((1,1)\) | 19 | \((1,0),(-1,-1)\) |
| \((2,1)\) | 19 | \((0,1),(1,0)\) |
| \((0,1)\) | 31 | \((-2,-1),(1,0)\) |
| \((1,3)\) | 31 | \((1,0),(1,1)\) |
| \((1,0)\) | 42 | \((1,0),(-2,-1)\) |

For the complete enumeration \(C>\tfrac14{\rm Id}\) and \(P_5>{\rm Id}\), by their two principal minors. Hence \(\operatorname{tr}(CG^tP_5G)>\|G\|_{\rm Fr}^2/4\). The displayed upper bound \(42/8\) forces \(\|G\|_{\rm Fr}^2<21\) for every potential improvement or tie. The verifier checks the determinant, residue and integer \(5p'+4q'-4b'\) over all entries from \(-4\) to \(4\). There are exactly two minimizing matrices in each signed residue. The twelve costs suffice even when the height \(k\) is arbitrary. [Exact calculation](round021_verify.py) · [Binary representatives and ties](round021_certificate.json)

In root labels \(\langle v,r_i\rangle\) ordered by \(r_0=H-E_1-E_2-E_3\) and \(r_i=E_i-E_{i+1}\) for \(1\le i\le7\), the unreduced seed is \((-5,0,0,1,1,0,0,0)\). A simple reflection subtracts label \(i\) times row \(i\) of the Cartan matrix. Starting at this seed modulo four, the exhaustive finite orbit has **15,120** residues. They have exact order four, are closed under sign, and reduce to 135 nonzero isotropic parities, with exactly 112 preimages per parity inside the orbit. The checker performs breadth-first closure by all eight generators in \((\mathbf Z/4)^8\). Unimodularity makes the labels complete lattice coordinates. It also compares the parity image with the independent norm test over the entire \(2^8\) cube. Two pair-centre cosets \((\ell_1v,\ell_2v)\) coincide only under the simultaneous sign redundancy: a primitive \(\ell\) implies its two entries generate the order-four group \(\langle v\rangle\), whose generators are \(v,-v\).

There are explicit bounds on actual minimizers, and uniform local bounds as \(P\) varies in a compact positive-definite set. Reduce each \(\theta_i\) to its closed old Voronoi cell by an actual integral translation. Here \(\|\theta_i\|\le1\). To see the radius bound, reflect a point of that cell into the dominant chamber. Its pairing with the highest root is at most one by the nearest-point inequality. The resulting simplex has vertices zero and the fundamental weights divided by the highest-root marks. The largest squared length of these vertices is one, checked from the inverse Cartan matrix. At \(P_5\), round the second lattice variable first, then the first using
\[
 \|v\|_{P_5}^2=2\|v_1+v_2/2\|^2+5\|v_2\|^2/2 .
\]
For the identity binary matrix the squared residual is at most \(9/2\). Hence the value of the braces in (3) for a winner is at most \(18/8+9/4=9/2\). For every actual minimizing \(G,w\), (2) gives \(\|G\|_{\rm Fr}^2<18\), \(\|\theta-w-Gs_\omega\|\le3\), and \(\|w_i\|<12\) since \(\|s_\omega\|^2=11/4\). These bounds hold irrespective of \(I\). All the resulting degree tests are affine in the original coordinates at fixed \(P\).

More generally, on a compact set of positive \(P\), the positive lower eigenvalues of \(C,P\) bound \(\|G\|_{\rm Fr}^2\) by a constant times \(\operatorname{tr}(CG^tPG)\). The identity candidate and coordinate rounding give a uniform upper bound on \(d/4-I\). This proves uniform finiteness of minimizing \(G,w\) after the same compact translation marking. For classes in \(\bar E\), (2) at the identity, \(w=0\), and nonnegativity give a uniform lower bound for \(I\) on this marking. For *every* degree at most a fixed upper bound, (2) then bounds \(G,w\) as well. When at least one degree is at most one, \(I\le1/4\), so also \(m,k\) are bounded. Thus the corresponding subset of the marked closed movable cone is compact for closed bounded positive ranges of \(P\), with the closed condition \(d\le1\). A locally finite minimum of these actual linear forms is continuous. This covers varying old words, not only sequences with a predetermined preliminary map.

For comparison with the B20 conic polyhedron at \(P_5\), its first-column inequalities already imply \(I\ge-13/4\). In the notation \(r=m_1,\ t=(2m_2-m_1)/5\), choose \(v'\) nearest \(t\), and \(z'\) nearest \(r\) in \(v'+\alpha+2\Lambda\) for a fixed norm-four conic residue \(\alpha\). Their distances are at most \(1,2\). The actual first-column test is \(I\ge-1-(\|r-z'\|^2+5\|t-v'\|^2)/4\). Consequently all \(31/8\) and \(42/8\) types have degree at least \(5/2\) throughout that larger polyhedron. To decide \(d\le1\) there, only the first three unsigned rows are needed. This claim uses necessary conic inequalities, with no converse assumption on effectivity. [B20 §1](round020.md)

## 3. All zero-degree slices in a box of binary matrices

Use the closed box
\[
 \mathcal P=\{|p-2|\le 1/16,\quad |b-1|\le1/16,\quad |q-3|\le1/16\}.    \tag{4}
\]
This is a normalization at the scale of \(P_5\). Define \(d_0=p/2,\ t=q-p\). For \(P\in\mathcal P\), the locus \(d=0\) on \(\mathcal M\) is empty unless \(p=2b\). If \(p=2b\), it is the union, under the actual old translation subgroup, of the following marked base polytope in each reconstructed plane:
\[
 \begin{split}
 D(c)&=d_0u+e v-\sum_{i=1}^3 c_iw_i,\qquad e=(t+\sum_i c_i)/2,\\
 0&\le c_i\le d_0,\qquad c_i\le e,\qquad \sum_i c_i\le d_0+e .
 \end{split}                                                          \tag{5}
\]
In the count modulo \(\Lambda^2\) stated below, binary stabilizers supply no further missing slices.

Indeed if \(h_\omega(gx)=0\), the *closed-movable* degree-zero face theorem gives \(gx=f_\omega^*D\) for a real nef \(D\) on its base. This theorem uses all fourteen vertical directions, including the nine split-prime differences: the five field directions vanish, and on a general ample surface slice the component intersection kernels force a signed vertical class to be a base pullback. Movable intersection tests over each base curve then give nefness. The conclusion applies before any effective presentation of \(x\). Conversely the ten base-nef generators are free. Their pullbacks, and every positive real combination, are actually effective and closed movable. Write \(D=\lambda u+e v-\sum c_iw_i\). The ten \((-1)\)-curves give precisely \(0\le c_i\le\lambda,\ c_i\le e,\ \sum c_i\le\lambda+e\). Its binary matrix is
\[
        (p',b',q')=(2\lambda,\lambda,2\lambda+2e-\sum c_i).             \tag{6}
\]
The inequality \(2e-\sum c_i\ge\max(-e,e-\lambda)\ge-\lambda/2\) gives \(q'\ge3p'/4\) and therefore \(p'\le\sqrt{2\det P}\). [Reviewed B15 §§5,6,8 and the exact six-premise implication](../../../../map/edges/mkc-ultimate-boss1-20261129/mkc-geometry-elliptic-model-and-k3-endpoints-to-real-base-face.json)

Let \(\xi,\zeta\in\mathbf Z^2\) be the two columns of \(G\). In (4) we have \(\|P-P_5\|_{\rm op}\le1/8,\ P\ge(5/4){\rm Id}\) since \(P_5\ge(11/8){\rm Id}\), and \(\det P\le87/16<11/2\). Therefore \(p'=\xi^tP\xi<10/3\) and \(\|\xi\|^2\le2\). The minimum \(P_5\)-norm squared on nonzero integral columns is two, so \(p'\ge7/4\). By (6), \(q'=\det(P)/p'+p'/4<22/7+5/6<4\). Hence \(\|\zeta\|^2<16/5\). An integral binary column cannot have squared Euclidean length three, so \(\|\zeta\|^2\le2\). Now
\[
 \big|\xi^tP_5(\xi-2\zeta)\big|
 =\big|\xi^t(P_5-P)(\xi-2\zeta)\big|\le3/4<1 .
\]
This integer vanishes. Also \(\xi^tP_5\xi<10/3+1/4<4\), and is even by the vanishing. The only \(P_5\)-length-two columns are \(\pm(1,0)^t\), by \(2(x+y/2)^2+5y^2/2\). Enforcing the determinant and \(2\xi^tP_5\zeta=2\) now gives exactly
\[
        G=\pm{\rm Id},\qquad G=\pm\begin{pmatrix}1&1\\0&-1\end{pmatrix}.    \tag{7}
\]
For these words \(p'=2b'\) is equivalent to \(p=2b\), and when it holds \(G^tPG=P\). Formula (6) gives (5) with \(\lambda=d_0\). Each of (7) also satisfies \(GCG^t=C\) and sends \((1,2)^t\bmod4\) to one of its two signs. Both signs of the surface residue occur among the geometric re-markings. Thus all their degree covectors already come from the identity binary word in a re-marking after an actual integral translation. Equations (2) and (3) justify this on the *whole* absolute space: match the exact centre by an integral \(w\) and use \(GCG^t=C\).

Every class of (5) is base-big, with an explicit margin:
\[
 D(c)^2=d_0t+\sum_i c_i(d_0-c_i)\ge(31/32)(7/8)=217/256.                \tag{8}
\]
In particular a zero point never degenerates to a K3 conic edge anywhere in the closed box, including its boundary. At \(P_5\) the inequalities are equivalent exactly to \(0\le c_i\le1\). Indeed \(c_i-\sum_{j\ne i}c_j\le1\) and \(\sum_i c_i\le3\) then give the two other bounds after substituting \(e\). On this cube \(1\le D^2=1+\sum_i c_i(1-c_i)\le7/4\). All these pullbacks are nonbig on the threefold since their cube on \(X'\) vanishes. The parametrization is injective by surjectivity of \(f_\omega\) and independence of the five base classes. In the whole box with \(p=2b\), (5) is compact, has nonempty interior in its three parameters by choosing small positive \(c_i\), and consists entirely of base-big points.

**Counting without identifying geometric fibrations by a Weyl symmetry.** For identity binary words a given \(v\bmod4\) specifies the centre coset \((v/4,2v/4)+\Lambda^2\). Two reconstructed morphisms with this coset have equal fibre covectors on the whole absolute space after translating to the same actual centre, by (2). Their degree-zero parts in \(\mathcal M\) therefore coincide, by the geometric face theorem in each marking. Conversely suppose two of these pulled-back field degrees vanish at the same \(x\), given by (5) in the first marking. A general smooth fibre of the second fibration avoids the indeterminacy loci of the small identification between the two models. Indeed each excluded locus in its source is a finite union of curves and points and cannot dominate the second base surface. Its complete curve image on the first model thus has degree zero on \(f^*D\). Write the big base class numerically as an ample real class plus an actual effective real class by the big-cone characterization. If the curve had positive-dimensional image on the first base, for general fibres this image would meet the ample class positively and have nonnegative intersection with the effective part. It cannot be contained in the latter's fixed proper support for a general member of a covering family. This contradicts degree zero. Thus the second general fibre maps to a point of the first base. Through a general point of the threefold the first fibre is smooth and irreducible, so the two complete general fibre curves agree, with multiplicity one. Their numerical covectors on all divisors coincide. In particular at the same \(P\) their slopes in \(m\) in (2) coincide, forcing the same exact centre in \(\Lambda_{\mathbf R}^2\). Distinct centres cannot have intersecting zero slices. This argument applies at the entire boundary of (5) because (8) is strictly positive there.

The quotient of the fixed-\(P\) space by old translations is a joint sixteen-dimensional torus in \(\theta\), together with the invariant coordinate \(I\). Copies of one slice whose centres differ by a nonzero lattice vector are disjoint in the absolute marked space by the preceding argument, and precisely those lattice shifts are identified in the quotient. The continuous image of one closed polytope there is an embedded copy since it is compact and the quotient is Hausdorff. There are exactly 15,120 distinct such slices, one for each \(v\), for every \(P\) on \(p=2b\) in (4). This count is under the old **translation** subgroup, with no quotient by the full \(\Psi\).

At \(P_5\) the first old vector on a cube is \(\mu(A)\) in its own presentation, hence integral, and stays so after the eligible changes in (7) and old translations. The apparent mixing in (7) does not change this statement since the first column is \(\pm(1,0)^t\). The second old vector is \(\mu(A)+\mu(L)\), \(L=eN-\sum c_iE_i\), with \(FL=1, OL=0\). Therefore \(\mu(L)\) is integral exactly when \(L=O+\mu(L)+F\) is integral. Its coordinates \(eH-eE_4-\sum c_iE_i\) force all \(e,c_i\) integral. There are four such cube corners, with one or three entries equal to one. This recovers \(4\cdot15,120=60,480\) integral slots on these faces by the direct geometric degree calculation. The additional B18/B19 conclusion that all integral-first nonbig movable points lie there has its original candidate status. The present zero-classification uses no all-order section counts or rational-density interpolation. [Earlier integral and continuous comparisons](round019.md)

## 4. The full-minimum comparisons bind the five field slopes

On each marked \(X'\) use the actual degree-one origin on the generic elliptic curve over \(\mathbf C(B)\), and let \(M\simeq\mathbf Z^5\) be its rational Jacobian lattice. The quotient of the *absolute* Cartier space by the fourteen-dimensional span \(W\) of vertical primes is \((h,m_f)\in\mathbf R\oplus M_{\mathbf R}\). The full relative Cartier space has dimension fifteen. Nine vertical prime classes supplement the five base pullbacks inside \(W\). Use the actual doubled translations \(T_\gamma\), \(\gamma\in2M\). They fix \(W\) pointwise and act on all twenty coordinates by
\[
 T_\gamma y-y=h(y)L(\gamma)+\mathsf B(m_f(y),\gamma)
                         +\tfrac12h(y)\mathsf B(\gamma,\gamma),           \tag{9}
\]
where \(L\) is linear with values in the absolute space, \(\mathsf B\) is symmetric bilinear with values in \(W\), and \(Q=a\mathsf B\) is positive definite. The fixed split primes, the genuine field sections, and positivity on the generic K3 are necessary geometric inputs of this statement. [Reviewed B15 §§4,5,7 and B16 §§6,8](../../../../archives/morrison-kawamata-cone/state/banana_triple_k3_and_elliptic_base_faces_boss3.md) · [Independent ruling](round016-review-k3-and-elliptic-base-covers.md)

For \(y=gx\), \(g=g_{G,w}\) old, put \(a_g=a\circ g^{-1}\). Only \(G\) enters this covector, since the inverse translation preserves trace. For all real \(\gamma\), \(P(\mathsf B(\gamma,\gamma))\) is positive semidefinite. For lattice \(\gamma\) this follows by taking \(2T_{n\gamma}H_0/(n^2h(H_0))\) for an ample total-space line \(H_0\) and using (9) in all coordinates. The limit lies in \(\mathcal M\), where old degrees in every integral axis are nonnegative. Homogeneity, rational density and continuity finish the assertion. Consequently, as real quadratic forms,
\[
 Q_g=a_g\mathsf B\ \succeq\lambda_{\min}(G^{-1}G^{-t})Q>0.              \tag{10}
\]
Indeed for an old positive semidefinite matrix \(P'\), \(a_g(P')=\operatorname{tr}(P'G^{-1}G^{-t})\). This old-word estimate uses no height claim about the fifth del Pezzo plane.

Let \(\gamma_1,\ldots,\gamma_5\) be a basis of \(2M\). Conjugating \(T_{\pm\gamma_j}\) back by the actual \(g\), the full minimum gives
\[
 \left|Q_g(m_f(y),\gamma_j)+h(y)\,a_g L(\gamma_j)\right|
 \le \tfrac12 h(y)Q_g(\gamma_j,\gamma_j).                               \tag{11}
\]
This compares to the original trace \(a(x)\), including when neither the marked trace nor \(g\) minimizes anything. By (10) the five linear forms on \(m_f\) are independent. Thus \(\|m_f(y)\|\le K h(y)\), with any fixed norm on the five-space. For the finitely many possible small-degree \(G\)'s on (4) after translation normalization, and the finite geometric re-markings, a common finite \(K\) works. It is independent of \(w\). No unjustified uniformity in arbitrary non-old preliminary words enters (10)–(11). The nine split-prime coordinates need not individually be \(O(h)\).

## 5. First-order volume with all vertical directions present

Here is the geometric local assertion giving the gap. On one of the marked models, let \(s_0=f^*D\) for a real big nef class on the base and \(y_n\to s_0\) in the **absolute twenty-space**. Assume \(h_n=h(y_n)>0,\ h_n\to0,\ \|m_f(y_n)\|\le K h_n\). Then
\[
                \lim_{n\to\infty}\frac{\operatorname{vol}(y_n)}{h_n}
                                      =3D^2 .                            \tag{12}
\]
In particular the \(y_n\) are big and actually effective for all large \(n\). They need not have an effective presentation in the assumptions.

First recall why \(s_0\) lies in the relative interior of \(E\cap W\) inside \(W\). Choose a basis of vertical primes. For each \(J\) in it an ample base divisor \(A_J\) may be chosen sufficiently large and containing the image curve to give \(f^*A_J-J\) effective. Then \(D-\eta A_J\) is big on the surface for small \(\eta>0\), with an actual real effective presentation. This follows from a rational simplex of big classes, or the ample-plus-effective description of a big real class. Adding \(\eta(f^*A_J-J)\) gives \(s_0-\eta J\in E\), and \(s_0+\eta J\in E\) as well. The finite convex hull of these signed shifts contains a relative neighbourhood of \(s_0\) in all \(W\). The same holds at any positive multiple of \(s_0\). This is where the original fourteen-dimensional vertical space, including the nine component directions, is needed. [B15 §8, signed vertical construction](../../../../archives/morrison-kawamata-cone/state/banana_triple_k3_and_elliptic_base_faces_boss3.md)

For any fixed \(R>0\), quotients with \(h>0,\ \|m_f\|\le Rh\) admit positive combinations of finitely many actual effective lifts of norm in total \(O_R(h)\). Enclose the slope ball in a rational coordinate box. Lift the rays through its finitely many vertices to rational absolute Cartier classes of positive degree, and take integral multiples. The generic curve has genus one, so Riemann–Roch gives a section of every such positive-degree line over the actual field. The coherent direct image has positive rank. A sufficiently ample base twist gives a global section without altering the quotient. Each chosen lift is therefore an actual effective Cartier class. The sum of weighted degrees is \(h\), so its norm is bounded by \(h\) times the maximum norm-to-degree ratio of the lifts. Every \(z_n\to\delta_0 s_0\), \(\delta_0>0\), whose small positive degrees and field slopes satisfy this bound lies in \(E\) eventually: subtract the positive lifts, and the residual belongs to \(W\) and tends to its interior point \(\delta_0 s_0\).

Take \(H'\) ample Cartier on \(X'\) and \(\bar H=H'/h(H')\). Fix \(0<\eta<1\). Each of
\[
 y_n-(1-\eta)(s_0+h_n\bar H),\qquad
 (1+\eta)(s_0+h_n\bar H)-y_n
\]
has degree \(\eta h_n\), slope bounded by a constant depending on \(\eta,K,\bar H\), and tends to \(\eta s_0\). The preceding argument places **both** differences in actual \(E\) eventually. Volume is monotone under addition of actual real effective divisors. For rational classes this follows by multiplication by a nonzero section, and real numerical continuity gives the assertion for finite real combinations. It is unchanged on a small marking by equality of rational section spaces and continuity. Since \(s_0+h_n\bar H\) is ample as a real class on \(X'\), its volume is its cube by asymptotic Riemann–Roch and continuity. Here \(s_0^3=0\) and \(s_0^2\bar H=D^2\) by the projection formula. The lower and upper volume ratios are therefore asymptotic to \((1-\eta)^3\,3D^2\) and \((1+\eta)^3\,3D^2\). Taking first the sequence limits and then \(\eta\to0\) proves (12). The lower comparison also supplies a big, actually effective summand. The vertical perturbations in \(y_n\) can decay arbitrarily slowly relative to \(h_n\). No first-order expansion in ambient norm, matrix approximation for the volume, or assumption of a finite expression at the original limit is used. [Küronya–Lozovanu–Maclean, introduction, real numerical volume and continuity](https://arxiv.org/pdf/1008.3986)

## 6. The uniform floor and its sharp asymptotic at the central matrix

There exists \(\varepsilon_*>0\), common to the fixed threefold, the entire box (4), the specified reconstructed fibrations and **all** their old \(G,w\), such that
\[
 x\in\mathcal M,\ P(x)\in\mathcal P,\ x\text{ an original full minimum},
 \quad 0<d(x)<\varepsilon_*
 \quad\Longrightarrow\quad x\text{ is big}.                             \tag{13}
\]
Thus on nonbig full-minimum closed-movable inputs \(d=0\) is exactly the part described in (5), or else every one of these actual fibre degrees is at least \(\varepsilon_*\). Within that sentence, (5) is intersected with the original full-minimum condition when \(P\) varies. At \(P_5\) every point of (5) is a full minimum as established below. The bound is an existence result and its numerical value is not evaluated.

Indeed take any sequence of original full minima in (4) with \(0<d_n\to0\). Translate \(\theta\) into the compact marking of §2, preserving the original trace, full comparisons, volume, and \(d_n\). The compactness argument gives a subsequence \(x_n\to x_*\), and after a further subsequence one genuine fibration \(f_\omega\) and one actual old word \(g\) attain \(d_n\) throughout. Closedness gives \(x_*\in\mathcal M\). Now \(gx_*=f_\omega^*D\) with (5) by §3. Inequality (11) and convergence of all twenty coordinates give (12). Hence along this subsequence
\[
                 \frac{\operatorname{vol}(x_n)}{d_n}\longrightarrow3D^2
                                      \ge 651/256 .
\]
The same extraction works for each subsequence. A sequence contradicting (13) would have zero volume throughout. This proves uniformity without assigning a common entry index to arbitrary full-group transports. For example some positive threshold on this box even enforces \(\operatorname{vol}(x)\ge 2d(x)\) for \(0<d(x)\) below that threshold, by the same subsequence argument.

At \(P_5\), or along sequences tending to \(P_5\) inside (4), every limiting ratio lies in \([3,21/4]\). Each value is attained as a limit at the exact matrix. Take \(s_0=f^*D(c)\) in one standard cube. At corners having one or three units the class is one of the four plane pullbacks of full trace minimum five. At the zero corner it is \(U+V/2\), and at each two-unit corner it is \((U+V-W_i-W_j)+V/2\). Here \(U\) and the three other displayed pencils have full minimum four and \(V\) has full minimum two. Thus every actual trace is at least five at every corner, and affine convexity proves it throughout the cube. The identity realizes five. The same argument on the genuinely reconstructed models holds for their cubes. Old translations preserve the comparison. For \(x_\tau=s_0+\tau z,\ \tau>0\), the identity still has trace five, and every actual image of \(z\) has nonnegative trace. Both summands are closed movable and actually effective. Every tested fibre degree of \(z\) is four, since \(J\) fixes \(z\). Hence \(d(x_\tau)=4\tau\) exactly, and (12) gives limiting ratio \(3D(c)^2\). The expression \(1+\sum c_i(1-c_i)\) is continuous on the cube, with values one at its corners and \(7/4\) at \((1/2,1/2,1/2)\). This furnishes the entire stated interval, including both endpoints. These are limits of volume divided by the varying minimum degree; no claim about exact volumes at fixed positive degree is required. [Reviewed B15 minima, §6](../../../../archives/morrison-kawamata-cone/state/banana_triple_k3_and_elliptic_base_faces_boss3.md)

A practical description in the old-conic polyhedron follows. Normalize \(\theta\) by true translations and compute (3) on both real lattice vectors and the full \(I\). A negative result excludes even \(\bar E\). On \(\mathcal M\), degree zero forces (5), and it forces an integral first old vector at \(P_5\). For genuine original full minima, \(0<d<\varepsilon_*\) excludes a nonbig point by (13). Consequently the yet-unclassified nonbig full minima at this matrix can only occur above the uniformly positive floor, with nonintegral first vector if one also uses B19's integral-first theorem. The floor and its nearby-matrix version themselves do not depend on that candidate. At the other matrices of (4) with \(p\ne2b\) even the degree-zero alternative is empty.

**Positive distance from the whole integral-first subtorus, using the B19 candidate.** Define the continuous old-translation-invariant function
\[
   \chi(x)=\operatorname{dist}(2\theta_1+\theta_2,\Lambda),\qquad \theta=P^{-1}m .
\]
It equals \(\operatorname{dist}(m_1,\Lambda)\) at \(P_5\). Off that matrix it remains well defined on the joint torus even when \(m_1\) itself changes nonintegrally under old translations. If B19's integral-first, real-second classification holds, there are \(\rho,\sigma>0\) such that for original full minima with \(P\in\mathcal P,\ \|P-P_5\|<\rho,\ \chi(x)<\sigma\), every nonbig point already has \(d=0\) and is among (5). At \(P_5\), any nonbig residual therefore has \(\operatorname{dist}(m_1,\Lambda)\ge\sigma\), without a restriction on the other real vector or the old height.

For the necessary compactness on *all* nonbig inputs, first put \(\theta\) in the bounded marking of §2. The uniform lower bound for \(I\) bounds \(k\) below. The pairs \((P,m)\) now lie inside a bounded rational coordinate box with all \(P>0\): take (4) times a sufficiently large box in a rational basis of the sixteen \(m\)-coordinates. At \(k=0\), each of its finitely many rational vertices \(L_j\) is ample on the old generic abelian surface after clearing denominators, because its old binary matrix is positive definite. For a fixed integral ample line \(H_X\), some divisible multiple \(nL_j-H_X\) has a section on that generic fibre by ampleness. A sufficiently ample base twist extends a section globally, by coherence of the direct image over the old \(\mathbf P^1\). Thus \(L_j+t_jz\) is big for some rational \(t_j\). Raising all heights to one common \(t_0\ge\max_j t_j\) preserves bigness since \(z\) is effective. Convexity proves bigness for every point of the box with \(k\ge t_0\). The marked nonbig full minima in (4) therefore form a compact set, using closedness of \(\mathcal M\), the original trace comparisons and the nonbig locus. The complement of the classified degree-zero part in this compact set is closed by (13), since there \(d\ge\varepsilon_*\). If \(\rho,\sigma\) did not exist, a sequence in this complement with \(P\to P_5,\ \chi\to0\) would have a limit in the complement with integral \(m_1\). B19 identifies every such nonbig movable point as a pullback on one of the reconstructed del Pezzo faces after true old translations. It has \(d=0\), a contradiction. This corollary specifically uses the global nine-dimensional conclusion of B19 with its outstanding nonauthor review. [B19 §§3–5](round019.md)

## 7. A limit of the scalar tests, reproducibility and the outstanding implication

Degree *nonnegativity* alone remains insufficient, even combined with every B20 old conic. At the B20 class \(s_0=f^*(u+15v/16-w_1/2-w_2/4-w_3/8)\) put \(\Delta=p_1^*(E_5-E_6)+p_2^*(E_5-E_6)/2\). Its \(f\)-degree is zero by §1. Any other tested fibre degree vanishing on \(s_0\) has the identical curve covector by the big-base uniqueness argument in §3. On a sufficiently small compact neighbourhood of \(s_0\) with \(P=P_5\), only finitely many tested covectors can be at most one, by (2) and bounded \(I,\theta\) there; this particular finiteness uses no cone-membership assumption. All the other distinct small candidates are strictly positive at \(s_0\), hence remain positive after shrinking. It follows that \(d(s_0+\epsilon\Delta)=0\) for every sufficiently small real \(\epsilon\). By B20 §§2–4 every old conic passes there, while for any such nonzero \(\epsilon\) an actual doubled field translation has negative old trace at an appropriate signed power, excluding the point from \(\bar E\). Thus the geometric identification of the degree-zero movable face and the full-minimum comparisons in (11) have a substantive role beyond scalar degree signs. This supplementary assertion carries B20's additional review debt. [Exact B20 construction and full-vector action](round020.md)

The [standalone standard-library verifier](round021_verify.py), run with Python 3 as \(\texttt{python -B round021_verify.py}\), reproduces the [JSON certificate](round021_certificate.json) byte-for-byte. It builds the surface intersection form, tests the completed-square identity and old pullback convention on exact rational data, proves the small finite enumerations within their explicit bounds, closes the \(E_8/4E_8\) orbit under all simple reflections, compares its parities independently, and checks the rational constants and binary stabilizers. The arithmetic enumerations do not establish the genus-one model, the required signed component argument, the covariance (9), or the volume limit. Those steps have separate geometric proofs above and in the identified sources.

The canonical B14/B15 source SHA-256 is 810131235a853f026c08211e70369d5eab19294ceb054843f20407c7ab7c3cb1. Its B16 nonauthor review is 8b5fc29c81d98ccf729619e6520942d08667d0879cd3cd712840c297a4255309 and the six-premise registered implication is c680b4044cdd2132d83b58ddb2013f24c74106e451cb60cd4ed395ba64a657d0. The B9 generator calculation used in (1) is at d84d3f15a96ff195286d5871c94272fa67fe012f7bd64c39cbebf581bc949d43. We restated the geometric re-marking construction of B17 §5. B17, B18, B19 and B20 retain their author-candidate status for their separate claims. Neither the B17 fifth-plane decision, the B16 explicit 20-by-20 numerical matrices, the B18 all-order calculation nor the B19 global convex roof enters the proof of (12)–(13). The new arguments and counts in this manuscript await independent review.

The earliest unpaid implication on this absolute threefold is an ambient finite rational polyhedral cover in actual \(E\), up to actual \(\Psi\), of the remaining real full-minimum boundary limits. In (4) the positive-degree region \(d\ge\varepsilon_*\) still requires such a classification or cover. Its nonbig residual has not been shown to exist. Other positive binary matrices outside (4) and additional actual non-old transports are not exhausted by (3). The reviewed finite effective neighbourhood for all fixed full-group transports of each B15 face keeps its original scope. Neither the finite list of conic tests nor (13) supplies the global ordinary faithful domains, unmarked model and contraction finiteness, or the formulation bridges for arbitrary klt Calabi–Yau pairs in the absolute and relative problem.

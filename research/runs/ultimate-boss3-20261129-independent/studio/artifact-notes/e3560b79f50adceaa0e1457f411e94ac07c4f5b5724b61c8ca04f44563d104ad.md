# An arbitrary nef remainder, full negative section orders, and exact six-curve volumes on the banana threefold

**New B33 author candidate by /root/boss3_execution_r033, pending nonauthor review.** On the specified very general complex diagonal banana threefold, the recognized elliptic zero faces are the only nonbig full minima in the box even after adding the **entire nef cone of the original smooth model** to each of B31's closed generated cones. On the full remaining closed-movable locus the actual negative old section orders satisfy simultaneous nefness on the geometric generic abelian surface. This yields a single explicit lower bound for threefold volume and a quadratic constraint on every negative section, without solving a separate interpolation feasibility problem. The improved uniform old height is \(I\ge-595/176\). Under true Voronoi normalization the universal squared norm cutoff falls from 16 to 12, and at any one input at most 6,912 old pairs can be negative. Finally, for a normalized triple pencil plus an original nef class, the six-curve correction is the **exact** volume, in particular \(5/4\) in B31's example, whose least degree over the entire actual elliptic family is exactly one.

These are statements about one smooth absolute example. The compact positive-degree nonbig residual may still be nonempty. Its existence, the full movable cone, and the arbitrary-dimensional absolute and relative MKC A+B+C mission remain open.

## 1. Conventions and the enlarged closed cones

Let \(R\to\mathbf P^1\) be the fixed very general rational elliptic surface with integral nodal fibres, \(F\) its fibre and \(O\) its zero section. The positive height lattice is \(\Lambda=E_8\), with roots of squared norm two and covering radius one. Its vector \(u\) gives the actual section \(S_u=O+u+\|u\|^2F/2\). Let \(X=\operatorname{Bl}_\Delta(R\times_{\mathbf P^1}R)\) be the original smooth small projective model, \(g:X\to\mathbf P^1\) the old abelian fibration, \(p_i:X\to R\) its two projections, and \(z\) the old fibre class. All absolute real coordinates \((P,m_1,m_2,k)\), \(\mathcal M=\overline{\operatorname{Mov}}(X)\), and \(\Psi\) refer to this original marking. Write
\[
 P=\begin{pmatrix}p&b\\ b&q\end{pmatrix},\quad D=\det P,\quad
 \theta=P^{-1}m,\quad I=k-\tfrac12\langle m,P^{-1}m\rangle,
 \qquad K(P)=\tfrac12(p+q-b)+\frac{(p-b)(q-b)b}{2D}.
\]
The absolute full-minimum hypothesis is \(\operatorname{tr}P(hx)\ge\operatorname{tr}P(x)\) for every actual \(h\in\Psi\). The box \(\mathcal P\) is the three closed inequalities \(|p-2|,|b-1|,|q-3|\le1/16\). Its old chamber has \(p-b,q-b,b>0\). In this chamber the generic polarization is ample and the original projective old morphism is relatively ample for such a class, with all old \(m,k\) allowed. The exact original cube is \(6D(I+K(P))\). The curve \(C_w=(S_u,S_v)\), \(w=(u,v)\in\Lambda^2\), has degree
\[
 \ell_w(x)=k-\langle m,w\rangle+\tfrac12\|w\|_P^2
          =I+\tfrac12\|\theta-w\|_P^2,\qquad d_w(x)=(-\ell_w(x))_+ .       \tag{1}
\]
These formulas include the actual centre and the old fibre coefficient.

For finite \(T\ge7\), let \(\mathcal K_T\) be exactly B31's closed cone of the original fibre, the actual minimizing trace-two conic and trace-four triple pencils, and all actually transported integral big nef B15 base pullbacks of **displayed integral trace** at most \(T\). Put
\[
                       \mathcal H_T=\operatorname{Nef}(X)+\mathcal K_T .
\]
Both summands are closed subcones of the pseudoeffective cone, and \(\mathcal H_T\) is closed. Indeed the positive very ample \(H^2\) functional bounds a norm on that cone; in any convergent sequence of sums, both summands have bounded \(H^2\), and convergent subsequences yield an actual limiting sum. Both cones consist of closed-movable classes. B31's compact normalized-generator argument gives a finite positive expression for the \(\mathcal K_T\) part even when the input is on its boundary.

**Theorem 1.** Among \(x\in\mathcal M\) which attain their full actual-group trace minimum in the displayed marking and have \(P(x)\in\mathcal P\),
\[
   \{x\in\mathcal H_T:\mathrm{vol}(x)=0\}
           =\{x:d_{\rm old}(x)=0\}.                                      \tag{2}
\]
Here \(d_{\rm old}\) is the minimum over actual old transports of the geometrically reconstructed B15 elliptic covectors. Every \(x\in\mathcal H_T\) in this locus with \(d_{\rm old}>0\) has an ambient neighbourhood in a finite rational cone of actual effective classes. The claim allows **any** real nef remainder on this fixed model, including irrational nef inputs supplied without an effective decomposition. The ambient inclusion \(\mathcal K_T\subsetneq\mathcal H_T\) is strict for every finite \(T\). Indeed the genuine plane secant \(T_H=p_1^*H+p_2^*H-\delta\) is the basepoint-free pullback of a line under the secant morphism to the dual plane. By the canonical B12 §7 its ray is extremal in \(\mathcal M\cap E\), with finite numerical stabilizer and Iitaka dimension two. If it belonged to \(\mathcal K_T\), the finite actual-effective decomposition above would require a generator on exactly its ray. The old fibre and all minimizing conic and triple K3 pencils have Iitaka dimension one; proportional rational rays share the Iitaka dimension because the absolute numerical and line lattices agree. Each transported B15 big base pullback is fixed by a conjugate of its rank-five field translation group, whose numerical image is infinite by the nontrivial shear on the degree-one origin. This contradicts the finite numerical stabilizer. Thus \(T_H\in\mathcal H_T\setminus\mathcal K_T\). This witness has equal old diagonal entries and proves strictness of the ambient cones; it gives no in-box nonbig all-positive witness.

### Proof

Suppose that \(x\) is nonbig. If a big nef B15 pullback \(c f^*D_B\), \(c>0\), occurs in the finite \(\mathcal K_T\) expression, the remaining closed-movable summand has generic degree \(h_f(x)\) in that actual transported chart. The common-resolution estimate of B31 gives \(\mathrm{vol}(x)\ge 3c^2 h_f(x)D_B^2\). Thus \(h_f(x)=0\), and B15 and B26/B27 recognize an old zero face at this full minimum with \(p\ne q\).

Otherwise absorb \(z\) and all the minimizing conics into a single \(y\in\operatorname{Nef}(X)\). Each current trace-two conic, even one returned by an unrestricted word, is a genuine factor ruling \(p_i^*N\) in this marking. This uses the reviewed rank-one and Iitaka classifications. We now have
\[
 x=y+\sum_\nu c_\nu Q_\nu,\quad c_\nu>0,\qquad
 P(Q_\nu)=\begin{pmatrix}2&\pm1\\\pm1&2\end{pmatrix}.
\]
Let \(s_+,s_-\) be the total coefficients of the two signs and write \(P(y)=(p',b',q')\) in the old three-entry notation. Then
\[
 q'-p'=\Delta=q-p\ge14/16,\qquad
 p'+2b'=p+2b-4s_+\le67/16.                                              \tag{3}
\]
Nefness on the exceptional line and the two coordinate curves on the actual singular old fibres gives \(b'\ge0,\ p'-b'\ge0,\ q'-b'\ge0\). Also \(y\) is nonbig, since adding a pseudoeffective class to a big class would make \(x\) big.

We first rule out \(0<b'<p'\). This is a positive relative chamber for \(P'=P(y)\). Put \(t'=q'-(b')^2/p'\), \(L'=b'(1-b'/p')\), \(r=p'/b'>1\). By (3), \(\Delta/b'\ge\lambda(r+2)\) with \(\lambda=14/67\). Direct division, followed by the arithmetic–geometric mean at \(v=r-1>0\), gives
\[
 \frac{t'}{L'}=r+1+\frac{\Delta}{b'}\frac r{r-1}
 \ge 2+4\lambda+(1+\lambda)v+\frac{3\lambda}{v}
 \ge\frac{190+2\sqrt{3402}}{67}>\frac{73}{16}.                           \tag{4}
\]
For the last strict comparison \(32^2\cdot3402-1851^2=57447>0\).

The following extension of the B22 lattice estimate requires a check because \(P'\) can be far outside \(\mathcal P\). In B22 §3 the two purely \(E_8\) assertions concern every \(0\le\alpha\le1\) and every \(0\le e\le1/3\). The first says the squared nearest distance of the second coordinate is at most \(1-2e/3+e^2\), or that it lies within \(e\) of a deep hole. The second says the sixteen surrounding lattice neighbours \(v_i\) of that hole satisfy \(\min_{i,u\in\Lambda}\|a-\alpha v_i-u\|^2\le1-\alpha(1-\alpha)\) for all \(a\). Use \(\alpha=b'/p'\) and \(e=3L'/(8t')<1/3\) by (4). In the first case complete the binary square and round the first coordinate to get the squared-distance bound \(p'+t'(1-2e/3+e^2)\). In the second case the best of the sixteen choices for the first term gives \(p'-L'+t'(1+e)^2\). They agree at this \(e\). The identity \(2K(P')=p'+t'-(L')^2/t'\) now gives
\[
 K(P')-R(P')^2/2\ \ge\ \frac{L'}8\left(1-\frac{73L'}{16t'}\right)>0.    \tag{5}
\]
Here \(R(P')\) is the \(P'\)-covering radius of \(\Lambda^2\). No assertion that \(P'\) itself lies in the B22 box was used. Weyl isometries in the covering calculation concern only Euclidean distances.

Every old section curve has nonnegative \(y\)-degree by absolute nefness. Its closest one in (1) gives \(I(y)\ge-R(P')^2/2\). Equations (4)–(5) give \(y^3=6\det(P')(I(y)+K(P'))>0\), contrary to nonbigness of a nef \(y\). In particular there must have been a triple summand, since \(y=x\) would lie in this strict case.

The remaining boundaries are as follows.

* If \(b'=0,\ p'>0\), both diagonal entries are positive. B12's reviewed *real closed-movable* diagonal theorem expresses the nonbig \(y\) as a positive combination of two actual factor conic rulings. In particular it contains a positive multiple of a minimizing second-axial conic.
* If \(b'=p'>0\), the actual old integral basis change \(G=\left(\begin{smallmatrix}1&-1\\0&1\end{smallmatrix}\right)\) gives \(G^tP'G=\operatorname{diag}(p',q'-p')>0\). Transport \(y\) by this map, preserving closed movability and nonbigness. Apply the same real diagonal theorem. Under the inverse basis change, its second-axial conic still has matrix \(2e_2e_2^t\), since \(G^{-t}e_2=e_2\). Thus on return there is a genuine minimizing conic summand. The other returned conic can have trace four; it is used only as a movable remainder.
* If \(p'=0\), then \(b'=0,\ q'=\Delta>0\). From \(yC_{u,v}\ge0\) for arbitrary integer \(u\) at fixed \(v\), (1) in affine form forces \(m_1(y)=0\). Hence \(y=p_2^*B_R\) for a real nef surface line of positive old fibre degree. Nefness descends along the surjective projective \(p_2\), by lifting curves to multisections. If \(B_R^2=0\), the real square-zero factor classification B12 §7 gives a positive multiple of an actual conic ruling. If \(B_R^2>0\), use the actual genus-one projection \(p_2:X\to R\). It has a smooth reduced generic fibre, and each \(Q_\nu\) has degree two there. The proof of B31's common-resolution estimate uses only this generic curve, the projection formula on a smooth projective model and a nef base line. It gives \(\mathrm{vol}(c_\nu Q_\nu+p_2^*B_R)\ge 6c_\nu B_R^2>0\), contrary to nonbigness.

The only surviving alternative in every case contains both a genuine second-axial minimizing conic and a minimizing triple of some sign. B31's simultaneous old normalization applies to exactly this pair. Incompatibility gives a big positive subsum. Compatibility gives a particular B15 pullback of a big nef base line. All other summands are closed movable; the same volume estimate forces that chart's fibre degree to vanish. At our full minimum B26/B27 recognize \(d_{\rm old}=0\). Conversely \(d_{\rm old}=0\) already implies nonbigness and membership in \(\mathcal K_T\) by B31, with its actual ten generator traces. This proves (2). Openness of bigness and a rational simplex of big vertices then give the stated actual-effective neighbourhood. The normalized B31 residual, if nonempty, has positive distance from each fixed \(\mathcal H_T\) by its compactness. True old translates of the same exclusion follow by applying (2) to the translated input, whose matrix, full-minimum status and degree tests are preserved.

## 2. Simultaneous full negative orders for every real closed-movable input

**Theorem 2.** Let \(x\in\mathcal M\) with \(P\) in the open chamber \(p-b,q-b,b>0\). The set \(W(x)=\{w:\ell_w(x)<0\}\) is finite. On the geometric generic old abelian surface, blow up the distinct actual section points of \(W(x)\), writing \(\pi\) for the map and \(J_w\) for its exceptional curves. Then
\[
 \pi^*(x|_{A_{\bar\eta}})-\sum_{w\in W(x)} d_w(x)J_w\quad\text{is nef}.
                                                                            \tag{6}
\]
Consequently
\[
 \boxed{\quad \sum_w d_w(x)^2\le2\det P,\qquad
 \mathrm{vol}_X(x)\ge 6\det P\,[I+K(P)]+\sum_w d_w(x)^3 .\quad}          \tag{7}
\]
All sums in this result are over the actual field section group of the old elliptic surface, not a geometric-extension section group. No full-minimum or nonbig hypothesis is needed for (6)–(7).

### The generic surface

Set \(K_0=\mathbf C(t_{\rm old})\), \(A_\eta=E_{K_0}^2\). Each \(C_w\cong\mathbf P^1\) lies in the smooth group locus of the old product. A section on \(R\) cannot meet a fibre node since the differential of the base map vanishes there. Along \(C_w\) the two old relative tangent lines are its two section normal lines, both \(\mathcal O(-1)\); the section of the base splits the tangent in the remaining direction. Thus \(N_{C_w/X}=\mathcal O(-1)^{\oplus2}\) including at the old singular parameters. No disjointness between different \(C_w\) at those parameters is imposed.

For any Cartier line \(M\) and one such section \(C\) with integral degree \(MC=-d<0\), the regular-immersion quotients of its ideal \(\mathscr I\) give
\[
 M\otimes(\mathscr I^j/\mathscr I^{j+1})
       =\mathcal O_{\mathbf P^1}(j-d)^{\oplus(j+1)} .
\]
For \(0\le j<d\) there are no sections of the indicated quotient. The exact sequences of ideal powers therefore force **every** section of \(M\) to belong to \(H^0(X,M\otimes\mathscr I^d)\). This deduction is individual for each curve. It can be applied to all of them at once without identifying the powers of a product or a union ideal.

Now take \(M\) actually integral mobile and a fixed finite list of distinct \(w_i\). The moving system restricts over \(K_0\), then over \(\overline K_0\), to a system whose base locus has dimension at most zero. Indeed its base scheme was contained in a finite union of curves and points on the threefold; localization to the generic point of the old base removes vertical components and leaves at most finitely many points. Extending the field preserves that dimension. Distinct group elements give distinct \(K_0\)-rational points \(P_i\) on the abelian surface. Only these generic points are blown up together. Write \(\nu_i\) for the minimum multiplicity at \(P_i\) in the restricted system. The preceding vanishing gives \(\nu_i\ge(-MC_i)_+\). After subtracting the \(\nu_i J_i\) upstairs, the transformed system has no fixed curve. A nonexceptional fixed curve would have been fixed on the original surface, and each exceptional curve is avoided by a member attaining its minimum multiplicity. On a smooth projective surface a system with no fixed curve is nef, by choosing a member avoiding each curve to be tested.

It follows that \(\pi^*(M|_{A_{\bar\eta}})-\sum(-MC_i)_+J_i\) is nef. Every nonexceptional curve meets each restored \((\nu_i-(-MC_i)_+)J_i\) nonnegatively; its degree on an exceptional curve \(J_i\) is \((-MC_i)_+\). This last check matters because adding an effective exceptional class to a nef class need not preserve nefness by itself. Rational positive combinations of mobile integral lines have a mobile integral multiple by taking products of systems. They approximate \(x\) in the numerical space. Fix the list and pass to the limit using continuity of \(v\mapsto(-vC_i)_+\) and closedness of the nef cone on this one geometric blowup. Finally, positive definiteness in (1) makes \(W(x)\) finite. Choose this entire fixed list for the given real limit. Finiteness of a uniform list along the approximation is unnecessary.

The square of the actual generic polarization is \(2\det P\) (the three fibre directions have pairwise intersection one and self-intersection zero). Squaring (6) proves the first part of (7). More generally an elliptic curve translated from the primitive slope \((a,b_0)\in\mathbf Z^2\) on \(E^2_{\bar\eta}\) meets precisely its marked points with multiplicity one. Consequently \(\sum_{P_w\text{ on that curve}}d_w\le (a,b_0)P(a,b_0)^t\). For the three B22 directions these are the actual fibre capacities \(q,p,p+q-2b\). Geometric nefness (6) also tests higher-genus curves.

### From geometric nefness to the absolute threefold volume

For rational \(x\) and a rational strict shrink \(0<\epsilon<1\) of the positive orders \(d_i\), put \(r_i=n(1-\epsilon)d_i\) integral for divisible \(n\). The shrunken line on the point blowup is ample: it is a mixture of the nef class (6) and the pullback of the ample polarization, has positive square, positive intersection with every nonexceptional curve, and positive intersection with each exceptional curve. The surface criterion applies over the algebraic closure and ampleness descends for the line defined over \(K_0\). Serre vanishing yields simultaneous surjection of the full generic \(H^0(A_\eta,nx)\) onto all the order-\(r_i\) jet spaces. The restrictions to \(r_iJ_i\) are exactly the jets at the smooth points, by the \(\mathcal O_{J_i}(j)\) filtration. These generic sections need not extend as global threefold sections at degree \(n\).

On the whole \(\mathbf P^1\), let \(V_n=g_*\mathcal O_X(nx)\) and let \(\mathcal J_n\) be the direct sum of the pushforwards of \(\mathcal O_X(nx)\otimes(\mathcal O_X/\mathscr I_{C_i}^{r_i})\), **one separate neighbourhood for each actual section**. Their natural map \(V_n\to\mathcal J_n\) has torsion cokernel by generic surjectivity. Special parameter intersections of two sections can affect this torsion sheaf without imposing disjointness or a length estimate. For the image \(B_n\), \(H^1(V_n)\to H^1(B_n)\) is onto by vanishing of \(H^2\) on the base curve, and \(H^1(B_n)\to H^1(\mathcal J_n)\) is onto by vanishing of \(H^1\) of the torsion cokernel. This is the precise passage from simultaneous generic evaluation to an additive global \(H^1\) estimate.

The thickened sections are finite over \(\mathbf P^1\) by proper quasi-finiteness. The conormal quotient of order \(j<r_i\) in the \(i\)-th summand is \((j+1)\mathcal O(j-nd_i)\) and has no sections. Euler characteristic computes its contribution to \(h^1\). Summing gives \(\sum_{l=1}^{r_i}l(nd_i-l)\), whose leading term is \(n^3(3d_i s_i^2-2s_i^3)/6\) for \(s_i=(1-\epsilon)d_i\). Relative ampleness of \(x\) on the original old model in this chamber gives \(R^{>0}g_*\mathcal O_X(nx)=0\) for large divisible \(n\). Thus \(H^{\ge2}(X,nx)=0,\ h^0(X,nx)=\chi(X,nx)+h^1(V_n)\). Threefold Riemann–Roch contributes \(n^3x^3/6+O(n^2)\). Divide, take asymptotics, and remove the shrink. This is the cubic part of (7), using the B22/B23 global cohomological argument with the new unconditional nef input (6). For real \(x\) take rational mobile approximants in the open old chamber. On the fixed list \(W(x)\) every degree remains strictly negative eventually. Apply the rational estimate to that list alone and pass by continuity of volume and (1). There are no threefold intersection cross-terms from coincident sections in this proof, because there is no simultaneous blowup of these curves on the threefold.

## 3. Surface restriction, a uniform height and an active-set bound

The divisor \(D_v=p_2^{-1}(S_v)\) is an actual copy of \(R\). The second section misses the nodes, and the old small resolution is an isomorphism on this surface's locus in the fibre product. The restriction of every \(x\in\mathcal M\) to \(D_v\) is pseudoeffective. A mobile Cartier system has a member avoiding the prime \(D_v\); restriction of that member is effective there. Real limits give the assertion without a global effective expression for \(x\).

Write \(x|_{D_v}=pO+u_v+t_vF\). Pairing with \(S_u\) and comparing with the affine formula (1) gives
\[
 u_v=m_1-bv,\qquad t_v=p+k-\langle m_2,v\rangle+\tfrac q2\|v\|^2 .
                                                                            \tag{8}
\]
For \(\alpha\in\Lambda_{\mathbb R}\) write \(\delta_\alpha=\operatorname{dist}(\alpha,\Lambda)\le1\). The following are genuinely nef real surface classes:
\[
 H_\alpha=O+\alpha+
       \left(1+\frac{\|\alpha\|^2-\delta_\alpha^2}{2}\right)F .
\]
They have old degree one, square \(1-\delta_\alpha^2\ge0\) and \(H_\alpha S_u=(\|\alpha-u\|^2-\delta_\alpha^2)/2\ge0\) for all sections. An irreducible curve of positive old degree one is a section (its normalization maps with degree one to the smooth base and yields a section). Any irreducible curve of old degree at least two has nonnegative square by adjunction with \(K_R=-F\). All vertical curves are fibres. Curves of nonnegative square and \(H_\alpha\) lie in the same closed positive cone by the old fibre degree, and pair nonnegatively by the surface index theorem. This proves nefness including \(\delta_\alpha=1\). Conversely a nef divisor normalized to old degree one is \(H_\alpha+cF,\ c\ge0\), since the nearest section tests exactly its least permitted fibre coefficient; nef divisors of old degree zero are nonnegative multiples of \(F\) by Hodge index. By numerical duality on a surface the resulting inequalities give the entire pseudoeffective restriction test:
\[
 t_v-\langle u_v,\alpha\rangle+\tfrac p2(\|\alpha\|^2-\delta_\alpha^2)\ge0
                         \qquad(v\in\Lambda,\ \alpha\in\Lambda_{\mathbb R}). \tag{9}
\]
This exact family is necessary for threefold movability, without asserting its sufficiency on \(X\).

Evaluate (9) at \(\alpha=u_v/p\), and put \(t=q-b^2/p\). Completing the square in (8) gives
\[
 I\ge-p+\frac p2\,\operatorname{dist}(u_v/p,\Lambda)^2
                      -\frac t2\|\theta_2-v\|^2 .                          \tag{10}
\]
Taking nearest \(v\) to \(\theta_2\) gives \(I\ge-p-t/2\). In the whole closed box, \(p+(q-b^2/p)/2\) is increasing in \(p,q\) and decreasing in positive \(b\), hence
\[
                           I\ge-\frac{595}{176}.                           \tag{11}
\]
At \(P_5\) it gives \(I\ge-13/4\). This bound works for all real closed-movable inputs in the box, independently of number, size or existence of positive elliptic degrees. The B29 uniform floor and all its genuine full-group inequalities continue to apply in the nonbig full-minimum problem.

Use actual old translations to place each \(\theta_i\) in the closed Euclidean \(E_8\) Voronoi cell. For a negative pair, \(P>(5/4)\mathrm{Id}\) on the box and (11) give \(\|\theta-w\|^2<(8/5)(595/176)=119/22\). Since \(\|\theta\|\le\sqrt2\),
\[
 \|w\|<\sqrt2+\sqrt{119/22}<\sqrt{14},\qquad
                           \|u\|^2+\|v\|^2\le12 .                         \tag{12}
\]
For the second strict inequality, \(16-119/22>0\) and \((16-119/22)^2-112=81/484>0\). Evenness supplies the integral cutoff. The union of entire \(E_8^2\) shells through 12 has 182,020,321 vectors including zero, versus B31's 1,591,880,641 through 16. These are containing lists across normalized inputs. The checker performs a coordinate dynamic program, without traversing either Cartesian list.

At each **one** movable input there is a much smaller active-set bound and an exact way to filter rows. For \(w=(u,v)\) contributing, square completion implies \(\|\theta_2-v\|^2<-2I/t\). The box gives \(t\ge73/31\), hence the squared radius is at most \(18445/6424<3\). In any coset modulo \(2\Lambda\), distinct such \(v\)'s are at squared distance eight: distances are strictly less than \(12\) by the radius, and nonzero squared distances in \(2E_8\) are multiples of eight. Four equidistant points of pairwise squared distance eight have least enclosing squared radius three, by taking the average squared distance to the centroid. Thus each of the 256 cosets supplies at most three \(v\)'s, or at most 768 active rows.

Within a fixed row \(v\), any two negative \(u,u'\) must determine disjoint sections on the surface \(D_v\cong R\). Otherwise the sum \(S_u+S_{u'}\) is nef: each of its two section degrees is at least zero and other irreducible curves meet it nonnegatively. But its pairing with pseudoeffective \(x|_{D_v}\) would be the sum of two negative numbers. Therefore distinct active \(u,u'\) in one row satisfy \(\|u-u'\|^2=2\), by the section intersection formula. At most nine equidistant points fit in eight dimensions (the differences from one vertex have positive definite Gram matrix). Consequently
\[
                                  |W(x)|\le768\cdot9=6912 .               \tag{13}
\]
The exact row search first bounds \(v\) by the preceding ordinary ball, then bounds \(u\) by
\[
   p\left\|u-\theta_1-\frac bp(\theta_2-v)\right\|^2
                          <-2I-t\|\theta_2-v\|^2 .
\]
For explicit rational input each of the ordinary \(E_8\) searches can restrict the doubled coordinates recursively by their remaining squared budget, common parity and sum modulo four. Bound (13) is on actual negative pairs, not on intermediate arithmetic states. There is no finite sampling of \(x\) or of words in these estimates.

## 4. Exact volume on the six-curve model

Let \(A=S_1+S_2+S_3\) be any genuine disjoint triple in the normalized original model of B14. Fix \(s\ge0\) and \(y\in\operatorname{Nef}(X)\) real. For the six actual \(C_j=(S_i,S_k)\), \(i\ne k\), put \(e_j=y C_j\ge0,\ d_j=(s-e_j)_+\). Then
\[
 \mathrm{vol}_X(sU_A+y)=(sU_A+y)^3+\sum_{j=1}^6 d_j^3 .                 \tag{14}
\]
Here the finite entire pencil has the complete base ideal of **six disjoint** \((-1,-1)\) section curves. This is the specific B14 geometry, stronger than the hypotheses on arbitrary \(W(x)\) in §2. Blow up these six curves together on the threefold with map \(\mu\) and disjoint exceptional quadrics \(E_j\). The two generators of the pencil cut out these six simple ideals, so \(L_U=\mu^*U_A-\sum E_j\) is basepoint-free and defines the resolved pencil. Set
\[
 Z=\mu^*(sU_A+y)-\sum d_j E_j
   =sL_U+\mu^*y+\sum_j\min(s,e_j)E_j .
\]
A curve off the union of the exceptionals has nonnegative degree against this sum. On \(E_j\cong\mathbf P^1\times\mathbf P^1\), in old-curve then fibre order, its bidegree is \((e_j-s+d_j,d_j)\) because \(E_j|_{E_j}=\mathcal O(-1,-1)\). Both coordinates are nonnegative, giving nefness of \(Z\) on the entire blowup.

For rational \(s,y\) and a sufficiently divisible \(n\), the conormal vanishing in §2 makes every section of \(n(sU_A+y)\) vanish along \(C_j\) to order at least \(nd_j\). Disjointness here identifies pullback and removal of the indicated exceptional factors with all of the original sections; conversely sections of \(nZ\) inject into the old section space by restoration of these factors. Thus their section spaces agree in every divisible degree. The volume is \(Z^3\). In the expansion \((\mu^*L)^2 E_j=0,\ \mu^*L E_j^2=-LC_j,\ E_j^3=2\), and distinct exceptional products vanish. For \(L=sU_A+y\) and \(d_j>0\) each correction is \(3d_j^2(-LC_j)-2d_j^3=d_j^3\), giving (14). Continuity, approximation of a real nef line by rational ample lines and continuity of the positive part prove (14) for all the stated real inputs, including every wall \(e_j=s\).

In particular for \(y=t p_2^*N,\ t>0\), B31's all-piece lower bound is exact at every coefficient:
\[
 \mathrm{vol}(sU_A+tV_N)=2s^3\sum_{j=1}^3
       \big[(1-tn_j/s)_+^3-1+3tn_j/s\big]\quad (s,t>0).
\]
Every pair of *individually minimizing* conic and triple pencils can use this formula after B31's simultaneous actual normalization, because volume is invariant under a small identification. Thus the half-integral example with \(N=H-E_1,\ (s,t)=(1,1/2)\) has volume exactly \(5/4\) and original cube \(-3\). For the general nef \(y\), the complete base scheme also gives \(U_A^2 y=\sum_j e_j\) by intersecting the two original generators (equivalently \(L_U^2=0\) upstairs). Formula (14) becomes
\[
 y^3+3s\,U_A y^2+s^3\sum_{j=1}^6\big[(1-e_j/s)_+^3-1+3e_j/s\big].
\]
All terms are nonnegative for \(s>0\), since \(U_A\) is effective and \(y\) nef. Vanishing is equivalent to \(y^3=U_Ay^2=0\) and \(yC_j=0\) for all six curves. No corresponding equality of the entire threefold volume is claimed for arbitrary collections of intersecting section pairs in §2.

### The exact least transported elliptic degree in the half-integral example

There is a further geometric refinement independent of the cube. On any actual B15 small model, let \(M\) be a Cartier line whose system of **that very multiple** has no fixed divisors. Its base locus then has dimension at most one, and its image cannot dominate the surface base of the genus-one fibration. Over the actual generic field the restricted global subsystem therefore generates \(M|_{F_\eta}\). On a smooth genus-one curve a degree-one line has exactly one independent section, which vanishes in degree one by Riemann–Roch. It cannot be generated. Consequently \(h_f(M)=0\) or \(h_f(M)\ge2\). The same applies to every small transform, since section spaces and absence of fixed prime divisors are preserved. Merely being an integral point of the *closed* movable cone would not supply this argument for \(M\) itself.

For the half-integral example \(x_*=U+(1/2)V\), the particular integral line \(2x_*=2U+V\) has a system with no fixed prime by taking products of the two original mobile pencils. Since \(x_*\) is big, every transformed elliptic degree is positive. The preceding degree-one exclusion gives \(h_f(hx_*)\ge1\) for every actual \(h,f\). The marked \(H-E_4\) elliptic chart has \(h(U)=0,\ h(V)=2(H-E_4)(H-E_1)=2\), so it attains exactly one. The full-family infimum and the least old-family degree of \(x_*\) thus both equal **one**. Its 33 true old translates inherit the all-family bound one. Their B31 convex core and its three positive Minkowski segments inherit the same bound by linearity and nonnegativity, including their irrational points. The common value one need not be attained at every other member of those polytopes.

## 5. The remaining geometric test and the inputs it uses

A potentially nonbig normalized full minimum with all actual elliptic degrees positive now satisfies, simultaneously, the B29 uniform lower bound for every allowed actual word, B31's upper height \(I<-K(P)-1/124416000000\), the stronger (10)–(13), all full-minimum inequalities, and
\[
 6\det P\,[I+K(P)]+\sum_{\ell_w<0}(-\ell_w)^3\le0,\qquad
                    \sum_{\ell_w<0}(-\ell_w)^2\le2\det P .              \tag{15}
\]
It lies outside every closed \(\operatorname{Nef}(X)+\mathcal K_T\), and the sum of cubes in (15) has no further simultaneous separation hypothesis on the closed-movable input. A strict positive value proves bigness and an ambient finite rational cone of actual effective classes at that point. Proving positivity throughout the normalized all-positive inputs outside those cones, or providing a genuine covering or verified nonbig geometry there, is still required. A nonpositive value in (15) alone does not produce a nonbig class. The possible normalized nonbig set remains compact; compactness alone gives no positivity of its volume.

The actual elliptic family in this conclusion comprises all the geometrically reconstructed B15 models and arbitrary actual group transports. B29’s \(\varepsilon_X=7/(8L_X)\) depends on its fixed finite geometry. Its twenty-dimensional undoubled field action, including its nine component characters, is retained. The field-then-old block cube can be used at a minimum of that block. After a general higher-trace preliminary marking it is the optimized block value that must be compared with the original minimum. The area and surface estimates in this manuscript need no finite truncation of that family. They do not assert that every point satisfying a finite list of inequalities is movable or fully minimizing.

The exact dependencies are the canonical ruling and real diagonal theorem SHA-256 55849c75d43f7d2056303ded396447b1886b6efbb2c16e589600d59711fd90e1, the canonical triple K3 and elliptic geometry 810131235a853f026c08211e70369d5eab19294ceb054843f20407c7ab7c3cb1, and the canonical joint-jet and covering estimates a368de6f9dda04e332f4b2475f65183abf30e07970a2118ddbbbed14dbf3b762. The B26/B27 and B29/B31 source/review pins are in the separate B33 nonauthor report. The B31 source used here has SHA-256 51c984bd77bb3856e96572090faef0e2acd9df67be132995b7f7598612ab41eb. B17–B21 census or gap candidates supply no premise. The accompanying exact checker verifies the algebra, signs, strict constants, shell counts and the example. The geometric restriction, cohomology and full-group conclusions use the mathematical proofs.

[Canonical ruling and diagonal geometry](../../../../archives/morrison-kawamata-cone/state/banana_ruling_actions_and_boundary_covers_boss3.md) · [Canonical K3 and elliptic models](../../../../archives/morrison-kawamata-cone/state/banana_triple_k3_and_elliptic_base_faces_boss3.md) · [Canonical joint jets and old lattice covering](../../../../archives/morrison-kawamata-cone/state/banana_joint_section_jets_and_height_covers_boss3.md) · [Frozen B31 source](round031.md) · [Separate B33 nonauthor review](round033-review-generated-cones.md) · [Exact checker](round033-check.py) · [Certificate](round033-certificate.json)

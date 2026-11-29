# A trace decrease in every old basis and three bases for all conic tests

Use the absolute smooth banana threefold \(R\) with zero boundary and the two conic parameters \(b=1,2\) of coincident_conic_graphs_012.md. Write \(Q(D)=\left(\begin{smallmatrix}A&k\\k&B_0\end{smallmatrix}\right)\) for the generic divisor matrix in the original elliptic coordinates. Fix once and for all the function \(T(D)=\operatorname{tr}Q(D)\) in those original coordinates. Call a change of the two coordinates of the old abelian fibration, together with an optional pair of section translations, an old frame. Every \(M\in\operatorname{GL}_2(\mathbb Z)\) acts by group addition on its generic fiber, extends birationally to the smooth Calabi–Yau \(R\), and acts as a pseudo-automorphism. Its pullback sends \(Q\) to \(M^{\mathsf T}QM\). Old section translations do not change \(Q\). These are the actual maps proved in absolute_banana_cones_006.md. Isometries of the individual \(E_8\) lattice used to label conic bundles do not enter this assertion.

**Same fixed trace.** Take any old frame, any admissible translated conic pair in that frame and any real closed movable input on \(R\). Denote its tested off-diagonal coefficient by \(k_M\) and the tested fiber degree by \(m\). If \(2|k_M|>bm\), there is an actual coefficient-preserving pseudo-automorphism strictly lowering the originally fixed \(T\). In fact its new generic matrix differs from the old one by a negative-definite matrix in the original coordinates. Thus every minimum of \(T\) among full-group translates of a class in \(C_B=\overline{\mathrm{Mov}}(R)\cap\mathrm{Eff}(R)\) satisfies **all** these slab inequalities at once in **every** old basis. On a member with trivial \(j\)-base stabilizer every pair uses the infinite primitive map. The companion proves the same minimum statement for every nodal member, including the explicit symmetric equation, allowing the direct graph alternative.

## The two maps and their order

Work in the tested coordinates for this paragraph, writing \(k=k_M\). In the infinite primitive case let \(u=t_{P_b}\) be translation on the transverse generic curve, extended to \(R\). For first conic center \(z_1\), let \(s\) act by \(x_1\mapsto 2z_1-x_1\) on the first old elliptic factor with the second fixed. This is the actual conic deck involution, a section translation composed with old inversion. It preserves the conic pencil and induces a pseudo-automorphism on \(R\). Its pullback negates the off-diagonal entry and fixes the two diagonal entries. Its restriction to the transverse generic genus-one curve is the involution of the double cover of the second conic. Over an algebraic closure it has a fixed point by ramification, and acts as \(x\mapsto a-x\) in any elliptic coordinate. Consequently \(sus=u^{-1}\) on the generic curve and on \(R\).

For \(2k>bm\), use the geometric involution \(u^{-1}\circ s\), whose divisor pullback is \(s^*(u^{-1})^*\). The first pullback applied to \(D\) is \((u^{-1})^*\), with \(m=m(D)\) evaluated on the original tested divisor. The second, \(s^*\), changes the sign of the resulting \(k-bm\). Thus in this *same* tested frame the difference is
\[
 Q\bigl(s^*(u^{-1})^*D\bigr)-Q(D)
       =(bm-2k)\begin{pmatrix}2b&1\\1&2b\end{pmatrix}.                 \tag{1}
\]
For \(-2k>bm\) instead use the geometric involution \(u\circ s\), giving
\[
 Q\bigl(s^*u^*D\bigr)-Q(D)
       =(bm+2k)\begin{pmatrix}2b&-1\\-1&2b\end{pmatrix}.                \tag{2}
\]
Both constant matrices have eigenvalues \(2b-1,2b+1>0\). These identities follow from the full translation formulas (7) in the companion and the action of the conic deck involution on the *output* matrix. In the order-two alternative the two graph curves already exclude both prerequisites for a closed movable divisor.

For precision about changing back, put \(D_t=\alpha^*D\) where \(\alpha\) realizes the chosen old frame and matrix \(M\). Take \(h=u^{-1}\circ s\) or \(u\circ s\) in the tested coordinates, including the section conjugation in \(u\) for the specified conic centers. The output on the original model is \((\alpha^{-1})^*h^*\alpha^*D=(\alpha h\alpha^{-1})^*D\). Its change of original matrix is
\[
                 M^{-{\mathsf T}}\bigl(Q(h^*D_t)-Q(D_t)\bigr)M^{-1}.
                                                                         \tag{3}
\]
This is negative definite whenever the slab is violated. Its trace is strictly negative, for the very trace minimized before choosing \(\alpha\). Section displacements in \(\alpha\) do not affect (3). Equation (3) does not compare minimum values of two different linear objectives.

The trace at an integral effective divisor is a nonnegative integer, since its restriction to a general abelian surface fiber has positive semidefinite generic matrix (a vertical prime has zero matrix). For an actual finite sum \(\sum c_jD_j\) with real \(c_j>0\), every pseudo-translate gives a trace \(\sum c_jn_j\), \(n_j\in\mathbb Z_{\ge0}\). There are finitely many such values below any bound, so the trace attains its minimum on the full group and strict descent terminates. The same argument allows the R007 secondary minimum of \(d+T\) on the trace-minimal set, as that secondary functional is also nonnegative integral on integral effective classes. This proves the claimed minimum and termination statements for irrational finite-sum classes. For closed movable classes outside actual effectivity, (1)–(3) give the one-step implication without asserting existence of a minimum.

## Exact reduction of all the numerical conic inequalities

Normalize the original basis by the old binary reductions to \(0\le2k\le A\le B_0\). Signs and exchange can be chosen at a trace minimum, while an improving old shear would contradict minimality. Let \(Q[v]=v^{\mathsf T}Qv\). In a tested old basis with columns \(v,w\), its two-sharp-sided inequality is exactly
\[
       f_D(y)+\tfrac12 h_b(v,w)\ge0,\qquad
       h_b(v,w)=Q[v]+Q[w]-|v^{\mathsf T}Qw|/b .                       \tag{4}
\]
Indeed the degree in tested coordinates is \(m/4=f_D(y)+(Q[v]+Q[w])/2\), and the required inequality is \(m/4-|k_M|/(2b)\ge0\). Here \(y=M(z_1,z_2)^{\mathsf T}+t\) is the ordered pair of old \(E_8\)-space centers, with \(z_i\) the conic centers in the tested coordinates and \(t\in\Lambda^2\). This uses the R006 substitution \(f_{\alpha^*D}(s)=f_D(Ms+t)\). For fixed \(M\bmod 2\) the permissible old center residues modulo \(\Lambda^2\) are exactly the same. The allowed input centers are ordered half-lattice residues as in (1) of the companion, and an even integer matrix times such a pair lies in \(\Lambda^2\). Conversely old section translations attain every lift of each allowed residue.

There are three nonzero parity classes of \(\mathbb Z^2/2\mathbb Z^2\), represented by \(e_1,e_2,e_1-e_2\). Their least possible \(Q\)-values are respectively
\[
       L_{10}=A,\qquad L_{01}=B_0,\qquad L_{11}=A+B_0-2k.             \tag{5}
\]
For every integer \(x,y\) one has \(Q[x,y]=(A-k)x^2+(B_0-k)y^2+k(x+y)^2\) with nonnegative coefficients. In parity \((1,0)\) the first and last squares are at least one, in \((0,1)\) the second and last are, and in \((1,1)\) the first two are. The three indicated representatives attain equality. This proof includes semidefinite \(Q\).

Put \(p=v\bmod2,\ q=w\bmod2\) and \(r=p+q\). Unimodularity makes \(p,q,r\) pairwise distinct and nonzero. Choosing the shorter of \(v+w,v-w\) gives the exact identity
\[
 h_b(v,w)=\left(1-\frac1{2b}\right)(Q[v]+Q[w])
                         +\frac1{2b}\min(Q[v+w],Q[v-w]).
\]
It follows that
\[
 h_b(v,w)\ge
       \left(1-\frac1{2b}\right)(L_p+L_q)+\frac1{2b}L_r.              \tag{6}
\]
All three lower bounds in this one inequality can be attained together, with the prescribed *ordered* parity pair. From \(e_1,e_2,e_1-e_2\) take the representatives of \(p,q\) in that order. They form a unimodular basis. One of their sum and difference, up to sign, is precisely the representative of \(r\), so (6) is equality. The new matrix has the same reduction modulo two, hence admits exactly the same old center \(y\) in (4) after an actual section shift. This proves global exhaustion over all integral bases. At most the three unordered choices of two representatives are needed, allowing either ordering of a conic pair. For \(b=1\) the minimum simplifies to \(A+B_0-k\) in every parity order. All ordered deep-deep residues with deep sum are preserved as a set by the coordinate \(\operatorname{GL}_2(\mathbb F_2)\), so the original basis alone suffices for \(b=1\). For \(b=2\) the coefficients are \(3/4,3/4,1/4\), with the last coefficient assigned to the sum parity \(r\).

There is an explicit count before shortening the centers. For \(b=1\) there are \(135\cdot70=9450\) ordered old residue pairs, in which all three nonzero combinations are isotropic. For \(b=2\) exactly one of the three combinations is anisotropic and the other two are distinct nonzero isotropic residues. With the anisotropic combination in a specified position there are \(135\cdot64=8640\) ordered possibilities, hence 25,920 in total. For any such old pair let the binary row \(j\) denote its unique anisotropic combination. Because \(j\cdot p=j\cdot q=1\) in the input coordinates, \(r\) is the unique nonzero binary column annihilated by \(j\). This identifies the smaller coefficient in (6) directly from the old center, including under interchange of the two input conics. The inputs 135, 70 and 64 are the exact E8 norm-four residue count and its two partner counts in R006–007. The companion's branch alternatives justify using all these pairs on every indicated \(Y\).

Finiteness also holds for the old center lifts on the R007 normalized region. In the positive-definite case put \(\bar y=Q^{-1}\lambda\). The secondary section normalization implies \(\lambda_1/A,\lambda_2/B_0\) lie in the radius-one Voronoi cell of zero, giving \(\max_i|\bar y_i|\le2\) by \(k/A,k/B_0\le1/2\). On any allowed translate \(y_0+\Lambda^2\), choose \(y\) minimizing \(f_D(y)\), possible by coercivity. Comparing with one-slot changes by each lattice vector puts each \((Q(y-\bar y))_i/Q_{ii}\) in the same radius-one cell. Thus \(\max_i|y_i-\bar y_i|\le2\) and \(|y_i|\le4\). In Gauss rank one \(A=k=0,\lambda_1=0\) for actual inputs, \(f_D\) is independent of the first slot and the one-dimensional-in-slots version gives \(|y_2|\le2\). In the inactive slot choose a shortest residue representative of norm at most one. In rank zero both slots can be shortened independently. The bound four therefore suffices throughout. One obtains a finite set of *rational linear* inequalities by replacing \(h_b\) in (4) by (6) at equality, a fixed linear expression in the normalized \(Q\). Each possible \(y\) has half-lattice coordinates and \(f_D(y)\) is linear in the input divisor.

Consequently one can check all numerical primitive conic slabs over every original unimodular frame with a finite set on this normalized region. A missing inequality can also be repaired geometrically on a closed movable input by (1)–(3). The parity comparison proves the former claim, and the actual translations or graph families prove the latter. In particular, arbitrary lattice symmetries of \(E_8\) are unnecessary for the change of original basis or for the trace descent.

## Consequences and remaining geometry

At every full-group trace minimum in \(C_B\), all the deep-slot tests of deep_slices_008.md §2 now hold in every triangular arrangement with the stated nonnegative row weights. In that proof the two remaining negative Hodge-margin vertices use \(m\ge2|k_M|\) or \(m\ge |k_M|\) with the two deep slots as the coordinate rows. The present result supplies precisely that test in the required frame. Same-residue cases use the conic intersection already proved there. Interpolation uses the affine function on an entire common nearest-label cell, and includes every real point of the slice. The positive-width collar of deep_slices_008.md §3 now applies also on the symmetric surface at such minima.

In the four single-shallow configurations of four_shallow_reductions_011.md, the identity is one third of an average of actual level-surface tests plus two thirds of an average of two-deep tests. At any negative value on a closed movable input some two-deep term is negative. In any chosen old frame the torsion/graph alternative cannot supply that negative term. Its actual infinite primitive translation followed by the conic deck involution strictly lowers the original trace by (1)–(3). Thus all four configurations and their triangular transports have nonnegative tests at the *same* full-group minimum, also on the symmetric example. The corresponding rank-14 quadrilateral estimate, with its single independent three-shallow corner, holds in every such transported arrangement. No comparison of two different minima enters. These corollaries are sensitive to the geometry of closed movability, since the two moving graphs sweep surfaces.

There is still a genuine central obstruction to inferring a full-group cover from these slabs. R008 constructs actual movable \(nP-F\) for all sufficiently large divisible \(n\), violating the independent three-shallow affine-level test while satisfying both conic slab families strictly even in every old frame. Those examples are not known to be full-group trace minima. The three unresolved single-shallow types, other vertices without individual holes, the global effective and movable thresholds, and finite coverage of all minima over genuinely different abelian pencils remain open. Equations (1)–(6) compare all coordinate frames of the *original* abelian fibration and the specified transverse conic pencils there. A pseudo-map carrying the original fiber \(F\) to a different abelian pencil can change the very binary matrix being measured. This manuscript supplies no ordinary-domain separation, stabilizer conclusion, or finiteness for general unmarked weak models and contraction targets. The arbitrary-dimensional absolute and relative A/B/C objective remains open.

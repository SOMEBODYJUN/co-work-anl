# Actual competing pencils and a movable neighborhood of the central minimum

Use the absolute smooth threefold \(R\), its original trace \(T\), and its full actual pseudo-automorphism group \(G\) from central_rigid_trace_013.md. For this manuscript take an independent three-shallow triple: the centers \(x_1,x_2,x_3=x_1+x_2\) are genuine shallow points and \(3x_1,3x_2\) are independent modulo \(3\Lambda\). The 27 component sum is \(P\). The following arguments hold on all the twelve-nodal surfaces in the companion, including the explicit symmetric member. No assertion about other varieties is used to discard any element of \(G\).

Write \(p_g=T(g^*P)\) and \(f_g=T(g^*F)\). By the companion \(p_g\ge36\), with equality at the identity. The plane blowdowns give \(P=3L\) integrally, where \(L=\sum_i p_i^*L_i-F\) with \(L_i\) a plane line class. This follows from \(\sum_{t\in T_i}S_{it}=3p_i^*L_i-F\). Thus \(p_g\) is a multiple of three. R011, central_fiber_jets_011.md, proves that \(30P-17F\) is big and actually finite-sum effective. The nonzero trace functional is nonnegative on all effective divisors, so it is strictly positive on the big cone. Since a small map preserves bigness by its section spaces,
\[
                         0\le f_g <(30/17)p_g.                          \tag{1}
\]

## Every genuinely different abelian pencil has degree at least three in every old elliptic direction

Put \(J_g=Q(g^*F)\). Either \(g\) preserves the old pencil and \(J_g=0\), or \(J_g\) is positive definite and
\[
                        w^{\mathsf T}J_g w\ \ge 3
             \quad\text{for every primitive }w\in\mathbb Z^2.           \tag{2}
\]
Indeed for a very general old fiber \(A_z=E_z^2\), the general translates in direction \(w\) are smooth elliptic curves. They avoid the codimension-two indeterminacy of the small map, for each fixed direction: use the old quotient to the complementary rational elliptic factor and take a general point there. The degree of the transformed base map to \(B\) along such a curve is the displayed value. If it vanishes, the image curve sits inside some old abelian fiber. At a general point this fiber is smooth, and the image curve is nonconstant by smallness. At least one projection gives an isogeny up to translation from \(E_z\) to its elliptic factor \(E_{z'}\). As the complementary point varies with \(z\) fixed, all possible \(E_{z'}\) are in the countable isogeny class of \(E_z\). The old \(j\)-function is nonconstant and finite as a map to the \(j\)-line. The rational base map on the irreducible \(A_z\) must be constant, since a nonconstant one has uncountable image over \(\mathbb C\). This holds for very general \(z\), hence \(J_g=0\). An effective prime with zero generic matrix is an old fiber, so \(g^*F=F\) and \(g\) preserves the complete pencil. Conversely this preservation gives zero. A rational rank-one positive-semidefinite matrix has a primitive integral kernel, proving positive definiteness in the other case.

For a primitive \(w\) choose a unimodular old basis making its family the fibers of the rational projection \(p:R\dashrightarrow Y\) in the complementary coordinate. Let \(a=w^{\mathsf T}J_gw>0\). For general \(b\in B\), the surface \(g^{-1}(F_b)\) is birational to an abelian surface. It maps dominantly and generically finitely to the rational surface \(Y\) under \(p\), of degree \(a\): over a general point of \(Y\) the old elliptic curve meets a general level of the transformed pencil in exactly \(a\) points. This can equally be read from the generically finite map \((p,r\circ g):R\dashrightarrow Y\times B\), whose general fiber has \(a\) points in characteristic zero. After the old basis change all computations take place on the common generic open. The general abelian surface cannot map birationally to a rational surface, excluding \(a=1\).

For \(a=2\) the quadratic function field extension gives a birational involution of that abelian surface with rational quotient. A birational self-map of an abelian variety is regular and is a translation followed by a group automorphism. If its linear part has a \(+1\) eigenspace, the quotient of the abelian surface by the image of \(1-\alpha\) has positive dimension, and the residual involution acts there as a translation of order at most two. Taking its finite translation quotient yields a positive-dimensional abelian variety dominated by the purported rational surface, which is impossible. If there is no \(+1\) eigenspace, the order-two linear part is \(-1\), and a translation conjugates the involution to inversion. Its quotient has sixteen ordinary double points and a holomorphic two-form on its resolution: inversion preserves the invariant two-form and the local \(A_1\) resolutions are crepant. This also excludes a rational quotient. This surface proof establishes (2) without a degree-of-irrationality classification. In particular \(f_g\ge6\) for a genuinely changed pencil, regardless of word length.

## Every single transverse translation block and one changed pencil explicitly

Let \(K=\operatorname{Stab}_G(F)\). For each infinite primitive translation \(u=t_{P_b}\) of R007 and R012, with \(b=1\) or 2, the complete double coset \(K u^j K\), for every nonzero integer \(j\), has \(p_g>36\). This covers arbitrary different left and right old frames. Write \(s\) for the old first-conic deck involution. The divisor pullback of \(u^j\circ s\) first translates and then applies \(s^*\); the R007/R012 formulas give, in the tested coordinates,
\[
 Q(s^*(u^j)^*D)-Q(D)=(bjm+2k)
                    \begin{pmatrix}2bj&-1\\-1&2bj\end{pmatrix}.
\]
For \(D\) any old transform of the particular \(P\), R008 §4 gives the strict inequalities \(bm>2|k|\) in every old frame. In fact the slab is nonnegative on the individual affine levels, and vanishing on their positive sum would make the half-lattice tested center give the order-three circumcenter of nine first-row levels. Thus the displayed product is positive definite for either sign of \(j\); both scalar and matrix change sign in the negative case. Any further old transformation preserves positive definiteness by congruence, including the actual common base lifts. Since \(s\in K\), the chosen double coset is the same, and the comparison old-only trace is at least 36. The assertion quantifies over all exponents and old frames, rather than a search of words.

In the unbalanced \(b=1\) case of R012 the actual translation by \(P_1\) has order two and preserves the original abelian pencil. On a very general first conic K3 denote the old and transverse fiber classes by \(f,l\), so \(fl=2\). The degree-two restriction of \(f\) to the transverse generic genus-one curve is fixed as a line-bundle class by that translation, since \(2P_1=0\). Hence \(u^*f-f\) is transverse vertical. Every component of a reducible transverse fiber is an old section, from the split conics or the extra coincidence graphs of R012. Its intersection with \(f\) is one. Translation permutes the components of each fiber, so the vertical difference is perpendicular to each component. For each two-component fiber the intersection matrix then forces the coefficients of its two components to agree, leaving a numerical multiple of \(l\) for the whole difference. As \(f^2=(u^*f)^2=0\) and \(fl=2\), that multiple is zero. The same applies on the exchanged slice. Since \(F|_S=2f\), both old diagonal entries of \(Q(u^*F)\) vanish (intersect on the slices with the old fibers); its effective semidefinite matrix is zero. Thus \(u\in K\). Any genuinely changed pencil attaining equality must therefore escape all nontrivial single translation blocks of this kind, even after arbitrary old transformations.

For an explicit geometric word on every nodal member, use the R008 representative \(3x_1=(2,1,1,1,1,0,0,0)\), \(3x_2=(-2,1,-1,0,0,1,1,0)\). Choose the tested conic centers \(z_1=e_1,\ z_2=(3,-1,1,1,1,1,1,1)/4\). Their doubled vectors are norm four of pairing three, giving \(b=2\) and universally distinct branch images by R012. The actual involution \(h=u^{-1}\circ s\) satisfies
\[
 Q(h^*F)=\begin{pmatrix}32&8\\8&32\end{pmatrix},
 \qquad T(h^*P)=2244,\qquad T(h^*(nP-F))=2244n-64.
\]
Indeed the old \(m(F)=4,\ k(F)=0\). For \(P\), the three squared displacements \(|v_i z-x_i|^2\) are \(5/9,26/9,73/18\). Averaging the nine levels gives \(f_P(z)=\tfrac92\sum_i|v_i z-x_i|^2-15\), so \(m(P)=4(f_P(z)+18)=147\). The matrix difference is \((2m(P)-18)\left(\begin{smallmatrix}4&1\\1&4\end{smallmatrix}\right)\), with initial trace 36. This exhibits an actual different abelian pencil and computes its intersections from the threefold translation, while the double-coset argument excludes all analogous one-block improvements.

## The exact asymptotic minimization rule

The integer
\[
           b_*=\max\{\,f_g:\ g\in G,\ p_g=36\,\}
                      \quad\hbox{satisfies}\quad
           b_*\in\{0\}\ \cup\ \{6,7,\ldots,63\}.                       \tag{3}
\]
Existence follows from (1) and the identity; the lower gap is (2). For every real \(n\ge23\),
\[
          \min_{g\in G}T(g^*(nP-F))=36n-b_*,\qquad
          g\text{ minimizes }\Longleftrightarrow
                          p_g=36,\ f_g=b_* .                            \tag{4}
\]
If \(p_g>36\), then \(p_g\ge39\); (1) gives
\((n-30/17)p_g\ge(n-30/17)39>36n\) for \(n\ge23\). When \(p_g=36\) only the largest \(f_g\) wins. The same fixed map attaining the maximum works simultaneously for every \(n\) in (4). Equivalently this calculation works for \(P-sF\) at \(0<s<17/390\). At \(s=0\) all \(p_g=36\) minimize. Equation (4) is an orbit statement for real numerical classes. Their actual effective movability for the explicit smaller interval below is a separate conclusion.

Thus the original \(nP-F\) is itself a full-group minimum for all \(n\ge23\) if \(b_*=0\), and for none if \(b_*>0\). We do not determine this integer for a named surface here. Any improvement must be paid by an equality map with exactly the 27 prime images of the companion, for a genuinely different abelian pencil satisfying (2). An arbitrarily long uphill word with endpoint of larger central trace cannot improve (4).

## Finite projective tests for the equality maps

There are only finitely many equality maps up to old section translations and a choice of sign of one old coordinate on the output of the divisor action. Both operations preserve the trace of *every* divisor. Here is a finite, purely projective criterion, independent of a list of generators of \(G\).

The first R008 small model \(R^+\) is smooth and has \(P^+\) nef and big. R008 computes \((P^+)^3=486,\ c_2(R^+)P^+=216\). Numerical equivalence above is linear equivalence, and \(L^+=P^+/3\) is integral. Riemann–Roch and vanishing for the nef big \(L^+\) on this smooth threefold with \(K=0\) give
\[
            h^0(R,L)=h^0(R^+,L^+)=18/6+72/12=9 .
\]
The equality of section spaces uses the small map. At an equality \(H=g^*L\), the companion allows the fixed sign choice giving \(Q(H)=\left(\begin{smallmatrix}6&3\\3&6\end{smallmatrix}\right)=Q_0\). Section translations change \(\lambda(H)\) by \(Q_0\Lambda^2\) up to sign. Thus there are at most \((\det Q_0)^8=27^8\) possible residues. Choose a lift for each, obtaining a single representative \(\lambda\) after an actual old translation. The classes with that \(Q_0,\lambda\) are \(H_0+jF,\ j\in\mathbb Z\), with \(H_0\) any lift of constant coordinate zero.

For each residue there is at most one possible \(j\). The pushforward of \(\mathcal O_R(H_0)\) under \(r:R\to\mathbb P^1\) is a vector bundle of positive rank: it is coherent and torsion-free, and the generic fiber has an ample line bundle of matrix \(Q_0\), with \(h^0=\det Q_0>0\). If its splitting degrees are \(e_i\), the global section count after twisting is \(\sum_i\max(0,1+e_i+j)\). Once positive it is strictly increasing. Thus \(h^0=9\) determines at most one \(j\), and this test is a finite computation with the splitting, or by increasing \(j\) between zero and the first count exceeding nine. A negative starting value with zero count exists and is found by decreasing \(j\) if needed.

Choose \(k\) so that \(|kL^+|\) is the pullback of a projective embedding of the normal small contraction \(W\) furnished by R008. The complete map \(\varphi_{|kL|}\) on \(R\) is birational onto this embedded \(W\) and is an isomorphism in codimension one. For each surviving \(H\) test that \(|kH|\) has the same dimension, has no fixed prime, maps birationally to its image and that its image is projectively isomorphic to the specified \(W\). Each projective isomorphism gives a geometric birational self-map by composing \(\varphi_{|kH|}\), the projectivity, and \(\varphi_{|kL|}^{-1}\). It is pseudo on the smooth \(K\)-trivial \(R\). The pulled-back hyperplane linear system has class \(kH\): no fixed divisors were discarded, and on the common codimension-one isomorphism points it is just the defining complete system. Torsion freeness implies \(g^*L=H\). Conversely every normalized equality map supplies this projectivity by identification of section spaces. For an explicit model over an effectively presented algebraically closed field the dimension, generic degree, fixed-prime and homogeneous projective-equivalence tests can be formulated with polynomial equations and projective elimination. The criterion here does not report execution of that many projective-equivalence tests.

The stabilizer of the nondegenerate embedded \(W\) in its projective linear group is finite. It is an algebraic group of finite type. Its Lie algebra acts by vector fields on the smooth common open of \(W,R^+\) and \(R\) with complements of codimension at least two. These extend to regular vector fields on smooth \(R\) by reflexivity of its tangent bundle. Vanishing there makes the projective field zero: a connected component acting pointwise on the irreducible nondegenerate image acts trivially as a projectivity (a projective frame can be selected on that image). Finally \(H^0(R,T_R)=0\). Indeed every regular automorphism preserves \(F\) by the R006 \(c_2\)-test, and is determined by an old section pair, an integral basis and a lift of an automorphism preserving the nonconstant \(j\)-map. The latter group is finite, with at most two origin-preserving lifts per base map. Thus the actual regular group is countable and in characteristic zero its algebraic identity component has zero Lie algebra. This also proves the claim on symmetric members. Equivalently the absence of vector fields can be read from the Calabi–Yau Hodge numbers on the generic family. There are therefore finitely many actual representatives \(g_j\) passing the projective tests. The maximum in (3) can be taken on these representatives, restoring no lost traces.

## Explicit movable rays and coverage of a full-dimensional sector

Let \(d\) be *any* positive integer such that the pullback of a very ample Cartier divisor \(A\) on \(W\) is \(dP^+\). All bounds below are given in this chosen embedding; no unknown twist for a divisorial sheaf occurs. We use the following elementary construction. For an integral prime surface \(Z\) on the embedded normal threefold \(W\), of \(A\)-degree \(e\), the Weil system \(|eA-Z|\) is movable. To separate a point outside \(Z\), project into \(\mathbb P^3\) from a general linear center of codimension four avoiding the join of that point with \(Z\). The projection is finite on \(Z\) onto a hypersurface of degree at most \(e\), avoids the chosen point's image there, and its pulled-back equation vanishes on \(Z\). The join has dimension at most three, so the center can avoid it. To ensure there is no residual fixed copy of \(Z\), choose a general projection and a general smooth point of \(Z\) in the smooth locus of \(W\). The projection is étale on \(W\) at this point and birational on \(Z\) onto its image. For the latter, for a fixed general point of \(Z\) the union of its secant lines to \(Z\) has dimension at most three, which a general center misses. It also avoids the tangent planes there. The image hypersurface is smooth at a general image point, and pulling back its equation has order one along \(Z\). Multiplying any lower-degree equation by hyperplanes avoiding the required point gives degree exactly \(e\). In ambient dimension three projection is the identity. These hypersurfaces prove the movable assertion on the normal threefold at codimension-one points. The small maps transfer it to actual movable linear systems on \(R\).

For the strict image of a general old fiber, \(e=(dP^+)^2F^+=324d^2\); for each of the 27 levels it is \(18d^2\), since on the first small model \(P^+|_{S^+}\) is three times the pullback of the \((1,1)\) class of a quadric. Both computations are in R008, shallow_flop_residual_008.md §§2–3. It follows in particular that
\[
          |324d^3P-F|,\qquad |18d^3P-S_{it}|
                     \quad\hbox{have no fixed prime and are nonempty}. \tag{5}
\]
Multiplying the systems in (5) over the other 26 levels gives a movable system in \(|(468d^3-1)P+S_{it}|\). Put \(M=468d^3\). The \(M P\pm S_{it}\) all have movable multiples, by adding \(P\) or effective semiample multiples of \(P\) where necessary. The same holds for \(M P\pm F\), using (5) and the free old pencil. All these rational rays, including their boundary, belong to \(C_B=\overline{\operatorname{Mov}}(R)\cap\operatorname{Eff}(R)\). In particular \(P-sF\) is actually finite-sum effective and closed movable for every real \(0\le s\le1/(324d^3)\). For every integer \(n\ge324d^3\), the class \(nP-F\) has a movable multiple; for \(n\) also divisible by \(d\), its complete system itself is nonempty and movable. The latter follows by multiplying (5) by members of the basepoint-free system of \(dP\) on \(R^+\) and taking strict transforms (movability suffices on \(R\)). This does not infer movability at \(n=23\) from (4).

Choose 19 independent levels among the 27, for example all nine in the first and second colors and one in the third; adjoin \(F\) as \(D_{20}\). They form a rational basis \(D_1,\ldots,D_{20}\) by the R009 facet span. Define the compact rational polytope
\[
              U=\operatorname{conv}\{P+D_i/(26M),\,P-D_i/(26M):
                                           1\le i\le20\}.
\]
Every ray through \(U\) is in the specified actual \(C_B\), by the same result for \(MP\pm D_i\). If \(\ell=T\circ g^*\), nonnegativity on effective classes gives \(|\ell(D_i)|\le M p_g\). Thus for any real \(D\in U\) one has \((25/26)p_g\le\ell(D)\le(27/26)p_g\); in particular \(T(D)\le(27/26)36\). Since \(25\cdot39>27\cdot36\), every full-group trace minimum of every such input comes from \(p_g=36\). The finite geometric list above suffices, also for all positive multiples of \(U\). For each representative set
\[
 U_j=U\cap\{D:T(g_j^*D)\le T(g_l^*D)\ \text{for every representative }l\}.
\]
These are rational polytopes. The cone generated by the finitely many \(g_j^*U_j\) is a rational polyhedral inner cone in \(C_B\). Every minimizing representative of these orbits enters this cone after an old section translation and the permitted sign, because the normalization of its map does not change the trace on any input. One can adjoin all \(g_j^*P\) and \(g_j^*(324d^3P-F)\) to the generators and obtain the same assertion along the whole real segment in (5), by (4) and homogeneity. These construction and finiteness statements do not require choosing a general word or treating any merely numerical assignment as a map.

## A weighted negative sector and its possible improving maps

Let \(D_c=\sum c_{it}S_{it}\) with nonnegative real coefficients such that every coefficient in the first two colors is at least every coefficient in the third. Then \(T(D_c)\) is already the full-group minimum. The companion shows that all image traces are positive integers and at most eighteen equal one. Their weighted sum is at least the sum of all coefficients plus the sum of the nine smallest coefficients. In this ordering the identity attains the bound. This is a statement on the entire indicated finite-sum effective sector; its part in \(U\) has actual movability as proved above.

Let \(m_c=\min_{i=1,2;t}c_{it}-\max_t c_{3t}>0\), with all coefficients positive. In the following assume \(s>0,\ s<m_c/63\), and \(D_c-sF\in U\) (or apply the homogeneous scaled version). This is a nonempty open family of negative-facet perturbations: take the first two groups at \(1+\epsilon\), the third at 1, and \(s=\epsilon/100\), with \(\epsilon>0\) small, then perturb the coefficients. The chosen 27 span the facet and \(F\) is transverse.

For a competing equality map \(p_g=36\), nine trace-two primes occur. If any came from the first or second source color, exchanging its coefficient for a displaced third-color coefficient costs at least \(m_c\) in \(T(g^*D_c)-T(D_c)\). Subtracting \(sf_g\) cannot pay this cost, by \(f_g\le63\). All \(p_g>36\) were already excluded uniformly on \(U\). Let \(G_\triangle\) be the set of equality maps whose nine diagonal levels come exactly from the specified third source color. This is a set of maps, with no subgroup claim. It contains the identity. On every one of the 27 source levels, \(T\circ g^*=T\) for \(g\in G_\triangle\). Those levels span the hyperplane \(\mathcal L_x=0\), and \(\mathcal L_x(F)=1\), so there is a global identity of linear functionals
\[
                 T(g^*H)=T(H)+f_g\mathcal L_x(H)\qquad(g\in G_\triangle). \tag{6}
\]
In particular the full-group minimum in this weighted negative sector is exactly \(T(D_c)-s b_\triangle\), where \(b_\triangle=\max_{g\in G_\triangle} f_g\). All its minimizing maps attain that maximum in \(G_\triangle\), independently of the precise \(c,s\) within this sector. Only 28 of the companion's 488 unordered partitions contain the prescribed third-color block; the replay checks this count. Neither number substitutes for the projective tests.

There is a substantial gap for the coefficient in (6). Its integrality on all levels forces \(3\mid f_g\): for a nearest label \(t_0\) in any slot, the value of \(\mathcal L_x\) at the level \(t_0+u\) is \(|u|^2/2-\langle x_i-t_0,u\rangle\). The nonzero \(3(x_i-t_0)\bmod3\Lambda\) has a pairing prime to three with some \(u\in\Lambda\) by unimodularity. Now suppose \(f_g>0\) and apply (6) to the movable pencil \(H=g_*F\). Write \(T'=T(H)\) and \(k'=Q(H)_{12}\). Its matrix is positive definite by (2), in particular \(T'-k'<3T'/2\). The actual R010 global pseudoeffective bound, second_shallow_model_010.md (1), gives
\[
  T'/f_g=-\mathcal L_x(H)\le (2/63)(T'-k')<T'/21 .
\]
Consequently any such change of pencil has \(f_g\ge24\), and
\[
                  b_\triangle\in\{0,24,27,30,\ldots,63\}.              \tag{7}
\]
Every original representative in this weighted negative sector is a minimum if \(b_\triangle=0\); no such representative is a minimum if \(b_\triangle>0\). The finite projective realization question in (7) is open here. The result is compatible with (4), where all 488 assignments may compete at equal weights.

This proves local full-group inner coverage, including a negative side of the independent shallow facet: its functional is zero on \(P\) and one on \(F\). It also establishes exact minimization at \(P\), and gives a single bounded, geometrically defined equality problem for its central negative perturbations. Which equality maps change the old pencil, hence whether the original representatives themselves minimize in (4), remains undetermined. The interval to the R011 big and necessary movable thresholds, the remaining single-shallow and no-hole configurations, global inner coverage and ordinary-domain separation and trivial stabilizers still require proof. No count of all unmarked models or contraction targets follows. The arbitrary-dimensional absolute and relative original A/B/C and their formulation bridges remain open.

# Independent check of the two marked degree-nine divisors

Independent I022, a different author on the original-only line. I checked the exact I021 files pinned in round022.md on the R016 smooth complex threefold, for the choice of triangle in I021. The homogeneous pencil computation, the two based level sums and the triviality of the polarized and unordered stabilizers hold. The computation of the previously unlabeled primes is separate in actual_operator_022.md.

## Function fields and the sign

Use \(G_o=A_o-zB_o\), \(G_n=A_n-sB_n\) in the R018 ruling frames. The common base change is \(z=(g_{11}s+g_{12})/(g_{21}s+g_{22})\). Write the two homographies of I021 as \(\alpha(v),\delta_0(u)\) with integral matrices \(M_1,M_2\), and lower linear forms \(d_1(v),d_2(u)\). The choice of matrix scale matters when testing the generators. Substitution into the two frozen primitive forms, then multiplication by \(d_1^2d_2^2\), gives
\[
 k(g_{22}A_o-g_{12}B_o),\quad k(-g_{21}A_o+g_{11}B_o),
 \qquad k=3761664304254791641875 .
\]
I also tested the two homogenized identities by products of three distinct rational values in each variable. The homogeneous polynomials have bidegree \((2,2)\), so these nine evaluations per identity suffice. On \(G_o=0\) differentiation with respect to \(u\) gives \((G_n)_{v'}\delta_0'(u)=k(g_{21}s+g_{22})(G_o)_u/(d_1^2d_2^2)\). As \(du'=\alpha'(v)dv\) and \(dv/(G_o)_u=-du/(G_o)_v\) along this curve, the differential factor is
\[
 -\frac{\det M_1\det M_2}{k(g_{21}s+g_{22})}
 =\frac{520}{1519(g_{21}s+g_{22})}.
\]
The square root coordinate of the binary quartic model is \(2a(u)v+b(u)=(G_o)_v\), with the same convention on the new side. This independently matches the signed R018 old-to-new Weierstrass scaling. The maps of the based curves then differ from the matching Jacobian map only by the prescribed origin identification. A common sign is fixed by the differential in characteristic zero.

Both projective resultants have eight simple roots with the indicated point at infinity included when necessary. Each displayed pair is an actual common zero. The two degree-eight intersection divisors therefore exhaust the bases by the quadric intersection form. The three \(Q\)'s are separated from the three \(R\)'s by equality of the first or of the second coordinate with the corresponding reflection. The same-index correspondence is established by the two homographies, rather than an arbitrary bijection between triples.

## The visible and the two missing points

Write \(f_1,f_2\) for the old ruling classes and \(E_Q,E_R\) for the exceptionals over the two triples. On the common relatively minimal marked rational elliptic surface the two graph transforms are \(\Gamma_1=f_1+f_2-\sum E_Q\), \(\Gamma_2=f_1+f_2-\sum E_R\). The opposite six-point blowup has six exceptional sections, six ruling sections and two graphs. R015 counts exactly fourteen surviving degree-one neighbors of this mark. A surviving section avoids each of the two proper residual basepoints on the six-point model. Otherwise its transform on the elliptic surface would be a rational vertical curve, impossible because the fibers of the old pencil are all integral of arithmetic genus one.

On applying the ruling swap, the new fibers pull back to \(f_2-E_Q\), \(f_1-E_R\) and the graphs exchange. The nine levels in any one of R018's quotient directions correspond to disjoint sections on the old relatively minimal surface. Indeed the difference of distinct nearest vertices has squared height two, so the sections have intersection zero. Both transverse quotient coordinates restrict with the same orientation to the based horizontal curve. Thus every positive intersection between the fourteen sections forces opposite quotient directions. Each \(f_2-E_Q\) meets every \(f_1-E_R\). The exceptionals \(E_Q\) join their fibers to \(\Gamma_1\), and \(E_R\) join theirs to \(\Gamma_2\). This connects the graph and forces the two septuples, up to exchanging them. The selected threefold neighbors \(q_3=e_3\) and \(q_2=a-e_5\) fix that exchange. Their mutual third section has plane degree three, so they really give a degree-one triangle together with \(M\).

The residual sections are \(q_2=T-e_4=T\) and \(T-e_5\), where \(T=a-e_3\) and \(e_4=0\). Before the first flop these are the two sections on \(M\) that are exceptional for both plane systems. The plane point in slot two is respectively the third point on the joining line of \(p_3,p_4\) or of \(p_3,p_5\). In the indicated second conic plane the join contracts to the opposite coordinate vertex. Projection from its marked center and projection of \(p_4,p_5\) in the third conic plane identify old indices 3 and 7. Applying the actual homographies gives \((144/41,-9747/29140)\) and \((-167/12,-11913/310)\), respectively, on the opposite quadric. They are residual common zeros of the opposite restricted pencil.

On the opposite model R018 identifies the complete base scheme with 18 disjoint ordinary rulings. On a general fiber its minimal surface has been blown up at 18 proper transverse three-direction points. Each ruling through the chosen support therefore contributes one point to each of its two transverse degree-nine divisors. The two residual pencil basepoints are the intersections of these rulings with the marked support. Their multiplicities on the minimal abelian surface are one since the three subgroups have pairwise determinant of absolute value one. This explains why these two points have to be put back in both rows. The independent line-incidence calculation of the present round determines the actual two other primes at each of them.

## Based sums and the full stabilizer

Use the original group coordinate \(q=q_2\) on \(M\), \(m=e_3\), \(b=a-e_5\) and \(\delta=a-h_3\). A degree-\(d\) bundle of sum \(w\) has sum \(dT-w\) under \(q\mapsto T-q\). This gives \(h(f_2-f_1)=\delta\). The three double exceptions in one row therefore shift by \(\delta\) and the other three by \(-\delta\). The two old exceptional nonuples had sums \(3h_2,9T-3h_3\). After the shifts and subtracting \(b\) from each of the nine arguments one gets
\[
 9y_1=3(h_2+\delta)-9b,\qquad
 9(y_1+y_2)=9T-3(h_3+\delta)-9b=6a-9m-9b.
\]
The same second sum follows by adding \(T-e_i-b\) over all nine original exceptionals. The vertex where \(C_0\) meets the first transverse zero-level curve gives \(q=b\), so the shift really is \(b\). This check fixes the direction of comparison with the old inputs \(3x_1=h_1,3x_2=h_2\).

The integral quotient of the blowup Picard group by \(O,F_Y\) gives the full section group, since generic principal relations differ only by vertical divisors and all fibers are reduced and irreducible. Eliminating \(e_4,e_8\) has unit pivots, leaving \((a,e_0,e_1,e_2,e_3,e_5,e_6,e_7)\) as an integral basis. In that basis \(3(y_1+y_2)\equiv2a\). If \(2a\) were a combination of \(h_1,h_2\) modulo three, the \(e_0,e_3\) entries force both coefficients zero. The nine possible span elements are checked directly in actual_operator_022.py. No invertible two-slot matrix can identify these residue planes. In particular all twelve isometries of \(\left(\begin{smallmatrix}2&1\\1&2\end{smallmatrix}\right)\) fail. For the count choose the first norm-two column in six ways and its second norm-two column of dot product one in two ways.

For the group conclusion use R006's faithful old-fiber stabilizer and the trivial R016 base deck. Primitivity and the old section polynomials force a map fixing both pencil rays in order to have \(M^{\mathsf T}CM=C,\ Mx+t=x\). The independent input residues force \(M\equiv I\bmod3\). The six norm-two columns are distinct modulo three, so \(M=I,t=0\). R014's actual central dichotomy shows that fixing \(L_x=(F+H_x)/4\) is equivalent to preserving the unordered pair. If an actual interchange existed, writing it as \(Uk\) with \(k\) fixing \(F\) would give \(kH_x=H_y\), hence \(3x\equiv M(3y)\). This contradicts the integral computation. An automorphism of the polarized birational target induces a pseudo-automorphism of its smooth \(K\)-trivial model on the common function field. Conversely invariance of \(L_x\) acts on its graded ring, since the integral Picard group equals the numerical lattice and a scalar disappears on Proj. Thus the actual polarized and unordered stabilizers on the specified member are both trivial.

I found no change to the mathematical conclusions of I021. Its exact replay in a new process matches all 1110 saved bytes. This check concerns the absolute R016 member, with zero boundary, and the specified geometric normalization. The unrestricted original conjectures and their relative and nonfactorial extensions remain open.

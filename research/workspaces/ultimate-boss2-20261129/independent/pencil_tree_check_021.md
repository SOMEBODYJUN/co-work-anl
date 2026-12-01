# A new check of the two-pencil action on the specified R016 threefold

Independent R021, fresh original-only mathematical check of independent R020. The group in this note acts on the absolute integral numerical divisor lattice of the smooth projective complex R016 member with zero boundary. The two pencils \(F,H_x\), its old \(E_8\) section lattice \(\Lambda\), and the actual change \(UF=H_x,\ U^{-1}F=H_y,\ UL_y=L_x\) are those in R006, R014, R016, R018 and R019. This is an own-line calculation with these geometric premises. In particular the R018 map has two independently marked ends.

## Faithfulness and the ordered pair

On a section pair \(s\in\Lambda^2\), R006 obtains the full quadratic degree polynomial by restricting a divisor in the smooth group locus. Its integral coefficients recover the divisor on the generic square and its remaining multiple of \(F\). Thus substitution by \(s\mapsto Ms+t\) detects the full old group when the old \(j\)-map has trivial deck group. For the R016 plane cubic this last assertion follows from its eight distinct ordinary branch values with unique simple ramification point over each. A deck projectivity fixes their source points, and hence is the identity. The factor matrices and section translations extend as actual birational maps of this \(K\)-trivial smooth threefold. Fixing its primitive old fiber preserves its complete pencil. This verifies the use of the full old stabilizer, including the numerical faithfulness relevant to the polarized-target assertion.

With \(C=((2,1),(1,2))\), the sum of the squares \(\sum_i |v_i(s-x)|^2\) over \(v_1=e_1,v_2=e_2,v_3=e_1+e_2\) is \(\langle s-x,C(s-x)\rangle\). The nine sections in each block contribute constant \(9(4/9-1)=-5\) to the sum of their degrees at the block mean. Addition over three blocks and division by three gives
\[
 f_{L_x}(s)=\tfrac32\langle s-x,C(s-x)\rangle-5,\qquad
 f_{H_x}(s)=6\langle s-x,C(s-x)\rangle-21 .
\]
Here \(H_x=4L_x-F\) and \(F\) has constant degree one. The same formula applies to R018's actual \(y\). A map fixing the ordered rays first fixes the primitive classes. It therefore satisfies \(M^{\mathsf T}CM=C,\ Mx+t=x\). Independence of the input height residues forces \(M\) to reduce to the identity modulo three. Independently, the first column of such an isometry is one of the six vectors \(\pm(1,0),\pm(0,1),\pm(1,-1)\). Its second column lies in the same six and has \(C\)-product one with it. Reduction modulo three is injective on these six columns, and forces both columns if the residue is specified. Hence \(M=I\) and \(t=0\).

An actual map fixing \(L_x\) is an R014 central equality, since \(P_x=3L_x\). The R014 fiber dichotomy forces its image of \(F\) to equal \(F\) or \(H_x\). Their sum is \(4L_x\), so these conditions are equivalent to stabilizing their unordered pair. An automorphism of the polarized \(W_x\) gives such a birational map by its birational small model, and is recovered on the function field. Conversely, strict transform preserving \(L_x\) preserves its graded section ring because the model is smooth and its numerical integral Picard lattice is its Picard group. The ring recovers the polarized Proj. A map interchanging the pencils necessarily has the form \(Uk\) with \(k\) in the old stabilizer. The second pencil then requires \(kH_x=H_y\). Comparing quadratic coefficients, centers, and the common centered constant gives precisely
\[
             M^{\mathsf T}CM=C,\qquad x-My\in\Lambda^2,\qquad t=x-My .
\]
This gives R020's twelve tests with the stated direction of substitution and no constant-fiber ambiguity. Its square fixes the ordered pair. The companion in this round evaluates the tests.

## Closed segments and high translations

R019's old and changed generic-fiber positivity tests on \(aL_x+bF\) give \(a\ge0,\ a+4b\ge0\). The two resulting rays are genuine pencils. This proves the whole real closed segment \(I=[F,H_x]\) is the effective movable plane section, and also the pseudoeffective plane section. In between the pencils, the three internal walls are \(F+L_x,L_x,5L_x-F\). This uses the actual old 18-section flop and its transported counterpart on the R018 member.

For an independent check of separation, fix the affine chart \(\ell=1\) for \(\ell(D)=A^2D\) with \(A\) very ample. It contains the entire projectivized nonzero closed pseudoeffective cone. For a large old translation \(t\) the coefficient of \(F\) becomes \(d-\langle\lambda,t\rangle+\tfrac12\langle t,Qt\rangle\) whereas the middle coefficient becomes \(\lambda-Qt\). In a compact neighborhood of \(H_x\), the quadratic term has a positive uniform lower bound times \(\lVert t\rVert^2\), since \(Q(H_x)=12C\). The transformed points approach \(F\) uniformly in direction. In the transformed chart \(U^{-1}\) a compact neighborhood of \(F\) enjoys the same property since \(U^{-1}F=H_y\). Choose disjoint small convex end neighborhoods and take the two translation lattices \(N\Lambda^2\) in these charts. One \(N\) forces every nonzero translation to take the opposite neighborhood into its own, since a nonzero element has norm at least \(N\) times the shortest nonzero lattice norm.

It remains important to test points in the original closed segment, even when the endpoints of a word lie in one neighborhood. Every member of \(I\setminus\{[F]\}\) has the same center \(Q^{-1}\lambda=x\). On the compact neighborhood of \(H_x\) centers are bounded, and translation subtracts \(t\) from each center exactly. Increase \(N\) to force every translated opposite neighborhood to miss \(I\), including \(F\) since \(Q>0\) there. The changed chart gives the reciprocal statement with center \(y\). Each one-letter word meets the original segment exactly in its fixed pencil. Each word of length at least two misses it, by applying its first letter to an opposite-neighborhood segment. In particular distinct group cosets of alternating words have exactly the incidences of the free product tree, including both endpoints. Distinct vertex pencils distinguish their marked nef chambers by the unique \(c_2\)-null nef ray on the associated copy of \(R\), as calculated on the old model in R006. The underlying smooth varieties at the vertices are isomorphic.

## A two-parameter verification of expansion

Write \(T_{kp}=I+kD_p+k^2F\otimes\alpha_p\), where \(\alpha_p(B)=\tfrac12\langle p,Q(B)p\rangle\) and \(D_p\) contains the degree-one terms in the section-translation formula. For any fixed nonzero \(p,q\in\Lambda^2\), even with different rates \(k,l\to+\infty\), multiplication of the two finite operator polynomials gives
\[
 (k^2l^2)^{-1}T_{kp}UT_{lq}U^{-1}
 \longrightarrow F\otimes\bigl(\alpha_p(H_x)\,\alpha_q\circ U^{-1}\bigr).
\]
The simple nonzero eigenvalue is
\[
 36\bigl(|p_1|^2+|p_2|^2+|p_1+p_2|^2\bigr)
    \bigl(|q_1|^2+|q_2|^2+|q_1+q_2|^2\bigr).
\]
This is at least 576. In each nonzero pair at least two of the three norms are nonzero, and the least nonzero squared height is two. Equality in an individual factor occurs exactly when one of the three vectors vanishes and another is a root. Thus the root example \(p=q=(e,0),\ k=l=n\) in R020 has the asserted asymptotic. The more general two-parameter estimate checks the coefficient using only the two known geometric images of \(F\).

The spectral projection onto the simple separated eigenvalue converges to the projection onto \(F\), which fixes \(F\). Consequently normalized positive iterates of \(F\) converge, for each sufficiently large such product, to its nonzero real dominant eigenvector with multiplier greater than one. The iterates are movable pencil rays in the pseudoeffective boundary since the old trace supports that cone at \(F\), and the cone is invariant. The limit is on this boundary and in the closed movable cone. It is irrational because an integral lattice automorphism acting on a rational ray fixes the primitive generator. As \(k=l\to\infty\) these irrational rays converge to \(F\), so their set is infinite.

For a nonzero pseudoeffective divisor class \(D\), \(\ell(D)\) above is strictly positive. If \(\ell(D)=0\), testing the two ample pairs \(A,mA\pm B\) forces \(ABD=0\) for each divisor \(B\), whence \(D=0\) by numerical Hodge index. In a positive sum of nonzero integral pseudoeffective vectors the sum of the positive coefficients is then a uniform lower bound for \(\ell\) on every inverse iterate. On the dominant eigenvector these degrees tend to zero. This independently verifies exclusion even from the hull of the rational pseudoeffective classes. The original finite-sum and Li targets exclude these rays. The strict positivity used here comes from the absolute smooth projective model.

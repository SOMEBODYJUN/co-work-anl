# Simultaneous scalar jet gaps in higher numerical dimension

Informed-b, dispatch 005. Main proposed taking products of the ruled surfaces in informed-a's R004 to test the strict mixed-degree exponent. I obtain bounds in both directions, and exact limiting thresholds on this example. Everything below concerns a single fixed source for each chosen number of factors.

Let \(E\) be a complex elliptic curve, \(Q\in\operatorname{Pic}^0(E)\) nontorsion, \(U=\mathbb P_E(\mathcal O\oplus Q)\) in the quotient convention, and \(M=\mathcal O_U(1)\). The two quotient sections are disjoint and with coefficient one give \(K_U+\Delta_U\sim0\). The bundle \(M\) has degree one on a ruling fibre and square zero. On any horizontal integral curve with normalization \(v:T\to E\) and tautological quotient line \(N\), at least one of \(\mathcal O_T,v^*Q\to N\) is nonzero. Thus \(\deg N\ge0\). At degree zero the nonzero map is an isomorphism. Both maps cannot be nonzero since the norm of \(v^*Q\) is \(Q^{\deg v}\). So the only curves of degree zero are the two sections. In particular \(\nu(M)=1\) and the nef dimension is two.

Fix \(k\ge2\), put \(X=U^k\), \(L=\sum_i p_i^*M\), and \(A=\sum_i p_i^*A_0\) for a very ample integral \(A_0\) on \(U\). Then \(A\) is very ample by Segre embedding. The product with the sum of the pulled-back two-section boundaries is smooth dlt with linearly trivial log canonical divisor. Each product curve through a point avoiding the two sections in each coordinate has a nonconstant projection to at least one factor. Its projected degree, with the degree of the covering curve map included, is positive, while the other terms are nonnegative. Thus \(n(L)=2k\). The relation \(M^2=0\) and \(M A_0>0\) give \(L^{k+1}\equiv0\) and \(L^k A^k>0\), hence \(\nu(L)=k\).

Write \(B_t=r_t(M+tA_0)\), \(P_t=\sum_i p_i^* B_t=r_t(L+tA)\), with \(t>0\) rational and \(r_t>0\) integer normalizing \(P_t^{2k}\to v>0\). Set \(\rho_t=(P_t^{2k})^{1/(2k)}\), \(\gamma_k=(2k)!/2^k\). By the multinomial formula,
\[
 P_t^{2k}=\gamma_k(B_t^2)^k,\qquad
 w_t:=\sqrt{B_t^2}=\gamma_k^{-1/(2k)}\rho_t.
\]
For every smooth product point \(x=(x_1,\ldots,x_k)\), the factor surface through \(x\) has restricted class \(B_t\). The Seshadri constant is at most that on this surface, hence at most \(w_t\) by the point blowup. For every \(s<w_t\) and each fixed \(t\), sufficiently large divisible \(m\) gives a nonzero section of \(mB_t\) vanishing to order at least \(ms\) at each specified factor point independently, by comparing Riemann–Roch with the surface jet length. Take one such section per factor for the same \(m\). Their external product has order the sum of their orders in disjoint regular parameter coordinates. Consequently, for the asymptotic scalar threshold of R004,
\[
 \varepsilon(P_t;x)\le \gamma_k^{-1/(2k)}\rho_t,
 \qquad
 \mu(P_t;x)\ge k\gamma_k^{-1/(2k)}\rho_t.
\]
Both gaps stay positive because \(1<\gamma_k<k^{2k}\). The right inequality is strict since \(\gamma_k\) counts just those ordered words with each of the \(k\) symbols used exactly twice. For a factor surface \(V\), the threshold exponent for \(j=1\) is \(\dim(V)\nu(L)/\dim(X)-j=0\), \(LA[V]>0\), and \(L^2[V]=0\). Its normalized degree \(P_t^2[V]=B_t^2\) stays bounded. This supplies an actual sweeping family right at the excluded equality exponent.

The exact limits follow from product identities. The point blowup of each factor realizes its Seshadri constant by the nef threshold. For a normalized curve through the product point, the multiplicity there is the sum over branches of the minimum order of a local parameter pulled back from all factors, ignoring identically zero coordinates. For any nonconstant projection, the sum of these minima is no greater than the sum of the orders of the pulled-back maximal ideal of that factor at branches over the product point. The latter is at most the projection degree times the multiplicity of the projected integral curve at that factor point, since further branches of the projected mark can only add terms. The projection formula therefore gives the lower bound by the minimum of the factor constants. The opposite bound comes from embedded factor curves. Thus \(\varepsilon(\sum p_i^*B_t;x)=\min_i\varepsilon(B_t;x_i)\).

For \(mB_t\) integral, the product section space is the tensor product of the factor spaces. In each space take a basis adapted to the vanishing-order filtration at \(x_i\). The initial forms of the basis members of each individual order are linearly independent. For a nonzero tensor combination, among its terms of least total order choose one multidegree. Its initial forms are independent products in separate local variables, so their sum cannot cancel; different multidegrees belong to different graded summands. The maximum order is exactly the sum of the maxima for the factors. Passing to the asymptotic threshold yields \(\mu(P_t;x)=\sum_i\mu(B_t;x_i)\): the upper bound follows at every index, and powers put any finite list of lower approximations at a common Cartier index. A common sufficiently very general \(x\) for a chosen countable sequence of \(t\) satisfies informed-a R004 Theorem 2 on all \(k\) factors. Their volumes tend to the positive number \((v/\gamma_k)^{1/k}\). It follows that
\[
 \frac{\varepsilon(P_t;x)}{\rho_t}\longrightarrow \gamma_k^{-1/(2k)},
 \qquad
 \frac{\mu(P_t;x)}{\rho_t}\longrightarrow k\gamma_k^{-1/(2k)}.
\]
For two factors the constants are \(6^{-1/4}\) and \(2\cdot6^{-1/4}\). The strict one-sided inequalities above are independent of the scalar limit theorem being audited.

There is no effective klt boundary \(\Theta\) with \(K_X+\Theta\equiv0\) on this fixed source. Restrict such a hypothetical pair to a sufficiently general smooth factor fibre of the projection omitting one factor. Generic smoothness on a log resolution gives an effective klt restricted boundary by adjunction over the smooth base open. Its numerical adjoint is zero on that surface. Its intersection with \(M\) forces every component into the two sections above, and intersection with a ruling fibre forces their coefficients to add to two, impossible for a klt boundary. Thus this proves the need for a stronger subvariety hypothesis in the general-nef/dlt scalar statement. It leaves the original klt-CY question open.

The ruled-surface input and scalar theorem are in the exact R004 normalized-jet body, SHA-256 fb6efd5f0befbab8433b3628526572c9f730762bc9dd23db5ddb8286d827ded5. Independent review and source identities are in this line's review_normalized_jets_r005.md.

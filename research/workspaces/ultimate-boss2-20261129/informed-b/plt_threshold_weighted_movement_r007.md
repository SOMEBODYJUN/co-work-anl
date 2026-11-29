# Movement from a single log canonical place of a weighted divisor

Boss2, informed-b, dispatch 007. Candidate local theorem over the complex numbers.

## The threshold criterion

Let \(X\) be a normal projective variety of dimension \(n\ge2\), let \((X,\Delta)\) be klt with effective rational boundary, and suppose \(K_X+\Delta\sim_{\mathbb Q}0\). Let \(W=\sum m_iP_i\) be a nonzero effective nef rational Cartier divisor, meaning a \(\mathbb Q\)-Cartier \(\mathbb Q\)-divisor, of numerical dimension one. The \(P_i\) are distinct and the \(m_i\) are positive. Write \(c=\operatorname{lct}(X,\Delta;W)\).

**Theorem.** Suppose \((X,\Delta+cW)\) has exactly one log canonical place. Then \(\kappa(W)=1\) and the nef dimension \(n(W)\) is one. If \(H^1(X,\mathcal O_X)=0\), then \(W\) is semiample. The place can be exceptional over \(X\), and neither reduced support nor finite order of its normal line enters the assumptions.

A place here is a divisorial valuation up to equality as a valuation, with log discrepancy zero. Several distinct places can share a center on \(X\). The hypothesis counts places. At a log smooth point of the problem with \(\Delta=0\), it holds whenever the simple normal crossings support has a unique component of greatest multiplicity. The criterion also sees some thresholds below the reciprocals of all the component multiplicities.

### Restriction of the nef class

Fix a very ample divisor \(H\). Since \(W\) is nef and \(\nu(W)=1\),
\[
  0=W^2H^{n-2}
    =\sum_i m_i\, W P_i H^{n-2}.
\]
Every summand is nonnegative. On the finite normalization \(P_i^\nu\), the nef pullback of \(W|_{P_i}\) thus has zero intersection against \((H|_{P_i^\nu})^{n-2}\). A nef divisor \(L\) on a projective \(d\)-fold with \(L A^{d-1}=0\) for \(A\) ample has degree zero on every curve. For \(d\ge2\), intersect \(d-1\) general hypersurfaces in a large common very ample multiple of \(A\) containing a given curve. Their intersection is an effective curve cycle containing that curve with positive multiplicity. Such hypersurfaces can be chosen to cut properly by global generation of the ideal sheaf twisted by a sufficiently large multiple. The one-dimensional assertion is the degree computation itself. This proves numerical triviality on the normalization and on every curve contained in \(P_i\), by lifting a dominating curve and taking its positive finite degree.

### Extraction, adjunction and extension

A log resolution computes \(0<c<\infty\) as a rational minimum. The threshold pair is lc and fails to be klt. Take a projective crepant \(\mathbb Q\)-factorial dlt modification \(p:Y\to X\) on which every exceptional prime has discrepancy \(-1\) for this pair. The strict transform contributes its original coefficients and the exceptional primes have coefficient one in the boundary. The modification exists for an lc pair by Fujino's dlt blow-up theorem. A non-klt crepant dlt model has nonempty round-down. Every component gives a log canonical place. Hence its round-down is a single prime \(S\), the unique place in the hypothesis. In particular, this also extracts the place when it is exceptional. Since no other divisor over \(Y\) can have discrepancy \(-1\), the pair is plt and \(S\) is normal. Write
\[
 K_Y+S+B=p^*(K_X+\Delta+cW)
          \sim_{\mathbb Q} c\,p^*W .
\]
This adjoint is nef. The displayed representative \(D=c\,p^*W\) is effective. Its strict-transform components are in the boundary, as are all exceptional components. The coefficient of \(S\) in \(p^*W\) is positive: the place has positive log discrepancy for \((X,\Delta)\), and its discrepancy becomes zero on adding \(cW\). Thus \(S\subset\operatorname{Supp}D\subset\operatorname{Supp}(S+B)\).

The center \(p(S)\) is contained in \(\operatorname{Supp}W\). The projection formula and the restriction computation give \((p^*W)|_S\equiv0\). This includes curves contracted by \(p\) and those mapping onto curves in a component of \(W\). Plt adjunction gives a projective klt rational pair \((S,B_S)\) with \(K_S+B_S=(K_Y+S+B)|_S\) up to the usual adjunction equivalence. Gongyo's numerical-zero theorem therefore gives \(K_S+B_S\sim_{\mathbb Q}0\). A sufficiently divisible multiple has a nowhere-vanishing section on \(S\).

Apply Demailly–Hacon–Păun, Corollary 1.8, to the nef plt pair \(K_Y+S+B\), the prime \(S\), and precisely the effective representative \(D\) above. For every sufficiently divisible \(m\) the restriction from \(Y\) to \(S\) is surjective. This is the corollary for a plt pair; its proof transfers through a resolution, whereas the preceding Theorem 1.7 is stated on a smooth log resolution. Lift the section on \(S\) to \(Y\). The section cutting out \(mD\) vanishes on \(S\). The two are independent in the same linear system after clearing the stated rational linear equivalence. Since \(p_*\mathcal O_Y=\mathcal O_X\), the divisible Cartier multiple \(mcW\) has at least two sections on \(X\). Common further multiples also give two sections. In particular \(\kappa(W)\ge1\), and \(\kappa(W)\le\nu(W)=1\) for a nef divisor. This proof uses only abundance in numerical dimension zero on \(S\).

### From two sections to the nef reduction

For completeness the passage to nef dimension and semiampleness can be made on a smooth resolution, without assuming \(\mathbb Q\)-factoriality of \(X\). Write \(\mu:V\to X\) for such a resolution and \(L=\mu^*W\). Nef numerical dimension is preserved by birational pullback. Directly, for an ample \(A\) on \(V\), some \(k\mu^*H-A\) is effective since \(\mu^*H\) is big. Intersecting this difference with products of the nef \(L,A,k\mu^*H\) shows \(0\le L^2 A^{n-2}\le L^2(k\mu^*H)^{n-2}=0\). The nonzero effective divisor \(L\) has positive ample degree. Take two distinct effective members \(D_0,D_1\in|aL|\) for a common Cartier multiple, subtract the componentwise minimum \(F\), and put \(M_j=D_j-F\). These are nonzero linearly equivalent effective Cartier divisors without a shared component. Since \(L D_j A^{n-2}=0\) and \(L\) is nef, both \(M_j\) are orthogonal to \(L\) for the form \(q(U,V)=UV A^{n-2}\).

By the Hodge index theorem on the smooth \(V\), \(q\) has signature \((1,\rho(V)-1)\). The orthogonal complement of its nonzero isotropic vector \(L\) is negative semidefinite, with radical \(\mathbb R L\). Consequently
\[
  0\le M_0M_1A^{n-2}=q(M_0,M_0)\le0.
\]
The first inequality follows by proper intersection. Equality implies \(M_0\equiv\lambda L\) for \(\lambda>0\). Intersection against \(A^{n-1}\) shows \(\lambda\in\mathbb Q\). The divisors \(M_0,M_1\) have empty common support intersection. Indeed, a nonempty intersection of these effective Cartier divisors with no common prime would have a codimension-two component of positive ample degree. Their two sections therefore give a morphism \(g:V\to\mathbb P^1\) with \(\mathcal O_V(M_0)=g^*\mathcal O(1)\). A curve has \(L\)-degree zero exactly when its image under \(g\) is a point. The Stein factorization is the nef reduction on \(V\), and its birational transfer through \(\mu\) gives \(n(W)=1\). Equivalently, on the common open set every general fibre is covered by curves of \(W\)-degree zero, giving \(n(W)\le1\), while \(\nu(W)=1\le n(W)\).

If \(H^1(X,\mathcal O_X)=0\), klt singularities are rational and \(H^1(V,\mathcal O_V)=0\). A numerically trivial line bundle on \(V\) is then torsion, since \(\operatorname{Pic}^0(V)\) is zero and the torsion of its Néron–Severi group is finite. Clearing the rational proportionality yields positive integers \(a',b'\) with \(a'L\sim b'M_0\). This multiple is generated on \(V\) and descends as a generated multiple of \(W\) by the projection formula and surjectivity of \(\mu\). This proves the theorem.

### Two threshold tests

If \(X\) is smooth and \(W\) has simple normal crossings support with a unique largest coefficient \(M\), then \(c=1/M\). The threshold boundary has exactly one coefficient equal to one. A log smooth pair with all the remaining coefficients strictly below one is plt along its single floor component. This allows arbitrary positive rational weights, any number of other components, and all their allowed transverse intersections.

For a place whose center has codimension two, take the minimal elliptic K3 surface with section given by \(y^2=x^3+g\) over \(\mathbb P^1\), with fundamental line bundle \(\mathcal O(2)\) and \(g\in H^0(\mathbb P^1,\mathcal O(12))\) vanishing at twelve distinct points. The Weierstrass model is smooth along each cuspidal fibre, since \(g\) is a local parameter there. The canonical bundle formula gives \(K_X=0\) and \(R^1f_*\mathcal O_X=\mathcal O(-2)\) gives \(q(X)=0\). Choose one cusp fibre \(F\) and let \(W=mF\). Near its cusp its equation in smooth surface coordinates is \(y^2-x^3=0\). Blowing up the cusp, then the tangency point of the strict transform and the exceptional curve, then the resulting triple point gives a log resolution. The three exceptional pairs (log discrepancy, order of \(F\)) are \((2,2),(3,3),(5,6)\). The strict transform gives \((1,1)\). At \(c=5/(6m)\) there is one coefficient-one exceptional prime and all other coefficients are smaller. Subsequent resolutions create no further zero-discrepancy places. Thus the criterion applies despite \((X,F)\) failing to be lc, in agreement with the actual fibration. Pullback to a product with a smooth projective \(K\)-trivial, \(q=0\) variety preserves this calculation.

## A precise obstruction to separating tied components by changing weights

Assume now \(X\) is projective and \(\mathbb Q\)-factorial, the support of \(W\) is connected and \(H\) is very ample. For every effective rational divisor \(D=\sum u_iP_i\) on these same components, allowing zero coefficients, put
\[
  t=\min_i \frac{u_i}{m_i},\qquad E=D-tW.
\]
The divisorial Zariski decomposition on \(X\) has \(N_\sigma(D)=E\) and \(P_\sigma(D)=tW\). This statement concerns prime divisors on \(X\). It imposes no normal-order or log-smoothness condition.

Indeed \(G_{ij}=P_iP_jH^{n-2}\) is symmetric with nonnegative off-diagonal entries. The graph of positive off-diagonal entries is connected, since distinct meeting effective \(\mathbb Q\)-Cartier divisors have a codimension-two intersection of positive degree. The restriction calculation gives \(Gm=0\). Hence
\[
  x^tGx=-\sum_{i<j}G_{ij}m_i m_j
                (x_i/m_i-x_j/m_j)^2 .
\]
For each nonempty proper index set \(J\), the principal submatrix \(G_J\) is negative definite and \(G_J^{-1}\) has nonpositive entries. For the latter, suppose \((-G_J)z\ge0\), extend \(z\) by zero outside \(J\), and consider a negative minimum of \(z_i/m_i\). Its row of \(-Gz\) equals \(\sum_{k\ne i}G_{ik}m_k(z_i/m_i-z_k/m_k)\le0\). Equality propagates to every neighbor, contradicting connectedness and the zero outside \(J\). Thus \(z\ge0\).

Let \(J=\operatorname{Supp}E\) as an index set and write \(e_i=u_i-tm_i\). If \(J\) is empty, \(D=tW\) is nef and its negative part vanishes. Otherwise \(J\) is proper. For any effective representative \(D_\epsilon\sim_{\mathbb Q}D+\epsilon H\), decompose \(D_\epsilon=\sum c_iP_i+B'\) where \(B'\) contains none of these primes. Intersect with \(P_iH^{n-2}\) for \(i\in J\). Since \(Gm=0\), \(c_i\ge0\), and \(B'P_iH^{n-2}\ge0\), this gives \(G_J(e_J-c_J)\ge-\epsilon h\), where \(h_i=P_iH^{n-1}>0\). Multiplication by the nonpositive inverse gives \(e_J-c_J\le-\epsilon G_J^{-1}h\). This lower bound on all \(c_i\) survives \(\epsilon\downarrow0\). Conversely \(tW+\epsilon H\) is ample for rational \(\epsilon>0\). A sufficiently divisible very ample representative divided by its degree avoids every specified prime, as well as any one additional prime. Adding \(E\) gives the reverse \(\sigma\)-bounds for all primes on \(X\). This proves the formula.

For the application take \(K_X\sim_{\mathbb Q}0\), normalize by \(M=\max_i m_i\), and suppose distinct components \(S=P_s,P_j\) both have weight \(M\). If \(u_s=1\) is kept while \(u_j<1\), then \(t<1/M\) and
\[
   \sigma_S(K_X+D)=1-Mt>0 .
\]
In particular, trying to create a single plt floor by lowering the other tied coefficients on the old support puts the retained floor in the negative part of its new adjoint. This violates an explicit hypothesis even of Demailly–Hacon–Păun's non-nef Theorem 1.7. The computation applies on a hypothetical rigid source with connected support as well as on a moving ray. It gives an obstruction to this weight adjustment and leaves other constructions open.

## Sources and scope

- O. Fujino, *Fundamental theorems for the log minimal model program*, Theorem 10.4, on dlt blow-ups. https://www.math.kyoto-u.ac.jp/~fujino/2011-47-03-03.pdf
- Y. Gongyo, *Abundance theorem for numerically trivial log canonical divisors of semi-log canonical pairs*, Theorem 1.2 for the normal projective pair after adjunction. https://www.ms.u-tokyo.ac.jp/~gongyo/papers/abundance_sub6.pdf
- J.-P. Demailly, C. Hacon, M. Păun, *Extension theorems, non-vanishing and the existence of good minimal models*, Corollary 1.8 and its proof, and Theorem 1.7 with §2.1 for the negative part. https://www-fourier.univ-grenoble-alpes.fr/~demailly/source_files/dhp/dhp_final_corr.pdf
- K. Kodaira, *On compact analytic surfaces II*, Ann. of Math. 77 (1963), 563–626, Theorem 6.2; the cusp calculation above is explicit. https://doi.org/10.2307/1970131

On the absolute reduced problem a putative rigid class with full nef dimension must have at least two threshold places. No argument supplies uniqueness of the place for arbitrary coefficients, or proves that all the remaining thresholds can be replaced by plt thresholds with a nef supported adjoint. The full covered residual \(H^1\) is unrestricted by the proof. The general motion of a rigid numerical-dimension-one divisor and the original arbitrary-dimensional A, B and C stay open.

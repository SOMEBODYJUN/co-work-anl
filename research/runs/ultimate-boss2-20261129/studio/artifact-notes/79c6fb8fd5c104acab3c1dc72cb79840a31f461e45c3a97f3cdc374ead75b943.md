# Real coefficients, unchanged threshold places and contractions from a big centre

**A009 mathematical manuscript.** This proves a simultaneous rational approximation on the original model followed, in the absolute case, by a real version of the big-centre theorem. The rational approximation uses Fujino's stated Shokurov polytope and elementary convexity. The absolute final step uses the separate A009/Main rational threshold result. No semiampleness input goes into the construction of the approximating rational divisors.

## 1. A relative approximation with exact support

Over \(\mathbb C\), let \(f:X\to S\) be a projective surjective morphism of varieties, \(X\) normal and quasi-projective, \((X,\Delta)\) klt with effective real boundary, \(K_X+\Delta\equiv_S0\). Let \(W\ne0\) be an actual effective real Cartier real Weil divisor, nef over \(S\). The mission's finite positive real combinations of effective Cartier divisors satisfy this condition. Neither \(X\) being Q-factorial nor connectedness of the fibres is needed for the following approximation. The threshold \(c=\operatorname{lct}(X,\Delta;W)\) is the ordinary global real threshold, including horizontal and vertical divisorial valuations. It is positive and finite by a log resolution of the finite supports. Set \(V=cW\).

**Proposition.** There exist a finite number of positive real weights \(\lambda_j\) summing to one and effective rational pairs of divisors \((\Delta_j,V_j)\), as close as desired to \((\Delta,V)\) on the fixed coefficient spaces, such that
\[
 (\Delta,V)=\sum_j\lambda_j(\Delta_j,V_j)
 \quad\text{as actual real Weil divisors}.
 \tag{1}
\]
Each \(\Delta_j\) has the original boundary support, is klt with \(K_X+\Delta_j\) Q-Cartier and numerically trivial over \(S\). Each \(V_j\) is Q-Cartier, relatively nef and has the full support of \(W\). Its threshold with respect to \((X,\Delta_j)\) is exactly one. All pairs \((X,\Delta_j+V_j)\) have the same set of divisorial log canonical places as \((X,\Delta+V)\). In particular the reduced non-klt loci are identical.

For every integral projective subvariety \(P\) contained in a fibre of \(f\),
\[
 \nu(V_j|_P)=\nu(W|_P)
 \quad\text{for every }j .
 \tag{2}
\]
This includes simultaneous agreement on all contracted curve-degree zeros. For \(S\) a point it includes every projective subvariety of \(X\), in particular \(X\) itself. For \(W=0\) the cone statement below holds separately, without introducing a threshold.

**Proof.** Let \(U\) and \(V_0\) be the rational coefficient spaces on the primes occurring in \(\Delta\) and in \(W\), respectively. If a prime occurs in both, retain two distinct input coordinates. The addition map to the finite rational Weil space on their union is rational linear. For the normal \(X\) the conductor is empty, \(X\) is \(S_2\) and regular in codimension one. Fujino §6.6 applies to precisely this fixed reduced supporting Weil divisor and projective \(f\). The set of coefficients \(B\) giving an lc pair with \(K_X+B\) real Cartier and \(f\)-nef is a rational polytope. The theorem uses the lengths of negative extremal rays and does not require each supporting prime to be Q-Cartier. Apply it to the total boundary \(d+v\) by inverse image under addition. [Fujino, *Fundamental theorems for semi log canonical pairs*, §6.6](https://www.math.kyoto-u.ac.jp/~fujino/fund-slc-AG3.pdf)

Also impose \(d,v\ge0\), \((X,d)\) lc, \(K_X+d\) real Cartier and \(K_X+d\equiv_S0\). The finite Weil coefficient space on which a Weil combination is real Cartier is a rational subspace (affine when the coefficient of \(K_X\) is fixed equal to one). Indeed at each local ring take the kernel after mapping to its rational local divisor class group. In finite dimension their common kernel is the intersection of finitely many, so extension of scalars commutes with the intersection. A rational point is locally Q-Cartier whose local indices are cleared by a common integer on a finite open cover. The conditions on degrees on contracted curves are also rational linear equations on the resulting domain, again cut out by a finite subfamily. On a fixed log resolution of the union of supports, lc is given by finitely many rational affine inequalities on that domain. This verifies the asserted rational equations even when \(K_X\) itself is not Q-Cartier. [Fujino, Lemma 18.1 and proof](https://www.math.kyoto-u.ac.jp/~fujino/2011-47-03-03.pdf) · [Literal rational Cartier-space check for numerical dimension one](../informed-b/actual_real_numerical_one_fibres_r008.md)

On that same resolution, impose equality to one for every boundary coefficient attaining one at \(d+v=\Delta+V\). Include all strict and exceptional components of the log pullback on this resolution. These are rational affine equalities on the Cartier domain. The resulting feasible set \(Q\) is a rational polytope: the nonnegative coefficient bounds for \(d+v\) also bound both input vectors. It contains \(p=(\Delta,V)\). On \(Q\), \(v\) is real Cartier as a difference of adjoints, and is nef over \(S\) by the neutral numerical condition for \(K_X+d\). Let \(F\) be the smallest face of \(Q\) containing \(p\). Inside its rational affine span choose a rational box around \(p\) so small that every vertex belongs to \(\operatorname{relint}F\); for a zero-dimensional face \(p\) is itself rational. Choose it small enough that all original positive coefficients, all the strict klt inequalities for \(d\) and all strictly subunit log coefficients of \(d+v\) persist. The positive product interpolation weights on this box give (1) by coordinates. The vertices \((\Delta_j,V_j)\) are rational and satisfy every claimed positivity, Cartier, nefness and neutrality condition.

On the common SNC resolution the threshold subpairs have precisely the same coefficient-one primes. No valuation with zero discrepancy for a log-smooth subpair with coefficients at most one has centre outside the strata of the reduced coefficient-one divisor. More precisely its centre is a stratum; subtracting the other, strictly subunit, component coefficients cannot affect such a valuation, since no such component contains the generic point of a floor stratum in SNC coordinates. This follows as well by first raising all components of the SNC support to one: at the generic point of a centre a smooth pair has log discrepancy at least the sum of the orders of any regular parameters defining components through that point, completed to parameters for the centre. If an additional parameter is needed for the centre or a strictly subunit component has positive order, its original log discrepancy is strictly positive. Thus at every zero place the orders of all originally nonfloor components vanish and its log discrepancy depends only on the common floor, for all our subpairs. This works with negative crepant coefficients too. Crepancy transfers the equality of place sets downstairs. Since each \(\Delta_j\) is klt and \(V_j\) effective, any common coefficient-one place has positive order on \(V_j\); the threshold equals one.

For (2), any two points of \(\operatorname{relint}F\) each occur with positive weight in a segment joining the other to a third point of \(F\), by extending the segment a small distance beyond each. Their divisor coordinates are therefore each at least a positive multiple of the other in the sense of **relative nef differences**. Restrict to any fibre subvariety \(P\); for \(A,B\) those two nef restrictions one can write \(A=\alpha B+M\), \(B=\beta A+N\) with \(\alpha,\beta>0\) and \(M,N\) nef. For any ample \(H_P\), any \(0\le l\le\dim P\), nef intersection positivity yields
\[
 A^lH_P^{\dim P-l}\ge\alpha^l B^lH_P^{\dim P-l},\qquad
 B^lH_P^{\dim P-l}\ge\beta^l A^lH_P^{\dim P-l}.
\]
The vanishing pattern and hence numerical dimensions agree for every \(P\), all at once. Scaling \(V=cW\) is harmless. There is no choice of approximation depending on \(P\).

In particular, on this relative klt numerical Calabi–Yau input,
\[
 \operatorname{Nef}(X/S)\cap\operatorname{Eff}(X/S)
 =
 \operatorname{Cone}_{\mathbb R_{\ge0}}\!\left\{[M]:
      M\ \text{effective integral Cartier and nef over }S\right\}.
 \tag{3}
\]
For the nontrivial inclusion choose a defining actual effective representative of the class, use (1), and clear each rational Cartier index. This records a consequence of the known nef-boundary polytope; it does not assert finiteness of the generating rays. It also gives no equality with the convex hull of **all** rational nef classes in the absence of rational numerical nonvanishing. The polytope in this proof depends on the given finite supporting divisor.

## 2. Absolute real divisors and a big threshold centre

Now let \(S\) be a point and \(k=\nu(W)>0\). Suppose \(Z\) is an irreducible component of \(\operatorname{Nklt}(X,\Delta+cW)_{\rm red}\) of dimension \(r\) with \(W^r[Z]>0\), using degree one at a point. Every rational summand of (1) qualifies for the rational big-centre theorem: the same \(Z\) is a maximal threshold component, \(V_j|_Z\) is nef and big by (2), \(K_X+\Delta_j\sim_{\mathbb Q}0\) by Gongyo, and \(\nu(V_j)=k\). Thus
\[
              \kappa(X,V_j)\ge r+1 \quad\text{for every }j .
 \tag{4}
\]
This also implies a growth statement for the specified real \(W\) itself. For fixed \(j\), write \(a_j=\lambda_j/c>0\). The rational result gives a positive integer \(q_j\) making \(q_jV_j\) integral Cartier and \(h^0(X,hq_jV_j)\ge b h^{r+1}\) for all sufficiently large \(h\), after taking a Veronese. For \(m\ge1\), \(h_m=\lfloor ma_j/q_j\rfloor\) satisfies
\[
 \lfloor mW\rfloor\ge h_m q_j V_j
\]
as integral Weil divisors. The effective remainder gives an inclusion of their divisorial sheaves on normal \(X\). Hence for some \(b'>0\) and all sufficiently large \(m\),
\[
 h^0\!\left(X,\mathcal O_X(\lfloor mW\rfloor)\right)\ \ge\ b'm^{r+1}.
 \tag{5}
\]
No invariance of the particular floor operation under arbitrary numerical or real-linear replacement is being used. [Gongyo, Theorem 1.2](https://www.ms.u-tokyo.ac.jp/~gongyo/papers/abundance_sub6.pdf) · [Rational big-centre theorem and quantitative proof](threshold_big_centres_section_growth_r009.md)

**If \(r=k-1\)**, every \(V_j\) is semiample by that rational theorem. Take generated Cartier multiples \(q_jV_j\) and let \(g:X\to B\) be the connected-fibre factor of their product projective morphism. The image of the product has dimension \(k\): the sum of the generated \(q_jV_j\) has the same numerical dimension as \(W\), because it and \(W=\sum a_jV_j\) bound each other by positive multiples with nef remainders. The sum is the pullback of the very ample Segre hyperplane on the product, whose restriction to its image is ample. The dimension of the image equals the nef numerical dimension of that pullback by projective slicing. The finite Stein map preserves dimension; \(B\) is normal projective.

Let \(h_j:B\to\mathbf P^{N_j}\) be the projections and let \(H_j\) be the hyperplane corresponding to the canonical section of \(q_jV_j\) in the complete generated linear system. No \(h_j(B)\) is contained in its \(H_j\), since the canonical section is nonzero. There is equality of Cartier divisors on \(X\),
\[
  q_jV_j=g^*h_j^*H_j.
\]
Consequently the **given divisor**, including its coefficients, satisfies
\[
 W=g^*A_{\mathbb R},\qquad
 A_{\mathbb R}=\sum_j(a_j/q_j)\,h_j^*H_j\ \text{effective and ample on }B .
\]
Indeed the weighted external hyperplanes on the product form an ample real divisor. Its restriction to the integral image remains ample, as does its finite pullback to the Stein target. Individual coordinate pullbacks on \(B\) may have higher-dimensional fibres and need not be ample. Their positive sum has the needed ampleness. This gives a connected \(k\)-dimensional contraction and real semiampleness for this one class. For \(r<k-1\) only (4)–(5) are proved by this argument.

For \(k=2\) the hypothesis again asks for a one-dimensional maximal threshold component of positive \(W\)-degree. No lower-dimensional abundance, general nonvanishing, global uniform list of supports, or regularity of the ambient metric along the centre is assumed. The equalities of coefficient vectors in (1) and of zero places do not say the original group preserving the coefficients of \(\Delta\) preserves each approximating \(\Delta_j\). This construction supplies no finite list of contractions up to that group, no relative analytic extension from the threshold, no ordinary domain for either full effective cone, and no proof of the two general unmarked finiteness assertions.

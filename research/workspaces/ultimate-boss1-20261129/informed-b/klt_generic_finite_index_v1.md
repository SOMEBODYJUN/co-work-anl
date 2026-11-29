# Finite-index extension from the generic fibre of a klt Calabi–Yau fibration

Boss1, informed-b, dispatch 001. Isolated proof for nonauthor challenge. No assumption on a cone, an MMP for perturbations, or the fibre dimension enters the lemma. No claim of priority.

## Statement

Let \(f:X\to S\) be a surjective projective morphism of complex normal integral quasiprojective varieties with connected fibres, \(X\) \(\mathbb Q\)-factorial, \(\Delta\ge0\) an \(\mathbb R\)-boundary, \((X,\Delta)\) klt, and \(K_X+\Delta\equiv_S0\). Set \(k=\mathbb C(S)\), \(F=X_\eta\). Assume \(F\) geometrically integral, geometrically normal and \((F_{\bar k},\Delta_{\bar k})\) klt. These properties hold for the generic fibre here (connected Stein factorization in characteristic zero, generic smoothness on a log resolution and restriction of the discrepancy formula). Write \({\rm PsAut}_{=}\) for maps that preserve the boundary **with coefficients** and are isomorphisms in codimension one. The restriction inclusion
\[
 {\rm PsAut}_{=}(X/S,\Delta)\longrightarrow {\rm PsAut}_{=}(F/k,\Delta_\eta)
\]
has finite-index image. The maps in both groups act over the identity of the indicated base. In the following proof the setwise stabilizer of an explicitly described finite set of exceptional valuations is exactly this image. The same finite-index conclusion holds for the support-preserving convention by comparison of the two finite permutations of boundary components. This concerns the groups of actual maps before taking their linear numerical images.

### 1. A rational volume form with controlled scalar

First suppose \(\Delta\) rational. Hacon–Xu, Corollary 1.6 in arXiv:1107.4149v2, gives \(K_X+\Delta\sim_{\mathbb Q,S}0\) for the projective morphism and the rational klt pair. After clearing denominators take \(r>0\), a Cartier divisor \(B\) on \(S\), and a nonzero rational absolute \(r\)-pluricanonical form \(\Phi\) on \(X\) with
\[
 {\rm div}_X(\Phi)+r\Delta=f^*B.                                           \tag{1}
\]
For the base-local interpretation of relative linear triviality choose a multiple on a finite open cover. Trivializations of \(\mathcal O_X(r(K_X+\Delta))\) on inverse images differ by units on the corresponding overlaps and these units descend via \(f_*\mathcal O_X=\mathcal O_S\). Thus the invertible sheaf descends to \(S\). A rational section of the descended sheaf gives (1) after changing the rational form.

Let \(J={\rm PsAut}_{=}(F/k,\Delta_\eta)\). Choose a generator \(\theta\) of the rational top differentials of \(k/\mathbb C\). Dividing \(\Phi\) by the \(r\)th power of \(\theta\) in the canonical determinant isomorphism for differentials produces a relative rational \(r\)-pluriform \(\phi\) with \({\rm div}_F(\phi)+r\Delta_\eta=0\). For \(g\in J\), this equation also holds for \(g^*\phi\), as checked at the generic points of prime divisors. Hence \(g^*\phi=\lambda_g\phi\) for \(\lambda_g\in k^*\), since \(F\) is normal, proper and geometrically integral. This equation already proves log crepancy **over \(k\)** on a common resolution, since all valuations on models over \(F\) are trivial on \(k^*\). The same argument after base change puts \(g_{\bar k}\) in the geometric B-birational group. Apply Fujino–Gongyo, Theorem 1.1 (or Corollary 3.10), to \((F_{\bar k},\Delta_{\bar k})\), which is projective klt with \(r(K_F+\Delta_\eta)\) linearly trivial. Their complex result applies by an abstract field isomorphism \(\bar k\simeq\mathbb C\) (same transcendence degree over \(\mathbb Q\)); linear base change carries the one-dimensional representation to its scalar extension. It follows that \(\lambda_g\) is a root of unity and belongs to the original constant field \(\mathbb C\). Since \(g\) fixes \(k\), the determinant isomorphism gives \(g^*\Phi=\lambda_g\Phi\) on the absolute field as well.

Let \(v\) be any normalized divisorial valuation over \(X\) and write \(A(v)\) for the log discrepancy, which is \(1-\operatorname{coeff}_D\Delta\) for \(v=\operatorname{ord}_D\) on \(X\). For a smooth model on which \(v\) is a divisor, (1) gives
\[
 A(v)=1+\frac{\operatorname{ord}_v(\Phi)-v(f^*B)}r.                       \tag{2}
\]
The order of the form is invariant under transport by \(g\), by functoriality of top forms on the valuation model and \(\lambda_g\in\mathbb C^*\). For the second term take a local Cartier equation for \(B\) at the centre of \(v\) on \(S\). Transport fixes this local rational function and \(v|_k\), hence fixes its value. The transported valuation still has a centre on \(X\) by properness over \(S\). Thus \(A(gv)=A(v)\) for every \(g\in J\).

### 2. The finite set and the role of the generic pseudo-isomorphism

Write \(\mathcal D_X\) for valuations of prime divisors on \(X\) and
\[
 \mathcal E=\{v\text{ exceptional over }X:A(v)\le1\}.
\]
The set \(\mathcal E\) is finite for a fixed klt pair. Kollár–Mori, Proposition 2.36(2), gives this with the inclusive endpoint: in the discrepancy convention \(a=A-1\) it is \(a\le0\). Chan et al., *The minimal model program for b-log canonical divisors and applications*, Proposition 2.31, proof, explicitly takes **all** such exceptional divisors, including \(a=0\), as a finite set. The discarded horizontal prime divisors with log discrepancy \(1\) are generally infinite; they have not been counted as exceptional. Effectivity makes
\[
 \{v:A(v)\le1\}=\mathcal D_X\ \sqcup\ \mathcal E.                          \tag{3}
\]

Consider the orbit of a member \(v\in\mathcal E\).
* If its centre dominates \(S\), \(v\) is trivial on \(k^*\). On a model carrying \(v\), localizing at \(\eta\) makes it a prime divisor over \(F\). Codimension of a horizontal centre is preserved by passage to the generic fibre, by the dimension formula. Its centre on \(F\) has codimension at least two. The genuine pseudo-isomorphism \(g\) of \(F\) permutes its prime-divisor valuations, as does \(g^{-1}\). An exceptional valuation over \(F\) therefore stays exceptional over \(F\), hence exceptional over \(X\). By (2) its entire \(J\)-orbit lies in \(\mathcal E\).
* Otherwise let \(Z=\overline{c_S(v)}\subsetneq S\). The restricted valuation ring on \(k\) has this unique centre on the separated variety \(S\), and remains identical under \(J\). If \(gv\) is exceptional then it belongs to \(\mathcal E\) by (2). Otherwise \(gv=\operatorname{ord}_D\) for an \(X\)-prime divisor with \(\overline{f(D)}=Z\). Every such \(D\) is an irreducible component of \(f^{-1}(Z)\): this is a proper closed subset of integral \(X\), and \(D\) already has codimension one. Noetherianity gives only finitely many such components, regardless of \(\operatorname{codim}_S Z\).

Consequently \(\Omega=J\mathcal E\) is a finite \(J\)-set. For the abelian generic fibre with zero boundary the horizontal case is empty because a smooth variety with zero boundary is terminal. In other fibres the horizontal argument uses pseudo-isomorphism, without either regularity or generic terminality.

### 3. Characterizing the actual subgroup

Let \(J'=\operatorname{Stab}_{J}(\mathcal E)\). It has finite index, since its defining subset lies inside the finite permutation set \(\Omega\). By (2) and (3), \(g\in J'\) permutes \(\mathcal D_X\). A birational map of normal projective-over-\(S\) varieties regular at the generic points of all prime divisors, sending these points to prime divisors and doing the same for its inverse, is an isomorphism in codimension one. Indeed the valuative criterion provides regularity at those codimension-one points, their local rings are identified DVRs, and the isomorphism locus contains all of them. The associated transformation of \(K(X)\) fixes \(k\), so this is over \(S\). Equation (2) at each \(X\)-prime recovers its boundary coefficient, giving \(g_*\Delta=\Delta\). Conversely a relative coefficient-preserving pseudo-isomorphism restricts to \(J\), permutes \(\mathcal D_X\), and preserves (3), hence stabilizes \(\mathcal E\). Generic restriction is injective because the function fields coincide. This proves the exact assertion.

For \(\mathbb R\)-coefficients, in the fixed support of \(\Delta\) take rational coefficients in the affine subspace specifying \(K_X+\Delta_0\equiv_S0\) and imposing equality for every pair of original equal coefficients. The numerical relations are rational by \(\mathbb Q\)-factoriality and finite dimensionality of the relative numerical space. Positivity, klt on this support, and distinctness of each pair of originally distinct coefficients are open, so choose rational \(\Delta_0\) with exactly the original equality pattern there. The coefficient-preserving groups for \(\Delta_0\) and \(\Delta\) agree on \(X\) and on \(F\); generic prime divisors in their support correspond to the horizontal components on \(X\). Apply the rational proof using \(\mathcal E\) **of this chosen working pair**. For support preservation, the coefficient-preserving subgroup has finite index in the group preserving the support both on the generic fibre and upstairs. The restriction of the larger group contains the finite-index image already proved. For an arbitrary support-preserving generic map, crepancy in (2) was proved only in its coefficient-preserving subgroup.

## Evidence, comparison and limits

* The source on small discrepancies explicitly includes the endpoint \(a=0\) in the proof of Proposition 2.31. [Chan et al., author-hosted typeset article](https://web.maths.unsw.edu.au/~danielch/paper/brauermmp.pdf).
* Rational adjoint relative linear triviality uses Corollary 1.6. [Hacon–Xu v2](https://arxiv.org/pdf/1107.4149v2).
* Finiteness of the geometric pluricanonical action for a projective lc pair with semiample adjoint is Theorem 1.1. [Fujino–Gongyo, author-hosted final manuscript](https://www.math.kyoto-u.ac.jp/~fujino/fg-comp-final.pdf).
* Stark's thesis, Theorem 2.3.3, uses the related finite-index descent for vertical exceptional divisors on a terminalization in relative dimension one. [Author's university thesis](https://escholarship.org/content/qt2t5233pp/qt2t5233pp.pdf).

The statement identifies an actual subgroup up to finite index. It supplies neither a generic geometric cone cover nor a strong chamber on any degenerate cone; both remain independent proof obligations.

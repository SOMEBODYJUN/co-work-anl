# Finite threshold places and simultaneous extension from a disjoint floor

Boss2, informed-b, dispatch 007. This supplement strengthens the separate single-place manuscript. All pairs are defined over \(\mathbb C\).

## The finite-place theorem

Let \((X,\Delta)\) be a normal projective klt pair with rational boundary, \(K_X+\Delta\sim_{\mathbb Q}0\). Let \(W\ne0\) be an effective nef \(\mathbb Q\)-Cartier \(\mathbb Q\)-divisor with \(\nu(W)=1\). If \((X,\Delta+cW)\) at \(c=\operatorname{lct}(X,\Delta;W)\) has finitely many log canonical places, say \(s\), then
\[
  h^0(X,\mathcal O_X(mcW))\ \ge\ s+1
\]
for every sufficiently divisible positive \(m\). Furthermore \(W\) is semiample without an irregularity assumption. Its semiample morphism has one-dimensional image. Some or all of the \(s\) places may be exceptional over \(X\).

A place means a prime divisorial valuation of log discrepancy zero. A finite set of centers is a different condition. For example, an intersection of two coefficient-one divisors on a dlt model supports infinitely many such valuations.

### Reduction to a disjoint floor

Take a crepant dlt blow-up \(p:Y\to X\) of the threshold pair with every \(p\)-exceptional prime of discrepancy \(-1\). Write
\[
  L=K_Y+S+B=p^*(K_X+\Delta+cW)
   \sim_{\mathbb Q}D,\qquad D=c\,p^*W\ge0 .
\]
Here \(S\) is the reduced floor and \(B\) the fractional part. The threshold is rational, positive, attained, and the floor is nonempty. Every component of \(S\) occurs in \(D\), since its positive log discrepancy for the original klt pair becomes zero precisely on adding \(cW\). The divisor \(L\) is nef.

If two floor components met, the generic point of an irreducible component of their codimension-two intersection would be log smooth for the dlt pair. At that point blowing up the intersection of the two coefficient-one divisors creates a new coefficient-one exceptional divisor. Repeatedly blowing up its intersection with the strict transform of one of the original divisors gives infinitely many distinct zero-discrepancy valuations. Concretely the primitive rays \((1,k)\) have log discrepancy zero for all \(k\ge1\) in the transverse surface coordinates. These divisorial valuations over the generic point are also over \(X\) by crepancy. Thus the floor components are disjoint. A dlt pair with disjoint floor is plt, and its entire set of zero-discrepancy places consists of these divisors. We have \(S=\coprod_{j=1}^s S_j\) with normal \(S_j\).

For every weighted prime \(P\) in \(W\), \(W|_{P^\nu}\equiv0\): all the nonnegative summands in \(W^2H^{\dim X-2}=\sum_P\operatorname{mult}_P(W)\,WPH^{\dim X-2}\) vanish for ample \(H\). On the normalization a nef divisor of zero ample degree is numerically trivial; the restriction argument in the companion manuscript also proves this directly by complete intersections through a curve. This computation is for \(\dim X\ge2\). In dimension one the assertion of the theorem follows directly from \(W\) having positive degree and Riemann–Roch for sufficiently large multiples. Each \(S_j\) maps into \(\operatorname{Supp}W\), so \(L|_{S_j}\equiv0\) by the projection formula. Plt adjunction gives a projective klt rational pair \((S_j,B_j)\) with \(K_{S_j}+B_j\sim_{\mathbb Q}L|_{S_j}\). Gongyo's numerical-zero theorem gives \(L|_{S_j}\sim_{\mathbb Q}0\). Hence \(H^0(S,\mathcal O_S(mL))=\mathbb C^s\) for every sufficiently divisible \(m\).

### Simultaneous extension on the possibly singular plt model

We prove the restriction map \(H^0(Y,mL)\to H^0(S,mL)\) is surjective. For a smooth log-smooth plt model Chan–Choi's nef conclusion in §4.1 and Theorem 4.6.1 immediately applies. Their setup explicitly includes a disjoint union of floor primes. We give the resolution step for singular \(Y\) because positivity changes there.

Take a projective log resolution \(a:V\to Y\) of the total support of the boundary and \(D\), and write
\[
  M=K_V+T+C=a^*L+E .
\]
Here \(T=\coprod T_j\) is the union of strict transforms of \(S_j\). The divisors \(C,E\) are effective, have no common components with each other or \(T\), the coefficients of \(C\) are less than one, and \(E\) is \(a\)-exceptional. This follows by splitting the positive and negative coefficients in the crepant pullback and using plt to exclude any coefficient-one exceptional prime over \(Y\). All required supports are simple normal crossings, in particular that of \(D_V=a^*D+E\). The smooth pair \((V,T+C)\) is plt, \(M\sim_{\mathbb Q}D_V\) is pseudo-effective, and \(D_V\) contains each \(T_j\). The diminished base locus \(\mathbf B_-(M)\) lies in \(\operatorname{Supp}E\). For every ample \(A\) and rational \(\delta>0\), \(E\) plus a general effective representative of the ample \(a^*L+\delta A\) has class \(M+\delta A\) and avoids any prescribed point outside \(E\). Hence no \(T_j\) is contained in \(\mathbf B_-(M)\). This verifies the input conditions of Chan–Choi §4.1. Their Theorem 4.6.1 removes containment of the remaining terms of \(D_V\) in \(C\).

We use the general part of that theorem on \(V\), where \(M\) can fail to be nef. Its extension obstruction ideal on \(T\) is defined using a further log resolution \(b:U\to V\), with
\[
  K_U+T_U+C_U=b^*M+E_b=(a b)^*L+G,\qquad
  G=b^*E+E_b\ge0 .
\]
The notation means \(a b=a\circ b\), \(T_U\) is the disjoint strict transform, and \(C_U,E_b\) are effective with disjoint sets of components. The obstruction ideal uses a resolution where the fractional components of \(C_U\) are pairwise disjoint, as in the proof of Demailly–Hacon–Păun Corollary 1.8. One can obtain this from the log smooth pair by blowing up intersections of fractional components. In local SNC coordinates a positive new fractional exceptional component has deficit \(1-\operatorname{coeff}\) equal to the sum of the two parent deficits. Its primitive monomial ray has positive integral coordinates on an original fractional stratum, with the weighted deficit sum less than one. All the original fractional deficits are positive rationals, so only finitely many such rays occur on the finitely many original strata. The center is the intersection of the fractional components, never a stratum contained in a floor component. Subsequent blow-ups which introduce no positive fractional component separate the remaining intersecting pairs without adding another pair. Equivalently one can choose the disjoint-components resolution directly as in Demailly–Hacon–Păun. This construction preserves SNC with the floor and the existing exceptional locus.

On each component of \(T_U\) the restricted asymptotic fixed coefficients of \(K_U+T_U+C_U\) are bounded above by the corresponding coefficients of \(G|_{T_U}\). Indeed for each rational \(\delta>0\) and ample \(H\) on \(U\), the class \((ab)^*L+\delta H\) is ample. A general effective representative after clearing denominators avoids every floor component and every specified prime divisor in the floor, as a subvariety of \(U\). Adding \(G\), which contains no strict floor component, proves the asserted upper bound for the perturbed restricted series. Taking \(\delta\downarrow0\) is precisely the definition of the restricted \(\sigma\)-coefficient. In particular every term of the Chan–Choi obstruction divisor satisfies, componentwise,
\[
  \Xi
   =N_\sigma(\|K_U+T_U+C_U\|_{T_U})\wedge C_U|_{T_U}
   \ \le\ G|_{T_U}.
\]

Given a section \(u\) of \(mL|_S\), pull it to \(T\) and multiply by the restriction of the canonical section of \(mE\); call the resulting section of \(mM|_T\) \(v\). Take \(m\ge2\) sufficiently divisible for all these divisors to be integral Cartier and for their equivalences. On \(T_U\),
\[
  \operatorname{div}(b^*v)+mE_b|_{T_U}
   \ \ge\ m(b^*E+E_b)|_{T_U}
   \ \ge\ m\Xi .
\]
This checks membership in the actual obstruction ideal in Chan–Choi §4.6. A component where \(u\) vanishes identically satisfies the ideal condition trivially. Equivalently a basis of \(\mathbb C^s\) can be chosen consisting of tuples nonzero on every component. Thus Theorem 4.6.1 extends \(v\) to a section on \(V\) of \(mM\). It uses no smooth semipositivity hypothesis on \(L\).

For an integral positive multiple, \(a_*\mathcal O_V(mE)=\mathcal O_Y\) by exceptionality and normality. Hence multiplication by the canonical section of \(mE\) identifies \(H^0(Y,mL)\) with \(H^0(V,mM)\) after pullback. The descended extension restricts to \(u\): on each \(T_j\) this follows by cancelling the generically nonzero canonical section of \(mE|_{T_j}\), and the map \(T_j\to S_j\) is dominant. This proves simultaneous surjectivity. The section cutting out \(mD\) vanishes on all of \(S\), adding one independent kernel section. The projection formula for \(p\) gives the claimed dimension \(s+1\) on \(X\).

### Semiampleness and the necessary shape of a rigid threshold

The lower bound proves \(\kappa(W)\ge1\), so \(\kappa(W)=\nu(W)=1\). Pick a rational \(0<\epsilon<c\). The pair \((X,\Delta+\epsilon W)\) is klt and
\[
 K_X+\Delta+\epsilon W\sim_{\mathbb Q}\epsilon W
\]
is nef and abundant. It is log abundant for this pair because the pair has no lc centers. Fujino–Gongyo Theorem 4.2 gives semiampleness of this adjoint, and therefore of \(W\). This use of nef and log abundant semiampleness starts after equality \(\kappa=\nu\) has been proved. It also removes the irregularity qualification on semiampleness in the separate single-place result. A semiample nef divisor of numerical dimension one defines a fibration to a curve after Stein factorization.

In the SNC case with \(\Delta=0\), the threshold for \(W=\sum m_iP_i\) is \(1/\max_i m_i\). Thus the theorem applies exactly when its maximal-weight components are pairwise disjoint, even if the smaller components joining them meet both. On the elliptic K3 in the companion manuscript, taking \(W\) to be the sum of \(s\) distinct cuspidal fibres, \(1\le s\le12\), gives \(s\) distinct exceptional threshold places with \(c=5/6\). The cusp valuations and log resolutions lie over different fibres and no others have log discrepancy zero. The singular fibres in this example have disconnected union if \(s>1\). Its supplied fibration gives \(h^0(mcW)=5ms/6+1\) for \(m\) divisible by six, in agreement with simultaneous extension.

A proposed rigid effective \(\nu=1\) class therefore has infinitely many log canonical places at its threshold. On every crepant dlt blow-up with exceptional discrepancy \(-1\) some two components of the floor intersect. This is a geometric condition on the actual threshold, including exceptional divisors. The above proof uses the absence of such intersections in the simultaneous extension step. It gives no extension theorem for intersecting dlt floor, no general vanishing of the covered residual \(H^1\), and leaves the original unrestricted A, B and C open.

Finite quasi-étale covers preserve the distinction between finite and infinite sets of threshold places. Indeed if \(g:X'\to X\) has degree \(d\), pull back \(\Delta,W\) and the adjoint crepantly. A prime divisorial valuation above restricts to \(e\) times a normalized divisorial valuation below. Conversely each downstairs valuation has between one and \(d\) extensions to the function field upstairs. One sees this by normalizing a model carrying its prime divisor in the finite field extension. The finite-map ramification formula for the resulting discrete valuation rings gives \(A_{X',g^*\Delta+t g^*W}(v')=e A_{X,\Delta+tW}(v)\); in characteristic zero the generic ramification coefficient is \(e-1\). Thus the thresholds coincide and a place is log canonical exactly when its restriction is. In particular identifying visible components of an intersecting floor by a finite group cannot turn its infinitely many places into finitely many. This conclusion involves divisorial valuations of the quotient, including exceptional ones.

## Primary inputs

- T. O. M. Chan and Y.-J. Choi, *Extension with log-canonical measures and an improvement to the plt extension of Demailly–Hacon–Păun*, §4.1 and Theorem 4.6.1 of v5, especially the obstruction ideal just before that theorem. https://arxiv.org/pdf/1912.08076v5
- J.-P. Demailly, C. Hacon and M. Păun, *Extension theorems, non-vanishing and the existence of good minimal models*, §2.1 for the restricted \(\sigma\)-coefficients and proof of Corollary 1.8 at the start of §7 for the adapted resolution. https://www-fourier.univ-grenoble-alpes.fr/~demailly/source_files/dhp/dhp_final_corr.pdf
- O. Fujino, *Fundamental theorems for the log minimal model program*, Theorem 10.4. https://www.math.kyoto-u.ac.jp/~fujino/2011-47-03-03.pdf
- Y. Gongyo, *Abundance theorem for numerically trivial log canonical divisors of semi-log canonical pairs*, Theorem 1.2. https://www.ms.u-tokyo.ac.jp/~gongyo/papers/abundance_sub6.pdf
- O. Fujino and Y. Gongyo, *Log pluricanonical representations and the abundance conjecture*, Definition 4.1 and Theorem 4.2. https://www.math.kyoto-u.ac.jp/~fujino/fg-comp-final.pdf

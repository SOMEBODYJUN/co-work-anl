# Independent round 007 — irrational null rays on rank-two threefolds

This round concerns a smooth connected complex projective threefold \(X\) with \(K_X\equiv0\), \(\rho(X)=2\), and boundary zero. It continues the absolute obstruction in [round 006](round006.md) from the original obstacle profile. The project inputs were the assigned original mission, definitions, protocol, obstacle packet and this line's own notes. The results below are candidates for nonauthor review. The general threefold existence question and the arbitrary-dimensional absolute and relative mission remain open.

We obtain a numerical test using one integral divisor, prove a necessary two-sided Diophantine inequality, and exclude the irrational rays for a realized irreducible cubic on an entire polarized numerical type. We also exclude the proposed geometry when the fundamental group is infinite and when there is a genus-one fibration with a regular section over a smooth surface. The final necessary bounds are \(\mu_-\ge\kappa\), \(\mu_+\ge\kappa/2\) and \(\kappa\le1/\sqrt3\) in the normalization of (4). The stronger interior estimate uses actual linear systems and fixed divisors of actual automorphisms in §6. We do not assume an infinite numerical birational group.

## 1. A single exterior integral divisor can give a certificate

Write \(L=N^1(X)_{\mathbb Z}\), \(F(D)=D^3\), and \(\ell(D)=c_2(X)\cdot D\). For a putative irrational nef ray choose a primitive ample \(h\in L\), complete it to a lattice basis \(h,v\), and choose the sign of \(v\) and scale of the generator so that \(u=v+\alpha h\) with \(\alpha\) irrational. Suppose \(u^3=0\) and put
\[
 A=u^2h>0,\qquad B=uh^2>0,\qquad V=h^3,\qquad J=B^2-AV>0,\qquad C=\ell(u).
 \tag{1}
\]
The last strict inequality for \(J\) follows from the Hodge index theorem for the pairing with \(h\), since \(u,h\) are linearly independent and \(h\) is ample. Positivity of \(B\) follows from nefness and the Hodge index theorem. Every actual integral curve \(Z\) satisfies \(uZ>0\). Indeed \(hZ\) is a positive integer and \(uZ=vZ+\alpha hZ\) cannot vanish. For every actual nonzero effective Cartier divisor \(E\), \(u^2E\ge0\) by approximation by ample classes. Its kernel as a functional on \(L_{\mathbb R}\) is exactly \(\mathbb R u\), so in fact \(u^2E>0\).

Choose \(m>0\) so there exists a smooth surface \(S\equiv mh\) on \(X\). A sufficiently large very ample multiple always works. The finite certificate records this input. For a positive integer \(M\) for which
\[
  A d^2>2mJ(md+2)\quad\hbox{for every integer }d>M,
\]
set
\[
 \eta=\min\left(\frac{A}{4B},\
               \min_{1\le d\le M}\frac{\{d\alpha\}}d\right)>0.
 \tag{2}
\]
Here \(\{x\}=x-\lfloor x\rfloor\). Any certified smaller positive number can be used. The quadratic inequality makes \(M\) computable.

**Lemma 7.1.** If \(u\) is nef, then \((u-\eta h)|_S\) is nef. If integers \(q>0,p\) have \(t=q\alpha-p\) with \(0<t<m\) and \(t/q<\eta\), for any Cartier representative of \(D=qv+ph=qu-th\) one has
\[
 H^2(X,\mathcal O_X(D))=H^3(X,\mathcal O_X(D))=0,\qquad
 H^0(X,\mathcal O_X(D))=0,\qquad 2F(D)+\ell(D)\le0.
 \tag{3}
\]
In particular a single such \(D\) with positive Riemann–Roch numerator excludes the proposed ray.

*Proof.* For an integral curve \(Z\subset S\) put \(d=hZ\) and \(e=uZ>0\). The Gram matrix of \(h|_S,u|_S\) is \(m\left(\begin{smallmatrix}V&B\\B&A\end{smallmatrix}\right)\). Projection to their span and negative definiteness on its orthogonal complement give
\[
   Z^2\le\frac{-A d^2+2Bde-Ve^2}{mJ}.
\]
Adjunction on the smooth surface gives \(Z^2\ge-md-2\), since \(K_S\equiv mh|_S\) and \(p_a(Z)\ge0\). If \(e/d\le A/(4B)\), these inequalities imply \(A d^2\le2mJ(md+2)\). For the resulting \(d\le M\), \(e=vZ+\alpha d\) is a positive number in \(\mathbb Z+\alpha d\), hence \(e\ge\{d\alpha\}\). This proves \(e/d\ge\eta\) for every integral curve on \(S\). It follows that \(D|_S\) is ample, as its class is a positive ample class plus a nef class. This proof does not require that \(S\) have Picard number two.

On \(X\), \(D+S-K_X\equiv qu+(m-t)h\) is ample. On \(S\), \((D+S)|_S-K_S=(D-K_X)|_S\) is ample. Kodaira vanishing on both varieties, applied to
\[
 0\longrightarrow\mathcal O_X(D)\longrightarrow\mathcal O_X(D+S)
  \longrightarrow\mathcal O_S((D+S)|_S)\longrightarrow0 ,
\]
gives the two higher-cohomology vanishings in (3). A nonzero section would give an effective divisor of \(u^2\)-degree \(u^2D=-tA<0\), an impossibility. Hirzebruch–Riemann–Roch reads \(12\chi(X,\mathcal O_X(D))=2F(D)+\ell(D)\), including when \(K_X\) is only numerically trivial. The constant term vanishes since \(\chi(\mathcal O_X)=c_1(X)c_2(X)/24=0\). Thus the numerator in (3) is exactly \(-12h^1(X,\mathcal O_X(D))\). \(\square\)

The use of a smooth section to force effectivity has an antecedent in Heath-Brown–Wilson, pp. 53–54, and in Görlach, Proposition 4.13, after a suggestion of Wilson. The finite quantity (2) proves when one can apply it using just the restricted intersection form, the lattice chart and a specified surface. A positive numerator at an arbitrary exterior lattice point, with no vanishing argument there, would be insufficient.

## 2. Exterior and interior approximation constants

Define
\[
  \mu_-=\liminf_{q\to\infty}q\{q\alpha\},\qquad
  \mu_+=\liminf_{q\to\infty}q(1-\{q\alpha\}),\qquad
  \kappa=\frac{C}{6A}.
 \tag{4}
\]
In this orientation the minus side is exterior. Each liminf ranges over all positive integer denominators. For any fixed denominator the floor and ceiling give the closest lattice points on the respective sides.

**Theorem 7.2.** For such a smooth threefold with the proposed nef ray,
\[
 \mu_-\ge\kappa,\qquad \mu_+\ge \kappa/5 .
 \tag{5}
\]
If \(C>0\), the irrational \(\alpha\) is badly approximable. Moreover
\[
 \kappa\le \frac{\sqrt5}{3}.
 \tag{6}
\]
If \(\kappa>30/41\), all sufficiently late odd partial quotients of the regular continued fraction of \(\alpha\) are 1 and all sufficiently late even ones are 5 (with \(a_0=\lfloor\alpha\rfloor\)). Hence \(\alpha\in\mathbb Q(\sqrt5)\). For an irreducible binary cubic the sharper necessary condition is \(\kappa\le30/41\). These conclusions include finite exceptions at small denominators.

*Proof of the exterior inequality.* For \(D=qu-th\) and \(\delta=qt\), the exact expansion is
\[
 \frac{12\chi(D)}q
   =C-6A\delta+6B t^2-\frac{2Vt^3+t\ell(h)}q .
 \tag{7}
\]
On every sequence \(q\to\infty\) with \(t=\{q\alpha\}\) and bounded \(\delta\), eventually \(t<m\), \(t/q<\eta\) and the last two terms tend to zero. Equation (3) gives \(C-6A\liminf\delta\le0\) along a subsequence attaining that liminf. An infinite liminf would already satisfy (5). A strict inequality in the wrong direction would force a genuine effective Cartier divisor by Lemma 7.1. Equality of leading terms alone gives no positive numerator.

*Proof of the interior inequality.* For every integral ample \(P\) on any smooth projective threefold with numerically trivial canonical bundle,
\[
 \ell(P)\le10P^3+36.
 \tag{8}
\]
Indeed the nonnegativity of Fujita's \(\Delta\)-genus says \(h^0(P)\le P^3+3\). Here is a direct argument. If \(r=h^0(P)-1>0\), resolve the base ideal and write the pullback \(T\) of \(P\) as \(M+E\), with \(M\) free and \(E\) effective. Its morphism has nondegenerate image \(Y\subset\mathbb P^r\) of dimension \(k\ge1\). Since \(T,M\) are nef, successive intersections with \(E=T-M\) give \(T^3\ge T^{3-k}M^k\). Cutting \(Y\) by \(k\) general hyperplanes gives \(\deg Y\) fibres. Each has at least one component meeting the birational isomorphism locus and its \(T^{3-k}\)-degree is a positive integer, also for zero-dimensional fibres. Thus \(P^3\ge\deg Y\ge r-k+1\). The last inequality is the degree bound for a nondegenerate projective variety. This implies \(h^0(P)\le P^3+3\). The case \(h^0(P)\le1\) is immediate. Kodaira vanishing and Riemann–Roch now give (8), with no freeness assumption on \(P\).

Put \(P=qu+t h\) where \(t=\lceil q\alpha\rceil-q\alpha>0\). This is integral ample, and \(P^3=3q^2tA+3qt^2B+t^3V\). Along any sequence with bounded \(qt\), dividing (8) by \(q\) gives \(C\le30A\liminf(qt)\) on the relevant subsequence, proving (5). If \(C>0\), for each \(\varepsilon>0\) both inequalities in (5) hold with the respective right sides reduced by \(\varepsilon\) at every sufficiently large denominator. In particular \(q\|q\alpha\|\) has a uniform positive lower bound after including the finitely many small denominators. This is exactly bad approximability. Roth's lower bound with exponent \(2+\varepsilon\) does not imply it or disprove it for an algebraic number of degree three.

*Proof of the constants.* The convergent \(p_n/q_n\) lies below \(\alpha\) when \(n\) is even, and above when \(n\) is odd. Its error satisfies
\[
 \theta_n=q_n|q_n\alpha-p_n|
  =\big(a_{n+1}+[0;a_{n+2},a_{n+3},\ldots]
                    +[0;a_n,a_{n-1},\ldots,a_1]\big)^{-1}.
 \tag{9}
\]
This follows directly by putting the continued-fraction tail in the unimodular consecutive-convergent formula. Equation (5) implies \(\liminf\theta_{2j}\ge\kappa\) and \(\liminf\theta_{2j+1}\ge\kappa/5\), by the closest-integer property on each side (or simply because the corresponding nearest integer at fixed denominator does at least as well as the convergent).

Suppose \(\kappa>30/41\). Eventually \(a_{2j+1}=1\), since otherwise infinitely many \(\theta_{2j}\le1/2\). If \(a_{2j+2}\ge6\) infinitely often, the two adjacent tails in (9) for \(n=2j+1\) each start with \([0;1,\ldots]\) and are at least \(1/2\) eventually. Hence infinitely many \(\theta_{2j+1}\le1/7<6/41<\kappa/5\). Thus all late even partial quotients are at most 5. If infinitely many such \(a_{2j}\le4\), the backwards tail in (9) for \(n=2j\) is at least \(1/5\), and the forward tail beginning with \(a_{2j+2}\le5\) is at least \(1/6\). This gives \(\theta_{2j}\le(1+1/5+1/6)^{-1}=30/41\) infinitely often. Therefore the asserted period is forced. For this period the two tails at even \(n\) tend to \(r=[0;\overline{5,1}]\), with \(5r^2+5r-1=0\). Thus \(\lim\theta_{2j}=1/(1+2r)=\sqrt5/3\). It follows that \(\kappa\le\sqrt5/3\), and a fractional-linear transform over \(\mathbb Q\) of the quadratic periodic tail lies in \(\mathbb Q(\sqrt5)\). The case \(\kappa\le30/41\) already satisfies (6). No finite numerical scan is used in this argument. \(\square\)

For a smooth projective \(K\)-numerically-trivial threefold, \(\ell\) is nonnegative on the nef cone by Miyaoka, also by Chern–Weil on Ricci-flat Kähler metrics and continuity. If \(C=0\), rationality of \(\ell\) and irrationality of the ray force \(\ell\equiv0\). Section 4 below excludes this geometry independently of (5). A surviving nonflat candidate must therefore have \(C>0\). Neither the periodicity argument in its stated range nor Roth's theorem asserts that cubic algebraic irrationals always have unbounded partial quotients.

## 3. A realized irreducible cubic and two finite witnesses

Let \(X\subset\mathbb P^3\times\mathbb P^4\) be a general complete intersection of three divisors of bidegree \((1,1)\) and one of bidegree \((1,2)\). The four systems are very ample. Successive Bertini and integral Lefschetz hyperplane theorems give a smooth threefold with Picard lattice freely generated numerically by the two hyperplanes \(H_1,H_2\). Adjunction gives \(K_X\sim0\). Put \(h=H_1+H_2\), which is very ample, so \(m=1\) works in Lemma 7.1.

The class of \(X\) is \((H_1+H_2)^3(H_1+2H_2)\). Its four intersection coefficients in descending \(H_1\)-degree are \(2,7,9,5\). The tangent-normal sequence gives \(c_2(X)=(5H_1H_2+H_2^2)|_X\), so
\[
  F(x,y)=2x^3+21x^2y+27xy^2+5y^3,\qquad
  \ell(x,y)=44x+50y .
 \tag{10}
\]
The rational root test shows that \(F\) is irreducible. In the charts \(v=sH_2\), \(s=\pm1\),
\[
 f_s(z)=F(zh+v)=55z^3+90s z^2+42z+5s,\quad
 A=55\alpha^2+60s\alpha+14,\quad B=55\alpha+30s,\quad J=130 .
\]
Of the three projective roots, the middle one in the \(s=1\) chart belongs to \((-0.554,-0.553)\) and has \(u^2h<0\) in either orientation. The two remaining projective roots each have only one orientation with \(uh^2>0\). They are in the following rational intervals, to which Lemma 7.1 applies conditionally upon the specified ray being nef.

| \(s\) | Interval for \(\alpha\) | \(q,p\) | \(D=xH_1+yH_2\) | \(D^3\) | \(\ell(D)\) | \(\chi(D)\) |
|---:|---|---|---|---:|---:|---:|
| \(1\) | \((-182381,-182380)/10^6\) | \(159,-29\) | \(-29H_1+130H_2\) | \(-548\) | \(5224\) | \(344\) |
| \(-1\) | \((900365,900366)/10^6\) | \(281,253\) | \(253H_1-28H_2\) | \(-2994\) | \(9732\) | \(312\) |

For both roots \(A>4\), \(19<B<21\), and \(J=130\). The small-\(e/d\) inequality in the proof of Lemma 7.1 gives \(d^2<65(d+2)\), hence \(d\le66\). At every \(1\le d\le66\) the rational isolating intervals give \(\{d\alpha\}/d>1/10000\). Each witness has \(0<q\alpha-p<1\) and \(\alpha-p/q<1/10000\). All bounds, cubic signs, interval floors and integral numerators are verified using rational arithmetic by [round007_certificate.py](round007_certificate.py), SHA-256 **7962ab1a1cb3bd5a89daebd1a5a4f33c8ffd182df414471613d0626fa76dc384**. Its output is the two rows with \(\chi=344,312\), followed by the negative intersection on the middle root. Independently, both outer roots have \(\kappa>1\), which violates Theorem 7.2. The finite witnesses require no limiting approximation theorem.

**Corollary 7.3.** For any smooth projective \(K\)-numerically-trivial threefold with the same rank-two lattice, cubic (10), Chern form (10), and ample \(h=H_1+H_2\), the nef cone is rational polyhedral. Its rational nef rays are semiample and its actual effective nef cone has an ordinary rational polyhedral domain for \(\operatorname{Aut}^*(X)\).

*Proof.* The two \(\kappa>1\) exclusions in the preceding paragraph need only that \(h\) be ample. For the finite tests with \(m=1\), very ampleness is supplied by the actual complete intersection. If an irrational nef ray were big, write its class \(w=a+e\) with \(a\) ample and \(e\) an effective real divisor class by the big cone's Kodaira decomposition. A dual Mori extremal ray annihilated by \(w\) would have \(e<0\) on it. For a small positive \(\epsilon\), \((X,\epsilon e)\) is klt (take an effective representative and a log resolution). The cone theorem makes this \((K_X+\epsilon e)\)-negative extremal ray generated by an actual rational curve. Any irrational nef ray in rank two is strictly positive on every curve, a contradiction. Thus an irrational nef ray must be a cubic zero. All possible orientations were excluded. Every nonzero rational nef class now has positive cube by irreducibility, and the base-point-free theorem applies to an integral multiple because \(K_X\equiv0\). The two rays generate the actual effective nef cone by semiampleness. The subgroup fixing both rational extremal rays fixes their primitive integral generators and is the identity. The faithful numerical automorphism group therefore has order at most two. If the rays are exchanged, cutting at the rational ray of the sum of the two primitive generators gives an ordinary domain with closed-translate/interior separation. Otherwise the whole cone is ordinary. \(\square\)

This construction realizes the numerical type and verifies an exclusion on a smooth threefold. It does not realize an irrational nef ray. The corollary concerns absolute A on this type, without an assertion about its movable models.

## 4. Two geometry-based exclusions

**Proposition 7.4.** A smooth projective \(K\)-numerically-trivial threefold of Picard number two and infinite fundamental group has rational nef rays. In particular the proposed \(C=0\) case is excluded. Also, no threefold in the setting of this round admitting a contraction to a curve, or admitting a contraction to a smooth surface with a regular section, can have the proposed irrational ray.

*Proof for an infinite fundamental group.* Beauville's decomposition theorem gives a finite étale cover by an abelian threefold or by \(E\times T\) for an elliptic curve \(E\) and a projective K3 surface \(T\). An étale Galois cover of the same kind can be taken by passing to the normal core. A connected finite étale cover of an abelian variety is again abelian after choosing an origin. Finite étale covers of \(E\times T\) are products since \(T\) is simply connected. Numerical divisor classes on the quotient identify over \(\mathbb Q\) with the invariant classes by pullback and finite push-pull. Ampleness and nefness can be checked on this finite cover.

In the product case every deck transformation preserves the Albanese map to \(E\) up to an automorphism of \(E\). Its fibre automorphisms of \(T\) are constant along \(E\), since \(\operatorname{Aut}(T)\) is discrete. The divisor space on the cover splits into the two pullback spaces, since \(H^1(T)=0\). The invariant part on \(T\) is one-dimensional by the downstairs rank and contains an invariant ample rational class, obtained by averaging. Positivity on the two factors gives the two rational generators downstairs.

In the abelian case let \(H\) be the pullback of a rational polarization and choose a second invariant rational class \(D\). Under the polarization correspondence \(\operatorname{NS}_{\mathbb Q}\simeq\operatorname{End}_{\mathbb Q}^{\mathrm{Rosati}}\), \(H\) represents the identity and \(D\) represents a self-adjoint operator \(T=\phi_H^{-1}\phi_D\). On the analytic representation this is a Hermitian self-adjoint operator. The linear parts of the deck group preserve \(H\) and commute with \(T\), since translations act trivially on numerical classes. Thus \(T^2\) is also invariant and Rosati-symmetric. The invariant symmetric space is two-dimensional, so \(T\) has minimal polynomial of degree two over \(\mathbb Q\). Degree one would contradict the independence of \(D,H\). If this polynomial were irreducible, the six-dimensional \(H_1\) over \(\mathbb Q\) would have characteristic polynomial its cube. Each of its two real eigenvalues would have multiplicity three. The \((1,0)\) and \((0,1)\) summands in complex homology are conjugate, and the eigenvalues are real. Every such total multiplicity must be even. This contradiction shows that there are two distinct rational eigenvalues \(\lambda_1,\lambda_2\), with distinctness following from self-adjointness. The associated invariant real divisor \(aH+bD\) is ample exactly when \(a+b\lambda_i>0\) for both \(i\). Its two nef boundary rays are rational.

If \(C=0\), §2 gave \(\ell\equiv0\). On a smooth variety with real \(c_1=0\), the second Chern integral against an ample polarization of a Ricci-flat metric is a positive multiple of the squared curvature integral. Vanishing gives a flat metric, hence a finite étale torus cover, also a smooth instance of the torus quotient characterization of Claudon–Graf–Guenancia. This puts \(X\) in the preceding abelian case. The argument uses the ordinary smooth \(c_2(X)\).

*Proof for contractions.* For a contraction to a curve the rational pullback \(w\) of a point is nonzero, nef and has \(w^2\equiv0\). The binary cubic has a rational double root at its projective direction. All its roots are rational. Every big nef boundary in rank two is rational by the cone theorem argument in Corollary 7.3.

Now let \(f:X\to Y\) be a contraction onto a smooth projective surface and \(S\) a regular section. Write \(H\) for an integral ample divisor on \(Y\) and \(P=f^*H\). Since pullback is injective on numerical spaces, and the section is independent from every pullback by its degree one on a general fibre, \(\rho(Y)=1\). Write \(K_Y\equiv-\lambda H\) for \(\lambda\in\mathbb Q\). Then \(\lambda\ge0\). Indeed the differential gives a nonzero injective map of sheaves \(f^*K_Y\to\Omega_X^2\). With respect to an ample polarization \(a\), the Ricci-flat metric on \(X\) induces a Hermite–Einstein metric of slope zero on \(\Omega_X^2\). Thus the slope of the line subsheaf is nonpositive, whereas \(Pa^2>0\). This proves the sign, allowing \(\lambda=0\). The assertion on subsheaf slopes also follows from the curvature formula for a Hermitian subbundle away from its codimension-two singular set after saturation.

Adjunction gives \(S|_S\equiv-\lambda P|_S\). Thus \(S+\lambda P\) is nef, being numerically trivial on \(S\) and nonnegative on every integral curve outside \(S\). For any nef \(xS+yP\), the general fibre gives \(x\ge0\) and curves in \(S\) give \(y-\lambda x\ge0\). Conversely these inequalities put the class in the cone generated by \(P\) and \(S+\lambda P\). This computes the full rational nef cone. The computation requires a regular section and a smooth base as stated. A rational multisection on some birational model does not provide these two divisor inequalities on \(X\). \(\square\)

## 5. The small-slope gap and the linear systems of record classes

There is an exact arithmetic simplification when \(F=L_1 Q\), with \(Q\) primitive irreducible integral indefinite quadratic and \(L_1\) a rational linear form. Choose signs so that \(L_1(u)>0\) and \(Q\) is positive on the immediately interior side. Set
\[
 m_-=\min\{-Q(z):z\in L,\ Q(z)<0\},\qquad
 m_+=\min\{ Q(z):z\in L,\ Q(z)>0\}.
\]
Both are positive integers. The exterior sign test and the interior degree bound along integral sequences approaching this ray force
\[
          C\le 2m_-L_1(u),\qquad C\le10m_+L_1(u).
 \tag{11}
\]
To see necessity, an integral determinant-one Pell isometry of \(Q=ax^2+bxy+cy^2\) is
\[
 \begin{pmatrix}r-bs&-2cs\\2as&r+bs\end{pmatrix},
 \qquad r^2-(b^2-4ac)s^2=1,\quad r>1,\ s>0 .
\]
The nonsquare positive discriminant ensures such a solution. Use the matrix or its inverse so that \(u\) is the expanding eigendirection. On the orbit of a representative for either minimum, choose its sign so its expanding component is positive. The iterates tend projectively to the positive \(u\), their \(q\)'s tend to infinity and their transverse coordinate \(p-q\alpha\) is \(O(1/q)\) because it lies on the contracting component. The sign of \(Q\) determines the side at \(u\) since \(F\) has positive inward derivative. For \(Q=-m_-\), the Riemann–Roch numerator is exactly \((\ell-2m_-L_1)(D)\). For \(Q=m_+\), \(\ell(D)-10F(D)=(\ell-10m_+L_1)(D)\). Apply (3) or (8) along these sequences. The Pell matrices are used only to produce lattice vectors.

Conversely, if both inequalities (11) hold, the two numerical tests (3), (8) hold for all sufficiently near integral directions on their respective sides. In the strict cases this follows from continuity of \(\ell/L_1\) and \(Q\le-m_-\) or \(Q\ge m_+\). In an equality case the corresponding rational linear form vanishes on the irrational line \(\mathbb R u\), so it vanishes identically. In particular, exterior equality gives Euler characteristic exactly zero on the minimizing norm, not a positive lower-order correction.

For example, the **formal numerical data**
\[
 Q=x^2+8xy+y^2,\quad L_0=x+y,\quad F_0=6L_0Q,\quad \ell_0=12L_0
\]
on \(\mathbb Z^2\) pass these tests throughout the sector near \((-4+\sqrt{15},1)\) with \(L_0>0\). The inward direction \(h=(1,1)\) has positive differential of \(F_0\) there. The Hessian pairing at this endpoint has negative determinant, since its matrix in the endpoint and inward directions has upper-left entry zero and nonzero off-diagonal entry. Thus the signature condition also holds just inside. The cubic has integral polarization and the formal Riemann–Roch polynomial is \(\chi=L_0(Q+1)\), integral on the whole lattice. On every exterior lattice point there \(Q\le-1\), giving \(\chi\le0\). On the interior \(Q\ge1\), so \(\ell_0/F_0=2/Q\le2\). No variety or nef cone realizing these formal data is asserted. In particular, (11) is not a geometric existence criterion.

**Lemma 7.5.** There is an additional consequence on \(X\) when \(C>0\). Take a sequence of strict record denominators \(q\) on the interior side, so \(r_q=\lceil q\alpha\rceil-q\alpha\) is smaller than all \(r_j\) for \(0<j<q\). There are infinitely many with \(r_q\to0\). For all sufficiently late records put \(P=qu+r_qh\). Every member of \(|P|\) is an integral divisor and \(h^0(P)\to\infty\). If in addition \(\ell(P)>4P^3+36\), the rational map of the complete system has surface image, and its general fibre gives an actual covering curve \(\Gamma\subset X\) satisfying
\[
               P\Gamma=1,\qquad 0<u\Gamma<1/q.
 \tag{12}
\]

*Proof.* Records tending to zero exist by the one-sided convergents. In any decomposition \(P=E_1+E_2\) into two positive integral effective classes, write \(E_i=q_i u+s_i h\). Since \(u^2E_i>0\), both \(s_i>0\) and \(s_1+s_2=r_q\). Since \(h^2E_i=q_iB+s_iV>0\), for \(r_q<\min(1,B/V)\) one has \(q_i\ge0\). The possibility \(q_i=0\) would give \(s_i\in\mathbb Z\cap(0,1)\). Hence \(0<q_i<q\), and \(s_i=\lceil q_i\alpha\rceil-q_i\alpha<r_q\), violating the record. A reducible or nonreduced effective divisor would give such a decomposition, since \(X\) is smooth. Vanishing gives \(h^0(P)=P^3/6+\ell(P)/12\to\infty\), as \(\ell(P)=qC+r_q\ell(h)\). There is no fixed divisorial part once the system moves. Its image cannot be a curve for all sufficiently late records: a general hyperplane on a nondegenerate curve in \(\mathbb P^{h^0(P)-1}\) of dimension of ambient space at least two meets at least two distinct points, so its pullback would split into divisors on \(X\). General fibres contributing to these divisors meet the locus where the rational map is defined.

Write \(r=h^0(P)-1\). If the image \(Y\subset\mathbb P^r\) has dimension three, its homogeneous coordinate Hilbert function satisfies \(H_Y(2)\ge4(r+1)-6\). Indeed successively cut it by general hyperplanes to surfaces, curves and points. Each section is nondegenerate in its ambient hyperplane: for a connected projective integral variety \(Z\), \(H^1(\mathbb P,I_Z)=0\), so a linear form vanishing on the section is a multiple of the cutting form modulo \(I_Z\). The positive-dimensional sections here are integral by Bertini. A nonzero divisor linear form and the surjection onto the coordinate ring of the hyperplane section give \(H_Z(2)\ge H_Z(1)+H_{Z\cap H}(2)\). The final reduced points have \(H(2)\ge H(1)\). Summing gives \((r+1)+r+(r-1)+(r-2)\), as claimed. Quadrics on the image are products of sections on \(X\), modulo their relations. Hence \(h^0(2P)\ge4h^0(P)-6\), which by Riemann–Roch yields \(\ell(P)\le4P^3+36\).

If the image is a surface, resolve the system as in (8). Let \(b\) be the total degree of the pullback of \(P\) on a general fibre. Each general curve component maps to a curve on \(X\). Indeed the exceptional locus has dimension at most two, so any part dominating the image surface meets a general fibre in dimension at most zero. The components consequently have positive integral degree. We have \(P^3\ge b\,\deg Y\ge b(r-1)\). If \(b\ge2\) this gives \(\ell(P)\le4P^3+24\). Under the asserted strict inequality, only \(b=1\) remains. The general fibre therefore has one curve component mapping birationally to an integral covering curve \(\Gamma\) of \(P\)-degree one. Finally \(1=q u\Gamma+r_q h\Gamma\) and both terms are positive. \(\square\)

## 6. Degree-one fibres force a repeated actual involution

**Proposition 7.6.** In the setting of the proposed nef ray, only finitely many interior record classes \(P\) in Lemma 7.5 can satisfy \(\ell(P)>4P^3+36\).

*Proof.* By Proposition 7.4 an \(X\) with this ray must have finite fundamental group, hence \(h^1(\mathcal O_X)=0\). Since \(\chi(\mathcal O_X)=0\), Serre duality gives \(h^0(K_X)=1+h^2(\mathcal O_X)\ge1\). An effective divisor numerically equivalent to zero is zero, so \(K_X\sim0\), \(h^0(K_X)=1\) and \(h^2(\mathcal O_X)=0\). In particular \(H^0(T_X)=H^0(\Omega_X^2)=0\) by contraction with the volume form and Hodge symmetry. The actual group \(\operatorname{Aut}(X)\) is finite. For clarity, a numerical automorphism fixing both nef rays has positive reciprocal eigenvalues. Unless it is the identity, cubic invariance in the two eigen-coordinates would require a cubic monomial of equal bidegrees, which is impossible. Thus the numerical group has order at most two. In the numerical kernel, an ample line bundle has finite orbit in \(\operatorname{Pic}(X)\), since \(\operatorname{Pic}^0=0\) and the Néron–Severi torsion is finite. Its stabilizer is an algebraic group of finite type with zero Lie algebra, by using a fixed very ample multiple. This proves finiteness of the actual group. The same conclusion is Oguiso's rank-two odd-dimensional theorem in this smooth Calabi–Yau convention.

Consider any sufficiently late exceptional record in the claimed infinite sequence. Principalize the base ideal \(I\) of \(|P|\) by blowups with smooth centres, isomorphically off its zero set, obtaining \(\pi:Z\to X\). Write \(\pi^*P=M+E\) for the free and fixed parts. There are no fixed divisors downstairs by Lemma 7.5, so \(E\) is exceptional and \(I\mathcal O_Z=\mathcal O_Z(-E)\). Each exceptional prime of this resolution has strictly positive coefficient in \(E\), as its valuation has centre inside \(V(I)\). The map of \(M\) to the image surface \(Y\) has smooth integral general fibre \(F_1\) by generic smoothness and the degree-one conclusion of Lemma 7.5. In particular \(E F_1=(\pi^*P)F_1=1\). Exactly one exceptional prime \(E_0\) dominates \(Y\), it has coefficient one in \(E\), and its degree over \(Y\) is one. All other exceptional primes miss a general fibre.

We compute the discrepancy \(a_0\) of \(E_0\) over \(X\). At the blowup which creates this divisor, denote the centre by \(W\). After removing the divisorial common factors upstairs at that stage, the movable system still has a base locus at the generic point of \(W\). Otherwise its map to \(Y\) would be regular on a neighbourhood of the generic point of \(W\) and the image of its exceptional divisor would have dimension at most \(\dim W\le1\). This would contradict dominance by the final strict transform \(E_0\). Thus the residual base ideal at \(W\) has order at least one. The total order of \(I\) on \(E_0\) equals this order plus the contributions of earlier fixed exceptional divisors containing \(W\). It is exactly one. Since every earlier exceptional divisor has positive total base-ideal order, no earlier exceptional divisor contains \(W\). The discrepancy formula for a blowup of a smooth centre therefore gives \(a_0=\operatorname{codim}(W)-1\in\{1,2\}\), with no earlier discrepancy contribution. This rules out increasing the discrepancy by unnecessary blowups after the map has become regular.

Adjunction on a smooth general fibre gives
\[
  2g(F_1)-2=K_ZF_1=a_0 E_0F_1=a_0 .
\]
Consequently \(a_0=2\), \(g(F_1)=2\) and \(W\) is a point. The centre point is outside the earlier exceptional locus. In particular \(E_0\) is birational to \(\mathbb P^2\) and so is its degree-one image \(Y\).

The image curve \(\Gamma=\pi(F_1)\) is smooth, including at its base point. Indeed \(F_1\) meets the inverse image of the base ideal at only one point, with \(I\mathcal O_{F_1}\) of vanishing order one. At least one original local generator of \(I\) restricts there with order exactly one. Hence \(\pi|_{F_1}\) is immersive at that point and is an isomorphism away from the base locus onto its image there. It is injective, since just one point maps into \(V(I)\). Properness and the local analytic immersion criterion identify \(F_1\) with its smooth image. Equivalently, no additional analytic branch over the base point can arise.

The geometric generic fibre has genus two. Its unique hyperelliptic involution is defined over \(\mathbb C(Y)\), giving a birational involution \(\iota\) of \(X\) over \(Y\). It is an isomorphism in codimension one: on a common smooth resolution, pulling back a nowhere vanishing volume form along the two legs gives forms proportional by birational invariance of \(H^0(K_X)\). Their zero loci are exactly the respective exceptional divisors. Hence the same divisors are exceptional for both legs. The map of \(|P|\) is fixed on its image by \(\iota\). A general member is the unique moving divisor over a general hyperplane section of \(Y\) and is integral with multiplicity one. Its strict transform under \(\iota\) therefore equals itself. Thus \(\iota\) preserves its ample line bundle. Equality of its graded section ring on the common codimension-one open set now extends \(\iota\) to an actual automorphism of \(X\) by taking Proj.

Let \(R_\iota\) be the reduced union of the divisorial components of its fixed locus. This is a nonzero effective Cartier divisor. On a general smooth fibre there are six fixed points and at most one of them is in the base locus. A subset of dimension at most one in the locus of definition cannot dominate the image surface \(Y\). Thus there is a divisorial component of fixed points. At a fixed point on a general invariant \(\Gamma\), the hyperelliptic involution acts by \(-1\) on the tangent line to \(\Gamma\). A finite-order automorphism is locally analytically linearizable, so its fixed divisor is smooth there and the tangent to \(\Gamma\) is transverse to the \(+1\) tangent eigenspace of the divisor. This also applies at the base point if it is on a divisorial component. It follows that
\[
                 0\le R_\iota\Gamma\le6 .
\]

If there were infinitely many exceptional records, some actual involution would recur infinitely often by finiteness of \(\operatorname{Aut}(X)\). Choose a general \(\Gamma_q\) for each of these systems. By (12), \(0<u\Gamma_q<1/q\). Then \(h\Gamma_q\to\infty\), since for bounded positive integers \(d=h\Gamma_q\) the positive elements of the sets \(\mathbb Z+\alpha d\) have a uniform positive lower bound. Write the fixed nonzero integral divisor class \(R_\iota=a u+b h\). Its coefficient \(b\ne0\), because the ray of \(u\) is irrational. Thus \(|R_\iota\Gamma_q|=|a u\Gamma_q+b h\Gamma_q|\to\infty\), a contradiction. \(\square\)

**Corollary 7.7.** The sharpest necessary bounds obtained in this round are
\[
   \mu_-\ge\kappa,\qquad \mu_+\ge\kappa/2,\qquad
   \kappa\le1/\sqrt3.
   \tag{13}
\]
If \(\kappa>6/11\) the continued fraction is eventually periodic with odd partial quotients 1 and even partial quotients 2, so \(\alpha\in\mathbb Q(\sqrt3)\). In particular an irreducible cubic candidate has \(\kappa\le6/11\).

*Proof.* All sufficiently late upper record classes have \(\ell(P)\le4P^3+36\) by Proposition 7.6. On records with \(q r_q\) bounded, division by \(q\) gives \(C\le12A\liminf(q r_q)\), with the same error estimate as in §2. This gives the bound for all denominators. In detail, along any sequence \(q_i\to\infty\) with \(q_i r_{q_i}\) bounded, take the record denominator \(d_i\le q_i\) minimizing \(r_j\) for \(j\le q_i\). Since \(r_{d_i}\le r_{q_i}\to0\), we have \(d_i\to\infty\), and \(d_i r_{d_i}\le q_i r_{q_i}\). This also explains why Proposition 7.6 need not bound every ample divisor on \(X\) by the stronger constant.

Use (9) again. If \(\kappa>6/11\), all sufficiently late odd partial quotients are 1, as \(\kappa>1/2\). Were infinitely many even ones at least 3, the adjacent \([0;1,\ldots]\) tails would give infinitely many odd \(\theta\le1/(3+1/2+1/2)=1/4<\kappa/2\). Hence all late even ones are at most 2. If infinitely many were 1, their backwards tails for even \(n\) would be at least \(1/2\), while the forward tail would be at least \(1/3\). This gives infinitely many even \(\theta\le6/11\), contradicting \(\mu_-\ge\kappa\). Thus the tail is as asserted. For \(r=[0;\overline{2,1}]\) we have \(2r^2+2r-1=0\) and the even \(\theta\) tend to \(1/(1+2r)=1/\sqrt3\). If \(\kappa\le6/11\), the upper bound in (13) is automatic. \(\square\)

For the quadratic in §5, (13) strengthens the second necessary condition in (11) to \(C\le4m_+L_1(u)\). Indeed on a positive minimum-norm Pell orbit with \(P=qu+t h\), \(Q(P)=m_+=qt\,\partial_h Q(u)+t^2Q(h)\), \(t=O(1/q)\) and \(\partial_h Q(u)=3A/L_1(u)>0\). These are eventually upper nearest-integer approximations, so \(\kappa/2\le\lim qt=m_+L_1(u)/(3A)\). The formal small-slope data from §5 pass even this stronger condition.

The same proof of Proposition 7.6 excludes infinitely many surface-image records of total fibre degree one, even if \(\ell(P)\le4P^3+36\): after Lemma 7.5 the involution argument only uses the degree-one property. There is also a uniform upper bound on the remaining degrees. In image dimension \(k=2,3\), let \(b\) be the total \(P\)-degree on a general fibre for \(k=2\) or the ordinary generic degree for \(k=3\). As proved above, \(P^3\ge b\,\deg Y\ge b(h^0(P)-k)\). For late records \(\ell(P)\to\infty\), so \(h^0(P)-k=P^3/6+\ell(P)/12-k>P^3/6\). Thus all late maps have \(b\le5\). The surface-image alternatives have \(2\le b\le5\) and supply covering curves of \(u\)-degree at most \(5/q\). Generically finite alternatives have \(1\le b\le5\).

The remaining obligation includes the case of generically finite systems of irreducible interior record divisors of unbounded dimension, with positive \(C\) too small for the exterior Riemann–Roch or interior degree tests to force a contradiction. In the quadratic case the sector tests explicitly fail to contradict the formal example above. In the irreducible cubic case bounded partial quotients with a small value of \(\kappa\) remain possible for the purpose of these deductions. A concrete next test is to use the generically finite maps or their ramification to produce an actual bounded-degree divisor or covering-curve obstruction on a fixed finite-fundamental-group threefold, or to construct an actual threefold with the required ray. Neither case can be settled by identifying abstract lattice vectors with effective divisors or by invoking a boundedness theorem separately at each fixed volume. Rational nef nonvanishing elsewhere, actual movable covering, ordinary domains for the relative problem and birational finiteness remain separate parent obligations.

## Primary source comparison

- D. R. Heath-Brown and P. M. H. Wilson, *Calabi–Yau threefolds with \(\rho>13\)*, pp. 53–54. P. Görlach, *On the Cone Conjecture for Calabi–Yau threefolds with Picard number three*, 2016 thesis, Lemma 4.11 and Proposition 4.13, develops the exterior Riemann–Roch strategy attributed to Wilson, *The role of \(c_2\) in Calabi–Yau classification*, p. 390. The quantitative surface margin, both rank-two approximation constants and their uses above have been proved directly. [Heath-Brown–Wilson](https://doi.org/10.1007/BF01934312) · [Görlach](https://wasd.urz.uni-magdeburg.de/goerlach/resources/MathMasterThesisGoerlach.pdf)
- T. Fujita, *On polarized varieties of small \(\Delta\)-genera*, 1982. A. Kanazawa and P. M. H. Wilson, *Trilinear forms and Chern classes of Calabi–Yau threefolds*, §2, record Chern bounds with additional freeness or embedding hypotheses. We used the degree inequality in (8) for arbitrary ample integral classes. Y. Bugeaud's work on continued fractions gives substantially more restrictive combinatorial transcendence criteria than merely bounded partial quotients. [Fujita](https://doi.org/10.2748/tmj/1178229197) · [Kanazawa–Wilson](https://atsushi-kanazawa.github.io/TrilinCY.pdf) · [Bugeaud](https://arxiv.org/abs/1012.1709)
- A. Beauville, *Variétés kählériennes dont la première classe de Chern est nulle*, §2, Théorème 1. S.-T. Yau, *On the Ricci curvature of a compact Kähler manifold and the complex Monge–Ampère equation, I*. B. Claudon, P. Graf and H. Guenancia, *Numerical characterization of complex torus quotients*. Only the smooth case of uniformization was used here. [Beauville](https://doi.org/10.4310/jdg/1214438181) · [Yau](https://doi.org/10.1002/cpa.3160310304) · [Claudon–Graf–Guenancia](https://doi.org/10.4171/CMH/543)
- A. Prendergast-Smith, *The cone conjecture for abelian varieties*, and M. Monti–A. Quedo, *The Kawamata-Morrison cone conjecture for generalized hyperelliptic varieties*, §§2–3 and Theorem A, give the polarization and quotient context for Proposition 7.4. K. Oguiso–J. Sakurai study smooth Calabi–Yau threefolds of quotient type in their convention. The odd analytic multiplicity argument above uses only the invariant two-dimensional Rosati-symmetric space. [Prendergast-Smith](https://arxiv.org/abs/1008.4509) · [Monti–Quedo](https://arxiv.org/abs/2403.13156) · [Oguiso–Sakurai](https://arxiv.org/abs/math/9909175) · [Oguiso, Theorem 1.2](https://arxiv.org/abs/1206.1649)

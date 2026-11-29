# Rational nef rays on smooth K-trivial threefolds of Picard number two

**Publication provenance.** The complete mathematical argument below is copied from [round010.md](../../../research/workspaces/ultimate-boss1-20261129/independent/round010.md), SHA-256 `c918329f20037d448d8522fd80b34aa1510b3e9f354a3739703a3d6bd294f1ff`, by /root/mkc_independent_r10. The [internal nonauthor review](../../../research/workspaces/ultimate-boss1-20261129/informed-b/review_rank_two_jet_rationality_r10.md) by /root/mkc_jet_review_r10 approves the exact frozen smooth theorem at review revision `fbad4bb4f59e421be415f53562552cb6baf9898a4a1558dfcbdc9756bec52c76`. The reviewer reconstructed the full jet, covering-family, arithmetic, torus-cover and ordinary-domain arguments. This canonical copy changes only the title, historical review status, and the version-qualified GKP citation to Theorem 1.17 in arXiv:1307.5718v3. It does not incorporate the reviewer's prospective singular observation. Main prepared the publication metadata. The full dimension-unrestricted absolute and relative A+B+C mission remains open. Internal nonauthor review is distinct from external peer review or machine proof certification.

**Scope and status.** This theorem has received the exact internal nonauthor review identified below. The specified strict Pell sequence cannot occur on one smooth projective complex threefold with the stated irrational nef ray. The exclusion extends to every irrational nef ray of numerical dimension two on a smooth projective complex threefold with numerically trivial canonical class and Picard number two. In fact the two extremal rays of its closed nef cone are rational. This gives the absolute, boundary-zero, rank-two rational-hull nef statement in dimension three. Numerical effectivity of a rational nef generator is a further question for the actual effective cone. The arbitrary-dimensional absolute and relative A+B+C mission remains open.

Write \(L=N^1(X)_{\mathbb Z}\) for numerical Cartier classes, so its rank is two and it has no torsion. An integral curve or surface is irreducible and reduced. All families and varieties below are over \(\mathbb C\). No birationality or generation statement for a record linear system is needed for the argument. Sections 2 and 3 give the geometric estimates used both in the explicit exclusion and its extension.

## 1. The proposed lattice and both approximation sides

On \(\mathbb Z^2\), set \(L_0=x+y,\ Q=x^2+8xy+y^2,\ F=12L_0Q,\ \ell=12L_0\). For \(F(D)=D^3\), the four integral values of the symmetric trilinear form on the ordered basis are
\[
                     12,\qquad 36,\qquad 36,\qquad 12 .
\]
Indeed \(F=12(x^3+9x^2y+9xy^2+y^3)\). Hirzebruch–Riemann–Roch with \(K_X\equiv0\) gives the integer
\[
                  (2F(D)+\ell(D))/12=L_0(D)(2Q(D)+1)
\]
on the entire lattice, including negative classes. In particular the mixed parity congruences hold, and \(p_1(D)=-2\ell(D)\equiv4F(D)\pmod {24}\). These are numerical checks, with no choice of a middle Betti number, torsion data or variety.

Put \(a=x+y,\ b=x-y\). The component in question is
\[
              {\cal P}=\{a>0,\ Q=(5a^2-3b^2)/2>0\}.
\]
Its integral points retain the condition \(a\equiv b\bmod 2\). The polarization matrix of \(F\) at \(H=(x,y)\) is
\[
 12\begin{pmatrix}x+3y&3x+3y\\3x+3y&3x+y\end{pmatrix},\qquad
 \det=-144(6x^2+8xy+6y^2)<0\quad(H\ne0).
\]
It has the required Hodge signature on \({\cal P}\). On the closure of this component the polar form \(B_Q\) of \(Q\) is nonnegative on pairs, by the reverse Cauchy inequality in signature \((1,1)\). The mixed cubic is \(4\sum_{\rm cyc}L_0(D_1)B_Q(D_2,D_3)\). Thus all nef mixed intersection signs hold on the proposed sector, with strict positivity for three interior arguments. The integral Chern functional \(\ell=12a\) is strictly positive throughout its nonzero closure. If \(J=(1,-1)\), the identity \(J^2=-2\ell\) holds as a curve functional. None of these facts supplies an actual nef cone.

Write \(\alpha=-4+\sqrt {15}\), \(u_0=(\alpha,1)\) and \(\lambda=4+\sqrt {15}\). Then \(L_0(u_0)>0,\ F(u_0)=0\). The integral unimodular transformation
\[
 T(x,y)=(-y,x+8y)
\]
multiplies \(x+4y+y\sqrt {15}\) by \(\lambda\) and preserves \(Q\). It need not preserve \(F,\ell\) or an actual ample cone. Put \(P_j=T^j(1,0)\). These are norm-one vectors tending projectively to \(u_0\) inside \({\cal P}\). If \(u_0\) were nef on a qualifying threefold, the ample side of the ray would be this side. Top self-intersection is positive on ample classes, and \(F\) changes sign across its simple zero with \(L_0>0\). Since the actual ample cone is full dimensional in a plane, every sufficiently late \(P_j\) is ample. The entire sector \({\cal P}\), or the original basis vectors, need not be ample.

Fix such a late \(J_0\) and work in the integral basis \(h=P_{J_0}, v=P_{J_0+1}\), with \(h\) ample. The normalized ray is \(u=v+\alpha h=\lambda^{J_0}u_0\). In this basis \(Q\) has the same expression as before, and the linear factor is \(L_0\circ T^{J_0}\). The subsequent classes have the exact form
\[
 P_{J_0+n}=q_nu+r_nh,\qquad
 q_n=\frac{\lambda^n-\lambda^{-n}}{2\sqrt {15}},\qquad
 r_n=\lambda^{-n},\qquad q_nr_n=\frac{1-r_n^2}{2\sqrt {15}}.        \tag{1}
\]
The coefficient of \(h\) in the original \((h,v)\) lattice chart is \(\lceil q_n\alpha\rceil\). Also \(A=u^2h=8\sqrt {15}\,L_0(u)>0\), since \(3u^2h\) is the cubic derivative in the \(h\) direction. The previous approximation threshold is \(\kappa=\ell(u)/(6A)=1/(4\sqrt {15})\).

The norm calculation gives
\[
 \liminf_{q\to\infty}q(\lceil q\alpha\rceil-q\alpha)=\frac1{2\sqrt {15}},
 \qquad
 \liminf_{q\to\infty}q(q\alpha-\lfloor q\alpha\rfloor)=\frac6{2\sqrt {15}}. \tag{2}
\]
For \(p-q\alpha=s\), the signed norm is \(s(2\sqrt {15}\,q+s)\). Its least positive value is 1. The least absolute value of a negative norm is 6. The possibilities \(-1,-4\) fail modulo 3, and \(-2,-3\) fail modulo 5. For \(-5\), writing \(z^2-15y^2=-5\) forces \(5\mid z\), then \(y^2\equiv2\bmod5\). The value \(-6\) occurs for \(z=3,y=1\). Along bounded \(q|s|\) these minimum norms give the lower bounds in (2). Powers of \(\lambda\), and \((3+\sqrt {15})\lambda^n\), give the respective limits. For strict upper records, observe that if \(0<j<q_n,\ 0<s<r_n\) were an upper error, its positive integral norm \(s(2\sqrt {15}\,j+s)\) would be smaller than 1. Thus the norm-one points are strict upper records. Distinct denominators cannot give the same error.

Along the positive Pell sequence, \(F=\ell=12L_0\), \(N=h^0(P)=3L_0\) if realized, and \(P^3=4N\). Equation (2) satisfies both one-sided bounds by \(\kappa\). The putative full-degree birational image would also satisfy the previous logarithmic bound because \(2P^3-\ell(P)=P^3\to\infty\) linearly in \(N\). Exterior floor classes close to the ray have \(L_0>0,\ Q\le-6\), so their Euler characteristic already has the required negative sign. Thus the elementary lattice, intersection, Chern and one-sided approximation tests do not exclude this example. Its failure uses the section geometry on a fixed threefold.

## 2. A section-count bound for generating jets

**Lemma 10.1.** Let \(D\) be an ample line bundle on a smooth integral projective \(d\)-fold. If its complete system generates \(s\)-jets at one closed point, \(s\ge1\), then
\[
                  h^0(D)\ \le\ (1+d/s)^d\,\frac{D^d}{d!}.           \tag{3}
\]

*Proof.* Choose regular parameters and a local trivialization at the point. In the formal power-series expansion take the smallest exponent in total-degree-then-lexicographic order. This is a multiplicative leading exponent with one-dimensional leaves. The finite set \(A\subset\mathbb Z_{\ge0}^d\) of exponents attained by nonzero sections has size exactly \(h^0(D)\) because eliminating the leading coefficient decreases the dimension by one, and independent representatives for distinct exponents cannot cancel in their first term. No nonzero section has zero formal germ. Jet generation gives every exponent of total degree at most \(s\), by lifting the corresponding monomial modulo the \((s+1)\)-st power of the maximal ideal.

Write \(K=\operatorname{conv}(A)\), taking Euclidean volume for which \(\mathbb Z^d\) has covolume one. We claim \(\operatorname{vol}(K)\le D^d/d!\). Here is a direct justification that does not require normal generation of any ring. The semigroup \(S\) generated by \((a,1),\,a\in A\), has group \(\mathbb Z^{d+1}\), since \(0,e_1,\ldots,e_d\in A\). For every integral point of its real cone, express it as a real nonnegative sum of the generators and subtract the integer parts of the coefficients. The integral remainder lies in a fixed bounded set, so only finitely many remainders occur. Write each remainder \(r=s_r-t_r\) with \(s_r,t_r\in S\). Translation by \(\sum_r t_r=(z,l)\) sends every integral cone point into \(S\). Thus the distinct lattice points in \(mK\) give at least that many distinct degree-\((m+l)\) semigroup exponents. Products of actual sections realize these exponents with the compatible local trivialization of \((m+l)D\). Hence
\[
          \#(mK\cap\mathbb Z^d)\ \le\ h^0((m+l)D).
\]
Divide by \(m^d\) and take the limit using lattice Riemann sums for a polytope and the leading Hilbert coefficient for an ample line bundle.

The simplex of coordinate intercepts \(s\) lies in \(K\), so \([0,1]^d\subset(d/s)K\). The translates of the unit cube by \(A\) have disjoint interiors and lie in \(K+[0,1]^d\subset(1+d/s)K\). Taking volume proves (3). \(\square\)

For smooth projective threefolds with \(K_X\equiv0\), Kodaira vanishing applies to every ample \(P=K_X+(P-K_X)\), and Riemann–Roch gives
\[
               h^0(P)=P^3/6+\ell(P)/12,\qquad\ell=c_2(X).
                                                                    \tag{4}
\]
In particular \(\chi(\mathcal O_X)=0\) by the degree-three Todd formula. A polarization with \(P^3=4h^0(P)\) cannot generate 21-jets at any point because its ratio \(h^0(P)/(P^3/6)=3/2\) exceeds \((1+3/21)^3=512/343\). More generally, any fixed lower bound \(1+\delta>1\) on that ratio excludes an order \(s\) depending only on \(\delta\).

**Lemma 10.2.** Suppose \(|P|\) fails to generate \(s\)-jets at every point of such a threefold, and
\[
            P^3\ge[3(3+s)]^3,\qquad
            P^2S\ge[2(3+s)]^2\quad\text{for all integral surfaces }S.
                                                                    \tag{5}
\]
Then there is an algebraic covering family of integral curves of \(P\)-degree at most \(s+2\).

*Proof.* Use Ein–Küchle–Lazarsfeld, *Local positivity of ample line bundles*, Corollary 2. For a nef line bundle \(L'\) on a smooth projective \(d\)-fold, their sufficient hypothesis is \((L')^rY\ge[r(d+s)]^r\) for every integral \(r\)-dimensional subvariety \(Y\), \(1\le r\le d\), not contained in a fixed countable union of proper closed subvarieties. The conclusion is generation of \(s\)-jets by \(K_X+L'\) at a general point. Here \(d=3,\ L'=P-K_X\) is an ample line bundle, and its intersections equal those of \(P\).

If there were no covering family as asserted, stratify the countably many Hilbert schemes by the geometrically integral fibre locus, irreducible parameter pieces and degrees. The closures of the evaluation images for all pieces of degree less than \(3+s\) would be a countable union of proper closed subsets. Every curve of such degree would be contained in that union. Outside this exceptional collection the required degree bounds hold in dimension one, and (5) gives them in dimensions two and three. The cited corollary would generate the excluded jets. Thus a single finite-type irreducible family with integral general member has dominant evaluation and constant integral degree at most \(s+2\). The family may vary with \(P\). \(\square\)

## 3. Two distinct covering families force a reducible divisor

**Lemma 10.3.** Let \(X\) be a smooth integral projective complex threefold, \(P\) an ample line bundle, and let \(\mathcal A,\mathcal B\) be algebraic covering families of integral curves. Suppose their general members have different numerical classes and have \(P\)-degrees at most \(a,b\), respectively. If
\[
                    h^0(P)>2(a+1)\binom{b+2}{2},                   \tag{6}
\]
then a member of \(|P|\) contains two distinct integral surfaces.

*Proof.* Work with the flat projective universal curves in the corresponding Hilbert families, on irreducible open parameter pieces. Shrink so all fibres are integral and the curve numerical classes are fixed. There is a two-dimensional smooth parameter slice \(T\) of the first family for which evaluation \(e:U\to X\) on its universal curve \(\pi:U\to T\) is dominant and generically étale. To see this, take a general smooth point of the total family, smooth over the smooth parameter base and in the smooth locus of its embedded fibre. The evaluation differential surjects by generic smoothness and has rank one on the vertical tangent. Two additional tangent vectors give a basis modulo that direction. Their images in the parameter tangent span a two-plane. In local algebraic coordinates on the smooth parameter space choose a surface through that point with this tangent plane. Equivalently, general linear sections through the point give a transverse two-plane. The sliced evaluation has full rank there, hence is dominant and generically étale. Flatness, projectivity and the fibre identifications persist on this slice. This argument applies as well when the original parameter piece already has dimension two.

For a general \(t\in T\), let \(U_t^{[b]}\) be the inverse image of the subscheme of \(T\) with ideal \(\mathfrak m_t^{b+1}\). Its successive layers, twisted by \(e^*P\), are \(P|_{C_t}\) tensored with \(\mathfrak m_t^j/\mathfrak m_t^{j+1}\), for \(0\le j\le b\), where \(C_t=e(U_t)\) is the embedded integral fibre. This follows by flatness. The layer multiplicity is \(j+1\) since \(T\) is smooth of dimension two. On an integral curve a line bundle of degree at most \(a\) has at most \(a+1\) independent sections, by pullback to its normalization and vanishing at \(a+1\) distinct smooth points. Consequently the kernel
\[
 W_t=\ker\!\left[H^0(X,P)\longrightarrow
                         H^0(U_t^{[b]},e^*P|_{U_t^{[b]}})\right]
\]
has codimension at most \(M=(a+1)\binom{b+2}{2}\). This counts transverse Taylor conditions along a whole curve, independently of its degree in any fixed projective embedding of \(X\).

There is a nonempty open \(C_t^\circ\) where evaluation at the corresponding points of \(U_t\) is étale and through every point passes a good member of \(\mathcal B\). Indeed the étale locus is dense open in \(U\), and the second evaluation image contains an open dense subset of \(X\). For \(w\in W_t\) and \(x\in C_t^\circ\), its pulled-back germ belongs to the \((b+1)\)-st power of the fibre ideal, hence to the \((b+1)\)-st power of the full maximal ideal. The étale map identifies the completed local rings at these complex points, so \(w\) has order at least \(b+1\) at \(x\) on \(X\). On the normalization of any integral member of \(\mathcal B\) through \(x\), a nonzero restricted section would have a zero of order at least \(b+1\) and total degree at most \(b\). Therefore every \(w\in W_t\) vanishes along each entire such curve.

Let \(Z_t\) be the closure of the union of these curves through \(C_t^\circ\). Since \(W_t\ne0\), it is contained in an effective Cartier divisor and has dimension at most two. The curves in this union are different from \(C_t\) by their numerical classes. Finitely many curve components different from \(C_t\) meet \(C_t\) in only finitely many points, and none of the curves in the union can be contained in a component equal to \(C_t\). It follows that the surface components of \(Z_t\) cover a dense subset of \(C_t\), so one such integral surface \(S_t\) contains \(C_t\). Every section in \(W_t\) vanishes on \(S_t\).

Choose one such \(t_1\). The good first-family fibres cover a dense set of \(X\), so choose a good \(t_2\) whose fibre is not contained in \(S_{t_1}\). Then \(S_{t_2}\ne S_{t_1}\). Formula (6) gives a nonzero section in \(W_{t_1}\cap W_{t_2}\) whose Cartier divisor contains both surfaces. \(\square\)

## 4. Exclusion of the strict Pell model with explicit degrees

**Theorem 10.4.** There is no smooth connected projective complex threefold with \(K_X\equiv0\), the rank-two Cartier lattice and forms of §1, and nef ray \(\mathbb R_{\ge0}u_0\).

*Proof.* Use the ample integral chart of §1 and abbreviate \(P=P_{J_0+n}=q_nu+r_nh\). Set \(B=uh^2>0,\ V=h^3>0\). For any nonzero effective integral divisor \(D=j u+s_Dh\), we have \(s_D>0\). Indeed \(u^2D=A s_D\ge0\) by nefness, and the kernel of \(u^2\) is the irrational line \(\mathbb R u\), which contains no nonzero rational class. Also \(h^2D>0\) since \(h\) is ample. Here \(j\in\mathbb Z,\ s_D=k-j\alpha\) for an integer \(k\). Choose \(0<\tau<\min(1,B/V)\). If \(s_D<\tau\), then \(0<jB+s_DV\) forces \(j\ge0\), and \(j=0\) would force \(s_D\) to be a positive integer less than one. Thus \(j\ge1\). In particular
\[
          1\le Q(D)=s_D(2\sqrt {15}\,j+s_D).
                                                                    \tag{7}
\]
In any effective decomposition of \(P\), every summand has \(s_D\le r_n<\tau\) eventually, so all summands lie in the same positive component of \(Q\). Counting multiplicities, the reverse triangle inequality for \(\sqrt Q\) bounds their number by \(\sqrt{Q(P)}=1\). Explicitly, for these summands the two light coordinates are \(s_D>0\) and \(2\sqrt {15}\,j+s_D>0\). Cauchy–Schwarz bounds the sum of their geometric means by the geometric mean of their sums. All the summands have integral positive norm. Thus every divisor in \(|P|\) is integral. The same proof bounds the number of components, with multiplicity, of a divisor numerically \(mP\) by \(m\), for each fixed positive integer \(m\) and all sufficiently large \(n\).

The surface minimum in (5) grows to infinity. If \(s_D\ge\tau\), then \(P^2D\ge Aq_n^2\tau\), since the remaining mixed terms in the expansion against an effective surface are nonnegative by nefness. Otherwise (7) gives \(s_D\ge 1/[(2\sqrt {15}+1)j]\), and
\[
    P^2D\ \ge\ A q_n^2s_D+2Aq_nr_nj
      \ \ge\ 2Aq_n\sqrt{\frac{2q_nr_n}{2\sqrt {15}+1}} .
\]
Here \(uhD=jA+s_DB\). By (1) the final lower bound tends to infinity uniformly in \(D\). Also \(P^3=12L_0(P)\to\infty\). Lemmas 10.1 and 10.2 with \(s=21\) imply that for each late \(n\) an actual covering family \(\mathcal F_n\) has \(P_{J_0+n}\)-degree at most 23.

For a member curve \(G\) of this family set \(d=hG\), a positive integer, and \(e=uG=vG+\alpha d>0\). The strict positivity holds by nefness and irrationality. The conjugate of \(e\) is \(e-2\sqrt {15}\,d\), and their product is a nonzero integer. If \(e\le1\), its conjugate has absolute value at most \(2\sqrt {15}\,d\). For \(e>1\) the same resulting lower bound for \(e\) is automatic. Therefore
\[
    e\ge \frac1{2\sqrt {15}\,d},\qquad
    \frac{q_n}{2\sqrt {15}\,23}\le d\le23\lambda^n .                \tag{8}
\]
The intervals in (8) at \(n\) and \(n+6\) are disjoint. Indeed \(q_{n+6}>\lambda^{n+6}/(4\sqrt {15})\), and \(\lambda^6>7^6>120\cdot23^2\). The two families therefore have different fixed numerical classes. To compare both in \(P_{J_0+n}\), use \(q_n<q_{n+6}\) and \(r_n=\lambda^6r_{n+6}\). It follows that \(\lambda^6 P_{J_0+n+6}-P_{J_0+n}\) is nef. A curve from the later family has earlier degree at most \(23\lambda^6<23\cdot8^6\).

Apply Lemma 10.3 on this \(X\) with the later family first, the earlier family second, \(a=23\cdot8^6,\ b=23\). Its sufficient threshold is the fixed integer
\[
              2(23\cdot8^6+1)\binom{25}{2}=3\,617\,587\,800.
\]
Eventually \(h^0(P_{J_0+n})=3L_0(P_{J_0+n})\) exceeds that integer. We obtain a divisor with two distinct prime components, contradicting the norm-one conclusion. No transformation of either family by a lattice symmetry, and no uniform bound on its degree in \(h\), was used. \(\square\)

## 5. Removal of the quadratic and prescribed-slope assumptions

**Theorem 10.5.** Let \(X\) be a smooth connected projective complex threefold with \(K_X\equiv0\) and \(\rho(X)=2\). If \(u\) is an irrational nef ray generator with \(u^3=0,\ u^2\ne0\) numerically, then \(c_2(X)u=0\).

*Proof.* We first reconstruct the approximation and surface estimates, including their dependence on \(X\). Choose primitive integral ample \(h\), complete it to a basis, orient the second vector \(v\), and normalize \(u=v+\alpha h\) with \(\alpha\) irrational. Write
\[
        A=u^2h>0,\quad B=uh^2>0,\quad V=h^3,\quad C=c_2(X)u.
\]
The first strict inequality follows because \(h\) is ample and the nonzero curve class \(u^2\) is a limit of classes of complete intersections. The second follows from the Hodge index theorem with \(h\). Every integral curve \(G\) has \(hG>0,\ uG=vG+\alpha hG>0\). Every nonzero effective integral divisor \(D=j u+s_Dh\) has \(s_D>0\) and \(h^2D>0\), exactly as in §4. We argue by contradiction with \(C>0\). Nonnegativity of \(C\) follows from Miyaoka's inequality \(c_2(X)H\ge0\) for ample \(H\) here, by continuity.

**Two-sided arithmetic bound.** There is \(0<c<1\), depending only on the fixed data, such that
\[
                  q\,|q\alpha-p|\ge c
            \qquad\text{for every integer }q\ge1,\ p\in\mathbb Z.    \tag{9}
\]
For the exterior approximation fix a smooth surface \(S\in|mh|\), with \(mh\) very ample. There is \(\eta>0\) with \((u-\eta h)|_S\) nef. Here is an elementary proof that also covers arbitrary Picard number of \(S\). Put \(I=B^2-AV>0\) by the Hodge index theorem on the span with \(h\). For an integral curve \(G\subset S\) set \(d=hG,\ e=uG\). Adjunction and projection in the surface intersection form give
\[
         -md-2\le G^2\le\frac{-Ad^2+2Bde-Ve^2}{mI}.
\]
The upper bound uses the inverse of the Gram matrix of \(h,u\) on \(S\), whose orthogonal complement is negative definite. Thus if \(e/d\le A/(4B)\), the inequality \(Ad^2\le2mI(md+2)\) bounds \(d\). For each of the finitely many possible positive \(d\), \(e\ge\{d\alpha\}>0\), since \(e\in\mathbb Z+\alpha d\). Hence \(e/d\) is uniformly bounded below.

For \(t=\{q\alpha\}\), the integral class \(D_-=qu-th\) has no section, because \(u^2D_-=-At<0\). For all large \(q\), \(D_-+S-K_X\) is ample on \(X\), and \((D_--K_X)|_S\) is ample since \(t/q<\eta\). Kodaira vanishing for the surface and the threefold, in the exact sequence of \(S\) twisted by \(D_-+S\), gives \(H^2(D_-)=H^3(D_-)=0\). Thus \(2D_-^3+\ell(D_-)=12\chi(D_-)\le0\). Along any sequence with \(qt\) bounded and \(q\to\infty\), division by \(q\) yields \(C-6Aqt+o(1)\le0\).

For the interior approximation let \(r=\lceil q\alpha\rceil-q\alpha\), so \(P=qu+rh\) is integral ample. We use \(h^0(P)\le P^3+3\). To check this without global generation, when \(h^0(P)>1\) resolve the complete system and write the nef pullback \(H=M+E\), where \(M\) is the base-point-free moving bundle and \(E\ge0\). If its nondegenerate image has dimension \(k\ge1\), nefness gives \(H^3\ge H^{3-k}M^k\). A general complementary linear slice of the image consists of \(\deg Y\) distinct points. Each general fibre has a component meeting the isomorphism locus of the resolution in its generic point, of positive integral \(H^{3-k}\)-degree. This follows from dominance of that dense locus and generic fibre dimensions. For \(k=3\), the generically finite degree is at least one. Thus \(P^3\ge\deg Y\ge h^0(P)-k\), by the elementary minimum-degree inequality. The case \(h^0(P)\le1\) is immediate. Equation (4) now gives \(\ell(P)\le10P^3+36\). Along \(qr\) bounded, division by \(q\) gives \(C\le30Aqr+o(1)\). In both the floor and ceiling cases the error follows by expanding the cubic and using that the respective error is \(O(1/q)\). Since \(C>0\), neither one-sided approximation product can tend to zero. Decreasing the common positive bound to handle finitely many indices proves (9).

**Ample records and uniform degree growth.** Use the successive upper regular continued-fraction convergents \(p_i/q_i>\alpha\), indexed here by upper convergents alone, and put \(r_i=p_i-q_i\alpha,\ P_i=q_iu+r_ih\). For all late indices,
\[
         c\le q_ir_i<1,\qquad
         2^k q_i\le q_{i+k}\le c^{-2k}q_i\quad (k\ge1).             \tag{10}
\]
Indeed the ordinary consecutive-convergent error is smaller than the reciprocal of the next denominator. This follows by writing the continued-fraction tail in the unimodular two-column formula. Together with (9) this bounds the next denominator above by \(q/c\) for each ordinary convergent. The ordinary recurrence gives a factor at least two in two steps. Upper and lower convergents alternate, proving (10).

Each upper convergent is a strict upper record. To verify just the needed version, use the integral basis \((p_i,q_i)\) and its immediately following *ordinary lower* convergent \((p',q')\). Here \(q'>q_i\) and the two errors are \(r_i>0\) and \(p'-q'\alpha<0\). A combination with coefficients \(a,b\in\mathbb Z\) and \(0< a q_i+bq'<q_i\) cannot give an error in \((0,r_i]\). If \(a,b\ge0\), the denominator is too large, and if both are nonpositive the denominator is nonpositive. If \(a\le0,b\ge0\), the error is nonpositive, and if \(a>0,b<0\) it exceeds \(r_i\). The zero-coefficient cases obey the same bounds.

Suppose \(P_i=D_1+D_2\) numerically for two nonzero effective integral Cartier divisor classes, allowing \(D_j\) themselves to be reducible. Writing each \(D_j=j' u+s h\) gives \(0<s<r_i\). Since \(r_i\to0\), the argument with \(h^2D_j>0\) in §4 gives \(j'\ge1\), and their coefficients sum to \(q_i\). Both summands have \(j'<q_i\), contradicting the strict upper record since \(s\in\mathbb Z-j'\alpha\). On smooth \(X\) all prime divisor components are Cartier. Hence every divisor of any line bundle representing \(P_i\) is integral for all late \(i\).

Fix \(0<\tau<\min(1,B/V)\). For any integral surface \(S'\equiv j u+t'h\), \(t'>0\). If \(t'\ge\tau\), nef intersection gives \(P_i^2S'\ge Aq_i^2\tau\). Otherwise \(j\ge1\) and (9) gives \(j t'\ge c\). Nefness and \(uhS'=jA+t'B\) then give
\[
  P_i^2S'\ge A q_i^2t'+2Aq_ir_i j
           \ge 2A q_i\sqrt{2c q_ir_i}\ge 2\sqrt2\,A c q_i .       \tag{11}
\]
In particular the minimum over all integral surfaces grows without any hypothesis on their classes. Also \(P_i^3\ge3A c q_i\). On the other hand
\[
       \frac{P_i^3}{q_i}
            =3Aq_ir_i+3B r_i^2+V r_i^3/q_i\le3A+o(1),\qquad
       \frac{\ell(P_i)}{q_i}=C+o(1).
\]
Thus (4) gives \(h^0(P_i)/(P_i^3/6)\ge1+\delta\) eventually, for example with \(\delta=C/(12A)>0\). Choose an integer \(s\) with \((1+3/s)^3<1+\delta\), and put \(b=s+2\). This choice is fixed before \(i\) tends to infinity. Equations (3), (5) and (11) give a covering family \(\mathcal F_i\) of \(P_i\)-degree at most \(b\) for every sufficiently late \(i\).

**The same threefold at two scales.** For any good curve \(G\in\mathcal F_i\), \(d=hG\) is a positive integer and \(e=uG>0\) satisfies \(e\ge c/d\) by (9) at denominator \(d\). From \(q_i e+r_i d\le b\),
\[
                         cq_i/b\le d\le bq_i/c.                    \tag{12}
\]
Fix \(k\) with \(2^k>b^2/c^2\). By (10) and (12), the \(h\)-degrees for \(\mathcal F_{i+k}\) are strictly larger than all those allowed for \(\mathcal F_i\). For the common polarization \(P_i\), the degrees of the later family are at most \(b c^{-(2k+1)}\) because the coefficients of the nef vectors \(u,h\) compare using \(q_i/q_{i+k}<1\) and \(r_i/r_{i+k}\le q_{i+k}/(c q_i)\le c^{-(2k+1)}\). Lemma 10.3 therefore applies with the fixed integer \(a=\lceil b c^{-(2k+1)}\rceil\) and \(b\) above, once \(h^0(P_i)\to\infty\) exceeds (6). Its divisor with two prime components contradicts the record property. This rules out \(C>0\) and proves the theorem. \(\square\)

## 6. Rationality of the nef cone and the effective-cone boundary

**Corollary 10.6.** Both extremal rays of the closed nef cone of a smooth connected projective complex threefold with \(K_X\equiv0,\ \rho(X)=2\) are rational. Its rational-hull nef cone admits an ordinary rational polyhedral domain for its faithful numerical automorphism group. If its binary cubic has no nonzero rational zero in that nef cone, the same holds on the actual effective nef cone. This last conclusion applies to any geometric realization of the lattice and Chern data of §1, regardless of the absence of such a realization in this note.

*Proof.* An irrational nef boundary \(u\) pairs strictly positively with every actual integral curve, by writing \(u=v+\alpha h\). It cannot be big. Otherwise write \(u=a+[E]\) numerically, with \(a\) ample and \(E\) effective real, by the big-cone form of Kodaira's lemma. The dual extremal Mori ray \(R\) annihilated by \(u\) has \(E\cdot R<0\). For small \(\epsilon>0\), \((X,\epsilon E)\) is klt, and \(R\) is \((K_X+\epsilon E)\)-negative. The cone theorem gives an actual rational curve spanning \(R\), a contradiction.

Consequently \(u^3=0\). If \(u^2=0\) numerically, the rational univariate cubic \(t\mapsto(v+th)^3\) has a repeated root at \(\alpha\). Its leading coefficient is \(h^3>0\). An irrational multiple root would bring the square of a rational irreducible polynomial of degree at least two as a factor, which is impossible. We are left with \(u^2\ne0\), so Theorem 10.5 gives \(\ell(u)=0\). The rational linear functional \(\ell\) must then vanish on the entire plane, since the line of \(u\) is irrational.

For completeness, the \(c_2\)-zero case has a different arithmetic restriction. The smooth torus-quotient characterization gives a finite étale Galois cover \(A_0\to X\) by an abelian threefold. For example Greb–Kebekus–Peternell, arXiv:1307.5718v3, Theorem 1.17, gives the abelian Galois cover étale in codimension two from \(K_X\equiv0\) and the vanishing of \(c_2(X)\) against an ample class. Purity over the smooth target makes the cover étale. Finite pull-push identifies \(N^1(X)_{\mathbb Q}\) with the deck-invariant rational divisor space of \(A_0\), and nefness can be tested after this pullback.

On real homology of the abelian variety, a rational ample class \(h\) and an independent invariant rational class \(v\) give invariant rational alternating forms \(E_h,E_v\) of type \((1,1)\), with \(E_h\) nondegenerate. Let \(T_0\) be the rational operator defined by \(E_v(x,y)=E_h(T_0x,y)\). The type \((1,1)\) and alternating identities make \(T_0\) complex-linear and self-adjoint for the positive inner product induced by \(h\). Its commutation with the deck linear parts follows from invariance of both forms. In particular \((x,y)\mapsto E_h(T_0^2x,y)\) is again an invariant rational alternating form of type \((1,1)\). It is an invariant rational divisor class by Lefschetz \((1,1)\), with translations acting trivially on these classes. Since this space has dimension two, \(T_0^2\) lies in the rational span of \(I,T_0\). The non-scalar self-adjoint operator therefore has a quadratic separable minimal polynomial and real roots. If it were irreducible over \(\mathbb Q\), its characteristic polynomial on the rational six-dimensional homology would be its cube. Each real eigenspace would have real dimension three, impossible for an operator commuting with complex structure. Its two distinct eigenvalues \(\beta_1,\beta_2\) are rational.

The polarization \(a h+b v\) is positive definite exactly when \(a+b\beta_1>0,\ a+b\beta_2>0\). Indeed on the complex torus one can average Kähler representatives by translations, and positivity is precisely that of the resulting invariant Hermitian form. Rational positive classes are ample, and the real ample cone in the invariant plane is the positive cone just described. Its two bounding lines are rational. This contradicts the last possible irrational ray and proves the closed-cone assertion.

Let \(u_1,u_2\) be the primitive integral nef generators. Every numerical automorphism permutes them. If the group is trivial, the full cone is its ordinary domain. If the transposition occurs, \(\operatorname{Cone}(u_1,u_1+u_2)\) gives an ordinary domain with separation of a nonidentity translate from its interior. This applies immediately to \(\operatorname{Amp}_+\), which is the closed nef cone here. A rational nef big generator has an effective positive multiple by the base-point-free theorem with \(K_X\equiv0\). Interior classes are real positive combinations of rational ample classes. Thus if the cubic is nonzero at both rays, the full cone also equals \(\operatorname{Nef}\cap\operatorname{Eff}\). For the specific type, \(\ell\) is nonzero, hence takes strictly positive values on the ample cone by nef nonnegativity and openness. This places every ample class in \({\cal P}\). Every nonzero rational point of \(\overline{\cal P}\) has \(a>0,\ Q>0\) since its two boundary lines are irrational. Both rational nef rays are therefore big. \(\square\)

For a general rank-two threefold a rational nef boundary can have zero cube. The project asks for the actual effective cone. Since the numerical group here is finite, finitely many translates of a rational polyhedral cone form a closed set. If a nef extremal ray were absent from the effective cone, the ample interior would still belong, so this missing ray would obstruct the actual-cone domain. Establishing numerical effectivity on every such ray remains necessary. Rational generators of zero cube and zero \(c_2\)-degree on nonflat threefolds are a specific next test. In numerical dimension two, Lazić–Oguiso–Peternell, Theorem 1.3, proves semiampleness for simply connected projective threefolds with \(c_1(X)=0,\ \rho=2,\ c_3(X)\ne0\). The case \(c_3(X)=0\) remains outside that theorem. The proof of §5 uses a positive linear-in-\(q\) correction in (4), which disappears at a \(c_2\)-null rational boundary. For B and C, rationality of the nef chamber on each smooth model alone does not control the number or quotient of the chambers of other models.

A separate next test towards the singular mission is to carry this argument across a resolution of one fixed \(\mathbb Q\)-factorial Gorenstein canonical threefold. The first concrete check is whether the numerical classes of *all* prime Weil divisors lie in one fixed fractional Cartier lattice, with the denominator independent of the divisor. If this and a bound on the number of prime components of a Cartier record are proved, the proof of Lemma 10.3 can intersect the kernels for one more distinct surface than that bound. An extension must also verify adjoint pushforward, the correct Riemann–Roch Chern functional and the jet test away from the exceptional locus.

## Sources, verification and input boundary

- L. Ein, O. Küchle and R. Lazarsfeld, *Local positivity of ample line bundles*, J. Differential Geom. **42** (1995), 193–219, Corollary 2, pp. 194–195. The actual adjoint bundle, the exceptional countable union, and the separate curve, surface and threefold degree bounds are identified in Lemma 10.2. This is the external jet-generation input. [Published text](https://www.math.stonybrook.edu/~roblaz/Reprints/Ein.Kuchle.Laz.LPALB.pdf) · [Authors' preprint](https://arxiv.org/abs/alg-geom/9408003).
- Y. Miyaoka, *The Chern classes and Kodaira dimension of a minimal variety*, in *Algebraic Geometry, Sendai, 1985*, Adv. Stud. Pure Math. **10** (1987), 449–476, Theorem 1.1. For the smooth \(K_X\equiv0\) case used here, \(c_2(X)H\ge0\) for ample \(H\), extending to nef classes by continuity. [Publication](https://doi.org/10.2969/aspm/01010449).
- O. Fujino, *Fundamental theorems for the log minimal model program*, Publ. Res. Inst. Math. Sci. **47** (2011), 727–789, Theorem 1.1(5), applied to an effective real klt boundary on a smooth threefold. [Published paper](https://ems.press/content/serial-article-files/41145).
- D. Greb, S. Kebekus and T. Peternell, *Étale fundamental groups of Kawamata log terminal spaces, flat sheaves, and quotients of Abelian varieties*, Duke Math. J. **165** (2016), 1965–2004, arXiv:1307.5718v3, Theorem 1.17. The flat branch here has smooth target and ordinary \(c_2\). [Authors' paper](https://arxiv.org/pdf/1307.5718v3).
- K. Oguiso, *Automorphism groups of Calabi–Yau manifolds of Picard number 2*, J. Algebraic Geom. **23** (2014), 775–795. His finiteness theorem in odd dimension does not itself give rationality of nef edges. V. Lazić, K. Oguiso and T. Peternell, *Nef line bundles on Calabi–Yau threefolds, I*, Int. Math. Res. Not. (2020), 6070–6119, gives the stated numerical-dimension-two semiampleness benchmark under its nonzero \(c_3\) hypothesis. [Oguiso](https://arxiv.org/abs/1206.1649) · [Lazić–Oguiso–Peternell](https://arxiv.org/abs/1601.01273).

The project inputs were the assigned original mission and definitions, obstacle packet, operating instructions and independent-line material only. The relevant predecessor files are round007.md, round008.md (SHA-256 **4e9e6fe8bd68f393c3374070e30e02150a57f145ed5fe807adb43790e5d2efd0**) and round009.md (SHA-256 **3299f27d7bb928421f4a34993a348705c208c2aa8d8438d63dd2ce340653dd91**). The load-bearing approximation and record arguments are reproved above. The previous birationality, Castelnuovo and logarithmic-gap manuscripts are not prerequisites for the contradiction. A discrete Brunn–Minkowski theorem was considered and then made unnecessary by Lemma 10.1. An exact symbolic check verified the Hessian, \(J^2\), \(A\) and the displayed integer threshold. The congruences in §1 certify the minimum negative norm in (2). The source was submitted as one actual independent dispatch and subsequently received the internal nonauthor review identified above. Theorem 10.4 excludes the proposed joint geometry. Geometric realization of the two integral forms with other nef edges and the full singular, relative and dimension-unrestricted problem remain open here.

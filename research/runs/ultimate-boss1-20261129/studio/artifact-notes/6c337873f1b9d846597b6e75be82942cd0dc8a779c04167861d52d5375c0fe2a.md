# A forced extension of the effective cone and five excluded first-flop walls

Boss1, MKC-ULTIMATE, informed-b, dispatch 003. This is a conventional proof candidate for the specific rank-two model of informed-a/round003.md, §4, SHA-256 eb7a5aee31c0fa1af48805cc32a36846a0eb148d3d0345095ba5bfef781b0d45. It is ready for nonauthor challenge. The cubic, lattice and fixed-volume countermodel belong to that earlier note. The symmetric-boundary flop test was suggested by Main. The arguments below strengthen that test to arbitrary effective cones and examine the adjacent nef chamber. No realization of the earlier numerical data, global cone theorem, or claim of priority is made.

## 1. Statements and conventions

Let \(X\) be a smooth projective complex threefold with \(K_X\equiv0\), Cartier numerical lattice \(L=\mathbb ZH\oplus\mathbb Z B\), \(H=(1,0)\), \(B=(0,1)\), and
\[
 \operatorname{Amp}(X)=\{(x,y): x>\sqrt2\, y>0\},\qquad
 F_X(x,y)=6x^3-12xy^2 .
\]
Write \(R=(\sqrt2,1)\), \(a=(\sqrt2,-1)\), \(P=\overline{\operatorname{Eff}}(X)\), and \(M=\overline{\operatorname{Mov}}(X)\). Here actual effectivity means the cone of finite nonnegative real combinations of effective Cartier divisor classes. \(P\) denotes its closure in the arguments concerning volume. Bigness means membership in the interior of \(P\).

**Theorem A.** The vector \(R\) belongs to the boundary of \(P\), whereas \(a\) is big. In particular, the symmetric open effective cone \(\{0\}\cup\{x>\sqrt2|y|\}\), and even the corresponding *closed* pseudoeffective cone, cannot be the indicated geometric cones. The proof requires neither a prescribed effective cone nor prescribed \(c_2\).

**Theorem B.** Suppose the contraction of \(H\) is small. Let \(Y\) be its flop, with Cartier numerical lattices identified by strict transform. For the calculation involving \(c_2\), suppose \(c_2(X)\cdot(x,y)=12x\), and take the smooth Calabi–Yau threefold setting of Wilson's Type I flop formula. More generally the conclusion applies whenever the indicated integral change formulas hold:
\[
 F_Y(x,y)=6x^3-12xy^2-Ny^3,\qquad c_2(Y)\cdot(x,y)=12x+2\mu y,
 \qquad N=\sum_j m_j j^3,\quad \mu=\sum_j m_j j .
\]
Here \(m_j\) are finitely supported nonnegative integers for \(j\ge1\), and \(N>0\). On \(Y\) the other end of its nef chamber, moving from \(H\) toward \(y<0\), must be a **rational big** ray, with the sole remaining possibility \(N=\mu=6\) and the ray through \(H-B=(1,-1)\). In that possibility \(H-B\) has numerical dimension two and \(c_2(Y)\cdot(H-B)=0\). In particular, the five apparently compatible irrational cubic roots for \(N=1,\dots,5\) cannot be nef. A rational big end could define either a divisorial contraction or another small contraction.

Under the additional Calabi–Yau assumptions \(K_Y\sim0,\ h^1(Y,\mathcal O_Y)=0\), the \(N=6\) exceptional ray, if nef, is numerically non-effective. If in addition \(Y\) is simply connected and \(c_3(Y)\ne0\), that ray cannot be nef either. These extra conclusions use threefold log abundance, the classified \(c_2\)-contractions and, for the last assertion, a rank-two semiampleness theorem.

## 2. Threefold vanishing, prime divisors and the two cones

Let \(Z\) be a smooth projective threefold with \(K_Z\equiv0\). Suppose \(D\) is Cartier and some smooth irreducible ample surface \(S\) has \(D|_S\) nef and big. For all integers \(m,j\ge1\), adjunction gives
\[
 (mD+jS)|_S-K_S\equiv mD|_S+(j-1)S|_S.
\]
The right-hand side is nef and big, including \(j=1\). Kawamata–Viehweg vanishing on the smooth surface kills \(H^i(S,(mD+jS)|_S)\) for \(i>0\). In the restriction sequence, the maps from \(H^i(Z,mD+(j-1)S)\) to \(H^i(Z,mD+jS)\) are therefore injective for \(i=2,3\). For each fixed \(m\), the groups at the right end vanish for all sufficiently large \(j\) by Serre vanishing. Hence \(H^2(Z,mD)=H^3(Z,mD)=0\) and
\[
 h^0(Z,mD)\ge\chi(Z,mD)=\tfrac16m^3D^3+\tfrac1{12}m\, c_2(Z)\cdot D.
\]
In particular \(\operatorname{vol}_Z(D)\ge D^3\). This restriction argument also appears in Wilson, Proposition 4.1, in the positive-index cone; the displayed proof describes exactly which hypotheses we need. [Wilson 2023 version, Propositions 4.1 and 4.4](https://arxiv.org/pdf/1706.01268)

Two applications will be used. First, for a mobile Cartier divisor \(D\), a general very ample \(S\) meets its base locus in a finite set or the empty set. The restricted linear system therefore has no fixed curve, and \(D|_S\) is nef. For \(kD+A\) with \(A\) very ample and \(k\ge1\), its restriction is ample on the same surface. Applying the displayed inequality, dividing by \(k^3\), and passing to the limit gives \(\operatorname{vol}(D)\ge D^3\). Sums of mobile integral divisors are mobile by multiplying sections avoiding a given prime. Scaling and approximation by rational sums of these divisors proves
\[
 \operatorname{vol}_Z(v)\ \ge\ v_Z^3\qquad(v\in\overline{\operatorname{Mov}}(Z)).
\]
We use homogeneity, continuity of volume on numerical classes, and positive volume precisely on the big cone. This is also the inequality in Wilson's second proof of Theorem 0.1; it asserts nothing about arbitrary nonmovable classes. [Wilson, second proof of Theorem 0.1, p. 21](https://arxiv.org/pdf/1706.01268)

Second, suppose \(E\) is a prime with \(E^3>0\) and \(E^2A>0\) for some ample class \(A\). By openness we may take \(A\) integral and very ample after scaling. Bertini on the integral surface \(E\) embedded by \(A\) makes \(E|_S\) a reduced irreducible curve for general \(S\in|A|\); Bertini also makes \(S\) smooth and irreducible. On \(S\), this curve meets every distinct irreducible curve nonnegatively and has self-intersection \(E^2A>0\). It is nef and big. The preceding vanishing and the positive cubic term imply that \(E\) is big. Independently, any big prime \(E\) has a mobile multiple. Take a nonconstant function arising from \(h^0(Z,mE)>1\). Its nonempty pole divisor is \(kE\) for an integer \(k>0\); \(kE\) and \(kE+\operatorname{div}(f)\) share no divisor. This last argument works on normal projective varieties for Cartier primes.

For clarity, \(P\) is pointed and admits a compact slice. For a fixed ample \(A\), every pseudoeffective \(v\) satisfies \(A^2v\ge0\); if equality holds, intersect \(v\) with \(A(A\pm\epsilon T)\) for arbitrary \(T\), taking the perturbations ample. Both signs give \(ATv=0\). The Hodge index theorem for divisor classes on a threefold makes the pairing \(ATv\) nondegenerate. Thus \(A^2v>0\) for nonzero \(v\in P\), giving compactness by normalization. In Picard number two a nonmovable edge of \(P\) must carry the class of a nonbig prime. Indeed every prime in the interior is big and movable after scaling. If an edge carries no prime, all nonbig primes lie on the other edge. In the compact segment obtained by slicing \(P\) by \(A^2v=1\), the closed convex hull of the movable slice and at most that other endpoint can contain the first endpoint only if it lies in the movable slice. In particular every irrational extremal ray of \(P\) lies in \(M\). This argument needs no assumption that every rational pseudoeffective boundary class is actually effective.

## 3. The opposite conjugate is big

The class \(R\) is nonzero nef of cube zero. It has volume zero and belongs to \(\partial P\). The nef big Cartier \(H\) is semiample. The contraction to the normal Stein target is birational because \(H^3=6>0\), and nontrivial because \(H\) is nonample. A prime divisor contracted to a point or curve has \(H^2E=0\). Thus its coordinates are \(E=(0,b)\). For an ample \(A=(x,y)\) we have \(A^2E=-8xyb>0\), hence \(b<0\). If such a prime exists, \(a=\sqrt2H+(-B)\) is the sum of a big class and a positive multiple of \(E\). It is big. [Fujino, base-point-free theorem](https://arxiv.org/abs/math/9903041)

First show in either case that the segment of directions from \(H\) up to but excluding \(a\) consists of big classes. If it met the other boundary of \(P\) at \(v=(x,-t)\) with \(x>\sqrt2\,t>0\), then \(v^3>0\) and \(Hv^2=6x^2-4t^2>0\). If \(v\in M\), the volume inequality contradicts zero volume. Otherwise the ray is generated by a prime \(E\), and the second inequality persists at an ample class arbitrarily near \(H\). The prime criterion gives that \(E\) is big, another contradiction. As \(H\) is interior to \(P\), convexity and closedness give \(a\in P\). For simply connected Calabi–Yau threefolds, the corresponding non-strict inclusion also follows from Wilson's rank-two Proposition 5.1. [Wilson, Proposition 5.1](https://arxiv.org/pdf/1706.01268)

It remains to rule out \(a\in\partial P\) in the small case. All contracted curves have numerically proportional classes: the annihilator of \(H\) in the dual rank-two space is a line, and an ample class is positive on every nonzero curve. Thus the relative Picard number is one. A small threefold contraction \(f:X\to Z\) contracts finitely many curves to finitely many points. Numerical dimension zero gives \(K_X\sim_{\mathbb Q}0\). In compatible choices of canonical divisors, pushforward of a principal multiple of \(K_X\) is the same principal multiple of \(K_Z\). Hence \(K_Z\) is \(\mathbb Q\)-Cartier and \(K_X=f^*K_Z\) since \(f\) is small. [Hacon–Xu, Corollary 1.6](https://arxiv.org/pdf/1107.4149)

The terminal threefold flop theorem for this primitive projective crepant contraction, directed by a Cartier divisor negative on the relative ray, gives a projective flop \(X\dashrightarrow Y\) over the projective Stein target with the same analytic singularities as \(X\). Thus \(Y\) is smooth projective and \(K_Y\equiv0\). Under the codimension-one marking the strict transforms give the same actual effective and mobile systems and the same volumes. Numerical divisor spaces agree, since on smooth birational projective varieties pullback to a common resolution identifies \(\operatorname{Pic}^0\), and numerically trivial integral divisor classes are torsion modulo \(\operatorname{Pic}^0\). The shared face is the ray through \(H\), and \(y<0\) on the ample side of \(Y\). [Kollár, *Flops*, §§2.1–2.4](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/935429C246CD9BA763F639D42166A39D/S0027763000001240a.pdf/div-class-title-flops-div.pdf) · [Wilson, pp. 3–4](https://arxiv.org/pdf/1706.01268)

Here is a direct verification of the strict cubic change that does not assume simple nodes or a nonzero count of virtual curves. Take a smooth common resolution \(p:W\to X,\ q:W\to Y\) dominating the graph. It can be chosen identical off the flopping loci. For a divisor \(D\), the difference of its two pullbacks is supported over finitely many points of the contraction target. Multiplying by the common pullback of \(H\) kills all these terms numerically, since a multiple of \(H\) comes from that target. Hence all polarized cubic terms containing \(H\) agree on the two models, and \(F_X-F_Y=N y^3\) for some integer \(N\).

Start with a negative ample Cartier divisor on \(X\); by construction its transform is relatively ample on \(Y\). Add a sufficiently large multiple of \(H\) and scale so that \(D^+\) is very ample on \(Y\), with transform \(D\) still negative on all the original flopping curves. Choose a general member of \(|D^+|\) containing none of the finitely many centers on \(Y\) of the exceptional divisors of this fixed resolution. Then \(E=p^*D-q^*D^+\) is effective, since its nonexceptional strict parts agree, and it is exceptional for both projections. Write \(U=p^*D,\ V=q^*D^+\). Since both projections map each component of \(E\) to dimension at most one, \(U^2E=V^2E=0\), giving
\[
 F_X(D)-F_Y(D^+)=UVE.
\]
A component of \(E\) contributes zero unless it dominates the product \(C\times C^+\) of a flopping curve on either side. In that case its contribution is its positive coefficient times a positive generic degree times \((D\cdot C)(D^+\cdot C^+)<0\), by the projection formula.

There is a component of this last kind with positive coefficient. The normal graph's projection to the smooth \(X\) is a nonisomorphism, for otherwise the flop would be a morphism and the transform of the ample class \(D^+\) would be nef. A projective birational morphism to a smooth variety cannot be nontrivial and small: a relatively ample Cartier divisor would agree off codimension two with the pullback of its Cartier pushforward, hence everywhere as a divisor class on the normal source if there were no exceptional divisors. Therefore the graph has an exceptional surface over \(X\). Normalization is finite, so its image has dimension two in the graph inside \(X\times Y\). It lies in the two flopping loci and must dominate the product of two curves. The strict transform on \(W\) maps to a curve \(C\) with \(D\cdot C<0\), so the effective divisor \(D\) on \(X\) contains \(C\). Its total transform has strictly positive vanishing along this surface. The general \(D^+\) contains no such center, giving positive coefficient in \(E\). This proves \(UVE<0\). Since \(y(D)<0\), it proves \(N>0\).

If \(a\) were on \(\partial P\), its irrationality and §2 would put it in \(M\), also on \(Y\). But \(F_Y(a)=F_X(a)-N(-1)^3=N>0\), so \(\operatorname{vol}_Y(a)\ge N\) contradicts zero boundary volume. This proves Theorem A. When the symmetric actual cone is prescribed, the simpler argument that *every* prime is big also yields \(M=P\). Neither proof substitutes the pseudoeffective cone for the actual cone in a fundamental-domain claim.

## 4. Which cubic zero could end the adjacent nef chamber?

In Wilson's Type I formula, the small local deformation splits the exceptional scheme into isolated \((-1,-1)\)-curves. In homogeneous degree \(d\) along the flopping ray their numbers \(n_d\) are nonnegative integers. If \(\eta\) is the primitive class used there and \(m=B\cdot\eta\), then \(m\) is a positive integer with the chosen \(y>0\) orientation on \(X\), while \(H\cdot\eta=0\). Equations (2.1.1)–(2.1.2) give \(N=\sum_d n_d(md)^3\) and \(\mu=\sum_d n_d(md)\). Equivalently one may group by the positive integer degrees \(j\) of the deformed curves against \(B\). Thus \(N\equiv\mu\pmod 6\). Positivity of \(N\) already follows from the intersection argument. For \(1\le N\le7\), a term of degree \(j\ge2\) would contribute at least eight. Consequently \(\mu=N\) throughout this range. [Wilson, Proposition 2.1 and formulas (2.1.1)–(2.1.2)](https://arxiv.org/pdf/alg-geom/9707008)

Every nef class on \(Y\) has \(H^2D=6x\ge0\). An ample class on \(Y\) has \(y<0\) by the nontrivial flop, so its direction on that side can be parametrized by \((r,-1)\) with \(r\ge0\). Set \(f_N(r)=6r^3-12r+N\). Near \(H\) one has \(r\) large. For \(N\ge7\) the minimum on \(r\ge0\) is \(N-8\sqrt{2/3}>0\). For \(1\le N\le6\) the first zero met as \(r\) decreases is the largest positive root, followed immediately by a region of negative cubic that a nef cone cannot cross. A nonbig nef end must therefore equal this first root. For \(1\le N\le5\) it is in \((1,\sqrt2)\), since \(f_N(1)=N-6<0,\ f_N(\sqrt2)=N>0\) and \(f_N\) is strictly increasing on \([1,\infty)\). For \(N=6\) it is \(r=1\). The integer arithmetic below does not require an irrationality assumption on the roots.

## 5. Effective exterior divisors rule out the five roots

Fix \(1\le N\le5\), let \(r\) be the largest root, and suppose \(L_r=(r,-1)\) is nef on \(Y\). The integral class \(A=2H-B=L_r+(2-r)H\) is ample: the summands are independent nef classes with positive coefficients and an annihilating support functional would vanish on a basis. On \(Y\), containing both \(H\) and \(L_r\) in the nef cone is all this test requires.

By Angehrn–Siu, Corollary 0.2, \(K_Y+7A\) is globally generated on a smooth projective threefold. It is ample since \(K_Y\equiv0\). A general member \(S\) is smooth by Bertini, and connected by ampleness (or the morphism is finite onto a three-dimensional image, so Bertini gives irreducibility). Thus \(S\) is an integral smooth projective surface of numerical class \(7A\), with \(K_S\equiv7A|_S\). Neither very ampleness of \(7A\) nor control of \(\rho(S)\) is required. [Angehrn–Siu, *Effective freeness and point separation for adjoint bundles*, Corollary 0.2](https://people.math.harvard.edu/~siu/siu_reprints/siu_angehrn_invent1995.pdf)

Use two positive fractions \(s=p/q<a/b\) such that \(1<s<r<a/b<3/2\). Set \(D=pH-qB\) and \(B_N(z)=12z^2-8z+N-8\). The displayed certificates give \(B_N(s)>1\). On \(S\), the intersection matrix on the restrictions of \(H,B\) is
\[
 7\begin{pmatrix}12&4\\4&N-8\end{pmatrix}.
\]
Its determinant is \(49(12N-112)<0\). The plane of these restrictions contains an ample class, so its orthogonal complement in \(N^1(S)_{\mathbb R}\) is negative definite. For every integral curve \(C\subset S\), write \(u=H\cdot C,\ v=B\cdot C\). If \(D|_S\cdot C<0\), nefness of \(H,L_r\) yields \(u>0\) and \(s<t=v/u\le r\). Indeed \(u=0\) would imply \(v\le0\) and \(D\cdot C\ge0\). By orthogonal projection and the inverse matrix,
\[
 C^2\le-\frac{B_N(t)u^2}{7(112-12N)}.
\]
The function \(B_N\) is increasing for \(t>1\). Adjunction on the smooth surface gives \(C^2+7(2-t)u=2p_a(C)-2\ge-2\). With \(B_N(t)>1\), \(t>0\), \(112-12N\le100\), this implies
\[
 u^2\le9800u+1400,\qquad 1\le u\le9800.
\]
The last bound follows by evaluating the increasing difference \(u^2-9800u\) at \(u=9801\). If \(aq-bp=1\), every rational number strictly between \(p/q\) and \(a/b\) has denominator at least \(q+b\), even if presented unreduced. In fact \(vq-pu\) and \(au-bv\) are positive integers and \(u=b(vq-pu)+q(au-bv)\). Taking \(q+b>9800\) excludes \(t\). Thus \(D|_S\) is nef. Its square is \(7q^2 B_N(s)>0\), so it is big.

Write \(F_N(p,q)=6p^3-12pq^2+Nq^3=q^3 f_N(p/q)\). The following are exact integer witnesses. The same check on all five rows is included in [flop_rr_certificates.py](flop_rr_certificates.py). The first fraction is below the root and the second above it.

| \(N\) | \(p/q\) | \(a/b\) | \(F_N(p,q)\) | \(F_N(a,b)\) | \(q+b\) | \(\chi_Y(D)\) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 434593/317095 | 45609/33278 | −1314383 | 74654 | 350373 | 162680 |
| 2 | 184643/139662 | 74225/56143 | −113406 | 431864 | 195805 | 119188 |
| 3 | 845993/667695 | 108443/85588 | −2953833 | 179154 | 753283 | 19840 |
| 4 | 973924/810057 | 212357/176627 | −2049996 | 518654 | 986684 | 92220 |
| 5 | 813746/725921 | 213163/190157 | −915011 | 512503 | 916078 | 56310 |

For each row \(aq-bp=1\) and \(12p^2-8pq+(N-9)q^2>0\), the latter being exactly \(B_N(s)>1\). The opposite signs of \(F_N\) and the monotonicity on \([1,3/2]\) certify the bracketing by integer arithmetic. Discovery used finite continued-fraction truncations; their approximating properties, distribution and future partial quotients form no part of the proof.

By §2 at \(m=1\) and \(\mu=N\), the line bundle \(D\) now satisfies
\[
 h^0(Y,D)\ \ge\ \chi_Y(D)
 =\frac{F_N(p,q)+6p-Nq}{6}>0 .
\]
So \(D\) is actually effective. Yet
\[
 L_r^2D=(6r^2-4)(p-rq)<0 .
\]
Indeed \(L_r^2H=6r^2-4\) and \(L_r^3=0\); expand \(D=qL_r+(p-rq)H\). Two nef classes have nonnegative intersection with every effective prime on a threefold, by taking limits of ample intersections. This contradicts effectivity and excludes all five nef classes \(L_r\). It proves an obstruction on \(Y\) even if further small modifications exist.

If the remaining nef end is big, it is rational. One may apply Li–Zhao v8 Theorem 2.8 to a rational polyhedral cone in the big cone containing a neighborhood of a point on this extremal ray. Its nef intersection is rational polyhedral and still contains the extremal ray, which must then be rational. Here \(Y\) is smooth, the base is a point, and \(K_Y\equiv0\). A positive multiple of its integral generator is semiample by the base-point-free theorem. This proves Theorem B apart from the optional \(N=6\) consequence. [Li–Zhao v8, §2 and Theorem 2.8](https://arxiv.org/html/2206.13701v8)

## 6. The exceptional value six and the remaining obstruction

For \(N=\mu=6\), \(f_6(r)=6(r-1)(r^2+r-1)\). The first zero is \(L_0=H-B\). One has \(L_0^3=0,\ L_0^2H=2,\ c_2(Y)L_0=0\). If nef, \(L_0\) has numerical dimension two. RR at multiples gives \(\chi(mL_0)=0\). In fact \(\chi(pH-qB)=p(p^2-2q^2)+q^3+p-q\); since the collinear class \(L_0\) is rational, approximation from outside incurs an integral deficit \(q-p\ge1\). The preceding five certificates give no conclusion by specialization to six.

Assume now \(K_Y\sim0,\ h^1(Y,\mathcal O_Y)=0\), so that Oguiso–Sakurai's Calabi–Yau hypotheses hold. If \(L_0\) were semiample its contraction would have two-dimensional base and \(c_2\)-degree zero. Their classification covers both types of such contractions. Each minimal model comparison used below is a codimension-one isomorphism between smooth minimal threefolds, preserving \(\rho\), section spaces and bigness. [Oguiso–Sakurai, Theorems 3.4, 3.6, 3.7 and the remark after 3.7](https://arxiv.org/pdf/math/9909175)

* In type IIA their Theorem 3.6 gives a model birational to the Calabi example \(X_3\), of Picard number 36 by Theorem 3.4(2-0).
* In type IIK, Theorem 3.7(1)–(2) gives quotients of abelian threefolds by free actions, with numerically trivial \(c_2\). Here \(c_2(Y)H=12\). In case (3) the base has Picard number two, impossible for a threefold of Picard number two mapping onto it with a positive-dimensional fibre. Pullbacks of base classes are independent and a relatively ample divisor supplies a further class.
* In case (4) there is a crepant resolution of \((S_0\times E_0)/G\) birational over \(S_0/G\) to \(Y\), with \(S_0\) a normal K3 surface, \(E_0\) an elliptic curve, and each \(g\) acting componentwise. Pullbacks of ample Cartier divisors from \(S_0/G\) and from \(E_0/G\) give two independent, effective, rational divisor directions of volume zero. Indeed the first pullback restricts trivially to a general fibre of the first projection and the second has positive degree there. Their spaces of sections grow at most quadratically and linearly respectively, by projection to the bases. Both directions transfer by strict transform to \(X\). They would exhaust the two edge rays of its pointed rank-two pseudoeffective cone. This contradicts the irrational edge through \(R=(\sqrt2,1)\) proved in §3.

This rules out semiampleness under the additional assumptions. If the ray carried an effective numerical class, its extremality in \(P\) would put an effective prime \(E\) on it. Since the two classes are rational and \(\operatorname{Pic}^0(Y)=0\), some positive integral multiples of \(L_0\) and \(E\) are linearly equivalent (the numerical kernel modulo \(\operatorname{Pic}^0\) is torsion). The klt pair \((Y,\epsilon E)\) for small rational \(\epsilon>0\) has nef log canonical divisor, and three-dimensional log abundance would give semiampleness of \(L_0\). Hence this possible nef ray has no nonzero actually effective class. Lazić–Oguiso–Peternell, Theorem 1.3, excludes this possibility if \(Y\) is **simply connected** and \(c_3(Y)\ne0\). Their theorem is about a line bundle with nonzero numerical square, and does not give semiampleness for an irrational real class. [Lazić–Oguiso–Peternell, Theorem 1.3 and the discussion immediately after it](https://arxiv.org/pdf/1601.01273)

On the original positive-\(y\) side, any positive integral pair \((p,q)\) exterior to \(R\) has \(p^2-2q^2\le-1\). Thus \(\chi_X(p,q)=p(p^2-2q^2+1)\le0\). Negative Pell solutions make the value exactly zero. No positive exterior RR certificate of this form is available there. The positivity of \(c_2(X)\) on the original nef cone does not by itself supply a theorem excluding that irrational end; the statement often cited in this connection is identified as a conjecture in Kühnel's introduction. [Kühnel, introduction](https://msp.org/pjm/2004/217-1/pjm-v217-n1-p08-s.pdf)

The opposite effective cone must extend beyond \(a\). Except for the precise rational residue above, the adjacent model must meet a further big wall, which can be divisorial or small. This argument gives no bound on the number of subsequent walls, and no birational return identifying them. The original one-irrational-end nef cone, with appropriately enlarged effective cone, remains unexcluded by these arguments. The parent arbitrary-dimensional absolute and relative A+B+C problems remain open.

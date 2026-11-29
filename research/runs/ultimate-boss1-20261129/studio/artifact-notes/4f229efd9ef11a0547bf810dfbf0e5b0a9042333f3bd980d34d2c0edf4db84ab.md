# Independent round 006 — ample lattice vertices and actual automorphisms

One actual dispatch on the absolute problem. The project inputs were the original obstacle packet, its problem and definition files, and this line's notes. The following are proof candidates for nonauthor review. The general case of the parent problem is OPEN.

Throughout, \(X\) is a positive-dimensional normal projective \(\mathbb Q\)-factorial variety over \(\mathbb C\), \((X,\Delta)\) is klt, \(\Delta\ge0\) is real, and \(K_X+\Delta\equiv0\). Put \(L=N^1(X)_{\mathbb Z}\) for the Cartier numerical lattice, \(V=L_{\mathbb R}\), \(d=\dim X\), \(A=\operatorname{Amp}(X)\), \(F(x)=x^d\), and \(\Gamma=\operatorname{Aut}^*(X,\Delta)\) for the faithful numerical coefficient-preserving group. Write \(A_+=\operatorname{cone}(\bar A\cap L_{\mathbb Q})\), \(A^e=\bar A\cap\operatorname{Eff}(X)\), and \(E=\operatorname{ext}\operatorname{conv}(A\cap L)\). The effective cone uses finite sums. The ample cone is open and its closure is pointed by the definition of numerical equivalence on curves.

## 1. What fixed-volume finiteness gives without a wall bound

**Proposition 6.1.** The index of \(\Gamma\) in the group
\[
 G=\{g\in\operatorname{GL}(L):gA=A,\ F(gx)=F(x)\text{ for all }x\in V\}
\]
is finite. The following two conditions together are necessary and sufficient for an ordinary rational polyhedral fundamental domain on the actual \(A^e\):

1. \(F\) is bounded above on \(E\).
2. Every rational nef class is a finite nonnegative combination of effective Cartier classes.

Condition 1 alone is equivalent to an ordinary domain on \(A_+\). All these statements apply separately to the support-preserving numerical group as well.

*Proof.* Write \(\Delta=\sum b_i D_i\) with \(b_i>0\) and the \(D_i\) distinct primes. The equations \(K_X+\sum b_iD_i\equiv0\) are rational affine equations in the \(b_i\), since \(X\) is \(\mathbb Q\)-factorial. Add the rational equations imposing equality of coefficients within each original equal-coefficient block. The solution space has rational points dense in its real points. Take a sufficiently close rational solution, preserving positivity, the strict inequalities between different coefficient blocks, and klt. Klt is open on fixed support by checking one log resolution. The resulting rational boundary \(B\) has \(\operatorname{Aut}(X,B)=\operatorname{Aut}(X,\Delta)\) as actual groups. This also works for the empty boundary. Serebrennikov, Theorem 5.6, now gives finitely many \(\Gamma\)-orbits of integral ample classes at each fixed positive integer \(F\).

Choose \(h\in A\cap L\). The closed order interval \(I=(h-\bar A)\cap(-h+\bar A)\) is a neighborhood of zero and bounded. Otherwise normalizing an unbounded sequence in it would produce a nonzero vector in \(\bar A\cap(-\bar A)\). The stabilizer of \(h\) in \(G\) preserves \(I\), so its matrices are bounded and, being integral, form a finite set. The orbit \(Gh\) is \(\Gamma\)-stable and belongs to the fixed-volume level \(F(h)\). Thus there are only finitely many \(\Gamma\)-orbits on \(Gh\), and finiteness of \(G_h\) gives \([G:\Gamma]<\infty\) by double cosets. The assertion concerns numerical images. In particular the full numerical automorphism group of \(X\) contains \(\Gamma\) with finite index.

Every element of \(E\) is integral and ample, by Looijenga, Proposition–Definition 4.1 and its proof. Hence Condition 1 and fixed-volume finiteness give finitely many \(\Gamma\)-orbits on \(E\). Conversely finitely many vertex orbits bound \(F\) by invariance. Looijenga 4.1(iv) identifies that finiteness with polyhedral type for \((A_+,\Gamma)\). Application 4.14 gives an ordinary domain by choosing an interior rational dual covector with trivial stabilizer. Here is a justification of this choice. For a compact ball \(K\) in the interior of the dual cone and an interior point \(h^*\), constants \(0<a<b\) satisfy \(ah^*\le\xi\le bh^*\) on \(K\) in the order of the closed dual cone. If an integral dual transform \(g\) carries a point of \(K\) to \(K\), then \(gh^*\le(b/a)h^*\), which bounds \(g\) on the symmetric order interval defined by \(h^*\). Only finitely many such transforms occur. Their nonidentity fixed subspaces cannot cover the rational points of the ball. For this choice the closed translate of the domain is disjoint from its interior for every nonidentity.

Gachet–Lin–Stenger–Wang, Proposition 4.7, gives \(A^e\subset A_+\) for precisely the absolute \(\mathbb Q\)-factorial klt real-boundary setting used here. Condition 2 is equivalent to the reverse inclusion by convexity. If an ordinary rational polyhedral domain in \(A^e\) already exists, its translates cover \(A\) since all ample real classes are actual effective (express an interior point through ample rational classes). Looijenga 4.1(ii) then says that the orbit of this very cone equals \(A_+\). This proves necessity of both conditions. For a rational class, a real nonnegative expression in fixed integral effective classes can be made rational by taking a rational point in the coefficient polyhedron. Thus Condition 2 is numerical effectivity after multiplication, allowing a numerically equivalent representative. The support-preserving group contains the coefficient group and lies in \(G\), so its own fixed-volume finiteness and the same argument apply. \(\square\)

## 2. A geometric sufficient input for bounding the actual vertices

**Theorem 6.2.** Suppose \(d=2k\), \(F(x)=c\,q(x,x)^k\), where \(c>0\) and \(q\) is a rational nondegenerate symmetric form of signature \((1,\rho-1)\). Normalize \(q\) to be integral on \(L\), rescaling \(c\), and suppose \(A\subset P\) for one component \(P\) of \(q(x,x)>0\). Suppose, in addition, that there is a constant \(M>0\) such that
\[
       (\partial A)\cap P\ \subset\
       \bigcup_{\substack{e\in L\\-M\le q(e,e)<0}}e^\perp .
       \tag{1}
\]
Then \(F\) is bounded on the actual ample hull vertices on \(X\), and \(A_+\) has an ordinary rational polyhedral domain under \(\Gamma\). The same holds on \(A^e\) if and only if every rational nef \(q\)-isotropic ray is numerically effective. In particular an absence of such rational rays suffices. Neither the Lorentz power identity nor (1) is assumed for an arbitrary klt Calabi–Yau pair.

*Proof.* Let \(O^+(q,L)\) be the integral isometries preserving \(P\). There is a full-dimensional rational polyhedral sector \(T\subset P_+\) with \(O^+(q,L)T\supset P\). This is exactly the Lorentz example in Looijenga, Proposition 4.2 and Example 4.8, using the reduction theorem of Ash. Markman–Yoshioka, Proposition 3.4, applies to a cone generated by rational vectors in \(\bar P\), including rational isotropic generators. For any \(N>M\) it makes finite the set of \(e\in L\) with \(q(e,e)>-N\) and \(e^\perp\cap T\cap P\ne\varnothing\). Their Lemma 3.2 treats the rational isotropic two-plane case. The intersection must meet \(P\). There can be infinitely many hyperplanes through an isotropic ray which only touch the sector there.

Cut \(T\) by the finite list of hyperplanes with \(-M\le q(e,e)<0\) meeting \(T\cap P\). Denote the closures of the full-dimensional pieces by \(\sigma\). These rational polyhedral cones cover \(T\). Here \(P_+\) is the rational hull of the ambient Lorentz cone; it is distinct from \(A_+\).

Take \(v\in E\), choose \(g\in O^+(q,L)\) and a piece \(\sigma\) with \(v\in g\sigma\). Because \(v\) is ample, interior points of \(g\sigma\) arbitrarily near \(v\) are ample. The whole interior of \(g\sigma\) lies in \(P\): a full-dimensional open subset of \(\bar P\) is contained in \(P\). It meets none of the hyperplanes in (1), since inverse transform by \(g\) preserves the lattice and negative norm bound, and every inverse hyperplane meeting that interior occurs in the finite list. This connected interior avoids \(\partial A\) and meets \(A\), hence lies in \(A\). By taking its closure we obtain the essential inclusion \(g\sigma\subset\bar A\), also for the sector faces at infinity.

Write \(w_1,\ldots,w_s\) for the primitive integral ray generators of \(\sigma\), and \(v=\sum t_i gw_i\), \(t_i\ge0\). If \(t_i>1\), then
\[
 v-gw_i=(1-1/t_i)v+(1/t_i)\sum_{j\ne i}t_jgw_j
\]
is ample as the sum of a positive ample class and a nef class. Also \(v+gw_i\) is ample. These are distinct integral classes on \(X\) with midpoint \(v\), which contradicts vertexhood. Consequently \(v\in gZ_\sigma\) for the compact set \(Z_\sigma=\sum_i[0,1]w_i\). A uniform bound for this pair is
\[
       \max_\sigma\ \max_{z\in Z_\sigma}|F(z)|.
       \tag{2}
\]
There are finitely many compact sets and \(F(gz)=F(z)\). No sign condition on the coefficients of \(F\) in a sector's lattice basis is needed. The isometry \(g\) has only transported a clipped sector and its lattice directions. Vertexhood was tested on \(X\), where both neighboring classes were proved ample. Actual automorphisms enter subsequently, by Proposition 6.1.

Finally any rational nef class \(x\) with \(q(x,x)>0\) has \(x^d>0\), hence is big and numerically effective. For instance, after clearing denominators, fix a general very ample divisor \(H\). Klt vanishing for \(mx+H\) and the Hilbert polynomial give \(h^0(X,mx+H)=m^d x^d/d!+O(m^{d-1})\). Its restriction to \(H\) has \(O(m^{d-1})\) sections, as follows by comparison with a sufficiently large fixed very ample class on \(H\). The restriction sequence yields sections of \(mx\) for large \(m\). Condition 2 of Proposition 6.1 therefore reduces to the isotropic nef rays. This argument supplies no higher-rank movable or model finiteness statement. \(\square\)

## 3. An absolute rank-two criterion without hypothesis (1)

For any nonzero nef real class \(u\) and ample integral \(h\), put
\[
 \nu(u)=\max\{\,j: u^j h^{d-j}>0\,\}.
\]
It is the numerical dimension of a nef class. The positive range is independent of \(h\) by comparing two ample classes with sufficiently large multiples of each other and using nonnegativity of mixed nef intersections.

**Theorem 6.3.** Suppose \(\rho(X)=2\) and \(\bar A\) has an irrational boundary ray. The following are equivalent:

1. \(A_+\) has a rational polyhedral orbit cover under \(\Gamma\).
2. Some irrational boundary ray has \(\nu(u)\le d/2\).

Under either condition \(d=2k\), both boundary rays are conjugate quadratic irrational rays with \(\nu(u)=k\), and
\[
        A^e=\overline{\operatorname{Mov}}(X)\cap\operatorname{Eff}(X)
           =\operatorname{Eff}(X)=A\cup\{0\}.
       \tag{3}
\]
Both actual effective cones have ordinary rational polyhedral domains, including for the exact coefficient group. Every small modification to a projective \(\mathbb Q\)-factorial model is an isomorphism. The unique unmarked weak log canonical model in Li's sense is \(X\). Contraction targets are \(X\) and the point. Thus the full absolute A, B and two C statements hold in this restricted branch. If both boundary rays are rational instead, \(A_+\) is already rational polyhedral and actual A is equivalent to numerical effectivity of those two rays.

*Proof of \(2\Rightarrow1\).* Set \(m=d-\nu(u)\). Expanding \(F(u+th)\) shows that the order of vanishing at \(t=0\) is \(m\). All mixed terms are nonnegative and the coefficient of \(t^m\) is positive. The ample direction is transverse to the boundary ray, so this is the multiplicity \(m\) of the corresponding projective root of the integral binary form \(F\). In a lattice chart write that irrational endpoint as \((\alpha,1)\), scaling the ray and choosing the sign of the chart so denominators are positive. The minimal polynomial of \(\alpha\) over \(\mathbb Q\), of degree \(r\ge2\), divides \(F(t,1)\) with multiplicity \(m\). Thus
\[
                 d\ \ge\ rm\ \ge\ 2m\ \ge\ d.
\]
It follows that \(r=2\), \(d=2m\), and \(F=cQ^m\) for an irreducible rational binary quadratic form \(Q\) with two distinct real zeros. Choose its sign so it is positive on \(A\). Then \(c>0\), and \(A\) is contained in one open positive sector \(P\).

Take convergents \(p_j/q_j\to\alpha\) from the ample side. The consecutive convergents bracket \(\alpha\) and their difference is \(1/(q_jq_{j+1})\). Their sides alternate and \(q_j\to\infty\), so on the chosen side there are infinitely many with \(|p_j/q_j-\alpha|<1/q_j^2\). The corresponding integral classes are ample for all sufficiently large \(j\). Factor \(Q(t,1)\) at its simple zero \(\alpha\) to obtain
\[
 |Q(p_j,q_j)|=q_j^2\,|Q(p_j/q_j,1)|\le C.
\]
Their positive integer values \(F(p_j,q_j)\) are bounded. Theorem 5.6 applied as in Proposition 6.1 forces \(\Gamma\) infinite. This step produces actual symmetries without claiming a preassigned Pell isometry is induced by an automorphism.

Every actual numerical automorphism preserves \(Q\) by the polynomial identity and positivity on \(A\), hence preserves \(P\). The subgroup fixing both ends of \(P\) has index at most two. It contains a nonidentity acting on the two isotropic rays with positive reciprocal factors \(\lambda,\lambda^{-1}\), \(\lambda\ne1\). The two eigendirections are its only projective fixed points. It acts increasingly on the projective interval \(P\) and preserves its subinterval \(A\). Both endpoints of \(A\) are therefore fixed, so they are precisely the endpoints of \(P\). This proves \(A=P\).

For completeness, the projectivized positive cone has coordinate \(s=\tfrac12\log(a/b)\) in positive isotropic coordinates \((a,b)\). The numerical group acts faithfully on this line by translations and reflections. Its translation lengths form a nonzero discrete subgroup \(\ell\mathbb Z\), since bounded lengths bound the diagonal matrices in the fixed real eigenbasis and only finitely many integral matrices occur in a bounded set. For the translation group alone the rays of a rational interior point and its length-\(\ell\) translate span an ordinary rational chamber. If a reflection \(r\) occurs, \(r\) and the length-\(\ell\) translate composed with \(r\) have adjacent fixed axes. Each axis is a rational ray, the \(+1\) eigendirection of a rational involution inside \(P\). The sector between the axes is an ordinary chamber for the full group: in the \(s\)-coordinate its translates are the intervals between consecutive mirrors. In both cases closed-translate/interior separation holds. As the two extremal rays are irrational, \(A_+=A\cup\{0\}\).

*Proof of \(1\Rightarrow2\).* A finite group and a rational polyhedral cover would give a finite union of rational polyhedral cones whose closure is \(\bar A\). This cannot have an irrational extremal ray. Hence \(\Gamma\) is infinite. Its subgroup fixing the two rays of \(\bar A\) again contains a nonidentity, diagonal in those two rays with distinct positive reciprocal eigenvalues \(\lambda,\lambda^{-1}\). Indeed its determinant is positive and integral of absolute value one. Express the invariant homogeneous polynomial \(F\) in the two corresponding eigen-coordinates. A monomial of bidegree \((j,d-j)\) is multiplied by \(\lambda^{2j-d}\); hence a nonzero coefficient requires \(2j=d\). Thus \(F\) is a nonzero multiple of \((ab)^{d/2}\), and the multiplicity at each endpoint is \(d/2\). The intersection expansion above gives \(\nu(u)=d/2\) at both endpoints.

*Actual effectivity and birational claims.* Let \(Q(x,y)\) denote the polarization of \(Q(x)\). For an effective Cartier divisor \(D\) and every ample \(H\), differentiating \(F=cQ^k\) gives
\[
     D\cdot H^{d-1}=c\,Q(H)^{k-1}Q(D,H)\ge0 .
\]
Since \(A=P\), this holds for every \(H\in P\). The closed positive cone is self-dual for the Lorentz pairing, as one sees directly in the two isotropic coordinates. Each effective Cartier class therefore lies in \(\bar P\). A nonzero effective Cartier divisor has positive degree against \(h^{d-1}\), and its integral numerical class cannot lie on an irrational extreme ray. All such classes are in \(P\). Sums with positive real coefficients stay in \(P\), and the converse \(A\subset\operatorname{Eff}(X)\) was established above. This proves (3), using \(\bar A\subset\overline{\operatorname{Mov}}(X)\).

For any small modification to a normal projective \(\mathbb Q\)-factorial \(Y\), take a general very ample effective divisor on \(Y\) and strictly transform it to \(X\). A suitable positive multiple is a nonzero effective Cartier divisor, hence ample by (3). The section rings for matching multiples on the two sides agree by the divisor inequalities on their common codimension-one open sets and normality. Proj recovers both polarized varieties and the original marking as an isomorphism. In particular every pseudo-automorphism is regular and the group used above applies also to B.

If a projective contraction \(X\to Z\) has positive-dimensional target, pulling back a very ample divisor of \(Z\) gives a nonzero rational nef class. It is ample, and thus no fibre can contain a curve. A proper quasi-finite contraction to a normal target is an isomorphism, by its connected/Stein contraction property. For any weak log canonical model \(Y\) of \((X,\Delta)\), Li 2023, Lemma 2.1, applies to \([K_X+\Delta]=0\) and supplies a projective \(\mathbb Q\)-factorial small model \(Y'\) of \(X\) with a birational morphism \(Y'\to Y\). The small model is \(X\) up to the marking and the birational morphism is an isomorphism by the preceding argument. This deals with Li's weak models including targets which initially need not be \(\mathbb Q\)-factorial. Finally a nonidentity ray-preserving element fixes no nonzero vector. As it fixes \([\Delta]\), the irrational branch under (1) or (2) of Theorem 6.3 actually forces \(\Delta=0\). \(\square\)

**The opposite numerical range.** Suppose an irrational nef boundary ray satisfies \(0<m=d-\nu(u)<d/2\). Then for *every* sequence of integral ample vectors \((p,q)\) tending projectively to that ray with \(q\to\infty\), \(F(p,q)\to\infty\). Indeed \(\alpha\) is algebraic and \(F(t,1)\) has a zero of multiplicity \(m\) there. Roth's theorem gives \(|\alpha-p/q|\ge C_\epsilon q^{-2-\epsilon}\) for all rational slopes (adjust the constant for the finitely many exceptions). Therefore on the ample side \(F(p,q)\ge c_\epsilon q^{d-(2+\epsilon)m}\) near \(\alpha\). Choose \(\epsilon>0\) so the exponent is positive. If \(m=0\), divergence near the ray follows directly by continuity of \(F(t,1)\) with positive value there.

There are actual hull vertices approaching any irrational boundary ray of a two-dimensional open cone. Let \(l\) vanish on the ray and be positive on \(A\), and let \(b\) be positive on \(\bar A\setminus\{0\}\). The one-sided convergents above give integral ample \(v\) with \(l(v)\to0\). For \(t>0\), \(l+tb\) has compact sublevels on \(\bar A\). Its minimum on \(A\cap L\) is attained on a finite set. A vertex of the convex hull of the minimizers is a vertex of the entire lattice hull. As \(t\downarrow0\), these minima tend to zero by comparison with each of the fixed near-ray approximants. The selected vertices have \(l(v)\to0\), escape all bounded sets, and tend projectively to the zero ray of \(l\). This proves unbounded vertex volume in the high-numerical-dimension scenario. It does not construct a variety realizing that scenario.

## 4. Two explicit tests on smooth projective pairs

**One fixed variety.** On \(X=\mathbb P^1\times\mathbb P^1\) take \(\Delta\) equal to one half of four distinct fibres of each ruling. The divisor is simple normal crossings with coefficients \(1/2\) and \(K_X+\Delta\sim_{\mathbb Q}0\). Integral ample classes are \((a,b)\) with \(a,b\ge1\). Every \((1,n)\) is primitive and cannot be written as the sum of two *ample integral* classes, yet its square is \(2n\). The hull of all integral ample classes is \([1,\infty)^2\) with unique vertex \((1,1)\). For \(n>1\), the two ample lattice neighbors in the second coordinate witness failure of vertexhood. Thus additive indecomposability in the ample semigroup is an invalid replacement for the vertices in Proposition 6.1.

**Varying the pair at fixed dimension and Picard number.** Let \(X_e=\mathbb F_e\), the Hirzebruch surface with negative section \(S\), fibre \(f\), \(e\ge3\), \(S^2=-e\), \(S\cdot f=1\), \(f^2=0\). Put \(T=S+ef\). The classes \(T,f\) form an integral basis of the Picard lattice. Both are basepoint-free, by the projective bundle description \(\mathbb P_{\mathbb P^1}(\mathcal O\oplus\mathcal O(e))\). Intersecting with \(S,f\) shows that the nef cone is exactly their nonnegative quadrant. Adjunction on \(S\) and \(f\) gives \(K=-2S-(e+2)f\). Two general sections \(T_1,T_2\in |T|\) avoid \(S\) and meet transversely. In the complement of \(S\), the sections may be taken to be graphs of sections of \(\mathcal O(e)\) whose difference has simple zeros. Set
\[
 \Delta_e=(1-2/e)S+\tfrac12(1+2/e)(T_1+T_2).
\]
All coefficients lie strictly between zero and one, and \(K+\Delta_e\sim_{\mathbb Q}0\). The ample lattice hull has sole vertex \(T+f\), with square \(e+2\). This rules out a bound depending only on \((d,\rho)\) even for smooth klt Calabi–Yau pairs with fixed \((2,2)\). A fixed-pair bound remains possible. The surfaces have different intersection data in the ample bases and the boundaries vary.

## 5. Source scopes and next obstruction

- D. Serebrennikov, *Constructibility aspects of the cone conjecture*, arXiv:2604.27303v2, Theorem 5.6, concerns exact-boundary orbits of integral ample classes on a projective klt pair with effective rational boundary and numerically trivial log canonical class. It supplies no uniformity in the volume level. Theorem 5.7 is for big **very movable** line bundles. Remark 5.8 explicitly distinguishes all big movable classes. [Primary text](https://arxiv.org/html/2604.27303v2)
- E. Looijenga, *Discrete automorphism groups of convex cones of finite type*, Proposition–Definition 4.1, Proposition 4.2, Example 4.8, and Application 4.14. E. Markman and K. Yoshioka, arXiv:1402.2049v1, Lemmas 3.2–3.3 and Proposition 3.4, prove the bounded-hyperplane statement for a lattice of signature \((1,\rho-1)\). [Looijenga](https://webspace.science.uu.nl/~looij101/conepaper.pdf) · [Markman–Yoshioka](https://arxiv.org/pdf/1402.2049)
- C. Gachet, H.-Y. Lin, I. Stenger and L. Wang, *The effective cone conjecture for Calabi–Yau pairs*, arXiv:2406.07307v2, §2 and Proposition 4.7. Z. Li, arXiv:2309.04673v1, §2.2 and Lemma 2.1. [Gachet et al.](https://arxiv.org/html/2406.07307v2) · [Li](https://arxiv.org/html/2309.04673v1)
- K. Oguiso, arXiv:1206.1649v3, Theorem 1.2, supplies the rank-two invariant-polynomial necessity for smooth Calabi–Yau manifolds in his sense. V. Lazić and T. Peternell, arXiv:1207.3653v3, treat the infinite birational-image branch for smooth Calabi–Yau manifolds in their sense. The sufficient numerical-dimension test here uses fixed-volume finiteness to obtain the actual infinite image. K. F. Roth, *Rational approximations to algebraic numbers*, Mathematika 2 (1955), pp. 1–2, supplies the lower approximation bound. [Oguiso](https://arxiv.org/html/1206.1649v3) · [Lazić–Peternell](https://arxiv.org/html/1207.3653v3) · [Roth](https://doi.org/10.1112/S0025579300000644)

An unresolved concrete test is to exclude, or exhibit geometrically, a rank-two \(K\)-numerically trivial threefold with an irrational nef ray \(u\) satisfying \(u^3=0\) and \(u^2h>0\). Here \(m=1\), and the lower bound above diverges on the actual vertices approaching the ray. Fixed-volume finiteness cannot rule out its existence. In higher rank neither the top-intersection polynomial nor the nef boundary is controlled in the form required by Theorem 6.2 for all pairs. Rational nef numerical nonvanishing is a separate general obstruction. Relative groups over \(\mathbb C(S)\), the generic covering premise of round 005, arbitrary relative models, and the full A+B+C mission remain open.

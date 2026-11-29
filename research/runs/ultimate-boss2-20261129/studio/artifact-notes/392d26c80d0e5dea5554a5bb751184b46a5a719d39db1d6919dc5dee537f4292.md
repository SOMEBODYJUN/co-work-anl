# Big components of the threshold locus and growth of adjoint sections

**Informed A009, absolute over \(\mathbb C\).** The big-centre statement, its projective-image proof, and the boundary criteria below are by A009. Main independently proposed the arbitrary-dimensional generalization after the curve case and supplied the alternative quantitative recurrence in §4. This combined manuscript credits A009 and Main. The whole-floor extension input uses A008/Main's scoped application of Cao–Păun v1, independently reconstructed in B008, and Gongyo–Matsumura's published Corollary 4.2. The result is conditional on the geometric situation stated here; existence of such a centre for an arbitrary divisor is not asserted.

## 1. One big centre

Let \((X,\Theta)\) be a normal complex projective klt pair with effective rational boundary. Let \(D\ne0\) be a specified effective nef \(\mathbb Q\)-Cartier \(\mathbb Q\)-divisor, and suppose \(K_X+\Theta\sim_{\mathbb Q}aD\) for a rational \(a\ge0\). Put
\[
 k=\nu(D),\qquad c=\operatorname{lct}(X,\Theta;D),\qquad
 T=\operatorname{Nklt}(X,\Theta+cD)_{\mathrm{red}} .
\]
This includes a nef rational klt adjoint with an actual rational effective representative (\(a=1\)), and a rational klt numerical Calabi–Yau pair (\(a=0\), by Gongyo). No Q-factoriality of \(X\) is required.

**Theorem.** Suppose an irreducible component \(Z\) of the reduced scheme \(T\) has dimension \(r\) and \(D|_Z\) is big. Equivalently for this nef restriction, \(D^r[Z]>0\); a point counts with \(r=0\). Then
\[
 \kappa(X,D)\ \ge\ r+1 .
\]
In particular \(r\le k-1\). If \(r=k-1\), then \(D\) is semiample and defines a contraction to a normal projective variety of dimension \(k\) after Stein factorization. In the case \(k=2\), a one-dimensional irreducible component \(Z\) of the threshold locus with \(D\cdot Z>0\) suffices in every dimension. The remaining components can meet \(Z\), have any dimension and carry arbitrary conductor identifications. The hypothesis concerns a maximal component of the whole reduced non-klt locus; a smaller centre contained in another component need not yield sections by zero extension.

## 2. Surjectivity before counting

On a log resolution the threshold is a positive finite rational minimum. Take a projective crepant dlt modification \(p:(Y,S+B)\to(X,\Theta+cD)\) with all exceptional primes of discrepancy \(-1\) and reduced floor \(S\). Put
\[
 L=K_Y+S+B\sim_{\mathbb Q}\lambda p^*D,\qquad \lambda=a+c>0 .
\]
Each floor place has positive order on \(D\), since \(c\,\operatorname{ord}_S(D)\) at that place is its positive original log discrepancy. Here and below the notation applies separately to each prime of \(S\). The reduced image \(p(S)\) equals \(T\): every coefficient-one divisor gives a threshold centre and all non-klt points lie under the non-klt locus of the crepant dlt model, whose support is \(S\). In particular the dominant morphism \(S\to T\) factors scheme-theoretically through the reduced structure because \(S\) is reduced. Pullback of a section of a line on \(T\) is injective; every generic point of \(T\) is dominated by some component of \(S\). Likewise sections nonzero at the generic point of \(Z\) remain so on a dominating component.

Here is the exact analytic input on \(Y\). For rational \(0<\epsilon<c\), \((X,\Theta+\epsilon D)\) is klt with nef adjoint rationally linearly equivalent to \((a+\epsilon)D\). On a smooth resolution its pullback has a semipositive singular metric with zero point Lelong numbers everywhere by Cao–Păun v1 §4 with the fixed ample twist. For clarity, the local theorem takes \(F\) a pseudoeffective Q-Cartier pullback, \(K+B\equiv F+E\) with \(B\) effective rational klt on the resolution, \(E\) effective exceptional, and tests jets of \(mF+\pi^*A\). For a nef klt adjoint the fixed twist \(A=bH,\ b>\dim X\), makes \(m(K_X+\Theta+\epsilon D)+A\) generated downstairs, by normal-source Nadel vanishing (multiplier ideal trivial) and regularity. The minimum jet is zero at all upstairs points. After rational scaling the metric is on the required multiple of \(\lambda p^*D\). This invokes no nonvanishing statement for an arbitrary adjoint. [Cao–Păun, §4](https://arxiv.org/pdf/2611.03225v1) · [Fujino, §3.2](https://www.math.kyoto-u.ac.jp/~fujino/fundamental6.pdf)

Take a projective adapted smooth resolution \(b:U\to Y\) isomorphic over the generic points of all lc strata of the dlt pair. Write
\[
 K_U+S_U+B_U=b^*L+E,\qquad 0\le B_U<1,\quad E\ge0\ \text{exceptional}.
\]
The strictly transformed floor \(S_U\) and the other supports have simple normal crossings as needed, and \(E\) has no floor prime. On \(F=\lambda b^*p^*D\) there is the just-described metric, transferred if necessary by a common smooth model and the zero-Lelong equivalence in Gongyo–Matsumura Lemma 4.5. A semipositive weight on a genuine pullback between smooth modifications descends by bounded-above removable psh extension on the target and equality almost everywhere after pulling back. The effective representative \(F+E\) contains each floor prime, \(E+B_U\) is SNC, and the metric on \(F\) has zero point Lelong numbers at all points of \(S_U\). Thus for each sufficiently divisible \(m\ge2\), Corollary 4.2 extends \((b|_{S_U})^*u\cdot s_{mE}\) for any \(u\in H^0(S,mL|_S)\). In the ambient space \(b_*\mathcal O_U(mE)=\mathcal O_Y\) by normality and exceptionality, so the extended section descends after cancellation. On the floor the pullback-and-multiply map is injective at all component generic points and \(S\) is reduced. Its restriction downstairs is \(u\). Consequently
\[
 H^0(Y,mL)\ \longrightarrow\ H^0(S,mL|_S)
 \quad\text{is surjective for all sufficiently divisible }m .
 \tag{1}
\]
The argument uses ambient multiplier ideals. It neither restricts a psh weight to the floor nor presupposes a section on the floor. Applying their general Theorem 5.1 would require additional abundance premises. [Gongyo–Matsumura, Theorem 4.1, Corollary 4.2, Lemma 4.5 and Claim 5.2](https://numdam.org/item/10.24033/asens.2325.pdf) · [Fujino, Theorem 10.4](https://www.math.kyoto-u.ac.jp/~fujino/2011-47-03-03.pdf)

## 3. Sections on a possibly singular centre

Let \(T'\) be the reduced union of the other components, and \(J\subset\mathcal O_Z\) the ideal of the actual scheme-theoretic intersection \(Z\times_T T'\), with \(J=\mathcal O_Z\) if there are no other components. This ideal is generically the unit ideal on integral \(Z\). The elementary exact sequence for the union cut out by the intersection of its two ideals identifies sections of \(J\otimes M|_Z\) with the sections of a line bundle \(M\) on \(T\) supported on \(Z\) by zero extension. Locally the ring of the union is the fibre product of the two component-union rings over the quotient by the **sum** of the ideals. No reduction of the intersection is used.

Choose a divisible integer \(q\ge2\) for which (1) applies at all positive multiples and
\[
 \mathcal M=\mathcal O_X(q\lambda D),\qquad qL\sim p^*(q\lambda D).
\]
Fix these identifications compatibly with tensor powers. The restriction \(\mathcal M_Z\) is big. For \(r>0\), choose a very ample line \(H_Z\) on integral \(Z\), and \(b\gg0\) such that \(J(bH_Z)\) has a nonzero section. Global generation after Serre twisting gives this since \(J\) has rank one. By bigness choose \(l>0\) with \(\mathcal M_Z^l(-(b+1)H_Z)\) having a nonzero section. This is the usual Kodaira lemma for an integral projective variety, applicable to nonnormal \(Z\); alternatively, twist its multiples by the fixed hyperplane divisor and use the lower-order section growth on that divisor. Their product is a nonzero section
\[
 \eta\in H^0(Z,J\otimes\mathcal M_Z^l(-H_Z)).
\]
Multiplication by \(\eta\) takes all sections of \(H_Z\) into \(H^0(Z,J\otimes\mathcal M_Z^l)\). On the dense open where \(\eta\) is nonzero their ratios give the very ample embedding of \(Z\). For \(r=0\), \(Z\) is an isolated reduced point of \(T\), and its unit is enough. Equivalence between bigness and positive top self-intersection for a nef line follows from the nef volume formula on a projective integral variety (or after finite normalization, which preserves top intersections and bigness). [Lazarsfeld–Mustaţă, §2 on volumes of graded linear series](https://arxiv.org/pdf/0805.4559)

Extend these sections by zero to \(T\), pull back to \(S\), and lift them through (1). Their restrictions to a floor prime \(P\) dominating \(Z\) have rational image of dimension \(r\). At the same degree the canonical section \(s_D\) of the effective divisor \(lq\lambda p^*D\) vanishes on all of \(S\). Adjoin \(s_D\) to the lifted system. On \(P\) its new projective coordinate vanishes, while its restriction on \(Y\) is a nonzero section. Thus the irreducible closure of the global rational image is not contained in this coordinate hyperplane and contains an \(r\)-dimensional image in that hyperplane. Its dimension is at least \(r+1\). This proves the stated lower bound after \(p_*\mathcal O_Y=\mathcal O_X\). A related restricted-ratios argument appears in the distinct setting of Cao–Păun §5, Corollary 5.7, where the whole reduced boundary has a semiample restriction, there is a signed representative on that boundary, and a rational boundary decrease is pseudoeffective. The present test uses a big maximal component and an effective representative; it does not assume whole-boundary semiampleness. [Cao–Păun, §5](https://arxiv.org/pdf/2611.03225v1)

For a nef rational divisor the inequality \(\kappa\le\nu\) now yields \(r+1\le k\). If equality holds, the klt pair \((X,\Theta+\epsilon D)\) has a nef and abundant adjoint, since that adjoint is Q-linearly equivalent to a positive rational multiple of \(D\). With no lc centres to test it is log abundant. Fujino–Gongyo Theorem 4.2 gives semiampleness. A generated multiple has image of dimension \(k\) and its Stein factorization has connected fibres and normal projective target. [Fujino–Gongyo, Definition 4.1 and Theorem 4.2](https://www.math.kyoto-u.ac.jp/~fujino/fg-comp-final.pdf)

## 4. Quantitative proof by multiplication, due to Main

For every \(j\ge1\), the powers \(\eta^j\) in §3 multiply \(H^0(Z,jH_Z)\) injectively into \(H^0(Z,J\otimes\mathcal M_Z^{lj})\), using \(J^j\subseteq J\). For \(r=0\) the image has dimension one. Otherwise the Hilbert polynomial of the very ample line gives a lower bound \(b j^r\), \(b>0\), for all large \(j\). Injection under zero extension and pullback, followed by (1), makes this a lower bound on the rank of ambient restriction in each degree \(j\) of the Veronese line \(\mathcal A=\mathcal O_Y(lqL)\).

The canonical section \(s_D\in H^0(Y,\mathcal A)\) vanishes identically as a section on the **reduced** \(S\), since its divisor contains every floor component with positive integral order. On the integral ambient variety multiplication by \(s_D\) injects \(H^0(Y,\mathcal A^{j-1})\) into the kernel of restriction in degree \(j\). Thus, for \(h_j=h^0(Y,\mathcal A^j)\),
\[
 h_j\ \ge\ h_{j-1}+b j^r \quad(j\gg0).
\]
Summing gives \(h_j\ge b'j^{r+1}\) for all sufficiently large \(j\), for some \(b'>0\). Every index of this single progression is covered. This yields the same Kodaira lower bound and will also bound actual section spaces for specified positive real divisors.

## 5. An alternative criterion using normalized floor components

There is a second route when \(k=2\), even if every maximal component of \(T\) has dimension greater than one. On the dlt model every prime \(P\subset S\) satisfies \(\nu(p^*D|_P)\le1\). For \(n\ge3\), expand
\[
 0=(p^*D)^3 H^{n-3}
   =\sum_Q\operatorname{mult}_Q(p^*D)\,(p^*D)^2 QH^{n-3}
\]
for ample \(H\) on \(Y\), using birational invariance of nef numerical dimension. Each term on a normalized supporting prime is nonnegative. Every floor prime is among them. For \(n=2\) a floor prime is already a curve. This upper bound allows zero on the entire floor.

Let \(S^0\) be **one connected component** of \(S\), with adjoint \(L|_{S^0}=K_{S^0}+\Theta_{S^0}\) by dlt adjunction. This is a projective slc pair. Suppose the adjoint on every normalization component \((P,\Theta_P)\) of \(S^0\) is semiample, and on at least one such \(P\) it has numerical dimension one. Fujino–Gongyo Theorem 4.3 gives semiampleness of the actual slc adjoint on \(S^0\), including its conductor. Its generated system has dimension-one image on that \(P\). Sections extend by zero across the other open-and-closed components of \(S\). Formula (1) and the added vanishing section give \(\kappa(D)\ge2\) by the hyperplane argument above, hence semiampleness. [Fujino–Gongyo, Theorem 4.3](https://www.math.kyoto-u.ac.jp/~fujino/fg-comp-final.pdf)

Here are explicitly payable component hypotheses. When \(\nu(L|_P)=0\), Gongyo's projective lc numerical-zero theorem gives Q-linear triviality. When \(\nu(L|_P)=1\) and \((P,\Theta_P)\) is klt, one actual nonzero plurisection of its adjoint suffices by the effective numerical-one result. For a dlt normalized component of numerical dimension one with nonempty floor, it also suffices to find a rational effective \(G_P\sim_{\mathbb Q}K_P+\Theta_P\) with
\[
 \operatorname{Supp}\lfloor\Theta_P\rfloor
 \ \subseteq\ \operatorname{Supp}G_P
 \ \subseteq\ \operatorname{Supp}\Theta_P.
\]
For small positive rational \(\delta\), \(\Theta_P-\delta G_P\) is still effective. Every formerly zero-discrepancy place has centre in the dlt floor and hence positive order on this effective Q-Cartier \(G_P\); other discrepancies cannot decrease. Thus the lowered pair is klt, with nef effective-up-to-Q-linear-equivalence adjoint \((1-\delta)(K_P+\Theta_P)\). Apply the same numerical-one result. These are conditions on the **actual boundary lines**. The ambient defining section vanishes on \(P\) and cannot on its own furnish \(G_P\). [Gongyo, Theorem 1.2](https://www.ms.u-tokyo.ac.jp/~gongyo/papers/abundance_sub6.pdf) · [Cao–Păun metric and effective numerical-one application](cao_paun_jet_audit_and_effective_numerical_one_r008.md)

A single semiample component of numerical dimension one can suffice when its conductor with the remaining floor is vertical for its curve morphism. More precisely let \(P\) be that component and \(g:P\to C\) its semiample connected-fibre morphism. If the support of \(P\cap(S-P)\) maps to a finite set, powers of the ideal of those points pull back into the ideal of the actual intersection on \(P\), by Noetherianity and the radical containment. Sections of large multiples of the ample line on \(C\) vanishing to those fixed orders still give a nonconstant map. They extend by zero on the other floor components. This proves the same conclusion by (1), with no hypothesis on their adjoints.

The examples in the companion manuscript exhibit a unique floor with identically trivial restriction despite \(k\ge2\), and a crossing floor on which every single-component section vanishing along the conductor is zero. Thus neither of the required positivity or component nonvanishing premises has been derived for arbitrary thresholds. These results give neither the finite-orbit assertion nor the ordinary domains or unmarked finiteness in the original absolute and relative problem.

# Exceptional surfaces, the first flop, and the section rings of the cubic model (version 2)

Boss1, MKC-ULTIMATE, informed-b. The original author is /root/mkc_flop_r6 (round 006). The author of the Type II correction is /root/mkc_cubic_repair_r8 (round 008). This revised conventional proof is submitted for nonauthor review. All assertions concern the consequences of a hypothetical smooth projective complex threefold \(X\) with
\[
 K_X\equiv0,\quad N^1(X)_{\mathbb Z}=\mathbb ZH\oplus\mathbb ZB,\quad
 \operatorname{Amp}(X)=\{xH+yB:x>\sqrt2\,y>0\},\quad
 D^3=6x^3-12xy^2,\quad c_2(X)D=12x.
\]
The lattice is that of Cartier classes modulo numerical equivalence. No effective or movable cone is prescribed. Write \(P=\overline{\operatorname{Eff}}(X)\), \(M=\overline{\operatorname{Mov}}(X)\), \(u=(\sqrt2,1)\), and \(a=(\sqrt2,-1)\). These two closed cones and the volume function are identified on small modifications by strict transform. The form \(D^3\) and the functional \(c_2D\) are always evaluated on a named model.

**Results.** If the contraction defined by the big nef ray \(H\) is small, write \(Y\) for its flop and \(N\) for the integral cubic correction in §2. Then \(1\le N\le6\), and every contributing degree against \(B\) equals one. At \(N=6\), the other nef ray of \(Y\) is necessarily \(\mathbb R_{\ge0}(H-B)\). It is numerically non-effective, \(c_3(Y)=0\), and \(h^{1,1}(Y)=h^{2,1}(Y)=2\). There are exactly two projective marked smooth ample chambers in this case. At \(1\le N\le5\), the first flopped model still has a further big wall. Any infinite succession of small walls has to satisfy the two convergent moment conditions in §6. These statements concern the entire remaining side of the movable cone, including a possible sequence of unbounded length.

Independent of the type of the contraction, \(X\) has finite fundamental group, \(K_X\sim0\), \(H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0\), and its actual numerical pseudo-automorphism image has order at most two. No integral big and nef polarization on \(X\) has a positively graded complete-intersection section ring. If \(H\) contracts a divisor, its base curve has genus one and its exceptional divisor has class \(-mB\) with \(m\) equal to one or two. The existence of \(X\) remains open.

## 1. The cover and the two actual groups

The real first Chern class of \(X\) vanishes. For a numerically trivial line bundle on a smooth projective complex variety, a positive power belongs to \(\mathrm{Pic}^0\), and hence the real cohomology class vanishes. Beauville's decomposition theorem in dimension three gives the following possibilities after a finite étale cover: an abelian threefold, the product of an elliptic curve with a K3 surface, or a simply connected threefold with trivial canonical bundle and vanishing intermediate holomorphic forms. [Beauville, *Variétés kählériennes dont la première classe de Chern est nulle*, Theorem 2](https://math.univ-cotedazur.fr/u/beauvill/pubs/jdg.pdf)

An abelian cover would force \(c_2(X)H=0\) by the projection formula. In the product case take the finite étale Galois closure of \(E\times S\to X\), where \(S\) is K3. It is another product \(E'\times S\): the connected finite topological covers of \(E\times S\) come from the elliptic factor since \(S\) is simply connected, and the induced product description is holomorphic. The Albanese projection to \(E'\) is equivariant under all deck transformations, up to automorphisms of \(E'\). The norm of the pullback of an ample line bundle on \(E'\) descends to \(X\). Its pullback to the cover is the tensor product of the deck translates, hence numerically a positive multiple of the elliptic projection class. Nefness, nontriviality, and vanishing cube descend along the finite map. On \(X\), every nonzero rational nef class has positive cube, since the unique nonbig nef ray is irrational. This excludes the product case.

The remaining cover is the finite simply connected universal cover. Trace injects \(H^i(X,\mathcal O_X)\) into the corresponding cohomology of that cover, so these groups vanish for \(i=1,2\). Riemann–Roch gives \(\chi(\mathcal O_X)=0\), hence \(h^0(K_X)=1\) by Serre duality. The resulting effective canonical divisor has zero intersection with an ample square, so it is zero and \(K_X\sim0\). Smooth projective flops preserve the canonical trivialization and \(H^i(\mathcal O)\). They preserve the fundamental group as well: their common isomorphism locus has complement of complex codimension at least two on each smooth side, and removing such a complement induces an isomorphism on the topological fundamental group by general position for loops and homotopies (use a finite smooth stratification). Thus any smooth flop model here also has a finite simply connected Calabi–Yau cover. These arguments impose no assumption on its Picard number.

The earlier frozen geometric Theorem A puts \(u\) on the boundary of \(P\) and \(a\) in its interior. Further, \(H^2\cdot(x,y)=6x\) is nonnegative on \(P\). Every actual pseudo-automorphism preserves the pointed planar cone \(P\). The kernel of its permutation of the two extremal rays contains only the identity in the numerical lattice group. Indeed an element of this kernel has positive eigenvalues on the two rays with determinant one. Unless it is the identity those eigenvalues are distinct. A rational matrix fixing the line of \(u\) fixes its quadratic conjugate line as well. Its two eigenlines would be the line of \(u\) and the line of \(a\). The ray through \(a\) is big and the opposite ray has \(x<0\), so neither can be the second extremal ray. This proves \(|\Gamma_{\rm PsAut}|\le2\). The actual automorphism image is trivial: it fixes the rational nef ray through \(H\) and the irrational one through \(u\), and it must fix the primitive \(H\); determinant one on the two positively oriented rays then fixes both. In particular a nontrivial Pell power cannot act as a pseudo-automorphism. [Frozen geometric Theorem A](flop_cubic_obstruction_v1.md) · [Nonauthor review](review_flop_r4.md)

Both effective targets have closures containing the irrational edge \(u\) as an extremal ray. Indeed the closures are respectively \(\operatorname{Nef}(X)\) and \(M\), and \(\operatorname{Nef}(X)\subset M\subset P\). Finite groups cannot cover either target by translates of a rational polyhedral cone: the closure of such a finite union, when convex, is rational polyhedral. Thus an actual realization would fail both absolute domain assertions. The conditional implication supplies no such variety.

## 2. Bounds for a prime divisor on a smooth Calabi–Yau threefold

Let \(Z\) be a smooth projective threefold with \(K_Z\sim0\) and \(H^1(\mathcal O_Z)=H^2(\mathcal O_Z)=0\). For a prime divisor \(T\) on \(Z\),
\[
               c_2(Z)T\ge-6,\qquad
               T_Z^3\le9\quad\text{if }T\text{ is nonbig}.                 \tag{1}
\]
Here and below nonbig for a prime refers to its divisor volume.

Run \(T\)-directed flops until the transform is nef or is contracted by an extremal divisorial contraction. Termination is for this fixed effective Cartier divisor and requires no termination result for an arbitrary series of different directions. The initial hypotheses of Kollár's result apply to a smooth threefold with \(K_Z|_T\equiv0\). At a small extremal step take the projective threefold flop relative to the projective contraction, so the next model is smooth projective and the strict transform remains prime. In a log MMP interpretation one uses \((Z,\epsilon T)\) for small positive rational \(\epsilon\). Every negative contracted curve lies in \(T\), so a divisorial step contracts \(T\) itself. A fibre-type step is impossible since general fibres would be covered by negative curves outside \(T\). [Kollár, *Flops*, Theorem 3.5 and Corollaries 4.11 and 6.3](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/935429C246CD9BA763F639D42166A39D/S0027763000001240a.pdf/flops.pdf) · [Kawamata, *On the cone of divisors of Calabi–Yau fiber spaces*, §2](https://arxiv.org/pdf/alg-geom/9701006) · [Review of projective smooth flops](review_flop_r4.md)

On a \(T\)-negative flop the cubic of \(T\) increases and its Chern pairing decreases. More explicitly each positive local count contributes \(k^3\) to the new minus old cubic and \(-2k\) to the new minus old Chern pairing, with \(k\) the absolute value of the negative intersection of \(T\) with the corresponding deformed curve. The formulas depend only on the local geometry at the flopping curves. Bigness is invariant because all corresponding integral section spaces agree. If the final transform is nef, its Chern pairing is nonnegative by Miyaoka and its cube, when nonbig, is zero. [Wilson, *Flops, Type III contractions and Gromov–Witten invariants*, Proposition 2.1, (2.1.1)–(2.1.2)](https://arxiv.org/pdf/alg-geom/9707008) · [Wilson, *Boundedness questions for Calabi–Yau threefolds*, argument of Proposition 1.1 and Remark 1.2](https://arxiv.org/pdf/1706.01268)

For the divisorial alternative denote its exceptional prime on the final smooth model \(Z'\) by \(T'\). The divisor exact sequence, threefold Riemann–Roch and adjunction give
\[
       c_2(Z')T'=12\chi(\mathcal O_{T'})-2(T')^3,\qquad
       (T')^3=K_{T'}^2.                                                     \tag{2}
\]
We verify the two classification inputs, including nonnormal surfaces.

* **Primitive contraction to a point.** Write \(\pi:Z'\to V\) for the \(T'\)-negative projective extremal contraction with normal target, and \(p=\pi(T')\). The relative cone of curves is its single contracted ray. The Cartier divisor \(-T'\) is positive on that ray and is \(\pi\)-ample by the relative Kleiman criterion. The divisor \(0\) is \(\pi\)-nef and \(\pi\)-big. Indeed the generic fibre of this birational morphism is a point. Equivalently, \(0=(-T')+T'\) is the sum of a \(\pi\)-ample divisor and an effective divisor. Apply relative Kawamata–Viehweg vanishing on the smooth \(Z'\) with empty boundary, using \(K_{Z'}\sim0\). For \(D=0\) and for \(D=-T'\), the divisor \(D-K_{Z'}\) is \(\pi\)-nef and \(\pi\)-big. Thus \(R^i\pi_*\mathcal O_{Z'}(D)=0\) for \(i>0\). [Murayama, *Relative vanishing theorems for \(\mathbf Q\)-schemes*, Theorem A(i) and Definition 2.5(iv)](https://arxiv.org/pdf/2101.10397)

  Let \(j:T'\hookrightarrow Z'\) be the Cartier divisor inclusion. The sequence \(0\to\mathcal O_{Z'}(-T')\to\mathcal O_{Z'}\to j_*\mathcal O_{T'}\to0\) now gives \(R^i\pi_*j_*\mathcal O_{T'}=0\) for \(i>0\). Since the proper integral \(T'\) maps to \(p\), \(\pi j\) factors through the reduced point \(\operatorname{Spec}\mathbb C\). These higher direct images are exactly the skyscraper sheaves of \(H^i(T',\mathcal O_{T'})\) at \(p\). Proper integrality gives \(H^0(T',\mathcal O_{T'})=\mathbb C\), hence \(\chi(\mathcal O_{T'})=1\). This computation applies to singular and nonnormal \(T'\).

  By Cartier adjunction \(-K_{T'}=(-T')|_{T'}\) is ample, so \(d=K_{T'}^2=(T')^3\) is a positive integer. Degrees \(1,2,3\) already satisfy \(d\le9\). Elliptic cones occur in all three degrees, including the degree-one and degree-two cases in Kapustka's realization theorem. Wilson treats the weighted local models in those degrees. For \(d>3\), Wilson's §2 identifies the contraction as the ordinary blowup of \(p\) and Lemma 2.3 gives either a normal del Pezzo of degree at most nine or a nonnormal del Pezzo of degree seven. To check the hypotheses of that lemma, the map is an isomorphism off \(p\), and a nowhere vanishing canonical form on \(Z'\) determines the zero canonical Weil divisor on the normal \(V\). It is Cartier and pulls back to \(K_{Z'}=0\). The vanishing of \(R^i\pi_*\mathcal O_{Z'}\) makes this isolated singularity rational, hence Cohen–Macaulay, so it is Gorenstein and the resolution is crepant. This proves \(d\le9\) for every point-contracted exceptional prime. Substitution into (2) yields \(c_2(Z')T'=12-2d\ge-6\). [Wilson, *Symplectic deformations of Calabi–Yau threefolds*, §2, especially Lemma 2.3](https://arxiv.org/pdf/alg-geom/9707007) · [Kapustka, *Primitive contractions of Calabi–Yau threefolds II*, discussion before Theorem 2.5 and Theorem 2.5](https://arxiv.org/pdf/0707.2488) · [Gross, *Deforming Calabi–Yau threefolds*, Theorem 5.2 for the non-hypersurface case](https://arxiv.org/pdf/alg-geom/9506022)

* A primitive contraction to a curve restricts to a conic bundle \(T'\to C\) over a smooth curve of genus \(g\). Every fibre is a plane conic with \(h^0(\mathcal O)=1,\ h^1(\mathcal O)=0\), also for line pairs and double lines, by the plane conic sequence. Flatness and base change therefore give \(\chi(\mathcal O_{T'})=1-g\). For a generically smooth conic, Wilson's Lemma 3.2 gives \(K_{T'}^2=8(1-g)-\sum a_j(j+1)-\sum b_k k\) with nonnegative counts. If the general conic consists of two lines, Wilson's reduction at the beginning of §3 deforms the exceptional surface to the generically smooth conic case outside two exceptions. The cube is preserved in that family. The arithmetic genus of the base also agrees, by constancy of the Euler characteristic of the flat family of exceptional divisors and the fibre computation just given. The rational-base exception has degree seven. In the elliptic-base exception every fibre is a pair of distinct lines. This is the elliptic quasi-ruled case. Its reflection is an isomorphism between very general smooth fibres under parallel transport and sends \([T']\) to \(-[T']\). It preserves the cubic, giving \((T')^3=0\). This uses the small Wilson Weyl group only on the deformation family. In all cases \( (T')^3\le8(1-g)\le8\), and (2) yields \(c_2(Z')T'\ge-4(1-g)\ge-4\). [Gross, *Primitive Calabi–Yau threefolds*, Theorem 1.1 and Proposition 1.2](https://arxiv.org/pdf/alg-geom/9512002) · [Wilson, *Flops, Type III contractions and Gromov–Witten invariants*, start of §3 and Lemma 3.2](https://arxiv.org/pdf/alg-geom/9707008) · [Lutz, *The Morrison Cone Conjecture under Deformation*, reflection formula, §4.5 and Propositions 5.6 and 5.9](https://arxiv.org/pdf/2410.05949)

Together with the directions of change under the flops these inequalities prove (1) on the original \(Z\), including for a nonnormal strict transform. Its structure-sheaf Euler characteristic need not equal that of \(T'\).

For the small contraction of \(H\) in this problem we write, on \(Y\),
\[
 F_Y(x,y)=6x^3-12xy^2-Ny^3,\qquad c_2(Y)(x,y)=12x+2\mu y,\qquad
 (N,\mu)=\sum_{j\ge1}n_j(j^3,j).
\]
The \(n_j\) are finitely supported nonnegative integers recording degrees against the actual \(B\) in the local deformation. The prior strictness argument gives \(N>0\). The groupings do not require a curve of degree one. Every correction at an ensuing projective small wall has the same strictly positive sign and the corresponding Wilson form in its own oriented wall covector. [Frozen proof, §§3–4](flop_cubic_obstruction_v1.md)

## 3. Exclusion of every first correction at least seven

The fixed model \(Y\) controls all possible subsequent movable chambers. In the half-plane \(y<0\), write a direction as \(v(r)=(r,-1)\). Since \(H^2D\ge0\) throughout \(P\) on the original \(X\), the relevant values satisfy \(r\ge0\). For \(N\ge7\),
\[
 f_N(r)=F_Y(v(r))=6r^3-12r+N\ \ge\ N-8\sqrt{2/3}>0.                        \tag{3}
\]

Use two established volume facts from the frozen proof. On any smooth flop model \(Z\), \(\operatorname{vol}(D)\ge D_Z^3\) on its entire closed movable cone. A prime \(E\) with \(E_Z^3>0\) and \(A E_Z^2>0\) for some ample \(A\) is big. The second statement follows by restricting to a general surface in a very ample system, where the restriction of the prime is an integral curve of positive square, then applying surface vanishing to lift the cubic lower bound. In rank two a nonmovable boundary ray of \(P\) carries a prime divisor. To see the last point, slice the pointed cone by a strictly positive ample-square functional. Every prime in the interior is big and has a movable multiple. If an endpoint carries no prime, all prime points lie in the closed movable segment or at the other endpoint. Their closed convex hull can reach the missing endpoint only when the movable segment reaches it. [Frozen proof, §2](flop_cubic_obstruction_v1.md)

The endpoint of \(P\) opposite \(u\) has \(y<0\), since \(H\) is big. Equation (3) makes every nonzero point of \(M\) on that side big, so this pseudoeffective endpoint is outside \(M\). The two endpoints, movable and pseudoeffective, are therefore distinct on that side. One consequence at this stage is that the closed sector of \(M\) from \(H\) to its negative-\(y\) endpoint lies in \(\operatorname{Big}\cup\{0\}\), so there are only finitely many marked nef chambers meeting that sector by Kawamata's Theorem 2.6. The big terminal movable wall is rational and divisorial: on a model where it is nef its contraction is birational, and a small contraction would produce another ample chamber beyond it. [Kawamata, Theorem 2.6 and Corollary 2.7](https://arxiv.org/pdf/alg-geom/9701006)

Let \(E=xH-yB\) be an actual nonbig prime on the *pseudoeffective* endpoint, on \(Y\) and by strict transform on \(X\). Here \(y\) is a positive integer. Smallness of the initial contraction gives \(x\ge1\): \(6x=H^2E\), and any prime on \(X\) has a two-dimensional image under that contraction, on which an ample square has strictly positive degree. Its first-flop cube is positive by (3). If \(H E^2=6x^2-4y^2>0\) on \(Y\), the same strict inequality would hold for an ample perturbation of \(H\) there. The prime criterion would make \(E\) big. Hence \(x/y\le\sqrt{2/3}\), in particular \(y\ge2\).

For \(y\ge3\), (3) gives
\[
 E_Y^3\ge 27(7-8\sqrt{2/3})>9
\]
since \(\sqrt{2/3}<5/6\). For \(y=2\) we have \(x=1\) and \(E_Y^3=8N-42\ge14\). Both contradict the bound (1) applied to that actual nonbig prime on \(Y\). Consequently every first correction at least seven is excluded, regardless of the nature or length of any proposed sequence of subsequent flops. The Wilson formula now also implies \(\mu=N\): any term with \(j\ge2\) contributes at least eight to the cube.

## 4. Six forces the rational nef endpoint

Suppose \(N=6\). Now \(c_2(Y)(x,y)=12(x+y)\); it takes values in \(12\mathbb Z\) on integral divisors. By (1) it is nonnegative on **every** prime of \(Y\) and consequently on all of \(P\). Put \(L=H-B=v(1)\). For \(r>1\),
\[
 f_6(r)=6(r-1)(r^2+r-1)>0,\qquad H\,v(r)^2=6r^2-4>0 .
\]
Every such \(v(r)\) is big. Otherwise, proceeding in directions from the big \(H\), the first pseudoeffective boundary would occur at some \(r>1\). If movable, its positive cube contradicts zero volume. If nonmovable, its prime has positive cube and positive square against an ample perturbation of \(H\), giving the same contradiction. Thus \(L\in P\) by closure. Its Chern pairing is zero and \(c_2(Y)H>0\), so the supporting half-space just proved puts it on the boundary, with volume zero.

Write \(W=v(s)\) for the other edge of \(\operatorname{Nef}(Y)\). Nefness implies membership in the Chern half-space, hence \(s\ge1\). Suppose \(s>1\). Then \(W\) is big and its ray is rational and semiample. If it defines a divisorial contraction, a contracted prime \(T\) satisfies \(W^2T=0\), with \(W^2\) nonnegative on \(P\), so \(T\) generates a pseudoeffective endpoint. The endpoint \(u\) is irrational, hence such a prime must be proportional to \(L\). But with \(t=s-1>0\), \(W=L+tH\) and
\[
 L^3=0,\qquad L^2H=2,\qquad LH^2=6,\qquad W^2L=4t+6t^2>0 .
\]
This rules out a divisorial contraction.

At a small contraction flop across \(W\) to \(Y'\). Its oriented covector is negative on \(L\), so \(L_{Y'}^3>L_Y^3=0\). Terms containing \(W\) agree on the two models, hence \(W L_{Y'}^2=2t>0\). If \(L\) belongs to \(M\), the movable-volume inequality on \(Y'\) contradicts \(\operatorname{vol}(L)=0\). If it does not, its ray carries a prime on \(Y'\); that prime has positive cube and positive square against an ample perturbation of the nef \(W\), which again contradicts zero volume. This rules out the small contraction. A big nef wall has a nontrivial birational contraction, so \(s=1\), as claimed.

We now have \(P=M=\operatorname{cone}(u,L)\). Indeed the two marked nef sectors \(\operatorname{cone}(u,H)\) and \(\operatorname{cone}(H,L)\) already cover \(P\). Their interiors give distinct ample chambers, and a further projective smooth small modification would have an open ample chamber meeting one of the two interiors. A rational point of that intersection has proportional ample line bundles on both models after strict transform, and the common section ring recovers both models by relative Proj over the point. Thus the chambers are the same as marked models (one may take the common actual divisor, since ampleness depends only on the numerical class). The two displayed models are also nonisomorphic as unmarked varieties. An isomorphism composed with the marking would induce a numerical pseudo-automorphism carrying one ample chamber to the other. Their common pseudoeffective cone has one rational and one irrational endpoint, so the kernel argument of §1 makes its actual numerical group trivial.

The reviewed non-effectivity result now applies with the hypotheses guaranteed by §1. If \(L\) were semiample it would define a surface-base \(c_2\)-contraction, since \(L^2H=2\) and \(c_2(Y)L=0\). Oguiso–Sakurai's classified cases either contradict \(\rho=2\) or \(c_2H=12\), or give two independent rational effective nonbig directions and contradict the irrational endpoint \(u\). If the ray carried an effective real class, it would carry an integral prime by extremality and a multiple would be linearly equivalent to a multiple of \(L\), since \(\mathrm{Pic}^0(Y)=0\). Threefold abundance for a small effective multiple would then give semiampleness. Thus this forced nef \(L\) has no nonzero effective numerical multiple. [Frozen proof, §6](flop_cubic_obstruction_v1.md) · [Nonauthor classification audit](review_flop_r4.md) · [Oguiso–Sakurai, §§3.4–3.7](https://arxiv.org/pdf/math/9909175)

## 5. The canonical-cover argument at six

Here \(L^2(xH+yB)=2(x+y)\) on \(Y\). A prime divisor \(S\) with \(L^2S=0\) would lie on \(\mathbb R_{\ge0} L\), contradicting §4. Thus \(L^2 S>0\) for every prime divisor. Let \(\pi:\widetilde Y\to Y\) be the finite simply connected cover in §1, of degree \(d\), and set \(\widetilde L=\pi^*L\). Its numerical dimension is two. For every prime surface \(\widetilde S\) upstairs,
\[
 \widetilde L^2\widetilde S
 =\deg\bigl(\widetilde S\to\pi(\widetilde S)\bigr)L^2\pi(\widetilde S)>0 .
\]
Consequently there are no prime divisors upstairs on which \(\widetilde L\) restricts numerically trivially.

Liu–Svaldi's published Theorem 1.3 states that a nef Cartier divisor of numerical dimension two on a simply connected Calabi–Yau threefold is semiample if one-half of its third Chern number differs from \(r-\sum_{j=1}^{r}g_j\), using all prime divisors on which the divisor is numerically trivial and the irregularities of their resolutions. The cover meets their Calabi–Yau definition, and here \(r=0\), independent of its Picard rank. If \(c_3(Y)\ne0\), then \(c_3(\widetilde Y)=d\,c_3(Y)\ne0\), so \(\widetilde L\) is semiample. A globally generated positive power descends to semiampleness of \(L\): at each point downstairs choose a section nonvanishing on its entire finite fibre, and multiply its deck translates to obtain a section of the same fixed norm power downstairs. This contradicts §4. Hence \(c_3(Y)=0\) even for nontrivial finite fundamental group. Its Hodge numbers satisfy \(h^{1,1}=2\) by the exponential sequence and \(H^2(\mathcal O_Y)=0\), and \(c_3=2(h^{1,1}-h^{2,1})\) gives \(h^{2,1}=2\). [Liu–Svaldi, *Rational curves and strictly nef divisors on Calabi–Yau threefolds*, definition in §1 and Theorem 1.3](https://ems.press/content/serial-article-files/26684)

## 6. Restrictions on an arbitrarily long chain when \(1\le N\le5\)

Suppose that there are infinitely many successive distinct small walls on the negative-\(y\) side, indexed *after* \(H\) by \(w_i=(p_i,-q_i)\), with coprime integers \(p_i,q_i>0\). If a wall with \(r=0\) were reached no such continuation would be possible. The slopes \(p_i/q_i\) strictly decrease to some \(s\ge0\). The first flopped cubic vanishes at a largest positive root \(r_N\in(1,\sqrt2)\); the previously checked exterior RR certificates rule out \(r_N\) as the second nef ray. In particular \(p_1/q_1>r_N\). [Frozen proof, §§4–5 and exact witnesses](flop_cubic_obstruction_v1.md)

At the \(i\)-th wall the intersection with a deformed flopping curve is a positive integral multiple of the primitive covector \(q_i x+p_i y\), since it vanishes on \(w_i\) and is positive on the chamber being left. Write \(a_{ij}\) for the corresponding finite nonnegative integer counts, \(K_i=\sum_j a_{ij}j^3\), \(m_i=\sum_j a_{ij}j\). Both are positive. Put \(\delta_i=p_i-q_i s>0\). Then
\[
 \sum_{i=1}^{\infty} K_i\delta_i^3=12s-6s^3-N,\qquad
 \sum_{i=1}^{\infty} m_i\delta_i\le 6s-N.                                   \tag{4}
\]
In particular \(s\) is irrational, \(N/6<s<r_N\), and
\[
          0<12s-6s^3-N<(6s-N)^3 .                                            \tag{5}
\]

To prove (4), the accumulation vector \(v(s)\) is in \(M\), being a limit of marked nef directions. If big it would belong to a closed sector contained, apart from zero, in the big cone that met infinitely many distinct chambers. This contradicts Kawamata's local finiteness theorem. Consequently its volume is zero. For \(r>s\) moving downward through the succession, the actual volume is the cubic on the chamber containing \(v(r)\). The Wilson changes on each crossed wall give
\[
 \operatorname{vol}(v(r))=f_N(r)+
       \sum_i K_i\max\{p_i-q_i r,0\}^3 .
\]
This holds throughout the negative-\(y\) chain, including walls by continuity, and only finitely many summands are nonzero at each \(r>s\). As \(r\downarrow s\) they increase termwise. Continuity of the actual volume and monotone convergence of the nonnegative sums give the equality in (4). For the linear inequality, the nef-model Chern value at \(v(r)\) equals
\[
       12r-2N-2\sum_i m_i\max\{p_i-q_i r,0\}\ge0 .
\]
At a wall the two adjacent values agree. Each nef-model value is nonnegative by Miyaoka. Taking the same one-sided limit gives the Chern inequality without assigning a Chern class to an infinite model. [Kawamata, Theorem 2.6](https://arxiv.org/pdf/alg-geom/9701006) · [Wilson, Proposition 2.1](https://arxiv.org/pdf/alg-geom/9707008)

If \(s\) were rational of denominator \(h\), every \(\delta_i\) would be at least \(1/h\) and the linear series could not converge. The two sums are strictly positive, giving \(6s>N\) and \(f_N(s)<0\), hence \(s<r_N\). Finally view \(K_i\delta_i^3\) as the sum of the cubes of the \(j\delta_i\) with their multiplicities. There are at least two strictly positive entries and their total is finite. Their cubed sum strictly exceeds the sum of their cubes, which gives (5). These conditions provide an all-prefix test. They do not produce the suggested chain or exclude every such irrational \(s\).

## 7. The pencil, the divisorial possibility, and complete intersections

Riemann–Roch and Kawamata–Viehweg vanishing give \(h^0(mH)=m^3+m\) for each \(m>0\). Assume first that the contraction of \(H\) is small. The \(H^2\)-degree of every prime is \(6x\) with \(x\) a positive integer. Each member of \(|H|\) is therefore reduced and irreducible: the positive integral \(x\)-coordinates of its prime components, with multiplicity, must sum to one. Take a basis of its two sections. The corresponding Cartier divisors have no common divisor, and meet in a nonempty complete-intersection curve \(C\) with no embedded points. Nonemptiness also follows from \(H^3=6\). The curve may be singular or nonreduced. Adjunction and the Koszul complex give
\[
 \omega_C=\mathcal O_C(2H),\qquad \chi(\mathcal O_C)=0-2(-2)-10=-6,\qquad
 \deg(\mathcal O_C(H))=6 .
\]
Twisting the Koszul resolution of \(\mathcal I_C\) by \(H\) gives \(0\to\mathcal O_X(-H)\to\mathcal O_X^2\to\mathcal I_C(H)\to0\). Duality, the vanishing for \(H\), and \(H^1(\mathcal O_X)=H^2(\mathcal O_X)=0\) give \(h^0(\mathcal I_C(H))=2,\ h^1(\mathcal I_C(H))=0\). The restriction exact sequence and duality on the Gorenstein curve then give
\[
       H^0(C,\mathcal O_C(H))=H^1(C,\mathcal O_C(H))=0 .
\]
The untwisted Koszul sequence also gives \(h^0(\mathcal O_C)=1\). Thus the actual base curve has arithmetic genus seven and an acyclic square root of its dualizing bundle. In degrees two and three the analogous Koszul sequences show that the span of the products of degree-one sections with all previous-degree sections has dimension \(3\), respectively \(2\cdot10-2=18\). The section ring therefore needs seven new generators in degree two and twelve in degree three. These conclusions do not require a smooth member of the pencil.

If the contraction is divisorial, an exceptional prime has \(H^2E=0\), and positivity of an ample square on \(E\) forces \(E=-mB\) with \(m>0\) integral. It cannot map to a point, since \(H E^2=-4m^2\ne0\) whereas a multiple of \(H\) comes from the contraction target. Thus it is Type III. Since \(E^3=c_2(X)E=0\), equation (2) gives \(\chi(\mathcal O_E)=0\). The conic-fibre computation of §2 gives genus one for the base. For its scheme-theoretic general conic fibre \(F\), adjunction gives \(E F=-2\), also for a line pair. Thus \(m\mid2\). In the generically reducible case each reduced line has \(E\)-degree \(-1\), so then \(m=1\). In the generically smooth case, equality in Wilson's Lemma 3.2 forces all the degeneration counts to vanish, so the ruling is smooth. Numerically \(H|_E\) is the pullback of a rational divisor on the base (a multiple descends), of degree \(2m^2\) since \(H E^2=-4m^2\) and \(EF=-2\). These constraints leave the divisorial possibility open.

There is also a presentation obstruction encompassing every integral big nef \(D=pH+qB\) on \(X\), whether \(H\) contracts curves or a surface. Set \(A=p(p^2-2q^2)\) and \(b=p\). Here \(q\ge0,\ p>\sqrt2 q\), and \(A,b\) are positive integers. Vanishing and RR give \(h^0(mD)=A m^3+b m\) for \(m\ge1\). The Hilbert series of the full section ring is
\[
 \frac{1+(A+b-4)t+(4A-2b+6)t^2+(A+b-4)t^3+t^4}{(1-t)^4}.
\]
The numerator divided by \(t^2\) is \(z^2+(A+b-4)z+4A-2b+4\) with \(z=t+t^{-1}\). If all four zeros in \(t\) lay on the unit circle, the two roots in \(z\) would belong to \([-2,2]\). Thus \(A+b\le8\) is necessary. Since \(A+b\ge2p\), this leaves \(p\le4\). Checking \(q\ge0,\ 2q^2<p^2\) at those four integers leaves exactly
\[
\begin{array}{c|c|c}
 (p,q)& (A,b)&\text{polynomial in }z\\ \hline
 (1,0)&(1,1)&z^2-2z+6\\
 (2,1)&(4,2)&z^2+2z+16\\
 (3,2)&(3,3)&z^2+2z+10 .
\end{array}
\]
All three discriminants are negative. Thus every such section ring has a Hilbert-series zero off the complex unit circle. The Hilbert series of a quotient of a positively weighted polynomial ring by a homogeneous regular sequence is \(\prod(1-t^{e_i})/\prod(1-t^{w_j})\), by successively applying the defining nonzerodivisor sequences. Its finite nonzero zeros must be roots of unity even after cancellation. This rules out a weighted complete-intersection presentation of the full section ring in all positive weights, codimensions and multiples of \(D\). It is a necessary test for a proposed construction whose full polarized section ring has that presentation. A multigraded construction in a product need not satisfy this presentation hypothesis.

## 8. Scope and provenance

The small-flop branch now has \(N\le5\) and a further big wall, or \(N=6\) and the precise two-chamber, zero-Euler-characteristic situation in §§4–5. The divisorial branch is constrained by §7. For \(1\le N\le5\), a further divisorial wall, a finite succession of small walls, and the existence of a sequence meeting (4) remain geometric questions. At six the non-effective nef class in the \(c_3=0\) case is still unexcluded. No actual threefold or counterexample to the Morrison–Kawamata cone conjecture is produced. The unrestricted absolute and relative A+B+C mission remains open.

The initial numerical model and its prior nonauthor review have SHA-256 \(\texttt{eb7a5aee31c0fa1af48805cc32a36846a0eb148d3d0345095ba5bfef781b0d45}\) and \(\texttt{15c336a610d592f0ae2e9032c0bde66987335a5afc3d9a66fa2acfecc2c63362}\). [Numerical source](../informed-a/round003.md) · [Its review](review_absolute_r3.md)

The earlier geometric proof, exact checker and nonauthor review have SHA-256 \(\texttt{6c337873f1b9d846597b6e75be82942cd0dc8a779c04167861d52d5375c0fe2a}\), \(\texttt{eb26d7386432dae2df0ab104220d35b9f6d12e5810ec53bafd2ce1987d1fbfe5}\), and \(\texttt{52c107d403774bd3a366e36e581443dd6cc203b4b72396c3159139af69f413f2}\). Their freeze revision is \(\texttt{08b1fda77f94d9dcdb33161655ba9d3789c8f6430c9b3eeeff1df8b57832f2d0}\). Those reviews cover the earlier results. [Earlier proof](flop_cubic_obstruction_v1.md) · [Earlier checker](flop_rr_certificates.py) · [Earlier review](review_flop_r4.md)

The round-007 nonauthor review by /root/mkc_cubic_review_r7 of frozen version 1, SHA-256 `cca35d310e6d7196901387877b2e6289be0b5e60e80353235fe25afb2a510822`, returned **changes-required**. The review is MKC-CUBIC-CONTINUATION-V1-R7, revision `782390c578f863a3d8c45f9b5754fbdca270448b64a7b6cdd58a27a9bfdeb81c`, on freeze MKC-CUBIC-CONTINUATION-V1-REV1, revision `1207886c7f48b972aacb26fb2038ebb3fcdcb42293f9d125b4a7a59995b50c74`. Its report SHA-256 is `34ac9dd9e35c80468d6010f391517e80202d108b206c82e4550dc42f8a4bd634` and its declaration SHA-256 is `c7b85f28ce03ff764f0178ccdf3b6ff9053aeb89bb422d52bcff01451435686b`. The review identified the omitted degree-one and degree-two elliptic cones and suggested using relative vanishing. The revised point-contraction argument in §2 proves the Euler characteristic for every exceptional prime and checks the degree bound separately. Version 2 awaits its own nonauthor revision check. [Round-007 nonauthor report](review_cubic_continuation_r7.md) · [Bound review declaration](../records/review_cubic_continuation_r7.json)

The accompanying checker verifies the polynomial, degree, low-height and wall-correction arithmetic in this manuscript. The global geometric conclusions use the proofs and primary theorems identified above. [Continuation arithmetic](cubic_continuation_checks.py)

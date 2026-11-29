# Actual effective movable lineality and ordinary-domain refinement

**Provenance and publication scope.** The mathematical text is from Boss3 independent round 003, authored by `/root/boss3_independent_r003`, SHA-256 `a3830ed65b29afe1769f454549e2f86565618f075ed542ee40ef9588da4104a1`. Main prepared this canonical copy and its registration metadata; the only changes to the source text are the title, this provenance paragraph and the historical review-status sentence near the end. All mathematical sections and arguments are unchanged. The source's dispatch description and proposed next task are historical. The corresponding exact bound internal nonauthor report in RUN `ultimate-boss3-20261129-independent` determines the reviewed publication scope; this is not external peer review or formal proof certification.

The registered claims are the rigidity statement of Theorem 5.1 and the conditional refinement in Corollary 5.2, including its Stein-factor paragraph. They concern projective morphisms with a Q-factorial source in arbitrary dimension and do not require a Calabi–Yau hypothesis. Existence of an actual effective weak domain is not supplied. The complete Morrison–Kawamata A+B+C mission remains OPEN. The examples are retained as explicit tests, not as a proof of general cone-cover existence.

**Exact antecedents.** Round 002 sections 3–4 supply the signed-vertical lemma and invariant numerical lattice; their directed internal review is informed-a round 004. The round-001 files supply the stated quadric and universal-family comparisons. These exact files and hashes are listed as publication evidence, rather than replaced by the evolving journal.


This is one new dispatched round on the independent line, following the frozen round 002, SHA-256 `532c3e6167f35a6e2711c3737d1173f33fe8a290f8f622be32858bdb804e894d`. The input is the independent obstacle packet, this line's two round-one records, round two and journal, the repository instructions and the dispatch. The parent mission remains **OPEN**. Throughout, relative equivalence tests all complete contracted curves. Write $M=\overline{\operatorname{Mov}}(X/S)$, $W=M\cap(-M)$, $C=M\cap\operatorname{Eff}(X/S)$ and $L=C\cap(-C)$. Effectivity uses finite sums.

## 1. The prescribed product, with the full group

Let $Q\subset\mathbb P^4$ be the projective cone over the Segre quadric, $v$ its vertex, and $\pi:T\to Q$ the incidence small resolution in round 001. Write $q:T\to\mathbb P^1$ for the ruling map, $e=q^*\mathcal O(1)$ and $J=\pi^*\mathcal O_Q(1)$. Then $T$ is a smooth projective $\mathbb P^2$-bundle over $\mathbb P^1$, with exceptional section $E\simeq\mathbb P^1$. Its Picard group has basis $e,J$ and $(e\cdot E,J\cdot E)=(1,0)$. In the rank-one matrix presentation $x_{ij}=u_i y_j$, the $u_i$ are ruling coordinates and the $y_j$ are sections of $J-e$. They generate the complementary ruling pencil off $E$, and vanish simultaneously precisely on $E$. Thus $e$ and $J-e$ have actual effective representatives and movable linear systems. Their relative classes are $e,-e$.

For a complex abelian variety $A$ of positive dimension put $X=T\times A$ and $f=\pi\operatorname{pr}_T:X\to Q$. This is projective with connected fibers, smooth source and zero boundary. Adjunction gives $K_Q=-3\mathcal O_Q(1)$ and smallness gives $K_T=\pi^*K_Q$. Thus $K_X=f^*K_Q$. The relative lattice is
$$
N^1(X/Q)_{\mathbb Z}=\mathbb Ze\oplus\operatorname{NS}(A).
$$
Indeed $X$ is the same projective bundle after base change from $\mathbb P^1$ to $\mathbb P^1\times A$, so two applications of the projective bundle formula compute the whole Picard group. Curves in a general $A$-fiber and $E\times\{a\}$ detect the displayed summands independently.

Restriction to a general $A$-fiber sends an effective class to an effective class or zero. Conversely, both signs of $e$ are effective movable and pullbacks of effective classes from $A$ are nef because a general translate of each effective divisor avoids containing any chosen curve and is numerically equivalent to it. Such nef classes are limits of ample classes. We obtain, including exactly the effective boundary,
$$
C=\mathbb R e\oplus\operatorname{Eff}(A),\qquad L=\mathbb R e.
$$
The last equality follows by positivity of degree against an ample polarization on $A$. The same restriction argument for movable limits gives $M=\mathbb Re\oplus\operatorname{Nef}(A)$ and $W=\mathbb Re$. The distinction in the displayed formula for $C$ allows for real nef classes on $A$ with no effective representative.

Any birational map over $Q$ agrees generically with $(t,a)\mapsto(t,\phi(t,a))$. The rational map $\phi:T\times A\dashrightarrow A$ extends to a morphism by the extension theorem for maps from smooth varieties into abelian varieties. For each $a$, its restriction to the rational $T$ is constant, since $A$ contains no rational curves. Hence $\phi$ factors through $A$. Applying the same reasoning to the inverse proves that it is an automorphism $t_b\circ u$ of $A$. Conversely each such map extends on the product. Thus all relative pseudo-automorphisms here are regular, and their full faithful numerical group acts by exactly $(z,D)\mapsto(z,u_*D)$ for $u\in\operatorname{Aut}_{\rm gp}(A)$. Translations are numerically trivial. In particular no displacement into $e$ occurs. An example on the other summand comes from $A=E^2$, where the automorphism $(x,y)\mapsto(x+y,y)$ pulls quadratic forms $p x^2+2qxy+s y^2$ in the product polarization and Poincaré classes to the form with coefficients $(p,q+p,s+2q+p)$. The extension and rigidity inputs are J. S. Milne, *Abelian Varieties*, Theorem 3.2, Corollary 3.7 and Lemma 3.9. [Author's text](https://www.jmilne.org/math/CourseNotes/AV110.pdf)

## 2. A genuinely coupled projective Calabi–Yau fibration

Use the cone $S$ in $\mathbb P^6$ over $\mathbb P^2\times\mathbb P^1$ with its Segre polarization. Its coordinates are a rank-at-most-one $3\times2$ matrix $(x_{ij})$ and a vertex coordinate $z$. Let $T\subset S\times\mathbb P^2$ remember its column line $[u]$. Using the lines convention, $T=\mathbb P_{\mathbb P^2}(\mathcal O\oplus\mathcal O(-1)^{\oplus2})$. Write $q:T\to\mathbb P^2$, $\pi:T\to S$, $H=q^*\mathcal O(1)$, $J=\pi^*\mathcal O_S(1)=\mathcal O_T(1)$. The map $\pi$ is an isomorphism off the vertex and contracts its zero section $\mathbb P^2$ to that vertex. The section has codimension two. The projective cone is normal (its affine Segre semigroup consists of all pairs of nonnegative exponent vectors having equal coordinate sums, a saturated semigroup). Both projections and the small resolution are projective, and the projective bundle formula gives $K_T=-3J-H$. The sections $y_0,y_1$ in $x_{ij}=u_i y_j$ are sections of $J-H$ with common zero locus the exceptional section. Hence both $H$ and $-H$ are effective movable over $S$.

Choose a general net of $(2,2)$ curves on $P=\mathbb P^1\times\mathbb P^1$, and let $Y\subset P\times\mathbb P^2$ be the universal curve of the net. The three independent forms have no common zero (the incidence count for a common zero has codimension at least one). Thus $Y$ is the bundle of lines in the rank-two kernel of the net's evaluation on $P$. It is a smooth projective threefold, with Picard basis $A,B,H$ given by the three ambient hyperplanes. The projection to $\mathbb P^2$ is flat with connected pure one-dimensional fibers, which are nonzero $(2,2)$ divisors, with constant Hilbert polynomial and $h^0(\mathcal O_{\rm fiber})=1$ by the divisor sequence on $P$. A general member is a smooth genus-one curve. Factorization parameter counts from round 001 give codimension at least two in the full $\mathbb P^8$ for geometric nonintegrality, so the general parameter plane meets this locus in at most finitely many points.

Now take $X=Y\times_{\mathbb P^2}T$, with morphism $f:X\to T\to S$. It is a smooth projective $\mathbb P^2$-bundle over $Y$. Its fiber over the vertex is $Y$, via the zero section, and elsewhere its fibers are the curves just described. All are connected. In $P\times T$ the equation has class $2A+2B+H$, so adjunction gives $K_X=-3f^*\mathcal O_S(1)$. Thus $(X,0)$ is klt, ℚ-factorial and Calabi–Yau over the complete projective $S$. Restriction to the contracted copy of $Y$ sends $A,B,H$ to its Picard basis and $J$ to zero. The projective bundle formula on $X$ supplies only $J$ in addition. In particular the relative numerical lattice has basis $A,B,H$ (the two bundle formulas also give $\operatorname{Pic}^0(Y)=0$ and no torsion). With $aA+bB+cH$ put $h=a+b$ and $x=a$.

The two residual-root involutions over $\mathbb P^2$ are pseudo-isomorphisms on $Y$. For each ruling, the places where the residual-root construction degenerates are lines contained in members of the net. There are finitely many such parameter points and finitely many such lines, so their union in $Y$ has codimension two. Off these lines the quadratic cover is finite flat, with regular conjugation. Pulling back by the $\mathbb P^2$-bundle to $X$ preserves codimension, and the involutions act trivially on the $T$ coordinate. The relative transformations, including the base term $H$, are
$$
i_1:(A,B,H)\longmapsto(A,2A+H-B,H),\qquad
i_2:(A,B,H)\longmapsto(2B+H-A,B,H).
$$
For example the pullback of the equation obtained by fixing the second root has divisor class $2A+H$ and consists of $B$ and its residual transform. Checking at the two distinct generic roots gives both multiplicities one. For $t=i_{1*}i_{2*}$ this yields
$$
t(h,x,c)=(h,x+2h,c+2x+h),\qquad
t^n(h,x,c)=(h,x+2nh,c+2nx+(2n^2-n)h).
$$
In particular $(t-I)^2(h,x,c)=(0,0,4h)$ while $(t-I)^3=0$, and $t(A-B)=A-B+2H$.

Each prime vertical over $S$ is a pullback of a prime of $T$ with multiplicity one. Indeed $X\to T$ is flat equidimensional, geometric nonintegrality occurs only over the codimension-two inverse image of finitely many net parameters, and the preimage of the exceptional section of $T$ is itself codimension two. Thus degree-zero effective classes are confined to $\mathbb R H$. Both signs of $H$ really are movable effective. The quotient action of $i_1,i_2$ on $h=1$ is generated by $x\mapsto2-x$ and $x\mapsto-x$. As $A,B$ are basepoint-free and $C$ contains the whole $H$-line, translates of the cone on $0\le x\le1$, times that line, give all positive heights. Generic degree excludes negative heights. Hence
$$
C=\{(h,x,c):h>0\}\ \cup\ \{(0,0,c):c\in\mathbb R\},\qquad L=\mathbb R H.
$$
In particular $M=\{h\ge0\}$ and $W=\{h=0\}$, strictly larger than $L$. The translation couples motion in the quotient to the actual lineality coordinate. Its representation on $V$ admits no $t$-equivariant complement to $L$, since on both $L$ and $V/L$ the square of $t-I$ vanishes, whereas it does not vanish on $V$.

### The whole group and its ordinary domain in this example

Put $k=\mathbb C(\mathbb P^2)$ and $K=\mathbb C(S)=k(u,v)$. Every automorphism of the generic genus-one curve over $K$ descends to $k$. Indeed it gives a rational map from $Y_\eta\times_k\mathbb P^2_k$ to $Y_\eta$. Over $\bar k$, a rational map from a parameter plane to this smooth genus-one curve is constant, by restriction to general lines and Riemann–Hurwitz. Thus the map is independent of the parameter. Specialization at a $k$-rational general parameter, possible because $k$ is infinite, supplies the descended map and the same procedure descends its inverse. Accordingly any given pseudo-automorphism $g$ of $X/S$ is the lift of a birational map $j$ of $Y/\mathbb P^2$, with the $T$ coordinate fixed. A divisorial contraction by $j$ or its inverse would contract the pullback divisor under the bundle $X\to Y$, so $j$ is a pseudo-isomorphism. Its strict transforms on $\operatorname{Pic}(Y)$ give the action on $V$ under the displayed identification. Every $g$ fixes $H$ and preserves primitive $h$ by the generic degree, hence on $V/\mathbb RH$ it has the form $(h,x)\mapsto(h,\epsilon x+mh)$ with $\epsilon=\pm1$, $m\in\mathbb Z$.

The kernel of this quotient action is trivial in the faithful numerical group. For a member of the kernel, $j$ sends $A,B$ to $A+kH,B+\ell H$ for integers $k,\ell$. Thus $j_*(A+B)$ and $A+B$ are relatively ample over $\mathbb P^2$. Strict transform identifies their graded sheaves of sections by extension across codimension two on the normal $Y$. Relative Proj proves $j$ is regular. Its preservation of the two square-zero classes gives
$$
0=(A+kH)^2 H=4k,\qquad 0=(B+\ell H)^2 H=4\ell
$$
since $AH^2=BH^2=2$, $H^3=0$. Therefore $j$ acts identically on the whole lattice. This argument proves quotient faithfulness independently of the general result below.

The even $m$ with both signs are all attained by $i_1,i_2$. An additional element would, after composition with these, induce $(h,x)\mapsto(h,h-x)$, interchanging the two ruling classes modulo $H$. The same relative Proj and square argument, exchanging $A$ and $B$, proves that $j$ is regular and interchanges $A,B$ exactly. The complete pencils on $Y$ are those from $P$ since $Y\to P$ is a projective bundle. It follows that $j$ induces a factor-swapping automorphism $\theta$ of $P$ preserving every curve of the net. A general net has no such symmetry, as follows.

Let $V_0=H^0(P,\mathcal O(2,2))$, of dimension nine. A basepoint-free net defines a finite map $P\to\mathbb P^2$ because its defining bundle is ample. Any $\theta$ preserving every net member is a deck transformation of this finite map and has finite order (automorphisms inject into those of the finite function field extension). It acts by a scalar on the three-dimensional subspace of sections defining the net, after choosing a lift of its projective action. Every factor swap has the form $(u,v)\sigma$ for $u,v\in\operatorname{PGL}_2$ and the basic swap $\sigma$. By conjugation this has the form $(w,1)\sigma$ and finite order implies $w$ semisimple. Diagonalize it on the three quadratic monomials in $H^0(\mathbb P^1,\mathcal O(2))$. On the nine tensor basis elements the operator fixes three diagonal lines and interchanges the two basis lines in each of three unordered off-diagonal pairs, up to nonzero scalars. On each resulting two-plane every eigenspace has dimension at most one. Thus the maximum eigenspace dimension is six. The locus of all eligible nets has dimension at most
$$
6+\dim\operatorname{Gr}(3,6)=15<18=\dim\operatorname{Gr}(3,9).
$$
Here the six parameters cover all factor swaps. Restricting to the constructible locus where $uv$ is semisimple suffices. Eigenspace containment is algebraic in the operator, projective eigenvalue and net, with finitely many eigenvalues per operator. This dimension estimate therefore excludes all the relevant finite-order swaps for a general net.

It follows that the full faithful group is precisely $\langle i_1,i_2\rangle$. On the height-one quotient line it is $x\mapsto\pm x+2m$, $m\in\mathbb Z$. Its rational polyhedral ordinary domain **on the actual effective cone** is
$$
\Pi=\{(h,x,c):h\ge0,\ 0\le x\le h,\ c\in\mathbb R\}
    =\operatorname{cone}(A,B,H,-H).
$$
Its translates cover all height-positive points and the full $H$-line. A nonidentity numerical element sends $[0,1]$ to an interval disjoint from $(0,1)$, including in the closed-translate sense. Thus it also misses $\operatorname{Int}\Pi$. No nonidentity element stabilizes the strip. Here a nonzero $(t-I)^2$ and a changing $H$ coordinate coexist with an ordinary domain.

## 3. Base Weil divisors and the full action on actual lineality

Let $f:X\to S$ be a projective contraction of normal complex quasi-projective varieties, with **ℚ-factorial $X$ and arbitrary normal $S$**. Write $V=N^1(X/S)_{\mathbb R}$. Let $\mathcal V_f$ be the vector space of actual signed vertical real Weil divisors $D$ on $X$ with $[D]\in W$. The following arguments do not assume $K_X+\Delta\equiv_S0$.

**Lemma 3.1.** The image of $\mathcal V_f$ in $V$ is precisely $L=\operatorname{Eff}(X/S)\cap W$. Every such divisor has a unique base Weil divisor $b(D)$ with
$$
D|_{f^{-1}(U)}=f_U^*(b(D)|_U),\qquad U=S_{\rm reg}.
$$
The linear map $b:\mathcal V_f\to\operatorname{Weil}(S)_{\mathbb R}$ is injective. Every pseudo-automorphism over the identity of $S$ fixes every $D\in\mathcal V_f$ as a Weil divisor, hence fixes $L$ pointwise.

For actual effectivity, the generic degree $D_\eta\cdot P_\eta^{r-1}$, $r=\dim X-\dim S>0$, for a relative polarization $P$, is nonnegative on $M$ and positive on every effective horizontal prime. It vanishes on $W$. Therefore a finite effective representative of a class of $\operatorname{Eff}\cap W$ is vertical. For $r=0$ there are no horizontal primes. Conversely every signed vertical divisor is effective numerically over $S$ in both signs. To see this, take an effective Cartier divisor of the base through the finitely many proper images of the negative components and add a sufficiently large multiple of its pullback. Such a divisor comes from a high-degree hypersurface in a projective embedding of a compactification. Apply also to the opposite sign. ℚ-factoriality of $X$ writes a real effective Weil divisor as a finite real effective Cartier class sum. This proves the identities of the cones claimed here, for actual effectivity.

Restriction sends movable classes to relatively movable classes on $X_U$, and by linearity and continuity sends $W$ to the two-sided closed movable classes there. The signed-vertical lemma of round 002, §3, applies to $X_U\to U$ with its smooth base, hence gives the displayed *divisor* equality on that whole open set. In particular, above a base prime $P$ every coefficient is $b_P$ times its generic multiplicity in the pullback of $P$ from the regular locus. There is a prime dominating each $P$ and the multiplicities are positive. These values uniquely specify the Weil divisor on $S$.

For the injectivity, if $b(D)=0$, all components of $D$ map to codimension at least two. Both its positive and negative parts are therefore very exceptional. Since each sign of $[D]$ belongs to $M$, it is nef on the very general contracted curves of each prime, by the countable base-locus argument in round 002, §3. Apply Birkar's Lemma 3.3 to $D$ and to $-D$ to get both divisor inequalities. Thus $D=0$ as an actual divisor. In particular a prescribed set of codimension-one coefficients admits at most one completion in $\mathcal V_f$. An over-base pseudo-isomorphism preserves the codimension-one pullbacks by valuation at every prime, and preserves $W$. Its transform of $D$ has the same $b(D)$, so is equal to $D$. This proves even the divisor-level fixation. [Birkar, Definition 3.1 and Lemma 3.3](https://www.numdam.org/article/PMIHES_2012__115__325_0.pdf)

**Lemma 3.2.** Let $\mathcal N(S)$ be the space of real Weil divisors on $S$ which are pushforwards of real Cartier divisors numerically trivial on contracted curves of a projective smooth resolution $\tau:S'\to S$. Set $\mathcal B_f=b(\mathcal V_f)$. There is a canonical inclusion
$$
L\simeq\mathcal B_f/\mathcal N(S)
\ \lhook\joinrel\longrightarrow\
\operatorname{Weil}(S)_{\mathbb R}/\mathcal N(S)=:\mathcal D(S).
$$
The use of real coefficients agrees with the numerical Cartier definition extended to real scalars: on a fixed resolution relative numerical triviality is a finite system of rational linear equations for the strict transform and exceptional coefficients on each fixed finite support. Projective resolutions can be compared on a common resolution. A relatively numerically trivial lift pulls back to one there and descends to any smooth resolution by pushing forward and applying birational negativity to the exceptional difference. This is the real version of Boucksom–de Fernex–Favre–Urbinati, Definition 5.2 and Proposition 5.3. In particular principal divisors belong to $\mathcal N(S)$. [Author's text, §5](https://sebastien.boucksom.perso.math.cnrs.fr/publis/BdFFU.pdf)

To see both inclusions involved in the kernel assertion, use a projective resolution of the graph $p:\widehat X\to X$ with a morphism $F:\widehat X\to S'$ lifting $f$. The generic extension of function fields has no new algebraic constants because $f$ is a contraction of normal varieties. Therefore the Stein factor of $F$ is a finite birational map to the normal $S'$, and $F$ is a contraction.

* If $D\in\mathcal V_f$ has $[D]=0$, $p^*D$ is vertical and $F$-numerically trivial. The signed-vertical result over smooth $S'$ gives an actual equality $p^*D=F^*B'$. Its coefficients above general points of base prime divisors show that $\tau_*B'=b(D)$. For every $\tau$-contracted curve $Z\subset S'$, take a complete curve above $Z$ dominating it by cutting a component of $F^{-1}Z$ dominating $Z$ with ample hyperplanes. The projection formula gives $B'\cdot Z=0$, since $p^*D$ is zero on this curve over $S$. Thus $b(D)\in\mathcal N(S)$.
* Conversely, for **any** $B\in\mathcal N(S)$ take $B'$ as in the definition and put $D_0=p_*F^*B'$. This is a vertical real Cartier divisor by ℚ-factoriality of $X$. Both $F^*B'$ and $p^*D_0$ are numerically trivial on $p$-contracted curves, because $F$ sends each such curve to a point or a $\tau$-contracted curve. Their difference is $p$-exceptional. Birational negativity in both signs gives $p^*D_0=F^*B'$. Testing upstairs on curves dominating arbitrarily chosen $f$-contracted curves gives $[D_0]=0$. Over generic base primes the coefficients give $b(D_0)=B$. This proves $\mathcal N(S)\subset\mathcal B_f$ and gives existence of the uniquely completed lift for every numerical Cartier base divisor. If a $D\in\mathcal V_f$ already has $b(D)=B$, uniqueness in Lemma 3.1 gives $D=D_0$.

The subspace $\mathcal B_f$ concerns only base divisors admitting a two-sided movable completion. Surjectivity onto every base defect can fail even for projective crepant morphisms with klt boundary. For example, blow up the vertex of the threefold quadric $Q$ from §1. The exceptional divisor $E_0=\mathbb P^1\times\mathbb P^1$ has normal bundle $\mathcal O(-1,-1)$. The local singularity is an ordinary quadratic hypersurface double point. Each ruling curve moves covering $E_0$, so both signs of a class in $W$ must vanish on each ruling. These curves span all contracted curve classes, hence $W=0$. The numerical Weil defect of $Q$ is nonzero, as detected on the small resolution by $e\cdot E=1$ and uniqueness of a numerically trivial lift there (the small map has no exceptional prime). For a klt Calabi–Yau pair over $Q$ on the blowup, take two general hyperplane sections through the vertex, with strict transforms $P_1,P_2$, and boundary $(P_1+P_2)/2$. The blowup is a smooth $\mathbb P^1$-bundle over $E_0$. These strict transforms are the inverse images of general smooth $(1,1)$ sections of $E_0$, and are smooth and transverse. The discrepancy of the vertex blowup is one by hypersurface adjunction in the blowup of $\mathbb A^4$. Each hyperplane through the vertex has total transform $P_i+E_0$, so $K_X+(P_1+P_2)/2$ is a pullback of a Cartier divisor class up to rational equivalence. Thus all the geometric conditions hold. In particular the inclusion in Lemma 3.2 can be strict.

For the one-sided assertion, take any signed vertical $D$ with $[D]\in M$. Round 002 on $S_{\rm reg}$ still gives equal generic ratios, defining a base divisor $B$. If $B\in\mathcal B_f$, let $D_B$ be its unique lift from Lemma 3.1. The difference $R=D-D_B$ is exceptional over $S$ and $[R]\in M$ since $-[D_B]\in W$. Birkar 3.3 applied to $-R$ gives $R\le0$. Thus
$$
D=D_B-J,\qquad J\ge0\ \text{exceptional over }S.
$$
The admissibility of $B$ cannot be dropped from this version. On the same blowup of $Q$, the pullback from $E_0$ of a ruling divisor of class $(1,0)$ is basepoint-free. Its pushforward is a ruling plane on $Q$, with nonzero Weil defect, while $W=0$ on the blowup. Hence this one-sided movable divisor has no two-sided movable completion of its base coefficients.

## 4. Intersection of divisors with values in the base Weil defect

**Lemma 4.1.** Suppose $f:X\to S$ is as in §3, $d=\dim S\ge1$ and $r=\dim X-d$. There is a symmetric multilinear map
$$
\Psi_f:V^{r+1}\longrightarrow\mathcal D(S),\qquad
(D_0,\ldots,D_r)\longmapsto
\big[f_*(c_1(D_0)\cdots c_1(D_r)\cap[X])\big].
$$
The bracket first takes the codimension-one Chow class on the normal $S$, equivalently a Weil divisor up to principal divisors, then passes to $\mathcal D(S)$. For $D\in\mathcal V_f$ and arbitrary $H_1,\ldots,H_r$ it satisfies
$$
\Psi_f([D],H_1,\ldots,H_r)
 = \deg(H_{1,\eta}\cdots H_{r,\eta})\, [b(D)].
\tag{4.1}
$$
For $r=0$ the empty intersection has degree one for a contraction. For $r>0$ the right side is zero if one of the $H_i$ is vertical. The map is invariant under every over-base pseudo-isomorphism which is regular over the inverse image of a base open subset with complement of codimension at least two.

**Descent to the contracted-curve space.** Multilinearity for actual real Cartier divisors is ordinary Chow intersection. Suppose $D_0\equiv_f0$. Choose any projective resolution $\tau:S'\to S$ and smooth projective-over-$X$ resolved graph $p:\widehat X\to X$, $F:\widehat X\to S'$ as in Lemma 3.2. On the smooth $S'$ set
$$
B'=F_*(c_1(p^*D_0)\cdots c_1(p^*D_r)\cap[\widehat X])\in\operatorname{CH}_{d-1}(S')_{\mathbb R}.
$$
It is a real Cartier divisor class. Proper pushforward and the projection formula for Cartier intersections give $\tau_*B'=f_*(D_0\cdots D_r\cap[X])$ in $\operatorname{CH}_{d-1}(S)_{\mathbb R}$ because $p_*[\widehat X]=[X]$.

For the curve test, let $u:C'\to S'$ be the normalization of an arbitrary complete integral $\tau$-contracted curve, with its map to $S'$. The curve $C'$ is smooth and projective. Its graph $i:C'\hookrightarrow C'\times S'$ is a regular embedding of codimension $d$, being a section of the smooth projection to $C'$. Put $Z=C'\times_{S'}\widehat X$, $a:Z\to\widehat X$, $b:Z\to C'$, and form the **refined** Gysin class
$$
\xi=i^!_{\,1\times F} [C'\times\widehat X]
     \in\operatorname{CH}_{r+1}(Z).
$$
This class uses the normal cone of the base-changed intersection. It exists regardless of the dimension of the components of $Z$. The scheme's fundamental cycle need not have the displayed dimension.

In $\operatorname{CH}_0(C')_{\mathbb R}$ one has
$$
c_1(u^*B')\cap[C']
 = b_*\!\left(\prod_{j=0}^r c_1(a^*p^*D_j)\cap\xi\right).
\tag{4.2}
$$
Indeed on $C'\times S'$ the exterior product $[C']\times B'$ is the proper pushforward under $1\times F$ of the product of the pulled-back $c_1(p^*D_j)$ capped with $[C'\times\widehat X]$. Apply the graph's refined Gysin to both sides. It commutes with proper pushforward and with Chern classes, and $i^![C'\times S']=[C']$, giving exactly (4.2). These are Fulton's Theorem 6.2(a) and the compatibility of Chern classes with refined Gysin, or the bivariant axioms and Lemma 42.59.7 of the Stacks Project. [Fulton, *Intersection Theory*, §6.2](https://link.springer.com/chapter/10.1007/978-1-4612-1700-8_7) · [Proper pushforward in bivariant Chow theory](https://stacks.math.columbia.edu/tag/0B75) · [Gysin and Chern classes](https://stacks.math.columbia.edu/tag/0FEZ)

After capping $\xi$ with the $r$ classes for $j=1,\ldots,r$ there is a class in $\operatorname{CH}_1(Z)_{\mathbb R}$. Represent it by a finite real combination of proper integral curves in $Z$, which is proper because $F$ and $C'$ are projective. Every such curve maps under $p a$ into the **single fiber** of $f$ over the point $\tau u(C')$. Its pushforward is either zero or a contracted curve with a positive degree. Consequently $c_1(a^*p^*D_0)$ has degree zero on each of the curves. Taking degrees in (4.2) proves $B'\cdot u(C')=0$. Thus the pushforward lies in $\mathcal N(S)$, also allowing a principal adjustment to an actual Weil representative. Symmetry gives descent in all arguments. This proof does not use flatness or equidimensionality of $F$.

For (4.1), work over $S_{\rm reg}$, where $D=f^*b(D)$ as real divisors. The ordinary projection formula leaves the top-dimensional cycle $f_*(H_1\cdots H_r\cap[X])=\deg(H_{1,\eta}\cdots H_{r,\eta})[S]$. Removing a subset of codimension two or more in $S$ does not change its Weil class group, which proves (4.1). The same restriction argument proves the asserted invariance for maps regular over a big base open, since an over-base isomorphism there commutes with intersection and proper pushforward. Invariance for arbitrary pseudo-isomorphisms is not used.

As an explicit check in §2, $r=1$ and the trace of the square of $z=aA+bB+cH$ is
$$
\Psi_f(z,z)=(2ab+4(a+b)c)\,[b(H)]
           =(2x(h-x)+4hc)\,[b(H)] .
$$
Indeed on the smooth small resolution $T$ the family is flat base change along $q:T\to\mathbb P^2$ of $Y$, and on $Y$ one has $ABH=1$, $AH^2=BH^2=2$, $A^2=B^2=H^3=0$. Push the resulting multiple of $H$ down to $S$. The polynomial is unchanged by the displayed $t$. This separately checks the quadratic $H$ correction in that example.

## 5. Pure shears and ordinary domains on the effective cone

**Theorem 5.1.** For a projective contraction as in §3, the faithful numerical pseudo-automorphism group acts faithfully on $V/L$ and trivially on $L$. More precisely, if a pseudo-automorphism $g$ and an $f$-ample rational Cartier class $P$ satisfy $g_*P-P\in L$, then $g_*P=P$ and $g$ is regular. In particular a nontrivial subgroup of pure shears from the quotient into actual effective lineality is impossible. The frozen universal example shows that the analogous assertion for $W$ fails.

To prove the individual assertion, take a signed vertical $D\in\mathcal V_f$ representing $g_*P-P$. Over $U=S_{\rm reg}$ the class of $D$ is relatively zero by Lemma 3.1. Thus $P$ and $g_*P$ are relatively ample over $U$, as relative ampleness of rational Cartier divisors is numerical on the fibers of a projective morphism. Take a common multiple which is Cartier on both sides. Normality and the codimension-two isomorphism identify the graded sheaves of sections of the two divisors over $U$, via rational functions and strict transform. Their relative Proj identifies the two copies of $X_U$ by an everywhere regular isomorphism extending $g$. No regularity above the omitted base locus was assumed.

For $d>0$, Lemma 4.1 now gives $\Psi_f(g_*P,\ldots,g_*P)=\Psi_f(P,\ldots,P)$. Using multilinearity on relative numerical classes, insert $g_*P=P+[D]$. Terms with at least two copies of $D$ vanish by (4.1). Hence
$$
(r+1)\deg(P_\eta^r)\,[b(D)]=0 \quad\hbox{in }\mathcal D(S).
$$
The coefficient is positive, so $b(D)\in\mathcal N(S)$ and Lemma 3.2 gives $[D]=0$. The relative Proj argument with $g_*P$ now relatively ample everywhere proves $g$ is regular on $X$. For a numerical element acting as the identity on $V/L$, the argument applies to *every* rational relatively ample class and such classes span $V$. Its numerical action is the identity. For a point base, $L=0$ follows directly from ample degree, including the trivial zero-dimensional case. This proves the faithful quotient statement. A regular element can still fix some ample class without being the identity on other classes.

**Corollary 5.2.** Suppose that a weak rational polyhedral domain $\Pi\subset C$ for a subgroup of this numerical group is given **on the actual effective movable cone $C$**, in the sense of Li 2023, Definition 3.3. It refines to an ordinary rational polyhedral domain on $C$, in arbitrary dimension and with any normal quasi-projective base.

Use the full invariant lattice of numerical Weil classes available for ℚ-factorial $X$ (round 002, §4). Its faithful group is countable and $C$ has nonempty interior, so the covering by translates forces $\Pi$ to be full dimensional. Write $K=\Pi\cap(-\Pi)$, a rational subspace contained in $L$, and $F_\Pi=\operatorname{Stab}(\Pi)$. The quotient $\Pi/K$ is full dimensional pointed rational polyhedral. Its stabilizer in the automorphisms of the quotient lattice permutes the primitive extremal ray generators. They span, so this action is finite, also when the quotient is zero. An element of $F_\Pi$ in the kernel of the quotient-lattice action has $(g-I)V\subset K\subset L$. Theorem 5.1 gives $g=I$ as a numerical element. Thus $F_\Pi$ is finite, without any need for a rationality assumption on $L$.

Average a rational positive definite inner product over $F_\Pi$ and choose $u\in\operatorname{Int}(\Pi)\cap V_{\mathbb Q}$ with trivial $F_\Pi$ stabilizer. Intersect $\Pi$ with $(z,u)\ge(z,su)$ for $s\in F_\Pi$. This finite rational cut has interior, covers $\Pi$ under $F_\Pi$, and all nonidentity $F_\Pi$ translates miss its interior by the strict inequalities there. The original weak separation handles every element outside $F_\Pi$. This gives the ordinary closed-translate/interior property and trivial setwise stabilizer. The zero-dimensional case is immediate. [Li, arXiv:2309.04673v1, Definition 3.3](https://arxiv.org/html/2309.04673v1)

**Stein factor.** For a projective surjection $f:X\to S$ of normal complex quasi-projective varieties with ℚ-factorial $X$, use $X\xrightarrow{f_0}S_0\xrightarrow{h}S$ with $h$ finite, $S_0$ normal and $f_0$ a contraction. A complete curve is contracted by $f$ precisely when it is contracted by $f_0$. Actual effectiveness is unchanged, and the two relative base loci of every Cartier system coincide. Indeed, for the coherent sheaf $\mathcal F=f_{0*}\mathcal O_X(D)$ the map $h^*h_*\mathcal F\to\mathcal F$ is surjective since $h$ is affine, so the two relative evaluation maps have the same image on $X$. This also applies to multiples and gives identical movable closures. An over-$S$ pseudo-isomorphism induces an automorphism of $S_0/S$ by its action on the relative algebraic closure of $\mathbb C(S)$ in $\mathbb C(X)$ and normalization. The image is finite, as it injects into the automorphism group of a finite extension. The image $\Gamma_0$ of the maps over $S_0$ has finite index in the full numerical group $\Gamma$. Consequently $\Gamma$ has finite image on $L$, and the kernel of its action on $V/L$ is finite since it intersects $\Gamma_0$ trivially. For a weak domain of the **full** $\Gamma$, $F_\Pi\cap\Gamma_0$ is finite by the same pointed-quotient argument and has finite index in $F_\Pi$. The rational cut above therefore proves the same weak-to-ordinary conclusion on the actual effective cone in this case.

## Scope and next actual task

Corollary 5.2 assumes a weak domain on the same effective cone. Existence of that domain is open. A weak domain on the rational enlargement can include rational boundary directions missing from the effective cone, as round 001 shows, and supplies no such premise by itself. The examples and lemmas do not establish the full nef conjecture, the general movable existence statement, the two finiteness conclusions, or a strict-transform representation for an arbitrary non-ℚ-factorial source. The parent status remains **OPEN**. At initial delivery, these claims awaited nonauthor mathematical review, especially the resolved-graph identity (4.2), divisor-completion step and full-group symmetry count; the bound publication review determines their current checked scope.

Next, start from a rational-enlargement weak chamber $P_+$ in the same ℚ-factorial relative setting and test whether $P_+\cap C$ is covered, up to its stabilizer, by finitely many rational polyhedral subcones with controlled overlaps. For the coupled example the whole closed half-space is a rational-enlargement weak chamber. Its intersection with $C$ is nonclosed, yet one strip of §2 and its stabilizer-group translates cover it. In a general weak chamber with finite stabilizer, any such finite cover is closed. Thus a concrete first test is to seek or exclude an effective/non-effective boundary accumulation in a rational-enlargement chamber with finite stabilizer, distinguishing degrees positive and zero on the generic fiber. The missing input is effective boundary coverage with compatible group overlaps.

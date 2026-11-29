# Round 002 · Vertical movable classes, the biquadratic blow-up, and shear directions

This is the second dispatched independent round of Boss3. The parent mission remains **OPEN**. Repository input consisted of the obstacle packet, the two frozen round-one notes, this line's journal, the root instructions and the role prompt. The public sources used below were checked directly. No other research line supplied mathematical input. All examples are over $\mathbb C$ with boundary zero. Relative numerical equivalence is tested on contracted curves throughout.

## 1. The chosen blow-up on a projective parameter surface

Put $T=\mathbb P^1_x\times\mathbb P^1_y$, $S=|\mathcal O_T(2,2)|=\mathbb P^8$. Fix the ruling with components $L=\{x=c\}$. Its factorization locus $Z\subset S$ is the image of

$$
\mathbb P^1\times \mathbb P^5\longrightarrow S,\qquad ([\ell],[R])\longmapsto[\ell R],\qquad R\in|\mathcal O_T(1,2)|.
$$

Take the dense open on which $R$ is smooth, contains no $x$-ruling line, and cuts $L$ in two distinct transverse points $p_1,p_2$. Such a form has a unique factorization of these degrees up to scalar. The differential of multiplication is injective on the projective tangent space since $\ell\,\delta R+R\,\delta\ell=0$ modulo $\ell R$ and $\ell,R$ are coprime. The projective multiplication map has finite fibers by unique factorization and finiteness of the divisors of a fixed polynomial. At a point of the indicated open it has a single preimage and is an immersion locally. For example, analytically properness excludes further branches and the constant-rank theorem gives a local embedding. The open of $Z$ is therefore smooth of codimension two. The complement has dimension at most five. The degree of $Z$ is $\int_{\mathbb P^1\times\mathbb P^5}(u+v)^6=6$, by generic degree one.

The other codimension-two loci are the opposite ruling factorization and the unordered pair of bidegree $(1,1)$ factors. The latter map from $\mathbb P^3\times\mathbb P^3$ has generic degree two, and its image has degree $\binom63/2=10$. Each locus is irreducible and distinct, and their pairwise intersections and their nongeneric strata have dimension at most five. All other splittings of $(2,2)$ have parameter-space dimension at most four, by counting dimensions of the two complete linear systems. This also covers nonreduced members after including the diagonals of the preceding maps.

Choose a general projective plane $P\subset S$. It avoids the lower-dimensional strata, meets each codimension-two locus transversely in its good open, and its net has no base point on $T$. For the last claim, in the Grassmannian $\mathrm{Gr}(3,9)$, containment of the net in the eight-dimensional kernel of evaluation at a specified $t\in T$ has codimension three. Varying $t$ adds only two parameters. Thus $P$ contains six members $L_i+R_i$ of the chosen type, six of the opposite kind, and ten unordered $(1,1)+(1,1)$ members. Only the first six form the blow-up center. Integral singular fibers elsewhere cause no vertical divisor splitting.

Let $X_P$ be the incidence over $P$, with $A,B$ the hyperplane classes from the first and second factors of $T$, and $H$ the hyperplane from $P$. Its projection to $T$ is the projectivization of the rank-two kernel of the net's evaluation, so $X_P$ is a smooth projective threefold with $\operatorname{Pic}X_P=\mathbb ZA\oplus\mathbb ZB\oplus\mathbb ZH$. Its fibers over $P$ are the biquadrics. They are connected by the exact sequence on $T$ and $H^1(T,\mathcal O_T(-2,-2))=0$. They have constant Hilbert polynomial and are relative effective Cartier divisors flat over the base. Adjunction gives $K_{X_P}=f_P^*(-2H_P)$.

For a good point $[\ell R]\in Z$, the two first-order node-smoothing parameters on $T_{[\ell R]}S$ are proportional to evaluation of the varying biquadratic at $p_1,p_2$. Indeed the local product has vanishing differential in its two surface variables at a node, so changing coordinates there does not affect the constant first-order perturbation. These evaluations are independent since $\mathcal O_T(2,2)$ separates points. The tangent space to $Z$ lies in their common kernel by the factorization differential, and equality follows by dimension. The transverse plane therefore gives independent node-smoothing parameters $u,v$. The completed local equation of a nodal family at each split node is $xy=h$ for some function on the completed base. The first-order calculation gives independent differentials for the two functions, so the two functions themselves are formal parameters $u,v$ of the base. One can equally work analytically by the Morse lemma with parameters. Along the good stratum of the full $Z$ both nodes persist, so both smoothing parameters vanish identically there. Their independent differentials and smooth codimension two show that they generate its completed ideal. This gives the same local model with six extra smooth base coordinates. See The Stacks Project, Lemma 53.20.11, for the completed nodal-family statement. [Source](https://stacks.math.columbia.edu/tag/0C58)

Let $\pi:P'\to P$ be the blow-up of the six chosen points with exceptional lines $E_i$. Take $W=X_P\times_P P'$. This is the whole main component. It is the relative Cartier hypersurface of bidegree $(2,2)$ with base twist $\pi^*H_P$ in $T\times P'$, flat by base change. The generic fiber is smooth integral. Flatness over the integral base excludes vertical associated components (or directly use the hypersurface and the pure one-dimensional fibers). The hypersurface is generically reduced and Cohen–Macaulay, hence reduced and irreducible here. Over $E_i$ it is $(L_i\cup R_i)\times E_i$ as a scheme. Away from these divisors it agrees with the smooth $X_P$. At a smooth point of an original fiber the map is smooth there and stays so after base change.

At the first original node the equation is $xy=u$. In the base chart $u=s,\ v=st$, the total space is smooth. In the chart $v=s,\ u=st$ it is $xy=st$, with one ordinary threefold double point at the origin. At the second node the roles of $u$ and $v$ are reversed. The two singularities lie over distinct directions of $E_i$. This lists all twelve singularities of the projective $W$. It is normal and Gorenstein. At either singular point the local ideal of the component $L_i\times E_i$ is $(x,s)$ after naming the branches appropriately. Blow up the ideal of the union of these six disjoint prime Weil divisors globally, to obtain $k:Y\to W$. This is a projective morphism and is an isomorphism wherever the ideal is invertible, including the smooth points of those divisors. Locally the blow-up of $(x,s)$ in $xy=st$ has the affine charts

$$s=xz,\quad y=zt\quad\text{and}\quad x=sw,\quad t=wy.$$

Both are smooth and the fiber of the exceptional point is a single $\mathbb P^1$. These are charts of the blow-up itself, seen for example in the subrings generated inside the fraction field by $s/x$ and $x/s$. In particular $k$ is small and $Y$ is smooth, projective and $\mathbb Q$-factorial. The branch divisor on $W$ through a node is not $\mathbb Q$-Cartier there. On the blow-up its ideal's invertible transform is $\mathcal O(1)$ on the exceptional $\mathbb P^1$, since it gives the tautological ratio $[x:s]$. It agrees with minus the strict transform of that branch divisor off codimension two, hence everywhere on the smooth resolution. Its degree is one, while pullbacks of $\mathbb Q$-Cartier divisors have degree zero. Thus using $W$ directly would lose a hypothesis.

With $g:Y\to P'$ and $b:Y\to X_P$, adjunction and smallness give

$$
K_Y=k^*K_W=g^*(K_{P'}+\pi^*H_P)
=g^*\bigl(-2\pi^*H_P+\textstyle\sum_i E_i\bigr).
$$

Thus $k$ is crepant, $W$ is terminal (every divisor exceptional over it is exceptional over the smooth small resolution with the same discrepancy), and $(Y,0)/P'$ is a smooth klt Calabi–Yau fiber space. The relative canonical bundles satisfy $K_{Y/P'}=b^*K_{X_P/P}$. The absolute birational discrepancy of $b$ is $g^*\sum_iE_i$, as the displayed formula shows. All fibers of $g$ remain one-dimensional and connected. Over a singular point of $W$ only the exceptional curves of the small resolution have been added; $k$ has connected fibers, as does $W\to P'$. This projective threefold realizes the transverse blow-up calculation. For the full eight-dimensional base the same double-point computation, times smooth directions, applies over the good stratum. The singular strata of the full center and the existence of a global smooth small resolution of that particular blow-up over $\mathbb P^8$ remain unchecked.

## 2. The six vertical directions and the actual deck shear

Write $U_i,V_i$ for the strict transforms of $L_i\times E_i,R_i\times E_i$. Their sum is $g^*E_i$ as divisors. Over a general point of $E_i$ the two rational curves are still $L_i,R_i$, intersecting transversely at two points. At each such node on the total threefold the transverse equation is $xy=s$ up to a unit, with $s$ the parameter normal to $E_i$. Intersecting the other component divisor with either curve therefore gives two. Intersecting the sum with either gives zero. For every point of a dense open of $E_i$ the exact matrix is

$$
\begin{array}{c|rr}
        & L_i & R_i\\\hline
 U_i&-2&2\\
 V_i&2&-2
\end{array}
$$

The curves in the two families cover the corresponding divisors. An $S$-movable Cartier class has nonnegative intersection with each general curve of either family. After a base twist its linear system has no fixed divisor, so it has a member which avoids a general one of these curves. The same inequalities hold for the closed movable cone by continuity. Equivalently the component-curve classes are constant over the indicated open, since the two original components form product families there.

Write $d_i=[U_i]=-[V_i]$. The vertical effective classes at generic-fiber degree zero are exactly $\bigoplus_{i=1}^{6}\mathbb R d_i$. An effective horizontal prime has strictly positive degree on the generic curve. Every vertical prime dominates a base curve since $g$ is equidimensional. Over a base curve other than the $E_i$, its generic fiber is reduced and geometrically integral because the original net has only finitely many reducible or nonreduced members. Its pullback is therefore a single prime with multiplicity one. The divisors above the $E_i$ have just been listed. Both signs of each $d_i$ are effective, and independence follows by testing on the respective $L_i$. The displayed matrix forces both $-2c_i\ge0$ and $2c_i\ge0$ for a movable limit of degree zero represented by $\sum c_i d_i$. Consequently

$$
\operatorname{Eff}(Y/P')\cap\overline{\operatorname{Mov}}(Y/P')\cap\ker\deg=\{0\}.
$$

There is also an explicit nontrivial shear of the actual group. The classes $A,B,d_1,\ldots,d_6$ form a basis of $N^1(Y/P')_{\mathbb R}$. The map $b$ is an isomorphism outside the six old fibers, whose union has codimension two in $X_P$. Hence any divisor on $Y$ differs from the pullback of its pushforward on the smooth $X_P$ by a combination of the twelve vertical components. This gives the claimed spanning set after dropping the base pullbacks. To test independence first use a smooth generic (or smooth general closed) fiber, of degrees $(2,2)$ on $(A,B)$, and an unmodified opposite-ruling line, of degrees $(1,0)$. These force both horizontal coefficients to vanish. The above component tests then force all vertical coefficients to vanish. This proves the assertion in the contracted-curve numerical space.

On $X_P$ the two projections remembering $x$ and $y$ induce generic quadratic conjugations $i_1,i_2$. Each is a pseudo-automorphism. The locus where a projection has a line as its fiber is a finite union of lines in the threefold, and away from it conjugation is regular for a finite flat quadratic cover. For the latter claim one may use the binary quadratic equation on the complementary $\mathbb P^1$ with no identically zero fibers. The relative divisor formulas there are

$$
i_{1*}A=A,\quad i_{1*}B=2A-B,\qquad
i_{2*}A=-A+2B,\quad i_{2*}B=B.
$$

Indeed the residual to $y=y_0$ in $F(x,y_0)=0$ has class $2A+H-B$ and is its conjugate, and interchanging $x,y$ gives the second pair. A general fixed $y_0$ avoids the finitely many parameters of opposite ruling lines and gives the two generically simple sections of this divisor cycle. The formulas ignore only the base twist after taking the relative class.

The generic conjugations give birational maps of $Y$ over $P'$. They are pseudo-automorphisms. One direct verification works for any birational self-map over the base of a smooth model with $K_Y\sim_{\mathbb R,P'}0$. On a common smooth resolution with projections $p,q$, choose compatible canonical divisors and write $K_M=p^*K_Y^{(p)}+F_p=q^*K_Y^{(q)}+F_q$. Both discrepancy divisors are effective with precisely the exceptional primes as support. Their difference is numerically trivial over $P'$. The birational negativity lemma over $p$ applies to $F_q-F_p$, which is anti-nef over $p$ and has effective $p$-pushforward. It gives $F_q-F_p\ge0$. Reversing the projections gives equality, so no divisor on either model is contracted by the map. The same implication follows from the very-exceptional negativity lemma in §3 for a birational morphism. All the hypotheses hold for $Y$.

Modding out the $d_i$ recovers the matrices just computed on $X_P$. Indeed $b$ only has the $U_i,V_i$ as exceptional primes, and a pseudo-automorphism over $P'$ permutes these two components above each $E_i$. Pushforward of a nonexceptional strict transform agrees with the old conjugation at its generic point. To determine the remaining coefficients, localize over the generic point of $E_i$. The model there is a regular proper surface over a DVR with reduced two-component fiber. The induced map and its inverse contract no prime curve, as such a curve would close to a contracted prime divisor of $Y$ (horizontal divisors are also preserved). Hence the induced map is an isomorphism of these surfaces. For instance in the normalized graph a curve contracted by the first projection cannot map onto a curve by the second, by the inverse no-contraction condition. It cannot map to points under both since the graph is in the fiber product and normalization is finite. Both projections are therefore proper, quasi-finite and birational to normal surfaces, hence isomorphisms.

The first conjugation fixes $R_i$, the only fiber component dominating the $x$-line, and hence fixes $L_i$. The second exchanges $L_i,R_i$. Indeed both project isomorphically to the $y$-line, and at a general $y$ the two distinct roots of the binary quadratic are exchanged by conjugation. This can be checked where that quadratic cover is finite étale, before any small modification. On the two components the respective $(A,B)$ degrees are $(0,1)$ and $(2,1)$. Comparison with these degrees gives, writing $D_0=\sum_i d_i$,

$$
\begin{array}{c|ccc}
        &A&B&d_i\\\hline
i_{1*} &A&2A-B-D_0&d_i\\
i_{2*} &-A+2B&B&-d_i .
\end{array}
$$

For example, $(2A-B+k_i d_i)\cdot L_i=-1-2k_i$ must equal $B\cdot L_i=1$, so $k_i=-1$ for every $i$. In the second row $(-A+2B+k_id_i)\cdot L_i=2-2k_i$ must equal $A\cdot R_i=2$. The unchanged classes follow from the retained coordinate projections, or from the same component tests.

For $z=aA+bB+\sum_i c_i d_i$, put $h=a+b$. Writing $t=i_{1*}i_{2*}$, direct composition gives

$$
t:(h,a,c_i)\longmapsto(h,a+2h,-c_i-a-h),\qquad
t^2z=z+h\,v,\quad v=4A-4B-2D_0.
$$

This is a genuine infinite-order rank-one shear. Its displacement $v$ has zero degree on *both* generic curves above each exceptional line, because the vertical correction exactly balances the component degrees. Nevertheless $v$ is nonzero on every unmodified opposite-ruling line, where it has degree $4$. Iterating $t^{2n}$ on a relatively ample class with $h>0$ and rescaling by $1/(|n|h)$ puts both limits $v,-v$ in $\overline{\operatorname{Mov}}$. Neither sign is effective, since a degree-zero effective class lies in the span of the $d_i$ and hence vanishes on the untouched lines. They are rational and belong to the rational enlargement. The intersection-matrix obstruction rules out a nonzero effective *vertical movable* direction; the untouched fibers separately prove that the balanced *horizontal* shear direction is not effective. No enumeration of the full group on this net, or of all its chambers, is needed for either conclusion.

## 3. Vertical classes and two-sided lineality in any dimension

**Proposition.** Let $f:X\to S$ be a projective contraction of normal complex quasi-projective varieties with $X$ and $S$ $\mathbb Q$-factorial. Here contraction means surjective with $f_*\mathcal O_X=\mathcal O_S$. Put $M=\overline{\operatorname{Mov}}(X/S)$ and $W=M\cap(-M)$ in the relative Cartier numerical space. A vertical real divisor is a finite signed real sum of primes with proper image in $S$. Call a prime exceptional over $S$ if its image has codimension at least two.

1. If a vertical real divisor $D$ satisfies $[D]\in M$, there exist a unique real divisor $B$ on $S$ and an effective exceptional real divisor $J$ such that $D=f^*B-J$ as actual real Weil divisors. In particular $B$ is effective when $D$ is. This is a necessary condition for movability.
2. If in addition $-[D]\in M$, then $J=0$ and $[D]=0$. In particular $\operatorname{Eff}(X/S)\cap W=\{0\}$, where effectivity is the actual finite effective cone.
3. For equidimensional $f$ there are no exceptional primes, so the conclusion $D=f^*B$ follows from the one-sided hypothesis in part 1. If the relative dimension is positive, degree against a general fiber and $r-1$ factors of a relative polarization is strictly positive on every nonzero class in $\operatorname{Eff}(X/S)\cap M$.

**Proof.** A class in $M$ has nonnegative degree on the very general contracted curves of each prime $G\subset X$ in the precise sense of Birkar's Lemma 3.3. To see this, choose a sequence of finite nonnegative sums of relatively movable Cartier classes tending to it. For every summand choose a multiple whose relative linear system has base locus of codimension at least two. Their base loci cut out a countable union of proper closed subsets of $G$. For each contracted curve in $G$ outside this union (meaning that it is not contained in it), every one of the chosen systems has a local relative section nonzero somewhere along that curve. Restricting to the complete curve gives nonnegative degree. Addition, rescaling and the numerical limit give the assertion. The exceptional set in this argument may depend on $G$ and the numerical class.

For each prime $P\subset S$ which is the image of a component of $D$, provided this image has codimension one, write $G_j$ for *all* prime divisors over the generic point of $P$, with multiplicities $m_j>0$ in $f^*P$. There is at least one, since a multiple of $P$ is Cartier and the inverse image of its generic point is nonempty. Normality makes $P$ Cartier at that generic point, so these generic multiplicities are integers. There are finitely many such primes. Include zero coefficients $a_j=\operatorname{coeff}_{G_j}D$ for components omitted from $D$. Set

$$
b_P=\min_j a_j/m_j,\qquad B=\sum_P b_P P,\qquad R=D-f^*B.
$$

Give all other base primes coefficient zero. Base $\mathbb Q$-factoriality makes $f^*B$ an actual real Cartier divisor. The residual $R$ is vertical. Over every prime $P$, its coefficients on primes dominating $P$ are nonnegative and at least one of them is zero. This assertion concerns generic points; any coefficients of $f^*B$ over higher codimension are retained in $R$. Write $R=R^+-R^-$ with effective parts having disjoint prime supports. Its positive part $R^+$ is **very exceptional** because it is vertical and every base prime is dominated by a prime absent from $R^+$.

Apply Shokurov–Birkar negativity to the divisor $-R=R^--R^+$. Its negative part is $R^+$. On every component of this negative part the divisor opposite to $-R$, namely $R$, is nef on very general contracted curves by the preceding paragraph, since $[R]=[D]\in M$. Birkar's conclusion is $-R\ge0$. Therefore $R\le0$; its already nonnegative coefficients above generic base divisors must all vanish. The divisor $J=-R$ is effective and exceptional. This proves part 1 including the signs. Every coefficient of $B$ is then uniquely forced by the common ratios above the corresponding base prime, and $J=f^*B-D$ is uniquely determined. Positive input coefficients give $b_P\ge0$. The result used here is Caucher Birkar, *Existence of log canonical flips and a special LMMP*, Publ. Math. IHÉS **115** (2012), Definition 3.1 and Lemma 3.3, pp. 333–335. The proof of Theorem 3.4 in the same paper also explicitly uses the implication from limits of movable divisors to the very-general-curve hypothesis. [Primary source](https://www.numdam.org/article/PMIHES_2012__115__325_0.pdf)

Apply part 1 also to $-D$ when $[D]\in W$. Its base divisor is $-B$ since the generic ratios for $D$ were proved equal. Thus $D=f^*B-J$ and $-D=-f^*B-J'$ with $J,J'\ge0$. Addition gives $J+J'=0$, proving the first claim of part 2.

For generic relative dimension $r>0$, fix an $f$-ample divisor $H$. The functional

$$
\lambda_H([D])=D|_{X_\eta}\cdot H|_{X_\eta}^{\,r-1}
$$

is well-defined on the relative numerical space, since the same intersection is the degree on a complete-intersection curve cycle of a general closed fiber, up to a positive multiple after taking very ample powers. The degrees agree by generic flatness and constancy of intersections on an open base, or by pushing $D H^{r-1}$ to the base. It is nonnegative on $M$, since a movable linear system has an effective restriction to the generic fiber and degrees pass to limits. It is positive on each horizontal effective prime and zero on vertical primes. A class in $\operatorname{Eff}\cap W$ has degree zero since both it and its negative are in $M$. Its finite effective representative must therefore be vertical, and the preceding paragraph applies. When $r=0$ every prime is vertical by dimension, and the same conclusion follows immediately. If $f$ is equidimensional a prime over codimension at least two would have a generic fiber of dimension at least $r+1$. This proves part 3. No Calabi–Yau assumption or dimension bound entered the proof.

As a consequence, for a genuine unipotent numerical action $T=I+N$ preserving $M$ with $N^2=0$, every displacement lies in $W$, and so the image of $N$ contains no nonzero effective class under these hypotheses. Indeed for any $z\in M$, both limits $\lim_{n\to\pm\infty}T^n z/|n|=\pm Nz$ lie in $M$. The cone $M$ spans the numerical space because it contains the relatively ample cone. As $W$ is a subspace, the assertion follows on all vectors. In particular this obstruction to an ordinary effective domain cannot be produced by placing either sign of a nontrivial rank-one shear direction in the effective cone on a $\mathbb Q$-factorial base.

### An independent intersection proof in the equidimensional projective case

Suppose $X,S$ are projective, $n=\dim S\ge1$, $r=\dim X-\dim S\ge1$, and $f$ is equidimensional. Choose very ample $H$ on $X$, $A_S$ on $S$. Over a fixed prime $P$ write $f^*P=\sum_i m_iG_i$ with all $m_i>0$. Put

$$
Q_{ij}=G_iG_jH^{r-1}f^*A_S^{n-1},\qquad
\ell_i(D)=DG_iH^{r-1}f^*A_S^{n-1}.
$$

The last $n-1$ base sections cut the image of $G_i$ to points, so $\ell_i$ tests contracted curve cycles. For a movable divisor, choose a relative multiple and base twist with no fixed prime and a member avoiding $G_i$. Intersection with $G_i$ is effective; the other factors are nef and base twists contribute zero by the projection formula and $\dim f(G_i)=n-1$. Thus $\ell_i\ge0$ on $M$. For $i\ne j$, $Q_{ij}\ge0$ and $Q_{ij}>0$ if their intersection dominates $P$. The latter follows because distinct $\mathbb Q$-Cartier primes have proper intersection of pure codimension two where they meet, and general hyperplane cuts have positive degree on the components dominating $P$. The graph with these positive weights is connected. If it split, no intersections between the two groups could meet a general fiber over $P$; both groups dominate $P$ and cover that fiber, contradicting connectedness. Components above distinct base primes have zero mutual intersection in this weighted matrix because their common image has dimension at most $n-2$.

The vector $m=(m_i)$ satisfies $Qm=0$ since $\sum_i m_iG_i=f^*P$ pairs to zero with the contracted curves used in every $\ell_i$. For $a=(a_i)$ this yields the exact identity

$$
a^{\mathsf T}Qa=-\sum_{i<j}Q_{ij}m_im_j
\left(\frac{a_i}{m_i}-\frac{a_j}{m_j}\right)^2 .
$$

Its kernel is $\mathbb Rm$. For a signed vertical movable-limit divisor $D$, take its coefficients $a_i$ over this $P$. The cross terms from other primes vanish as above, so $Qa=(\ell_i(D))_i\ge0$. Since $m^{\mathsf T}Qa=0$ and all $m_i>0$, one has $Qa=0$. Hence $a_i/m_i$ is constant for each $P$ separately. This proves actual divisor descent in the equidimensional case independently of the cited negativity lemma and explains the explicit two-component matrix in §2.

## 4. A conditional passage from a weak domain to an ordinary one

Let $V$ be a finite-dimensional rational vector space extended to $\mathbb R$, let $\Gamma$ act faithfully preserving a full lattice, and let $C\subset V$ contain a full-dimensional rational polyhedral **weak domain on this same cone**. Denote it by $\Pi$. Suppose $C\cap(-C)=\{0\}$. This last condition excludes linear subspaces through the origin in $C$; affine lines in its interior and nonzero lineality of its closure are allowed. Then $C$ has an ordinary rational polyhedral domain in the sense of Li's Definition 3.3.

The cone $\Pi$ is pointed. Its stabilizer $F$ permutes the primitive lattice generators of its finitely many extremal rays, because both an element and its inverse preserve the lattice. The generators span $V$, so this permutation action is faithful, and $F$ is finite. Average a rational positive-definite inner product over $F$ and denote it by $(\, ,\,)$. Choose $u\in\operatorname{Int}\Pi\cap V_\mathbb Q$ outside the fixed subspaces of the finitely many $s\ne1$ in $F$. The solution

$$
\Pi'=\{z\in\Pi:(z,u)\ge(z,su)\ \text{for every }s\in F\}
$$

is a rational polyhedral cone. All its inequalities for $s\ne1$ are strict at $u$, by positive definiteness, $F$-invariance and $su\ne u$. In particular it has nonempty interior. For each $z\in\Pi$ select a maximizer of $(z,su)$; applying its inverse to $z$ places it in $\Pi'$. Thus $F\Pi'=\Pi$ and $\Gamma\Pi'=C$. An interior point of $\Pi'$ satisfies each of its nonconstant inequalities strictly. A point of $s\Pi'$ satisfies $(z,su)\ge(z,u)$. Consequently $s\Pi'\cap\operatorname{Int}\Pi'=\varnothing$ for $s\in F-\{1\}$. For $\gamma\notin F$, use $\gamma\Pi'\subset\gamma\Pi$ and $\operatorname{Int}\Pi'\subset\operatorname{Int}\Pi$ with the original weak separation. This also proves the new setwise stabilizer trivial. The zero-dimensional case has trivial faithful group and needs no cut.

For the standard $\mathbb Q$-factorial numerical action an invariant lattice can also be seen directly. Use the additive group of numerical classes of **integral Weil divisors**, each of which is $\mathbb Q$-Cartier. It contains all Cartier classes and is stable under strict transforms and their inverses. For finite generation, take a projective resolution $p:\widetilde X\to X$ and a smooth projective compactification $\overline X'$ of $\widetilde X$ (use $\widetilde X$ itself if $X$ is projective). Every Weil divisor on $X$ is the pushforward of the restriction of a divisor on $\overline X'$. If a divisor $F$ on $\overline X'$ has zero first Chern class, write $F'=F|_{\widetilde X}$. Then $p^*p_*F'-F'$ is exceptional and numerically trivial over $p$; birational negativity in both signs makes it zero. Thus $p_*F'$ has zero class over $S$, by the projection formula using a curve on $\widetilde X$ dominating any chosen complete contracted curve on $X$. Such a curve is obtained by relatively ample hyperplane cuts above the chosen curve. Consequently the Weil numerical group is a quotient of a subgroup of the finitely generated group $H^2(\overline X',\mathbb Z)$. It is finitely generated, contained in $V_\mathbb Q$ and spans it, hence is a full lattice. This argument needs only the standard strict-transform action on the $\mathbb Q$-factorial numerical space. Li, §2.1 and Definition 3.3, gives the group action and exact weak-domain clauses. [Primary source](https://arxiv.org/html/2309.04673v1)

For the actual effective movable cone $C=M\cap\operatorname{Eff}(X/S)$ of §3, one has $C\cap(-C)\subset\operatorname{Eff}\cap W=\{0\}$. It is full-dimensional since ample rational classes have effective representatives after powers and base twists. A weak domain covering $C$ by lattice-group translates has full dimension automatically because countably many proper linear subspaces cannot cover its nonempty interior. Thus on a $\mathbb Q$-factorial base the existence of a weak rational polyhedral domain **on the actual effective movable cone** suffices for an ordinary domain on it. The argument also applies directly to the effective nef cone if a weak domain on that cone is given, since a nef cone in the contracted-curve space is pointed. Li's 2023 weak statements for the rational enlargement do not supply the required effective weak domain. A weak effective domain in general, the arbitrary-base bridge, the general nef and movable conjectures and the two finiteness assertions remain unpaid.

## Next test

Keep the source smooth and take the product of the frozen universal family with the projective small resolution $T_0\to Q_0$ of the quadric cone from round one, over $\mathbb P^8\times Q_0$. This replaces the $\mathbb Q$-factorial base while retaining an actual deck translation. Determine the full relative numerical lattice, whether both signs of the small-resolution class are effective movable, and whether every generic automorphism descends through the purely transcendental extension supplied by the rational $Q_0$. This will distinguish genuine effective lineality transverse to a shear from a shear whose displacement itself becomes effective. The conclusion of §3 uses base $\mathbb Q$-factoriality precisely when forming the real Cartier pullback of $B$.

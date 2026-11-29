# Actual geometric obstructions to two stronger cone-conjecture formulations

**First exact result.** There is an actual connected complex projective klt log-Calabi–Yau sixfold X=Z×Y with rational boundary, where Y is the quadric threefold cone and Z is its smooth projective small resolution. The coefficient-preserving pseudo-involution induced by exchange on Z×Z sends an effective globally generated Cartier divisor to a prime which is not real Cartier. Even the induced Cartier numerical subspace inside the chosen small model is not invariant. Thus the full pseudo-group does not in general act by strict transform on the Cartier numerical space of a non-Q-factorial source. This example does not prove a model-independent replacement representation for arbitrary sources.

**Second exact result.** For the specified sufficiently general smooth (3,2,2) hypersurface in P2×P1×P1 over P2, the actual finite-sum effective and movable relative cones are {x+y>0} together with zero, while their closed rational hull is {x+y>=0}. The full faithful numerical pseudo-group acts on the slice x+y=1 by t→±t+nd for d equal to one or two. The cone over [0,d/2] is an ordinary rational polyhedral domain on the actual effective cone. The closed rational hull has no ordinary domain, even after passing to a finite-index subgroup, though the whole half-plane is a weak rational polyhedral domain. The actual effective relative nef cone also has an ordinary domain for its own regular group. The exact choice of d is not determined by this historical source or approval.

**Exact provenance.** The entire original 19072-byte round001 manuscript is reproduced below without editing its mathematical text. Its author is /root/mkc_independent. The different author /root/mkc_triple_formulation_review_r17 has now fully checked both propositions and all ten ordered inputs of the specially prepared historical freeze. The exact bound review is afedef0168211df33f0bfff9d4de3495e87addc899d2b1c97c455251e4b728d5. Main had read the complete historical source and has now read the complete 13847-byte new report and verified its bindings. The former provenance listing in a review of other conditional theorems did not constitute a separately scoped approval of these examples. Historical statuses and exploratory remarks below remain dated provenance; only the two stated constructions and their proved scoped conclusions are being registered. Subsequent intrinsic Weil-space and exact-index candidates are excluded.

These examples refute stronger formulation choices. They do not refute the intended effective-cone conjecture on Q-factorial sources, and they do not prove its arbitrary-dimensional absolute and relative ordinary A+B+C assertions. The complete parent stays OPEN. This is internal independent review, not external or formal certification.

## Complete historical mathematical source

# Independent round 001 — two formulation tests for the movable cone

**Run.** `ultimate-boss1-20261129`, Boss1. One actual research dispatch. The only prior project mathematics read was the obstacle packet (original mission and its two definition excerpts) and this line's initially empty journal. External sources are identified below. The statements proved here concern B and its comparison versions. The unrestricted corrected cone conjectures and the two conclusions of C are separate questions.

## 1. Failure of the full pseudo-automorphism action on Cartier classes

**Proposition 1.1.** Over the complex numbers there is a normal projective sixfold $X$, an effective rational boundary Δ, and a coefficient-preserving pseudo-automorphism ι of order two such that $(X,Δ)$ is klt, $K_X+Δ\sim_{\mathbb Q}0$, and the strict transform of a basepoint-free effective Cartier divisor is not even real Cartier. On a fixed simultaneous small resolution, the numerical class of that transform is outside the pullback of $N^1(X)_{\mathbb R}$. This disproves the representation premise of the proposed unqualified non-ℚ-factorial version with the full pseudo-automorphism group and the Cartier numerical space, already for an absolute fibration. It is not a counterexample to Li's ℚ-factorial statement.

### The small resolution and a divisor of degree one

Let
$$
 Y=\{xw-yz=0\}\subset\mathbb P^4_{[x:y:z:w:t]},\qquad o=[0:0:0:0:1].
$$
It is an integral normal Gorenstein quadric hypersurface, smooth off the point $o$. Its canonical class is $-3H$ by adjunction, where $H=\mathcal O_Y(1)$. Set
$$
 Z=\{uy-vx=uw-vz=0\}\subset \mathbb P^4\times\mathbb P^1_{[u:v]},
 \quad p:Z\longrightarrow Y,\quad q:Z\longrightarrow\mathbb P^1.
$$
The two rows of the matrix with entries $x,y,z,w$ are proportional to $(u,v)$, so the image is $Y$. For fixed $[u:v]$ its points are $[au:av:bu:bv:t]$, a projective plane. On each of the charts $u\ne0,v\ne0$ this describes a ℙ²-bundle, proving $Z$ is smooth. At every nonvertex point the nonzero row uniquely recovers $[u:v]$, regularly on row charts. Thus $p$ is projective birational, an isomorphism off $o$, and $E=p^{-1}(o)\simeq\mathbb P^1$ has codimension two in $Z$. In particular $p$ is small, and compatible canonical divisors give $K_Z=p^*K_Y$ since the difference is supported on exceptional prime divisors and there are none.

Choose $u_0\in\mathbb P^1$ and let $F=q^{-1}(u_0)$. It is a basepoint-free Cartier divisor and $q|_E$ is an isomorphism, so $F\cdot E=1$. Its image $P=p(F)$ is a ruling plane. If $P$ were real Cartier, $p^*P$ would equal $F$ as a real Weil divisor, by smallness and equality off $E$. But the former has degree zero on the contracted curve, a contradiction. The argument applies to real and therefore to rational Cartier divisors.

### The klt pair and the pseudo-isomorphism

Take six general hyperplanes $H_i\in|H|$. We may choose them to avoid $o$, to meet with simple normal crossings on $Y\setminus\{o\}$, and to have no fourfold intersection on $Y$. These are simultaneous open conditions, by iterated Bertini transversality and dimension. Put $D_Y=\frac12\sum_{i=1}^{6}H_i$, so $D_Y\sim_{\mathbb Q}3H$. The pair $(Z,p^*D_Y)$ is smooth with simple normal crossings boundary of coefficients $1/2$. To see what happens on the singular varieties below, the small crepant equality transfers discrepancies from a smooth model, and does not require a product-singularity assertion.

Set
$$
 X=Z\times Y,\qquad T=Z\times Z,\qquad
 a=\operatorname{id}_Z\times p:T\longrightarrow X.
$$
Let ρ₁,ρ₂ be the projections from $X$ and π₁,π₂ those from $T$. Define the actual divisors
$$
 \Delta=\rho_1^*p^*D_Y+\rho_2^*D_Y,\qquad
 \Delta_T=\pi_1^*p^*D_Y+\pi_2^*p^*D_Y.
$$
The sixfold $X$ is normal because it is smooth over $Y$ via the second projection, and it is Gorenstein with $K_X=\rho_1^*K_Z+\rho_2^*K_Y$ up to compatible choices of canonical divisors. Hence $K_X+\Delta\sim_{\mathbb Q}0$. The map $a$ is projective and small with exceptional locus $Z\times E$ of codimension two. It satisfies $K_T+\Delta_T=a^*(K_X+\Delta)$. The product boundary on smooth $T$ is simple normal crossings with every coefficient $1/2$, since local coordinate hyperplanes from different factors are transverse. The pair on $T$ is klt. Every divisorial valuation over $X$ can be computed on a model dominating $T$, and the crepant identity gives the same log discrepancy, proving that $(X,\Delta)$ is klt.

Let $s:T\to T$ exchange the identical factors and put $\iota=a\circ s\circ a^{-1}$ as a birational map. Its square is the identity. On
$$
 U=(Z\setminus E)\times(Y\setminus\{o\})\subset X
$$
it is the ordinary factor exchange under $p:Z\setminus E\simeq Y\setminus\{o\}$. The complement is $(E\times Y)\cup(Z\times\{o\})$, with codimensions two and three. Hence ι is an isomorphism between big opens, in both directions, and the generic point of every prime divisor is accounted for. The two sets of boundary components are exchanged term by term with the same coefficient $1/2$. This gives equality $\iota_*\Delta=\Delta$ as a divisor, including its coefficients. The map is nonidentity as it exchanges the two generic coordinates.

### Numerical obstruction and precise reach

The effective Cartier divisor $L=\rho_1^*F$ is globally generated, hence belongs to both actual effective nef and movable cones. Its strict transform is $\rho_2^{-1}(P)$ as a prime Weil divisor; this follows by exchange on $U$ and closure. Its strict transform on $T$ is $\pi_2^*F$. For any point $z_0\in Z$,
$$
 (\pi_2^*F)\cdot(\{z_0\}\times E)=1,
 \qquad (a^*M)\cdot(\{z_0\}\times E)=0
 \quad\text{for all }M\in N^1(X)_{\mathbb R}.
$$
Thus the transform on $X$ cannot be real Cartier, by smallness of $a$, and even its numerical class on $T$ cannot equal the pullback of a Cartier numerical class on $X$. In particular $X$ is non-ℚ-factorial. Upstairs $s$ acts on $N^1(T)$ but fails to preserve its downstairs subspace. Passing to a small ℚ-factorialization therefore does not repair the given action on $N^1(X)$. One can pose a different conjecture on a specified group preserving the downstairs Cartier space or on a larger invariant divisor space. This example imposes that choice and proves neither corrected conjecture in general.

**External check.** Faenzi–Stipins, *A small resolution for triple covers in algebraic geometry*, §2, pp. 2–3, give these projective incidence equations and their exceptional fibre. The product and the Cartier numerical obstruction above are explicit deductions. [Author PDF](https://dfaenzi.perso.math.cnrs.fr/publis/FS.triple_covers.pdf). Li, *On the relative Morrison–Kawamata cone conjecture (II)*, arXiv:2309.04673v1 (2023), Conjecture 1.1, §2.1 and Definition 3.3 specify the rational hull, the ℚ-factorial group action and weak/ordinary convention. [Fixed version](https://arxiv.org/html/2309.04673v1).

## 2. A smooth algebraic relative model with infinite shear

**Proposition 2.1.** For a general smooth hypersurface $X\in|\mathcal O(3,2,2)|$ of $V=\mathbb P^2\times\mathbb P^1\times\mathbb P^1$ and the projection $f:X\to\mathbb P^2$, with Δ=0, the faithful full pseudo-automorphism group over the base has an infinite shear subgroup. In rank-two relative Cartier coordinates $x,y$ the following are the actual cones:
$$
 C_B=\{x+y>0\}\cup\{0\},\qquad
 \operatorname{Mov}_+=\overline{\operatorname{Mov}}=\{x+y\ge0\}.
$$
The actual cone $C_B$ has a rational polyhedral ordinary domain for the full numerical group. The closed rational hull has a weak domain but no ordinary domain, even if ordinary is weakened to disjoint interiors for every nonidentity numerical element. Thus any extrapolation requiring an ordinary domain on the rational hull of every relative movable cone fails for a smooth projective Calabi–Yau threefold. Li's weak alternative and the actual effective version survive this example.

### Fibration, Picard group, and relative curves

Write $H,B,C$ for the three hyperplane pullbacks on $X$, in factor order. The linear system is very ample, so general $X$ is smooth and connected by Bertini. Adjunction gives $K_X\sim0$. The Grothendieck–Lefschetz theorem for a smooth ample divisor in a smooth complex fourfold gives $\operatorname{Pic}(X)=\mathbb ZH\oplus\mathbb ZB\oplus\mathbb ZC$. For each point of ℙ², we obtain a bidegree $(2,2)$ equation on the product of the two lines. Its nine coefficients are general cubic forms on ℙ² and have no common zero (at a fixed point this is codimension nine and the base has dimension two). All fibres are nonempty pure curves. They are connected, for example by the sequence of a degree $(2,2)$ Cartier divisor on ℙ¹×ℙ¹ and $H^1(\mathcal O(-2,-2))=0$. The generic fibre is a smooth geometrically integral genus-one curve by generic smoothness and adjunction. The morphism is projective and surjective.

For the projection forgetting the last line, the equation reads $a z_0^2+bz_0z_1+cz_1^2=0$ on $A=\mathbb P^2\times\mathbb P^1$, with three general sections of $\mathcal O_A(3,2)$. They intersect transversally at
$$
 (3h+2b_0)^3=54h^2b_0
$$
points. Over each of them the forgotten whole projective line lies on $X$, giving a curve contracted by $f$ of degrees $(B,C)=(0,1)$. By exchanging the two line factors there are also contracted curves of degrees $(1,0)$. Both conditions are nonempty dense open conditions in the same linear system. Since $H=f^*\mathcal O(1)$ has zero intersection on every contracted curve, these two tests and the absolute Picard calculation show directly that the relative divisor lattice is $\mathbb ZB\oplus\mathbb ZC$, without assuming a general quotient formula. On a smooth fibre the degree is $2(x+y)$ for the class $xB+yC$.

### The two pseudo-automorphisms in codimension one

Off the 54 points just described the projection forgetting the last line is finite flat of degree two. It is proper with finite fibres and its relative equation is a nonzero binary quadratic in every fibre. Equivalently it is finite of constant fibre length two over a smooth base, hence flat, also obtainable from the standard exact sequence for a relative divisor of degree two. A degree-two finite flat cover in characteristic zero has its regular conjugation involution, including over the ramification divisor. The excluded inverse image is a finite union of projective lines (codimension two in $X$), so this involution defines a pseudo-automorphism τ₁ of $X$ over ℙ², with no contracted prime divisor in either direction. Defining τ₂ by the other projection gives the same assertion. Both fix the base.

On the finite open, the inverse image of $a=0$ splits as the divisor $z_1=0$ and its conjugate. At its general point the two roots are distinct (the generic point of $a=0$ has $b,c\ne0$), both with multiplicity one. The divisor $z_1=0$ maps isomorphically to $a=0$, which is integral for general $a$ by Bertini. The other component is its conjugate. The complement has no divisors, hence this divisor identity gives
$$
 \tau_{1*}B=B,\qquad \tau_{1*}C=3H+2B-C.
$$
Similarly τ₂ fixes $C$ and sends $B$ to $3H+2C-B$. Modulo the numerically verified $H$ direction, their matrices on divisors are
$$
 T_1=\begin{pmatrix}1&2\\0&-1\end{pmatrix},\qquad
 T_2=\begin{pmatrix}-1&0\\2&1\end{pmatrix},\qquad
 T_1T_2=I+\begin{pmatrix}2&2\\-2&-2\end{pmatrix}.
$$
Write $s=x+y$. Thus $(T_1T_2)^n(x,y)=(x+2ns,y-2ns)$ for every integer $n$. The shear fixes the rational line $W=\{s=0\}$ pointwise. On $s=1$ write $t=x$. The two reflections act by $t\mapsto2-t$ and $t\mapsto-t$.

### The exact effective boundary

Both $B,C$ are globally generated and effective. Their nonnegative span on the slice $s=1$ is $0\le t\le1$. The two reflections tile the entire real line by its translates (all unit intervals with consecutive integer endpoints). Every transformed linear system remains effective and has no fixed prime divisor, because a pseudo-isomorphism identifies prime divisors and preserves linear equivalence. It follows that “all $s>0$” lies in the actual relative movable cone and in the actual effective cone, allowing finite nonnegative real combinations as in the packet.

Here is the separate test on the missing line. The parameter space of $(2,2)$ equations up to scalar is ℙ⁸. A nonintegral member has a factorization into two nonconstant bihomogeneous forms. For a split $(i,j)+(2-i,2-j)$, the multiplication morphism bounds the dimension of that locus by
$$
 ((i+1)(j+1)-1)+((3-i)(3-j)-1).
$$
The maximum for proper splits is six, attained by $(1,0)+(1,2),(0,1)+(2,1)$ and $(1,1)+(1,1)$ and exchanges. The sets for these finitely many splits are closed, and nonreduced curves are included. The evaluation of the nine cubic coefficients at a fixed base point is a surjective linear map onto a nine-dimensional vector space. Its inverse image of the affine cone of nonintegral equations has codimension at least two. The incidence with ℙ² consequently has dimension at most that of the coefficient parameter space. By upper semicontinuity of fibre dimension for this closed incidence projected from a projective base, a general choice has only finitely many geometric base points with a nonintegral fibre (or none). The all-zero value was separately excluded above. In particular the fibre over the generic point of every irreducible base curve is geometrically integral and reduced.

Every vertical prime divisor on $X$ maps onto a curve in ℙ², since all fibres have dimension one. For an irreducible base curve $D$, its reduced integral general fibre yields exactly one prime divisor over $D$, with multiplicity one in $f^*D$. There are no other prime components over isolated base points. Equivalently flatness follows from equidimensionality with $X$ smooth and base smooth, or from the relative Cartier equation on the ambient trivial surface bundle. Hence the vertical prime equals $f^*D$ as a Weil divisor, and has relative class zero. Any horizontal prime has positive degree on the generic curve. Therefore an effective real combination on $s=0$ contains only vertical components, and so has zero relative class. Negative $s$ is impossible for an effective class. Combining this with the tiling yields exactly the asserted $C_B$. The closure is the closed half-plane, whose rational hull equals itself since the bounding line is rational.

### Full group and its ordinary domains

Let Γ be the faithful image of *all* pseudo-automorphisms over ℙ², with empty boundary. Every such map acts integrally on the relative lattice and preserves the degree $2s$, since its restriction to the smooth proper generic curve is an automorphism. The primitive direction $(1,-1)$ is therefore carried to itself or its negative. The integral point $(0,1)$ is carried to $(m,1-m)$ for some integer $m$. Consequently on $s=1$ every element acts as $t\mapsto\varepsilon t+m$, ε=±1. An element fixing that entire slice is the identity linear map, so the group action there is faithful. It contains $t\mapsto -t$ and $t\mapsto t+2$. Its translation subgroup is $d\mathbb Z$, with $d=1$ or $2$, and composing with $t\mapsto-t$ shows that it consists of all $t\mapsto\pm t+nd$. Thus $0\le t\le d/2$ is an ordinary closed fundamental interval. The cone over this interval,
$$
 \Pi_d=\mathbb R_{\ge0}(0,1)+\mathbb R_{\ge0}(d/2,1-d/2),
$$
is contained in $C_B$, covers the entire cone with its translates, has trivial setwise numerical stabilizer, and a nonidentity translate meets no point of its relative interior. Determining which of the two indices occurs is unnecessary for the existence assertion.

Conversely, suppose an ordinary finitely generated cone in the closed half-plane covered that half-plane under Γ. As Γ preserves $s$, covering a nonzero $w\in W$ requires the cone itself to contain a nonzero $w'\in W$, hence a boundary ray. It also contains points with $s>0$. Its section $I$ by $s=1$ is an interval, which contains an entire right or left ray by addition of nonnegative multiples of $w'$ to one point. The interiors of $I$ and $I+2$ overlap in a nonempty open interval. In the cone these give points in the interiors of the cone and its translate by the nonidentity shear $T_1T_2$, contradicting disjointness. This argument uses the full group for the coverage assertion and one exhibited member for the contradiction. The half-plane itself is rational polyhedral, generated for example by $(1,-1),(-1,1),(0,1)$, and is a weak domain with stabilizer all of Γ. Every finite-index subgroup still has a nonzero translation by taking a power of the exhibited shear, and the same reasoning rules out an ordinary closed-half-plane domain for it.

As a check on A in this example alone, the two contracted curves of degrees $(1,0),(0,1)$ force the relative nef cone to be $\mathbb R_{\ge0}B+\mathbb R_{\ge0}C$, and these generators are effective. Its integral numerical automorphism group is trivial or permutes the two primitive generators. The whole cone in the first case or either chamber cut by $x=y$ in the second case gives an ordinary domain.

**Benchmark and attribution.** Kawamata, *On the cone of divisors of Calabi–Yau fiber spaces*, arXiv:alg-geom/9701006, Example 3.8(4), preprint p. 15, constructs this $(3,2,2)$ threefold, its two small projections and their involutions, computes the transformed divisors and displays its marked chambers. Example 3.8(2), preprint p. 14, separately describes the local difference between the effective cone and its closure for a versal $I_2$ degeneration. The relative complete-group interval, the closed-half-plane obstruction and the vertical-effectivity test are derived here; no priority claim is made. [Original preprint](https://arxiv.org/pdf/alg-geom/9701006). The comparison with weak domains uses Li's fixed 2023 Definition 3.3, not a later publication. [Fixed version](https://arxiv.org/html/2309.04673v1).

## 3. Outstanding obligations

The literal non-ℚ-factorial representation premise is disproved by Proposition 1.1. Allowing weak domains on a rational hull and demanding an ordinary one on the actual effective cone are different even in a smooth elliptic example. The threefold in Proposition 2.1 does not disprove the latter: its shear direction has no nonzero effective class on the boundary. Neither proposition settles arbitrary-dimensional A or C or the usual ℚ-factorial B. This work has not undergone independent mathematical review.

A discriminating next question for the strong actual-cone problem is whether a nontrivial shear displacement can itself be represented by a vertical effective movable boundary direction in a projective klt model. Start with a family where special vertical divisors survive $N^1(X/S)$, rather than the equidimensional irreducible-in-codimension-one family above, and test the simultaneous nonzero conditions $w=(g-I)h\in\operatorname{Eff}\cap W$ and $g|_W=I$ against relative numerical equivalence. Merely finding an infinite quotient kernel or a vector in the closure will not answer this question.

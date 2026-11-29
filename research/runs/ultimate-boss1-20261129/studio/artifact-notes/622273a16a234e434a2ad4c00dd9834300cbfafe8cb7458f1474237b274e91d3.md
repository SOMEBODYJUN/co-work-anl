# Independent round 005 — an ordinary chamber over the generic numerical cone

One actual research dispatch. The project inputs were the original obstacle packet, its formulation, and this line’s rounds 003 and 004. The result below concerns the actual effective cone at every real point. Its two conjectural premises are retained. The proof is a candidate for independent verification.

**Theorem 5.1.** Let $f:(X,\Delta)\to S$ be a projective contraction of projective normal complex varieties, with $X$ $\mathbb Q$-factorial, $\Delta\geq0$ a real klt boundary and $K_X+\Delta\equiv_S0$. Put $K=\mathbb C(S)$, $Y=X_\eta$ and $n=\dim Y$. Assume both hypotheses of round 004, Theorem 4.3:

1. Effective klt pairs in dimension $n$ have good minimal models in the sense of Li 2023, §2.2, with the relative real-boundary consequence of his Theorem 2.2.
2. A finite polyhedral cone in the actual $\operatorname{Eff}(Y)$ has translates by actual $K$-pseudo-automorphisms preserving $\operatorname{Supp}\Delta_\eta$ that cover every real class in $\operatorname{Mov}(Y)$. The coefficient-preserving version of this premise also suffices.

For the entire numerical image $\Gamma$ of $\operatorname{PsAut}(X/S,\Delta)$ preserving coefficients, there exists a rational polyhedral cone $D\subset C_B$ such that
$$
 C_B=\overline{\operatorname{Mov}}(X/S)\cap\operatorname{Eff}(X/S)
       =\Gamma D,\qquad
 \gamma D\cap\operatorname{Int}D=\varnothing\quad(\gamma\in\Gamma,\ \gamma\ne1).
 \tag{1}
$$
The same conclusion holds separately for the whole support-preserving numerical group. Each group uses its own chamber. The source, base, connectedness and Cartier-space assumptions above apply throughout.

## 1. A pointed domain in the generic numerical space

Write $V=N^1(X/S)_{\mathbb R}$, $T_{\rm v}\subset V$ for the span of vertical prime divisors, $M=V/T_{\rm v}$ and $N=N^1(Y)_{\mathbb R}$. Write $q:V\to M$, $\pi:M\to N$ and $r=\pi q$ for the quotient and generic restriction. Numerical triviality over $S$ implies numerical triviality on $Y$ by spreading a generic curve and its intersection number to a nonempty open of $S$. All the maps are rational. The closure of any Cartier divisor of $Y$ is a rational Cartier divisor on $X$, so $r$ is surjective. Round 004, §3, constructed a surjection $p:\operatorname{Pic}(Y)_{\mathbb Q}\to M_{\mathbb Q}$ by closing divisors, with vertical ambiguity precisely removed by $q$. For surjectivity restrict any source divisor and close it back. These maps commute with all the actual strict transforms under consideration. Throughout, products of operators are taken in their ordinary order of composition. The set of operators contains both a pullback and its inverse.

By round 004, Theorem 4.3 there is a rational polyhedral $Q\subset C_B$ with $\Gamma Q=C_B=\operatorname{Mov}(X/S)$. In particular $A=r(C_B)$ is convex and exactly the orbit of $r(Q)$ under the numerical image $G_N$ on $N$. It is full-dimensional since $C_B$ contains the relatively ample open cone and $r$ is surjective. The image of the invariant Weil numerical lattice of round 003, Corollary 3.3, is an invariant full lattice in $N$. Rationality of the map ensures discreteness. The cone $\bar A$ is pointed since it is contained in the absolute pseudo-effective cone of projective $Y$. One justification of pointedness is to pull back Cartier classes to a smooth projective resolution after geometric base change. This preserves effectivity and injects the numerical space by lifting curves and taking conjugates over a finite field extension. If both signs of a pullback lie in the pseudo-effective cone, they have zero pairing against all products of ample classes of complementary degree. Differentiating the pairing against a varying ample power and using the Hodge index theorem for divisors on the smooth resolution gives zero numerical class. For curves the degree suffices. The characteristic-zero geometric assertion can be tested on a complex realization.

For $N\ne0$ apply Looijenga, Proposition–Definition 4.1(ii), to the open nondegenerate cone $\operatorname{Int}A$ and $r(Q)$. The latter lies in the rational hull of $\bar A$ because its generators are rational and belong to $\bar A$. The last assertion of the proposition gives that the orbit of this very cone equals the rational hull. Since we already have the actual identity $A=G_N r(Q)$, those two sets coincide **in $N$**. Application 4.14 now gives a rational polyhedral weak chamber in $A$ with closed-translate/interior separation. Its stabilizer is finite, since it permutes the primitive extremal rays of a pointed full-dimensional lattice cone. The finite rational Dirichlet subdivision of round 003, Corollary 3.3, gives an ordinary chamber $P$ for $G_N$ on $A$. We will only use Looijenga on this generic numerical space. If $N=0$, the generic projective variety has dimension zero, so $K(Y)=K$ and a birational self-map over $S$ is the identity. In this case $Q=C_B$ already proves (1). Henceforth $N\ne0$.

Choose rational ray generators $b_1,\ldots,b_e$ for $P$. Every $b_i$ is represented by an effective rational Cartier combination $B_i$ on $Y$. Indeed it comes from an actual effective class on $X$, and a real nonnegative expression in finitely many rational divisor classes with rational sum can be replaced by a rational nonnegative expression in the same classes. This last statement follows by taking a rational point of the rational coefficient polyhedron, or by rational approximation in its minimal face. Denote the cone of actual real effective line-bundle classes in $\operatorname{Pic}(Y)_{\mathbb R}$ by $\mathcal E$.

## 2. A common rational origin for the effective Picard fibres

Let $H=\mathbf{Aut}^0(Y,\operatorname{Supp}\Delta_\eta)$, $P^0=\mathbf{Pic}^0_{Y/K}$, and use $u_D(h)=h^*D-D$ for the polarization homomorphism of a line bundle, extended linearly in its divisor class. The rational auxiliary klt log Calabi–Yau boundary, the abelian variety $H$, and the $K$-isogeny $\psi:P^0\to H^\vee$ in this setup are as in round 004, §§1–3. In particular for the geometric orbit map $j_y:H_{\bar K}\to Y_{\bar K}$, pullback on $P^0$ is $\psi$ independently of $y$, and $\psi u_D=\lambda_{j_y^*D}$. Connected automorphisms act trivially on $P^0$, so $u_D$ depends only on the numerical class after tensoring with $\mathbb Q$. We may work on the compatible small model of round 003, Theorem 3.2, with all cones and groups transported by strict transform. Use a Cartier divisor ample over $S$ there and denote its generic restriction by $D_0$, its numerical class by $b_0$. The orbit map has finite fibres by the isogeny from $H$ to the Albanese translation group. Thus $\lambda=\psi u_{D_0}$ is a polarization. In particular $u_{D_0}:H\to P^0$ is an isogeny over $K$.

Every element of $P^0(K)_{\mathbb Q}$ is an actual rational line-bundle class on $Y$: the inverse of $u_{D_0}$ up to isogeny is defined over $K$, and $h^*D_0-D_0$ for $h\in H(K)$ is an actual line bundle. Conversely a numerically trivial rational class on $Y$ lies in $P^0(K)_{\mathbb Q}$ by the numerical/algebraic comparison up to torsion and geometric base change. These identifications and the injectivity of $\operatorname{Pic}(Y)\to\operatorname{Pic}_{Y/K}(K)$ give
$$
 0\longrightarrow P^0(K)_{\mathbb Q}\longrightarrow\operatorname{Pic}(Y)_{\mathbb Q}
   \longrightarrow N_{\mathbb Q}\longrightarrow0,\qquad
 U_{\mathbb Q}:=\ker(\pi_{\mathbb Q})=p(P^0(K)_{\mathbb Q}).
 \tag{2}
$$
In particular $U$ is finite-dimensional even if $H(K)_{\mathbb Q}$ is not.

Choose a closed point of $Y$ off the union of the supports of all the finitely many $B_i$. Take a geometric point $y$ of it and a finite Galois extension $K'/K$ over which it is defined. All its conjugates avoid the same supports. On $\operatorname{Pic}(H_{K'})_{\mathbb Q}$ the operator $\operatorname{alt}(J)=(J-[-1]^*J)/2$ takes values in $H^\vee(K')_{\mathbb Q}$ and is the identity there. Indeed inversion acts as $+1$ on the numerical quotient, by $\lambda_{[-1]^*J}=(-1)^\vee\lambda_J(-1)=\lambda_J$, and as $-1$ on the dual abelian variety by duality. Define
$$
 \tau(D)=\psi^{-1}\frac{1}{[K':K]}\sum_{\sigma\in\operatorname{Gal}(K'/K)}
                    \operatorname{alt}\!\left(j_{\sigma y}^{*}D\right)
       \quad\text{in }P^0(K)_{\mathbb Q}.
 \tag{3}
$$
The trace is defined over $K$ after clearing denominators, and $\psi^{-1}$ denotes the rational inverse isogeny. Since every orbit pullback on $P^0$ is $\psi$, this is a rational retraction of the first inclusion in (2). Thus $s_0(b)=p(D-\tau(D))$ depends only on $b=[D]_{\rm num}$ and defines a rational linear section $s_0:N\to M$.

Here is the extra property of this section at the boundary. For any $B_i$, let $Z_i$ be the connected kernel of $\psi u_{B_i}$, clearing its denominator. The restriction of $j_{\sigma y}^*B_i$ to $Z_i$ is numerically trivial, and after clearing indices it has a section nonzero at the origin by our simultaneous choice of $y$. It is therefore trivial there, since a nonempty effective divisor has positive degree against an ample power. The same applies after inversion. Hence $\psi\tau(B_i)$ belongs to the annihilator $(H/Z_i)^\vee(K)_{\mathbb Q}$. Round 004, (4), for the single rational generator identifies that subspace with $\psi u_{B_i}(H(K)_{\mathbb Q})$. The rational case in that equation follows from the rational isogeny on the complementary abelian factor.

For $b=\sum t_i b_i\in P$, $t_i\ge0$, put $B=\sum t_i B_i$. With the notation $u_b=u_B$, the positive-semidefinite common-kernel calculation of round 004, (3)–(4), gives
$$
 \sum_{i:t_i>0}u_{B_i}(H(K)_{\mathbb R})=u_b(H(K)_{\mathbb R}).
 \tag{4}
$$
For clarity, the common supporting projector $e$ over $\mathbb Q$ contains every summand on the left. The operator for their positive weighted sum is invertible in the real algebra on $e$ and zero on its complement, so its image is the entire $e$-part on the module of rational points tensored with $\mathbb R$. The reverse inclusion in (4) follows by linearity. This also covers the empty support. Consequently $\tau(B)$ belongs to this image. Round 004, Theorem 4.1, now gives the following actual identity:
$$
        p(\mathcal E)\cap\pi^{-1}(b)
            =s_0(b)+p\,u_b(H(K)_{\mathbb R}) \qquad (b\in P).
 \tag{5}
$$
In particular $s_0(b)$ itself has an effective lift. This construction handles relations among the ray generators of a nonsimplicial $P$ and uses the appropriate fibre when its rank drops.

## 3. A rational positive pairing on the particular relative quotient

Define $\ell=p\,u_{D_0}:H(K)_{\mathbb Q}\twoheadrightarrow U_{\mathbb Q}$, using (2). For $b\in N_{\mathbb Q}$ and any Cartier lift $D$ after scaling, define $S_b=u_{D_0}^{-1}u_D$ in $\operatorname{End}^0_K(H)$. The orbit formula gives $S_b=\lambda^{-1}\lambda_{j_y^*D}$. Thus $S_b$ is Rosati self-adjoint, $S_{b_0}=1$, and $S_{b_i}$ is positive semidefinite. Indeed the orbit line bundle of $B_i$ is effective and hence nef on an abelian variety. The same conclusion for every actual effective class follows by choosing an orbit point away from its support.

The kernel of $\ell$ is invariant under every $S_b$. To see this, take $z\in\ker\ell$. A positive multiple of $z$ is represented by an element of the finite-index group $H_2$ of round 004, Lemma 4.4, which extends to the compatible small model and fixes $T_{\rm v}$ pointwise. Its displacement of the chosen ample class is vertical. That lemma forces its action on all of $V$ to be numerically trivial. Every $D$ lifts to a rational Cartier class on the small model, so $p\,u_D(z)=0$, which is exactly $\ell(S_bz)=0$. Denote the resulting operator on $U$ by $T_b$. Then $T_{b_0}=1$ and
$$
                p\,u_b(H(K)_{\mathbb R})=T_b U.
 \tag{6}
$$
This argument uses the specific evaluation kernel and an ample divisor on a compatible source. Stability of a general numerical quotient under Rosati operators would not follow from semidefiniteness.

There is a rational positive definite scalar product on $U_{\mathbb Q}$ for which every $T_b$ is self-adjoint and the $T_{b_i}$ are positive semidefinite. Here are details of descent of the scalar product. Let $\mathscr A$ be the unital rational algebra generated by the $S_b$, stable under the Rosati involution $\dagger$ since its generators are self-adjoint. It is finite-dimensional. Choose a complex realization of the abelian variety, the polarization, and finitely many rational generators of this algebra. On $\mathscr A$ use the rational pairing
$$
                 (a,c)=\operatorname{Tr}_{H_1}(a^\dagger c).
 \tag{7}
$$
The trace on rational first homology is rational, and $\dagger$ on the complex realization is the adjoint for the positive Hermitian polarization metric. Thus (7) is symmetric and positive definite, and left multiplication by $a^\dagger$ is adjoint to left multiplication by $a$. For a positive semidefinite $S_{b_i}$, left multiplication by it is positive semidefinite too, since $\operatorname{Tr}_{H_1}(c^\dagger S_{b_i}c)\ge0$. The rational module $U_{\mathbb Q}$ is a quotient of a finite direct sum of regular left $\mathscr A$-modules by taking any finite rational spanning set of $U_{\mathbb Q}$. The kernel is stable under the whole involution-stable algebra, hence its orthogonal complement for the sum of (7) is a rational submodule. This complement maps isomorphically onto $U_{\mathbb Q}$ and transfers the asserted properties. If $U=0$, all constructions involving its scalar product and lattice are understood in the zero vector space.

## 4. All actual maps acting trivially on the generic numerical space

Let $\mathcal G$ denote the actual group on the given model (or its conjugate on the compatible model). Let $J$ be the kernel of its action on $N$. Restriction to $Y$ is injective on birational maps over $S$, since they are determined on the function field. Each element of $J$ is **regular on $Y$**. It sends an ample Cartier divisor to a rational Cartier divisor numerically equivalent to it. Suitable multiples are ample Cartier divisors. Smallness identifies their section rings by matching codimension-one inequalities, and their Proj reconstructs $Y$ and the map. Numerical equivalence on $Y$ gives numerical equivalence after base change to $\bar K$ by the conjugate-cycle argument. Hence these regular maps belong geometrically to the stabilizer of the numerical class of an ample divisor. This is a finite-type group, by Brion, Theorem 2.10. Imposing preservation of the boundary support cuts out a closed subgroup. Its identity component is $H_{\bar K}$, since the connected boundary-preserving group already fixes the numerical polarization. It follows that
$$
 J_{\rm tr}:=J\cap H(K)\ \triangleleft\ J,\qquad [J:J_{\rm tr}]<\infty .
 \tag{8}
$$
Here $H(K)$ is intersected with the actual maps extending over $S$. Round 004, Lemma 4.2, gives $[H(K):J_{\rm tr}]<\infty$ as well. These two index statements have different meanings.

The image $\Lambda=\ell(J_{\rm tr})$ is a full lattice in $U$. It spans by (2) and finite index in $H(K)$. It is discrete because each $\ell(h)$ is the projection of the displacement of the **integral** ample Cartier divisor by an actual pseudo-automorphism. Its strict transform is integral Weil, and the image modulo the rational space $T_{\rm v}$ of the invariant Weil numerical lattice is a lattice. In the fibre over $b$ each $h\in J_{\rm tr}$ adds $T_b\ell(h)$ by (6) and fixes the vector space $U$ pointwise.

Write $\rho(j)$ for the linear action of $j\in J$ on $U$. Its image is finite by (8). Conjugating the preceding translations by $j$ gives
$$
 \rho(j)T_b\ell(h)=T_b\ell(jhj^{-1}) .
$$
At $b=b_0$, $T_{b_0}=1$, so $\rho(j)$ preserves $\Lambda$. Substituting the $b_0$ equality back into the formula and using that $\Lambda$ spans shows that $\rho(j)$ commutes with every $T_b$. Average the scalar product of §3 over the finite image of $\rho$ to obtain a rational positive definite $\langle\, ,\,\rangle$. This retains self-adjointness and positivity of the operators, and makes all $\rho(j)$ orthogonal.

There may be no preferred lift of the finite group in (8). Take representatives $R\subset J$ of the cosets of $J_{\rm tr}$, $m=|R|$, and use the rational section
$$
                   s(b)=\frac1m\sum_{j\in R}j\,s_0(b).
 \tag{9}
$$
For each $b\in P$, all terms are projected actual effective classes with the same $b$. Thus $s(b)$ belongs to (5) by convexity. The whole fibre (5) now equals $s(b)+T_bU$. For $k\in J$, write $kj=h_{k,j}j'$ with $h_{k,j}\in J_{\rm tr}$ and $j'\in R$. The representatives $j'$ are permuted as $j$ varies. This shows, as a linear identity on **all** $N$,
$$
 k\,s(b)-s(b)=T_b a_k,\qquad
 a_k=\frac1m\sum_{j\in R}\ell(h_{k,j})\in\tfrac1m\Lambda.
 \tag{10}
$$
It follows by composition and evaluation at $b_0$ that $k\mapsto [x\mapsto\rho(k)x+a_k]$ is a homomorphism. Denote its affine image on $U$ by $F$. It contains translation by every vector of $\Lambda$, has this lattice translation subgroup as a finite-index normal subgroup, and acts isometrically for the chosen scalar product. In the coordinates $s(b)+t$ on $M$ the true action of $k\in J$ is
$$
                  (b,t)\longmapsto (b,\rho(k)t+T_b a_k).
 \tag{11}
$$
Its kernel on $M$ inside $J$ is exactly the kernel of the affine action on $U$, by (11) and evaluation at $b_0$. This discussion has not passed an ordinary domain through a finite-index group.

## 5. A finite simultaneous Voronoi system

**Lemma 5.2.** Let $P$ be a rational polyhedral cone, let $U$ be a rational vector space with rational positive definite product $\langle\, ,\,\rangle$ and full lattice $\Lambda$, and let $b\mapsto T_b$ be rational linear and self-adjoint with $T_b\ge0$ for $b\in P$. Let $F$ be a group of rational affine isometries acting on $U$, containing the translations by $\Lambda$ as a finite-index normal subgroup. Suppose its linear parts commute with every $T_b$. It acts on the fibres $t\in T_bU$ by (11). There is one finite rational linear inequality system in $(b,t)$ whose fibres are the closed Dirichlet cells for these actions, through all rank drops.

*Construction.* Choose $\theta\in U_{\mathbb Q}$ with trivial stabilizer in the faithful affine group $F$. Such a point exists since only finitely many of these affine isometries can carry any fixed compact ball to meet itself. In fact there are finitely many cosets of lattice translations and only finitely many translates from each can do this. The proper affine fixed spaces of those finitely many nonidentities leave rational points in the ball. If $U=0$, $F$ is trivial and $\theta=0$. Put $\mathcal T=F\theta-\theta$, a finite union of rational lattice cosets including $\Lambda$. Each $\delta\in\mathcal T$ gives the homogeneous rational linear inequality
$$
       2\langle t-T_b\theta,\delta\rangle
                    \ \le\ \langle T_b\delta,\delta\rangle .
 \tag{12}
$$
The apparent quadratic term is linear in the variable $b$.

Here is an explicit finite set of $\delta$ sufficient for (12) for **every** $b\in P$. For each rational generator $b_i$ write the rational positive semidefinite quadratic form $\langle T_{b_i}v,v\rangle$ as a finite sum $\sum_j c_{ij}L_{ij}(v)^2$ with $c_{ij}>0$ rational and $L_{ij}$ rational linear. Rational symmetric elimination proves this by completing a square at any positive diagonal entry and taking its positive semidefinite Schur complement. A positive semidefinite matrix with zero diagonal is zero. Take the finite rational fan of closed sign cones of all these $L_{ij}$, adding the signs of a rational coordinate basis so its cones are pointed. For every such cone $\sigma$ choose lattice generators $w_{\sigma 1},\ldots,w_{\sigma d_\sigma}\in\Lambda$ for its real conic hull, for example the primitive generators of its rays. Define the compact zonotope $Z_\sigma=\sum_j[0,1]w_{\sigma j}$ and take
$$
 \mathcal T_0=
 \bigcup_\sigma\left(\{w_{\sigma j}\}_{j=1}^{d_\sigma}
                      \ \cup\ (\mathcal T\cap Z_\sigma)\right).
 \tag{13}
$$
This is a finite subset of $\mathcal T$, since a bounded set meets a finite union of lattice cosets in finitely many points. The finiteness assertion includes nonintegral rational shifts from the finite group.

For any $\delta\in\mathcal T$ choose a sign cone containing it and a representation $\delta=\sum_j c_j w_{\sigma j}$, $c_j\ge0$. Set $\delta_0=\delta-\sum_j\lfloor c_j\rfloor w_{\sigma j}$. Then $\delta_0\in\mathcal T\cap Z_\sigma$ because each original coset is stable by lattice translation. All summands in the decomposition into $\delta_0$ and the repeated $w_{\sigma j}$ lie in the same sign cone. Thus for every pair $v,w$ of summands and each $i$, the square decomposition gives $\langle T_{b_i}v,w\rangle\ge0$. The same holds for every $b\in P$. On adding the finitely tested inequalities for the summands, their right sides sum to at most the right side for $\delta$, while their left sides add exactly. This proves equivalence of the finite and full systems.

*Fibre and coverage.* For a fixed real $b=\sum t_i b_i$ with $t_i\ge0$, the radical is $\ker T_b=\bigcap_{i:t_i>0}\ker T_{b_i}$ by semidefiniteness. It is rational even for irrational positive $t_i$. Taking both signs of each element of $\ker T_b\cap\Lambda$ in (12) forces $t$ to be perpendicular to $\ker T_b$, so $t\in T_bU$. Conversely for $t=T_bx$, (12) says that $\theta$ is at least as close to $x$ as $\theta+\delta$ is for the seminorm with square $\langle T_b v,v\rangle$. The image of $\Lambda$ in $U/\ker T_b$ is a lattice since the kernel is rational. The image of $F\theta$ is a finite union of translates of that lattice, so a nearest orbit point exists in the positive definite quotient. Applying the inverse of an element realizing this point gives a member of the cell, using that $\rho(F)$ preserves both the form and its radical. This proves coverage for every real fibre, including $b=0$.

*Separation.* For an affine element $k$ with $\delta=k\theta-\theta\ne0$, its translated cell consists of points at least as close to $k\theta$ as to $\theta$ in this same seminorm. A point in both cells therefore satisfies equality in (12) for this $\delta$. This is a proper linear hyperplane on the ambient $(b,t)$-space because its coefficient on $t$ is the nonzero functional $2\langle\,\cdot\,,\delta\rangle$. In particular the common set cannot meet the ambient interior of the first cell. This conclusion does not require the stabilizer on a degenerate *individual* fibre to be trivial. ∎

## 6. Vertical classes and the ordinary domain

Apply Lemma 5.2 to $P,\Lambda,U,T_b,F$ from §§1–4. Let $D_M$ be the cone of $s(b)+t\in M$ with $b\in P$ and (12) for the finite set (13). This is rational polyhedral. For each $b\in P$ the inequalities themselves force $t\in T_bU$, so (5), (6) and (9) imply that every point of $D_M$ lifts to an **actual** effective line-bundle combination over $K$. Close an effective representative on $X$ to obtain an actual effective real Cartier combination there by $\mathbb Q$-factoriality. Any other lift in $V$ differs by $T_{\rm v}$, and both signs of every vertical class are actual effective classes over $S$ by round 003, Theorem 3.2, Step 1 (add pullbacks of effective base Cartier divisors). We have proved
$$
             W=q^{-1}(D_M)\ \text{is rational polyhedral and }\
             W\subset\operatorname{Eff}(X/S).
 \tag{14}
$$
The preimage is polyhedral with rational data because $q$ is rational, including both signs of its kernel. No assertion that it is contained in the *movable* cone has been used here. Li 2023, Lemma 2.5(2), applied with the identity subgroup and the effective cone $W$, now gives a rational polyhedral cone
$$
                 D^{\rm w}=W\cap\operatorname{Mov}(X/S)=W\cap C_B .
 \tag{15}
$$
One may use the rational auxiliary pair from round 004 to apply this lemma. Its hypothesis on good minimal models is exactly premise 1. Thus the full finite system for $D^{\rm w}$ consists of the base facets, the common finite comparisons (13), and the finitely many movable cut facets provided by (15).

For $x\in C_B$, move $r(x)$ to $P$ with an element of $G_N$ and take an actual lift of that element in $\mathcal G$. The resulting $q(x)$ belongs to the fibre $s(b)+T_bU$ since it is effective. Lemma 5.2 supplies an element of $F$ sending it into $D_M$, and definition of $F$ supplies an actual lift in $J$. Both operations preserve $C_B$. This proves $\Gamma D^{\rm w}=C_B$. The cone $D^{\rm w}$ is full-dimensional in $V$, since the countable invariant-lattice group $\Gamma$ covers a cone containing an open subset and a countable union of proper subspaces cannot contain that subset.

Suppose that a numerical translate of $D^{\rm w}$ meets its interior and choose an actual representative $g$. The open mapping property of $r$ shows that an interior point of $D^{\rm w}$ maps to an interior point of $P$. Its membership also in $gD^{\rm w}$ would contradict the ordinary separation of $P$ unless $g\in J$. If this element of $J$ has nontrivial affine image $k\in F$, the equality hyperplane of Lemma 5.2 pulls back to a proper hyperplane on $V$, by surjectivity of $q$ and the nonzero coefficient on $U$. The chamber is on one closed side and its translate on the other. This contradicts membership in the interior. Finally if $k=1$, (11) gives that $g$ fixes $M$ pointwise. Both $W=q^{-1}(D_M)$ and $C_B$ are then invariant under $g$, so $gD^{\rm w}=D^{\rm w}$. We have proved closed-translate/interior separation up to the setwise stabilizer for the whole numerical group, including its possible vertical action.

For the last finite cut, let $L=C_B\cap(-C_B)$ and $\nu:V\to V/L$. By round 003, Theorem 3.2 and Corollary 3.3, $L$ is rational, fixed pointwise, $D^{\rm w}$ is $L$-saturated, and the numerical group acts faithfully in a lattice on $V/L$. Its stabilizer $E=\operatorname{Stab}_\Gamma(D^{\rm w})$ is finite there by permutation of the primitive rays of the full-dimensional pointed $\nu(D^{\rm w})$. Use an $E$-invariant rational positive definite product $(\, ,\,)_E$ and choose a rational interior point $z$ of that cone fixed by no nonidentity in $E$. Intersect (15) with the finite system
$$
                  (\nu(x),z)_E\ \ge\ (\nu(x),ez)_E\qquad(e\in E).
 \tag{16}
$$
Maximization over $E$ covers the entire weak chamber. Each $e\ne1$ attains a tie only on the proper equality hyperplane for its inequality, while every translate outside $E$ already misses the weak chamber’s interior. The cone (16) has full dimension since its inequalities for nonidentities are strict at $z$ in the quotient. This proves (1), including the trivial setwise stabilizer. Running the argument with the support-preserving group uses its own generic image, its own kernel $J$ and its own finite cuts. Round 004 provides an initial actual cover for each. ∎

## 7. Scope and primary sources

The bounded conclusion is removal of the overlap in round 004, Theorem 4.3 under the same two hypotheses. The finite system (12)–(13) handles every real rank-drop face, (15) accounts for vertical directions constrained by movability, and (16) accounts for the residual stabilizer. Absolute arbitrary-dimensional movable covering and effective good minimal models are still independent open premises. This proof does not settle the unrestricted nef assertion, the general birational finiteness assertions, the non-$\mathbb Q$-factorial Cartier action, or the full parent problem. The research status is conditional and pending nonauthor verification.

- E. Looijenga, *Discrete automorphism groups of convex cones of finite type*, Compositio Math. 150 (2014), Proposition–Definition 4.1 and Application 4.14. They are used for the pointed cone of generic numerical classes in §1. [Primary paper](https://webspace.science.uu.nl/~looij101/conepaper.pdf).
- Z. Li, *On the relative Morrison–Kawamata cone conjecture (II)*, arXiv:2309.04673v1, §2.2 and Lemma 2.5(2). The second item gives the all-real intersection (15) on taking the identity group. Theorem 1.3 and the weak rational-hull conclusions in that version have their own hypotheses and formulations. [Original version](https://arxiv.org/html/2309.04673v1).
- J. Xu, *Homogeneous fibrations on log Calabi–Yau varieties*, Theorem 4.5 and §2 on stabilizers of boundary support, used through round 004 for the geometric connected group and the induced isogeny. [Primary paper](https://arxiv.org/pdf/1611.01804).
- A. Prendergast-Smith, *The cone conjecture for abelian varieties*, J. Math. Sci. Univ. Tokyo 19 (2012), Lemma 4.1 and Theorem 4.3. These identify pullback and Rosati positivity for orbit line bundles on the abelian variety. The passage to the particular relative representation is proved in §3 above. [Primary paper](https://www.ms.u-tokyo.ac.jp/journal/pdf/jms190202.pdf).
- M. Brion, *Notes on automorphism groups of projective varieties*, Theorem 2.10. Applied to the geometric projective generic fibre, it bounds the components of the stabilizer of an ample numerical class. The boundary stabilizer is closed inside this finite-type group. [Author’s paper](https://www-fourier.univ-grenoble-alpes.fr/~mbrion/autos_final.pdf).

Two audit points carry the boundary argument. The retraction (3) must use actual orbit restrictions at points avoiding all chosen effective ray supports, and the descent in (7) uses the invariance of this geometric evaluation kernel. A direct application of Looijenga after quotienting the relative cone by its full closed-cone lineality would bypass both points and would change the actual boundary.

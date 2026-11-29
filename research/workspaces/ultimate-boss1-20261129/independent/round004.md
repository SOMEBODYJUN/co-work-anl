# Independent round 004 — real effective Picard fibres and a relative movable covering

One actual dispatch, using the obstacle packet, this line’s rounds 001–003, and primary literature. The output is an actual all-real-point covering theorem under two explicit hypotheses. Overlap of translates is allowed. Every group element used in the relative covering belongs to the pseudo-automorphism group of the given klt model. The final section identifies what is still needed for a weak domain.

## 1. Effective Picard fibres over the function field

Let $K=\mathbb C(S)$, let $Y$ be geometrically integral normal and projective over $K$, and suppose an effective rational boundary $B_0$ makes the geometric pair klt with $K_Y+B_0\sim_{\mathbb Q}0$. Let $H=\mathbf {Aut}^{0}(Y,\mathrm{Supp}\,B_0)$ and $P=\mathbf {Pic}^{0}_{Y/K}$. Connected automorphisms fix all boundary components individually. Tensoring a group of points or of line bundles with $\mathbb R$ will be written as a subscript $\mathbb R$. Define $\mathcal E_{\rm Pic}(Y)\subset\operatorname{Pic}(Y)_{\mathbb R}$ to be the cone of finite nonnegative combinations of classes of actual effective Cartier divisors over $K$. For an effective real Cartier combination $B=\sum_{i=1}^k b_i B_i$ with $B_i$ effective Cartier, set
$$
 u_B:H(K)_{\mathbb R}\longrightarrow\operatorname{Pic}(Y)_{\mathbb R},
 \qquad u_B(h)=h^*B-B
$$
by extending the actual translation displacements linearly in $h$. They add on products of group elements; the image of a displacement lies in $P(K)_{\mathbb R}$, on which $H$ acts trivially. This follows by rigidity for maps from a connected group to the group automorphisms of the Picard abelian variety. For each integral $B_i$ the map $u_{B_i}:H\to P$ is a $K$-homomorphism of abelian varieties, by the Picard functor and rigidity. For positive irrational coefficients $u_B$ is only the indicated real-linear combination.

**Theorem 4.1.** For every such finite $B$, including the nonbig boundary,
$$
 \{E\in\mathcal E_{\rm Pic}(Y): [E]_{\rm num}=[B]_{\rm num}\}
   = B+u_B\bigl(H(K)_{\mathbb R}\bigr).                                      \tag{1}
$$
For a fixed positive support $I=\{i:b_i>0\}$ the linear image in (1) is constant as the positive real coefficients vary. For each proper support face the same description applies using that face’s own common kernel. No finite generation assumption on $H(K)$ is needed.

*The canonical isogeny and the positive operators.* Xu, Theorem 4.5, gives on $\bar K$ an abelian $H_{\bar K}$ whose action on the Albanese variety is a transitive translation action with finite kernel. For any geometric point $y$ of $Y$, write $j_y:H_{\bar K}\to Y_{\bar K}$ for the orbit map. The homomorphism $j_y^*:P_{\bar K}\to H_{\bar K}^{\vee}$ is independent of $y$: the map from $H$ to the Albanese induced by its action is the translation part of the action, and changing $y$ changes the orbit map to the Albanese only by a translation, which acts identically on its dual. This also follows from rigidity in the connected family of homomorphisms parametrized by $y$. Thus by Galois descent these maps yield a $K$-isogeny $\psi:P\to H^\vee$. The argument uses geometric orbit points, not a $K$-rational point of $Y$.

For an integral effective divisor $D$, choose $y$ outside its support. Then $j_y^*\mathcal O(D)$ has a section which is nonzero at the origin; it is effective, hence nef, on $H_{\bar K}$. Indeed any given curve may be translated so that it is not contained in the effective divisor. Equivariance of $j_y$ and translations gives the identity of homomorphisms
$$
                 \psi u_D=\lambda_{j_y^*\mathcal O(D)}:H\longrightarrow H^\vee ,
                 \qquad \lambda_M(z)=t_z^*M-M.                               \tag{2}
$$
The left side is defined over $K$. Fix a $K$-polarization $\lambda:H\to H^\vee$ and set $T_i=\lambda^{-1}\psi u_{B_i}\in\operatorname{End}^{0}_K(H)$. These are Rosati self-adjoint positive semidefinite. One can see this on the tangent space of a complex realization: under the positive Hermitian form of the polarization, $T_i$ is the Hermitian operator for the Chern form of the nef line bundle in (2). A nef bundle is a limit of ample classes. All finitely many varieties, morphisms and line bundles needed for any such assertion may be spread over a finitely generated subfield of characteristic zero and embedded in $\mathbb C$. The tangent representation of endomorphisms is faithful there. No identification between the whole generic group of $K$-points and complex points enters the proof.

Discard zero coefficients and let $T_*=\sum_{i\in I}T_i$. Positive semidefiniteness gives
$$
 \ker T_{\boldsymbol b}=\ker T_*=\bigcap_{i\in I}\ker T_i,\qquad
 T_{\boldsymbol b}=\sum_{i\in I}b_iT_i                                      \tag{3}
$$
on the complex tangent space. Let $U\subset H$ be the connected common kernel of the homomorphisms $\psi u_{B_i}$, equivalently the connected kernel of their sum. It is an abelian subvariety over $K$. The orthogonal projector $e$ to the image of $T_*$ belongs to $\operatorname{End}^{0}_K(H)$. In fact the action of $T_*$ on rational $H_1$ is semisimple, with rational characteristic polynomial; by the coprime factors $t$ and the nonzero-eigenvalue factor of its minimal polynomial the projector is a polynomial in $T_*$ with rational coefficients. The cases $e=0,1$ are included. We obtain $T_i=eT_ie$. On the $e$-part $T_{\boldsymbol b}$ is positive definite for every strictly positive real coefficient vector on $I$. Its inverse on this part belongs to $e(\operatorname{End}^{0}_K(H)\otimes\mathbb R)e$: apply its characteristic polynomial to the faithful complex realization, or a real polynomial taking $1/t$ on the finitely many nonzero eigenvalues and annihilating zero. Therefore on the possibly infinite-dimensional module $H(K)_{\mathbb R}$ one still has
$$
 T_{\boldsymbol b} H(K)_{\mathbb R}=eH(K)_{\mathbb R}.
$$
This is an algebra identity and requires no topology on that module. As $e$ is self-adjoint, $\lambda(eH)$ is the annihilator $U^\perp=(H/U)^\vee\subset H^\vee$, with images of rational endomorphisms interpreted up to isogeny. Equivalently this is the abelian subvariety image of the symmetric homomorphism $\lambda T_*$. The isogeny from the $e$-factor onto $U^\perp$ admits a rational inverse defined over $K$. Consequently
$$
                   \psi\,u_B\bigl(H(K)_{\mathbb R}\bigr)
                           = U^\perp(K)_{\mathbb R}.                          \tag{4}
$$
In particular this equality holds before any quotient by vertical or relatively numerically trivial classes.

*Necessity for a genuinely real effective divisor.* Express $E=\sum a_j E_j$ with positive real coefficients and effective $K$-Cartier divisors. Choose one geometric $y$ outside the support of every $E_j,B_i$. Since $E$ and $B$ have the same geometric numerical class, their pullbacks to this orbit have the same numerical class. Numerical equality over $K$ implies geometric numerical equality: spread an individual geometric curve to a finite extension and take its conjugate cycle, or use the usual numerical base-change injection. On $U$ the pullback class of $B$ is zero by (3). Every $j_y^*E_j|_U$ is nef with a section nonzero at the origin. Their strictly positive combination is numerically zero, so each is numerically trivial, as follows by testing every curve of $U$. A numerically trivial line bundle on a projective integral variety with a nonzero section is trivial: a nonempty zero divisor would have positive intersection with a power of an ample divisor. Thus each $j_y^*\mathcal O(E_j)|_U$ is trivial. The same applies to the $B_i$.

The real line bundle class $E-B$ lies in $P(K)_{\mathbb R}$. Indeed, numerical equivalence to zero for integral line bundles is algebraic equivalence up to torsion on a geometric projective variety, and tensoring the finite-type Néron–Severi exact sequence with the flat module $\mathbb R$ gives the assertion for actual $K$-classes. More explicitly the kernel of $\operatorname{Pic}(Y)\to N^1(Y)_{\mathbb Q}$ consists of actual $K$-line bundles in $\operatorname{Pic}^{\tau}$, whose multiples are $K$-points of $P$. Actual $K$-line bundles inject into the Picard functor’s $K$-points; this does not require every functor point to be an actual line bundle. The preceding triviality on $U$ gives $\psi(E-B)|_U=0$ in $U^\vee(\bar K)_{\mathbb R}$, hence in $U^\vee(K)_{\mathbb R}$ by injectivity after tensoring. The dual exact sequence for $0\to U\to H\to H/U\to0$ identifies the kernel on $K$-points with $U^\perp(K)$, and flatness preserves the kernel over $\mathbb R$. By (4) and the rational inverse of the $K$-isogeny $\psi$, $E-B\in u_B(H(K)_{\mathbb R})$. When $B=0$, effectivity and intersection with ample classes give $E=0$ directly.

*Attainment.* Conversely let $w=\sum_{j=1}^r c_j u_B(h_j)$ with $c_j\in\mathbb R$ and $h_j\in H(K)$. The integer vertices $\boldsymbol m+\boldsymbol\epsilon$, where $m_j=\lfloor c_j\rfloor$ and $\epsilon_j\in\{0,1\}$, have $\boldsymbol c$ in their convex hull. By additivity of $u_B$ the classes $B+\sum(m_j+\epsilon_j)u_B(h_j)$ are exactly the actual pullbacks of $B$ by the corresponding products of integer powers of the $h_j$. These are effective over $K$ with the same numerical class. Their finite real convex combination equals $B+w$ in $\operatorname{Pic}(Y)_{\mathbb R}$. This proves both inclusions of (1) and the rank statement, using (4). ∎

## 2. Finite-index extension on the given klt model

**Lemma 4.2.** Let $f:X\to S$ be a projective contraction of normal complex varieties with geometrically integral generic fibre $Y$, and suppose that a rational effective klt boundary $B_0$ satisfies $K_X+B_0\sim_{\mathbb Q}f^*D_S$ for a rational Cartier divisor $D_S$. Let $\Delta\geq0$ be a boundary with the same support as $B_0$. A finite-index subgroup of the actual group $\operatorname{PsAut}(Y,\operatorname{Supp}\Delta_\eta)$ extends to coefficient-preserving pseudo-automorphisms of $(X,\Delta)$ over $S$. In particular, the extendable subgroup of $H(K)$ has finite index and gives the same real span as $H(K)$.

*Proof.* First take the finite-index subgroup $G_0$ fixing all horizontal boundary components individually. Its elements preserve $B_{0,\eta}$ with coefficients. Use a nonzero rational $m$-fold top differential $\omega$ with
$$
                  \operatorname{div}_X\omega+mB_0=f^*A_S                   \tag{5}
$$
for a Cartier divisor $A_S$ and a divisible $m$. For $g\in G_0$ extend the function-field automorphism to a birational map over $S$. The ratio $r=g^*\omega/\omega$ has no horizontal divisor: divide by a base top differential over the generic point, and use the pseudo-isomorphism and coefficient preservation on $Y$. Projectivity and geometric integrality of the generic fibre give $r\in K^\times$.

For any normalized divisorial valuation $v$ of $\mathbb C(X)$ centred on $X$, define $g_*v(F)=v(g^*F)$. It still has a centre on $X$, by projectivity over $S$ and because $g$ is the identity on $K$. The order of the $m$-differential at $g_*v$ is the order of $g^*\omega$ at $v$, as seen on smooth models representing the two valuations. The evaluation of a local equation for $f^*A_S$ is the same for $v$ and $g_*v$. The discrepancy formula from (5) consequently gives
$$
          A_{X,B_0}(g_*^nv)=A_{X,B_0}(v)+\frac{n}{m}v(r)
                       \qquad(n\in\mathbb Z).                               \tag{6}
$$
All these discrepancies are positive. Both signs of $n$ imply $v(r)=0$. In particular the whole $G_0$ preserves the log discrepancies for $B_0$ even at the vertical divisorial valuations.

A fixed klt pair has only finitely many exceptional divisorial valuations with log discrepancy at most one: its terminalization extracts them, as in BCHM after Corollary 1.4.3. Take the finite list of proper base centres of the *vertical* ones, together with the base centres of all the vertical primes in $\operatorname{Supp}\Delta$. For each such centre $Z$, all valuations of discrepancy at most one with base centre exactly $Z$ form a finite set. The exceptional ones are on the preceding finite list. A nonexceptional one is a prime of $X$ dominating $Z$ and is an irreducible component of $f^{-1}(Z)$, since it has codimension one and $f^{-1}(Z)$ is proper in $X$. These are finite in number. By (6), $G_0$ acts on each such finite set. Take their simultaneous pointwise stabilizer $G_1$, which has finite index.

For a vertical prime $P$ on $X$, $A_{X,B_0}(P)\leq1$ by effectivity. If $g_*P$ were exceptional for $g\in G_1$, it would be on the finite list and fixed, a contradiction. The same holds for $g^{-1}$. Horizontal prime divisors are never contracted in either direction because the generic map is a pseudo-isomorphism. Thus the extended map is an isomorphism in codimension one on the original normal model. All horizontal boundary components are fixed and all vertical boundary components were explicitly included, giving preservation with the original coefficients. A finite-index subgroup of an abelian group has the same tensor with $\mathbb Q$ and with $\mathbb R$. Apply this to $G_1\cap H(K)$. ∎

## 3. A finite polyhedral covering of all actual relative movable classes

**Theorem 4.3 (conditional, all dimensions).** Let $f:(X,\Delta)\to S$ be a projective contraction of projective normal complex varieties, with $\mathbb Q$-factorial $X$, an effective real klt boundary, and $K_X+\Delta\equiv_S0$. Set $K=\mathbb C(S)$, $Y=X_\eta$, $n=\dim Y$. Assume both of the following.

1. Good minimal models exist for effective klt pairs in dimension $n$ in the sense used by Li 2023, §2.2 and Theorem 2.2: a projective klt pair in that dimension over an algebraically closed field of characteristic zero with effective log adjoint (nonnegative Kodaira dimension) has a good minimal model. Use the corresponding real-boundary relative consequence in Li, Theorem 2.2 and the paragraph after it.
2. There is a finite polyhedral cone $P_\eta\subset\operatorname{Eff}(Y)$ with $G P_\eta\supset\operatorname{Mov}(Y)$, where $G=\operatorname{PsAut}(Y,\operatorname{Supp}\Delta_\eta)$ consists of actual maps over $K$. Here $\operatorname{Mov}(Y)$ is the cone of all finite real combinations of movable Cartier classes, not merely its rational points. The same condition with the coefficient-preserving group is sufficient.

Write $V=N^1(X/S)_{\mathbb R}$ using all contracted curves and let $\Gamma$ be the numerical image of $\operatorname{PsAut}(X/S,\Delta)$ preserving coefficients. Then there exists a rational polyhedral cone $Q$ such that
$$
 Q\subset C_B=\overline{\operatorname{Mov}}(X/S)\cap\operatorname{Eff}(X/S),
 \qquad \Gamma Q=C_B=\operatorname{Mov}(X/S).                              \tag{7}
$$
The same $Q$ also covers for the larger support-preserving group. These equalities concern every real point. They do not assert disjointness of distinct translated interiors.

*Preparation of the pair and the actual target.* By the rational-coefficient and relative numerical-dimension-zero argument of round 003, Theorem 3.2, Step 2, choose a rational effective klt $B_0$ with the same support as $\Delta$ and $K_X+B_0\sim_{\mathbb Q}f^*D_S$. This uses Fujino–Gongyo Theorem 4.9 for projective $X,S$. The generic fibre is geometrically integral and normal in characteristic zero by the contraction hypothesis and generic base change, and its rational log pair is geometrically klt. Every prime divisor on $Y$ is rational Cartier by closing it in $\mathbb Q$-factorial $X$. The generic geometric structure needed in Theorem 4.1 does not require geometric $\mathbb Q$-factoriality.

If $x\in C_B$, take an actual effective real Cartier combination $D$ representing it and choose $\epsilon>0$ small enough that $(X,B_0+\epsilon D)$ is klt. On the very general fibre the rational part $K+B_0$ is rational-linearly trivial and $D$ is effective. Thus the effective good-model hypothesis gives a good minimal model there. For ordinary floors defining Kodaira dimension one may take multiples clearing $K+B_0$; the floors of the remaining effective summand are effective. Li, Theorem 2.2 (including its real-boundary statement), gives a good minimal model over $S$. Its adjoint numerical class is $\epsilon x\in\overline{\operatorname{Mov}}(X/S)$. Li, Lemma 2.1, therefore gives a small $\mathbb Q$-factorial source model dominating that good model, with semiample pulled-back adjoint. On the small model the strict transform of $K+B_0$ is still rational-linearly pulled back from $S$, by the same divisor identity. The strict transform of $D$ consequently has a relatively semiample real numerical class. This is a finite nonnegative combination of classes of semiample rational Cartier divisors, either by the definition of real semiampleness or by decomposing the relatively ample real class on the target of the induced semiample map. Strict transforms of these classes are relatively movable after clearing Cartier indices. Thus $x\in\operatorname{Mov}(X/S)$. Conversely a movable Cartier multiple has a section generically and becomes globally effective after twisting by a sufficiently ample divisor on the projective base; the relative numerical class does not change. Taking finite real sums proves the equality on the right in (7). Restricting a relatively movable system to the generic fibre gives a movable system there, so $x_\eta\in\operatorname{Mov}(Y)$.

*Working in a genuine extension subgroup.* Use the finite-index group $G_1\subset G$ of Lemma 4.2. Choose representatives for the finitely many cosets $G_1\backslash G$. The cone over all their images of $P_\eta$ is contained in the actual effective cone and still covers $\operatorname{Mov}(Y)$ under $G_1$. For each of its finitely many generators, choose finitely many actual effective Cartier generators of an expression in $\operatorname{Eff}(Y)$, enlarging to their cone. This yields a rational cone generated by classes of actual effective $K$-Cartier divisors $B_1,\ldots,B_k$, still covering under $G_1$. Write $D_i$ for their horizontal Weil closures, which are effective rational Cartier divisors on $X$. Let $T_{\rm v}\subset V$ be spanned by classes of vertical primes. It is rational and the whole signed space is contained in actual $\operatorname{Eff}(X/S)$, by the effective base twists of round 003, Theorem 3.2, Step 1.

There is a linear map
$$
 p:\operatorname{Pic}(Y)_{\mathbb R}\longrightarrow V/T_{\rm v}
$$
given by closing divisors. A principal divisor closes to the corresponding principal divisor on $X$ up to a signed vertical divisor. This proves well-definedness and compatibility with each extended pseudo-automorphism. The argument never applies a Rosati operator to an arbitrary quotient. It first proves an equality of real Picard classes in (1) and then applies the same linear map $p$ to both sides.

*Uniform finite generators of displacements.* Let $H_1=H(K)\cap G_1$. Use pullbacks throughout the following calculation; the same orbit is obtained with pushforwards by taking inverses. To $h\in H_1$ associate the tuple
$$
               J(h)=\bigl(p(h^*B_i-B_i)\bigr)_{1\leq i\leq k}
                            \in (V_{\mathbb Q}/T_{{\rm v},\mathbb Q})^k .
$$
It is additive because the connected group acts trivially on $P$. Choose $h_1,\ldots,h_t\in H_1$ with $J(h_j)$ a basis of the rational span of $J(H_1)$. Finite dimension of the numerical space ensures that this is a finite list. Every one of these individual translations already extends to the given coefficient-preserving group over $S$.

Take an arbitrary $x\in C_B$. Use the preceding generic cover and an actual extended $G_1$-element to arrange
$$
 x_\eta=\Big[\sum_i b_i B_i\Big]_{\rm num},\qquad b_i\geq0,
 \qquad B=\sum_i b_iB_i .
$$
Write $E$ for the generic restriction of an actual effective real representative of the moved $x$. Smallness and $\mathbb Q$-factoriality preserve such representatives under the map just used. By (1) and the finite index of $H_1$, the equality $E-B=u_B(z)$ holds in $\operatorname{Pic}(Y)_{\mathbb R}$ for some $z\in (H_1)_{\mathbb R}$. Applying $p$ and expanding $J(z)$ in the finite real basis yields numbers $c_j$ with
$$
 p(E)=p(B)+\sum_j c_j \sum_i b_i\,p(h_j^*B_i-B_i).                         \tag{8}
$$
The coefficients $c_j$ can be arbitrarily large, and the rank of the evaluation can drop on a boundary face. Formula (8) remains an actual identity there by Theorem 4.1. If the numerical generic class is zero, effective $E$ is zero and the class was already in $T_{\rm v}$.

Set $m_j=\lfloor c_j\rfloor$. Apply the true product of the extensions of $h_j^{-m_j}$ to the moved $x$. Translations are additive on the Picard fibre, including for the original $E$: $u_E(h)=u_B(h)$ because $E-B\in P(K)_{\mathbb R}$. Modulo $T_{\rm v}$, (8) now has coefficients in $[0,1]$. Multilinear barycentric interpolation on the unit cube, or its elementary convex hull of vertices, places the result in the image of the following single, fixed rational polyhedral cone:
$$
 P_0=\operatorname{Cone}
 \left\{\left[\left(\prod_{j=1}^t h_j^{\epsilon_j}\right)^*D_i\right]:
          1\leq i\leq k,\quad\boldsymbol\epsilon\in\{0,1\}^t\right\}.
$$
Indeed each vertex gives exactly $p(B_i)+\sum\epsilon_j p(h_j^*B_i-B_i)$, and the same convex weights may be used for every $i$ before multiplying by $b_i$. This displays actual generators of $P_0$ as effective rational Cartier classes on $X$. It follows that $\Gamma(P_0+T_{\rm v})$ contains $C_B$ point by point. The cone $P_0+T_{\rm v}$ is rational polyhedral inside actual effectivity: adjoin both signs of a rational basis of $T_{\rm v}$.

Finally apply Li, Lemma 2.5(2) on the real cone, with the identity subgroup and this ambient effective cone. It gives that
$$
                    Q=(P_0+T_{\rm v})\cap\operatorname{Mov}(X/S)
$$
is itself rational polyhedral. The rational auxiliary pair $B_0$ can be used for this lemma, whose hypotheses only require the given good-model input and klt Calabi–Yau condition. Invariance of $\operatorname{Mov}(X/S)$ and the preceding coverage prove (7). ∎

## 4. A faithful evaluation at one polarizing class

The following is an additional input for attempting to remove overlaps. It is not needed to prove (7).

**Lemma 4.4.** In the projective setup of Theorem 4.3, one may work on the compatible small model $a:X'\to T\to S$ of round 003, Theorem 3.2. Choose $d_0$ a Cartier class ample over $S$ on $X'$, and take the finite-index subgroup $H_2\subset H_1$ fixing $T_{\rm v}$ pointwise in the relative space $V$. For $g\in H_2$, if $(g^*-I)d_0\in T_{\rm v}$, then $g$ acts trivially on all of $V$. Moreover, for any finite family of generic classes lifted from $X'$, the rational span of their displacement tuples together with the $d_0$-coordinate maps injectively by evaluation at that coordinate modulo $T_{\rm v}$.

*Proof.* A finite set of vertical primes spans $T_{\rm v}$ numerically. Each of them has finite orbit since all maps are over $S$ and a fixed proper base centre has only finitely many dominating primes on $X'$. Its pointwise numerical stabilizer has finite index. Put $v=(g^*-I)d_0\in T_{\rm v}$. Because $g^*v=v$, the actual movable cone contains $(g^*)^nd_0=d_0+nv$ for every integer $n$. The closed cone contains both $\pm v$, so $v\in W\cap T_{\rm v}=L$. On this compatible model $L$ maps to zero in $N^1(X'/T)$. Hence $g$ sends the $T$-ample class $d_0$ to a $T$-numerically equivalent ample class; the relative section-algebra argument of round 003, Lemma 3.1 makes $g$ a regular automorphism over $T$. The same iteration now takes place in the relatively nef cone over $S$, which forces $v=0$ by the two signs.

The stabilizer of an interior point of the closed pointed relative nef cone in the invariant numerical lattice group is finite. In detail, the order interval $\{z:d_0+z,\ d_0-z\text{ both nef}\}$ is compact with nonempty interior: unboundedness gives by normalization a nonzero opposite pair in the closed nef cone. A lattice group preserving this interval lies in a compact subgroup and is discrete. For the preserved lattice one can use integral Weil numerical classes as proved in round 003. Finally $N=g^*-I$ satisfies $N^3=0$: the generic connected group fixes generic numerical classes, a class with generically trivial numerical restriction has generic Picard class in $P(K)_{\mathbb R}$ and so its displacement is vertical, and $N$ kills $T_{\rm v}$. A finite-order real unipotent map is the identity. The assertion for rational spans follows by clearing denominators in an additive displacement tuple modulo $T_{\rm v}$ and using the actual product in $H_2$. ∎

For instance the generic polarization $d_{0,\eta}$ induces an isogeny $u_{d_{0,\eta}}:H\to P$, by (2) and the finite orbit stabilizer at a geometric point (its orbit pulls the polarization back amply). Equivalently use Li, Lemma 4.4 and equal dimensions. Lemma 4.4 of the present round implies that if $p(u_{d_{0,\eta}}z)=0$ for $z\in H(K)_{\mathbb Q}$, then $p(u_Dz)=0$ for every generic Cartier $D$, because a multiple of $z$ is an actual element of $H_2$ and $D$ lifts to a divisor on $X'$. Consequently this particular rational kernel is invariant under all the evaluation operators $u_{d_{0,\eta}}^{-1}u_D$. This is a statement about this specified geometric kernel after choosing a compatible model and ample polarization; (1) and (7) did not assume it for an arbitrary quotient.

## 5. Exact remaining obligation and primary references

The all-real-point covering $Q$ in (7) has no separation guarantee. In particular the convex hull of the translated cube vertices can overlap its translates where the linear displacement maps vary with the generic class. A weak domain requires one rational polyhedral cone $D\subset C_B$ with $\Gamma D=C_B$ and, for every $\gamma$, either $\gamma D=D$ or $\gamma D\cap\operatorname{Int}D=\varnothing$. Round 003 upgrades any such weak domain to an ordinary one. Applying the nondegenerate-cone Dirichlet theorem directly to $C_B/L$ would assume away its possible affine lines. Checking that group translates meet on the interior of an ample piece cannot establish the stated boundary coverage or a single convex domain.

A concrete next test is to use the faithful polarization evaluation from Lemma 4.4 to construct rational Dirichlet inequalities for the relative translation subgroup over simultaneous positive semidefinite forms on one rational cone, including all its rank-dropping faces. In a model with a compatible integral pairing the putative inequalities have shape $2\langle t,z\rangle\leq B(z,z)$ for lattice translations $z$, fibre displacement $t$, and varying form $B$. One must produce the actual pairing, control the remaining vertical directions and the other numerical pseudo-automorphisms, and verify that finitely many inequalities suffice over the entire cone. These steps are open here. The generic covering assumption and general effective good-model assumption are also open inputs of Theorem 4.3. The full conjecture, A, ordinary B and both conclusions of C are not established by this report.

- J. Xu, *Homogeneous fibrations on log Calabi–Yau varieties*, Theorem 4.5, preprint p. 7. The source proves the abelian connected group, its isogeny to the Albanese, and its homogeneous description for projective klt pairs with rational-linearly trivial log canonical divisor. [Primary paper](https://arxiv.org/pdf/1611.01804).
- F. Ambro, *The moduli b-divisor of an lc-trivial fibration*, Theorem 4.8, gives the finite étale product description of the Albanese fibration for projective klt log Calabi–Yau pairs. For the connected action itself the proof above uses Xu’s group statement. [Primary paper](https://doi.org/10.1112/S0010437X04001071).
- A. Prendergast-Smith, *The cone conjecture for abelian varieties*, J. Math. Sci. Univ. Tokyo 19 (2012), §3 and Theorem 4.3, for the identification by a polarization and Rosati positivity. Positivity in (2) is also directly the Hermitian positivity of the ample cone and its closure. [Journal paper](https://www.ms.u-tokyo.ac.jp/journal/pdf/jms190202.pdf).
- C. Birkar, P. Cascini, C. Hacon and J. McKernan, *Existence of minimal models for varieties of log general type*, Corollary 1.4.3 and the terminal-model application immediately after it, pp. 10–11 of the preprint. [Primary paper](https://arxiv.org/pdf/math/0610203).
- O. Fujino and Y. Gongyo, *Log pluricanonical representations and the abundance conjecture*, Theorem 4.9 and Remark 4.10, author version pp. 24–25. Numerical-to-linear reduction is as in round 003 and is claimed here for projective $X,S$. [Primary paper](https://www.math.kyoto-u.ac.jp/~fujino/fg-abundance-eprint.pdf).
- Z. Li, *On the relative Morrison–Kawamata cone conjecture (II)*, explicitly arXiv:2309.04673v1, §2.2, Lemmas 2.1 and 2.5(2), Theorem 2.2 and following real-boundary paragraph, §4, Theorem 1.3 and Remark 5.2/Example 5.3. The version’s Theorem 1.3 gives a rational-point covering for terminal total pairs under its hypotheses; Theorem 1.8 concerns a weak domain on $\operatorname{Mov}_+$. Equations (1), (6), and the all-real proof of (7) above are given independently. No theorem from the later JAG version is silently substituted. [Original version](https://arxiv.org/html/2309.04673v1).

These deductions are submitted for nonauthor checking. No external peer review or priority claim is implied.

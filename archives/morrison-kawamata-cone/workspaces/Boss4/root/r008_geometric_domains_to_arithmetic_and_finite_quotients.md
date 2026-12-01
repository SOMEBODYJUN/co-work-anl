# R008: actual descent of an already proved geometric cone domain

Author: `/root` (Boss4), 2026-12-01. Author proof for different-author review, not a registered theorem. This combines [R007](r007_fixed_cones_and_actual_centralizers.md), the actual-kernel and finite-field construction of [relative 001](../relative_bridge/001_rank_two_arithmetic_power.md), and the regular-quotient mechanism of Boss2 R019. Its new proposed scope is arbitrary Picard rank. It does **not** prove the geometric cone conjecture assumed in either theorem.

## 1. Statements and original cones

Throughout, an effective cone consists of finite nonnegative real combinations of classes of actual effective Cartier divisors. No closed-pseudoeffective or rational-hull replacement is implicit. Write
\[
C_A(X)=\operatorname{Nef}(X)\cap\operatorname{Eff}(X),\qquad
C_B(X)=\overline{\operatorname{Mov}}(X)\cap\operatorname{Eff}(X).
\]
An ordinary domain is a rational polyhedral cone covering the stated entire cone under the full faithful actual numerical group, with trivial domain stabilizer and with domain interior disjoint from every different entire closed translate.

**Arithmetic theorem.** Let \(k\) be a characteristic-zero field, let \(\bar k\) be an algebraic closure, and let \(X/k\) be a geometrically integral projective variety. Suppose \(\bar X=X_{\bar k}\) is \(\mathbb Q\)-factorial klt with \(K_{\bar X}\equiv0\). If A holds on \(\bar X\), then A holds on \(X/k\) for \(\operatorname{Aut}_k(X)\). Independently, if B holds on \(\bar X\), then B holds on \(X/k\) for \(\operatorname{PsAut}_k(X)\). The geometric rank is arbitrary, and the entire actual boundary cone is included. The two conclusions use their respective geometric premise; one is not inferred from the other.

**Regular-quotient theorem.** Let \(X\) be complex projective, \(\mathbb Q\)-factorial klt, with \(K_X\equiv0\), and let \(G\subset\operatorname{Aut}(X)\) be finite. Set \(Y=X/G\), and let \(\Delta_Y\) be the actual branch boundary defined by
\(K_X=q^*(K_Y+\Delta_Y)\). Then A(X) implies A(Y,\(\Delta_Y\)), and independently B(X) implies B(Y,\(\Delta_Y\)), in the original actual effective cones and for the full coefficient-preserving groups. No numerical triviality of \(G\), well-clipped hypothesis, or lifting of the full downstairs group is assumed. This theorem makes no unconditional claim for C in arbitrary dimension.

The regular-quotient theorem is being checked against [Gachet, 2026 v4, Question 1.3 and Theorem 1.6](https://arxiv.org/pdf/2504.01753). That manuscript's stated target uses positive rational hulls and a well-clipped hypothesis. The argument here must stand on the actual-group and cone proofs below; neither the broader conclusion nor external novelty is certified by that citation.

## 2. A fixed integral lattice and the actual numerical kernel

For regular automorphisms the Cartier numerical lattice is preserved. For pseudo-automorphisms of a fixed \(\mathbb Q\)-factorial normal variety, use the integral Weil numerical lattice, not an assumed invariant integral Cartier lattice. Its finite generation can be checked on a smooth projective resolution \(p:T\to X\): every integral Weil divisor is the pushforward of its Cartier strict transform. If a Cartier divisor \(D\) on \(T\) is numerically trivial, write
\[
D=p^*(p_*D)+E
\]
with \(E\) exceptional, using the \(\mathbb Q\)-factoriality of \(X\). It is \(p\)-numerically trivial. Negativity in both signs gives \(E=0\), and lifting curves shows \(p_*D\equiv0\). Thus the Weil numerical group is a finitely generated image of the Néron–Severi group of \(T\), contained in the rational Cartier numerical space and spanning it. It is a discrete full lattice. Strict transforms under small self-maps preserve it. This construction is also stable under the Galois actions used below. The rational divisor space is the original Cartier space.

Let \(R\) denote either the actual regular group or the actual small group over the field in question, and let \(N\) be its kernel in this geometric numerical representation. A numerically trivial small map is regular. Indeed it sends the numerical class of an actual ample Cartier divisor to that same ample class. Take a common multiple making its strict transform Cartier. The two complete section rings are the same ring of rational functions by normality and the codimension-one identification. Taking Proj recovers the small map and its inverse as regular morphisms.

The regular numerical kernel has only finitely many geometric connected components. Fix a very ample \(H\). Every graph of a kernel element in \(X\times X\) has the same Hilbert polynomial for \(H\boxtimes H\), since its restriction is numerically \(2H\). The graph locus of isomorphisms is open in the corresponding finite-type Hilbert scheme and has finitely many components. Its identity component is
\[
A=\operatorname{Aut}^0(X).
\]
By numerical-zero abundance and Xu's theorem this is an abelian variety. These statements and formation of the connected group commute with the indicated characteristic-zero field extensions. Consequently \(A(F)\) is normal and of finite index in \(N\) for the \(F\)-rational kernel: two \(F\)-points in one geometric component differ by an \(F\)-point of the identity component. The subgroup is stable under regular or semilinear conjugation, including all cocycle twists inside the kernel.

Sources: [Ambro, Theorem 4.2](https://arxiv.org/pdf/math/0308143); [Jinsong Xu, Theorem 4.5](https://arxiv.org/pdf/1611.01804); [relative 001 and its independent review](../absolute_synthesis/005_review_relative_arithmetic_power.md). Over arbitrary characteristic-zero fields the algebraic assertions can be checked after choosing a finitely generated field of definition and an embedding of its algebraic closure into \(\mathbb C\).

## 3. One common field for all numerical generators

We prove the arithmetic theorem, using either \(R_{\bar k}=\operatorname{Aut}(\bar X)\) or \(R_{\bar k}=\operatorname{PsAut}(\bar X)\) as appropriate. Let \(\Gamma\) be its faithful numerical image on \(V=N^1(\bar X)_{\mathbb R}\), with the lattice of §2. Put \(C=\operatorname{Amp}(\bar X)\) in case A, and \(C=\operatorname{int}\overline{\operatorname{Mov}}(\bar X)\) in case B. These are full-dimensional open cones with pointed closure. Every class of \(C\) is big and effective; in case B it is also closed movable.

The assumed ordinary geometric domain \(\Pi\) is generated by rational vectors of \(\overline C\), and its orbit covers \(C\). Looijenga 4.1 therefore gives \(\Gamma\Pi=C_+\), and comparison with the assumed full actual cover gives
\[
 C_+=C_A(\bar X)\quad\text{or}\quad C_+=C_B(\bar X).             \tag{4}
\]
Looijenga Corollary 4.15 shows that \(\Gamma\) is finitely generated. Choose a finite set of numerical generators and actual maps lifting them. Choose also finitely many actual divisors spanning the geometric numerical space. All these maps, their inverse graphs, and divisors are defined over a common finite Galois extension \(L/k\). Include the coefficients of a projective model for \(X\) and an ample line bundle. The full numerical Galois action factors through \(G=\operatorname{Gal}(L/k)\), since the chosen geometric numerical basis is defined over \(L\).

There is a **single** \(G\)-stable subfield \(L_0\subset L\), finitely generated over \(\mathbb Q\), containing every one of these finitely many coefficients and their finite \(G\)-orbits. Put \(k_0=L_0^G\). The coefficients of the original model and polarization are fixed by \(G\), hence belong to \(k_0\subset k\). They define a projective model \(X_0/k_0\) whose extension to \(k\) is \(X\). The chosen maps are actual regular or small maps of \((X_0)_{L_0}\): the inverse identities and codimension-one isomorphism property descend by faithful field extension. Numerical spaces over algebraically closed extensions identify with the fixed geometric space; the chosen basis makes that identification explicit. The action of \(G\) on \(L_0\) may have a kernel, which is harmless. Its fixed field is exactly \(k_0\).

Now let \(R_0\) be the entire appropriate group of maps of \((X_0)_{L_0}\). Its numerical image is exactly \(\Gamma\): it is contained in the full geometric image and contains every chosen generator. Thus
\[
1\longrightarrow N_0\longrightarrow R_0\longrightarrow\Gamma\longrightarrow1
\tag{5}
\]
is a \(G\)-equivariant exact sequence, where the action on \(R_0\) is the actual semilinear coefficient action. This step prevents the invalid substitution of separately chosen fields for infinitely many generators.

Let \(A_0=\operatorname{Aut}^0((X_0)_{L_0})\). Its group \(A_0(L_0)\) is finitely generated. The algebraic closure of \(\mathbb Q\) inside \(L_0\) is a number field; Lang–Néron over that field gives finite generation modulo the trace, and Mordell–Weil gives finite generation of the trace's rational points. Section 2 makes this group a \(G\)-stable normal subgroup of finite index in \(N_0\). Hence \(H^1(G,N_0)\) is finite for all required twists, by R007 §3. Applying its actual-lift lemma gives
\[
[\Gamma^G:\rho(R_0^G)]<\infty.                                  \tag{6}
\]
Each map in \(R_0^G\) is an actual \(k_0\)-map by Galois descent of its graph and inverse graph, and therefore gives an actual \(k\)-map. Its regular or codimension-one isomorphism property descends as well.

The numerical image \(H\) of \(G\) normalizes \(\Gamma\); it need not lie inside \(\Gamma\). Accordingly apply R007 to the finite extension \(\Gamma H\), exactly as its statement prescribes. Its conclusion and (6) give a rational polyhedral orbit cover of \(C_+\cap V^G\) by actual \(k\)-maps. The full arithmetic group contains this subgroup and preserves the same cone. Once the identification with the arithmetic actual cone is checked below, Looijenga's ordinary refinement for its faithful image proves the arithmetic theorem.

Primary arithmetic source: [Conrad, Lang–Néron, Theorem 7.1](https://math.stanford.edu/~conrad/papers/Kktrace.pdf); [Kahn, a proof of Lang–Néron](https://arxiv.org/abs/math/0703063). No Mordell–Weil assertion is made for \(\mathbb C(S)\) itself.

## 4. The full arithmetic cones, not just their interiors

Finite extension and curve lifting give an injection
\[
N^1(X/k)_{\mathbb Q}\hookrightarrow N^1(\bar X)_{\mathbb Q}
\]
with image \(V_{\mathbb Q}^G\). For surjectivity choose a divisor representative over a finite extension, enlarge to a finite Galois extension, and tensor its conjugate bundles with the permutation descent data. Its norm descends. When the numerical class is invariant the norm's class is the extension degree times that class. This proves the rational equality, regardless of a possible integral descent obstruction.

The same norm argument gives
\[
\operatorname{Eff}(X/k)=\operatorname{Eff}(\bar X)\cap V^G
\tag{7}
\]
under this pullback identification. For a fixed class on the right, choose its finite effective presentation, define all the actual divisors over a finite Galois extension, and average this finite presentation. Norms of the effective Cartier divisors are effective Cartier divisors downstairs. Divide by the finite extension degree in the real cone. No limit or infinite effective sum has been used.

Similarly,
\[
\overline{\operatorname{Mov}}(X/k)
       =\overline{\operatorname{Mov}}(\bar X)\cap V^G.             \tag{8}
\]
For an actual movable Cartier line over a finite Galois extension, tensor all its conjugates. At the generic point of any prime divisor choose in each conjugate system a section not vanishing there; their product does not vanish there. Thus the norm line is movable after scalar extension. Base change of global sections and faithful field extension show it has no divisorial base component already downstairs. Norms therefore average movable generators. Average any convergent sequence of real combinations of such generators to obtain the inclusion from right to left in (8); the reverse inclusion follows by base change. Nefness is equivalent after field extension because all geometric curves are defined over finite extensions and their degree tests descend by summing conjugates. Equations (7)–(8) prove the required equalities for the original \(C_A\) and \(C_B\), including all boundary points. Together with (4), the cone covered at the end of §3 is exactly the desired arithmetic cone. Rational pullback preserves rational polyhedrality and ordinary separation in the corresponding real spaces.

## 5. Proof of the regular-quotient theorem

The finite norm argument makes \(Y\) \(\mathbb Q\)-factorial: for a Weil prime downstairs, a Cartier multiple of its Weil pullback has a local equation simultaneously at the finite fibre, and the norm of that equation makes a positive multiple of the downstairs prime Cartier. The finite discrepancy formula supplies the effective branch divisor, klt singularities and the numerically trivial adjoint. Its coefficients are \(1-1/e\) at the prime divisors with ramification index \(e\).

Let \(R\) be the full actual group upstairs in the chosen case A or B, and let \(\Gamma\) be its faithful numerical image. Conjugation by the actual regular finite group \(G\) acts on the kernel sequence of §2. Its kernel \(N\) has the abelian group \(A(\mathbb C)\) as a stable normal subgroup of finite index. For \(m=|G|\), this group is divisible and its \(m\)-torsion is finite. The second criterion of R007 §3, with all twists, gives \(H^1(G,N)\) finite. Thus
\[
[C_\Gamma(\rho(G)):\rho(C_R(G))]<\infty.                        \tag{9}
\]
This is a finite-index statement, not equality of centralizers. Numerically invisible deck transformations are still included in the actual correction.

Finite pullback identifies \(N^1(Y)_{\mathbb Q}\) with \(N^1(X)_{\mathbb Q}^{G}\). Curve lifting gives nef equality. Norming an averaged finite effective presentation gives actual effective equality. For movable generators, take a member avoiding the generic points of every prime in the relevant finite orbit and form the product of its translates. Equivalently tensor translated bundles and use a power of the finite norm. At each downstairs prime at least one product section avoids all primes lying over it; hence there is no divisorial base component. After averaging approximating sequences, this gives the closed movable equality. Consequently
\[
q^*C_A(Y)=C_A(X)\cap V^G,\qquad
q^*C_B(Y)=C_B(X)\cap V^G.                                      \tag{10}
\]
The coefficient-preserving groups are considered only after these cone identities, which are numerical identities for the underlying varieties.

Every actual regular centralizer element descends to a regular map of \(Y\). Every actual pseudo-automorphism in the centralizer descends to a pseudo-automorphism: take a common invariant dense open where it and its inverse are isomorphisms, and use finiteness of the quotient to preserve the codimension-at-least-two complements. At a prime divisor the map identifies the labelled inertia groups of its preimage primes, so it preserves each ramification index and therefore the actual coefficient of \(\Delta_Y\). It follows that these descended maps belong to the correct coefficient-preserving group, including in the ramified case.

The hypothesis A(X) or B(X) identifies the corresponding actual upstairs cone with \(C_+\) as in (4). R007 gives a centralizer cover of its fixed slice; (9) replaces it by a finite-index image of actual centralizer maps. These descend as just proved. Equation (10) identifies their orbit cover with the entire original actual downstairs cone. The full downstairs group contains these actual maps and preserves the same cone and its Cartier or Weil lattice. Looijenga 4.14 therefore gives the ordinary domain for its full faithful image. This proves the proposed quotient theorem.

## 6. The precise relative use and unpaid target

For \(k=\mathbb C(S)\), this arithmetic theorem can pay the *actual arithmetic generic-fibre cover* hypothesis of [Boss2's generic-cover transfer](../../../state/boss2_generic_cover_transfer_and_relative_dimension_two.md) whenever the matching geometric B theorem is already proved. The other hypothesis, the specified existence of good minimal models for effective klt pairs in the generic-fibre dimension, remains separate. In fibre dimension at most three the archive supplies that input; in higher dimensions it may not be silently removed. The original morphism, boundary, numerical spaces and all the transfer's hypotheses must still be checked in each application.

In particular the product-cover class of absolute 007/007a, once independently approved with its published attribution and actual-cone upgrade, supplies a geometric B premise at arbitrary Picard rank. Combining it with the arithmetic theorem and the Boss2 transfer would cover the corresponding positive-augmented-irregularity geometric generic threefolds, not only their rank-two members. This is a formal ALL of separate theorems, not evidence for the remaining simply connected or zero-irregularity absolute core.

Neither theorem constructs a domain on a general geometric Calabi–Yau variety, proves rationality of a global movable endpoint, supplies good models in arbitrary dimension, or resolves the non-Q-factorial full-PsAut formulation. MKC-ULTIMATE A+B+C remains OPEN. These author manuscripts must receive an exact different-author mathematical review before any new formal hyperedge is bound.

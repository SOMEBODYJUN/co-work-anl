# Fibre degrees, regular quotients and actual effective nef faces

Boss3 informed-a, dispatched round 001. The fixed checkout is `0336d7271112e1aceb9b9f4f917f60813a3be047`, branch `rebuild/research-v2`. The problem is the absolute part of `archives/morrison-kawamata-cone/state/mission_original.md`, with the two formulation documents listed in the RUN packet. The arguments below are submitted for independent mathematical review. They give a bounded-degree finiteness theorem, an equality of actual effective faces, and an obstruction to discarding equidimensionality in the marked finiteness statement.

## 1. What a bounded fibre degree controls

Let \(X\) be an integral normal projective complex variety of dimension \(n\), \(H\) a fixed very ample Cartier divisor, and \(G\) any subgroup of actual automorphisms of \(X\). For the log-pair application one may take the coefficient-preserving group. A contraction here is a surjective morphism \(f:X\to Y\) to a normal projective variety with connected fibres. Take \(d=\dim X-\dim Y>0\). Let \(F_f\) be a general fibre. Write

\[
 c_H(f)=H^{d-1}\cdot[F_f]\in N_1(X),\qquad e_H(f)=H\cdot c_H(f)=\deg_H F_f .
\]

These are the integral numerical class of a curve cycle and its positive integral degree. Over a dense smooth open subset of \(Y\) the family is flat with geometrically integral fibres. Indeed the extension of function fields is regular by Stein factorization and characteristic zero, and geometric integrality spreads over an open subset. Intersections with fixed Cartier divisors remain constant there by flatness, or by the mixed coefficients of the Hilbert polynomial. The curve class is therefore independent of the general closed fibre chosen.

Two contractions define the same marked rational quotient if a birational map of targets commutes with the two maps from \(X\) on a dense open set. For the same marked regular contraction, the change of target is an isomorphism and the maps commute everywhere. Taking \(G\)-orbits also permits precomposition by actual elements of \(G\).

**Theorem 1.** For every supplied \(V>0\), contractions with \(e_H(f)\le V\) give only finitely many marked rational quotients. The equidimensional contractions among them give only finitely many marked regular contractions. Both assertions hold in arbitrary dimension and Picard number. If \(L_1,\dots,L_\rho\) are Cartier divisors whose classes form a real basis of \(N^1(X)_{\mathbb R}\), choose integers \(a_i>0\) for which both \(a_iH+L_i\) and \(a_iH-L_i\) are ample. An upper bound for either count is

\[
             \prod_{i=1}^{\rho}(2\lfloor a_i V\rfloor+1).
\]

**Proof.** The vector of integers \((L_i\cdot c_H(f))_i\) determines \(c_H(f)\). Its coordinates have absolute value at most \(a_i e_H(f)\), by evaluating the two ample classes on the effective curve cycle. This proves the count of possible curve classes.

Let \(g:X\to Z\) be another contraction and choose a very ample Cartier divisor \(A_Z\) on \(Z\). Then

\[
 c_H(f)\cdot g^*A_Z=0
 \quad\Longleftrightarrow\quad
 g\text{ is constant on a general fibre of }f.                 \tag{1}
\]

If the image of the integral projective \(F_f\) has positive dimension, a general hyperplane meets that image properly and nontrivially. Its pullback on \(F_f\) is a nonzero effective Cartier divisor, of strictly positive degree against \(H^{d-1}|_{F_f}\). If the image is a point, the pullback of the line bundle is trivial on that fibre. This also proves (1) when \(g\) is any morphism to a projective variety and the polarization is taken on its image.

Suppose the right side of (1) holds. Write \(T=(f,g)(X)\subset Y\times Z\) with its reduced integral structure. The map \(T\to Y\) is generically finite since its general closed fibre is a point. Its function field is an intermediate extension between \(\mathbb C(Y)\) and \(\mathbb C(X)\), and \(\mathbb C(Y)\) is algebraically closed in \(\mathbb C(X)\). Consequently \(T\to Y\) is birational and \(g\) factors rationally through \(f\). If \(c_H(f)=c_H(g)\), (1) in each direction gives rational factorizations both ways. Their composites agree with the identities by dominance. This proves rational-quotient finiteness.

If \(f\) is equidimensional, every fibre of \(X\to T\) has dimension at least \(\dim X-\dim T=d\). If \(T_y\) had a positive-dimensional component of dimension \(s\), the inverse image of that component in \(X\) would have dimension at least \(s+d\) by the dimension-of-fibres theorem, inside \(f^{-1}(y)\). Thus \(T\to Y\) is proper and quasi-finite. It is finite birational onto normal \(Y\), hence an isomorphism. Every morphism constant on a general \(f\)-fibre therefore factors **regularly** through an equidimensional \(f\). When both \(f,g\) are equidimensional, the two factorizations are regular inverses. This proves the second assertion. The one-sided statement also allows a nonequidimensional \(g\) factoring through an equidimensional \(f\). \(\square\)

Define the reduced degree using the **same fixed** \(H\) after changing the marking,

\[
                  h_{G,H}(f)=\min_{u\in G} e_H(f\circ u^{-1}).       \tag{2}
\]

The minimum exists in the positive integers. The chosen hyperplanes in \(c_H(f)\) can change relative to \(u\), so (2) is expressed in terms of the actual general fibre of the re-marked map. If a \(G\)-stable collection satisfies \(h_{G,H}(f)\le V\) for all its members, choose one realizing \(u\) for each member and apply Theorem 1. This gives finite \(G\)-orbits of rational quotients, and finite \(G\)-orbits of regular contractions within the equidimensional subcollection. Conversely, finiteness of the corresponding orbits implies a uniform bound on (2). A birational change of target leaves the general fibre on \(X\) unchanged over a common dense open. This converse holds for rational-quotient orbits as well. The theorem also applies unconditionally to the stratum cut out by any given \(V\). The existence of one \(V\) for all fibrations of a general klt Calabi–Yau pair remains a separate geometric problem.

## 2. An actual effective nef face without semiampleness

Put \(C_A(W)=\operatorname{Nef}(W)\cap\operatorname{Eff}(W)\), where \(\operatorname{Eff}\) denotes finite nonnegative real sums of classes of actual effective Cartier divisors. Its closed pseudoeffective enlargement is a different object.

**Theorem 2.** Let \(f:X\to Y\) be an equidimensional contraction of relative dimension \(d>0\) between integral normal projective **\(\mathbb Q\)-factorial** complex varieties. Then

\[
                  C_A(X)\cap c_H(f)^\perp=f^* C_A(Y).                \tag{3}
\]

In fact every actual effective real divisor representing a class on the left is the pullback, as an effective real divisor, of an effective nef real divisor on \(Y\). The entire face consists of non-big classes. If \(\dim Y>0\) and \(\rho(Y)=1\), (3) is the exposed rational ray generated by the pullback of any ample Cartier class on \(Y\).

**Proof.** Choose an effective real representative \(D\) for the numerical class on the left. It is nef since nefness is numerical. Every prime divisor dominating \(Y\) restricts to an effective nonzero rational Cartier divisor on a general fibre, with positive \(H^{d-1}\)-degree. The other primes miss the general fibre. Positivity of the coefficients forces every component of \(D\) to be vertical. Equidimensionality gives \(\dim f(E)\ge \dim E-d=\dim Y-1\) for each of these primes \(E\), so each image is a prime divisor \(P\subset Y\).

For the finitely many such \(P\), write \(f^*P=\sum_i m_{Pi}E_{Pi}\), where \(m_{Pi}>0\) and the list includes **all** components above \(P\). This is the pullback of an effective rational Cartier divisor. Every component dominates \(P\) by the same dimension estimate. Write \(d_{Pi}\ge0\) for the coefficient of \(E_{Pi}\) in \(D\), including zero. Define

\[
 b_P=\max_i (d_{Pi}/m_{Pi}),\qquad
 R=f^*\left(\sum_P b_PP\right)-D\ge0.
\]

The residual omits at least one \(E_{Pi}\) over each \(P\). Also \(R\cdot C=-D\cdot C\le0\) for every \(f\)-contracted curve \(C\).

Suppose \(R\) has a nonzero component over \(P\). Choose a general closed \(y\in P\), away from every other listed base divisor. For each \(E_{Pi}\), its fibre over \(y\) is nonempty and pure of dimension \(d\) after restricting to a dense open of \(P\). Each intersection \(E_{Pi}\cap E_{Pj}\) for \(i\ne j\) has fibres of dimension at most \(d-1\) there. These assertions follow from the fibre-dimension theorem and generic flatness on the finitely many integral components. The underlying fibre \(X_y\) is the union of the sets \((E_{Pi})_y\) because \(f^*P\) is a positive Cartier multiple after clearing a denominator. The sets indexed by the omitted components and those indexed by components in the support of \(R\) form two nonempty closed unions. The fibre is connected, so the unions meet at a point \(x\). There is an irreducible component \(V\) of an omitted \((E_{Pi})_y\) through \(x\). It has dimension \(d\) and the dimension bound on pairwise intersections shows that \(V\) is not contained in \(\operatorname{Supp}R\).

Choose an integral curve in \(V\) through \(x\) which meets the complement of \(\operatorname{Supp}R\). For \(d=1\) take \(V\). In larger dimension intersect with \(d-1\) general hyperplanes through \(x\) from a sufficiently ample embedding, cutting the proper closed subset \(V\cap\operatorname{Supp} R\) to dimension at most zero at \(x\), and take a curve component through \(x\). Each prime in \(R\) is rational Cartier on \(X\). At least one component meets this curve at \(x\), and the curve lies in none of them. Its intersection with \(R\) is strictly positive, contradicting relative anti-nefness. Hence \(R=0\).

We have the divisor equality \(D=f^*D_Y\) with \(D_Y=\sum b_PP\) an actual finite sum of effective rational Cartier divisors. Every integral curve on \(Y\) is dominated generically finitely by an integral curve on \(X\), obtained by taking a dominating component and hyperplane sections. The projection formula and nefness of \(D\) imply that \(D_Y\) is nef. Conversely, actual effective nef divisors on \(Y\) pull back to actual effective nef divisors orthogonal to \(c_H(f)\). This proves (3), also when \(Y\) is a point. Pullbacks here have zero top self-intersection because \(\dim Y<n\). The volume of a nef real divisor is its top self-intersection. For \(\rho(Y)=1\), the effective nef cone is generated by an ample Cartier class and pullback is injective by the same curve-lifting argument. \(\square\)

This proof uses actual effectivity and relative anti-nefness over every special fibre encountered. Lehmann's numerical pullback theorem treats pseudoeffective divisors already numerically trivial on **every** contracted curve, while his general-fibre theorem passes to birational modifications and positive parts. Related results on degenerate vertical divisors appear in his Lemma 2.14. Equation (3) works directly with a chosen finite effective representative and a single general-fibre curve test under equidimensionality. [Lehmann, Theorems 1.2–1.3 and Lemma 2.14](https://sites.bc.edu/lehmann/wp-content/uploads/sites/36/2019/12/trivmorph.pdf)

**A boundary covering consequence.** For fixed \(V\), equidimensional contractions to normal projective \(\mathbb Q\)-factorial bases of Picard number one with \(h_{G,H}\le V\) yield only finitely many \(G\)-orbits of exposed actual nef rays. Choose one actual morphism per orbit as in Theorem 1. Its ample pullback is a rational effective generator of that ray. Their positive span lies in \(C_A(X)\) and its \(G\)-translates cover these rays. For a positive-rank base \(Y_i\) of a representative \(f_i\), define its liftable group to be the \(v\in\operatorname{Aut}(Y_i)\) satisfying \(v f_i=f_i u\) for some \(u\in G\). If this group has a finite rational polyhedral covering cone \(P_i\subset C_A(Y_i)\), then \(f_i^*P_i\) covers the whole corresponding face up to actual lifts. This follows by (3) and functoriality of pullback. For finitely many representatives a single convex hull cone of these finitely many cones works as a cover of their union up to \(G\). The conclusion here is coverage of the specified boundary faces. Constructing an ordinary domain for the entire nef cone requires additional input.

## 3. Fixed general fibres with infinitely many marked extremal rays

**Counterexample to marked finiteness without equidimensionality.** In each dimension \(n\ge3\) there is a fixed smooth projective klt log Calabi–Yau pair with infinitely many distinct non-big, semiample, exposed nef rays from contractions to \(\mathbb P^2\) all having the same marked rational quotient and general-fibre degree one. The contractions are not equidimensional. A single explicitly identified pair automorphism generates one orbit on this infinite family.

Let \(p:S\to\mathbb P^2\) be the blowup of the nine simple base points of a general cubic pencil, and let \(q:S\to\mathbb P^1\) be its elliptic fibration. Choose the pencil with positive Mordell–Weil rank, a nontorsion section \(P\), and one exceptional section as origin. Translation by \(P\) extends to an actual regular automorphism \(t\) over the pencil. Write \(B_S=(F_1+F_2)/2\) for two distinct smooth elliptic fibres. Since \(-K_S\sim F_i\), this is a klt log Calabi–Yau pair, and \(t\) preserves both fibres and their coefficients. These surface inputs are classical. [Totaro, Example 8.10](https://library.slmath.org/books/Book59/files/68totaro.pdf) · [Dolgachev–Martin, Theorem 3.3 and its proof](https://sites.lsa.umich.edu/idolga/wp-content/uploads/sites/1334/2024/08/rationalelliptic.pdf)

Put \(d=n-2\ge1\), \(X=S\times\mathbb P^d\), with projections \(s,r\). On \(\mathbb P^d\) take \(d+2\) general hyperplanes with coefficient \((d+1)/(d+2)\) and call their sum with these coefficients \(B_d\). Their support is simple normal crossings. Its class is \((d+1)\mathcal O(1)\). Thus \(\Delta=s^*B_S+r^*B_d\) has simple normal crossings support, every coefficient is less than one and \(K_X+\Delta\sim_{\mathbb Q}0\). The automorphism \(t\times1\) fixes the individual boundary components.

For each integer \(m\) consider

\[
 f_m=p\circ t^m\circ s:X\to\mathbb P^2,\qquad
 L_m=f_m^*\mathcal O_{\mathbb P^2}(1).
\]

Each map has connected fibres. Above the image of an exceptional curve of \(p\circ t^m\) the fibre has dimension \(d+1\). The general fibres are the fibres \(\{s_0\}\times\mathbb P^d\) of \(s\). Hence the rational quotient is the fixed projection to \(S\) up to birational target change. For any very ample \(H_S\), choose \(H=s^*H_S+r^*\mathcal O(1)\). Then \(e_H(f_m)=1\) for every \(m\), and all \(c_H(f_m)\) equal the class of a line in a projective-space fibre. Each actual \(L_m\) is basepoint-free and non-big.

To check extremality, on \(S\) the pulled-back plane line is perpendicular to the nine disjoint exceptional curve classes of \(p\circ t^m\). Their intersection matrix is minus the identity and \(\rho(S)=10\), so their common annihilator is one-dimensional. The projective bundle formula gives \(N^1(X)_{\mathbb R}=s^*N^1(S)_{\mathbb R}\oplus\mathbb R\,r^*\mathcal O(1)\). The line in a projective-space fibre kills the second summand when imposing zero intersection. The nine exceptional curves in a fixed section \(S\times\{z\}\) then cut the remaining space to \(\mathbb R[L_m]\). Positivity on nef classes makes the simultaneous vanishing an exposed ray, exposed by the sum of the ten effective curve classes. Its generator is actually effective.

The curves annihilated by the pulled-back line on \(S\) are exactly the nine contracted exceptional curves. If two of the rays coincided, a nonzero power of \(t\) would permute the nine original exceptional sections. A further positive power would fix the zero section. On the generic elliptic curve this translates zero by a nonzero integer multiple of \(P\), contradicting nontorsion. Thus the marked rays, and the marked regular contractions, are pairwise distinct. But \((t\times1)^*L_m=L_{m+1}\), so the actual pair group carries all of them to \(L_0\). All displayed targets are the same projective plane.

There is also an actual covering cone for the *whole* face tested by that common general line. Apply (3) to the equidimensional projection \(s\). Its face is \(s^*C_A(S)\). Every coefficient-preserving automorphism of \((S,B_S)\) lifts by acting on the first factor. Totaro's surface theorem supplies a rational polyhedral cone on the base, which pulls back to a covering cone for this non-big face, including the infinitely many displayed rays. This is an application of the published surface theorem. The example refutes the inference from one rational quotient of bounded general-fibre degree to finitely many **marked** regular contractions or faces without equidimensionality. Neither the corollary for equidimensional contractions nor the conjectured unmarked finiteness is contradicted. [Totaro, Theorem 4.1](https://arxiv.org/abs/0901.3361)

## 4. Remaining obligations and genuinely different alternatives

The primary approach above controls geometry of a fixed source by the degree of an actual general fibre, with a geometrically realized reduction in the example. Its next step for complete boundary orbit coverage is to produce a uniform bound on (2) for the appropriate fibrations of a fixed klt pair, identify real effective nef classes outside their union, and handle refinements of a rational quotient by contractions of its various birational bases. A base of higher Picard number also requires adequate coverage by the subgroup of base symmetries that actually lifts. On the example the exceptional curves supply precisely the extra contraction data. For general pairs the actual lifts and uniform bound are open here.

An alternative is to start with an invariant multisection ring. Finite generation of an ordinary graded or multigraded section ring controls the specific polarizations included in its grading, and an abstract target Proj forgets the marking. Here all the \(R(X,L_m)\) identify with the same homogeneous polynomial ring since \((f_m)_*\mathcal O_X=\mathcal O_{\mathbb P^2}\), so the projection formula identifies every graded piece and its multiplication. The rings as abstract graded algebras therefore distinguish none of the infinitely many marked rays. The pair automorphism \(t\times1\), supplied independently by Mordell–Weil translation, is what identifies their orbit. A general ring route would have to retain maps or embeddings in the marked function field and construct their geometric identifications.

The canonical bounded-polarization result in `archives/morrison-kawamata-cone/state/bounded_polarization_marked_models_and_rank_two_endpoint.md` treats ample Cartier divisors on marked small modifications whose **closed movable cone is rational polyhedral**. It proves finiteness below each supplied volume, and its global criterion assumes a uniform bound on the *minimum* ample volume. Here the rank-one pullbacks are non-big on \(X\) and have top volume zero. The positivity measured by \(e_H(f)\) is different. The example isolates exactly what this replacement controls. A Beauville–Bogomolov approach would handle products after establishing coverage on their factors and descent for their symmetries, and still leaves arbitrary strict Calabi–Yau factors and general nonzero-boundary pairs. A fibration approach can use (3) before assuming any semiampleness, once a suitable equidimensional contraction is actually available.

For the movable counterpart, the vertical residual argument suggests testing its intersections with complete-intersection curves sweeping a vertical prime. A closed movable class has nonnegative intersection with such a curve class, but descent of closed movability to the base and the existence of a suitable model are separate steps. The nef theorem above makes no movable, minimal-model, general relative, or full Morrison–Kawamata-domain claim. Its proof does not identify arbitrary non-big classes with classes of fibrations. Status is local and partial. The next review should independently check the general-fibre factorization, coefficient comparison over a general point of a base divisor, and the distinction between marked rays and actual group orbits in the example.

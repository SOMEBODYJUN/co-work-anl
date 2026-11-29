# Finite pseudo-automorphism groups on small models

Author `/root`, Main R016, 2026-11-29. New candidate for a fresh different-author mathematical review. This is an absolute result and a set of conditional applications, using the exact intrinsic-Weil, finite-quotient and marked-model inputs identified below. It supplies no universal cone cover. All original arbitrary-dimensional absolute and relative A/B/C remain OPEN. Main research counts as zero worker rounds.

## 0. The statements

Let \((X,\Delta)\) be a normal projective complex effective real klt pair with \(K_X+\Delta\equiv0\). Write
\[
 P=\operatorname{PsAut}(X,\Delta),\quad
 V=W(X)=\left(\operatorname{WDiv}(X)_{\mathbb Q}/T_{\mathbb Q}(X)\right)\otimes\mathbb R,
\]
where \(T_{\mathbb Q}(X)\) is the group of numerically trivial rational Cartier divisors. Use the I002 intrinsic action \(\rho:P\to\Gamma\subset\operatorname{GL}(V)\) and the intrinsic finite effective real and closed movable cones \(E_X^W,K_X^W\). All actual maps preserve coefficients. For a factorial source over \(\mathbb Q\) these are the original Cartier representation and cones; no general Cartier action of all pseudo-automorphisms is asserted.

**Theorem 1 (small regularization, unconditional).** For every finite subgroup \(G\subset P\) there is a normal projective pair \((Z,\Delta_Z)\) and a small birational marking \(\mu:X\dashrightarrow Z\) such that:

1. \(\Delta_Z\) is the actual strict transform of \(\Delta\); the pair is effective real klt and neutral, and the marking is log crepant.
2. Conjugation by \(\mu\) realizes the entire given \(G\) as regular coefficient-preserving automorphisms of \(Z\).
3. \(Z\) is the Proj of a complete reflexive section ring of a positive multiple of an actual \(G\)-invariant effective Weil divisor on \(X\). No nonbig minimal-model existence theorem is used.

The target is allowed to be non-\(\mathbb Q\)-factorial. This allowance is necessary, as the example in §5 shows. A common smooth regularization with extra divisors would not give the small-model assertion proved here.

**Theorem 2 (finite conjugacy under a movable-cover premise).** Suppose \(\Gamma\) is of polyhedral type on the rational hull \((K_X^W)_+\). For every fixed finite abstract group \(F\), the set of actual homomorphisms \(F\to P\), including noninjective homomorphisms and numerically invisible elements, has finitely many \(P\)-conjugacy classes. Consequently for each integer \(N\) there are finitely many conjugacy classes of actual subgroups of \(P\) of order at most \(N\).

A full effective movable orbit cover implies this rational-hull premise. A numerical symmetry group larger than the image of the actual pseudo-group is not used. The theorem does not provide the cover premise for an arbitrary source.

For a regularization in Theorem 1, form the actual quotient pair
\[
                           (Y,\Delta_Y)=(Z,\Delta_Z)/G.
 \tag{0.1}
\]
Its boundary at a quotient prime is \((e-1+a)/e\), with the actual generic inertia and upstairs coefficient. Call (0.1) a small regularized quotient of the specified action on \((X,\Delta)\).

**Theorem 3 (quotient conclusions and their independence of the choice).** For a fixed action of \(G\), all pairs (0.1) from small regularizations are small and crepant birational to one another under their specified invariant function field. They have the same sets of weak models and connected targets from weak models. In particular:

* If the intrinsic full effective movable assertion B holds on \((X,\Delta)\), it holds on every (0.1).
* If \(\mathsf S(X,\Delta)\) holds—finitely many unmarked projective small \(\mathbb Q\)-factorial models, with actual effective nef assertion A on each—then every (0.1) has the full absolute A/B/C, with intrinsic B where needed, and actual effective nef domains on every connected target from every weak model.
* Under \(\mathsf S(X,\Delta)\), fixing \(N\) gives a finite total set of unmarked weak pairs and connected target varieties arising from **all** small regularized quotients by **all** actual finite subgroups of order at most \(N\).

The first bullet makes no claim about A or model finiteness without the stronger input. In the last bullet, the source and \(N\) are fixed; no bound across all sources, and no assertion for unbounded group orders, is intended. “Ordinary domain” in these applications retains the original closed-translate/interior separation and trivial faithful stabilizer, and every stated effective cone is the actual finite-sum cone.

## 1. Neutral real adjoints and an invariant big movable divisor

We first record a consequence of numerical-zero abundance at exactly the scope needed. For a neutral real klt pair on a projective \(\mathbb Q\)-factorial source, write \(\Delta=\sum a_iD_i\). The numerical neutrality equations in the finite coefficient space are rational affine. In a sufficiently small neighbourhood of \(a\) in that affine space, positivity of all used coefficients and kltness hold. Choose a finite rational simplex containing \(a\) there and write \(a\) as a convex combination of its rational vertices \(b_j\). Each rational klt neutral adjoint \(K+B_j\) is rationally linearly trivial, by numerical-zero abundance. Therefore
\[
                              K+\Delta\sim_{\mathbb R}0.
 \tag{1.1}
\]
This argument includes a zero-dimensional coefficient space and an empty boundary. On an arbitrary normal source, first take a projective small factorialization and its crepant boundary; strict pushforward of the resulting principal-divisor expression gives (1.1) on the source as well. This is an absolute assertion. The rational abundance input is [Gongyo, Theorem 1.2](https://arxiv.org/pdf/1005.2796), or the absolute case of [Hacon–Xu, Corollary 1.6](https://arxiv.org/pdf/1107.4149).

Choose a very ample effective Cartier divisor \(H\) on the actual \(X\), and put
\[
                              D=\sum_{g\in G}g_*H.
 \tag{1.2}
\]
This is an actual invariant effective integral Weil divisor. Strict transform under the finite group permutes the summands, so invariance is an equality of divisors, not just of numerical classes. The corresponding complete reflexive section ring has the natural graded action obtained by transporting rational functions in the invariant system. When necessary use inverse pullback to turn the contravariant convention into the ordinary group action.

Take a projective small factorialization \(p:X'\to X\) and let \(D'\) and \(\Delta'\) denote strict transforms. All members of \(G\) act by actual pseudo-automorphisms on \(X'\), though they need not act regularly. I002 identifies their intrinsic space and effective/movable cones with the Cartier space and cones on \(X'\).

The class of \(H\) lies in the ambient interior of the intrinsic closed movable cone of \(X\). To verify this for a possibly nonfactorial \(X\), choose a finite Weil basis \(D_i\). Serre generation makes \(\mathcal O_X(mH\pm D_i)\) generated for all sufficiently large common \(m\). Their reflexive systems have no fixed prime, and their classes surround \(m[H]\). Hence \([H]\) is an interior point. The pseudo-group preserves this full-dimensional convex cone and its interior. Thus the average (1.2), and its class on \(X'\), are interior movable. They are big: the interior of the movable cone is contained in the big cone, since the former is full dimensional inside the pseudoeffective cone. They also have actual effective representatives, namely (1.2).

Choose a rational klt neutral boundary \(B_0\) on the support of \(\Delta'\). This auxiliary boundary need not be \(G\)-invariant; it will only construct the section model of the independently invariant \(D\). For sufficiently small positive rational \(\epsilon\),
\[
               (X',B_0+\epsilon D')\text{ is klt},\qquad
               K_{X'}+B_0+\epsilon D'\sim_{\mathbb Q}\epsilon D'.
 \tag{1.3}
\]
Both the boundary and the adjoint are big. BCHM supplies its log terminal and ample models and finite generation in divisible degree. Since its adjoint class is movable, the small-model lemma gives a projective \(\mathbb Q\)-factorial small marking
\[
                         X'\dashrightarrow M
\]
on which the actual strict transform \(D_M\) is nef and semiample. Its ample model is
\[
             h:M\longrightarrow Z
              =\operatorname{Proj}\bigoplus_{k\ge0}H^0(X',\mathcal O_{X'}(kmD'))
 \tag{1.4}
\]
for a sufficiently divisible fixed \(m>0\). The ring agrees with the reflexive section ring on \(X\) by prime valuations. It is enough to choose this one multiple; finite generation of a hypothetical arbitrary real graded ring is not used. Bigness makes \(h\) birational and its target normal. These are precisely the big-adjoint conclusions of [BCHM, Theorem 1.2 and Corollary 1.1.2](https://arxiv.org/pdf/math/0610203) and the small-model passage in [Li v1, Lemma 2.1](https://arxiv.org/html/2309.04673v1).

## 2. Why the ample model is small and crepant

Under the small numerical identification \([D_M]\) is still in the **interior** of \(\overline{\operatorname{Mov}}(M)\). Suppose the semiample birational contraction \(h\) had an exceptional prime \(E\). There is a covering family of curves in \(E\) contracted by \(h\), of one fixed nonzero numerical class \(c\): take a component of a family of complete-intersection curves in positive-dimensional fibres over a dense open of \(h(E)\), then fix an irreducible parameter component covering \(E\). The class is nonzero because an ample divisor on \(M\) has positive degree on these curves.

Every movable Cartier class has nonnegative degree on \(c\). Indeed choose a member of its moving system avoiding \(E\); a general curve in this covering family is not contained in that divisor, so its intersection is nonnegative. The same statement holds for finite positive combinations and their limits. Thus \(c\) defines a nonzero linear functional nonnegative on the entire closed movable cone. It must be strictly positive on every interior point. But \(D_M\cdot c=0\) because \(D_M\) is pulled from \(Z\). This contradiction proves that \(h\) has no exceptional prime. Hence (1.4), the marking from \(X'\), and the resulting marking \(\mu:X\dashrightarrow Z\) are all small where applicable.

The actual graded action on the ring in (1.4) makes every element of \(G\) a regular automorphism of \(Z\). The rational map is equivariant on the common function field, so this is exactly the original subgroup, with no loss of a numerically invisible element. A group element acting trivially on \(Z\) acts trivially on \(\mathbb C(X)\), and was the identity. The strict boundary is preserved because each group element preserves its coefficients at the shared prime valuations.

It remains to check the actual pair on a potentially nonfactorial \(Z\), rather than suppose the real adjoint is Cartier. By (1.1) on \(X'\), with compatible canonical divisors,
\[
                       K_{X'}+\Delta'=\sum_j r_j\operatorname{div}(f_j)
\]
for finitely many rational functions and real scalars. Smallness identifies every prime and sends the left-hand side to \(K_Z+\Delta_Z\). Strict transform of a principal divisor is the principal divisor of the same function. Thus the same displayed expression holds on \(Z\). In particular its adjoint is real Cartier and real linearly trivial. On a common resolution the two log pullbacks are exactly the same principal-divisor expression; therefore the marking is crepant. All discrepancies and the actual effective strict boundary prove that \((Z,\Delta_Z)\) is klt and neutral. This completes Theorem 1.

The construction used bigness and interior movability to eliminate divisorial contractions. It did not run an equivariant sequence of flips or demand their general termination. Nor did it select an equivariant \(\mathbb Q\)-factorialization of the final regular model.

## 3. From numerical conjugacy to actual conjugacy

Assume the premise of Theorem 2. The full intrinsic lattice from I002 is preserved. The closure of the movable interior is pointed, since on a small projective factorialization it is contained in the pointed pseudoeffective cone. Looijenga's polyhedral-type construction therefore supplies a \(\Gamma\)-invariant rational polyhedral fan covering \((K_X^W)_+\) with finitely many orbits of cones. We use the **whole fan**, including its proper faces, as in Main R011 §2. [Looijenga, Application 4.14](https://arxiv.org/pdf/0908.0165)

For clarity there are finitely many \(\Gamma\)-conjugacy classes of labelled homomorphisms \(F\to\Gamma\). Given one, average an interior movable class over its finite image. The resulting interior point is fixed. Its unique relative-interior fan cone is stable under that image and meets the ambient interior. The stabilizer of such a cone is finite: it permutes the primitive lattice generators of its finitely many rays; the kernel fixes an ambient interior point. The order interval at such a point is a compact full-dimensional convex body, so its lattice stabilizer is finite. A translate puts the cone into one of finitely many representatives, and the labelled homomorphism then takes values in one of their finite stabilizers. There are only finitely many homomorphisms into this finite list of finite groups. Boundary-only cones with possibly infinite stabilizers play no role.

Keep just the numerical homomorphism classes having an actual lift to \(P\). For a representative \(r_i:F\to\Gamma\), choose an actual lift \(u_i:F\to P\) and put \(G_i=u_i(F)\), \(H_i=r_i(F)\). This image is finite even when the homomorphism is noninjective. By Theorem 1 choose a projective small regularization \(Z_i\) of the entire actual \(G_i\). Its intrinsic space, full pseudo-group and numerical representation identify with those of \(X\). Put
\[
                K=\ker\rho,\qquad T_i=\rho^{-1}(H_i).
 \tag{3.1}
\]
Every element of \(K\) is regular on this \(Z_i\): intrinsically it sends an ample Cartier divisor to itself plus a numerically trivial rational Cartier divisor, and the ample section-Proj comparison gives regularity. The algebraic kernel argument in Main R013 §2 makes this very subgroup a closed finite-type algebraic subgroup of \(\operatorname{Aut}(Z_i,\Delta_{Z_i})\). It uses Brion's Cartier numerical kernel and the triviality of any finite abstract image of a connected complex algebraic group; it does not presume every small map is regular on the original source.

Choose for each \(h\in H_i\) an actual representative in \(G_i\). Then
\[
                              T_i=\bigcup_{h\in H_i}g_hK.
 \tag{3.2}
\]
Every element of this entire preimage is regular on \(Z_i\). The cosets are translates of the closed finite-type kernel inside its regular automorphism scheme. Their finite union is a closed finite-type algebraic group, with \(T_i^0\subset K\). This avoids trying to make an arbitrary collection of nonregular maps on \(X\) into an algebraic group there.

For a finite constant group \(F\) and an algebraic group \(T_i\) of finite type in characteristic zero, the homomorphism scheme is of finite type and its connected components are \(T_i^0\)-conjugacy orbits. Thus there are finitely many such orbits of actual homomorphisms. The subset with numerical values exactly \(r_i\) is preserved by \(K\), and in particular by \(T_i^0\). It therefore has finitely many \(K\)-conjugacy classes. This includes all invisible kernel elements and corrects all images by one conjugator. The needed nonaffine/disconnected target case is explicitly covered by [Brion, §4.3, Theorem 6.3 and Remark 6.4](https://arxiv.org/pdf/2101.12460v3).

For an arbitrary actual homomorphism \(u:F\to P\), first use a numerical conjugator to take \(\rho u\) to one of the \(r_i\); lift that conjugator to an actual element of \(P\), since \(\Gamma=\rho(P)\). Now apply the finite \(K\)-conjugacy conclusion just proved. There are finitely many numerical representatives and finitely many actual lifts up to conjugacy above each. This proves Theorem 2. There are finitely many isomorphism types of groups of order at most \(N\), so the subgroup conclusion follows by taking injective homomorphisms for that finite list.

No bound on the number of finite subgroups themselves is claimed. For example the connected abelian part may contain torsion of arbitrarily large order; the theorem retains its fixed finite source or order bound.

## 4. Quotient models and all target conclusions

Let \(Z_1,Z_2\) be two small regularizations of the same action. They have the same function field \(L=\mathbb C(X)\), the same actual finite action on it, and exactly the same set of prime divisor valuations. The birational marking between them is \(G\)-equivariant on a common invariant big open. Their finite quotients \(Y_i\) have invariant field \(L^G\). A prime of either quotient lifts to a prime upstairs; its downstairs DVR is the restriction of that valuation to \(L^G\). The upstairs primes over it form one \(G\)-orbit. Consequently both quotients have precisely the same prime DVRs and their induced birational marking is small.

The inertia index of such a valuation is determined by the fixed field extension, independently of its model. The upstairs boundary coefficient is likewise the same under the shared prime marking. The formula \((e-1+a)/e\) therefore makes the two quotient boundaries strict transforms of one another. Finite quotient descent of the adjoint and discrepancies gives effective real klt neutral pairs. Their compatible log pullbacks agree: use the exceptional-difference negativity lemma for a nonextracting neutral marking with real Cartier target adjoint, or the real principal-divisor calculation above after finite norm. Thus they are crepant small models of the same marked pair.

Every weak model of either is then a weak model of the other, on the same field and actual pushed boundary. Nonextraction is unchanged because the source prime sets agree; real Cartierness and nefness are properties of the same target; discrepancies agree by crepancy. The weak-model sets agree as marked objects, not just as a bound on their cardinalities. Their connected-target sets consequently agree as well. If the original finite subgroups are conjugate by an element of \(P\), the same argument works after applying that field isomorphism: the source prime set and coefficient data are transported, as are inertia and quotient DVRs.

For the first bullet of Theorem 3, the I002 intrinsic identification transports the full actual effective movable domain on \(X\) to any chosen \(Z\). Main R013, Theorem 1, descends it through the now regular finite action on \(Z\), with all real boundary classes and ordinary separation. No Cartier action on an arbitrary nonfactorial model was silently used.

For the stronger input \(\mathsf S(X,\Delta)\), all small regularizations have the same collection of small factorial models and the same actual marked pairs, so \(\mathsf S(Z,\Delta_Z)\) holds. Apply the nonfactorial marked-source quotient proposition of Main R015 §3. This supplies A, intrinsic B, both original unmarked finitenesses C, and actual effective nef domains on every connected target from every weak quotient model. The original base here is a point; the relative pointedness and lineality problem is not inferred from this application.

Finally \(\mathsf S(X,\Delta)\) gives dense effective marked nef cones on its small factorial models by big BCHM, hence the full intrinsic movable cover by Main R010 and I002. It implies the polyhedral-type premise of Theorem 2. For \(|G|\le N\) there are finitely many \(P\)-conjugacy classes of actual subgroups. Choose one subgroup and one small regularized quotient in each class. Each selected quotient has finitely many weak pairs and connected targets by the preceding paragraph. Every other regularized quotient in its class has exactly those sets under the field identification. The finite union of these finite lists proves the last bullet, including all nonfactorial weak targets and all contractions from them. This proves Theorem 3.

The all-model part depends on the fresh Main R015 candidate and its named B012 dependencies. The conjugacy and small-regularization proofs above do not presuppose the all-model conclusion, and the unconditional Theorem 1 does not presuppose any cone conjecture.

## 5. Why a factorial regular model cannot be required

Use the actual projective quadric cone and neutral klt boundary of B012's `quadric_equivariant_small_obstruction_r012.md`:
\[
 Q=\{ad-bc=0\}\subset\mathbb P^4_{a,b,c,d,w},\qquad
 \Delta_Q=\tfrac12\sum_{i=1}^{6}D_i,
\]
where the invariant hyperplanes are chosen as there, three through the vertex and three avoiding it. Matrix transpose \(\iota\) exchanges the two rulings and preserves every boundary component. That proof checks kltness and \(K_Q+\Delta_Q\sim_{\mathbb Q}0\) on the explicit blowup of the vertex.

Take the projective small resolution \(h:Q'\to Q\) that remembers the image line of the matrix. It is a smooth \(\mathbb P^2\)-bundle over \(\mathbb P^1\). The strict boundary \(\Delta'\) is effective, klt and neutral by the small crepant pullback. The map
\[
                           \tau=h^{-1}\iota h
\]
is an actual pseudo-automorphism of order two, preserving \(\Delta'\). It is not regular on this small resolution. Theorem 1 regularizes its action on the small nonfactorial model \(Q\).

In fact there is **no** projective \(\mathbb Q\)-factorial small model of \((Q',\Delta')\) on which \(\tau\) becomes regular, even without specifying in advance a morphism to \(Q\). To verify the strengthened quantifier, the projective-bundle Picard group of \(Q'\) has rank two, is torsion free, and equals its numerical lattice. Strict pushforward to \(Q\) identifies it with \(\operatorname{Cl}(Q)\), generated by the two ruling-plane classes with their sum equal to the hyperplane class. Transpose exchanges these generators. The invariant rational divisor-class subspace is exactly the line generated by \(\mathcal O_Q(1)\).

Suppose a projective small \(\mathbb Q\)-factorial model \(M\) has a compatible regular \(\tau\). Average an ample Cartier divisor on \(M\) over the involution. Its ample invariant line has strict class \(cH\) in the common rational divisor class group, for a rational \(c\). This scalar is positive: the ample line has a nonzero big effective multiple, whose transform has positive absolute degree on \(Q'\), whereas the hyperplane pullback has positive degree. Since the class group and numerical group coincide here, after clearing denominators this is actual linear equivalence, not only numerical equivalence. Complete sections are identified under every small marking, so the Proj of this ample line on \(M\) is
\[
                     \operatorname{Proj}R(Q,\mathcal O_Q(c))\simeq Q
\]
in divisible degrees. An ample line recovers its normal projective source, hence \(M\simeq Q\). But B012's ruling restriction calculation proves \(Q\) is not \(\mathbb Q\)-factorial. This is a contradiction.

The example proves that the small regularization theorem must permit a nonfactorial target, even for a finite actual pseudo-group on a smooth real klt neutral source. It is an obstruction to an intermediate equivariant-factorial construction, not a counterexample to any cone conjecture.

## 6. Remaining obligations

The unconditional result places a finite actual pseudo-group on a small regular model without extracting divisors, at the price of allowing nonfactoriality. This is why the intrinsic movable quotient and all-target arguments matter: the regularization needed for genuine groups can leave the Cartier setting of a chosen smooth model.

The finite-conjugacy conclusion assumes a global rational polyhedral-type movable cover. The all-model conclusions assume the stronger marked-source property \(\mathsf S\). These inputs hold in the exact families already proved separately, and remain unproved for arbitrary zero-irregularity neutral pairs. The finite quotient implications, bounded-order conclusions and the explicit obstruction do not generate such a cover. Neither does this manuscript settle the original relative conjecture with its given base and possible movable lineality. Full arbitrary-dimensional original A/B/C remain **OPEN**.

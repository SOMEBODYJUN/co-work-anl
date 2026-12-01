# R007: finite fixed cones and the actual-centralizer obstruction

Author: `/root` (Boss4), 2026-12-01. Author proof for different-author review. This records two abstract lemmas used to test a general descent bridge. It is not a claim that MKC-ULTIMATE has been proved. The fixed-fan mechanism occurs in Boss2 R019; the independent Siegel-property verification below was supplied by `/root/relative_bridge` while reviewing the argument. The arithmetic use, which requires a single field for all numerical generators, is separated in R008.

## 1. A fixed cone for a finite normalizing group

Let \(V=\Lambda\otimes_{\mathbb Z}\mathbb R\), where \(\Lambda\) is a lattice. Let \(C\subset V\) be a full-dimensional open convex cone whose closure is pointed. Set
\[
C_+=\operatorname{cone}(\overline C\cap V_{\mathbb Q}).
\]
Let \(\Gamma\le\operatorname{GL}(\Lambda)\) preserve \(C\) and be of polyhedral type: there is a rational polyhedral cone \(\Pi\subset C_+\) with \(\Gamma\Pi\supset C\). Let \(H\le\operatorname{GL}(\Lambda)\) be finite, preserve \(C\), and normalize \(\Gamma\). Put \(U=V^H\). Then the faithful image of \(C_\Gamma(H)\) on \(U\) is of polyhedral type on \(C\cap U\), and has an ordinary rational polyhedral fundamental domain on
\[
(C\cap U)_+=C_+\cap U.                                           \tag{1}
\]
Ordinary means that the domain interior is disjoint from every different entire closed translate and that its stabilizer in the faithful image is trivial.

### 1.1 Rational hull and the invariant fan

Averaging any point of \(C\) over \(H\) proves \(C\cap U\ne\varnothing\). Moreover \(\overline{C\cap U}=\overline C\cap U\): add a small fixed interior point to a point of the latter cone. It is full-dimensional in \(U\) and pointed. A point of \(C_+\cap U\) is a finite nonnegative real combination of rational points of \(\overline C\). Averaging that expression gives such a combination of fixed rational points. This proves (1), without replacing a closed cone by its rational hull.

Enlarge to \(\Gamma^+=\Gamma H\), a finite extension contained in \(\operatorname{GL}(\Lambda)\). Its action is still of polyhedral type. Looijenga 4.13 and Application 4.14 supply a \(\Gamma^+\)-invariant rational polyhedral fan covering \(C_+\), with finitely many cone orbits. Here it is essential to use the whole decomposition, including all its faces. In the construction the maximal cones form one orbit and each has finitely many faces, which gives the required finiteness. This is stronger than a list of chamber interiors, and is stated explicitly after Lemma 4.13.

A fan cone \(\sigma\) meeting \(C\) has finite stabilizer in \(\Gamma^+\). Its primitive lattice ray generators have a sum \(z\in C\). To see interior membership, write a point of \(\sigma\cap C\) as a nonnegative combination of those generators; subtract a sufficiently small positive multiple of that point from their sum, leaving an element of \(\sigma\subset\overline C\). Cone stabilizers permute the finitely many generators and therefore fix \(z\). The stabilizer of an interior vector in \(\operatorname{GL}(\Lambda)\) preserving \(C\) is finite: it preserves the compact order interval
\(\{v:z+v,z-v\in\overline C\}\), which has nonempty interior. Its matrices and inverses are bounded, hence a discrete lattice subgroup has only finitely many such elements.

### 1.2 Labels, centralizers, and coverage

For \(x\in C\cap U\), let \(\sigma\) be the unique fan cone whose relative interior contains \(x\). Every \(h\in H\) preserves \(\sigma\). Move \(\sigma\) by some \(\gamma\in\Gamma^+\) to one of the finite orbit representatives \(\tau\). The labelled homomorphism
\[
h\longmapsto\gamma h\gamma^{-1}\in\operatorname{Stab}_{\Gamma^+}(\tau)
\]
has only finitely many possibilities, since the target stabilizer is finite. For each realized pair consisting of a cone \(\tau\) and this labelled homomorphism, choose one representative \(\gamma_0\). Then \(\gamma_0^{-1}\gamma\in C_{\Gamma^+}(H)\), and the finitely many rational cones
\[
\gamma_0^{-1}\tau\cap U
\]
cover \(C\cap U\) up to that centralizer. Their sum is one rational polyhedral cone contained in the right side of (1). Passing from \(C_{\Gamma^+}(H)\) to its finite-index subgroup \(C_\Gamma(H)\) only requires taking finitely many additional translates. The index is finite because \(\Gamma\) is a finite-index normal subgroup of \(\Gamma^+\). Looijenga 4.1 now extends the cover of the open cone to its entire rational hull. Application 4.14 gives the ordinary domain for the faithful image. For zero-dimensional \(U\) use the singleton cone and trivial faithful group.

### 1.3 A separate check using the Siegel property

The preceding finite list can also be obtained without selecting a fan. Start with a covering rational polyhedral \(\Pi\). Write \(x=\gamma y\), with \(y\) in the relative interior of the smallest face \(\tau\) of \(\Pi\) containing it. The conjugates \(\gamma^{-1}h\gamma\) fix \(y\), hence lie in the transporter
\[
\{a\in\Gamma^+:a\tau^{\circ}\cap\tau^{\circ}\ne\varnothing\}.
\]
Theorem 3.8 of Looijenga makes this transporter a finite union of cosets of the pointwise stabilizer of the smallest face of \(C_+\) containing \(\tau\). Since \(y\in C\), that face is \(C_+\) and its pointwise stabilizer is trivial. There are therefore finitely many labelled conjugates. The same comparison of two labels gives the finite centralizer cover. This is an independent way to check that no infinite stabilizer of a boundary-only fan cone has been used.

Primary source: [Looijenga, Theorem 3.8, Proposition–Definition 4.1, Lemma 4.13 and Application 4.14](https://arxiv.org/pdf/0908.0165); [published author PDF](https://webspace.science.uu.nl/~looij101/conepaper.pdf).

## 2. Lifting a numerical centralizer to an actual one

Let a finite group \(G\) act on an exact sequence of groups
\[
1\longrightarrow N\longrightarrow R\stackrel\rho\longrightarrow\Gamma\longrightarrow1.
\tag{2}
\]
Suppose \(H^1(G,N)\) is finite. Then
\[
[\Gamma^G:\rho(R^G)]<\infty.                                    \tag{3}
\]
The groups in (3) are the fixed groups for the given action; when that action is conjugation they are centralizers. To prove it, take \(\gamma\in\Gamma^G\) and choose an actual lift \(r\in R\). Then \(r^{-1}\sigma(r)\in N\) is a cocycle. Replacing \(r\) by \(rn\) changes it by an \(N\)-coboundary. Equal classes for lifts \(r_1,r_2\) give, after a correction in \(N\), an element of \(R^G\) carrying one numerical image to the other. Thus the pointed obstruction map has fibres precisely the cosets of \(\rho(R^G)\), and (3) follows. This constructs actual invariant maps; it does not treat an invariant matrix as an invariant map.

The same proof for an inner action of a finite actual subgroup \(G\subset R\) compares its labelled lifts under \(R\)-conjugation. Even if \(G\) has numerically invisible elements, correcting a lift by \(N\) centralizes every labelled element of \(G\), not merely its numerical image. No injectivity assumption for \(G\to\Gamma\) is needed.

## 3. Two sufficient conditions for the cohomological finiteness

Suppose \(N\) has a \(G\)-stable normal abelian subgroup \(B\) of finite index. It suffices that \(H^1(G,B)\) be finite for every conjugation twist arising from a lift of a \(G\)-cocycle into the finite quotient \(N/B\). Indeed there are finitely many functions \(G\to N/B\); for each cocycle projection that lifts, compare every lift with a fixed one. Their differences are cocycles in the twisted abelian group. Quotienting first by \(B\)-coboundaries, and then by the larger \(N\)-conjugacy, leaves finitely many possibilities.

Two settings used in the geometric applications satisfy this condition.

1. If \(B\) is finitely generated abelian, its finite-group first cohomology is finitely generated and killed by \(|G|\), hence finite for every twist.
2. If \(B\) is divisible and \(B[m]\) is finite for \(m=|G|\), apply the cohomology exact sequence of \(0\to B[m]\to B\stackrel m\to B\to0\). Multiplication by \(m\) kills \(H^1(G,B)\), making it a quotient of the finite group \(H^1(G,B[m])\). Surjectivity of multiplication and finiteness of the kernel are unchanged by the twist.

The second case applies to the complex points of an abelian variety. The first applies to its points over a field finitely generated over \(\mathbb Q\), by Mordell–Weil and Lang–Néron. The actual field-reduction construction is necessary when the ambient field contains all complex constants.

## 4. Scope and the literature comparison still being checked

This abstract argument requires an actual finite-group action on (2), a stable lattice, and the exact polyhedral-type hypothesis upstairs. It proves neither that an arbitrary Calabi–Yau cone is of polyhedral type nor that every numerical cone symmetry is geometric. The forthcoming application must supply all these premises and norm the actual finite-sum effective and movable cones.

Gachet's [2026 v4 manuscript, Theorems 1.6 and 1.8](https://arxiv.org/pdf/2504.01753) provides descent under a well-clipped hypothesis and asks a general finite-quotient question in 1.3. This note is being independently checked against that scope. It makes no claim of external novelty or acceptance, and must not be promoted merely because the abstract calculations pass a registry schema.

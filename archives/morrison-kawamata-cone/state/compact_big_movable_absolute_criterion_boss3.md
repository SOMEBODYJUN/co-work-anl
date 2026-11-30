# Compact big movable cones: an absolute criterion in every dimension

**Reviewed Boss3 source publication.** The complete root-authored proof below was independently reconstructed by B25. The historical author-candidate labels are retained. The theorem assumes every nonzero REAL class of the CLOSED movable cone is big. It neither proves that premise for arbitrary pairs nor addresses the general relative problem. Its conclusions concern actual effective cones, ordinary faithful groups and the stated marked/unmarked nonextracting targets and original contractions. The unrestricted parent remains OPEN.

## Exact mathematical source

# A compact big movable criterion in arbitrary dimension

**Root author candidate, 2026-11-30; not independently reviewed.** This note extracts a dimension-independent sufficient criterion from finite generation in the big cone. It does not assert that the criterion holds for a general Calabi–Yau pair. The required condition includes every **real point of the closed movable cone**, including irrational boundary rays. Checking only rational movable points is insufficient. The unrestricted absolute and relative Morrison–Kawamata mission remains OPEN.

## Candidate statement

Let \((X,\Delta)\) be a connected normal complex projective \(\mathbb Q\)-factorial klt pair of positive dimension, with \(\Delta\ge0\) an effective real divisor and \(K_X+\Delta\equiv0\). Set \(V=N^1(X)_{\mathbb R}\), \(M=\overline{\operatorname{Mov}}(X)\), and let \(E\) be the cone of finite nonnegative real sums of actual effective Cartier classes. Assume
\[
                 M\setminus\{0\}\ \subset\operatorname{Big}(X).       \tag{CB}
\]
Then the following conclusions are proposed in **every dimension**, without a conjectural good-minimal-model hypothesis:

1. Both \(M\) and \(N=\operatorname{Nef}(X)\) are rational polyhedral, and \(M=M\cap E=M_+\), \(N=N\cap E=N_+\). Here the plus sign denotes the convex hull of the rational points of the closed cone.
2. The faithful numerical images of the actual coefficient-preserving groups \(\operatorname{PsAut}(X,\Delta)\) and \(\operatorname{Aut}(X,\Delta)\) are finite. Each has an ordinary rational polyhedral fundamental domain on its actual effective cone: every nontrivial translate misses the interior of the chosen domain, and its setwise stabilizer is trivial. The same construction works for the respective support-preserving groups.
3. There are finitely many marked nonextracting birational maps from \(X\) to normal projective targets, up to an isomorphism of targets commuting with the maps from \(X\). Targets may be non-\(\mathbb Q\)-factorial. In particular there are finitely many unmarked weak minimal-model pairs in this nonextracting class, with all coefficients of the pushed boundary retained.
4. There are finitely many connected-fibre contractions from the fixed \(X\) to normal quasi-projective targets, up to commuting target isomorphism. Every such target is either a point or birational to \(X\).

This is an absolute criterion on the stated \(\mathbb Q\)-factorial source. It does not define an action on a non-\(\mathbb Q\)-factorial source's original Cartier space, and does not replace relative numerical equivalence by an absolute quotient.

## 1. One finite rational cone enclosing the entire movable cone

Write \(P=\overline{\operatorname{Eff}}(X)\). This is a full-dimensional closed pointed cone, and \(M\subset P\) contains the ample cone. For pointedness one may pull both signs of a hypothetical line in \(P\) to a smooth projective resolution. Effective \(\mathbb Q\)-Cartier divisors have effective pullback, so both pullbacks remain pseudo-effective. Their intersections with every ample \((n-1)\)-fold product vanish. Polarization and the nondegenerate Hodge index pairing with a fixed ample \((n-2)\)-fold power force numerical zero on the resolution. Pullback is injective on numerical Cartier classes: every downstairs curve is dominated by a curve upstairs, after ample slicing if necessary. In dimension one use degree directly.

Choose a rational linear functional \(\beta\) strictly positive on \(P\setminus\{0\}\). Such a functional exists because the dual of a closed pointed full-dimensional cone has nonempty interior; rational functionals are dense there. Its height-one slice
\[
                      K=M\cap\{\beta=1\}
\]
is compact, since \(\beta\) has positive minimum on the intersection of \(P\) with a unit sphere. By (CB), \(K\) lies in the relatively open convex set \(U=\operatorname{Big}(X)\cap\{\beta=1\}\).

Cover \(K\) by finitely many small rational polytopes in this rational affine hyperplane, each contained in \(U\), with \(K\) covered by their relative interiors. Their convex hull \(Q\) is a rational polytope, lies in \(U\) by convexity, and contains \(K\). Therefore
\[
              M\subset\Pi:=\mathbb R_{\ge0}Q,
       \qquad \Pi\setminus\{0\}\subset\operatorname{Big}(X).           \tag{1}
\]
Every ray generator of \(\Pi\) is a rational big class, hence a positive multiple has an effective Cartier representative. Choose finitely many effective integral Cartier divisors \(D_1,\ldots,D_s\) generating these numerical rays, and set \(\mathcal C=\sum_i\mathbb R_{\ge0}D_i\subset\operatorname{Div}_{\mathbb R}(X)\). The projection of \(\mathcal C\) to \(V\) is exactly \(\Pi\). All of its nonzero numerical classes are big. A rational class in \(\Pi\) admits a rational nonnegative combination of these generators: the corresponding rational linear feasibility system has a rational solution whenever it has a real solution.

## 2. Finite generation and the actual cones

Use an auxiliary effective rational klt boundary \(\Delta_0\) with \(K_X+\Delta_0\equiv0\). Its existence follows by rational approximation in the numerical affine equations on the fixed support, preserving klt openness; equivalently use GLSW Proposition 4.6. No equality between the groups preserving \(\Delta_0\) and \(\Delta\) is needed here: the auxiliary pair is used only for finite generation.

Kaloghiros–Küronya–Lazić, Corollary 3.7, applies to every finite list of big rational divisors on this \(X\). In particular
\[
                         R(X;D_1,\ldots,D_s)
\]
is finitely generated. Since all \(D_i\) are effective, its support is \(\mathcal C\). Their Corollary 3.4 gives a finite rational polyhedral decomposition on this support compatible with the closed movable cone. Projecting the selected cones gives \(\Pi\cap M=M\), a finite union of rational polyhedral cones. Because this union is convex, it equals the cone generated by their finitely many generators, so it is rational polyhedral. Alternatively their Theorem 3.8(2), compactness of \(K\), and finite rational neighborhoods give the same conclusion.

Likewise Theorem 3.8(1) gives local rational polyhedrality of \(N\) inside the big cone. Here \(N\subset M\): any nef class is a limit of ample classes. Its height-one slice is a compact subset of \(K\). A finite neighborhood cover therefore gives rational polyhedrality of \(N\), or use the analogous finite-generation decomposition for nef classes. More explicitly, intersect the finitely many rational polyhedral neighborhoods with cones over small rational polytopes around this slice. Their finitely generated union covers \(N\); convexity again gives the finite global generating set.

Every nonzero rational generator of either cone is big. A rational big class has an effective Cartier multiple, so both entire cones consist of finite nonnegative real combinations of actual effective Cartier classes. This proves all equalities in statement 1. No assertion about effectivity of arbitrary irrational nonbig points is used: (CB) excludes those points from \(M\).

The invoked finite-generation statements are big-cone results in every dimension. They do not require abundance or existence of good models for arbitrary nonbig effective divisors. [KKL, Corollaries 3.4 and 3.7, Theorem 3.8, arXiv:1202.1164v3](https://arxiv.org/pdf/1202.1164) · [GLSW, Proposition 4.6, arXiv:2406.07307v2](https://arxiv.org/pdf/2406.07307)

## 3. Numerical classes determine the finitely generated ample models

KKL Theorem 4.2 decomposes \(\mathcal C\) into finitely many relatively open rational polyhedral cones \(\mathcal A_j\), with one marked normal projective ample model \(\phi_j:X\dashrightarrow Y_j\) on each cone. The zero class may be ignored. All other classes here are big by (1).

An arbitrary big rational divisor \(D\) whose numerical class lies in \(\Pi\) need not belong to the chosen finite-dimensional space of actual divisors. Choose a rational divisor \(D'\in\mathcal C\) with \(D'\equiv D\). Both individual section rings are finitely generated, again by KKL Corollary 3.7, since both divisors are big. Their Lemma 3.11 says their ample models are isomorphic **with the maps from \(X\) commuting**. Thus the finite list \(\{\phi_j\}\) accounts for the ample models of every big rational numerical class in \(\Pi\), including all numerical twists. This step is essential: numerical equivalence alone does not give identical section rings on an arbitrary variety. [KKL, Lemma 3.11 and Theorem 4.2](https://arxiv.org/pdf/1202.1164)

## 4. Every nonextracting target occurs in that finite list

Let \(f:X\dashrightarrow Y\) be a birational map to a normal projective target that extracts no divisor. No klt or \(\mathbb Q\)-factorial hypothesis is imposed on \(Y\). Fix a very ample Cartier divisor \(H\) on \(Y\) and a smooth resolution \(p:W\to X\), \(q:W\to Y\) of the graph. Set
\[
                              D=p_*q^*H.
\]
It is an integral Weil divisor, hence \(\mathbb Q\)-Cartier on \(X\). For every sufficiently divisible positive integer \(m\), in the common function field one has
\[
                    H^0(X,mD)=H^0(Y,mH).                             \tag{2}
\]
The forward implication from a section on \(Y\) follows by effective Cartier pullback to \(W\) and pushforward to \(X\). Conversely every prime divisor of \(Y\) has a strict transform on \(X\), because \(f\) extracts no divisor. Effectivity of \(mD+\operatorname{div}(u)\) on those source primes implies effectivity of \(mH+\operatorname{div}(u)\) on every target prime. Normality of \(Y\) then gives the target section. This proves equality as graded subrings after a common Veronese, not merely equality of dimensions.

The transferred system has no fixed prime on \(X\). For each source prime separately, choose a member of the free target system avoiding the generic point of its image under the graph map. If that image is a proper higher-codimension subvariety, choose a member not containing it; if it is a divisor, make the same choice at its generic point. The pulled back member has no fixed multiplicity along that source prime. After clearing the Cartier index, \(D\) consequently has a movable Cartier multiple. Equation (2) also proves it is big and nonzero. Thus \([D]\in M\setminus\{0\}\subset\Pi\).

Equation (2) identifies \(Y\) with \(\operatorname{Proj}R(X,D)\), using the target's ample polarization and a Veronese. Section 3 puts this marked map in the finite list \(\{\phi_j\}\). This proves statement 3 directly, with no need to assume the good-minimal-model conjecture or first count \(\mathbb Q\)-factorial targets. If target boundaries are the pushes of the same original real \(\Delta\), a commuting target isomorphism carries one pushed divisor to the other with all coefficients: this can be checked at their prime divisors. Hence the stronger marked finiteness gives the required unmarked finiteness of these labelled pairs.

## 5. Finite faithful groups and ordinary domains

Actual regular automorphisms preserve the full Cartier numerical lattice and \(N\). Actual pseudo-automorphisms of the \(\mathbb Q\)-factorial klt source preserve its full discrete numerical Weil lattice and \(M\); strict transform is well defined on that lattice. The latter is the lattice in GLSW §2.2.4; no claim that the Cartier lattice itself is stable under every small map is needed. [GLSW, §2.2.4](https://arxiv.org/pdf/2406.07307)

For a full-dimensional pointed rational polyhedral cone, a lattice-preserving linear automorphism permutes its finitely many primitive extremal-ray generators. An automorphism fixing them all fixes their real span, hence is the identity. Each faithful numerical group is therefore a subgroup of a finite permutation group. Restricting to maps preserving the original real boundary's exact coefficients retains this conclusion. A numerical kernel may remain infinite before passage to the faithful image; it is irrelevant to the asserted domain action.

Here is an explicit ordinary-domain construction for either finite faithful group \(G\) on its cone \(C\). Choose a rational linear functional \(\lambda\) not fixed by any nonidentity element of \(G\), avoiding finitely many proper rational subspaces. Define
\[
 \mathcal D=\{x\in C:\lambda(x)\le\lambda(gx)\text{ for every }g\in G\}.
\]
It is rational polyhedral. Every orbit meets it by minimizing the finite set of functional values. Choose an interior point of \(C\) outside the finite collection of equality hyperplanes; its orbit has a unique minimum, so \(\mathcal D\) has nonempty full-dimensional interior. If \(y\in g\mathcal D\cap\mathcal D^\circ\) for \(g\ne1\), write \(y=gx\) with \(x\in\mathcal D\). Then interior strictness gives \(\lambda(y)<\lambda(x)\), whereas the defining inequality for \(x\) gives \(\lambda(x)\le\lambda(gx)=\lambda(y)\), a contradiction. Thus whole nontrivial translates miss \(\mathcal D^\circ\), and no nonidentity group element stabilizes \(\mathcal D\). This proves the ordinary, actual-effective domain assertions.

## 6. Fixed-source contractions and the remaining gap

Let \(f:X\to Z\) be a surjective contraction with connected fibres and \(Z\) normal quasi-projective. Properness of \(X\) makes \(Z\) proper; a proper quasi-projective variety is projective. If \(0<\dim Z<\dim X\), the pullback of an ample Cartier class from \(Z\) is nonzero nef and nonbig. This contradicts \(N\setminus\{0\}\subset M\setminus\{0\}\subset\operatorname{Big}(X)\). If \(\dim Z=\dim X\), connected fibres and normality in characteristic zero imply that \(f\) is birational. Such a morphism extracts no divisor, so statement 3 gives finitely many possibilities, even with their markings. The remaining possibility is the point. This proves statement 4.

The hypothesis (CB) is the unpaid geometric condition for applying this criterion to any new source. It is not expected to hold universally: genuine nonbig nef or movable directions occur in many established cone-conjecture families. The criterion does isolate all difficulty outside the compact big region, in every dimension, without calling general nonbig abundance. It does **not** explain how an arbitrary real nonbig boundary is covered by actual rational effective translates, how its limiting automorphisms are realized, or how a general relative original-Cartier action is defined. Those are still parent obligations.

### Review priorities

An independent review must verify the finite rational enclosure, the exact finite-generation support and projection arguments, the numerical-model bridge of KKL Lemma 3.11, equality (2) for non-\(\mathbb Q\)-factorial nonextracting targets, the numerical Weil lattice, and all original-group/effectivity/ordinary-domain scopes. The statement makes no claim of novelty beyond this explicit assembly and no claim to solve the unrestricted conjecture. No source or previously frozen candidate was modified to create this note.

## Publication provenance

The [original source](../../../research/workspaces/ultimate-boss3-20261129-independent/main/session-20261130-compact-big-movable-criterion.md) and [B25 nonauthor review](../../../research/workspaces/ultimate-boss3-20261129-independent/informed-b/round025-review-compact-big-criterion.md) retain their exact bytes. This canonical copy adds only the separate editorial prefix and this provenance suffix, with any local links relocated. No mathematical repair or new theorem is introduced. Exact publication-copy review is a same-round supplement.

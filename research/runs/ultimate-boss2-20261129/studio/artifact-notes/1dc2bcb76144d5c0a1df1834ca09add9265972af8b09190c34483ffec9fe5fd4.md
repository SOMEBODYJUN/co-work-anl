# One rational boundary retaining the actual groups and every real weak target

Main research, 2026-11-29. Author: `/root`. New candidate for full nonauthor audit. This proves a reduction of the full real-coefficient obligations over the original base to rational coefficients. It does not prove the rational-coefficient Morrison–Kawamata conjecture. In particular it supplies no new arbitrary-dimensional orbit cover.

## 1. Statement with the original base and target convention

Let \(f:X\to S\) be the original projective morphism of normal complex quasi-projective varieties. Do not change its base or require connected fibres. Suppose
\[
 \Delta=\sum_{i=1}^m a_iD_i\geq0,\qquad
 (X,\Delta)\text{ klt},\qquad K_X+\Delta\text{ real Cartier},\qquad
 K_X+\Delta\equiv_S0.
 \tag{1.1}
\]
The \(D_i\) are the distinct components of the positive support and \(a_i>0\). The empty support is allowed. The numerical equivalence is defined by degrees on all complete curves contracted by \(f\). We do not identify it with a quotient by pullbacks of numerical classes of \(S\).

A weak log canonical model is a nonextracting birational map \(\phi:X\dashrightarrow Y/S\), with normal quasi-projective \(Y\) projective over \(S\), strict boundary \(\Delta_Y=\phi_*\Delta\), real Cartier nef adjoint, and the discrepancy condition in Li 2023 v1, §2.2. In particular targets may be nonfactorial and the map may contract divisors. Isomorphisms of targets are over the given \(S\); forgetting markings does not mean counting infinitely many maps to one target. The argument below proves equality of discrepancies wherever it is used, so does not rely on reversing a discrepancy-sign convention.

**Theorem.** There is a single effective rational boundary \(\Delta_0=\sum_i b_iD_i\) on the same \(X\), which can be chosen arbitrarily close to \(\Delta\), with the following properties.

1. \((X,\Delta_0)\) is klt, \(K_X+\Delta_0\) is rational Cartier, and \(K_X+\Delta_0\equiv_S0\). It has the same positive support and
\[
 a_i=a_j\quad\Longleftrightarrow\quad b_i=b_j.
 \tag{1.2}
\]
2. The actual coefficient-preserving groups agree exactly:
\[
 \operatorname{Aut}(X/S,\Delta)=\operatorname{Aut}(X/S,\Delta_0),\qquad
 \operatorname{PsAut}(X/S,\Delta)=\operatorname{PsAut}(X/S,\Delta_0).
 \tag{1.3}
\]
Thus the original Cartier nef problem, and either the original movable problem where its action is defined or the corrected intrinsic Weil problem of I002, have literally the same group, space, cone, faithful representation and domain requirements for the two pairs.
3. **Every** weak log canonical model marking of \((X/S,\Delta)\), simultaneously, is a weak log canonical model marking of \((X/S,\Delta_0)\). The latter target is crepant and numerically Calabi–Yau over the same \(S\). One does not have to choose \(\Delta_0\) again for different targets.
4. The induced map on unmarked isomorphism classes of those marked boundary targets is injective. Hence finiteness of all weak targets for this one rational pair implies it for the real pair. The same implication holds for the union of normal projective-over-\(S\) targets of connected contractions from all these weak models. In particular it also holds for contractions from the original fixed \(X\).

The converse implication at the level of the universal conjecture is immediate, because rational boundaries form a subclass of real boundaries. No equality of the two sets of weak models is asserted for the selected \(\Delta_0\). The rational pair may have additional weak models.

## 2. A finite-dimensional rational envelope, not a generic choice among countably many walls

For \(a=(a_1,\ldots,a_m)\), let \(V_a\subset\mathbb R^m\) be the smallest rational affine subspace containing \(a\). Concretely impose every relation
\[
 r_0+\sum_i r_i x_i=0\quad(r_i\in\mathbb Q)
 \tag{2.1}
\]
which is satisfied by \(a\). The space of such rows has finite dimension, so a finite rational basis gives all of them. The consistent rational affine system has a rational point and a rational direction basis, hence its rational points are dense. Every rational affine subspace containing \(a\) contains \(V_a\).

We will choose \(b\in V_a\cap\mathbb Q^m\). This is a stronger constraint than merely being a close rational solution of the numerical Calabi–Yau equation. The strength is what retains all weak targets simultaneously. No attempt is made to avoid countably many rational hyperplanes with a rational point.

Here are two elementary rationality facts used repeatedly. For a fixed normal variety \(Z\), let
\[
 Q_Z=\operatorname{WDiv}(Z)_{\mathbb Q}/\operatorname{CDiv}(Z)_{\mathbb Q}.
 \tag{2.2}
\]
The quotient need not be finite dimensional. For a fixed finite list of rational Weil divisors, however, their images and the image of \(K_Z\) span a finite-dimensional rational subspace of it. Since tensoring with \(\mathbb R\) is exact, the real Cartier locus of
\(K_Z+\sum_i x_iE_i\)
is the solution set of finitely many affine equations with rational coefficients in that finite span. In particular it is a rational affine subspace, or is empty. A rational solution yields a rational Cartier divisor: vanishing in \(Q_Z\otimes\mathbb R\) of a rational vector implies vanishing in \(Q_Z\).

Similarly put
\[
 T_{\mathbb Q}(X/S)=
 \{L\in\operatorname{CDiv}(X)_{\mathbb Q}:L\equiv_S0\}.
 \tag{2.3}
\]
The real span of this group consists of exactly the real Cartier divisors numerically trivial over \(S\). Indeed fix a finite rational Cartier list expressing a real divisor. The degrees on all contracted curves are rational rows on its coefficient space. Their span has finite dimension and a finite row basis, so their common kernel has a rational basis. This proves the assertion without limiting the set of curves in the definition. Consequently the simultaneous real-Cartier and numerical-zero locus of \(K_X+\sum_i x_iD_i\) is rational affine, by the finite-span argument in \(\operatorname{WDiv}(X)_{\mathbb Q}/T_{\mathbb Q}(X/S)\). It contains \(a\), hence contains \(V_a\).

On this affine space the klt condition is open near \(a\). Choose a log resolution of the finite support. The adjoint can be expressed as an affine rational combination of finitely many rational Cartier divisors, so its pullback and all boundary coefficients on that resolution depend affinely on \(x\). The finitely many coefficients on this fixed simple-normal-crossing resolution are strictly below one at \(a\). They stay below one in a sufficiently small relative neighborhood, which suffices for klt. Require in addition \(x_i>0\) and \(x_i\ne x_j\) whenever \(a_i\ne a_j\). The remaining equalities \(x_i=x_j\) are already rational relations in (2.1). Thus a rational point \(b\) in this neighborhood has (1.1)–(1.2) with rational coefficients.

Every coefficient-preserving regular or pseudo-automorphism permutes the finite support, and its permitted permutations are exactly those preserving the equality partition. Equation (1.2) therefore proves (1.3) as an equality of actual maps, with no finite-index loss. The geometric cones do not depend on the boundary; the corresponding numerical representations are the same representation of that same group. If a general nonfactorial Cartier-space action was undefined before, changing coefficients does not make it defined. On the intrinsic space of I002 the two actions are identical.

## 3. A numerical-zero nonextracting map is crepant once its target adjoint is Cartier

We record the precise geometric observation needed for arbitrary weak targets.

**Lemma.** Suppose \(D\) is a real Cartier divisor on \(X\), \(D\equiv_S0\), and \(\phi:X\dashrightarrow Y/S\) is a nonextracting birational map to a normal projective-over-\(S\) variety. If the strict pushforward \(D_Y=\phi_*D\) is real Cartier, then on a common projective resolution
\[
 p:R\to X,\qquad q:R\to Y
\]
one has
\[
 p^*D=q^*D_Y,\qquad D_Y\equiv_S0.
 \tag{3.1}
\]

Choose the compatible rational functions and canonical divisors when adjoints are involved. Because \(\phi\) does not extract divisors, every prime divisor of \(Y\) has the same valuation as a prime divisor of \(X\). Thus
\(E=p^*D-q^*D_Y\)
is \(q\)-exceptional. On every complete \(q\)-contracted curve \(C\), both terms have degree zero: the second is a pullback; the image \(p(C)\) is either a point or a curve contracted over the **same original \(S\)**. Hence \(E\equiv_q0\). The negativity lemma applied to both \(E\) and \(-E\) gives \(E=0\). This is the standard exceptional-divisor negativity statement, not a semiampleness or good-model assumption.

For a complete curve \(C_Y\subset Y\) contracted over \(S\), choose a complete curve \(C_R\subset R\) dominating it by projective multisection. Applying the projection formula to (3.1) gives \(D_Y\cdot C_Y=0\), which proves the last assertion. This proof works without requiring \(X\) or \(Y\) to be factorial, since the two divisors being pulled back are explicitly real Cartier.

For adjoints of an effective klt pair, (3.1) gives equality of log discrepancies of all divisorial valuations. In particular the target is klt and its adjoint is nef over \(S\). Therefore every nonextracting birational map with the target adjoint real Cartier is already a weak log canonical model of a numerically Calabi–Yau source in the convention under consideration. No strict discrepancy improvement for contracted source divisors is claimed; that would be a different minimal-model convention.

## 4. Simultaneous retention of all real weak models

Fix **any** weak model marking \(\phi:X\dashrightarrow Y/S\) for the real pair. Put \(D_i^Y=\phi_*D_i\), with zero when \(D_i\) is contracted. The locus
\[
 L_Y=\left\{x\in\mathbb R^m:
 K_Y+\sum_i x_iD_i^Y\text{ is real Cartier}\right\}
 \tag{4.1}
\]
is rational affine by (2.2). It contains \(a\), by the definition of the real weak model. Thus
\[
 V_a\subset L_Y.
 \tag{4.2}
\]
In particular the one rational point \(b\) chosen in §2 lies in \(L_Y\), and its target adjoint is rational Cartier. Apply the lemma to
\(D=K_X+\Delta_0\).
Its pushforward is \(K_Y+\phi_*\Delta_0\), using canonical divisors from the same rational top form. We obtain crepancy, numerical triviality over \(S\), and klt of \((Y,\phi_*\Delta_0)\). The marking is consequently a weak model for the rational pair.

There was no choice depending on \(Y\) in this argument. Equation (4.2) holds for every member of an arbitrarily large collection of real weak targets, since it follows from the defining minimality of \(V_a\). This proves the simultaneous assertion for all targets, including all their different markings and divisorial contractions. It does not invoke local finiteness of chambers, termination, abundance, or the cone conjecture.

## 5. Forgetting markings without losing the boundary condition

Let \(B=\{b_i\}\) be the finite set of positive rational coefficients chosen above. By (1.2) there is a well-defined injective function of coefficient values
\[
 \tau:B\longrightarrow\{a_i\},\qquad \tau(b_i)=a_i.
 \tag{5.1}
\]
For every model in §4, the real target boundary is obtained by applying \(\tau\) to each nonzero coefficient of the rational target boundary. Indeed a nonextracting birational marking gives a bijection between the noncontracted source primes and the target primes; distinct noncontracted divisors do not merge into one prime. Contracted boundary components contribute zero to both strict pushforwards. There is no sum of their coefficients on another target prime.

Suppose two targets from the real collection become isomorphic over \(S\) as rational boundary pairs. The isomorphism preserves each rational coefficient value, hence preserves the corresponding real coefficient value by (5.1). It is also an isomorphism of the original real target pairs. Therefore their unmarked real isomorphism classes inject into the unmarked rational isomorphism classes. This checks the boundary as well as the underlying target variety. If the convention forgets boundaries too, the same underlying target inclusion is already sufficient.

Every contraction \(h:Y\to Z/S\) from a real weak model is also a contraction from that same \(Y\) regarded as the rational weak model: projectivity, normality, surjectivity and \(h_*\mathcal O_Y=\mathcal O_Z\) are independent of the boundary coefficients. Thus the set of normal projective-over-\(S\) contraction targets for the real collection is contained in the corresponding set for the rational collection. Finiteness of that latter set implies finiteness for the former. If a finite list of rational target pairs is used instead of marked objects, its isomorphisms transport the contractions over \(S\), so the same conclusion holds for the union over unmarked models.

No morphism of bases has been used anywhere. The argument retains the original \(S\), even when \(X\to S\) has disconnected fibres. It gives no new implication from a weak domain on a quotient by lineality to an ordinary domain; the domain on the original cone is identical for the two coefficient choices and must already satisfy the requested strength in the rational problem.

## 6. Consequences for the remaining research problem

For each real pair there is one rational pair on the same source with the exact acting groups and every one of its weak targets retained. Consequently solving the arbitrary-dimensional rational-coefficient version over the original bases is sufficient for the full real-coefficient domain and finiteness obligations. Conversely the universal real-coefficient theorem includes its rational subclass. This is an equivalence of the universal problems, not an assertion that either has been solved.

Combining this theorem with I002 gives a further exact reduction: the rational \(\mathbb Q\)-factorial version, with the same ordinary-domain strength, finite-sum effective cones, original base and unmarked weak/contraction-target convention, suffices for the general normal version after the necessary explicit intrinsic-Weil correction of the movable formulation. A small factorialization of the selected rational pair is crepant and remains rational; I002 transfers the original Cartier nef cone, the intrinsic movable action and both target sets in their stipulated senses. This does not authorize replacing the Cartier space silently on a nonfactorial source.

For the **absolute cone assertions**, Main R013 further reduces the needed \(\mathbb Q\)-factorial inputs to \(q=0\); the present theorem means those inputs can be required only for rational boundaries. Main R013 is itself awaiting nonauthor audit. Its Albanese argument by itself does not yet give the analogous reduction for all weak-model finiteness assertions. None of these reductions constructs the missing global orbit cover on arbitrary \(q=0\) rational klt numerical Calabi–Yau pairs.

### Sources and internal dependencies

The geometric weak-model convention and original-base finiteness reading are from Z. Li, *On the relative Morrison–Kawamata cone conjecture (II)*, [arXiv:2309.04673v1](https://arxiv.org/html/2309.04673v1#S2.SS2), §2.2 and Theorem 1.5/Remark 6.1. Only those definitions are used here, not its conditional cone or good-model theorems. The exceptional-divisor step is O. Fujino, *Fundamental theorems for the log minimal model program*, [author PDF](https://www.math.kyoto-u.ac.jp/~fujino/fundamental5.pdf), Lemma 4.16(1): an exceptional real Cartier divisor whose negative is relatively nef is effective. Apply it with both signs to a relatively numerically zero exceptional divisor. The same argument is instantiated in I002, §2. The linear-algebra envelope, target-Cartier specialization and coefficient-value injection are proved explicitly above.

Internal dependencies for the last section are the exact reviewed I002 intrinsic-space manuscript and its preferred R004 review, and the frozen Main R013 statement. Those dependencies do not count as a nonauthor review of the present proof. The original scope documents remain unchanged and all arbitrary-dimensional absolute and relative A/B/C obligations remain OPEN.

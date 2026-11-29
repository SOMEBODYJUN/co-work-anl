# Main review of independent round 002

Reviewer: `/root`, not the author. Date: 2026-11-29. This is an internal mathematical review, not machine-checked verification or external peer review.

Reviewed complete file: `research/workspaces/ultimate-boss1-20261129/independent/round002.md`.

Reviewed SHA-256: `c14135467f014ee69f3d51b0c5b89a18a049d9022418da89271052d6dcf6e7b7`.

## Proposition 2.1: vertical lineality over a Q-factorial base

The normalization is performed on actual divisors. For each base prime the minimum coefficient divided by its pullback multiplicity makes the residual divisor nonnegative above that prime, with at least one omitted component. The negative part lies above codimension at least two; the positive part omits a component above every base prime. Both are very exceptional. Q-factoriality is used on the base to make the normalizing Weil divisor real Cartier; it is not silently inferred from the source being Q-factorial.

Main opened the primary paper and checked the exact statement of Birkar, *Existence of log canonical flips and a special LMMP*, Lemma 3.3, pp. 334–335, and its use in Theorem 3.4 on p. 336: [primary PDF](https://www.numdam.org/article/PMIHES_2012__115__325_0.pdf). The lemma requires the negative part to be very exceptional and the negative of the divisor to be nonnegative on very general contracted curves of each of its components. The note supplies these hypotheses with the correct signs. Applying it to both signs is justified by closed movability of both classes. The approximation argument uses one countable sequence and its countable collection of relative base loci, so it verifies the required very-general-curves condition without claiming nefness on all curves.

An effective class in closed movable lineality has zero generic fibre degree. The chosen ample degree functional is positive on every horizontal prime and nonnegative on the closed movable cone, so an effective representative is vertical. Relative dimension zero is treated separately. Thus the asserted vanishing of actual effective lineality follows. The proof does not show that the entire closed movable cone is nondegenerate, and makes no such claim.

Review conclusion: the proof supports the stated all-dimensional exclusion under the base Q-factoriality assumption, including the divisor-level pullback assertion. No canonical-class or minimal-model assumption was introduced.

## Proposition 2.2: actual boundary and complete group in the fourfold

The small resolution is the explicit plane bundle over the ruling parameter. The two relative hyperplanes have class H-F and contain the exceptional section; their two normal equations are independent along that section. Pullback to the elliptic surface therefore gives simple normal crossings along the full exceptional surface. The canonical calculation is K_X=-3H+F and the half-sum boundary has class H-F. The resulting klt pair is relatively log Calabi–Yau. The source is smooth, while the base is non-Q-factorial, in agreement with the exclusion proposition.

The fibre over the vertex is the entire rational elliptic surface. Its contracted curves detect the full Neron–Severi lattice of that surface, so the relative numerical-space identification is checked using the required contracted-curve definition. Integral reduced elliptic fibres away from the vertex justify the relative ampleness of every positive-degree line bundle there. Relative generation off the codimension-two exceptional surface and twisting by the pullback of a sufficiently ample base divisor supply actual effective movable representatives. The positive half-space is obtained by real combinations of rational classes. The pencil of hyperplanes H-F supplies the opposite boundary direction, without making F numerically zero on the exceptional surface.

The vertical-class kernel is computed with actual Picard groups before passing to real spans. The generic field extension is purely transcendental; no additional rational points appear on the elliptic curve under that extension. Minimal elliptic-surface automorphisms extend every translation and inversion. Consequently the full pair-preserving group, not merely an exhibited subgroup, is the Mordell–Weil lattice semidirect inversion. The quotient of the degree-zero Picard lattice by ZF is torsion-free of rank eight. Its affine action on the degree-one quotient slice is faithful.

The equation g(u)-u=2F follows from u^2=-2 and invariance of the surface intersection pairing. The direction u has degree zero and is not effective. At positive degree a nonzero translation has nonzero displacement in the quotient by RF, so this computation does not provide the needed numerical kernel. The proposed half-box is a fundamental polytope for the entire lattice semidirect inversion. Taking its cone and inverse image, including both signs of F, gives a rational polyhedral cone inside the actual cone. Faithfulness on the slice verifies the ordinary-domain separation and stabilizer conditions.

Review conclusion: the construction and full-group calculation support the four stated properties. This is a positive benchmark with an effective boundary line, not a counterexample to the ordinary effective cone conjecture. No novelty or exhaustive prior-art claim is made.

## Remaining obligation and next dispatch

The kernel obstruction in section 3 correctly requires identity on the entire quotient by the effective boundary line, not only one vector with a boundary-valued displacement. The third independent dispatch will test a proposed no-kernel lemma when the fibration actually factors through a birational modification of the base, and then investigate whether the requisite factorization exists without modifying X. The complete original A+B+C problem remains OPEN.

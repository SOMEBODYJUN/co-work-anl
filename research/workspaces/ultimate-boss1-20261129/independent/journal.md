# Independent research journal — ultimate-boss1-20261129

## Round 001

One external research-line dispatch. The mathematical inputs from this project were the obstacle packet and this initially empty journal. The two constructions and exact group/cone computations are in [round001.md](round001.md), SHA-256 `15970714bbcd3b600be622719e669d0af6195e0554d767b3392e1cfdcf442080`.

- Proposition 1.1 gives a projective klt log Calabi–Yau sixfold and a boundary-coefficient-preserving pseudo-involution sending a basepoint-free Cartier prime to a Weil prime that is not real Cartier. On the common small resolution its class pairs to one with a curve annihilated by all pulled-back Cartier classes. The non-ℚ-factorial extension of the full Cartier-space action fails.
- Proposition 2.1 computes a smooth elliptic threefold over the projective plane. The relative lattice has rank two, its full pseudo-automorphism group contains a shear, its actual effective movable cone has an ordinary rational polyhedral domain, and its closed rational hull has a weak domain but no ordinary domain, even after finite index. The geometric model and its involutions are due to Kawamata, Example 3.8(4). The truncated boundary and the full-group interval were inspected separately.
- Propositions 1.1 and 2.1 are derivations by this research line, pending independent review. The index choice $d=1$ or $2$ in Proposition 2.1 is immaterial to the stated existence result and was not computed here. The example does not settle arbitrary-dimensional A or C or the ℚ-factorial actual-effective B.

Next discriminating test: determine whether a shear displacement can lie on a nonzero *effective vertical* part of the lineality for a projective klt family with actual vertical numerical classes. Check both the generic Picard class and relative intersections, then test convex-domain coverage for the full group.

## Round 002

One new actual dispatch. [round002.md](round002.md), SHA-256 **c14135467f014ee69f3d51b0c5b89a18a049d9022418da89271052d6dcf6e7b7**, contains the proofs.

- For every normal complex projective contraction with $\mathbb Q$-factorial base, normalizing the coefficients of a vertical real Cartier divisor over each base prime and applying Birkar's Lemma 3.3 to both signs shows that closed movable lineality meets the space of vertical classes only in zero. Its intersection with the actual effective cone is likewise zero. The argument only needs the particular normalized base divisor to be real Cartier.
- There is a smooth projective klt fourfold over a non-$\mathbb Q$-factorial base with effective boundary $\Delta$ and $K_X+\Delta\sim_{\mathbb Q}f^*(-2H_Y)$. Its actual effective movable cone is $\{D\cdot F>0\}\cup\mathbb RF$ in the rank-ten relative lattice. Both signs of $F$ are effective and movable. An honest coefficient-preserving translation satisfies $g([P]-[O])-([P]-[O])=2F$. The input $[P]-[O]$ has degree zero and is outside the effective cone.
- The full group acts faithfully modulo the surviving effective line $\mathbb RF$. On the quotient slice it is $\mathbb Z^8\rtimes\{\pm1\}$. Lifting the cone over a rational half cube proves an ordinary fundamental domain for the actual cone. This exhibits the geometric displacement without producing a counterexample to actual B.
- The exact next target is a nontrivial kernel in the faithful numerical action modulo an effective line fixed pointwise, or an independently verifiable invariant pairing excluding the kernel. Neither A, C, nor arbitrary-dimensional ordinary actual B is settled. The second-round deductions await independent review.

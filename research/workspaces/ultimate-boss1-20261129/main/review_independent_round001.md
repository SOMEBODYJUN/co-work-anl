# Main review of independent round 001

Reviewer: `/root` (not the author). Date: 2026-11-29. Type: conventional mathematical review plus exact integer matrix replay, not formal verification or external expert review.

Reviewed file: `research/workspaces/ultimate-boss1-20261129/independent/round001.md`.

Reviewed initial SHA-256: `3c438f3c9ede5c3bf8fb68804e8ded75a6f716a7148327787200dad856b72652`.

The author corrected mathematical delimiters and the displayed involution notation. Main re-read the complete corrected note; the mathematical claims and proofs reviewed below are unchanged. Final reviewed SHA-256: `15970714bbcd3b600be622719e669d0af6195e0554d767b3392e1cfdcf442080`.

## Inputs and scope

Read the full note, the fixed original mission and definitions, and Kawamata's original preprint Example 3.8(4), preprint p. 15, [arXiv:alg-geom/9701006](https://arxiv.org/pdf/alg-geom/9701006). Replayed `main/replay_shear.py`. Main had previously read the uploaded sixfold double-cover construction, which is a different construction of the same Cartier-action obstruction. Thus Main does not claim an input-isolated discovery; this is a nonauthor review of the explicit statements in this frozen note.

## Proposition 1.1

The incidence resolution is projective and a smooth plane bundle. Its exceptional fibre is a curve, and the ruling line bundle has degree one on it. Smallness proves the crepant equality; the constructed normal Gorenstein product and the explicit simple-normal-crossing boundary on the smooth small resolution give all klt and numerical-triviality hypotheses. The involution and its inverse are regular on a big open whose complement has codimensions two and three, and the coefficients are actually preserved. The degree-one transformed class versus degree-zero pullback classes proves failure for real Cartier divisors and for the downstairs Cartier numerical subspace. No unproved assertion that all Weil divisors pull back was used: pullback is invoked only in the contradiction assuming real Cartierness.

Conclusion of this review: the explicit proof supports the stated non-Q-factorial representation obstruction. It does not refute the standard Q-factorial conjecture. The prior uploaded Delta=0 construction has stronger singularity/boundary hypotheses; this simpler independent log-pair construction is not represented as a stronger theorem.

## Proposition 2.1

The two families of 54 contracted curves establish the two independent relative intersection coordinates. This pays the otherwise unjustified passage from the absolute Picard lattice to the relative one. The finite-flat double-cover involutions exist away from codimension-two loci and their divisor identities hold in codimension one. The source gives the same model and transformed divisor classes.

The nonintegral bidegree-(2,2) locus has codimension at least two by the finite list of factorization types. Evaluation at a fixed base point is surjective; the incidence dimension bound and properness of its projection give a zero-dimensional or empty nonintegral-fibre locus for a general choice. Together with absence of identically zero equations and flatness, this proves that each vertical prime over a base curve is the full reduced pullback of that curve. All vertical numerical classes are therefore zero. Horizontal effective primes have positive degree. This justifies the actual missing boundary rather than inferring it from closure.

The integral full group preserves generic-fibre degree. On the height-one section it consequently lies in the affine group t -> +/-t+m, and the two exhibited involutions force its translation lattice to have index one or two in Z. This proves the asserted existence of an ordinary domain for the full group on the actual effective cone. An alleged ordinary domain on the closed half-plane must contain a nonzero boundary ray and a positive-height point; its height-one interval is unbounded, hence overlaps its translate by 2 in the interior. That contradiction works for the full group and does not confuse a subgroup domain with a full-group domain.

Exact replay output: the relative product is `[[3,2],[-2,-1]]`; its difference from the identity squares to zero; it fixes `(1,-1)` and preserves the covector `(1,1)`. Therefore its kth power is I+kN for every integer k. The computation is only a check of the displayed matrices, not a proof of the geometric hypotheses.

Conclusion of this review: the note gives a valid geometric separation of the actual effective strong-domain statement from the stronger rational-hull strong-domain statement, using the stated general threefold. It confirms that a nonzero relative irregularity direction can occur in the correct numerical space, while the earlier product-of-curves test killed that direction numerically.

## Open parent obligations

No full-dimensional arbitrary-variety cone theorem is inferred. Absolute A/B/C and general relative A/B/C remain open in this run. In particular, the half-plane obstruction occurs on the added rational boundary; the actual effective cone in this example has a strong domain. The whole target cannot be marked PASS from these propositions. Priority has not been researched exhaustively and is not claimed.

# Nonauthor review: effective cusp obstruction and absolute nef criterion

Reviewer `/root`; conventional mathematical and primary-statement review, 2026-11-29. Reviewed the complete `informed-a/round001.md`, SHA-256 `c748b92440e4062ba1a331c82031ea63701fde8176a13393bc8664c58c8b2e65`. No authorship in the submitted arguments. This is an internal review, not an independent proof of the external preprint used below.

## Effective cusp obstruction

The primitive vectors `(m*m+1,m)` have gcd one, their rational rank-one rays approach the standard cusp, and the cusp stabilizer preserves the absolute value of their second coordinate. Extremality in the positive-semidefinite cone forces any contained rank-one ray to be one of a finitely generated cone's rank-one generators. The first obstruction follows for finite collections of such cones, including ones with real generators.

The ample strengthening requires more than a limiting argument. The note pays it: at `c>0`, the slope `b/c` on each original finite cone is bounded by its generator slopes. An integral cusp-stabilizer matrix changes it by an integer and a sign. On a fixed bounded interval only finitely many such translations can enter. The union is therefore closed in a neighborhood of each of the omitted rank-one points. A small positive rational multiple of the identity then gives omitted ample classes. This avoids the incorrect inference that omission of a boundary point alone implies omission of nearby interior points.

Conclusion: the proof refutes the specified ordinary-projective-neighborhood criterion, using the actual abelian-surface numerical group. It does not refute the global cone theorem or cusp reduction in other topologies.

## Absolute criterion

Primary statements checked directly:

- [Serebrennikov, arXiv:2604.27303v2, Theorem 5.6](https://arxiv.org/html/2604.27303v2): finite coefficient-preserving automorphism orbits of ample integral numerical classes at each fixed positive integral volume for a projective klt rational zero-pair.
- [Looijenga, Proposition–Definition 4.1 and Application 4.14](https://webspace.science.uu.nl/~looij101/conepaper.pdf): equivalence between finite extreme-point orbits of the convex hull of open-cone lattice points and polyhedral type; the associated fundamental-domain construction.
- [Li–Zhao, arXiv:2206.13701v8, Theorem 2.8 and Lemma 5.1(1)](https://arxiv.org/html/2206.13701v8): the nef intersection of a rational effective cone is rational polyhedral, and effective nef classes lie in the rational hull, without a good-model hypothesis for these nef assertions.

The rational auxiliary-boundary replacement preserves exactly the coefficient-equality partition, so its coefficient-preserving automorphism group equals the original one. Each extreme point lies among the integral ample points; its top intersection is a positive integer. Hence a common volume bound and the fixed-volume source theorem give finite orbits, whereas finite orbits imply the bound by invariance. Looijenga applies to the pointed absolute ample cone and the actual integral numerical lattice. Finite-stabilizer cutting supplies the stipulated ordinary separation.

The actual effective-nef statement correctly keeps an additional numerical-effectivity condition. If an effective rational polyhedral covering exists, its translates cover the ample cone inside the rational hull; Looijenga's final covering clause then gives the entire rational hull. Thus equality of the two cones is a necessary consequence, not a definition. Conversely, numerical effectivity on all rational nef rays gives that equality and allows the domain to be used.

For the contraction consequence, two existing contractions whose ample pullbacks lie in the relative interior of the same face of the finite domain kill exactly the same curves, because each curve gives a nonnegative linear functional on the whole domain. A connected projective fibre cannot have positive-dimensional image if all its curves are contracted. The image in the product of the targets has finite birational projections; normality of the targets makes those projections isomorphisms. This avoids identifying section rings from numerical equivalence. Only targets of actual contractions from the fixed X are covered.

## Verdict and remaining mathematical work

The submitted deductions are supported at the stated scope, conditional on the explicitly cited external Theorem 5.6. The uniform bound on the extreme ample lattice-point volumes is NOT established. Numerical effectivity on rational nef boundary rays is also NOT established in general. This is a reformulation with a precise scalar obstruction plus a rigorous rejected local strategy, not a solution of A, B, or the all-model conclusion C. No originality or exhaustive literature comparison is asserted.

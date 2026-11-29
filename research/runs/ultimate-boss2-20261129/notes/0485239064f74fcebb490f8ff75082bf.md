# Independent line, completed dispatch 001

Run `ultimate-boss2-20261129`. Branch `rebuild/research-v2`, initial commit `e4ced2f02912f7368fa87283765b16ffbb106e7b`. Date 2026-11-29. This is one dispatch/round. Both manuscripts are by this line and remain to be audited by a different author. No parent PASS is claimed.

## Actual results

**1. A counterexample to the unqualified Cartier representation.** An explicit projective Gorenstein canonical toric threefold \(X\) with effective rational klt boundary \(\Delta\) has \(K_X+\Delta\sim_{\mathbb Q}0\). Its exact support- and coefficient-preserving groups are \(\operatorname{PsAut}(X,\Delta)=(\mathbb Z/2)^3\) and \(\operatorname{Aut}(X,\Delta)=1\). The inversion \(-I\) sends an effective ample Cartier divisor to an effective Weil divisor violating the local real-Cartier equations, with three nonzero circuit residuals \(2,2,2\). On a projective small \(\mathbb Q\)-factorialization its numerical strict transform has positive degree on a curve that annihilates every Cartier class pulled back from \(X\). Hence the action on the Cartier \(N^1(X)\) demanded for all models does not generally exist. For the two-dimensional Cartier space in this example, the full Cartier-preserving subgroup is trivial and the actual nef and movable cones are explicit rational wedges. The faithful full-group action on a corrected five-dimensional Weil-class space is computed separately. This disproves the broad representation convention, not Li's standard \(\mathbb Q\)-factorial weak statement or unmarked finiteness.

**2. An all-dimensional no-shear theorem in the \(\mathbb Q\)-factorial setting.** Under the exact hypotheses of §1 of `vertical_shear_001.md`, the finite-dimensional span \(W_v\) of vertical divisor classes is exactly the lineality of the actual effective cone. Actual over-base pseudo-automorphisms have finite image there, and the joint action of their faithful numerical group on \(W_v\) and \(V/W_v\) is faithful. Consequently every full-dimensional rational polyhedral cone contained in the actual effective cone has finite stabilizer. In particular **a weak rational polyhedral domain on the actual effective movable cone always refines to an ordinary one**. The existence of the input weak domain on the actual cone remains conditional.

**Geometric mechanism.** A rational effective vertical movable limiting direction \(D\) has a small good adjoint model, by numerical-dimension-zero abundance on the generic fiber and Hacon–Xu's open-extension theorem. On that model perform a second, big, movable adjoint MMP over the semiample contraction of \(D\). On its output every \(H+nD\) in a common positive tail is nef. For a shear orbit the actual strict transforms of \(H\) have these numerical classes. The proof recognizes their two consecutive markings by negativity on a common resolution and smallness over the \(\mathbb Q\)-factorial target. It never identifies section rings using numerical equivalence alone.

## Smallest remaining obligation

For the \(\mathbb Q\)-factorial actual movable problem, construct a weak rational polyhedral domain **contained in** \(\overline{\operatorname{Mov}}(X/S)\cap\operatorname{Eff}(X/S)\) with exact coverage there. The domain on the rational hull that results from adding closed-cone lineality need not meet this condition. The proof here needs no additional shear-elimination premise. A polyhedral cover without weak separation is not the input of the finite-stabilizer subdivision. In the unrestricted non-\(\mathbb Q\)-factorial problem, one must explicitly change the numerical space or the acting group. Full A, B and the two unmarked C assertions are not established.

## Rejected and unpromoted routes

A formal integral shear of a half-space gives no geometric counterexample on the actual effective cone. Elliptic fiber-product translations suggest that degree-zero nonvertical directions can occur in its closure, but that observation supplies no such direction as a nonzero effective divisor of generic degree zero. The positivity of effective generic-fiber divisors eliminates that putative identification. Neither the exploratory elliptic construction nor a claim about all of Li's rational hull is used. The two manuscripts supply the actual proof and exact numerical witness.

## Reproduction and exact files

From this directory run `python toric_circuits_001.py | cmp - toric_circuits_001.out`. The run exited 0; the captured output is exactly reproducible. The code enumerates faces using rational arithmetic, verifies the common small refinement, the circuit defects, the torus critical values and the regular sign subgroup. The arguments about singularities, all pseudo-automorphisms, MMP models, and orbit separation are in the manuscripts.

| File | SHA-256 |
|---|---|
| `toric_cartier_001.md` | `900e6772153ffef90d0cd06fd03e5c896852b0b17f95778611ac7bc29589b651` |
| `vertical_shear_001.md` | `691ee249e37afde3ea60d71a1bfe34e6b9ead44feb24203e09c3a1828c8b7e7d` |
| `toric_circuits_001.py` | `c0acb27dfcfac5710d37ca9fc2b0bb99d72f0cbf4fff8f150547670c0ae5a988` |
| `toric_circuits_001.out` | `3f7a36ab511a937a40dd06809378e20c550f2fe0d0c05edb08a0518d9fa6c97d` |

## Input and source audit

The repository inputs actually read were `AGENTS.md` (SHA-256 `0d925fe0a1c514e3c072b856ce87d5073ce99bfa97a092d24d9aec469df1ad7a`), `prompts/research-line-design.md` (`4f79fb969f6d41aa3063bab906319be1f736acf32cd46748f887c99d3e6122ae`), `research/runs/ultimate-boss2-20261129/packet-obstacle.json` (`4154d955f2d9199181ab9b47af71d64bfbf1d8da17101a56a5587d0a28c6eb16`), and this line's initially empty journal/template. Parent clarifications requested exact numerical noninvariance and a fixed eventual nef chamber. The packet carried the original and two formulation excerpt hashes `f1aa7ca43bcff65f02bd5f0e99c78278f6b5720cbec4d56e9c182e51444da16c`, `3728e0bb32149dcf7022275a00ff2606f238c2dd5c84a79def5e596ae3a7b299`, and `e2c46e5b098ade7c41f9c25a73c75556ec57fd634d7da86f4e39354071a53953`; those underlying files were not opened separately. No other line's draft, registry, prior Boss conclusion or other workspace was read.

The following publicly retrieved sources are load-bearing. Their versioned locators and theorem numbers identify the text checked; the SHA-256 values above refer to the exact local files, not to remotely retrieved PDF bytes.

- Zhan Li, *On the relative Morrison–Kawamata cone conjecture (II)*, arXiv:2309.04673v1, §2.1 for the action, Lemma 2.1 for small good model lifting, Definition 3.3 and Proposition 3.6 for the domain/hull distinction. https://arxiv.org/html/2309.04673v1
- Hacon–Xu, *Existence of log canonical closures*, arXiv:1105.1169v3, Theorem 1.1 and Corollary 2.9. The former demands a good model over an open subset and the non-klt strata condition; rationality, klt, and the needed open subset are all checked here. https://arxiv.org/pdf/1105.1169v3
- Gongyo, *Abundance theorem for numerically trivial log canonical divisors of semi-log canonical pairs*, Theorem 1.2, over projective complex fibers with rational boundary. https://www.ms.u-tokyo.ac.jp/~gongyo/papers/abundance_sub6.pdf
- Birkar–Cascini–Hacon–McKernan, *Existence of minimal models for varieties of log general type*, JAMS 2010, Theorem 1.2 for klt relatively big adjoints. https://doi.org/10.1090/S0894-0347-09-00649-3
- Cox–Little–Schenck, *Toric Varieties*, normal fans, support functions, numerical equivalence, and Gorenstein toric singularities, §§2.3, 4.2, 6.1, 6.3 and 11.4. https://dacox.people.amherst.edu/toric.html
- Batyrev, *Dual Polyhedra and Mirror Symmetry for Calabi–Yau Hypersurfaces in Toric Varieties*, arXiv:alg-geom/9310003v1, §§3.1–3.2 and Theorem 4.1.9. https://arxiv.org/pdf/alg-geom/9310003

Public background checked but not used as premises included Kawamata's 1997 elliptic case (Lemma 3.5), the Li–Zhao relative work, and the 2025 MKD preprint's weak rational-hull conventions. There is no novelty claim or transfer of a published theorem to hypotheses outside its statement.

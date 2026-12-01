# R019 · The ruled-surface contraction and two frozen reviews

Researcher /root/boss2_execution_r019, 2026-12-01. One substantive round in RUN ultimate-boss2-20261129. The two nonauthor verdicts below are complete. The new ruled-surface theorem is a candidate awaiting its own different-author review.

## New geometry

On the terminal weighted opposite \(V\) of the three-net fivefold, the complete section Proj of \(-2B+2H_1+5H_2+5H_3-E_{1h}\) contracts the rulings of exactly 64 disjoint \(\mathbb F_1\)'s. The new singular lines of \(V\) form their negative sections. Each is carried isomorphically onto its image. At each point of an image curve the transverse target is the affine cone on \(\operatorname{Bl}_p\mathbb P^3\) embedded by \(2H-E\), of multiplicity seven. The chart gluing retains all quadratic terms of the actual octad. It identifies the scheme fibre with the reduced coarse weighted line \(\mathbb P(1,2)\).

The relative Proj for the marked projection \(H_1-E_{1h}\) is the graph of projection from the octad point on the common target. It is smooth and replaces the ruled surfaces by 64 reduced \(\mathbb P^1\times\mathbb P^2\)'s. Relative Picard rank one and actual descent for degree-zero lines prove a full classification over this fixed target. Its only projective normal small birational models over it are the starting weighted opposite, the contraction target itself, and the smooth graph. Projectivity ties the choices on all 64 image curves together.

A large positive wall multiple plus the direction polarization is ample on this smooth graph and misses every original-fibration-preserving translate of the horizontal chambers. The geometric generic fibre over the direction plane is birational to a smooth fibre product of two rational elliptic surfaces, with irregularity zero. The original plane fibration has geometric generic irregularity three. No absolute birational automorphism exchanges these two specified base function fields. The status of other absolute fibration changes remains open. [Proof](ruled_surface_wall_and_smooth_opposite_r019.md)

The [checker](check_ruled_surface_wall_r019.py) verifies 4,096 labelled tests, the invariant ring through degree seven, the even chart's vertex ideal through degree ten, and the coefficient-symbolic quadratic transition. The [384-byte replay](check_ruled_surface_wall_r019.out) agrees byte for byte. The all-curve argument, local analytic identification and relative Proj classification use the proof in the manuscript.

## Reused inputs and exact reviews

The R018 horizontal incidence supplies the Picard marking, the finite horizontal list, and its behaviour under the original-fibration-preserving group. R018's weighted construction supplies the actual sign quotient and its simultaneous 64 curves. A019 supplies the complete absolute nef chamber and generation of the specified rational lines. The new proof supplies the next facet's complete exceptional locus, its scheme fibres, its opposite graph and the three-model classification over that new target. [Horizontal chambers](../informed-a/horizontal_chambers_fivefold_r018.md) · [Weighted contraction](../informed-a/weighted_second_flop_fivefold_r018.md) · [Weighted opposite nef theorem](../informed-a/weighted_opposite_nef_fivefold_r019.md)

| Frozen theorem | Verdict | Revision | Ordered evidence occurrences |
| --- | --- | --- | ---: |
| A019 complete weighted opposite nef chamber | Approve | c8c7d4649f21a6338595b9c8e8bd3ad372f3332c2132170e0590c80ed458a0bb | 12 |
| A019 sectional genus and rigidifying support | Approve | 40bc44cf70bef5020d831cf8fe3cec6a17f1eb676d78e75a3b1f6dfc37a0955f | 9 |

The first review verifies the two scheme ideals, true generated sections on the two blowups, numerical necessity, sufficiency on all curves and exact Cartier index two. The second verifies the two signed-bigness regimes with their correct original-boundary hypotheses and the fixed \(E^3/E^2\) example. The latter refutes bounded support degree for the same prescribed polarization even at fixed top degree 162 and fibre degree three. Existence of a different bounded witness is open in general. [Weighted review](review_weighted_opposite_nef_r019.md) · [Sectional-genus review](review_sectional_genus_rigidifying_r019.md)

| Sealed B019 item | Bytes | Raw SHA-256 |
| --- | ---: | --- |
| ruled_surface_wall_and_smooth_opposite_r019.md | 24875 | 9603edc11a7dd21bf01a065742d4a0705868251b8ef1852c04ea178e1587d8bb |
| check_ruled_surface_wall_r019.py | 3716 | 07ce86c15e219f385bd377affc10cf992716819fe21a7a388e8184f0154086b7 |
| check_ruled_surface_wall_r019.out | 384 | ae8cd9110c32e059b873b40d6dbf5b4683f97c1617a925712f3f96f4c90a79f1 |
| review_weighted_opposite_nef_r019.md | 11777 | 7b56a046d9ea7762e6ac2b7d8a90b5c5f245836fb5931d8d44b15f3e289745ec |
| review_weighted_opposite_nef_r019.json | 3846 | 412474ee30247fa8c3dcc94520319802c78a468fbeced4577018ccab0c33ad55 |
| review_sectional_genus_rigidifying_r019.md | 7027 | 0f96ec90a4d7b458b1abe4486d062c9a0f6e4f909aa795730c0f502055536878 |
| review_sectional_genus_rigidifying_r019.json | 3419 | 6deae6094dca9c07c876d491110c411cd14d91a533e81111219278648db3650c |

Next, determine the full nef cone of the smooth graph. Its original degree on the common ruled fibre is \(a_1/2-b_{1h}\), and the new exceptional-plane line has the opposite degree multiplied by two. The new direction map and the two elliptic surfaces on its generic fibre provide further geometric curve tests. It remains to obtain an orbit cover for all absolute weak models and all finite-real effective movable classes of this fivefold. Unrestricted absolute and relative A/B/C remain **OPEN**.

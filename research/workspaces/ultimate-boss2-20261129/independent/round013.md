# Independent mathematical return 013

Boss2, RUN ultimate-boss2-20261129, 29 November 2026. This is the thirteenth substantive independent return. The following absolute threefold results are original-author candidates for exact-version nonauthor review. The unrestricted original absolute and relative A/B/C remains **OPEN**.

## An exact full-group minimum

On every twelve-nodal absolute diagonal banana resolution with zero boundary, let \(P\) be the sum of nine disjoint section levels in each of the regular triangular directions \((1,0),(0,1),(1,1)\). Under every actual pseudo-automorphism \(g\), the original trace satisfies \(T(g^*P)\ge36=T(P)\). The original class is an actual full-group minimum. The nine-section centers need not add for this inequality.

Each pair of the 27 source primes has a unique effective sum. Rigid pairs remain rigid under every pseudo-isomorphism. A trace-one transformed prime is an old coordinate section. At most nine mutually rigid-compatible sections can occupy either coordinate direction, by Riemann–Roch on the rational elliptic surface and the rank-eight section lattice. No transformed prime can be vertical, because even the old singular fiber moves in the complete fiber pencil. Equality forces nine sections in each coordinate direction and nine in one common diagonal direction. A rank-one generic matrix of multiplicity two would make its horizontal prime birational to an elliptic base change with a holomorphic form, contradicting rationality. The two opposite diagonal directions have an explicit alternative effective decomposition in coordinate levels and fibers, so cannot both occur. A separate rank argument rules out trace 27 even without the sharper rigidity bound.

At the independent three-shallow center, linear compatibility and two exact rational rank conditions leave 488 possible unordered reassignments of the 27 marked levels at equality. Only 28 contain the prescribed entire third-color block. These counts are necessary incidence data; actual projective isomorphisms are tested separately.

## Central perturbations and genuinely changed pencils

For the independent three-shallow configuration, let \(b_*=\max\{T(g^*F):T(g^*P)=36\}\). For every real \(n\ge23\),
\[
       \min_g T(g^*(nP-F))=36n-b_*,\qquad b_*\in\{0\}\cup\{6,\ldots,63\}.
\]
The same actual maps minimize for every such \(n\). Positivity on the previously proved big \(30P-17F\) bounds the change of fiber trace, and divisibility of \(P\) by three gives a gap above trace 36. A genuinely different abelian pencil has positive-definite original matrix of degree at least three on every primitive old elliptic direction. Otherwise a general abelian fiber would admit a degree-one or degree-two rational map to the complementary rational elliptic surface. The proof excludes both degrees, and uses the nonconstant old \(j\)-map to rule out a shared elliptic ruling of degree zero.

Every double coset of a nonzero power of a single infinite transverse translation, with arbitrary old transformations to the left and the right, has strictly larger central trace. On the torsion branch the actual order-two translation preserves \(F\). In an explicit pairing-three configuration on every indicated member the involution \(h=u^{-1}\circ s\) sends \(F\) to a pencil with matrix \(\left(\begin{smallmatrix}32&8\\8&32\end{smallmatrix}\right)\), and \(T(h^*(nP-F))=2244n-64\). The general exclusions come from curve geometry and inequalities for all frames and powers, independently of this example.

The equality maps admit finite projective recognition after old section translations and one coordinate sign. The class \(L=P/3\) has \(h^0=9\). At equality the normalized matrix of \(g^*L\) has diagonal six and off-diagonal three; there are at most \(27^8\) slot residues. A positive section count is strictly increasing along the fiber twists of each residue, leaving at most one constant coordinate. Testing birational complete systems against one fixed embedded small contraction gives only finitely many projective isomorphisms. We have not executed the complete realization list or determined \(b_*\) for a named surface. Thus whether the original \(nP-F\) itself minimizes for \(n\ge23\) is equivalent to \(b_*=0\) and remains open. The numerical threshold \(23\) alone says nothing about its actual movability.

## A full-dimensional actual inner sector

Choose any very ample embedding of the R008 small contraction \(W\) whose hyperplane pulls back to \(dP^+\). Projecting the image of an integral surface of degree \(e\) into three-space gives movable residual hypersurfaces in \(|eA-Z|\), including order exactly one at the generic point of the surface. Consequently \(|324d^3P-F|\) and all \(|18d^3P-S_{it}|\) are actual nonempty movable systems. Every real \(P-sF\) for \(0\le s\le1/(324d^3)\) belongs to finite-sum effectivity and closed movability, including both boundaries. Every integer \(n\ge324d^3\) gives a movable multiple of \(nP-F\), and the system itself is movable when also \(d\mid n\).

With \(M=468d^3\), take a basis \(D_i\) comprising 19 of the levels and \(F\). Every \(MP\pm D_i\) has a movable multiple. On the full-dimensional rational polytope with vertices \(P\pm D_i/(26M)\), the inequality \(25\cdot39>27\cdot36\) excludes every map whose central trace exceeds 36. The actual finite equality maps consequently give rational polyhedral subdivisions by the trace, and their images span a finite rational polyhedral cone inside the requested \(C_B\). Every full-group minimum in these orbits enters that cone after the allowed old normalization. This gives local coverage across genuinely different abelian pencils. Its definition uses the finite projective tests rather than a list of conjectured geometric maps.

In the part where the first eighteen level coefficients strictly exceed the last nine, a sufficiently small negative fiber perturbation in that polytope has an even narrower obstruction. Only equality maps sending the specified last nine to the diagonal can improve the original trace. Such maps satisfy \(T\circ g^*=T+f_g\mathcal L_x\) globally. The previous pseudoeffective upper test applied to \(g_*F\) forces \(f_g=0\) or \(f_g\in\{24,27,\ldots,63\}\). Which of the nonzero possibilities are realized remains open.

## Frozen manuscripts, reproducibility and remaining scope

| Immutable independent artifact | Bytes | SHA-256 |
|---|---:|---|
| central_rigid_trace_013.md | 10497 | 120bb51ef5335b0e9083301a89e1d8db9063d49d6c45e01f37c1e32cf14a36f8 |
| changed_pencils_013.md | 23942 | b25a36ea9ff366d3a48c0449c23e6bbb801fa481bf1303fe19c7e0225032ebe5 |
| central_trace_checks_013.py | 6551 | d4e669a8547e650a8214402f4f650f5c9a4e5f291cd0eb705d82e8352a2a3a30 |
| central_trace_checks_013.out | 750 | fabff30cde9fdf023314bff17397cc53f7f45c82d55a651d48b91fa444b173ed |

From independent/ run \(\verb|python -B central_trace_checks_013.py|\) and compare with central_trace_checks_013.out. The code uses the line's R006 and R008 frozen lattice input, proves independence by exact elimination with a rational fallback in bad modular characteristic, and checks all 488 partitions and the explicit word arithmetic. The geometry establishes the unbounded-group conclusions. The four files have one final LF and no trailing whitespace.

The remaining single-shallow tests, other no-hole vertices, global coverage beyond this neighborhood, the original ordinary-domain separation and stabilizer conditions, and all unmarked weak models and contraction targets remain unpaid. The full arbitrary-dimensional absolute and relative conjecture and the original formulation bridges remain open.

Inputs were this dispatch, repository/independent instructions, original mission, definitions, formulation precision, original specification and obstacle packet, this independent line's completed work and public background on the banana model and abelian varieties. No other Boss mathematical body, peer review, enriched packet, registry or frontier was opened. A temporary numerical search supplied no certificate for the three outstanding one-shallow rows and is not proof evidence. Main alone manages Git, work.py, studio and registry. The dispatch is 3,824 bytes with SHA-256 448cc435ea1f25fb190e58d45585343605bd9520e03e4ef1a28d5f3efee91428. The journal before the single append is 24,439 bytes with SHA-256 7db243fae70505e2b72720538d95fe75e9440728c9722016b7683e787a7435ab. The two proofs, one replay, receipt and journal entry count together as one substantive independent return.

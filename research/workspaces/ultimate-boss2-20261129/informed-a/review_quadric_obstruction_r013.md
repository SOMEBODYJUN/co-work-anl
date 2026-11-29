# Independent review of the projective quadric obstruction

Reviewer /root/boss2_ideas_r013. Sole proposer /root/boss2_execution_r012. Verdict **approve**. The example concerns actual target normalization and regular equivariance of projective small factorializations; its covering hypotheses are supplied geometrically.

## Quotient, boundary and normalized marked target

Substituting \(s=b+c\) in \(ad-bc=0\) gives the monic rank-two algebra over \(\mathbb C[a,s,d,w]\) with basis \(1,b\) and relation \(b^2-sb+ad=0\). The involution fixes the base and sends \(b\) to \(s-b\); uniqueness in this basis gives the claimed invariant ring in characteristic zero. The map to \(\mathbb P^3\) is finite, with branch cone \(s^2-4ad=0\) of generic inertia two. The quadric is the normal cone over \(B=\mathbb P^1\times\mathbb P^1\), and the blowup remembers its ruling generator through the vertex. The exceptional section of the resulting \(\mathbb P^1\)-bundle has normal line \(\mathcal O_B(-1,-1)\). Adjunction gives \(K_Q=-3H\), and ambient blowup discrepancy three minus multiplicity two gives \(K_X=\mu^*K_Q+E\).

A general invariant hyperplane through the vertex cuts the cone over a smooth symmetric \((1,1)\)-curve. The base map on \(B\) is the quotient onto the space of unordered pairs \(\mathbb P^2\), so the system is generated also along \(E\) after strict transformation. For a hyperplane missing the vertex, \(w\) is determined and the cut is a smooth copy of \(B\). The whole invariant system is generated. Successive Bertini on every preceding stratum, including those on \(E\), gives the stated SNC choice of all six. The three centre multiplicities of one give \(3/2-1=1/2\) as the crepant coefficient of \(E\). Hence the actual real boundaries are effective with log-smooth klt pullback and rationally trivial adjoint. The generic ramification coefficient is \(1/2\) on the branch quadric downstairs; the six distinct chosen hyperplanes carry \(1/2\) too. Their total weighted degree is four, as required on \(\mathbb P^3\). Finite pullback is injective on Weil divisors, so the crepancy identity descends in the quotient square. Finite log discrepancy scaling proves kltness. The initial quotient is \(\mathbb Q\)-factorial via the norm from smooth \(X\), its blowdown to \(W\) is an actual weak model, and normalization of \(W\) in \(\mathbb C(X)\) is \(Q\) with the specified involution.

## Nonfactoriality and the absence of every equivariant projective small model

The strict transform of a plane cone on a ruling restricts to \((1,0)\) on \(E\). A Cartier multiple at the vertex would pull back to \(mD'+kE\) locally, whose restriction \((m-k,-k)\) must vanish, impossible for \(m>0\). A projective small resolution nevertheless exists: a chosen image line in the \(2\times2\) matrix records two column vectors in that line plus \(w\), hence a \(\mathbb P^2\)-bundle over \(\mathbb P^1\). Its only positive-dimensional fibre lies at the vertex and is \(\mathbb P^1\). The opposite ruling gives the analogous transposed choice.

Let \(Q'\to Q\) be *any* projective small \(\mathbb Q\)-factorialization with a compatible regular involution. Orbit-summing an actual relatively ample Cartier divisor gives invariant relatively ample \(L\). The pushforward \(D\) is invariant Weil on \(Q\). The divisor \(\pi_*D\) is Cartier on \(\mathbb P^3\). The cycle identity \(\pi^*\pi_*D=2D\) includes the inertia multiplicities, so \(D\) is rational Cartier. Its pullback equals \(L\) as actual rational divisors on the small model since every prime is shared. Its degree on every contracted curve must vanish. Some contracted curve exists by projectivity and normality: a proper quasi-finite birational map to \(Q\) would be an isomorphism and force local \(\mathbb Q\)-factoriality. This contradicts relative ampleness and proves the assertion for every such model.

## Nef cover and all asserted examples

The three displayed generators on the \(\mathbb P^1\)-bundle are generated. A general fibre gives nonnegative degree in the \(H\) coordinate for a moving linear system. For each of the two other coefficients choose a member avoiding \(E\) and test a general curve in each ruling sweeping \(E\); \(H|_E\) is trivial. This proves equality of closed movable and nef with the rational generated orthant. In the product with the second crepant blowdown, successive bundle formulas give the six independent generators. Families of fibre curves and of ruling curves sweeping the two exceptional prime products check the six inequalities by the same member-avoidance argument.

The middle weak target is \(W\times Q_2\) with actual crepant pushed boundary, and its projection onto \(Q_2\) is connected. The restriction obstruction on \(\{w_0\}\times E_2\) persists for the ruling plane product, so both this actual weak target and its contraction target are nonfactorial; the finite normal double cover of the middle target is \(Q\times Q_2\). Product with a smooth projective base preserves the stated relative identities by projection, and the same nonexistence applies over the generic fibre. The example supplies exactly the obstruction to requiring an equivariant projective small factorialization in the companion transfer. I found no defect.

## Exact frozen materials

Freeze `MKC-B2-QUADRIC-EQUIVARIANT-SMALL-OBSTRUCTION-R012-V1`. Its 2953 raw bytes have SHA-256 `2012b3cca0b97fa0cdee0c76aa120893ff23f883037d39a4117d6698f3f16b82`. The canonical revision is `befece579520d4d8ca04d4be489a57710c70f99be2586839ad2721cf95159131`.

Artifact canonical revision `31ab95b87e8f9cf025de2534075b327e203928a6d2498ed3eb00c0cb8824cd8b`, raw SHA-256 `3ef0b851de9a5df91ddda9a4e623734bfeb607aa222e8f4950ed46661e2fb0ce`. The specification and both packet canonical pins agree. The independent declaration reproduces all 10 ordered content occurrences below.

| Occurrence | Repository path | Bytes | SHA-256 |
| ---: | --- | ---: | --- |
| 1 | `research/runs/ultimate-boss2-20261129/studio/artifact-notes/f15a0eb6ba0a92347b81e7c09b2684c2041d472c2cb5f759c825d763b3a6a5a7.md` | 10351 | `f15a0eb6ba0a92347b81e7c09b2684c2041d472c2cb5f759c825d763b3a6a5a7` |
| 2 | `research/workspaces/ultimate-boss2-20261129/informed-b/finite_quotient_all_weak_targets_r012.md` | 23399 | `5a632395d4134b5a541a1da18a6040d7a9ea38dc15526fa6b5b7b52f5de30e52` |
| 3 | `research/workspaces/ultimate-boss2-20261129/informed-b/finite_quotient_towers_and_target_nef_r012.md` | 22735 | `0bb32504a24a5a7b4b0b442953bd25554fbafbf2e8efd8928f030d163e499806` |
| 4 | `research/runs/ultimate-boss2-20261129/studio/artifacts/MKC-B2-QUADRIC-EQUIVARIANT-SMALL-OBSTRUCTION-R012/31ab95b87e8f9cf025de2534075b327e203928a6d2498ed3eb00c0cb8824cd8b.json` | 1460 | `3ef0b851de9a5df91ddda9a4e623734bfeb607aa222e8f4950ed46661e2fb0ce` |
| 5 | `research/workspaces/ultimate-boss2-20261129/spec.json` | 1329 | `09d9f9e38a8d0290a93a49f8e28b346f67ad148c82cb272fd84cc3e78a4f9554` |
| 6 | `research/runs/ultimate-boss2-20261129/packet-full.json` | 11484 | `7c5757d1889e3987fa42da25d2bcdf5d82b56b631f90c0b9b884e18e4cc73680` |
| 7 | `archives/morrison-kawamata-cone/state/mission_original.md` | 3273 | `f1aa7ca43bcff65f02bd5f0e99c78278f6b5720cbec4d56e9c182e51444da16c` |
| 8 | `archives/morrison-kawamata-cone/state/definitions.md` | 3900 | `3728e0bb32149dcf7022275a00ff2606f238c2dd5c84a79def5e596ae3a7b299` |
| 9 | `archives/morrison-kawamata-cone/state/formulation_precision.md` | 1771 | `e2c46e5b098ade7c41f9c25a73c75556ec57fd634d7da86f4e39354071a53953` |
| 10 | `research/runs/ultimate-boss2-20261129/packet-obstacle.json` | 10875 | `4154d955f2d9199181ab9b47af71d64bfbf1d8da17101a56a5587d0a28c6eb16` |

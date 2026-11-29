# A21 exact publication review of the fourfold manuscript, V1

**Verdict — changes required on V1.** This decision applies to the 158,525-byte manuscript, SHA-256 `705a304db45fe4dd9ea52c0077b02a5c75410d400bd3d1a8c6eaf2e669a87166`, and the 28,496-byte three-object declaration, SHA-256 `4b9d868ee15fbdd9a5d571f08c6c8efe2cddbfaac1489a158c9000b69dfa9635`. The revisions concern the new header and registration language. The two source bodies reverse exactly to A19 and A20, and the prospective registry merge passes. My substantive approval of the individual results, including its dependencies and qualifications, stands in the 71,762-byte [A21 mathematical review](round021-review-fourfold-full-boundary.md), SHA-256 `90bd837a20bf724084077dfa879b4ade0087bd2f629e4891f3d8810b45d88282`. This supplement is part of that same round.

## Required corrections

1. **Specify both morphisms of the formal source.** Header line 62 says “finite flat projective sources over truncated one-parameter bases”. The `objections` field of each of the three objects repeats “finite flat projective sources”. For the actual parameter ring \(R_q=\mathbf C[s]/(s^q)\), the projection \(Z_q\to\operatorname{Spec}R_q\) is flat and projective. The map \(Z_q\to V_{R_q}\) is finite. The former has a special fibre of dimension two for A19 or one for A20, which rules out a finite projection to the parameter base. The latter has lower-dimensional support in the fourfold, so relative flatness over the ambient fourfold is not the assertion either. State the two morphisms separately wherever the shorthand appears. The compatible finite algebra algebraizes over the complete DVR on the proper ambient model. After a finite extension, saturation of the schematic closure of an integral generic image supplies the embedded flat projective Hilbert family. Keep the central support, source section identity, generic degree and intersection descent at the scopes in A21. This construction comes from A19 lines 163–173 and A20 lines 164–172. It gives neither a specified central image scheme nor Hilbert embeddings of the initial Artin objects or unrestricted formal smoothness.

2. **Restrict the normality convention to the ambient inputs.** Header line 7 quantifies over all varieties occurring in the manuscript. In Scope 3 take \(Z=\mathbf P^1\), \(N=2p\), and smooth marked points off \(p\). In product coordinates near \((p,p)\), a chart of the graph blowup of \((x^2,y^2)\) has equation \(x^2-r y^2=0\), after scaling the chart coordinate. The coordinate ring is a domain. The prime \((x,y)\) has height one, and its local ring has embedding dimension two since its defining equation lies in \((x,y)^2\). This integral graph fails regularity in codimension one and is nonnormal. The graph formula only needs smoothness at the marked point. Say that the ambient inputs \(X,Z\) in the three scopes are normal integral projective varieties over \(\mathbf C\). Allow auxiliary schemes their stated properties, including the nonreduced graph center and the conductor gluing of the floor.

3. **Give the Liu–Xu result its documented source status.** The third `sources` item in each proposed object includes Liu–Xu among the “Published inputs”. The cited source verifies Jihao Liu and Zheng Xu's *Non-vanishing implies numerical dimension one abundance*, arXiv:2505.05250v2, Theorem 5.1 and Lemma 2.9. A21 uses that precise version for the effective numerical-dimension-one case. The supplied citation gives an arXiv identifier and arXiv DOI. Cite that version separately from the journal-published inputs, or supply a verified journal reference for the exact result. Moraga's published pseudoeffective ordinary fourfold termination theorem retains its own scope. The published filtered-module theorems, the pinned positive-support reconstruction and the internally reviewed threefold/A16/A17 inputs keep their distinct provenance. [Liu–Xu v2 bibliographic record](https://arxiv.org/abs/2505.05250v2) · [Theorem 5.1 and Lemma 2.9](https://arxiv.org/html/2505.05250v2)

Three shorter edits give the declared objects their literal mathematical meaning. In header line 17 the restricted linear system is on the whole **reduced** floor with its conductor gluing. The multiplicities are those of the actual divisor \(mG\) in the root construction. Attribute the two properties to their respective schemes. In Scope 2's registry `statement`, write `N^1(X)_Q` for the rational divisor-class space in the nef cone. Its current spelling, `N1(X)_Q`, can denote the curve-class space. In Scope 3's registry `statement`, say “vanishing to order **at least** h at z”, as the header does. A section of larger order lies in the jet kernel. Exact order is required for the attained fixed graph exponent \(k\) and for the maxima \(m_i(a)\).

## The three mathematical scopes

| Proposed object | Result supported by the sources |
| --- | --- |
| `MKC-EFFECTIVE-NU2-FOURFOLD-SEMIAMPLENESS` | On a complex projective \(\mathbf Q\)-factorial terminal fourfold with \(K_Z\sim0\), every specified effective nef Cartier \(N\) with \(\nu(N)=2\) satisfies \(\kappa(N)=2\) and is semiample. This is an actual-divisor result for every irregularity. It uses the positive-supported curve-image argument and effective vertical descent. The generic \(R^1=0\) case and the threshold refinements retain their own proofs. |
| `MKC-FOURFOLD-NUMERICAL-SEMIAMPLENESS` | On the same original possibly non-\(\mathbf Q\)-factorial complex projective fourfold admitting an effective real klt boundary with real Cartier numerically trivial adjoint, every nef rational Cartier \(L\) has a numerically equivalent semiample rational Cartier divisor. Its connected contraction has image dimension \(n(L)=\nu(L)\). Specified-line semiampleness requires \(q(X)=0\) for this universal assertion. The real conclusion concerns precisely the actual effective-nef cone, equal to the finite rational nef hull, with its product contractions. The fixed-support rational approximation supplies a boundary on the same model and carries no boundary-preserving group identification. Ordinary perturbation branches, supported curve and surface cases, and descent retain their separate A21 verdicts. |
| `MKC-EXACT-COMPLETE-TWO-SLOT-GRAPH-MULTIPLICITY` | A19 §10 permits any integral Cartier \(jP=B\) and the nonnegative integers \(l,h\). One can take \(j=1,P=B,q=l,\tau=h\) in the independent filtration and product argument. The later scalar and ample-filler bounds belong to the application. Whole section spaces, the largest actual local orders, the minus-infinity convention and the zero-kernel convention agree. An adapted basis bounds the order of each nonzero residual on the graph after division by its exact graph power, and a product realizes every feasible exponent. Additional graph restriction surjectivity retains its fourfold ample and vanishing hypotheses. |

I checked each model, statement, quantifier, assumption, scope, source and objection against the A21 dispositions. The source authors are the A19 and A20 researchers. Main supplies the publication wrapper. The cited pinned OpenAI work retains credit for the restricted constructions. Finite computations remain diagnostics. The complete arbitrary-dimensional absolute and relative Morrison–Kawamata A+B+C assertion remains **OPEN**, including the requested group domains and original unmarked finiteness.

## Byte-level reversal and identity

The canonical manuscript, Main copy and immutable artifact note are identical. I compared the complete two source streams with their corresponding publication intervals, parsed the link destinations independently, checked every actual change, and recovered the original bytes by reversal. Intervals below are zero-based and end-exclusive.

| Stream | Interval or size | SHA-256 |
| --- | ---: | --- |
| Header | [0,9409) | `2bf93b297d64a4d28d2c5dfea97415a83a24cfd0403e76320eee1c01254bd310` |
| Relocated A19 | [9409,79386), 69,977 bytes | `b0fd3406abaaa1bcdaabfe505f82b79c8b11fd1726594ea074b16b37b09ac62e` |
| Recovered frozen A19 | 69,353 bytes | `d4b788db9c662c841e35f5131d79df8aeb97d757ca08f327487a77574603aed7` |
| Separator | [79386,79455) | `62916320fe5982a6fbf7509e96f7e8c39d0321054f1b5dd65ab2666d593dff8a` |
| Relocated A20 | [79455,158525), 79,070 bytes | `0d058869e3dc129c6bbd1b14d2de9491a19c1b2844f5ad0087662091b4e30654` |
| Recovered frozen A20 | 77,905 bytes | `15349850f2a5712115deb4a46436a13b67c852cad1eff8c3f888f56c262c052e` |

The only changed source destinations are four in A19 and ten in A20. Each resolves to an exact Git blob at the pushed commit `3714c3baa13ef09106d742498ff073a36c621a9a` and matches the target on disk. The seven targets comprise the prior fourfold manuscript (two occurrences), threefold manuscript (two), real-nef manuscript (one), A18 mathematical review (three), A19 kernel checker (two), A19 manuscript (three) and A20 graph checker (one). The 26+31 earlier external links and both literal `](d_0)` Tate twists survive byte for byte. Both additional header references resolve from the canonical publication directory to the mathematical review and copy manifest.

I verified all 30 content references, the artifact reference and the immutable note. The 7,434-byte artifact has revision `9c827cb2fede6997cea80f0ceee91f3384e4128c13d5ea340ecb239a941f0862`, raw SHA-256 `2202a8e68f2514e561eb1c2b729a1ce7b66576e1d5aaa1ced4b1860a09dc6c4c`. The 7,881-byte freeze has revision `8b5821af1430cb9e2aca0ad24f9f2b6ffbedb7b2421267d6ae34e3fbc2d8ef42`, raw SHA-256 `56b9c7b01ac8298bf6b5404012222cae281203c3673fb2da25db7d6a04efce6f`. The 9,845-byte copy manifest has SHA-256 `2891fb334198c2225ad8bb52fe5c78e0d448a9f6d76a83b619ae6405a4380f95`. The 6,942-byte prospective-check record has SHA-256 `3dcb7af636671ed4e23387ed11d0e4de288b1793fd3184226976b8866e44adba`. The complete 4,687-byte dispatch has SHA-256 `26990eb3e2ad9d2ff0263cb3138f21240d20213980441a31f3881989b4503f10`.

## Read-only prospective registry merge

I used the production batch validator and the production `merge_material` routine in memory. For every new object each owned path is exactly its body or its evidence, and every such path has the right disposition and digest. There are 34 body/evidence associations across 16 distinct materials. Scope numbers in the table refer to the three objects above.

| Material | Prior owners | Added scopes | Resulting disposition |
| --- | ---: | --- | --- |
| Earlier fourfold numerical semiampleness and rigid reset | 5 | 1, 2 | objects |
| Full fourfold manuscript | 0 | 1, 2, 3 | objects |
| Earlier threefold numerical semiampleness | 10 | 1, 2 | objects |
| Earlier real-nef boundary criteria | 6 | 2 | objects |
| A14 threefold review | 10 | 2 | attachment |
| A18 fourfold axis review | 5 | 1, 2 | objects |
| A18 publication V2 supplement | 0 | 2 | attachment |
| A19 kernel checker | 0 | 1, 2, 3 | attachment |
| A19 mathematical manuscript | 0 | 1, 2, 3 | objects |
| A20 graph checker | 0 | 2 | attachment |
| A20 mathematical manuscript | 0 | 2 | objects |
| A21 finite certificate | 0 | 1, 2, 3 | attachment |
| A21 checker | 0 | 1, 2, 3 | attachment |
| A21 mathematical review | 0 | 1, 2, 3 | objects |
| Full fourfold copy manifest | 0 | 1, 2, 3 | attachment |
| Earlier primary input manifest | 7 | 1, 2 | attachment |

All six reused rows preserve their prior SHA, disposition, reason and every other non-owner field. The incoming serialization sorts the owner identifiers on these six rows. The actual merge takes its ordered union starting with the complete old array. I verified that each original array is an exact prefix of the prospective result, with only the ten applicable new associations across these rows. The 17 distinct reused owners refer to their original registered evidence. Every unrelated material and each original object also survives intact.

Full pinned-reference and edge validation of the prospective result succeeded for 3,915 objects, 5,446 materials, 2,721 edge declarations and the retained 343 retirement entries. The batch adds three objects, ten new material paths and zero edges. The canonical registry measured SHA-256 `fcfcb451b8be44d3f2360fa55421d38b7a3a45679fb44968ebaafadd649dd271` before and after. This structural result does not resolve the wording objections. A corrected wrapper and declaration require a new exact-version review within A21.

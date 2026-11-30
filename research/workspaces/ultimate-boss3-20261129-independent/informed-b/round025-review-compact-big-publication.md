# Round 025 supplement on the exact compact-big publication

**APPROVE** local version 1 of `MKC-COMPACT-BIG-MOVABLE-FULL-ABSOLUTE-CRITERION` at publication freeze `0beb1b16c1963b0d05a36d0db72dbdf4d9ae74d30ad8b7e58c792568b9c0ccd2`. Its proved status applies to the implication with the stated hypothesis on every nonzero real class of the closed movable cone. The publication retains the mathematical proof and the limitations in the first B25 review. The unrestricted absolute and relative Morrison–Kawamata conjecture remains open.

The publication and mathematical source are by `/root`. I am `/root/boss3_execution_r025`, the nonauthor who reviewed the mathematical freeze `c1fb66d184a8b77ec110b9936b57631ca77ed8f15b35550bd4fa6553c4d4af53`. This same-round supplement checks the canonical body, editorial additions, copy manifest, publication artifact, registration batch, original input contract and their exact bindings. The previous proof review applies because the entire mathematical source is byte-identical. [B25 mathematical review](round025-review-compact-big-criterion.md)

## Frozen bytes and reversible publication copy

| Item | Bytes | Raw SHA-256 |
|---|---:|---|
| Publication freeze | 3,671 | `3381676f1af0d5b6e243ea0dc6627f9a5783b21693deaa21f8f9c3ec2a43b257` |
| Publication artifact | 3,327 | `7a31515795b99f287fe76c50162d6f09c9d88d9409b9dd2e4b254e1f0f25d040` |
| Immutable publication cover note | 722 | `4217ca47387ec660b8edaac60619ebbd9a31c07992acb38ad076acdb1c4d9793` |
| Reviewed source | 14,984 | `2609c6a2f03fe24f7248e2d66bb2a9a94092a01110967c0c7ea900610b393327` |
| B25 mathematical review | 19,875 | `492237e98cab747f552227639be1555fbb111aaa3e28c65c962cbac0f1d6ca8e` |
| Canonical publication | 16,196 | `a469bd9e9703c99297693a0aa5c06a2c5eea7725028b69e78889c4d05defaf35` |
| Copy manifest | 649 | `fca9a23e69e903c17e14679e5a11f7ab7f58c5a8301f7e1611dc94535cb6aa25` |
| Registration batch | 5,652 | `52e7ddc7e1fecf8ed863789d8b6ea2e80d54744351d4f47bcf4d684b6522f9be` |

The publication freeze and artifact have the same ID, `BOSS3-COMPACT-BIG-MOVABLE-PROVED-PUBLICATION-V1`, and distinct normalized revisions. Recomputing the repository's canonical JSON hash gives the freeze revision above and artifact revision `899e983fc1402e3a273db3e5e883734d6924cb28b722c1ea95247023bcf47f56`. Both are the revisions recorded in the studio index. I also recomputed the specification pin `a9cb6d9f78e7d8f06854e41b2005e5177642621df0c6f62434fb5e55d0cdf593` and the full and obstacle packet pins `26d991208bc57b8c0d9b29cf6ff7165f73009e7e8068cc1e184e0da1aeb9f0eb` and `1ce560b9246f8969630385a3ad907d640aa40ac6eee09a36cc1a24dd14404b6a`.

I verified all 13 unique frozen content references, both publication references and all six artifact evidence references. The copy manifest has an empty relocation list. The original has four external Markdown links and no relative links. The canonical body contains the original exactly once at byte offset 639. The inverse operation removes exactly the first 639 bytes and the last 573 bytes. It recovers all 14,984 source bytes, including the historical candidate labels, all four conclusions, §§1–6, the original review priorities and their terminal newline. Concatenating the three pieces reproduces all 16,196 canonical bytes.

| Canonical segment, zero-based half-open offsets | Bytes | SHA-256 |
|---|---:|---|
| Editorial prefix \([0,639)\) | 639 | `36941d60ef031d3055edf148a574e341037b247dc7a99de98bc1e9ef964842cb` |
| Reviewed proof \([639,15623)\) | 14,984 | `2609c6a2f03fe24f7248e2d66bb2a9a94092a01110967c0c7ea900610b393327` |
| Provenance suffix \([15623,16196)\) | 573 | `5e4982041b14e7f882bcfc1225fe9b9b83f098c6ec8daf02573c8b79d8cec160` |

I read both editorial pieces. The prefix explains the historical labels, identifies the reviewed theorem's hypothesis, and leaves the parent open. The suffix identifies the exact source and nonauthor review. Both relative links in the canonical suffix resolve from its archive directory and their targets match the source and review hashes above. The editorial pieces add no inference to the proof. [Canonical publication](../../../../archives/morrison-kawamata-cone/state/compact_big_movable_absolute_criterion_boss3.md)

## Scope of the registered theorem

| Item | Comparison with the approved proof |
|---|---|
| Source and quantifiers | The object model names a connected normal complex projective \(\mathbb Q\)-factorial klt source of arbitrary positive dimension, effective real \(\Delta\), and \(K_X+\Delta\equiv0\). Its model, quantifier and assumption fields require bigness for every nonzero real class in the closed movable cone, including irrational limits. |
| Actual cones | The two conclusions are \(N=N\cap E=N_+\) and \(M=M\cap E=M_+\), where \(E\) consists of finite nonnegative sums of actual effective Cartier classes. All of \(M,N\), including their boundaries, are rational polyhedral. |
| Groups and domains | Finiteness is for the faithful numerical images of the actual regular and pseudo-automorphism groups preserving the original coefficients and, separately, the support. The source's numerical Weil lattice supports the pseudo-action. Ordinary domains have orbit coverage, whole nonidentity translate/interior separation and trivial setwise stabilizer. The underlying geometric kernel can be infinite. |
| Marked targets and weak models | The source is fixed. All nonextracting birational maps to normal projective targets enter the finite list modulo commuting target isomorphism. The target can be non-\(\mathbb Q\)-factorial. The resulting finiteness for unmarked weak-model pairs keeps the original coefficients of every surviving boundary component. |
| Contractions | Connected-fibre surjections from the original \(X\) to normal quasi-projective targets are finite up to commuting target isomorphism. The targets are points or birational to \(X\). This also implies the unmarked target count in the batch summary. |
| External inputs and limits | KKL's big finite generation and invariance of the marked Proj map apply as in the first review. The wrapper and batch introduce no assumption of existence of good models for arbitrary nonbig pairs. Relative fibrations, the original Cartier representation on non-\(\mathbb Q\)-factorial sources and classes outside the strong hypothesis remain beyond this object. |

In particular the publisher's state `established` and the registration object's `truth_status: proved` describe the deduction from the explicit hypothesis. Neither supplies the hypothesis on another source. The source, evidence, object fields and wrapper all retain this distinction.

## Publisher compatibility and a cover-note navigation issue

I called the read-only `registration.validate_batch` used by the studio publisher. It accepted schema 2, one version-one theorem, four materials and no external owners. The four material references are exactly the canonical body, source, B25 mathematical review and copy manifest, each assigned to this object. Their path/hash pairs, all three object evidence references and the batch itself occur in the frozen content. There are zero edge files. The body lies under the bound archive's `state/` directory. The object ID was absent from the current registry when checked. These observations support the local publication increment at the stated scope. Registration and remote publication remain separate actions.

**Confirmed, nonblocking navigation issue.** The 722-byte working cover note contains two relative links to the canonical article and batch. They resolve from the working note's `main/` directory. The studio snapshots that note byte-for-byte into the deeper `studio/artifact-notes/` directory, where those same two links resolve to nonexistent paths. The artifact's two explicit hash-bound `publication_refs` point to the correct files and passed validation. The cover note is outside the four registration materials. Navigation in the canonical article works, including both provenance links. This finding concerns only a reader opening the raw studio cover snapshot.

The exact copy, the incorporated proof and the proposed mathematical status have no confirmed defect. This is an internal publication review in B25. It contributes no additional completed research round.

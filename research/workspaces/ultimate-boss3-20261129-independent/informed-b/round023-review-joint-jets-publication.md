# Round 023 publication supplement — joint section jets and the finite lattice cutoff

**Decision — approve both scoped version-one theorem objects and the exact publication copy.** This is the publication follow-up within actual round 023. It adds no completed round. I am /root/boss3_execution_r023, the nonauthor of the B22 argument and of the publication appendix. The B22 author is /root/boss3_execution_r022. The new cutoff and the publication preparation are the work of /root. The original B23 report stays bound to the B22 freeze ce32cd109adc1275ae45806f01d9361bd5f451f6ba6c89ce938c728a506b09e7. [Original review](round023-review-joint-jets.md) · [Canonical publication](../../../../archives/morrison-kawamata-cone/state/banana_joint_section_jets_and_height_covers_boss3.md)

## Publication integrity

I checked the BOSS3-BANANA-JOINT-JETS-PROVED-PUBLICATION-V1 freeze of RUN ultimate-boss3-20261129-independent. Its canonical JSON revision is dc0371ff298745b68a21f411ad37be4f4cf72a2c4bb5d80245643009c89b9e57. The artifact revision is 13bf70e9437df5e85feb0d93be2850f44384e49bd53faed37f9e2b20284f4892. I recomputed both semantic revisions and the freeze's spec, full-packet and obstacle-packet semantic pins. All 25 distinct frozen content paths matched their raw SHA-256 values. I separately checked the artifact's note, its 18 evidence references and its two publication references, plus each body, evidence and material reference in the two-object registration batch.

| Item | Bytes | Raw SHA-256 |
|---|---:|---|
| Publication freeze wrapper | 6,079 | bd4cf14db3aef92e2467e023bd0c05ae0b919e20e2008f3da84e79b759152e89 |
| Publication artifact wrapper | 6,130 | e3aed22be11ec2e628f2af554222c9acd2f16ae7f5bcc15aa9474d3312b1650d |
| Canonical publication | 41,451 | a368de6f9dda04e332f4b2475f65183abf30e07970a2118ddbbbed14dbf3b762 |
| Copy manifest | 3,881 | 87cb9e708879aab8e28ae46fcc7236b1bfb86cf167b3fbea8df335b1db1bd31f |
| Registration batch | 12,448 | ae8624dec3665888dc75742bcbbd8c6b4bb13cf22ddf7bd2dd4ef8e3f9b23d67 |
| Exact original B22 manuscript | 38,224 | 8ee88837c772a102699e5fb73036e4a24c5917baed91911bc9bf55f996d16bf8 |
| Original B23 full review | 44,404 | 0682c16374bfcb1a6d3391057b372bab0eb22f86deae368f9a4b18aa03b4900e |

I split the canonical file at the manifest's *byte* offsets. The 752-byte prefix hashes to 411764338e930fd93a07e547c6378c5642cf5713e8c475c831f635477eab7323. The 38,988-byte relocated manuscript hashes to ddfcadb1dd8c0d095f86c4ee9322466678d866760a2e29691c91090afb2a1a06. The 1,711-byte appendix hashes to a0716723d43318bdf5c296daf4562ab8d6e1eb13e55f8e028d213fe1e2c00422. I matched all 20 relative-link occurrences in order in both files. They refer to 11 distinct targets. Each corresponding old and new target resolves to the same existing file from the respective source directory. Forward replacement reproduces exactly the middle 38,988 bytes. Inverse replacement recovers the original 38,224 bytes exactly, including the candidate label, conditional B21 language and all external URLs. Both B22 and B23 arithmetic programs again produced their pinned stdout byte for byte. The prior B23 studio review record has verdict approve on the exact original freeze. [Copy manifest](../records/banana-joint-jets-publication-copy-manifest.json) · [Registration batch](../records/banana-joint-jets-publication-registration.json)

## The marked finite cutoff

Fix the stated matrix box, a specified rational \(H\ge0\), and \(I\ge-H\). Apply the honest old translations in each factor to put \(\theta_1,\theta_2\) in their closed E8 Voronoi cells. The established covering radius gives \(\|\theta\|^2=\|\theta_1\|^2+\|\theta_2\|^2\le2\). Write the ordinary product Euclidean norm as \(\|\cdot\|\), with the root norm squared equal to two.

The diagonal entries of \(P-\frac54\mathrm{Id}\) are at least \(11/16\) and \(27/16\); \(|b|\le17/16\). Its determinant is at least \((11\cdot27-17^2)/256=1/32\), attained at \((p,b,q)=(31,17,47)/16\). Hence \(P\ge(5/4)\mathrm{Id}\) on the entire box, including its boundary. For an actual old section pair \(w\), the previously reviewed identity is \(\ell_w=I+\frac12\|\theta-w\|_P^2\). Negativity gives
\[
 \frac54\|\theta-w\|^2\le\|\theta-w\|_P^2<-2I\le2H .
\]
For \(H>0\), the elementary norm inequality now gives
\[
 \|w\|^2\le 2\|\theta\|^2+2\|\theta-w\|^2
             <4+\frac{16H}{5}.
\]
If \(H=0\), then \(I\ge0\) and no pair has negative degree. The inclusive cutoff in the appendix is therefore valid in both cases. Without applying the old translation to the indexing of the sections, a bound on these unshifted lattice coordinates would generally fail.

For each fixed \(H\), one can list the points in that closed ball of the discrete lattice \(E_8^2\). Every positive-order term in a B22 old-section test needs \(d_w=-\ell_w>0\); repeat occurrences of the same generic point are excluded and zero orders may be dropped. Thus every choice of centres uses a subset of this common list. Occupancies for the three projections are computed from exact equalities of \(u,v,u+v\) in the actual free old Mordell–Weil lattice. For criterion (5), after choosing the centres, the orders and the fibre weights remain continuous variables subject to the stated inequalities. The finite centre list places no universal finite curve test on the geometric nefness condition (3) beyond the stated sufficient criterion. This verifies the precise finite-search consequence, including its dependence on a specified \(H\). It supplies neither an exact volume oracle nor a decision that a failed certificate means nonbigness.

## The \(n\)-dimensional theorem over \(\mathbb P^1\)

Let \(g:Y^n\to\mathbb P^1\) be projective with smooth projective total space of dimension \(n\ge2\) and smooth generic fibre. Let \(L\) be a relatively ample rational Cartier class. The chosen finitely many distinct actual sections have normal bundle \(\mathcal O_{\mathbb P^1}(-1)^{\oplus(n-1)}\). Define \(d_i=-L C_i>0\) and choose \(0\le s_i\le d_i\). For rational data assume exactly the stated simultaneous separation: for each rational \(0<\epsilon<1\), put \(t_i=(1-\epsilon)s_i\). For every sufficiently large divisible \(m\) the evaluation of \(H^0(Y_\eta,mL)\) onto the direct sum of the generic fat-point jets of orders \(r_i=mt_i\) is surjective. Divisibility makes both \(mL\) and all these orders integral. Zero orders can be omitted in every dimension here.

Let \(V=g_*(mL)\) and \(J\) be the direct sum of the restrictions to the \(r_i\)-thickenings of the individual sections, pushed to \(\mathbb P^1\). Flat localization at its generic point identifies the generic fibre of \(V\to J\) with the given evaluation. Distinct sections have distinct generic points by separatedness. Let \(B\) be the image. The sequence for the kernel gives \(H^1(V)\twoheadrightarrow H^1(B)\), since every coherent sheaf on the curve has \(H^2=0\). The sequence for the cokernel gives \(H^1(B)\twoheadrightarrow H^1(J)\), since that cokernel is torsion and has \(H^1=0\). At special coincidences the torsion length may change, but these maps and the direct-sum lower bound persist.

The smooth section is regularly embedded in the smooth \(n\)-fold with codimension \(n-1\). Its thickening is finite over the base by proper quasi-finiteness, so its pushforward preserves the normal filtration. Its order \(j\) layer is the tensor product of \(\mathcal O(-md_i)\) with the \(j\)-th symmetric power of \(\mathcal O(1)^{\oplus(n-1)}\). Thus the layer has \(\binom{j+n-2}{n-2}\) copies of \(\mathcal O(j-md_i)\). For \(0\le j<r_i\le md_i\), every layer has zero \(H^0\), making the \(H^1\) dimensions additive. For one section its exact contribution is
\[
 (md_i-1)\binom{r_i+n-2}{n-1}
 -(n-1)\binom{r_i+n-2}{n}
 =\sum_{j=0}^{r_i-1}\binom{j+n-2}{n-2}(md_i-j-1).
\]
The equality follows by summing Pascal's identity and \(j\binom{j+k}{k}=(k+1)\binom{j+k}{k+1}\). It handles \(n=2\) directly. I also checked 4,485 exact values for \(2\le n\le16,\ 1\le md_i\le23,\ 0\le r_i\le md_i\). Substituting \(r_i=mt_i\), the coefficient of \(m^n/n!\) is \(n d_it_i^{n-1}-(n-1)t_i^n\).

Relative Serre vanishing for the relatively ample line kills \(R^{>0}g_*(mL)\) for large divisible \(m\). Consequently \(H^1(Y,mL)=H^1(V)\) and \(H^{\ge2}(Y,mL)=0\). Since \(h^0=\chi+h^1\), the leading term \(m^nL^n/n!\) of Riemann–Roch and the last bound give the claimed asymptotic lower estimate with \(t_i\). Taking \(m\) along the divisible sequence and then \(\epsilon\downarrow0\) yields
\[
 \operatorname{vol}_Y(L)\ge
 L^n+\sum_i\big[n\,d_i s_i^{n-1}-(n-1)s_i^n\big].
\]
For real data the registration requires approximation by such simultaneously separated rational data with the required convergence of classes and orders. On the same fixed sections the degrees converge linearly, the polynomial is continuous, and numerical volume is continuous. This proves the real scope as stated, without a rational-density claim for an arbitrary separation locus. A Calabi–Yau hypothesis is unnecessary. The theorem's hypotheses supply neither these sections nor their simultaneous separation on a general variety. [Relative Serre vanishing](https://stacks.math.columbia.edu/tag/0B5S) · [Original geometric and cohomological review](round023-review-joint-jets.md)

## Object and publication states

| Proposed theorem, version 1 | Decision |
|---|---|
| MKC-BANANA-JOINT-JETS-AND-EXPLICIT-HEIGHT-COVERS | Approve as proved at the fixed very general banana scope. The true full trace comparison, the named old-family degree \(12t\), the two ambient effective cones and the new marked cutoff retain their own quantifiers. |
| MKC-CURVE-BASE-SIMULTANEOUS-SECTION-JET-VOLUME-BOUND | Approve as a proved implication over \(\mathbb P^1\) in each dimension \(n\ge2\), with relative ampleness, the prescribed section normals and actual joint separation. The real version retains its approximation hypothesis. |

The artifact and freeze carry the local state established, and the batch has exactly two version-one theorem objects marked proved. Its eight materials point to these two objects and it proposes no edge file. The artifact names the original author and the appendix author separately. These are internal publication dispositions; the actual registration and Git operations belong to Main. The first unpublished mathematical implication remains coverage or classification of the lower-height positive named-degree nonbig full minima. B21's separate \(\varepsilon_*\) floor keeps its prior status. Full arbitrary-dimensional absolute and relative ordinary domains, unmarked model and contraction finiteness, and the formulation bridges remain open.

The incoming informed-b journal was checked at 90,344 bytes and SHA-256 519defdeae89876f0ddce97897e0ee2b92534561a763ab670a3ca7f0965da32b before recording this same-round supplement.

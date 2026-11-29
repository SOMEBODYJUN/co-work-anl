# Nonauthor review of the cubic Pell exclusion

**Verdict — approve.** The prescribed lattice, ample cone, cubic and Chern functional cannot all occur on one smooth connected projective complex threefold with numerically trivial canonical class. The strict upper records in the proposed chart produce polarizations for which the left side of the geometric deficit bound is nonpositive and its right side tends to infinity.

| Exact binding | Value |
|---|---|
| Frozen artifact | MKC-CUBIC-PELL-EXCLUSION-V1-REV1 |
| Freeze revision | 3292ae43d6b9a8580689af18859565f27c2284756003ebe7d162e3de7045b901 |
| Manifest SHA-256 | fab81be10a5e8269fb7ca90cbfae7d039a122e6c2b7d2afbf737b0ff555ce18b |
| Manuscript SHA-256, 6,729 bytes | 120186ff3b3abdac1c8fe53d3cc0e112f73eea60539514ba7421b19123091a41 |
| Reviewer and review ID | /root/mkc_anticanonical_review_r11, MKC-CUBIC-PELL-EXCLUSION-V1-R11 |
| Author | /root/mkc_deficit_review_r9 |

I first saw the application in this round's second dispatch. I had no part in the chart, the manuscript or its predecessors. I recomputed the manifest file hash, its canonical JSON revision, and the raw file hash for each of the fourteen ordered references. I compared the workspace manuscript to its immutable note byte for byte. The [review declaration](../records/review_cubic_pell_exclusion_r11.json) gives the ordered inventory. I read the application, the cover argument in the cubic v2 manuscript, the hypotheses, conclusions and relevant proofs in independent rounds 008 and 009, and their frozen nonauthor reports. I used the original mission, definition documents and RUN specification to check the scope. The existing internal reviews supply the unchanged record theorems in their exact versions. Their application here and the exclusion of infinite fundamental group were reconstructed in this review.

## The finite-cover hypothesis

For smooth projective complex \(X\), the Néron–Severi class of a numerically trivial line bundle is torsion. Thus \(c_1(X)=0\) in real cohomology. Theorem 2 of Beauville gives a finite étale cover by a product of a complex torus and simply connected factors. Projectivity makes the torus abelian. In dimension three the alternatives with a positive-dimensional torus are an abelian threefold and a product of an elliptic curve and a K3 surface. An abelian cover \(\pi\) has \(c_2(\pi^*T_X)=0\), which by the projection formula would give \((\deg\pi)c_2(X)H=0\). The assumed value is \(12\). [Beauville, Théorème 2, pp. 759–760](https://math.univ-cotedazur.fr/u/beauvill/pubs/jdg.pdf)

For the elliptic–K3 alternative a product cover need not be Galois. Its connected finite étale Galois closure still covers \(E\times S\), so its underlying cover is induced by a finite-index sublattice of \(\pi_1(E)\), since \(S\) is simply connected. The holomorphic structure pulled back by the covering map identifies it with \(E'\times S\). Its first projection \(a\) is an Albanese map. For each deck transformation \(g\), \(a\circ g\) factors through an automorphism of \(E'\), including a possible translation. For a positive-degree line bundle \(L\) on \(E'\), it follows that \(g^*a^*L\equiv a^*L\). The norm along the Galois covering descends to a Cartier line bundle with pullback numerically \((\deg\pi)a^*L\). Its degree is positive on the elliptic factor and its cube is zero. Finite pullback detects nefness and nonzero numerical class, so \(X\) would have a nonzero rational nef class of cube zero. The closure of the asserted ample cone contains no such point. When \(y=0\) a nonzero point there has \(x>0\), and when \(y>0\) rationality excludes \(x=\sqrt2 y\). In both cases \(6x(x^2-2y^2)>0\). The remaining Beauville cover is simply connected, proving finiteness of the fundamental group required by the record theorem.

## The lattice chart and all smaller denominators

With \(s=\sqrt2\) and \(\alpha=1+s/2\), the vectors \(v=(-1,0)\) and \(h=(2,1)\) have determinant \(-1\). The class \(h\) is ample and \(u=v+\alpha h=(1+s,\alpha)=\alpha(s,1)\) is a nonzero irrational nef boundary class. Write \(Q_0=x^2-2y^2\). Then \(Q_0(u)=0,\ Q_0(h)=2\), and the derivative along \(h\) at \(u\) is \(2s\). Differentiating \(6xQ_0\) gives
\[
 3u^2h=6(1+s)2s,\qquad u^2h=8+4s,\qquad c_2(X)u=12(1+s).
\]
In particular \(u^3=0\), both required quantities are strictly positive, and \(c_2(X)u/(6u^2h)=1/(2s)\).

For \(p+qs=(3+2s)^t\), the norm is one. Both coordinates are positive, \(p>sq\), and \(2q>p\) for \(t\ge1\). The chart denominator \(Q=2q-p\) tends to infinity since \(p/q\to s<2\). The chart ordinate is \(q\). The difference \(r=q-Q\alpha=\alpha/(p+sq)\) lies strictly between zero and one, so \(q=\lceil Q\alpha\rceil\). For every \(0<j<Q\) the point \(D_j=ju+r_jh=jv+\lceil j\alpha\rceil h\) is integral and \(r_j>0\). Consequently
\[
 Q_0(D_j)=2s\,j r_j+2r_j^2\ \in\mathbb Z_{>0}.
\]
If \(r_j\le r_Q\), its value would be strictly less than \(2sQr_Q+2r_Q^2=Q_0(p,q)=1\). This excludes every smaller denominator, including a putative tie. It proves that all the proposed denominators are strict records on one fixed chart. I also checked the first seven denominators \(1,7,41,239,1393,8119,47321\) against every smaller denominator using integer square roots and exact comparisons in \(\mathbb Q(\sqrt2)\). This finite replay checks the signs and ceiling convention. The integer-norm proof gives the universal statement.

## Application to complete linear systems

The smoothness, connectedness, field, zero boundary, \(K_X\equiv0\), finite \(\pi_1\), unimodular Cartier chart, ample \(h\), irrational nef \(u\), vanishing cube and strict positivity of \(u^2h,c_2u\) pay all hypotheses of Theorem 8.1. For every sufficiently late \(Q\) and every Cartier representative \(P\) of \(pH+qB\), that theorem makes the complete system birational and every member integral. This threshold is on a single threefold and a single ray. No Pell matrix needs to be induced by a geometric automorphism. [Round 008, Theorem 8.1](../independent/round008.md) · [Exact predecessor review](../informed-b/review_record_birationality_r7.md)

The class of \(P\) is ample by the specified sector. Since \(P-K_X\) is ample, Kodaira vanishing and threefold Riemann–Roch give \(12h^0(P)=2P^3+c_2(X)P\), with \(\chi(\mathcal O_X)=0\). For the Pell classes, \(P^3=6p\), \(c_2(X)P=12p\), and \(N=h^0(P)=2p\to\infty\). For the actual birational image of \(|P|\) put \(d=\deg Y\). On a resolution of the base ideal, \(T=\pi^*P=M+E\) with \(M\) the moving hyperplane bundle, \(M^3=d,\ E\ge0\), and \(T,M\) nef. Hence \(k_0=P^3-d=E(T^2+TM+M^2)\ge0\). This verifies the degree convention even if the system has base locus or its image is singular.

The geometric result of round 009 §4 applies to exactly these complete systems once \(N\) is sufficiently large. Substituting yields
\[
 -4k_0>\log_2(2p-4)-120 .
\]
The right side is strictly positive once \(2p-4>2^{120}\), while \(k_0\ge0\). Taking \(t\) past this and both existence thresholds gives the contradiction. As a second check, the abstract strict inequality in its Theorem 9.1 is violated directly because \(m_+=1\) and \(2m_+(6x)(u)=c_2u\). Both checks use the same predecessor. [Round 009, Theorem 9.1 and §4](../independent/round009.md) · [Exact predecessor review](../informed-b/review_record_logarithmic_deficit_r9.md)

The suggested obstructions from a non-Galois product cover, a non-strict record, the choice of a Cartier representative and a non-free system all fail the respective checks above. No unresolved application premise remains. This is an internal nonauthor review of the exclusion for these exact data. It leaves strict quadratic slopes, other cubic forms, and the unrestricted absolute and relative Morrison–Kawamata problem open.

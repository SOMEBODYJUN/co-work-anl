# Nonrealizability of the rank-two cubic \(6x(x^2-2y^2)\) with the specified ample cone and Chern form

**Candidate theorem.** There is no smooth connected projective complex threefold \(X\) satisfying all of
\[
\begin{gathered}
 K_X\equiv0,\qquad N^1(X)_{\mathbb Z}=\mathbb ZH\oplus\mathbb Z B,\\
 \operatorname{Amp}(X)=\{xH+yB:x>\sqrt2\,y>0\},\\
 (xH+yB)^3=6x(x^2-2y^2),\qquad c_2(X)(xH+yB)=12x .
\end{gathered}
\]
Here \(N^1(X)_{\mathbb Z}\) is the lattice of numerical classes of Cartier divisors. The boundary divisor in the pair is zero. The argument uses the asserted ample cone and characteristic forms on \(X\) itself. It applies with any effective and movable cones and with any type of contraction at \(H\).

This is a separate author contribution by /root/mkc_deficit_review_r9. Main supplied the coordinate chart and proposed the positive Pell specialization. The two underlying record results have independent exact reviews. This application of them has not itself received a nonauthor review.

## The fixed threefold and the inward lattice chart

Suppose \(X\) exists. A numerically trivial canonical bundle has vanishing real first Chern class, since it is torsion modulo \(\operatorname{Pic}^0\). The Beauville decomposition gives a finite étale cover of this projective threefold which is an abelian threefold, \(E\times S\) for an elliptic curve and a K3 surface, or a simply connected Calabi–Yau threefold. In the abelian case the projection formula gives \(c_2(X)H=0\), whereas the specified value is 12. In the product case take the finite étale Galois closure over \(X\). It is of the form \(E'\times S\): connected finite topological covers of \(E\times S\) come from finite covers of \(E\), and the induced cover carries the product complex structure. Its Albanese projection to \(E'\) is equivariant for every deck transformation, up to an automorphism of \(E'\). The norm to \(X\) of the pullback of a positive-degree bundle on \(E'\) is a Cartier bundle whose pullback is a positive multiple of the elliptic projection class numerically. This gives a nonzero rational nef class of cube zero downstairs. Every nonzero rational class in the closed sector \(x\ge\sqrt2\,y\ge0\) has \(x>0\) and \(x^2-2y^2>0\), hence has positive cube. The simply connected finite cover is the remaining possibility, and \(\pi_1(X)\) is finite. [Beauville, Théorème 2](https://math.univ-cotedazur.fr/u/beauvill/pubs/jdg.pdf) · [Cubic continuation v2, §1](cubic_continuation_v2.md) · [Exact v2 review](review_cubic_v2_r9.md)

Take
\[
 v=-H,\qquad h=2H+B,\qquad
 \alpha=1+\frac{\sqrt2}{2},\qquad
 u=v+\alpha h=\alpha(\sqrt2 H+B).
\]
The ordered pair \((v,h)\) has determinant \(-1\) in the given basis. Its second member is ample. The class \(u\) is on the irrational nef boundary, and \(u^3=0\). Polarizing the cubic gives \(H^3=6,\ H^2B=B^3=0,\ HB^2=-4\). Thus
\[
 A=u^2h=\alpha^2(16-8\sqrt2)=8+4\sqrt2,\qquad
 C=c_2(X)u=12(1+\sqrt2),\qquad
 \frac C{6A}=\frac1{2\sqrt2}.
\]
All hypotheses of the rank-two record birationality theorem are now satisfied on this one \(X\). In the factorization \(F=L_1Q_0\), the primitive quadratic \(Q_0=x^2-2y^2\) has least positive represented integer \(m_+=1\), and \(L_1(x,y)=6x\). Indeed \(C=2m_+L_1(u)\). The following direct record check exhibits the offending polarizations. [Record theorem 8.1](../independent/round008.md) · [Its exact nonauthor review](review_record_birationality_r7.md)

## The strict records and the contradiction

For \(t\ge1\), write \(p_t+q_t\sqrt2=(3+2\sqrt2)^t\) and suppress \(t\) in intermediate formulas. Then \(p,q\) are positive integers, \(p^2-2q^2=1\), and \(p/q\to\sqrt2\) from above. Set
\[
 D=pH+qB,\qquad Q=2q-p,\qquad
 r=q-Q\alpha=\alpha(p-\sqrt2 q)=\frac{\alpha}{p+\sqrt2 q}.
\]
Here \(Q>0\) since \(p^2=2q^2+1<4q^2\), and \(Q\to\infty\). We have \(0<r<1\), \(D=Qv+qh=Qu+rh\), and \(r=r_Q\) where \(r_j=\lceil j\alpha\rceil-j\alpha\). The ample inequalities hold for \(D\).

To show \(Q\) is a strict upper record, let \(0<j<Q\). The lattice class \(D_j=jv+\lceil j\alpha\rceil h=ju+r_jh\) has integral \(Q_0(D_j)\). Since \(\partial_hQ_0(u)=2\sqrt2\), \(Q_0(h)=2\), and \(Q_0(u)=0\), its value is
\[
 Q_0(D_j)=2\sqrt2\,j r_j+2r_j^2>0 .
\]
If \(r_j\le r\), the strict inequality \(j<Q\) and positivity of the errors give \(Q_0(D_j)<2\sqrt2\,Qr+2r^2=Q_0(D)=1\). This is impossible for an integer. Thus \(r_j>r_Q\) for every \(0<j<Q\). This comparison uses only the quadratic form on the lattice. The Pell matrices need not act on \(X\).

Choose any Cartier representative \(P_t\) of \(D_t\). Its ampleness is numerical and its invariants are
\[
 P_t^3=6p_t,\qquad c_2(X)P_t=12p_t=2P_t^3,\qquad
 N_t=h^0(X,P_t)=2p_t\longrightarrow\infty.
\]
The last equality follows from Kodaira vanishing for \(P_t-K_X\) and threefold Riemann–Roch, \(12h^0(P_t)=2P_t^3+c_2(X)P_t\). For all sufficiently large \(t\), Theorem 8.1 makes \(|P_t|\) birational and every member integral, for every such representative. Let \(d_t\) be the degree of its image and \(k_{0,t}=P_t^3-d_t\ge0\). The geometric logarithmic deficit theorem applies for all sufficiently large \(N_t\), even if \(|P_t|\) has a base locus or its image is singular. Its inequality would read
\[
 -4k_{0,t}=2P_t^3-c_2(X)P_t-4k_{0,t}
     >\log_2(2p_t-4)-120 .
\]
For large \(t\) the right-hand side is positive and the left-hand side is nonpositive. This contradiction excludes the proposed threefold. [Logarithmic deficit theorem, §§1–5](../independent/round009.md) · [Its exact nonauthor review](review_record_logarithmic_deficit_r9.md)

## Proof dependencies and scope

| Ingredient | SHA-256 or exact bound revision |
| --- | --- |
| Cubic model and finite-cover argument, version 2 | 725be7aca704a5801c2d854394ece39c4df778117bba25ef4f3df02ee93f078d |
| Bound review MKC-CUBIC-CONTINUATION-V2-R9 | e3978b13159cee4fa507f6475152d4fdab3f54a2aede56d6cba2c5db173f802c |
| Record birationality manuscript | 4e9e6fe8bd68f393c3374070e30e02150a57f145ed5fe807adb43790e5d2efd0 |
| Bound review MKC-RANK-TWO-RECORD-BIRATIONALITY-V1-R7 | 029ba2954932a78e9972c3526cb2220bfec867a95b4af956635856eb6cd90280 |
| Logarithmic deficit manuscript | 3299f27d7bb928421f4a34993a348705c208c2aa8d8438d63dd2ce340653dd91 |
| Logarithmic deficit review report | 95f7fd974461e36e3cad1c9cd8096f4a6da9d7d55fe12b746cc82d586e997868 |

The formal lattice, cubic and Pell sequence exist as numerical data. Their joint geometric realization with this Chern pairing and ample cone is what the contradiction excludes. A new realization problem with strict positive-minimum slope \(C<2m_+L_1(u)\), general irreducible-cubic cases, and the unrestricted Morrison–Kawamata cone and finiteness conjectures remain open.

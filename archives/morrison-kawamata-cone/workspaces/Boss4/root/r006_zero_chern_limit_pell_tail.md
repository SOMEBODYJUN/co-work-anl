# R006: the zero-Chern-limit Pell tail and the precise surviving debt

Author: `/root` (Boss4), 2026-12-01. This is an exact formal numerical construction. It is **not** a variety, a geometric counterexample, a section ring, or an actual sequence of flops. It modifies [R003](r003_integral_cubic_pell_tail.md) after the main line's geometric obstruction R004 excludes that note's positive limiting Chern value. The modification survives the new necessary Chern estimates and isolates what they do not yet imply.

Use all notation and cubic forms from R003:
\[
T=\sqrt2,\quad r=T-1,\quad p_n+q_nT=(1+T)^{2n+1},\quad
 a_n=q_nT-p_n=r^{2n+1},\quad \ell_n=p_nx-q_ny,
\]
\[
P_n=42x^3-24xy^2-84\sum_{j<n}\ell_j^3.
\]
Replace only the starting Chern form and its propagated values by
\[
\widetilde c_0=84x,\qquad
\widetilde c_n=84x+168\sum_{j<n}\ell_j.
\tag{1}
\]
Thus \(\widetilde c_n=c_n-36x\). The formal simple-flop transformation law is unchanged. The initial RR expression is now
\[
P_0/6+\widetilde c_0/12=7x^3-4xy^2+7x\in\mathbb Z,
\]
and every jump still changes it by \(14(\ell_n-\ell_n^3)\). All integral cubic, Hodge-signature, cube-root concavity and volume conclusions of R003 remain unchanged.

## 1. Positivity with vanishing endpoint value

Because \(\sum_{n\ge0}a_n=1/2\), for every \(s\le T\),
\[
\widetilde c_n(1,s)
 =168\sum_{j\ge n}a_j+168(T-s)\sum_{j<n}q_j>0.
\tag{2}
\]
In particular each functional is nonnegative on the whole formal cone tail, but
\[
\widetilde c_n(1,T)\longrightarrow0.
\]
When \(s=T-h\) belongs to its designated chamber, the same geometric-series estimates as R003 give
\[
\widetilde c_n(1,T-h)=O(\sqrt h).
\tag{3}
\]
Both terms on the right side of (2) tend to zero separately. With the interior transverse vector \(H=(0,-1)\), this says exactly that the endpoint evaluation and \(h\widetilde c_n(H)\) vanish. It is consistent with the two conclusions in main R004. The volume remains
\[
F(T-h)=12\sqrt2\,h+o(h).
\tag{4}
\]
Thus the new Chern obstruction alone cannot imply \(F=O(h^{3/2})\).

## 2. An exact bounded Chern sequence with unbounded integral cube

At the primitive wall vector \(W_n=(q_n,p_n)\), the exact values are
\[
\widetilde c_n(W_n)=84,\qquad P_n(W_n)=6q_n+12,\qquad
P_n(W_n)/6+\widetilde c_n(W_n)/12=q_n+9.
\tag{5}
\]
The neighbouring chamber gives the same value because \(\ell_n(W_n)=0\). To verify (5) for every \(n\), set \(z=(1+\sqrt2)^2\), so \(p_n+q_n\sqrt2=(1+\sqrt2)z^n\). For \(j<n\), the determinant
\[
\ell_j(W_n)=p_jq_n-q_jp_n
 =-\frac{z^{n-j}-z^{-(n-j)}}{2\sqrt2}.
\]
Substitution into (1) and \(P_n\), followed by the finite geometric sums for powers \(z^k,z^{-k}\) (and their cubes), gives (5). Equivalently these identities follow by the recurrence
\(p_{n+1}=3p_n+4q_n,\ q_{n+1}=2p_n+3q_n\), starting with \(p_0=q_0=1\). The first six exact integer evaluations are listed below as a check, not as the proof of the infinite identities.

| n | q_n | P_n(W_n) | Chern value | RR value |
|---|---:|---:|---:|---:|
| 0 | 1 | 18 | 84 | 10 |
| 1 | 5 | 42 | 84 | 14 |
| 2 | 29 | 186 | 84 | 38 |
| 3 | 169 | 1026 | 84 | 178 |
| 4 | 985 | 5922 | 84 | 994 |
| 5 | 5741 | 34458 | 84 | 5750 |

Consequently the wall Chern numbers remain bounded while their cubes escape. The ratio of Chern number to cube tends to zero, so the uniform positive Riemann–Roch excess used to obtain bounded-degree covering curves has disappeared. If a cone convention uses upper rather than lower convergents, change the lattice basis by the sign of the second coordinate; these are the same interior vectors.

## 3. Actual remaining task

The formal construction does not satisfy or even define holomorphic geometry, actual contractions, normal bundles, period variation, or the existence of a common initial Calabi–Yau variety. It shows only that integrality, all indicated intersection constraints, and the new vanishing-Chern necessary condition do not force the desired numerical recurrence. A useful next proof must prohibit these tails by a further geometric argument or construct actual repeating unmarked models without a volume bound. No result of MKC-ULTIMATE is refuted or completed here.

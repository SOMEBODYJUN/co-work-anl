# Exact Pell wall invariants and an ample bounded-Chern sequence on a Calabi–Yau threefold

The reviewer `/root/absolute_synthesis` checked the entire [root R006](../root/r006_zero_chern_limit_pell_tail.md), frozen at SHA-256 `b3bf29d38318aede3f8941e0bfdce181949ca0e83d400d680df60555792edb98`, against its definitions and the inherited [root R003](../root/r003_integral_cubic_pell_tail.md). **Verdict on R006.** Its formal numerical construction, exact identities and stated limitation hold. Below are an independent proof for every wall, a sharper asymptotic for its formal volume and a separately verified geometric example.

## 1. Two telescoping identities

Put \(T=\sqrt2\), \(z=3+2T\), and write \(z^n=u_n+t_n T\). Then \(u_n^2-2t_n^2=1\). Write \((1+T)z^n=p_n+q_n T\) as in R006. For \(n\ge1\),
\[
 q_n=u_n+t_n,\qquad q_{n-1}=u_n-t_n,\qquad
 \ell_j(q_n,p_n)=-t_{n-j}\quad(0\le j<n).
\]
The second identity uses \((1+T)/z=T-1\). For the determinant in the third identity, divide the expressions in \(1,T\) at \(n\) and \(j\) or expand \((p_n+q_nT)(p_j-q_jT)=-z^{n-j}\). Comparing the \(T\)-coefficients gives exactly its sign. Thus
\[
 q_n-q_{n-1}=2t_n,
 \quad (q_n^3-3q_n)-(q_{n-1}^3-3q_{n-1})
       =2t_n(3u_n^2+t_n^2-3)=14t_n^3.
\]
Starting with \(q_0=1\) gives \(2\sum_{k=1}^nt_k=q_n-1\) and \(14\sum_{k=1}^nt_k^3=q_n^3-3q_n+2\). At \(W_n=(q_n,p_n)\) one has \(p_n^2=2q_n^2-1\). Consequently the propagated Chern form has value \(84q_n-168\sum_{k=1}^nt_k=84\), and the cubic is
\[
 -6q_n^3+24q_n+84\sum_{k=1}^nt_k^3=6q_n+12.
\]
The formal Riemann–Roch evaluation is \(q_n+9\). No verification from a finite prefix enters these identities.

Let \(a_j=q_jT-p_j=(1+T)^{-(2j+1)}\), \(h_j=a_j/q_j\). The exact Chern formula on \((1,T-h)\) is \(168\sum_{j\ge n}a_j+168h\sum_{j<n}q_j\); it is positive on the entire inward side \(h\ge0\). On the designated chamber \(h_n\le h\le h_{n-1}\), geometric sums and \(h_n\asymp q_n^{-2}\) bound both terms by a constant times \(\sqrt h\). The claimed vanishing of the two distinct nonnegative terms follows.

## 2. The curvature and exact order of the remainder

Set \(\Phi(h)=F(T-h)\). Twice differentiating the locally finite cubic sum gives
\[
 \Phi''(h)=-48+504\sum_{h_j>h}q_j^2(a_j-q_jh).
\]
There is \(c>0\) with \(c/q_j<a_j<c^{-1}/q_j\) for all \(j\), and ratios \(q_{j+1}/q_j\) stay bounded above and away from one. The last index with \(h_j>h\) therefore has \(q_j\asymp h^{-1/2}\). The sum is at most a constant times the geometric sum of those \(q_j\), hence is \(O(h^{-1/2})\). For the lower bound take the last index with \(h_j\ge2h\). Its denominator is also comparable to \(h^{-1/2}\), while \(a_j-q_j h\ge a_j/2\). Its one term in the sum is bounded below by a positive multiple of \(h^{-1/2}\). Consequently \(\Phi''(h)\asymp h^{-1/2}\) for all sufficiently small positive \(h\), including wall values. R003 computes \(\Phi(0)=0\) and \(\Phi'(0+)=12\sqrt2\) by convergent geometric series. Integrating the two curvature bounds twice gives
\[
 \Phi(h)=12\sqrt2\,h+\Theta(h^{3/2}).
\]
Thus this tail satisfies the curvature requirement of [absolute 008](008_infinite_wall_volume_curvature.md) and the zero limiting Chern conditions of [main R004](../main_conjecture/r004_persistent_low_degree_fibres_at_an_irrational_end.md), but fails the \(O(h^{3/2})\) bound for the entire volume. This is only a formal example of the listed identities and inequalities. No actual variety is associated to its Pell wall tail.

## 3. A geometric counterexample to an unrestricted bounded-Chern assertion

Take Gross–Popescu's generally chosen \(Y=V^1_{8,y}\), the smooth projective simply connected Calabi–Yau small resolution of the nodal complete intersection \(V_{8,y}\) of four quadrics in \(\mathbb P^7\) which carries the \((1,8)\)-polarized abelian surface fibration \(p:Y\to\mathbb P^1\). Here \(h^{1,1}=h^{1,2}=2\), and the 64 exceptional curves of the small map \(g:Y\to V_{8,y}\) are sections of \(p\). Let \(H=g^*\mathcal O(1)\) and \(B=p^*\mathcal O(1)\). Gross–Popescu's computation gives \(H^3=16\), \(H^2B=16\), \(B^2=0\). For every integer \(k\ge1\), \(H+kB\) is ample: the map \((g,p):Y\to V_{8,y}\times\mathbb P^1\) contracts no curve, since \(g\)-exceptional curves are sections. This proper map is finite onto its image, and the indicated class is the pullback of an ample bundle there. [Gross–Popescu, §§6.5–6.7](https://arxiv.org/pdf/math/0001089) · [Schnell, §3, explicit small model, intersection numbers and sections](https://www.math.stonybrook.edu/~cschnell/pdf/papers/gross-popescu.pdf#page=4)

A smooth abelian fibre has trivial normal bundle and tangent bundle, so \(c_2(Y)B=0\). To compute \(c_2(Y)H\), choose a general hyperplane avoiding the 64 nodes. Its pullback is a smooth complete intersection surface \(S=(2,2,2,2)\subset\mathbb P^6\). Its normal sequence gives \(c(T_S)=(1+h)^7/(1+2h)^4\) through degree two, so \(c_1(S)=-h\), \(c_2(S)=5h^2\), \(\int_Sc_2(S)=80\). The normal bundle of \(S\) in \(Y\) is \(\mathcal O_S(h)\). Hence \(c_2(Y)H=80-16=64\). It follows explicitly that
\[
        c_2(Y)(H+kB)=64,\qquad (H+kB)^3=16+48k\to\infty.
\]
These are genuine ample polarizations on a fixed smooth simply connected threefold of Picard rank two. The limit ray is the achieved rational fibre ray. Its positive square is zero and \(\operatorname{vol}(B+tH)=48t^2+16t^3\). This example disproves the assertion that a bound on \(c_2\)-degrees by itself bounds volumes of such polarizations. Its fibration, its vanishing positive square, and its single model do not supply an instance of a putative unattained irrational ray with positive volume derivative. Any separate geometric route based on these small Chern numbers must use additional information of that kind.

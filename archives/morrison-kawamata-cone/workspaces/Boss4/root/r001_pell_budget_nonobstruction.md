# R001: a Pell sequence that survives the numerical wall budgets

Author: `/root` (Boss4), 2026-12-01. Status: exact arithmetic calculation; no geometric realization is asserted. This records a failed inference, not a counterexample to MKC-ULTIMATE.

## Question actually tested

Can positivity of changing integral Chern functionals, together with summability of their decreases and of the cubic-volume wall terms, alone exclude an irrational rank-two movable end?

The following sequence shows that these particular numerical conditions are compatible. Additional geometric constraints are necessary.

## Exact construction

Put \(T=\sqrt2\), \(r=\sqrt2-1\), and define positive integers \(p_n,q_n\) for \(n\ge0\) by
\[
 p_n+q_n\sqrt2=(1+\sqrt2)^{2n+1}.
\]
Thus \((p_0,q_0)=(1,1)\), \((p_1,q_1)=(7,5)\), and \((p_2,q_2)=(41,29)\). They are primitive lower convergents to \(T\), since \(p_n^2-2q_n^2=-1\). Set
\[
 a_n=q_nT-p_n=r^{2n+1}>0,\qquad
 \ell_n(x,y)=p_nx-q_ny.
\]
The elementary geometric-series identity is
\[
 \sum_{n\ge0}a_n=\frac{r}{1-r^2}=\frac12.
\]
Define integral linear forms
\[
 c_n=(1,0)+2\sum_{j<n}\ell_j.
\]
For the irrational end \(u=(1,T)\),
\[
 c_n(u)=1-2\sum_{j<n}a_j=2\sum_{j\ge n}a_j>0,
 \qquad c_{n+1}(u)-c_n(u)=-2a_n.
\]
For every slope \(s\le T\),
\[
 c_n(1,s)=c_n(u)+2(T-s)\sum_{j<n}q_j>0.
\]
Consequently each integral form is positive on every positive sector approaching this end from below, despite a strictly positive summable decrease at every wall. Also
\[
 q_n=\frac{a_n^{-1}+a_n}{2\sqrt2},\qquad
 \sum_{n\ge0}q_na_n^2
 =\frac1{2\sqrt2}\sum_{n\ge0}(a_n+a_n^3)<\infty.
\]
This is the same stronger summability type that arises from the first derivative of the piecewise cubic volume in a wall chart: \(q_n^3(T-p_n/q_n)^2=q_na_n^2\). The unweighted cubic sum \(\sum a_n^3\) converges as well.

## Exact limitation and next step

No threefold, integral cubic intersection system, flop graph, effective divisor, or actual birational automorphism is constructed here. In particular the calculation does not pay the full compatibility conditions on adjacent cubic forms, Hodge index, Chern classes, or all integral ample divisor volumes. It only blocks the inference from the displayed positivity and summability conditions to finiteness of the wall sequence.

The next main-line obligation is to derive a geometric recurrence, an extra positivity/vanishing identity, or a bounded ample polarization mechanism that is stronger than these budgets. The author sent this calculation to `/root/main_conjecture` and `/root/absolute_synthesis` while they were deriving their wall-volume estimates.

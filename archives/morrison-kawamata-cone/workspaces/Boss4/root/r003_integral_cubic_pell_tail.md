# R003: an integral cubic Pell tail surviving Hodge, Chern and RR tests

Author: `/root` (Boss4), 2026-12-01. Status: proved formal numerical construction and a limitation of the present approach. **No variety, flop, section ring or geometric counterexample is constructed.** This refines R001 to include compatible integral cubic forms, the simple-flop Chern transformation, Riemann–Roch integrality and the local Hodge signature. It explains why the main proof must obtain additional geometry to force bounded polarizations.

## 1. Lattice, walls and exact moment sums

On the lattice \(\mathbb Z^2\) with coordinates \((x,y)\), put \(T=\sqrt2\), \(r=T-1\), and
\[
 p_n+q_nT=(1+T)^{2n+1},\qquad
 a_n=q_nT-p_n=r^{2n+1},\qquad s_n=p_n/q_n \quad(n\ge0).
\]
The primitive rational slopes \(s_n\) increase to \(T\). The exact identities are
\[
 \sum a_n=\frac12,\qquad
 \sum a_n^3=\frac1{14},\qquad
 q_n=\frac{a_n^{-1}+a_n}{2T},\qquad
 \sum q_na_n^2=\frac{T}{7}.
\tag{1}
\]
All follow from geometric series and \(r^{-1}-r=2\), \(r^{-3}-r^3=14\).

Let \(\ell_n=p_nx-q_ny\). The formal old side of wall \(n\) is \(y/x<s_n\), on which \(\ell_n>0\). Define homogeneous integral cubic and linear forms
\[
 P_0(x,y)=42x^3-24xy^2,\qquad c_0(x,y)=120x,
\]
\[
 P_n=P_0-84\sum_{j<n}\ell_j^3,\qquad
 c_n=c_0+168\sum_{j<n}\ell_j.
\tag{2}
\]
On the sector \(s_{n-1}<y/x<s_n\), use \(P_n,c_n\); discard any fixed finite initial segment if necessary. Each cubic's mixed coefficients are divisible by three, so it is the diagonal evaluation of an integral symmetric trilinear form. At a wall the cubic and its first two derivatives agree. The displayed jump pair is precisely the algebraic shape of the cubic/Chern change for 84 virtual simple curves with primitive functional \(\ell_n\). This match is an identity of forms, not a claim that such curves exist.

For every lattice vector,
\[
 \frac{P_0(x,y)}6+\frac{c_0(x,y)}{12}
     =7x^3-4xy^2+10x\in\mathbb Z.
\]
The change of this RR expression across one wall is
\[
 -14\ell_n^3+14\ell_n=14(\ell_n-\ell_n^3)\in\mathbb Z.
\tag{3}
\]
Thus every chamber has integral formal RR values. The usual stronger divisibility of \(\ell^3-\ell\) is also satisfied.

## 2. The piecewise homogeneous volume candidate

For \(s<T\), close enough to \(T\), define the locally finite sum
\[
 F(s)=42-24s^2+84\sum_{j\ge0}(q_js-p_j)_+^3.
\tag{4}
\]
It equals \(P_n(1,s)\) on the indicated chamber. The positive summands admit their endpoint sum by monotone convergence. Equation (1) gives
\[
 F(T)=42-48+84/14=0,
\]
\[
 \lim_{s\uparrow T}F'(s)
    =-48T+252\sum q_ja_j^2=-12T.
\tag{5}
\]
The convergent derivative sum and the mean value theorem therefore give
\[
                   F(T-h)=12T h+o(h)\quad(h\downarrow0).
\tag{6}
\]
In particular \(F>0\) on a sufficiently short interior tail. This tail has linear vanishing, rather than the \(h^{3/2}\) bound required by the actual-return criterion.

The second derivative has the quantitative bound
\[
                       F''(T-h)=O(h^{-1/2}).
\tag{7}
\]
Indeed a summand can be active only when \(a_j-q_jh>0\). Since \(a_j/q_j\) is comparable to \(a_j^2\), the last active term has \(a_j\) comparable to \(\sqrt h\) up to the fixed geometric ratio \(r^2\). The sum bounding the nonconstant part of \(F''\) is
\[
 504\sum_{\rm active}q_j^2(a_j-q_jh)
 \ \le\ 504\sum_{\rm active}q_j^2a_j=O(h^{-1/2}),
\]
because \(q_j^2a_j=O(a_j^{-1})\) and these reciprocals grow geometrically. Equations (5)–(7) also hold at walls by the matching derivatives.

For the homogeneous cubic on a chamber, its Hessian determinant at \((1,s)\) is
\[
                   6F(s)F''(s)-4F'(s)^2.
\]
It tends to \(-4(12T)^2=-1152\). Hence it is strictly negative throughout a sufficiently short tail. Its quadratic form has signature \((1,1)\), with the chamber direction positive because its self-pairing is \(6F>0\). This is the required two-dimensional divisor Hodge signature. Equivalently the homogeneous cube root has negative semidefinite Hessian; its radial kernel and the matching derivatives give a concave function on the convex tail sector. These are checks of the numerical signature and concavity, not a replacement for a geometric Hodge theorem.

## 3. Positivity of every Chern functional on the whole tail

For each \(n\), equation (1) gives
\[
 c_n(1,T)=120-168\sum_{j<n}a_j
          =36+168\sum_{j\ge n}a_j>36.
\]
For any \(s\le T\),
\[
 c_n(1,s)=c_n(1,T)+168(T-s)\sum_{j<n}q_j\ge36.
\tag{8}
\]
Thus the changing integral linear forms stay positive on the entire positive tail, including the formal global outer ray. This holds for every chamber's form, not just its own chamber. The exact first-moment budget and the stronger derivative budget both converge.

Along a chamber containing \(s=T-h\), (8) and the geometric series also imply
\[
                         c_n(1,T-h)=36+O(\sqrt h).
\tag{9}
\]
Indeed the remaining \(a_j\) tail is \(O(\sqrt h)\) and \(h\sum_{j<n}q_j=O(\sqrt h)\). The constants do not depend on the chamber index.

## 4. Integral volumes still escape, consistently with boundedness

Let \(p/q<T\) approach \(T\), with \(p,q\) integers and \(q>0\). Pell's quadratic equation gives the uniform one-sided estimate
\[
 T-p/q=\frac{2q^2-p^2}{q^2(T+p/q)}\ge\frac1{3q^2}
\]
for all sufficiently near slopes. By (6), the cubic of the integral vector \((q,p)\) in its chamber is at least \(6T q^3(T-p/q)\), hence at least \(2Tq\). It tends to infinity. Thus no infinite sequence approaching the outer ray has bounded integral cubic, even though each cubic is a positive integer.

This remains compatible with the additional upper Chern-versus-volume estimate from the big-nef argument. By (9) one has \(c_n(q,p)\le40q\) sufficiently far down the tail, while \(P_n(q,p)\ge2Tq\). In particular \(c_n(q,p)\le160P_n(q,p)+9\) there. The latter loose estimate is not enough to force bounded \(P_n(q,p)\).

## 5. Precisely what remains missing

This construction simultaneously survives the indicated simple-flop jump law, discrete cubes, RR integrality, positivity of the Chern forms on the whole formal cone, the local divisor Hodge signature, cube-root volume concavity, and the published-style Chern upper bound for integral big-nef classes. It provides no effective system, contraction, complex structure, deformation family, period data or actual identification of any varieties. Other necessary geometric or topological constraints have not been checked.

The correct inference is only that the listed numerical tests do not imply the desired \(O(h^{3/2})\) bound or bounded-polarization sequence. The main conjecture is untouched. The next useful research step is a genuinely geometric condition excluding the linear-vanishing tail, or a different construction of actual repeated models. Repeating these same numerical tests cannot pay that obligation.

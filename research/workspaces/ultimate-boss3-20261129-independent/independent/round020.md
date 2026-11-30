# Round 020 · All first failure orders on the square-square puncture

Independent author candidate for fresh mathematical review. The unrestricted absolute and relative Morrison–Kawamata A+B+C problem is open.

## 1. Statements and bounds

Work over \(R=\mathbb C[[z,w]]\) in the completion of a smooth surface inside a smooth fourfold. Suppose the first normal derivative of a regular mapped jet has zero ideal of exact complete analytic type \((z^2,w^2)\). Allow the surface base and the parameter to vary in its source. Fix the *entire* regular truncation through \(k-1\), where \(k\ge2\). A pair of actual embedded images on the puncture extending this truncation has a determinant residue in \(R/(z^2,w^2)\) in degree \(k\). The following bounds apply to every such choice of lower jet, representative and subsequent one-chart and common coefficients.

**Local theorem.** A nonzero residue is incompatible with actual order \(M_k\), where one can take

\[
\begin{split}
 M_2&=5,\\
 M_k&=10k-14 &&(k\ge4\ \text{even}),\\
 M_k&=\max\{10k,\ eN(B_*+1)\} &&(k\ge3\ \text{odd}),\\
 e&=(k-1)/2,\quad N=3k(k-1),\quad b_0=3(k-1),\\
 L_0&=2b_0^2+2,\qquad B_*=[b_0(L_0+1)]^{2(k+1)} .
\end{split} \tag{1}
\]

In particular the unrestricted sextic bound is **46**. The flat jet reaches order 20 and fails at order 21, so the least unrestricted sextic bound is between 21 and 46. The terminal balanced calculations in (1) come from I19 §§5–7 (also I18 for \(k=3\)). The new ingredient removes the restriction on all lower coefficients by excluding **every** genuinely earlier moving center, including arbitrarily large gaps between its slope and balance. Sections 2–6 prove this independently of the balanced case. Section 7 gives the terminal calculation and the proof of uniform existence of a finite odd bound separately from the explicit odd bound.

**Projective consequence.** Suppose \(S\) is a smooth complex projective K3 of self-intersection zero in a smooth projective fourfold \(X\) with \(K_X\simeq\mathcal O_X\). Assume \(\operatorname{Pic}S=\mathbb ZA\), \(A\) ample, \(n=A^2\ge4\), and the saturated span of the global sections of \(N_{S/X}\) is \(A\). At every first regular failure \(k\ge3\), every square-square component of the actual global residue vanishes, with arbitrary lci companion factors. If every factor is square-square or curvilinear, a specified regular quadratic, when present, prolongs compatibly in every order. The Hilbert scheme is then smooth at \([S]\) of dimension \(2+n/2\), and \(S\) moves in a flat projective family with distinct smooth integral general members. For this mixed class the conclusion is unconditional when each curvilinear local length is at most eight, including the entirely square-square case. Section 8 gives the separate quadratic input and explains the passage from compatible regular maps to actual Hilbert motion.

## 2. The fixed actual overlap and the first weight

Choose a normal frame giving \(f=z^2,g=w^2\) by an invertible matrix over \(R\). Extending the matrix to the formal ambient normal coordinates is an ambient change of coordinates on the given map. Use the two ambient surface coordinates as the moving base on each source by formal inversion of their central restriction. Write a regular trial in the normal coordinates as \(a(t),d(t)\), with \(F=a',G=d'\). In degrees \(1,\dots,k-1\) this is the fixed map in the chosen frame. Set higher trial coefficients above degree \(k\) to zero. Through actual degree \(M\) the two charts have the form

\[
 (a(t),d(t)+H_f(t)/F(t)),\qquad
 (a(v)-H_g(v)/G(v),d(v)),\qquad
 H_f\in t^kR_z[[t]],\ H_g\in t^kR_w[[t]]. \tag{2}
\]

Solving the first normal-coordinate equality and substituting in the second gives

\[
 H_f=\sum_{\ell\ge1}\frac{F}{\ell!}
       (F^{-1}\partial_t)^{\ell-1}
       \left(\frac{H_g^\ell}{G^{\ell-1}F}\right).                    \tag{3}
\]

Indeed in the variable \(x=a(t)\), set \(Q=(H_g/G)\circ a^{-1}\) and \(P=d\circ a^{-1}\). In solving \(u=x+\xi Q(u)\), the coefficient of \(\xi^\ell\) in \(P(u)-P(x)\) is \(\partial_x^{\ell-1}(P'(x)Q(x)^\ell)/\ell!\). This follows by changing variables \(x=u-\xi Q(u)\) in a one-variable formal residue and integrating by parts. Then \(P'=G/F\). Each \(\ell\)-term of (3) starts in degree \(\ell(k-1)+1\), so the finite equation uses only realized coefficients. The nonlinear difference in each ordinary degree is prescribed by earlier degrees. Split a Laurent series by the signs of its \(z,w\) exponents. Terms negative in both variables give its class in \(R_{zw}/(R_z+R_w)\). Once that class vanishes the remaining reverse coefficient is determined up to an arbitrary common \(Q_j\in R\). This split preserves the weight of each monomial. [Gessel, formal Lagrange inversion](https://arxiv.org/abs/1609.05988) · [I19 §1](round019.md)

For \(q\ge2\) integrate (3) against \((a(T)-a(t))^{q-2}\,dt\) from 0 to \(T\). Integrations by parts in \(a(t)\) put every \(\ell<q\) term on the \(g\)-chart. At \(\ell=q\) the endpoint is the nonzero scalar \((q-2)!/q!\) times

\[
       \frac{H_g(T)^q}{F(T)G(T)^{q-1}}.                             \tag{4}
\]

The lower endpoints vanish by the order of \(H_g\). Integrated actual equality is known through \(T^{M+q-1}\). For \(x\mapsto x+\eta y\), with \(\eta\in\mathbb C\), the trial becomes \(a+\eta d,d\), while the reverse numerator remains exactly \(H_g\). The first chart is recovered by normalizing the sheared first coordinate on \(D(f+\eta g)\), using uniqueness on the original cover. Thus one can replace \(F\) by \(F+\eta G\) in (4), for arbitrary \(\eta\).

In degree \(qk\) the integrated terms \(\ell>q\) arrive later. Hence at actual order \(q(k-1)+1\) the common initial coefficient \(b=[t^k]H_g\) satisfies \(b^q\in(f+\eta g,g^{q-1})\) for each \(\eta\). Here the kernel of the simple generalized fraction with a regular sequence as denominator is the ideal it generates, by the colon identity for regular sequences. Taking the intersection gives \(b^q\in(f,g)^{q-1}\). In fact an initial form of smaller ideal degree would be divisible by each \(X+\eta Y\) in \((R/(f,g))[X,Y]\), and Vandermonde interpolation gives zero. In particular \(b^3\in(f,g)^2\) implies \(\operatorname{ord}_{(z,w)}b\ge2\). Nonzero residue therefore means \(\mu zw\bmod (f,g)\) for \(\mu\ne0\). Changing just the new degree \(k\) of the regular trial accounts for an arbitrary element of \((f,g)\). Choose this degree so \(b=\mu zw\) exactly and retain all coefficients it induces in (2).

Put \(r=k-1\). Give \(z,w\) weight \(h>0\) and \(t\) weight 1. Substitute \((\epsilon^h z,\epsilon^h w,\epsilon T)\), and divide \(a,d\) by \(\epsilon^{2h+1}\), \(H_f,H_g\) by \(\epsilon^{4h+1}\). Clear halves before this operation when \(h\) is half-integral. The charge has excess \(\delta=r-2h\). We first consider \(h<r/2\). Any derivative term of base degree \(j<2\) in \([t^i]F,[t^i]G\) can meet the central squares only at \(h=i/(2-j)\). A monomial of degree \(j<2\) in the common input \(Q_m,\ m>k\), can meet the charge only at \(h=(m-k)/(2-j)\). Terms of higher base degree cannot meet the threshold. There are finitely many possible half-integral crossings before balance, including for power series coefficients and arbitrary future common choices.

Assume there is a first crossing with a nonzero tied correction. At this \(h\) all normalized derivatives have nonnegative scaling order. The nonlinear terms of (3) have scaling order at least \(2\delta\) once the numerators have order at least \(\delta\). Induction in ordinary parameter degree, with the fixed sign split, proves this bound on both numerators and hence gives their common leading coefficient

\[
 T^k P,\qquad P=\mu zw+\ell(z,w)T^h+\kappa T^{2h}.                  \tag{5}
\]

Here \(\ell\) is a linear form, absent at a nonintegral \(h\). The leading \(F_0,G_0\) are \(z^2,w^2\) plus a possible linear form times \(T^h\) and a constant times \(T^{2h}\) in each. These statements retain all inputs that could occur at this crossing.

At excess \(5\delta\) in (4), the fifth endpoint is the sole remaining two-chart term. Consequently \(P^5\in(F_0+\eta G_0,G_0^4)\) as a weighted homogeneous polynomial, provided

\[
                         M+4\ge5k+10h .                              \tag{6}
\]

For precision, first work modulo \(T^{5k+10h+1}\) in the regular local power series ring with the additional \(T\) variable. The moving generators have the same cover as the central generators, since \(T\) is nilpotent. With that power of \(T\) the two moving denominators form a system of parameters, so the simple-fraction test gives membership for \(T^{5k}P^5\) modulo the cut. The variable \(T\) is a nonzerodivisor modulo the two denominators in the untruncated ring. Cancel \(T^{5k}\) and take the homogeneous part of weight \(10h\), below the remaining cut. Only then set \(T=1\). Shear interpolation gives \(P_1^5\in(F_d,G_d)^4\) for the three resulting polynomials on the affine \(z,w\) plane. The leading monomials of \(F_d,G_d\) are the relatively prime \(z^2,w^2\). Thus their quotient has length four, with basis \(1,z,w,zw\), and \(P_1\) has nonzero residue. At a curvilinear local factor of length \(D\le4\), with coordinates giving ideal \((u,v^D)\), a nonzero residue of order \(j<D\) would give \(5j\ge4D\), impossible. There must be a noncurvilinear factor. Both conic gradients vanish there. Solving their two value and two gradient pairs, and using that \(P_1^5\) vanishes to order at least eight there, yields

\[
    F_0=(z+pT^h)^2,\qquad G_0=(w+q_0T^h)^2,\qquad
    T^kP=L(z+pT^h)(w+q_0T^h),\quad L=\mu T^k .                      \tag{7}
\]

For example a conic \(z^2+a z+b w+c\) must have \(b=0\) and \(c=a^2/4\). At nonintegral \(h\) the linear slots are absent and both shifts vanish. At integral \(h\), a stationary (7) likewise makes every tied correction zero. We exclude a genuinely moving (7) for *all* \(\delta>0\) next.

## 3. Integral centering and the sheared moment distributions

Now \(h\) is a positive integer. Start with \(Z=z+pT^h,\ W=w+q_0T^h\). Retain terms through \(\epsilon^\delta\) beyond the leading normalized derivatives. There is a unique central section \((Z,W)=(s(\epsilon,T),t_0(\epsilon,T))\), reducing to \((0,0)\) at \(\epsilon=0\), satisfying \(F_Z=G_W=0\) through this precision. At order \(i\ge1\) the two equations divide the known errors by the diagonal entries \(2,2\). All coefficients of \(s_i,t_{0,i}\) therefore lie in \(\mathbb C[T]\). Each is homogeneous of weight \(h+i\), hence a scalar times \(T^{h+i}\). Subtract this section from the two coordinates and again call them \(Z,W\). This is an invertible **passive translation** over each actual Artin truncation. The shifts are all divisible by \(T\), so in that ring \(D(z),D(w)\) are exactly \(D(Z),D(W)\). It changes neither mapped image, neither lower truncation, nor any coefficient chosen in (2). The derivative conjugates to

\[
 D=D_0+\sum_{i\ge1}\epsilon^i D_i,\qquad
 D_0=\partial_T+V\partial_Z+U\partial_W,\quad
 V=phT^{h-1},\quad U=q_0hT^{h-1}.                                  \tag{8}
\]

Each \(D_i\) for \(i>0\) is a \(T\)-polynomial linear combination of the two transverse derivatives. The auxiliary translation can be extended to any finite accuracy by the same recurrence. It is used inside a coefficient test and is undone at the end.

Write the recentered normalized reverse numerator as \(\epsilon^\delta N\). Thus \(N_0=LZW\), \(F_0=Z^2,G_0=W^2\). All coefficients \(N_i\), \(0\le i\le\delta\), are regular in **both** variables through the actual truncation. For \(i<\delta\) the corresponding forward and reverse coefficients coincide by (3). At \(i=\delta\) their difference is \(D_0(L^2)/2\), a polynomial, by the \(\ell=2\) term of (3). The intersection of the one-chart rings modulo \(T^{M+1}\) is the regular ring, by taking each \(T\)-coefficient at the central cover. After the translation these regular coefficients are weighted homogeneous polynomials of weight \(2h+k+i\le2k-1\), and hence are determined in full when \(M\ge2k-1\). Arbitrary common input at this last order is included in \(N_\delta\). The coefficients of \(F,G\) at order \(i\) have weight \(2h+i\). All these polynomial statements may equivalently be obtained by first translating in the finite Artin ring and lifting its regular homogeneous components in their indicated weights.

For every \(1\le a\le q-1\), \(q=2,3,5\), the Artin coefficient test supplied by (4) before excess \((q+1)\delta\) is

\[
       \left[\frac{N^q}{F^a G^{q-a}}\right]_{\epsilon^i}=0
               \quad (0\le i<\delta) .                                 \tag{9}
\]

Here and below a bracket without an explicit monomial means the two-chart class, through the available \(T\)-precision. To verify (9), use (4) first in the sheared chart. The terms after \(\ell=q\) have order at least \((q+1)\delta\); all previous terms are on one chart as integrated functions. Divide out \(\epsilon^{q\delta}\) coefficientwise in the Čech quotient. In the ring truncated in \(\epsilon\) and \(T\), the pair \(F,G\) has the same open cover as its central squares. The transformation of the simple fraction from denominators \(F+\eta G,G^{q-1}\) to \(F^{q-1},G^{q-1}\) multiplies the numerator by

\[
        \sum_{j=0}^{q-2} F^{q-2-j}(-\eta G)^j .
\]

Indeed \(F^{q-1}\) is the first old denominator times this expression plus \((-\eta G)^{q-1}\); the other denominator is unchanged. This is the determinant of the triangular change of Koszul denominators. Equivalently the sheared fraction vanishes precisely when the numerator belongs to \((F+\eta G,G^{q-1})\). The pair is regular after either truncation since it lifts the central regular sequence across a free coefficient filtration. Intersecting the ideals by the same associated-graded interpolation as in §2 gives \((F,G)^{q-1}\), contained in every \((F^a,G^{q-a})\). Either argument proves (9); thus the intermediate distributions, including \((q,a)=(5,2)\), test the *same* numerator.

The only components of (9) required below are coefficients of \(Z^{-1}W^{-1}\). Before division by \(L^q\), such a component in \(\epsilon^i\) is homogeneous of weight \(qk+i+2h\) in \(T\). It is therefore a scalar times \(T^{qk+i+2h}\). For \(i<\delta\) this exponent is at most \((q+1)k-2\). An ordinary bound \(M\ge6k-2\) already includes every required coefficient directly through \(T^M\); (4) in fact supplies an additional \(q-1\) orders. The rows themselves use no negative power of \(T\). Having obtained each entire polynomial residue in this way, we may divide the resulting identity by \(L^q\) and do its scalar algebra over \(\mathbb C(T)\). In particular the critical-section construction never inverts \(T\).

## 4. The secondary transverse estimate at arbitrary gap

Write \(P'=N/L\) solely for the algebra of the preceding polynomial residues. Modulo \(\epsilon^{\delta+1}\), its central term is \(ZW\). By the critical-section choice the only possible linear transverse terms of \(F,G\) are respectively multiples of \(W,Z\). Consider the following quantities on this finite truncation:

* the \(\epsilon\)-orders of these two linear coefficients and those of the coefficients of \(Z,W\) in \(P'\);
* one half of the \(\epsilon\)-orders of the constant terms of \(F,G,P'\).

Let \(\lambda\) be their minimum, taking a missing coefficient to have infinite order. All finite values are positive integers or half-integers. We claim

\[
                             2\lambda\ge\delta .                         \tag{10}
\]

Suppose \(2\lambda<\delta\). In (9) select \(\epsilon^{2\lambda}Z^{-1}W^{-1}\). The complete list of contributions can be obtained as follows. In a monomial coefficient of \(F,G,P'\) of transverse degree \(d\) at positive scaling index \(i\), divide by its respective leading quadratic monomial. It then has transverse loss \(2-d\). For every such coefficient, \(i\ge\lambda(2-d)\). A positive-index term of transverse degree at least two gives strict inequality. A product with total index \(2\lambda\) and transverse degree \(-2\), measured against the degree-zero leading fraction, attains equality in every factor. Thus **only** the tied linear coefficients and the tied constants can contribute. A nonintegral \(\lambda\) simply leaves all linear slots zero. In particular no other regular common coefficient, higher derivative, or Laurent-chart correction can contribute to this test.

Denote the tied first and second coefficients by retaining the following transverse polynomial parts with a formal variable \(s\) recording the loss:

\[
 F=Z^2+s f_1 W+s^2 A_0,\qquad G=W^2+s g_1 Z+s^2 B_0,\qquad
 P'=ZW+s(uZ+vW)+s^2 E .                                                 \tag{11}
\]

Untied slots have coefficient zero. Compute the coefficient of \(s^2 Z^{-1}W^{-1}\) in \((P')^q/(F^aG^{q-a})\). The seven rows needed from (9) are

| \(q\) | \(a\) | Exact coefficient |
|---|---|---|
| 5 | 1 | \(f_1^2\) |
| 5 | 4 | \(g_1^2\) |
| 3 | 1 | \(-A_0-3f_1u+3v^2\) |
| 5 | 2 | \(-2A_0-10f_1u+10v^2\) |
| 3 | 2 | \(-B_0-3g_1v+3u^2\) |
| 5 | 3 | \(-2B_0-10g_1v+10u^2\) |
| 2 | 1 | \(2E+f_1g_1+2uv\) |

For example the leading monomial at \((5,1)\) is \(Z^3/W^3\). The only second-order transverse correction with \(Z\)-exponent \(-4\) is \(f_1^2W^2/Z^4\), so this row gives the square without any choice of sign or companion chart. More generally put \(x=f_1W/Z^2,\ y=g_1Z/W^2,\ c=u/W+v/Z\), and \(b=q-a\). Multiply \(Z^{q-2a}W^{2a-q}\) by

\[
 qE/(ZW)+\tbinom q2c^2-aA_0/Z^2-bB_0/W^2+
 \tbinom{a+1}2 x^2+\tbinom{b+1}2 y^2+abxy-qc(ax+by).
\]

Its mixed residue gives every displayed row. Over the characteristic-zero field the first two rows set \(f_1=g_1=0\). The fourth minus twice the third gives \(4v^2=0\); the sixth minus twice the fifth gives \(4u^2=0\). The remaining rows give \(A_0=B_0=E=0\), contrary to a genuine tie. This proves (10). For \(\delta=1\) the inequality is automatic. For \(\delta=2\) the only potentially earlier \(\lambda\) is \(1/2\), and the same rows remove the earlier constants. For \(\delta\ge3\) the argument works directly at the first secondary crossing without a bound on its position.

Consider the entire signed \(\ell=2\) inverse term at order \(3\delta\). It is half the coefficient of \(\epsilon^\delta\) in \(D(N^2/(FG))\). In the quotient by initial quadratics each coefficient of index \(i>0\) has transverse loss at most \(2i/\delta\) by (10), including at \(i=\delta\). The factors of both inverse series satisfy the identical bound by the geometric expansion in \(\epsilon\). Since the leading fraction is \(L^2\), its full coefficient of index \(j\le\delta\) has transverse degree at least \(-2j/\delta\). Every \(D_i\) in (8) loses at most one more degree. Hence the complete quadratic inverse term has degree at least \(-3\). This counts all products, their signs and the derivatives of the center.

The \(\ell=3\) inverse term at the same scaling order uses just \(N_0,F_0,G_0,D_0\). It is

\[
 \frac16D_0\big(Z^{-2}D_0(L^3 Z/W)\big).
\]

Its whole transverse degree \(-4\) component is

\[
       \frac{L^3}{3}
       \left(-\frac{V^2}{Z^3W}+\frac{U^2}{ZW^3}\right).                 \tag{12}
\]

In fact differentiating \(Z/W\) transversely gives \(V/W-UZ/W^2\); the two \(VU\) terms in the next transverse derivative cancel. Derivatives of \(L,V,U\) have greater transverse degree. All \(\ell\ge4\) start at \(4\delta\). The linear term supplies only single-chart coefficients. Both monomials in (12) are mixed in the translated localization and occur at \(T^{3k+2h-2}\). This is below \(4k\). Compatibility forces \(V=U=0\). It follows that \(p=q_0=0\). Exchanging the target coordinates exchanges the two charts, replaces \(L\) by \(-L\), and interchanges \(Z,W\) and \(V,U\). Formula (12) gives the same mixed requirement. In the reverse orientation the numerator is \(-H_f\), agreeing with \(-H_g\) through all the endpoint rows; their first difference at \(2\delta\) is regular by §3 and is already included in the quadratic degree bound.

## 5. The entire sextic degree-nine overlap

For \(k=6,h=1,\delta=3\), write \(a_i=F_i/Z^2,\ b_i=G_i/W^2,\ c_i=N_i/(LZW)\) for the normalized *scaling* coefficients in the integral coordinates of §3. Define

\[
\begin{split}
 d_2&=a_1^2+a_1b_1+b_1^2-a_2-b_2,\\
 d_3&=2a_1a_2+2b_1b_2+a_1b_2+a_2b_1-a_3-b_3
       -a_1^3-a_1^2b_1-a_1b_1^2-b_1^3,\\
 C_0&=1,\qquad C_1=2c_1-a_1-b_1,\\
 C_2&=2c_2+c_1^2-2c_1(a_1+b_1)+d_2,\\
 C_3&=2c_3+2c_1c_2-(2c_2+c_1^2)(a_1+b_1)+2c_1 d_2+d_3.
\end{split}                                                              \tag{13}
\]

The **complete nonlinear side** of (3) at scaling degree nine is

\[
     \frac12\sum_{i=0}^3 D_i(L^2 C_{3-i})
        +\frac16D_0\big(Z^{-2}D_0(L^3Z/W)\big).                         \tag{14}
\]

The entire linear side is the difference of the two degree-nine one-chart numerators. In particular \(c_3\), all eligible regular common choices, both second-order denominator corrections and the center derivatives occur in (13)–(14). The formulas follow by multiplying the two reciprocal series and the square of the numerator through degree three. We can display even the individual **signed** corrections to the three most singular mixed coefficients prior to imposing the last moment rows.

First apply the \(\lambda=1/2\) rows of §4 if needed. They eliminate constants in \(F_1,G_1,N_1\). In transverse degree \(-3\) of \(C_3\) only the indicated faces of \(F_1,G_1,N_1/L,F_2,G_2,N_2/L\) can occur. Write them as \(f_1W,g_1Z,uZ+vW,A_0,B_0,E\). Each third-order regular coefficient has loss at most two. A first-order term of degree at least two or a second-order term of positive degree cannot appear in a product of loss three at index three. The coefficients at \(Z^{-2}W^{-1}, Z^{-1}W^{-2}\) in (13) are, respectively,

\[
\begin{split}
 K_{21}&=-2A_0u+B_0f_1+2Ev+2f_1g_1v-f_1u^2,\\
 K_{12}&= A_0g_1-2B_0v+2Eu+2f_1g_1u-g_1v^2 .
\end{split}                                                              \tag{15}
\]

Differentiation of a one-chart Laurent term leaves it on that chart. Therefore the complete degree \(-4\) *mixed* coefficients of (14), in order \(Z^{-3}W^{-1}, Z^{-2}W^{-2}, Z^{-1}W^{-3}\), are

\[
 L^2\big(-V K_{21},-(U K_{21}+V K_{12})/2,-U K_{12}\big)
       +\frac{L^3}{3}\big(-V^2,0,U^2\big).                              \tag{16}
\]

The secondary rows at \(\epsilon^2\) set all seven scalars in (15) to zero. Their fifth, third and second endpoints require respectively at most \(T^{34},T^{22},T^{16}\) after clearing the displayed powers of \(L\). The surviving vector is read at \(T^{18}\). Thus an already specified translated leading stratum with the required initial weight bounds is incompatible, for instance, by actual order 34. Formula (16) displays the contribution concealed by isolating just one denominator product in the old coordinates. Interchanging \(Z,W\), \(f_1,g_1\), \(u,v\), \(A_0,B_0\) interchanges \(K_{21},K_{12}\). The initial orientation of the charge only changes the sign of \(L\) in the reversed cubic as described in §4. Equation (16), in the original monomial order, has the same surviving outer coefficients in the reverse computation.

For this unrestricted first failure the socle test uses actual order 16. The possible primary early slopes and the safe actual orders from (6) are

| Early slope \(h\) | Gap \(\delta\) | Primary fifth-endpoint actual order |
|---|---|---|
| \(1/2\) | 4 | 31 |
| \(1\) | 3 | 36 |
| \(3/2\) | 2 | 41 |
| \(2\) | 1 | 46 |

At the half-integral slopes (7) forces stationarity immediately. The other two are covered by §§3–4; the first can also be checked directly by (13)–(16). The terminal stationary coefficients at actual 21 are supplied in §7.

## 6. Passing every earlier slope

At a first crossing before \(r/2\), (7) and (12) give stationary \(F_0=z^2,G_0=w^2,P=\mu zw\). Inspecting the distinct parameter degrees in (5) and (7) now says that every alleged nonzero tied term was zero in the *original* weight computation, a contradiction. The passive tests were made after taking the moments and are undone before this conclusion. Thus no earlier crossing exists. For any \(k\ge4\), the largest half-integral slope strictly before \(r/2\) is \((k-2)/2\), so (6) holds for every earlier slope when \(M\ge10k-14\). This bound includes \(6k-2\), the socle test \(3(k-1)+1\), the ordinary degree in (12), and the full regular polynomial input through \(2k-1\). At \(k=3\) the only earlier slope is \(1/2\), with stationary conclusion from (7); (1) covers it. At \(k=2\) there are no earlier slopes. The proof uses one first-crossing contradiction on finite input; it does not extrapolate from a finite grid of parameter values or gaps.

At balance every normalized derivative and regular input has nonnegative weight. Although the nonlinear terms now can have zero excess, ordinary-degree induction in (3) still has strictly earlier inputs in each nonlinear contribution. With the sign split preserving weights, its weight-zero part yields a homogeneous embedded chart pair through the same actual order. This is precisely the balanced input of I19, including every eligible lower term. We recall the terminal arguments to specify the remaining ingredients of (1).

## 7. The terminal homogeneous pairs

For even \(k\), take integral weights \(\mathrm{wt}(z,w)=r,\ \mathrm{wt}(t)=2\). Since \(r=k-1\) is odd, the balanced pair has

\[
    F=z^2+A'U,\qquad G=w^2+B'U,\qquad
    H_g=t\sum_{j\ge1}h_j U^j,\qquad U=\mu t^r,\qquad
    \deg h_j=4-2j.                                                       \tag{17}
\]

The first two regular inputs are \(h_1=zw\) and \(h_2=c\), a scalar. Higher coefficients are obtained by the forced Laurent split. Dehomogenize at \(w=1\) solely to list the coefficients; a term \(z^b\) at degree \(j\) has full monomial \(z^bw^{4-2j-b}\). The forbidden range is \(4-2j<b<0\). In (3) the second nonlinear coefficient is \(r+1\), so \(h_2\) stays arbitrary. The third nonlinear coefficient is

\[
 \frac{3r+2}{2}\big(-A'z^{-2}+(r+2c+1)z^{-1}-B'\big).
\]

This fixes \(c=-(r+1)/2\), and the reverse coefficient \(h_3=(3r+2)B'/2\) at \(w=1\). At the fourth index the forbidden triple is

\[
 \left(
 -\frac{(2r+1)(4r+3)}3 A',\
 \frac{2r+1}{12}(12A'B'-5r^2-8r-3),\
 \frac{(2r+1)(4r+3)}3 B'
 \right).                                                               \tag{18}
\]

An exact recurrence for the computation is to start, for \(2\le\ell\le j\), with \((\sum_{a<j} h_aU^a)^\ell(1+B'U)^{1-\ell}/(z^2+A'U)\) through \(U^j\). For \(i=0,\dots,\ell-2\) apply the operator \((z^2+A'U)^{-1}(\ell-i+rU\partial_U)\). Multiply by \((z^2+A'U)/\ell!\), take the \(U^j\) coefficient and sum. This is direct differentiation of each term of (3). The outer two entries in (18) require \(A'=B'=0\), then the middle entry is nonzero for \(r\ge1\). Thus the balanced obstruction occurs at \(4r+1=4k-3\), including \(k=2\). For \(k=6\) it is \((-253A'/3,\ 11A'B'-154,\ 253B'/3)\). For sharpness in the stationary stratum take \(a=z^2t,\ d=w^2t,\ \mu=1,\ H_g(v)=zw\,v^{r+1}-(r+1)v^{2r+1}/2\). Writing the inverse as \(v/t=\sum d_j(t^r/(zw))^j\) gives
\(d_0=d_1=1,\ d_2=(r+1)/2,\ d_3=0,\ d_4=-(2r+1)(r+1)(5r+3)/12\). Thus both actual charts exist through \(4r\). The first forbidden \(d_4 z^{-2}w^{-2}\) is present at \(4r+1\). [I19 §5 and exact original checker](round019-quartic-check.py)

For odd \(k\), put \(e=(k-1)/2\) and take weights \(e,e,1\) on \(z,w,t\). At balance \(F=z^2+\ell_F(z,w)t^e+A't^{2e}\) and \(G=w^2+\ell_G(z,w)t^e+B't^{2e}\). The regular numerator inputs beyond \(\mu zw\,t^k\) consist of a linear form at \(t^{3e+1}\) and a scalar at \(t^{4e+1}\); one-chart parts at the same indices are retained. Homogeneity gives indices \(1\bmod e\) in the parameter transitions and ambient normal functions. Descend the punctured homogeneous base to \(C=\mathbb P^1\). The stabilizer acts on \(t\) by the \(e\)-th roots of unity; \(u=t^e\) is its invariant parameter, with local coordinates \(u/z,u/w\) on \(C\). The normal of the zero curve is \(\mathcal O_C(1)\). The two functions \(x^e,y^e\) are ambient fiber coordinates of \(\mathcal O_C(k)^{\oplus2}\) along the graph; their first derivatives \(f^e,g^e\) have no common zero on \(C\). The third-neighborhood transition before local dehomogenization is

\[
                   u'=u+\frac{e\mu}{zw}u^3+O(u^4).                     \tag{19}
\]

In fact \(v=t+\mu t^k/(zw)+O(t^{k+1})\), and \(v^e\) has the displayed first correction. The invariant quotient of original degree \(M\) is known at least through \(\lfloor M/e\rfloor\). A section of the pullback of \(\mathcal O_C(1)\) vanishing simply along \(C\) has a common leading coefficient \(\lambda_0\in\mathbb C^\times\). Its quadratic coefficients agree because (19) has no quadratic term. The cubic coefficients would then split the nonzero Čech class \(\lambda_0 e\mu/(zw)\) in \(H^1(\mathbb P^1,\mathcal O(-2))\), which is impossible.

Here is the finiteness argument without an effective approximation bound. If the homogeneous graphs existed compatibly at every order, sections of the pullback of \(\mathcal O_C(N)\) on their formal surface have dimension at most \(\sum_{j\ge0}h^0(\mathcal O_C(N-j))=\binom{N+2}{2}\). This follows by the order filtration and separatedness. At \(N=3k(k-1)\) the count of monomials of weighted degree \(N\) in the two base variables (weight one) and the two fiber coordinates (weight \(k\)) is \(\binom{N+2}{2}+k(k-1)\). Hence an irreducible polynomial factor containing a fiber variable vanishes on the graphs. Generic vanishing implies vanishing over every base point by the order filtration on the integral \(C\). In the projective closure of its integral surface, the exact graphs determine a common smooth branch over \(C\). More explicitly, a fiber coordinate with nonzero derivative at a point gives a factor \(Y-\phi(X)\) of the completed local equation over \(\widehat{\mathcal O}_{C,p}[[X]]\). The generic equation is irreducible over \(\mathbb C(C)\) by localization of an irreducible homogeneous polynomial; thus its function field maps into the generic graph field, and its integral closure into the normal graph ring. Reduction at the parameter defines a residue-field-valued point over the generic \(C\), whose closure in the normalization is isomorphic to \(C\) by finite birationality. The compatible completed factors select this same section. Integral normalization commutes here with passing to the product of the normal local completed branches: the finite birational map stays birational after completion at a common nonzerodivisor, and the normal local rings upstairs have normal completions by excellence. The graph factor is already normal. The chosen section consequently has a smooth neighborhood in the normalized surface, with its prescribed third neighborhood. Resolve the projective surface away from it. [Normal completions](https://stacks.math.columbia.edu/tag/0C23) · [Resolution of surfaces](https://stacks.math.columbia.edu/tag/0BGP)

The resulting smooth projective surface contains a rational \(C\) of self-intersection one. Its Albanese pullbacks have zero degree on \(C\); Hodge index and nefness make such a pullback numerically zero, so the Albanese image is a point and \(H^1(\mathcal O)=0\). The two sections of \(\mathcal O_C(1)\) lift to \(\mathcal O(C)\); together with the defining section of \(C\) they give a basepoint-free net. Its map to \(\mathbb P^2\) has degree one since \(C^2=1\), and the inverse image of the corresponding line is exactly \(C\). Every contracted curve is disjoint from \(C\), so the map is an isomorphism near the entire line by properness and finite birationality there. The retained projection to \(C\) gives a rational pencil on \(\mathbb P^2\), regular on the line and of degree one on it. A coprime pair of homogeneous forms representing this pencil cannot have a common point on the line: regularity there would make their local base ideal principal and force a common curve. Its degree is therefore one by restriction. The pullback of \(\mathcal O_C(1)\) is the hyperplane line bundle near the line and has a section vanishing simply on it, contradicting (19).

The eligible balanced derivative/numerator data have just nine scalar parameters in addition to nonzero \(\mu\). At each successive homogeneous order the forced Laurent split in (3) gives polynomial conditions on them, with monomial chart denominators. Beyond a possible failed degree, recursively retain the reverse-chart part and record mixed coefficients as equations. If all such polynomials vanished at one parameter point, the preceding infinite smooth graph would exist. The ideal of all equations in the finite parameter ring with \(\mu\) inverted is therefore the unit ideal. A finite subset already generates one. This proves a uniform finite odd bound without arithmetic claims about its size.

For the explicit bound in (1), the quantitative version of the same algebraic-curve argument in I19 §7 provides the following finite data. A graph on \(C\) through degree \(N(B_*+1)\) admits by the same monomial count an irreducible factor \(D\) of fiber degree at most \(b_0\) vanishing through \(B_*\), because there are at most \(N\) factors counted with repetitions. Deform the zero section in this jet, fixing its projection with any given tangent section of \(\mathcal O_C(1)\); all successive discrepancies lie in \(H^1(\mathcal O_C(1))=0\). The resulting two degree-\(k\) binary forms give a truncated arc on the equations of \(D\). Among their \(2(k+1)\) coefficients use one nonzero tangent coordinate as parameter \(a\), and substitute the other coordinates as known polynomials of degree \(<L_0\) plus \(a^{L_0}\) times new variables. The binary equations now have degree at most \(b_0(L_0+1)\). If no component through this center had nonconstant \(a\), multiplying \(a\) by a function invertible at the center and vanishing on the other components would give an element of the radical. The affine Noether exponent bound places its \(B_*\)-th power in the ideal, contradicted by the actual arc through order \(B_*\). An algebraic curve on a component through that center therefore gives exact solutions with \(a=\xi^m\) and the specified contact modulo \(\xi^{mL_0}\). [Jelonek, Theorem 1.3](https://doi.org/10.1007/s00222-004-0434-8) · [I19, §7, full finite construction](round019.md)

Over the generic base the \(X\)-degree of \(\operatorname{Res}_Y(D,D_Y)\) is at most \(2b_0^2\) for an orientation whose \(X\) has nonzero graph derivative. The resultant is nonzero by characteristic zero and irreducibility (a polynomial of \(X\) alone cannot have this order on the chosen tangent). Its polynomial Bézout identity bounds the valuation of \(D_Y\) on any integral Puiseux root by \(2b_0^2\). Distinct roots cannot have higher contact than that bound, by the difference quotient. At a point where the tangent section and the \(X\)-derivative are nonzero, rescale the local parameter of the exact arc to write \(X=\zeta^m\). The necessary root of its unit exists in \(\widehat{\mathcal O}_{C,p}[[\xi]]\). All conjugate roots in \(\zeta\) agree with the prescribed graph to \(X\)-order \(L_0>2b_0^2\), so coincide. Hence the graph is in \(\widehat{\mathcal O}_{C,p}[[X]]\). The same uniqueness gives a common generic branch over \(\mathbb C(C)\), including after switching the orientation by invertibility of the two generic tangent coefficients. Two tangent sections cover all base points. These are exactly the smooth factors needed in the preceding normalization argument. At \(k=3\) the constants reduce to \(N=18,\ b_0=6,\ L_0=74,\ B_*=450^8\), agreeing with I18. The only algebraization here concerns this auxiliary graded rational curve and its embedded graph.

## 8. Actual projective regular jets, Hilbert motion and the next type

Under the projective hypotheses in §1, write \(N=N_{S/X}\) and \(v:A\hookrightarrow N\) for its saturated normal line. Adjunction gives \(\det N\simeq\mathcal O_S\) and the quotient is \(I_P A^{-1}\). The two entries of \(v\) define a local complete intersection \(P\) of length \(n\) because \(c_2(N)[S]=0\). Let \(U=S\setminus P_{\mathrm{red}}\). For a specified regular map through \(k-1\), the discrepancy of its local degree-\(k\) prolongations modulo changes of the source has class

\[
       \beta_k\in H^1(S,I_PA^{-k-1})\simeq H^0(P,A^{-k-1}|_P).
\]

The normal part of the derivative has exactly the determinant cokernel \(I_PA^{-1}\); the base derivative identifies the surface tangents. Triple-overlap discrepancies map to zero in this cokernel. A zero class lets one correct local maps and glue their source transitions because the derivative is injective as a sheaf. The isomorphism follows from the vanished \(H^0,H^1\) of \(A^{-k-1}\). Locally \(\beta_k\) is \(b\bmod I_P\) in (2). The supported class restricts to zero on \(U\), providing an actual embedded order \(k\) there.

Here is the separate all-free input at \(k\ge3\), including the companion factors. For a specified free order \(m-1\) the obstruction to the next image lies in \(H^1(U,A^{-m-1})\). Localization injects it into the tuple of local \(H^2_p(S,A^{-m-1})\), and this **whole tuple** annihilates the evaluation of \(H^0(S,(m+1)A)\) by duality. Let \(Q=\lfloor(m-1)/(k-1)\rfloor\) and \(j=Q-1\). Integrating a trial (3) against \((a(T)-a(t))^j\) shows \(f^j\Psi_{m,p}=0\) in the local cohomology: at the first possible discrepancy the coefficient is the class multiplied by \(f^j\,m!j!/(m+j+1)!\). Terms \(\ell>Q\) have higher ordinary order, and all \(\ell\le Q=j+1\) integrate to a single chart. Shearing and polarizing give \(I_P^j\Psi_{m,p}=0\) at every point. There are at least \(n+2\) independent sections of \(I_P(2A)\) by Riemann–Roch and the length. A common curve would leave at most \(h^0(A)=2+n/2\) after division, so two members cut out a complete intersection \(J\subset I_P\). The consecutive syzygies for the two generators resolve \(J^j\) by \(\mathcal O(-2(j+1)A)^j\to\mathcal O(-2jA)^{j+1}\). Since \(m+1\ge Q(k-1)+2>2(j+1)\), positive-twist vanishing gives evaluation onto \(\mathcal O/J^j\), hence onto \(\mathcal O/I_P^j\), in degree \(m+1\). For \(j=0\) the class already vanishes. Thus the entire tuple is zero and the specified free image extends in each successive degree. Uniqueness as an image follows from \(H^0(U,A^{-m-1})=0\). In particular all the finite local orders in (1) are genuinely available at a higher first failure in this projective setting. [I13 §§1–4](round013.md) · [I19 §8](round019.md)

At a square-square point (1) excludes a nonzero component. At a curvilinear point of type \((u,v^D)\), the moment powers in §2 would require \(qj'\ge(q-1)D\) for every \(q\) if a nonzero residue had \(v\)-order \(j'<D\) modulo \(u\); this is impossible. Therefore a fixed regular quadratic in a union of these two types prolongs to a regular cubic, and the same argument applies to the chosen cubic, quartic and every subsequent regular map. This yields a compatible regular system over *all* \(S\).

For an unconditional starting quadratic in the asserted bounded mixed class, the earlier independent quadratic argument pays the actual free fifth on \(U\) for all lci factors jointly. The local \(k=2\) result of (17)–(18) eliminates every square component regardless of its companions. The earlier full-tuple interpolation reaches order nine for arbitrary lci factors, so \(b^8\in I_P^7\). A curvilinear charge of colength \(D\) and deficit \(s=D-j'\ge1\) has \(8s\le D\), and its principal residue ideal has length \(s\). Thus \(\tau\), the sum of all local residue-ideal lengths, is at most \(n/8\). I17 §2 gives the actual tenth whenever \(4\tau<n\) in the mixed case, using the complete local functional including its initially uncharged components. In the entirely curvilinear case that tenth is likewise available in I17. Hence \(b^9\in I_P^8\), so \(9s\le D\). If every curvilinear length is at most eight there is no charge. For pure square-square schemes the preceding fifth alone already supplies the regular quadratic. The lines of the present proof following that starting quadratic are independent of any local length restriction on the curvilinear factors. [I13 §§3–5](round013.md) · [I17 §§2–3, actual mixed tenth](round017.md)

To obtain Hilbert motion, take any \(\sigma\in H^0(S,A)\), realize the local source graphs with first term \(\varepsilon\sigma\), and use the compatible regular maps. At each subsequent order their vertical discrepancy is a Čech cocycle in \(A\); changes of base at that last order act only in higher degree on a graph with zero central value. Since \(H^1(S,A)=0\), one can correct and lift the graph at every order. The two ambient surface coordinates are formally invertible on the central graph also at \(P\). Its image is locally the graph of the two normal functions over the parameter-thickened surface, so is a flat embedded Hilbert deformation. Every tangent vector \(v\sigma\) occurs on such a formal arc because \(H^0(N)=H^0(A)\). In a minimal power-series presentation of the completed Hilbert local ring a nonzero defining relation would have a first homogeneous part vanishing on all of the complex tangent space. This is impossible. Consequently the Hilbert scheme is smooth at \([S]\) of dimension \(2+n/2\). Cut an integral curve from its positive-dimensional component through this smooth point and restrict the universal family. Smoothness and geometric integrality of the fibers hold on an open neighborhood of that point by proper flatness, and distinct Hilbert points give distinct embedded surfaces. This passage uses compatible regular maps, not merely a finite free or regular lift. [I15 §5](round015.md) · [I17 §4](round017.md)

The first local type beyond this higher-order conclusion already occurs in colength five. In \(R=\mathbb C[[x,y]]\) take

\[
 I=(F,G)=(xy,x^2-y^3),\qquad b=y^3.
\]

The quotient basis is \(1,x,y,y^2,y^3\): the two relations kill \(xy\), identify \(x^2=y^3\), and imply \(y^4=0\); the displayed normal forms are independent, for instance by the monic Gröbner reductions \(x^2-y^3,xy,y^4\). Thus \(b\) is a nonzero socle representative. The exact identity \(b^2+Gb=F^2y\) implies \(b^q\in I^{q-1}\) for **every** \(q\) by induction. Conversely the all-power necessary condition forces the residue into this socle, by restriction first to \(x=0\) (giving \(y\)-order at least three) and then to \(y=0\) (giving \(x\)-order at least two). Arbitrary representative changes in \(I\) preserve the conditions when all smaller powers hold by binomial expansion. I17 excludes this type at a quadratic first failure. Whether the socle supports an actual compatible punctured higher first failure with arbitrary fixed regular lower data is the next concrete type gate. The identity supplies no such actual charts. In the independent unrestricted projective branches the tenth-free/degree-eleven bridge for arbitrary lci quadratic data, the eighteenth-free/degree-nineteen bridge for entirely curvilinear quadratic data of unbounded lengths, and the possible algebraic normalization/conductor configurations with general lci \(P\) remain separate.

## 9. Exact evidence and scope

The [new symbolic checker](round020-secondary-check.py) uses exact polynomial arithmetic to derive all seven sheared residues, expand the full reciprocal through the third correction, extract both raw mixed terms and all three differentiated coefficients, check the cubic in both orientations, and specialize the sextic terminal and order indices. Its [exact stdout](round020-certificate.txt) is reproduced by running Python on that file with SymPy. The proof of the primary and secondary weight bounds, the finite projective construction, and the global Hilbert implication are mathematical arguments rather than finite sampling.

| Item | Bytes | SHA-256 |
|---|---:|---|
| New checker | 5261 | 08f3335ef667f47e520372dc895afd8ab564d2bca14434f5e488470fc9d15462 |
| New certificate | 689 | 6767b8fd34968c7e25a70a9d69d771f373375a2c125861f7243d41a1d581f1b1 |
| Replayed I19 checker | 8448 | df8b9ec455f01141ad7afe23812b96d0b8e1e1309d2b17747d0a8e12cc865d3f |
| Replayed I19 stdout | 708 | ebebee9c32b13fc6eee454b09674f5d30f7d07ac8c3b69fa6d23e70e3d6fed78 |
| I19 manuscript | 47077 | a8283e7c5079d0413d0377070a9824999cad073bdd912d74af0f77ac7a400ed0 |
| Actual round020 dispatch | 5377 | d7b00256e73158ab6253a49b3ebb7c98b6be09db4da02b7e04e10187ea0420f7 |
| Protected incoming journal | 66477 | 590fddebe5810f8eaf6921abc531a07477bbcb6940c153f522d5f7c70b9d411b |

The I18 cubic checker was also replayed. The original mission, definitions, formulation and obstacle-only packet have SHA-256 respectively f1aa7ca43bcff65f02bd5f0e99c78278f6b5720cbec4d56e9c182e51444da16c, 3728e0bb32149dcf7022275a00ff2606f238c2dd5c84a79def5e596ae3a7b299, e2c46e5b098ade7c41f9c25a73c75556ec57fd634d7da86f4e39354071a53953 and 4154d955f2d9199181ab9b47af71d64bfbf1d8da17101a56a5587d0a28c6eb16. The local theorems concern a specified formal analytic puncture. The Hilbert conclusion concerns the stated smooth projective K3 configuration. The parent mission still needs actual ordinary domains for both numerical cones, well-defined group actions and formulation bridges in full generality, and unmarked minimal-model and contraction finiteness over an arbitrary base.

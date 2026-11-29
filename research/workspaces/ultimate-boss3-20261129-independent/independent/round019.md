# Round 019 · Quartic and quintic charges on the square-square puncture

The full absolute and relative Morrison–Kawamata A+B+C mission remains **OPEN**. The results below are independent author candidates for fresh review.

**Quartic theorem.** Over \(R=\mathbb C[[z,w]]\), fix any regular third-order mapped jet with first normal derivative \((z^2,w^2)\). A punctured pair of embedded charts extending it with a nonzero degree-four determinant residue in \(R/(z^2,w^2)\) cannot extend through actual order **26**. This includes arbitrary lower jets, representatives of the residue and subsequent common coefficients. On the translated critical stratum specified in §3, a moving center is incompatible by order **12**. The stationary stratum is incompatible by order **13**, and an actual pair there reaches order 12. The least unrestricted quartic bound consequently lies between 13 and 26 inclusive.

**Quintic theorem.** With a regular fourth-order jet fixed instead and all its coefficients allowed, a nonzero degree-five residue on the same puncture is excluded by actual order \(120(3492^{12}+1)\). Section 7 also gives an independent terminating polynomial-ideal argument for uniform finiteness. This assertion also covers a translated center whose velocity is nonzero.

**Higher orders.** Write \(r=k-1\) and \(s=\lfloor (k-2)/2\rfloor\). For every \(k\ge4\) the same finite exclusion holds if the specified lower derivative coefficients satisfy
\[
 s\,{\rm ord}_{(z,w)} F_i+i\ \ge 2s,\qquad
 s\,{\rm ord}_{(z,w)} G_i+i\ \ge 2s
 \quad(1\le i<r),                                                        \tag{1}
\]
where \(F_i,G_i\) multiply \(t^i\) in the normal derivatives in §1. The order of zero is \(+\infty\). At even \(k\) the explicit bound is \(10k-14\). In a stationary balanced even-order jet as specified in §5 its bound \(4k-3\) is sharp. At odd \(k\) there are genuine linear forms in the balanced derivatives and in the available regular numerator. They are included in the proof and in the finite parameter space. At \(k=4,5\) the only condition imposed by (1) is vanishing of the two constant quadratic normal coefficients. Its complement at both orders is excluded in §3. For \(k\ge6\) earlier nonzero lower coefficients can violate (1), and no unqualified all-\(k\) theorem is asserted.

## 1. The actual overlap and its regular freedom

Choose formal ambient coordinates \((z,w,x,y)\) with central smooth surface \(x=y=0\). A change of generators of its specified normal zero of exact complete analytic type \((z^2,w^2)\) is an invertible matrix over \(R\), realized on the ambient normal coordinates. Write \(f=z^2,\ g=w^2,\ I=(f,g)\). Take the ambient surface coordinates \(z,w\) as the source base on each chart by formal inversion of their central map. Thus their original variation in the mapped jet is retained. For the local regular trial through order \(k\) write \(x=a(t),y=d(t)\), with \(a'(t)=F=f+\sum F_i t^i,\ d'(t)=G=g+\sum G_i t^i\). The coefficients through degree \(k-1\) of \(a,d\) are the specified data. We may set trial terms beyond degree \(k\) equal to zero. The embedded charts through an actual order \(M\), normalized in opposite ambient coordinates, then have precisely the form
\[
 (a(t),d(t)+H_f(t)/F(t)),\qquad
 (a(v)-H_g(v)/G(v),d(v)),\qquad H_f\in t^k R_z[[t]],\
 H_g\in t^k R_w[[t]]                                                   \tag{2}
\]
modulo parameter degree \(M+1\). All inverses here are taken where their constant terms are units. An actual order means equality of these embedded images through that order. The transition has first derivative one and fixes their common ambient base. The common coefficient in order \(k\) is \(b\in R_z\cap R_w=R\). Its class modulo \(I\) is the determinant residue. Changing just the degree-\(k\) trial changes \(b\) by \(fR+gR\).

The exact reverse transition follows from solving \(a(t)=a(v)-H_g(v)/G(v)\) and evaluating \(F(t)(d(v)-d(t))\). The resulting identity is
\[
 {\cal S}(H_g)=\sum_{\ell\ge1}\frac{F}{\ell!}
 (F^{-1}\partial_t)^{\ell-1}
       \left(\frac{H_g^\ell}{G^{\ell-1}F}\right)=H_f.                    \tag{3}
\]
For instance let \(u=a(v),\,x=a(t),\,P=d\circ a^{-1},\,Q=(H_g/G)\circ a^{-1}\). The equation is \(u=x+Q(u)\). In \(P(u)-P(x)\), insertion of an auxiliary scalar multiplying \(Q\) gives the coefficient \(\partial_x^{\ell-1}(P'(x)Q(x)^\ell)/\ell!\). This formal inversion identity follows by changing variables \(x=u-\epsilon Q(u)\) in the one-variable formal residue against a Laurent test monomial and integrating by parts. Since \(P'=G/F\), it gives (3). A summand starts in ordinary degree \(\ell r+1\), so each finite coefficient uses only the available earlier data. [Formal inversion and its residue proof](https://arxiv.org/abs/1609.05988)

The nonlinear part of (3) in a given degree is determined by the previous degrees. Laurent terms with nonnegative \(w\)-exponent can be put on the \(z\)-chart. The negative \(w\)-exponents with nonnegative \(z\)-exponent must be canceled by the reverse chart. Both exponents negative represent the obstruction in \(R_{zw}/(R_z+R_w)\). Fix this splitting at each soluble degree. The remaining reverse-chart freedom is a single arbitrary common \(Q_j\in R\) in ordinary degree \(j\). In fact it is the part of the actual reverse coefficient with both exponents nonnegative. This exhausts the freedom even for formal coefficients with infinitely many regular monomials. Each Laurent series in question has bounded coordinate pole orders, and the split preserves every weight depending only on ordinary monomial exponents.

We detail the moment used to constrain these \(Q_j\). For \(h\ge0\) integrate (3) against \((a(T)-a(t))^h\,dt\) from \(0\) to \(T\). Write \(da=F\,dt\) and integrate by parts in \(a(t)\). Every \(\ell\le h+1\) gives a single \(w\)-chart integral with integrand proportional to \((a(T)-a(t))^{h-\ell+1}H_g^\ell/G^{\ell-1}\). The zero endpoints vanish by the order of \(H_g\). At \(\ell=h+2\) the upper endpoint is
\[
       \frac{h!}{(h+2)!}\frac{H_g(T)^{h+2}}{F(T)G(T)^{h+1}}.             \tag{4}
\]
The integral of \(H_f\) is on the \(z\)-chart. Equality through actual order \(M\) implies integrated equality through \(T^{M+h+1}\). Shear the first normal coordinate to \(x+\eta y\) for a constant \(\eta\) and leave the second fixed. The new first trial is \(a+\eta d\) and the reverse \(H_g\) is unchanged. On \(D(f+\eta g)\), inversion where the original charts cover that open gives the new first chart and uniqueness glues it. The shear is therefore valid for a local punctured pair.

For any integer \(q\ge2\), at ordinary degree \(M_q=qr+1\) take \(h=q-2\) in (4). Terms \(\ell>q\) arrive too late, and \(T^{qk}\) in (4) gives \(b^q/((f+\eta g)g^{q-1})\). The simple-fraction kernel for a regular sequence \((u,v)\) is \((u,v)\), by the colon identity for powers of a regular sequence. Intersecting \((f+\eta g,g^{q-1})\) over all \(\eta\) yields \(I^{q-1}\). Indeed the associated graded of a regular sequence is \((R/I)[X,Y]\). An element of initial degree \(<q-1\) in this intersection would be divisible by every \(X+\eta Y\), by reducing the expression modulo the indicated graded degree. Evaluation at \(X=-\eta Y\) and Vandermonde inversion kill every coefficient, even over \(R/I\). Thus \(b^q\in I^{q-1}\) at every such actual order. In particular \(b^3\in I^2\subset(z,w)^4\) forces \({\rm ord}\,b\ge2\). A nonzero residue must be \(\mu zw\bmod I\), \(\mu\ne0\). Only the new regular trial is modified so that
\[
                             b=\mu zw                                      \tag{5}
\]
exactly. The \(Q_j\) and all induced terms in (2) are subsequently those of this trial. In particular \(v=t+\mu t^k/(zw)+O(t^{k+1})\).

## 2. Positive-weight moments and the first lower coefficients

For a positive integer or half-integer \(h_0\) give \(z,w\) weight \(h_0\), \(t\) weight one. Clear halves in the scaling parameter if necessary. Divide the rescaled \(a,d\) by weight \(2h_0+1\) and the \(H\)'s by \(4h_0+1\). The normalized \(F,G\) have weight-zero terms \(F_0,G_0\) if all their terms have weight at least \(2h_0\). Their inverses as power series in \(t\) have nonnegative scaling orders on the overlap. The contribution (5) to each normalized \(H\) has excess
\[
                              \delta=r-2h_0.
\]
Suppose \(\delta>0\) and every regular \(Q_j t^j\) has weight at least \(2h_0+k\). Then the leading complete numerator in each chart has excess \(\delta\) and is
\[
 H_* = T^k P(z,w,T),\qquad
 P=\mu zw+\ell(z,w)T^{h_0}+c_0T^{2h_0}.                                 \tag{6}
\]
The linear form slot occurs only at integral \(h_0\). The formula includes zero slots. To verify it induct on ordinary degree in (3), which has the same displayed formula for the normalized inputs. Every nonlinear summand has excess at least \(2\delta\). Splitting Laurent terms preserves the lower bound, so only the indicated regular coefficients contribute at excess \(\delta\). For a finite calculation every \(Q_j\) condition in this argument concerns only \(j\le M\).

Use (4) with \(h=3\) on the shear and select the scaling coefficient of excess \(5\delta\) in the normalized identity. Summands through \(\ell=4\) are in one chart, including all their higher input coefficients. Summands \(\ell\ge6\) have excess at least \(6\delta\). Thus
\[
 \left[\frac{T^{5k}P^5}{(F_0+\eta G_0)G_0^4}\right]=0
        \pmod {T^{5k+\lfloor10h_0\rfloor+1}}
 \quad\text{if }M+4\ge 5k+\lfloor10h_0\rfloor .                          \tag{7}
\]
There is no substitution \(T=1\) into an infinite power series here. In the ring \(\mathbb C[[z,w,T]]/(T^{5k+\lfloor10h_0\rfloor+1})\), the moving denominators define the same localizations as \(f+\eta g,g\), since \(T\) is nilpotent. The pair \(F_0+\eta G_0,G_0^4\) is a regular sequence there, since with the power of \(T\) it is a system of parameters in a regular ring. The simple-fraction kernel gives membership in its ideal modulo this power. The variable \(T\) is regular modulo the first two generators in the untruncated ring, so cancel \(T^{5k}\). Taking the homogeneous part of weight \(10h_0\) gives the polynomial membership \(P^5\in(F_0+\eta G_0,G_0^4)\). The discarded power of \(T\) has larger weight. Only now dehomogenize at \(T=1\) and use the regular-sequence Vandermonde argument above. Calling the three dehomogenized polynomials \(P_1,F_d,G_d\) gives
\[
                              P_1^5\in(F_d,G_d)^4.                          \tag{8}
\]

In the situation here \(F_d=z^2+\text{linear}+\text{constant}\) and \(G_d=w^2+\text{linear}+\text{constant}\). Their leading monomials in a degree order are relatively prime, so their residues \(1,z,w,zw\) form a vector-space basis of their quotient by the Gröbner criterion. In particular its length is four and the residue of \(P_1\) is nonzero. In a curvilinear factor of length \(D\le4\) the completed ideal has the form \((u,v^D)\) in smooth coordinates. A nonzero residue gives order \(j\le D-1\) after setting \(u=0\), whereas (8) gives \(5j\ge4D\). Hence a noncurvilinear factor occurs. Both conic gradients must vanish at its support, since one nonzero gradient would give a regular local parameter in the ideal, making that factor curvilinear. Solving the two gradient pairs and the two value equations gives exactly
\[
    F_0=(z+pT^{h_0})^2,\quad G_0=(w+qT^{h_0})^2,\quad
    P=\mu(z+pT^{h_0})(w+qT^{h_0}).                                      \tag{9}
\]
Here \(p=q=0\) if \(h_0\) is nonintegral. For example
\(F_d=z^2+a z+b w+c\) has \(b=0,c=a^2/4,p=a/2\).
The ideal fourth power has ordinary order at least eight at the translated point, forcing \(P_1\) to vanish to order at least two there. This fixes both remaining slots in \(P_1\) and proves the last equality of (9). The translated product in (9) satisfies (8), because its fifth power is a scalar multiple of itself times \(F_d^2G_d^2\) after dehomogenization.

We explain why the hypothesis on the \(Q_j\) used for (6) does not impose an extra regularity assumption. Under (1) all lower normalized derivatives have nonnegative weight at every \(0<h_0\le s\), and only \(z^2,w^2\) survive when \(h_0<s\). For a monomial of ordinary surface degree \(d\) in a \(Q_j,\ j>k\), the only possible crossing with the weight of (5) has
\[
      d=0\text{ or }1,\qquad h_0=(j-k)/(2-d).
\]
There are finitely many possible crossings up to \(s\). At the earliest crossing strictly below \(s\), every \(Q_j t^j\) has weight at least the threshold. Formulas (6)–(8) apply. There \(F_d=z^2,G_d=w^2\), so (9) forces all the tied constant or linear terms to vanish, contradicting a genuine crossing. Therefore there is none. At \(h_0=s\) all terms again have weight at least the threshold, and (9) gives precisely the possible first moving terms. This proof includes arbitrary earlier common choices and every one-chart correction from (3). It needs only \(M+4\ge5k+10s\).

## 3. The exact quartic critical data and the complementary constants

When \(k=4\), \(s=1,\delta=1\), (1) means that the quadratic normal vector vanishes at the puncture. With the quadratic linear forms and cubic constants of the *actual regular trial* retained, the leading derivatives are
\[
 F_0=z^2+(a z+b w)t+c t^2,\qquad G_0=w^2+(d z+e w)t+h t^2.
\]
Equation (9) says \(b=d=0,\ c=a^2/4,\ h=e^2/4\), with \(p=a/2,\ q=e/2\). It also fixes the two next common terms in the leading numerator to give \(\mu t^4(z+pt)(w+qt)\). There is also a lower-weight scalar to account for explicitly. At \(h_0=1/2\) the numerator has leading form \(T^k(\mu zw+\kappa T)\), with \(\kappa=Q_{k+1}(0)\). At scaling excess \(2\delta\), the square endpoint (4) has, after removing \(T^{2k}\), its mixed coefficient of \(T\) equal to \(2\mu\kappa/(zw)\). Indeed the linear denominator terms from \(z^2+\alpha T,w^2+\gamma T\) contribute only on single charts. Hence actual order \(2k\) already forces \(\kappa=0\). At \(k=4\) the translated stratum includes this vanishing, the degree-one part of \(Q_5\), and the constant of \(Q_6\) prescribed by (9). Equation (7) supplies the full reduction at \(M=26\). These statements rederive the critical-conic gate of I18. The proofs of §§4–5 work directly from these data if they are given and use fewer orders.

For \(k=4\) or \(5\), suppose a constant term of the quadratic normal vector is nonzero. Take \(h_0=1/2\). All derivative terms have weight at least one and the two leading derivatives are \(z^2+\alpha t,w^2+\gamma t\). Every \(Q_j,\ j>k\) automatically satisfies the weight threshold, since the earliest scalar tie is \(j=k+1\). With \(M+4\ge5k+5\), (9) would force \(\alpha=\gamma=0\), a contradiction. Thus (1) can be removed at both orders. I18 obtains smaller separate indices on the constant-curvature strata.

## 4. A moving center in the actual two charts

Let \(h_0=s\), \(Z=z+pT^s,\ W=w+qT^s\), and \(L=\mu T^k\). In these symbols \(F_0=Z^2,\ G_0=W^2,\ H_*=LZW\). These are coordinates on the truncated coefficient ring for a Laurent calculation. The derivative in (3) continues to be taken at fixed original \(z,w\), so it becomes
\[
 D=\partial_T+p s T^{s-1}\partial_Z+q s T^{s-1}\partial_W .
                                                                         \tag{10}
\]
Write \(v_0=psT^{s-1},\,u_0=qsT^{s-1}\). At finite power of \(T\), translation identifies each original localization with its translated localization, since \(T\) is nilpotent. Thus mixed negative \(Z,W\) exponents still test actual chart compatibility, coefficientwise modulo the same \(T\)-power. No translation of the fixed lower mapped jet has taken place.

First let \(k=2s+2\), so \(\delta=1\). Write \(H_1=LZW\) for the coefficient of scaling degree one. The degree-two difference in (3) is
\[
              \tfrac12 D(H_1^2/(F_0G_0))=\tfrac12D(L^2).
\]
It is regular on both charts. Hence the degree-two reverse coefficient \(C\) is regular on both charts, including all its \(T\)-coefficients. Homogeneity makes it a polynomial in \(z,w,T\) of weight \(4s+3\) to the available truncation. Write \(F_1,G_1\) for the next homogeneous *scaling* parts of the derivatives in this section, as distinct from the original parameter coefficients in (1). The complete nonlinear difference at scaling degree three is
\[
 D\left(\frac{LC}{ZW}-\frac{L^2}{2}
             \left(\frac{F_1}{Z^2}+\frac{G_1}{W^2}\right)\right)
 +\frac16D\left(Z^{-2}D(L^3 Z/W)\right).                                \tag{11}
\]
The first derivative has only one-chart terms or mixed poles of total transverse order at most three. In the last term assign transverse degrees \(1,1,0\) to \(Z,W,T\). Its entire transverse degree \(-4\) component is
\[
              \frac{L^3}{3}
                 \left(-\frac{v_0^2}{Z^3W}+\frac{u_0^2}{ZW^3}\right).   \tag{12}
\]
Indeed the first derivative of \(Z/W\) at that degree is \(v_0/W-u_0 Z/W^2\). After multiplication by \(Z^{-2}\), a second transverse derivative cancels the two \(v_0u_0/(Z^2W^2)\) terms. Derivatives of \(L,v_0,u_0\) have smaller pole order. A new chart numerator at this weight is in a single chart and cannot alter either mixed coefficient. Expression (12) occurs at \(T^{3k+2s-2}\). Thus if \(p\) or \(q\) is nonzero the actual equality already fails by degree \(4k-4\) on this translated stratum. For \(k=4\) the index is twelve.

Now let \(k=2s+3\), so \(\delta=2\). The leading coefficient is \(H_2=LZW\), the scaling degree-three coefficient \(C\) is common, and the degree-four difference is again \(D(L^2)/2\). In particular the reverse-chart scaling degree-four coefficient \(E\) is regular. There are new earlier coefficients to check before selecting degree six of (3). In the square moment \(h=0\) at scaling degree five, (4) yields, up to a nonzero constant,
\[
                 2LC/(ZW)-L^2(F_1/Z^2+G_1/W^2).
\]
Higher summands start in degree six. Hence \(C(0,0,T)=0\) in translated coordinates. In the cube moment \(h=1\), scaling degree seven gives
\[
                3L^2C/W^2-L^3 F_1/(ZW)-2L^3 ZG_1/W^3 .
\]
Higher summands start in degree eight. This yields \(F_1(0,0,T)=0\). Interchanging the two target coordinates exchanges \(F_1,G_1\), and the reverse numerator becomes the negative of the old forward one. At weights two and three both numerators were common, so the same calculation gives \(G_1(0,0,T)=0\). Homogeneity gives \(C(0,0,T)\) degree \(4s+4\), and the two derivative evaluations degree \(2s+1\). The largest necessary powers for the integrated tests are \(k+4s+4\) and \(3k+2s+1\), respectively. Actual order \(10k\) more than covers both.

At scaling degree six, the quadratic inverse term is \(D/2\) applied to
\[
 \frac{C^2+2H_2E}{Z^2W^2}
 -\frac{2H_2 C}{Z^2W^2}\left(\frac{F_1}{Z^2}+\frac{G_1}{W^2}\right)
 +L^2\left(\frac{F_1^2}{Z^4}+\frac{G_1^2}{W^4}
       +\frac{F_1G_1}{Z^2W^2}-\frac{F_2}{Z^2}-\frac{G_2}{W^2}\right).
\]
Here \(F_2,G_2\) are regular scaling parts. In the translated variables \(C,F_1,G_1\in(Z,W)\), \(H_2\in(Z,W)^2\) and \(E\) is regular. Each summand has total transverse degree at least \(-2\), hence its derivative at least \(-3\). The cubic inverse term gives exactly (12). All higher inverse terms have scaling degree at least eight. This again excludes a genuinely moving center after the preceding tests. Each calculation takes place in the coefficient ring truncated at the stated power of \(T\).

## 5. The balanced even calculation and its sharp stationary index

Suppose that (9) at slope \(s\) is stationary, \(p=q=0\). A derivative monomial of surface degree \(d<2\) can first tie its leading square only at \(i/(2-d)\), a half-integer or an integer. The same discreteness was proved in §2 for the \(Q_j\). All terms tied at \(s\) except \(f,g,\mu zw\) have now vanished. At even \(k=2s+2\) the next possible slope is the balance \(r/2=s+1/2\). There are no intervening slopes. Consequently at the integer weights
\[
       {\rm wt}(z,w)=r,\quad {\rm wt}(t)=2,\quad
       {\rm wt}(x,y)=2r+2,\quad {\rm wt}(H)=4r+2                         \tag{13}
\]
the normalized derivatives and every regular common input have nonnegative excess. At balance a nonlinear summand need no longer have positive excess. Induction on parameter degree in (3), with the fixed monomial split, still proves nonnegative excess, so taking its zero part gives an actual homogeneous pair through the same finite order. The weight-zero shadow retains *all* its eligible terms. Since \(r\) is odd it has
\[
 F=z^2+\alpha t^r,\quad G=w^2+\gamma t^r,\qquad
 H_g=t\sum_{n\ge1} h_n(z,w)U^n,\quad U=\mu t^r.                          \tag{14}
\]
Put \(A=\alpha/\mu,\ B=\gamma/\mu\) so \(F=z^2+A U,\ G=w^2+B U\). Homogeneity forces parameter indices \(1+rn\) and \(\deg_{z,w}h_n=4-2n\). For the reverse chart \(h_1=zw\) and \(h_2=c\) is an arbitrary scalar. The only additional regular inputs with nonnegative ordinary surface degree were those two. At later orders the splitting is forced if it exists. The notation \(U=\mu t^r\) absorbs scalar factors in the homogeneous computation while leaving the actual lower parametrization fixed.

Set \(w=1\) solely to list these homogeneous Laurent coefficients. A term \(z^j\) at index \(n\) stands for \(z^jw^{4-2n-j}\), so the forbidden range is \(4-2n<j<0\). Let \(V_n\) be the coefficient of \(tU^n\) in the nonlinear part \({\cal S}(H_g)-H_g\), with the earlier choices already specified. Directly from (3),
\[
\begin{aligned}
 V_2 &= r+1,\\
 V_3 &=\frac{3r+2}{2}\left[-A z^{-2}+
                    (r+2c+1)z^{-1}-B\right].
\end{aligned}                                                            \tag{15}
\]
The forbidden \(z^{-1}\) forces \(c=-(r+1)/2\). Then the constant monomial on this dehomogenized chart represents \(w^{-2}\) and forces \(h_3=(3r+2)B/2\) at \(w=1\). The other monomial represents \(z^{-2}\) and stays on the forward chart. With this forced reverse term one obtains
\[
\begin{aligned}
 V_4={}&(2r+1)A^2 z^{-4}
 -\frac{(2r+1)(4r+3)}3A z^{-3}\\
 &+\frac{(2r+1)(12AB-5r^2-8r-3)}{12}z^{-2}
 +\frac{(2r+1)(4r+3)}3B z^{-1}
 +(2r+1)B^2.                                                             \tag{16}
\end{aligned}
\]
Here is an exact recurrence for (15)–(16). For each \(2\le\ell\le n\) form \(P=(\sum h_jU^j)^\ell(1+B U)^{1-\ell}/(z^2+A U)\) through \(U^n\). For \(i=0,\ldots,\ell-2\) replace \(P\) by
\((z^2+A U)^{-1}(\ell-i+rU\partial_U)P\).
Take the \(U^n\) coefficient of \((z^2+A U)P/\ell!\) and sum in \(\ell\). The operator follows from differentiating \(t^{\ell-i}P(t^r\mu)\), so the calculation includes all derivative factors of the two curved coordinates. The symbolic checker expands this recurrence with indeterminate \(r,A,B,c\). A separate direct solution of \(a(v)-H_g(v)/G(v)=a(t)\) checks selected specializations independently.

The three forbidden coefficients of (16) first force \(A=B=0\) from the outer two and then would give \(5r^2+8r+3=(r+1)(5r+3)=0\). This is impossible for the integer \(r\ge3\). The obstruction is at ordinary order \(4r+1=4k-3\). For \(k=4\) the forbidden coefficients are \(-35A,\ 7(AB-6),\ 35B\). In this case \(M=26\) pays every antecedent in §2, and exceeds both twelve and thirteen. The even uniform bound \(5k+10s-4=10k-14\) similarly pays the reduction, (12), (15) and (16), as well as the socle test of §1.

For sharpness on the already stationary stratum take the flat trial \(a=z^2t,d=w^2t,\ \mu=1\) and the reverse numerator \(H_g(v)=zw\,v^{r+1}-(r+1)v^{2r+1}/2\). Then
\[
 t=v\left(1-\frac{v^r}{zw}
                +\frac{r+1}{2}\left(\frac{v^r}{zw}\right)^2\right).
\]
Writing \(v=t(1+\sum d_n(t^r/(zw))^n)\), scalar inversion gives
\(d_1=1,d_2=(r+1)/2,d_3=0,d_4=-(2r+1)(r+1)(5r+3)/12\).
For example each \(d_n\) is the coefficient of \(u^n\) in
\((1-u+(r+1)u^2/2)^{-(1+rn)}/(1+rn)\). The forward numerator \(fg(v-t)\) is regular through degree \(4r\). Its first forbidden monomial is \(d_4/(z^2w^2)\) at degree \(4r+1\). Both actual embedded charts have nonzero residue. At \(r=3\) they reach order twelve. This is an example on a formal puncture, with no assertion that this particular pair comes from a projective K3 configuration.

The graded curve in the even calculation can also be identified. On the punctured base the weights are \((r,r,2)\). The stabilizer of a nonzero base vector is \(\boldsymbol\mu_r\), acting by weight two on \(t\). Its invariant transverse parameter is \(u=t^r\). Dehomogenizing on \(z\ne0\) and \(w\ne0\) gives \(u/z^2,u/w^2\), so the quotient zero section \(C=\mathbb P^1\) has normal \(\mathcal O_C(2)\). The invariant ambient functions \(x^r,y^r\) have ordinary base degree \(2r+2\), with first derivative \(f^r,g^r\) and no common zero. The first nonlinear transition is \(u'=u+r\mu u^2/(zw)+O(u^3)\). Thus the quartic quotient has self-intersection two, and its functions have degree eight. The contradiction in (16) is an overlap calculation on these actual weights.

## 6. The balanced odd curve keeps the linear lower coefficients

For \(k=2s+3\), after (9) at \(s\) is stationary, the next possible crossing is \(h_0=s+1/2\). It still has \(\delta=1\). Every derivative and every \(Q_j\) satisfies the weight threshold there, since none can have crossed strictly between the two consecutive half-integers. If tied, the derivative corrections can only be constants multiplying \(T^{2s+1}\), and the only possible new input in (6) is the constant slot. Applying (7)–(9) at this half-integer forces all three coefficients to vanish. The bound \(10k\) suffices also here. Now put \(e=(k-1)/2=s+1\). At balance the integral weights are
\[
 {\rm wt}(z,w)=e,\quad {\rm wt}(t)=1,\quad
 {\rm wt}(x,y)=2e+1=k,\quad {\rm wt}(H)=4e+1 .
\]
There was no intervening crossing. The same nonnegative-excess induction of §5 yields a compatible homogeneous jet of the same actual order. Its complete derivatives have the forms
\[
 F=z^2+L_f(z,w)t^e+A_0 t^{2e},\qquad
 G=w^2+L_g(z,w)t^e+B_0 t^{2e}.
\]
Here both \(L_f,L_g\) are unrestricted linear forms. Besides \(\mu zw\,t^{2e+1}\), the regular input may have another unrestricted linear form at \(t^{3e+1}\) and a scalar at \(t^{4e+1}\). The higher one-chart parts, including any at these degrees, are obtained by (3). Setting these linear inputs to zero would discard allowed curved jets.

Weights imply the source parameter and both normal functions have only indices \(1\bmod e\). The stabilizer \(\boldsymbol\mu_e\) acts with weight one on the parameter. Take \(u=t^e\) in the quotient of the two charts over \(C=\mathbb P^1\). Its two coordinates are \(u/z,u/w\), so the normal is \(\mathcal O_C(1)\). The two functions \(\mathsf X=x^e,\mathsf Y=y^e\) are sections of the pullback of \(\mathcal O_C(k)\). Their normal derivatives \(f^e,g^e\) never vanish simultaneously on \(C\). Consequently the quotient jet is an embedded graph over one of the two line-bundle fiber coordinates at every point. An actual original degree \(M\) supplies quotient degree \(\lfloor M/e\rfloor\), by taking invariants modulo \(t^{M+1}\). Its projection to \(C\) is the original graded base projection, and its transition through degree three is
\[
                 u'=u+\frac{e\mu}{zw}u^3+O(u^4).                        \tag{17}
\]
In particular the quadratic term vanishes despite the retained linear slots in the ambient lower coefficients.

A section of the pullback of \(\mathcal O_C(1)\) with a simple zero along \(C\) cannot exist even on this third neighborhood. Its linear coefficient in the two homogeneous coordinates would be a nonzero common constant \(\lambda_0\). Comparing cubic terms in (17) requires the difference of the two degree-\(-2\) local coefficients to equal \(\lambda_0e\mu/(zw)\). This is a nonzero mixed Laurent class. The conclusion concerns the specified projection, which will be maintained in the algebraic construction.

## 7. An explicit uniform finite odd bound

Here is a degree-\(d\) version of the positive-line argument, with all powers measured first on the quotient curve. Set \(d=k\), \(N=3d(d-1)\), \(b_0=3(d-1)\), and
\[
    L=2b_0^2+2,\quad n_0=2(d+1),\quad
    B_*=\big[b_0(L+1)\big]^{n_0},\quad
    M_{\rm odd}=\max\{10k,\ e\,N(B_*+1)\}.                              \tag{18}
\]
For \(k=5\), \(e=2,N=60,b_0=12,L=290,n_0=12\), giving the actual original order
\[
              120(3492^{12}+1)
              =394522763409335274022887000979223540473528440 .
\]
No optimality is claimed for (18).

Suppose first that an integral algebraic surface \(Y\) in the compactification of
\(\operatorname{Tot}_C(\mathcal O(d)^2)\) has one common generic smooth formal graph through the zero section and a smooth graph factor of this same branch over the completed base of each closed point. Suppose these graphs agree with our third neighborhood. We explain the resulting contradiction. The generic graph gives an inclusion of the algebraic function field of \(Y\) into the fraction field of the graph ring. Its irreducible generic plane curve equation generates the graph kernel on the polynomial ring because a fiber coordinate is nonconstant. Elements of the finite normalization then map into the normal graph ring by integrality. Reduction at the parameter gives a residue-field \(\mathbb C(C)\) point over the generic curve. Its closure in the normalization maps finitely and birationally onto \(C\), hence is isomorphic to \(C\). The local graph factors lift to this same section by their agreed generic branch. At a closed point the completed normalization is the product of the normalizations of the reduced completed factors. Indeed normal local rings upstairs are excellent and their completions are normal. A common nonzerodivisor making the finite normalization birational remains regular after flat completion. This identifies the product with the integral closure of the completed hypersurface. Our graph factor already is a regular surface ring, so the normalization is smooth along the lifted section with the specified formal graph and its first three orders. Resolve away from the section in the projective closure. This gives a smooth projective surface \(Z_0\) containing a rational curve \(C\) with \(C^2=1\) and retaining the projection to \(C\) near it. [Normal completions](https://stacks.math.columbia.edu/tag/0C23) · [Resolution of algebraic surfaces](https://stacks.math.columbia.edu/tag/0BGP)

The Albanese map is constant on the rational curve. A pullback of an ample Albanese divisor is nef and orthogonal to \(C\), so Hodge index with \(C^2>0\) makes it numerically zero. A positive-dimensional Albanese image would give a curve of positive pullback degree. Thus \(H^1(Z_0,\mathcal O)=0\). The two sections of \(\mathcal O_C(C)=\mathcal O_C(1)\) lift, and together with the divisor section define a basepoint-free net \(|C|\). Its map onto \(\mathbb P^2\) has degree one by \(C^2=1\). The preimage of the corresponding line is exactly the divisor \(C\), mapping isomorphically to the line. No contracted curve meets \(C\), by intersection. Properness, finite fibers near the line and normality of \(\mathbb P^2\) give an isomorphism of algebraic neighborhoods. The transported projection is a rational pencil on \(\mathbb P^2\) regular on that line and restricting to degree one. Represent it by coprime forms of the same degree. At a common zero on the line, regularity would make their local base ideal principal, giving a common curve. Hence their restrictions have no common zero. Their degree is therefore one, by restriction. Its pulled-back line bundle on the neighborhood is the hyperplane line bundle. The linear form cutting out \(C\) gives a simple-zero section contradicting (17).

We construct exactly the graph factors required by this argument from one finite jet. Denote the order \(j\) neighborhood by \(C_j\). Filtering sections of the pullback of \(\mathcal O_C(N)\) to \(C_j\) by order along \(C\) bounds their dimension by \(\sum_{i\ge0}h^0(\mathcal O_C(N-i))=\binom{N+2}{2}\). In the graded polynomial ring on base variables of degree one and \(\mathsf X,\mathsf Y\) of degree \(d\), the number of degree \(N\) monomials is
\[
 \sum_{i=0}^{b_0}(i+1)(N-di+1)
 =\binom{N+2}{2}+d(d-1).
\]
Thus some nonzero homogeneous polynomial vanishes on \(C_{N(B_*+1)}\). At the generic graph, orders in a parameter add. Among at most \(N\) irreducible homogeneous factors with repetitions, some factor \(D\) vanishes through \(B_*\). A factor already zero in the truncated graph counts as having order at least the full precision plus one. Successive coefficients show \(D=0\) on the whole \(C_{B_*}\), since each first possible nonzero one is a section on the integral \(C\) and vanishes generically. The factor contains a fiber variable and has fiber degree at most \(b_0\). Its zero set defines an integral surface with projective closure \(Y\). Over \(K=\mathbb C(C)\) its dehomogenized plane equation remains irreducible because localization at one base coordinate is a Laurent polynomial ring over the dehomogenized chart and the factor does not become a base unit over \(K\).

Fix a nonzero tangent section \(\sigma\) of \(\mathcal O_C(1)\). Deform the zero section inside \(C_{B_*}\) over an external parameter with tangent \(\sigma\), keeping the projection. The two graph transitions can be solved successively because the last-coefficient discrepancies are cocycles in \(\mathcal O_C(1)\), whose \(H^1\) vanishes. Composing gives two degree-\(d\) binary forms through order \(B_*\), on which \(D\) vanishes identically to that order. Their tangent is \((f^e\sigma,g^e\sigma)\ne0\). The coefficients of the two forms belong to affine \(n_0\)-space. Choose linear coordinates with the first, \(a\), nonzero on this tangent and use \(a\) as the external parameter. For the remaining coordinates substitute their Taylor polynomials \(p_i(a)\) of degree \(<L\) plus \(a^L v_i\). The binary coefficients of the equation \(D=0\) now generate an ideal \(J\) of degrees at most \(b_0(L+1)\) in \(n_0\) variables \(a,v_i\). The actual truncated curve provides a center \(q_0\) and a solution through \(a^{B_*}\).

Some algebraic component of \(V(J)\) through \(q_0\) has nonconstant \(a\). Otherwise a polynomial \(h\), nonvanishing at \(q_0\) and vanishing on the finitely many components missing \(q_0\), would give \(ha\in\sqrt J\). The affine Noether-exponent bound in \(n_0\) variables gives \((ha)^{B_*}\in J\), contradicting the truncated solution because \(h\) there is a unit. Zero generators may be discarded, and \(J=(0)\) already has the desired component. Intersect a component through \(q_0\) with general hyperplanes through the center until it contains a curve germ with nonconstant \(a\), reducing also the dimension of its intersection with \(a=0\) at each cut. After normalizing and completing a branch, \(a=\xi^h\) for some \(h\ge1\), upon absorbing a unit over \(\mathbb C\). Thus there is an exact formal family of pairs of binary forms on \(D\) agreeing with the original family modulo \(\xi^{hL}\). [Z. Jelonek, affine Noether exponent, Theorem 1.3](https://www.researchgate.net/publication/227251322_On_the_effective_Nullstellensatz)

For completeness the ramification can be removed in the image, over every required base point. Over \(K\) an orientation \(X,Y\) of the fiber coordinates gives \({\rm Res}_Y(D,D_Y)\ne0\) of \(X\)-degree at most \(2b_0^2\) by the Sylvester determinant. Indeed an equation independent of \(Y\) cannot vanish to order \(B_*\) where \(X\) has nonzero linear derivative, and irreducibility and characteristic zero give generic separability. Its polynomial Bézout identity shows that on any nonnegative-valuation Puiseux root \(\psi(X)\), \(v_X(D_Y(X,\psi))\le2b_0^2\). If two different roots agreed to order \(>2b_0^2\), the difference quotient of their \(D\)-values would equal \(D_Y(X,\psi)\) plus terms of strictly larger valuation, although the difference quotient is zero. This estimate persists after any coefficient field extension.

For a point \(p\) with \(\sigma(p)\ne0\) choose a fiber coordinate \(X\) with nonzero derivative there and trivialize over the complete base \(T_p=\widehat{\mathcal O}_{C,p}\). The supplied jet is \(Y=\Phi_p(X)\bmod X^L\). The exact family constructed above has \(X=\xi^h u(\xi)\) with \(u\in T_p[[\xi]]^\times\) and \(Y-\Phi_p(X)\in \xi^{hL}T_p[[\xi]]\). The unit has an \(h\)-th root. Inverting \(\xi u(\xi)^{1/h}\) as parameter gives \(X=\zeta^h\). All conjugates \(\zeta\mapsto\omega\zeta\) give roots of \(D\) with mutual \(X\)-contact at least \(L>2b_0^2\). Consequently \(Y\in T_p[[X]]\) and \(Y-\psi_p(X)\) is a regular graph factor of the completed equation. At the generic point the same construction over \(\overline K\) gives a root with coefficients in \(K\) because its conjugates have the same \(K\)-rational truncated graph and coincide by the same separation. All tangent choices and both orientations give this same generic branch. Inversion between the two orientations preserves contact with the prescribed generic graph since both linear terms are units there. Comparing over \({\rm Frac}(T_p)\) identifies the closed-point selection with that branch. The tangent sections \(z,w\) cover all \(p\) by their nonvanishing loci. This constructs the algebraic surface and the smooth factors used above, proving the actual finite (18). Projectivity was introduced only for the auxiliary graded surface.

There is an independent finiteness argument once the balanced odd symbol has been reached. The two derivative linear forms and their two scalars contribute six parameters. The remaining regular numerator linear form and scalar contribute three. The charge \(\mu\) is invertible and may be retained as a tenth parameter, or normalized by constant rescaling of the homogeneous parameter and both ambient normal functions. At each degree (3) and the fixed Laurent splitting give polynomial conditions on these parameters, with only powers of \(z,w\) occurring as coordinate denominators. If every such condition held at one parameter value, the homogeneous jets would be compatible at all orders. The monomial section count just given, now applied to the whole formal surface, would directly supply a vanishing irreducible factor \(D\). All of its required smooth factors are then the given graphs, so the simple-zero contradiction applies. The weak Nullstellensatz in this finite parameter ring with \(\mu\) inverted says that the ideal of all projected coefficients contains one. One may define the recursive polynomials even past a failed degree by retaining the same reverse-chart projection and recording every mixed coefficient as an equation. A finite subset suffices. Accumulating the polynomial coefficients and testing the unit ideal by Gröbner bases gives a terminating alternate computation for a bound. Formula (18) gives a closed bound in terms of \(k\).

## 8. What follows in the square-zero projective K3 model

Let \(S\subset X\) be a smooth projective complex K3 in a smooth projective fourfold, with \(K_X\simeq\mathcal O_X\) and \([S]^2=0\). Assume \(\operatorname{Pic}(S)=\mathbb ZA\) for an ample Cartier generator \(A\), with \(n=A^2\ge4\), and that the saturated span of the global sections of \(N=N_{S/X}\) is the line \(A\). The determinant of the normal inclusion \(A\hookrightarrow N\) gives quotient \(I_P A^{-1}\) by adjunction. Its zero scheme \(P\) is locally a complete intersection and has length \(n\) by \(c_2(N)[S]=0\). On \(S^\circ=S\setminus P_{\rm red}\) the normal line is an actual embedded direction. At a specified regular \((k-1)\)-jet, the failure of a regular prolongation belongs to
\[
 \beta_k\in H^1(S,I_P A^{-k-1})
              \simeq H^0(P,A^{-k-1}|_P).
\]
Indeed the local differences modulo the derivative have the determinant cokernel \(I_P A^{-k-1}\). The derivative on the surface tangent is the identity, and an inclusion on the normal source line. Triple discrepancies project to zero, and a zero class permits corrections of both local maps and their source identities. The identification uses \(H^0(S,A^{-k-1})=H^1(S,A^{-k-1})=0\). In a local frame the finite component is exactly the residue \(b\) in (2). Since this finite residue restricts to a coboundary on \(S^\circ\), there is an actual free embedded image through order \(k\) there.

We recall why every local order used above is available at every higher first failure \(k\ge3\). The obstruction to extending a specified free \((m-1)\)-image lies in \(H^1(S^\circ,A^{-m-1})\) because the transverse cokernel on \(S^\circ\) is \(A^{-1}\) and the degree \(m\) contributes \(A^{-m}\). The localization sequence and \(H^1(S,A^{-m-1})=0\) inject it into a tuple \(\Psi_m\) of local two-chart classes. Its image in \(H^2(S,A^{-m-1})\) is zero, so by Serre and local duality it annihilates the evaluations of all global sections of \((m+1)A\), with the local components paired jointly. Put \(Q=\lfloor(m-1)/(k-1)\rfloor\). In the integrated difference against the \((Q-1)\)-st power of \(a(T)-a(t)\), the degree \(m+Q\) component is the local class times \(f^{Q-1}\) and the nonzero beta-integral \(m!(Q-1)!/(m+Q)!\), since all earlier differences vanish. All contributing nonlinear indices satisfy \(\ell\le Q\), so the single-chart terms preceding (4) show that this class vanishes. Shearing and polarizing show that \(I_P^{Q-1}\Psi_m=0\) everywhere. In this calculation the shear preserves the determinant orientation and the actual embedded torsor. The local class is computed in either refinement of the same puncture cover.

There are at least \(n+2\) sections of \(I_P(2A)\) by Riemann–Roch and the length. A fixed effective curve would have class at least \(A\), leaving at most \(h^0(A)=2+n/2\) sections after division. Thus two members can be chosen without a common component, with complete-intersection ideal \(J\subset I_P\). The power resolution for \(J^j\), \(j=Q-1\ge1\), has presenting terms \(\mathcal O(-2(j+1)A)^j\) and \(\mathcal O(-2j A)^{j+1}\), given by the consecutive syzygies on the two generators. Since \(m+1\ge Q(k-1)+2>2(j+1)\), positivity gives the vanishing needed to evaluate onto \(\mathcal O/J^j\) with twist \((m+1)A\), hence onto \(\mathcal O/I_P^j\). The entire tuple is therefore zero. For \(j=0\) the annihilation already gives zero. This proves successive free lifts of the specified image on the whole complement at all orders. Its lift as an image is unique once it exists, since \(H^0(S^\circ,A^{-m-1})=0\). These are properties of this K3 numerical configuration.

Consequently at a first regular failure in degree four **or five**, every square-square factor has zero component of \(\beta_k\), with arbitrary other lci local factors and arbitrary jets there. At higher \(k\), the same conclusion holds at each square satisfying (1) in a square-square frame of the chosen lower jet. At any curvilinear factor \((u,v^D)\), the actual free orders give \(b^q\in I^{q-1}\) for all \(q\) by §1. A nonzero residue of \(v\)-order \(j<D\) would require \(qj\ge (q-1)D\) for every \(q\). Thus if every factor is square-square or curvilinear, **any specified regular cubic prolongs regularly through degrees four and five**. With the independent I18 candidate for cubic lifting as an additional input, the same conclusion starts from a specified regular quadratic. These are finite regular lifts. The argument provides neither a compatible regular prolongation at all orders for unrestricted square data nor projective Hilbert motion from a finite regular lift alone.

The first unrestricted square-square case beyond the present calculation is \(k=6\). Condition (1) there requires order at least two in the quadratic coefficient and zero constants in the cubic and quartic coefficients. A quadratic constant is already ruled out by the half-weight conic test. The first remaining early conics can be the moving pair at slope one with \(\delta=3\). At scaling degree nine the quadratic inverse term can contribute, before differentiation, a multiple of \(L^2 F_1^2G_1/(Z^4W^2)\). Even for derivative corrections vanishing at the translated center, transverse linear pieces give degree \(-3\), and the derivative in (10) can reach degree \(-4\). The coupled corrections and their possible further translations must be paid. This identifies a concrete additional gate, without claiming that this individual term survives the full signed sum.

For general lci data the still-unrestricted first free coefficient in the quadratic sequence is ten, which pairs with degree eleven. For entirely curvilinear quadratic data the corresponding general bridge is free eighteen and degree nineteen. The unrestricted normalization/conductor obstruction and the higher Picard-rank normal span remain separate. Nothing here establishes ordinary rational polyhedral domains in the complete absolute or relative numerical spaces, the non-\(\mathbb Q\)-factorial Cartier representation and Stein-factorization bridges, or unmarked model and contraction finiteness in arbitrary dimensions.

## 9. Source and computation receipts

The [checker](round019-quartic-check.py) proves the symbolic coefficient identities (11), (12), (15), (16) and the odd square/cube moment expansions by exact polynomial arithmetic, independently checks the defining inverse at four specializations, and verifies the flat witness and integer counts of (18). Its reproducible [stdout certificate](round019-certificate.txt) records these quantities. From this directory, Python with SymPy reproduces the certificate using \(\texttt{python round019-quartic-check.py}\). It does not substitute a finite run for the geometric argument. The checker has 8,448 bytes, SHA-256 df8b9ec455f01141ad7afe23812b96d0b8e1e1309d2b17747d0a8e12cc865d3f. The certificate has 708 bytes, SHA-256 ebebee9c32b13fc6eee454b09674f5d30f7d07ac8c3b69fa6d23e70e3d6fed78.

The independent I13 moment checker and I18 curved cubic checker were both replayed. The exact independent I18 manuscript has 46,174 bytes, SHA-256 a69dbf53c2a211465fe4512863205608b469a43a1de4bf0bf21b17844cd053bc, and its checker 5,276 bytes, SHA-256 8c8d4dcf823a29b2a7286ad5b9511a80166814798bb24fb0f56565e0f4e271f2. The I13 manuscript SHA-256 is a8ae2e4fb3358beb230609a4793eb799830858b97075bf6cf24cbfbe17c9faed. The 8,049-byte current dispatch has SHA-256 f1908ae64162172136f051069e47845c53d9af73ec912664a233601d604ee4b5. The protected predecessor journal has 61,777 bytes, SHA-256 7bc21cffcda511ada2d4cdc0034419eb5f5b8d7ea388343974faf3e175aec7be.

The original mission, definitions and formulation respectively have SHA-256 f1aa7ca43bcff65f02bd5f0e99c78278f6b5720cbec4d56e9c182e51444da16c, 3728e0bb32149dcf7022275a00ff2606f238c2dd5c84a79def5e596ae3a7b299 and e2c46e5b098ade7c41f9c25a73c75556ec57fd634d7da86f4e39354071a53953. The raw obstacle-only packet has SHA-256 4154d955f2d9199181ab9b47af71d64bfbf1d8da17101a56a5587d0a28c6eb16. The bearing mathematical inputs were the original problem, that packet, the independent line's own manuscripts and the public sources cited above. This is an author submission, with review and publication left to Main.

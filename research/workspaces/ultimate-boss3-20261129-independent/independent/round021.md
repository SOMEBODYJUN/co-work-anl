# Round 021 · The first higher charge on the colength-five node-generator puncture

Independent research manuscript. The all-dimensional absolute and relative Morrison–Kawamata conjectures A, B and C remain open. The local question here concerns actual compatible embedded Artin charts, in the completion of a smooth complex surface in a smooth fourfold, with first normal derivative ideal of analytic type \((xy,x^2-y^3)\).

**Cubic theorem.** For any fixed regular mapped jet of order two, with its entire curved lower coefficient and variable surface base retained, a punctured cubic determinant residue on this analytic type is zero if its actual embedded charts extend through order **21**. There is an actual punctured cubic with a nonzero residue extending through order **10**. Thus the least uniform exclusion index lies in \([11,21]\). The balanced homogeneous problem has sharp index 11. A first regular cubic failure in the projective K3 setting below supplies every required punctured order, even with arbitrary other local complete-intersection factors. The component at this type therefore vanishes. This alone does not give an arbitrary regular quartic.

## Actual charts, the free basis and the moment test

Take \(R=\mathbb C[[x,y]], f=xy,g=x^2-y^3\). An invertible normal frame realizes any given two-generator list of this ideal as \(f,g\), by minimality and Nakayama. Extend the frame change in the ambient normal variables. Taking the two ambient surface coordinates as coordinates on each source is legal by formal inversion of their central restriction. This retains the moving source base. A regular trial \(a(t),d(t)\) agrees with the specified regular map through \(k-1\); put \(F=a',G=d'\). Normalize each chart by its respective first or second ambient normal coordinate. Through actual order \(M\) the two maps on \(D(f),D(g)\) respectively are
\[
 (a(t),d(t)+H_f(t)/F(t)),\qquad
 (a(v)-H_g(v)/G(v),d(v)),\qquad H_f,H_g=O(t^k).
\]
The projected ambient base is the same in the two maps. In the overlap the unique reparametrization gives the entire signed identity
\[
 H_f=H_g+\sum_{\ell\ge2}\frac F{\ell!}
    (F^{-1}\partial_t)^{\ell-1}
    \left(\frac{H_g^\ell}{G^{\ell-1}F}\right).                         \tag{1}
\]
Indeed in the variable \(u=a(t)\), solve \(u'=u+(H_g/G)(a^{-1}(u'))\). The \(\ell\)-th Lagrange term for \(d(a^{-1}(u'))-d(a^{-1}(u))\) is obtained by differentiating \((d\circ a^{-1})'((H_g/G)\circ a^{-1})^\ell\) precisely \(\ell-1\) times in \(u\), divided by \(\ell!\). Equivalently change variables in a one-variable formal residue and integrate by parts. The linear summand is \(H_g\); the nonlinear summands start in ordinary degrees \(\ell(k-1)+1\). Thus no coefficient above the actual order enters a lower equation. Chart normalization is unique; all further choices in the inverse in a fixed degree are the common regular ones. [Gessel, Lagrange Inversion, §§2.1 and 4.1](https://arxiv.org/abs/1609.05988)

The algebra \(R\) is finite free over \(\mathbb C[[f,g]]\) on
\[
                1,\ x,\ y,\ y^2,\ x^2.
\]
Reduction modulo \((f,g)\) gives this basis by \(xy=0,x^2=y^3,y^4=0\) and length \(2+3=5\), computed on the two branches of \(xy=0\). Completeness gives a surjection from the free module on these lifts. The Koszul complex of the regular sequence \(f,g\) has no positive homology, so the first Tor with the residue field vanishes. Reducing the presentation and applying Nakayama to its kernel proves freeness. Consequently a class in \(R_{fg}/(R_f+R_g)\) has a unique expansion in the terms whose exponents of **both** \(f,g\) are negative, on these five basis elements. Each nonlinear difference in (1) fixes the pure \(g\)-pole part of the reverse chart with a minus sign. Its other free part belongs to \(R\). Division and splitting preserve the weight \(w(x)=3,w(y)=2,w(f)=5,w(g)=6\); the finite-free multiplication relations are homogeneous. The same description holds after taking coefficients in a finite \(T\)-jet. This gives the complete chart trace without making either base variable a chart generator.

Here is the finite moment test used below. In (1) multiply by \((a(T)-a(t))^{q-2}\) and integrate in \(t\) from 0 to \(T\), \(q\ge2\). In a nonlinear summand change to \(u=a(t)\), so \(F\,dt=du\). Repeated integration by parts leaves every summand \(\ell<q\) on the \(g\)-chart: after \(\ell-1\) integrations the factor \(du=Fdt\) cancels its one \(F\) denominator. The intervening upper endpoints vanish, and the lower endpoints vanish by \(H_g=O(t^k)\). At \(\ell=q\) the surviving upper endpoint is \((q-2)!/q!\) times \(H_g(T)^q/(F(T)G(T)^{q-1})\). Terms \(\ell>q\) have higher degree in any scaling in which the normalized numerator has strictly positive excess and the normalized derivatives are regular of excess zero. Actual equation through \(t^M\) gives the integrated equation through \(T^{M+q-1}\). The original integral of \(H_f\) is on the \(f\)-chart. The target shear in the normalized ambient coordinates, \((a,d)\mapsto(a+\eta d,d)\), leaves \(H_g\) exactly unchanged. On \(D(f+\eta g)\) the new first normal coordinate uniquely normalizes the glued maps since its central derivative is a unit. The two original opens cover it. This may equally be done after formally rescaling the two ambient coordinates by *different* weights; the normalized chart equations have nonnegative scaling coefficients and central pair \(f,g\). Thus the test is available with \(F+\eta G,G\) for every complex \(\eta\).

In ordinary initial degree \(qk\) this proves \(b^q\in (f,g)^{q-1}\) for \(b=[t^k]H_g\), whenever \(M\ge q(k-1)+1\). To see the ideal test, for a regular sequence \(U,V\) the kernel of the simple fraction with denominator \(UV^{q-1}\) is \((U,V^{q-1})\). This follows by cancellation of regular powers, or the colon identity in the direct limit defining the two-chart group. The associated graded of \(J=(F,G)\) is a polynomial ring over the quotient on the two generator classes. Membership for every shear in \((F+\eta G,G^{q-1})\) puts the numerator in \(J^{q-1}\): a first form of degree \(<q-1\) would be divisible by every \(U+\eta V\), impossible by polynomial evaluation and a Vandermonde system over the coefficient ring. Restricting \(b^4\in(f,g)^3\) to the axes gives order at least two on the \(x\)-axis and three on the \(y\)-axis. The only possible nonzero residue is \(\mu y^3\bmod(f,g)\). Changing just the **new** degree \(k\) of the regular trial changes the initial numerator by an arbitrary \(g a_k-f d_k\) and leaves the lower map fixed. Take \(b=\mu y^3\), \(\mu\ne0\), while retaining the derivatives induced by the change. For the cubic take all trial coefficients above degree three to be zero.

## The first scaled crossing, with a finite ordinary cut

Put \(r=k-1\). Assign \(x,y,t\) respective weights \(3h,2h,1\). Substitute \((\epsilon^{3h}x,\epsilon^{2h}y,\epsilon T)\) and divide \(a,d\) by \(\epsilon^{5h+1},\epsilon^{6h+1}\), the numerators by \(\epsilon^{11h+1}\); use a common denominator for rational \(h\). The normalized charge has excess \(\delta=r-5h\), positive before balance \(h=r/5\). Let \(Q_m\in R\) be the common regular input at ordinary order \(m>k\) in the prescribed free-basis split of (1). A derivative monomial of transverse weight \(d\) in \([t^i]F,[t^i]G\) can first tie at \(i/(5-d),i/(6-d)\), respectively, with positive denominator. An input in \(Q_m\) can first tie at \((m-k)/(6-d)\). Only finitely many slopes before balance occur. At the first such tie all normalized derivatives have nonnegative order. Induction in ordinary degree using (1) and the homogeneous split gives numerator order at least \(\delta\) on both charts. All nonlinear terms start in excess \(2\delta\). Thus the numerator symbol is common, \(T^kP(x,y,T)\), with \(P\) of transverse-plus-\(T\) weight \(6h\) and top term \(\mu y^3\). Denote the two derivative symbols by \(F_0,G_0\).

If \(M+q-1\ge qk+6qh\), the preceding moment implies
\[
           P(x,y,1)^q\in(F_0(x,y,1),G_0(x,y,1))^{q-1}.                 \tag{2}
\]
Indeed first work modulo \(T^l\), \(l=M+q\); the central and moving covers coincide because \(T\) is nilpotent. At scaling order \(q\delta\) the only endpoint involving both charts is exactly the \(q\)-term above. Shear the normalized ambient coordinates before taking the symbol and intersect the endpoint ideals in this truncated ring. The symbols \(F_0,G_0\) lift a central regular sequence, remain regular after truncation, and the preceding associated-graded interpolation yields \(T^{qk}P^q\in (F_0,G_0)^{q-1}+(T^l)\). The quotient by \((F_0,G_0)\) is \(T\)-torsion free: \(T,F_0,G_0\) are a full system of parameters in the regular complete local threefold and can be permuted. The filtration of the powers by their free associated-graded pieces gives the same fact modulo \((F_0,G_0)^{q-1}\). Cancel \(T^{qk}\) there. Since \(l-qk>6qh\) and the ideal of powers is weighted homogeneous (its generators can have different weights), extracting the weight \(6qh\) gives actual homogeneous membership without a \(T\)-cut. Only then specialize \(T=1\). This argument uses the intersection *before* taking homogeneous parts and so does not require \(F_0+\eta G_0\) itself to be homogeneous.

In (2) take \(q=6\). The dehomogenized ideal has length five, and the top form \(\mu y^3\) ensures the residue of \(P\) is nonzero there. For detail, with the \((3,2)\)-degree filtration the initial ideal of the two dehomogenized generators is \((f,g)\). If the top terms in \(UF_0+VG_0\) cancel, coprimeness of \(f,g\) gives a top syzygy proportional to \((g,-f)\). Subtract the corresponding multiple of \((G_0,-F_0)\) and descend in degree. This proves the initial-ideal assertion and the claimed length and nonzero residue. A curvilinear local factor of length \(D\le5\) has ideal \((u,v^D)\) in suitable completed coordinates. A nonzero residue giving \(v\)-order \(j<D\) would require \(6j\ge5D\) after restriction to \(u=0\), impossible. Therefore at least one charged point is noncurvilinear. At that point both generator values and both gradients vanish.

For \(k=3\) the complete list of possible earlier ties, with scalars independent unless forced by (2), is as follows. Each row starts after all earlier candidate ties have been excluded.

| \(h\) | \(F_0\) | \(G_0\) | \(P\) |
|---|---|---|---|
| \(1/6\) | \(xy\) | \(g+dT\) | \(\mu y^3+eT\) |
| \(1/5\) | \(xy+dT\) | \(g\) | \(\mu y^3\) |
| \(1/4\) | \(xy\) | \(g+d yT\) | \(\mu y^3+e yT\) |
| \(1/3\) | \(xy+c yT\) | \(g+d xT+jT^2\) | \(\mu y^3+v xT+wT^2\) |

For these four rows the smaller moment \(q=5\) suffices. Every curvilinear factor appearing in the table has length at most four, so a nonzero residue there is impossible by \(5j\ge4D\). In row one a nonzero constant deformation gives two simple points on one axis and three simple points on the other. In row two a nonzero constant gives the five simple roots of \(x^5+d^3\) on the torus. In row three \(d\ne0\) gives length three at the origin (the two axis intersection orders are two and one) and two other simple points. The zero-deformation cases in these rows have one noncurvilinear point. In row four, translating \(X=x+c\) at \(T=1\) gives \(F_0=XY, G_0=X^2+BX+D-Y^3\). For \(D\ne0\) the axes meet the curve away from their node, with individual multiplicities at most three. For \(D=0,B\ne0\) the node is curvilinear of length four, by the axis orders one and three, and the remaining point is simple. For \(D=B=0\) the sole point is noncurvilinear. This proves the claimed list bound without assuming every factor is reduced.

These rows use *all* monomials of transverse weights \(0,2,3,4,5\) below six. At the first two slopes the only possible noncurvilinear point is the origin, forcing \(d=0\); the value of \(P\) there forces \(e=0\) in the first row. In the third row the vanishing gradient of \(G_0\) forces \(d=0\), and restriction of (2) to \(x=0\) gives \(e=0\). In the fourth row the only point is \((-c,0)\), forcing \(d=2c,j=c^2\). With \(X=x+cT,Y=y\), the two derivatives are \(XY,X^2-Y^3\). Restriction at \(T=1\) to \(Y=0\) makes \(vX+w-vc\) divisible by \(X^2\), so \(v=w=0\). Each initial polynomial identity has now determined the full homogeneous symbol. The largest value of \(5k+30h\) in these four rows is 25. Actual \(M=21\) supplies the entire fifth-moment test.

## The moving cubic center

Write \(f=XY,\ g=X^2-Y^3,\ b=Y^3\). Then \(b^2/(fg)=fY/g-b/f\). At the cubic first crossing of slope \(1/3\), put \(X=x+cT,Y=y,L=\mu T^3\), so differentiation at fixed original ambient base becomes \(D=\partial_T+c\partial_X\). The leading two charts have common numerator \(Lb\). At the next scaling degree, their difference is \(D(L^2b^2/(fg))/2\). Hence, up to a regular summand, the reverse numerator at this degree must equal \(-D(L^2 fY/g)/2\). Its unique part of transverse weight \(-2\), with weights \(3,2\) on \(X,Y\), is \(-cL^2\partial_X(fY/g)/2\).

At the third scaling degree the whole nonlinear difference at transverse weight \(-10\) is \(c^2L^3\Psi\), where

\[
 \Psi=-\tfrac12\partial_X\left(\frac b{fg}\partial_X\frac{fY}g\right)
       +\tfrac16\partial_X\left(\frac1f\partial_X\frac{b^3}{g^2f}\right).
\]

In the free basis \(1,X,Y,Y^2,X^2\) over \(\mathbb C[[f,g]]\) its complete expansion is

\[
 \Psi=\frac{fX}{3g^3}-\frac{2f^2Y^2}{g^4}-\frac{gY^2}{2f^4}
       -\frac{2Y}{3g^2}+\frac2{3f^2}-\frac{X^2}{6f^2g}.
\]

Exactly the last summand has both denominator exponents negative. All regular numerator corrections at this scaling degree have transverse weight at least zero. Each single derivative correction to either leading denominator lowers weight by at most six. Their contribution after one transverse derivative therefore has weight at least \(1-6-3=-8\). The remaining derivative terms involving \(\partial_T\) have strictly higher transverse weight than \(-10\). This forces \(c=0\) from the actual coefficient at \(T^9\). The subtraction of the forced reverse-chart term in \(\Psi\) is essential.

For the cubic multiply all weights at \(h=1/3\) by three. The integral scaling gap is exactly one. The quadratic and cubic terms in this computation are thus *all* the nonlinear contributions in scaling order three. With normalized numerator written \(\epsilon N_0+\epsilon^2N_1+\cdots\), the whole nonlinear term at that order is
\[
 D\left(\frac{N_0N_1}{fg}-\frac{N_0^2}{2fg}
               \left(\frac{F_1}{f}+\frac{G_1}{g}\right)\right)
       +\frac16D\left(f^{-1}D\left(\frac{N_0^3}{g^2f}\right)\right).
\]
Here \(F_1,G_1\) are unrestricted regular coefficients and \(N_1\) includes its compulsory pure \(g\)-pole part and an unrestricted common regular summand. The lowest transverse exponent of \(N_0^2/(fg)\) is one. Every regular summand in \(N_1\) contributes to the first product with weight at least \(6-11=-5\) before differentiation. Hence the estimates above cover every coefficient at this order. At finite \(T\)-length the passive translation identifies the localizations at the original and translated generators because these differ by nilpotents. It is performed solely inside the test and never replaces the fixed lower map. The coefficient \(\mu^3c^2T^9\) lies strictly below the ordinary cut, even allowing the two differentiations. Both charts and their unique overlap reparametrization were built into (1). Therefore the mixed term forces \(c=0\), ruling out the last possible earlier crossing.

## Terminal finite calculation

At balance assume \(5\nmid r\), including \(r=2\). After multiplying by five the weights are
\[
       w(x)=3r,\quad w(y)=2r,\quad w(t)=5,\quad
       w(F)=5r,\quad w(G)=6r,\quad w(H)=11r+5.
\]
Since \(r\) is coprime to five, a derivative symbol has \(t\)-indices divisible by \(r\), and a numerator symbol has indices \(1\bmod r\). At the first noncentral index \(r\), the \(F\)-coefficient has base weight zero, while the \(G\)-coefficient would have \((3,2)\)-weight one, for which there is no regular monomial. The only possible regular numerator coefficient after the charge would also have weight one at \(2r+1\). Later candidate weights are negative. Thus **all** derivatives and free/common choices in this homogeneous problem have the form
\[
  U=\mu t^r,\quad F=f+A U,\quad G=g,\quad
  H_g=t\sum_{j\ge1}h_j U^j,\qquad h_1=y^3=x^2-g.
\]
Every \(h_j\) for \(j>1\) is uniquely forced by the pure \(g\)-pole projection at the previous solubility steps. Ordinary-degree induction in (1) gives this chart pair from any actual jet through the same degree, because at balance the normalized weights are nonnegative and the nonlinear terms in each ordinary degree depend only on antecedent degrees. In the excluded cubic cases there is no output from a discarded earlier tie.

For reproduction, start at each \(2\le\ell\le j\) with the truncated series \((\sum_{a<j}h_a U^a)^\ell(f+A U)^{-1}\). Apply the operators \((f+A U)^{-1}(p+rU\partial_U)\) successively at \(p=\ell,\ell-1,\ldots,2\). Multiply by \((f+A U)g^{1-\ell}/\ell!\) and take coefficient \(U^j\). Their sum is the full nonlinear difference \(S_j\) in (1). A negative exponent of both \(f,g\) is forbidden, and \(h_j=-(S_j)_{\text{pure }g\text{-pole}}\). Until the following two final tests the resulting reverse coefficients are
\[
\begin{split}
 h_2={}&-(r+1)fy/g,\\
 h_3={}&(r+1)(3r+2)fx/(2g^2)+A(3r+2)y/(2g),\\
 h_4={}&-(2r+1)(4r+3)(2A+r+1)x/(3g^2)\\
       &-(r+1)(2r+1)(4r+3)fy^2/(3g^3).
\end{split}
\]
All mixed components at \(j=2,3\) vanish. The sole mixed term at \(j=4\) is \(y/(fg)\) with coefficient
\[
             A(3A-r)(2r+1)/3.
\]
At \(j=5\) the \(x/(fg^2)\) coefficient is
\[
-\frac{5r+2}{24}
 \left(12(r+1)A^2+(76r^2+104r+36)A+25r^3+60r^2+47r+12\right).        \tag{3}
\]
The only other mixed term then is \(y/(f^2g)\) with coefficient
\(A(5r+2)(-4A^2-12Ar-8A+5r^2+3r)/8\).
The fourth-index row forces \(A=0\) or \(A=r/3\); (3) is strictly negative at both for integral \(r\ge1\). The formulae follow by the displayed sequence of finite polynomial multiplications in the stated basis. The companion exact checker independently assembles every summand using \(xy=f,\ y^3=x^2-g,\ x^3=gx+fy^2\), without substituting values for either \(A\) or \(r\).

Consequently this symbol is impossible by ordinary order \(5r+1\). The index is sharp within it. Choose the actual linear trial \(a=ft,d=gt\), take \(\mu=1,A=0\), and the displayed \(h_1,\ldots,h_4\) in the reverse chart, with zero later inputs. Each full nonlinear term is homogeneous and its only ordinary indices are \(1\bmod r\). Through \(5r\) its forbidden coefficients vanish; its pure \(f\)-pole and regular parts define a forward chart. The common source coordinate change exists by solving the first equality on the overlap, as for (1). Equation (3) obstructs the next order. For \(r=2\) the resulting chart is an actual nonzero cubic residue through ten. The earlier four cases were settled uniformly through 21, completing the unrestricted cubic argument.

## A uniform family with unrestricted future coefficients

For arbitrary \(k\ge3\), a sufficient condition **only on the specified lower map through \(k-1\)** is
\[
 \begin{split}
 5i+r\,w([t^i]F)&\ge5r,\\
 5i+r\,w([t^i]G)&\ge6r,\qquad 1\le i\le r-1,\qquad r=k-1 .            \tag{4}
 \end{split}
\]
Here \(w\) is minimum \((3,2)\)-weight and \(w(0)=+\infty\). This is a sufficient condition in any one chosen formal frame producing the two stated generators. The new trial coefficient used to make \(b=\mu y^3\), the full regular common input after order \(k\), and the subsequent forced pieces are unrestricted. Every nonzero residue in this class is excluded at a finite actual order depending on \(k\). When \(5\nmid r\), one can take
\[
           M=\max\{5r+1,\ \lceil6k+36r/5\rceil-5\}.                     \tag{5}
\]
A terminating finite-ideal definition of an index for \(5\mid r\) is given below.

To remove a hidden condition on the later inputs, use the freedom to pick the *trial* above degree \(k\), keeping the actual pair of maps untouched. At each successive \(m>k\) add a scalar \(\lambda_m t^m\) to \(d\) so that the weight-five part of \(Q_m\) vanishes. The only monomial of weight five is \(xy=f\). In the first chart this trial shift changes the order-\(m\) numerator by \(-f\lambda_m\). In the reverse chart its renormalization in \(d\) changes the old parameter by \(+\lambda_m t^m/g\) at this degree, and subtracting the old first ambient coordinate gives the same \(-f\lambda_m\). The change in \(G\) starts at \(m-1\) and its product with the earlier \(O(t^k)\) numerator affects only higher terms. No coefficient at a preceding ordinary degree is changed. Thus the procedure works triangularly to every *actual finite* order. Retain all induced derivative coefficients \(m\lambda_m t^{m-1}\) in \(G\); ignoring these would be incorrect.

At \(h<r/5\), (4) admits no noncentral tied derivative from indices \(i<r\): for a low-degree term its first crossing is at or beyond \(r/5\). For \(i\ge r\), the only possible earlier derivative tie is a **constant in \(G\)**. Indeed \(5h<r\), while \(h(6-d)<r\) for each positive allowed \(d\ge2\). This includes both the entire degree-\(k\) choice and the constants newly created at indices above \(r\). Each remaining possible common tie has weight \(0,2,3,4\). Thus at a first crossing \(F_0=f\), \(G_0=g+\gamma T^i\) (with \(\gamma=0\) if absent), and \(P_1=\mu y^3+\ell\), with \(\ell\) containing only those four weights. The uniform cut in (5) pays (2) at \(q=6\). The sole possible noncurvilinear point is the origin, forcing \(\gamma=0\). Restricting \(P_1^6\in(f,g)^5\) to each axis makes \(\ell=0\), since its terms are scalar multiples of \(1,y,x,y^2\). Homogeneity determines the complete coefficients at the corresponding \(T\)-indices. This contradicts a first tie. Balance therefore follows under (4) with arbitrary future chart data. For \(5\nmid r\) the direct signed calculation (3) completes (5).

### The transition and the branched cover when \(r=5e\)

Here \(e\ge1\) and the balanced weights are \(3e,2e,1\) on \(x,y,t\). The weighted quotient of the punctured base is the stack \(\mathbb P(3e,2e)\). Its generic stabilizer has order \(e\), its stabilizer on \(y=0\) has order \(3e\), and that on \(x=0\) has order \(2e\). Use the homogeneous finite flat cover \(x=z^{3e},y=w^{2e}\) with \(z,w\) of weight one. It has rank \(6e^2\) on affine cones by the monomial module basis; on coarse curves it gives \([z:w]\mapsto[z^{6e}:w^{6e}]=[x^2:y^3]\). This last map has degree \(6e\), is totally ramified at the two axes and unramified elsewhere. There is no quotient or root of the deformation parameter in this pullback. The descended curve on the cover is \(C=\mathbb P^1\), and the local parameters \(t/z,t/w\) show its normal line is \(\mathcal O_C(1)\). The two central chart generators are
\[
       f'=z^{3e}w^{2e},\qquad g'=z^{6e}-w^{6e}.
\]
The chart \(D(f')\) misses the two axes. The chart \(D(g')\) misses the \(6e\) simple roots in their common torus and contains both ramification points. The graph uses its first ambient fiber coordinate on \(D(f')\), and the second on \(D(g')\). These follow from their nonvanishing central derivatives and keep all homogeneous lower coefficients. The transition through its *first* nonlinear term is
\[
       v=t+\frac{\mu w^{6e}}{f'g'}t^k+O(t^{k+1}).                       \tag{6}
\]
It follows by solving the first equality in the actual charts. Lower regular coefficients contribute the same baseline on both sides and cannot change this first differing coefficient. The class of \(\mu w^{6e}/(f'g')\) is nonzero in \(H^1(C,\mathcal O_C(1-k))\): the homogeneous Čech quotient on the two displayed opens identifies its vanishing with numerator membership in \((f',g')\), and the finite free cover is faithfully flat, preserving \(y^3\notin(f,g)\). This also verifies the trace at the branches; replacing the two chart denominators by the base coordinates would lose these data.

The ambient normal functions on the cover are sections of pullbacks of \(\mathcal O_C(5e+1)\) and \(\mathcal O_C(6e+1)\). Multiply the first by \(z^e\) and leave the second unchanged. Both now take values in \(\mathcal O_C(d_*)\), \(d_*=6e+1\); the new derivative pair \(z^ef',g'\) still has no common zero. At the zeros of the multiplier the other fiber coordinate is a parameter. Hence the entire pulled-back formal surface, with its retraction to \(C\), embeds on both opens in \({\rm Tot}_C(\mathcal O_C(d_*)^{\oplus2})\) to every available order, including at both branch points. This construction does not make an everywhere invertible change of the ambient fourfold; it defines a graph embedding of this particular auxiliary source.

Suppose all balanced equations held at one choice of coefficients at every order. Filtering sections of the pullback of \(\mathcal O_C(N)\) on this formal surface by order along the zero section bounds their dimension by \(\sum_{j=0}^N h^0(\mathcal O_C(N-j))=\binom{N+2}{2}\). The filtration is separated, and after \(j=N\) its later graded spaces vanish. But the polynomials homogeneous of weight \(N\) in the two base coordinates of weight one and the two fiber coordinates of weight \(d_*\) number
\(\sum_{i=0}^{\lfloor N/d_*\rfloor}(i+1)(N-d_*i+1)\); their growth is cubic in \(N\). Thus some homogeneous irreducible factor of a relation vanishes on the generic integral graph. Its generic vanishing extends over every closed point by the order filtration. It contains a fiber variable and after base localization is irreducible over \(\mathbb C(C)\) by primitivity. The generic kernel is precisely its prime: a larger plane prime gives both fiber coordinates algebraic over \(\mathbb C(C)\), while one has nonzero normal derivative.

In the projective bundle compactification over \(C\), normalize the integral surface cut out by this factor. The chosen generic graph branch gives a point over generic \(C\) with unchanged residue field (map the finite integral closure into the normal generic graph ring and reduce its parameter). The closure in the finite normalization is a section, since a finite birational integral curve over the smooth \(C\) is \(C\). Locally at any point where a fiber derivative is nonzero, the complete equation has the factor \(V-\phi(U)\) in that orientation over the completed local base: the exact graph satisfies the equation. The factor ring is regular. Its induced normalization point is on the same section by agreement at the generic graph. Normalization of the completed local equation is the product of those of its complete branches: the finite normalization stays birational after completion at a common nonzerodivisor, and normal local rings upstairs have normal completions by excellence. Thus this branch is already smooth on the normalization, with the original formal retraction and its first \(k\) orders. Resolve the projective surface away from this smooth section. The resulting smooth projective surface \(Z\) contains \(C\) with \(C^2=1\), and retains its projection to \(C\). [Normal completions](https://stacks.math.columbia.edu/tag/0C23) · [Resolution of surfaces](https://stacks.math.columbia.edu/tag/0BGP)

The Albanese map is constant on the rational \(C\). The pullback of an ample Albanese class is nef and orthogonal to \(C\) and hence numerically zero by Hodge index. This forces a constant Albanese map and \(H^1(Z,\mathcal O_Z)=0\). The two independent sections of \(\mathcal O_C(C)=\mathcal O_C(1)\) lift; with the section defining \(C\) they give a basepoint-free net on \(Z\). Its image is a surface since \(C^2=1\), and its degree onto \(\mathbb P^2\) is one by this self-intersection. It maps \(C\) isomorphically to a line with inverse image exactly \(C\). Its contracted curves are disjoint from \(C\). Properness and finite birationality near that line give an isomorphism there. The retained retraction to \(C\) becomes a rational pencil on the plane, regular along the whole line, and degree one on it. A coprime pair of homogeneous forms for the pencil has no common zero on the line: at such a point regularity would make the pencil ideal principal locally, forcing a common irreducible curve. The degree of the forms is therefore one by restriction. The pencil identifies the pullback of \(\mathcal O_C(1)\) with the hyperplane bundle on a neighborhood of that line. The linear form defining the line gives a section with a simple zero on \(C\).

Such a section cannot exist for (6). In homogeneous local coordinates its linear term is a common nonzero scalar multiple of \(t\). Through degrees \(2,\ldots,k-1\) the transition is the identity before dehomogenization, so these coefficients independently glue as sections of \(\mathcal O_C(1-j)\) and vanish. At degree \(k\) the difference of its chart coefficients would split that nonzero scalar times the Čech class in (6). This contradiction rules out the all-order equation. The projective surface just constructed belongs exclusively to the branched, homogeneous auxiliary problem.

For the separate **finite actual index**, the normalized balanced derivative coefficients and the common regular inputs belong to a fixed finite-dimensional space: at ordinary index \(i\) the derivatives have transverse weights \(5e-i,6e-i\) in the integer grading, and at index \(m\) the numerator has weight \(11e+1-m\); each nonnegative weight space is finite. Beyond these indices no regular coefficients occur. Fix \([t^k]H_g=\mu y^3\) and invert \(\mu\) in this finite polynomial parameter ring. At every ordinary degree compute (1), keep every negative-negative \(f,g\)-basis coefficient as a polynomial equation, project the pure \(g\)-pole part with a minus sign, and add the eligible regular variables. Even after a failed equation, this projected recurrence defines polynomials in the same finite ring. Its coefficients are polynomial because the central reciprocal coefficients use only powers of \(f,g\); the finite-free homogeneous pieces may be computed by the reductions above. An all-order common zero over \(\mathbb C\) would give exactly the forbidden formal graph, degree by degree. The weak Nullstellensatz therefore makes the total ideal the unit ideal. Let \(B(k)\) be the first degree by which the recorded ideal, together with \(\mu s-1\) on adjoining \(s\), contains 1. This is a finite, terminating definition via successive Gröbner basis tests. No compactness claim for separately chosen noncompatible formal jets is used. Taking \(M=\max\{\lceil 6k+36r/5\rceil-5,B(k)\}\) excludes the charge in every actual jet subject to (4). The number \(B(k)\) is not evaluated here and there is no claim of a sharp effective closed form for this branch.

## Return to the projective model and the first unpaid implication

Suppose \(S\) is a smooth complex projective K3 with \([S]^2=0\) in a smooth projective fourfold \(W\) with \(K_W\simeq\mathcal O_W\), \({\rm Pic}(S)=\mathbb ZA\), \(A\) ample, \(n=A^2\ge4\), and \(A\) is the saturated span of the global sections of \(N_{S/W}\). Then \(0\to A\to N_{S/W}\to I_P A^{-1}\to0\) with \(P\) lci of length \(n\), by adjunction and the second Chern class. For a fixed regular mapped jet through \(k-1\), its regular lifting obstruction is \(\beta_k\in H^1(I_PA^{-k-1})\cong H^0(P,A^{-k-1}|_P)\). Locally this is exactly the determinant residue \(b\bmod I\) above. On \(U=S\setminus P_{\rm red}\) the residue supplies an actual degree-\(k\) embedded image.

For clarity, the simultaneous all-free input at \(k\ge3\) is the following specific argument from I13. The obstruction to extending a given free \((m-1)\)-image injects by localization into the tuple of local second cohomology groups for \(A^{-m-1}\). The tuple annihilates every global section of \((m+1)A\) by duality. Set \(Q=\lfloor(m-1)/(k-1)\rfloor,\ j=Q-1\). Integrating (1) with the degree-\(j\) kernel and using the first still unknown ordinary coefficient shows \(f^j\) kills the local component: every available summand of index \(\ell\le Q\) integrates to a one-chart expression, while the coefficient of the first discrepancy is multiplied by the nonzero scalar \(m!j!/(m+j+1)!\) times \(f^j\). Shears give \(I_P^j\) in its annihilator at every point. There are at least \(n+2\) sections of \(I_P(2A)\) by the K3 section count and the length; a fixed curve would leave at most \(h^0(A)=2+n/2\). Hence two such sections generate a complete-intersection ideal \(J\subset I_P\) with finite zero scheme. The syzygy sequence of \(J^j\) has left term \(\mathcal O(-2(j+1)A)^j\) and middle term \(\mathcal O(-2jA)^{j+1}\). Since \(m+1\ge Q(k-1)+2>2(j+1)\), positive-twist vanishing gives evaluation onto \(\mathcal O/J^j\), hence onto \(\mathcal O/I_P^j\). The case \(j=0\) already has zero local tuple. Thus at every subsequent order the entire tuple vanishes, including all companion components, and the specified free image has compatible extensions. The global consequences here depend on this particular Picard-one and normal-line setting. [I13 §§1–4](round013.md)

It follows that at any first regular cubic failure an arbitrary collection of sites of type \((xy,x^2-y^3)\) contributes **zero** to \(\beta_3\), even with arbitrary lci companions. More generally a site where (4) holds contributes zero to \(\beta_k\). A fixed regular quadratic therefore has a compatible regular cubic whenever each site is curvilinear, square-square or this colength-five type: curvilinear sites are killed by all moment powers, square-square cubic sites by I18, and the colength-five local algebra by this round. If every local length is at most five, I17 already excludes every quadratic residue with arbitrary companions, so the regular cubic exists unconditionally in this projective class. Neither this assertion nor a finite local chart supplies a compatible regular quartic for general curved lower data. No new Hilbert smoothness, cone domain, minimal-model finiteness, or contraction finiteness is inferred from the cubic result. [I17, small quadratic types](round017.md) · [I18, square-square cubic](round018.md)

Already at unrestricted \(k=4\) the first three tie tests again leave only a possible \(x\)-translation at \(h=1/3\). Now the integral gap (multiplying weights by three) is **four**, not one. At normalized scaling degree twelve the full nonlinear expression is
\[
 \frac12 D\!\left([\epsilon^4]\frac{N^2}{FG}\right)
  +\frac16D\!\left(f^{-1}D\!\left(\frac{L^3b^3}{g^2 f}\right)\right),
 \qquad H_g=\epsilon^4 N,\quad L=\mu T^4,\quad D=\partial_T+c\partial_X .
\]
The regular first three corrections to \(N,F,G\) can enter products at index four. It is unpaid to show that their total signed contribution cannot cancel the mixed \(X^2/(f^2g)\) coefficient. The endpoint distributions at each \(\epsilon^i,\ i<4\), are concrete constraints on these same corrections. This is the first unrestricted extension test.

If that slope is stationary, at \(h=2/5\) the sole possible tie \(F_0=xy+dT^2\) has \(d=0\) by (2). At \(h=1/2\), the most general derivatives are \(x(y+cT)\) and \(x^2-y^3+a y^2T+d yT^2+jT^3\), while \(P=\mu y^3+p y^2T+q yT^2+sT^3\). Put \(Y=y+cT\). The critical node at \(x=Y=0\) forces
\[
       F_0=xY,\qquad G_0=x^2-Y^3+A T Y^2,\qquad
       P=\mu(Y^3-A T Y^2).
\]
Indeed the gradient and value force the last two terms in the translated \(G_0\) to vanish. When \(A=0\), the power condition along \(x=0\) makes \(P_1\) divisible by \(Y^3\). When \(A\ne0\), the node has length four and the remaining point \((0,A)\) of the dehomogenized scheme is reduced. At the node the power condition makes \(P_1\) divisible by \(Y^2\), and vanishing at the residual point fixes its quadratic coefficient. This computation retains the actual special fiber and its off-node branch.

There is a genuine failure of the cubic-velocity shortcut even in the unsplit \(A=0\) case. Replacing both \(\partial_X\)'s by \(\partial_Y\) in the fully signed \(\Psi\), including its forced reverse-chart term, gives the exact function
\[
                \Psi_Y=2f^2/g^3-9f^2x^2/(2g^4)-Y^2/(2g^2).
\]
It lies entirely on the \(g\)-chart. Thus the counterpart of the cubic \(x\)-velocity coefficient gives no obstruction to a \(y\)-moving quartic center. This identity establishes neither compatible punctured charts to all orders nor a geometric counterexample. The fourth-order problem has at least these two independent points to check before extending the unrestricted statement. The earlier arbitrary-lci quadratic order-eleven and unbounded-curvilinear degree-nineteen projective obligations remain separate. All cone conjecture A+B+C assertions in the mission remain open.

## Reproducibility

The [exact checker](round021-node-check.py) derives both transverse-velocity functions by independent polynomial differentiation and reduces over the full five-element module. It then gives every signed terminal mixed component and forced reverse coefficient through index five with the integer order parameter \(r\) left symbolic. A second routine independently solves the implicit cubic equation \(f(V-1)+AU(V^3-1)/3=\sum h_j U^j V^{2j+1}/g,\ v=tV,\ U=t^2\), avoiding the Lagrange differential recurrence. Every forbidden component agrees. At the two allowed values \(A=0,2/3\) the final \(x/(fg^2)\) coefficients are respectively \(-273,-1391/3\). The checker reproduces the [certificate](round021-certificate.txt); the completeness of the weight bounds, geometric formal-branch argument, finite algebra reduction and global interpolation are the manuscript arguments, not implications of the executable alone.

The independent author read the obstacle packet, own dispatch and independent predecessor material, including I13, I17, I18–I20, plus the linked public references. No informed-line results or general Main journal were used. This round creates no registry edge.

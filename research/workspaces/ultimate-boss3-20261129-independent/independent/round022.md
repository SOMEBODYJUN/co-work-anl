# Round 022 · Quartic moving-node endpoint equations

Actual same-agent continuation after the recorded fresh-agent launch failures. This is a separate mathematical round with the same independent researcher and obstacle profile; it does not provide fresh-history nonauthor independence. This continuing researcher preserved all round 021 artifacts and the 75,285-byte journal prefix. The complete absolute and relative Morrison–Kawamata A+B+C mission remains open.

**Local theorem, pending nonauthor review.** Let a smooth complex surface sit in a smooth fourfold and work at a completed surface point with first normal-derivative zero ideal of exact analytic type \((xy,x^2-y^3)\). For every fixed regular mapped cubic jet, with its original curved lower coefficients, any nonzero quartic determinant residue on the puncture fails by actual order \(20\cdot10^{24}\cdot24!+100\). An actual example survives through order 15. The universal exclusion index is therefore between 16 and this conservative finite bound. The proof treats both moving centers and the singular length-four plus length-one fiber. The project's cone conjectures are not established by this result.

## The first quartic crossing at \(h=1/3\)

Retain the actual round 021 charts, finite-jet parameter normalization, and the whole signed Lagrange overlap. Put \(f=XY,g=X^2-Y^3,b=Y^3,L=\mu T^4\). At the first potentially moving quartic slope \(h=1/3\), the initial symbols are \(F_0=f,G_0=g,H_g=\epsilon^4(N_0+\epsilon N_1+\cdots)\), \(N_0=Lb\), after the passive shift \(X=x+pT,Y=y\). Initially \(D=\partial_T+p\partial_X\). We prove \(p=0\) without assuming the subleading corrections vanish.

Use the \(q\)-th integrated endpoint through one *further* scaling layer. Its first term after division by its nonzero scalar is \(H_g^q/(FG^{q-1})\). Its next full endpoint term is
\[
  (q+1)^{-1}F^{-1}D(H_g^{q+1}/(G^qF)).
\]
This follows by integrating the \((q+1)\)-st Lagrange summand by parts \(q-2\) times plus one last integration at the upper endpoint, leaving one derivative in \(a\). Later summands start in strictly higher scaling. Thus at excess \(4q\) through \(4q+3\) only the first expression remains; at \(4q+4\) both expressions must be retained. All earlier integrations lie on a single chart.

Use transverse weights \(3,2\) on \(X,Y\). At index \(i\) the regular \(F_i,G_i,N_i/L\) have transverse weights congruent modulo three to \(5+i,6+i,6+i\). Through \(i=3\) every \(N_i\) is common and regular. At \(i=4\) its nonregular part is \(-D(L^2 fY/g)/2\), because \(b^2/(fg)=fY/g-b/f\). In particular this forced correction cannot be discarded. The possibly exceptional constant \(\alpha\) of \(F_1\), of transverse loss five, vanishes. At \(i=2\) in the square endpoint its loss-ten contribution is \(\alpha^2 b^2/(f^3g)\) times \(L^2\). Its mixed part is \(\alpha^2Y/(fg)\); every other term has strictly smaller loss, since the other first-index coefficients have loss at most two and second-index coefficients at most four. Hence \(\alpha=0\). Now the loss of a regular coefficient of index \(1,2,3,4\) is at most \(2,4,6,8\), respectively, with strict inequality for every regular coefficient of index four. Products cannot lose more than twice their index.

The complete equal-loss parts before index four have the forms
\[
  F_s=X(Y+c s),\quad G_s=X^2-Y^3+uY^2s+vYs^2+ws^3,\quad
  P_s=Y^3+aY^2s+dYs^2+e s^3,\qquad P_s=N_{\rm reg}/L .
\]
The auxiliary \(s\) records one scaling index and loss two. Passively center \(Y\) by the correction \(cs\), so that the first of these is \(XY\), renaming the six other coefficients after translation. For the actual coordinate change \(c\) is a scalar multiple of \(T\) by homogeneity; no inverse \(T\) is used to shift a chart. The induced positive-scaling corrections to \(D\) do not enter the second endpoint or the forced \(N_4\) at the order being tested. Changing variables preserves all earlier endpoint identities. After this shift weight bounds hold for every remaining unequal-loss part. Calculations with \(P_s\) take place over \(\mathbb C(T)\) only after extraction from finite polynomial identities.

Let \(A(z)=1-u z-v z^2-w z^3,\ B(z)=1+a z+d z^2+e z^3\). In the nodal curve algebra modulo \(f=XY\), the quotient \(P_s^q/G_s^{q-1}\) on \(X=0\) is \((-1)^{q-1}Y^3 B(s/Y)^q/A(s/Y)^{q-1}\). On \(Y=0\) it starts in \(s^{3q}\) for any \(q\ge2\). At index three (loss six) equality of the regular branch values therefore requires
\[
          [z^3]B(z)^q/A(z)^{q-1}=0 .
\]
Take \(q=2,3,4,5\). The left side is a polynomial in \(q\) of degree at most three by \(A\exp(q\log(B/A))\). Its values at \(0,1\) give \(w=e=0\); its cubic coefficient gives \(a=-u\). Writing \(E=d+v\), one now has \(B=A+Ez^2\) identically, hence \([z^4]B^q/A^{q-1}=\binom q2 E^2\).

At index four and loss eight the regular denominator/numerator contribution to the \(q\)-th endpoint has sole possible mixed monomial \(Y^2/(fg)\), with coefficient \((-1)^q\binom q2 E^2 L^q\). Indeed its product with \(f\) restricts on \(X=0\) to \((-1)^{q-1}\binom q2 E^2/Y\), and \(Y^2/g\) restricts to \(-1/Y\). All denominators except the simple \(f\) in this regular equal-loss term are powers of \(g\); division on the two branches of \(XY=0\) is therefore an exact test. At index four the forced reverse-chart term and the **next** integrated endpoint together have the mixed contribution \(pL^{q+1}\) times that of
\[
 -\frac q2\,\frac{b^{q-1}}{fg^{q-1}}\partial_X(fY/g)
 +\frac1{q+1}\frac1f\partial_X\!\left(\frac{b^{q+1}}{g^q f}\right).
\]
Reduction in the full free basis \(1,X,Y,Y^2,X^2\) gives \(+Y^2/(3fg)\) for \(q=2\) and \(-3Y^2/(4fg)\) for \(q=3\), modulo single-chart terms. Derivatives of \(L\) or in the \(T\) direction at fixed new coordinates have higher transverse weight. The two equations, after division by their nonzero scalar factors, are therefore
\[
                   E^2+pL/3=0,\qquad E^2+pL/4=0.
\]
Because \(L\ne0\), the actual moving-center velocity \(p\) must vanish. This also sets \(E=0\). In particular the gap-four regular terms could cancel one isolated row; the two signed endpoint equations exclude the simultaneous cancellation.

## Finite extraction before any passage to a generic fiber

We give one deliberately coarse integer for all computations in this round. Write \(P_j=10^j j!\), \(E=24\), and
\[
                          M=20 P_{24}+100.                               \tag{1}
\]
In the original ring, first normalize the degree-four trial numerator to \(\mu y^3\) by the fourth moment. Keep every coefficient of the specified regular cubic; higher trial coefficients may be set to zero. At each first primary crossing use the scaled variables of I21. The sixth moment with \(M+5\ge24+36h\) certifies dehomogenized ideal-power membership. At early \(h=1/6,1/5,1/4,1/3\) the list of eligible inputs is exactly I21's table, with \(T^4P\) in place of \(T^3P\); thus up to the \(x\)-translation at the fourth slope their classification is unchanged. If this translation is stationary, \(h=2/5\) allows only \(F_0=xy+uT^2\), hence \(u=0\) by the only possible critical point. At \(h=1/2\), I21's written calculation yields, after \(Y=y+cT\),
\[
     f=XY,\qquad g=X^2-Y^3+ATY^2,\qquad b=Y^3-ATY^2,\qquad N_0=Lb .
\]
For \(a=AT\ne0\) the generic central fiber has both a length-four node and a separate reduced point \((0,a)\). The sixth moment initially forced the displayed \(b\) using its value at that other point. The \(T=0\) fiber is still the original length-five scheme.

Here is why the subsequent exact homogeneous equations really follow from a finite original order, also when \(T\) must subsequently be inverted. At \(h=1/3\) use the integral weights \((3,2,3)\) on \(X,Y,T\), and at \(h=1/2\) use \((3,2,2)\); write \(d\) for the weight of \(T\). In both cases \(f,g\) are weighted homogeneous of weights \(5,6\). The ring \(C=\mathbb C[T,X,Y]\) is free on \(1,X,Y,Y^2,X^2\) over the polynomial ring \(\mathbb C[T,f,g]\), for \(g=X^2-Y^3+aY^2\) with \(a=0\) or \(AT\). Indeed use \(XY=f,\ Y^3=X^2+aY^2-g,\ X^3=gX+fY^2-afY\); every reduction lowers mixed or total monomial degree in \(X,Y\). Modulo \(T\) all basis elements are independent over \(\mathbb C[f,g]\) by the central free presentation. In any proposed polynomial relation divide off the common \(T\)-power and reduce modulo \(T\), proving independence. This proves splitting coefficientwise in these precise two generators, including after any finite \(T\)-cut. Equivalently one can complete at the homogeneous origin; positive grading ensures a regular component of given weight is polynomial. Since \(T\) is nilpotent modulo the cut, the old chart opens coincide with the translated moving-generator opens there.

Let \(H_j\) now denote scaling coefficient \(\epsilon^j\) of a normalized numerator (the first occurs at \(j=4\) or \(1\)). Its total weight is \(11+d+j\). Both normalized derivatives have nonnegative scaling expansion and regular polynomial coefficients. Inductively reconstruct an exact homogeneous pair of rational chart coefficients through \(j=E\) from an actual \(T\)-jet of order (1). The nonlinear difference \(S_j\) at \(j\) uses only earlier numerator indices. If the earlier chart numerators have no \(f,g\) denominator exponent exceeding \(P_i\), each summand in \(S_j\) has both denominator exponents at most \(jP_{j-1}+3j\le P_j\) for \(j\ge2\). In fact \(\ell\le j\), the \(\ell\) earlier numerator factors have indices at most \(j-1\), inverse derivative factors at total correction index \(u\) have total denominator exponent at most \(u+\ell\) in either generator, and the at most \(\ell-1\) differentiations increase each exponent by at most \(\ell-1\). Multiplication and free-basis reduction introduce only nonnegative powers of the generators. At \(j=1\) the only possible numerator is the regular initial one. The same bound holds when earlier leading coefficients are zero.

After writing \(S_j\) in the free basis every monomial \(T^n e f^v g^w\) has \(dn\le 11+d+j+11P_j\). Its forbidden terms are therefore detected completely below \(T^{M-E+1}\). More explicitly the coefficients reconstructed through index \(i\) agree with the actual terms modulo \(T^{M-i+1}\). In each nonlinear \(\ell\)-term any earlier index \(i\le j-(\ell-1)\), so \(\ell-1\) differentiations still leave the needed accuracy through \(M-j\). At that precision the free Laurent splitting makes the pure \(g\)-pole reverse contribution uniquely \(- (S_j)_{\rm pure\ g}\). The remaining part is common and regular (intersection of the two chart rings), has weight \(11+d+j\), and is a polynomial in full since this is far below the available cut. This carries the induction. Passive translations by \(T\)-divisible sections are invertible over these finite cuts. Consequently the equations through \(\epsilon^{24}\) now hold as exact rational identities expandable in \(T\) on the two original opens. The original lower endpoint vanishing \(O(T^4)\) in the original coordinates persists, since the reconstructed charts agree there through \(M-E>4\). The usual integrations are thus legitimate through these scaling indices. In particular the pre-gap endpoints with \(q\le5\) use at most \(4q+3=23\), and the two next endpoint rows with \(q=2,3\) use at most sixteen. When \(T\) or its square root appears in what follows, this extraction has already been performed. No substitution of a generic \(T\) into a bare finite Artin ring is involved.

## A moving \(y\)-center at \(h=1/2\)

First suppose \(A=0\). The primary gap is one in the integral scaling, \(f=XY,g=X^2-Y^3,b=Y^3\), and \(D=\partial_T+c\partial_Y\). On transverse weights \(3,2\), each positive-index regular derivative coefficient has loss at most six, strictly less than seven times its index. The same applies to common regular numerator corrections after the first coefficient. Induction in the complete signed inverse shows that the lower bound on the transverse degree of \(H_j\) at \(\epsilon^j\) is \(6-7(j-1)\). In an \(\ell\)-term with only leading denominators, the two generators remove \(11(\ell-1)\) degrees and the transverse derivatives remove \(2(\ell-1)\). These give precisely the asserted bound when every earlier numerator attains its own bound. Every positive-index denominator correction or replacement of a transverse derivative by \(\partial_T\) gives strictly greater weight. At negative degrees there is no freedom in common leading pieces: the two leading chart localizations at \(f,g\) intersect in the regular polynomial ring. Therefore the complete smallest-degree terms are computed solely from \(D=\partial_Y\), \(H_1=b\), multiplying the result at level \(j\) by \(c^{j-1}L^j\).

Put \(D_y=\partial_Y,\ Q=f^{-1}D_y\). The forced second reverse coefficient, with scalars removed, is \(h_2=-D_y(fY/g)/2\). I21's signed cubic function was entirely on the \(g\)-chart, so its **negative must be included** as the third reverse coefficient,
\[
         h_3=-2f^2/g^3+9f^2X^2/(2g^4)+Y^2/(2g^2).
\]
The full fourth difference at this lowest degree is
\[
 \tfrac12D_y((2bh_3+h_2^2)/(fg))
 +\tfrac12D_y Q(b^2h_2/(g^2f))
 +\tfrac1{24}D_y Q^2(b^4/(g^3f)).
\]
Before free-basis reduction it equals
\[
  \frac{4X^8+72X^6Y^3+44X^4Y^6+10X^2Y^9+5Y^{12}}
       {8X(X^2-Y^3)^6}.
\]
Its complete mixed part is \(5Y/(8fg^2)\). Hence the actual coefficient is \(5c^3L^4Y/(8fg^2)\) and \(c=0\). This explicitly explains why the one-chart cancellation at the previous step was insufficient.

Next suppose \(A\ne0\). After the finite extraction, work over \(\mathbb C(T)\) at the node \(X=Y=0\), using ordinary transverse degree one for each variable. The two initial forms there are the coprime quadrics \(f=XY,\ g_2=X^2+aY^2\), \(a=AT\). The charge has initial form \(b_2=-aY^2\); \(b_2^2/(fg_2)=-af/g_2-b_2/f\). In the square endpoint at its next scaling layer, regular numerator corrections and denominator corrections have loss at most two, while a moving derivative together with the next endpoint has loss three. The compulsory second reverse coefficient has lowest piece \(-cL^2\partial_Y(-af/g_2)/2\). The entire loss-three endpoint, divided by \(cL^3\), is
\[
     -\frac{b_2}{fg_2}\partial_Y(-af/g_2)
       +\frac1{3f}\partial_Y(b_2^3/(g_2^2f)).
\]
Against the free basis \(1,X,Y,X^2\) for the two quadrics its full expression is
\[
  -\frac{aY}{3 f^2}-\frac{2a^2fX}{3g_2^3}
                         +\frac{aX}{3fg_2}.
\]
The last term is genuinely mixed. Thus \(ac=0\), and in the split case \(c=0\). Restriction to this node is necessary for an actual chart pair on the full fiber; existence at the other point cannot cancel a nonzero local class here.

## The stationary length-four plus length-one split

It remains to exclude \(A\ne0,c=0\). Work at the node on the faithfully localized finite coefficient pair just constructed; the uncharged remote branch has already entered the primary equations. At fixed \(T\) the leading ordinary transverse degrees of \(f,g,H_1/L\) are two, with initial forms \(XY,X^2+ATY^2,-ATY^2\). The derivative \(D=\partial_T\) fixes \(X,Y\), so preserves the transverse filtration. The two initial quadrics are coprime over the characteristic-zero field \(K=\mathbb C(T)\). Thus their two localizations in \(K[X,Y]\) intersect in \(K[X,Y]\). In extracting most singular terms, common pieces of negative degree are impossible. More explicitly, if two one-chart terms cancel in a lower degree than the nonlinear difference, their initial terms are common in these localizations. At degree zero the only possible common polynomial is a scalar. This takes the initial part of the actual localized pair; it does not presume that a global mixed projection can ignore another branch.

At scaling index \(j\) a numerator's minimum ordinary transverse degree is \(4-2j\). For the induction, an \(\ell\)-term with earlier indices summing to \(j\) starts in degree \(4\ell-2j-4(\ell-1)=4-2j\) before corrections; \(D\) does not lower it. Denominator corrections at positive index \(i\) can cost at most two degrees, strictly less than \(2i\) unless \(i=1\) and the correction is constant transversely. The positive grading \(w(X,Y,T)=(3,2,2)\) makes \(F_i,G_i,H_j\) homogeneous of respective weights \(5+i,6+i,13+j\). In particular \(G_1\) is odd in \(X\); it contributes no transverse scalar. The free regular part of \(H_2\) is likewise odd and has no scalar, and any higher common input has degree strictly above \(4-2j\). These parity facts persist in the selected local branch, which is preserved by \(X\mapsto-X\). The only remaining free contribution in the entire lowest-degree calculation is the scalar of \(F_1\), necessarily \(\alpha_0T^3\). All higher transverse terms of \(g\), including \(-Y^3\), have strictly greater degree and cannot enter these initial rows. The element \(g\) throughout the earlier global extraction was the full cubic.

The following normalizations occur only in the branch \(A\ne0,\mu\ne0\). Substitute \(X=\sqrt A\,x\) and divide the first and second ambient normal functions by \(\sqrt A,A\), respectively; the normalized determinant numerator is divided by their product. Replace the auxiliary bookkeeping parameter by \(\epsilon'=(\mu/\sqrt A)\epsilon\). Over \(\mathbb C\) these are invertible. Renaming the variables, the exact initial computation is
\[
 F=f+\epsilon\alpha T^3,\qquad G=g_T,\qquad
 f=xy,\quad g_T=x^2+T y^2,\qquad H_1=-T^5y^2,\qquad
 \alpha=\alpha_0/\mu .
\]
The scalar \(\alpha\) remains arbitrary, including zero. The branch \(A=0\) was settled before this step; \(\mu=0\) already means zero socle residue. Nothing is divided by \(\alpha\).

Here is the explicit finite recurrence. Put \(z=x/T^{3/2}, w=y/T,\ U=\epsilon T^{1/2}\) over \(K(\sqrt T)\), after the earlier exact extraction. Write \(f_*=zw,\ g_*=z^2+w^2\); write \(H=T^{13/2}\sum h_j(z,w)U^j\) with \(h_1=-w^2=z^2-g_*\). For a term \(T^d U^i h\),
\[
 D(T^d U^i h)=T^{d-1}U^i\left(d+i/2-\tfrac32z\partial_z-w\partial_w\right)h
\]
at fixed original \(x,y,\epsilon\). In the \(\ell\)-th inverse summand start with \((\sum h_iU^i)^\ell g_*^{1-\ell}/(f_*+\alpha U)\) and \(d=(7\ell+1)/2\). Differentiate by this displayed operator and divide by \(f_*+\alpha U\), lowering \(d\) by \(7/2\) at each of the \(\ell-1\) steps. Multiply by \((f_*+\alpha U)/\ell!\), keep the desired index, and sum. Reduce by \(zw=f_*, w^2=g_*-z^2, z^3=g_*z-f_*w\) in the basis \(1,z,w,z^2\). As usual the sum's full mixed component must vanish and its pure \(g_*\)-pole part enters \(h_j\) with a minus sign.

At \(j=2,3\) all mixed coefficients vanish. The forced reverse terms, suppressing the subscripts on \(f_*,g_*\), are
\[
 \begin{split}
 h_2&=4f/g+fz^2/(2g^2),\\
 h_3&=-11\alpha/(2g)-(\alpha+52)z^2/(2g^2)
                      +6f^2/g^3+f^2z^2/(2g^4).
 \end{split}
\]
At the fourth index the **entire** mixed difference is
\[
  -7\alpha(\alpha-1)/(fg)
       -(\alpha^2+159\alpha+340)z^2/(2fg^2).                            \tag{2}
\]
These are distinct free-basis terms. The first forces \(\alpha=0\) or \(1\), and the second has coefficient \(-170\) or \(-250\), respectively. There is no solution over \(K(\sqrt T)\) or any characteristic-zero overfield. The square root of \(T\) was an optional homogeneous-coordinate rescaling for the calculation; the next check works over \(K\) without it.

For a direct verification differentiate \(T\) at fixed \(x,y\) throughout (1) of round 021. Let \(u=-T^5y^2\), \(v=4T^8 f/g_T+T^8 f x^2/(2g_T^2)\) and
\[
 w=-11\alpha T^{11}/(2g_T)-(\alpha+52)T^{11}x^2/(2g_T^2)
           +6T^{12}f^2/g_T^3+T^{12}f^2x^2/(2g_T^4).
\]
Write \(a_1=\alpha T^3,g=g_T\). Then the exact fourth coefficient is
\[
\begin{split}
 &\tfrac12 D\{(2uw+v^2)/(fg)-2uv a_1/(f^2g)+u^2a_1^2/(f^3g)\}\\
 &+\tfrac16D\{f^{-1}D(3u^2v/(g^2f)-u^3a_1/(g^2f^2))
                      -a_1f^{-2}D(u^3/(g^2f))\}\\
 &+\tfrac1{24}D\{f^{-1}D(f^{-1}D(u^4/(g^3f)))\}.
\end{split}
\]
Specialization at \(T=1\) *after* differentiation and the same rank-four reduction also give (2). This keeps \(Dg_T=y^2\), the derivatives of \(a_1\), both signed lower reverse coefficients, and every \(\ell=2,3,4\) contribution.

## Quartic conclusion and first unpaid order

At \(h=1/2\), a first genuine correction is now impossible: \(A=c=0\) makes the primary derivatives and numerator stationary, with every tied coefficient zero in the original variables. Together with the earlier classes this removes all possible ties before balance \(3/5\). I21's full balanced recurrence for \(5\nmid r=k-1\) applies without a lower-jet hypothesis, because the preceding eliminations start with every actual regular cubic. At \(r=3\) the fourth terminal row forces its (separate) scalar to be \(0\) or \(1\), and the fifth \(x/(fg^2)\) row is \(-969\) or \(-1734\), respectively. Its ordinary index is \(5r+1=16\). The linear trial example of I21 with \(r=3\) gives actual punctured quartic data through order 15. Thus on the exact completed type \((xy,x^2-y^3)\) at every specified regular cubic with arbitrary evolving base, a nonzero quartic determinant residue is incompatible with actual order (1); the least universal quartic exclusion index lies in \([16,M]\). No sharpness of the coarse global bound (1) is asserted. The particular homogeneous terminal bound 16 is sharp there. [I21, terminal finite calculation](round021.md)

In the square-zero Picard-one K3 normal-line fourfold with the precise conditions of I21, the independent I13 whole-tuple interpolation supplies **every actual punctured order** at any first regular failure \(k\ge3\), with arbitrary other lci sites present. The new local result therefore kills this type's component at a hypothetical first regular quartic failure. Moreover a specified regular cubic prolongs to a compatible regular quartic if every site is curvilinear, square-square or this colength-five node type, using the earlier curvilinear and square-square results at the other sites. If all local lengths are at most five, I17 and I21 already supply the regular quadratic and cubic; hence a regular quartic exists in that projective subclass without an initial-jet assumption. The extension from a regular quartic to a regular quintic with arbitrary curved data is unpaid; nothing here implies new Hilbert smoothness, an algebraic subvariety of the original fourfold from a formal local object, or any of A, B or C. [I13, whole-tuple interpolation](round013.md) · [I20, square-square higher degrees](round020.md)

The next free-boundary test is the first regular quintic \(k=5\) for this same type. At \(h=1/3\) the possible \(X=x+pT\) has integral gap \(3(k-1)-5=7\). In particular, expanding just the pure cubic velocity omits products of seven scaling corrections in the first nonlinear moment. The two-endpoint calculation above suggests testing the entire \(q\)-indexed polynomial dependence at the seventh correction, including the induced secondary node and any extra reduced site. That is a concrete next obligation, with no asserted solution or actual all-order counterexample.

The [checker](round022-node-check.py) and its [exact stdout](round022-certificate.txt) implement the full rational reductions, both competing \(x\)-endpoint rows, the forced unsplit third and mixed fourth, the split moving tangent, and two computations of the stationary fourth rows. The finite extraction, lower-term completeness, use of the split fiber and projective implication are mathematical steps of the manuscript. Round 021 is cited at Main's whitespace-normalized manuscript SHA c49b4628ee2783c7aa2afdd1f1fe649ae3a5de6c5eff849be54304d546b0b549; Main reported that three surplus EOF newlines account for the difference from the original author receipt. This continuing researcher did not edit those predecessor bytes or read Main's evidence.

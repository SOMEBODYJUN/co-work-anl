# Threshold centres that detect positivity, and two geometric obstructions

**A009.** These are calculations on actual complex projective geometric models. They distinguish a big maximal threshold centre, a threshold with no positive restriction, and a reducible floor which has sections only after horizontal conductor gluing. The last construction also tests the claimed restrictions of zero-Lelong metrics on an actual nef adjoint. Every displayed ambient divisor in the examples is semiample or real semiample. The obstructions concern specific proof steps, not the abundance or cone conjectures.

## 1. An active exceptional centre for all \(n>k\ge2\)

Put \(d=n-k+1\ge2\). In \(\mathbf P^d_{[x_0:\cdots:x_d]}\), let \(f(x_1,\ldots,x_d)\) be the Fermat polynomial of degree \(d+1\). The hypersurface \(f=0\) is the cone over a smooth degree-\(d+1\) hypersurface in \(\mathbf P^{d-1}\), with unique singular point \(v=[1:0:\cdots:0]\). When \(d=2\), the base consists of three distinct points and the cone consists of three distinct lines. Consider in \(\mathbf P^d\times\mathbf P^1_{[s:t]}\) the bidegree \((d+1,2)\) hypersurface
\[
 Y=\{s^2 f + st g +t^2h=0\},
\]
with \(g,h\) general homogeneous forms of degree \(d+1\) and \(g(v)\ne0\). For \(t\ne0\) the linear system spanned by \(s^2 f,st\,g,t^2h\) as \(g,h\) vary is basepoint free. Bertini gives smoothness off the prescribed fibre. At its smooth points the fibre gradient suffices for total smoothness, and at \(v\) the transverse base derivative is \(g(v)\ne0\). By smoothness and connectedness of this ample hypersurface \(Y\) is integral. Adjunction gives \(K_Y\simeq\mathcal O_Y\). The projection \(u:Y\to\mathbf P^1\) has connected fibres by the irreducibility of its general smooth degree-\(d+1\) hypersurface fibre and Stein factorization over the normal curve. Let \(F=u^*(0)\).

In affine smooth coordinates at the vertex, \(f+t(g+th)=0\); the factor \(g+th\) is a unit, so the principal ideal of the special fibre is the ideal of \(f\). Blowing up this point gives a log resolution locally. The exceptional divisor is \(\mathbf P^{d-1}\) and the strict transform meets it transversely along the smooth degree-\(d+1\) projective tangent cone. This can be checked in each blow-up chart by dividing the homogeneous equation by its exact factor of multiplicity \(d+1\). For \(d=2\) the three strict branches meet the exceptional at distinct points. The exceptional has log discrepancy \(d\) and order \(d+1\), and all strict primes have ratio one. At \(c=d/(d+1)\) there is exactly one coefficient-one prime on the resolved log-smooth pair. The other coefficients are less than one. No further log canonical place arises above the resolution, since a log smooth pair with one smooth floor prime and all other coefficients below one is plt.

Let \(B\) be an abelian variety of dimension \(k-1\) and choose a smooth reduced effective ample divisor \(A\) on it. On an elliptic curve take one point. On \(X=Y\times B\), \(\Delta=0\), set
\[
 W=\operatorname{pr}_Y^*F+\operatorname{pr}_B^*A .
\]
It is the pullback of the ample external sum on \(\mathbf P^1\times B\), hence nef with numerical dimension \(k\). The product of the vertex blow-up with \(B\) still resolves the total boundary near the special fibre, including the transverse horizontal prime(s) from \(A\). All of their coefficients at \(c\) are \(c<1\), including over points of \(\{v\}\times A\). Elsewhere the pair is klt at that coefficient. Thus the exceptional place remains unique and
\[
 \operatorname{Nklt}(X,cW)_{\rm red}=\{v\}\times B,\qquad
 W|_{\{v\}\times B}\simeq\mathcal O_B(A).
\]
Its dimension is \(k-1\) and the restricted divisor is ample, not just nonzero on some curve. The big-centre theorem applies in every one of these dimensions, and the displayed fibration verifies its conclusion independently. For \(k=2\) the positive centre is an elliptic curve over the vertex of an arbitrarily high-dimensional special fibre.

There is also an example with a nonrational neutral boundary and a specified real divisor. Replace the hypersurface by \(s f+t g=0\), of bidegree \((d+1,1)\). The same Bertini and transverse-derivative checks give a smooth \(Y\), and adjunction now gives \(K_Y\sim-u^*(\mathrm{point})\). For two distinct smooth fibres \(F_1,F_2\ne F\), put
\[
 \Delta=\operatorname{pr}_Y^*(\beta F_1+(1-\beta)F_2),\qquad
 W=\sqrt{2}\,\operatorname{pr}_Y^*F+\operatorname{pr}_B^*A,
 \qquad 0<\beta<1,\quad\beta\notin\mathbb Q.
\]
This is a klt real pair with \(K_X+\Delta\sim_{\mathbb R}0\). The two extra fibre divisors are disjoint from the vertex fibre and transverse to the horizontal term whenever they meet it. Their coefficients remain below one. The sole threshold place occurs at \(c=d/((d+1)\sqrt2)\). The same maximal centre carries the ample restriction \(A\). The real divisor descends with its literal coefficients from the same \(k\)-dimensional target.

## 2. A unique completely inactive threshold

For any \(k\ge2\), put \(A=E^k\) for an elliptic curve \(E\). Take its coordinate divisors \(H_i=\{x_i=0\}\), \(1\le i\le k\), and the sum-kernel \(H_0=\{x_1+\cdots+x_k=0\}\). All are smooth connected abelian subvarieties of codimension one. Every collection of \(k\) meets precisely at the origin, since its \(k\) equations are related to the standard coordinate equations by a unimodular integer matrix. Smaller collections meet transversely, and outside the origin the total arrangement is SNC. In local complex uniformizing coordinates at the origin these are exactly \(k+1\) linear hyperplanes with every \(k\) defining forms independent. On its blow-up the strict transforms meet the exceptional \(\mathbf P^{k-1}\) in hyperplanes in general linear position. The resulting total support is SNC. The exceptional has log discrepancy \(k\) and order \(k+1\) for \(D=\sum_{i=0}^kH_i\). At \(c=k/(k+1)\) it is the only floor prime and hence the only threshold place. The coordinate sum already gives an ample product polarization, and the remaining elliptic pullback is nef, so \(D\) is ample.

On \(X=A\times U\) with arbitrary abelian \(U\) (a point is allowed), take \(W=\operatorname{pr}_A^*D,\ \Delta=0\). Then \(K_X=0,\ \nu(W)=k\), and the exceptional divisor of the product blow-up maps to the unique reduced threshold centre \(\{0\}\times U\). The restriction of \(W\) to this entire centre is a trivial line; so is its pullback to the entire exceptional floor. Its sufficiently divisible section spaces on the connected floor have dimension **one**, regardless of the ambient numerical dimension. In particular, an argument deriving \(\kappa(W)\ge k\) just from the dimensions of the available sections on this fixed floor and one kernel section lacks the required positive floor subsystem, even for an ample-generated ray. The arrangement is an obstruction to the claimed existence of a positive centre for each prescribed representative. It does not obstruct changing the representative when a moving linear system is known.

## 3. Horizontal conductor with no supported component section

Choose a smooth bidegree \((3,2)\) anticanonical surface \(Y\subset\mathbf P^2\times\mathbf P^1\) as in §1, now with \(f=x_0x_1x_2\) and \(g\) nonzero at all three pairwise vertices. The transverse derivative and Bertini checks are the same. Its special fibre \(F\) is the reduced triangle \(C_1+C_2+C_3\) of lines with three distinct ordinary nodes. The total surface is smooth at every node; the fibre equation there is a unit times \(xy\) in smooth local coordinates. Adjunction gives \(K_Y=0\), and Lefschetz gives simple connectedness, so \(Y\) is a K3 surface. Let \(E\) be an elliptic curve, \(p\in E\), and \(M\ge2\) an integer. On \(X=Y\times E\) set
\[
 W=M\operatorname{pr}_Y^*F+\operatorname{pr}_E^*p,\qquad \Delta=0 .
\]
The product map to \(\mathbf P^1\times E\) pulls an ample line back to \(W\), so \(\nu(W)=2\). The weighted support is SNC and its threshold is \(1/M\). Its floor \(S=F\times E\) has three normal components \(P_i=C_i\times E\). Their double strata \(\{p_{ij}\}\times E\) are actual log canonical centres, and the repeated blow-ups of any crossing give infinitely many lc places.

On \(P_i\), \(W|_{P_i}=\operatorname{pr}_E^*\mathcal O_E(p)\) as a line bundle, since the fibre line is trivial on the entire special fibre of \(u\). Each double stratum is a section of \(\operatorname{pr}_E\). For every \(j>0\) restriction from \(H^0(P_i,jW)\) to any one of these double strata is an isomorphism: it is the restriction of the same pullback from \(E\). Thus no nonzero section of \(jW|_{P_i}\) vanishes on even one adjacent conductor section. Any section of \(jW|_S\) which vanishes on one full component vanishes on its neighbors and hence everywhere. In contrast \(H^0(S,jW)=H^0(E,\mathcal O_E(jp))\) by connected reduced properness of the triangle and the product computation. The whole normalized-component linear systems do glue and move, but their sections must agree across the horizontal conductor. Requiring zero extension from a single component would eliminate all of them. No maximal threshold component is a curve in this example; the positive-degree curves are contained in larger components.

The supported-effectivity condition for lowering a dlt component to klt also fails here on **every** \(P_i\). Its adjoint line is \(\frac1M W|_{P_i}\). Any effective divisor in any divisible multiple of it is pulled back from points of \(E\); it cannot contain either horizontal conductor divisor. More generally if an effective boundary below the actual different strictly lowers one of its two horizontal coefficient-one components, the removed divisor has positive degree on \(C_i\times\{e\}\) for general \(e\). Both the previous adjoint and every scalar multiple of its class have zero degree on that curve. Hence such a lowering cannot stay on the ray even numerically. This disproves automatic supported effectivity of the kind in §5 of the rational criterion, though each original normalized adjoint is effective and semiample. Ordinary slc gluing for the semiample adjoints recovers the moving system. [Fujino–Gongyo, Theorem 4.3](https://www.math.kyoto-u.ac.jp/~fujino/fg-comp-final.pdf)

For a zero-irregularity version, replace \(E\) by a second smooth elliptic K3 surface \(Y'\) and \(p\) by a smooth fibre \(F'\). The divisor is pulled back from an ample external sum on \(\mathbf P^1\times\mathbf P^1\). Its floor components are \(C_i\times Y'\), and each conductor \(\{p_{ij}\}\times Y'\) still induces an isomorphism on the indicated section spaces. The same two failures therefore occur on a simply connected smooth \(K\)-trivial fourfold.

## 4. The actual trace of a zero-Lelong metric

Let \(A\) be an abelian surface with a very ample line \(\mathcal L\), let \(D_0,D_1\) be two smooth members meeting transversely, and take \(W=\operatorname{pr}_A^*D_0\) on \(X=A\times U\) as in §2. The threshold for \(W\) is one, its floor \(S=D_0\times U\) is smooth, and \(\nu(W)=2\). Take a smooth positive metric \(h\) on \(\mathcal L\), with curvature \(\omega\). Scale the section cutting out \(D_0\) to arrange
\[
 \rho=\log\|s_0\|_h^2\le-1 .
\]
For \(0<\alpha<1\), set \(\chi(t)=-(-t)^\alpha\). Off \(D_0\), \(dd^c\rho=-\omega\), and the weight \(\phi_h+\chi(\rho)\) has curvature
\[
 (1-\chi'(\rho))\omega+\chi''(\rho)\,d\rho\wedge d^c\rho\ \ge\ 0
\]
with the consistent positive \(dd^c\) convention, since \(0<\chi'\le\alpha<1\) and \(\chi''>0\). This weight is locally bounded above and extends plurisubharmonically across \(D_0\). At every point of \(D_0\), along a local transverse line its singularity is sublogarithmic; using radial maxima gives zero point Lelong number. It equals \(-\infty\) along the entire \(D_0\). After pullback to \(X\) the same explicit transverse test works, so the metric is semipositive with zero point Lelong numbers everywhere and identically polar on the whole threshold floor.

There is a second failure even when the trace exists. In compatible local frames take the maximum of this weight and the divisorial metric \(\log|s_1|^2\) cutting out \(D_1\). Their maxima glue as positively curved metric weights in the same line. The ambient Lelong numbers are still all zero since the maximum dominates the sublogarithmic weight. On \(D_0\) its trace is the divisorial weight of \(D_1|_{D_0}\). It is well defined there, yet has positive point Lelong number at every transverse intersection. Pullback gives the same example on the actual threshold floor \(S\). Thus even existence of the trace combined with pointwise ambient zero Lelong does not imply zero Lelong on the trace. These examples concern a prescribed semipositive metric. The same basepoint-free line of course has smooth metrics, including a minimal-singularity choice up to bounded weight. In its separate log-smooth unique-floor, supported, rational situation Demailly–Hacon–Păun Theorem 6.1 supplies a metric with well-defined restriction; its statement gives no such automatic restriction rule for every metric. [Demailly–Hacon–Păun, Theorem 6.1](https://arxiv.org/pdf/1012.0493)

The examples prove neither failure of general nonvanishing nor presence of a rigid effective non-semiample divisor. The outstanding geometry is to force enough globally compatible restricted sections on some appropriate threshold or provide a different source of movement; even individual semiampleness would still leave the requested orbit domains and both unmarked finiteness assertions open.

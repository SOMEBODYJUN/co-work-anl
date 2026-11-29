# The Schoen fiber square over the blowdown of its zero section

Independent dispatch 005. The original base of the example throughout is \(S=Y/O\). Replacing it by \(Y\) loses nine numerical directions. We compute the two faithful groups, the cones of actual divisors and contracted curves, and ordinary domains on all real points of both effective targets.

## 1. The fiber over the blowdown point and the eleven-dimensional lattice

Use the rational elliptic surface \(r:Y\to B=\mathbb P^1_{[s:t]}\) with section \(O\) given by \(y^2=x^3+s^4 x+t^6\) with fundamental bundle \(\mathcal O(1)\). Its twelve singular fibers are integral nodal cubics: \(4s^{12}+27t^{12}\) has twelve distinct zeros. Let \(F\) also denote the numerical fiber class on \(Y\). We have \(K_Y=-F\), \(O^2=-1\), \(O\cdot F=1\). The generic elliptic curve \(E/\mathbb C(B)\) has nonconstant \(j\), hence geometric endomorphism ring \(\mathbb Z\). Form \(R\) by blowing up the diagonal ideal on \(Y\times_B Y\); call the projections \(u,v\), the strict diagonal \(D_\delta\). Round 003, stein_schoen_003.md §§1–2, gives the local small resolution of the twelve nodes, smooth projective \(R\), \(K_R=0\), and \(D_\delta\cdot e_i=-1\) at each exceptional line. Let \(\pi:Y\to S\) contract \(O\) to a smooth point \(s_0\), by the contraction of a \((-1)\)-curve. The surface \(S\) is projective, and \(f=\pi u:R\to S\) is projective, surjective and has connected fibers. Write \(D=u^{-1}(O)\simeq Y\) using \(v\), since \(O\) avoids all nodes. It is the full divisorial fiber over \(s_0\). The boundary on \(R\) is zero. [Miranda, elliptic surfaces](https://www.math.colostate.edu/~miranda/BTES-Miranda.pdf) [Schoen, fiber products of rational elliptic surfaces](https://doi.org/10.1007/BF01215188)

Every irreducible \(f\)-contracted curve is one of the following:

* Any curve in \(D\simeq Y\), including multisections and whole elliptic fibers, is contracted to \(s_0\).
* Away from \(D\), an irreducible \(u\)-fiber is a smooth or nodal cubic. Its numerical class is the fiber class \(f_0\).
* Above the node of each of the twelve singular cubics in the first \(Y\), the \(u\)-fiber consists of the exceptional \(e_i\) and the strict transform of the cubic. Both have multiplicity one. In the first blowup chart of round 003 use \(a=x-u_2,\ b=y-v_2=aw,\ v_2=-xw\). The equations for the first coordinates \(x=y=0\) reduce to \(x=0,\ aw=0\); the other chart gives the corresponding second affine end of \(e_i\). Away from the intersection points the strict transform maps birationally onto the nodal cubic and the exceptional curve maps to its node. The total fiber is numerically \(f_0\): \(u\) is flat by equidimensionality, smooth source and regular base, or use the direct degree tests below. Thus the two component classes are \(e\) and \(f_0-e\), with the same \(e\) for all twelve. No curve can map onto a proper subcurve of the exceptional locus of \(\pi\) except by lying in \(D\).

For a Cartier divisor \(H\) set \(J=H|_D\in\mathrm{NS}(Y)\) and \(b=-H\cdot e_1\); let \(a=J\cdot F\). Then
\[
              N^1(R/S)_{\mathbb Z}=\mathbb Z_b\oplus\mathrm{NS}(Y),\qquad
                           \rho(R/S)=11.                                          \tag{1}
\]
Here the integral group is the lattice of numerical Cartier classes. Indeed the tests of round 003 give \(N^1(R/Y)_{\mathbb Z}=\mathbb Z(a,b)\), where \(a\) is generic degree and \(b\) is the coefficient of the variable section \(\mathrm{id}_E\) in the generic degree-zero divisor after subtracting \(a[0]\). They give \(-H\cdot e_i=b\) independently of \(i\). The degrees on the general \(u\)-fiber and on \(F\subset D\) agree by flatness. Testing \(J\) on all curves of \(D\), together with the just classified \(u\)-fibers, proves injectivity and well-definition in (1). All integral \(J\)'s are attained by \(v^*J\), with \(b=0\). The divisor \(D_\delta-v^*O\) has \(b=1\) and restricts to zero on \(D\): its two restrictions are both the second zero section. They coincide scheme-theoretically since near the first zero section the diagonal is a graph through the smooth elliptic group locus. This proves integral surjectivity, including special-fiber tests.

Use the following integral coordinates on \(J\):
\[
 J=aO+x+cF,\qquad x\in\Lambda=(O,F)^\perp,\qquad
       \langle x,t\rangle=-x\cdot t,\qquad q(x)=\langle x,x\rangle/2 .
\]
The lattice with this positive form is \(E_8\). Indeed the rational elliptic surface has unimodular intersection lattice of rank ten (its Euler number is twelve and it is rational), the unimodular block on \(O,F\) splits integrally, and the complement is even by adjunction and \(K_Y=-F\), positive definite after sign by the index theorem. It is the unique even unimodular positive lattice of rank eight. We identify it with \(D_8\cup(D_8+\tfrac12(1,\ldots,1))\) in Euclidean eight-space, where \(D_8\) consists of the integral vectors of even coordinate sum. These descriptions agree with the section-lattice calculation for rational elliptic surfaces with no reducible fibers. [Shioda, *Some remarks on elliptic curves over function fields*, §§1, 4](https://smf.emath.fr/system/files/filepdf/AST_1992__209__99_0.pdf)

For each \(t\in\Lambda\) there is precisely one section \(S_t\) in the class \(O+t+q(t)F\). This class has square \(-1\) and fiber degree one. Riemann–Roch gives \(\chi=1\); \(K_Y-S_t\) has negative fiber degree, so the class is effective. An effective representative has exactly one horizontal prime of fiber degree one, necessarily the image of a section: its generic point defines a map from \(B\) extending everywhere by properness and smoothness of \(B\). All remaining primes are whole fibers since every fiber is reduced and irreducible. Adjunction gives square \(-1\) for the section; adding \(mF\) changes the square to \(-1+2m\), so \(m=0\). Two distinct curves in that negative class could not have nonnegative intersection. Conversely adjunction forces exactly that expression for every section. Addition of these \(t\)'s is the elliptic group law: restriction of \(S_t-O\) is its degree-zero point; a generic principal relation on \(Y\) differs from a principal divisor by a sum of entire fibers. Thus \(E(\mathbb C(B))=\Lambda\) as a group.

## 2. The entire effective cone of the exceptional surface

For \(z\in\Lambda_{\mathbb R}\) let \(\nu(z)\) be the least value of \(\sum_i\lambda_i q(t_i)\) among all finite convex combinations \(z=\sum_i\lambda_i t_i,\ t_i\in\Lambda\). This minimum exists. We prove both the representation by actual sections and the finite rule used in the domains.

First the covering radius of this lattice is at most one. For \(p\in\mathbb R^8\), let \(d_i\in[0,1/2]\) be its coordinate distances to the integers; set \(s_i=2d_i\), \(M=\max s_i\), \(m=\min s_i\). The nearest integral rounding can have its parity corrected by changing one entry of greatest \(d_i\). This gives a squared distance to \(D_8\) at most \(\tfrac14\sum s_i^2+1-M\). The analogous half-integer rounding has squared distance to the other coset at most \(\tfrac14\sum(1-s_i)^2+m\). If the first bound exceeded one, \(\sum s_i^2>4M\), which implies \(\sum s_i>4\) since \(s_i^2\le M s_i\). If the second exceeded one, the same argument on \(1-s_i\) would give \(\sum s_i<4\). Thus one bound is at most one.

Write \(\rho(p)=\min_{t\in\Lambda}|p-t|\). For fixed \(z\), the continuous function
\[
 \langle p,z\rangle-\max_{t\in\Lambda}(\langle p,t\rangle-q(t))
                       =q(z)-q(z-p)+\tfrac12\rho(p)^2
\]
attains a maximum, since it tends to \(-\infty\) with \(|p|\). At a maximizer \(p\), \(z\) belongs to the convex hull of the nearest lattice points of \(p\): if outside, a strictly separating functional provides a small ascent direction, because near \(p\) only finitely many lattice points can maximize. All their lifted points \((t,q(t))\) share the lower supporting hyperplane of slope \(p\). Expressing \(z\) as their convex combination proves attainment of \(\nu\), equality with the displayed maximum, and
\[
                q(z)\le\nu(z)\le q(z)+\tfrac12 .
\]
Every lattice point in this minimizing representation has \(|t-z|\le2\), as both \(z\) and each \(t\) lie in the closed unit ball about \(p\). Thus over any bounded rational polytope \(P_0\) the epigraph of \(\nu\) is cut from the convex hull of **finitely many** rational lifts plus the upwards ray. One can take all \(t\) with \(|t|\le 2+\max_{P_0}|z|\). In particular \(\nu\) is locally rational piecewise linear and continuous.

We have an equality of actual real cones
\[
 \mathcal E:=\operatorname{Eff}(Y)=\overline{\operatorname{Eff}}(Y)
  =\{a>0,\ c\ge a\nu(x/a)\}\ \cup\
                          \{a=0,\ x=0,\ c\ge0\}.                                 \tag{2}
\]
The right side is exactly the cone of finite nonnegative real combinations of \(F\) and the \(S_t\), by the attained minimum. It is closed also at \(a=0\), since \(c\ge |x|^2/(2a)\). For necessity, all vertical primes are reduced fibers. An irreducible horizontal curve \(C_0\) of degree one is already a section. For \(a=C_0\cdot F\ge2\), the arithmetic genus bound gives \(C_0^2\ge a-2\) by adjunction. Substituting \(C_0^2=-a^2-|x|^2+2ac\) shows
\[
             c/a\ge q(x/a)+\tfrac12+(a-2)/(2a^2)\ge \nu(x/a).
\]
This proves the assertion for every irreducible effective divisor, and hence for all positive real sums. The surface curve cone is the same cone using the intersection pairing. Consequently its nef cone \(\mathcal N\) is exactly
\[
                 a\ge0,\qquad c-a-\langle x,t\rangle +a q(t)\ge0
                                     \quad\text{for every }t\in\Lambda.            \tag{3}
\]
These are the intersections with the actual \(F\) and \(S_t\). When \(a=0\) the inequalities force \(x=0,\ c\ge0\). When \(a>0\), nef implies pseudo-effective on a smooth projective surface (it is a limit of ample classes), hence effective by (2). Both inclusions account for all real coefficients.

In the coordinates dual to \((b,J)\) in (1), \(f_0=(0,F)\), \(e=(-1,0)\), \(f_0-e=(1,F)\). The class of a curve \(C_0\subset D\) is \((0,[C_0])\). Thus the full effective cone of contracted curves, also closed, is
\[
               \{(r,Z):Z-\max(r,0)F\in\mathcal E\}.                              \tag{4}
\]
Indeed it is the sum of \(\{0\}\times\mathcal E\) and the nonnegative spans of \((-1,0),(1,F)\), since \(F\in\mathcal E\). This is an actual cone of finite sums of curves. In particular no directions of multisections have been lost at the exceptional surface, and no separate copy of the exceptional direction occurs at each node.

## 3. Effective, movable and nef divisors of \(R/S\)

Let \(x_1\) denote a point of the first elliptic factor. For \(t\in\Lambda,\ n\in\mathbb Z\) let \(G_{t,n}\) be the horizontal graph divisor \(y_2=t+[n]x_1\), taking its closure on \(R\). Its coordinates are
\[
                  (a,b,x,c)=(1,n,t,q(t)).                                        \tag{5}
\]
The two generic coordinates follow from the description \(E(\mathbb C(B)(E))=E(\mathbb C(B))\oplus\mathbb Z\,\mathrm{id}\) in round 003. The restriction to \(D\) is the actual section \(S_t\), including its multiplicities. On the open where \(x_1\) is a smooth fiber point the smooth locus of the minimal nodal elliptic family is a group scheme; \([n]x_1+t\) is a morphism into that locus and its graph is closed on this open. This open contains the entire zero section, where \(R\) agrees with the product model. Intersecting this graph over \(O\) gives \(S_t\) scheme-theoretically, without extra fiber components.

Some multiple of every \(G_{t,n}\) is movable over \(S\). On the generic elliptic curve the degree-\(m\) divisor \(m[t+nx_1]\) is basepoint free for \(m\ge2\). A section moving a given horizontal prime extends over a dense open of \(S\) by proper pushforward/localization, so that prime is not relatively fixed. The canonical section of the horizontal effective divisor already avoids **every** vertical prime; this includes \(D\) over \(s_0\). The fiber class \(F\) (here \((0,0,0,1)\)) is also represented by the globally free pullback of \(\mathcal O_B(1)\). Its negative is effective in the relative space since the class of \(D=u^*O\), restricted to \(D\), is \(-F\). The line bundle \(-D\) is relatively semiample, the pullback of the relatively ample inverse exceptional bundle on \(Y/S\).

The following list uses \(J=aO+x+cF\), and \(b\) is unrestricted unless a condition is shown:
\[
\begin{array}{ll}
 \operatorname{Eff}(R/S)&=\{a>0\}\ \cup\ \{a=0,\ b=x=0,\ c\in\mathbb R\},\\
 \operatorname{Mov}(R/S)=C_B
   &=\{a>0,\ J\in\mathcal E\}\ \cup\ \{a=0,\ b=x=0,\ c\ge0\},\\
 \overline{\operatorname{Mov}}(R/S)
   &=\{J\in\mathcal E,\ b\in\mathbb R\},\\
 \operatorname{Nef}(R/S)=C_A
   &=\{J\in\mathcal N,\ -a\le b\le0\}.
\end{array}                                                                       \tag{6}
\]
For the first equality, any effective class of zero generic degree is a sum of vertical primes. The vertical primes over \(S\) are also exactly those over \(Y\): the lone exceptional divisor maps onto \(O\), and every proper curve or point of \(Y\) has proper image in \(S\). Equidimensionality of \(u\) and integrality and reducedness over the generic point of every curve of \(Y\) make every vertical prime the divisor pullback of that curve. Its restriction to \(D\) is a multiple of \(F\); \(b=0\). Both signs of \(F\) were realized above. For \(a>0\) arbitrary \(x/a\) is a finite convex combination of points of \(\Lambda\); arbitrary \(b/a\) is a combination of two integers. Use their product weights in (5) and then add either sign of \(F\) to attain the prescribed \(c\).

For movable classes, a relative effective member of a multiple avoiding \(D\) restricts to an effective divisor or zero on \(D\). Indeed a local section generating at the generic point of \(D\) is defined over a neighborhood of \(s_0\), hence restricts to a global nonzero section on \(D\). This proves the constraint \(J\in\mathcal E\), even on taking closure by (2). Conversely for positive \(a\) use the minimizing finite convex combination in (2), combine each term with the two integer choices for \(b/a\) as above, and add the nonnegative excess multiple of \(F\). All generators are actual movable effective classes. The zero-degree intersection follows from the effective calculation. To compute the closure allow arbitrary \(b\) over \(J=cF\), \(c\ge0\), by approaching with \(J+\epsilon O\) and that same \(b\). The nef formula is the dual of the curve tests (4). All its classes are effective by the first equality and the \(a=0\) case of (3).

It follows that \(L=0,\ U=\mathbb R_b,\ W_v=\mathbb R_F\), and \(pC_B=\mathcal E\), where \(p\) forgets \(b\). These are different lines in the eleven-dimensional space. The class \(D=-F\) is outside the closed movable cone. Among the classes of generic degree zero, \(P\) of the companion manuscript has rank nine modulo \(W_v\), from \(b\) and the eight entries of \(x\). Only the \(b\) direction belongs to \(j(U')\).

## 4. Full groups, the rank and an explicit pointed domain

Any birational map over \(S\) induces the identity on the function field of \(Y\), since \(Y\to S\) is birational. Its action on the smooth generic elliptic curve is translation composed with sign. The point group is exactly \(\Lambda\oplus\mathbb Z\,\mathrm{id}\): a rational map \(E\dashrightarrow E\) over \(\mathbb C(B)\) extends on the smooth curve, and subtracting its value at zero is an endomorphism over that field. Conversely these maps give birational automorphisms over \(S\). They are pseudo-automorphisms of \(R\), as follows from the common-resolution argument for the nowhere-vanishing canonical form on smooth projective \(R\) and positive discrepancies of all exceptional divisors. In particular we use the full group, without presuming regularity on this resolution.

With pushforward on divisor classes the action of \((t,n,\varepsilon)\in\Lambda\times\mathbb Z\times\{\pm1\}\) is
\[
 (a,b,x,c)\ \longmapsto\
 \left(a,\varepsilon b+na,\ \varepsilon x+at,\
                 c+\varepsilon\langle t,x\rangle+a q(t)\right).                  \tag{7}
\]
In fact it sends \(G_{s,m}\) to \(G_{\varepsilon s+t,\,\varepsilon m+n}\), fixes the fiber from \(B\), and these classes span (1). The parameters in (7) are unique by evaluating on the section of slope zero, then varying \(b,x\). Thus \(\Gamma_B=(\Lambda\oplus\mathbb Z)\rtimes\{\pm1\}\) with simultaneous sign. On \(Y_{\rm pt}=V/U=\mathrm{NS}(Y)_{\mathbb R}\) precisely \(t=0,\varepsilon=1\) acts trivially. The actual \(M=\mathbb Z\) consists of the slope translations \(n\,\mathrm{id}\); its evaluation at ample \(H=(a,b,x,c)\) is \(n\mapsto an\). This has rank exactly one. All eight constant-section directions act genuinely on the pointed quotient: a nonzero \(t\) iterated \(j\) times shifts \(x\) by \(ja t\) and \(c\) by \(j\langle t,x\rangle+j^2a q(t)\). In particular their generic connectedness does not put them in the kernel.

To determine the regular subgroup, a regular map has to preserve the interval \([-a,0]\) for \(b\) on the nef cone at every positive degree. This forces \(n=0\) if \(\varepsilon=1\), and \(n=-1\) if \(\varepsilon=-1\). These parameters are sufficient. The map on \(J\) permutes sections and preserves \(F\) and the intersection form by (7); hence it preserves (3). It carries the full nef cone onto itself, and its interior (relative ample cone, by the relative Kleiman criterion) onto itself. A small birational self-map taking a relatively ample Cartier class to a relatively ample class is regular: strict transform identifies the section algebras of corresponding integral multiples on each base open by codimension-one regularity; their relative Proj recovers the two sources. The same argument applies to the inverse. Consequently the **entire** faithful regular image is
\[
           \Gamma_A=\{(t,0,+1),(t,-1,-1):t\in\Lambda\}\simeq\Lambda\rtimes\{\pm1\}.
\]
An automorphism commuting with \(f\) also commutes with \(u\) by equality on the dense open followed by separatedness, so this determination adds no hidden base automorphisms.

## 5. Ordinary domains including the irrational boundary

Fix an integral basis of \(\Lambda\) and its centered fundamental parallelepiped \(P_0=\{\sum z_i e_i: |z_i|\le1/2\}\). Write \(r_0=\max_{z\in P_0}|z|\). The following finite rational polyhedral cones use homogeneous conditions, with \(a=0\) interpreted by their closures:
\[
\begin{array}{lll}
 \Pi_B: &x\in aP_0,\quad 0\le b\le a/2,\quad J\in\mathcal E;\\[2pt]
 \Pi_A: &x\in aP_0,\quad -a/2\le b\le0,\quad J\in\mathcal N .
\end{array}                                                                        \tag{8}
\]
For \(\Pi_B\), replace \(J\in\mathcal E\) over this cell by the rational cone generated by \(F\) and \(O+t+q(t)F\) with \(|t|\le r_0+2\), using §2, then intersect with the indicated linear inequalities. For \(\Pi_A\) one needs only the tests in (3) for \(|t|\le2r_0\) and \(a\ge0\): if \(|t|>2r_0\), the test for \(t=0\), namely \(c\ge a\), implies the other one since \(\langle x/a,t\rangle\le r_0|t|<q(t)\). This specifies finite cones without a list of several thousand redundant lattice inequalities. At \(a=0\) both cones contain exactly \(cF,\ c\ge0\), \(b=x=0\), all genuinely effective. The halfspace \(z_1\ge0\), the centered cell \(x/a\in P_0\), and \(J\in\mathcal E\) give an ordinary chamber for the pointed group on \(\mathcal E\), where the homogeneous coordinate condition is \(x_1\ge0\).

Coverage for \(a>0\) follows by reducing \(x/a\) modulo \(\Lambda\) into the centered cell. For \(\Gamma_B\), reduce \(b/a\) into \([-1/2,1/2]\) modulo the slope integer, then reflect simultaneously if negative. For \(\Gamma_A\), \(b/a\) starts in \([-1,0]\) and the permitted reflection sends it to \(-1-b/a\); choose the representative in \([-1/2,0]\). The centered cell is sign invariant, and both \(J\)-conditions are group invariant. No rationality of \(a,b,x,c\) is used. In the pointed chamber the sign instead chooses \(x_1\ge0\). At \(a=0\) all effective movable and nef points were already listed; the entire group fixes \(cF\), even for arbitrary irrational \(c>0\).

For separation, suppose one point is interior to a chamber and another point in its closed chamber is obtained by (7). First \(a>0\) and each coordinate \(x_i/a\) is strictly between \(-1/2\) and \(1/2\). Together with the closed bounds at the other point this forces \(t=0\), allowing either sign. For \(\Pi_B\), \(0<b/a<1/2\): no integer shift of its negative lies in \([0,1/2]\), and its only positive-sign choice is \(n=0\). For \(\Pi_A\) the interval interior rules out the reflection, hence \(n=0\). For the pointed chamber the strict condition \(x_1>0\) rules out the sign. These cones have nonempty full interiors, by taking \(c/a\) sufficiently large, all \(x_i/a\) small, and the relevant \(b/a\) strictly between bounds. Therefore every closed nonidentity numerical translate misses the interior, with trivial stabilizer.

On the **separate Li rational hull**, (2) and the rational \(b\)-line give \(\operatorname{Mov}_+=\{J\in\mathcal E,\ b\in\mathbb R\}=\overline{\operatorname{Mov}}\). A weak domain is the inverse image of the pointed chamber above, leaving all \(b\) free. Its stabilizer contains every slope translation. In fact no full-dimensional convex ordinary domain on this larger cone exists: the orbit of the pure \(b\) vector at \(J=0\) consists only of its two signs, so any covering cone contains one of those rays. For an interior point with \(a>0\), a nonzero slope translation adds a positive multiple of that ray in the appropriate sign; the result stays in the same interior by convexity. Coverage by countably many translates of a rational polyhedral cone also forces full dimension. This gives an explicit reason that a weak hull domain cannot be substituted for (8). On the nef side (8) implies \(\operatorname{Amp}_+=\operatorname{Nef}=C_A\): all classes are combinations of integral vectors in a suitable translated rational cone.

## 6. The requested unmarked finiteness

For any projective contraction \(R\to Z/S\) with connected fibers and normal target, the pullback of a relatively ample bundle is a nef class in (6). Use \(\Gamma_A\) to put it in the relative interior of a face of \(\Pi_A\). Two pullbacks in the relative interior of the same face have equal sets of zero-degree contracted curves: a curve degree is a nonnegative linear functional on \(\Pi_A\), and its vanishing at one relative interior point is equivalent to vanishing on the whole face. Each of the two maps is constant on the other map's fibers. Indeed a nonconstant projective image of a fiber component contains a curve dominated by a curve in that component (slice a projective inverse image). Connectedness then makes the whole image a point. The graph and the normal-target connected-fiber factorization give inverse isomorphisms over \(S\). Hence finitely many faces of \(\Pi_A\) bound the number of unmarked targets of contractions. These can include fiber-type and divisorial targets.

For all weak log canonical models in the convention of Li v1 §2.2, including targets with different Picard number, the example satisfies Li v1 Theorem 1.4 and Corollary 6.3. It is smooth terminal, projective with connected fibers over this exact smooth \(S\), \(K_R=0\), and its generic curve is elliptic. Its generic effective movable cone is the one degree ray generated by the zero-section point, so the generic polyhedral-cover condition holds over the actual function field. Effective klt curves have good models: an effective rational log canonical divisor of positive degree is ample, and a rational divisor of nonnegative Iitaka dimension and degree zero is torsion. The real version follows by the usual convex decomposition on curves, or directly if an effective equivalent divisor has degree zero. Thus the hypotheses do not require good models in total-space dimension three or for a changed base. The cited conclusion is finiteness of the unmarked weak log canonical targets up to isomorphism over \(S\). The two finitenesses are established for this example without mistaking possibly infinitely many maps or markings for distinct targets. [Li v1, §2.2, Theorem 1.4 and Corollary 6.3](https://arxiv.org/html/2309.04673v1)

This example proves the two ordinary effective domains and both unmarked finitenesses for \(R/S\). The rank equation (1) in the companion paper is general; the domain (8) and the numerical lattice (1) here use this Schoen geometry.

A nearby absolute result is Gachet–Lin–Stenger–Wang, Theorem 1.7, which assumes a *smooth fiber product* of rational elliptic surfaces and non-isogenous generic elliptic curves. Their Lemma 7.2 proves existence of an effective orbit cover on the rational elliptic surface itself. Formula (2) above gives its individual real points and a finite generation rule on each centered lattice cell; the threefold compared here is the small resolution of an isogenous self-product with twelve singular points before resolution. Theorem 1.7 thus does not directly supply an absolute cover for this particular small resolution. The next pointed test for this line is to work over a point with the same \(R\), and to prove or obtain from a source with the matching hypotheses
\[
  \exists D_R\subset\operatorname{Eff}(R)\ \text{rational polyhedral},\qquad
                 \mathrm{PsAut}(R)D_R\supset\operatorname{Mov}(R).
\]
The horizontal closures of \(p x_1+q x_2=t\) for primitive \((p,q)\in\mathbb Z^2\) and sections \(t\in E(\mathbb C(B))\) give genuine effective divisors, including the mixed diagonal. On passing to the absolute problem, the absolute fiber class of \(R\to B\) has positive intersection with a section of that morphism. Its coefficient can no longer be discarded as a base pullback. The orbit-cover equation, including control of this coefficient, is unpaid here. No assertion about the status of every possible other result on this special absolute variety is required. [Gachet–Lin–Stenger–Wang, Theorem 1.7 and Lemma 7.2](https://cecilegachet.github.io/articles/c8-effcc.pdf)

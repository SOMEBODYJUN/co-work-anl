# Degree-ten K3 cubic arcs: original section lattices and excess contact

## Exact publication scope — corrected V2

This is the complete independent21 source, with one reversible local-link relocation. Its original author is /root/mkc_independent_cubic_arc_r21. Actual different nonauthor /root/mkc_k3_cubic_audit_fourfold_jet_r22 read all eleven frozen inputs, reconstructed the two predecessor proofs and the full argument, and replayed the exact interpolation. Its source approval is bound at e202cbcf1d3b32e6aa497bc2e58dc62e98e6557b85c464646111b215d2935c93. Later independent22/23 claims are not part of this publication. The V1 publication was returned for changes because its summaries did not restrict the residue argument to the tested blowup types; its immutable freeze and actual adverse review are preserved. V2 narrows the summaries and leaves every source proof byte unchanged.

Retain the original smooth simply connected projective complex threefold X, K_X numerically trivial, Cartier Picard number two, an actual nef Cartier L with L^3=c2(X)L=0 and L^2 nonzero, and the actual connected K3 morphism to P1. Restrict to primitive geometric square ten, a chosen split smooth ordinary V5 hull and a primitive base-degree-three equation Q=s^2+tq1+t^2q2+t^3q3. The central doubled hyperplane D=(s=0) is smooth, q1|D is nonzero and the point is the unique simple trace zero of the original volume. All valuation exclusions concern the unique actual fibre valuation on this original X, with t-value one and zero volume order.

The degree-one and degree-two section-lattice corrections are respectively 7(n-1) and44n-25 for the SAME integral lift A=L0+nF. When the normalized restriction of the original fibre valuation is one of the first ordinary point or curve blowups, or one of the second transverse curve blowups at a finite separable residue point tested in source section 3, its leading quadratic residue is nonsquare in its actual residue field. In precisely these tested charts, a square residue would lift to two distinct actual algebraic divisorial valuations with zero volume order. The exact point and curve filtrations exclude the first ordinary point and curve blowups. At the second transverse blowup they exclude every conic and every nonrational first tangent over a line. The rational first tangent on a line remains unresolved by THIS source; its degree-two capacity is82 versus the required63.

For the primitive cubic equation with smooth generic member and REDUCED first branch C=div_D(q1|D), the residual discriminant formula is ord_x Delta=47+sum_p(mu(C,p)+mu(b_p)), where b_p is the full three-variable critical-value germ after solving the normal critical equation. Its proof handles the actual, possibly special polar direction and nonreduced polar curves, while the first branch C itself must be reduced. The original model requires contact204+mu_X(x), and the genus estimate gives sum mu(b_p)>=136+mu_X(x). The specified quintuple of five conics and general next coefficient produces a primitive normal global cubic with smooth generic K3 and contact63, which fails that original requirement. The cubic degree of the displayed coefficients supplies no upper bound on the higher critical-value Taylor terms.

Higher valuations, the rational second line tangent, nonreduced-branch residual contact, singular doubled hyperplanes, other central supports and presentations, and other primitive degrees remain outside the closure supplied here. The full arbitrary-dimensional absolute and relative ordinary MKC-ULTIMATE A+B+C, actual groups and unmarked finiteness remain OPEN. The entire original proof follows.

---

# Independent round 021 — Section lattices and excess contact at a doubled smooth hyperplane

**Status and scope.** This is one independent original-obstacle round for Boss1, RUN ultimate-boss1-20261129. The arbitrary-dimensional absolute and relative ordinary Morrison–Kawamata nef and movable domains and the two unmarked finiteness assertions remain open. The results below are partial theorem candidates. The original inputs are the mission and its two definition files, the obstacle packet, the RUN specification, the completed independent history, and the cited public literature.

Fix a smooth simply connected projective complex threefold \(X\) with \(K_X\equiv0\), \(\rho(X)=2\), an actual nef Cartier \(L\) with \(L^3=c_2(X)L=0,\ L^2\not\equiv0\), and a connected morphism \(f:X\to B=\mathbb P^1\) with smooth generic K3 fibre. In the assigned split ordinary branch the primitive geometric polarization \(h\) has square ten and the generic polarized K3 is an anticanonical section of the smooth constant \(V=V_5\), with hyperplane generator \(H\), \(H^3=5,\ -K_V=2H\). Fix a primitive degree-three presentation. At its unique simple volume-trace zero \(x=(t=0)\) suppose its equation is
\[
 Q=s^2+tq_1+t^2q_2+t^3q_3,\qquad D=(s=0)\text{ smooth},\qquad
 C=\operatorname{div}_D(q_1|_D)\in|2H_D|,\quad q_1|_D\ne0 .
 \tag{1}
\]
Here \(H_D=-K_D\), and \(q_i\in H^0(V,2H)\). The generic section is smooth. We retain the multiplicity-one valuation \(v=\operatorname{ord}_{X_x}\) of the original threefold throughout.

* In the local double-cover coordinates \(u^2=t b\), the restriction \(w\) of \(v\) cannot be the exceptional divisor of the first ordinary blowup of its centre in the smooth three-dimensional base. This holds at every closed point and at the generic point of a curve, for reduced or nonreduced \(C\). In the curve case the only possible centres are a line or a smooth conic. For the next ordinary blowup above such a curve, all conics and all lines with nonrational first tangent over \(\mathbb C(\Gamma)\) are excluded.
* For **reduced** \(C\), let \(b_p(z_1,z_2,t)\) be the critical-value germ defined in §6 at each singular point of \(C\). The exact reduced discriminant order is
\[
 \operatorname{ord}_x\Delta(Q)=47+
       \sum_{p\in\operatorname{Sing}C}\{\mu(C,p)+\mu(b_p)\}.
 \tag{2}
\]
A smooth hypersurface germ has Milnor number zero. An original model therefore requires \(\sum_p\mu(b_p)=157+\mu_X(x)-\sum_p\mu(C,p)\ge136+\mu_X(x)\). The order for an explicit family of actual primitive cubic arcs with a non-log-canonical first half-divisor is 63. Those equations fail the original volume and contact conditions.

## 1. Original Euler characteristics, trace and contact

Here is the reconstruction used in this round. Simple connectedness gives \(H^1(\mathcal O_X)=0\) and torsion-free \(H^2(X,\mathbb Z)\). A numerically trivial divisor has zero real first Chern class by Hodge index, hence is trivial by the exponential sequence. In particular \(K_X\simeq\mathcal O_X\) with generator \(\Omega\), and \(H^2(\mathcal O_X)=0\) by duality. Write \(F=f^*\mathcal O_B(1)\). The distinct nef boundary rays \(F,L\) span the nef cone in dimension two, so \(L+F\) is ample and \(L\) is relatively ample. A smooth K3 fibre gives \(c_2(X)F=24\). The restriction image has rank one and contains the primitive root \(h\) of the polarization on the given ray. Indeed \(h\) is invariant, \(\operatorname{Br}\mathbb C(t)=0\) gives its descent, and divisor closure on regular \(X\) extends it. Take a lift \(A_*\), and write \(F=eP\) for a generator of the rank-one kernel. Threefold Riemann–Roch gives \(\chi(P)=2/e\) and \(\chi(A_*+P)-\chi(A_*)-\chi(P)=5/e\). Thus \(e=1\). For any very ample \(T\), every vertical prime belongs to the one-dimensional kernel of \(M\mapsto TFM\). Distinct vertical primes have zero mutual \(T\)-intersection and cannot meet. Connectedness and primitivity of \(F\) now give one reduced integral prime per fibre.

If the primitive generator on the \(L\)-ray is \(L_0=mA_*+cF\), then \(\gcd(m,c)=1,\ m>0\). Cubic and \(c_2\) nullity imply \(A_*^3=-30c/m,\ c_2(X)A_*=-24c/m\). Integrality of \(\chi(A_*)=-7c/m\) and \(\chi(2A_*)=-44c/m\) gives \(m=1\). Thus every lift of \(h\) is \(A=L_0+nF\) and
\[
             \chi_X(kA)=n(5k^3+2k),\qquad n\in\mathbb Z.        \tag{3}
\]
Relative ampleness holds for every such \(A\). Relative vanishing \(R^i f_*\mathcal O_X(kA)=0\) for \(i>0,\ k>0\) also follows by ordinary Kodaira vanishing after a sufficiently positive base twist, Serre vanishing and Leray.

For the critical ideal \(J\) of \(df\), the map \(T_X\to I_J(2F)\) is surjective and has reflexive rank-two kernel \(E\), locally free off finitely many points. Integral reduced fibres give no divisorial part of \(J\). The Chern character computes \(\Delta(E)=4(c_2(X)-[J]_1)\), where \([J]_1\) is its effective curve cycle. Slice by a general smooth member of a large multiple of an ample \(T\), avoiding the nonfree points and meeting a fixed smooth K3 in a general curve of the complete restricted system (Serre vanishing). On that curve the K3 tangent bundle has semistable restriction by K3 tangent stability and Mehta–Ramanathan. Moriwaki's relative Bogomolov inequality for the sliced bundle over \(B\) gives \(\Delta(E)T\ge0\). Passing to \(L\) forces \([J]_1=0\), since each such curve is vertical with positive \(L\)-degree. The integral hypersurface fibres are consequently normal with isolated critical points. If \(c_3(X)\ne0\), the Lazić–Oguiso–Peternell theorem gives semiampleness of \(L\), and Oguiso's Picard-number bound for its resulting \(c_2\)-contraction requires \(\rho\ge3\). Thus the isolated zero scheme of \(df\), a section of \(\Omega_X^1(2F)\), has length \(-\int c_3(X)+2c_2(X)F=48\), the sum of the actual fibre Milnor numbers. [Moriwaki, Theorem A](https://arxiv.org/pdf/alg-geom/9612011) · [Lazić–Oguiso–Peternell, Theorem 1.3 and the following paragraph](https://arxiv.org/pdf/1601.01273) · [Oguiso](https://doi.org/10.1142/S0129167X93000248)

Let \(p:Z\to B\) be the total equation. Primitivity and the integral generic fibre give an integral Cartier hypersurface. Its dualizing line is \(p^*\mathcal O_B(1)\) by adjunction, and \(p_*\mathcal O_Z=\mathcal O_B\) by the equation sequence. Proper trace from a common resolution gives the regular section represented by the same rational \(\Omega\), with one simple zero. Over its complement \(\Omega\) generates the dualizing line. To recall the model comparison there, a local normalization function times the pulled-back volume is regular on the resolution and traces to a regular multiple of the generator, proving normality. All prime divisors on this part of \(Z\) have order zero for \(\Omega\) and therefore occur on smooth \(X\). Horizontal primes agree generically, and above each remaining base value the unique prime of \(X\) must occur since \(Z\) has a fibre divisor. The models agree in codimension one. The hyperplane's transform is relatively ample by (3); the relative section algebras of the ample lines agree by normal extension over codimension two and identify the models. At \(x\), (1) implies regularity of \(Z\) at the generic point of \(D\) since the first \(t\)-coefficient is nonzero there. The hypersurface is \(S_2\), hence normal here as well. For comparison, if \(q_1=s\ell\), the finite local operation \(tw=s,\ w^2+\ell w+q_2+tq_3=0\) has complete-intersection generator \(t\sigma_Q\), where \(\sigma_Q\) is the equation residue times \(dt\). Its algebra modulo the original ring is \(\mathcal O_D(-H)\), generated by \(w\) with the two annihilators \(s,t\) modulo the original ring. It would compare globally to \(X\) by the same argument after gluing. The equation sequence gives \(\chi_Z(H)=7\), and the quotient would add \(\chi_D(\mathcal O_D)=1\), contrary to (3). This recovers the Euler relevance of the normal branch.

The singular-member incidence of \(|2H|\) is a projective bundle on \(V\) by first-jet generation. A general Lefschetz pencil blows up a smooth axis of Euler characteristic \(-40\) by adjunction. Since \(e(V)=4\) (the split \(V_5\) has the four torus fixed points in its orbit description), the pencil has Euler characteristic \(-36\), giving \(48-(-36)=84\) simple nodal members. The reduced irreducible discriminant \(\Delta\) has degree 84 and the incidence is generically one-to-one over it. Wherever \(Z=X\), the local incidence ideal \((Q,Q_{z_1},Q_{z_2},Q_{z_3})\) eliminates \(t\) by the unit \(Q_t\) at each fibre singularity. Its length is the Milnor number of the fibre equation on smooth \(X\). Proper pushforward of this zero-dimensional complete-intersection pullback counts the reduced discriminant. Subtracting from the total cubic intersection \(3\cdot84\) gives
\[
             \operatorname{ord}_x\Delta(Q)=204+\mu_X(x),
             \qquad 0\le\mu_X(x)\le48.                            \tag{4}
\]
[Dubouloz–Kishimoto, §1 and Proposition 1](https://arxiv.org/pdf/1805.05679) · [SGA 7 II, exposé XVII](https://grothendiecksga.com/read/sga7/en/17-2.html) · [Fulton, §6.2](https://doi.org/10.1007/978-1-4612-1700-8) · [Eriksson, Theorem 1.1 and Corollary 1.2](https://arxiv.org/pdf/1106.3096)

## 2. The two lattices on the original base

Choose a hyperplane \(h_*\) nonzero at the generic point of the centre of \(v\) on \(D\). On \(B\setminus\{x\}\) take the actual line \(H\) on the identified models. Extend it to \(X\) by the closure of the divisor of \(h_*\) from that open, with coefficient zero at \(X_x\), identifying \(h_*\) as its rational section. This normalizes the lift \(A=L_0+nF\). For the valuation of a section of \(kH\) divide it locally by \(h_*^k\). The only vertical prime to test at \(x\) is \(X_x\). A section already regular in the common generic fibre extends as a section of \(kA\) over the local base precisely when this valuation is nonnegative, by normality of \(X\).

Set \(\mathcal M_k=p_*\mathcal O_Z(kH),\ \mathcal E_k=f_*\mathcal O_X(kA)\), for \(k=1,2\). Their generic fibres agree. The equation sequence gives \(\mathcal M_1=\mathcal O_B^7\) and presents \(\mathcal M_2\) as the quotient of \(\mathcal O_B^{23}\) by the subbundle \(\mathcal O_B(-3)\) generated by the primitive equation. Here \(h^0(V,2H)=23\) by restriction to a smooth anticanonical K3 and Kodaira vanishing. The relevant higher direct images on the equation vanish, including for the negative twist \(-H=K_V+H\) in degree one. Both \(\mathcal M_k\) are generated locally by ambient sections. Such sections have nonnegative valuation at the centre, so \(\mathcal M_k\subset\mathcal E_k\), with equality off \(x\). The latter sheaves are locally free by torsion-freeness on a smooth curve. Equations (3) and the actual Euler characteristics \(7,25\) of \(\mathcal M_1,\mathcal M_2\) give the local quotient lengths
\[
                    \ell_1=7(n-1),\qquad \ell_2=44n-25.          \tag{5}
\]
These equations use the same lift \(A\) and the original global smooth threefold.

For \(i\ge1\), let \(S_i(k)\subset\mathcal M_k/t\mathcal M_k\) be the reductions which admit a lift in \(\mathcal M_k\) of valuation at least \(i\). Diagonalize the inclusion of the two lattices over the local DVR. Each elementary exponent \(a_j\) contributes one to \(\dim S_i(k)\) exactly for \(i\le a_j\), since the valuation threshold \(i\) is \(t^i\mathcal E_k\). Thus \(\ell_k=\sum_{i\ge1}\dim S_i(k)\). Completion gives the same exponents and all finite-jet lifting conditions can be tested there. Reduction at \(t=0\) is the complete system on the double hyperplane \(2D\); in particular
\[
 0\longrightarrow H^0(D,(k-1)H_D)
  \xrightarrow{\ \cdot s\ }H^0(2D,kH)
  \longrightarrow H^0(D,kH_D)\longrightarrow0.                 \tag{6}
\]
This follows from the square-zero ideal of \(D\) in \(2D\) and \(H^1(D,(k-1)H_D)=0\). The restriction description also follows from the ambient equation sequences. The degree-two relation at this stage is \(s^2\), not an extra independent quadric section.

## 3. Volume, uniqueness and leading residues

Use \(s,z_1,z_2\) as local coordinates on \(V\), after a line trivialization. The implicit function theorem solves \(Q_s=0\) as \(s=\phi(z,t)\) with \(\phi(z,0)=0\). The one-variable Morse lemma with parameters, obtained by factoring \(Q-Q(\phi)\) as \((s-\phi)^2\) times a unit and taking its square root, gives
\[
 u^2=t b(z,t),\qquad b=-Q(\phi,z,t)/t,\qquad u|_{t=0}=s .
 \tag{7}
\]
Thus \(b(z,0)=-q_1|_D\) in the chosen chart. At a generic curve centre use the complete transverse local ring with residue field \(K=\mathbb C(\Gamma)\), keeping its parameter direction when computing the three-form. The same formal construction works there in characteristic zero. The order of \(\Omega\) on \(X_x\) is zero and \(v(t)=1\). On the prime \(D\) of \(Z\) the order of \(\Omega=t\sigma_Q\) is the positive multiplicity two, so \(v\) is exceptional over \(Z\) and has discrepancy \(-1\). On the smooth local base \(P\) of (7), \(w\) denotes its normalized restriction. The ramification law for the normal double cover with half-boundary on \((t b=0)\) gives
\[
   w(t)=1,\qquad w(b)=2A_P(w)-1,\qquad v(u)=A_P(w).              \tag{8}
\]
Indeed \(v(t)=e\,w(t)\) makes \(e=1\), and the log discrepancy upstairs is zero. The base branch is reduced in codimension one by normality of the displayed double-cover equation. For the pair with coefficient one on \(t=0\) and one half on \(b=0\), (8) gives log discrepancy \(-1/2\). Inversion of adjunction forces \((D,C/2)\) to be non-log-canonical at the centre. Also \(A_P(w)-w(b)=1-A_P(w)<0\), so the hypersurface divisor of \(b\) itself cannot be log canonical there. [Kawakita, Theorem](https://arxiv.org/pdf/math/0511254) · [Kollár–Mori, Proposition 5.20](https://doi.org/10.1017/CBO9780511662560)

We need to decide whether two terms of the same weight can cancel. In each of the blowup tests below, let \(a=A_P(w)\) and \(G=\operatorname{res}_w(b/t^{2a-1})\in\kappa(w)^*\). Then
\[
                  G\notin\kappa(w)^{*2}.                          \tag{9}
\]
Here the residue field is the actual one for the centre, including its possible finite extension of \(K\), before adjoining the double cover. To see this, pass to the \(t\)-chart with \(U=u/t^a\). At the generic point of the base exceptional divisor the new equation is \(U^2=b/t^{2a-1}\), étale on the special fibre there. If \(G\) were a square, its two distinct nonzero roots would give two normalized branches with \(t\)-order one. On either branch the residue form \(\Omega\) has order zero. In coordinates its order is \(1+(a-1)-a=0\), from \(t\), the Jacobian of the smooth-base blowups, and the denominator \(u\). For the ordinary point blowup use \(z_i=tZ_i\); for the ordinary transverse-curve blowup use \(z=tZ\) and an unscaled separating parameter on \(\Gamma\). For the further curve blowup treated in §5, a separable closed point on the first exceptional is blown up, giving one further power of \(t\) in the Jacobian.

For precision about local coordinates, these branches give **distinct algebraic divisorial valuations on the original function field**, even though (7) may have been written formally. One can use algebraic coordinates in the smooth ambient regular local ring at the centre, agreeing with the formal normal coordinate and the base coordinates to an arbitrarily large finite jet. At a generic curve, coefficients in the residue field lift to the local ring. Explicitly the exceptional coordinates in the displayed \(t\)-charts are fractions of regular parameters, powers of \(t\), and, at a second centre, its separable residue polynomial. Both putative valuations take positive integral values on the maximal ideal at the original centre. Approximation of a finite list of numerators and denominators modulo its \(N\)-th power therefore preserves any specified leading residues and finite values for \(N\) large. A lift of the nonzero root of \(G\) distinguishes the values of \(U\) minus that lift on the two branches. The residual free exceptional coordinates and, for a curve, a separating function on \(\Gamma\), give two algebraically independent residues on restriction to the algebraic function field. With \(v(t)=1\) the restrictions are divisorial by the transcendence-degree criterion. Equivalently one may compute on the explicit finite blowup charts after the same jet approximation. The volume order also survives restriction: \(dt\) wedged with differentials of two lifts of a separating residue transcendence basis has order zero on a characteristic-zero divisorial DVR, and the ratio of \(\Omega\) to this form has order zero in the above charts. Taking \(N\) larger also preserves the leading differential coefficients, since a derivative lowers ordinary vanishing order by at most one. On smooth \(X\) every divisor exceptional over it has positive order for its nowhere-vanishing volume. The only vertical order-zero prime above \(x\) is the single \(X_x\). Two different valuations are impossible. This proves (9) for the stated blowup tests. It is essential to use the original \(X\) here.

In the complete equation ring divide a local section by its fixed nonvanishing line trivialization and write it uniquely as \(g(z,t)+u h'(z,t)\). From (9) and \(U^2=G\) in the residue field,
\[
          v(g+u h')=\min\{w(g),\,a+w(h')\}.                      \tag{10}
\]
When both terms have equal value, their \(t\)-normalized leading coefficients lie in the two linearly independent summands of \(\kappa(w)(\sqrt G)\). Reduction at \(t=0\) gives \(g(z,0)\) as the section on \(D\). If that section is identically zero, \(h'(z,0)\) represents its coefficient in the first term of (6), up to the nonvanishing line trivializations.

## 4. The first blowup over a point

Suppose \(w\) is the ordinary blowup at \(p\in D\) in the smooth three-dimensional base. Thus \(a=3\) and \(w\) is ordinary order in \((z_1,z_2,t)\). For degree one, \(\dim S_1(1)=6\), the hyperplanes through \(p\). If \(v\ge i\), (10) implies \(\operatorname{mult}_p(g(z,0))\ge i\). Conversely, for \(i=2,3\), every hyperplane whose restriction to \(D\) has multiplicity at least \(i\) admits a lift with \(v\ge i\). Terms of degree less than \(i\) in \(g(z,t)-g(z,0)\) consist, up to the required order, of \(t\) times an affine linear function of \(z\) and a constant times \(t^2\). A correction \(t\) times an ambient hyperplane matches the constant and first tangential derivatives by first-jet generation on \(D\); \(t^2 h_*\) adjusts the remaining constant coefficient of \(t^2\). The \(u h'\) term already has weight at least three. In particular \(\dim S_2(1)=4\), since \(|H_D|\) has six sections and spans the three first-jet coordinates.

There is a blowdown \(D\to\mathbb P^2\) which is an isomorphism near the chosen \(p\). In the two-element-subset labelling of the ten lines, intersecting lines have disjoint labels. At most two lines contain \(p\). Pick an index omitted by their union; the four lines whose labels contain that index are disjoint and avoid \(p\), and their contraction is the indicated plane model. Let \(d\in\{2,3,4\}\) be the number of distinct directions from the image of \(p\) to the four general frame points blown up. The anticanonical plane cubics with multiplicity three at \(p\) are binary cubics in those directions, required to vanish at each of the \(d\) distinct directions. Their vector space has dimension \(4-d\). No nonzero such plane cubic has multiplicity four at \(p\). Accordingly (6) gives \(\dim S_3(1)=5-d\). For membership in \(S_4(1)\), \(g(z,0)\) would vanish to order four, forcing the original hyperplane to be \(c s\). Its coefficient of \(u\) at \(p\) is \(c\) in compatible trivializations, whereas (10) requires this coefficient to vanish. Thus \(S_4(1)=0\), and
\[
                    \ell_1=6+4+5-d\in\{11,12,13\}.              \tag{11}
\]
None satisfies (5). This applies also at intersections of lines and for nonreduced first branch \(C\). [Dolgachev–Farb–Looijenga, §2](https://math.uchicago.edu/~farb/papers/wiman.pdf)

## 5. A curve centre and the next transverse blowup

At its generic point a curve centre \(\Gamma\) requires \(C\) to contain \(\Gamma\) with multiplicity \(m\ge3\), since the smooth-surface half-divisor is log canonical generically for \(m\le2\). The five conic pencils \(F_i\) on \(D\) have sum \(2H_D\) and \(F_i C=4\) each. In plane notation they are \(J-E_i,\ 1\le i\le4\), and \(2J-\sum E_i\), with \(J\) the pullback of a line. Nefness gives \(F_i\Gamma\le1\), hence \(2H_D\Gamma\le5\). The embedded integral curve is a line or a smooth plane conic. At least one \(F_i\Gamma=1\), so also \(m\le4\). In particular any reduced \(C\) forces a closed point centre.

In the transverse regular local ring \(K[[z,t]]\), suppose first that \(w\) is ordinary order, so \(a=2\). For a base coefficient \(g\) having nonzero \(g(z,0)\) of transverse order \(j\), one has \(w(g)\le j\). Define
\[
 h_k(j)=h^0(D,kH_D-j\Gamma),\qquad T_k=\sum_{j\ge1}h_k(j).
\]
The two terms of (6), together with (10), give the capacity bound
\[
                 \ell_k\le T_k+a h_{k-1}(0)+T_{k-1}.             \tag{12}
\]
Indeed the projection of \(S_i(k)\) has dimension at most \(h_k(i)\), and its kernel has dimension at most \(h_{k-1}(\max(0,i-a))\). This argument imposes necessary conditions only, and does not presume that leading coefficients on \(\Gamma\) can all be lifted. The required section dimensions, terminated at the first zero, are as follows.

| \(\Gamma\) | \(h_1(0),h_1(1),\ldots\) | \(h_2(0),h_2(1),\ldots\) | \(T_1,T_2\) |
| --- | --- | --- | --- |
| line | \(6,4,1,0\) | \(16,13,9,4,1,0\) | \(5,27\) |
| conic | \(6,3,0\) | \(16,11,6,1,0\) | \(3,18\) |

For a line take \(\Gamma=E_1\) in a blowdown. The divisor \(H_D-E_1\) is the sum of the two nef pencils \(J-E_1\) and \(2J-\sum E_i\). Riemann–Roch and Kodaira vanishing therefore give the entries for \(2H_D-jE_1,\ j=0,1,2\), and \(H_D-E_1\). For \(H_D-2E_1\) the unique cubic is the product of the three lines joining the first frame point to the others. For \(2H_D-3E_1\) those three lines are fixed once by intersection, leaving \(H_D-E_1\); for \(2H_D-4E_1\) they are fixed twice and exhaust the degree. A further vanishing would require a degree-six plane curve with multiplicity at least seven at the first frame point. For a conic take \(\Gamma=J-E_1\) by symmetry of the pencils. The divisor \(H_D-\Gamma=2J-E_2-E_3-E_4\) is basepoint-free, and gives the nef Riemann–Roch computations through \(j=k\). The degree-one class \(H_D-2\Gamma\) has square \(-3\) and cannot be a line. The four lines with \(\Gamma E=1\) are fixed in \(2H_D-3\Gamma\), have total class \(2H_D-3\Gamma\), and exhaust it. For \(2H_D-4\Gamma\) those four lines are fixed twice, beyond its degree. This proves the table for all centres of the stated types.

Now \(\dim S_1(1)=5\) for a line and \(4\) for a conic, by the spans of the curves. In degree one (12) gives the respective upper bounds \(7,5\). The conic contradicts (5); a line requires \(\ell_1=7,\ n=2\). In degree two its upper bound is \(27+2\cdot6+5=44\), whereas (5) requires \(88-25=63\). This disposes of the remaining first ordinary curve blowup.

For the second blowup take the \(t\)-chart \(z=tZ\) of the first blowup. A finite closed point of its exceptional line over \(K\) has separable residue degree \(d\ge1\). The point at infinity meets the strict transform of \(t=0\), so blowing that point would give \(w(t)=2\). At a finite point the new exceptional has \(w(t)=1,\ a=3\). If \(g(z,0)\) has transverse order \(j\), put \(r=\operatorname{ord}_{(z,t)}g\le j\). Its first exceptional leading polynomial in \(Z\) is nonzero of degree at most \(r\). At the degree-\(d\) point it has zero order at most \(\lfloor r/d\rfloor\). After division by \(t^r\), terms involving \(t\) cannot cancel that nonzero pure transverse term on the first exceptional. Hence
\[
          w(g)\le G_d(j):=j+\lfloor j/d\rfloor .                 \tag{13}
\]
Apply the same projection and kernel bound as for (12), replacing each weight \(j\) by \(G_d(j)\). Summing the successive increments of \(G_d\) gives
\[
  \ell_k\le T_k+T_{k-1}+3h_{k-1}(0)
                    +\sum_{j\ge1}\{h_k(jd)+h_{k-1}(jd)\}.        \tag{14}
\]
Degree one gives \(5\le\ell_1\le13\) on a line and \(4\le\ell_1\le9\) on a conic, so (5) fixes \(n=2,\ \ell_2=63\). For a conic (14) gives at most \(2(18+3)+18=60\), already for the weakest bound \(d=1\). For a line with \(d\ge2\), it gives at most \(27+5+18+(9+1)+1=61\). The rational first direction on a line gives the larger bound \(82\) and is still open.

The purely rational-arithmetic verification of the table and these numerical bounds is [round021_interpolation.py](../../../research/workspaces/ultimate-boss1-20261129/independent/round021_interpolation.py). It row-reduces the plane jet conditions over \(\mathbb Q\) on a projective frame and checks all three point types. The geometric arguments above establish the ranges independently of that computation.

## 6. Residual discriminant for a reduced branch curve

This computation applies to (1) independently of the choice of \(w\). First recover the factor 47. A general pencil through \(s^2\) has second generator \(v_1\) whose restriction to \(D\) gives a smooth curve of genus six. The pencil's total space maps to \(V\) with point fibres off that axis and \(\mathbb P^1\) over the underlying axis. Its Euler characteristic is \(4-10=-6\). Its central support \(D\) has Euler characteristic seven, and away from that value a general pencil has only simple transverse nodal members. Indeed the non-Lefschetz locus in parameter space has codimension at least two, so projection from the fixed point permits a general line to avoid it elsewhere; the general axis is smooth transverse on \(D\), giving smooth total space outside the central value. If \(N\) is the number of other singular members, then \(-6=48+(7-24)-N\), hence \(N=37\) and the discriminant at \(s^2\) has multiplicity \(84-37=47\). Its first homogeneous form in the direction is the branch-curve discriminant: the restriction to \(D\) spans first jets, a singular branch direction can be perturbed to an arc of singular members by solving its normal critical equation and correcting the remaining jets, and the irreducible branch discriminant has degree 47. The last degree follows from a general pencil of genus-six curves on \(D\) with 20 base points: the blown-up surface has Euler characteristic 27, and \(27-2(-10)=47\). For the argument below the multiplicity 47 by itself suffices.

Use the parameter chart \(Q=s^2+r v_1\), with \(v_1\) free in the ambient section space, and
\[
                     \widetilde\Delta(r,v_1)=r^{-47}\Delta(s^2+r v_1).
\]
This is regular and has no divisor \(r=0\). In a chart about \(p\in D\), use (7) with the extra parameters \(v_1\), solving the normal critical equation before taking \(b\). For \(r\ne0\) the local singular incidence is exactly \(u=0,\ b=b_{z_1}=b_{z_2}=0\). The last three equations extend to \(r=0\) in the \((z,r,v_1)\) chart. At \(r=0\) they are the value and two derivatives of the restricted section on \(D\), up to signs. Since \(H^0(V,2H)\to H^0(D,2H_D)\) is onto and the latter spans first jets, their differentials in the \(v_1\)-parameters are independent. Their zero set is smooth of expected codimension near this fibre, with \(r\) a free local base coordinate and no component supported at \(r=0\). Hence these equations give the closure of the incidence from \(r\ne0\). The local descriptions agree on overlaps as that closure. Properness near the fibre follows equally by taking the closure of the incidence in \(V\) times the parameter chart; all possible limits lie on \(D\) and satisfy the three equations there.

Its pushforward divisor is \(\operatorname{div}\widetilde\Delta\). The cycles agree for \(r\ne0\) by the degree-one generic nodal incidence and have no additional divisor at \(r=0\). At the direction \(q_1\) with reduced \(C\) the incidence fibre is the finite set \(\operatorname{Sing}C\). Pull back by the actual graph \(r=t,\ v_1=q_1+tq_2+t^2q_3\). Smoothness of the generic section makes each resulting intersection isolated. The pulled-back incidence consists locally of the regular sequence \((b_p,\partial_{z_1}b_p,\partial_{z_2}b_p)\) in \(\mathbb C\{z_1,z_2,t\}\). Equivalently the graph equations on the smooth incidence give the same finite quotient. Proper pushforward and intersection with the graph give
\[
   \operatorname{ord}_x\Delta(Q)-47
       =\sum_{p\in\operatorname{Sing}C}
          \operatorname{length}\mathbb C\{z_1,z_2,t\}/(b_p,b_{p,z_1},b_{p,z_2}).
 \tag{15}
\]
The nonreduced-\(C\) case has a positive-dimensional central incidence and this length formula is not asserted for it.

Here is the local Milnor calculation, including special \(t\)-directions. The polar algebra \(\mathcal P=\mathbb C\{z_1,z_2,t\}/(b_{z_1},b_{z_2})\) is one-dimensional Cohen–Macaulay and finite flat over \(\mathbb C\{t\}\) because its special fibre has finite length \(\mu(C,p)\). On each normalized polar branch \(t=t(\tau)\), the chain rule gives \(db/d\tau=b_t\,dt/d\tau\). The image of \(b\) is nonconstant on each branch and vanishes at the central point; otherwise there would be singular generic members. Thus \(\operatorname{ord}_\tau b=\operatorname{ord}_\tau b_t+\operatorname{ord}_\tau t\). Sum with the generic multiplicities of the branches, using the one-dimensional intersection-length formula. The three lengths in \(\mathcal P\) are respectively the summand in (15), the Jacobian length \(\mu(b_p)\), and \(\mu(C,p)\). This proves (2), also when the polar scheme is nonreduced. It is the hypersurface case of the Lê–Greuel formula for a function and its isolated slice. [Greuel, §5](https://doi.org/10.1007/BF01352108) · [Teissier, *The Hunting of Invariants in the Geometry of Discriminants*](https://www.math.bgu.ac.il/~kernerdm/eTexts/Teissier_Hunting_of_Invariants_Geometry_of_Discriminant.pdf)

For the bound, write \(r_C\) for the number of components of reduced \(C\), \(g_i\) for their normalization genera and \(r_p\) for the number of local branches. It is connected by ampleness, has \(p_a=6\), and \(r_C\le H_D C=10\). The genus formula and \(\mu_p=2\delta_p-r_p+1\) give
\[
   \sum_p\mu(C,p)=2(5+r_C-\textstyle\sum_i g_i)-\sum_p(r_p-1)
        \le 11+r_C\le21,
\]
since connectedness requires \(\sum_p(r_p-1)\ge r_C-1\). Combining with (2) and (4) gives the stated lower bound \(136+\mu_X(x)\) for the sum of the surface-germ Milnor numbers.

In the equation trivialization of (1) the three low-order coefficient functions entering (15) can be calculated without constructing the whole discriminant. With all the right-hand terms restricted to \(s=0\), Taylor expansion of the normal critical equation gives
\[
 -b=q_1+t\left(q_2-\frac{(\partial_s q_1)^2}{4}\right)
   +t^2\left(q_3-\frac{(\partial_s q_1)(\partial_s q_2)}2
        +\frac{(\partial_s q_1)^2\,\partial_s^2q_1}{8}\right)+O(t^3).
 \tag{16}
\]
In particular at a singularity of \(C\), \(q_2(p)\ne(\partial_s q_1(p))^2/4\) makes \(b_p\) smooth and its extra \(\mu(b_p)\) zero. At the original valuation centre this inequality is impossible by (8) and the negative log discrepancy for \(b=0\). Although (1) is cubic, the critical section \(s=\phi(z,t)\) can have higher Taylor terms. Truncating (16) does not compute the length in (15) in general.

For a concrete cubic family, take \(p\) off the ten lines of \(D\), and let \(C\) be the sum of the fibres through \(p\) of its five conic pencils. All five conics are smooth, pairwise intersect only at \(p\), and meet with distinct tangents since two distinct pencils have fibre intersection one. Their sum is \(2H_D\). Hence \(p\) is the unique singular point, an ordinary quintuple point with \(\mu=16\) and with non-log-canonical half-divisor (ordinary surface blowup log discrepancy \(2-5/2\)). Lift its equation to \(q_1\), choose \(q_2\) in the open set just described, and take \(q_3\) general. The section map can be taken primitive of degree three by linear independence of the four coefficients, and smooth at \(t=1\) by Bertini and the free choice of \(q_3\). At the generic point of the central \(D\) the derivative in \(t\) is nonzero. Away from the central fibre the general choices give a smooth total hypersurface by Bertini with the \(q_3\)-terms, so these are normal global equation models. Formula (2) gives **exact contact 63**. For this first direction, any arc coming from the original \(X\) would instead require \(\mu(b_p)=141+\mu_X(x)\) and a higher point valuation. This example separates a genuine non-log-canonical direction on a cubic from the remaining simultaneous requirements.

## 7. Remaining mathematical test

The first curve case left by the finite calculations is a line \(\Gamma\), a **rational** tangent point \(Z=\alpha\in\mathbb C(\Gamma)\) on the first exceptional, and the ordinary blowup at that point. It requires \(a=3,\ w(t)=1,\ w(b)=5\), a nonsquare residue \(b/t^5\), and the **exact** lengths \((\ell_1,\ell_2)=(7,63)\). The present upper bound for \(\ell_2\) there is 82. Calculate the actual filtered restriction maps in (6) after \(z=t(\alpha+tZ')\), keeping the poles of \(\alpha\) and the first and second normal derivatives of the global \(q_i\). A local translation that only exists over \(\mathbb C(\Gamma)\) cannot be inserted as a global hyperplane section. This is a concrete place where the crude dimension capacity can overcount.

For reduced \(C\) the centre must be a point with \(A_P(w)\ge4\). Indeed the ordinary point blowup has relative canonical divisor twice its exceptional prime. Every other divisorial valuation centred at that point is exceptional over the smooth blowup with centre in that prime, hence has log discrepancy at least \(2+2=4\) over the original base. In particular the five-conic direction above fixes a single local length target. One can next test the point valuation with weights \((t,z_1,z_2)=(1,1,2)\), including the choice of its first infinitely near centre, against (5), (8), and (15). Higher point and curve valuations, excess intersection for nonreduced \(C\), reduced non-log-canonical central *surface* supports in place of \(2D\), and doubled singular hyperplanes are open. The round does not assert existence or exclusion of all cubic arcs satisfying the original hypotheses, nor any conclusion for the full cone conjecture.

The incoming independent journal is 53,309 bytes, SHA-256 fcf28e7a9cb5a42c7017bb8963dbc8654942482916212c3df807008f625ef046. The completed round 020 source is 31,261 bytes, SHA-256 62f7f232a931b4a9e3b12de34d2ed180950a7f54d788569dda9141c5d9b79484, and round 019 is 38,414 bytes, SHA-256 60c38fbfcb56c21a5b252bd0fcb67a008f9295322207d868c9487fc5c561388c. The interpolation evidence is 3,017 bytes, SHA-256 d58212b0513ebd2175ed06230b862daa8821ac9fcbc2f52127a31a878e430031.

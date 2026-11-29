# A change of the abelian-surface pencil on the banana threefold

Boss3 informed-b, actual round 009. Candidate for review by a different author. The all-dimensional absolute and relative A+B+C mission is **OPEN**.

On the diagonal small resolution of the self-product of a very general rational elliptic surface, we construct an elliptic translation that changes the common abelian-surface pencil. We compute its entire integral divisor action. Its iterates of the original fibre give primitive extremal movable rays with an exact absolute vertical cost and old generic determinants \(64n^2(16n^2-1)\). They converge projectively to the pullback of an ample class from a second fibration to \(\mathbb P^1\times\mathbb P^1\). Every neighbourhood of that pullback has infinitely many of these nonbig rays, in distinct orbits under the whole stabilizer of the old pencil (take \(n>0\)). The secant fibration has a different role. Its group over the dual plane is precisely the six deck permutations, and its full ray stabilizer preserves the old pencil up to base change. The new translation takes adjacent rays of the displayed sequence to one another. Absolute intersection heights reduce one stage over every old integral basis, every old Mordell–Weil translation and every power of the new translation to a finite test for each real positive-definite input. Strict stages terminate on rational classes. Exhaustion of the other mixed directions under the enlarged group remains open.

## 1. The threefold and its integral divisor coordinates

Let \(R\) be the blowup of the nine transverse base points \(b_1,\ldots,b_9\) of a very general pencil of plane cubics, \(H\) the line class, \(E_i\) the exceptional sections, \(F=3H-\sum E_i\), and \(j:R\to B=\mathbb P^1\) the associated elliptic surface. “Very general” allows the exclusion of a countable union of proper algebraic subsets of the irreducible space of pencils with two distinct ordered base points. The other seven points can be labelled in any order. There are twelve nodal and otherwise smooth fibres, all integral. Put
\[
 X=\mathrm{Bl}_{\Delta_0}(R\times_B R),\qquad
 p_1,p_2:X\to R,\qquad g=jp_1=jp_2,\qquad z=g^*\mathcal O_B(1).
\]
Write \(\delta\) for the strict diagonal divisor. The only singularities before the blowup are the twelve pairs of nodes with local equation \(xy=x'y'\). The blowup of the diagonal ruling plane is a smooth projective small resolution. Adjunction in \(R\times R\) gives \(K_X\sim0\). This is Bryan's simply connected Calabi–Yau threefold with \(h^{1,1}=20\). The surface fibres of \(g\) are irreducible and generically reduced since this holds before the small resolution. In particular every \(g\)-vertical prime is a whole fibre. [Bryan, arXiv:1902.08695v1, §5, especially Proposition 28](https://arxiv.org/pdf/1902.08695)

We use absolute Cartier \(N^1\) with its integral lattice. For this \(X\), the Picard group has the following integral presentation:
\[
 \operatorname{Pic}(X)=
 \big( p_1^*\operatorname{Pic}(R)\oplus p_2^*\operatorname{Pic}(R)
             \oplus\mathbb Z\delta\big)
       \big/\langle p_1^*F-p_2^*F\rangle
       =N^1(X)_{\mathbb Z}.                                             \tag{1}
\]
Here the direct sum in the presentation is formal. To prove generation, restriction to the actual generic fibre \(E^2/\mathbb C(B)\) is onto its Picard group by horizontal closure on the smooth source. Its kernel comes from vertical divisors, by subtracting the divisor of the same rational function. Similarly \(\operatorname{Pic}(R)\to\operatorname{Pic}(E)\) is onto with kernel \(\mathbb ZF\). The nonconstant \(j\)-invariant of \(E\) gives \(\operatorname{End}_{\bar k}E=\mathbb Z\) (geometric CM would give constant \(j\)). On \(E^2\) subtract the restrictions of a line bundle to the two axes via the zero section. A bundle trivial on the two axes corresponds by the dual elliptic curve and see-saw to an endomorphism \(E\to E^\vee\). The diagonal minus the two zero-axis divisors gives a generator up to sign. Thus the three summands generate on the actual generic fibre. Any relation first has zero diagonal coefficient by its mixed endomorphism. Restricting to the axes then leaves only two multiples of \(F\), with total coefficient zero since \(z\) has degree one on the curve of a pair of sections. This proves the presentation. It is free of rank 20. The numerically trivial Picard subgroup is zero by \(\operatorname{Pic}^0=0\) and torsion-freeness. [Milne, *Abelian Varieties*, 2 January 2022, §§2, 5, 9–10](https://www.jmilne.org/math/xnotes/AVs.pdf)

An ordered integral basis in everything that follows is
\[
  (p_1^*H,p_1^*E_1,\ldots,p_1^*E_9,\
    p_2^*H,p_2^*E_1,\ldots,p_2^*E_8,\delta).
                                                                            \tag{2}
\]
Eliminate \(p_2^*E_9=3p_2^*H-\sum_{k=1}^8p_2^*E_k-z\). On the geometric old generic fibre use the product principal polarization and let \(P(x)\) be the symmetric integral polarization matrix, extended real linearly. Its diagonal entries on \(p_i^*L\) are \(F\cdot L\) in slot \(i\) and zero in the other slot. For \(\delta\) its matrix is \((1,-1)^t(1,-1)\). The old fibre has matrix zero. The square of the restricted class is \(2\det P(x)\), by the intersection numbers of the two axes and the diagonal. Thus \(\det P\) is invariant under **all** pseudo-maps preserving the old pencil up to a base automorphism. Indeed the induced semilinear birational maps of abelian surfaces are isomorphisms and preserve these intersection numbers. For a map over the identity the old group is \(E(\mathbb C(B))^2\rtimes\mathrm{GL}_2(\mathbb Z)\), by the rigidity of abelian varieties. Each field map gives a pseudo-automorphism of \(X\). One justification for smallness of any birational self-map here is to resolve its graph. Pullbacks of the nowhere vanishing top form are proportional (birational invariance of global top forms on smooth projective models), and their divisors consist exactly of the exceptional primes of the respective morphisms, with positive coefficients. Hence both sides have the same exceptional primes. Strict transform preserves effectiveness, all section spaces and divisorial movability. [Milne, §§2–3](https://www.jmilne.org/math/xnotes/AVs.pdf)

Throughout, \(C_B(X)=\overline{\operatorname{Mov}}(X)\cap\operatorname{Eff}(X)\), where effectivity means finite positive real sums of effective Cartier divisors, with zero included. We always take closures in the absolute space in (1) unless another space is specified.

## 2. An elliptic fibration with a section on the diagonal

Let \(D_1=H-E_1,\ D_2=H-E_2\) and \(r_i:R\to\mathbb P^1\) be the two line rulings. Write
\[
 f=(r_1p_1,r_2p_2):X\longrightarrow Z=\mathbb P^1\times\mathbb P^1,\quad
 A=p_1^*D_1,\quad B'=p_2^*D_2,\quad v=A+B'.
\]
Use \(B'\) for the second divisor to distinguish it from the old parameter curve \(B\). Each ruling has fibre class \(D_i\) of \(F\)-degree two. For general lines \(\ell_i\) through \(b_i\), the strict transforms \(L_i\) are projective lines. The maps \(L_i\to B\) have degree two, with two simple branch values each. We take a general pair with disjoint branch values and avoiding the resolving centres. Existence for very general pencils also follows from the independent prescription below. Over the generic point of \(Z\), the fibre \(C\) is the fibre product of the two double covers of \(B\). Its degree-four field extension of the old parameter is biquadratic. It is smooth and geometrically connected since the two pairs of branch values are disjoint, and Riemann–Hurwitz gives \(2g(C)-2=-8+4\cdot2=0\). The map is surjective and has connected fibres by Stein factorization and normality of \(Z\). On the diagonal the map is birational onto \(Z\), since the two lines meet in one point and \(D_1D_2=1\). This supplies an actual rational section \(O\) of \(f\), with closure \(\delta\). Over the new field \(K=\mathbb C(Z)\) we use \(O\) as origin. Write \(h(x)=\deg(x|_C)\); thus \(h(z)=4,\ h(\delta)=1\), and \(h(p_i^*L)=2D_i\cdot L\).

Let \(\iota\) flip the second point in the biquadratic cover, and \(\iota_1\) flip the first. Each has fixed geometric points and hence is \(p\mapsto Q-p\) and \(p\mapsto Q_1-p\), respectively, where \(Q=\iota(O)\), \(Q_1=\iota_1(O)\) in this origin. Their product is a fixed-point-free involution and equals translation by a **nonzero point of order two**, \(Q-Q_1\). We use instead
\[
               \tau=[-1]_O,\qquad T=t_Q=\iota\circ\tau .               \tag{3}
\]
All three maps in (3) are defined over the new field. They induce actual pseudo-maps on the given \(X\); no extension as regular maps of its original nef marking is assumed.

**Lemma.** For a very general pencil with the two marked base points, \(Q\) has infinite order.

Here is a specialization with freely varying origin, including why it gives the stated quantifier. Fix the two base points and two distinct lines through them, intersecting at \(w\ne b_1,b_2\). On abstract lines choose any pair of degree-two maps to \(B\) with disjoint branch pairs. Their fibre product is a fixed smooth elliptic curve \(C_0/\mathbb C\) with a fixed deck reflection \(i\). Choose an unbranched point \(P\) of \(C_0\). Identify each source line with the prescribed plane line so that the corresponding coordinate of \(P\) goes to \(w\). On each plane line represent its map by two binary quadrics and multiply both by a linear form vanishing at the designated \(b_i\). At \(w\) the two pairs of binary cubics agree up to a common nonzero scalar since their parameter values agree. Rescale to make both values agree exactly. Each pair of matching restrictions extends to a plane cubic, by the exact sequence for the union of two lines with kernel \(\mathcal O_{\mathbb P^2}(1)\) after twisting by three. This constructs pencil restrictions for which \(O=P\). In any fixed origin on \(C_0\), the difference \(i(P)-P\) is a constant minus \(2P\). It attains points of infinite order with \(P\) in the indicated open set. The ordinary smooth fibres just prescribed and the diagonal section use only the two restrictions, irrespective of singularities elsewhere in a specializing plane pencil.

For each \(m>0\), on the open coefficient and line-pair family where these covers are smooth and disjoint, the equality \([m](i(P)-P)=0\) is a closed equalizer in the relative Jacobian. The construction shows its complement is nonempty even with the two lines and their marked base points fixed. Ordered plane cubic pairs through two fixed distinct points form an irreducible coefficient space. The complement therefore contains an open dense set of those coefficients for that fixed line pair. Intersect these sets over all \(m\), together with the usual open conditions on the pencil. For each such pencil the smooth special line pair already witnesses infinite order, so an equality on the generic fibre is impossible by specialization. Equivalently one can exclude, separately for each \(m\), the locus where the equality holds for all smooth line pairs; the dense open set just described avoids it. Changing coordinates moves the two specified points arbitrarily; the construction works on the irreducible incidence of pencils with two marked points (or use the line pair as an auxiliary parameter and project its nonempty open). This proves the very-general assertion. In particular it gives no claim about every exceptional pencil. There is no assumption of a Mordell–Weil rank involving the two commuting deck transformations.

For the actual vertical span \(W\) of \(f\), put
\[
 U_k=p_1^*E_k\quad(k\ne1),\qquad V_k=p_2^*E_k\quad(k\ne2),\qquad
 U=\sum_{k\ne1}U_k,\quad V=\sum_{k\ne2}V_k.
\]
Then
\[
 W=\langle A,U_k,B',V_k\rangle_{\mathbb R},\quad \dim W=18,\qquad
 N^1(X)_{\mathbb R}=W\oplus\mathbb R\delta\oplus\mathbb R z.             \tag{4}
\]
Indeed \(D_i,E_k\ (k\ne i)\) are nine independent classes spanning \(D_i^\perp\) on each surface. They are vertical, since the line through \(b_i,b_k\) has fibre components \(E_k\) and \(D_i-E_k\). The two subspaces are independent by (1), since their only possible common direction \(F\) has \(D_i F=2\). Restriction to the generic curve identifies the quotient by all vertical primes with \(\operatorname{Pic}(C)\otimes\mathbb R\) by horizontal closure and generic principal divisors. On \(C\), let \(M\) denote the degree-two bundle of the first projection to \(L_1\). Then \(z|_C=2M\) and \(O+\iota(O)\sim M\); we write Picard classes additively. Consequently
\[
                       (z-4\delta)|_C=2Q
                        \quad\text{in }\operatorname{Pic}^0(C).
\]
This class survives in the real vector space by the lemma. Together with degree one it gives quotient dimension at least two. The eighteen independent verticals prove equality throughout (4). This is about the absolute Picard quotient, not relative numerical equivalence.

## 3. The numerical action on the fixed small resolution

Define the integral class and integer functional
\[
 \begin{split}
 B_0&=4\delta-z+9(A+B')-U-V+2(U_2+V_1),\\
 c(p_i^*L)&=D_i\cdot L,\qquad c(\delta)=0 .
 \end{split}                                                            \tag{5}
\]
The functional respects (1). The complete action of the inversion in (3) is
\[
                         \tau^*x=x+c(x)B_0 .                             \tag{6}
\]
The deck \(\iota^*\) fixes every first-factor pullback and on the other generators is
\[
 \begin{split}
  \iota^*p_2^*L&=p_2^*\big((D_2L)F+(FL)D_2-L\big),\\
  \iota^*\delta&=p_1^*D_2+B'-\delta .
 \end{split}                                                            \tag{7}
\]
Equations (2), (5)–(7) give an integral column for each of the twenty basis elements and \(T^*=\tau^*\iota^*\). In particular they specify the full numerical change of marking.

For (7), \((j,r_2):R\to B\times\mathbb P^1\) is finite of degree two. No curve is contracted since every \(j\)-fibre is integral and has positive \(D_2\)-degree. The other-sheet involution of this finite double cover extends to the normal surface. The sum of a divisor and its involute is the pullback of its pushforward, whose two coefficients are obtained by intersection with the ruling fibres. Equality of \(r_2\)-values in the two factors of the original fibre product cuts out the diagonal and the graph of that involution. Each has multiplicity one at its generic point, and no entire old surface fibre is contained in the equality. Strict transform yields the second formula of (7).

For (6), \(\tau\) fixes the closure of its zero section and \(A,B'\). Over each of the eight indicated first ruling values the pullback of the corresponding base line has just two prime components, from \(E_k\) and \(D_1-E_k\). The old fibres of \(p_1\) are integral over the generic point of each such section of \(j\); there are no other divisorial components. The same holds for the second ruling. Inversion fixes each pair componentwise. One may check this on a general transverse slice fixing a value of the other ruling. This slice is a smooth K3 surface (verified below), so its birational involution is regular. Its zero section is fixed and meets exactly one of the two components in a smooth point of the elliptic fibre. Indeed on the diagonal the general line through the other base point meets the special ruling in a residual point, except for the line through both marked points, when the diagonal meets the exceptional component. The two intersections of the components are avoided at a general transverse slice. The unique component met is fixed, and so is the other. Thus \(\tau^*|_W=1\).

On the new generic curve, inversion sends every degree \(d\) line to \(2d[O]-L\). It follows that \(\tau^*z=8\delta-z+w\), \(w\in W\). Write \(w=w_1+w_2\) along the two groups of nine in (4). For a general line \(L_a\) of the first ruling, the surface \(S_a=p_1^{-1}(L_a)\) avoids the resolving nodes and is the base change of \(R\to B\) by \(L_a\to B\). It is a smooth double cover of \(R\) branched along two smooth elliptic fibres of \(R\to B\). Its canonical divisor is trivial by adjunction in \(X\). The double pushforward is \(\mathcal O_R\oplus\mathcal O_R(-F)\), giving \(H^1(\mathcal O_{S_a})=0\) by rationality and Serre duality. In particular this is a K3 surface. A pseudo-map over \(f\) restricts to a birational map of a general such slice, hence to an automorphism. Strict transform agrees with restriction since the small map and its inverse omit at most finitely many points of the general slice.

On \(S_a\) the restrictions of \(A,U_k\) vanish, \(B'\) is the new elliptic fibre, and the eight \(V_k\) are disjoint rational curves of square \(-2\). Each is the base change of an old section, hence isomorphic to \(L_a\). The zero curve \(\delta_a=\delta|_{S_a}\) is \(L_a\) on the diagonal, of square \(-2\). The required intersections on this surface are
\[
  B'\delta_a=1,\quad B'V_k=0,\quad
  \delta_a V_k=\mathbf 1_{k=1},\quad z\delta_a=2,\quad zV_k=2 .
\]
The indicator follows also from \(D_1E_k=\mathbf1_{k=1}\) on the original diagonal. Invariance of \((z,V_k)\) and \((z,\delta_a)\) under the surface isometry gives
\[
          w_2=18 B'-2V+4V_1 .
\]
Explicitly, the \(V_k\)-coefficient is \(-2+4\mathbf1_{k=1}\), and \(w_2\delta_a=20\) gives the fibre coefficient \(18\). The corresponding second-ruling slice gives \(w_1=18A-2U+4U_2\). Hence \(\tau^*z=z+2B_0\). Since \(\tau\) fixes \(W,\delta\) and \(c(z)=2\), (4) proves (6). In particular \(c(B_0)=-2\), checking involutivity on the entire lattice.

## 4. Exact fibre costs, a subgroup obstruction and a descent move

**Theorem 1.** Let \(z_n=(T^n)^*z\), \(n\in\mathbb Z\). In the integral basis (2),
\[
 \begin{split}
 z_n={}&(1-2n)z+8n\delta+(16n^2+2n)(A+B')\\
       &\hspace{17mm}-2n(U+V)+4n(U_2+V_1),\\
 P(z_n)={}&
     \begin{pmatrix}32n^2&-8n\\-8n&32n^2\end{pmatrix},
 \qquad
 \det P(z_n)=64n^2(16n^2-1).                                            \tag{8}
 \end{split}
\]
Each \(z_n\) generates a primitive extremal ray of \(C_B(X)\), is movable on \(X\), and is the pullback of a basepoint-free pencil on the marked target of \(T^n\). It has Iitaka dimension one and zero absolute volume. In the rational splitting \(N^1(X)=\mathbb R z\oplus(W+\mathbb R\delta)\) of the **absolute** old Picard quotient, write \(y_n=z_n-(1-2n)z\). The entire real vertical fibre above this projected point is
\[
                  y_n+t z\in C_B(X)\quad\Longleftrightarrow\quad
                          t\ge 1-2n \qquad(n\ne0).                      \tag{9}
\]
The inequality specifies a coefficient in the named complement; its numerical value changes with the complement.

For the calculation put \(S=T^*\), \(w_1=18A-2U+4U_2,\ w_2=18B'-2V+4V_1,\ w=w_1+w_2\). The map \(S\) fixes the first verticals and \(B'\), and sends \(V_k\) to \(B'-V_k\). It sends \(z\) to \(8\delta-z+w\). Put \(L_1=(-A+U-2U_2)/2\); the identity \(p_1^*D_2=z/2+L_1\) follows from (1). Then \(S\delta=3\delta-z/2+w/2+L_1+B'\) by (6)–(7). In particular \(Sw_1=w_1,\ Sw_2=24B'-w_2,\ 8L_1=32A-2w_1\). Substitution gives \((S-I)^2z=32(A+B')\) and \((S-I)^3z=0\). The binomial formula for all integer powers gives (8) directly, including negative \(n\).

The curve of a pair of old sections has \(z\)-degree one, so \(z\) and every \(z_n\) are primitive. An absolute effective class restricting to numerical zero on the old abelian surface is vertical. Indeed each effective summand of its restriction has nonnegative ample degree, and any nonzero effective divisor on that surface has positive ample degree. Only \(g\)-vertical primes can occur, all multiples of \(z\) by §1. This proves extremality of \(z\) even in the actual effective cone by applying the same degree test to both terms of any decomposition. The pseudo-map \(T^n\) preserves this cone and \(C_B\). Since \(z\) is a basepoint-free pencil with \(h^0(mz)=m+1\) for \(m\ge0\) by connectedness of the old fibres, strict transform gives the asserted movability and Iitaka dimension. For \(t\) above the stated threshold in (9), add a nonnegative multiple of \(z\). Below it, any such point of \(C_B\) would write \(z_n\) as its sum with a positive multiple of \(z\), contrary to extremality since \(P(z_n)\ne0\). The same extremality also rules out such a point in the actual effective cone. We make no claim that \(|z_n|\) is basepoint free on the original marking.

For every \(n\ne0\), \(P(z_n)\) is positive definite and has **no integral diagonal basis**. Up to a positive factor and a change of sign on one coordinate, it is \(\left(\begin{smallmatrix}a&1\\1&a\end{smallmatrix}\right)\) with \(a=4|n|\). The two coordinate axes are independent shortest directions of norm \(a\), since for squared Euclidean norm at least two the form has value at least \(2(a-1)>a\). An integral diagonal form with two independent shortest vectors must have both diagonal entries equal to the minimum. Its determinant would be \(a^2\), whereas ours is \(a^2-1\). Neither the rank-one nor the diagonalizable sector accounts for any nonzero point in (8).

Let \(\widehat J\) be the whole pseudo-group preserving the common old fibration up to a base automorphism. No finite collection of rational polyhedral subcones of \(C_B(X)\) and their \(\widehat J\)-translates covers all actual classes in **any** projective neighbourhood of \([v]\), even after adjoining any set of big classes and its translates. Indeed \([z_n]\to[v]\), and an ambient extremal ray contained in a finite generated cone in \(C_B\) must occur among its generators. The primitive rays of finitely many such cones supply only finitely many possible determinants under \(\widehat J\), by §1. The strictly increasing values in (8) for \(n>0\) exhaust that list at most finitely often. All these missed rays are nonbig. The limit \(v=f^*\mathcal O(1,1)\) is actually nef, semiample and nonbig of numerical dimension two since \(f\) surjects onto \(Z\). This obstruction concerns even the whole fibration stabilizer, whichever finite index group acts over the identity. It poses no obstruction for the group generated by \(\widehat J\) and \(\tau\) on the specific sequence (8).

There is an actual reduction beyond this sequence. The two linear functionals satisfy
\[
 c(x)=\frac{h(x)+P_{12}(x)}2,\qquad
 P(B_0)=\begin{pmatrix}16&-4\\-4&16\end{pmatrix}.                      \tag{10}
\]
Check on (2) using \(h(\delta)=1,\ P_{12}(\delta)=-1\). For any actual \(x\) with \(c(x)<0\), replacing \(x\) by \(\tau^*x\) decreases the old trace by \(32|c(x)|\) and subtracts a positive-definite matrix from \(P(x)\). The new matrix stays positive semidefinite by effectiveness on the generic abelian surface. One may choose any old integral basis and any old translations before the test, always applying the actual marking. If successive old basis reductions do not increase trace and a negative test is applied at each iteration, the number of such strict moves is finite on **integral** effective classes, and on a fixed rational class after clearing denominators. For (8), \(c(z_n)=2-4n\); for \(n\ge1\), one application of \(\tau^*\) gives \(\iota^*z_{n-1}\), which has the old trace of \(z_{n-1}\). Formula (8) identifies the translated sectors and (9) gives their exact vertical floor. Termination of these individual strict moves does not exhibit a finite effective cone of all terminal representatives. In particular no termination or uniform positive decrement on unrestricted real classes is used.

More generally, write \(N=S^2-I\). The action on (4) gives \(S^2|_W=1\) and \(Nx\equiv h(x)(-z+4\delta)\bmod W\): this is checked on \(z,\delta\) above. Hence \(N^2x=h(x)N^2z/4=32h(x)v,\ N^3=0\), by (8). Consequently
\[
                    S^{2n}x=x+nNx+16h(x)n(n-1)v .                      \tag{11}
\]
Every class of positive \(h\)-degree, including a whole marked cone point by point, has even translates tending projectively to \([v]\). This identity supplies exact transport, with no choice of an unidentified small model.

## 5. The secant stabilizer and the transported mixed germs

Let \(D=(\mathbb P^2)^\vee\). The three minors of the plane coordinates of the two points generate the relative diagonal ideal twisted by \(p_1^*H+p_2^*H\). This follows from the standard generators of the plane diagonal and the closed embedding \(R\hookrightarrow\mathbb P^2\times B\). As the resolution is the small blowup of that ideal, they give the morphism
\[
                 s:X\longrightarrow D,\qquad
                 u=s^*\mathcal O_D(1)=p_1^*H+p_2^*H-\delta .             \tag{12}
\]
On an old smooth cubic the map sends a pair to its secant, with tangents on the diagonal, and has degree six. For a general line avoiding the base points the restriction of the pencil defines a simply branched map \(\ell\simeq\mathbb P^1\to B\) of degree three. Restriction of cubics to a fixed line is surjective, giving general binary cubic pairs; four simple branch points occur on a nonempty open by the Wronskian test below. The Galois group is \(S_3\), and its connected ordered-pair Galois closure is the generic \(s\)-fibre \(C_s\) over \(K_s=\mathbb C(D)\). Riemann–Hurwitz gives \(2g-2=-12+4\cdot3=0\). No component of this general curve lies over a constant old parameter, since its intersections on the line are finite and it avoids the resolving centres. By Stein factorization \(s_*\mathcal O_X=\mathcal O_D\). In particular \(P(u)=\left(\begin{smallmatrix}2&1\\1&2\end{smallmatrix}\right)\), \(h(u)=3\), and \(u\) has absolute numerical dimension two.

**Theorem 2.** For a very general pencil,
\[
 \operatorname{PsAut}(X/D)=S_3,\qquad
 \operatorname{Stab}_{\operatorname{PsAut}(X)}(\mathbb R_{\ge0}u)
       =S_3\times\{\beta\in\mathrm{PGL}_3(\mathbb C):
                         \beta\{b_1,\ldots,b_9\}=\{b_1,\ldots,b_9\}\}.
                                                                            \tag{13}
\]
In the second factor the action is the diagonal lift of the plane projectivity. The deck permutations fix the old parameter \(t\) exactly. A plane projectivity acts on it through its projective action on the two-dimensional pencil. In particular the whole group in (13) is contained in \(\widehat J\).

First compute actual degree-zero bundles on \(C_s\). By horizontal closure every line bundle on \(C_s\) is the restriction of one on \(X\). The eighteen \(p_i^*E_j\) are \(s\)-vertical over the base lines \(b_j^\vee\), and so is \(u\). Quotienting (1) by these nineteen classes leaves generators \(H_1,H_2\) with \(3(H_1-H_2)=0\), since \(\delta=H_1+H_2\) there. Each \(H_i\) has degree two on \(C_s\), by projection to one of the three points. The group of actual degree-zero bundles is thus a quotient of \(\mathbb Z/3\). Let \(J_s\) be the Jacobian. For \(a\in J_s(K_s)\), translating an actual degree-two line bundle on the torsor changes it by \(\pm2a\), as seen geometrically, so \(2a\) is in that actual group. The alternating deck group acts freely, because all inertia groups at the simple branch points have order two. Its generator is translation by a \(K_s\)-rational point of order three, since a finite automorphism of an elliptic curve with nontrivial linear part has a geometric fixed point. Its double proves that the actual degree-zero subgroup is precisely this order-three subgroup.

We prove \(J_s(K_s)[2]=0\), including the genericity test. Quotienting by the alternating translations gives a double cover of the old \(B\) branched at the four critical values of the trigonal map. The induced degree-three isogeny of Jacobians identifies their 2-torsion group schemes. For a double cover branched at four distinct points, the three nonzero 2-torsion points correspond equivariantly to the three unordered partitions of the branch points into pairs: the difference of the two ramification points in one pair agrees up to sign with that of the other pair, and each difference has order two. This can also be seen by making one ramification point the origin, when the four ramification points become the four points of order dividing two. Simple critical points are in bijection with their branch values since a degree-three fibre cannot contain two double points. We need exclude a fixed partition of the four critical points of a general line over \(K_s\).

Use the line pencil \(Y=rZ\) and the following specialization of the two plane cubics, only for this monodromy test:
\[
        X_0^3+2X_0Z^2+YZ^2,\qquad Z(X_0^2+Z^2),
\]
where \(X_0,Y,Z\) are plane coordinates (the last letter here is a homogeneous coordinate). The map on the line is \((x^3+2x+r)/(x^2+1)\). For generic \(r\) it has degree three, and differentiating gives the four critical points
\[
                    x^4+x^2-2rx+2=0 .
\]
The map \(r=(x^4+x^2+2)/(2x)\) has degree four and has a triple pole at infinity and a simple pole at zero. Its monodromy therefore contains a 3-cycle, which acts without a fixed partition. This calculation takes place over \(\mathbb C(r)\), rather than a number field. It proves absence of rational 2-torsion for the general plane pencil by the following specialization argument.

For any pair of cubics the coefficients \(a,b,c,d,e\) of its Wronskian quartic on this affine line pencil are polynomials in \(r\) of uniformly bounded degree. On the open locus of generic simple roots and \(a\ne0\), the three pairing quantities \(a(x_1x_2+x_3x_4)\) and its two analogues are distinct. Their monic cubic is
\[
 t^3-ct^2+(bd-4ae)t+4ace-ad^2-b^2e .
\]
A rational root over \(\mathbb C(r)\) must be a polynomial in \(r\) by integrality and has degree bounded by the largest degree of the displayed coefficients, by comparing leading degrees. The condition of having such a root is closed in the coefficient parameters. Indeed introduce its bounded coefficient list and a homogenizing scalar \(w\) in a projective space, impose the homogenized cubic identically in \(r\), and project this closed incidence. At \(w=0\) the root polynomial cubed vanishes identically, forcing all projective coordinates zero. Our special pair lies outside this closed set, so the property holds on a nonempty Zariski open of plane pencils. A rational partition on the whole dual plane would give a rational partition on this general member of the chosen one-dimensional line family. More explicitly the three partitions form a finite étale cover of the smooth simple-branch open in the dual plane. A rational section of a finite étale cover over a normal integral base extends to that open, as its degree-one component is finite birational and the base is normal. Restrict the section to the fixed line family, whose generic point lies in that open for the pencils under consideration. This contradicts the quartic test.

Since \(2J_s(K_s)\) lies in the explicit order-three subgroup and \(J_s(K_s)[2]=0\), we have \(J_s(K_s)=\mathbb Z/3\). The geometric automorphisms of its elliptic curve fixing the origin are \(\{\pm1\}\) for the general pencil here. To verify the latter genericity separately, choose any complex elliptic curve \(E_0\) of \(j\ne0,1728\) and a subgroup of three translations. Its quotient by inversion is a projective line; its quotient by the subgroup generated by inversion and the three translations is also a projective line. The resulting degree-three map has four simple branch values and Galois closure \(E_0\). Present this map by two binary cubics and extend them to plane cubics along a fixed line. Thus the open smooth family can have \(j\ne0,1728\) at that line; this is a nonempty open condition. Over \(K_s\), any automorphism of the torsor induces a group automorphism of its Jacobian and the kernel consists of translations by \(J_s(K_s)\). The six actual permutations already realize each possibility. This proves the first assertion in (13), using the actual Jacobian of the secant fibration rather than assuming that every element of a finite stabilizer fixes \(t\).

It remains to determine base changes. The prime base curves over whose general points two or more distinct prime divisors of \(X\) lie are exactly the nine \(b_i^\vee\). For each such line they include \(p_1^*E_i,p_2^*E_i\), distinct primes. Away from these nine lines the trigonal map has degree three. The map \((s,g)\) has finite fibres there. For fixed \((\ell,t)\), the corresponding cubic is integral and meets \(\ell\) in a finite scheme. The only possible exceptional curve lies over a pair \((n,n)\) of nodal points. On it \(s\) parametrizes the lines through \(n\) with degree one: the two local plane coordinate differences generate the relative diagonal ideal near \(n\) (the blowdown \(R\to\mathbb P^2\) is an isomorphism there), and their ratio is precisely the projective direction on the exceptional line. Thus there is no extra curve over a fixed \((\ell,t)\).

For a general pencil the locus of basepoint-free restrictions with cyclic degree-three monodromy is at most finite in \(D\). Over \(\mathbb C\) a cyclic degree-three map of projective lines is \(x\mapsto x^3\) up to source and target coordinates. Its orbit has dimension at most five in the seven-dimensional space of degree-three maps, since the two projective-linear groups have total dimension six and there is a one-dimensional simultaneous scaling stabilizer. At each given line the pair of restrictions is an arbitrary first and second binary cubic, so this codimension bound pulls back to the plane-pair parameter space. Adding the two parameters for the line gives incidence dimension at most that of the plane-pair space. The generic fibre of its projection is at most zero-dimensional (or empty), as claimed. At the generic line of any remaining base curve the ordered-pair covering is connected, since a transitive noncyclic subgroup of \(S_3\) is \(S_3\). This argument can be made over the algebraic closure of the base curve's field using the same characteristic-zero calculation. Each one-dimensional component of the fibre must dominate \(B\) by the finiteness just proved. Connected ordered-pair monodromy then supplies just one such component. This proves the desired intrinsic description of the nine lines.

A pseudo-map fixing the ray of \(u\) fixes \(u\) on the lattice and in \(\operatorname{Pic}\) by (1), hence induces an automorphism of the dual plane by its section ring. It permutes the just-determined divisorial locus, since small maps and their inverses preserve all prime divisor valuations. The dual projectivity \(\beta\) therefore permutes the nine points. Conversely any such \(\beta\) preserves the original pencil, as the vector space of cubics through the complete intersection of two cubics is exactly their two-dimensional span. It lifts diagonally to \(R\times_B R\) and regularly to \(X\) by preservation of the diagonal ideal. Removing this action leaves a map over \(D\), covered by the first part of (13). The diagonal projectivities commute with all six deck permutations, as is seen on the dense open of three distinct collinear points. The projectivity group of the nine points is finite: its permutation kernel fixes four in projective general position and is trivial. This proves (13) without needing the generic absence of accidental symmetries of the nine points.

The secant point is an actual chart in this analysis. For clarity, a direct local argument recovers the marked chart used from round 008. In (1) the eighteen \(p_i^*E_j\) and \(u\) are independent over \(\mathbb R\) by the rank-one quotient computed above. They span the hyperplane of classes of degree zero on the generic \(s\)-curve. If \(w\) is any rational vector in that hyperplane, express it as a rational signed sum of vertical primes. Each negative prime is dominated by the pullback of an effective plane divisor through its centre with large multiplicity. Taking common degrees shows \(u\pm\epsilon w\) are actually effective for all sufficiently small positive rational \(\epsilon\). Apply this to a basis of a complement to \(\mathbb Ru\) in the hyperplane and take also \(u+\epsilon H_X\) for one very ample \(H_X\). The resulting finite rational effective cone contains the degree-nonnegative half of a whole neighbourhood of \(u\), by the convex hull of opposite basis points in the hyperplane and the point strictly above it. All closed movable classes have nonnegative generic curve degree. On this one effective cone, absolute threefold good models and Li–Zhao's common-model subdivision give the closed movable germ as finitely many effective rational polyhedral pieces, each nef on its specified small marking. Precisely, pick a relatively open subdivision piece meeting the closed movable cone. Its effective perturbation has a small weak model by the movable factorization lemma. The same marking is weak on the piece, so closure and effectivity of the containing cone put its closure in the effective movable cone. Conversely every movable point of the effective cone belongs to such a piece. The nef intersection on the original marking is rational polyhedral by their Theorem 2.8. Here good models are used in absolute dimension three. [Li–Zhao, arXiv:2206.13701v8, Lemma 2.3, Theorems 2.7–2.8 and the proof of Lemma 5.2(1)](https://arxiv.org/html/2206.13701v8) · [Gachet–Lin–Stenger–Wang, arXiv:2406.07307v2, §4 and the dimension-three statement](https://arxiv.org/pdf/2406.07307v2)

Using (11) and \(h(u)=3\), the points \(S^{2n}u\) approach \([v]\) projectively. At every one of them the transform of the above finite chart gives a full effective movable germ on the transported small markings. Thus one finite chart, with the actual new transitions (3), supplies infinitely many marked mixed germs approaching the same two-ruling boundary as (8). Formula (13) explains why the secant stabilizer alone supplies none of these changes of the common pencil. Nor do the individual germs prove they exhaust a neighbourhood of \([v]\).

## 6. Real translation reduction and a finite test over every old integral basis

Write \(a=\operatorname{tr}P(x),\ b=P_{12}(x),\ d=h(x)\). First fix \(x\). By (7) the old generic matrix of \(\iota^*x\) has the same diagonal and opposite mixed entry; its new degree is still \(d\). Equations (6) and (10) therefore imply, for all \(n\in\mathbb Z\),
\[
 \begin{split}
 h(S^n x)&=d,\qquad P_{12}(S^n x)=b-2nd,\\
 P_{ii}(S^n x)&=P_{ii}(x)+8(n^2d-nb)\quad(i=1,2),\\
 \operatorname{tr}P(S^n x)&=a+16(n^2d-nb).
 \end{split}                                                           \tag{14}
\]
The first step has diagonal increment \(8(d-b)\), and summing it gives the formula. For **every real effective class** \(d\ge0\). When \(d>0\), choose the integer \(n\) closest to \(b/(2d)\); this minimizes the old trace on the entire cyclic orbit in one step and gives \(|P_{12}(S^nx)|\le d\). When \(d=0\), positivity of the traces for both signs of \(n\) forces \(b=0\). In particular this reduction applies to arbitrary mixed, nonbig actual classes without any finite-generation assumption.

Trace positivity applied to \(y+t z\) gives a uniform necessary lower bound for the absolute vertical coefficient of every real class over the specified actual Picard projection:
\[
  4t\ \ge\
    \sup_{k\in\mathbb Z_{\ge1}}
       \left(\frac{|P_{12}(y)|}{k}-\frac{\operatorname{tr}P(y)}{16k^2}\right)
       -h(y).                                                          \tag{15}
\]
Indeed \(P\) and its trace do not change upon adding \(tz\), while \(h\) increases by \(4t\). For \(b=0\) the supremum is zero when \(a\ge0\). For \(b\ne0\) it is achieved at one of the integers immediately on either side of \(a/(8|b|)\), clamped to at least one, by differentiating on the positive real line. This bound is exact in (9): for \(z_n\) the maximizing \(k=|n|\) gives \(d=4\). The stronger positive-semidefinite matrix conditions in (14) are also necessary for actual effectivity. Outside the identified family, sufficiency of (15) or these matrix conditions is not asserted.

We next allow an arbitrary old change **before** the new translation. The following calculations give a finite procedure to minimize the trace in one such stage on every real point with \(P>0\). Use \(O_0=E_9\) as the origin on the old elliptic surface, and
\[
  \Lambda=(O_0,F)^\perp\subset\operatorname{Pic}(R),\qquad
  \langle m,n\rangle=-m\cdot n .
\]
The span of \(O_0,F\) is unimodular, and its complement is positive definite with the displayed sign by surface Hodge index. Each old section point indexed by \(m\in\Lambda\) has class \(O_0+m+\tfrac12\|m\|^2F\). Indeed restriction modulo \(\mathbb ZF\) gives every actual generic degree-one line as in §1. It is a point of the generic elliptic curve, hence extends to a section. Its self-intersection is \(-1\) by adjunction. The degree-zero group is exactly the lattice \(\Lambda\), with group law addition via generic restriction. The class of \(D_i\) has the form \(2O_0+\eta_i+2F\), where \(\eta_i\in\Lambda\), since \(D_iO_0=0\). Its two lattice vectors have Gram matrix
\[
                  (\langle\eta_i,\eta_j\rangle)=
                     \begin{pmatrix}4&3\\3&4\end{pmatrix}               \tag{16}
\]
by \(D_i^2=0,\ D_1D_2=1\). Use the componentwise inner product on \(\Lambda_{\mathbb R}^2\), also denoted \(\langle\, ,\,\rangle\).

The following three coordinates encode the **absolute** class: its old matrix \(P\); its two generic degree-zero coordinates \(m=(m_1,m_2)\); and \(k=x\cdot\sigma\), where \(\sigma=(O_0,O_0)\) is the old zero-pair section. Explicitly, with \(b=P_{12}\) and \(a=\operatorname{tr}P\), formula (1) gives
\[
 x=p_1^*((P_{11}+b)O_0+m_1)+p_2^*((P_{22}+b)O_0+m_2)
                   -b\delta+(k+a+b)z.                                  \tag{17}
\]
To see the coefficient of \(z\), restriction to \(\sigma\) gives degrees \(-1\) for each \(p_i^*O_0\) and for \(\delta\) (first restrict the diagonal to \(p_2^{-1}(O_0)\simeq R\)), zero for \(p_i^*m_i\), and one for \(z\). In these coordinates
\[
                  h(x)=4k+4a+3b-2\langle\eta,m\rangle,\qquad
                    \eta=(\eta_1,\eta_2).                               \tag{18}
\]
This follows from the degrees in §2 and \(D_i\cdot m_i=-\langle\eta_i,m_i\rangle\).

Write any old map over the identity of \(B\) as \(\gamma(v_0)=Gv_0+w\), with \(G\in\mathrm{GL}_2(\mathbb Z)\), \(w\in\Lambda^2\) and \(v_0\) the old group variable. For \(x'=\gamma^*x\) the exact changes are
\[
 \begin{split}
 P'&=G^tPG,\qquad m'=G^t(m-Pw),\\
 k'&=k-\langle m,w\rangle+\tfrac12\langle w,Pw\rangle .
 \end{split}                                                           \tag{19}
\]
For the old surface translation by a section \(w\), pullback sends the section indexed by \(s\) to that indexed by \(s-w\). The section formula above therefore sends \(l O_0+m_0+b_0F\) to
\[
  lO_0+(m_0-lw)+
     \big(b_0-\langle m_0,w\rangle+l\|w\|^2/2\big)F .
\]
For the diagonal its translated strict transform is the graph of addition by \(w_1-w_2\) in the second coordinate. Its old restricted mixed matrix is unchanged and its two degree-zero parts are \(-(w_1-w_2)\) and \(w_1-w_2\), by restriction to the axes. Restricting the translated graph to \(p_2^{-1}(O_0)\) gives the section \(-(w_1-w_2)\) on \(R\), so its \(k\) increases by \(\|w_1-w_2\|^2/2\). This calculation also works for the identity graph, by restriction of its line bundle. There is no singularity of the small resolution along the zero section. Together these generator calculations prove (19) for translations. For \(G\), pullback of degree-zero lines acts as \(G^t\) on the product dual. The polarization lifts generated by the two origin-axis divisors and the diagonal are symmetric, and any actual symmetric bundle of numerical class zero here would be an element of order dividing two in the torsion-free \(\Lambda^2\). Thus no degree-zero correction occurs for \(G\). Finally \(G\) fixes the pair of zero sections and is regular with regular inverse near it. The smooth group locus of the semistable elliptic surface is a group scheme over \(B\), including at each nodal fibre, and \((R^{\rm sm})^2/B\) is unaffected by the small resolution. Hence \(k\) is fixed by \(G\). These arguments prove (19) including its absolute coefficient. [Schütt–Shioda, arXiv:0907.0298v3, §§6–8, 11](https://arxiv.org/pdf/0907.0298) · [Conrad, *Modular curves and rigid-analytic spaces*, Appendix B, Theorem B.2.6, with the relatively ample zero section on integral fibres](https://math.stanford.edu/~conrad/papers/genpaper.pdf)

Suppose \(P>0\). Write \(a_G=\operatorname{tr}(G^tPG)\), \(b_G=(G^tPG)_{12}\), \(\|w\|_P^2=\langle w,Pw\rangle\), and put
\[
 K_0=4k-2\langle m,P^{-1}m\rangle,\qquad
 q_G=P^{-1}m-G\eta/2 .
\]
Substitution of (19) into (18) and completion of the square give, **for each** \(w\),
\[
 h(\gamma^*x)
       =K_0+2a_G+2\|w-q_G\|_P^2.                                      \tag{20}
\]
Indeed \(\langle G\eta,PG\eta\rangle=4a_G+6b_G\) by (16). This cancels all residual mixed terms in the square. In particular the minimum over \(w\) is
\[
 H_G=K_0+2a_G+2\operatorname{dist}_P(q_G,\Lambda^2)^2 .
                                                                            \tag{21}
\]
Only the last distance involves a lattice search, and it depends on \(G\) only modulo two. There are at most six such distances, corresponding to \(\mathrm{GL}_2(\mathbb F_2)\). For a fixed positive definite \(P\) each minimum is attained, and a known candidate, for example \(w=0\) after subtracting an integral part of \(q_G\), bounds a finite ellipsoid search. This pays an actual absolute height over all old Mordell–Weil translations.

After an old basis minimizing \(a\) has been chosen, an effective \(x\) is terminal for one old move followed by an arbitrary power of \(T\) precisely when
\[
   a\ \le\ a_G+16\min_{n\in\mathbb Z}
                     (n^2H_G-nb_G)\qquad
               \text{for every }G\in\mathrm{GL}_2(\mathbb Z).            \tag{22}
\]
Use a nearest integer to \(b_G/(2H_G)\) if \(H_G>0\). If \(H_G=0\), then \(b_G=0\) by (14) applied to a minimizing \(w\); the minimum is zero. To prove equivalence, the trace and mixed entry after the old change depend only on \(G\). For every \(n\), the coefficient \(16n^2\) on the new degree is nonnegative, so the same minimizing lattice vector in (21) works for all \(n\). This is a simultaneous test over the full actual old over-identity group, followed by every iterate of the new translation.

Only **finitely many bases need examination at each real \(P>0\)**. If \(a_G\ge-2K_0/3\), then \(H_G\ge K_0+2a_G\ge a_G/2\ge|b_G|\). Such a basis has cyclic minimum \(a_G\ge a\). For the remaining bases the sum of the two \(P\)-lengths squared of the integral basis columns is bounded above by \(-2K_0/3\); since \(P>0\), these columns form a finite effectively enumerable set. Old trace minimization itself has the same finite enumeration using the starting trace as an upper bound. These arguments also compute the smallest trace of one such stage and an actual transformation attaining it. On compact families with a positive lower bound on the least eigenvalue of \(P\), bounded \(-K_0\), and bounded translation-reduced \(P^{-1}m\), the integral bases and the lattice candidates can be chosen from fixed finite sets. For the latter assertion reduce \(q_G\) modulo the lattice and use uniform upper and lower bounds on the eigenvalues. The number of relevant translation powers need not be uniformly bounded if \(H_G\) approaches zero.

Each strict stage followed by another old basis reduction decreases a nonnegative integer trace on integral actual effective classes, so interleaving the moves terminates after finitely many strict stages. For rational classes use one common denominator once, since every action is integral. If a positive-definite class reaches the rank-at-most-one locus one may use that already analysed sector (or stop the positive-definite algorithm there); the trace cannot strictly decrease infinitely often in either case. For real points (14), (20)–(22) give exact one-stage minimization. They do not establish termination of successive stages for arbitrary real points, finite rational polyhedrality of terminal classes, or coverage of all lower-rank limits.

There is a uniform lower bound for the absolute offset \(K_0\) which survives loss of positive definiteness. Let \(R_\Lambda\) be the ordinary Euclidean covering radius of \(\Lambda\) in its positive surface form. Round the two components of any vector separately. Since \(\lambda_{\max}(P)\le a\),
\[
 \operatorname{dist}_P(q,\Lambda^2)^2\le 2R_\Lambda^2a,\qquad
                   K_0\ge -(2+4R_\Lambda^2)a .                         \tag{23}
\]
The second inequality follows by taking \(G=I\) in (21) and \(H_I\ge0\). This applies to all real actual effective classes with \(P>0\), independently of translation reduction. The scalar \(K_0\) is invariant under the entire old over-identity group by (19). In particular, after old trace reduction all bases requiring a strict-move test in (22) have trace bounded by the fixed multiple \(2(2+4R_\Lambda^2)a/3\). The number of integral columns within that bound can still increase without bound as the smaller eigenvalue tends to zero.

For actual rank-one classes, \(\ker P\) is rational and \(m\in\operatorname{im}(P:\Lambda_{\mathbb R}^2\to\Lambda_{\mathbb R}^2)\). To verify this, restrict any finite effective expression to the old generic fibre. Each integral summand is positive semidefinite by translation of effective divisors on the abelian surface; the nullspace of the sum is the intersection of the summands' nullspaces. For rank one every nonzero matrix has the same rational null line. Put that line on a coordinate axis by an integral basis change. Each actual summand has no mixed polarization, so its actual line splits as the exterior product of its two restrictions, by the see-saw description in §1. A nonzero section on a product forces the degree-zero factor be trivial, proving the assertion and its real conic version. Rank zero actual effective classes are vertical by §4. In rank one (20), (21), and (23) hold with \(P^{-1}m\) replaced by the Moore–Penrose solution \(P^+m\). Any solution of \(Pq=m\) gives the same squared seminorm and distance modulo the kernel. The projected lattice is discrete because the kernel of the numerical matrix is rational and the component lattice has finite rank. Thus the minimum is attained even in rank one. Finiteness of the list of actual integral bases in (22) was proved for positive-definite \(P\). The offset estimate itself is uniform up to rank one; no bound on the inverse of the smaller eigenvalue was used in (23).

There is also a geometric description at the other degeneracy. In the entire closed movable cone the face cut out by \(h=0\) equals
\[
             \overline{\operatorname{Mov}}(X)\cap\{h=0\}
                    =\mathbb R_{\ge0}A+\mathbb R_{\ge0}B'.               \tag{24}
\]
Indeed the linear formula (14) preserves the closed movable cone and its traces are nonnegative, by continuity from actual moving classes. Thus \(h=0\) forces \(b=0\). In (4) only \(\delta\) has nonzero mixed entry; in the span of \(W,z\) only \(z\) has nonzero \(h\)-degree. So \(x\in W\). Its restriction to each of the two very general K3 slices of §3 is nef. For this last assertion approximate \(x\) by finite sums of moving classes. There are countably many chosen systems; their base loci have dimension at most one, and each meets a very general slice in at most finitely many points. The restricted systems are moving on the smooth surface and hence nef. Taking the limit proves the claim for \(x\). Write its second set of nine coordinates as \(lB'+\sum v_k V_k\). On \(S_a\) the two effective fibre components \(V_k\) and \(B'-V_k\) have intersection with \(x\) summing to zero. Their individual intersections vanish by nefness, giving \(-2v_k=0\). The zero section then gives \(l\ge0\). The other slice proves the same for the first set. The reverse inclusion holds because both base pencils are globally generated. In particular this *closed* face is entirely actually effective, even at its two outer rays.

If a bounded family of marked representatives has \(h\) tending to zero, every closed-movable limit is in (24). If only finitely many old changes of marking are needed on that family, the corresponding limits lie in the finitely many transported copies of (24). This does not prove coverage of their full neighbourhoods by old translates, as (8) illustrates. For \(d>0\), minimizing (14) at a nearest integer and using trace positivity yields the useful estimate \(b^2\le ad/4+d^2\), since the integer minimum lies at most \(4d\) above the continuous minimum. The ratios \(b/d\) can nevertheless diverge in a bounded, uniformly positive-definite matrix slice as \(d\to0\); normalize the classes in (8).

Finally, in (22) for **fixed actual** \(G,w,n\) the inequality is
\[
 a(x)\le a(\gamma^*x)+16\{n^2h(\gamma^*x)-nP_{12}(\gamma^*x)\},         \tag{25}
\]
a homogeneous rational linear inequality on \(N^1(X)_{\mathbb R}\), as (17)–(19) or the group actions show. Expressions with \(P^{-1}\), a distance minimum, or a nearest integer are ways to find the required actions; none is asserted linear jointly in \(x\). On compact positive-definite regions after old basis and translation reduction, the basis and actual lattice-vector searches above are uniform. If in addition the relevant positive minima \(H_G\) have a common positive lower bound, the nearest integers are bounded as well, and (22) amounts on this region to finitely many actual tests (25). For lattice vectors outside the finite candidate set, their larger \(h\) gives weaker tests for every \(n\); for \(H_G=0\), (24) identifies the exact limiting face but does not give the same bound on nearby powers. A finite family of linear tests on a region does not by itself place the terminal part of that region in the actual effective movable cone or give a rational polyhedral cover of it.

The two extremal rays of (24) give a precise next restriction problem. For \(A\), the contraction is \(a_1=r_1p_1:X\to\mathbb P^1\) and its generic surface \(S_1/\mathbb C(a_1)\) is the K3 of §3 over the actual field of the first ruling. For \(B'\) exchange the two factors and use the second ruling. Over the first base every vertical prime is a fibre component. At each of the eight lines through \(b_1\) and some \(b_k\) with \(k\ne1\), the two components are the inverse images of \(E_k,D_1-E_k\). At every other parameter the ruling fibre is an irreducible line of old degree two; its generic inverse fibre under \(p_1\) is geometrically integral. No extra divisor lies above one point of the line, since \(p_1\) has curve fibres everywhere, including at each of the twelve nodes. Thus the full vertical span for \(a_1\) is the nine-dimensional \(\langle A,U_k\rangle\). Horizontal closure identifies \(\operatorname{Pic}(S_1)\otimes\mathbb Q\) with the quotient by this span over \(\mathbb Q\). It identifies with \(\mathrm{NS}(S_{1,\overline{\mathbb C(a_1)}})_{\mathbb Q}^{\mathrm{Gal}}\): a geometrically trivial actual line descends as trivial by flat base change for its sections and inverse sections, and an invariant geometric rational class is realized up to positive multiple by averaging divisor representatives over a finite Galois extension and taking the bundle norm. Geometric \(\operatorname{Pic}^0\) is zero. These arguments determine the invariant dimension eleven, without computing the full geometric Picard lattice or claiming trivial Galois action.

Consequently the nineteen-dimensional quotient \(N^1(X)_{\mathbb R}/\mathbb RA\) maps onto that eleven-dimensional invariant K3 numerical space with **eight** kernel directions represented by the extra fibre components. Replacing \(A,U_k\) by \(B',V_k\) gives the second quotient. Every automorphism of the generic K3 defined over the actual ruling field extends to an over-ruling pseudo-map of \(X\) by the same smooth-trivial-canonical graph argument of §1. Conversely an over-ruling pseudo-map restricts to a birational automorphism of the smooth generic K3, hence to an automorphism. An arbitrary geometric automorphism need not be defined over that field. These statements identify the representation and its kernel directions in the restriction map; they do not construct a cover on the nineteen-dimensional quotient. By (24), the intersection of the closed movable cone with the nine-dimensional vertical span for the first ruling is precisely the ray of \(A\), and likewise for the second. The cost and simultaneous transport of the eight extra vertical coordinates, and lifting from that quotient to the full absolute cone, are additional obligations even if a field-generic K3 cone cover is available.

## 7. Verification, comparisons and remaining obligation

Exact lattice checks used (2), with \(p_2^*E_9\) eliminated by (1). The two integer matrices specified in (6)–(7) each square to the \(20\)-dimensional identity and their product has determinant \(+1\). An independent direct integer matrix-power calculation checked (8) against all twenty coefficients and all three old polarization coefficients for \(n=-8,\ldots,8\), as well as the second and third differences. The proof for all \(n\) is the identity in §4. A second exact check tested (14) at \(n=3\) on all twenty basis vectors and three mixed vectors, and (19) against the second-factor deck involution and the secant permutation replacing the second point by the third. For the latter check its column on \(p_2^*E_i\) is \(u-p_1^*E_i-p_2^*E_i\): on a general secant through \(b_i\), exactly one of the three points equals \(b_i\), each with multiplicity one by the generic étale six-sheeted secant map. This gives its column on \(p_2^*H\) by (1) and on \(\delta\) by (12). The same checks compared (20) with (18) wherever the sample matrix was positive definite. The secant monodromy uses a separate specialized plane pair to test connectedness of the pairing cover, with the proper closed rational-root locus proved in §5. It is not a claim that this specialized pencil itself has nine general base points.

The computations reprove the portions of [round 007, §8](round007.md) and [round 008, §§5, 7–8](round008.md) used here: the model, old divisor restrictions, the two-ruling geometry, the secant morphism and its movable germ. The earlier finite-cover results for the nineteen-dimensional old Picard quotient, the rank-one locus and the integrally diagonalizable absolute sector provide context; (1)–(22) do not invoke any unreviewed global implication from them. In particular (9) and (15) use absolute vertical coefficients, while (20) computes actual changes of that coefficient using the zero-pair section. There is no tensor-pushforward identity for three independent points in these arguments.

The two source texts have SHA-256 a65cf24a5994f6d930c35222df6096dd89a4512593683970d855df704effefcc and 30f858dee36c9436ad1ca9d1c1f15697100dce23673f026ddbdcd82efdbd6189. The latter freeze BOSS3-GEOMETRIC-PICARD-QUOTIENT-AND-MIXED-SECANT-CUSP-R8 has revision 8626f7f9166ca74ca8d43d8c1a5789ae414e66ea4b3300b9c212374b1213a88e and wrapper SHA-256 b4509123bfd9ba92b3a71bc1e33d2ce064a4a7142f1fb805de3dc4013b8820fc. Corrected round 006, SHA-256 82586b2c0fb699923f9fba720e0833641a58ce0d82e098d39ee51a464dcbc560, is an earlier nef-germ criterion and is not a premise. The [original mission](../../../../archives/morrison-kawamata-cone/state/mission_original.md), [definitions](../../../../archives/morrison-kawamata-cone/state/definitions.md), and [formulation precision](../../../../archives/morrison-kawamata-cone/state/formulation_precision.md) have SHA-256 respectively f1aa7ca43bcff65f02bd5f0e99c78278f6b5720cbec4d56e9c182e51444da16c, 3728e0bb32149dcf7022275a00ff2606f238c2dd5c84a79def5e596ae3a7b299, and e2c46e5b098ade7c41f9c25a73c75556ec57fd634d7da86f4e39354071a53953. The full role packet has SHA-256 7c5757d1889e3987fa42da25d2bcdf5d82b56b631f90c0b9b884e18e4cc73680 and the present dispatch has SHA-256 59f0d7a93698cd3d011af8ffebd4c874fbe3fd87cfbb476ed030fc286ce30409.

Gachet–Lin–Stenger–Wang prove the movable cone theorem for the smooth fibre product itself with non-isogenous generic elliptic curves. Here the square before resolution is singular and both curves coincide. Their effective-geography inputs and the surface and two-factor statements used in prior work have their original scopes. [Gachet–Lin–Stenger–Wang, arXiv:2406.07307v2, Theorem 1.6, Proposition 7.1 and Lemma 7.2](https://arxiv.org/pdf/2406.07307v2) · [Authors' published text, Theorem 1.7](https://doi.org/10.1515/crelle-2026-0046)

Boss1's [conditional relative theorem](../../../../archives/morrison-kawamata-cone/state/general_klt_relative_conditional_domains.md), SHA-256 0f9b55ca351f0362ae8702106bfe5790b49b87ff2af610fa9b10f5a6335ffb31, assumes the actual generic movable cover and effective good models to obtain ordinary domains and both original unmarked counts. Boss2's [rank-one relative result](../../../../archives/morrison-kawamata-cone/state/boss2_generic_rank_one_wv0_domains.md), SHA-256 0c4331aff3e610034d1dd434ab5975081127c09a54272901f30ce44429d6054a, uses vanishing of every relative vertical prime and generic rank one. The [contracted Schoen computation](../../../../archives/morrison-kawamata-cone/state/boss2_contracted_schoen_domains.md), SHA-256 f2679d6e1c87aa1fd2cf0204c2d5080f048202cfc1719747f569f3a00c42bc6d, concerns its specified eleven-dimensional relative space over the blown-down zero section of a specific surface. None of these relative theorems pays the absolute terminal-region obligation on the twenty-dimensional very-general model here.

The next concrete task is to classify the nonbig part of the real terminal locus (22) after trace normalization, beginning where a smaller eigenvalue of \(P\) or a minimizing \(H_G\) approaches zero. Equations (18)–(22) give the six lattice distances and the explicit cutoffs. One must show that terminal nonbig classes and their limiting effective classes lie in finitely many actual marked effective charts, or exhibit a further actual group move that reduces the missing part. A compact remainder is sufficient for a finite big-geography argument only if its uncontrolled nonbig limit points have already been covered. The strict integral descent alone cannot justify such a passage to real points or give a section-ring description of the terminal floor. The estimates in §6 are local in the positive-definite input, without a uniform eigenvalue bound across rank-one limits.

There is no full absolute movable cover, ordinary absolute nef or movable domain, or proof of either original unmarked finiteness assertion for this threefold here. The changes of markings above do not count weak minimal model pairs or arbitrary normal contraction targets. No higher-dimensional good-model result, boundary abundance, non-\(\mathbb Q\)-factorial Cartier representation or disconnected-fibre transfer is assumed. The complete arbitrary-dimensional absolute and relative A+B+C problem remains open. [Zhan Li, arXiv:2309.04673v1, Conjecture 1.1 and §§2–3](https://arxiv.org/pdf/2309.04673v1)

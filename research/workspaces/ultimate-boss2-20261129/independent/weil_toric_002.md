# Two small models of the cube fan, their movable cone, and a disconnected-base test

Independent line, dispatch 002, 2026-11-29. All coordinates and cones are exact. This supplements the general proof in §§1–5 of the companion manuscript. The small morphisms are marked by the identity of the torus. The code and its full output are \(\texttt{weil_toric_002.py}\) and \(\texttt{weil_toric_002.out}\).

## 1. The pair and its full symmetry group

Let \(R=\{(\pm1,\pm1,\pm1)\}\subset N=\mathbb Z^3\), \(p=(1,1,1)\), and \(P(a)=\{m\in M_{\mathbb R}:\langle m,v\rangle\ge-a_v,\ v\in R\}\). Write \(Z\) for the toric variety of the inward normal fan of \(P({\bf1})\), the unit octahedron. For \(X\) take \(a=4{\bf1}+2\delta_p\). The polytope has nine lattice vertices, the six points \(\pm4 e_i\) and the permutations of \((-4,-1,-1)\). Checking the active inequalities shows that its fan triangulates each positive square \(v_i=1\) of the cube, retaining each negative square. The normal fan is projective and has all eight rays, so \(X\to Z\) is a small projective birational morphism. For \(Y_+\), \(Y_-\) use respectively
\[
 a^\pm=20{\bf1}+4\delta_p\ \pm\,2\delta_{-p}.
\]
The independent vertex calculation enumerates every linearly independent triple of facet normals, solves its equations over \(\mathbb Q\), and tests all eight inequalities. Both fans have twelve triangular maximal cones, refine \(X\), and use the same eight rays. The three negative-square diagonals all switch between the two fans, while the positive-square triangulations agree. Thus these are genuinely different projective small \(\mathbb Q\)-factorializations over \(X\). The marking is the same for numerical comparisons.

Here is a verification of the pair inputs from round 001. On each original maximal cone all rays belong to a single square \(v_i=s\). The integral supporting form \(n\mapsto s n_i\) takes value one on its rays and positive integer values on the other nonzero lattice points of the cone. Hence \(B=\sum_v D_v=-K_X\) is Cartier and \(X\) has Gorenstein canonical singularities, by the toric discrepancy formula. Let \(D\) be the closure of the torus zero set of
\[
 F=20+x_1+x_1^{-1}+2(x_2+x_2^{-1})+4(x_3+x_3^{-1}).
\]
The minimum exponents on each ray give \(\operatorname{div}(F)=D-B\). To check irreducibility set \(J=20+2(x_2+x_2^{-1})+4(x_3+x_3^{-1})\). The discriminant of \(x_1F=x_1^2+Jx_1+1\) is \(J^2-4\). Over \(\mathbb C(x_3)\), \(x_2(J+2)\) and \(x_2(J-2)\) are separable quadratics (each discriminant is a nonzero nonconstant function), with difference \(4x_2\) and nonzero constant terms. Their product divided by \(x_2^2\) is not a square in \(\mathbb C(x_2,x_3)\). Primitivity and Gauss's lemma give a reduced irreducible Laurent divisor.

For the big torus, criticality of \(F\) forces every \(x_i=\pm1\), where the values of \(F\) are \(6,10,14,18,22,26,30,34\). Each proper face of its Newton octahedron is a simplex, and the contributing exponents are its affinely independent vertices with nonzero coefficients. The face polynomial and all logarithmic derivatives cannot vanish simultaneously. There is no zero on a vertex stratum. Consequently the pair is nondegenerate in Batyrev's sense and the closure on a smooth toric refinement is transverse to the toric orbit stratification. For each new toric exceptional prime the Newton minimum is the same support function as the pulled back anticanonical Cartier divisor and its face polynomial is nonzero, so \(D\) has no exceptional component in its pullback. The reduced toric boundary pulls back log-crepantly. On this smooth refinement the full boundary together with the strict transform of \(D\) has simple normal crossings. Thus \((X,B+D)\) is lc. Since \((X,0)\) is klt, so is the pair with \(\Delta=(B+2D)/3\), by comparison with \(2(B+D)/3\). We have \(K_X+\Delta\sim_{\mathbb Q}0\). The octahedron is reflexive, and Batyrev's Theorem 4.1.9 applied on \(Z\) gives a normal surface with Gorenstein canonical singularities and trivial canonical class. A resolution has a nonzero regular two-form. Its strict transform \(D\) is birational to it. Each of the invariant prime surfaces is rational. [Batyrev, §§3.1–3.2 and Theorem 4.1.9](https://arxiv.org/pdf/alg-geom/9310003v1) [Cox–Little–Schenck, *Toric Varieties*, §§2.3, 4.2, 6.1, 11.4](https://dacox.people.amherst.edu/toric.html)

Sign inversions of the \(x_i\) preserve all rays, the polynomial and the toric boundary, and induce codimension-one isomorphisms of \(X\). Conversely a coefficient-preserving map preserves \(D\) and the set of eight invariant prime divisors. The same follows for a support-preserving map by the birational distinction just proved. Its pullback of each torus character has no zero or pole at any prime of the torus, so is a Laurent unit. Invertibility of the birational map forces its monomial part to be an integral lattice automorphism preserving the cube, hence a signed coordinate permutation. The translation part is a torus point. Pullback of \(F\) is a Laurent unit times \(F\). The centres of the identical Newton polytopes force the unit to be constant. Its value is one by comparison of constant terms. The two opposite monomials of each axis give \(c_i s_i=c_{\pi(i)}=c_i/s_i\) for the torus constants \(s_i\), up to inversion of a coordinate, where \((c_1,c_2,c_3)=(1,2,4)\). Thus the permutation and all \(s_i\) are trivial. The full coefficient- and support-preserving pseudo-automorphism group is exactly \(G=(\mathbb Z/2)^3\). Every nonidentity sign change carries at least one unsplit negative square into a split positive square, so no such element preserves the fan. In either convention the full regular group on \(X\) is trivial.

## 2. Canonical numerical comparison on two different models

Choose representatives of the four antipodal pairs
\[
 r_0=(1,1,1),\quad r_1=(1,-1,-1),\quad
 r_2=(-1,1,-1),\quad r_3=(-1,-1,1).
\]
They form the even-sign Klein four group. For an invariant divisor with coefficients \(b_v\), let
\[
 x_i=b_{r_i}+b_{-r_i},\qquad
 z=\sum_{v\in R}(v_1v_2v_3)b_v,\qquad T=\sum_{i=0}^3 x_i .
\]
The columns for \(D_{\pm r_i}\) are \(d_i^\pm=(e_i,\pm1)\). Their map \(\mathbb Q^8\to\mathbb Q^5\) has rank five, with kernel spanned by the three independent coefficient vectors \(v\mapsto v_j\) of principal characters. Equivalently an odd function on \(R\) is spanned by the three coordinate characters and the triple product, and \(z=0\) removes the latter. On a complete simplicial toric variety every real divisor class is represented by an invariant divisor, every invariant rational Weil divisor is rational Cartier, and a numerically trivial Cartier support function is globally linear. Thus these very same five coordinates give \(W(X)_{\mathbb R}\simeq N^1(Y_+)_{\mathbb R}\simeq N^1(Y_-)_{\mathbb R}\), with identity transition. The integral Weil image is \(\{(x,z)\in\mathbb Z^4\oplus\mathbb Z:\ z\equiv T\bmod 2\}\), generated by the eight \(d_i^\pm\). This specifies the rational structure and its lattice separately. [Cox–Little–Schenck, §§4.1–4.2 and Proposition 6.3.15](https://dacox.people.amherst.edu/toric.html)

On an unsplit square with \(v_i=s\), Cartier support functions require
\[
 E_{i,s}(b)=\sum_{v_i=s}v_jv_k b_v=0,\qquad \{i,j,k\}=\{1,2,3\}.
\]
Over \(\mathbb Q\) or \(\mathbb R\) this is also sufficient on the square, because it is the unique relation between its four ray vectors. Triangles impose no further conditions in these coefficient fields, and local functions agree on shared faces because they agree on the spanning rays. In the expansion in the eight sign characters, \(E_{i,s}\) is four times the sum of the \(v_jv_k\) coefficient and \(s\) times the \(v_1v_2v_3\) coefficient. The three negative-face equations have rank three and all six have rank four. Modulo linear characters, \(N^1(X)\) therefore has the unique representatives \(b=c{\bf1}+t\delta_p\). In our numerical coordinates this plane is
\[
 (x_0,x_1,x_2,x_3,z)=(2c+t,2c,2c,2c,t).
 \tag{1}
\]
The ample Cartier \(H=4{\bf1}+2\delta_p\) has degree \((10,8,8,8,2)\), and inversion sends it to \((10,8,8,8,-2)\). The latter violates (1), with negative-square residuals \(2,2,2\). This verifies noninvariance as a numerical fact on both small models. Since the other nonidentity signs move \(p\) onto at least one negative face, the whole subgroup preserving (1) is trivial. This is an obstruction to the literal full-group Cartier action.

## 3. Effective and movable cones including their boundaries

The full effective cone is generated by the eight columns \(d_i^\pm\):
\[
 E^W=\{x_i\ge0,\ -T\le z\le T\}.
 \tag{2}
\]
Indeed in an invariant divisor class a nonzero section has a nonzero monomial weight component, giving an effective invariant divisor in the same class. Conversely all the generating prime classes are effective.

A rational class is movable exactly when it belongs to each of the eight cones obtained by omitting one prime column. An effective invariant representative of a multiple that omits the given prime supplies a monomial section generating there. Conversely evaluation generating at its generic point gives a section with no zero there, hence at least one monomial weight section with the same property. There are finitely many primes to test and Cartier indices and rational feasible coefficients can be cleared simultaneously. The fixed locus of an invariant complete linear system is torus-invariant, so any fixed prime would be invariant. This proves the criterion on every rational boundary. The expression as rational polyhedral cones then gives it on the entire real cone by taking finite nonnegative combinations of rational generators.

Omitting \(d_i^+\) makes the whole \(i\)-column mass \(x_i\) contribute \(-x_i\) to \(z\), while the remaining masses range independently between their two signs. Thus it adds \(z\le T-2x_i\) to (2), while omitting \(d_i^-\) adds \(-z\le T-2x_i\). This gives the **actual** full corrected movable cone
\[
 M^W=B^W=\{x_i\ge0,\quad 2x_i+|z|\le T,\quad 0\le i\le3\}.
 \tag{3}
\]
It is closed in this example. The extreme rays have primitive generators
\[
 (x,z)=({\bf1}_I,\ \pm (|I|-2)),\qquad
 I\subset\{0,1,2,3\},\quad |I|\ge2 .
 \tag{4}
\]
The double sign counts once for \(|I|=2\). To see the enumeration geometrically, slice by \(T=1\). For \(z>0\), each coordinate lies in \([0,(1-z)/2]\). At a vertex all coordinates must be zero or at their upper bound. Otherwise either two free coordinates vary at fixed \(z\), or fixing the saturated ones as \((1-z)/2\) leaves a local interval of \(z\) with the one free coordinate determined by the sum. Thus \(k\) coordinates are equal and nonzero, \(z=1-2/k\), giving \(k=3,4\). Such points are vertices by those equalities. Negative \(z\) is symmetric. At \(z=0\) the section is the hypersimplex \(\{x_i\le1/2,\ \sum x_i=1,\ x_i\ge0\}\) with vertices having exactly two coordinates equal to \(1/2\). A vertex in the full slice there must be a vertex in this section. All six are full vertices because both opposing \(z\)-bounds are tight. The output verifies (4) by separately dualizing each deletion cone, intersecting their inequalities and enumerating all normals of rank-four active sets. There are six, eight and two rays for \(k=2,3,4\).

An element of \(G\) permutes the four \(x_i\) regularly through its even-sign part and multiplies \(z\) by its parity. The parity can be changed independently of the induced permutation by the central inversion \(-I\). The full numerical action is faithful. A single ordinary domain in (3) is
\[
 P_B=B^W\cap\{x_0\ge x_1,\ x_0\ge x_2,\ x_0\ge x_3,\ z\ge0\}.
 \tag{5}
\]
To see coverage, move any maximizing index to zero and choose the sign of \(z\). The point \((4,3,2,3,1)\) is in the strict interior of (3) and all four chamber inequalities are strict. Every point in the interior of (5) has a unique maximizing index and \(z>0\). Each nonidentity group element changes that index or the sign of \(z\), so its **closed** translate misses the interior, with trivial setwise stabilizer. Equalities account for the boundary orbits. This verifies the corrected ordinary domain explicitly on both small models.

On the original Cartier plane (1), equations (2) and (3) cut out \(c\ge0,t\ge-2c\) and \(c\ge0,-2c\le t\le2c\), respectively. For the nef cone, the local Cartier data of \(c{\bf1}+t\delta_p\) are \(ce_i,-ce_i\) and the permutations of \((-c,-t/2,-t/2)\). Imposing the eight polytope inequalities on each gives \(c\ge0\) and \(0\le t\le2c\). For example, the local value \(-ce_i\) at \(p\) forces \(t\ge0\) and the point \((-c,-t/2,-t/2)\) on the opposite mixed face gives \(t\le2c\). Direct substitution gives sufficiency. The exact script obtains these three two-dimensional cones independently from their numerical inequalities. Their generating rays are respectively \((0,1),(1,-2)\), then \((1,-2),(1,2)\), and finally \((1,0),(1,2)\) in the displayed \((c,t)\) coordinates. The actual downstairs regular group is trivial, so its nef cone itself is an ordinary domain.

## 4. A relative test with full lineality on the original base

All eight signs act regularly on \(Z\), where every cube square is unsplit. Take the finite projective quotient \(t:Z\to S=Z/G\), formed for example by an invariant polarization, and use the original structure morphism \(X\to Z\to S\). The map \(X\to Z\) is small, projective birational and has connected fibres, so \(Z\to S\) is exactly its Stein finite factor. The full groups over this **original \(S\)** are still \(G\) for pseudo-automorphisms and trivial for regular automorphisms. Every sign acts over \(S\) by construction, and the absolute group computation already excludes all other elements. Over \(Z\), a birational map commuting with \(X\to Z\) is the identity on the function field, so the group there is trivial.

For either \(Y_\pm\) a curve is contracted over \(S\) exactly when contracted over \(Z\). An invariant divisor has numerical degree zero on these curves precisely when its linear support functions agree across each internal wall of each of the six cube faces. For a curve of an internal wall this is the toric wall-degree formula, or equivalently the difference of the two linear local Cartier data evaluated transversely to that wall. Such invariant curves are all the new walls, and if all slopes agree the divisor descends to a Cartier class on \(Z\), which annihilates every contracted curve. This condition is exactly \(E_{i,s}=0\) for all six faces, for either choice of diagonals. By §2 their solutions modulo principal characters are the constants. Therefore the common relative Weil and Cartier spaces are
\[
 W(X/S)=\mathbb R^5/\mathbb R(1,1,1,1,0),\qquad
 V(X/S)=\mathbb R[(1,0,0,0,1)]\subset W(X/S).
 \tag{6}
\]
This checks the original relative numerical equivalence on two models independently of the abstract proof. Testing only the curves of \(Y_\pm\to X\) would erroneously give the two-dimensional plane (1) as the absolute-to-relative kernel instead of the one-dimensional diagonal in (6).

Adding a large multiple of the constant coefficient vector makes all eight invariant coefficients nonnegative. This vector is pulled back from \(Z\) and has degree zero over \(S\), so every relative class has an effective Weil representative. Every integral Weil divisor is movable over \(Z\) in codimension one, since the map to \(Z\) is an isomorphism there and the divisorial sheaf evaluation then generates. It is movable over \(S\) as well because for finite \(t\), the map \(t^*t_*\mathcal F\to\mathcal F\) is surjective. Hence the actual corrected relative effective and movable cones are both the **entire four-dimensional vector space** (6), including both signs of every direction. The faithful \(G\)-action is the permutation action on the differences of the four \(x_i\), together with the sign on \(z\). Its ordinary domain is given by \(x_0\ge x_i\) for \(1\le i\le3\) and \(z\ge0\). These inequalities are invariant under simultaneous translation of the \(x_i\). The maximum and parity give the same exact coverage and closed-translate/interior proof as in (5).

The original Cartier movable and effective cones over \(S\) equal their entire one-dimensional space by the same argument (for an effective Cartier multiple, add an even integral constant coefficient after clearing indices). The regular-group nef domain is the ray \(t\ge0\), since the ample \(4{\bf1}+2\delta_p\) gives the positive direction modulo the constants, and it has positive degree on the nonempty small exceptional curves of \(X\to Z\), excluding the negative direction. Inversion changes \(z\) alone and takes the relative Cartier generator outside the Cartier line even modulo the diagonal. This model simultaneously tests the corrected Weil representation, failure of the literal Cartier action, actual cone boundaries, and disconnected fibres. Exact descent of a domain through an arbitrary finite overgroup on a degenerate movable cone is a separate implication. This example computes its particular finite group directly.

## 5. Reproduction and scope

Run \(\texttt{python weil_toric_002.py | cmp - weil_toric_002.out}\) from this manuscript's directory. The script uses only integer and rational arithmetic and the Python standard library. It verifies the two projective refinements, six circuit ranks and signs, all sixteen primitive movable rays, all three Cartier slices, and the finite group action on the generating set. The geometry of the pair, the complete group calculation, the identification of the cones with divisorial linear systems, and the ordinary-domain argument are supplied above. These conclusions concern this concrete projective klt pair and its two specified bases.

# An integral height tree, the transverse stabilizer and failure of coverage by the old and changed pencils

Independent I027, Boss2 RUN ultimate-boss2-20261129. Work over a point on the particular smooth projective complex diagonal Schoen resolution \(R\) of I016, with zero boundary. Let \(V=\operatorname{Pic}(R)=N^1(R)_{\mathbb Z}\) have the twenty I022 coordinates. Let \(\Gamma\) be the faithful numerical image of its actual pseudo-automorphisms, \(F\) the old abelian pencil, \(H=\Gamma_F=\Lambda^2\rtimes\mathrm{GL}_2(\mathbb Z)\), and \(U\) the specific integral pullback between the two marked pencils of I018–I022. Here \(\Lambda=E_8\) in root norm two. Set \(G=\langle H,U\rangle\). The ordered conics \(C_1,C_2\), transverse morphism \(\pi:R\to\mathbb P^1\times\mathbb P^1\), translation \(T\) and deck involutions \(s_1,s_2\) are exactly those of I024–I025. Letters act on columns, matrices multiply from left to right as written, and heights below evaluate *divisor classes*, including their old fiber constant.

On this model the graph of the full \(G\)-orbit of \(F\), joining each \(gF\) to \(gUF\), is a tree. The group is \(G\simeq H*\mathbb Z\) with infinite cyclic generator \(U\). The stabilizer in \(G\) of the two ordered conic classes is exactly \(\{1,s_1,s_2,s_1s_2\}\). In the full actual group the ordered stabilizer is the pointwise base stabilizer \(K_\pi\simeq(\mathbb Z\oplus C_2)\rtimes_{-1}C_2\). In particular
\[
\{n\in\mathbb Z:T^n\in G\}=\{0\},\qquad [\Gamma:G]=\infty.
\]
For any very ample integral \(\xi\), no finite collection of rational polyhedral cones in the closed absolute pseudoeffective cone has \(G\)-translates covering all \(T^n\xi\). This gives an obstruction to the known subgroup as a covering group for the finite-real effective movable cone. Existence of a domain for the full actual \(\Gamma\), or for the enlarged subgroup \(\langle G,T\rangle\), remains open.

## The height on the old-pencil orbit

Write the section polynomial of \(D=(Q,\lambda,d)\) in the two-slot notation of I024 as
\[
 f_D(s)=\tfrac12\operatorname{tr}(Q s^{\mathsf T}G_\Lambda s)-\langle\lambda,s\rangle+d,
 \quad \langle x,y\rangle=\operatorname{tr}(x^{\mathsf T}G_\Lambda y).
\]
The two columns of \(s,\lambda\) have eight entries each. Let \(Z=[h_1,h_2]/2\) with \(h_1=e_0+e_1-e_2-e_3, h_2=e_0+e_1-e_2-e_5\). The degree on the generic curve of \(\pi\) is the linear form
\[
 m(D)=4(f_D(Z)+\tfrac12\operatorname{tr}Q),\quad
 m=(4,3,4,\ 0,-2,-2,2,2,0,0,0,\ 0,-2,-2,2,0,2,0,0,\ 4).
\]
It is integral and nonnegative on every effective divisor: a horizontal prime meets the generic curve in positive degree and a vertical prime misses it. Every member of \(\Gamma\) and its inverse preserve effective integral classes by strict transform on the smooth threefold. In particular \(m(gD)\ge0\) for every effective \(D\).

The number \(M=m(gF)\) is positive for every \(g\in G\). Here is a proof that also works in \(\Gamma\). A general member of the transformed complete pencil \(g|F|\) is irreducible and birational to an abelian surface. If it were vertical for \(\pi\), its image would be a curve by equidimensionality. I025 proves that the only base curves whose generic preimage has two vertical prime components are the sixteen split parameter lines. There are only finitely many primes above those lines. A general member must therefore be the whole multiplicity-one inverse image of a base curve, of class \(aC_1+bC_2\) with \(a,b\ge0\). The fibers of \(\pi\) are generically geometrically integral and the base is normal, so its proper Stein factorization has degree one and \(\pi_*\mathcal O_R=\mathcal O\). Pullback gives \(h^0=(a+1)(b+1)\), which must be two. Thus \(gF=C_1\) or \(C_2\). A general member of either pencil is an elliptic K3 surface, the double base change of the old rational elliptic surface along a conic branched at two good values (I007/I012). Its irregularity zero contradicts birationality to an abelian surface of irregularity two. On \(G\) alone the same last equality is independently excluded by I023's mod-four fiber orbit: \(gF\equiv\pm F\pmod4\), whereas the nonzero top diagonal entry of \(C_i\) is two. Therefore \(M\) is a positive integer. It depends only on the vertex \(gF\). Equivalently it is a height on the \(H\)-orbits of ordered conic pairs \(g^{-1}(C_1,C_2)\): changing \(g\) on the right by \(H\) does not change \(gF\). Changing \(g\) on the left by an ordered-pencil stabilizer preserves the generic degree, since such a map induces an isomorphism of generic curves with a possible base-field automorphism. The explicit calculation of the base action below also proves this point.

Set \(\ell=m g/M\) so that \(\ell(F)=1\). Every such rational linear form has unique moments \(z\in\Lambda_{\mathbb Q}^2\) and a symmetric rational two-by-two matrix \(S\) with
\[
 \ell(D)=f_D(z)+\tfrac12\operatorname{tr}(SQ).
 \tag{1}
\]
Indeed the sixteen \(\lambda\) coefficients determine \(z\) by the invertible height Gram matrix. The three remaining \(Q\) coefficients then determine \(S\). Under the old substitution \(s\mapsto sM_0^{\mathsf T}+P\) the moments become \(zM_0^{\mathsf T}+P, M_0 S M_0^{\mathsf T}\) for \(M_0\in\mathrm{GL}_2(\mathbb Z), P\in\Lambda^2\). In particular this description allows arbitrarily long old words and unbounded shifts.

For every primitive column \(v\in\mathbb Z^2\) and every \(t\in\Lambda\), the closure of the old quotient equation \(p v=t\) is an effective prime, with section polynomial \(f_{G_{v,t}}(s)=\|sv-t\|^2/2-1\). This is the quotient to the old elliptic curve along a primitive elliptic direction and a section of its rational elliptic surface. Equation (1), evaluated on every such prime, gives
\[
                     v^{\mathsf T}Sv\ge1.                       \tag{2}
\]
Indeed take \(t\) within squared distance one of \(zv\). For completeness the covering bound follows from the standard Euclidean realization \(E_8=D_8\cup(D_8+(1/2,\ldots,1/2))\). Let \(a_i\le1/2\) be the coordinate distances to the nearest integers. If \(\sum a_i\le2\), the squared distance to an integer lattice point after a possible parity change is at most \(\sum a_i^2+1-2\max a_i\le1\). If \(\sum a_i\ge2\), apply the same calculation to distances \(1/2-a_i\) from the half-integer grid. In either grid one coordinate change enforces the required parity. Since \(\ell(G_{v,t})\ge0\), equation (2) follows. This also gives \(v^{\mathsf T}Sv\ge1\) for every nonzero integral column by scaling its primitive representative.

## Which two neighbors could both have small height?

Use \(C=\left(\begin{smallmatrix}2&1\\1&2\end{smallmatrix}\right)\) and \(\|r\|_C^2=\operatorname{tr}(C r^{\mathsf T}G_\Lambda r)\). In the common old coordinates the two templates \(U F=H_x, U^{-1}F=H_y\) have
\[
                 f_{H_b}(s)=6\|s-b\|_C^2-21,\qquad b=x,y.                \tag{3}
\]
The constants follow by summing the 27 marked prime divisors in I020, and are independently checked from the columns of the actual I022 matrices. Their ordered slot columns in the height basis \((a,e_0,e_1,e_2,e_3,e_5,e_6,e_7)\) are
\[
3x=\begin{pmatrix}2&2\\-1&0\\-1&0\\-1&0\\0&-1\\0&-1\\0&0\\0&0\end{pmatrix},\qquad
3y=\begin{pmatrix}1&-2\\-1&1\\-1&1\\-1&1\\-2&-1\\1&2\\0&0\\0&0\end{pmatrix}.
\]
At \(gF\) every neighbor is \(g h H_b\) for one old \(h\) and \(b=x,y\). This uses both orientations of the edge and the equality \(\Gamma_F=H\); all maps with the same \(gF\) differ on the right by \(H\). Write \(h=(M_0,P)\) as above. Relative to current height \(M\), its neighbor has height ratio exactly
\[
 \ell(hH_b)=-21+6\left(\|z M_0^{\mathsf T}+P-b\|_C^2+
                      \operatorname{tr}(C M_0 S M_0^{\mathsf T})\right).  \tag{4}
\]
At \(F\) we have \(m(F)=4, S=I_2\). The trace in (4) is the sum of the Euclidean squared lengths of the two primitive rows of \(M_0\) and their sum. These three vectors have distinct nonzero residues modulo two. At most two unsigned integral vectors have squared Euclidean length one, so their total is at least four. Every neighbor of the root therefore has height at least \(4(24-21)=12>4\). The two unshifted ones have heights 304 and 256.

At any vertex, assume two distinct neighbors both have height at most \(M\). In either frame the three primitive slopes just described have sum of their \(S\)-squared lengths at most \(11/3\) by (4). Each length is at least one by (2), so each is at most \(5/3<2\). There is at most one unsigned primitive slope with \(S[v]<2\) in each nonzero class modulo two: distinct \(v,w\) up to sign in that class would give nonzero integral half-sum and half-difference, with
\[
          S[v]+S[w]=2 S[(v+w)/2]+2 S[(v-w)/2]\ge4.
\]
Hence the two triples of unsigned slopes agree exactly. The matrix \(M_0^{\mathsf T} C M_0\) is their sum of three outer products. Replacing \(g\) by \(g h_1\), where \(h_1\) describes the first neighbor, keeps the current height and makes that neighbor \(H_b\) in the local chart. The second now has the same quadratic matrix \(12C\), so its relative basis is one of the twelve members of \(\mathrm O(C,\mathbb Z)\). In this chart its center is \(b'=\widetilde b M_0^{-\mathsf T}+A\), with \(\widetilde b=x\) or \(y\) and \(A\in\Lambda^2\); all integral shifts are allowed. For either neighbor \(\operatorname{tr}(CS)\ge3\). Equations (1), (3), (4) put both centers within squared \(C\)-distance \(11/3-3=2/3\) of the same \(z\). Therefore
\[
                 w=3(b'-b),\qquad \|w\|_C^2\le24 .                       \tag{5}
\]
This is the step that replaces a word-length bound. It uses only actual effective primes and integral lattices, and applies after *every* \(g\in G\).

## Exhaustion and the effective identities

The twelve isometries can be listed by all norm-two first columns for the form \(C\), followed by a norm-two second column of inner product one. The first columns are \(\pm e_1,\pm e_2,\pm(e_1-e_2)\). For each of the two base templates, two other templates and twelve relative bases, reduce \(3\widetilde b M_0^{-\mathsf T}-3b\) modulo three. Each column of \(w\) lies in the resulting coset. Completing the square in \(\|w\|_C^2\) gives \(\tfrac32\|w_i\|^2+2\|w_j+w_i/2\|^2\), so each column has ordinary \(E_8\)-squared length at most sixteen. In the displayed basis the inverse Gram diagonal is \((8,2,2,2,2,2,2,2)\). Cauchy's inequality bounds the first integral coefficient by eleven and each remaining one by five in absolute value. Enumeration in those boxes is exhaustive. Applying the joint inequality (5) gives the following counts **at each** base template, including every shift and relative basis.

| \(\|w\|_C^2\) | 0 | 6 | 12 | 18 | 24 | Total |
|---|---:|---:|---:|---:|---:|---:|
| Candidates | 1 | 3 | 18 | 30 | 237 | 289 |

The zero entry has the original template, identity basis and zero shift. Thus the two oriented \(H\)-orbits are distinct. The stabilizer of either actual neighbor inside \(H\) is trivial: equality of the quadratic matrices forces the basis into the enumerated twelve and equality of centers into this unique zero entry. Once the basis is identity, the shift is zero. This also independently verifies the ordered-edge stabilizer in I020 at these two actual endpoints.

For **each** of the remaining \(2\cdot288=576\) entries the certificate gives an exact integral equality
\[
 d\, (H_b+H_{b'}-2F)= c_F F+\sum_{j} c_j G_j,
 \qquad 1\le d\le21,\quad c_F,c_j\in\mathbb Z_{\ge0}.                 \tag{6}
\]
Here \(H_{b'}=hH_{\widetilde b}\) and every \(G_j\) is an actual effective old quotient prime. The 27 primes of a template use each of \(v=e_1,e_2,e_1+e_2\) and the nine vertices \(t\) at squared distance \(8/9\) from \(b v\); the other center gives its own 27. When a slope changes sign the same prime is obtained by simultaneously negating its level. The marked sums equal \(\tfrac34(H_b+F)\); the replay also constructs each \(H\) directly from its centered polynomial (3) and checks the sum. To reproduce an entry, sort the union of its two sets of integral prime columns lexicographically, append \(F\), apply the listed zero-based indices and positive coefficients, and compare all twenty coordinates of (6). There are 6–20 nonzero summands per entry. The complete 95,592-byte certificate is `peak_certificates_027.json`, SHA-256 `223e699beae02267696d3a7721e4f7d08ba4a85e306ecc344c0de74f813a6c5e`.

For example take \(b=x,\widetilde b=y,\ M_0=\left(\begin{smallmatrix}-1&-1\\ 1&0\end{smallmatrix}\right)\) and the two columns of \(w\) equal to \((2,-1,-1,-1,-1,-1,0,0)\), \((-1,0,0,0,1,1,0,0)\). Here \(\|w\|_C^2=6\), and \(H_x+H_{x+w/3}-2F\) is exactly twelve times the sum of six prime classes: use slope \((0,1)\) at levels \(e_6,e_1\), slope \((1,0)\) at levels \(e_6,a-e_0-e_2\), and slope \((1,1)\) at levels \(a-e_1,3a-e_0-e_1-e_2-e_3-e_5-e_6\). The six absolute constants in that order are zero, zero, zero, zero, one, two. This shows explicitly how the old fiber coefficient participates in the peak inequality.

One implementation enumerates each coset by rational LDL completion and verifies the saved integer equations. Its optional linear programming solver only selects candidate coefficients. A second implementation enumerates the entire bounded coordinate box directly by the independent identity \(\|t\|^2=(3t_0+\sum_{i>0}t_i)^2-t_0^2+\sum_{i>0}t_i^2\); it builds the twelve bases from their columns, takes both correctly oriented actual \(U^{\pm1}F\) as anchors, derives all prime sums, and checks the integer equalities afresh. Both obtain every key once. No numerical feasibility tolerance is used in either proof replay.

## Strict ascent, free product and integer intersection

At \(gF\), apply \(m g h_1\) to (6) in the rebased chart. Images of every prime on its right and of \(F\) under this actual pseudo-automorphism are effective. Consequently the heights of the two neighbors sum to at least twice the current height. If the previous vertex has strictly smaller height, **every distinct next neighbor has strictly larger height**: an assumed weak inequality in the other direction is exactly the case exhausted in (5), and contradicts (6). This implication covers a tentative flat step after a rise. Starting at the root, every first step is strict, so induction gives strict ascent all along every nonbacktracking path. No horizontal plateau can be reached by such a path. Every vertex is reachable by stripping immediate reversals from a word path. A cycle, or two distinct simple paths from the root to the same vertex, would give a nonbacktracking path starting at the root that enters a simple cycle and returns to one of its own vertices; this contradicts strict ascent. Thus the pencil graph is a tree and \(F\) is its unique height-four vertex.

The action can also be read at the word level without a presentation assumption. Expand an expression in \(H\) and the two stable letters \(U^{\pm1}\), taking its successive products from left to right on the orbit vertex. An old block changes the frame and fixes the current vertex. In a subword \(U^e h U^f\) with \(e,f\in\{1,-1\}\), two successive edges retrace exactly if \(h U^f F= U^{-e}F\). The two signed \(H\)-orbits above are disjoint, so this requires \(f=-e\), and the ordered-edge stabilizer then forces \(h=1\). Such a subword is the explicit inverse-letter cancellation. After removing all such cancellations and combining adjacent old blocks, any word containing a stable letter gives a nonbacktracking path of positive length, even after initial and final old blocks. It does not fix \(F\). The subgroup of old words acts faithfully by its affine substitutions (I020). Combined with generation this proves \(H*\langle U\rangle\simeq G\), including the infinite order of \(U\).

If \(g\in G\) fixes the ordered classes, it preserves the two complete pencils and induces projectivities of their parameter lines. Degree on the generic curve is invariant under the resulting map, including its base-field action. Thus \(m(gF)=m(F)=4\), and unique minimum gives \(gF=F\), so \(g\in H\). The two class polynomials are \(f_{C_i}(s)=\|s_i\|^2-\langle h_i,s_i\rangle=\|s_i-h_i/2\|^2-\|h_i\|^2/4\). Equality of their ordered quadratic parts forces the two rows of the old basis to be respectively \(\sigma_1 e_1,\sigma_2 e_2\) with signs \(\sigma_i=\pm1\). Equality of centers forces \(P_i=(1-\sigma_i)h_i/2\). These four substitutions exist. Their nontrivial individual operations \(s_i\mapsto h_i-s_i\) are the deck maps of the degree-two elliptic complete systems; hence each acts over the identity of its conic parameter line. This proves the exact four-element stabilizer in \(G\). By I025, the actual transverse translation \(T\) on the generic genus-one curve has infinite order and fixes both pencils. No nonzero power lies in \(G\). If \(GT^m=GT^n\), then \(T^m=gT^n\) with \(g=T^{m-n}\in G\), forcing \(m=n\). Thus the cosets \(GT^n\) in \(G\backslash\Gamma\) are pairwise distinct, proving infinite index in the full actual group, also in \(\langle G,T\rangle\). This index is stronger than the infinite arithmetic index of I026, which concerned \(\mathrm{SL}_{20}(\mathbb Z)\).

## The two parameter lines on the specified member

On the original plane of I016 the nine points are \([v^2:v:v^3+1]\), in order at \((-1/4,-2,1/2,-4/3,2,-1/2,3,-4/5,5/4)\). The zero section is \(E_4\). The norm-four vectors \(h_i=e_0+e_1-e_2-e_j\), with \(j=3,5\), lift to \(E_0+E_1-E_2-E_j\) perpendicular to \(E_4,F_Y\), because the sum of their four signed old elliptic degrees is zero. Thus the conic pencil class on the surface is \(2E_4+E_0+E_1-E_2-E_j+2F_Y\). As a plane system it consists of sextics of multiplicities one at 0 and 1, three at 2 and \(j\), zero at 4 and two at every remaining point.

A quadratic plane change at centers \(i,k,l\) replaces the degree and their three multiplicities by subtracting \(e=m_i+m_k+m_l-d\) from all four. The new points above these labels are the coordinate points corresponding to the opposite contracted lines. For the other points, in the basis of the three joining lines evaluate their coordinates \((x,y,z)\mapsto(yz,xz,xy)\). The exact replay verifies that the chosen centers are noncollinear, every other point misses the three joining lines and the nine resulting points remain distinct at all three changes. The consecutive center triples are \((2,j,8-j)\) for \(j=3,5\), then \((6,7,8)\), then \((0,1,2)\). The resulting degrees are 4,2,1, and the only final positive multiplicity is one at \(j\). The transformed surface is the blowup of the nine computed proper points. The pencil is the lines through point \(j\), and the lines through each of the remaining eight points are its distinct simple split parameters. Blowing up a point of such a line gives exactly its two components. All other lines give an irreducible fiber.

In the projective coordinates of `split_parameters_027.py`, the two lists, in increasing remaining label order, are

| First conic | Second conic |
|---|---|
| \([49:-5]\) | \([3773:-380]\) |
| \([1:0]\) | \([1:0]\) |
| \([0:1]\) | \([0:1]\) |
| \([15092:-1625]\) | \([7546:-855]\) |
| \([7546:-855]\) | \([15092:-2375]\) |
| \([26411:-3375]\) | \([147147:-19000]\) |
| \([343:-50]\) | \([11662:-475]\) |
| \([501809:-52650]\) | \([116963:-12150]\) |

For each list send the first three labeled points to infinity, zero and one. Under every candidate image triple normalize the entire list by the corresponding determinant cross ratios and compare the two eight-point sets exactly in \(\mathbb P^1(\mathbb Q)\). Among the \(8\cdot7\cdot6=336\) triples in each case only the original ordered triple succeeds. These are all complex projectivities preserving that list, since three distinct images determine a projectivity over the field of their coordinates. Any actual ordered-class stabilizer acts by a projectivity in each factor preserving exactly these intrinsic lines with two generic vertical prime components (I025). Hence the full ordered stabilizer acts over the identity and equals \(K_\pi\) itself. By I025 its generic Mordell–Weil group is \(\mathbb Z\oplus C_2\), with independent direction \(T\), and either deck involution splits the sign action. This proves the stated full-group distinction without invoking an artificial finite-index restriction on the base.

## Effective-cone consequence and a short-word cross-check

Fix a very ample integral \(A\) on this smooth absolute threefold. The integral functional \(L(D)=A^2D\) is positive on every nonzero class in the closed pseudoeffective cone: if \(L(D)=0\), for each divisor \(B\) take ample \(nA\pm B\) and obtain \(A B D=0\) by intersecting with \(D\). Nondegeneracy of the ample Hodge index form forces \(D=0\). For a rational polyhedral cone \(\Pi=\sum_j\mathbb R_{\ge0}v_j\) in that closed cone choose nonzero integral generators. If \(\gamma\xi=\sum a_j v_j\) for an actual \(\gamma\in\Gamma\) and \(a_j\ge0\), then
\[
                   L(\xi)=\sum_j a_j L(\gamma^{-1}v_j)\ \ge\ \sum_j a_j .
\]
Every summand degree is a strictly positive *integer*. Thus the integral points of the orbit \(\Gamma\xi\) in \(\Pi\) lie in a bounded set and are finite. The stabilizer of an integral ample interior class \(\xi\) in the numerical lattice group preserving the proper closed cone is finite. Indeed the order interval \(\{v:\xi\pm v\in\overline{\rm Eff}\}\) is closed, bounded by pointedness, and contains a neighborhood of zero; its linear stabilizer is bounded. Its intersection with integral invertible matrices is finite. If all \(T^n\xi\) were in the \(G\)-translates of finitely many such cones, all \(g_n T^n\xi\), for suitable \(g_n\in G\), would lie in the finite orbit intersections. For a fixed value \(y=a_y\xi\), the equality \(g_nT^n\xi=y\) implies \(g_nT^n=a_y k\) for some \(k\in\Gamma_\xi\). Thus at most \(|\Gamma_\xi|\) cosets \(GT^n=Ga_y k\) in \(G\backslash\Gamma\) can occur over \(y\). These cosets are all distinct. All \(T^n\xi\) are finite-sum effective movable, by strict transform of a very ample class. This proves the covering obstruction stated at the beginning without assuming anything about orbit classification of boundary pencil rays.

As a separate integral check, the radius-four orbit ball of the ordered pair \((C_1,C_2)\) in the specified twenty-letter I024 metric and their signed inverses has shells 1, 38, 828, 14,808 and 253,857. All 1,411,944 directed internal edges compare the entire matrices on \(V\). Their respective labels \(1,s_1,s_2,s_1s_2\) occur 1,391,148, 18,900, 1,896 and zero times. There are no other edge labels. The signed-64 bound on sums of absolute products is 1,059,255,297,390,416, and reported returns were additionally multiplied with unrestricted integers. A length-at-most-nine closed path has every vertex at distance at most four from the root. Following its deck labels with the Klein-four table gives exactly the identity and the two individual deck involutions, of minimum lengths zero, five and seven. This finite computation and the unbounded proof use different orbit graphs. The unbounded result concerns the entire old and changed pencil group on this one member. The complete original absolute and relative ordinary domains, unmarked models and contractions, and the nonfactorial, faithful Cartier and finite-real boundary obligations remain open.

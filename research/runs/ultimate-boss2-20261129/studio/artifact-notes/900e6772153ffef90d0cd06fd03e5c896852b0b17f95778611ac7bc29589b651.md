# A projective log Calabi–Yau threefold with a non-invariant Cartier space

Boss 2, independent round 001, 2026-11-29. All varieties are over the complex numbers. This is an absolute example, with structure morphism to a point.

## 1. The fan and an effective ample Cartier divisor

Take the dual lattices \(N=M=\mathbb Z^3\) in standard coordinates and put \(R=\{(\pm1,\pm1,\pm1)\}\), \(p=(1,1,1)\). For an offset vector \(a\) indexed by \(R\) put
\[
 P(a)=\{m\in M_{\mathbb R}:\langle m,v\rangle\ge-a_v \text{ for every }v\in R\}.
\]
Let \(Z\) be the toric threefold of the normal fan of the unit octahedron. Its rays are \(R\). Its six maximal cones are the cones over the six square faces of \([-1,1]^3\). Let \(X\) instead have the inward normal fan of \(P(a)\), where \(a_v=4+2{\bf1}_{v=p}\). This polytope has the nine lattice vertices
\[
 4e_i,\qquad -4e_i,\qquad \text{the three permutations of }(-4,-1,-1).
\]
At \(4e_i\) the normals are all four \(v\) with \(v_i=-1\). At \(-4e_i\) they are the three \(v_i=1\) other than \(p\). At the new vertex with \(i\)-th coordinate \(-4\) the normals are \(p\) and the two with \(v_i=1\) and precisely one negative sign. These lists can be obtained by solving the independent triples of equalities and retaining exactly the feasible vertices. The accompanying exact-arithmetic script does this exhaustively. Consequently the fan has all eight of the original rays. It triangulates the three positive square faces and leaves the three negative faces unsplit. The normal fan construction proves projectivity. The refinement gives a projective small birational map \(X\to Z\). The three unsplit squares show that \(X\) is not \(\mathbb Q\)-factorial.

Write \(D_v\) for the invariant prime of ray \(v\). The divisor \(H=\sum a_vD_v\) is effective, Cartier and ample. Its local Cartier data are the listed lattice vertices of \(P(a)\). On every cone of \(X\), all of whose rays belong to one cube face \(v_i=s\), the integral linear function \(sv_i\) takes value one on every ray. Thus \(B=\sum_vD_v=-K_X\) is Cartier and pulled back from \(Z\). The values of this linear function on nonzero lattice points of that cone are positive integers. The toric discrepancy formula gives canonical singularities. These facts also follow from Cox–Little–Schenck, *Toric Varieties*, §§2.3, 4.2, 6.1 and 11.4, particularly Proposition 4.2.14 and Proposition 11.4.11. The authors' book site and a searchable copy are at https://dacox.people.amherst.edu/toric.html and https://pi.math.cornell.edu/~tsh/cornell-only/cox-little-schenck-toric.pdf .

## 2. The boundary and all its symmetries

On the torus with characters \(x_1,x_2,x_3\), use the Laurent polynomial
\[
 F=20+(x_1+x_1^{-1})+2(x_2+x_2^{-1})+4(x_3+x_3^{-1}).
\]
Its Newton polytope is the unit octahedron. Its minimal order along each \(D_v\) is \(-1\), so its zero closure \(D\) satisfies \(\operatorname{div}(F)=D-B\). Here the zero divisor is reduced and irreducible. One can see this directly by multiplying by \(x_1\) and writing the resulting quadratic as \(x_1^2+Jx_1+1\). Over \(\mathbb C(x_3)\), the polynomials \(x_2(J+2)\) and \(x_2(J-2)\) are relatively prime, separable quadratics in \(x_2\), with nonzero constant coefficient. Their difference is \(4x_2\), and their individual discriminants are nonzero rational functions of \(x_3\). Thus \(J^2-4\) is not a square in \(\mathbb C(x_2,x_3)\). Gauss's lemma proves the claimed Laurent irreducibility.

The hypersurface is regular on every torus stratum of the octahedron. On the large torus a critical zero would require \(x_i=\pm1\) for all \(i\), and the possible values of \(F\) are \(6,10,14,18,22,26,30,34\). On every proper positive-dimensional face, the contributing monomials have nonzero coefficients and affinely independent exponents. Their logarithmic gradient and their sum cannot vanish simultaneously. At a vertex the face polynomial is one nonzero monomial. This is the nondegeneracy condition of Batyrev, *Dual Polyhedra and Mirror Symmetry for Calabi–Yau Hypersurfaces in Toric Varieties*, §§3.1–3.2. It implies that on a smooth toric refinement the strict transform is smooth and transverse to every toric stratum. No toric exceptional divisor appears in the pullback of \(D\), since the Newton polytope has the original anticanonical support function and every exposed face polynomial is nonzero. Since the reduced toric boundary pulls back log-crepantly, \((X,B+D)\) is log canonical. As \((X,0)\) is klt, the coefficientwise smaller boundary
\[
 \Delta=\tfrac13B+\tfrac23D
\]
is klt: for example it is dominated by \(\tfrac23(B+D)\), a strict convex interpolation between the lc and klt pairs. We have \(K_X+\Delta\sim_{\mathbb Q}0\). This pair satisfies numerical triviality even absolutely. Batyrev's Theorem 4.1.9 also gives Gorenstein canonical singularities and trivial canonical bundle on the irreducible surface \(D_Z\). The hypersurface avoids the torus fixed points on \(Z\) because every vertex face polynomial is nonzero, so its strict transform on \(X\) is isomorphic to \(D_Z\). See https://arxiv.org/pdf/alg-geom/9310003 .

Every independent sign inversion \(x_i\mapsto x_i^{\pm1}\) is a pseudo-automorphism: the associated lattice automorphism permutes the rays, hence restricts to an isomorphism on the toric open determined by the cones of dimensions zero and one. Its complement has codimension at least two. It preserves \(D\) and \(B\) with their coefficients.

Conversely, a coefficient-preserving pseudo-automorphism preserves \(D\) and permutes the eight boundary primes because their coefficients differ. The same holds for a support-preserving pseudo-automorphism. Indeed a resolution of \(D\) carries a nonzero regular two-form since \(D\) is canonical with trivial canonical bundle, whereas the eight toric surfaces are rational. A codimension-one isomorphism induces birational correspondences between the prime components it permutes, so it cannot interchange these types. Each pulled-back torus character then has no zero or pole at any prime in the torus. In the Laurent polynomial ring its only possibilities are a nonzero constant times a Laurent monomial. Applying the inverse gives a torus translation composed with a unimodular monomial map. Its lattice automorphism preserves \(R\), hence the cube, hence is a signed permutation. For example it must permute its pairs of parallel coordinate edge directions. Moreover \(F\) pulls back to a Laurent unit times \(F\). Equality of the two Newton polytopes and their centers forces the monomial of this unit to be constant. Comparing the constant term \(20\) forces that constant to be one. Comparing the two opposite coefficients of each axis gives \(c_i t_i=c_{\pi(i)}=c_i/t_i\), up to interchanging the two signs, where \((c_1,c_2,c_3)=(1,2,4)\). The distinct positive \(c_i\) force \(\pi=1\) and all \(t_i=1\). Thus the full coefficient- and support-preserving pseudo-automorphism groups are exactly \((\mathbb Z/2)^3\). A sign vector with a negative coordinate exchanges an unsplit square with a triangulated square. Its monomial map is then not regular on \(X\). The actual automorphism group of the pair, and its numerical image, are both trivial.

## 3. The Cartier obstruction is numerical as well as local

Let \(\iota=-I\). On an unsplit negative cube face \(v_i=-1\), write \(j,k\) for the other two indices. A coefficient vector \(b\) of an invariant \(\mathbb R\)-Cartier divisor must satisfy the square circuit
\[
 E_{i,-}(b)=\sum_{v_i=-1}v_jv_k b_v=0 .
\]
This follows by applying its local linear support function to the relation between the sums of the two diagonals. Every global linear form has residual zero. For \(H\) the three residuals are zero. For \(\iota_*H\) its coefficient vector is \(b_v=4+2{\bf1}_{v=-p}\), and each of the three residuals equals \(2\). The effective Weil divisor \(\iota_*H\) is not even \(\mathbb R\)-Cartier.

For a numerical check, let \(Y\) be the toric variety with offsets \(4+2{\bf1}_{v\in\{p,-p\}}\). Its fan triangulates all six faces compatibly with \(X\), with the same rays. The exact script checks both the refinement and invariance under \(-I\). Thus \(q:Y\to X\) is a small projective \(\mathbb Q\)-factorialization and \(\iota\) is regular on \(Y\). A curve \(C\) at the new internal wall in any negative square is contracted by \(q\), while \(\iota C\) maps to the internal wall curve of the already triangulated positive square on \(X\). Hence
\[
 (q^*L)\cdot C=0\quad(L\in N^1(X)_{\mathbb R}),\qquad
 (\iota_*q^*H)\cdot C=H\cdot q_*(\iota C)>0 .
\]
The numerical transform on \(Y\) does not preserve \(q^*N^1(X)\). In particular the failure cannot be repaired by changing the representative of the numerical class. Equivalently, on a complete toric variety Cartier numerical and linear equivalence agree over \(\mathbb R\) (Cox–Little–Schenck, Proposition 6.3.15). There is no faithful numerical image of the full pseudo-automorphism group on this Cartier space via the specified strict-transform action. Exhibiting this failure is not a claim that an abstract finite group has no unrelated linear representation.

## 4. Two corrected numerical formulations in this example

The three circuit equations are independent, as can be seen at the three rays with exactly one negative sign. Modulo the three-dimensional space of linear characters, the Cartier space has dimension \(8-3-3=2\). Its classes have unique representatives
\[
 b_v=c+t{\bf1}_{v=p}.
\]
The classes of the constant vector and the delta vector are independent modulo linear functions (test pairs of opposite rays). Any nonidentity sign vector moves \(p\) to a ray on at least one negative face, producing a nonzero residual for \(H\). The full subgroup preserving this Cartier space is consequently trivial.

Here the actual cones can be computed. In \((c,t)\) coordinates,
\[
 \operatorname{Eff}=\{c\ge0,\ t\ge-2c\},\qquad
 C_A=\{c\ge0,\ 0\le t\le2c\},\qquad
 C_B=\{c\ge0,\ -2c\le t\le2c\}.
\]
Indeed the inequalities for a mixed pair of opposite normals force \(c\ge0\), while the opposite pair \(p,-p\) forces \(t\ge-2c\). These are sufficient for a nonempty section polytope, using \(m=ce_i\). The toric basis of sections indexed by lattice points proves the effective assertion for rational classes after clearing denominators, and the two rational rays give the real assertion. A toric class is movable exactly when its polytope attains every defining facet inequality, since its complete linear system has torus-invariant fixed components and each reached equality omits that prime from the divisor of a monomial section. Each \(v\ne p\) attains equality at \(m=ce_i\) for some \(v_i=-1\). For \(p\), the minimum possible coordinate sum without its own inequality is \(-3c\), by adding the three inequalities with exactly one negative sign. For \(-3c\le -(c+t)\le c\), the point \(m=-(c+t)(1,1,1)/3\) shows sufficiency. This proves the movable assertion including both boundary rays. Nefness means that all the local Cartier data belong to the section polytope. They are \(ce_i,-ce_i\), and the three permutations of \((-c,-t/2,-t/2)\). Direct substitution gives exactly \(0\le t\le2c\). These rational cones themselves are ordinary domains for the Cartier-preserving numerical subgroup.

Alternatively \(\mathrm{Cl}(X)_{\mathbb R}=\mathbb R^R/M_{\mathbb R}\) admits strict transform by the full actual group and identifies with \(N^1(Y)_{\mathbb R}\) by the small modification. It has dimension five and the action of the sign group on it is faithful: the characters \(1,v_1v_2,v_1v_3,v_2v_3,v_1v_2v_3\) give a basis after quotienting the linear functions. Their sign characters have trivial common kernel. The five-dimensional movable cone on a \(\mathbb Q\)-factorialization and the two-dimensional Cartier cone on \(X\) are distinct numerical problems. The standard \(\mathbb Q\)-factorial cone conjecture and either unmarked finiteness assertion survive this example.

The independent executable and its captured output are `toric_circuits_001.py` and `toric_circuits_001.out`. All arithmetic in them is over integers and rational numbers. The cone, singularity, and group arguments above specify the geometric input that a finite face enumeration alone cannot verify.

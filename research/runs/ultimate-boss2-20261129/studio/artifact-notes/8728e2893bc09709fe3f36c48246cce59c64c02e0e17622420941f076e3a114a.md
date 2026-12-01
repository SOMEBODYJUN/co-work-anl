# The two degree-nine level divisors and the polarized two-pencil stabilizer

Independent R021, original-author proof on the specific R016 complex diagonal threefold \(R\), with zero boundary over a point. Let \(F\) be its original abelian pencil, \(x\) its three conic-plane marking, \(P_x=3L_x\) the sum of the 27 marked primes, \(H_x=4L_x-F\), and \(W_x\) the normal birational polarized contraction of \(L_x\). Then
\[
 \operatorname{Stab}_{\operatorname{PsAut}(R)}
      \bigl(\{[F],[H_x]\}\bigr)=\operatorname{Aut}(W_x,L_x)=\{1\}.
\]
R018 produces actual maps carrying one pencil to the other. This theorem says that none interchanges the two pencils on this member. The computation determines both transverse degree-nine divisors on one specified elliptic mark of the minimal abelian surface and all their section values in the original Mordell–Weil group.

## Original plane and elliptic coordinates

Write \(A\) for the original plane line and \(E_i\) for the exceptional sections of its cubic pencil, with indices in the following order.
\[
 \begin{array}{c|ccc|ccc|ccc}
 i&0&1&2&3&4&5&6&7&8\\ \hline
 r_i&-1/4&-2&1/2&-4/3&2&-1/2&3&-4/5&5/4
 \end{array}
\]
The basepoints are \(p(r)=[r^2:r:r^3+1]\) and \(O=E_4\). Put \(I_j=\{3j-3,3j-2,3j-1\}\), \(D_j=2A-\sum_{i\in I_j}E_i\), \(1\le j\le3\). Let \(h(B)\) be the section point of the class \(B|_E-(\deg B|_E)[O]\) on the old generic elliptic curve \(E\). For \(a=h(A),e_i=h(E_i),h_j=h(D_j)\) the relations are \(e_4=0,\ \sum e_i=3a,\ h_1+h_2+h_3=3a\). The two input residues are the classes of \(h_1,h_2\) in \(\Lambda/3\Lambda\), \(\Lambda=E(\mathbb C(z))\). Write \(K=\mathbb C(s)\) for the reflected function field and identify the old base by the exact R018 projectivity \(z=\gamma(s)\). The curve isomorphism and every section value calculated here are defined over \(\mathbb Q(s)\).

The chosen prime \(M\) fixes the first ordered chord point \(q_1=m=e_3\). Its old elliptic surface is the original surface \(Y\) in coordinate \(q=q_2\), with third chord point \(q_3=T-q,\ T=a-m\). Denote this latter involution by \(\tau\). The two plane systems on \(M\) are \(D_2,\tau^*D_3\). Let \(b=a-e_5\). This is the section in the second conic plane contracted from the original line through \(p(r_4),p(r_5)\), opposite \(p(r_3)\). The distinguished center in the third conic plane comes from \(q_3=m\). On \(Y\) the two ruling classes, both of fiber degree two, are
\[
             f_1=D_2-S_b,\qquad f_2=\tau^*(D_3-S_m).
                                                               \tag{1}
\]
Here \(S_t\) denotes the old section of a point \(t\). The R018 center indices in the ordered list for these two planes are 6 and 3. The birational surface to which these rulings map is the same quadric \(U=\mathbb P^1_u\times\mathbb P^1_v\) on both small models.

The two nine-term divisors below are on the image of \(M\)'s reflected generic elliptic curve in the minimal abelian surface \(A_s\) of R018. We write this curve \(C_0\). Blowing up a smooth point on an elliptic curve leaves its strict transform isomorphic to the curve, so we can compare point divisors before and after the surface blowups. Tracking the centers matters for the multiplicities in this comparison.

## An explicit lift of the marked curve isomorphism

In the exact ruling coordinates of R018, write \((A_o,B_o)\) for the old biquadratic pair and \((A_n,B_n)\) for the reflected pair. Use their original primitive coefficient vectors in reflected_mark_invariants_018.out. In these coordinates the map from the old quadric to the reflected quadric over \(\mathbb Q\) is
\[
 \theta(u,v)=
 \left(\frac{-776860v+340062}{45255v+783009},
       \frac{35739u-19494}{-930u+58280}\right).                  \tag{2}
\]
Let \(\gamma(s)=(g_{11}s+g_{12})/(g_{21}s+g_{22})\) with the four fixed integers in R018, and let \(\theta^\natural\) mean homogeneous pullback of the two \((2,2)\) forms by the two indicated integral matrices, including the ruling swap. Direct coefficient identities give
\[
 \theta^\natural A_n=k(g_{22} A_o-g_{12} B_o),\qquad
 \theta^\natural B_n=k(-g_{21} A_o+g_{11} B_o),
 \quad k=3761664304254791641875.                                \tag{3}
\]
Thus \(\theta\) maps the old curve over \(z=\gamma(s)\) to the actual reflected curve over \(s\). Its Jacobian sign can also be read from the residue differential. For \(G=A-wB\) take \(\omega=du/G_v\). On \(G=0\) this equals \(-dv/G_u\). If the two matrices in (2) have determinants \(d_1,d_2\), the chain rule in (3) gives
\[
  \theta^*\omega_n=-\frac{d_1d_2}{k(g_{21}s+g_{22})}\omega_o
          =\frac{520}{1519(g_{21}s+g_{22})}\omega_o .
\]
This is the pullback differential of the R018 old-to-new Weierstrass scaling by \(1519(g_{21}s+g_{22})/520\). The binary-quartic projection on the first ruling gives the same differential normalization on both curves. The only possible origin-preserving sign on the generic curve is \(\pm1\), since its geometric endomorphism ring is \(\mathbb Z\). The displayed formula identifies the chosen sign. Translation of the based origin below keeps this differential unchanged.

Here are all eight reduced basepoints of each biquadratic pencil, matched by (2).

| Old index | Type | Old \((u,v)\) | Reflected \(\theta(u,v)\) |
|---:|---|---|---|
| 0 | \(Q\) | \((-152/3,-31407/1190)\) | \((-152/3,-183027/10540)\) |
| 1 | \(Q\) | \((-18,-147288/385)\) | \((-18,-165699/18755)\) |
| 2 | \(R\) | \((-2/3,-114/155)\) | \((62/51,-114/155)\) |
| 3 | residual | \((0,-20577/7990)\) | \((144/41,-9747/29140)\) |
| 4 | \(Q\) | \((3/8,1083/18515)\) | \((3/8,-9747/92690)\) |
| 5 | \(R\) | \((6/11,0)\) | \((314/723,0)\) |
| 6 | \(R\) | \((188/3,\infty)\) | \((-22196/1293,\infty)\) |
| 7 | residual | \((\infty,131043/1715)\) | \((-167/12,-11913/310)\) |

One can recover these points from the two one-variable resultants for each pencil. Each homogeneous resultant of degree eight has eight distinct rational roots, including the point at infinity when the affine degree is seven. Evaluating both bihomogeneous forms at the 64 possible pairs leaves the eight displayed points, with distinct coordinates in both rulings. The nonzero resultants exclude common components and \((2,2)^2=8\) proves all eight points simple. The program also fits the two projectivities from three-element frames and tests all eight point pairs. No ruling-preserving map sends one full configuration to the other. Only (2) works with a ruling swap. Equations (3) verify its effect on the actual pencil generators, independently of matching their base loci.

On the first small model the mark is the blowup of \(U\) in three \(Q_i\) and three \(R_j\). If the two distinguished sections map to graphs \(\Gamma_1,\Gamma_2\), then \(Q_i\) lies on \(\Gamma_1\) and \(R_j\) on \(\Gamma_2\). By the R010 crossing calculation the opposite centers \(Q_i^*\) retain the first coordinate of \(Q_i\) and lie on \(\Gamma_2\). The \(R_j^*\) retain the second coordinate of \(R_j\) and lie on \(\Gamma_1\). The table has exactly three common first coordinates and three common second coordinates, on disjoint index sets. This identifies the six centers and shows that (2) sends each to its corresponding opposite center. The map interchanges \(\Gamma_1,\Gamma_2\), as follows by evaluating on the three points of each graph. It therefore lifts to the two six-point blowups, and then to the full rational elliptic surfaces by blowing up the two remaining points on each. On the old side these last two curves are the common exceptional sections of the two plane maps contracted in the first flop.

The old residual sections have \(q=T\) and \(q=T-e_5\), respectively. In fact \(q_3=e_4=0\) or \(q_3=e_5\), and the two old chords are the joins of \(p(r_3)\) with \(p(r_4)\) or \(p(r_5)\). In the second conic plane these joins go to the corresponding opposite vertices. Projecting their vertices and the third-slot basepoint in (1) gives old indices 3 and 7 in that order. Hence the two reflected residual points are specifically those in rows 3 and 7. R018 identifies the reflected generic surface on the opposite threefold as \(A_s\) blown up in 18 proper transverse triple centers. Its blowup exceptional curves are the 18 base rulings of the opposite pencil. On the marked prime containing \(C_0\) the two incident rulings meet the prime in the two basepoints of its anticanonical pencil. This follows also on the actual transported first small model, where contracting the two contained old sections on the mark creates precisely these two pencil basepoints. These are the two intersections on \(C_0\) at which one neighbor of each transverse direction disappears on taking strict transforms. Each such intersection on \(A_s\) has multiplicity one by the unimodularity of the distinct elliptic directions. On the elliptic surface of the mark the points are represented by the exceptional sections over the two residual basepoints.

## Which seven sections come from each transverse direction

For this paragraph, pull back from the opposite marked elliptic surface by (2) and write all classes on the old \(Y\), regarded as the eight-point blowup of \(U\). We also write \(f_i\) for the ruling divisor there, \(E_{Q_i}, E_{R_j}\) for its six indicated exceptional sections, and \(Z_4,Z_5\) for the two residual sections. Each \(\Gamma_i\) in a divisor list denotes its strict transform. Thus
\[
 \Gamma_1=f_1+f_2-\sum_i E_{Q_i},\qquad
 \Gamma_2=f_1+f_2-\sum_j E_{R_j}.
\]
The two other plane systems on \(M\) determine the following sets of nine sections on \(Y\) in the old six-point model.
\[
 \begin{array}{c|c|c|c|c}
 &\text{triple point section}&\text{three simple sections}
 &\text{three double sections}&\text{common pair}\\ \hline
 D_2&\Gamma_1&E_{R_j}&f_1-E_{Q_i}&Z_4,Z_5\\
 \tau^*D_3&\Gamma_2&E_{Q_i}&f_2-E_{R_j}&Z_4,Z_5 .
 \end{array}                                                     \tag{4}
\]
Here simple, double and triple give the multiplicity of that exceptional section's point in the other linear system, as in R010 and R015. For example the strict lines from the triple point through the three double points contract to the \(Q_i\), while the other three simple exceptionals contract to the \(R_j\). A double section in the first plane has first ruling constant and meets the exceptional over the corresponding \(Q_i\) once. Exchanging the two planes gives the other row.

On the opposite six-point model the intersections of \(M\) with other marks give six exceptional curves over \(Q_i^*,R_j^*\), six fibers (first-coordinate fibers through \(Q_i^*\), second-coordinate fibers through \(R_j^*\)), and the two distinguished graphs. The six exceptions come from the 81 ordinary flops. At a transverse center two marked primes meet the old flopping curve in their transverse points, and both contain the new ruling. The other eight curves come from original distinct-color pairs with missing plane degree two or three. R015's intersection bound is exactly fourteen with anticanonical degree one on this prime, so these account for all strict-transform intersections with \(C_0\). None of their section curves passes through a residual pencil basepoint on its six-point surface model. Indeed its strict transform would then be a smooth rational vertical curve on the full rational elliptic surface, which is isomorphic by (3) to \(Y\) with all fibers integral of arithmetic genus one.

The pullback in (2) exchanges the rulings and exchanges the two underlying graphs. Consequently its fourteen section curves consist of \(E_{Q_i},E_{R_j}\), the fibers \(f_2-E_{Q_i}, f_1-E_{R_j}\), and \(\Gamma_1,\Gamma_2\). Their partition into the two transverse blocks is forced. Within each block the section curves on the minimal elliptic surface of the mark are mutually disjoint. To justify this use the realized R018 normalization of \(A_s\simeq E^2\) and R014's actual equality theorem. The nine levels of each quotient row are the nearest simplex at its output center, so their mutual height differences have square two. The corresponding sections on the old relatively minimal elliptic surface are disjoint. The isomorphism of the elliptic curves of this mark extends over their relatively minimal elliptic surfaces, here also given explicitly by (2)–(3), up to translation and a common sign. On \(C_0\), each of the two transverse quotient rows has the same parameter after orienting the third row as their sum. This transfers the disjointness within each block to the displayed section curves.

Let a positive intersection of two of the fourteen be an edge. Its sections must be in different blocks. The graph is connected. The three \(f_2-E_{Q_i}\) meet all three \(f_1-E_{R_j}\). Every \(E_{Q_i}\) joins its \(f_2-E_{Q_i}\) to \(\Gamma_1\), and every \(E_{R_j}\) joins its \(f_1-E_{R_j}\) to \(\Gamma_2\). Applying the full intersection form \(f_1f_2=1,\ E_t^2=-1\) and reinserting the two residual sections gives the completed blocks
\[
 \begin{array}{c|c|c|c|c}
 \mathcal A&\Gamma_1&E_{R_j}& f_2-E_{Q_i}&Z_4,Z_5\\
 \mathcal B&\Gamma_2&E_{Q_i}& f_1-E_{R_j}&Z_4,Z_5 .
 \end{array}                                                      \tag{5}
\]
In each row all nine are mutually disjoint. Compared with (4), each of the three double sections in the first row has its group value shifted by \(h(f_2-f_1)\), while each double section in the second row is shifted by its negative. This uses restrictions of actual divisor classes on \(Y\) to its elliptic generic fiber.

## The actual nine-point divisors, origins and sums

For the coordinate \(\tau(q)=T-q\), a line bundle of degree \(d\) and sum parameter \(w\) pulls back to one of sum \(dT-w\). Substitution in (1) yields
\[
 \delta=h(f_2-f_1)
        =2T-(h_3-m)-(h_2-b)=a-h_3 .
\]
The last equality uses \(b=a-e_5,\ h_2=2a-m-e_5\). In the original \(q\) coordinate, the two sets of \(K\)-points on \(C_0\) in (5) are
\[
 \begin{split}
  \mathcal A_0 &= \{b,\ e_6,e_7,e_8,\
               e_0+\delta,e_1+\delta,e_2+\delta,\ T,T-e_5\},\\
  \mathcal B_0 &= \{T-e_i:0\le i\le8\}.
 \end{split}                                                       \tag{6}
\]
To see the labeling, the old \(D_2\)-exceptionals on this mark consist of \(e_i\) for \(i\notin I_2\) and the three residual points \(a-e_i-e_j\) of the joins in \(I_2\). The old \(\tau^*D_3\)-exceptionals have values \(T-e_i\) for \(i\notin I_3\) and \(e_i+e_j-m\) for pairs in \(I_3\). The two lists intersect in \(T,T-e_5\). The triple sections are \(b,T-m\), respectively. In the first list the three double sections are \(e_0,e_1,e_2\) and the simple ones \(e_6,e_7,e_8\). Indeed for \(i\) in either of these triples the missing chord point \(T-e_i\) is the old join of \(p(r_3),p(r_i)\). That join has \(D_3\)-degree two if \(i\in I_1\) and one if \(i\in I_3\). In the second list the three simple ones are \(T-e_i,\ i\in I_1\), for the original joining line has \(D_2\)-degree one. The remaining three doubles are \(e_i+e_j-m\) for pairs in \(I_3\). Subtracting \(\delta=\sum_{i\in I_3}e_i-a\) sends these to \(T-e_k\) for the omitted \(k\in I_3\). This proves (6) from the geometric sections. The exact program checks every one of the old plane degrees and the height-two differences within all four nonuples.

We now specify the R018 normalized triangle and its origin. Take \(C_1\) to be the original slot-three mark \(q_3=m\) and \(C_2\) the original slot-two mark \(q_2=b\), intersected with the reflected generic surface. On the opposite quadric their curves of intersection with \(M\) come respectively from \(\Gamma_2,\Gamma_1\). After \(\theta^{-1}\) they give \(\Gamma_1,\Gamma_2\) on the old surface, with \(q\)-values \(b,T-m\). These are sections of opposite rows of (5). The pair \(C_1,C_2\) also has a surviving degree-one intersection. Its missing first-slot section has label \(a-b-m=e_5-m\), represented on \(Y\) by \(O+E_5-E_3+F_Y\). Its \(D_1\)-degree is three, giving the surviving \((1,1)\)-graph in R015. Thus these three marks form a triangle of actual degree-one neighbors. Use \(C_0\cap C_1\) as Albanese origin and the map \(q\mapsto q-b\) after \(\theta^{-1}\) to identify the horizontal subgroup with \(E\). Take the vertical subgroup from \(C_1\) and the third subgroup from translating \(C_2\). R018's two projection isomorphisms and minus sign on the vertical coordinate give quotient rows \(e_1^{\rm row},e_2^{\rm row},e_1^{\rm row}+e_2^{\rm row}\). The second coordinate on \(C_0\) is zero. The first row vanishes on \(C_1\), and the first and sum rows on \(C_0\) both read \(q-b\). In particular the transverse blocks in this order are the first and sum rows, respectively.

For a point \(r\in E(K)\), denote its effective degree-one divisor by \([r]\). The requested intersection divisors on the minimal \(A_s\), written on its horizontal elliptic mark, are
\[
       \mathcal D_1=\sum_{r\in\mathcal A_0}[r-b],
       \qquad
       \mathcal D_{1+2}=\sum_{r\in\mathcal B_0}[r-b].                    \tag{7}
\]
The same two points \([T-b]\) and \([T-e_5-b]\) occur once in each divisor. The other seven differ in the two rows. In particular both divisors are reduced of degree nine. The points at the proper blowup centers have been counted on the minimal surface.

The sum of the nine old plane values in (4) is \(3h_2\) for its first row and \(9T-3h_3\) for the other. Equivalently sum their exceptional divisors as \(3D-F_Y\) and restrict to the generic curve. Using the R014 nine-simplex centroids in (5)–(7) yields
\[
 \begin{split}
   9y_1 &=3(h_2+\delta)-9b ,\\
   9(y_1+y_2)&=9T-3(h_3+\delta)-9b=6a-9m-9b .
 \end{split}                                                        \tag{8}
\]
The second formula also follows immediately by summing the original nine exceptionals in the second line of (6). The original group has no torsion. Consequently
\[
  3y_1=h_2+a-h_3-3b,\qquad
  3y_2=a+h_3-h_2-3m,\qquad 3(y_1+y_2)\equiv2a\pmod{3\Lambda}.          \tag{9}
\]

## Integral lattice decision

The quotient \(\operatorname{Pic}(Y)/(\mathbb ZO+\mathbb ZF_Y)\) is \(\Lambda\) via \(h\). Indeed all degree-zero generic classes extend, and after subtracting the degree times \(O\), any generic principal relation leaves only vertical divisors. All fibers are reduced and irreducible. The blowup description of \(Y\) gives an integral basis
\[
                    (a,e_0,e_1,e_2,e_3,e_5,e_6,e_7)
\]
by eliminating \(e_4=0\) and \(e_8=3a-\sum_{i\ne8}e_i\). The standard positive height is the negative intersection on the orthogonal complement of \(O,F_Y\), as one also obtains by orthogonalizing the integral lift in the replay. This agrees with the section lattice input of R006. [Shioda, §§1 and 4](https://www.numdam.org/article/AST_1992__209__99_0.pdf)

In this integral basis the two actual sums are \(9y_1=(3,-3,-3,-3,-6,3,0,0)\) and \(9(y_1+y_2)=(-3,0,0,0,-9,9,0,0)\). The residues are as follows.

| Residue | \(a\) | \(e_0\) | \(e_1\) | \(e_2\) | \(e_3\) | \(e_5\) | \(e_6\) | \(e_7\) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| \(3x_1\) | 2 | 2 | 2 | 2 | 0 | 0 | 0 | 0 |
| \(3x_2\) | 2 | 0 | 0 | 0 | 2 | 2 | 0 | 0 |
| \(3y_1\) | 1 | 2 | 2 | 2 | 1 | 1 | 0 | 0 |
| \(3y_2\) | 1 | 1 | 1 | 1 | 2 | 2 | 0 | 0 |

The first two rows cannot span \(2a\) modulo three. Its zero \(e_0,e_3\) entries would force the coefficients of both rows to vanish. The last two rows add to \(2a\). Thus no invertible two-by-two matrix modulo three takes this ordered output to the input, in particular none of the twelve integral triangle isometries. The two height planes intersect exactly in the common fourth projective line \(\mathbb F_3(3x_1-3x_2)=\mathbb F_3(3y_1-3y_2)\). Each of the three projective level lines in one plane misses the other plane. This also follows by expressing the four table rows in the independent span of \(a,e_0+e_1+e_2,e_3+e_5\).

The actual ordered-stabilizer and twelve-matrix equivalence checked in pencil_tree_check_021.md now prove the claimed trivial polarized and unordered stabilizers. In particular the polarized identification \(W_x\simeq W_y\) in R018 is unique between these two polarized targets, and both are one unmarked isomorphism type. Different choices of a normalized triangle or of an allowed sign can replace the actual changed-pencil map by composition with an old-frame isomorphism. The intrinsic stabilizer is decided using the single actual choice constructed here.

All conclusions concern the marked R016 member. The full absolute finite-sum group cover, its unmarked-model and contraction counts, and the rank of the trace form on the actual rank-nine exceptional Hilbert algebra of R019 remain open. The all-member changed-pencil map and the unrestricted absolute and relative A/B/C and formulation bridges of the original mission also remain open.

## A smaller next calculation for the actual linear action

The two sets of points just computed determine a basis after their source labels are matched. In R006's coordinates, project a divisor \((Q,\lambda,d)\) to \((Q,\lambda)\). The nine level primes in the first row project to nine independent vectors, since their points are an affine eight-simplex and have a common nonzero row matrix. The same holds for the sum row. Their differences span the two independent eight-dimensional section slots for these two independent quotient rows, and their row matrices are linearly independent. This gives rank eighteen. The target level \(G_{e_2^{\rm row},0}\), the image of \(M\), adds a third independent symmetric matrix, and the target \(F\), the image of \(H_x\), restores the vertical coordinate. These twenty vectors form a rational basis of the full numerical space.

It therefore suffices to assign to each of the eighteen now explicit target primes its individual source marked prime. Fourteen assignments can be checked on the seven visible section curves on each side of (5). The other four must be matched in pairs at the two actual base rulings through the residual points in the table. A next calculation can first restrict the known polarized incidence pairing to these labeled candidates, then distinguish any surviving ambiguity on the actual base rulings or by restriction to the neighboring mark \(C_1\). Uniqueness among candidates forced by these geometric data would determine the entire actual operator from this rational basis. At present (6) determines the two level sets, and (9) determines their based centroids. These statements suffice for the involution test without a full matrix.

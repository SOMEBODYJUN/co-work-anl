# An exact full-group minimum at the independent three-shallow divisor

Let \(Y\to B=\mathbb P^1_{\mathbb C}\) be a rational elliptic surface with section and twelve integral nodal fibers. Put \(R=\operatorname{Bl}_{\Delta}(Y\times_B Y)\), with old fiber \(F\). Work over a point on this smooth projective threefold with trivial canonical class and zero boundary. Let \(G\) be its full group of actual pseudo-automorphisms, using the faithful numerical image for cone statements. Write \(G_{v,t}\) for the prime level \(vx=t\) of a primitive integral row and an old section \(t\in\Lambda=E_8\). Independent R006, absolute_banana_cones_006.md §§1–2, proves
\[
 G_{v,t}=(v^{\mathsf T}v,v^{\mathsf T}t,|t|^2/2-1),\qquad
 F=(0,0,1),\qquad \operatorname{Pic}(R)=N^1(R)_{\mathbb Z}.
\]
In these three coordinates \(T(D)=\operatorname{tr}Q(D)\) is the trace of the restriction to the original generic abelian surface \(E^2/\mathbb C(B)\). Integral changes of elliptic basis act by actual pseudo-automorphisms. The three rows \(v_1=e_1,v_2=e_2,v_3=e_1+e_2\) give regular projections to \(Y\). These model inputs apply to every indicated nodal member. Bryan describes the generic banana construction in §§3.5 and 5. [Primary source](https://arxiv.org/html/1902.08695v1)

For each row take nine disjoint old sections. Denote the 27 resulting prime divisors by \(S_{it}\), and put \(P=\sum S_{it}\). No relation among the centers of the three simplices is required for the minimum
\[
                     \min_{g\in G} T(g^*P)=36=T(P).                    \tag{1}
\]
At equality the 27 image primes consist of nine section levels in each of exactly three old directions. Up to changing the sign of one coordinate, these are \(e_1,e_2,e_1+e_2\). Within each direction the nine sections are disjoint. In particular \(Q(g^*P)\) has diagonal entries 18 and off-diagonal \(9\) or \(-9\). The three image simplices need not be presumed to preserve the original grouping or to have compatible centroids. The independent three-shallow configuration of R008–012 is included.

## Rigid sums survive every small map

An effective integral divisor is called rigid here if it is the only member of its complete linear system. Each \(S_{it}\) is rigid, since it pulls back a section of self-intersection \(-1\) under a projection with connected fibers. Every pair among the 27 has a rigid sum. In one row, disjointness gives intersection \(-1\) with each surface section on \(Y\), forcing both components. In two different rows use an old unimodular basis change. On the generic \(E^2\) the sum has line bundle the exterior product of two degree-one line bundles. There is one generic divisor, comprising the two distinct components. Any global member must then contain both horizontal closures, leaving an effective linearly trivial divisor, necessarily zero on a projective variety. A pseudo-isomorphism identifies complete linear systems and their members on the common codimension-one open. All 27 strict transforms remain distinct rational rigid primes, and the sum of every two remains rigid.

An old vertical prime, including a singular fiber, is a whole reduced fiber with a moving pencil. None is an image prime. A nonzero effective divisor on the generic abelian surface is nef and has nonzero positive-semidefinite integral \(Q\) (intersection with an ample class excludes numerical zero). Each image prime has positive integer trace.

For a horizontal prime of rank-one matrix, an old unimodular transformation brings it to \(\operatorname{diag}(m,0)\), \(m>0\). Its generic line bundle is the exterior product of two line bundles of degrees \(m,0\), by the integral Picard calculation of R006. Effectivity forces the degree-zero second factor to be trivial. The integral generic divisor comes from a single closed point of degree \(m\) on the first \(E\). Its closure is birational to the base change of \(Y\) by the normalization \(C\) of the corresponding curve of degree \(m\) over \(B\). If \(m=1\) it is the old section level. For \(m\ge2\) this surface is not rational. Positive genus of \(C\) already suffices. For rational \(C\), the resolved surface has canonical bundle pulled back from \(K_C\otimes\psi^*\mathcal O_B(1)\), of degree \(m-2\), so has a nonzero holomorphic two-form. Indeed \(K_Y=-F_Y\) gives the old relative dualizing bundle pulled back from \(\mathcal O_B(1)\). Base change preserves this bundle in the flat Gorenstein family. Above a node with ramification index \(e\) the equation becomes \(xy=u^e\); the resolution is crepant, since adjunction on the exceptional \((-2)\)-chain and its nonsingular intersection matrix give zero discrepancies. This pays the possible ramification over bad fibers.

Trace one forces a rank-one matrix of coordinate direction. Trace two for a rational prime forces one of \((1,1),(1,-1)\) up to sign. The rank-one multiple of a coordinate row was just excluded. The only positive-definite possibility is \(\operatorname{diag}(1,1)\), whose product of degree-one line bundles has a reducible unique generic divisor. Both components are defined over the original field.

In a fixed primitive row, two distinct section levels whose sum is rigid must be disjoint as sections of \(Y\). Otherwise \(c=S_uS_v\ge1\), and surface Riemann–Roch gives \(\chi(\mathcal O_Y(S_u+S_v))=1+c\). Its second cohomology vanishes by the negative old fiber degree of \(K_Y-S_u-S_v\). Thus \(h^0\ge2\), also after pullback and an old basis change. At most nine such sections fit in a row. Indeed their section labels have squared mutual distances two by the old intersection formula. The differences from one vertex have positive-definite Gram matrix with diagonal two and off-diagonal one, giving at most eight differences.

At most 18 transformed primes can therefore have trace one. The others have trace at least two, so the sum is at least \(18+2\cdot9=36\). The identity attains this value. Equality forces nine in each coordinate row and precisely nine further trace-two primes.

The two diagonal directions cannot both occur. For labels \(u,v\) on \((1,1),(1,-1)\), put \(z_1=(u+v)/2,\ z_2=(u-v)/2\). Take \(t\in\Lambda\) nearest \(z_1\), and let \(t'=t-v\). Both distances are \(\rho\le1\) by the \(E_8\) covering radius. The integral coordinates give
\[
 G_{(1,1),u}+G_{(1,-1),v}=
 G_{e_1,t}+G_{e_1,2z_1-t}+G_{e_2,t'}+G_{e_2,2z_2-t'}
                           +(2-2\rho^2)F .                             \tag{2}
\]
Both sides have the same \(Q,\lambda\). The respective section polynomials at \((z_1,z_2)\) have values \(-2\) on the left and \(2\rho^2-4\) on the four coordinate terms. The last coefficient is a nonnegative integer since \(2(z_1-t)\in\Lambda\) has even square. Equation (2) is linear equivalence. Its effective right side differs from the left on the generic fiber. Such a pair cannot be rigid. This completes (1) and its equality assertion.

## The rank obstruction and allowable reassignments

Here is an independent rank obstruction to a putative trace of 27. In the source configuration, any selected \(n_i\) levels of color \(i\) are linearly independent, by affine independence of their section labels. Two colors together still have rank \(n_i+n_j\). When all three occur, the three independent \(Q\) rows force coefficient sum zero in each color of a relation. The two \(\Lambda\)-coordinates force the same signed vector in all three difference spaces. Thus the relation space has dimension at most \(\min_i(n_i-1)\). The rank is at least the sum of the two largest \(n_i\) plus one when all colors occur.

The span of all section levels in one target coordinate direction has dimension ten by R006. If all 27 images had trace one, let \(a\le b\le c\) be the three counts sent to one coordinate direction. If \(0<a\le c<9\), the rank bound in both directions gives \(b+c\le9,\ a+b\ge9\). This forces \(a=c\) and \(2a=9\). If \(a=0,c<9\), all three colors occur in the second direction, where the same bound gives \(a+b\ge9\), contradicting \(b<9\). If \(a=0,c=9\), each direction already has nine from a different color. Independence of two colors allows at most one middle-color label in each direction. Exchanging directions covers \(a>0,c=9\). Thus trace 27 is impossible even before the pair-rigidity bound.

For the independent shallow triple, precisely 488 unordered partitions survive the following two necessary linear and rank conditions for reassigning the 27 labels at equality. They are candidate partitions.

The indicator of any one target direction on the image primes is a linear functional of \(Q\) there, since the three target rank-one matrices are independent. Its pullback extends linearly on the original 27. For the original nearest simplices \(T_i\) with centroids \(x_3=x_1+x_2\), assign indicators \(b_{it}\in\{0,1\}\) and put \(w_i=\sum_{t\in T_i}b_{it}(t-x_i)\). Extension to a linear functional is equivalent to \(w_1+w_2=w_3\). Indeed the centered vertices have frame operator the identity in their eight-space: their Gram matrix has diagonal \(8/9\) and off-diagonal \(-1/9\). Hence \(w_i\) is the unique gradient of the affine interpolant. The coordinate \(|t|^2/2\) is affine on nearest labels, with gradient \(x_i\); its gradients are compatible. Conversely the sixteen slot coordinates give arbitrary compatible gradients, and the three independent \(Q\) rows allow arbitrary constants. The nine members of a target direction have rank nine, and their complement has rank eighteen by independence of the two other rows and their own simplices. Both rational ranks are necessary in the source.

The accompanying exact program uses the R008 doubled-lattice representative and the R009 classification of independent triples. It enumerates the \(2^9\) subsets of each simplex, joins compatible gradients by addition, tests both ranks, and partitions into three blocks. This is finite incidence data and does not posit that a marking isometry acts on the surface.

| Sorted counts across the three source colors in a nine-element block | Blocks |
|---|---:|
| \((0,0,9)\) | 3 |
| \((0,3,6)\) | 162 |
| \((1,1,7)\) | 81 |
| \((2,2,5)\) | 81 |
| \((3,3,3)\) | 165 |

The 492 blocks give 1, 54, 108, 108 and 136 partitions with all three blocks of the same respective type. Another 81 partitions consist of one \((0,0,9)\) and two \((0,3,6)\). These 488 possibilities do not assert realization by any specific pseudo-map. The companion treats the actual equality maps and the central perturbations.

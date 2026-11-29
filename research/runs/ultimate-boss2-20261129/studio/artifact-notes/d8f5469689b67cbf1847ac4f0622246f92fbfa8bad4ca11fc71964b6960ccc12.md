# An actual ineffective plane, a finite deck extension and a parabolic boundary

Independent dispatch 003. This example computes both full faithful numerical groups. It is a positive test of higher-rank Stein descent and does not settle the coupled-pencil case of the companion manuscript.

## 1. One elliptic factor

Over \(\mathbb C\), let \(Y\to B=\mathbb P^1_{[s:t]}\) be the relatively minimal Weierstrass elliptic surface with zero section, fundamental bundle \(\mathcal O(1)\), and coefficients \(A=s^4,\ B_6=t^6\) in \(y^2=x^3+Ax+B_6\). The discriminant factor \(4s^{12}+27t^{12}\) has twelve distinct zeros and no root at \(s=0\) or \(t=0\). The fibers there are integral nodal \(I_1\)'s, all others smooth. The Weierstrass total space is smooth, since the discriminant is simple at each singular fiber. This is a rational elliptic surface with \(K_Y=-F\) where \(F\) is a fiber: the canonical bundle formula gives \(K_Y=r^*\mathcal O(-1)\) and \(R^1r_*\mathcal O_Y=\mathcal O(-1)\), so \(q=0\) and Castelnuovo's criterion applies. The nonconstant \(j\)-invariant is \(1728\cdot 4s^{12}/(4s^{12}+27t^{12})\). The generic elliptic curve \(E\) over \(k=\mathbb C(B)\) therefore has \(\operatorname{End}(E_{\bar k})=\mathbb Z\) (a CM \(j\) is constant) and origin-preserving automorphisms \(\{\pm1\}\) after any extension. [Rick Miranda, *The basic theory of elliptic surfaces*, III.1 and IV.1](https://www.math.colostate.edu/~miranda/BTES-Miranda.pdf)

Let \(Z=Y\times_B Y\), and \(R\) the blow-up of the ideal of its diagonal. The only singularities of \(Z\) are the 12 pairs of identical nodes. Locally on the two factors the base parameter is \(xy=uv\); choose the same coordinates in each, and write \(a=x-u,\ b=y-v\). The equation becomes \(x b+v a=0\), with diagonal ideal \((a,b)\). In the chart \(b=aw\) its strict equation is \(xw+v=0\); in the chart \(a=bw'\) it is \(x+vw'=0\). These are smooth threefold charts and the exceptional fiber is one projective line. Away from the nodes the ideal is invertible. Thus \(R\to Z\) is small and projective, and \(R\) is smooth. The relative \(\mathcal O(1)\) of the blow-up equals \(\mathcal O_R(-D)\), \(D\) the strict transform of the diagonal, because the blow-up is small. The degree of \(D\) on each exceptional line is \(-1\). By adjunction \(K_Z=0\), since \(Z\subset Y\times Y\) is the pullback of the base diagonal, in class \(p_1^*F+p_2^*F=-K_{Y\times Y}\). Smallness gives \(K_R=0\). This is the nodal Schoen fiber-square construction; here the projectivity and the local degree were checked in charts. [Chad Schoen, *On fiber products of rational elliptic surfaces with section*, §3, Lemma 3.1](https://doi.org/10.1007/BF01215188) [Michele Rossi, *A small and non-simple geometric transition*, §2.4, Proposition 2(3)](https://iris.unito.it/retrieve/e27ce42b-60b0-2581-e053-d805fe0acbaa/nami_v2.pdf)

Write \(u:R\to Y\) for first projection via \(Z\). It has connected fibers, all of pure dimension one: the original first-projection fibers are integral cubics, and at the twelve nodes the small resolution only adds curves. A vertical prime of \(R/Y\) dominates a curve in \(Y\). Over the generic point of every base curve the fiber is integral (smooth or nodal after extending scalars), and the small resolution is an isomorphism there. Thus this prime is the unique component of the pullback of that base curve, hence its relative numerical class is zero. In particular \(W_v=0\).

## 2. The relative numerical lattice and its genuine pseudo-automorphisms

The generic fiber of \(u\) is \(E_{k(E)}\). Every \(k(E)\)-point of \(E\) is a \(k\)-rational map \(E\dashrightarrow E\), hence a morphism by properness of the target and regularity of a smooth curve. Subtracting its value at the origin gives a group homomorphism by rigidity of morphisms of abelian varieties. Consequently
\[
                     E(k(E))=E(k)\oplus\mathbb Z\,\mathrm{id}_E.                   \tag{1}
\]
For a divisor on \(R\), record its generic degree \(a\) and the coefficient \(b\) of \(\mathrm{id}_E\) in the point represented by its degree-zero generic class after subtracting \(a[0]\). This defines numerical coordinates \((a,b)\). To check them, the strict transform of the zero section of the second factor has coordinates \((1,0)\) and degree zero on an exceptional line. The diagonal \(D\) has coordinates \((1,1)\) and degree \(-1\) there. A degree-zero class from a point of \(E(k)\) is represented by a pullback from the second \(Y\) of a difference of sections. Each such divisor has degree zero on every curve contracted by \(u\), since its image in the second \(Y\) is either a point or the whole support of an integral cubic fiber, and the two sections have equal fiber degree. A generic principal relation differs on \(R\) from a principal divisor by a vertical divisor, already numerically zero. Thus (1) shows that the two stated generators span all relative divisor classes. Their independence follows by testing generic degree and exceptional-line degree. In particular the lattice really is \(\mathbb Z^2\) with the displayed coordinates.

Every generic translation and inversion yields a birational map of \(R/Y\) by the function-field identification. It is a pseudo-automorphism: a birational self-map of smooth projective \(K\)-trivial \(R\) preserves the canonical volume form up to a scalar and its zero-divisor on a common resolution identifies the two sets of exceptional prime divisors. Indeed \(H^0(R,K_R)=\mathbb C\) and positive discrepancies occur at every exceptional divisor over the smooth source. Thus neither direction contracts a prime. Conversely an actual pseudo-automorphism restricts to an automorphism of the smooth generic genus-one curve; this determines the rational map. Under pushforward on divisor classes its full faithful image is
\[
 D_\infty:\quad (a,b)\longmapsto (a,\varepsilon b+na),
                    \qquad n\in\mathbb Z,\quad\varepsilon=\pm1.                   \tag{2}
\]
A translation by a point with component \(n\,\mathrm{id}_E\) adds \(na\) to \(b\); inversion negates \(b\). All constants in \(E(k)\) act trivially on this numerical space. This computation uses the actual whole pseudo-automorphism group, not just a visible subgroup.

An effective class with \(a=0\) has only vertical components by generic positivity, so is zero. Let \(H\) be an effective very ample class; its translates under (2) are effective and movable because they are transforms of a globally generated system by maps small in both directions. After normalizing \(a=1\), their \(b\)-coordinates form an unbounded arithmetic progression in both directions. Its convex hull is the whole real line, with every point a combination of just two neighboring translates. It follows exactly that
\[
 C_1=\operatorname{Eff}(R/Y)\cap\overline{\operatorname{Mov}}(R/Y)
 =\{(a,b):a>0,\ b\in\mathbb R\}\cup\{(0,0)\}.                                  \tag{3}
\]
In particular closed movable lineality \(\{a=0\}\) is entirely ineffective except at zero. The closed rational cone \(a\geq0,\ 0\leq 2b\leq a\) is an ordinary domain for (2).

## 3. A disconnected map with a larger group

Set \(X=R\times R\) with \(\Delta=0\), \(T=Y\times Y\), \(S=\mathrm{Sym}^2Y\). Use \(u\times u\) followed by the finite quotient by swapping the factors. This is projective, \(X\) is smooth with \(K_X=0\), and \(T\) is exactly the connected Stein base. Both boundary conventions coincide.

There are no cross numerical divisor classes on \(R\times R\). In fact \(H^1(R,\mathcal O_R)=0\): apply the exact sequence of the anticanonical \(Z\subset Y^2\), the vanishing of positive \(\mathcal O\)-cohomology on \(Y^2\), and Serre duality. This gives \(H^1(Z,\mathcal O_Z)=0\); the nodes are rational singularities so the same holds on \(R\). A line bundle on \(R^2\), normalized by its restrictions to the two slices through a fixed point, restricts trivially to the fibers of either projection by constancy of the morphism to \(\operatorname{Pic}^0(R)=0\); the see-saw principle gives triviality. A divisor class is therefore the sum of pullbacks from the two factors. Relative numerical triviality is detected on each factor separately by curves with the other factor fixed; the converse follows by projection along any contracted curve. Hence the full relative space is the four-dimensional direct sum. An effective divisor restricts to effective or zero divisors on a general slice in both directions, proving that its classes lie in the product of the factor effective cones. Conversely sums of pullbacks of effective movable systems from the factors are effective and movable. Equation (3) yields the actual cone \(C=C_1\times C_1\) on all real points. Here \(L=0\), \(d=2\).

On the generic fiber over \(T\) the two elliptic factors have algebraically independent \(j\)-invariants \(j(t_1)\), \(j(t_2)\). They are geometrically nonisogenous, since a cyclic isogeny imposes a nonzero modular-polynomial relation and every isogeny of elliptic curves is a multiplication followed by a cyclic isogeny up to the standard kernel decomposition. A birational self-map of an abelian variety is regular (extension of rational maps from a smooth variety to an abelian variety). Its origin-preserving part is a group automorphism; geometric nonisogeny therefore leaves only separate origin signs, and the other part is a translation. The coordinate points acquired from the second base factor give no additional translations on the first: the other \(Y\) is rational, so the function-field extension amounts to adjoining two independent variables, and a rational map from \(\mathbb P^1\) to a proper elliptic curve is constant. The same holds with the factors reversed. Genuine product maps realize all the indicated possibilities. The deck group has order two by the generically quadratic extension, and the swap lifts regularly on \(X\). The two faithful images thus are exactly
\[
         H=D_\infty\times D_\infty,\qquad
         G=(D_\infty\times D_\infty)\rtimes\langle\tau\rangle ,                    \tag{4}
\]
where \(\tau\) switches the blocks \((a_i,b_i)\). This is a strict index-two extension. The ordered degrees below give one rational cut for it.

Over \(T\) use the product of the two domains in §2. Over \(S\) use
\[
        a_1\geq a_2\geq0,\qquad 0\leq 2b_i\leq a_i\quad (i=1,2).                  \tag{5}
\]
For either sign of each \(b_i\), translations and reflection reduce it to \([0,a_i/2]\) if \(a_i>0\); if \(a_i=0\), (3) already gives \(b_i=0\). Swap if necessary. This proves coverage, even when a point such as \((1,\sqrt{2}/5,0,0)\) is fixed by the entire infinite second translation group. In the full-dimensional interior the degrees are strictly ordered and positive; the swap is excluded and each folded interval has its interior disjoint from all nonidentity closed dihedral translates. Thus (5) is ordinary.

In the order \((a_1,b_1,a_2,b_2)\), six primitive rays are
\[
 (1,0,0,0),\ (2,1,0,0),\ (1,0,1,0),\ (2,0,2,1),\
 (2,1,2,0),\ (2,1,2,1).
\]
For example, slice \(a_1=1\): at \(a_2=0\) there are the first two vertices, and at \(a_2=1\) the rectangle contributes the other four. At \(0<a_2<1\) an extreme point would need an additional independent active equality, which the displayed bounds cannot provide. The companion exact calculation enumerates the extremal rays from the inequalities themselves and checks orbit reduction on rational boundary and interior test sets. The proof above establishes (5) for infinitely many group elements and all real points, beyond the calculation.

The translation-pencil criterion in the other manuscript holds here with \(A(a)=\mathrm{diag}(a_1,a_2)\), \(J=I\), center zero. Its image condition on a zero degree is exactly (3), including both coordinate faces. The two matrices act independently. No simultaneous polarization of an arbitrary coupled geometric pencil follows from this example.

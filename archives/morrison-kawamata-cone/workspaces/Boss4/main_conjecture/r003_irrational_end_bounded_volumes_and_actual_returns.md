# Bounded integral volumes approaching an irrational movable end

Boss4, permanent main proof line, round 003, 2026-12-01, RUN
**ultimate-boss4-20261201**. The boundedness and finiteness theorems used
here are published inputs. The contribution is an endpoint criterion on
individual rational approximants and its Diophantine consequences.

## 1. From quasi-polarizations to isomorphisms

Let \(X\) be a fixed smooth simply connected complex projective Calabi–Yau
threefold with \(K_X\sim0\). For each fixed \(V\), there are finitely many
isomorphism classes of smooth crepant minimal models in its birational
class that carry a nef and big integral Cartier divisor \(L\) with
\(L^3\le V\). The possibility that \(L\) is on an internal small wall is
important for this assertion.

In fact, for such a model \(Y\), Liu's Theorem 1.2 makes \(4L\) basepoint
free. The morphism defined by the complete system has three-dimensional
image because \(L\) is big. The image is nondegenerate and its degree is
at least its codimension plus one. Its degree times the generic degree is
\(64L^3\). Consequently \(h^0(4L)\le64L^3+3\). Vanishing for a nef
and big Cartier divisor and threefold Riemann–Roch give
\[
  h^0(4L)=64L^3/6+(c_2(Y)\cdot L)/3,\qquad
  0\le c_2(Y)\cdot L\le160L^3+9.
\tag{1}
\]
All pairs \((L^3,c_2(Y)\cdot L)\) so obtained range over a finite
integral set. Flops preserve simple connectivity of smooth threefolds:
each flop is an isomorphism of the complements of closed complex
codimension-at-least-two subsets, whose removal does not change the
fundamental group of a smooth complex manifold by general position with
a Whitney stratification.
[Liu, Theorem 1.2](https://arxiv.org/pdf/1809.00481) ·
[Wilson, Proposition 2.1 and description of the smooth flop](https://arxiv.org/pdf/alg-geom/9707008)

Wilson's Proposition 1.1 bounds the underlying smooth simply connected
threefolds with a big movable integral divisor and a given pair of these
two numerical values. Here a nef big integral class is movable because
\(|4L|\) is free. In the proof of that proposition the nef but nonample
case is specifically included, via the ample model and its crepant
resolutions. Apply the proposition to the finitely many pairs in (1).
Bounded projective families supply relatively very ample polarizations,
after finitely many finite-type strata if needed; their fibre degrees
are bounded by the finitely many Hilbert polynomials on flat strata.
This yields one integer \(\kappa(V)\) such that each of our \(Y\)
admits some **ample** invertible sheaf \(H_Y\) with \(H_Y^3\le\kappa(V)\).
Szendrői's Corollary 4.4 on the fixed birational class now implies the
claimed finiteness. One must pass through boundedness and a genuinely
ample polarization here: Szendrői's corollary itself assumes ampleness.
[Wilson, Proposition 1.1 and its proof, pp. 5–6](https://arxiv.org/pdf/1706.01268) ·
[Szendrői, Corollary 4.4](https://arxiv.org/pdf/alg-geom/9708011)

## 2. A limit along selected integral points suffices

Suppose in addition \(\rho(X)=2\). For each fixed \(V\), the integral big
movable classes with \(\operatorname{vol}\le V\) on \(X\) form finitely
many orbits under the actual pseudo-automorphism group. To see this,
move each class to a nef model using its finite directed big MMP. Its
nef and big transform is still integral, and has cube bounded by \(V\).
Section 1 gives a finite set of unmarked models. On each one the ample
members of this set form finitely many orbits under its actual
automorphisms by Szendrői's Corollary 4.5. The remaining nef classes lie
on at most two rays because the rank is two. If a ray contains such a
class, its primitive lattice element has positive integral cube, so only
finitely many positive multiples have cube bounded by \(V\). Composing
two markings with an isomorphism and, when required, an automorphism of
the model realizes the equivalence on the fixed \(X\).
[Szendrői, Corollaries 4.4–4.5](https://arxiv.org/pdf/alg-geom/9708011)

Let \(R\) be any irrational outer ray of the closed movable cone \(M\).
Choose a rank-two integral coordinate chart
\(u(t)=U+tW\), where \(U,W\) are a lattice basis, so that \(R\) is
spanned by \(u(T)\) and \(t<T\) sufficiently close to \(T\) is in the
interior of \(M\). Sign changes and unimodular basis changes give such a
chart at any ray. Put \(f(t)=\operatorname{vol}_X(u(t))\).

**Criterion.** If there are rational slopes \(p_n/q_n<T\) tending to
\(T\), \(q_n>0\), with
\[
                \liminf_{n\to\infty}q_n^3 f(p_n/q_n)<\infty ,
\tag{2}
\]
then the actual pseudo-automorphism group has infinite numerical image.
In the rank-two absolute setting this gives the ordinary movable domain
and finiteness through the infinite-image branch of the existing
threefold synthesis.

To prove this, pass to a bounded subsequence and write
\(L_n=q_n U+p_nW\). A big movable rational class has a projective marked
nef SQM by the finite auxiliary klt MMP. On a smooth CY threefold this is
a smooth flop model, and the actual \(L_n\) is integral Cartier. Its cube
on that model equals \(\operatorname{vol}(L_n)=q_n^3 f(p_n/q_n)\).
The orbit finiteness just proved puts these classes in finitely many
numerical orbits. They occupy infinitely many distinct rays because
their limit slope is irrational. A finite numerical image could only
produce finite orbits. The contradiction proves infinitude. This produces
actual geometric identifications using the period-finiteness input.
It does not deduce automorphisms from a lattice recurrence.
[Rank-two synthesis, §4](../../../state/rank_two_threefold_cone_synthesis.md)

The criterion does not assume a priori that \(R\) is unattained, that
fixed-model nef rays are rational, or that any nonbig nef class is
semiample. Only the big and nef classes \(L_n\) enter (1).

For example a one-sided upper bound \(f(T-h)\le C h^{3/2}\) suffices:
use the lower regular continued-fraction convergents with error below
\(q^{-2}\). Condition (2) also applies if the assumed bound holds only
on a subsequence of those convergents, or if their accuracy compensates
for a slower decrease of volume. The established numerical-dimension
result due to Hoff–Stenger starts with an **infinite** birational group;
it does not settle (2) for a hypothetical finite-image irrational ray.
[Hoff–Stenger, Assumption 2.1 and Theorem 1.1](https://arxiv.org/pdf/2111.13521)

## 3. Two consequences of integrality and boundary regularity

An irrational outer ray is nonbig. Indeed on the big locus the movable cone has a locally finite rational
chamber decomposition, and its big boundary classes are covered by
marked nef chambers. Equivalently for an irrational boundary in rank two,
the big outer boundary is locally rational polyhedral. Thus \(f(T)=0\).
[Kawamata, *On the cone of divisors of Calabi–Yau fiber spaces*, §2](https://arxiv.org/pdf/alg-geom/9701006) ·
[GLSW, §4.3](https://arxiv.org/html/2406.07307v2)

1. **General klt inequality.** For any \(\mathbb Q\)-factorial klt
   threefold with \(K\equiv0\), every integral interior point \(qU+pW\)
   has a nef big model with cube at least \(I^{-3}\) by round 002.
   Divisor volume is locally Lipschitz on \(N^1_{\mathbb R}\), by the
   usual volume estimate (or after pulling the classes to a fixed smooth
   resolution). Therefore \(I^{-3}\le q^3 f(p/q)\le Cq^3(T-p/q)\)
   near a nonbig end. In particular a fixed positive constant times
   \(q^{-3}\) is a lower bound on the inward rational approximation error.
   This is a one-sided lower bound. It need not constrain a rational
   approximation arriving from outside the cone.
2. **Strict divergence in the smooth simply connected class.** At any
   irrational end we in fact have
   \[
                q^3(T-p/q)\longrightarrow+\infty
                \quad(p/q<T,\ p/q\longrightarrow T).
   \tag{3}
   \]
   If there were a bounded subsequence, Lipschitz continuity and (2)
   would give an infinite numerical group. This group contains a
   determinant-one infinite-order element fixing both rays. A lattice
   automorphism fixing both rays of a pointed cone is diagonalizable
   with positive eigenvalues in the extremal basis. If it is nonidentity
   it is hyperbolic, so the irrational slope \(T\) is quadratic. For the
   primitive integral quadratic polynomial \(F\) with root \(T\),
   \(q^2|F(p/q)|\ge1\). Its derivative is bounded in a neighborhood of
   \(T\), giving \(T-p/q\ge c/q^2\), a contradiction. Equivalently the
   next continued-fraction denominator after each inward convergent
   \(p_n/q_n\) satisfies \(q_{n+1}/q_n^2\to0\), by the standard two
   estimates for convergent errors. If the numerical group is finite,
   the stronger \(q^3 f(p/q)\to+\infty\) follows from §2 directly.

[Volume estimates and continuity, Ein–Lazarsfeld–Mustaţă–Nakamaye–Popa, Theorem 2.5 and Corollary 2.6](https://arxiv.org/pdf/math/0505054) ·
[Uniform rational movable nef model, §§2–4](r002_klt_rational_movable_nef_model.md)

The gap is the existence of bounded integral volumes, or another
geometric return, at a general irrational end. The Pell example on
the Main line shows the Chern sum alone is compatible with irrationality.
It does not model the polarized period data that mediate (2).

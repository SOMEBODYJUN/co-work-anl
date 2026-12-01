# R004: a lattice-sail replacement for a Diophantine component bound

Author: `/root` (Boss4), 2026-12-01. Status: elementary lemma and a proposed input to the moving-curve attack. The component bound is proved; its sufficiency for uniform jet estimates or actual geometric recurrence is not proved.

## 1. Exposed integral points approaching an irrational ray

Let \(\Lambda\) be a rank-two lattice, and let \(C\subset\Lambda_{\mathbb R}\) be a full-dimensional closed pointed convex cone. Suppose one boundary ray \(R\) is irrational. There exist nonzero lattice points \(D_i\in\operatorname{int}C\) approaching the direction of \(R\), and real linear forms \(\lambda_i\), such that
\[
 \lambda_i(D_i)=1,\qquad
 \lambda_i(A)\ge1\quad\text{for every }0\ne A\in C\cap\Lambda.
\tag{1}
\]
One can require each \(D_i\) to be the unique minimizer defining its form. Thus it is an exposed vertex of the convex hull of the nonzero integral points, not merely a primitive ray generator.

Choose a linear form \(h\) strictly positive on \(C\setminus\{0\}\), and a supporting linear form \(\ell\ge0\) on \(C\) with kernel the line of \(R\). For each \(\epsilon>0\), \(\ell+\epsilon h\) is strictly positive on \(C\setminus\{0\}\), with compact sublevel slices. It has a positive attained minimum \(b_\epsilon\) on \((C\cap\Lambda)\setminus\{0\}\). Avoid the countably many \(\epsilon\) at which two distinct lattice points tie; a tie for all \(\epsilon\) is impossible because \(h,\ell\) are independent. Let \(D_\epsilon\) be the unique minimizer and set \(\lambda_\epsilon=(\ell+\epsilon h)/b_\epsilon\).

One-sided rational approximation to the irrational ray gives lattice points in \(\operatorname{int}C\) with \(\ell(A)\to0\). For instance use convergents from the interior side in an integral coordinate chart; the signed linear error tends to zero. Therefore \(b_\epsilon\to0\) as \(\epsilon\downarrow0\): first select one point with small \(\ell\), then take \(\epsilon\) small for its fixed \(h\). Every fixed bounded lattice set has a positive minimum of \(\ell\), since the ray is irrational. Consequently the heights \(h(D_\epsilon)\) tend to infinity. Also \(\ell(D_\epsilon)\le b_\epsilon\to0\), so the directions tend to \(R\). They eventually lie in the cone's interior; a point on the other boundary has \(\ell/h\) bounded away from zero. Choosing a sequence of distinct minimizers gives (1).

## 2. Uniform number of effective prime components

Let now \(X\) be a fixed normal projective \(\mathbb Q\)-factorial variety. Suppose \(C=\overline{\operatorname{Eff}}(X)\) has Cartier rank two, is pointed, and its chosen lattice \(\Lambda\) is the full numerical lattice of integral Weil divisors. A nonzero effective prime class is a nonzero point of \(C\cap\Lambda\), since its degree against an ample \((\dim X-1)\)-fold product is positive.

For any \(D_i\) in (1), if an actual effective integral Weil divisor has numerical class \(mD_i\), with \(m\) a positive integer, write it as \(E=\sum_j a_j S_j\) with distinct primes and positive integer multiplicities. Then
\[
       m=\lambda_i(E)=\sum_j a_j\lambda_i(S_j)
          \ge\sum_j a_j.
\tag{2}
\]
Thus its total number of prime components counted with multiplicity is at most \(m\), uniformly in \(i\). This applies on every marked \(\mathbb Q\)-factorial small model under the strict-transform lattice identification. In the smooth case the numerical Cartier lattice can be used directly.

If \(R\) is an irrational global movable endpoint in rank two, it is nonbig by local rational polyhedrality in the big locus. It is therefore a pseudoeffective endpoint too. The selected directions sufficiently close to \(R\) on its interior side are in the big movable cone. On a smooth \(K\)-trivial threefold they can be taken to a smooth nef big model using the usual big-divisor MMP. A fixed effective basepoint-free multiple in the precise Liu scope, for example \(4D_i\), would then have at most four prime components by (2). This uses the chosen lattice class, not an uncontrolled multiple depending on the approximation denominator.

## 3. Unpaid geometric comparisons

Equation (2) supplies a uniform component count without assuming the irrational slope is badly approximable. It does not bound the degrees or genera of these primes, the number of their singular components, intersections \(D_i^2S\), or the constants in a jet-counting argument. Consecutive exposed vertices can have arbitrarily large height ratios; the statement gives no substitute for a bounded-ratio comparison of covering-curve families on different models.

The proposed next test is whether, under positive directional volume derivative at the endpoint, the positive-square functional of a selected nef \(D_i\) can be bounded below by a controlled multiple of \(\lambda_i\). That comparison has not been established. Its absence must not be hidden by treating an exposed lattice vertex as already a uniformly bounded geometric polarization.

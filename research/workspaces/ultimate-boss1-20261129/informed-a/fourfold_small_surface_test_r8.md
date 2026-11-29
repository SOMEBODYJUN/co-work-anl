# Surfaces contracted to points on a Lorentz-power fourfold

**New candidate for a separate nonauthor review.** This is a fourfold test from /root/mkc_absolute_pair_review_r8. The evidence is the intersection calculation below. It is separate from both round-eight frozen reviews.

Let \(X\) be a smooth complex projective fourfold with Cartier numerical lattice \(L\) of rank \(\rho\) and
\[
 D^4=c\,q(D,D)^2,\qquad c>0,
\]
on \(L_{\mathbb R}\). Assume \(q\) is an integral nondegenerate symmetric bilinear form of signature \((1,\rho-1)\) and is positive on the ample component. Write \(q(w)=q(w,w)\). Let \(f:X\to Y\) be a projective small birational contraction with one positive numerical ray of contracted curves and normal projective target. Suppose a fibre contains an integral surface \(S\), with its reduced fundamental class. Let \(e\in L\) be the primitive \(q\)-normal to the ray's annihilator and \(\delta=\gcd q(e,L)\). Choose its sign so the primitive dual covector \(a=q(e,-)/\delta\) is positive on ample classes. Such a normal exists because an actual contracted curve supplies a rational covector. It has \(q(e)<0\) by orthogonality to the positive pullback of a target polarization. The following estimate depends only on \(X,q\) and the surface's normalized self-intersection:
\[
 \boxed{\quad
 \frac{[S]^2}{m_S^2}
 \ \ge\ \frac{3(\rho+1)}{2c(\rho+2)}
              \frac{q(e)^2}{\delta^4},\qquad
 m_S=[S]D_0^2\in\mathbb Z_{>0},\quad a(D_0)=1 .
 \quad}                                                     \tag{1}
\]
Here \([S]^2=\int_X [S]\smile[S]\) and \(D_0\) may be any integral divisor class with \(a(D_0)=1\). The surface itself may be singular.

## Proof

For \(D\in\ker a\), all integral curves contained in \(S\) are contracted by \(f\) and have degree zero against \(D\). Thus \(D|_S\) is numerically trivial. Subtracting \(a(D)D_0\) gives
\[
 [S]DD'=m_S\,a(D)a(D')
\]
on \(L_{\mathbb R}\). This also proves that \(m_S\) is independent of the choice of \(D_0\). It is an integer by Cartier intersection with the integral cycle \(S\), and is positive by taking \(D=D'\) ample.

Use the rational divisor classes in cohomology via first Chern classes, set \(w=e/\delta\), and in a rational basis \(D_i\) let
\[
 \theta=\sum_{i,j}q^{ij}D_iD_j\in H^4(X,\mathbb Q),
 \qquad (q^{ij})=\bigl(q(D_i,D_j)\bigr)^{-1}.
\]
The constant \(c\) is rational by evaluation on an integral ample class. Polarization gives
\[
 \int_X ABCD=\frac{c}{3}\big(q(A,B)q(C,D)+q(A,C)q(B,D)+q(A,D)q(B,C)\big).
\]
Consequently \(\int_X\theta DD'=\frac{c}{3}(\rho+2)q(D,D')\). Define
\[
 T=\frac{3m_S}{2c}
       \left(w^2-\frac{q(w)}{\rho+2}\theta\right),\qquad \beta=[S]-T .
\]
The two terms involving \(q(D,D')\) cancel, leaving \(\int_X TDD'=m_S q(w,D)q(w,D')=[S]DD'\). Thus \(\beta\) is a rational class of Hodge type \((2,2)\) orthogonal to all products of two divisors.

For an integral ample class \(h\), hard Lefschetz gives a rational \((1,1)\)-class \(z=(h^2\smile-)^{-1}(h\beta)\) on \(X\). The Lefschetz theorem on \((1,1)\)-classes identifies \(z\) with a rational divisor class. For every divisor \(D\), \(\int_X h^2 zD=\int_X\beta hD=0\). The divisor Hodge index theorem forces \(z=0\), so \(h\beta=0\). This establishes primitivity in the entire middle cohomology even when \(H^2(X)\) has a transcendental part. The Hodge–Riemann relations are positive on primitive real \((2,2)\)-classes, giving \(\int_X\beta^2\ge0\). By construction \(\int_X\beta T=0\). Finally
\[
 \begin{aligned}
 [S]^2&\ge \int_X T^2=\int_X[S]T\\
 &=\frac{3m_S^2}{2c}
       \left(q(w)^2-\frac{q(w)^2}{\rho+2}\right).
 \end{aligned}
\]
Since \(q(w)=q(e)/\delta^2\), this proves (1). For the classical Hodge statements see [de Cataldo, The Hodge Theory of Projective Manifolds, Theorem 7.3.4](https://www.math.stonybrook.edu/~mde/papers/MyHodgeTheoryBook.pdf).

## A bound for two explicit exceptional plane types

As \(\delta\mid\exp(L^\#/L)=D_q\), one surface with \([S]^2/m_S^2\le B\) on a given ray gives
\[
 -q(e)\le D_q^2\sqrt{\frac{2c(\rho+2)B}{3(\rho+1)}}.
\]
For a smooth embedded exceptional plane \(S\) the self-intersection is \(\int_S c_2(N_{S/X})\). If \(N_{S/X}=\mathcal O_{\mathbb P^2}(-1)^{\oplus2}\), this value is one. This covers smooth complex projective elementary **\(K_X\)-negative** small contractions by Kawamata's fourfold theorem. The hypotheses include connected fibres and relative ampleness of \(-K_X\). Every exceptional plane maps to a point: the pullback to the plane of an ample class on \(Y\) is a nef multiple of the plane hyperplane class, and it has zero degree on a contracted curve through a general exceptional point. If the plane were mapped to a curve, this would force that pullback to be both numerically zero and nonzero. For the second class of examples, if \(N_{S/X}=\Omega^1_{\mathbb P^2}\), as for a smooth Lagrangian plane in a holomorphic symplectic fourfold, the Euler sequence gives self-intersection three. Thus \(B=1\) or \(B=3\), respectively, is valid even when \(m_S>1\). [Kawamata, Small contractions of four dimensional algebraic manifolds](https://doi.org/10.1007/BF01443353) · [Hassett–Tschinkel, Intersection numbers of extremal rays on holomorphic symplectic varieties](https://arxiv.org/abs/0909.4745)

For a smooth plane on a \(K_X\)-trivial ray, adjunction alone fixes \(c_1(N)=-3H\), leaving \(c_2(N)\) to estimate. If the conormal bundle \(N^\vee\) is nef, its tautological nef line bundle on the quotient projectivization has nonnegative top degree. The projective bundle formula makes that degree \(c_1(N^\vee)^2-c_2(N^\vee)=9-[S]^2\). This would give \(B=9\) for that plane. The conormal-nef condition has to be established from its geometry in each application.

**Next geometry test.** For a fixed smooth Lorentz-power fourfold, consider its elementary \(K_X\)-trivial small contractions having a smooth plane as a fibre component over a point. Determine whether one can bound \(\int_{\mathbb P^2}c_2(N_{\mathbb P^2/X})/m_{\mathbb P^2}^2\) over these planes, or exhibit an actual fixed fourfold with unbounded values. Conormal nefness would be a sufficient geometric input, and the standard cotangent-normal case supplies the exact test value three. A proof covering only these planes still leaves exceptional curve fibres, surfaces mapping onto curves, other contracted surfaces and singular ambient fourfolds. The full absolute and relative cone conjecture remains open.

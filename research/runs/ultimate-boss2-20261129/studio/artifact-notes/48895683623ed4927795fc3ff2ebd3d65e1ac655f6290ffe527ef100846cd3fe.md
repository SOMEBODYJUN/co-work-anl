# Ninety-nine section curves and global sections at the independent shallow triple

Work over the complex numbers. Take the absolute smooth banana threefold \(R=\operatorname{Bl}_{\Delta}(Y\times_{\mathbb P^1}Y)\) with zero boundary, for a rational elliptic surface with section and twelve irreducible nodal fibers. The old fiber class is \(F\). In the triangular slots \(v_1=(1,0),v_2=(0,1),v_3=(1,1)\), take any triple of shallow holes \(x_3=x_1+x_2\) with \(3x_1,3x_2\) independent modulo \(3E_8\). Let \(P\) be the sum of the 27 actual nearest-level surfaces. This is the construction of independent shallow_flop_residual_008.md, shallow_classification_009.md and second_shallow_model_010.md. Bryan gives the original diagonal resolution in §5 of [The Donaldson–Thomas partition function of the banana manifold](https://arxiv.org/html/1902.08695v1).

Let \(r\) be the unique root in \([0,1]\) of \(4r^3+9r^2-54r+27=0\). Then
\[
 P-sF\text{ is big and finite-sum effective for every real }0\le s<r,
 \qquad 0.5671<r<0.5672.                                      \tag{1}
\]
In particular the rational ray of \(30P-17F\) lies in the big cone. Its sections satisfy
\[
 \liminf_{k\to\infty} k^{-3} h^0(R,k(30P-17F))\ge1446 .        \tag{2}
\]
These results apply also to the symmetric surface \(y^2=x^3+z^4x+1\). No nodal degeneration or geometric permutation of the section lattice is used in the new surface estimate.

## Base conditions on an actual abelian fiber

Write \(I\) for the 18 old disjoint ordinary section curves from the first flop, and \(J\) for the 81 ordinary section curves of the second contraction that meet its canonical hyperplane. They are 99 pairwise disjoint curves already on \(R\). For the first set \(P\sigma=-3\), for the second \(P\sigma=0\), and \(F\sigma=1\) throughout. The assertions follow from the degree calculation in R008 §§1–3 and exact section incidence of R010. There may be other exceptional curves on the second contraction away from that hyperplane. Our argument only imposes conditions at \(I\) and \(J\).

A section of \(mP-jF\) vanishes along \(\sigma\in I\) to order at least \(3m+j\) and along \(\sigma\in J\) to order at least \(j\). Indeed, if its generic order along an ordinary curve of degree \(-a\) is \(l\), its nonzero initial form on the curve lies in
\(\mathcal O_{\mathbb P^1}(-a)\otimes\operatorname{Sym}^l(\mathcal O(1)^{\oplus 2})\). This requires \(l\ge a\). Successive restrictions to the conormal quotients give the assertion as an ideal-power inclusion along the smooth curve, since the quotients are vector bundles. Choose one general smooth old fiber \(A\), an abelian surface, transverse to the 99 curves. Every curve contributes one distinct point and restricts the corresponding order to that point. Denote the blowup of those points by \(U\), and the sums of the exceptional curves of the two kinds by \(E_I,E_J\).

Let \(L\) be the pullback to \(U\) of \(P|_A\). The loss in dimension of sections when passing from \(mP-jF\) to \(mP-(j+1)F\) is at most
\[
 h^0(U,M_{m,j}),\qquad M_{m,j}=mL-(3m+j)E_I-jE_J.             \tag{3}
\]
Use the exact sequence for the Cartier fiber \(A\), whose normal bundle is trivial. The image of restriction satisfies the 99 conditions above. This argument works with the same \(A\) at each \(j\).

On \(A\) the 27 old levels are elliptic translates in three directions. A level has self-intersection zero and meets every level in either other direction once, because the corresponding two rows have determinant of absolute value one. Thus \(L^2=27\cdot18=486\) and each old level has \(L\)-degree 18. At the \(I\) points precisely three levels pass through each point, and at the \(J\) points precisely two pass through each. Each level contains two \(I\) points and six \(J\) points. Indeed these are exactly the *contained* old section curves in R010, and the finitely many isolated intersections of the other section curves with levels can be avoided by the choice of \(A\). Each participating elliptic curve is smooth at these points. Consequently the strict transform \(Z\) of their sum has class
\[
                 Z=L-3E_I-2E_J .
\]
It is a nef effective divisor of square zero. More generally
\[
                 N_u=L-3E_I-uE_J,\qquad 0\le u\le2,             \tag{4}
\]
is nef. Its effective expression is \(Z+(2-u)E_J\). Its intersection with a strict level is \(18-2\cdot3-6u=12-6u\), and its intersections with an exceptional over \(I,J\) are respectively \(3,u\). Every other integral curve intersects its effective expression nonnegatively. The square of \(N_u\) is \(324-81u^2\).

## A uniform estimate as the number of subtracted fibers varies

For \(z=j/m\in[0,1]\),
\[
       m^{-1}N_u M_{m,j}=324-(54+81u)z .
\]
For \(0\le u<2\) sufficiently near \(u(z)=6z/(6-z)\), this is strictly positive. The elementary surface upper estimate for fixed very ample integral \(B\) is
\[
 h^0(U,M)\le \frac{(BM)^2}{2B^2}+O_B(BM+1)\qquad(BM\ge0).
\]
Restrict successively to a smooth irreducible general member of \(|B|\). When \(BM-lB^2<0\) there are no more sections. At each preceding step the degree on that curve bounds the loss by \(1+BM-lB^2\). Summing gives the displayed bound. The leading expression is invariant under positive rescaling of \(B\).

Here is the uniform limiting step, including when a nef \(N_u\) has no specified free multiple. For \(0\le z\le1\), \(u(z)\in[0,6/5]\); all squares and the relevant intersections stay uniformly positive. For any \(\varepsilon>0\), at each \(z\) approximate \(N_{u(z)}\) by an ample rational class, first approximating \(u(z)\) rationally in \([0,6/5]\) and adding a small positive rational multiple of a fixed ample class. Take a very ample integral multiple. By continuity on a neighborhood of \(z\), its surface leading expression divided by \(m^2\) is at most \(\varepsilon\) above
\[
 g(z)=\frac{[324-(54+81u(z))z]^2}{2[324-81u(z)^2]}
     =162-54z-36z^2.                                           \tag{5}
\]
A finite subcover gives an \(O_{\varepsilon}(m+1)\) remainder uniformly for \(j\le m\). Indeed the intersection with each of the finitely many fixed very ample classes is \(O_{\varepsilon}(m+1)\) on this compact segment. The chosen \(u(z)\) minimizes the displayed bound from (4) by differentiation, or by completing the square. The positivity is also immediate from (5) throughout this interval.

R008 proves \(h^0(R,mP)=81m^3+18m\) for \(m\ge1\). Apply (3) for \(0\le j<\lfloor sm\rfloor\), divide by \(m^3\), let \(m\) tend to infinity and then let \(\varepsilon\) decrease to zero. The ordinary Riemann sum for (5) gives
\[
 \liminf_{m\to\infty}\frac{h^0(R,mP-\lfloor sm\rfloor F)}{m^3}
 \ \ge\ 81-162s+27s^2+12s^3,\qquad 0\le s\le1.               \tag{6}
\]
The polynomial on the right is strictly decreasing on \([0,1]\) and has the unique root in (1). At \(s=17/30\) its value is \(241/4500\). Restricting to the subsequence \(m=30k\) proves (2). Positivity proves bigness at every rational \(s<r\); for a real \(s\) interpolate between rational big classes on the same segment. A rational big class has an effective positive multiple, and the finite interpolation gives actual finite-sum effectivity. At \(r\) this proves pseudoeffectivity by closure.

In particular, for the 27 levels \(S_\ell\), the finite rational effective cone on the \(S_\ell\) and \(30P-17F\) contains every real \(\sum c_\ell S_\ell-\delta F\) with \(c_\ell,\delta\ge0\) and \(\delta\le(17/30)\min c_\ell\). Subtract \((\delta/17)(30P-17F)\) and use the remaining level coefficients. Allowing a rational slope depending on the input establishes actual finite-sum effectivity whenever \(\min c_\ell>0\) and \(\delta/\min c_\ell<r\). The argument estimates global sections; it does not identify which of these systems have fixed primes. The exact effective threshold and the status of the root for finite-sum effectivity are open.

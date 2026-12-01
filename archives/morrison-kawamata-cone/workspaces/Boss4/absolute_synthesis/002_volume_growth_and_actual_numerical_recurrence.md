# A volume-growth criterion for actual birational symmetries at an irrational movable ray

Boss4, absolute synthesis, attempt 002. Author's draft for independent review. Let \(X\) be a smooth complex projective threefold with \(K_X\simeq\mathcal O_X\), \(H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0\), and \(\rho(X)=2\). The base is a point and the boundary is zero. Write \(M=\overline{\operatorname{Mov}}(X)\) and let \(\Gamma\) be the image of the actual pseudo-automorphism group on the integral numerical divisor lattice. We study an irrational extreme ray \(\mathbb R_{\ge0}e\) of \(M\). Choose a primitive ample lattice vector \(H\).

**Claim.** For such a ray,
\[
 |\Gamma|=\infty
 \quad\Longleftrightarrow\quad
 \operatorname{vol}_X(e+tH)=O(t^{3/2})\quad(t\downarrow0).                \tag{1}
\]
In the infinite case \(\operatorname{vol}_X(e+tH)\asymp t^{3/2}\). The upper bound at a *single* irrational endpoint suffices for the implication to an infinite group. Section 3 secures genuinely ample integral polarizations, including when the first convergents sit on flopping walls. This matters because the period-finiteness result in §4 assumes ample polarizations. No regularity at \(t=0\), numerical semiampleness theorem or rationality of the individual nef chambers is used. The upper bound in (1) is an unpaid input on an arbitrary new irrational ray.

## 1. Cubics along a marked slice

Complete \(H\) to a lattice basis and choose the sign of its other vector \(V\). Scale \(e\) positively so \(e=V+\alpha H\) with \(\alpha\notin\mathbb Q\). Both assertions in (1) are invariant under positive rescaling of \(e\), by homogeneity and a change of the \(t\) parameter. Let \(L(t)=e+tH\), for \(t>0\). It lies in the interior of \(M\), hence in the big cone. For large \(t\) it is ample on \(X\). Along this interval the big movable cone has the locally finite chamber decomposition by nef cones of marked small models. A ray separating two full-dimensional chambers gives an elementary small contraction and its flop. Indeed its rational supporting big nef divisor is semiample on the chamber model. A divisorial contracted locus would put this wall on the boundary of the movable cone, since divisors movable across it have negative degree on curves covering the divisor. Interior walls consequently give small contractions of relative Picard number one, and the opposite chamber is the relative flop. All models reached in this way are smooth by Kollár's Theorem 2.4. Each is a smooth Calabi–Yau threefold in the same cohomological sense by birational invariance of \(H^i(\mathcal O)\) and crepancy. The possibility of finitely many or no walls is included. [Kawamata, *On the cone of divisors of Calabi–Yau fiber spaces*, Theorem 2.6 and Corollary 2.7](https://arxiv.org/abs/alg-geom/9701006) · [GLSW, §4.3](https://arxiv.org/html/2406.07307v2) · [Kollár, *Flops*, Theorem 2.4](https://doi.org/10.1017/S0027763000001240)

Write \(s_j>0\) for the wall parameters, in decreasing order. Only finitely many satisfy \(s_j\ge t\) at any \(t>0\). Let \(\ell_j\) be the primitive integral functional cutting out wall \(j\), positive on its old side. Put \(b_j=\ell_j(H)>0\), \(a_j=-\ell_j(e)=s_j b_j\). The old and new cubic forms differ by \(-\kappa_j\ell_j^3\), with \(\kappa_j\) a positive integer. One proof is Wilson's primitive small-contraction formula, replacing the class functional by its positive integral multiple of \(\ell_j\). Alternatively, §2 of [attempt 001](001_graph_cubic_and_rational_chamber_attainment.md) gives strict sign directly. To verify the pure cube algebraically, the pullbacks of a class on the wall from both sides agree numerically on the normalized graph: the difference is exceptional and relatively numerically trivial by numerical descent of the contracted wall, so use negativity with both signs. On each graph surface above a pair of contracted curves, intersections containing a wall divisor thus contribute zero. Polarization of the cubic jump, or its graph factorization \(-ABF\) there, gives a multiple of \(\ell_j^3\). Its absolute coefficient is positive by the graph sign. Since the models are smooth and \(\ell_j\) is primitive, evaluating at a lattice class with \(\ell_j=1\) gives an integer \(\kappa_j\ge1\). Smoothness ensures that this lattice class is Cartier on both sides. [Wilson, Proposition 2.1, equations (2.1.1)–(2.1.2)](https://arxiv.org/pdf/alg-geom/9707008)

Inside a chamber \(L(t)\) is nef on the corresponding smooth model. Its volume equals its cubic there. Wall values follow by continuity. Thus with \(P(t)=(e+tH)^3_X\),
\[
 F(t):=\operatorname{vol}_X(e+tH)
       =P(t)+\sum_j\kappa_j b_j^3(s_j-t)_+^3 .                         \tag{2}
\]
This sum is locally finite for positive \(t\). Its derivation relies on the ordered rank-two chamber decomposition. It does not hold along a path with backtracking.

If \(e\) is nonbig, sending \(t\) down to zero in (2), using monotone convergence of the nonnegative summands, gives
\[
 -e_X^3=\sum_j\kappa_j a_j^3 .                                         \tag{3}
\]
On every chamber interior \(F'(t)=P'(t)-3\sum_j\kappa_j b_j(a_j-tb_j)_+^2\). The derivative extends across each positive wall since each spline summand has continuous first derivative there. The original \(H\) is ample, so volume monotonicity gives \(F'(t)\ge0\). Monotone convergence again gives
\[
 \sum_j\kappa_j b_j a_j^2\le e_X^2H,\qquad
 F'(0+)=3\left(e_X^2H-\sum_j\kappa_j b_j a_j^2\right).                \tag{4}
\]
Indeed the displayed expression is the limit of \(F'(t)\), and continuity of \(F\) and the mean value theorem identify it with the right derivative. Neither (3) nor (4) by itself supplies the growth rate in (1).

## 2. A pointwise bound on the denominators of flopping walls

Assume \(F(t)\le C t^{3/2}\) for \(0<t<t_0\). Fix a wall at \(s_j=h\), with \(3h/2<t_0\). Evaluate the fourth forward difference at \(x=h/2\) with step \(\delta=h/4\), using the five values from \(h/2\) to \(3h/2\). The polynomial \(P\) disappears. Every summand in (2) has nonnegative fourth difference. For example, the fourth distributional derivative of \((s-t)_+^3\) is \(6\delta_s\); integrating this positive measure against the convolution of four interval indicators gives precisely its fourth forward difference. Equivalently one can integrate its step-function third derivative over three intervals, then take its nonnegative first difference. The knot \(s=h\) contributes exactly \(4\kappa_j b_j^3\delta^3\): the first two grid values of its unscaled truncated cubic are \(8\delta^3,\delta^3\), and the last three are zero. Since the two negative coefficients can only reduce the raw fourth difference of the nonnegative \(F\),
\[
 4\kappa_j b_j^3(h/4)^3\le \Delta_\delta^4 F(h/2)
       \le (1+6+1)C(3h/2)^{3/2}.
\]
Consequently **every** sufficiently late primitive marked wall satisfies
\[
              b_j^2s_j\le K,\qquad
 K=\left(128 C(3/2)^{3/2}\right)^{2/3}.                               \tag{5}
\]
Keeping \(\kappa_j\) gives the stronger bound \(\kappa_j^{2/3}b_j^2s_j\le K\). Local finiteness on this compact grid justifies the finite difference without any assumption on accumulation at zero.

The primitive lattice point on the wall is \(qV+pH\) for coprime \(q>0,p\), with \(s_j=p/q-\alpha>0\). A primitive functional annihilating it and taking positive value on \(H\) has coefficients \((-p,q)\) in the dual basis. Hence \(b_j=q\). This identifies (5) with a bound on the approximation coefficient \(q(p-q\alpha)=q^2s_j\).

## 3. Primitive ample polarizations away from all flopping walls

Take any late upper regular continued-fraction convergent \(p/q>\alpha\) and its immediately preceding lower convergent \(p'/q'<\alpha\). They satisfy \(0<q'\le q,\ p q'-q p'=1,\ 0<p-q\alpha<1/q\). For each fixed integer \(k\ge2\), put
\[
 Q=kq-q',\quad P_*=kp-p',\qquad t=P_*/Q-\alpha>0 .
\]
Unimodularity makes \(P_*,Q\) coprime. With \(u=q'/q\) and \(x=q(p-q\alpha)\in(0,1)\), the determinant identity gives exactly
\[
        Q^2t=(k-u)\big[1+(k-u)x\big],\qquad
        k-1\le Q^2t\le k(k+1).                                        \tag{6}
\]
In particular \(Q\to\infty\), \(t\to0\), and infinitely many primitive directions are distinct. Choose once \(k>K+1\). Equations (5)–(6) exclude every sufficiently late \(Q V+P_* H\) from every flopping wall. Each lies in the big movable interior, so it is ample on a smooth marked small model. It is integral there under strict transform, because the marked map is small between smooth models. Its cubic on that model is exactly
\[
        Q^3 F(t)\le C[k(k+1)]^{3/2}.                                   \tag{7}
\]
The polarizing divisor here lies in the interior of an actual chamber. A bound solely for nef big polarizations of wall targets would not suffice for the next step.

## 4. From bounded ample cubes to an actual group action

Take an integer upper bound in (7). Szendrői's Corollary 4.4 gives only finitely many isomorphism classes of smooth minimal models of this fixed \(X\) possessing such an ample polarization. For each such model, his Corollary 4.5 gives finitely many ample polarizations of bounded cube up to *actual* regular automorphisms of that model. Thus the infinitely many marked numerical classes in (7) give only finitely many polarized model types up to actual isomorphism. Pick one type occurring infinitely often. Composing the marking from \(X\), a polarized isomorphism to a second occurrence and its inverse marking gives an actual pseudo-automorphism of \(X\). It carries one of the recorded marked numerical classes to the other, with inverse if one uses pullback instead of pushforward. The classes are distinct primitive lattice vectors, so the numerical orbit, and therefore \(\Gamma\), is infinite. This also covers the possibility that infinitely many selected classes are ample on the same model. [Szendrői, *Some finiteness results for Calabi–Yau threefolds*, Corollaries 4.4–4.5](https://people.maths.ox.ac.uk/szendroi/finite_JLMS.pdf)

Conversely, if \(\Gamma\) is infinite then its index-at-most-two subgroup preserving each extremal ray contains an element with eigenvalues \(\lambda,\lambda^{-1}\), \(\lambda>1\), in the basis \(e,f\) of the two endpoints (replace it by its inverse if necessary). Indeed each such element has positive determinant one, and the identity is the only one with both eigenvalues one; a finite ray-permuting quotient cannot account for the infinite image. For \(H=Ae+Bf\) with \(A,B>0\), the point \(e+tH\) has positive coordinates \(x=1+tA,\ y=tB\). A suitable integer power of this actual pseudo-automorphism puts \(x/y\) in \([1,\lambda^2]\) while preserving \(xy\). After dividing the resulting class by \(\sqrt{xy}\) it lies on one compact arc of the big movable interior. Volume is continuous, strictly positive there and invariant under the actual marking. Its degree-three homogeneity gives upper and lower positive multiples of \((xy)^{3/2}\), hence of \(t^{3/2}\). This proves (1).

The [existing rank-two synthesis, §§4–5](../../../state/rank_two_threefold_cone_synthesis.md) and GLSW then yield the ordinary actual movable domain and the stated finite unmarked small models and weak targets in the infinite branch. A finite group at an irrational endpoint forces \(\limsup_{t\downarrow0}F(t)/t^{3/2}=\infty\). No inference of a finite self-map from an arithmetic lattice isometry is used here. [Lazić–Peternell, §§3–4](https://arxiv.org/pdf/1207.3653) · [GLSW, Theorems 1.4 and 6.1](https://arxiv.org/html/2406.07307v2)

## 5. Two checks and the unpaid direction

For any terminal \(\mathbb Q\)-factorial \(K\)-numerically trivial threefold of rank two, a smoothness-free one-sided lower test follows entirely from the cubic integrality on a nef small model. Let \(I\) clear the Cartier indices of strict transforms of integral Weil divisors across terminal flops as in attempt 001. Upper convergents \(qV+pH\) are big movable; on a directed nef model their positive cube is at least \(I^{-3}\). Consequently
\[
  \frac{F(p/q-\alpha)}{(p/q-\alpha)^{3/2}}
     \ \ge\ I^{-3}[q(p-q\alpha)]^{-3/2}.                               \tag{8}
\]
In particular an irrational movable endpoint does not have \(F(t)=o(t^{3/2})\). A uniform upper estimate would require the upper convergents to have \(q(p-q\alpha)\) bounded away from zero. This lower test says nothing about bounded ample cubes on singular models; Szendrői's theorem used in §4 concerns smooth Calabi–Yau threefolds specifically.

Convergence of positive sums in (3)–(4) and of a linear Chern budget is compatible with quadratic irrational walls. For a numerical check take \(\alpha=\sqrt2\) and \(p_n+q_n\sqrt2=(3+2\sqrt2)^n\). Set \(a_n=p_n-q_n\sqrt2=(3+2\sqrt2)^{-n}\) and \(b_n=q_n\). They are positive, \(b_n=(a_n^{-1}-a_n)/(2\sqrt2)\), and \(s_n=a_n/b_n\downarrow0\). With unit weights \(\sum a_n\), \(\sum a_n^3\) and \(\sum b_na_n^2=(2\sqrt2)^{-1}\sum(a_n-a_n^3)\) all converge. For example on the abstract initial chamber \(\operatorname{Cone}(V+2H,H)\) the integral form \(c(V)=2,c(H)=1\) is positive; \(c(e)=2+\sqrt2> 2\sum a_n\), so a positive linear Chern-type budget at \(e\) can coexist with the first mixed-moment budget in (4). This arithmetic test has no specified variety or Chern class. For a genuine smooth example, Oguiso's \((1,1),(1,1),(2,2)\) complete intersection in \(\mathbb P^3\times\mathbb P^3\) has two irrational movable ends and actual deck involutions with infinite numerical product. Its \(3/2\) behaviour follows directly from §4, in agreement with the numerical-dimension work of Hoff–Stenger. Their \(\kappa_\sigma\) assertion and our parameterized volume inequality are distinguished by the eigenbasis argument above. [Oguiso, Proposition 6.1 and Lemmas 6.2, 6.5](https://arxiv.org/pdf/1206.1649) · [Hoff–Stenger](https://arxiv.org/pdf/2111.13521)

The remaining task for an unattained irrational ray is to establish the upper estimate in (1) from geometry, or obtain infinitely many bounded-degree ample marked polarizations by some other means. Neither the terminal integral lower bound, the bounded-axis construction for a *nef rational* class on one model, nor the finiteness theorem for each separate polarization degree gives this uniform upper estimate.

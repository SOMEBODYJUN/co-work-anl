# Conditional inertia and third-cohomology restrictions on an isotrivial K3 pencil

**Separate conditional theorem.** Retain the smooth simply connected complex projective threefold X, K_X numerically trivial, Picard number two, the actual nef line L with L³=c₂(X)L=0 and L² not numerically zero, and the actual connected K3 pencil over P¹. In addition assume the primitive polarized geometric generic fibre is isotrivial. Use the faithful finite polarized descent group G, its canonical character χ, symplectic kernel H, connected Galois splitting curve C, and positively oriented cyclic inertia exponents exactly as defined in the full source. No primitive degree or original-fibre normality hypothesis is added.

**Necessary restrictions, without a realization claim.** There are three to five branch values, g(C)>1, every inertia character is nontrivial, the sum of l_b/e_b is 2, and the sum of the rational H²-inertia codimensions is between 42 and 48. An order-two inertia is free on the K3 and yields the unique possible original double fibre. Other branches detect noncanonical singularities of the product quotient model, without declaring the original smooth threefold singular. The entire order-two canonical-character case is excluded for every symplectic kernel. The remaining character order q is at least three, |H| is at least five, the geometric Picard rank lies in {16,18,20}, q lies in {3,4,5,6,7,8,9,10,12,14,18}, and Euler's phi(q) divides 22-rho(S). These are restrictions within this proof, not classifications or constructed examples.

**Independent proof provenance.** The source by /root/mkc_k3_degree_eight_review_r18 is copied in full below with only one relative-link destination relocated. /root/mkc_informed_a_r19_resumed independently reconstructed its entire argument and all eleven source references, including the original-model volume and inertia valuations, and approved source review revision d2a5c3da4c2e5a819a70f2e20ecc291f4bb6504169ce9cece8b5c3d09743c547. This proof does not use the distinct all-degree variation theorem. That stronger separate theorem now excludes isotriviality under the same original null-line and pencil assumptions; the present conditional argument remains a separately audited obstruction. Main read the full 16570-byte review and checked the bindings. Neither proof closes the unrestricted arbitrary-dimensional absolute or relative A+B+C. Historical candidate wording below records the original stage; evidence remains internal independent review.

## Complete mathematical source

# Isotrivial K3 pencils with a Chern-null ray: inertia, third cohomology and the canonical character

**New mathematical candidate for nonauthor review.** Author /root/mkc_k3_degree_eight_review_r18, informed-a round 018. Let \(X\) be a smooth simply connected complex projective threefold with \(K_X\equiv0,\ \rho(X)=2\). Let \(L\) be a nef line bundle with \(L^2\not\equiv0,\ L^3=c_2(X)L=0\), and let \(f:X\to B=\mathbb P^1\) be a connected-fibre morphism with smooth geometric generic K3 fibre. Assume additionally that its polarized geometric generic fibre is isotrivial, in the sense that the pair with its primitive ample polarization is a base change of a polarized complex K3 \((S,h)\). There is no restriction on the degree of \(h\) or the singularities or normality of any original fibre in this paper.

Use the faithful finite polarized descent group \(G\subset\operatorname{Aut}(S,h)\). Write \(C\to B\) for the connected Galois splitting cover determined by the kernel of the form's descent homomorphism. Choose the simultaneous action so that \((S\times C)/G\) is birational to \(X\) over \(B\). Let \(\chi\) denote the pullback character on \(H^0(S,K_S)\) for this action, \(H=\ker\chi\), \(q=|\chi(G)|\). Let \(V=H^2(S,\mathbb Q)\). At a branch value \(b\) fix one point \(c\) above it, its cyclic inertia \(I_b\) of order \(e_b\), and the generator \(g_b\) that acts by \(\zeta_b=\exp(2\pi i/e_b)\) on a uniformizer at \(c\). Write \(\chi(g_b)=\zeta_b^{l_b}\) with \(0\le l_b<e_b\).

**Theorem.** Every such hypothetical pencil satisfies all the following restrictions.

1. The number \(n\) of branch values is between three and five, the splitting curve \(C\) has genus greater than one, and
   \[
   1\le l_b\le e_b-1,\qquad
   \sum_b l_b/e_b=2,\qquad
   42\le\sum_b\bigl(22-\dim V^{I_b}\bigr)\le48 .
   \tag{1}
   \]
   An order-two inertia group, if it occurs, acts freely on \(S\) and gives the unique original double fibre. More generally, at every branched value, either the constant product quotient is smooth and has this free double fibre, or the product quotient has a noncanonical singularity and \(1\le l_b\le e_b-2\). Its singularity is a statement about the quotient model. The actual \(X\) remains smooth in both cases.
2. The canonical character has order at least three. In particular the entire order-two character case, with any symplectic kernel and any geometric Picard rank, is excluded. The group \(H\) has order at least five, and
   \[
     \rho(S)\in\{16,18,20\},\qquad
     q\in\{3,4,5,6,7,8,9,10,12,14,18\},\qquad
     \varphi(q)\mid 22-\rho(S).
   \tag{2}
   \]
   The \(G\)-cover data, the actual surface action and a smooth original threefold over the whole base are all necessary. This theorem does not classify or realize the remaining cases.

## Two invariants of the actual smooth model

Simple connectedness kills \(H^1(\mathcal O_X)\) and the torsion in \(H^2(X,\mathbb Z)\). The divisor Hodge index theorem then identifies a numerically trivial line with the trivial line, so \(K_X\simeq\mathcal O_X\), and duality gives \(H^2(\mathcal O_X)=0\). In particular \(b_2(X)=\rho(X)=2\). Lazić–Oguiso–Peternell Theorem 1.3 would make \(L\) semiample if \(c_3(X)\ne0\). Its numerical dimension is two and its second Chern intersection vanishes, so Oguiso's separate rank obstruction would then give \(\rho(X)\ge3\). Thus \(\int_Xc_3(X)=0\). Poincaré duality and Gauss–Bonnet now give
\[
              b_3(X)=2+2b_2(X)=6.                                  \tag{3}
\]
The geometry of \(L\) is essential for this six-dimensional bound. [Lazić–Oguiso–Peternell, Theorem 1.3 and the following paragraph](https://arxiv.org/pdf/1601.01273) · [Oguiso, Corollary (3.2)](https://doi.org/10.1142/S0129167X93000248)

Every original scheme fibre is \(u_b P_b\) for a single integral Cartier prime \(P_b\). In fact the linear functional \(D\mapsto TFD\), for \(T\) very ample and \(F=f^*\mathcal O(1)\), has kernel \(\mathbb RF\) and contains all vertical primes. Two distinct components would have zero \(T\)-degree of intersection, whereas meeting effective Cartier primes on smooth \(X\) have a curve of positive \(T\)-degree in their intersection. Connectedness forces one component, and Cartier fibres lack embedded components. Riemann–Roch gives \(\chi(\mathcal O_X(P_b))=2/u_b\) since \(c_2(X)F=24\) on a smooth K3 fibre. Thus \(u_b=1\) or \(2\). Two doubles would yield linearly equivalent half-fibres by the torsion calculation. Squaring a function for their difference would give, up to scalar, a base function with a single simple zero and pole, impossible since \(\mathbb C(B)\) is algebraically closed in \(\mathbb C(X)\). Hence at most one original value has \(u_b=2\).

We recall which group data from the preceding [fully scoped K3 argument](../../../research/workspaces/ultimate-boss1-20261129/independent/round017.md) enter the proof. The polarized automorphism group of \(S\) is finite and the corresponding descent cocycle is an actual homomorphism into that constant group. \(G\) acts faithfully on both \(S\) and \(C\). The invariant Néron–Severi space is \(\mathbb Q h\), since the norm of a generic line descends a positive multiple, extends as a Cartier divisor to smooth \(X\), and the restrictions of the rank-two absolute Picard group have rank one, with \(F\) in the kernel. A global volume form \(\omega\) on \(X\) pulls back to a nonzero holomorphic \(\sigma\boxtimes\theta\) on \(S\times C\), where \(\sigma\) trivializes \(K_S\). Indeed the generically finite rational map to proper \(X\) extends at height one on its smooth source, and its pulled-back differential extends in codimension two. Separability ensures it is nonzero. Invariance makes \(\theta\) a \(\chi^{-1}\)-eigenform. If \(\chi=1\) then \(\theta\) descends regularly through the cyclic ramification to the base line, impossible. In particular
\[
                          \dim V^G=1.                                \tag{4}
\]
To see this last equality, an invariant is of type \((1,1)\) since the two outer Hodge lines have nontrivial characters. Rational \((1,1)\) classes are exactly the rational divisor classes.

We also use that \(\chi\) is trivial on the centre of \(G\). Here is the argument that makes this a constraint from the original total space. Every centralizer element gives a finite polarized automorphism over \(\mathbb C(B)\). On smooth \(X\) with trivial canonical bundle the resulting birational map is small by comparison of volume divisors on a common resolution. It fixes \(F\); the difference of its transform of the primitive generator \(L_0\) on the ray of \(L\) and \(L_0\) is vertical and hence a rational multiple of \(F\). Finite order removes this difference. An actual very ample multiple of \(F+L_0\) is fixed, making the map regular by its complete section ring. For every \(j>0\), no section of \(jL_0\) exists by klt threefold log abundance and the semiample rank obstruction. Kodaira vanishing after a base twist and Riemann–Roch give \(f_*jL_0=\mathcal O(-1)^{2+j^2 L_0^2F/2}\), with higher direct images zero, so \(jL_0\) is acyclic. Cyclic linearization and descent of an order-divisible power to the finite quotient then give an Euler polynomial identically zero there. At exponent zero, invariants in \(H^*(X,\mathcal O_X)\) force the map to preserve \(\omega\) and hence the fibre two-form. Thus the centralizer, in particular the centre of \(G\), is symplectic. As \(G/H\) is cyclic and \(\chi\ne1\), this implies \(G\) is nonabelian and \(|H|\ge3\): a kernel of order at most two is central and adjoining one lift of a cyclic generator gives an abelian group.

## A discrepancy comparison at each original value

Write \(Z=(S\times C)/G\), with common function field \(\mathbb C(Z)=\mathbb C(X)\) over the base. The quotient is projective and finite from the product. A nonidentity group element can fix points only on fibres over its finitely many fixed points of \(C\), and fixes a proper subset of \(S\) there. The finite map to \(Z\) is consequently étale in codimension one. The fibre of \(Z\to B\) over any \(b\) is supported on the unique prime \(D_b\), the image of \(S\times\{c\}\). Its multiplicity is \(e_b\) because the product has order \(e_b\) on a uniformizer of \(B\), with ramification index one over the generic point of \(D_b\). Set \(e_b=1\) off the branch set.

Let \(a_b=\operatorname{ord}_c(\theta)\ge0\). The zero order is the same at conjugate points. The divisor of the rational canonical form \(\omega\) on \(Z\) near the fibre is
\[
                      K_Z(\omega)=a_bD_b=\tfrac{a_b}{e_b}f_Z^*b .
                                                                      \tag{5}
\]
This follows from the product form and the absence of divisorial ramification. In the common function field, the original prime \(P_b\) has \(\operatorname{ord}_{P_b}(\omega)=0,\ \operatorname{ord}_{P_b}(t_b)=u_b\). Its log discrepancy over \(Z\) is therefore \(1-a_bu_b/e_b\), equally valid if it already is the valuation of a prime on \(Z\). Finite quotients of a smooth complex variety are klt. Here this also follows locally from the cyclic quotient toric chart: local stabilizers are subgroups of the cyclic stabilizer of \(c\), and the positive coordinate-sum function takes positive values on every nonzero lattice point of the positive orthant. On a regular toric subdivision this sum is the log discrepancy, and the normal-crossings resolution proves klt. Thus
\[
                 0\le a_b<e_b/u_b\le e_b.                            \tag{6}
\]
In particular there are no other zeros of \(\theta\) over unbranched points. At a branched \(c\), write a uniformizer \(z\) with \(g_b^*z=\zeta_b z\), possible by averaging parameters. The scalar on the first nonzero term of \(\sigma\boxtimes\theta\) is \(\zeta_b^{\,l_b+a_b+1}\). Invariance and the interval (6) therefore specify the integer exactly:
\[
                         a_b=e_b-1-l_b.                              \tag{7}
\]
We have made no semistability or reduced-fibre assumption here.

If \(Z\) has only canonical singularities along the fibre, the log discrepancy of \(P_b\) is at least one, giving \(a_b=0\). Conversely \(a_b=0\) implies that \(D_b\) has order zero for \(\omega\). Over the smooth \(X\) a divisorial valuation with this order is a prime of \(X\): every exceptional divisor has a positive coefficient in the relative canonical divisor on a resolution. The centre is over \(b\), so the single original prime has valuation exactly \(D_b\). This also gives \(e_b=u_b\).

For completeness the two models actually agree near such a fibre. Remove all other possibly exceptional base values; after shrinking the complement of \(b\), the isomorphism over the generic point spreads out. The birational map now identifies all horizontal prime valuations and also the unique vertical prime over each retained value in both models. Hence the map is small in both directions. A high power of \(h\) on the product descends to a relatively ample line \(J\) on \(Z\). For example the tensor product of all translates of the pullback of \(h\) has its permutation linearization, and its \(|G|\)-th power has trivial stabilizer actions and descends by invariant local frames. Its pullback is relatively ample, hence so is \(J\) by finite surjectivity. Choose a positive multiple of \(L_0\) and a power of \(J\) whose restrictions on the geometric generic fibre are the same line. Their difference on the generic fibre is already trivial over \(\mathbb C(B)\) by Hilbert 90. Across the small map the line divisors thus differ, up to a principal divisor, by a rational linear combination of entire fibres. Near our point this is a rational pullback from \(B\). After clearing denominators, both corresponding Cartier classes are relatively ample. Their relative section rings agree up to base twisting, by the prime inequalities on the common big open. Relative Proj identifies the two models. In particular \(Z\) is smooth near this fibre.

If \(b\) is branched and \(a_b=0\), then \(e_b=u_b=2\). The involution must be fixed-point-free on \(S\); otherwise the diagonal quotient would be singular at the image of a fixed point. Indeed in linearized coordinates the base eigenvalue is \(-1\), and faithfulness forbids both surface eigenvalues from being 1. There are at least two sign directions, and their scalar involution quotient is singular (quadratic invariant monomials give embedding dimension larger than the dimension in two or three sign directions). A free action on \(S\) makes the local product quotient smooth as claimed. For *any* \(e_b=2\) the diagonal quotient is canonical: at any fixed point the two or three sign directions give age at least one. Thus every order-two branch is of the preceding free type, which occurs at most once.

If the generator of nontrivial \(I_b\) were symplectic on \(S\), so would be all its powers. At any fixed point of a nonidentity stabilizer element, the surface has two reciprocal nontrivial tangent eigenvalues: a finite group is analytically linearizable and an identity derivative would make the automorphism the identity. Their age contribution is one, and the tangent to \(C\) adds a positive fraction. Thus every local cyclic quotient would be canonical, forcing \(a_b=0\) contrary to (7) with \(l_b=0\). Here the cyclic criterion tests the sum of the fractional tangent weights for *every* nonidentity stabilizer element. It also follows by subdividing the cone for the lattice \(\mathbb Z^3+\mathbb Z(w_1,w_2,w_3)/r\); with no pseudoreflections the coordinate axes are primitive and the discrepancy of a new primitive ray is the coordinate sum minus one. [Reid, *Young person's guide to canonical singularities*, §4](https://webhomes.maths.ed.ac.uk/cheltsov/quotient/pdf/reid3.pdf)

We have proved \(l_b\ge1\). At all branches except a possible free double, \(a_b>0\), so \(l_b\le e_b-2\) and (5) tested at \(P_b\) detects noncanonicality on \(Z\). Counting the divisor of \(\theta\) on \(C\) and comparing with ordinary Riemann–Hurwitz for the smooth Galois cover gives
\[
 \sum_b a_b/e_b=(2g(C)-2)/|G|
      =-2+\sum_b(1-1/e_b).
\]
Substitute (7) to get \(\sum_b l_b/e_b=2\). Each summand is strictly less than one, proving \(n\ge3\). At most one branch has \(a_b=0\), so \(\theta\) has a zero and \(g(C)>1\). In particular at least two branch values of this constant model have a noncanonical singularity.

## Compactly supported cohomology on the common smooth open

Shrink \(B\) to a nonempty open \(B^\circ\) over which \(X\) is the descended smooth product and \(C^\circ\to B^\circ\) is étale, where \(C^\circ\) is the inverse image. We may remove additional unbranched points in this construction. Put \(U=f^{-1}(B^\circ)\). The free finite cover \(S\times C^\circ\to U\) identifies ordinary and compactly supported rational cohomology downstairs with their respective invariant parts by transfer. Künneth and \(H^1(S)=H^3(S)=0\) identify the degree-three comparison map with the invariant part of
\[
 V\otimes H^1_c(C^\circ,\mathbb Q)\ \longrightarrow\
 V\otimes H^1(C^\circ,\mathbb Q).
\]
The image of the curve comparison is naturally \(H^1(C,\mathbb Q)\). Indeed \(H^1(C,C\setminus C^\circ)\to H^1(C)\) is surjective because the omitted set is finite, and restriction \(H^1(C)\to H^1(C^\circ)\) is injective by local cohomology at smooth points. Exactness of finite-group invariants gives the image \((V\otimes H^1(C))^G\). Extension by zero to compact \(X\), followed by restriction to \(U\), factors the comparison map \(H^3_c(U)\to H^3(U)\) through \(H^3(X)\). Consequently
\[
                        \dim(V\otimes H^1(C))^G\le6.                 \tag{8}
\]
This uses the actual smooth compact \(X\) and says nothing about extending all degree-three classes of an arbitrary resolution of \(Z\). The deleted smooth values do not affect the resulting image.

For an explicit character calculation triangulate the base sphere with the branch values among its vertices. All nonbranch open cells lift freely; the vertices over a branch \(b\) form the permutation representation \(\mathbb Q[G/I_b]\). Since \(H^0(C)\) and \(H^2(C)\) are trivial representations, the virtual identity in characteristic zero is
\[
 [H^1(C)]=2[\mathbf1]+(n-2)[\mathbb Q G]
                      -\sum_b[\mathbb Q[G/I_b]].                    \tag{9}
\]
Taking invariants after tensoring with \(V\) and using (4) shows the left side of (8) is
\[
      2-44+\sum_b(22-\dim V^{I_b}).
\]
This gives both integer bounds in (1). Each nontrivial one-dimensional character nontrivial on every \(I_b\) occurs \(n-2\) times in \(H^1(C,\mathbb C)\) by (9). In the case \(q>2\) the two distinct characters \(\chi,\chi^{-1}\) both occur in \(V_\mathbb C\) and both are nontrivial on every inertia. Equation (8) therefore gives \(2(n-2)\le6\), i.e. \(n\le5\). When \(q=2\), the character sum already gives \(n=4\); we now exclude this entire case.

## Excluding any quadratic canonical character

Suppose \(q=2\). Then \(\chi(g_b)=-1\) at every branch, \(e_b\) is even, \(l_b=e_b/2\), and (1)'s character sum gives four branches. We give lower bounds for each term \(22-\dim V^{I_b}\) using *all* powers in this inertia.

A nonidentity symplectic automorphism has isolated simple fixed points. For a prime order \(p\), sum the holomorphic Lefschetz formula for the structure sheaf over the \(p-1\) nontrivial powers. At every fixed point the reciprocal tangent eigenvalues contribute \(\sum_{j=1}^{p-1}|1-\exp(2\pi ij/p)|^{-2}=(p^2-1)/12\), by logarithmically differentiating \((x^p-1)/(x-1)\) at one. The answer is \(24/(p+1)\) points, eight at \(p=2\), six at \(p=3\), four at \(p=5\). An arbitrary symplectic element has at most eight fixed points and if it has odd order it has at most six, by passage to a prime-order power. Any automorphism whose fixed set is contained in one such finite set also has simple isolated fixed points, by finite linearization. Its trace on \(V\) is the number of fixed points minus two by topological Lefschetz with positive local indices. [Atiyah–Bott, Theorem 4.12](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/abott2.pdf)

* At \(e_b=2\) the involution is free by the model comparison above. Its trace is \(-2\), so the invariant dimension is ten and the codimension twelve.
* If \(4\mid e=e_b\), every even nonidentity power of \(g=g_b\) is symplectic. Every odd power has a nonidentity symplectic square. Hence every nonidentity power has trace at most six. Averaging gives \(\dim V^{I_b}\le6+16/e\), at most ten. Equality with ten requires \(e=4\) and all three nonidentity traces equal to six.
* If \(e=2m,\ m\ge3\) odd, every power \(g^j\) for \(1\le j<e,\ j\ne m\), has a nonidentity symplectic square of odd order dividing \(m\). Its trace is at most four. The remaining involution \(g^m\) is nonsymplectic, and acts by \(-1\) on both outer Hodge lines, giving trace at most \(18\). Thus \(\dim V^{I_b}\le(22+18+4(e-2))/e=4+32/e<10\).

The four codimensions are all at least twelve, whereas (8) bounds their sum by 48. Thus each must be exactly twelve. At most one inertia is a free involution, and every other inertia must be order four with all nonidentity traces six. Fix any one such branch, and use \(i\) for its positively oriented generator on the base. The generator \(g\) then has eight isolated fixed points on \(S\). Its square is symplectic and acts as \((-1,-1)\) on the tangent at any of these points. Since \(g^*\sigma=-\sigma\), its own two surface eigenvalues are either \((i,i)\) or \((-i,-i)\). Holomorphic Lefschetz for \(g\) has left side \(1+\overline{\chi(g)}=0\). The contributions of the two types are \(i/2,-i/2\). Thus precisely four fixed points have type \((i,i)\).

Blow up each such point on \(S\times\{c\}\) in the product threefold, together with its \(G\)-orbit. The four points over the chosen \(c\) represent four distinct orbits, since an element taking one of them to another over \(c\) would belong to \(I_b\), and each is individually fixed by \(I_b\). On the exceptional \(\mathbb P^2\) at each point the entire order-four stabilizer acts trivially: the three tangent eigenvalues are \((i,i,i)\). Its action on the normal uniformizer is \(i\), so the quotient ramification index at this prime is four. By (7) the product volume vanishes to order \(a_b=1\) on the original vertical fibre. The blowup at a smooth threefold point adds two to the order, giving three on each exceptional divisor. Tame ramification at a prime satisfies
\[
  \operatorname{ord}_{E}(\omega_{\rm upstairs})
  =4\operatorname{ord}_{E'}(\omega_{\rm downstairs})+3.
\]
This is obtained by differentiating a fourth-power uniformizer and two separating residue parameters. Thus each exceptional divisor \(E'\) on the blown-up quotient has order **zero** for the rational three-form on \(\mathbb C(X)\). They are four distinct divisorial valuations positive on the base parameter at the selected \(b\). Smoothness of \(X\) forces each to be an original prime over \(b\), since an exceptional valuation over smooth \(X\) has strictly positive order for its nowhere-zero volume. There is only one such original prime. This contradiction excludes \(q=2\), even with nonnormal special fibres or a double fibre.

## Consequences for the finite group and the transcendental lattice

We already know \(q\ge3,\ |H|\ge3\), and that the centre of \(G\) acts symplectically. If \(H\) is cyclic of order three or four, a lift \(g\) of the cyclic quotient generator acts on \(H\) with order \(r\le2\). Then \(g^r\) centralizes \(H\) and \(g\), so is central in \(G\), forcing \(q\mid r\), impossible. If \(|H|=4\) with \(H=(\mathbb Z/2)^2\), conjugation by such a lift has order at most three in \(\operatorname{Aut}(H)\simeq S_3\), hence \(q=3\). The three symplectic involutions each have trace six; therefore \(\dim V^H=(22+3\cdot6)/4=10\). Its quotient by the one-dimensional \(G\)-invariant space would be a nine-dimensional rational \(C_3\)-module with no invariants. Every nontrivial rational irreducible of \(C_3\) has dimension two, contradiction. We conclude \(|H|\ge5\).

In order five the four symplectic nonidentity elements have trace two, giving \(\dim V^H=6\). For \(|H|\ge6\) trace averaging gives \(\dim V^H\le6+16/|H|<9\). Let \(T_\mathbb Q=\operatorname{NS}(S)_\mathbb Q^\perp\) denote the transcendental rational Hodge structure. The kernel of the self-adjoint \(H\)-averaging projector is of type \((1,1)\), hence algebraic; this puts \(T_\mathbb Q\) inside \(V^H\). The latter also contains the independent ample line. Thus \(\dim T_\mathbb Q\le7\). On this space the cyclic quotient generator acts with finite order dividing \(q\). Its rational summands supported on cyclotomic factors other than \(\Phi_q\) contain neither outer Hodge line, so lie in the rational \((1,1)\) part and vanish in \(T_\mathbb Q\). Consequently \(\dim T_\mathbb Q\) is a positive multiple of \(\varphi(q)\), an even integer for \(q>2\), and equals \(2,4\) or \(6\). This proves the Picard-rank list. The positive integers \(q>2\) with \(\varphi(q)\le6\) are exactly those in (2), by the elementary prime-power formula for \(\varphi\). The branch count \(n\le5\) now follows from (9) in every surviving case.

The local test in the order-four argument uses both the character orientation and the coefficient of the original pulled-back volume. Replacing the original model by any resolution of the quotient would discard the uniqueness of its original prime and the rank bound (3). A further issue is whether inertia data for a remaining character of order at least three can simultaneously satisfy the character sum, the two-sided inertia-codimension bound, the equivariant K3 fixed loci and the uniqueness of every vertical valuation of volume order zero. Even such data would still need the actual global smooth threefold with its nef, square-nonzero Chern-null line. No result on varying pencils, all-dimensional ordinary domains or unmarked models and targets follows from this separate candidate.

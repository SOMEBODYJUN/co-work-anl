# Independent round 008 — birationality of the record systems

**Scope and status.** Fix a smooth connected projective complex threefold \(X\), boundary zero, \(K_X\equiv0\), \(\pi_1(X)\) finite and \(\rho(X)=2\). Suppose there is an irrational nef ray with representative \(u=v+\alpha h\), where \((v,h)\) is an integral numerical Cartier basis, \(h\) is ample, \(u^3=0\), \(A=u^2h>0\), and \(C=c_2(X)u>0\). These are the surviving nonflat absolute hypotheses of independent round 007. This note gives a proof candidate on this one fixed \(X\). It supplies no such threefold and has received no nonauthor, external or formal verification. The general mission remains open.

Put \(B=uh^2>0\), \(V=h^3>0\), \(\ell(D)=c_2(X)D\), and \(\kappa=C/(6A)\). Let \(r_q=\lceil q\alpha\rceil-q\alpha\). A strict upper record has \(q>0\) and \(r_q<r_j\) for all \(0<j<q\). Let \(P\) be any line bundle in the numerical class \(q u+r_qh=qv+\lceil q\alpha\rceil h\).

**Theorem 8.1.** There is a threshold \(q_0\), depending on the fixed data, such that for every strict upper record \(q>q_0\) and every such representative \(P\), the complete linear system \(|P|\) defines a birational map onto a threefold. In particular, its general degree is one. All its divisors are integral, and
\[
                    \ell(P)\ \le\ 2P^3+40.                 \tag{1}
\]
Consequently
\[
  \liminf_{q\to\infty}q\{q\alpha\}\ge\kappa,\qquad
  \liminf_{q\to\infty}q(1-\{q\alpha\})\ge\kappa,\qquad
  \kappa\le 1/\sqrt5 .
  \tag{2}
\]
If the binary cubic \(D^3\) is irreducible over \(\mathbb Q\), then \(\kappa\le1/3\). The exact fibre degrees \(2,3,4,5\), including non-Galois possibilities a priori, are addressed in §§3–6. Neither global generation nor an embedding by \(|P|\) is part of the conclusion.

## 1. Inputs reconstructed on the fixed threefold

Write \(L=N^1(X)_{\mathbb Z}\) modulo numerical equivalence. For every integral curve \(D\), \(hD\) is a positive integer and \(uD=vD+\alpha hD>0\), since it is nonnegative and cannot vanish. For every nonzero integral effective divisor \(S\), \(u^2S>0\): the functional \(u^2\) is nef on effective divisors, its kernel is exactly \(\mathbb R u\) by \(u^3=0\), \(A>0\), and this line contains no nonzero rational vector. Also \(h^2S>0\). A line bundle with class \(qu+r_qh\) is ample.

For completeness the two original approximation inequalities require no argument about genus-two systems. On a fixed smooth \(S_0\in|mh|\) for a sufficiently divisible \(m\), put \(J=B^2-AV>0\) by Hodge index. For an integral curve \(D\subset S_0\) set \(d=hD\), \(e=uD\). Projection in the surface intersection form onto the span of \(h,u\) gives
\[
     -md-2\ \le\ D^2\ \le\
               (-Ad^2+2Bde-Ve^2)/(mJ).
\]
The lower bound is adjunction and \(p_a(D)\ge0\). If \(e/d\le A/(4B)\) the degree \(d\) is bounded by \(Ad^2\le2mJ(md+2)\). For the finitely many possible \(d\), \(e\ge\{d\alpha\}>0\). Hence \((u-\eta h)|_{S_0}\) is nef for a fixed \(\eta>0\). For \(D_q=qu-th\), \(t=\{q\alpha\}\), \(0<t<m\) and \(t/q<\eta\), both \(D_q+S_0-K_X\) on \(X\) and \((D_q-K_X)|_{S_0}\) on \(S_0\) are ample. Kodaira vanishing applied to the restriction sequence for \(D_q+S_0\) gives \(H^2(D_q)=H^3(D_q)=0\). There is no section, since \(u^2D_q=-tA<0\). Threefold Riemann–Roch gives \(2D_q^3+\ell(D_q)=12\chi(D_q)\le0\). On any sequence with \(qt\) bounded, division by \(q\) yields \(C-6Aqt+o(1)\le0\). This proves the first inequality in (2).

For an integral ample class \(P\), vanishing gives
\[
                    N(P):=h^0(X,P)=P^3/6+\ell(P)/12 .
                    \tag{3}
\]
If the system moves, principalize its base ideal by blowups of smooth centres and write on the smooth resolution \(\pi:Z\to X\)
\[
       T=\pi^*P=M+E,\qquad E\ge0,\quad |M|\text{ free},
       \qquad \varphi:Z\longrightarrow Y\subset\mathbb P^{N(P)-1}.
       \tag{4}
\]
Here \(|M|\) denotes the transformed complete system, and \(M=\varphi^*\mathcal O_Y(1)\). Both \(T\) and \(M\) are nef. For \(k=\dim Y\) one has \(T^3\ge T^{3-k}M^k\) by successive intersections with \(E=T-M\). Over the general points of \(Y\) in a general linear section of complementary dimension, the fibre components meet the isomorphism locus of \(\pi\) in their generic points: each exceptional divisor has dimension at most two, so if it dominates \(Y\) its general fibre dimension is at most \(2-k\). Each component has positive integral top \(T\)-degree. Generic smoothness in characteristic zero gives reduced general fibres after shrinking \(Y\), with no assumption of connectedness. Hence \(P^3\ge \deg Y\ge N(P)-k\), the last inequality being the elementary minimum-degree bound for a nondegenerate \(k\)-fold. The case \(N(P)\le1\) satisfies \(N(P)\le P^3+3\) directly. Thus \(\ell(P)\le10P^3+36\). Substituting \(P=qu+r_qh\) on any sequence with \(qr_q\) bounded gives \(\liminf qr_q\ge C/(30A)=\kappa/5>0\). In particular there is a uniform \(c>0\) with \(qr_q\ge c\) for all sufficiently large \(q\).

The one-sided records exist infinitely often and \(r_q\to0\) along them by density of the irrational rotation. On records \(P^3=3Aq^2r_q+3Bqr_q^2+Vr_q^3\to\infty\), \(\ell(P)=qC+O(1)\to\infty\), and
\[
                       N(P)\longrightarrow\infty,\qquad
                       N(P)/q^2\longrightarrow0 .           \tag{5}
\]
No upper bound on \(qr_q\) is used for (5).

For all late records a decomposition \(P\equiv S_1+S_2\) into two nonzero integral effective classes is impossible. Indeed writing \(S_i=j_i u+s_i h\) gives \(0<s_i<r_q\) by \(u^2S_i=A s_i>0\). From \(0<h^2S_i=j_iB+s_iV\), for \(r_q<\min(1,B/V)\) we have \(j_i\ge0\); equality would put \(s_i\) in \(\mathbb Z\cap(0,1)\). Thus \(0<j_i<q\) and \(s_i=\lceil j_i\alpha\rceil-j_i\alpha<r_q\), contrary to the record. Smoothness makes every divisor component Cartier. This proves irreducibility and reducedness of **every member** of \(|P|\), as well as absence of fixed divisors once \(N(P)>1\).

Finally finite fundamental group gives \(h^1(\mathcal O_X)=0\), and \(\chi(\mathcal O_X)=0\) by Riemann–Roch. Thus \(h^0(K_X)=1+h^2(\mathcal O_X)>0\) by Serre duality. The zero divisor of a nonzero canonical section is numerically zero and therefore empty, so \(K_X\sim0\) and \(h^2(\mathcal O_X)=0\). In particular \(X\) is not uniruled: a dominating family of rational curves would yield a dominant generically finite rational map from \(\mathbb P^1\times T_0\) for a surface \(T_0\), contradicting the pullback of a nonzero canonical form on a smooth projective resolution. Contraction with this form and Hodge symmetry give \(H^0(T_X)=0\). The numerical automorphism group has order at most two. A transform fixing both nef rays has positive reciprocal eigenvalues; if unequal, cubic invariance would require an invariant monomial with two equal exponents summing to three. If both are one, the transform is the identity in the endpoint basis. The kernel has a finite orbit on any given integral ample line bundle, since \(\mathrm{Pic}^0=0\) and numerical torsion is finite. The stabilizer of the bundle is an algebraic group of finite type by a very ample multiple and has zero Lie algebra. Hence the **actual** group \(\mathrm{Aut}(X)\) is finite.

## 2. A hyperplane test on the image

Let \(U\subset X\) be the domain of the morphism of the complete system, and consider a nonempty open \(Y^\circ\subset Y\) over which a dense open subset of \(U\) maps smoothly, surjectively and with relative dimension \(3-k\). Such opens exist by generic smoothness and dominance. If \(D_1,D_2\) are two different integral divisors of \(Y\), each meeting \(Y^\circ\), no hyperplane can contain both. Otherwise its section on \(X\) has, above the generic point of each \(D_i\), a prime divisor in its support. Locally this follows by smooth surjectivity over the smooth open, or by taking the closure of a component over that generic point. These are distinct prime divisors on \(X\). Nondegeneracy of \(Y\) makes the hyperplane section a nonzero member of \(|P|\), contrary to §1. This test is only applied to divisors meeting the indicated open. A component seen exclusively by a resolution could otherwise be exceptional over \(X\).

Write \(r=N(P)-1\). For all sufficiently late records, the image cannot be a point or a curve. In dimension one two distinct general points on \(Y\) lie on a hyperplane when \(r\ge2\), which violates the test. In image dimension \(k=2\), let \(b\) be the total \(T\)-degree of the general fibre, including all its connected components. In dimension \(k=3\), let \(b\) be the generic degree, i.e. the number of sheets over the finite étale locus. Cutting as in (4) gives in both cases
\[
               P^3\ \ge\ b\deg Y\ \ge\ b(N(P)-k).
               \tag{6}
\]
In fact \(TM^2=b\deg Y\) for \(k=2\), and \(M^3=b\deg Y\) for \(k=3\). Since \(\ell(P)>12k\) eventually, (3) gives \(N(P)-k>P^3/6\), whence \(1\le b\le5\). This bound holds over all late records and all the indicated line bundles, not merely a subsequence with \(qr_q\) bounded.

## 3. All surface images are excluded

Assume \(k=2\). The absence of fixed divisors on \(X\) makes \(E\) in (4) exceptional. Take the resolution of the base ideal to be an isomorphism off its zero set. For a smooth general fibre cycle \(F\), \(E F=T F=b>0\). Therefore some exceptional prime \(D\) in \(E\) dominates \(Y\); its coefficient \(m\) is a positive integer \(\le b\). This assertion does not require that \(F\) be integral.

At the blowup creating \(D\), let \(W\) be its smooth centre and remove the earlier fixed divisorial common factors from the pulled-back system. Its residual order \(n\) at the generic point of \(W\) is at most \(m\): the old fixed factors add nonnegative orders to the total valuation \(m\). The exceptional prime at its creation is \(\mathbb P(N_{W/Z_i})\). On its general projective fibre the induced rational map is given by the degree-\(n\) leading normal forms of the residual sections. This follows by dividing by the common power of a local exceptional equation on a blowup chart and restricting to that equation's zero set. Later blowups agree birationally at the generic point of \(D\). If \(W\) is a curve, its general exceptional fibre is a line; since \(D\) dominates a surface, the induced map is nonconstant on the general fibre. If \(W\) is a point, the exceptional plane dominates a surface and its general lines have nonconstant images. These cases comprise all nontrivial smooth blowups on a threefold. In particular \(n\ge1\). Removing possible base points on the line can only lower the degree, so the images are integral rational curves of projective degree at most \(n\le b\). They cover a dense subset of \(Y\).

Take two distinct members of this covering family meeting \(Y^\circ\). Each spans at most a \(\mathbb P^b\), since an integral curve of degree at most \(b\) has dimension of linear span at most \(b\). Together they span at most \(\mathbb P^{2b+1}\). Once \(r\ge12\), a hyperplane contains both, contrary to §2. This excludes \(k=2\), for every \(b=1,\ldots,5\).

In particular the genus-two step of round 007 §6 is unnecessary. Its degree-one calculation does not transfer to \(b>1\): the equation \(EF=b\) can have several summands or allow a larger base valuation. Even in its point-centre, coefficient-one subcase, the map on the exceptional plane would already be given by linear forms, and its dominant image would be a linear plane. Our argument disposes of the degree-one conclusion before any smoothness assertion about curves through a base point, any discrepancy computation, or any extension of a fibrewise involution. This replaces the whole dependence of the stronger predecessor bound on that argument. The older exact computation in round007_certificate.py replays unchanged, giving \(344\) and \(312\); it is not used below.

## 4. Small curves for a generically finite nonbirational map

First a uniform estimate is needed **for all integral surfaces in \(X\)**:
\[
        \min_{S\ {\rm integral\ surface}} P^2S\longrightarrow\infty
                     \quad\hbox{along the upper records}.     \tag{7}
\]
Indeed, if \(P^2S\le M_0\) along a contrary sequence, write \(S=j u+s h\). Then \(s>0\) and \(q^2 A s=q^2u^2S\le M_0\), since every term in the expansion of \(P^2S\) is nonnegative by nefness. Thus \(s\to0\). As in §1, for small \(s\), \(j\) is a positive integer and \(s=\lceil j\alpha\rceil-j\alpha\); necessarily \(j\to\infty\). But \(P^2S\ge2qr_q(uhS)=2qr_q(jA+sB)\to\infty\) by the positive lower bound on \(qr_q\). This contradiction proves (7) without assuming a priori that the varying surfaces are nef.

Now \(k=3\). Choose the common threshold so \(P^3>40^3\), (7) gives \(P^2S>40^2\) for every integral surface, and the preceding estimates hold. Fujino's effective point separation theorem for log canonical pairs (Theorem 1.2 of the source below) applies to \(M=P,\Delta=0,N=P\), since \(M\equiv K_X+N\). Take \(c(1)=5/2,\ c(2)=c(3)=40\); the required sum is \(2/(5/2)+2\sqrt2/40+3\sqrt[3]2/40<1\). If two distinct points of the domain with the same image are not separated, some integral curve through **at least one** of them has \(P\)-degree at most two. The degree estimates in the other dimensions hold uniformly. This implication does not put the two points on the same curve.

For \(b>1\), pass to a finite étale locus over a dense open of \(Y\), with all \(b\) sheets on the domain of the map on \(X\). Such an open exists by (4), removing the images of the exceptional divisors (dimension at most two) in addition to the ordinary bad locus. There must be a covering irreducible family of integral curves \(G\) on \(X\) of \(P\)-degree one or two. To see this, the loci of curves of these degrees are covered by countably many finite-type Hilbert families with geometrically integral general member (stratify the integral-fibre locus). If none dominates \(X\), their closures of images are countably many proper closed subsets, and their images on the finite étale locus have proper closures in \(Y\). Over a very general point all sheets then avoid all the curves, contrary to the two-point conclusion. This is a statement on each \(P\); it does not assert one Hilbert family for the whole sequence.

Take a general integral \(G\) in a covering family, which meets the dense finite locus. On its normalization the restrictions of sections of \(P\) give, after removing their common base divisor, a nonconstant morphism to its image. Its degree times its image degree is at most \(PG\le2\). Every projective integral curve of degree at most two is a line or plane conic and is rational. If the restricted map had degree one generically in the family, \(X\) would be covered by rational curves, impossible by §1. Thus \(PG=2\), the map on the normalization has degree two onto a projective line, and the common base divisor on the normalized curve is empty. In particular the **entire curve** \(G\) avoids the base locus on \(X\); a base point there would annul all restricted sections at every point above it. Its geometric genus is at least one for a general member, by the same non-uniruledness. These assertions can be made after shrinking the irreducible parameter variety, by generic flatness, spreading out the normalization of the generic curve (or a generically finite base change) and the ordinary degree formula. The lines thus obtained cover \(Y\). They form a dense subset of an irreducible family on the Grassmannian, for example by using the image of the universal curves on the above open and their projective lines of span.


## 5. Ruling lines, their exceptional points, and the degree over the ruling

The following two properties are needed for a fixed late record with \(b>1\). We prove them for the actual embedded image, which may be singular. The Hilbert scheme of projective lines is a closed subscheme of a Grassmannian of finite type. Use its reduced components.

**Lemma 8.2.** Exactly one projective line on \(Y\) passes through a general point of \(Y\). Its irreducible covering family has dimension two. For every fixed closed \(W\subset Y\) of dimension at most one, a general line of this family contains at most two distinct points of \(W\).

*Proof.* At a general smooth point \(y\), every projective line of \(Y\) through \(y\) lies in the embedded projective tangent space \(\mathbb P^3=T_yY\). If infinitely many lines occurred there, their union would sweep a surface inside \(Y\cap T_yY\). A surface component containing \(y\) therefore spans at most \(\mathbb P^3\). As \(y\) varies generally, choose two distinct such surfaces meeting \(Y^\circ\); otherwise a fixed proper closed subset would contain the general point of the threefold. A hyperplane contains their two spans, contrary to §2. Thus finitely many lines pass through a general point, and a covering component \(T_0\) of their parameters has dimension two. Components not covering \(Y\) miss its general point. The family found in §4 is dense in one covering component, since any proper subfamily of a two-dimensional component has union of dimension at most two.

Let \(I\to T_0\) be the universal line and \(e:I\to Y\) its evaluation. It is a \(\mathbb P^1\)-bundle over the smooth open of \(T_0\). It maps dominantly and generically finitely onto \(Y\); in characteristic zero its differential to the ambient space has rank three at a general point. Write the ambient space as \(\mathbb P(V_0)\), and fix a general line \(L=\mathbb P(U_0)\), \(\dim U_0=2\). A basis of the tangent space to the reduced \(T_0\) at \(L\) gives two maps
\[
                a_1,a_2:U_0\to V_0/U_0
\]
in the tangent space to the Grassmannian. At any point \([z]\) of the line, evaluation in those directions is represented modulo \(U_0\) by \(a_1(z),a_2(z)\). In particular all tangent spaces \(T_yY\) at general \(y\in L\) lie inside one fixed projective space of dimension at most five, namely the projectivization of the inverse image of \(\operatorname{im}a_1+\operatorname{im}a_2\) in \(V_0\).

Suppose there is a second line through a general point of \(Y\), from this or another component. For general \(y\in L\), that line lies in \(T_yY\), hence inside the fixed \(\mathbb P^5\) above. The second lines at distinct points of \(L\) are distinct, since two distinct projective lines meet at at most one point. Thus \(Y\cap\mathbb P^5\) has a surface component containing \(L\): its finitely many components of dimension at most one cannot contain these lines, and the union of the surface components contains general points of \(L\). No component has dimension three because \(Y\) is irreducible and nondegenerate with \(r\ge12\). These surfaces for general \(L\) meet the open \(Y^\circ\), and two distinct ones can be chosen since the lines cover a dense subset of the threefold. Their spans together have dimension at most eleven. A hyperplane containing both contradicts §2. Consequently \(T_0\) is the unique covering family and \(e\) is birational: a general point lies on exactly one reduced line and the generically finite extension is separable.

For the last assertion, along a general fixed line the quadratic vector polynomial
\[
                    a_1(z)\wedge a_2(z)\in\bigwedge^2(V_0/U_0)          \tag{8}
\]
is not identically zero. Indeed the evaluation has rank three at a general point there. Rank drops precisely where the two normal directions are dependent; the vertical derivative along the line always has rank one. A nonzero scalar coordinate of (8) has at most two distinct zeros on \(\mathbb P^1\). Shrink \(T_0\) to its smooth open. A component of \(e^{-1}(W)\) that dominates \(T_0\) must be a surface, since \(I\) has dimension three and its image is not contained in \(W\). At its general smooth points the differential along this surface has rank at most one, so the full differential to \(\mathbb P(V_0)\) has rank at most two. The rank-drop condition is closed. The remaining components do not meet a general line fibre of \(I\to T_0\). Thus every point of \(W\) on a general \(L\) occurs among the at most two zeros just counted. This proves the assertion even where \(Y\) itself is singular. \(\square\)

Write \(K=\mathbb C(T_0)\). Birationality of evaluation identifies \(\mathbb C(Y)=K(t)\), since the universal line is the projectivization of a rank-two vector bundle on \(T_0\). Let \(K'\) be the relative algebraic closure of \(K\) in \(\mathbb C(X)\); this is a finite extension. Then
\[
  [\mathbb C(X):K(t)]=[K':K]\,d,\qquad
                    d=[\mathbb C(X):K'(t)].                           \tag{9}
\]
In particular \(K'\) is the constant field of the normalized generic curve over \(K'\), and that curve is geometrically integral in characteristic zero. Over an algebraic closure of \(K\), the generic fibre over \(T_0\) has \([K':K]\) conjugate curve components, each of degree \(d\) onto the corresponding generic line.

Here is the connection with the general closed-line components used above. Shrink the parameter surface so its normalization in \(K'\) is finite étale. Over a further dense open, spread out the smooth projective curve over \(K'\), its finite degree-\(d\) map to the universal projective line, and their common dense open with the domain in \(X\). Generic flatness and geometric integrality allow all the indicated curve fibres upstairs to be geometrically integral, all of degree \(d\). Alternatively one may normalize the universal line over this new base in \(\mathbb C(X)\), and then shrink for smooth integral fibres and constant degree. On common dense opens the maps identify the nonexceptional components of the inverse images of the lines which meet the general finite locus. The complement on the total space of either birational model has dimension at most two, so a general curve component that meets the finite locus is determined by that open. For general \(L\), a degree-two covering curve from §4 is such a component: its image meets the locus where the line through the point is unique and evaluation is an isomorphism. Its intersection with that locus lies in the inverse fibre over the parameter of \(L\), and both have dimension one. Consequently \(d=2\). This argument allows the inverse curve of a general line on \(X\) to be reducible. It does not infer \(d=2\) merely from the total degree of a complete intersection.

Formula (9) rules out the odd total degrees \(3,5\), and leaves \(b=2,4\) under the current supposition \(b>1\). For \(b=2\) the original extension is quadratic. For \(b=4\), the quadratic extension used is \(\mathbb C(X)/K'(t)\) with \([K':K]=2\); normality over \(\mathbb C(Y)\) is not needed. In both cases this particular quadratic extension has a unique involution \(g\) on the *same function field* \(\mathbb C(X)\); it fixes \(\mathbb C(Y)\). This constructs the self-map of \(X\) before applying any recurrence argument.

## 6. A recurring involution with a fixed divisor is impossible

The birational involution \(g\) is an isomorphism in codimension one. Indeed on a common smooth resolution, the pullbacks of the nowhere vanishing canonical form on \(X\) by the two birational morphisms are proportional, since the space of canonical forms is one-dimensional and birationally invariant. Their vanishing divisors are respectively supported on all exceptional primes of the two morphisms, by smoothness of the target and the Jacobian formula. Thus the two legs contract the same prime divisors.

Take a general hyperplane and its member \(D\in|P|\). This member is integral and its generic point meets the common isomorphism open for \(g\) and the domain of the map to \(Y\). Since \(g\) acts over \(Y\), its strict transform is contained in \(D\) and equals \(D\) as a prime divisor with multiplicity one. In particular \(g\) preserves the actual line bundle \(\mathcal O_X(D)\simeq P\). On the common codimension-one open, pullback identifies all graded pieces of its section ring; normality extends sections across the complements. Proj of that ring recovers \(X\) since \(P\) is ample. Hence \(g\) extends to a regular involution of \(X\). Its projective action on the complete system fixes \(Y\) pointwise. A projective involution fixing an irreducible nondegenerate subvariety pointwise is scalar projectively, because otherwise its fixed locus is the union of two proper projective eigenspaces. Choose the linearization on \(P\) for which the induced action on \(H^0(P)\) is the identity. Such a normalization exists by rescaling a lift of the involution; its square is also the identity on \(P\), since it is so on the nonzero space of sections.

This involution has a fixed divisor. Suppose instead its fixed locus has dimension at most one (including the empty case). Let \(W\subset Y\) be the closure of the image under the rational map of its fixed points outside the base locus. This closed set has dimension at most one. For a general covering curve from §4 over a general ruling line \(L\), the involution on its normalization is the deck involution of the degree-two map to \(L\). This follows by spreading out the quadratic field action in (9) on the smooth generic connected curve over \(K'\), and then by agreement on the dense open of the component. The action is nontrivial on general fibres and the conjugate fibres over different sheets of \(K'/K\) are individually preserved. Riemann–Hurwitz gives \(2g(G^\nu)+2\ge4\) distinct branch values on \(L\): in degree two each ramification is simple and no two ramification points have the same image. The fixed ramification points of the normalization map to fixed points on \(X\). Since the *whole* \(G\) avoids the base locus, their images in \(Y\) are exactly the stated branch values, even if \(G\) is singular on \(X\). Thus \(L\) contains at least four points of \(W\), against the bound two in Lemma 8.2.

Now assume there are arbitrarily late nonbirational records, with any choice of representatives witnessing failure. Since \(\mathrm{Aut}(X)\) is finite, one actual involution \(g\) recurs on a subsequence \(q\to\infty\). Let \(R_1,\ldots,R_s\), \(s\ge1\), be its fixed prime divisors. These are fixed once and for all. Its fixed locus is smooth, by analytic linearization for a finite-order automorphism. On the normal line to each \(R_j\) its eigenvalue is \(-1\). The fibre character of each normalized \(P\) along each \(R_j\) is \(+1\), since some invariant section does not vanish at the general point of \(R_j\) by the absence of a fixed divisor of \(|P|\).

Apply the holomorphic Lefschetz formula of Atiyah–Singer to \(P\) with this linearization. Kodaira vanishing makes the trace on cohomology equal to \(N(P)\). The leading contribution on a fixed \(R_j\) is \(P^2 R_j/4\): the divisor integral has leading Chern character \(\tfrac12c_1(P)^2\), fibre character \(+1\), and constant normal denominator \(1-(-1)=2\). All remaining terms on each divisor are at most linear in \(P\). Fixed curve contributions are at most linear and isolated point terms are bounded. Their fibre characters are in \(\{1,-1\}\) and the fixed subvarieties and normal bundles are independent of \(P\). Since \(P=qu+r_q h\), the error is bounded by a fixed constant times \(1+q\). Consequently
\[
       N(P)=\tfrac14\sum_{j=1}^s P^2R_j+O_g(1+q),\qquad
       \lim_{q\to\infty}\frac{N(P)}{q^2}
                    =\tfrac14\sum_{j=1}^s u^2R_j>0                 \tag{10}
\]
on this subsequence. Numerical intersection suffices for this estimate after the genuine line bundle and its linearization have been established. This contradicts (5). It excludes nonbirational maps in every sufficiently late record, simultaneously for all representatives, by the contrary-sequence argument. The smooth and connected models, the parameter family of lines, the two-point choices and the dense opens used in the proof may vary with \(P\). The threshold in Theorem 8.1 is for the fixed threefold and fixed chart.

## 7. The birational case and the surviving numerical range

For a remaining late record use resolution (4) with \(\varphi\) birational. Put \(d=M^3=\deg Y\). Two general members of the free system intersect on \(Z\) in a smooth integral curve \(D\). Indeed Bertini smoothness applies successively on the smooth threefold and surface, and irreducibility applies successively since their image dimensions before the respective cuts are three and two. A general such intersection meets the open where \(\varphi\) is an isomorphism, and hence maps birationally onto the integral curve \(D_0\) given by the two general hyperplanes in \(Y\). Equivalently its image is the closure of the intersection on that dense open. Thus \(D\) is its normalization and \(\deg D_0=d\). There is no assertion about the scheme intersection of two record divisors on \(X\); it can contain base curves with multiplicity. The general linear section \(D_0\) is nondegenerate in the resulting \(\mathbb P^{r-2}\). For instance for an integral projective \(Y'\), \(H^1(\mathbb P,\mathcal I_{Y'})=0\) by \(H^0(\mathcal O_{Y'})=\mathbb C\); the ideal restriction sequence and Bertini give preservation of nondegeneracy on successive general cuts.

The divisor \(K_Z\) is linearly equivalent to an effective exceptional divisor by \(K_X\sim0\). Adjunction and nefness of \(M\) give
\[
                   g(D)=1+d+\tfrac12 K_Z M^2\ \ge 1+d .
\]
By the Castelnuovo genus bound in \(\mathbb P^{r-2}\), if \(n=r-3\) and \(d-1=mn+\epsilon\) with \(0\le\epsilon<n\), then \(g(D)\le\binom m2 n+m\epsilon\). This bounds geometric genus since it also bounds the arithmetic genus of the integral image. For \(m\le2\) this upper bound is less than \(d+1\); for \(m=3,\epsilon=0\) it equals \(d-1\). Hence \(d\ge3n+2=3r-7\). Now \(P^3\ge M^3\) gives \(P^3\ge3N(P)-10\). Substitution of (3) proves (1).

Along any upper records with \(qr_q\) bounded, dividing (1) by \(q\) gives \(C\le 6A\liminf qr_q\) on that sequence. If \(q_i\) is any sequence of positive denominators with \(q_i r_{q_i}\) bounded and \(q_i\to\infty\), choose \(j_i\le q_i\) minimizing \(r_j\) up to \(q_i\). The values \(r_j\) are pairwise distinct, so these are records. They satisfy \(r_{j_i}\le r_{q_i}\to0\), \(j_i\to\infty\), and \(j_i r_{j_i}\le q_i r_{q_i}\). This proves the second bound in (2) for all denominators. Together with §1, \(\liminf q\|q\alpha\|\ge\kappa\), where \(\|\ \|\) is distance to the nearest integer. Hurwitz gives \(1/\sqrt5\) as an upper bound for this liminf. Markoff's theorem says that a real irrational with this liminf strictly greater than \(1/3\) is quadratic. A root of an irreducible rational binary cubic is nonquadratic, proving its bound. These are liminf results, independent of any assertion that cubic partial quotients must be unbounded.

If \(F=L_1Q\) is the reducible cubic with an irreducible indefinite quadratic factor from round 007 §5, its signed minimum-norm Pell sequences give the now symmetric necessary tests
\[
            C\le2m_- L_1(u),\qquad C\le2m_+ L_1(u).
\]
Indeed write a Pell sequence as \(P=q u+t h\). On the positive side \(Q(P)=m_+=qt\,\partial_h Q(u)+O(t^2)\), with \(\partial_hQ(u)=3A/L_1(u)>0\); on the negative side the sign reverses. These are nearest one-sided integral classes for large \(q\), so (2) gives the claims. For the formal \(F_0=6(x+y)(x^2+8xy+y^2)\), \(\ell_0=12(x+y)\) in round 007, \(m_+=1\), and both minimum norms are positive integers. The formal data continue to pass these necessary tests, with equality on the positive minimum. They have not been realized on a variety with the proposed nef ray.

**Positive quadratic equality.** If \(C=2m_+L_1(u)\), the rational linear form \(\ell-2m_+L_1\) vanishes on an irrational line, so it vanishes identically. Along any positive minimum-norm Pell orbit tending to \(u\) from the ample side, its late elements \(P=qu+r_qh\) are themselves strict records. Indeed \(L_1\) is positive on the connected ample cone (the cubic is positive there and \(L_1\) is positive near \(u\)), so \(Q(h)>0\). For any \(0<j<q\) with \(r_j<r_q\), the positive number
\[
 Q(ju+r_jh)=j r_j\,\partial_hQ(u)+r_j^2Q(h)
\]
would be strictly less than \(Q(P)=m_+\), contrary to minimality on the integral lattice. Equality of the two distinct \(r\)'s is impossible. Thus the birationality conclusion and the sectional-curve calculation apply directly to these polarizations. Here \(\ell(P)=2P^3\), so \(P^3=3N(P)=3r+3\). Put \(k_0=P^3-d\). Then \(0\le k_0\le10\). For \(r-3>11\), the Castelnuovo division has \(m=3,\ \epsilon=11-k_0\); substitution gives the precise restrictions
\[
   0\le \pi(d,r-2)-g(D)\le20-2k_0,\qquad
   0\le K_ZM^2\le40-4k_0 .                                  \tag{11}
\]
Also \(M^2E\le k_0\), since \(T^3-M^3=E(T^2+TM+M^2)\) and both \(T,M\) are nef. In particular, for the exceptional primes in \(E\) with two-dimensional image, their image degrees times their mapping degrees, weighted by their coefficients in \(E\), sum to at most ten on each such record. This is a bound on the change of degree under removal of the base ideal on the given birational model; \(P^3\) itself still tends to infinity.

**Remaining geometric obligation.** At arbitrarily late records on a hypothetical \(X\), one now needs a contradiction or a realization with **birational** complete systems, \(P^3\to\infty\), \(N(P)\to\infty\), and (1). A general moving complete-intersection curve has geometric genus at least its image degree plus one. A covering family of \(P\)-degree one or two cannot persist for such a birational \(P\): a general member meets the isomorphism open, maps birationally onto a line or a conic, and would make \(X\) uniruled. Exceptional curves and base curves can still occur on a proper subset. The argument so far does not prevent a sequence of these varying birational polarizations or make their volumes uniformly bounded. One concrete next test is the quantitative near-maximal-genus range (11). In the maximum case the sectional curve lies on a surface of minimal degree under the classical Castelnuovo hypotheses. It remains to determine which of the bounded genus deficits yield a containing scroll and whether any such constraint lifts to the threefold image and forces a reducible divisor on \(X\). Containment of a single sectional curve in a scroll is insufficient. Strict small slopes leave a wider birational range. No arbitrary-dimensional absolute or relative cone or finiteness assertion follows.

## Primary sources checked

- O. Fujino, *Effective base point free theorem for log canonical pairs, II. Angehrn–Siu type theorems*, Michigan Math. J. 59 (2010), Theorem 1.2, pp. 303–304. The hypothesis tests every irreducible subvariety through either of two closed points and uses \(\sum 2^{1/k}k/c(k)\le1\). [Author's paper](https://www.math.kyoto-u.ac.jp/~fujino/effective2-final.pdf).
- M. F. Atiyah and I. M. Singer, *The index of elliptic operators III*, Ann. of Math. 87 (1968), holomorphic Lefschetz Theorem (4.6), pp. 565–566. The leading coefficient in (10) uses the actual fibre character of the normalized lift. [Primary text](https://math.uchicago.edu/~shmuel/tom-readings/AS%20III.pdf).
- M. G. Cifani, A. Cuzzucoli and R. Moschetti, *Monodromy of projections of hypersurfaces*, §3, Def. 3.2 and Lemma 3.3, for the classical characteristic map on a line. Lemma 8.2 above proves the required rectangular-matrix version for a threefold in arbitrary projective codimension; the cited square-matrix result has a different ambient hypothesis. [Paper](https://doi.org/10.1007/s10231-021-01132-3).
- D. Eisenbud and J. Harris, *Curves of almost maximal genus* (from Chapter III of *Curves in Projective Space*), Theorem (3.7), p. 87, for the Castelnuovo genus bound on a reduced irreducible nondegenerate curve over \(\mathbb C\). Theorem (3.11) treats equality in its stated range. [Primary text](https://eisenbud.github.io/papers/pdfs/1982-002.pdf).
- D. Roy, *Markoff–Lagrange spectrum and extremal numbers*, Acta Math. 206 (2011), pp. 325–326 and §2, for the normalization of Hurwitz's and Markoff's classical conclusions. [Primary text](https://arxiv.org/abs/0906.0611).

The project inputs were the prescribed original obstacle packet and mission/definition references, the independent-line protocol, and the independent line's own notes. No informed-line or Main result was used.

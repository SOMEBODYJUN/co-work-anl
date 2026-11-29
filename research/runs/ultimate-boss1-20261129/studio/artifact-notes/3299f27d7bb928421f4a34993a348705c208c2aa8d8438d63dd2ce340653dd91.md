# Independent round 009 — bounded genus deficit excludes birational record systems

**Hypotheses and status.** Work over \(\mathbb C\). Fix the smooth connected projective threefold \(X\) of independent round 008 with \(K_X\equiv0\), finite fundamental group and Picard number two. Fix the numerical Cartier basis \(v,h\), with \(h\) ample, and the hypothesized irrational nef class \(u=v+\alpha h\) with \(u^3=0,\ A=u^2h>0,\ C=c_2(X)u>0\). For a strict upper record of \(r_q=\lceil q\alpha\rceil-q\alpha\), let \(P\) be **any** line bundle of class \(qu+r_qh\). Write \(\ell(P)=c_2(X)P,\ N=h^0(X,P),\ r=N-1\). For a birational record system let \(Y\) be its embedded image and \(k_0=P^3-\deg Y\ge0\). Round 008 is a predecessor proof candidate for eventual birationality, integrality of every divisor, and \(N\longrightarrow\infty\). The geometric theorem below states its own hypotheses independently of that candidate. This manuscript awaits nonauthor review.

**Theorem 9.1.** On the above record systems, for all sufficiently large record denominators, simultaneously for every such Cartier representative,
\[
                  2P^3-\ell(P)-4k_0>\log_2(N-4)-120.                 \tag{1}
\]
In particular, \(2P^3-\ell(P)\to+\infty\). For the indefinite irreducible quadratic factorization \(D^3=L_1(D)Q(D)\) of round 008, the positive minimum-norm inequality improves to
\[
                        C<2m_+L_1(u).                           \tag{2}
\]
No fixed variety with the stated ray realizes the preceding positive quadratic equality regime, including its entire bounded range \(0\le P^3-\deg Y\le10\). This does not require the linear system on \(X\) to be globally generated, its image to be normal, or the image of a section to be projectively normal.

**Remaining scope.** The inequalities in the strict quadratic range and in the general irreducible-cubic case permit a difference of order \(q\) along one-sided approximants. Inequality (1) does not settle their existence. The full arbitrary-dimensional absolute and relative A+B+C mission stays open.

## 1. An embedded threefold with integral divisors cannot have low-gonality general section curves

Consider an integral nondegenerate projective threefold \(Y\subset\mathbb P^r\), a smooth projective threefold \(Z\) with a birational morphism \(\varphi:Z\to Y\), and \(M=\varphi^*\mathcal O_Y(1)\). All hyperplane systems on \(Z\) in this section are the pullbacks of the ambient hyperplanes. Set \(d=M^3\). Suppose that there is a dense open \(Y^\circ\subset Y_{\rm sm}\) such that no hyperplane contains two distinct integral surfaces of \(Y\) which both meet \(Y^\circ\). If \(b\) is a positive integer satisfying
\[
            d>(b+1)^2,\qquad r\ge 2\binom{b+3}{3},             \tag{3}
\]
the normalization of the general two-hyperplane section of \(Y\) has gonality greater than \(b\). We use the geometric gonality of a smooth connected projective curve, the minimum degree of a nonconstant morphism to \(\mathbb P^1\).

For the proof, take general hyperplanes with smooth integral pullback surface \(S\in |M|\) and smooth integral moving curve \(D\in |\mathcal O_S(M)|\) on \(S\). More precisely these are the full inverse hyperplane divisors on \(Z\) and their general intersection. Successive Bertini smoothness and irreducibility apply because the respective moving images have dimensions three and two. The curve \(D\) meets the isomorphism open and is the normalization of the embedded integral section. Its self-intersection on \(S\) is \(d\).

If the general \(D\) had a pencil of degree at most \(b\), for general \(S\) we could choose such a \(D\) on it. Serrano's surface extension theorem gives a morphism \(S\to\mathbb P^1\) extending the chosen pencil, since \(D^2>(b+1)^2\). Its conclusion on a smooth surface uses positive self-intersection of the smooth irreducible curve, with no ampleness requirement here. A general fibre has total \(M\)-degree at most \(b\), by intersecting with \(D\). Hence a dense open part of the image \(Y\cap H\) is swept by integral curves of ambient degree at most \(b\) contained in \(H\). Indeed the fibre component through a general point on \(S\) meets the birational isomorphism open, has positive \(M\)-degree and maps birationally to an integral curve. Disconnected fibres cause no problem. This conclusion concerns image degrees, so it makes no assertion about the degree on \(X\) of exceptional or base curves.

For clarity about the generality of the flag, pairs \((y,H)\) such that \(H\) contains an integral curve of degree \(\le b\) on \(Y\) through \(y\) form a constructible subset of the point-hyperplane incidence. One can use the finitely many relevant Hilbert polynomials (degree at most \(b\), arithmetic genus between zero and the plane genus bound), the integral-member loci and the universal incidence. The preceding dense coverage on general \(H\) gives a dense constructible subset, hence a dense open in the incidence. It follows that through general \(y\), a general hyperplane containing \(y\) contains such a curve through \(y\). Infinitely many distinct such curves pass through that point. Finitely many fixed curves through \(y\) would put the hyperplanes in a finite union of proper linear subspaces of the hyperplanes through \(y\).

At a smooth \(y\in Y\), consider the linear space \(O_b(y)\) cut out by all ambient linear forms whose restrictions vanish to order at least \(b+1\) on \(Y\) at \(y\). Its projective dimension is at most \(\binom{b+3}{3}-1\), by the length of the algebra of \(b\)-jets at a smooth threefold point. Every integral curve through \(y\) of ambient degree at most \(b\) lies in \(O_b(y)\). A linear form of this order pulls back to order at least \(b+1\) on any normalized branch through \(y\), whereas a hyperplane section on the normalized curve has degree at most \(b\). This works at singular points of the curve as well. The infinitely many curves thus give an integral surface component of \(Y\cap O_b(y)\) containing \(y\). Indeed the intersection is proper by (3) and nondegeneracy, and has only finitely many components. The union of its surface components contains infinitely many of the curves through \(y\).

Choose \(y_1\) general in \(Y^\circ\), and choose \(y_2\) general there outside the first surface. This gives two distinct surfaces in spaces of projective dimension at most \(\binom{b+3}{3}-1\). Their joint span has dimension at most \(2\binom{b+3}{3}-1<r\), in contradiction with the hyperplane condition. The argument rules out the hypothesis on the general flag. Equivalently, if a uniform degree-\(b\) bound holds for all smooth general section curves, (3) is impossible. The degree-\(\le b\) gonality condition in the smooth family is closed locally on the flag base, by properness of the relative Picard scheme and the closed locus \(h^0\ge2\), allowing removal of base points.

For a birational complete linear system \(|P|\) on a smooth \(X\) all of whose divisors are integral, that hyperplane condition holds. Take a common dense open on which the map from \(X\) and its birational inverse are isomorphisms and on which the system is defined. Each surface of \(Y\) meeting it has a distinct divisorial closure on \(X\). A hyperplane containing both would give a section of the actual bundle \(P\) whose divisor contains both. Nondegeneracy makes this section nonzero. This is the passage back to Cartier divisors on the original \(X\).

## 2. A curve through a large symmetric point section

We give the dimensional and cardinality estimates needed to treat every bounded Castelnuovo deficit and to obtain (1). Here \(n\) denotes the projective dimension of a hyperplane, not the dimension of the ambient space of its parent curve.

**Lemma 9.2.** Let \(\Gamma\subset\mathbb P^n\) be a linearly general set of \(d\) geometric points in symmetric position in characteristic zero. By symmetric position we mean that the absolute Galois action on the points over the field of definition induces the full permutation group, as for the geometric generic hyperplane section of an integral complex curve. Let \(h_\Gamma(2)=2n+m\), with \(m\ge1\). Use
\[
       k=m+2,\qquad B=2^{k+2}.
\]
Assume \(n\ge k+2,\ d\ge2n+2m+1,\ d-n+k>B^2+2B,\ d>2(n+B),\ n>B+2\). Then an integral nondegenerate curve \(J\subset\mathbb P^n\) through every point of \(\Gamma\) has degree at most \(n+m-1\). It is a component of the common zero locus of the quadrics through \(\Gamma\), and the latter is a smooth curve locally at the marked points.

*Leading terms and projections.* Label \(n+1\) marked points as the coordinate vertices. In graded lex order, Petrakiev's Corollary 3.9 gives the following leading monomials of quadratic equations of \(\Gamma\):
\[
           x_i x_j\quad(0\le i\le n-m-1,\quad i<j\le n-1).
                                                                    \tag{4}
\]
The hypotheses for that result are symmetric position, \(d\ge2n+2m+1\), \(m\le n-2\), and \(h_\Gamma(2)=2n+m\). Its input is the Fano–Eisenbud–Harris generalized Castelnuovo lemma. We use (4) for arbitrary \(m\) with those hypotheses. We do not assume the conjecture on existence of a containing curve stated in Petrakiev §3.1. The argument below gives a range with a stronger cardinality hypothesis.

Keep \(k+1\) coordinate variables. Let \(I\) index the \(n-k\) omitted variables. For \(J_0\subset I\) of size \(0,1\) or \(2\), restore the coordinates indexed by \(J_0\) and call the target \(\mathbb P^t\), \(t=k+|J_0|\). Project from the span of the still omitted vertices. The residual set \(\Gamma_{J_0}\) consists of \(d-n+t\) distinct points in linear general position. In particular every omitted centre which is restored becomes its own marked coordinate vertex. Linear general position of the full set ensures that no further marked point is lost or identified. The remaining points are in symmetric position over the field obtained by adjoining the centres individually. Projection to the quotient by their span is defined over that field. The use of a coordinate frame to calculate leading terms imposes no condition on the intrinsic projected quadric locus under the permutations of the residual points.

In the vertex ordering with the omitted centres first, (4) gives for \(i=n-t\) all \(t-1\) leading terms \(x_i x_j,\ i<j\le n-1\). The corresponding quadrics involve only the last \(t+1\) variables: a monomial of degree two involving an earlier variable would have greater lex order. Each thus gives a quadric of the projected marked set. In the chart at the vertex \(p_i\) their linear terms have independent pivots \(x_j/x_i\), by triangularity. The common zero scheme of **all** quadrics through the projected set has tangent dimension at most one at \(p_i\). By residual symmetry it has that property at every marked point. The same argument, taking \(i=0\), applies to the full quadric locus in \(\mathbb P^n\).

*Curves at the three projection dimensions.* The sum of degrees of the reduced irreducible components of a common zero locus of quadrics in \(\mathbb P^t\) is at most \(2^t\). For this elementary Bézout bound, retain components already contained in the base locus and cut the other components by a general quadric of the system, chosen not to contain any of them. The total degree at most doubles at each cut. After \(t\) cuts discard residual points outside the base. Every irreducible component of the base has been retained or occurs as a final point. This also bounds mixed-dimensional base loci.

Write \(L_{J_0}\) for the common zero locus in \(\mathbb P^t\). There are more than \(B^2+2B\) marked points, and \(2^t\le B\). They cannot all be isolated. Transitivity shows that each lies on a positive-dimensional component. The tangent bound gives a regular one-dimensional local ring at every mark, hence a unique local curve component there. The equivalence relation of belonging to the same geometric component is invariant under every residual permutation. Since there are fewer components than marked points, two marks lie on one component. Double transitivity puts all marks on that component. Denote the resulting integral curve by \(J_{J_0}\). It is nondegenerate, smooth at the marks, and has degree at most \(B\). It is the unique degree-\(\le B\) integral curve through them. Indeed any second such curve is contained in every quadric through the marks by Bézout on its normalization, since their number is \(>2B\), and the local curve component at a mark is unique.

*Birational compatibility.* We record a concrete uniform bound on exceptional smooth centres of projection of a nondegenerate integral curve \(U\) of degree \(e\) in projective dimension at least three. At most \(e^2\) smooth points \(p\) have inner projection of generic degree greater than one. The characteristic-zero trisecant lemma says a general chord of such a curve meets it in just its two defining points. This geometric statement applies over an algebraically closed characteristic-zero function field as well, by descent of the curve and its incidence varieties to a finitely generated subfield of characteristic zero, embedding that subfield in \(\mathbb C\), and invariance of geometric dimensions under algebraically closed field extension. Thus the locus of bad smooth centres is finite. In detail, the locus where a general second point lies on a trisecant with \(p\) is constructible by the incidence of three distinct collinear points and fibre dimension, and no positive-dimensional subset can have that property by the lemma. In characteristic zero any higher-degree projection has such a general second point. Choose one smooth general \(z\) where projection is birational and which is simultaneously general for the finite list of exceptional \(p\)'s. For each such \(p\) the line \(pz\) contains a third distinct smooth point. In the projection away from \(z\), the normalization therefore has two distinct points over the image of \(p\). The sum of the numbers of branches over points with at least two branches is at most twice the total delta invariant, since the delta invariant is at least the number of branches minus one. The projected curve has degree \(e-1\) (a smooth projection centre and generic degree one), so its arithmetic genus is at most the plane genus bound for degree \(e-1\). This proves the asserted loose \(e^2\) bound.

Applied to each \(J_{J_0}\) with \(|J_0|=1,2\), residual symmetry shows that none of its marked points is a bad smooth centre: otherwise all would be bad and their number exceeds \(B^2\). Therefore projection away from the restored vertex \(i\in J_0\) maps this curve birationally onto \(J_{J_0\setminus\{i\}}\). Its image has degree at most \(B\) and contains every residual mark, so this last identification follows from uniqueness. Normalizations are consequently identified by these projections. The identifications through any two orders of deletion agree, as the ultimate coordinate projection is the same on the dense open where it is defined.

*Reassembling the coordinates.* Let \(V\) be the normalization of \(J_\varnothing\) and \(L\) the pullback of its hyperplane bundle. Write \(w_0,\ldots,w_k\) for its coordinate sections generating \(L\). For each \(i\in I\) the normalization of \(J_{\{i\}}\) is identified with \(V\). The coordinate subsystems for projection away from the restored vertex have base divisor precisely its unique preimage \(b_i\), with multiplicity one. Indeed the ambient projection is from a single point, the curve is smooth and immersed there, and some linear form through it has order exactly one. After subtracting this point the projection gives the sections \(w_j\). More explicitly the equality of the maps to \(\mathbb P^k\) identifies their hyperplane pullback bundles and coordinate tuples up to common scalar, which is fixed by the common coordinates. The additional coordinate is therefore a rational section \(s_i\) of \(L\) with a **single simple pole** at \(b_i\). It is nonzero in the restored homogeneous coordinate at that vertex.

For \(i\ne j\), the normalization of \(J_{\{i,j\}}\) has distinct points over its two distinct smooth marked vertices \(p_i,p_j\). Projection forgetting \(j\) is regular at \(p_i\) and maps it to the smooth vertex \(p_i\) of \(J_{\{i\}}\). Hence the corresponding point on \(V\) is \(b_i\). Exchanging \(i,j\) identifies the other point with \(b_j\). Compatibility of the two one-coordinate maps therefore gives \(b_i\ne b_j\). None of the \(b_i\) lies above a residual mark on \(J_\varnothing\). Each such mark is smooth and has an actual marked lift distinct from the restored vertex on \(J_{\{i\}}\), and the morphism between normalizations is an isomorphism.

The coordinate tuple \(\{s_i\}_{i\in I},w_0,\ldots,w_k\) now consists of sections of \(L(\sum_{i\in I}b_i)\). It has no common zero. Off the distinguished points the \(w_j\) generate, and at \(b_i\) the \(i\)-th section is nonzero while every other section vanishes. Thus its image contains every centre \(p_i\). For each residual mark, its point on \(V\) gives the original full coordinate tuple: every individual restored coordinate relative to the same nonzero \(w_j\) is determined by the actual marked lift in \(J_{\{i\}}\). The image is a nondegenerate integral curve \(J\) birational to \(V\) by projection. In particular
\[
                        \deg J\le B+n-k .
\]
Here the projection centres are accounted for one by one on the normalization. Taking the inverse image of an arbitrary sectional scroll would not give this conclusion.

Since \(d>2(n+B)\), every quadric through \(\Gamma\) contains \(J\), and \(h_J(2)=h_\Gamma(2)=2n+m\). The full tangent bound at the marks gives the asserted local component statement. Finally cut \(J\) by a general hyperplane. Its \(e=\deg J\) points impose at least \(\min(e,2n-1)\) conditions on quadrics in \(\mathbb P^{n-1}\) by uniform position. The Hilbert-function hyperplane inequality gives
\[
                   2n+m=h_J(2)\ \ge\ n+1+\min(e,2n-1).
\]
Our previous bound \(e\le B+n-k\) and \(n>B+2\) give \(e<2n-1\). We conclude \(e\le n+m-1\), as claimed. \(\square\)

## 3. Lifting to a surface, then bounding gonality

Let \(D\) be a smooth curve with a base-point-free birational linear series. Complete it on \(D\), giving an integral curve \(C'\subset\mathbb P^{n+1}\) of the same degree \(d\). This model is linearly normal, even if singular. Indeed
\[
 H^0(\mathbb P^{n+1},\mathcal O(1))\ \longrightarrow\
 H^0(C',\mathcal O_{C'}(1))\ \hookrightarrow\ H^0(D,L)
\]
has composite an isomorphism by construction, where \(L\) defines the complete series. Its normalization is \(D\) because the original series was birational. The argument does not require quadratic normality.

Assume the general hyperplane section \(\Gamma\) satisfies Lemma 9.2. The geometric generic section, over the function field of the dual projective space, has the full symmetric monodromy by the characteristic-zero uniform position principle in its monodromy form. Let \(W\) be the scheme cut out by all quadrics through \(C'\). The ideal restriction sequence for a general hyperplane \(H\) and \(H^1(\mathcal I_{C'}(1))=0\) show that every quadric in \(H\) through \(\Gamma\) is a restriction. Consequently \(W\cap H\) is the full quadric locus of \(\Gamma\) scheme-theoretically. At its marked points it is locally the curve obtained in Lemma 9.2. Some integral surface \(T\subset W_{\rm red}\) contains \(C'\) and has degree at most \(n+m-1\). To see the dimensions explicitly, take the finitely many irreducible components of \(W_{\rm red}\) over \(\mathbb C\). A general section misses the finite intersections of \(C'\) with components not containing \(C'\). At a geometric generic mark the hyperplane cuts the components containing \(C'\) in maximal local dimension exactly one. Hence some such component is a surface and none has dimension greater than two there. The general hyperplane section of that integral surface is integral by Bertini. It contains a mark and so is the unique curve component there, of degree at most \(n+m-1\). This reasoning may be done on the geometric generic hyperplane, so it does not require separately choosing a family of compatible containing surfaces. The surface \(T\) is nondegenerate because \(C'\) is.

We give the next step with its numerical dependencies. Suppose that
\[
 n\le e=\deg T\le n+m-1,\qquad m-1<n-1,\qquad
 n>(m+1)^2,\qquad n\ge4m,\qquad m<d\le4n.                 \tag{5}
\]
Then
\[
                             \operatorname{gon}(D)\le16m.       \tag{6}
\]
Choose a smooth projective resolution \(\widetilde T\to T\) which is an isomorphism over its smooth open, and write \(H_T\) for the pullback hyperplane class. A general hyperplane cuts an integral nondegenerate curve \(B_0\subset\mathbb P^n\) of degree \(e\) on \(T\). Nondegeneracy follows from \(H^1(\mathcal I_T)=0\), or from the ideal restriction sequence. Its arithmetic genus is at most \(e-n\le m-1\) by the ordinary Castelnuovo bound for \(n\le e<2n-1\). The full general pullback \(B_1\) is smooth integral by Bertini and maps birationally to \(B_0\). In particular \(B_1\) is its normalization and \(B_1^2=e\). For a curve of genus \(g\le m-1\), Riemann–Roch on \((g+1)p\) supplies a nonconstant rational function of degree \(b\le m\). Since \(e>(b+1)^2\), this pencil extends to a morphism \(f:\widetilde T\to\mathbb P^1\) by the surface extension theorem. A full fibre \(F\) has \(H_T F=b\).

The curve \(C'\) is not contained in the singular locus of \(T\). Otherwise its \(d\) distinct intersections with a general hyperplane would all be singular points of \(B_0\). A singular point of an integral surface has embedding dimension at least three, and cutting by one local equation reduces embedding dimension by at most one. Each of the \(d\) singular points of the integral curve contributes at least one to the difference between its arithmetic and geometric genera. This contradicts \(p_a(B_0)\le m-1<d\). Thus the strict transform of \(C'\) is birational to it, and its normalization \(D\) maps to \(\widetilde T\). The restriction \(f|_D\) is nonconstant. If the strict transform were vertical it would be a component of a fibre and have hyperplane degree at most \(b<d\).

For a general \(t\in\mathbb P^1\), the image of \(F_t\) spans a projective space of dimension at most \(2b-1\). Its components have positive \(H_T\)-degree, because a birational surface resolution followed by a finite normalization has only finitely many contracted curves. Each integral image curve spans at most its degree, the sum of the image degrees is at most \(b\), and there are at most \(b\) components. The general fibre is reduced in characteristic zero. Now a hyperplane contains the joint spans for
\[
                           j=\left\lfloor\frac{n+1}{2b}\right\rfloor
\]
distinct general fibres since their joint span has dimension at most \(2bj-1\le n\). This hyperplane cannot contain \(C'\), which spans \(\mathbb P^{n+1}\). On \(D\) its hyperplane divisor therefore contains at least \(j\deg(f|_D)\) distinct points, choosing the fibre values off the branch locus. Hence \(\deg(f|_D)\le d/j\). As \(j\ge n/(4m)\) when \(n\ge4m\), (5) proves (6). Both this argument and §1 work on smooth resolutions and use the actual moving image degrees.

## 4. Logarithmic separation from the Castelnuovo range

The following argument proves a more general assertion independent of the rank-two arithmetic. Take any smooth connected projective complex threefold with \(K_X\equiv0\), and an ample Cartier bundle \(P\) whose complete system is birational and all of whose members are integral. Whenever \(r=h^0(P)-1\) is sufficiently large the estimate (1) holds. In particular it applies uniformly over the representatives in Theorem 9.1 as soon as the predecessor's eventual conclusions hold.

Resolve the base ideal of the complete system. Write \(\pi:Z\to X,\ \pi^*P=M+E\) with \(E\ge0\), where \(M\) is the pullback hyperplane line bundle of the birational image \(Y\). Both \(\pi^*P\) and \(M\) are nef. Thus \(d=M^3\le P^3\) by intersection with \(E\) in the difference of cubes. For the smooth moving sectional curve \(D\) of §1,
\[
 g(D)=1+d+\tfrac12K_ZM^2\ge d+1.
\]
Here \(K_Z=\pi^*K_X+K_{Z/X}\) and the relative canonical divisor is effective. We use two general moving hyperplanes on \(Z\), so fixed base curves in the system on \(X\) are allowed. The image of \(D\) is a nondegenerate curve in \(\mathbb P^{r-2}\). Successive general hyperplane sections of an integral nondegenerate variety of dimension at least two are integral and nondegenerate, using Bertini and \(H^1(\mathcal I)=0\) for the ideal of each integral projective variety. The induced series on \(D\) is birational and base-point-free.

Put
\[
          s=r-3,\qquad w=d-3N,\qquad n=h^0(D,M|_D)-2\ge s.
\]
The complete model \(C'\) of §3 has degree \(d\), geometric genus \(g(D)\) and arithmetic genus at least \(g(D)\). The ordinary Castelnuovo bound in \(\mathbb P^{n+1}\) implies \(d\ge3n+2\). In the division \(d-1=\lambda n+\epsilon\), \(0\le\epsilon<n\), its upper bound is \(\binom{\lambda}{2}n+\lambda\epsilon\). For \(\lambda\le2\), or for \((\lambda,\epsilon)=(3,0)\), that upper bound is strictly less than \(d+1\). In terms of \(w\),
\[
                         d=3s+12+w .
\]
Suppose, seeking a contradiction for arbitrarily large \(s\), that
\[
                         w\le\tfrac14\log_2 s-30.               \tag{7}
\]
Then \(n\ge s\), \(n\le s+O(\log s)\), and \(a=d-1-3n\) satisfies \(1\le a\le11+w<n\) for large \(s\). The classical genus bound is now \(\pi(d,n+1)=3n+3a\) and its excess above \(g(D)\) is at most \(2a-2\).

For the geometric generic hyperplane section \(\Gamma\subset\mathbb P^n\) of \(C'\), the Hilbert-function proof of the bound gives
\[
 \begin{split}
 p_a(C')&\le \sum_{t\ge1}(d-h_\Gamma(t)),\\
 h_\Gamma(t)&\ge\min(d,tn+1),\\
 \sum_{t\ge1}\bigl(d-\min(d,tn+1)\bigr)&=\pi(d,n+1).
 \end{split}                                                    \tag{8}
\]
The summand of the excess at \(t=2\) is nonnegative and cannot exceed the total excess \(\pi-p_a(C')\le2a-2\). Therefore
\[
        h_\Gamma(2)=2n+m,\qquad 1\le m\le2a-1\le21+2w.         \tag{9}
\]
The use of the completed series precedes (8), so no nontrivial lifting of quadrics is being assumed for a non-linearly-normal curve model.

With \(k=m+2,\ B=2^{m+4}\), (7) and (9) give
\[
                         B^2\le 2^{50+4w}\le 2^{-70}s .
\]
All hypotheses of Lemma 9.2 now hold for large \(s\). In particular \(n\ge k+2,\ n>B+2,\ d>2(n+B),\ d\ge2n+2m+1\) and \(d-n+k>B^2+2B\), since \(n\ge s\), \(d\ge3n+2\), and \(m=O(\log s)\). Sections 2–3 give an integral surface of degree \(e\) with \(n\le e\le n+m-1\) containing \(C'\). The lower bound \(e\ge n\) is the minimum degree of a nondegenerate surface in \(\mathbb P^{n+1}\). Conditions (5) hold for large \(s\), so \(\operatorname{gon}(D)\le16m\).

This applies to every general smooth integral flag under consideration, even when its completed series and the corresponding \(m\) vary. For this one \(P\), an integer uniform bound for the flags is \(b=16(21+2w)\), positive by (9). Under (7) it is \(O(\log s)\). We have \(d\ge3s+2>(b+1)^2\) and \(r=s+3\ge2\binom{b+3}{3}\) for large \(s\). Section 1 gives the opposite gonality inequality, using the integral members of \(|P|\). This contradiction proves \(w>\tfrac14\log_2 s-30\). Kodaira vanishing for \(P=K_X+(P-K_X)\) and Riemann–Roch with \(K_X\equiv0\) give \(12N=2P^3+\ell(P)\). Consequently \(4w=4(d-3N)=2P^3-\ell(P)-4k_0\) and \(s=N-4\), proving (1). All large-parameter estimates used here are universal inequalities in \(s\) under (7). There is no lower bound on the rate of growth of the denominators or a presumption that one exceptional prime works for multiple systems.

## 5. Pell equality and the strict range

Normalize \(F=L_1Q\) near the irrational quadratic ray as in round 008, with \(L_1(u)>0\), \(\partial_hQ(u)=3A/L_1(u)>0\) and \(m_+\) the least positive represented value in the primitive integral quadratic normalization. Round 008 gives \(C\le 2m_+L_1(u)\) from the positive minimum-norm Pell orbit. For completeness, if equality holds, the rational linear form \(\ell-2m_+L_1\) vanishes on the irrational line \(\mathbb R u\), and thus vanishes identically. As \(F>0\) on the ample cone, \(L_1\) is positive throughout it by its sign near \(u\), giving \(Q(h)>0\). Let \(P=qu+r_qh\) run along a positive minimum-norm Pell orbit from the ample side approaching \(u\). For large \(q\) its positive \(h\)-error is \(r_q<1\). If \(0<j<q\) had \(r_j<r_q\), then
\[
 0<Q(ju+r_jh)=j r_j\,\partial_h Q(u)+r_j^2Q(h)
                 <q r_q\,\partial_h Q(u)+r_q^2Q(h)=m_+,
\]
contrary to minimality. The \(r_j\)'s are distinct, so the Pell members are strict upper records. Numerical equality on their entire class gives \(\ell(P)=2P^3\) on each, contrary to (1) since \(k_0\ge0\) and \(N\to\infty\). This proves (2).

There is also an explicit fine-scale one-sided consequence. Set \(\kappa=C/(6A)\). On record sequences with \(qr_q\le K\) for a fixed \(K\), expanding \(P^3\) gives
\[
       2P^3-\ell(P)=6Aq(qr_q-\kappa)+O_{X,h,K}(1/q).
\]
Moreover \(N\ge q C/12+O(1)\) by Riemann–Roch. Thus
\[
        q(qr_q-\kappa)\ \ge\ \frac{\log_2 q}{6A}-O_{X,h,K}(1).
                                                                    \tag{10}
\]
The same holds on all denominators with \(qr_q\le K\). Choose the unique record \(j\le q\) minimizing \(r_i\) up to \(q\), so that \(jr_j\le qr_q\) and \(j\to\infty\) on any such sequence of unbounded denominators. The uniform positive record lower bound \(jr_j\ge c>0\) from round 008 gives \(1\le q/j\le K/c\). Apply (10) to \(j\), multiply by \(q/j\) and use \(\log_2 j\ge\log_2 q-\log_2(K/c)\). This supplies the stated lower bound at \(q\). It does not give strict separation of the two numerical liminfs in every irrational degree.

For a concrete next test, the strict range includes the formal type
\[
 L_0=x+y,\quad Q=x^2+8xy+y^2,\quad F=12L_0Q,\quad \ell=12L_0 .
\]
Near the same irrational zero \((-4+\sqrt{15},1)\) with \(L_0>0\), the positive minimum norm is one, achieved on the approaching Pell orbit of \((x+4y)^2-15y^2=1\). The formal Riemann–Roch integer is \(L_0(2Q+1)\). For this orbit the three numerical quantities are \(P^3=12L_0(P),\ \ell(P)=12L_0(P),\ N=3L_0(P)\). Thus \(P^3=4N\) and the excess \(2P^3-\ell(P)\) grows linearly, meeting the new bound. No threefold with those numerical data and the proposed nef ray is asserted. A precise remaining geometric test is to rule out, or realize on one fixed qualifying threefold, this \(P^3=4N,\ \ell(P)=P^3\) birational sequence. Its sectional degrees must obey \(3N+\tfrac14\log_2(N-4)-30<d\le4N\). When \(d-3N\) is proportional to \(N\), (9) can allow \(m\) proportional to \(N\), while the proof in §2 requires at least \(2^{2m+8}\)-scale residual cardinality. The remaining problem in that range is to exploit the fixed threefold or to control the projected quadratic loci with fewer marked points. None of (1), (2) or (10) gives the unrestricted absolute A+B+C result or any relative analogue.

## Primary references and provenance

- D. Eisenbud and J. Harris, *Curves of almost maximal genus*, Chapter III of *Curves in Projective Space* (1982), pp. 83–89, especially (3.1), (3.3)–(3.7), and the full symmetric monodromy statement preceding (3.4). Proposition (3.19) gives the higher-dimensional scroll in the classical point lemma. Their theorem for curves on low-degree surfaces uses its own degree threshold. The coordinate reconstruction in §2 and the use of §1 avoid transferring that theorem outside its hypotheses. [Authors' text](https://eisenbud.github.io/papers/pdfs/1982-002.pdf).
- I. Petrakiev, *A Step in Castelnuovo Theory via Gröbner Bases*, arXiv:math/0604517v1, 24 April 2006, §§3.1–3.3, specifically Lemma 3.3, Corollary 3.9, Lemma 3.11 and the graded-lex elimination description on pp. 9–10. The point-curve lifting result in his Lemma 4.1 uses the specific degree bounds for the two projections in its statement. Our distinct-pole construction in §2 instead uses single and paired restored coordinates and the larger cardinality bounds given there. His Theorem 2.16 has explicit windows for \(\alpha\le4\). The published paper is *Castelnuovo theory via Gröbner bases*, J. reine angew. Math. 619 (2008), 49–73. The numbering used in this note is the indicated preprint's. [Preprint](https://arxiv.org/pdf/math/0604517) · [Publication](https://doi.org/10.1515/CRELLE.2008.040).
- F. Serrano, *Extension of morphisms defined on a divisor*, Math. Ann. 277 (1987), 395–413, Theorem 3.1. The characteristic-zero smooth-surface case \(D^2>(b+1)^2\) also follows from M. Enokizono, *An integral version of Zariski decompositions on normal surfaces*, arXiv:2007.06519v2 (17 November 2020), Theorem 6.1 and Remark 6.2. Both applications are to a smooth irreducible curve on a smooth projective surface. [Serrano](https://doi.org/10.1007/BF01458322) · [Enokizono](https://arxiv.org/pdf/2007.06519).
- K. Ranestad, A. Seigal and K. Wang, *A real generalized trisecant trichotomy*, arXiv:2409.01356v2 (4 March 2026), introduction and Theorem 1.1 for the classical complex generalized trisecant lemma. We use only that a general chord of a nondegenerate integral curve in projective dimension at least three is not trisecant. The uniform quadratic bound on bad smooth centres is derived in §2. [Paper](https://arxiv.org/pdf/2409.01356v2).
- The project inputs were the specified obstacle packet, mission and definitions, the supplied operating instructions, and the independent line's own round 007/008 material and journal. The preceding manuscript used here is round008.md, SHA-256 **4e9e6fe8bd68f393c3374070e30e02150a57f145ed5fe807adb43790e5d2efd0**. No informed-line or Main mathematical content, registry, studio evidence, outside correspondence, computer algebra or finite numerical certificate entered this proof.

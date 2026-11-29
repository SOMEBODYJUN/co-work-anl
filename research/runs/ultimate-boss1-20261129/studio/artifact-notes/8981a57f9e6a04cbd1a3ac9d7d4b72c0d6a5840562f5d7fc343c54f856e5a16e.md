# A bound on primitive normals of divisorial nef walls

**Candidate for nonauthor review.** For a fixed projective \(\mathbb Q\)-factorial klt log Calabi–Yau pair of dimension \(2k\) with Lorentz-power top intersection, the negative squares of primitive normals to elementary divisorial contractions on this model are bounded. The proof gives the bound in terms of two lattice matrices and the boundary coefficients. Consequently the additional bounded-wall hypothesis for the ample-vertex theorem reduces, in this polynomial class, to elementary small birational contractions. This result was derived after reviewing the frozen arithmetic criteria and is a separate claim.

## Statement

Let \((X,\Delta)\) be a normal projective \(\mathbb Q\)-factorial complex klt pair with \(\Delta\geq0\) real and \(K_X+\Delta\equiv0\). Set \(d=2k\ge2\), let \(L\) be the Cartier numerical lattice, and put \(V=L_{\mathbb R}\). Assume on all of \(V\) that
\[
                         x^d=c\,q(x,x)^k
\]
for \(c>0\) and an integral symmetric form \(q\) of signature \((1,\rho-1)\). The ample cone lies in one positive component \(P\). Write \(q(x)=q(x,x)\). Set
\[
 \delta_q(e)=\gcd\{q(e,x):x\in L\},\qquad
 D_q=\exp(L^\#/L),\qquad
 L^\#=\{y\in L_{\mathbb Q}:q(y,L)\subset\mathbb Z\}.
\]
The exponent of the trivial group is one. The integer \(I_X\) below may be taken to be one on a smooth or locally factorial \(X\); an explicit value for any allowed singular \(X\) is given in §1. Its purpose is to ensure \(I_X[E]\in L\) for each integral Weil divisor \(E\).

Let \(f:X\to Y\) be a projective birational contraction onto a normal projective variety, and suppose its contracted curve classes span one real ray. If \(E\) is a prime divisor contracted by \(f\), let \(e\in L\) be the primitive vector in the direction of \([E]\), oriented so \([E]=r e\) for \(r>0\). Put \(b=\operatorname{coeff}_E\Delta\), zero for a prime outside the boundary. Then \(f(E)\) has codimension two, \(q(e)<0\), and the hyperplane annihilating the contracted curves is \(e^\perp\). Moreover
\[
   \frac{-q(e)}{\delta_q(e)}
       \ \le\ \frac{2}{r(1-b)}
       \ \le\ \frac{2I_X}{1-b},\qquad
   -q(e)\ \le\ \frac{2I_X D_q}{1-b}.
   \tag{1}
\]
In particular \(2I_XD_q/(1-b_{\max})\) bounds all these primitive wall squares in absolute value, where \(b_{\max}\) is the largest coefficient of \(\Delta\), or zero for empty support. Norms are for the chosen lattice normalization of \(q\).

If \(E\) is Cartier and \(b=0\), then \(-q(e)/\delta_q(e)\) is either 1 or 2. Thus \(x\mapsto x-2q(x,e)e/q(e)\) preserves \(L\). This is an arithmetic reflection statement. A reflection interchanges the two sides of its own wall, and no automorphism or monodromy realization is asserted.

## 1. A bound for the numerical denominators of integral Weil classes

Fix one integral ample \(h_0\). Form the integral matrix of
\[
 B_{h_0}:L\longrightarrow L^\vee,\qquad
             y\longmapsto (z\mapsto yz h_0^{d-2}).
\]
Polarizing the top-intersection identity twice gives, for every \(h\) with \(q(h)>0\),
\[
 yz h^{d-2}=\frac{c q(h)^{k-1}}{d-1}
 \left(q(y,z)+\frac{d-2}{q(h)}q(h,y)q(h,z)\right).
 \tag{2}
\]
The bracket restricts to \(q\) on \(h^\perp\), makes \(\mathbb Rh\) orthogonal to that space, and multiplies the value on \((h,h)\) by \(d-1\). Thus \(B_{h_0}\) is nonsingular. We may take
\[
                     I_X=\exp(L^\vee/B_{h_0}(L)).
\]
For any integral prime Weil divisor \(E\), its numerical \(\mathbb Q\)-Cartier class satisfies \(B_{h_0}([E])\in L^\vee\). Indeed for \(z\in L\), this pairing is the degree obtained by intersecting the *integral cycle* \(E\) with the Cartier classes \(z,h_0,\ldots,h_0\). The integral cycle intersection gives an integer, even if \(E\) requires a local Cartier multiple. By the definition of the exponent and nonsingularity, \(I_X[E]\in L\). It follows here that \(r=m/I_X\) for an integer \(m\ge1\). This argument controls numerical classes on the fixed variety and uses no globally bounded Cartier index for actual sheaves. Both \(I_X\) and \(D_q\) can be obtained from Smith normal forms, with the absolute determinants as looser bounds.

## 2. Dimension of the exceptional center

Take a very ample Cartier divisor on \(Y\), with pullback \(h\). It is nef and big since \(f\) is birational, and lies in \(P\) since it is a limit of ample classes with \(h^d>0\). The image of \(E\) has codimension at least two. Therefore \(E h^{d-1}=0\) by the projection formula. Polarizing the first derivative gives \(E h^{d-1}=c q(h)^{k-1}q(E,h)\). Hence \(q(E,h)=0\). The numerical class of \(E\) is nonzero because it has positive degree against \(h_0^{d-1}\). By signature \(q(E)<0\). Now (2) gives
\[
                     E^2 h^{d-2}
                  = \frac{c q(h)^{k-1}}{d-1}q(E)<0.
 \tag{3}
\]
On the other hand \(E^2\) is a rational cycle class supported on \(E\) (use a Cartier multiple intersected with the cycle \(E\)). If \(\dim f(E)<d-2\), every \((d-2)\)-cycle supported there pushes to zero. The projection formula would make the left side of (3) zero. Thus \(\dim f(E)=d-2\).

## 3. A transverse surface and its reduced exceptional curves

Choose \(d-2\) general hyperplanes in the very ample system on \(Y\), and let \(S\subset X\) be their pullback complete intersection. For \(d=2\) take \(S=X\). Because the system is basepoint-free and its map is birational, successive general members down to dimension two are integral by Bertini irreducibility. On smooth \(X\) they are smooth by Bertini smoothness in characteristic zero. In the stated singular case they are normal klt by Bertini for a basepoint-free system on a klt variety, applied successively to \((X,0)\). A complex klt surface is locally a finite quotient of a smooth surface, hence \(\mathbb Q\)-factorial. The ambient singular locus has dimension at most \(d-2\); a general section as above meets it in at most finitely many points, by considering the dimensions of the images of its components under \(f\). Thus the adjunction identity \(K_S=(K_X+(d-2)h)|_S\) holds in codimension one and hence as a \(\mathbb Q\)-divisor class. [Kollár–Mori, Lemma 5.17 and Proposition 4.18](https://doi.org/10.1017/CBO9780511662560)

Here is the multiplicity and boundary check. The \(d-2\) hyperplanes cut \(Z=f(E)\) at finitely many general transverse points of its smooth locus. On a dense open of the integral \(E\), both \(E\) and \(X\) are smooth, \(E\to Z\) is smooth of relative dimension one, and no component of \(\Delta\) other than \(E\) passes through the point. Such an open exists by characteristic-zero generic smoothness and finite support of the boundary. Its omitted subsets have dimension at most \(d-2\). Those not dominating \(Z\) are avoided by the chosen intersection points in \(Z\). For each omitted subset which dominates \(Z\), its fibres over these points have dimension at most zero after shrinking the open in \(Z\). Therefore the generic point of *every* curve component above the selected points lies in the good open. There the transverse equations for \(Z\) pull back to independent parameters on \(E\). This proves that the Weil restriction is
\[
                            E|_S=\sum_j C_j
\]
with every prime curve counted once. At their generic points none of the \(C_j\) is contained in the restriction of any other boundary component. Distinct components may meet, and the generic fibre over the function field of \(Z\) may split after base change or have components permuted by monodromy. The proof uses all geometric curve components on the closed slice. The same conclusions for \(d=2\) are immediate with \(C_1=E\).

Equation (3) is the sum of the intersections \(E C_j\). Each \(C_j\) is contracted by \(f\), has nonzero numerical class by ampleness of \(h_0\), and all those classes lie on one positive ray. Consequently each \(E C_j<0\). Choose any one and write \(C=C_j\). Since distinct effective curves on the \(\mathbb Q\)-factorial surface have nonnegative intersections, \(C^2\le E C\). The same sign property and the boundary check give
\[
 (K_S C)=(K_X C)=-\Delta C\ \le\ -b E C.
 \tag{4}
\]

For smooth \(S\), \((K_S+C)C=2p_a(C)-2\ge-2\). For completeness, on the normal klt surface take its minimal resolution \(\pi:\widetilde S\to S\), and write \(K_{\widetilde S}=\pi^*K_S+A\). For each irreducible exceptional \(F\), the negative-definite intersection matrix gives \(F^2\le-1\). If \(F^2=-1\) and \(p_a(F)=0\), the curve would be smooth rational, contrary to minimality. In all cases \(K_{\widetilde S}F=2p_a(F)-2-F^2\ge0\). Thus \(A\) is exceptional and relatively nef, whence \(A\le0\). Indeed a nonzero positive part \(A_+\) would have \(A_+^2<0\) and \(A A_+\le A_+^2\), contrary to relative nefness. Write \(\pi^*C=\widetilde C+B\) with \(B\ge0\) exceptional, using a local effective Cartier multiple of \(C\). The projection formula gives \(C^2\ge\widetilde C^2\) and \(K_S C\ge K_{\widetilde S}\widetilde C\). Smooth adjunction on \(\widetilde C\) proves
\[
                    (K_S+C)C\ge
             (K_{\widetilde S}+\widetilde C)\widetilde C\ge-2 .
\]
Combining with (4) and \(C^2\le E C\) yields the transverse bound
\[
                            0<-E C\le \frac{2}{1-b}.
 \tag{5}
\]
In particular the numerator 2 holds in every dimension, because it comes from adjunction on a surface. The boundary coefficient cannot be omitted uniformly.

## 4. From the curve to the primitive lattice normal

For each \(D\in V\), the slice and polarization (2) give
\[
          \sum_j D C_j=DEh^{d-2}
            = \frac{c q(h)^{k-1}}{d-1}q(E,D).
 \tag{6}
\]
Thus the curve functional \([C]:D\mapsto DC\) and \(D\mapsto q(e,D)\) span the same positive ray of \(V^*\). The equality of their annihilators identifies the wall hyperplane. It uses the classes of actual contracted curves and (6).

The functional \(q(e,-)/\delta_q(e)\) is a primitive element of \(L^\vee=\operatorname{Hom}(L,\mathbb Z)\). Since \([C]\) takes integral values on Cartier classes, \([C]=t\,q(e,-)/\delta_q(e)\) for an integer \(t\ge1\). Therefore
\[
             -E C = r t\,\frac{-q(e)}{\delta_q(e)}.
\]
The ratio on the right after \(rt\) is a positive integer. Also \(e/\delta_q(e)\) belongs to \(L^\#\); its class modulo \(L\) has exact order \(\delta_q(e)\) because \(e\) is primitive in \(L\). Hence \(\delta_q(e)\mid D_q\mid |\det(q|_L)|\). Inequality (5), \(r\ge 1/I_X\) and \(t\ge1\) give (1). If \(E\) is Cartier, \(r\) is a positive integer. With \(b=0\) the positive integer \(-q(e)/\delta_q(e)\) is then at most two. It divides \(2\), which proves the stated integrality of the reflection by direct substitution in its formula.

## 5. Which walls still need a geometric estimate

Let \(x\in\partial\operatorname{Amp}(X)\cap P\). It is nef and big because \(x^d>0\). Choose a full-dimensional rational polyhedral cone \(\Pi\) around its ray, with \(x\) in its interior and nonzero generators big. Such a cone exists by taking a small rational simplex in an affine rational slice of the big cone. Its generators are numerically effective. By Gachet–Lin–Stenger–Wang 4.9, \(\Pi\cap\operatorname{Nef}(X)\) is rational polyhedral. Choose a facet containing \(x\). Because \(x\) lies in the interior of \(\Pi\), the facet cuts the nef cone there. Its relative interior contains a big rational nef point \(u\) in the interior of \(\Pi\). Choose a Cartier multiple of \(u\) and an effective rational klt boundary \(B_0\) with \(K_X+B_0\equiv0\), by rational approximation on the fixed support. The klt basepoint-free theorem applies since \(u-(K_X+B_0)\) is nef and big after scaling \(u\). The semiample, big divisor defines a projective birational contraction on taking its Stein factorization. Its fibres contain a curve because \(u\) is not ample. [Gachet–Lin–Stenger–Wang, Proposition 4.9](https://arxiv.org/html/2406.07307v2) · [Li, Lemma 4.4, application of basepoint-freeness to a big nef class](https://arxiv.org/html/2309.04673v1)

Every contracted curve annihilates \(u\). For each direction \(z\) in the linear span of the facet, the classes \(u\pm\epsilon z\) remain nef for sufficiently small \(\epsilon>0\). Thus every contracted curve annihilates this whole hyperplane. Positivity on an ample class shows all their numerical classes span exactly one positive ray. The contraction is elementary in the sense used in the statement. This proves that every positive-square boundary point lies on the hyperplane of an elementary birational contraction of \(X\). The proof uses no identification of a relative numerical space with an absolute divisor quotient.

If such a contraction contracts a divisor, (1) bounds its primitive normal. If it is small, the annihilator is rational and contains the positive vector \(u\), so its \(q\)-normal is a primitive negative vector of \(L\) up to sign. A fixed bound on just these small-contraction normals would now give the complete bounded wall hypothesis (1) of the reviewed Theorem 6.2. In particular absence of elementary small birational contractions on this model is sufficient. With the reviewed theorem this gives bounded ample-hull vertex volumes and an ordinary domain on the rational nef hull in that subcase. Rational isotropic numerical effectivity remains the additional condition for the actual effective nef cone. No restriction on small contractions elsewhere in a birational class was used.

**Sharpness test.** On \(\mathbb F_n\) with the klt boundary from the reviewed rank-two examples, \(n\ge3\), the morphism given by \(|S+nf|\) contracts the negative section \(E=S\) to the vertex of the cone over the rational normal curve. Its fibre ray is generated by \(C=S\). Here \(q\) is the unimodular intersection form, \(r=t=\delta_q(e)=D_q=I_X=1\) (taking the smooth value of \(I_X\)), \(b=1-2/n\), and \(-E C=n=2/(1-b)\). This tests both the coefficient dependence and the fixed-pair quantifier.

Markman proves a stronger monodromy statement on the integral second cohomology of irreducible holomorphic symplectic manifolds. The argument here applies to the Cartier numerical lattice under the stated intersection identity and the existence of an elementary contraction on the given model. The estimates leave open the primitive squares of small walls, the top-intersection hypothesis for arbitrary pairs, and rational isotropic nonvanishing. [Markman, Theorem 1.1](https://arxiv.org/pdf/0912.4981)

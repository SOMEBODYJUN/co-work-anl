# Fermat suspensions of rational elliptic surfaces over the original line

Informed A023, original Boss2 RUN ultimate-boss2-20261129. Author /root/boss2_ideas_r023. New candidate for different-author review. The absolute computation of Main R027 and the relative computation here concern different numerical spaces.

## 1. The family and the conclusions

Work over \(\mathbf C\). Write \(B=\mathbf P^1\), and let \(\pi:S\to B\) be a smooth rational elliptic surface with a zero section \(O\). Every scheme fibre is reduced and irreducible. Write \(F=\pi^*\mathcal O_B(1)=-K_S\), using additive notation for line bundles. Fix \(r\ge5\) and a section \(\sigma\) of \(\mathcal O_B(r)\) with \(r\) distinct zeros at smooth fibres of \(\pi\). In the projective bundle of one-dimensional quotients put

\[
 W=\{\textstyle\sum_{i=1}^{r-1}u_i^r+\sigma v^r=0\}
 \ \subset\ \mathbf P_B(\mathcal O_B^{\,r-1}\oplus\mathcal O_B(1)),
 \qquad Z=S\times_B W .
\]

Use \(w:W\to B\), \(p:Z\to S\), \(q:Z\to W\), \(f=\pi p=wq\), \(H_W=\mathcal O_W(1)\) and \(H=q^*H_W\). The source pair is \((Z,0)\). It is the Fermat suspension of \((S,\frac1r\sum_i F_i)\) from Main R027. The derivative in a fibre coordinate gives smoothness away from the cone vertices, and the simple coefficient zero gives smoothness at a vertex. At those zeros the elliptic fibration is smooth. At singular elliptic fibres \(W\to B\) is smooth. Thus both \(W\) and \(Z\) are smooth. Adjunction gives \(K_W=w^*\mathcal O_B(-1)\) and \(K_Z=0\). The projections have geometrically integral fibres, including the nodal or cuspidal elliptic fibres and the integral Fermat cones at the coefficient zeros. In particular the four maps \(1_Z,p,q,f\) are connected contractions to normal projective targets over the given \(B\).

**Theorem.** For every such family the actual finite-sum effective, nef and closed movable cones of \(Z/B\) are the same rational quadrant in the true two-dimensional relative Cartier numerical space. Its two open axes, its interior and its vertex give respectively \(S,W\), \(Z\) and \(B\) as the complete list of normal connected contraction targets up to unique isomorphism of the target commuting with the marked map. Every nonextracting birational marking from \(Z\) to a normal projective-over-\(B\) model is itself an isomorphism over \(B\). In particular these assertions hold for every original relative weak log canonical model, including candidates a priori allowed to be divisorial or nonfactorial.

Put \(K=\mathbf C(B)\) and \(E=S_\eta\). The complete group, with the base fixed pointwise, is

\[
 \operatorname{PsAut}(Z/B)=\operatorname{Aut}(Z/B)
 \simeq \bigl(E(K)\rtimes\operatorname{Aut}_K(E,0)\bigr)
 \times \bigl((\mu_r^r/\mu_r)\rtimes\mathfrak S_{r-1}\bigr).
 \tag{1}
\]

The diagonal \(\mu_r\) consists of scalar matrices. The permutations act on the first \(r-1\) coordinates. The group \(E(K)\) is free of rank eight. Both faithful relative numerical images are trivial. The quadrant itself is consequently an **ordinary** effective domain for A and B, including the complete closed-translate/interior condition. The rational-hull versions agree with it. There is one relative weak-model isomorphism type and exactly four connected target types from all these models, with dimensions \(r,2,r-1,1\). Relative A/B also hold on these smooth targets. The unrestricted absolute and relative mission remains open.

## 2. The relative kernel, computed on curves

The integral divisor computation in Main R026 gives \(\operatorname{Pic}(Z)=p^*\operatorname{Pic}(S)\oplus\mathbf ZH\). Its ingredients in this smooth case are generic hypersurface Lefschetz, a single multiplicity-one vertical prime over each base prime, and the absence of primes above codimension two. A function giving a relation with no horizontal divisor is a function on \(S\). On the rational surface write

\[
 \operatorname{Pic}(S)=\mathbf ZO\oplus\Lambda\oplus\mathbf ZF,\quad
 \Lambda=\{O,F\}^{\perp},\qquad
 L=p^*(bO+\lambda+dF)+aH .
 \tag{2}
\]

Here \(O\cdot F=1\), \(F^2=0\), \(\Lambda\) has rank eight, and absolute numerical equivalence is equality of these coordinates. Since every integral curve in a \(\pi\)-fibre is the reduced fibre, the integral numerical class on \(S/B\) is exactly its degree \(b\). For any integral \(f\)-vertical curve \(C\) in \(Z\), its projections lie in one fibre on each side. If \(p(C)\) is a curve, write \(p_*C=e(C)[S_t]\), and set \(e(C)=0\) when \(p(C)\) is a point. Then

\[
 L\cdot C=b\,e(C)+a\,H_W\cdot q_*C.                       \tag{3}
\]

The two nonnegative tests are independent. At a smooth common fibre use the elliptic curve \(S_t\times\{y\}\), and a curve \(\{x\}\times C_W\) cut by hyperplanes on \(W_t\). The first detects \(b\), and the second has strictly positive \(H_W\)-degree and detects \(a\). It follows, integrally and after extending scalars, that

\[
 N^1(Z/B)_{\mathbf Z}=\mathbf Z[p^*O]\oplus\mathbf Z[H],
 \qquad \ker(N^1(Z)\to N^1(Z/B))=p^*(\Lambda_{\mathbf R}\oplus\mathbf RF).
 \tag{4}
\]

On the left \(N^1_{\mathbf Z}\) means the image of the Cartier lattice. The usual quotient by \(f^*N^1(B)\) alone would have dimension ten. Eight additional directions vanish on all the curves in (3).

## 3. Actual cones and the possible failure of sections on a nef ray

In the order \((a,b)\), equation (3) identifies the nef cone with the closed first quadrant \(Q\). \(H_W\) is relatively very ample, and \(\mathcal O_S(O)\) is relatively ample because it has degree one on every integral projective curve fibre, including the singular ones. Pullbacks give actual relatively semiample representatives for the two generating rays. They are also represented by actual effective divisors, using a coordinate hyperplane and the zero section.

Conversely, a nonzero section of an effective line bundle restricts nontrivially to the arithmetic generic fibre. There it is a section of

\[
 L_\eta=\operatorname{pr}_E^*M\otimes\operatorname{pr}_G^*\mathcal O_G(a)
 \quad\text{on }E\times_KG,\qquad G=W_\eta,\quad\deg M=b .
 \tag{5}
\]

The space of sections is the tensor product over \(K\) of the two spaces of sections. It vanishes if either \(a<0\) or \(b<0\). A relatively moving complete system has sections generically as well, after its specified multiple. These tests give the upper inclusions for both cones. Products of the actual generators on the lower side give the whole real cone in the finite-sum sense. Thus

\[
 \operatorname{Eff}(Z/B)=\operatorname{Nef}(Z/B)
 =\operatorname{Mov}(Z/B)=\overline{\operatorname{Mov}}(Z/B)=Q.          \tag{6}
\]

Here \(\operatorname{Mov}\) before closure denotes the cone generated by classes of complete Cartier systems moving in codimension one after a multiple. For the relative *ample* interior one can also work directly with line bundles. If \(a,b>0\), the factor on \(S\) in (2) has positive degree on every fibre, hence is relatively ample. Its exterior product on \(S\times_BW\) with \(H_W^a\) is relatively ample, by the relative Segre embedding after powers, or by fibrewise ampleness. Both axes have nontrivial contracted curves.

There is an exact distinction between a numerical ray and a particular integral line bundle on it. Restriction gives

\[
 \operatorname{Pic}(E)=\operatorname{Pic}(S)/\mathbf ZF,\qquad
 \operatorname{Pic}^0(E)(K)=E(K)\simeq\Lambda .
 \tag{7}
\]

Indeed every generic divisor extends by closure on the smooth surface. A relation after restriction differs from the divisor of a rational function by vertical components, each a whole fibre. All fibres are linearly equivalent, and \(O\) splits the degree map. The rational point on \(E\) identifies its degree-zero line bundles with its elliptic group. In particular there is no nonzero torsion in \(\Lambda\).

For \(b=0\) and \(\lambda\ne0\), every positive power of \(M\) is a nontrivial degree-zero elliptic line bundle, and every positive power of \(L\) has zero sections on the generic fibre, for every \(a\ge0\). If \(b=0,\lambda=0\), then \(L=f^*\mathcal O_B(d)+aH\) is relatively generated for \(a\ge0\). If \(b>0,a=0\), \(L\) is pulled back from a relatively ample bundle on \(S\). Together with the ample interior this describes semiampleness for every integral relatively nef representative. In particular (6) uses no general numerical semiampleness assertion.

## 4. No nonextracting birational marking can change this model over \(B\)

Let \(\phi:Z\dashrightarrow Y/B\) be a birational map to any normal projective-over-\(B\) variety, extracting no divisors. Let \(\alpha:R\to Z,\ \beta:R\to Y\) resolve it, and take a relatively very ample Cartier divisor \(A\) on \(Y\). The actual integral Weil divisor

\[
 D=\alpha_*\beta^*A
\]

is Cartier on the smooth \(Z\). Write \(g:Y\to B\). In the common rational function field there is a degree-by-degree identity of graded \(\mathcal O_B\)-algebras

\[
 \bigoplus_{m\ge0} f_*\mathcal O_Z(mD)
 =\bigoplus_{m\ge0} g_*\mathcal O_Y(mA).                              \tag{8}
\]

For every open \(U\subset B\), a rational section on \(Y_U\) has effective divisor plus \(mA\). Its pullback to \(R_U\) is effective and its pushforward has exactly the required inequality on \(Z_U\). Conversely each prime of \(Y_U\) defines a prime on \(Z_U\) by nonextraction, with the same coefficient in \(D\) and \(A\) and the same valuation on functions. Normality gives the converse section inequality. The zero section is included and multiplication is multiplication of functions. Choosing \(D\) by the actual pull-push also accounts for primes on \(Z\) contracted by \(\phi\).

At the generic point of \(B\), (8) identifies sections of \(mD_\eta\) with those of \(mA_\eta\). The latter grow with degree \(r-1=\dim Y_\eta\) and strictly positive leading coefficient. Formula (5) shows that \(a,b\ge0\). On the \(a=0\) axis the sections grow at most linearly. On the \(b=0\) axis the elliptic factor has at most one section and the other factor grows at most as \(m^{r-2}\). This also covers the vertex and ineffective twists. Both axes therefore fail the genuine generic bigness test. As an intersection check, the generic top self-intersection of a nef class is

\[
 (aH+b\,\operatorname{pr}_E^*[O_\eta])^{r-1}
   =r(r-1)a^{r-2}b .                                                    \tag{9}
\]

Consequently \(a,b>0\), and the line bundle \(\mathcal O_Z(D)\) itself is relatively ample by §3. Taking relative Proj of (8) recovers both \(Z\) and \(Y\). The identifications are induced by the same rational sections, hence coincide with \(\phi\) on a dense open. This proves that the original marking extends to an isomorphism over \(B\). No factoriality, discrepancy equality or chamber assumption on \(Y\) entered the proof. It applies in particular to every nonextracting relative weak model in Li's sense and to every pseudo-automorphism.

## 5. Every connected target, including maps of fibre type

Let \(h:Z\to T/B\) be any projective surjective contraction with \(T\) normal projective over \(B\) and \(h_*\mathcal O_Z=\mathcal O_T\). Such targets from a weak model reduce to this case by §4. Choose a relatively ample \(A_T\) and use (3) for \(h^*A_T\). A curve is contracted by \(h\) precisely when it is \(f\)-vertical and of degree zero against this divisor.

| Relative coordinates of \(h^*A_T\) | Map with exactly these contracted curves | Relative dimension of target over \(B\) |
| --- | --- | ---: |
| \(a>0,\ b>0\) | \(1_Z:Z\to Z\) | \(r-1\) |
| \(a=0,\ b>0\) | \(p:Z\to S\) | 1 |
| \(a>0,\ b=0\) | \(q:Z\to W\) | \(r-2\) |
| \(a=b=0\) | \(f:Z\to B\) | 0 |

The axis identifications hold at singular as well as smooth fibres, by (3). Two connected contractions of a projective source to normal targets over \(B\) with the same contracted curves factor through one another. Indeed, a positive-dimensional image of a connected projective fibre contains a curve dominated by a curve of that fibre, by taking a dominating component and projective slices. Hence each map is constant on the fibres of the other. The reduced image of their product over \(B\) is proper and quasi-finite over each target. The generic degree is one, since in characteristic zero a finite extension of degree greater than one has more than one geometric point on a dense open; equivalently use connectedness and the Stein property. Finite birationality and normality give both isomorphisms. Thus the table classifies the marked maps up to unique target isomorphism over the *original* base.

For completeness the targets themselves have the relative cone assertions. On \(S/B\) the effective, movable and nef cones are the degree ray. Pullback along \(q\) embeds \(N^1(W/B)\) into \(N^1(Z/B)\), since curves can be lifted, here even using the elliptic zero section. Its image is contained in the \(H\)-axis by the elliptic curve test, and \(H_W\) fills that axis. A hyperplane on \(W\) generates all three cones. Both relative spaces have rank one. A nonextracting birational map from either \(S\) or \(W\) has (8) with that source; the generic bigness of the target polarisation forces positive relative class, hence relative ampleness. For \(W\), any line bundle of positive relative class is relatively ample by numerical invariance of ampleness on projective fibres. For \(S\) use positive degree. The same relative Proj proves that each marking is an isomorphism, and its only connected contractions up to target isomorphism are the identity and the map to \(B\). The faithful numerical groups on both rays are trivial by lattice primitivity. For \(B/B\) the numerical space is zero. All these targets are smooth and have \(K\equiv_B0\).

## 6. The actual group over the prescribed base

By §4 the full pseudo-automorphism group consists of regular maps. If \(g\in\operatorname{Aut}(Z/B)\), the connected contractions \(p g,q g\) have targets of dimensions \(2,r-1\). These dimensions differ for \(r\ge5\), and the table forces respective isomorphisms \(\alpha:S\to S/B,\ \beta:W\to W/B\) such that \(pg=\alpha p,\ qg=\beta q\). The fibre product property gives \(g=\alpha\times_B\beta\). Conversely every such pair gives an automorphism. This excludes extra mixed or fibre-dependent maps without using a generic product splitting theorem.

Restriction to \(E\) identifies \(\operatorname{Aut}(S/B)=E(K)\rtimes\operatorname{Aut}_K(E,0)\). Surjectivity follows because a \(K\)-automorphism gives a birational surface map over \(B\) between smooth relatively minimal models with relatively nef canonical class. Such a map is an isomorphism in codimension one, hence an isomorphism on the smooth surfaces. Injectivity is separatedness and equality on a dense open. Equation (7) identifies the translation lattice. For nonconstant \(j\), in particular for the general twelve-nodal-fibre example, the origin-fixing factor is \(\{1,-1\}\). The group formula retains the actual factor for special \(j\). [Totaro, Lemma 6.2 and proof of Theorem 8.2](https://arxiv.org/pdf/0808.0695)

To compute \(\operatorname{Aut}(W/B)\), choose a rational frame of \(\mathcal O_B(1)\). The arithmetic generic fibre is a smooth degree-\(r\) hypersurface \(G=\{\sum c_i x_i^r=0\}\), \(c=(1,\ldots,1,s)\). At each simple zero of \(\sigma\) the valuation of \(s\) is \(1\bmod r\), so \([s]\ne1\) in \(K^*/K^{*r}\). Grothendieck–Lefschetz gives \(\operatorname{Pic}(G)=\mathbf Z\mathcal O_G(1)\) since \(\dim G=r-2\ge3\). The ample generator is fixed. All its sections come from the ambient linear forms by the hypersurface sequence. Every \(K\)-automorphism therefore comes from a matrix in \(\mathrm{PGL}_r(K)\) carrying the polynomial to a scalar multiple. [Grothendieck, SGA 2, XII, Corollaire 3.7, p.121](https://arxiv.org/pdf/math/0511279)

The determinant of the Hessian of this polynomial is a nonzero scalar times \(\prod x_i^{r-2}\). Its reduced zero set is the union of the \(r\) coordinate hyperplanes, which every such projective transformation permutes. Thus its matrix is monomial. Writing its scalings \(d_i\), permutation \(\tau\) and equation multiplier \(k\) in compatible order yields \(c_{\tau(i)}d_i^r=k c_i\). At least one of the first \(r-1\) indices maps to another such index, hence \([k]=1\). The distinct class \([s]\) forces \(\tau(r)=r\). All \(d_i^r\) are then equal, so after dividing by one diagonal factor each is in \(\mu_r\). Every indicated constant diagonal matrix and permutation of the equal trivial summands extends over all of \(B\) on the given bundle, preserving the equation and all its special fibres. Restriction is injective. This proves the second group factor in (1), with no extension of \(K\).

Every over-\(B\) factor automorphism of \(S\) preserves the fibre degree, and every indicated factor automorphism of \(W\) preserves \(H_W\). Equations (3)–(4) make the full numerical representations trivial. In particular all eight Mordell–Weil translation directions are present geometrically, while the domain on the actual relative numerical space is simply \(Q\). This conclusion also follows from the unpermuted primitive rays, and uses the complete group.

## 7. Scope and next test

This proof works at every real point of the effective cones for the stipulated irreducible-fibre family. It classifies the nonextracting markings even with no canonical-pair hypothesis on a candidate target. The classification is over \(B=\mathbf P^1\). Absolute weak-model cones for the same source require the separate absolute arguments, as on a section wall the horizontal curves become visible. The general conjecture and the literal full-Cartier pseudo-action for unrelated nonfactorial models remain open in the project's scope. The intrinsic Weil formulation of I002 agrees with Cartier for every model in this relative list.

A concrete next relative test is a rational elliptic surface with one fibre of type \(I_2\), keeping every coefficient zero at a different smooth fibre. The two component tests at that fibre refine \(b\) into two degrees with sum \(b\). Determine which partial contractions of the two elliptic components survive after the product with \(W\), and whether any projective nonextracting weak marking can then change the model over \(B\). The generic-fibre top-degree test alone cannot exclude classes on a special-fibre component wall.

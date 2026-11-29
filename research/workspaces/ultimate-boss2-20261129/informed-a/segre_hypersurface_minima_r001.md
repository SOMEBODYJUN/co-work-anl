# A non-nef anticanonical example with two different minimum ample degrees

Boss2, informed-a, round 001. Candidate for independent review. All varieties here are complex and projective. For integers \(k\ge r\ge5\) set
\[
              d=r+1,\qquad c=k+1-r,\qquad n=k+r-1 .
\]
We construct a fixed, smooth rationally connected \(n\)-fold \(X_-\) with an effective rational klt boundary \(\Delta_-\) and \(K_{X_-}+\Delta_-\sim_{\mathbb Q}0\). Its rank-two nonbig anticanonical movable ray is non-nef on \(X_-\), and \(0<\kappa(-K_{X_-})=k\le n-4\). Its two marked SQMs \(X_-,X_+\) are factorial, have the same full divisorial section data and have
\[
 \mu(X_-)=d\,2^{r-1}\binom n{r-1},\qquad
 \mu(X_+)=d\,2^k\binom nk,\qquad
 \mu(X_+)/\mu(X_-)=2^{k+1-r}.                                    \tag{1}
\]
Here the minimum ranges over **all** integral ample Cartier divisors on the individual variety. The one additional normal weak birational target \(T\) has \(\mu(T)=d\binom nk\). We prove the count as well as the minima below. In particular the fixed-source uniform bound is attained. The unbounded ratio concerns different choices of \(k,r\), hence different fixed sources and, along \(r\) fixed and \(k\to\infty\), different dimensions.

## The two projective models

In projective coordinates \([z:M]\), with \(M\) a \((k+1)\)-by-\(r\) matrix, let \(T_0\) be the projective cone \({\rm rank}\,M\le1\) with vertex \(v=[1:0]\). Away from \(v\) write \(M=xy^t\), determining \([x]\in\mathbb P^k\) and \([y]\in\mathbb P^{r-1}\). Remembering \(x\) or \(y\) gives the two smooth incidence models \(Y_+\), \(Y_-\) over \(T_0\). For \((b,l)=(k,r)\) or \((r-1,k+1)\), respectively, they are the projective bundles of one-dimensional quotients
\[
        Y_b=\mathbb P_{\mathbb P^b}
               \big(\mathcal O\oplus\mathcal O(1)^{\oplus l}\big).
\]
Their tautological class \(\xi\) is the pulled-back hyperplane class on \(T_0\). The quotient to the trivial summand is the section \(S_b=\mathbb P^b\) contracted to \(v\). Write \(H_+,H_-\) for the base hyperplanes on the two sides. Their strict transforms satisfy \(\xi=H_++H_-\): a matrix-entry section of \(\xi\) factors as the chosen \(x_i y_j\) on the common open set. The sections have codimension at least two, so the equality holds in the class groups.

Choose a general homogeneous degree-\(d\) polynomial \(P(z,M)\) through \(v\), and denote its two inverse-image hypersurfaces by \(X_+,X_-\). The linear part at \(v\) of \(P(1,M)\) is a general form \(L(M)\), so the bilinear matrix \(L(x,y)\) has rank \(r\). Both hypersurfaces contain their entire section. Off that section Bertini applies because the system is basepoint-free there.

On \(Y_-\) near the section use \(y\) as base coordinate, \(z=1\), and the \(k+1\) transverse coordinates given by a vector \(u\) with \(M=uy^t\) in a local trivialization. The derivative in \(u\) is \(L(\,\cdot\,,y)\ne0\). Hence \(X_-\) is smooth. On \(Y_+\) the analogous normal derivatives all vanish precisely on \(\mathbb P(\ker L^t)=\mathbb P^{k-r}\) in its section, using \(x\) as base coordinate and right-hand normal coordinates \(v_1,\ldots,v_r\). At such a point the \(r\) independent linear functions \(\ell_j(x)\) occurring in \(L(x,v)=\sum\ell_j(x)v_j\) are part of a regular coordinate system. The local equation is \(\sum v_j(\ell_j+O(v))=0\), and replacing the \(\ell_j\) by those parentheses is an analytic coordinate change. Thus transversally \(X_+\) has an ordinary quadratic singularity of dimension \(2r-1\). Blowing up its origin resolves it with exceptional a smooth quadric and discrepancy \(2r-3\) by hypersurface adjunction. Taking the product with the smooth stratum shows these points are klt. The hypersurface is normal once integrality is established, by its hypersurface depth and smoothness in codimension one.

Here are details ensuring that the Picard calculation below has no missing vertical prime. For fixed \(y\), evaluations of the global polynomials span **all** degree-\(d\) homogeneous equations on its \(\mathbb P^{k+1}\) fibre which vanish at the section point. Indeed choose \(j\) with \(y_j\ne0\) and use \(M_{ij}\) to obtain every fibre coordinate \(u_i\) up to a scalar. In the projective space of arbitrary degree-\(d\) forms in \(k+2\) variables, let \(N_j=\binom{k+1+j}{k+1}\). The locus of products of degrees \(a,d-a\) has codimension at least \(N_d-N_a-N_{d-a}+1\). The sum \(N_a+N_{d-a}\) is largest at \(a=1,d-1\) by convexity. Intersecting with the hyperplane of forms through the section loses at most one in this codimension. Thus the locus of nonintegral hypersurfaces there has codimension at least
\[
               N_d-N_{d-1}-N_1=\binom{k+d}{k}-(k+2)>r-1 .
\]
The zero equation in the affine parameter vector space has still larger codimension. Since the evaluation is surjective and the parameter base \(\mathbb P^{r-1}\) has dimension \(r-1\), the incidence of bad evaluations cannot dominate the parameter space of global equations. Equivalently projectivize the equation space with its zero-evaluation locus included, and use the dimension-of-fibres bound. A general choice therefore gives geometrically integral reduced hypersurfaces of dimension \(k\) on every closed fibre of \(X_-\to\mathbb P^{r-1}\); the bad locus is closed and the same assertion holds at geometric generic points of divisors on the base. Generic smoothness gives a smooth general fibre. Constant fibre dimension rules out vertical components of the total hypersurface and the generic fibre is integral, hence \(X_-\) is integral. Its dense complement of \(S_-\) is identified with that of \(S_+\) in \(X_+\), and \(S_+\) has codimension \(r-1>1\) in that hypersurface. There is no additional component or embedded component, so \(X_+\) is integral and normal as above. The general fibre on the plus side is a smooth degree-\(d\) hypersurface of \(\mathbb P^r\). For example the analogous evaluation map is surjective onto forms through the section point for any fixed \(x\), and a general such form is smooth and integral. This also gives connected generic fibres on that side.

Take \(T\) to be the **normalization** of the common reduced image in \(T_0\). The proper birational maps \(g_\pm:X_\pm\to T\) lift to the normalization and are isomorphisms off the image of the sections. The image of each connected section in the finite preimage of \(v\) is a single point, and surjectivity shows it is the entire preimage. Thus both contractions are small and have connected fibres. The pullback \(L_T\) of the hyperplane on the image is ample Cartier on \(T\) and \(g_\pm^*L_T=\xi\).

## Integral classes, the given boundary, and the anticanonical ray

The geometric and arithmetic generic fibres of \(X_-\to\mathbb P^{r-1}\) have Picard group generated by their hyperplane: apply the complete-intersection Picard theorem over the function field directly, since the generic fibre is a hypersurface of dimension \(k\ge5\). If a divisor of \(X_-\) is trivial after restriction to this generic fibre, subtract the principal divisor of its trivializing rational function in the common function field. Its residual divisor is vertical. Equidimensionality prohibits a prime divisor lying over a base locus of codimension two or greater. Over a base prime the unique dominating prime is the whole pullback with coefficient one, by the geometrically integral reduced generic fibre over that prime (the family is flat as a relative hypersurface with constant Hilbert polynomial). All such vertical classes thus come from the base. There is a base section, so base pullback is injective. The class \(\xi\) restricts to the hyperplane and the section detects \(H_-\), so
\[
         {\rm Cl}(X_-)={\rm Pic}(X_-)=\mathbb Z\xi\oplus\mathbb ZH_- .
\]
These two generators are numerically independent by curves on the section and the general fibre. Normal smallness identifies the integral class groups of \(X_\pm\) by the identical prime divisors and principal functions. On \(X_+\) both \(\xi,H_+=\xi-H_-\) are Cartier and generate the group, whence \(X_+\) is factorial as well. In particular there is no varying Cartier index in (1). [Grothendieck, SGA 2, Exposé XII, Corollaire 3.7](https://arxiv.org/pdf/math/0511279v1)

For the quotient projective bundle the relative Euler sequence gives
\[
           -K_{Y_b}=(l+1)\xi+(b+1-l)H_b .
\]
Adjunction for \(X_b\in|d\xi|\) then gives
\[
              -K_{X_+}=cH_+,\qquad
              -K_{X_-}=c(\xi-H_-).
\]
Here and below displayed equalities of divisor classes in these lattices mean linear equivalence. In particular the anticanonical class is negative on every line in \(S_-\). On \(X_+\) it induces the morphism to \(\mathbb P^k\) with connected fibres after Stein factorization (normal base, geometrically integral generic fibre). Thus the actual Iitaka dimension on both models is \(k\), strictly less than \(n\). Choose a rational effective boundary \(\Delta_+=(c/m)B\) for a general \(B\in|mH_+|\), \(m>c\). The system is basepoint-free; Bertini on a fixed log resolution of the klt \(X_+\) gives klt for this coefficient. Take its strict transform \(\Delta_-\). Both adjoints are \(\mathbb Q\)-linearly trivial; in compatible canonical-divisor choices the same rational function gives the trivializing multiple on the two small models and on \(T\) for \(\Delta_T=(g_+)_*\Delta_+\). Thus the three models are crepant with the given boundary, including the normal target \(T\).

The generic \(X_-\)-fibre over \(\mathbb P^{r-1}\) is smooth Fano, since its canonical divisor has negative degree \(d-k-2=-c\) on the hyperplane generator. Smooth complex Fano varieties are rationally connected, so the total \(X_-\) is rationally connected by Graber–Harris–Starr, Corollary 1.3. It is smooth; every connected finite quasi-étale cover is étale by purity. In this construction its étale fundamental group also vanishes directly: the smooth geometric generic hypersurface of dimension \(k\) in projective space has trivial étale fundamental group by Lefschetz. The restriction of a finite étale cover to the generic fibre therefore comes from a finite étale algebra of the base function field (the fibre has the rational section point). The entire section is \(\mathbb P^{r-1}\), whose pullback cover is trivial, so this algebra splits over the base function field. A connected finite étale cover of integral smooth \(X_-\) is integral; its generic function algebra over \(X_-\) cannot be such a split product of degree greater than one. Hence no finite cover contributes a positive-dimensional MRC base. These facts place the example in the higher-dimensional, zero maximal MRC-base part of the anticanonical endpoint test. [Campana, Connexité rationnelle des variétés de Fano](https://www.numdam.org/item/ASENS_1992_4_25_5_539_0/) · [Graber–Harris–Starr, Corollary 1.3](https://www.math.stonybrook.edu/~jstarr/papers/kmmjams.pdf) · [SGA 2, Exposé XII, fundamental-group Lefschetz theorem](https://arxiv.org/pdf/math/0511279v1)

## All the cones and all the targets for this fixed source

On \(X_b\), \(\xi,H_b\) are nef and independent. Curves on the contracted section give the supporting ray of \(\xi\). Curves in a general fibre over \(\mathbb P^b\) give the supporting ray of \(H_b\). Thus
\[
        {\rm Nef}(X_b)=\langle H_b,\xi\rangle_{\ge0}.
\]
Every effective divisor on one model transforms to an effective divisor on the other. Write its class \(aH_++bH_-\). On a general minus-fibre the restriction has hyperplane degree \(a\) times that of a test curve cut by hyperplanes; on the plus-fibre it has degree \(b\) times that of the test curve. Positivity on a general such curve gives \(a,b\ge0\). Both base hyperplanes have complete linear systems without fixed primes on both models (transformed systems have identical prime inequalities). Consequently on either marked model
\[
       {\rm Eff}=\overline{\rm Eff}=
       {\rm Mov}_{\rm lin}=\overline{\rm Mov}
         =\langle H_+,H_-\rangle_{\ge0}
         ={\rm Nef}(X_-)\cup{\rm Nef}(X_+).
\]
The union meets along \(\mathbb R_{\ge0}\xi\). The two outer rays are nonbig. Indeed on their semiample models they have Iitaka dimension less than \(n\), and on small models sections identify degree by degree. Every pseudo-automorphism of either source permutes the two primitive generators of the effective cone and preserves \(-K=cH_+\). Thus each generator is fixed and the faithful numerical group is trivial, for the full pseudo-automorphism group and for each subgroup preserving the boundary or its support. The whole effective nef and movable cones are therefore ordinary domains for their respective actual groups, and equal their rational-hull versions. All these statements concern \(S\) a point.

For completeness, let \(u:X_-\dashrightarrow V\) be any birational contraction extracting no prime, to \(V\) normal projective. On a resolution \(p:W\to X_-\), \(q:W\to V\), take an ample integral Cartier \(A\) on \(V\) and the actual divisor \(D=p_*q^*A\). Its divisible section algebra is that of \(A\). Indeed \({\rm div}(s)+mA\ge0\) pulls back and pushes forward to \({\rm div}(s)+mD\ge0\). Conversely the latter inequalities include those for every prime of \(V\), since the map extracts no prime and its valuations there have the coefficient of \(A\). The argument uses the same rational function \(s\) and the same actual pullback divisor. Moreover \(D\) is big and movable after a multiple: target hyperplanes can miss the generic point of the centre of each source prime. Hence its class lies in the open sector between the outer rays. In the interior of either displayed nef cone the transported actual \(D\) is ample on that model. Its section algebra recovers that model by Proj and therefore recovers precisely the marking from \(X_-\). On the common ray \(D\) is linearly equivalent to a positive integral multiple of \(\xi\), by the explicit class group and absence of a numerically trivial part. Its Proj is \(T\), since \(\xi=g_\pm^*L_T\) and \(g_{\pm *}\mathcal O=\mathcal O_T\). This proves that every such target is one of \(X_-,T,X_+\) up to commuting isomorphism. Each target actually occurs and is a crepant weak model. The common target is non-\(\mathbb Q\)-factorial. Otherwise \(g_{-*}H_-\) would be \(\mathbb Q\)-Cartier and its pullback would equal the strict transform \(H_-\) by smallness, contrary to its positive degree on a contracted line. The two other models have different \(\mu\) by (1), hence are nonisomorphic. All original boundary labels descend because the commuting isomorphism of models gives the prescribed pushforward of each prime.

The connected-fibre contraction targets **from a fixed** \(X_b\) are just the point, \(X_b\), \(T\), and \(\mathbb P^b\). Indeed pull back an ample target line bundle. A zero numerical class gives a point by testing curves; an ample class gives an isomorphism by connectedness, finiteness and normality. On the two boundary rays there is only the explicit semiample contraction, up to commuting isomorphism, by the integral class group and Proj. This distinguishes target finiteness from the all-model count. [Li, Conjecture 1.1, §§2.2 and 3.1, version 1](https://arxiv.org/html/2309.04673v1)

## Computing the minima

For either model, every ample integral Cartier divisor has the form \(\alpha\xi+\beta H_b\) with positive integers \(\alpha,\beta\). The sum \(\xi+H_b\) is ample by the interior of the computed nef cone. Increasing either coefficient cannot decrease the top self-intersection because all mixed nef degrees are nonnegative. Therefore the minimum is attained at this sum. Write \(\pi:Y_b\to\mathbb P^b\), \(n+1=l+b\). The quotient projective bundle formula gives
\[
       \pi_*(\xi^{l+i})=\binom{l+i-1}{i}\,H_b^i\quad(i\ge0).
\]
Indeed the Segre generating function for the quotient convention is \((1-H_b t)^{-l}\), from the \(l\) summands \(\mathcal O(1)\) and one trivial summand. Intersecting \(X_b\) of class \(d\xi\) in its ambient bundle gives
\[
 \begin{split}
       (\xi+H_b)^n|_{X_b}
         &=d\sum_{j=0}^b \binom nj\binom{n-j}{b-j}\\
         &= d\,2^b\binom nb.
 \end{split}
\]
Similarly \(\xi^n|_{X_b}=d\binom nb\). An ample integral Cartier divisor on \(T\) pulls back to a positive integral multiple of \(\xi\), as it vanishes on the contracted lines and \(\xi\) is primitive. The primitive multiple occurs for \(L_T\). These are (1) and the stated minimum on \(T\). Since \(k\ge r\) and the two binomial coefficients agree, the maximum of the three true minima for the fixed pair is the plus-side value in (1).

There is an independent section count. For \(m\ge d\) and \(e=0,1\), the exact sequence of the hypersurface and the projective-bundle symmetric-power formula give
\[
 h^0(X_b,m(\xi+eH_b))
   =\sum_{j=m-d+1}^{m}
         \binom{l+j-1}{j}\binom{b+em+j}{b}.
\]
Indeed the ambient degree-\(m\) terms with \(j\le m-d\) cancel against the sequence's degree-\((m-d)\) terms, with the same base twist \(emH_b\). The higher cohomology needed for exactness vanishes since only nonnegative line bundles on \(\mathbb P^b\) occur. The leading coefficient times \(n!\) is \(d(1+e)^b\binom nb\), as obtained from intersections. The attached exact-integer script also extracts it by \(n\)-th finite differences in four sample dimensions; the symbolic proof above is valid for the entire family. [Reproducible arithmetic](check_segre_hilbert_r001.py)

For each small map in this example every actual divisorial section space in the integral class lattice identifies across models inside the same function field. Compatible choices of lattice representatives identify the whole multigraded divisorial section algebra, including its multiplication. Even with Cartier index one this identification does not preserve the **minimum on the ample chamber**. It does preserve the sections of any fixed transform. These different minima give a direct within-class obstruction to a proposed equality, and give arbitrarily large ratios as the input pair and dimension vary. Fixed-source boundedness is proved here directly by the three-target classification.

## Evaluating the general-fibre test at a genuine base locus

On the smooth model \(X_-\), the \(k+1\) entries \(u_i\) give the complete system of the class \(H_+=\xi-H_-\), with the base coordinates interpreted in local trivializations. Completeness follows because on \(X_+\) every section is pulled back from \(\mathbb P^k\), and smallness identifies the section spaces. Its base ideal is the ideal of the smooth section \(S_-\): in the chart \(z=1\) the \(u_i\) generate it scheme-theoretically, including in the hypersurface quotient. Blowing up this section, \(p:W\to X_-\), therefore resolves the system and
\[
               p^*H_+=f^*\mathcal O_{\mathbb P^k}(1)+E
\]
with \(E\) the single exceptional divisor. The general \(f\)-fibre \(F\) is the blow-up at the section point of the smooth degree-\(d\) plus-side fibre \(F_+\subset\mathbb P^r\). For fixed general \([x]\), away from that point both fibres have coordinates \([z:v]\) with \(M=xv^t\); the graph of the rational projection \([z:v]\dashrightarrow[v]\) introduces the projectivized ideal of that point. This is its blow-up, since on \(F_+\) the \(v_j\) generate the point ideal and \(F_+\) is smooth there by \(L(x,\cdot)\ne0\). Equivalently the exceptional incidence on the global graph is \(L(x,y)=0\), giving precisely \(\mathbb P^{r-2}\) on this fibre. The graph description holds scheme-theoretically: the projectivized exceptional directions are the projectivized tangent directions at the smooth point, and the strict transform in the blow-up of \(\mathbb P^r\) is the blow-up of this smooth hypersurface at that point. In the \(u_i=t x_i\) blow-up charts the strict-transform equation is \(P(z,txy^t)/t=0\), which gives the same graph and its tangent equation at \(t=0,z=1\).

Consequently \(G=E|_F=\mathbb P^{r-2}\) has normal bundle \(\mathcal O_{\mathbb P^{r-2}}(-1)\). For every ample \(J\) on \(F\), writing \(J|_G=\mathcal O(h)\), the one-entry matrix is \(G^2J^{r-3}=-h^{r-3}<0\). For a Cartier multiple of the anticanonical system the fixed divisor scales by the same multiple, since the sections are all homogeneous polynomials of that degree in the \(u_i\). Thus (1) of the general-fibre test holds with a genuine horizontal fixed prime on an unbounded-dimensional rationally connected family where the original \(d=[-K]\) is non-nef, even though \(\kappa(-K)\le n-4\). This supplies a positive geometric test of that distinct argument as well as the obstruction to preserving polarization minima. [General-fibre intersection test](iitaka_fibre_matrix_r001.md)

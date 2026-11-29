# Albanese descent of the translation pairing on the actual relative effective movable cone

Independent dispatch 004, 29 November 2026. Candidate for separate-author mathematical verification. All references to the earlier Stein argument are to the immutable manuscript stein_domains_003.md, SHA-256 623ff9c8e7ad8bed88a22931f7be9b77d27ffd7b6c2846ad1211bf5380c11951. The theorem below is an implication. No initial cone conjecture in any dimension is assumed to be established.

## 1. The theorem and its input

Let \(X\to T\to S\) be the Stein factorization of a projective surjection of normal complex quasi-projective varieties, the second morphism finite. Suppose that \(X\) is \(\mathbb Q\)-factorial, \(\Delta\) is an effective real boundary, \((X,\Delta)\) is klt and \(K_X+\Delta\equiv_S0\). Use \(V=N^1(X/S)_{\mathbb R}\) with all contracted curves, \(C=\overline{\operatorname{Mov}}(X/S)\cap\operatorname{Eff}(X/S)\), and finite real positive sums in Eff. Write \(W_v\) for the rational span of primes vertical over \(T\), extended to \(\mathbb R\) as needed. Set \(U=\operatorname{lin}(\overline{\operatorname{Mov}})\), \(L=C\cap(-C)\), \(V'=V/L\), \(U'=U/L\), \(Y=V/U\), \(p:V'\to Y\), \(C'=C/L\). Distinguish the varieties \(X,T,S\) from these rational vector spaces.

**Theorem.** For any two commensurable subgroups of the faithful numerical images of the actual pair pseudo-automorphisms in the preceding Stein comparison, an ordinary rational polyhedral domain on \(C\) for the first group implies one for the second. In particular an ordinary connected-base domain descends to the full group over the original base \(S\), for every \(\dim U'\). This also compares coefficient and support preservation. Coverage is on every real point of the original effective cone, and every nonidentity numerical translate of the closed domain misses its interior. The starting domain is the geometric hypothesis.

The two bases have exactly the same contracted curves and the same cones. Stein functoriality gives a finite index between the actual groups and between their numerical images. These identifications and the version for commensurable subgroups are proved in the earlier Stein manuscript §§2–3. The remainder of its §§2–4, 7 gives these inputs from the old ordinary domain:

1. \(U,L\) are rational, \(L=U\cap W_v\), and any rational class in \(U\) is geometrically numerically trivial on the generic fiber. The action on \(L\) is finite, and the kernel on \(V'\) is finite. The closure of \(p C'\) is pointed.
2. Let \(G'\) be the image of the second group on \(V'\). With \(K_0=\ker(G'\to\mathrm{GL}(Y))\), the subgroup \(M\) of \(K_0\) fixing \(U'\) pointwise is a finite-index translation lattice. Under a rational splitting \(V'=Y\oplus U'\), \(n\in M\) acts by \((y,u)\mapsto(y,u+A(y)n)\). The pencil \(A\) is rational. It is an isomorphism \(M_{\mathbb R}\to U'\) for every \(y\in O=\operatorname{int}(pC')\).
3. There is a rational polyhedral \(Q\subset C'\) covering \(C'\) under \(G'\), lying over one ordinary chamber on the pointed projection. Every non-kernel translate of a full-dimensional cone inside this chamber misses its interior. The finite closed construction of \(Q\) covers the parabolic boundary as well.

We establish the following previously unpaid equation. There are a rational isomorphism \(J:U'\to M_{\mathbb R}^*\) and a single rational linear \(b:Y\to U'\) such that for **every** \((y,u)\in C'\),
\[
        JA(y)\text{ is symmetric positive semidefinite},\qquad
        J(u-b(y))\in\operatorname{im}(JA(y)).                    \tag{1}
\]
The proof includes the zero orbit dimension. If \(U'=0\), (1) is empty and the pointed result already applies. We treat the other cases below.

## 2. A relative trace lemma on every contracted curve

**Lemma 1.** Let \(a:W\to X\) be a projective dominant generically finite morphism of normal varieties over \(T\), with \(X\) \(\mathbb Q\)-factorial. If \(D\) is a \(\mathbb Q\)-Cartier divisor on \(W\) numerically trivial over \(T\), then \(a_*D\) is numerically trivial over \(T\). Consequently a projective correspondence \(X\xleftarrow{a}W\xrightarrow{c}X\) with both arrows generically finite carries every \(T\)-numerically trivial \(\mathbb Q\)-Cartier class to a \(T\)-numerically trivial class by \(a_*c^*\).

Take a Galois closure \(F'/\mathbb C(X)\) of \(\mathbb C(W)/\mathbb C(X)\), group \(G\). Take the normalization \(X'\) of \(X\) in \(F'\), then the normalized graph of all the conjugate rational maps \(X'\dashrightarrow W\) in \(X'\times_X\prod_G W\). It is normal, projective over \(X\), has field \(F'\), has a regular \(G\)-action permuting these maps, and there are morphisms \(b_g:W'\to W\) with common composite \(a':W'\to X\). Set
\[
 B=\sum_{g\in G} b_g^*D,\qquad D_X=|G|^{-1}a'_*B.
\]
The \(\mathbb Q\)-Cartier divisor \(B\) is \(G\)-invariant and numerically trivial over \(T\). The divisor \(D_X\) is \(\mathbb Q\)-Cartier and equals \([F':\mathbb C(W)]a_*D\), by the projection formula for the dominant \(b_g\). At a prime divisor of \(X\), the finite normalization \(X'\to X\) has transitively conjugate primes, common coefficient \(c_0\) in the transform of \(B\), common ramification index \(e\) and residue degree \(f_0\). If there are \(r\) such primes, \(r e f_0=|G|\), so \(D_X\) has coefficient \(c_0/e\). The birational \(W'\to X'\) is an isomorphism at these generic points. Thus \(B-(a')^*D_X\) is exceptional over \(X'\), including any possible terms above loci of codimension at least two. It has degree zero on all \(W'\to X'\)-contracted curves. Both signs are relatively nef, so the birational negativity lemma gives the equality of divisors \(B=(a')^*D_X\). Every complete curve contracted by \(X\to T\) has a complete curve mapping onto it by a generically finite map from \(W'\), obtained by slicing an irreducible component of its projective inverse image. The projection formula gives \(D_X\cdot C_0=0\) on each such curve. Pullback along \(c\) preserves relative numerical zero directly, proving the last assertion. This proof works with exceptional loci in the original base and does not identify relative numerical equivalence with a quotient by base Cartier divisors.

## 3. The generic Albanese and its numerical Picard quotient

Write \(k=\mathbb C(T)\), \(F=X_\eta\). This is geometrically integral, geometrically normal and klt by generic restriction and characteristic zero. Fix the abelian variety
\[
       A=\mathbf{Aut}^0(F,\operatorname{Supp}\Delta_\eta),\qquad
       B=\mathbf{Pic}^0(F).
\]
Here both are group schemes over \(k\). After choosing a geometric base point the orbit maps \(o_z(a)=az\) induce one homomorphism \(\iota:A\to\operatorname{Alb}(F)\). Indeed the action of the connected group on the Albanese torsor has trivial origin-linear part by rigidity, so acts by translations. Differences of its Albanese points are independent of the base point; this construction descends to \(k\). The homomorphism
\[
                     i=\iota^*:B\longrightarrow A^\vee
\]
is induced on \(\mathbf{Pic}^0\) by every \(o_z\). For a normal projective klt variety the Albanese variety is dual to its Picard variety; equivalently this identification follows on a resolution using rational singularities. In particular \(i\) is independent of a \(k\)-rational point.

Here the isogeny assertion uses the **log-pair** theorem. In the rational affine subspace of boundary coefficients cut out by \(K_X+D\equiv_T0\), choose an effective rational klt coefficient vector with the same support as \(\Delta\). Such rational points exist by openness in the rational solution space and strict positivity of the retained coefficients. Hacon–Xu, Corollary 1.6, gives relative rational linear triviality for the rational pair. The geometric generic fiber therefore has an effective rational klt boundary of the same support with rationally trivial adjoint. Xu, Theorem 4.5(1)–(3), gives that \(A_{\bar k}\) is abelian, the Albanese translation is an isogeny, and the Albanese morphism is trivialized by this isogeny. These geometric assertions over characteristic zero apply by a field of definition and the Lefschetz principle, as also stated in Li v1 Theorem 4.1 and Remark 4.2. The descended \(A\) and \(\iota\) are an abelian variety and an isogeny since this can be tested after faithfully flat field extension. For \(z_0\in F(k')\) over a finite extension, normalize the Albanese morphism \(\alpha:F_{k'}\to\operatorname{Alb}(F)_{k'}\) by \(\alpha(z_0)=0\). The equivariance identity \(\alpha(az)=\iota(a)+\alpha(z)\) gives the explicit trivialization
\[
          A_{k'}\times Z_0\simeq A_{k'}\times_{\operatorname{Alb}(F)_{k'}} F_{k'},
           \qquad (a,z)\longmapsto(a,az),\qquad Z_0=\alpha^{-1}(0).
\]
Its inverse sends \((a,w)\) to \((a,(-a)w)\). Projection to \(F_{k'}\) is finite étale. There is no assertion that the original fibration splits over \(k\), \(T\), or \(S\). [Xu, Theorem 4.5](https://arxiv.org/pdf/1611.01804) [Li, Theorem 4.1 and Remark 4.2](https://arxiv.org/html/2309.04673v1#S4) [Hacon–Xu, Corollary 1.6](https://arxiv.org/pdf/1107.4149)

Use
\[
 P=\ker\!\left(V_{\mathbb Q}\to N^1(F_{\bar k})_{\mathbb Q}\right)/(W_v)_{\mathbb Q},
 \qquad e:B(k)_{\mathbb Q}\twoheadrightarrow P.                              \tag{2}
\]
A rational Picard-scheme point is represented by a line bundle after taking a multiple: trivialize the descent obstruction over a finite extension and take the norm to \(F\). The norm of a line bundle for a finite field extension exists, and on a descended Picard-scheme class it multiplies by the degree. The inclusion of actual line bundles in the sheafified Picard group is injective over a field by multiplicative descent. Spread a representing generic Cartier divisor by its Weil closure on \(X\), which is \(\mathbb Q\)-Cartier. Two choices differing by a generic principal divisor give the same class modulo vertical primes. This defines \(e\). Numerical triviality on the geometric generic fiber puts a line bundle in \(\mathbf{Pic}^\tau\), hence some multiple in \(\mathbf{Pic}^0\); this proves surjectivity in (2). Restriction of a relatively numerically trivial divisor is geometrically numerically trivial by spreading curve tests, including after a finite extension. The kernel of \(e\) consists precisely of the points having a rational divisor representative on \(X\) **numerically trivial on all \(T\)-contracted curves after a rational vertical correction**. In particular \(P\) is finite-dimensional, without any assertion of finite generation of \(B(k)\). There is a rational injection \(j:U'_{\mathbb Q}\hookrightarrow P\) because \(U\cap W_v=L\).

**Lemma 2.** Under the rational isogeny \(i:B\to A^\vee\), \(\ker e\) is invariant under every member of \(\operatorname{End}^0_k(A^\vee)\). Thus \(P\) is a unital module over this rational algebra.

For an isogeny \(\sigma:A\to A\) defined over \(k\), work over a finite extension as in the displayed product. Enlarge it if needed to choose one geometrically integral component \(Z\) of \(Z_0\). On \(A\times Z\) use the two finite dominant arrows to \(F\), first \(a(a_0,z)=a_0 z\) and second \(c=a\circ(\sigma,\mathrm{id})\), also viewed over \(k\) by composition with \(F_{k'}\to F\). Each chosen component dominates \(F_{k'}\), since a component of the finite étale cover of the normal integral \(F_{k'}\) is open and closed with surjective finite étale image. For \(\xi\in B(k)_{\mathbb Q}\), put \(\xi'=i^{-1}\sigma^* i(\xi)\) in the rational group of \(k\)-points. Up to a common multiple,
\[
               c^*\xi=a^*\xi'\quad\text{in }\operatorname{Pic}(A\times Z)_{\mathbb Q}.
\]
Indeed all \(\mathbf{Pic}^0(F)\)-classes are pulled back from the Albanese, on this product the Albanese is \(\iota\circ\mathrm{pr}_A\), and \(o_z^*|_B=i\). Consequently \(a_*c^*\xi=(\deg a)\xi'\) on the generic fiber.

Compactify the two arrows simultaneously over \(T\) by closing their image in \(X\times_T X\) and normalizing in the field of \(A\times Z\) (a finite extension of the field of that image). Equivalently dominate this closure by any projective common model of the two maps. The resulting normal projective correspondence has the indicated generically finite projections. Its generic correspondence computes the same trace since the map from the generic product to the pair image is finite and the product is normal. If \(\xi\in\ker e\), choose its relatively numerically trivial representative **after** vertical correction in (2). Lemma 1 applied on the original total space gives a relatively numerically trivial push-pull; its generic restriction is \((\deg a)\xi'\). Vertical choices stay vertical under maps over \(T\). Hence \(\xi'\in\ker e\). Every endomorphism of \(A^\vee\) is dual to an endomorphism of \(A\), and adding a sufficiently large integral scalar to an endomorphism gives an isogeny (the determinant polynomial is nonzero). Pullback of a sum of homomorphisms adds on \(\mathbf{Pic}^0\). Subtract the scalar and clear denominators to prove the lemma. These correspondences act only on the Picard quotient in (2). They need not give any self-map of the original \(X\).

## 4. The odd part of an orbit restriction at an effective boundary

For a line bundle \(D\) on \(F\), the class of \(o_z^*D\) in \(\operatorname{NS}(A_{\bar k})\) is independent of \(z\), by the connected parameter space \(F_{\bar k}\) and the action morphism \(A\times F\to F\). Its symmetric homomorphism \(\lambda_D:A\to A^\vee\) is defined over \(k\) by descent of the constant class, using \(\lambda_N(a)=t_a^*N-N\). It is additive in \(D\). Fix a relatively ample Cartier divisor \(H\) on \(X\), and write \(\lambda_0=\lambda_{H_\eta}\). Each orbit map is finite onto its image since its composition with the normalized Albanese is a translate of an isogeny, so \(\lambda_0\) is a polarization. For all \(D\) write
\[
                        D^\sharp=\lambda_D\lambda_0^{-1}\in R,
              \qquad R=\operatorname{End}^0_k(A^\vee).                        \tag{3}
\]
It is symmetric for the dual Rosati involution, which comes from the rational polarization \(\lambda_0^{-1}\) of \(A^\vee\) (clear a scalar). It is positive semidefinite when \(D\) is effective: pick \(z\) outside its support to get an effective pullback on \(A\); every effective divisor on an abelian variety is nef, since a translate avoids containing a prescribed curve. The same class on every orbit then has nonnegative Hermitian form. Every relatively numerically zero divisor, and every rational member of \(U\), has \(\lambda_D=0\).

For a line bundle \(N\) on \(A\) write \(\operatorname{odd}(N)=(N-[-1]^*N)/2\) in \(\mathbf{Pic}^0(A)_{\mathbb Q}\). Inversion is the identity on \(\mathrm{NS}(A)\) and minus the identity on \(\mathbf{Pic}^0(A)\). Fix once a finite Galois extension \(k'/k\) containing a point \(z_0\in F(k')\), and put
\[
 r(D)=\frac{1}{[k':k]}\sum_{\sigma\in\mathrm{Gal}(k'/k)}
                 \operatorname{odd}(o_{\sigma z_0}^*D)\in A^\vee(k)_{\mathbb Q}.       \tag{4}
\]
The sum is a norm after clearing 2. On \(B(k)_{\mathbb Q}\) it equals \(i\). This is one rational additive choice for every divisor.

**Lemma 3.** For every effective integral Cartier divisor \(D\) on \(F\),
\[
                             r(D)\in\lambda_D(A(k)_{\mathbb Q}).               \tag{5}
\]
It also holds for \(D=0\).

First work over \(\bar k\). For an effective line bundle \(N\) on \(A\) put \(S_N=(\ker\lambda_N)^0\). The restriction \(N|_{S_N}\) is numerically trivial by the homomorphism formula under pullback, hence in \(\mathrm{Pic}^0(S_N)\) (the Néron–Severi group of an abelian variety is torsion-free). For every \(a\), \((t_a^*N)|_{S_N}=N|_{S_N}\): the restriction kills \(\operatorname{im}\lambda_N\) since \(\lambda_N\) is symmetric and kills \(S_N\). A general translate of \(S_N\) is not contained in the zero divisor of a chosen section. Restriction gives a nonzero section of this numerically trivial line bundle, making it trivial by ample degree. The same trivial restriction holds for \(\operatorname{odd}(N)\). The kernel of \(A^\vee\to S_N^\vee\) equals \((A/S_N)^\vee=\operatorname{im}\lambda_N\), by abelian duality and dimension. Thus \(\operatorname{odd}(N)\in(\operatorname{im}\lambda_N)(\bar k)_{\mathbb Q}\).

Apply this to \(N=o_z^*D\) for one \(z\) outside \(\operatorname{Supp}D\). It remains necessary to account for the **fixed** points \(\sigma z_0\) whose entire orbits may lie in \(D\). The line bundle on \(A\times F\) coming from the action defines a morphism \(z'\mapsto[o_{z'}^*D]\) to \(\mathbf{Pic}(A)\). Subtract the value at \(z\). The resulting based morphism to \(A^\vee\) factors through the Albanese of \(F\). Its restriction to the orbit of \(z\) is \(a\mapsto\lambda_D(a)\), by \(o_{az}=o_z\circ t_a\). Since the Albanese map along this orbit is the isogeny \(\iota\), the image of the associated Albanese homomorphism is exactly \(\operatorname{im}\lambda_D\). All differences \([o_{z'}^*D-o_z^*D]\) lie in that image; their odd parts are the differences themselves. This proves the claimed geometric membership for every summand in (4). Finally an element of \((\operatorname{im}\lambda_D)(k)\) has a preimage over a finite extension; summing its conjugates gives a preimage of an integral multiple over \(k\). This proves (5) over the actual function field after rationalization.

Define \(\beta:V_{\mathbb Q}\to P\) by \(\beta([D])=e\,i^{-1}r(D_\eta)\). If \(D\equiv_T0\), then \(D_\eta\in B(k)_{\mathbb Q}\), (4) gives \(r(D_\eta)=i(D_\eta)\), and \(e(D_\eta)=0\). Thus \(\beta\) is well-defined and rational, vanishes on \(W_v\) and equals \(j\) on \(U'\). For every effective integral Cartier divisor on \(X\), including vertical divisors with zero generic part, (5) yields
\[
                       \beta([D])\in D^\sharp P.                               \tag{6}
\]
Indeed \(\lambda_0:A\to A^\vee\) is invertible on rational \(k\)-points and (2) is a module quotient by Lemma 2. Both \(\beta\) and \(D^\sharp\) extend linearly to the real spaces, and \(D^\sharp\) factors through \(y\in Y\). Write \(S_y\) for its action on \(P_{\mathbb R}\).

## 5. A rational scalar product and the actual translation lattice

Give \(R\) its Rosati involution \(t\mapsto t^\dagger\). It has a rational positive definite form \((s,t)_R=\mathrm{Tr}(s^\dagger t)\), where the trace can be taken on rational first homology of the polarized abelian variety after a complex realization. This trace is rational, and left multiplication by \(s\) has adjoint left multiplication by \(s^\dagger\). For \(s=D^\sharp\) from an effective \(D\), \(\mathrm{Tr}(v^\dagger s v)\geq0\) for every \(v\in R_{\mathbb R}\). Indeed in a unitary basis for the fixed polarization on the complex tangent space, \(\lambda_D\) corresponds to a positive semidefinite Hermitian matrix and the dual identification in (3) preserves its signs. Equivalently it is a limit of the positive forms associated with \(D+\epsilon H\) on the abelian orbit. These arguments are over a common field of definition for the finitely many structural data and rational endomorphism basis, embedded in \(\mathbb C\), or an abstract complex realization of \(\bar k\). They invoke positivity of the polarization, not invertibility of the translation pencil. [Prendergast-Smith, §§3–4, especially Theorems 4.2–4.3](https://arxiv.org/pdf/1008.4509)

Map \(R^m\) onto \(P\) as a left \(R\)-module using a rational vector-space basis of \(P\) as generators. With the orthogonal sum of the above trace forms on \(R^m\), the rational orthogonal complement of the kernel is invariant under \(R\), since the kernel is invariant under every adjoint. It maps isomorphically to \(P\). Transport the form to a rational positive definite scalar product \((\, ,\, )\) on \(P\). Every \(S_y\) is now self-adjoint, and the \(S_y\) for effective classes are positive semidefinite. In particular for \(D=\sum_i a_iD_i\), \(a_i>0\), \(D_i\) effective integral Cartier, one has
\[
       \ker S_y=\bigcap_i\ker S_{y_i},\qquad
       \operatorname{im}S_y=\sum_i\operatorname{im}S_{y_i},\qquad
       \beta(D)\in\operatorname{im}S_y.                                         \tag{7}
\]
The last assertion uses (6) term by term. The \(D_i\) need not be movable and the coefficients can be any positive reals. This is the point at which the project definition of effectivity is used.

Fix \(h=p[H]\in O\), viewing \(p\) also as the composite from \(V\). A finite-index subgroup of the translation group \(M\) is represented over \(T\) by genuine pseudo-automorphisms whose generic automorphisms lie in \(A(k)\). To see this, intersect the relevant preimage with the over-\(T\) group, of finite index by Stein functoriality. Its generic maps fix the ample numerical class \(H_\eta\) since their differences are in \(U\). The ample-marking criterion in the earlier manuscript §7 makes them regular, and the group scheme of generic pair automorphisms preserving this ample numerical class has finitely many geometric components (graphs in one projective Hilbert scheme). Its identity component is \(A\), since a connected group acts trivially on the discrete Néron–Severi group and fixes boundary components individually. Intersect with this component and take its numerical image. No extension of arbitrary \(A(k)\) is involved.

Use pullback for the generic translation represented by \(t\in A(k)\); choosing the inverse actual map if working with pushforward gives the same subgroup. For an actual lift \(g\) as above and a Cartier divisor \(D\), \(g^*D-D\) represents in \(P\) the generic Picard class \(t^*D_\eta-D_\eta\). Its image under \(i\), calculated by restriction to any orbit, is \(\lambda_D(t)\), by the theorem of the square. The same identity at \(H\) gives \(\lambda_0(t)\). The definitions yield the exact identity
\[
                      j A(y)n = S_y\,j A(h)n
                      \qquad(n\in M_{\mathbb R},\ y\in Y).                     \tag{8}
\]
Initially this holds for the finite-index subgroup and rational divisor classes. Linearity extends it as stated. Kernel ambiguities in choosing actual lifts disappear by Lemma 2 and (2). The input isomorphism \(A(h)\) now shows \(P_0=j(U')\) is invariant under every \(S_y\). Since \(S_y\) is self-adjoint its orthogonal complement is also invariant; the rational orthogonal projection \(\pi:P\to P_0\) commutes with all \(S_y\).

Set \(J(u)(n)=(j u,j A(h)n)\). It is a rational isomorphism, and the form \(JA(y)\) has values \((S_yj A(h)n,j A(h)m)\), symmetric and positive semidefinite on the required cone. The linear map \(j^{-1}\pi\beta:V'\to U'\) restricts to the identity on \(U'\). Thus in the chosen rational splitting it is \(u-b(y)\) for a single rational \(b\). Equations (7) and (8) imply
\[
        j(u-b(y))=\pi\beta(D)\in S_yP_0=jA(y)M_{\mathbb R}.
\]
Applying \(J\) gives (1). No semiampleness of the divisor on \(F\), good model assumption, rationality of \(y\), or finite boundary stabilizer occurs here.

## 6. Recovering the ordinary domain and the open global input

For completeness apply the earlier Stein manuscript §8 to (1). For \(n\in M\) use the rational linear cocycle
\[
 c_n(y,u)=2J(u-b(y))(n)+(JA(y)n)(n).
\]
The cocycle law follows by expansion, with the mixed term symmetric. On the entire actual \(C'\), completing the square on the image in (1) bounds \(c_n\) below as \(n\) varies. In the interior \(JA(y)\) is positive definite by (1) and the input nonsingularity, so the sublevel sets of \(n\) there are finite. Transfer this cocycle over the finitely many \(M\)-cosets in \(K_0\) by summing the translated coset cocycles, as explicitly in the earlier §8. The new \(c_g\) again has a pointwise lower bound on \(C'\), proper sublevels on one rational interior point, and a common denominator on lattice generators. The subgroup \(J_0=\{g:c_g=0\text{ identically}\}\) is therefore finite. On the finitely many integral generators of the lifted \(Q\), Dickson's lemma after integral shifts gives finitely many \(g_i\) whose tuples of values minorize the whole set. The minimum is attained among these on **every real point of \(Q\)**. Cut out the closed rational pieces where a chosen \(g_i\) is minimal, translate each by \(g_i\), take its finite \(J_0\)-orbit, and span the union. This is rational polyhedral and stays in \(C'\cap p^{-1}D_0\), where \(D_0\) is the pointed chamber, with \(c_g\ge0\) for all \(g\), by the cocycle rule. Its translates cover \(C'\); any translated point in its interior forces the corresponding reverse cocycle to vanish identically, or the pointed-chamber separation excludes the translate. Cut the finite \(J_0\) by a rational functional and lift through \(L\), cutting the separate finite kernel on \(V\) by a rational functional as in the earlier §§3 and 6. These are ordinary domains. Infinite parabolic stabilizers at included boundary points are compatible with this construction. This proves the theorem of §1.

The pointed nef-domain transfer and transfer of the two kinds of unmarked finiteness through \(T\to S\) have independent proofs in the earlier §10. The present result also applies to the corrected Weil numerical representation on a non-\(\mathbb Q\)-factorial \(X\) by the small-model identification of dispatch 002. The literal action on the original Cartier relative space can fail, as in dispatch 001. The unrestricted existence of initial domains and finiteness for all connected bases, including the absolute case, remains open. This argument does not start from a weak rational-hull domain.

## 7. Strengthening when only an exact effective orbit cover is given

**Corollary.** The same conclusion holds if the starting hypothesis is a rational polyhedral cone contained in \(C\) whose translates cover **all of \(C\)**, without separation. For this strengthening we use the finite-kernel theorem from vertical_shear_001.md §§2–4. The theorem in §1 required no such input.

Here are the changes, so the starting assumption is not used circularly. Taking a finite coset hull as in the earlier Stein §2 gives such a cover for the desired group \(G\). The identity \(L=U\cap W_v\), rationality, and finite action on \(W_v\) hold independently of a cover. The kernel of \(G\to\mathrm{GL}(V')\) is finite: for elements realized over \(T\) this follows from the earlier vertical theorem, which proves that an actual over-\(T\) pseudo-automorphism acting trivially on both \(V/W_v\) and \(W_v\) is numerically trivial. Acting trivially on \(V/L\) implies the former condition. The latter holds in a finite-index subgroup, as does being realized over \(T\). That proof constructs a common nef model for the tail of an ample class plus integer multiples of one vertical effective movable class. It is independent of a cone-conjecture assumption. Its relative good-model input for a vertical perturbation is Hacon–Xu's open-set theorem, used only where the rational adjoint is already trivial on a dense base open and the pair is klt. [Hacon–Xu, Theorem 1.1](https://arxiv.org/abs/1105.1169)

Project the exact cover through \(L\). The construction of a single finite \(Q\) over an ordinary pointed chamber, including the closed cover of the boundary, uses only this cover in the earlier Stein §4, not old separation. The finiteness of the linear holonomy of \(K_0\) on \(U'\) likewise only uses the generic polarized automorphism group and the Picard variety in the first two paragraphs of its §7. Thus the subgroup \(M\) fixing \(U'\) is a lattice subgroup of \(\mathrm{Hom}(Y,U')\), with a common denominator. We still have to show it has the right rank, since the old translated-interior argument is unavailable.

Lemmas 1–3 and the derivation of (8) use no assumption on the rank of \(M\) and no ordinary old domain. In particular
\[
             A(h)n=0\ \Longrightarrow\ jA(y)n=0\quad\hbox{for every }y.
\]
Here \(h\) is the rational class of one relatively ample Cartier divisor. Since \(j\) is injective and \(M\) is faithfully represented by translations on \(V'\), this gives injectivity of \(A(h)\) on \(M_{\mathbb Q}\), by clearing denominators. Hence \(\operatorname{rank}M\le\dim U'\). For every \(y\in O\), the full affine fiber \(p^{-1}(y)\subset C'\) is covered by \(M\)-translates of finitely many bounded polytopes. Indeed only finitely many projected translates of the rational covering polyhedron can contain \(y\), by Looijenga's Siegel property applied to its faces as in the earlier §4. Each fixed lifted polyhedron has bounded slices because its intersection with \(U'\) is zero, and \(M\) has finite index in \(K_0\). Project this finite collection modulo \(\operatorname{span}_{\mathbb R}A(y)M\). It cannot cover a nonzero real vector space by a finite collection of bounded images. Thus \(A(y)\) is surjective onto \(U'\) for every such \(y\). Together the two bounds give rank \(\dim U'\) and isomorphisms there, including at \(h\). Now §5 from (8) onward and §6 apply verbatim. This proves the corollary. The earlier §4 pointed projection invokes Looijenga only on the nondegenerate quotient. [Looijenga, Theorem 3.8, Proposition–Definition 4.1, Application 4.14](https://webspace.science.uu.nl/~looij101/conepaper.pdf)

The first open premise for this route is thus an **exact full real orbit cover by a rational polyhedral cone inside the effective movable cone on the connected base**. No separation or ineffective-defect bound belongs to that premise. A cover known only on rational movable points or on a rational hull with ineffective directions would require a further theorem. The absolute pointed case still lacks such an orbit cover in general; the implication here cannot supply it.

For an integral nonnormal quasi-projective original base the comparison also follows by first passing to its finite normalization: the dominant morphism from normal \(X\) factors uniquely through it (the integrally closed local rings pull back the integral elements), the function fields are the same, and maps over either base agree on a dense open and thus as rational maps. Contracted curves and coherent relative generation agree across this finite morphism as in the earlier §2. The connected Stein base is unchanged. The claims here use the quasi-projective variety setting of the inputs, and distinguish the corrected nonfactorial representation as above.

## 8. Splitting the outstanding orbit-cover premise into a pointed cover and one rank equation

The module calculation also yields a criterion which can be tested before one knows an ordinary domain or any orbit cover. Use one actual faithful group \(G\) in the preceding setting; all its elements are realized over the Stein base up to finite index. Define \(G',K_0,M,A(h),\bar G\) just as above. The finite linear holonomy construction does not require a cover: elements of \(K_0\) over \(T\) fix a generic ample numerical class, and up to finite index lie in the connected generic stabilizer. Such elements fix generic \(\mathbf{Pic}^0\) pointwise; on rational \(u\in U\) the difference is both vertical and in \(U\), hence in \(L\). Thus \(M\) is a finite-index lattice subgroup as before. Formula (8), derived before invoking invertibility, proves that \(A(h)\) on \(M_{\mathbb Q}\) is always injective.

**Criterion.** An ordinary rational polyhedral domain for \(G\) on \(C\) is equivalent to the conjunction of the following statements:
\[
 \begin{array}{ll}
 \mathrm{(i)} &pC'\ \text{has a rational polyhedral orbit cover contained in }pC'
                          \text{ under }\bar G,\\
 \mathrm{(ii)} &A(h)M_{\mathbb Q}=U'_{\mathbb Q}
                          \quad\text{at one rational relatively ample }h .
 \end{array}                                                                  \tag{9}
\]
An exact unseparated orbit cover on \(C\) is equivalent to the same conjunction. Necessity follows by projecting a cover and the rank proof of §7. Sufficiency uses the finite kernel of §7 for lifting from \(V'\) to \(V\).

Assume (9). Equation (8) and (ii) give the invariant subspace \(P_0\) and the same projection and center as before. For all actual effective lifts (7) gives the boundary range. If \(y\in O\), choose \(\epsilon>0\) with \(y-\epsilon h\in pC'\). Since \(S_h=I\) and this latter point has an effective lift, \(S_y\succeq\epsilon I\) on \(P\); (8) shows \(A(y)\) is an isomorphism. For every single \(y\in pC'\) we have the exact affine fiber formula
\[
               C'_y=b(y)+A(y)M_{\mathbb R}.                                     \tag{10}
\]
The inclusion into the right side follows from (7)–(8). For the converse start at any \(x\in C'_y\). Convexity and invariance under actual translations put the convex hull of \(x+A(y)M\) in \(C'_y\). This convex hull is the entire affine subspace \(x+A(y)M_{\mathbb R}\), by unit boxes in a lattice basis, also when the image drops rank. Thus the right side is included. This proves (10) at arbitrary real projected points.

By (i), pointed Looijenga reduction gives an ordinary chamber \(D_0\subset pC'\) on the entire pointed projection: a rational covering cone in \(pC'\) is contained in the rational hull of the closed pointed cone and covers its interior, whence it covers that hull and its orbit is exactly \(pC'\). For integral generators \(y_i\) of \(D_0\) and a basis of \(M\), take the rational cone on the finitely many points
\[
               \bigl(y_i,\ b(y_i)+A(y_i)m\bigr),
                    \qquad m\in\{0,1\}^{\operatorname{rank}M}.                   \tag{11}
\]
Every generator belongs to \(C'\) by (10). The cone covers \(C'\) up to \(G'\). Indeed first move the projection into \(D_0\); write \(y=\sum a_i y_i\) with \(a_i\ge0\). By (10) the fiber coordinate is \(b(y)+A(y)t\). Subtract an integral translation to make \(t\) lie in the unit cube, using any preimage even when \(A(y)\) is singular. Write \(t\) as a convex combination of its vertices. Linearity in \(y\) and affinity in \(t\) put the resulting point in (11). Now §6 gives the ordinary domain and the finite-kernel step lifts it. This supplies its own full orbit cover and avoids any assumption that a pre-existing cover meets parabolic lifts in finitely many individual translates.

For a substantial instance in which (ii) follows from more familiar geometry, suppose **in addition** \(W_v\subset U\) and a subgroup of \(A(k)\) spanning \(A(k)_{\mathbb Q}\) consists of generic actions realized as actual pair pseudo-automorphisms over \(T\) in \(G\). For any such actual \(g\), write \(N=g-1\) on \(V\) using pullback. On the generic fiber \(g^*D-D\) belongs to \(\mathbf{Pic}^0\), on which \(g\) acts trivially. Thus \(N^2 V\subset W_v\subset U\). On the pointed quotient the induced \(\bar N\) has square zero. For any interior \(y\), both tails \(y+n\bar N y\) for \(n\in\mathbb Z\) are in the invariant pointed cone. Dividing by \(|n|\) yields \(\pm\bar N y\) in its closure, so \(\bar N=0\). The action on \(U'\) is also trivial by generic Picard invariance, hence \(g\) represents a member of \(M\). Since \(i\) and \(\lambda_0\) are isogenies, \(e i^{-1}\lambda_0(A(k)_{\mathbb Q})=P\). At \(H\) these are precisely the images of the realized translations in \(jU'\), so \(jA(h)M_{\mathbb Q}=P=jU'_{\mathbb Q}\). This proves (ii). For terminal \(X\) with \(\Delta=0\), \(K_X\equiv_T0\), and the full over-\(T\) pseudo-automorphism group, the stated generic lifting hypothesis holds by Li v1 Lemma 2.6. The assertion \(W_v\subset U\) remains an extra condition in this application.

A specific geometric test of (ii) beyond this last condition uses the threefold \(R\) of stein_schoen_003.md §§1–2. Compose \(R\xrightarrow{u}Y\) with the contraction of the zero section \(O\simeq\mathbb P^1\) of the rational elliptic surface to its smooth blowdown \(Y'\). The section has self-intersection \(-1\); \(K_R=0\) still. Here \(D=u^*O\) is an effective vertical Cartier divisor and its support is \(Y\) itself, since the zero section avoids the nodes involved in the small resolution. Its negative is relatively semiample, by pullback of the relatively ample exceptional inverse bundle of \(Y\to Y'\). On moving ample curves in \(D\simeq Y\) surjecting to \(O\), its degree is strictly negative, being the pullback of \(\mathcal O_{\mathbb P^1}(-1)\). These curves are contracted over \(Y'\) and cover \(D\); every relative movable class has nonnegative degree on such a family. Hence \(D\notin\overline{\operatorname{Mov}}(R/Y')\) and \(W_v\not\subset U\). The requested next computation is the actual ample-evaluation map in (9)(ii) for this connected-base example, including possible translations with quadratic drift in the pointed quotient. Its rank is not asserted here. Condition (i) in arbitrary dimensions also remains an independent obligation; for the absolute base it includes the original pointed cone problem.

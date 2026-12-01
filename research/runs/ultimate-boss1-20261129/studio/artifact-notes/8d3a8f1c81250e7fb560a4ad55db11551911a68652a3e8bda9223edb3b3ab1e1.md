# A free diagonal quotient with two distinct elliptic contraction targets

Boss1, informed-b round 028, one continuation calculation by /root/mkc_elliptic_scroll_global_chambers_r28. This uses the degree-two original weighted construction of B27 and the joint [two-chamber proof](elliptic_scroll_global_chambers_and_targets_r28.md) of Main and this author. It gives a genuinely nonpolyhedral original smooth labelled sixfold and a fixed-base question beyond the two fourfolds. All varieties and morphisms in this note are over \(\mathbb C\).

## The sixfold and its ordinary effective boundary

For \(d=2\), \(V\) is the double cover of \(\mathbb P^3_{y,z,v,w}\) with involution \(j:x\mapsto-x\). Choose the two \(Q\)'s and three \(C\)'s of (1) as pullbacks from all quadrics and cubics of \(\mathbb P^3\). These invariant systems are generated on \(V\). The Bertini, transverse derivative, smooth-coordinate-member and generic conic tests in §§1–2 of the joint proof use precisely this generation and the prescribed \(w\). They hold on a nonempty open of this invariant family as well. With the induced linearization of \(H\), \(j\) lifts to the smooth original \(U\), fixing the fibre coordinates and preserving \(P_b,P_c\) individually. It descends through \(c_U\) to \(j_W\) by the complete \(\xi\) section ring. It acts on the graph (5) and therefore on \(U^+\) as well.

Let \(E_0\) be a complex elliptic curve with \(\operatorname{End}(E_0)=\mathbb Z\). Set \(A=E_0^2\), take \(0\ne\epsilon\in E_0[2]\), put \(t=(\epsilon,0)\), and form
\[
   M=(U\times A)/\langle(j,T_t)\rangle,\qquad
   \eta:U\times A\longrightarrow M .
\]
Translation by \(t\) is free, so \(\eta\) is finite étale of degree two and \(M\) is smooth and projective (tensor the translates of an ample line). The two invariant primes descend to two distinct Cartier primes on \(M\); give them the original weights \(\lambda,1-\lambda\), \(0<\lambda<1\). Étale pullback gives the klt product pair, so the original pair downstairs is klt. Pullback of its adjoint is real principal by (3) and the trivial canonical line of \(A\); the norm on rational functions, with division by two, gives \(K_M+\Delta_M\sim_{\mathbb R}0\).

Every line bundle upstairs is \(L_U\boxtimes L_A\). In fact \(H^1(U,\mathcal O_U)=0\) by (2) and characteristic zero, so the Picard scheme of \(U\) is discrete. Restriction to the connected family of \(U\)-fibres has constant line class. Remove its pullback; the remaining line, trivial on every \(U\)-fibre, is pulled from \(A\) by cohomology and base change and the evaluation map. The pullback of \(N^1(M)_\mathbb R\) is exactly
\[
               N^1(U)_\mathbb R\oplus\operatorname{Sym}_2(\mathbb R).
 \tag{1}
\]
Indeed \(N^1(A)_\mathbb Q=\operatorname{Sym}_2(\mathbb Q)\) through the product polarization and Rosati transpose. The two factor classes and addition pullback give the three independent symmetric directions. The deck action is numerically trivial on each factor: \(j\) fixes \(H,\xi\) and translations act trivially. Finite pullback is injective, and \(\eta^*\eta_*D=D+(j,T_t)_*D\) on divisors gives the whole rational space and then (1). [Prendergast-Smith, the Rosati realization and ample cones on abelian varieties](https://arxiv.org/pdf/1008.4509)

Write \(\mathcal P\) for the positive definite binary forms together with zero and the rank-one positive semidefinite forms having rational kernel. On \(A\) this is the ordinary effective cone. Effective line divisors on an abelian variety are nef by translation and hence have positive semidefinite forms. Positive definite real classes are finite positive combinations of rational ample classes since the ample cone is open. A rational rank-one ray is supplied by the pullback of a positive divisor on \(E_0\) under a primitive integral character \(A\to E_0\). If a positive semidefinite rank-one real form is a finite sum of positive multiples of rational effective classes, each nonzero summand has that same kernel, which must therefore be rational. These arguments also give the moving-system cone \(\mathcal P\), taking generated multiples of the elliptic and ample polarizations. Its closure is the whole positive semidefinite cone \(\overline{\mathcal P}\).

Künneth for sections of a product line makes the upstairs effective cone the product \(\operatorname{cone}(H,D)\times\mathcal P\). For movability a product of moving systems is moving, and the effective upper bound suffices. Nefness on the product is equivalent to nefness on both factors by restriction to slices and pullback. Effective classes descend via the effective pushforward and the identity after (1). A line with a movable multiple yields a movable multiple of its norm: at any prime downstairs choose one section of the upstairs multiple avoiding every prime in its finite inverse image, then take the product of its two translates. This is the norm section and avoids that prime. The norm line pulls back to twice its numerical class. Thus on the actual original \(M\)
\[
 \begin{split}
 \operatorname{Eff}(M)=\operatorname{Mov}(M)
       &=\operatorname{cone}(H,D)\times\mathcal P,\\
 \overline{\operatorname{Mov}}(M)
       &=\operatorname{cone}(H,D)\times\overline{\mathcal P},\\
 \operatorname{Nef}(M)
       &=\operatorname{cone}(H,\xi)\times\overline{\mathcal P}.
 \end{split} \tag{2}
\]
In the nef domain the ordinary effective intersection therefore has \(\mathcal P\), not every semidefinite boundary direction. Computation (2) is an actual failure of global polyhedrality and of closedness of the ordinary effective cone in this family.

## A parity distinction between unmarked targets

For coprime \(a,b\in\mathbb Z\), define \(\ell(P,Q)=aP+bQ\). Its kernel is a connected copy of \(E_0\) by a unimodular basis extension. Set \(B_\ell=E_0/\langle\ell(t)\rangle\). The product projection followed by \(\ell\) and this finite quotient descends to a surjective connected map \(M\to B_\ell\). For \(\ell(t)=0\), each fibre is the image of the connected product \(U\times\ell^{-1}(e)\). For \(\ell(t)\ne0\), the two such products above a quotient point are exchanged by the deck transformation and have the same connected image. Projectivity, normality of \(B_\ell\) and generic geometric connectedness in characteristic zero give the specified Stein target. Equivalently take \((\mathcal O_{E_0})^{\langle T_{\ell(t)}\rangle}\) on the quotient after using the product projection with its connected kernel.

| Parity | \(\ell(t)\) | Connected Stein target |
| --- | --- | --- |
| \(a\) even | \(0\) | \(E_0\) |
| \(a\) odd | \(\epsilon\) | \(E_0/\langle\epsilon\rangle\) |

Both rows occur. The targets are isogenous but **not isomorphic**, even as unpointed varieties. Any abstract isomorphism between the curves becomes a group isomorphism after translation. Its composition with the quotient isogeny would give a degree-two endomorphism of \(E_0\), whereas a nonzero integer multiplication has square degree. Thus a single split-product elliptic isomorphism type does not account for the original quotient.

The actual automorphisms \((1,P)\) with \(P\in GL_2(\mathbb Z),\ Pt=t\), descend and preserve each labelled prime. Their matrix subgroup has index three: reduction modulo two acts transitively on the three nonzero vectors of \(\mathbb F_2^2\). Its two orbits on primitive character rays are exactly the two rows above. The stabilizer of \(e_1\bmod2\) has two orbits on nonzero mod-two rows, distinguished by evaluation at \(e_1\). The principal level-two group acts transitively on primitive rows with a fixed residue: complete each row to an integral determinant-one matrix; adding a multiple of the first row to the second permits choosing the same second residue for both completions. Their quotient provides the required level-two matrix. This is a realized subgroup calculation and a classification of this family of elliptic targets.

## A fixed mixed base and its genuine relative cones

For either parity consider the explicitly fixed normal projective quotient
\[
 S_\ell=(W\times E_0)/\langle(j_W,T_{\ell(t)})\rangle .
\]
The product map \((c_U,\ell)\) gives a surjective projective map \(M\to S_\ell\). Its fibres are connected by the same orbit argument: the fibres of \(c_U\times\ell\) are connected, including above \(w_0\), and the products over one target orbit have identical quotient images. Its Stein factor is \(S_\ell\), also by taking finite invariants of the connected-product pushforward. The action on \(W\times E_0\) may have fixed points when \(a\) is even. Only the action on \(U\times A\) is required to be free.

Put \(k=(b,-a)^t\), so \(u\mapsto (bu,-au)\) parametrizes \(\ker\ell\). Finite pullback through \(\eta\) detects every relative curve degree: any downstairs contracted curve has a curve finite over it upstairs, and the quotient map of targets is finite. The contracted curves upstairs lie over a point of \(W\) and a point of \(E_0\). The restriction of a binary form \(T\) to a translated kernel has degree \(k^tTk\), using the degree-one polarization on \(E_0\). The \(U\) part is determined by its degree on curves in \(Z\), i.e. by its coefficient of \(H\) modulo \(\xi\). Curves of both separate types occur. Hence the relative numerical map, with numerical coordinates from (1), is
\[
 (uH+v\xi,\ T)\ \longmapsto\ (u,\ k^tTk)\in\mathbb R^2 .
 \tag{3}
\]
This is a numerical quotient by contracted curves, not an identification by subtracting the Picard rank of \(S_\ell\). A class of nonnegative entries is nef on all contracted curves by pullback from the two factors on their product fibres; the two curve tests force both inequalities. The actual relative effective movable and nef domains respectively are
\[
          \mathbb R\times\mathbb R_{\ge0},\qquad
          \mathbb R_{\ge0}\times\mathbb R_{\ge0}.
 \tag{4}
\]
Indeed \(H,D\) give opposite first directions, both globally movable and effective up to norm, and an ample binary polarization gives the second. Formula (2) forces nonnegative second coordinate for all ordinary effective classes. A relatively movable integral class, after a multiple and a sufficiently high base twist from projective \(S_\ell\), is represented by a globally movable system. This also bounds the closed relative moving cone in (4).

For these fixed mixed maps the actual relative numerical images are trivial. Every absolute pseudo-automorphism of smooth \(M\) preserves the closed cone in (2). In its projectivized extreme rays the two \(U\)-rays are isolated, whereas the rank-one binary rays form an entire conic with no isolated points. This follows from the direct product and the rank-one characterization of the extremal semidefinite matrices. Their spans are consequently separately invariant. The nonzero anticanonical numerical class is exactly the \(D\)-direction under étale pullback; it is fixed by strict transformation. The \(H\)-ray is therefore fixed, and integral lattice invertibility fixes its primitive generator. On the relative quotient (3) these arguments give the identity on the first factor with the second factor preserved. For an over-\(S_\ell\) pseudo-automorphism the induced action on relative Cartier classes exists on the smooth \(M\), respects the lattice and preserves the effective half-plane. On the rational one-dimensional second summand it fixes its positive primitive lattice generator. This proves the assertion for both labelled groups and gives ordinary domains (4) even though the absolute closed cone is genuinely nonpolyhedral. [Li, §2.1, action of over-base pseudo-automorphisms on relative divisor classes](https://arxiv.org/html/2309.04673v1)

A next explicit problem is **C over each fixed \(S_\ell\)**. The quotients of \(U\times A,\ U^+\times A,\ W\times A\) give natural birational candidates. A proof of exhaustion must take an *arbitrary* nonextracting weak target over \(S_\ell\), recover its marked polarization algebra after the degree-two cover (including possible \(\operatorname{Pic}^0(A)\)-twists), and descend that algebra and the structure map, including the ramified target action when \(a\) is even. The absolute and relative classification of all connected contraction targets on this sixfold is not asserted here. This is distinct from the completed fixed-base classification for the original two fourfolds and their wall.

# When the degree of the rigidifying boundary follows from the top degree

Informed-A R019, author /root/boss2_ideas_resume_r019. This is a supplementary result for the sourcewise bound in Main R021. It applies in arbitrary dimension under a positivity condition on the original descended adjoint. It also gives a fixed-source obstruction to estimating the degree of a prescribed polarization when that positivity is absent.

Let \((X,\Delta)\to S_0\to S\) be the original projective rational neutral klt pair and its connected Stein map as in R021. Write \(K_X+\Delta\sim_{\mathbb Q}f_0^*L_0\). Assume \(S_0\) is positive-dimensional. Let \(P=q^*M\) be the ample line used on \(S_0\) for the projective-coordinate construction and \(b\) the number of its added coefficient blocks. On every original marked nonextracting weak target \(f_Y:Y\to S_0\), the distinct added blocks are reduced, have no components in common with each other or with \(\Delta_Y\), and each is linearly equivalent to \(f_Y^*P\). Consequently
\[
        ((\Delta_Y+E_Y)_{\rm red})A^{d-1}
          =(\Delta_Y)_{\rm red}A^{d-1}+b(f_Y^*P)A^{d-1}.               \tag{1}
\]
All references to an original class are over the given \(S\), which may have disconnected fibres. [Main R021](../main/original_base_rigidification_bounded_polarization_r021.md)

**Proposition.** Suppose \(\Delta=0\) and \(L_0\) or \(-L_0\) is big on \(S_0\). For every integer \(N>0\) there is a constant depending only on the fixed base data, \(d=\dim X\), and \(N\), such that every globally very ample line \(A\) with \(A^d\le N\) on every marked weak target \(Y\) satisfies the reduced-boundary bound in (1). For arbitrary effective rational \(\Delta\), the same conclusion holds if \(-L_0\) is big, with the constant also depending on the positive original coefficients. Thus in these cases R021 requires only the existence of very ample lines of bounded top degree on the varying models.

Indeed let \(t=A^d\), and cut \(Y\) by \(d-1\) general members of the very ample system to obtain a smooth connected curve \(C\) in its smooth locus; for \(d=1\) take \(C=Y\). Normality gives codimension at least two to the singular set. Bertini and dimension count justify smoothness, avoidance and irreducibility. Adjunction on the smooth locus gives
\[
             K_YA^{d-1}=2g(C)-2-(d-1)t.                               \tag{2}
\]
Here an intersection with a Weil divisor is the usual projective degree of its cycle, equivalently the degree on the general complete-intersection curve. No factoriality of \(Y\) is required. A smooth embedded curve of degree \(t\) has genus at most \((t-1)(t-2)/2\). One proof takes its general plane projection, which is birational and has degree \(t\), and compares arithmetic genus with that of its normalization. A line is immediate. For span dimension at least three, a general codimension-three projection centre avoids the curve and meets at most finitely many secant lines associated with distinct point pairs: meeting one fixed line imposes two conditions, and the pairs form a two-dimensional family. This gives the asserted generic birationality. In particular \(K_YA^{d-1}\) has uniform upper and lower bounds when \(1\leq t\leq N\).

If \(L_0\) is big and \(\Delta=0\), choose \(m>0\) with \(mL_0-P\) linearly equivalent to an effective rational divisor. Its Cartier rational pullback is effective, and hence \((f_Y^*P)A^{d-1}\leq mK_YA^{d-1}\). Apply (1) and (2). If \(-L_0\) is big, choose \(m\) with \(-mL_0-P\) effective up to rational linear equivalence. On every weak target,
\[
        m\Delta_Y A^{d-1}+(f_Y^*P)A^{d-1}
                         \leq -mK_Y A^{d-1}\leq m((d-1)N+2).
\]
Both left terms are nonnegative. If \(\Delta\ne0\), each surviving coefficient is at least the least positive original coefficient \(\delta\), giving \((\Delta_Y)_{\rm red}A^{d-1}\leq\delta^{-1}\Delta_Y A^{d-1}\). This proves the proposition.

**A fixed neutral source showing the limitation.** Let \(E\) be a complex elliptic curve and let \(o\) be its origin. Use \(Y=X=E^3\), \(S=S_0=E^2\), and let \(f\) project to the first two factors. Take \(\Delta=0\) and \(L_0=0\). The full over-\(S\) group induces the identity on the Stein base. Write \(D_i\) for the pullbacks of \(o\) and take \(P=m(D_1+D_2)\) on \(E^2\) for an integer \(m\geq3\). The R021 general labelled blocks can be drawn in this system. For \(n\geq1\) pull the product very ample line \(3(D_1+D_2+D_3)\) back by the actual shear
\[
            (z_1,z_2,z_3)\longmapsto(z_1,z_2+nz_1,z_3)
\]
to define \(A_n\). All \(A_n^3=162\), and their degrees on the fixed elliptic generic fibre are exactly three. On the base the shear pulls \(D_1+D_2\) back to \(Q_n=D_1+\{z_2+n z_1=o\}\). It satisfies \(Q_n(D_1+D_2)=2+n^2\), because the last graph meets \(z_2=o\) at its \(n^2\) reduced torsion points. Therefore
\[
                    A_n^2f^*P=18m(2+n^2).
\]
By (1) the reduced added-boundary degrees for these very ample lines tend to infinity. Every over-\(S\) regular automorphism fixes \(f^*P\), so further moving these lines by such maps preserves the displayed degrees. There is just one chosen weak target, and it does admit a suitable fixed line. This disproves an estimate for the same witnesses based on their global top degree and generic fibre volume even on a smooth fixed canonical source. It leaves open an existential change of witnesses on all models.

A distinct possible input for that existential problem is Haoran Zhu's Theorem 1.3. In its Definitions 1.1–1.2 the integral divisor of bounded general-fibre volume must be ample over the whole base. A polarization on a generic fibre alone supplies no such divisor. The proposition and example above do not use that theorem. [Zhu, arXiv:2610.13178](https://arxiv.org/abs/2610.13178)

No top-degree bound for all small models of an arbitrary fixed canonical source is obtained here. The base can also be a point in the original problem, when the added support is empty and the top-degree problem already includes absolute minimal-model finiteness.

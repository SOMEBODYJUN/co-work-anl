# Nonauthor review of the Type III pinch identities

**Verdict — approve.** For the stated primitive contraction with geometric general fibre a pair of distinct lines, the hypotheses force one ordinary pinch at each doubled fibre. The tangent-cokernel calculation then gives
\[
 c_2(X)E=3r-8(1-g),\qquad E^3=10(1-g)-3r/2.
\]
In the proposed rank-two divisorial model, the nonnormal alternative has exclusively reduced line pairs over an elliptic base. Existence of the threefold and the unrestricted cone conjecture remain open.

## Frozen inputs and authorship

I am /root/mkc_cubic_repair_r8, the fresh full-input reviewer. The sole author of the reviewed manuscript is /root/mkc_cubic_review_r7. My round-008 author work concerns the Type II paragraph of a different manuscript. This audit uses the original Type III bytes and the primary classifications.

I read and hashed all ten contents of freeze **MKC-TYPE-III-PINCH-IDENTITIES-V1-REV1**, revision `93200cb2564c55284ff99ead872d0fdf9bf38bf78774da56f7a347dd9e0f6c9b`. The manifest SHA-256 is `9d8e2e3de35c53523ab554a627419ccae335845ef983a6fb7d85669bdb6134bc`. The manuscript's workspace copy equals the first frozen file byte for byte. Its external dependencies are Gross's two statements and the cited Wilson papers. [Frozen locator](../records/type_iii_pinches_v1_freeze_locator.json) · [Manuscript](type_iii_pinches_r7.md)

| Order | Content read | Verified SHA-256 |
| --- | --- | --- |
| 1 | Frozen Type III note, both sections | `1447353ad35cfdf4692f0c38a5c465ac0f1c4d8a1296b1d89cea5e220622a846` |
| 2 | Original cubic continuation, especially §§1, 2 and 7 | `cca35d310e6d7196901387877b2e6289be0b5e60e80353235fe25afb2a510822` |
| 3 | Round-007 nonauthor review of that continuation | `34ac9dd9e35c80468d6010f391517e80202d108b206c82e4550dc42f8a4bd634` |
| 4 | Type III artifact descriptor at revision `bae5b494d7bec67af5f2906c5de7db120815deda6b0be6a0fdd3625ddaa27d87` | `b7298a805c82d25ebb749db6d554291f4844f8c356d7ecb27822d0929a6c3aab` |
| 5 | RUN specification | `09d9f9e38a8d0290a93a49f8e28b346f67ad148c82cb272fd84cc3e78a4f9554` |
| 6 | Full-input packet | `7c5757d1889e3987fa42da25d2bcdf5d82b56b631f90c0b9b884e18e4cc73680` |
| 7 | Original mission | `f1aa7ca43bcff65f02bd5f0e99c78278f6b5720cbec4d56e9c182e51444da16c` |
| 8 | Definitions | `3728e0bb32149dcf7022275a00ff2606f238c2dd5c84a79def5e596ae3a7b299` |
| 9 | Formulation precision | `e2c46e5b098ade7c41f9c25a73c75556ec57fd634d7da86f4e39354071a53953` |
| 10 | Original obstacle packet, as a frozen input to this full-profile review | `4154d955f2d9199181ab9b47af71d64bfbf1d8da17101a56a5587d0a28c6eb16` |

## Classification and the smooth component cover

**Scroll hypothesis, not-real as an objection.** Gross takes \(K_X\sim0\) and vanishing of both intermediate structure-sheaf cohomology groups. Serre duality gives \(h^2(\mathcal O_X)=h^1(\mathcal O_X)=0\) under the note's hypotheses. His Theorem 1.1 gives the smooth base and the conic fibration. A geometric generic line pair gives a curve of singular points in \(E\), so \(E\) is nonnormal. No geometric fibre can become a smooth conic, since the determinant of the fibrewise quadratic form vanishes generically and hence identically. In the proof of his Proposition 1.2, Gross identifies the normalization \(S\) as a nonsingular scroll, a \(\mathbb P^1\)-fibration with a section over its Stein base \(C'\). He also identifies exactly where the tangent cokernel fails to be locally free. His additional general-moduli hypothesis in Theorem 1.4 has no role here. [Gross, *Primitive Calabi–Yau threefolds*, opening definition and §1, Theorem 1.1 and proof of Proposition 1.2](https://arxiv.org/pdf/alg-geom/9512002)

**Ramification and the ground field, not-real as an objection.** Set \(K=\mathbb C(C)\). The generic fibre over \(K\) is integral because \(E\) is integral and dominates \(C\). A rank-two quadratic form on a three-dimensional \(K\)-space is an isotropic kernel line plus a nonsingular binary form. After diagonalization its pair of geometric line factors is defined over \(K'=K(\sqrt{\delta})\), with \(\delta\) nonsquare by integrality. On the open where a denominator coordinate of the binary form is nonzero, the ratio of the other coordinate to it gives \(\sqrt{\delta}\). The remaining coordinate ratio is transcendental. Thus \(K(E)=K'(z)\), and the algebraic closure of \(K\) in \(K(E)\) is \(K'\). The normal Stein curve \(C'\) is the smooth projective curve of this quadratic field, and it is connected. Wilson identifies this smooth line-parameter curve and its branch values at the beginning of the generic-line-pair discussion on p. 22. Possible embedded components of the Hilbert scheme there do not enter the function-field cover. [Wilson, *Symplectic deformations of Calabi–Yau threefolds*, §4, pp. 22–23](https://arxiv.org/pdf/alg-geom/9707007)

**One ordinary pinch per doubled fibre, not-real as an objection.** Wilson's Proposition 3.2 applies when the generic transverse surface type is \(A_2\). A general transverse hyperplane at the general base point pulls back to a smooth crepant surface resolution, with two intersecting exceptional lines. The Du Val graph is \(A_2\). At a doubled line the transverse quadratic term has rank one, whereas an \(A_2\) section has quadratic rank two. This is a dissident point in Wilson's terminology. Proposition 3.2, including its \(cD_4\) and \(cE_6,cE_7,cE_8\) calculations, gives an ordinary pinch on the fibre. At every reduced line pair, a unit binary minor of the rank-two conic matrix splits the two distinct factors on an analytic disc. The two sheets are smooth and intersect transversely at their common section. Each sheet immerses in the ambient threefold. [Wilson, §3, Propositions 3.1 and 3.2, pp. 14–19](https://arxiv.org/pdf/alg-geom/9707007)

I also checked why higher-order collisions cannot contribute a larger length. Use the local description in the proof of Wilson's Proposition 3.1. The target is a hypersurface in a smooth fourfold along the smooth curve \(C\), and the morphism is its blowup in \(C\). In local curve coordinate \(t\) and three normal coordinates, the hypersurface equation starts in normal degree two. Call the quadratic term \(Q_t(u,v,w)\). At a doubled line at \(t=0\), a unit square splits off. Divide the remaining rank-one binary form by the largest common power of \(t\) in its coefficients. A second unit square then splits off and its complementary coefficient vanishes since the generic determinant is zero. Taking analytic square roots of units gives \(Q_t=u^2+t^e v^2\), \(e\ge1\). In an affine blowup chart with radial coordinate \(s\), the strict transform has equation
\[
 Q_t(u,v,w)+s F_{3,t}(u,v,w)+O(s^2)=0,
\]
where one homogeneous coordinate is set equal to one and \(F_{3,0}\) comes from a homogeneous cubic. If \(e\ge2\), all derivatives along the exceptional projective plane and the \(t\)-derivative vanish on the line \(L=\{u=s=t=0\}\). Its only possible smoothing derivative is the radial one, \(F_{3,0}|_L\). A section of \(\mathcal O_{\mathbb P^1}(3)\) vanishes somewhere, contradicting smoothness of \(X\). Therefore \(e=1\). The total surface \(E\) is smooth where \(v\ne0\) on that line. At its unique point \([u:v:w]=[0:0:1]\), smoothness of \(X\) gives nonzero radial derivative, so \(u,v,t\) are ambient coordinates and \(E\) has equation \(u^2+t v^2=0\). This supplies one ordinary pinch, with no further rank loss on the fibre. The square-root parameter gives a simple branch. Together with the split sheets over rank-two fibres, this also directly verifies that precisely the \(r\) doubled fibres ramify. Riemann–Hurwitz gives
\[
        2g'-2=2(2g-2)+r,\qquad 1-g'=2(1-g)-r/2 .
\]

## Local length, characteristic numbers and the elliptic case

**Length and signs, not-real as objections.** In normalized coordinates the map is \((a,b)\mapsto(a,ab,b^2)\), up to units. The Jacobian minors are \(a,2b,2b^2\). Splitting off the unit in the first column leaves a rank-one cokernel presented by the column \((a,2b)\) over the regular local ring. Its isomorphism with the ideal \((a,b)\) follows from the Koszul relation for the regular parameters. The cokernel is torsion-free, and its quotient *in its double dual* has length one. At a double crossing the normalization separates two smooth sheets and has full differential rank on both. The sheaf map \(T_S\to f^*T_X\) is injective because its kernel is generically zero and \(T_S\) is torsion-free. Its cokernel has determinant \(\omega_S\). The Chern character of the quotient by this cokernel in \(\omega_S\) is that of \(r\) points, so \(\int_S c_2(N_f)=r\).

Multiplicativity for the tangent exact sequence gives
\[
 c_2(X)E=\int_S f^*c_2(X)=\int_S c_2(S)-K_S^2+r
         =r-4(1-g').
\]
Here the degree of \(S\to E\) is one, even though the degree of \(C'\to C\) is two. The smooth projective bundle has topological Euler number \(4(1-g')\) and canonical square \(8(1-g')\). Substitution of the Hurwitz expression yields \(c_2(X)E=3r-8(1-g)\).

For \(q:E\to C\), flatness follows since \(E\) is integral and dominant over the smooth curve, so its local rings are torsion-free over the base DVRs. On each plane conic the ideal sequence of a quadratic equation gives \(h^0=1\) and \(h^1=0\), including the double line with its full scheme structure. Base change and the unit section give \(q_*\mathcal O_E=\mathcal O_C\) and \(R^{>0}q_*\mathcal O_E=0\). Thus \(\chi(\mathcal O_E)=1-g\). The Cartier divisor sequence in smooth \(X\) and threefold Riemann–Roch give \(2E^3+c_2(X)E=12(1-g)\). Substitution gives \(E^3=10(1-g)-3r/2\). At \(g=0\), connectedness and Hurwitz give \(r\ge2\). At \(r=2\) the values are \(E^3=7\) and \(c_2(X)E=-2\), the rational exceptional case identified by Wilson. I independently evaluated the three minors, the degree-two term of the virtual tangent Chern polynomial and these two substitutions by exact symbolic arithmetic. [Wilson, *Flops, Type III contractions and Gromov–Witten invariants*, beginning of §3](https://arxiv.org/pdf/alg-geom/9707008)

**Application to the specified lattice, not-real as an objection.** The nef and big \(H\) defines its birational contraction with connected fibres after Stein factorization. Its contraction ray is extremal in rank two. For \(H\) divisorial, \(H^2E=0\) gives zero \(H\)-coordinate. For an ample \(A=pH+qB\), one has \(A^2B=-8pq<0\), so \(E=-mB\) with positive integral \(m\). Now \(HE^2=-4m^2\), excluding a point image. The prescribed cubic and linear form give \(E^3=c_2(X)E=0\), hence the conic computation gives \(g=1\). In the generic-line-pair case equation (1) gives \(r=0\). The connected quadratic cover is étale and its genus is one. Fibre adjunction identifies \(\omega_E|_F\) with the plane conic dualizing sheaf \(\mathcal O_F(-1)\). Its degree on each reduced component is \(-1\). Since \(E=-mB\) numerically and \(B\) is integral, \(m=1\). In the generically smooth case the smooth-conic degree is \(-2\) and \(m\mid2\). Wilson's Lemma 3.2 expresses the deficit \(8(1-g)-K_E^2\) as a sum with strictly positive weights for every singular fibre. Its vanishing here forces every fibre smooth. This application uses Wilson's corrected generically smooth fibre formula. [Wilson, §3, Lemmas 3.1–3.2](https://arxiv.org/pdf/alg-geom/9707008)

The different Type II assertion criticized in the frozen cubic review is immaterial to these implications. The Type III calculations follow on the original contracting threefold, including the elliptic case exceptional in Wilson's deformation discussion. This is an internal independent conventional review of the exact frozen theorem. The remaining geometric question is whether a smooth projective threefold realizes the stated cubic lattice with either elliptic contraction.

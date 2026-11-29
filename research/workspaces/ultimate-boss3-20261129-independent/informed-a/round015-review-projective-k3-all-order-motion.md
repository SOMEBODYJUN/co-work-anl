# Round 015 · Nonauthor review of embedded K3 motion and fourfold nonvanishing

I approve the three mathematical assertions in the frozen R12 artifact. The review concerns the projective surface and fourfold over \(\mathbf C\) in I12, lines 5–11 and 220–228. The author is `/root/boss3_independent_r012`. I am `/root/boss3_absolute_r015`, a fresh directed reviewer who authored none of I7–I12. This is an internal mathematical review of the frozen proof.

| Assertion | Verdict on the frozen bytes |
|---|---|
| For an arbitrary finite normal zero scheme in the stated Picard-generator setting, a first regular failure at \(k\) has \(b^2\in I,\ b^3\in I^2\) at every point. Its free thickening exists on the whole punctured surface through \(3k-2\). | Approved. The obstruction class of the actual preceding free thickening yields a simultaneous reciprocity relation. Two applications of projective interpolation at the critical order suffice. |
| If all factors of the normal zero scheme have length one or two, the actual Hilbert scheme is smooth at the surface of dimension \(2+A\cdot A/2\). Every compatible embedded jet lifts. | Approved. The local double-point calculation rules out a regular failure on any component, even with other nonreduced components present. Formal arcs span every tangent direction individually. The completed local ring is a power series ring and the family has a reduced algebraic curve of distinct members. |
| On this moving branch with \(\rho(X)=2,\ q(X)=0,\ \nu(L)=2,\ L\) nef Cartier and \(L|_S\equiv0\), some positive power of the specified \(L\) has a section. | Approved. The moving family sweeps a prime divisor of the necessary numerical class. Clearing its positive rational proportionality and the torsion of one bundle gives the exponent. |

The complete embedded quartic formula, including changes of the prescribed quadratic and cubic coefficients, and the CY4 and indicated Picard trace comparisons are checked below. The additional current and multiplier-ideal estimates in I12 lines 230–238 have their earlier candidate status. They supply no premise for these approvals. The full absolute and relative Morrison–Kawamata A+B+C, in arbitrary dimension and with the original formulation bridges, remains **OPEN**.

## 1. Frozen inputs and exact scope

The run is `ultimate-boss3-20261129-independent`. The freeze is `BOSS3-PROJECTIVE-K3-ALL-ORDER-DOUBLE-POINT-MOTION-R12` at revision `580b2c8c453d6936d46e339930d05214ce04d9f74ef38642b035fb6dbb52200f`. The artifact revision is `b9e355b278b2adcef16890dfea7f393e0b29756e84f9fccd6a24a2aafd1a1b2f`. The 13 content references all matched their declared full-file digests. The working I12 and immutable note are byte-identical. In the table I7–I12 designate `research/workspaces/ultimate-boss3-20261129-independent/independent/roundNNN.md`. Sections below reconstruct the bearing claims afresh. The other candidates referenced for background retain their own status.

| Frozen material | Bytes | SHA-256 of the full file | Substantive reading and use |
|---|---:|---|---|
| Freeze wrapper | 3,582 | `ff11004b663bb29da483524df0acb607d31fb6cd893478f7585405e3d577841e` | Lines 1–75, identities, state, binding of all thirteen references |
| I12 working file and frozen artifact note | 49,472 each | `9b78278903864cc6228a4758161495dd8433ff980fe2a15ec62490d0983791b2` | Lines 1–244, with 13–208, 212–228 reconstructed, 230–244 read for scope |
| I11 | 46,219 | `a6ae0b6d205a717e5dd9f593083f970bd1cccf5cb27f616fdb092531fb8672ae` | Lines 7–117, 119–165, 167–209, 211–235. The first three sections distinguish graphs, a conditional full-socle computation and the initial global free orders. The Picard filtration and ambient consequences have separate inputs. |
| I10 | 45,859 | `72522f2571feacc3865e9a608790e5513b9574059f295016ca29612b8ba30f00` | Lines 5–198, 200–219, 237–251. Finite pairing, nonsplit source, actual \(\operatorname{Ext}\) comparison, projective interpolation, cohomology and motion. |
| I9 | 42,248 | `bbcb6f430209bcd1e8bb271dd078ff2e2048eb74b5eca75e2def222aa7e794bd` | Lines 5–37, 93–145, 149–161, 191–211. Normal bundle, primitive middle cohomology, local cubic, ideal chart, genuine curve motion and distinct metric proposals. |
| I8 | 54,974 | `454ba26e0a51d9ac03a2807f62c264106d5e521e6c3aad1f8dbf3951bd4c3904` | Lines 1–19, 144–161, 248–254. The earlier cluster and metric questions motivated the null K3. The current hypotheses specify \(S\) and its normal span directly. |
| I7 | 45,607 | `85f1c3112b363ea31a9894a939c053993758a26d5f487b6d3a8962802a574c10` | Lines 3–28, 62–104. Actual divisor face, numerical-to-linear passage, incidence argument, distinction between divisor rank and codimension-two generation. |
| Immutable artifact JSON | 2,848 | `f77610e2829932c37980aac6da6c2f35663623b4c5a6383472ba7cdb02898b3d` | Lines 1–43, statement, author, evidence and note |
| Run spec | 1,812 | `01d2e046af41ca8825b59df8dc936418844c9fb40098acc1930bc7abf8bafae5` | Lines 1–35, parent contract |
| Full packet | 11,484 | `7c5757d1889e3987fa42da25d2bcdf5d82b56b631f90c0b9b884e18e4cc73680` | Lines 1–55, complete mission, both definitions, scope and empty initial graph |
| Original mission | 3,273 | `f1aa7ca43bcff65f02bd5f0e99c78278f6b5720cbec4d56e9c182e51444da16c` | Lines 1–108, absolute and relative A+B+C |
| Fixed definitions | 3,900 | `3728e0bb32149dcf7022275a00ff2606f238c2dd5c84a79def5e596ae3a7b299` | Lines 1–34, effective cones, group images, rational hull and relative conventions |
| Formulation precision | 1,771 | `e2c46e5b098ade7c41f9c25a73c75556ec57fd634d7da86f4e39354071a53953` | Lines 1–23, ordinary stabilizers and Cartier-space problem |
| Obstacle packet | 10,875 | `4154d955f2d9199181ab9b47af71d64bfbf1d8da17101a56a5587d0a28c6eb16` | Lines 1–36, same original text and source refs, scope of the original line |

The directed dispatch is 7,539 bytes, SHA-256 `90960549bf7314917a86815a116293c99a0725fa89262b21c0e71fd64e301e82`. The external source ranges and their independently retrieved text digests are in §10.

## 2. The normal sequence and the entire obstruction algebra

Let \(S\subset X\) be the given smooth K3 surface in the smooth connected projective fourfold with a volume form. The embedding is regular of codimension two. From adjunction \(\det N=K_S\otimes K_X^{-1}|_S=\mathcal O_S\). The self-intersection formula gives \(\int_S c_2(N)=[S]^2=0\). A pair of generically independent global sections of \(N\) would have a nonzero constant determinant on \(S\). It would give \(N=\mathcal O_S^2\) and \(h^0(N)=2\). Here the given saturated line contains all global sections and is the ample generator \(A\). A saturated rank-one subsheaf of a vector bundle on a smooth surface is reflexive by the depth lemma, hence invertible. Its rank-one quotient is torsion free. Taking a determinant against the embedding \(v:A\to N\) identifies the quotient with \(I_P A^{-1}\) and gives
\[
 0\longrightarrow A\longrightarrow N\longrightarrow I_P A^{-1}\longrightarrow0.
\]
In a frame the determinant sends \((x,y)\) to \(fy-gx\) for \(v=(f,g)\). Saturation excludes any common divisorial factor. At a zero this is a parameter ideal in a two-dimensional regular local ring, hence a regular sequence with its usual single Koszul syzygy. Put \(n=A\cdot A\). The Chern class formula \(\int c_2(N)=-n+\ell(P)\) gives \(\ell(P)=n\). Kodaira vanishing, \(K_S=\mathcal O_S\), Serre duality and positivity give \(H^1(A^{\pm j})=H^0(A^{-j})=H^2(A^j)=0\) for \(j>0\). Thus \(V=H^0(N)=H^0(A)\) has dimension \(2+n/2>2\). The two exact sequences identify
\[
 E=H^1(S,N)\simeq H^1(S,I_P A^{-1})\simeq H^0(P,A^{-1}|_P).
\]
In particular \(\dim E=n\), also given by \(\chi(N)=4,\ h^2(N)=h^0(N)\).

The regular section \(v\) of \(N A^{-1}\) gives the dualizing line \(\omega_P=(K_S\det(N A^{-1}))|_P=A^{-2}|_P\). The twisted Koszul resolution of \(A^{-1}|_P\) has terms \(A,N^*,A^{-1}\) in degrees \(-2,-1,0\). Volume identifies the middle term with \(N\). Dualizing this resolution with the surface dualizing complex and taking cup products compares its middle-term exterior product with multiplication of two finite numerators into \(\omega_P\). The degree-zero hypercohomology identification with \(H^1(N)\) above takes the Serre form to \(\pm\operatorname{Tr}_P(uu')\). Explicitly the determinant lifts of \(u\) on \(D(f),D(g)\) are \((0,u/f)\) and \((-u/g,0)\). Their difference is \(uv/(fg)\). The paired Čech–Koszul fraction has numerator \(uu'\). The common orientation and dualizing frames account for the sign and local units. The trace is the duality trace, which on \(\mathbf C[[z,w]]/(z,w^2)\) in the coordinate volume frame reads the coefficient of \(w\). Perfectness holds on each complete Artin algebra.

Let \(U=S\setminus\operatorname{Supp}P\) and \(M=A^{-d}\), \(d>0\). The localization sequence and \(H^1(S,M)=0\) give
\[
 0\longrightarrow H^1(U,M)\xrightarrow{\partial}
 \bigoplus_p H^2_p(S,M)\xrightarrow{\iota}H^2(S,M).
 \tag{R1}
\]
This complex is exact at the first two nonzero terms. For a finite subscheme \(Z\) supported on those points the \(I_Z\)-annihilated part of the middle term is dual to \(H^0(Z,(K_S M^{-1})|_Z)\). To see the global map, use the direct limit of \(\operatorname{Ext}^2_S(\mathcal O_{Z_j},M)\) over powers of an ideal supported at the punctures. Serre duality makes each finite term the dual of \(H^0(Z_j,(K_S M^{-1})|_{Z_j})\). The transition maps are dual to the surjective restrictions between finite schemes. The map into \(H^2(S,M)\) is dual to global restriction by functoriality with respect to \(\mathcal O_S\to\mathcal O_{Z_j}\). A functional killed by \(I_Z\) factors through \(Z\), also for non-Gorenstein \(Z\). In local volume and line frames over \(R=\widehat{\mathcal O}_{S,p}\),
\[
 H^2_{\mathfrak m}(R)=R_{fg}/(R_f+R_g),\qquad
 [u/(fg)]=0\ \Longleftrightarrow\ u\in(f,g).
\]
The colon identity \(((f^{j+1},g^{j+1}):(fg)^j)=(f,g)\) follows by cancelling nonzerodivisors successively modulo powers of the other generator. All fractions with denominator \(fg\) are killed by \(I=(f,g)\), and their dimension \(\ell(R/I)\) equals that of the \(I\)-annihilated subspace by finite duality. Globally the simple numerators for \(M\) have line \(\omega_P A^{-d}|_P\). Multiplication of a supported class by a local germ means precomposition of the functional with multiplication by that germ. Completion gives the same supported module since each of its elements is killed by a power of the maximal ideal. This proves the sign-independent local tests and the precise global reciprocity used below.

## 3. Actual thickenings, changing source surfaces and Čech descent

A regular mapped order \(m\) consists of a thickening with central surface \(S\), local structure algebra \(\mathcal O_{S_i}[t_i]/(t_i^{m+1})\), conormal \(A^{-1}\), and a morphism to \(X\) restricting to the inclusion and having first normal derivative \(v\). On \(U\) an embedded curvilinear thickening with that first derivative is called a free order. Its normal parameter is unmarked, and over \(U\) one may also regard its successive transverse coefficients as sections of the successive point blowups in each transverse formal plane. An embedded Hilbert order \(m\) is a flat closed subscheme of \(X_{B_m}\) for \(B_m=\mathbf C[\epsilon]/(\epsilon^{m+1})\). For this third object the parameter of the base ring and the given lower family are fixed. Its surface coordinates can change on overlaps.

Choose smooth affine charts with étale surface coordinates and two regular normal coordinates. Such coordinates can be taken étale on \(X\) at every point of \(S\). Formal lifting on the affines or completion along \(S\) gives the same finite jets. The first source exists by lifting \(v\) locally along \(T_X|_S\to N\). Differences are tangent fields with the required line twist. They define the base part of the first source transitions, whose cocycle law follows from their differences. If \(D\) denotes the tangent sheaf of the first source **restricted to the central surface in the sense of derivations to \(\mathcal O_S\)**, its local basis is \((\partial_z,\partial_t)\). It has exact rows
\[
 0\to T_S\to D\to A\to0,\qquad
 0\to T_S\to T_X|_S\to N\to0 .
\]
The first derivative is the identity on \(T_S\) in these rows and \(v\) on the quotients. Equivalently \(D\simeq T_X|_S\times_N A\). It injects **as a sheaf** into \(T_X|_S\) with cokernel \(I_P A^{-1}\). Its fiber map may lose rank at a zero of \(v\). All subsequent cancellation takes place in sheaves of regular sections. Neither row requires a global splitting.

For \(m\ge2\) fix a mapped order \(m-1\). Lift local maps and local source transitions arbitrarily one order. Smoothness of target charts supplies the maps. Smooth local surface algebras permit the lifts of their base coordinates, and lifting the fiber generator in its ideal with invertible linear coefficient gives an isomorphism of the two truncated source algebras. Last-order changes of maps take values in \(T_X|_S\otimes A^{-m}\). Last-order source automorphisms over the previously fixed source take values in \(D\otimes A^{-m}\). These changes consist of an arbitrary derivation of the surface coordinates and a change of the parameter, both times \(t^m\), with the triangular first source transition. The group law is additive because \(m\ge2\). The discrepancy on a double overlap is a last-order target derivation. On a triple its coboundary equals the image of the triple defect of the chosen source transitions. Projection therefore gives a cocycle with coefficient \(I_P A^{-m-1}\). Changing local map lifts adds a coboundary in that sheaf. If the class is zero, lift a correcting cochain locally through the surjection from \(T_X|_S A^{-m}\) and modify the maps. The leftover discrepancies lift uniquely to the source derivative image. After modifying the transitions, their triple defects vanish by the injectivity just proved. Conversely actual gluing gives zero. This yields the exact obstruction
\[
 \beta_m\in H^1(S,I_P A^{-m-1})\simeq H^0(P,A^{-m-1}|_P).
 \tag{R2}
\]
The line includes the \(m\) inputs in \(A\) and the determinant input \(v\). The connecting description of (R2) makes the restriction to \(U\) a coboundary. Consequently a fixed regular order \(k-1\) always has a free successor on all \(U\), even when \(\beta_k\ne0\). Over a puncture the transverse change relative to a fixed regular local lift is a regular function on \(D(f)\cup D(g)\), hence in \(R\), representing \(\beta_{k,p}\bmod I\). Changing the regular lift adds an element of \(I\).

For **any** fixed previous free order on \(U\), the same argument with \(P\) deleted gives an obstruction \(e_m\in H^1(U,A^{-m-1})\), independent of the trial maps. On \(U\) a unit component of \(v\) gives an invertible normal coordinate, so a mapped order there is genuinely an embedded thickening up to unique source identification. Local extensions exist. Global ones, when they exist, differ modulo the source by \(H^0(U,A^{-m-1})=H^0(S,A^{-m-1})=0\), by Hartogs. In blowup coordinates at a generic section this is the usual choice of a new coefficient of a transverse graph. The argument uses the embedding and is valid on the entire fixed open \(U\). Localizing \(e_m\) at \(p\) means restricting to the punctured spectrum and applying its Čech boundary. This is its \(p\)-component in (R1) by the naturality of restriction and localization. Thus computing those components in the completed ring detects the actual global extension problem.

For explicit coordinates write an ambient transition as \((B(z,x),C(z,x))\), with \(B(z,0)=\phi(z)\), \(C(z,0)=0\). A normalized regular chart is \((z,Y_i(z,t))\), obtained by inverting its surface coordinates modulo the nilpotent ideal. The full matching equation is
\[
 C(z,Y_i(z,t))=Y_j\bigl(B(z,Y_i(z,t)),T_{ji}(z,t)\bigr).
 \tag{R3}
\]
Here \(T_{ji}=\sum_{s\ge1}\theta_s(z)t^s\) has invertible first coefficient in the pertinent frame. At any fixed order \(m\) set \(d_\ell=[t^\ell](B(z,Y_i)-\phi)\). With \(Y_j=\sum_{q\ge1} y_{j,q}t^q\), the degree-\(m\) coefficient on the right is the sum of
\[
 \frac{D^a y_{j,q}(\phi)[d_{u_1},\ldots,d_{u_a}]}{a!}
       \theta_{s_1}\cdots\theta_{s_q},
 \qquad \sum u_i+\sum s_i=m,\quad u_i,s_i\ge1.
\]
The case \(a=0\) takes the value \(y_{j,q}(\phi)\). On the left sum \(C_r(Y_{i,u_1},\ldots,Y_{i,u_r})\) over ordered positive indices with sum \(m\), using divided Taylor coefficients. The analogous \(B_r\) give the \(d_\ell\). This includes all base derivatives, lower transition coefficients and mixed terms. The triangular linearization of the ambient overlap has blocks \(d\phi,B_1,0,C_1\). At its final varying coefficient (R3) is exactly the derivation calculation above. Inside one completed ambient chart both normalized puncture parametrizations use the **same** \(z\). Their matching then involves ordinary formal inversion in the single fiber variable. Passing between different ambient charts still uses (R3).

## 4. The embedded quartic and the fixed-determinant CY4 comparison

For a fixed embedded jet write its graph \(u_i(z,\epsilon)=a_i\epsilon+h_i\epsilon^2+j_i\epsilon^3\) using the local ambient base. These coordinates describe a general embedded deformation, including a nonconstant deformation of the abstract surface. At degree four with zero fourth local trials the normal discrepancy is
\[
 M_{ji}=[\epsilon^4]\big(C(z,u_i)-u_j(B(z,u_i),\epsilon)\big).
 \tag{R4}
\]
Put \(a=a_i,\ h=h_i,\ j=j_i\) and
\[
 d_1=B_1(a),\quad d_2=B_1(h)+B_2(a,a),\quad
 d_3=B_1(j)+2B_2(a,h)+B_3(a,a,a).
\]
The left term in (R4) is \(2C_2(a,j)+C_2(h,h)+3C_3(a,a,h)+C_4(a,a,a,a)\). The subtracted term is
\[
 Da_jd_3+D^2a_j[d_1,d_2]+\tfrac16 D^3a_j[d_1,d_1,d_1]
 +Dh_jd_2+\tfrac12D^2h_j[d_1,d_1]+Dj_jd_1 .
\]
Both are ordinary coefficients of the composition, including its surface-base part. Change \(h_i\) by \(\nu_i\) and \(j_i\) by \(\eta_i\), requiring that the two truncated families separately glue. Then \(\delta d_2=B_1(\nu_i)\), \(\delta d_3=B_1(\eta_i)+2B_2(a,\nu_i)\). The ambient contribution changes by \(2C_2(a,\eta_i)+2C_2(h,\nu_i)+C_2(\nu_i,\nu_i)+3C_3(a,a,\nu_i)\). The subtracted contribution changes by
\[
 Da_j\delta d_3+D^2a_j[d_1,\delta d_2]+Dh_j\delta d_2+
 D\nu_j(d_2+\delta d_2)+\tfrac12D^2\nu_j[d_1,d_1]+D\eta_jd_1 .
\]
This verifies the changes for an arbitrary actual lower graph in I12 lines 59–83. In particular a choice at degree three with a changed degree two need only satisfy its own changed compatibility. Since all lower discrepancies vanish, the triple relation transports the last discrepancy by the linear normal transition. A changed order-four base coordinate acts on a graph with normal part of order at least one, producing order at least five. Adding fourth vectors \(q_i\) thus changes (R4) by \(C_1 q_i-q_j\circ\phi\). A graph reparametrized within an ambient chart has the same ideal when expressed back over its ambient base. An external change of \(\epsilon\) with nonidentity lower coefficients produces a different prescribed jet, which the calculation treats separately.

Local trial graphs exist over an infinitesimal extension because the embedding is regular and both varieties are smooth. Hence (R4) represents the actual obstruction in \(H^1(N)\). Project by \(\det(v,-)\). The unique primitives for the projected cocycle as an \(A^{-1}\)-coboundary exist by \(H^1(A^{-1})=H^0(A^{-1})=0\). The two vanishings give existence and uniqueness, respectively. Their common residue modulo \(I_P\) is the element of \(E\) in §2. Changing a fourth trial alters its primitive by an element of \(I_P A^{-1}\). This establishes the formula before deciding whether its residue vanishes.

For the form on the actual Hilbert obstruction space, set \(J=I_{S/X}\), \(F=\mathcal O_S\), and take the surjective pair \(\mathcal O_X\to F\). These are the \(\mathrm{PT}_{-1}\) pairs in Bae–Kool–Park (BKP). The quotient and its kernel identify the flat pair families with the Hilbert families in a neighborhood of this point. The Chern character of a flat perfect family on fixed \(X\) is locally constant, so the fixed-character condition includes the entire local Hilbert functor. The pair complex is quasi-isomorphic to \(J\) in degree zero. It is perfect on smooth \(X\), has rank one and double dual \(\mathcal O_X\). An endomorphism extends as a scalar to \(\mathcal O_X\), and \(H^0(X,\mathcal O_X)=\mathbf C\). Negative self-Exts vanish. Its determinant is \(\mathcal O_X\), with the natural frame on the complement of \(S\) extending across codimension two. In a flat Artin deformation of the inclusion, the determinant of the relative perfect ideal has the same frame off \(S\). The extension of that frame and its inverse also follows by depth at least two along \(S\) for \(\mathcal O_X\otimes B\), locally a finite sum as an \(\mathcal O_X\)-module, and for its invertible twists.

BKP Theorem 3.19 gives the open embedding of these *classical spaces*, including their infinitesimal structures. Its proof checks lifting on local Artinian algebras in Proposition 3.22, then universal injectivity and étaleness. Remark 3.24 specifies the derived enhancement used here, with tangent complex \(R\operatorname{Hom}_X(J,J)_0[1]\). The other derived enhancement via pairs is distinguished there. The identity summand \(R\Gamma(\mathcal O_X)\to R\operatorname{Hom}(J,J)\) splits the trace since its composite is multiplication by rank one. Serre–Yoneda duality pairs the scalar summand orthogonally to the trace-free one. This handles \(H^1(\mathcal O_X),H^2(\mathcal O_X),H^3(\mathcal O_X)\) of any dimension. BKP §1.4 only requires a smooth projective fourfold and a trivialization of its canonical line.

In BKP (80)–(85), removing the scalar summand yields the triangle
\[
 R\operatorname{Hom}(J,\mathcal O_S)\longrightarrow
 R\operatorname{Hom}(J,J)_0[1]\longrightarrow
 R\operatorname{Hom}(\mathcal O_S,\mathcal O_X)[2]\longrightarrow .
\]
Their (82) is the edge map \(H^1(N)\to\operatorname{Ext}^1_X(J,\mathcal O_S)\) followed by its boundary into \(\operatorname{Ext}^2_X(J,J)_0\). Codimension-two Koszul gives the two nonzero local Ext sheaves \(N,\bigwedge^2 N\) for the first complex in degrees zero and one. The corresponding extra terms \(H^i(K_S)\) in (84) and (85) map isomorphically to one another by the fundamental local isomorphism. This gives precisely \(H^1(N)\) in the middle trace-free group. Proposition 4.24(1) proves isometry. Its trace argument compares the analogous boundary for \(\mathcal O_S\) by adjunction, then uses cyclic invariance of the Yoneda trace. Thus the entire \(n\)-dimensional quadratic space in §2 is the one used in BKP.

A specific obstruction vector must also be carried by that comparison. For a small extension \(B'\to B\) with one-dimensional kernel \(T\) annihilated by the maximal ideal, let \(J_B\) be the given ideal over \(B\), and \(J'\) its inverse image in \(\mathcal O_{X_{B'}}\). The quotient-lifting obstruction is the extension
\[
 0\longrightarrow \mathcal O_S\otimes T
 \longrightarrow J'/(J\otimes T)\longrightarrow J_B\longrightarrow0
\]
of modules on \(X_B\), because multiplying \(J'\) by the kernel gives \(J\otimes T\). Splittings amount locally to flat quotient lifts. Their differences are the normal graph discrepancies. Compose with \(0\to J\otimes T\to\mathcal O_X\otimes T\to\mathcal O_S\otimes T\to0\). To compare the resulting two-extension with the obstruction for the complex, choose a locally free sheaf \(D'\) surjecting to \(J'\) on the projective thickening and let \(K'\) be the kernel of \(D'\to J_B\). Tensor \(0\to K'\to D'\to J_B\to0\) down to \(B\). Its left Tor term is \(J\otimes T\) by \(B\)-flatness of \(J_B\). The induced maps from \(K'\) to \(\mathcal O_X\otimes T\) and \(D'\) to \(J'\) define a map of this two-extension to the splice, identity on the end terms up to the common sign convention. This is the boundary of the first two cohomology terms of the derived restriction of \(J_B\), the complex obstruction of Huybrechts–Thomas. The flatness of \(J_B\) identifies its Ext group against a kernel-supported sheaf with the corresponding central-fiber group. The determinant extends, so its trace component vanishes. BKP Remark A.18 makes this equality for flat lci Hilbert families over small Artin extensions explicit using the standard obstruction theory (52). It is stronger evidence for the specific comparison than a dimension count. [BKP, §§3.3–4.6 and Remark A.18](https://arxiv.org/html/2208.09474v2) · [Huybrechts–Thomas, Corollary 3.4 and (4.5)](https://arxiv.org/html/0805.3527v2)

In the proof of BKP Theorem 4.6 before (69), Brav–Bussi–Joyce Theorem 5.18(ii) gives a minimal weak Darboux chart for this enhancement. On a smooth base \(W\) the actual scheme is the zero scheme of a section \(K\) of an orthogonal bundle. The inner product satisfies \(Q(K,K)=0\) identically, \(dK(0)=0\), and its central middle fiber is the trace-free Ext group with the foregoing pairing. The chart construction applies here independently of the additional semiregularity used later in the proof of Theorem 4.6. For a given lower Hilbert jet, extend its coordinates into the smooth base to a formal arc. The first outstanding coefficient of \(K\) is its obstruction under (52) and the checked comparison. If it occurs at order \(k\), the coefficient of order \(2k\) of \(Q(K,K)\) is its square for \(Q(0)\), even for a varying orthogonal matrix. Minimality removes any dependence on choosing the highest coordinate of the chart lift. [Brav–Bussi–Joyce, Example 5.16 and Theorem 5.18](https://arxiv.org/pdf/1305.6302)

To compute that vector, fix a regular order \(k-1\) and \(\sigma\in V\). Construct a graph \(t_i=\epsilon\sigma_i(z)+\cdots\) through this order inside the mapped source. At each step the mismatch in the highest fiber term transforms as \(A\). The order-\(j\) change in the induced surface base affects an order-one graph only from \(j+1\). Triple identities give a cocycle and \(H^1(A)=0\) gives the correction. The maps of these graphs into \(X_{B_{k-1}}\) are embeddings because their ambient base coordinates are invertible modulo the nilpotent maximal ideal. Over different charts they can describe a varying surface. Substitute into the regular order-\(k\) trial discrepancies. Their last terms are multiplied by \(\epsilon^k\sigma_i^k\). Fiber corrections at this order contribute in \(v(A)\), and source base corrections contribute in \(T_S\). Multiplication by \(\sigma^k\) gives a morphism of the two restriction sequences defining (R2) and \(E\). Its resulting embedded obstruction is \(\beta_k\sigma^k|_P\). More generally, below order \(k\) every tangent has a graph through \(k-1\), so every earlier homogeneous term of a minimal \(K\) vanishes, successively by evaluating its first proposed nonzero homogeneous term on all tangents. The leading vector then depends only on the first tangent for any compatible lower graph. Consequently
\[
 \operatorname{Tr}_P\bigl(\beta_k^2 \sigma^{2k}|_P\bigr)=0\quad(\sigma\in V).
 \tag{R5}
\]
Characteristic-zero polarization tests \(\operatorname{Sym}^{2k}V\). Section 5 identifies its evaluation image with all \(H^0(P,A^{2k}|_P)\). This gives \(\beta_k^2=0\) on the **whole** finite scheme. The free construction in §6 gives an independent route to the same square constraint, with no use of the CY4 pairing.

## 5. Projective interpolation with scheme multiplicities

Let \(Z\) minimally fail restriction of \(dA\), and put \(l=\ell(Z)\). Passing to such a subscheme is justified by minimal length among all failing subschemes of the chosen finite scheme. Any proper subscheme has shorter length. With \(k'=l-1\), Knutsen Proposition 3.1 applies to *any* such \(Z\), nef big \(dA\), and \(K_S=\mathcal O_S\). It constructs a rank-two bundle with section scheme \(Z\). When \(d^2n\ge4(l-1)\), Lemma 3.6(ii),(ix) supplies an effective divisor \(D\) containing \(Z\) with \(dA\cdot D\le2l\). Equality requires \(dA\equiv2D\) and \(d^2n=4l\). Because \(Z\) is nonempty, \(D=tA\) with \(t\ge1\) integral. Thus \(dtn/2\le l\). This is the Beltrametti–Francia–Sommese construction in the form used by Knutsen. [Knutsen v2, Proposition 3.1 and Lemma 3.6(ii),(ix), pp. 6 and 8](https://arxiv.org/pdf/math/0008169)

* For \(d\ge3,\ l\le n+1\) the hypothesis follows from \(d^2n\ge9n\ge4(l-1)\). The bound would give \(3n/2\le n+1\), impossible for \(n\ge4\). Evaluation on every scheme of length at most \(n+1\) is surjective.
* For \(d\ge2,\ l<n\) one has \(d^2n\ge4n>4(l-1)\), but \(dtn/2\ge n\). This covers every finite scheme of length at most \(n/2\), in particular at \(n=4,\ d=2\).
* For \(d=1,\ l\le2\), \(n\ge4(l-1)\). Equality in \(tn/2\le2\) can only occur at \(n=4,\ t=1,\ l=2\). It would force \(A\equiv2D\), impossible. Evaluation on length one and two proves very ampleness.

For each support point \(p\), every nonzero linear functional on \(I_{P,p}/\mathfrak m_p I_{P,p}\) gives a sheaf quotient \(I_P\to k(p)\). Its kernel \(J_p\) is an ideal defining a scheme of length \(n+1\), since \(I_P/J_p=k(p)\). Surjectivity for \(3A\) on this larger scheme lifts every value in the one-dimensional kernel of its restriction to \(P\). These lifts are global sections of \(I_PA^3\) escaping the chosen hyperplane at \(p\). Nakayama then gives generation at \(p\). Arbitrary germs over several supports are realized later by the distinct interpolation on \(Q_\beta\), as required in §7. Evaluation in degree \(d\ge3\) on \(P\) uses precisely its length \(n\).

Saint-Donat Theorem 6.1(ii) gives projective normal generation of \(A\) because its complete linear system is base-point-free and defines an embedding. The proof restricts to a smooth canonical hyperplane section, uses generation there, and lifts by the hyperplane exact sequences. Since \(2k\ge4\), this and the first bullet show that (R5) tests every section on \(P\), in the dualizing weight \(\beta_k^2\in\omega_P A^{-2k}|_P\). [Saint-Donat, *Projective Models of K-3 Surfaces*, pp. 623–626](https://doi.org/10.2307/2373709)

The separate projected calculation in I12 line 126 uses \(n\ge8\) and **reduced** complement \(T\) of one double. Here the embedded K3 is cut out by quadrics by Saint-Donat Theorem 7.2. The exceptional elliptic class of degree three and the exceptional genus-two plus rational divisor configuration are excluded by the rank-one lattice with generator square at least eight. There is also no line, since every integral effective divisor has \(A\)-degree a positive multiple of \(n\). In coordinates \(x_0,W=H^0(I_p A)\), a quadric containing \(S\) has form \(x_0\ell+Q_2(W)\). If every possible \(\ell\) vanished at \(t\in T\), each such quadric would vanish on the whole line \(pt\). Indeed the restriction of the quadratic to that line has a double zero at \(p\) and a zero at \(t\). A general linear combination therefore supplies one \(\ell\) that is a unit at every point of the finite \(T\). Replacing each \(x_0\ell\) by a \(W\)-quadratic shows \(\ell^3\operatorname{Sym}^3V\subset\operatorname{Sym}^6W\) in the section ring. Generation and degree-three interpolation give full degree-six evaluation on \(T\). Higher degrees follow by the same \(\ell\). At the endpoint \(n=8\) one can also apply Knutsen directly to length three. Indeed \(A\) separates length-three schemes since \(8/2>3\). Projection from \(p\) separates the six reduced points of \(T\). Products of five linear forms isolate each of them, and a form invertible on \(T\) raises the degree to six. This projected calculation checks the earlier comparison. The main double-point proof uses the simultaneous scheme interpolation of §7 for every \(n\ge4\).

## 6. Curved reversion and the actual free jets

Fix **any** regular mapped order \(k-1\) with a failed regular successor, \(k\ge2\). Work at one \(p\) and take its arbitrary regular local prolongation over the fixed ambient surface coordinates \((z_1,z_2)\). Write the normal pair as \((a(t),c(t))\), with \(F=a'\), \(G=c'\), \(F(0)=f,\ G(0)=g\). This prolongation is a trial. Its higher coefficients may be chosen freely in \(R\). The actual preceding global free order restricts to an embedded thickening over each of the two affine puncture charts. Since \(f\) is invertible on the first chart one can normalize \(x=a(t)\). Since \(g\) is invertible on the second one can normalize \(y=c(s)\). The remaining coordinates are
\[
 y=c(t)+H_f(t)/F(t),\qquad x=a(s)-H_g(s)/G(s),
 \qquad H_f,H_g=O(t^k).
 \tag{R6}
\]
This normalization uses a unique fiber change once the ambient base is held fixed. Dividing individual coefficients uses \(R_f\) or \(R_g\) only on its own chart. At the known free order \(k\) the transverse coefficient on the two charts agrees in \(R_{fg}\). Its value \(b\in R_f\cap R_g=R\) is the representative in (R2).

I derive the general coefficient with an auxiliary scalar \(\lambda\). Put \(y=c(s),\ u=c(t)\), \(q=(H_f/F)\circ c^{-1}\), and \(p_0=a\circ c^{-1}\) over \(R_{fg}\). Write \(y=u+\lambda q(u)\) and \(P_\lambda(y)=p_0(u)\). For every Laurent monomial \(\psi(y)\),
\[
 \operatorname{res}_y \psi(y)P_\lambda(y)\,dy
 =\operatorname{res}_u p_0(u)\psi(u+\lambda q(u))(1+\lambda q'(u))\,du.
\]
For \(l\ge1\) the right-hand coefficient of \(\lambda^l\) is the residue of
\(p_0(\psi^{(l)}q^l/l!+\psi^{(l-1)}q^{l-1}q'/(l-1)!)\).
This is the derivative of \(\psi^{(l-1)}q^l/l!\) times \(p_0\). Integration by parts first moves one derivative to \(p_0\), then transfers the remaining \(l-1\) derivatives from \(\psi\). Thus
\[
 [\lambda^l]P_\lambda(y)=\frac{(-1)^l}{l!}
       (d/dy)^{l-1}(p'_0 q^l).
\]
The test monomials determine the series. As \(q\) has order \(k\ge2\), only finitely many terms occur at any specified degree. Taking \(\lambda=1\) in \(G(s)(p_0(y)-P_\lambda(y))\), using \(p'_0=F/G,\ d/dy=G^{-1}d/ds\), gives exactly
\[
 \mathcal T(H)(s)=
 \sum_{l\ge1}\frac{(-1)^{l+1}G}{l!}
       (G^{-1}\partial_s)^{l-1}\!\left(\frac{H^l}{F^{l-1}G}\right).
 \tag{R7}
\]
This derivation also works with extensions of finite local trials. None of \(F,G,H\) has been treated as constant. For matching so far, \(\mathcal T(H_f)\equiv H_g\) through the degree of the given global free order. To test the next degree \(m\), choose arbitrary extensions locally and solve the \(y\)-coordinate relation on \(D(fg)\). The remaining \(x\)-discrepancy has coefficient \((H_g-\mathcal T(H_f))_m/g\), up to orientation. Taking its determinant with \((f,g)\) gives the difference itself up to sign. The free choices \(H_{f,m},H_{g,m}\) contribute elements of \(R_f+R_g\). It follows from (R1) and §3 that \([s^m](\mathcal T(H_f)-H_f)\) in \(D_R=R_{fg}/(R_f+R_g)\) computes the \(p\)-component of \(\partial e_m\), with one chosen sign. This is the point where using the same ambient base on both puncture charts matters.

The term indexed by \(l\) starts in degree at least \(lk-(l-1)\). The linear term equals \(H\), and the quadratic term is \(-\tfrac12\partial_s(H^2/(FG))\). The cubic term is
\[
 \tfrac16\partial_s\!\left\{G^{-1}\partial_s\bigl(H^3/(F^2G)\bigr)\right\}.
\]
Its leading coefficient at \(3k-2\) is
\(D_k b^3/(f^2g^2)\), \(D_k=k(3k-1)/2\), as both derivatives must reduce the leading \(s^{3k}\) coefficient. All \(l\ge4\) start at least at \(4k-3>3k-2\). Positive-degree curvature coefficients of \(F,G\) can already contribute at many orders in the quadratic term.

Start with the actual free order \(k\). For \(k<m\le2k-2\) the nonlinear terms at order \(m\) vanish. All components of \(\partial e_m\) are zero. (R1) gives one global free extension at every step. (For \(k=2\) this is an empty interval.) In these charts the normalized actual coefficients through \(2k-2\) are common regular elements \(b_i\in R\). Put \(H_0=\sum_{i=k}^{2k-2} b_i t^i\), \(b_k=b\), and consider
\[
 Q(t)=[H_0^2/(F G)]\in D_R[[t]].
\]
Its coefficients incorporate all products of the \(b_i\) and every needed Taylor coefficient of \(F,G\). As \(H_0^2/G\in R_g[[t]]\) and \(H_0^2/F\in R_f[[t]]\), \(FQ=GQ=0\) in this module. Hence \(fQ_j=gQ_j=0\) whenever all \(Q_i=0\) for \(i<j\). This implication retains the varying coefficients of both \(F(t)\) and \(G(t)\) throughout the preceding series.

For \(2k-1\le m\le3k-3\) a term in the derivative at \(m\) involves two \(H_f\) factors with indices summing to at most \(m+1\). Each is at least \(k\), so neither can exceed \(2k-2\). The cubic term has yet to occur. The localization is exactly \(-(m+1)Q_{m+1}/2\). Beginning at \(Q_j=0\) for \(j<2k\), the moving recurrence above makes this coefficient killed by \(I\). For an actual order \(m-1\) the tuple of these components lies in \(\ker\iota\). It therefore annihilates \(H^0(A^{m+1})\). Evaluation at \(P\) is surjective since \(m+1\ge4\). Finite duality kills every component, and the first injection of (R1) now gives \(e_m=0\). Induction supplies the actual preceding global free thickening needed at each next step. In particular \(Q_{2k}=[b^2/(fg)]=0\), giving \(b^2\in I\) without (R5).

Fix the global order \(3k-3\) so obtained. Locally write \(b^2=fr_0+gr_1\). The normalized coefficients \(C_f,C_g\) of degree \(2k-1\) satisfy
\[
 C_g-C_f=-k b^2/(fg),\qquad
 C_f=k r_1/f+c_0,\quad C_g=-k r_0/g+c_0,\quad c_0\in R.
 \tag{R8}
\]
Indeed the displayed difference is exactly (R7) at this degree and the residual cochain agrees in \(R_f\cap R_g\). The \(c_0\) is whatever the actual previous lift gave. Degree \(3k-2\) receives the following three contributions, with all bracketed coefficients taken in \(D_R\):
\[
 -\tfrac{3k-1}{2} Q_{3k-1},\qquad
 -(3k-1)[b C_f/(fg)],\qquad
 D_k[b^3/(f^2g^2)].
\]
The first is killed by \(I\) by the moving recurrence and induction. In the second a degree \(2k-1\) term must pair with degree \(k\). A positive-degree coefficient of \(1/(FG)\) would move it one order higher. All higher actual \(H_f\) coefficients are excluded for the same reason. The third term includes only the leading coefficients of all its factors. Substitution of (R8) and \(b^2=fr_0+gr_1\) gives
\[
 \begin{split}
 \Psi_p={}&-\tfrac{3k-1}{2}Q_{3k-1}
 +D_k[br_0/(fg^2)-br_1/(f^2g)]
 -(3k-1)[bc_0/(fg)],\\
 f\Psi_p={}&-D_k[br_1/(fg)],\qquad g\Psi_p=D_k[br_0/(fg)] .
 \end{split}
 \tag{R9}
\]
Thus \(I^2\Psi_p=0\). Replacing \((r_0,r_1,c_0)\) by \((r_0+gq,r_1-fq,c_0+kq)\) gives the same \(\Psi_p\) because \(2D_k=k(3k-1)\). Local fourth or higher trial choices at the degree tested disappear in \(R_f+R_g\). Earlier choices actually enter in \(H_0\), \(F,G\), and \(c_0\). Changing the regular local baseline at the first disputed order can change \(b\) by \(i\in I\). Then \((b+i)^3-b^3\in I^2\) once \(b^2\in I\). A change of bundle frames rescales the finite coefficients by units. A change of the ambient splitting or source coordinates gives the same intrinsic supported obstruction via (R3) and (R1). These arguments account for each allowable reparametrization.

For an arithmetic cross-check I solved \((c+H_f/F)(t(s))=c(s)\) coefficient by coefficient over \(\mathbf Q\), independently of (R7). Taking \(a=2t+t^2,\ c=3t-t^2,\ H_f=t^k(5+7t+11t^2+13t^3+17t^4)\) gave coefficients \(5,-4/3,8/3\) at \(k=2\) and \(5,7,-3/2,-827/36,-1208/27\) at \(k=3\). The full quadratic derivative plus the cubic coefficient agreed through \(3k-2\) for each \(2\le k\le7\). The order estimates and the residue derivation establish (R7)–(R9).

## 7. Simultaneous global reciprocity and the contradiction at a double

Put \(d=3k-1\). The tuple \(\Psi=(\Psi_p)\) in (R9) is \(\partial e_{3k-2}\) for the single preceding global free order, with line \(A^{-d}\). In \(\mathcal O_P\) let \(\mathfrak b\) be the image ideal of \(\beta_k\) in local frames and \(Q_\beta=V(\operatorname{Ann}\mathfrak b)\). A change of frame multiplies the generator by a unit. Locally \((R/I)/\operatorname{Ann}(b)\simeq(b)\) as vector spaces. Since \(b^2=0\bmod I\), multiplication by \(b\) has image in its kernel. Summing the ranks at all points gives \(\ell(Q_\beta)\le n/2<n\).

Take **one arbitrary** \(\gamma\in H^0(S,I_PA^3)\). In each local frame it is a linear combination of \(f,g\). By (R9), \(\gamma\Psi\) is killed by \(I_P\), and its finite-duality numerator belongs locally to the ideal \((b)\). Intrinsically it belongs to
\[
 H^0(P,\mathfrak b\,\omega_P A^{3-d}|_P).
\]
In particular its functional depends only on the restriction of a test section to \(Q_\beta\). If the tuple were nonzero, finite duality would give an element of \(H^0(P,A^{d-3}|_P)\) with nonzero pairing. Its image at \(Q_\beta\) suffices, including the prescribed values at every local factor simultaneously. Section 5 lifts this value to \(\tau\in H^0(S,A^{d-3})\), because \(d-3=3k-4\ge2\) and \(\ell(Q_\beta)<n\). But \(\gamma\tau\) is a global section of \(A^d\), hence \(\langle\gamma\Psi,\tau\rangle=\langle\Psi,\gamma\tau\rangle=0\) by (R1). This contradiction proves \(\gamma\Psi=0\). Varying \(\gamma\), generation at each \(p\) now gives \(I_{P,p}\Psi_p=0\) for *each* \(p\). Coefficients used to generate the ideal are allowed to be local. This second use of global data does not require interpolation of independent generators at all points.

The original tuple \(\Psi\) is consequently in the elementary finite-dual space \(\operatorname{Hom}_{\mathbf C}(H^0(P,A^d|_P),\mathbf C)\). Evaluation of \(A^d,\ d\ge5\), on \(P\) is surjective again. Its vanishing on global sections forces \(\Psi=0\). By injection in (R1), \(e_{3k-2}=0\), so an actual global free prolongation exists on all \(U\). This implication concerns the torsor for the fixed prior thickening. It is stronger than allowing separately adjustable lifts on puncture charts.

The second line of (R9) now forces \(br_0,br_1\in I\), since \(D_k\ne0\). Thus \(b^3=fbr_0+gbr_1\in I^2\). Conversely, once \(b^2=fr_0+gr_1\), \(\bar f,\bar g\) freely generate \(I/I^2\) over \(R/I\), so \(b^3\in I^2\) implies \(br_0,br_1\in I\). By (R9) this kills \(I\Psi_p\), and only the additional global simple-residue test kills \(\Psi\) itself. This accounts for both implications actually needed. Over an uncharged factor \(b=fM+gN\), setting \(r_0=fM^2+2gMN,\ r_1=gN^2\) kills the double-pole part together with the \(bc_0\) contribution in local cohomology. The term from \(Q_{3k-1}\) is still treated as a simple fraction. For \(k=2\) a linear baseline makes \(Q_5=0\), and (R9) reduces to I12 (8), including its arbitrary cubic \(c_0\).

At a reduced factor, \(b^2=0\bmod I\) already gives \(b=0\bmod I\). At a nonreduced length-two factor the local algebra is \(\mathbf C[w]/(w^2)\). Lift its tangent coordinate \(w\) and pick a second parameter \(z\in I\) with independent linear part. Then \(I=(z,w^2)\), and a change of normal frame takes any generating regular sequence for \(I\) to this one. If \(b\bmod I\ne0\), its square-zero property gives \(b=\mu w\bmod I\) with \(\mu\ne0\). Modulo \((z,w^4)\) its cube is \(\mu^3w^3\ne0\). However, \(I^2\subset(z,w^4)\). Equivalently \(r_1(0)=\mu^2\) and \(f\Psi_p=-D_k[b r_1/(fg)]\ne0\), irrespective of \(Q_{3k-1}\) and \(c_0\). This contradiction rules out a charged double even in the presence of longer factors. For larger factors both power conditions may hold, e.g. \(I=(z,w^3), b=w^2\). This last example describes an Artin algebra only.

As a separate diagnostic, in the single-double \(k=2\) comparison of I12 lines 114–126, a surviving tangent \(\sigma\) satisfies \(b\sigma\in I\) everywhere. Over \(U\) an embedded quadratic graph differs transversely from local graphs inside the actual free quadratic by a global section of \(A^{-1}|_U\), hence zero. Write \(b\sigma=fu+g v'\). The full set of its regular second coefficients over the fixed local base is \(h_x=-v'\sigma+f\tau,\ h_y=u\sigma+g\tau\), by the Koszul syzygy. The cubic transverse condition on \(D(f)\) is \(C_f\sigma^3+2b\sigma h_x/f\). (R8) makes the \(D(g)\) answer equal. The regular numerator is
\[
 \sigma^2(c_0\sigma+2d')+2b\sigma\tau,\qquad
 d'=(r_1\sigma-bv')/f=(bu-r_0\sigma)/g .
\]
The identity follows on multiplying the decomposition of \(b\sigma\) by \(b\), then cancelling coprime regular-sequence factors. At a charged double, \(\sigma^2\) and \(b\sigma\) vanish on \(P\). In coordinates \(w=\sigma,\ b=\mu w+zU_0+w^2V_0\), differentiation of this arbitrary graph through the dual numbers gives
\[
 (w+2\epsilon\tau)\bigl(z-2\epsilon(\mu+V_0w),\,w^2+2\epsilon U_0w\bigr).
\]
The second pair is a flat deformation of a regular sequence by the local flatness criterion. At the uncharged factors the residual cubic is \(\alpha_p\sigma^3\) with a coefficient independent of \(\sigma\), obtained by choosing \(u=M\sigma,\ v'=N\sigma\). When the projected evaluation in §5 applies, the CY4 identity for that *actual* cubic obstruction annihilates \(\alpha^2\) on the reduced complement, hence \(\alpha=0\). This explains the previous moving-zero calculation without treating the zero scheme as fixed marked data. In the present projective Picard-generator setting the proposed charged double itself is excluded by (R9).

## 8. All orders on the projective surface and the actual Hilbert germ

Suppose every local factor of \(P\) has length one or two. Take any finite compatible regular mapped sequence and its last term. If its successor failed, (R2) would give a nonzero \(\beta_k\) in the direct sum of the finite local lines. Section 7 gives \(b\bmod I=0\) at every support point, contradicting that nonzero section. This applies at every candidate first failure, with all the lower coefficients already chosen. Starting from the actual first source of §3 gives compatible regular mapped thickenings through all orders.

For each \(\sigma\in H^0(A)\) start the embedded graph in §4 and choose a compatible solution to the \(A\)-valued graph cocycle at each order. Every \(t_i\) is in \((\epsilon)\) on the graph, so the map to the corresponding truncated source exists. The central ambient base map is the identity in adapted local coordinates, hence is an isomorphism of the nilpotent graph base at the finite order in question. Each local image is a regular normal graph over a smooth affine surface times \(\operatorname{Spec} B_m\). It is a closed immersion over \(B_m\), with flat image. This holds at a zero of \(v\) as well. Gluing the images gives an honest \(B_m\)-point of the Hilbert functor. Local embeddedness gives closed embeddedness in \(X_{B_m}\) since the underlying support is the closed \(S\), and one may extend the ideal to the unit ideal off \(S\). The \(B_m\)-points are compatible, defining a map from the completed Hilbert local ring to \(\mathbf C[[\epsilon]]\) of tangent \(v\sigma\). Immersing the *entire* regular mapped source at \(P\) is unnecessary.

The classical tangent of the Hilbert scheme is \(\operatorname{Hom}(J,\mathcal O_S)=H^0(N)=V\). Choose lifts of a basis of the cotangent space and use them to obtain a minimal presentation \(\mathbf C[[V^\vee]]/\mathcal J\) of its complete local ring. If \(h\in\mathcal J\) is nonzero, let \(h_d\) be its first nonzero homogeneous term. On any formal arc of tangent \(\sigma\), the \(\epsilon^d\)-coefficient of \(h\) is \(h_d(\sigma)\). The arcs just constructed give every complex tangent separately, so \(h_d\) vanishes as a polynomial on \(V\), a contradiction. Hence \(\mathcal J=0\). A local ring of a finite-type complex scheme is regular precisely when its completion is regular, and smoothness at this rational point is equivalent to regularity over the perfect ground field. The dimension is \(2+n/2\). In particular any morphism from a local Artin base with the given closed Hilbert point lifts over any small extension by formal smoothness. This gives the order-four lift of **each** compatible cubic graph with its prescribed \(a,h,j\), including every choice of its earlier coefficients. Formula (R4) therefore has zero finite residue for each such graph. All of these conclusions concern the Hilbert scheme with its scheme structure.

A projective Hilbert component through \([S]\) has positive dimension and its reduction is smooth near this point. Cut the component by general sufficiently ample hypersurfaces through \([S]\) down to a curve through it, choose an integral curve component through \([S]\), and normalize. The resulting Hilbert map is nonconstant. The universal family remains projective and flat. Its smooth, geometrically integral central fiber gives smooth geometrically integral general fibers by openness and properness. These are genuinely different subvarieties for a dense set of parameters. This step uses projective Hilbert representability and the existence of a curve in the reduced algebraic component. The infinitely many one-variable formal choices in the preceding argument need no separate algebraization.

For completeness, the conditional Picard trace in I12 lines 212–218 is consistent with the same changing sources. Trivialize the specified \(L\) on \(V(J^j)\), \(J=I_{S/X}\). Ambient local frames have transition logarithms \(l_{ij}\in J^j\). Their degree-\(j\) symbols in \(\operatorname{Sym}^jN^*\) depend on this trivialization, with changes of earlier global units accounted for. Evaluation on \(v^j\) has local image \(I_P^j A^{-j}\). The projected cocycle in \(A^{-j}\) has unique additive primitives. Their common class first belongs to \(H^0(V(I_P^j),A^{-j})\). Its image at \(P\) is \(a_j\). At \(j=1\) this is the vertical coefficient of the lift in the normal sequence \(0\to\mathcal O_S\to N_{S/L^\times}\to N\to0\), whose class is the differential of the ambient transition functions. Pulling the sequence to \(A\) has a unique splitting because \(H^1(A^{-1})=H^0(A^{-1})=0\).

For a mapped order \(d\), consider the filtered additive sheaf with local terms \(t^j,\ldots,t^{j+d-1}\). Any change in a trial source substitution by degree \(d+1\) changes a term starting in degree \(j\) only in degree at least \(j+d\), including its base-dependent coefficients. The existing source and its map thus determine the substitutions and the pullback of \(J^j\) to this finite module. For \(d=k-1\), \(H^0\) and \(H^1\) of its successive graded pieces vanish, so the pulled-back log cocycle has a unique trivializing cochain. Its leading coefficient is the primitive giving \(a_j\). Obtain the actual free order \(k\) on \(U\) from (R2), and test the obstruction to prolonging this cochain over it. It lies in \(H^1(U,A^{-(j+k-1)})\). In one ambient line frame on the completed puncture, the two parameters differ by \(b\,t^k/(fg)\) at their first discrepant degree. This follows from (R6) using \(c'(0)=g\). Their common base is \(z\). Therefore the only contribution at degree \(j+k-1\) in the old cochain mismatch is \(j[a_j b/(fg)]\), up to the chosen sign. There is no ambient line transition on this particular overlap. Applying (R1) yields
\[
 \operatorname{Tr}_P\!\left(a_j\beta_k\,u|_P\right)=0,\qquad
 u\in H^0(S,A^{j+k-1}).
\]
This holds for each actually chosen earlier trivialization. Its weight is correct since \(A^{-j} A^{-k-1} A^{j+k-1}|_P=\omega_P\). Restriction to the entire ambient formal neighborhood is a separate problem. On the compatible regular mapped thickenings the chosen initial trivialization of \(L|_S\) does extend uniquely, by the graded \(H^0,H^1\) vanishings. The motion and nonvanishing conclusions above do not require a nonzero Picard residue.

## 9. Numerical inputs, the swept divisor and the exponent

Assume in addition \(\rho(X)=2,\ q(X)=h^1(X,\mathcal O_X)=0\), choose a very ample \(H\), and take the **specified** nef Cartier line bundle \(L\) with \(\nu(L)=2\), \(L|_S\equiv0\). Here \(\ell=c_1(L)\) is nonzero, \(\ell^2H^2>0,\ \ell^3H=0\). Furthermore, \(\ell H^3>0\) by nefness and the divisor Hodge index. On \(S\), a numerically trivial line or its inverse has a section by Riemann–Roch and Serre duality. A nonzero effective divisor has positive ample degree, so that restriction is actually trivial. For constancy on general deformations we need only its numerical triviality on the central fiber.

Here is the precise status of the middle-cohomology calculation inherited from I9–I11. Starting with the **assumption** \([S]^2=0\), nullity on \(S\), and the two divisor classes \(H,\ell\) spanning \(\mathrm{NS}(X)_\mathbf Q\), one can prove
\[
 [S]=c\,\ell^2\text{ in }H^4(X,\mathbf Q),\qquad
 c=\frac{H^2[S]}{H^2\ell^2}>0 .
\]
Indeed \(u=[S]-c\ell^2\) satisfies \(H^2u=0,\ H\ell u=0\) by the definition of \(c\), nullity and \(\ell^3H=0\). Apply inverse hard Lefschetz for \(H^2:H^2(X,\mathbf Q)\to H^6(X,\mathbf Q)\) to \(H u\). Its inverse is rational of type \((1,1)\), hence a rational divisor class. It is orthogonal to \(H,\ell\) for the nondegenerate divisor form with \(H^2\), so it vanishes. Thus \(u\) is primitive. Its square is zero by the given self-intersection, \(\ell^2[S]=0\) and \(\ell^4=0\). Hodge–Riemann gives positive definiteness on primitive real \((2,2)\)-classes, so \(u=0\). If the full \(\ell^3=0\) in cohomology is desired, positive Kähler representatives of \((\ell+\delta H)^3\) have masses against \(H\) tending to zero. Pairing any smooth test form against these positive representatives is bounded in absolute value by a constant times their mass, giving the asserted cohomological limit. This additional cohomological equality is compatible with \(\int_S c_2(X)=24\) by the tangent-normal sequence. The direct nonvanishing proof below requires only the numerical input at its start. In particular the positive primitive norm is precisely where a deduction of square zero from divisor rank alone would fail. If one instead assumes that *all* numerical codimension-two classes are spanned by \(\ell^2,\ell H,H^2\), their intersection matrix has determinant \(-(\ell^2H^2)^3\). Then \(\ell^2[S]=\ell H[S]=0\) would imply proportionality and square zero. Such generation is a stronger alternative hypothesis.

For the smooth integral general fibers of the Hilbert curve in §8, the mixed number \(\ell H[S_t]\) is constant by flatness, for example by taking differences of Euler characteristics with fixed line-bundle twists. Its value is zero. On a smooth integral member with ample \(H|_{S_t}\), the Hodge index makes its perpendicular negative definite. Since \(L|_{S_t}\) is nef, it has nonnegative square. Thus \(L|_{S_t}\equiv0\). Over the open of integral smooth members, the universal incidence has one irreducible component dominating the curve. Its closure has dimension three. Its projective evaluation image has dimension at most three and is irreducible. If that dimension were two, every general integral member would be that same surface. Since the general members are reduced, their Hilbert points would then coincide. Hence the image is an integral threefold \(D\), a Cartier prime divisor on the smooth \(X\). The evaluation is generically finite onto \(D\).

On a smooth projective resolution \(Y\) of the incidence component over the normalized projective curve, write \(M\) for the pullback of \(L\), \(F\) for a general fiber divisor, and \(H'\) for an ample divisor on \(Y\). The fiber class is nonzero nef with \(F^2=0\). \(M\) is nef with \(M F H'=0,\ M^2H'\ge0\). With respect to \((B,C)\mapsto BCH'\) on \(N^1(Y)_\mathbf R\), the perpendicular to a nonzero isotropic vector has radical \(\mathbf RF\) and negative semidefinite restriction. It follows that \(M\equiv rF\) and \(M^2\equiv0\). Projection formula, including the generically finite degree \(\delta>0\), gives
\[
 \delta\,\ell^2H D=M^2 e^*H=0 .
\]
The divisor functional \(B\mapsto\ell^2 HB\) on \(N^1(X)_\mathbf R\) is nonzero by its value at \(H\), and vanishes at \(\ell\). Its kernel is exactly \(\mathbf R\ell\) in rank two. Thus \(D\equiv (a/b)L\) for coprime positive integers \(a,b\), since the ratio is \((DH^3)/(\ell H^3)\). A numerically trivial line bundle on this smooth projective \(X\) has torsion Chern class because the divisor Hodge index forces its real divisor Chern class to vanish. The exponential sequence and \(H^1(\mathcal O_X)=0\) then make the bundle itself torsion. If \(t\) is the order of \(\mathcal O_X(bD)\otimes L^{-a}\), then
\[
 L^{a t}\simeq\mathcal O_X(b t D),\qquad H^0(X,L^{a t})\ne0 .
\]
This identifies an exponent for the *given* line bundle. For a fixed rational Cartier divisor with Cartier multiple \(L=mL_0\), the exponent for \(L_0\) is \(m a t\). No uniform numerical value of \(e\) is asserted. The proof uses the actual reduced curve and the face of actual divisors. It is independent of the curvature of a chosen metric or any classification of the simply connected cover.

## 10. Primary-source ledger and registration scope

The frozen-file digests in §1 are full raw-file SHA-256 values. The following additional digests bind the **retrieved theorem passages**. Each hash covers the identified reading window. For reproducibility, in each window use the numbered line in the linked HTML/PDF text view, remove the reader's `L...: ` label, trim trailing whitespace, replace its numbered link markers by their visible labels, and prepend the decimal line number and a TAB. Concatenate in the listed order, including empty numbered lines, with one LF after every row, and encode in UTF-8. At Knutsen the clean facsimile pages were also read against the PDF text extraction. At Saint-Donat the work read is the author's 1974 article as printed, available in a searchable scan transcription. The algebraic calculations use the original statements and their stated hypotheses.

| Primary work and bearing passage | Reading windows in the indicated text view, inclusive | Bytes and SHA-256 of the normalized passages |
|---|---|---|
| Bae–Kool–Park v2, §1.4, Theorem 3.19, Lemma 3.20, Remark 3.24, (52), proof of Theorem 4.6 before (69), (80)–(85), Proposition 4.24(1), Remark A.18. [ArXiv HTML](https://arxiv.org/html/2208.09474v2) | 182–186, 1366–1375, 1382–1389, 1516–1529, 1847–1861, 2361–2367, 2547–2569, 2582–2593, 2599–2620, 2622–2635, 2658–2665, 3833–3848 | 16,175 · `acfca83f97c063bfb5b75e7b1802ad3363cda8eaf163df52a331314f25e97995` |
| Brav–Bussi–Joyce v4, Example 5.16 including (5.28), Theorem 5.18(ii)–(iii), Corollary 5.20. [ArXiv PDF](https://arxiv.org/pdf/1305.6302) | 3105–3113, 3149–3155, 3164–3190, 3354–3368, 3410–3418 | 2,758 · `558b2cbee8e821a7b8f3fb3994202a590b00616c099e0791a60fc7b8a35ca210` |
| Huybrechts–Thomas v2, Theorem 3.3, Corollary 3.4 and the trace of the obstruction following (4.5). [ArXiv HTML](https://arxiv.org/html/0805.3527v2) | 361–372, 518–528 | 2,264 · `c7702093d2f973c80f0bbe6023dfe9149d57884ad10d84973898b22d5bac4a6a` |
| Knutsen v2, printed pp. 6 and 8, Proposition 3.1 and Lemma 3.6(ii),(ix), including the equality case. [ArXiv PDF](https://arxiv.org/pdf/math/0008169) | 660–715, 925–964 | 2,509 · `5e02f32c20fd905aa180d48adb94901869308175a564aeda4a911b5a711969aa` |
| Saint-Donat, printed pp. 623–626, Theorem 6.1(ii), proof (6.6) and Theorem 7.2. [DOI](https://doi.org/10.2307/2373709) · [Searchable article transcription](https://www.scribd.com/document/969899072/Saint-Donat-Projective-models-of-K3-surfaces) | 909–921, 989–1014, 1016–1032 | 2,816 · `c1eb14d8193e3e790d97debe10cacf67f6fa6105771271e65f840a7b41983da9` |
| Lipman, Astérisque 117, §§7 and 9, punctured Čech fractions (7.1) and the local-global trace (9.1). [SMF PDF](https://smf.emath.fr/system/files/filepdf/AS-117.pdf) | 1908–1925, 2529–2546 | 2,186 · `c762190b128fc1548787ab117e0998131df08494a05343de4ea61fb66c67c0f9` |
| Stacks Project, Lemma 47.18.1 and Theorem 47.18.3, local duality and the union of the finite annihilators. [Tag 0A81](https://stacks.math.columbia.edu/tag/0A81) | 18–36 | 2,527 · `d44a449583bec051eea21bba78dc840e268f646b54b80cfc0221cc1eb8d34411` |

The following exact statements are safe to register from the present freeze.

1. Let \(S\) be a smooth complex projective K3 of self-intersection zero in a smooth connected complex projective fourfold \(X\) with \(K_X\simeq\mathcal O_X\). Assume that the saturated span of \(H^0(N_{S/X})\) in \(N_{S/X}\) is \(v:A\hookrightarrow N_{S/X}\), where \(A\) is the ample generator of \(\operatorname{Pic}(S)\) and \(n=A\cdot A\ge4\). Write \(P=Z(v)\) scheme-theoretically and \(U=S\setminus\operatorname{Supp}P\). For **any** regular mapped order \(k-1\) with this normal derivative, \(k\ge2\), whose first unsuccessful extension is at \(k\), its obstruction has finite coordinates \(\beta_k\in H^0(P,A^{-k-1}|_P)\). Every local representative \(b\) of this finite section in local frames satisfies \(b^2\in I_{P,p}\) and \(b^3\in I_{P,p}^2\). On the whole \(U\) its restriction has compatible actual, unparameterized free extensions through order \(3k-2\), unique over the previously fixed order up to source identification. This statement applies to arbitrary finite factors of the lci \(P\), including noncurvilinear ones.
2. With the hypotheses of item 1, if every local factor of \(P\) is reduced or a curvilinear double point, the actual projective Hilbert scheme of \(X\) is smooth of dimension \(2+n/2\) at \([S]\). Arbitrary compatible embedded lower jets lift across small Artin extensions. There is a nonconstant reduced algebraic Hilbert curve through \([S]\) with smooth integral general members. Item 1 also implies that any nonzero component of a regular-lift obstruction is supported at a factor of length at least three.
3. With the motion hypotheses of item 2, suppose also that \(\rho(X)=2,\ q(X)=0\) and \(L\) is the specified nonzero nef Cartier line bundle with \(\nu(L)=2,\ L|_S\equiv0\). Then \(H^0(X,L^e)\ne0\) for some positive integer \(e\), with \(e=at\) as in §9. The same sweep implication holds if actual reduced Hilbert motion of the smooth null surface is supplied directly. It provides classwise linear nonvanishing for the specified bundle.

The suspected objections involving a nonsplit first source (§3), the actual CY4 obstruction map (§4), higher curvature and overlap coefficients (§6), simultaneous nonreduced interpolation (§7), prescribed embedded jets (§8), and the numerical divisor face (§9) have disposition **not-real** for this freeze. All three conclusions are affirmative on the stated bytes. The two ideal-power conditions give necessary information at longer factors. Extending beyond order \(3k-2\) at a first failure on such a factor, treating arbitrary polarizations and obtaining general cone-orbit domains and either unmarked finiteness assertion remain open here. The next free obstruction for a hypothetical longer factor is \(e_{3k-1}\).

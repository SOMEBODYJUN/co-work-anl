# Round 010 · Residues and deformations of a null K3 in its ambient fourfold

This is the tenth actual independent round of Boss3. The results are candidates for nonauthor review. The arbitrary-dimensional absolute and relative Morrison–Kawamata A+B+C mission remains **OPEN**.

Let \(i:S\hookrightarrow X\) be a smooth projective K3 in a smooth connected projective complex fourfold with \(K_X\simeq\mathcal O_X\) and \([S]^2=0\). Write \(N=N_{S/X}\), fix volume forms on \(X,S\), and identify \(\det N\simeq\mathcal O_S\) by adjunction. For the numerical application \(L\) is a fixed Cartier multiple of a rational nef class of numerical dimension two, \(L|_S\equiv0\), and \(H\) is very ample on \(X\). Thus \(L|_S\simeq\mathcal O_S\) by Riemann–Roch, duality and positive ample degree of every nonzero effective divisor on a K3. Fix its trivialization. Statements about its metric refer to a specified current \(T_{\min}\) with minimal singularities, with a positive generic Lelong number on this particular \(S\) where indicated.

One consequence has no upper bound on the Hilbert tangent dimension. If the saturated normal subline is the ample generator \(A\) of \({\rm Pic}(S)\), \(A^2\ge4\), and its zero scheme \(P\) is reduced, the Hilbert scheme of \(X\) is smooth at \(S\) of dimension \(h^0(N)\). With nonreduced \(P\) the same conclusion holds in this Picard case if the first restriction of the actual \(L\) has unit residue on each nonreduced local factor. At a curvilinear double point a nonzero square-zero second residue prevents every fourth lift even though the local third lift exists. Sections 1–5 give the general criteria and the obstruction when they fail. Section 6 proves that a rank-two ambient fourfold containing an isolated square-zero null K3 must itself be a simply connected strict Calabi–Yau fourfold.

## 1. The finite scheme and the actual first Picard class

Adjunction, self-intersection and Riemann–Roch give \(\int c_2(N)=0\), \(N\simeq N^*\), \(\chi(N)=4\). Suppose \(h=h^0(N)>2\). Two generically independent sections would have a nonzero constant determinant and trivialize \(N\), giving \(h=2\). The saturated span of the sections is a line bundle \(A\). Indeed its quotient is torsion free and the depth lemma gives depth two for the saturated rank-one subsheaf on the smooth surface. The quotient embeds in its double dual \(A^{-1}\). We obtain

\[
 0\longrightarrow A\xrightarrow{v} N\xrightarrow{n\mapsto\det(v,n)}
 I_P A^{-1}\longrightarrow0,\qquad h^0(A)=h,\quad n={\rm length}(P)=A^2.       \tag{1}
\]

Here \(A^2\) on the right of the length equality is the intersection number. Elsewhere \(A^j\) as a sheaf means a tensor power. Locally \(v=(f,g)\) has no divisorial zero. At every zero \((f,g)\) is a regular sequence. Equality of the lengths follows from \(c_2(N)=-A^2+{\rm length}(P)\). In §§1–5 assume \(A\) is nef and big. Then \(H^0(A^{-j})=H^1(A^{-j})=H^1(A^j)=0\) for \(j>0\), by positivity, Kawamata–Viehweg and Serre duality. Put \(U=S\setminus{\rm Supp}(P)\). All sections over \(U\) of a line bundle on \(S\) extend over \(P\).

The finite Gorenstein scheme \(P\) is the regular zero locus of \(v\) in \(E=N\otimes A^{-1}\). Its dualizing line is

\[
 \omega_P=(K_S\otimes\det E)|_P\simeq A^{-2}|_P.                         \tag{2}
\]

Write \({\rm Tr}_P:H^0(\omega_P)\to\mathbf C\) for the duality trace. For any line bundle \(M\) on \(P\) the pairing \((s,t)\mapsto{\rm Tr}_P(st)\) between \(H^0(M)\) and \(H^0(\omega_P M^{-1})\) is perfect. It uses the entire local algebra. For instance the residue for \((u,v^2)\) in \(\mathbf C[[u,v]]\), with volume \(du\wedge dv\), extracts the coefficient of \(v\) modulo this ideal.

The isomorphism

\[
 H^1(S,N)\xrightarrow{\sim}H^1(I_P A^{-1})
 \xleftarrow[\sim]{\partial} H^0(P,A^{-1}|_P)                             \tag{3}
\]

follows from (1) and the vanishing above, also \(H^2(A)=0\). The determinant identifies \(N^*\) with \(N\), with a choice of sign. Under (3) the Serre form on \(H^1(N)\) is the multiplication and trace in (2), up to a common sign from the determinant identification. To check this, resolve \(\mathcal O_P(A^{-1})\) by the Koszul complex \(A\to N^*\to A^{-1}\) in degrees \(-2,-1,0\). The two exact sequences giving its degree-zero hypercohomology yield (3). Its duality pairs the complex with itself by exterior multiplication into its degree \(-2\) determinant, after the two twists by \(A^{-1}\). That determinant is \(\mathcal O_S\). The middle-term pairing is the determinant of \(N^*\). On \(P\) this is duality for the regular immersion and ordinary multiplication into \(\omega_P\). Applying the trace to \(S\), then to a point, gives the stated pairing. Equivalently, lift two finite sections to local functions. On \(D(f),D(g)\) lift one by the Koszul preimages \((0,z/f),(-z/g,0)\). Their difference is \(zv/(fg)\), and pairing with the second section \(z'\) gives the numerator \(zz'\) in the local duality fraction.

For later use define \(j_{r}:H^0(P,A^{-r-2}|_P)\to H^2_P(S,A^{-r})\), the map from local \({\cal E}xt^2(\mathcal O_P,A^{-r})\) to local cohomology. In determinant-compatible frames this is \(z\mapsto[z/(fg)]\). It is injective, as \(((f^{m+1},g^{m+1}):(fg)^m)=(f,g)\) for every \(m\ge0\). Let \(\iota_r:H^2_P(S,A^{-r})\to H^2(S,A^{-r})\) forget supports. Its composite with \(j_r\) is dual to evaluation through the identity

\[
 \langle\iota_r(j_r(z)),s\rangle
       = {\rm Tr}_P(z\,s|_P),\qquad s\in H^0(S,A^r).                     \tag{4}
\]

Indeed the composite is induced by \(\mathcal O_S\to\mathcal O_P\) under derived Hom and Serre duality. Locally, replacing the regular generators by \(M(f,g)^{\rm t}\) multiplies the numerator representing the same fraction in the new denominators by \(\det M\bmod I_P\). This follows by taking the top exterior power of the comparison of Koszul complexes. The volume frame on \(S\) and the determinant frame on \(E\) supply precisely the factor in (2). No choice of a residue at just the closed points gives (4).

[J. Lipman, *Lectures on Grothendieck Duality*, VIII, 20 February 2009, §§4–5, finite maps and the fundamental local isomorphism](https://www.math.purdue.edu/~jlipman/Spain/articles/8.%20Fleshing_out.pdf)

Consider the actual \(\mathbf G_m\)-bundle \(L^\times\to X\) and the copy of \(S\) given by the fixed nonzero section. Its normal sequence is \(0\to\mathcal O_S\to\widetilde N\to N\to0\). Its extension class, up to the sign of vertical log coordinates, is \(\xi\in H^1(N^*)\), the first restriction of \(L\) on \(V(I_S^2)\). Indeed local frames extending the fixed one have transitions \(1+h_{ij}\), \(h_{ij}\in I_S\). The vertical log differentials on \(S\) differ by \(dh_{ij}|_S\). They also identify the image of \(\xi\) in \(H^1(\Omega_X^1|_S)\) with \(i^*d\log L\). The conormal sequence makes this map injective since \(H^0(\Omega_S^1)=0\).

There is a unique sheaf map \(A\to\widetilde N\) over \(v\), since \(H^0(A^{-1})=H^1(A^{-1})=0\). In a local ambient line frame it has coordinates \((f,g,a_i)\). Changing the frame by a unit equal to one on \(S\) changes \(a_i\) by a multiple of \(f\) and \(g\). Changing the frame of \(A\) scales the three coordinates together. The finite section

\[
                        a\in H^0(P,A^{-1}|_P)                             \tag{5}
\]

is exactly the coordinate of \(\xi\) in (3), up to that one sign. In fact \(a_i-a_j\), expressed in common frames, evaluates the vertical transition differential on \(v\), and so represents the coboundary of \(a\) in \(I_P A^{-1}\). This uses the ambient line bundle itself.

## 2. A parameterized lift on the whole surface

An order-\(d\) lift here is a scheme \(Y_d\) locally of the form \(\mathcal O_{S_i}[t_i]/t_i^{d+1}\) on a smooth affine cover, with underlying \(S\) and conormal generated by \(t_i\) of class \(A^{-1}\), together with \(F_d:Y_d\to X\) extending \(i\). Its first normal derivative is the specified sheaf map \(v\). The gluing permits changes of *both* the parameters of \(S\) and \(t_i\). Over \(U\) the map is an embedded curvilinear thickening. Over \(P\) the derivative can vanish in the normal fibers. We require regular coefficients on \(S\), allowing this loss of immersion. Choose the initial \(F_1\) by locally lifting \(v\) to \(T_X|_S\). Their tangential differences give the first-order base changes. They satisfy the cocycle condition because \(T_S\to T_X|_S\) is an injection.

**Lifting lemma.** Given \(F_{k-1}\) for \(k\ge2\), a canonical obstruction, with a fixed sign convention, is a section

\[
  \beta_k\in H^0(P,A^{-(k+1)}|_P)
       \ \simeq\ H^1(S,I_P A^{-(k+1)}).
                                                                            \tag{6}
\]

It vanishes exactly when a regular \(F_k\) extending \(F_{k-1}\) exists on \(S\). There is always a unique extension as a mapped thickening over \(U\), up to isomorphism restricting to the previously fixed one. In local formal coordinates \(R[[x,y]]\), \(R=\widehat{\mathcal O}_{S,p}\), use the ambient base parameters as the source base by an invertible change equal to the identity modulo \(t\). Write the already fixed lower coefficients as \(vt+w_2t^2+\cdots+w_{k-1}t^{k-1}\). Relative to any regular local prolongation, the transverse change of the extension over \(U\) has coefficient \(b_i=\det(v,w_k-w_k^{\rm reg})\in R\) with \(b_i\bmod(f,g)=\beta_{k,p}\) in the chosen frames.

Here is the descent argument. Smooth affine source and target charts allow a lift of each polynomial map and of each old overlap isomorphism to the next order, after refining the cover. A difference of two lifts is a derivation into the square-zero highest coefficient. An overlap mismatch of the two target maps is thus a section of \(T_X|_S\otimes A^{-k}\). Changing the source identification in order \(k\) adds the derivative of \(F_1\) applied to a source derivation. The sheaf of these derivations before the twist is an extension \(0\to T_S\to T'\to A\to0\), obtained by specializing the local tangent variables \((\partial_z,\partial_t)\) and their first transition. Its map to \(T_X|_S\) is injective as a sheaf because its restriction to \(T_S\) is \(di\) and its map on normal quotients is \(v:A\hookrightarrow N\). Its cokernel is \(I_P A^{-1}\), including at \(P\).

Consequently projection of the mismatches to \(I_P A^{-k-1}\) gives a Čech cocycle. A triple mismatch before projection is the derivative of a source reparameterization identity through the previous order, so its projection vanishes. Changing local target lifts adds a coboundary. If the cocycle is a coboundary, lift the correcting local sections of \(I_P A^{-k-1}\) to \(T_X|_S\otimes A^{-k}\) on affine opens and correct the target maps. Each remaining mismatch is then in the image of \(T'\otimes A^{-k}\). Its preimage determines a unique order-\(k\) adjustment of *both* source base and fiber coordinates. The adjusted overlap identifications satisfy the triple condition, as their triple defect maps to zero under the same injective sheaf map. Thus the corrected maps glue to a regular scheme and morphism. Conversely a global extension makes the cocycle a coboundary. The isomorphism (6) is the connecting map for \(I_P A^{-k-1}\subset A^{-k-1}\). Its restriction to \(U\) is zero, since the cocycle there is the coboundary of the regular local lifts of the finite numerator. Choices over \(U\) form a torsor under \(H^0(U,A^{-k-1})=0\) after dividing by the source identifications. Comparing with a regular local prolongation gives a regular transverse function on the puncture, hence on \(R\). The differences of those functions are exactly the cocycle above. This proves the numerical-coordinate assertion of the lemma. To check the frame law, observe that the order-\(k\) coefficient takes \(k\) input normal vectors, and the determinant takes one more \(v\), so the finite residue has weight \(A^{-k-1}\). A change of local prolongation alters its determinant by an element of the full ideal \((f,g)\).

For \(k=2\) this recovers the \(b\bmod I_P\) of the forced second lift. Choose representatives \(w_f=(0,b/f)\), \(w_g=(-b/g,0)\) on the two charts in the completed puncture. Their difference is \(b v/(fg)\). The two parameters differ by \(\alpha t^2\) with \(\alpha=b/(fg)\), up to simultaneous sign. At order three their transverse coefficients consequently differ by \(2\alpha b\). This is the localization of the class in \(H^1(U,A^{-4})\) obstructing the third embedded jet over \(U\). The localizations are \(j_4(2\beta_2^2)\). The signs depend only on the Čech ordering. Vanishing of \(\beta_2^2\) on the full \(P\) is exactly the criterion for this third jet, because \(H^1(S,A^{-4})=0\). By exactness of localization, applying (4) to this global obstruction yields the unconditional trace identity

\[
             {\rm Tr}_P(\beta_2^2\,s|_P)=0\qquad(s\in H^0(S,A^4)).       \tag{7}
\]

A regular order-two lift across \(P\) requires \(\beta_2=0\). A third jet only over \(U\) can exist when \(\beta_2\) is a nonzero square-zero element on \(P\). Faithful flatness of completion detects the local vanishing used here.

**A fourth-center obstruction that survives cubic choices.** Fix an actual order-two jet on the puncture and suppose it admits an actual third jet there. Normalize the first coordinate on \(D(f)\) by writing \(t=x/f\), and the second on \(D(g)\) by \(t=y/g\). The two graph expansions through order four would then be

\[
\begin{split}
 y&=(g/f)x+(b/f^3)x^2+(C_f/f^4)x^3+(D_f/f^5)x^4,\\
 x&=(f/g)y-(b/g^3)y^2-(C_g/g^4)y^3-(D_g/g^5)y^4 .
\end{split}
\]

Here \(C_f,D_f\in R_f\) and \(C_g,D_g\in R_g\). Direct composition on the overlap gives

\[
 C_g=C_f-2b^2/(fg),\qquad
 D_g=D_f+5b^3/(f^2g^2)-5bC_f/(fg).                                   \tag{7a}
\]

Choose \(r,s\in R\) with \(b^2=fr+gs\). Every actual cubic pair is \(C_f=2s/f+c,\ C_g=-2r/g+c\), for \(c\in R_f\cap R_g=R\). Hence the local fourth obstruction for this cubic pair is the class in \(R_{fg}/(R_f+R_g)\) of

\[
                  5\left({br\over fg^2}-{bs\over f^2g}-{bc\over fg}\right).
                                                                            \tag{7b}
\]

The coefficients \(D\) are transverse fourth coefficients, so for a global third lift (7b) localizes its fourth extension class with coefficient line \(A^{-5}\). Vanishing is invariant under changes of regular coordinates, since (7a) requires the inverse graphs of the actual curves to agree. In particular, multiplying (7b) by \(f\) and by \(g\) leaves the simple fractions with numerators \(-5bs\) and \(5br\), respectively. If a fourth lift exists, \(br,bs\in I_P\). Since \(I_P/I_P^2\) is free on \(f,g\) over \(R/I_P\), equivalently

\[
                         b^3\in I_P^2 .                                  \tag{7c}
\]

Once \(b^2\in I_P\), changing the representative \(b\) by an element of \(I_P\) does not change \(b^3\bmod I_P^2\). Multiplication by an invertible frame factor preserves vanishing. This necessity is independent of the actual cubic choice \(c\), while (7b) gives the full test for that choice. At a curvilinear point \(I_P=(z,w^d)\), reduction modulo \(z\) gives the successive necessary inequalities \(2\,{\rm ord}_w(b|_{z=0})\ge d\) and \(3\,{\rm ord}_w(b|_{z=0})\ge2d\). At a curvilinear double point, a nonzero square-zero second residue has order one. The third jet exists locally, and **every** fourth jet fails locally by (7c). This conclusion applies to the forced ambient jet whenever it has that residue. A projective example carrying it remains unknown.

## 3. The trace involving the actual line bundle at every order

On a regular \(Y_{k-1}\) the pullback of \(L\) has a unique trivialization extending the chosen one on \(S\). At step \(j\) the additive kernel of the map of unit sheaves is \(A^{-j}\). Its \(H^1\) and \(H^0\) vanish. This is a statement about these mapped one-directional thickenings. The full ambient neighborhoods have different successive ideals.

On the always existing order-\(k\) extension over \(U\), the obstruction to extending that trivialization is a class in \(H^1(U,A^{-k})\). Its image in local cohomology is \(j_k(a\beta_k)\), up to the sign fixed above. To see this, work in one actual trivialization of \(L\) near \(p\), normalized on \(S\), and keep the same ambient base coordinates for both charts. The vertical logarithm of the old lifted section is regular, with linear term \(a_i t\). Relative to a regular local order-\(k\) prolongation of the old base map, use \((0,b_i/f)\) and \((-b_i/g,0)\) for the two correction vectors. The change of source parameter is \(t\mapsto t+(b_i/(fg))t^k\) modulo \(t^{k+1}\), which preserves the earlier common higher coefficients to this order. Extending the previous vertical logarithm with the same regular order-\(k\) coefficient on both charts therefore gives difference \(a_i b_i/(fg)\). Since the ambient line frame is the same and evaluated at the same target after this reparameterization, there is no extra vertical transition on that overlap. Changing it on the neighborhood changes \(a_i\) modulo \((f,g)\) by zero. The global obstruction and (4) give

\[
              {\rm Tr}_P(a\beta_k\, s|_P)=0\qquad(s\in H^0(S,A^k)).      \tag{8}
\]

In particular, if \(a\) generates \(A^{-1}|_P\) over every local Artin factor and \(H^0(A^k)\to H^0(P,A^k|_P)\) is onto for all \(k\ge2\), then every regular lift exists by induction. It suffices to have surjectivity in degree two and a section of \(A\) nonvanishing on the finite support because multiplication by this section induces isomorphisms on the corresponding lines over the full Artin scheme. No assumption of a regular lift above the preceding order enters (8).

## 4. The Calabi–Yau obstruction of an embedded Hilbert graph

Let \(V=H^0(A)=H^0(N)\), and let \(R_d\) be the image of \({\rm Sym}^d V\) in \(H^0(P,A^d|_P)\). A second compatibility, independent of \(L\), takes the following form at each regular previous order.

\[
                    {\rm Tr}_P(\beta_k^2 R_{2k})=0.                       \tag{9}
\]

For \(k=2\), (7) moreover tests the full \(H^0(A^4)\), even if \({\rm Sym}^4V\to H^0(A^4)\) fails to be onto.

**Graph calculation.** Fix \(\sigma\in V\) and write \(B_j=\mathbf C[\epsilon]/\epsilon^{j+1}\). In \(Y_{k-1}\times{\rm Spec}(B_{k-1})\) construct a graph locally given by \(t_i=\epsilon\sigma_i(z)+\cdots+\epsilon^{k-1}u_i(z)\). At first order the graphs glue as \(\sigma\) is a section of \(A\). Given them one order lower, choose arbitrary new coefficients locally. Their differences on overlaps, expressed in common base parameters on the graph, form a Čech cocycle in \(A\), since the top difference transforms only by the original linear change of the fiber parameter. A base change on the source induces an invertible change of graph base coordinates, since its reduction is the ordinary overlap on \(S\). The new coefficient enters linearly at this order, so \(H^1(A)=0\) gives a correction. This works at every available order. A graph over \(B_j\) factors through \(Y_j\) since \(t^{j+1}=0\). Its composite with \(F_j\) is an actual embedded flat Hilbert deformation in \(X_{B_j}\). Locally the ambient base coordinates restrict invertibly onto the graph base, and the two normal coordinates are functions on this base. Equivalently the proper map of the graph is finite, since it is quasi-finite on the reduced spaces, and is a closed immersion by Nakayama applied to its finite algebra and the closed immersion on the central fiber.

Consider the obstruction to extending this particular embedded deformation from \(B_{k-1}\) to \(B_k\). Choose the local regular order-\(k\) prolongations in §2 and choose arbitrary local highest graph coefficients. On overlaps, the target mismatch of the two mapped thickenings is multiplied by \(\epsilon^k\sigma^k\) on the graph. A new graph mismatch of order \(k\) contributes an element of the normal line \(v(A)\), and base changes contribute tangent vectors to \(S\). After taking the quotient by both, the resulting cocycle in \(I_P A^{-1}\) is therefore \(\sigma^k\) times the cocycle in (6). Terms involving higher graph coefficients have order at least \(k+1\) in this projected difference. Naturality of the connecting maps in (3), (6) shows that the actual embedded obstruction in \(H^1(N)\) has coordinate

\[
                              \beta_k\,\sigma^k|_P.                       \tag{10}
\]

**Why this obstruction is isotropic.** The fixed-determinant ideal-sheaf chart on a Calabi–Yau fourfold is the zero locus of an isotropic section \(s\) of an orthogonal bundle on a smooth base, with \(ds=0\) at the central point in a minimal chart. Here \(I=I_{S/X}\) has determinant \(\mathcal O_X\), is simple, and is the complex of the surjective pair \(\mathcal O_X\to\mathcal O_S\) in degree zero. Bae–Kool–Park identify the corresponding germ with the Hilbert germ (their \(q=-1\)) and the form-preserving comparison (82) is

\[
 H^1(N)\ \longrightarrow {\rm Ext}^1_X(I,\mathcal O_S)
        \ \xrightarrow{\partial}\ {\rm Ext}^2_X(I,I)_0 .
\]

For clarity, this comparison takes the obstruction of the specified graph to the obstruction of its ideal at every order. Set \(B=B_{k-1}\), \(B'=B_k\), \(I_B\) the flat family of ideals, and \(J\) its inverse image in \(\mathcal O_{X_{B'}}\). Then \(\epsilon^kJ=\epsilon^k I\). The quotient obstruction is represented on \(X_B\) by

\[
 0\to\mathcal O_S\to J/(\epsilon^k I)\to I_B\to0 .
\]

Local lifts split this extension, and their differences are exactly the normal cocycle of the preceding graph calculation. Forgetting the quotient map yields the Yoneda splice with \(0\to I\to\mathcal O_X\to\mathcal O_S\to0\). Indeed take a vector bundle \(D'\) surjecting onto \(J\) on \(X_{B'}\) and set \(K'=\ker(D'\to I_B)\). The first two terms of a flat resolution of \(I_B\) on \(X_{B'}\), restricted to \(X_B\), give the usual lifting two-extension

\[
 0\to I\to K'/\epsilon^k K'\to D'/\epsilon^kD'\to I_B\to0 .
\]

Here the first term is \({\rm Tor}^{B'}_1(I_B,B)\simeq I\) by \(B\)-flatness. This is precisely the boundary from the degree \(0,-1\) cohomology sheaves of the derived restriction, hence the usual obstruction to lifting the ideal. The maps \(K'\to\epsilon^k\mathcal O_{X_{B'}}\simeq\mathcal O_X\) and \(D'\to J\) induce a morphism to the spliced two-extension that is the identity at both ends. Derived adjunction, using \(I_B\) flat over \(B\), gives the stated comparison on the central fiber. The trace component vanishes since the determinant extends. Thus the form on this vector is the actual Serre form of (3), by Bae–Kool–Park Proposition 4.24(1).

Lift the graph's \(B\)-point arbitrarily to a formal arc in the smooth chart base. Its image under \(s\) has order at least \(k\), and its order-\(k\) coefficient is the compared obstruction, up to the conventional sign. The coefficient is independent of the order-\(k\) chart extension since \(ds=0\) at the point. The coefficient of order \(2k\) in \((s,s)=0\) says that the square of this obstruction under the central Serre form is zero. Using (3) and (10) gives \({\rm Tr}_P(\beta_k^2\,\sigma^{2k})=0\). Polarization in characteristic zero proves (9).

[Y. Bae, M. Kool and H. Park, arXiv:2208.09474v2, §§1.3–1.4, Theorem 3.19, proof of Theorem 4.6 before (69), (80)–(85) and Proposition 4.24(1)](https://arxiv.org/html/2208.09474v2) · [C. Brav, V. Bussi and D. Joyce, arXiv:1305.6302v4, §§5.4–5.5, Theorem 5.18(ii)–(iii)](https://arxiv.org/html/1305.6302v4) · [D. Huybrechts and R. P. Thomas, corrected arXiv:0805.3527v2, §§2.5, 3.1–3.3, derived-restriction obstruction](https://arxiv.org/html/0805.3527v2)

**Motion criterion.** If \(R_4=H^0(P,A^4|_P)\), the linear system \(V\) has no base point on the finite support of \(P\), so it contains a section invertible there. Powers of this section multiply the full degree-four image onto the finite spaces in all higher degrees. Equation (9) and perfection imply \(\beta_k^2=0\) at every step reached. In particular reduced \(P\) implies that all \(\beta_k=0\). More generally, if the full evaluations in (8) are onto as well, at each regular step one has

\[
                       \beta_k^2=0,\qquad a\beta_k=0
                                      \quad\hbox{on }P.                   \tag{11}
\]

It suffices then that \(a\) be a generator on each **nonreduced** local factor to force all regular lifts. The conclusion under the separate criterion of §3 does not require \(R_4\) onto. Locally at a nonreduced point where \(a\) is a nonunit, the socle of its Artin local ring contains a nonzero element killed by the maximal ideal, with square zero. Hence (11) alone permits genuine nonzero finite data there. The existence of an actual ambient realization of such socle data remains open.

There are tangent directions that survive even a nonzero such regular-lift obstruction. If \(\beta_k^2=0\), let \(Q\subset P\) be defined by its annihilator, locally trivializing the line of \(\beta_k\). The multiplication endomorphism by a local representative has square zero on each local algebra. Its total rank \({\rm length}(Q)\) is at most \(n/2\). Hence \(h^0(I_Q A)\ge h^0(A)-n/2=2\) by Riemann–Roch and nef-big vanishing. For every \(\sigma\) in this subspace the graph through order \(k-1\) has zero obstruction (10) and extends as an embedded family through order \(k\) after correcting the local embedded graphs by a cochain whose coboundary is the remaining normal cocycle. This assertion pays one further order for actual embedded deformations, not an infinite compatible arc when the mapped threefold has stopped.

When all regular lifts exist, the graph construction gives a compatible formal Hilbert arc for every \(\sigma\in V\). Thus the actual Hilbert scheme is **smooth** at \(S\) of dimension \(h\). For a proof, take a minimal presentation of its completed local ring as \(\mathbf C[[x_1,\ldots,x_h]]/J_0\). Any nonzero element of \(J_0\) would have a nonzero initial homogeneous polynomial which vanishes at all tangent vectors of these arcs. The tangent vectors fill \(V=H^0(N)\), an affine space over the infinite field \(\mathbf C\), a contradiction. This conclusion uses compatible finite graphs and the represented projective Hilbert functor. It requires no assertion that the full formal threefold algebraizes inside \(X\).

## 5. Evaluation on the specified \(P\), and the curves where it can fail

Write \(d=A\cdot D\). A failure of \(H^0(mA)\to H^0(P,mA|_P)\), \(m\ge2\), has a subscheme \(Z\subset P\) of least length \(t\le n\) giving failure. Knutsen's Propositions 3.1, 3.6–3.7 apply with \(k'=t-1\) since \(m^2 n\ge4(t-1)\). They supply an effective nonzero divisor \(D\) containing this actual \(Z\) scheme-theoretically, with

\[
              -2\le D^2,\qquad m d-t\le D^2\le md/2\le t,\qquad
                         mA-2D\ge0.                                     \tag{12}
\]

The last two non-strict inequalities in the chain of Knutsen have their stated equality exceptions. In particular \(md/2=t\) requires \(mA\equiv2D\) and \(m^2n=4t\). For \(m=4\), Hodge index also gives \(4d-t\le d^2/n\) and \(d\le t/2\le n/2\). Thus \(0\le d\le(2-\sqrt{4-t/n})n\le (2-\sqrt3)n\). This is an intrinsic constraint on a divisor containing a deficient subscheme of the actual \(P\).

For the explicit branch \({\rm Pic}(S)=\mathbf Z A,\ n\ge4\), \(A\) is ample. To see very ampleness, observe that a failure on length at most two would give the same criterion with \(m=1,\ k'=t-1\le1\), \(D=jA\), \(j\ge1\), so \(jn/2\le t\le2\). The only equality case would be \(n=4,\ j=1,\ t=2\), incompatible with \(A\equiv2D\). For \(m\ge3\) (12) would give \(mjn/2\le t\le n\), impossible. Thus the full evaluations are onto in every degree \(m\ge3\), for every such \(P\), with all multiplicities. Very ampleness gives a birational, fixed-component-free linear system. Saint-Donat Theorem 6.1(ii) gives normal generation, so \(R_4\) is onto as required by §4.

There is one degree-two exception to deal with if \(P\) has nilpotents. Failure for \(2A\) implies \(j=1,\ t=n,\ Z=P,\ D\sim A\). In Knutsen's construction \(E'\) has determinant \(2A\), second Chern number \(n\), and a regular section vanishing at \(P\). Its sequence (2) in Proposition 3.4 and Proposition 3.6(ii),(vi) has subline \(A\) and quotient \(I_{Z'} A\) with \({\rm length}(Z')=n-A^2=0\). Since \(H^1(\mathcal O_S)=0\) this is \(A\oplus A\), making \(P\) a complete intersection of two members of \(|A|\). Conversely the Koszul resolution of such a complete intersection gives \(h^1(I_P(2A))=1\). Moreover the annihilator of degree-two evaluation in \(H^0(\omega_P A^{-2}|_P)\) is generated by an element which generates this line on **every** local factor. In fact the complete-intersection adjunction \(\omega_P\simeq (2A)|_P\) identifies it with \(1\in H^0(\mathcal O_P)\). Indeed the cokernel boundary to \(H^2(\mathcal O_S)\) from this Koszul resolution is dual to the restriction of that constant. The adjunction (2) from \(v\) and this other adjunction can differ by a local unit under trivializations, which preserves the assertion of generation. Equation (8) places \(a\beta_2\) in this one-dimensional annihilator, while \(\beta_2^2=0\) by (7). A nilpotent times any element vanishes at every reduced point, whereas a nonzero multiple of the generator is invertible there. Consequently \(a\beta_2=0\) in the full ring also in the exceptional case. For \(k\ge3\) degree-\(k\) evaluation is already onto. This proves the Picard-generator statements in the introduction, with no evaluation assumption on an unspecified configuration of points.

[A. L. Knutsen, *On kth-order embeddings of K3 surfaces and Enriques surfaces*, arXiv:math/0008169, final preprint v2, Propositions 3.1, 3.4, 3.6 and 3.7](https://arxiv.org/abs/math/0008169) · [B. Saint-Donat, *Projective models of K-3 surfaces*, Amer. J. Math. 96 (1974), 602–639, Theorem 6.1(ii), pp. 623–626](https://doi.org/10.2307/2373709)

For arbitrary intrinsic Picard rank, degree-four evaluation can genuinely fail on a K3. For instance take a smooth quartic surface containing a line \(C\), \(H_0\) its hyperplane class, and \(A=2H_0\). There are smooth examples, including a Fermat quartic with a line given by two proportional coordinate pairs whose proportionality constants have fourth power \(-1\). Now \(n=16,\ \deg(A^4|_C)=8\), so sixteen distinct points of \(C\simeq\mathbf P^1\) cannot be separated by \(H^0(A^4)\). This checks the evaluation inference on a projective K3 only. It is not an example of the required normal inclusion in a projective fourfold or a positive minimal metric.

The ambient numerical conditions do restrict how (12) can occur. At ambient rank two, \({\rm NS}(X)_{\mathbf R}\) is spanned by \(H,L\), and \(L|_S\equiv0\). Consequently every intrinsic curve \(C\subset S\) has ambient numerical class on the same ray, its position there determined by \(H\cdot C\). If \([S]=c\ell^2\), a prime divisor \(B\) on \(X\) satisfies \(B H[S]=c B H\ell^2\ge0\) by nefness, even when \(S\subset B\). Therefore \(B|_S\) is numerically a **nonnegative** multiple of \(H|_S\). In particular there is no ambient prime divisor with negative intersection on one of the deficient curves. These facts impose no positive lower bound for \(A\cdot C\) in terms of \(n\) when \(A\) is an arbitrary intrinsic normal subline. The existence of the ambient embedding with (12) and positive minimal mass is still open.

## 6. The ambient fourfold in the isolated rank-two branch

Suppose now \(\rho(X)=2\), with \(L\) nef of numerical dimension two, \(L|_S\equiv0\). In this section \(A\) need not be nef and big and no metric hypothesis is used. We first verify in cohomology

\[
             [S]=c\ell^2,\qquad c={H^2[S]\over H^2\ell^2}>0,\quad
             \ell=c_1(L).                                                  \tag{13}
\]

The cohomology class \(\ell^3\) vanishes because positive representatives of \((\ell+\epsilon H)^3\) have mass against \(H\) tending to zero by numerical dimension and nefness. Their currents tend weakly to zero because all test forms have norm bounded by a constant times the mass for positive currents. Thus their cohomology classes tend to zero. With \(u=[S]-c\ell^2\), the class \(Hu\) pairs trivially with \(H,\ell\). Under inverse hard Lefschetz for \(H^2:H^2(X)\to H^6(X)\), \(Hu\) gives a rational \((1,1)\)-class perpendicular to all of \({\rm NS}(X)_{\mathbf R}\) for the divisor Hodge-index form. This form is nondegenerate there, so \(Hu=0\). Also \(u^2=0\), since \([S]^2=\ell^2[S]=\ell^4=0\). Hodge–Riemann on primitive real \((2,2)\)-classes gives \(u=0\).

**Theorem.** If \(S\) is isolated in the reduced Hilbert scheme under (13) arising as above, then \(X\) is a simply connected strict Calabi–Yau fourfold. In particular \(H^0(X,\Omega_X^j)=0\) for \(0<j<4\).

Take a connected finite étale Beauville–Bogomolov product cover \(\pi:\widetilde X\to X\). Its projectivity gives each factor a polarization by restriction. The preimage of the simply connected smooth \(S\) is a disjoint union of K3s \(S_i\) each mapping isomorphically to \(S\). Normal bundles pull back isomorphically, so \(\int_{S_i}c_2(N_{S_i/\widetilde X})=0\) for every \(i\). Pullback of (13) gives the *sum* \(\sum_i[S_i]=c\,\pi^*\ell^2\).

If \(\widetilde X\) is an irreducible holomorphic symplectic fourfold with form \(\omega\), write \(\widetilde\ell=\pi^*\ell\). Fujiki's quartic formula gives \(q(\widetilde\ell)=0\) from \(\widetilde\ell^4=0\). The Beauville form pairs \((1,1)\) trivially with \((2,0)\) and \((0,2)\). Polarizing the same quartic therefore gives \(\int_{\widetilde X}\widetilde\ell^2\omega\bar\omega=0\). Consequently

\[
              \sum_i\int_{S_i}\omega|_{S_i}\,\overline{\omega|_{S_i}}=0 .
\]

Every term is nonnegative, and is strictly positive if the holomorphic two-form on that surface is nonzero, by the pointwise norm identity in complex dimension two. Thus every lift is Lagrangian. Symplectic contraction identifies its normal bundle with \(\Omega^1_{S_i}\), of second Chern number 24, contradicting zero.

If the cover has a positive-dimensional torus factor, every \(S_i\) projects to a single point of the torus by the Albanese of a K3. Translating that point gives an actual moving family of the embedded surface upstairs. If the cover is \(T_1\times T_2\) for two K3s, at least one projection of \(S_i\) is dominant. Indeed, if neither is dominant, dimension two forces both images to be curves and the embedded image to be their entire product with its reduced structure. Each curve has rational normalization, since a dominant morphism from a normal K3 factors through the normalization and a nonzero one-form on that curve would pull back to a nonzero holomorphic one-form on the K3. The product is then birational to \(\mathbf P^1\times\mathbf P^1\), impossible for a K3. A dominant morphism between smooth K3 surfaces is an isomorphism. Its Jacobian determinant is a nonzero global section of the trivial relative canonical line, so it is everywhere étale, and a connected finite étale cover of the target K3 has degree one.

Thus \(S_i\) is a graph of a morphism \(g:T_1\to T_2\), interchanging factors if needed, with normal \(g^*T_{T_2}\). A dominant \(g\) would have second Chern number 24. A constant \(g\) can be varied by its target point. If its image is a curve, factor \(g=\varphi\circ f\) through the normal Stein curve of \(g\), which is \(\mathbf P^1\) by \(H^1(\mathcal O_{T_1})=0\). Varying \(\varphi\circ h\circ f\) for \(h\in{\rm PGL}_2\) gives a positive-dimensional family of distinct graphs because the stabilizer of the nonconstant finite-to-its-image map \(\varphi\) is finite, since it acts faithfully on the finite function-field extension over its image.

These upstairs families give genuine motion downstairs. A Galois closure of the split cover retains the same simply connected factors and an isogenous torus, by covering theory. The deck translates of one chosen \(S_i\) are disjoint, with trivial stabilizer, since each projects isomorphically. In a proper flat small family through \(S_i\), the locus where it meets any fixed nonidentity translate of itself is closed by properness and misses the initial parameter. Shrink the parameter to avoid the finitely many such loci. The disjoint union of deck translates of the family is invariant, flat and descends by finite étale descent to a flat family of embedded surfaces on \(X\). A locally constant image downstairs would force the chosen upstairs family to stay among finitely many lifts of that fixed image, contradicting motion.

The only remaining four-dimensional factorization in Beauville's theorem is one simply connected strict Calabi–Yau fourfold. Its holomorphic Euler characteristic is 2. Holomorphic forms pull back injectively under the cover and \(K_X\) is trivial, so \(\chi(\mathcal O_X)=2\) as well. Hirzebruch–Riemann–Roch and étaleness give \(2=(\deg\pi)\chi(\mathcal O_X)\), so \(\deg\pi=1\). This proves the theorem. In this remaining case \(c_2(X)[S]=24\) by the tangent-normal sequence and \(\int_S c_2(N)=0\). Formula (13) and Riemann–Roch on \(X\) give \(\chi(X,mL)=2+m^2/c\), so \(1/c\) is a positive integer for the chosen Cartier \(L\).

[A. Beauville, *Variétés kählériennes dont la première classe de Chern est nulle*, J. Differential Geom. 18 (1983), §5, Théorème 2, and §8 for the period form](https://math.univ-cotedazur.fr/u/beauvill/pubs/jdg.pdf) · [A. Fujiki, *On the de Rham cohomology group of a compact Kähler symplectic manifold*, Adv. Stud. Pure Math. 10 (1987), 105–165, Theorem 4.7](https://doi.org/10.2969/aspm/01010105)

## 7. The actual metric, the numerical conclusion and the outstanding case

There is a fixed-level metric contradiction under any of the criteria giving all regular \(F_k\). Suppose \(\lambda=\nu(T_{\min},S)>0\), and that \(T_{\min}\) has no positive divisorial part along any prime divisor containing \(S\). Let \(J_m=\mathcal I(mT_{\min})\). At the generic point of \(S\), blowing up the smooth codimension-two center bounds its order \(k_m>m\lambda-2\). Indeed the Jacobian has order one, and local integrability against the generic exceptional coefficient requires \({\rm ord}_E(g)+2>m\,{\rm ord}_E(T_{\min})\). The pullback coefficient is at least \(\lambda\), already by the generic pointwise Lelong upper bound on local psh weights or by ordinary orders of their Demailly approximants. Generic integrability on each divisor of zero generic Lelong number implies \(Q_m=(J_m)_{\eta_S}\) has no height-one support in the regular surface local ring. For \(m\) large it is proper, hence maximal-ideal-primary. Fix \(m\) with \(k_m>5H^2[S]/(A\cdot H|_S)\), and choose \(b_m\) with \(\mathfrak m_{\eta_S}^{b_m}\subset Q_m\).

Nadel vanishing applied to \(mT_{\min}+(5-j)\omega_H\), \(1\le j\le4\), gives Castelnuovo–Mumford 0-regularity and global generation of \(J_m(mL+5H)\). Pull a global generator back to an actual regular \(F_k\). It vanishes through order \(k_m-1\) at the generic point and hence in these successive coefficients on all \(S\). A first nonzero coefficient of degree \(r\ge k_m\) is a section of \((5H)|_S\otimes A^{-r}\), since \(L|_S\simeq\mathcal O_S\). Its ample degree is negative. So every generator vanishes on \(Y_k\). At the generic point \(Y_k\) is an embedded curvilinear thickening, where the image of \(\mathfrak m_{\eta_S}\) generates \((t)\). Taking \(k\ge b_m\) contradicts the nonzero image of \((t^{b_m})\) in its ring. This tests one fixed ideal of the actual metric and retains every normal-jet order in that ideal. A positive coefficient on a different surface or a nonminimal metric does not identify the required \(\lambda\).

At rank two a positive divisorial component already gives a section of a positive power of \(L\) if \(q(X)=0\). Indeed the functional \(D\mapsto \ell^2 H D\) is nonnegative on pseudoeffective divisors by nefness, zero on \(\ell\) and positive on \(H\). A divisorial component of a positive current in \(\ell\) must therefore be positively proportional to \(L\). Rationality of the proportion follows by intersection with \(H^3\), and a numerically trivial line bundle is torsion for \(q=0\).

Likewise, one actual reduced Hilbert curve through the smooth null \(S\) gives such a section under the same divisor-face and irregularity hypotheses. The smooth integral general members \(S_t\) remain \(L\)-null, since \(L H[S_t]=0\) by numerical constancy and \(L\) is nef. On a smooth surface positivity against an ample class detects a nonzero nef class. The union of the members dominates a prime divisor \(D\), since an irreducible moving family over a curve cannot fill a fixed surface. On a resolution of the incidence threefold the pullback \(M\) of \(L\) and a general parameter fiber \(F\) are nef, with \(F^2=0\) and \(MFH'=0\) for any ample \(H'\) by nullity on the members. In the divisor Hodge-index form with \(H'\), \(F^\perp\) is negative semidefinite with radical \(\mathbf R F\). As \(M^2H'\ge0\), \(M\) is numerically proportional to \(F\). Thus \(M^2\equiv0\), giving \(L^2 H D=0\) by generically finite pushdown. The same rank-two and torsion argument supplies a positive power with an actual section.

[A. Nadel, Ann. of Math. 132 (1990), 549–596](https://annals.math.princeton.edu/1990/132-3/p04) · [J.-P. Demailly, *Multiplier ideal sheaves and analytic methods in algebraic geometry*, §5, Theorem 5.11](https://www-fourier.ujf-grenoble.fr/~demailly/source_files/pdf/trieste.pdf) · [J.-P. Demailly, *Regularization of closed positive currents and intersection theory*, Proposition 3.1, local approximants](https://www-fourier.ujf-grenoble.fr/~demailly/manuscripts/regularization.pdf)

**Remaining geometry.** In the nef-big, rank-two isolated branch the ambient variety must be strict Calabi–Yau. The actual sequence of regular mapped jets must terminate at some first \(k\) if \(S\) is isolated, or independently if the stated positive-primary metric hypothesis holds. That first nonzero \(\beta_k\) lies in the full finite space (6) and satisfies both (8) and (9), additionally (7) for \(k=2\). When \({\rm Pic}(S)=\mathbf Z A\) with \(n\ge4\), it must have a nonzero component at a nonreduced local factor where the true \(d\log L\) residue is a nonunit. For other \(S\), failure of the full evaluation has the concrete curve witness (12). Failure of the multiplication map from products in (9) is a separate possibility even when the full evaluation is onto. Neither ambient nefness, (13), nor positive generic minimal mass has here been shown to force reduced \(P\), a unit \(a\), or normal generation and separation in general. No counterexample to the projective isolated positive-minimal-mass configuration has been constructed.

At a curvilinear double point \(\mathcal O_{P,p}=\mathbf C[\eta]/(\eta^2)\) with \(a(p)=0\), (11) leaves multiples of the socle \(\eta\). If this occurs at \(k=2\), (7b)–(7c) already identify the fourth free center that cannot exist. The next test is the *embedded* obstruction in the at-least-two-dimensional surviving subspace \(H^0(I_Q A)\) at the next order, when the regular threefold stopped. Determine whether an actual embedded deformation can continue by allowing the zero scheme of its normal direction to move. The fixed singular second residue alone does not decide the new obstruction. For first regular failure at \(k>2\), the lower regular jet coefficients also enter the later inverse-series test. A distinct remaining branch has base or contracted curves for \(|A|\). An \(A\)-small deficient curve in (12) is numerically \(L\)-null in \(X\), but numerical nullity alone does not extend it to a new null surface.

The full ambient Picard restrictions on all powers of \(I_S\), the simultaneous cohomology of intersecting actual surface-primary schemes, other types of positive surfaces, and nonnef or isotropic normal sublines remain open. The effective nef and effective movable orbit covers for the faithful actual groups in arbitrary dimension, both general unmarked finiteness statements, absolute-to-relative passage, and the Li rational-hull, stabilizer and non-\(\mathbf Q\)-factorial Cartier representation bridges have not been proved. A local section is only one classwise input to those obligations.

A symbolic composition over \(\mathbf Q(f,g,b,C_f,D_f)\) checked (7a) through degree four, with coefficients \(0,1,0,0,0\) in the composed graph. For the double point the normal form of \(w^3\) modulo \((z^2,zw^2,w^4)\) was \(w^3\). The general necessity (7c) uses the regular-sequence proof above.

**Inputs and ownership.** Read the fixed original mission, definitions and formulation precision, root AGENTS, the research-line and runtime instructions, obstacle packet, own journal, and own R7–R9. The initial filename discovery displayed unrelated filenames only. No full packet, informed manuscript, other Boss proof, registry solution or token was read. The verified SHA-256 values were 4154d955f2d9199181ab9b47af71d64bfbf1d8da17101a56a5587d0a28c6eb16 for the obstacle packet, f4c92a73391312025af04f568620da275769bf41692a1feb6b9c99e684181594 for the dispatch, and 4c9cbea7a0f0b02c0726a310fd0081e8c7126510eb161386783b043ddc275018 for the previous journal. Own predecessor SHAs are 85f1c3112b363ea31a9894a939c053993758a26d5f487b6d3a8962802a574c10, 454ba26e0a51d9ac03a2807f62c264106d5e521e6c3aad1f8dbf3951bd4c3904, and bbcb6f430209bcd1e8bb271dd078ff2e2048eb74b5eca75e2def222aa7e794bd, respectively. The computations used here are proved in the text. The explicit fixed-level metric contradiction works independently of R9's separate finite valuation bound. Only Main publishes.

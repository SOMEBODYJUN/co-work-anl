# Round 027 · Two earlier cubic moments and all pencils with an ordinary node

The arbitrary-dimensional absolute and relative Morrison–Kawamata A+B+C conjecture remains **OPEN**. This independent author candidate continues the specified quadratic free tenth on a punctured K3.

Let \(S\) be a smooth projective complex K3 of self-intersection zero in a smooth projective fourfold with trivial canonical bundle. Suppose that the saturated span of the global normal sections is the ample generator \(A\) of \({\rm Pic}(S)=\mathbb ZA\), with \(n=A^2\ge4\). The inclusion \(A\hookrightarrow N_{S/X}\) has finite planar complete-intersection zero scheme \(P\) of length \(n\). Start at a first failed regular quadratic and take the actual tenth image on \(U=S\setminus P_{\rm red}\) of I24. A point is initially charged when its quadratic determinant residue is nonzero in \(\mathcal O_{P,p}\).

**Eleventh-order result.** If every initially charged noncurvilinear ideal \(I_p\) contains an element with ordinary nodal quadratic part, the specified tenth image extends compatibly and uniquely to free order eleven on \(U\). In particular \(b_p^{10}\in I_p^9\) everywhere. All initial charges on these ideals, all actual lower coefficients, arbitrary initially charged curvilinear factors and arbitrary initially uncharged planar lci factors are allowed. There is no condition on the branches, multiplicities, or tangencies of a primitive carrying curve. In simultaneous local coordinates the new class of noncurvilinear ideals is \((xy,X(x)+Y(y))\) for arbitrary orders \(a,d\ge2\). The ordinary node belongs to the pencil of the ideal, independently of the geometry of a potential carrier.

For unrestricted planar lci factors, (4)–(7) below compute or bound the actual seventh projection from the fixed cubic on a doubled pencil. Any nonzero global obstruction must have a participating initially charged noncurvilinear point where, for general \(g\in I_p\),
\[
                         \ell(Rg^7\Psi_{11,p})\ge N_p/2 .
\]
Equation (10) gives the simultaneous inequality and its strictness conditions. At such a point every nonzero quadratic initial form in \(I_p\) is proportional to the square of the same linear form, or \(I_p\subset\mathfrak m_p^3\). The example in §5 has generic directional rank asymptotic to \(2N_p/9\) on actual punctured charts. Another unbounded example has zero apolar top and a nonzero seventh projection.

## 1. A recurrence on the doubled pencil for every planar lci

Use a common formal ambient chart with its ambient surface coordinates as moving base, a linear local first-order baseline, fixed line and determinant frames, and the reverse overlap orientation of I26 (6). Put \(R=\mathbb C[[x,y]]\), let \(I=(g,f)\) be primary of colength \(N\), and let \(D_R=H^2_{\mathfrak m}(R)\). Write \(b\) for the actual common quadratic coefficient in this orientation and \(C_3\in R_f\) for the actual cubic of that chart. Both are fixed as we truncate the *same* preceding image at different orders. Choose representatives of all chart coefficients from that image. In particular
\[
         b^j\in I^{j-1}\quad(2\le j\le9).
\]
Changing a representative by an element of \(I\) preserves these tests by binomial expansion. Since \(b^2=fu+gv\), the cubic discrepancy is, up to orientation, \(2b^2/(fg)\). Its split gives \(C_3=c_3\pm2v/f\) with \(c_3\in R\), because \(R_f\cap R_g=R\). In particular \(fC_3\in R\). The proof below keeps the actual \(C_3\).

Set \(D=R/(g^2)\), \(\mathcal Q=D[1/f]\), and \(z=b/f\) there. A class in \(\mathcal Q/D\) maps injectively to \(D_R\) by \(L\mapsto[\widetilde L/g^2]\). Indeed, for \(L=r/f^j\), its image vanishes precisely when \(r\in(f^j,g^2)\) by the generalized fraction test for a regular sequence. One proof computes the Čech direct limit over \((f^k,g^k)\), cancelling the separate extra powers by regularity of either parameter modulo a power of the other. This also identifies regularity of a doubled-pencil expression with vanishing of its full fraction in the surface.

For \(i\ge3\) with the preceding free order \(i\) attained, the integral inverse-overlap formula gives
\[
 \begin{split}
 L_i&=g C_3 z^{i-2}+\lambda_i fz^i\in\mathcal Q,\qquad
              \lambda_i=\frac{2}{i-1},\\
 g^{i-3}\Psi_{i+1}
   &=A_i[\widetilde L_i/g^2],\qquad
              A_i=\frac{(2i-1)!}{(i+1)!(i-2)!}.                         \tag{1}
 \end{split}
\]
In the integral with kernel of exponent \(i-3\), the terms with at most \(i-2\) factors are regular on the \(f\)-chart. The two terminal terms at degree \(2i-1\) take one cubic in \(H^{i-1}\) and the first derivative of the leading coefficient of \(H^i\). They give respectively \(A_i[b^{i-2}C_3/(g f^{i-2})]\) and \(A_i\lambda_i[b^i/(g^2 f^{i-1})]\). This calculation uses equality of the previously realized chart coefficients, including those above the cubic. The actual ninth and tenth give \(L_8,L_9\in D\). [Own I13, §2](round013.md) · [Own I14, equation (11)](round014.md) · [Own I26, equation (6)](round026.md)

Here is the additional identity. For *any* \(V\in R\), put \(z_*=(b-gV)/f\in\mathcal Q\). Since \(g^2=0\) in \(D\), one has
\[
 (i-1)L_i
   =z_*^{\,i-2}\bigl\{(i-1)g C_3+2f z_*^2+2i\,gV z_*\bigr\}.            \tag{2}
\]
The expression in braces is affine in \(i\). Its second difference gives, for \(i\ge5\),
\[
 (i-1)L_i=2(i-2)z_*L_{i-1}-(i-3)z_*^2L_{i-2}.
 \qquad
 9L_{10}=16z_*L_9-7z_*^2L_8.                                             \tag{3}
\]
The identity takes place before reduction modulo \(D\). Multiplication by \(z_*\) need not preserve \(D\), so (3) does not assert that \(L_{10}\in D\). The coefficient \(2i\) in (2) accounts for arbitrary normal changes of the representative on the doubled pencil.

For every lift \(b_0\) of the initial charge write \(b=b_0+fM+gV\) and take \(z_*=b_0/f+M\). Then
\[
 \begin{split}
 W(b_0)&=D+D(b_0/f)+D(b_0/f)^2\ \subset\mathcal Q,\qquad L_{10}\in W(b_0),\\
 ((g^2,f^2):(fb_0,b_0^2))\;g^7\Psi_{11}&=0,\\
 \rho(g):=\ell(Rg^7\Psi_{11})
       &\le\ell(W(b_0)/D)
         =4N-\ell\bigl(R/(g^2,f^2,fb_0,b_0^2)\bigr).                     \tag{4}
 \end{split}
\]
Indeed \((1,z_*,z_*^2)\) spans \(W(b_0)\) over \(D\), and the last two inputs in (3) are integral. Clearing \(f^2\) gives both the colon and the length, using \(\ell(R/(g^2,f^2))=4N\). This works for each lift, with its own \(M,V\). It does not require the generic pencil member to be reduced.

There is also an *exact* version that retains the actual cubic. With \(H=g f b^8 C_3+(2/9)b^{10}\in R\),
\[
         K_g:=(g^2,f^9):H
               =({\rm Ann}_R\Psi_{11}:g^7),\qquad
         \rho(g)=\ell(R/K_g).                                              \tag{5}
\]
This follows from \(L_{10}=H/f^9\) and (1). The harmless nonzero scalar \(A_{10}\) does not affect the ideal. The exact directional scheme depends only on the actual moment and the element \(g\). Changes of parameters, line frames or complementary generator that describe this same projected class preserve the rank and transport its annihilator. For a fixed generating pair, take any eight distinct scalars in \(g_\lambda=g+\lambda f\). Polarization of the degree-seven power gives
\[
    \bigcap_\lambda K_{g_\lambda}=({\rm Ann}\Psi_{11}:I^7),\qquad
    \sum_\lambda g_\lambda^7 K_{g_\lambda}\subset{\rm Ann}\Psi_{11}.       \tag{6}
\]
For each direction the actual chart expression (5) may be evaluated in its own frames. Complementary shears and the determinant orientation give the same intrinsic multiplications in a common frame. This is a test one row below the degree-eight apolar polynomial, with a colon upper bound available even without the detailed value of the common cubic. At any reached order \(q\ge5\), the same proof of (2)–(4) uses the actual orders \(q-1,q\) and bounds \(g^{q-3}\Psi_{q+1}\). A higher-order assertion on a reduced global carrier needs a separate reduction to such a curve.

## 2. The signed degree of the entire primitive class

Assume a nonzero eleventh tuple. By I25, its full annihilator scheme lies on one reduced integral \(C\in|A|\), and it has at least one participating initially charged noncurvilinear point. Serre duality and the surjection \(H^0(S,12A)\to H^0(C,12A)\) identify the entire prescribed tuple with the principal parts of a unique rational section of \(\mathcal O_C(-11A)\). At a point \(p\) of \(C\), set \(B=R/(c)\) for its completed local ring and \(B^\nu=\prod_j\mathbb C[[t_j]]\) for the normalization. In a regular local frame of the line denote the scalar by \(v\). The exact local annihilator in \(B\) is \(B\cap v^{-1}B\). Every branch restriction of this nonzero rational section is nonzero. Let \(\pi_p(v)=-\sum_j{\rm ord}_j(v)\), counting zeros with their signs.

Choose \(g\) attaining all the least branch orders of \(I\) on \(C\), a common open condition on a complex pencil. Thus \(e_p=\sum_j{\rm ord}_j(g)\). The full class and its seventh projection satisfy
\[
 \begin{split}
 \pi_p(v)&=7e_p+\pi_p(g^7v)\le7e_p+\rho_p(g),\\
 K_g/(c)&=B\cap(g^7v)^{-1}B .                                             \tag{7}
 \end{split}
\]
Indeed for any nonzero rational scalar \(w\), subtracting
\(\ell(B/(B\cap wB))\) from \(\ell(wB/(B\cap wB))\) gives \(-\sum_j{\rm ord}_j(w)\). One can compute the index on \(B^\nu\) since \(wB^\nu/wB\) and \(B^\nu/B\) have equal finite length. At \(w=g^7v\) the first, positive term of the index is the length of the cyclic module of the actual projected functional. The notation in (7) uses \(c\in{\rm Ann}_R\Psi_{11}\). In particular at every point (5) is an additional equation on the possible \(c\).

For clarity, the full local matching requirement on an arbitrary singular germ of this carrier is as follows. Let \(\mathfrak d=(B:B^\nu)=\bigoplus_j t_j^{\kappa_j}\mathbb C[[t_j]]\) be the conductor. Choose representatives \(h_1,\ldots,h_\delta\) of a vector-space basis of \(B/\mathfrak d\), whose dimension equals \(\delta=\ell(B^\nu/B)\) for the plane Gorenstein curve. Equivalently one may use any basis without needing its cardinality. Fix a local dualizing generator \(\eta\) and denote its restrictions by \(\eta_j\). Under the same line trivializations and residue orientation as the local functional, one must have
\[
 \begin{split}
 {\rm Res}_{t_j}\!\bigl(t_j^{\kappa_j+m}v_j\eta_j\bigr)
       &=\Psi_{11,p}({\bf 1}_j t_j^{\kappa_j+m}) &&(m\ge0,\ \text{every }j),\\
 \sum_j{\rm Res}_{t_j}\!\bigl((h_k)_jv_j\eta_j\bigr)
       &=\Psi_{11,p}(h_k) &&(\text{every }k).                              \tag{8}
 \end{split}
\]
Branch idempotents occur only after multiplication into the conductor. These are all tests, since the first line spans each conductor branch topologically, with only finitely many terms detectable by a finite principal part, and the second spans its quotient. The dimension assertion follows as well by applying the plane-curve duality pairing to \(B\subset B^\nu\), whose dual inclusion is \(\mathfrak d\subset B\). Thus (7) bounds a scalar satisfying the *whole* prescribed functional, including the lower coefficients in (8). Existence of a function on a comparison scheme with the same length or pencil projection does not supply such a scalar. [Own I25, §5](round025.md) · [Own I26, §§3–4](round026.md)

Let \(T\) be the set of initially charged points with nonzero eleventh component. Write \(n_T=\sum_{p\in T}N_p\), \(n_U=n-n_T\). At \(p\in T\) use
\[
 \delta_p=\ell(B^\nu/B),\quad \alpha_p=N_p-\ell(B/IB),\quad
 \beta_p=\ell(gB^\nu/IB),\quad d_p=\alpha_p+\beta_p .
\]
Both summands in \(d_p\) are nonnegative. Comparing the two lengths of \(B^\nu/IB\) gives
\[
   e_p=N_p+\delta_p-d_p,\qquad
   G_T=1+n/2-\sum_{p\in T}\delta_p\ge0.                                    \tag{9}
\]
The genus remainder uses adjunction and allows the genus of the normalization and all other singularities. Every noncurvilinear \(p\in T\) pays \(d_p\ge1\). Indeed \(d_p=0\) would give \(c\in I\subset\mathfrak m^2\), \(IB=gB^\nu\). The two generators of \(IB\) force \(B^\nu\) to have at most two generators over \(B\), so the multiplicity of the curve is at most two, by reducing modulo a general transverse parameter on its branches. It is then two and \(c\notin\mathfrak m I\), so \(c\) is a minimal generator of \(I\). This makes \(IB\) principal. The endomorphism rings of a principal regular ideal and of \(gB^\nu\) are \(B\) and \(B^\nu\), contradicting the singularity. [Own I17, §2](round017.md) · [Own I24, §3](round024.md)

At an initially uncharged point I25's later-first-departure argument bounds its full cyclic length by \(6N_p\). It also bounds the signed index by the same number, including when the actual component vanishes. Outside \(P\) the scalar is regular. Summing (7), using that the pullback line has degree \(-11n\), gives the universal necessary condition
\[
 \boxed{\qquad
 \sum_{p\in T}\bigl(\rho_p(g_p)-N_p/2\bigr)
       \ \ge\ \tfrac32 n_U+7\Bigl(\sum_{p\in T}d_p+G_T-1\Bigr)
       \ \ge\ 0 .
 \qquad}                                                                   \tag{10}
\]
Indeed \(11n\le7n_T+7\sum_T\delta_p-7\sum_Td_p+\sum_T\rho_p+6n_U\), and \(T\) contains a noncurvilinear point. The choices of generic directions at the different points are independent. Formula (5) computes every summand using the actual first three chart coefficients and previous attained orders. Any larger bound from (4) must also pass (10). Lower moments of the hypothesized primitive tuple still have to satisfy (8).

## 3. Smooth and nodal pencil members

If \(I\) is curvilinear of length \(N\), a general \(g\) is smooth and can be chosen to attain the least valuations on \(C\). Use coordinates \(g,t\), take the complement \(f=t^N\), and choose \(b_0=t^{N-s}u(t)\) for a unit \(u\). Changes of complement rescale the determinant by a unit when necessary. The ninth power gives \(9s\le N\). In \(D=\mathbb C[[t]][g]/(g^2)\), (3)–(4) bound both components of \(L_{10}\) by pole order \(2s\), while its component modulo \(g\) is \(\lambda_{10} f(b/f)^{10}\), of pole order at most \((10s-N)_+\le s\). These statements include all normal shifts in the actual \(b\).

We will use the following elementary two-row calculation. Over \(O=\mathbb C[[t]]\), let \(L=h+k\epsilon\) on \(O[\epsilon]/\epsilon^2\) localized at \(t\). The cyclic polar module on this split ribbon has length
\[
 \ell\bigl((O[\epsilon]+L O[\epsilon])/O[\epsilon]\bigr)
       =\max\{0,-2{\rm ord}(h),-{\rm ord}(k)\},                            \tag{11}
\]
with \({\rm ord}(0)=+\infty\) and \(\epsilon^2=0\) understood. Multiplication has columns \((h,k),(0,h)\). For \(h\ne0\) the least Smith valuation is \(\min({\rm ord}(h),{\rm ord}(k))\), and the determinant has valuation \(2{\rm ord}(h)\). Summing the negative parts gives (11). At \(h=0\) there is only the column with \(k\). In particular the curvilinear contribution has
\[
                       \rho(g)\le2s\le 2N/9 < N/2.                         \tag{12}
\]

Now let \(I\subset\mathfrak m^2\) admit an element whose initial quadratic form is nonsingular. This is an open condition on the pencil, so choose a general \(g\) with this property that also realizes \(e_p\) on the actual carrier. Over \(\mathbb C\) its two transverse smooth formal branches can be taken as the parameters \(x,y\). Absorb its unit and write \(g=xy\). Subtract a multiple of \(g\) from the other generator to obtain
\[
         f=X(x)+Y(y),\quad {\rm ord}(X)=a\ge2,\quad {\rm ord}(Y)=d\ge2,
               \qquad N=a+d .                                              \tag{13}
\]
The length follows by restriction to the two axes or by the usual basis of their quotient by \(f\). These operations are invertible changes of ambient normal frames over the surface, with the same moving surface coordinates on the local ambient charts. A unit factor preserves the direction's rank and branch orders. Every such \(I\) has (13).

Put \(B_0=R/(g)\) and take \(b_0=U(x)+V_0(y)\) without constant term by retaining the two axis series of a representative. The ninth power implies that the restrictions have orders at least \(\lceil 8a/9\rceil,\lceil8d/9\rceil\), hence both are at least two, with zero values allowed. Define
\[
 s_x=\bigl(a-{\rm ord}(U)\bigr)_+,\qquad
 s_y=\bigl(d-{\rm ord}(V_0)\bigr)_+,\qquad S=s_x+s_y .
\]
These are the two pole orders of \(b_0/f\) on the axes and are independent of the lift. The ninth power alone gives \(9s_x\le a,\ 9s_y\le d\). A further necessary endpoint condition is
\[
                      a=9s_x\quad\Longleftrightarrow\quad d=9s_y.          \tag{14}
\]
Indeed \(b^9/f^8\) lies in \(B_0\), whose two normalized values have the same constant term. Either side of (14) means precisely that the corresponding branch has nonzero constant. The test retains the full equality of those constants when both are nonzero.

On the doubled node the inclusion
\[
 D\ \subset\ T_x\oplus T_y,\qquad
 T_x=\mathbb C[[x]][y]/y^2,\quad T_y=\mathbb C[[y]][x]/x^2
\]
has cokernel \(R/(x^2,y^2)\) of length four by taking the difference of the two restrictions. Its kernel presentation uses \((x^2)\cap(y^2)=(x^2y^2)\). Since \(X,Y,U,V_0\) have order at least two, \(b_0/f\) restricts to the pure Laurent functions \(U/X\) and \(V_0/Y\), with zero transverse coefficient on each doubled component. Therefore (4) gives pole bounds \(2s_i\) for each coefficient of \(L_{10}\) on component \(i\). Its reduced coefficient is \(\lambda_{10} f(b/f)^{10}\) and has pole order at most \((10s_i-a_i)_+\le s_i\), where \(a_i=a,d\). Regular shifts of \(b/f\) on the reduced axis do not enlarge these bounds. Formula (11) bounds the two split cyclic lengths by \(2s_x,2s_y\). Passing from the split quotient to the original \(D\) can increase cyclic length by at most four. Thus
\[
                         \rho(g)\le 2S+4\le 2N/9+4 .                       \tag{15}
\]
This argument did not assume that any branch of \(C\) is a pencil branch.

### The three endpoint checks

If \(S=0\) and the residue is charged, it is a socle multiple. Indeed \(b_0/f\) is regular on both axes, with distinct constants modulo \(B_0\). Subtracting a common regular element presents \(b=b_*+fM+gV\), \(b_*=\lambda X\) with \(\lambda\ne0\). In the split doubled ring \(Z=b_*/f\) is \((\lambda,0)\), so \(f(M+Z)^i\in D\) for every \(i\), since \(fZ^j=\lambda^j X\) for \(j\ge1\). Also \(X^2=fX-XY\) with \(XY\in g^2R\). Assigning all terms with \(fM\) in \(b^2\) to the \(f\)-part shows that the \(g\)-coefficient divided by \(f\) is regular on both normalized reduced axes. This follows from the remaining terms \(-\lambda^2XY/g+2b_* V+gV^2\). Hence \(C_3\) is regular there by the cubic splitting in §1. Formula (2) puts every \(L_i\) in \(D+gB_0^\nu\). The quotient of this module by \(D\) is \(g(B_0^\nu/B_0)\) of dimension one. This already gives \(\rho(g)\le1\).

In fact the actual four preceding moments make \(\rho(g)=0\) here. Put \(r_1,r_2\) for the constants of \(M+Z\) on the two axes, \(c_1,c_2\) for the constants of \(C_3\), and \(v_0=V(0)\). Modulo \(D\) the class of \((i-1)L_i\) in that one-dimensional quotient is the difference of
\[
             r_j^{\,i-2}\bigl((i-1)c_j+2i v_0 r_j\bigr),
                          \qquad j=1,2.                                   \tag{16}
\]
Here the term \(2f(M+Z)^i\) is integral. As a sequence in \(i\ge6\), the difference satisfies the monic recurrence with shift polynomial \((E-r_1)^2(E-r_2)^2\), including when a root is zero. Its values at \(i=6,7,8,9\) all vanish from the actual orders seven through ten, hence so does its value at ten. Conversely for a socle charge, multiplication by \(x\) or \(y\) makes \(b/f\) regular with equal constants on the axes, forcing \(S=0\) on every nodal slice. Polarization in eight such directions therefore gives \(I^7\Psi_{11}=0\) at every nodal-pencil socle charge.

For \(S>0\), (15) is already strictly below \(N/2\) for \(N\ge15\). At \(N=13,14\) use \(S\le1\). At \(N\le11\) positive \(S\) would require \((a,d)=(9,2)\) up to order, which violates (14). At \(N=12\), (14) leaves only \((a,d)=(10,2)\), \(S=1\), up to order. Now both body coefficients of \(L_{10}\) are regular. If its two split polar classes are zero, \(\rho(g)\le4\). Otherwise some transverse coefficient has a pole. Any \(u\in D\) for which \(uL_{10}\) is split-regular must then have zero constant. A unit body on the polar branch preserves the transverse pole, since the body of \(L_{10}\) is regular. Thus the split-regular products \(uL_{10}\) have zero body constant on both branches. Their possible difference in \(R/(x^2,y^2)\) lies in the maximal ideal of length three. The kernel cost in (15) falls to three, giving \(\rho(g)\le2+3=5<6\). For every nodal-pencil factor and every value of its initial charge this proves
\[
                   \rho(g)<N/2.                                           \tag{17}
\]

## 4. Global conclusion and the remaining local class

If every participating initially charged noncurvilinear point has a nodal pencil member, choose simultaneous directions as in §3 at those points. On participating curvilinear points use (12). Every summand on the left of (10) is strictly negative, while at least one noncurvilinear point belongs to \(T\). This contradicts (10), excluding a nonzero primitive tuple. More generally (10), (12) and (17) force a participating initially charged noncurvilinear point outside this entire class, with \(\rho_p(g_p)\ge N_p/2\). If there is another point with a strictly negative summand, or if the right side of (10) is positive, at least one such point has strictly larger rank. The criterion (10) tests all of them simultaneously.

In two variables the locus of squares in the projective space of quadratic forms is a smooth conic, which contains no projective line. The quadratic initials of an ideal \(I\subset\mathfrak m^2\) span a linear subspace. Failure of every nodal direction thus forces either zero quadratic space or precisely one line spanned by a square. This leaves, for instance, general double-tangent cuspidal pencils and pencils entirely of higher order. Their cubic support is still constrained by (4)–(10). A candidate carrier equation must annihilate the full image and its directional schemes, and its one global section must meet (8).

Vanishing of the obstruction gives the stated compatible free eleventh image on all of \(U\), unique as an embedded image by \(H^0(U,-12A)=0\). The sheared top moment then gives \(b^{10}\in I^9\) at every point. The unrestricted free eleventh, regular extension at \(P\), Hilbert motion, semiampleness and the full cone and finiteness assertions remain open.

## 5. Falsification by actual lower charts

The estimates permit a growing seventh projection, including examples where the apolar top is zero. For arbitrary \(a\ge3\), \(D_0\ge3\), take the regular sequence \(F=xy,\ G=x^a-y^{D_0}\) on the local smooth surface. Its only quadratic initial is the nonsingular \(xy\), distinguishing these ideals from the two-dimensional quadratic space in I26. In a smooth local fourfold with normal coordinates \(U_1,U_2\), use on \(D(y)\) the graph
\[
 U_1=Fz+y^{-s}z^2,\qquad
 U_2=Gz+x^{a-1}y^{-s-1}z^2 .
\]
Its determinant residue \(y^{D_0-s}\) is charged for \(0\le s<D_0\). On \(D(x)\) use \(w=(U_2+y^{D_0-1}U_1/x)/x^a\). Then
\[
 w=z+\Lambda z^2,\qquad
 \Lambda=\frac{x^a+y^{D_0}}{x^{a+1}y^{s+1}},\qquad
 U_1=Fw-y^{D_0-s}z^2/x^a,\qquad
 U_2=x^aw-y^{D_0-1}U_1/x .
\]
Reversion gives \([w^j]z^2=(-1)^{j-2}{\rm Cat}_{j-1}\Lambda^{j-2}\). If \(9s+8\le D_0\le10s+8\), the required graph coefficients through ten are regular on \(D(x)\), since all \(y\)-exponents start at \(D_0-(j-1)s-(j-2)\ge0\). At eleven the determinant of a trial discrepancy cancels \(x^a\) and the full Čech class is
\[
         \Psi_{11}=\pm16796[1/(x^9 y^e)],\qquad e=10s+9-D_0.
                                                                            \tag{18}
\]
Every term with positive degree in \(y^{D_0}/x^a\) in the binomial expansion has nonnegative \(y\)-exponent and dies in local cohomology. The exact annihilator is \((x^9,y^e)\). For \(h=xy+\mu(x^a-y^{D_0})\) every term of \(h^7\) involving \(y^{D_0}\) dies, and replacing even one \(xy\) by \(x^a\) raises the \(x\)-exponent from seven to at least nine. Thus
\[
       \ell(Rh^7\Psi_{11})=2(e-7)_+,\qquad
       h^8\Psi_{11}=\pm16796[1/(x\,y^{e-8})]
                 \text{ when }e>8,\quad 0\text{ otherwise}.               \tag{19}
\]
These directions form the whole affine pencil with nonzero \(xy\)-coefficient. At \(D_0=10s+1,\ s\ge7\), the entire degree-eight top vanishes by polarization and the generic seventh projection has length two. At \(D_0=9s+8\), fixed \(a\ge3\) and \(s\to\infty\), the genuine local rank \(2(s-6)\) divided by \(N=a+9s+8\) tends to \(2/9\). In the separate case \(D_0=8,s=0\), the socle gives zero seventh projection and a nonzero full eleventh class at every \(a\ge3\). Equations (18)–(19) keep the earlier actual charts and demonstrate why neither the top nor even the entire seventh projection alone guarantees a vanishing local obstruction. No projective fourfold realizing these local charts or a matching negative-line section is supplied by the construction.

One can test the earlier coarse primitive inequality on these same inputs. Take \(a=3\), odd \(s\ge11\), \(D_0=9s+8\), \(l=(D_0+1)/2\), and the formal curve \(c=(x-y)x(x-y^l)\). Its branch contacts give \(\delta=l+2=1+N/2\) and \(e_p=2+D_0+(l+1)\). Modulo \(I\), \(c=x^3=y^{D_0}\) is the socle. Thus \(L=\ell(B/IB)=N-1,\ \alpha=\beta=1\). Its \(I\)-order-zero apolar test annihilates the actual top, whose length from (19) is \(T=s-7\). The I25 upper bound before relaxing the measured top is \(2L+6e_p+2T=11N+2s-22\ge11N\). By contrast (15) and (10) exclude a single such contributing nodal-pencil point irrespective of the proposed carrier. For these particular charts, \(c\Psi_{11}\ne0\) also follows directly from its unique \(x^3\) term in (18), and the full cyclic length is \(9(s+1)\). This comparison tests exactly the old coarse inequality and apolar equation on a formal curve. It supplies no global matching principal part.

The new exact checker verifies the doubled-ring recurrence with arbitrary normal shifts, the split cyclic lengths by direct Laurent multiplication, the nodal endpoint arithmetic, and the full reversion and sheared projections in (18)–(19). The I26 source and journal prefix were hash-checked and the I26 exact certificate replayed byte-for-byte. The fixed mission, its definitions and obstacle packet, and the own I13, I14, I17, I24, I25 and I26 line are the inputs. This author candidate awaits nonauthor review. [Checker](round027-bridge-check.py) · [Exact stdout](round027-certificate.txt)

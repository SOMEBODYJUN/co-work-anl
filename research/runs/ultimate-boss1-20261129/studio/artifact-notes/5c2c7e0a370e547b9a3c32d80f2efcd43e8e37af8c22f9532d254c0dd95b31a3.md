# Independent round 016 — A doubled fixed curve cannot occur in the sextic K3 pencil

**Unreviewed theorem candidate.** Let \(X\) be a smooth simply connected complex projective threefold with \(K_X\equiv0\) and \(\rho(X)=2\). Let \(L\) be a nef line bundle on \(X\) such that
\[
          L^3=0,\qquad c_2(X)L=0,\qquad L^2\not\equiv0 .
          \tag{1}
\]
There is no connected-fibre morphism \(f:X\to B=\mathbb P^1\) with smooth geometric generic K3 fibre and \(L^2F=6\), where \(F=f^*\mathcal O_B(1)\). The new argument excludes both of the remaining nonnormal original fibres in round 015. It combines the intersection form on a surface through the fixed curve with the Hilbert scheme of curves in the given threefold. The exclusion of the entire pencil also uses the degree-six discriminant, its extension at the other fibres, and the two geometric generic exclusions proved in that predecessor. The complete arbitrary-dimensional Morrison–Kawamata A+B+C problem remains open.

## 1. The precise inputs from the preceding round

Use \(H=L+F\), which is ample. Indeed \(L,F\) are distinct nef boundary rays in a two-dimensional divisor space, as \(L^2F=6\), \(F^2=0\) and both cubes vanish. The canonical bundle is trivial by simple connectedness, the exponential sequence and numerical triviality. The rank-two intersection argument with vertical prime divisors gives irreducible fibre supports. If a fibre is \(mD\), with \(D\) prime Cartier, threefold Riemann–Roch gives \(\chi(\mathcal O_X(D))=2/m\), since \(c_2(X)F=24\). The mixed Euler characteristic for \(L+D,L,D\) gives \(L^2D/2=3/m\). Thus \(m=1\). Adjunction, flatness and the arithmetic genus of the generic fibre give \(\omega_S=\mathcal O_S\) and \(h^1(\mathcal O_S)=0\) for each integral Gorenstein scheme fibre \(S\).

For \(j>0\), the actual bundles \(f_*L^j\) commute with passage to the fibres and have rank \(r_j=2+3j^2\) and degree \(-r_j\). The higher direct images vanish by Kodaira vanishing after a positive twist from \(B\). A nonzero section of a positive multiple of \(L\) would give semiampleness by threefold log abundance. The resulting numerical-dimension-two Chern-null contraction requires Picard number at least three by Oguiso's result cited in round 015 §1. Splitting on \(B\) consequently gives
\[
 f_*L^j=\mathcal O_B(-1)^{r_j},\qquad
 f_*H=\mathcal O_B^5,\quad f_*(2H)=\mathcal O_B(1)^{14},\quad
 f_*(3H)=\mathcal O_B(2)^{29}.                                      \tag{2}
\]
In particular \(V=H^0(X,H)\) maps isomorphically to \(H^0(S,A)\), \(A=H|_S=L|_S\) up to a constant line, on every original fibre. These are the five sections used throughout the argument.

The fixed-section and the finite double-scroll geometric generic cases were excluded in round 015 §9. In the first, the closure of the unique fixed curve would restrict to a negative-square divisor on the generic K3. Every divisor on \(X\) restricts numerically to a multiple of its positive-square polarization. In the second, the covering involution extends on \(X\) and fixes \(L,F\). Its action on the three-form is positive by the invariant Euler characteristic on the finite quotient, using (2), and negative from the action on the generic K3 over the base. We therefore take the generic model to be a smooth \((2,3)\) in \(\mathbb P^4\), including the case of a rank-four generic quadric.

For an original point \(z\in B\), let \(d_{j,z}\) be the cokernel length of \(\operatorname{Sym}^j V\otimes\mathcal O_B\to f_*(jH)\) for \(j=2,3\), and \(w_z\) the discriminant order of the primitive quadric and the primitive cubic modulo its linear multiples. Put \(D_j=\sum_z d_{j,z}\). The determinant and Hilbert-chart calculations of round 015 §§2–7 give
\[
\begin{split}
  0\le D_2\le14,\qquad
  \sum_z w_z&=-84+412D_2-98D_3,\\
  5w_z+490d_{3,z}-2043d_{2,z}&\ge0
                       \quad\text{for }z\notin\mathcal E .           \tag{3}
\end{split}
\]
The first identity can be recovered from the primitive equation degrees. The saturated kernel of quadratic multiplication has degree \(-q_2\), where \(q_2=14-D_2\), and its inclusion in the constant space of quadrics gives \(q_2\ge0\). Modulo its five linear multiples the primitive cubic has coefficient-line degree \(q_3=5D_2-D_3-12\). The joint discriminant has multidegree \((78,98)\), giving \(78q_2+98q_3=-84+412D_2-98D_3\). In the equation constructed from the actual determinant minors the discriminant order is \(w_z+98d_{3,z}-412d_{2,z}\). Raising it to the fifth power and tensoring with the seventeenth power of the signed maximal quadratic minors gives the expression in the second line of (3). On the smooth ample K3 locus the discriminant has orders \(-34,-2\) along the fixed-section and double-scroll divisors. The quadratic-minor orders there are at least \(10,2\), respectively. The resulting tensor extends across the normal special fibres with quadratic rank drop by the regular high-embedding Hilbert charts in round 015 §§6–7. At a point with \(d_{2,z}=0\), (3) follows directly from \(w_z,d_{3,z}\ge0\).

Here \(\mathcal E\) comprises the following exceptional fibres in the classification of round 015 §§5, 8.

* \(S\) is an integral nonnormal fibre. Its complete polarization system maps rationally onto the rational normal quartic \(R_4\subset\mathbb P(V^\vee)\). Write \(P=\mathbb P^1\) for the smooth parameter curve identified with \(R_4\) by \(\nu_4\). The line \(P\) parametrizes curves *inside this one fibre*. The line \(B\) parametrizes the K3 surfaces.
* There is a smooth integral \(Z\simeq\mathbb P^1\) in \(S\) with \(A Z=1\). For a general \(s\in V\), if \(\nu_4^*H_s=u_1+\cdots+u_4\) is the hyperplane section with distinct points on \(P\), the Cartier curve of \(s|_S\) has cycle
\[
                  2[Z]+[B_{u_1}]+[B_{u_2}]+[B_{u_3}]+[B_{u_4}].
                  \tag{4}
\]
  The \(B_u\) are integral, each of \(A\)-degree one and varying with \(u\). Every section vanishes on the reduced \(Z\).
* At \(\eta_Z\) the section ideal on \(S\) is the nonprincipal maximal ideal. A general section there cuts length two. For completeness, the smoothness of \(Z\) comes from the conductor of the finite normalization of \(S\). Cohen–Macaulay duality on the Gorenstein surface gives \(0\to\mathcal O_S\to \nu_*\mathcal O_{\bar S}\to\omega_{C_{\rm cond}}\to0\). The isomorphism on global constants and \(H^1(\mathcal O_S)=0\) give \(H^1(\mathcal O_{C_{\rm cond}})=0\). Its reduced subcurve \(Z\) also has \(H^1(\mathcal O_Z)=0\), whence it is smooth rational.

Round 015 deduced that \(1\le|\mathcal E|\le2\), with first-jet cokernel length \(b=1\) or \(4\), and that
\[
          \sum_{z\in\mathcal E}
            (2043d_{2,z}-490d_{3,z}-5w_z)\ \ge\ 420-17D_2\ \ge\ 182.
          \tag{5}
\]
Sections 2–6 below prove directly that a fibre with the three properties just listed cannot be a Cartier fibre of the indicated smooth \(X\). Equation (5) will then be tested on the complete base in §7.

## 2. The graph on the original surface, in both projections

Suppose such an \(S\) exists. Let \(\mathcal I\subset\mathcal O_S\) be the evaluation ideal of \(V\otimes A^{-1}\to\mathcal O_S\). Let
\[
       \pi:\Gamma\longrightarrow S,\qquad p:\Gamma\longrightarrow P
                                                                    \tag{6}
\]
be the two projections from the scheme-theoretic closure of the graph of the rational map \(S\dashrightarrow R_4=P\). The graph is integral. Locally trivialize \(A\) and denote the five sections by \(s_i\). The map from the polynomial algebra on five variables into \(\mathcal O_S[T]\) sending \(x_i\) to \(s_iT\) has image the actual Rees algebra \(\bigoplus_{n\ge0}\mathcal I^n T^n\). Its projective spectrum is integral, agrees with the graph on the generating open and gives its closure in \(S\times\mathbb P(V^\vee)\). Every equation of \(R_4\) vanishes on this graph. Thus \(\Gamma\) is closed in \(S\times P\) and
\[
                 \Gamma=\operatorname{Bl}_{\mathcal I}(S).
                 \tag{7}
\]
This construction uses the ideal on the nonnormal \(S\) before taking any normalization or resolution.

For the projection \(p\), note that a dominant map from an integral scheme to a nonsingular curve is flat. At a closed base point its local rings are torsion-free modules over the base DVR. Here \(p\) is projective as well. For general \(u\), the scheme fibre \(\Gamma_u\), regarded as a closed subscheme of \(S\times\{u\}=S\), is the integral curve \(B_u\). To see the generic integrality explicitly, resolve the normalization and the rational system, and put \(D\) equal to the pullback of \(A\). The moving divisor is the pullback of \(\mathcal O_P(4)\). Its intersection with \(D\) is \(6-2=4\) by (4) and the projection formula. If the finite part of the Stein factorization has degree \(d\), and \(G\) is its general connected fibre on the resolution, this intersection is \(4d(DG)\). The positive integer \(DG\) is at least one since a general such fibre is not exceptional over \(S\). Hence \(d=DG=1\). The function field of \(P\) is algebraically closed in the function field of the graph, and the extension is separable in characteristic zero. The generic graph fibre is geometrically integral. After shrinking \(P\) the scheme fibres are geometrically integral and have precisely the moving curves in (4) as support. Each \(\Gamma_u\) is embedded in \(S\) by the first projection on that fibre. Distinct general parameters give distinct curves, since on a dense open of \(S\) the graph is the graph of a function.

For the projection \(\pi\) at the generic point of \(Z\), let
\[
 T_0=\mathcal O_{X,\eta_Z},\quad \mathfrak n=\mathfrak m_{T_0},\quad
 k=\mathbb C(Z),\quad R=T_0/(\tau)=\mathcal O_{S,\eta_Z},\quad
 \mathfrak m=\mathfrak m_R ,
\]
where \(\tau\) is an equation of the original fibre. The ring \(T_0\) is regular of dimension two. Nonregularity of \(R\) gives \(\tau\in\mathfrak n^2\). The lifts from \(V\) generate \(\mathfrak n\) by Nakayama, since they generate \(\mathfrak m\) and \(\tau\in\mathfrak n^2\). A general one is a regular parameter in \(T_0\). Its quotient is a DVR in which the image of \(\tau\) has order two, the generic length of the fixed cycle in (4). Consequently
\[
                \tau\in\mathfrak n^2\setminus\mathfrak n^3 .
                \tag{8}
\]
In fact the fibre equation has zero first normal jet along all of \(Z\). The conormal map from \(\mathcal O_Z(-S)\) to \(N_{Z/X}^{\vee}\) vanishes at the generic point by (8) and its target is locally free. Thus changing a lift of a fibre section by a multiple of the fibre equation preserves this first jet on \(Z\).

Base-changing relative Proj in (7) to \(\operatorname{Spec}k\) gives an equality of schemes
\[
 \pi^{-1}(\eta_Z)=\operatorname{Proj}_k\!
       \bigoplus_{n\ge0}\mathfrak m^n/\mathfrak m^{n+1}
     =\operatorname{Proj}_k k[x,y]/(q),\qquad q=\operatorname{in}_2(\tau)\ne0 .
                                                                    \tag{9}
\]
For the second equality use \({\rm gr}_{\mathfrak n}(T_0)=k[x,y]\). The initial ideal of \((\tau)\) is generated by \(q\), since orders add under multiplication in this graded domain. Thus (9) is a length-two divisor on the first-order projective line over \(k\). Its support can consist of one point even when its length is two. The map from the line to \(\mathbb P(V^\vee)_k\) is a linear embedding because the five sections generate \(\mathfrak m/\mathfrak m^2\). Its restriction embeds (9) in the quartic. We write \(D_\eta\subset P_k\) for that same length-two subscheme under the identification \(R_4=P\).

## 3. A general surface section forces a common first-order zero

On the original smooth curve define
\[
  E=N^\vee_{Z/X}\otimes H|_Z,\qquad
  \phi:V\otimes\mathcal O_Z\longrightarrow E,\qquad J=\operatorname{im}\phi .
                                                                    \tag{10}
\]
The map has rank two generically, \(J\) is a globally generated vector bundle of rank two, and \(J\subset E\) has finite-length quotient. Adjunction gives \(\deg N_{Z/X}=-2\). Since \(H Z=1\), \(\deg E=4\). Set \(b=\ell(E/J)=4-\deg J\).

Suppose \(\phi\) has positive rank on residue fields at every closed point of \(Z\). The sections \(s\in\mathbb P(V)\) with zero first jet at some point of the rank-two open form a subset with closure of dimension at most three. Indeed the incidence has projective fibre of dimension two over that open curve. At the finitely many rank-one points one excludes a projective hyperplane for each point. Thus a general \(s\) has a nonzero first jet everywhere along \(Z\). The surface \(T=(s=0)\) in \(X\) is smooth in a neighbourhood of \(Z\) by the Jacobian criterion. On that neighbourhood \(Z\) is Cartier in \(T\), and the normal bundle sequence gives
\[
             Z_T^2=\deg N_{Z/T}=\deg N_{Z/X}-\deg(H|_Z)=-3.          \tag{11}
\]

There is an integer \(k_0\ge0\) such that the scheme intersection of \(Z\) and \(B_u\) in \(X\) has length \(k_0\) for every \(u\) in a dense open of \(P\). Indeed \(\Gamma\cap(Z\times P)\) is a closed subscheme of \(Z\times P\), proper over \(P\). Its general fibres have dimension at most zero since \(B_u\) and \(Z\) are distinct integral curves. Shrink the base so it is finite and flat, allowing its empty general fibre. Its fibres are exactly the scheme intersections because \(\Gamma_u=B_u\) there. Choose \(s\) general as above with (4) and all four \(u_i\) in this open. A general hyperplane of the quartic meets it at four distinct points avoiding any fixed finite subset.

The intersection \(T\cap S\) is the same Cartier complete-intersection curve in \(X\) when the two equations are taken in either order. It is Cartier on \(S\) since \(s|_S\ne0\) and \(S\) is integral. In \(T\) around \(Z\) its divisor has the coefficients in (4). For example each multiplicity comes from the length of the same scheme at the corresponding generic point. A smooth surface neighbourhood of \(Z\) suffices. The degree of the contribution of each \(B_{u_i}\) on \(Z\) is the length of \(Z\cap B_{u_i}\) in that neighbourhood. This is also its length in \(X\), as the two reduced curves are closed subschemes of \(T\). Since \(\mathcal O_X(S)|_Z\) has degree zero,
\[
              0=\deg\mathcal O_X(S)|_Z=2(-3)+4k_0.                   \tag{12}
\]
This is impossible for an integer \(k_0\). This step avoids any use of a self-intersection of a Weil curve on the nonnormal surface.

It follows that there is a point \(a\in Z\) at which **every** first jet of (10) vanishes. In the DVR of \(Z\) at \(a\) we have \(J_a\subseteq \mathfrak m_aE_a\), so \(b\ge2\). This already excludes the \(b=1\) case, including both the smooth cubic scroll and cubic cone in its limiting complete-intersection cycle. It also excludes a \(b=4\) configuration whose jet evaluations have positive rank everywhere. Only the moving curves and the jets of the original scheme fibre enter (12).

## 4. The exceptional divisor of length two is constant on the curve

We rederive constancy once there is a common first-order zero. The subscheme \(D_\eta\) from (9) defines a \(k\)-point of \({\rm Hilb}^2(P)={\rm Sym}^2(P)=\mathbb P^2\). Properness extends it to a morphism \(\eta:Z\to\mathbb P^2\), since \(Z\) is a smooth curve. For a divisor of degree two on \(P\) the values of \(H^0(P,\mathcal O_P(4))=V\) on that divisor give a two-dimensional quotient. Over \(\mathbb P^2\) its bundle \(J_{\rm sec}\) is obtained from the universal divisor of bidegree \((2,1)\) on \(P\times\mathbb P^2\). Pushing forward its ideal sequence twisted by \(\mathcal O(4,0)\) gives
\[
  0\to H^0(P,\mathcal O(2))\otimes\mathcal O_{\mathbb P^2}(-1)
    \to V\otimes\mathcal O_{\mathbb P^2}
    \to J_{\rm sec}\to0,\qquad \det J_{\rm sec}=\mathcal O_{\mathbb P^2}(3).
                                                                    \tag{13}
\]
The quotient defined by \(V\otimes\mathcal O_Z\to J\) determines the same Grassmannian morphism as \(\eta^*J_{\rm sec}\). At the generic point both give the span of \(D_\eta\), by (9) and the fact that a length-two divisor in a projective line spans that line. Equality on all of \(Z\) follows from separatedness. Therefore
\[
              4-b=\deg J=3\deg\eta^*\mathcal O_{\mathbb P^2}(1).
                                                                    \tag{14}
\]
Since \(b\ge2\) and \(\deg J\ge0\), (14) forces \(\deg J=0,\ b=4\) and \(\eta\) is constant. Hence (9) is the base change of a *fixed* complex divisor \(D\) of degree two on \(P\). The two possibilities are \(u+v\), \(u\ne v\), and \(2u\). This gives the scheme statement needed at an ordinary secant and at a tangent.

Write \(E=\mathcal O(e_1)\oplus\mathcal O(e_2)\) on \(Z\), with \(e_1\ge e_2\) and \(e_1+e_2=4\). All the jets vanish at \(a\), so they are sections of \(E(-a)\) and generically span its two-dimensional fibre. Every direct line quotient of \(E(-a)\) must then have a nonzero section. In particular \(e_2\ge1\). Untwisting the conormal bundle gives exactly
\[
  (e_1,e_2)=(2,2)\ \text{or }(3,1),\qquad
  N_{Z/X}\simeq
  \mathcal O(-1)\oplus\mathcal O(-1)\ \text{or }\
  \mathcal O(-2)\oplus\mathcal O .                                   \tag{15}
\]

## 5. The flat graph produces the reduced Hilbert point of \(Z\)

Take a complex point \(u\in\operatorname{Supp}D\). By (9), \((\eta_Z,u)\) lies in the underlying graph. Its closure contains \(Z\times\{u\}\). Since \(Z\) is reduced, the ideal of the fibre \(\Gamma_u\subset S\) vanishes on \(Z\), so there is a closed immersion \(Z\hookrightarrow\Gamma_u\). The scheme \(\Gamma_u\) is the fibre of \(p\) at \(u\). The length-two scheme in (9) is the fibre of the other projection \(\pi\).

Choose a very ample multiple \(mH\) on \(X\). The family \(\Gamma\subset X\times P\) is flat and projective over the entire connected \(P\) by §2. Its Hilbert polynomial with respect to \(mH\) is therefore independent of \(u\). For a general complex parameter it is \(mn+1-p_a(B)\), where \(B=B_u\) is integral of \(H\)-degree one. Over a support point of \(D\), the one-dimensional cycle of \(\Gamma_u\) already contains \(Z\), also of \(H\)-degree one. All integral curves have positive integral \(H\)-degree. The leading coefficient therefore forces the unique one-dimensional component to be \(Z\) with generic multiplicity one. The kernel \(Q\) of \(\mathcal O_{\Gamma_u}\to\mathcal O_Z\) has finite support, including any isolated or embedded residual structure. The constant term gives
\[
       1-p_a(B)=\chi(\mathcal O_{\Gamma_u})
                  =\chi(\mathcal O_Z)+\ell(Q)=1+\ell(Q).
                                                                    \tag{16}
\]
Since \(B\) is proper integral over \(\mathbb C\), \(p_a(B)=h^1(\mathcal O_B)\ge0\). Thus \(\ell(Q)=0\) and \(p_a(B)=0\). In particular
\[
                    \Gamma_u=Z\quad\text{as a closed subscheme of }X
                    \quad (u\in\operatorname{Supp}D).               \tag{17}
\]
Conversely \(\Gamma_u=Z\) implies \((\eta_Z,u)\in\pi^{-1}(\eta_Z)\), so precisely the support points of \(D\) give that Hilbert point. The general \(B\) is now a smooth rational curve as well, by the normalization sequence for an integral genus-zero curve.

Let \(\psi:P\to{\rm Hilb}(X)\) be the classifying morphism of this flat family in the fixed Hilbert polynomial. It is nonconstant because distinct general parameters give distinct curves. Let \(C\) be its closed reduced image. The map \(P\to C\) is generically one-to-one and is birational in characteristic zero. It is proper and quasi-finite, hence finite, and \(P\) is the normalization of \(C\). Equation (17) shows that \([Z]\in C\). The Zariski tangent space to the Hilbert scheme at the actual embedded \(Z\) is
\[
 T_{[Z]}{\rm Hilb}(X)=
   \operatorname{Hom}_X(\mathcal I_{Z/X},\mathcal O_Z)=H^0(Z,N_{Z/X}).
                                                                    \tag{18}
\]
With the first splitting in (15) this space has dimension zero, which is incompatible with the curve \(C\) through \([Z]\). With the second, it has dimension one. The local ring of the Hilbert scheme at \([Z]\) has dimension at least one from \(C\) and embedding dimension one from (18). It is a one-dimensional regular local ring. The reduced image \(C\) has the same local ring there, since a proper quotient of a one-dimensional local domain by a nonzero ideal has dimension zero. Normalization is an isomorphism at this regular point. Hence
\[
 \psi^{-1}([Z])=\{u_0\},\qquad d\psi_{u_0}\ne0,\qquad
 N_{Z/X}=\mathcal O\oplus\mathcal O(-2).                             \tag{19}
\]
In particular \(D=u+v\) with distinct support points has already been excluded. If \(D=2u_0\), the possible double structure in (9) requires the normal derivative of this embedded family.

## 6. The Hilbert derivative calculates the graph fibre over \(\eta_Z\)

Let \(\zeta=(\eta_Z,u_0)\in\Gamma\) and let \(v\) be a uniformizer of \(P\) at \(u_0\). Since \(p\) is flat of finite presentation and its entire scheme fibre is the smooth \(Z\) by (17), \(p\) is smooth along that fibre. In particular \(R'=\mathcal O_{\Gamma,\zeta}\) is a DVR. Equivalently, \(v\) is a nonzerodivisor, \(R'/vR'=k\) by (17), its maximal ideal is generated by \(v\), and its dimension is one. The two residue fields of \(R\to R'\) are identified with \(k=\mathbb C(Z)\) by (17).

For \(h\in\mathcal I_{Z/X,\eta_Z}=\mathfrak n\) let \(h'\in R'\) be its pullback under \(\Gamma\to X\). By (17) it belongs to \(vR'\). The map
\[
       \mathfrak n/\mathfrak n^2\longrightarrow k,\qquad
                     h\longmapsto (h'/v)\bmod vR'                     \tag{20}
\]
is the generic value of the Hilbert tangent vector \(d\psi_{u_0}(\partial_v)\), up to the convention for its sign. To check this directly, restrict the family to \(\operatorname{Spec}\mathbb C[v]/(v^2)\) in local parameter notation. The image of a function vanishing on \(Z\) then lies in \(v\mathcal O_{\Gamma}/v^2\mathcal O_{\Gamma}\), canonically identified with \(\mathcal O_Z\) by flatness. Products from \(\mathcal I_{Z/X}^2\) have image zero. Division by \(v\) followed by restriction to \(Z\) gives the homomorphism \(\mathcal I_{Z/X}/\mathcal I_{Z/X}^2\to\mathcal O_Z\) of first-order embedded deformation theory. Localizing this description at \(\eta_Z\) gives (20).

The vector in (19) is nonzero in \(H^0(Z,\mathcal O\oplus\mathcal O(-2))\). Its component in the trivial summand is a nonzero constant. Thus (20) has nonzero value on some \(h\), and \(h'\) has valuation exactly one in \(R'\). Since \(\Gamma\to X\) factors through \(S\), this \(h'\) is the image of an element of \(\mathfrak m\subset R\). All elements of \(\mathfrak m\) map into \(vR'\). We obtain
\[
                       \mathfrak m R'=vR',\qquad
                       R'/\mathfrak m R'=k.                          \tag{21}
\]
The ring in (21) is the local ring at \(\zeta\) of the scheme fibre of \(\pi\) over \(\eta_Z\). Its support consists of this single point by (9), (17) and (19). Therefore its total \(k\)-length is one. Equation (9) calculates the same fibre as a quadratic divisor of length two. This contradiction excludes the tangent case and finishes the local exclusion.

There is also a local conductor consequence. Since \(\pi\) is proper and quasi-finite over \(\eta_Z\), it is finite over a neighbourhood of that point after shrinking \(S\). Over \(\operatorname{Spec}R\) its finite algebra is a domain with one maximal ideal, as the closed fibre has a single support point. Thus it is the ring \(R'\) at that point. This DVR is finite birational over \(R\) and is its normalization. Equation (21) and equality of residue fields would make \(1\) generate this finite \(R\)-module by Nakayama, giving \(R'=R\). Its conductor would be the unit ideal, also contradicting the nonregularity of the original one-dimensional local ring.

## 7. The contradiction on the complete K3 base

The local argument proves \(\mathcal E=\varnothing\). Every term in the second line of (3) must therefore be nonnegative. On the complete base their sum, calculated with the actual multiplication lattices (2), is
\[
\begin{split}
 \sum_{z\in B}(5w_z+490d_{3,z}-2043d_{2,z})
 &=5(-84+412D_2-98D_3)+490D_3-2043D_2\\
 &=-420+17D_2\ \le\ -182 .
\end{split}                                                         \tag{22}
\]
Equivalently the required exceptional contribution in (5) would be zero. Formula (22) closes the embedded degree-six case on the original base. With the two preceding generic exclusions it proves the stated degree-six nonexistence candidate.

### A numerical consequence for other degree-six polarizations on the same type of threefold

There is also an inequality which can be tested when the two null assumptions (1) are removed. Keep \(X,f,B\) as in the theorem, including smoothness, simple connectedness and \(\rho=2\), and let \(A_0\) be any relatively ample line bundle with \(A_0^2F=6\) giving a smooth embedded geometric generic \((2,3)\). Put
\[
    p_0=A_0^3,\quad h_0=c_2(X)A_0,\quad
    a_{\max}=\max_i a_i,\qquad f_*A_0=\bigoplus_{i=1}^5\mathcal O_B(a_i).
\]
Then the same argument gives
\[
                         102a_{\max}+73h_0-103p_0\ \ge\ 444.          \tag{23}
\]

Here are the dependencies for this extension. The fibre integrality argument in §1 uses \(A_0^2F=6\) for the mixed Euler characteristic. It applies verbatim. Relative ampleness and Kodaira vanishing after twisting the positive powers by a sufficiently positive line on \(B\) still give fibrewise cohomology and base change. Such a base twist makes the first section bundle globally generated. At any specified fibre choose five global sections lifting a basis of its complete section space. Their restrictions are all that is used to form (6) and (9), while their lifts form a five-dimensional system on the original \(X\) for (10)–(12). The twist has degree zero on \(Z\). Thus the local exclusion extends to this setting. The regularity result in round 015 §§4–7 is local in a frame on the base and uses precisely these fibre hypotheses, the smooth ambient threefold and the presence of the given smoothing with smooth embedded generic member. Hence the rational tensor \(\mathcal R=\mathcal D^5P_2^{\otimes17}\) in round 015 (7) is regular everywhere here. In this notation \(P_2\) is the vector of signed quadratic minors.

For clarity, put \(V_j=f_*(jA_0)\). The determinant line of \(\mathcal D\) is \((\det V_3)^{98}(\det V_2)^{-412}(\det V_1)^{602}\), and the line twist of \(P_2\in\operatorname{Sym}^2 V_1\otimes T_2\) is \(T_2=\det V_2(\det V_1)^{-6}\). Threefold Riemann–Roch on \(X\) gives
\[
 \deg V_j=j^3p_0/6+jh_0/12-(2+3j^2),\quad
 \deg\mathscr D=6h_0-8p_0-84,\quad
 \deg T_2=16+(p_0-h_0)/3 .
\]
The largest summand degree of \((\operatorname{Sym}^2 V_1)^{\otimes17}\) is \(34a_{\max}\). Existence of the nonzero regular \(\mathcal R\) gives \(34a_{\max}+17\deg T_2+5\deg\mathscr D\ge0\). Multiplication by three yields (23). Twisting \(A_0\) by \(nF\) adds \(n,24n,18n\) to \(a_{\max},h_0,p_0\), respectively, so the asserted inequality is invariant under this choice. For \(A_0=L\) the proposed null data give \(a_{\max}=-1,\ p_0=h_0=0\), with shortfall \(546=3\cdot182\). For the smooth general complete intersection of bidegrees \((1,2),(1,3)\) from round 015 §9, the second hyperplane gives \(a_{\max}=0,\ p_0=5,\ h_0=50\). Indeed its first section bundle is trivial of rank five, so \(\chi(X,A_0)=5\) fixes \(h_0\). The difference between the two sides of (23) is \(2691=3(5\cdot176+17)\), consistent with its actual discriminant degree \(176\) and its quadratic line twist of degree one.

## 8. Evidence, scope and remaining work

The scheme-length calculation (9), the divisibility obstruction (12), and the flat specialization and Hilbert derivative (16)–(21) are the new arguments of this dispatch. They apply to the original \(X,S,Z\) and its sections with their embedded scheme structures. The auxiliary normalization in (19) is that of the Hilbert image curve \(C\). Only after (21) is the normalization of the one-dimensional local ring of \(S\) identified. The doubled cubic scroll of round 015 belongs to a different complete-intersection model. The argument at (12) works for either scroll and uses the actual moving curves on \(S\).

The statement about the whole pencil and inequality (23) also require the predecessor's moduli and singular Hilbert-chart calculations. Its external degree-six identity can be checked in Marian–Oprea–Pandharipande §4.4.3, Proposition 3, with the four test families in their companion §0.4.3. The interior valuations used there are \(-34,-2\) for the unsupplemented rational discriminant on the two indicated smooth divisors. The quadratic-minor factor and the normal-fibre extension are both needed in (3).

* Marian, Oprea and Pandharipande, *Segre classes and Hilbert schemes of points*, §4.4.3, and *Divisor calculations over the moduli of K3 surfaces*, §0.4.3. [Degree-six relation](https://mathweb.ucsd.edu/~doprea/segre.pdf) · [Four curve calculations](https://math.ucsd.edu/~doprea/curves.pdf)
* The Stacks Project, §§31.33 and 29.35, for the Rees construction and the fibrewise smoothness criterion used above. Equations (7)–(9), (16) and (20)–(21) supply the applications to the actual local rings and flat family. [Blowing up](https://stacks.math.columbia.edu/tag/01OF) · [Smooth morphisms](https://stacks.math.columbia.edu/tag/01V4)
* Hartshorne, *Deformation Theory*, Proposition 2.3, for first-order embedded deformations, also Alper, *Notes on Deformation Theory*, Proposition 1.4. The calculation (20) makes explicit which first-order homomorphism is used. [Hartshorne](https://doi.org/10.1007/978-1-4419-1596-2) · [Alper's notes](https://sites.math.washington.edu/~jarod/courses/math581J-fall21/def-theory-notes.pdf)
* Lazić, Oguiso and Peternell, *Nef line bundles on Calabi–Yau threefolds, I*, Theorem 1.3 and the paragraph following it, for the semiampleness and Picard-number distinctions used in the predecessor. [Author manuscript](https://arxiv.org/pdf/1601.01273)

The same-line previous degree-two and degree-four exclusions retain their separate proofs and review status. Opposite K3 pencils with other polarization degrees, other types of contractions, and the existence of a noneffective nef class as in (1) remain open beyond the established special cases. The general target still requires absolute and relative ordinary numerical fundamental domains, the formulation of the action on non-\(\mathbb Q\)-factorial Cartier spaces, the comparison of actual effective cones with rational hulls, and finiteness of unmarked minimal models and contractions in arbitrary dimension.

This is one independent research dispatch. The preceding complete mathematical manuscript [round015.md](round015.md) has 63,990 bytes and SHA-256 940f30fd10ce6e5fcd55f05adbb9efc0a0949dbfd599476febb455041a0f9626. The pre-round journal prefix has 38,798 bytes and SHA-256 c423586870811093e06048ffd3b83c0d93c345522672c4a7de7963a8907cfc5b. The new results await nonauthor verification before any publication or promotion.

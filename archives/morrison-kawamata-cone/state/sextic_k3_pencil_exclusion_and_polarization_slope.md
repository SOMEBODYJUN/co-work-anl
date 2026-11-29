# Degree-six K3 pencil exclusion and a relative polarization inequality

**Exact publication scope.** Let X be a smooth simply connected complex projective threefold with numerically trivial canonical class and Cartier Picard number two. If an actual nef line bundle L satisfies L cubed=c2(X)L=0 and L squared is not numerically zero, there is no actual connected K3 pencil over the projective line with L squared F=6. This combines the full discriminant and generic-model proof of independent round015 with the original-surface doubled-curve exclusion of independent round016. All three smooth geometric generic degree-six projective types are treated, including an embedded (2,3) with a rank-four quadric.

**Separate inequality.** On the same type of smooth simply connected K-numerically-trivial rank-two threefold, suppose instead that an actual connected K3 pencil exists and A0 is any relatively ample line bundle of generic square six whose complete geometric generic system embeds a smooth (2,3) surface. If f_*A0 is the direct sum of O(a_i), put a_max=max a_i. Then 102 a_max+73 c2(X)A0−103 A0 cubed>=444. This assertion does not assume A0 is absolutely nef, Chern-null or of cube zero. Its proof uses the local extension of the separately reviewed discriminant tensor, the original smooth total space and the embedded generic model. No sharpness assertion is made.

**Authorship and audit.** The mathematical authors are /root/mkc_independent_r15 and /root/mkc_independent_r16. The distinct actual reviewer /root/mkc_sextic_geometry_review_r16 audited each complete source separately, all ten ordered frozen inputs for each, and the primary dependencies. Main supplies only this provenance, the exact scope and registry/edge mapping. The first review approves a residual reduction; only its combination with the second source and its separate review establishes the full degree-six exclusion. The two approvals are:

- [MKC-SEXTIC-K3-DOUBLED-FIXED-CURVE-OBSTRUCTION-V1-R16-NONAUTHOR](../../../research/workspaces/ultimate-boss1-20261129/informed-a/review_sextic_k3_doubled_curve_r16.md), bound revision d0e1e0c9505f01d3da2dde18f67f16cb52c8c21735a12c525cb66aaa88af7935, report SHA-256 e250a83df72a54ed12a4830e283431391dc82786d6da816827aaf47c4b370bf9.
- [MKC-SEXTIC-K3-PENCIL-EXCLUSION-AND-SLOPE-V1-R16-NONAUTHOR](../../../research/workspaces/ultimate-boss1-20261129/informed-a/review_sextic_k3_pencil_exclusion_slope_r16.md), bound revision 99fbe115cad4e1850e37fa77ee1264acf181d518419b236e27abc63033d367db, report SHA-256 03ca26f2b68bc3e0b292655df67a4cb983dde80cdb13e06c7a969b8cab0809fa.

**Limitations.** No K3 pencil is assumed to exist merely from the numerical hypotheses. Other degrees, other opposite contractions, general numerical nonvanishing, arbitrary-dimensional cone domains and unmarked finiteness remain unresolved by this paper. The threefold assertions are context for the complete mission, not a proof of the parent. Internal nonauthor approval and program binding are not external peer review or formal certification. The full MKC-ULTIMATE remains OPEN.

**Complete proof and immutable sources.** Both full source texts follow in their original order. Only repository links are relocated. Historical candidate labels, dispatch statements and former remaining-work statements are retained as source provenance; the current combined scope and separate approvals are those stated above. The original source bytes remain unchanged. Source round015 has SHA-256 940f30fd10ce6e5fcd55f05adbb9efc0a0949dbfd599476febb455041a0f9626; round016 has SHA-256 5c2c7e0a370e547b9a3c32d80f2efcd43e8e37af8c22f9532d254c0dd95b31a3.

## Full source I: discriminant, generic models and the precise residual

# Independent round 015 — The sextic K3 pencil and a doubled fixed curve

**Unreviewed theorem candidate.** Let \(X\) be a smooth simply connected complex projective threefold with \(K_X\equiv0\) and \(\rho(X)=2\). Suppose that \(L\) is an actual nef line bundle,
\[
                 L^3=c_2(X)L=0,\qquad L^2\not\equiv0,                 \tag{1}
\]
and \(f:X\to B=\mathbb P^1\) is an actual connected-fibre morphism with smooth geometric generic K3 fibre and \(L^2F=6\), where \(F=f^*\mathcal O_B(1)\). If the complete generic system embeds the K3 as a \((2,3)\) complete intersection, one or two **original scheme fibres** must have all of the following properties.

* The fibre \(S\) is integral, Gorenstein and nonnormal. The complete system of \(A=L|_S\) maps it rationally onto a rational normal quartic in \(\mathbb P^4\). A general member has fixed cycle \(2Z\) and four reduced moving components of \(A\)-degree one. The fixed curve is a smooth rational curve with \(A Z=1\).
* At \(\eta_Z\) the section ideal in \(\mathcal O_{S,\eta_Z}\) is its nonprincipal maximal ideal. A general section cuts length two there. In the smooth threefold the scheme fibre has multiplicity two **along this curve**, while its multiplicity as a prime divisor of \(X\) is one.
* The five global sections of \(L+F\) give a generically surjective map to the rank-two conormal bundle of \(Z\) twisted by \((L+F)|_Z\). Its cokernel has length **one or four**. At length one the limiting complete intersection has cycle twice a cubic scroll swept out by a pencil of secants to the rational normal quartic. At length four the limiting first-order secant line is constant.

At the other fibres a specified rational section of the section algebra has no pole. Its degree on the complete line is \(-182\), giving a signed bound on the exceptional fibres in (17) below. This excludes an entire actual pencil if all fibres are normal, if all fibre polarizations are generated, or more generally if there is no nonprincipal doubled fixed curve as above. The argument treats the rank-four and rank-five geometric generic quadrics by the same complete-intersection discriminant. Section 9 also excludes the two nonembedded generic types under (1). No general nonexistence of (1), no existence of the remaining fibre on such a global \(X\), and no unrestricted ordinary-domain or finiteness theorem is claimed.

## 1. The actual threefold and its section bundles

Simple connectedness, Hodge theory, the universal coefficient sequence and the exponential sequence give \(K_X\simeq\mathcal O_X\) and identify numerical and linear equivalence of line bundles. Indeed numerical triviality gives zero real first Chern class for a divisor by the Hodge index theorem, \(H^2(X,\mathbb Z)\) has no torsion, and \(H^1(X,\mathcal O_X)=0\). The nonproportional classes \(F,L\) are nef, with zero cube, and their sum \(H=L+F\) is ample by the absolute rank two. They are boundary classes since an ample class has positive cube. In particular \(L\) is relatively ample. The morphism to the nonsingular curve is flat.

Every fibre has irreducible support. For a fixed very ample divisor \(P\), the kernel of \(D\mapsto PFD\) is \(\mathbb RF\) in the two-dimensional divisor plane, and it contains every vertical prime. Distinct components of one fibre would therefore have \(P\)-intersection zero. Distinct meeting Cartier primes on the smooth threefold have positive such intersection, so these components would be disjoint. Connectedness excludes this. Write a scheme fibre as \(bD\) for the reduced Cartier prime. Then \(D^2\equiv0,\ c_2(X)D=24/b\). Threefold Riemann–Roch gives \(\chi(\mathcal O_X(D))=2/b\). If \(b=2\), subtract the Riemann–Roch formulas for \(L+D,L,D\). The mixed term is \(L^2D/2=3/2\), impossible for these Euler characteristics. All fibres are reduced and integral on the original base.

For \(j>0\), Kodaira vanishing after a sufficiently positive base twist, Leray and Serre vanishing give \(R^if_*L^j=0\) for \(i>0\). The bundles \(E_j=f_*L^j\) commute with fibre restriction by the Cartier-fibre sequence or derived base change. Riemann–Roch on the smooth generic K3 and (1) give
\[
 r_j=2+3j^2,\qquad \chi(X,L^j)=0,\qquad \deg E_j=-r_j .
\]
There are no global sections of any \(jL,\ j>0\). Otherwise threefold log abundance for \((X,\epsilon D)\), with \(D\in|jL|\) effective and \(\epsilon>0\) small rational, makes \(L\) semiample. The resulting numerical-dimension-two Chern-null contraction on a simply connected Calabi–Yau threefold requires Picard number at least three by Oguiso, Corollary (3.2), as stated explicitly by Lazić–Oguiso–Peternell after Theorem 1.3. Their semiampleness theorem with \(c_3\ne0\) separately forces \(c_3(X)=0\) in this hypothetical setting. Splitting on the line and the degree formula give
\[
 E_j=\mathcal O_B(-1)^{r_j},\qquad
 f_*H=\mathcal O_B^5,\quad f_*(2H)=\mathcal O_B(1)^{14},\quad
 f_*(3H)=\mathcal O_B(2)^{29}.                                      \tag{2}
\]
Set \(V=H^0(X,H)\) and identify \(V\otimes\mathcal O_B=f_*H\). On an integral fibre adjunction gives \(\omega_S=\mathcal O_S\), and the constant Euler characteristic two gives \(H^1(S,\mathcal O_S)=0\). Positive powers of \(A\) have no higher cohomology and all powers have vanishing \(H^1\) by duality. In particular all five sections of \(A\) come from \(V\). No chosen ambient complete intersection has been imposed on a special fibre.

## 2. The two equations and their discriminant on the complete base

Let \(d_{j,z}\) be the cokernel length of \(\operatorname{Sym}^j V\otimes\mathcal O_B\to f_*(jH)\) at \(z\) for \(j=2,3\), and let \(D_j=\sum_z d_{j,z}\). Both maps are generically onto by the two generic equations and projective normality of a complete intersection. The primitive quadratic kernel line is \(\mathcal O_B(-q)\), where
\[
                       q=14-D_2 .
\]
Indeed its quotient in the source is the locally free image of degree \(14-D_2\). The resulting quadratic \(Q\) with coefficients of degree \(q\) never vanishes as a whole. It vanishes on the rational image of the complete system of **each** integral fibre. That image is irreducible and nondegenerate by linear independence of the five sections, so \(Q_z\) cannot have rank one or two. Thus every \(Q_z\) is an integral quadric, even when the central system has basepoints. In particular \(0\le D_2\le14\).

The cubic kernel has rank six and degree \(-58+D_3\). Its five-dimensional subbundle \(Q V\) is \(\mathcal O_B(-q)\otimes V\). This is a subbundle even of the constant cubic space, since multiplication by a nonzero polynomial has full rank on every fibre. The quotient of the cubic kernel by \(QV\) is consequently a line subbundle of the quotient of the constant cubics by \(QV\). Its degree is \(-c\), where
\[
                       c=58-D_3-5q=5D_2-D_3-12.                     \tag{3}
\]
A local representative \(C\) of this primitive cubic is defined modulo \(Q\) times a linear form and multiplies by the transition scalar of weight \(c\). In particular it need not lift to a global cubic on \(B\times\mathbb P^4\). On the quadric family \(\mathcal Q\) it gives a global section of \(\mathcal O_{\mathcal Q}(c,3)\), nonzero on each fibre. Each pair \((Q_z,C_z)\) is a regular sequence, by integrality of \(Q_z\) and primitivity in the quotient. Its common zero scheme defines a flat projective lci threefold \(p:Y\to B\). Fibrewise regular sequences give flatness, for example by the local criterion applied successively to the two Cartier equations. The total space is integral since it is flat over the curve, has integral generic fibre, and has no vertical components or embedded primes. Its fibres can be nonreduced or reducible. The graph of the given five sections, with its base coordinate, dominates precisely \(Y\) and is birational to it. This assertion uses equality on the generic embedded K3.

The characteristic-zero discriminant \(\Delta(Q,C)\) of a complete intersection of type \((2,3)\) in \(\mathbb P^4\) has bidegree \((78,98)\) and determinant character \(90\). These follow from Benoist, Theorem 1.3. A degree check fixes a smooth cubic threefold for the first number and a smooth quadric threefold for the second. The top jet class for a pencil of hypersurface sections of a threefold at \(D\) is \(4D^3-3c_1D^2+2c_2D-c_3\). For the cubic \(c_1=2h,c_2=4h^2,c_3=-2h^3,\int h^3=3,D=2h\), giving \(78\). For the quadric the data are \(3h,4h^2,2h^3,2,D=3h\), giving \(98\). The character is \((2\cdot78+3\cdot98)/5\). Adding \(Q\ell\) to \(C\) preserves the discriminant polynomial, since the additive group preserves its irreducible reduced zero divisor and has no nontrivial multiplicative character. It therefore applies to the quotient-valued cubic. Write \(w_z\) for the order at \(z\) using the two primitive equations. Their generic intersection is smooth, including if the generic quadric has rank four, so
\[
              w_z\ge0,\qquad \sum_z w_z=78q+98c
                       =-84+412D_2-98D_3 .                           \tag{4}
\]
In rank five the earlier degree \(70\) for the determinant of the signed quadratic minors agrees with \(5q+5D_2=70\). This determinant vanishes identically in generic rank four. Equation (4) has no such loss. Rank at most three for the generic quadric is impossible since its positive-dimensional vertex meets a cubic over the algebraic closure, where the intersection would be singular.

Two further checks use the given smooth threefold. Adjunction gives \(\omega_Y=p^*\mathcal O_B(q+c-2)\). A common resolution of \(X,Y\) carries the pulled back nonzero three-form of \(X\). Its proper birational dualizing trace gives a nonzero section of \(\omega_Y\), since over the birational isomorphism it is the original form. This is valid also for a nonnormal Gorenstein \(Y\), via the trace on dualizing complexes in degree minus three. The fibres of the complete intersections have \(H^0(\mathcal O)=\mathbb C\) by their Koszul resolution, so \(p_*\mathcal O_Y=\mathcal O_B\). Thus \(a=q+c-2\ge0\). On a resolution of the base ideal of \(|H|\) let \(D\) be the pullback of \(H\), \(M\) its free moving divisor. Both are nef and \(D-M\) effective. Intersection in the product gives \(M^3=3q+2c\) by projection to \(Y\), irrespective of the dimension of its image under projection to \(\mathbb P^4\). Hence \(e=18-(3q+2c)=(D-M)(D^2+DM+M^2)\ge0\), using \(H^3=18\). Equivalently
\[
        D_2=2a+e,\quad D_3=7a+4e,\quad
        \sum w_z=-84+138a+20e,\quad a,e\in\mathbb Z_{\ge0}.          \tag{5}
\]
Positive or zero values in these inequalities are not a realization of a section algebra.

## 3. A rational section detecting the bad fibres

For a family write \(V_j\) for its actual positive section bundles, \(V_1=V'\), and use a local frame wherever needed. Define \(P\) as the vector of signed maximal quadratic minors,
\[
 P\in\operatorname{Sym}^2V'\otimes T_2,\qquad
 T_2=\det V_2\,(\det V')^{-6}.
\]
The signed cubic maximal minors give a vector in \(\bigwedge^6\operatorname{Sym}^3V'\) with determinant twist \(\det V_3\,(\det V')^{-21}\). At the generic point factor it as the wedge of the five \(P x_i\) and one further cubic. For a frame \(x_i\) the latter is unique modulo \(P V'\), with the determinant of the change of this frame included. Its twist is
\[
              T_3=\det V_3\,(\det V')^{-20}T_2^{-5}.
\]
These constructions are defined on the open where the two multiplication maps are onto and extend as rational tensor sections. In the DVR frames of §2 their two generic equations are \(t^{d_{2,z}}Q,\ t^{d_{3,z}-5d_{2,z}}C\) up to units and addition of a multiple of \(Q\). This is the determinant form of Smith reduction. Define \(\mathcal D\) to be their discriminant. It is a rational section of the line
\[
 \mathscr D=(\det V')^{90}T_2^{78}T_3^{98}
      =(\det V_3)^{98}(\det V_2)^{-412}(\det V')^{602}.
\]
Its local order and its degree in (2) are
\[
           \operatorname{ord}_z\mathcal D=w_z+98d_{3,z}-412d_{2,z},
                 \qquad \deg\mathscr D=-84 .                         \tag{6}
\]
All bundle expressions are unchanged as discriminant constructions when the relative polarization is twisted from the base, with the displayed symmetric-vector and determinant factors transformed together.

Use the actual vector-valued section
\[
            \mathcal R=\mathcal D^{\,5}P^{\otimes17}.                 \tag{7}
\]
In any regular vector-bundle frame its order means the minimum of the component orders. Multiplying a nonzero vector by a scalar adds its valuation, and tensor powers multiply the minimum. On the original line we use \(V_j=f_*(jH)\), so \(V'\) is constant, \(\deg T_2=14\), and \(\mathcal R\) has a constant vector-space factor with line twist of degree \(5(-84)+17(14)=-182\). For every DVR of a family with embedded smooth generic K3 its order is
\[
                   5w_z+490d_{3,z}-2043d_{2,z}.                     \tag{8}
\]
The order is nonnegative already if \(d_{2,z}=0\). A linear functional on \(\operatorname{Sym}^2 V\) nonzero on the primitive quadrics at any fixed finite set exists over \(\mathbb C\). We will use its seventeenth power to obtain an actual nonzero scalar contraction on the complete line. The tensor in (7) avoids choosing a ruling of a rank-four quadric and avoids any transversality hypothesis on the pencil.


## 4. Orders on the smooth polarized K3 locus

Here all divisor orders are on the smooth-polarized stack or smooth marked charts. The line bundle of degree six is primitive since the K3 lattice is even. Denote the reduced fixed-section and double-scroll divisors there by \(U\) and \(J\), respectively. In Marian–Oprea–Pandharipande's notation \(P_1=U,\ P_2=J+U\) on the ample open. These are the loci of square-zero classes of degrees one and two, including imprimitive classes in the latter. In degree two the primitive span with the polarization has determinant \(-4\), with only possible nontrivial saturation of index two. On the latter rank-two span the degree-one elliptic class occurs. Equivalently Saint-Donat's classification, or Li–Tian §1, identifies the two general ample projective models. The degree-one locus is parametrized by Weierstrass coefficients, and the primitive degree-two one by double covers of the smooth cubic scroll. In particular their divisorial parts are irreducible. The possible cone cover in §6 has a singular point.

On smooth families let \(\lambda=c_1(f_*\omega_f)\) and \(\kappa_{i,j}=f_*(A^i c_2(T_f)^j)\). Put \(K=3\kappa_{1,1}-4\kappa_{3,0}\). Relative Grothendieck–Riemann–Roch and positive vanishing give
\[
       c_1(V_j)=j^3\kappa_{3,0}/6+j\kappa_{1,1}/12-r_j\lambda/2 .
\]
The last term uses \(c_1(T_f)=-f^*\lambda\), fibre polarization square six and second Chern number 24. Consequently
\[
 [\mathscr D]=2K-42\lambda
             =2S_{\rm nod}-32P_1-2P_2 .
\]
The last identity is Marian–Oprea–Pandharipande, §4.4.3, Proposition 3, first relation. \(S_{\rm nod}\) is the reduced perpendicular-root divisor in the smooth *quasi*-polarized moduli and is absent on the ample open. On smooth ample K3s outside \(U,J\) both multiplication maps are onto, and their complete intersection is smooth. Therefore the rational section \(\mathcal D\) has divisor supported on \(U,J\). These two classes are independent on the ample open. For an explicit check, the four complete curves in the authors' companion divisor calculations, §0.4.3, have columns \((P_1,P_2,P_3,S_{\rm nod})\) with rows
\[
 (0,0,0,98),\quad(0,0,10,78),\quad(0,-2,8,136),\quad(-4,-4,-4,528).
\]
Thus the four quasi-polarized classes are independent. Removing the perpendicular-root divisor kills only its class by codimension-one localization. It is irreducible here: the perpendicular lattice is \(2U_{\rm hyp}\oplus 2E_8(-1)\oplus\langle-6\rangle\). A root of divisibility two would give norm \(-1/2\) modulo \(2\mathbb Z\) in its discriminant group, whereas the unique order-two class has norm \(-3/2\). Divisibility one roots form one stable orthogonal orbit by Eichler's criterion, since the lattice contains two hyperbolic planes. This also explains why removal needs only one class. Thus equality of classes determines the actual two coefficients of the divisor on the smooth ample locus:
\[
                         \operatorname{div}\mathcal D=-34U-2J.       \tag{9}
\]
No coarse ramification multiplicity has been imported. A base twist of a local representative of the universal polarization cancels from \(\mathscr D\), as can also be checked from \(98(3r_3)-412(2r_2)+602r_1=0\).

At a smooth double scroll the quadratic polynomial image has dimension twelve. Indeed a cubic scroll has three independent quadrics, or its Hilbert function in degree two is twelve via the ruling. Thus \(d_2\ge2\) on a transverse DVR. At a smooth fixed-section point one has an elliptic surface with section \(Z\) and \(A=Z+4G\), with \(G\) its surface fibre, \(Z^2=-2\). In degree two the polynomial image consists of the nine binary octics times the section of \(2Z\). It is exactly the kernel of restriction of \(2A\) to \(Z\): \(2A-Z=Z+8G\) has nine sections since the direct image of \(\mathcal O(Z)\) under the elliptic pencil is \(\mathcal O_{\mathbb P^1}\). Thus the cokernel of dimension five is detected on \(Z\).

All five nonunit quadratic invariant factors have order at least two at the general smooth \(U\)-point, not merely order one. On a transverse trait with uniformizer \(t\), the ideal of \(Z\) in the smooth total surface family is locally \((t,z)\), a regular sequence. Every lifted degree-one section vanishes on \(Z\). If a lifted quadratic reduces to a relation on the central surface then its value belongs to \((t)\cap(t,z)^2\). Dividing by \(t\) gives a section still vanishing on \(Z\), since \(((t,z)^2:t)=(t,z)\). Its value on the central surface lies in the nine-dimensional polynomial image just computed. This says that the first derivative map from the central kernel to the central cokernel is zero; Smith diagonal form then makes every positive invariant factor at least two. Therefore \(d_2\ge10\) along \(U\). Combining these orders with (9),
\[
          \mathcal D^5 P^{\otimes17}\ \text{is regular on smooth
                        ample degree-six K3 charts}.                 \tag{10}
\]
Indeed the minimum orders there are at least \(-170+17\cdot10=0\) on \(U\) and \(-10+17\cdot2>0\) on \(J\). Away from these divisors the assertion is immediate. Checking every height-one component on the smooth charts proves regularity everywhere on them. Equation (9) alone would give a negative order on smooth double covers, so simply insisting that the unsupplemented discriminant be regular on all smooth fibres would be incorrect.

## 5. Classification at a basepoint, including the nonreduced fixed cycle

We use the following intrinsic analysis on any integral projective Gorenstein surface \(S\) with \(\omega_S=\mathcal O_S,\ H^1(\mathcal O_S)=0\), and an ample \(A\) of square six with \(h^0(A)=5,\ H^1(-A)=0\). Suppose the complete system has a basepoint. There are two possibilities.

1. There is a morphism \(g:S\to\mathbb P^1\) with integral genus-one fibres and a smooth Cartier section \(Z\), with \(A=Z+4G,\ Z^2=-2\).
2. Its rational image is a rational normal quartic. The fixed cycle of a general member is \(2Z\) for a prime of \(A\)-degree one. The base ideal at its generic point is the nonprincipal maximal ideal and a general member cuts length two there.

The second possibility is genuinely left in this statement. An argument with reduced subcurves only would miss it.

Resolve the normalization and the system on a smooth surface \(T'\). Write \(D=\pi^*A=M+E\), with \(M\) globally generated, \(E\) effective and \(D^2=6\). The intersection \(DE\) is the \(A\)-degree, with cycle multiplicities, of the fixed curves downstairs by the projection formula. Every Cartier member \(C\in|A|\) is Gorenstein with \(\omega_C=A|_C,\ h^0(\mathcal O_C)=1,\ p_a(C)=4\). All its canonical sections lift from \(A\) by the divisor sequence. These assertions also hold when \(C\) is nonreduced.

If the image is a surface, nondegeneracy gives \(M^2\ge3\), so \(DM\ge\lceil\sqrt{18}\rceil=5\). Thus \(DE\le1\). The general moving member is integral and generically reduced by Bertini irreducibility for a system with image of dimension at least two in characteristic zero. Its image on \(S\) is also generically reduced away from the fixed curves: a general moving member is not a curve of the normalization conductor or of the resolution exceptional locus. Without a fixed curve the Cartier member is integral by Cohen–Macaulayness. Its canonical bundle is generated by the integral Gorenstein curve criterion of Catanese–Franciosi–Hulek–Reid, Theorem 3.3(b), and the lifting just proved excludes a basepoint. With a fixed curve there is precisely one reduced prime \(Z\) of \(A\)-degree one. The general Cartier member is the reduced union \(B_0\cup Z\), with \(B_0\) integral. Since all canonical sections vanish on \(Z\), duality identifies them with \(H^0(\omega_{B_0})\), so \(p_a(B_0)=4\). The union formula for arithmetic genus gives \(p_a(Z)=0\) and intersection length one. But duality also gives that this length is \(\deg(A|_Z)+2-2p_a(Z)=3\). This rules out a surface image.

In the curve case take the Stein factor \(T\) of the resolved map. For its general smooth integral fibre \(G'\), write \(n=\deg H_T\) for the pullback of the image hyperplane to \(T\). Then \(4\le n,\quad nD G'=DM\le6\). Hence \(n=4,5,6,\ DG'=1\), and \(T\) is the normalization of the image since its degree is at least four. A general hyperplane gives \(n\) distinct general moving components \(B_i\) downstairs of \(A\)-degree one. These statements concern their reduced schemes and generic cycle multiplicities, equal to one. The reduced graph in \(S\times T\) is generically flat over \(T\) with integral general scheme fibre; after shrinking this gives the \(B_i\) a common arithmetic genus. It agrees generically with the original surface where the rational map is defined, and its generic fibre is generically reduced in characteristic zero. A general member away from its fixed cycle is generically the indicated reduced union.

When \(n=6\), no fixed curve occurs and the Cartier curve \(C=\bigcup B_i\) is reduced. The injection \(\mathcal O_C\hookrightarrow\bigoplus\mathcal O_{B_i}\) gives \(\sum h^1(\mathcal O_{B_i})\le4\). Thus all six components are smooth rational. The connected intersection graph has a vertex whose removal leaves it connected. For that \(B_i\), duality in the union of it and its connected complementary subcurve makes \(H^0(\omega_C)\to H^0(B_i,A|_{B_i})\) onto. Indeed its obstruction maps to \(H^1\) of the dualizing sheaf of the complement, and the next map is dual to restriction of constants, an isomorphism. The target has dimension two; the original five sections have rank at most one on \(B_i\), since their rational map is constant there. This is a contradiction.

We spell out duality with a possibly nonreduced fixed curve for the remaining cases. Let \(B_0=\bigcup B_i\) be the reduced moving union in the general Gorenstein \(C\). Let \(D_0\) be its residual fixed subcurve, defined in \(C\) by \({\rm Ann}(I_{B_0})\). Generically at a fixed component it has the entire local structure of \(C\). The quotient by this annihilator embeds into \(\mathcal Hom(I_{B_0},I_{B_0})\) and has no finite-length subsheaf, since \(I_{B_0}\subset\mathcal O_C\) has none. Thus \(D_0\) is Cohen–Macaulay. The annihilator of \(I_{D_0}\) equals \(I_{B_0}\), since they agree generically and \(\mathcal O_{B_0}\) has no finite-length subsheaf. Also \(I_{B_0}\cap I_{D_0}=0\) by purity. This gives the union sequence, and finite duality gives \(\omega_{B_0}=I_{D_0}\omega_C,\ \omega_{D_0}=I_{B_0}\omega_C\). On \(D_0\) the latter subsheaf is \((A|_{D_0})I_{D_0\cap B_0,D_0}\). If \(\ell\) is the intersection length, \(h\) the \(A\)-degree of \(D_0\), and \(\chi_D=\chi(\mathcal O_{D_0})\), it follows that
\[
                 \ell=h+2\chi_D .                                    \tag{11}
\]
Here \(\chi(A|_{D_0})=\chi_D+h\), also on nonreduced curves.

Assume first that at the generic points of the fixed cycle the section ideal is generated by the general defining section of \(C\). This holds for any coefficient-one component (a principal parameter of colength one), and for a generically principal fixed ideal using a general section. It holds at every fixed component on a normal \(S\). The restrictions of all sections vanish on the entire \(D_0\): this holds generically by the hypothesis and extends by purity. It follows that \(h^1(\mathcal O_{B_0})=h^0(\omega_{B_0})=4\). Let \(b=h^0(\mathcal O_{B_0})\), its number of connected components. The union sequence gives \(\ell=\chi_D+b-1\). Together with (11), this yields \(b=h+1+\chi_D,\ \ell=2b-h-2\). Every connected component of \(B_0\) meets the fixed part by connectedness of \(C\), hence \(\ell\ge b\).

When \(n=5\), one has \(h=1\), so \(D_0\) is a single reduced integral curve and \(\chi_D\le1\). The inequalities force \(b=3\). This value is impossible for the five general moving components. On a dense open of \(T^2\) the incidence of meeting pairs is closed by properness of the family of moving curves. If it is dense, every pair in a general hyperplane meets and \(b=1\). Otherwise the bad pairs form a locus of dimension at most one. Hyperplanes through a pair of distinct image points form a projective plane in the dual \(\mathbb P^4\); hence hyperplanes containing any such bad pair form a locus of dimension at most three. The finite points excluded in shrinking \(T\) can be avoided as well. In this case the five components are pairwise disjoint and \(b=5\). This proves the required exclusion.

When \(n=4\) the image is the rational normal quartic and \(T=\mathbb P^1\). Now \(h=2,\ b\le4,\ \ell=2b-4\ge b\). Thus \(b=4,\ell=4\): the four general components are disjoint and each meets the residual curve in length one. The map to \(T\) extends. In detail, a positive-dimensional fibre of the proper integral graph over \(S\) would contain \(\{x\}\times T\), forcing all general \(B_t\) through \(x\), contrary to disjointness. Hence the graph is finite over \(S\). At a generic point of the fixed cycle the base ideal is principal, so canceling its generator defines the map there. Elsewhere in codimension one the map is already defined. Since \(S\) is \(S_2\), the finite graph algebra, equal to \(\mathcal O_S\) away from finitely many points, equals \(\mathcal O_S\). Denote the resulting morphism by \(g\). Subtracting its four general disjoint reduced Cartier fibres from \(C\) gives an effective Cartier divisor \(D_f\) with \(A=D_f+4G\). Effectivity follows by dividing by each Cartier fibre whose scheme is contained in \(C\). One has \(D_fG=1\). A vertical prime has positive integral \(D_f\)-degree by ampleness of \(A\), so every scheme fibre has a single component of multiplicity one, and is reduced since it is Cartier in a Cohen–Macaulay surface. No vertical fibre can be fixed in \(|A|\): remove it from a general member and replace it by another linearly equivalent fibre avoiding it, choosing a member with its minimal multiplicity. As a divisor this subtraction is effective because the complete reduced fibre is integral Cartier and the member vanishes on it; the same argument decreases any positive generic multiplicity. The horizontal cycle of \(D_f\) has degree one over \(T\) and hence one prime of coefficient one. The effective Cartier divisor \(D_f\) is therefore reduced and integral. Its finite degree-one map to the normal \(\mathbb P^1\) is an isomorphism. This gives the smooth Cartier section \(Z=D_f\) and \(Z^2=-2\) by adjunction. The fibres of \(g\) have genus one and trivial dualizing line by flatness and adjunction. This is possibility 1.

The only omitted generic ideal occurs for \(n=4,\ h=2\) with one coefficient-two prime \(Z\) of \(A\)-degree one. At that point \(R=\mathcal O_{S,\eta_Z}\) is a one-dimensional local domain. A general section \(s\) cuts length two. If \(I\) is the section ideal and \(I\ne(s)\), then \((s)\subsetneq I\subseteq\mathfrak m_R\) and length two forces \(I=\mathfrak m_R,\ \ell_R(I/(s))=1\). This ideal is nonprincipal (if principal, a general section generates it). Therefore \(R\) is nonregular. This proves the classification and shows exactly where a section vanishing on the reduced fixed curve might still survive on a nilpotent layer of \(D_0\). For a concrete check on the local inference, in the cusp ring \(k[[v^2,v^3]]\) a general element \(s=v^2+\lambda v^3\) of the maximal ideal cuts length two, but the class of \(v^3\) in the quotient by \(s\) is nonzero. This shows why taking the reduced fixed curve would lose information here. The quartic predecessor's coefficient-one fixed curve has a DVR at its generic point, so this degree-six caveat does not change its argument.


## 6. Singular double-scroll and Weierstrass fibres in the smooth total space

Suppose first \(A\) is generated and quadratic multiplication drops rank. The map is finite by ampleness. There are at least two independent quadrics through its irreducible nondegenerate image. They are relatively prime, since neither can split into hyperplanes, so their intersection has degree four. A degree-six image is impossible. The image degree divides six and is at least three, so it is three and the finite map has degree two. The classification of varieties of minimal degree in this dimension gives the smooth cubic scroll \(W=\mathbb F_1\) or the cone \(W=\mathbb P(1,1,3)\) with hyperplane class \(\mathcal O_W(3)\) in the latter description. We now check both possibilities, including the singular vertex.

Write \(\pi:S\to W\). Trace splits \(\pi_*\mathcal O_S=\mathcal O_W\oplus M\). The quadratic field involution preserves the integral algebra since \(b^\iota=\operatorname{Tr}(b)-b\), with trace regular on the normal \(W\). The module is Cohen–Macaulay at closed points, since a parameter system of \(W\) is one at all points over it and \(S\) is Cohen–Macaulay. In particular \(M\) is rank-one reflexive. Finite duality identifies \(\pi_*\omega_S\) with \({\mathcal Hom}(\pi_*\mathcal O_S,\omega_W)\) equivariantly. The invariant part is \(\omega_W\), which has no global two-form. Hence a trivializing form of \(\omega_S\) is anti-invariant, and multiplication by it identifies \(M\simeq\omega_W\) by comparison of invariant summands. The algebra is determined by the multiplication of two anti-invariants. Over the smooth locus it is a double cover with a section of \(\omega_W^{-2}\) as branch equation; this datum determines the algebra everywhere by reflexivity.

For \(W=\mathbb F_1\) this exhibits \(S\) as \(w^2=b\) in the total space of \(N=\omega_W^{-1}\), with \(b\in H^0(W,N^2)\) and \(N\) ample. The intrinsic hypersurface sheaf \(\mathcal T^1_S=\mathcal Ext^1(\Omega_S^1,\mathcal O_S)\) is the ambient equation line restricted to the Jacobian singular scheme. This follows from the conormal sequence, injective on the left for the integral generically smooth hypersurface. In the original smooth threefold, the equation is a base parameter and its normal line is trivial. In the double-cover presentation its line is \(\pi^*N^2\). A complete curve of singularities would make an ample line trivial on that curve. This proves that the singular locus is finite and \(S\) normal. Moreover \(H^0(S,\Omega_S^1)=0\). The conormal kernel for the double-cover equation is \(\pi^*N^{-2}\), whose \(H^1\) vanishes: push down to \(N^{-2}\oplus N^{-3}\) and apply duality and Kodaira vanishing. The cotangent bundle of the ambient total space restricted to \(S\) is an extension of \(\pi^*N^{-1}\) by \(\pi^*\Omega_W^1\). Neither has sections. For the latter use \(H^0(\Omega_W^1)=0\) on the smooth rational scroll, and multiplication by a nonzero section of \(N\) to inject \(H^0(\Omega_W^1\otimes N^{-1})\) there. This proves the desired vanishing on \(S\).

For the cone take weighted coordinates \(u,v,z\) of weights \(1,1,3\). The reflexive canonical sheaf is \(\mathcal O_W(-5)\). Thus the branch datum is a weighted polynomial \(b\) of degree ten and the coarse surface is the double cover represented by \(w^2=b(u,v,z)\), with \(w\) of weight five. To justify this also at the vertex, the weighted cover, obtained first as a double cover of the smooth weighted projective stack, has as coarse pushforward algebra \(\mathcal O_W\oplus\mathcal O_W(-5)\). Its multiplication agrees on the regular locus with the original cover. The two reflexive direct sums and their algebra maps are then identical on \(W\).

On the uniformizing chart \(z=1\) the local equation is \(w^2=b(u,v,1)\) with \(\mu_3\)-weights \(1,1,2\). The term linear in \(u,v\) cannot vanish identically at the vertex of a fibre in our smooth threefold. Otherwise \(b(u,v,1)\) starts in ordinary degree at least four. In the invariant local algebra the six elements \(uw,vw,u^3,u^2v,uv^2,v^3\) are independent modulo the square of its maximal ideal. Indeed every invariant in this ideal has order at least two upstairs. Modulo the fourth power upstairs the relation has initial expression \(w^2\); neither it nor its linear multiples gives a relation among the six displayed monomials. Thus the embedding dimension of the coarse surface would be at least six, whereas a fibre hypersurface of a smooth threefold has embedding dimension at most three. With a nonzero linear term the uniformizing surface is smooth there, with the two free tangent weights \(1,2\). The quotient is an isolated \(A_2\) point. This argument does not assume all finite covers of cubic cones are smoothable hypersurface fibres.

On the complement of this isolated point the same \(\mathcal T^1\) comparison applies, with equation line pulled back from \(\mathcal O_W(10)\) on \(W_{\rm reg}\). A complete positive-dimensional singular component avoids the vertex, which is isolated, and a positive Cartier multiple of this line has positive degree on it. Thus \(S\) has isolated singularities and is normal. To see \(H^0(\Omega_S^1)=0\), let \(\mathcal W=\mathbb P(1,1,3)\) denote the smooth quotient stack, and \(\mathcal S\) its flat double cover in \(\operatorname{Tot}(\mathcal O_{\mathcal W}(5))\). On the complement of the vertex the stack and coarse presentations agree. A Kähler one-form on \(S\) is determined there, because an isolated hypersurface singularity on a surface gives its differential module depth at least one by the conormal presentation, and hence no torsion supported at a point. Its restriction extends across the smooth stack chart above the vertex by Hartogs for a locally free sheaf. Hence it suffices to prove the vanishing on \(\mathcal S\). The two pushdown summands controlling the \(H^1\) of the conormal are \(\mathcal O(-10),\mathcal O(-15)\). The middle cohomology of every twist on this weighted plane vanishes, for example by the three-variable graded Čech complex of its polynomial ring. The weighted Euler sequence kills \(H^0(\Omega_{\mathcal W}^1)\) and its twist by \(\mathcal O(-5)\); the relative line \(\mathcal O(-5)\) upstairs also has no sections. The same two conormal and ambient cotangent sequences as on the smooth scroll now prove the assertion.

For possibility 1 of §5 the surface with section is a Weierstrass model with fundamental line \(\mathcal O_{\mathbb P^1}(2)\). We include the points of the argument needed for singular members. The normal of \(Z\) is \(\mathcal O(-2)\). On any integral Gorenstein genus-one fibre its section point is smooth, since it cuts length one, and \(h^0(nP)=n,\ h^1(nP)=0\) for \(n>0\). Thus \(g_*\mathcal O(Z)=\mathcal O\) and the successive quotients of \(g_*\mathcal O(nZ)\) for \(n\ge2\) are \(\mathcal O(-2n)\). The sequences split since all earlier summands have larger degree. Choosing generators of pole order two and three and comparing their first common leading term in weight six gives, upon completing the square and cube,
\[
   y^2=x^3+\alpha x+\beta,\qquad
   \alpha\in H^0(\mathcal O(8)),\quad\beta\in H^0(\mathcal O(12)).  \tag{12}
\]
The monomials \(x^i,x^iy\) fill the successive poles, recovering the section algebra. Fibrewise \(3P\) embeds the integral Gorenstein genus-one curve by degree-three very ampleness, recovering the projective compactification with its smooth section. On the affine part the equation line is \(g^*\mathcal O(12)\). A singular curve would dominate the base since each integral plane cubic has only finitely many singular points and a smooth point of a fibre is smooth on the surface. The \(\mathcal T^1\) comparison with the original smooth threefold excludes such a curve. The section at infinity is smooth on the surface. Thus this \(S\) too is normal with isolated singularities. The discriminant \(4\alpha^3+27\beta^2\) is not identically zero: an identically singular cubic has \(\alpha=-3r^2,\beta=2r^3\) at the generic point (allow \(r=0\)), and differentiation makes \((r,0)\) a singular point of the surface at that generic base point.

For completeness \(H^0(S,\Omega_S^1)=0\) here also when the minimal equation is a product. Remove common orders \(4k_t,6k_t\) by the Weierstrass substitution \(x=s^2x',y=s^3y'\) for \(s\) defining \(\sum k_tt\). The resulting minimal fundamental line is \(\mathcal O(2-k)\), \(k=\sum k_t\le2\); this is the usual minimal Weierstrass equation of a generically smooth elliptic surface (Miranda, Lecture III). If \(k<2\), the minimal model has rational double points and \(R^1g_*\mathcal O=\mathcal O(k-2)\), so its resolution has irregularity zero. Global differentials from \(S\) inject into those of a resolution, as its isolated hypersurface singularities give torsion-free Kähler one-forms. If \(k=2\), the two divided coefficients are constant and define a smooth elliptic curve \(E\). On \(E\times\mathbb P^1\) the birational map to \(S\) is defined in codimension one, and any pulled-back form extends across isolated omitted points. On an open of each \(E\)-fibre over a zero of \(s\), the displayed coordinate map is regular and constant. A pulled-back form restricts to zero there. Every nonzero global one-form of the product restricts nontrivially to that elliptic fibre. This also proves the vanishing. These details use the same section-algebra argument as the predecessor, now with the polarization \(Z+4G\) of square six.

## 7. Extension across every fibre except the nonprincipal doubled curve

We verify that (8) is nonnegative on the original smoothing trait of each special fibre treated in §6. The regular deformation chart is needed since the moduli calculation in (9) only applies on smooth K3s.

Embed such an \(S\) by the complete high multiple \(kA\) in \(\mathbb P^N\). The embedding is regular since \(S\) is locally a complete intersection. The conormal sequence is exact on the left by generic smoothness and local freeness of its first term. The Euler sequence and \(H^0(-kA)=H^1(-kA)=0\) give \(H^1(\Omega_{\mathbb P^N}|_S)=\mathbb C\); its image in \(H^1(\Omega_S)\) is generated by the nonzero \(c_1(kA)\). To test nonvanishing, pull it back to the smooth normalization of any integral curve on which \(A\) has positive degree, where its first Chern class in \(H^1(\Omega^1)\) has that degree. With \(H^0(\Omega_S)=0\) from §6, the conormal sequence yields \(H^1(I/I^2)=0\), and Serre duality on \(\omega_S=\mathcal O_S\) gives \(H^1(N_{S/\mathbb P^N})=0\). Local complete-intersection liftings glue across small extensions by this vanishing, the usual embedded Hilbert smoothness criterion. The Hilbert scheme is smooth at \([S]\).

Choose a pointed étale chart with a \(k\)-th root of the hyperplane bundle restricting to the given \(A\). To be explicit, over the strict henselization proper base change identifies \(H^i_{\rm et}(-,\mu_k)\) of the total family and special fibre for \(i=1,2\). The \(H^2\) Kummer obstruction to lifting a root vanishes; the \(H^1\) identification lifts a torsion discrepancy to select the required root. Descend the finite-presentation data to an étale neighborhood. On a strictly henselian smoothing trait two such roots agreeing at the special fibre are isomorphic: a torsion difference lifts to an \(H^1(\mu_k)\) class, which vanishes on the special fibre because its constant units have \(k\)-th roots, hence on the total family by proper base change. The actual polarized smoothing can therefore use its own section bundles on the chart. Its high-power frame is available over the local base.

Shrink so the chart is smooth irreducible, the fibres are geometrically normal integral local complete intersections, the embedding is complete, and the positive section bundles in degrees \(1,2,3\) satisfy the cohomology and base-change conditions of §1. These are open at the given surface. The evaluation of the pushed-forward relative dualizing line is an isomorphism after pulling it back, as it is so at the point and the fibres have \(h^1(\mathcal O)=0,\chi(\mathcal O)=2\). Thus the fibres have trivial dualizing line and the root is ample of square six. The actual smoothing supplies a smooth embedded \((2,3)\) in this chart, so its generic member is such a K3 by openness of smoothness, very ampleness and the smooth degree-six classification. The dimension of the chart is \(G+19\), with \(G=(N+1)^2-1\). For example at a smooth K3 the Euler and tangent-normal sequences give \(h^0(T_{\mathbb P^N}|_S)=G,\ h^0(T_S)=0,\ h^1(T_S)=20,\ h^1(T_{\mathbb P^N}|_S)=1,\ h^1(N)=0\), and hence \(h^0(N)=G+19\).

On this chart an irreducible divisor at whose generic point \(d_2=0\) cannot be a pole, by (8). Nor can one with smooth general surface by (10), which is an assertion of regularity on the smooth polarized moduli and pulls back even with tangency. It remains to show that the singular surfaces with \(d_2>0\) cannot be dense in a divisor of this normal-fibre chart. Here membership in the rank-drop locus means failure of surjectivity on the residue field. For its general point we can use closed complex fibres, since the rank condition is closed. By §§5–6 every such fibre with a generated system is a double cover of a cubic scroll and every such nongenerated **normal** fibre is a Weierstrass surface. The section-algebra descriptions and the codimension-one alternatives in §5 are intrinsic, so this classification inside the chart does not assume that an arbitrary transverse disk there has smooth total space.

Here are the dimension bounds for the framed high embeddings. At fixed \(k\) in the open where base change and a complete embedding hold, choices of projective frame add \(G\) parameters. Equations related by changes of coordinates on the underlying polarized scroll or on the marked Weierstrass base with its fundamental line give the same framed image upon transporting the frame. These coordinate-change orbits have the indicated dimensions on the space including the frame: an element fixing the framed equation induces the identity on the embedded surface (the complete embedding is faithful), hence on its surjective image and the underlying target coordinates. Possible scalar-cover choices in lifting a target change are finite after quotienting the scalar of the branch equation. Equivalently use nonprojectivized branch coefficients and include the one-dimensional scaling of the cover coordinate before subtracting dimensions. This orbit argument also works for special branch equations having extra automorphisms.

* For \(\mathbb F_1\), \(h^0(-2K)=25\) by Riemann–Roch and vanishing, since \(K^2=8\). Singular branch sections are a proper closed subset of \(\mathbb P^{24}\), of dimension at most 23, because \(-2K\) is basepoint free and a general member is smooth. A double cover of this smooth scroll is singular exactly where its branch is singular. The automorphism group of \(\mathbb F_1\) has dimension six, from the stabilizer of a point of \({\rm PGL}_3\) on its blowup, and preserves its cubic scroll polarization. The singular locus of such framed covers has dimension at most \(G+17\).
* For the cone, its degree-ten weighted branch polynomials have dimension \(11+8+5+2=26\). All framed cone covers, without any restriction on that branch, have image dimension at most \(25+G-8=G+17\). The coordinate group has dimension eight: an invertible change of \(u,v\), a nonzero multiple of \(z\) plus an arbitrary binary cubic, modulo the one-dimensional weighted scaling. A change in the scalar of \(b\) yields an isomorphic double cover over \(\mathbb C\).
* For (12), the affine coefficient space has dimension \(9+13=22\). A smooth member exists, for instance \(\alpha=s^8,\beta=t^{12}\) in homogeneous coordinates; its discriminant has simple roots, and the total surface there is smooth by the Jacobian criterion. The proper family of Weierstrass cubics makes the singular-member locus closed of dimension at most 21. Base-coordinate changes and rescaling the fundamental line have dimension \(3+1=4\) and preserve the section and \(Z+4G\). Their kernel in the framed parametrization has dimension zero (on the line generator it must act trivially on both pole functions of weights two and three). The resulting singular framed locus has dimension at most \(G+17\).

These are dimension bounds for images of finite-type families with their high embeddings, carried to an étale chart; no quotient compactification or descent of a singular period map is used. Each bound is strictly less than the dimension \(G+18\) of a divisor. Hence every height-one valuation of every component of (7) is nonnegative on the chart. On its regular local rings an intersection of height-one valuation rings recovers the ring. Thus (7) extends at the original \([S]\). Pulling back to the actual trait proves
\[
                5w_z+490d_{3,z}-2043d_{2,z}\ge0                     \tag{13}
\]
for every point of §6, with all contact orders. Together with the elementary \(d_{2,z}=0\) case and §5, this covers every fibre except the indicated nonprincipal doubled-curve case. It includes singular non-ADE covers and Weierstrass surfaces whenever they occur in the given smooth threefold.


## 8. The residual curve in the original threefold

Let \(z\) be a fibre in possibility 2 of §5. Its fixed curve \(Z\) is smooth rational. Here is a direct conductor proof that does not assume the normalization has rational singularities. Write \(\nu:\bar S\to S\) for the finite normalization, \(J_c={\mathcal Hom}_S(\nu_*\mathcal O_{\bar S},\mathcal O_S)\) for the conductor, and \(C_c\) for the conductor subscheme on \(S\). On the Gorenstein surface the normalization algebra is a maximal Cohen–Macaulay module, since \(\bar S\) is a normal surface and the map is finite. Its dual \(J_c\) is maximal Cohen–Macaulay and its double dual is the normalization algebra by Cohen–Macaulay duality. Thus \(C_c\) is a Cohen–Macaulay curve where nonempty. Applying \(\mathcal Hom(-,\omega_S)\) to \(0\to J_c\to\mathcal O_S\to\mathcal O_{C_c}\to0\) gives
\[
 0\longrightarrow\mathcal O_S\longrightarrow\nu_*\mathcal O_{\bar S}
                      \longrightarrow\omega_{C_c}\longrightarrow0 .
\]
The map on global constants is an isomorphism and \(H^1(\mathcal O_S)=0\), so \(H^0(\omega_{C_c})=0\) and \(H^1(\mathcal O_{C_c})=0\). The nonregular local domain at \(\eta_Z\) is not normal. Therefore \(Z\) is a reduced integral subcurve of \(C_c\) and the surjection \(\mathcal O_{C_c}\to\mathcal O_Z\) gives \(H^1(\mathcal O_Z)=0\). An integral complete genus-zero curve over \(\mathbb C\) is smooth rational, as is also seen from its normalization sequence.

Let \(\tau\) be a base parameter at \(z\), \(R_X=\mathcal O_{X,\eta_Z}\), and \(\mathfrak n\) its maximal ideal. This is a regular local ring of dimension two. Its quotient by \(\tau\) is the nonregular one-dimensional ring in §5, so \(\tau\in\mathfrak n^2\). The pullbacks of the five global sections of \(H=L+F\), in any local frame, generate \(\mathfrak n\) by Nakayama: modulo \(\tau\) they generate the maximal ideal and \(\tau\) lies in \(\mathfrak n^2\). A general linear combination is a regular parameter and cuts length two in \(R_X/(\tau)\). If \(\tau\in\mathfrak n^3\), its image modulo that parameter would have order at least three in the resulting DVR. Therefore \(\operatorname{ord}_{\mathfrak n}\tau=2\).

On \(Z\simeq\mathbb P^1\) consider the first-order restrictions of precisely these sections,
\[
       V\otimes\mathcal O_Z\longrightarrow
              N_{Z/X}^{\vee}\otimes H|_Z,\qquad
       J=\operatorname{im},\qquad
       b=\operatorname{length}\big((N_{Z/X}^{\vee}\otimes H|_Z)/J\big).
                                                                        \tag{14}
\]
The rank is two generically. The image \(J\) is therefore a generated rank-two bundle. Adjunction on \(Z\) gives \(\deg N_{Z/X}=-2\), and \(H Z=1\), hence \(\deg J=4-b\ge0\). Blow up the smooth curve \(Z\) in \(X\), then resolve the remaining rational map of its five sections. Write \(E^\sharp\) for the strict transform of this exceptional ruled surface, and \(M\) for the pulled back projective hyperplane of the resolved map. The divisor \(E^\sharp\) occurs with multiplicity two in the total fibre by the computation in \(R_X\). On a dense open of \(Z\) its map is the ruling-line map given by the first-order restrictions (14). Equivalently its map is birationally identified, over \(Z\), with the globally defined map of the ruled surface \(\mathbb P_Z(J)\) given by its tautological quotient line. Taking a common resolution of the two surfaces gives \(M^2E^\sharp=\deg J\), including when this is zero. Every other component of the pulled-back fibre has nonnegative \(M^2\)-degree, and the generic fibre has degree six. We get
\[
                         2(4-b)\le6,\qquad 1\le b\le4.              \tag{15}
\]

There is a further constraint from the actual rational-normal-curve image \(R_4\subset\mathbb P(V^\vee)\). For a general point of \(Z\), the leading quadratic normal term of \(\tau\) cuts length two on the exceptional ruling line. That subscheme lies on \(R_4\). Indeed for every quadric \(Q_0\) in the ideal of \(R_4\), \(Q_0\) of the five sections vanishes identically on the integral \(S\), hence is divisible by \(\tau\) on \(X\). In the associated graded conormal ring, its degree-two term on the exceptional line is a scalar times the quadratic initial term of \(\tau\), possibly zero. The ideal of a rational normal quartic is generated by quadrics (the usual binary-monomial straightening relations \(x_i x_j-x_k x_l\) for \(i+j=k+l\)). Thus the whole length-two scheme lies on that smooth curve. It spans the ruling line even when it is a double point.

Over \(\mathbb C(Z)\) this defines a length-two divisor on \(R_4=\mathbb P^1\). Properness extends its classifying map to \(\eta:Z\to {\rm Sym}^2 R_4=\mathbb P^2\). The morphism to the Grassmannian of secant lines agrees with the one supplied by \(V\otimes\mathcal O_Z\to J\), first generically and thus globally. The Plücker line pulls back to \(\mathcal O_{\mathbb P^2}(3)\) on the secant plane. Indeed the universal length-two divisor on \(\mathbb P^1\times\mathbb P^2\) has class \((2,1)\). Twisting its ideal sequence by \(\mathcal O(4,0)\) and pushing to the second factor gives the rank-two evaluation quotient of \(H^0(\mathcal O_{\mathbb P^1}(4))\otimes\mathcal O\) by \(H^0(\mathcal O_{\mathbb P^1}(2))\otimes\mathcal O(-1)\). Its determinant is \(\mathcal O(3)\). Consequently
\[
            4-b=\deg J=3\deg\eta^*\mathcal O(1),\qquad b\in\{1,4\}. \tag{16}
\]
When \(b=1\) the image of \(\eta\) is a line and \(Z\) maps to it with degree one. Its varying pairs cover \(R_4\), so the ruled image spans \(\mathbb P^4\). It is a surface since its lines vary. Its degree, times the generic degree from the ruled surface, is three. Nondegeneracy forces degree at least three, so the map is birational and its image is a cubic scroll (possibly the cone). Only this component contributes to the limiting fibre cycle of \(Y\): the pushforward of the total fibre from the resolution is the Cartier fibre cycle of \(Y\), and twice this scroll already accounts for all six degrees. When \(b=4\), \(\eta\) is constant and the first-order image over the general point of \(Z\) is a fixed secant or tangent. Neither possibility says that the original surface is a double scroll. Its own rational image is the quartic curve.

Let \(\mathcal E\) be the set of parameters of possibility 2 in §5. On each the central quadratic polynomial image consists of the nine binary octics. Thus \(d_{2,z}\ge14-9=5\). Since \(D_2\le14\), there are at most two such parameters. Equations (4), (8) and (13) show that they cannot all be absent. More precisely
\[
 \sum_{z\in\mathcal E}\bigl(2043d_{2,z}-490d_{3,z}-5w_z\bigr)
                    \ \ge\ 420-17D_2\ \ge\ 182.                     \tag{17}
\]
Indeed the sum of (8) over the complete base is \(-420+17D_2\), whereas every summand outside \(\mathcal E\) is nonnegative. The weaker bound 182 can alternatively be read from the degree of a nonzero scalar contraction of (7), choosing a functional nonzero on all primitive quadrics in \(\mathcal E\). Thus (17) concerns actual local multiplicities, including any tangency. It neither counts Milnor numbers nor imposes a particular analytic equation on \(S\). Sections 1–8 establish the stated exclusion and the remaining two first-order alternatives.

## 9. Other types at the geometric generic point, a global check, and scope

For clarity the degree-six condition can be stated without prescribing the geometric generic model. For a smooth K3 with an ample degree-six polarization the alternatives are the embedded \((2,3)\), a double scroll, and a fixed-section system. This is the degree-six case of Saint-Donat's projective models, also Li–Tian §1. The geometric generic statements apply in characteristic zero by spreading the finite data to a finitely generated subfield. The following exclusions use the *actual* morphism in (1) over \(K=\mathbb C(B)\).

In the fixed-section case the unique reduced fixed prime of the complete evaluation ideal descends to \(K\). For example the fixed cycle is constructed at its codimension-one points over \(K\), and separable extension preserves the geometric multiplicities; uniqueness and characteristic zero also give descent by the Hilbert scheme. Its closure \(T\) is Cartier in the smooth \(X\). On the geometric generic K3 one has \(A=Z+4G,\ A Z=2,\ Z^2=-2\). In the absolute plane \(T\equiv uL+vF\) requires \(T^2 F=(LTF)^2/6=2/3\), contradicting \(-2\).

In the finite double-scroll case the separable quadratic extension of image fields gives a birational involution of \(X\) over \(K\). A birational self-map of smooth \(K_X\)-trivial \(X\) is an isomorphism in codimension one: on a common smooth resolution the two pulled-back top forms are proportional by birational invariance and their zero divisors have exactly the exceptional prime supports. On the generic fibre the involution fixes the polarization linearly as a pullback of the hyperplane. Its transform minus \(L\) is linearly equivalent to a sum of vertical primes, after lifting the generic rational function. All such primes are numerically proportional to \(F\) by §1. Applying the involution twice shows the numerical correction is zero, so it fixes \(L\) and \(F\) linearly by simple connectedness. It therefore preserves a very ample bundle and extends regularly by the section ring, using normality across the big open.

This involution must preserve the holomorphic three-form. To see this without a fixed-locus assumption on bad fibres, (2) gives \(H^i(X,jL)=0\) for every \(i\) and \(j>0\). Choose a linearization by rescaling its square to the identity. Then \(2L\) descends to a line bundle \(D\) on the finite projective quotient \(Y'\), since all stabilizers act trivially on its fibres (invariant local frames follow by averaging a section nonzero on a finite orbit). Invariant cohomology gives \(\chi(Y',nD)=0\) for all positive integers \(n\). The Euler characteristic of tensor powers is a polynomial including \(n=0\) by Riemann–Roch for projective schemes. Hence \(\chi(Y',\mathcal O)=0\). Taking invariants at \(n=0\) and using \(h^0(\mathcal O_X)=h^3(\mathcal O_X)=1,\ h^1=h^2=0\) gives trivial action on \(H^3(\mathcal O_X)\) and on the volume form. On the generic K3 the double-cover action is anti-invariant on its two-form by finite duality over the rational normal scroll, whose canonical sheaf has no section (the trace argument in §6 applies after scalar extension). The action is over \(K\), so multiplying by a base differential gives the same negative character on the threefold form at the generic point. This contradiction excludes the generic double scroll. These generic arguments are the degree-six adaptations of round 014 §9; the different genus-four equations and their bad fibres occupy §§2–8.

For a global sign check **outside** the null assumptions, take a general complete intersection of bidegrees \((1,2),(1,3)\) in \(\mathbb P^1\times\mathbb P^4\), with the second hyperplane as the polarization. Adjunction and Lefschetz give a smooth simply connected Calabi–Yau threefold of Picard number two. General choices give regular equations on every fibre, no zero cubic class modulo the quadric and generically smooth K3s (the failed regular-sequence loci have codimension greater than one, or first choose a general pencil of integral quadrics, then a general cubic pencil avoiding their multiples). The Koszul sequence gives \(V_1=\mathcal O^5,\ \deg V_2=1,\ \deg V_3=6\). In degrees two and three its relations are the quadratic equation and the five linear multiples together with the cubic, and all polynomials map onto sections on each fibre. Thus \(D_2=D_3=0,\ q=c=1\) using the actual relation degrees, and the discriminant has degree \(78+98=176=98\cdot6-412\cdot1\). The value \(-84\) belongs to (1) and (2), not to arbitrary complete-intersection equations. A smooth intersection of a rank-four quadric and a general cubic missing its vertex is a separate check that \(\Delta\) is nonzero on the generic-rank-four stratum even though the quadratic matrix determinant vanishes there.

**Remaining obligation.** For a genuine pencil satisfying (1), it is still necessary to exclude, or realize on the complete smooth \(X\), the nonnormal doubled-curve alternatives with first-jet length one or four in (16) and the total deficit (17). A multiplicity-two plane curve germ alone gives neither this deficit nor any of the Chern conditions. At its generic point the inclusion \((s)\subsetneq I\) specifically prevents the step \(H^0(\omega_C)=H^0(\omega_{B_0})\) in §5. The section tensor proof only extends over the supplied regular Hilbert charts, which have not been established at these nonnormal surfaces. For \(b=1\) the primitive pair has doubled scroll cycle but the original fibre maps to a curve, so substituting a finite double-cover normalization would change the problem. For \(b=4\) additional exceptional image components must supply the surface cycle. The actual section lattice or a geometric exclusion at these two types remains open.

The parent problem concerns both absolute and relative ordinary domains on the finite-sum effective nef and closed movable cones, their rational-hull formulations, and unmarked minimal-model and contraction finiteness in arbitrary dimension. None of the other possible opposite contractions, the existence problem for (1) with \(c_3(X)=0\), the cases without a second contraction, the non-\(\mathbb Q\)-factorial representation issue or the general relative and higher-dimensional assertions are settled here. The complete A+B+C target is **OPEN**.

## Primary references and provenance

- O. Benoist, *Degrés d'homogénéité de l'ensemble des intersections complètes singulières*, Ann. Inst. Fourier 62 (2012), Theorem 1.3, for reduced characteristic-zero multidegrees. The calculations with the rank-three tangent bundles in §2 independently specialize those two integers. [Author's manuscript](https://arxiv.org/pdf/1009.0704).
- A. Marian, D. Oprea and R. Pandharipande, *Segre classes and Hilbert schemes of points*, Ann. Sci. Éc. Norm. Supér. 50 (2017), §4.4.3, Proposition 3, on the reduced degree-six Noether–Lefschetz loci. The four independent tests, including which equation varies for 78 and 98, are spelled out in the companion *Divisor calculations over the moduli of K3 surfaces*, §0.4.3. [Article](https://mathweb.ucsd.edu/~doprea/segre.pdf) · [Test calculations](https://math.ucsd.edu/~doprea/curves.pdf).
- B. Saint-Donat, *Projective models of K-3 surfaces*, Amer. J. Math. 96 (1974), §§2, 5–6. Z. Li and Z. Tian, *Moduli space of quasi-polarized K3 surfaces of degree 6 and 8*, Proposition 1.7, Lemma 1.9 and §2. A. Di Lorenzo, *Integral Picard group of some stacks of polarized K3 surfaces of low degree*, for the distinct discriminant and boundary conventions in the ADE model. [Saint-Donat](https://doi.org/10.2307/2373709) · [Li–Tian](https://arxiv.org/pdf/1304.3219) · [Di Lorenzo](https://arxiv.org/pdf/1910.08758).
- V. Gritsenko, K. Hulek and G. K. Sankaran, *Moduli spaces of polarized symplectic O'Grady varieties and Borcherds products*, Lemma 3.3, Eichler's criterion for a lattice with two hyperbolic planes. D. Eisenbud and J. Harris, *On varieties of minimal degree (a centennial account)*, Proc. Sympos. Pure Math. 46 (1987), Part 1, 3–13, for the two cubic scrolls. [Eichler criterion](https://archive.ymsc.tsinghua.edu.cn/pacm_download/21/878-JDG-88-1-A3-gritsenko.pdf) · [Eisenbud's bibliography](https://eisenbud.github.io/papers/index.html).
- F. Catanese, M. Franciosi, K. Hulek and M. Reid, *Embeddings of curves and surfaces*, Nagoya Math. J. 154 (1999), Theorems 1.1 and 3.3(b). M. Furushima, *The complete classification of compactifications of \(\mathbb C^3\) which are projective manifolds with the second Betti number one*, §1, Lemmas 1.1–1.3, for the conductor sequence of an integral nonnormal Gorenstein surface of K3 type. Section 8 derives the needed genus-zero conclusion directly. [Curve theorem](https://people.dm.unipi.it/franciosi/lavori/embeddings.pdf) · [Conductor computation](https://archive.mpim-bonn.mpg.de/id/eprint/2170/1/preprint_1993_6.pdf).
- R. Miranda, *The basic theory of elliptic surfaces*, Lecture III, §§3–4, for the minimal Weierstrass reduction and its rational double points. R. Hartshorne, *Deformation Theory*, §§6, 9, for the local complete intersection embedded obstruction; SGA 4, Exp. XII, proper base change for the root-lifting constant finite coefficients. [Miranda](https://www.math.colostate.edu/~miranda/BTES-Miranda.pdf) · [Hartshorne](https://doi.org/10.1007/978-1-4419-1596-2) · [Proper base change](https://stacks.math.columbia.edu/tag/095T).
- K. Oguiso, *On algebraic fiber space structures on a Calabi–Yau 3-fold*, Internat. J. Math. 4 (1993), Corollary (3.2), and V. Lazić, K. Oguiso and T. Peternell, *Nef line bundles on Calabi–Yau threefolds, I*, Theorem 1.3 and the discussion immediately following it. The threefold log abundance input and its correction are those of S. Keel, K. Matsuki and J. McKernan. [Oguiso](https://doi.org/10.1142/S0129167X93000248) · [Lazić–Oguiso–Peternell](https://arxiv.org/pdf/1601.01273) · [Log abundance](https://doi.org/10.1215/S0012-7094-94-07504-2) · [Correction](https://arxiv.org/pdf/math/0302360).

This is one independent original-obstacle dispatch, awaiting nonauthor verification. The predecessor round014.md is 65,506 bytes, SHA-256 **52047c0f591adfa6ca057cd17729b5fdb05b00c706f8b62dc09e68438b530cb5**. The journal prefix before this dispatch is 36,071 bytes, SHA-256 **b8ef91bf8eafc02eeab4652ed515f043f436538b27fdf137096c2d2edb51f2d3**.


## Full source II: original doubled-curve exclusion and the general degree-six slope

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

This is one independent research dispatch. The preceding complete mathematical manuscript [round015.md](../../../research/workspaces/ultimate-boss1-20261129/independent/round015.md) has 63,990 bytes and SHA-256 940f30fd10ce6e5fcd55f05adbb9efc0a0949dbfd599476febb455041a0f9626. The pre-round journal prefix has 38,798 bytes and SHA-256 c423586870811093e06048ffd3b83c0d93c345522672c4a7de7963a8907cfc5b. The new results await nonauthor verification before any publication or promotion.

# Round 009 · The positive normal direction of a null K3 surface

This is the ninth actual independent round of Boss3. The parent problem is **OPEN**. The absolute results below are candidates for nonauthor review.

Let \(X\) be a smooth connected projective complex fourfold with \(K_X\simeq\mathcal O_X\), let \(L\) be nef of numerical dimension two, and let \(S\subset X\) be a smooth K3 surface with \(L|_S\equiv0\) and \([S]^2=0\). Replace a rational line bundle by a fixed Cartier multiple throughout. Write \(\ell=c_1(L)\), \(N=N_{S/X}\), and \(H\) for a very ample divisor on \(X\). We use the following additional hypotheses only in the indicated results.

\[
 q(X)=0,\qquad
 \ell^2 H D=0,\ D\text{ a prime divisor}
 \quad\Longrightarrow\quad [D]\in\mathbf R_{>0}[L].                            \tag{1}
\]

The divisor condition holds when \(\rho(X)=2\), since the nonzero functional kills \(L\) and is positive on \(H\). A positive generic Lelong number **on this \(S\)** is a separate hypothesis. The existence of some positive surface for a minimal metric does not identify its surface with a K3.

The main conclusions are the forced residual coefficient \(\delta_1\ge\lambda/2\) in (5), a finite bound (7) on smooth prolongations of the distinguished normal direction, automatic existence of its second center for a nef and big normal subline, the local test (9) for its third center, and genuine reduced Hilbert motion when \(h^0(N)\le5\). The results on the actual multiplier ideals do not require formal triviality of \(L\).

## 1. The normal line and the cohomology class of the surface

On a K3 surface a numerically trivial line bundle is trivial. Indeed Riemann–Roch and Serre duality give a section of it or its inverse, and a nonzero effective divisor has positive ample degree. Adjunction gives \(\det N=\mathcal O_S\), and the self-intersection formula gives \(\int_S c_2(N)=0\). Consequently
\[
 h=h^0(N)=h^2(N),\qquad \chi(N)=4,\qquad h^1(N)=2h-4.                 \tag{2}
\]
The Hilbert tangent and obstruction spaces of a regular embedding are \(H^0(N)\) and \(H^1(N)\). The elementary local dimension bound gives motion for \(h<4\). Section 5 improves this to \(h\le5\). If \(h>2\), two sections independent at the generic point would have nonzero constant wedge, trivializing \(N\) and forcing \(h=2\). The saturated span of all sections is therefore a unique line bundle \(A\subset N\). Saturation makes it reflexive on the smooth surface, by the depth lemma applied to the torsion-free quotient. Its quotient is a rank-one torsion-free sheaf with double dual \(A^{-1}\). Thus
\[
 0\longrightarrow A\longrightarrow N\longrightarrow I_P A^{-1}
   \longrightarrow0,\qquad h^0(A)=h,\qquad {\rm length}(P)=A^2.         \tag{3}
\]
Locally the injection has coordinates \(f,g\) without a common divisor. Its cokernel is identified with their ideal using the determinant. Wherever \(P\) is nonempty \(f,g\) are a regular sequence there. Put \(U=S\setminus\operatorname{Supp}P\) and \(a=A\cdot H|_S>0\). We use this *same* \(U\) for every prolongation below. Removing a divisor would invalidate the degree bounds. The line \(A\) and its section of \(\mathbf P(N)|_U\) are invariant under every automorphism preserving \(S\). We use projective bundles of lines.

At \(\rho(X)=2\) the cohomology class of the surface satisfies
\[
  [S]=c\,\ell^2\ \text{in }H^4(X,\mathbf Q),\qquad
  c=\frac{H^2[S]}{H^2\ell^2}>0,\qquad c_2(X)\ell^2=24/c.              \tag{4}
\]
Indeed put \(v=[S]-c\ell^2\). The class \(Hv\) pairs to zero with the basis \(H,\ell\) of the rational Néron–Severi space, by definition of \(c\), nullity on \(S\), and \(\ell^3=0\). The latter vanishing also holds in cohomology for nef numerical dimension two because the limits of positive representatives of \((\ell+\epsilon H)^3\) have mass tending to zero, hence have zero class in the limit. Inverting hard Lefschetz \(H^2:H^2(X)\to H^6(X)\) sends \(Hv\) to a rational \((1,1)\)-class. It belongs to the Néron–Severi space and is orthogonal to it for the nondegenerate divisor Hodge-index pairing with \(H^2\). Thus \(Hv=0\). Now \(v^2=0\) by the three equalities \([S]^2=\ell^2[S]=\ell^4=0\). The primitive real \((2,2)\)-pairing is positive definite. Hence \(v=0\). The tangent-normal sequence on \(S\) gives \(\int_S c_2(X)=24\), proving the last equality. In particular the quadratic Riemann–Roch coefficient of \(mL\) is \(1/c\).

One consequence of (4) costs no metric hypothesis. An effective divisor \(D\) containing \(S\) and smooth along \(U\) cannot have \(N_{U/D}=A|_U\), since that would give \(\mathcal O_X(D)|_U=A^{-1}|_U\), extending over the omitted points, whereas \(D H[S]=cD H\ell^2\ge0\) and \(-A H|_S<0\). For the last inequality with \(D\) one takes limits of ample intersections on the effective divisor. This excludes that actual divisor. It does not assert algebraization of a formal hypersurface.

## 2. A compulsory coefficient for the actual multiplier ideals

Let \(T\) be the curvature of a specified positive metric in \(c_1(L)\), and let \(J_m=\mathcal I(mT)\). In the intended application \(T=T_{\min}\) has minimal singularities. Suppose its generic Lelong number \(\lambda\) on \(S\) is positive. Put \(Y_1=\operatorname{Bl}_S X\), \(E_1=\mathbf P(N)\), and let \(S_1\) be the section \(\mathbf P(A)|_U\) over \(U\). Its closure is an irreducible degree-one multisection. Blow up \(S_1\) over \(X\setminus\operatorname{Supp}P\). Denote by \(v_1,v_2\) the valuations of the two exceptional divisors at their generic points. Write \(\delta_1=v_2(T)-v_1(T)\), the generic Lelong number along \(S_1\) of the positive current \(\pi_1^*T-\lambda[E_1]\) on \(Y_1\). There is no restriction of this current to \(E_1\) in this definition.

**Theorem 1.** With (3) and \(\lambda>0\),
\[
 v_2(J_m)-v_1(J_m)\ \ge\ \tfrac12(v_1(J_m)-C),\qquad
 \delta_1\ge\lambda/2,\qquad
 C=\frac{B|_S\cdot H|_S}{a},\quad B=K_X+5H.                           \tag{5}
\]
The generic ideal at \(\eta_S\) therefore differs from every ordinary maximal-ideal power for all sufficiently large \(m\). In particular the distinguished direction is charged even without making a prior guess about the generic primary.

**Proof.** The same \(B\) works for every \(m\). Nadel vanishing for \(mT+(5-i)\omega_H\), \(1\le i\le4\), makes \(J_m(mL+B)\) 0-regular with respect to \(H\). It is globally generated. For any fixed divisorial valuation, the limit \(v(J_m)/m\to v(T)\) follows from two bounds. Integrability along a general point of the divisor, including its relative Jacobian, gives \(v(J_m)>m v(T)-A_X(v)\), and the local Demailly approximant \(m^{-1}\log|J_m|\ge\varphi-O_m(1)\) for a local weight of \(T\) gives the opposite bound \(v(J_m)\le m v(T)\). The generic Lelong number equals the first blowup value, as one sees for the approximants by ordinary generic order, then for the original metric by these inequalities and convergence of the ordinary Lelong numbers at a very general point. These facts apply to the residual weight on \(Y_1\) as well.

Take a nonzero global section of \(J_m(mL+B)\) and consider it as a divisor section. Suppose its order along \(S\) is \(k\). Its pullback divided by the exceptional factor of order \(k\) is a section of \(\pi_1^*(mL+B)-kE_1\). On \(S_1\) this line bundle is \(B|_U-kA|_U\), because \(\mathcal O(E_1)|_{S_1}=A|_U\). The two normal sequences give
\[
 0\longrightarrow A^{-2}\longrightarrow N_{S_1/Y_1}
                 \longrightarrow A\longrightarrow0 \quad\text{on }U.
\]
Indeed its first term is \({\rm Hom}(A,N/A)\), and its quotient is the newest exceptional normal. If the order of the strict transform along \(S_1\) is \(l\), its first nonzero **ambient** jet is a section of \((B-kA)\otimes\operatorname{Sym}^l N^*_{S_1/Y_1}\) on \(U\). For a regular center, generic membership in each ordinary ideal power extends across the center because its successive quotients are locally free on the integral center. Thus the jet exists on all of \(U\). Its filtration has graded lines \(B+(-k+2l-3i)A\), \(0\le i\le l\). Some graded piece has a nonzero section on \(U\), which extends over \(P\) on the smooth normal \(S\). Its ample degree is nonnegative, so \(2l\ge k-C\). This bound controls higher Taylor terms that can lower the ambient multiplicity relative to the multiplicity of the restricted binary form on \(E_1\).

Choose a general section attaining both \(v_1(J_m)\) and \(v_2(J_m)\). Global generation at the generic point and the exclusion of two proper complex linear subspaces suffice. Then \(v_2(J_m)=k+l\), giving (5) and its limit. For an ordinary power of the generic maximal ideal the two valuation minima coincide because a parameter whose tangent form is nonzero on the selected line has both values one. This proves the assertion about the actual ideal. The proof also works for any specified metric meeting the stated hypotheses, but an assertion about a different metric's positive surface cannot be applied to the minimal one. \(\square\)

[Demailly, *Regularization of closed positive currents and intersection theory*, Proposition 3.1](https://www-fourier.ujf-grenoble.fr/~demailly/manuscripts/regularization.pdf) · [Kim–Kollár, arXiv:2312.16140v2, §§2.2, 3](https://arxiv.org/html/2312.16140v2) · [Demailly–Ein–Lazarsfeld, arXiv:math/0002035v2, §1, Lemma 1.4 and Corollary 1.5](https://arxiv.org/pdf/math/0002035)

## 3. A finite bound on lifting that direction

Work above \(X\setminus\operatorname{Supp}P\) for these blowups. At \(S_1\) the direction of a smooth hypersurface through \(S\) with normal subline \(A\) must lift transversely to \(E_1\). In general, given a free chain \(S_1,\ldots,S_j\) over \(U\), write \(Y_j\) for the ambient iterated blowup and \(E_j\) for its newest exceptional divisor. The actual choices required for the next center are splittings, over all of \(U\), in
\[
 0\longrightarrow A^{-(j+1)}\longrightarrow N_{S_j/Y_j}
                    \longrightarrow A\longrightarrow0.                 \tag{6}
\]
The new center in \(\mathbf P(N_{S_j/Y_j})\) is the section of the chosen line. The line projects isomorphically onto \(A\), so the center avoids the strict transforms of all older exceptional divisors over \(U\). The sequence for \(j=1\) was proved above. Inductively the relative normal of the new section in its exceptional bundle is \({\rm Hom}(A,A^{-(j+1)})\), and the exceptional normal is again \(A\). This proves (6) at every stage that exists. For \(j\ge1\) its obstruction is the extension class \(e_{j+1}\in H^1(U,A^{-(j+2)})\). The set of splittings when nonempty is a torsor under \(H^0(U,A^{-(j+2)})=0\). Thus these globally regular choices are unique where they exist. The first center \(S_1\) always exists by (3).

**Theorem 2.** Suppose \(T\) has no divisorial positive part and \(S_1,\ldots,S_p\) exist as just specified. For \(v_j\) the valuation of \(E_j\), the limit \(v_{j+1}(T)-v_j(T)\) is at least \(\lambda/2\), \(1\le j\le p\). Moreover
\[
 \ell^2-\bigl(1+p/4\bigr)\lambda^2[S]\in
       \overline{\operatorname{Eff}}^{\,2}(X),\qquad
 p\le4\left(\frac{H^2\ell^2}{\lambda^2 H^2[S]}-1\right).
                                                                            \tag{7}
\]
At \(\rho(X)=2\) the ratio in parentheses is \(1/(c\lambda^2)-1\). In particular \(c\lambda^2\le4/5\) from the compulsory first center. No smooth formal hypersurface over \(U\) can have \(N_{U/D}=A|_U\) under these metric hypotheses.

**Proof.** Let \(k_i\) be a global generator section's order on successive strict transforms, with \(k_0\) its generic \(S\)-order. Its transform line restricts to \(B-(\sum_{i<j}k_i)A\) on \(S_j\), by recursive pullback and subtraction of \(k_{j-1}E_j\). Applying the first-nonzero-jet proof to (6), the largest multiple of \(A\) in the filtered symmetric conormal is \((j+1)k_j A\). Hence
\[
 (j+1)k_j\ \ge\ \sum_{i<j} k_i-C,\qquad
 k_j\ge(k_0-C)/2\quad(1\le j\le p).
\]
The second inequality is induction, starting with (5). On this free chain, \(v_{j+1}(s)=\sum_{i=0}^j k_i\). A single general section simultaneously attains all the finitely many valuations of \(J_m\). Division by \(m\) and passage to the limit give the asserted lower bounds.

The multiplier base locus has no divisor, by generic integrability where the generic divisorial Lelong number is zero (or Skoda at a very general point of each prime). Two general sections therefore meet properly. Their local intersection at the generic point of \(S\) is computed in a two-dimensional regular local ring. Blowing up a closed rational point subtracts the product of the two orders. The remaining intersection is the sum of nonnegative local intersections on the exceptional line, with residue degrees. This follows from the projection formula and exceptional self-intersection \(-1\). Iterating at the specified free points bounds the initial coefficient below by \(k_0^2+p\max(0,(k_0-C)/2)^2\), with \(k_0=v_1(J_m)\) for the general pair. Subtract the corresponding lower real coefficient of \([S]\) from that effective cycle, divide by \(m^2\), and take the limit of its numerical class. Pairing with \(H^2\) gives (7). A smooth formal hypersurface with the stated subline supplies a transverse section at every blowup because \(U\) is a Cartier divisor in it, its blowup along \(U\) is itself, and the newest ambient exceptional divisor restricts to \(U\). Finite jets of an algebraic formal hypersurface yield the algebraic sections used above. Equation (7) forbids the resulting chain. \(\square\)

There is a direct fixed-level test, useful also without comparing cycle coefficients. At any \(m\) with \(k_0=v_1(J_m)>C\) suppose \(Q=(J_m)_{\eta_S}\) is maximal-ideal-primary, as it is here for \(m\gg0\). Choose \(b_m\) with \(\mathfrak m_{\eta_S}^{b_m}\subset Q\). A curvilinear thickening of length \(r\) over \(U\) means an embedded finite normal-direction thickening there with successive ideals generated locally by \(t^j\), whose graded lines are \(A^{-j}\), \(0\le j<r\), and whose ambient conormal surjects onto the first one. A global generator of \(J_m(mL+B)\) vanishes through order \(k_0-1\). If its restriction had a first nonzero coefficient \(j\ge k_0\), it would give a section of \(B-jA\) over \(U\), impossible by degree and Hartogs. Therefore every generator vanishes on the thickening. At the generic point \(\mathfrak m^{b_m}\) maps onto \((t^{b_m})\) as an ideal in the truncated DVR. Thus \(r\le b_m\). This argument uses the actual ideal at one level. It makes no finite-cluster assertion.

## 4. The second center and a local computation of the third

In fact \(e_2\) comes from \(H^1(S,A^{-3})\). At each \(p\in\operatorname{Supp}P\), take a neighborhood where \(S\) has regular ideal parameters \(x,y\) and the normal line is generated by \(v=(f,g)\) in this frame. Lift \(f,g\) to \(F,G\) on the neighborhood. The actual hypersurface \(Fy-Gx=0\) is smooth along the punctured part of \(S\) and supplies exactly the prescribed direction there. Thus \(e_2\) vanishes on a punctured neighborhood of each \(p\), and the localization sequence and excision at these finitely many points kill its image in \(H^2_P(S,A^{-3})\). If \(A\) is nef and \(A^2>0\), Kawamata–Viehweg and Serre duality give \(H^1(S,A^{-d})=0\) for every \(d>0\). Consequently \(e_2=0\) and \(S_2\) really exists on all \(U\). Equations (6) and (7) give a second residual coefficient at least \(\lambda/2\), and
\[
                    c\lambda^2\le 2/3\quad(\rho(X)=2).                  \tag{8}
\]
At a later stage the prescribed earlier lift may already fail to be induced by any suitable local hypersurface near \(p\). The same excision step cannot be iterated without checking that point.

Here is that check at the first such stage. Assume \(A\) nef and big, so the second center is fixed. Choose regular coordinates at \(p\) in which the completed surface ring is \(R=\mathbf C[[z_1,z_2]]\), the completed ambient ring is \(R[[x,y]]\), and the normal injection in fixed frames is \(v=(f,g)\), \(I_P R=(f,g)\). These parameters exist by smoothness and the regular immersion, choosing lifts of two parameters of \(S\). Work in finite normal jets over the punctured spectrum of \(R\), covered by \(D(f),D(g)\). With the base parameters held fixed a transverse second jet can be written
\[
   (x,y)=vt+w t^2\bmod t^3,\qquad b=\det(v,w)\in R .
\]
Indeed on each of these two opens one component of \(v\) is a unit. The graph of a jet of a smooth hypersurface there is equivalently a graph in the two normal coordinates over the fixed base. Changing the parameter by \(t\mapsto t+\alpha t^2\) replaces \(w\) by \(w+\alpha v\). Thus \(b\) glues on the punctured base and extends to \(R\). This describes the section of the twice-blown-up normal fibers as well. In the chart \(f\ne0\) one uses \(x\) as parameter of the graph and successively divide its transverse difference by \(x\) at both point blowups. The chart \(g\ne0\) uses \(y\). No global retraction of \(X\) onto \(S\) is required.

The third-center obstruction in these frames, up to sign, is
\[
             \left[\frac{2b^2}{fg}\right]\in H^2_{\mathfrak m}(R).
 \quad\text{It vanishes precisely when}\quad b^2\in(f,g).               \tag{9}
\]
Take \(w_f=(0,b/f)\), \(w_g=(-b/g,0)\). Their difference is \(b v/(fg)\). For a third coefficient \(z\,t^3\), the parameter change \(t\mapsto t+\alpha t^2+\beta t^3\) changes \(z\) to \(z+2\alpha w+\beta v\). Its transverse coefficient \(\det(v,z)\) changes by \(2\alpha b\). The two charts therefore give (9) in their Čech quotient \(R_{fg}/(R_f+R_g)\). Conversely, a coboundary supplies the two transverse third coefficients, while the free multiple of \(v\) is absorbed by \(\beta\). For the regular parameters *of the ideal* \(f,g\) (they need not generate the maximal ideal), the map \(R/(f,g)\to H^2_{\mathfrak m}(R)\), \(u\mapsto[u/(fg)]\), is injective. For example \(((f^{n+1},g^{n+1}):(fg)^n)=(f,g)\), by regularity of the sequence and its powers, and the direct limit computes the local cohomology. This proves the membership test. Completion detects vanishing in local cohomology by flat base change and faithful flatness. Although the coordinates and \(b\) depend on the local frames and retraction, the vanishing test computes the intrinsic extension class.

The image of \(e_3\in H^1(U,A^{-4})\) in \(H^2_P(S,A^{-4})\) is detected at exactly these punctures. Since \(H^1(S,A^{-4})=0\) in this branch, \(S_3\) exists if and only if (9) vanishes at every \(p\). For reduced \(P\) this means each chosen local \(b(p)\) is zero. In that case (7) implies \(c\lambda^2\le4/7\) at rank two. At least one later extension must fail if all earlier ones pass, by (7). We have no global computation of these \(b\)'s for a hypothetical isolated K3 with positive minimal mass.

## 5. Actual Hilbert motion through five tangent dimensions

**Theorem 3.** On any smooth projective complex fourfold with trivial canonical bundle, a smooth K3 surface of self-intersection zero and \(h^0(N)\le5\) lies on a positive-dimensional reduced Hilbert germ. Under the nullity and divisor assumptions (1), this gives \(H^0(X,L^d)\ne0\) for some \(d>0\). There is no minimal-metric or Euler-polynomial hypothesis in this theorem.

**The actual local equations.** Fix a trivialization of \(K_X\). The checked text is Bae–Kool–Park arXiv:2208.09474v2, revised 19 May 2025 and subsequently published in Geometry & Topology. The cited chart and fixed-determinant identifications are present in this version. The authors use this fourfold convention in §1.4, including fourfolds with \(H^2(\mathcal O_X)\ne0\). For their \(q=-1\) the pair is a surjection \(\mathcal O_X\to\mathcal O_Z\). Flat families of these quotients are exactly flat embedded families, via the kernel ideal. In fixed Chern character \(v={\rm ch}(\mathcal O_S)\) this gives the Hilbert germ at \(S\), because the Chern character of the flat family is locally constant. The pair complex \([\mathcal O_X\to\mathcal O_S]\) is quasi-isomorphic to \(I_S\) in degree zero. It is simple and has trivial determinant because it agrees with \(\mathcal O_X\) off a codimension-two subset and has rank one on smooth \(X\). Their Theorem 3.19 gives an open embedding of the *moduli spaces* of pairs into the simple perfect complexes of fixed trivial determinant. Thus passing to the complex gives the same classical scheme germ, including nilpotents. No deformation of the ambient fourfold or of an unmarked sheaf on \(S\) is counted here.

The tangent is \({\rm Hom}(I_S,\mathcal O_S)=H^0(N)={\rm Ext}^1(I_S,I_S)_0\) via this open embedding. Bae–Kool–Park Proposition 4.24 identifies \({\rm Ext}^2(I_S,I_S)_0\) with \(H^1(N)\), preserving the nondegenerate symmetric Serre form. Subscript 0 denotes the trace-free, fixed-determinant part. Its dimension is \(2h-4\) by (2), also when \(H^2(\mathcal O_X)\ne0\). The ordinary fixed-determinant derived chart, in their proof of Theorem 4.6 on p. 76 of arXiv v2, uses Brav–Bussi–Joyce Theorem 5.18(ii) and a chart minimal at the point. This chart exists independently of the subsequent use of semiregularity in that proof. Its classical truncation is cut out by an isotropic section \(s\) of an orthogonal bundle on a smooth scheme \(M\). In the three-term tangent complex \(T_M\to E\to\Omega_M\) both differentials at the point vanish by minimality. Its first and middle fibers give the tangent and obstruction spaces just identified. Locally analytically trivialize the orthogonal bundle with its quadratic form (invertible functions have square roots on a small ball). The resulting map germ is
\[
 \kappa:(\mathbf C^h,0)\longrightarrow(\mathbf C^{2h-4},0),\qquad
 Q(\kappa)=0,\quad d\kappa(0)=0,\quad {\rm Hilb}(X)_{[S]}=Z(\kappa).
                                                                         \tag{10}
\]
Here equality is an isomorphism of analytic germs. These are *unreduced obstruction theory* equations for the Hilbert scheme. The term “reduced” in “reduced virtual cycle” has a different meaning from the reduction of its underlying scheme.

**The dimension and topology argument.** Equation (2) and the elementary deformation bound settle \(h\le3\). For \(h=4\), (10) takes values in the three-dimensional quadratic cone in \(\mathbf C^4\). If the zero fiber were isolated, the analytic map germ to its image would be finite. To see this directly, take a sufficiently small source ball with no other zero in its closure. The norm of \(\kappa\) has positive minimum on its boundary. Above a sufficiently small target ball its restriction in the source ball is proper, and the fibers, being compact analytic subsets in a ball, are finite. Its analytic image has dimension \(h\). This gives a contradiction at \(h=4\).

For \(h=5\), an isolated zero would give a finite surjective map of germs
\[
                   (\mathbf C^5,0)\longrightarrow (Q_0,0),\qquad
 Q_0=\{Q=0\}\subset\mathbf C^6 .
\]
The image is the full germ because the target is irreducible of dimension five and the finite image has the same dimension. Choose representatives as above, shrinking so the only point over the vertex is the origin. On the punctured target and inverse image this is a proper holomorphic map between smooth oriented real ten-manifolds, of positive generic degree \(d\). It injects complex de Rham cohomology by the degree formula. For a closed smooth form \(\alpha\), pushforward of the current of its pullback is \(d[\alpha]\), by change of variables off the analytic branch locus, which has measure zero. Proper pushforward commutes with \(d_{\rm dR}\), and currents compute ordinary de Rham cohomology. These injections are compatible with shrinking, with constant generic degree. Punctured inverse images of shrinking balls form a cofinal family of neighborhoods of the punctured source germ. Failure of cofinality would give points outside a fixed source neighborhood accumulating over zero, contradicting properness and the singleton fiber. Source cohomology in degree four in this direct limit is zero, since punctured balls in \(\mathbf C^5\) retract to \(S^9\).

On the target, radial projection identifies each punctured small cone neighborhood up to homotopy with the circle bundle of \(\mathcal O_{Q^4}(-1)\) on the smooth projective quadric \(Q^4\subset\mathbf P^5\). Its Gysin sequence gives \(H^4\) equal to \(H^4(Q^4)/c_1(\mathcal O(1))H^2(Q^4)\), of dimension one. Indeed the Plücker equation identifies \(Q^4\) with \({\rm Gr}(2,4)\), whose Schubert cells have one complex codimension-one cell, two of codimension two, and no odd real-dimensional cells. The hyperplane square is nonzero by ampleness. The restriction maps under further shrinking are isomorphisms on this group. This contradicts the injection into the degree-four punctured source cohomology. Hence an isolated reduced Hilbert point is impossible for \(h=5\) as well.

**From the germ to the section.** Choose a nonconstant integral Hilbert curve through the point, normalize it and take the universal family. Geometric integrality is open at the smooth fiber. The degree \(LH[S_t]\) is constant in the flat family, so its zero value and nefness give numerical triviality of \(L\) on each integral general member. Indeed a hyperplane section of a sufficiently high multiple of \(H\) through any prescribed curve controls its nonnegative \(L\)-degree. The union of the moving integral surfaces is an integral divisor \(D\), since a two-dimensional image would contain the same entire member for all general parameters. On a smooth resolution of the incidence threefold over the parameter curve, write \(M\) for the pullback of \(L\) and \(F\) for a general fiber. Then \(M,F\) are nef, \(F^2=0\), and \(M F H'=0\) for any ample \(H'\) there, by numerical triviality on the general fiber. The divisor Hodge-index signature with \(H'\) implies \(M\) is numerically proportional to \(F\), since the perpendicular space of a nonzero isotropic vector is negative semidefinite with precisely that radical, while \(M^2H'\ge0\). Thus \(M^2\equiv0\). The evaluation is generically finite onto \(D\), hence \(L^2HD=0\). By (1) the prime \(D\) is positively proportional to \(L\), and this proportion is rational by intersection with \(H^3\). Since \(q(X)=0\), a numerically trivial line bundle on \(X\) is torsion, by finiteness of the torsion in the Néron–Severi group. Clearing these two denominators supplies an effective positive power of \(L\). \(\square\)

**How far the CY4 identities go.** Bae–Kool–Park Theorem 4.5 constructs a reduced virtual cycle and Corollary 4.27 gives reduced virtual dimension \(2+\rho_\gamma/2\) here, where \(\gamma=[S]\) and \(\rho_\gamma\) is the rank of the Serre pairing pulled back to \(H^1(T_X)\) by the ambient deformation map \(u:H^1(T_X)\to H^1(N)\). Proposition 4.24 identifies \(u\) with restriction followed by normal projection, dual to semiregularity. Theorem 4.6 equates semiregularity with smoothness *of the stated dimension*. It does not assert semiregularity or nonzero virtual class at each such Hilbert point. Even nonvanishing on another connected component would not give motion here.

When \(\rho(X)=2\) and \(H^2(X,\mathcal O_X)=0\), (4) gives \(t\mathbin{\lrcorner}\gamma=2c\,\ell\,(t\mathbin{\lrcorner}\ell)=0\) for every \(t\in H^1(T_X)\). By their Proposition 4.9 the pulled-back pairing is zero, so \(\rho_\gamma=0\) and \({\rm im}(u)\) is totally isotropic. If \(h>2\), \(H^1(N)\ne0\) is nondegenerate. Thus \(u\) cannot be onto, and the ideal sheaf is *not* semiregular in this branch. Abstract isotropy in (10) also admits an isolated zero at the ranks \(h=8,\ 2h-4=12\). Take four disjoint pairs of variables and in each block use \((x^2,xy,y^2)\) with quadratic form \(ac-b^2\). The four-block target form is nondegenerate, and vanishing of all coordinates forces the origin, with derivative zero. This is a test of the abstract local-algebra inference only. We have no realization of that germ as a K3 Hilbert germ in the required projective geometry and draw no geometric counterexample from it.

[Bae–Kool–Park, arXiv:2208.09474v2, §§1.3–1.4, Theorems 3.19, 4.5, 4.6, Proposition 4.9, Proposition 4.24 and Corollary 4.27](https://arxiv.org/pdf/2208.09474v2) · [Geom. Topol. 30 (2026), 2431–2564](https://doi.org/10.2140/gt.2026.30.2431) · [Brav–Bussi–Joyce, arXiv:1305.6302v4, Definition 2.13, Theorem 5.18(ii)–(iii)](https://arxiv.org/pdf/1305.6302v4)

## 6. The actual first Picard obstruction and every higher restriction

Let \(I=I_S\) and \(S^{(r)}=V(I^r)\). For every \(r\ge1\), the chosen \(L\) has a canonical class
\[
 \ell_r(L)\in H^1(S,I/I^r)\simeq
      \ker({\rm Pic}(S^{(r)})\to{\rm Pic}(S)).
\]
This is the logarithm of transition functions lifting a trivialization of \(L|_S\). The characteristic-zero finite log identifies the nilpotent group \(1+I/I^r\) with its additive group, and the global units of \(S\) are constants, which lift. The classes are compatible, and \(\ell_r(L^d)=d\ell_r(L)\). In particular a common power trivial at every order on this K3 is equivalent to \(L\) itself trivial at every order. It is not enough to check a growing finite list of powers. If the first nonzero class occurs at order \(j+1\), it is detected in
\[
 H^1(S,\operatorname{Sym}^j N^*)\big/
         \partial H^0(S,I/I^j),                                         \tag{11}
\]
by the additive sequence with kernel \(I^j/I^{j+1}=\operatorname{Sym}^jN^*\). This quotient accounts for changes of a previously chosen trivialization.

The first class \(\xi=\ell_2(L)\in H^1(N^*)\) maps to \(i^*d\log L\in H^1(\Omega_X^1|_S)\), since a transition \(1+f\) has derivative \(df\) on \(S\). The map is injective by the conormal sequence and \(H^0(\Omega_S^1)=0\). A further constraint involving the actual ambient fourfold is
\[
  \langle \xi,u(t)\rangle=i^*(t\mathbin{\lrcorner}c_1(L))
                      \in H^2(S,\mathcal O_S),\qquad t\in H^1(T_X),    \tag{12}
\]
using the \(d\log\) normalization for \(c_1\) and fixing the cup order on both sides. This follows from the natural pairing of the restricted tangent and cotangent sequences. In particular \(\xi\) annihilates \({\rm im}(u)\) if \(H^2(X,\mathcal O_X)=0\). Equation (12) leaves a genuine possible orthogonal complement.

Under the determinant identification \(N\simeq N^*\), the map \(N^*\to A^{-1}\) is restriction to tangent vectors in \(A\), with image \(I_P A^{-1}\) and kernel \(A\). The exact groups controlling the first obstruction are
\[
 \begin{split}
 0&\longrightarrow H^1(A)\longrightarrow H^1(N^*)
       \longrightarrow H^1(I_P A^{-1})\longrightarrow0,\\
 0&\longrightarrow H^0(P,A^{-1}|_P)\longrightarrow H^1(I_P A^{-1})
       \longrightarrow H^1(A^{-1})\longrightarrow0.                   \tag{13}
 \end{split}
\]
Here \(H^0(A^{-1})=H^2(A)=0\). When \(A^2=0\), \(P=\varnothing\) and both exterior groups \(H^1(A),H^1(A^{-1})\) have dimension \(h-2\). The actual class projected onto \(H^1(A^{-1})\) is the first restriction along the distinguished curvilinear direction. If in addition \(A\) is nef it is \(kE\) for a primitive elliptic pencil, \(h=k+1\), and \(h^1(A^{-d})=dk-1\) by Riemann–Roch. One elementary way to see the pencil assertion is to write \(A=kE\) with \(E\) primitive nef isotropic. Riemann–Roch gives \(h^0(E)\ge2\). For its moving part \(M\), nefness gives \(E M=0\). Hodge index and \(M^2\ge0\) force \(M\) numerically proportional to \(E\), and primitivity and positivity force \(M=E\) with no fixed part. Two members have intersection zero, so there are no base points. The resulting map has curve image and its Stein base is \(\mathbf P^1\) since \(q(S)=0\). Primitivity gives \(E\) as the fiber class. No elliptic-pencil assertion is needed for a nonnef \(A\).

When \(A^2>0\), the zero scheme in (3) must be retained. If \(A\) is nef and big, (13) identifies the full obstruction group \(H^1(N^*)\) with \(H^0(P,A^{-1}|_P)\), while the first restriction along \(A\) vanishes in \(H^1(A^{-1})=0\). In particular the full first obstruction has only \({\rm length}(P)\) parameters, and the value of the full obstruction still requires computation. Restricting \(H^1(S,N^*)\) to \(U\) is injective by depth two. Describing the parameters by the finite scheme does not give a trivialization off that scheme. With additional \(H^2(X,\mathcal O_X)=0\), (12) imposes the stated linear equations on these finite data.

At every order \(j\ge1\), Riemann–Roch and self-duality give
\[
 h^1(\operatorname{Sym}^jN^*)=
    2h^0(\operatorname{Sym}^jN^*)-2(j+1)
 \ \ge\ 2h^0(A^j)-2(j+1).                                               \tag{14}
\]
Indeed the two formal Chern roots of \(N\) sum to zero and their product has degree zero, so the degree-four Chern-character term of each symmetric power has zero integral. Its rank is \(j+1\), and the inclusion \(A^j\to\operatorname{Sym}^jN^*\) is injective. The right side is at least \(2j(h-2)\). To see this, restrict \(H^0(A)\) injectively to a sufficiently ample smooth curve and choose a basis with distinct vanishing orders at one point. Sums of \(j\) members of any set of \(h\) distinct integers have at least \(j(h-1)+1\) distinct values, by induction from \(|B+C|\ge |B|+|C|-1\) for sets of integers. The corresponding products are independent. For \(A^2>0\) Riemann–Roch also gives the lower bound \(j^2 A^2-2j+2\). Thus the group-vanishing shortcut for lifting \(L\) is unavailable on an isolated normal of this type. Equations (11)–(14) do not claim that a particular higher class is nonzero. The extensions \(e_j\) of the normal direction in §§3–4 and the Picard classes \(\ell_r(L)\) are different obstructions.

## 7. A projective countertest and the remaining geometric obligations

One attempted alternative was to propagate null *surfaces* by moving rational curves of \(S\). Every projective complex K3 contains infinitely many integral rational curves of unbounded degree, by Chen–Gounelas–Liedtke, Theorem 6.1. For the normalization \(f:\mathbf P^1\to C\subset S\), the germ \({\rm Hom}(\mathbf P^1,X)\) has dimension at least \(\chi(f^*T_X)=4\), by deformation theory for maps with fixed smooth source. Maps with the same image near \(f\) and the same degree are its three-dimensional reparametrizations because a map onto that curve factors through its normalization and has degree one by the ample degree. Thus a reduced curve of parameters through \(f\) chosen outside that orbit gives varying images. The swept integral surface \(R_C\) contains \(C\) and is different from \(S\), since \(S\) is not uniruled (it has a nonzero holomorphic two-form). Distinct \(C\)'s yield infinitely many distinct choices of \(R_C\), since \(R_C\cap S\) has only finitely many curve components for any fixed \(R_C\). Pullback to a smooth model of the ruled incidence over the parameter curve shows \(L^2[R_C]=0\) by the fiber-divisor Hodge-index argument from §5 on a surface. It permits positive degree transverse to the ruling.

This transverse degree actually occurs in a smooth projective example with all the numerical ambient hypotheses. Take \(X=S_0\times T_0\) for two Picard-rank-one projective K3 surfaces, \(L={\rm pr}_2^*H_{T_0}\) ample on the second factor, and \(S=S_0\times\{t\}\). Then \(K_X=\mathcal O_X\), \(q=0\), \(\rho=2\) by Künneth and \(H^1=0\), \(\nu(L)=2\), (1) holds, and \(S\) is null of square zero. For any integral rational \(C\subset S_0\) and curve \(B_0\subset T_0\) through \(t\), the genuine swept surface \(C\times B_0\) has \(\deg_{B_0}(L)>0\). Here \(S\) moves and the minimal metric is smooth. The example checks only the proposed inference from a family of null curves to nullity of its swept surface. Isolation of \(S\) with positive minimal mass remains open. In particular we have neither proved that the full null-surface incidence cluster through an isolated \(S\) is infinite nor discarded such clusters.

[Chen–Gounelas–Liedtke, *Curves on K3 surfaces*, arXiv:1907.01207v4, Theorem 6.1](https://arxiv.org/pdf/1907.01207v4)

The actual multiplier scheme detects part of this transverse alternative. Fix \(b>0\) with \(T_X(bH)\) globally generated. For any integral surface \(R\) containing an integral curve \(C\subset S\), let \(\lambda_R=\nu(T,R)\). Then
\[
       \lambda\,HC\ \le\ LHR+\lambda_R\bigl(HC+bH^2[R]\bigr).          \tag{15}
\]
In particular positive minimal mass propagates to every truly \(L\)-null surface meeting \(S\) in a curve. An uncharged \(R_C\) from the preceding construction must instead have \(LHR_C\ge\lambda\,HC\). The lower bound on each new charge depends on degrees and yields no uniform positive level for infinitely many surfaces.

For the proof choose a section of the same generated system \(J_m(mL+B)\) attaining its minimum ambient order \(n_m\) at the generic point of \(R\). Every such section vanishes along \(S\) to order at least \(k_m=v_1(J_m)\). Its principal part of order \(n_m-1\) vanishes on \(R\), since \(R\) is reduced, and its \(n_m\)-th principal part restricts to a nonzero section of \(\operatorname{Sym}^{n_m}\Omega_X^1\otimes(mL+B)|_R\), by the principal-parts exact sequence on the smooth ambient space. For \(n_m=0\) just take the section on \(R\). Contract with globally generating tensors from \(\operatorname{Sym}^{n_m}(T_X(bH))\), choosing a contraction nonzero on \(R\). In local coordinates the derivatives decrease vanishing order by at most \(n_m\). The resulting line-bundle section on \(R\), of class \(mL+B+n_m bH\), vanishes along \(C\) to order at least \(\max(0,k_m-n_m)\) in its ideal on a dense open of \(C\). Take a general integral hyperplane curve in \(R\) and normalize. The \(HC\) distinct intersection points with \(C\) each contribute at least this much vanishing on a branch, even if \(R\) is singular along \(C\). The section is nonzero on the general hyperplane. Its degree bounds \((k_m-n_m)HC\) above by \(mLHR+BHR+n_m bH^2[R]\). Divide by \(m\) and use \(n_m/m\to\lambda_R\), as in §2, to obtain (15).

**Application boundary.** Under failure of sections and (1), a positive divisorial component in any \(T\in\ell\) would force the prime into \(\ker(D\mapsto \ell^2HD)\), since the residual class is pseudoeffective and the functional is nonnegative there. As in §5 the prime would give a section, a contradiction. Thus the no-divisorial-part hypothesis needed in (7) is available in the failure regime. The distinct input that some surface for the *actual minimal metric* has \(\lambda>0\) is used only conditionally for the present K3. The previous candidate R8 §§1 and 3, with its determinant, Euler and multiplier-ideal hypotheses, treats existence and coverage by positive surfaces under failure. Their types remain to be determined.

R8 §3's local cluster implication still requires a **finite connected component of the graph of all isolated finite-orbit null surfaces**, meeting even at a point, that contains a positive minimal surface, and one fixed power of \(L\) trivial on *every* thickening of the entire reduced union. Its global alternative requires every such component finite with the stated formal-torsion or log-dual symmetric-jet top-vanishing alternative on its whole union. The positive center estimates above use the actual generic primary at \(S\). They do not give the joint restriction or top cohomology of all the other components, including their intersection schemes. Even though (4) identifies the Euler coefficient and (7) bounds the charge removed at \(S\), no inequality for \(c_2(X)\) on arbitrary residual cycles or upper bound on the total multiplier-scheme \(h^2\) has been proved.

A concrete next test in the nef-big branch is to calculate the intrinsic second lift's functions \(b\) at the zero scheme of an actual normal inclusion and apply (9). If they vanish modulo the reduced points, the third forced charge is available. A nonzero local principal part identifies exactly where a smooth positive normal hypersurface stops. The remaining Picard question there is the specific element of \(H^0(P,A^{-1}|_P)\) defined by the ambient \(d\log L\), subject to (12). In the square-zero branch \(P\) is empty, and the first remaining flag obstruction is the genuine \(e_2\in H^1(S,A^{-3})\). Unconditional motion for \(h\ge6\), including nonnef sublines, and the all-order Picard or full interacting-primary alternative remain open.

The arbitrary-dimensional absolute and relative A+B+C target remains open. Outstanding obligations include ordinary domains for the faithful actions on both actual effective cones and both general unmarked finiteness assertions. The non-\(\mathbf Q\)-factorial Cartier representation and the differences between Li's rational-hull and the actual-effective formulations remain separate.

As consistency checks, symbolic substitution verified the two choices of \(w\), their reparametrization and the factor \(2b^2/(fg)\) in (9). It also verified the block isotropy equation in §5. For \(1\le k_0\le12\), \(0\le C<k_0\) integral and \(1\le j\le14\), all 1,092 smallest integer recurrence choices satisfied \(2k_j\ge k_0-C\). The proofs of (7) and (9) do not require truncating the parameters to these examples.

**Inputs.** The original mission, definitions, formulation precision, repository instructions, research-line and runtime prompts, obstacle packet, dispatch, own journal and selected own rounds 007/008 were read. The fixed packet hash is 4154d955f2d9199181ab9b47af71d64bfbf1d8da17101a56a5587d0a28c6eb16. The predecessor hashes verified from their files are 85f1c3112b363ea31a9894a939c053993758a26d5f487b6d3a8962802a574c10 and 454ba26e0a51d9ac03a2807f62c264106d5e521e6c3aad1f8dbf3951bd4c3904. The latter was given as a frozen, unreviewed candidate. The dispatch hash is 3dec97c55cac1a4bda58eefd84174602589d946bf1b6a6e13a28ffa8d2a9e527. The journal before this round was 54f73ee37a2ad13bb422f31771ac37a8c0b90e6d4f576a1ff6e9eba8b52254a5. An initial search for the procedural files displayed unrelated filenames. No other line's proof body, full packet, registry solution or token was read. Main supplied a primary-source lead and a scoped divisor test for this line's new equality (4). Only Main publishes.

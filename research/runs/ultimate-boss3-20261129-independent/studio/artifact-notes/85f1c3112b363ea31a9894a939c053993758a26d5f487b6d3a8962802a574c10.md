# Round 007 · Rigid subvarieties and the middle cohomology of a nef fourfold class

This is the seventh actual research round on the Boss3 independent line. Parent status is **OPEN**. The new arguments are submitted for nonauthor review. The variety in the nonvanishing theorems below is smooth, projective and connected over $\mathbf C$. The canonical bundle is trivial and $q(X)=h^1(X,\mathcal O_X)=0$. All statements about sections refer to a positive multiple of the specified Cartier bundle. A rational Cartier class is treated by clearing denominators. The results do not require an a priori fibration, a smooth semipositive metric, or a higher-dimensional good minimal model.

## 1. Main geometric criterion

Let $n=\dim X\ge4$, let $L$ be a nef Cartier divisor of numerical dimension two, and fix a very ample divisor $H$. In particular $L^2H^{n-2}>0$ and all products containing $L^3$ vanish numerically. Define the rational supporting functional
$$
       u(B)=L^2H^{n-3}B\qquad(B\in N^1(X)_{\mathbf R}).
$$
It is nonnegative on the pseudoeffective cone, since products of nef classes have nonnegative degree on effective divisors. It vanishes on $L$ and is positive on $H$. The following hypothesis is phrased using **actual prime divisors**:
$$
  \tag{1} u(D)=0\ \text{for a prime divisor }D
       \quad\Longrightarrow\quad [D]\in\mathbf R_{>0}[L].
$$
It holds whenever $\rho(X)=2$, since the kernel is then the line spanned by $L$. More generally (1) permits a larger pseudoeffective face containing directions not represented by actual effective divisors. It also permits the absence of any such prime divisor. It does not posit a section of $L$.

**Theorem 1.** Suppose (1) holds and the polynomial $m\mapsto\chi(X,\mathcal O_X(mL))$ is not identically zero. If no positive multiple of $L$ has a section, the following hold.

1. Every closed positive $(1,1)$-current $T$ in $c_1(L)$ has a positive generic Lelong number on some irreducible codimension-two subvariety $Z$. No such $T$ has a divisorial component. Every codimension-two irreducible subvariety on which $T$ has positive generic Lelong number satisfies $L|_Z\equiv0$.
2. **Every** integral codimension-two $Z$ with $L|_Z\equiv0$ is an isolated point of the underlying reduced Hilbert scheme at $[Z]$. For a current with minimal singularities, the $Z$ in part 1 can be chosen with finite orbit under the full group of regular automorphisms fixing the numerical class $[L]$. This is a statement about actual motions of subvarieties and group elements. It does not assume that the Hilbert tangent space vanishes.
3. In particular $L$ has a section after taking a positive power if all the finite-orbit integral $L$-trivial codimension-two subvarieties admit a nonconstant reduced embedded deformation, including the case in which there are no such subvarieties. The existence of even one moving integral $L$-trivial codimension-two subvariety, with arbitrary orbit, is also sufficient, independently of the Euler characteristic.

The Euler hypothesis holds for any smooth strict Calabi–Yau variety of even dimension since $\chi(\mathcal O_X)=2$. It holds for any fourfold under the stated $K_X,q(X)$ hypotheses. A form valid in any Picard number is the following disjunction. If the Euler hypothesis holds and $L$ has no section in any positive degree, there is either a prime divisor $D$ with $L^2H^{n-3}D=0$ and $[D]\notin\mathbf R_{>0}[L]$, or the rigid, finite-orbit, totally $L$-trivial subvariety in Theorem 1. The first possibility means $\nu(L|_D)\le1$. It is not silently discarded in higher rank.

### 1.1. From numerical to linear effectivity

If a rational numerical class lies in the actual real cone of finite combinations of effective Cartier divisors, keep one finite support and solve its finite rational linear system for the nonnegative coefficients. Removing the zero coefficients leaves a real solution strictly positive on its support. Rational solutions are dense in that rational affine solution space. Clearing denominators gives $aL\equiv D$ with $D$ effective integral. The group $\operatorname{Pic}^{\tau}(X)/\operatorname{Pic}^0(X)$ is finite by the Néron–Severi theorem, and $\operatorname{Pic}^0(X)=0$. Thus some $b>0$ gives $abL\sim bD$. Conversely a section supplies an effective representative. In particular a nonzero prime divisor proportional numerically to $L$ pays the section claim: the proportionality constant is positive rational by intersection with $H^{n-1}$. This is the only numerical-to-linear conversion in the proof. Irregular factors or arbitrary real classes do not enjoy this conversion.

### 1.2. Twisted tensors and the actual divisor face

We give the determinant argument explicitly. Its useful generality is that, for any nef $L\not\equiv0$, any supporting functional $u$ nonnegative on the pseudoeffective cone with $u(L)=0$ and satisfying (1) works in this step. An extremal pseudoeffective ray $\mathbf R_{\ge0}[L]$ also suffices even without choosing a functional.

Let $E=(\Omega_X^1)^{\otimes p}$ and suppose $H^0(X,E\otimes mL)\ne0$ for infinitely many positive $m$. For $p=0$ this is already the conclusion. Fix one nonzero section for each of these $m$ and use a rational trivialization of $L$ at the generic point. Their generic vectors span a fixed $r$-dimensional subspace of $E_{\mathbf C(X)}$. Let $G\subset E$ be its saturation and $M=(\bigwedge^rG)^{**}$ its determinant. Choose $r$ of the sections as a generic basis. Each remaining generic vector can replace at least one basis vector. Some fixed slot works for infinitely many $m$. Wedging with the other $r-1$ fixed sections gives a nonzero section of $M\otimes (m+a)L$ for each of those $m$, where $a$ is fixed. Indeed the sections lie in $G$ after twisting, since $E/G$ is torsion-free. The wedge is regular as a section of the determinant line bundle. Write $N_m\ge0$ for its zero divisor.

The quotient $E/G$, if nonzero, has pseudoeffective determinant by Campana–Păun, Theorem 1.3 with zero boundary. Since $\det E$ is a power of $K_X$, the line bundle $-M$ is pseudoeffective. For the zero quotient, $M=\det E$ already has trivial first Chern class. Thus
$$
     (m+a)[L]=[N_m]+[-M],\qquad N_m\ge0,\quad -M\text{ pseudoeffective}.
     \tag{2}
$$
At most one of these $N_m$ can be the zero divisor, since two would force a nonzero multiple of $L$ numerically trivial. In (2) both terms have $u=0$. Every prime component of a nonzero $N_m$ then lies on the ray of $L$ by (1). If extremality of the pseudoeffective ray is assumed instead, extremality gives the same conclusion directly. Section 1.1 produces a section of a positive multiple of $L$. The determinant passage is the mechanism of Lazić–Peternell, Lemma 4.1 and Proposition 4.2. The passage from (2) to a section here uses the actual rational divisor ray and $q=0$. No lower-dimensional minimal model assumption occurs.

Consequently, under failure of nonvanishing, for each fixed $p$ the groups $H^0(X,(\Omega_X^1)^{\otimes p}\otimes mL)$ vanish for all sufficiently large $m$. Exterior powers embed in the tensor powers in characteristic zero. Taking the maximum of the finitely many bounds for $0\le p\le n$ handles every exterior degree simultaneously. [Campana–Păun, Publ. Math. IHÉS 129 (2019), Theorem 1.3](https://pmihes.centre-mersenne.org/item/10.1007/s10240-019-00105-w.pdf) · [Lazić–Peternell, Épijournal Géom. Algébrique 2 (2018), §§4 and 8](https://epiga.episciences.org/4276/pdf)

### 1.3. The multiplier ideals stay in the cohomology

Nefness supplies *some* positive current, because the class is pseudoeffective. For example take weak limits of Kähler representatives of $c_1(L)+\varepsilon[H]$ with bounded mass. The $\partial\bar\partial$-lemma identifies a current in $c_1(L)$ with the curvature of a singular Hermitian metric up to the normalization of curvature. We make no assumption on its Lelong numbers or the type of its singularities.

Under failure of nonvanishing let $T_m$ be **any** closed positive current in $m c_1(L)$, write $I_m=\mathcal I(T_m)$, and let $V_m$ be the full scheme it defines. The hard Lefschetz theorem with multiplier ideals of Demailly–Peternell–Schneider gives, for $m$ sufficiently large, surjections
$$
 H^0(X,\Omega_X^{n-i}\otimes mL\otimes I_m)
   \longrightarrow H^i(X,K_X\otimes mL\otimes I_m).
$$
The source is zero by §1.2 and the inclusion $I_m\subset\mathcal O_X$. Triviality of $K_X$ and the long exact sequence now give, for every $0\le i\le n$,
$$
   H^i(X,mL\otimes I_m)=0,\qquad
   H^i(X,mL)\ \simeq\ H^i(V_m,mL|_{V_m}).
   \tag{3}
$$
The bound on $m$ is independent of $T_m$. Thus an Euler characteristic can force a twisted form directly when $I_m=\mathcal O_X$; in general (3) hands the cohomology to the entire multiplier subscheme. Its nilpotent structure remains in the equation. If a positive current $T$ in $c_1(L)$ had all Lelong numbers zero, Skoda integrability would give $\mathcal I(mT)=\mathcal O_X$ for every $m$. Then (3) would make $\chi(X,mL)$ vanish for every large $m$, contradicting the nonzero polynomial. This proves that every such $T$ has positive Lelong number somewhere under failure. This is a deduction by contradiction, not a regularity assertion about a nef metric. [Demailly–Peternell–Schneider, Internat. J. Math. 12 (2001), Theorem 0.1](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/dps5.pdf) · [Höring–Lazić–Lehn, §2.E, Skoda bounds](https://arxiv.org/abs/2508.14634)

### 1.4. The subvariety forced by a positive Lelong number

If $T$ has a positive Lelong coefficient on a prime $D$, its Siu decomposition gives a positive residual current in the class $[L]-\lambda[D]$, where $\lambda>0$. Pairing with $L^2H^{n-3}$ by limits of ample classes gives $0\ge\lambda u(D)\ge0$. From (1) and §1.1 we get a section. Under failure there are no such divisors.

Choose a component of greatest dimension among the positive Lelong upper-level sets of $T$, and write $j$ for its codimension. Siu's theorem makes these level sets analytic, hence algebraic here, and $j\ge2$. Demailly’s self-intersection theorem 1.7 gives a positive $(j,j)$-current in the class $c_1(L)^j$ dominating $\lambda^j[Z]$, where $\lambda=\nu(T,Z)>0$. Indeed the first $j$ codimension thresholds in that theorem are zero for a component of greatest dimension. Its tangent-bundle curvature bound follows upon choosing a sufficiently large multiple of a fixed Kähler form on the compact projective manifold. Testing against $H^{n-j}$ rules out $j>2$ since $L^jH^{n-j}=0$. For *any* codimension-two component with positive generic Lelong number the same current inequality applies, as there are no divisorial components. Pair it with $L H^{n-3}$, using Kähler approximations for $L$, to obtain
$$
  0=L^3H^{n-3}\ \ge\ \lambda^2\,L H^{n-3}[Z]\ \ge\ 0.
  \tag{4}
$$
The restriction of a nef divisor to an integral projective $Z$ has numerical class zero if its intersection with $H^{\dim Z-1}|_Z$ is zero. For every given integral curve $C\subset Z$, take $\dim Z-1$ general sufficiently high hyperplanes constrained to contain $C$. They meet properly on $Z$, with $C$ an effective component of the resulting one-cycle. Nefness and degree zero force $L\cdot C=0$. Equivalently one can apply the Hodge index theorem on a resolution after approximating a pullback of $H$. This proves the numerical assertion even for singular $Z$. [Demailly, J. Algebraic Geom. 1 (1992), Theorem 1.7](https://www-fourier.ujf-grenoble.fr/~demailly/manuscripts/regularization.pdf)

Take $T$ with minimal singularities in $c_1(L)$, obtained by the usual envelope of normalized positive potentials. Pullback by an automorphism preserving $[L]$ again gives a current with minimal singularities in the same real Chern class. Their local weights differ by bounded functions, so they have the same Lelong upper-level sets and the same multiplier ideals. Here preservation of the numerical class preserves the real Chern class on a smooth projective variety. Each fixed positive level has only finitely many irreducible components. Consequently every codimension-two component of such a level has finite orbit under the class stabilizer. [Höring–Lazić–Lehn, §§2.E–G and 8, including the comparison with Demailly’s original theorem](https://arxiv.org/abs/2508.14634)

### 1.5. A one-parameter deformation gives an effective divisor

Suppose an integral codimension-two subvariety $Z$, with $L|_Z\equiv0$, is on a positive-dimensional irreducible component of the **reduced** Hilbert scheme. Choose an integral projective curve in that component through $[Z]$ on which the Hilbert point varies, and normalize the curve. Geometric integrality of fibers is open near $[Z]$. In the resulting flat projective family the degrees $L H^{n-3}[Z_t]$ are constant, for instance by constancy of the mixed Hilbert polynomial. By nefness and the curve test after (4), $L|_{Z_t}\equiv0$ on every integral general member. Taking the unique component dominating the parameter curve and the closure of its image in $X$ gives an integral divisor $D$. In fact the total space has dimension $n-1$, and an image of dimension $n-2$ would be a single integral $Z_t$ containing every general member of the same dimension. That would make the Hilbert map constant. Using only a curve of parameters is important even when the full Hilbert component covers $X$.

Take a smooth projective resolution $U$ of the dominating component, let $p:U\to B$ denote the map to the smooth parameter curve, and let $e:U\to D\subset X$ be evaluation. It is generically finite onto $D$. A general fiber class $F=p^*[\mathrm{point}]$ is nef and nonzero, $F^2=0$, and $N=e^*L$ is nef. Its restriction to a general fiber is numerically trivial. For any ample $A$ on $U$ the Hodge index form for $A^{n-3}$ therefore satisfies
$$
        (F,F)=0,\qquad (N,F)=0,\qquad (N,N)\ge0 .
$$
The orthogonal complement of a nonzero isotropic vector in a space of signature $(1,\rho(U)-1)$ is negative semidefinite with radical that vector. Hence $N\equiv cF$, and $N^2$ is numerically zero. Projection gives
$$
  [\mathbf C(U):\mathbf C(D)]\,L^2H^{n-3}D
       = N^2e^*H^{n-3}=0.
$$
Thus $D$ itself proves the existence of a section by (1) and §1.1. This proof does not use a nef reduction or an effectivity theorem on its base. An isolated nonreduced Hilbert point may have nonzero tangent vectors. The argument requires a reduced curve, as stated in Theorem 1.

A useful fourfold test concerns smooth surfaces and is independent of the analytic construction. If $S\subset X$ is a smooth $L$-trivial surface with normal bundle $N$, adjunction gives $\det N=K_S$, and the self-intersection formula gives $\deg c_2(N)=[S]^2$. Rank two, Serre duality, and surface Riemann–Roch give
$$
   h^2(S,N)=h^0(S,N),\qquad
   \chi(S,N)=2\chi(\mathcal O_S)-[S]^2 .
$$
The local dimension of the Hilbert scheme at an lci subscheme is at least $h^0(N)-h^1(N)$, by embedded obstruction theory. Consequently the strict inequality
$$
       h^0(S,N)<2\chi(\mathcal O_S)-[S]^2
       \tag{5}
$$
is enough to obtain a section of $L$ under (1). In particular it pays a single smooth $L$-trivial K3 with $[S]^2=0$ and $h^0(N)\le3$. The same conclusion holds if such a K3 has slope-semistable normal bundle for some ample polarization. To see the last assertion, a hypothetical $h^0(N)\ge4$ cannot give two generically independent sections: their wedge would trivialize $\det N=\mathcal O_S$ and then trivialize $N$, which has only two independent sections in that case. Thus all sections lie in a saturated rank-one subsheaf $A\subset N$, a line bundle with $h^0(A)\ge4$ and strictly positive ample degree. This contradicts semistability of $N$ of slope zero. Without semistability, any isolated such K3 must have the displayed $A$ and $N/A=\mathcal I_W\otimes A^{-1}$ with $\mathrm{length}(W)=A^2$. None of these deformation tests equates a nonzero first-order motion with a reduced family. [Hartshorne, *Deformation Theory*, Theorem 1.1(b)–(d)](https://doi.org/10.1007/978-1-4419-1596-2)

For instance $[S]^2=0$ is forced if the whole numerical codimension-two space of the fourfold is spanned by $L^2,LH,H^2$. Put $a=L^2H^2>0,\ b=LH^3,\ c=H^4$. The intersection matrix in that basis has rows $(0,0,a),(0,a,b),(a,b,c)$ and determinant $-a^3$. The two equations $L^2[S]=LH[S]=0$ imply $[S]\in\mathbf R_{>0}[L^2]$, hence $[S]^2=0$. Generation of this numerical space is an additional hypothesis; Picard number two alone does not imply it.

## 2. A fourfold criterion allowing rigid surfaces and all their thickenings

Suppose $n=4$. For $\nu(L)=2$, Hirzebruch–Riemann–Roch gives
$$
 \chi(X,mL)=\chi(\mathcal O_X)+\frac{m^2}{24}\, c_2(X)L^2,\qquad
 \chi(\mathcal O_X)=2+h^2(X,\mathcal O_X).
 \tag{6}
$$
Miyaoka’s second Chern class inequality gives $c_2(X)L^2\ge0$. The full formula and inequality in this setting are also Liu–Matsumura, Lemma 2.7. Since $H^0(X,-mL)=0$ for $m>0$ by ample degree, $h^4(X,mL)=0$. If all positive multiples of $L$ have no sections, then
$$
 h^2(X,mL)=\chi(X,mL)+h^1(X,mL)+h^3(X,mL)\ge\chi(X,mL)\ge2.
$$
In fact $h^3=0$ for $m\ge1$. Cut with two general smooth very ample divisors. The first restriction sequence and Kodaira vanishing identify $H^3(X,mL)$ with $H^2(A,K_A+mL)$; the second identifies this with $H^1(A\cap B,K_{A\cap B}+mL)$, which vanishes by Kawamata–Viehweg since $L$ is nef and big on the surface $A\cap B$. The analogous computation of $H^2(X,mL)$ ends in a degree-zero cohomology quotient on the surface, for which this vanishing argument gives no conclusion. [Liu–Matsumura, Math. Ann. 387 (2023), Lemma 2.7 and §4](https://arxiv.org/pdf/2105.07259)

Let $T$ have minimal singularities and set $V_m=V(\mathcal I(mT))$. Under failure and (1), each $V_m$ has dimension at most two, since by Skoda its support lies in $E_{1/m}(T)$ and there is no divisorial Lelong component. Equations (3) and (6) give for every sufficiently large $m$
$$
  h^2(V_m,mL|_{V_m})\ \ge\
      2+h^2(\mathcal O_X)+\frac{m^2}{24}c_2(X)L^2 .
  \tag{7}
$$
In particular it has a surface component. Every two-dimensional component of $V_m$ has positive generic Lelong number, hence $L$-trivial restriction by (4). The invariance of the multiplier ideal gives a finite orbit for each such component. All are isolated in the reduced Hilbert scheme by §1.5. The support and its multiplicities may change with $m$.

**Theorem 2.** Under (1), $\dim X=4$, $\nu(L)=2$, suppose that every integral $L$-trivial surface which is isolated in the reduced Hilbert scheme and has finite orbit under $\operatorname{Aut}(X)_{[L]}$ has the following properties:

* It is smooth, its normal bundle admits a generically injective sheaf map into some $\mathcal O_S^{\oplus r}$, and $K_S\cdot A<0$ for some ample divisor $A$ on $S$.
* Each pair of distinct such surfaces has intersection of dimension at most zero.

Then a positive multiple of $L$ has a section. More generally the first condition may be replaced, for each such smooth $S$, by
$$
      H^0(S,\operatorname{Sym}^j N_{S/X}\otimes K_S\otimes(-mL)|_S)=0
      \quad\text{for every }j\ge0,\ m\ge1 .
      \tag{8}
$$
The geometric normal-bundle and canonical-degree conditions imply (8): symmetric powers map generically injectively into a trivial bundle and hence inject as sheaves since the source is torsion-free. The twist $K_S-mL|_S$ has negative ample degree. The hypotheses in (8) concern normal jets on lower-dimensional varieties; they do not assert any section of $L$ on $X$.

**Proof.** Suppose every positive multiple is sectionless. Apply (7) to one sufficiently large $m$ and keep the entire scheme $V=V_m$. For a smooth top-dimensional component $S$, write $S_k=V(\mathcal I_S^k)$. The successive quotients in its ideal filtration are $\operatorname{Sym}^j N_{S/X}^*$ for $0\le j<k$. By Serre duality and (8), every such quotient tensored with $mL|_S$ has $H^2=0$, so $H^2(S_k,mL)=0$ for every $k$. A closed subscheme with support $S$ is contained in some $S_k$, by noetherianity and quasi-compactness. Its $H^2$ is a quotient of $H^2(S_k,mL)$, since the kernel of the sheaf quotient is supported in dimension at most two.

For the possible unions and embedded components, take a primary decomposition (for example in homogeneous coordinates and then sheafify). Discard all primary factors whose supports have dimension at most one, obtaining a subscheme $V'\subset V$. The kernel of $\mathcal O_V\to\mathcal O_{V'}$ has dimension at most one, so this change preserves $H^2$. Write $V'$ as the union of the surface-primary thickenings $W_i$ with distinct supports $S_i$. The natural injection $\mathcal O_{V'}\hookrightarrow\bigoplus_i\mathcal O_{W_i}$ has cokernel supported on pairwise intersections. Their dimension bound makes the cokernel zero-dimensional, so its $H^1$ and $H^2$ vanish after twisting. We get $H^2(V,mL)=\bigoplus_i H^2(W_i,mL)=0$, in contradiction to (7). No bound on $k$ or on the number of components as $m$ varies is used. $\square$

**Corollary 2.1 (curve intersections).** The second bullet in Theorem 2 can be weakened as follows. Within each of the surfaces under consideration, the distinct curve components of its intersections with the other such surfaces are mutually disjoint. Isolated intersection points are allowed. Each curve component $C$ is smooth and satisfies one of the following two geometric conditions:

* $C\simeq\mathbf P^1$ and $N^*_{C/X}$ is nef.
* $C$ is elliptic and $N^*_{C/X}$ has a filtration by line bundles $P_1,P_2,P_3$ of degree zero (that is, these are its successive quotients). The image of $Q=L|_C$ has infinite order in $\operatorname{Pic}^0(C)/\langle P_1,P_2,P_3\rangle$.

If the total list of elliptic curves satisfying the intersection requirements is finite, the infinite-order condition can be weakened to $Q\notin\langle P_1,P_2,P_3\rangle$ for each of them.

Indeed, for a rational $C$, $mL|_C$ is trivial and every $\operatorname{Sym}^jN^*_{C/X}$ is a sum of nonnegative-degree line bundles by the splitting theorem on $\mathbf P^1$. Every layer has $H^1=0$. For an elliptic $C$ the symmetric power has a filtration with degree-zero factors $P_1^{a_1}P_2^{a_2}P_3^{a_3}$, $\sum a_i=j$. Twisting by $Q^m$ leaves all factors nontrivial, hence acyclic on the elliptic curve. For a finite list, choose arbitrarily large $m\equiv1$ modulo all finite orders, greater than one, of the images of the $Q$'s in their respective quotient groups. The infinite-order images require no congruence. The resulting $m$'s still satisfy (7).

For each allowed $m$, induction on the ideal filtration gives $H^1(V(\mathcal I_C^k),mL)=0$ for all $k$. Any scheme supported on $C$ is a quotient at the sheaf level of such a neighborhood, and $H^2$ of the kernel is zero by dimension. Thus its $H^1$ vanishes at every order. Add the surface-primary thickenings $W_i$ of Theorem 2 one at a time by the scheme-theoretic union exact sequence. The intersection of $W_i$ with the preceding union is supported on the stated disjoint curves and a finite set. Splitting the disjoint supports, its $H^1$ vanishes by the preceding argument, with the zero-dimensional pieces automatic. The sequence for the union now preserves vanishing of $H^2$. This proof allows an arbitrary number of surfaces at a common allowed curve. It uses the coupling of the two-dimensional components through the full one-dimensional scheme, including its nilpotents.

## 3. A strict Calabi–Yau countertest with an elliptic intersection

We construct a fourfold for which the two components of a special fiber both pass (8), every individual infinitesimal thickening has zero $H^2$, and the full (even reduced) fiber has nonzero $H^2$. A natural singular metric has multiplier schemes on the union whose $H^2$ grows quadratically. This tests both the pairwise-intersection premise and the need for the scheme structure in (3).

In $P=\mathbf P^3_x\times\mathbf P^2_s$, fix $b\in\mathbf P^2$, a plane $\ell=0$ in $\mathbf P^3$ and a smooth cubic $g=0$ transverse to that plane. Their intersection $C$ is a smooth plane cubic. Take a general bidegree $(4,3)$ equation with restriction $\ell g$ at $b$, using a local trivialization. Its two first derivatives along independent base directions at $b$ can be chosen as arbitrary quartics $q,r$. Choose their restrictions to $C$ linearly independent with no common zero. This is a nonempty open condition, by the basepoint-free quartic system on the smooth curve. Let $X$ be the hypersurface and $f:X\to\mathbf P^2$ the projection.

Outside the distinguished fiber the linear system spanned by the fixed equation and all sections vanishing at $b$ is basepoint free, so Bertini applies. On the distinguished fiber smoothness follows off $C$ from the transverse product equation in the $\mathbf P^3$ coordinates, and on $C$ from the base derivatives. The general equation has no identically zero fiber: for fixed $s\ne b$ this imposes $35$ independent linear conditions, while $s$ varies in dimension two. All fibers are quartic hypersurfaces, and $f$ is flat, e.g. by the relative effective Cartier criterion. Adjunction gives $K_X=\mathcal O_X$. The anticanonical hypersurface sequence and the cohomology of $P$ give $h^i(X,\mathcal O_X)=0$ for $0<i<4$. The Lefschetz hyperplane theorem for the smooth ample divisor gives $\pi_1(X)=0$ and $\operatorname{Pic}(X)\simeq\mathbb Z^2$. In particular it is a strict Calabi–Yau fourfold of Picard number two.

Put $L=f^*\mathcal O_{\mathbf P^2}(1)$. It is nef of numerical dimension two. Write $F=f^{-1}(b)=S\cup U$, where $S\simeq\mathbf P^2$ and $U$ is the smooth cubic surface. Both are $L$-trivial. For $S$ the normal sequence has the presentation
$$
  0\longrightarrow N_{S/X}\longrightarrow
  \mathcal O_S(1)\oplus\mathcal O_S^2
   \ \xrightarrow{(g,q,r)}\ \mathcal O_S(4)\longrightarrow0 .
  \tag{9}
$$
For $U$ replace $\mathcal O_S(1),g$ by $\mathcal O_U(3),\ell$ and restrict $q,r$ to $U$. The hypotheses on $C$ make both maps surjective everywhere. Projection onto the two trivial summands injects each kernel as a sheaf, since multiplication by the nonzero section $g$ or $\ell$ in the first summand is injective. A global kernel section would give constants $a,b'$ with $aq+b'r$ vanishing on $C$. Independence forces both constants to vanish, and then also the first summand vanishes. Consequently both Hilbert tangent spaces are zero. Both normal bundles embed in trivial bundles as required by Theorem 2, and both canonical bundles are antiample. Every individual thickening supported on either surface has zero $H^2$ after any twist $mL$, by its proof.

In contrast, the exact sequence
$$
     0\longrightarrow\mathcal O_F\longrightarrow
       \mathcal O_S\oplus\mathcal O_U\longrightarrow\mathcal O_C
       \longrightarrow0
$$
gives $H^1(F,\mathcal O_F)=0$ and $H^2(F,\mathcal O_F)\simeq H^1(C,\mathcal O_C)\simeq\mathbf C$. In particular a test on each rigid surface separately cannot discard their union.

There is a metric realizing this scheme-theoretic discrepancy at arbitrarily high order. Pull back the metric on $\mathcal O_{\mathbf P^2}(1)$ determined by two independent linear forms cutting out $b$. Its local weight is one half the logarithm of the sum of their squared absolute values, up to a smooth choice of frame, so its curvature $T$ is positive. Locally the weight on $X$ corresponds to the ideal $\mathcal I_F$. Off $C$ along $F$ this ideal is a smooth codimension-two complete intersection with coordinate generators. At a point of $C$, take $x=\ell,\ y=g,\ z$ as coordinates on the $\mathbf P^3$ factor, and $u,v$ as base coordinates. The equation has the form $xy+uA+vB=0$, with $A$ or $B$ a unit near the point. If $A$ is a unit eliminate $u$; then in the regular coordinates $x,y,z,v$ of $X$, the ideal $(u,v)$ equals $(v,xy)$. The other case interchanges the base coordinates.

For $m\ge1$, Howald’s monomial multiplier formula gives
$$
                \mathcal I(mT)=\mathcal I_F^{m-1}.
                \tag{10}
$$
Indeed the Newton polyhedron of $(v,xy)$, with exponent coordinates $(a,b',c)$ on $(x,y,v)$, has the two non-coordinate bounds $a+c\ge1,\ b'+c\ge1$. The exponent plus $(1,1,1)$ lies in the interior of the $m$-dilate precisely when $c+\min(a,b')\ge m-1$, the condition for $(v,xy)^{m-1}$. The spare variable $z$ imposes no condition. The smooth-point calculation for a two-coordinate ideal gives the same exponent, and away from $F$ both sides are trivial. This calculation is for a specified singular metric; $L$ also has a smooth semipositive pullback metric. [Howald, Trans. Amer. Math. Soc. 353 (2001), Main Theorem](https://arxiv.org/pdf/math/0003232)

The scheme $F$ is cut out by the two regular base parameters, by flatness, with trivial conormal bundle of rank two. For $F_k=V(\mathcal I_F^k)$ the successive ideal quotients are $\mathcal O_F^{\oplus(j+1)}$, $0\le j<k$. On $F_k$ the twist $mL$ is trivial since the image lies in the Artinian neighborhood of $b$. The long exact sequences give $H^1(F_k,\mathcal O_{F_k})=0$ by induction (the $H^1$ of each layer is zero), and thereafter
$$
   h^2(F_k,mL)=\sum_{j=0}^{k-1}(j+1)=\frac{k(k+1)}2 .
$$
Together with (10) this is $m(m-1)/2$ for $k=m-1$; the value for the empty scheme at $m=1$ is zero. Thus a fixed reduced union with $h^2=1$ supports multiplier thickenings with a quadratic top-cohomology term.

Finally, for $m\ge3$ the hypersurface sequence on $P$ runs from $\mathcal O_P(-4,m-3)$ to $\mathcal O_P(0,m)$. Künneth gives
$$
  h^0(X,mL)=\binom{m+2}{2},\quad h^2(X,mL)=\binom{m-1}{2},\quad
  h^1=h^3=h^4=0,\qquad \chi(X,mL)=m^2+2.
  \tag{11}
$$
In particular $c_2(X)L^2=24$. The actual sections are base polynomials, and the ample hyperplanes of the base sweep divisors from genuine families of $L$-trivial surfaces. Equations (10)–(11) do not assert the isomorphism (3) for this example: (3) was proved under failure of sections, and here both cohomology dimensions can be computed separately. Strict positivity of $c_2L^2$, smoothness, simple connectivity and Picard number two still allow $h^2(X,mL)$ of order $m^2$.

For $m=1$ the metric in (10) has the unit multiplier ideal, and for $m=2$ its multiplier scheme is exactly the reduced $F$, with $h^2=1$. In this example the pullback Fubini–Study curvature of $L$ is smooth and semipositive, so its singularity type is minimal and all of its multiplier ideals are trivial. The positive metric in (10) is genuinely more singular. It disproves componentwise vanishing for multiplier ideals of arbitrary positive metrics under the indicated surface tests. It leaves open a stronger statement using minimality. The elliptic curve in this example has $L|_C=\mathcal O_C$ and its normal bundle is
$$
 N_{C/X}\simeq\mathcal O_C(1)\oplus\mathcal O_C(3)\oplus\mathcal O_C(-4).
$$
Indeed the normal sequence for $C\subset P$ maps the four summands $\mathcal O_C(1)\oplus\mathcal O_C(3)\oplus\mathcal O_C^2$ to $\mathcal O_C(4)$ by $(0,0,q,r)$, and the kernel of the surjective last two summands has determinant $\mathcal O_C(-4)$. This illustrates a specific intersection configuration outside Corollary 2.1. Separately, nefness by itself cannot justify the choice of a zero-Lelong current: for the nonsplit extension of $\mathcal O$ by $\mathcal O$ on an elliptic curve, the tautological bundle of its projectivization is nef and its class carries only the current of integration on its distinguished section. This ruled-surface example has different canonical bundle and irregularity from our fourfolds. [Demailly, *On the cohomology of pseudoeffective line bundles*, Remarks 2.2.4 and 3.3.5, citing the construction with Peternell and Schneider](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/psef_cohom_plain.pdf)

## 4. What persists in numerical dimension $n-2$

Let $n\ge4$, $1\le d=\nu(L)<n$, and put $u_d(B)=L^dH^{n-d-1}B$. Impose (1) with $u_d$ in place of $u$, still automatic for $\rho(X)=2$, and the nonzero Euler polynomial condition. If all positive multiples are sectionless, §§1.2–1.4 apply with this functional. For a minimal current choose a greatest-dimensional positive Lelong component $Z$; it has finite orbit. If $j=\operatorname{codim}_X Z$, then
$$
             2\le j\le d,\qquad \nu(L|_Z)\le d-j.
             \tag{12}
$$
The upper bound $j\le d$ follows by testing the positive current in $L^j$ against $H^{n-j}$. The current dominates $\lambda^j[Z]$, so testing instead against $L^{d-j+1}H^{n-d-1}$ makes the left side $L^{d+1}H^{n-d-1}=0$. This gives (12) by the usual intersection definition of numerical dimension on $Z$. For $d=n-2$, $Z$ has dimension at least two and $\nu(L|_Z)\le\dim Z-2$. For $d=2$ this recovers the totally $L$-trivial codimension-two locus. In higher numerical dimension the restriction need not have degree zero on all curves.

There is also a deformation test in (12). If a codimension-$j$ candidate moves along a reduced curve in the Hilbert scheme, the swept integral variety $Y$ has codimension $j-1$, and
$$
                   \nu(L|_Y)\le d-j+1 .
                   \tag{13}
$$
Constancy of intersection degrees extends the bound on $\nu(L|_{Z_t})$ to the integral general members. The universal family over the curve maps generically finitely to $Y$; on a smooth resolution its general fiber maps birationally to a general member. We justify the numerical inequality used here. If $p:U\to B$ is a morphism from a smooth projective $k$-fold to a smooth curve with smooth integral general fiber $F$, and $N$ is nef, then $\nu_U(N)\le1+\nu_F(N|_F)$. Fix a very ample divisor $A$ and put $D=K_U+tA$ for a sufficiently large fixed $t$. Kodaira vanishing and Riemann–Roch show that $h^0(U,mN+D)$ grows with degree exactly $\nu_U(N)$: the coefficient of $m^{\nu_U(N)}$ as a polynomial in $t$ has positive leading term proportional to $N^{\nu_U(N)}A^{k-\nu_U(N)}$, and higher powers vanish. Here nef numerical dimension also means the maximum nonzero cohomological power, as follows by positivity and the mass against an ample class. On every smooth general $F$, adjunction, Kodaira vanishing and Riemann–Roch likewise give $h^0(F,mN+D)=O(m^{\nu_F(N|_F)})$, with the same polynomial throughout a smooth open set. Choose $M=O(m+1)$ distinct such fibers with $M\,F A^{k-1}>(mN+D)A^{k-1}$. No nonzero section can vanish on their union, so restriction embeds the global space into the direct sum over them. Comparing degrees proves the inequality. Nef numerical dimension is unchanged under a generically finite pullback to a smooth model: if $g$ is such a map and $H_Y$ is ample, $g^*H_Y$ is big and nef; $N^a(g^*H_Y)^{k-a}$ detects the same positive powers of a nef $N$ as any ample divisor upstairs. Indeed write the big class numerically as $\epsilon A+E$ with $A$ ample and $E$ effective and telescope the difference of powers against $N^a$. The converse follows from ample domination, and the projection formula then proves the assertion. This proves (13).

If such an iteration yields a divisor, (13) gives $u_d(D)=0$ and pays the original section. Otherwise failure forces at least one Hilbert-isolated integral subvariety of codimension between two and $d$ with the corresponding bound in (12), by repeatedly choosing a reduced one-parameter deformation whenever one exists. The starting maximal Lelong component has finite orbit. An arbitrarily chosen deformation pencil need not have finite orbit, so no finite-orbit assertion about the last member of the iteration is made for $d>2$.

### An absolute example in every dimension $n\ge4$

For every $d=n-2\ge2$, a smooth anticanonical hypersurface
$$
                  X_d\subset\mathbf P^3\times\mathbf P^d
                  \quad\text{of bidegree }(4,d+1)
$$
has a rational nef class $L$ of numerical dimension $n-2$, the pullback of the hyperplane from $\mathbf P^d$. Let $B$ be the hyperplane from $\mathbf P^3$. The same adjunction, Lefschetz and hypersurface arguments give strict Calabi–Yau, Picard group freely generated by $B,L$, and for $m\ge d+1$
$$
       h^0(X_d,mL)=\binom{m+d}{d},\qquad
       h^2(X_d,mL)=\binom{m-1}{d},\qquad
       h^i(X_d,mL)=0\quad(i\ne0,2).
       \tag{14}
$$
The boundary contribution $h^2$ has the same leading term $m^{n-2}/(n-2)!$ as the actual sections in every dimension. The exact sequence uses $\mathcal O(-4,m-d-1)$ on the product; its sole cohomology comes from $H^3(\mathbf P^3,\mathcal O(-4))$ in this range. No condition on all special fibers is needed.

For this family only, the actual cone and both unmarked finiteness assertions can be checked separately. Both $B,L$ are generated, the two projections have connected fibers (push down the hypersurface sequence and use $H^1(\mathbf P^k,\mathcal O(-k-1))=0$ for $k=3,d$), and their images are the full factors. If $D=xB+yL$ is effective, nonnegative intersections with products of generated divisor classes give
$$
           D\,B L^d=4x,\qquad D\,B^3 L^{d-2}=(d+1)y .
$$
Thus actual effective, nef, and closed movable cones all equal the closed quadrant. Its interior consists of ample divisors. A pseudo-automorphism preserves the quadrant and its interior, and hence is regular: the strict transform of a very ample class is ample, and the section rings on the normal varieties agree by codimension-one extension. The two primitive axes can only be fixed or exchanged. Their numerical dimensions are $3$ and $d$, so for $d\ne3$ the faithful groups are trivial. For $d=3$ the faithful group is a subgroup of the two-element permutation group; take the full quadrant when it is trivial and the chamber $x\ge y\ge0$ when the exchange occurs. These are ordinary domains with trivial numerical stabilizer.

Any projective normal small modification $X_d\dashrightarrow Y'$ with a $\mathbf Q$-factorial source and target is an isomorphism: transform a very ample divisor of $Y'$ to $X_d$. Its section ring agrees, hence it is big and belongs to the interior of the quadrant, so it is ample. Taking Proj recovers the isomorphism. For the possibly divisorial *weak* minimal models in Li’s convention, Lemma 2.1 lifts a given one to a $\mathbf Q$-factorial small modification of $X_d$ with a morphism to that weak model. It therefore suffices to list birational contraction targets of $X_d$. In fact all connected projective contractions from $X_d$ have as targets $X_d,\mathbf P^3,\mathbf P^d,\mathrm{pt}$: pull back an ample line bundle from the target. The interior yields an isomorphism, the zero class yields a point and the two integral primitive boundary classes recover the two projections by their section rings and connected fibers. Only the identity target is birational. Hence there is one unmarked minimal model and four unmarked contraction targets when $d\ne3$, three when $d=3$ because both projective factors are the same unmarked target. This also applies to the fourfold in §3. Under the stronger convention that also remembers a contraction up to a source automorphism, there are at most four classes: for $d=3$ the two projections are exchanged precisely when a factor-exchanging automorphism exists. The unmarked counts above only identify the targets. These counts use the actual quadrant and the regularity argument for this family. [Li, 2023 version, §2 and Lemma 2.1](https://arxiv.org/html/2309.04673v1)

## 5. Published benchmarks, conditional inputs and remaining debt

For the smooth projective $K_X\simeq\mathcal O_X,\ q=0$ fourfold case, the verified general boundaries of the specific nonvanishing question are as follows.

| Hypothesis on the rational nef bundle | Established conclusion and source |
| --- | --- |
| $\nu=0$ | A positive Cartier multiple is trivial, by §1.1. |
| $\nu=1$ | A section exists after taking a positive multiple. Lazić–Peternell, Corollary 8.11, allows a projective klt fourfold with torsion canonical divisor when its canonical cover has zero irregularity. Their semiampleness addition in that corollary assumes Hermitian semipositivity. |
| $\nu=3$ | Liu–Matsumura, Theorem 4.1, gives semiampleness and Iitaka dimension three. Their argument uses $h^0\ge2$ and the known positive-Iitaka-dimension fourfold case. |
| $\nu=4$ | Nef and big gives semiampleness by the klt basepoint-free theorem. |
| Strict nefness | Liu–Matsumura, Theorem 1.2, gives ampleness. Thus $\nu=2$ with strict nefness cannot occur on these fourfolds. |
| A singular semipositive metric with algebraic singularities, or a smooth semipositive metric | Under nonzero $\chi(\mathcal O_X)$, Lazić–Peternell, Corollary 8.5(i), gives nonvanishing in the first case and Corollary 8.5(ii) gives semiampleness in the second. Their stated lower-dimensional good-model assumption is known through dimension three in this application. In arbitrary dimension it remains an input to that particular result. |
| One fixed cotangent tensor degree with a nonzero twisted tensor for each of infinitely many positive $m$ | Nonvanishing follows from Lazić–Peternell, Theorem 8.1, with good models through dimension three. Section 1.2 gives the actual-face substitute for good models in arbitrary dimension. |
| A semipositively curved singular metric whose multiplier schemes have dimension at most one for all sufficiently large powers | Liu–Matsumura, Lemma 4.6, gives nonvanishing. Their Theorem 4.9 gives, for a hyperkähler fourfold with nef isotropic line, the alternative of nonvanishing or a Lagrangian subvariety with trivial numerical restriction. The holomorphic symplectic argument does not apply to a strict Calabi–Yau fourfold. |

[Lazić–Peternell, §§2 and 8](https://epiga.episciences.org/4276/pdf) · [Liu–Matsumura, published article](https://doi.org/10.1007/s00208-022-02461-1) · [Authors’ full theorem text](https://arxiv.org/pdf/2105.07259)

Höring–Lazić–Lehn treat numerical dimension one for $K$-trivial varieties with nonzero holomorphic Euler characteristic, and obtain stronger conclusions for hyperkähler manifolds using the symplectic structure. Their Theorem 8.5 and Corollary 8.7 distinguish Demailly’s current estimate and its consequence for dimensions of maximal Lelong components. The present argument uses the original self-intersection inequality and elementary ample tests. This record makes no priority claim for any analytic ingredient. The October 2026 preprints claiming general numerical semiampleness would, if established as stated, pay the rational $q=0$ section question by §1.1. Their advertised hypotheses and conclusions are broader than the published inputs in the table. Their full proofs and dependencies have not been verified in this independent round and are not used. In particular full nef dimension has not been identified with bigness here. [Höring–Lazić–Lehn, preprint](https://arxiv.org/abs/2508.14634) · [OpenAI, *Numerical Semiampleness of Nef Adjoint Divisors*, primary announcement](https://github.com/openai/math/tree/main/preprints/Numerical-Semiampleness-of-Nef-Adjoint-Divisors-October-3-2026)

The algebraic sufficient conditions also apply to a smooth residual factor over $\overline{\mathbf C(S)}$ by transport to $\mathbf C$ as abstract algebraically closed fields. Both fields have characteristic zero and the same transcendence degree over $\mathbf Q$; no isomorphism fixing the distinguished constants is asserted. Formation of an individual space of sections, Hilbert-scheme dimensions, numerical intersection, the stated algebraic conditions on normal bundles, and finite orbits under the geometric automorphism group transport along an isomorphism. This pays classwise generic effectivity for such factors. The relative lifting proposed in the previous round is separately under review. General singular factors, arbitrary ranks and boundary pairs, the full movable-model problem, the group orbit covers and both unrestricted unmarked finiteness statements remain open.

**Next test.** For two rigid smooth $L$-trivial surfaces meeting cleanly along an elliptic curve $C$ with $L|_C$ in the group generated by the degree-zero normal quotients, calculate the image of the restriction maps from their primary infinitesimal neighborhoods to the scheme-theoretic intersection. The Mayer–Vietoris sequence singles out the cokernel on $H^1$ of that intersection as the possible contribution to $H^2$. For a current with minimal singularities, test whether the divisorial Lelong numbers on a common log resolution of the two centers force a smaller intersection ideal or force the restriction maps to hit the persistent elliptic classes. The monomial family (10) gives an exact nonminimal benchmark; its minimal metric has zero Lelong numbers. A moving cycle, a cancellation on the intersection for minimal currents, or a failure of that cancellation with an actual minimal metric would each advance the remaining obstruction. No general cancellation or abundance assertion is claimed.

**Provenance.** The obstacle packet is SHA-256 `4154d955f2d9199181ab9b47af71d64bfbf1d8da17101a56a5587d0a28c6eb16`. The previous frozen independent round is `ba096615e772a2de9bd9fab70ce4250030f3660d9e0b52145dafeb03db11073c`; the corrected round-five example is `81f60d4f111ab1ecea8f6005bad51887b4c234f5fd0ce3a43facf19c18ac7c0b`. Other repository inputs were the original mission and two definitions, the current specification and procedural instructions, and this independent line’s earlier work and journal. All mathematical literature used above was checked independently. No other Boss or informed-line proof, full packet, or registered proof was used.

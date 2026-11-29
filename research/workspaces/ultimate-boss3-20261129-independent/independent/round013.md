# Round 013 · Curved free jets, their residue moments and projective K3 motion

This is the thirteenth actual independent research round of Boss3. The statements proved below are candidates for nonauthor review. The complete arbitrary-dimensional absolute and relative Morrison–Kawamata ordinary-domain and birational-finiteness mission remains **OPEN**.

Let \(S\) be a smooth complex projective K3 of self-intersection zero in a smooth projective fourfold \(X\) with \(K_X\simeq\mathcal O_X\). Assume that the saturated span of the global normal sections is the line \(A\), that \({\rm Pic}(S)=\mathbf Z A\), and that \(A\) is ample with \(n=A^2\ge4\). Write \(P\) for the finite zero scheme of \(v:A\hookrightarrow N_{S/X}\).

**Results.** At a first failed regular order \(k\), let \(b\) represent its residue at a puncture with ideal \(I=(f,g)\). Set \(m_q=q(k-1)+1\). For the obstruction to extending an *existing global free order* \(m_q-1\), there is a coordinate-independent supported class \(\Psi_{m_q}\), with the following formula in each oriented local frame.
\[
 f^{q-2}\Psi_{m_q}=\frac{(qk)!}{q!\,m_q!}
              \left[\frac{b^q}{f g^{q-1}}\right].                       \tag{1}
\]
We use the reverse-overlap orientation throughout (1). The opposite orientation multiplies both sides by \(-1\). The formula includes an arbitrary curved regular baseline, actual intervening free coefficients and source base changes. More generally \(I^{\lfloor(m-1)/(k-1)\rfloor-1}\Psi_m=0\) whenever the preceding free order exists and \(m\ge k\). Global interpolation below supplies these preceding orders where they are used.

* For any locally complete-intersection \(P\), a hypothetical first failure has \(b^q\in I^{q-1}\) for \(q=2,3,4,5\), and its global free branch extends through \(m_5\). For \(k\ge3\) it extends to every order for every \(P\), forcing \(b\in\overline I\).
* In particular the charge \(I=(z,w^3)\), \(b=w^2\bmod I\) is impossible in this projective setting at every \(k\), with arbitrary other factors present. Formula (1) at \(q=4\) gives a nonzero finite residue after multiplication by \(z^2\). At \(k=2\) it is detected in degree six using the annihilator of the actual class.
* If \(P\) is curvilinear, every hypothetical first failure of order \(k\ge3\) is excluded. At \(k=2\), all such data have a global free lift through \(m_7=8\) and \(b^7\in I^6\). Thus **any union of curvilinear factors of length at most six has smooth actual Hilbert scheme at \([S]\), of dimension \(2+n/2\)**. For unbounded curvilinear lengths the same conclusion holds if the regular quadratic exists, or under the nef condition in §5 on the nonreduced clusters. In particular it holds when the total length of the nonreduced factors is at most \(n/2\), with any number of reduced companions.
* A quadratic charge on \((z^2,w^2)\) is also excluded. Even with all representatives of \(\mu zw\bmod (z^2,w^2)\) and all actual lower corrections, the fifth *free* obstruction is nonzero locally for \(\mu\ne0\). It conflicts with the actual global fifth lift. The pure charge passes every ideal-power test, so this obstruction carries additional information.
* In the indicated smooth Hilbert cases, an actual reduced projective Hilbert curve gives \(H^0(X,L^e)\ne0\) for some \(e>0\) under the additional ambient rank-two, nef-null and \(q(X)=0\) assumptions of §8. The genuine minimal-metric test applies separately. The remaining unrestricted quadratic curvilinear problem involves a smaller annihilator than the full thickening. Section 7 gives a projective K3 where the latter interpolation really fails in the required range.

## 1. The global lifting class and the full Artin scheme

Adjunction gives \(\det N\simeq\mathcal O_S\), where \(N=N_{S/X}\). Saturation and the regular local surface imply
\[
 0\longrightarrow A\xrightarrow{v}N\longrightarrow I_P A^{-1}
       \longrightarrow 0,\qquad
 \ell(P)=A^2=n,\qquad H^0(N)=H^0(A),\quad h^0(A)=2+n/2.                 \tag{2}
\]
Indeed the image of the determinant with \(v=(f,g)\) is \((f,g)\) locally, of codimension two at each zero. It is a regular sequence. The length follows on taking the second Chern class in (2), since \(c_2(N)[S]=[S]^2=0\). The section count uses Riemann–Roch, Kodaira vanishing, and negativity of \(A^{-1}\). We use \(H^0(A^{-j})=H^1(A^{-j})=H^1(A^j)=0\) for \(j>0\). The locally complete-intersection dualizing line is \(\omega_P=A^{-2}|_P\).

A regular mapped jet of order \(h\) is locally \(\mathcal O_{S_i}[t_i]/(t_i^{h+1})\) with conormal \(A^{-1}\), equipped with an ambient map whose first normal derivative is \(v\). Its source identifications may change the base coordinates and the parameter. Over \(U=S\setminus P_{\rm red}\), these maps have an embedded normal direction. We call their images there free jets. An embedded Hilbert jet over \(\mathbf C[\epsilon]/(\epsilon^{h+1})\) will enter only in §8.

Here is the descent calculation used below. Local lifts of \(v\) to the ambient tangent construct the first regular jet. Their differences are absorbed by first-order base changes. Given a regular \((h-1)\)-jet, lift its maps and source transitions on smooth charts. In degree \(h\), the mismatch before source change takes values in \(T_X|_S\otimes A^{-h}\). The derivative of the central source maps its tangential piece identically to \(T_S\) and its normal piece injectively as a sheaf by \(v\). Its cokernel before the twist is \(I_P A^{-1}\). Modulo this image the mismatches form a cocycle because before projection a triple defect is the image of a source defect. A coboundary can be corrected by local ambient lifts. The source identifications then absorb the rest, and their triple defects vanish by injectivity of the derivative. Thus the obstruction to a regular prolongation of the specified data is
\[
 \beta_h\in H^1(S,I_P A^{-h-1})=H^0(P,A^{-h-1}|_P).                     \tag{3}
\]
In writing this identification we fix the sign of the boundary. On \(U\) a representative of (3) is the coboundary of local lifts of the finite residue. Thus even a first failed regular order \(k\ge2\) supplies an actual free order \(k\) on the entire \(U\). More generally its successive free extension torsor has obstruction \(e_m\in H^1(U,A^{-m-1})\) and, when zero, a unique extension modulo source change. The degree \(m\) contributes \(A^{-m}\) and the determinant transverse to \(v\) contributes \(A^{-1}\). Uniqueness follows from \(H^0(U,A^{-m-1})=0\) by Hartogs. These assertions use the existence of the lower jet in question.

For \(d=m+1\), localization and negative-line vanishing give an injection
\[
 H^1(U,A^{-d})\ \xrightarrow{\partial}\
    \bigoplus_{p\in P_{\rm red}}H^2_p(S,A^{-d})\longrightarrow H^2(S,A^{-d}).   \tag{4}
\]
The tuple \(\Psi_m=\pm\partial e_m\) therefore annihilates every section of \(A^d\). In a local line and volume frame the supported module is \(D_R=R_{fg}/(R_f+R_g)\), with \(R=\widehat{\mathcal O}_{S,p}\). A class in \(D_R\) is a continuous linear functional on \(R\), and a class killed by an ideal \(J\) factors through \(R/J\). These identifications and the map to \(H^2(S,A^{-d})\) follow by taking the direct limit of finite-scheme Serre duality over neighborhoods of the points. Thus the tuple vanishes if \(H^0(A^d)\) evaluates onto its simultaneous annihilator scheme. Completion does not change any such finite scheme. In particular \([u/(h_1h_2)]=0\) precisely for \(u\in(h_1,h_2)\) for a regular parameter *sequence* \(h_1,h_2\), which may generate a nonreduced scheme. This follows from its Koszul complex or the colon identity for powers of a regular sequence. Likewise \(D_R[I]\), the submodule killed by \(I\), is the simple fractions \([u/(fg)]\). It is a free rank-one \(R/I\)-module after framing, by complete-intersection duality. The class of the local overlap of the actual free torsor is the component of (4), by functoriality of localization. Separate formal puncture data by themselves need not satisfy (4).

[J. Lipman, *Dualizing sheaves, differentials and residues on algebraic varieties*, Astérisque 117, §§7–9](https://smf.emath.fr/system/files/filepdf/AS-117.pdf) · [The Stacks Project, local duality](https://stacks.math.columbia.edu/tag/0A81)

## 2. Integral moments of the curved ambient overlap

Choose ambient formal coordinates \((z,w,x,y)\) at a puncture and use the ambient surface coordinates \((z,w)\) as the evolving source base on each graph. This is possible by formal inversion on the central surface. The fixed lower regular map is then represented by a local trial \((a(t),c(t))\in tR[[t]]^2\) with \(F=a'\), \(G=c'\), \(F(0)=f,\ G(0)=g\). Only its coefficients through \(k-1\) have been assigned globally. On \(D(f)\) normalize the first coordinate, and on \(D(g)\) the second coordinate. Through any actual order these charts become
\[
 \big(a(t),c(t)+H_f(t)/F(t)\big),\qquad
 \big(a(s)-H_g(s)/G(s),c(s)\big),                                        \tag{5}
\]
with \(H_f\in t^k R_f[[t]], H_g\in t^k R_g[[t]]\) to the precision used. Since both linear changes are units on their opens, this retains every compatible lower coefficient. At order \(k\) they have the same coefficient \(b\in R_f\cap R_g=R\), the determinant with \(v\) of the correction to the regular trial. Its residue in \(R/I\) is (3) in the chosen frame. A change of the order-\(k\) regular trial changes \(b\) by an element of \(I\).

On \(D(fg)\), the reverse transformation determined by (5) is
\[
 {\cal S}(H_g)(t)=\sum_{l\ge1}\frac{F(t)}{l!}
 D_F^{\,l-1}\!\left(\frac{H_g(t)^l}{G(t)^{l-1}F(t)}\right),\qquad
 D_F=F(t)^{-1}\partial_t .                                                \tag{6}
\]
To derive it, set \(u=a(s)\), \(x=a(t)\), \(p=c\circ a^{-1}\), and \(Q=(-H_g/G)\circ a^{-1}\), so that \(x=u+Q(u)\), \(H_f=F(t)(p(u)-p(x))\). Introduce a parameter \(\delta\) multiplying \(Q\). The degree-\(l\) coefficient of \(p(u(x))\) is \((-1)^l(\partial_x)^{l-1}(p'Q^l)/l!\) for \(l\ge1\). One verification tests against any Laurent monomial \(\psi(x)\,dx\) and substitutes \(x=u+\delta Q\) in the formal residue. The two degree-\(l\) terms from \(\psi(u+\delta Q)(1+\delta Q')p(u)\) combine, on integrating by parts, to \(-\operatorname{res}(\psi^{(l-1)}p'Q^l)/l!\). Integrating by parts again gives the coefficient. Now \(p'=G/F\), \(Q\) carries a minus sign, and \(\partial_x=D_F\). Setting \(\delta=1\) is valid degree by degree. The term with \(l\) factors starts in degree \(l(k-1)+1\).

For an existing free order \(m-1\), select arbitrary higher trials on the two charts without changing their known coefficients. Through degree \(m-1\), \({\cal S}(H_g)=H_f\) as functions on the overlap. The class of \([t^m]({\cal S}(H_g)-H_f)\) in \(D_R\) computes \(\Psi_m\) in our orientation. An arbitrary last coefficient from either chart changes the representative by \(R_f+R_g\). The source base and parameter transitions between ambient surface charts were already quotiented in the global torsor in §1. Inside this one ambient chart (5) determines the source base by its ambient image, and the source parameter by one ambient coordinate. Consequently the calculation does not freeze the zeros of \(v\) at positive order.

To remove the derivatives in (6), for an integer \(r\ge0\) use the formal integral
\[
 {\cal M}_r(K)(T)=\int_0^T (a(T)-a(t))^r K(t)\,dt .                      \tag{7}
\]
If the first new supported coefficient of \(K\) occurs in degree \(m\), its coefficient in (7) at degree \(m+r+1\) is
\[
   f^r\,\frac{m!r!}{(m+r+1)!}\,[t^m]K \quad\hbox{in }D_R .             \tag{8}
\]
Indeed \(a(T)-a(t)=f(T-t)+\) terms of total degree at least two, and all lower classes vanish. The assertion includes the case the tested class itself is zero. The complete polynomial kernel in (7) keeps the nonlinear coefficients of the baseline.

For \(l\le r+1\), integrate the \(l\)-th summand of (6) in the variable \(a(t)\), using \(da=F\,dt\). At zero all boundary terms vanish by \({\rm ord}_t H_g^l\ge lk\). At \(T\) a positive power of the kernel kills each boundary term. The result is
\[
 \frac{r!}{l!(r-l+1)!}\int_0^T
       (a(T)-a(t))^{r-l+1}\frac{H_g(t)^l}{G(t)^{l-1}}\,dt
                    \ \in R_g[[T]].                                      \tag{9}
\]
When \(l=r+2\), the last integration instead evaluates its primitive at the upper endpoint. Its exact contribution is
\[
 \frac{r!}{(r+2)!}\frac{H_g(T)^{r+2}}{G(T)^{r+1}F(T)}.                  \tag{10}
\]
Also \({\cal M}_r(H_f)\in R_f[[T]]\). These are identities with arbitrary lower corrections, with no linear-baseline approximation.

Let \(q=\lfloor(m-1)/(k-1)\rfloor\ge1\). Take \(r=q-1\). At the degree in (8), all \(l>q\) lie higher, so (9) gives \(f^{q-1}\Psi_m=0\). Shear the first ambient coordinate to \(x+\alpha y\), keeping the second coordinate and the orientation. The new first linear coefficient is \(h=f+\alpha g\). The regular baseline becomes \((a+\alpha c,c)\). The normalized \(g\)-side still has the same \(H_g\), in particular the same \(b\). The free torsor and its framed top-line projection have the same \(\Psi_m\), since the determinant of the frame shear is one and the first parameter identifications are unchanged. The two covers compute the same intrinsic supported class. Varying \(\alpha\) and using polarization in characteristic zero now proves
\[
                       I^{q-1}\Psi_m=0.                                  \tag{11}
\]
In particular the case \(q=1\) gives automatic lifting over all punctures. All uses of the shear can equivalently be checked on the common refinement of the two covers.

At \(m=m_q=q(k-1)+1\) and \(q\ge2\), take \(r=q-2\). In (10) the coefficient at \(m+r+1=qk\) is \(r! b^q/(q!g^{q-1}f)\). Comparing with (8) proves (1). In particular the top multipliers for \(q=2,3,4\) are \(k,\ k(3k-1)/2,\ k(4k-1)(2k-1)/3\), respectively. The first two recover the bearing projections of the predecessor directly. If the order \(m_q\) actually exists, shearing in (1) gives
\[
  b^q\in(h,g^{q-1})\text{ for every }h=f+\alpha g,
  \qquad\text{hence}\qquad b^q\in I^{q-1}.                               \tag{12}
\]
For the last step \(\bigcap_\alpha(f+\alpha g,g^e)=I^e\). On \({\rm gr}_I R=(R/I)[F_0,G_0]\), an element of order \(j<e\) in the intersection would have initial form divisible by each \(F_0+\alpha G_0\). These linear forms are non-zero-divisors even with the Artin coefficient ring. Evaluation at \(F_0=-\alpha G_0\) followed by a Vandermonde inversion kills every coefficient, a contradiction. The reverse inclusion is immediate. Changing \(b\) by an element of \(I\) preserves a first new test \(b^q\in I^{q-1}\) once the preceding tests have been proved, by the binomial formula.

A finer property at a critical order is needed below. If \(b^{q-1}\in I^{q-2}\), expanding it in \(h,g\) shows that only the summand \(g^{q-2}u\) can survive in the right side of (1) with \(f\) replaced by \(h\). The result is a simple fraction \([bu/(hg)]\). The determinant-one change of generators identifies these simple fractions with \((\bar b)D_R[I]\), where \(\bar b=b\bmod I\). Polarization therefore yields
\[
                 I^{q-2}(R\Psi_{m_q})\ \subset\ (\bar b)D_R[I].          \tag{13}
\]
The actual lower terms can contribute freely to lower layers of \(\Psi_m\). The moment identity only removes them at the displayed projection.

## 3. Separating the exact obstruction schemes in degrees four to eight

We first record the global length threshold. Let \(d\ge2\). Every zero-dimensional scheme of length strictly less than \((d-1)n\) is separated by \(H^0(S,A^d)\). If this failed, choose a subscheme \(Z\) minimal by length for the failure. Put \(l=\ell(Z)\). The numerical hypothesis \(d^2n\ge4(l-1)\) follows from \(d^2\ge4(d-1)\). Knutsen's Proposition 3.1 and Lemma 3.6(ii),(v),(vi) produce a nonzero effective \(D\) with \((dA-2D)\cdot dA\ge0\) and \(dA\cdot D-D^2\le l\). Since \(D=tA\) with \(1\le t\le d/2\), this gives \(l\ge t(d-t)n\ge(d-1)n\). The criterion applies to arbitrary finite schemes, including noncurvilinear annihilator schemes.

[A. L. Knutsen, *On kth-order embeddings of K3 surfaces and Enriques surfaces*, Proposition 3.1 and Lemma 3.6(ii),(v),(vi)](https://arxiv.org/pdf/math/0008169)

Here is the size of the scheme one really has to test. Let \(M=R\Psi\subset D_R\) at one support point, \(N_0=\ell(R/I)\), and \(Z_\Psi=\operatorname{Spec}(R/{\rm Ann}_R\Psi)\). The zero class gives the empty scheme. Otherwise the quotient is Artin Gorenstein and its length is \(\ell M\). In fact it is isomorphic to \(M\) by multiplication on \(\Psi\), and its pairing \((a,b)\mapsto\Psi(ab)\) is perfect because by the definition of the annihilator every nonzero \(a\) pairs nontrivially with some \(b\). In particular
\[
 \ell M[I^h]=\ell(M/I^h M)\le\ell(R/I^h)
                         =N_0\binom{h+1}{2}.                              \tag{14}
\]
The equality on the right follows by summing the ranks in \({\rm gr}_I R=(R/I)[F_0,G_0]\). Set \(\ell(R/I^0)=0\).

If \(I^rM=0\) and \(i+j=r\), then \(I^iM\subset M[I^j]\), which gives
\(\ell M\le N_0\{\binom{i+1}2+\binom{j+1}2\}\). If instead one also knows \(\ell(I^{q-2} M)\le t_0\), then for \(j+h=q-2\) multiply \(I^j M\) by each of the \(h+1\) monomials of degree \(h\) in \(f,g\). All values lie in \(I^{q-2}M\), and the joint kernel is contained in \(M[I^h]\). Adding the dimension of \(M/I^jM\) gives the sharper estimate
\[
 \ell M\ \le\ N_0\left\{\binom{j+1}2+\binom{h+1}2\right\}+(h+1)t_0.       \tag{15}
\]
By (13) we may take \(t_0=\ell((\bar b)\subset R/I)\), since \(D_R[I]\) is free of rank one over \(R/I\). Once (12) at \(q=2\) is proved, multiplication by \(\bar b\) has square zero and hence rank at most \(N_0/2\).

For \(k=2\), every \(m\ge3\) is the critical degree \(m_q=q+1\). Begin with its actual free quadratic from (3). Apply (4), (11)–(15) successively. The table gives an upper bound at *every* support point and the threshold for the sum. Here \(n=\sum_p N_0\).

| \(q\) | Free order \(m\) | Section degree \(d=m+1\) | Bound per point for \(\ell Z_{\Psi_m}\) | Strict projective threshold |
| --- | --- | --- | --- | --- |
| 2 | 3 | 4 | \(N_0\), by \(IM=0\) | \(3n\) |
| 3 | 4 | 5 | \(2N_0\), using \(I^2M=0\) and \(i=j=1\) | \(4n\) |
| 4 | 5 | 6 | \(2N_0+2t_0\le3N_0\), from (15) with \(j=h=1\) | \(5n\) |
| 5 | 6 | 7 | \(4N_0+3t_0\le11N_0/2\), with \(j=1,h=2\) | \(6n\) |
| 6, curvilinear \(P\) | 7 | 8 | \(6N_0+3t_0\le33N_0/5\), with \(j=h=2\) | \(7n\) |

In each row the previous global lift gives the single, actual \(e_m\). In rows \(q\ge3\), (12) at the preceding row supplies the premise of (13). In the last row, write \(I=(z,w^{N_0})\) and let \(u\) be the \(w\)-adic order of \(b\bmod z\), truncated to \(N_0\). The preceding \(b^5\in I^4\) implies \(5u\ge4N_0\), also when \(b\) is zero modulo \(I\). Thus \(t_0=N_0-u\le N_0/5\). In all rows the **entire** disjoint union of the \(Z_{\Psi_m}\) has length strictly below the indicated threshold. One global evaluation therefore gives each factor its prescribed values and zeros on all other factors. By (4), \(\Psi_m=0\) and then \(e_m=0\). The new order exists on the whole \(U\), so (12) gives \(b^q\in I^{q-1}\) at every puncture. This pays every induction step, including those where other factors acquire new coefficients.

In particular no product argument spends two cubic sections and then tries to prescribe arbitrary simultaneous coefficients in degree zero. At \(k=2,m=5\), the exact quotient is the Gorenstein scheme \(Z_{\Psi_5}\), simultaneously tested by \(A^6\) directly. The ideal \(I^3\) on its own would only identify a possibly larger containing scheme. At \(I=(z,w^3)\), \(b=\mu w^2\bmod I\), \(\mu\ne0\), formula (1) gives
\[
       z^2\Psi_{4k-3}
         =\frac{(4k)!}{4!(4k-3)!}
             \left[\frac{\mu^4}{zw}\right]\ne0 .                         \tag{16}
\]
Higher \(z\)-multiples in \(b^4\) drop out of the fraction and higher \(w\)-powers drop out as well. For \(k=2\) its scalar is \(14\). The actual global free fifth just proved would instead give zero. Section 4 supplies the same contradiction for every higher \(k\). This argument rules out the regular charge itself. The nonzero local fifth gives no direct obstruction to an embedded Hilbert extension with arbitrary lower data in some nonprojective model.

## 4. Uniform interpolation and all global free orders for \(k\ge3\)

There is a simple projective comparison valid for *every* finite locally complete-intersection \(P\) of (2). The complete linear system of sections of \(I_P A^2\) has vector-space dimension at least \(h^0(2A)-n=n+2\). If a nonzero curve were fixed, it would have class \(tA\) with \(t\ge1\) and division by a defining section would put this entire space in \(H^0((2-t)A)\). The largest possible dimension is \(2+n/2<n+2\). Hence there is no fixed curve. Choose one divisor and then another avoiding its finitely many irreducible components, using that a finite union of proper subspaces cannot cover the linear system. Their sections \(u,v\) define a complete intersection \(Q\supset P\), with ideal \(J\subset I_P\). This uses a pencil in degree two even when there is no pencil through \(P\) in degree one.

For \(r\ge1\) the ideal \(J^r\) has the resolution
\[
 0\longrightarrow\mathcal O_S(-2(r+1)A)^r
   \longrightarrow\mathcal O_S(-2r A)^{r+1}
   \longrightarrow J^r\longrightarrow0.                                  \tag{17}
\]
The generators \(u^{r-i}v^i\) have consecutive relations with coefficients \(v,-u\). Locally their exactness follows by reducing the last coefficient of a relation modulo \(u\), using that \(v\) is regular there, and removing that generator successively. Off the complete intersection one of the two is a unit, which gives the same resolution. The twists in (17) follow from \(u,v\in H^0(2A)\). For \(d>2(r+1)\) both \(H^1((d-2r)A)\) and \(H^2((d-2(r+1))A)\) vanish. Thus \(A^d\) evaluates onto \(\mathcal O_S/J^r\), and hence onto \(\mathcal O_S/I_P^r\) by the finite quotient. The strict inequality is intentional.

For a first failed regular order \(k\ge3\) and every successive free target \(m\), put \(r=\lfloor(m-1)/(k-1)\rfloor-1=q-1\). If \(r=0\), (11) already gives zero. Otherwise
\[
           d=m+1\ \ge q(k-1)+2\ \ge 2q+2\ > 2(r+1).
\]
Given the actual order \(m-1\), its class is killed by \(I_P^r\) by (11). Apply (17), then (4). Induction from the free order \(k\) proves existence on the entire \(U\) at **every** order. Equation (12) now gives every power condition. This proof also applies in the presence of arbitrarily many other charged factors, of any local complete-intersection type.

All these conditions imply \(b\in\overline I\) by an elementary argument. For any nonzero \(h\in I\) one has \(hb^j\in I^j\) for every \(j\ge1\). The algebra \(R[It,bt]\) sits inside the finite \(R[It]\)-module \(h^{-1}R[It]\), and is finite over its Noetherian subring \(R[It]\). Homogenizing an integral equation for \(bt\) gives an equation of integral dependence of \(b\) over \(I\). For a curvilinear factor of length \(N_0\) the \(w\)-order form of (12) is \(q u\ge(q-1)N_0\) for every \(q\), which forces \(u\ge N_0\). Thus \(\beta_k\) vanishes on **each** curvilinear factor whenever \(k\ge3\), including in mixed schemes. For arbitrary other Artin types integral closure is a weaker conclusion. Existence of a global free system in every order on \(U\) does not by itself produce a regular system over \(P\) or a projective Hilbert component.

In the curvilinear \(k=2\) case, the last row of §3 forces \(6u\ge5N_0\). If \(1\le N_0\le5\), this already forces \(u=N_0\). Thus when every factor has length at most five a first failure is impossible at any order. For any all-curvilinear \(P\), a regular quadratic prolongation, when available, precludes a failure later by the preceding paragraph. Section 7 uses the genuine quartic correction to improve the exclusion to length six.

## 5. The quadratic case with large clusters and reduced companions

We give an all-order statement with arbitrary curvilinear lengths and a checkable projective hypothesis on the nonreduced portion. Write \(P=C\sqcup T\) with all nonreduced local factors in \(C\) and all the reduced ones in \(T\). Resolve each curvilinear ideal \((z,w^{d_i})\) by \(d_i\) successive point blowups, always following the smooth branch \(z=0\). This uses the finite curvilinear jet and is defined algebraically by the successive centers, regardless of the formal parameter used for verification. Let \(\pi:S'\to S\) be this smooth projective resolution and let \(E_C,E_T\) denote sums of the **total** exceptional transforms for the respective clusters. Write \(A'=\pi^*A\), \(E=E_C+E_T\). The following condition suffices.
\[
                           A'-E_C\ \hbox{is nef}.                          \tag{18}
\]
For example this holds whenever \(\ell(C)\le n/2\). It also holds if all the nonreduced clusters lie on an integral member of \(|A|\) smooth at their support and containing the specified finite schemes. For \(T=\varnothing\), (18) is the nef condition \(A'-E\) on the entire cluster.

Here are the surface computations. At the \(j\)-th exceptional divisor above a length-\(d_i\) cluster, the valuation of \(z^\alpha w^\beta\) is \(j\alpha+\beta\). Its coefficient in \(E\) is \(j\). This follows in the successive charts \(z=w^j z_j\). Each center is on the last exceptional curve and the strict smooth branch, away from the older exceptional curves. Generic residues are polynomials in \(z_j\), so distinct monomials of the same weight do not cancel identically. Therefore \(\pi_* \mathcal O(-rE)\) has exactly the monomials with \(j\alpha+\beta\ge jr\) for \(1\le j\le d_i\), equivalently \(\alpha\ge r\) or \(\beta\ge d_i(r-\alpha)\). These are precisely \(I^r\). The same calculation with different exponents on disjoint clusters applies to \(E_C,E_T\) separately. Locally the last weak transform of the ideal is the unit ideal, so \(I_P\mathcal O_{S'}=\mathcal O(-E)\). The point-blowup canonical divisor formula gives \(K_{S'}=E\); the total-transform basis has intersection matrix \(-{\rm Id}\), so \(E^2=-n\).

The divisor \(2A'-E\) is nef and big. On exceptional curves this follows from the relative generation of \(\mathcal O(-E)\) by the pullback of the local ideal. Given any strict transform of an integral curve, take a member of \(|I_P A^2|\) avoiding that curve by §4. Its pullback after subtraction of \(E\) is effective and does not contain the strict transform. The square is \(4n-n=3n>0\). To check the example \(\ell(C)\le n/2\) in (18), two independent sections of \(A\) vanish on \(C\), since \(h^0(A)=2+n/2\). Any member of \(|A|\) is irreducible and reduced: a decomposition into nonzero effective components, counted with multiplicity, would decompose the positive generator \(A\) into at least two positive multiples of itself. Thus the two members have no common curve. Use them on strict transforms just as above, and use relative generation over \(C\), to prove (18). In the single smooth-member example its strict transform after blowing up \(C\) has class \(A'-E_C\) on that intermediate surface and square \(n-\ell(C)\ge0\). An effective irreducible curve of nonnegative square is nef on a smooth surface. Further pullback over \(T\) preserves nefness.

There is a special restriction at a reduced companion beyond (11). Given a particular global free order \(m-1\), compare its fixed puncture data to a regular parametrization there, proceeding degree by degree. As long as the actual data admit a regular parametrization, extend that parametrization as a local trial to the next degree over \(R\). The first mismatch at degree \(j\) on the two normal charts has a common coefficient \(b_j\in R\). If \(b_j\in I\), solve the determinant equation \(f d_y-gd_x=b_j\) by a regular correction, and absorb its longitudinal difference by a source change on each chart. This represents the specified free jet regularly to that degree. If every degree through \(m-1\) has this property, a local regular trial of order \(m\) gives \(\Psi_m=0\). Otherwise let \(j\) be its first departure from a regular parametrization at the puncture. Apply §2 with this *local* regular baseline through \(j-1\) in place of \(k-1\). At a reduced point, \(b_j\) is a unit. Its power test with \(q=2\) forbids a free order \(2j-1\) there. Existence of the actual lower order gives \(2j-1\ge m\), hence \(\lfloor(m-1)/(j-1)\rfloor\le2\). By (11),
\[
                      \mathfrak m_p\Psi_{m,p}=0\qquad(p\in T).            \tag{19}
\]
This allows new higher coefficients at previously uncharged reduced points.

At \(k=2\), for each \(m\ge3\), (11) and (19) put the actual obstruction on the scheme with ideal \(I_C^{m-2} I_T\). On \(S'\) it suffices to prove vanishing of \(H^1((m+1)A'-(m-2)E_C-E_T)\). Subtract \(K_{S'}=E_C+E_T\); the result equals
\[
         (m-3)(A'-E_C)+2(2A'-E_C-E_T),                                   \tag{20}
\]
which is nef and big under (18), also for \(m=3\). Kawamata–Viehweg vanishing gives the required zero. By the low-degree Leray injection, \(H^1(S,A^{m+1}I_C^{m-2}I_T)=0\), using the monomial pushforward already checked. Thus all required simultaneous evaluations exist. Apply (4) inductively to obtain every global free order, then (12) to rule out every curvilinear charge. This proves the large-cluster branch of the motion theorem. No assumption about independent first-order evaluation at the reduced support was made.

[Y. Kawamata, *A generalization of Kodaira–Ramanujam's vanishing theorem*, Math. Ann. 261 (1982), 43–46](https://geodesic.mathdoc.fr/item/MAN_1982__261_182862/)

## 6. The quadratic square-square test with every representative

Take \(k=2\), \(R=\mathbf C[[z,w]]\), \(f=z^2,\ g=w^2,\ p=fg\). Because there is only the first regular order before this failure, we may choose the linear baseline \(a(t)=ft,c(t)=gt\) in a fixed ambient chart. This describes a genuine quadratic first departure with its entire representative \(b\in R\). Changes between surface charts and parameter choices are still part of (3)–(5). A nonzero residue surviving \(b^3\in I^2\subset\mathfrak m^4\) has no constant or linear part and is necessarily \(\mu zw\bmod I\), \(\mu\ne0\). Its quadratic homogeneous part is
\[
                   b_2=\alpha z^2+\mu zw+\gamma w^2,
\]
with arbitrary \(\alpha,\gamma\).

Write \(C=C_{3,f}\), \(D=D_{4,f}\). Composition through degree five of the two actual graph parameters gives the forward overlap differences (opposite to the sign in (1))
\[
 \begin{split}
 C_{3,g}-C&=-2b^2/p,\\
 D_{4,g}-D&=5b^3/p^2-5bC/p,\\
 E_{5,g}-E_{5,f}&=-14b^4/p^3+21b^2C/p^2-3C^2/p-6bD/p.                 \tag{21}
 \end{split}
\]
For example the inverse of \(t+ut^2+vt^3+ht^4+jt^5\) has coefficients \(-u,2u^2-v,-5u^3+5uv-h,14u^4-21u^2v+6uh+3v^2-j\). Substitute \(u=b/p,v=C/p,h=D/p\), with the signs from (5), to get (21). Thus all earlier cubic and quartic corrections occur.

We calculate the ordinary homogeneous part of the last difference of degree \(-4\) in the Laurent ring. The quadratic leading term of \(b\) has degree \(2\), \(C\) has no terms of degree below zero, and \(D\) has none below \(-2\). Indeed split the first difference in (21) monomial by monomial between the \(z\)- and \(w\)-localizations. Any other compatible pair differs by a regular common power series, so has the same lower bound. Apply the same argument to the second equation once it is soluble, as supplied by the actual global fourth. Both localizations have bounded denominator powers. Consequently all higher regular terms in \(b\), all positive-degree terms of \(C\) and all \(D\)-terms of degree greater than \(-2\) cannot contribute to the degree-\(-4\) test.

Put \(u=z/w\), \(B=\alpha u^2+\mu u+\gamma\), so \(b_2=w^2B\). A degree-zero element on \(D(z)\) has only nonpositive powers of \(u\), and one on \(D(w)\) has only nonnegative powers. From the first equation of (21) the homogeneous part on the \(f\)-side is
\[
 C_0=c_*+4\mu\gamma/u+2\gamma^2/u^2.
\]
The homogeneous degree-\(-2\) fourth difference is \(w^{-2}V(u)\) with \(V=5(B^3/u^4-BC_0/u^2)\). Its only forbidden Laurent exponent is \(u^{-1}\), whose coefficient is \(5\mu(2\alpha\gamma+\mu^2-c_*)\). The actual fourth thus requires \(c_*=2\alpha\gamma+\mu^2\). At this degree \(D=w^{-2}D_*(u)\), with \(D_*=-\sum_{j\le-2}[u^j]V\,u^j\); there is no regular common term of negative total degree. This fixes just the part needed.

Divide the degree-\(-4\) fifth difference by \(w^{-4}\). Its expression and its three forbidden coefficients are
\[
 \begin{split}
  W(u)&=-14B^4/u^6+21B^2C_0/u^4-3C_0^2/u^2-6BD_*/u^2,\\
  [u^{-1}]W&=-14\alpha\mu^3,\qquad
  [u^{-2}]W=4\mu^2(3\alpha\gamma+\mu^2),\qquad
  [u^{-3}]W=-14\gamma\mu^3.                                              \tag{22}
 \end{split}
\]
They are respectively the coefficients of \(z^{-1}w^{-3},z^{-2}w^{-2},z^{-3}w^{-1}\) in \(D_R\). They cannot vanish together. For \(\mu\ne0\) the outside coefficients would force \(\alpha=\gamma=0\), leaving \(4\mu^4\) in the middle. A frame in which \(v\) generates \((z^2,w^2)\) by a different minimal generating pair is changed to this one by an invertible local normal-coordinate matrix over \(R\). The class is an intrinsic localization of the free extension torsor, so nonvanishing in this frame suffices.

For exact \(b=zw\) this recovers the earlier constant \(4\) with a compatible fourth, while \(b^{2h}\in I^{2h}\), \(b^{2h+1}\in I^{2h}\) for every \(h\ge0\). Also \(b^2=z^2w^2\in I^2\), so it is integral over \(I\), but \(b\notin I\). The additional obstruction (22) survives every allowed lower choice, and contradicts the **actual global fifth** of §3 when the ambient first failure is quadratic. At \(k\ge3\) arbitrary genuine lower curvature and coefficients between \(k\) and the next critical orders remain. Section 4 gives all free orders and integral dependence, while (22) alone does not identify their lower moment projections at a square-square. We leave exclusion of a higher first regular failure on this noncurvilinear factor open. No fourfold realizing a prescribed stress calculation is asserted.

## 7. Failure of the full quadratic-thickening interpolation on a projective K3

Here is a genuine polarized-surface limitation on using (11) as the only first-failure invariant at \(k=2\). There exists a primitive Picard-one K3 with \(A^2=n=60\). For example use the primitive class \(e+30f\) in a hyperbolic plane of the K3 lattice and a period generic in its orthogonal domain, avoiding every other integral orthogonality hyperplane. Surjectivity of the K3 period map gives Picard lattice precisely its span, and its ample sign gives \(A\). Fix a smooth point \(p\) of \(S\). The fourth jet \(\mathcal O_{S,p}/\mathfrak m_p^5\) has length \(15\). For \(L=A\), Knutsen's numerical condition is satisfied since \(60\ge4(15-1)\). Any minimal failure on this scheme would give a nonzero effective \(tA\) with \((1-2t)n\ge0\), impossible. Thus one can prescribe a section whose leading homogeneous term is a product of four distinct tangent lines and whose lower terms vanish. Its divisor \(D\in|A|\) is integral, by primitivity and positivity of every nonzero component as in §5. At \(p\) it has an ordinary quadruple point. Blowing up \(p\) gives four distinct simple points of the strict transform on the exceptional line, with transverse intersection. Hence each local branch is smooth with the prescribed distinct tangent. No condition on singularities away from \(p\) is required.

Choose \(P\) of length \(n\) along one branch. In suitable formal parameters its ideal is \((z,w^n)\) and the chosen branch is \(z=0\). The finite ideal descends to the local algebraic surface since it contains \(\mathfrak m_p^n\). In the product of the four completed normalization rings the restrictions of \(I_P\) have orders \(n,1,1,1\), since \(z\) is transverse to each of the other three branches. The quotient of the normalization by \(\widehat{\mathcal O}_{D,p}\) has length six. Indeed successively adding one smooth transverse branch gives contributions \(1,2,3\), by the exact sequence for the union of two local Cartier divisors and their intersection. Comparing the image in the four normalized quotients, whose combined length is \(r(n+3)\), gives
\[
          \ell\big(D\cap V(I_P^r)\big)\ge r(n+3)-6 .                      \tag{23}
\]
More explicitly, the cokernel of \(\mathcal O_{D,p}\to\overline{\mathcal O}_{D,p}/I_P^r\overline{\mathcal O}_{D,p}\) is a quotient of the normalization defect. A possible kernel after quotienting \(\mathcal O_{D,p}\) by \(I_P^r\) only increases its length.

The integral Gorenstein curve \(D\) has genus \(1+n/2\) and \(\omega_D=A|_D\). Thus \(H^1(D,(r+3)A|_D)=0\), and its \(h^0\) is \((r+3)n-n/2\). At \(r=n=60\) this is \(3750\), whereas (23) is at least \(3774\). Global sections of \(A^{63}\) restrict to the indicated intersection through the curve. They cannot evaluate onto the intersection, hence cannot evaluate onto \(V(I_P^{60})\) either. This is exactly \(q=61,\ m=62,\ r=q-1=m-2,\ d=m+1\) in the potential quadratic test. For comparison \(w^{59}\bmod(z,w^{60})\) meets the bare powers through \(q=60\) and fails at \(q=61\). On the cluster resolution the strict transform of \(D\) has multiplicity four at the first center and one at each of the other \(59\), so \((A'-E)\cdot D'=60-(4+59)=-3\), consistent with (18).

This example realizes a failure of a particular evaluation map on a projective polarized K3. It leaves open the much smaller scheme \(Z_{\Psi_m}\) attached to an actual free jet in a projective \(X\). Neither the normal bundle, the ambient formal neighborhood, the Hilbert obstruction nor a positive minimal metric is supplied by this surface construction.

[I. Dolgachev, *Mirror symmetry for lattice polarized K3 surfaces*, period description and rank-one families](https://arxiv.org/abs/alg-geom/9502005) · [A. L. Knutsen, Proposition 3.1 and Lemma 3.6](https://arxiv.org/pdf/math/0008169)

### Two projections of the eighth free obstruction

The first all-curvilinear quadratic step beyond the table in §3 is \(q=7,m=8,d=9\). The global free seventh exists. The eighth obstruction is killed by \(I^6\) and its \(I^5\) part is governed by (1),(13). Its pairing vanishes on all of \(H^0(9A)\). At a length-six factor with \(b=w^5\), its \(z^5\)-multiple would be \(429[1/(zw)]\). Formula (15) with \(j=3,h=2\) and \(t_0\le N_0/6\) only guarantees \(\ell M\le 9N_0+3t_0\), while the length-only interpolation threshold is \(8n\). Better control of the lower layers or a geometric evaluation on the actual annihilator could exclude this case. The length-60 example concerns the attempt to iterate full-thickening evaluation universally and leaves open the outcome of the \(q=7\) annihilator evaluation.

One lower projection at this step retains the actual cubic. In the actual quadratic problem use the linear baseline, let \(C_g=[t^3]H_g\), and choose \(r=q-3\) in (7), for \(q\ge3\). The terms with \(l\le q-2\) lie in \(R_g\). The \(q-1\) term gives (10), and the \(q\) term gives \(r!D_F(H_g^q/(G^{q-1}F))/q!\) by one more differentiation at its upper endpoint. Taking the coefficient of degree \(2q-1\) gives the following including the true cubic correction.
\[
 f^{q-3}\Psi_{q+1}=
 \frac{(2q-1)!}{(q+1)!(q-2)!}
   \left[\frac{b^{q-2}C_g}{f g^{q-2}}\right]
 +\frac{(2q)!}{(q+1)!q!}
   \left[\frac{b^q}{f^2 g^{q-1}}\right].                                 \tag{24}
\]
Here \(F=f,G=g\). The first coefficient comes from the single cubic term in \(H_g^{q-1}\), and the second from differentiating its neighbor's leading \(t^{2q}\). Higher free data still occur in the lower layers of \(\Psi\). Equation (24) can also be sheared with \(h=f+\alpha g\) and the same \(C_g\).

For the length-six test write \(h=z+\alpha w^6\) and \(b=hM+w^5B(w)\), with \(B\) a unit for a nonzero socle charge. Since \(b^2=h(hM^2+2Mw^5B)+w^6(w^4B^2)\), the first identity of (21) gives \(C_g=c-2(hM^2+2Mw^5B)/w^6\), where \(c\) is regular and may depend on the chosen decomposition. In particular \(C_g|_{h=0}\) has a pole of order at most one in \(w\). At \(q=7\), the first term of (24) is a simple \(h\)-pole with \(w\)-pole order at most six. In the second term reduce \(b^7\) modulo \(h^2\). Its \(h^0\) and \(h^1\) parts have \(w\)-orders at least \(35\) and \(30\), respectively. Its denominator is \(h^2w^{36}\), giving a double \(h\)-pole with \(w\)-pole at most one and a simple pole with \(w\)-pole at most six. In these particular fractions replacing \(h\) by \(z\) makes no difference to the resulting subspace: \(h-z=\alpha w^6\), and the denominator-change formulas produce classes zero after multiplying out \(w^6\). More formally compare the residues for \((h,w)\) and \((z,w)\) by expanding a test function at \(z=-\alpha w^6\); its constant and linear Taylor terms agree with those at zero to the requisite orders. Polarization now puts \(I^4M\) in the seven-dimensional span of \([1/(zw^j)],1\le j\le6\), and \([1/(z^2w)]\). Together with the \(I^5\)-test this identifies two layers while retaining all lower cubic choices. Comparing \(\ell M\) by the \(j=h=2\) argument applied to this \(I^4M\) still only gives \(36+3\cdot7=57\) at a length-six point, in excess of a uniform eight-per-length budget of \(48\). The quartic information below controls these lower layers more sharply.

### The quartic correction pays the eighth free lift

There is additional information from the *actual* fourth lift, even though it was already paid in §3. We now use it at every curvilinear factor. Write \(D=\ell(R/I)\), \(I=(z,w^D)\), \(g=w^D\). At a quadratic charge take the full representative
\[
 b=zM(z,w)+B(w),\qquad B=w^{D-s}U(w),\quad U(0)\ne0,\quad 1\le s\le D.
\]
Here \(s=\ell(\bar b(R/I))\). Formula (12) through \(q=6\), already established on an all-curvilinear scheme, gives \(D\ge6s\). Since \(b^2=z(zM^2+2MB)+g(B^2/g)\), the first relation of (21) gives \(C_{3,f}=2B^2/(zg)+c\), with arbitrary actual common \(c\in R\). Substitute in its second relation. Before taking supported classes the result divided by five is precisely
\[
 \frac{zM^3+3M^2B}{g^2}-\frac{Mc}{g}
 +\frac1z\left(\frac{MB^2}{g^2}-\frac{Bc}{g}\right)
 -\frac{B^3}{z^2g^2}.                                                     \tag{25}
\]
The first two terms lie in \(R_g\); the last lies in \(R_z\), since \(D\ge3s\). The remaining simple \(z\)-pole vanishes in \(D_R\) because an actual fourth exists. Thus
\[
 M(0,w)U(w)^2-w^s U(w)c(0,w)\ \in (w^{2s}),\qquad M(0,w)\in(w^s).        \tag{26}
\]
Allowing the true cubic is essential here. The congruence holds in the chosen regular ambient coordinates and is applied there to the intrinsic class.

Give \(z,w\) weights \(e=D-2s,1\) respectively, and let \(v_e\) be the minimum weight in a (bounded-denominator Laurent) series. Put \(u_0=D-s\). Equation (26) gives \(v_e(b)\ge u_0\): \(zM(0,w)\) has weight at least \(e+s=u_0\), \(z(M-M(0,w))\) has weight at least \(2e\ge u_0\), and \(B\) has weight \(u_0\). The denominator \(p=zg\) has weight \(2u_0\). For every actual prior coefficient \(C_{j,z},C_{j,g}\) in the normalization of (21), and for the next overlap class, we get
\[
   v_e(C_{j,*})\ge(3-j)u_0,\qquad
   v_e(\text{a Laurent representative of }\Psi_m)\ge(3-m)u_0.            \tag{27}
\]
For the first inequality at \(j=2\) both coefficients equal \(b\). The two parameter expressions are inverses with coefficients \(C_{j,z}/p\) and \(-C_{j,g}/p\). The nonlinear part of the degree-\(j\) inverse coefficient is a polynomial in the earlier coefficients, homogeneous of grade \(j-1\) when a degree-\(i\) coefficient is assigned grade \(i-1\). This follows by replacing the input and output parameter by a simultaneous scalar multiple, or by recursive composition. By induction each monomial has \(v_e\ge-(j-1)u_0\); multiplying by \(p\) gives \((3-j)u_0\). For an existing lift at this degree the Laurent difference is a sum from \(R_z\) and \(R_g\). Split its monomials between these localizations, preserving their weights and bounded pole orders. Every other compatible pair differs by a common regular series. For \(j\ge3\) its nonnegative weight preserves the bound. For the next degree take zero top trials. This proves (27) without any assumption on the actual fourth or later common regular coefficients.

A surviving term \(z^{-i}w^{-j}\) in the supported class at \(m\) then satisfies \(ei+j\le(m-3)u_0\), with \(i,j\ge1\). Its action on test functions reads the coefficient of \(z^{i-1}w^{j-1}\), up to a common unit from line and volume frames, which preserves all the monomial ideals used here. Therefore the class is killed by the ideal \(F_L\) generated by monomials of weight at least
\[
                      L=(m-3)u_0-e .
\]
This includes the exact off-by-one: the largest detectable test weight is \(L-1\). If \(a+b'=L\), then \(F_aF_{b'}M=0\) for \(M=R\Psi\). Perfect duality from (14) gives
\[
  \ell M\le \ell(R/F_a)+\ell(R/F_{b'}),\qquad
  \ell(R/F_c)=\sum_{i\ge0}\max(0,c-ei).                                  \tag{28}
\]
Indeed \(F_aM\) lies in the annihilator of \(F_{b'}\) on \(M\), whose length is \(\ell(M/F_{b'}M)\).

At \(q=7,m=8\) one has \(L=4D-3s\). Choose \(a=\lfloor L/2\rfloor,\ b'=\lceil L/2\rceil\). Because \(D\ge6s\) and \(s\ge1\), both integers lie between \(2e\) and \(3e\): the midpoint exceeds \(2e\) by \(5s/2\) and is below \(3e\) by \(D-9s/2\). Thus each sum in (28) is \(3c-3e\), giving
\[
                         \ell M\le 3L-6e=6D+3s<8D.                        \tag{29}
\]
For a factor with \(\bar b=0\), the fixed free quadratic is represented by a regular parametrization at that point, by the determinant correction in §5. Its first later local departure \(j\), if present, is at least three, so (11) with \(m=8\) gives \(I^2M=0\), and \(\ell M\le2D\) by (14). If there is no such departure the class is already zero there. Summing (29) and these uncharged bounds gives total length strictly less than \(8n\). Degree \(9\) therefore separates the simultaneous exact annihilator by §3. Reciprocity forces every component to vanish and the whole free eighth exists. This now proves \(b^7\in I^6\) on every curvilinear factor of an all-curvilinear \(P\). The length-six test with \(b=w^5\) contradicts its nonzero (1). In this case (29) bounds the actual local length by \(39<48\). Consequently a union of curvilinear factors of lengths at most **six** has all-order regular and embedded motion, as asserted.

### The first quadratic order still unpaid

At \(q=8,m=9\) the coefficient line is \(A^{-10}\), the existing lower order is global, and a charged factor now has \(D\ge7s\). Equations (27)–(28) give \(L=5D-4s\). With the same floor/ceiling split, counting all the nonzero columns gives
\[
                \ell M\le 9D+\max(0,8s-D)\le (64/7)D .                   \tag{30}
\]
To check the count, both cutoffs are at least \(2e\) and at most \(4e\) when \(D\ge7s\). The first three columns contribute \(3L-6e=9D\). The fourth columns together contribute \(\max(0,L-6e)=\max(0,8s-D)\), with the floor and ceiling interpreted before counting each. An uncharged factor satisfies \(I^3M=0\) at this step by its later local starting order, so its length is at most \(4D\). At the first possible length \(D=7,\ s=1\), (28) gives \(30+34=64\), whereas a uniform strict length budget is \(9D=63\). For \(b=w^6\bmod I\), (1) gives \(z^6\Psi_9=1430[1/(zw)]\).

One can identify the divisor class that a remaining failure of the required evaluation would need. Choose a minimally failing subscheme of the actual annihilator scheme. Its length \(l\le(64/7)n\) by (30), so \(100n\ge4(l-1)\). Knutsen's same inequalities with \(d=10\) give a divisor \(D_0=tA\) through this minimal subscheme, with \(l\ge t(10-t)n\) and \(1\le t\le5\). As \(t\ge2\) would cost at least \(16n\), one must have \(t=1\). This condition concerns that minimal subscheme. It need not identify the annihilator at every other factor. We have not excluded this \(|A|\)-curve geometry or shown that the full K3 example in (23) occurs for these actual obstruction data. A further lower-moment restriction on the weighted Artin quotient, or a test on this integral curve, would advance the remaining quadratic case.

## 8. Embedded Hilbert motion, the actual line and the metric

In every all-curvilinear case where §§3–5 and 7 exclude all first failures, start with the actual regular first jet. If a chosen regular prolongation first failed, that order and this very branch would be subject to the preceding residue analysis. Thus there is a compatible sequence of regular mapped jets. For an arbitrary \(\sigma\in H^0(A)\) take local source graphs \(t_i=\epsilon\sigma_i+\cdots\). Extending a compatible graph by one coefficient has a Čech mismatch in \(A\): its last vertical difference transforms by the linear fiber transition. The extra base motion applied to a positive-order graph first contributes one order higher. The vanishing of \(H^1(A)\) corrects the last coefficients. In each ambient chart the base of the resulting map has invertible reduction on \(S\), hence is invertible over the nilpotent base. Its image is an actual flat embedded graph even where \(v\) vanishes on the fiber. This gives a Hilbert formal arc with tangent \(v\sigma\) for every \(\sigma\).

Write the completed local ring of the projective Hilbert scheme minimally as \(\mathbf C[[H^0(N)^\vee]]/\mathfrak a\). Any nonzero relation would have a nonzero initial homogeneous polynomial, which must vanish on all the tangent vectors of these arcs. By (2) they fill \(H^0(N)\), an impossibility over \(\mathbf C\). Hence \(\mathfrak a=0\), giving smoothness and dimension \(2+n/2\) at \([S]\). Formal smoothness now lifts *every* actual embedded finite jet along any small Artin extension, including the user's fixed lower graphs and their arbitrary compatible choices. The proof did not presume that such arbitrary lower embedded choices factor through any preselected free center. An integral component of the reduced projective Hilbert scheme has positive dimension at this point. Taking sufficiently ample hyperplane sections through the smooth point, a projective integral curve through \([S]\) is obtained. The pulled-back universal flat family has smooth integral general members by openness. This yields actual algebraic motion without claiming algebraization of a specified formal arc.

The full fixed-determinant CY4 structure is compatible with this calculation. For a surjection \(\mathcal O_X\to\mathcal O_S\), the ideal-sheaf complex determines the Hilbert germ in the fixed-determinant simple-complex moduli. Bae–Kool–Park identify \(H^1(N)\) with the trace-free symmetric \({\rm Ext}^2_X(I_S,I_S)_0\) by their map (82). From (2), \(H^1(N)\simeq H^0(P,A^{-1}|_P)\), and the Koszul trace pairing is \(\pm{\rm Tr}_P(uv)\), using \(\omega_P=A^{-2}|_P\) and the two determinant lifts on \(D(f),D(g)\). The entire finite algebra participates. In the regular-failure calculation the leading embedded direction is \(\beta_k\sigma^k\), by substituting the graph into its regular mismatch. The global free torsor \(e_m\) is a different class with different degree. No claim above replaces the full CY4 pairing by a chosen socle summand or deduces a vector-valued identity merely from its symmetric square.

[Y. Bae, M. Kool and H. Park, *Counting surfaces on Calabi–Yau 4-folds I*, Theorem 3.19 and Proposition 4.24](https://arxiv.org/html/2208.09474v2)

For the numerical application suppose additionally that \(\rho(X)=2,\ q(X)=0\), that \(H\) is very ample, and \(L\) is Cartier with nonzero nef class \(\ell=c_1(L)\) of numerical dimension two, \(L|_S\equiv0\). On a K3 this restriction is trivial by Riemann–Roch and positivity against the polarization. Pull back the Hilbert curve and its family. The general smooth surfaces have \(L H[S_t]=0\) by constancy, so \(L|_{S_t}\equiv0\) by nefness and the surface Hodge index theorem. The incidence component has dimension three and its image is an integral divisor \(D_X\): a surface cannot contain infinitely many distinct closed integral surfaces of the same dimension. On a smooth projective resolution of the incidence component write \(M\) for the pullback of \(L\), \(F_0\) for a general fiber divisor and \(H'\) for an ample class. One has \(F_0^2H'=M F_0 H'=0\), \(M^2H'\ge0\), with \(F_0\ne0\) nef. Hodge index in dimension three then gives \(M\equiv s F_0\). Generically finite pushforward to \(D_X\) yields \(\ell^2 HD_X=0\). The kernel of this functional on \(N^1(X)_{\mathbf R}\) is \(\mathbf R\ell\), as \(\ell^2H^2>0,\ \ell^3H=0\) and the Picard number is two. Hence \(D_X\) is a positive rational multiple of \(L\) numerically, by positivity of \(H^3\) on each and rationality of the intersections. A numerically trivial line on this \(q(X)=0\) fourfold is torsion. Clearing denominator and torsion gives \(H^0(X,L^e)\ne0\) for some \(e>0\). This is classwise linear nonvanishing in the specified rank-two branch.

For the separate metric assertion let \(T_{\min}\) be the specified positive current with minimal singularities in \(\ell\). At a finite level assume that the actual multiplier ideal \(J_a=\mathcal I(aT_{\min})\) is primary at the generic point of \(S\), with
\[
 l_a={\rm ord}_S J_a>5H^2[S]/(A\cdot H|_S),\qquad
 \mathfrak m_{\eta_S}^{\,b_a}\subset (J_a)_{\eta_S}.
\]
Positive generic Lelong number on this \(S\) and absence of a positive divisorial component through \(S\) suffice at large \(a\). Indeed integrability on blowing up the smooth surface with discrepancy one gives \(l_a+2>a\nu(T_{\min},S)\). Zero generic Lelong number on a divisor gives the unit ideal at its generic point at each fixed level. A proper localized ideal with no height-one support in this regular local surface is primary to its maximal ideal.

Nadel vanishing with the added smooth positive \((5-i)H\) for \(1\le i\le4\) makes \(J_a(aL+5H)\) zero-regular with respect to \(H\), hence globally generated. On a global free jet over \(U\), the pullback of a generator vanishes to order at least \(l_a\) generically, since \(\mathfrak m_{\eta_S}\) maps to \((t)\). A first nonzero coefficient of degree \(j\) is a section over \(U\) of \(5H|_S-jA\), because \(L|_S\) is trivial. It extends over the punctures and its ample degree is strictly negative for \(j\ge l_a\). All the generators therefore vanish on the free jet. Its order \(s\) must satisfy \(s+1\le b_a\), since the image of \(\mathfrak m_{\eta_S}^{b_a}\) otherwise contains nonzero \(t^{b_a}\). In the present Picard-generator setting **any** first failed order \(k\ge3\), even at other Artin types, admits every global free order by §4 and is incompatible with this fixed actual metric level. The same holds in every all-order regular case. If the fixed level exists in the remaining quadratic case, the global sixth in general gives \(b_a\ge7\), and the all-curvilinear global eighth gives \(b_a\ge9\). These restrictions require the actual metric or the stated actual level. No such positivity is inferred merely from an arbitrary normal bundle.

[A. Nadel, *Multiplier ideal sheaves and Kähler–Einstein metrics of positive scalar curvature*](https://annals.math.princeton.edu/1990/132-3/p04)

## 9. Scope and reproducibility

The intrinsic Picard generator and its positivity, the finite normal-zero scheme, the global lifting torsors and, when invoked, the actual minimal metric are hypotheses with distinct roles. Intrinsic higher Picard number, non-nef saturated normals, first quadratic charges on sufficiently long clusters outside §5, and integrally closed versus non-integrally-closed normal ideals remain significant geometric obligations. A higher-order square-square charge requires additional lower moment information. We have made no assertion that the numerical assumptions producing the particular K3 or the metric are automatic.

The parent question remains the nef and effective movable ordinary rational polyhedral domains for the actual numerical groups, and both unmarked minimal-model and contraction finiteness assertions, in all dimensions, absolutely and relatively for projective surjective klt Calabi–Yau pairs. These computations do not construct those domains or establish the two general finiteness assertions. Effective versus rational-hull cones, weak versus ordinary stabilizer conditions, generic-fiber descent, nonconnected fibers, coefficient-preserving groups and the Cartier representation on non-\(\mathbf Q\)-factorial spaces retain the original formulation obligations.

[Z. Li, *On the relative Morrison–Kawamata cone conjecture (II)*, 2023 v1, Conjecture 1.1](https://arxiv.org/html/2309.04673v1)

The companion program reconstructs the curved reverse graph by coefficientwise direct substitution, separately evaluates (6) and its integral moment, and checks (22) and (25) by exact symbolic Laurent arithmetic. It also verifies (24) in degrees through \(q=8\) and the integer counts (29)–(30) for \(D\le100\). The rational examples use \(a=2t+3t^2-t^3,\ c=3t-2t^2+t^3,\ H_g=t^k(5+7t-11t^2+13t^3)\). The checked critical ranges were \(q=2,\ldots,6\) for \(k=2\), \(2,\ldots,5\) for \(k=3\), and \(2,\ldots,4\) for \(k=4\). These finite comparisons check signs and constants. Equations (7)–(13), (17), and the stagewise global tests supply the proofs.

[Reproducible exact checks](round013-moment-check.py)

Project inputs were the root and line instructions, runtime and workflow, the original mission and exact definitions, the obstacle packet, the independent journal and the independent I11–I12 bearing calculations. I10, I11 and I12 hashes match the dispatch. I12 has 49,472 bytes and SHA-256 9b78278903864cc6228a4758161495dd8433ff980fe2a15ec62490d0983791b2. Its scheduled separate audit is independent of this round. The obstacle packet SHA-256 is 4154d955f2d9199181ab9b47af71d64bfbf1d8da17101a56a5587d0a28c6eb16, the dispatch SHA-256 is fd3c370663ca6c86b3fe5e8d60796106358fd3329f5de32f43bed55debb14320, and the pre-round journal is 35,268 bytes with SHA-256 0359e67a7b915fb28c5423c091072780ded39f60bc92753f2faf32457bbd8ff0. Procedural discovery exposed unrelated filenames only. The full packet, informed lines, other Boss proofs, registry, canonical solution packets and credentials were not read. Main alone handles publication.

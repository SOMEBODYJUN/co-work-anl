# Round 023 · All earlier moving centers on the colength-five puncture

This is a fresh independent worker's author candidate. The complete arbitrary-dimensional absolute and relative Morrison–Kawamata A+B+C problem remains open.

**Local result.** Put \(R=\mathbb C[[x,y]],\ f=xy,\ g=x^2-y^3\). For each \(k\ge3\) there is a computable finite integer \(M(k)\) such that a nonzero degree-\(k\) determinant residue cannot persist through actual embedded order \(M(k)\) on the puncture. This holds for every specified regular mapped jet through \(k-1\), with arbitrary coefficients in \(R\), moving source base and all subsequent chart choices. Section 7 gives a terminating finite-polynomial search for an upper index. No numerical value for its output is asserted. The new argument excludes *every* earlier Newton face. The balanced termination uses the precise independent I21 candidate, with different arguments depending on whether \(5\mid k-1\) or \(5\nmid k-1\).

In particular, the unrestricted quintic at the first \(x\)-moving face has integral gap seven. Twelve consecutive positive endpoint indices, \(10\le q\le21\), suffice at this face. Arbitrary lower choices, including the forced reverse-chart correction, contribute to its interpolation polynomial. A separate original-equation inverse computes the final quintic coefficient at both possible balanced scalars. An actual local quintic example extends through order 20, and fails at 21. The least unrestricted quintic exclusion index is in \([21,M(5)]\). The lower endpoint is sharp for the specified balanced problem.

## 1. Actual overlap, first face and scope of the predecessor challenge

In a completed smooth surface in a smooth fourfold, a change of regular surface parameters and an invertible normal frame realize the exact indicated ideal as this generator pair. Use the two ambient base coordinates as source coordinates on each chart by inversion of their central restriction. A regular trial \((a(t),d(t))\) agrees with the *given* lower map. Write \(F=a',G=d'\). On \(D(f),D(g)\) respectively the normalized images are \((a,d+H_f/F)\), \((a-H_g/G,d)\), in their own parameters, with \(H_f,H_g=O(t^k)\). Changing a trial coefficient of degree at least \(k\) does not replace the lower map. In the overlap the unique first-coordinate inverse yields
\[
 H_f=H_g+\sum_{j\ge2}{F\over j!}(F^{-1}\partial_t)^{j-1}
                  \left({H_g^j\over FG^{j-1}}\right).                  \tag{1}
\]
This is one-variable formal inversion in \(a(t)\). Each nonlinear term starts in ordinary degree \(j(k-1)+1\). The module basis of the surface over \(\mathbb C[[f,g]]\) is \(1,x,y,y^2,x^2\), from \(xy=f,y^3=x^2-g,x^3=gx+fy^2\) and the length-five central regular sequence. Its mixed Laurent terms have negative exponents of both generators. Their vanishing is necessary and sufficient for the ordinary-degree chart split. The reverse numerator takes the *negative* of the pure \(g\)-pole part of the nonlinear difference, plus any common regular input \(Q_m\). This describes actual locally normalized maps and the unique reparametrization on the specified puncture. [I21, actual charts](round021.md) · [Gessel, Lagrange inversion](https://arxiv.org/abs/1609.05988)

Here and below a local formal chart is a compatible system of such coefficients on its own open. It supplies neither a global projective fourfold nor a geometric point of the original Hilbert scheme. The finite extraction and the projective statements have separate arguments.

To see the endpoint normalization, multiply (1) by \((a(T)-a(t))^{q-2}\) and integrate in \(t\), for an integer \(q\ge2\). Use \(du=Fdt\) and integrate by parts. Terms of index below \(q\) are single-chart integrals. At indices \(q+j\), after canceling the common factor \((q-2)!/q!\), the exact upper endpoints are
\[
 {1\over(q+1)\cdots(q+j)}
 (F^{-1}D)^j\left({H_g^{q+j}\over F G^{q+j-1}}\right),\qquad j\ge0.    \tag{2}
\]
The empty product is one. The \(q-2\) derivatives of the kernel and the final endpoint evaluation account for the factor. Lower endpoints vanish by the original ordinary order of \(H_g\). All equalities with a finite input are obtained in nilpotent \(T\)-cuts before any specialization. The same test holds under a **constant target shear** of the two normalized ambient functions, \((a,d)\mapsto(a+\eta d,d)\), replacing \(F\) by \(F+\eta G\) in (2). The reverse numerator stays fixed. On the new first open use its invertible first-coordinate derivative to normalize the given glued images. The two original opens cover it. This also works after the two target coordinates have been rescaled by their own weights.

The lowest ordinary moment gives \([t^k]H_g=b_0\) with \(b_0^q\in(f,g)^{q-1}\). For completeness the kernel of a fraction with denominator \((f+\eta g)g^{q-1}\) is \((f+\eta g,g^{q-1})\), by cancellation for a regular sequence. The initial form of an element of their intersection of ideal degree less than \(q-1\) would be divisible by every linear form \(U+\eta V\) in \((R/(f,g))[U,V]\). Interpolation gives zero. For \(q=4\), restriction to the two axes leaves only \(\mu y^3\) modulo \((f,g)\). If \(\mu=0\) the component already vanishes. Otherwise choose the *new* degree of the trial to get \(b_0=\mu y^3\) exactly. At each later degree choose the scalar coefficient of \(d(t)\) to remove the transverse-weight-five monomial \(f\) from \(Q_m\). In both chart normalizations that trial change shifts the degree-\(m\) numerator by \(-f\lambda_m\). It changes \(G\) at degree \(m-1\), and this entire change is retained. This triangular choice does not change the actual chart pair. The positive weights used here are 3 and 2 on \(x,y\).

Write \(r=k-1\). Give \(x,y,t\) weights \(3h,2h,1\), and divide the target coordinates by weights \(5h+1,6h+1\) and the determinants by \(11h+1\). The central charge has excess \(r-5h\). A derivative term of base weight \(w\) at \(t^i\) can first tie at \(i/(5-w)\) or \(i/(6-w)\); a later common regular term at \(t^m\) can first tie at \((m-k)/(6-w)\). Only positive denominators count. There are finitely many slopes before \(h=r/5\). At the first actual tie \(h=m_0/n_0\) in lowest terms use integral weights \((3m_0,2m_0,n_0)\) on \(x,y,T\), scaling parameter \(\epsilon\), and positive gap \(\Delta=n_0r-5m_0\). Ordinary induction in (1), using the weight-preserving fixed-generator split, makes the two first numerator coefficients equal to \(T^k P\) at \(\epsilon^\Delta\). The top transverse form of \(P\) is \(\mu y^3\) and both derivative symbols have their original top transverse forms.

The sixth leading moment puts \(P(x,y,1)^6\) in the fifth power of the two dehomogenized derivative symbols' ideal. This passage is justified before dehomogenization. The central regular sequence lifts over \(T\), and \(T\) is a nonzerodivisor modulo each power by the free associated graded of a complete intersection. Modulo \(T^l\), the sheared simple-fraction test and interpolation first give \(T^{6k}P^6\) in the fifth power plus \((T^l)\). Cancel \(T^{6k}\) there and recover the finite homogeneous piece of weight \(36h\) in the original rational grading when \(l-6k>36h\). Then set \(T=1\). A finite actual order \(M+5\ge6k+36h\) suffices. This is separate from the higher endpoint extraction in §3.

The top ideal of these dehomogenized derivatives in transverse weight is \((xy,x^2-y^3)\). Indeed a cancellation of the two leading multiples is a multiple of the Koszul syzygy and can be removed by subtracting the actual two-generator syzygy until weights descend. Thus there is length five, and \(P\) has nonzero residue by its top form. On a curvilinear factor of length \(D\le5\), a surviving residue of order \(j<D\) in coordinates with ideal \((u,v^D)\) would give \(6j\ge5D\), impossible. At some charged point both derivatives therefore have zero value and zero gradient.

The first derivative before centering is \(xy+s y^2+v x+\beta y+\gamma\). Its unique critical point and zero value give, *homogeneously over the original* \(T\)-base,
\[
 X=x+s(T)y+u(T),\quad Y=y+v(T),\quad f_0=XY,\qquad
 g_0=X^2-Y^3+a(T)Y^2+B(T)XY.                                          \tag{3}
\]
Here \(s,B\) are scalar multiples of \(T^h\), \(u\) of \(T^{3h}\), and \(v,a\) of \(T^{2h}\); a nonintegral exponent means the coefficient is absent. The zero gradient and value of the second symbol at the critical point remove its two linear terms and constant. These lists exhaust weights below five and six. The polynomial \(P\) has no \(XY\) term after translation because its weight-five input was removed and all remaining proper lower terms are combinations of \(1,y,x,y^2\). On \(Y=0\) the power condition forces it to vanish to order two, so its affine restriction is zero. On \(X=0\) the restrictions at the roots of \(Y^2(Y-a)\) force the full multiplicities, since each is at most three. With \(L=\mu T^k\) the leading numerator is exactly \(Lb\), where
\[
                         b=Y^3-aY^2.                                   \tag{4}
\]
For \(a\ne0\), the length-four node and the other reduced point \((0,a)\) both participated in this inference. For \(a=0\) the generic central scheme still has length five at the single point. At \(T=0\) both cases recover the original nonreduced fiber. Formula (3) is a passive polynomial coordinate change of determinant one, preserving every finite cut. In the new coordinates differentiation at fixed original base is
\[
 D=\partial_T+(w+\dot sY)\partial_X+W\partial_Y,\quad
                  w=\dot u-\dot s v,\quad W=\dot v.                    \tag{5}
\]
Dots differentiate in \(T\). No time-dependent target shear has been taken.

As an independent challenge to I22, the new proof below replaces its quartic pre-gap and split-branch eliminations with all-index interpolation. Its finite-Laurent argument uses moving generators over the original \(T\)-base, as does §3; simply substituting a generic \(T\) in a finite Artin ring would fail this step. The prior checker/certificate were replayed, and the new checker separately inverts the original implicit quartic equation at terminal \(r=3\). These are bearing-step checks. They do not constitute a nonauthor approval of every assertion of I21 or I22. [I22, fixed quartic candidate](round022.md)

## 2. A finite interpolation lemma for the endpoint index

Let \(K\) be a characteristic-zero field (in the application a finite extension of \(\mathbb C(T)\)). At a node take formal parameters \(u_1,v_1\) in which the leading first denominator is \(f_*=\text{unit}\cdot u_1v_1\). The leading second denominator \(g_0\) restricts to a nonzero series on each branch. For a regular multiplier \(m\) define the difference
\[
 \Lambda_m(R)=
 [v_1^{-1}][u_1^{-1}](mR)-
 [u_1^{-1}][v_1^{-1}](mR).                                              \tag{6}
\]
The first operation expands in \(K((v_1))((u_1))\); the second takes the other order. Every single-chart term is killed. On the first chart the two Laurent expansions of a series divided by a fixed power of \(u_1v_1\) have identical coefficient. On the second chart the inner variable has nonnegative order, since the second generator restricts nontrivially to each branch. This test uses the *actual* opens \(D(f_*),D(g_0)\). The branches only define a functional on their quotient.

Normalize \(H_g=\epsilon^\Delta L N\), write \(R_\epsilon=N/G\), \(z=R_0=b/g_0\), \(Q_\epsilon=F^{-1}D\), and fix a positive integer \(s_0\) (only 1 and 2 will be used). Here \(F\) may already be the sheared normalized derivative. In (2) extract scaling order \((q+s_0)\Delta\). Multiply by \(L^{-q}(q+1)\cdots(q+s_0)\). The resulting expression, before applying (6), is the finite sum
\[
 \sum_{j=0}^{s_0}\!\left(\prod_{i=j+1}^{s_0}(q+i)\right)
 L^{-q}[\epsilon^{(s_0-j)\Delta}]Q_\epsilon^j
 \left((G/F)(L R_\epsilon)^{q+j}\right).                               \tag{7}
\]
For every positive \(q\ge2\) for which these realized endpoint equations are recovered, (6) kills (7). The expression includes every regular correction, every forced one-chart coefficient of \(N\), and every product of them in the stated index range.

**Finite-index lemma.** Suppose on each branch the inner-variable order of \(z\) is positive, or is zero with outer-variable restriction of nonnegative order. A branch of the latter kind with nonzero outer constant \(\rho\) is called active in this paragraph. For fixed finite coefficients in (7) and fixed \(m\), one can compute \(Q_*\) and integers \(d_\rho\) such that for \(q\ge Q_*\), (6) of (7) is
\[
                  \sum_{\rho}\rho^q P_\rho(q),\qquad \deg P_\rho\le d_\rho .
                                                                            \tag{8}
\]
The sum is indexed by the *distinct nonzero* constants. If it vanishes at \(\sum_\rho(d_\rho+1)\) consecutive integers in this range, each \(P_\rho\) vanishes identically. If an active branch has a constant distinct from all other active branches, then, in the corresponding order of extraction,
\[
              [v_1^{-1}][u_1^{-1}]\,m\,(f_*^{-1}D)^{s_0}(g_0/f_*)=0.    \tag{9}
\]
For the opposite branch exchange the two coefficient operations. With colliding nonzero constants only their signed *combined* polynomial is forced to vanish. No branch with zero constant is evaluated at a negative integer.

Here is an algorithm and proof. Expand each indicated finite \(\epsilon\)-coefficient by binomial multiplication and Leibniz differentiation. After taking out \(z^q\) every summand is \(p(q)Cz^q\) with \(p\in K[q]\) and fixed rational/formal Laurent coefficient \(C\) independent of \(q\); incorporate \(m\) in \(C\). Divisions by the nonzero rational \(z\) in arranging this expression are made in the iterated Laurent field. Each positive \(\epsilon\) input consumes an index, so only finitely many coefficients and binomial factors occur. The products in (7) are the *only* factorial ratios. Derivatives of \(L\) or \(z\) create polynomial factors in \(q\).

Take the first orientation and abbreviate \(u_1,v_1\) by \(u,v\). If \(\operatorname{ord}_u z>0\), this summand is zero once \(q\operatorname{ord}_u z+\operatorname{ord}_u C\ge0\). Otherwise write \(h(v)=z(0,v)\ne0\), \(e=z/h-1\in uK((v))[[u]]\). To get the inner residue, retain only \(0\le i\le n=-1-\operatorname{ord}_u C\); if \(n<0\) there is no contribution. Write \(c_i(v)=[u^{-1}]Ce^i\) and discard zero terms. When \(\operatorname{ord}_v h>0\), it suffices that \(q\operatorname{ord}_v h+\operatorname{ord}_v c_i\ge0\) for every retained \(i\). When \(\operatorname{ord}_v h=0\), let \(\rho=h(0)\ne0\). In this case the oriented expression, for all integer \(q\) for which one uses its unit expansion, is
\[
 \rho^q p(q)\sum_{i=0}^{n}\binom qi
 \sum_{j=0}^{-1-\operatorname{ord}_v c_i}\binom qj
       [v^{-1}]c_i(h/\rho-1)^j.                                        \tag{10}
\]
An empty inner sum contributes zero. This supplies the stated degree bound, for example by taking the maximum of \(\deg p+i+j\). The same computation with exchanged parameters covers the other branch. In our applications all coordinate series come from a quadratic equation with explicitly simple roots, so every nonzero leading order here is available by rational arithmetic or finite Taylor expansion. More generally any certified lower bounds for these finitely many orders give safe cutoffs without deciding whether a series is zero.

Let \(E\) be forward shift of the integer index. The monic recurrence \(\prod_\rho(E-\rho)^{d_\rho+1}\) kills (8) and has nonzero constant term, so a block of the stated length propagates forward and backward. Exponential polynomials of distinct nonzero rates are independent. Apply the annihilators of the other rates: on the remaining polynomial space each \(E-\sigma\) for \(\sigma\ne\rho\) is invertible by its nonzero diagonal \(\rho-\sigma\). This proves polynomialwise vanishing. On a lone active branch (10) evaluated at \(q=-s_0\) agrees with the actual formal expansion of the *unit* power there, since both truncations were finite binomial identities. Every \(j<s_0\) in (7) has the explicit factor \(q+s_0\). For \(j=s_0\), the \(\epsilon\)-index is zero and the power \((Lz)^{q+s_0}\) becomes one, including inside the derivatives. What remains is \(L^{s_0}(f_*^{-1}D)^{s_0}(g_0/f_*)\), legitimately divided by the nonzero \(L^{s_0}\) in the generic field. This proves (9). It explains both the choice of negative index and why it creates no negative-degree geometric moment or evaluation of a factorial at a pole.

## 3. Recovering the unlocalized identities and the gap-seven block

We first apply §2 to a putative full compatible original ordinary chart pair. The separate algebraic argument in §7 turns its exclusion into a uniform finite test for arbitrary specified earlier power series. The intermediate specialization below also gives a direct finite test at the requested quintic face.

In (3), \(C=\mathbb C[T,X,Y]\) is free on \(1,X,Y,Y^2,X^2\) over \(\mathbb C[T,f_0,g_0]\). For spanning use \(XY=f_0\), \(Y^3=X^2+aY^2+Bf_0-g_0\), \(X^3=(g_0-Bf_0)X+f_0Y^2-af_0Y\). Each replacement reduces mixed exponents or total transverse degree. For independence, divide a proposed relation by its common \(T\)-power and reduce modulo \(T\), where the central free basis is independent. The same module basis works over \(\mathbb C[T,f_0+\eta g_0,g_0]\), which is the very same polynomial ring. In particular splitting in each specified pair commutes with all finite \(T\)-cuts, even when the sheared first generator is inhomogeneous.

At normalized scaling index \(j\ge1\), reconstruct homogeneous chart coefficients of total weight \(11m_0+n_0+j\) from (1), first over the unsheared ring. If earlier coefficients have denominator exponent at most \(P_i=10^i i!\) in either generator, the nonlinear difference has each exponent bounded by \(jP_{j-1}+3j\le P_j\) for \(j\ge2\). There are at most \(j\) numerator factors, all of earlier index, since \(\Delta\ge1\). Denominator corrections of total index \(v\) contribute at most \(v+j\) powers to either denominator before differentiations, and there are at most \(j-1\) differentiations in any summand. The repeated uncorrected inverse first-generator factors are included in \(v+j\): writing the \(\ell\)-summand as \(D(F^{-1}D)^{\ell-2}(H^\ell/(FG^{\ell-1}))/\ell!\) uses \(\ell-1\) such factors. Free-basis reduction introduces only nonnegative generator powers. At index one the contribution, if present, is regular. In the unsheared homogeneous split each monomial \(T^d e f_0^v g_0^w\) at that coefficient satisfies
\[
            n_0d\le 11m_0+n_0+j+11m_0P_j.                              \tag{11}
\]
At every finite \(T\)-cut the central and translated opens agree because the changes are \(T\)-divisible. Thus the actual mixed terms vanish at all available precisions; the reverse pure \(g_0\)-pole part is prescribed and the remainder common regular. Its weight is fixed and positive, so this remainder is polynomial as well. For finite ordinary order \(M\), the reconstruction through index \(j\) agrees through \(T^{M-j}\) whenever (11) and the corresponding earlier bounds lie below that cut. Indeed an earlier index \(i\) in an \(\ell\)-term satisfies \(i\le j-(\ell-1)\), which pays the loss of \(\ell-1\) ordinary differentiations. With all ordinary orders this proves the exact rational coefficient at every fixed \(j\).

For (7), apply the integrated identity and, when needed, the constant shear **modulo the finite cuts** first. Once its finitely many positive \(q\) and \(\epsilon\)-indices have been chosen, its upper endpoints are rational polynomial expressions with bounded denominator powers in \(f_0+\eta g_0,g_0\). Multiply by the common denominators and split in the indicated polynomial basis. If their mixed coefficients vanish at every \(T\)-cut, each is the zero polynomial. This argument also works if the first basis generator has changed weight under shear. Only now pass to \(K=\mathbb C(T)\), complete transversely at the node and, if necessary, extend \(K\) to split the two tangent lines. It is never necessary to claim that an integral of a single-chart rational function is rational after moving the center. The single-chart integral is used in the nilpotent ordinary cuts. The upper endpoint whose mixed coefficients are extracted is rational.

For the quintic face \(h=1/3\), (3) has only \(X=x+pT,Y=y\), with no \(a,s,B,v\). Here \(\Delta=7,L=\mu T^5,b=Y^3\), and use \(m=Y\) in (6). Take \(s_0=1\). The regular part of the endpoint is
\[
 (q+1)[\epsilon^7]N^q/(FG^{q-1}).
\]
The coefficients of \(N\) before seven are common regular. At seven its forced reverse coefficient is the pure \(g\)-pole part of \(-D(L^2fY/g)/(2L)\), from \(b^2/(fg)=fY/g-b/f\). It has at most two \(g\)-poles and no \(f\)-pole, in addition to its unrestricted common input. After factoring \(z^q=(Y^3/g)^q\), the expansion choosing \(l\) first-denominator corrections, \(m_1\) second-denominator corrections and \(n\) positive numerator factors has \(l+m_1+n\le7\), \(f\)-denominator exponent at most \(1+l\le8\), and \(b\)-denominator exponent at most \(n\le7\). Its polynomial in \(q\) has degree at most \(1+m_1+n\le8\). In the \(Y\)-inner expansion \(g\) has order zero and \(z\) has order three, so \(3q-8-21\ge0\) for \(q\ge10\) kills that residue. In the \(X\)-inner expansion
\[
               z^q=(-1)^q(1-X^2/Y^3)^{-q}.
\]
At most seven further powers of \(X\) can enter the residue, hence its degree in \(q\) increases by at most three. The first-next-endpoint term in (7), including derivatives of \(L\), has at most three \(f\)-poles and polynomial degree at most one before this expansion; the same bounds cover it. Degree 11 is therefore a uniform bound including every gap-seven product. The twelve positive indices \(10,\ldots,21\) suffice. At \(q=-1\) the surviving \(Y\)-weighted \(X\)-first residue of \(Q_0(g/f)\) is \(p\). Thus \(p=0\). The quartic has the same interpolation mechanism with its smaller gap. The checker also verifies the twelve rational evaluation weights exactly.

For a concrete *actual* ordinary cut in this quintic first-face test, \(M_x=10^6P_{200}\) suffices. The largest normalized scaling index is \((21+1)7=154\). Bound (11), with \((m_0,n_0)=(1,3)\), is far below \(M_x-154\). In an upper endpoint through this index there are at most 22 numerator factors, each exponent bounded by \(P_{154}\). Accounting also for positive-index inverse corrections, at most one derivative in the two retained endpoints and the central denominators gives each exponent below \(22P_{154}+400<P_{200}\). Before dividing by the generic \(L^q\), its total homogeneous weight is \(8q+1+j\) at index \(j\le154\), hence at most 323. Each \(T\)-exponent in the mixed projection is then at most \((323+11P_{200})/3\), below the available cut including differentiations. The other upper endpoints are of higher scaling order. This gives the exact positive-index identities used in this test before inverting \(T\). This numerical bound is for the \(h=1/3\) face; §7 gives the uniform order covering all faces.

## 4. Exhaustion of the primary centers in every gap

Use (3)–(5) in the *unsheared* orientation. On \(X=0\), the restriction of \(z=b/g_0\) is exactly \(-1\) in \(K((Y))\), for both values of the split parameter. On \(Y=0\), its inner order is positive. Only the first branch is active. Consequently (9) holds for all monomial multipliers, at \(s_0=1,2\). Here the functions tested at the negative index have only powers of \(XY\) as denominators. Their doubly negative Laurent coefficients must each vanish, by choosing the complementary multiplier in (9).

Write \(Q=(XY)^{-1}D\). Since \(g_0/f_0=X/Y+(aY-Y^2)/X+B\), direct differentiation gives the complete doubly negative part
\[
          [Q(g_0/f_0)]_{--}=
        {w\over XY^2}+{\dot s+\dot B\over XY}+{aW\over X^2Y}.           \tag{12}
\]
In particular \(w=0,\ \dot B=-\dot s,\ aW=0\). If \(a\ne0\) this already gives \(W=0\). If \(a=0\), at these identities the entire first derivative is
\[
              Q(g_0/f_0)=-W/Y^3-2W/X^2+\dot sY^2/X^3.
\]
Its second derivative has doubly negative part
\[
 [Q^2(g_0/f_0)]_{--}=
   {3W^2\over XY^5}-{\dot W\over XY^4}-{2\dot W\over X^3Y}.             \tag{13}
\]
Thus \(W=0\) also in the unsplit case. This explains exactly why the first derivative alone cannot exclude an unsplit moving \(Y\)-center. Every shift is \(T\)-divisible, so \(v=0\), then \(u=0\) from \(w=0\), and \(B=-s\).

Return to the original transverse variables \(x,y\), now with \(X=x+s y,\ Y=y\) and \(D=\partial_T\) at fixed \(x,y\). The entire remaining family of leading symbols is
\[
 F_0=yX,\qquad G_0=xX-y^3+a y^2,\qquad b=y^3-a y^2.                    \tag{14}
\]
When \(h\notin\mathbb Z\) one already has \(s=B=0\). For integral slopes this shear slot is genuine and (12) alone allows its motion. We next treat both the split parameter and this residual slot.

### The length-four node with its additional reduced point

Assume \(a\ne0\) in \(K\). Choose an ordinary constant \(\eta\ne0\) for which the two roots \(\lambda,\lambda'\) of
\[
               \eta t^2+d t+\eta a=0,\qquad d=1-\eta s,                 \tag{15}
\]
are distinct. All but finitely many complex constants are admissible: the discriminant as a polynomial in \(\eta\) has constant term one. Neither root is zero. The sheared first denominator \(F_*=F_0+\eta G_0\) is an ordinary transverse node at zero. Indeed, in \(X,y\) coordinates it is \(\eta X^2+dXy+\eta(a-y)y^2\). Each simple root of its tangent quadratic lifts uniquely to a power series \(\lambda_i(y)\) by its nonzero derivative. The factors \(X-\lambda_i(y)y\) give regular coordinates after adjoining the roots in \(K\). No inversion in the original finite Artin ring, and no shear depending on \(T\), is involved.

On a branch \(F_*=0\), \(G_0=-yX/\eta\). Therefore the two constants of \(b/G_0\) in the orders in §2 are \(\rho_i=\eta a/\lambda_i\). They are nonzero and distinct. In particular, (9) at \(s_0=1\) applies to either branch individually. At fixed original \(x,y\),
\[
 (F_*^{-1}D)(G_0/F_*)=
 {\dot G_0F_0-G_0\dot F_0\over F_*^3}
 ={y^3(\dot a X-a\dot s y+\dot s y^2)\over F_*^3}.                    \tag{16}
\]
The initial transverse degree is at least \(-2\). A nonzero doubly negative coefficient in degree \(-2\) comes entirely from the displayed tangent denominator and the degree-four piece of the numerator. Higher-order coordinate changes make no contribution to that lowest coefficient. One can calculate it as the residue at \(t=\lambda\) of
\[
             {\dot a t-a\dot s\over
                       \eta^3(t-\lambda)^3(t-\lambda')^3}\,dt.
\]
To verify this criterion, for a homogeneous function of degree \(-2\) take \(u=X-\lambda y,\ v=X-\lambda' y\). The doubly negative coefficient is the coefficient of \(u^{-1}v^{-1}\). In the chart \(t=X/y\), its residue at \(\lambda\) is that coefficient times a nonzero constant. Every Laurent monomial \(u^i v^{-2-i}\) with \(i\ne-1\) yields an exact differential of a power of \((t-\lambda)/(t-\lambda')\), and has zero residue. The scalar Jacobian from \(X,y\) is nonzero. The use of the full cubic before this lowest-degree test keeps the remote simple branch in (4).

Two derivatives at the triple pole yield
\[
 {3\{\dot a(\lambda+\lambda')-2a\dot s\}
       \over \eta^3(\lambda-\lambda')^5}=0.
\]
The root sum in (15) gives \(\dot a(1-\eta s)+2\eta a\dot s=0\). This holds for all admissible constant shears. Its constant coefficient is \(\dot a\), so \(\dot a=0\), incompatible with \(a=A T^{2h}\ne0\) and \(h>0\) in characteristic zero. The branch \(A=0\) requires a different test, given next. When \(A\ne0\) no denominator was divided by a special value at the original fiber \(T=0\).

### The residual source shear in the unsplit case

Take \(a=0\) and \(\eta\ne0\) with \(d=1-\eta s\ne0\). Set \(U=x+s y,V=y+\eta x\), so \(y=(V-\eta U)/d\) and
\[
              F_*=UV-\eta y^3,\qquad b=y^3.
\]
Its two smooth transverse formal branches have tangents \(U,V\). For instance in \(U,y\) they come from the two distinct roots of \(\eta t^2+dt-\eta y=0\) at zero. The actual coordinate factors equal their respective tangent linear forms up to units and terms of order two; the constants can be chosen to give the indicated linear parts. On \(F_*=0\), \(G_0=-yU/\eta\) and the relation gives \(b/G_0=-V/y\). On the \(U\)-tangent branch this has nonzero constant \(-d\); on the \(V\)-tangent branch it has positive outer order. Thus (9) applies to the first branch individually. The possible indices where the other branch has a nonzero finite residue are excluded by the threshold in §2. There is no substitution of \(q=-2\) on that branch.

At \(s_0=2\), the exact derivative in (16) gives the initial transverse degree \(-3\) with expression
\[
           {\ddot s\,y^5\over U^4V^4}
                      -{3\dot s^2 y^6\over U^5V^4}.                     \tag{17}
\]
Indeed the full first derivative is \(\dot s y^5/F_*^3\), and \(\dot F_*=\dot s yV\). Multipliers with initial forms \(U,V\) reduce (9) to the two degree-\(-3\) mixed coefficients. Higher terms in the exact node parameters have strictly higher degree. Substituting the linear expression for \(y\) into (17) gives
\[
 \begin{array}{c|c}
 U^{-2}V^{-1} & 10\eta^2(d\ddot s+6\eta\dot s^2)/d^6\\
 U^{-1}V^{-2} & -5\eta^3(2d\ddot s+9\eta\dot s^2)/d^6 .
 \end{array}                                                            \tag{18}
\]
Multiply the first by \(\eta\) and add the second. The result is \(15\eta^4\dot s^2/d^6=0\). Thus \(\dot s=0\) and \(s=0\) by its positive \(T\)-weight. This last case permits \(s\ne0\) in the trial and does not assume its absence at integral slopes. For a stationary original node \(a=s=u=v=B=0\) all tied coefficients of (3) and (4) vanish, contradicting the definition of a first genuine tie. This exhausts *all* slopes strictly before \(r/5\), for all \(k\ge3\).

## 5. The terminal face and the actual quintic example

Once the earlier faces have been eliminated the unrestricted lower coefficients obey the terminal weight inequalities that are the input to I21's balanced calculation. In fact any coefficient violating one would have yielded an earlier tie, including any free numerator input. This use of the balanced proof does not assume in advance those inequalities on the user-specified jet.

For \(5\nmid r\), the primitive congruences at balance allow only \(F=f+A\mu t^r,\ G=g\), \(H_g=t\sum_{j\ge1}h_j(\mu t^r)^j\), \(h_1=y^3\) in the weight-zero symbol. The next regular slot would require transverse weight one, which is absent, and later slots are negative. The I21 signed computation through fifth index, with every pure \(g\)-pole correction, gives at index four the only mixed coefficient \(A(3A-r)(2r+1)/3\) on \(y/(fg)\). At the fifth index the coefficient on \(x/(fg^2)\) is
\[
 -{5r+2\over24}\big(12(r+1)A^2+
   (76r^2+104r+36)A+25r^3+60r^2+47r+12\big).                            \tag{19}
\]
This is strictly negative at the two possible values \(A=0,r/3\). Thus the homogeneous problem fails at ordinary index \(5r+1\). For an independent check at \(r=3,4\), write \(U=t^r,v=tV\) and invert the original first-coordinate equation *without differentiating any endpoint*:
\[
 f(V-1)+{A U\over r+1}(V^{r+1}-1)
               =\sum_i h_i U^i V^{ri+1}/g .
\]
The forward numerator is \(tg(f+AU)(V-1)\). At each index modulo the appropriate higher power of \(U\), split its pure \(g\)-pole part with a minus sign into \(h_i\), and inspect all mixed coefficients. The attached exact calculation gives the two possible fifth values \(-969,-1734\) for the quartic and \(-2530,-41998/9\) for the quintic. With \(A=0\), take the actual linear trial \((ft,gt)\), \(\mu=1\), and the thus determined reverse terms through index four. No intermediate degrees other than \(1\bmod r\) occur. Through ordinary degree \(5r\) the resulting pair glues by this very inverse, has regular coefficients on its respective opens and nonzero degree-\(k\) residue. The construction of this particular linear-trial example uses no congruence on \(r\). Formula (19) at \(A=0\) is a polynomial identity for the restricted input at every positive integer \(r\), even when other terminal inputs would be available. Consequently the least unrestricted exclusion index is at least \(5r+1\) for every \(k\ge3\). For \(k=5\) these are actual embedded Artin charts through 20, and the next order fails. This construction does not realize a quintic charge in a projective fourfold.

For \(r=5e\), the balanced finite/infinite distinction matters. We use I21's auxiliary positive-curve argument only in this homogeneous problem. Briefly, pull back \(x=z^{3e},y=w^{2e}\) on the base and descend homogeneous charts to \(\mathbb P^1\). The derivative generators \(z^{3e}w^{2e}\) and \(z^{6e}-w^{6e}\) have disjoint zero sets, including both ramification points. The normal line of the curve is \(\mathcal O(1)\). The first nonlinear change of parameter has coefficient \(\mu w^{6e}/(z^{3e}w^{2e}(z^{6e}-w^{6e}))\), a nonzero class in \(H^1(\mathcal O(1-k))\), by faithful flatness on the homogeneous cones and the simple-fraction kernel. All lower changes in this parameter are the identity. Multiplying only the first graph function by \(z^e\) embeds the particular source in two copies of \(\mathcal O(6e+1)\); the second derivative is nonzero where that multiplier vanishes.

For clarity about this bearing dependency, a compatible exact formal graph would force an integral algebraic surface *on this auxiliary cover*. Its degree-\(N\) sections have dimension at most \(\sum_{i=0}^Nh^0(\mathcal O(N-i))=O(N^2)\) by the separated order filtration. Ambient weighted monomials give cubic growth, hence a relation on the full graph. A generic irreducible factor extends over each closed point by successive vanishing of the first possible coefficient. The generic fiber kernel has height one since a fiber coordinate has nonzero derivative and cannot be algebraic over the base field of constants in its own parameter. The common graph maps to the normalization by integrality in its regular chart rings; its generic reduction selects the section over the smooth base. At each closed point the completed equation has the smooth graph factor by formal division in a nonzero derivative coordinate. Finite normalization after completion splits the branches (the normalization stays finite birational at a common nonzerodivisor and has normal excellent completions). Hence the normalization is smooth along this same section with its original formal neighborhood and projection. Resolving away from it produces a projective smooth surface with a rational curve of square one. Its Albanese morphism is constant by Hodge index against this curve, hence \(H^1(\mathcal O)=0\). The two sections of \(\mathcal O_C(1)\) lift to \(\mathcal O(C)\); with the defining section this is a basepoint-free net, birational to the plane by self-intersection one and an isomorphism near the curve since the contracted locus is disjoint. The projection to the curve gives a plane pencil regular along that line. Its two coprime forms have no common zero there by local principality, and degree one by restriction. Pullback of \(\mathcal O_C(1)\) therefore has a section vanishing simply along the line. Its nonzero linear coefficient would split the displayed nonzero first transition class: all intervening coefficients are sections of \(\mathcal O(1-i)\), hence zero. This is the contradiction. The finite search below uses its exclusion of a *single compatible full graph*, without identifying a succession of unrelated finite complex charts with that graph. [I21, grading, branches and auxiliary algebraic surface](round021.md) · [Normal excellent completions](https://stacks.math.columbia.edu/tag/0C23) · [Resolution of surfaces](https://stacks.math.columbia.edu/tag/0BGP)

## 6. Encoding the original, unrestricted complex charts

For fixed \(k\), the specified regular lower map ranges over power series; it is essential to allow *countably many* original scalar coefficients. Introduce independent variables over \(\mathbb Q\) for every coefficient of \(F_i,G_i\) at \(t^i\), \(i\ge1\), and of the arbitrary common input in every later ordinary numerator degree. Use the central free basis times \(f^a g^b\) for all \(a,b\ge0\). Add \(\mu,\nu\) and \(\mu\nu-1\). Over any characteristic-zero coefficient field arbitrary \(F,G\) with the fixed central derivatives integrate coefficientwise to regular trials. The encoding permits every high trial coefficient and every remaining common choice. One may keep even the weight-five common variables here, since the triangular regauging in §1 can be applied to any actual or full solution afterward. At the initial order take exactly \(\mu y^3\). The order \(4r+1\) pays the earlier power test and permits this normal form for a nonzero residue in an actual finite chart pair.

We spell out the concrete finite dependence, including denominator losses. Write \(H_g=t h(t)\), which starts at \(t^r\) in \(h\). Use \(E_t=t\partial_t\). In the \(\ell\)-summand of (1) divided by \(t\), start with
\[
                        h^\ell G^{1-\ell}F^{-1}.
\]
Apply \(F^{-1}(p+E_t)\) in order \(p=\ell,\ell-1,\ldots,2\), then multiply by \(F/\ell!\). This polynomial-Euler form is an exactly equivalent ordinary-degree recurrence including all the time derivatives of denominators and previously forced numerators. At each ordinary coefficient record every mixed term and prescribe the next reverse pure \(g\)-pole part by its negative. Add the regular free input for that coefficient whether or not a recorded equation would fail at an eventual specialization. Thus one universal list of polynomial equations exists without divisions by unknown coefficients.

Give \(x,y,t\) weights \(3,2,12\). The normalized weight of \(t^i e f^a g^b\) in a series of baseline \(d\) is
\[
                 12i+w(e)+5a+6b-d.
\]
The baselines of \(F,G,h\) are \(5,6,11\). Central reciprocals are single free-basis monomials. Every positive correction in their inverses has positive normalized weight, and the Euler operators preserve it. Homogeneous free-basis multiplication adds normalized weights when one adds baseline degrees; all factors appearing in the preceding recurrence have nonnegative normalized weights. The minimum normalized weight of \(h\) is \(D_0=12r-5\): this is the charge, every later regular slot has greater weight, and every forced nonlinear term uses at least two such factors.

At actual order \(M\) put \(N=M-1\) and \(J=12N-16\). A mixed term in \(h\) at an index at most \(N\) has transverse weight at most \(6-5-6=-5\), since the largest basis weight is six. Hence its normalized weight is at most \(J\). Terms above \(J\) can never feed a needed equation. Only positive \(F,G\) corrections of normalized weight at most \(J-2D_0\) and \(t\)-index at most \(N-2r\) can influence them, because a nonlinear summand already contains two numerator factors. For the same reason a common or forced \(h\) input to future terms need only be kept through weight \(J-D_0\) and index \(N-r\). In an inverse expansion the power of a positive correction is bounded by its ordinary index; for each given index all denominator exponents are finite (also bounded by the coarse factorial induction of §3 at the corresponding ordinary recursion). Negative exponents from a forced chart coefficient therefore do not introduce an unbounded back-dependence on regular inputs. The finite choices of \(e,a,b\ge0\) in the regular slots are enumerated by the displayed weight inequality. The basis and every denominator sign refer to \(f,g\), not to the two coordinate axes.

These assertions prove that the list through \(M\) consists of genuine polynomials in a finite set of the original variables and includes *every* mixed coefficient through \(M\). The recurrence is triangular in ordinary degree. At a genuine compatible full zero it reconstructs coefficients in \(\mathbb C[[x,y]]_g\) and \(\mathbb C[[x,y]]_f\) with finite denominator bounds at every degree and the exact inverse (1). Conversely actual normalized finite jets satisfy the finite list by construction, including after the allowed trial changes. No single finite truncation is taken to be an actual infinite solution.

## 7. The terminating finite-order algorithm

Consider the ideal generated by the union of those lists together with \(\mu\nu-1\) in the countable polynomial ring. If it were proper, choose a maximal ideal containing it. The resulting residue field has characteristic zero and is countably generated over \(\mathbb Q\); indeed this polynomial ring and its quotient are countable as sets. This field embeds in \(\mathbb C\): embed a countable transcendence basis in an algebraically independent subset, then extend across its algebraic extension into an algebraic closure. Thus a proper ideal gives a single compatible full complex coefficient system. Sections 1–5 exclude such a system with \(\mu\ne0\). This use of the complex field avoids applying the projective-surface argument to an unspecified nonarchimedean coefficient field. The transverse calculation over \(\mathbb C(T)\) needed only characteristic zero and the indicated separable quadratic extensions.

It follows that 1 belongs to the total ideal. Its algebraic certificate involves finitely many generators and variables by the definition of an ideal. This does **not** use Noetherianity of the countable ring. The same finite selected equations generate one in their finite polynomial ring: any extraneous variables in coefficient multipliers can be specialized to zero. Consequently there is an actual ordinary \(M\) by which the finite list through \(M\) has unit ideal. This is also why actual jets at arbitrarily large orders, even if unrelated to each other, cannot evade the result. Their original coefficients would give solutions to every needed finite list, contradicting that certificate at its maximum ordinary degree.

Here is the specified algorithm, implemented in the [finite search](round023-universal-search.py).

1. Increase \(M\) from \(k\) by integers. Enumerate precisely the bounded regular input slots in §6 and the nonzero socle parameter.
2. Expand the finite ordinary recurrence, record all mixed coefficients through \(M\), and include \(\mu\nu-1\). Compute a Gröbner basis over \(\mathbb Q\) in the finitely many variables actually occurring.
3. At the first unit ideal, output \(\max\{M,4r+1\}\). This is an unrestricted finite upper index; the maximum also pays initial socle normalization.

The program has an optional ordinary-order cap. A capped run with no unit certifies no upper index by itself. The uncapped search terminates by the proof above. We have **not computed its numerical termination order for \(k=5\)** or for general \(k\). In particular, the size of the first-face cut in §3 is not evidence that the least global order is remotely that large. As checks, the search's own finite system specialized to the linear trial and vanishing later common inputs gives its first mixed row at 16 and 21 for \(k=4,5\), agreeing with the independent implicit inversions. Its fully unrestricted cubic order-six equation is \(7\mu(G_{1,0}\mu/2+Q_{3,0})\) on \(x^2/(fg)\), where the subscripts here mean the constant transverse slot and the latter index is in \(h=H_g/t\). It is solved by a common input and is kept by the program. The certificate includes an actual capped unrestricted run and distinguishes it from the proved termination assertion.

## 8. The projective consequence and the next unpaid implications

Assume \(S\) is a smooth complex projective K3 of self-intersection zero in a smooth projective fourfold \(X\) with \(K_X\simeq\mathcal O_X\), \(\operatorname{Pic}(S)=\mathbb ZA\), \(A\) ample, \(n=A^2\ge4\), and \(A\) is the saturated span of \(H^0(N_{S/X})\) in the normal bundle. Then \(0\to A\to N_{S/X}\to I_P A^{-1}\to0\) with \(P\) a zero-dimensional lci of length \(n\). At a first failure of a specified regular mapped jet of degree \(k\ge3\), the obstruction is the tuple in \(H^1(I_P A^{-k-1})\simeq H^0(P,A^{-k-1}|_P)\). Its components are the determinant residues on the individual punctures.

The essential global input is I13's propagation of *this very tuple* to actual compatible punctured orders on \(S\setminus P_{\rm red}\), with **all lci companions**. In brief, at free order \(m\) the localized tuple annihilates all sections of \((m+1)A\). The integrated, sheared overlap kills it by \(I_P^{j}\) where \(j=\lfloor(m-1)/(k-1)\rfloor-1\) once this is nonnegative. Two sections in \(I_P(2A)\) with no common curve give a complete-intersection ideal \(J_0\subset I_P\). The syzygy sequence of \(J_0^j\), twisted by \((m+1)A\), gives evaluation onto the quotient since \(m+1>2(j+1)\) for \(k\ge3\). The whole tuple vanishes at each next free step. Thus every required finite ordinary local test is actually available, without discarding other sites. Our result kills every component of type \((xy,x^2-y^3)\) at every such first failure. [I13, interpolation and graph deformation](round013.md)

If every local factor is curvilinear, square-square or this colength-five type, a specified regular quadratic now extends compatibly through all degrees, conditional on the independent-line candidates for the square-square, curve and projective steps. For the curvilinear components the pure powers at arbitrarily many actual free orders suffice. I20 treats every square-square higher degree. At each stage every component of the same tuple is zero, giving the next regular lift. The regular quadratic itself exists in this class when every curvilinear length is at most eight, by I17's joint quadratic result (in particular when all local lengths are at most five). Under these **combined** hypotheses I13's additional argument gives Hilbert smoothness of dimension \(2+n/2\) and actual projective motion. Namely \(H^1(A)=0\) lifts the source graphs with tangent every \(\sigma\in H^0(A)=H^0(N)\); the ambient base is invertible over the nilpotent base, giving actual flat embedded graphs. The initial form of any nonzero relation in the minimal completed Hilbert ring would vanish on this whole tangent space. Hence the local Hilbert component is smooth and a projective curve in it through the point supplies the flat family with smooth integral general member. The local Artin example in §5 was not used as a geometric realization. [I17, quadratic classification](round017.md) · [I20, square-square and Hilbert hypotheses](round020.md)

The arbitrary-lci quadratic whole-tuple free-order-ten to degree-eleven bridge and the unbounded-curvilinear free-order-eighteen to degree-nineteen bridge remain unpaid. For an all-order punctured K3 with a genuine charge on other factors, the actual algebraic closure, the infinite completed Weil class of the lifted surface and the restricted conductor conditions in I15–I16 still require a geometric impossibility or a realized example. In the local family \((xy,x^u-y^v)\) nothing here settles even all higher charges for \((u,v)=(2,4)\). Its leading univariate polynomial on the \(X=0\) branch is quartic: a multiple root at the node can leave other roots with multiplicities not covered by (3)–(4), and the pre-balanced shear and terminal weighted system require new calculations. For \((2,5)\), already \(f y\) has weight below the weight of \(x^2=y^5\); the one scalar trial change used in §1 cannot by itself eliminate all lower multiples. There is no deduction of semiampleness, cone domains or model/contraction finiteness from the local result.

The [moment and direct inverse checker](round023-moment-check.py), the [finite search](round023-universal-search.py) and the [exact combined stdout](round023-certificate.txt) accompany this manuscript. The only predecessor code used by these programs is the independent central free-module arithmetic in I21. The new interpolation, distinction of colliding rates, unlimited-gap arguments, actual-order extraction and projective qualifications are mathematical statements requiring nonauthor review. The unrestricted all-dimensional parent target is open.

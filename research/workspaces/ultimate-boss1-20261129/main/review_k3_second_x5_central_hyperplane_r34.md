# Full bearing of the second \(X_5\) lattices and the fixed central hyperplane exclusion

**Verdict: approve the exact frozen I34 candidate.** Reviewer: Main, /root, who is not a mathematical author of this isolated source. The sole author is /root/mkc_independent_second_x5_lattice_r34. This review adds zero research rounds and supplies no feedback to the independent line.

The reviewed object is MKC-K3-SECOND-X5-LATTICES-AND-CENTRAL-HYPERPLANE-EXCLUSION-V1-REV1, semantic revision **c8d71c87bfaae2e8f2f197c594462cfb843771222162cff9ad863f66556cccfe**, raw freeze SHA256 **ea148a3f3350532b96acb806c69d0cad7b22ee99777f10723aa7f3ddb049430c**. All **54 ordered content refs, 852,657 bytes**, were checked against that exact freeze. The complete [source](../independent/round034.md) is 34,569 bytes, SHA256 d1004925769bedee113594b9ea727d48b602840f975bcdd3e534090f1ff163c2. Its entire proof and checker were read, including the last \(X_6\) specializations, actual smooth pencil and the explicitly unproved changed-central continuation.

The new independent [symbolic checker](k3_second_x5_root_checks_r34.py) is 11,059 bytes, SHA256 3902f21d967336859c3b11a1b95f3829912b1b17aecb0ad5777b96d25e0d92e8. It imports only Main's independently reconstructed hull and jet-kernel tools. Its [complete output](../records/k3_second_x5_r34_root_complete_output.json) is 3,549 bytes, SHA256 1215504cd06401109c949d974becee4de47147884a1f8061b8c08a786ed05d3d, with exit zero and empty stderr. The retained [author-checker replay](../records/independent_round034_checker_output.txt) is 1,865 bytes, SHA256 5f30a3ec3df3a5655443d2480c491fc619a93e3d5ab7d8d0be13e3763e9691cb, also with exit zero and empty stderr. These computations support the arguments below; the verdict is not inferred from a program's successful exit.

## 1. The exact original interface

Retain the source's conditional original model: a smooth simply connected complex projective threefold of Cartier Picard rank two, numerically trivial canonical class, and actual nef Cartier \(L\) with \(L^3=c_2(X)L=0\) and \(L^2\not\equiv0\). Its connected primitive square-ten K3 pencil is presented on the specified split smooth quintic del Pezzo hull \(V\subset\mathbf P^6\), in the original primitive degree-three base coordinate \(t\). The geometric generic K3 is smooth and integral. The original trace-zero condition calls for exactly one reduced original-field vertical prime with \(v(t)=1\) and volume order zero. Every distinct original-field vertical prime must have positive volume order.

The inherited Euler and integral lifting calculation requires, for one integer \(n\), the two unchanged section lengths
\[
             (\ell_1,\ell_2)=(7(n-1),44n-25).
\]
This review does not promote the chosen split hull, primitive cubic, trace condition or compact realization from hypotheses to general facts about arbitrary Calabi–Yau threefolds. It checks the claimed exclusion within that interface. The older original model and lattice definitions are retained in the frozen own-line history, and the complete I33 precursor has a separate [Main bearing](review_k3_x4_mobius_all_coefficients_r33.md).

Use ordered coordinates \((b,a,x,y,f,h,s)\) and all five hull relations
\[
 bf=4ay-3x^2,\quad bh=3af-2xy,\quad bs=9xf-8y^2,\quad
 as=3xh-2yf,\quad xs=4yh-3f^2.
\]
The degree-two hull section space has dimension 23. In a lexicographic product basis one can omit \(22,23,24,34,26\), with \(k=33+06/8=9xf/8\). The three original jet spaces have dimensions \(6,13,19\). Main reconstructed them from all 28 products and the jets in the actual \(b=1\) smooth coordinates, and independently verified the displayed named bases against those kernel spans. Thus all 38 directions, not a selected sample of coordinates, are present.

For the central square \(s^2\), the original generic surface has seven linear sections and 22 quadratic sections. The latter is the 23-dimensional hull space modulo its one actual quadratic equation. That relation has a unit \(s^2\) coefficient at \(t=0\), so this is a free module over \(R=\mathbf C[[t]]\), with the specified original basis. A rank calculation performed after replacing this module by a saturation would not answer the problem; the proof below calculates the index from the original free module.

## 2. Original divisors in the line chart

At the generic point of \(L_s=[b:a:0:\cdots:0]\), use
\[
 b=1,\quad a=A,\quad x=tX,\quad f=tF,\quad
 y=\frac{t(F+3tX^2)}{4A},\quad h=3AtF-2tXy,\quad s=9t^2XF-8y^2 .
\]
These are identities on the original hull, and the Jacobian is \(t^2/(4A)\). After division of the original equation by \(t^3\), its strict transform is \(\mathcal P=0\). The trace factor \(t\) and the Jacobian exactly cancel that division in the canonical residue. At a simple finite root the original volume is a unit times
\[
                   \frac{dt\,dA\,dX}{4A\,\mathcal P_F}.
\]
This has order zero, not a residual positive power of \(t\).

No base-field enlargement is implicit here. On \(t\ne0\) the coordinate change is birational to the original equation. A simple irreducible central factor gives a codimension-one prime of this chart, regular at its generic point, with the factor's actual residue field. A repeated root is tested by normalizing the same equation field. The parameters \(A,X\) are independent residue variables, not points at which a determinant can safely be evaluated.

For \(M=h\), the initial polynomial is
\[
 p_2F^2+p_1F+p_0,\qquad
 p_2=c_{144}+3Ac_{145}+9A^2(1+c_{155}),\quad
 p_1=A(d+eA),\quad p_0=1+qA^2,
\]
where \(d=6+c_{214},e=3c_{215},q=c_{311}\). On \(p_2=0,p_1\ne0\), the finite root \(r=-p_0/p_1\) always has a pole at \(A=0\). Its pure linear residues include \(1,A,r/A,r,Ar\). Only \(r/A\) can have the highest pole. A dependence among the other four is equivalent to \(r\) being a quotient of affine-linear functions; with the pole at zero this is precisely \(r=R_0+R_1/A\), \(R_1\ne0\). If this does not happen, the five pure functions and the two distinct \(X\)-coefficients give first length six, already incompatible with the original integral lift.

A double pole when \(d=0\) cannot enter the exceptional form. If \(d\ne0\), coefficient comparison in
\[
                  (d+eA)(R_0A+R_1)=-(1+qA^2)
\]
gives
\[
            v=e/d,\qquad q=-v^2,\qquad r=(v-A^{-1})/d.
\]
The six independent initial-coefficient conditions leave exactly 32 original free coefficients. This is the whole simple-root family under consideration, with \(d\in\mathbf C^*,v\in\mathbf C\), not just the commissioned point \((6,1)\). Its fixed equation is
\[
 Q_{\rm fixed}=s^2+t^2\{2bh+(d-6)af+(dv/3)ah\}+t^3(b^2-v^2a^2).
\]

## 3. Uniform first corrections and residue independence

The source's change of seven columns is integral and unimodular:
\[
 \begin{aligned}
 B_0&=b,&B_1&=a,&B_2&=x,\\
 B_4&=vtb-df,&B_3&=vB_4-4dy,\\
 B_5&=-ds/9+vtx,&B_6&=h-3t(va-b)/d .
 \end{aligned}
\]
Main obtains determinant \(4d^3/9\), independent of \(t\), and verifies its inverse. The weights are \((0,0,1,1,1,2,2)\). Writing \(Y=A^{-1}\), the divided residues are
\[
  1,A,X,Y^2,Y,S,V,\qquad
  S=YX+G,\quad G=\frac{(v-Y)^2Y^2}{18d},\quad
  [X^2]V=C=-\frac{243Y(Y-v)^2}{d^3(Y+v)}.
\]
These identities use the actual first implicit correction \(F=r+tF_1+\cdots\). The slope is \(dA(1+vA)\), and
\[
            F_1=-[t^4]Q_{\rm fixed}(r)/(dA(1+vA))
\]
plus the same expression for all free corrections. The multiplier of \(F_1\) in \(V\) is \(3A\). Main obtains this multiplier directly by substitution; setting \(F=r\) before taking the strict equation's first coefficient would lose it.

The only quadratic term in \(X\) in that coefficient is \(81F^2X^2\) from \(s^2\). Every free \(t^4\) term is at most linear in \(X\). The independent nullspace computation retains all 32 directions and verifies this assertion symbolically. For the \(v=0\) specialization it also checks, separately in every free direction, that the residual linear coefficient below has pole at most two at \(A=0\). This is a vector-space calculation on the whole parameter space, rather than a finite test of parameter values.

The first six residues are independent by the pure Laurent powers and their \(X\)-coefficients. The nonzero quadratic \(C\) separates the seventh. Consequently the seven divided columns form the full extension basis and \(\ell_1=7\).

For \(v\ne0\), the source selects the 22 product labels
\[
 \begin{array}{c|l}
 0&00,01,11,04,03,34,33\\
 \le1&02,12,24,23,35,45\\
 \le2&22,25,55,36,46,06\\
 3,4&26,56,66 .
 \end{array}
\]
The first row spans the Laurent powers \(Y^{-2},\ldots,Y^4\). In the next row the first five \(X\)-coefficients are \(1,Y^{-1},Y,Y^2,Y^3\); subtracting \(23\) from the last residue \(YS\) leaves \(YG\), whose degree five separates it from the first row. The six quadratic coefficients are
\[
                        1,Y,Y^2,Y^2C,YC,C .
\]
At infinity the fourth and fifth have degrees four and three. After removing them, \(C\) has a nonzero pole at \(Y=-v\), of coefficient \(972v^3/d^3\), while the three remaining polynomials are independent. Main additionally computes a nonzero determinant \(57395628d^9v^3\) after a single common denominator clears this six-column coefficient matrix. Its value depends on the denominator normalization, but its nonvanishing on precisely \(dv\ne0\) is what is used. The two cubic coefficients \(C,YC\), and the quartic \(C^2\), complete the independence.

At \(v=0\), replace \(06\) by \(16\). Now
\[
       G=Y^4/(18d),\qquad
       V=\kappa S^2+L(A)X+J(A),\qquad \kappa=-243/d^3,
\]
with \(L\) of pole order at most two at \(A=0\), uniformly in all free terms. The first five quadratic coefficients have distinct \(Y\)-degrees \(0,1,2,4,3\). In the last product subtract \(\kappa XS\) from \(AV\); its remaining linear coefficient is \(\kappa G+AL\). Its fourth-order pole coefficient is \(-27/(2d^4)\), while all earlier linear coefficients have pole order at most three. This gives the missing independence. The remaining pure and top-degree arguments are unchanged. Both lists of 22 divided products are independent for every choice of the 32 free coefficients.

Independence here is over the constant field \(\mathbf C\). For a Laurent-series combination over \(\mathbf C((t))\), take the smallest occupied \(t\)-order and its leading constant coefficients. Those residues cannot cancel. Hence the divided products give a basis of the full divisorial extension, and not merely a linearly independent collection in a rational-section space. This is the required saturation argument under arbitrary base-series cancellations.

## 4. The index in the unchanged quadratic module

The sum of the selected product weights is 46. It is not yet the original length. In the six omitted product positions, substitute the inverse column change into the five hull relations and take their signed cofactors. Main independently obtains exactly
\[
 \begin{array}{c|c|c|c}
 &\text{missing labels}&\text{five-row cofactor vector}&
       \det(Q_{\rm fixed})/t^2\\
 v\ne0&05,13,14,15,16,44&(0,0,0,0,-729/d^6,0)&-243v/d^5\\
 v=0&05,06,13,14,15,44&(0,729/d^6,0,-243/d^5,0,0)&243/d^5 .
 \end{array}
\]
Every one of the 32 free equation perturbations pairs to a multiple of \(t^3\). This can be read off the named kernels: degree-one free terms have an \(s\) factor; the only free second-layer terms with \(a\) or the relevant \(b\) use \(as\) or \(bs/8\); third-layer terms already have \(t^3\). The independent checker reconstructs their projective coefficient vectors and verifies all 32 divisibilities after substitution. Therefore the sixth relation has determinant of valuation exactly two throughout each parameter stratum.

The original six relation rows form a primitive submodule of the formal rank-28 product module. Modulo \(t\) they are the independent five hull quadrics and \(s^2\), and the original quotient is free. Appending the 22 selected coordinate rows thus computes the actual index of their undivided span \(P\) in \(N_2\):
\[
              \operatorname{length}(N_2/P)=2,\qquad
              \ell_2=46-2=44.
\]
There is no index replacement hidden in the denominator clearing used for residue independence.

The proof also pays the individual elementary orders. Use \(T=B_1B_6\) when \(v\ne0\), and \(T=B_1B_4-tB_0^2\) when \(v=0\). The latter has order at least two because \(AY=1\). A unit cofactor removes the other five missing products. The remaining equation expresses \(t^2\) times a unit times \(T\) as a combination of the selected products, with a unit coefficient on \(55\), since \(Q\bmod t=(81/d^2)B_5^2\). The right side has order at most four by independence of the divided selected residues, while the left has order at least four. Thus both have exactly order four and \(T/t^2\) has a nonzero \(55\) coordinate. Replacing \(55\) by \(T\) gives an original module basis with independent divided residues.

The complete original lists are consequently
\[
 \begin{aligned}
 N_1:&\quad (0^2,1^3,2^2),\\
 N_2:&\quad (0^3,1^4,2^7,3^6,4^2).
 \end{aligned}
\]
Their lengths are \(7,44\), with cumulative quadratic ranks \(3,7,14,20,22\). The first length forces \(n=2\), which would require the second length to be 63. Thus no member of this full simple-root family realizes the required original trace-zero divisor.

## 5. Every member of the full moving normal span

The stronger conclusion concerns
\[
                       M=\alpha f+\beta h+\gamma s
\]
with every original coefficient free, while the central square remains \(s^2\). The line polynomial is
\[
 \begin{aligned}
 p_2&=(\alpha+3\beta A)^2+c_{144}+3c_{145}A+9c_{155}A^2,\\
 p_1&=2\alpha+(6\beta+c_{214})A+3c_{215}A^2,\\
 p_0&=1+c_{311}A^2 .
 \end{aligned}
\]
If \(p_2\ne0\) in \(\mathbf C(A)\), there are three exhaustive possibilities. Two distinct rational roots give two distinct original reduced zero primes. An irreducible quadratic remains irreducible after adjoining the independent variable \(X\). Its root \(F_*\) gives divided linear residues
\[
 1,A,X,F_*/(4A),F_*,3AF_*,9XF_*-F_*^2/(2A^2).
\]
First compare \(X\)-coefficients, then the two field components \(1,F_*\), and finally \(A^{-1},1,A\). They are independent and have total weight six, incompatible with the common integer. For a repeated rational root \(r\), \(p_0\ne0\) ensures \(r\ne0\). The first strict coefficient at the true stationary root has nonzero \(X^2\) coefficient \(81r^2\); every other contribution at that layer has degree at most one in \(X\). The first critical translation cannot change this coefficient.

At the generic point of that repeated branch the normalized equation is a unit multiple of \(N^2=t\cdot\text{unit}\). It yields an original valuation with \(v(t)=2,v(N)=1\). In a uniformizer \(N\), the differential \(dt/N\) has order zero. The original strict residue therefore has order zero. The odd value of the actual rational normal \(F-r\) detects this valuation in the original equation field; this is not an artificially reduced valuation after a quadratic base change. Such a zero prime cannot be the required reduced one and cannot be a distinct positive one. These cases exhaust \(p_2\ne0\).

When \(p_2=0\), the three first-layer coefficients are fixed to \(-\alpha^2,-2\alpha\beta,-\beta^2\). Globally the first coefficient is then \(s\Lambda\), where
\[
 \Lambda=L_f f+L_h h+L_s's,\quad
 (L_f,L_h,L_s')=(2\alpha\gamma+c_{146},2\beta\gamma+c_{156},\gamma^2+c_{166}).
\]
The generic central hyperplane calculation below excludes the remaining cases directly, including ones with no finite line root. It does not assume that the line has already produced a candidate.

## 6. The actual generic central prime and its two lattices

Let \(D=(s=0)\) in the original smooth hull. Its intersection with \(h=0\) has support exactly \(L_s\), by successively applying the hull equations to \(f,y,x\). On \(h=1\), the exact smooth coordinates near \(D\) are
\[
 u=f,\quad w=a,\quad z=s,\qquad
 x=\frac{2wz+3u^3}{6-uz},\quad y=(xz+3u^2)/4,\quad b=3wu-2xy.
\]
At \(z=0\), they give \(x=u^3/2,y=3u^2/4,b=3wu-3u^5/4\). Hence \(D\setminus L_s\) is the affine plane with coordinates \(u,w\). A Cartier divisor on a smooth variety has no embedded associated components. Since this is its sole surface component and is generically reduced, \(D\) is reduced everywhere. This justifies dividing a section that vanishes on all of \(D\) by its original linear equation.

Set \(Z=z/t\) and \(\Psi=Q(t,tZ)/t^2\). The new Jacobian contributes \(t\), the trace contributes \(t\), and the equation contributes \(t^2\). The canonical residue is therefore a unit times \(dt\,du\,dw/\Psi_Z\). In the original residue field \(K=\mathbf C(u,w)\), its initial equation is
\[
       Z^2+\lambda(u)Z+wD_1(u)-\frac32u^5(\alpha u+\beta)+P_4(u),
\]
where
\[
 \begin{aligned}
 \lambda&=L_f u+L_h,\\
 D_1&=6\alpha u^2+(6\beta+c_{214})u+c_{215},\\
 P_4&=c_{255}+c_{245}u+(c_{244}+3c_{235}/4)u^2
                     +(c_{225}/2)u^3+(9c_{2k}/16)u^4 .
 \end{aligned}
\]
Main substitutes every original second-order kernel column into this true chart, verifies the identity and verifies rank five for the coefficient map to \(P_4\). The 19 third-layer coefficients remain unconstrained.

Its discriminant is
\[
       \Delta_2=\lambda^2-4wD_1+6u^5(\alpha u+\beta)-4P_4.
\]
If \(D_1\ne0\), the odd pole order at \(w=\infty\) makes it nonsquare in \(K\). If \(D_1=0\), then \(\alpha=0,c_{214}=-6\beta,c_{215}=0\). For \(\beta\ne0\) the discriminant has degree five in \(u\), again nonsquare in \(K\). This includes the entire 33-parameter \(M=h,d=e=0\) boundary. An absent line-chart root on that boundary does not remove this generic central prime.

In either nonsquare case the simple quadratic central factor gives one reduced prime in the original field, of zero volume and residue field \(K(Z_*)\). This prime has a surface centre on the original presentation. In the second-\(X_5\) examples, the line prime and this prime are therefore distinct original valuations.

The six restrictions \(b,w,x,y,u,1\) are independent over constants: the \(w\) coefficients separate \(b,w\), and the remaining \(1,u,u^2,u^3\) are independent. The seventh section \(s\) has order one with divided residue \(Z_*\notin K\). In degree two, restriction to the reduced \(D\) has rank 16, with kernel \(sH^0(V,H)\) of dimension seven. Modulo the original central relation \(s^2\), 16 lifts of independent restrictions together with \(s\) times the six independent linear lifts give an original rank-22 basis, since they are independent modulo \(t\). Dividing the last six by \(t\) gives the independent \(Z_*\)-components. Thus
\[
                    (0^6,1),\qquad(0^{16},1^6)
\]
are the full elementary lists and the lengths are \((1,6)\). The same lowest-leading-residue argument proves saturation under every Laurent-series combination.

Main independently expands every original section through order one in the same \(h=1\) chart. With the independent field components \(1,Z_*\), the full shifted ranks modulo \(t,t^2\) are respectively \(6,13\) in rank seven and \(16,38\) in rank 22. These confirm both lists without changing any original section module or clearing denominators separately in columns. Since first length one cannot be \(7(n-1)\), this prime is inadmissible even if it is the only zero prime; if another exists, it already violates the strict-positivity condition.

## 7. The last pure-\(s\) discriminant locus

The only case not yet covered has \(\alpha=\beta=0,D_1=0\). Here \(M=\gamma s\), \(c_{144}=c_{145}=c_{155}=c_{214}=c_{215}=0\), and the discriminant is the arbitrary degree-at-most-four polynomial
\[
                              T(u)=\lambda(u)^2-4P_4(u).
\]
For fixed first layer its coefficient map is onto the full five-dimensional polynomial space. A square root in \(\mathbf C(u,w)\) lies in \(\mathbf C(u)\), since the former is purely transcendental over the latter; a rational square root of a polynomial has no finite pole and is polynomial. Thus the precise square locus consists of \(E(u)^2\), \(\deg E\le2\), whose coefficient tuples are
\[
                 (l^2,2lm,m^2+2ln,2mn,n^2).
\]
It has dimension three; the zero polynomial is the codimension-five sublocus. A nonsquare has the already excluded \((1,6)\) prime. A nonzero square has two distinct simple roots over the generic field, separated by the residue of the original \(s/t\), so has two reduced zero primes. Zeros of \(E\) at closed values do not identify those two generic divisors.

For \(T\equiv0\), put \(Z_0=-\lambda/2\) and expand at the true stationary graph. Before its \(O(t)\) correction, write
\[
 Q=z^2+tz\Lambda+t^2R_2+t^3(b^2+G_3).
\]
The first strict stationary coefficient is
\[
 Z_0^2\Lambda_z+Z_0(R_2)_z+(b^2+G_3)|_{z=0}.
\]
The first term has no \(w^2\) contribution. With the exact chart, \((R_2)_z\) has degree at most one in \(w\), including the term \(2\gamma bz\) and every allowed second-layer column. Of the 19 original \(G_3\) terms only \(a^2\) contributes \(w^2\); \(b^2,ba,bx,by\) are outside its kernel basis. The fixed \(b^2\) contributes \(9u^2\). Consequently the coefficient of \(w^2\) is exactly
\[
                                9u^2+c_{311},
\]
which is nonzero as a rational function for every constant \(c_{311}\). Main verifies this across the full original kernel, including the fixed \(\gamma\) term. The first critical translation preserves this nonzero layer. Normalization therefore again gives an original \(v(t)=2\) zero-volume prime. The actual rational function \(Z-Z_0\) detects its odd order.

This closes every \((\alpha,\beta,\gamma)\) and all 38 coefficients with central square \(s^2\). Equations outside the integral smooth-generic locus fail an original model hypothesis already. There is no unexamined square-discriminant or empty-line-root stratum left in this exact exclusion.

## 8. Primitive equations, projective smoothness and finite replays

The uniform family admits the added third-layer terms \((a+b)h+J_2(f,h,s)\), all in the original kernel. Restriction to \(L_s\) is \(t^3(b^2-v^2a^2)\), nonzero at every finite \(t\ne0\) and as the leading coefficient at infinity; at zero the equation is \(s^2\). Thus the displayed pencil is genuinely primitive of degree three, with no base polynomial factor. Away from \(L_s\), the parameter quadrics have no common base point because \(f=h=s=0\) forces \(x=y=0\). The universal incidence is smooth there by a parameter derivative, so generic smoothness gives smooth members for general parameters. On the line, the two zeros are simple for \(v\ne0\); for \(v=0\), the extra \(ah\) term gives a nonzero \(h\) derivative at the sole zero. The deep no-line-root family is handled in the source by the same actual derivative check.

For \((d,v)=(6,1)\), the specified rational \(J_2=f^2+2h^2+s^2\) gives
\[
                     q=2s^2+3(b+a)h+b^2-a^2+f^2+2h^2
\]
at \(t=1\). Main independently obtains the Jacobian unit ideal modulo seven on each of the \(b=1\) and reverse \(s=1\) polynomial graphs. On \(b=s=0,h\ne0\), use the actual \(h=1\) coordinates and \(b_0=3wu-3u^5/4\). The ideal
\[
               (b_0,q_0,\partial_uq_0,\partial_wq_0)
\]
is also the unit ideal modulo seven. These two derivatives already suffice to exclude singularities on that remaining locus. At \(b=s=h=0\) the sole hull point has \(a=1\) and \(q=-1\), so it is absent.

These charts exhaust the projective geometric fibre. Their inverses have denominators invertible near the tested locus modulo seven, so the hull is smooth there as well. A characteristic-zero singular point would specialize, by properness, to the closed projective Jacobian degeneracy locus in the special fibre; that locus is empty. Thus this particular rational fibre is smooth over \(\overline{\mathbf Q}\), and openness gives a smooth geometric generic surface. Adjunction and the anticanonical sequence on the smooth Fano hull give \(K=0,H^1(\mathcal O)=0\), hence a K3 surface. The hyperplane square ten has no nontrivial square divisor, so the polarization is primitive.

The complete author-checker replay computes four full line-chart paired maps: the specified pencil, its dense 32-direction perturbation, \((d,v)=(-3,2)\), and a dense \((5,0)\) pencil. Their one common denominator across all coefficients, layers and both maps has degrees \(29,29,29,26\). Every base shift is included before constant-field elimination. All give the stated original \((7,44)\) lists. Three full generic central maps, including a dense \(d=e=0\) boundary member, give \((1,6)\). Main's independent symbolic arguments establish the uniform claim; the finite replays test that the actual original matrices realize it, with no evaluation of the residue variables or column-wise rescaling.

This is existence of the asserted equation pencils and their actual divisors. It is not existence of a compact original threefold satisfying the incompatible lift and trace conditions.

## 9. The changed central hyperplane is a new open problem in this source

The last section changes only the central square to \((s+h)^2\) and retains \(M=h\). It is outside the preceding exclusion. In the original \(b=1\) coordinates, Main checks that \(W=s+h\) has transverse \((x,y)\)-Hessian determinant \(-4\) at \(p\), with critical leading value \(-324a^5\). The implicit critical curve starts \(x=6a^2+\cdots,y=-54a^3+\cdots\). Splitting the nondegenerate transverse part gives the stated surface \(A_4\) germ.

At \(p\), the fixed \(t^3b^2\) term excludes a reduced prime by its order. At finite nonzero line centres the source's original equation imposes \(1+c_{311}a_0^2=0\), so \(c_{311}=0\) leaves only the point at infinity on that line. At that point the actual inverse is
\[
 b=tB,\ x=tX,\ h=t^2H_2,\quad
 f=\frac{t^3(2BH_2+3X^3)}{6-t^2BX},\quad
 y=(bf+3x^2)/4,\quad s=3xh-2yf.
\]
The Jacobian is \(t^4\), and the strict residue has prefactor \(t\) after dividing \(Q\) by \(t^4\). Main verifies every one of the 38 original columns: the order-three contribution is only \(c_{311}\); the remaining initial polynomial is \(H_2^2+c_{215}H_2+c_{312}X\). On its double-root locus the first stationary coefficient is
\[
                 B^2+\tfrac12c_{214}X^3+\tfrac34c_{313}X^2.
\]
The critical shift cannot change that first coefficient. The exact five zero conditions in the source therefore leave 33 parameters, initial \(H_2^2\), and first coefficient \(B^2\). A generic primitive smooth-K3 equation is supported by the same actual incidence and line derivative argument.

That section explicitly leaves the full stationary graph, later coefficients and all other centres unpaid. This approval includes that precise calculation and open status only. No I35 or later proof, feedback, or derived result is used to approve I34.

## 10. Result and remaining obligations

The specified second-\(X_5\) simple-root family has the full uniform original lengths \((7,44)\), including the individual elementary lists and all 32 free perturbations. On the same actual rational pencil a geometrically distinct original central prime has the full pair \((1,6)\). The discriminant analysis covers every normal in \(\langle f,h,s\rangle\), with all 38 original coefficients and central square \(s^2\), and proves the asserted conditional exclusion. The changed central square remains the explicitly new unproved stratum in this exact source.

The report approves the entire frozen local statement with its original assumptions and limitations. It does not settle other hull presentations, original compact realization, remaining contact conditions, arbitrary-dimensional or arbitrary-rank ordinary absolute or relative A/B, either unmarked C conclusion, or any general formulation/representation bridge. MKC-ULTIMATE remains **OPEN**. The review is mathematical evidence attached to one exact candidate; the studio's binding program records this attachment and does not itself certify a proof.

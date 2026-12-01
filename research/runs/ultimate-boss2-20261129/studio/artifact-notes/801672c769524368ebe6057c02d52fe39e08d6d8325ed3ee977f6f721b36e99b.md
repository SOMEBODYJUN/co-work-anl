# An individual ruling flop of the smooth three-net graph

B022, /root/boss2_execution_r022, RUN ultimate-boss2-20261129. New candidate for different-author review. Fix the general transverse three elliptic nets and the first octad point \(h\) of B019–B021. Work absolutely over \(\mathbb C\) with zero boundary. Fix an ordered pair of last-two-slot labels \(s=(a,b)\). On the smooth graph \(M\) of B021 flop just the \(\mathbb P^1\) ruling of \(G_{ab}\) over its direction plane. Write \(N\) for the resulting smooth projective fivefold.

**Theorem.** In the original 25-dimensional Cartier marking, \(\operatorname{Nef}(N)\) has 121 facets and 385 extremal rays. Its whole real cone consists of finite sums of effective Cartier classes and every specified rational nef line has a generated multiple. Seven new facets contract individual planes with germ \(\operatorname{Tot}_{\mathbb P^2}\mathcal O(-1)^{\oplus3}\). On the corresponding chord threefold an ordinary threefold flop changes the fibre over the selected pair to a plane and a line meeting at one point. The seven plane facets also admit a common projective contraction, with \(3^7\) marked projective normal small models, \(2^7\) of them smooth. These statements concern the fixed marked varieties and targets specified below. [Smooth graph and its chamber](smooth_graph_nef_chord_and_simultaneous_walls_r021.md) · [Weighted to smooth graph](ruled_surface_wall_and_smooth_opposite_r019.md) · [Row and column incidence](../informed-a/horizontal_chambers_fivefold_r018.md)

## 1. Actual curves and the chamber formula

Use the integral Picard marking of \(X=\prod_{\mathbb P^2}\operatorname{Bl}_8\mathbb P^3_i\), with the three line relations \(B=2H_i-\sum_lE_{il}\). For \(D=cB+\sum_i(a_iH_i-\sum_l b_{il}E_{il})\), put
\[
\begin{aligned}
 t&=2b_{1h}-a_1, & u_{jk}&=b_{1h}-a_1-c-b_{2j}-b_{3k},\\
 d_l&=a_1-b_{1h}-b_{1l}, & n_l&=d_l+u_{ab}=-c-b_{1l}-b_{2a}-b_{3b},\\
 v^2_{lk}&=a_2+2(c+b_{1l}+b_{3k}),&
 v^3_{lj}&=a_3+2(c+b_{1l}+b_{2j}).
\end{aligned}                                                        \tag{1}
\]
Here and throughout \(l\ne h\) in \(d,n,v\). Set \(\lambda=-u_{ab}\). Then the following are the irredundant inequalities of the absolute chamber:
\[
\begin{array}{rl}
 \lambda\ge0,\quad t\ge0, &\\
 u_{jb}\ge0\ (j\ne a),\quad u_{ak}\ge0\ (k\ne b), &\\
 n_l\ge0\ (l\ne h), &\\
 v^2_{lk}\ge0\ (k\ne b),\quad v^3_{lj}\ge0\ (j\ne a).&
\end{array}                                                           \tag{2}
\]

The following lines supply all their tests. The new exceptional threefold \(G^+\) over the selected plane is a \(\mathbb P^1\)-bundle, with fibre degree \(\lambda\). The other 63 products remain \(G_{jk}=\mathbb P^1_r\times\mathbb P^2_v\) with bidegrees \((u_{jk},t)\). The seven unselected surfaces over the *selected pair* become planes \(R_l\), of line degree \(n_l\). The untouched second- and third-slot three-spaces have line degrees \(v^2,v^3\), with the indicated subsets sufficing. The old ruling degree \(d_l\) is \(n_l+\lambda\). The remaining entries are explained by exact dependencies
\[
\begin{aligned}
 u_{jk}&=u_{jb}+u_{ak}+\lambda &&(j\ne a,\ k\ne b),\\
 v^2_{lb}&=v^2_{lk}+2(u_{ak}+\lambda) &&(k\ne b),\\
 v^3_{la}&=v^3_{lj}+2(u_{jb}+\lambda) &&(j\ne a).
\end{aligned}                                                         \tag{3}
\]
In particular the 49 unchanged products outside the selected row and column cannot be flopped individually across a facet of this chamber. There are 14 remaining individual ruling facets. Sections 2–3 give an absolute sufficiency proof, including curves away from all these strata.

## 2. The common blowup and the seven planes

Let \(P=H_1-E_{1h}\) define the direction morphism. In the notation of B021, choose a direction patch \(v_i=1\) and one of the two row ratios \(r\) on \(G=G_{ab}\). With \(Q_1(x_0,x')=x_0x'+q(x')\) the actual graph has coordinates
\[
 Q_2=\alpha v+\beta q(v),\qquad Q_3=r(\alpha v+\beta q(v)),\qquad
 x_1=[\alpha:\beta v].
                                                                    \tag{4}
\]
The first-slot expression is initially rational along \(G\). The last two octad triples have analytic inverses near their basepoints. The scalars across the second \(r\)-patch become \(r\alpha,r\beta\) and across direction patches change with weights 1,2. Thus the germ is exactly the two normal lines \(\mathcal O(-1,-1)\oplus\mathcal O(-1,-2)\) on the product. The ordinary small contraction over the direction plane forgets the column ratio in the rank-one matrix with rows \((\alpha,\beta)\), \((r\alpha,r\beta)\). Its opposite records their common row ratio \([A:B']\). We denote the second homogeneous coordinate by \(B'\) to distinguish it from the marked divisor \(B\). The projective opposite exists at this individual facet by B021. The two ratio charts and the common blowup identify its analytic neighbourhood with the other smooth small resolution over every direction. These chart descriptions identify it throughout the exceptional locus.

For \(p:\widehat M=\mathrm{Bl}_{G}M\to M\) and \(q':\widehat M\to N\), let \(J\) be the exceptional divisor. With the convention that projectivization parametrizes lines, put
\[
 V_0=\mathcal O_{\mathbb P^2}(-1)\oplus\mathcal O_{\mathbb P^2}(-2),\quad
 G^+=\mathbb P_{\mathbb P^2}(V_0),\quad \xi=\mathcal O_{G^+}(1).
\]
Then \(J=\mathbb P^1_r\times G^+\) and \(J|_J=\mathcal O_{\mathbb P^1}(-1)\boxtimes\xi^{-1}\). The map \(q'\) forgets \(r\) on this product. With \(h_v\) the direction hyperplane, the marked pullback and restriction are
\[
 (q')^*D_N=p^*D_M+u_{ab}(D)J,\qquad
 D_N|_{G^+}=t(D)h_v+\lambda(D)\xi.                                 \tag{5}
\]
Indeed the difference of the two pullbacks is supported on \(J\), and the pullback from \(N\) has zero \(r\)-degree. On the opposite exceptional ruling the degree is \(-u_{ab}\). This also identifies the numerical spaces in both directions: if one marked line is numerically trivial the corresponding exceptional fibre degree is zero, the pullbacks agree, and curve lifting gives numerical triviality on the other variety. Smoothness identifies their line class groups in codimension one. The \(K\)-trivial form on \(M\) has unchanged divisor on smooth \(N\).

On \(G^+\) the map to the first coordinate is \(([v],[A:B'])\mapsto[A:B'v]\). This is the incidence graph of projection from \(p_{1h}\), hence \(G^+\simeq\operatorname{Bl}_{p_{1h}}\mathbb P^3\). Its first hyperplane class is \(\xi-h_v\) by (5), or by the two coordinate weights in (4). The line \(\xi\) is ample since it is the sum of the two hyperplane pullbacks in the closed graph in \(\mathbb P^2\times\mathbb P^3\). This identifies both the new centre and its *base* curve behaviour.

Fix \(l\ne h\), and let \(v_l\) be the chord direction, \(q(v_l)=c_lv_l\) in a chosen affine normalization. On the old unselected surface \(F_l=F_{lab}\simeq\mathbb F_1\), the plane hyperplane \(H\), exceptional section \(e\) and ruling \(f=H-e\) satisfy \(D_M|_{F_l}=d_lH+u_{ab}f\). The graph chart of \(F_l\) at its section has \(v=v_l\) and \(\alpha=-c_l\beta\); away from the section the first point is \(p_{1l}=[-c_l:v_l]\), and the two other rows vanish. In particular the centre ideal \((\alpha,\beta)\) restricts to the reduced Cartier equation \((\beta)\). The strict transform of \(F_l\) on the blowup is \(F_l\) itself, and \(J\) cuts its section \(e\) with order one. Along \(e\) the row ratio is fixed at \([-c_l:1]\), so \(q'\) collapses \(e\) to one point over \(v_l\). Formula (5) restricts to
\[
                  d_lH+u_{ab}(f+e)=n_lH.                            \tag{6}
\]
It gives the line degree after the ordinary surface blowdown.

To identify its scheme and its normal germ, on \(B'\ne0\) put \(z=A/B'\) and write the two rows of the matrix as \(\beta_2(z,1)\), \(\beta_3(z,1)\). Then
\[
 x_1=[z:v],\qquad Q_2=\beta_2Q_1(x_1),\qquad Q_3=\beta_3Q_1(x_1).
                                                                        \tag{7}
\]
This is precisely the first-summand chart of the old column incidence \(Y\), with column direction \([1:\beta_2:\beta_3]\). At \(z=-c_l,\ v=v_l\) the triple \(Q_1\) is a system of local coordinates, and both other triples are étale coordinates also. Thus (7) restores a neighbourhood of the missing first-summand point of the old column plane. On the complement of this point the old plane lies outside the first-summand weighted centre, outside B019's \(h\)-selected surface and outside the present switch. The identification there is the original one, agreeing with (7) on their common open by the explicit functions. Hence the entire \(R_l\) is the old column \(\mathbb P^2\) near this octad triple, with the germ of its rank-one \(3\times3\) column resolution. Concretely the matrix is \((z_i y_\nu)\), \([z_1:z_2:z_3]\) its column line, with three fibre coordinates \(y_\nu\) in \(\mathcal O(-1)\). This proves the actual neighbourhood \(\operatorname{Tot}\mathcal O_{\mathbb P^2}(-1)^{\oplus3}\), beyond the degree in (6). The seven \(R_l\)'s are pairwise disjoint. Each meets \(G^+\) exactly at the point of (7) with \(\beta_2=\beta_3=0\), over the distinct direction \(v_l\).

## 3. Sufficiency on all curves and the 385 extremal rays

Define the actual integral line
\[
\begin{aligned}
 K_0&=P+\left(2H_3+\sum_{j\ne a}E_{2j}\right)
        +\left(2H_2+\sum_{k\ne b}E_{3k}\right),\\
 Q&=H_1+K_0 .
\end{aligned}                                                          \tag{8}
\]
Every summand of \(K_0\) occurs on B021's generating list and has \(u_{ab}=0\). A multiple of \(K_0\) descends to the single-facet target \(W_s\) and is generated there. For completeness, the actual line descent for a signed rational line of zero degree follows by adding a large multiple of a relative-interior facet divisor of \(M\), using its rational nef generation, and identifying the two connected contractions by their null curves. Subtract the descended ample multiple. If the original zero-degree line is already nef, generation of the descended multiple follows by the connected pushforward. The same pullback on \(N\) is therefore nef and semiample.

The four original first-coordinate sections of \(H_1\) on \(N\) have no common base point off the 63 remaining \(G_{jk}\). They were the ordinary first coordinate away from all the products on \(M\). On the selected neighbourhood the row graph of (4) makes \(x_1=[A:B'v]\) an everywhere defined morphism, from either nonzero ratio entry. To see that these are sections of the *marked* line, the pullback of the hyperplane line agrees with it on the common big open, hence on the normal neighbourhood by codimension-two extension. The four coordinate sections agree by the same extension. Consequently for every complete curve outside, or not contained in, these 63 products, one can choose a member of this system not containing that curve and obtain \(H_1\cdot C\ge0\). This includes curves passing through any number of products or through the flopped locus. On every remaining product \(Q\) has bidegree \((u_{jk}(Q),0)\), with \(u_{jk}(Q)=0\) in the selected row or column and 1 otherwise. On \(G^+\) its restriction is \(\xi\). Together with nefness of \(K_0\) this proves \(Q\) nef on *all* of \(N\).

The marked \(H_1+H_2+H_3\) is big. On the initial \(X\) these lines give the map to the triple of first coordinates in \(\prod\mathbb P^3_i\); away from rank zero a nonzero row recovers the base value and generically recovers the point. Their sum is the pullback of the Segre polarization by a generically finite morphism. Sections of all marked multiples agree through the small maps by common prime valuations. The difference \(Q-(H_1+H_2+H_3)\) is the sum of \(P,H_2,H_3\) and the indicated effective exceptional divisors, hence has an effective representative. Thus \(Q\) is big as well as nef. The basepoint-free theorem on the smooth projective \(K\)-trivial \(N\) gives a generated multiple of this actual integral line. [Fujino, Theorem 2.2 with zero boundary](https://www.math.kyoto-u.ac.jp/~fujino/bpf-re06.pdf)

The degrees of \(Q\) are \(\lambda=1,\ t=0,\ n_l=0\) for all \(l\), and zero on the 14 displayed old rulings and the 98 displayed three-space tests. Its other entries follow from (3), or by substituting (8) in (1). Given any \(D\) satisfying (2), set \(L=D-\lambda Q\). Then \(u_{ab}(L)=0\). Equation (3) and the zeroes just listed show that every old \(u,t,d,v\) degree of \(L\) is nonnegative. In particular \(d_l(L)=n_l(D)\) and both formerly omitted three-space tests in each row are nonnegative. Conversely \(\lambda Q+L\), for \(\lambda\ge0\) and \(L\) on the old common nef face, satisfies (2). We have the direct sum in the marked real vector space
\[
          \operatorname{Nef}(N)
      =\mathbb R_{\ge0}Q\ \oplus\
        \bigl(\operatorname{Nef}(M)\cap\{u_{ab}=0\}\bigr).             \tag{9}
\]
For rational \(D\), the signed actual line \(L\) is nef on \(M\), and its generated multiple descends and pulls back on \(N\). Adding a suitable multiple of \(Q\) gives generation of the specified \(D\). For real \(D\) the finite decomposition below yields nefness and finite-real effectivity directly. The reverse inclusion in (2) already follows from the actual curves in §§1–2. Thus (9) is an equality of absolute chambers.

Explicitly the common facet in (9) is generated by
\[
\begin{array}{l}
 P,\ H_2,\ H_3,\\
 2H_2+2H_3+\sum_{l\in I}E_{1l}\quad
               (\varnothing\ne I\subseteq[8]\setminus\{h\}),\\
 2H_3+\sum_{j\in J}E_{2j}\quad
               (\varnothing\ne J\subseteq[8]\setminus\{a\}),\\
 2H_2+\sum_{k\in K}E_{3k}\quad
               (\varnothing\ne K\subseteq[8]\setminus\{b\}).
\end{array}                                                            \tag{10}
\]
Indeed in B021 all generators have \(u_{ab}\ge0\), so precisely its zero generators can occur on this face. This gives 384 distinct integral lines there and \(Q\) gives a 385th. All lines are generated after positive multiples and represent effective real rays.

Here are independent polyhedral checks of exact counts and minimality. For \(L\) on the common face use \(t\) and normalize \(L-tP\) by \(a_1=b_{1h}=b_{2a}=b_{3b}=0\), possible by the \(t\)-wall equality and the three line relations. The equality \(u_{ab}=0\) gives \(c=0\). Write the remaining exceptional coefficients \(b\) as \(-D_l,-X_j,-Y_k\) and put \(D_h=X_a=Y_b=0\). The cone in these linear coordinates is
\[
 t,D_l,X_j,Y_k\ge0,\qquad
 a_2/2\ge \max D+\max Y,\quad a_3/2\ge\max D+\max X.                 \tag{11}
\]
The labelled \(D_l\)'s here denote real numbers. Each of their seven inequalities is a facet, as are the fourteen \(X_j,Y_k\) and \(t\), by setting just that coordinate zero and taking strictly positive slacks and other free coordinates. For any \(a_2/2-D_l-Y_k\) with \(k\ne b\), choose positive data making \(l,k\) unique maxima in their lists, let only the second-slot slack vanish, and keep \(t\) and the other slack positive. Exchange \(X,Y\) and the two hyperplane coefficients for the third slot. These are 98 more independent facet witnesses. Strict data give full dimension 24 on the old common face, and (9) adjoins one independent coordinate with one more facet. Hence the number of facets is \(2+14+7+98=121\). Their displayed numerical normals represent genuine curves.

For extremality in (10), \(P,H_2,H_3\) are independent coordinate rays with all three height lists zero. Consider a first-slot subset generator: all its nonzero \(D_l\)'s equal one on that subset, and \(a_2/2=a_3/2=1\). In a nonnegative decomposition no other height can appear. Equality \(a_2/2=a_3/2=D_l\) at every supported index forces the same equalities separately in each summand, since each difference is nonnegative. Thus every summand is proportional to that generator. For a second-slot subset, the only nonzero heights are the supported \(X_j=1\) and \(a_3/2=1\), with equality there. The same argument applies, and likewise for \(Y_k\). This proves the 384 old-face rays are extreme. The direct sum gives all 385 extreme rays. In particular this smooth \(N\) and B021's smooth \(M\) have distinct nef facet counts. They are different unmarked isomorphism types, and their full marked chambers cannot be translates under any linear pseudo-automorphism action. The computation does not distinguish the 64 choices of \(s\) as unmarked varieties.

## 4. The adjacent exceptional loci on the projective fivefold

For a rational relative-interior class of any facet of (2), take its connected section contraction. By semiampleness and duality with the closed cone of curves, every null curve is proportional to the indicated test. To locate all such curves requires their actual positions.

| Facet | Number | Complete exceptional locus and map |
| --- | ---: | --- |
| \(\lambda=0\) | 1 | \(G^+\to\mathbb P^2_v\) over the original single plane of transverse nodes, giving the common contraction with \(M\). |
| \(t=0\) | 1 | The other 63 products \(G_{jk}\to\mathbb P^1_r\), simultaneously by their plane projections to the row-ratio base. |
| \(u_{jb}=0,\ u_{ak}=0\) | 14 | One of the remaining products maps to its direction plane by contracting its \(\mathbb P^1_r\) ruling. |
| \(n_l=0\) | 7 | One \(R_l=\mathbb P^2\) maps to a point with germ the cone over the Segre \(\mathbb P^2\times\mathbb P^2\). |
| \(v^2_{lk}=0,\ v^3_{lj}=0\) in (2) | 98 | One surviving second- or third-slot \(\mathbb P^3\) maps to a point, with its \(\mathcal O(-2)^{\oplus2}\) normal germ. |

For \(\lambda=0\) the face interior is exactly the interior of the old common wall. For \(t=0\), write \(D=\lambda Q+L\) as in (9). Here \(\lambda>0\) and the only old zero tests of \(L\) are \(t,u_{ab}\), by (3) and the strict remaining conditions. Every old \(L\)-null curve belongs to the union of products because \(H_1\) is negative on each nonzero nonnegative combination of the two generating null curve classes and its coordinate subsystem is free elsewhere. The class \(L\) descends through \(W_s\), so a \(D\)-null curve off the products would give an old \(L\)-null curve there by strict transform and (5). The new \(G^+\) has ample restriction \(\lambda\xi\). The old products each have bidegree \((u_{jk}>0,0)\), giving exactly the plane fibres. They retain the local germ over \(r\) of B019. For a remaining individual \(u\)-wall, \(H_1\) is negative on its ruling and has no base point off the remaining products by §3. The restrictions on that disjoint union select only one centre and its fibre direction. This transfers the transverse threefold node throughout that direction plane. Normality and the connected Stein maps identify the indicated images and local schemes as in B021.

For a \(v^2_{lk}\) curve, the effective \(E_{1l},E_{3k}\) have degree \(-2\). The whole neighbourhood of \(E_{1l}\) is disjoint from \(G\) on \(M\), by the zero first projection and the B021 chart. Thus its transform gains no exceptional part and the intersection still forces precisely the one second-moving three-space. The third-slot argument exchanges the last two slots. Its local germ and its small contraction equal the earlier weighted ones on this entire neighbourhood.

For \(n_l=0\), the generated lines \(P,H_2,H_3\) are constant on a curve proportional to \(n_l\), by direct substitution into (1). All three pull back through \(W_s\) and on \(N\) give their original coordinate morphisms. When one of \(Q_2,Q_3\) is nonzero, the pair determines the first-net fibre value and a fixed direction fibre can contain a curve only along a chord at some \(v_m\). Its degree is \(d_m=n_m+\lambda>0\). This includes cases where just one last-slot point is an octad point. At an unselected double pair, the B021 complete fibre has \(G_{jk}\) and the seven ruled surfaces. Here \(t,u_{jk},d_m>0\), so all restrictions are ample (on \(\mathbb F_1\) both the ruling and negative section have positive degree). At \(s\) the whole pair fibre is \(G^+\cup\bigcup_mR_m\), as follows from the old complete fibre by the surjective common blowup, (6) and (7). The restriction to \(G^+\) is ample and the seven plane degrees are \(n_m\). Only \(R_l\) is contracted. The compact fibre is this entire plane. Its normal model in (7) contracts by the \(3\times3\) matrix entries, giving the normal affine cone on \((\mathbb P^2\times\mathbb P^2,\mathcal O(1,1))\). The vertex ideal pulls back to the three reduced normal coordinates in each column chart. The proper normal contractions with these same connected fibres identify as germs by their structure-sheaf pushforwards. Thus the section contraction has the asserted actual local model, including its reduced fibre. The other resolution records the row direction, with another smooth plane replacing \(R_l\).

Every row of the table gives a small projective contraction of relative numerical rank one. There is an effective divisor of negative degree on each ray: respectively \(E_{2a}\) for \(\lambda\), \(H_1\) for \(t\) and the remaining \(u\)'s, \(B\) for each \(n_l\), and \(E_{1l}\) for the displayed \(v\)'s. Its sufficiently small positive rational coefficient gives a klt perturbation with negative adjoint on the contraction. Flip existence gives a projective opposite with relatively ample transformed polarization. For the plane this agrees with the smooth row resolution in the rank-one chart: the inverse column hyperplane takes positive degree on the row plane by the common \(\mathcal O(-1,-1)\) exceptional divisor, so its complete relative divisorial Proj recovers that row resolution locally. Positive degree polarizes the original model, zero degree descends after a multiple by the interior-shift argument on the complete new nef face, and negative degree differs from a positive multiple of the opposite polarization by a descending line. Thus each fixed individual target has exactly the source, its opposite and the target itself as its projective normal small marked models. The weighted types can have a singular opposite. [BCHM, Corollary 1.4.1](https://arxiv.org/pdf/math/0610203)

## 5. What happens to the entire chord threefold

Let \(C_l\subset M\) be B021's exceptional \(\mathbb P^1\)-bundle over \(\operatorname{Bl}_{64}S_l\), where \(S_l=C_{2,l}\times C_{3,l}\) is the product of the two smooth elliptic fibres at the first chord's base value. It contains \(F_l\) above the exceptional curve over the pair \(s\). Its intersection with \(G\) is the section \(\sigma_l=\mathbb P^1_r\times\{v_l\}\). In the graph chart \(U=q_\perp-q_iv_\perp\) is an étale pair of direction coordinates centered at \(v_l\). The old chord contraction reads \(K=\beta U\) where \(K=(Q_2)_\perp-(Q_2)_i v_\perp\). Its exceptional threefold here is exactly \(U=0\), so \(C_l\) has coordinates \(r,\alpha,\beta\), and \(I_G|_{C_l}=(\alpha,\beta)\). This is scheme-transverse along \(\sigma_l\) and gives \(N_{\sigma_l/C_l}=\mathcal O_{\mathbb P^1}(-1)^{\oplus2}\) on its two \(r\)-patches. Hence the proper transform on the common blowup is the blowup of \(C_l\) in \(\sigma_l\); its exceptional quadric is \(\mathbb P^1_r\times\mathbb P^1_{[A:B']}\). The other projection collapses the first ruling. This is the ordinary Atiyah flop *inside the chord threefold*. Its smooth result \(C'_l\subset N\) is cut out locally by \(v=v_l\) near \(G^+\) (the two directions remain coordinates), and agrees with \(C_l\) elsewhere except along this modification.

Write \(L_l\subset G^+\) for the fibre over \(v_l\), parametrized by \([A:B']\); it maps isomorphically to the first chord under \(x_1\). It meets \(R_l\) transversely **as a curve to the plane divisor in the smooth threefold \(C'_l\)** at the point corresponding to \(p_{1l}\). In the fivefold, \(G^+\) and \(R_l\) themselves are complementary-dimensional and transverse at this same point by (7). The underlying pair fibre of \(C'_l\) is \(R_l\cup L_l\). It meets each of the other directions over the chosen pair in the empty set.

More precisely let \(\bar S_l=\operatorname{Bl}_{63}S_l\) blow up every pair other than \(s\). The map \(C'_l\to \bar S_l\) is induced by the original pair map and the inverse-image blowup charts at the unchanged 63 points. Off \(s\) these are B021's bundle charts, and on a neighbourhood of \(s\) use the two elliptic parameters \(T_2=(Q_2)_i,\ T_3=(Q_3)_i\) as actual local parameters in their respective fixed fibre curves. The octad étale coordinates justify these choices. On \(v=v_l\) the rows are parallel to the same fixed direction. On the chart (7),
\[
              T_1=z+c_l,\qquad T_2=\beta_2 T_1,\qquad
                        T_3=\beta_3 T_1 .                              \tag{12}
\]
On the other column charts at \(R_l\) these are exactly the three blowup charts of \(\mathbb A^3_{T_1,T_2,T_3}\) at its origin: fixing the common row direction leaves \(\mathcal O_{\mathbb P^2}(-1)\) inside the three copies of that line. On the chart centred at \(p_{1h}\) use \(z'=B'/A\) and rows \(\alpha_m(1,z')\). There \(T_m=\alpha_m(1+c_l z')\), \(m=2,3\), with the factor a unit near \(z'=0\). Away from \(p_{1l}\) the corresponding factor is nonzero in either first-coordinate chart. The pair map there is smooth with one free parameter on the chord.

In the \(T_1\)-chart the scheme fibre over \(s\) has ideal \(T_1(\beta_2,\beta_3)=(T_1)\cap(\beta_2,\beta_3)\). In each of the other column charts some \(T_2\)- or \(T_3\)-direction is a unit in the projective direction, and the ideal is the single reduced radial parameter. Away from \(R_l\) the remaining line is a reduced smooth fibre by the preceding coordinates. Thus the whole special fibre is the *reduced* union of the plane and that line. Take a base curve through \(s\) with general tangent, for example \(T_3=cT_2\) in these analytic parameters. On its strict family the projective directions at the origin satisfy \(z_3=cz_2\); one line in \(R_l\) occurs with multiplicity one together with \(L_l\). The limiting numerical chord degree is exactly \(n_l+\lambda=d_l\), recording an actual degeneration and both components' degrees.

Let \(N\to Z_l\) be the individual \(n_l\)-contraction. Inside \(C'_l\) it contracts just \(R_l\); locally (12) is the blowdown \(\mathrm{Bl}_0\mathbb A^3\to\mathbb A^3\), and the other local charts are unchanged. Its image \(\bar C_l\) is smooth. Near that image point it is the smooth subspace in the Segre cone where the common row direction is the specified constant \([v_l]\), i.e. three free scalar row multipliers. The map to \(\bar S_l\) becomes projection \((T_1,T_2,T_3)\mapsto(T_2,T_3)\) there. It is already a smooth \(\mathbb P^1\)-fibration away from this region by the original bundle and the \(z'\)-chart. Its special fibre after blowdown is the strict first-axis line, completed by the remaining part of \(L_l\), mapping isomorphically to the whole projective first chord. The local regular functions \(T_m\) and the old global pair maps agree on the common open, so these descriptions give the pair morphism over \(\bar S_l\) (the blowups at the unchanged points can also be obtained by their invertible pulled-back ideals). The marked Cartier line \(H_1\) has \(n_l(H_1)=0\), hence descends as a rational line. In fact its restriction to \(\bar C_l\) has an integral degree-one line: on \(C'_l\), \(H_1\) is trivial on \(R_l\) and the restriction \(C'_l\to\bar C_l\) is the blowup at a smooth point. Its Picard group is the pullback Picard group plus the integral exceptional divisor, whose restriction is \(\mathcal O_{R_l}(-1)\). The exceptional coefficient is therefore zero. Degree is one on ordinary and unchanged special ruling fibres, and \(\lambda(H_1)=1\) on \(L_l\). Cohomology and base change with evaluation now identify \(\bar C_l\) with a projective bundle over \(\bar S_l\). In particular the contracted plane in the chord threefold recovers a smooth point, even though its ambient fivefold image has a rank-one \(3\times3\) cone singularity.

## 6. Seven independent plane choices and the global scope

In (9) take \(\lambda,t>0\), all \(X_j,Y_k>0\) away from the designated zeroes, all \(D_l=0\), and positive slacks in (11). An integral choice gives a generated multiple and therefore a connected projective contraction \(g:N\to Z_*\) whose null tests are exactly the seven \(n_l\). Every nonzero nonnegative combination of their curves is killed by \(H_2,H_3,P\). The fixed-pair analysis of §4 applies simultaneously: all chord degrees away from \(s\) equal \(\lambda>0\), all other pair fibre restrictions are ample, \(G^+\) has ample restriction and every \(R_l\) is contracted. This accounts for every positive-dimensional fibre. The seven planes are disjoint, and the direction distinguishes their images since \(P\) factors through \(g\). Thus \(Z_*\) is smooth off seven isolated Segre vertices with the local contraction of §4. The relative numerical rank is seven, since \(n_l=-c-b_{1l}-b_{2a}-b_{3b}\) takes all seven rational values independently by varying the seven \(b_{1l}\)'s. The map is birational by its curves and is small.

Every vector in \(\{+,0,-\}^7\) is realized by a marked rational divisor with these seven degrees. To verify global projectivity and exhaustion, delete the other six vertices to form one Zariski open around each vertex. Every single-plane contraction \(N\to Z_l\) factors the simultaneous one. Over its corresponding open \(Z_l\to Z_*\) is an isomorphism, by the proper normal singleton-fibre criterion. On that open, positive degree gives a relatively ample line on the column resolution. Negative degree gives a relatively ample line on the projective row opposite in §4, since subtracting a positive multiple of the flipped polarization leaves a zero-degree line that descends. In the zero case a multiple descends to the common base. All these are statements about actual rational lines. On the normal simultaneous target, push the test divisor into its Weil divisor class group. Every graded divisorial sheaf on each open agrees with the appropriate model's relative section sheaf after passing to a common multiple, by the common function field and codimension-one valuations. Its Veronese algebra is locally finitely generated on this finite cover. A further common Veronese is relatively generated in degree one, so its global relative Proj is projective and realizes precisely these local choices. Conversely a relatively ample Cartier line on any projective normal small model gives that same complete algebra and recovers the model. Distinct signs give different marked small morphisms, distinguished by the two incidence rulings or the identity. With a zero sign the Segre vertex is non-Q-factorial (a nonzero line degree on its small resolution obstructs Cartier pullback). Both strict choices are smooth. This proves the announced \(2{,}187\) marked models and \(128\) smooth marked models over this fixed \(Z_*\).

The regular group of \(N\) has finite numerical image by its action on the primitive integral extremal rays spanning (9). A rational dual linear functional with trivial stabilizer gives an ordinary domain by minimizing on orbits; equality of any nontrivial comparison is confined to its supporting hyperplane and misses the interior. Under any normal connected projective contraction \(N\to Z\), numerical pullback is injective and detects nefness by projective curve lifting. Therefore \(\operatorname{Nef}(Z)\) is rational polyhedral, and rational nef lines pull back to specified generated multiples whose sections descend by connected pushforward. The same finite-group argument proves ordinary Cartier A on each such target. The finitely many faces of (9) give finitely many connected target isomorphism types from this \(N\), because two semiample classes interior to the same face have the same null curves and hence contract each other's connected fibres. All further connected contractions from those targets compose with this one.

One concrete next question is the complete absolute chamber after changing one of the seven recovered planes \(R_l\) to its row resolution. Its common blowup has exceptional \(\mathbb P^2\times\mathbb P^2\). The present \(G^+\simeq\mathrm{Bl}_{p_{1h}}\mathbb P^3\) meets that plane transversely at the chord endpoint, and the chord threefold contains the plane as the exceptional divisor of a point blowup. The transforms of its ruling through that point, the resulting new plane lines and the 14 surviving row/column walls give explicit first tests. A finite cover of the absolute effective movable cone by actual pseudo-automorphisms of this fivefold and unrestricted absolute and relative A/B/C remain open. [Exact chamber and incidence checks](check_single_ruling_flop_r022.py) · [Recorded output](check_single_ruling_flop_r022.out)

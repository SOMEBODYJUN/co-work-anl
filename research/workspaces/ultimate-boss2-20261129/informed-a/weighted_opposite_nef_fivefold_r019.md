# The absolute nef cone after the simultaneous weighted flop of sixty-four three-spaces

Informed-A R019, author /root/boss2_ideas_resume_r019. Research candidate for nonauthor review.

## Statement

Let \(X=N_1\times_{\mathbb P^2}N_2\times_{\mathbb P^2}N_3\) be the smooth projective complex fivefold formed by the three transverse general elliptic nets of R018, with zero boundary. Each \(N_i\) is the blowup of \(\mathbb P_i^3\) at the eight labelled points of the net. Let \(Y\) be the column incidence obtained by switching all 512 section planes. Let \(Y^+\) be the projective terminal \(\mathbb Q\)-factorial model obtained from \(Y\) by switching the 64 disjoint three-spaces with the first factor moving. They are indexed by the two octad labels \(j,k\) in the other slots. Both markings are small and crepant. All cones in this note are absolute. We use the complete nef cone and generation theorem on the horizontal models and the existence and local equations of this particular weighted flop from the following two inputs. [R018 horizontal chamber](horizontal_chambers_fivefold_r018.md) and [R018 weighted contraction](weighted_second_flop_fivefold_r018.md)

Write \(B\) for the marked class of the original \(\mathbb P^2\) hyperplane, \(H_i\) for the ambient hyperplanes and \(E_{ih}\) for the strict transforms of the exceptional divisors. There are the actual line relations \(B=2H_i-\sum_hE_{ih}\) on the smooth models, and the same Weil class relations on \(Y^+\). Present a rational or real class by
\[
 D=cB+\sum_{i=1}^3\left(a_iH_i-\sum_h b_{ih}E_{ih}\right).
\]
The following are degrees on the *smooth* column model. On a column plane over \((h,j,k)\) the line degree is \(p_{hjk}=-c-b_{1h}-b_{2j}-b_{3k}\). The line degrees on the three-spaces with moving slot \(i\) are
\[
 e_{1;jk}=a_1+2c+2b_{2j}+2b_{3k},\quad
 e_{2;hk}=a_2+2c+2b_{1h}+2b_{3k},\quad
 e_{3;hj}=a_3+2c+2b_{1h}+2b_{2j}.
\]
The presentation may be used without any normalizing convention.

**Theorem.** In the marked 25-dimensional Cartier numerical space, the complete closed nef cone of \(Y^+\) is
\[
 \boxed{\quad e_{1;jk}\leq0,\qquad e_{2;hk}\geq0,\qquad
 e_{3;hj}\geq0,\qquad p_{hjk}\geq -e_{1;jk}/2
 \quad\text{for every }h,j,k.\quad}                                      \tag{1}
\]
The last inequalities are just \(a_1\geq 2b_{1h}\) for all eight \(h\). Every rational nef line has a globally generated positive Cartier multiple. In particular the entire nef cone is contained in the cone of finite real effective Cartier sums. The integral marked Weil divisor
\[
                       D_*=-B+H_1+3H_2+3H_3                                \tag{2}
\]
itself is ample as a \(\mathbb Q\)-Cartier divisor. Its Cartier index is exactly two. Thus (2) lies in the *open* chamber despite missing every horizontal chamber up to every original-fibration-preserving pseudo-automorphism, as shown in R018.

## The common resolution and the necessary inequalities

Recall the actual incidence description on \(Y\). A line \(\ell\) in \(\bigoplus_i\mathcal O(2H_i)\) contains the three columns of the net matrix. The column plane \(P_{hjk}\) parametrizes all such lines at a triple of zero rows. In the centre \(Z_{jk}\) the last two slots are the chosen octad points and \(\ell\) is the first summand. Its first coordinate runs over \(\mathbb P^3\). The other two types of three-spaces are disjoint from every \(Z_{jk}\), since their incidence lines are distinct summands even at a triple of zero rows. A plane \(P_{hjk}\) meets exactly its own \(Z_{jk}\), at its first-summand point.

Let \(s:U\to Y\) be the ordinary blowup of the 64 centres. There is a morphism \(q:U\to Y^+\). In the tubular charts of R018 the old model is the total space of \(\mathcal O_{\mathbb P^3}(-2)^{\oplus2}\), with fibre coordinates \(t_2,t_3\). The blowup records \([t_2:t_3]\). This is precisely the ratio retained by the new small model, and on each chart its other coordinates are the even quadratic monomials in the four homogeneous first-slot coordinates times either \(t_2\) or \(t_3\). They are regular on the blowup. Thus the identity on the common open extends over every exceptional divisor and contracts its \(\mathbb P^3\) factor. This also proves the assertion using the analytic tubular identifications of R018, since the resulting holomorphic map between the projective varieties is algebraic by its graph. The exceptional divisor \(F_{jk}\) is \(\mathbb P^3\times\mathbb P^1\). Its normal line is \(\mathcal O(-2,-1)\), the tautological subline of the pulled-back old rank-two normal bundle.

The two marked rational Cartier divisors on the common resolution agree away from the \(F_{jk}\). Restriction to a line of the contracted \(\mathbb P^3\) gives the unique exceptional corrections
\[
               q^*D^+ = s^*D + \sum_{jk}(e_{1;jk}/2)F_{jk}.              \tag{3}
\]
Here actual strict transforms can be used with compatible rational representatives. Restriction to \(F_{jk}\) has bidegree \((0,-e_{1;jk}/2)\). In particular numerical triviality on either model implies numerical triviality on the other, using (3) and curve lifting through \(s,q\). Smallness identifies the Weil class groups and \(\mathbb Q\)-factoriality makes all these classes rational Cartier. Thus the 25-dimensional numerical identification is legitimate despite the singularities. Local index two along the exceptional curves can necessitate clearing a denominator.

A nef class on \(Y^+\) has \(u_{jk}:=-e_{1;jk}/2\geq0\) by the new exceptional curve. The unswitched three-spaces in the other two directions give \(e_2,e_3\geq0\). Finally, the ideal of \(Z_{jk}\) restricted to \(P_{hjk}\) is the ideal of its first-summand point, with its reduced scheme structure. To see this, near the point the tubular chart has local coordinates on the first \(\mathbb P^3\) and \(t_2,t_3\). The plane keeps the first coordinate at the octad point and varies \(t_2,t_3\), and the centre sets \(t_2=t_3=0\). A line in this plane through the point meets the centre to order one. Its strict transform has degree \(p_{hjk}-u_{jk}\) in (3), and maps to a curve because the line off the point lies in the isomorphism locus. This proves necessity in (1).

## Global sections along the two sets of exceptional divisors

Put \(T_2(J)=\sum_{j\in J}E_{2j}\), \(T_3(K)=\sum_{k\in K}E_{3k}\), and let \(A=[8]\). The following marked rational lines are semiample on \(Y^+\) for every subset:
\[
                R_J=2H_3+T_2(J),\qquad S_K=2H_2+T_3(K).                \tag{4}
\]
In particular \(R_A=S_A=-B+2H_2+2H_3\). To prove (4), it is important that \(B+T_2(J)\) on the smooth column model has enough sections *on \(T_2(J)\)*. We give the details.

On the original \(X\) the divisor \(G_J=B+T_2(J)\) is pulled from \(N_2\) and has a globally generated multiple. This is the one-factor net calculation of R018. For \(J=\varnothing\) it is \(B\). For \(J\ne\varnothing\), its one-factor representative \(2H_2-\sum_{j\notin J}E_{2j}\) is nef: off the exceptional planes use \(B+T_2(J)\), and on the planes use the second expression. Its cube is \(|J|>0\) and \(K_{N_2}=-2B\), so basepoint freeness applies. On an old simultaneous section plane with second label \(j\in J\), the restriction of \(G_J\) has degree zero and is trivial.

The original and column models have the same global sections of corresponding actual lines since they are normal and small birational. The strict transform of a generated multiple of \(G_J\) has a section nonzero at each point of \(T_2(J)\) on \(Y\). Away from the 512 planes use the isomorphism. On a column plane meeting \(T_2(J)\) the second label belongs to \(J\). Indeed the equation that the projection of \(\ell\) to the second summand vanish cuts out \(\sum_j E_{2j}\) and its component \(E_{2j}\) lies over the indicated second octad point. On the common blowup of the *first* operation the two pullbacks of \(G_J\) agree near this plane: the exceptional correction is its degree on the old plane, here zero. A section chosen nonzero at one point of that old plane is therefore nonzero on the whole exceptional product and gives a section nonzero on the new plane. The degree-zero assertion on the old plane is essential, since this transform can have base points elsewhere on \(Y\).

On \(Y\) the scheme intersection of \(T_2(J)\) and \(T_3(A)\) is exactly the disjoint union of the \(Z_{jk}\) with \(j\in J\). The two vanishing projections of \(\ell\) force it to be its first summand and force both corresponding rows to vanish. Thus they give precisely those centres set-theoretically. At their points the two equations are units times \(t_2,t_3\), respectively. Components in a given slot have distinct fixed octad points. For completeness, the divisors of the vanishing projections have multiplicity one: off the zero-matrix planes the row incident description agrees with the old reduced exceptional prime at its generic point, where a nonzero other row trivializes the common direction and the row scalar is a simple equation. The omitted planes have codimension three. Cartier divisors on smooth \(Y\) are determined by these prime multiplicities. The equations at each centre therefore give the indicated reduced scheme intersection everywhere.

Use the two expressions
\[
                    R_J=2H_3+T_2(J)=G_J+T_3(A).                       \tag{5}
\]
The equality is one of actual line classes by \(2H_3=B+T_3(A)\). Choose \(m>0\) for the generation just proved for \(G_J\). Multiplication by the \(m\)-th powers of the equations of \(T_2(J)\) or \(T_3(A)\), respectively, gives two global subsystems of \(|mR_J|\). The first uses the free system \(|2mH_3|\), the second \(|mG_J|\). Both vanish to order at least \(m\) along every centre with \(j\in J\). Off those centres their lifts have no common base point: off \(T_2(J)\) use the first, and on \(T_2(J)\) off \(T_3(A)\) use the second. At a point of \(F_{jk}\) over a centre with \(j\in J\), take the first subsystem if the \(t_2\) direction is nonzero and the second if the \(t_3\) direction is nonzero. The residual section can be taken nonzero at the underlying point. After division by the \(m\)-fold exceptional factor its leading normal term is a nonzero scalar times the corresponding direction's \(m\)-th power. At all remaining centres the first subsystem already has a nonvanishing section. This proves global generation of
\[
                    m s^*R_J - m\sum_{j\in J,\,k\in A}F_{jk}
\]
on the entire blowup. The old \(e_1\)-degrees of \(R_J\) are \(-2\) for \(j\in J\) and zero otherwise. Thus this is (3) for \(mR_J^+\), increasing \(m\) to clear Cartier indices if necessary. A proper birational map to a normal variety has \(q_*\mathcal O_U=\mathcal O_{Y^+}\); the projection formula and surjectivity descend generation for that Cartier multiple. Exchanging slots two and three proves the statement for \(S_K\).

## Every class satisfying the inequalities

On the smooth column model \(Y\) the previous chamber theorem specializes to \(p_{hjk}\geq0\) and \(e_{i;\cdot}\geq0\) for all indices. Indeed every old section degree is nonpositive there. Substituting its negative for each exceptional correction in the old pair-line tests cancels the two moving labels and gives \(e_i\). Every rational class in this old nef cone has a generated multiple.

For a rational \(D\) satisfying (1), let
\[
 M_2=\max_j b_{2j},\quad M_3=\max_k b_{3k},\quad
 x_j=M_2-b_{2j},\quad y_k=M_3-b_{3k},\quad
 w=-a_1/2-c-M_2-M_3.
\]
Then \(u_{jk}=w+x_j+y_k\), with \(w=\min_{j,k}u_{jk}\geq0\). Put \(x_{\max}=\max_j x_j\), \(y_{\max}=\max_k y_k\). Form the following finite rational nonnegative sum \(T\) of divisors (4):
\[
 T=w R_A+\int_0^{x_{\max}}R_{\{j:x_j\ge v\}}\,dv+
               \int_0^{y_{\max}}S_{\{k:y_k\ge v\}}\,dv.                \tag{6}
\]
Each integral means a finite sum with coefficients the lengths of the intervals between successive distinct labels, using an interior point of each interval.

On the column planes \(R_J\) has degree \(\mathbf1_{j\in J}\), and its degrees on the three types of three-space, in order, are
\[
                  -2\mathbf1_{j\in J},\qquad 0,\qquad
                         2(1-\mathbf1_{j\in J}).
\]
These follow either from the displayed formulas for the degrees or from \(E_{2j}|_{Z}=\mathcal O(-2)\) when the fixed second label is \(j\), the empty intersection when the second summand is the moving one, and the ambient hyperplane degrees. The formulas for \(S_K\) exchange slots two and three. Consequently
\[
 \begin{split}
  p_{hjk}(T)&=u_{jk},       &e_{1;jk}(T)&=-2u_{jk},\\
  e_{2;hk}(T)&=2(y_{\max}-y_k), &e_{3;hj}(T)&=2(x_{\max}-x_j).
 \end{split}                                                         \tag{7}
\]
For any \(k_0\) maximizing \(y_k\), \(e_{2;hk}(D)-2(y_{\max}-y_k)=e_{2;hk_0}(D)\ge0\). The same argument with any maximizing \(j_0\) applies to \(e_3(D)\). Thus \(D-T\) satisfies every old nef inequality and has zero degree on all 64 old centres. This uses the full list for \(Y\) and pays positivity on curves away from the centres.

A multiple of \(D-T\) is globally generated on \(Y\). Its marked transform has the very same pullback on \(U\) by (3), so a Cartier multiple is globally generated on \(Y^+\). The transforms of all summands of (6) have already been proved semiample there, with specified line classes. Clearing their finitely many denominators and generation indices proves semiampleness of \(D^+\). Rational points are dense in the rational polyhedral cone (1) and the nef cone is closed, so the equality holds over the reals. Choosing generated multiples on its finitely many rational generators shows inclusion in the actual finite-sum effective Cartier cone.

For (2), the three degrees are \((-1,1,1)\) and \(p=1\) for all labels. Every inequality in (1) is strict. The ample cone is the interior of the nef cone for a projective variety, so \(D_*^+\) is ample. Its restriction character at each transverse \(\mathbb A^4/\{\pm1\}\) singularity is odd by the old degree \(-1\). The odd character module needs the four independent linear monomials modulo its maximal ideal, and is nonprincipal; its reflexive square is trivial. Away from the exceptional curves the model is smooth. Hence \(2D_*^+\) is an actual ample Cartier line and \(D_*^+\) has index exactly two.

The full faithful regular group on \(N^1(Y^+)\) is finite because the cone is pointed, spanning and rational polyhedral. An integral automorphism permutes its finitely many primitive ray generators. A rational covector with trivial stabilizer gives a closed ordinary domain by minimizing it along each finite orbit: at an interior point all the nonidentity linear comparisons are strict. Thus ordinary A holds on this singular model. Every connected normal projective contraction of this one model is determined up to target isomorphism by the minimal nef face of an ample target pullback. Divisors in that face's relative interior have the same null curves, hence contract the same connected fibres, as can be seen by cutting out a curve dominating any positive-dimensional image of a fibre. The joint image of two such morphisms projects finitely and birationally to the normal targets. This gives finiteness for contractions *from this one source*.

The [exact integer check](check_weighted_opposite_r019.py) verifies the degree formulas for all 512 subset-labelled generators and checks (6) on 120 choices in the original coordinates, including odd degrees. The [recorded output](check_weighted_opposite_r019.out) concerns these finite arithmetic instances. Section generation and the equality on all real classes follow from the preceding geometric argument.

The weighted chamber covers new actual big movable classes on the original \(X\), since the markings are small and (2) has an ample multiple on \(Y^+\). There is still no argument furnishing finitely many chamber orbits for the full absolute pseudo-automorphism group of \(X\), or a descent process for all real effective movable classes. The uniform sourcewise relative bound and the arbitrary-dimensional original A/B/C remain open.

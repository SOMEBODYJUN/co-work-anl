# The actual changed-pencil operator and cyclic reduction on the finite-sum cone

Independent I022. Let \(R=\operatorname{Bl}_\Delta(Y\times_{\mathbb P^1}Y)\), with the twelve-nodal rational elliptic surface, plane cubic pencil, complex base field and zero boundary of R016. The base of the cone problem in this theorem is a point. Write \(F\) for the abelian surface fiber class, \(x\) for R016's marking, \(P_z=3L_z\) for the sum of the 27 marked surfaces of a marking \(z\), and \(H_z=4L_z-F\). Take the geometric map \(u\) of R018 with the specified R021 triangle, sign and origins. Its source carries \(H_x\) and its target carries the original pencil \(F\). Write
\[
                  U=u^*,\qquad V=u_*=U^{-1}.
\]
The marking of the original-pencil target determined by the 27 pushforwards is \(y\). Both numerical spaces use the same integral old-plane basis. I determine the pushforwards of all 27 individually, including the four prime assignments lost on the blown-up marked fiber. The supplied output gives the two full integral \(20\)-by-\(20\) matrices. In particular
\[
 UF=H_x,\quad UL_y=L_x,\quad U H_y=F,
 \qquad VF=H_y,\quad VL_x=L_y,\quad VH_x=F .
\]

On \(C_B=\overline{\operatorname{Mov}}(R)\cap\operatorname{Eff}(R)\), with finite nonnegative real sums in \(\operatorname{Eff}\), the following gives exactly one representative of every nonzero orbit of \(\langle U\rangle\):
\[
           \boxed{\quad\beta(D)\le0<\beta(D)+\operatorname{tr}Q(D)\quad}.       \tag{1}
\]
The integral numerator of \(\beta\) is given below. Both inequalities are rational linear on the entire numerical space. Their intersection with \(C_B\), even with the right boundary added, contains infinitely many distinct extremal rays in distinct cyclic orbits. In fact no rational polyhedral cone contained in \(C_B\) has cyclic translates covering \(C_B\). The subgroup and the actual cone in these assertions are essential. Additional elements of the full pseudo-automorphism group identify the exhibited rays.

## The markings in an integral lattice

Let \(a,e_i\in\Lambda=E(\mathbb C(z))\) be the Abel classes of the original plane line and the exceptional sections, in the R016 order. Write \(I_1=\{0,1,2\}\), \(I_2=\{3,4,5\}\), \(I_3=\{6,7,8\}\), \(h_j=2a-\sum_{i\in I_j}e_i\). We have \(e_4=0\) and \(\sum_i e_i=3a\). Use the integral basis
\[
                       \mathcal E=(a,e_0,e_1,e_2,e_3,e_5,e_6,e_7).
\]
For \(t\) in this basis the squared height is \(t^{\mathsf T}Gt\), with
\[
 G=nn^{\mathsf T}-\operatorname{diag}(1,-1,-1,-1,-1,-1,-1,-1),\qquad
 n=(3,1,1,1,1,1,1,1)^{\mathsf T}.
\]
Indeed on the plane blowup a chosen lift \(D\) in these eight basis classes has \(D.O=0\), \(D.F_Y=n^{\mathsf T}t\), and its projection to \(\langle O,F_Y\rangle^\perp\) is \(D-(D.F_Y)(O+F_Y)\). Taking negative intersection gives \(G\). It is integral unimodular. Write \(q(t)=t^{\mathsf T}Gt/2\).

A divisor column has the order
\[
  (A,k,B,\ \lambda_1[\mathcal E],\ \lambda_2[\mathcal E],\ d),
  \qquad Q=\begin{pmatrix}A&k\\ k&B\end{pmatrix}.
\]
The middle slots are coefficients of lattice vectors, with \(G\) used in height pairings. For a quotient row \(v=(p,r)\) and a target or source level \(t\), R006 gives the column
\[
       G_{v,t}=(p^2,pr,r^2,\ pt,\ rt,\ q(t)-1),\qquad F=(0,0,0,0,0,1).
\]
Zero slots in the latter expression have the indicated lattice dimensions. This includes the absolute constant because a section against itself has intersection \(-1\).

For a source mark the symbol \(E_i\) means \(q_j=e_i\), \(i\notin I_j\), in chord slot \(j\). For \(i\in I_j\), \(J_i\) means \(q_j=h_j-a+e_i\), the third point of the line joining the two basepoints of \(I_j\setminus\{i\}\). As \(q_1=p_1,q_2=p_2,q_3=a-p_1-p_2\), a source value in its third chord slot has positive sum-row level \(a-q_3\). All three target rows below are positive rows on the old square.

Set \(m=e_3,\ b=a-e_5,\ T=a-m,\ \delta=a-h_3\). On the target the names starting with \(A\) denote the first-row levels and those with \(B\) the sum-row levels. Their actual values are
\[
 \begin{array}{c|cccccc}
 \text{name}&A0&Ai\ (i=6,7,8)&APi\ (i=0,1,2)&AZ4&AZ5&Bi\ (0\le i\le8)\\ \hline
 t&0&e_i-b&e_i+\delta-b&T-b&T-e_5-b&T-e_i-b .
 \end{array}                                                               \tag{2}
\]
The name \(Wi\) denotes a second-row level. Their exact vectors in \(\mathcal E\) are
\[
 \begin{array}{c|rrrrrrrr}
 W0&0&0&0&0&0&0&0&0\\
 W1&-2&1&1&1&0&1&0&1\\
 W2&-2&1&1&1&0&1&1&0\\
 W3&-1&0&0&1&0&1&0&0\\
 W4&-1&0&1&0&0&1&0&0\\
 W5&-1&1&0&0&0&1&0&0\\
 W6&0&0&0&0&-1&0&0&0\\
 W7&0&0&0&0&-1&1&0&0\\
 W8&1&0&0&0&-1&0&-1&-1
 \end{array} .
\]
To recover this row from the geometry, its zero label is the image of \(M=(1,E_3)\). By I021 its centroid is \(y_2=(a+h_3-h_2-3m)/3\). Every other vertex is a root since any two distinct vertices have squared distance two. Among all roots take precisely those with \(q(3r-3y_2)=4\). This gives the eight entries displayed. An elementary complete root enumeration uses \(dA-\sum_{i\ne4}m_iE_i\) perpendicular to \(O,F_Y\). For a root \(\sum m_i=3d,\ \sum m_i^2=d^2+2\). Cauchy gives \(|d|\le4\), with equality impossible since it requires every \(m_i=\pm3/2\). After changing the overall sign, \(d=0\) gives one \(+1\) and one \(-1\), and \(d=1,2\) give three or six ones by subtracting the two equations. For \(d=3\), exactly one \(m_i\) is two and the other seven are one. The alternative of a single \(-1\) cannot give sum nine. These are all 240 roots. The nine vertices in each target row are checked to be distinct and pairwise at squared distance two.

## Source-to-target labeling

Each entry of this table is a strict pushforward by \(V\).

| Source chord slot | Source marks, in order | Images in the same order |
|---|---|---|
| 1 | \(E_3,E_4,E_5,\ E_6,E_7,E_8,\ J_0,J_1,J_2\) | \(W0,W6,W7,\ A6,A7,A8,\ B0,B1,B2\) |
| 2 | \(E_0,E_1,E_2,\ E_6,E_7,E_8,\ J_3,J_4,J_5\) | \(AP0,AP1,AP2,\ W2,W1,W8,\ B3,B4,B5\) |
| 3 | \(E_0,E_1,E_2,\ E_3,E_4,E_5,\ J_6,J_7,J_8\) | \(W5,W4,W3,\ A0,AZ5,AZ4,\ B6,B7,B8\) |

Here is how the geometry fixes the labels. The normalized triangle gives the three entries \(1E_3\mapsto W0,\ 3E_3\mapsto A0,\ 2J_3\mapsto B3\). On \(M\) the underlying quadric is the same on the two small models. A first-plane double section \(q_2=e_i\) for \(i=0,1,2\) maps to a first-ruling fiber through its \(Q\) center. The opposite section is the strict fiber through \(Q^*\) of the same first coordinate. Under the I021 ruling swap it pulls back to \(f_2-E_Q\), while its original class was \(f_1-E_Q\) for this same individual center. Its coordinate changes by \(h(f_2-f_1)=\delta\). This fixes \(2E_i\mapsto APi\) individually. In the other plane an original \(3J_i\), \(i=6,7,8\), is the double section with \(q_2=e_j+e_k-m\) for the two omitted indices \(j,k\). Pullback of its opposite strict fiber uses the same \(R\) center and changes \(q_2\) by \(-\delta\). The new \(q_2\) value is \(T-e_i\). This fixes \(3J_i\mapsto Bi\). All six are surviving strict intersections with the actual mark.

For the other labels use the preserved integral pairing on the projective contraction \(B_z(D,E)=P_z^+D^+E^+\). The R014 proof restricts both strict divisors to a general hyperplane missing all exceptional images on \(W_z\), hence applies to the actual \(u\) even when it crosses flops. On the 27 primes its diagonal is \(-12\), distinct same-color pairings are zero, and for different slots it is \(3\max(0,d_k-1)\), where \(d_k\) is the plane degree of the unique completed third value \(s\) in row \(k\). From \(\sum_{t\in T_k}S_t=3D_k-F_Y\) on the surface the degree equals
\[
                  d_k(s)=\frac{\sum_{t\in T_k}q(s-t)-8}{3}.                 \tag{3}
\]
Thus the two full labeled Gram matrices are obtained solely from the three already justified level sets at the two ends.

For specificity, the exhaustive finite check starts from the nine assignments just proved. For each unused source index \(i\) retain every unused target \(j\) whose pairing with *each* already assigned index agrees. Choose the smallest candidate-list size and its first source index, branch over all its targets, and impose the same condition recursively. Every completion of the nine assignments occurs, by induction on the number left. Exactly two bijections survive. They agree on 21 primes, including every visible strict intersection with \(M\). Both put the pair \((2J_4,3E_5)\) together at one residual point and \((2J_5,3E_4)\) at the other. The alternatives interchange those two points and simultaneously interchange the assignments of \(1E_4,1E_5\) to \(W6,W7\). The two actual projective lines resolve all six entries.

## The two labeled residual lines on the actual threefold

On \(R_x^{++}\simeq R_y^+\), R018's base ruling at a proper triple point is an ordinary exceptional curve in the blown-up reflected abelian surface. It meets the three marked elliptic curves at their three distinct tangent directions in this exceptional line. Their tangent lines are pairwise distinct by the unimodularity of the elliptic directions. Under the \(L_x\)-contraction this curve maps isomorphically to a projective line in \(W_x\subset\mathbb P^8\). Indeed the corresponding first-flopped curve for \(y\) has \(P_y\)-degree three, hence \(L_y\)-degree one. The restricted globally generated \(L_x\) maps the curve with degree one. In particular the image of the point on \(M\) lies in the projective span of the other two marked quadrics, since it is collinear with a distinct point on each.

Let \(p_4^*,p_5^*\) be the I021 reflected residual points \((144/41,-9747/29140)\), \((-167/12,-11913/310)\) in the two fixed quadric ruling coordinates. The following are ranks of rational vector spans in the actual nine-dimensional homogeneous coordinate space of \(W_x\). Write \(U_S\) for the four-dimensional vector span of the marked quadric with source label \(S\).

| Two quadric spans | Rank of their sum | After adjoining \(p_4^*\) | After adjoining \(p_5^*\) |
|---|---:|---:|---:|
| \(U_{2J_4},U_{3E_5}\) | 8 | 8 | 9 |
| \(U_{2J_5},U_{3E_4}\) | 8 | 9 | 8 |

Here are details for obtaining the ranks. The complete nine R016 sections give \(|L_x|\), which embeds \(W_x\) in \(\mathbb P^8\) by R017. On a marked quadric the restriction has rank four and is its complete \((1,1)\)-embedding. For any original plane basepoint \(P\) and second rational plane point \(Z\), use the chord \(PZ=[u:v:1]\) in dual coordinates and put \(z=-C_0(Z)/C_1(Z)\). Two roots of the binary cubic are specified by \(P,Z\), so its third affine root is \(-f_1/f_0-r_P-r_Z\) for the descending coefficients \(f_0,f_1,\ldots\). The checker uses only well-defined distinct roots and nonzero nine-tuples. The nine projective coordinates are the R016 linear combinations of the two lists of root covariants and the base sextics. The common marked-divisor denominator cancels wherever the computed vector is nonzero.

For \(3E_i\) place \(p_i\) in the third chord slot and \(Z=[r:1:h]\) in the second. For \(2J_i\) take \(Z\) on the joining line through the other two members of \(I_2\) and place \(Z\) in the second slot. Since all cubics already pass through those two basepoints, \(Z\) is the third point of this fixed join on its determined cubic away from them. Choosing a basepoint in the first slot gives the new ordered chord for the threefold point. In both calculations four linearly independent rational output vectors give the whole support span. On \(M\) compute at rational chord points both their nine-vectors and their Segre four-vectors using the old two marked projections of R018, with center indices \(6,3\). Four independent Segre vectors \(s_i\) and their images \(v_i\), together with a fifth point with nonzero coordinates \(s=\sum c_i s_i,\ v=\sum d_i v_i\), determine the rational linear embedding up to scalar by \(s_i\mapsto (d_i/c_i)v_i\). Its projectivization is the required embedding by the known complete restriction system. The remaining samples check it. Apply that same map to the explicit Segre four-vectors of \(p_4^*,p_5^*\) and adjoin each to each eight-column span. The replay uses exact rational elimination throughout.

Rank nine makes collinearity impossible for the indicated wrong assignment. Existence of the actual R018 ruling and the exhaustive two-element alternative force \(2J_4,3E_5\) at \(p_4^*\) and \(2J_5,3E_4\) at \(p_5^*\). A rank-eight membership test alone would not establish an actual secant line. This use of actual existence and the two rank-nine exclusions proves the table, with all source and target directions fixed.

## Both integral operators and the flop identities

List the 19 target primes in the order \(A0,A6,A7,A8,AP0,AP1,AP2,AZ4,AZ5,B0,\ldots,B8,W0\). For each use its source preimage from the table. Form the two column matrices
\[
 B_x=[S_1\ \cdots\ S_{19}\ H_x],\qquad
 B_y=[VS_1\ \cdots\ VS_{19}\ F].
\]
Here \(L_x,L_y\) are obtained by summing their respective 27 prime columns and dividing by three. Equations (2), (3), the level table and the eight-dimensional vector basis specify every entry in these matrices. Their signed determinants in the stated integral basis both equal \(-9\). The full actual operator is
\[
                         V=B_y B_x^{-1},\qquad U=B_x B_y^{-1}.               \tag{4}
\]
Both matrices, row by row in order, are in actual_operator_022.out. Both have integral entries and determinant one. The replay verifies all 27 images, \(V L_x=L_y,\ V F=H_y,\ V H_x=F\), and the three reverse identities. The characteristic polynomial of \(U\) factors as
\[
 (\lambda-1)^4(\lambda^2+\lambda+1)^3
 \big(\lambda^{10}-97\lambda^9-105\lambda^8-360\lambda^7+24\lambda^6
 -6\lambda^5-408\lambda^4-144\lambda^3-105\lambda^2-97\lambda+1\big).
\]
In particular \(U\) is not an involution. The two ends have the different actual \(x,y\) centroids of I021.

The old-model intersection and \(c_2\) tensors change by the actual flops. Let \(a_s(D)\) denote old section-pair degree at \(s\), \(I_z\) the 18 first section centers and \(J_z\) the 81 ordinary second centers. They are recovered from the actual plane marks by completing a pair of nearest labels and taking missing plane degree zero or one, respectively. Only two nearest slots are required at degree one. All 99 centers on the \(x\) side are pairwise disjoint on the old threefold. Let \(\ell_x\) be the linear form zero on all 27 \(x\) marks and one on \(F\). By R019 the off-mark root classes have degree \(3\ell_x(D)\) with total multiplicity nine. This counts the proven Hilbert length even if several units belong to one supported curve. No claim about reducedness of nine different fibers is needed.

With \(C_R(D)=D^3\), for every \(D\) the geometric changes are
\[
\begin{split}
 C_R(VD)-C_R(D)
 &=-\sum_{s\in I_x\cup J_x}a_s(D)^3-9(3\ell_x(D))^3
    +\sum_{s\in I_y}a_s(VD)^3,\\
 c_2(R)(VD-D)
 &=2\left(\sum_{s\in I_x\cup J_x}a_s(D)+27\ell_x(D)
          -\sum_{s\in I_y}a_s(VD)\right).                              \tag{5}
\end{split}
\]
Indeed passage from \(R\) to \(R_x^+\), then to \(R_x^{++}\), changes the cube by minus the cube of the old degree and the \(c_2\)-degree by twice that degree for each ordinary or weighted local root. The isomorphism \(R_x^{++}\simeq R_y^+\) then precedes the *reverse* first \(y\)-flop. Its old degree on an opposite ruling is \(-a_s(VD)\), giving the signs in (5).

Independently compute each old cubic from the marked levels. Three pullbacks from one surface slot give zero. With exactly two slots, a repeated label in the doubled slot gives \(-1\) and distinct parallel labels give zero. With three different slots the value is \(q(t_1+t_2-t_3)-1\), by restricting the third prime to the section pair determined by the first two. With one \(F\) and two primes it is one for different rows and zero otherwise, and \(F^2D=0\). Also \(c_2(R)D=12(A+B-k)\) by R006. On the 19 matched source primes and \(3F\), whose image is \(4P_y-3F\), the replay checks (5) on all \(\binom{22}{3}=1540\) independent coefficients of the polarized cubic and all 20 linear \(c_2\) evaluations. This is a full basis in characteristic zero. Substituting \(U\) for \(D\) gives the reversed identities. The projective Gram pairing used to determine labels is also tested on all 27 marks. These calculations compare the indicated models and do not assume invariance of a single old cube under a pseudo-automorphism.

## Reduction on the entire finite-sum effective movable cone

Let \(\tau(D)=A+B=\operatorname{tr}Q(D)\). In the coordinates fixed above take
\[
               6\beta=(1,-4,-5,\;6,7,7,7,0,0,0,0,\;9,4,4,4,0,0,0,0,\;0).
\]
Multiplication in (4) gives the exact identities of covectors
\[
                \beta(U-I)=\tau,\qquad \beta(I-V)=\tau V,
                \qquad \beta(F)=\beta(H_x)=0.                            \tag{6}
\]
One way to find \(\beta\) is to solve the twenty rational linear equations \((U-I)^{\mathsf T}\beta^{\mathsf T}=\tau^{\mathsf T}\). The solution need not be unique. Formula (6) verifies the chosen one on all columns, including the fiber. This linear procedure applies whenever the desired covector annihilates \(\ker(U-I)\).

For an effective integral divisor, restrict to a general original abelian surface fiber. A horizontal prime restricts to a nonzero effective divisor. Every effective divisor on an abelian variety is nef by translation. Its matrix is positive semidefinite since the restrictions to all integral elliptic directions have nonnegative degree. A nonzero effective divisor has positive intersection with an ample divisor on the abelian surface, so its matrix is nonzero and has positive trace. The trace is an integer for an integral divisor. Every vertical prime is a whole reduced irreducible old fiber, including at the nodal parameters, since the diagonal resolution is small and the old fiber product remains integral there. Each such prime has numerical class \(F\). It follows that on the finite-sum effective cone \(\tau\ge0\) with zero face exactly \(\mathbb R_{\ge0}F\). Intersecting with the closed movable cone keeps that full ray because \(F\) is a free pencil. This establishes both assertions for every real \(D\in C_B\) without a closure argument for effectivity.

All powers of \(U,V\) preserve effective integral classes by strict transform on the smooth threefold. They preserve \(C_B\) and rational primitivity as well. The ray of \(F\) never repeats among its iterates. If \(U^kF\) lay on that ray for \(k>0\), primitivity would give \(U^k F=F\). The case \(k=1\) is excluded by \(\tau(UF)=48\). For \(k\ge2\), summing (6) along these \(k\) iterates would give zero on the left and a sum of nonnegative traces containing 48 on the right.

Now write any nonzero \(D\in C_B\) as a finite positive real sum of actual nonzero effective integral classes. Fix one summand \(cE,\ c>0\). At every \(n\in\mathbb Z\) except at most one, \(\tau(U^nE)\) is a positive integer: two different zero traces would imply repetition of the projective \(F\)-ray. Hence \(\tau(U^nD)\ge c\) at all these integers. The sequence \(b_n=\beta(U^nD)\) satisfies
\[
             b_{n+1}-b_n=\tau(U^nD)\ge0,\qquad
             \lim_{n\to-\infty}b_n=-\infty,\quad
             \lim_{n\to+\infty}b_n=+\infty.                              \tag{7}
\]
The limits follow by summing the uniform lower bound on that single fixed effective summand. This proves (1) by taking the unique last \(n\) with \(b_n\le0\). Computationally, apply \(V\) while \(\beta(D)>0\), or \(U\) while \(\beta(D)+\tau(D)\le0\). Include 0 separately. This proof also works for the entire finite-sum effective cone, since movability was only used to specify the invariant target. Nothing in (7) asserts uniform positivity on irrational boundary classes added by full closure.

The closed region \(\Pi_{\rm cyc}=C_B\cap\{-\tau\le\beta\le0\}\) covers \(C_B\) under these cyclic translates. A point with \(\beta<0<\beta+\tau\) belongs to exactly one closed translate by (7). The cone \(C_B\) has nonempty interior since it contains the ample cone. An interior point away from the countably many proper hyperplanes \(\beta U^n=0\) has a translate satisfying both strict inequalities. Thus \(\Pi_{\rm cyc}\) has interior in the ambient space and all its interior points satisfy both strict inequalities. Distinct powers of \(U\) take its closed region disjoint from that interior. Its setwise stabilizer in the cyclic group is trivial. The closed walls permit boundary ties, including three successive representatives on the fiber orbit. The half-open rule always selects just one. For instance it sends \(F\) to \(H_x\). For the irrational class \(H_x+\sqrt2H_y\) the lower and upper values are \(-48\sqrt2\) and \(48\), so that class lies strictly between the two bounding hyperplanes. Both summands are actual movable pencil classes.

Finally, \(F\) is an exposed extremal ray of \(C_B\) by the trace and its zero-face calculation. Hence \(H_x=UF\) is extremal, as is every translate under any actual pseudo-automorphism. Take the old section translations with parameter \(t=(n(e_0-e_1),0)\), \(n\in\mathbb Z\). They act by actual regular maps on \(R\). Their pullback sends \(\lambda\) to \(\lambda-Q t\), fixes \(Q\), and changes the last entry by the original translation formula. For \(H_x\), \(Q=\left(\begin{smallmatrix}24&12\\12&24\end{smallmatrix}\right)\). The first two \(e\)-coefficients of each middle block of \(\beta\) agree and its last entry is zero. Therefore all the resulting rays have representatives with \(\beta=0,\tau=48\). Their centers differ by the distinct vectors \(t\), so they are distinct even projectively. By the half-open uniqueness and homogeneity they also belong to distinct \(\langle U\rangle\)-orbits. A polyhedral cone inside \(C_B\) can contain only finitely many extremal rays of \(C_B\), since a positive sum on such a ray can only use generators on that same ray. Thus even finitely many polyhedral cones inside \(C_B\) cannot cover \(C_B\) by cyclic translates.

The obstruction just proved disappears for this family of rays under the old section translations, which belong to the full group. To address absolute B for this smooth member, one can now impose the competing translated strips together with the actual old \(\mathrm{GL}_2(\mathbb Z)\) and section normalizations. Termination and rational polyhedral coverage under the larger group are separate obligations. The Hilbert trace-form discriminant, unrestricted unmarked finiteness and the arbitrary-dimensional absolute and relative A/B/C, with original \(S\), effective finite sums and the Cartier representation on nonfactorial inputs, remain open.

# Two global sections of the reflected fiber class on a specified diagonal threefold

Independent R016, original-author candidate. Over \(\mathbb C\), take the rational elliptic surface, origin and three plane markings specified below. The complete system on its smooth absolute diagonal threefold satisfies
\[
 h^0(R,4L-F)=2,\qquad
 \operatorname{rank}\big[H^0(R,4L)\longrightarrow H^0(F_b,4L|_{F_b})\big]=214
\]
for every old fiber \(F_b\), including every smooth one. Equations below and the integer coefficients in chord_pencil_certificate_016.json specify both sections. The companion proves that their pencil has no fixed divisor and its general member is integral. The claim here is for this member with this marking.

## The plane pencil, its singular fibers and its group of base symmetries

Set \(C_0=X^3+Y^3-XYZ\). Its smooth torus has parametrization \(p(r)=[r^2:r:r^3+1]\). Take the following ordered triples, whose entries are all distinct:
\[
 I_1=(-1/4,-2,1/2),\quad I_2=(-4/3,2,-1/2),\quad I_3=(3,-4/5,5/4).
\]
Their total product is \(-1\). For \(C_1\) take the cubic with \(X^3\) coefficient zero and \(C_1(p(r))=\prod_{i=1}^3\prod_{s\in I_i}(r-s)\). In the order \(Z^3,YZ^2,Y^2Z,Y^3,XZ^2,XYZ,XY^2,X^2Z,X^2Y,X^3\) its coefficients are
\[
 (1,73/15,1/48,-179/5,-28/15,587/80,-443/64,-667/48,1913/64,0).
\]
Let \(Y\) be the blowup of the nine \(p(r)\), with old base \(B=\mathbb P^1\) parametrizing \(C_0+zC_1\) and origin the exceptional section at \(r=2\). The nine simple roots exhaust the intersection of \(C_0,C_1\) by Bézout. At each the two gradients are independent. No three listed points are collinear, because no three parameters have product \(-1\). Indeed restriction of a line with nonzero \(Z\)-coefficient to the parametrization has equal leading and constant coefficients, and a line with zero \(Z\)-coefficient cannot contain three of these points. Any line component of a pencil member would intersect \(C_0\) in three of the nine distinct transverse basepoints. Thus every member is integral.

Project from \([4:2:9]=p(2)\), using the coordinates \((X+4Z,Y+2Z,9Z)\). Write the equation as \(lZ^2+qZ+c=0\), with \(l,q,c\) binary in \(X,Y\). They give the double cover of the projection line by a smooth member, with binary quartic \(q^2-4lc\). The basepoint is smooth in every member. For a binary quartic with coefficients \(a,b,c,d,e\), in descending first-coordinate degree, use
\[
 I=12ae-3bd+c^2,\qquad J=72ace+9bcd-27ad^2-27b^2e-2c^3,\qquad D=4I^3-J^2.
\]
Its discriminant is \(D/27\) and the smooth member's \(j/1728=4I^3/D\). These standard identities also follow by putting three distinct branch points at \(0,1,\infty\) and using the Legendre equation. [Fisher, *The invariants of a genus one curve*, degree-two case](https://www.dpmms.cam.ac.uk/~taf1000/papers/g1inv.pdf)

The exact replay chord_quartic_checks_016.py computes, modulo 1009, the monic \(D\) with coefficients
\[
 (1,811,14,749,106,435,821,934,244,278,1001,572,0).
\]
It has degree twelve, is squarefree and is nonzero at \(z=1\). The characteristic-zero binary invariants have degrees at most four and six, so these degree and squarefreeness tests lift. Each of the twelve distinct roots gives a singular integral member, since the degree-two map of a smooth cubic has four distinct branch points. The blowup has topological Euler characteristic twelve, a smooth elliptic fiber contributes zero, and an integral singular plane cubic contributes one for a node or two for a cusp. Hence all twelve are nodal and there are no further singular members. In particular \(z=1\) is a smooth old fiber.

This example has no nonidentity base automorphism preserving \(j\). The replay verifies \(\deg I=4,\deg J=6\). The eight roots of \(T=2IJ'-3I'J\) are simple and disjoint from \(IJD\). Their images under \(4I^3/D\) are pairwise distinct. For the last test take the resultant of monic \(T(t)\) with \(sD(t)-4I(t)^3\) in the variable \(t\). The monic polynomial in \(s\) modulo 1009 has coefficients \((1,509,655,21,685,865,925,751,979)\) and is squarefree of degree eight. The degree-eight bound makes nine values sufficient for interpolation. The nonzero resultant/discriminant tests lift to characteristic zero. Away from \(IJD=0\) the derivative has numerator \(4I^2JT\). Infinity is unramified since this numerator has degree 22 and \(D^2\) has degree 24. The other critical values lie in \(0,1,\infty\). Thus each of these eight distinct values has a unique ramified point above it. A deck transformation fixes all eight points and is the identity.

## Which independent marking is computed

Write \(A\) for the original plane line class, \(E_s\) for its nine exceptional sections and \(F_Y\) for the cubic pencil. On \(Y\) put
\[
 D_i=2A-\sum_{s\in I_i}E_s,\qquad \sum_i D_i=3A+F_Y .
\]
The conics through each noncollinear triple give the quadratic plane transformation. Its morphism on \(Y\) blows down the three strict joining lines and the six exceptional sections outside the triple. These nine disjoint curves are all sections. Write \(h(M)\in E(\mathbb C(B))=\Lambda=E_8\) for the sum parameter of a degree-three line bundle on the generic cubic with its stated origin, and \(h_0=h(A)\). On \(R=\mathrm{Bl}_\Delta(Y\times_B Y)\) use the three regular \(Y\)-coordinates
\[
 q_1=p_1,\quad q_2=p_2,\quad q_3=h_0-p_1-p_2
\]
on the smooth group locus. Regularity on \(R\) follows from the regular triangular directions in independent R006 and from the indicated surface translation and inversion. Thus the first two plane classes of the R015 configuration are \(D_1,D_2\), and the third, in the positive sum slot \(p_1+p_2\), is the pullback of \(D_3\) by \(v\mapsto h_0-v\). Its sum parameter is \(3h_0-h(D_3)=h(D_1)+h(D_2)\).

Each plane marking is shallow with center one third of its sum parameter, by the nine-section blowdown computation of independent R008/R009 (translate the origin onto an exceptional if necessary). All three residues modulo \(3\Lambda\) are therefore nonzero. The difference \(h(D_1)-h(D_2)\) has squared height six. The divisor \(D_1-D_2=\sum_{I_2}E_s-\sum_{I_1}E_s\) has fiber degree zero and square \(-6\), so its image in the height lattice \(F_Y^\perp/\mathbb Z F_Y\) has the asserted norm. This difference cannot be divisible by three in the even lattice. The first two residues are different, and they cannot be negatives since their sum is nonzero. This verifies the required independence. All blowdowns and levels belong to this particular elliptic surface.

Denote the sum of its 27 marked level surfaces by \(P=3L\). The relation between the plane and pencil classes of each blowdown gives
\[
 L=\sum_iq_i^*D_i-F .
\]
We use the complete section dimensions \(h^0(L)=9,\ h^0(4L)=216,\ h^0(4L-2F)=0\) from independent first_section_algebra_015.md. Their geometric hypotheses have just been verified for this marking. The underlying diagonal resolution is Bryan's construction. [Bryan, §§3.5 and 5](https://arxiv.org/pdf/1902.08695)

## Writing global sections in ordered chord coordinates

Let \(D^\vee=(\mathbb P^2)^\vee\), let \(U\) be its tautological rank-two subbundle of the constant plane-coordinate vector space, and let \(Q\) be the pullback of its hyperplane class by the chord map. The minors for the two plane points \(q_1,q_2\) generate the diagonal ideal on the fiber product: \(Y\) is the incidence graph of the cubic pencil in \(\mathbb P^2\times B\). Its diagonal blowup therefore gives a morphism to \(D^\vee\), including tangent chords, as in independent chord_stabilizer_009.md. The images of the three \(q_i\) in the plane are exactly the three ordered roots of \(C_b|_\ell\) on a dense open of \(R\), by the cubic group law. The unordered cubic divisor identity extends everywhere by equality of morphisms. The restriction \(C_b|_\ell\) is always a nonzero binary cubic by integrality.

Put \(A_i=q_i^*A\). In \(U^*\), the annihilator of root \(q_i\) is a line bundle of class \(Q-A_i\), by the rank-two determinant identity and \(\det U^*=\mathcal O(1)\). The product of these three lines is the tautological line of restricted cubic forms, of class \(-F\). Consequently
\[
 \sum_i A_i=F+3Q,\qquad N=\sum_{i,s\in I_i}q_i^*E_s,\qquad L=F+6Q-N. \tag{1}
\]
Here \(N\) is the indicated sum of nine reduced prime surfaces. It has a different role from the 27-surface divisor \(P\).

Write \(f=C_b|_\ell\) and choose a root with linear equation \(d\). With \(g=f/d\), form
\[
 k_i=d_Xg_Y-d_Yg_X .
\]
This binary linear covariant is defined at multiple as well as at simple roots. On a chart where one coefficient of \(d\) is a unit, ordinary polynomial division by \(d\) is regular on its root incidence. The product in the formula removes the choice of scalar for \(d\). The determinant transformation shows \(k_i\) takes values in \(U^*\otimes\det U^*\otimes\mathcal O_B(1)\). The sum of the three \(k_i\) is zero, which follows by differentiating \(f=d_1d_2d_3\) and pairing opposite terms. In a frame where a finite root is \(t=X/Y\) and \(f=aX^3+bX^2Y+cXY^2+dY^3\), its two coefficients are
\[
             (b+3at,\ 2c+3bt+3at^2). \tag{2}
\]

Sections used in the computation have numerators
\[
 T=A_0+zA_1+\langle V_1,k_1\rangle+\langle V_2,k_2\rangle
                 \in H^0(R,F+6Q),\qquad V_3=0. \tag{3}
\]
The first term is homogeneous of base degree one, written on its affine chart; \(A_0,A_1\) are dual-plane sextics. Each \(V_i\) is a section of \(U(5)\). On the dual chart \(\ell=[u:v:1]\) use the frame \((1,0,-u),(0,1,-v)\). The 35 vector sections used in (3) have component pairs
\[
 (u^iv^j,0),\ (0,u^iv^j)\ (i+j\le4),\qquad
 (v,-u)u^iv^{4-i}\ (0\le i\le4).
\]
They extend by homogenization to degree-five polynomial syzygies of the three homogeneous coordinates of \(\ell\). The two scalar sextics contribute 56 coefficients and the two vector lists 70. We require only the global regularity of these 126 expressions and the independence of the nine combinations used below.

For \(s\in I_i\), requiring the plane image of \(q_i\) to equal \(p(s)\) implies
\(v=-(s^3+us^2+1)/s\). At its generic point the two other roots \(t,t'\) vary and may be exchanged. Their covariants differ by \(3a(t-t')(1,-s)\), by (2) and the sum of roots. The numerator (3) vanishes for both orderings exactly when
\[
 (V_j-V_k)\cdot(1,-s)=0,\qquad
 2(A_0+zA_1)+(2V_i-V_j-V_k)\cdot k(s)=0,\quad\{i,j,k\}=\{1,2,3\}.
 \tag{4}
\]
It suffices that these are polynomial identities along that line. The second identity is linear in the cubic coefficients and in the homogeneous old parameter, so its \(C_0,C_1\) coefficients suffice. After substitution each identity has degree at most eight in \(u\): the vector components have degree at most five and restricting a ternary cubic to the varying line has degree at most three. The checker tests all identities at nine distinct rational \(u\)'s for each \(s\), finds 117 independent equations by a unit minor modulo 1009, computes their rational nullspace and checks all the original equations over the integers. The nine primitive coefficient rows are stored as "sections" in the certificate. Every corresponding numerator \(T_\alpha\) vanishes along each prime of \(N\), so \(s_\alpha=T_\alpha/\sigma_N\) extends as a global section of \(L\), where \(\sigma_N\) is its canonical divisor section. Independence follows from the next computation.

## Exact ranks on the threefold and on its integral nodal fiber

Take all degree-four monomials in the nine \(s_\alpha\), with indices sorted nondecreasingly and the tuples in lexicographic order. There are 495. On actual ordered-root triples, evaluation of their numerators gives rank at least 216 modulo 1009. The checker selects 216 independent columns, stored by their tuples in "quartic_monomials". This lower bound lifts. For detail, each sampled triple has three distinct finite roots and a unit leading binary coefficient. One may lift \(u,v,t_1\) to rational integers, solve \(z=-C_0(t_1)/C_1(t_1)\) on the chosen chord, and lift the simple residual roots in an algebraic extension at the prime 1009. The specialized ordered triple is then the reduction of a characteristic-zero point. Equivalently Hensel's lemma gives the two residual roots with their stated residues. The remaining excluded finite denominators are units. The sampled points can be chosen in the dense smooth locus by altering the lifts within their residue classes: the open affine parameters \(u,v,t_1\) dominate the ordered-root incidence after adjoining the residual root. Multiplication by the common divisor section in (1) does not affect independence of rational sections. The 216 chosen quartics thus form a basis of \(H^0(R,4L)\) by R015. The same evaluation in degree one gives dimension nine.

On the nodal fiber \(C_0\) use the independent torus parameters \(r,s\) of the first two roots. The third root and the chord are
\[
 t=-1/(rs),\qquad u=-(r+s+t),\qquad v=rs+rt+st .
\]
This torus is dense in the reduced integral threefold fiber \(F_0\). In each of the nine numerators substitute these expressions, \(z=0\), and (2) with \((a,b,c,d)=(1,u,v,1)\). Multiplying by the common \((rs)^6\) clears all denominators in (3), and cancelling the common polynomial gcd does not change the kernel of restriction. The nine resulting polynomials in \(r,s\) each have 37 terms. The 216 selected products give a \(469\times216\) integer coefficient matrix in their joint monomial support. Its rank is at least 214 by reduction modulo 1009. Its two exact independent integer kernel vectors are the "relations" of the certificate. The replay reconstructs them by rational lifting and verifies by direct integer multiplication that all 469 coefficients vanish in each case. Their free-column coordinates have two distinct single pivots, hence they are independent over \(\mathbb Q\). The modular lower bound and these rational identities prove rank exactly 214 over \(\mathbb C\). No inference of an upper bound from a modular rank is made.

Let \(U_0,U_1\) be the two quartics in the basis defined by these vectors. The explicit basis of the complete reflected system is
\[
                  U_0(s_\alpha)/\sigma_{F_0},\quad U_1(s_\alpha)/\sigma_{F_0}.
\]
The old fiber is reduced, integral and Cartier, so vanishing on its dense torus is exactly the kernel condition in its Cartier restriction sequence. Every old fiber is linearly equivalent to \(F_0\), proving the stated rank at every smooth old fiber as well. Substitution into the independent R015 splitting table now gives
\[
 r_*\mathcal O_R(4L)
 \simeq \mathcal O(1)^2\oplus\mathcal O^{212}
 \oplus\mathcal O(-1)^{110}\oplus\mathcal O(-2)^{54}
 \oplus\mathcal O(-3)^{36}\oplus\mathcal O(-4)^{18}.
\]
The identities are for the given rational-coefficient member after extension of scalars to \(\mathbb C\). Its complex moduli point, the three plane markings, the 216 global sections and the tested fiber have all been specified. The result gives no value of \(h^0(4L-F)\) for the symmetric Weierstrass example or for all independent triples.

# A determinant obstruction to the transverse third power, and an exact return modulo twelve

Independent I024, Boss2 RUN ultimate-boss2-20261129. Work on the specified smooth projective complex R016 threefold over a point, with zero boundary. Denote its integral numerical Cartier lattice by \(V\), its faithful image of actual pseudo-automorphisms by \(\Gamma\), and its old abelian fiber by \(F\). The complete actual stabilizer of \(F\) is \(H=\Lambda^2\rtimes\mathrm{GL}_2(\mathbb Z)\), where \(\Lambda=E_8\) is the actual section lattice. Put \(G=\langle H,U\rangle\), for the normalized actual change of abelian pencil in I018–I022. Let \(T=u^*\) be the actual transverse conic translation of I023. The operators \(U,T\) arise from different maps. We use column matrices and ordinary left multiplication. Write \(G_m\) for the reduction of \(G\) on \(V/mV\).

On this member the following conclusions hold.

1. \(T^3\notin G\), equivalently \(F_3=T^3F\notin GF\). The subgroup of integral return exponents is contained in \(6\mathbb Z\). In particular \([\Gamma:G]\ge6\). Among the actual primitive abelian pencils the rays of \(F,F_1,F_3\) lie in three different \(G\)-orbits.
2. For **every** integer \(n\), \(T^n\bmod12\in G_{12}\) if and only if \(6\mid n\). In particular an explicit product of actual generators agrees with \(T^6\) on all twenty coordinates modulo twelve. Reduction modulo three already gives the same set of return exponents, and there the reduction of \(T^6\) is the identity.
3. For the **integral additive span** \(\mathcal A=\sum_{g\in G}\mathbb Zg\subset\operatorname{End}_{\mathbb Z}(V)\), one has \(\{n:T^n\in\mathcal A\}=6\mathbb Z\). Moreover the elementary divisors in Smith divisibility order for the inclusion of \(\mathcal A\) are 1 (158 times), 2 (7), 4 (82) and 12 (153). Tests using integral linear equations or congruences that hold on this entire additive span cannot exclude \(T^6\).

The question whether \(T^6\) itself is an integral group word is open here. The last two assertions give exact descriptions of two relaxations of that question.

## The actual twenty-dimensional transverse operator

In the R021 height basis \((a,e_0,e_1,e_2,e_3,e_5,e_6,e_7)\), let
\[
 h_1=e_0+e_1-e_2-e_3,\qquad h_2=e_0+e_1-e_2-e_5,\qquad Z=[h_1\ \ h_2]/2.
\]
The input is \((Q,\lambda,d)\) with \(Q=\left(\begin{smallmatrix}A&k\\ k&B\end{smallmatrix}\right)\), and in this manuscript \(\lambda\) is the eight by two matrix with the section vectors as columns. Set \(\langle X,Y\rangle=\operatorname{tr}(X^{\mathsf T}G_\Lambda Y)\) using the positive height matrix, \(\xi=\lambda-ZQ\), and
\[
 m=4\{d-\langle\lambda,Z\rangle+\tfrac12\langle Z,ZQ\rangle+
                      \tfrac12\operatorname{tr}Q\}.
\]
This is the degree on the generic curve of the two conic maps. I007 and I012 prove that the specified transverse translation is realized by the degree-zero bundle \((2\Delta-p_1^*J_1)|_C\). For these centers the conics meet once and the two branch-pair images are distinct. The transverse height is nonzero. Its component action fixes the eight pairs in the first pencil and interchanges the two components in each of the eight pairs in the second. Concretely, in the first conic slice a component degree is \(2C_1 S_t-1\), odd on each of the second pencil's pairs. On the exchanged slice it is \(2C_2 S_t-2J_1 S_t\), even on every first-pencil pair. Thus \(T^n\) is the following linear operator on the full lattice:
\[
\begin{split}
 m'&=m,\quad k'=k+2nm,\qquad A'-A=B'-B=8nk+8n^2m,\\
 \lambda'&=ZQ'+\xi\operatorname{diag}(1,(-1)^n),\\
 d'&=m/4+\langle\lambda',Z\rangle-\tfrac12\langle Z,ZQ'\rangle
                           -\tfrac12\operatorname{tr}Q'.
\end{split} \tag{1}
\]
This follows from the K3 slice isometries and the sixteen component differences in primitive_components_007.md. It applies also at degree zero by linearity on divisor classes. In coordinates \((m,k,A,B,\xi)\) the first four coordinates transform unipotently, and the remaining ones by eight copies of each indicated slot sign. Hence \(\det_V(T^n)=1\) for all \(n\). The checker also constructs the signed integral matrices and multiplies them on all columns. In particular both \(T^nF\) and every tested congruence use the operator with the selected transverse bundle and the specified component permutations.

The action of \(H\) uses actual elliptic-coordinate substitution \(s\mapsto Ms+t\) in the old section polynomial. Denoting the eight by two matrix of shifts by \(P\), this gives
\[
 Q'=M^{\mathsf T}QM,\quad \lambda'=(\lambda-PQ)M,\quad
 d'=d-\langle\lambda,P\rangle+\tfrac12\langle P,PQ\rangle. \tag{2}
\]
The determinant of the symmetric-square block is \((\det M)^3\); the eight row pairs of \(\lambda\) contribute \((\det M)^8\). Hence \(\det_V(h)=(\det M)^{11}=\det M\). For computations we use the slot swap \(S\), \(D=\operatorname{diag}(-1,1)\), \(L=\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)\), and the sixteen individual lattice basis shifts. They generate \(H\), since integral elementary operations reduce a unimodular matrix to the identity. The additional generator is the exact I022 matrix \(U\), whose determinant is one.

## A flag and its determinant in characteristic three

Put \(r=e_0+e_1+e_2,\ s=e_3+e_5,\ v=e_6-e_7\). Use bars for reduction modulo three and write
\[
 E=\{Q=0,\lambda_i\in\langle r,s\rangle,d\text{ arbitrary}\},\qquad
 B_*=\{Q=0,\lambda_i\in\langle r,s,v\rangle,d\text{ arbitrary}\}.
\]
These spaces have dimensions five and seven. I023 proves that \(G_3\) preserves \(E\). For the two integral columns \(b_1=(0;v,0;0)\), \(b_2=(0;0,v;0)\), direct column subtraction in the pinned I022 matrix gives
\[
 Ub_1=b_1,\qquad Ub_2=b_2. \tag{3}
\]
Indeed in each slot the \(e_6,e_7\) columns have identical entries in the other rows, and the corresponding two rows of \(U\) are unit rows. Thus \(U\) fixes the images of these columns in \(B_*/E\). Each old map preserves this flag and acts there by \(M^{\mathsf T}\): at \(Q=0\) the old translations affect only the last coordinate, which already belongs to \(E\). In particular every word satisfies
\[
                  \det(g|_{B_*/E})=\det_V(g)\pmod 3. \tag{4}
\]
This is a group character identity obtained on all generators. It holds for words of arbitrary length and for both signs of each generator.

For \(3\mid n\), (1) makes \(Q'=Q\) modulo three. On either space of the flag \(Q=0\) there, so the two middle slots become \(\lambda_1,(-1)^n\lambda_2\), and the last coordinate stays unrestricted. The denominator two in \(Z\) is invertible modulo three. Therefore the quotient determinant is \((-1)^n\). The ambient determinant is one. If \(3\mid n\) is odd, (4) excludes \(T^n\). In particular the full operator at \(n=3\) fails even though \(T^3F\equiv F\bmod3\). If \(3\nmid n\), already \(Q(T^nF)\) has a nonzero diagonal \(32n^2\bmod3\), so \(T^nF\notin E\). If \(6\mid n\), (1) is the identity modulo three, including the constant coordinate since four is invertible. This proves the exact mod-three statement, and \(\bar T\) has order six there.

For group membership of integral classes one uses the entire stabilizer. If \(gF=T^nF\) for \(g\in G\), then \(T^{-n}g\in H\subset G\), so \(T^n\in G\). Primitivity and positivity convert equality of these rays to equality of classes. Distinct powers \(T^j\), \(0\le j<6\), represent distinct left cosets of \(G\). The ray of \(F_1\) reduces outside \(E\), while the primitive vectors for \(F\) and \(F_3\) reduce inside. The preceding integral exclusion separates the latter two rays. Each is extremal and movable as an actual transform of the exposed old-fiber ray. All lie in a single orbit of the full actual group.

The same six-divisibility is valid on this R016 member for each normalized pairing-three choice of conic pencils in I007 with the bundle \(2\Delta-p_1^*J_1\), and for its conjugates by old frames. The old mod-three flag is fixed independently of these centers. The first obstruction uses only the diagonal \(32n^2\) on \(F\). The second uses the slot signs on \(Q=0\) in (1), which are the same for every such pair by the component calculation. For old conjugates use \(H\subset G\). The positive word below is for the specific \(h_1,h_2\) displayed above.

## A group word for the sixth power in the finite quotient

Number the eight lattice basis coordinates from 0 to 7 in the displayed order and write \(t_{ji}\) for the corresponding unit translation in section slot \(j=1,2\). The rightmost part of the witness is
\[
 B_0=(t_{13}^3 U t_{10}^3 U^{-1})^3,\qquad
 C_0=t_{11}B_0t_{11}^{-1}\ t_{14}B_0t_{14}^{-1}.
\]
On the twenty columns \(C_0\equiv T^6\bmod6\). In particular \(T^6\bmod2=I+\bar F\,\bar k^*\) with \(k^*\) the mixed-coordinate row. To find the remaining correction put \(Y=T^6C_0^{-1}\). For each seed \(a=L\) or \(a=t_{ji}\), \(a^6\equiv I\bmod6\). Modulo four a product of such conjugates satisfies
\[
 \prod_i c_i a_i^6 c_i^{-1}
   \equiv I+2\sum_i \bar c_i \big((a_i^6-I)/2\bmod2\big)\bar c_i^{-1}\pmod4.
\]
Each factor is also exactly the identity modulo three. The program retains independent binary matrices arising from successive conjugates of the seeds, keeping the actual conjugating words. Binary elimination expresses \((Y-I)/2\bmod2\) using 64 of them, each with a conjugator of length at most three. The complete ordered list of seeds and conjugators is printed in congruence_words_024.out. Multiply those 64 actual conjugates in that order, and multiply by \(C_0\) on the right. A separate forward multiplication, now modulo sixty, verifies all 400 entries against \(T^6\bmod12\). Its entry in row one, column two is 4 modulo five, whereas the same entry of \(T^6\) is 2. The displayed word itself therefore fails integrally. These are permitted operators on the original lattice before reduction. This proves inclusion for every positive and negative multiple of six in \(G_{12}\). Exclusion for the other integers follows from (4) and the fiber test. In particular, testing complete matrices modulo twelve can settle the third power, but it returns a genuine finite-quotient match for the sixth.

## The integral span of the group matrices

There is also an exact limit to an additive approach to the sixth power. Let \(\mathcal A\) be the unital integral ring spanned additively by all \(g\in G\). To control its reduction at every prime, start from the two smaller integral lattices
\[
 L_F=\sum_{g\in G}\mathbb Z gF,\quad
 L_q=\sum_{g\in G,\ell\in\{A^*,k^*,B^*\}}\mathbb Z\,\ell g .
\]
Column Hermite closure starts with the given seeds and appends their images under the 20 generators until the column lattice is unchanged. For \(L_q\) use transposed generators and column seeds. Every enlargement consists of actual word vectors. At stabilization the induced generator matrices are integral of determinant \(\pm1\) on the obtained full-rank lattice, so inverse generators also preserve it. The resulting Smith factors are
\[
 L_F:\ 1,\ 4^{[4]},\ 12^{[15]},\qquad L_q:\ 1^{[7]},\ 4^{[2]},\ 12^{[11]},
\]
where the bracketed superscripts denote multiplicity. For instance \(L_F\) consists exactly of the integral columns whose top and middle coordinates vanish modulo four and whose mod-three reductions belong to \(E\). Containment follows from I023, and the Chinese remainder theorem gives index \(4^{19}3^{15}\), the computed index of \(L_F\). Both orbit modules contain twelve times their full ambient lattice.

The mixed finite difference of two old translations is
\[
 h_{P+P'}-h_P-h_{P'}+I=F\cdot \langle P,P'Q\rangle .
\]
Here \(h_P\) in (2) has \(M=I\); the last factor on the right is a linear row on divisor coordinates. The height pairing of \(e_6-e_7\) and \(e_6\) is one. Placing them in slots \((1,1),(1,2),(2,2)\) gives respectively \(F A^*,F k^*,F B^*\) in \(\mathcal A\). Multiplication on both sides by group elements gives \(L_F\otimes L_q\subset\mathcal A\). Consequently
\[
                     144\,\operatorname{Mat}_{20}(\mathbb Z)\subset\mathcal A. \tag{5}
\]
In particular its additive index is finite and has only prime factors 2 and 3. The three mixed differences are also checked as integral matrices in the code.

For the exact Smith data, take the additive span of all positive words over \(\mathbb Z/8\) and \(\mathbb Z/9\). Start at the identity. When a new independent module generator is obtained, append each of its left products by an actual generator; at a pivot of valuation \(j\) insert its \(p\)-multiple into the next layer as well. At each valuation reduce its leading digit by the pivot in the highest nonzero coordinate. Distinct pivot coordinates give independent residues at that valuation. If the row is reduced to zero, it is in the generated submodule. Before any later insertion, the products by \(p\) of all existing pivot rows have already been reduced or themselves inserted at higher valuations. It follows by induction in the valuation that a row with a missing leading pivot is independent of the existing rows at that level: for a linear combination with zero leading digit the coefficients of all rows at that valuation must be divisible by \(p\). This proves that the completed tables give the exact module and its graded dimensions. Termination takes at most \(400k\) pivot insertions at precision \(p^k\). Queue exhaustion gives a module closed under left multiplication containing the identity, and every queued matrix is a linear combination of words. In a finite matrix group a generator's inverse is a positive power, so this computes exactly the reduction of \(\mathcal A\).

For \(p=2\) the layer dimensions at valuations \(0,1,2\) are \(158,165,400\). For \(p=3\) at valuations \(0,1\) they are \(247,400\). Once a full layer is present, (5) or integral Smith form shows that no higher invariant-factor exponent occurs at that prime. More explicitly, the dimension at valuation \(j\) counts exactly the Smith factors of valuation at most \(j\), since integral basis changes reduce invertibly at \(p\). Thus the 400 factors in divisibility order are the ones stated above. In particular \(12\operatorname{Mat}_{20}(\mathbb Z)\subset\mathcal A\), and twelve is the least positive scalar with this property.

In the same pivot tables \(T\) fails the additive membership test modulo four, while \(T^2\) belongs modulo eight. The finite subring contains all powers of the unit \(T^2\) modulo four, including its inverse (a positive power). Hence no odd exponent can belong to the mod-four additive span. Every element of \(\mathcal A\bmod3\) preserves the subspace \(E\), since every word does. This excludes \(T^n\) if \(3\nmid n\). Conversely the genuine mod-twelve witness supplies \(g\in G\) with \(T^6-g\in12\operatorname{Mat}_{20}(\mathbb Z)\subset\mathcal A\); the same holds for every signed multiple by taking group powers before reduction. This proves the exact integral additive statement. Cancellation in a linear combination of group words is allowed in \(\mathcal A\). It does not produce a word factorization.

## Remaining work

The integral return subgroup is either zero or \(6d\mathbb Z\) for a positive integer \(d\). A first new discriminator would be a **group** test of \(T^6\) in \(G_{24}\) or \(G_{36}\), starting from the supplied mod-twelve transporter and working in a principal congruence kernel; the additive span alone has already been exhausted. Alternatively one may try to geometrically characterize the \(G\)-stabilizer of the two conic pencils fixed by \(T^6\). Any positive result at finite precision remains separate from an integral factorization. Even an exact cyclic intersection would not decide whether finitely many \(G\)-chambers, or finitely many chambers under the full actual group, cover every finite-real effective movable class. No unmarked model or contraction finiteness follows from a count of marked pencil rays. The original unrestricted absolute and relative A/B/C, coefficient-preserving actual groups, all weak-model/target and Cartier representation requirements and formulation bridges remain OPEN.

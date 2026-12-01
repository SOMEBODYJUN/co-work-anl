# The mod-five group, coprime lifting and infinite arithmetic index on the diagonal Schoen threefold

Independent I026, Boss2 RUN ultimate-boss2-20261129. The base for the cone conjecture in this manuscript is a point. Work on exactly the smooth projective complex diagonal Schoen resolution R of I016, with zero boundary, lattice V=Pic(R)=N¹(R) of rank twenty, and faithful numerical pseudo-automorphism image Γ. Let H be the full stabilizer of the old abelian pencil F, and U the actual pullback between the two marked abelian pencils computed in I022. Set G=⟨H,U⟩. The actual translation T acts on the genus-one curves of the two specified pairing-three conics of I024. Its integral operator and all its signed powers are in I024, formula (1). Write G⁺=G∩SL(V) and Γ⁺=Γ∩SL(V). For an integer m≥1 write G_m and G⁺_m for the respective images modulo m. The cone used for the real argument is the closure of the full absolute effective cone; the parent conjecture still asks for coverage with finite real sums on its effective boundary.

For each m prime to five and every b≥1 there is an equality of actual finite-group images under CRT:
\[
                 G^+_{m5^b}=G^+_m\times\mathrm{SL}_{20}(\mathbb Z/5^b).
\]
In particular G_5 consists exactly of the matrices with determinant 1 or −1. Both T and T⁶ have explicit words over the twenty actual generators modulo five. There is also a single explicit word for T⁶ modulo 720. For the integral groups G⁺ and Γ⁺, their Zariski closure is SL20 and each has infinite index in SL20(Z). The finite residues do not currently decide whether G contains any nonzero integral power of T.

## The effective cone rules out arithmetic finite index

Every actual pseudo-automorphism permutes prime divisors by strict transform. All Weil divisors are Cartier on this smooth R. The action and its inverse preserve every finite positive real sum from these primes, hence the closed pseudoeffective cone C. The ample cone lies in the interior. To verify pointedness directly, suppose both D and −D are pseudoeffective. For any two ample rational divisors A,L, both signs have nonnegative intersection with A·L, by representing multiples of the two ample classes by general divisors and taking limits on C. Thus D·A·L=0 for all ample L and, by linearity and openness, all L in N¹(R) over the reals. For a fixed ample A the Hodge index form (D,L)↦D·A·L is nondegenerate on this smooth projective threefold, so D=0. This use of pointedness is specific to the absolute model here.

Let I+N be a linear transformation preserving a closed pointed cone with nonempty interior, with its inverse also preserving the cone. If N²=0 and N≠0 choose an interior x outside ker N. For positive integers k, both (I+N)^k x/k and (I+N)^{−k} x/k lie in the cone. They converge to Nx and −Nx. This contradicts pointedness. More generally if I+N is unipotent and N^r is its last nonzero power, dividing the two iterates by k^r gives limiting directions N^r x/r! and (−1)^r N^r x/r!. Hence r is even. The actual nontrivial even powers of T have r=2 and their existence is consistent with this argument.

A finite-index subgroup of SL20(Z) meets each infinite cyclic elementary subgroup ⟨I+Eij⟩, i≠j, in a positive power I+aEij. This follows by repeating a coset among powers, without assuming the finite-index subgroup normal. Such a power cannot preserve C. Thus Γ⁺ and G⁺ both have infinite arithmetic index. The I025 result gives the rational Zariski closure of G⁺ as SL20, hence also that of Γ⁺ by containment. Each is therefore thin in this ambient arithmetic group, in the usual sense of Zariski dense and of infinite index. This argument leaves [Γ:G] undetermined beyond the existing lower bound six. It makes no prediction about a particular power of T.

## A concrete transvection and nineteen directions on one hyperplane

Use the I024 signed-letter order 1=U, 2=S, 3=D, 4=L, 5 through 12 for the eight first-slot old translations t10 through t17, and 13 through 20 for the second-slot translations t20 through t27. A negative index denotes the inverse. Matrices act on columns. A sequence is multiplied left to right, so its last term acts first. All words below give actual integral maps before reduction.

Write e1,…,e20 for the standard coordinate columns in order (A,k,B,λ1,λ2,d), with the two section slots of dimension eight. In F5 direct repeated squaring of the single integral word s=U^15624 gives s=I+v f with
\[
\begin{aligned}
v^t&=(1,1,4,1,3,3,3,4,0,0,0,2,3,3,3,3,0,0,0,3),\\
f&=(2,2,1,3,4,4,4,3,1,1,1,1,1,1,1,4,4,4,4,1).
\end{aligned}
\]
Multiplication gives f v=0. None of the arguments relies on 15624 being minimal. For a conjugator g put w=gv, q=f g⁻¹. When f w=0 and q v≠0, with [a,b]=aba⁻¹b⁻¹, we have
\[
           [s,gsg^{-1}]=I-(qv)w f\pmod5 .
\]
Indeed (vf)(wq)=0 and (wq)(vf)=(qv)wf; higher products in the commutator expansion vanish. Thus the original s and eighteen such commutators give rank-one maps with the same covector f. The actual conjugators, in order, are
```
[10], [11], [12], [14], [15], [16], [-5], [-6], [-7], [-8],
[-13], [1,10], [1,11], [1,14], [1,-5], [1,-6], [5,19], [5,20].
```
Let x1=v and use x2,…,x19 for the resulting vectors −(qv)w. Each lies in ker f. Augment these columns by e1/f(e1); the 20 by 20 determinant is 2 modulo five. They therefore form a basis of ker f. Products of the nineteen original group words, raised to coefficients from 0 to 4, give every I+x f with x in ker f, because the nineteen maps commute after reduction and their pairwise cross terms vanish. No commutation is assumed before reduction.

Now choose the following twenty integral conjugators gi for the whole collection:
```
[], [2], [3], [4], [5], [6], [7], [8], [10], [11],
[12], [13], [14], [15], [16], [18], [19], [20], [-13], [1,2].
```
The matrix B with rows fi=f gi⁻¹ has determinant 2 modulo five. Conjugation by gi yields all I+y fi for y in ker fi. In the frame with coordinate vector Bx these are all elementary single-column updates I+z eiᵗ with zi=0. In particular the 380 ordinary elementary off-diagonal directions have genuine words. The program evaluates all 380 products on the full 20 by 20 matrix and compares them with the indicated elementary matrices in this frame. Elementary row operations generate SL20(F5): add multiples of rows to clear all nondiagonal entries, creating a missing pivot by a row addition, and perform determinant-one diagonal rescalings on pairs. Every word constructed from s and these commutators has determinant +1 over the integers, including conjugates by negative-determinant maps. This proves G⁺_5=SL20(F5); the old sign D supplies the determinant-minus-one coset of G_5.

## Literal words for T and its sixth power

The certificate five_words_026.json stores the paths above and an ordered list of blocks for each target. A block [i,digits] represents
\[
        g_i\, a_1^{d_1}\cdots a_{19}^{d_{19}}\,g_i^{-1},
\]
where the JSON frame index i starts at zero, a1=s and a2,…,a19 are the eighteen actual commutator words in the printed order. Each digit is its ordinary value 0,…,4. Concatenating the blocks as given is a complete straight-line word in the twenty signed generators, with no unknown factor or residual search.

To compute the coefficients, reduce B Tⁿ B⁻¹ to a diagonal matrix by left row additions; all the additions using one pivot row are one update. A zero pivot is first made nonzero by adding another row. For the diagonal, on a pair i,j use
\[
 \operatorname{diag}(t,t^{-1})=
 e_{ij}(t-1)e_{ji}(1)e_{ij}(t^{-1}-1)e_{ji}(-t),\qquad
 e_{ij}(c)=I+cE_{ij}.
\]
After the first nineteen diagonal entries have been corrected to one, determinant one forces the last entry to equal one. Invert the recorded updates to obtain the actual ordered product for the target. For an update I+z eiᵗ, solve for the coordinates of gi⁻¹B⁻¹z in the displayed nineteen columns; its final coordinate in the augmented basis is zero. The data also supply a word h reducing to I+F λ10*, where F=e20 and λ10* reads the first coefficient of the first section slot (fourth coordinate). This will permit independent correction at coprime moduli.

| Word represented modulo five | Blocks | Letters before cancellations | First discrepancy modulo seven, row and column | Word and target residues |
|---|---:|---:|---|---|
| T | 71 | 152,097,346 | (1,1) | 3,5 |
| T⁶ | 43 | 93,970,986 | (1,1) | 4,5 |
| I+F λ10* | 66 | 138,722,260 | (1,1) | 5,1 |

The evaluator interpreted the words modulo 35, independently of the field elimination used to choose them. All 400 residues agree at five for each target. The inequalities at seven are about those particular words. The 5,057-byte signed-factor certificate has SHA-256 256d105b2b2011c5d6dd0122d10c5cdb8dda82398a3856a0109679c042323f7a.

## Independence of the five-primary component at every coprime modulus

Fix any m≥1 prime to five. Let t=t10, the pure old first-slot unit section translation, with determinant one. The old substitution formula gives (t−I)³=0, and tF=F. Choose a positive integer N congruent to 0 modulo 2m and 1 modulo five. The binomial formula implies t^N=I modulo m; both N and N(N−1)/2 are divisible by m. In characteristic five t^5=I, so t^N=t modulo five. In old coordinates λ10* t⁻¹=λ10*+A*, where A* is the first coordinate row. Thus the following single commutator is in the determinant-one kernel modulo m and has a specified reduction modulo five:
\[
          [t^N,h]\equiv I+F A^*\pmod5 .
\]
The identity follows by multiplying the two rank-one factors using λ10*(F)=A*(F)=0. It is also checked directly. The image of this kernel at five is normal in G⁺_5=SL20(F5). Every nonzero rank-one transvection is conjugate to I+F A* in SL20(F5): choose bases adapted to its nonzero vector in the kernel of its nonzero covector, then adjust an unused kernel basis vector to make the determinant one. This uses dimension at least three. In particular the kernel image contains every elementary matrix, hence is the entire special linear group at five.

Write K for this determinant-one kernel modulo m. For each i≠j choose W in K reducing to I+Eij modulo five. Lifts can be found using the conjugation construction above. With E=Eij, E²=0 and W=I+E+5D, expansion modulo 25 yields
\[
 W^5\equiv I+5E+5\sum_{r=0}^{4}(I+rE)D(I+(4-r)E)\equiv I+5E\pmod {25}.
\]
The four scalar sums are 5,10,10,10, all zero modulo five. Thus the layer at level five contains every off-diagonal Eij. Conjugating by an element reducing to I+Eji gives Eij+Ejj−Eii−Eji, supplying the diagonal differences by addition of available directions. The 380 off-diagonals and 19 independent diagonal differences span the whole 399-dimensional traceless space. This includes the scalar direction because 5 divides 20. For j≥1, the fifth power of I+5^j X has direction X at level 5^{j+1}, by the binomial formula modulo 5^{j+2}. All words used remain in K.

For every b a target in SL20(Z/5^b) can consequently be matched first modulo five and then by canceling the remaining traceless error one layer at a time. It follows that K surjects to SL20(Z/5^b) for all b. Match an arbitrary G⁺_m value first, then correct its five-primary residue on the left using K. This proves the product formula in the first paragraph. The local determinant-one closure at five is all SL20(Z5). No assertion about the size of G⁺_m for unknown m is required.

At m>2 the determinant of any group word agreeing with Tⁿ modulo m must be +1. At m=1 or 2, the old determinant-minus-one generator D is the identity in the reduced lattice, so the sign of a matching word can always be corrected. Appending powers of five therefore adds no restriction to the return of any Tⁿ at *any* coprime modulus. Combining with I025 gives the exact group-word exponents for every modulus 2^a 3^b 5^c with nonnegative a,b,c and for every integer n.

| Conditions | Returning exponents |
|---|---|
| b≥1, all a,c | 6Z |
| b=0, a≥2, all c | 2Z |
| b=0, a=0 or 1, all c | Z |

## A single mixed word and a global comparison

For a concrete CRT certificate take m=144 and N=576. The previous W144=(C4 C2)^9 C3^4 W from I025 agrees with T⁶ modulo 144. Let b0=[t^576,h]. A word k with det=1 sends F to v and satisfies f k=A* modulo five. Its 81 blocks are printed in coprime_word_026.json; the algorithm chooses one complementary basis and adjusts its determinant to one. Hence s'=k b0 k⁻¹ reduces to s modulo five and to identity modulo 144. Solve for the 80 blocks of the residual T⁶ W144⁻¹ at five using the same nineteen directions, and substitute s' for each occurrence of s, including inside every actual commutator. The conjugators keep their original values. The resulting correction is the identity modulo 144 and supplies the desired residual modulo five. Its product on the left of W144 agrees with T⁶ on all 400 entries modulo 720. The full uncancelled length is 6,568,431,911,500. Computation at 5,040 gives a separate test: the (1,1) entry reduces to 6 instead of 5 modulo seven. The 4,387-byte literal nested certificate has SHA-256 ba8c3559ebbfc63d7d44edbaf8d6a591c0f16faebe69bda7a17bb57894313f7b.

For an explicit comparison, any nonzero integral J=I+24 Eij, i≠j, has representatives in G at every modulus supported on 2,3,5. I025 supplies the principal determinant-one neighborhood at 2 and 3, and the coprime product above supplies every required five-primary residue. The cone argument excludes J from the entire actual Γ. Thus simultaneous local approximation and rational Zariski density fail to imply actual membership even for a specified integral matrix on this same model. This example does not settle the status of T⁶, whose highest nilpotent term is quadratic on even powers.

## An exhaustive bounded test on the integral transverse stabilizer

Use the same twenty generators and their inverses with unit cost per letter. In this metric the complete set of integral words of length at most seven fixing the **ordered divisor classes** of both transverse pencils has exactly three distinct matrix values: I, s1, s2. Here s1,s2 are the two actual deck maps over the identity of the base. Their respective minimum lengths are five and seven. Explicit words in the signed-letter convention above are
```
s1: [-7,-6,9,8,3]
s2: [-15,-14,18,16,2,3,2].
```
Thus every element detected in this range already fixes the base pointwise, and their product, the fourth known finite element, has length greater than seven. These are statements in this specific generating set.

For the certificate, construct the orbit ball of radius three around the ordered pair c of the two integral 20-coordinate conic columns. Start with the pair itself and apply all forty signed moves. Equality of pairs means exact equality of forty integers. The four shells have sizes 1, 38, 828 and 14,808, totaling 15,675. For each vertex y retain a full integral matrix W_y of length at most three sending c to y. For every oriented edge z=a y whose ends both lie in the ball compare the full matrices a W_y and W_z d, where d is in {I,s1,s2,s1s2}. Of 75,952 such edges, the counts for the four labels d are respectively 74,776, 1,116, 60 and zero. No edge had another matrix as its stabilizer label. All matrix products for these comparisons have absolute entry bounded by 1,823,158,859,536, below the signed 64-bit limit, using the maximum absolute row-sum norms. Direct checks of the reported words also use arbitrary-size integers.

For any closed path at c of length L≤7, its ith vertex has distance at most min(i,L−i)≤3 from c. Thus every edge lies in the enumerated induced ball, and the labeled edge comparisons telescope to the actual matrix of the closed path. Multiplying the labels uses the verified Klein four-group table. A second breadth-first pass on (vertex, accumulated deck label) through length seven finds exactly the three returns printed above and their minimum lengths. This tests all integral words in the range, including words whose generators fix only a ray modulo a prime but change its positive integral representative.

The integral return subgroup for T is still either zero or 6dZ for d>0. The pointwise Kπ of I025 has two finite factors in H and one infinite translation generator. The next direct computation is the radius-four integral ordered-pair graph with the same exact edge comparison, which tests every stabilizing word through length nine. For any edge outside the four old factors, retain the two path words and determine the order of their corresponding integral matrix. The structural problem is to find an infinite-order integral word or prove the entire intersection finite. One may first stabilize the ordered classes, with a finite induced permutation on the two sets of eight split parameters; raising to the order of that permutation makes both base actions trivial. Any infinite-order such word then yields a nonzero power of T, after removing the known finite factors in H. The full actual-group inner cover of the absolute effective movable cone, unmarked models and contraction targets, and the unrestricted original absolute/relative A/B/C remain open.

# Finite descent tests, effective secants, and the K3 ruling quotients of the banana threefold

Boss3 informed-b, actual round 010. Candidate for independent review. The complete arbitrary-dimensional absolute and relative Morrison–Kawamata A+B+C problem remains **OPEN**.

For the smooth diagonal resolution of a very general rational elliptic surface squared over its pencil, strict trace descent terminates separately on every **real actual effective** divisor class. After an old change of basis and a Mordell–Weil translation, a fixed finite list of integral group moves detects whether any one-stage strict decrease is possible, including both degenerations left in round 009. The resulting rational polyhedral outer cone has points outside the closed pseudoeffective cone. There are exactly 960 orbits under the old over-identity group of primitive semiample mixed secant rays arising from plane blowdowns of the surface. Every one attains the minimum trace in its orbit under the enlarged group used for descent. They have a finite set of genuinely effective generators. The two K3 ruling contractions have nineteen-dimensional relative numerical spaces. On two different isotropic rays of either generic K3 the eight extra coordinates have respectively a single possible value and an entire eight-dimensional cube. No finite absolute effective cover of the remaining terminal classes is proved.

## 1. Model, group and starting identities

Use \(R=\mathrm{Bl}_{b_1,\ldots,b_9}\mathbb P^2\) for the surface of the very general cubic pencil with twelve irreducible nodal fibres, \(j:R\to B=\mathbb P^1\), \(H,E_i\) for the plane line and exceptional sections and \(F=3H-\sum E_i\). Let \(X=\mathrm{Bl}_{\Delta_0}(R\times_B R)\), \(p_1,p_2:X\to R\), \(\delta\) the strict diagonal and \(z=p_1^*F=p_2^*F\). The local small resolution of \(xy=x'y'\) gives smooth projective \(X\), \(K_X\sim0\), and the surface fibres over \(B\) are irreducible. Bryan computes simple connectedness and \(h^{1,1}=20\). On this model \(\operatorname{Pic}(X)=N^1(X)_{\mathbb Z}\) is the direct sum of the two surface Picard groups and \(\mathbb Z\delta\), modulo the one fibre relation. Indeed restriction to the old generic \(E^2/\mathbb C(B)\) gives horizontal closure and a one-dimensional vertical kernel. Pullbacks from the factors, and the normalized diagonal for \(\operatorname{Hom}(E,E^\vee)=\mathbb Z\), generate its Picard group by see-saw. The same closure on \(R\) has kernel \(\mathbb ZF\). Restriction to the two axes and the old pair of zero sections rules out further relations. The lack of geometric complex multiplication follows from the nonconstant \(j\)-invariant. [Bryan, §5, Proposition 28](https://arxiv.org/abs/1902.08695) · [Milne, *Abelian Varieties*, §§2, 5, 9–10](https://www.jmilne.org/math/xnotes/AVs.pdf) · [B9, §1](round009.md)

Write \(E(X)\) for the cone of finite nonnegative real sums of actual effective Cartier classes and \(C=\overline{\mathrm{Mov}}(X)\cap E(X)\). Fix \(O=E_9\), the old zero section, and use \(\Lambda=(F,O)^\perp\), with \(\langle u,v\rangle=-uv\). This is the positive \(E_8\) lattice. For example the seven roots \(E_i-E_{i+1}\) (\(1\le i\le7\)) and \(H-E_1-E_2-E_3\) have the \(E_8\) Cartan Gram matrix and determinant one. The actual old sections are \(S_w=O+w+\|w\|^2F/2\), \(w\in\Lambda\). Restriction to the old generic elliptic curve lifts any degree-one class to a section, adjunction gives square \(-1\), and the section differences give the stated lattice. Translations extend regularly on the relatively minimal rational elliptic surface. The entire old over-identity group \(J\) on \(X\) comes from \(\Lambda^2\rtimes\mathrm{GL}_2(\mathbb Z)\) on \(E^2\). Every birational self-map of smooth projective \(X\) is small. On a graph resolution the pullbacks of a nowhere-vanishing top form agree up to scalar and have exactly the respective exceptional primes as their zero supports. [Karayayla, *The classification of automorphism groups of rational elliptic surfaces with section*](https://doi.org/10.1016/j.aim.2011.11.007) · [B9, §§1, 6](round009.md)

Let \(D_i=H-E_i\), \(r_i=|D_i|:R\to\mathbb P^1\) for \(i=1,2\), \(A=p_1^*D_1\), \(B'=p_2^*D_2\), and \(f=(r_1p_1,r_2p_2)\). The letter \(h\) denotes the degree on the generic curve of \(f\). The two degree-two maps of the general ruling lines to \(B\) have disjoint branch pairs, so their product over \(B\) is a smooth genus-one curve. Its diagonal point supplies a section. B9 constructs the actual translation \(T\) by the image of that section under the involution on the second sheet, proved to have infinite order there. Put \(\Gamma=\langle J,T\rangle\), without identifying this with the entire absolute pseudo-automorphism group. The matrices below use B9 as a frozen **candidate input**, especially its computed action of inversion on the two K3 slices. The new estimates do not independently establish that input's specialization or full numerical action. [B9, §§2–4, 6](round009.md)

Use its absolute linear coordinates \(P=\left(\begin{smallmatrix}p&b\\b&q\end{smallmatrix}\right), m=(m_1,m_2)\in\Lambda_{\mathbb R}^2,k=x\cdot(O,O)\), where \(P\) is the polarization matrix on the old generic abelian surface. Set \(a=p+q\). For \(D_i=2O+\eta_i+2F\) the two \(\eta_i\) have squared lengths four and inner product three. The sign convention can be checked from the following identities.
\[
\begin{split}
 x&=p_1^*((p+b)O+m_1)+p_2^*((q+b)O+m_2)-b\delta+(k+a+b)z,\\
 h(x)&=4k+4a+3b-2\langle\eta,m\rangle,\\
 P'&=G^tPG,\quad m'=G^t(m-Pw),\quad
 k'=k-\langle m,w\rangle+\tfrac12\langle w,Pw\rangle.                 \tag{1}
\end{split}
\]
Primes refer to the pullback by the actual old map \(v\mapsto Gv+w\). On a subsequent \(T^n\)-pullback the trace is \(a_G+16(n^2h(\gamma^*x)-nb_G)\), where \(a_G=\operatorname{tr}P'\), \(b_G=P'_{12}\). The two diagonal entries each increase by \(8(n^2h(\gamma^*x)-nb_G)\), and the off-diagonal entry becomes \(b_G-2nh(\gamma^*x)\). We call this old move followed by \(T^n\) one stage. No order exchange of the two group factors is made. Effectivity implies \(P\succeq0\) and \(h\ge0\), also after every actual small map. For integral effective input \(a\) is a nonnegative integer.

For such real input, a rank-one \(P\) has rational kernel and \(m\in\mathrm{im}\,P\). Indeed the kernels of a positive sum of semidefinite integral forms intersect, and the nonzero terms all have the same rational null line. In an integral basis putting that line on an axis, each actual effective term on \(E^2\) splits by see-saw into the exterior product of the two factors' line bundles, since the mixed polarization vanishes. Its section forces the degree-zero null-axis factor to be trivial. Rank zero forces verticality term by term by the ample degree on \(E^2\), giving precisely the ray of \(z\) in \(E(X)\). [B9, equations (14), (16)–(23)](round009.md)

## 2. Real termination and finite support

Let \(\mathcal G\) be any group of actual pseudo-automorphisms of this \(X\), for example \(\Gamma\) or the full absolute group. Express a nonzero \(x\in E(X)\) as \(\sum_{i=1}^s t_i D_i\) with \(t_i>0\) and integral effective Cartier \(D_i\). For every \(\gamma\in\mathcal G\), the tuple
\[
                 (a(\gamma^*D_1),\ldots,a(\gamma^*D_s))\in\mathbb N^s       \tag{2}
\]
has nonnegative integral entries. Here \(\mathbb N\) includes zero. If \(a(\gamma^*x)\le L\), its \(i\)-th entry is at most \(\lfloor L/t_i\rfloor\). Thus the set of attainable traces is locally finite on \([0,\infty)\). It has an attained minimum and **any sequence of strictly decreasing stages terminates at this individual real input**. A stagewise terminal representative can have larger trace than the all-word minimum. Infinite strings of trace-neutral changes are outside this assertion. There is no discreteness claim for the absolute real numerical space or for points of the closed cone lacking an actual finite effective presentation.

More is true on a prescribed finite cone \(K=\sum_i\mathbb R_{\ge0}D_i\subset E(X)\). Among the realized tuples (2), retain the componentwise minimal ones. They are finite by Dickson's lemma. One proof is that every infinite sequence in \(\mathbb N\) admits an infinite nondecreasing subsequence, by choosing a value occurring infinitely often or choosing successively larger values on tails. Apply this to each coordinate in turn. Also each tuple dominates a minimal realized tuple, by descending within its finite coordinate box. Pick one actual word per minimal tuple. On **every** \(x\in K\) the all-word minimum is the minimum of the resulting fixed finite list of rational linear forms, even when its presentation is nonunique or has zero coefficients. The all-word terminal part of \(K\) is a rational polyhedral cone. The same argument works on any specified family of possible words. It is an existence result on \(K\); it has no stopping certificate for an enumeration of all words.

In dimension three, Li–Zhao's finite geography on a fixed rational polyhedral subcone of the actual effective cone clips that cone against \(C\) into finitely many rational polyhedral marked nef cones. Their hypotheses apply here by effective threefold good models, smooth \(X\), and \(K_X\sim0\). More explicitly their Theorem 2.7 gives relatively open cells. For one meeting \(C\), a small weak model exists at a meeting point by Lemma 2.3 and the effective good-model theorem. The same marking is weak on the cell. Nefness on it passes to the cell closure, still inside the effective cone, and strict transforms of ample approximations are movable. This is the argument in their proof of Lemma 5.2(1). Thus every all-word terminal point of \(C\) is a nonnegative sum of rational terminal points of \(C\), by applying the clipping and (2) on a finite effective support containing that particular point. A global bound on the number of such supports does not follow. [Li–Zhao, v8, Lemma 2.3, Theorems 2.4 and 2.7, Lemma 5.2](https://arxiv.org/html/2206.13701v8) · [Gachet–Lin–Stenger–Wang, v2, Remark 2.6](https://arxiv.org/pdf/2406.07307v2)

## 3. A uniform finite test through both degenerations

**Theorem 1.** There is an explicitly specified rational polyhedral cone \(\mathcal D\) in the full twenty-dimensional absolute space such that
\[
 E(X)=\Gamma\big(\mathcal D\cap E(X)\big),\qquad
 C=\Gamma\big(\mathcal D\cap C\big).                                    \tag{3}
\]
Within the old reduction inequalities below, an actual effective point lies in \(\mathcal D\) precisely if no strict one-stage descent exists. The finite inequalities for this test are uniform as \(P\) loses rank and as the old-minimized new fibre degree tends to zero. They need not produce the best trace in one stage for every input.

First change the old integral basis to get
\[
                        0\le p\le q,\qquad 2|b|\le p.                    \tag{4}
\]
In rank two choose a trace-minimizing basis by discreteness and positivity, exchange columns if necessary, and add or subtract the first column from the second. In rank one use the primitive rational kernel; in rank zero the trace is already zero. Conversely (4) minimizes the old trace. Indeed for a nonzero integral vector \((u,v)\), if \(v=0\) its squared length is at least \(p\); if \(|v|=1\), its squared length is at least \(q\) by \(|2b|\le p\) and \(u^2\ge |u|\). If \(|v|\ge2\), completing the square gives at least \(4(q-b^2/p)\ge3q\) for \(p>0\). At least one basis column has \(v\ne0\), and both are nonzero. The rank-one diagonal case is immediate.

Fix the root basis \(e_i\) of \(\Lambda\) above and its inner-product dual basis \(e_i^\vee\). Impose the rational linear inequalities
\[
  |\langle m_1,e_i\rangle|\le p\|e_i\|^2/2,\qquad
  |\langle m_2,e_i\rangle|\le q\|e_i\|^2/2\quad(1\le i\le8).             \tag{5}
\]
An old translation can always meet them. Minimize \(k\) in (1) over translations. For \(P>0\) this is a positive-definite closest-vector problem. When \(p=0<q\), \(b=m_1=0\), so only the second lattice coordinate matters. Testing both signs of a basis vector at a minimizer proves (5). They are deliberately linear necessary conditions for this old choice. Every point satisfying (4)–(5), whether it minimizes \(k\) or not, has a bounded solution \(\xi\) to \(P\xi=m\) when \(P\ne0\). In fact put \(M=\sum_i\|e_i\|^2\|e_i^\vee\|/2\). Then \(\|m_1\|\le Mp,\|m_2\|\le Mq\). For \(p>0\),
\[
 \xi_2=\frac{m_2-(b/p)m_1}{q-b^2/p},\qquad
 \xi_1=m_1/p-(b/p)\xi_2,\qquad \|\xi_i\|\le2M.                         \tag{6}
\]
For \(p=0\) take \(\xi=(0,m_2/q)\).

Here are entirely fixed choices for the finite inequalities. Let \(R_0=\tfrac12\sum_i\|e_i\|\), an upper bound for the Euclidean covering radius of the lattice by coordinate rounding. Let \(C_0=2(2+4R_0^2)/3\). Take all primitive rows \(r\in\mathbb Z^2\) with \(1\le\|r\|^2\le8C_0/3\), as well as the axes. For each \(r\) and sign \(\epsilon=\pm1\) choose an integral row \(u_0\) of least Euclidean length with \(\det(u_0,r)=\epsilon\), breaking ties lexicographically. Bezout and a one-dimensional rounding give it. Include the matrices
\[
       G=\binom{u_0+jr}{r},\qquad
       |j|\le \left\lceil\tfrac32+2\|u_0\|/\|r\|\right\rceil.            \tag{7}
\]
Adjoin \(I\) explicitly. For each such \(G\) put \(B_G=2M+\max_i\|(G\eta)_i\|/2\). Include all \(w\in\Lambda^2\) with \(\max_i\|w_i\|\le B_G+3R_0\). Write \(s_1,s_2\) for the rows of \(G^{-1}\), \(L_G=2|s_1\cdot s_2|\), and \(N_G=\lfloor L_G/8\rfloor+1\). Impose (4)–(5) and the finite list
\[
      a(x)\le a_G(x)+16\big(n^2 h(\gamma^*x)-n b_G(x)\big)
              \quad (|n|\le N_G)                                       \tag{8}
\]
for these \(G,w\), \(\gamma(v)=Gv+w\). All are homogeneous rational linear tests by (1), with every required word actual. We may also adjoin the specific sixteen old translations and their \(n=\pm1\) tests used in §4; these valid stage tests facilitate an exposed-face calculation. These prescriptions define \(\mathcal D\). The bounds are chosen for proof and their exhaustive lists can be large.

To prove sufficiency of the test, let \(P\ne0\), \(K_0=4k-2\langle m,\xi\rangle\), \(d_G=\operatorname{dist}_P(\xi-G\eta/2,\Lambda^2)\). As in B9(20), substitution in (1) and completing the square give
\[
 H_G=\min_w h(\gamma^*x)=K_0+2a_G+2d_G^2.                              \tag{9}
\]
The mixed terms cancel because \(\langle G\eta,PG\eta\rangle=4a_G+6b_G\). For \(p=0\) interpret the distance as a seminorm on the discrete second-coordinate lattice. In all cases it is attained. The distance depends on \(G\) only modulo two for a fixed \(x\). For any \(n\), minimizing over \(w\) in (8) uses the same minimizer of (9). Coordinate rounding gives \(d_I^2\le2R_0^2a\), and \(H_I\ge0\) on actual effective input implies \(K_0\ge-(2+4R_0^2)a\). If \(a_G\ge-2K_0/3\), then \(H_G\ge a_G/2\ge|b_G|\), and every stage at \(G\) has trace at least \(a_G\ge a\). A strict decrease must therefore start with \(a_G<C_0a\). Writing the rows of \(G\) as \(u,r\), one has \(a_G\ge(q-b^2/p)\|r\|^2\ge3q\|r\|^2/4\) when \(p>0\). When \(p=0\), \(a_G=q\|r\|^2\). Now \(a\le2q\), giving the bound on \(r\) in (7).

For a fixed strict witness \(n,r,\epsilon\) retain the parity of \(j\) in \(u=u_0+jr\). Then \(d_G^2\) is fixed. The \(u\)-dependent part of the optimized trace is
\[
 (1+32n^2)a_G-16n b_G,\qquad
 W_n=\begin{pmatrix}1+32n^2&-8n\\-8n&1+32n^2\end{pmatrix}.             \tag{10}
\]
For \(p>0\) this is \(p\|u+(b/p)r\|_{W_n}^2+(q-b^2/p)\|r\|_{W_n}^2\). The minimizing \(j\) of the required parity is within one of
\(-b/p-\langle u_0,r\rangle_{W_n}/\|r\|_{W_n}^2\). The condition number of \(W_n\) is at most \(41/25<2\) for every integer \(n\), including zero. The absolute ratio of weighted products is at most \(2\|u_0\|/\|r\|\). This proves (7) contains a replacement of no greater trace. For \(p=0\) the expression is independent of \(u\), so choose \(j=0\) or \(1\) of the requisite parity. This is the reason long shears along a degenerating eigenvector do not force infinitely many different tests.

For the resulting fixed \(G\), put \(t=\xi-G\eta/2\) and minimize \(\|w-t\|_P^2\). For \(p>0\), first take \(w_2\) ordinarily nearest to \(t_2\) and \(w_1\) ordinarily nearest to \(t_1-(b/p)(w_2-t_2)\). This trial gives upper cost \(pR_0^2+(q-b^2/p)R_0^2\). At a minimizer,
\[
    \|w_2-t_2\|\le\sqrt{7/3}R_0,\qquad
    \|w_1-t_1\|\le(1+\tfrac12\sqrt{7/3})R_0
\]
by completing the square and nearest choice in the first coordinate. For \(p=0\) take \(w_1=0\) and an ordinary nearest \(w_2\). This proves the uniform translation bound even at the rank-one face.

It remains to replace an arbitrarily large power for the purpose of a **strict** test. Write \(\Delta=a_G-a\). Express \(a\) from \(P'=G^tPG\) using the inverse rows. Their squared Euclidean lengths are at least one and the diagonal entries of \(P'\) are nonnegative. Hence
\[
                        0\le\Delta\le L_G |b_G|.                        \tag{11}
\]
If \(H_G=0\), nonnegative trace after all powers forces \(b_G=0\) by the linear trace formula, and this \(G\) never decreases \(a\). If \(H_G>0\) and \(|b_G|/H_G<2N_G\), a nearest integer to \(b_G/(2H_G)\) can be chosen with magnitude at most \(N_G\). If \(|b_G|/H_G\ge2N_G\), take \(n=\operatorname{sgn}(b_G)N_G\). The trace change is at most \((L_G-8N_G)|b_G|<0\). This proves (8) detects some strict decrease in either case. The magnitude of the exact best power can still diverge. When \(P=0\), actual input is a nonnegative multiple of \(z\) and no trace can improve on zero. The finite tests are necessary on all terminal points simply because they come from actual stages.

Finally any initial representative can first be trace- and translation-reduced as above. Each newly detected strict stage can be followed by old reduction without increasing trace. Section 2 guarantees termination for each actual real point, and the same sequence preserves \(C\) when the initial class belongs to \(C\). This proves (3). None of (3)–(11) asserts \(\mathcal D\subset E(X)\).

## 4. An exposed fixed divisor and a nonpseudoeffective point of the outer cone

Set \(y=p_2^*O\), represented in (1) by \(p=b=0,q=1,m=0,k=-1\). Its trace is one. An actual map with trace zero at \(y\) would take it to a positive integral multiple of \(z\). This is impossible because \(h^0(X,ny)=1\) for all positive \(n\), whereas the multiples of \(z\) move. Indeed \(p_2\) has connected fibres, and on \(R\) the unique member of \(|nO|\) is \(nO\), by successively intersecting with \(O^2=-1\). Thus \(y\) is terminal even over the full absolute group. It is not closed movable, as can also be checked by intersecting \(p_2^*O\) with \(p_2^*O\) and a very ample surface, or by the pullback criterion in §6.

The ray of \(y\) is exposed in the rational outer cone. On its face \(p=0\), (4)–(5) imply \(b=m_1=0\) and \(x=p_2^*L\) with \(L=qO+m_2+(k+q)F\). The eight reducible fibres of \(r_2\) supply sixteen old sections \(E_j,D_2-E_j,\ j\ne2\); they include \(O\). If the section is \(S_s\), use \(G=I,w=(0,-s)\), and \(n=\pm1\). At \(y\) both inequalities (8) are equalities since \(D_2S_s=0\). More explicitly, writing \(w\) for the second translation parameter, the difference \(h_w(x)-h_0(x)\) on \(p=0\) is
\[
             -4\langle m_2,w\rangle+
                 2q(\|w\|^2+\langle\eta_2,w\rangle).
\]
The parenthesized term is zero for these \(w=-s\), by \(D_2S_s=0\). The section classes span the nine-dimensional \(D_2^\perp\), since they span \(D_2\) and the eight independent \(E_j\). Modulo \(F\) this subspace still has dimension nine, since \(D_2F=2\). Their differences in degree one therefore span \(\Lambda_{\mathbb R}\). Imposing all the active equalities forces \(m_2=0\); \(h_0=0\) then gives \(k=-q\). Their intersection with \(p=0\) in \(\mathcal D\) is just \(\mathbb R_{\ge0}y\). This by itself only refutes movability of all the outer generators, since \(y\) is effective.

For failure of even pseudoeffectivity, put
\[
           V_0=2\sum_{i=1}^8E_i-H,\qquad
           x_\epsilon=p_2^*(O+\epsilon V_0).                            \tag{12}
\]
We show \(x_\epsilon\in\mathcal D\) for all sufficiently small positive rational \(\epsilon\). Analyze all stage inequalities at \(y\) on the face \(p=0\). For a primitive bottom row \(r=(r_1,r_2)\), \(a_G=\|r\|^2,\ b_G=r_1r_2,\ K_0=-4\). If \(\|r\|^2\ge5\), then \(H_G\ge2\|r\|^2-4\ge |b_G|\), so every stage has trace at least \(\|r\|^2>1\). If \(\|r\|^2=2\), the half-lattice coset of \(r_1\eta_1+r_2\eta_2\) equals that of the norm-two root \(\eta_1-\eta_2\) modulo \(2\Lambda\). Its squared distance after halving is at least \(1/2\) by the even positive lattice and the nonzero coset. Then \(H_G\ge1=|b_G|\) and every stage has trace at least two. The only other possible primitive rows are axes.

For an axis row, \(a_G=1,b_G=0\) at \(y\); throughout the face \(p=0\), \(a_G=a=q,\ b_G=0\). Tests with zero power thus vanish identically there. A nonzero-power test is active at \(y\) only if \(h_w(y)=0\). The axis second row selects exactly one original coordinate, with a possible inversion and old translation. On the face \(p_2^*L\), its new degree is \(2D\cdot L\), where \(D\) is an actual old translate/involute of \(D_1\) or \(D_2\) on \(R\). This follows by composing the generic projection with the signed coordinate and translation. The resulting map to \(R\) agrees on a dense open with the corresponding actual signed translated projection, and hence its divisor pullbacks agree on the small marking. Equivalently it follows directly from (1). Thus \(D\) is a nef ruling, \(FD=2,\ D^2=0\), and activity is exactly \(DO=0\). Write \(d=H D\); it is a positive integer, since a nef ruling of positive old degree cannot be supported in the negative definite exceptional space of the plane blowdown. From \(DO=0\) and \(FD=2\),
\[
                     D V_0=2(3d-2)-d=5d-4>0 .
\]
Every active nonzero-power inequality therefore holds on the indicated side along (12). The \(m_2\) bounds of (5) are strict at \(y\). The others that are tight there vanish identically on \(p=0\) or have just been checked. There are finitely many remaining inequalities, all with positive slack. More explicitly, for the finite list of left-to-right slack functionals \(s\ge0\), take any positive rational \(\epsilon\) smaller than one and every \(s(y)/(1+|s(p_2^*V_0)|)\) with \(s(y)>0\). This specifies a witness directly from (4)–(8), including the sixteen additional tests. It requires no uniform limiting argument on an infinite list.

But \(H\cdot(O+\epsilon V_0)=-\epsilon\). For a very ample \(H_X\) on \(X\), \(H_Xp_2^*H\) has nonnegative pairing with every pseudoeffective divisor, since it is the intersection of nef divisors. Its pairing with (12) is \(-\epsilon\deg(H_X|_{(p_2)_\eta})<0\) by the projection formula. In particular \(\mathcal D\) is not contained even in the closed pseudoeffective cone. It is pointed: a vector in both signs has \(p=q=b=m=0\) by (4)–(5), and the \(G=I,w=0,n=1\) test then forces both \(k\ge0\) and \(-k\ge0\). Consequently at least one rational extremal generator of \(\mathcal D\) has negative pairing with the displayed complete-intersection curve. Adjoining that one necessary curve inequality repairs (12), without proving the effectivity of all remaining extremal generators.

## 5. Actual mixed trace-minimal pencils and their complete plane census

A plane blowdown in this section is a morphism \(R\to\mathbb P^2_L\) contracting nine disjoint exceptional sections, with \(L\) the pullback of its line. It suffices to consider its numerical line, allowing automorphisms of the target plane. Every plane blowdown of \(R\) has this form: the negative irreducible curves on \(R\) are precisely the \((-1)\)-sections. By adjunction, \(C^2<0\) gives \(C^2=FC+2p_a(C)-2\), and the irreducible old fibres eliminate vertical negative curves. A connected exceptional tree contracting to a smooth point cannot contain intersecting \((-1)\)-curves only, by negative definiteness of its intersection form. Thus there are nine disjoint exceptional sections and distinct target points. The anticanonical pencil becomes plane cubics; each old fibre is still an integral cubic and the embedded relative surface in \(\mathbb P_L^2\times B\) is the incidence of this pencil. This also follows by resolving the pencil at its nine simple points.

The two points of each old cubic determine a secant or a tangent. On the fibre product, the plane minors generate the relative diagonal ideal twisted by the two \(L\)'s, since the incidence is embedded over \(B\). Blowing up that ideal gives on the **same** \(X\) a morphism to the dual plane, with
\[
       u_L=p_1^*L+p_2^*L-\delta,\qquad
       P(u_L)=M_0=\begin{pmatrix}2&1\\1&2\end{pmatrix}.                 \tag{13}
\]
It is primitive by the diagonal coefficient, semiample and nonbig of numerical dimension two. The map is surjective by secants on any smooth old cubic. It is equidimensional: in a fixed target line and fixed old parameter, the possible two plane points lie in the finite intersection with an integral cubic. The old blowdown plus the old parameter separates points of \(R\). Over each of the finitely many pairs of nodes an exceptional curve of the small resolution adds at most one dimension to a fibre over the line, so no surface fibre occurs. Its general fibre is connected. A general plane line misses the nine base points; the cubic pencil on it is a degree-three cover of \(B\), and has simple ramification for a very general pencil in each marking. Alternatively, for any such pencil in characteristic zero, simple branching for a general line follows by excluding lines through any of the finitely many nodes or base points, flex tangents to smooth cubics of the pencil (a set of dimension at most one in the dual plane), and the finitely many tangents at flexes of the nodal cubics. Outside these loci contact tangencies are ordinary, hence have ramification index two. More explicitly, in local coordinates at a smooth unramified point of the pencil map on \(R\), the cubic through a point is a level curve; contact order to that cubic is the index on the line. One triple fibre of a trigonal cover cannot have two distinct ramification points of index two. The trigonal monodromy is transitive with a transposition, hence \(S_3\). The ordered-distinct-pair cover is its connected Galois closure; in characteristic zero its four simple branch points give genus one by Riemann–Hurwitz. The small resolution does not meet the general line at the old nodes. Stein factorization now gives connected fibres. [B8, §8](round008.md) · [B9, §5](round009.md)

Each \(u_L\) is **extremal even in \(C\)**. In a decomposition \(u_L=x+y\) in \(C\), generic secant-fibre degree is nonnegative and sums to zero. Thus every term of an actual effective presentation of either \(x\) or \(y\) is vertical; equidimensionality puts its image on a curve. Take the inverse surface of a very general line of the dual plane. It is smooth by Bertini, and the moving approximations for the two classes restrict to nef classes there. Indeed their countably many base loci, of dimension at most one, cut such a surface in at most finitely many points per system. On the surface each restricted class is vertical and nef. Its degree on each individual fibre component vanishes, since the nonnegative component degrees weighted with multiplicities add to zero. For a connected fibre the component intersection matrix has kernel the fibre multiplicities (Zariski's lemma, also obtained from the connected intersection graph and \((\sum m_i C_i)C_j=0\)). At a transverse general point of each of the finitely many image curves this forces the coefficients of all components to be in the full fibre proportion. Prime components can geometrically split there, but the coefficient on each of their split components is the inherited prime coefficient, and the generic multiplicity is the multiplicity of that prime in the base pullback. Generic smoothness of the prime over its image in characteristic zero justifies this comparison on the slice. Therefore the effective presentation itself is a sum of whole pullbacks of base curves with real coefficients. The dual plane has Picard number one, proving the assertion.

On the entire \(\Gamma\)-orbit of (13), \(P\) modulo 2 is the nondegenerate alternating matrix. Old unimodular congruences preserve it over \(\mathbb F_2\); both diagonal increments and the off-diagonal increment under \(T^n\) in §1 are even. Every effective class with this parity has positive even diagonal entries by semidefiniteness and odd mixed entry. Its trace is at least four. Hence \(u_L\) is all-word trace-minimal for **this** enlarged group.

Already \(H'=2H-E_1-E_2-E_3\), the quadratic plane change at the first three points, gives a second example. Its contracted sections are the three strict lines joining those points and the six remaining exceptional sections, all disjoint. It supplies a strict-descent counterexample for a concrete proposed inner cone. Take the convex cone generated by B8's finite absolute lifts of the old generic quotient generators (the small transforms of \(p_1^*(S_s+2F)\)), \(z,A,B'\), and the original secant \(u_H\). All generators are actual movable classes. Each lift has old rank one, as do \(A,B'\); \(z\) has rank zero. If the ambient extremal \(u_{H'}\) were in an old \(J\)-translate of this cone it would, by primitivity and its rank-two matrix, be the corresponding translate of \(u_H\). The next calculation excludes this. The same argument applies if the proposed cones are assembled from finitely many old translates of these individual generators. Old trace/translation normalizations of \(u_{H'}\) which retain its minimum trace still witness the obstruction. There is no inference about the existence of a trace-neutral route or of a temporary trace increase in the larger group.

Write \(L=3O+\mu+tF\), \(\mu\in\Lambda\), so \(t=(10+\|\mu\|^2)/6\) since \(L^2=1\). In (1) the two degree-zero coordinates of \(u_L\) equal \((\mu,\mu)\). Under old translations their quotient for fixed \(P=M_0\) is
\[
  \Lambda^2/M_0\Lambda^2 \ \simeq\ \Lambda/3\Lambda,\qquad
                     (\alpha,\beta)\longmapsto\alpha+\beta\bmod3 .
\]
Indeed \(M_0^{-1}\) immediately computes the kernel. An integral basis isometry of \(M_0\) acts on the first, binary, discriminant quotient \(\mathbb Z^2/M_0\mathbb Z^2\) by a sign and trivially on the tensor factor \(\Lambda\), by (1). Consequently two such secants are \(J\)-equivalent only if \(\mu'\equiv\pm\mu\bmod3\Lambda\). Conversely simultaneous translation on the two surface coordinates changes \(\mu\) by \(3w\) up to sign, and old inversion changes its sign. The fibre coefficient of the surface line is determined by its square one. The simultaneous actions preserve the strict diagonal, since they take it to itself on the old smooth locus, so these congruences suffice. For \(H,H'\), both have zero intersection with \(O\). The difference of their \(\mu\)'s is \(H-E_1-E_2-E_3\), and their sum modulo three is \(-E_1-E_2-E_3\). Both are nonzero already in the surface Picard lattice modulo three. Thus they are inequivalent under \(J\).

**Theorem 2.** All the plane secant rays together have exactly 1,920 simultaneous old-translation orbits and exactly 960 orbits under \(J\). Each representative is an actual movable semiample divisor on \(X\).

Here is the geometric test and its finite certificate. The section intersection is
\[
 L S_\lambda=-\tfrac43+\tfrac32\|\lambda-\mu/3\|^2,\qquad
 S_\lambda S_\nu=-1+\tfrac12\|\lambda-\nu\|^2 .                         \tag{14}
\]
For a plane model nine sections vanish on \(L\); all sections have nonnegative intersection. Thus the minimum squared length in \(\mu+3\Lambda\) is exactly eight. Conversely any residue whose minimum is eight has, by the computation below, precisely nine lattice points attaining it. Pick one such \(\mu\), so \(t=3\). The corresponding nine \(\lambda\)'s give disjoint \((-1)\)-sections by (14): for distinct closest vectors, the squared distance between their corresponding \(\lambda\)'s is a positive even integer at most \(32/9<4\), hence two. Their contraction is a smooth projective rational surface of Picard number one, hence the plane (classification of minimal rational surfaces). The integral \(L\) is orthogonal to all nine contracted curves and therefore descends to an integral line on the plane, of square one. Its degree on the old elliptic fibre is positive, giving the positive plane line. This proves actual geometric realization for every counted residue. Negation has no fixed nonzero residue modulo three.

Both independent integer enumerations below were executed. The first uses the usual \(E_8\) model in doubled coordinates \(v\in\mathbb Z^8\) with all coordinates of one parity and \(\sum v_i\equiv0\bmod4\), and squared norm \(\sum v_i^2/4\). Coordinate residues modulo three identify its quotient by \(3E_8\). Indeed if two such tuples are congruent componentwise, their difference divided by three retains common parity and has sum divisible by four. Recursion exhausts *all* vectors of squared norm at most eight in both parity classes. The second uses precisely the surface lattice \(dH-\sum_{i=1}^8a_iE_i\), \(\sum a_i=3d\), with squared norm \(\sum a_i^2-d^2\). For norm at most eight, Cauchy gives \(9d^2\le8(d^2+8)\), so \(|d|\le8\). Coordinatewise residues of \((d,a_1,\ldots,a_8)\) have kernel \(3\Lambda\). The recursion's only deletion is Cauchy's necessary condition for the remaining integer coordinates. In both runs there are \(3^8\) distinct residues, so every coset has a representative within the cutoff. Larger vectors cannot alter any minimum or its multiplicity. No randomized point, floating-point norm or elliptic-period computation is used.

~~~python
from collections import Counter, defaultdict
from math import isqrt

def record(table, coords, norm):
    table[tuple(value % 3 for value in coords)][norm] += 1

def standard(table, values, budget, parity):
    if len(values) == 8:
        if sum(values) % 4 == 0:
            record(table, values, (32 - budget) // 4)
        return
    bound = isqrt(budget)
    for value in range(-bound, bound + 1):
        if value % 2 == parity:
            standard(table, values + (value,), budget - value * value, parity)

def surface(table, d, values, remaining_sum, budget):
    places = 8 - len(values)
    if remaining_sum**2 > places * budget:
        return
    if places == 0:
        record(table, (d,) + values, 8 - budget)
        return
    bound = isqrt(budget)
    for value in range(-bound, bound + 1):
        surface(table, d, values + (value,), remaining_sum - value,
                budget - value * value)

def summarize(table):
    return (len(table), Counter((min(row), row[min(row)]) for row in table.values()),
            sum(row[8] for row in table.values()))

first, second = defaultdict(Counter), defaultdict(Counter)
for parity in (0, 1):
    standard(first, (), 32, parity)
for d in range(-8, 9):
    surface(second, d, (), 3*d, d*d + 8)
assert summarize(first) == summarize(second)
size, census, norm_eight_vectors = summarize(first)
print(size, sorted(census.items()), norm_eight_vectors)
~~~

| Minimum squared norm | Multiplicity of the minimum | Number of residues |
|---:|---:|---:|
| 0 | 1 | 1 |
| 2 | 1 | 240 |
| 4 | 1 | 2,160 |
| 6 | 3 | 2,240 |
| 8 | 9 | 1,920 |

Each run counts 6,561 residues and 17,520 norm-eight vectors in total; the latter includes norm-eight *nonminimal* vectors. Taking one representative for each pair of opposite last-row residues repairs the concrete inner cone for every plane secant under old translates. This count is for the over-identity group \(J\) and this named family of rays. It counts neither full-group orbits nor unmarked contraction targets; every target in this display is a projective plane.

## 6. The two K3 ray quotients and the eight vertical parameters

Consider \(a_1=r_1p_1:X\to\mathbb P^1\), the contraction of \(A\). The fibre over its actual generic field \(k=\mathbb C(\mathbb P^1)\) is denoted \(S/k\). A general ruling line \(\ell\) in \(R\) maps to \(B\) with degree two, branched over two smooth old fibres for general choice. It avoids the resolving centres. Thus the slice is a double cover \(\pi:S\to R_k\) branched over two old fibres. Adjunction gives \(K_S=0\), and on a geometric fibre the direct image is \(\mathcal O_R\oplus\mathcal O_R(-F)\), with both first cohomologies zero. The general geometric slice is K3. The morphism to the ruling has connected fibres by geometric connectedness of this generic fibre and Stein factorization.

For \(j\ne1\) put \(U_j=p_1^*E_j\). At the line through \(b_1,b_j\) the two components are \(U_j\) and \(A-U_j\), both isomorphic to \(R\). Indeed \(E_j,D_1-E_j\) are sections of the old pencil, avoiding its nodal points. All other ruling parameters have one component: the first-factor ruling fibre is an irreducible line of old degree two, its generic inverse under \(p_1\) is geometrically integral, and \(p_1\) is equidimensional, even over the resolving curves. Consequently the whole vertical divisor span is \(W=\langle A,U_j:j\ne1\rangle\), of dimension nine by the surface Picard basis. Closure of a generic divisor and the extension of generic principal divisors give the actual rational Picard quotient. Since geometric \(\operatorname{Pic}^0(S)=0\), geometric numerical restriction has the same kernel over the reals. An invariant rational geometric class is realized up to a positive multiple by norm of a representative over a finite Galois extension. Conversely a geometrically trivial actual bundle is trivial by base change of its space of global sections; geometric numerical triviality on a K3 implies geometric triviality. These arguments identify
\[
  N^1(X)_{\mathbb R}/W\simeq
       \operatorname{NS}(S_{\bar k})_{\mathbb R}^{\operatorname{Gal}(\bar k/k)}
       \quad\text{of dimension }11.
\]
The finite Galois image on a finitely generated geometric Néron–Severi lattice justifies real scalar extension of the fixed rational space. No assertion about the full geometric Picard rank is needed.

In contrast, taking **all contracted curves** gives
\[
                  N^1(X/\mathbb P^1)_{\mathbb R}
                    =N^1(X)_{\mathbb R}/\mathbb R A,\qquad \dim=19.      \tag{15}
\]
Relative numerical triviality first implies zero geometric generic restriction by spreading a curve over a finite extension and specializing its intersection degree. Hence it remains to check a class \(cA+\sum t_jU_j\). On the component \(U_j\simeq R\) its restriction is \(-t_jF\), since \(E_j^2=-1\) on the first surface. The other special pairs do not meet this one. An old section on this copy of \(R\) is a contracted curve of \(a_1\) and tests \(-t_j\). Thus all \(t_j\) vanish. Conversely \(A\) vanishes on every contracted curve. The computation uses the eight fibres in addition to the generic K3 lattice.

All actual field automorphisms \(\operatorname{Aut}_k(S)\) give pseudo-automorphisms of \(X\) over this ruling by the graph argument in §1. The converse holds since a birational self-map of a smooth projective K3 is an automorphism. A geometric automorphism over \(\bar k\) is not assumed to descend. Theorem 1.4 of Höring–Pacienza–Xie gives a rational polyhedral fundamental domain for the **actual relative effective movable cone** in (15) under the full actual over-ruling numerical group. Both total space and base are smooth projective, the map is a fibration, its very general fibre is a projective IHS surface, and every nef line bundle of a projective K3 surface in characteristic zero is semiample. For the latter input Riemann–Roch makes a nonzero nef rational class effective after a multiple, and surface log abundance for a sufficiently small effective klt multiple yields semiampleness. This is the relative theorem with all fibre curves, not an application of an algebraically closed generic K3 action. The field K3 cone theorem has its own field-automorphism formulation. [Höring–Pacienza–Xie, Theorem 1.4 and Definition 1.2](https://arxiv.org/html/2410.11987v1) · [Bright–Logan–van Luijk, Corollary 3.15](https://doi.org/10.1007/s40879-019-00337-4) · [Fujino, *Minimal model theory for log surfaces*, Theorems 7.2, 8.1](https://www.math.kyoto-u.ac.jp/~fujino/logsurface27.pdf)

The projected cone \(\pi_A(C)\) is exactly this nineteen-dimensional relative effective movable cone. The forward inclusion holds by preservation of relative movability of absolute moving systems, continuity and effectivity. For the reverse it suffices, by the relative theorem and the actual over-ruling action, to lift the finitely many rational generators of its domain. A positive multiple of each relative rational effective class has an effective rational representative (a base twist supplies global sections if effectivity was taken relatively). This follows from rational linear elimination in an effective presentation and ample twisting of the nonzero direct image. For a small rational klt perturbation, existence of a relative good model holds for the effective surface fibres. A relatively closed-movable point admits a small weak model, and on it the effective rational transform is relatively semiample by relative abundance for this good-model situation. One can equivalently take a divisor-directed relative good MMP: divisorial contraction of a component is excluded by closed movability, by the same small-model lemma. A sufficiently divisible multiple of the relatively semiample line becomes globally generated after a large twist from \(\mathbb P^1\): the relative evaluation is surjective and its coherent direct image becomes globally generated. Its small transform is an actual effective absolute movable lift on \(X\). Different generators may require different markings and twists. Finite sums of these lifts and actual group transport prove the assertion. \(N^1(X)/\mathbb RA\) and the relative space have already been proved identical in (15). [Li–Zhao, Lemma 2.3, Theorems 2.4 and 2.7, proof of Lemma 5.2](https://arxiv.org/html/2206.13701v8)

For clarity, the projected cover also gives a finite collection of absolute cones containing the fibre ray and a reduced residual set with a quantitative shape. Choose lifts \(v_i\in C_{\mathbb Q}\) of the relative covering cone generators. Reduce \(\pi_Ax\) into that cone by an actual over-ruling map \(g\), and choose independent projected generators expressing \(\pi_A(g^*x)\) with nonnegative coefficients. Their sum is bounded by a fixed constant times \(\|\pi_A(g^*x)\|\), by the finitely many inverse linear maps on independent subsets. Let \(v\) be the combination of lifts. Then \(g^*x=v+tA\); for \(t\ge0\) it lies in the explicit-form cone \(\operatorname{cone}(A,v_i)\). For \(t<0\) any fixed ample-intersection functional \(\ell=H_X^2\) implies \(-t\le\ell(v)/\ell(A)\). Thus \(\|g^*x\|\le c\|\pi_A(g^*x)\|\) on that reduced remainder. It is bounded after normalizing the **reduced** projected norm to one. This estimate on the reduced point leaves the absolute effectiveness of a finite cover of that remainder open. It supplies no uniform height bound on an arbitrary lift transported back by unbounded \(g\).

Two entire faces show what the eight vertical coordinates actually do.

1. Let \(l=B'|_S=\pi^*D_2\), a nef isotropic class. If \(r(x)=b_0l\) for \(x\in C\), \(b_0\ge0\), write \(x=b_0 B'+cA+\sum t_jU_j\). The restrictions to the two components of the \(j\)-th special fibre are \(b_0 D_2-t_jF\) and \(b_0 D_2+t_jF\). The plus sign follows from \(E_j\cdot(D_1-E_j)=1\). These restrictions are pseudoeffective: approximate by actual movable systems and in each system take a member omitting the specified prime component. Testing the nef \(D_2\) on both components and using \(D_2^2=0,\ D_2F=2\) forces \(t_j=0\). Finally \(xB'H_X=cAB'H_X\ge0\); the mixed positive intersection is positive because the two rulings dominate their product. Conversely every nonnegative combination of \(A,B'\) is semiample in real sums. Thus
   \[
           C\cap r^{-1}(\mathbb R_{\ge0}l)
                    =\mathbb R_{\ge0}A+\mathbb R_{\ge0}B'.               \tag{16}
   \]
   Here \(r\) denotes geometric generic numerical restriction. Transport (16) by any **actual** over-\(A\) K3 automorphism to obtain the same exact assertion for its full orbit. In particular the closed-movable vertical span on actual classes has only the ray \(A\).

2. Let \(e\) be the class of a fibre of the old elliptic map \(S\to\ell\), where \(\ell\) now denotes the generic first ruling line over \(k\). This fibre is primitive because the old second zero section induces a section. The entire linear preimage of \(\mathbb Re\) is \(p_1^*N^1(R)\): all these ten dimensions restrict to \((LD_1)e\) and already contain \(W\). Inside \(C\) this preimage is exactly \(p_1^*(\operatorname{Nef}(R)\cap\operatorname{Eff}(R))\). If \(p_1^*L\in C\), intersecting an effective presentation with a general \(H_X\) and pushing to \(R\) gives an effective real cycle in a positive multiple of \(L\). For each curve \(C_0\subset R\), restricting moving approximants to the divisor \(p_1^*C_0\) and intersecting \(H_X\) gives \(LC_0\ge0\). Conversely, the pullback of an effective nef class is effective nef. Modulo \(A\) the result is exactly
   \[
            d=LD_1\ge0,\qquad 0\le e_j=LE_j\le d \qquad(j\ne1).         \tag{17}
   \]
   Necessity tests the two components \(E_j,D_1-E_j\). The displayed functionals identify the nine-dimensional quotient of \(N^1(R)\) by \(D_1\): a vector in their joint kernel is proportional to \(D_1\) using the surface intersection form. For every vertex \(d=1,e_j\in\{0,1\}\), take \(L_I=E_1-\sum_{j\in I}E_j\), with \(I\) the index set of ones. It has degree zero on exactly one component of each special ruling fibre. Contract these eight disjoint \((-1)\)-curves. The resulting smooth ruled surface over \(\mathbb P^1\) has smooth line fibres and a section, hence is a \(\mathbb P^1\)-bundle. \(L_I\) descends since it has degree zero on the contracted curves; the descended line has fibre degree one and is relatively generated. A sufficiently positive base twist is globally generated. Pulling back yields genuine absolute moving lifts of all 256 vertices, proving (17) for their real positive sums and at zero. This is an eight-cube at unit projected degree, whereas (16) has a single projected point at unit coefficient. The old-rank-one locus containing these pullbacks already has a finite cover under the larger old group by B8 §6.

The same conclusions hold at \(B'\) after exchanging factors and interchanging the marked ruling indices. The relative theorem at either ray has a larger acting group than the one required in B7's fixed-\(f\) extremal-face criterion. There is a concrete obstruction to replacing them. For nonzero \(w\in\Lambda\) set \(Y_n=p_2^*(t_{nw}^*D_2)\). These are actual nef ruling pencils on \(X\). On the generic \(S\) they are primitive nef isotropic, since \(B'|_S\) has the diagonal section for its elliptic fibration, and the second translation induces an actual field K3 automorphism. Their degrees against \(B'|_S\) equal
\[
       2D_2(t_{nw}^*D_2)=4 n^2\|w\|^2.                                 \tag{18}
\]
This follows by the section translation formula in (1) on \(R\), using \(D_2^2=0\), \(D_2F=2\). Maps over \(f\) fix \(A,B'\), hence preserve the primitive \(B'|_S\)-degree of each K3 ray. Any finite list of absolute rational cones in \(C\) restricts to finitely generated K3 nef cones, and an isotropic nef ray contained in such a cone must be one of its generator rays, by the surface Hodge index theorem. For a missed \(n\), \(Y_n+sA,\ s\ge0\), keeps the same K3 restriction and approaches \([A]\) projectively. Its positive mixed values are nonbig because they are pulled back from the product of the two line pencils. Thus no finite over-\(f\) cover works on a full projective neighbourhood of \(A\), even adding big classes separately. Old independent second-factor translations undo this obstruction over \(A\), while changing \(B'\).

In the other direction \(Z_n=p_1^*(t_{nw}^*D_1)\) are primitive extremal movable rays tending projectively to \([z]\). The surface translation formula has leading term \(n^2\|w\|^2F\). Nef \(Z_n\) has \(Z_n^2=0\) and is extremal in the closed movable cone by Hodge index for the quadratic form \(xyH_X\): products of nef approximants are not required here, because any two movable linear systems have nonnegative product with \(H_X\) by intersecting general members without common divisors, and hence their closed cone lies in one closed Lorentz component. The K3 restriction of the *ambient primitive generator* has multiplicity \(2n^2\|w\|^2\) on the primitive \(e\), again by (18) without the cover-degree factor. This divisibility in the geometric K3 lattice is invariant under every over-ruling pseudo-map and even under its semilinear extension preserving the ray of \(A\). Indeed the primitive semiample \(A\) defines the pencil; equality of its class preserves the complete pencil and induces a base automorphism. Therefore finitely many absolute cones under that stabilizer cannot cover those rays in any neighbourhood of \([z]\), even on adding big classes. The first-factor old translations do identify them under the larger group. These are two different failures of fixed-subgroup coverage. They do not obstruct a cover under the entire absolute group.

## 7. First unpaid absolute bridge and source boundaries

For this threefold a finite **effective** cone covering only the movable interior up to the actual group would suffice for the absolute domain statements. More precisely, in Gachet–Lin–Stenger–Wang's Theorem 6.1 take condition \((2')\): a polyhedral \(\Pi\subset E(X)\) and \(\mathrm{Mov}^{\circ}(X)\subset\operatorname{PsAut}(X)\Pi\). The boundary is zero and the dimension is three, so effective good models are available, their Assumption 2.5 holds for the rational klt Calabi–Yau pair, and their movable effective cone lies in their rational hull by their Corollary 4.12. Theorem 6.1(iii) gives (3), (i) gives (4) and (2), and (ii) gives (1). This gives the effective movable and effective nef fundamental domains, the latter on every SQM, and finiteness of SQM isomorphism types and of \(\mathbb Q\)-factorial birational contraction targets with their Mori chamber conclusions in exactly the authors' sense. For the faithful integral numerical group their Definition 3.2 and Proposition 3.3 give disjoint interiors for nonidentity group elements, not merely distinct translated sets. As the domains are full-dimensional closed polyhedral cones equal to the closures of their interiors, a nonidentity closed translate meeting the open interior would already force an interior/interior intersection. Thus the conditional domains are ordinary in the mission's sense. Weak lc model pairs and arbitrary normal, potentially non-\(\mathbb Q\)-factorial contraction targets of the original C have broader definitions; on this particular smooth absolute threefold the extra implication is available. Take the rational fundamental cone for the GLSW effective movable cone obtained conditionally above. Its actual translates cover in particular the conic span of movable Cartier classes in Li v1, §2.1, since every such class is effective and closed movable. With base a point the generic fibre is the same smooth terminal threefold, the pair has zero boundary, and effective klt good models in dimension three exist. Thus Li v1, Theorems 1.4 and 1.5, using this rational cone in the actual effective cone, give the unmarked weak minimal models and the normal contraction targets in the original conventions. This implication still requires the unpaid interior cover. [Gachet–Lin–Stenger–Wang, current arXiv PDF, Definition 1.2, Theorem 1.4, Definition 3.2, Propositions 3.1 and 3.3, Corollary 4.12, Theorem 6.1](https://arxiv.org/pdf/2406.07307) · [Li, v1, Conjecture 1.1, Theorems 1.4–1.5 and §§2.1, 6.1](https://arxiv.org/html/2309.04673v1)

A concrete sufficient step is to find finitely many rational cones with generators **proved actually effective** such that every \(x\in\mathcal D\cap\mathrm{Mov}^{\circ}(X)\) can be carried into their union by an actual group word. Their conic hull can serve as \(\Pi\), by (3) and invariance of the movable interior; this interior consists of big actual classes. One may also sharpen (4)–(8) by further movable-curve inequalities that retain all reduced movable-interior points and then verify the extremal generators of the refined cone for effectivity. The projection formula for (12) gives a first concrete such inequality. A finite list sufficient for the other mixed directions has not been proved. Fixed divisors are valid generators for this effective-cone approach, so the exposed \(p_2^*O\) alone was never a counterexample to it. The nearby point (12) is. The 960 secant representatives repair the identified plane family, but a neutral change, a temporary height increase, or a different effective-support construction may still be required. A proof of \((2')\) in this way would not require a separate enumeration of every nonbig boundary ray. Conversely the direct boundary enumeration achieved here does not prove \((2')\).

Gachet–Lin–Stenger–Wang's smooth Schoen application in Theorem 1.6 of the cited arXiv version has non-isogenous generic elliptic curves and a smooth fibre product. Here the elliptic factors are identical and a singular product is resolved; only their general good-model and conditional equivalence statements are used. The exact-image K3 application of Höring–Pacienza–Xie in §6 concerns the full relative over-ruling group. Neither that theorem nor the ordinary field K3 domain replaces the base-height and subgroup conditions of B7, §7. No equality of the nineteen-dimensional ray quotient with the eleven-dimensional invariant lattice, numerical fullness of an arbitrary geometric K3 group, or factorization of a three-factor theta pushforward is used.

The original mission, definitions and formulation-precision texts have respective SHA-256 f1aa7ca43bcff65f02bd5f0e99c78278f6b5720cbec4d56e9c182e51444da16c, 3728e0bb32149dcf7022275a00ff2606f238c2dd5c84a79def5e596ae3a7b299 and e2c46e5b098ade7c41f9c25a73c75556ec57fd634d7da86f4e39354071a53953. The full profile packet SHA-256 is 7c5757d1889e3987fa42da25d2bcdf5d82b56b631f90c0b9b884e18e4cc73680. Predecessor SHA-256s are a65cf24a5994f6d930c35222df6096dd89a4512593683970d855df704effefcc (B7), 30f858dee36c9436ad1ca9d1c1f15697100dce23673f026ddbdcd82efdbd6189 (B8) and d84d3f15a96ff195286d5871c94272fa67fe012f7bd64c39cbebf581bc949d43 (B9). The B9 freeze is BOSS3-BASE-CHANGING-TRANSLATION-AND-TERMINAL-HEIGHT-R9, revision 3295d9ba55dd2b0a845695a810746419734fe07eaff01b9dc8cc449953ef2de7, wrapper SHA-256 15fb3df943a1c945f0fb21d5a6c28f7bc9e1ad5b6368c17a2483883074fa0bd3. The local R10 dispatch has SHA-256 df31a3cdb934b8563d86111cd32a66c05aec0fc359a6597564897a4bce22bc6b. The dispatch and this fresh research turn are specific to this Boss3 workspace. [Original mission](../../../../archives/morrison-kawamata-cone/state/mission_original.md) · [Definitions](../../../../archives/morrison-kawamata-cone/state/definitions.md) · [Formulation precision](../../../../archives/morrison-kawamata-cone/state/formulation_precision.md) · [Round dispatch](dispatch-round010.md)

The original arbitrary-dimensional A+B+C remains open, including the absolute threefold step above. No assertion about non-\(\mathbb Q\)-factorial Cartier representations, disconnected morphisms, unrestricted abundance, or either original unmarked count follows from the finite spectrum or subgroup calculations.

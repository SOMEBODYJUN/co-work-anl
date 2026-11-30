# Which elliptic base faces can retain a minimum old trace on the diagonal banana threefold?

**Boss3 informed-b, actual round 026. Author candidate for exact-version nonauthor review.** Let \(P=(\begin{smallmatrix}p&b\\ b&q\end{smallmatrix})\) be the old polarization of a movable class on the fixed very general diagonal banana threefold. Suppose its trace is minimal under the full absolute pseudo-automorphism group, \(P>0\), and \(p\ne q\). If the class lies on any actual transport of one of the marked degree-five del Pezzo base-nef faces, that entire transported face already occurs among the old transports of the geometrically reconstructed fibrations. At \(P_5=(\begin{smallmatrix}2&1\\1&3\end{smallmatrix})\) such a class has integral first old Mordell–Weil vector. Thus no word in the full group applied to any point of these faces can produce a positive-old-family-degree original minimum in the specified box. The obstruction uses the genus of a common curve of two pencils, and holds for real classes.

There are nevertheless infinitely many actual transports outside the old family. We determine the entire field Mordell–Weil action on all twenty coordinates, including the nine component permutations of undoubled points. One explicit interval on a transported face is nonbig and has uniformly positive degree for **every** old-family elliptic curve. Its two old Mordell–Weil vectors are nonintegral in every reduced old marking for irrational parameters. Its full minimum is five and its displayed reduced old trace is strictly larger. The positive-degree full-minimum residual and the unrestricted absolute and relative Morrison–Kawamata A+B+C problem remain open.

## 1. The two families of faces

All varieties are over \(\mathbf C\). Write \(R\to\mathbf P^1\) for the marked very general rational elliptic surface with twelve integral nodal cubics, \(H,E_1,\ldots,E_9\) for its plane marking, \(F=3H-\sum E_i,\ O=E_9\), and \(\Lambda=(F,O)^\perp\) with positive pairing minus the surface intersection. Put \(\mu(D)=D-(FD)O-(FD+DO)F\). Let \(X=\mathrm{Bl}_\Delta(R\times_{\mathbf P^1}R)\), with projections \(p_i\), strict diagonal \(\delta\) and \(z=p_1^*F=p_2^*F\). The actual absolute divisor lattice has basis
\[
           H_1,E_{11},\ldots,E_{19},H_2,E_{21},\ldots,E_{28},\delta .
                                                               \tag{1}
\]
The fibre relation eliminates the second \(E_9\). On this smooth projective Calabi–Yau threefold the numerical and line lattices agree. A class with old data \(P,m_1,m_2,k\) is
\[
 p_1^*((p+b)O+m_1)+p_2^*((q+b)O+m_2)-b\delta+(k+p+q+b)z .
\]
The old group \(J=\Lambda^2\rtimes\mathrm{GL}_2(\mathbf Z)\) consists of actual translations and binary changes over the old base identity. Its translation \(\tau_w\) sends \(m\) to \(m-Pw\) and \(k\) to \(k-\langle m,w\rangle+\langle w,Pw\rangle/2\). Binary changes send \(P,m\) to \(G^tPG,G^tm\). The faithful numerical group of all actual absolute pseudo-automorphisms is \(\Psi\). For \(a=p+q\), a full minimum \(x\) means \(a(gx)\ge a(x)\) for every \(g\in\Psi\). The cones used below are closed movable \(\mathcal M\) and finite sums of actual effective Cartier classes \(E\). [Bryan, Definition 1 and §5](https://arxiv.org/abs/1902.08695) · [Reviewed old conventions and actions](../../../../archives/morrison-kawamata-cone/state/banana_ruling_actions_and_boundary_covers_boss3.md)

Take \(A=E_1+E_2+E_3,\ N=H-E_4,\ Q=2H-\sum_{j=5}^9E_j\), and
\[
 U=p_1^*A+p_2^*A-\delta+z,\qquad V=p_2^*N,\qquad W_i=p_2^*E_i,\quad 1\le i\le3 .
\]
The reviewed two sequences of six projective flops give a smooth small model \(X'\) with a flat genus-one morphism \(f:X'\to B=\mathrm{Bl}_3(\mathbf P^1\times\mathbf P^1)\). The marked points have distinct coordinates in each ruling. Its generic curve over \(\mathbf C(B)\) is geometrically integral and has a degree-one point. Write \(u,v,e_1,e_2,e_3\) for the base classes with pullbacks \(U,V,W_i\). The fibre-degree covector \(h\) cuts out the exact face \(\mathcal F=\mathcal M\cap\ker h=f^*\operatorname{Nef}(B)\). In all real degrees \(h\ge0\) on \(E\) and \(\mathcal M\). The base cone has ten basepoint-free generating rays. We use the following divisor identities, writing the same symbols for base classes and their pullbacks in the table.

| Pencil or plane net | Class | Old \((p,b,q)\) | Established minimum used |
|---|---|---|---|
| \(V\) | \(v\) | \((0,0,2)\) | 2 |
| \(K_4\), \(K_i,\ i\le3\) | \(u\), \(u+v-e_j-e_k\) for \(\{i,j,k\}=\{1,2,3\}\) | \((2,1,2)\) | 4 |
| \(J_i,\ i\le3\), \(J_4\) | \(u+v-e_i\), \(u+2v-\sum e_i\) | \((2,1,3)\) | 5 |
| \(L\) | \(2u+v-\sum e_i\) | \((4,2,3)\) | lower bound 6 proved below |

Write \(e'_i=L-K_i\). These are the three strict \(u-e_i\) and the graph \(u+v-\sum e_i\) in the order \(i=1,2,3,4\). They are disjoint exceptional curves for the plane of \(L\). Direct substitution gives
\[
         V=2L-\sum e'_i,\qquad J_i=V+e'_i,\qquad L+V=K_i+J_i .
                                                               \tag{2}
\]
All four \(K_i\) are primitive triple K3 pencils. The distinct pairs \(K_i,V\) have intersection one on \(B\). Their basepoint-free maps give a birational morphism \(B\to\mathbf P^1\times\mathbf P^1\), since the intersection counts the degree over a general point. Their joint generic fibre on \(X'\) is the \(f\)-curve. [Reviewed B14 §§3–5 and B15 §§2–6,8](../../../../archives/morrison-kawamata-cone/state/banana_triple_k3_and_elliptic_base_faces_boss3.md)

The **old family** consists of the B15 construction repeated on this same \(R\) in the finite \(W(E_8)\) plane re-markings fixing \(F,O\), followed by any \(J\)-transport. Re-marking labels actual contractions of nine disjoint exceptional sections and repeats the fibration construction. The finite Weyl group is generated in this plane presentation by point permutations and the quadratic plane change at the first three points. These are birational changes of the smooth marked-pencil parameter space with inverse changes of marking. Pull back all the proper very-generality exceptional loci for the reviewed B14/B15 construction by those finitely many marking changes and exclude their countable union, together with the exceptional loci of the changes themselves. This gives the stated simultaneous very-generality on this same surface, without putting \(W(E_8)\) into \(\Psi\). Every fibre covector \(h_{\rm old}\) of this family satisfies \(h_{\rm old}(z)=4\). In fact on the generic second-ruling K3 the new fibre is \(\pi^*A+2e-d\), with \(e\) the old elliptic fibre and \(d\) the diagonal section. It meets \(e\) twice, and \(z|_K=2e\). All old transports fix \(z\). The **full family** permits arbitrary \(g\in\Psi\) on each such face. It is usually larger in a fixed marking. Sections 2–3 compare the families at a full minimum. They use no numerical count of the old faces. [Old-family construction and degree, B21 §1](round021.md) · [Reviewed genus-one model and generic K3](../../../../archives/morrison-kawamata-cone/state/banana_triple_k3_and_elliptic_base_faces_boss3.md)

## 2. Recognizing the old fibration from two simultaneous minima

**Lemma.** For an actual \(g\), if \(a(gK_i)=4\) and \(a(gV)=2\) for any one \(i\), then \(g\mathcal F\) equals an old-family face. Only an old signed permutation of the axes, followed by true old translations and a geometric plane re-marking, is needed to describe it.

The old matrix of an effective class is positive semidefinite by restriction to the geometric generic abelian surface. At trace four the primitive triple K3 has a positive definite matrix admitting no integral diagonal marking, by the reviewed triple-pencil distinction. It is old-trace-minimal in this marking. Flipping the mixed sign and permuting axes are allowed. Integral binary reduction therefore gives the actual entries \((2,1,2)\), since an entry one on the diagonal would make a reduced integral form diagonal. The primitive \(gV\) of trace two is a pullback conic ruling on a single factor. Indeed in any rank-one marking the integral kernel gives a single factor after a binary change. The reviewed rank-one description gives a nef surface pullback. Its pencil with Iitaka dimension one and positive old degree is a primitive conic by square zero, adjunction and primitivity. Its matrix is \(2vv^t\) with primitive integral \(v\). At trace two this is a coordinate axis. Rank zero is the abelian pencil, and any integral positive definite matrix of trace two is diagonal. A nonbig positive diagonal movable class is a positive sum of two conic pullbacks and has Iitaka dimension two when rational. These exclude the other ranks. This also proves
\[
                          a(gV)\ne3\quad\text{for all }g.                \tag{3}
\]
For a positive definite integral form of trace three old reduction gives trace at most three, hence a diagonal form. In rank one the trace \(2\|v\|^2\) is even. [Reviewed diagonal and rank-one descriptions, B12 §§6–7](../../../../archives/morrison-kawamata-cone/state/banana_ruling_actions_and_boundary_covers_boss3.md) · [Reviewed integral mixed slice and K3 distinction, B14 §§3–5](../../../../archives/morrison-kawamata-cone/state/banana_triple_k3_and_elliptic_base_faces_boss3.md)

Orient the conic on the second factor and the mixed sign positively. B14 §3 normalizes the two old Mordell–Weil entries of the triple by **translations** at this matrix. This makes \(gK_i=U_{A'}=p_1^*A'+p_2^*A'-\delta+z\) for an actual sum \(A'=S_1+S_2+S_3\) of disjoint old sections. The other trace-four alternative is a plane secant with Iitaka dimension two. The second-factor conic remains \(p_2^*N'\) for an actual ruling \(N'\) under these translations.

We compute the genus of their common curve before assuming the triple is vertical for the ruling. Take a general complex ruling line \(\ell\in|N'|\). The surface \(K=R\times_{\mathbf P^1}\ell\) is the smooth conic-ruling K3 because a general line avoids the old nodes and has the two distinct smooth branch values of the reviewed construction. Write \(\pi:K\to R\), \(e\) for the fibre over \(\ell\), and \(d\) for the diagonal section. Then
\[
 U_{A'}|_K=\pi^*A'+(N'A'+2)e-d,\qquad
               (U_{A'}|_K)^2=2N'A'.                                   \tag{4}
\]
Here \((\pi^*A')^2=2(A')^2=-6,\ \pi^*A'e=3,\ \pi^*A'd=N'A',\ ed=1,\ d^2=-2\). On the original smooth threefold in the **normalized** marking, apply B14's secant construction anew for \(A'\). The complete pencil there has exactly the six simple base curves \((S_i,S_j)\) for \(i\ne j\). This computes the base scheme after normalization directly, even if a comparison map flops one of the earlier marked curves. A second section contracted by \(N'\) misses the general line. Otherwise its map to the ruling base is separable and the general line cuts it transversely. Restricting the two transverse generators of each base-curve ideal therefore gives precisely \(2N'A'\) distinct simple base points on \(K\). The two linear parts are independent at each. Off this finite set general members are smooth by Bertini, and they are smooth at each base point. Blowing up each simple base point resolves the restricted pencil there and preserves the smooth general curve.

To compare the genus, choose bases for the two complete pencils \(K_i,V\) on \(X'\), and denote their two section ratios by \(\lambda_i,\nu\). Their base maps have intersection degree one, so \(\mathbf C(\lambda_i,\nu)=\mathbf C(B)\) inside \(\mathbf C(X)\). An actual small marking, including the subsequent old normalization, identifies the spaces of global sections of each pencil by strict transform of divisors of rational functions. It carries these **two subfields together** to the ratios of the complete \(U_{A'},p_2^*N'\) pencils. Changing a two-section basis only reparametrizes the relevant \(\mathbf P^1\). Over this transported subfield the common function field is therefore the function field of the same smooth geometrically integral genus-one curve. Resolving the normalized rational pair gives its smooth proper generic curve. Geometric integrality and smoothness hold over a dense base open after shrinking. One may therefore take a general second parameter and then a general first parameter there. On \(K\) the second pencil is fixed and the first has the simple base points just computed. Thus this fibre has the genus of the smooth connected curve cut on \(K\) by a general member of the specified two-section system for \(U_{A'}\). Adjunction and (4) give \(1+N'A'=1\). Consequently \(N'A'=0\).

Each \(S_i\) thus lies in a split \(N'\)-fibre. They are in distinct fibres since the two components of any split fibre have intersection one. Use any conic plane marking for \(N'\), available for every old conic by the reviewed ruling classification. In it \(N'=H'-E'_4\), where the primes on these surface symbols denote the new plane presentation. Its eight split fibres have the pairs \(E'_j,N'-E'_j\) with \(j\ne4\). Permute the eight labels and choose the component on each of the three prescribed fibres. To flip two component choices simultaneously, use the reflection in \(N'-E'_i-E'_j\), which sends \(E'_i,E'_j\) to \(N'-E'_j,N'-E'_i\) and fixes \(N'\). Compose it with the transposition of \(i,j\). Use one of the five spare fibres if the prescribed number of flips is odd. This produces a plane marking in which the three given \(S_i\) are its first three exceptionals and \(N'\) is its line minus fourth exceptional. The reflection is precisely the plane quadratic change based at the fourth, \(i\)-th and \(j\)-th points. Intrinsically the new exceptional classes have old degree one, square \(-1\) and pairwise intersection zero. On \(R\) Riemann–Roch gives effectivity. Such a divisor consists of a section and a multiple of the integral fibre, and its square forces that multiple to vanish. Contracting the nine disjoint sections gives the plane with the stated line. Thus this step changes geometric data on the same surface.

To align this marking with the finite list, take the simultaneous actual old section translation sending its ninth exceptional to \(O\). The remaining marking isometry fixes \(F,O\) and acts on \(\Lambda=E_8\). Every integral isometry of this lattice preserves its norm-two roots, and after a Weyl element fixes a simple chamber. The \(E_8\) diagram has no automorphisms. It is therefore in \(W(E_8)\), for which the very-generality was checked in §1. The two rational pencils are now the actual \(U,V\) in the resulting B15 construction. Their joint generic fibre fields and their numerical covectors agree with the transported ones. General complete fibres on the two small models miss the comparison's exceptional loci, which are at most curves and cannot dominate a surface base. They agree as multiplicity-one curves on the common open. The equality of the closed movable degree-zero face to base nef pullback makes the **entire faces** equal. This proves the lemma.

## 3. All full minima with unequal old diagonal entries

An effective prime divisor of old trace zero must be an old fibre. A horizontal prime meets the ample sum of the two axes on the generic abelian surface positively, while the old fibres are integral and generically reduced, with no extra divisors in the small resolution. Every old fibre moves. Each \(e'_i\) in (2) is a \((-1)\)-curve on \(B\), so every positive power of its pullback has a one-dimensional section space by connected pushforward. The same holds for each prime summand by multiplication by the complementary divisor. The three strict ruling pullbacks each have at least two distinct prime summands from the reviewed triple fibres. Over the strict graph the two primes are supplied by the reviewed generic K3 and its fourth fibre root. Under every \(g\) these primes remain rigid since small maps preserve sections. Each has positive integral old trace. Thus
\[
              a(ge'_i)\ge2,\qquad l:=a(gL)=a(gK_i)+a(ge'_i)\ge6 .
                                                                    \tag{5}
\]
We use this elementary rigid-prime argument also appearing in B17 §2. Its original manuscript retains its own review status. [Reviewed split components, B15 §§4–5](../../../../archives/morrison-kawamata-cone/state/banana_triple_k3_and_elliptic_base_faces_boss3.md) · [B17 §§2–3](round017.md)

If \(a(gJ_i)=5\), (2), (3) and (5) force \(a(gV)=2\). There is also a \(K_j\) with \(a(gK_j)=4\). For \(i\le3\) use \(j=4\) and \(J_i-K_4=v-e_i\). For \(i=4\) use \(j=1\) and \(J_4-K_1=v-e_1\). A strict ruling line \(v-e_i\) is a \((-1)\)-curve, so its pullback has rigid prime summands, each of positive trace. Therefore \(a(gK_j)\le4\), giving equality by the reviewed minimum. The lemma applies whenever any of the four plane minima is attained.

**Theorem.** Let \(x=g f^*D\) for \(D\in\operatorname{Nef}(B)_{\mathbf R}\), allowing every reconstructed B15 base and every \(g\in\Psi\). If \(x\) is an original full minimum, \(P(x)>0\), and \(p(x)\ne q(x)\), then \(g\mathcal F\) is an old-family face.

First suppose \(l=6\). Equality in (5) gives all four \(a(gK_i)=4\) and \(a(ge'_i)=2\). Each \(ge'_i\) consists numerically of two effective trace-one primes, each with diagonal old matrix by positive semidefiniteness and integrality. Since \(gK_i=gL-ge'_i\), the four \(gK_i\) have the same mixed sign. Their matrices are \((2,\pm1,2)\) by §2. Consequently all four \(ge'_i\) have one common diagonal matrix \((s,0,2-s)\), \(s=0,1,2\). Equation (2) gives \(P(gV)=(4-2s,\pm2,2s)\). Positive semidefiniteness excludes \(s=0,2\). Thus \(s=1\), so \(gL\) and all four \(ge'_i\) have equal diagonal entries. These five vectors span the marked base space, so \(p(x)=q(x)\). This excludes \(l=6\) under the hypothesis.

For \(l\ge7\), the functional \(a\circ g\) is at least \(a\) on each of the ten original nef generators, using (5), the three known primitive minima and the raw trace seven on \(L\). It dominates on the real cone. Full minimality of \(x\) gives the reverse inequality at \(D\) by comparison with the marking \(g^{-1}\). Hence equality holds on every generator occurring with positive coefficient in **any** generating expression for \(D\).

If such an expression contains any \(J_i\), or both \(V\) and some \(K_i\), the preceding conclusions apply. If it contains both \(V,L\), substitute a small positive multiple of \(L+V=K_i+J_i\) to obtain the first case. If it contains \(L\) with neither \(V\) nor any \(J_i\), its other terms can only be \(K_i\). In that case \(q(D)-p(D)<0\). On the original marked base \(p(D)=2b(D)\), and the actual old binary change with columns \((0,1)^t,(1,-1)^t\) changes the trace by \(q(D)-2b(D)=q(D)-p(D)\). It would lower the trace of \(D\), contradicting the equality \(a(D)=a(x)=\min_\Psi a\). The remaining expressions contain only \(V\), or only some \(K_i\). In the first case \(gV\) has trace two and rank one. In the second every occurring \(gK_i\) has trace four and equal diagonals, so their sum has equal diagonals. Neither is possible. The argument exhausts every real input, including proper faces of the base cone.

In the B22 box \(|p-2|,|b-1|,|q-3|\le1/16\), all matrices are positive definite and \(p<q\). On a full minimum, vanishing on the fibre of **any** member of the full family is therefore equivalent to vanishing on a member of the old family. Here we use the reviewed real closed-movable face theorem in both directions. This equivalence does not need the B21 census or its positive-degree floor. At a positive Gauss minimum with \(p<q\), the normalized face of the lemma has \(p_{\rm norm}=2b_{\rm norm}\). Its axes differed only by signed permutation. The Gauss bound \(2|b|\le p<q\) forces \(p_{\rm norm}=p=2|b|\). At \(P_5\) the coefficient of the normalized triple pencil in any base pullback is \(p/2=1\), and the other generators of the **base vector space** \(V,W_1,W_2,W_3\) are second-factor classes. Its first old vector is therefore the integral \(\mu(A')\). Undoing the sign and actual old translations at this integral matrix preserves integrality. In particular none of the full transports of the entire face gives a \(P_5\) minimum with two nonintegral old vectors. This integrality conclusion uses the full-minimum comparison in the displayed marking.

One can use the least old-family degree \(d_{\rm old}\) here, including for real classes. To recall its attainment without the candidate census, put \(\theta=P^{-1}m,\ I=k-\langle m,\theta\rangle/2\), \(s_0=(\mu(2A+2F-N),\mu(2N))/4\), and \(C_0=(\begin{smallmatrix}5/8&-1/4\\-1/4&1/2\end{smallmatrix})>0\). On the generic ruling K3 the fibre intersections with first and second factor lines are the surface pairings with \(2A+2F-N\) and \(2N\) respectively. Both \(z\) and \(\delta\) have degree four. Hence \(h/4=k+3p/2+q+b/2-\langle m,s_0\rangle\). The Gram entries of \(s_0\) are \(7/4,1,1\) in order \(11,12,22\). Completing the square after the actual old change gives the generic degree divided by four as
\[
 I+\operatorname{tr}(C_0 G^t P G)+\tfrac12\|\theta-w-Gs_\omega\|_P^2,
 \qquad s_\omega=\omega s_0,\quad \|t\|_P^2=\langle t,Pt\rangle .
\]
At fixed \(P>0,I,\theta\), any fixed upper bound first bounds the integral \(G\) since the two matrices \(C_0,P\) are positive definite. It then bounds the integral \(w\) for the finitely many geometric re-markings \(\omega\). The minimum is attained. Thus in the stated box the absence of any vanishing full-family curve on an original full minimum is equivalent to \(d_{\rm old}>0\). A uniform lower bound among all positive transported degrees remains open. [Elementary old-coordinate square completion, B21 §1](round021.md)

## 4. The full field group on twenty absolute coordinates

The reviewed generic curve \(G/\mathbf C(v,\lambda)\) has origin \(o=p_1^*E_4|_G\) and torsion-free field Jacobian \(\mathbf Z^5\), with the ordered raw degree-zero basis
\[
    p_1^*E_j-2o\ (5\le j\le8),\qquad p_2^*E_4-2o.                       \tag{6}
\]
We use \(o=p_1^*E_4\) for its absolute lift. Each rational point defines translation over the actual field and hence an automorphism of \(\mathbf C(X)\) over \(\mathbf C(B)\). This induces an actual small self-map on the smooth projective model because on a common resolution the two pullbacks of a volume form belong to the same one-dimensional canonical section space, and their zero divisors consist precisely of the corresponding exceptional divisors, with positive discrepancies. Thus no prime is contracted on just one side. Fix the sign of pullback so generic degree-\(h\) lines gain \(h\) times the point. The fourteen-dimensional vertical space is the kernel of the restriction to the six-dimensional actual generic Picard space. The full relative Cartier numerical space is fifteen-dimensional, while the generic numerical degree space is one-dimensional. These distinct quotients enter only in their specified roles. [Reviewed B15 §§4–7](../../../../archives/morrison-kawamata-cone/state/banana_triple_k3_and_elliptic_base_faces_boss3.md)

Denote by \(\mathcal B\) the matrix of the five absolute columns \((U,V,W_1,W_2,W_3)\), by \(J_0\) the nine columns
\[
 (p_1^*E_1,p_1^*E_2,p_1^*E_3,p_1^*Q,p_2^*E_5,\ldots,p_2^*E_9),
\]
and by \(\Gamma_j\) their respective base curves \(u-e_1,u-e_2,u-e_3,u+v-\sum e_i,v,v,v,v,v\). Write \(R_j=J_{0j}-\mathcal B\Gamma_j/2\) and \(R=(R_j)\). Over each of these nine curves there are precisely two primes in the generic pullback, both with multiplicity one. This is explicit for the eight ruling or triple curves. For the graph, on the generic \(V\)-K3 let its fibre be \(C_0+mC_1\), with \(C_0\) meeting the origin and \(C_1^2=-2\) the known root. Then \(C_0C_1=2m,\ C_0^2=-2m^2\), and adjunction for the irreducible \(C_0\) forces \(m=1\). An over-base field translation fixes the pullback base and acts by a sign on each \(R_j\).

Put \(D_B=(\begin{smallmatrix}0&1\\1&0\end{smallmatrix})\oplus(-I_3)\) for the base pairing. If \(I_i(x,y)=xy\mathcal B_i\) on \(X'\), write \([x,y]=D_B^{-1}(I_i(x,y))_{i=1}^5=f_*(xy)\) in the base basis. Every field translation preserves all these forms. In fact, on inverse images of sufficiently general very ample base curves, Bertini gives smooth integral surfaces with nef canonical class by adjunction. The curves can avoid point images of the indeterminacy loci and avoid containing any curve images for a given small map and its inverse. The induced birational map on each surface is then regular, by uniqueness of the smooth minimal model with nef canonical class, and the two divisor classes agree under restriction away from finitely many points. Their pairings agree. Differences of very ample classes give the assertion on the full base. This is the geometric invariance used in B16's reconstruction of doubled translations. [B16 independent matrix determination, §8](round016-review-k3-and-elliptic-base-covers.md) · [Shioda, elliptic-surface height and orthogonal frame, §1](https://smf.emath.fr/system/files/filepdf/AST_1992__209__99_0.pdf)

Let \(S\) be the \(5\times5\) all-ones matrix with its first four diagonal entries replaced by zero. Its determinant is a unit. In the coordinates of (6) let \(m_f(x)\) denote the generic degree-zero part after subtracting \(h(x)o\). Use Euclidean coordinates \(n(x)=Sm_f(x)\), and for a translating point use \(\eta=S\gamma\in\mathbf Z^5\). Let \(F_0=(o,\mathrm{raw},J_0,\mathcal B)\), with the five columns of (6) denoted by \(\mathrm{raw}\). This is integral unimodular in (1), as can also be checked in the certificate. The first row and next five rows of \(F_0^{-1}\) are \(h,m_f\).

Here is a reproducible determination of the needed intersection numbers. In the original mixed tensor, three entries from one surface factor give zero. Two from one factor and one from the other give the paired intersection times the third old fibre degree. One \(\delta\) pairs the other two as surface lines on \(R\). One has \(\delta^2p_i^*D=-FD,\ \delta^3=-12\) since the strict diagonal is \(R\) blown up at the twelve nodes. Subtract \(c^{\otimes3}\) for each actual flopping curve. Its row evaluates \(p_1^*D+p_2^*D'+t\delta\) on a section pair \((P,T)\) as \(DP+D'T+t(PT)\). The first six are \((E_i,E_j)\), \(i\ne j\le3\). The next six are \((E_i,N-E_i),(Q,N-E_i)\), \(1\le i\le3\). The second six avoid the first flops. On the common blowup of a \((-1,-1)\) curve the opposite pullbacks of a divisor differ by its curve degree times the exceptional quadric. Expansion gives the stated **minus** cube correction. In particular \(U^3\) changes from \(-6\) to zero. Contract the corrected tensor with \(\mathcal B_i\) to obtain \(I_i\). [Reviewed projective flops, B14 §4 and B15 §§2–3](../../../../archives/morrison-kawamata-cone/state/banana_triple_k3_and_elliptic_base_faces_boss3.md)

For \(C=-K_B=2u+2v-\sum e_i\) write \(I_C=2I_1+2I_2-I_3-I_4-I_5\). Put \(d_j=C\Gamma_j\), equal to one on the first four entries and two on the last five. The mixed tensor gives
\[
 [J_{0j},J_{0k}]=-2\delta_{jk}\Gamma_j,\quad
 [o,J_{0j}]=q_j\Gamma_j,\quad q=(0,0,0,0,1,1,1,1,1).
\]
Set \(A_0=\mathrm{raw}\,S^{-1}\), \(G_0=J_0^tI_CJ_0=-2\operatorname{diag}(d_j)\). The following factorization specifies every entry of the orthogonal lift \(L_*\) and of the nine component coordinates
\[
 A_1=A_0-J_0G_0^{-1}J_0^t I_CA_0,\qquad
 L_*=A_1-\mathcal B D_B^{-1}(o^t I_i A_1)_{i=1}^5,\qquad
 \rho(x)=G_0^{-1}R^tI_Cx .                                               \tag{7}
\]
In particular \(\rho(R)=I_9,\ \rho(L_*)=0\). The tensor calculation gives
\[
 [L_*\eta,R_j]=[L_*\eta,o]=0,\qquad
 -[L_*\eta,L_*\nu]=(\eta\cdot\nu)D_H,\qquad
           D_H=2u+\tfrac32v-e_1-e_2-e_3 .                               \tag{8}
\]
Pairing with the five base basis classes gives respectively \(3/2,2,1,1,1\) times the ordinary dot product. This determines the height in all five base directions. Formula (7) is an matrix prescription in the original basis. The certificate also gives the twenty by five array \(2L_*\).

For sign determination write \([J_{0j},A_0\eta]=r_j(\eta)\Gamma_j\). In the positive Euclidean basis the four rows \(r_1,r_2,r_3,r_4\) are respectively three copies of \((1,1,1,1,-3)\) and \((-1,-1,-1,-1,5)\). The last five are
\[
 \begin{pmatrix}
 -2&-1&-1&-1&3\\ -1&-2&-1&-1&3\\
 -1&-1&-2&-1&3\\ -1&-1&-1&-2&3\\ -1&-1&-1&-1&2
 \end{pmatrix}.
\]
Each number can be obtained as \(J_{0j}^t I_C A_0/d_j\). The five mixed tensors also verify the displayed base-valued identities directly. Let \(T_\eta\) be the actual field translation. The difference \(T_\eta o-o-A_0\eta\) is an **integral** combination of \(J_0,\mathcal B\), by unimodularity of \(F_0\) and the generic action. Its \(J_{0j}\)-pairing is an even multiple of \(\Gamma_j\). On the other hand, invariance gives \([T_\eta o,J_{0j}]\) equal to \(q_j\Gamma_j\) if the primes are fixed and \((1-q_j)\Gamma_j\) if they are swapped. These possibilities differ by an odd multiple of \(\Gamma_j\). Thus the actual swap character is \(r_j(\eta)\bmod2\). With \(s=\sum_i\eta_i\) the nine signs are
\[
       \epsilon_1=\cdots=\epsilon_4=(-1)^s,\qquad
                   \epsilon_{4+i}=(-1)^{s-\eta_i}\quad(1\le i\le5).
                                                                    \tag{9}
\]
This argument identifies the character of the **existing field map**, with no inference of realizability from a lattice isometry.

Put \(o_*=o-R\rho(o)\). It has degree one and zero new Jacobian coordinate, and \([o_*,R_j]=0\) on all five forms. Every \(x\) has the unique decomposition \(h(x)o_*+L_*n(x)+R\rho(x)+\mathcal B b_x\). Invariance and (9) force \(T_\eta o_*-o_*-L_*\eta\) and \(T_\eta L_*\nu-L_*\nu\) to be base classes because their restriction is zero and they pair trivially with every component difference. The nonsingular matrix \(G_0\) kills all remaining component coefficients. Pair \(T_\eta o_*\) with itself, then with \(T_\eta L_*\nu\). Since \([o_*,\mathcal B b]=b\), (8) gives respectively \(\mathcal B D_H\,\|\eta\|^2/2\) and \(\mathcal B D_H(\eta\cdot\nu)\) for the two base corrections. We obtain, on **every real absolute Cartier class** and for **every integral** \(\eta\),
\[
 \boxed{
 T_\eta x=x+h(x)L_*\eta+
  \mathcal B D_H\{\eta\cdot n(x)+\tfrac12 h(x)\|\eta\|^2\}
   +\sum_{j=1}^9(\epsilon_j-1)\rho_j(x)R_j .\ }                       \tag{10}
\]
The full vertical span is fixed pointwise precisely for \(\eta\in2\mathbf Z^5\), since in (9) the first four signs force \(s\) even and the other five then force each \(\eta_i\) even. The dimension of the common fixed space of the full field group is five. Indeed the new-quotient shear forces \(h=0\), the doubled motions then force \(n=0\), and each component row has a nontrivial character. What remains is exactly \(\mathcal B N^1(B)\). For the doubled subgroup the common fixed dimension is fourteen. This distinction matters when acting on a different marked face.

For direct checks put \(\mathcal H=\mathcal B D_H\). Then \(P(\mathcal H)=(4,2,4)\), \(P(L_*\eta)=(-2,-1,-2)s\), the first four \(R_j\) have \(P=(0,-1/2,-1/2)\), and the other five have zero matrix. In particular, with \(d(x)=n(x)-h(x)\mathbf1/2\), the trace is
\[
 a(T_\eta x)=a(x)+8\,d(x)\cdot\eta+4h(x)\|\eta\|^2
                         +\mathbf1_{s\ {\rm odd}}\sum_{j=1}^4\rho_j(x).
                                                                    \tag{11}
\]
Here \(d(x)\) is a five-vector used only in this formula and §5. Below \(d_{\rm old}\) denotes a scalar minimum of fibre degrees. The five Euclidean doubled generators in (10) agree, after the integral basis change \(S\), with all 2,000 entries of B16's five reviewer-derived matrices. The odd generator squares alone would not determine (9).

## 5. Infinitely many faces missed by every old-degree-four marking

Put \(x_0=U+V/2\), the pullback of a big nef base class of square one. It is nonbig on \(X\), lies in \(\mathcal M\cap E\), and has full minimum five since \(U,V\) attain four and two simultaneously. Let \(r=E_5-E_6\in\Lambda\) and let \(\tau=\tau_{(0,r)}\) be the actual old translation from reviewed B22 §5. The input \(y=\tau x_0\) has \(h(y)=12\). Formula (10) yields a closed expression for **all** \(\eta\in\mathbf Z^5\) on the mixed word \(g_\eta=T_\eta\tau\). Put \(N_\eta=\|\eta\|^2,\ t_\eta=24N_\eta+4(\eta_1-\eta_2)\). Then
\[
 \begin{split}
 P(g_\eta x_0)&=(\,2+t_\eta,\ 1+t_\eta/2,\ 3+t_\eta\,),\\
 h_\eta(z)&=4+32N_\eta+8(\eta_1-\eta_2),\qquad
                         h_\eta=h\circ\tau^{-1}\circ T_{-\eta}.
 \end{split}                                                           \tag{12}
\]
For the first identity, in (7) the full input has \(n(y)=(7,5,6,6,6)\) and \(\rho(y)=(0,0,0,0,-5/2,5/2,0,0,0)\). Its original \(P=P_5\). Only the last five component rows could change it here and these have zero old matrix. For the second identity, \(h(z)=4,\ n(z)=(2,2,2,2,2),\ \rho(z)=0\). In particular \(P(T_\eta z)=(8N_\eta,4N_\eta,8N_\eta)\). Every nonzero translating point gives a genuine non-old group element since \(J\) fixes \(z\). On \(L_*\) the row \(h\tau^{-1}\) is \((-10,-6,-8,-8,-8)\), on \(\mathcal H\) its value is 16, and on \(z\) its value is 4. Substitution at \(-\eta\) gives the stated sign. The arithmetic uses all twenty coordinates in (1) and the old \(k\)-correction. [Reviewed input \(x_0,y\), B22 §5 and B23](../../../../archives/morrison-kawamata-cone/state/banana_joint_section_jets_and_height_covers_boss3.md)

The matrices in (12) are already Gauss-reduced because \(2b=p,\ q=p+1\). For this binary form \(P(v,v)=p(v_1+v_2/2)^2+(q-p/4)v_2^2\). Its shortest integral axis is \(\pm(1,0)\), and every independent axis has length at least \(q\), attained at \((0,1)\). Thus no final old change lowers the displayed trace. Since \(|\eta_1-\eta_2|\le N_\eta\) for integral \(\eta\), every nonidentity motion gives reduced old trace at least 45, with equality at \(-\mathbf e_1,\mathbf e_2\). Its full minimum is still five by the actual inverse word. In particular, the specific proposal of following the B22 preliminary shift by **any** one field translation and any final old marking cannot yield another marked trace five.

The curve covector \(h_\eta\) is that of the actual transported genus-one fibration, since \(g_\eta\) transports the complete base pencils. For \(\eta\ne0\), (12) gives \(h_\eta(z)\ge28>4\). The nonidentity faces \(g_\eta\mathcal F\) thus lie outside the old list as entire faces. More explicitly, if two such fibre covectors vanish on a common class that is the pullback of a big nef class on either base, they agree on the whole twenty-space. A general complete fibre of the second model misses the curves of indeterminacy and cannot map to a curve of positive degree against the first big base class. Indeed that class is ample plus effective on the base, and generality avoids containment in the effective support. Thus its image is in a fibre. At a general point the two smooth integral covering curves agree, with multiplicity one. This argument uses an actual covering family. It applies in particular to \(g_\eta x_0\). The same reasoning distinguishes \(g_\eta\mathcal F\) from \(g_\nu\mathcal F\) whenever their covectors differ. Equality \(h_\eta=h_\nu\) would imply \(h_{\eta-\nu}=h_0\) after precomposing by \(T_\nu\), which by (12) implies \(\eta=\nu\). Already the subfamily \(\eta=n\mathbf e_3,\ n\ge1\), has pairwise distinct \(h_\eta(z)=4+32n^2\). Its faces are pairwise inequivalent under the entire old group \(J\), since \(J\) fixes \(z\).

For \(\eta\ne0\), every old-family degree of \(g_\eta x_0\) is strictly positive by this uniqueness and the degree on \(z\). It is a half-integer. The particular old-family degree \(h\) equals 12 on all of them, since \(T_\eta\) fixes \(h\). Consequently
\[
             \tfrac12\le d_{\rm old}(g_\eta x_0)\le12 \quad(\eta\ne0).
                                                                    \tag{13}
\]
Here the minimum exists by discreteness. All faces in (12) belong to a single full-group orbit and already have the reviewed transported neighbourhood cover. They supply no new unmarked base targets.

## 6. A positive-degree interval with both reduced old vectors nonintegral

For \(0\le c\le1\) put
\[
  X(c)=U+(1+c)V/2-cW_1=(1-c)x_0+cJ_1,\qquad
  g=T_{\mathbf e_1}\tau_{(0,E_1-E_5)},\qquad Y(c)=gX(c).
\]
This uses the **undoubled** first Euclidean field generator of (10). On the original base the class of \(X(c)\) is big nef with square \(1+c(1-c)\). Hence every \(Y(c)\) is nonbig, closed movable and in \(E\) by an actual finite sum. Every \(Y(c)\) has full minimum five because every transform of \(x_0\) and \(J_1\) has trace at least five and their original marking attains it at both ends. The actual alternate word gives
\[
 \begin{split}
 P(Y(c))&=(18+8c,\ 9+4c,\ 19+8c),\quad k(Y(c))=21+9c,\\
 h(Y(c))&=10+4c,\qquad (h\circ g^{-1})(z)=28 .
 \end{split}                                                          \tag{14}
\]
Both endpoints are pullbacks of big base classes. Each old-family covector is positive there by the same complete-curve argument, with values in \(\frac12\mathbf Z\) at \(c=0\) and in \(\mathbf Z\) at \(c=1\). Linearity gives a uniform bound for the whole interval
\[
             (1+c)/2\ \le\ \inf_{h_{\rm old}}h_{\rm old}(Y(c))
                                             \ \le\ 10+4c.                \tag{15}
\]
The upper candidate is the fixed marked \(h\). This proof of strict positivity even at irrational \(c\) uses no discreteness of individual real evaluations.

The full absolute origin and direction of (14) are given here in the ordering of (1), with a divider between the two surface blocks. These rows also specify the signs of the word independently of a convention for right versus left composition.
\[
\begin{split}
Y(0)={}&(40,-2,-3,-3,-16,-21,-12,-12,-12,-12
           \mid 17/2,3,5,5,-17/2,-2,0,0,0\mid-9),\\
Y'(c)={}&(17,-1,-1,-1,-7,-9,-5,-5,-5,-5
           \mid 9/2,1,2,2,-9/2,-2,0,0,0\mid-4).
\end{split}
\]
The plane-line coefficients of the first and second old lattice vectors have slopes \(-34,-63/2\) as \(c\) varies. Both constant terms are rational. After an arbitrary true old translation the first slope takes the form \(-34-8i-4j\), \(i,j\in\mathbf Z\), which is never zero. The second slope becomes \(-63/2-4i-8j\), a half-odd-integer. At \(p=2b,\ q=p+1\) the only old reduced bases use, up to sign and order, \((1,0)\) together with \((0,1)\) or \((-1,1)\), by the two length tests following (12). The second vector thus retains a half-odd-integer slope even if the first is subtracted. For irrational \(c\), a rational constant plus such a nonzero rational multiple of \(c\) is irrational. Both old vectors are outside \(\Lambda\) in **every** Gauss-reduced old marking, allowing arbitrary old translations. Nevertheless the old reduced trace \(37+16c\) is strictly larger than the orbit minimum. In particular (14) does not give an original positive-degree trace-five witness. Its old reduced matrix is also outside the B22 box.

## 7. Scope and verification

The result of §3 holds for all actual words, any nef real class of any of the marked bases, and the original full-minimum comparison on the same class. It assumes positive definite \(P\) with unequal diagonal entries. The classification of equal-diagonal representatives and other genus-one fibrations remains open. Equations (12) and (14) establish strict positive degree for the specified infinite old family, while the corresponding transported B15 covector vanishes. The invariant \(h_\eta(z)\) distinguishes the actual fibrations. Their big base pullbacks establish nonbigness on the threefold.

The [checker](round026_verify.py) reconstructs all five mixed intersection matrices from the original tensor and twelve curve rows, derives the undoubled integrally realized matrices from (7)–(10), and checks their 32 component characters, five-by-five group laws, inverse signs, ranks of the two common fixed spaces and agreement with the five historical doubled matrices. It verifies the exact coefficients giving the quadratic identities for arbitrary \(\eta\) and the two full absolute interval rows. It also checks every two-component flip on the marked surface lattice. Run the checker with Python 3, SymPy and bytecode writing disabled and compare standard output byte-for-byte with the [certificate](round026_certificate.json). Finite tests distinguish coordinate and sign errors. The geometric and all-word arguments are in §§1–5.

The near-top band and six-section interval remain sufficient bigness covers from the [reviewed B22/B23 publication](../../../../archives/morrison-kawamata-cone/state/banana_joint_section_jets_and_height_covers_boss3.md). B17–B21 retain their particular author-candidate statuses for the other conclusions, including the 15,120-cube census and the quantitative gap. Section 3 did not use the latter statements. On the B22 box the outstanding implication is to obtain an effective neighbourhood, up to actual absolute maps, for each nonbig full-minimum limit of strictly positive old-family degree. Such a point, if it exists, lies on **none** of the full transported B15 base faces by §3. Equations (12)–(15) illustrate why dropping the minimizing-marking assumption changes that conclusion. There remains no proof of existence, exclusion, or uniform coverage of the outstanding locus. The closed limit, finite actual effectivity, coefficient-preserving action, ordinary domains and unmarked finiteness requirements of the dimension-unrestricted absolute and relative mission retain their original meanings. [Mission](../../../../archives/morrison-kawamata-cone/state/mission_original.md) · [Definitions](../../../../archives/morrison-kawamata-cone/state/definitions.md) · [Formulation](../../../../archives/morrison-kawamata-cone/state/formulation_precision.md)
